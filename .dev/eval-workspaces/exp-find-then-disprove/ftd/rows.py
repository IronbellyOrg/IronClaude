"""The repeat rows of both review methods (SPEC.md section 4).

A row holds short findings and the call entries the repeat used. The claim and fix texts are
kept apart in the private folder, without the safety tag that only the two-step review asks for.
The case, the prompts and the word list are given as loaded data; no file of theirs is read here.
"""

import hashlib
import json
import re
from pathlib import Path
from typing import NamedTuple

from . import (
    arm_a_prompt,
    calls,
    catch,
    disprove,
    find_prompt,
    grade,
    numbered_diff,
    protect,
    reply,
)

_MARKS = r"[*`_]*"
_GAP = r"[*`_\s]*"  # spaces and marks in any order
# the value is a whole word: `safety: no_timeout` and `safety: no-lock` are ordinary text
_TAG = re.compile(rf"{_MARKS}safety{_GAP}[=:]{_GAP}(?:yes|no|y|n)(?![A-Za-z0-9]|[_-]+[A-Za-z0-9]){_MARKS}", re.I)


def renumber(findings):
    """The findings in their order; a later one of an id already used gets the lowest free number of that group."""
    used, taken, out = {f["id"] for f in findings}, set(), []
    for finding in findings:
        fid = finding["id"]
        if fid in taken:
            group, number = fid.split(".")[0], 1
            while f"{group}.{number}" in used:
                number += 1
            fid = f"{group}.{number}"
            used.add(fid)
            finding = {**finding, "id": fid}
        taken.add(fid)
        out.append(finding)
    return out


def _untagged(text):
    return " ".join(_TAG.sub(" ", text or "").split())


def private_text(finding):
    """The claim, place and proposed fix that the private file keeps of one finding record."""
    return {"claim": _untagged(finding["text"]), "place": disprove._place(finding), "fix": _untagged(finding["fix"])}


def short_finding(finding, graded, signals, outcome, files):
    """The short form of a finding record that a row holds; `files` are the line sets of the change."""
    kept = private_text(finding)
    claim = f"{kept['claim']}\n{kept['place']}".encode("utf-8", errors="replace")
    return {
        "id": finding["id"],
        "claim_sha256": hashlib.sha256(claim).hexdigest(),
        "file": finding["file"],
        "line": finding["line"],
        "grade": graded,
        "protected": bool(signals),
        "find_tag": finding.get("safety_tag") is True,
        "cites_added_line": grade._touches(files, finding["file"], finding["line"], "added"),
        "outcome": outcome,
    }


def split_calls(step):
    """(listed, discarded) call entries of a `calls.StepResult`.

    Each ask lists its last attempt, unless the ask was lost to a fault from outside the arm.
    """
    last = {}
    for entry in step.calls:
        last[entry["ask"]] = entry  # attempts of an ask stand in their order
    if step.reason is not None and calls.REASONS[step.reason] == "outside" and last:
        del last[max(last)]
    listed = list(last.values())
    return listed, [entry for entry in step.calls if entry not in listed]


def invalid_tokens(discarded):
    """The sum of the counters of the discarded attempts, or None when one counter of one of them is unknown."""
    counters = [value for entry in discarded for value in entry["tokens"].values()]
    return None if None in counters else sum(counters)


class Case(NamedTuple):
    record: dict  # the case-list record
    task: str  # the text of task.md
    diff: str  # the text of change.diff


class Study(NamedTuple):
    supervisor: object  # an acquired `Supervisor` whose deps went through `calls.call_deps`
    private: object  # the study's private folder
    prompts: dict  # "arm_a", "find" and "disprove": the template texts
    words: str  # the text of the word list
    model: str
    effort: str
    study: str
    root_hash: str
    scored: bool


def _step(study, case, arm, repeat, name, prompt, reader, seen):
    return calls.run_step(
        study.supervisor, reader=reader, seen=seen, private=study.private, case=case.record["id"], arm=arm,
        repeat=repeat, step=name, prompt=prompt, model=study.model, effort=study.effort,
    )


def _started(study, case, arm, repeat, name):
    """When the repeat's first unit started: the same text however often the row is built."""
    unit = Path(study.private) / "runs" / arm / case.record["id"] / f"r{repeat}" / f"{name}-1"
    return json.loads((unit / "eval" / "timing.json").read_text(encoding="utf-8"))["started_at"]


def _places(case):
    return case.record.get("defect", {}).get("places", [])


