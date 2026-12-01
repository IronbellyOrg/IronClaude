"""Tests for the two guard scripts of /sc:issue --create (issue 963 review).

``judge_guard.py`` detects a judging agent writing outside its one output file
(the Write tool cannot be limited to a path). ``comment_scan.py`` scans the
related comment for secret-like text before it is posted. Both are contract tests
of the scripts; they do not prove how a model behaves.
"""

import importlib.util
import json
import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "src/superclaude/skills/sc-issue-protocol/scripts"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


guard = _load("judge_guard")
scan = _load("comment_scan")
ALLOWED = ".dev/issues/draft-x/related-issues.md"


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


@pytest.fixture()
def repo(tmp_path, monkeypatch):
    work = tmp_path / "work"
    work.mkdir()
    _git(work, "init", "-q")
    _git(work, "config", "user.email", "t@example.test")
    _git(work, "config", "user.name", "t")
    (work / "src").mkdir()
    (work / "src/app.py").write_text("print('a')\n", encoding="utf-8")
    (work / "notes.md").write_text("notes\n", encoding="utf-8")
    _git(work, "add", "-A")
    _git(work, "commit", "-q", "-m", "base")
    draft = work / ".dev/issues/draft-x"
    draft.mkdir(parents=True)
    (draft / "scout.md").write_text("scout\n", encoding="utf-8")
    monkeypatch.chdir(work)
    return work


def _run(*argv: str, capsys):
    code = guard.main(list(argv))
    return code, capsys.readouterr().out.strip()


def _snapshot(repo: Path, capsys) -> Path:
    before = repo.parent / "before.json"
    code, _ = _run("snapshot", "--out", str(before), capsys=capsys)
    assert code == 0
    return before


def _check(repo: Path, before: Path, capsys):
    return _run("check", "--before", str(before), "--allowed", ALLOWED, capsys=capsys)


def test_writing_only_the_allowed_file_is_ok(repo, capsys):
    before = _snapshot(repo, capsys)
    (repo / ALLOWED).write_text("rulings\n", encoding="utf-8")
    assert _check(repo, before, capsys) == (0, "judge guard: ok")


def test_nothing_written_is_ok(repo, capsys):
    before = _snapshot(repo, capsys)
    assert _check(repo, before, capsys) == (0, "judge guard: ok")


def test_a_changed_tracked_file_is_caught(repo, capsys):
    before = _snapshot(repo, capsys)
    (repo / ALLOWED).write_text("rulings\n", encoding="utf-8")
    (repo / "src/app.py").write_text("print('owned')\n", encoding="utf-8")
    code, out = _check(repo, before, capsys)
    assert code == 1
    assert out == f"judge guard: changed outside {ALLOWED}: src/app.py"


def test_a_new_file_next_to_the_output_is_caught(repo, capsys):
    before = _snapshot(repo, capsys)
    (repo / ".dev/issues/draft-x/extra.md").write_text("x\n", encoding="utf-8")
    code, out = _check(repo, before, capsys)
    assert code == 1 and out.endswith(".dev/issues/draft-x/extra.md")


def test_a_deleted_tracked_file_is_caught(repo, capsys):
    before = _snapshot(repo, capsys)
    (repo / "notes.md").unlink()
    code, out = _check(repo, before, capsys)
    assert code == 1 and out.endswith("notes.md")


def test_a_file_changed_again_after_the_snapshot_is_caught(repo, capsys):
    (repo / "src/app.py").write_text("print('mine')\n", encoding="utf-8")
    before = _snapshot(repo, capsys)
    (repo / "src/app.py").write_text("print('judge')\n", encoding="utf-8")
    code, out = _check(repo, before, capsys)
    assert code == 1 and out.endswith("src/app.py")


def test_a_file_that_was_already_changed_and_stays_is_not_reported(repo, capsys):
    (repo / "src/app.py").write_text("print('mine')\n", encoding="utf-8")
    before = _snapshot(repo, capsys)
    (repo / ALLOWED).write_text("rulings\n", encoding="utf-8")
    assert _check(repo, before, capsys)[0] == 0


def test_the_snapshot_file_itself_is_exempt(repo, capsys):
    before = repo / ".dev/issues/draft-x/judge-before.json"
    assert _run("snapshot", "--out", str(before), capsys=capsys)[0] == 0
    (repo / ALLOWED).write_text("rulings\n", encoding="utf-8")
    assert _check(repo, before, capsys)[0] == 0


