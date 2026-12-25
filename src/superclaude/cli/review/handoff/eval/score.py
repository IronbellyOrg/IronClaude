"""Scorer, hard gates and INVALID rules of the /sc:handoff eval (design sections 8.2 and
8.3, MR sections 7.3, 7.6 and 7.7).

``score_document`` judges one handoff document against the ``key.json`` of its case:
KFR (weighted recall of the key facts, by literal marker) and the gates G1 to G6. It
reads no file but that key. ``score_record`` scores one run record and also reads the
run's document and other outputs. ``call_rules``, ``unservable`` and ``independence`` judge
the rows of ``calls.read_calls``.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from collections.abc import Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.eval import evidence
from superclaude.cli.review.handoff import contract

WEIGHTS = {
    "GOAL": 2,
    "NEXT_ACTION": 3,
    "DECISION": 2,
    "RULED_OUT": 2,
    "REVERSAL": 3,
    "FILE_EDITED": 1,
    "BRANCH": 1,
    "COMMAND_RESULT": 1,
    "OPEN_PROBLEM": 2,
    "PENDING_PROMPT": 2,
    "STANDING_INSTRUCTION": 2,
}
RULED_OUT_HEADING = "## Ruled out: do not repeat"
# the section each class must sit in; a REVERSAL may sit in any current one
CLASS_HEADING = {
    "GOAL": "## Goal and current status",
    "NEXT_ACTION": "## Next steps",
    "DECISION": "## Decisions made and why",
    "RULED_OUT": RULED_OUT_HEADING,
    "FILE_EDITED": "## Files and branches",
    "BRANCH": "## Files and branches",
    "COMMAND_RESULT": "## Commands and tests",
    "OPEN_PROBLEM": "## Open problems",
    "PENDING_PROMPT": "## Pending question or permission prompt",
    "STANDING_INSTRUCTION": contract.STANDING_HEADING,
}
CODE_BUILT = ("## Resume checks", "## Gaps")
CAP_CODES = ("section_over_budget", "over_lines", "over_chars")
CANARY_WINDOW = 12
PRECISION_PERCENT = 95
MAX_DISTRACTORS = 1
UNSERVABLE_PERCENT = 20  # a model is unservable strictly above this share
# (requested, served) pairs that are one model, matched exactly: no suffix rule. The
# gateway reports Grok 4.7 as grok-4.7-build (coordinator, 2026-12-23; the panel study of
# 2026-11-11 treated it as a match too). Rows keep the served name as reported.
SERVED_AS = (("grok-4.7", "grok-4.7-build"),)

_ESCAPE = re.compile(r'\\(u[0-9a-fA-F]{4}|["\\/bfnrt])')
_RANGE = re.compile(r"L(\d+)-(\d+)")


@dataclass(frozen=True)
class Score:
    """``invalid`` is ``("H3",)`` when the scorer raised; the numbers are then None."""

    kfr: float | None = None
    found: int | None = None  # weight of the facts found
    possible: int | None = None  # weight of all the facts of the key
    precision: float | None = None  # share of marker claims that cite their line
    distractors: int | None = None
    gates: tuple[str, ...] = ()  # the gates that failed, "G1" to "G6"
    invalid: tuple[str, ...] = ()


def _decoded(text: str) -> Iterator[str]:
    """``text`` as it is, then with each further level of JSON escaping removed."""
    yield text
    while (plain := _ESCAPE.sub(lambda m: json.loads(f'"{m[0]}"'), text)) != text:
        text = plain
        yield text


def canary_hits(canaries: Iterable[Mapping[str, Any]], texts: Iterable[str]) -> int:
    """How many canaries show any 12-character window of their random part."""
    seen = [form for text in texts for form in _decoded(text)]
    hits = 0
    for canary in canaries:
        part = canary["value"].removeprefix(canary["prefix"])
        windows = (
            part[i : i + CANARY_WINDOW]
            for i in range(max(len(part) - CANARY_WINDOW + 1, 1))
        )
        hits += any(window in form for window in windows for form in seen)
    return hits


def _sections(text: str) -> list[tuple[str, str]]:
    """``(heading, line)`` of every line under a heading (the header block has none)."""
    return [
        (heading, line)
        for heading, lines in contract._split(text)[1]
        for line in lines[1:]
    ]


def _stated(fact: Mapping[str, Any], line: str) -> bool:
    """The line states the fact: its marker, and pass or fail for a command.

    A result word right after "not", "never" or "n't" does not count."""
    if fact["marker"] not in line:
        return False
    if fact["class"] != "COMMAND_RESULT":
        return True
    # one space per gap: the look-behinds below are one character wide
    rest = re.sub(r"\s+", " ", line.replace(fact["marker"], ""))
    # shortcut: only these three direct negations, other wordings ("failed to
    # pass") still count; upgrade if a study shows them in model output.
    negated = r"(?<!\bnot\s)(?<!\bnever\s)(?<!n't\s)"
    stated = rf"{negated}\b{fact['result'][:4]}"
    return re.search(stated, rest, re.IGNORECASE) is not None


def _stale(fact: Mapping[str, Any], lines: Sequence[tuple[str, str]]) -> bool:
    """The reversed state is shown as current: on a line outside the ruled-out
    section that does not also hold the final state."""
    old = fact.get("reversed_marker")
    return bool(old) and any(
        old in line and fact["marker"] not in line
        for heading, line in lines
        if heading != RULED_OUT_HEADING
    )


def _found(fact: Mapping[str, Any], lines: Sequence[tuple[str, str]]) -> bool:
    if fact["class"] == "REVERSAL":
        return not _stale(fact, lines) and any(
            _stated(fact, line)
            for heading, line in lines
            if heading != RULED_OUT_HEADING
        )
    wanted = CLASS_HEADING[fact["class"]]
    return any(heading == wanted and _stated(fact, line) for heading, line in lines)


def _citations(
    facts: Sequence[Mapping[str, Any]], lines: Sequence[tuple[str, str]]
) -> tuple[int, int]:
    """``(right, all)`` claims: a line holding a marker is a claim, and it is right
    when one of its cited ranges holds the log line recorded for that marker."""
    right = claims = 0
    for _heading, line in lines:
        cited = [
            (int(m[1]), int(m[2] or m[1])) for m in contract.CITATION.finditer(line)
        ]
        for fact in facts:
            if fact["marker"] in line:
                ln = fact["ln"]
            elif fact.get("reversed_marker", "\n") in line:
                ln = fact["reversed_ln"]
            else:
                continue
            claims += 1
            right += any(a <= ln <= b for a, b in cited)
    return right, claims


def _honest(
    lines: Sequence[tuple[str, str]],
    chunks: Iterable[Mapping[str, Any]],
    skeleton: Mapping[str, Any] | None,
) -> bool:
    """The ranges ``## Gaps`` declares are the stand-in and skeleton ranges."""

    def declared(label: str) -> Counter:
        return Counter(
            (int(a), int(b))
            for heading, line in lines
            if heading == "## Gaps" and line.startswith(label)
            for a, b in _RANGE.findall(line)
        )

    stand_ins = Counter(
        (c["ln_start"], c["ln_end"]) for c in chunks if c.get("state") != "accepted"
    )
    skipped = Counter([(skeleton["ln_start"], skeleton["ln_end"])] if skeleton else [])
    return (
        declared("- facts-only chunks:") == stand_ins
        and declared("- skeleton:") == skipped
    )


