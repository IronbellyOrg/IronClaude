#!/usr/bin/env python3
"""Apply approved model decisions to this checkout, or refresh tier page scores.

    uv run python update_models.py --decisions FILE --out DIR
        [--extras FILE] [--repo DIR] [--date YYYY-MM-DD]
    uv run python update_models.py --refresh EVIDENCE.json --out DIR [--repo DIR]

--decisions reads a `model-decisions/1` file and edits a closed list of files.
Each group of related models is applied completely or held. It never ranks or
reorders, and it never commits, pushes or calls a network. It writes
DIR/result.json and the diff. Exit 0: no actionable record held. 3: at least
one held. 1: bad input or internal error. Read `status` in result.json.

DIR holds the only record of what the tool wrote (result.json and owned/): keep
it, and rerun with the same files and --out after finishing the required edits.
update.patch holds only the tool's own text, never a person's edits.

Recovery of an interrupted run: result.json then says `"status": "writing"`.
Rerun the same command with the same --out. While result.json holds `pending`
(a fingerprint of each file before and after its write), a file that matches
neither is refused: save your own edit elsewhere, put the original file back and
rerun. If every file was written, the run rebuilds the reports and tests them;
if only some were, the group is held as `partial_state`. To undo by hand,
restore the files in `owned` and `pending`, and the two generated panel records
(golden-resolution.json, panel-golden-packaged-tiers.json), from `base_commit`
(`git restore --source=<base_commit> -- <file>`, or remove a file that commit
does not have), after checking each for your own edits. If the tool cannot
restore its writes after an error, it keeps the records and names the files it
left.

A record says `applied` or `already_applied`, and this run's `coder` rows appear,
only after the tests ran. `unconfirmed` means the run did not finish. `failed`
means the write was undone, except for the files in `left_behind`. `changes` is
input for a rerun, not proof of work.

--refresh reads a `model-edition-refresh/1` file. Only the score cells of
current rows change. The page is never written: the run leaves
DIR/refresh.patch (for `git apply`) and DIR/refresh-result.json. Exit 0:
complete. 3: incomplete, the patch covers the usable rows only. 1: bad input,
nothing written.
"""

from __future__ import annotations

import argparse
import ast
import copy
import datetime
import difflib
import hashlib
import importlib.util
import itertools
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from dataclasses import asdict, dataclass, field
from decimal import Decimal
from pathlib import Path

import models

PAGE = "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md"
EVIDENCE_SCHEMA = "model-edition-refresh/1"
RESULT_SCHEMA = "model-refresh-result/1"
BENCHMARKS = (
    "intelligence_index",
    "hle_diamond",
    "terminal_bench_4_0",
    "terminal_bench_4_1",
)
# Terminal-Bench 4.1 has no column: it is reported and never put in a 4.0 cell.
SCORE_COLUMNS = (
    (re.compile(r"Intelligence \(v[0-9.]+\)"), "intelligence_index"),
    (re.compile(r"HLE-Diamond %"), "hle_diamond"),
    (re.compile(r"Terminal(-Bench)? 4\.0 %"), "terminal_bench_4_0"),
)
PRICE_KEYS = ("input", "cached_input", "output")
PRICE_COLUMNS = {
    "Input": "input",
    "Cached input": "cached_input",
    "Cached": "cached_input",
    "Output": "output",
}
EFFORTS = {"max", "xhigh", "high", "medium", "low", "default", "minimal"}
EDITION = re.compile(r"\bv\d+(?:\.\d+)+\b")
FOOTNOTE = re.compile(r"\s*\[[a-z0-9]+\]")


class BadInput(Exception):
    pass


def _is_score(value: object) -> bool:
    if value == "n/a":
        return True
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


