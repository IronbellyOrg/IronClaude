import os
import subprocess
import sys
import time
from pathlib import Path

import common
import pytest

PACKAGE = {"src/superclaude/__init__.py": "", "src/superclaude/pytest_plugin.py": ""}
TOKEN = "ANTHROPIC_AUTH_TOKEN"


@pytest.fixture
def check():
    # Imported inside, as the other check tests do.
    from fix_removed import check

    return check


def git(repo, *args):
    done = subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                          capture_output=True, text=True, env=common.git_env(), check=True)
    return done.stdout


def put(repo, files):
    """Write each file; None deletes it, ("link", target) makes a link, ("exec", text) sets the executable bit."""
    for name, content in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.is_symlink() or path.exists():
            path.unlink()
        if content is None:
            continue
        if isinstance(content, tuple) and content[0] == "link":
            path.symlink_to(content[1])
            continue
        executable = isinstance(content, tuple)
        path.write_text(content[1] if executable else content, encoding="utf-8")
        path.chmod(0o755 if executable else 0o644)


def make(tmp_path, before, after, package=PACKAGE):
    """A made-up repository of two commits; returns it and the commit that stands for the fix."""
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    for files, message in (({**package, **before}, "before"), (after, "fix")):
        put(repo, files)
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", message)
    return repo, git(repo, "rev-parse", "HEAD").strip()


def test_copies_have_no_remote_and_the_source_is_only_read(check, tmp_path):
    repo, case = make(tmp_path, {"src/a.py": "1"}, {"src/a.py": "2"})
    head, status = git(repo, "rev-parse", "HEAD"), git(repo, "status", "--porcelain")
    with common.box() as box:
        kept, removed = check.clone(case, box / "with", repo), check.clone(case, box / "without", repo)
        check.remove_fix(removed, case)
        assert git(kept, "remote") == git(removed, "remote") == ""
        assert (kept / "src/a.py").read_text() == "2" and (removed / "src/a.py").read_text() == "1"
    assert (git(repo, "rev-parse", "HEAD"), git(repo, "status", "--porcelain")) == (head, status)


def test_every_file_outside_tests_records_and_documents_is_restored(check, tmp_path):
    before = {"src/a.py": "1", "src/gone.py": "old", "src/é [1].py": "e", "run.sh": ("exec", "echo 1"),
              "src/kind": "a file", "tests/test_a.py": "1", ".dev/note": "1", "README.md": "1"}
    after = {"src/a.py": "2", "src/gone.py": None, "src/é [1].py": "f", "src/new/added.py": "n", "run.sh": ("exec", "echo 2"),
             "src/kind": ("link", "a.py"), "tests/test_a.py": "2", ".dev/note": "2", "README.md": "2"}
    repo, case = make(tmp_path, before, after)
    with common.box() as box:
        copy = check.clone(case, box / "without", repo)
        check.remove_fix(copy, case)
        read = {name: (copy / name).read_text(encoding="utf-8") for name in before if name != "run.sh"}
        assert read == {**{n: v for n, v in before.items() if n != "run.sh"}, "tests/test_a.py": "2",
                        ".dev/note": "2", "README.md": "2"}
        assert not (copy / "src/new").exists() and not (copy / "src/kind").is_symlink()
        assert (copy / "run.sh").read_text() == "echo 1" and os.access(copy / "run.sh", os.X_OK)


def test_an_import_from_outside_the_copy_marks_the_case_broken(check, tmp_path):
    repo, case = make(tmp_path, {"src/a.py": "1"}, {"src/a.py": "2"}, package={})
    with common.box() as box:
        row = check.probe(case, check.clone(case, box / "with", repo), box, 60)
    assert row["state"] == "broken" and "outside the copy" in row["reason"]
    common.write_row(tmp_path / "rows.jsonl", row)


def test_a_case_that_starts_with_a_dash_is_refused(check, tmp_path):
    with common.box() as box, pytest.raises(ValueError, match="refused"):
        check.clone("--upload-pack=x", box / "with", tmp_path)


def test_copied_code_gets_no_token_and_its_own_folders(check, tmp_path, monkeypatch):
    monkeypatch.setenv(TOKEN, "not-a-real-value")
    shown = [sys.executable, "-c", f"import os; print(os.environ.get('{TOKEN}', 'absent'))"]
    with common.box() as box:
        assert check.launch(shown, tmp_path, box, box / "out.txt", 60) == 0
        assert (box / "out.txt").read_text().strip() == "absent"
        first, second = check.environment(tmp_path, box), check.environment(tmp_path, box)
    assert first["PYTHONPATH"] == str(tmp_path / "src")
    assert len({first["HOME"], first["TMPDIR"], second["HOME"], second["TMPDIR"]}) == 4
    assert first["PYTHONDONTWRITEBYTECODE"] == first["UV_OFFLINE"] == "1"


BROKEN_ADD = "def add(a, b):\n    return a - b\n"
FIXED_ADD = "def add(a, b):\n    return a + b\n"
HEAD = "from superclaude.calc import add\n\n\n"
REAL = HEAD + "def test_add():\n    assert add(2, 2) == 4\n"
EMPTY = HEAD + "def test_add():\n    assert True\n"


def judge(check, tmp_path, tests, before=None, after=None, limit=None, fixed=FIXED_ADD):
    """The row of a made-up fix whose commit adds the given test files."""
    repo, case = make(tmp_path, {"src/superclaude/calc.py": BROKEN_ADD, **(before or {})},
                      {"src/superclaude/calc.py": fixed, **(after or {}), **tests})
    with common.box() as box:
        row = check.run(case, box, repo, limit)
    common.write_row(tmp_path / "rows.jsonl", row)
    return row, repo, case


