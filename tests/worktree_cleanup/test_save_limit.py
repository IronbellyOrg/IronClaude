"""Issue 1342: the save limit (not-saved names, skips, the drop ranking) and the save path.

The helper tests use plain files in tmp_path only. The save-path tests (Task 10) run
archive_worktree on throwaway repositories with a local bare evidence repo, as
test_archive.py does.
"""

from __future__ import annotations

import dataclasses
import os
import random
from pathlib import Path

import pytest

from .conftest import git_in
from .test_archive import (
    BASE,
    Case,
    assert_value_in_no_clone_file,
    make_nested,
    make_pr,
    prep,
    token_like,
)
from .test_facts import write
from .test_pipeline import open_terminals
from .test_removal import Setup, result, saved_bytes, saved_folder, unshared_work
from .test_verbs import World


def unit(wc, path, files=1, size=10, nested=False):
    return wc.SaveUnit(path, files, size, nested)


def names(units):
    return [u.path for u in units]


# --- not_saved_name ---------------------------------------------------------------------


@pytest.mark.parametrize(
    "path", [".dev/issues/12/gate-a.log", ".dev/issues/12/gate-b.txt"]
)
def test_not_saved_name_matches_gate_logs_in_an_issue_folder(wc, path):
    assert wc.not_saved_name(path)


@pytest.mark.parametrize(
    "path",
    [
        ".dev/issues/12/sub/gate-a.log",
        ".dev/tasks/x/gate-lint-result.txt",
        "gate-x.txt",
        "docs/gate-x.txt",
        ".dev/issues/ab/gate-a.log",
        ".dev/issues/12/gate-a.md",
        ".dev/issues/12/pytest-output.txt",
        ".dev/issues//gate-a.log",
    ],
)
def test_not_saved_name_refuses_every_other_path(wc, path):
    assert not wc.not_saved_name(path)


def test_the_not_saved_glob_list_is_the_two_gate_patterns(wc):
    assert wc.NOT_SAVED_NAME_GLOBS == ("gate-*.log", "gate-*.txt")


# --- normalize_skips --------------------------------------------------------------------


def test_normalize_skips_returns_canonical_posix_paths(wc):
    got = wc.normalize_skips([".dev/troubleshoot/", "./docs/x.md", "a//b", ".dev/x"])
    assert got == [".dev/troubleshoot", "docs/x.md", "a/b", ".dev/x"]
    assert wc.normalize_skips([]) == []


@pytest.mark.parametrize(
    "bad",
    [
        "",
        ".",
        "./",
        "/",
        "/etc/x",
        "..",
        "../x",
        ".dev/../README.md",
        "a\\b",
        "a\0b",
        "a\nb",
    ],
)
def test_normalize_skips_refuses_each_bad_value_and_names_it(wc, bad):
    with pytest.raises(ValueError) as err:
        wc.normalize_skips(["fine/x", bad])
    assert repr(bad) in str(err.value)


# --- skip_matches -----------------------------------------------------------------------


def test_skip_matches_respects_component_boundaries(wc):
    skips = [".dev/troubleshoot"]
    assert wc.skip_matches(".dev/troubleshoot", skips)
    assert wc.skip_matches(".dev/troubleshoot/a/b.md", skips)
    assert not wc.skip_matches(".dev/troubleshoot-keys/x", skips)
    assert not wc.skip_matches(".dev/troubleshooting", skips)
    assert not wc.skip_matches(".dev", skips)
    assert not wc.skip_matches("x", [])
    assert wc.skip_matches("docs/x.md", ["a", "docs/x.md"])


# --- split_for_limit --------------------------------------------------------------------


def dev_files(wc, n, prefix=".dev/out"):
    return [unit(wc, f"{prefix}/f{i:04}.bin", size=5) for i in range(n)]


def test_split_keeps_everything_at_exactly_the_limit(wc):
    units = dev_files(wc, 5)
    kept, dropped, overflow = wc.split_for_limit(units, 5)
    assert (sorted(names(kept)), dropped, overflow) == (sorted(names(units)), [], 0)


def test_split_drops_the_lowest_ranked_at_limit_plus_one(wc):
    units = dev_files(wc, 5) + [unit(wc, ".dev/deep/er/er/er/notes.bin", size=1)]
    kept, dropped, _ = wc.split_for_limit(units, 5)
    assert len(kept) == 5
    assert names(dropped) == [".dev/deep/er/er/er/notes.bin"]


def test_split_ranks_small_summaries_then_depth_then_size_then_name(wc):
    units = [
        unit(wc, ".dev/a/b/c/deep.md", size=1),
        unit(wc, ".dev/z.log", size=1),
        unit(wc, ".dev/big.json", size=2 * 1024 * 1024),
        unit(wc, ".dev/small.json", size=5),
        unit(wc, ".dev/b.bin", size=5),
        unit(wc, ".dev/a.bin", size=5),
        unit(wc, ".dev/sub/c.bin", size=1),
    ]
    # rank: small.json, deep.md (summaries, shallower first), z.log (depth 2, size 1),
    # then a.bin and b.bin (size 5), sub/c.bin (depth 3), big.json (over 1 MiB: class other)
    kept, dropped, _ = wc.split_for_limit(units, 3)
    assert names(kept) == [".dev/a/b/c/deep.md", ".dev/small.json", ".dev/z.log"]
    assert names(dropped) == [
        ".dev/a.bin",
        ".dev/b.bin",
        ".dev/big.json",
        ".dev/sub/c.bin",
    ]
    kept, dropped, _ = wc.split_for_limit(units, 5)
    assert ".dev/a.bin" in names(kept) and ".dev/b.bin" in names(kept)
    assert ".dev/big.json" in names(dropped)


def test_the_drop_set_is_a_pure_function_of_candidates_their_sizes_the_limit_and_the_skip_list(
    wc,
):
    units = [
        unit(wc, f".dev/d{i % 7}/f{i}.{('md', 'bin', 'txt')[i % 3]}", size=i % 11)
        for i in range(60)
    ]
    units += [unit(wc, ".dev/repo", files=9, size=40, nested=True)]
    first = wc.split_for_limit(units, 25)
    for seed in range(5):
        shuffled = list(units)
        random.Random(seed).shuffle(shuffled)
        assert wc.split_for_limit(shuffled, 25) == first
    assert wc.split_for_limit(units, 25) == first


