"""Wave 6, assignment (REQ 6): every selected story gets exactly one owner.

A candidate is active, has write access to the story's repository (the stricter of config and live read; an unreadable live read is
`unknown` and counts from the config), holds the card's `needs` and, for a light person, passes the light profile. Seven rules, first match
wins: 1 a `person` ruling, 2 work already picked up, 3 the area owner, 4 an eligible GitHub assignee, 5 a `same-owner` pair, 6 the theme's
owner, 7 the light rule. A leaving or left person is never a candidate and nothing is removed from any issue here. No time or capacity
figure is read: `share` only orders owners by the ratio of stories held to share. Nothing here reaches GitHub.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction

from . import keys as keymod
from . import selection, state, tables, themes

VOCAB = selection.VOCAB
SIZE_RANK = {s: i for i, s in enumerate(VOCAB["card_sizes"])}
LIGHT_TAGS = VOCAB[
    "light_exclude_tags"
]  # the tags the light profile can exclude; a team may also name a capability tag
PART = themes.PART


@dataclass
class Inputs:
    sel: selection.Inputs
    selected: list  # selection rows that are in
    same_owner: list = field(default_factory=list)  # (key_a, key_b)
    shared_scope: set = field(
        default_factory=set
    )  # keys in a merge-scope or same-owner pair
    assignees: dict = field(
        default_factory=dict
    )  # key -> logins assigned on GitHub (issues.tsv)
    feature_of: dict = field(
        default_factory=dict
    )  # theme base name -> (feature, reason)


@dataclass
class Outcome:
    rows: list
    themes: list
    no_owner: list
    unverified: list  # (person id, repository key)


def base_theme(name: str) -> str:
    m = PART.match(name)
    return m.group(1) if m else name


def people_by_id(inp: Inputs) -> dict:
    return {p["id"]: p for p in inp.sel.cfg["people"]}


def area_owner(inp: Inputs, key: str) -> str | None:
    area = inp.sel.cards[key].get("area", "none").strip()
    for a in inp.sel.cfg["areas"]:
        if a["id"] == area:
            return a["owner"]
    return None


def has_unmet_dependency(inp: Inputs, key: str) -> bool:
    return any(
        story == key and inp.sel.state_of.get(prereq) != "closed"
        for story, prereq in inp.sel.hard_edges
    )


def excluded_by(inp: Inputs, person: dict, key: str, tag: str) -> bool:
    card = inp.sel.cards[key]
    needs = [t.strip() for t in card.get("needs", "none").split(",")]
    if tag == "architecture-change":
        return card.get("architecture-change", "none") != "none"
    if tag == "dependency":
        return has_unmet_dependency(inp, key)
    if tag == "shared-scope":
        return key in inp.shared_scope
    if tag == "permission":
        return selection.gate_kind(card) == "permission"
    if tag == "owned-by-other":
        owner = area_owner(inp, key)
        return owner is not None and owner != person["id"]
    return (
        tag in needs
    )  # design-shaping, security, ruleset, worker-contract and any tag a team declares


def fits_light(inp: Inputs, person: dict, key: str) -> bool:
    lp = inp.sel.cfg["light_profile"]
    card = inp.sel.cards[key]
    if (
        card["size"] not in lp["sizes"] or selection.gate_kind(card) != "none"
    ):  # a gate of any kind is never given to a light person
        return False
    return not any(excluded_by(inp, person, key, t) for t in lp["exclude"])


def is_candidate(inp: Inputs, person: dict, key: str) -> bool:
    if person["status"] != "active":
        return False
    repo_key = keymod.parse_key(key)[0]
    if selection.effective_access(inp.sel, person, repo_key) != "write":
        return False
    needs_raw = inp.sel.cards[key].get("needs", "none")
    needs = (
        []
        if needs_raw.strip() == "none"
        else [t.strip() for t in needs_raw.split(",") if t.strip()]
    )
    if any(t not in person["capabilities"] for t in needs):
        return False
    return person["load"] != "light" or fits_light(inp, person, key)


def ratio(held: dict, person: dict) -> Fraction:
    return Fraction(held.get(person["id"], 0), person.get("share", 1))


def light_ceiling(inp: Inputs) -> int:
    """The lower of `max_share_percent` of the selected set, rounded down, and `max_stories` when it is not null."""
    lp = inp.sel.cfg["light_profile"]
    ceiling = len(inp.selected) * lp["max_share_percent"] // 100
    return ceiling if lp.get("max_stories") is None else min(ceiling, lp["max_stories"])


def over_ceiling(inp: Inputs, person: dict, held: dict, extra: int) -> bool:
    """Would `extra` more stories take a light person past the ceiling? Rules 6 and 7 both stop there; a ruling is the approver's own act."""
    return person["load"] == "light" and held.get(
        person["id"], 0
    ) + extra > light_ceiling(inp)


def lowest_ratio(held: dict, people: list) -> dict:
    return min(
        people, key=lambda p: ratio(held, p)
    )  # min keeps the first of equals: the config order


