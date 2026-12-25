"""Issue 1368: branch status and forward-only update of a Coordinator checkout.

Every test builds its own bare "origin" repository and a clone under ``tmp_path``; every remote is a
local path, so no test needs the network or touches a repository outside ``tmp_path``.
"""

from __future__ import annotations

import contextlib
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import pytest
from click.testing import CliRunner

from superclaude.cli.coord_standing import branch, commands
from superclaude.cli.engine.schedule import TickBusy, tick_lock
from superclaude.cli.engine.state import LockTimeout, engine_dir, root_key
from superclaude.cli.sweep import ledger as ledger_mod


@pytest.fixture(autouse=True)
def _own_git_settings(monkeypatch):
    """No user or system git setting reaches a test repository."""
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    for who in ("AUTHOR", "COMMITTER"):
        monkeypatch.setenv(f"GIT_{who}_NAME", "Test")
        monkeypatch.setenv(f"GIT_{who}_EMAIL", "test@example.invalid")


def git(cwd: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(cwd), *args], check=True, capture_output=True, text=True
    ).stdout.strip()


def commit(cwd: Path, files: dict[str, str], message: str = "change") -> str:
    for name, text in files.items():
        (cwd / name).parent.mkdir(parents=True, exist_ok=True)
        (cwd / name).write_text(text, encoding="utf-8")
    git(cwd, "add", "-A")
    git(cwd, "commit", "-q", "-m", message)
    return git(cwd, "rev-parse", "HEAD")


@pytest.fixture
def repos(tmp_path):
    """``seed`` (where the target branch grows), a bare ``origin`` and ``clone`` on ``Coordinator``."""
    seed, origin, clone = tmp_path / "seed", tmp_path / "origin.git", tmp_path / "clone"
    seed.mkdir()
    git(seed, "init", "-q", "-b", "master")
    commit(seed, {"a.txt": "one\n", "b.txt": "one\n"}, "first")
    git(tmp_path, "clone", "-q", "--bare", str(seed), str(origin))
    git(seed, "remote", "add", "origin", str(origin))
    git(tmp_path, "clone", "-q", str(origin), str(clone))
    git(clone, "checkout", "-q", "-b", "Coordinator")

    def advance(files: dict[str, str]) -> str:
        """One more commit on the target branch of the origin."""
        sha = commit(seed, files, "target moves")
        git(seed, "push", "-q", "origin", "master")
        return sha

    return SimpleNamespace(seed=seed, origin=origin, clone=clone, advance=advance)


def snapshot(clone: Path) -> tuple:
    """Head commit, branch name, the bytes of ``a.txt`` and the bytes of the git index file."""
    index = Path(
        git(clone, "rev-parse", "--path-format=absolute", "--git-path", "index")
    )
    tracked = clone / "a.txt"
    return (
        git(clone, "rev-parse", "HEAD"),
        git(clone, "rev-parse", "--abbrev-ref", "HEAD"),
        tracked.read_bytes() if tracked.exists() else None,
        index.read_bytes(),
    )


def state_of(clone: Path, target: str = "master", **kwargs) -> dict:
    """``branch_state`` plus the check that the call changed nothing in the checkout."""
    before = snapshot(clone)
    answer = branch.branch_state(clone, target, **kwargs)
    assert snapshot(clone) == before
    assert answer["schema"] == branch.SCHEMA and answer["state"] in branch.STATES
    return answer


# --- branch_state ------------------------------------------------------------------------------


def test_state_contains_target_when_the_branch_is_only_ahead(repos):
    commit(repos.clone, {"local.txt": "mine\n"})
    answer = state_of(repos.clone)
    assert (answer["state"], answer["behind"], answer["ahead"]) == (
        "contains-target",
        0,
        1,
    )
    assert answer["branch"] == "Coordinator" and answer["dirty"] is False
    assert list(answer) == [
        "schema",
        "worktree_path",
        "branch",
        "target",
        "state",
        "behind",
        "ahead",
        "dirty",
        "detail",
    ]


def test_state_fast_forward_possible_when_the_branch_is_only_behind(repos):
    repos.advance({"c.txt": "new\n"})
    answer = state_of(repos.clone)
    assert (answer["state"], answer["behind"], answer["ahead"]) == (
        "fast-forward-possible",
        1,
        0,
    )


def test_state_diverged_when_ahead_and_behind(repos):
    repos.advance({"c.txt": "new\n"})
    commit(repos.clone, {"local.txt": "mine\n"})
    answer = state_of(repos.clone)
    assert (answer["state"], answer["behind"], answer["ahead"]) == ("diverged", 1, 1)


def test_a_modified_tracked_file_sets_dirty_and_leaves_the_state(repos):
    (repos.clone / "a.txt").write_text("edited here\n", encoding="utf-8")
    answer = state_of(repos.clone)
    assert answer["dirty"] is True and answer["state"] == "contains-target"
    assert (repos.clone / "a.txt").read_text(encoding="utf-8") == "edited here\n"


