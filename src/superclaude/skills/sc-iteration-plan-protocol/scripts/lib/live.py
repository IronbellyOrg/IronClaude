"""Wave 10, `live`: the read-only live check.

`live` makes one fresh read of GitHub in memory (the same read as `pull`, then `ongoing` and `carryover` on it), compares what it
holds with what the first snapshot held for every planned story and reports each difference as one line of text (`drift`: rebuild
from the wave it touches). It writes the full read `live/<stamp>.tsv` and `.json`, which `plan-writes` plans from. Every call it
makes is a read: the gh wrapper refuses a write, and the tests scan the calls.
"""

from __future__ import annotations

import hashlib
import json

from . import gh as ghmod
from . import keys as keymod
from . import rulings, selection, snapshot, state, tables, workmap

SCHEMA = "iteration-plan-live/1"
DRIFT_COLUMNS = [
    "state",
    "assignees",
    "board_value",
    "milestone",
    "open_blockers",
    "blocker_read",
    "pull_requests",
    "pr_authors",
    "branches",
    "carry",
    "picked_up",
]
NOT_ON_BOARD = "(not on the board)"  # board membership is part of the projection: no item, and an item with no Iteration, differ
NO_ITERATION = "(no iteration)"
COMPLEXITY_FIELD = "Complexity"  # the organization issue field the Pipeline rule reads, as `approved_value` reads Approved
PLAN_FILES = [
    "manifest.tsv",
    "plan/selection.tsv",
    "plan/assignment.tsv",
    "plan/themes.tsv",
]  # what the map loader reads without a guard


# ---------------------------------------------------------------- the planned keys and the projection
def planned_keys(run: state.Run, cfg: dict, issue_rows: list) -> list:
    """Every key of the plan (the map, else the selection), every open issue whose assignee set holds a `left` login, and every key an
    effective `move` ruling sends to another iteration (the plan writes that one Iteration, so the live read must see it)."""
    keys: set = set(selection.iteration_moves(rulings.read_effective(run), cfg))
    mp = run.p("plan", "map.json")
    if mp.is_file():
        keys |= set(json.loads(mp.read_text(encoding="utf-8")).get("stories", {}))
    elif run.p("plan", "selection.tsv").is_file():
        keys |= {
            r["key"]
            for r in tables.read(run.p("plan", "selection.tsv"))
            if r["in_out"] == "in"
        }
    left = {p["login"].lower() for p in cfg["people"] if p["status"] == "left"}
    keys |= {
        r["key"]
        for r in issue_rows
        if left & {a.lower() for a in r["assignees"].split(",") if a}
    }
    return sorted(keys, key=keymod.parse_key)


def projection(
    keys: list,
    issues: dict,
    board: dict,
    blocked: list,
    ongoing: dict,
    carry: set,
    authors: dict | None = None,
) -> list:
    """One row per key: the values the plan stands on. The same function reads the snapshot and the fresh read, so they compare.
    `authors` is key -> logins of the authors of the pull requests of `ongoing` (`selection.pull_authors_of`)."""
    open_by: dict = {}
    unknown: set = set()
    for b in blocked:
        if b["blocker_state"] == "unknown":
            unknown.add(b["key"])
        elif b["blocker"] and b["blocker_state"] == "open":
            open_by.setdefault(b["key"], []).append(b["blocker"])
    rows = []
    for k in keys:
        issue, og, item = issues.get(k), ongoing.get(k, {}), board.get(k)
        rows.append(
            {
                "key": k,
                "state": "open" if issue else "closed",
                "assignees": (issue or {}).get("assignees", ""),
                "board_value": NOT_ON_BOARD
                if item is None
                else (item.get("iteration") or NO_ITERATION),
                "milestone": (issue or {}).get("milestone", ""),
                "open_blockers": ",".join(
                    sorted(open_by.get(k, []), key=keymod.sort_key)
                )
                if issue
                else "",
                "blocker_read": "unknown" if k in unknown else "ok",
                "pull_requests": og.get("pull_requests", ""),
                "pr_authors": ",".join((authors or {}).get(k, [])),
                "branches": og.get("branches", ""),
                "carry": "yes" if k in carry else "no",
                "picked_up": "yes" if og.get("picked_up") == "picked-up" else "no",
            }
        )
    return rows


def snapshot_projection(run: state.Run, keys: list) -> list:
    """The projection of what the plan was built on: the wave 1 files."""

    def by_key(name):
        return (
            {r["key"]: r for r in tables.read(run.p(name))}
            if run.p(name).is_file()
            else {}
        )

    blocked = (
        tables.read(run.p("blocked-by.tsv"))
        if run.p("blocked-by.tsv").is_file()
        else []
    )
    return projection(
        keys,
        by_key("issues.tsv"),
        by_key("board.tsv"),
        blocked,
        by_key("ongoing.tsv"),
        set(by_key("carryover.tsv")),
        selection.pull_authors(run, by_key("ongoing.tsv")),
    )


