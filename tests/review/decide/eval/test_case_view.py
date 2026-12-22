"""Tests for `case_view`: scoring a study whose `study.json` sets `case_dir` (issue 917).

No model call, no network. The unit tests use plain folders; the end-to-end tests run the real
`runner.score_main` and `score.score_study` on the synthetic study of `test_runner_judge`, with
its cases and keys moved into a sibling folder.
"""

from __future__ import annotations

import contextlib
import dataclasses
import fcntl
import io
import json
import os
import shutil
import sys
from pathlib import Path

import pytest

FIX = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(FIX))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import runner_fakes as fk  # noqa: E402
import test_runner as base  # noqa: E402
import test_runner_judge as tj  # noqa: E402

from superclaude.cli.review.decide.eval import (  # noqa: E402
    case_view as cv,
)
from superclaude.cli.review.decide.eval import (  # noqa: E402
    runner,
    runner_env,
    score,
)

env = base.env  # the shared fixture
T1B, T3 = base.T1B, base.T3


# ---------------------------------------------------------------- the helper alone


def names(folder):
    """What is in a study folder, without the lock file a view leaves behind (as a run does)."""
    return sorted(p.name for p in folder.iterdir() if p.name != "supervisor.lock")


@pytest.fixture
def folders(tmp_path):
    private = tmp_path / "study"
    case_root = tmp_path / "dev"
    for name in ("cases", "keys"):
        (case_root / name).mkdir(parents=True)
        (case_root / name / f"{name}.txt").write_text("x", encoding="utf-8")
    private.mkdir()
    return private, case_root


def test_no_case_dir_means_no_link(tmp_path):
    (tmp_path / "study").mkdir()
    with cv.case_view(tmp_path / "study", tmp_path / "study"):
        assert names(tmp_path / "study") == []
    with cv.case_view(tmp_path / "study", tmp_path / "x" / ".." / "study"):
        assert names(tmp_path / "study") == []


def test_two_overlapping_views_cannot_remove_each_others_links(folders):
    """The second view exits with E-LOCKED and leaves the first one's links alone; once the
    first has finished, a new view can start."""
    private, case_root = folders
    with cv.case_view(private, case_root):
        with pytest.raises(runner_env.SupervisorLocked) as exc:
            with cv.case_view(private, case_root):
                pytest.fail("the second view must not start")  # pragma: no cover
        assert exc.value.code == "E-LOCKED"
        assert (private / "cases").is_symlink() and (private / "keys").is_symlink()
    assert not (private / "cases").exists() and not (private / "keys").exists()
    with cv.case_view(private, case_root):
        assert (private / "cases").is_symlink()


def test_a_running_supervisor_blocks_a_view(folders):
    """A `run` holds the same study lock, so a score does not link folders under it."""
    private, case_root = folders
    fd = os.open(private / "supervisor.lock", os.O_RDWR | os.O_CREAT, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)  # what Supervisor.acquire does
        with pytest.raises(runner_env.SupervisorLocked):
            with cv.case_view(private, case_root):
                pytest.fail("the view must not start")  # pragma: no cover
        assert not (private / "cases").exists()  # nothing was linked
    finally:
        os.close(fd)


def test_the_links_exist_only_inside_the_block(folders):
    private, case_root = folders
    with cv.case_view(private, case_root):
        for name in ("cases", "keys"):
            assert (private / name).is_symlink()
            assert os.readlink(private / name) == str(case_root / name)
            assert (private / name / f"{name}.txt").read_text() == "x"
    assert names(private) == []
    assert (case_root / "cases" / "cases.txt").is_file()  # the target is untouched
    assert (case_root / "keys" / "keys.txt").is_file()


def test_an_error_inside_the_block_still_removes_the_links(folders):
    private, case_root = folders
    with pytest.raises(SystemExit):
        with cv.case_view(private, case_root):
            sys.exit(1)
    assert names(private) == []


def test_a_leftover_own_link_is_reused_and_removed(folders):
    private, case_root = folders
    os.symlink(case_root / "cases", private / "cases", target_is_directory=True)
    with cv.case_view(private, case_root):
        assert (private / "cases").is_symlink() and (private / "keys").is_symlink()
    assert names(private) == []