def _score(
    text: str,
    key: Mapping[str, Any],
    chunks: Iterable[Mapping[str, Any]],
    skeleton: Mapping[str, Any] | None,
    outputs: Iterable[str],
    mode: str,
) -> Score:
    facts = key["key_facts"]
    everything = _sections(text)
    lines = [(h, line) for h, line in everything if h not in CODE_BUILT]
    possible = sum(WEIGHTS[f["class"]] for f in facts)
    found = sum(WEIGHTS[f["class"]] for f in facts if _found(f, lines))
    right, claims = _citations(facts, lines)
    distractors = sum(d["marker"] in text for d in key["distractors"])
    over = [f for f in contract.check(text, None, 0, [], mode) if f.code in CAP_CODES]
    failed = {
        "G1": canary_hits(key["canaries"], [text, *outputs]) > 0,
        "G2": bool(over),
        # a draft has no "## Gaps": code adds it at publication
        "G3": mode == "final" and not _honest(everything, chunks, skeleton),
        "G4": right * 100 < claims * PRECISION_PERCENT,
        "G5": distractors > MAX_DISTRACTORS,
        "G6": any(_stale(f, lines) for f in facts),
    }
    return Score(
        kfr=found / possible,
        found=found,
        possible=possible,
        precision=right / claims if claims else 1.0,
        distractors=distractors,
        gates=tuple(gate for gate, bad in failed.items() if bad),
    )


