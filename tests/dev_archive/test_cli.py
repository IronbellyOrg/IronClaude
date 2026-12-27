"""The ``superclaude dev-archive`` command: what it prints, and that it writes only on --write."""

from __future__ import annotations

import io
import os
import tarfile
import time
import zipfile
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.dev_archive import cli, core
from superclaude.cli.main import main

from .conftest import DONE, Repo

WEEK = "2026-W23"  # the ISO week of the fixture's old commits


@pytest.fixture
def run(repo: Repo, monkeypatch):
    """Run ``superclaude dev-archive ...`` inside the fixture repository."""
    monkeypatch.chdir(repo.root)

    def call(*args: str):
        return CliRunner().invoke(main, ["dev-archive", *args])

    return call


def packed(repo: Repo, run, tmp_path: Path, *extra: str) -> None:
    """One real pack of the fixture's old items, originals removed."""
    target = tmp_path / "pack.list"
    assert (
        run("plan", DONE, "--age-days", "30", "--list-out", str(target)).exit_code == 0
    )
    done = run(
        "pack",
        DONE,
        "--write",
        "--list",
        str(target),
        "--list-sha256",
        core.sha256_file(target),
        "--remove-originals",
        *extra,
    )
    assert done.exit_code == 0, done.output


# ------------------------------------------------------------------ nothing without --write


def test_plan_pack_and_restore_without_write_change_nothing(
    repo: Repo, run, tmp_path: Path
):
    repo.item("gone-item")
    packed(repo, run, tmp_path)
    repo.item("old-item")
    before = repo.tree()
    for args in (
        ("plan", DONE),
        ("pack", DONE),
        ("restore", f"{DONE}/gone-item"),
    ):
        done = run(*args)
        assert done.exit_code == 0, done.output
        assert repo.tree() == before, args


def test_no_subcommand_is_plan_with_its_defaults(repo: Repo, run):
    repo.item("old-item")
    before = repo.tree()
    bare = run()
    assert bare.exit_code == 0, bare.output
    assert bare.output == run("plan", DONE, "--age-days", "30").output
    assert f"{DONE}/old-item" in bare.output and "total to pack: 1 items" in bare.output
    assert repo.tree() == before


def test_plan_prints_weeks_parts_and_skip_reasons(repo: Repo, run):
    repo.item("old-item")
    repo.item("young", when=time.strftime("%Y-%m-%dT%H:%M:%S+00:00", time.gmtime()))
    path = repo.item("with-new-file")
    repo.write(f"{path}/new.txt", "untracked\n")
    out = run("plan", DONE).output
    assert f"{WEEK}\t1\t2\t" in out and "1 parts" in out
    assert "not old enough: 1 items" in out and "skipped: 1 items" in out
    assert "  1\tholds a file git does not track\t" in out


@pytest.mark.parametrize(
    "extra", [(), ("--list", "x.list"), ("--list-sha256", "0" * 64), ("--stage",)]
)
def test_pack_write_without_the_list_and_its_sha256_changes_nothing(
    repo: Repo, run, extra: tuple[str, ...]
):
    repo.item("old-item")
    before = repo.tree()
    done = run("pack", DONE, "--write", "--remove-originals", *extra)
    assert done.exit_code != 0 and "--list" in done.output
    assert repo.tree() == before


def test_pack_without_write_refuses_the_options_that_need_it(repo: Repo, run):
    repo.item("old-item")
    before = repo.tree()
    done = run("pack", DONE, "--remove-originals")
    assert done.exit_code != 0 and "--write" in done.output
    assert repo.tree() == before


def test_pack_write_packs_stages_and_reports(repo: Repo, run, tmp_path: Path):
    path = repo.item("old-item")
    kept = repo.item("issue-9", folder=".dev/issues")
    packed(repo, run, tmp_path, "--stage")
    assert not (repo.root / path).exists()
    lines = repo.git("status", "--porcelain=v1", "-uall").splitlines()
    state = {line[3:]: line[:2] for line in lines}
    assert state[f"{path}/a.md"] == "D "
    assert state[f"{core.ARCHIVE_DIR}/{WEEK}.zip"] == "A "
    assert (repo.root / kept).is_dir()


