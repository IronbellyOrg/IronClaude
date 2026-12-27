"""The archive core: plan, pack with read-back and index, skip and keep rules."""

from __future__ import annotations

import hashlib
import os
import re
import zipfile
from datetime import date
from pathlib import Path

import pytest

from superclaude.cli.dev_archive import core
from superclaude.cli.evidence import secrets

from .conftest import DONE, OLD, TODAY, Repo

ROOT = Path(__file__).resolve().parents[2]
WEEK = "2026-W23"  # the ISO week of OLD


def do_plan(repo: Repo, folder: str = DONE, **options) -> core.Plan:
    return core.plan(repo.root, folder, 30, today=TODAY, **options)


def do_pack(
    repo: Repo, folder: str = DONE, *, remove: bool = False, **options
) -> core.PackResult:
    target = repo.root.parent / "pack.list"  # the dry run first, as a real run needs
    core.plan(repo.root, folder, 30, today=TODAY, list_out=target, **options)
    return core.pack(
        repo.root,
        folder,
        30,
        write=True,
        remove=remove,
        today=TODAY,
        list_file=target,
        list_sha256=core.sha256_file(target),
        **options,
    )


def status(result: core.Plan, path: str) -> tuple[str, str]:
    (item,) = [i for i in result.items if i.path == path]
    return item.status, item.reason


def rows(repo: Repo) -> list[list[str]]:
    out = []
    for index in sorted(repo.archive.glob("*.index.tsv")):
        out += [line.split("\t") for line in index.read_text().splitlines()[1:]]
    return out


def token() -> str:
    return "gh" + "p_" + "A" * 30  # built here so that this file holds no token


# ------------------------------------------------------------------ plan


def test_plan_reports_items_and_changes_nothing(repo: Repo):
    old = repo.item("old-item")
    new_year = repo.item("new-year", when="2027-01-01T08:00:00+00:00")
    before = repo.tree()
    result = do_plan(repo)
    assert repo.tree() == before
    by_path = {i.path: i for i in result.items}
    assert by_path[old].week == WEEK and by_path[old].status == "pack"
    assert by_path[old].files == 2 and by_path[old].bytes == len("old-item\n") + 2
    lines = sorted(
        f"{hashlib.sha256((repo.root / p).read_bytes()).hexdigest()} 100644 {p}"
        for p in (f"{old}/a.md", f"{old}/sub/b.txt")
    )
    assert by_path[old].digest == hashlib.sha256("\n".join(lines).encode()).hexdigest()
    assert by_path[new_year].week == "2026-W53"


def test_a_direct_child_file_is_not_an_item(repo: Repo):
    repo.item("old-item")
    repo.write(f"{DONE}/loose.md", "x\n")
    repo.commit("loose")
    result = do_plan(repo)
    assert result.not_folders == [f"{DONE}/loose.md"]
    assert [i.path for i in result.items] == [f"{DONE}/old-item"]


@pytest.mark.parametrize(
    "folder",
    [
        ".dev/tasks/to-do",
        ".dev/tasks/done-archive",
        ".dev/tasks/to-do/inner",
        ".dev/tasks/done-archive/inner",
        ".dev/tasks",
        ".dev",
        "outside",
        ".dev/link",
    ],
)
def test_refused_source_folders(repo: Repo, folder: str):
    for name in (
        ".dev/tasks/to-do/inner",
        ".dev/tasks/done-archive/inner",
        "outside",
        DONE,
    ):
        repo.write(f"{name}/x/a.md", "a\n")
    repo.commit("folders")
    (repo.root / ".dev/link").symlink_to(repo.root / DONE)
    before = repo.tree()
    with pytest.raises(core.Refused):
        core.plan(repo.root, folder, 30, today=TODAY)
    with pytest.raises(core.Refused):
        core.pack(repo.root, folder, 30, write=True, remove=True, today=TODAY)
    assert repo.tree() == before