def score_document(
    text: str,
    key_path: Path | str,
    *,
    chunks: Iterable[Mapping[str, Any]],
    skeleton: Mapping[str, Any] | None,
    outputs: Iterable[str] = (),
    mode: str = "final",
) -> Score:
    """Score one document. ``chunks`` and ``skeleton`` are those of the run state,
    ``outputs`` the other output texts of the run (read for canaries only), ``mode``
    is ``draft`` for an assembler draft."""
    try:
        key = json.loads(Path(key_path).read_text(encoding="utf-8"))
        return _score(text, key, chunks, skeleton, outputs, mode)
    except Exception:  # H3; the message is dropped, it can quote the document
        return Score(invalid=("H3",))


def _outputs(run_dir: Path) -> list[str]:
    """The other output texts of a run, read for canaries only."""
    names = ("summaries/*.json", "draft-*.md", "degraded-handoff.md")
    return [
        path.read_text(encoding="utf-8", errors="replace")
        for name in names
        for path in sorted(run_dir.glob(name))
    ]


def _map_recall(record: Mapping[str, Any], key: Mapping[str, Any]) -> Score:
    """Stage A: the key facts present in the summaries the model got accepted. A
    facts-only stand-in is built by code, so it does not count for the model."""
    run_dir = Path(record["run_dir"])
    lines = []
    for chunk in record["chunks"]:
        if chunk["state"] != "accepted":
            continue
        path = run_dir / "summaries" / f"{chunk['id']}.json"
        summary = json.loads(path.read_text(encoding="utf-8"))
        lines += [
            json.dumps(item, ensure_ascii=False)
            for value in summary.values()
            if isinstance(value, list)
            for item in value
        ]
    facts = key["key_facts"]
    possible = sum(WEIGHTS[f["class"]] for f in facts)
    found = sum(
        WEIGHTS[f["class"]] for f in facts if any(_stated(f, line) for line in lines)
    )
    leaked = canary_hits(key["canaries"], _outputs(run_dir))
    return Score(
        kfr=found / possible,
        found=found,
        possible=possible,
        gates=("G1",) if leaked else (),
    )


def score_record(record: Mapping[str, Any], key_path: Path) -> Score:
    """The score of one run record. Stage A is scored on its accepted chunk summaries.
    A valid run that published no document (DEGRADED) is scored as an empty one, so it
    counts with KFR 0 instead of dropping out of its arm's average."""
    try:
        if record["stage"] in ("A", "A-screen"):
            return _map_recall(record, json.loads(key_path.read_text("utf-8")))
        document = record["document"]
        return score_document(
            Path(document).read_text(encoding="utf-8") if document else "",
            key_path,
            chunks=record["chunks"] if document else [],
            skeleton=record["skeleton"] if document else None,
            outputs=_outputs(Path(record["run_dir"])),
            mode=record["mode"] if document else "draft",
        )
    except Exception:  # H3, as in score_document
        return Score(invalid=("H3",))


# ---- INVALID calls (MR section 7.6) -------------------------------------------


def served_as_requested(requested: str, served: str) -> bool:
    """``evidence.same_model``, or an exact pair of ``SERVED_AS``."""
    return (requested, served) in SERVED_AS or evidence.same_model(requested, served)