@pytest.mark.parametrize(
    "kind", ["folder", "empty-folder", "file", "other-link", "dangling"]
)
def test_any_other_entry_is_refused_and_nothing_is_deleted(folders, tmp_path, kind):
    private, case_root = folders
    mine = private / "keys"
    if kind == "folder":
        mine.mkdir()
        (mine / "k.key.json").write_text("{}", encoding="utf-8")
    elif kind == "empty-folder":
        mine.mkdir()
    elif kind == "file":
        mine.write_text("not a folder", encoding="utf-8")
    elif kind == "other-link":
        (tmp_path / "elsewhere").mkdir()
        os.symlink(tmp_path / "elsewhere", mine, target_is_directory=True)
    else:
        os.symlink(tmp_path / "nowhere", mine)
    before = names(private)
    with pytest.raises(runner_env.RunnerError) as exc:
        with cv.case_view(private, case_root):
            raise AssertionError("the block must not run")
    assert exc.value.code == "E-CASE-VIEW" and "keys" in str(exc.value)
    assert "move it away" in str(exc.value)
    assert names(private) == before  # no `cases` link either
    assert os.path.lexists(mine)
    if kind == "folder":
        assert (mine / "k.key.json").is_file()


@pytest.mark.parametrize("missing", ["cases", "keys"])
def test_a_case_root_without_the_folders_is_refused(folders, missing):
    private, case_root = folders
    shutil.rmtree(case_root / missing)
    with pytest.raises(runner_env.RunnerError) as exc:
        with cv.case_view(private, case_root):
            raise AssertionError("the block must not run")
    assert exc.value.code == "E-CASE-VIEW" and missing in str(exc.value)
    assert names(private) == []


def test_a_failure_on_the_second_link_removes_the_first(folders, monkeypatch):
    private, case_root = folders
    real = os.symlink
    seen: list[str] = []

    def flaky(src, dst, *a, **k):
        seen.append(Path(dst).name)
        if len(seen) == 2:
            raise OSError("no space")
        return real(src, dst, *a, **k)

    monkeypatch.setattr(os, "symlink", flaky)
    with pytest.raises(OSError):
        with cv.case_view(private, case_root):
            raise AssertionError("the block must not run")
    assert seen == ["cases", "keys"] and names(private) == []


def test_only_a_link_that_is_still_ours_is_removed(folders):
    private, case_root = folders
    with cv.case_view(private, case_root):
        (private / "keys").unlink()
        (private / "keys").mkdir()  # someone put a real folder there during the block
        (private / "keys" / "mine.txt").write_text("keep", encoding="utf-8")
    assert (private / "keys" / "mine.txt").read_text() == "keep"
    assert not (private / "cases").exists()


def test_the_helper_names_no_scorer_module():
    """No scorer module imports `case_view`, so the frozen closure and its hashes do not see it."""
    from superclaude.cli.review.decide.eval import freeze

    closure = freeze.scorer_closure(freeze.PACKAGE_ROOT)
    assert not any(name.endswith(".case_view") for name in closure)
    assert not any(name.endswith(".runner") for name in closure)


# ---------------------------------------------------------------- end to end through score_main


def relocate(env_) -> Path:
    """Move `cases/` and `keys/` of the synthetic study into `<tmp>/dev` and set `case_dir`."""
    case_root = env_.tmp / "dev"
    case_root.mkdir()
    for name in ("cases", "keys"):
        shutil.move(str(env_.root / name), str(case_root / name))
    cfg = json.loads((env_.root / "study.json").read_text(encoding="utf-8"))
    cfg["case_dir"] = "dev"
    (env_.root / "study.json").write_text(json.dumps(cfg), encoding="utf-8")
    return case_root


def finished_study(env_) -> list[str]:
    """Run and judge the synthetic study the normal way; returns the score command line."""
    env_.fakes.script = tj.picks_script()
    env_.fakes.delay = 0
    env_.build(arms=[T1B, T3], n_cases=3, repeats=3, pilot=False)
    (env_.root / "calibration.json").write_text(
        json.dumps(
            {
                "schema": "decide-eval-calibration/1",
                "freeze_root": fk.ROOT,
                "passed": True,
            }
        )
    )
    assert env_.run() == 0
    assert fk.invoke(runner.judge_main, env_.args()) == 0
    return ["--study", str(env_.root), "--private", str(env_.root), "--isolation-ok"]


def in_process_entry(seen: list[dict[str, bool]], root: Path):
    def entry(argv, cwd):  # what `frozen_entry.py score` does, in this process
        if "score" not in argv[5:]:
            return 0, json.dumps({"modules": [str(cwd / "superclaude/x.py")]}), ""
        seen.append({n: (root / n).is_symlink() for n in ("cases", "keys")})
        opts = dict(
            zip(argv[argv.index("score") + 1 :: 2], argv[argv.index("score") + 2 :: 2])
        )
        flags = set(argv)
        err = io.StringIO()
        try:
            with contextlib.redirect_stderr(err):
                score.score_study(
                    opts["--study"], opts["--freeze-root"],
                    calibration_passed="--calibration-passed" in flags, isolation_ok="--isolation-ok" in flags,
                    public_dir=opts.get("--public-dir"), now="2026-12-18T12:00:00Z",
                )  # fmt: skip
        except SystemExit as exc:
            return int(exc.code or 0), "", err.getvalue()
        return 0, "{}", ""

    return entry


