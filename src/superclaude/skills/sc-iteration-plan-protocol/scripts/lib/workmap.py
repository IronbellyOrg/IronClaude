"""Wave 7, the work map (REQ 5.5, design 7 "Order and lanes" and 7.2): lanes, start lines, tasks, write intents, `plan/map.json`.

Everything here is a pure function of the run's files, so a rebuild with unchanged inputs gives the same bytes. Lanes are per owner: the
connected pieces of one owner's stories over `hard`, `partial`, `planned-order` and `merge-scope` edges, each in topological order with
the sort key of REQ 5.5 as the tie-break. An edge between two owners never shares a lane: it becomes a "between people" start check.
Nothing here reaches GitHub, and no time figure is read.
"""

from __future__ import annotations

import heapq
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from . import keys as keymod
from . import render, selection, state, tables, themes

SKILL_BASE = Path(__file__).resolve().parents[2]
VOCAB = selection.VOCAB
SCHEMA = "iteration-plan-map/1"
PRIORITY_RANK = {"Urgent": 0, "High": 1, "Medium": 2, "Low": 3}
KIND_RANK = {
    k: i
    for i, k in enumerate(
        ["gap-closer", "enhancement", "bug-fix", "docs", "test", "chore", "decision"]
    )
}
COMPLEXITY_RANK = {"Simple": 0, "Medium": 1, "Complex": 2}
SIZE_RANK = {s: i for i, s in enumerate(VOCAB["card_sizes"])}
LANE_KINDS = {"hard", "partial", "planned-order"}
KEY = re.compile(r"[A-Z][A-Z0-9]{1,7}-[1-9][0-9]*")


class MapError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


@dataclass
class Inputs:
    cfg: dict
    facts: dict
    sel: selection.Inputs  # cards, rulings, edges, ongoing ... as `select` read them
    selection_rows: list  # every row of plan/selection.tsv
    assignment: dict  # key -> assignment.tsv row
    theme_rows: list  # themes.tsv rows
    keys: dict  # key -> keys.tsv row (every issue the run knows)
    assignees: dict  # key -> logins assigned now (issues.tsv)
    edges: list = field(
        default_factory=list
    )  # {from, to, kind, scope, condition, evidence}: `from` needs `to`
    merge_scope: list = field(default_factory=list)  # (key_a, key_b)
    overlaps: list = field(default_factory=list)  # overlaps.tsv rows
    questions: list = field(default_factory=list)  # questions.tsv rows
    carry: dict = field(default_factory=dict)  # key -> carryover.tsv row
    fields: dict = field(
        default_factory=dict
    )  # key -> {field name: value} from the board
    base_dir: Path | None = None


# ---------------------------------------------------------------- small helpers
def theme_base(name: str) -> str:
    m = themes.PART.match(name)
    return m.group(1) if m else name


def safe(text) -> str:
    """One line with nothing the owner-facing rules refuse: no wide dash, no `#123`, no `PR 123`, no table bar."""
    t = render.one_line(str(text if text is not None else ""))
    t = t.replace(render.EM_DASH, "-").replace(render.EN_DASH, "-").replace("|", "/")
    t = re.sub(r"#(\d+)", r"number \1", t)
    return re.sub(r"\bPR (\d+)", r"pull request \1", t)


def people_by_id(cfg: dict) -> dict:
    return {p["id"]: p for p in cfg["people"]}


def repo_of(cfg: dict, key: str) -> str:
    prefix = keymod.parse_key(key)[0]
    return next(r["repo"] for r in cfg["repositories"] if r["key"] == prefix)


def ref(inp: Inputs, key: str) -> str:
    """`<repository> #<number> (<title>)`: the one way an issue is named to an owner."""
    external = keymod.RE_EXTERNAL.fullmatch(
        key
    )  # a blocker in a repository the team file does not list
    if external:
        return render.issue_ref(
            external.group(1), int(external.group(2)), "not read in this run"
        )
    row = inp.keys.get(key)
    number = int(row["number"]) if row else keymod.parse_key(key)[1]
    title = safe(row["title"]) if row else "not read in this run"
    return render.issue_ref(repo_of(inp.cfg, key), number, title)


