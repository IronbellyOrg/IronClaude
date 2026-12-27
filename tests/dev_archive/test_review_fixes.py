"""Regression checks for the Medium findings of the first review of the dev-archive command."""

from __future__ import annotations

import pytest

from superclaude.cli.dev_archive import clean, core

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
