"""The ledger's retire copy in scripts/worktree_cleanup.py (issue 989, Task 17).

``retire`` and ``prune --apply`` copy a worktree's decision-ledger sources to their mirrors in the
Coordinator checkout before anything is saved, copy and compare again right before the clear (review
M-1), and write the ``source_retired`` lines only after the removal. The real script runs on
throwaway repositories under ``tmp_path``; ``gh`` and ``orca`` answer from canned replies, and the
canned ``uv`` reply runs the real ``asks retire-copy`` command in this process, in the folder the
script gave it. Nothing here touches a real worktree.
"""

from __future__ import annotations

import contextlib
import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import decision_store as ds
from superclaude.cli.asks.commands import asks_group
from superclaude.cli.asks.decision_fold import fold
from superclaude.cli.asks.decision_store import Checkout, Source, append, read_source
from tests.asks.test_decision_append import BY, asked

from .conftest import ROOT, SCRIPT, git_in, make_fake_proc
from .test_facts import write
from .test_verbs import World


@pytest.fixture
def world(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path):
    for root in (throwaway_repo.root, tmp_path / "evidence-clone", tmp_path / "out"):
        assert (
            tmp_path.resolve() in root.resolve().parents
        )  # every writable root is temporary (M-7)
    return World(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)


@contextlib.contextmanager
def chdir(path):
    old = os.getcwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)


class Uv:
    """The canned ``uv`` reply: the real ``asks retire-copy`` command, run in this process.

    ``before[n]`` and ``after[n]`` are called around the n-th call (counted from 1); ``exits[n]``
    replaces the exit code of the n-th call without running the command.
    """

    def __init__(self, wc, before=None, after=None, exits=None):
        self.wc, self.calls, self.cwds = wc, [], []
        self.before, self.after, self.exits = before or {}, after or {}, exits or {}

    def __call__(self, argv, cwd):
        self.calls.append(list(argv))
        self.cwds.append(cwd)
        n = len(self.calls)
        if n in self.before:
            self.before[n]()
        if n in self.exits:
            return self.wc.Result(self.exits[n], "", "canned failure")
        with chdir(cwd):
            ran = CliRunner().invoke(asks_group, argv[argv.index("retire-copy") :])
        if n in self.after:
            self.after[n]()
        crashed = ran.exception if not isinstance(ran.exception, SystemExit) else None
        return self.wc.Result(
            ran.exit_code, ran.output, repr(crashed) if crashed else ""
        )


class Scene:
    """A World plus a registered Coordinator checkout, a canned ``uv`` and ledger helpers."""

    def __init__(self, world, tmp_path, **uv):
        self.world, self.wc, self.tmp = world, world.wc, tmp_path
        self.coord = world.repo.add_worktree(
            "Coordinator"
        )  # branch Coordinator, same origin
        assert tmp_path.resolve() in self.coord.resolve().parents
        self.uv = Uv(world.wc, **uv)
        world.runner.replies["uv"] = self.uv

    def worktree(self, name, *asks, state="MERGED"):
        path = self.world.add(name, state=state)
        for n in asks:
            assert append(self.source(name), asked(n), by=BY).ok
        return path

    def source(self, name):
        return self.world.paths[name] / ".dev" / "decisions" / f"{name}.jsonl"

    def mirror(self, name):
        return self.coord / ".dev" / "decisions" / f"{name}.jsonl"

    @property
    def coordinator_file(self):
        return self.coord / ".dev" / "decisions" / "Coordinator.jsonl"

    def retired(self):
        return [
            e for e in read_source(self.coordinator_file).events
            if e["event"] == "source_retired"
        ]  # fmt: skip

    def saved(self, name):
        found = list(Path(self.world.clone).rglob(f"files/.dev/decisions/{name}.jsonl"))
        assert len(found) == 1, found
        return found[0]

    def diverge(self, name):
        """A mirror that keeps its source's first line (so it is still that source's mirror) and then
        holds bytes the source does not: it is not a byte prefix of the source."""
        first = self.source(name).read_bytes().split(b"\n", 1)[0] + b"\n"
        self.mirror(name).parent.mkdir(parents=True, exist_ok=True)
        self.mirror(name).write_bytes(first + b'{"not":"in the source"}\n')

    def commands(self, *words):
        return [
            i for i, c in enumerate(self.world.runner.commands)
            if all(w in c.argv for w in words)
        ]  # fmt: skip

    def removed_nothing(self):
        argvs = [c.argv for c in self.world.runner.commands]
        return not any(
            a[:2] == ["xargs", "-0"]
            or a[1:3] == ["worktree", "remove"]
            or a[1:3] == ["branch", "-d"]
            or a[:3] == ["orca", "worktree", "rm"]
            for a in argvs
        )


