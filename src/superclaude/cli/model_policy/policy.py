"""The owner's recorded model rules, as pure functions.

The rules are the decision table of issue 1704 (parent: issue 1455). Where they do
not settle a case the result is ``held``.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from pathlib import Path

from superclaude.cli.model_policy.lookup import (
    MAX_ATTEMPTS,
    PASSING,
    Entry,
    ModelPage,
)
from superclaude.cli.review.decide.eval.evidence import GW_PREFIX

_SETTINGS = Path(__file__).resolve().parents[1] / "user_settings_defaults.json"

_PREVIEW_WORDS = {"preview", "beta", "exp", "experimental", "rc"}
# A year or full date, a zero-padded number ("05-06"), or a month 10-12 with a day 10-31.
_DATE_LIKE = re.compile(
    r"\d{4}|(?<!\d)0\d|(?<!\d)1[0-2][-_. /](?:[12]\d|3[01])(?![\dA-Za-z])"
)


@dataclass(frozen=True)
class ModelId:
    family: str
    version: tuple[int, ...]
    words: tuple[str, ...]  # non-number parts, original case
    shape: str  # the ID as written, case kept, each version run as "#"


def split_id(model_id: str) -> ModelId:
    """Split an ID into its words and its version numbers (``qwen4-max`` is version 4)."""
    # A version stuck between two words ("example6opus"); "4o" and "70b" stay whole.
    spaced = re.sub(
        r"(?<=[A-Za-z]{2})(\d+(?:\.\d+)*)(?=[A-Za-z]{2})", r"-\1-", model_id
    )
    tokens: list[str] = []
    for part in re.split(r"[-_. /]+", spaced):
        # "qwen4" is a name plus a version.
        glued = re.fullmatch(r"([A-Za-z]+)(\d+)", part)
        tokens.extend(glued.groups() if glued else [part])
    words = tuple(t for t in tokens if t and not t.isdigit())
    version = tuple(int(t) for t in tokens if t.isdigit())
    # "4-6" and "4.6" are one version run; any other spelling difference stays visible.
    shape = re.sub(r"\d+(?:[-.]\d+)*(?![\dA-Za-z])", "#", model_id)
    return ModelId("-".join(w.lower() for w in words), version, words, shape)


def is_eligible(model_id: str) -> bool:
    """Backstop for row 1: contributor copies and picker spellings are never onboarded."""
    lowered = model_id.lower()
    return not (
        "-contributor" in lowered or "[1m]" in lowered or lowered.startswith(GW_PREFIX)
    )


def _without_version(shape: str) -> str:
    return re.sub(r"[-_. /]?#", "", shape).lstrip("-_. /")


def is_unclear_lineage(model_id: str, placed: Iterable[str]) -> bool:
    """Preview, date suffix, ``-latest``, or a placed family's words written another way."""
    new = split_id(model_id)
    if (
        any(w.lower() in _PREVIEW_WORDS for w in new.words)
        or model_id.lower().endswith("-latest")
        or _DATE_LIKE.search(model_id)
    ):
        return True
    words = [w.lower() for w in new.words]
    for other_id in placed:
        other = split_id(other_id)
        other_words = [w.lower() for w in other.words]
        if sorted(words) != sorted(other_words) and "".join(words) != "".join(
            other_words
        ):
            continue
        mine, theirs = new.shape, other.shape
        if not (new.version and other.version):
            mine, theirs = _without_version(mine), _without_version(theirs)
        if mine != theirs:
            return True
    return False


class TierPageError(ValueError):
    """The tier page does not hold the tables the rules need."""


@dataclass(frozen=True)
class Tier:
    window: int
    ids: tuple[str, ...]  # failover order


@dataclass(frozen=True)
class TierPage:
    tiers: dict[str, Tier]  # "tier1a" ..., in page order
    retired: frozenset[str]
    editions: frozenset[str]  # of every current score row, e.g. "v5.1"

    @property
    def placed(self) -> tuple[str, ...]:
        return tuple(dict.fromkeys(i for tier in self.tiers.values() for i in tier.ids))


def _section(text: str, marker: str) -> list[str]:
    """The heading line starting with ``marker`` and the lines under it, up to the next
    heading of the same or a higher level."""
    level = marker.split()[0]
    lines, inside = [], False
    for line in text.splitlines():
        if line.startswith(marker):
            inside = True
            lines.append(line)
        elif inside and re.match(rf"#{{1,{len(level)}}} ", line):
            break
        elif inside:
            lines.append(line)
    return lines