def sort_tuple(inp: Inputs, key: str, unblocks: dict) -> tuple:
    card = inp.sel.cards[key]
    fields = inp.fields.get(key, {})
    return (
        PRIORITY_RANK.get(card["priority-proposal"], 4),
        KIND_RANK.get(card.get("kind", "chore"), 9),
        -unblocks.get(key, 0),
        COMPLEXITY_RANK.get(fields.get("Complexity", ""), 3),
        SIZE_RANK.get(card["size"], 9),
        keymod.parse_key(key),
    )


# ---------------------------------------------------------------- edges and lanes
def selected_keys(inp: Inputs) -> list:
    return sorted((k for k in inp.assignment), key=keymod.parse_key)


def reachable(adj: dict, start: str, goal: str) -> bool:
    seen, stack = set(), [start]
    while stack:
        n = stack.pop()
        if n == goal:
            return True
        if n not in seen:
            seen.add(n)
            stack.extend(adj.get(n, ()))
    return False


def lanes_for(inp: Inputs, person: str, keys: list, sorts: dict) -> tuple:
    """([(lane id, [keys in order])], problems) of one owner."""
    own = set(keys)
    before: dict = {k: set() for k in keys}  # key -> keys that must come first
    after: dict = {k: set() for k in keys}
    for e in inp.edges:
        if (
            e["kind"] in LANE_KINDS
            and e["from"] in own
            and e["to"] in own
            and e["from"] != e["to"]
        ):
            before[e["from"]].add(e["to"])
            after[e["to"]].add(e["from"])
    problems = []
    for a, b in sorted(
        inp.merge_scope
    ):  # a partner pair is ordered by the sort key unless that closes a cycle
        if a in own and b in own and a != b:
            first, second = sorted((a, b), key=lambda k: sorts[k])
            if (
                reachable(after, second, first)
                or second in before[first]
                or first in before[second]
            ):
                continue
            before[second].add(first)
            after[first].add(second)
    parent = {k: k for k in keys}

    def find(x: str) -> str:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for k in keys:
        for p in before[k]:
            parent[find(k)] = find(p)
    comps: dict = {}
    for k in keys:
        comps.setdefault(find(k), []).append(k)
    lanes = []
    for members in comps.values():
        indeg = {k: len(before[k]) for k in members}
        heap = [(sorts[k], k) for k in members if indeg[k] == 0]
        heapq.heapify(heap)
        out = []
        while heap:
            _s, k = heapq.heappop(heap)
            out.append(k)
            for d in sorted(after[k]):
                indeg[d] -= 1
                if indeg[d] == 0:
                    heapq.heappush(heap, (sorts[d], d))
        if len(out) != len(members):
            problems.append(
                f"{person}: a cycle among " + ", ".join(sorted(set(members) - set(out)))
            )
            out += sorted(set(members) - set(out), key=lambda k: sorts[k])
        lanes.append(out)
    lanes.sort(
        key=lambda lane: min(sorts[k] for k in lane)
    )  # a lane follows its best story
    return [(f"{person}-{i}", lane) for i, lane in enumerate(lanes, 1)], problems


def merge_waits(inp: Inputs, owner_of: dict, sorts: dict) -> list:
    """[(waiter, other)] for the merge-scope pairs of two owners: the later story waits for the earlier one.

    A pair is left out when the earlier story already waits, through the dependency edges or a pair
    taken before it, for the later one: that order wins, so the two stories never wait for each other.
    """
    adj: dict = {}
    for e in inp.edges:
        if (
            e["kind"] in LANE_KINDS
            and e["from"] in owner_of
            and e["to"] in owner_of
            and e["from"] != e["to"]
        ):
            adj.setdefault(e["from"], set()).add(e["to"])
    out = []
    for a, b in inp.merge_scope:
        if a in owner_of and b in owner_of and owner_of[a] != owner_of[b]:
            first, second = sorted((a, b), key=lambda k: sorts[k])
            if reachable(adj, first, second):
                continue
            adj.setdefault(second, set()).add(first)
            out.append((second, first))
    return out


