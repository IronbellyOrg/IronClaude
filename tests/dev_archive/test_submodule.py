"""``superclaude dev-archive`` when ``.dev`` is a submodule (issue 1442). Local repositories only."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.dev_archive import clean, core
from superclaude.cli.main import main

from .conftest import OLD, TODAY, Repo

REF = "origin/integration"
ALLOW_FILE = ("-c", "protocol.file.allow=always")
LOG = ".dev/runs/r1/out.log"


class SubRepo(Repo):
    """A repository whose ``.dev`` is a submodule; ``commit`` commits in both."""

    def __init__(self, tmp_path: Path):
        seed = Repo(tmp_path / "devseed")
        bare = tmp_path / "dev.git"
        seed.git("clone", "-q", "--bare", str(seed.root), str(bare))
        super().__init__(tmp_path / "repo")
        self.git(*ALLOW_FILE, "submodule", "add", "-q", str(bare), ".dev")
        self.dev = Repo.__new__(Repo)
        self.dev.root = self.root / ".dev"
        for key, value in (("user.email", "t@example.invalid"), ("user.name", "t")):
            self.dev.git("config", key, value)
        self.commit("mount")

    def commit(self, message: str, when: str = OLD) -> None:
        if hasattr(self, "dev"):
            self.dev.git("add", "-A")
            self.dev.git("commit", "-q", "--allow-empty", "-m", message, when=when)
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", message, when=when)


def share(repo: Repo) -> None:
    repo.git("update-ref", f"refs/remotes/{REF}", "HEAD")
    if isinstance(repo, SubRepo):
        repo.dev.git("push", "-q", "origin", "HEAD:work")
        repo.dev.git("fetch", "-q", "origin")


@pytest.fixture
def sub(tmp_path):
    return SubRepo(tmp_path / "s")


def run(repo: Repo, monkeypatch, *args: str, cwd: str = "."):
    monkeypatch.chdir(repo.root / cwd)
    return CliRunner().invoke(main, ["dev-archive", *args])


def dry_run(repo: Repo, monkeypatch, tmp_path: Path) -> tuple[str, str]:
    target = tmp_path / "pack.list"
    done = run(repo, monkeypatch, "plan", ".dev/tasks/done", "--age-days", "0")
    assert done.exit_code == 0, done.output
    core.plan(repo.root, ".dev/tasks/done", 0, list_out=target)
    return str(target), core.sha256_file(target)


def pack(repo: Repo, monkeypatch, tmp_path: Path, *extra: str):
    target, digest = dry_run(repo, monkeypatch, tmp_path)
    return run(
        repo, monkeypatch, "pack", ".dev/tasks/done", "--age-days", "0", "--write",
        "--list", target, "--list-sha256", digest, *extra,
    )  # fmt: skip


def test_plan_pack_and_restore_give_the_plain_folder_results(
    sub, tmp_path, monkeypatch
):
    plain = Repo(tmp_path / "plain")
    seen = {}
    for name, repo in (("plain", plain), ("sub", sub)):
        repo.item("TASK-X")
        item = core.plan(repo.root, ".dev/tasks/done", 0).items[0]
        done = pack(repo, monkeypatch, tmp_path, "--remove-originals", "--stage")
        assert done.exit_code == 0, done.output
        assert not (repo.root / ".dev/tasks/done/TASK-X").exists()
        part = next(repo.archive.glob("*.zip")).name
        listed = run(repo, monkeypatch, "list", part).output
        read = run(repo, monkeypatch, "read", part, ".dev/tasks/done/TASK-X/a.md")
        found = run(repo, monkeypatch, "search", "TASK-X")
        back = run(repo, monkeypatch, "restore", "TASK-X", "--write")
        assert back.exit_code == 0, back.output
        assert (repo.root / ".dev/tasks/done/TASK-X/a.md").read_text() == "TASK-X\n"
        seen[name] = (item.status, item.files, item.digest, listed, read.output,
                      found.output)  # fmt: skip
    assert seen["plain"] == seen["sub"]


def test_staging_lands_in_the_dev_repository(sub, tmp_path, monkeypatch):
    sub.item("TASK-X")
    done = pack(sub, monkeypatch, tmp_path, "--remove-originals", "--stage")
    assert done.exit_code == 0, done.output
    staged = sub.dev.git("diff", "--cached", "--name-only").split()
    assert "tasks/done/TASK-X/a.md" in staged
    assert any(n.startswith("tasks/done-archive/") for n in staged)
    assert sub.git("diff", "--cached", "--name-only") == ""


def test_the_list_records_the_dev_commit_and_a_changed_item_is_left(
    sub, tmp_path, monkeypatch
):
    sub.item("TASK-X")
    target, digest = dry_run(sub, monkeypatch, tmp_path)
    head = Path(target).read_text().splitlines()[0].split("\t")[-1]
    assert head == sub.dev.git("rev-parse", "HEAD").strip()
    sub.write(".dev/tasks/done/TASK-X/a.md", "changed\n")
    sub.commit("changed")
    done = run(
        sub, monkeypatch, "pack", ".dev/tasks/done", "--age-days", "0", "--write",
        "--list", target, "--list-sha256", digest, "--remove-originals",
    )  # fmt: skip
    assert done.exit_code == 0, done.output
    assert (sub.root / ".dev/tasks/done/TASK-X/a.md").exists()


def clean_run(repo: Repo, tmp_path: Path) -> clean.CleanResult:
    target = tmp_path / "clean.list"
    clean.plan_clean(repo.root, today=TODAY, list_out=target)
    return clean.run_clean(
        repo.root, class_name="run-logs", list_file=target,
        list_sha256=core.sha256_file(target), today=TODAY,
    )  # fmt: skip


def test_the_real_clean_deletes_an_unnamed_log(sub, tmp_path):
    sub.write(LOG, "line\n")
    sub.commit("log")
    share(sub)
    result = clean_run(sub, tmp_path)
    assert [c.path for c in result.deleted] == [LOG], result.left
    assert result.deleted[0].commit == sub.dev.git("rev-parse", "HEAD").strip()
    assert ".dev/runs/r1/CLEANUP-SUMMARY.md" in result.changed
    summary = (sub.root / ".dev/runs/r1/CLEANUP-SUMMARY.md").read_text()
    assert "git -C .dev show <commit>:<path without .dev/>" in summary
    # the command as written gives the file back
    shown = sub.dev.git("show", f"{result.deleted[0].commit}:runs/r1/out.log")
    assert shown == "line\n"


@pytest.mark.parametrize(
    "where", ["dev-file", "docs-file", "dev-shared-branch", "main-shared-branch"]
)
def test_a_log_named_by_a_record_in_either_repository_is_kept(sub, tmp_path, where):
    sub.write(LOG, "line\n")
    record = ".dev/notes/n.md" if where.startswith("dev") else "docs/n.md"
    sub.write(record, f"see {LOG}\n")
    sub.commit("log and record")
    share(sub)
    if where.endswith("shared-branch"):  # the record stays only on the shared branch
        (sub.root / record).unlink()
        sub.commit("record gone here")
    result = clean_run(sub, tmp_path)
    assert result.deleted == []
    assert dict(result.left)[LOG].startswith("a record names it")


def test_a_run_started_inside_dev_acts_on_the_repository(sub, monkeypatch):
    sub.item("TASK-X")
    done = run(sub, monkeypatch, "plan", ".dev/tasks/done", cwd=".dev")
    assert done.exit_code == 0, done.output
    assert ".dev/tasks/done/TASK-X" in done.output


@pytest.mark.parametrize(
    "args",
    [
        ("plan", ".dev/tasks/done"),
        ("pack", ".dev/tasks/done", "--write", "--list", "x", "--list-sha256", "0"),
        ("list", "x.zip"),
        ("read", "x.zip", "m"),
        ("search", "x"),
        ("restore", "x", "--write"),
        ("clean",),
    ],
    ids=lambda a: a[0],
)
def test_an_unfetched_dev_refuses_and_writes_nothing(sub, monkeypatch, args):
    sub.git("submodule", "deinit", "-q", "-f", ".dev")
    shutil.rmtree(sub.root / ".git/modules", ignore_errors=True)
    before = sub.tree()
    done = run(sub, monkeypatch, *args)
    assert done.exit_code != 0
    assert "git submodule update --init --checkout .dev" in done.output
    assert sub.tree() == before


def test_a_summary_started_before_the_move_gets_the_new_heading_once(sub, tmp_path):
    summary = sub.root / ".dev/runs/r1/CLEANUP-SUMMARY.md"
    old = clean.SUMMARY_HEAD + "| `.dev/runs/r1/old.log` | run-logs |\n"
    sub.write(".dev/runs/r1/CLEANUP-SUMMARY.md", old)
    for n, name in enumerate(("out.log", "second.log")):
        sub.write(f".dev/runs/r1/{name}", "line\n")
        sub.commit(name)
        share(sub)
        (tmp_path / str(n)).mkdir()
        result = clean_run(sub, tmp_path / str(n))
        assert result.deleted, result.left
    text = summary.read_text()
    assert text.startswith(old)
    assert text.count(clean.SUMMARY_HEAD_SUBMODULE) == 1
    assert text.index("old.log") < text.index(clean.SUMMARY_HEAD_SUBMODULE)
    assert text.index(clean.SUMMARY_HEAD_SUBMODULE) < text.index("out.log")
    assert not (summary.parent / "CLEANUP-SUMMARY-2.md").exists()