def test_state_fetch_failed_when_the_origin_is_gone(repos):
    shutil.rmtree(repos.origin)
    answer = state_of(repos.clone)
    assert answer["state"] == "fetch-failed" and answer["detail"]


def test_state_fetch_failed_when_the_fetch_runs_past_its_time_limit(repos, monkeypatch):
    real = branch._git

    def slow_fetch(worktree_path, *args):
        if args[0] == "fetch":
            raise subprocess.TimeoutExpired(["git", "fetch"], 10)
        return real(worktree_path, *args)

    monkeypatch.setattr(branch, "_git", slow_fetch)
    answer = state_of(repos.clone)
    assert answer["state"] == "fetch-failed" and "time limit" in answer["detail"]


def test_state_fetch_failed_without_fetch_when_the_reference_is_missing(repos):
    answer = state_of(repos.clone, target="release", fetch=False)
    assert answer["state"] == "fetch-failed" and "missing" in answer["detail"]


def test_state_wrong_branch_on_another_branch(repos):
    git(repos.clone, "checkout", "-q", "-b", "other")
    answer = state_of(repos.clone)
    assert answer["state"] == "wrong-branch" and answer["branch"] == "other"


def test_state_wrong_branch_on_a_detached_head(repos):
    git(repos.clone, "checkout", "-q", "--detach")
    answer = state_of(repos.clone)
    assert answer["state"] == "wrong-branch" and answer["branch"] is None


def test_state_not_a_checkout(tmp_path):
    plain = tmp_path / "plain"
    plain.mkdir()
    for path in (plain, tmp_path / "missing"):
        answer = branch.branch_state(path, "master")
        assert answer["state"] == "not-a-checkout" and answer["branch"] is None
    assert list(plain.iterdir()) == []


@pytest.mark.parametrize("target", ["-x", "--upload-pack=x", "a b", "", "a;b", "a\nb"])
def test_a_target_that_is_not_a_plain_branch_name_is_refused(repos, target):
    with pytest.raises(ValueError):
        branch.branch_state(repos.clone, target)


def test_the_git_gate_refuses_a_command_outside_the_list_and_runs_nothing(
    repos, monkeypatch
):
    def never(*args, **kwargs):
        raise AssertionError("git was started")

    monkeypatch.setattr(branch.subprocess, "run", never)
    for command in ("commit", "reset", "stash", "push", "checkout", "-c"):
        with pytest.raises(ValueError):
            branch._git(repos.clone, command, "--help")
    with pytest.raises(ValueError):
        branch._git(repos.clone)


def test_the_allowed_git_commands_are_exactly_six():
    assert branch.ALLOWED_GIT_COMMANDS == frozenset(
        {"rev-parse", "symbolic-ref", "fetch", "rev-list", "status", "merge"}
    )


def test_status_leaves_the_index_bytes_unchanged(repos):
    tracked = repos.clone / "b.txt"
    index = Path(
        git(repos.clone, "rev-parse", "--path-format=absolute", "--git-path", "index")
    )
    old = tracked.stat().st_mtime - 1000
    os.utime(tracked, (old, old))  # same content, new modification time
    before = index.read_bytes()
    answer = branch.branch_state(repos.clone, "master")
    assert answer["state"] == "contains-target" and answer["dirty"] is False
    assert index.read_bytes() == before
    # control: a plain status does rewrite the index for that file
    git(repos.clone, "status")
    assert index.read_bytes() != before


# --- the branch-status command -----------------------------------------------------------------


def run_command(*args: str):
    return CliRunner().invoke(commands.coordinator_standing_group, list(args))


def status_command(clone: Path, *extra: str) -> dict:
    """Run ``branch-status`` and check: exit 0, one JSON line, nothing changed in the checkout."""
    before = snapshot(clone)
    result = run_command(
        "branch-status", "--worktree-path", str(clone), "--target", "master", *extra
    )
    assert result.exit_code == 0, result.output
    assert snapshot(clone) == before
    lines = result.output.splitlines()
    assert len(lines) == 1
    answer = json.loads(lines[0])
    assert answer["schema"] == "coordinator-branch/1"
    return answer


def test_branch_status_prints_one_line_for_a_diverged_checkout(repos):
    repos.advance({"c.txt": "new\n"})
    commit(repos.clone, {"local.txt": "mine\n"})
    answer = status_command(repos.clone)
    assert (answer["state"], answer["behind"], answer["ahead"]) == ("diverged", 1, 1)
    assert status_command(repos.clone, "--no-fetch")["state"] == "diverged"