def start_info(
    inp: Inputs,
    key: str,
    pos: int,
    lane_keys: list,
    owner_of: dict,
    sorts: dict,
    mwaits: list | None = None,
) -> dict:
    """The start line of one story as data: `now`, or what it waits for."""
    waits, between, external, after_state, notes = [], [], [], [], []
    seen = set()
    for e in inp.edges:
        if e["from"] != key or e["to"] == key or (e["kind"], e["to"]) in seen:
            continue
        seen.add((e["kind"], e["to"]))
        to = e["to"]
        if e["kind"] == "after-state":
            continue
        if inp.sel.state_of.get(to) == "closed":
            continue
        if e["kind"] == "completion":
            notes.append(f"Finish after {to}")
        elif e["kind"] == "conditional":
            notes.append(f"If {safe(e['condition'])}: after {to}")
        elif e["kind"] == "partial":
            notes.append(f"Only {safe(e['scope'])} waits for {to}")
            if to in owner_of and owner_of[to] != owner_of[key]:
                between.append(
                    {
                        "story": to,
                        "owner": owner_of[to],
                        "kind": "partial",
                        "scope": e["scope"],
                    }
                )
        elif e["kind"] in ("hard", "planned-order"):
            if to in owner_of and owner_of[to] == owner_of[key]:
                waits.append(to)
            elif to in owner_of:
                between.append(
                    {"story": to, "owner": owner_of[to], "kind": e["kind"], "scope": ""}
                )
            else:
                external.append(to)
    for e in inp.edges:
        if e["kind"] == "after-state" and e["from"] == key:
            after_state.append(
                {"predicate": e["condition"], "resolver": e.get("resolver", e["scope"])}
            )
    for waiter, other in (
        merge_waits(inp, owner_of, sorts) if mwaits is None else mwaits
    ):
        if waiter == key:  # the later story of the pair waits, never both
            between.append(
                {
                    "story": other,
                    "owner": owner_of[other],
                    "kind": "merge-scope",
                    "scope": "",
                }
            )
    if pos > 0 and not waits:
        waits.append(
            lane_keys[pos - 1]
        )  # a lane runs in sequence: after the story before it
    now = not waits and not between and not external and not after_state
    return {
        "now": now,
        "after": sorted(set(waits), key=keymod.parse_key),
        "between_people": sorted(
            between, key=lambda b: (keymod.parse_key(b["story"]), b["kind"])
        ),
        "external": sorted(set(external), key=keymod.sort_key),
        "after_state": after_state,
        "notes": sorted(set(notes)),
    }


# ---------------------------------------------------------------- features and tasks
def feature_order(cfg: dict) -> list:
    return [f["id"] for f in cfg["features"]] + [VOCAB["feature_other_id"]]


def theme_features(inp: Inputs) -> dict:
    """theme base name -> (feature id, reason, proposed owner): themes.tsv with the approver's `feature` rulings applied."""
    out = {}
    for t in inp.theme_rows:
        out[t["theme"]] = (t["feature"], t["feature_reason"], t["owner"])
    for r in inp.sel.rulings:
        if r["kind"] == "feature" and r["key"] in out:
            out[r["key"]] = (r["value"], "approver-choice", out[r["key"]][2])
    return out


