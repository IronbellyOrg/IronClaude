#!/usr/bin/env python3
"""The driver of /sc:iteration-clickup: one verb per step, standard library only.

    intake   check the setup, read the plan, make the run folder
    read     read the ClickUp list and the GitHub issues (reads only)
    derive   work out the wanted items, the review of the previous iteration and the hand-made tasks
    texts    --prepare writes the text file; the session fills it; --check checks it
    preview  render the items, write preview.md and the plan code (reads nothing)
    apply    the one step that writes: create the items and settle old ones on the approver's exact line
    resume   say which steps ended and which verb comes next

A verb prints one line ``ITERCLICK <verb> <ok|wait|stop> key=value ...`` and exits 0 (ok), 5 (wait), 1 (stop)
or 2 (usage). An ``apply`` that left work undone is
``stop`` with ``outcome=partial`` and exit 1. Only ``apply`` sends a write to ClickUp, and nothing is ever deleted. The token is read from the
environment by ``lib/clickup_api.py`` alone and is never printed or written.

What the approval checks do not prove: they stop mistakes and stale previews, but they do not prove that a person
approved, because the calling agent supplies every value they compare. The protection is the skill's instructions and
the account that is allowed to write.
"""

import argparse
import fcntl
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from lib import (  # noqa: E402
    clickup_api,
    gh_read,
    rollover,  # noqa: E402
)
from lib import config as team_config  # noqa: E402
from lib import items as items_lib  # noqa: E402
from lib import plan as plan_lib  # noqa: E402
from lib import preview as preview_lib  # noqa: E402

SKILL_BASE = Path(__file__).resolve().parents[1]
STEPS = ("intake", "read", "derive", "texts", "preview", "apply")
OK, WAIT, STOP = 0, 5, 1

STOPS = {
    "E-CLK-CONFIG": "The team file cannot be used",
    "E-CLK-NO-TOKEN": "The ClickUp token is not set in the environment variable CLICKUP_API_TOKEN",
    "E-CLK-PLAN": "The planning run cannot be used",
    "E-CLK-NO-DUE-DATE": "The plan has no end date, so the items have no due date",
    "E-CLK-DUE": "The due date cannot be worked out",
    "E-CLK-PREVIOUS": (
        "The previous iteration is not known: pass --previous <handoff folder>, or --previous none "
        "to skip the review of the previous iteration"
    ),
    "E-CLK-LIST": "The ClickUp list cannot be read as the team file describes it",
    "E-CLK-RUN-NOT-FOUND": "There is no run folder with that name",
    "E-CLK-STATE": "A file of the run folder cannot be read",
    "E-CLK-STEP-ORDER": "An earlier step has not ended",
    "E-CLK-AUTH": "ClickUp refused the token",
    "E-CLK-RATE-LIMITED": "ClickUp asked for a pause; run the verb again in a minute",
    "E-CLK-READ": "A read of ClickUp failed",
    "E-CLK-PAGE-CAP": "The list has more pages than max_pages; raise max_pages in the team file",
    "E-CLK-TEXT": "The text file is not finished",
    "E-CLK-APPROVAL-REFUSED": "The approval line is not one of the exact lines of the preview, or not from the approver",
    "E-CLK-APPROVAL-STALE": "The approval is for an older preview; read the new preview and approve again",
    "E-CLK-UNCERTAIN": (
        "A create may or may not have worked and no task with that name and text is in the list; nothing was sent "
        "again. Look in ClickUp, rename or remove a task of that name with other text, then run apply again with "
        "--resend <item key> to send it again"
    ),
    "E-CLK-BUSY": "Another apply is running for this run folder; wait for it to end, then run again",
    "E-CLK-RESEND": "--resend names no item to create in this preview; use the item key the stop printed",
    "E-CLK-WRITE-FAILED": "ClickUp refused or lost a write",
}


class Stop(Exception):
    def __init__(self, code, detail=None):
        super().__init__(code)
        self.code, self.detail = code, detail


# ---------------------------------------------------------------- small helpers
def _now_iso(ctx):
    return datetime.fromtimestamp(ctx.now(), timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )


def _put(path, text):
    """Write a run file whole (temp file, then rename); a text that holds the token is never written."""
    if clickup_api.holds_token(text):
        raise ValueError("a run file would hold the token")
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def _put_json(path, obj):
    _put(path, json.dumps(obj, indent=2, sort_keys=True) + "\n")


