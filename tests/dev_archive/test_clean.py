"""The dry run of ``superclaude dev-archive clean``: classes, keep rules, reference search."""

from __future__ import annotations

import io
import tarfile
import zipfile
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.dev_archive import clean, core
from superclaude.cli.main import main

from .conftest import TODAY, Repo

REF = "origin/integration"
LOG = ".dev/runs/r1/out.log"
YOUNG = "2027-01-30T12:00:00+00:00"


def token() -> str:
    return "gh" + "p_" + "A" * 30  # built here so that this file holds no token


def share(repo: Repo) -> None:
    """Make the shared ref name the commit HEAD names."""
    repo.git("update-ref", f"refs/remotes/{REF}", "HEAD")


def log(repo: Repo, path: str = LOG, data: str | bytes = "line\n") -> str:
    repo.write(path, data)
    repo.commit(f"add {path}")
    return path


def do(repo: Repo, tmp_path: Path, **options) -> tuple[clean.CleanPlan, list[str]]:
    """A dry run, and the paths its list file names."""
    target = tmp_path / "clean.list"
    plan = clean.plan_clean(repo.root, today=TODAY, list_out=target, **options)
    rows = target.read_text(encoding="utf-8").splitlines()[1:]
    return plan, [row.split("\t")[1] for row in rows]


def reason(plan: clean.CleanPlan, path: str) -> str:
    return next(c for c in plan.candidates if c.path == path).reason


def kept(repo: Repo, tmp_path: Path, path: str, why: str, **options) -> clean.CleanPlan:
    plan, listed = do(repo, tmp_path, **options)
    assert reason(plan, path) == why
    assert path not in listed
    return plan


# ------------------------------------------------------------------ classes, list, no writes


def test_an_old_unnamed_log_would_be_deleted_and_is_on_the_list(repo: Repo, tmp_path):
    path = log(repo)
    share(repo)
    target = tmp_path / "clean.list"
    plan = clean.plan_clean(repo.root, today=TODAY, list_out=target)
    assert [c.path for c in plan.delete] == [path]
    head = repo.git("rev-parse", "HEAD").strip()
    first, row = target.read_text().splitlines()
    assert first.split("\t") == ["clean", "7", REF, "[]", head]
    assert row.split("\t") == [
        "run-logs",
        path,
        "5",
        core.sha256_file(repo.root / path),
        head,
    ]


def test_classes_jsonl_needs_a_million_bytes_and_other_files_are_no_candidates(
    repo: Repo, tmp_path
):
    repo.write(".dev/runs/r1/small.jsonl", "x" * 999_999)
    repo.write(".dev/runs/r1/big.jsonl", "x" * 1_000_000)
    repo.write(".dev/runs/r1/notes.md", "x\n")
    repo.write("logs/outside.log", "x\n")
    log(repo)
    share(repo)
    plan, listed = do(repo, tmp_path)
    assert {c.path: c.cls for c in plan.candidates} == {
        ".dev/runs/r1/big.jsonl": "jsonl-streams",
        LOG: "run-logs",
    }
    assert sorted(listed) == [".dev/runs/r1/big.jsonl", LOG]
    only, _ = do(repo, tmp_path, class_name="run-logs")
    assert [c.path for c in only.candidates] == [LOG]
    with pytest.raises(core.Refused, match="no such class"):
        clean.plan_clean(repo.root, class_name="everything")


def test_a_shared_ref_that_does_not_exist_is_refused(repo: Repo):
    log(repo)
    with pytest.raises(core.Refused, match="no such commit"):
        clean.plan_clean(repo.root, today=TODAY)