def _rows(lines: list[str]) -> list[list[str]]:
    """All table lines in ``lines`` as cell lists, minus the first two (header and rule).

    Expects one table: a second one would have its header read as rows.
    """
    rows = [
        [cell.strip() for cell in line.strip().strip("|").split("|")]
        for line in lines
        if line.startswith("|")
    ]
    return rows[2:]


def read_tiers(text: str) -> TierPage:
    """Membership, order, windows, retired IDs and row editions; no score or price."""
    tiers: dict[str, Tier] = {}
    for cells in _rows(_section(text, "## 1.")):
        name = re.search(r"Tier (\w+)", cells[0])
        window = re.fullmatch(r"(\d+)K", cells[5]) if len(cells) > 5 else None
        ids = tuple(re.findall(r"`([^`]+)`", cells[2])) if len(cells) > 2 else ()
        if not (name and window and ids):
            raise TierPageError(f"unreadable tier row: {cells[0]}")
        tiers[f"tier{name[1].lower()}"] = Tier(int(window[1]) * 1000, ids)
    if not tiers:
        raise TierPageError("no tier table")

    retired = frozenset(
        model_id
        for cells in _rows(_section(text, "## 4."))
        for model_id in re.findall(r"`([^`]+)`", cells[0])
    )
    if not retired:
        raise TierPageError("no removed-models table")

    scoreboard = _section(text, "### 2a.")
    heading = re.search(r"v(\d+(?:\.\d+)*)", scoreboard[0]) if scoreboard else None
    editions = set()
    for cells in _rows(scoreboard):
        if len(cells) < 4 or cells[2].startswith("Removed"):
            continue
        mark = re.search(r"\(v(\d+(?:\.\d+)*)\)", cells[3])
        found = mark or heading
        if not found:
            raise TierPageError(f"no index edition for row {cells[0]}")
        editions.add(f"v{found[1]}")
    if not editions:
        raise TierPageError("no current score row")
    return TierPage(tiers, retired, frozenset(editions))


PARENT = "https://github.com/IronbellyOrg/IronClaude/issues/1455"
BENCHMARKS = (
    "intelligence_index",
    "hle_diamond",
    "terminal_bench_4_0",
    "terminal_bench_4_1",
)


def not_eligible(model_id: str, page: TierPage) -> bool:
    """Row 1: never onboarded, already placed or retired. No request is sent for it."""
    return (
        not is_eligible(model_id) or model_id in page.placed or model_id in page.retired
    )


def default_effort(model_id: str | None) -> str | None:
    """The shipped effort for ``model_id``, else the global level."""
    settings = json.loads(_SETTINGS.read_text(encoding="utf-8"))
    own = settings.get("modelSettings", {}).get(model_id or "", {})
    return own.get("effortLevel") or settings.get("effortLevel")


def _number(value: object) -> bool:
    return isinstance(value, (int, float))


def _shared_efforts(mine: ModelPage, theirs: ModelPage) -> list[tuple[Entry, Entry]]:
    """Both models' entries at every effort both pages show, default efforts first."""
    order = dict.fromkeys((mine.default.effort, theirs.default.effort, *mine.by_effort))
    return [
        (mine.by_effort[effort], theirs.by_effort[effort])
        for effort in order
        if effort in mine.by_effort and effort in theirs.by_effort
    ]


def _window(page: ModelPage) -> int | str:
    """The default entry's window, else the first one the page publishes."""
    entries = (page.default, *page.by_effort.values())
    windows = (entry.context_window_tokens for entry in entries)
    return next((window for window in windows if _number(window)), "n/a")


# Page rule 5: a price inside both ranges is Tier 0 only.
BAND = {"input": (8.0, 10.0), "output": (40.0, 50.0)}


def _price_side(price: dict) -> str | None:
    """``inside`` or ``below`` the rule 5 band, or ``None`` when rule 5 settles nothing."""
    sides = set()
    for key, (low, high) in BAND.items():
        value = price[key]
        if not _number(value) or value < low:
            sides.add("below")
        else:
            sides.add("inside" if value <= high else "above")
    return sides.pop() if len(sides) == 1 and "above" not in sides else None


