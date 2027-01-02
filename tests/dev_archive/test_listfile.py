"""The exact list of a dry run and the exact staging of a real run."""

from __future__ import annotations

from pathlib import Path

import pytest

from superclaude.cli.dev_archive import core

from .conftest import DONE, TODAY, Repo

WEEK = "2026-W23"


def listed(repo: Repo, tmp_path: Path, **options) -> tuple[Path, str]:
    target = tmp_path / "pack.list"
    core.plan(repo.root, DONE, 30, today=TODAY, list_out=target, **options)
    return target, core.sha256_file(target)


def real(
    repo: Repo, target: Path, sha: str, *, remove: bool = True, **options
) -> core.PackResult:
    return core.pack(
        repo.root,
        DONE,
        options.pop("age", 30),
        write=True,
        remove=remove,
        today=TODAY,
        list_file=target,
        list_sha256=sha,
        **options,
    )


def porcelain(repo: Repo) -> dict[str, str]:
    lines = repo.git("status", "--porcelain=v1", "-uall").splitlines()
    return {line[3:]: line[:2] for line in lines}


# ------------------------------------------------------------------ list file


def test_plan_with_a_list_path_writes_that_one_file(repo: Repo, tmp_path: Path):
    old = repo.item("old-item")
    repo.item("young", when="2027-01-25T12:00:00+00:00")
    repo.item("with-new-file")
    repo.write(f"{DONE}/with-new-file/new.txt", "untracked\n")
    before = repo.tree()
    core.plan(repo.root, DONE, 30, today=TODAY)
    assert repo.tree() == before
    target = repo.root / ".dev/evidence/dev-archive/pack.list"
    result = core.plan(repo.root, DONE, 30, today=TODAY, list_out=target)
    after = repo.tree()
    assert after.pop(".dev/evidence/dev-archive/pack.list")
    assert after == before
    head, row = target.read_text().splitlines()
    assert head.split("\t") == [
        "pack",
        DONE,
        "30",
        repo.git("rev-parse", "HEAD").strip(),
    ]
    (item,) = [i for i in result.items if i.path == old]
    assert row.split("\t") == [
        old,
        item.age_date,
        WEEK,
        "2",
        str(item.bytes),
        item.digest,
    ]


@pytest.mark.parametrize(
    "case", ["no list", "wrong sha256", "other folder", "other age"]
)
def test_a_real_run_without_the_right_list_changes_nothing(
    repo: Repo, tmp_path: Path, case: str
):
    repo.item("old-item")
    repo.item("other-item", folder=".dev/other")
    target, sha = listed(repo, tmp_path)
    before = repo.tree()
    options = dict(
        write=True, remove=True, today=TODAY, list_file=target, list_sha256=sha
    )
    folder, age = DONE, 30
    if case == "no list":
        options.update(list_file=None, list_sha256=None)
    elif case == "wrong sha256":
        options.update(list_sha256="0" * 64)
    elif case == "other folder":
        folder = ".dev/other"
    else:
        age = 14
    with pytest.raises(core.Refused) as refusal:
        core.pack(repo.root, folder, age, **options)
    assert str(refusal.value)
    assert repo.tree() == before


def test_only_unchanged_listed_items_are_packed(repo: Repo, tmp_path: Path):
    same, edited = repo.item("same"), repo.item("edited")
    target, sha = listed(repo, tmp_path)
    late = repo.item(
        "late"
    )  # old enough by its commit date, but added after the dry run
    repo.write(f"{edited}/a.md", "edited after the dry run\n")
    repo.commit("edit")
    result = real(repo, target, sha)
    assert result.packed == [same]
    assert result.not_on_list == [late] and result.changed == [edited]
    assert not (repo.root / same).exists()
    assert (repo.root / late / "a.md").is_file() and (
        repo.root / edited / "a.md"
    ).is_file()


def test_a_listed_item_that_a_skip_rule_now_stops_is_left(repo: Repo, tmp_path: Path):
    path = repo.item("old-item")
    target, sha = listed(repo, tmp_path)
    repo.write(f"{path}/new.txt", "untracked\n")
    result = real(repo, target, sha)
    assert result.packed == [] and (repo.root / path / "a.md").is_file()
    assert result.changed == [path] and result.not_on_list == []
    (item,) = result.plan.items
    assert item.reason == "holds a file git does not track"


# ------------------------------------------------------------------ staging


def test_staging_stages_exactly_what_the_run_changed(repo: Repo, tmp_path: Path):
    path = repo.item("old-item")
    target, sha = listed(repo, tmp_path)
    repo.write(f"{DONE}/note.txt", "untracked, beside the item\n")
    result = real(repo, target, sha)
    staged, held, listing = core.stage(repo.root, core.changed_paths(result))
    assert held == []
    assert listing.parent == repo.root / core.SPOOL_DIR
    assert listing.read_text().splitlines() == staged
    state = porcelain(repo)
    assert state.pop(f"{DONE}/note.txt") == "??"
    spool = [p for p in state if p.startswith(core.SPOOL_DIR + "/")]
    assert all(state.pop(p) == "??" for p in spool)
    assert state == {
        f"{path}/a.md": "D ",
        f"{path}/sub/b.txt": "D ",
        f"{core.ARCHIVE_DIR}/{WEEK}.zip": "A ",
        f"{core.ARCHIVE_DIR}/{WEEK}.index.tsv": "A ",
    }