def test_without_the_two_options_nothing_is_written_and_with_them_only_those(
    repo: Repo, monkeypatch
):
    log(repo)
    repo.write("docs/notes.md", f"see {LOG}\n")
    repo.commit("notes")
    share(repo)
    monkeypatch.chdir(repo.root)
    before = repo.tree()
    status = repo.git("status", "--porcelain")
    done = CliRunner().invoke(main, ["dev-archive", "clean"])
    assert done.exit_code == 0, done.output
    assert repo.tree() == before
    assert repo.git("status", "--porcelain") == status
    done = CliRunner().invoke(
        main,
        ["dev-archive", "clean", "--list-out", "o/l.tsv", "--hits-out", "o/h.tsv"],
    )
    assert done.exit_code == 0, done.output
    after = repo.tree()
    assert set(after) - set(before) == {"o/l.tsv", "o/h.tsv"}
    assert {k: v for k, v in after.items() if k in before} == before
    assert "list file: o/l.tsv" in done.output and "hits file: o/h.tsv" in done.output


# ------------------------------------------------------------------ one test per keep rule


def test_keep_untracked(repo: Repo, tmp_path):
    repo.write(LOG, "line\n")
    share(repo)
    kept(repo, tmp_path, LOG, "git does not track the file (untracked or ignored)")


def test_keep_ignored(repo: Repo, tmp_path):
    repo.write(".gitignore", "*.log\n")
    repo.commit("ignore")
    share(repo)
    repo.write(LOG, "line\n")
    assert repo.git("status", "--porcelain") == ""
    kept(repo, tmp_path, LOG, "git does not track the file (untracked or ignored)")


@pytest.mark.parametrize("prefix", [".dev/tasks/", ".dev/decide/shadow/"])
def test_keep_under_a_folder_that_is_never_cleaned(repo: Repo, tmp_path, prefix: str):
    path = log(repo, f"{prefix}x/out.log")
    share(repo)
    kept(repo, tmp_path, path, f"under {prefix}")


@pytest.mark.parametrize(
    "marker,path",
    [
        ("freeze.json", ".dev/eval/study/runs/out.log"),
        ("frozen.sha256", ".dev/eval/study/runs/out.log"),
        ("frozen/case.md", ".dev/eval/study/frozen/out.log"),  # inside the folder
        ("frozen/case.md", ".dev/eval/study/out.log"),  # beside the folder
    ],
)
def test_keep_inside_a_frozen_study(repo: Repo, tmp_path, marker: str, path: str):
    repo.write(f".dev/eval/study/{marker}", "{}\n")
    log(repo, path)
    share(repo)
    kept(repo, tmp_path, path, "inside a frozen study (.dev/eval/study)")


def test_keep_bare_name_in_a_freeze_file_of_another_folder(repo: Repo, tmp_path):
    repo.write(".dev/eval/study/freeze.json", '{"files": ["out.log"]}\n')
    log(repo)
    share(repo)
    kept(
        repo,
        tmp_path,
        LOG,
        "a frozen record names it (.dev/eval/study/freeze.json)",
    )


def test_keep_on_the_keep_list(repo: Repo, tmp_path):
    repo.write("tests/test_reader.py", 'P = ".dev/runs/r1"\n')
    log(repo)
    share(repo)
    kept(repo, tmp_path, LOG, "on the keep list (tests/test_reader.py:1)")


def test_a_string_that_names_only_dev_or_a_first_level_folder_keeps_nothing(
    repo: Repo, tmp_path
):
    repo.write(
        "tests/test_reader.py", 'A = ".dev/"\nB = ".dev/runs"\nC = ".dev/runs/"\n'
    )
    log(repo)
    share(repo)
    assert core.KeepList(repo.root).item(
        ".dev/runs"
    )  # the same strings keep it in pack
    plan, listed = do(repo, tmp_path)
    assert reason(plan, LOG) == ""
    assert listed == [LOG]


def test_keep_a_file_directly_under_dev_that_a_test_names(repo: Repo, tmp_path):
    repo.write(
        "tests/test_reader.py", 'P = r"\\.dev/run\\.log"\n'
    )  # a pattern, no text hit
    path = log(repo, ".dev/run.log")
    share(repo)
    kept(repo, tmp_path, path, "on the keep list (tests/test_reader.py:1)")