def test_split_keeps_a_nested_unit_whole_and_weighs_it_by_its_files(wc):
    # a nested git folder of 4 files (its .git files included) beside 3 plain files
    nest = unit(wc, ".dev/out/x/repo", files=4, size=40, nested=True)
    plain = dev_files(wc, 3)
    kept, dropped, _ = wc.split_for_limit([nest, *plain], 7)
    assert names(kept) == sorted([nest.path, *names(plain)]) and dropped == []
    kept, dropped, _ = wc.split_for_limit([nest, *plain], 6)
    assert nest in dropped and nest not in kept and len(kept) == 3
    assert wc.split_for_limit([nest, *plain], 6).dropped == [nest]


def test_one_nested_unit_over_the_limit_is_dropped_whole(wc):
    # R2:F6: a small nested repo whose files plus its .git files exceed the limit
    nest = unit(wc, ".dev/repo", files=30, size=300, nested=True)
    kept, dropped, overflow = wc.split_for_limit([nest], 10)
    assert (kept, dropped, overflow) == ([], [nest], 0)


def test_a_nested_unit_ranks_as_other_whatever_its_name_ends_with(wc):
    nest = unit(wc, ".dev/notes.md", files=1, size=1, nested=True)
    summary = unit(wc, ".dev/deep/er/x.md", size=1)
    # as a summary the shallower nest would win; as class other it ranks after the deeper one
    assert wc.split_for_limit([nest, summary], 1) == ([summary], [nest], 0)


def test_a_unit_that_does_not_fit_is_dropped_and_a_smaller_later_one_still_fits(wc):
    big = unit(wc, ".dev/a/big", files=5, nested=True)
    small = unit(wc, ".dev/zz.bin")
    kept, dropped, _ = wc.split_for_limit([big, small], 3)
    assert (kept, dropped) == ([small], [big])


def test_units_outside_dev_are_always_kept_and_use_the_limit_first(wc):
    outside = [unit(wc, f"docs/x{i}.md") for i in range(3)]
    dev = dev_files(wc, 4)
    kept, dropped, overflow = wc.split_for_limit([*outside, *dev], 5)
    assert overflow == 0
    assert set(names(outside)) <= set(names(kept))
    assert len(kept) == 5 and len(dropped) == 2
    # .superclaude is droppable like .dev
    kept, dropped, _ = wc.split_for_limit(
        [unit(wc, "src/a.py"), unit(wc, ".superclaude/a.bin")], 1
    )
    assert names(kept) == ["src/a.py"] and names(dropped) == [".superclaude/a.bin"]


def test_outside_dev_units_alone_over_the_limit_report_overflow_and_drop_nothing(wc):
    outside = [unit(wc, f"docs/x{i}.md") for i in range(6)]
    dev = dev_files(wc, 2)
    kept, dropped, overflow = wc.split_for_limit([*outside, *dev], 5)
    assert dropped == [] and overflow == 6
    assert len(kept) == 8


# --- dropped_path_ok --------------------------------------------------------------------


def test_dropped_path_ok_accepts_a_regular_file_and_a_symlink_inside(wc, tmp_path):
    wt = tmp_path / "wt"
    (wt / ".dev").mkdir(parents=True)
    (wt / ".dev" / "a.txt").write_text("x")
    os.symlink("a.txt", wt / ".dev" / "link")
    os.symlink("missing", wt / ".dev" / "dangling")
    assert wc.dropped_path_ok(str(wt), ".dev/a.txt")
    assert wc.dropped_path_ok(str(wt), ".dev/link")
    assert wc.dropped_path_ok(str(wt), ".dev/dangling")


def test_dropped_path_ok_refuses_unusable_names(wc, tmp_path):
    wt = tmp_path / "wt"
    wt.mkdir()
    (wt / "a\nb").write_text("x")
    (tmp_path / "outside.txt").write_text("x")
    for rel in [
        "",
        "a\nb",
        "a\0b",
        str(tmp_path / "outside.txt"),
        "../outside.txt",
        ".dev/../x",
    ]:
        assert not wc.dropped_path_ok(str(wt), rel), repr(rel)


def test_dropped_path_ok_refuses_a_symlink_that_leaves_the_worktree(wc, tmp_path):
    wt = tmp_path / "wt"
    (wt / ".dev").mkdir(parents=True)
    out = tmp_path / "out"
    out.mkdir()
    (out / "f.txt").write_text("x")
    os.symlink(out / "f.txt", wt / ".dev" / "to-file")
    os.symlink(out, wt / ".dev" / "to-dir")
    os.symlink(out, wt / "dirlink")
    (out / "g.txt").write_text("x")
    assert not wc.dropped_path_ok(str(wt), ".dev/to-file")
    assert not wc.dropped_path_ok(str(wt), ".dev/to-dir")
    # a regular file seen through a folder link that points outside
    assert not wc.dropped_path_ok(str(wt), "dirlink/g.txt")


def test_dropped_path_ok_refuses_a_fifo_a_plain_folder_and_a_vanished_path(
    wc, tmp_path
):
    wt = tmp_path / "wt"
    (wt / ".dev" / "folder").mkdir(parents=True)
    os.mkfifo(wt / ".dev" / "pipe")
    assert not wc.dropped_path_ok(str(wt), ".dev/pipe")
    assert not wc.dropped_path_ok(str(wt), ".dev/folder")
    assert not wc.dropped_path_ok(str(wt), ".dev/gone")


def test_the_default_limit_is_an_int_between_100_and_300(wc):
    assert isinstance(wc.SAVE_MAX_FILES, int) and 100 <= wc.SAVE_MAX_FILES <= 300


# --- the save path (Task 10): drop first, then every check on the kept files only --------
#
# The Case worktree starts with ".dev/tasks/a b.md" (untracked, a small summary) and
# ".dev/local/run.log" (ignored, 9 bytes, class other); its pycache file is never a candidate.