@pytest.mark.parametrize("form", ["{}", "./{}", "{}/", "{root}/{}", "x/../{}"])
def test_a_path_under_a_folder_not_to_be_staged_stays_unstaged(
    repo: Repo, tmp_path: Path, form: str
):
    repo.item("old-item")
    kept = repo.item("issue-9", folder=".dev/issues")
    target = tmp_path / "issues.list"
    core.plan(repo.root, ".dev/issues", 30, today=TODAY, list_out=target)
    result = core.pack(
        repo.root,
        ".dev/issues",
        30,
        write=True,
        remove=True,
        today=TODAY,
        list_file=target,
        list_sha256=core.sha256_file(target),
    )
    folder = form.format(".dev/issues", root=repo.root)
    staged, held, listing = core.stage(
        repo.root, core.changed_paths(result), no_stage_under=(folder,)
    )
    assert sorted(held) == [f"{kept}/a.md", f"{kept}/sub/b.txt"]
    unstaged = listing.with_name(listing.name.replace("-changed-", "-unstaged-"))
    assert sorted(unstaged.read_text().splitlines()) == sorted(held)
    state = porcelain(repo)
    assert state[f"{kept}/a.md"] == " D" and state[f"{kept}/sub/b.txt"] == " D"
    assert state[f"{core.ARCHIVE_DIR}/{WEEK}.zip"] == "A "
    assert f"{core.ARCHIVE_DIR}/{WEEK}.zip" in staged


def test_a_rerun_after_a_stop_before_the_rows_stages_the_earlier_part(
    repo: Repo, tmp_path: Path, monkeypatch
):
    path = repo.item("old-item")
    target, sha = listed(repo, tmp_path)
    append = core.append_rows

    def stop(root, week, rows):
        raise OSError("stopped")

    monkeypatch.setattr(core, "append_rows", stop)
    with pytest.raises(core.PackError):
        real(repo, target, sha)
    monkeypatch.setattr(core, "append_rows", append)
    result = real(repo, target, sha)
    assert result.parts == [] and result.finished == [path]
    core.stage(repo.root, core.changed_paths(result))
    state = porcelain(repo)
    assert state[f"{core.ARCHIVE_DIR}/{WEEK}.zip"] == "A "
    assert state[f"{core.ARCHIVE_DIR}/{WEEK}.index.tsv"] == "A "
    assert state[f"{path}/a.md"] == "D "


def test_a_rerun_after_a_stop_before_the_removal_stages_the_earlier_part(
    repo: Repo, tmp_path: Path
):
    path = repo.item("old-item")
    target, sha = listed(repo, tmp_path)
    first = real(repo, target, sha, remove=False)  # rows written, originals still there
    assert first.packed == [path] and (repo.root / path).is_dir()
    result = real(repo, target, sha)
    assert result.parts == [] and result.finished == [path]
    core.stage(repo.root, core.changed_paths(result))
    state = porcelain(repo)
    assert state[f"{core.ARCHIVE_DIR}/{WEEK}.zip"] == "A "
    assert state[f"{core.ARCHIVE_DIR}/{WEEK}.index.tsv"] == "A "
    assert state[f"{path}/a.md"] == "D " and state[f"{path}/sub/b.txt"] == "D "


def test_a_run_that_stops_still_reports_what_earlier_parts_changed(
    repo: Repo, tmp_path: Path, monkeypatch
):
    first = repo.item("old-item")
    repo.item("later-item", when="2026-07-01T12:00:00+00:00")  # another week
    target, sha = listed(repo, tmp_path)
    write, calls = core.write_part, []

    def second_fails(root, part, paths):
        calls.append(part.name)
        if len(calls) == 2:
            raise OSError("stopped")
        write(root, part, paths)

    monkeypatch.setattr(core, "write_part", second_fails)
    with pytest.raises(core.PackError) as stop:
        real(repo, target, sha)
    done = stop.value.result
    assert done is not None and done.packed == [first]
    assert f"{first}/a.md" in core.changed_paths(done)
    assert f"{core.ARCHIVE_DIR}/{WEEK}.zip" in core.changed_paths(done)


def test_an_item_with_a_tab_in_a_name_is_never_listed(repo: Repo, tmp_path: Path):
    path = repo.item("old\titem")
    target, _sha = listed(repo, tmp_path)
    assert target.read_text().count("\n") == 1  # the first line only
    result = core.plan(repo.root, DONE, 30, today=TODAY)
    (item,) = result.items
    assert item.path == path and item.status == "skip"
    assert item.reason == "a name holds a tab or a line break"


def test_a_folder_outside_the_repository_stages_nothing(repo: Repo, tmp_path: Path):
    repo.item("old-item")
    target, sha = listed(repo, tmp_path)
    result = real(repo, target, sha)
    before = porcelain(repo)
    with pytest.raises(core.Refused, match="not inside the repository"):
        core.stage(repo.root, core.changed_paths(result), no_stage_under=("/etc",))
    assert porcelain(repo) == before