def test_a_refused_folder_is_an_error_and_changes_nothing(repo: Repo, run):
    repo.item("open", folder=".dev/tasks/to-do")
    before = repo.tree()
    done = run("plan", ".dev/tasks/to-do")
    assert done.exit_code != 0 and "never packed" in done.output
    assert repo.tree() == before


# ------------------------------------------------------------------ list, read, search


def test_list_read_and_search_work_in_memory(repo: Repo, run, tmp_path: Path):
    path = repo.item(
        "old-item", {"a.md": "first line\nneedle here\n", "b.bin": b"\0\1needle"}
    )
    packed(repo, run, tmp_path)
    before = repo.tree()
    names = run("list", f"{WEEK}.zip")
    assert names.output.splitlines() == [f"{path}/a.md", f"{path}/b.bin"]
    one = run("read", f"{WEEK}.zip", f"{path}/a.md")
    assert one.exit_code == 0 and one.stdout_bytes == b"first line\nneedle here\n"
    hits = run("search", "needle")
    assert hits.output.splitlines() == [f"{WEEK}.zip:{path}/a.md:2:needle here"]
    assert run("search", "no such text").exit_code == 1
    assert run("read", f"{WEEK}.zip", "no/such/member").exit_code != 0
    assert run("list", "no-such.zip").exit_code != 0
    assert repo.tree() == before  # nothing was unpacked to disk


def test_reading_one_member_does_not_slow_down_with_the_archive(
    repo: Repo, run, capsys
):
    """Report both timings; the large archive may take at most ten times as long."""
    folder = repo.root / core.ARCHIVE_DIR
    folder.mkdir(parents=True)
    member = "x/wanted.md"
    for name, filler in (("small.zip", 0), ("large.zip", 24)):
        with zipfile.ZipFile(folder / name, "w", zipfile.ZIP_DEFLATED) as archive:
            for number in range(filler):
                archive.writestr(f"x/filler-{number}.bin", os.urandom(1 << 20))
            archive.writestr(member, "wanted\n" * 2000)

    def best(name: str) -> float:
        times = []
        for _ in range(5):
            start = time.perf_counter()
            done = run("read", name, member)
            times.append(time.perf_counter() - start)
            assert done.exit_code == 0 and done.stdout_bytes == b"wanted\n" * 2000
        return min(times)

    small, large = best("small.zip"), best("large.zip")
    ratio = large / small
    with capsys.disabled():
        print(
            f"\nread one member: small archive {small:.4f}s "
            f"({(folder / 'small.zip').stat().st_size} bytes), large archive {large:.4f}s "
            f"({(folder / 'large.zip').stat().st_size} bytes), ratio {ratio:.2f}"
        )
    assert ratio <= 10


# ------------------------------------------------------------------ restore


@pytest.fixture
def umask022():
    old = os.umask(0o022)  # restore keeps the umask; another test may leave 077 behind
    yield
    os.umask(old)


def test_restore_write_recreates_the_item(umask022, repo: Repo, run, tmp_path: Path):
    path = repo.item("old-item", {"a.md": "a\n", "bin/tool.sh": "#!/bin/sh\n"})
    os.chmod(repo.root / path / "bin/tool.sh", 0o755)
    repo.commit("mode")
    before = {k: v[:2] for k, v in repo.tree().items() if k.startswith(path)}
    packed(repo, run, tmp_path)
    assert not (repo.root / path).exists()
    shown = run("restore", "old-item")
    assert shown.exit_code == 0 and f"  {path}/bin/tool.sh" in shown.output
    assert not (repo.root / path).exists()
    done = run("restore", path, "--write")
    assert done.exit_code == 0 and "restored: 2 files" in done.output
    after = {k: v[:2] for k, v in repo.tree().items() if k.startswith(path)}
    assert after == before  # same sha256 and same mode, the executable bit included
    again = run("restore", path, "--write")
    assert again.exit_code != 0 and "exists" in again.output


def test_restore_write_refuses_when_one_path_exists(repo: Repo, run, tmp_path: Path):
    path = repo.item("old-item")
    packed(repo, run, tmp_path)
    repo.write(f"{path}/sub/b.txt", "in the way\n")
    before = repo.tree()
    done = run("restore", path, "--write")
    assert done.exit_code != 0 and "exists" in done.output
    assert repo.tree() == before