@pytest.fixture
def save_case(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path):
    return Case(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)


def archive(case, skip=(), reason=None, number=700):
    pr = None if reason is not None else make_pr(case.wc, number=number)
    return case.wc.archive_worktree(
        case.runner, case.facts(), pr, case.clone, str(case.bare),
        log=case.notes.append, reason=reason, skip=skip,
    )  # fmt: skip


def nested_files(wc, case, rel=".dev/nested/"):
    return set(wc.expand_nested(str(case.path), [rel])[0])


def refused_before_any_write(case, result, reason):
    assert not result.ok and result.reason == f"saved copy failed: {reason}"
    assert not Path(case.clone).exists()


def test_the_save_keeps_exactly_the_limit_and_drops_the_rest(
    wc, save_case, monkeypatch
):
    c = save_case
    for i in range(3):
        write(c.path / ".dev" / "out" / f"f{i}.bin", "x" * 19 + "\n")
    # L: all five candidates fit, nothing is dropped
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 5)
    res = archive(c)
    assert res.ok, res.reason
    assert len(res.saved_paths) == 5 and res.dropped == frozenset()
    # L plus 1 candidates: the lowest ranked one is dropped; no MANIFEST names it yet, so
    # this late drop gets a folder of its own (Task 12)
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 4)
    res = archive(c)
    assert res.ok and res.folder == f"{BASE}-r2", res.reason
    assert res.dropped == {".dev/out/f2.bin"}
    assert ".dev/out/f2.bin" not in res.saved_paths and len(res.saved_paths) == 4
    # a 150-file summary folder is kept and a 5000-file output folder is dropped
    sums = {f".dev/sum/s{i:03}.md" for i in range(150)}
    outs = {f".dev/build/o{i:04}.bin" for i in range(5000)}
    for rel in sums:
        write(c.path / rel, "summary\n")
    for rel in outs:
        write(c.path / rel, "o" * 29 + "\n")
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 155)
    res = archive(c, number=701)
    assert res.ok, res.reason
    assert sums <= res.saved_paths and len(res.saved_paths) == 155
    assert res.dropped == outs
    saved = (Path(c.clone) / res.folder / "saved-paths.txt").read_text().splitlines()
    assert set(saved) == res.saved_paths
    # a nested git folder (depth 2, so it ranks before every other non-summary) is kept
    # whole when it fits and dropped whole when one file short
    make_nested(c)
    nest = nested_files(wc, c)
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 151 + len(nest))
    res = archive(c, number=702)
    assert res.ok, res.reason
    assert nest <= res.saved_paths and not nest & res.dropped
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 151 + len(nest) - 1)
    res = archive(c, number=703)
    assert res.ok, res.reason
    assert nest <= res.dropped and not nest & res.saved_paths
    assert len(res.saved_paths) == 151 + len(nest) - 1


def test_a_small_nested_repo_whose_git_files_exceed_the_limit_is_dropped_whole(
    wc, save_case, monkeypatch
):
    c = save_case
    make_nested(c)  # one working file; its .git files carry the weight
    nest = nested_files(wc, c)
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 5)
    assert ".dev/nested/.git/HEAD" in nest and len(nest) > 5
    res = archive(c)
    assert res.ok, res.reason
    assert res.saved_paths == {".dev/local/run.log", ".dev/tasks/a b.md"}
    assert res.dropped == nest
    # a dropped nested folder is never scanned
    assert not [r for r in c.runner.commands if "cat-file" in r.argv]


def test_a_refused_file_among_dropped_or_skipped_files_does_not_block_the_save(
    wc, save_case, monkeypatch
):
    c = save_case
    odd = ".dev/out/bad\nname.bin"
    write(c.path / odd, "x" * 99 + "\n")  # larger than run.log, so it ranks after it
    # among the kept files it still refuses
    refused_before_any_write(c, archive(c), f"unusable file name {odd!r}")
    # dropped by the limit: the save goes on and the odd file is left out of the dropped set
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
    res = archive(c)
    assert res.ok, res.reason
    assert odd not in res.saved_paths and odd not in res.dropped
    # skipped: the same
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 200)
    res = archive(c, skip=[".dev/out"])
    assert res.ok, res.reason
    assert odd not in res.saved_paths and odd not in res.dropped


def test_a_secret_in_a_dropped_file_does_not_block_and_in_a_kept_file_blocks(
    wc, save_case, monkeypatch
):
    c = save_case
    secret = token_like()
    leak = ".dev/out/deep/x/leak.bin"
    write(c.path / leak, f"key = {secret}\n")
    refused_before_any_write(c, archive(c), f"possible secret in {leak}")
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
    res = archive(c)
    assert res.ok, res.reason
    assert res.dropped == {leak} and leak not in res.saved_paths
    assert_value_in_no_clone_file(secret, c.clone)


def test_untracked_source_outside_dev_is_kept_when_dev_output_is_dropped(
    wc, save_case, monkeypatch
):
    c = prep(save_case)
    write(c.path / "docs" / "src.md", "notes\n")
    for i in range(3):
        write(c.path / ".dev" / "out" / f"f{i}.bin", "x\n")
    assert "docs/src.md" in c.facts().state.untracked_outside_dev
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
    res = archive(c, reason="abandoned")
    assert res.ok, res.reason
    assert res.saved_paths == {"docs/src.md", ".dev/tasks/a b.md"}
    assert res.dropped == {
        ".dev/local/run.log",
        ".dev/out/f0.bin",
        ".dev/out/f1.bin",
        ".dev/out/f2.bin",
    }


def test_outside_dev_files_over_the_limit_refuse(wc, save_case, monkeypatch):
    c = prep(save_case)
    for i in range(3):
        write(c.path / "docs" / f"x{i}.md", "notes\n")
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
    refused_before_any_write(
        c,
        archive(c, reason="abandoned"),
        "3 files that are always saved exceed the limit of 2: files outside .dev, and "
        "the spool under .dev/evidence/, which is counted by owner folder and travels "
        "inside the archive; a person passes --skip for the files outside .dev to leave out",
    )
    # a person's --skip is the way out
    res = archive(c, reason="abandoned", skip=["docs/x2.md"])
    assert res.ok, res.reason
    assert res.saved_paths == {"docs/x0.md", "docs/x1.md"}
    assert "docs/x2.md" in res.dropped