def load_evidence(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise BadInput(f"cannot read evidence: {error}") from error
    if not isinstance(data, dict) or data.get("schema") != EVIDENCE_SCHEMA:
        raise BadInput(f"evidence schema is not {EVIDENCE_SCHEMA}")
    if not isinstance(data.get("read"), str) or not isinstance(data.get("rows"), list):
        raise BadInput("evidence needs a `read` date and a `rows` list")
    names = set()
    for row in data["rows"]:
        if not isinstance(row, dict) or not isinstance(row.get("name"), str):
            raise BadInput("every evidence row needs a name")
        name = row["name"]
        if name in names:
            raise BadInput(f"repeated row name: {name}")
        names.add(name)
        lookup = row.get("lookup")
        outcome = lookup.get("outcome") if isinstance(lookup, dict) else None
        scores = row.get("scores")
        if outcome == "unreadable":
            values = scores.values() if isinstance(scores, dict) else [scores]
            if any(value is not None for value in values):
                raise BadInput(f"{name}: an unreadable row carries a score")
        elif outcome == "read":
            if not isinstance(scores, dict) or not all(
                key in scores and _is_score(scores[key]) for key in BENCHMARKS
            ):
                raise BadInput(f"{name}: each score must be a number or n/a")
            if not EDITION.fullmatch(str(row.get("edition"))):
                raise BadInput(f"{name}: no edition")
            prices = row.get("price_per_million")
            if not isinstance(prices, dict) or not all(
                _is_score(value) for value in prices.values()
            ):
                raise BadInput(f"{name}: each price must be a number or n/a")
        else:
            raise BadInput(f"{name}: lookup outcome must be read or unreadable")
    return data


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _price_differs(shown: str, value) -> bool:
    if value == "n/a":
        return shown not in ("n/a", "subscription")
    try:
        return float(shown.lstrip("$")) != value
    except ValueError:
        return True


def refresh(text: str, evidence: dict) -> tuple[str, dict]:
    """The page with refreshed score cells, and the parts of the result it decides."""
    if not text.endswith("\n"):
        raise BadInput("the page does not end with a newline")
    lines = [line + "\n" for line in text.split("\n")[:-1]]
    found = {row["name"]: row for row in evidence["rows"]}
    results = {
        name: _result(name, row, "no_current_row") for name, row in found.items()
    }
    missing: dict[str, dict] = {}
    differences: list[dict] = []
    removed: set[int] = set()
    header: list[str] | None = None
    in_table = False
    for number, line in enumerate(lines):
        if not line.startswith("|"):
            header, in_table = None, False
            continue
        cells = _cells(line)
        if not in_table:
            in_table = True
            scored = any(SCORE_COLUMNS[0][0].fullmatch(cell) for cell in cells)
            header = cells if scored and {"Model", "Status"} <= set(cells) else None
            continue
        if header is None or set(line.strip()) <= set("|-: "):
            continue
        if len(cells) != len(header):
            raise BadInput(f"page line {number + 1}: cell count differs from header")
        if "Removed" in cells[header.index("Status")]:
            removed.add(number)
            continue
        name = FOOTNOTE.sub("", cells[header.index("Model")]).strip()
        row = found.get(name)
        if row is None:
            missing[name] = _result(name, {}, "missing_from_evidence")
            continue
        label = re.search(r"\(([^()]*)\)$", name)
        labelled = bool(label) and label[1].lower() in EFFORTS
        result = results[name]
        result["effort_labelled"] = labelled
        if row["lookup"]["outcome"] == "unreadable":
            result["reason"] = "unreadable"
            continue
        # Prices are compared before the effort check: an unwritten row can differ too.
        for index, column in enumerate(header):
            price = PRICE_COLUMNS.get(column)
            if price and price in row["price_per_million"]:
                difference = {
                    "name": name,
                    "field": price,
                    "page": cells[index],
                    "evidence": row["price_per_million"][price],
                }
                if (
                    _price_differs(cells[index], difference["evidence"])
                    and difference not in differences
                ):
                    differences.append(difference)
        if labelled and str(row.get("effort")).lower() != label[1].lower():
            result["reason"] = "effort_mismatch"
            continue
        parts = line.split("|")
        for index, column in enumerate(header):
            for pattern, key in SCORE_COLUMNS:
                if pattern.fullmatch(column):
                    value = f"{row['scores'][key]} ({row['edition']})"
                    if cells[index] != value:
                        parts[index + 1] = f" {value} "
        lines[number] = "|".join(parts)
        result["written"], result["reason"] = True, None

    editions = {
        row["edition"] for row in found.values() if row["lookup"]["outcome"] == "read"
    }
    rows = [*results.values(), *missing.values()]
    stale = [
        {"line": number + 1, "text": line.rstrip("\n")}
        for number, line in enumerate(lines)
        if line.startswith("| **Tier")
        or (number not in removed and set(EDITION.findall(line)) - editions)
    ]
    complete = bool(rows) and len(editions) == 1 and all(row["written"] for row in rows)
    return "".join(lines), {
        "status": "complete" if complete else "incomplete",
        "edition": editions.pop() if len(editions) == 1 else None,
        "rows": rows,
        "unmatched_evidence": [
            row["name"] for row in rows if row["reason"] == "no_current_row"
        ],
        "price_differences": differences,
        "stale_text": stale,
    }


def _result(name: str, row: dict, reason: str) -> dict:
    lookup = row.get("lookup") or {}
    return {
        "name": name,
        "written": False,
        "reason": reason,
        "edition": row.get("edition"),
        "effort": row.get("effort"),
        "effort_labelled": False,
        "link": lookup.get("link"),
        "scores": row.get("scores"),
        "price_per_million": row.get("price_per_million"),
    }


# --- decisions: input --------------------------------------------------------

DECISIONS_SCHEMA = "model-decisions/1"
RECORD_KEYS = (
    "candidate_id upstream_id parent group action reason predecessor availability "
    "placements settings evidence open_questions"
).split()
AVAILABILITY_KEYS = (
    "requested_id served_id matches_candidate outcome at route settings attempt"
).split()
PLACEMENT_KEYS = "tier index before after tier_window slot_window".split()
SETTINGS_KEYS = "source tier_window effort".split()
EVIDENCE_KEYS = (
    "edition predecessor_edition effort read source scores predecessor_scores "
    "price_per_million predecessor_price_per_million price_increase "
    "context_window_tokens predecessor_context_window_tokens"
).split()
ACTIONS = ("add", "replace", "held", "retry", "ignore")
SHARED_TIERS = ("tier0", "tier1a", "tier1b", "tier2", "tier2b", "tier3", "tier4")

SKILL = "src/superclaude/skills/ccsession-tag"
PICKER = f"{SKILL}/ccsession-models.json"
READER = f"{SKILL}/models.py"
SETTINGS = "src/superclaude/cli/user_settings_defaults.json"
EXTRAS_SCHEMA = "model-update-extras/1"
DATA = "src/superclaude/cli/review/data"
REVIEW_TIERS = f"{DATA}/review-tiers.default.json"
WONSOL = f"{DATA}/review-panel.wonsol.json"
HANDOFF_ROLES = f"{DATA}/handoff-roles.default.json"
PANEL_CODE = "src/superclaude/cli/review/panel.py"
HANDOFF_TEST = "tests/review/test_review_handoff_template.py"
HANDOFF_CODE = "src/superclaude/cli/review/handoff/roles.py"
NAME_PAGES = (f"{SKILL}/README.md", "docs/reference/review-panel-live7.md")
AGENTS = "src/superclaude/agents"
DECIDE_CODE = "src/superclaude/cli/review/decide/pipeline/resolve.py"
DECIDE_PANELS = "src/superclaude/skills/sc-decide-protocol/panels"
# Pages that list the seat files by name.
SEAT_PAGES = (
    "src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md",
    "docs/testing/release/G03-review-reflect.md",
)
# Records rebuilt from the edited data, and the test modules that write them.
GENERATED = (
    f"{DECIDE_PANELS}/golden-resolution.json",
    "tests/review/fixtures/panel-golden-packaged-tiers.json",
)
WRITERS = (
    "tests/review/test_decide_panels.py",
    "tests/review/test_review_panel_reflect_profile.py",
)
# The runs the Decide record is built from: three run ids, four flag sets.
RUN_IDS = ("run-a", "run-b", "run-c")
RUN_FLAGS = tuple(itertools.product(((), ("haiku",)), (False, True)))
# Launcher tiers the review data holds; tier5* are review-only seats.
LAUNCHER_TIERS = SHARED_TIERS[1:]
# The handoff template pins the number of distinct models in these.
HANDOFF_TIERS = ("tier2", "tier2b", "tier3", "tier4")
EXTRAS_KEYS = {"display_name", "provider", "class", "picker_after", "slots"}
# The branches whose picker version a change must pass are named there, not here.
BRANCH_ROLES = ".github/branch-roles.conf"
# A line holding a date or an issue number is history: it is never rewritten.
HISTORY = re.compile(r"\b20\d\d-\d\d-\d\d\b|\b[Ii]ssues? #?\d+|(?<![\w&])#\d+\b")
VERSION = re.compile(r"\d+(?:[.-]\d+)*")


class Hold(Exception):
    def __init__(self, reason: str, detail: str = ""):
        super().__init__(reason)
        self.reason, self.detail = reason, detail
        self.drafted: dict = {}  # the edits planned before the hold


def _need(condition: object, message: str) -> None:
    if not condition:
        raise BadInput(message)


def _keys(obj: object, keys: list[str], where: str) -> dict:
    _need(isinstance(obj, dict), f"{where} must be an object")
    missing = [key for key in keys if key not in obj]
    _need(not missing, f"{where} lacks {', '.join(missing)}")
    return obj


def _table_text(value: object, where: str) -> None:
    _need(
        isinstance(value, str) and value and not set(value) & set("|`\r\n"),
        f"{where} must be one line of text without | or backtick",
    )


def _model_id(value: object, where: str) -> None:
    _need(
        isinstance(value, str)
        and models._ID.fullmatch(value)
        and not value.endswith("[1m]")
        and not value.startswith("claude-gw-"),
        f"{where} must be a bare model id (no [1m], no claude-gw-): {value!r}",
    )


def load_decisions(path: Path) -> list[dict]:
    """The records of a `model-decisions/1` file, shape checked. Writes nothing."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"), parse_float=Decimal)
    except (OSError, ValueError) as error:
        raise BadInput(f"cannot read decisions: {error}") from error
    _need(
        isinstance(data, dict) and data.get("schema") == DECISIONS_SCHEMA,
        f"decisions schema is not {DECISIONS_SCHEMA}",
    )
    records = data.get("results")
    _need(isinstance(records, list), "decisions need a `results` list")
    seen = set()
    for number, record in enumerate(records):
        where = f"results[{number}]"
        _keys(record, RECORD_KEYS, where)
        candidate = record["candidate_id"]
        _need(isinstance(candidate, str), f"{where}: candidate_id must be text")
        _need(candidate not in seen, f"repeated candidate_id: {candidate}")
        seen.add(candidate)
        _need(record["action"] in ACTIONS, f"{where}: unknown action")
        _model_id(record["upstream_id"], f"{where}.upstream_id")
        _need(
            candidate == f"gateway-model:{record['upstream_id']}",
            f"{where}: candidate_id does not match upstream_id",
        )
        _keys(record["availability"], AVAILABILITY_KEYS, f"{where}.availability")
        if record["action"] in ("add", "replace"):
            _check_actionable(record, where)
    return records


def _check_actionable(record: dict, where: str) -> None:
    group = record["group"]
    _need(
        isinstance(group, list)
        and record["candidate_id"] in group
        and all(isinstance(item, str) for item in group),
        f"{where}: group must list candidate ids, its own included",
    )
    if record["action"] == "replace":
        _model_id(record["predecessor"], f"{where}.predecessor")
        # The picker edit drops the successor before it swaps: the model would be lost.
        _need(
            record["predecessor"] != record["upstream_id"],
            f"{where}: a model cannot replace itself",
        )
    else:
        _need(record["predecessor"] is None, f"{where}: an addition has no predecessor")
    placements = record["placements"]
    _need(
        isinstance(placements, list) and placements,
        f"{where}: an add or replace needs placements",
    )
    tiers = set()
    for placement in placements:
        _keys(placement, PLACEMENT_KEYS, f"{where}.placements")
        window = placement["tier_window"]
        _need(
            type(window) is int and window > 0,
            f"{where}: tier_window must be a whole number",
        )
        tier = placement["tier"]
        _need(tier in SHARED_TIERS and tier not in tiers, f"{where}: bad tier {tier!r}")
        tiers.add(tier)
        for key in ("before", "after"):
            listed = placement[key]
            _need(
                isinstance(listed, list) and listed and len(set(listed)) == len(listed),
                f"{where}: {tier} {key} must be a list of distinct ids",
            )
            for item in listed:
                _model_id(item, f"{where}: {tier} {key}")
        index = placement["index"]
        _need(
            type(index) is int and 0 <= index < len(placement["after"]),
            f"{where}: {tier} index is outside `after`",
        )
    settings = _keys(record["settings"], SETTINGS_KEYS, f"{where}.settings")
    _need(settings["effort"] in EFFORTS, f"{where}.settings.effort is unknown")
    evidence = _keys(record["evidence"], EVIDENCE_KEYS, f"{where}.evidence")
    window = evidence["context_window_tokens"]
    _need(
        window == "n/a" or (type(window) is int and window > 0),
        f"{where}.evidence.context_window_tokens must be a whole number or n/a",
    )
    for key in ("source", "effort", "read", "edition"):
        _table_text(evidence[key], f"{where}.evidence.{key}")
    if evidence["predecessor_edition"] is not None:
        _table_text(
            evidence["predecessor_edition"], f"{where}.evidence.predecessor_edition"
        )
    keys = ["scores", "price_per_million"]
    if record["action"] == "replace":
        keys.append("predecessor_price_per_million")
        if evidence["predecessor_scores"] is not None:  # the scorer had none
            keys.append("predecessor_scores")
    _need(
        evidence["price_increase"] is None or type(evidence["price_increase"]) is bool,
        f"{where}.evidence.price_increase must be true, false or null",
    )
    for key in keys:
        values = evidence[key]
        _need(isinstance(values, dict), f"{where}.evidence.{key} must be an object")
        for name, value in values.items():
            _need(
                value == "n/a"
                or (type(value) in (int, Decimal) and Decimal(value) >= 0),
                f"{where}.evidence.{key}.{name} must be a number or n/a",
            )


def _available(record: dict) -> bool:
    availability = record["availability"]
    return (
        availability["matches_candidate"] is True
        and availability["outcome"] == "answered"
        and availability["requested_id"]
        == availability["served_id"]
        == record["upstream_id"]
    )


def _check_placements(group: list[dict]) -> None:
    """Each `after`, with the group's new models taken back out, is its `before`."""
    old = {r["upstream_id"]: r["predecessor"] for r in group}
    for record in group:
        for placement in record["placements"]:
            tier, after = placement["tier"], placement["after"]
            restored = [old.get(m, m) for m in after]
            restored = [m for m in restored if m is not None]
            if (
                restored != placement["before"]
                or after[placement["index"]] != record["upstream_id"]
            ):
                raise Hold(
                    "order_changed",
                    f"{tier}: {record['upstream_id']} at {placement['index']} would "
                    f"turn {placement['before']} into {after}",
                )


def load_extras(path: Path | None, records: list[dict]) -> dict:
    """{model id: values the decision lacks}. An unknown key or model is an error."""
    if path is None:
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise BadInput(f"cannot read extras: {error}") from error
    _need(
        isinstance(data, dict)
        and set(data) == {"schema", "models"}
        and data["schema"] == EXTRAS_SCHEMA
        and isinstance(data["models"], dict),
        f"extras must be a {EXTRAS_SCHEMA} object with `models`",
    )
    known = {r["upstream_id"] for r in records if r["action"] in ("add", "replace")}
    for model, values in data["models"].items():
        _need(model in known, f"extras name a model the decisions do not: {model}")
        _need(isinstance(values, dict), f"extras for {model} must be an object")
        unknown = set(values) - EXTRAS_KEYS
        _need(not unknown, f"unknown extras key: {', '.join(sorted(unknown))}")
        for key in ("display_name", "provider", "class"):
            if key in values:
                _table_text(values[key], f"extras {model}.{key}")
        if "picker_after" in values and values["picker_after"] is not None:
            _model_id(values["picker_after"], f"extras {model}.picker_after")
        slots = values.get("slots", {})
        _need(
            isinstance(slots, dict) and all(isinstance(v, str) for v in slots.values()),
            f"extras {model}.slots must map a tier to a slot name",
        )
    return data["models"]


# --- decisions: names --------------------------------------------------------


@dataclass
class Change:
    record: dict
    new: str
    old: str | None  # None for an addition
    name: str
    old_name: str | None
    extras: dict
    sources: dict


def _derived_name(new: str, old: str, old_name: str | None) -> str | None:
    """The predecessor's name with its version changed, when only the version differs."""
    if not old_name or VERSION.sub("#", new) != VERSION.sub("#", old):
        return None
    was, now = VERSION.search(old), VERSION.search(new)
    if not was or not now:
        return None
    was, now = (m[0].replace("-", ".") for m in (was, now))
    name, count = re.subn(rf"(?<![\d.]){re.escape(was)}(?![\d]|\.\d)", now, old_name)
    return name if count == 1 else None


def _spellings(name: str) -> tuple[str, str, str]:
    """The display name, its hyphenated form and its short form."""
    return name, name.replace(" ", "-", 1), name.removeprefix("Claude ")


def _id_pattern(model: str) -> str:
    """The exact id, alone or as a picker name; never part of a longer name."""
    return (
        rf"(?<![A-Za-z0-9._-])(claude-gw-)?{re.escape(model)}"
        r"(?![A-Za-z0-9_-]|\.[A-Za-z0-9])"
    )


def _swap_names(text: str, change: Change) -> str:
    """Replace the predecessor's exact id and display name, with name boundaries."""
    if change.old is None:
        return text
    text = re.sub(_id_pattern(change.old), lambda m: (m[1] or "") + change.new, text)
    if not change.old_name:
        return text
    wanted = {}
    for was, now in zip(_spellings(change.old_name), _spellings(change.name)):
        wanted.setdefault(was, now)
    either = "|".join(map(re.escape, sorted(wanted, key=len, reverse=True)))
    # One pass, so a name just written is never rewritten.
    return re.sub(
        rf"(?<![A-Za-z0-9-])(?:{either})(?![A-Za-z0-9]|-[A-Z0-9]|\.\d)",
        lambda m: wanted[m[0]],
        text,
    )


# An addition takes these from extras; the value is the name used in the hold.
ADDITION_VALUES = {
    "display_name": "display_name",
    "provider": "provider",
    "class": "class",
    "picker_after": "picker_after",
    "slots": "slot",
}


def _changes(picker_text: str, group: list[dict], extras: dict) -> list[Change]:
    labels = json.loads(picker_text)["picker"]["display_overrides"]
    changes = []
    for record in group:
        new, old = record["upstream_id"], record["predecessor"]
        values, sources = extras.get(new, {}), {}
        old_name = labels.get(old) if old else None
        if old is None:
            for key, reason in ADDITION_VALUES.items():
                if key not in values:
                    raise Hold(f"missing_field:{reason}", new)
                sources[key] = "extras"
            for placement in record["placements"]:
                if placement["tier"] not in values["slots"]:
                    raise Hold("missing_field:slot", f"{new}: {placement['tier']}")
            name = values["display_name"]
        elif "display_name" in values:
            name, sources["display_name"] = values["display_name"], "extras"
        else:
            # On a rerun the predecessor's label is gone and the new one is there.
            name = (old_name and _derived_name(new, old, old_name)) or labels.get(new)
            sources["display_name"] = "derived"
            if not name:
                raise Hold("missing_field:display_name", new)
        changes.append(Change(record, new, old, name, old_name, values, sources))
    return changes


# --- decisions: editors ------------------------------------------------------
# Each takes one file's text and returns it changed, or unchanged when the
# target state is already there.


@dataclass
class Context:
    repo: Path
    changes: list[Change]
    date: str
    checklist: list[dict] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    compared: dict = field(default_factory=dict)
    # New ids the picker already listed before this run: no sign of an earlier write.
    listed: set = field(default_factory=set)
    review_tiers: dict | None = None  # set by the tier editor when it changes
    names_on_page: dict = field(default_factory=dict)  # new id: its page name
    page_names: dict = field(default_factory=dict)  # predecessor id: its page name

    def report(self, file, line, text, why, required=True):
        self.checklist.append(
            {
                "file": file,
                "line": line,
                "text": text,
                "why": why,
                "required": required,
            }
        )


def _json_text(data: object) -> str:
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def _window_of(change: Change):
    return change.record["evidence"]["context_window_tokens"]


def _need_1m(change: Change, context: Context) -> None:
    window = _window_of(change)
    if window == "n/a":
        note = f"{change.new}: the 1M context window is kept and unverified"
        if note not in context.notes:
            context.notes.append(note)
    elif window < models.ONE_MILLION:
        raise Hold("window_below_1m", f"{change.new} publishes {window}")


def _ref_text(repo: Path, ref: str, path: str) -> tuple[str, str]:
    """(commit, file text) of a local reference; nothing is fetched."""
    try:
        commit = _git(repo, "--verify", "-q", f"{ref}^{{commit}}")
        shown = subprocess.run(
            ["git", "-C", str(repo), "show", f"{commit}:{path}"],
            capture_output=True,
            text=True,
            check=True,
        )
    except (BadInput, subprocess.CalledProcessError) as error:
        raise Hold("version_reference_missing", f"local {ref}") from error
    return commit, shown.stdout


def _references(repo: Path) -> list[str]:
    """The remote release and development branches, as the roles file names them."""
    found = []
    for role in ("release", "development"):
        config = ["git", "config", "-f", str(repo / BRANCH_ROLES), "--get"]
        shown = subprocess.run(
            [*config, f"roles.{role}"], capture_output=True, text=True
        )
        name = shown.stdout.strip()
        if shown.returncode or not name:
            raise Hold("version_reference_missing", f"roles.{role} in {BRANCH_ROLES}")
        found.append(f"origin/{name}")
    return found


def _next_version(context: Context, current: str) -> str:
    found = [current]
    for ref in _references(context.repo):
        commit, text = _ref_text(context.repo, ref, PICKER)
        context.compared[ref] = commit
        found.append(json.loads(text)["version"])
    highest = max(found, key=models._version_key)
    dated = f"{context.date}.1"
    if models._version_key(dated) > models._version_key(highest):
        return dated
    stem, last = re.fullmatch(r"(.*?)(\d+)", highest).groups()
    return f"{stem}{int(last) + 1}"


def _picker_ids(picker: dict, profiles: dict) -> set:
    return {
        *(p["model"].removesuffix("[1m]") for p in profiles.values()),
        *picker["show"],
        *picker["one_million_context"],
        *picker["display_overrides"],
    }


def _is_applied(data: dict, change: Change) -> bool:
    """Whether an earlier run wrote this change: from the slots for an addition,
    since a model can be in the picker before it joins a tier."""
    if change.old:
        held = _picker_ids(data["picker"], data["profiles"])
        return change.old not in held and change.new in held
    states = set()
    for placement in change.record["placements"]:
        tier = data["tiers"].get(placement["tier"])
        if tier is None:
            raise Hold("slot_invalid", f"the launcher has no {placement['tier']}")
        length = len(tier.get("order_env", tier["models_env"]))
        if length not in (len(placement["before"]), len(placement["after"])):
            raise Hold("order_mismatch", f"{placement['tier']} has {length} slots")
        states.add(length == len(placement["after"]))
    if len(states) != 1:
        raise Hold("partial_state", f"{change.new}: some tiers have its slot")
    return states.pop()


def _add_slot(data: dict, name: str, index: int, slot: str) -> None:
    tier = data["tiers"][name]
    order = tier.get("order_env", tier["models_env"])
    match = models._SLOT.fullmatch(slot)
    if (
        not match
        or match[1] != name.removeprefix("tier")
        or slot in order
        or len(order) >= 10
    ):
        raise Hold("slot_invalid", f"{slot} for {name}")
    tier["order_env"] = [*order[:index], slot, *order[index:]]


def _replace_in_picker(data: dict, change: Change, context: Context) -> None:
    picker = data["picker"]
    for profile in data["profiles"].values():
        bare = profile["model"].removesuffix("[1m]")
        if bare == change.old:
            _need_1m(change, context)
            profile["model"] = change.new + profile["model"][len(bare) :]
            profile["label"] = _swap_names(profile.get("label", ""), change)
    if change.old in picker["one_million_context"]:
        _need_1m(change, context)
    # The successor appears once, in its predecessor's place.
    for key in ("show", "one_million_context"):
        if change.old in picker[key]:
            picker[key] = [
                change.new if m == change.old else m
                for m in picker[key]
                if m != change.new
            ]
    labels = picker["display_overrides"]
    if change.old in labels:
        picker["display_overrides"] = {
            (change.new if k == change.old else k): (
                change.name if k == change.old else v
            )
            for k, v in labels.items()
            if k != change.new
        }


def _add_to_picker(data: dict, change: Change, context: Context) -> None:
    picker = data["picker"]
    if change.new in picker["show"]:
        picker["show"].remove(change.new)
    after = change.extras["picker_after"]
    if after is not None and after not in picker["show"]:
        raise Hold("missing_field:picker_after", f"{after} is not listed")
    at = 0 if after is None else picker["show"].index(after) + 1
    picker["show"].insert(at, change.new)
    window = _window_of(change)
    if change.new in picker["one_million_context"]:
        _need_1m(change, context)
    elif window != "n/a" and window >= models.ONE_MILLION:
        picker["one_million_context"].append(change.new)
    picker["display_overrides"][change.new] = change.name


def _edit_picker(text: str, context: Context) -> str:
    data = json.loads(text)
    before = copy.deepcopy(data)
    known = _picker_ids(data["picker"], data["profiles"])
    states = [(change, _is_applied(data, change)) for change in context.changes]
    slots = []
    for change, applied in states:
        if not applied and change.new in known:
            context.listed.add(change.new)
        if change.old:
            if not applied:
                _replace_in_picker(data, change, context)
            continue
        for placement in change.record["placements"]:
            name, index = placement["tier"], placement["index"]
            slot = change.extras["slots"][name]
            if not applied:
                slots.append((index, name, slot))
                continue
            tier = data["tiers"][name]
            order = tier.get("order_env", tier["models_env"])
            if order[index] != slot or slot in tier["models_env"]:
                raise Hold("slot_invalid", f"{slot} is not {change.new}'s slot")
            if change.new not in data["picker"]["show"]:
                raise Hold("partial_state", f"{change.new} has a slot but no entry")
        if not applied:
            _add_to_picker(data, change, context)
    # By position, so two additions to one tier land where the decision says.
    for index, name, slot in sorted(slots):
        _add_slot(data, name, index, slot)
    if data == before:
        return text
    if any(applied for _, applied in states):
        raise Hold("partial_state", "part of this group is already in the picker")
    problem = models.validate(data)
    if problem:
        raise Hold("invalid_result", f"picker data: {problem}")
    data["version"] = _next_version(context, before["version"])
    return _json_text(data)


def _fallback_span(text: str) -> tuple[int, int]:
    start = text.find("\n_MINIMAL = {")
    end = text.find("\n}\n", start)
    if start < 0 or end < 0:
        raise Hold("format_drift", f"{READER}: no _MINIMAL block")
    return start, end


def _edit_fallback(text: str, context: Context) -> str:
    """Swap inside the built-in `_MINIMAL` data of models.py only."""
    start, end = _fallback_span(text)
    block = text[start:end]
    for change in context.changes:
        block = _swap_names(block, change)
    return text[:start] + block + text[end:]


def _edit_settings(text: str, context: Context) -> str:
    data = json.loads(text)
    before = copy.deepcopy(data)
    for change in context.changes:
        entries = data["modelSettings"]
        wanted = change.record["settings"]
        default = data["effortLevel"]
        if change.old is None:
            if change.new not in entries:
                if wanted["effort"] != default:
                    entries[change.new] = {"effortLevel": wanted["effort"]}
            elif entries[change.new].get("effortLevel") != wanted["effort"]:
                context.notes.append(
                    f"{change.new}: its existing effort entry is left as it is, "
                    f"not {wanted['effort']}"
                )
            continue
        held = entries.get(change.old, {}).get("effortLevel", default)
        if wanted["source"] == "inherit_predecessor" and wanted["effort"] != held:
            raise Hold("effort_conflict", f"{change.new}: {wanted['effort']} != {held}")
        if change.old in entries and change.new not in entries:
            rebuilt = {}
            for model, entry in entries.items():
                if model == change.old:
                    rebuilt[change.new] = dict(entry)
                rebuilt[model] = entry
            data["modelSettings"] = rebuilt
    return text if data == before else _json_text(data)


def _swap_all(text: str, changes: list[Change]) -> str:
    for change in changes:
        text = _swap_names(text, change)
    return text


def _swap_line(line: str, number: int, context: Context, file: str) -> str:
    """Swap the names of one line. A line with a date or issue number is history."""
    swapped = _swap_all(line, context.changes)
    if swapped == line or not HISTORY.search(line):
        return swapped
    context.report(file, number, line, "history line left as written", required=False)
    return line


def _swap_lines(text: str, context: Context, file: str) -> str:
    return "\n".join(
        _swap_line(line, number, context, file)
        for number, line in enumerate(text.split("\n"), 1)
    )


def _edit_name_page(file: str):
    return lambda text, context: _swap_lines(text, context, file)


def _edit_wonsol(text: str, context: Context) -> str:
    """Only the description names models."""
    lines = text.split("\n")
    for number, line in enumerate(lines):
        if line.lstrip().startswith('"description":'):
            lines[number] = _swap_line(line, number + 1, context, WONSOL)
    return "\n".join(lines)


def page_tier(page: str, tier: str) -> list[str]:
    """The model ids of one row of the tier page's section 1 table, in order."""
    label = f"| **Tier {tier.removeprefix('tier')}** |"
    rows = [line for line in page.split("\n") if line.startswith(label)]
    if len(rows) != 1:
        raise Hold("format_drift", f"{PAGE}: {len(rows)} rows for {tier}")
    return re.findall(r"\(`([^`]+)`", _cells(rows[0])[2])


def _placements(changes: list[Change]):
    for change in changes:
        for placement in change.record["placements"]:
            yield change, placement


def _tier_data(data: dict, context: Context) -> dict:
    """The review tier data as it must read after this group."""
    aliases = data["aliases"]
    placed = {p["tier"] for _, p in _placements(context.changes)}
    for _, placement in _placements(context.changes):
        tier = placement["tier"]
        if tier in aliases and aliases[tier]["models"] not in (
            placement["before"],
            placement["after"],
        ):
            raise Hold("order_mismatch", f"{REVIEW_TIERS}: {tier}")
    for change in context.changes:
        for tier in LAUNCHER_TIERS:
            listed = aliases.get(tier, {}).get("models", [])
            if change.old in listed and tier not in placed:
                raise Hold("predecessor_elsewhere", f"{change.old} is in {tier}")

    out = copy.deepcopy(data)
    swap = {c.old: c.new for c in context.changes if c.old}

    def swapped(listed: list) -> list:
        return [swap.get(model, model) for model in listed]

    for entry in out["aliases"].values():
        entry["models"] = swapped(entry["models"])
    for environment in out["environments"].values():
        if isinstance(environment["available"], list):
            environment["available"] = swapped(environment["available"])
        environment["stand_ins"] = {
            tier: swapped(listed) for tier, listed in environment["stand_ins"].items()
        }
        environment["launch"] = {
            swap.get(m, m): value for m, value in environment["launch"].items()
        }
    names, classes = out["names"], out["classes"]
    for change in context.changes:
        if change.old:
            if change.old in names:
                out["names"] = names = {
                    (change.new if m == change.old else m): (
                        change.name if m == change.old else value
                    )
                    for m, value in names.items()
                }
            if change.old in classes:
                out["classes"] = classes = {
                    (change.new if m == change.old else m): value
                    for m, value in classes.items()
                }
    # By position, so two additions to one tier land where the decision says.
    added = sorted(
        (
            (p["index"], p["tier"], c)
            for c, p in _placements(context.changes)
            if c.old is None
        ),
        key=lambda item: item[:2],
    )
    for index, tier, change in added:
        entry = out["aliases"].get(tier)
        if entry and change.new not in entry["models"]:
            entry["models"].insert(index, change.new)
            names[change.new] = change.name
            classes[change.new] = change.extras["class"]
    # Two placements of one tier must both describe the result.
    for _, placement in _placements(context.changes):
        entry = out["aliases"].get(placement["tier"])
        if entry and entry["models"] != placement["after"]:
            raise Hold(
                "format_drift",
                f"{placement['tier']} would read {entry['models']}, "
                f"not {placement['after']}",
            )
    return out


def _tier_text(text: str, data: dict, wanted: dict, context: Context) -> str:
    """The hand-laid file with only the changed spans rewritten."""
    lines = text.split("\n")
    for number, line in enumerate(lines):
        if not line.lstrip().startswith('"note":'):
            lines[number] = _swap_all(line, context.changes)
        elif _swap_all(line, context.changes) != line:
            context.report(
                REVIEW_TIERS,
                number + 1,
                line,
                "note text left as written",
                required=not HISTORY.search(line),
            )
    text = "\n".join(lines)
    additions = [c for c in context.changes if c.old is None]
    for tier, entry in wanted["aliases"].items():
        if any(c.new in entry["models"] for c in additions):
            text, count = re.subn(
                rf'("{tier}": \{{"alias": "[^"]*", "models": )\[[^\]]*\]',
                lambda m: m[1] + json.dumps(entry["models"], ensure_ascii=False),
                text,
            )
            if count != 1:
                raise Hold("format_drift", f"{REVIEW_TIERS}: {tier} list not found")
    for key in ("names", "classes"):
        added = [
            (c.new, wanted[key][c.new])
            for c in additions
            if c.new in wanted[key] and c.new not in data[key]
        ]
        if not added:
            continue
        start = text.find(f'\n  "{key}": {{')
        end = text.find("\n  }", start + 1)
        if start < 0 or end < 0:
            raise Hold("format_drift", f"{REVIEW_TIERS}: no `{key}` block")
        pairs = "".join(
            f", {json.dumps(m, ensure_ascii=False)}: "
            f"{json.dumps(v, ensure_ascii=False)}"
            for m, v in added
        )
        text = text[:end] + pairs + text[end:]
    return text


def _panel_module(repo: Path):
    spec = importlib.util.spec_from_file_location("updater_panel", repo / PANEL_CODE)
    module = importlib.util.module_from_spec(spec)
    keep, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:  # nothing is written into the checkout just by reading it
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = keep
    return module


def _line_of(text: str, needle: str) -> tuple[int | None, str]:
    for number, line in enumerate(text.split("\n")):
        if needle in line:
            return number + 1, line
    return None, needle


def _edit_review_tiers(text: str, context: Context) -> str:
    data = json.loads(text)
    wanted = _tier_data(data, context)
    if wanted == data:
        return text
    # From the file on disk, so two groups in one run raise it once.
    released = json.loads(_read(context.repo, REVIEW_TIERS))["version"]
    major, minor, _ = released.split(".")
    wanted["version"] = f"{major}.{int(minor) + 1}.0"
    new = _tier_text(text, data, wanted, context).replace(
        f'"version": "{data["version"]}"', f'"version": "{wanted["version"]}"', 1
    )
    if json.loads(new) != wanted:
        raise Hold("format_drift", f"{REVIEW_TIERS}: the edited file reads differently")
    problems = _panel_module(context.repo).validate_tiers(wanted)
    if problems:
        raise Hold("invalid_result", f"review tiers: {problems[0]}")
    context.review_tiers = wanted
    # Files a person must follow the new tier data in.
    for file, needle in (
        (HANDOFF_ROLES, '"tiers_version"'),
        (HANDOFF_TEST, f'== "{released}"'),
    ):
        line, shown = _line_of(_read(context.repo, file), needle)
        context.report(
            file, line, shown, f"set the tier file version {wanted['version']}"
        )
        context.checklist[-1]["closes_on"] = wanted["version"]
    if any(
        c.old is None and p["tier"] in HANDOFF_TIERS
        for c, p in _placements(context.changes)
    ):
        for file, needle in (
            (HANDOFF_TEST, 'MODEL_SETS["eval_universe"]["size"]'),
            (HANDOFF_CODE, '"size": 10'),
        ):
            line, shown = _line_of(_read(context.repo, file), needle)
            context.report(file, line, shown, "one more distinct model in Tiers 2-4")
    return new


# --- seat files and Decide panels --------------------------------------------


def _decide_rules(repo: Path) -> tuple:
    """(DIRECT_SEATS, CONFIG_PANEL, seat_agent) as the checkout's code has them,
    read from the source so no import of that package is needed."""
    tree = ast.parse(_read(repo, DECIDE_CODE))
    values, kept = {}, []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == "seat_agent":
            kept.append(node)
        elif isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            if node.targets[0].id in ("DIRECT_SEATS", "CONFIG_PANEL"):
                values[node.targets[0].id] = ast.literal_eval(node.value)
    if len(values) != 2 or len(kept) != 1:
        raise Hold("format_drift", f"{DECIDE_CODE}: seat rules not found")
    scope: dict = {"re": re}
    exec(compile(ast.Module(kept, []), DECIDE_CODE, "exec"), scope)
    return values["DIRECT_SEATS"], values["CONFIG_PANEL"], scope["seat_agent"]


def _check_seats(context: Context) -> None:
    """A seat the code calls by name cannot be renamed from here."""
    direct, _, seat_agent = _decide_rules(context.repo)
    held = [
        c.old for c in context.changes if c.old and seat_agent(c.old) in direct.values()
    ]
    if held:
        raise Hold("seat_hardcoded", f"{', '.join(held)} is named in {DECIDE_CODE}")


def _seat_text(text: str, change: Change, slug: str) -> str:
    front, mark, body = text.partition("\n---\n")
    lines = front.split("\n")
    for number, line in enumerate(lines):
        if line.startswith("name:"):
            lines[number] = f"name: {slug}"
        elif line.startswith("description:"):
            lines[number] = _swap_names(line, change)
        elif line.startswith("model:") and "claude-gw-tier" not in line:
            # A Claude seat keeps its tier id; a gateway seat names its model.
            lines[number] = f"model: {models.gateway_alias(change.new)}"
    return "\n".join(lines) + mark + body


def _seat_edits(context: Context, files: dict) -> tuple[dict, list[str]]:
    """(seat files to write or delete, seats an earlier run already renamed)."""
    _, _, seat_agent = _decide_rules(context.repo)
    drafted, done = {}, []
    for change in context.changes:
        if change.old is None:
            continue
        old = f"{AGENTS}/{seat_agent(change.old)}.md"
        new = f"{AGENTS}/{seat_agent(change.new)}.md"
        there = (
            files[old] is not None if old in files else (context.repo / old).exists()
        )
        renamed = new in files or (context.repo / new).exists()
        if not there:
            if renamed:
                done.append(new)
            continue
        if renamed:
            raise Hold("partial_state", f"both {old} and {new} exist")
        if (context.repo / old).is_symlink():
            raise BadInput(f"{old} is a symlink")
        text = files.get(old) or _read(context.repo, old)
        drafted[old] = None
        drafted[new] = _seat_text(text, change, seat_agent(change.new))
    return drafted, done


def _edit_seat_page(text: str, context: Context) -> str:
    _, _, seat_agent = _decide_rules(context.repo)
    for change in context.changes:
        if change.old:
            text = re.sub(
                rf"{re.escape(seat_agent(change.old))}(?![a-z0-9-])",
                lambda _, new=seat_agent(change.new): new,
                text,
            )
    return text


def _check_panels(context: Context, before: dict) -> None:
    """An addition must not change which models any Decide panel resolves to."""
    if all(change.old for change in context.changes) or not context.review_tiers:
        return
    _, panels, _ = _decide_rules(context.repo)
    module = _panel_module(context.repo)
    swap = {c.old: c.new for c in context.changes if c.old}
    moved = []
    for name in panels.values():
        panel = json.loads(_read(context.repo, f"{DECIDE_PANELS}/{name}.json"))
        for run_id, (hard, strict) in itertools.product(RUN_IDS, RUN_FLAGS):
            seats = []
            for tiers in (before, context.review_tiers):
                classes = tiers.get("classes", {})
                excluded = [m for m, c in classes.items() if c in hard]
                try:
                    out = module.resolve(
                        panel,
                        tiers,
                        "gateway",
                        run_id,
                        "first",
                        hard_exclude=excluded,
                        strict_distinct=strict,
                    )
                except (
                    ValueError,
                    RuntimeError,
                    KeyError,
                    module.NoModelAvailable,
                ) as error:
                    seats.append(type(error).__name__)
                    continue
                seats.append([r["model"] for r in out["reviewers"]])
            was, now = seats
            if isinstance(was, list):
                was = [swap.get(model, model) for model in was]
            if was != now:
                moved.append(name)
                break
    if moved:
        raise Hold("panel_moved", ", ".join(moved))


def regenerate(repo: Path) -> None:
    """Rebuild the generated panel records from the checkout's own code and data."""
    env = {
        **os.environ,
        "PYTHONPATH": str(repo / "src"),
        "PYTHONDONTWRITEBYTECODE": "1",
        "SUPERCLAUDE_REVIEW_TIERS": str(repo / REVIEW_TIERS),
    }
    env.pop("SUPERCLAUDE_REVIEW_PANEL", None)

    def python(*args: str) -> str:
        done = subprocess.run(
            [sys.executable, *args], cwd=repo, env=env, capture_output=True, text=True
        )
        if done.returncode:
            tail = "\n".join((done.stdout + done.stderr).splitlines()[-15:])
            raise BadInput(f"regeneration failed: {' '.join(args)}\n{tail}")
        return done.stdout.strip()

    used = python("-c", "import superclaude; print(superclaude.__file__)")
    if not Path(used).resolve().is_relative_to((repo / "src").resolve()):
        raise BadInput(f"regeneration would use {used}, not the checkout's package")
    for script in WRITERS:
        python(script, "--write")


def _check_handoff(context: Context) -> None:
    """A listed model needs a route proof for its successor: a person's work."""
    listed = json.loads(_read(context.repo, HANDOFF_ROLES))["models"]
    held = [c.old for c in context.changes if c.old in listed]
    if held:
        raise Hold("handoff_listed", f"{', '.join(held)} in {HANDOFF_ROLES}")


def _report_other_panels(context: Context) -> None:
    for path in sorted((context.repo / DATA).glob("review-panel.*.json")):
        name = f"{DATA}/{path.name}"
        if name == WONSOL:
            continue
        for number, line in enumerate(_read(context.repo, name).split("\n")):
            if line.lstrip().startswith('"description":'):
                if _swap_all(line, context.changes) != line:
                    context.report(
                        name,
                        number + 1,
                        line,
                        "another panel's description: left as written",
                        required=False,
                    )


# --- the tier page -----------------------------------------------------------

SCORE_KEYS = (
    (re.compile(r"Intelligence.*"), "intelligence_index"),
    (re.compile(r"HLE.*"), "hle_diamond"),
    (re.compile(r"Terminal.* 4\.0 %"), "terminal_bench_4_0"),
)


_INTELLIGENCE = r"Intelligence \(v[0-9.]+\)"
BOARD_COLUMNS = (
    "Model",
    "Provider",
    "Status",
    _INTELLIGENCE,
    "HLE-Diamond %",
    r"Terminal-Bench 4\.0 %",
    "Input",
    "Cached input",
    "Output",
    r"AA \$/task",
    "Gateway",
)
PROVIDER_COLUMNS = (
    "Model",
    "Status",
    _INTELLIGENCE,
    "HLE-Diamond %",
    r"Terminal 4\.0 %",
    "Input",
    "Cached",
    "Output",
    r"AA \$/task",
)
TIER_COLUMNS = (
    "Tier",
    "Role",
    r"Models in failover order \(gateway id\)",
    _INTELLIGENCE,
    "Price range",
    "Tier window",
    "ccsession profile",
)


@dataclass
class Table:
    header: int  # line number of the header row
    columns: list[str]
    rows: list[int]  # line numbers of the body rows

    def cell(self, lines: list[str], row: int, column: str) -> str:
        return _cells(lines[row])[self.columns.index(column)]

    def edition(self) -> str:
        found = EDITION.search(self.columns[self._score_column()])
        if not found:
            raise Hold("format_drift", f"{PAGE}: no edition in the score header")
        return found[0]

    def _score_column(self) -> int:
        for number, column in enumerate(self.columns):
            if column.startswith("Intelligence"):
                return number
        raise Hold("format_drift", f"{PAGE}: no Intelligence column")


def _one(lines: list[str], test, what: str) -> int:
    found = [n for n, line in enumerate(lines) if test(line)]
    if len(found) != 1:
        raise Hold("format_drift", f"{PAGE}: {what} found {len(found)} times")
    return found[0]


def _table(lines: list[str], start: int, end: int, first: str, what: str) -> Table:
    """The one table between two lines whose header starts with `first`."""
    header = start + _one(
        lines[start:end], lambda line: line.startswith(first), f"{what} header"
    )
    rows = []
    for number in range(header + 2, len(lines)):
        if not lines[number].startswith("|"):
            break
        rows.append(number)
    columns = _cells(lines[header])
    if any(len(_cells(lines[row])) != len(columns) for row in rows):
        raise Hold("format_drift", f"{PAGE}: {what} has a ragged row")
    return Table(header, columns, rows)


def _expect(table: Table, wanted: tuple, what: str) -> Table:
    if len(table.columns) != len(wanted) or not all(
        re.fullmatch(pattern, column) for pattern, column in zip(wanted, table.columns)
    ):
        raise Hold("format_drift", f"{PAGE}: {what} columns are {table.columns}")
    return table


def _tier_table(lines: list[str]) -> Table:
    start = _one(lines, lambda x: x.startswith("## 1."), "section 1")
    end = _one(lines, lambda x: x.startswith("## 2."), "section 2")
    table = _table(lines, start, end, "| Tier | Role |", "section 1")
    return _expect(table, TIER_COLUMNS, "section 1")


def _scoreboard(lines: list[str]) -> Table:
    start = _one(lines, lambda x: x.startswith("### 2a."), "heading 2a")
    end = _one(lines, lambda x: x.startswith("### 2b."), "heading 2b")
    table = _table(lines, start, end, "| Model | Provider | Status |", "table 2a")
    return _expect(table, BOARD_COLUMNS, "table 2a")


def _provider_table(lines: list[str], provider: str) -> Table | None:
    """The section 3 table under the heading naming `provider`, if there is one."""
    start = _one(lines, lambda x: x.startswith("## 3."), "section 3")
    end = _one(lines, lambda x: x.startswith("## 4."), "section 4")
    headings = [
        n for n in range(start, end) if re.fullmatch(r"\*\*[^*]+\*\*", lines[n])
    ]
    named = [
        position
        for position, number in enumerate(headings)
        if provider in [name.strip() for name in lines[number].strip("*").split(",")]
    ]
    if not named:
        return None
    if len(named) > 1:
        raise Hold("format_drift", f"{PAGE}: {provider} has {len(named)} headings")
    at = named[0]
    stop = headings[at + 1] if at + 1 < len(headings) else end
    first = "| Model | Status | Intelligence ("
    what = f"{provider} table"
    table = _table(lines, headings[at], stop, first, what)
    return _expect(table, PROVIDER_COLUMNS, what)


def _plain_name(cell: str) -> str:
    """A Model cell without its footnote mark and effort or date label."""
    return re.sub(r"\s*\([^()]*\)$", "", FOOTNOTE.sub("", cell).strip())


def _named_rows(lines, table: Table, name: str) -> list[int]:
    # A scored row may leave a first release unnumbered ("Muse Wonder" for 1.0).
    for shown in (name, name.removesuffix(" 1.0")):
        wanted = {spelling.lower() for spelling in _spellings(shown)[:2]}
        found = [
            row
            for row in table.rows
            if _plain_name(table.cell(lines, row, "Model")).lower() in wanted
        ]
        if found:
            break
    return found


def _row_editions(lines, table: Table, row: int) -> set[str]:
    found = set()
    for column in table.columns:
        if any(pattern.fullmatch(column) for pattern, _ in SCORE_KEYS):
            mark = EDITION.search(table.cell(lines, row, column))
            found.add(mark[0] if mark else table.edition())
    return found


def _check_edition(lines, context: Context) -> None:
    table = _scoreboard(lines)
    for change in context.changes:
        evidence = change.record["evidence"]
        edition = evidence["edition"]
        if change.old and evidence["predecessor_edition"] != edition:
            raise Hold("edition_changed", f"{change.old} was read on another edition")
        stale = [
            _plain_name(table.cell(lines, row, "Model"))
            for row in table.rows
            if "Removed" not in table.cell(lines, row, "Status")
            and _row_editions(lines, table, row) != {edition}
        ]
        if stale:
            raise Hold("edition_changed", f"refresh to {edition}: {', '.join(stale)}")


def _entries(cell: str) -> list[str]:
    """The `Name (`id`...)` entries of a Models cell, split outside parentheses."""
    parts, depth, last = [], 0, 0
    for at, char in enumerate(cell):
        depth += (char == "(") - (char == ")")
        if char == "," and depth == 0:
            parts.append(cell[last:at])
            last = at + 1
    return [part.strip() for part in [*parts, cell[last:]] if part.strip()]


def _set_cell(lines: list[str], row: int, index: int, value: str) -> None:
    parts = lines[row].split("|")
    parts[index + 1] = f" {value} "
    lines[row] = "|".join(parts)


def _edit_tier_row(lines, change: Change, placement: dict, context: Context) -> str:
    """Put the new name in one section 1 row. Returns its page name."""
    tier = placement["tier"]
    row = _one(
        lines,
        lambda x: x.startswith(f"| **Tier {tier.removeprefix('tier')}** |"),
        f"the {tier} row",
    )
    entries = _entries(_cells(lines[row])[2])
    ids = [re.search(r"\(`([^`]+)`", entry)[1] for entry in entries]
    if change.new in ids:
        return entries[ids.index(change.new)].split(" (")[0]
    if change.old:
        at = ids.index(change.old)
        entry = entries[at]
        was = entry.split(" (")[0]
        name = _swap_names(was, change)
        if name == was:
            name = change.name
        if {n.lower() for n in _spellings(name)} & {n.lower() for n in _spellings(was)}:
            raise Hold("missing_field:display_name", f"{change.new} needs a new name")
        dropped = re.sub(r"^.*?`[^`]+`", "", entry).rstrip(")").lstrip(", ")
        if dropped:
            context.report(
                PAGE,
                row + 1,
                dropped,
                f"the replacement drops this text about {change.old} from the {tier} cell",
                required=False,
            )
        entries[at] = f"{name} (`{change.new}`)"
    else:
        name = change.name
        entries.insert(placement["index"], f"{name} (`{change.new}`)")
    _set_cell(lines, row, 2, ", ".join(entries))
    return name


def _money(value) -> str:
    if value == "n/a":
        return "n/a"
    number = Decimal(value)
    return f"${number:.2f}" if number.as_tuple().exponent >= -2 else f"${number}"


def _values(change: Change, table: Table) -> dict:
    """Score and price cells of the new model, keyed by column."""
    evidence = change.record["evidence"]
    edition = evidence["edition"]
    cells = {}
    for column in table.columns:
        for pattern, key in SCORE_KEYS:
            if pattern.fullmatch(column):
                value = str(evidence["scores"].get(key, "n/a"))
                if edition != table.edition():
                    value = f"{value} ({edition})"
                cells[column] = value
        price = PRICE_COLUMNS.get(column)
        if price:
            cells[column] = _money(evidence["price_per_million"].get(price, "n/a"))
    return cells


def _insert_at(lines, table: Table, change: Change, before_row: int | None) -> int:
    """Where a new row goes: by score, or above the predecessor when it has none."""
    score = change.record["evidence"]["scores"].get("intelligence_index", "n/a")
    if score == "n/a" and before_row is not None:
        return before_row
    column = table.columns[table._score_column()]
    for row in table.rows:
        shown = table.cell(lines, row, column).split(" (")[0]
        removed = "Removed" in table.cell(lines, row, "Status")
        if score != "n/a" and not removed and shown != "n/a":
            if Decimal(shown) < Decimal(score):
                return row
    return table.rows[-1] + 1


def _edit_model_table(lines, find, change: Change, name: str, context: Context):
    """One scored table: the new model's row, and the predecessor's status."""
    table = find(lines)
    status = (
        "**Tier "
        + ", ".join(p["tier"].removeprefix("tier") for p in change.record["placements"])
        + "**"
    )
    evidence = change.record["evidence"]
    old_row = None
    if change.old:
        old_name = context.page_names[change.old]
        found = _named_rows(lines, table, old_name)
        if not found:
            raise Hold("format_drift", f"{PAGE}: no row for {old_name}")
        old_row = found[0]
        if "Removed" not in table.cell(lines, old_row, "Status"):
            _set_cell(
                lines,
                old_row,
                table.columns.index("Status"),
                f"Removed {context.date} (replaced by {name})",
            )
    existing = _named_rows(lines, table, name)
    if old_row in existing:
        raise Hold("missing_field:display_name", f"{name} is the predecessor's row")
    if len(existing) > 1:
        raise Hold("duplicate_row", f"{PAGE}: {name} has {len(existing)} rows")
    values = _values(change, table)
    label = f"[{re.sub(r'[^a-z0-9]', '', change.new.lower())}]"
    effort = str(evidence["effort"]).title()
    values["Model"] = f"{name} ({effort}) {label}"
    values["Status"] = status
    values["Gateway"] = "yes"
    if existing:
        # Nothing of the old row is kept as a number: unknown cells become n/a.
        row = existing[0]
        for index, column in enumerate(table.columns):
            if column != "Provider":
                _set_cell(lines, row, index, values.get(column, "n/a"))
        return
    if "Provider" in table.columns:
        values["Provider"] = (
            table.cell(lines, old_row, "Provider")
            if change.old
            else change.extras["provider"]
        )
    cells = [values.get(column, "n/a") for column in table.columns]
    at = _insert_at(lines, table, change, old_row)
    lines.insert(at, "| " + " | ".join(cells) + " |")


def _add_history(lines, change: Change, name: str, context: Context) -> None:
    start = _one(lines, lambda x: x.startswith("## 4."), "section 4")
    end = _one(lines, lambda x: x.startswith("## 5."), "section 5")
    table = _table(lines, start, end, "| Model | Decision | Why |", "section 4")
    old_name = context.page_names[change.old]
    first = f"| {old_name} (`{change.old}`) | Removed from package "
    if any(lines[row].startswith(first) for row in table.rows):
        return
    evidence = change.record["evidence"]
    was, now = (
        " / ".join(_money(evidence[key].get(k, "n/a")) for k in PRICE_KEYS)
        for key in ("predecessor_price_per_million", "price_per_million")
    )
    why = (
        f"Replaced by `{change.new}` ({name}) by an approved model decision on "
        f"{evidence['edition']} numbers. Price per million (input / cached / "
        f"output): {was} before, {now} now. Old measurements stay historical."
    )
    removed = [r for r in table.rows if "Removed from package" in lines[r]]
    at = (removed or table.rows)[-1] + 1
    lines.insert(at, f"{first}{context.date} | {why} |")


def _add_footnote(lines, change: Change, name: str) -> None:
    label = f"- **[{re.sub(r'[^a-z0-9]', '', change.new.lower())}]**"
    if any(line.startswith(label) for line in lines):
        return
    marks = [n for n, line in enumerate(lines) if line.startswith("- **[")]
    if not marks:
        raise Hold("format_drift", f"{PAGE}: no footnotes")
    at = marks[-1] + 1
    while at < len(lines) and lines[at].startswith("  "):
        at += 1
    evidence, seen = change.record["evidence"], change.record["availability"]
    window = evidence["context_window_tokens"]
    extra = evidence["scores"].get("terminal_bench_4_1", "n/a")
    text = [
        f"{label} {name} (`{change.new}`). Source: {evidence['source']}, read "
        f"{evidence['read']}, effort {evidence['effort']}, index "
        f"{evidence['edition']}.",
        f"  Context window: {window if window == 'n/a' else f'{window:,}'} tokens. "
        f"Terminal-Bench 4.1: {extra} (not put in the 4.0 column).",
        f"  Requested `{seen['requested_id']}`, served `{seen['served_id']}`, "
        f"{seen['at']}.",
    ]
    if evidence["price_increase"]:
        text.append(f"  The price is higher than that of {change.old}.")
    lines[at:at] = text


def _edit_page(text: str, context: Context) -> str:
    lines = text.split("\n")
    # Format drift is found before anything is edited.
    tiers, board = _tier_table(lines), _scoreboard(lines)
    for _, placement in _placements(context.changes):
        tier = placement["tier"]
        row = _one(
            lines,
            lambda x: x.startswith(f"| **Tier {tier.removeprefix('tier')}** |"),
            f"the {tier} row",
        )
        shown = tiers.cell(lines, row, "Tier window")
        if shown != f"{placement['tier_window'] // 1000}K":
            note = (
                f"{tier}: the decision's tier window is {placement['tier_window']}, "
                f"the page says {shown}"
            )
            if note not in context.notes:
                context.notes.append(note)
    # Checked against the unedited rows: one group edits a tier more than once.
    for _, placement in _placements(context.changes):
        ids = page_tier(text, placement["tier"])
        if ids not in (placement["before"], placement["after"]):
            raise Hold("order_mismatch", f"{PAGE}: {placement['tier']} lists {ids}")
    # Replacements first, then additions by position.
    ordered = sorted(
        _placements(context.changes),
        key=lambda item: (item[0].old is None, item[1]["index"]),
    )
    for change, placement in ordered:
        name = _edit_tier_row(lines, change, placement, context)
        context.names_on_page[change.new] = name
    done = (
        all(
            _named_rows(lines, board, context.names_on_page[c.new])
            for c in context.changes
        )
        and "\n".join(lines) == text
    )
    if done:
        return text
    _check_edition(lines, context)
    for change in context.changes:
        if change.old:
            context.page_names[change.old] = _old_page_name(text, change)
    for change in context.changes:
        name = context.names_on_page[change.new]
        _edit_model_table(lines, _scoreboard, change, name, context)
        board = _scoreboard(lines)
        provider = board.cell(lines, _named_rows(lines, board, name)[0], "Provider")
        if _provider_table(lines, provider):
            _edit_model_table(
                lines,
                lambda x, who=provider: _provider_table(x, who),
                change,
                name,
                context,
            )
        else:
            context.report(
                PAGE, None, provider, f"add a section 3 table for {provider}"
            )
            context.checklist[-1]["closes_on"] = f"**{provider}**"
        if change.old:
            _add_history(lines, change, name, context)
        _add_footnote(lines, change, name)
    edited = "\n".join(lines)
    for _, placement in _placements(context.changes):
        tier = placement["tier"]
        if page_tier(edited, tier) != placement["after"]:
            raise Hold(
                "format_drift",
                f"{PAGE}: {tier} would read {page_tier(edited, tier)}, "
                f"not {placement['after']}",
            )
    return edited


def _old_page_name(text: str, change: Change) -> str:
    """The predecessor's name as the unedited page writes it in section 1."""
    for placement in change.record["placements"]:
        label = f"| **Tier {placement['tier'].removeprefix('tier')}** |"
        for line in text.split("\n"):
            if line.startswith(label):
                for entry in _entries(_cells(line)[2]):
                    if f"(`{change.old}`" in entry:
                        return entry.split(" (")[0]
    raise Hold("format_drift", f"{PAGE}: {change.old} is not in its tier row")


# (file, editor): the only files `write` accepts, besides a predecessor's seat
# file. A new place that names models is one new row.
TARGETS = (
    (PICKER, _edit_picker),
    (PAGE, _edit_page),
    (READER, _edit_fallback),
    (SETTINGS, _edit_settings),
    (REVIEW_TIERS, _edit_review_tiers),
    (WONSOL, _edit_wonsol),
    *((name, _edit_name_page(name)) for name in NAME_PAGES),
    *((name, _edit_seat_page) for name in SEAT_PAGES),
)
TARGET_PATHS = tuple(name for name, _ in TARGETS)


# --- decisions: plan and result ----------------------------------------------


@dataclass
class Plan:
    files: dict[str, str | None] = field(default_factory=dict)  # None: delete
    records: list[dict] = field(default_factory=list)
    checklist: list[dict] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    coder: list[dict] = field(default_factory=list)
    compared: dict = field(default_factory=dict)
    changes: list = field(default_factory=list)  # applied and already applied
    proposed: list = field(default_factory=list)  # one diff per held group
    before: dict = field(default_factory=dict)  # each text before the run
    wrote: dict = field(default_factory=dict)  # each write known to have happened


def _groups(records: list[dict]) -> list[list[dict]]:
    """Actionable records joined by their `group` lists, in input order."""
    actionable = [r for r in records if r["action"] in ("add", "replace")]
    groups: list[tuple[set[str], list[dict]]] = []
    for record in actionable:
        ids, members = set(record["group"]), [record]
        for other in [g for g in groups if g[0] & ids]:
            ids |= other[0]
            members = other[1] + members
            groups.remove(other)
        groups.append((ids, members))
    return [members for _, members in groups]


def _record_result(record: dict, status: str, reason: str | None, detail: str = ""):
    return {
        "candidate_id": record["candidate_id"],
        "action": record["action"],
        "predecessor": record["predecessor"],
        "status": status,
        "reason": reason,
        "detail": detail,
        "evidence": record["evidence"],
    }


def _read(repo: Path, name: str) -> str:
    try:
        return (repo / name).read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise BadInput(f"cannot read {name}: {error}") from error


def _dirty(repo: Path, names: list[str]) -> list[str]:
    shown = subprocess.run(
        ["git", "-C", str(repo), "status", "--porcelain", "--", *names],
        capture_output=True,
        text=True,
        check=True,
    )
    return [line[3:] for line in shown.stdout.splitlines()]


def _check_sources(repo: Path, context: Context, files: dict) -> None:
    """The tier page and the review data list the same members of each placed tier."""
    page = files[PAGE] if PAGE in files else _read(repo, PAGE)
    text = files[REVIEW_TIERS] if REVIEW_TIERS in files else _read(repo, REVIEW_TIERS)
    aliases = json.loads(text)["aliases"]
    for _, placement in _placements(context.changes):
        tier = placement["tier"]
        if tier in aliases and set(page_tier(page, tier)) != set(
            aliases[tier]["models"]
        ):
            raise Hold("sources_disagree", tier)


def _plan_group(
    repo: Path, group: list[dict], extras: dict, date: str, files: dict
) -> tuple[dict, Context]:
    """(the files this group changes, what it reports). `files` holds the text
    earlier groups planned. Writes nothing."""
    for record in group:
        if not _available(record):
            raise Hold("availability", f"{record['upstream_id']} was not verified")
    _check_placements(group)
    picker = files[PICKER] if PICKER in files else _read(repo, PICKER)
    context = Context(repo, _changes(picker, group, extras), date)
    drafted, done, held = {}, [], None
    for name, editor in TARGETS:
        text = files[name] if name in files else _read(repo, name)
        try:
            new = editor(text, context)
        except Hold as hold:
            held = held or hold
            continue
        if new != text:
            drafted[name] = new
            continue
        searched = text[slice(*_fallback_span(text))] if name == READER else text
        if any(
            re.search(_id_pattern(c.new), searched)
            for c in context.changes
            if c.new not in context.listed
        ):
            done.append(name)
    try:
        seats, renamed = _seat_edits(context, files)
        drafted.update(seats)
        done += renamed
        # A half-written tree also trips the later checks, so it is named first.
        if drafted and done:
            raise Hold(
                "partial_state",
                f"already changed: {', '.join(done)}; not yet: {', '.join(drafted)}",
            )
        dirty = _dirty(repo, list(drafted)) if drafted else []
        if dirty:
            raise Hold("dirty_target", ", ".join(dirty))
        if held:
            raise held
        if drafted:
            _check_sources(repo, context, files)
            _check_seats(context)
            _check_handoff(context)
            _check_panels(
                context,
                json.loads(
                    files[REVIEW_TIERS]
                    if REVIEW_TIERS in files
                    else _read(repo, REVIEW_TIERS)
                ),
            )
    except Hold as hold:
        hold.drafted = drafted
        raise
    if drafted:
        _report_other_panels(context)
    return drafted, context


def plan(repo: Path, records: list[dict], extras: dict, date: str) -> Plan:
    """What to write and what is held. Writes nothing."""
    planned = Plan()
    for record in records:
        if record["action"] not in ("add", "replace"):
            planned.records.append(
                _record_result(record, "passed_through", record["reason"])
            )
    for group in _groups(records):
        try:
            drafted, context = _plan_group(repo, group, extras, date, planned.files)
        except Hold as hold:
            planned.records += [
                _record_result(r, "held", hold.reason, hold.detail) for r in group
            ]
            # Against the text it was planned on, so no later change is undone.
            planned.proposed.append(_diff_text(repo, planned.files, hold.drafted))
            continue
        planned.files.update(drafted)
        planned.changes += context.changes
        planned.checklist += [
            item for item in context.checklist if item not in planned.checklist
        ]
        planned.notes += context.notes
        planned.compared.update(context.compared)
        status = "applied" if drafted else "already_applied"
        for change in context.changes:
            entry = _record_result(change.record, status, None)
            entry["sources"] = change.sources
            entry["files"] = sorted(drafted)
            planned.records.append(entry)
    return planned


def _sha(text: str | None) -> str | None:
    if text is None:
        return None
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _text_of(path: Path) -> str | None:
    """A file's text, or None when there is none to read."""
    try:
        return path.read_bytes().decode("utf-8")
    except (FileNotFoundError, IsADirectoryError, UnicodeDecodeError):
        return None


def _replace(path: Path, text: str) -> None:
    """Write `text` so a reader sees the old file or the new one, never a part."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    try:
        mode = path.stat().st_mode if path.exists() else 0o644
        with os.fdopen(handle, "wb") as stream:
            stream.write(text.encode("utf-8"))
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temporary, mode & 0o777)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def write(repo: Path, planned: Plan) -> list[Path]:
    """Replace each planned file atomically. Only listed files can be written."""
    for name in planned.files:
        seat = re.fullmatch(rf"{AGENTS}/decide-seat-[a-z0-9-]+\.md", name)
        if name not in TARGET_PATHS and not seat:
            raise BadInput(f"refusing to write a file that is not a target: {name}")
    written = []
    for name, text in planned.files.items():
        path = repo / name
        if _text_of(path) != planned.before.get(name):
            raise BadInput(f"{name} changed while the tool was running")
        if text is None:
            path.unlink(missing_ok=True)
        else:
            _replace(path, text)
        planned.wrote[name] = text
        written.append(path)
    return written


def _restore(repo: Path, before: dict, wrote: dict) -> list[str]:
    """Undo this run's writes; a file changed since it was written is left alone
    and returned."""
    left = []
    for name, new in wrote.items():
        path = repo / name
        current, old = _text_of(path), before.get(name)
        if current == old:
            continue
        if current != new:
            left.append(name)
            continue
        try:
            if old is None:
                path.unlink(missing_ok=True)
            else:
                _replace(path, old)
        except OSError:
            left.append(name)
    return left


# --- tests -------------------------------------------------------------------

FIXED_TESTS = (
    "tests/unit/test_update_models.py",
    "tests/unit/test_ccsession_tag.py",
    "tests/unit/test_ccsession_tiers.py",
    "tests/review",
    "tests/agents",
    "tests/skills/test_release_testing_coverage.py",
    "tests/cli/reflect/test_panel_slots.py",
)


def test_commands(repo: Path, extra: list[str]) -> list[list[str]]:
    """One pytest command per fixed path, then one per named test file, also when
    a fixed folder holds it: only a row of its own shows what that file did."""
    names = [name for name in FIXED_TESTS if (repo / name).exists()]
    for name in extra:
        if name not in names and (repo / name).exists():
            names.append(name)
    base = [sys.executable, "-m", "pytest", "-q", "-rs", "--color=no"]
    base += ["-p", "no:cacheprovider"]
    return [[*base, name] for name in names]


# A test file may drive this updater for real. The variable names the test files
# that outer runs are already executing, so no nested run starts one again.
RUNNING_ENV = "SUPERCLAUDE_MODEL_UPDATE_RUNNING"
DEFERRED = "not started here: an outer run is already running this file"
NO_PASS = "exited 0 without one passed case"
SKIPPED = "skipped cases were not checked"
NOT_ALL_RUN = "not every case ran to a result"
MISSING = "the named file is not there to run"
# The pin file skips one case for each of these by design: the plugin mirror has
# no copy of them. A case is excused by its name, never by the reason's words.
NO_PLUGIN_COPY = ("debate-orchestrator", "merge-executor")
PLUGIN_AGENTS = "plugins/superclaude/agents"
# Loaded into the run of the pin file: what became of every case it collected.
PIN_PLUGIN = """
import json
from pathlib import Path

REPORT = Path(__file__).with_name("cases.json")
cases = {}


def pytest_itemcollected(item):
    cases.setdefault(item.nodeid, {})


def pytest_collectreport(report):
    if not report.passed:
        state = f"{report.outcome} while collected"
        cases.setdefault(report.nodeid, {})["collection"] = state


def pytest_runtest_logreport(report):
    phases = cases.setdefault(report.nodeid, {})
    if phases.get(report.when, "passed") == "passed":
        expected = hasattr(report, "wasxfail")
        phases[report.when] = "expected to fail" if expected else report.outcome


def pytest_sessionfinish():
    REPORT.write_text(json.dumps(cases), encoding="utf-8")
"""


def _running_tests() -> set[str]:
    current = os.environ.get("PYTEST_CURRENT_TEST", "").split("::")[0]
    return {*os.environ.get(RUNNING_ENV, "").split(os.pathsep), current} - {""}


def _skips(output: str) -> list[str]:
    """What pytest says it skipped. A reason is text a test writes, so none of
    it can make a skipped case count as checked."""
    lines = re.findall(r"^SKIPPED \[\d+\] (.*)$", output, re.M)
    if not lines and re.search(r"\b\d+ skipped\b", output):
        lines = ["the summary counts skipped cases"]
    return lines


def _partial(output: str) -> bool:
    """Cases left out or excused without a skip: deselected, expected to fail,
    or a run a test ended early."""
    counted = r"\b\d+ (?:deselected|xfailed|xpassed)\b"
    return bool(re.search(counted, output)) or "_pytest.outcomes.Exit" in output


def _case_state(phases: dict) -> str:
    """The first state of a case that is not `passed`; `passed` needs all of it."""
    for state in phases.values():
        if state != "passed":
            return state
    ran = {"setup", "call", "teardown"} <= phases.keys()
    return "passed" if ran else "did not finish"


def _pin_gap(repo: Path, report: Path) -> str | None:
    """Why a run of the pin file proves nothing: every pin check must have passed,
    every other case too, and only the absent-plugin cases may be skipped."""
    try:
        cases = json.loads(report.read_text(encoding="utf-8"))
        states = {node: _case_state(phases) for node, phases in cases.items()}
    except (OSError, ValueError, AttributeError, TypeError):
        return "the pin file left no readable case report"
    # Whole ids, so a case of a class or of another file stands in for none.
    required = [
        "test_every_agent_file_has_a_body_pin_and_every_pin_a_file",
        "test_body_pin_detects_a_one_character_edit",
    ]
    required += [
        f"test_agent_body_is_unchanged[{agent.stem}]"
        for agent in (repo / AGENTS).glob("*.md")
        if agent.name != "README.md"
    ]
    excused = {
        f"{PIN_TEST}::test_artifact_tools_stay_disallowed[{name}-plugin]"
        for name in NO_PLUGIN_COPY
        if not (repo / PLUGIN_AGENTS / f"{name}.md").exists()
    }
    gaps = [
        f"{PIN_TEST}::{name} (missing)"
        for name in required
        if f"{PIN_TEST}::{name}" not in states
    ]
    gaps += [
        f"{node} ({state})"
        for node, state in states.items()
        if state != "passed" and not (state == "skipped" and node in excused)
    ]
    return f"not shown to pass: {', '.join(sorted(gaps))}" if gaps else None


def _test_row(path: str, exit_code: int | None, tail: list[str]) -> dict:
    return {
        "command": f"pytest {path}",
        "path": path,
        "exit_code": exit_code,
        "tail": tail,
    }


def run_tests(repo: Path, extra: list[str] = ()) -> list[dict]:
    """Run the tests of the checkout: one {command, path, exit_code, tail} each.
    A row with `not_verified` says why it is not a pass. A named file (`extra`)
    passes only when none of its cases was skipped, except the pin file, which is
    judged case by case."""
    env = {
        **os.environ,
        "PYTHONPATH": str(repo / "src"),
        "PYTHONDONTWRITEBYTECODE": "1",
    }
    # Inherited options could leave cases out or change the summary read below.
    env.pop("PYTEST_ADDOPTS", None)
    running = _running_tests()

    def held_by_outer_run(name: str) -> bool:
        return any(name == r or name.startswith(f"{r}/") for r in running)

    commands = test_commands(repo, list(extra))
    paths = {command[-1] for command in commands}
    results = [
        {**_test_row(name, None, []), "not_verified": MISSING}
        for name in sorted(set(extra) - paths)
        if not (repo / name).exists()
    ]
    for command in commands:
        path = command[-1]
        # A folder runs without the files that have a command of their own or
        # that an outer run holds, so no file runs twice.
        ignored = sorted(n for n in running | set(extra) if n.startswith(f"{path}/"))
        busy = held_by_outer_run(path)
        for name in [path] if busy else sorted(set(ignored) & running - paths):
            results.append({**_test_row(name, None, []), "not_verified": DEFERRED})
        if busy:
            continue
        env[RUNNING_ENV] = os.pathsep.join(sorted(running | {path}))
        judged = path == PIN_TEST and path in extra
        with tempfile.TemporaryDirectory() as folder:
            options, child = [], env
            if judged:
                (Path(folder) / "pin_cases.py").write_text(PIN_PLUGIN, encoding="utf-8")
                # An ordinary run, with the project's settings and conftest
                # guards: the recorder only listens, and a case that anything
                # drops after it was collected stays recorded as not finished.
                options = ["--rootdir=.", "-p", "pin_cases"]
                found = os.pathsep.join([env["PYTHONPATH"], folder])
                child = {**env, "PYTHONPATH": found}
            done = subprocess.run(
                [*command[:-1], *options, *(f"--ignore={n}" for n in ignored), path],
                cwd=repo,
                env=child,
                capture_output=True,
                text=True,
            )
            gap = _pin_gap(repo, Path(folder) / "cases.json") if judged else None
        skips = _skips(done.stdout)
        partial = _partial(done.stdout)
        if done.returncode == 5 and ignored and not skips and not partial:
            continue  # nothing left in the folder; each file has its own row
        tail = (done.stdout + done.stderr).splitlines()[-8:]
        row = _test_row(path, done.returncode, tail)
        if skips:
            row["skipped"] = skips  # reported also where it decides nothing
        if judged:  # its cases decide, and the excused skips stay listed
            if gap or done.returncode:
                row["not_verified"] = gap or f"exited {done.returncode}"
        elif done.returncode == 0 and not re.search(r"\b\d+ passed\b", done.stdout):
            row["not_verified"] = NO_PASS
        elif done.returncode == 0 and skips and path in extra:
            row["not_verified"] = f"{SKIPPED}: {'; '.join(skips)}"
        elif done.returncode == 0 and partial and path in extra:
            row["not_verified"] = NOT_ALL_RUN
        results.append(row)
    return results


# --- what a person still has to do --------------------------------------------

FROZEN_PREFIXES = (".dev/", "CHANGELOG.md", "docs/releases/")
FROZEN_FILES = (
    f"{DATA}/review-tiers.frozen-1.0.0.json",
    f"{DATA}/review-panel.default.frozen.json",
)
INSTALL_PAGE = "docs/getting-started/installation.md"
PIN_TEST = "tests/agents/test_agent_frontmatter_policy.py"
SLOT_TEST = "tests/cli/reflect/test_panel_slots.py"
SLOT_SPEC = ".dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md"

# Checks that name no replaced model, so no scan finds them: each is one check a
# change can fail, as (file, text that finds its line, what to look at). Its row
# closes when the file passes. The updater edits none of these files.
CROSS_CALLER = "tests/review/test_review_cross_caller.py"
PANEL_TEST = "tests/review/test_review_panel.py"
TIERS_TEST = "tests/unit/test_ccsession_tiers.py"
# A generated file and the test that writes and reads it: its row lets exactly
# this file be changed and submitted, and closes when that test passes.
SAVED_RESOLUTIONS = "tests/review/fixtures/consumer-resolutions.json"
OUTPUT_OF = {SAVED_RESOLUTIONS: CROSS_CALLER}
ANY_CHANGE_CHECKS = (
    (
        CROSS_CALLER,
        "def record_saved_resolutions",
        "saved resolutions: compare before and after, and record them again only "
        "for what this change explains",
    ),
    (
        SAVED_RESOLUTIONS,
        "{",
        "written by record_saved_resolutions in tests/review/"
        "test_review_cross_caller.py: record it only after that comparison",
    ),
)
ADDITION_CHECKS = (
    (
        "tests/review/test_review_panel_live7.py",
        "def test_review_tier_lists_match_the_ccsession_slot_counts",
        "the pinned slot counts",
    ),
    (
        "tests/review/test_review_panel_reflect_profile.py",
        "def test_reflect_default_tier2_keeps_its_reviewers_and_the_limit_of_three",
        "the pinned Tier 2 reviewers",
    ),
    (
        PANEL_TEST,
        "def test_grader_prints_the_resolution_of_the_first_passing_candidate",
        "the made-up panel and evaluated file of this grader test",
    ),
    (
        PANEL_TEST,
        "def test_grader_without_candidates_uses_the_packaged_grader_templates",
        "the grader this test expects first",
    ),
    (TIERS_TEST, "def test_shipped_picker_lists_muse_ember", "a pinned picker place"),
    (
        TIERS_TEST,
        "def test_shipped_picker_lists_astra_6_3_not_the_old_astra",
        "a pinned picker place",
    ),
    (
        TIERS_TEST,
        "def test_shipped_picker_lists_opus_and_sonnet_5_6_not_5_5",
        "a pinned picker place",
    ),
)
NEW_FAMILY_CHECKS = (
    (
        "tests/review/test_review_panel_exclusion.py",
        "def test_every_family_is_known_and_the_family_list_is_the_documented_nine",
        "the documented family list",
    ),
    (
        CROSS_CALLER,
        "# A new class in the tier file fails here",
        "the reflect rows pinned for each family",
    ),
)


# Recorded evidence and dated run records. A model they name was the model then,
# so a person must not rewrite them: they are listed for information only.
EVIDENCE = re.compile(
    r"tests/review/grader_eval/"  # the frozen grader studies (freeze.json)
    r"|src/superclaude/cli/review/handoff/eval/data/"  # frozen study inputs
    r"|src/superclaude/cli/review/data/review-grader-evaluated\.json$"  # results
    r"|docs/testing/(v\d|master-)"  # release and post-release run records
    r"|docs/memory/"
    r"|docs/reference/complexity-(rescore-evidence|test-set-counts)\.md$"
    r"|tests/ci_support/timings\.json$"
    r"|src/superclaude/cli/model_policy/page_addresses\.json$"  # proven addresses
)

# Example lines that name a model as made-up or parser input, not as one in use.
# Each is matched whole, by its SHA-256, so this file names no model and any
# change to such a line makes it required again.
EXAMPLE_LINES = {
    # The docstring of canonical_claude_name.
    "src/superclaude/skills/ccsession-tag/models.py": (
        "122e6d8a36ddc212526cd217d4989010d50951f1a1c00811c3cda6e02a6d7031",
        "dc230ba0e7cf7054a56add6d1c9b9544fee4bdb7c93b40bbd8839743cf8af227",
        "1ea2a05f470e58f3fffa712e5c8d63a6446af7dcfec41b609ffcf69af107f0ec",
    ),
    # The release guide's stand-in model for the tier help step.
    "docs/testing/release/G17-session-ccsession.md": (
        "b357b860ad5ad66f12f2ab54a2717fe92d0666434d2485bee6a67947ecc3d63c",
    ),
}
# A guide's section that says when it was observed or run reports that day.
DATE = r"\b20\d\d-\d\d-\d\d\b"
OBSERVED = re.compile(
    rf"\b(?:observed|run|ran)\b.*{DATE}|{DATE}.*\b(?:observed|run|ran)\b"
)


def _in_paragraph(line: str) -> bool:
    return bool(line.strip()) and not line.lstrip().startswith("```")


def _dated_lines(name: str, lines: list[str]) -> set[int]:
    """Line numbers of the sections of a docs page whose heading is dated, or
    whose first paragraph says it was observed or run on a date. A subsection
    is judged on its own, so live rules under such a section stay live."""
    if not (name.startswith("docs/") and name.endswith(".md")):
        return set()
    starts, fenced = [], False
    for number, line in enumerate(lines):
        fenced ^= line.lstrip().startswith("```")
        if not fenced and re.match(r"#{1,6} ", line):
            starts.append(number)
    dated = set()
    for start, end in zip(starts, [*starts[1:], len(lines)]):
        body = itertools.dropwhile(lambda x: not x.strip(), lines[start + 1 : end])
        opening = " ".join(itertools.takewhile(_in_paragraph, body))
        if re.search(DATE, lines[start]) or OBSERVED.search(opening):
            dated.update(range(start + 1, end + 1))
    return dated


def _is_test(name: str) -> bool:
    return name.startswith("tests/") and Path(name).name.startswith("test_")


def _item(file, line, text, why, required=True, **closing) -> dict:
    return {
        "file": file,
        "line": line,
        "text": text,
        "why": why,
        "required": required,
        **closing,
    }


def _tracked(repo: Path) -> list[str]:
    shown = subprocess.run(
        ["git", "-C", str(repo), "ls-files", "-z"],
        capture_output=True,
        text=True,
        check=True,
    )
    return [name for name in shown.stdout.split("\0") if name]


def _history_on_page(line: str) -> bool:
    """Table rows, footnotes and their continuation lines keep old names."""
    return line.startswith(("|", "- **[", "  ")) or bool(HISTORY.search(line))


def _names(line: str, change: Change, slug: str | None) -> bool:
    """Whether a line names the replaced model: its id (also after a dot, as in
    `modelSettings.<id>`), a display spelling or its seat file."""
    if _swap_names(line, change) != line:
        return True
    dotted = rf"\.{re.escape(change.old)}(?![A-Za-z0-9_-]|\.[A-Za-z0-9])"
    if re.search(dotted, line):
        return True
    return bool(slug) and bool(re.search(rf"{re.escape(slug)}(?![a-z0-9-])", line))


# A comma-separated run of ids, across lines: quoted with one mark, or bare (a
# bare id holds a digit or a hyphen, so prose words are not taken in).
# shortcut: a list with no commas (YAML bullets) is not read; read those when a
# model list is kept that way.
_ID = r"[A-Za-z0-9](?:[\w.:/-]*\w)?"
_BARE = rf"(?=[A-Za-z_.:/]*[0-9-]){_ID}"
_SEP = r"[ \t]*,(?:[ \t]*#[^\n]*)?\s*"
ID_LIST = re.compile(
    rf"""(?P<q>["'`]){_ID}(?P=q)(?:{_SEP}(?P=q){_ID}(?P=q))*"""
    rf"""|(?<![\w.:/-]){_BARE}(?:{_SEP}{_BARE})*"""
)


def _old_lists(text: str, changes: list[Change]):
    """(change, offset) for each whole list that is still an added-to tier's old
    list: the same ids once the run's own swaps and additions are undone."""
    old_of = {c.new: c.old for c in changes}  # None: an added id

    def undo(ids):
        return [old_of.get(m, m) for m in ids if old_of.get(m, m) is not None]

    wanted = [
        (change, undo(p["before"]))
        for change in changes
        if change.old is None
        for p in change.record["placements"]
    ]
    # Only a file holding every id, or its successor, is searched for lists.
    wanted = [
        (change, ids)
        for change, ids in wanted
        if ids
        and all(
            m in text or any(o == m and n in text for n, o in old_of.items())
            for m in ids
        )
    ]
    if not wanted:
        return
    for match in ID_LIST.finditer(text):
        ids = re.findall(_ID, re.sub(r"#[^\n]*", "", match[0]))
        for change, old in wanted:
            if change.new in ids or undo(ids) != old:
                continue
            opened = text[: match.start()].rstrip().endswith(("[", "(", "{"))
            if len(old) > 1 or opened:
                yield change, match.start()


def _check_rows(repo: Path, changes: list[Change]) -> list[dict]:
    """The declared checks this run's kind of change can fail."""
    if not changes:
        return []
    added = [c for c in changes if c.old is None]
    tiers = _text_of(repo / REVIEW_TIERS)
    classes = json.loads(tiers).get("classes", {}) if tiers else {}
    checks = [*ANY_CHANGE_CHECKS, *(ADDITION_CHECKS if added else ())]
    new_ids = {c.new for c in added}
    known = {family for model, family in classes.items() if model not in new_ids}
    if any(c.extras.get("class") not in known for c in added):
        checks += NEW_FAMILY_CHECKS
    rows = []
    for name, marker, why in checks:
        text = _text_of(repo / name)
        if text is None:
            continue
        lines = text.split("\n")
        number = next((n for n, x in enumerate(lines, 1) if marker in x), 1)
        test = OUTPUT_OF.get(name, name)
        rows.append(_item(name, number, lines[number - 1], why, True, test=test))
    return rows


def _mentions(repo: Path, changes: list[Change]) -> list[dict]:
    """Every tracked line that still names a predecessor, as required or history."""
    replaced = [c for c in changes if c.old]
    seats = {}
    if replaced:
        _, _, seat_agent = _decide_rules(repo)
        seats = {c.old: seat_agent(c.old) for c in replaced}
    # Only files holding one of these plain strings are read line by line.
    needles = {
        needle
        for c in replaced
        for needle in (
            c.old,
            seats[c.old],
            *(_spellings(c.old_name) if c.old_name else ()),
        )
    }
    found = []
    for name in _tracked(repo):
        if name.startswith(FROZEN_PREFIXES) or name in FROZEN_FILES:
            continue
        path = repo / name
        if name in GENERATED or path.is_symlink() or not path.is_file():
            continue
        text = None if path.stat().st_size > 1_000_000 else _text_of(path)
        if text is None:
            continue
        lines = text.split("\n")
        dated = _dated_lines(name, lines)
        named = any(needle in text for needle in needles)
        for number, line in enumerate(lines if named else (), 1):
            for change in replaced:
                if not _names(line, change, seats[change.old]):
                    continue
                history = bool(HISTORY.search(line)) or "/fixtures/" in name
                history = history or bool(EVIDENCE.match(name)) or number in dated
                digest = hashlib.sha256(line.encode()).hexdigest()
                history = history or digest in EXAMPLE_LINES.get(name, ())
                if name == PAGE:
                    history = _history_on_page(line)
                if name == SETTINGS:
                    history = True  # the old effort entry is kept on purpose
                if re.search(r"/review-panel\.[\w.-]*json$", name):
                    # Only the description names models in another panel.
                    history = history or line.lstrip().startswith('"description":')
                why = (
                    "history: left as written" if history else "names a replaced model"
                )
                extra = {}
                if not history and _is_test(name):
                    why, extra = "test names a replaced model", {"test": name}
                if name == INSTALL_PAGE and "effortLevel" in line:
                    history = any("effortLevel" in x and change.new in x for x in lines)
                    why = "history: left as written"
                    if not history:
                        why = f"add {change.new} to the effort row (keep the old one)"
                found.append(_item(name, number, line, why, not history, **extra))
                if name != INSTALL_PAGE:
                    break
        # For an addition there is no old name: look for the old list itself.
        if name in (REVIEW_TIERS, PICKER):  # their editors rewrite the lists
            continue
        for change, offset in _old_lists(text, changes):
            number = text.count("\n", 0, offset) + 1
            line = lines[number - 1]
            history = bool(HISTORY.search(line)) or "/fixtures/" in name
            history = history or bool(EVIDENCE.match(name)) or number in dated
            why = f"a list that does not hold {change.new}"
            extra = {"test": name} if _is_test(name) and not history else {}
            found.append(_item(name, number, line, why, not history, **extra))
    for name, why, required in (
        (SLOT_TEST, "check the panel slot test against the change", True),
        (PIN_TEST, "the seat file pin list (needs the issue 769 owner's yes)", True),
        (SLOT_SPEC, "follow the panel slot test", False),
    ):
        text = _text_of(repo / name)
        if text is None or (name == PIN_TEST and not replaced):
            continue
        # The seat's own pin line when there is one, else the file's first line.
        lines = text.split("\n")
        number = next(
            (
                n
                for n, line in enumerate(lines, 1)
                if name == PIN_TEST and any(seat in line for seat in seats.values())
            ),
            1,
        )
        extra = {"test": name} if required else {}
        found.append(_item(name, number, lines[number - 1], why, required, **extra))
    return [*found, *_check_rows(repo, changes)]


def _numbers(text: str) -> list[tuple[float, float]]:
    """The `$a-b` or `$a` ranges at the start of a price cell."""
    return [
        (float(low), float(high or low))
        for low, high in re.findall(r"\$([0-9.]+)(?:-([0-9.]+))?", text)[:3]
    ]


def _range_items(repo: Path, changes: list[Change]) -> list[dict]:
    """Tier rows whose score or price range no longer matches their members."""
    page = _text_of(repo / PAGE)
    if page is None or not changes:
        return []
    lines = page.split("\n")
    try:
        tiers, board = _tier_table(lines), _scoreboard(lines)
    except Hold:
        return []  # a changed layout already holds the group
    found = []
    placed = sorted({p["tier"] for c in changes for p in c.record["placements"]})
    for tier in placed:
        label = f"| **Tier {tier.removeprefix('tier')}** |"
        for row in tiers.rows:
            if not lines[row].startswith(label):
                continue
            members = []
            for entry in _entries(_cells(lines[row])[2]):
                named = _named_rows(lines, board, entry.split(" (")[0])
                members += named[:1]
            scores, prices = [], [[], [], []]
            for member in members:
                cell = board.cell(lines, member, board.columns[board._score_column()])
                shown = cell.split(" (")[0]
                if re.fullmatch(r"[0-9.]+", shown):
                    scores.append(float(shown))
                for slot, column in enumerate(("Input", "Cached input", "Output")):
                    value = board.cell(lines, member, column).lstrip("$")
                    if re.fullmatch(r"[0-9.]+", value):
                        prices[slot].append(float(value))
            intelligence = tiers.cell(lines, row, tiers.columns[tiers._score_column()])
            shown = re.match(r"([0-9.]+)(?:-([0-9.]+))?", intelligence)
            if scores and (
                not shown
                or (float(shown[1]), float(shown[2] or shown[1]))
                != (min(scores), max(scores))
            ):
                found.append(
                    _item(
                        PAGE,
                        row + 1,
                        intelligence,
                        f"{tier} score range: members are {min(scores):g}-"
                        f"{max(scores):g}",
                    )
                )
            price = tiers.cell(lines, row, "Price range")
            wanted = [(min(v), max(v)) for v in prices if v]
            if len(wanted) == 3 and _numbers(price) != wanted:
                text = " / ".join(f"${low:g}-{high:g}" for low, high in wanted)
                found.append(_item(PAGE, row + 1, price, f"{tier} price range: {text}"))
    return found


def _closed(repo: Path, item: dict) -> bool:
    """Whether an item an editor reported is done, judged from its file now."""
    text = _text_of(repo / item["file"])
    if text is None:
        return not (repo / item["file"]).exists()
    if item.get("closes_on"):
        return item["closes_on"] in text
    return item["text"] not in text.split("\n")


def _open(repo: Path, item: dict, passed: set[str]) -> bool:
    """A test item stays open until its own file passes; a scanned item is open
    only if this run's scan found it; an editor's item is judged from its file."""
    if not item["required"]:
        return False
    if item.get("test"):
        return item["test"] not in passed
    return item["found"] if "found" in item else not _closed(repo, item)


def _checklist(earlier: list, planned: list, fresh: list) -> list[dict]:
    """The editors' items once each, then this run's scan. An earlier scanned
    item not found again is kept as a record, so its test still runs."""

    def key(item):
        return item["file"], item["text"], item["why"]

    editors = {key(i): dict(i) for i in [*earlier, *planned] if "found" not in i}
    shown = {key(i) for i in fresh}
    gone = {
        key(i): {**i, "found": False}
        for i in earlier
        if "found" in i and key(i) not in shown and " range: " not in i["why"]
    }
    return [*editors.values(), *fresh, *gone.values()]


# --- evidence: base commit, owned files, patch and result ----------------------

RESULT_NAME = "result.json"
RESULT_SCHEMA_UPDATE = "model-update-result/1"


def _prior(repo: Path, out: Path) -> dict:
    """What earlier runs in this folder wrote. A write that was pending when a
    run stopped counts only if the file holds it. Anything unreadable, or a
    pending file that matches neither fingerprint, means ownership is unknown
    and the run refuses."""
    path = out / RESULT_NAME
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        _need(data["schema"] == RESULT_SCHEMA_UPDATE, "another schema")
        _need(isinstance(data["base_commit"], str), "no base commit")
        texts = {}
        for name, digest in data["owned"].items():
            if digest is None:
                texts[name] = None
                continue
            text = _text_of(out / "owned" / digest)
            _need(text is not None and _sha(text) == digest, f"copy of {name}")
            texts[name] = text
        unknown = []
        for name, mark in data.pop("pending", {}).items():
            current = _text_of(repo / name)
            if _sha(current) == mark["after"]:
                texts[name] = current
            elif _sha(current) != mark["before"]:
                unknown.append(name)
        _need(
            not unknown,
            f"{', '.join(unknown)} changed since a stopped run; save your edit "
            "elsewhere, put the original file back and rerun",
        )
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        raise BadInput(f"unknown ownership: {path} is unreadable ({error})") from error
    except BadInput as error:
        raise BadInput(f"unknown ownership: {path}: {error}") from error
    data["texts"] = texts
    return data


def _save_owned(out: Path, texts: dict) -> dict:
    """Keep a copy of every text, named by its fingerprint so an older record
    stays valid; return {path: sha256 or None}."""
    digests = {}
    for name, text in texts.items():
        digests[name] = _sha(text)
        if text is not None:
            _replace(out / "owned" / digests[name], text)
    return digests


def _save_result(out: Path, result: dict) -> None:
    _replace(out / RESULT_NAME, json.dumps(result, indent=2, default=float) + "\n")


def _base_text(repo: Path, base: str, name: str) -> str | None:
    shown = subprocess.run(
        ["git", "-C", str(repo), "show", f"{base}:{name}"], capture_output=True
    )
    return shown.stdout.decode("utf-8", "replace") if shown.returncode == 0 else None


def _patch(repo: Path, base: str, texts: dict) -> str:
    """The diff from `base` to exactly the texts the updater wrote, built in a
    temporary index. Nothing is read from the working tree."""
    with tempfile.TemporaryDirectory() as folder:
        env = {**os.environ, "GIT_INDEX_FILE": str(Path(folder) / "index")}

        def git(*args: str, data: bytes | None = None) -> bytes:
            return subprocess.run(
                ["git", "-C", str(repo), *args],
                input=data,
                env=env,
                capture_output=True,
                check=True,
            ).stdout

        git("read-tree", base)
        for name, text in sorted(texts.items()):
            if text is None:
                git("update-index", "--force-remove", name)
                continue
            blob = git("hash-object", "-w", "--stdin", data=text.encode("utf-8"))
            listed = git("ls-tree", base, "--", name).split()
            mode = listed[0].decode() if listed else "100644"
            entry = f"{mode},{blob.decode().strip()},{name}"
            git("update-index", "--add", "--cacheinfo", entry)
        return git("diff", "--cached", "--binary", "--no-renames", base).decode("utf-8")


def _diff_text(repo: Path, planned: dict, drafted: dict) -> str:
    parts = []
    for name, new in sorted(drafted.items()):
        old = (planned[name] if name in planned else _text_of(repo / name)) or ""
        parts += difflib.unified_diff(
            old.splitlines(keepends=True),
            (new or "").splitlines(keepends=True),
            f"a/{name}",
            f"b/{name}",
        )
    return "".join(parts)


def _unproven(records: list[dict], files, error=None) -> list[dict]:
    """Records for any save but the last: none says `applied`. `files`: the
    writes that are in the checkout."""
    shown = []
    for record in records:
        if record["status"] in ("applied", "already_applied"):
            failed = error is not None and record["status"] == "applied"
            record = {
                **record,
                "status": "failed" if failed else "unconfirmed",
                "reason": "run_not_finished" if error is None else "run_failed",
                "detail": "" if error is None else str(error) or type(error).__name__,
                "files": [name for name in record["files"] if name in files],
            }
        shown.append(record)
    return shown


def _coder_rows(changes: list[Change]) -> list[dict]:
    rows = []
    for change in changes:
        for placement in change.record["placements"]:
            after, index = placement["after"], placement["index"]
            row = {
                "tier": placement["tier"],
                "slot": change.extras.get("slots", {}).get(placement["tier"]),
                "model": change.new,
                "replaces": change.old,
                "index": index,
                "left": after[index - 1] if index else None,
                "right": after[index + 1] if index + 1 < len(after) else None,
                "slot_window": placement["slot_window"],
                "tier_window_default": placement["tier_window"],
            }
            if row not in rows:
                rows.append(row)
    return rows


def _rollback(repo: Path, base: str, texts: dict) -> dict:
    """Commands only for files still exactly as written; the rest are listed."""
    restore, remove, by_hand = [], [], []
    for name, text in sorted(texts.items()):
        if _text_of(repo / name) != text:
            by_hand.append(name)
            continue
        listed = subprocess.run(
            ["git", "-C", str(repo), "ls-tree", base, "--", name],
            capture_output=True,
            text=True,
            check=True,
        )
        (restore if listed.stdout else remove).append(name)
    commands = []
    if restore:
        commands.append(f"git restore --source={base} -- {' '.join(restore)}")
    if remove:
        commands.append(f"rm -- {' '.join(remove)}")
    steps = {"before_merge": commands, "changed_since_written": by_hand}
    released = texts.get(PICKER)
    if released:
        steps["after_release"] = (
            "revert the change and give ccsession-models.json a version higher than "
            f"{json.loads(released)['version']}: clients keep the newer cached copy"
        )
    stale = [
        f".claude/agents/{Path(name).name}"
        for name, text in texts.items()
        if text is None and name.startswith(f"{AGENTS}/")
    ]
    if stale:
        steps["delete_after_sync_dev"] = sorted(stale)
    return steps


def _check_targets(repo: Path) -> None:
    for name in (*TARGET_PATHS, *GENERATED):
        path = repo / name
        _need(
            not path.is_symlink() and path.resolve() == repo / name,
            f"{name} is a symlink or resolves outside the checkout",
        )


def update(
    repo: Path,
    decisions: Path,
    out: Path,
    extras: Path | None = None,
    date: str | None = None,
    *,
    regenerate,
    run_tests,
) -> dict:
    """Apply a decision file to the checkout. Returns the result.json content."""
    records = load_decisions(decisions)
    values = load_extras(extras, records)
    _check_targets(repo)
    prior = _prior(repo, out)
    earlier = {n: _text_of(out / n) for n in (RESULT_NAME, "update.patch")}
    date = date or datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    seats = [f"{AGENTS}/{p.name}" for p in (repo / AGENTS).glob("decide-seat-*.md")]
    before = {n: _text_of(repo / n) for n in (*TARGET_PATHS, *GENERATED, *seats)}
    planned = plan(repo, records, values, date)
    planned.before = before
    base = prior.get("base_commit") or _git(repo, "HEAD")
    applied = [
        r for r in planned.records if r["status"] in ("applied", "already_applied")
    ]
    if not prior and any(r["status"] == "already_applied" for r in applied):
        # Changes are there and nothing records that this tool made them.
        dirty = _dirty(repo, [*TARGET_PATHS, *GENERATED, AGENTS])
        _need(not dirty, f"unknown ownership of uncommitted changes: {dirty}")

    # A later run no longer finds the replaced names in the data: keep them.
    saved = dict(prior.get("changes", {}))
    for change in planned.changes:
        change.old_name = change.old_name or saved.get(change.new, {}).get("old_name")
        saved[change.new] = asdict(change)
    changes = [Change(**values) for values in saved.values()]
    texts = dict(prior.get("texts", {}))
    checked = prior.get("checklist", [])
    # Rows an earlier run finished for models this run does not name.
    decided = {r["candidate_id"] for r in planned.records}
    rows = [
        row
        for row in prior.get("coder", [])
        if f"gateway-model:{row['model']}" not in decided
    ]
    result = {
        "schema": RESULT_SCHEMA_UPDATE,
        "status": "writing",
        "base_commit": base,
        "date": date,
        "compared": {**prior.get("compared", {}), **planned.compared},
        "changes": saved,
        "records": _unproven(planned.records, ()),
        # Saved before the first write, so a stopped run loses no required item.
        "checklist": _checklist(checked, planned.checklist, []),
        "notes": list(dict.fromkeys([*prior.get("notes", []), *planned.notes])),
        "coder": rows,
        "owned": prior.get("owned", {}),
    }
    try:
        if planned.files:
            # What each write will change is on disk before the first one.
            result["pending"] = {
                name: {"before": _sha(before.get(name)), "after": _sha(text)}
                for name, text in planned.files.items()
            }
            _save_result(out, result)
            write(repo, planned)
            texts.update(planned.files)
        if applied:
            try:
                regenerate(repo)
            finally:
                # Also after a half-done rebuild, so it is undone like a write.
                for name in GENERATED:
                    planned.wrote[name] = _text_of(repo / name)
            for name in GENERATED:
                # Also after a stopped run, when this rebuild changes nothing.
                if planned.wrote[name] != _base_text(repo, base, name):
                    texts[name] = planned.wrote[name]
                else:
                    texts.pop(name, None)
        fresh = [*_mentions(repo, changes), *_range_items(repo, changes)]
        fresh = [{**item, "found": True} for item in fresh]
        result["checklist"] = _checklist(checked, planned.checklist, fresh)
        result["records"] = _unproven(planned.records, planned.files)
        result["owned"] = _save_owned(out, texts)
        result.pop("pending", None)
        # The whole patch is durable before the slow part, the tests.
        _replace(out / "update.patch", _patch(repo, base, texts))
        _save_result(out, result)
    except BaseException as error:
        for name, text in planned.files.items():
            # Stopped between a write and its record.
            if name not in planned.wrote and _text_of(repo / name) == text:
                planned.wrote[name] = text
        left = _restore(repo, planned.before, planned.wrote)
        kept = _recover(
            repo,
            out,
            prior,
            earlier,
            result,
            {n: planned.wrote[n] for n in left},
            planned.records,
            error,
        )
        if left:
            state = "kept in" if kept else "are incomplete in"
            raise BadInput(
                f"failed ({error}); could not undo: {', '.join(left)}; "
                f"records {state} {out}"
            ) from error
        raise

    checklist = result["checklist"]
    named = sorted({i["test"] for i in checklist if i.get("test")})
    tests = run_tests(repo, named) if applied else []
    passed = {
        t["path"] for t in tests if t["exit_code"] == 0 and "not_verified" not in t
    }
    for item in checklist:
        item["open"] = _open(repo, item, passed)

    held = [r for r in planned.records if r["status"] == "held"]
    if not applied:
        status = "needs_person" if held else "no_change"
    elif (
        held
        or not tests
        or len(passed) != len(tests)
        or any(item["open"] for item in checklist)
    ):
        status = "needs_person"
    else:
        status = "ready"
    listed = {item["file"] for item in checklist if item["required"]}
    manual = sorted(
        {name for name, text in texts.items() if _text_of(repo / name) != text}
        | {
            name
            for name in listed - set(texts)
            if _text_of(repo / name) != _base_text(repo, base, name)
        }
    )
    result.update(
        status=status,
        records=planned.records,
        coder=[*rows, *_coder_rows(planned.changes)],
        tests=tests,
        rollback=_rollback(repo, base, texts),
        manual_changes=manual,
    )
    proposed = "".join(planned.proposed)
    if proposed:
        _replace(out / "proposed.diff", proposed)
    else:
        (out / "proposed.diff").unlink(missing_ok=True)
    # On failure the record of the second save stays: the edits are in place,
    # and it and the patch already describe them.
    _save_result(out, result)
    return result


def _recover(
    repo: Path,
    out: Path,
    prior: dict,
    earlier: dict,
    result: dict,
    left: dict,
    records: list[dict],
    error: BaseException,
) -> bool:
    """Make the records in `out` match what is left after a failed run. `left`
    is what this run wrote and could not take back. The patch and the result are
    repaired on their own, the patch first: none is safer than one that holds
    undone work. Returns whether both worked."""
    saved = True
    texts = {**prior.get("texts", {}), **left}
    patch = out / "update.patch"
    try:
        if left or _text_of(patch) != earlier["update.patch"]:
            patch.unlink(missing_ok=True)
            text = (
                _patch(repo, result["base_commit"], texts)
                if left
                else earlier["update.patch"]
            )
            if text is not None:
                _replace(patch, text)
    except (OSError, subprocess.CalledProcessError) as problem:
        saved = False
        print(f"update_models: could not save {patch}: {problem}", file=sys.stderr)
    try:
        if left:
            kept = {k: v for k, v in result.items() if k != "pending"}
            kept["status"] = "failed"
            kept["records"] = _unproven(records, left, error)
            kept["left_behind"] = sorted(left)
            kept["owned"] = _save_owned(out, texts)
            _save_result(out, kept)
        elif earlier[RESULT_NAME] is None:
            (out / RESULT_NAME).unlink(missing_ok=True)
        else:
            _replace(out / RESULT_NAME, earlier[RESULT_NAME])
    except OSError as problem:
        # The first save, which claims no finished work, stays as the record.
        saved = False
        print(
            f"update_models: could not save {out / RESULT_NAME}: {problem}",
            file=sys.stderr,
        )
    return saved


def _git(repo: Path, *args: str) -> str:
    try:
        run = subprocess.run(
            ["git", "-C", str(repo), "rev-parse", *args],
            capture_output=True,
            text=True,
            check=True,
        )
    except (OSError, subprocess.CalledProcessError) as error:
        raise BadInput(f"{repo} is not a git checkout") from error
    return run.stdout.strip()


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise BadInput(message)


def main(argv: list[str] | None = None) -> int:
    parser = _Parser(description=__doc__.splitlines()[0], allow_abbrev=False)
    parser.add_argument("--decisions", type=Path, help="model-decisions/1 file")
    parser.add_argument("--refresh", type=Path, help="model-edition-refresh/1 file")
    parser.add_argument("--out", type=Path, help="folder for the patch and result")
    parser.add_argument("--repo", type=Path, help="checkout to read and edit")
    parser.add_argument("--extras", type=Path, help="values the decision lacks")
    parser.add_argument("--date", help="YYYY-MM-DD, today (UTC) by default")
    try:
        args = parser.parse_args(argv)
        if (args.decisions is None) == (args.refresh is None):
            raise BadInput("give one of --decisions or --refresh, never both")
        if args.refresh is not None and (args.extras or args.date):
            raise BadInput("--extras and --date go with --decisions only")
        if args.out is None:
            raise BadInput("--out is required")
        repo = (args.repo or Path(__file__).resolve().parents[4]).resolve()
        if Path(_git(repo, "--show-toplevel")).resolve() != repo:
            raise BadInput(f"{repo} is not the top of a git checkout")
        if args.date and not re.fullmatch(r"\d{4}-\d\d-\d\d", args.date):
            raise BadInput("--date must be YYYY-MM-DD")
        if args.decisions is not None:
            # Looked up on each call, so a test can replace them.
            result = update(
                repo,
                args.decisions,
                args.out,
                args.extras,
                args.date,
                regenerate=regenerate,
                run_tests=run_tests,
            )
            held = [r for r in result["records"] if r["status"] == "held"]
            actionable = [r for r in held if r["action"] in ("add", "replace")]
            print(
                f"{result['status']}: {len(actionable)} held, "
                f"result {args.out / 'result.json'}"
            )
            return 3 if actionable else 0
        evidence = load_evidence(args.refresh)
        try:
            text = (repo / PAGE).read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError) as error:
            raise BadInput(f"cannot read {PAGE}: {error}") from error
        new, result = refresh(text, evidence)
        result = {
            "schema": RESULT_SCHEMA,
            "base_commit": _git(repo, "HEAD"),
            "read": evidence["read"],
            **result,
        }
        patch = "".join(
            difflib.unified_diff(
                text.splitlines(keepends=True),
                new.splitlines(keepends=True),
                f"a/{PAGE}",
                f"b/{PAGE}",
            )
        )
        args.out.mkdir(parents=True, exist_ok=True)
        (args.out / "refresh.patch").write_bytes(patch.encode("utf-8"))
        (args.out / "refresh-result.json").write_text(
            json.dumps(result, indent=2) + "\n", encoding="utf-8"
        )
    except (BadInput, OSError, subprocess.CalledProcessError) as error:
        print(f"update_models: {error}", file=sys.stderr)
        return 1
    print(
        f"{result['status']}: "
        f"{sum(row['written'] for row in result['rows'])} rows written, "
        f"patch {args.out / 'refresh.patch'}"
    )
    return 0 if result["status"] == "complete" else 3


if __name__ == "__main__":
    sys.exit(main())