def test_branch_status_prints_one_line_for_a_checkout_with_a_modified_file(repos):
    (repos.clone / "a.txt").write_text("edited here\n", encoding="utf-8")
    answer = status_command(repos.clone)
    assert answer["dirty"] is True and answer["state"] == "contains-target"


def test_branch_status_refuses_a_target_that_is_not_a_plain_name(repos):
    before = snapshot(repos.clone)
    result = run_command(
        "branch-status", "--worktree-path", str(repos.clone), "--target", "a b"
    )
    assert result.exit_code == 2 and "coordinator-branch/1" not in result.output
    assert snapshot(repos.clone) == before


def test_branch_status_needs_a_target(repos):
    result = run_command("branch-status", "--worktree-path", str(repos.clone))
    assert result.exit_code == 2 and "--target" in result.output


def test_branch_status_prints_no_answer_after_an_internal_error(repos, monkeypatch):
    def broken(*args, **kwargs):
        raise RuntimeError("boom")

    monkeypatch.setattr(branch, "branch_state", broken)
    result = run_command(
        "branch-status", "--worktree-path", str(repos.clone), "--target", "master"
    )
    assert result.exit_code == 3 and "coordinator-branch/1" not in result.output


# --- fast_forward ------------------------------------------------------------------------------

EXITS_ZERO = [sys.executable, "-c", "pass"]
STAND_IN = {
    "superclaude/__init__.py": "",
    "superclaude/cli/__init__.py": "",
    "superclaude/cli/main.py": "",
    "superclaude/cli/mod.py": "VALUE = 1\n",
    "superclaude/cli/engine/__init__.py": "",
    "superclaude/cli/engine/registry.py": (
        "def modules():\n    from superclaude.cli import mod\n\n    return (mod,)\n"
    ),
}


@pytest.fixture
def setup(repos, tmp_path, monkeypatch):
    """Lock locations and an engine root under ``tmp_path``, and a record of every git call of the module."""
    engine_root = tmp_path / "engine-root"
    engine_root.mkdir()
    state_home = tmp_path / "state"
    ledger = tmp_path / "ledger" / "run-ledger.json"
    calls: list[tuple[str, ...]] = []
    real = branch._git

    def recorded(worktree_path, *args, **kwargs):
        calls.append(args)
        return real(worktree_path, *args, **kwargs)

    monkeypatch.setattr(branch, "_git", recorded)

    def update(path: Path | None = None, **kwargs) -> dict:
        kwargs.setdefault("start_check", EXITS_ZERO)
        answer = branch.fast_forward(
            path or repos.clone,
            "master",
            engine_root,
            state_home=state_home,
            ledger=ledger,
            **kwargs,
        )
        assert answer["reason"] in branch.REASONS
        assert answer["engine_root"] == str(engine_root.resolve())
        if answer["updated"]:
            # every updated case: the head commit is the target commit, so no merge commit was made
            target_commit = git(repos.clone, "rev-parse", "origin/master")
            assert (
                git(repos.clone, "rev-parse", "HEAD") == answer["to"] == target_commit
            )
            assert (
                git(repos.clone, "rev-parse", "--abbrev-ref", "HEAD") == "Coordinator"
            )
        return answer

    def lock_files() -> list[Path]:
        return [
            engine_dir(root_key(engine_root), state_home) / "tick.lock",
            ledger.parent / ledger_mod.LOCK_NAME,
        ]

    yield SimpleNamespace(
        engine_root=engine_root,
        state_home=state_home,
        ledger=ledger,
        calls=calls,
        update=update,
        lock_files=lock_files,
    )
    # across every case: only allowed git commands, and every update call is forward-only
    assert {args[0] for args in calls} <= branch.ALLOWED_GIT_COMMANDS
    for args in calls:
        if args[0] == "merge":
            assert {"--ff-only", "--no-overwrite-ignore", "--no-autostash"} <= set(args)


def test_update_moves_a_branch_that_is_only_behind(repos, setup):
    before = git(repos.clone, "rev-parse", "HEAD")
    target = repos.advance({"c.txt": "new\n"})
    answer = setup.update()
    assert (answer["updated"], answer["reason"], answer["starts"]) == (
        True,
        "updated",
        True,
    )
    assert (answer["from"], answer["to"]) == (before, target)
    assert git(repos.clone, "rev-parse", "HEAD") == target  # no merge commit
    assert git(repos.clone, "rev-parse", "--abbrev-ref", "HEAD") == "Coordinator"
    assert (repos.clone / "c.txt").read_text(encoding="utf-8") == "new\n"


def test_update_keeps_a_modified_file_it_does_not_touch(repos, setup):
    (repos.clone / "a.txt").write_text("edited here\n", encoding="utf-8")
    target = repos.advance({"c.txt": "new\n"})
    answer = setup.update()
    assert answer["updated"] is True and answer["dirty"] is True
    assert git(repos.clone, "rev-parse", "HEAD") == target
    assert (repos.clone / "a.txt").read_bytes() == b"edited here\n"