@pytest.fixture
def scene(world, tmp_path):
    return Scene(world, tmp_path)


def run_verb(scene, verb, name):
    if verb == "prune":
        return scene.world.run("prune", "--apply")
    return scene.world.run("retire", name, "--apply")


# -- the allowlist ------------------------------------------------------------------------------------


def test_the_runner_allows_exactly_the_retire_copy_command_of_its_own_checkout(
    wc, never_run_runner, tmp_path
):
    own, wt = wc.own_checkout(), str(tmp_path / "wt")
    assert own == str(ROOT) and Path(wc.__file__).resolve() == SCRIPT.resolve()
    ok = ["uv", "run", "--project", own, "--no-sync", "superclaude", "asks", "retire-copy", wt]  # fmt: skip
    assert wc.retire_copy_argv(wt) == ok
    assert wc.retire_copy_argv(wt, True) == [*ok, "--annotate"]
    never_run_runner.check_allowed(ok)
    never_run_runner.check_allowed([*ok, "--annotate"])
    other = str(tmp_path / "some-other-checkout")
    refused = [
        [*ok[:3], other, *ok[4:]],  # an installed or other checkout's superclaude
        [*ok[:4], *ok[5:]],  # no --no-sync: uv could change the environment
        [*ok, "--force"],
        [*ok, "--annotate", "--annotate"],
        [*ok[:8], "relative/path"],
        [*ok[:8], str(tmp_path / ".." / "x")],
        [*ok[:8], "--annotate"],
        ["uv", "run", "python", "scripts/x.py"],
        ["uv", "pip", "install", "x"],
        ["uv", "run", "--project", own, "--no-sync", "superclaude", "asks", "repair", wt],
        ["uv", "run", "--project", own, "--no-sync", "superclaude", "engine", "tick"],
        ["uv"],
    ]  # fmt: skip
    for argv in refused:
        with pytest.raises(wc.RefusedCommand):
            never_run_runner.check_allowed(argv)


# -- a worktree with no ledger source -------------------------------------------------------------


@pytest.mark.parametrize("verb", ["retire", "prune"])
def test_a_worktree_with_no_ledger_source_calls_nothing_and_is_unchanged(scene, verb):
    path = scene.worktree("done")  # .dev/tasks/note.md only
    assert not (path / ".dev" / "decisions").exists()

    assert run_verb(scene, verb, "done") == 0

    assert not path.exists() and scene.uv.calls == []
    assert not any(c.argv[0] == "uv" for c in scene.world.runner.commands)
    assert not scene.coordinator_file.exists() and not scene.mirror("done").exists()
    assert (
        not scene.removed_nothing()
    )  # it was removed, with the same commands as before


def test_a_decisions_folder_without_a_jsonl_file_calls_nothing(scene):
    path = scene.worktree("done")
    write(path / ".dev" / "decisions" / "notes.txt", "not a ledger\n")

    assert scene.world.run("retire", "done", "--apply") == 0

    assert not path.exists() and scene.uv.calls == []


# -- retire and prune: refuse while they differ, succeed when equal --------------------------------


@pytest.mark.parametrize("verb", ["retire", "prune"])
def test_apply_refuses_while_source_and_mirror_differ(scene, verb, capsys):
    path = scene.worktree("done", 0, 1)
    scene.diverge("done")
    held = scene.mirror("done").read_bytes()
    before = scene.world.snapshot()

    code = run_verb(scene, verb, "done")

    assert code == 69  # a failed removal
    shown = capsys.readouterr().out
    assert "ledger not copied: retire-copy exit 2: mirror_diverged" in shown
    assert path.exists() and scene.world.snapshot() == before
    assert (
        scene.mirror("done").read_bytes() == held
    )  # a mirror that is not a prefix is kept
    assert len(scene.uv.calls) == 1 and scene.uv.cwds == [str(scene.world.repo.main)]
    # refused before the save and before anything is cleared
    assert not any("push" in c.argv for c in scene.world.runner.commands)
    assert scene.removed_nothing() and not scene.coordinator_file.exists()