def build_tasks(
    inp: Inputs, stories: dict, owner_rank: dict, problems: list | None = None
) -> tuple:
    """(tasks, proposals, merges): one task per (person, feature) holding a story; merges only on a `task-merge` ruling.

    The config loader refuses two pairs that join to one task id; a pair that still does is never stored over the first:
    it is added to `problems` (when given) naming both pairs, so `build map` fails rather than drop a story."""
    order = {f: i for i, f in enumerate(feature_order(inp.cfg))}
    groups: dict = {}
    for k, s in stories.items():
        groups.setdefault((s["owner"], s["feature"]), []).append(k)
    tasks = {}
    for (person, feature), ks in groups.items():
        by_theme: dict = {}
        for k in ks:
            by_theme.setdefault(stories[k]["theme"], []).append(k)
        tid = f"{feature}-{person}"
        if tid in tasks:
            if problems is not None:
                first = tasks[tid]
                problems.append(
                    f"task id {tid} would be made by two different (feature, person) pairs: "
                    f"({first['feature']}, {first['person']}) and ({feature}, {person})"
                )
            continue
        tasks[tid] = {
            "id": tid,
            "feature": feature,
            "person": person,
            "themes": by_theme,
            "merged_from": [],
        }
    proposals = {}
    minimum = (inp.cfg.get("tasks") or {}).get("min_stories", 0)
    if minimum > 0:
        for person in {t["person"] for t in tasks.values()}:
            mine = [t for t in tasks.values() if t["person"] == person]
            count = lambda t: sum(len(v) for v in t["themes"].values())  # noqa: E731
            host = sorted(mine, key=lambda t: (-count(t), order.get(t["feature"], 99)))[
                0
            ]
            for t in mine:
                if t["id"] != host["id"] and count(t) < minimum:
                    proposals[t["id"]] = host["id"]
    merges = []
    for r in inp.sel.rulings:
        if (
            r["kind"] == "task-merge"
            and proposals.get(r["key"]) == r["value"]
            and r["key"] in tasks
            and r["value"] in tasks
        ):
            merges.append((r["key"], r["value"]))
    for small, host in dict.fromkeys(merges):
        if small not in tasks:
            continue
        for theme, ks in tasks[small]["themes"].items():
            tasks[host]["themes"].setdefault(theme, []).extend(ks)
        tasks[host]["merged_from"].append(small)
        del tasks[small]
    out = []
    for t in tasks.values():
        ks = [k for v in t["themes"].values() for k in v]
        for k in ks:
            stories[k]["task"] = t["id"]
        best = min(stories[k]["rank"] for k in ks)
        themes_out = []
        for name, tk in t["themes"].items():
            tk = sorted(tk, key=lambda k: stories[k]["rank"])
            themes_out.append(
                {"theme": name, "stories": tk, "_best": stories[tk[0]]["rank"]}
            )
        themes_out.sort(key=lambda x: x["_best"])
        for x in themes_out:
            del x["_best"]
        out.append(
            {
                "id": t["id"],
                "feature": t["feature"],
                "person": t["person"],
                "merged_from": sorted(t["merged_from"]),
                "themes": themes_out,
                "stories": sum(len(x["stories"]) for x in themes_out),
                "_best": best,
                "_owner": owner_rank[t["person"]],
            }
        )
    out.sort(key=lambda t: (t["_owner"], t["_best"]))
    for t in out:
        del t["_best"], t["_owner"]
    return (
        out,
        dict(sorted(proposals.items())),
        [{"task": a, "host": b} for a, b in dict.fromkeys(merges)],
    )


# ---------------------------------------------------------------- write intents
def writer_restricted(inp: Inputs, key: str) -> dict:
    writer = inp.facts["writer"]["person"]
    people = people_by_id(inp.cfg)
    repo_key = keymod.parse_key(key)[0]
    if selection.effective_access(inp.sel, people[writer], repo_key) == "write":
        return {"restricted": "no", "who": ""}
    who = next(
        (
            p["id"]
            for p in inp.cfg["people"]
            if p["status"] == "active"
            and p["id"] != writer
            and selection.effective_access(inp.sel, p, repo_key) == "write"
        ),
        "",
    )
    return {"restricted": "yes", "who": who}


