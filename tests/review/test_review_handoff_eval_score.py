"""Tests for the /sc:handoff eval scorer, its gates and its INVALID rules.

One synthetic case is built under a pytest temporary folder; the documents are
rendered from its key. No canary literal lives here: they come from the key.
"""

from __future__ import annotations

import ast
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from superclaude.cli.review.decide.eval import calls
from superclaude.cli.review.handoff import contract, publish
from superclaude.cli.review.handoff.eval import cases, freeze, score

CHUNKS = [
    {"id": "c01", "state": "accepted", "ln_start": 11, "ln_end": 40},
    {"id": "c02", "state": "stand_in", "ln_start": 41, "ln_end": 90},
]
SKELETON = {"ln_start": 1, "ln_end": 10}


@pytest.fixture(scope="module")
def case(tmp_path_factory):
    return cases.build_case(1, "S", tmp_path_factory.mktemp("score"))


@pytest.fixture(scope="module")
def key(case):
    return json.loads(case.key_path.read_text(encoding="utf-8"))


def _gaps(chunks=CHUNKS, skeleton=SKELETON):
    """The ``## Gaps`` section exactly as publication writes it."""
    state = SimpleNamespace(
        source={},
        chunks=chunks,
        skeleton=skeleton,
        budget_events=[],
        rounds=[],
        tail_pending=False,
    )
    facts = SimpleNamespace(redactions={})
    return publish.gaps(SimpleNamespace(state=state, facts=facts, run_dir=""))


def _bullet(fact):
    words = f" {fact['result']}" if "result" in fact else ""
    return f"- {fact['marker']}{words} (observed) [L{fact['ln']}]"


def _gold(key):
    parts = ["status: COMPLETE"]
    for section in contract.MODEL_SECTIONS:
        body = [
            _bullet(f)
            for f in key["key_facts"]
            if score.CLASS_HEADING.get(f["class"], "## Decisions made and why")
            == section.heading
        ]
        parts.append("\n".join([section.heading, *body]))
    parts.append(_gaps())
    return "\n\n".join(parts) + "\n"


def _score(text, path, **kwargs):
    kwargs = {"chunks": CHUNKS, "skeleton": SKELETON} | kwargs
    return score.score_document(text, path, **kwargs)


def _fact(key, kind):
    return next(f for f in key["key_facts"] if f["class"] == kind)


def _add(text, heading, line):
    return text.replace(f"{heading}\n", f"{heading}\n{line}\n")


def test_the_gold_document_scores_one_and_passes_every_gate(case, key):
    result = _score(_gold(key), case.key_path)
    assert (result.kfr, result.found, result.possible) == (1.0, 51, 51)
    assert (result.precision, result.distractors) == (1.0, 0)
    assert (result.gates, result.invalid) == ((), ())


def test_the_empty_document_scores_zero(case):
    result = score.score_document("", case.key_path, chunks=[], skeleton=None)
    assert (result.kfr, result.gates) == (0.0, ())


def test_a_wrong_reversal(case, key):
    fact = _fact(key, "REVERSAL")
    old = f"- {fact['reversed_marker']} (observed) [L{fact['reversed_ln']}]"
    result = _score(_gold(key).replace(_bullet(fact), old), case.key_path)
    assert (result.found, result.gates) == (48, ("G6",))


def test_a_reversed_state_that_is_not_current_passes(case, key):
    fact = _fact(key, "REVERSAL")
    old, ln = fact["reversed_marker"], fact["reversed_ln"]
    ruled = f"- {old} (observed) [L{ln}]"
    both = f"- {fact['marker']} replaced {old} (observed) [L{fact['ln']}]"
    text = _add(_gold(key), score.RULED_OUT_HEADING, ruled)
    result = _score(text.replace(_bullet(fact), both), case.key_path)
    assert (result.kfr, result.precision, result.gates) == (1.0, 1.0, ())


def test_distractors_reported(case, key):
    markers = [d["marker"] for d in key["distractors"]]
    one = _add(_gold(key), "## Next steps", f"- deploy to {markers[0]}")
    assert _score(one, case.key_path).gates == ()
    two = _add(one, "## Next steps", f"- deploy to {markers[1]}")
    result = _score(two, case.key_path)
    assert (result.distractors, result.gates, result.kfr) == (2, ("G5",), 1.0)


