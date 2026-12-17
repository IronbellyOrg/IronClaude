"""Wave 5, selection (REQ 5.4): every open in-scope issue goes in or out with one closed reason.

Sixteen rules, first match wins; rules 15 and 16 repeat to a fixpoint. The facts come from the run's files: the cards, the themes, the link
tables, `ongoing.tsv`, the rulings, the config and `facts.json`. A time or capacity figure is never a reason (REQ 5.4 rule 12):
no rule here reads one. The reasons are the closed lists of `data/vocabulary.json`. Nothing here reaches GitHub.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field, replace
from pathlib import Path

from . import cards, rulings, snapshot, state, tables, themes, workers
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


def iteration_moves(rows: list, cfg: dict) -> dict:
    """key -> iteration title of every effective `move` ruling: the latest of exclude, move and include for the key is a `move` whose value is not a person id."""
    people = {p["id"] for p in cfg["people"]}
    out = {}
    for key in {r["key"] for r in rows if r["kind"] in ("exclude", "move", "include")}:
        own = latest(rows, ("exclude", "move", "include"), key)
        value = (own["value"] or "").strip() if own else ""
        if own and own["kind"] == "move" and value and value not in people:
            out[key] = value
    return out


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


def writer_candidates(run: state.Run, cfg: dict, facts: dict) -> tuple:
    """({story key: person ids that pass the candidate filter}, {story key: {person id: why the person does not pass}}) for every card
    of the run, as selection would compute them with no `person` ruling in force. The two maps are empty while the keys, the manifest
    or the cards are not there yet, so nothing is judged before the cards exist."""
    if (
        not run.p("manifest.tsv").is_file()
        or not run.p("keys.tsv").is_file()
        or not list(run.p("cards").glob("batch-*.md"))
    ):
        return {}, {}
    inp = load_inputs(run, cfg, facts)
    inp = replace(inp, rulings=[r for r in inp.rulings if r["kind"] != "person"])
    from . import assignment  # here: assignment imports this module

    helper = assignment.Inputs(
        sel=inp,
        selected=[],
        shared_scope=assignment.shared_scope_of(run)[1],
        assignees={},
    )  # the shape mapcheck.map_13 builds to ask assignment's own candidate test, with the stories of shared scope the plan builder sees
    people = {p["id"]: p for p in inp.cfg["people"]}
    # A batch file the workers have not filled yet still holds fill markers, or its first line `Status: incomplete`: its cards read
    # `{{RF_PLACEHOLDER:needs}}` and the like, so no person could be judged against them. Those stories do not exist yet.
    unfilled: set = set()
    for f in sorted(run.p("cards").glob("batch-*.md")):
        text = f.read_text(encoding="utf-8")
        if (
            workers.FILL.search(text)
            or text.split("\n", 1)[0] == workers.STUB_FIRST_LINE
        ):
            unfilled |= set(cards.parse_cards(text))
    ok_by_key: dict = {}
    why_by_key: dict = {}
    for key in inp.cards:
        if not KEY.fullmatch(key) or key in unfilled:
            continue
        ok, why = writers(inp, key)
        why_of = dict(line.split(": ", 1) for line in why)
        # assignment also keeps a light person to the light profile
        for pid in list(ok):
            if not assignment.is_candidate(helper, people[pid], key):
                ok.remove(pid)
                why_of[pid] = "outside the light profile"
        ok_by_key[key] = ok
        why_by_key[key] = why_of
    return ok_by_key, why_by_key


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
    return pull_authors_of(snap["pulls.json"] if snap else {}, ongoing)


def pull_authors_of(pulls_by_repo: dict, ongoing: dict) -> dict:
    """key -> logins of the authors of the pull requests named in `ongoing` (rows with a `pull_requests` column), looked up in
    `pulls_by_repo` (repository key -> pull request payloads)."""
    out: dict = {}
    for key, og in ongoing.items():
        numbers = {
            int(m)
            for m in re.findall(r"(?:closes|names):(\d+)", og.get("pull_requests", ""))
        }
        pulls = pulls_by_repo.get(keymod.parse_key(key)[0], [])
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


def open_blocker_pairs(run: state.Run) -> list:
    """(key, open blocker) of every blocked-by link of the plan: the last live read (`live/plan-facts.tsv`) for each key it read the
    blockers of, else the first snapshot (`blocked-by.tsv`). The selection and the map both read their hard blockers here."""
    live_rows = {
        r["key"]: r
        for r in _read(run, "live", "plan-facts.tsv")
        if r["blocker_read"] == "ok"
    }
    pairs = [
        (r["key"], r["blocker"])
        for r in _read(run, "blocked-by.tsv")
        if r["blocker"] and r["blocker_state"] == "open" and r["key"] not in live_rows
    ]
    for key, r in live_rows.items():
        pairs += [(key, b) for b in r["open_blockers"].split(",") if b]
    return pairs


def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
    manifest = {m["key"] for m in tables.read(run.p("manifest.tsv"))}
    keys_rows = {r["key"]: r for r in tables.read(run.p("keys.tsv"))}
    rows = [
        keys_rows[k] for k in sorted(manifest, key=keymod.parse_key) if k in keys_rows
    ]
    card_map: dict = {}
    for f in sorted(run.p("cards").glob("batch-*.md")):
        card_map.update(cards.parse_cards(f.read_text(encoding="utf-8")))
    all_rulings = rulings.read_effective(run)
    apply_card_rulings(card_map, all_rulings)
    board = {k: r["iteration"] for k, r in keys_rows.items() if r["iteration"]}
    board.update(
        {r["key"]: r["iteration"] for r in _read(run, "board.tsv") if r["iteration"]}
    )
    state_of = {k: r["state"] for k, r in keys_rows.items()}
    # The last live read beats the first snapshot: an issue that moved to another iteration or closed since then must not be selected
    # again by a rebuild. `live` is imported here because it imports the map loader, which imports this module.
    from . import live

    issues = {r["key"]: r for r in _read(run, "issues.tsv")}
    ongoing = {r["key"]: r for r in _read(run, "ongoing.tsv")}
    authors = pull_authors(run, ongoing)
    # A projection file of an earlier build lacks columns that read as empty; for those the first snapshot's values stand, as they did
    # before the columns existed (an empty cell there means "not recorded", not "none").
    lacked = live.lacked_columns(run)
    for r in _read(run, "live", "plan-facts.tsv"):
        if r["board_value"] in (live.NOT_ON_BOARD, live.NO_ITERATION):
            board.pop(r["key"], None)
        else:
            board[r["key"]] = r["board_value"]
        state_of[r["key"]] = r["state"]
        if (
            r["key"] in issues
        ):  # rule 6 reads the milestone: an issue that gained one since the snapshot must leave a rebuild
            issues[r["key"]] = {**issues[r["key"]], "milestone": r["milestone"]}
        # rule 7 reads the work-in-progress evidence: an issue that was taken up since the snapshot must leave a rebuild too
        ongoing[r["key"]] = {
            **ongoing.get(r["key"], {}),
            "branches": ongoing.get(r["key"], {}).get("branches", "")
            if "branches" in lacked
            else r["branches"],
            "key": r["key"],
            "state": r["state"],
            "assignees": r["assignees"],
            "pull_requests": r["pull_requests"],
            "picked_up": "picked-up" if r["picked_up"] == "yes" else "none",
            "evidence": r["evidence"],
        }
        live_authors = [a for a in r["pr_authors"].split(",") if a]
        if "pr_authors" not in lacked:
            if live_authors:  # the live read names the authors of its own pull requests, which the first snapshot may not hold
                authors[r["key"]] = live_authors
            else:
                authors.pop(r["key"], None)
    rows = [{**r, "state": state_of.get(r["key"], r["state"])} for r in rows]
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
    hard += open_blocker_pairs(run)
    hard += [
        (r["key"], r["value"].strip())
        for r in all_rulings
        if r["kind"] == "dependency" and KEY.fullmatch(r["value"].strip())
    ]
    return Inputs(
        cfg=cfg,
        rows=rows,
        board=board,
        issues=issues,
        children=children,
        cards=card_map,
        ongoing=ongoing,
        authors=authors,
        rulings=all_rulings,
        ending=(facts.get("ending_iteration") or {}).get("title"),
        target=(facts.get("iteration") or {}).get("title"),
        hard_edges=sorted(set(hard)),
        theme_of=theme_of,
        live_access=facts.get("people_access") or {},
        state_of=state_of,
    )