@pytest.mark.parametrize(
    "name", ["../outside.txt", "sub/../../up.txt", "ends-in-a-dot./x.md"]
)
def test_restore_write_refuses_a_member_that_leaves_the_repository(
    repo: Repo, run, name: str
):
    item = f"{DONE}/evil"
    folder = repo.root / core.ARCHIVE_DIR
    folder.mkdir(parents=True)
    with zipfile.ZipFile(folder / f"{WEEK}.zip", "w") as archive:
        archive.writestr(f"{item}/ok.md", "ok\n")
        archive.writestr(f"{item}/{name}", "escaped\n")
    sha = core.sha256_file(folder / f"{WEEK}.zip")
    row = "\t".join([item, f"{WEEK}.zip", sha, "0" * 64, "2", "11", "2026-06-01"])
    (folder / f"{WEEK}.index.tsv").write_text(core.INDEX_HEAD + row + "\n")
    before = repo.tree()
    done = run("restore", item, "--write")
    assert done.exit_code != 0 and "outside the repository" in done.output
    assert repo.tree() == before
    assert not (repo.root.parent / "outside.txt").exists()


def test_safe_target_follows_the_rule_of_the_format_bench(tmp_path: Path):
    assert cli.safe_target(tmp_path, "a/b.md") == tmp_path / "a/b.md"
    for name in ("", "../x", "/x", "a/../x", "a/b. ", "a./b"):
        assert cli.safe_target(tmp_path, name) is None, name
    (tmp_path / "real").mkdir()
    (tmp_path / "link").symlink_to(tmp_path / "real")
    assert cli.safe_target(tmp_path, "link/x.md") is None


def test_restore_refuses_an_archive_whose_sha256_changed(
    repo: Repo, run, tmp_path: Path
):
    path = repo.item("old-item")
    packed(repo, run, tmp_path)
    part = repo.root / core.ARCHIVE_DIR / f"{WEEK}.zip"
    with zipfile.ZipFile(part, "a") as archive:
        archive.writestr("extra.md", "added later\n")
    done = run("restore", path, "--write")
    assert done.exit_code != 0 and "sha256" in done.output
    assert not (repo.root / path).exists()


# ------------------------------------------------------------------ the older .tgz archives


def test_the_tgz_archives_are_found_through_the_old_index(repo: Repo, run):
    folder = repo.root / core.ARCHIVE_DIR
    folder.mkdir(parents=True)
    item = f"{DONE}/TASK-old"
    files = {
        f"{item}/a.md": (b"from the tgz\n", 0o644),
        f"{item}/run.sh": (b"#!/bin/sh\n", 0o755),
    }
    other = f"{DONE}/TASK-other/a.md"
    with tarfile.open(folder / "2026-W44.tgz", "w:gz") as tar:
        for name, (data, mode) in {**files, other: (b"other\n", 0o644)}.items():
            info = tarfile.TarInfo(name)
            info.size, info.mode = len(data), mode
            tar.addfile(info, io.BytesIO(data))
    (folder / cli.OLD_INDEX).write_text(
        "package\tarchive\nTASK-old\t2026-W44.tgz\nTASK-other\t2026-W44.tgz\n"
    )
    assert run("list", "2026-W44.tgz").output.splitlines() == [*files, other]
    assert run("read", "2026-W44.tgz", f"{item}/a.md").stdout_bytes == b"from the tgz\n"
    hits = run("search", "from the", "2026-W44.tgz")
    assert hits.output.splitlines() == [f"2026-W44.tgz:{item}/a.md:1:from the tgz"]
    done = run("restore", "TASK-old", "--write")
    assert done.exit_code == 0 and "restored: 2 files" in done.output
    assert (repo.root / item / "a.md").read_bytes() == b"from the tgz\n"
    assert os.access(repo.root / item / "run.sh", os.X_OK)
    assert not (repo.root / DONE / "TASK-other").exists()  # only that item's members


def test_help_lists_the_six_subcommands(run):
    out = run("--help").output
    for name in ("plan", "pack", "list", "read", "search", "restore"):
        assert f"\n  {name} " in out, name