def _signs(mine: ModelPage, theirs: ModelPage) -> dict[str, set[int]]:
    """Per benchmark, at every shared effort: 1 ``mine`` higher, 0 equal, -1 lower."""
    signs: dict[str, set[int]] = {}
    for new, old in _shared_efforts(mine, theirs):
        for name in BENCHMARKS:
            a, b = new.scores[name], old.scores[name]
            if _number(a) and _number(b):
                signs.setdefault(name, set()).add((a > b) - (a < b))
    return signs


def _dominates(theirs: ModelPage, mine: ModelPage, signs: dict) -> bool:
    """Page rule 2: higher on the three evals and cheaper on the three token prices."""
    if any(signs.get(name) != {-1} for name in BENCHMARKS[:3]):
        return False
    prices = [
        (theirs.default.price_per_million[key], value)
        for key, value in mine.default.price_per_million.items()
    ]
    return all(_number(a) and _number(b) and a < b for a, b in prices)


def _fitting_tiers(working: dict, compared: dict, allowed: list[str]) -> list[str]:
    """Tiers whose range holds the scores; else the end tier when above or below all."""
    ranges: dict[str, dict[str, set[int]]] = {}
    for tier in allowed:
        for member in working[tier]:
            for name, signs in compared.get(member, {}).items():
                ranges.setdefault(tier, {}).setdefault(name, set()).update(signs)
    holding = [
        tier
        for tier, found in ranges.items()
        if all(signs not in ({1}, {-1}) for signs in found.values())
    ]
    if holding:
        return holding
    every = [signs for found in ranges.values() for signs in found.values()]
    if every and all(signs == {1} for signs in every):
        return allowed[:1]
    if every and all(signs == {-1} for signs in every):
        return allowed[-1:]
    return []


def _position(members: list[str], compared: dict) -> int | None:
    """The one index after every better member and before every worse one."""
    better, worse = [], []
    for index, member in enumerate(members):
        signs = set().union(*compared.get(member, {}).values())
        if signs == {-1}:
            better.append(index)
        elif signs == {1}:
            worse.append(index)
        elif signs:
            return None
    first = max(better, default=-1) + 1
    last = min(worse, default=len(members))
    return first if first == last else None


class _Run:
    """One decision run: the working copy of the tiers and the pages read once."""

    def __init__(self, page: TierPage, read_page: Callable[[str], ModelPage | None]):
        self.page = page
        self.working = {name: list(tier.ids) for name, tier in page.tiers.items()}
        self._read_page = read_page
        self.pages: dict[str, ModelPage | None] = {}

    def read(self, model_id: str) -> ModelPage | None:
        if model_id not in self.pages:
            self.pages[model_id] = self._read_page(model_id)
        return self.pages[model_id]

    def predecessor(self, model_id: str) -> str | None:
        """Highest version of the family in the working copy."""
        family = split_id(model_id).family
        same = [
            other
            for ids in self.working.values()
            for other in ids
            if split_id(other).family == family
        ]
        return max(same, key=lambda other: split_id(other).version, default=None)

    def is_older(self, model_id: str) -> bool:
        """Row 4: not a higher version than the family's placed one."""
        predecessor = self.predecessor(model_id)
        return predecessor is not None and (
            split_id(model_id).version <= split_id(predecessor).version
        )

    def read_needed(self, model_id: str) -> None:
        self.read(model_id)
        predecessor = self.predecessor(model_id)
        for ids in self.working.values():
            if predecessor is None or predecessor in ids:
                for member in list(ids):
                    if member != model_id:
                        self.read(member)

    def editions(self) -> set[str]:
        read = {found.edition for found in self.pages.values() if found}
        return read | self.page.editions

    def members(self) -> list[str]:
        return list(dict.fromkeys(m for ids in self.working.values() for m in ids))

    def unread_members(self, model_id: str, predecessor: str) -> list[str]:
        """Notes for unreadable pages of the others in the upgraded model's tiers."""
        pair = {model_id, predecessor}
        return sorted(
            {
                f"The page of {member} could not be read."
                for ids in self.working.values()
                if pair & set(ids)
                for member in ids
                if member not in pair and self.pages.get(member, True) is None
            }
        )


