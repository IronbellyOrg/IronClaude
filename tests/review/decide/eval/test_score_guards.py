"""Tests for the score-time guards (Task 9, RV-10): score once, no open calls, matching
freeze_root, a run-state file. Fake run-state and verdict files, synthetic studies only."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent / "fixtures"))

import synthetic_study as syn  # noqa: E402

from superclaude.cli.review.decide.eval import calls, cases, leak, score  # noqa: E402

NOW = "2026-02-02T00:00:00Z"
ARM = "v0-t1b"


def run_score(root: Path, manifest: str = syn.FREEZE_ROOT, **over):
    kw = {
        "calibration_passed": True,
        "isolation_ok": True,
        "plan": syn.PLAN,
        "now": NOW,
    }
    kw.update(over)
    return score.score_study(root, manifest, **kw)


def study(tmp_path: Path, **kw) -> Path:
    kw.setdefault("verdicts", {(1, "o1-vs-o3"): syn.agree("o1")})
    return syn.make_study(tmp_path / "study", n_cases=2, arms=(ARM,), picks={}, **kw)


def open_entry(call_id="p1", state="pending", attempt=1, unit="seat-9"):
    return {
        "call_id": call_id,
        "arm_id": ARM,
        "case_id": "c01",
        "repeat": 1,
        "unit": unit,
        "attempt": attempt,
        "state": state,
        "updated_at": syn.T0,
    }


@pytest.fixture
def no_key_reads(monkeypatch):
    """Fail if anything opens a key file: the guards must refuse before that."""

    def boom(*_a, **_k):
        raise AssertionError("a key file was opened before the guards passed")

    monkeypatch.setattr(leak, "load_study_keys", boom)
    monkeypatch.setattr(cases, "load_key", boom)


def refused(root: Path, capsys, code: str, **kw) -> None:
    with pytest.raises(SystemExit) as err:
        run_score(root, **kw)
    assert err.value.code == 1  # eval subcommands exit 0, 1 or 2 only
    assert code in capsys.readouterr().err
    assert not (root / "scores").exists()  # nothing was written


# ---------------------------------------------------------------- scored once


def test_a_second_score_exits_one_already_scored_and_changes_nothing(tmp_path, capsys):
    root = study(tmp_path)
    run_score(root)
    before = {p.name: p.read_bytes() for p in (root / "scores").iterdir()}
    with pytest.raises(SystemExit) as err:
        run_score(root, now="2030-01-01T00:00:00Z")
    assert err.value.code == 1 and "E-ALREADY-SCORED" in capsys.readouterr().err
    assert {p.name: p.read_bytes() for p in (root / "scores").iterdir()} == before


@pytest.mark.parametrize(
    "leftover",
    [
        "scores.json",
        "scores-private.json",
        "pilot-scores.json",
        "pilot-scores-private.json",
    ],
)
def test_any_earlier_scores_file_blocks_scoring(tmp_path, capsys, leftover):
    root = study(tmp_path)
    (root / "scores").mkdir()
    (root / "scores" / leftover).write_text("{}", encoding="utf-8")
    with pytest.raises(SystemExit) as err:
        run_score(root)
    assert err.value.code == 1 and "E-ALREADY-SCORED" in capsys.readouterr().err


def test_a_scores_file_in_the_public_dir_blocks_scoring_too(tmp_path, capsys):
    root = study(tmp_path)
    committed = tmp_path / "committed"
    (committed / "scores").mkdir(parents=True)
    (committed / "scores" / "scores.json").write_text("{}", encoding="utf-8")
    with pytest.raises(SystemExit):
        run_score(root, public_dir=committed)
    assert "E-ALREADY-SCORED" in capsys.readouterr().err


def test_assert_not_scored_passes_on_a_fresh_study(tmp_path):
    score.assert_not_scored(study(tmp_path))  # returns normally


# ---------------------------------------------------------------- pending and running calls


@pytest.mark.parametrize("state", ["pending", "running"])
def test_a_pending_or_running_call_blocks_scoring_before_any_key_is_opened(
    tmp_path, capsys, no_key_reads, state
):
    root = study(tmp_path, extra_state=[open_entry(state=state)])
    refused(root, capsys, "E-CALLS-OPEN")


def test_an_interrupted_call_blocks_scoring(tmp_path, capsys, no_key_reads):
    root = study(
        tmp_path, extra_state=[open_entry(state="interrupted", unit="v0", attempt=2)]
    )
    refused(root, capsys, "E-CALLS-OPEN")


def test_a_retry_that_completed_clears_an_interrupted_attempt(tmp_path):
    root = study(
        tmp_path,
        cell_options={(ARM, 1, 1): {"state": "interrupted"}},
        extra_state=[
            open_entry(call_id="retry", state="complete-valid", attempt=2, unit="v0")
        ],
    )
    assert (
        run_score(root)["n"] == 2
    )  # scored; the retry has no evidence row, so that repeat is not valid


def test_a_call_that_finished_invalid_does_not_block(tmp_path):
    root = study(tmp_path, cell_options={(ARM, 1, 1): {"state": "complete-invalid"}})
    assert (
        run_score(root)["arms"][0]["valid_cases"] == 2
    )  # two valid repeats remain in case c01


def test_a_missing_run_state_file_is_refused(tmp_path, capsys, no_key_reads):
    root = study(tmp_path)
    (root / calls.RUN_STATE_FILE).unlink()
    refused(root, capsys, "E-NO-RUN-STATE")


def test_an_invalid_run_state_file_is_refused(tmp_path, capsys, no_key_reads):
    root = study(tmp_path)
    (root / calls.RUN_STATE_FILE).write_text(
        json.dumps({"schema": "wrong/1", "calls": []}), encoding="utf-8"
    )
    refused(root, capsys, "E-RUN-STATE")


def test_assert_no_open_calls_returns_the_state_when_nothing_is_open(tmp_path):
    state = score.assert_no_open_calls(study(tmp_path), syn.FREEZE_ROOT)
    assert state["freeze_root"] == syn.FREEZE_ROOT and len(state["calls"]) == 6


# ---------------------------------------------------------------- freeze_root


def rewrite(path: Path, **changes) -> None:
    obj = json.loads(path.read_text(encoding="utf-8"))
    obj.update(changes)
    path.write_text(json.dumps(obj), encoding="utf-8")


def test_a_manifest_with_another_freeze_root_is_refused(tmp_path, capsys, no_key_reads):
    refused(study(tmp_path), capsys, "E-FREEZE-ROOT", manifest="some-other-root")


def test_a_run_state_file_with_another_freeze_root_is_refused(
    tmp_path, capsys, no_key_reads
):
    root = study(tmp_path)
    rewrite(root / calls.RUN_STATE_FILE, freeze_root="stale-root")
    refused(root, capsys, "E-FREEZE-ROOT")


def test_a_completion_record_with_another_freeze_root_is_refused(
    tmp_path, capsys, no_key_reads
):
    root = study(tmp_path)
    rewrite(
        root / "runs" / ARM / "c02" / "run-3" / "eval" / "complete.json",
        freeze_root="stale-root",
    )
    refused(root, capsys, "E-FREEZE-ROOT")


def test_a_verdict_file_with_another_freeze_root_is_refused(
    tmp_path, capsys, no_key_reads
):
    root = study(tmp_path)
    rewrite(
        root / "judgments" / "c01" / "o1-vs-o3" / "J2-2" / "verdict.json",
        freeze_root="stale-root",
    )
    refused(root, capsys, "E-FREEZE-ROOT")


def test_a_seat_completion_record_is_checked_too(tmp_path, capsys, no_key_reads):
    root = study(tmp_path)
    seat = (
        root / "runs" / ARM / "c01" / "run-1" / "seats" / "1" / "eval" / "complete.json"
    )
    syn.write_json(seat, {"freeze_root": "stale-root"})
    refused(root, capsys, "E-FREEZE-ROOT")


@pytest.mark.parametrize("content", ['{"complete": true}', "not json", "[]"])
def test_a_record_without_a_freeze_root_is_refused(
    tmp_path, capsys, no_key_reads, content
):
    root = study(tmp_path)
    (root / "runs" / ARM / "c01" / "run-1" / "eval" / "complete.json").write_text(
        content, encoding="utf-8"
    )
    refused(root, capsys, "E-FREEZE-ROOT")


def test_check_freeze_roots_passes_when_every_file_matches(tmp_path):
    score.check_freeze_roots(study(tmp_path), syn.FREEZE_ROOT)  # returns normally


# ---------------------------------------------------------------- other refusals, and the happy path


def test_a_study_inside_a_git_checkout_is_refused(tmp_path, capsys, no_key_reads):
    repo = tmp_path / "repo"
    (repo / ".git").mkdir(parents=True)
    root = syn.make_study(repo / "study", n_cases=1, arms=(ARM,), picks={})
    with pytest.raises(SystemExit) as err:
        run_score(root)
    assert err.value.code == 1 and "E-PRIVATE-ROOT" in capsys.readouterr().err
    assert not (root / "scores").exists()


def test_a_study_without_study_json_is_refused(tmp_path, capsys):
    root = study(tmp_path)
    (root / "study.json").unlink()
    with pytest.raises(SystemExit) as err:
        run_score(root)
    assert err.value.code == 1 and "E-NO-STUDY" in capsys.readouterr().err


def test_cases_and_keys_that_do_not_match_are_refused(tmp_path, capsys):
    root = study(tmp_path)
    (root / "keys" / "c02.key.json").unlink()
    with pytest.raises(SystemExit) as err:
        run_score(root)
    assert err.value.code == 1 and "E-CASES" in capsys.readouterr().err


def test_a_clean_study_passes_every_guard_and_opens_the_keys_once(
    tmp_path, monkeypatch
):
    opened = []
    real = leak.load_study_keys

    def spy(path):
        opened.append(Path(path))
        return real(path)

    monkeypatch.setattr(leak, "load_study_keys", spy)
    root = study(tmp_path)
    scores = run_score(root)
    assert opened == [root] and scores["schema"] == "decide-eval-scores/2"
    assert (root / "scores" / "scores.json").is_file() and (
        root / "scores" / "scores-private.json"
    ).is_file()


def test_the_score_module_registers_its_key_openers():
    registered = set(cases.KEY_OPENERS)
    assert f"{score.__name__}.load_inputs" in registered
    assert f"{score.__name__}.score_study" in registered
    assert not registered & set(cases.MODEL_INPUT_PATH)


# ---------------------------------------------------------------- a stop between the writes


def stop_after(monkeypatch, writes: int) -> None:
    """Stop the run after the first `writes` scores files."""
    real, count = score._write_json, []

    def write(path, obj):
        if len(count) == writes:
            raise KeyboardInterrupt
        count.append(path)
        real(path, obj)

    monkeypatch.setattr(score, "_write_json", write)


def test_scoring_can_be_rerun_after_a_stop_between_the_two_writes(
    tmp_path, capsys, monkeypatch
):
    root = study(tmp_path)
    with monkeypatch.context() as patch:
        stop_after(patch, 1)
        with pytest.raises(KeyboardInterrupt):
            run_score(root)
    other = tmp_path / "other"
    (other / "scores").mkdir(parents=True)
    (other / "scores" / "scores.json").write_text("{}", encoding="utf-8")
    with pytest.raises(SystemExit):  # another public folder that already holds a score
        run_score(root, public_dir=other)
    assert (other / "scores" / "scores.json").read_text() == "{}"
    run_score(root)
    capsys.readouterr()
    with pytest.raises(SystemExit):
        run_score(root)
    assert "E-ALREADY-SCORED" in capsys.readouterr().err


def test_a_marker_left_after_both_writes_does_not_allow_a_second_score(
    tmp_path, capsys
):
    root = study(tmp_path)
    run_score(root)
    public = root / "scores" / "scores.json"
    (root / score.SCORING_MARKER).write_text(str(public), encoding="utf-8")
    with pytest.raises(SystemExit):
        run_score(root)
    with pytest.raises(SystemExit):  # nor with another public folder
        run_score(root, public_dir=tmp_path / "elsewhere")
    assert capsys.readouterr().err.count("E-ALREADY-SCORED") == 2
