"""The real run of ``superclaude dev-archive clean --write``: list, summary, delete, stage."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.dev_archive import clean, core
from superclaude.cli.main import main

from .conftest import TODAY, Repo
from .test_clean import LOG, REF, YOUNG, archive, log, share, token

CLASS = "run-logs"
SUMMARY = ".dev/runs/r1/CLEANUP-SUMMARY.md"


def dry(repo: Repo, tmp_path: Path, **options) -> tuple[Path, str]:
    """The list file of a dry run, and its sha256."""
    target = tmp_path / "clean.list"
    clean.plan_clean(repo.root, today=TODAY, list_out=target, **options)
    return target, core.sha256_file(target)


def real(repo: Repo, listing: tuple[Path, str], **options) -> clean.CleanResult:
    return clean.run_clean(
        repo.root,
        class_name=CLASS,
        list_file=listing[0],
        list_sha256=listing[1],
        today=TODAY,
        **options,
    )


def cells(repo: Repo, summary: str = SUMMARY) -> list[list[str]]:
    """The cells of every file row of a summary file."""
    rows = (repo.root / summary).read_text(encoding="utf-8").splitlines()
    return [r.strip("| ").split(" | ") for r in rows if r.startswith("| `")]


# ------------------------------------------------------------------ refusals


@pytest.mark.parametrize(
    "build,why",
    [
        (lambda f, s: ["--list", f, "--list-sha256", s], "--write needs one named"),
        (
            lambda f, s: ["--class", CLASS, "--list-sha256", s],
            "--write needs one named",
        ),
        (lambda f, s: ["--class", CLASS, "--list", f], "--write needs one named"),
        (
            lambda f, s: ["--class", CLASS, "--list", f, "--list-sha256", "0" * 64],
            "the sha256 of the list file differs",
        ),
        (
            lambda f, s: [
                "--class",
                CLASS,
                "--list",
                f,
                "--list-sha256",
                s,
                "--min-age-days",
                "8",
            ],
            "the list was made with minimum age 7, this run has 8",
        ),
        (
            lambda f, s: [
                "--class",
                CLASS,
                "--list",
                f,
                "--list-sha256",
                s,
                "--not-a-record",
                "docs",
            ],
            "the list was made with --not-a-record paths []",
        ),
        (
            lambda f, s: [
                "--class",
                CLASS,
                "--list",
                f,
                "--list-sha256",
                s,
                "--list-out",
                "x.tsv",
            ],
            "belong to the dry run",
        ),
        (
            lambda f, s: [
                "--class",
                "everything",
                "--list",
                f,
                "--list-sha256",
                s,
            ],
            "no such class",
        ),
    ],
)
def test_a_refused_real_run_changes_nothing_and_says_why(
    repo: Repo, tmp_path, monkeypatch, build, why: str
):
    log(repo)
    share(repo)
    target, sha = dry(repo, tmp_path)
    monkeypatch.chdir(repo.root)
    before = repo.tree()
    status = repo.git("status", "--porcelain")
    done = CliRunner().invoke(
        main, ["dev-archive", "clean", "--write", *build(str(target), sha)]
    )
    assert done.exit_code != 0
    assert why in done.output
    assert repo.tree() == before
    assert repo.git("status", "--porcelain") == status


@pytest.mark.parametrize(
    "extra", [["--stage"], ["--list", "x"], ["--no-stage-under", "docs"]]
)
def test_the_options_of_the_real_run_need_write(repo: Repo, monkeypatch, extra):
    log(repo)
    share(repo)
    monkeypatch.chdir(repo.root)
    before = repo.tree()
    done = CliRunner().invoke(main, ["dev-archive", "clean", *extra])
    assert done.exit_code == 2 and "need --write" in done.output
    assert repo.tree() == before


def test_a_list_made_with_another_shared_ref_is_refused(repo: Repo, tmp_path):
    log(repo)
    share(repo)
    repo.git("update-ref", "refs/remotes/origin/other", "HEAD")
    listing = dry(repo, tmp_path)
    with pytest.raises(core.Refused, match="the list was made with shared ref"):
        real(repo, listing, shared_ref="origin/other")
    assert (repo.root / LOG).is_file()


# ------------------------------------------------------------------ delete and summary


def test_a_listed_file_is_deleted_after_its_summary_row(repo: Repo, tmp_path):
    data = "INFO start\nERROR one\nERROR two\n\nlast line\n"
    log(repo, data=data)
    share(repo)
    commit = repo.git("rev-parse", "HEAD").strip()
    sha = hashlib.sha256(data.encode()).hexdigest()
    result = real(repo, dry(repo, tmp_path))
    assert [c.path for c in result.deleted] == [LOG] and result.errors == []
    assert not (repo.root / LOG).exists()
    assert result.summaries == [SUMMARY] and result.changed == [LOG, SUMMARY]
    (row,) = cells(repo)
    assert row[:6] == [f"`{LOG}`", CLASS, str(len(data)), sha, "5", commit]
    assert row[6] == (
        "lines per level: DEBUG 0, INFO 1, WARNING 0, ERROR 2, CRITICAL 0; "
        "last lines: INFO start / ERROR one / ERROR two / last line"
    )
    shown = repo.git("show", f"{commit}:{LOG}")
    assert hashlib.sha256(shown.encode()).hexdigest() == sha
    again = real(
        repo, dry(repo, tmp_path)
    )  # the summary file names it; nothing is left
    assert again.deleted == [] and again.plan.candidates == []


def test_one_cli_run_deletes_reports_and_stages_exactly(
    repo: Repo, tmp_path, monkeypatch
):
    log(repo)
    other = log(repo, ".dev/runs/r2/out.log")
    held = log(repo, ".dev/keep/r3/out.log")
    share(repo)
    repo.write(".dev/runs/r1/beside.txt", "mine\n")  # untracked, beside a deleted file
    target, sha = dry(repo, tmp_path)
    monkeypatch.chdir(repo.root)
    done = CliRunner().invoke(
        main,
        [
            "dev-archive",
            "clean",
            "--write",
            "--class",
            CLASS,
            "--list",
            str(target),
            "--list-sha256",
            sha,
            "--stage",
            "--no-stage-under",
            ".dev/keep",
        ],
    )
    assert done.exit_code == 0, done.output
    assert f"deleted\t5\t{LOG}\t-" in done.output
    assert "deleted: 3 files, 15 bytes" in done.output
    assert "staged: 4 exact paths" in done.output
    assert "left unstaged: 2 paths" in done.output
    status = set(repo.git("status", "--porcelain").splitlines())
    assert {line for line in status if ".dev/evidence" not in line} == {
        f"D  {LOG}",
        f"A  {SUMMARY}",
        f"D  {other}",
        "A  .dev/runs/r2/CLEANUP-SUMMARY.md",
        f" D {held}",
        "?? .dev/keep/r3/CLEANUP-SUMMARY.md",
        "?? .dev/runs/r1/beside.txt",
    }


def test_a_jsonl_summary_counts_records_and_gives_the_timestamps():
    rows = [
        {"type": "tool", "ts": "2026-06-01T10:00:00Z"},
        {"type": "tool", "event": "x"},
        {"event": "stop", "ts": "2026-06-02T11:30:00Z"},
        {"other": 1},
    ]
    data = "".join(json.dumps(r) + "\n" for r in rows) + "not json\n"
    assert clean.summarize("a/big.jsonl", data.encode()) == (
        "records per value: type=tool: 2, event=stop: 1; "
        "first timestamp 2026-06-01T10:00:00, last 2026-06-02T11:30:00"
    )


def test_the_summary_writer_never_writes_a_token(repo: Repo):
    data = f"INFO login\nkey = {token()}\n".encode()
    item = clean.Candidate(CLASS, LOG, len(data), sha256="a" * 64, commit="b" * 40)
    repo.write(LOG, data)
    summary = clean.append_summary(repo.root, item, data)
    text = summary.read_text()
    assert token() not in text and "key = " in text
    assert clean._row_written(summary, item)


def test_a_token_that_crosses_a_cut_is_not_written_in_part():
    line = "x" * 190 + " " + token()  # the 200-character cut falls inside the token
    assert "ghp_" not in clean.summarize("a/out.log", f"{line}\n".encode())
    record = json.dumps({"type": "y" * 70 + " " + token(), "ts": "none"})
    assert "ghp_" not in clean.summarize("a/big.jsonl", f"{record}\n".encode())


def test_the_summary_file_is_appended_to_and_keeps_its_earlier_rows(repo: Repo):
    old = b"# mine\n| `.dev/runs/r1/earlier.log` | run-logs | 1 | x | 1 | y | z |"
    repo.write(SUMMARY, old)  # no line break at its end
    data = b"line\n"
    item = clean.Candidate(CLASS, LOG, len(data), sha256="a" * 64, commit="b" * 40)
    written: list[str] = []
    summary = clean.append_summary(repo.root, item, data, written)
    assert written == [SUMMARY]
    now = summary.read_bytes()
    assert now.startswith(old + b"\n| `" + LOG.encode()) and now.endswith(b" |\n")


@pytest.mark.parametrize(
    "old",
    [
        "line\n" * (clean.SUMMARY_MAX_LINES - 1),  # one more row would be line 1,000
        "x" * (clean.SUMMARY_MAX_BYTES - 50) + "\n",  # one more row passes the bytes
    ],
)
def test_at_the_limit_the_summary_continues_in_a_second_file(repo, tmp_path, old):
    repo.write(SUMMARY, old)
    log(repo)
    second = log(repo, ".dev/runs/r1/two.log")
    share(repo)
    result = real(repo, dry(repo, tmp_path))
    assert [c.path for c in result.deleted] == [LOG, second]
    assert result.summaries == [".dev/runs/r1/CLEANUP-SUMMARY-2.md"]
    assert (repo.root / SUMMARY).read_text() == old
    rows = cells(repo, ".dev/runs/r1/CLEANUP-SUMMARY-2.md")
    assert [r[0] for r in rows] == [f"`{LOG}`", f"`{second}`"]
    for name in (SUMMARY, ".dev/runs/r1/CLEANUP-SUMMARY-2.md"):
        data = (repo.root / name).read_bytes()
        assert data.count(b"\n") < clean.SUMMARY_MAX_LINES
        assert len(data) <= clean.SUMMARY_MAX_BYTES


# ------------------------------------------------------------------ what a real run leaves


def test_a_file_committed_after_the_dry_run_is_not_on_the_list(repo: Repo, tmp_path):
    log(repo)
    share(repo)
    listing = dry(repo, tmp_path)
    late = log(repo, ".dev/runs/r2/late.log")
    share(repo)
    result = real(repo, listing)
    assert [c.path for c in result.deleted] == [LOG]
    assert result.left == [(late, "not on the list")]
    assert (repo.root / late).is_file()


def test_a_listed_file_changed_after_the_dry_run_is_left(repo: Repo, tmp_path):
    log(repo)
    share(repo)
    listing = dry(repo, tmp_path)
    repo.write(LOG, "other content\n")
    result = real(repo, listing)
    assert result.deleted == [] and result.left == [(LOG, "changed since the dry run")]
    assert (repo.root / LOG).read_text() == "other content\n"
    assert not (repo.root / SUMMARY).exists()


def test_a_record_added_after_the_dry_run_keeps_the_file(repo: Repo, tmp_path):
    log(repo)
    share(repo)
    listing = dry(repo, tmp_path)
    repo.write("docs/notes.md", f"see {LOG}\n")
    repo.commit("notes")
    result = real(repo, listing)
    assert result.deleted == []
    assert result.left == [(LOG, "a record names it (docs/notes.md:1)")]
    assert (repo.root / LOG).is_file()


def test_a_listed_file_that_is_gone_is_reported(repo: Repo, tmp_path):
    log(repo)
    share(repo)
    listing = dry(repo, tmp_path)
    (repo.root / LOG).unlink()
    result = real(repo, listing)
    assert result.deleted == []
    assert result.left == [(LOG, "on the list, but no such file of the class now")]


def test_every_keep_fixture_survives_a_real_run_whose_list_names_it(
    repo: Repo, tmp_path
):
    """The keep rules are evaluated again at the real run, whatever the list says."""
    runs = ".dev/runs"
    repo.write(".gitignore", "ignored.log\n")
    repo.write(".dev/eval/s1/freeze.json", '{"files": ["special.log"]}\n')
    repo.write(".dev/eval/s2/frozen.sha256", "0  x\n")
    repo.write(".dev/eval/s3/frozen/case.md", "x\n")
    repo.write("tests/test_reader.py", f'P = "{runs}/k"\n')
    repo.write("docs/notes.md", f"{runs}/f/out.log\ne/end.log\n")
    repo.write("docs/gone.md", f"{runs}/g/out.log\n")
    repo.write(f"{runs}/w/README.md", "own.log\n")
    repo.write("tests/test_pattern.py", 'P = r"\\.dev/run\\.log"\n')
    repo.write(".dev/eval/s4/freeze.json", '{"files": ["frz.log"]}\n')
    old = [
        ".dev/tasks/x/out.log",
        ".dev/decide/shadow/x/out.log",
        ".dev/eval/s1/runs/out.log",
        ".dev/eval/s2/runs/out.log",
        ".dev/eval/s3/frozen/out.log",
        ".dev/eval/s3/beside.log",
        f"{runs}/b/special.log",
        f"{runs}/q/frz.log",
        ".dev/run.log",
        f"{runs}/k/out.log",
        f"{runs}/m/out.log",
        f"{runs}/f/out.log",
        f"{runs}/e/end.log",
        f"{runs}/w/own.log",
        f"{runs}/g/out.log",
        f"{runs}/z/out.log",
        f"{runs}/t/tgzonly.log",
        f"{runs}/d/out.log",  # the one file that no rule keeps
    ]
    for path in old:
        repo.write(path, "line\n")
    repo.write(f"{runs}/s/out.log", f"key = {token()}\n")
    repo.commit("old files")
    share(repo)
    repo.git("rm", "-q", "docs/gone.md")
    repo.commit("the record stays on the shared ref only")
    repo.write(f"{runs}/n/out.log", "line\n")
    repo.commit("not on the shared ref")
    repo.write(f"{runs}/y/out.log", "line\n")
    repo.commit("young", when=YOUNG)
    repo.write(f"{runs}/u/out.log", "line\n")  # untracked
    repo.write(f"{runs}/i/ignored.log", "line\n")
    repo.write(f"{runs}/m/out.log", "changed\n")  # locally modified
    (repo.root / ".dev/eval/s4/freeze.json").unlink()  # deleted without a commit
    archive(repo, "zip", {"x/notes.md": f"see {runs}/z/out.log\n".encode()})
    archive(repo, "tgz", {"s/frozen/case.bin": b"\x00tgzonly.log\x00"})

    plan = clean.plan_clean(repo.root, today=TODAY)
    reasons = {c.path: c.reason for c in plan.candidates}
    assert len(reasons) == 23
    assert [p for p, why in reasons.items() if not why] == [f"{runs}/d/out.log"]
    forged = tmp_path / "forged.list"
    head = repo.git("rev-parse", "HEAD").strip()
    rows = [f"clean\t7\t{REF}\t[]\t{head}\n"]
    for item in plan.candidates:
        sha = core.sha256_file(repo.root / item.path)
        rows.append(f"{CLASS}\t{item.path}\t{item.bytes}\t{sha}\t{head}\n")
    forged.write_text("".join(rows))
    before = repo.tree()

    result = real(repo, (forged, core.sha256_file(forged)))
    assert [c.path for c in result.deleted] == [f"{runs}/d/out.log"]
    assert dict(result.left) == {p: w for p, w in reasons.items() if w}
    after = repo.tree()
    assert set(before) - set(after) == {f"{runs}/d/out.log"}
    assert set(after) - set(before) == {f"{runs}/d/CLEANUP-SUMMARY.md"}
    assert all(after[p] == before[p] for p in reasons if p != f"{runs}/d/out.log")


# ------------------------------------------------------------------ a summary that fails


def test_a_summary_that_cannot_be_written_leaves_the_file(repo: Repo, tmp_path):
    log(repo)
    share(repo)
    listing = dry(repo, tmp_path)
    folder = repo.root / ".dev/runs/r1"
    os.chmod(folder, 0o555)
    try:
        result = real(repo, listing)
    finally:
        os.chmod(folder, 0o755)
    assert result.deleted == [] and (repo.root / LOG).is_file()
    (error,) = result.errors
    assert error.startswith(f"{LOG}: not deleted: ") and "CLEANUP-SUMMARY.md" in error


def test_a_row_that_is_not_read_back_leaves_the_file(repo: Repo, tmp_path, monkeypatch):
    log(repo)
    share(repo)
    target, sha = dry(repo, tmp_path)
    monkeypatch.setattr(clean, "_row_written", lambda summary, item: False)
    monkeypatch.chdir(repo.root)
    done = CliRunner().invoke(
        main,
        [
            "dev-archive",
            "clean",
            "--write",
            "--class",
            CLASS,
            "--list",
            str(target),
            "--list-sha256",
            sha,
        ],
    )
    assert done.exit_code == 1
    assert f"error: {LOG}: not deleted: " in done.output
    assert "the row was not found when read back" in done.output
    assert "deleted: 0 files, 0 bytes" in done.output
    assert f"summary file: {SUMMARY}" in done.output  # written, so named and staged
    assert (repo.root / LOG).is_file()


def test_the_read_back_needs_the_same_sha256(repo: Repo):
    data = b"line\n"
    item = clean.Candidate(CLASS, LOG, len(data), sha256="a" * 64, commit="b" * 40)
    repo.write(LOG, data)
    summary = clean.append_summary(repo.root, item, data)
    assert clean._row_written(summary, item)
    item.sha256 = "c" * 64
    assert not clean._row_written(summary, item)
