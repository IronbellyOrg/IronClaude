"""Failure reporting, engine paths and the reflexion memory file (issue 1776)."""

import json
import os
import stat
from datetime import datetime, timedelta

import pytest

from superclaude.execution import intelligent_execute, reflection, self_correction
from superclaude.execution.reflection import ReflectionEngine
from superclaude.execution.self_correction import RootCause, SelfCorrectionEngine

CONTEXT = {"current_branch": "b", "git_status": "clean"}
TASK = "Create the parser function in parser.py"


def _memory(repo):
    return repo / "docs" / "memory" / "reflexion.json"


def _write_raw(repo, text):
    _memory(repo).parent.mkdir(parents=True, exist_ok=True)
    _memory(repo).write_text(text)


def _learn(engine, error="boom happened", task=TASK):
    cause = RootCause("logic", error, [error], "rule", [])
    engine.learn_and_prevent(task, {"error": error}, cause)


def test_returned_none_is_success(tmp_path):
    result = intelligent_execute(TASK, [lambda: None], CONTEXT, repo_path=tmp_path)

    assert result["status"] == "success"
    assert result["failures"] == 0


def test_raised_error_reaches_the_memory_file(tmp_path):
    def fail():
        raise ValueError("disk is full")

    result = intelligent_execute(TASK, [fail], CONTEXT, repo_path=tmp_path)

    assert result["status"] == "partial_failure"
    [mistake] = json.loads(_memory(tmp_path).read_text())["mistakes"]
    assert mistake["error_message"] == "disk is full"


def test_reflection_lists_the_stored_error(tmp_path):
    _learn(SelfCorrectionEngine(tmp_path))

    found = ReflectionEngine(tmp_path)._reflect_mistakes(TASK)

    assert any("boom happened" in concern for concern in found.concerns)


@pytest.mark.parametrize(
    "module, getter, cached",
    [
        (reflection, "get_reflection_engine", "_reflection_engine"),
        (self_correction, "get_self_correction_engine", "_self_correction_engine"),
    ],
)
def test_getter_follows_the_repository_path(
    tmp_path, monkeypatch, module, getter, cached
):
    monkeypatch.setattr(module, cached, None)
    get = getattr(module, getter)
    get(tmp_path / "a")

    second = get(tmp_path / "b")

    assert second.repo_path == tmp_path / "b"
    assert get() is second


@pytest.mark.parametrize("damaged", ["{not json", "[]", "{}", '{"mistakes": [1]}'])
def test_damaged_memory_is_kept_and_replaced(tmp_path, damaged):
    engine = SelfCorrectionEngine(tmp_path)
    _write_raw(tmp_path, damaged)

    _learn(engine)

    kept = list(_memory(tmp_path).parent.glob("reflexion.json.damaged-*"))
    assert [path.read_text() for path in kept] == [damaged]
    assert len(json.loads(_memory(tmp_path).read_text())["mistakes"]) == 1


def test_memory_that_replaces_a_damaged_one_keeps_its_permissions(tmp_path):
    engine = SelfCorrectionEngine(tmp_path)
    _write_raw(tmp_path, "{not json")
    _memory(tmp_path).chmod(0o600)

    _learn(engine)

    assert stat.S_IMODE(_memory(tmp_path).stat().st_mode) == 0o600


def test_new_memory_follows_the_umask_without_changing_it(tmp_path, monkeypatch):
    previous = os.umask(0o027)
    try:
        with monkeypatch.context() as patched:
            patched.setattr(
                self_correction.os, "umask", lambda mask: pytest.fail("umask changed")
            )
            _learn(SelfCorrectionEngine(tmp_path))
    finally:
        os.umask(previous)

    assert stat.S_IMODE(_memory(tmp_path).stat().st_mode) == 0o640


def test_two_damaged_files_are_both_kept(tmp_path):
    engine = SelfCorrectionEngine(tmp_path)
    for damaged in ("first {", "second {"):
        _write_raw(tmp_path, damaged)
        _learn(engine)

    kept = _memory(tmp_path).parent.glob("reflexion.json.damaged-*")
    assert sorted(path.read_text() for path in kept) == ["first {", "second {"]


def test_memory_without_prevention_rules_is_not_damaged(tmp_path):
    engine = SelfCorrectionEngine(tmp_path)
    _write_raw(tmp_path, '{"mistakes": []}')

    _learn(engine)

    assert not list(_memory(tmp_path).parent.glob("*.damaged-*"))
    assert json.loads(_memory(tmp_path).read_text())["prevention_rules"] == ["rule"]