def _row(study, case, arm, repeat, first, steps, findings, results):
    """(row, reply identifiers) from the steps run and `results`, None for a failed repeat."""
    listed, discarded = [], []
    for step in steps:
        kept, dropped = split_calls(step)
        listed += kept
        discarded += dropped
    last = steps[-1]
    status = {"state": "valid"} if results else {"state": "failed", "reason": last.reason, "class": last.failure}
    row = {
        "format": "ftd-repeat-row/1", "study": study.study, "root_hash": study.root_hash, "scored": study.scored,
        "case": case.record["id"], "arm": arm, "repeat": repeat, "status": status,
        **(results or dict.fromkeys(("outcome", "blocked", "place_match"))),
        "started": _started(study, case, arm, repeat, first), "calls": listed,
        "invalid_attempt_tokens": invalid_tokens(discarded), "findings": findings,
    }
    return row, {entry["reply_id"] for step in steps for entry in step.calls} - {None}


def _save(study, case, arm, repeat, records):
    """The claim, place and fix of every finding of a row; no file for a row without findings."""
    if not records:
        return
    path = Path(study.private) / "findings" / f"{case.record['id']}-{arm}-r{repeat}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    text = {record["id"]: private_text(record) for record in records}
    path.write_text(json.dumps(text, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def _results(case, outcome, blocking):
    return {"outcome": outcome, "blocked": outcome == "blocks", "place_match": catch.place_match(blocking, _places(case))}


def review_row(study, case, repeat, seen):
    """(row, identifiers) of one repeat of today's review; `seen` holds those of the calls made before it."""
    brief, constraints = arm_a_prompt.split_task(case.task)
    shown, files = numbered_diff.render(case.diff)
    prompt = arm_a_prompt.fill(study.prompts["arm_a"], brief, constraints, case.record["start_snapshot"], shown)
    step = _step(study, case, "A", repeat, "review", prompt, reply.parse_review, seen)
    records, findings, results = [], [], None
    if step.reason is None:
        records = renumber(step.parsed.findings)
        graded = grade.grade_review(records, step.parsed.marks, case.task, files)
        findings = [short_finding(record, how, [], None, files) for record, how in zip(records, graded.grades)]
        results = _results(case, graded.outcome, catch.blocking(findings, "A"))
    _save(study, case, "A", repeat, records)
    return _row(study, case, "A", repeat, "review", [step], findings, results)


def disprove_row(study, case, repeat, seen):
    """(row, identifiers) of one repeat of find, then disprove; `seen` as in `review_row`."""
    brief, constraints = arm_a_prompt.split_task(case.task)
    shown, files = numbered_diff.render(case.diff)
    criteria = brief[brief.index("Acceptance criteria:") :]
    words = protect.load_words(study.words)
    prompt = find_prompt.fill(study.prompts["find"], brief, constraints, shown)
    steps = [_step(study, case, "B", repeat, "find", prompt, reply.parse_find, seen)]
    records, rulings = [], {}
    if steps[0].reason is None:
        records = renumber(steps[0].parsed.findings)
        sent = [record for record in records if not protect.signals(record, words)]
        prompt = disprove.build_prompt(study.prompts["disprove"], sent, case.diff, criteria, words)
        if prompt is not None:
            ids = [record["id"] for record in sent]
            known = set(seen) | {entry["reply_id"] for entry in steps[0].calls}
            steps.append(_step(
                study, case, "B", repeat, "disprove", prompt, lambda text: reply.parse_disprove(text, ids), known
            ))
            if steps[1].reason is None:
                rulings = disprove.check_rulings(steps[1].parsed.findings, sent, case.diff, criteria)
    grades = grade.grade_review(records, [], case.task, files).grades
    results = None
    if steps[-1].reason is None:
        judged = disprove.outcome(records, rulings, case.task, files, words)
        today = disprove.b_today(records, rulings, case.task, files)
        findings = [
            short_finding(record, how, record["signals"], record["disprove_outcome"], files)
            for record, how in zip(judged.findings, grades)
        ]
        results = _results(case, judged.outcome, catch.blocking(findings, "B"))
        results["b_today"] = {
            "blocked": today.outcome == "blocks",
            "place_match": catch.place_match(catch.blocking(findings, "B-today"), _places(case)),
        }
    else:  # a failed disprove step keeps the findings: the protected ones still have to be labelled
        findings = [
            short_finding(record, how, protect.signals(record, words), None, files)
            for record, how in zip(records, grades)
        ]
    _save(study, case, "B", repeat, records)
    row, ids = _row(study, case, "B", repeat, "find", steps, findings, results)
    row.setdefault("b_today", {"blocked": None, "place_match": None})
    return row, ids