def test_the_commit_date_decides_the_age_not_the_file_time(repo: Repo):
    young = repo.item("young", when="2027-01-25T12:00:00+00:00")
    old = repo.item("old")
    never = f"{DONE}/never-committed"
    repo.write(f"{never}/a.md", "a\n")
    repo.git("add", "-A")
    long_ago, now = 946684800, 1801000000
    for path, stamp in ((young, long_ago), (old, now)):
        for file in (repo.root / path).rglob("*"):
            os.utime(file, (stamp, stamp))
    result = do_plan(repo)
    assert status(result, young)[0] == "young"
    assert status(result, old)[0] == "pack"
    assert status(result, never) == ("young", "no commit added a file at this path")
    packed = do_pack(repo, remove=True)
    assert packed.packed == [old]
    assert (repo.root / young).is_dir() and (repo.root / never).is_dir()


# ------------------------------------------------------------------ pack order


def test_pack_removes_originals_after_read_back_and_index(repo: Repo):
    path = repo.item("old-item", {"a.md": "a\n", "run.sh": "#!/bin/sh\n"})
    os.chmod(repo.root / path / "run.sh", 0o755)
    repo.commit("mode")
    wanted = hashlib.sha256(b"#!/bin/sh\n").hexdigest()
    result = do_pack(repo, remove=True)
    assert not (repo.root / path).exists()
    (part,) = result.parts
    assert part[0] == f"{WEEK}.zip"
    with zipfile.ZipFile(repo.archive / part[0]) as archive:
        info = archive.getinfo(f"{path}/run.sh")
        assert hashlib.sha256(archive.read(info)).hexdigest() == wanted
        assert (info.external_attr >> 16) & 0o111
        assert not (archive.getinfo(f"{path}/a.md").external_attr >> 16) & 0o111
    (row,) = rows(repo)
    assert row[:3] == [path, part[0], part[1]] and row[4:6] == ["2", "12"]
    assert row[6].startswith(OLD[:19])
    assert sorted(result.removed) == [f"{path}/a.md", f"{path}/run.sh"]


def test_without_removal_the_originals_stay(repo: Repo):
    path = repo.item("old-item")
    do_pack(repo)
    assert (repo.root / path / "a.md").is_file() and len(rows(repo)) == 1


@pytest.mark.parametrize("where", ["name", "data"])
def test_a_damaged_part_removes_nothing(repo: Repo, monkeypatch, where: str):
    path = repo.item("old-item", {"a.md": os.urandom(5000)})
    real = core.write_part

    def damaged(root, target, paths):
        real(root, target, paths)
        with zipfile.ZipFile(target) as archive:
            info = archive.getinfo(f"{path}/a.md")
        data = bytearray(target.read_bytes())
        start = (
            info.header_offset + 30
        )  # the fixed local header, then the name, then the data
        if where == "data":
            start += len(info.filename.encode()) + 100
        data[start : start + 20] = bytes(20)
        target.write_bytes(bytes(data))

    monkeypatch.setattr(core, "write_part", damaged)
    with pytest.raises(core.PackError, match=re.escape(f"{path}/a.md")):
        do_pack(repo, remove=True)
    assert len((repo.root / path / "a.md").read_bytes()) == 5000
    assert list(repo.archive.glob("*")) == []


def test_an_unexpected_error_while_writing_leaves_no_temporary_part(
    repo: Repo, monkeypatch
):
    path = repo.item("old-item")

    def broken(root, target, paths):
        target.write_bytes(b"half")
        raise RuntimeError("boom")

    monkeypatch.setattr(core, "write_part", broken)
    with pytest.raises(core.PackError, match=re.escape(path) + ".*boom"):
        do_pack(repo, remove=True)
    assert (repo.root / path).is_dir() and list(repo.archive.glob("*")) == []


def test_a_full_disk_while_writing_names_the_member(repo: Repo, monkeypatch):
    path = repo.item("old-item", {"a.md": "a\n"})

    def full(src, dst, length=0):
        raise OSError(28, "No space left on device")

    monkeypatch.setattr(core.shutil, "copyfileobj", full)
    with pytest.raises(core.PackError, match=re.escape(f"{path}/a.md")):
        do_pack(repo, remove=True)
    assert (repo.root / path / "a.md").is_file()
    assert list(repo.archive.glob("*")) == []


