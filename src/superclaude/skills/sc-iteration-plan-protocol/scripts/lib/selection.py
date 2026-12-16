"""Wave 5, selection (REQ 5.4): every open in-scope issue goes in or out with one closed reason.

Sixteen rules, first match wins; rules 15 and 16 repeat to a fixpoint. The facts come from the run's files: the cards, the themes, the link
tables, `ongoing.tsv`, the rulings, the config and `facts.json`. A time or capacity figure is never a reason (REQ 5.4 rule 12):
no rule here reads one. The reasons are the closed lists of `data/vocabulary.json`. Nothing here reaches GitHub.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from . import cards, rulings, snapshot, state, tables, themes
from . import keys as keymod

SKILL_BASE = Path(__file__).resolve().parents[2]
with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
    VOCAB = json.load(_fh)

OUT = set(VOCAB["select_reasons_out"])
IN = set(VOCAB["select_reasons_in"])
FIT_TIER = {
    "ready": "ready",
    "needs-dependency": "after-dependency",
    "needs-decision": "answered-in-work",
}
ACCESS_RANK = {"none": 0, "read": 1, "write": 2}
LARGE = {"L", "XL"}
KEY = re.compile(r"[A-Z][A-Z0-9]{1,7}-[1-9][0-9]*")


@dataclass
class Inputs:
    cfg: dict
    rows: list  # one row per open in-scope issue: key, title, state (keys.tsv)
    board: dict  # key -> iteration title on the board
    issues: dict  # key -> issues.tsv row
    children: dict  # parent key -> [open child keys]
    cards: dict  # key -> card (rulings of kind card and gate applied)
    ongoing: dict = field(default_factory=dict)
    rulings: list = field(default_factory=list)
    ending: str | None = None
    target: str | None = None
    hard_edges: list = field(default_factory=list)  # (story, prerequisite)
    theme_of: dict = field(default_factory=dict)  # key -> theme name
    live_access: dict = field(
        default_factory=dict
    )  # person id -> repository key -> write/read/none/unknown
    state_of: dict = field(
        default_factory=dict
    )  # key -> open/closed, for prerequisites too
    authors: dict = field(
        default_factory=dict
    )  # key -> logins of the authors of the pull requests that close or name it


def evidence_logins(inp: Inputs, key: str, og: dict) -> list:
    """Every login in the evidence that marks an issue picked up: its assignees, the authors of its pull requests and the text before
    the first `/` of each matching branch (a conventional prefix such as `fix` is not a login)."""
    logins = [a for a in og["assignees"].split(",") if a] + list(
        inp.authors.get(key, [])
    )
    for branch in og.get("branches", "").split(","):
        head, slash, _ = branch.partition("/")
        if slash and head and head.lower() not in VOCAB["branch_kind_prefixes"]:
            logins.append(head)
    return logins


def latest(rows: list, kinds: tuple, key: str):
    hit = None
    for r in rows:
        if r["kind"] in kinds and r["key"] == key:
            hit = r
    return hit


def cell(text) -> str:
    return re.sub(r"\s+", " ", "" if text is None else str(text)).strip()


def gate_kind(card: dict) -> str:
    return card.get("gate", "none").partition(":")[0].strip()


def questions(card: dict) -> list:
    """(question, kind, answer) lines of a card's open-questions."""
    raw = card.get("open-questions", "none")
    if raw.strip() == "none":
        return []
    out = []
    for line in raw.split("\n"):
        parts = [p.strip() for p in re.sub(r"^-\s*", "", line.strip()).split("|")]
        if len(parts) == 3:
            out.append(tuple(parts))
    return out


def effective_access(inp: Inputs, person: dict, repo_key: str) -> str:
    """The stricter of the config value and the live read; an unknown live read leaves the config value."""
    cfg_value = person["access"].get(repo_key, "none")
    live = (inp.live_access.get(person["id"]) or {}).get(repo_key)
    if live in ACCESS_RANK:
        return min(cfg_value, live, key=lambda v: ACCESS_RANK[v])
    return cfg_value


def writers(inp: Inputs, key: str) -> tuple:
    """(person ids that pass the candidate filter, one detail line per person who does not). A `person` ruling leaves its one person."""
    repo_key = keymod.parse_key(key)[0]
    needs_raw = inp.cards[key].get("needs", "none")
    needs = (
        []
        if needs_raw.strip() == "none"
        else [t.strip() for t in needs_raw.split(",") if t.strip()]
    )
    forced = latest(inp.rulings, ("person",), key)
    ok, why = [], []
    for p in inp.cfg["people"]:
        if forced and p["id"] != forced["value"]:
            continue
        miss = []
        if p["status"] != "active":
            miss.append(f"not active ({p['status']})")
        if effective_access(inp, p, repo_key) != "write":
            miss.append(f"no write access on {repo_key}")
        lacking = [t for t in needs if t not in p["capabilities"]]
        if lacking:
            miss.append("lacks " + ", ".join(lacking))
        if miss:
            why.append(f"{p['id']}: {'; '.join(miss)}")
        else:
            ok.append(p["id"])
    return ok, why