def _load(run, name):
    try:
        return json.loads((run / name).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise Stop("E-CLK-STATE", name) from None


def _fmt(value):
    text = str(value)
    return json.dumps(text) if re.search(r"[\s\"=]", text) or not text else text


def _templates():
    base = SKILL_BASE / "templates"
    read = lambda name: (base / name).read_text(encoding="utf-8")  # noqa: E731
    return {
        "feature": read("item-parent.md"),
        "task": read("item-subtask.md"),
        "close-comment.md": read("close-comment.md"),
        "parent-close-comment.md": read("parent-close-comment.md"),
    }


def _stop_for(error):
    return {
        "auth": Stop("E-CLK-AUTH"),
        "rate_limited": Stop("E-CLK-RATE-LIMITED"),
        "page_cap": Stop("E-CLK-PAGE-CAP"),
    }.get(error.reason) or Stop("E-CLK-READ", error.reason)


class Ctx:
    def __init__(self, args, transport, runner, sleep, now, home, out):
        self.args, self.transport, self.runner = args, transport, runner
        self.sleep, self.now, self.home, self.out = sleep, now, home, out
        self.run = None
        self.run_id = None

    def say(self, text):
        print("[withheld]" if clickup_api.holds_token(text) else text, file=self.out)

    def line(self, verb, status, **fields):
        parts = [f"ITERCLICK {verb} {status}"] + [
            f"{k}={_fmt(v)}" for k, v in fields.items() if v is not None
        ]
        self.say(" ".join(parts))

    def client(self, config):
        kwargs = {"sleep": self.sleep, "min_interval": config["min_interval_seconds"]}
        if self.transport is not None:
            kwargs["transport"] = self.transport
        return clickup_api.Client(**kwargs)

    def block(
        self, step, outcome, preview=None, counts="", findings=0, stop=None, next_=None
    ):
        template = (SKILL_BASE / "templates" / "result.md").read_text(encoding="utf-8")
        values = {
            "RUN": self.run_id or "none",
            "STEP": step,
            "OUTCOME": outcome,
            "PREVIEW": preview or "none",
            "COUNTS": counts or "none",
            "FINDINGS": findings,
            "STOP": stop or "none",
            "NEXT": next_ or "none",
        }
        text = re.sub(r"\{\{([A-Z_]+)\}\}", lambda m: str(values[m.group(1)]), template)
        if self.run:
            _put(self.run / "result.md", text)
        self.say(text.rstrip("\n"))


# ---------------------------------------------------------------- the run folder and its state
def _state(run):
    return _load(run, "state.json")


def _mark(run, verb):
    """Record that ``verb`` ended: the steps before it that ended stay, later ones go (``apply`` stays)."""
    state = _state(run)
    done = [s for s in STEPS[: STEPS.index(verb)] if s in state["steps"]]
    done.append(verb)
    if verb != "apply" and "apply" in state["steps"]:
        done.append("apply")
    state["steps"] = done
    _put_json(run / "state.json", state)


def _need(run, step):
    if step not in _state(run)["steps"]:
        raise Stop("E-CLK-STEP-ORDER", f"run {step} first")


def _next_verb(steps):
    return next((s for s in STEPS if s not in steps), "none")


def _config(ctx, path):
    try:
        return team_config.load(path, home=ctx.home)
    except team_config.ConfigError as error:
        kind = "missing" if error.missing else "invalid"
        raise Stop("E-CLK-CONFIG", f"{kind} {error.key_path}") from None


def _use_run(ctx):
    """Open the run folder of ``--run`` and its team file copy; returns the config."""
    run = Path(ctx.args.run)
    if not (run / "state.json").is_file():
        raise Stop("E-CLK-RUN-NOT-FOUND")
    ctx.run, ctx.run_id = run, run.name
    return _load(run, "config.json")


# ---------------------------------------------------------------- reading ClickUp and GitHub
_LINK = re.compile(
    r"https://github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)/issues/([0-9]+)(?![0-9])",
    re.I,
)


def _strings(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for v in value.values() for s in _strings(v)]
    if isinstance(value, list):
        return [s for v in value for s in _strings(v)]
    return [] if value is None or isinstance(value, bool) else [str(value)]


def _task_row(task, templates=None):
    """One task of ``live.json``: the issue links of its text and, with ``templates``, which of this skill's item
    kinds the text is (``own``), never the text itself."""
    status = task.get("status") if isinstance(task.get("status"), dict) else {}
    text = task.get("markdown_description") or task.get("description") or ""
    searched = [text if isinstance(text, str) else ""]
    for field in task.get("custom_fields") or []:
        if isinstance(field, dict):
            searched += _strings(field.get("value"))
    links = []
    for part in searched:
        for repo, number in _LINK.findall(part):
            ref = f"{repo}#{number}"
            if ref not in links:
                links.append(ref)
    assignees = [
        a["id"] if isinstance(a, dict) else a for a in task.get("assignees") or []
    ]
    tags = [t.get("name") if isinstance(t, dict) else t for t in task.get("tags") or []]
    own = {"own": items_lib.own_kind(text, templates)} if templates else {}
    return {
        **own,
        "id": str(task["id"]),
        "name": task.get("name"),
        "parent": str(task["parent"]) if task.get("parent") else None,
        "status": status.get("status"),
        "status_type": status.get("type"),
        "closed": bool(
            status.get("type") in ("closed", "done") or task.get("date_closed")
        ),
        "assignee_ids": [a for a in assignees if isinstance(a, int)],
        "tags": [t for t in tags if isinstance(t, str)],
        "url": task.get("url"),
        "links": links,
    }


def _read_issue(ref, ctx):
    try:
        repo, number = ref.rsplit("#", 1)
        found = gh_read.issue(
            repo, int(number), ctx.runner or subprocess.run, ctx.sleep
        )
    except ValueError:  # a ref that forms no allowed path
        found = None
    return found or "failed"


# ---------------------------------------------------------------- intake
def _previous(ctx, state_root, current_id, flag):
    """``(previous dict, where it came from)``: from the flag, else from the newest earlier run whose apply ended."""
    if flag == "none":
        return {"title": None, "stories": [], "warnings": []}, "none"
    try:
        if flag:
            return {"title": None, **plan_lib.read_handoff(flag)}, "handoff folder"
        folders = sorted(
            (p for p in state_root.glob("*/state.json") if p.parent.name != current_id),
            key=lambda p: p.parent.name.rsplit("-", 1)[
                -1
            ],  # newest UTC stamp, not iteration id
            reverse=True,
        )
        for state_file in folders:
            if "apply" in json.loads(state_file.read_text(encoding="utf-8")).get(
                "steps", []
            ):
                earlier = json.loads(
                    (state_file.parent / "plan.json").read_text(encoding="utf-8")
                )
                return (
                    {"title": earlier["title"], **plan_lib.previous_from_plan(earlier)},
                    f"earlier run {state_file.parent.name}",
                )
    except (plan_lib.PlanError, OSError, ValueError, KeyError):
        raise Stop("E-CLK-PREVIOUS") from None
    raise Stop("E-CLK-PREVIOUS")


def _intake(ctx):
    a = ctx.args
    config = _config(ctx, a.config)
    if not clickup_api.token_present():
        raise Stop("E-CLK-NO-TOKEN")
    try:
        plan = plan_lib.read_plan(a.plan_run, a.iteration)
    except plan_lib.PlanError as error:
        raise Stop("E-CLK-PLAN", str(error)) from None
    if not plan["end"]:
        raise Stop("E-CLK-NO-DUE-DATE")
    try:
        items_lib.due_ms(plan["end"], config["due_local_time"], plan["time_zone"])
    except ValueError as error:
        raise Stop("E-CLK-DUE", str(error)) from None
    for person in sorted({t["person"] for t in plan["tasks"]}):
        if person not in config["people"]:
            raise Stop("E-CLK-CONFIG", f"missing people.{person}")
    client = ctx.client(config)
    try:
        listing = client.get_list(config["list_id"])
    except clickup_api.ClickUpError as error:
        if error.reason in ("not_found", "bad_response") or error.reason.startswith(
            "http_4"
        ):
            raise Stop("E-CLK-LIST") from None
        raise _stop_for(error) from None
    words = [
        s.get("status") for s in listing.get("statuses") or [] if isinstance(s, dict)
    ]
    for key in ("status_open", "status_closed"):
        if config[key] not in words:
            raise Stop("E-CLK-CONFIG", f"invalid {key}")
    state_root = Path(config["state_root"])
    stamp = datetime.fromtimestamp(ctx.now(), timezone.utc).strftime("%Y%m%dT%H%M%S")
    safe = re.sub(r"[^A-Za-z0-9._-]", "-", a.iteration)
    run_id = f"{safe}-{stamp}"
    previous, source = _previous(ctx, state_root, run_id, a.previous)
    run = state_root / run_id
    try:
        run.mkdir(parents=True, mode=0o700)
    except OSError:
        raise Stop("E-CLK-STATE", "the run folder cannot be made") from None
    ctx.run, ctx.run_id = run, run_id
    _put_json(run / "config.json", config)
    _put_json(run / "plan.json", plan)
    _put_json(run / "previous.json", {**previous, "source": source})
    _put_json(
        run / "state.json",
        {
            "run": run_id,
            "created": _now_iso(ctx),
            "plan_run": a.plan_run,
            "iteration": a.iteration,
            "list_name": listing.get("name")
            if isinstance(listing.get("name"), str)
            else None,
            "steps": ["intake"],
        },
    )
    ctx.line(
        "intake",
        "ok",
        run=run_id,
        features=len(plan["features"]),
        tasks=len(plan["tasks"]),
        issues=len(plan["stories"]),
        previous=f"{len(previous['stories'])} stories from {source}",
    )
    return OK, {"step": "intake"}


# ---------------------------------------------------------------- read
def _read(ctx):
    config = _use_run(ctx)
    run = ctx.run
    _need(run, "intake")
    plan, previous = _load(run, "plan.json"), _load(run, "previous.json")
    client = ctx.client(config)
    try:
        tasks, complete = client.list_tasks(
            config["workspace_id"], [config["list_id"]], config["max_pages"]
        )
    except clickup_api.ClickUpError as error:
        raise _stop_for(error) from None
    if not complete:
        raise Stop("E-CLK-PAGE-CAP")
    rows, templates = {}, _templates()
    for task in tasks:
        if isinstance(task, dict) and task.get("id") is not None:
            rows.setdefault(str(task["id"]), _task_row(task, templates))
    refs = list(
        dict.fromkeys(
            [s["ref"] for s in plan["stories"]]
            + [s["ref"] for s in previous["stories"]]
        )
    )
    github = {ref: _read_issue(ref, ctx) for ref in refs}
    # a closed task of the previous iteration that already holds this iteration's comment needs nothing more
    mine = {s["ref"].casefold() for s in previous["stories"]}
    for row in rows.values():
        if row["closed"] and any(link.casefold() in mine for link in row["links"]):
            try:
                said = client.get_comments(row["id"])
            except clickup_api.ClickUpError:
                continue
            row["synced"] = any(
                f"Sync record: {plan['iteration_id']} " in str(c.get("comment_text"))
                and row["id"] in str(c.get("comment_text"))
                for c in said
            )
    _put_json(
        run / "live.json",
        {
            "read_at": _now_iso(ctx),
            "list_id": config["list_id"],
            "tasks": list(rows.values()),
            "github": github,
        },
    )
    _mark(run, "read")
    failed = sum(v == "failed" for v in github.values())
    ctx.line("read", "ok", tasks=len(rows), issues=len(refs), github_failed=failed)
    return OK, {"step": "read"}


# ---------------------------------------------------------------- derive
def _under(rows, ids):
    """The ids of the tasks under ``ids``, at any depth."""
    found, grew = set(), True
    while grew:
        grew = False
        for row in rows:
            if row["id"] not in found and row["parent"] in ids | found:
                found.add(row["id"])
                grew = True
    return found


def _derive(ctx):
    config = _use_run(ctx)
    run = ctx.run
    _need(run, "read")
    plan, previous, live = (
        _load(run, "plan.json"),
        _load(run, "previous.json"),
        _load(run, "live.json"),
    )
    refs = [s["ref"] for s in plan["stories"]] + [s["ref"] for s in previous["stories"]]
    canon = {r.casefold(): r for r in refs}
    rows = live["tasks"]
    if any("own" not in row for row in rows):
        raise Stop("E-CLK-STEP-ORDER", "run read first")
    for row in rows:
        row["links"] = [
            canon[x.casefold()] for x in row["links"] if x.casefold() in canon
        ]
    items = items_lib.name_items(
        items_lib.build_items(plan), items_lib.facts_for(config, plan), _templates()
    )
    try:
        due = items_lib.due_ms(plan["end"], config["due_local_time"], plan["time_zone"])
    except ValueError as error:
        raise Stop("E-CLK-DUE", str(error)) from None
    findings, by_name, live_id = [], {}, {}
    foreign, foreign_features = set(), {}
    for row in rows:
        by_name.setdefault((row["parent"], row["name"]), []).append(row)
    for item in items:
        parent = (
            None
            if item["kind"] == "feature"
            else live_id.get(items_lib.key_text(item["parent_key"]))
        )
        hits = (
            by_name.get((parent, item["name"]), [])
            if (parent or item["kind"] == "feature")
            else []
        )
        ours = [h for h in hits if h["own"] == item["kind"]]
        item["live"] = {"id": ours[0]["id"], "url": ours[0]["url"]} if ours else None
        if ours:
            live_id[items_lib.key_text(item["key"])] = ours[0]["id"]
        others = [h for h in hits if h["own"] != item["kind"]]
        if others:
            foreign |= {h["id"] for h in others}
            if item["kind"] == "feature":
                foreign_features[item["name"]] = {h["id"] for h in others}
            else:
                findings.append(
                    f"ClickUp holds a task named '{item['name']}' with other text; it is not taken as this "
                    "iteration's item"
                )
        if len(ours) > 1:
            findings.append(
                f"ClickUp holds {len(ours)} tasks named '{item['name']}'; only the first is used"
            )
    for name, ids in foreign_features.items():
        under = _under(rows, ids)
        foreign |= under
        findings.append(
            f"ClickUp holds a task named '{name}' with other text; it is not taken as this iteration's item, "
            f"and the {len(under)} tasks under it are left alone"
        )
    foreign |= _under(rows, foreign)  # nothing below a task that is not ours is offered
    existing = {i["live"]["id"] for i in items if i["live"]}
    old = rollover.old_items(
        rows, [s["ref"] for s in previous["stories"]], existing | foreign
    )
    names = {p["id"]: p["name"] for p in plan["people"]}
    people = {
        pid: {
            "clickup_user_id": e["clickup_user_id"],
            "names": [names.get(pid, pid), *e["aliases"]],
        }
        for pid, e in config["people"].items()
    }
    github = {k: v for k, v in live["github"].items()}
    review = rollover.review(previous["stories"], plan, github, rows, old, people)
    by_id = {r["id"]: r for r in rows}
    held = {a for i in old for a in rollover.assignee_ids(by_id[i["clickup_id"]])}
    handmade = rollover.handmade(
        rows,
        existing | foreign | {i["clickup_id"] for i in old},
        {e["clickup_user_id"] for e in config["people"].values()},
        held,
        refs,
    )
    failed = [r for r, v in github.items() if v == "failed"]
    if failed:
        findings.append(
            f"GitHub could not be read for {len(failed)} issues; their stories are 'unknown'"
        )
    findings += previous.get("warnings", [])
    _put_json(run / "items.json", {"due_ms": due, "items": items})
    _put_json(
        run / "review.json",
        {"review": review, "handmade": handmade, "findings": findings},
    )
    _mark(run, "derive")
    creates = sum(not i["live"] for i in items)
    ctx.line(
        "derive",
        "ok",
        features=sum(i["kind"] == "feature" for i in items),
        tasks=sum(i["kind"] == "task" for i in items),
        creates=creates,
        exists=len(items) - creates,
        old_items=len(old),
        handmade=len(handmade["related"]),
        unresolved=len(review["unresolved"]),
        findings=len(findings),
    )
    return OK, {"step": "derive"}


# ---------------------------------------------------------------- texts
def _texts(ctx):
    _use_run(ctx)
    run = ctx.run
    _need(run, "derive")
    items = [i for i in _load(run, "items.json")["items"] if not i["live"]]
    if ctx.args.prepare:
        if items:
            path = run / "texts.md"
            prior = (
                items_lib.read_text_file(path.read_text(encoding="utf-8"))
                if path.is_file()
                else {}
            )
            _put(path, items_lib.make_stub(items, prior))
            _mark(
                run, "derive"
            )  # a new stub is not checked text: texts and preview must run again
        ctx.line(
            "texts",
            "ok",
            items=len(items),
            file=str(run / "texts.md") if items else None,
        )
        return OK, {"step": "texts"}
    if not items:
        _mark(run, "texts")
        ctx.line("texts", "ok", result="pass", items=0)
        return OK, {"step": "texts"}
    path = run / "texts.md"
    if not path.is_file():
        raise Stop("E-CLK-TEXT", "run texts --prepare first")
    text = path.read_text(encoding="utf-8")
    failures = items_lib.check_text(text, items)
    if failures:
        for f in failures:
            ctx.say(f"- {f['key']}: {f['detail']}")
        raise Stop("E-CLK-TEXT", f"{len(failures)} blocks need another look")
    _put(path, "Status: complete" + text[text.index("\n") :])
    _mark(run, "texts")
    ctx.line("texts", "ok", result="pass", items=len(items))
    return OK, {"step": "texts"}


# ---------------------------------------------------------------- preview
def _handmade_text(templates, kind, plan, task_id):
    marker = f"Sync record: {plan['iteration_id']} {kind} {task_id}"
    if kind == "close":
        body = f"Closed when {plan['title']} was planned, as approved. Time logged on this task stays here."
    else:
        body = f"Seen when {plan['title']} was planned; it is left open as it is."
    return {"text": f"{body}\n{marker}", "marker": marker}


def _preview(ctx):
    config = _use_run(ctx)
    run = ctx.run
    _need(run, "texts")
    plan, previous = _load(run, "plan.json"), _load(run, "previous.json")
    state, di, rv = _state(run), _load(run, "items.json"), _load(run, "review.json")
    items, review = di["items"], rv["review"]
    templates, facts = _templates(), items_lib.facts_for(config, plan)
    creating = [i for i in items if not i["live"]]
    blocks = {}
    if creating:
        blocks = items_lib.blocks_for(
            (run / "texts.md").read_text(encoding="utf-8"), creating
        )
    rows = []
    for item in creating:
        rendered = items_lib.render(
            item,
            blocks[items_lib.key_text(item["key"])],
            facts,
            templates[item["kind"]],
        )
        rows.append(
            {
                "action": f"p-{len(rows) + 1:02d}",
                "item_key": item["key"],
                "kind": item["kind"],
                "parent_key": item.get("parent_key"),
                "issues": [s["ref"] for s in item["stories"]],
                "body": items_lib.create_body(config, rendered, item, di["due_ms"]),
                "text": rendered["text"],
            }
        )
    names = {p["id"]: p["name"] for p in plan["people"]}
    stories = {s["ref"]: s for s in review["stories"]}
    live_rows = _load(run, "live.json")["tasks"]
    children, shut = {}, {r["id"] for r in live_rows if r["closed"]}
    for r in live_rows:
        children.setdefault(r["parent"], []).append(r["id"])
    closing = {o["clickup_id"] for o in review["items"] if o["action"] == "close"}
    shown = {json.dumps(i["key"]): i for i in items if i["kind"] == "task"}
    settle = []
    for old in review["items"]:
        if old["action"] in ("leave", "already-correct"):
            continue
        mine = [
            stories[r]
            for r in old["issues"]
            if r in stories and not stories[r]["unresolved"]
        ]
        if old["kind"] == "task":
            lines = [
                x
                for x in (items_lib.story_line(s, plan["title"], names) for s in mine)
                if x
            ]
            made = items_lib.comment_text(
                templates, old["action"], plan["iteration_id"], old["clickup_id"], lines
            )
        else:
            tokens = sorted(
                {
                    json.dumps(["task", s["new_task_feature"], s["plan_person"]])
                    for s in mine
                    if s["word"].startswith("rolled-over")
                }
            )
            extra = {
                "iteration": previous.get("title") or "The previous iteration",
                "closed": sum(
                    c in closing or c in shut
                    for c in children.get(old["clickup_id"], [])
                ),
                "links": [f"<link of {t}>" for t in tokens],
                "next": plan["title"],
            }
            made = items_lib.comment_text(
                templates,
                old["action"],
                plan["iteration_id"],
                old["clickup_id"],
                [],
                extra,
            )
        settle.append(
            {
                "id": f"s-{len(settle) + 1:02d}",
                "kind": old["action"],
                "task_id": old["clickup_id"],
                "name": old["name"],
                "reason": old["reason"],
                "text": made["text"],
                "marker": made["marker"],
                "after": sorted(
                    c for c in children.get(old["clickup_id"], []) if c in closing
                ),
                "show": items_lib.show_links(made["text"], shown),
            }
        )
    offers = []
    for h in rv["handmade"]["related"]:
        for o in h["offers"]:
            made = _handmade_text(templates, o["action"], plan, h["id"])
            offers.append(
                {
                    "id": o["id"],
                    "kind": o["action"],
                    "task_id": h["id"],
                    "text": made["text"],
                    "marker": made["marker"],
                }
            )
    code = preview_lib.plan_code(
        ctx.run_id,
        rows,
        [{k: v for k, v in s.items() if k != "show"} for s in settle],
        offers,
    )
    due_words = facts["due"]
    premises = [
        f"The items go in the list '{state.get('list_name') or 'named in the team file'}', due {due_words}.",
        f"Wanted: {sum(i['kind'] == 'feature' for i in items)} feature items and "
        f"{sum(i['kind'] == 'task' for i in items)} task items for {len(plan['stories'])} issues; "
        f"{len(rows)} are new and {len(items) - len(rows)} are already in ClickUp.",
        f"The previous iteration was read from: {previous.get('source')}.",
        "Nothing is ever deleted, and time logged on a task stays on it.",
    ]
    exist = [{"name": i["name"], "url": i["live"]["url"]} for i in items if i["live"]]
    md = preview_lib.build(
        {
            "run": ctx.run_id,
            "plan": plan,
            "rows": rows,
            "exist": exist,
            "review": review,
            "settle": settle,
            "handmade": rv["handmade"],
            "findings": rv["findings"],
            "code": code,
            "premises": premises,
            "offer_ids": [o["id"] for o in offers],
        },
        (SKILL_BASE / "templates" / "preview.md").read_text(encoding="utf-8"),
    )
    _put(run / "preview.md", md)
    _put_json(
        run / "preview.json",
        {
            "run": ctx.run_id,
            "code": code,
            "list_id": config["list_id"],
            "due_ms": di["due_ms"],
            "rows": rows,
            "exist": [i["key"] for i in items if i["live"]],
            "settle": settle,
            "handmade": offers,
            "waiting": review["unresolved"],
            "findings": rv["findings"],
        },
    )
    _mark(run, "preview")
    counts = f"creates={len(rows)} exist={len(items) - len(rows)} settle={len(settle)} handmade_offers={len(offers)}"
    ctx.line(
        "preview",
        "wait",
        run=ctx.run_id,
        code=code,
        file=str(run / "preview.md"),
        counts=counts,
    )
    ctx.say("Approval lines the approver may send back, exactly:")
    for line in preview_lib.approval_lines(
        code, bool(rows), bool(settle), [o["id"] for o in offers]
    ):
        ctx.say(f"  {line}")
    return WAIT, {
        "step": "preview",
        "outcome": "awaiting-approval",
        "preview": str(run / "preview.md"),
        "counts": counts,
        "findings": len(rv["findings"]),
        "next": f'read the preview, then: apply --run {run} --approved "<approval line>" --by {config["approver"]}',
    }


# ---------------------------------------------------------------- apply
class Record:
    """``record.jsonl``: one line before and one after each write, so a rerun makes no duplicate.

    The file is read once. A process killed inside ``add`` leaves a last line with no newline: a line that parses is
    kept and gets its newline; one that does not is cut off (the key's line before it stands) and named in
    ``notice``. Any other line that does not parse is a damaged record."""

    def __init__(self, path, ctx):
        self.path, self.ctx, self.notice = path, ctx, None
        self._last = {}
        data = path.read_bytes() if path.is_file() else b""
        if data and not data.endswith(b"\n"):
            tail = data[data.rfind(b"\n") + 1 :]
            try:
                json.loads(tail)
            except ValueError:
                data = data[: -len(tail)]
                os.truncate(path, len(data))
                self.notice = (
                    "the last line of record.jsonl was half written and was cut off"
                )
            else:
                data += b"\n"
                with open(path, "ab") as fh:
                    fh.write(b"\n")
        for raw in data.decode("utf-8").splitlines():
            if raw.strip():
                self._keep(json.loads(raw))

    def _keep(self, row):
        # an earlier version recorded a create answer with no id as created, with the id "None"
        if row.get("state") == "created" and row.get("id") in (None, "None"):
            row = {**row, "state": "unknown"}
        self._last[row["key"]] = row

    def add(self, key, state, **fields):
        row = {"at": _now_iso(self.ctx), "key": key, "state": state, **fields}
        line = json.dumps(row, sort_keys=True)
        if clickup_api.holds_token(line):
            raise ValueError("the record would hold the token")
        with open(self.path, "a", encoding="utf-8") as fh:
            fh.write(line + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        self._keep(row)

    def last(self):
        return dict(self._last)


def _parse_line(line, code, valid):
    parts = line.split(" ")
    words = parts[2:]
    if (
        len(parts) < 3
        or parts[0] != "approved"
        or not re.fullmatch(r"[0-9a-f]{12}", parts[1])
        or any(w not in valid for w in words)
        or len(set(words)) != len(words)
    ):
        raise Stop("E-CLK-APPROVAL-REFUSED")
    if parts[1] != code:
        raise Stop("E-CLK-APPROVAL-STALE")
    return words


def _department_ok(task, department):
    for field in task.get("custom_fields") or []:
        if isinstance(field, dict) and field.get("id") == department["field_id"]:
            value = field.get("value")
            if str(value) == department["option_id"]:
                return True
            for opt in (field.get("type_config") or {}).get("options") or []:
                if opt.get("id") == department["option_id"]:
                    return str(value) in (
                        str(opt.get("orderindex")),
                        str(opt.get("id")),
                    )
    return False


def _readback(task, row, parent_id, config, due):
    """The plain-English differences between a task read back and what was approved."""
    body, wrong = row["body"], []
    if task.get("name") != body["name"]:
        wrong.append("name")
    if (str(task["parent"]) if task.get("parent") else None) != parent_id:
        wrong.append("parent")
    status = (task.get("status") or {}).get("status")
    if str(status).casefold() != config["status_open"].casefold():
        wrong.append("status")
    priority = task.get("priority") or {}
    if str(priority.get("id", priority.get("priority"))) != str(config["priority"]):
        wrong.append("priority")
    tags = {t.get("name") if isinstance(t, dict) else t for t in task.get("tags") or []}
    if {t.casefold() for t in tags} != {t.casefold() for t in body["tags"]}:
        wrong.append("tags")
    if str(task.get("due_date")) != str(due):
        wrong.append("due date")
    got = sorted(
        a.get("id") if isinstance(a, dict) else a for a in task.get("assignees") or []
    )
    if got != sorted(body["assignees"]):
        wrong.append("assignee")
    if not _department_ok(task, config["department"]):
        wrong.append("department")
    return wrong


def _apply(ctx):
    a = ctx.args
    config = _use_run(ctx)
    run = ctx.run
    _need(run, "preview")
    pv, di = _load(run, "preview.json"), _load(run, "items.json")
    valid = set()
    if pv["rows"]:
        valid.add("create")
    if pv["settle"]:
        valid.add("settle")
    valid |= {o["id"] for o in pv["handmade"]}
    words = _parse_line(a.approved, pv["code"], valid)
    if a.by != config["approver"]:
        raise Stop("E-CLK-APPROVAL-REFUSED")
    lock = open(run / "apply.lock", "a", encoding="utf-8")
    try:  # the system drops this lock when the process ends, so a crash leaves nothing stale to clear
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        lock.close()
        raise Stop("E-CLK-BUSY") from None
    try:
        return _apply_locked(ctx, config, run, pv, di, words)
    finally:
        lock.close()


def _apply_locked(ctx, config, run, pv, di, words):
    a = ctx.args
    _put_json(
        run / ("approval-dry-run.json" if a.dry_run else "approval.json"),
        {
            "line": a.approved,
            "by": a.by,
            "at": _now_iso(ctx),
            "dry_run": bool(a.dry_run),
        },
    )
    do_create, do_settle = "create" in words, "settle" in words
    offers = {o["id"]: o for o in pv["handmade"] if o["id"] in words}
    actions = (pv["settle"] if do_settle else []) + list(offers.values())
    rows = pv["rows"] if do_create else []
    known = {items_lib.key_text(r["item_key"]) for r in pv["rows"]}
    if any(r.removeprefix("create:") not in known for r in a.resend or []):
        raise Stop("E-CLK-RESEND")
    if a.dry_run:
        return _dry_run(ctx, config, rows, actions)
    client = ctx.client(config)
    record = Record(run / "record.jsonl", ctx)
    if record.notice:
        ctx.say(f"- notice: {record.notice}")
    findings, urls, ids = [], {}, {}
    state = {"stopped": None}
    for item in di["items"]:
        if item["live"]:
            ids[items_lib.key_text(item["key"])] = item["live"]
            if item["kind"] == "task":
                urls[json.dumps(item["key"])] = item["live"]["url"]
    for row in pv[
        "rows"
    ]:  # items made by an earlier call count whatever the words of this line are
        made = record.last().get(f"create:{items_lib.key_text(row['item_key'])}")
        if made and made["state"] == "created":
            ids[items_lib.key_text(row["item_key"])] = {
                "id": made["id"],
                "url": made.get("url"),
            }
            if row["kind"] == "task":
                urls[json.dumps(row["item_key"])] = made.get("url")
    try:
        _create_all(ctx, client, config, rows, di, record, ids, urls, findings, state)
        if state["stopped"] is None:
            _settle_all(ctx, client, config, actions, record, urls, findings)
    except clickup_api.ClickUpError as error:
        state["stopped"] = state["stopped"] or ("E-CLK-WRITE-FAILED", error.reason)
    return _finish_apply(ctx, rows, actions, record, findings, state, config)


def _dry_run(ctx, config, rows, actions):
    lines = []
    for row in rows:
        parent = row["parent_key"]
        lines.append(
            f"POST /list/{config['list_id']}/task name={row['body']['name']!r} "
            f"parent={'the new ' + parent[0] + ' item ' + parent[1] if parent else 'none'}"
        )
    for act in actions:
        lines.append(
            f"POST /task/{act['task_id']}/comment ({act['kind']}): {act['text'].splitlines()[0]!r}"
        )
        if act["kind"] == "close":
            lines.append(
                f"PUT /task/{act['task_id']} status={config['status_closed']!r}"
            )
    _put(ctx.run / "dry-run.txt", "\n".join(lines) + "\n")
    for ln in lines:
        ctx.say(ln)
    ctx.line("apply", "ok", dry_run="yes", calls=len(lines), writes_sent=0)
    return OK, {
        "step": "apply (dry run)",
        "outcome": "dry-run",
        "counts": f"calls={len(lines)} writes_sent=0",
    }


def _live_tasks(client, config):
    tasks, complete = client.list_tasks(
        config["workspace_id"], [config["list_id"]], config["max_pages"]
    )
    if not complete:
        raise clickup_api.ClickUpError("page_cap")
    return tasks


def _still_done(client, config, act):
    """A settle action recorded done still holds on ClickUp now: its comment is there and a close reads closed."""
    try:
        status = (client.get_task(act["task_id"]).get("status") or {}).get("status")
        posted = any(
            act["marker"] in str(c.get("comment_text", ""))
            for c in client.get_comments(act["task_id"])
        )
    except clickup_api.ClickUpError:
        return False
    closed = str(status).casefold() == config["status_closed"].casefold()
    return posted and (closed or act["kind"] != "close")


def _find_live(tasks, name, parent_id):
    return [
        task
        for task in tasks
        if task.get("name") == name
        and (str(task["parent"]) if task.get("parent") else None) == parent_id
    ]


def _ours(tasks, description):
    """The first task whose description is the planned one, or ``None``."""
    return next(
        (
            t
            for t in tasks
            if items_lib.same_text(t.get("markdown_description"), description)
        ),
        None,
    )


def _create_all(ctx, client, config, rows, di, record, ids, urls, findings, state):
    prior = record.last()
    resend = {r.removeprefix("create:") for r in ctx.args.resend or []}
    live = None  # the list, read once before the first fresh create
    for row in rows:
        kt = items_lib.key_text(row["item_key"])
        name, before = row["body"]["name"], prior.get(f"create:{kt}")
        parent_id = None
        if row["parent_key"]:
            parent = ids.get(items_lib.key_text(row["parent_key"]))
            if parent is None:
                findings.append(
                    f"'{name}' was not created because its feature item does not exist"
                )
                continue
            parent_id = parent["id"]
        made = None
        if before and before["state"] == "created":
            made = {"id": before["id"], "url": before.get("url")}
        elif before and before["state"] in ("creating", "unknown") and kt not in resend:
            hits = _find_live(_live_tasks(client, config), name, parent_id)
            found = _ours(hits, row["body"]["markdown_description"])
            if found is None:
                state["stopped"] = ("E-CLK-UNCERTAIN", f"{name} (item key {kt})")
                return
            made = {"id": str(found["id"]), "url": found.get("url")}
            record.add(
                f"create:{kt}",
                "created",
                id=made["id"],
                url=made["url"],
                found="by name",
            )
        if made is None:
            # a preview from another run folder may already have made it: look in the list before any fresh create
            if live is None:
                live = _live_tasks(client, config)
            hits = _find_live(live, name, parent_id)
            found = _ours(hits, row["body"]["markdown_description"])
            if found is not None:
                made = {"id": str(found["id"]), "url": found.get("url")}
                record.add(
                    f"create:{kt}",
                    "created",
                    id=made["id"],
                    url=made["url"],
                    found="by name, already in the list",
                )
            elif (
                hits
            ):  # same name and parent, other text: not ours, and not to be made twice
                findings.append(
                    f"'{name}' was not created: a task with that name and parent is already in the list with other text; check it in ClickUp"
                )
                continue
        if made is None:
            body = dict(row["body"])
            if parent_id:
                body["parent"] = parent_id
            record.add(f"create:{kt}", "creating", name=name)
            try:
                answer = client.create_task(config["list_id"], body)
            except clickup_api.ClickUpError as error:
                record.add(
                    f"create:{kt}",
                    "unknown" if error.reason == "unknown" else "failed",
                    reason=error.reason,
                )
                state["stopped"] = ("E-CLK-WRITE-FAILED", f"{name}: {error.reason}")
                return
            if answer.get("id") in (None, ""):
                record.add(f"create:{kt}", "unknown", reason="no id in the reply")
                state["stopped"] = (
                    "E-CLK-WRITE-FAILED",
                    f"{name}: the reply held no task id",
                )
                return
            made = {"id": str(answer["id"]), "url": answer.get("url")}
            record.add(f"create:{kt}", "created", id=made["id"], url=made["url"])
            if live is not None:
                live.append({"id": made["id"], "name": name, "parent": parent_id})
        ids[kt] = made
        if row["kind"] == "task":
            urls[json.dumps(row["item_key"])] = made["url"]
        try:
            wrong = _readback(
                client.get_task(made["id"]), row, parent_id, config, di["due_ms"]
            )
        except clickup_api.ClickUpError as error:
            wrong = [f"could not be read back ({error.reason})"]
        if wrong:
            findings.append(
                f"readback of '{name}' did not match the plan: {', '.join(wrong)}"
            )


def _skey(act):
    """The record key of a settle action: the task and the kind, never the s-NN or h-NN number (a refresh renumbers those)."""
    return f"settle:{act['task_id']}:{act['kind']}"


def _settle_all(ctx, client, config, actions, record, urls, findings):
    prior, failed, closed_now = record.last(), set(), set()
    for act in actions:
        before = prior.get(_skey(act))
        if (
            before
            and before["state"] == "done"
            and _still_done(client, config, act)  # a reopened task is settled again
        ):
            continue
        if any(c in failed for c in act.get("after", [])):
            findings.append(
                f"'{act['id']}' was skipped because a task under it was not closed"
            )
            failed.add(act["task_id"])
            continue
        # the list as it is right before this close: a subtask added or reopened since must not be closed over
        live = _live_tasks(client, config) if act["kind"] == "close" else []
        open_kids = [
            str(t["id"])
            for t in live
            if act["kind"] == "close"
            and str(t.get("parent") or "") == act["task_id"]
            and not _task_row(t)["closed"]
            and str(t["id"]) not in closed_now
        ]
        if open_kids:
            findings.append(
                f"'{act['id']}' was skipped: it has a subtask that is still open ({', '.join(open_kids[:3])})"
            )
            failed.add(act["task_id"])
            continue
        text = items_lib.fill_links(act["text"], urls)
        if text is None:
            findings.append(
                f"'{act['id']}' was skipped: a link in its comment points to a task that does not exist yet"
            )
            failed.add(act["task_id"])
            continue
        record.add(_skey(act), "doing", task=act["task_id"], action=act["id"])
        try:
            have = any(
                act["marker"] in str(c.get("comment_text", ""))
                for c in client.get_comments(act["task_id"])
            )
            if not have:
                client.post_comment(act["task_id"], text)
            if act["kind"] == "close":
                task = client.get_task(act["task_id"])
                if not task.get("closed"):
                    client.update_task(
                        act["task_id"], {"status": config["status_closed"]}
                    )
            task = client.get_task(act["task_id"])
            posted = any(
                act["marker"] in str(c.get("comment_text", ""))
                for c in client.get_comments(act["task_id"])
            )
            status = (task.get("status") or {}).get("status")
            verified = True
            if (
                act["kind"] == "close"
                and str(status).casefold() != config["status_closed"].casefold()
            ):
                findings.append(f"readback of '{act['id']}': the task is not closed")
                failed.add(act["task_id"])
                verified = False
            if not posted:
                findings.append(f"readback of '{act['id']}': the comment was not found")
                verified = False
            if verified and act["kind"] == "close":
                closed_now.add(act["task_id"])
            # only a verified action is done; an unverified one is redone and rechecked on the rerun
            record.add(
                _skey(act),
                "done" if verified else "unverified",
                task=act["task_id"],
                action=act["id"],
            )
        except clickup_api.ClickUpError as error:
            record.add(_skey(act), "failed", reason=error.reason, task=act["task_id"])
            findings.append(f"'{act['id']}' failed: {error.reason}")
            failed.add(act["task_id"])


def _finish_apply(ctx, rows, actions, record, findings, state, config):
    last = record.last()
    made = sum(
        1
        for r in rows
        if last.get(f"create:{items_lib.key_text(r['item_key'])}", {}).get("state")
        == "created"
    )
    done = sum(1 for a in actions if last.get(_skey(a), {}).get("state") == "done")
    stopped = state["stopped"]
    complete = (
        stopped is None and not findings and made == len(rows) and done == len(actions)
    )
    counts = f"created={made}/{len(rows)} settled={done}/{len(actions)}"
    for f in findings:
        ctx.say(f"- finding: {f}")
    if complete:
        _mark(ctx.run, "apply")
        ctx.line("apply", "ok", counts=counts, findings=0)
        return OK, {"step": "apply", "outcome": "complete", "counts": counts}
    if stopped:
        ctx.say(f"- progress: {counts}")
        raise Stop(stopped[0], stopped[1])
    ctx.line("apply", "stop", outcome="partial", counts=counts, findings=len(findings))
    return STOP, {
        "step": "apply",
        "outcome": "partial",
        "counts": counts,
        "findings": len(findings),
        "next": "read the findings above; run apply again with the same line to finish what is left",
    }


# ---------------------------------------------------------------- resume
def _resume(ctx):
    config = _config(ctx, ctx.args.config)
    run = Path(config["state_root"]) / ctx.args.run_id
    if (
        not re.fullmatch(r"[A-Za-z0-9._-]+", ctx.args.run_id)
        or not (run / "state.json").is_file()
    ):
        raise Stop("E-CLK-RUN-NOT-FOUND")
    ctx.run, ctx.run_id = run, run.name
    steps = _state(run)["steps"]
    ctx.line(
        "resume",
        "ok",
        run=run.name,
        done=",".join(steps),
        next=_next_verb(steps),
        folder=str(run),
    )
    return OK, {"step": "resume"}


# ---------------------------------------------------------------- the command line
def _absolute(value):
    if not os.path.isabs(value):
        raise argparse.ArgumentTypeError("must be an absolute path")
    return value


def build_parser():
    parser = argparse.ArgumentParser(prog="iterclick", allow_abbrev=False)
    verbs = parser.add_subparsers(dest="verb", required=True)

    def add(name, run=True):
        sub = verbs.add_parser(name, allow_abbrev=False)
        if run:
            sub.add_argument("--run", required=True, type=_absolute)
        return sub

    intake = verbs.add_parser("intake", allow_abbrev=False)
    intake.add_argument("--plan-run", required=True, type=_absolute)
    intake.add_argument("--iteration", required=True)
    intake.add_argument("--previous")
    intake.add_argument("--config")
    add("read")
    add("derive")
    texts = add("texts")
    group = texts.add_mutually_exclusive_group(required=True)
    group.add_argument("--prepare", action="store_true")
    group.add_argument("--check", action="store_true")
    add("preview")
    apply_ = add("apply")
    apply_.add_argument("--approved", required=True)
    apply_.add_argument("--by", required=True)
    apply_.add_argument("--dry-run", action="store_true")
    apply_.add_argument("--resend", action="append")
    resume = add("resume", run=False)
    resume.add_argument("--run-id", required=True)
    resume.add_argument("--config")
    return parser


VERBS = {
    "intake": _intake,
    "read": _read,
    "derive": _derive,
    "texts": _texts,
    "preview": _preview,
    "apply": _apply,
    "resume": _resume,
}


def main(
    argv=None,
    *,
    transport=None,
    runner=None,
    sleep=time.sleep,
    now=time.time,
    home=None,
    out=None,
):
    out = out or sys.stdout
    try:
        args = build_parser().parse_args(argv)
    except SystemExit as exit_:
        return 2 if exit_.code else 0
    if (
        args.verb == "intake"
        and args.previous not in (None, "none")
        and not os.path.isabs(args.previous)
    ):
        print("usage: --previous is an absolute folder or none", file=sys.stderr)
        return 2
    ctx = Ctx(args, transport, runner, sleep, now, home, out)
    try:
        code, info = VERBS[args.verb](ctx)
    except Stop as stop:
        sentence = STOPS[stop.code] + (f": {stop.detail}" if stop.detail else "")
        ctx.line(args.verb, "stop", code=stop.code, msg=sentence)
        ctx.block(args.verb, "stopped", stop=stop.code, next_=sentence)
        return STOP
    except (ValueError, OSError) as error:
        sentence = f"{STOPS['E-CLK-STATE']}: {type(error).__name__}"
        ctx.line(args.verb, "stop", code="E-CLK-STATE", msg=sentence)
        ctx.block(args.verb, "stopped", stop="E-CLK-STATE", next_=sentence)
        return STOP
    if args.verb in ("preview", "apply"):
        ctx.block(
            info["step"],
            info["outcome"],
            info.get("preview"),
            info.get("counts", ""),
            info.get("findings", 0),
            None,
            info.get("next"),
        )
    return code


if __name__ == "__main__":
    sys.exit(main())