@pytest.mark.parametrize("verb", ["retire", "prune"])
def test_apply_succeeds_when_equal_and_writes_source_retired_once_per_open_ask_after_the_removal(
    wc, scene, verb, capsys
):
    path = scene.worktree("done", 0, 1, 2)
    assert scene.world.run("list", out=False) == 0  # a dry run copies nothing
    assert scene.uv.calls == [] and not scene.mirror("done").exists()
    capsys.readouterr()

    assert run_verb(scene, verb, "done") == 0

    assert not path.exists()
    own, wt = wc.own_checkout(), str(path)
    assert scene.uv.calls == [
        wc.retire_copy_argv(wt),  # before the save
        wc.retire_copy_argv(wt),  # the final compare, inside the removal
        wc.retire_copy_argv(wt, annotate=True),  # after the removal
    ]
    assert all(call[3] == own for call in scene.uv.calls)
    main = str(scene.world.repo.main)
    assert scene.uv.cwds == [main, main, main]
    # the mirror is the committed copy of the source that was saved
    assert scene.mirror("done").read_bytes() == scene.saved("done").read_bytes()
    # source_retired only after the removal, one per still-open ask
    verbs = [c.argv for c in scene.world.runner.commands]
    removal = next(i for i, a in enumerate(verbs) if a[1:3] == ["worktree", "remove"])
    annotate = max(scene.commands("--annotate"))
    assert annotate > removal and scene.commands("--annotate") == [annotate]
    events = scene.retired()
    assert len(events) == 3 and {e["by"] for e in events} == {"retire"}
    assert {e["source"] for e in events} == {"done.jsonl"}
    assert sorted(e["ask_id"] for e in events) == sorted(
        asked(n)["ask_id"] for n in (0, 1, 2)
    )
    assert all(
        e["event_id"] == f"source_retired:{e['ask_id']}:done.jsonl" for e in events
    )
    assert {e["retired_at"] for e in events} == {e["at"] for e in events}
    # a second annotation writes nothing new: the event ids are the same
    held = scene.coordinator_file.read_bytes()
    again = ds.retire_copy(path, annotate=True, root=scene.coord)
    assert (again.code, again.annotated) == (0, 0)
    assert scene.coordinator_file.read_bytes() == held
    # the retired source is read as complete history and its asks stay open
    after = fold(
        [
            ("done", read_source(scene.mirror("done"))),
            ("Coordinator", read_source(scene.coordinator_file)),
        ]
    )
    assert after.complete and len(after.outstanding) == 3
    assert stat.S_IMODE(scene.coordinator_file.stat().st_mode) == 0o600


# -- the final compare (review M-1) ------------------------------------------------------------------


def test_append_after_precheck_reaches_mirror(scene):
    path = scene.worktree("done", 0, 1)
    late = asked(7)
    scene.uv.after[1] = lambda: append(
        scene.source("done"), late, by=BY
    )  # after the pre-check

    assert scene.world.run("retire", "done", "--apply") == 0

    assert not path.exists()
    mirror = read_source(scene.mirror("done"))
    assert [e["ask_id"] for e in mirror.events] == [
        asked(n)["ask_id"] for n in (0, 1, 7)
    ]
    # the second call carried it into the mirror, and the save holds the same bytes
    assert scene.mirror("done").read_bytes() == scene.saved("done").read_bytes()
    assert len(scene.uv.calls) == 3 and "--annotate" in scene.uv.calls[2]
    assert len(scene.retired()) == 3  # the late ask is annotated too