def test_a_wildcard_in_an_item_name_reaches_no_sibling(repo: Repo):
    star = repo.item("a*")
    young = repo.item("ab", when="2027-01-25T12:00:00+00:00")
    before = {k: v for k, v in repo.tree().items() if k.startswith(young)}
    result = do_pack(repo, remove=True)
    assert status(result.plan, star)[0] == "pack"
    assert status(result.plan, young)[0] == "young"
    assert sorted(result.removed) == [f"{star}/a.md", f"{star}/sub/b.txt"]
    assert not (repo.root / star).exists()
    after = {k: v for k, v in repo.tree().items() if k.startswith(young)}
    assert len(before) == 2 and after == before


def test_a_failed_index_write_removes_nothing(repo: Repo, monkeypatch):
    path = repo.item("old-item")

    def fail(root, week, new_rows):
        raise OSError("disk full")

    monkeypatch.setattr(core, "append_rows", fail)
    with pytest.raises(core.PackError, match=re.escape(path)):
        do_pack(repo, remove=True)
    assert (repo.root / path / "a.md").is_file()


def test_a_row_missing_on_reread_removes_nothing(repo: Repo, monkeypatch):
    path = repo.item("old-item")
    monkeypatch.setattr(core, "append_rows", lambda root, week, new_rows: [])
    with pytest.raises(core.PackError, match=re.escape(path)):
        do_pack(repo, remove=True)
    assert (repo.root / path / "a.md").is_file()


def test_a_closed_part_over_the_hard_limit_is_deleted(repo: Repo, monkeypatch):
    path = repo.item("old-item")
    monkeypatch.setattr(core, "HARD_LIMIT", 10)
    with pytest.raises(core.PackError, match="larger than"):
        do_pack(repo, remove=True)
    assert (repo.root / path).is_dir() and list(repo.archive.glob("*")) == []


def test_a_low_part_limit_starts_a_new_part_and_never_splits_an_item(repo: Repo):
    files = {"a.md": "a" * 300, "b.md": "b" * 300}
    one, two, three = (
        repo.item(name, files) for name in ("item-1", "item-2", "item-3")
    )
    big = repo.item("item-big", {"a.md": "a" * 2000})
    result = do_pack(repo, remove=True, part_limit=1300)
    assert status(result.plan, big) == ("skip", "larger than one part")
    assert (repo.root / big).is_dir()
    assert [p[0] for p in result.parts] == [f"{WEEK}.zip", f"{WEEK}-2.zip"]
    holder = {}
    for name, sha, _size in result.parts:
        with zipfile.ZipFile(repo.archive / name) as archive:
            names = archive.namelist()
        assert sum(600 for item in (one, two, three) if f"{item}/a.md" in names) <= 1300
        for item in (one, two, three):
            inside = [n for n in names if n.startswith(item + "/")]
            assert len(inside) in (0, 2)  # an item is whole in one part
            if inside:
                holder[item] = (name, sha)
        assert not any(n.startswith(big + "/") for n in names)
    assert holder[one][0] == holder[two][0] != holder[three][0]
    assert {r[0]: (r[1], r[2]) for r in rows(repo)} == holder


def test_index_rows_continue_in_a_second_file_at_the_byte_limit(repo: Repo):
    path = repo.item("old-item")
    repo.archive.mkdir(parents=True)
    first = repo.archive / f"{WEEK}.index.tsv"
    text = core.INDEX_HEAD
    for number in range(10_000):
        line = (
            "\t".join([f"filler/{number}", "p.zip", "0" * 64, "x" * 150, "1", "1", OLD])
            + "\n"
        )
        if len(text) + len(line) > 199_950:
            break
        text += line
    assert len(text) > 199_600
    assert text.count("\n") < 1000
    first.write_text(text)
    do_pack(repo, remove=True)
    assert first.read_text() == text
    second = (repo.archive / f"{WEEK}-2.index.tsv").read_text().splitlines()
    assert second[0] + "\n" == core.INDEX_HEAD and second[1].startswith(path + "\t")
    assert len(first.read_bytes()) <= 200_000


def test_index_rows_continue_in_a_second_file_at_the_line_limit(repo: Repo):
    path = repo.item("old-item")
    repo.archive.mkdir(parents=True)
    first = repo.archive / f"{WEEK}.index.tsv"
    text = core.INDEX_HEAD + "".join(
        f"f/{n}\tp\t0\t0\t1\t1\t{OLD}\n" for n in range(998)
    )
    first.write_text(text)
    do_pack(repo, remove=True)
    assert first.read_text().count("\n") == 999
    assert (
        (repo.archive / f"{WEEK}-2.index.tsv")
        .read_text()
        .splitlines()[1]
        .startswith(path)
    )