def write_intents(inp: Inputs, stories: dict) -> tuple:
    """(intents, start checks): an owner's `assignee-add`, a ruled `assignee-remove`; every other assignee is a start check."""
    people = people_by_id(inp.cfg)
    by_login = {p["login"].lower(): p for p in inp.cfg["people"]}
    ruled = {
        (r["key"], r["value"].lower())
        for r in inp.sel.rulings
        if r["kind"] == "assignee-remove"
    }
    intents, checks = [], {}
    for k in sorted(stories, key=keymod.parse_key):
        owner = people[stories[k]["owner"]]
        now = [a for a in inp.assignees.get(k, [])]
        restricted = writer_restricted(inp, k)
        if owner["login"].lower() not in [a.lower() for a in now]:
            intents.append(
                {
                    "story": k,
                    "kind": "assignee-add",
                    "value": owner["login"],
                    "reason": "owner",
                    **restricted,
                }
            )
        for login in now:
            if login.lower() == owner["login"].lower():
                continue
            if (k, login.lower()) in ruled:
                who = by_login.get(login.lower())
                intents.append(
                    {
                        "story": k,
                        "kind": "assignee-remove",
                        "value": login,
                        "reason": "left"
                        if who and who["status"] == "left"
                        else "reassign",
                        **restricted,
                    }
                )
            else:
                checks.setdefault(k, []).append(login)
    return intents, checks


