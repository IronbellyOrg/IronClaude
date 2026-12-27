"""Regression checks for the Medium findings of the first review of the dev-archive command."""

from __future__ import annotations

import zipfile

import pytest
from click.testing import CliRunner

from superclaude.cli.dev_archive import clean, core
from superclaude.cli.main import main

from .conftest import TODAY, Repo
from .test_clean import log, reason, share

LOG = ".dev/runs/r1/runs/out.log"


@pytest.mark.parametrize(
    "marker", [".dev/runs/r1/freeze.json", ".dev/runs/r1/frozen/a.txt"]
)
@pytest.mark.parametrize("staged", [False, True])
def test_a_deleted_marker_still_freezes_its_study(
    repo: Repo, marker: str, staged: bool
):
    log(repo, marker, "{}\n")
    log(repo, LOG)
    share(repo)
    if staged:
        repo.git("rm", "-q", marker)
    else:
        (repo.root / marker).unlink()
    if marker.endswith("a.txt") and not staged:
        (repo.root / marker).parent.rmdir()
    plan = clean.plan_clean(repo.root, today=TODAY)
    assert reason(plan, LOG) == "inside a frozen study (.dev/runs/r1)"


def test_a_log_that_git_would_convert_is_kept(repo: Repo):
    repo.git("config", "core.autocrlf", "true")
    log(repo, LOG, b"line\r\n")
    share(repo)
    plan = clean.plan_clean(repo.root, today=TODAY)
    assert reason(plan, LOG) == "its content differs from the blob HEAD holds"


def test_pack_refuses_a_linked_index_and_writes_nothing(repo: Repo, tmp_path):
    repo.item("old-item", {"a.md": "a\n"})
    outside = tmp_path / "outside.txt"
    folder = core.archive_dir(repo.root)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "2026-W01.index.tsv").symlink_to(outside)
    with pytest.raises(core.Refused, match="symbolic link"):
        core._refuse_linked_archive(repo.root)
    assert not outside.exists()


def test_a_linked_archive_folder_is_refused(repo: Repo, tmp_path):
    (tmp_path / "elsewhere").mkdir()
    folder = core.archive_dir(repo.root)
    folder.parent.mkdir(parents=True, exist_ok=True)
    folder.symlink_to(tmp_path / "elsewhere")
    with pytest.raises(core.Refused, match="symbolic link"):
        core._refuse_linked_archive(repo.root)


def test_plan_refuses_a_linked_index_before_reading_it(repo: Repo):
    repo.item("old-item", {"a.md": "a\n"})
    folder = core.archive_dir(repo.root)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "2026-W01.index.tsv").symlink_to("/dev/zero")
    with pytest.raises(core.Refused, match="symbolic link"):
        core.index_rows(repo.root)


@pytest.mark.parametrize("name", ["report.", "notes ", "dir./a.md"])
def test_an_item_restore_would_refuse_is_skipped(repo: Repo, name: str):
    path = repo.item("old-item", {"a.md": "a\n", name: "x\n"})
    found = core.plan(repo.root, ".dev/tasks/done", 7, today=TODAY)
    item = next(i for i in found.items if i.path == path)
    assert item.reason == "a name ends in a dot or a space"


@pytest.mark.parametrize("linked", ["out.list", "sub/out.list"])
def test_a_linked_output_path_is_not_followed(repo: Repo, tmp_path, linked: str):
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "out.list").write_text("keep\n")
    target = repo.root / ".dev/x" / linked
    (repo.root / ".dev/x").mkdir(parents=True)
    if linked == "out.list":
        target.symlink_to(outside / "out.list")
    else:
        target.parent.symlink_to(outside)
    with pytest.raises(core.Refused, match="symbolic link"):
        core.write_output(repo.root, target, "new\n")
    assert (outside / "out.list").read_text() == "keep\n"


@pytest.mark.parametrize("item", ["old-item.", "old-item "])
def test_an_item_folder_restore_would_refuse_is_skipped(repo: Repo, item: str):
    path = repo.item(item, {"a.md": "a\n"})
    found = core.plan(repo.root, ".dev/tasks/done", 7, today=TODAY)
    assert (
        next(i for i in found.items if i.path == path).reason
        == "a name ends in a dot or a space"
    )


def test_index_rows_refuses_a_linked_archive_folder(repo: Repo, tmp_path):
    outside = tmp_path / "elsewhere"
    outside.mkdir()
    (outside / "2026-W01.index.tsv").write_text(core.INDEX_HEAD)
    folder = core.archive_dir(repo.root)
    folder.parent.mkdir(parents=True, exist_ok=True)
    folder.symlink_to(outside)
    with pytest.raises(core.Refused, match="symbolic link"):
        core.index_rows(repo.root)


def test_a_record_with_a_lone_surrogate_is_summarised():
    out = clean.summarize("a.jsonl", b'{"type": "\\ud800"}\n')
    out.encode("utf-8")
    assert "type=?: 1" in out


@pytest.mark.parametrize(
    "member", [".git/hooks/post-commit", "src/x.py", ".dev/x/.GIT/config"]
)
def test_restore_writes_only_below_dev(repo: Repo, monkeypatch, member: str):
    item = member.rsplit("/", 1)[0]
    folder = core.archive_dir(repo.root)
    folder.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(folder / "2026-W01.zip", "w") as archive:
        archive.writestr(member, "#!/bin/sh\n")
    row = [
        item,
        "2026-W01.zip",
        core.sha256_file(folder / "2026-W01.zip"),
        "d",
        "1",
        "10",
        "t",
    ]
    (folder / "2026-W01.index.tsv").write_text(core.INDEX_HEAD + "\t".join(row) + "\n")
    monkeypatch.chdir(repo.root)
    before = (repo.root / member).exists()
    done = CliRunner().invoke(main, ["dev-archive", "restore", item, "--write"])
    assert done.exit_code != 0 and "only below .dev/" in done.output
    assert (repo.root / member).exists() == before