def test_packing_twice_into_one_week_keeps_the_first_run(repo: Repo):
    first = repo.item("first")
    one = do_pack(repo, remove=True)
    part = repo.archive / one.parts[0][0]
    part_bytes, first_rows = part.read_bytes(), rows(repo)
    second = repo.item("second")
    two = do_pack(repo, remove=True)
    assert [p[0] for p in two.parts] == [f"{WEEK}-2.zip"]
    assert part.read_bytes() == part_bytes
    assert rows(repo)[: len(first_rows)] == first_rows
    with zipfile.ZipFile(part) as archive:
        assert archive.read(f"{first}/a.md") == b"first\n"
    with zipfile.ZipFile(repo.archive / f"{WEEK}-2.zip") as archive:
        assert archive.read(f"{second}/a.md") == b"second\n"
    assert [r[0] for r in rows(repo)] == [first, second]


# ------------------------------------------------------------------ rerun


def test_an_indexed_item_is_not_packed_again_and_is_removed_on_request(repo: Repo):
    path = repo.item("old-item")
    do_pack(repo)
    assert status(do_plan(repo), path) == ("packed", "")
    again = do_pack(repo, remove=True)
    assert again.parts == [] and again.finished == [path]
    assert not (repo.root / path).exists() and len(rows(repo)) == 1
    assert len(list(repo.archive.glob("*.zip"))) == 1


def test_an_item_indexed_with_other_content_is_skipped(repo: Repo):
    path = repo.item("old-item")
    do_pack(repo)
    repo.write(f"{path}/a.md", "changed\n")
    repo.commit("change")
    again = do_pack(repo, remove=True)
    assert status(again.plan, path) == ("skip", "already indexed with other content")
    assert again.parts == [] and (repo.root / path / "a.md").is_file()


def test_a_run_stopped_before_its_rows_is_finished_by_the_rerun(
    repo: Repo, monkeypatch
):
    path = repo.item("old-item")
    real = core.append_rows

    def stop(root, week, new_rows):
        raise OSError("stopped")

    monkeypatch.setattr(core, "append_rows", stop)
    with pytest.raises(core.PackError):
        do_pack(repo, remove=True)
    assert [p.name for p in repo.archive.glob("*.zip")] == [f"{WEEK}.zip"] and rows(
        repo
    ) == []
    monkeypatch.setattr(core, "append_rows", real)
    again = do_pack(repo, remove=True)
    assert again.parts == [] and again.finished == [path]
    assert [p.name for p in repo.archive.glob("*.zip")] == [f"{WEEK}.zip"]
    (row,) = rows(repo)
    assert row[0] == path and row[1] == f"{WEEK}.zip"
    assert row[2] == core.sha256_file(repo.archive / f"{WEEK}.zip")
    assert not (repo.root / path).exists()


def test_a_missing_row_added_without_removal_is_reported_as_written(
    repo: Repo, monkeypatch
):
    path = repo.item("old-item")
    real = core.append_rows
    monkeypatch.setattr(
        core, "append_rows", lambda *a: (_ for _ in ()).throw(OSError("x"))
    )
    with pytest.raises(core.PackError):
        do_pack(repo)
    with pytest.raises(core.PackError, match=re.escape(path)):
        do_pack(repo)  # the rerun path names the row as well
    monkeypatch.setattr(core, "append_rows", real)
    again = do_pack(repo)
    assert again.written == [f"{core.ARCHIVE_DIR}/{WEEK}.index.tsv"]
    assert (repo.root / path).is_dir() and rows(repo)[0][0] == path


def test_members_in_a_part_that_differ_from_the_item_are_skipped(
    repo: Repo, monkeypatch
):
    path = repo.item("old-item")
    monkeypatch.setattr(
        core, "append_rows", lambda *a: (_ for _ in ()).throw(OSError("x"))
    )
    with pytest.raises(core.PackError):
        do_pack(repo)
    monkeypatch.undo()
    repo.write(f"{path}/a.md", "changed\n")
    repo.commit("change")
    assert status(do_plan(repo), path) == ("skip", "in a part without an index row")