def test_writer_locked_out_until_removal(wc, scene):
    assert (
        wc.LEDGER_LOCK_WAIT_S == ds.LOCK_TIMEOUT_SECONDS == 10
    )  # the writer's wait, and ours
    path = scene.worktree("done", 0, 1)
    held: dict = {}

    def writer_during_the_clear(argv, cwd):
        if argv[:2] == ["xargs", "-0"] and cwd == str(path):
            held["before"] = wc.digest_of(str(scene.source("done")))
            held["result"] = append(
                scene.source("done"), asked(9), by=BY, lock_timeout=0.2
            )
            held["after"] = wc.digest_of(str(scene.source("done")))
        return None  # the real clear runs

    scene.world.runner.replies["xargs"] = writer_during_the_clear

    assert scene.world.run("retire", "done", "--apply") == 0

    assert not path.exists()
    result = held["result"]
    assert (result.status, result.reason, result.ok) == (
        "refused",
        "lock_timeout",
        False,
    )
    assert result.retryable  # no acknowledgement, and the writer may try again
    assert held["before"] == held["after"] == wc.digest_of(str(scene.saved("done")))
    assert asked(9)["ask_id"] not in [
        e["ask_id"] for e in read_source(scene.mirror("done")).events
    ]
    # a second case: the source changes after the copy and before the lock check
    other = scene.worktree("other", 0)
    count = len(scene.uv.calls)
    scene.uv.after[count + 2] = lambda: append(scene.source("other"), asked(8), by=BY)

    assert scene.world.run("retire", "other", "--apply") == 64  # kept

    assert other.exists() and scene.source("other").exists()
    assert (other / ".dev" / "tasks" / "note.md").exists()
    assert len(scene.uv.calls) == count + 2  # no annotation
    xargs = [c for c in scene.world.runner.commands if c.argv[:2] == ["xargs", "-0"]]
    assert (
        xargs == []
    )  # scene.world.run clears the record each run: nothing was cleared
    assert scene.removed_nothing()
    assert [e["source"] for e in scene.retired()] == ["done.jsonl", "done.jsonl"]
    # the lock was released: a writer is not locked out of a worktree that stays
    assert append(scene.source("other"), asked(10), by=BY, lock_timeout=0.2).ok


def test_second_compare_exit_2_deletes_nothing(scene, capsys):
    path = scene.worktree("done", 0, 1)

    scene.uv.after[1] = lambda: scene.diverge("done")  # after the pre-check
    held = scene.source("done").read_bytes()
    before = scene.world.snapshot()

    assert (
        scene.world.run("retire", "done", "--apply") == 64
    )  # kept, as the other re-checks

    shown = capsys.readouterr().out
    assert "kept: ledger not copied: retire-copy exit 2: mirror_diverged" in shown
    assert path.exists() and scene.source("done").read_bytes() == held
    assert (
        scene.world.snapshot() == before
    )  # the source and every saved file are untouched
    assert len(scene.uv.calls) == 2  # no annotation
    assert scene.removed_nothing() and not scene.coordinator_file.exists()
    assert append(
        scene.source("done"), asked(5), by=BY, lock_timeout=0.2
    ).ok  # no lock is kept


@pytest.mark.parametrize("which", [1, 2])
def test_a_missing_command_or_a_nonzero_exit_refuses_the_removal(scene, which, capsys):
    path = scene.worktree("done", 0)
    if which == 2:
        scene.uv.exits[2] = 3  # the final copy fails; the pre-check passed
    else:
        del scene.world.runner.replies["uv"]  # no uv at all: the runner answers 127
    before = scene.world.snapshot()

    code = scene.world.run("retire", "done", "--apply")

    assert code == (69 if which == 1 else 64)
    shown = capsys.readouterr().out
    assert ("exit 127" if which == 1 else "retire-copy exit 3") in shown
    assert (
        path.exists() and scene.world.snapshot() == before and scene.removed_nothing()
    )
    assert not scene.coordinator_file.exists()


def test_a_coordinator_that_cannot_be_found_refuses_the_removal(
    world, tmp_path, capsys
):
    scene = Scene(world, tmp_path)
    git_in(
        world.repo.main, "worktree", "remove", str(scene.coord)
    )  # no Coordinator checkout
    path = scene.worktree("done", 0)

    assert world.run("retire", "done", "--apply") == 69

    assert "coordinator_checkout_missing" in capsys.readouterr().out
    assert path.exists() and scene.removed_nothing()


def test_the_final_compare_refuses_a_ledger_file_that_was_not_saved(wc, scene):
    path = scene.worktree("done", 0)
    runner, cwd = scene.world.runner, str(path.parent)
    rel = ".dev/decisions/done.jsonl"
    sha = wc.digest_of(str(scene.source("done")))

    def guard(digests):
        held: list = []
        try:
            return wc._ledger_guard(runner, cwd, held, str(path), digests)
        finally:
            for handle in held:
                handle.close()

    assert guard({rel: sha, ".dev/decisions/decisions.lock": "x"}) is None
    assert "was not in the saved copy" in guard({})
    assert "changed after the save" in guard({rel: "0" * 64})
    assert len(scene.uv.calls) == 3  # each call ran the retire copy first


