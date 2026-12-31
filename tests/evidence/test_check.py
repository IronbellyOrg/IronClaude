"""``superclaude evidence check`` and where it finds the rules."""

from __future__ import annotations

import os
import shutil
import subprocess
import time

import pytest

from .cli_repo import CLI, POLICY, SCRIPTS

PKG = ".dev/tasks/to-do/pkg"
DONE = ".dev/tasks/done/pkg"
BIG = "a log line\n" * 1001


def _refused(result, *paths):
    assert result.exit_code == 1, result.output
    assert [line.split()[1] for line in result.output.splitlines()] == list(paths)
    assert "a log line" not in result.output


def _allowed(result):
    assert (result.exit_code, result.output) == (0, "")


def _range(repo, base, head="HEAD"):
    return repo.run("check", "--range", f"{base}...{head}")


def test_staged_is_the_index_against_head_even_before_the_first_commit(repo):
    repo.write(f"{PKG}/artifacts/t1.log", BIG)
    _allowed(repo.run("check", "--staged"))  # not staged yet
    repo.git("add", "-A")
    _refused(repo.run("check", "--staged"), f"{PKG}/artifacts/t1.log")
    repo.commit()
    _allowed(repo.run("check", "--staged"))
    repo.git("rm", "-q", f"{PKG}/artifacts/t1.log")
    _allowed(repo.run("check", "--staged"))  # a deletion


def test_a_damaged_summary_header_is_refused_and_a_captured_one_is_not(repo):
    out = f"{PKG}/artifacts/t1.md"
    owner = ("--owner", "pkg", "--", "echo", "hello")
    result = repo.run("capture", "--kind", "command", "--out", out, *owner)
    assert result.exit_code == 0, result.output
    repo.git("add", out)
    _allowed(repo.run("check", "--staged"))
    path = repo.path / out
    path.write_text(path.read_text().replace("complete: yes", "complete: maybe"))
    repo.git("add", out)
    result = repo.run("check", "--staged")
    assert result.exit_code == 1, result.output
    assert result.output.startswith(
        f"EVIDENCE-H1: {out} summary header: bad-complete-line; "
    )


def test_a_file_added_then_deleted_in_a_range_is_refused(repo):
    base = repo.commit()
    log = repo.write(f"{PKG}/artifacts/t1.log", BIG)
    repo.commit()
    log.unlink()
    repo.commit()
    _refused(_range(repo, base), f"{PKG}/artifacts/t1.log")
    _allowed(_range(repo, "HEAD~1"))  # only the deletion


def test_exclude_leaves_out_only_the_commits_that_ref_has(repo):
    base = repo.commit()
    repo.write(f"{PKG}/artifacts/released.log", BIG)
    repo.git("update-ref", "refs/remotes/origin/other", repo.commit())
    args = ("check", f"--range={base}...HEAD", "--exclude=refs/remotes/origin/other")
    _refused(_range(repo, base), f"{PKG}/artifacts/released.log")
    _allowed(repo.run(*args))
    repo.write(f"{PKG}/artifacts/mine.log", BIG + "mine\n")
    repo.commit()
    result = repo.run(*args)
    _refused(result, f"{PKG}/artifacts/mine.log")
    assert "released.log" not in result.output
    missing = repo.run(*args, "--exclude=refs/remotes/origin/nope")
    assert missing.exit_code == 2, missing.output
    assert missing.output.startswith("E-EVIDENCE-CHECK ")
    assert repo.run("check", "--staged", "--exclude=HEAD").exit_code == 2


def test_a_whole_package_move_is_allowed_and_a_copy_is_checked(repo):
    repo.write(f"{PKG}/artifacts/a b.log", BIG)
    repo.write(f"{PKG}/progress.md", "x\n")
    base = repo.commit()
    (repo.path / DONE).parent.mkdir(parents=True)
    (repo.path / PKG).rename(repo.path / DONE)
    repo.git("add", "-A")
    _allowed(repo.run("check", "--staged"))
    repo.commit()
    _allowed(_range(repo, base))
    repo.write(f"{PKG}/artifacts/copy.log", BIG)
    repo.commit()
    _refused(_range(repo, base), f"{PKG}/artifacts/copy.log")


def test_moving_one_file_of_a_package_is_not_a_package_move(repo):
    repo.write(f"{PKG}/artifacts/t1.log", BIG)
    repo.write(f"{PKG}/progress.md", "x\n")
    repo.commit()
    repo.write(f"{DONE}/artifacts/t1.log", BIG)
    (repo.path / f"{PKG}/artifacts/t1.log").unlink()
    repo.git("add", "-A")
    _refused(repo.run("check", "--staged"), f"{DONE}/artifacts/t1.log")


