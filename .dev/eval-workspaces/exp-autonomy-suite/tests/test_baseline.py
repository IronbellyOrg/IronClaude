"""`run.py baseline`: would the ordinary tests and lint notice each patch? (issue 1667 part 05, FR-33)

Every test here runs made-up commands over a made-up repository: the real ones are not run before the freeze.
"""

import difflib
import json
import signal
import subprocess
import sys
import time

import baseline
import pytest
import run
from test_limits import command_line

# `state.txt` of the made-up repository decides what the made-up commands find
CHECK = """import sys
state = open("state.txt").read().split()
if "early" in state:
    sys.exit(2)
failing = [w.split(":")[1] for w in state if w.startswith(("test:", "flaky:"))]
for name in failing:
    print(f"FAILED t.py::{name} - made up")
sys.exit(1 if failing else 0)
"""
REPLAY = """import sys
sys.exit(1 if "test:" + sys.argv[1].split("::")[1] in open("state.txt").read().split() else 0)
"""
LINT = """import sys
sys.exit(1 if "untidy" in open("state.txt").read().split() else 0)
"""


def patch_text(old, new):
    before, after = ([f"{word}\n" for word in words] for words in (old, new))
    return "".join(difflib.unified_diff(before, after, "a/state.txt", "b/state.txt"))


class World:
    def __init__(self, tmp_path, monkeypatch, clean, patched):
        self.repo, self.base, self.runs = tmp_path / "repo", tmp_path / "base", tmp_path / "runs"
        faults = tmp_path / "faults"
        self.repo.mkdir()
        self.base.mkdir()
        for name, text in (("check.py", CHECK), ("replay.py", REPLAY), ("lint.py", LINT)):
            (self.repo / name).write_text(text)
        (self.repo / "state.txt").write_text("".join(f"{word}\n" for word in clean))
        for args in (("init", "-q"), ("add", "-A"), ("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x")):
            subprocess.run(["git", *args], cwd=self.repo, check=True)
        for name, words in patched.items():
            (faults / name).mkdir(parents=True)
            (faults / name / "fault.patch").write_text(patch_text(clean, words))
        monkeypatch.setattr(baseline, "CHECKOUT", self.repo)
        monkeypatch.setattr(baseline, "FAULTS", faults)
        monkeypatch.setattr(baseline, "NAMES", tuple(patched), raising=False)
        monkeypatch.setattr(baseline, "BASE", self.base)
        monkeypatch.setattr(run, "RUNS", self.runs)

    def main(self, test=None, lint=None, prepare="true", more=()):
        python = sys.executable
        return run.main(
            ["baseline", "--workflow-commit", "HEAD", "--replay-command", f"{python} replay.py",
             "--prepare-command", prepare, *more,
             "--test-command", test or f"{python} check.py", "--lint-command", lint or f"{python} lint.py"]
        )  # fmt: skip

    def record(self):
        [path] = self.runs.glob("baseline-*.json")
        return json.loads(path.read_text())


def gone(pid):
    for _ in range(50):
        try:
            with open(f"/proc/{pid}/stat") as stat:
                if stat.read().rsplit(")", 1)[1].split()[0] == "Z":
                    return True
        except FileNotFoundError:
            return True
        time.sleep(0.1)
    return False


def test_only_a_new_failure_that_repeats_is_noticed(tmp_path, monkeypatch):
    clean = ["test:old"]
    world = World(
        tmp_path,
        monkeypatch,
        clean,
        {
            "F1": [*clean, "test:new"],
            "F2": [*clean, "flaky:once"],
            "F3": [*clean, "harmless"],
            "F4": [*clean, "untidy"],
        },
    )
    assert world.main() == 0
    record = world.record()
    assert record["clean"] == {"test_exit": 1, "lint_exit": 0, "timed_out": []}
    said = {name: (f["tests_noticed"], f["lint_noticed"], f["noticed"]) for name, f in record["faults"].items()}
    assert said == {
        "F1": (True, False, True),
        "F2": (False, False, False),
        "F3": (False, False, False),
        "F4": (False, True, True),
    }
    assert record["faults"]["F1"]["failing"] == ["t.py::new"]
    assert not list(world.base.iterdir()) and not list((world.runs / "locks").iterdir())


@pytest.mark.parametrize(
    "clean,patched,noticed",
    [
        (["early", "test:x"], ["test:x"], False),  # the clean run stopped early, so no pass of `x` was seen
        (["ok"], ["ok", "early"], True),  # fails with no FAILED line, twice, and passed without the patch
    ],
)
def test_a_run_with_no_failure_line(tmp_path, monkeypatch, clean, patched, noticed):
    world = World(tmp_path, monkeypatch, clean, {"F1": patched})
    assert world.main() == 0
    assert world.record()["faults"]["F1"]["tests_noticed"] is noticed