def _record(model_id: str, availability: dict | None) -> dict:
    candidate_id = f"gateway-model:{model_id}"
    return {
        "candidate_id": candidate_id,
        "upstream_id": model_id,
        "parent": PARENT,
        "group": [candidate_id],
        "action": "held",
        "reason": "",
        "predecessor": None,
        "availability": availability,
        "placements": [],
        "settings": None,
        "evidence": None,
        "open_questions": [],
    }


def _end(record: dict, action: str, reason: str, *questions: str) -> None:
    record.update(action=action, reason=reason)
    record["open_questions"].extend(questions)


def _evidence(
    mine: ModelPage,
    entry: Entry,
    theirs: ModelPage | None,
    other: Entry | None,
) -> dict:
    increase = None
    if theirs:
        pairs = [
            (mine.default.price_per_million[k], theirs.default.price_per_million[k])
            for k in mine.default.price_per_million
        ]
        known = [(new, old) for new, old in pairs if _number(new) and _number(old)]
        increase = any(new > old for new, old in known) if known else None
    return {
        "edition": mine.edition,
        "predecessor_edition": theirs.edition if theirs else None,
        "effort": entry.effort,
        "read": mine.read,
        "source": mine.source,
        "scores": entry.scores,
        "predecessor_scores": other.scores if other else None,
        "price_per_million": mine.default.price_per_million,
        "predecessor_price_per_million": (
            theirs.default.price_per_million if theirs else None
        ),
        "price_increase": increase,
        "context_window_tokens": _window(mine),
        "predecessor_context_window_tokens": _window(theirs) if theirs else None,
    }


def _upgrade(run: _Run, record: dict, predecessor: str) -> None:
    """Rows 5 to 9 for a higher version of a placed family."""
    model_id = record["upstream_id"]
    record["predecessor"] = predecessor
    mine, theirs = run.read(model_id), run.read(predecessor)
    if mine is None or theirs is None:
        which = model_id if mine is None else predecessor
        return _end(
            record,
            "held",
            "lookup_failed",
            f"The page of {which} could not be read; check its published evidence.",
        )
    pairs = _shared_efforts(mine, theirs)
    compared = [
        (pair, name)
        for pair in pairs
        for name in BENCHMARKS
        if _number(pair[0].scores[name]) and _number(pair[1].scores[name])
    ]
    lower = [p for p, name in compared if p[0].scores[name] < p[1].scores[name]]
    shown = (
        lower or [p for p, _ in compared] or pairs or [(mine.default, theirs.default)]
    )
    entry, other = shown[0]
    record["evidence"] = _evidence(mine, entry, theirs, other)
    if run.editions() != {mine.edition}:
        return _end(record, "held", "edition_changed", "Refresh the whole score table.")
    found = {name for _, name in compared}
    missing = [name for name in BENCHMARKS if name not in found]
    if missing:
        record["open_questions"].append(
            f"Not compared, no shared effort level has both scores: {', '.join(missing)}."
        )
    if lower:
        return _end(record, "held", "regression_score")
    new_window, old_window = _window(mine), _window(theirs)
    if _number(new_window) and _number(old_window) and new_window < old_window:
        return _end(record, "held", "regression_window")
    tiers = [name for name, ids in run.working.items() if predecessor in ids]
    for name in tiers:
        run.working[name][run.working[name].index(predecessor)] = model_id
    record["placements"] = [{"tier": name} for name in tiers]
    return _end(record, "replace", "higher_version")


def _undecided(record: dict, *cases: str) -> None:
    _end(
        record,
        "held",
        "placement_undetermined",
        *(f"Not decided: {case}" for case in cases),
    )


def _beaten_by(other: str) -> str:
    return (
        f"page rule 2: {other} beats it on intelligence, HLE-Diamond and "
        "Terminal-Bench 4.0 at lower input, cached-input and output prices. "
        "Confirm how to record it."
    )


