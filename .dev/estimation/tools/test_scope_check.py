"""Tests of the final scope check: a synthetic git repository for each rule, and the throwaway file under ``src/``."""
import os
import subprocess
from pathlib import Path

import pytest

from tools import scope_check as sc

ROOT = Path(__file__).resolve().parents[3]
PKG = ".dev/tasks/to-do/PKG-1"
GIT = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null"]


def run(repo, *args):
    done = subprocess.run([*GIT, "-C", str(repo), *args], capture_output=True, text=True, check=False)
    assert done.returncode == 0, done.stderr
    return done.stdout


def put(repo, rel, text="x\n"):
    path = Path(repo) / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def save_baseline(repo, package=PKG):
    """What Task 1 does: save the three baseline files in the package's artifacts folder (after the repository is set up)."""
    folder = Path(repo) / package / "artifacts"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "base-commit.txt").write_text(run(repo, "rev-parse", "HEAD"), encoding="utf-8")
    (folder / "untracked-baseline.txt").write_text(run(repo, "ls-files", "--others", "--exclude-standard"), encoding="utf-8")
    (folder / "ignored-baseline.txt").write_text(run(repo, "ls-files", "--others", "--ignored", "--exclude-standard", "--", ".claude"),
                                                 encoding="utf-8")
    return folder


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    run(root, "init", "-q")
    put(root, ".gitignore", ".claude/\n")
    put(root, "src/a.py", "a = 1\n")
    put(root, "docs/memory/reflect/m.md", "m\n")
    put(root, ".dev/estimation/tools/t.py", "t = 1\n")
    put(root, "keep.txt")
    run(root, "add", "-A")
    run(root, "commit", "-q", "-m", "init")
    put(root, "old-untracked.txt", "was here before the plan\n")      # untracked at the baseline
    put(root, ".claude/old.md", "ignored before the plan\n")           # ignored at the baseline
    return root


def outside(result):
    return result["outside"]


def test_clean_work_passes(repo):
    folder = save_baseline(repo)
    put(repo, ".dev/estimation/evidence/x.md")
    put(repo, f"{PKG}/artifacts/t1.log")
    put(repo, ".dev/reflect/run/REPORT.md")
    put(repo, "docs/memory/reflect/m.md", "changed by the review tooling\n")
    result = sc.check(repo, folder)
    assert result["passed"] and not outside(result)
    assert any("RESULT: PASS" in line for line in sc.report(result))


def test_a_tracked_change_recorded_in_the_tracked_baseline_is_left_out_but_still_printed_and_a_new_one_still_fails(repo):
    put(repo, ".dev/tasks/archive/old/x.md", "staged before the plan started\n")
    run(repo, "add", ".dev/tasks/archive/old/x.md")
    folder = save_baseline(repo)
    result = sc.check(repo, folder)
    assert not result["passed"] and ".dev/tasks/archive/old/x.md" in result["outside"]        # without the fourth file it fails
    (folder / sc.TRACKED_BASELINE_FILE).write_text(".dev/tasks/archive/old/x.md\n", encoding="utf-8")
    result = sc.check(repo, folder)
    assert result["passed"] and result["tracked_baseline_left_out"] == [".dev/tasks/archive/old/x.md"]
    text = "\n".join(sc.report(result))
    assert ".dev/tasks/archive/old/x.md" in text and "RESULT: PASS" in text                     # never hidden
    put(repo, "src/a.py", "a = 2\n")                                                           # a change made after the baseline
    result = sc.check(repo, folder)
    assert not result["passed"] and result["outside"] == ["src/a.py"]


def test_a_modified_tracked_file_outside_the_places_is_named(repo):
    folder = save_baseline(repo)
    put(repo, "src/a.py", "a = 2\n")
    result = sc.check(repo, folder)
    assert not result["passed"] and outside(result) == ["src/a.py"]
    assert result["listed"]["src/a.py"] == [sc.KIND_TRACKED]


def test_a_new_untracked_file_outside_is_named_and_the_baseline_one_is_not(repo):
    folder = save_baseline(repo)
    put(repo, "src/new.py")
    put(repo, "tests/test_new.py")
    result = sc.check(repo, folder)
    assert outside(result) == ["src/new.py", "tests/test_new.py"]
    assert "old-untracked.txt" not in result["listed"]  # in the untracked baseline, so subtracted


def test_a_new_ignored_file_under_claude_is_named_and_the_baseline_one_is_not(repo):
    folder = save_baseline(repo)
    put(repo, ".claude/skills/s/SKILL.md")
    result = sc.check(repo, folder)
    assert outside(result) == [".claude/skills/s/SKILL.md"]
    assert result["listed"][".claude/skills/s/SKILL.md"] == [sc.KIND_IGNORED]
    assert ".claude/old.md" not in result["listed"]


def test_the_diff_is_against_the_saved_commit_not_head(repo):
    folder = save_baseline(repo)
    put(repo, "src/a.py", "a = 3\n")
    run(repo, "add", "-A")
    run(repo, "commit", "-q", "-m", "work")  # HEAD moves; the saved commit does not
    result = sc.check(repo, folder)
    assert "src/a.py" in outside(result)


def test_a_deleted_tracked_file_is_listed(repo):
    folder = save_baseline(repo)
    (repo / "keep.txt").unlink()
    assert sc.check(repo, folder)["outside"] == ["keep.txt"]