def test_gate_logs_in_issue_folders_are_not_saved_and_other_gate_files_are(save_case):
    c = save_case
    gone = {".dev/issues/12/gate-a.log", ".dev/issues/12/gate-b.txt"}
    kept = {
        ".dev/issues/12/pytest-output.txt",
        ".dev/issues/12/sub/gate-a.log",
        ".dev/tasks/x/gate-lint-result.txt",
    }
    for rel in gone | kept:
        write(c.path / rel, "gate output\n")
    res = archive(c)
    assert res.ok, res.reason
    assert res.dropped == gone and not gone & res.saved_paths
    assert kept <= res.saved_paths


def test_only_kept_files_are_hashed_or_scanned(wc, save_case, monkeypatch):
    c = save_case
    make_nested(c)
    write(c.path / ".dev" / "issues" / "7" / "gate-x.log", "gate\n")
    write(c.path / ".dev" / "skipme" / "a.txt", "skipped\n")
    for i in range(3):
        write(c.path / ".dev" / "out" / "deep" / f"f{i}.bin", "x\n")
    seen: dict[str, list] = {"digest": [], "secret": [], "nested": []}
    digest_of, first_secret, scan = wc.digest_of, wc.first_secret, wc.scan_nested_repos

    def spy_digest(path):
        seen["digest"].append(os.path.relpath(path, c.path))
        return digest_of(path)

    def spy_secret(worktree, rels, **kw):
        seen["secret"].extend(rels)
        return first_secret(worktree, rels, **kw)

    def spy_scan(runner, nested, worktree):
        seen["nested"].extend(nested)
        return scan(runner, nested, worktree)

    monkeypatch.setattr(wc, "digest_of", spy_digest)
    monkeypatch.setattr(wc, "first_secret", spy_secret)
    monkeypatch.setattr(wc, "scan_nested_repos", spy_scan)
    nest = nested_files(wc, c)
    # the limit keeps the two Case files and nothing else
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
    res = archive(c, skip=[".dev/skipme"])
    assert res.ok, res.reason
    assert res.saved_paths == {".dev/local/run.log", ".dev/tasks/a b.md"}
    assert res.dropped == nest | {
        ".dev/issues/7/gate-x.log",
        ".dev/skipme/a.txt",
        *(f".dev/out/deep/f{i}.bin" for i in range(3)),
    }
    read = {p for p in seen["digest"] if not p.startswith("..")} | set(seen["secret"])
    assert read == set(res.saved_paths)
    assert seen["nested"] == []


def test_a_clean_nested_folder_that_is_skipped_is_archived_without_a_scan(
    wc, save_case
):
    c = save_case
    make_nested(c)
    nest = nested_files(wc, c)
    res = archive(c, skip=[".dev/nested"])
    assert res.ok, res.reason
    assert res.dropped == nest and not nest & res.saved_paths
    assert not [r for r in c.runner.commands if "cat-file" in r.argv]


@pytest.mark.parametrize(
    "skips, why",
    [
        ([".dev/taskz"], "--skip .dev/taskz matches no file to save"),
        ([".dev/tas"], "--skip .dev/tas matches no file to save"),
        ([".dev/tasks", ".dev/nope"], "--skip .dev/nope matches no file to save"),
        (["README.md"], "--skip README.md matches no file to save"),
        (
            [".dev/nested/a.txt"],
            "--skip .dev/nested/a.txt lies inside .dev/nested, which is saved or left "
            "out whole; skip .dev/nested instead",
        ),
        (["../x"], "unusable --skip value '../x'"),
    ],
)
def test_a_bad_skip_refuses_before_any_write(save_case, skips, why):
    c = save_case
    make_nested(c)
    before = c.snapshot()
    refused_before_any_write(c, archive(c, skip=skips), why)
    assert c.snapshot() == before


def test_a_skip_does_not_hide_a_token_in_a_kept_file(save_case):
    c = save_case
    write(c.path / ".dev" / "local" / "notes.log", f"key = {token_like()}\n")
    refused_before_any_write(
        c, archive(c, skip=[".dev/tasks"]), "possible secret in .dev/local/notes.log"
    )


@pytest.mark.skipif(os.geteuid() == 0, reason="root can read any file")
def test_a_nested_folder_that_cannot_be_listed_ranks_last_and_is_never_cleared(
    wc, save_case, monkeypatch
):
    c = save_case
    closed = make_nested(c) / "closed"
    write(closed / "note", "plain\n")
    closed.chmod(0)
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
    try:
        res = archive(c)
    finally:
        closed.chmod(0o700)
    assert res.ok, res.reason
    assert res.saved_paths == {".dev/local/run.log", ".dev/tasks/a b.md"}
    assert not any(p.startswith(".dev/nested") for p in res.dropped)


# --- the evidence spool: one unit per owner folder, never dropped, never skipped ---------


def fill_spool(worktree, owner="t7", count=3, marker=True):
    """Spool files as ``superclaude evidence capture`` leaves them, ignored by their marker."""
    if marker:
        write(worktree / ".dev" / "evidence" / ".gitignore", "*\n")
    rels = [f".dev/evidence/{owner}/s{i:03}.log" for i in range(count)]
    for rel in rels:
        write(worktree / rel, f"captured {rel}\n")
    return set(rels)


def test_split_never_drops_a_spool_unit(wc):
    spool = [unit(wc, ".dev/evidence/.gitignore"), unit(wc, ".dev/evidence/t7")]
    other = unit(wc, ".dev/evidence-notes.md")  # the prefix ends at a path component
    kept, dropped, overflow = wc.split_for_limit([other, *spool], 2)
    assert (names(kept), dropped, overflow) == (names(spool), [other], 0)
    assert wc.split_for_limit(spool, 1).overflow == 2