def _rank(run: _Run, record: dict) -> tuple[str, int] | None:
    """Rows 10 to 12 against the members alone: the tier and gap the scores claim,
    or ``None`` with the record already held."""
    model_id = record["upstream_id"]
    mine = run.read(model_id)
    record["open_questions"] += sorted(
        f"The page of {member} could not be read."
        for member in run.members()
        if run.pages.get(member, True) is None
    )
    if mine is None:
        return _end(
            record,
            "held",
            "lookup_failed",
            f"The page of {model_id} could not be read.",
        )
    entries = (mine.default, *mine.by_effort.values())
    scored = [e for e in entries if any(_number(v) for v in e.scores.values())]
    record["evidence"] = _evidence(mine, (scored or entries)[0], None, None)
    if run.editions() != {mine.edition}:
        return _end(record, "held", "edition_changed", "Refresh the whole score table.")
    if not scored:
        return _end(record, "held", "no_scores")
    side = _price_side(mine.default.price_per_million)
    if side is None:
        return _undecided(
            record,
            "the price is above the rule 5 band, or only one of input and output "
            "is inside it.",
        )
    allowed = [t for t in run.page.tiers if (t == "tier0") == (side == "inside")]
    compared = {
        member: _signs(mine, page)
        for member in run.members()
        if (page := run.pages.get(member))
    }
    found = {name for signs in compared.values() for name in signs}
    missing = [name for name in BENCHMARKS if name not in found]
    if missing:
        record["open_questions"].append(
            f"Not compared, no shared effort level has both scores: {', '.join(missing)}."
        )
    tiers = _fitting_tiers(run.working, compared, allowed)
    if len(tiers) != 1:
        case = "two or more tiers fit" if tiers else "a gap, or nothing comparable"
        return _undecided(
            record,
            f"{case}. Tiers the price allows: {', '.join(allowed)}; "
            f"tiers the scores fit: {', '.join(tiers) or 'none'}.",
        )
    tier = tiers[0]
    index = _position(run.working[tier], compared)
    if index is None:
        return _undecided(
            record,
            f"no single position in {tier} (a tie, disagreeing benchmarks, a tier out "
            "of score order, or a member with nothing comparable there).",
        )
    return tier, index


def _place_new(run: _Run, records: list[dict]) -> None:
    """Judge the new families together, so input order never picks a winner."""
    claims = {r["upstream_id"]: (r, *c) for r in records if (c := _rank(run, r))}
    highest = {}  # family -> its highest version, the only one that takes part
    for i in sorted(claims, key=lambda i: split_id(i).version):
        highest[split_id(i).family] = i
    top = {i: claims[i] for i in highest.values()}

    def order(a: str, b: str) -> set[int]:
        return set().union(*_signs(run.pages[a], run.pages[b]).values())

    def fits(a: str, b: str) -> bool:
        found, mine, other = order(a, b), top[a][2], top[b][2]
        if mine == other:
            return found in ({1}, {-1})
        return not found or found == ({1} if mine < other else {-1})

    def circular(ids: list[str]) -> bool:
        left = set(ids)
        while low := {a for a in left if all(order(a, b) != {1} for b in left)}:
            left -= low
        return bool(left)

    def beaten(a: str, others: list[str]) -> list[str]:
        mine = run.pages[a]
        return sorted(
            b
            for b in others
            if (page := run.pages.get(b)) and _dominates(page, mine, _signs(mine, page))
        )

    by_member = {a: beaten(a, run.members()) for a in top}
    free = [a for a in top if not by_member[a]]
    # Collect every reason first: a held candidate still ties, contradicts or circles.
    cases, gaps = {}, {}
    for a, (_, tier, gap) in top.items():
        found = cases[a] = []
        peers = [b for b in top if b != a and top[b][1] == tier]
        if clashes := sorted(b for b in peers if not fits(a, b)):
            found.append(
                f"no single position in {tier}: no order follows between it and "
                f"{', '.join(clashes)}."
            )
        group = sorted(b for b in top if top[b][1:] == (tier, gap))
        if circular(group):
            found.append(
                f"no single position in {tier}: the scores order "
                f"{', '.join(group)} in a circle."
            )
        found += [_beaten_by(b) for b in by_member[a] or beaten(a, free)]
        if not found:
            gaps.setdefault((tier, gap), []).append(a)

    for name, members in run.working.items():
        placed = []
        for gap in range(len(members) + 1):
            ids = gaps.get((name, gap), [])
            wins = {a: sum(order(a, b) == {1} for b in ids) for a in ids}
            placed += sorted(ids, key=wins.get, reverse=True)
            placed += members[gap : gap + 1]
        run.working[name] = placed
    for i, (record, tier, _) in claims.items():
        higher = highest[split_id(i).family]
        if i != higher and cases[higher]:
            _undecided(
                record, f"a higher new version of this family, {higher}, is held."
            )
        elif i != higher:
            _end(record, "held", "unclear_lineage")
        elif cases[i]:
            _undecided(record, *cases[i])
        else:
            record["placements"] = [{"tier": tier}]
            _end(record, "add", "ranked_in_tier")