def test_a_temporary_part_of_a_stopped_run_is_reported_and_deleted(repo: Repo):
    repo.item("old-item")
    repo.archive.mkdir(parents=True)
    (repo.archive / f"{WEEK}{core.TMP_SUFFIX}").write_bytes(b"half a part")
    assert (
        status(do_plan(repo), f"{DONE}/old-item")[0] == "pack"
    )  # not read as an archive
    result = do_pack(repo)
    assert result.leftovers == [f"{WEEK}{core.TMP_SUFFIX}"]
    assert sorted(p.name for p in repo.archive.iterdir()) == [
        f"{WEEK}.index.tsv",
        f"{WEEK}.zip",
    ]


# ------------------------------------------------------------------ skip rules


def _untracked(repo: Repo, path: str) -> None:
    repo.write(f"{path}/new.txt", "new\n")


def _ignored(repo: Repo, path: str) -> None:
    repo.write(".gitignore", "*.tmp\n")
    repo.commit("ignore")
    repo.write(f"{path}/cache.tmp", "x\n")


def _modified(repo: Repo, path: str) -> None:
    repo.write(f"{path}/a.md", "edited\n")


def _mode_only(repo: Repo, path: str) -> None:
    os.chmod(repo.root / path / "a.md", 0o755)


def _symlink(repo: Repo, path: str) -> None:
    (repo.root / path / "link").symlink_to("a.md")
    repo.commit("link")


def _secret(repo: Repo, path: str) -> None:
    repo.write(f"{path}/log.txt", f"key = {token()}\n")
    repo.commit("secret")


def _kept(repo: Repo, path: str) -> None:
    repo.write("tests/test_reader.py", f'P = "{path}/a.md"\n')
    repo.commit("reader")


@pytest.mark.parametrize(
    ("spoil", "reason"),
    [
        (_untracked, "holds a file git does not track"),
        (_ignored, "holds an ignored file"),
        (_modified, "holds a tracked file that differs from the index"),
        (_mode_only, "holds a tracked file that differs from the index"),
        (
            _symlink,
            "holds a symbolic link or another entry that is not a regular file or folder",
        ),
        (_secret, "a file has a secret hit"),
        (_kept, "on the keep list (tests/test_reader.py:1)"),
    ],
)
def test_skip_rules(repo: Repo, spoil, reason: str):
    path = repo.item("old-item")
    other = repo.item("other")
    spoil(repo, path)
    before = {k: v for k, v in repo.tree().items() if k.startswith(path + "/")}
    result = do_pack(repo, remove=True)
    assert status(result.plan, path) == ("skip", reason)
    assert {k: v for k, v in repo.tree().items() if k.startswith(path + "/")} == before
    assert result.packed == [other]
    for part in repo.archive.glob("*.zip"):
        with zipfile.ZipFile(part) as archive:
            assert not any(n.startswith(path + "/") for n in archive.namelist())


def test_an_old_redaction_marker_alone_is_not_a_secret_hit(tmp_path: Path):
    marker = secrets._MARKER.decode() + "github-token]"
    clean = tmp_path / "clean.log"
    clean.write_text(f"key = {marker}\nmore\n")
    assert core.secret_hit(clean) is False
    dirty = tmp_path / "dirty.log"
    dirty.write_text(f"key = {marker}\nother = {token()}\n")
    assert core.secret_hit(dirty) is True


# ------------------------------------------------------------------ keep list


def test_keep_list_strings(repo: Repo, monkeypatch):
    literal, regex, parent_only, extra, wild = (
        repo.item(name) for name in ("lit", "rex", "parent-only", "extra", "wild-7")
    )
    repo.write("tests/test_a.py", f'\n\nP = "{literal}/sub/b.txt"\nQ = "{DONE}"\n')
    repo.write(
        ".pre-commit-config.yaml", "exclude: |\n  ^\\.dev/tasks/done/rex/(a\\.md|x)$\n"
    )
    repo.commit("readers")
    monkeypatch.setattr(
        core,
        "EXTRA_KEEP",
        [
            (f"{extra}/sub", "tests/test_b.py:9"),
            (f"{DONE}/wild-*", "scripts/scan.py:4"),
        ],
    )
    result = do_pack(repo, remove=True)
    assert status(result.plan, literal) == (
        "skip",
        "on the keep list (tests/test_a.py:3)",
    )
    assert status(result.plan, regex) == (
        "skip",
        "on the keep list (.pre-commit-config.yaml:2)",
    )
    assert status(result.plan, extra) == (
        "skip",
        "on the keep list (tests/test_b.py:9)",
    )
    assert status(result.plan, wild) == ("skip", "on the keep list (scripts/scan.py:4)")
    assert result.packed == [parent_only]


