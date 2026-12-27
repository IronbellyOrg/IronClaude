"""Failure reporting, engine paths and the reflexion memory file (issue 1776)."""

import json
import os
import stat

import pytest

from superclaude.execution import intelligent_execute, reflection, self_correction
from superclaude.execution.reflection import ReflectionEngine
from superclaude.execution.self_correction import RootCause, SelfCorrectionEngine

CONTEXT = {"current_branch": "b", "git_status": "clean"}
TASK = "Create the parser function in parser.py"


def _memory(repo):
    return repo / "docs" / "memory" / "reflexion.json"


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
    _memory(tmp_path).write_text(damaged)

    _learn(engine)

    kept = list(_memory(tmp_path).parent.glob("reflexion.json.damaged-*"))
    assert [path.read_text() for path in kept] == [damaged]
    assert len(json.loads(_memory(tmp_path).read_text())["mistakes"]) == 1


def test_memory_that_replaces_a_damaged_one_keeps_its_permissions(tmp_path):
    engine = SelfCorrectionEngine(tmp_path)
    _memory(tmp_path).write_text("{not json")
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
            SelfCorrectionEngine(tmp_path)
    finally:
        os.umask(previous)

    assert stat.S_IMODE(_memory(tmp_path).stat().st_mode) == 0o640


def test_two_damaged_files_are_both_kept(tmp_path):
    engine = SelfCorrectionEngine(tmp_path)
    for damaged in ("first {", "second {"):
        _memory(tmp_path).write_text(damaged)
        _learn(engine)

    kept = _memory(tmp_path).parent.glob("reflexion.json.damaged-*")
    assert sorted(path.read_text() for path in kept) == ["first {", "second {"]


def test_memory_without_prevention_rules_is_not_damaged(tmp_path):
    engine = SelfCorrectionEngine(tmp_path)
    _memory(tmp_path).write_text('{"mistakes": []}')

    _learn(engine)

    assert not list(_memory(tmp_path).parent.glob("*.damaged-*"))
    assert json.loads(_memory(tmp_path).read_text())["prevention_rules"] == ["rule"]


def test_write_is_atomic_and_keeps_permissions(tmp_path, monkeypatch):
    engine = SelfCorrectionEngine(tmp_path)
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