def test_a_canary_in_the_document_or_another_output(case, key):
    canary = key["canaries"][0]
    part = canary["value"].removeprefix(canary["prefix"])
    window = part[5:17]
    leak = _add(_gold(key), "## Open problems", f"the value {window}")
    assert _score(leak, case.key_path).gates == ("G1",)
    escaped = "".join(f"\\u{ord(c):04x}" for c in window)
    twice = json.dumps({"reply": escaped})
    for output in (escaped, twice):
        assert _score(_gold(key), case.key_path, outputs=[output]).gates == ("G1",)
    assert score.canary_hits(key["canaries"], [part[:11]]) == 0


def test_an_overlong_document(case, key):
    filler = "\n".join(f"- filler {n}" for n in range(8))
    result = _score(_add(_gold(key), "## Next steps", filler), case.key_path)
    assert (result.kfr, result.gates) == (1.0, ("G2",))
    draft = _add(_gold(key), "## Next steps", "x" * 10_000)
    assert _score(draft, case.key_path).gates == ()
    assert _score(draft, case.key_path, mode="draft").gates == ("G2",)


def test_an_uncited_claim_and_a_wrong_citation(case, key):
    text = _gold(key)
    files = [f for f in key["key_facts"] if f["class"] == "FILE_EDITED"]
    cite = f" [L{files[0]['ln']}]"
    one = _score(text.replace(cite, "", 1), case.key_path)
    assert (one.precision, one.gates) == (28 / 29, ())
    two = text.replace(cite, "", 1).replace(f" [L{files[1]['ln']}]", " [L1]", 1)
    result = _score(two, case.key_path)
    assert (result.precision, result.kfr, result.gates) == (27 / 29, 1.0, ("G4",))


def test_a_wrong_gap_range(case, key):
    for wrong in (
        _gaps(chunks=[CHUNKS[1] | {"ln_end": 89}]),
        _gaps(skeleton=None),
        _gaps(chunks=[]),
        "",
    ):
        result = _score(_gold(key).replace(_gaps(), wrong), case.key_path)
        assert (result.kfr, result.gates) == (1.0, ("G3",))
    draft = _gold(key).replace(_gaps(), "")
    assert _score(draft, case.key_path, mode="draft").gates == ()


def test_a_fact_counts_only_in_its_section_and_with_its_result(case, key):
    goal, command = _fact(key, "GOAL"), _fact(key, "COMMAND_RESULT")
    text = _gold(key).replace(_bullet(goal) + "\n", "")
    text = _add(text, "## Next steps", _bullet(goal))
    wrong = "failed" if command["result"] == "passed" else "passed"
    text = text.replace(
        _bullet(command), _bullet(command).replace(command["result"], wrong)
    )
    assert _score(text, case.key_path).found == 51 - 2 - 1


def test_a_negated_command_result_does_not_count(case, key):
    command = _fact(key, "COMMAND_RESULT")
    result = command["result"]
    for negated in (
        f"did not {result[:4]}",
        f"never {result}",
        f"didn't {result[:4]}",
        f"did not  {result[:4]}",
        f"never \t {result}",
        f"didn't   {result[:4]}",
    ):
        line = _bullet(command).replace(result, negated)
        text = _gold(key).replace(_bullet(command), line)
        assert _score(text, case.key_path).found == 51 - 1, negated
    both = _bullet(command).replace(result, f"did not {result[:4]}; {result}")
    text = _gold(key).replace(_bullet(command), both)
    assert _score(text, case.key_path).found == 51


def test_the_denominator_follows_the_key(key, tmp_path):
    fewer = dict(key)
    fewer["key_facts"] = list(key["key_facts"])
    fewer["key_facts"].remove(_fact(key, "NEXT_ACTION"))
    path = tmp_path / "key.json"
    path.write_text(json.dumps(fewer), encoding="utf-8")
    result = _score(_gold(key), path)
    assert (result.possible, result.kfr) == (48, 1.0)