def first_rules(inp: Inputs, row: dict) -> tuple:
    """(in_out, reason, detail) by rules 1 to 14 for one issue."""
    key = row["key"]
    card = inp.cards[key]
    if row["state"] == "closed":  # 1
        return "out", "closed", ""
    own = latest(inp.rulings, ("exclude", "move", "include"), key)
    if own and own["kind"] in ("exclude", "move"):  # 2
        return (
            "out",
            "owner-excluded" if own["kind"] == "exclude" else "moved",
            own["value"] or own["reason"],
        )
    if own and own["kind"] == "include":  # 3, before rule 4
        return "in", "owner-added", own["reason"]
    board = inp.board.get(key, "")
    if board and board not in (inp.ending, inp.target):  # 4
        return "out", "other-iteration", board
    if inp.ending and board == inp.ending:  # 5
        return "in", "carried-over", f"carried over from {inp.ending}"
    if inp.issues.get(key, {}).get("milestone") and not board:  # 6
        return "out", "release-milestone", inp.issues[key]["milestone"]
    og = inp.ongoing.get(key)
    if og and og["picked_up"] == "picked-up":  # 7
        logins = evidence_logins(inp, key, og)
        team = {p["login"].lower() for p in inp.cfg["people"]}
        active = {
            p["login"].lower() for p in inp.cfg["people"] if p["status"] == "active"
        }
        if any(a.lower() not in team for a in logins) and not any(
            a.lower() in active for a in logins
        ):  # no active login, one outsider
            return "out", "held-outside-team", ",".join(logins)
    if inp.children.get(key) and not latest(
        inp.rulings, ("umbrella-real-work",), key
    ):  # 8
        return "out", "umbrella", "has open sub-issues"
    fit, relevant = card["iteration-fit"], card["still-relevant"]
    if fit == "close-candidate" or relevant == "already-done":  # 9
        return "out", "close-candidate", "a proposal only: nothing is closed"
    if fit == "stale" or relevant == "stale":
        return "out", "stale", "a proposal only: nothing is closed"
    if gate_kind(card) == "hold" or fit == "hold":  # 10
        return "out", "hold", cell(card["gate"])
    if card["architecture-change"] == "large" or fit == "too-large":  # 11
        return "out", "too-large", ""
    qs = questions(card)
    if any(a == "not-now" for _q, _k, a in qs):  # 12
        return "out", "not-now", cell(next(q for q, _k, a in qs if a == "not-now"))
    if card["size"] in LARGE and any(
        a == "issue-owner-decides" for _q, _k, a in qs
    ):  # 13
        return (
            "out",
            "question-too-large",
            f"size {card['size']} with a question left to the issue owner",
        )
    return "in", FIT_TIER[fit], ""  # 14


def decide(inp: Inputs) -> list:
    """The selection rows, sorted by key. Rules 15 and 16 repeat until a pass changes nothing."""
    result: dict = {}
    for row in inp.rows:
        key = row["key"]
        io, reason, detail = first_rules(inp, row)
        card = inp.cards[key]
        result[key] = {
            "key": key,
            "in_out": io,
            "reason": reason,
            "detail": cell(detail),
            "fit": card["iteration-fit"],
            "size": card["size"],
            "priority": card["priority-proposal"],
            "theme": cell(inp.theme_of.get(key) or card["theme"]),
            "title": cell(row["title"]),
        }
    edges: dict = {}
    for story, prereq in inp.hard_edges:
        edges.setdefault(story, set()).add(prereq)
    changed = True
    while changed:
        changed = False
        for key in sorted(result):
            r = result[key]
            if r["in_out"] != "in":
                continue
            ok, why = writers(inp, key)
            if not ok:  # 15
                r.update(in_out="out", reason="no-writer", detail=cell("; ".join(why)))
                changed = True
                continue
            for prereq in sorted(edges.get(key, ())):  # 16
                if (
                    prereq not in result
                    or result[prereq]["in_out"] != "out"
                    or inp.state_of.get(prereq) == "closed"
                ):
                    continue
                if r["reason"] in (
                    "carried-over",
                    "owner-added",
                ):  # the owner's choice stays: it starts after the prerequisite
                    r["detail"] = cell(f"after {prereq}")
                    continue
                r.update(in_out="out", reason="behind-left-out", detail=prereq)
                changed = True
                break
    return [result[k] for k in sorted(result, key=keymod.parse_key)]