def test_250_spool_files_are_one_unit_saved_in_the_archive_and_listed(
    wc, save_case, monkeypatch
):
    c = save_case
    spool = fill_spool(c.path, count=250)
    second = fill_spool(c.path, owner="t8", count=1)
    marker = ".dev/evidence/.gitignore"
    seen, split = [], wc.split_for_limit

    def spy(units, limit):
        seen.extend((u.path, u.files) for u in units)
        return split(units, limit)

    monkeypatch.setattr(wc, "split_for_limit", spy)
    # the marker and the two owner folders use the whole limit; everything else is dropped
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 3)
    res = archive(c)
    assert res.ok, res.reason
    assert sorted(u for u in seen if u[0].startswith(".dev/evidence/")) == [
        (marker, 1),
        (".dev/evidence/t7", 1),
        (".dev/evidence/t8", 1),
    ]
    every = spool | second | {marker}
    assert res.saved_paths == every
    assert res.dropped == {".dev/local/run.log", ".dev/tasks/a b.md"}
    folder = Path(c.clone) / res.folder
    saved = (folder / "saved-paths.txt").read_text().splitlines()
    assert set(saved) == every and len(saved) == len(every)
    parts = wc.archive_parts(str(folder), wc.ARCHIVE_NAME)
    assert {name for name, _digest in wc.archive_members(parts)} == every
    size = sum((c.path / rel).stat().st_size for rel in spool)
    assert f"spool .dev/evidence/t7/: 250 files, {size} bytes" in c.notes
    size = sum((c.path / rel).stat().st_size for rel in second)
    assert f"spool .dev/evidence/t8/: 1 file, {size} bytes" in c.notes
    assert (
        "spool backup: pending until this save is verified; a pending or failed backup "
        "blocks retire, and never blocks the commit of a valid summary"
    ) in c.notes


def test_a_spool_folder_with_ignored_and_untracked_files_saves_both(save_case):
    c = save_case
    untracked = fill_spool(c.path, count=1, marker=False)
    write(c.path / ".dev" / "evidence" / "t7" / "dist" / "a.log", "ignored\n")
    res = archive(c)
    assert res.ok, res.reason
    assert untracked | {".dev/evidence/t7/dist/a.log"} <= res.saved_paths


@pytest.mark.parametrize(
    "skip",
    [".dev", ".dev/evidence", ".dev/evidence/t7", ".dev/evidence/t7/s000.log"],
)
def test_a_skip_that_matches_a_spool_file_fails_the_save(save_case, skip):
    c = save_case
    fill_spool(c.path)
    refused_before_any_write(
        c,
        archive(c, skip=[skip]),
        f"--skip {skip} would leave out files under .dev/evidence/, which are always saved",
    )


def test_spool_folders_count_toward_the_overflow(wc, save_case, monkeypatch):
    c = prep(save_case)
    fill_spool(c.path)
    write(c.path / "docs" / "x.md", "notes\n")
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
    res = archive(c, reason="abandoned")  # the marker, one owner folder and docs/x.md
    assert not res.ok and res.reason.startswith(
        "saved copy failed: 3 files that are always saved exceed the limit of 2"
    ), res.reason
    assert not Path(c.clone).exists()


def test_retire_clears_the_spool_only_after_it_was_saved(wc, removal, monkeypatch):
    path = removal.case.path
    spool = fill_spool(path)
    # a capture that died leaves unredacted bytes in staging: the save refuses, nothing goes
    leak = ".dev/evidence/t7/.staging/a.raw"
    write(path / leak, f"key = {token_like()}\n")
    done = removal.remove()
    assert (done.status, done.reason) == (
        "failed",
        f"saved copy failed: possible secret in {leak}",
    )
    assert all((path / rel).exists() for rel in spool) and not clears(removal.runner)
    (path / leak).unlink()
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)  # the spool is kept, the rest dropped
    done = removal.remove()
    assert done.status == "removed", done.reason
    assert not path.exists()
    folder = saved_folder(done)
    listed = saved_bytes(removal, folder, "saved-paths.txt").decode().splitlines()
    assert spool <= set(listed)


# --- the clear at retire (Task 11): dropped paths are registered apart and cleared --------

CLEAN = ["xargs", "-0", "git", "clean", "-f", "-x", "--"]


@pytest.fixture
def removal(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path):
    return Setup(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)


def clears(runner):
    return [c for c in runner.commands if c.argv[:2] == ["xargs", "-0"]]


def test_register_dropped_refuses_a_saved_a_tracked_or_a_foreign_path(
    wc, save_case, monkeypatch
):
    c = save_case
    wt, runner = str(c.path), c.runner
    runner.register_saved(wt, [".dev/tasks/a b.md"])
    with pytest.raises(wc.RefusedCommand, match="also in the saved list"):
        runner.register_dropped(wt, [".dev/local/run.log", ".dev/tasks/a b.md"])
    assert runner.dropped_paths == {}  # nothing of a refused call is registered
    runner.register_dropped(wt, [".dev/local/run.log"])
    runner.check_allowed(
        CLEAN, cwd=wt, stdin=b".dev/local/run.log\0.dev/tasks/a b.md\0"
    )
    # a tracked path is never a candidate: the save never drops it, and the clean refuses it
    (c.path / "README.md").write_text("edited\n", encoding="utf-8")
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 0)
    res = archive(c)
    assert res.ok and res.dropped == {".dev/local/run.log", ".dev/tasks/a b.md"}
    with pytest.raises(wc.RefusedCommand, match="saved or dropped list: README.md"):
        runner.check_allowed(CLEAN, cwd=wt, stdin=b"README.md\0")
    # a foreign path: dropped in another worktree, refused in this one
    other = c.repo.add_worktree("other")
    write(other / ".dev" / "x.bin")
    runner.register_dropped(str(other), [".dev/x.bin"])
    runner.check_allowed(CLEAN, cwd=str(other), stdin=b".dev/x.bin\0")
    with pytest.raises(wc.RefusedCommand, match="saved or dropped list: .dev/x.bin"):
        runner.check_allowed(CLEAN, cwd=wt, stdin=b".dev/x.bin\0")