def refused(repos, setup, reason: str = "git-refused") -> dict:
    """Run the update and check that it was refused with nothing changed."""
    before = snapshot(repos.clone)
    answer = setup.update()
    assert (answer["updated"], answer["reason"]) == (False, reason)
    assert answer["from"] == answer["to"] == before[0] and answer["starts"] is None
    assert snapshot(repos.clone)[:3] == before[:3]
    assert answer["detail"]
    return answer


def test_update_is_refused_when_it_would_change_a_modified_file(repos, setup):
    (repos.clone / "a.txt").write_text("edited here\n", encoding="utf-8")
    repos.advance({"a.txt": "two\n"})
    refused(repos, setup)
    assert (repos.clone / "a.txt").read_bytes() == b"edited here\n"


def test_update_stops_on_a_tracked_file_deleted_and_not_staged(repos, setup):
    (repos.clone / "a.txt").unlink()
    repos.advance({"a.txt": "two\n"})
    answer = refused(repos, setup, "local-deletion")
    assert "a.txt" in answer["detail"]
    assert not (repos.clone / "a.txt").exists()
    assert not [args for args in setup.calls if args[0] == "merge"]


def test_update_is_refused_when_it_would_overwrite_an_untracked_file(repos, setup):
    (repos.clone / "c.txt").write_text("mine\n", encoding="utf-8")
    repos.advance({"c.txt": "new\n"})
    refused(repos, setup)
    assert (repos.clone / "c.txt").read_bytes() == b"mine\n"


def test_update_is_refused_when_it_would_overwrite_an_ignored_file(repos, setup):
    exclude = Path(
        git(
            repos.clone,
            "rev-parse",
            "--path-format=absolute",
            "--git-path",
            "info/exclude",
        )
    )
    exclude.parent.mkdir(parents=True, exist_ok=True)
    exclude.write_text("c.txt\n", encoding="utf-8")
    (repos.clone / "c.txt").write_text("mine\n", encoding="utf-8")
    assert git(repos.clone, "status", "--porcelain") == ""  # the file is ignored
    repos.advance({"c.txt": "new\n"})
    refused(repos, setup)
    assert (repos.clone / "c.txt").read_bytes() == b"mine\n"


def test_update_never_stashes_even_when_the_clone_asks_for_it(repos, setup):
    git(repos.clone, "config", "merge.autoStash", "true")
    (repos.clone / "a.txt").write_text("edited here\n", encoding="utf-8")
    repos.advance({"a.txt": "two\n"})
    refused(repos, setup)
    assert (repos.clone / "a.txt").read_bytes() == b"edited here\n"
    assert git(repos.clone, "stash", "list") == ""


def not_attempted(repos, setup, reason: str) -> None:
    before = snapshot(repos.clone)
    answer = setup.update()
    assert (answer["updated"], answer["reason"]) == (False, reason)
    assert answer["starts"] is None and answer["from"] == answer["to"] == before[0]
    assert snapshot(repos.clone) == before
    assert not any(path.exists() for path in setup.lock_files())


def test_update_does_nothing_on_a_diverged_branch(repos, setup):
    repos.advance({"c.txt": "new\n"})
    commit(repos.clone, {"local.txt": "mine\n"})
    not_attempted(repos, setup, "diverged")


def test_update_does_nothing_on_another_branch(repos, setup):
    repos.advance({"c.txt": "new\n"})
    git(repos.clone, "checkout", "-q", "-b", "other")
    not_attempted(repos, setup, "wrong-branch")


def test_update_does_nothing_when_the_fetch_fails(repos, setup):
    shutil.rmtree(repos.origin)
    not_attempted(repos, setup, "fetch-failed")


def test_update_does_nothing_when_the_branch_already_contains_the_target(repos, setup):
    not_attempted(repos, setup, "already-contains-target")


def test_update_does_nothing_outside_a_checkout(tmp_path, repos, setup):
    plain = tmp_path / "plain"
    plain.mkdir()
    answer = setup.update(plain)
    assert (answer["updated"], answer["reason"]) == (False, "not-a-checkout")
    assert answer["from"] is None and answer["to"] is None and answer["starts"] is None
    assert list(plain.iterdir()) == []
    assert not any(path.exists() for path in setup.lock_files())


def test_update_reports_engine_busy_for_the_lock_of_the_engine_root(repos, setup):
    repos.advance({"c.txt": "new\n"})
    assert setup.engine_root.resolve() != repos.clone.resolve()
    before = snapshot(repos.clone)
    with tick_lock(root_key(setup.engine_root), setup.state_home):
        answer = setup.update()
    assert (answer["updated"], answer["reason"]) == (False, "engine-busy")
    assert snapshot(repos.clone)[:3] == before[:3]