def test_a_path_in_the_baseline_that_is_a_tracked_change_now_is_listed_in_the_second_section_and_still_fails(repo):
    folder = save_baseline(repo)
    run(repo, "add", "old-untracked.txt")  # untracked at the baseline, staged since
    put(repo, "src/a.py", "a = 4\n")
    result = sc.check(repo, folder)
    assert result["proven"] == ["old-untracked.txt"] and result["unexplained"] == ["src/a.py"]
    assert not result["passed"]
    text = "\n".join(sc.report(result))
    assert sc.SECOND_SECTION in text and sc.FIRST_SECTION in text
    second = text.split(sc.SECOND_SECTION)[1]
    assert "old-untracked.txt" in second and "src/a.py" not in second
    assert "RESULT: FAIL" in text


def test_the_second_section_only_holds_paths_the_baseline_files_prove(repo):
    folder = save_baseline(repo)
    put(repo, "src/a.py", "a = 5\n")
    result = sc.check(repo, folder)
    assert result["proven"] == [] and result["unexplained"] == ["src/a.py"]


def test_the_package_may_be_finished_into_the_done_folder(repo):
    folder = save_baseline(repo)
    put(repo, ".dev/tasks/done/PKG-1/progress.md")
    put(repo, ".dev/tasks/to-do/PKG-2/progress.md")  # another package is not this package
    assert sc.check(repo, folder)["outside"] == [".dev/tasks/to-do/PKG-2/progress.md"]


def test_is_allowed_normalises_the_path_and_refuses_escapes():
    places = sc.FIXED_PLACES
    assert sc.is_allowed(".dev/estimation/x.py", places)
    assert not sc.is_allowed(".dev/estimation/../../src/x.py", places)
    assert not sc.is_allowed("../outside.txt", places)
    assert not sc.is_allowed("/etc/passwd", places)
    assert not sc.is_allowed(".dev/estimation", places)  # the folder itself is not a file inside it
    assert not sc.is_allowed(".dev/estimation-other/x.py", places)


def test_unquote_reads_the_c_style_form_git_prints():
    assert sc.unquote("plain/path.txt") == "plain/path.txt"
    assert sc.unquote('"a\\tb"') == "a\tb"
    assert sc.unquote('"caf\\303\\251.txt"') == "café.txt"
    assert sc.unquote('"say \\"hi\\".txt"') == 'say "hi".txt'


def test_a_missing_or_bad_baseline_is_a_named_error_and_exit_2(repo, capsys):
    folder = save_baseline(repo)
    (folder / "ignored-baseline.txt").unlink()
    with pytest.raises(sc.ScopeError, match="ignored-baseline.txt"):
        sc.check(repo, folder)
    assert sc.main(["--repo", str(repo), "--baseline", str(folder)]) == 2
    assert "could not run" in capsys.readouterr().out
    (folder / "ignored-baseline.txt").write_text("", encoding="utf-8")
    (folder / "base-commit.txt").write_text("main\n", encoding="utf-8")
    with pytest.raises(sc.ScopeError, match="40-character"):
        sc.check(repo, folder)


def test_a_commit_that_git_does_not_know_is_a_named_error(repo):
    folder = save_baseline(repo)
    (folder / "base-commit.txt").write_text("0" * 40 + "\n", encoding="utf-8")
    with pytest.raises(sc.ScopeError, match="git diff"):
        sc.check(repo, folder)


def test_main_prints_each_path_outside_and_exits_1(repo, capsys):
    folder = save_baseline(repo)
    put(repo, "plugins/p.json")
    assert sc.main(["--repo", str(repo), "--baseline", str(folder)]) == 1
    out = capsys.readouterr().out
    assert "plugins/p.json" in out and "RESULT: FAIL" in out
    (repo / "plugins" / "p.json").unlink()
    assert sc.main(["--repo", str(repo), "--baseline", str(folder)]) == 0


# ---- the throwaway file under src/ of the real checkout ----

LIVE_BASELINE = ROOT / sc.DEFAULT_BASELINE


@pytest.mark.skipif(not (LIVE_BASELINE / "base-commit.txt").is_file() or not (ROOT / "src").is_dir(),
                    reason="the saved baseline or src/ is not in this checkout")
def test_a_throwaway_file_under_src_makes_the_real_check_fail_and_is_named_and_then_removed():
    throwaway = ROOT / "src" / f"scope_check_throwaway_{os.getpid()}.txt"
    rel = throwaway.relative_to(ROOT).as_posix()
    before = sc.check(ROOT)
    assert rel not in before["outside"]
    try:
        throwaway.write_text("throwaway file made by test_scope_check.py\n", encoding="utf-8")
        during = sc.check(ROOT)
        assert not during["passed"]
        assert rel in during["outside"] and rel in during["unexplained"]
        assert during["listed"][rel] == [sc.KIND_UNTRACKED]
        assert any(rel in line for line in sc.report(during))
        assert set(during["outside"]) - set(before["outside"]) == {rel}  # it is the only new path
    finally:
        throwaway.unlink(missing_ok=True)
    assert not throwaway.exists()
    after = sc.check(ROOT)
    assert rel not in after["outside"] and after["outside"] == before["outside"]


def test_a_throwaway_file_under_src_fails_a_clean_synthetic_repository_and_is_removed(repo):
    folder = save_baseline(repo)
    assert sc.check(repo, folder)["passed"]
    throwaway = repo / "src" / "throwaway.txt"
    try:
        throwaway.write_text("x\n", encoding="utf-8")
        result = sc.check(repo, folder)
        assert not result["passed"] and result["outside"] == ["src/throwaway.txt"]
        assert sc.main(["--repo", str(repo), "--baseline", str(folder)]) == 1
    finally:
        throwaway.unlink(missing_ok=True)
    assert not throwaway.exists()
    assert sc.check(repo, folder)["passed"]