# ---------------------------------------------------------------- the map
def build(inp: Inputs, prior: dict | None = None) -> dict:
    """The map as data. `prior` is the map of the last build, kept only for the owners a story has had (MAP-7)."""
    cfg = inp.cfg
    owner_rank = {p["id"]: i for i, p in enumerate(cfg["people"])}
    keys = selected_keys(inp)
    owner_of = {k: inp.assignment[k]["person"] for k in keys}
    features = theme_features(inp)
    unblocks: dict = {}
    for e in inp.edges:
        if e["kind"] in LANE_KINDS and e["to"] in owner_of and e["from"] in owner_of:
            unblocks[e["to"]] = unblocks.get(e["to"], 0) + 1
    sorts = {k: sort_tuple(inp, k, unblocks) for k in keys}
    stories, lanes_out, problems, all_lanes = {}, {}, [], {}
    for person in sorted({owner_of[k] for k in keys}, key=lambda p: owner_rank[p]):
        mine = [k for k in keys if owner_of[k] == person]
        all_lanes[person], bad = lanes_for(inp, person, mine, sorts)
        problems += bad
        lanes_out[person] = [
            {"id": lid, "stories": lane} for lid, lane in all_lanes[person]
        ]
    mwaits = merge_waits(inp, owner_of, sorts)
    if not problems:
        # a lane only holds one owner's stories, so a cycle through two owners shows in no lane: look over the whole graph,
        # the waits between people for merge scope included
        # (an in-lane cycle is reported above and a cross-owner one on the rebuild after it is fixed)
        cross = themes.find_cycle(
            [
                e
                for e in inp.edges
                if e["kind"] in LANE_KINDS
                and e["from"] in owner_of
                and e["to"] in owner_of
            ]
            + [{"from": w, "to": o, "kind": "hard"} for w, o in mwaits]
        )
        if cross:
            problems.append(
                ", ".join(sorted({owner_of[k] for k in cross}))
                + ": a cycle among "
                + ", ".join(sorted(set(cross)))
            )
    # the order every list shows: a prerequisite before its dependent (lane position), lanes by their best story, then the sort key
    place = {
        k: (min(sorts[x] for x in lane), pos)
        for lanes in all_lanes.values()
        for _lid, lane in lanes
        for pos, k in enumerate(lane)
    }
    rank = {k: i for i, k in enumerate(sorted(keys, key=lambda k: place[k]))}
    for person, lanes in all_lanes.items():
        for lid, lane in lanes:
            for pos, k in enumerate(lane):
                a = inp.assignment[k]
                card = inp.sel.cards[k]
                theme = theme_base(a["theme"])
                feature, reason, _owner = features.get(
                    theme, (VOCAB["feature_other_id"], "none", "")
                )
                start = start_info(inp, k, pos, lane, owner_of, sorts, mwaits)
                stories[k] = {
                    "key": k,
                    "title": render.untrusted_title(inp.keys[k]["title"])
                    if k in inp.keys
                    else "",
                    "owner": person,
                    "rule": a["rule"],
                    "split_rule": a["split_rule"],
                    "start_check_leaving": a["start_check"],
                    "theme": theme,
                    "feature": feature,
                    "task": "",
                    "lane": lid,
                    "position": pos + 1,
                    "size": card["size"],
                    "priority": card["priority-proposal"],
                    "kind": card.get("kind", ""),
                    "gate": card["gate"],
                    "fit": card["iteration-fit"],
                    "rank": rank[k],
                    "why_in": next(
                        (r["reason"] for r in inp.selection_rows if r["key"] == k), ""
                    ),
                    "start": start,
                }
    tasks, proposals, merges = build_tasks(inp, stories, owner_rank, problems)
    intents, checks = write_intents(inp, stories)
    for k, logins in checks.items():
        stories[k]["start"]["assignee_checks"] = sorted(logins)
    for s in stories.values():
        s["start"].setdefault("assignee_checks", [])
        if s["start"]["assignee_checks"]:
            s["start"]["now"] = False  # the claim stops while another login is assigned
    theme_rows = []
    for t in inp.theme_rows:
        feature, reason, owner = features[t["theme"]]
        theme_rows.append(
            {
                "theme": t["theme"],
                "feature": feature,
                "reason": reason,
                "owner": owner,
                "stories": [k for k in t["stories"].split(",") if k],
            }
        )
    feats = []
    for fid in feature_order(cfg):
        ks = sorted(
            (k for k, s in stories.items() if s["feature"] == fid), key=keymod.parse_key
        )
        if ks:
            feats.append(
                {
                    "id": fid,
                    "stories": ks,
                    "tasks": sorted({stories[k]["task"] for k in ks}),
                }
            )
    counts = {
        "stories": len(stories),
        "tasks": len(tasks),
        "features": len(feats),
        "lanes": sum(len(v) for v in lanes_out.values()),
        "lanes_start_now": {
            p: sum(1 for ln in lanes if stories[ln["stories"][0]]["start"]["now"])
            for p, lanes in lanes_out.items()
        },
        "by_owner": {
            p: sum(1 for s in stories.values() if s["owner"] == p) for p in lanes_out
        },
        "by_size": {
            z: sum(1 for s in stories.values() if s["size"] == z)
            for z in VOCAB["card_sizes"]
            if any(s["size"] == z for s in stories.values())
        },
    }
    history: dict = {}
    for k in stories:
        old = (prior or {}).get("owner_history", {}).get(k, [])
        was = ((prior or {}).get("stories", {}).get(k) or {}).get("owner")
        history[k] = sorted({*old, *([was] if was else []), stories[k]["owner"]})
    data = {
        "schema": SCHEMA,
        "iteration": inp.facts["iteration"]["title"],
        "owner_history": dict(
            sorted(history.items(), key=lambda kv: keymod.parse_key(kv[0]))
        ),
        "stories": {k: stories[k] for k in sorted(stories, key=keymod.parse_key)},
        "lanes": lanes_out,
        "themes": theme_rows,
        "features": feats,
        "tasks": tasks,
        "task_merge_proposals": proposals,
        "task_merges": merges,
        "writes": intents,
        "counts": counts,
        "problems": problems,
    }
    return data