def test_write_is_atomic_and_keeps_permissions(tmp_path, monkeypatch):
    engine = SelfCorrectionEngine(tmp_path)
    _learn(engine)
    _memory(tmp_path).chmod(0o640)
    before = _memory(tmp_path).read_text()

    def interrupted(*args):
        raise OSError("interrupted")

    with monkeypatch.context() as patched:
        patched.setattr(self_correction.os, "replace", interrupted)
        with pytest.raises(OSError):
            _learn(engine)
    assert _memory(tmp_path).read_text() == before
    assert [p.name for p in _memory(tmp_path).parent.iterdir()] == ["reflexion.json"]

    _learn(engine)
    assert stat.S_IMODE(_memory(tmp_path).stat().st_mode) == 0o640


@pytest.mark.parametrize("engine_class", [ReflectionEngine, SelfCorrectionEngine])
def test_construction_writes_nothing(tmp_path, engine_class):
    engine_class(tmp_path)

    assert list(tmp_path.iterdir()) == []


def test_readers_on_an_empty_directory_write_nothing_and_stay_quiet(tmp_path, capsys):
    engine = SelfCorrectionEngine(tmp_path)

    assert engine.get_prevention_rules() == []
    assert engine.check_against_past_mistakes(TASK) == []
    assert ReflectionEngine(tmp_path)._reflect_mistakes(TASK).score == 1.0
    engine.analyze_root_cause(TASK, {"error": "boom happened"})

    assert "Could not load reflexion memory" not in capsys.readouterr().out
    assert list(tmp_path.iterdir()) == []


def test_first_learning_creates_the_folder_and_file(tmp_path):
    _learn(SelfCorrectionEngine(tmp_path))

    assert len(json.loads(_memory(tmp_path).read_text())["mistakes"]) == 1


def test_records_are_stamped_in_utc(tmp_path):
    _learn(SelfCorrectionEngine(tmp_path))
    engine = ReflectionEngine(tmp_path)
    engine.record_reflection(TASK, engine.reflect(TASK, CONTEXT), "proceed")

    memory = json.loads(_memory(tmp_path).read_text())
    log = json.loads(_memory(tmp_path).with_name("reflection_log.json").read_text())
    stamps = [
        memory["created"],
        memory["mistakes"][0]["timestamp"],
        log["reflections"][0]["timestamp"],
    ]
    assert [datetime.fromisoformat(s).utcoffset() for s in stamps] == [timedelta(0)] * 3


def _log(repo):
    return repo / "docs" / "memory" / "reflection_log.json"


def _record(repo):
    engine = ReflectionEngine(repo)
    engine.record_reflection(TASK, engine.reflect(TASK, CONTEXT), "proceed")


def test_first_reflection_creates_the_folder_and_log(tmp_path):
    _record(tmp_path)

    assert len(json.loads(_log(tmp_path).read_text())["reflections"]) == 1


@pytest.mark.parametrize(
    "damaged", ["{not json", "[]", "{}", '{"reflections": "none"}']
)
def test_damaged_reflection_log_is_kept_and_replaced(tmp_path, capsys, damaged):
    _log(tmp_path).parent.mkdir(parents=True)
    _log(tmp_path).write_text(damaged)

    _record(tmp_path)

    kept = list(_log(tmp_path).parent.glob("reflection_log.json.damaged-*"))
    assert [path.read_text() for path in kept] == [damaged]
    assert len(json.loads(_log(tmp_path).read_text())["reflections"]) == 1
    assert "Damaged reflection log kept as" in capsys.readouterr().out


def test_log_that_replaces_a_damaged_one_keeps_its_permissions(tmp_path):
    _log(tmp_path).parent.mkdir(parents=True)
    _log(tmp_path).write_text("{not json")
    _log(tmp_path).chmod(0o600)

    _record(tmp_path)

    assert json.loads(_log(tmp_path).read_text())["reflections"]
    assert stat.S_IMODE(_log(tmp_path).stat().st_mode) == 0o600


def test_failed_reflection_write_leaves_the_earlier_log(tmp_path, monkeypatch, capsys):
    _record(tmp_path)
    before = _log(tmp_path).read_text()

    def interrupted(data, handle, **kwargs):
        handle.write("{")
        raise OSError("interrupted")

    with monkeypatch.context() as patched:
        patched.setattr(json, "dump", interrupted)
        _record(tmp_path)

    assert _log(tmp_path).read_text() == before
    assert [p.name for p in _log(tmp_path).parent.iterdir()] == ["reflection_log.json"]
    assert "Could not record reflection" in capsys.readouterr().out