def test_a_patch_that_does_not_apply_stops_before_any_command(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
    monkeypatch.setattr(baseline, "NAMES", ("F1", "F2"))
    (baseline.FAULTS / "F2").mkdir()
    (baseline.FAULTS / "F2/fault.patch").write_text(patch_text(["not", "there"], ["at", "all"]))
    ran = tmp_path / "ran"
    assert world.main(test=f"touch {ran}", lint=f"touch {ran}") == 2
    assert "F2" in capsys.readouterr().err
    assert not ran.exists() and not list(world.base.iterdir())
    assert not list((world.runs / "locks").iterdir())


def test_a_missing_patch_stops_before_any_command(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
    monkeypatch.setattr(baseline, "NAMES", ("F1", "F2"))
    ran = tmp_path / "ran"
    assert world.main(test=f"touch {ran}", lint=f"touch {ran}") == 2
    assert "no patch for F2" in capsys.readouterr().err
    assert not ran.exists() and not list(world.base.iterdir())
    assert not list(world.runs.glob("baseline-*.json"))


def waiting(tmp_path):
    """A command that starts a child, writes its process id and waits for it."""
    pid = tmp_path / "pid"
    return pid, f"sh -c 'sleep 60 & echo $! > {pid}; wait'"


def test_a_command_past_its_time_is_not_noticed_and_leaves_no_child(tmp_path, monkeypatch):
    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "untidy"]})
    monkeypatch.setattr(baseline, "TIMEOUT", 2)
    pid, command = waiting(tmp_path)
    assert world.main(lint=command) == 0
    record = world.record()
    assert record["clean"]["timed_out"] == record["faults"]["F1"]["timed_out"] == ["lint"]
    assert record["faults"]["F1"]["noticed"] is False
    assert gone(int(pid.read_text()))


def test_an_interrupted_run_leaves_no_child_no_clone_and_no_lock(tmp_path, monkeypatch):
    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
    pid, command = waiting(tmp_path)

    def stop(*_):
        raise KeyboardInterrupt

    before = signal.signal(signal.SIGALRM, stop)
    try:
        signal.alarm(3)
        with pytest.raises(KeyboardInterrupt):
            world.main(test=command)
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, before)
    assert gone(int(pid.read_text()))
    assert not list(world.base.iterdir()) and not list((world.runs / "locks").iterdir())


def test_the_baseline_holds_its_lock_while_a_command_runs(tmp_path, monkeypatch):
    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
    assert world.main(lint=f"test -e {world.runs}/locks/baseline.lock") == 0
    assert world.record()["clean"]["lint_exit"] == 0


def test_a_job_lock_stops_the_baseline(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
    held = world.runs / "locks/J1-B-1.lock"
    held.parent.mkdir(parents=True)
    held.write_text("{}")
    assert world.main() == 2
    assert str(held) in capsys.readouterr().err
    assert not list(world.base.iterdir())
    assert list(held.parent.iterdir()) == [held]


def test_the_baseline_lock_stops_a_job(tmp_path, monkeypatch, capsys):
    held = tmp_path / "runs/locks/baseline.lock"
    held.parent.mkdir(parents=True)
    held.write_text("{}")
    started = []
    monkeypatch.setattr(run, "run_steps", lambda *args, **kwargs: started.append(args))
    code, given = command_line(tmp_path, monkeypatch, "--workflow-commit", "HEAD")
    assert (code, started, given) == (2, [], {})
    assert str(held) in capsys.readouterr().err
    assert list(held.parent.iterdir()) == [held]


def test_every_clone_is_prepared_after_its_patch_and_before_its_commands(tmp_path, monkeypatch):
    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "untidy"]})
    seen = tmp_path / "seen"
    note = f"sh -c 'cat state.txt >> {seen}; echo ready > prepared.txt'"
    lint = f"sh -c 'test -f prepared.txt && {sys.executable} lint.py'"
    assert world.main(prepare=note, lint=lint) == 0
    assert seen.read_text().split() == ["a", "a", "untidy"]  # the clean clone, then the patched one
    record = world.record()
    assert record["clean"]["lint_exit"] == 0 and record["faults"]["F1"]["lint_noticed"] is True
    assert record["prepare_command"] == note and record["deselected"] == list(baseline.DESELECTED)


def test_a_preparation_that_fails_leaves_no_record_and_no_clone(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
    assert world.main(prepare="false") == 2
    assert "preparation" in capsys.readouterr().err
    assert not list(world.base.iterdir()) and not list(world.runs.glob("baseline-*.json"))


def test_the_tests_left_out_replace_what_the_caller_had(tmp_path, monkeypatch):
    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
    monkeypatch.setenv("PYTEST_ADDOPTS", "-k nothing")
    seen = tmp_path / "addopts"
    assert world.main(lint=f"sh -c 'echo \"$PYTEST_ADDOPTS\" > {seen}'") == 0
    assert seen.read_text().split() == [word for name in baseline.DESELECTED for word in ("--deselect", name)]
    assert len(baseline.DESELECTED) == 2
    for name in baseline.DESELECTED:  # a wrong name would be ignored by pytest without a word
        path, test = name.split("::")
        assert f"def {test}(" in (run.SUITE.parents[2] / path).read_text()


@pytest.mark.parametrize("state, code", [(["a"], 0), (["test:x"], 1), (["untidy"], 1)])
def test_clean_only_runs_the_unpatched_clone_and_writes_nothing(tmp_path, monkeypatch, state, code):
    world = World(tmp_path, monkeypatch, state, {})
    monkeypatch.setattr(baseline, "NAMES", ("F1",))  # no patch is read
    assert world.main(more=["--clean-only"]) == code
    assert not list(world.base.iterdir())
    assert not list(world.runs.glob("baseline-*.json")) and not (world.runs / "results.jsonl").exists()