def test_the_lock_keyed_on_the_checkout_does_not_block_the_update(repos, setup):
    repos.advance({"c.txt": "new\n"})
    with tick_lock(root_key(repos.clone), setup.state_home):
        answer = setup.update()
    assert (answer["updated"], answer["reason"]) == (True, "updated")


def test_update_reports_ledger_busy(repos, setup):
    repos.advance({"c.txt": "new\n"})
    before = snapshot(repos.clone)
    with ledger_mod.locked(setup.ledger, timeout=1):
        answer = setup.update(lock_timeout=0.1)
    assert (answer["updated"], answer["reason"]) == (False, "ledger-busy")
    assert snapshot(repos.clone)[:3] == before[:3]


def test_update_checks_the_branch_again_once_the_locks_are_held(
    repos, setup, monkeypatch
):
    repos.advance({"c.txt": "new\n"})
    before = snapshot(repos.clone)
    real = branch.locked

    @contextlib.contextmanager
    def switch_branch_inside(path, **kwargs):
        with real(path, **kwargs):
            git(repos.clone, "checkout", "-q", "-b", "other")
            yield

    monkeypatch.setattr(branch, "locked", switch_branch_inside)
    answer = setup.update()
    assert (answer["updated"], answer["reason"], answer["state"]) == (
        False,
        "wrong-branch",
        "wrong-branch",
    )
    assert answer["branch"] == "other"
    # head commit and file bytes unchanged; the checkout is on the branch the wrapper switched to
    after = snapshot(repos.clone)
    assert (after[0], after[1], after[2]) == (before[0], "other", before[2])
    assert git(repos.clone, "rev-parse", "other") == before[0]
    assert git(repos.clone, "rev-parse", "Coordinator") == before[0]
    assert not [args for args in setup.calls if args[0] == "merge"]


def test_both_locks_are_held_while_the_update_runs(repos, setup, monkeypatch):
    repos.advance({"c.txt": "new\n"})
    real = branch._git
    seen = []

    def check_locks(worktree_path, *args, **kwargs):
        if args[0] == "merge":
            with pytest.raises(TickBusy):
                with tick_lock(root_key(setup.engine_root), setup.state_home):
                    pass
            with pytest.raises(LockTimeout):
                with ledger_mod.locked(setup.ledger, timeout=0.05):
                    pass
            seen.append(args)
        return real(worktree_path, *args, **kwargs)

    monkeypatch.setattr(branch, "_git", check_locks)
    answer = setup.update()
    assert seen and answer["updated"] is True


def test_only_the_update_call_hands_the_engine_lock_to_git(repos, setup, monkeypatch):
    """Through the real process start: a stand-in for ``_git`` would not show what git receives."""
    repos.advance({"c.txt": "new\n"})
    real = subprocess.run
    handed = []

    def watched(argv, **kwargs):
        if (
            "--no-optional-locks" in argv
        ):  # a git call of the module, not of this file's helper
            fds = tuple(kwargs.get("pass_fds", ()))
            if "merge" in argv:
                handed.append([os.fstat(fd) for fd in fds])
            else:
                assert fds == ()
        return real(argv, **kwargs)

    monkeypatch.setattr(subprocess, "run", watched)
    assert setup.update()["updated"] is True
    assert [len(files) for files in handed] == [1]
    assert os.path.samestat(handed[0][0], os.stat(setup.lock_files()[0]))


def test_the_engine_lock_is_free_after_a_normal_finish_whatever_git_left_behind(
    repos, setup, monkeypatch
):
    repos.advance({"c.txt": "new\n"})
    real = subprocess.run
    left_behind = []

    def leaves_a_process(argv, **kwargs):
        if "--no-optional-locks" in argv and "merge" in argv:
            left_behind.append(
                subprocess.Popen(["sleep", "30"], pass_fds=kwargs["pass_fds"])
            )
        return real(argv, **kwargs)

    monkeypatch.setattr(subprocess, "run", leaves_a_process)
    try:
        assert setup.update()["updated"] is True
        assert left_behind and left_behind[0].poll() is None
        with tick_lock(root_key(setup.engine_root), setup.state_home):
            pass
    finally:
        for process in left_behind:
            process.kill()
            process.wait()


DIES_DURING_THE_UPDATE = """
import os, signal, subprocess, sys
from superclaude.cli.coord_standing import branch

real = subprocess.run


def dies(argv, **kwargs):
    if "--no-optional-locks" in argv and "merge" in argv:
        child = subprocess.Popen(
            ["sleep", "30"],
            pass_fds=kwargs.get("pass_fds", ()),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        print(child.pid, flush=True)
        os.kill(os.getpid(), signal.SIGKILL)
    return real(argv, **kwargs)


subprocess.run = dies
clone, engine_root, state_home, ledger = sys.argv[1:]
branch.fast_forward(
    clone, "master", engine_root, state_home=state_home, ledger=ledger,
    start_check=[sys.executable, "-c", "pass"],
)
"""