def rules_1_to_4(inp: Inputs, key: str, cands: list) -> tuple | None:
    ids = {p["id"] for p in cands}
    ruling = selection.latest(inp.sel.rulings, ("person",), key)
    if ruling and ruling["value"] in ids:
        return ruling["value"], "person-ruling"
    og = inp.sel.ongoing.get(key)
    if og and og["picked_up"] == "picked-up":
        evidence = [a.lower() for a in selection.evidence_logins(inp.sel, key, og)]
        for login in evidence:
            for p in cands:
                if p["login"].lower() == login:
                    return p["id"], "picked-up"
    owner = area_owner(inp, key)
    if owner in ids:
        return owner, "area-owner"
    for login in inp.assignees.get(key, []):
        for p in cands:
            if p["login"].lower() == login.lower():
                return p["id"], "github-assignee"
    return None


def propose_owner(
    inp: Inputs, theme_keys: list, cands: dict, placed: dict, held: dict
) -> tuple:
    """(person id or None, basis): the eligible person holding most of the theme through rules 1 to 4, else the lowest ratio."""
    eligible = []
    for p in inp.sel.cfg["people"]:
        if p["status"] != "active" or not any(p in cands[k] for k in theme_keys):
            continue
        if p["load"] == "light" and not all(fits_light(inp, p, k) for k in theme_keys):
            continue
        if over_ceiling(inp, p, held, sum(1 for k in theme_keys if k not in placed)):
            continue
        eligible.append(p)
    if not eligible:
        return None, "none"
    count = {
        p["id"]: sum(
            1
            for k in theme_keys
            if placed.get(k, ("", ""))[0] == p["id"] and placed[k][1] != "same-owner"
        )
        for p in eligible
    }
    top = max(count.values())
    if top > 0:
        holders = [p for p in eligible if count[p["id"]] == top]
        if len(holders) == 1:
            return holders[0]["id"], "most-held"
        return lowest_ratio(held, holders)["id"], "lowest-ratio"
    return lowest_ratio(held, eligible)["id"], "lowest-ratio"


def assign(inp: Inputs) -> Outcome:
    people = people_by_id(inp)
    keys = sorted((r["key"] for r in inp.selected), key=keymod.parse_key)
    theme_of = {r["key"]: base_theme(r["theme"]) for r in inp.selected}
    cands = {
        k: [p for p in inp.sel.cfg["people"] if is_candidate(inp, p, k)] for k in keys
    }
    no_owner = [k for k in keys if not cands[k]]
    if no_owner:
        return Outcome([], [], no_owner, [])
    placed: dict = {}  # key -> (person id, rule)
    split: dict = {}  # key -> split rule name
    held: dict = {}
    for k in keys:  # rules 1 to 4
        hit = rules_1_to_4(inp, k, cands[k])
        if hit:
            placed[k] = hit
            held[hit[0]] = held.get(hit[0], 0) + 1
    changed = True
    while changed:  # rule 5: an unplaced member follows its placed partner
        changed = False
        for a, b in inp.same_owner:
            for x, y in ((a, b), (b, a)):
                if x in placed and y in keys and y not in placed and x in keys:
                    owner = placed[x][0]
                    if any(p["id"] == owner for p in cands[y]):
                        placed[y] = (owner, "same-owner")
                        held[owner] = held.get(owner, 0) + 1
                        changed = True
    placed14 = dict(placed)
    by_theme: dict = {}
    for k in keys:
        by_theme.setdefault(theme_of[k], []).append(k)
    theme_rows = []
    owner_of: dict = {}
    for name in sorted(
        by_theme, key=lambda n: (-len(by_theme[n]), n)
    ):  # rule 6, the largest themes first
        tkeys = by_theme[name]
        ruling = selection.latest(inp.sel.rulings, ("theme-owner",), name)
        if (
            ruling
            and ruling["value"] in people
            and people[ruling["value"]]["status"] == "active"
        ):
            owner, basis = ruling["value"], "theme-owner-ruling"
        else:
            owner, basis = propose_owner(inp, tkeys, cands, placed14, held)
        owner_of[name] = owner
        feature, reason = inp.feature_of.get(name, (VOCAB["feature_other_id"], "none"))
        theme_rows.append(
            {
                "theme": name,
                "feature": feature,
                "feature_reason": reason,
                "owner": owner or "",
                "basis": basis,
                "stories": "",
            }
        )
        for k in tkeys:
            if k in placed:
                continue
            if owner and any(p["id"] == owner for p in cands[k]):
                placed[k] = (owner, "theme-owner")
            else:
                room = [p for p in cands[k] if not over_ceiling(inp, p, held, 1)]
                pick = lowest_ratio(
                    held, room or cands[k]
                )  # a story whose only candidates are at the ceiling still needs an owner
                placed[k] = (pick["id"], "theme-owner")
                missing_access = (
                    owner is None
                    or selection.effective_access(
                        inp.sel, people[owner], keymod.parse_key(k)[0]
                    )
                    != "write"
                )
                split[k] = "no-access" if missing_access else "no-capability"
            held[placed[k][0]] = held.get(placed[k][0], 0) + 1
    _light_rule(inp, keys, theme_of, by_theme, cands, placed, split, held)
    rows, unverified = [], set()
    leaving = {
        p["login"].lower(): p
        for p in inp.sel.cfg["people"]
        if p["status"] in ("leaving", "left")
    }
    for k in keys:
        pid, rule = placed[k]
        name = theme_of[k]
        if rule in (
            "person-ruling",
            "picked-up",
            "area-owner",
            "github-assignee",
            "same-owner",
            "light-rule",
        ) and pid != owner_of.get(name):
            split.setdefault(k, rule)
        notes = []
        if selection_access_unknown(inp, people[pid], k):
            notes.append("access not verified")
            unverified.add((pid, keymod.parse_key(k)[0]))
        gone = [a for a in inp.assignees.get(k, []) if a.lower() in leaving]
        for login in gone:
            notes.append(
                f"{login} is still assigned and is not a candidate; ruling assignee-remove would clear it"
            )
        rows.append(
            {
                "key": k,
                "person": pid,
                "rule": rule,
                "theme": name,
                "split_rule": split.get(k, ""),
                "start_check": "yes" if gone else "no",
                "detail": "; ".join(notes),
            }
        )
    for row in theme_rows:
        row["stories"] = ",".join(k for k in keys if theme_of[k] == row["theme"])
    return Outcome(
        rows, sorted(theme_rows, key=lambda r: r["theme"]), [], sorted(unverified)
    )