def test_keep_bare_name_in_a_tracked_freeze_file_deleted_without_a_commit(
    repo: Repo, tmp_path
):
    repo.write(".dev/eval/study/freeze.json", '{"files": ["out.log"]}\n')
    log(repo)
    share(repo)
    (repo.root / ".dev/eval/study/freeze.json").unlink()
    kept(
        repo,
        tmp_path,
        LOG,
        "a frozen record names it (.dev/eval/study/freeze.json)",
    )


def test_keep_locally_modified(repo: Repo, tmp_path):
    log(repo)
    share(repo)
    repo.write(LOG, "changed\n")
    kept(repo, tmp_path, LOG, "its content differs from the blob HEAD holds")


def test_keep_too_young(repo: Repo, tmp_path):
    repo.write(LOG, "line\n")
    repo.commit("young", when=YOUNG)
    share(repo)
    kept(repo, tmp_path, LOG, "younger than 7 days")
    plan, listed = do(repo, tmp_path, min_age_days=1)
    assert listed == [LOG]


def test_keep_last_change_not_on_the_shared_ref(repo: Repo, tmp_path):
    share(repo)
    log(repo)
    commit = repo.git("rev-parse", "HEAD").strip()
    kept(repo, tmp_path, LOG, f"its last change ({commit[:12]}) is not on {REF}")


def test_keep_secret_hit(repo: Repo, tmp_path):
    log(repo, data=f"key = {token()}\n")
    share(repo)
    kept(repo, tmp_path, LOG, "has a secret hit")


@pytest.mark.parametrize(
    "record,text",
    [
        ("docs/notes.md", f"first\nsee {LOG}\n"),  # the full path
        ("docs/notes.md", "first\nsee r1/out.log\n"),  # a two-part ending
        (".dev/runs/r1/README.md", "first\nsee out.log\n"),  # the bare name, own entry
    ],
)
def test_keep_named_in_another_tracked_file(repo: Repo, tmp_path, record, text):
    repo.write(record, text)
    log(repo)
    share(repo)
    plan = kept(repo, tmp_path, LOG, f"a record names it ({record}:2)")
    assert [(h.record, h.line, h.counted) for h in plan.hits] == [(record, 2, True)]


def test_a_bare_name_outside_the_entry_folder_keeps_nothing(repo: Repo, tmp_path):
    repo.write("docs/notes.md", "see out.log\n")
    repo.write(".dev/runs/r2/README.md", "see out.log\n")
    log(repo)
    share(repo)
    plan, listed = do(repo, tmp_path)
    assert listed == [LOG] and plan.hits == []


def test_keep_named_only_in_a_record_on_the_shared_ref(repo: Repo, tmp_path):
    repo.write("docs/notes.md", f"see {LOG}\n")
    log(repo)
    share(repo)
    repo.git("rm", "-q", "docs/notes.md")
    repo.commit("drop the notes")
    plan = kept(
        repo, tmp_path, LOG, "a record names it (on the shared ref, docs/notes.md:1)"
    )
    assert [h.where for h in plan.hits] == ["shared-ref"]


# ------------------------------------------------------------------ archives


def archive(repo: Repo, kind: str, members: dict[str, bytes]) -> str:
    name = f"2026-W23.{kind}"
    target = repo.archive / name
    target.parent.mkdir(parents=True, exist_ok=True)
    if kind == "zip":
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as out:
            for member, data in members.items():
                out.writestr(member, data)
    else:
        with tarfile.open(target, "w:gz") as out:
            for member, data in members.items():
                info = tarfile.TarInfo(member)
                info.size = len(data)
                out.addfile(info, io.BytesIO(data))
    return name


@pytest.mark.parametrize("kind", ["zip", "tgz"])
@pytest.mark.parametrize("committed", [True, False])
def test_keep_named_only_inside_an_archive_member(
    repo: Repo, tmp_path, kind: str, committed: bool
):
    log(repo)
    name = archive(
        repo, kind, {"x/notes.md": f"a\nsee {LOG}\n".encode(), "x/raw.bin": b"\xff\xfe"}
    )
    if committed:
        repo.commit("archive")
    share(repo)
    place = f".dev/tasks/done-archive/{name} member x/notes.md:2"
    plan = kept(repo, tmp_path, LOG, f"a record names it ({place})")
    assert (
        plan.not_text == 1
    )  # the member that is not UTF-8 text is counted, not searched
    (hit,) = plan.hits
    assert (hit.where, hit.member, hit.string) == ("archive", "x/notes.md", LOG)