def drift(old: list, new: list, new_issues: list) -> list:
    """The differences between two projections, one line each, as the session would read them."""
    was = {r["key"]: r for r in old}
    out = []
    for r in new:
        before = was.get(r["key"])
        if before is None:
            out.append(f"{r['key']}: not in the earlier read")
            continue
        for c in DRIFT_COLUMNS:
            if before[c] != r[c]:
                out.append(
                    f"{r['key']}: {c} was {before[c] or 'empty'} and is {r[c] or 'empty'}"
                )
    return out + [f"{k}: opened since the snapshot" for k in new_issues]


def missing_plan_files(run: state.Run) -> list:
    return [f for f in PLAN_FILES if not run.p(*f.split("/")).is_file()]


def hard_edges(run: state.Run, cfg: dict, facts: dict) -> list:
    """(story, prerequisite) for every `hard` edge of the plan, taken from the loader that built the plan's map."""
    return sorted(
        {
            (e["from"], e["to"])
            for e in workmap.load_inputs(run, cfg, facts).edges
            if e["kind"] == "hard"
        }
    )


def route_of(run: state.Run, cfg: dict, assignment: dict, key: str) -> str:
    ruled = rulings.latest(run, "launch", key)
    if ruled:
        return ruled["value"]
    person = next(
        (
            p
            for p in cfg["people"]
            if p["id"] == (assignment.get(key) or {}).get("person")
        ),
        None,
    )
    return (person or {}).get("launch", "watcher")


def trigger_time(g: ghmod.Gh, repo: str, number: int, label: str) -> str:
    """The time of the latest `labeled` event of the trigger label, `unknown` when the read is refused."""
    try:
        pages = (
            g.api_json(
                f"repos/{repo}/issues/{int(number)}/events?per_page=100", paginate=True
            )
            or []
        )
    except ghmod.GhError:
        return "unknown"
    events = [e for page in pages for e in (page if isinstance(page, list) else [page])]
    times = [
        str(e.get("created_at", ""))
        for e in events
        if e.get("event") == "labeled" and (e.get("label") or {}).get("name") == label
    ]
    return max(times) if times else ""


def approved_value(issue: dict, field: str) -> str:
    """The value of the organization issue field `Approved` on one issue, read the way the watcher reads it: the `issue_field_values` of the
    issue payload, each with an `issue_field_name` and a `single_select_option`. `unknown` when the payload carries no such list."""
    values = issue.get("issue_field_values")
    if not isinstance(values, list):
        return "unknown"
    for e in values:
        if e.get("issue_field_name") == field:
            return str((e.get("single_select_option") or {}).get("name") or "")
    return ""


def owner_counts(cfg: dict, out: dict, label: str) -> dict:
    """Each person's open issues that carry the trigger label (the watcher's readiness read)."""
    labelled = [
        r for r in out["issues"] if label in [x for x in r["labels"].split(",") if x]
    ]
    return {
        p["id"]: sum(
            1
            for r in labelled
            if p["login"].lower() in {a.lower() for a in r["assignees"].split(",") if a}
        )
        for p in cfg["people"]
    }