def selection_access_unknown(inp: Inputs, person: dict, key: str) -> bool:
    return (inp.sel.live_access.get(person["id"]) or {}).get(
        keymod.parse_key(key)[0]
    ) == "unknown"


def _light_rule(inp, keys, theme_of, by_theme, cands, placed, split, held) -> None:
    """Rule 7: move only rule-6 stories that fit the light profile to a light person, whole themes first, smallest first, up to the ceiling."""
    lp = inp.sel.cfg.get("light_profile")
    if not lp:
        return
    for person in [
        p
        for p in inp.sel.cfg["people"]
        if p["load"] == "light" and p["status"] == "active"
    ]:
        ceiling = light_ceiling(inp)
        movable = {
            k
            for k in keys
            if placed[k][1] == "theme-owner"
            and placed[k][0] != person["id"]
            and any(p["id"] == person["id"] for p in cands[k])
        }
        units = []
        for name, tkeys in by_theme.items():
            fit = sorted(k for k in tkeys if k in movable)
            if fit:
                whole = len(fit) == len(tkeys)
                units.append(
                    (
                        0 if whole else 1,
                        max(SIZE_RANK[inp.sel.cards[k]["size"]] for k in fit),
                        len(fit),
                        name,
                        fit,
                    )
                )
        for _w, _s, _n, _name, fit in sorted(units, key=lambda u: u[:4]):
            if held.get(person["id"], 0) + len(fit) > ceiling:
                continue  # never padded: a unit that does not fit stays where it is
            for k in fit:
                held[placed[k][0]] -= 1
                placed[k] = (person["id"], "light-rule")
                split[k] = "light-rule"
                held[person["id"]] = held.get(person["id"], 0) + 1


# ---------------------------------------------------------------- loading
def shared_scope_of(run: state.Run) -> tuple:
    """(the same-owner pairs, the set of keys whose scope is shared): the stories that the `shared-scope` light-profile tag keeps from a
    light person. The plan builder and the ruling check both read it here, so they agree."""
    same = [
        (r["key_a"], r["key_b"]) for r in selection._read(run, "plan", "same-owner.tsv")
    ]
    shared = {k for pair in same for k in pair}
    for r in selection._read(run, "plan", "overlaps.tsv"):
        if r["kind"] == "merge-scope":
            shared.update((r["key_a"], r["key_b"]))
    return same, shared


def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
    sel = selection.load_inputs(run, cfg, facts)
    rows = [
        r for r in tables.read(run.p("plan", "selection.tsv")) if r["in_out"] == "in"
    ]
    same, shared = shared_scope_of(run)
    assignees = {
        r["key"]: [a for a in r["assignees"].split(",") if a]
        for r in selection._read(run, "issues.tsv")
    }
    feature_of: dict = {}
    if run.p("plan", "buckets.md").is_file():
        sections = themes.split_sections(
            run.p("plan", "buckets.md").read_text(encoding="utf-8")
        )
        for t in themes.parse_themes(sections.get("Themes", "")):
            feature_of.setdefault(
                base_theme(t["name"]),
                (t["feature"] or VOCAB["feature_other_id"], t["reason"] or "none"),
            )
    return Inputs(
        sel=sel,
        selected=rows,
        same_owner=same,
        shared_scope=shared,
        assignees=assignees,
        feature_of=feature_of,
    )