def test_a_killed_update_leaves_the_engine_lock_held_while_its_child_lives(
    repos, setup
):
    """The command dies hard at the update call; a stand-in child holds what git would hold."""
    repos.advance({"c.txt": "new\n"})
    proc = subprocess.run(
        [
            sys.executable,
            "-c",
            DIES_DURING_THE_UPDATE,
            str(repos.clone),
            str(setup.engine_root),
            str(setup.state_home),
            str(setup.ledger),
        ],
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert proc.returncode == -signal.SIGKILL, proc.stderr
    child = int(proc.stdout)
    try:
        with pytest.raises(TickBusy):
            with tick_lock(root_key(setup.engine_root), setup.state_home):
                pass
        # the run-ledger lock is not handed over: it is free as soon as the command is gone
        with ledger_mod.locked(setup.ledger, timeout=0.5):
            pass
    finally:
        os.kill(child, signal.SIGKILL)
    for _ in range(100):  # the child is not this process's to wait for
        try:
            with tick_lock(root_key(setup.engine_root), setup.state_home):
                break
        except TickBusy:
            time.sleep(0.05)
    else:
        pytest.fail("the engine lock stayed held after the child ended")


def test_the_ledger_lock_is_free_again_during_the_start_check(repos, setup):
    repos.advance({"c.txt": "new\n"})
    takes_the_lock = (
        "from pathlib import Path\n"
        "from superclaude.cli.sweep.ledger import locked\n"
        f"with locked(Path({str(setup.ledger)!r}), timeout=0.2):\n"
        "    pass\n"
    )
    answer = setup.update(start_check=[sys.executable, "-c", takes_the_lock])
    assert (answer["updated"], answer["starts"]) == (True, True)


def test_a_failed_start_check_is_reported_and_the_update_stays(repos, setup):
    before = git(repos.clone, "rev-parse", "HEAD")
    target = repos.advance({"c.txt": "new\n"})
    answer = setup.update(start_check=[sys.executable, "-c", "raise SystemExit(1)"])
    assert (answer["updated"], answer["starts"]) == (True, False)
    assert (answer["from"], answer["to"]) == (before, target)
    assert git(repos.clone, "rev-parse", "HEAD") == target


def test_update_needs_an_interpreter_at_the_default_path(repos, setup):
    repos.advance({"c.txt": "new\n"})
    before = snapshot(repos.clone)
    answer = setup.update(start_check=None)
    assert (answer["updated"], answer["reason"]) == (False, "start-check-unavailable")
    assert snapshot(repos.clone)[:3] == before[:3]
    assert not any(path.exists() for path in setup.lock_files())


def test_update_needs_an_interpreter_that_finds_the_checkouts_package(repos, setup):
    repos.advance({"c.txt": "new\n"})
    before = snapshot(repos.clone)
    answer = setup.update(start_check=None, python=sys.executable)
    assert (answer["updated"], answer["reason"]) == (False, "start-check-unavailable")
    assert snapshot(repos.clone)[:3] == before[:3]
    assert not any(path.exists() for path in setup.lock_files())


def install_stand_in(repos) -> None:
    """Give the clone a small ``superclaude`` package of its own, already merged."""
    repos.advance(STAND_IN)
    git(repos.clone, "fetch", "-q", "origin")
    git(repos.clone, "merge", "-q", "--ff-only", "origin/master")


def test_the_default_start_check_fails_when_an_engine_module_no_longer_imports(
    repos, setup
):
    install_stand_in(repos)
    target = repos.advance({"superclaude/cli/mod.py": "raise RuntimeError('broken')\n"})
    answer = setup.update(start_check=None, python=sys.executable)
    assert (answer["updated"], answer["starts"]) == (True, False)
    assert git(repos.clone, "rev-parse", "HEAD") == target


def test_the_default_start_check_passes_after_a_harmless_update(repos, setup):
    install_stand_in(repos)
    repos.advance({"superclaude/cli/mod.py": "VALUE = 2\n"})
    answer = setup.update(start_check=None, python=sys.executable)
    assert (answer["updated"], answer["reason"], answer["starts"]) == (
        True,
        "updated",
        True,
    )


def test_relative_checkout_and_interpreter_paths_are_read_from_the_callers_folder(
    repos, setup, tmp_path, monkeypatch
):
    install_stand_in(repos)
    repos.advance({"superclaude/cli/mod.py": "VALUE = 2\n"})
    monkeypatch.chdir(tmp_path)
    answer = setup.update(
        Path(os.path.relpath(repos.clone)),
        start_check=None,
        python=os.path.relpath(sys.executable),
    )
    assert (answer["updated"], answer["reason"], answer["starts"]) == (
        True,
        "updated",
        True,
    )


def test_an_update_that_runs_past_its_time_limit_is_reported(repos, setup, monkeypatch):
    repos.advance({"c.txt": "new\n"})
    before = git(repos.clone, "rev-parse", "HEAD")
    real = branch._git

    def slow_update(worktree_path, *args, **kwargs):
        if args[0] == "merge":
            raise subprocess.TimeoutExpired(["git", "merge"], 300)
        return real(worktree_path, *args, **kwargs)

    monkeypatch.setattr(branch, "_git", slow_update)
    answer = setup.update()
    assert answer["reason"] == "merge-interrupted" and answer["from"] == before
    assert (answer["updated"], answer["to"], answer["starts"]) == (False, before, None)
    assert "mix of old and new" in answer["detail"]


def test_an_update_that_moved_the_branch_before_its_time_limit_says_so(
    repos, setup, monkeypatch
):
    repos.advance({"c.txt": "new\n"})
    before = git(repos.clone, "rev-parse", "HEAD")
    real = branch._git

    def slow_after_moving(worktree_path, *args, **kwargs):
        done = real(worktree_path, *args, **kwargs)
        if args[0] == "merge":
            raise subprocess.TimeoutExpired(["git", "merge"], 300)
        return done

    monkeypatch.setattr(branch, "_git", slow_after_moving)
    answer = setup.update()
    target = git(repos.clone, "rev-parse", "origin/master")
    assert target != before
    assert answer["reason"] == "merge-interrupted" and answer["from"] == before
    assert (answer["updated"], answer["to"], answer["starts"]) == (True, target, None)


def test_an_update_whose_head_cannot_be_read_after_its_time_limit(
    repos, setup, monkeypatch
):
    repos.advance({"c.txt": "new\n"})
    real = branch._git
    timed_out = []

    def slow_from_the_update_on(worktree_path, *args, **kwargs):
        if args[0] == "merge" or timed_out:
            timed_out.append(args)
            raise subprocess.TimeoutExpired(["git", args[0]], 300)
        return real(worktree_path, *args, **kwargs)

    monkeypatch.setattr(branch, "_git", slow_from_the_update_on)
    answer = setup.update()
    assert answer["reason"] == "merge-interrupted"
    assert (answer["updated"], answer["to"], answer["starts"]) == (False, None, None)


def test_every_git_call_is_allowed_and_every_update_call_is_forward_only(repos, setup):
    repos.advance({"c.txt": "new\n"})
    setup.update()
    updates = [args for args in setup.calls if args[0] == "merge"]
    assert len(updates) == 1
    assert updates[0][1:] == (
        "--ff-only",
        "--no-overwrite-ignore",
        "--no-autostash",
        "origin/master",
    )
    assert {args[0] for args in setup.calls} <= branch.ALLOWED_GIT_COMMANDS


def test_the_reasons_are_exactly_twelve():
    assert len(branch.REASONS) == len(set(branch.REASONS)) == 12


# --- the branch-update command -----------------------------------------------------------------


def update_command(repos, setup, *extra: str):
    """Run ``branch-update`` with every lock location under ``tmp_path``; returns the result and its one answer."""
    result = run_command(
        "branch-update",
        "--worktree-path",
        str(repos.clone),
        "--target",
        "master",
        "--engine-root",
        str(setup.engine_root),
        "--state-home",
        str(setup.state_home),
        "--ledger",
        str(setup.ledger),
        *extra,
    )
    lines = result.output.splitlines()
    answer = (
        json.loads(lines[0]) if len(lines) == 1 and lines[0].startswith("{") else None
    )
    return result, answer


def test_branch_update_moves_the_branch_and_exits_0(repos, setup):
    install_stand_in(repos)
    target = repos.advance({"superclaude/cli/mod.py": "VALUE = 2\n"})
    result, answer = update_command(repos, setup, "--python", sys.executable)
    assert result.exit_code == 0, result.output
    assert answer["schema"] == "coordinator-branch/1"
    assert (answer["updated"], answer["reason"], answer["starts"]) == (
        True,
        "updated",
        True,
    )
    assert git(repos.clone, "rev-parse", "HEAD") == target


def test_branch_update_reports_a_diverged_checkout_and_exits_0(repos, setup):
    repos.advance({"c.txt": "new\n"})
    commit(repos.clone, {"local.txt": "mine\n"})
    before = snapshot(repos.clone)
    result, answer = update_command(repos, setup)
    assert result.exit_code == 0, result.output
    assert (answer["updated"], answer["reason"]) == (False, "diverged")
    assert snapshot(repos.clone) == before


def test_branch_update_keeps_local_work_and_reports_a_blocked_update(repos, setup):
    install_stand_in(repos)
    (repos.clone / "a.txt").write_text("edited here\n", encoding="utf-8")
    repos.advance({"a.txt": "two\n"})
    before = snapshot(repos.clone)
    result, answer = update_command(repos, setup, "--python", sys.executable)
    assert result.exit_code == 0, result.output
    assert (answer["updated"], answer["reason"]) == (False, "git-refused")
    assert snapshot(repos.clone)[:3] == before[:3]


def test_branch_update_needs_a_target_and_an_existing_engine_root(
    repos, setup, tmp_path
):
    base = ["branch-update", "--worktree-path", str(repos.clone)]
    base += ["--state-home", str(setup.state_home), "--ledger", str(setup.ledger)]
    no_target = run_command(*base, "--engine-root", str(setup.engine_root))
    assert no_target.exit_code == 2 and "--target" in no_target.output
    no_root = run_command(*base, "--target", "master")
    assert no_root.exit_code == 2 and "--engine-root" in no_root.output
    missing_root = run_command(
        *base, "--target", "master", "--engine-root", str(tmp_path / "nowhere")
    )
    assert missing_root.exit_code == 2
    refused_target = run_command(
        *base, "--target", "a b", "--engine-root", str(setup.engine_root)
    )
    assert refused_target.exit_code == 2
    for result in (no_target, no_root, missing_root, refused_target):
        assert "coordinator-branch/1" not in result.output


def test_branch_update_exits_6_when_superclaude_no_longer_loads(
    repos, setup, monkeypatch
):
    install_stand_in(repos)
    target = repos.advance({"superclaude/cli/mod.py": "VALUE = 2\n"})
    monkeypatch.setattr(
        branch,
        "_start_argv",
        lambda python: [sys.executable, "-c", "raise SystemExit(1)"],
    )
    result, answer = update_command(repos, setup, "--python", sys.executable)
    assert result.exit_code == commands.EXIT_BROKEN == 6
    assert '"starts": false' in result.output
    assert (answer["updated"], answer["starts"]) == (True, False)
    assert git(repos.clone, "rev-parse", "HEAD") == target


def test_branch_update_exits_6_when_the_update_is_interrupted(
    repos, setup, monkeypatch
):
    install_stand_in(repos)
    repos.advance({"superclaude/cli/mod.py": "VALUE = 2\n"})
    real = branch._git

    def slow_update(worktree_path, *args, **kwargs):
        if args[0] == "merge":
            raise subprocess.TimeoutExpired(["git", "merge"], 300)
        return real(worktree_path, *args, **kwargs)

    monkeypatch.setattr(branch, "_git", slow_update)
    result, answer = update_command(repos, setup, "--python", sys.executable)
    assert result.exit_code == 6
    assert answer["reason"] == "merge-interrupted"


def test_branch_update_prints_no_answer_after_an_internal_error(
    repos, setup, monkeypatch
):
    repos.advance({"c.txt": "new\n"})
    real = branch._git

    def slow_status(worktree_path, *args):
        if args[0] == "status":
            raise subprocess.TimeoutExpired(["git", "status"], 10)
        return real(worktree_path, *args)

    monkeypatch.setattr(branch, "_git", slow_status)
    result, answer = update_command(repos, setup)
    assert result.exit_code == 3 and answer is None
    assert "coordinator-branch/1" not in result.output


def test_nothing_in_this_repository_calls_the_update():
    """Not switched on: no script, job, hook or other command of this repository runs the update."""
    root = Path(__file__).resolve().parents[2]
    places = [
        root / "src",
        root / "scripts",
        root / "plugins",
        root / ".github",
        root / "Makefile",
        root / ".claude" / "settings.json",
    ]
    hits: dict[str, list[str]] = {}
    files_read = 0
    for place in places:
        assert place.exists(), place
        files = (
            [place]
            if place.is_file()
            else [
                path
                for path in place.rglob("*")
                if path.is_file() and "__pycache__" not in path.parts
            ]
        )
        assert files, place
        for path in files:
            text = path.read_text(encoding="utf-8", errors="ignore")
            files_read += 1
            lines = [
                line.strip()
                for line in text.splitlines()
                if "branch-update" in line or "fast_forward(" in line
            ]
            if lines:
                hits[path.relative_to(root).as_posix()] = lines
    assert files_read > 100
    own = "src/superclaude/cli/coord_standing/"
    assert set(hits) == {own + "branch.py", own + "commands.py"}
    assert hits[own + "branch.py"] == ["def fast_forward("]
    in_commands = hits[own + "commands.py"]
    assert sum(line.count("fast_forward(") for line in in_commands) == 1
    assert (
        in_commands.count('@coordinator_standing_group.command("branch-update")') == 1
    )
    module_text = [line.strip() for line in commands.__doc__.splitlines()]
    for line in in_commands:
        if "fast_forward(" in line or line.startswith("@coordinator_standing_group"):
            continue
        assert line in module_text, line