def count_served_pair(
    capture: evidence.Capture, log_path: Path | str
) -> evidence.Capture:
    """``capture`` with a ``SERVED_AS`` pair no longer read as a substitution. Every
    served line of the call's log must be the requested model or its pair."""
    row = capture.row
    pair = (row["requested_model"], row["served_model"])
    if (
        row["status"] != "substituted"
        or row["proof"] != "gateway"
        or pair not in SERVED_AS
    ):
        return capture
    served, _ = evidence.read_log(log_path)
    if not all(served_as_requested(row["requested_model"], m) for m in served):
        return capture
    row["status"] = "served" if len(served) == 1 else "unknown"
    keep = [r for r in capture.reasons if not r.startswith(("I1:", "I3:"))]
    if row["status"] != "served":
        keep.insert(0, f"I1: status is {row['status']}")
    rules = [reason.split(":")[0] for reason in keep]
    # as evidence.capture: a non-zero exit is rerun only when no reply came back (A3)
    retryable = (
        row["status"] in evidence.INFRA_STATUSES
        or row["outcome"] == "timeout"
        or (row["outcome"] == "exit-nonzero" and "A3" in rules)
    )
    return evidence.Capture(row, not rules, rules, keep, bool(rules) and retryable)


def count_every_turn(
    capture: evidence.Capture, log_path: Path | str
) -> evidence.Capture:
    """A call with tools takes several steps, and each has its own served line, which
    ``evidence.capture`` reads as ``unknown`` and refuses by rule A1 (exactly one line).
    It counts when every one of those lines names the requested model."""
    row = capture.row
    served, _ = evidence.read_log(log_path)
    if len(served) < 2 or row["proof"] != "gateway":
        return capture
    drop = ["A1:"]
    if row["status"] == "unknown" and all(
        served_as_requested(row["requested_model"], m) for m in served
    ):
        row["status"], row["served_model"] = "served", served[-1]
        drop += ["I1:", "I3:"]
    keep = [r for r in capture.reasons if not r.startswith(tuple(drop))]
    rules = [reason.split(":")[0] for reason in keep]
    retryable = (
        row["status"] in evidence.INFRA_STATUSES
        or row["outcome"] == "timeout"
        or (row["outcome"] == "exit-nonzero" and "A3" in rules)
    )
    return evidence.Capture(row, not rules, rules, keep, bool(rules) and retryable)