def test_collected_strings_forms(repo: Repo):
    repo.write(
        "scripts/s.py",
        'A = ".dev/x/y.json"\nB = "see .dev/x/z."\nC = "a.dev/no"\nD = ".dev/q\\n"\n',
    )
    repo.write("src/superclaude/hooks/h.sh", "grep -E '^\\.dev/h/(a|b)\\.log$'\n")
    repo.commit("strings")
    assert core.collected_strings(repo.root) == [
        (".dev/x/y.json", "scripts/s.py:1"),
        (".dev/x/z", "scripts/s.py:2"),
        (".dev/q", "scripts/s.py:4"),
        (".dev/h", "src/superclaude/hooks/h.sh:1"),
    ]


def test_the_string_scan_ignores_the_colour_setting_and_fails_loudly(
    repo: Repo, monkeypatch
):
    path = repo.item("old-item")
    repo.write("tests/test_reader.py", f'P = "{path}/a.md"\n')
    repo.commit("reader")
    repo.git("config", "color.ui", "always")
    assert core.KeepList(repo.root).item(path) == "tests/test_reader.py:1"
    monkeypatch.setattr(core, "KEEP_SOURCES", ("tests", ":(nosuchmagic)x"))
    with pytest.raises(RuntimeError):
        core.collected_strings(repo.root)


def test_the_real_extra_keep_covers_the_recorded_reflect_runs():
    reflect = ROOT / ".dev" / "reflect"
    if not reflect.is_dir():
        pytest.skip("no .dev/reflect folder in this checkout")
    keep = core.KeepList(ROOT)
    source = (ROOT / "tests/review/test_review_manifest.py").read_text()
    names = re.findall(r'"([A-Za-z0-9]+-\d{8}-\d{6}-shadow\d+)"', source)
    assert len(set(names)) >= 13
    base = ".dev" + "/reflect"
    for name in names:
        assert keep.item(f"{base}/pre-TASK-WF-{name}"), name
    for folder in reflect.glob("pre-*"):
        assert keep.item(f"{base}/{folder.name}"), folder.name
    assert keep.item(f"{base}/pre-anything") == "scripts/reflect_verdict_replay.py:92"


def test_the_real_keep_list_keeps_the_named_items_and_not_every_package():
    keep = core.KeepList(ROOT)
    done = ".dev" + "/tasks/done"
    where = keep.item(f"{done}/TASK-WF-planTheFixForIss-20261123-185337")
    assert where and where.split(":")[0] in (
        "tests/test_precommit_evidence_exclusions.py",
        ".pre-commit-config.yaml",
    )
    assert keep.item(".dev" + "/tasks/archive/TASK-WF-planTheFixForIss-20261123-180531")
    assert keep.item(
        ".dev"
        + "/troubleshoot/bug-swarm-refactor-find-recommends-unavailable-20261123170314"
    )
    assert keep.item(f"{done}/TASK-WF-nobodyNamesThis-20260101-000000") is None
    packages = [p.name for p in (ROOT / done).glob("TASK-*") if p.is_dir()]
    if len(packages) > 20:
        kept = [name for name in packages if keep.item(f"{done}/{name}")]
        assert len(kept) < len(packages) / 2, kept[:5]


def test_extra_keep_entries_name_their_file_and_line():
    for pattern, where in core.EXTRA_KEEP:
        name, _, line = where.partition(":")
        assert pattern.startswith(".dev/") and line.isdigit()
        assert (ROOT / name).is_file(), where
        assert int(line) <= len((ROOT / name).read_text().splitlines()), where


def test_week_names():
    assert core.week_of(date(2027, 1, 1)) == "2026-W53"
    assert core.week_of(date(2026, 1, 5)) == "2026-W02"