# ---------------------------------------------------------------- the read
def read(run: state.Run, cfg: dict, facts: dict, g: ghmod.Gh, stamp: str) -> dict:
    """Everything `live` reads and derives; nothing is written here."""
    out = snapshot.pull(g, cfg, facts, stamp)
    ongoing = {r["key"]: r for r in snapshot.ongoing_rows(g, cfg, facts, out["json"])}
    carry = {
        r["key"]
        for r in snapshot.carryover_rows(g, cfg, facts, out["json"], out["board"])
    }
    issues = {r["key"]: r for r in out["issues"]}
    board = {b["key"]: b for b in out["board"]}
    in_scope = {r["key"] for r in cfg["repositories"] if r["in_scope"]}
    keys = planned_keys(run, cfg, out["issues"])
    moved = selection.iteration_moves(rulings.read_effective(run), cfg)
    authors = selection.pull_authors_of(out["json"]["pulls.json"], ongoing)
    rows = projection(keys, issues, board, out["blocked_by"], ongoing, carry, authors)
    known_before = (
        {r["key"] for r in tables.read(run.p("keys.tsv"))}
        if run.p("keys.tsv").is_file()
        else set()
    )
    new_issues = sorted(
        (
            r["key"]
            for r in out["keys"]
            if keymod.parse_key(r["key"])[0] in in_scope
            and r["key"] not in known_before
        ),
        key=keymod.parse_key,
    )
    label = (facts.get("release") or {}).get("trigger_label", "")
    assignment = (
        {r["key"]: r for r in tables.read(run.p("plan", "assignment.tsv"))}
        if run.p("plan", "assignment.tsv").is_file()
        else {}
    )
    edges = hard_edges(run, cfg, facts)
    fields = {(f["key"], f["field"]): f["value"] for f in out["fields"]}
    pipeline_f = (cfg.get("release") or {}).get("pipeline_field", "")
    approved_f = (cfg.get("release") or {}).get("approved_field", "")
    ready = {
        k: bool(
            (facts["repositories"].get(k) or {}).get("watched")
            and (facts["repositories"].get(k) or {}).get("watcher_ready")
        )
        for k in in_scope
    }
    detail = []
    for r in rows:
        k = r["key"]
        issue = issues.get(k)
        watcher = (
            bool(issue)
            and k not in moved
            and bool(label)
            and ready.get(keymod.parse_key(k)[0], False)
            and route_of(run, cfg, assignment, k) == "watcher"
        )
        repo = next(
            (
                c["repo"]
                for c in cfg["repositories"]
                if c["key"] == keymod.parse_key(k)[0]
            ),
            "",
        )
        has_label = bool(issue) and label in [
            x for x in issue["labels"].split(",") if x
        ]
        detail.append(
            {
                "key": k,
                "state": r["state"],
                "assignees": r["assignees"],
                "board_value": r["board_value"],
                "labels": (issue or {}).get("labels", ""),
                "watcher": "yes" if watcher else "no",
                "pipeline": fields.get((k, pipeline_f), "") if watcher else "",
                "status": (board.get(k) or {}).get("status", "") if watcher else "",
                "approved": approved_value(out["json"]["issues.json"][k], approved_f)
                if watcher and approved_f
                else "",
                "complexity": approved_value(
                    out["json"]["issues.json"][k], COMPLEXITY_FIELD
                )
                if issue
                else "",
                "trigger_labeled_at": trigger_time(
                    g, repo, keymod.parse_key(k)[1], label
                )
                if watcher and has_label
                else "",
                "open_blockers": r["open_blockers"],
                "blocker_read": r["blocker_read"],
                "hard_prereqs": ",".join(
                    f"{b}:{'open' if b in issues else 'closed'}"
                    for a, b in edges
                    if a == k
                ),
            }
        )
    return {
        "rows": rows,
        "detail": detail,
        "new_issues": new_issues,
        "owner_counts": owner_counts(cfg, out, label) if label else {},
    }


def _digest(run: state.Run) -> dict:
    """What the plan stood on when the read was made: a later build or ruling makes the read stale."""

    def sha(path):
        return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else ""

    return {"map": sha(run.p("plan", "map.json")), "rulings": sha(run.p("rulings.tsv"))}


def write(
    run: state.Run, result: dict, stamp: str, now_iso: str, drift_lines: list
) -> list:
    """Write the full read: `live/<stamp>.tsv` and `.json`. Returns the files."""
    folder = run.p("live")
    folder.mkdir(exist_ok=True)
    tables.write(folder / f"{stamp}.tsv", result["detail"], "live-read.tsv")
    doc = {
        "schema": SCHEMA,
        "stamp": stamp,
        "read_at": now_iso,
        "owner_trigger_counts": result["owner_counts"],
        "opened_since_snapshot": result["new_issues"],
        "drift": drift_lines,
        "plan_digest": _digest(run),
    }
    (folder / f"{stamp}.json").write_text(
        json.dumps(doc, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return [f"live/{stamp}.tsv", f"live/{stamp}.json"]


def reads_in_order(run: state.Run) -> list:
    """The full-read files, oldest first: by stamp, and by the number after it when two reads share a second."""

    def order(f):
        base, _, n = f.stem.partition("-")
        return base, int(n or 1)

    return (
        sorted(run.p("live").glob("*.json"), key=order)
        if run.p("live").is_dir()
        else []
    )


def stale_reason(run: state.Run) -> str | None:
    """`E-ITER-LIVE-STALE`: the newest live read is missing, the map or the rulings changed after it, or it found drift (rebuild from
    the wave the drift touches, then read again)."""
    reads = reads_in_order(run)
    if not reads:
        return "there is no live read: run live first"
    last = json.loads(reads[-1].read_text(encoding="utf-8"))
    now = _digest(run)
    changed = [k for k in now if last.get("plan_digest", {}).get(k) != now[k]]
    if changed:
        return f"{', '.join(changed)} changed after the last live read: run live again"
    if last.get("drift"):
        return f"the last live read found drift ({last['drift'][0]}): rebuild from the wave it touches, then run live again"
    return None