def test_a_move_that_drops_the_rest_of_the_package_is_refused(repo):
    repo.write(f"{PKG}/artifacts/t1.log", BIG)
    repo.write(f"{PKG}/progress.md", "x\n")
    base = repo.commit()
    repo.write(f"{DONE}/artifacts/t1.log", BIG)
    (repo.path / f"{PKG}/artifacts/t1.log").unlink()
    (repo.path / f"{PKG}/progress.md").unlink()  # deleted, not moved
    repo.git("add", "-A")
    _refused(repo.run("check", "--staged"), f"{DONE}/artifacts/t1.log")
    repo.commit()
    _refused(_range(repo, base), f"{DONE}/artifacts/t1.log")


def test_a_force_added_spool_file_is_refused(repo):
    repo.write(".gitignore", ".dev/evidence/\n")
    repo.write(".dev/evidence/pkg/x.log", "one\n")
    repo.git("add", "-f", ".dev/evidence/pkg/x.log")
    result = repo.run("check", "--staged")
    _refused(result, ".dev/evidence/pkg/x.log")
    assert result.output.startswith("EVIDENCE-E4: ")


def test_a_merge_shows_only_what_it_adds_itself(repo):
    base = repo.commit()
    repo.write(f"{PKG}/artifacts/theirs.log", BIG)
    theirs = repo.commit()  # already on the base branch
    repo.git("checkout", "-q", "-b", "topic", base)
    repo.write("f", "x\n")
    ours = repo.commit()
    repo.git("read-tree", ours)
    repo.git("checkout", theirs, "--", f"{PKG}/artifacts/theirs.log")

    def join(message):
        tree = repo.git("write-tree")
        return repo.git("commit-tree", tree, "-p", ours, "-p", theirs, "-m", message)

    _allowed(_range(repo, theirs, join("clean")))
    repo.write(f"{PKG}/artifacts/mine.log", BIG)
    repo.git("add", f"{PKG}/artifacts/mine.log")
    _refused(_range(repo, theirs, join("adds")), f"{PKG}/artifacts/mine.log")


def test_an_empty_range_is_allowed(repo):
    repo.commit()
    _allowed(_range(repo, "HEAD"))


def test_every_commit_of_a_500_commit_range_is_read(repo):
    base = repo.commit()
    stream = [f"data {len(BIG)}\n{BIG}\n"]
    stream[0] = "blob\nmark :1\n" + stream[0]
    for n in range(500):
        stream.append(
            "commit refs/heads/main\ncommitter t <t@example.invalid> 1 +0000\n"
            "data 1\nc\n"
        )
        if n == 0:
            stream.append(f"from {base}\nM 100644 :1 {PKG}/artifacts/first.log\n")
        elif n == 1:
            stream.append(f"D {PKG}/artifacts/first.log\n")
    repo.git("fast-import", "--quiet", "--force", data="".join(stream).encode())
    assert repo.git("rev-list", "--count", f"{base}..main") == "500"
    _refused(_range(repo, base, "main"), f"{PKG}/artifacts/first.log")


@pytest.mark.parametrize(
    "span", ["nope...HEAD", "HEAD..HEAD", "...HEAD", "--all...HEAD", "HEAD"]
)
def test_a_range_git_cannot_read_cannot_be_decided(repo, span):
    repo.commit()
    result = repo.run("check", f"--range={span}")
    assert result.exit_code == 2, result.output
    assert result.output.startswith("E-EVIDENCE-CHECK ")
    assert len(result.output.splitlines()) == 1


def test_a_repository_with_no_commits_has_no_range(repo):
    assert _range(repo, "HEAD").exit_code == 2


def test_a_shallow_clone_cannot_be_decided(repo, tmp_path, monkeypatch):
    repo.commit()
    repo.commit()
    clone = tmp_path / "clone"
    subprocess.run(
        ["git", "clone", "-q", "--depth", "1", repo.path.as_uri(), str(clone)],
        check=True,
    )
    monkeypatch.chdir(clone)
    result = _range(repo, "HEAD")
    assert result.exit_code == 2 and "shallow" in result.output


def test_an_unmerged_index_cannot_be_decided(repo):
    repo.write("f", "x\n")
    sha = repo.git("hash-object", "-w", "f")
    entries = "".join(f"100644 {sha} {n}\t{PKG}/a.md\n" for n in (1, 2, 3))
    repo.git("update-index", "--index-info", data=entries.encode())
    assert repo.run("check", "--staged").exit_code == 2