def test_unterminated_fragment_retires(scene):
    path = scene.worktree("done", 0, 1)
    with open(scene.source("done"), "ab") as handle:
        handle.write(b'{"v":1,"event":"ask')  # a crash in the middle of a line
    full = scene.source("done").read_bytes()
    committed = full[: full.rfind(b"\n") + 1]
    assert committed != full

    assert scene.world.run("retire", "done", "--apply") == 0

    assert not path.exists()
    assert (
        scene.saved("done").read_bytes() == full
    )  # the fragment stays in the verified save
    assert (
        scene.mirror("done").read_bytes() == committed
    )  # and is neither copied nor compared
    assert len(scene.uv.calls) == 3 and len(scene.retired()) == 2


def test_a_removal_refused_after_the_clear_leaves_missing_evidence_and_annotates_nothing(
    wc, scene, capsys
):
    path = scene.worktree("done", 0, 1)

    def refuse_removal(argv, cwd):
        if argv[1:3] == ["worktree", "remove"]:
            return wc.Result(1, "", "fatal: refused")
        return None

    scene.world.runner.replies["git"] = refuse_removal

    assert scene.world.run("retire", "done", "--apply") == 69

    assert "removal refused" in capsys.readouterr().out
    # step 5 failed after step 4 cleared the saved files: still registered, no source, a mirror
    assert str(path) in git_in(scene.world.repo.main, "worktree", "list", "--porcelain")
    assert not scene.source("done").exists() and scene.mirror("done").exists()
    assert len(read_source(scene.mirror("done")).events) == 2
    source = Source("done", path)
    got = ds.read_registered(source, Checkout(scene.coord))
    assert [p.reason for p in got.file_problems] == [
        "missing_source"
    ]  # missing evidence (Task 3)
    assert fold([("done", got)]).complete is False
    # nothing was annotated: the worktree is not retired
    assert not scene.coordinator_file.exists() and len(scene.uv.calls) == 2


# -- launched by absolute path under uv run --no-project ---------------------------------------------


# Loads the script by its absolute path (so its ``__file__`` is that path and its checkout is found
# from it) and calls ``main`` with a fake /proc: on a real one, a process of this user whose folder
# cannot be read counts as "inside" every worktree, and keeps it.
DRIVER = (
    "import runpy, sys\n"
    "ns = runpy.run_path(sys.argv[1], run_name='worktree_cleanup_launched')\n"
    "sys.exit(ns['main'](sys.argv[3:], proc_root=sys.argv[2]))\n"
)


def write_stub(path: Path, body: str) -> Path:
    path.write_text("#!/bin/sh\n" + body, encoding="utf-8")
    path.chmod(0o755)
    return path