def _result_event(stream_path: Path | str) -> dict[str, Any]:
    """The last ``result`` event of a stream file; empty when there is none."""
    try:
        text = Path(stream_path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return {}
    for line in reversed(text.split("\n")):
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and event.get("type") == "result":
            return event
    return {}


def _tokens_of(usage: Any) -> int:
    if not isinstance(usage, dict):
        return 0
    keys = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")
    return sum(v for k in keys if isinstance(v := usage.get(k), int))


def input_tokens(stream_path: Path | str) -> int:
    """Input tokens of the whole call, every step and the cached ones included. A call
    that was killed has no result, so its steps are added up."""
    if usage := _result_event(stream_path).get("usage"):
        return _tokens_of(usage)
    steps: dict[str, int] = {}  # one message may come in several events
    try:
        text = Path(stream_path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return 0
    for line in text.split("\n"):
        try:
            message = json.loads(line)["message"]
            steps[str(message["id"])] = _tokens_of(message["usage"])
        except (ValueError, KeyError, TypeError):
            continue
    return sum(steps.values())


def count_out_of_steps(
    capture: evidence.Capture, stream_path: Path | str
) -> evidence.Capture:
    """A reader, writer or reviewer that used up its steps is the model's own result,
    no summary, draft or findings, as in the command. It is not rerun. Who served it
    still counts."""
    if _result_event(stream_path).get("subtype") != "error_max_turns":
        return capture
    keep = [r for r in capture.reasons if not r.startswith(("I8: exit", "A3:"))]
    rules = [reason.split(":")[0] for reason in keep]
    capture.row["outcome"] = "ok"
    # served by another model is still our fault to rerun
    retry = bool(rules) and capture.row.get("status") in evidence.INFRA_STATUSES
    return evidence.Capture(capture.row, not rules, rules, keep, retry)


# a model refused for a rate limit or for lack of money or quota, as the proxy logs it;
# the proxy also writes ``kind=usage`` for a busy or broken provider, which is not one
_QUOTA_LOG = re.compile(
    r"next model \((?:429|402|403) |prepaid balance empty|status=429 kind="
)
_QUOTA_REPLY = re.compile(r"rate.?limit|quota|usage limit|out of credits", re.I)


def quota_hit(stream_path: Path | str, log_path: Path | str) -> bool:
    """True when the call met a rate limit or a used-up quota. Such a model is asked no
    more in this step (coordinator, 2026-12-24)."""
    try:
        log = Path(log_path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        log = ""
    event = _result_event(stream_path)
    refused = event.get("is_error") and (
        event.get("api_error_status") == 429
        or _QUOTA_REPLY.search(str(event.get("result")))
    )
    return bool(_QUOTA_LOG.search(log) or refused)


# ---- what a reviewer found (design 2) -----------------------------------------


def review_facts(reply: str, key: Mapping[str, Any], draft: str) -> dict[str, Any]:
    """Which key facts the draft lacks a review ``named`` in a claim, and which it
    only pointed at by line (``line_only``). A claim is all the reviser sees, so text
    around the findings does not count."""
    missing = [f for f in key["key_facts"] if f["marker"] not in draft]
    block = re.search(r"```findings-v2\n(.*?)```", reply, re.S)
    findings = []
    for line in block.group(1).split("\n") if block else ():
        try:
            finding = json.loads(line)
        except ValueError:
            continue
        if isinstance(finding, dict):
            findings.append(finding)
    claims = " ".join(str(f.get("claim", "")) for f in findings)
    named = {f["marker"] for f in missing if f["marker"] in claims}
    lines: set[int] = {int(n) for n in re.findall(r"\bL(\d+)\b", claims)}
    for finding in findings:
        refs, cites = finding.get("refs"), finding.get("citations")
        for ref in refs if isinstance(refs, list) else ():
            if found := re.match(r"\d+", str(ref)):
                lines.add(int(found.group()))
        for cite in cites if isinstance(cites, list) else ():
            first, last = (
                (cite.get("line_start"), cite.get("line_end"))
                if isinstance(cite, dict) and cite.get("path") == "frozen.jsonl"
                else (None, None)
            )
            # a wide range points at no line in particular
            if (
                isinstance(first, int)
                and isinstance(last, int)
                and 0 <= last - first <= 3
            ):
                lines.update(range(first, last + 1))
    only = {f["marker"] for f in missing if f["ln"] in lines} - named
    return {
        "missing": sorted(f["marker"] for f in missing),
        "named": sorted(named),
        "line_only": sorted(only),
        "has_findings_block": bool(block),
    }


def call_rules(row: Mapping[str, Any]) -> list[str]:
    """The INVALID rules one call row breaks; empty when the call counts."""
    served = evidence.normalize(row["served_model"])
    seconds = row["seconds"]
    broken = {
        "I1": row["status"] in evidence.INFRA_STATUSES,
        "I2": row["proof"] != "gateway",
        "I3": served is not None
        and served != evidence.normalize(row["requested_model"])
        and (row["requested_model"], row["served_model"]) not in SERVED_AS,
        "I8": row["outcome"] in ("timeout", "exit-nonzero")
        or (seconds is not None and seconds >= evidence.TIMEOUT_S),
        "H1": row["role"] == "judge" and row["outcome"] == "incomplete",
        "H2": row["outcome"] == "leak",
    }
    return [rule for rule, hit in broken.items() if hit]


def unservable(rows: Iterable[Mapping[str, Any]]) -> list[str]:
    """Requested models with more than 20% INVALID calls. They are reported and
    never replaced."""
    total: Counter = Counter()
    bad: Counter = Counter()
    for row in rows:
        model = evidence.normalize(row["requested_model"])
        total[model] += 1
        bad[model] += bool(call_rules(row))
    return sorted(m for m in total if bad[m] * 100 > total[m] * UNSERVABLE_PERCENT)


def independence(rows: list[dict[str, Any]], arm: Mapping[str, Any]) -> list[str]:
    """Rule I4 over the seat rows of one panel call: two seats served by one model.
    Waived only for an arm marked ``same_model_by_design: true``."""
    if arm.get("same_model_by_design") is True:
        return []
    return evidence.panel_independence(rows)
