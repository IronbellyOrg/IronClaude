"""The approval brief (`brief`, design sections 10 and 11) and the approval line (`ruling approve`, DV1).

The brief is built whole from run files by a class B template (`templates/build/approval-brief.md`), from what the plan writes, what
the review left open and what the live read shows now. `check_brief` is the self-check: a brief that lacks a part the design requires is
refused, never written. The approval line is the one exact line the approver answers with, bound to the plan code. Standard library only.

What the approval checks do not prove: they stop mistakes and stale previews, but they do not prove that a person
approved, because the calling agent supplies every value they compare. The protection is the skill's instructions and
the account that is allowed to write.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

from . import (
    config,
    live,
    planrecord,
    render,
    state,
    tables,
    writeplan,
)
from . import keys as keymod

SKILL_BASE = state.SKILL_BASE
TEMPLATE = SKILL_BASE / "templates" / "build" / "approval-brief.md"
with open(SKILL_BASE / "data" / "thresholds.json", encoding="utf-8") as _fh:
    WATCHER = json.load(_fh)["watcher"]

OPENING = (
    "A yes lets `apply --approved` write the rows listed below to GitHub, in the order shown, with `approved` last for each story the watcher may start "
    "and only from the writer account."
)
REVIEWER_LINE = (
    "every reviewer runs on the same model as the workers, the one `model:` line of `iterplan-worker`; their independence rests on a fresh "
    "context and a different prompt; this differs from the review panel's rule that a reviewer be of a different model class; you may decide otherwise"
)
WATCHER_LABELS = (
    "Models:",
    "Writes:",
    "Pipeline level of each story:",
    "Deferred by the label cap:",
    "Held back by a prerequisite:",
    "Repositories not watcher-ready:",
    "Left to a person:",
)
WATCHER_PHRASES = (
    "From the moment `Approved` is set on an issue",
    "may start an agent on that issue",
    "`Worktree` stops",
    "`Full` runs",
    "`Full Submit` also",
    "coordinator must be running",
    "`without approved`",
)
PIPELINE_LINE = re.compile(
    r"(?m)^- .+: .+ \(kind .+, size .+, gate .+, architecture change .+\)$"
)  # a story's level, its reason and the four card facts
LEFT_ALONE_HEADING = "## Left alone"


class BriefError(Exception):
    """A refusal of `brief` or of `ruling approve`: the error code (empty for a plain failed check), the exit code and, for a wait, its line."""

    def __init__(self, code: str, message: str, exit_code: int, wait: str = ""):
        self.code, self.message, self.exit_code, self.wait = (
            code,
            message,
            exit_code,
            wait,
        )
        super().__init__(f"{code}: {message}")


# ---------------------------------------------------------------- reading what the brief stands on
class Read:
    """Everything one brief reads, taken from the run files once."""

    def __init__(self, run: state.Run, cfg: dict, facts: dict, root: str):
        self.run, self.cfg, self.facts = run, cfg, facts
        self.data = json.loads(run.p("plan", "map.json").read_text(encoding="utf-8"))
        self.keys = {r["key"]: r for r in tables.read(run.p("keys.tsv"))}
        newest = live.reads_in_order(run)[-1]
        rows = {
            r["key"]: r
            for r in tables.read(newest.with_suffix(".tsv"), "live-read.tsv")
        }
        counts = json.loads(newest.read_text(encoding="utf-8")).get(
            "owner_trigger_counts", {}
        )
        self.inp = writeplan.load_inputs(run, cfg, facts, rows, counts)
        self.plan = writeplan.build(self.inp)
        self.rows = self.plan.rows
        self.shim = SimpleNamespace(cfg=cfg, keys=self.keys)
        self.people = {p["id"]: p for p in cfg["people"]}
        self.models = models_text(run, root)

    def mark(self, key: str) -> str:
        return planrecord.mark(key)

    def name(self, pid: str) -> str:
        return self.people[pid]["name"] if pid in self.people else pid


def models_text(run: state.Run, root: str) -> str:
    """The models used (D12): the session's, from the run record, and the worker agent's `model:` line."""
    m = re.search(r"^Models: session=([^;]*);", state.record_text(run), re.M)
    session = (m.group(1).strip() if m else "") or "not reported"
    worker = "not reported"
    try:
        agent = next(
            (
                p
                for p in (
                    Path(root) / ".claude" / "agents" / "iterplan-worker.md",
                    Path.home() / ".claude" / "agents" / "iterplan-worker.md",
                    # the agent folder beside this skill's own folder (src/superclaude, ~/.claude or a project .claude)
                    state.SKILL_BASE.parents[1] / "agents" / "iterplan-worker.md",
                )
                if p.is_file()
            ),
            None,
        )
        found = (
            re.search(
                r"^model:\s*(\S+)\s*$", open(agent, encoding="utf-8").read(), re.M
            )
            if agent
            else None
        )
        worker = found.group(1) if found else worker
    except OSError:
        pass
    return f"session {session}; workers and reviewers {worker}"


# ---------------------------------------------------------------- the parts
def first_line(plan_code: str, models: str) -> str:
    return f"Plan code {plan_code}. Models: {models}. Reviewer model: {REVIEWER_LINE}."


def write_counts(rows: list) -> Counter:
    """Rows by write kind that a call would write: re-read rows and left-alone rows are never written, so they are not counted."""
    return Counter(r["kind"] for r in rows if writeplan.classify(r) == "write")


def counts_text(rows: list) -> str:
    c = write_counts(rows)
    return (
        ", ".join(
            f"{k} {c[k]}"
            for k in writeplan.RELEASE["write_order_per_story"]
            if c.get(k)
        )
        or "none"
    )


def story_routes(r: Read) -> dict:
    return {row["story key"]: row["launch"] for row in r.rows}


def watcher_keys(r: Read) -> list:
    return sorted(
        (k for k, v in story_routes(r).items() if v == "watcher"), key=keymod.parse_key
    )


def pipeline_lines(r: Read) -> list:
    out = []
    for key in watcher_keys(r):
        row = next(
            (x for x in r.rows if x["story key"] == key and x["kind"] == "pipeline"),
            None,
        )
        card = r.inp.cards[key]
        facts = f"kind {card.get('kind', 'unknown')}, size {card.get('size', 'unknown')}, gate {render.fenced(card.get('gate', 'none')) or 'none'}, architecture change {card.get('architecture-change', 'none')}"
        if row:
            out.append(
                f"{r.mark(key)}: {render.untrusted_title(row['desired'])}, because {row['reason']} ({facts})"
            )
        else:
            out.append(f"{r.mark(key)}: no Pipeline row is planned ({facts})")
    return out


def held_back(r: Read) -> list:
    return sorted(
        {
            ln.split(":")[0]
            for ln in r.plan.start_left
            if "start left to a person: waits for" in ln
        },
        key=keymod.parse_key,
    )


def left_to_person(r: Read) -> list:
    out = []
    for ln in r.plan.start_left:
        key, _, why = ln.partition(": start left to a person: ")
        if not why.startswith("waits for"):
            out.append(f"{r.mark(key)}: {why}")
    return out


def not_ready(r: Read) -> list:
    out = []
    for key, info in sorted(r.facts.get("repositories", {}).items()):
        if info.get("watched") and not info.get("watcher_ready"):
            out.append(f"{key}: {'; '.join(info.get('reasons') or ['not ready'])}")
    return out


def watcher_paragraph(r: Read) -> str:
    """The paragraph that must carry any plan with a story on the `watcher` route (DV6, G12)."""
    per_cycle, per_day = WATCHER["starts_per_cycle"], WATCHER["starts_per_24_hours"]
    head = (
        f"From the moment `Approved` is set on an issue, the issue watcher on its owner's machine may start an agent on that issue in its next cycle, "
        f"at most {per_cycle} start per cycle and {per_day} per 24 hours, at the Pipeline level shown for each story below. `Worktree` stops at the plan "
        "boundary until a person approves the plan; `Full` runs every step including `/sc:implement` but makes no commit or push; `Full Submit` also "
        "commits, pushes the branch and opens the pull request, and never merges. The repository's coordinator must be running, or the agents the watcher "
        "starts wait: nothing starts for a claimed issue while it is down. Approving with `without approved` writes everything else and leaves each start to a person."
    )
    return "\n\n".join(
        [
            head,
            f"Models: {r.models}",
            f"Writes: {counts_text(r.rows)}",
            "Pipeline level of each story:\n" + planrecord.bullets(pipeline_lines(r)),
            "Deferred by the label cap: "
            + (", ".join(r.mark(k) for k in r.plan.deferred) or "none"),
            "Held back by a prerequisite: "
            + (", ".join(r.mark(k) for k in held_back(r)) or "none"),
            "Repositories not watcher-ready: " + ("; ".join(not_ready(r)) or "none"),
            "Left to a person:\n" + planrecord.bullets(left_to_person(r)),
        ]
    )


def what_yes_writes(r: Read) -> str:
    routes = story_routes(r)
    restricted = [
        f"{row['kind']} on {r.mark(row['story key'])}"
        for row in r.rows
        if writeplan.classify(row) == "write" and row["restricted"] == "yes"
    ]
    launch = [
        f"{r.mark(k)}: {'watcher' if v == 'watcher' else 'manual, claim it by hand'}"
        for k, v in sorted(routes.items(), key=lambda kv: keymod.parse_key(kv[0]))
    ]
    parts = [
        OPENING,
        f"Rows by write kind (rows that only read a value already at the plan, and rows left alone, are not counted): {counts_text(r.rows)}.",
        "Restricted rows (the writer lacks the permission; the plan keeps them as questions for the owner): "
        + (", ".join(restricted) or "none")
        + ".",
        "Launch route of each story:\n" + planrecord.bullets(launch),
        "A recorded `move` ruling to an iteration writes the Iteration of that one issue at `apply`, over the value now set; it starts nothing.",
    ]
    if watcher_keys(r):
        parts.append(watcher_paragraph(r))
    return "\n\n".join(parts)


def decisions(r: Read, plan_code: str) -> str:
    items = []
    for ln in r.plan.escalations:
        if "start left to a person" in ln:
            items.append(
                f"{ln}\n  - Yes, clear it: change what the line names (a ruling, or the value by hand on GitHub), then rebuild, run `live` and review again.\n"
                "  - No, leave it: the story is left to a person and gets no `approved` row."
            )
        else:
            items.append(
                f"{ln}\n  - Yes: move it on the board by hand, then run `live` again.\n  - No: the next plan selects it out as `other-iteration`."
            )
    return "\n".join(f"- {i}" for i in items) if items else "None."


def left_alone_section(r: Read) -> str:
    rows = [x for x in r.rows if writeplan.classify(x) == "left-alone"]
    if not rows:
        return ""
    lines = []
    for x in rows:
        who = r.mark(x["story key"])
        if x["kind"] == "assignee-add":
            others = [
                a
                for a in x["observed before"].split(",")
                if a and a.lower() != x["desired"].lower()
            ] or [x["observed before"]]
            lines += [
                f"story {who} still has {a} assigned; ruling `assignee-remove` would clear it (blocks Approved: {x['blocks approved']})"
                for a in others
            ]
        else:
            lines.append(
                f"{who}: the {x['kind']} is already set to {render.untrusted_title(x['observed before'])}; the plan wanted {render.untrusted_title(x['desired'])}; left alone (blocks Approved: {x['blocks approved']})"
            )
    return f"\n{LEFT_ALONE_HEADING}\n\n" + planrecord.bullets(lines) + "\n"


def features_and_tasks(r: Read) -> str:
    d, st = r.data, r.data["stories"]
    theme_rows = [
        [
            render.fenced(t["theme"]),
            t["feature"],
            t["reason"],
            r.name(t["owner"]) if t.get("owner") else "none",
            len(t["stories"]),
        ]
        for t in d.get("themes", [])
    ]
    shared = []
    for t in d.get("themes", []):
        owners = sorted({st[k]["owner"] for k in t["stories"] if k in st})
        if len(owners) > 1:
            rules = sorted(
                {st[k].get("split_rule") or "none" for k in t["stories"] if k in st}
            )
            shared.append(
                f"theme {render.fenced(t['theme'])} is shared by {', '.join(r.name(o) for o in owners)}; split rule: {'; '.join(rules)}"
            )
    tasks = [
        [t["person"] and r.name(t["person"]), t["id"], t["feature"], t["stories"]]
        for t in sorted(d.get("tasks", []), key=lambda t: (t["person"], t["id"]))
    ]
    merges = [
        f"task {a} would merge into {b}; it happens only on a task-merge ruling"
        for a, b in d.get("task_merge_proposals", {}).items()
        if not any(m["task"] == a for m in d.get("task_merges", []))
    ]
    return "\n\n".join(
        [
            planrecord.table(
                ["Theme", "Feature", "Reason", "Proposed owner", "Stories"], theme_rows
            ),
            "Themes in Other:\n"
            + planrecord.bullets(
                [
                    render.fenced(t["theme"])
                    for t in d.get("themes", [])
                    if t["feature"] == "other"
                ]
            ),
            "Themes placed by meaning, offered as additions to `features[].themes`:\n"
            + planrecord.bullets(
                [
                    f"feature {t['feature']}: add the theme {render.fenced(t['theme'])}"
                    for t in d.get("themes", [])
                    if t["reason"] == "meaning"
                ]
            ),
            "Tasks by person:\n"
            + planrecord.table(["Person", "Task", "Feature", "Stories"], tasks),
            "Themes shared by several people:\n" + planrecord.bullets(shared),
            "Proposed task merges:\n" + planrecord.bullets(merges),
        ]
    )


def approval_line(run: state.Run) -> str:
    return f"approved ap-{run.id}-plan-{state.plan_code(run)}"


def your_answer(r: Read) -> str:
    base = approval_line(r.run)
    return "\n\n".join(
        [
            "Answer with exactly this line, typed by you (or quoted by a coordinator, with the coordinator's name):",
            f"`{base}`",
            "It may be followed by `without <kind>[,<kind>]` (the write kinds you drop). Anything else is refused. A ruling or a rebuild after you answer "
            "changes the plan code, and the answer no longer matches.",
        ]
    )


# ---------------------------------------------------------------- the whole brief and its self-check
def build(r: Read) -> str:
    code = state.plan_code(r.run)
    values = {
        "FIRST_LINE": first_line(code, r.models),
        "ITERATION": render.untrusted_title(
            r.data.get("iteration") or r.facts["iteration"]["title"]
        ),
        "RUN_ID": r.run.id,
        "WHAT_YES_WRITES": what_yes_writes(r),
        "DECISIONS": decisions(r, code),
        "LEFT_ALONE_SECTION": left_alone_section(r),
        "FEATURES_AND_TASKS": features_and_tasks(r),
        "YOUR_ANSWER": your_answer(r),
    }
    text = planrecord.fill(TEMPLATE.read_text(encoding="utf-8"), values)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return planrecord.finish(r.shim, text)


def check_brief(
    text: str, plan_code: str, watcher_stories: int, left_alone: bool
) -> list:
    """What a brief lacks: the plan code, the models and the reviewer-model statement in its first line, the opening sentence about what a yes lets `apply` write, the watcher
    paragraph when a story is on the watcher route and the Left alone section when the write plan holds a left-alone row."""
    problems = []
    first = text.split("\n", 1)[0]
    if f"Plan code {plan_code}" not in first:
        problems.append("the first line does not hold the plan code")
    if "Models:" not in first or "workers and reviewers" not in first:
        problems.append("the first line does not name the models")
    if "different model class" not in first or "same model as the workers" not in first:
        problems.append("the first line does not carry the reviewer-model statement")
    if OPENING not in text:
        problems.append(
            "the part on what yes writes does not open with the sentence about what a yes lets `apply` write"
        )
    if watcher_stories:
        missing = [
            label
            for label in WATCHER_LABELS
            if not re.search(rf"(?m)^{re.escape(label)}", text)
        ]  # at the start of a line: the first line holds `Models:` too
        missing += [phrase for phrase in WATCHER_PHRASES if phrase not in text]
        if missing:
            problems.append(
                "a story is planned on the watcher route but the watcher paragraph is missing or incomplete: "
                + ", ".join(missing)
            )
        shown = len(PIPELINE_LINE.findall(text))
        if shown != watcher_stories:
            problems.append(
                f"the watcher paragraph shows {shown} story lines with a Pipeline level, its reason and the four card facts, but {watcher_stories} stories are on the watcher route"
            )
    if left_alone and LEFT_ALONE_HEADING not in text:
        problems.append(
            "the write plan holds a left-alone row but the brief has no 'Left alone' section"
        )
    return problems


# ---------------------------------------------------------------- the approval line
APPROVAL = re.compile(
    r"^approved ap-(?P<run>\S+?)-plan-(?P<code>[0-9a-f]{12})(?P<rest>(?: \S+)*)$"
)


def parse_line(message: str, channel: str) -> dict:
    """The parts of the exact approval line; anything but the exact line is E-ITER-APPROVAL-REFUSED. A relayed line may be quoted."""
    text = message.strip()
    if (
        channel == "relay"
        and len(text) > 1
        and text[0] == text[-1]
        and text[0] in "\"'"
    ):
        text = text[1:-1].strip()
    m = APPROVAL.match(text)
    if not m:
        raise BriefError(
            "E-ITER-APPROVAL-REFUSED",
            "the message is not the exact approval line: approved ap-<run id>-plan-<plan code>, then optionally `without <kind>[,<kind>]`",
            4,
        )
    rest = m.group("rest").split()
    out = {"line": text, "run": m.group("run"), "code": m.group("code"), "without": []}
    if rest[:1] == ["without"]:
        if len(rest) < 2:
            raise BriefError(
                "E-ITER-APPROVAL-REFUSED", "`without` needs a list of write kinds", 4
            )
        out["without"] = rest[1].split(",")
        bad = [k for k in out["without"] if k not in config.WRITE_KINDS]
        if bad:
            raise BriefError(
                "E-ITER-APPROVAL-REFUSED",
                f"`without` names {', '.join(bad)}, which is not a write kind ({', '.join(config.WRITE_KINDS)})",
                4,
            )
        rest = rest[2:]
    if rest:
        raise BriefError(
            "E-ITER-APPROVAL-REFUSED",
            f"the line has words after the allowed parts: {' '.join(rest)}",
            4,
        )
    return out


def approval_current(run: state.Run) -> dict | None:
    """The newest approval row whose recorded plan code is the plan code now (a ruling after approval makes it None)."""
    p = run.p("approvals.tsv")
    if not p.is_file():
        return None
    now = state.plan_code(run)
    rows = [r for r in tables.read(p) if r["plan_code"] == now]
    return rows[-1] if rows else None