def dumps(data: dict) -> bytes:
    return (
        json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    ).encode("utf-8")


# ---------------------------------------------------------------- loading
def _read(run: state.Run, *parts: str) -> list:
    return selection._read(run, *parts)


def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
    sel = selection.load_inputs(run, cfg, facts)
    selection_rows = tables.read(run.p("plan", "selection.tsv"))
    assignment = {r["key"]: r for r in tables.read(run.p("plan", "assignment.tsv"))}
    theme_rows = tables.read(run.p("plan", "themes.tsv"))
    keys = {r["key"]: r for r in tables.read(run.p("keys.tsv"))}
    assignees = {
        r["key"]: [a for a in r["assignees"].split(",") if a]
        for r in _read(run, "issues.tsv")
    }
    edges: list = []
    seen = set()

    def add(frm, to, kind, scope="", condition="", evidence="", resolver=""):
        if (frm, to, kind) not in seen and frm and (to or kind == "after-state"):
            seen.add((frm, to, kind))
            edges.append(
                {
                    "from": frm,
                    "to": to or "",
                    "kind": kind,
                    "scope": scope,
                    "condition": condition,
                    "evidence": evidence,
                    "resolver": resolver,
                }
            )

    for k, c in sel.cards.items():
        for d in re.split(r"[,\s]+", c.get("hard-depends-on", "none")):
            if KEY.fullmatch(d):
                add(k, d, "hard", evidence="card")
    if run.p("plan", "buckets.md").is_file():
        sections = themes.split_sections(
            run.p("plan", "buckets.md").read_text(encoding="utf-8")
        )
        found, _bad = themes.parse_dependencies(sections.get("Dependencies", ""))
        for e in found:
            add(
                e["from"],
                e["to"],
                e["kind"],
                e.get("scope", ""),
                e.get("condition", ""),
                e["evidence"],
                e.get("resolver", ""),
            )
    for r in _read(run, "plan", "link-dependencies.tsv"):
        add(
            r["from_key"],
            r["to_key"],
            r["kind"],
            r["scope"],
            r["condition"],
            r["evidence"],
        )
    # the newest live read replaces the snapshot's blocked-by links of a story whose blocker list it could read
    live_rows = {r["key"]: r for r in _read(run, "live", "plan-facts.tsv")}
    for r in _read(run, "blocked-by.tsv"):
        if live_rows.get(r["key"], {}).get("blocker_read") == "ok":
            continue
        if r["blocker"] and r["blocker_state"] == "open":
            add(r["key"], r["blocker"], "hard", evidence="live blocked-by link")
    for k, r in live_rows.items():
        if r["blocker_read"] == "ok":
            for b in r["open_blockers"].split(","):
                if KEY.fullmatch(b.strip()):
                    add(k, b.strip(), "hard", evidence="live blocked-by link")
    for r in sel.rulings:
        if r["kind"] == "dependency" and KEY.fullmatch(r["value"].strip()):
            add(r["key"], r["value"].strip(), "hard", evidence=f"ruling {r['id']}")
    merge_scope = [
        (r["key_a"], r["key_b"])
        for r in _read(run, "plan", "overlaps.tsv")
        if r["kind"] == "merge-scope"
    ]
    fields: dict = {}
    for r in _read(run, "fields.tsv"):
        fields.setdefault(r["key"], {})[r["field"]] = r["value"]
    return Inputs(
        cfg=cfg,
        facts=facts,
        sel=sel,
        selection_rows=selection_rows,
        assignment=assignment,
        theme_rows=theme_rows,
        keys=keys,
        assignees=assignees,
        edges=edges,
        merge_scope=sorted(set(merge_scope)),
        overlaps=_read(run, "plan", "overlaps.tsv"),
        questions=_read(run, "plan", "questions.tsv"),
        carry={r["key"]: r for r in _read(run, "carryover.tsv")},
        fields=fields,
    )
