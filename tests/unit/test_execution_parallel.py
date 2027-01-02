"""Failed dependencies, task ids and timing in the parallel executor (issue 1776)."""

import importlib

import pytest

import superclaude.execution
from superclaude.execution import parallel
from superclaude.execution.parallel import ParallelExecutor, Task, TaskStatus


def _executor():
    executor = ParallelExecutor()
    executor.quiet = True
    return executor


def _fail():
    raise ValueError("boom")


def test_dependents_of_a_failed_task_are_skipped():
    called = []
    tasks = [
        Task("a", "a", _fail, []),
        Task("b", "b", lambda: called.append("b"), ["a"]),
        Task("c", "c", lambda: called.append("c"), ["b"]),
        Task("d", "d", lambda: "ran", []),
    ]
    executor = _executor()

    results = executor.execute(executor.plan(tasks))

    assert called == []
    assert results == {"a": None, "b": None, "c": None, "d": "ran"}
    for task, dependency in ((tasks[1], "a"), (tasks[2], "b")):
        assert task.status is TaskStatus.FAILED
        assert repr(dependency) in str(task.error)
        assert task.result is None


def test_second_run_does_not_inherit_the_first():
    fails = {"first"}

    def step(name):
        def run():
            if name in fails:
                raise ValueError(name)
            return name

        return run

    tasks = [
        Task("first", "first", step("first"), []),
        Task("first_child", "first_child", step("first_child"), ["first"]),
        Task("second", "second", step("second"), []),
        Task("second_child", "second_child", step("second_child"), ["second"]),
    ]
    executor = _executor()
    plan = executor.plan(tasks)
    executor.execute(plan)

    fails.clear()
    fails.add("second")
    executor.execute(plan)

    first, first_child, second, second_child = tasks
    for task in (first, first_child):
        assert task.status is TaskStatus.COMPLETED
        assert task.error is None
    for task in (second, second_child):
        assert task.status is TaskStatus.FAILED
        assert task.result is None


def test_zero_run_time_does_not_divide_by_zero(monkeypatch):
    monkeypatch.setattr(parallel.time, "time", lambda: 1.0)
    executor = _executor()

    results = executor.execute(executor.plan([Task("a", "a", lambda: 1, [])]))

    assert results == {"a": 1}


@pytest.mark.parametrize(
    "tasks, message",
    [
        ([("a", []), ("a", [])], r"Duplicate task ids: \['a'\]"),
        ([("a", ["gone"])], r"Task 'a' depends on unknown ids: \['gone'\]"),
        ([("a", ["b"]), ("b", ["a"])], "Circular dependency detected"),
    ],
)
def test_plan_names_what_is_wrong_with_the_ids(tasks, message):
    built = [Task(task_id, task_id, lambda: None, deps) for task_id, deps in tasks]

    with pytest.raises(ValueError, match=message):
        _executor().plan(built)


def test_the_package_holds_only_the_task_runner():
    assert sorted(superclaude.execution.__all__) == [
        "ExecutionPlan",
        "ParallelExecutor",
        "Task",
        "TaskStatus",
        "should_parallelize",
    ]
    for gone in ("reflection", "self_correction"):
        with pytest.raises(ModuleNotFoundError):
            importlib.import_module(f"superclaude.execution.{gone}")