def test_dropped_paths_never_reach_git_restore(wc, removal, monkeypatch):
    wt, runner = str(removal.case.path), removal.runner
    runner.register_worktree(wt)
    runner.register_dropped(wt, [".dev/local/run.log"])
    restore = ["git", "restore", "--staged", "--worktree", "--", ".dev/local/run.log"]
    with pytest.raises(wc.RefusedCommand, match="not in the saved list"):
        runner.check_allowed(restore, cwd=wt)
    runner.check_allowed(CLEAN, cwd=wt, stdin=b".dev/local/run.log\0")
    # a removal under --as with dropped files: the restore names tracked paths only
    unshared_work(removal)
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 1)
    done = removal.remove_as()
    assert done.status == "removed", done.reason
    dropped = runner.dropped_paths[os.path.realpath(wt)]
    assert {".dev/local/run.log", ".superclaude/memory/note.md"} <= dropped
    restores = [c.argv for c in runner.commands if c.argv[:2] == ["git", "restore"]]
    assert restores and not {p for argv in restores for p in argv} & dropped


def test_all_dropped_worktree_is_cleared_and_removed(wc, removal, monkeypatch):
    path = removal.case.path
    write(path / ".dev" / "issues" / "12" / "gate-a.log", "gate\n")
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 0)  # nothing is kept
    done = removal.remove()
    assert done.status == "removed", done.reason
    assert not path.exists()
    [clear] = clears(removal.runner)
    assert clear.stdin_paths == 3
    assert "cleared 0 saved files and 3 files left out of the save" in done.steps


def test_retire_clears_saved_and_dropped_files_and_only_a_saved_edit_keeps_it(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path, capsys, monkeypatch
):
    world = World(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)
    seen, execute = [], world.runner._execute

    def spy(argv, cwd, stdin):
        if argv[:2] == ["xargs", "-0"]:
            seen.append([p for p in stdin.decode().split("\0") if p])
        return execute(argv, cwd, stdin)

    world.runner._execute = spy

    def fill(path):
        for i in range(3):
            write(path / ".dev" / "out" / f"f{i}.bin", "x\n")
        write(path / ".dev" / "issues" / "12" / "gate-a.log", "gate\n")

    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
    done = world.add("done")
    fill(done)
    # an edit to a dropped file while the terminals close is not a change
    open_terminals(
        wc, world, "done", count=1,
        on_close=lambda: (done / ".dev" / "out" / "f2.bin").write_text("edited\n"),
    )  # fmt: skip
    assert world.run("retire", "done", "--apply") == 0, capsys.readouterr().out
    assert not done.exists()
    names = git_in(evidence_bare, "ls-tree", "-r", "--name-only", "main").splitlines()
    [listed] = [n for n in names if n.endswith("/saved-paths.txt")]
    saved = git_in(evidence_bare, "show", f"main:{listed}").splitlines()
    assert sorted(saved) == [".dev/out/f0.bin", ".dev/tasks/note.md"]
    dropped = [".dev/issues/12/gate-a.log", ".dev/out/f1.bin", ".dev/out/f2.bin"]
    # the saved files, then the dropped ones; the not-saved gate log is among them
    assert seen == [sorted(saved) + dropped]
    # an edit to a saved file while the terminals close keeps the worktree
    kept = world.add("kept")
    fill(kept)
    open_terminals(
        wc, world, "kept", count=1,
        on_close=lambda: (kept / ".dev" / "tasks" / "note.md").write_text("edited\n"),
    )  # fmt: skip
    capsys.readouterr()
    world.run("retire", "kept", "--apply")
    assert "changed since the terminals were closed" in capsys.readouterr().out
    assert kept.exists() and (kept / ".dev" / "out" / "f2.bin").exists()
    assert len(seen) == 1 and not clears(world.runner)


def test_unsafe_dropped_paths_are_left_in_place_and_keep_the_worktree(
    wc, removal, monkeypatch
):
    path = removal.case.path
    odd = ".dev/out/deep/x/bad\nname.bin"
    fifo, link = ".dev/out/deep/x/fifo", ".dev/out/deep/x/link"
    write(path / odd, "x" * 99 + "\n")
    for i in range(301):
        write(path / ".dev" / "out" / f"f{i:03}.bin", "x\n")
    os.mkfifo(path / fifo)
    outside = removal.tmp / "outside.txt"
    write(outside)
    os.symlink(outside, path / link)
    gather = wc.gather_facts

    # git status never lists a fifo, so the facts that name it are built here
    def with_special_files(*args, **kwargs):
        facts = gather(*args, **kwargs)
        if facts.state is None:
            return facts
        extra = sorted({*facts.state.untracked_dev, fifo, link})
        state = dataclasses.replace(facts.state, untracked_dev=extra)
        return dataclasses.replace(facts, state=state)

    monkeypatch.setattr(wc, "gather_facts", with_special_files)
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
    done = removal.remove()
    assert done.status == "failed"
    assert done.reason == f"3 files could not be cleared: {odd!r}, {fifo}, {link}"
    assert done.verified.startswith("VERIFIED ")  # the save itself succeeded
    assert path.exists() and (path / odd).exists() and (path / fifo).exists()
    assert (path / ".dev" / "out" / "f300.bin").exists()
    assert not clears(removal.runner)
    assert not any(
        "worktree" in c.argv and "remove" in c.argv for c in removal.runner.commands
    )


# --- the record of what was left out (Task 12): MANIFEST, VERIFIED line, late drops ------


def commits(case):
    return git_in(case.bare, "rev-list", "--count", "main").strip()


def manifest_lines(case, folder):
    return (Path(case.clone) / folder / "MANIFEST.md").read_text().splitlines()


def groups_in(lines):
    head = "- dropped group: "
    return {ln[len(head) :] for ln in lines if ln.startswith(head)}


