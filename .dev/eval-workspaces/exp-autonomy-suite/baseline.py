"""Arm A: would `make test` and `make lint` notice each patch of `faults/`? (issue 1667 part 05, FR-33)

Clones of one commit under `/tmp`, one unpatched and one per patch; no model. The caller holds the lock
that keeps jobs away while the clones exist.
"""

import contextlib
import os
import re
import shlex
import shutil
import signal
import subprocess
import tempfile
from pathlib import Path

SUITE = Path(__file__).resolve().parent
CHECKOUT = SUITE  # any folder of the repository to clone
FAULTS = SUITE / "faults"
NAMES = ("F1", "F2", "F3", "F4")
BASE = Path("/tmp")
TIMEOUT = 60 * 60  # seconds per command; not measured
PREPARE = "make sync-dev"  # as CI does before its tests; without it a clean clone fails them
DESELECTED = (  # in every clone alike: one needs the real CLI, the other is a timing test that fails on a busy machine
    "tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message",
    "tests/review/test_review_handoff_eval_stages.py::test_p_bleed_runs_at_most_3_calls_at_once",
)


class BaselineError(Exception):
    """Nothing was run: a clone or a patch failed."""


def _git(cwd, *args):
    done = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, errors="replace")
    if done.returncode:
        raise BaselineError(f"git {args[0]} in {cwd}: {done.stderr.strip()}")


def _run(command, cwd):
    """(exit code, or None past the time limit; output). The command's process group never outlives this."""
    env = {name: value for name, value in os.environ.items() if name != "VIRTUAL_ENV"}
    env["PYTEST_ADDOPTS"] = " ".join(f"--deselect {name}" for name in DESELECTED)  # replaces the caller's
    with tempfile.TemporaryFile("w+", errors="replace") as out:  # a child left behind cannot block a file
        process = subprocess.Popen(command, cwd=cwd, env=env, stdout=out, stderr=out, start_new_session=True)
        try:
            code = process.wait(timeout=TIMEOUT)
        except subprocess.TimeoutExpired:
            code = None
        finally:  # also when this run is interrupted
            with contextlib.suppress(ProcessLookupError):
                os.killpg(process.pid, signal.SIGKILL)
            process.wait()
        out.seek(0)
        return code, out.read()


class _Clone:
    def __init__(self, folder, commit, prepare, patch=None):
        self.folder, self.timed_out = folder, []
        _git(CHECKOUT, "clone", "-q", "--no-checkout", str(_top()), str(folder))
        _git(folder, "checkout", "-q", "--detach", commit)
        _git(folder, "remote", "remove", "origin")  # nothing run here can reach the real checkout through it
        if patch:
            _git(folder, "apply", "--whitespace=nowarn", str(patch.resolve()))
        code, output = _run(shlex.split(prepare), folder)
        if code != 0:
            raise BaselineError(f"the preparation of {folder.name} ended with {code}: {output[-500:]}")

    def run(self, label, command):
        code, output = _run(command, self.folder)
        if code is None:
            self.timed_out.append(label)
        return code, output


def _top():
    done = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=CHECKOUT, capture_output=True, text=True)
    return Path(done.stdout.strip())


def _failed(output):
    return set(re.findall(r"^FAILED (.+?)(?: - .*)?$", output, re.M))


def _noticed(clean, faulty, commands, clean_test, clean_lint):
    test, lint, replay = commands
    code, output = faulty.run("test", test)
    failing, tests_noticed = [], False
    if code not in (0, None):
        ids = _failed(output)
        for name in sorted(ids - _failed(clean_test[1])):
            # it must fail again alone, and pass alone without the patch
            if faulty.run(f"replay {name}", [*replay, name])[0] not in (0, None):
                if clean.run(f"replay {name}", [*replay, name])[0] == 0:
                    failing.append(name)
        tests_noticed = bool(failing)
        if not ids and clean_test[0] == 0:
            tests_noticed = faulty.run("test", test)[0] not in (0, None)
    lint_noticed = faulty.run("lint", lint)[0] not in (0, None) and clean_lint == 0
    return {
        "tests_noticed": tests_noticed,
        "lint_noticed": lint_noticed,
        "noticed": tests_noticed or lint_noticed,
        "failing": failing,
        "timed_out": faulty.timed_out,
    }


def measure(commit, test_command, lint_command, replay_command, prepare_command=PREPARE, names=None):
    """The record of five runs: one unpatched and one for each patch of `FAULTS`; `names=()` runs the first only."""
    commands = [shlex.split(text) for text in (test_command, lint_command, replay_command)]
    patches = {name: FAULTS / name / "fault.patch" for name in (NAMES if names is None else names)}
    missing = [name for name, path in patches.items() if not path.is_file()]
    if missing:  # a record of fewer patches would read as a whole one
        raise BaselineError(f"no patch for {', '.join(missing)}")
    root = Path(tempfile.mkdtemp(prefix="baseline-", dir=BASE))
    try:
        clean = _Clone(root / "clean", commit, prepare_command)
        for name, patch in patches.items():  # all of them, before any command
            try:
                _git(clean.folder, "apply", "--check", str(patch.resolve()))
            except BaselineError as error:
                raise BaselineError(f"the patch of {name} does not apply: {error}") from None
        faulty = {name: _Clone(root / name, commit, prepare_command, patch) for name, patch in patches.items()}
        clean_test = clean.run("test", commands[0])
        clean_lint = clean.run("lint", commands[1])[0]
        faults = {name: _noticed(clean, clone, commands, clean_test, clean_lint) for name, clone in faulty.items()}
        return {
            "workflow_commit": commit,
            "test_command": test_command,
            "lint_command": lint_command,
            "replay_command": replay_command,
            "prepare_command": prepare_command,
            "deselected": list(DESELECTED),
            "clean": {"test_exit": clean_test[0], "lint_exit": clean_lint, "timed_out": clean.timed_out},
            "faults": faults,
        }
    finally:
        shutil.rmtree(root, ignore_errors=True)
