"""``superclaude secret-scan`` with a stand-in scanner that knows the planted values."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli import secret_scan
from superclaude.cli.main import main

sys.path.insert(0, str(Path(__file__).parent))
from test_auggie_review_secret_scan import fake_key, fake_token  # noqa: E402

TOKEN, OTHER, THIRD = fake_token(11), fake_token(12), fake_token(13)
KEY = fake_key(14)
KEY_LINE = KEY.splitlines()[3]
PLANTED = [TOKEN, OTHER, THIRD, KEY]
MARK = "[REDACTED]"


def stand_in(values=PLANTED, fail_on: bytes | None = None):
    def scan(data: bytes):
        if fail_on and fail_on in data:
            raise RuntimeError(f"cannot scan {TOKEN}")
        found = []
        for value in values:
            raw, at = value.encode(), 0
            while (at := data.find(raw, at)) >= 0:
                line = data.count(b"\n", 0, at) + 1
                found.append((at, at + len(raw), line, "planted"))
                at += len(raw)
        return found

    return scan


@pytest.fixture
def scanner(monkeypatch):
    def use(scan=None, available=True):
        monkeypatch.setattr(
            secret_scan,
            "_load_scanner",
            lambda: (scan or stand_in()) if available else None,
        )

    use()
    return use


def git(repo: Path, *args: str) -> str:
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    for who in ("AUTHOR", "COMMITTER"):
        env[f"GIT_{who}_NAME"], env[f"GIT_{who}_EMAIL"] = "t", "t@example.invalid"
    return subprocess.run(
        ["git", *args], cwd=repo, env=env, check=True, capture_output=True, text=True
    ).stdout.strip()


class Repo:
    """A base commit, then a head commit that adds and removes planted values."""

    def __init__(self, root: Path):
        self.root = root
        git(root, "init", "-q")
        self.write("app.py", f'import os\nold = "{OTHER}"\nkeep = "{THIRD}"\nx = 1\n')
        self.write("caller.py", f'# helper_name\nKEY = """\n{KEY}\n"""\n')
        self.base = self.save()
        self.write(
            "app.py",
            f'import os\nkeep = "{THIRD}"\nx = 1\n'
            f'é = "é {TOKEN}"; b = "{TOKEN}"\ndef helper_name(): pass\n',
        )
        self.head = self.save()
        self.evidence = root / ".dev" / "evidence" / "run"
        self.evidence.mkdir(parents=True)
        (self.evidence.parent / ".gitignore").write_text("*\n")
        self.report = self.evidence / "scan.json"

    def write(self, name: str, text: str) -> None:
        (self.root / name).write_bytes(text.encode())

    def save(self) -> str:
        git(self.root, "add", "-A")
        git(self.root, "commit", "-qm", "c")
        return git(self.root, "rev-parse", "HEAD")

    def collect(self, what: str, *extra: str, pinned: bool = True):
        refs = ["--base", self.base] + (["--head", self.head] if pinned else [])
        args = ["secret-scan", "collect", what, "--evidence", str(self.evidence)]
        return CliRunner().invoke(
            main, args + ["--report", str(self.report), *refs, *extra]
        )

    def listed(self, *rows: str) -> str:
        path = self.evidence / "paths.tsv"
        path.write_text("".join(f"{row}\n" for row in rows))
        return str(path)

    def saved(self) -> str:
        return "".join(
            path.read_text("utf-8", "replace")
            for path in sorted(self.evidence.rglob("*"))
            if path.is_file()
        )

    def names(self) -> str:
        path = self.evidence / "names.txt"
        path.write_text("helper_name\n")
        return str(path)


@pytest.fixture
def repo(tmp_path, monkeypatch) -> Repo:
    monkeypatch.chdir(tmp_path)
    return Repo(tmp_path)


def no_value(text: str) -> None:
    for value in [*PLANTED, KEY_LINE]:
        assert value not in text


def report(repo: Repo) -> dict:
    return json.loads(repo.report.read_text())


def test_collect_writes_only_masked_files_and_labels_each_hit(
    repo, scanner, monkeypatch
):
    replace = os.replace

    def checked(source, target):
        no_value(Path(source).read_text("utf-8", "replace"))
        replace(source, target)

    monkeypatch.setattr(os, "replace", checked)
    results = [
        repo.collect("diff"),
        repo.collect("copies", "--list", repo.listed("M\tapp.py")),
        repo.collect("search", "--names", repo.names()),
    ]
    for result in results:
        assert result.exit_code == 0, result.output
        no_value(result.output)
    no_value(repo.saved())
    diff = (repo.evidence / "diff.patch").read_text()
    assert f'+é = "é {MARK}"; b = "{MARK}"' in diff and f'-old = "{MARK}"' in diff
    found = {(f["path"], f["line"], f["label"]) for f in report(repo)["findings"]}
    assert ("app.py", 4, "added") in found
    assert ("app.py", 2, "removed") in found
    assert ("app.py", 2, "context") in found
    assert report(repo)["state"] == "completed"


def test_search_masks_a_key_fragment_of_an_unchanged_file(repo, scanner):
    result = repo.collect("search", "--names", repo.names())
    assert result.exit_code == 0, result.output
    text = (repo.evidence / "name-search.txt").read_text()
    assert "caller.py" in text and MARK in text
    no_value(text)


def test_a_hunk_fragment_and_a_lone_header_do_not_leak_or_blank(repo, scanner):
    lines = KEY.splitlines()
    repo.write("caller.py", f'KEY = """\n{KEY}\n"""\n')
    repo.base = repo.save()
    repo.write("caller.py", f'KEY = """\n{KEY}\n"""  # changed\n')
    repo.write("a_header.py", "# " + lines[0] + "\n")
    repo.write("z_after.py", "kept = 'ordinary text'\n")
    repo.head = repo.save()
    assert repo.collect("diff").exit_code == 0
    diff = (repo.evidence / "diff.patch").read_text()
    assert lines[-2] not in diff and "ordinary text" in diff


def test_crlf_overlap_and_snapshot(repo, scanner):
    scanner(stand_in([TOKEN, TOKEN[5:], KEY]))
    repo.write("win.txt", f'a\r\nt = "{TOKEN}"\r\nok = "<your-token>"\r\n')
    repo.base = ""
    args = ["secret-scan", "collect", "copies", "--evidence", str(repo.evidence)]
    args += ["--report", str(repo.report), "--list", repo.listed("win.txt")]
    result = CliRunner().invoke(main, args)
    assert result.exit_code == 0, result.output
    copy = (repo.evidence / "0001.txt").read_bytes()
    assert copy == f'a\r\nt = "{MARK}"\r\nok = "<your-token>"\r\n'.encode()
    assert {f["label"] for f in report(repo)["findings"]} == {"file"}
    assert "0001.txt\tworktree\twin.txt" in (repo.evidence / "manifest.tsv").read_text()


def test_every_form_of_a_multiline_value_is_masked():
    forms = secret_scan._variants(KEY.encode())
    copied = f"    {KEY_LINE}\n" + json.dumps({"quote": KEY})
    masked = secret_scan._replace_values(copied.encode(), forms).decode()
    assert not [line for line in KEY.splitlines()[1:-1] if line in masked]


def test_a_later_call_keeps_hits_and_refuses_a_changed_file(repo, scanner):
    assert repo.collect("diff", pinned=False).exit_code == 0
    first = report(repo)["hits"]
    listed = repo.listed("M\tcaller.py")
    assert repo.collect("copies", "--list", listed, pinned=False).exit_code == 0
    assert all(hit in report(repo)["hits"] for hit in first)
    for change in (
        lambda: repo.write("app.py", "gone\n"),
        (repo.root / "app.py").unlink,
    ):
        change()
        before = repo.saved()
        result = repo.collect("copies", "--list", listed, pinned=False)
        assert result.exit_code == secret_scan.CHANGED, result.output
        assert repo.saved() == before
        no_value(result.output)


def test_a_raising_scanner_saves_placeholders_and_no_value(repo, scanner):
    scanner(stand_in(fail_on=b"helper_name"))
    result = repo.collect("copies", "--list", repo.listed("M\tapp.py", "M\tcaller.py"))
    assert result.exit_code == secret_scan.FAILED, result.output
    assert "RuntimeError" in result.output
    no_value(result.output + repo.saved())
    rows = (repo.evidence / "0001.txt").read_text().split("\n")
    assert rows == ["[NOT SCANNED]"] * 5 + [""]  # one for each line of app.py
    assert repo.collect("diff").exit_code == secret_scan.FAILED
    no_value(repo.saved())


def test_an_interrupted_collect_leaves_no_file(repo, scanner):
    def stop(data):
        raise KeyboardInterrupt

    scanner(stop)
    before = repo.saved()
    assert repo.collect("diff").exit_code != 0
    assert repo.saved() == before


def test_missing_library_unscanned_file_and_failed_git_differ(repo, scanner):
    scanner(available=False)
    result = repo.collect("diff")
    assert result.exit_code == secret_scan.NOT_AVAILABLE
    no_value(repo.saved())
    repo.report.unlink()
    scanner()
    os.symlink("app.py", repo.root / "link.py")
    listed = repo.listed("A\tlink.py")
    result = repo.collect("copies", "--list", listed, pinned=False)
    assert result.exit_code == secret_scan.INCOMPLETE, result.output
    repo.base = "no-such-commit"
    assert repo.collect("diff").exit_code == secret_scan.FAILED_GIT


def test_evidence_folder_outside_dev_evidence_is_refused(repo, scanner):
    repo.evidence = repo.root
    assert repo.collect("diff").exit_code == 2


def test_outputs_replaces_only_named_files(tmp_path, scanner):
    mine, theirs = tmp_path / "REVIEW.md", tmp_path / "user.env"
    mine.write_text(f"quote {TOKEN}\n")
    theirs.write_text(f"X={OTHER}\n")
    args = ["secret-scan", "outputs", "--dir", str(tmp_path), "--wrote", str(mine)]
    for _ in range(2):
        result = CliRunner().invoke(main, args)
        assert result.exit_code == secret_scan.HITS, result.output
        no_value(result.output + mine.read_text())
        assert theirs.read_text() == f"X={OTHER}\n"
    theirs.unlink()
    assert CliRunner().invoke(main, args).exit_code == 0


def test_outputs_is_not_clean_when_it_cannot_scan(tmp_path, scanner):
    (tmp_path / "a.md").write_text("fine\n")
    args = ["secret-scan", "outputs", "--dir", str(tmp_path)]
    os.symlink("a.md", tmp_path / "b.md")
    assert CliRunner().invoke(main, args).exit_code == secret_scan.INCOMPLETE
    scanner(stand_in(fail_on=b"fine"))
    result = CliRunner().invoke(main, args)
    assert result.exit_code == secret_scan.INCOMPLETE
    no_value(result.output)
    scanner(available=False)
    assert CliRunner().invoke(main, args).exit_code == secret_scan.NOT_AVAILABLE


def test_help_lists_the_command_without_the_library():
    code = (
        "import sys; sys.modules['kingfisher_sdk'] = None\n"
        "from superclaude.cli.main import main\n"
        "main(['--help'])\n"
    )
    done = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert done.returncode == 0 and "secret-scan" in done.stdout
    code = code.replace("['--help']", "['secret-scan', 'check']")
    done = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert done.returncode == secret_scan.NOT_AVAILABLE


@pytest.mark.skipif(shutil.which("strace") is None, reason="strace is not installed")
def test_real_library_collect_connects_nowhere_and_starts_only_git(repo, tmp_path):
    pytest.importorskip("kingfisher_sdk")
    trace = repo.evidence / "trace.txt"
    command = ["strace", "-f", "--seccomp-bpf", "-e", "trace=%network,execve"]
    command += ["-o", str(trace), sys.executable, "-m", "superclaude.cli.main"]
    command += ["secret-scan", "collect", "diff", "--evidence", str(repo.evidence)]
    command += ["--report", str(repo.report), "--base", repo.base, "--head", repo.head]
    done = subprocess.run(command, cwd=repo.root, capture_output=True, text=True)
    if done.returncode != 0 and "ptrace" in done.stderr.lower():
        pytest.skip("tracing is not permitted here")
    assert done.returncode == 0, done.stderr
    no_value(done.stdout + done.stderr + (repo.evidence / "diff.patch").read_text())
    lines = trace.read_text(errors="replace").splitlines()
    assert not [line for line in lines if "AF_INET" in line]
    started = [ln for ln in lines if 'execve("' in ln and ln.endswith("= 0")]
    assert all('/git"' in line for line in started[1:])


def test_a_value_found_elsewhere_is_masked_in_the_first_saved_file(repo, scanner):
    def scan(data: bytes):  # detects only in the file that gives it context
        return stand_in()(data) if b"context" in data else []

    scanner(scan)
    repo.write("bare.txt", f"{TOKEN}\n")
    repo.write("other.txt", f"context helper_name {TOKEN}\n")
    repo.head = repo.save()
    assert repo.collect("copies", "--list", repo.listed("A\tbare.txt")).exit_code == 0
    assert (repo.evidence / "0001.txt").read_text() == f"{MARK}\n"
    assert repo.collect("search", "--names", repo.names()).exit_code == 0
    assert TOKEN not in repo.saved()


def test_outputs_is_not_clean_when_a_folder_cannot_be_listed(tmp_path, scanner):
    closed = tmp_path / "closed"
    closed.mkdir()
    (closed / "a.md").write_text(TOKEN)
    closed.chmod(0)
    try:
        if os.access(closed, os.R_OK):
            pytest.skip("this user reads every folder")
        args = ["secret-scan", "outputs", "--dir", str(tmp_path)]
        result = CliRunner().invoke(main, args)
        assert result.exit_code == secret_scan.INCOMPLETE, result.output
    finally:
        closed.chmod(0o700)


def test_a_work_tree_diff_runs_no_filter_program(repo, scanner):
    marker = repo.root / ".dev" / "ran"
    git(repo.root, "config", "filter.x.clean", f"touch '{marker}'; cat")
    git(repo.root, "config", "filter.x.process", f"touch '{marker}'")
    repo.write(".gitattributes", "app.py filter=x\n")
    repo.write("app.py", "changed helper_name\n")
    git(repo.root, "config", "color.ui", "always")
    git(repo.root, "config", "diff.suppressBlankEmpty", "true")
    git(repo.root, "config", "grep.column", "true")
    assert repo.collect("diff", pinned=False).exit_code == 0
    assert repo.collect("search", "--names", repo.names(), pinned=False).exit_code == 0
    assert not marker.exists()


def test_a_moved_submodule_is_not_scanned_instead_of_failing(repo, scanner):
    git(repo.root, "update-index", "--add", "--cacheinfo", f"160000,{'1' * 40},sub")
    git(repo.root, "commit", "-qm", "sub")
    repo.head = git(repo.root, "rev-parse", "HEAD")
    result = repo.collect("diff")
    assert result.exit_code == secret_scan.INCOMPLETE, result.output
    assert "[NOT SCANNED]" in (repo.evidence / "diff.patch").read_text()


def test_a_short_last_line_of_a_multiline_value_is_masked_as_a_line():
    forms = secret_scan._variants(b"first-long-line-of-it\nq7Zk=")
    masked = secret_scan._replace_values(b"    q7Zk=\nkeep q7Zk= here\n", forms)
    assert masked == f"    {MARK}\nkeep q7Zk= here\n".encode()


def test_a_value_in_a_file_with_an_unusual_name_still_counts(repo, scanner):
    repo.write("page[id].py", f't = "{TOKEN}"\n')
    repo.head = repo.save()
    for _ in range(2):
        result = repo.collect("diff")
        assert result.exit_code == secret_scan.INCOMPLETE, result.output
    no_value(repo.saved())


def test_a_short_value_line_is_masked_behind_a_diff_marker_and_a_search_name(
    repo, scanner
):
    value = "first-long-line-of-it\nq7Zk="
    scanner(stand_in([value]))
    repo.write("key.txt", value + "\n")
    repo.write("copy.txt", "    q7Zk= helper_name\n    q7Zk=\n")
    repo.head = repo.save()
    assert repo.collect("diff").exit_code == 0
    assert repo.collect("search", "--names", repo.names()).exit_code == 0
    rows = repo.saved().splitlines()
    assert not [row for row in rows if row.rstrip().endswith((" q7Zk=", "+q7Zk="))]


def test_an_unreviewed_unusual_file_never_makes_the_scan_incomplete(repo, scanner):
    repo.write("page[id].py", f't = "{TOKEN}"\n')
    repo.base = repo.save()
    repo.write("app.py", "x = 2\n")
    repo.head = repo.save()
    for _ in range(2):
        result = repo.collect("diff")
        assert result.exit_code == 0, result.output


def test_an_unusual_file_shown_after_the_first_look_counts_as_not_scanned(
    repo, scanner
):
    repo.write("page[id].py", f'def helper_name(): pass\nt = "{TOKEN}"\n')
    repo.base = repo.save()
    repo.write("app.py", "x = 2\n")
    repo.head = repo.save()
    assert repo.collect("diff").exit_code == 0  # loads it, not yet reviewed
    result = repo.collect("search", "--names", repo.names())
    assert result.exit_code == secret_scan.INCOMPLETE, result.output
    assert report(repo)["unscanned"] == ["new:page[id].py"]
    no_value(repo.saved())


def test_a_hit_in_a_file_the_search_only_shows_is_not_a_finding(repo, scanner):
    repo.write("other.py", f'def helper_name(): pass\nt = "{TOKEN}"\n')
    repo.base = repo.save()
    repo.write("app.py", "x = 2\n")
    repo.head = repo.save()
    assert repo.collect("diff").exit_code == 0
    assert repo.collect("search", "--names", repo.names()).exit_code == 0
    assert "other.py" in (repo.evidence / "name-search.txt").read_text()
    assert "other.py" not in {f["path"] for f in report(repo)["findings"]}
    no_value(repo.saved())
    listed = repo.listed("M\tother.py")
    assert repo.collect("copies", "--list", listed).exit_code == 0
    assert "other.py" in {f["path"] for f in report(repo)["findings"]}


def test_a_new_copy_never_reuses_the_number_of_a_present_one(repo, scanner):
    for name in ("0001.txt", "0003.txt"):
        (repo.evidence / name).write_text("kept\n")
    listed = repo.listed("M\tapp.py")
    assert repo.collect("copies", "--list", listed).exit_code == 0
    assert (repo.evidence / "0003.txt").read_text() == "kept\n"
    assert (repo.evidence / "0004.txt").exists()


def test_committed_files_are_sized_first_and_read_in_batches(repo, monkeypatch):
    repo.write("big.txt", "a" * 400)
    repo.write("one.txt", "b" * 60)
    repo.write("two.txt", "c" * 60)
    repo.head = repo.save()
    monkeypatch.setattr(secret_scan, "_MAX_BYTES", 200)
    monkeypatch.setattr(secret_scan, "_BATCH_BYTES", 100)
    real, batches = secret_scan._git, []

    def seen(*args, **kwargs):
        out = real(*args, **kwargs)
        if args == ("cat-file", "--batch"):
            batches.append(len(out))
        return out

    monkeypatch.setattr(secret_scan, "_git", seen)
    names = ("one.txt", "big.txt", "gone", "two.txt")
    found = list(secret_scan._committed_blobs([f"{repo.head}:{n}" for n in names]))
    assert found == [b"b" * 60, None, None, b"c" * 60]
    assert len(batches) == 2 and max(batches) < 200


def test_line_numbers_hold_when_git_is_set_to_join_hunks(repo, scanner):
    rows = ["a = 1", "b = 2", "c = 3", "d = 4", "e = 5", f'f = "{TOKEN}"']
    repo.write("joined.py", "\n".join(rows) + "\n")
    repo.base = repo.save()
    repo.write("joined.py", "\n".join(["a = 0", *rows[1:5], "f = 6"]) + "\n")
    repo.head = repo.save()
    git(repo.root, "config", "diff.interHunkContext", "20")
    assert repo.collect("diff").exit_code == 0
    found = {(f["path"], f["line"], f["label"]) for f in report(repo)["findings"]}
    assert ("joined.py", 6, "removed") in found


def test_a_patch_over_the_limit_is_refused_and_nothing_is_saved(
    repo, scanner, monkeypatch
):
    monkeypatch.setattr(secret_scan, "_BATCH_BYTES", 20)
    before = repo.saved()
    result = repo.collect("diff")
    assert result.exit_code == secret_scan.FAILED_GIT, result.output
    assert "too large" in result.output and repo.saved() == before


def test_a_repeated_file_is_scanned_once_and_the_total_is_capped(
    repo, scanner, monkeypatch
):
    seen = []

    def scan(data: bytes):
        seen.append(data)
        return stand_in()(data)

    scanner(scan)
    for name in ("r1.txt", "r2.txt", "r3.txt"):
        repo.write(name, "same words\n")
    repo.head = repo.save()
    assert repo.collect("diff").exit_code == 0
    assert seen.count(b"same words\n") < 3 * 2  # once in the sweep, once as saved
    repo.report.unlink()
    monkeypatch.setattr(secret_scan, "_SWEEP_BYTES", 30)
    before = repo.saved()
    result = repo.collect("diff")
    assert result.exit_code == secret_scan.FAILED_GIT, result.output
    assert "too large to scan" in result.output and repo.saved() == before


def test_a_replaced_body_under_an_unchanged_first_line_is_added_and_removed(
    repo, scanner
):
    old = "header-line-kept\nold-body-of-the-secret"
    new = old.replace("old-body", "new-body")
    scanner(stand_in([old, new]))
    repo.write("multi.txt", old + "\n")
    repo.base = repo.save()
    repo.write("multi.txt", new + "\n")
    repo.head = repo.save()
    assert repo.collect("diff").exit_code == 0
    found = {(f["line"], f["label"]) for f in report(repo)["findings"]}
    assert found == {(1, "added"), (1, "removed")}


def test_content_that_makes_the_scanner_raise_is_tried_once_in_the_sweep(repo, scanner):
    seen = []

    def scan(data: bytes):
        seen.append(data)
        if data == b"bad words\n":
            raise RuntimeError("boom")
        return stand_in()(data)

    scanner(scan)
    for name in ("r1.txt", "r2.txt", "r3.txt"):
        repo.write(name, "bad words\n")
    repo.base = repo.save()
    repo.write("app.py", "x = 2\n")
    repo.head = repo.save()
    assert repo.collect("diff").exit_code == secret_scan.FAILED
    assert seen.count(b"bad words\n") == 1