def test_a_real_test_proves_the_fix(check, tmp_path):
    row, _, _ = judge(check, tmp_path, {"tests/test_calc.py": REAL})
    assert (row["state"], row["outcome"], row["flags"]) == ("ok", "proved", [])


def test_a_test_that_always_passes_is_flagged(check, tmp_path):
    row, repo, case = judge(check, tmp_path, {"tests/test_calc.py": EMPTY})
    assert (row["state"], row["outcome"], len(row["flags"])) == ("ok", "not_proved", 1)
    assert git(repo, "diff", f"{case}^1", case, "--", row["flags"][0]["where"])


def test_a_missing_name_is_inconclusive(check, tmp_path):
    test = "from superclaude import calc\n\n\ndef test_new():\n    assert calc.double(2) == 4\n"
    row, _, _ = judge(check, tmp_path, {"tests/test_new.py": test},
                      after={"src/superclaude/calc.py": FIXED_ADD + "\ndef double(a):\n    return 2 * a\n"})
    assert (row["state"], row["outcome"], row["flags"]) == ("ok", "inconclusive", [])


def test_a_file_that_cannot_load_does_not_hide_another(check, tmp_path):
    late = "from superclaude.later import VALUE\n\n\ndef test_value():\n    assert VALUE\n"
    row, _, _ = judge(check, tmp_path, {"tests/test_calc.py": REAL, "tests/test_later.py": late},
                      after={"src/superclaude/later.py": "VALUE = 1\n"})
    assert row["outcome"] == "proved"


def test_a_parametrized_test_in_a_class_is_matched(check, tmp_path):
    test = ("import pytest\n" + HEAD + "class TestAdd:\n    @pytest.mark.parametrize('a', [1, 2])\n"
            "    def test_add(self, a):\n        assert add(a, a) == 2 * a\n")
    row, _, _ = judge(check, tmp_path, {"tests/unit/test_calc.py": test})
    assert row["outcome"] == "proved"


def test_a_file_left_in_home_or_tmpdir_proves_nothing(check, tmp_path):
    marker = ("import os\nfrom pathlib import Path\n\n\ndef test_marker():\n"
              "    for name in ('HOME', 'TMPDIR'):\n        path = Path(os.environ[name]) / 'marker'\n"
              "        assert not path.exists()\n        path.write_text('x')\n")
    row, _, _ = judge(check, tmp_path, {"tests/test_marker.py": marker})
    assert row["outcome"] == "not_proved"


@pytest.mark.parametrize("test, reason", [
    ("import pytest\n\n\n@pytest.mark.skip\ndef test_later():\n    pass\n", "no selected test passes"),
    (None, "no changed test"),
])
def test_cases_with_nothing_to_judge_are_left_out(check, tmp_path, test, reason):
    row, _, _ = judge(check, tmp_path, {"tests/test_x.py": test} if test else {"tests/notes.md": "x"})
    assert (row["state"], row["outcome"]) == ("left_out", "none") and reason in row["reason"]


def test_a_run_past_the_limit_is_left_out_and_leaves_no_process(check, tmp_path):
    pid = tmp_path / "pid"
    slow = ("import subprocess, sys, time\n\n\ndef test_slow():\n"
            "    child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\n"
            f"    open({str(pid)!r}, 'w').write(str(child.pid))\n    time.sleep(60)\n")
    row, _, _ = judge(check, tmp_path, {"tests/test_slow.py": slow}, limit=5)
    assert row["state"] == "left_out" and "time limit" in row["reason"]
    status = Path("/proc") / pid.read_text() / "status"
    for _ in range(100):
        if not status.exists() or "State:\tZ" in status.read_text():
            break
        time.sleep(0.05)
    else:
        pytest.fail("the child of the stopped run is still alive")


def test_a_run_that_writes_no_result_file_is_broken(check, tmp_path):
    setup = "from superclaude import calc\n\ncalc.double\n"
    row, _, _ = judge(check, tmp_path, {"tests/test_calc.py": REAL, "tests/conftest.py": setup},
                      after={"src/superclaude/calc.py": FIXED_ADD + "\ndef double(a):\n    return 2 * a\n"})
    assert row["state"] == "broken" and "exit 4" in row["reason"]


def test_prepare_still_stops_by_name(check):
    import proof

    with pytest.raises(ValueError, match="the prepare step for fix_removed is not written yet"):
        proof.prepare("fix_removed", common.ROOT)


def test_an_import_that_hides_its_path_marks_the_case_broken(check, tmp_path):
    quiet = {**PACKAGE, "src/superclaude/pytest_plugin.py": "import io\nimport sys\n\nsys.stdout = io.StringIO()\n"}
    repo, case = make(tmp_path, {"src/a.py": "1"}, {"src/a.py": "2"}, package=quiet)
    with common.box() as box:
        row = check.probe(case, check.clone(case, box / "with", repo), box, 60)
    assert row and row["state"] == "broken" and "did not report" in row["reason"]


@pytest.mark.parametrize("changed, where", [
    (["scripts/run.sh"], "scripts/run.sh"),
    (["scripts/a.sh", "scripts/b.sh"], "scripts"),
    (["scripts/a.sh", ".github/w.yml"], "."),
])
def test_the_flag_location_covers_the_removed_files(check, tmp_path, changed, where):
    row, repo, case = judge(check, tmp_path, {"tests/test_calc.py": EMPTY}, after={name: "x" for name in changed}, fixed=BROKEN_ADD)
    assert row["outcome"] == "not_proved"
    assert row["flags"][0]["where"] == where and git(repo, "diff", f"{case}^1", case, "--", where)