@pytest.mark.parametrize("kind", ["zip", "tgz"])
def test_keep_bare_name_in_a_frozen_record_inside_an_archive(repo, tmp_path, kind):
    log(repo)
    data = b"\xff\x00 out.log \x00"  # read as bytes, text or not
    name = archive(repo, kind, {"study/frozen/case.bin": data})
    share(repo)
    kept(
        repo,
        tmp_path,
        LOG,
        f"a frozen record names it ({name} member study/frozen/case.bin)",
    )


def test_an_archive_that_cannot_be_read_stops_the_run(repo: Repo):
    log(repo)
    share(repo)
    repo.write(".dev/tasks/done-archive/2026-W23.zip", b"not a zip")
    with pytest.raises(core.Refused, match="cannot be read"):
        clean.plan_clean(repo.root, today=TODAY)


# ------------------------------------------------------------------ ignored hits


def hits_rows(path: Path) -> list[list[str]]:
    head, *rows = path.read_text(encoding="utf-8").splitlines()
    assert head + "\n" == clean.HITS_HEAD
    return [row.split("\t") for row in rows]


@pytest.mark.parametrize(
    "record,extra",
    [
        (".dev/runs/CLEANUP-SUMMARY.md", ()),
        (".dev/runs/CLEANUP-SUMMARY-2.md", ()),
        ("docs/old/notes.md", ("--not-a-record", "docs/old")),
    ],
)
def test_an_ignored_hit_keeps_nothing_and_is_shown_as_ignored(
    repo: Repo, tmp_path, monkeypatch, record: str, extra: tuple[str, ...]
):
    repo.write(record, f"deleted: {LOG}\n")
    log(repo)
    share(repo)
    monkeypatch.chdir(repo.root)
    listed, hits = tmp_path / "l.tsv", tmp_path / "h.tsv"
    done = CliRunner().invoke(
        main,
        ["dev-archive", "clean", "--list-out", str(listed), "--hits-out", str(hits)]
        + list(extra),
    )
    assert done.exit_code == 0, done.output
    assert f"delete\t5\t{LOG}\t-" in done.output
    assert "would be deleted: 1 files, 5 bytes" in done.output
    assert "hits of the reference search: 0 counted, 1 ignored" in done.output
    if extra:
        assert "not a record: docs/old" in done.output
    assert [r.split("\t")[1] for r in listed.read_text().splitlines()[1:]] == [LOG]
    assert hits_rows(hits) == [[LOG, "ignored", LOG, "worktree", record, "-", "1"]]


def test_a_counted_hit_beside_an_ignored_one_still_keeps_the_file(repo, tmp_path):
    repo.write(".dev/runs/CLEANUP-SUMMARY.md", f"deleted: {LOG}\n")
    repo.write("docs/notes.md", f"see {LOG}\n")
    log(repo)
    share(repo)
    plan = kept(repo, tmp_path, LOG, "a record names it (docs/notes.md:1)")
    assert sorted(h.counted for h in plan.hits) == [False, True]


def test_the_hits_file_has_a_row_for_every_hit_with_no_cap(repo: Repo, tmp_path):
    paths = [f".dev/runs/r{n:03d}/out.log" for n in range(250)]
    for path in paths:
        repo.write(path, "line\n")
    repo.write("docs/index.md", "".join(f"{p}\n" for p in paths))
    repo.commit("250 logs")
    share(repo)
    hits = tmp_path / "h.tsv"
    plan = clean.plan_clean(repo.root, today=TODAY, hits_out=hits)
    assert plan.delete == [] and len(plan.candidates) == 250
    rows = hits_rows(hits)
    assert [(r[0], r[1], r[4], r[6]) for r in rows] == [
        (p, "counted", "docs/index.md", str(n)) for n, p in enumerate(paths, 1)
    ]