def test_an_absolute_allowed_path_works(repo, capsys):
    before = _snapshot(repo, capsys)
    (repo / ALLOWED).write_text("rulings\n", encoding="utf-8")
    code, out = _run(
        "check",
        "--before",
        str(before),
        "--allowed",
        str(repo / ALLOWED),
        capsys=capsys,
    )
    assert (code, out) == (0, "judge guard: ok")


def test_the_output_names_paths_only_never_file_text(repo, capsys):
    before = _snapshot(repo, capsys)
    (repo / "src/app.py").write_text("SECRETMARK-do-this\n", encoding="utf-8")
    _, out = _check(repo, before, capsys)
    assert "SECRETMARK" not in out


def test_a_guard_that_ignores_changes_would_fail_these_tests(repo, capsys, monkeypatch):
    """The check can fail: a guard whose comparison is blind reports ok for a change."""
    before = _snapshot(repo, capsys)
    (repo / "src/app.py").write_text("print('owned')\n", encoding="utf-8")
    monkeypatch.setattr(guard, "differences", lambda b, a, allowed: [])
    assert _check(repo, before, capsys) == (0, "judge guard: ok")
    monkeypatch.undo()
    assert _check(repo, before, capsys)[0] == 1


def test_outside_a_git_checkout_exit_is_2(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
    code, out = _run("snapshot", "--out", str(tmp_path / "s.json"), capsys=capsys)
    assert code == 2 and out.startswith("judge guard: could not read the checkout")


def test_the_snapshot_holds_digests_not_text(repo, capsys):
    (repo / "src/app.py").write_text("SECRETMARK-in-file\n", encoding="utf-8")
    before = _snapshot(repo, capsys)
    data = json.loads(before.read_text(encoding="utf-8"))
    assert "SECRETMARK" not in before.read_text(encoding="utf-8")
    assert re.fullmatch(r"[0-9a-f]{64}", data["src/app.py"])


# --- comment_scan.py -----------------------------------------------------------------


def _scan(tmp_path, text, capsys):
    path = tmp_path / "related-comment.md"
    path.write_text(text, encoding="utf-8")
    code = scan.main(["--file", str(path)])
    return code, capsys.readouterr().out.strip()


@pytest.mark.parametrize(
    ("text", "kind"),
    [
        ("token " + "gh" + "p_" + "A" * 36, "github token"),
        ("key AK" + "IA" + "A" * 16, "cloud key"),
        ("-----BEGIN RSA PRIVATE KEY-----", "private key"),
        ("password: hunter2", "assignment"),
        ("the password is hunter2", "assignment"),
        ("API_KEY=abcd1234", "assignment"),
        ("Authorization: Bearer " + "a" * 24, "bearer"),
        ("postgres://user:pass@db.example.test/x", "url credentials"),
    ],
)
def test_secret_like_text_is_caught_and_never_echoed(text, kind, tmp_path, capsys):
    code, out = _scan(tmp_path, f"New work overlaps this issue.\n\n{text}\n", capsys)
    assert code == 1
    assert out == f"comment scan: secret-like text ({kind})"
    assert "hunter2" not in out and "pass@" not in out


def test_an_ordinary_comment_passes(tmp_path, capsys):
    text = (
        "New work described with a create command overlaps this issue: protect the "
        "master branch with rulesets.\n\nWhat the new description adds:\n\n"
        "- tag rules and bypass actors\n- a password reset flow is out of scope\n\n"
        "Source: /sc:issue --create 0123456789abcdef\n"
    )
    assert _scan(tmp_path, text, capsys) == (0, "comment scan: ok")


def test_a_missing_file_exits_2(tmp_path, capsys):
    code = scan.main(["--file", str(tmp_path / "none.md")])
    assert code == 2 and "could not read" in capsys.readouterr().out


def test_a_scanner_with_no_patterns_would_pass_a_secret(tmp_path, capsys, monkeypatch):
    """The check can fail: with the patterns removed the same text is not caught."""
    monkeypatch.setattr(scan, "_COMPILED", {})
    assert _scan(tmp_path, "password: hunter2\n", capsys)[0] == 0