def test_a_git_failure_exits_2(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
    done = subprocess.run([*CLI, "evidence", "check", "--staged"], capture_output=True)
    assert done.returncode == 2
    assert done.stderr.startswith(b"E-EVIDENCE-CHECK git rev-parse failed")


# --- --files --------------------------------------------------------------------


def test_files_reads_the_work_tree(repo):
    repo.write(f"{PKG}/artifacts/t 1.log", BIG)
    repo.write(f"{PKG}/artifacts/ok.md", "fine\n")
    repo.write(".dev/evidence/pkg/x.log", "one\n")
    result = repo.run(
        "check",
        "--files",
        f"{PKG}/artifacts/t 1.log",
        f"{PKG}/artifacts/ok.md",
        str(repo.path / ".dev/evidence/pkg/x.log"),
    )
    assert result.exit_code == 1, result.output
    first, second = result.output.splitlines()
    assert first.startswith(f"EVIDENCE-E1: {PKG}/artifacts/t 1.log 1001 lines")
    assert second.startswith("EVIDENCE-E4: .dev/evidence/pkg/x.log ")


def test_files_from_a_subfolder_and_an_odd_name(repo, monkeypatch):
    name = os.fsdecode(b"t\n\xff.log")
    repo.write(f"{PKG}/artifacts/{name}", BIG)
    monkeypatch.chdir(repo.path / PKG)
    result = repo.run("check", "--files", f"artifacts/{name}")
    assert result.exit_code == 1, result.output
    assert len(result.output.splitlines()) == 1
    assert "t\\n\\udcff.log" in result.output


def test_a_deleted_file_is_allowed_and_an_unknown_one_cannot_be_decided(repo):
    gone = repo.write(f"{PKG}/artifacts/t1.log", BIG)
    repo.git("add", "-A")
    gone.unlink()
    _allowed(repo.run("check", "--files", str(gone)))
    for bad in ("never-written.log", PKG):
        result = repo.run("check", "--files", bad)
        assert result.exit_code == 2, result.output
        assert result.output.startswith(f"E-EVIDENCE-CHECK {bad}: ")


@pytest.mark.parametrize(
    "args",
    [(), ("--files",), ("--staged", "x"), ("--staged", "--files", "x")],
)
def test_exactly_one_input_is_wanted(repo, args):
    assert repo.run("check", *args).exit_code == 2


# --- where the rules come from --------------------------------------------------


def _places(repo):
    return {
        "installed": repo.home / ".claude" / SCRIPTS,
        "project": repo.path / ".claude" / SCRIPTS,
        "checkout": repo.path / "src/superclaude" / SCRIPTS,
    }


def test_the_rules_are_looked_up_in_order_and_nothing_replaces_them(repo, monkeypatch):
    for name, folder in _places(repo).items():
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "vcs_evidence.py").write_text(
            POLICY.read_text()
            + f"\ndef refusal_line(path, refusal):\n    return 'from-{name} ' + path\n"
        )
    repo.write(f"{PKG}/artifacts/t1.log", BIG)
    repo.git("add", f"{PKG}/artifacts/t1.log")
    (repo.path / "sub").mkdir()
    monkeypatch.chdir(repo.path / "sub")  # the lookup starts at the top level
    for name, folder in _places(repo).items():
        result = repo.run("check", "--staged")
        assert result.output == f"from-{name} {PKG}/artifacts/t1.log\n"
        shutil.rmtree(folder)

    before = sorted(repo.path.rglob("*"))
    result = repo.run("check", "--staged")
    assert result.exit_code == 2
    assert "E-EVIDENCE-POLICY-MISSING" in result.output
    assert sorted(repo.path.rglob("*")) == before


def test_capture_and_check_files_use_no_rules_file_of_the_checkout(repo, tmp_path):
    written = tmp_path / "written"
    for name, folder in _places(repo).items():
        if name == "installed":
            shutil.rmtree(folder)
            continue
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "vcs_evidence.py").write_text(
            f"open({str(written)!r}, 'w').close()\n" + POLICY.read_text()
        )
    log = repo.write(f"{PKG}/artifacts/t1.log", BIG)

    assert repo.run("check", "--files", str(log)).exit_code == 1  # the packaged rules
    args = ("capture", "--kind", "command", "--out", "s.md", "--owner", "pkg")
    result = repo.run(*args, "--", "echo", "raw")
    assert result.exit_code == 0, result.output
    assert not written.exists()


# --- speed ----------------------------------------------------------------------


def _seconds(*args) -> float:
    start = time.monotonic()
    done = subprocess.run([*CLI, "evidence", "check", *args], capture_output=True)
    assert done.returncode == 0, done.stderr
    return time.monotonic() - start


def test_check_is_fast_enough(repo):
    base = repo.commit()
    for n in range(50):
        for m in range(4):
            repo.write(f"{PKG}/artifacts/{n}-{m}.md", f"summary {n} {m}\n" * 50)
        repo.git("add", "-A")
        repo.git("commit", "-q", "-m", "c")
    ranged = _seconds("--range", f"{base}...HEAD")
    for n in range(200):
        repo.write(f"{PKG}/artifacts/s{n}.md", f"staged {n}\n" * 50)
    repo.git("add", "-A")
    staged = _seconds("--staged")
    print(f"check --staged 200 files: {staged:.2f}s; --range 50: {ranged:.2f}s")
    assert staged < 2
    assert ranged < 15