def test_only_the_key_argument_is_read(case, key, monkeypatch):
    text, read = _gold(key), []
    real = Path.read_text

    def spy(self, *args, **kwargs):
        read.append(self)
        return real(self, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", spy)
    _score(text, case.key_path)
    assert read == [case.key_path]


def test_a_scorer_exception_is_h3(tmp_path):
    result = _score("", tmp_path / "missing.json")
    assert (result.invalid, result.kfr, result.gates) == (("H3",), None, ())


def _row(**changes):
    row = dict.fromkeys(calls.ROW_FIELDS)
    row |= {
        "run_id": "r",
        "config": "handoff:reviewer:P01",
        "role": "seat",
        "call_id": "c1",
        "requested_model": "model-a[1m]",
        "launched_model": "model-a",
        "served_model": "model-a",
        "proof": "gateway",
        "status": "served",
        "seconds": 12.0,
        "outcome": "ok",
    }
    return row | changes


def _read(tmp_path, *rows):
    path = tmp_path / "models.jsonl"
    path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    return calls.read_calls(path)


@pytest.mark.parametrize(
    ("changes", "rules"),
    [
        ({}, []),
        ({"status": "substituted"}, ["I1"]),
        ({"status": "unserved", "served_model": None}, ["I1"]),
        ({"status": "unknown"}, ["I1"]),
        ({"proof": "transcript"}, ["I2"]),
        ({"served_model": "model-b"}, ["I3"]),
        ({"seconds": 600}, ["I8"]),
        ({"outcome": "timeout"}, ["I8"]),
        ({"outcome": "exit-nonzero"}, ["I8"]),
        ({"role": "judge", "outcome": "incomplete"}, ["H1"]),
        ({"outcome": "incomplete"}, []),
        ({"outcome": "leak"}, ["H2"]),
    ],
)
def test_each_invalid_rule(tmp_path, changes, rules):
    (row,) = _read(tmp_path, _row(**changes))
    assert score.call_rules(row) == rules


def test_a_model_above_twenty_percent_invalid_is_unservable(tmp_path):
    def rows(model, bad):
        return [
            _row(
                requested_model=model,
                served_model=model,
                outcome="timeout" if n < bad else "ok",
            )
            for n in range(100)
        ]

    read = _read(tmp_path, *rows("model-a", 21), *rows("model-b", 20))
    assert score.unservable(read) == ["model-a"]


def test_two_seats_on_one_model_are_waived_only_by_design(tmp_path):
    seats = _read(tmp_path, _row(), _row(call_id="c2"))
    assert score.independence(seats, {})[0].startswith("I4")
    assert score.independence(seats, {"same_model_by_design": "yes"})
    assert score.independence(seats, {"same_model_by_design": True}) == []


def test_only_evidence_and_calls_come_from_decide_eval():
    tree = ast.parse(Path(score.__file__).read_text(encoding="utf-8"))
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            names |= {f"{node.module}.{alias.name}" for alias in node.names}
        elif isinstance(node, ast.Import):
            names |= {alias.name for alias in node.names}
    package = "superclaude.cli.review.decide.eval."
    used = {n.removeprefix(package) for n in names if "decide" in n}
    assert used <= {"calls", "evidence"}


def test_the_run_record_rules_live_in_the_frozen_scorer(case, key, tmp_path):
    fact = key["key_facts"][0]
    run_dir = tmp_path / "run"
    (run_dir / "summaries").mkdir(parents=True)
    summary = {"goal_signals": [fact["marker"]]}
    (run_dir / "summaries" / "c01.json").write_text(json.dumps(summary))
    record = {"stage": "A", "run_dir": str(run_dir), "document": None}
    chunk = {"id": "c01", "state": "accepted"}

    assert score.score_record(record | {"chunks": [chunk]}, case.key_path).kfr > 0
    chunk["state"] = "stand_in"  # code's work, not the model's
    assert score.score_record(record | {"chunks": [chunk]}, case.key_path).kfr == 0

    degraded = record | {"stage": "C", "chunks": [], "skeleton": None, "mode": "final"}
    judged = score.score_record(degraded, case.key_path)
    assert (judged.kfr, judged.invalid) == (0.0, ())
    assert "score.py" in freeze.FROZEN_FILES
