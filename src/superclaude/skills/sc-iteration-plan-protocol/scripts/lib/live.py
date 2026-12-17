"""Wave 10, `live` (REQ 7.5, design 8): the read-only live check.

`live` makes one fresh read of GitHub in memory (the same read as `pull`, then `ongoing` and `carryover` on it), keeps the plan projection
`live/plan-facts.tsv` (state, assignees, board value, milestone, open blockers, pull requests, their authors and the branch names of the work, carry, picked-up: no stamps), and writes the full
read `live/<stamp>.tsv` and `.json` (never a wave input). It rewrites the projection only when its bytes change. A difference from what the
plan was built on is drift (`E-ITER-LIVE-DRIFT`). Every call it makes is a read: the gh wrapper refuses a write, and the tests scan the calls.
"""

from __future__ import annotations

import hashlib
import json

from . import gh as ghmod
from . import keys as keymod
from . import rulings, selection, snapshot, state, tables, workmap

SCHEMA = "iteration-plan-live/1"
FACT_COLUMNS = [
    "key",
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
    "evidence",
]
DRIFT_COLUMNS = [c for c in FACT_COLUMNS if c != "evidence"]
NOT_ON_BOARD = "(not on the board)"  # board membership is part of the projection: no item, and an item with no Iteration, differ
NO_ITERATION = "(no iteration)"
COMPLEXITY_FIELD = "Complexity"  # the organization issue field the Pipeline rule reads, as `approved_value` reads Approved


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
        issue, og = issues.get(k), ongoing.get(k, {})
        item = board.get(k)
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
                "evidence": og.get("evidence", ""),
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


def drift(
    old: list,
    new: list,
    new_issues: list,
    ok_new: frozenset = frozenset(),
    skip: tuple = (),
) -> list:
    """The differences between two projections, one line each, as the session would read them.

    A key in `ok_new` (one a `move` ruling just added to the read) is not drift when the earlier read lacks it. A column in `skip`
    is not compared: the earlier file was made without it (`lacked_columns`), so its empty cells say nothing."""
    was = {r["key"]: r for r in old}
    out = []
    for r in new:
        before = was.get(r["key"])
        if before is None:
            if r["key"] not in ok_new:
                out.append(f"{r['key']}: not in the earlier read")
            continue
        for c in DRIFT_COLUMNS[1:]:
            if c not in skip and before[c] != r[c]:
                out.append(
                    f"{r['key']}: {c} was {before[c] or 'empty'} and is {r[c] or 'empty'}"
                )
    out += [f"{k}: opened since the snapshot" for k in new_issues]
    return out


# ---------------------------------------------------------------- the extra reads of the watcher stories
PLAN_FILES = [
    "manifest.tsv",
    "plan/selection.tsv",
    "plan/assignment.tsv",
    "plan/themes.tsv",
]  # what the map loader reads without a guard


def missing_plan_files(run: state.Run) -> list:
    return [f for f in PLAN_FILES if not run.p(*f.split("/")).is_file()]


def hard_edges(run: state.Run, cfg: dict, facts: dict) -> list:
    """(story, prerequisite) for every `hard` edge of the plan, taken from the loader that built the plan's map: the card rulings are applied
    and every source (cards, `buckets.md`, link report rows, blocked-by links, `dependency` rulings) is read there, never here."""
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