def check(inp: Inputs, rows: list) -> list:
    """The refusals of `select`: in plus out must be every open in-scope issue, no closed issue in, a second pass changing nothing."""
    problems = []
    universe = {r["key"] for r in inp.rows}
    if {r["key"] for r in rows} != universe or len(rows) != len(universe):
        problems.append("in plus out is not every open in-scope issue")
    state_by = {r["key"]: r["state"] for r in inp.rows}
    for r in rows:
        if r["reason"] not in (IN if r["in_out"] == "in" else OUT):
            problems.append(
                f"{r['key']}: {r['reason']!r} is not a closed {r['in_out']} reason"
            )
        if r["in_out"] == "in" and state_by.get(r["key"]) == "closed":
            problems.append(f"{r['key']}: a closed issue is in")
    if not problems and decide(inp) != rows:
        problems.append("a second pass of rules 15 and 16 changes the selection")
    return problems


# ---------------------------------------------------------------- loading
def _read(run: state.Run, *parts: str) -> list:
    p = run.p(*parts)
    return tables.read(p) if p.is_file() else []


def apply_card_rulings(card_map: dict, rows: list) -> None:
    """An owner's `card` ruling (key `<story>:<field>`) and `gate` ruling replace that card field."""
    for r in rows:
        if r["kind"] == "card":
            story, _, fld = r["key"].partition(":")
            if story in card_map:
                card_map[story][fld] = r["value"]
        elif r["kind"] == "gate" and r["key"] in card_map:
            card_map[r["key"]]["gate"] = r["value"]


def pull_authors(run: state.Run, ongoing: dict) -> dict:
    """key -> logins of the authors of the pull requests named in `ongoing.tsv`, read from the current snapshot (none without one)."""
    snap = snapshot.load_current(run)
    out: dict = {}
    for key, og in ongoing.items():
        numbers = {
            int(m)
            for m in re.findall(r"(?:closes|names):(\d+)", og.get("pull_requests", ""))
        }
        pulls = snap["pulls.json"].get(keymod.parse_key(key)[0], []) if snap else []
        authors = sorted(
            {
                (pr.get("user") or {}).get("login")
                for pr in pulls
                if pr.get("number") in numbers
            }
            - {None, ""}
        )
        if authors:
            out[key] = authors
    return out


def _overlay_live(
    run: state.Run, rows: list, board: dict, state_of: dict, issues: dict
) -> list:
    """Lay the live projection `live/plan-facts.tsv` over the snapshot values the rules read (the Iteration on the board, the
    open or closed state and the release milestone of each planned key), so a rebuild after drift selects on what GitHub says now.
    `board`, `state_of` and `issues` are changed in place; the rows are returned as copies. Ceiling: the projection is the newest
    live read, so a rebuild between a fresh `pull` and the next `live` still sees the older read; that `live` then reports the
    difference again."""
    facts = {r["key"]: r for r in _read(run, "live", "plan-facts.tsv")}
    if not facts:
        return rows
    from . import (
        live,
    )  # here, not at the top: live imports workmap, and workmap imports this module

    for k, f in facts.items():
        if f["board_value"] in (live.NOT_ON_BOARD, live.NO_ITERATION):
            board.pop(k, None)
        else:
            board[k] = f["board_value"]
        if k in state_of:
            state_of[k] = f["state"]
        if k in issues:
            issues[k] = {**issues[k], "milestone": f["milestone"]}
    return [
        {**r, "state": facts[r["key"]]["state"]} if r["key"] in facts else r
        for r in rows
    ]


def _snapshot_values(run: state.Run) -> tuple:
    """(keys.tsv rows by key, iteration title by key, open or closed by key, issues.tsv rows by key) as the snapshot holds them."""
    keys_rows = {r["key"]: r for r in tables.read(run.p("keys.tsv"))}
    board = {k: r["iteration"] for k, r in keys_rows.items() if r["iteration"]}
    board.update(
        {r["key"]: r["iteration"] for r in _read(run, "board.tsv") if r["iteration"]}
    )
    state_of = {k: r["state"] for k, r in keys_rows.items()}
    issues = {r["key"]: r for r in _read(run, "issues.tsv")}
    return keys_rows, board, state_of, issues


def live_delta(run: state.Run) -> list:
    """[key, iteration, state, milestone] of each planned key whose live value differs from the snapshot's, sorted; empty without a
    live projection or snapshot. Wave 5 hashes this and not the projection file, so the first live read that agrees with the
    snapshot (a new file with no difference) does not mark the selection stale, and a real difference does."""
    facts = {r["key"]: r for r in _read(run, "live", "plan-facts.tsv")}
    if not facts or not run.p("keys.tsv").is_file():
        return []
    _keys, board, state_of, issues = _snapshot_values(run)

    def values(k: str) -> list:
        return [
            board.get(k, ""),
            state_of.get(k, ""),
            issues.get(k, {}).get("milestone", ""),
        ]

    before = {k: values(k) for k in facts}
    _overlay_live(run, [], board, state_of, issues)
    return sorted([k, *values(k)] for k in facts if values(k) != before[k])