def test_the_script_launched_by_absolute_path_runs_retire_copy_from_its_own_checkout(
    tmp_path, throwaway_repo, evidence_bare
):
    """Runs the script itself, from an empty folder outside the checkout, the way ``/sc:worktrees``
    runs it, with stand-ins for ``orca``, ``gh``, ``git fetch`` and a recording ``uv`` shim."""
    uv = shutil.which("uv")
    assert uv and tmp_path.resolve() in throwaway_repo.root.resolve().parents
    repo = throwaway_repo
    coord = repo.add_worktree("Coordinator")
    gone = repo.add_worktree("gone")
    write(gone / ".dev" / "tasks" / "note.md", "note\n")
    source = gone / ".dev" / "decisions" / "gone.jsonl"
    for n in (0, 1):
        assert append(source, asked(n), by=BY).ok
    launch = tmp_path / "empty-launch-folder"
    launch.mkdir()
    assert ROOT.resolve() not in launch.resolve().parents
    bin_dir, log = tmp_path / "bin", tmp_path / "uv-calls.log"
    bin_dir.mkdir()
    listed = {"id": "r1", "path": str(repo.main), "displayName": "example"}
    replies = {
        "repo list": {"repos": [listed]},
        "worktree ps": {"worktrees": []},
        "worktree list": {"worktrees": []},
        "reference list": {"references": []},
    }
    arms = "".join(
        f"  '{key}') echo '{json.dumps({'ok': True, 'result': result})}';;\n"
        for key, result in replies.items()
    )
    write_stub(bin_dir / "orca", f'case "$1 $2" in\n{arms}esac\n')
    write_stub(
        bin_dir / "gh",
        'case "$1 $2" in\n  "pr list") echo "[]";;\n  *) exit 1;;\nesac\n',
    )
    real_git = shutil.which("git")
    write_stub(  # no network: the fetch of the stand-in origin does nothing
        bin_dir / "git",
        'for a in "$@"; do if [ "$a" = fetch ]; then exit 0; fi; done\n'
        f'exec "{real_git}" "$@"\n',
    )
    for tool in ("tar", "xargs"):
        (bin_dir / tool).symlink_to(shutil.which(tool))

    def shim(mode: str) -> None:
        """``uv`` on the script's PATH: log the call and its folder, then run the real uv or fail."""
        body = f'echo "$(pwd -P)|$*" >> "{log}"\n'
        body += f'exec "{uv}" "$@"\n' if mode == "real" else "exit 3\n"
        write_stub(bin_dir / "uv", body)

    env = {
        **os.environ,
        "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
        "RUN_EVIDENCE_REPO": str(evidence_bare),
        "RUN_EVIDENCE_DIR": str(tmp_path / "evidence-clone"),
        "WORKTREE_CLEANUP_IDLE_DAYS": "0",
        "GIT_TERMINAL_PROMPT": "0",
    }
    env.pop("VIRTUAL_ENV", None)

    proc = str(
        make_fake_proc(tmp_path / "proc", {})
    )  # no process is "inside": see DRIVER

    def launch_script(*args, path=None):
        return subprocess.run(
            [uv, "run", "--no-project", "--python", sys.executable, "python", "-c", DRIVER,
             str(SCRIPT), proc, *args, "--out", str(tmp_path / "out")],
            cwd=launch, env={**env, "PATH": path or env["PATH"]},
            capture_output=True, text=True, timeout=240, check=False,
        )  # fmt: skip

    # a nonzero exit refuses the removal, before the save
    shim("fail")
    refused = launch_script("retire", "gone", "--as", "abandoned", "--apply")
    assert refused.returncode == 69, refused.stdout + refused.stderr
    assert "ledger not copied: retire-copy exit 3" in refused.stdout
    assert gone.exists() and source.exists()
    # a missing command refuses it too: a PATH without uv (the launcher is started by absolute path)
    (bin_dir / "uv").unlink()
    absent = launch_script(
        "retire", "gone", "--as", "abandoned", "--apply", path=str(bin_dir)
    )
    assert absent.returncode == 69, absent.stdout + absent.stderr
    assert "ledger not copied: retire-copy exit 127" in absent.stdout
    assert gone.exists() and source.exists()
    # with this checkout's own uv the retire copy runs, and the worktree goes
    shim("real")
    log.write_text("")
    done = launch_script("retire", "gone", "--as", "abandoned", "--apply")
    assert done.returncode == 0, done.stdout + done.stderr
    assert not gone.exists()
    calls = [line.split("|", 1) for line in log.read_text().splitlines()]
    assert (
        len(calls) == 3
    )  # the pre-check, the final compare, and the annotation after the removal
    wt = str(gone)
    for folder, args in calls:
        assert args.startswith(
            f"run --project {ROOT} --no-sync superclaude asks retire-copy {wt}"
        )
        assert (
            Path(folder) == repo.main.resolve()
        )  # the main checkout, not the empty start folder
        assert Path(folder) != launch.resolve()
    assert calls[2][1].endswith(" --annotate") and not calls[0][1].endswith(
        "--annotate"
    )
    mirror = coord / ".dev" / "decisions" / "gone.jsonl"
    assert read_source(mirror).events and len(read_source(mirror).events) == 2
    retired = [
        e for e in read_source(coord / ".dev" / "decisions" / "Coordinator.jsonl").events
        if e["event"] == "source_retired"
    ]  # fmt: skip
    assert len(retired) == 2
    assert not launch.joinpath(".dev").exists() and not list(launch.iterdir())