# ---------------------------------------------------------------- the verb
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
    release = facts.get("release") or {}
    label = release.get("trigger_label", "")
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
    rules = {
        k: str((facts["repositories"].get(k) or {}).get("approver_rule", ""))
        for k in in_scope
    }
    detail = []
    for r in rows:
        k = r["key"]
        issue = issues.get(k)
        watcher = (
            bool(issue)
            and k
            not in moved  # a moved story is out of the plan: only its Iteration is written, by hand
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
        number = keymod.parse_key(k)[1]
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
                "approver_rule": rules.get(keymod.parse_key(k)[0], ""),
                "complexity": approved_value(
                    out["json"]["issues.json"][k], COMPLEXITY_FIELD
                )
                if issue
                else "",
                "trigger_labeled_at": trigger_time(g, repo, number, label)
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
) -> tuple:
    """Write the full read and, only when its bytes change, the plan projection. Returns (files written, projection changed)."""
    folder = run.p("live")
    folder.mkdir(exist_ok=True)
    tables.write(folder / f"{stamp}.tsv", result["detail"], "live-read.tsv")
    (folder / f"{stamp}.json").write_text(
        json.dumps(
            {
                "schema": SCHEMA,
                "stamp": stamp,
                "read_at": now_iso,
                "owner_trigger_counts": result["owner_counts"],
                "opened_since_snapshot": result["new_issues"],
                "drift": drift_lines,
                "plan_digest": _digest(run),
                "rulings_seen": sorted(r["id"] for r in rulings.read_all(run)),
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    files = [f"live/{stamp}.tsv", f"live/{stamp}.json"]
    target = folder / "plan-facts.tsv"
    # A key that left the plan (selected out, moved) keeps its last row: a rebuild of the selection reads it, so the key must not come
    # back in from the first snapshot. Only keys this read covers are replaced.
    now_keys = {r["key"] for r in result["rows"]}
    lacked = lacked_columns(
        run
    )  # before the write below gives the file its full header
    kept = [r for r in (previous_projection(run) or []) if r["key"] not in now_keys]
    if (
        lacked and kept
    ):  # a kept row of an older file did not record these columns: the first snapshot's values stand for them
        snap = {r["key"]: r for r in snapshot_projection(run, [r["key"] for r in kept])}
        kept = [{**r, **{c: snap[r["key"]][c] for c in lacked}} for r in kept]
    merged = sorted(result["rows"] + kept, key=lambda r: keymod.parse_key(r["key"]))
    changed = tables.write(
        target, merged, "plan-facts.tsv"
    )  # False and untouched when the bytes are the same
    if changed:
        files.append("live/plan-facts.tsv")
    return files, changed


def previous_projection(run: state.Run) -> list | None:
    p = run.p("live", "plan-facts.tsv")
    return tables.read(p) if p.is_file() else None


def lacked_columns(run: state.Run) -> list:
    """The columns that the projection file of this run was made without (a run folder of an earlier build): their cells read empty,
    but empty there means "not recorded", not "none"."""
    return tables.lacked(run.p("live", "plan-facts.tsv"))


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


UNANSWERED = "; not yet answered by a rebuild of the map or a ruling"


def unanswered_drift(run: state.Run) -> list:
    """The drift lines the newest live read recorded that nothing has answered: the plan was built on the old data. A change of the map
    answers all of them; a ruling added since the read answers only the lines of the stories it names by its key (the part before a colon,
    so a `WEB-12:size` card ruling names WEB-12). A read made before `rulings_seen` was recorded keeps the older rule: any change of the
    rulings answers all of them."""
    reads = reads_in_order(run)
    if not reads:
        return []
    last = json.loads(reads[-1].read_text(encoding="utf-8"))
    lines = list(last.get("drift") or [])
    then, now = last.get("plan_digest") or {}, _digest(run)
    if then.get("map") != now["map"]:
        return []
    if then.get("rulings") == now["rulings"]:
        return lines
    seen = last.get("rulings_seen")
    if seen is None:
        return []
    named = {
        r["key"].partition(":")[0] for r in rulings.read_all(run) if r["id"] not in seen
    }
    return [ln for ln in lines if _what(ln)[0] not in named]


def _what(line: str) -> tuple:
    """(story key, what the line is about): the field of a `<key>: <field> was X and is Y` line, else the text after the key."""
    key, _, rest = line.removesuffix(UNANSWERED).partition(": ")
    return key, rest.partition(" was ")[0]


def with_unanswered(lines: list, earlier: list) -> list:
    """`lines` (the drift of this read) followed by the earlier unanswered lines that this read has no line of the same story and field for,
    each marked as not yet answered. The projection was rewritten by the earlier read, so this read alone cannot see them; a new line for
    one field of a story does not hide an earlier unanswered line for another field of it."""
    seen = {_what(ln) for ln in lines}
    return lines + [
        ln if ln.endswith(UNANSWERED) else ln + UNANSWERED
        for ln in earlier
        if _what(ln) not in seen
    ]


def stale_reason(run: state.Run) -> str | None:
    """`E-ITER-LIVE-STALE`: the newest live read is missing, the map or the rulings changed after it, or it found drift that no rebuild
    of the map and no ruling has answered."""
    reads = reads_in_order(run)
    if not reads:
        return "there is no live read: run live first"
    last = json.loads(reads[-1].read_text(encoding="utf-8"))
    now = _digest(run)
    changed = [k for k in now if last.get("plan_digest", {}).get(k) != now[k]]
    if changed:
        return f"{', '.join(changed)} changed after the last live read: run live again"
    if last.get("drift"):
        return (
            f"the last live read found drift ({last['drift'][0]}) and the map and the rulings are unchanged since: "
            "answer it with a rebuild of the map that changes the file, or a ruling for a story of the drift, then run live again"
        )
    return None