def test_the_manifest_lists_dropped_groups_skipped_paths_and_counts(
    wc, save_case, monkeypatch
):
    c = save_case
    facts = c.facts()
    # a name with a line break and a pipe stays on one line, in every list
    odd = ".dev/out/a\nb|c.bin"
    text = wc._manifest(
        facts, None, "o/r", "2026-12-21T00:00:00Z", 0, {}, "abandoned", None,
        [odd, ".dev/issues/12/gate-a.log"], [odd, ".dev/issues/12"], [".dev/skip\rme"], 1,
    )  # fmt: skip
    assert text.split("## Not saved\n", 1)[1].splitlines() == [
        "",
        "- files not saved: 2",
        "- not-saved gate logs: 1",
        "- skipped: .dev/skip me",
        "- dropped group: .dev/issues/12",
        "- dropped group: .dev/out/a b/c.bin",
        "- dropped: .dev/issues/12/gate-a.log",
        "- dropped: .dev/out/a b/c.bin",
    ]
    # nothing dropped: no section at all
    plain = wc._manifest(facts, None, "o/r", "t", 0, {}, "abandoned", None)
    assert "Not saved" not in plain and "dropped" not in plain
    # up to 200 dropped paths are named; beyond that only the count
    many = [f".dev/out/f{i:03}.bin" for i in range(201)]
    text = wc._manifest(facts, None, "o/r", "t", 0, {}, None, None, many, [".dev/out"])
    assert "- files not saved: 201" in text and "\n- dropped: " not in text
    text = wc._manifest(
        facts, None, "o/r", "t", 0, {}, None, None, many[:200], [".dev/out"]
    )
    assert text.count("\n- dropped: ") == 200
    # through a real save: a group is a nested unit's root, else the first three parts
    make_nested(c)
    write(c.path / ".dev" / "out" / "deep" / "x" / "f.bin", "x\n")
    write(c.path / ".dev" / "skipme" / "a.txt", "skipped\n")
    write(c.path / ".dev" / "issues" / "12" / "gate-a.log", "gate\n")
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
    res = archive(c, skip=[".dev/skipme"])
    assert res.ok, res.reason
    lines = manifest_lines(c, res.folder)
    assert groups_in(lines) == {
        ".dev/issues/12",
        ".dev/nested",
        ".dev/out/deep",
        ".dev/skipme/a.txt",
    }
    assert f"- files not saved: {len(res.dropped)}" in lines
    assert "- not-saved gate logs: 1" in lines and "- skipped: .dev/skipme" in lines
    assert {f"- dropped: {p}" for p in res.dropped} <= set(lines)


def test_the_manifest_records_a_skip_even_when_no_file_is_dropped(wc, save_case):
    facts = save_case.facts()
    # a skip whose files all stayed in place leaves the dropped set empty
    text = wc._manifest(
        facts, None, "o/r", "t", 0, {}, "abandoned", None, [], [], [".dev/skipme"]
    )
    assert "## Not saved\n" in text and "- skipped: .dev/skipme" in text
    assert "- files not saved" not in text and "- dropped" not in text
    # nothing at all to record: the old layout, no heading
    plain = wc._manifest(facts, None, "o/r", "t", 0, {}, "abandoned", None)
    assert "Not saved" not in plain and "skipped" not in plain


def test_the_folder_identity_ignores_the_not_saved_lines(wc, save_case, tmp_path):
    facts = save_case.facts()
    sums = {wc.TRACKED_PATCH_NAME: "a" * 64}
    saved = wc.UnsharedSaved(
        sums, (), "c" * 40, "d" * 64, (), wc.TRACKED_PATCH_NAME, "none", "none"
    )
    forged = [f"- tip: {'f' * 40}", f"| local-commits.bundle | {'0' * 64} |"]
    identities = []
    for name, extra in (("plain", ()), ("dropped", (forged, ["tip: x"], forged, 1))):
        (tmp_path / name).mkdir()
        (tmp_path / name / "MANIFEST.md").write_text(
            wc._manifest(facts, None, "o/r", "t", 0, sums, "abandoned", saved, *extra)
        )
        identities.append(wc._folder_identity(str(tmp_path), name))
    assert identities[0] == identities[1] and identities[0]["tip"] == "c" * 40
    assert "bundle" not in identities[1]
    assert wc._manifest_groups(str(tmp_path), "dropped") == {"tip: x"}
    assert wc._manifest_groups(str(tmp_path), "plain") == set()


@pytest.mark.parametrize("how", ["limit", "skip"])
def test_all_dropped_worktree_writes_a_manifest_only_folder(
    wc, save_case, monkeypatch, how
):
    c = save_case
    if how == "limit":
        monkeypatch.setattr(wc, "SAVE_MAX_FILES", 0)
        res = archive(c)
    else:
        res = archive(c, skip=[".dev"])
    assert res.ok and res.folder == BASE, res.reason
    assert res.saved_paths == frozenset()
    assert res.dropped == {".dev/local/run.log", ".dev/tasks/a b.md"}
    folder = Path(c.clone) / BASE
    assert {p.name for p in folder.iterdir()} == {"MANIFEST.md", "saved-paths.txt"}
    assert (folder / "saved-paths.txt").read_text() == ""
    assert len(c.remote_files(BASE)) == 2
    tail = f"dropped=2 limit={wc.SAVE_MAX_FILES}"
    assert res.verified == f"VERIFIED {BASE} files=2 {tail}"
    lines = manifest_lines(c, BASE)
    assert "- files saved: 0" in lines and "- files not saved: 2" in lines
    assert groups_in(lines) == {".dev/local/run.log", ".dev/tasks/a b.md"}
    assert ("- skipped: .dev" in lines) == (how == "skip")


def test_a_late_drop_forces_a_new_folder_with_its_own_manifest(wc, save_case):
    c = save_case
    first = archive(c)
    assert first.ok and first.folder == BASE and first.dropped == frozenset()
    assert first.verified == f"VERIFIED {BASE} files={first.files}"  # nothing dropped
    gate = ".dev/issues/12/gate-a.log"
    write(c.path / gate, "gate output\n")  # made after the save
    res = archive(c)
    assert res.ok and res.folder == f"{BASE}-r2", res.reason
    folder = Path(c.clone) / res.folder
    assert {p.name for p in folder.iterdir()} == {"MANIFEST.md", "saved-paths.txt"}
    assert (folder / "saved-paths.txt").read_text() == ""
    tail = f"dropped=1 limit={wc.SAVE_MAX_FILES}"
    assert res.verified == f"VERIFIED {BASE}-r2 files=2 {tail}"
    assert f"left out of the save: {tail}" in c.notes
    lines = manifest_lines(c, res.folder)
    for line in (
        "- files not saved: 1",
        "- not-saved gate logs: 1",
        "- dropped group: .dev/issues/12",
        f"- dropped: {gate}",
    ):
        assert line in lines, line
    # the earlier files stay covered by the first folder
    assert res.saved_paths == first.saved_paths