def _finish(run: _Run, records: list[dict], effort_for: Callable) -> None:
    """Fill placements, settings and groups from the final working copy."""
    changed = [record for record in records if record["placements"]]
    for record in changed:
        replacing = record["action"] == "replace"
        placements = []
        for placement in record["placements"]:
            name = placement["tier"]
            tier = run.page.tiers[name]
            placements.append(
                {
                    "tier": name,
                    "index": run.working[name].index(record["upstream_id"]),
                    "before": list(tier.ids),
                    "after": list(run.working[name]),
                    "tier_window": tier.window,
                    "slot_window": "preserve" if replacing else "tier_default",
                }
            )
        record["placements"] = placements
        windows = {p["tier_window"] for p in placements}
        record["settings"] = {
            "source": "inherit_predecessor" if replacing else "tier_default",
            "tier_window": windows.pop() if len(windows) == 1 else None,
            "effort": effort_for(record["predecessor"]),
        }
    # Records that touch a common tier, directly or through another, are one group.
    groups: list[tuple[set[str], list[dict]]] = []
    for record in changed:
        tiers = {p["tier"] for p in record["placements"]}
        members = [record]
        for group in [g for g in groups if g[0] & tiers]:
            tiers |= group[0]
            members = group[1] + members
            groups.remove(group)
        groups.append((tiers, members))
    order = [record["candidate_id"] for record in records]
    for _, members in groups:
        ids = sorted((m["candidate_id"] for m in members), key=order.index)
        for member in members:
            member["group"] = ids


def decide(
    model_ids: Iterable[str],
    page: TierPage,
    availability: dict[str, dict],
    read_page: Callable[[str], ModelPage | None],
    effort_for: Callable[[str | None], str | None] = default_effort,
) -> list[dict]:
    """One record per candidate, by the decision table of issue 1704.

    ``availability`` holds the request result of every ID that is not ``not_eligible``.
    ``read_page`` returns ``None`` for a page that cannot be read.
    """
    run = _Run(page, read_page)
    records, pending = [], []
    for model_id in dict.fromkeys(model_ids):
        ineligible = not_eligible(model_id, page)
        record = _record(model_id, None if ineligible else availability[model_id])
        records.append(record)
        if ineligible:
            _end(record, "ignore", "not_eligible")
            continue
        result = record["availability"]
        if result["outcome"] != "answered":
            retry = result["outcome"] in PASSING and result["attempt"] < MAX_ATTEMPTS
            _end(record, "retry" if retry else "held", "availability")
        elif is_unclear_lineage(model_id, page.placed) or run.is_older(model_id):
            _end(record, "held", "unclear_lineage")
        else:
            pending.append(record)
    # Two spellings of one version: all are held (row 4), also one held above.
    spellings = {}
    for record in records:
        if record["reason"] != "not_eligible":
            found = split_id(record["upstream_id"])
            spellings.setdefault((found.family, found.version), []).append(record)
    for twins in [t for t in spellings.values() if len(t) > 1]:
        for record in twins:
            others = [t["upstream_id"] for t in twins if t is not record]
            _end(
                record,
                "held",
                "unclear_lineage",
                f"Also listed as {', '.join(sorted(others))}: one version spelled twice.",
            )
            if record in pending:
                pending.remove(record)
    # Each page is read before any upgrade or new family is decided. Upgrades go
    # highest version first and new families are judged together, so input order
    # picks no winner.
    for record in pending:
        run.read_needed(record["upstream_id"])
    upgrades = [r for r in pending if run.predecessor(r["upstream_id"])]
    new = [r for r in pending if not run.predecessor(r["upstream_id"])]
    upgrades.sort(key=lambda r: split_id(r["upstream_id"]).version, reverse=True)
    for record in upgrades:
        model_id = record["upstream_id"]
        if run.is_older(model_id):
            _end(record, "held", "unclear_lineage")
        else:
            predecessor = run.predecessor(model_id)
            _upgrade(run, record, predecessor)
            record["open_questions"] += run.unread_members(model_id, predecessor)
    _place_new(run, new)
    _finish(run, records, effort_for)
    return records