def _snapshot_blockers(run: state.Run) -> list:
    return [
        (r["key"], r["blocker"])
        for r in _read(run, "blocked-by.tsv")
        if r["blocker"] and r["blocker_state"] == "open"
    ]


def blocker_pairs(run: state.Run) -> list:
    """(story, open blocker) pairs: the snapshot's `blocked-by.tsv` links, with the links of every story whose newest live row
    could read its blocker list (`blocker_read` ok) replaced by that row's `open_blockers`. A story with no live row, or a row
    whose read is `unknown`, keeps its snapshot links. Blockers are written as in `blocked-by.tsv`, so an outside repository's
    issue (`owner/repo#N`) is kept as it is. A projection written before the snapshot's `blocked-by.tsv` (a `pull` since the last
    `live`) is not read: `live` rewrites the projection whenever a value changed, so an older file agrees with the newer snapshot
    or is out of date, and the snapshot's links stand until the next `live`."""
    projection, snapshot = run.p("live", "plan-facts.tsv"), run.p("blocked-by.tsv")
    older = (
        projection.is_file()
        and snapshot.is_file()
        and projection.stat().st_mtime_ns < snapshot.stat().st_mtime_ns
    )
    live_rows = (
        {} if older else {r["key"]: r for r in _read(run, "live", "plan-facts.tsv")}
    )
    pairs = [
        p
        for p in _snapshot_blockers(run)
        if live_rows.get(p[0], {}).get("blocker_read") != "ok"
    ]
    for k, r in live_rows.items():
        if r["blocker_read"] == "ok":
            pairs += [
                (k, b.strip()) for b in r["open_blockers"].split(",") if b.strip()
            ]
    return pairs


def blocker_delta(run: state.Run) -> list:
    """[key, blocker, "added" or "removed"] for each link the live rows add to or take from the snapshot's, sorted; empty
    without a live projection. Waves 5 to 7 hash this, so a live read that agrees with the snapshot marks nothing stale and a
    changed blocker does."""
    before, after = set(_snapshot_blockers(run)), set(blocker_pairs(run))
    return sorted([*p, "added"] for p in after - before) + sorted(
        [*p, "removed"] for p in before - after
    )


def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
    manifest = {m["key"] for m in tables.read(run.p("manifest.tsv"))}
    keys_rows, board, state_of, issues = _snapshot_values(run)
    rows = [
        keys_rows[k] for k in sorted(manifest, key=keymod.parse_key) if k in keys_rows
    ]
    card_map: dict = {}
    for f in sorted(run.p("cards").glob("batch-*.md")):
        card_map.update(cards.parse_cards(f.read_text(encoding="utf-8")))
    all_rulings = rulings.read_effective(run)
    apply_card_rulings(card_map, all_rulings)
    rows = _overlay_live(run, rows, board, state_of, issues)
    children: dict = {}
    for p in _read(run, "parents.tsv"):
        if state_of.get(p["child"]) == "open":
            children.setdefault(p["parent"], []).append(p["child"])
    hard = [
        (k, d)
        for k, c in card_map.items()
        for d in re.split(r"[,\s]+", c.get("hard-depends-on", "none"))
        if KEY.fullmatch(d)
    ]
    theme_of: dict = {}
    if run.p("plan", "buckets.md").is_file():
        sections = themes.split_sections(
            run.p("plan", "buckets.md").read_text(encoding="utf-8")
        )
        for t in themes.parse_themes(sections.get("Themes", "")):
            for k in t["rows"]:
                theme_of[k] = t["name"]
        edges, _bad = themes.parse_dependencies(sections.get("Dependencies", ""))
        hard += [(e["from"], e["to"]) for e in edges if e["kind"] == "hard" and e["to"]]
    hard += [
        (r["from_key"], r["to_key"])
        for r in _read(run, "plan", "link-dependencies.tsv")
        if r["kind"] == "hard"
    ]
    hard += blocker_pairs(run)
    hard += [
        (r["key"], r["value"].strip())
        for r in all_rulings
        if r["kind"] == "dependency" and KEY.fullmatch(r["value"].strip())
    ]
    ongoing = {r["key"]: r for r in _read(run, "ongoing.tsv")}
    return Inputs(
        cfg=cfg,
        rows=rows,
        board=board,
        issues=issues,
        children=children,
        cards=card_map,
        ongoing=ongoing,
        authors=pull_authors(run, ongoing),
        rulings=all_rulings,
        ending=(facts.get("ending_iteration") or {}).get("title"),
        target=(facts.get("iteration") or {}).get("title"),
        hard_edges=sorted(set(hard)),
        theme_of=theme_of,
        live_access=facts.get("people_access") or {},
        state_of=state_of,
    )