def test_a_late_drop_at_the_three_folder_cap_reuses_and_logs(wc, save_case):
    c = save_case
    assert archive(c).ok
    for name in ("two", "three"):
        write(c.path / ".dev" / "tasks" / f"{name}.md", name)
        assert archive(c).ok
    last = f"{BASE}-r3"
    assert (Path(c.clone) / last).is_dir()
    write(c.path / ".dev" / "issues" / "12" / "gate-a.log", "gate\n")
    before = commits(c)
    res = archive(c)
    assert res.ok and res.folder == last, res.reason
    n = len(c.remote_files(last))
    assert (
        res.verified
        == f"VERIFIED {last} files={n} dropped=1 limit={wc.SAVE_MAX_FILES} late=1"
    )
    assert res.dropped == {".dev/issues/12/gate-a.log"}
    assert any(
        note.startswith("late drop: 1 file left out after the last save")
        and last in note
        for note in c.notes
    )
    assert commits(c) == before  # no fourth folder, no commit
    assert not groups_in(manifest_lines(c, last))
    # a new file to save at the cap still fails as before
    write(c.path / ".dev" / "tasks" / "four.md", "four")
    assert archive(c).reason == (
        "saved copy failed: this pull request already has three saved folders"
    )


def test_a_second_archive_run_with_identical_inputs_reuses_the_folder_and_writes_no_commit(
    wc, save_case, monkeypatch
):
    c = save_case
    make_nested(c)
    write(c.path / ".dev" / "issues" / "12" / "gate-a.log", "gate\n")
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
    first = archive(c)
    assert first.ok and first.folder == BASE, first.reason
    assert first.verified.endswith(f" dropped={len(first.dropped)} limit=2")
    before = commits(c)
    again = archive(c)
    assert again.ok and again.folder == BASE, again.reason
    assert again.verified == first.verified and again.dropped == first.dropped
    assert commits(c) == before


# --- untracked files outside .dev under --as (Task 14) ----------------------------------


@pytest.fixture
def removal_orca(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path):
    return Setup(
        wc, runner_cls, throwaway_repo, evidence_bare, tmp_path, with_orca=True
    )


def retire_as(setup, skip=()):
    """A removal under ``--as abandoned`` with a person's --skip list, as ``retire`` runs it."""
    inp = setup.reason_inputs("abandoned")
    setup.runner.commands.clear()
    return setup.wc.remove_worktree(
        setup.runner, inp, None, setup.case.clone, str(setup.case.bare),
        proc_root=setup.proc_root, log=setup.case.notes.append,
        reason="abandoned", skip=skip,
    )  # fmt: skip


def url_password():
    """A URL that carries a password, assembled at run time; returns (url, password)."""
    password = "pw" + "Q7r" * 4
    return f"postgres://deploy:{password}@db.internal.lan/app", password


def test_outside_dev_untracked_file_is_saved_with_as(wc, removal):
    case = prep(removal.case)
    rel = "docs/memory/reflect/x.md"
    write(case.path / rel, "a reflect note\n")
    assert rel in case.facts().state.untracked_outside_dev
    res = archive(case, reason="abandoned")
    assert res.ok, res.reason
    assert rel in res.saved_paths
    assert (Path(case.clone) / res.folder / "files" / rel).read_text() == (
        "a reflect note\n"
    )
    done = removal.remove_as()
    assert done.status == "removed", done.reason
    assert not case.path.exists()
    assert saved_bytes(removal, saved_folder(done), f"files/{rel}") == (
        b"a reflect note\n"
    )


def test_outside_dev_file_with_a_url_password_refuses_and_skip_clears_it(wc, removal):
    case = prep(removal.case)
    url, password = url_password()
    write(case.path / "docs" / "x.md", f"connect with {url}\n")
    done = retire_as(removal)
    assert (done.status, done.reason) == (
        "failed",
        "saved copy failed: possible secret in docs/x.md",
    )
    assert case.path.exists() and not Path(case.clone).exists()
    assert not any(password in note for note in case.notes)
    # first_secret's default (what .dev and .superclaude files get) stays token-only
    assert not wc.first_secret(str(case.path), ["docs/x.md"])
    assert wc.first_secret(str(case.path), ["docs/x.md"], urls=True) == "docs/x.md"
    # a person's --skip leaves the file out of the save, and the retire clears it
    done = retire_as(removal, skip=["docs/x.md"])
    assert done.status == "removed", done.reason
    assert not case.path.exists()
    real = os.path.realpath(str(case.path))
    assert "docs/x.md" in removal.runner.dropped_paths[real]
    assert not any(password in note for note in case.notes)
    assert_value_in_no_clone_file(password, case.clone)


def test_a_token_in_an_outside_dev_file_refuses_under_as(removal):
    case = prep(removal.case)
    secret = token_like()
    write(case.path / "docs" / "t.md", f"key = {secret}\n")
    done = retire_as(removal)
    assert (done.status, done.reason) == (
        "failed",
        "saved copy failed: possible secret in docs/t.md",
    )
    assert secret not in done.reason and case.path.exists()


def test_an_outside_dev_file_edited_while_the_terminals_close_keeps_the_worktree(
    wc, removal_orca
):
    case = prep(removal_orca.case)
    rel = case.path / "docs" / "memory" / "reflect" / "x.md"
    write(rel, "a reflect note\n")

    def edits(argv, cwd):
        rel.write_text("edited by a terminal\n")
        return result(wc)

    removal_orca.orca_replies[("terminal", "close")] = edits
    done = removal_orca.remove_as()
    assert (done.status, done.reason) == (
        "kept",
        "changed since the terminals were closed",
    )
    assert rel.read_text() == "edited by a terminal\n"
    assert not clears(removal_orca.runner)