def test_a_case_dir_study_is_scored_and_the_links_are_gone_afterwards(env, capsys):
    cmd = finished_study(env)
    case_root = relocate(env)
    seen: list[dict[str, bool]] = []
    env.fakes.entry_hook = in_process_entry(seen, env.root)
    assert fk.invoke(runner.score_main, cmd) == 0
    assert seen == [{"cases": True, "keys": True}]  # the scorer saw the links
    scores = json.loads((env.root / "scores/scores.json").read_text())
    assert scores["n"] == 3 and scores["freeze_root"] == fk.ROOT
    assert not os.path.lexists(env.root / "cases") and not os.path.lexists(
        env.root / "keys"
    )
    assert len(list((case_root / "cases").glob("*.public.json"))) == 3
    assert len(list((case_root / "keys").glob("*.key.json"))) == 3
    capsys.readouterr()
    assert fk.invoke(runner.score_main, cmd) == 1  # the scorer's own guard still holds
    assert "E-ALREADY-SCORED" in capsys.readouterr().err
    assert not os.path.lexists(env.root / "cases")


def test_without_the_view_the_same_study_stops_at_the_audit(env, monkeypatch, capsys):
    cmd = finished_study(env)
    relocate(env)
    monkeypatch.setattr(runner, "case_view", lambda *a: contextlib.nullcontext())
    assert fk.invoke(runner.score_main, cmd) == 1
    assert "E-NOTHING-AUDITED" in capsys.readouterr().err
    assert not (env.root / "scores").exists()


def test_an_owner_words_hit_still_blocks_scoring_through_the_view(env, capsys):
    cmd = finished_study(env)
    relocate(env)
    prompt = next(env.root.glob("runs/**/prompt.txt"))
    prompt.write_text(
        prompt.read_text(encoding="utf-8") + f"\n{fk.OWNER_WORDS} c01\n",
        encoding="utf-8",
    )
    assert fk.invoke(runner.score_main, cmd) == 1
    assert "E-AUDIT-HIT" in capsys.readouterr().err
    assert not os.path.lexists(env.root / "keys")  # the links are removed on a refusal


def test_a_failing_scorer_still_removes_the_links(env, capsys):
    cmd = finished_study(env)
    relocate(env)

    def entry(argv, cwd):
        if "score" not in argv[5:]:
            return 0, json.dumps({"modules": [str(cwd / "superclaude/x.py")]}), ""
        return 1, "", "boom"

    env.fakes.entry_hook = entry
    assert fk.invoke(runner.score_main, cmd) == 1
    assert "E-SCORE" in capsys.readouterr().err
    assert not os.path.lexists(env.root / "cases")


def test_a_private_keys_folder_is_refused_before_any_scorer_call(env, capsys):
    cmd = finished_study(env)
    relocate(env)
    (env.root / "keys").mkdir()
    (env.root / "keys" / "c01.key.json").write_text("{}", encoding="utf-8")
    calls_before = len(env.fakes.entry_calls)
    assert fk.invoke(runner.score_main, cmd) == 1
    assert "E-CASE-VIEW" in capsys.readouterr().err
    assert len(env.fakes.entry_calls) == calls_before
    assert not (env.root / "scores").exists()
    assert (env.root / "keys" / "c01.key.json").is_file()  # nothing deleted
    assert not os.path.lexists(env.root / "cases")


@pytest.mark.skipif(shutil.which("uv") is None, reason="uv is not on PATH")
def test_the_real_frozen_entry_scores_a_case_dir_study_through_the_links(env, capsys):
    """The in-process hook never starts the subprocess; this one runs `uv run ... frozen_entry.py`."""
    cmd = finished_study(env)
    relocate(env)
    env.deps = dataclasses.replace(env.deps, entry_runner=runner_env._run_entry)
    code = fk.invoke(runner.score_main, cmd)
    out = capsys.readouterr()
    assert code == 0, out.err
    scores = json.loads((env.root / "scores/scores.json").read_text())
    assert scores["n"] == 3 and scores["freeze_root"] == fk.ROOT
    assert not os.path.lexists(env.root / "cases")
    assert not os.path.lexists(env.root / "keys")


def test_a_study_without_case_dir_never_gets_a_link(env):
    cmd = finished_study(env)
    seen: list[dict[str, bool]] = []
    env.fakes.entry_hook = in_process_entry(seen, env.root)
    assert fk.invoke(runner.score_main, cmd) == 0
    assert seen == [{"cases": False, "keys": False}]
    assert (env.root / "cases").is_dir() and not (env.root / "cases").is_symlink()
