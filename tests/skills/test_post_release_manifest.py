"""Manifest and report templates of /sc:post-release, and the baseline rules that read them.

The template cases pin the run status, the lineage result and the schema version (issue 1386,
findings M2, M3 and N6). The baseline, stub and finish cases run `scripts/resolve.py` against
real git repositories; they are added with the script.
"""

import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

from tests.skills.post_release_fixtures import (
    DEFAULT_BRANCH,
    SCRIPT,
    TEMPLATES,
    env,
    git,
    make_repos,
    run_resolve,
    snapshot,
)

_SKILL = (
    Path(__file__).resolve().parents[2]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-post-release-protocol"
)
_MANIFEST = _SKILL / "templates" / "post-release-manifest.json"
_REPORT = _SKILL / "templates" / "post-release-report.md"


def _template() -> dict:
    return json.loads(_MANIFEST.read_text(encoding="utf-8"))


def test_manifest_template_is_schema_two_and_starts_incomplete():
    data = _template()
    assert data["schema_version"] == 2
    # A stub left by an aborted run must never read as a finished inventory.
    assert data["status"] == "incomplete"
    assert data["lineage"] == "unverified"


def test_manifest_template_comment_names_the_allowed_values():
    comment = _template()["_comment"]
    for word in ("incomplete", "complete", "passed", "failed", "unverified"):
        assert word in comment, word


def test_manifest_template_workstreams_are_still_only_a_b_c():
    assert set(_template()["workstreams"]) == {
        "A_user_docs",
        "B_tech_docs",
        "C_install_deploy",
    }
    # No row of the coverage checklist carries a guide column (the guide workstreams are gone).
    for row in _template()["coverage_checklist"]:
        assert not [key for key in row if "guide" in key], row


def test_manifest_template_holds_the_anchor_keys_and_stays_schema_two():
    data = _template()
    assert data["schema_version"] == 2
    for key in ("anchor_kind", "anchor_commit", "since"):
        assert key in data, key
    assert data["anchor_commit"] is None and data["since"] is None
    assert "note" in data["workstreams"]["C_install_deploy"]["e2e"]
    comment = data["_comment"]
    for word in ("anchor_kind", "anchor_commit", "since"):
        assert word in comment, word


def test_report_template_names_the_anchor_the_tag_need_and_the_install_owner():
    text = _REPORT.read_text(encoding="utf-8")
    assert "**Version / anchor:**" in text
    assert "**Version / tag:**" not in text
    assert "diff base: the stored anchor, `--since`, or the tag" in text
    assert "**Needs the tag:**" in text
    assert "n-a: proof owned by release testing (anchor route)" in text
    assert "Nothing to run: the caller commits these edits" in text


def test_report_template_first_line_is_the_run_status():
    first = _REPORT.read_text(encoding="utf-8").splitlines()[0]
    assert first == "Status: incomplete"


def test_report_template_keeps_the_never_assume_an_owner_line():
    assert "never assume an owner/name" in _REPORT.read_text(encoding="utf-8")


# --- baseline: which earlier manifest the next run diffs against (findings M2, M3, M9) ------------


def _put(repos, rel, **manifest):
    """Write a manifest under the work clone; `manifest` becomes its JSON object."""
    path = repos.work / rel / "post-release-manifest.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(manifest), encoding="utf-8")
    return path


def _put_raw(repos, rel, text):
    path = repos.work / rel / "post-release-manifest.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _baseline(repos, version, *extra):
    sub, word, fields, code = run_resolve(repos.work, "baseline", version, *extra)
    assert sub == "baseline" and code == 0
    return word, fields


def _rel(repos, fields):
    return Path(fields["path"]).as_posix().removeprefix(repos.work.as_posix() + "/")


def test_incomplete_manifest_is_refused_as_a_baseline(tmp_path):
    repos = make_repos(tmp_path)
    _put(repos, ".dev/releases/a", tag="v1.0.0", status="incomplete", schema_version=2)
    word, fields = _baseline(repos, "v1.1.0")
    assert word == "NONE"
    assert fields["skipped_incomplete"] == "1"


def test_complete_manifest_with_red_install_and_open_gaps_is_accepted(tmp_path):
    repos = make_repos(tmp_path)
    _put(
        repos,
        ".dev/releases/a",
        tag="v1.0.0",
        status="complete",
        schema_version=2,
        lineage="failed",
        workstreams={
            "A_user_docs": {"gaps": ["no guide for flag x"]},
            "C_install_deploy": {"e2e": {"ran": True, "result": "failed"}},
        },
    )
    word, fields = _baseline(repos, "v1.1.0")
    assert word == "FOUND" and fields["tag"] == "v1.0.0"
    assert _rel(repos, fields) == ".dev/releases/a/post-release-manifest.json"


# --- baseline: is the baseline tag in this checkout? (PR 1389 review) ------------------------------


def _put_complete(repos, tag):
    return _put(repos, ".dev/releases/a", tag=tag, status="complete", schema_version=2)


def _prep_ok(repos):
    repos.tag_seed("v1.0.0")
    git(repos.work, "fetch", "-q", "origin", "--tags")


def _prep_origin_only(repos):
    repos.tag_seed("v1.0.0")  # a `git clone --no-tags` checkout never saw it


def _prep_differs(repos):
    repos.tag_seed("v1.0.0")
    repos.tag_work("v1.0.0", repos.commit(repos.work, "moved.txt"))


def _prep_local_only(repos):
    repos.tag_work("v1.0.0", git(repos.work, "rev-parse", "HEAD"))


def _prep_origin_gone(repos):
    _prep_local_only(repos)
    repos.break_origin()


# The baseline tag is judged by the same helper as the release tag, so a local tag that was
# moved, or that origin never published, is never taken as the diff base (PR 1389 review).
@pytest.mark.parametrize(
    "prep, word",
    [
        pytest.param(_prep_ok, "TAG_OK", id="published-and-local"),
        pytest.param(_prep_origin_only, "TAG_ORIGIN_ONLY", id="origin-only"),
        pytest.param(_prep_differs, "TAG_DIFFERS", id="local-moved"),
        pytest.param(_prep_local_only, "TAG_LOCAL_ONLY", id="local-only"),
        pytest.param(
            _prep_origin_gone, "TAG_LOCAL_UNVERIFIED", id="origin-unreachable"
        ),
        pytest.param(None, "TAG_MISSING", id="nowhere"),
    ],
)
def test_baseline_names_the_state_of_the_baseline_tag(tmp_path, prep, word):
    repos = make_repos(tmp_path)
    _put_complete(repos, "v1.0.0")
    if prep:
        prep(repos)
    got, fields = _baseline(repos, "v1.1.0")
    assert got == "FOUND" and fields["tag"] == "v1.0.0"
    assert fields["tag_check"] == word


def test_baseline_gives_both_commits_when_the_local_baseline_tag_differs(tmp_path):
    repos = make_repos(tmp_path)
    _put_complete(repos, "v1.0.0")
    _prep_differs(repos)
    _, fields = _baseline(repos, "v1.1.0")
    published = git(repos.seed, "rev-parse", "HEAD")
    assert fields["origin_commit"] == published
    assert fields["local_commit"] not in (published, "-")


def test_lineage_of_the_baseline_tag_makes_an_origin_only_tag_local(tmp_path):
    repos = make_repos(tmp_path)
    _put_complete(repos, "v1.0.0")
    _prep_origin_only(repos)
    _, fields = _baseline(repos, "v1.1.0")
    assert fields["tag_check"] == "TAG_ORIGIN_ONLY"
    _, _, line, _ = run_resolve(repos.work, "lineage", "v1.0.0")
    assert line["tag_commit"] != "-"
    _, fields = _baseline(repos, "v1.1.0")
    assert fields["tag_check"] == "TAG_OK"


def test_a_baseline_tag_that_exists_nowhere_cannot_be_fetched(tmp_path):
    repos = make_repos(tmp_path)
    _put_complete(repos, "v1.0.0")
    _, word, _, _ = run_resolve(repos.work, "lineage", "v1.0.0")
    assert word == "TAG_MISSING"


def test_baseline_with_no_manifest_prints_no_tag_check(tmp_path):
    repos = make_repos(tmp_path)
    word, fields = _baseline(repos, "v1.1.0")
    assert word == "NONE" and "tag_check" not in fields


def test_schema_one_manifest_with_no_status_is_accepted(tmp_path):
    repos = make_repos(tmp_path)
    _put(repos, "docs/testing/old", tag="v1.0.0", schema_version=1)
    word, fields = _baseline(repos, "v1.1.0")
    assert word == "FOUND" and fields["tag"] == "v1.0.0"


def test_manifest_without_status_and_not_schema_one_is_not_a_baseline(tmp_path):
    repos = make_repos(tmp_path)
    _put(repos, ".dev/releases/a", tag="v1.0.0", schema_version=2)
    word, fields = _baseline(repos, "v1.1.0")
    assert word == "NONE" and fields["skipped_incomplete"] == "1"


def test_two_manifests_with_one_tag_pick_the_later_generated_at(tmp_path):
    repos = make_repos(tmp_path)
    kw = dict(tag="v1.0.0", status="complete", schema_version=2)
    _put(repos, ".dev/releases/a", generated_at="2026-01-01T00:00:00Z", **kw)
    _put(repos, ".dev/releases/b", generated_at="2026-02-01T00:00:00Z", **kw)
    word, fields = _baseline(repos, "v1.1.0")
    assert word == "FOUND" and fields["ties"] == "2"
    assert _rel(repos, fields) == ".dev/releases/b/post-release-manifest.json"


def test_same_tag_and_same_time_falls_back_to_the_path_in_text_order(tmp_path):
    repos = make_repos(tmp_path)
    kw = dict(tag="v1.0.0", status="complete", generated_at="2026-01-01T00:00:00Z")
    _put(repos, ".dev/releases/b", **kw)
    _put(repos, ".dev/releases/a", **kw)
    word, fields = _baseline(repos, "v1.1.0")
    assert _rel(repos, fields) == ".dev/releases/a/post-release-manifest.json"


def test_generated_at_is_compared_as_a_point_in_time_not_as_text(tmp_path):
    # PR 1389 review: as text, `...T08:00:00+02:00` (06:00 UTC) sorts above `...T07:00:00Z`.
    repos = make_repos(tmp_path)
    kw = dict(tag="v1.0.0", status="complete", schema_version=2)
    _put(repos, ".dev/releases/a", generated_at="2026-12-15T08:00:00+02:00", **kw)
    _put(repos, ".dev/releases/b", generated_at="2026-12-15T07:00:00Z", **kw)
    word, fields = _baseline(repos, "v1.1.0")
    assert _rel(repos, fields) == ".dev/releases/b/post-release-manifest.json"


def test_one_instant_written_in_two_zones_is_a_tie_and_path_order_decides(tmp_path):
    repos = make_repos(tmp_path)
    kw = dict(tag="v1.0.0", status="complete")
    _put(repos, ".dev/releases/b", generated_at="2026-12-15T06:00:00Z", **kw)
    _put(repos, ".dev/releases/a", generated_at="2026-12-15T08:00:00+02:00", **kw)
    word, fields = _baseline(repos, "v1.1.0")
    assert _rel(repos, fields) == ".dev/releases/a/post-release-manifest.json"


def test_a_time_that_cannot_be_read_loses_to_one_that_can(tmp_path):
    repos = make_repos(tmp_path)
    kw = dict(tag="v1.0.0", status="complete")
    _put(repos, ".dev/releases/a", generated_at="yesterday afternoon", **kw)
    _put(repos, ".dev/releases/b", generated_at="2020-01-01T00:00:00", **kw)
    word, fields = _baseline(repos, "v1.1.0")
    assert _rel(repos, fields) == ".dev/releases/b/post-release-manifest.json"


def test_prerelease_sorts_below_its_release_and_above_the_release_before(tmp_path):
    repos = make_repos(tmp_path)
    for rel, tag in (("p", "v6.1.9"), ("q", "v6.2.0-rc.1")):
        _put(repos, f".dev/releases/{rel}", tag=tag, status="complete")
    word, fields = _baseline(repos, "v6.2.0")
    assert word == "FOUND" and fields["tag"] == "v6.2.0-rc.1"
    # The rc is not a baseline for itself, and the release before it is.
    word, fields = _baseline(repos, "v6.2.0-rc.1")
    assert word == "FOUND" and fields["tag"] == "v6.1.9"


def test_a_release_is_not_a_baseline_for_its_own_prerelease(tmp_path):
    repos = make_repos(tmp_path)
    _put(repos, ".dev/releases/a", tag="v6.2.0", status="complete")
    word, _ = _baseline(repos, "v6.2.0-rc.1")
    assert word == "NONE"


def test_tags_are_ordered_as_numbers_not_as_text(tmp_path):
    repos = make_repos(tmp_path)
    for rel, tag in (("a", "v1.9.0"), ("b", "v1.10.0"), ("c", "1.2")):
        _put(repos, f".dev/releases/{rel}", tag=tag, status="complete")
    word, fields = _baseline(repos, "v1.11.0")
    assert fields["tag"] == "v1.10.0"
    # A missing part counts as zero: 1.2 equals 1.2.0, so it is not below v1.2.0.
    word, fields = _baseline(repos, "v1.2.0")
    assert word == "NONE"


def test_manifest_only_in_a_custom_output_directory_is_found(tmp_path):
    repos = make_repos(tmp_path)
    _put(repos, "elsewhere/out", tag="v1.0.0", status="complete")
    word, _ = _baseline(repos, "v1.1.0")
    assert word == "NONE"
    word, fields = _baseline(repos, "v1.1.0", "--output", "elsewhere/out")
    assert word == "FOUND" and fields["tag"] == "v1.0.0"
    word, fields = _baseline(repos, "v1.1.0", "--also", "elsewhere/out")
    assert word == "FOUND"


def test_no_tag_and_broken_json_are_skipped_and_counted(tmp_path):
    repos = make_repos(tmp_path)
    _put(repos, ".dev/releases/a", status="complete")
    _put(repos, ".dev/releases/b", tag="", status="complete")
    _put_raw(repos, ".dev/releases/c", "{ not json")
    _put_raw(repos, ".dev/releases/d", "[1, 2]")
    _put(repos, ".dev/releases/e", tag="nightly", status="complete")
    _put(repos, ".dev/releases/f", tag="v1.0.0", status="complete")
    word, fields = _baseline(repos, "v1.1.0")
    assert word == "FOUND" and fields["tag"] == "v1.0.0"
    assert fields["skipped_no_tag"] == "2"
    assert fields["skipped_bad_json"] == "2"
    assert fields["skipped_unordered"] == "1"
    assert fields["skipped_incomplete"] == "0"


def test_a_version_equal_to_a_manifest_tag_is_not_a_baseline_for_itself(tmp_path):
    repos = make_repos(tmp_path)
    _put(repos, ".dev/releases/a", tag="v1.1.0", status="complete")
    _put(repos, ".dev/releases/b", tag="v1.2.0", status="complete")
    word, fields = _baseline(repos, "v1.1.0")
    assert word == "NONE"
    assert "reason" in fields


def test_nothing_found_says_so_with_a_reason(tmp_path):
    repos = make_repos(tmp_path)
    word, fields = _baseline(repos, "v1.1.0")
    assert word == "NONE" and fields["reason"] == "no-manifest"


def test_a_version_that_is_not_a_version_number_is_reported(tmp_path):
    repos = make_repos(tmp_path)
    _put(repos, ".dev/releases/a", tag="v1.0.0", status="complete")
    word, fields = _baseline(repos, "next")
    assert word == "NONE" and fields["reason"] == "bad-version"


def test_behind_counts_origin_commits_the_checkout_lacks(tmp_path):
    repos = make_repos(tmp_path)
    _put(repos, ".dev/releases/a", tag="v1.0.0", status="complete")
    _, fields = _baseline(repos, "v1.1.0", "--default-branch", DEFAULT_BRANCH)
    assert fields["behind"] == "0"
    repos.commit(repos.seed, "b.txt")
    repos.push_seed()
    git(repos.work, "fetch", "-q", "origin")
    _, fields = _baseline(repos, "v1.1.0", "--default-branch", DEFAULT_BRANCH)
    assert fields["behind"] == "1"
    assert fields["tag"] == "v1.0.0"


def test_baseline_writes_nothing(tmp_path):
    repos = make_repos(tmp_path)
    _put(repos, ".dev/releases/a", tag="v1.0.0", status="complete")

    def files():
        return sorted(
            (p.relative_to(repos.work).as_posix(), p.read_bytes())
            for p in repos.work.rglob("*")
            if p.is_file() and ".git" not in p.relative_to(repos.work).parts
        )

    before = (files(), snapshot(repos.work))
    _baseline(repos, "v1.1.0", "--default-branch", DEFAULT_BRANCH)
    assert (files(), snapshot(repos.work)) == before


def test_behind_is_unknown_without_a_default_branch_or_a_tracking_ref(tmp_path):
    repos = make_repos(tmp_path)
    _put(repos, ".dev/releases/a", tag="v1.0.0", status="complete")
    _, fields = _baseline(repos, "v1.1.0")
    assert fields["behind"] == "unknown"
    _, fields = _baseline(repos, "v1.1.0", "--default-branch", "no-such-branch")
    assert fields["behind"] == "unknown"


@pytest.mark.parametrize("args", [(), ("--output",), ("a", "b")])
def test_baseline_with_a_wrong_argument_list_is_a_usage_error(tmp_path, args):
    repos = make_repos(tmp_path)
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "baseline", *args],
        cwd=repos.work,
        env=env(),
        text=True,
        capture_output=True,
    )
    assert result.returncode == 2 and "baseline <version>" in result.stderr


# --- stub and finish: the output exists from the start and is complete only at the end -----------
# (findings M2, M3: a run that stops half way leaves an `incomplete` stub, never a baseline)

_MANIFEST_NAME = "post-release-manifest.json"
_REPORT_NAME = "post-release-report.md"


def _stub(repos, version, rel, templates=None):
    args = ("stub", version, "--dir", rel, "--templates", str(templates or TEMPLATES))
    sub, word, fields, code = run_resolve(repos.work, *args)
    assert sub == "stub" and code == 0
    return word, fields


def _finish(repos, version, rel, lineage="passed"):
    args = ("finish", version, "--dir", rel, "--lineage", lineage)
    sub, word, fields, code = run_resolve(repos.work, *args)
    assert sub == "finish" and code == 0
    return word, fields


def _read(repos, rel, name):
    return (repos.work / rel / name).read_text(encoding="utf-8")


def _finished(repos, rel, version, **extra):
    """A finished manifest and report for `version`, as an earlier complete run left them."""
    _put(repos, rel, tag=version, version=version, status="complete", **extra)
    (repos.work / rel / _REPORT_NAME).write_text(
        "Status: complete\n\nold body\n", encoding="utf-8"
    )


def test_stub_writes_an_incomplete_pair_with_version_and_tag_filled_in(tmp_path):
    repos = make_repos(tmp_path)
    word, fields = _stub(repos, "v1.1.0", "out")
    assert word == "CREATED" and fields["mode"] == "fresh"
    data = json.loads(_read(repos, "out", _MANIFEST_NAME))
    assert data["schema_version"] == 2 and data["status"] == "incomplete"
    assert data["lineage"] == "unverified"
    assert data["version"] == data["tag"] == "v1.1.0"
    report = _read(repos, "out", _REPORT_NAME)
    assert report.splitlines()[0] == "Status: incomplete"
    assert "`v1.1.0`" in report and "<version>" not in report.split("-->")[1]
    # The template files are left alone.
    assert json.loads(_MANIFEST.read_text(encoding="utf-8"))["version"].startswith("<")


def test_a_stub_left_by_an_aborted_run_is_not_a_baseline(tmp_path):
    repos = make_repos(tmp_path)
    _stub(repos, "v1.1.0", ".dev/releases/v1.1.0")
    word, fields = _baseline(repos, "v1.2.0")
    assert word == "NONE" and fields["skipped_incomplete"] == "1"


def test_finish_turns_the_stub_into_the_baseline_of_the_next_version(tmp_path):
    repos = make_repos(tmp_path)
    rel = ".dev/releases/v1.1.0"
    _stub(repos, "v1.1.0", rel)
    stub_lines = _read(repos, rel, _REPORT_NAME).splitlines()
    word, fields = _finish(repos, "v1.1.0", rel, "failed")
    assert word == "DONE" and fields["mode"] == "inplace"
    data = json.loads(_read(repos, rel, _MANIFEST_NAME))
    assert data["status"] == "complete" and data["lineage"] == "failed"
    lines = _read(repos, rel, _REPORT_NAME).splitlines()
    assert lines[0] == "Status: complete"
    assert lines[1:] == stub_lines[1:]
    word, fields = _baseline(repos, "v1.2.0")
    assert word == "FOUND" and fields["tag"] == "v1.1.0"


def test_a_rerun_of_a_finished_version_keeps_the_finished_manifest_until_finish(
    tmp_path,
):
    repos = make_repos(tmp_path)
    rel = ".dev/releases/v1.1.0"
    _finished(repos, rel, "v1.1.0", marker="the finished one")
    before = (_read(repos, rel, _MANIFEST_NAME), _read(repos, rel, _REPORT_NAME))
    word, fields = _stub(repos, "v1.1.0", rel)
    assert word == "CREATED" and fields["mode"] == "beside"
    assert (
        _read(repos, rel, _MANIFEST_NAME),
        _read(repos, rel, _REPORT_NAME),
    ) == before
    assert (repos.work / rel / f"{_MANIFEST_NAME}.new").is_file()
    assert (repos.work / rel / f"{_REPORT_NAME}.new").is_file()
    # The finished manifest is still the baseline while the rerun is open.
    word, _ = _baseline(repos, "v1.2.0")
    assert word == "FOUND"
    word, fields = _finish(repos, "v1.1.0", rel, "unverified")
    assert word == "DONE" and fields["mode"] == "beside"
    new = json.loads(_read(repos, rel, _MANIFEST_NAME))
    assert new["status"] == "complete" and new["lineage"] == "unverified"
    assert "marker" not in new
    assert _read(repos, rel, _REPORT_NAME).splitlines()[0] == "Status: complete"
    assert not (repos.work / rel / f"{_MANIFEST_NAME}.new").exists()
    assert not (repos.work / rel / f"{_REPORT_NAME}.new").exists()


def test_stub_leaves_an_earlier_incomplete_stub_replaceable(tmp_path):
    repos = make_repos(tmp_path)
    _stub(repos, "v1.1.0", "out")
    word, fields = _stub(repos, "v1.1.0", "out")
    assert word == "CREATED" and fields["mode"] == "fresh"


def test_a_second_finish_never_rewrites_a_finished_pair(tmp_path):
    repos = make_repos(tmp_path)
    rel = ".dev/releases/v1.0.0"
    _stub(repos, "v1.0.0", rel)
    _finish(repos, "v1.0.0", rel, "passed")
    paths = [repos.work / rel / name for name in (_MANIFEST_NAME, _REPORT_NAME)]

    def state():
        return [(p.read_bytes(), p.stat().st_mtime_ns) for p in paths]

    before = state()
    word, fields = _finish(repos, "v1.0.0", rel, "failed")
    assert word == "REFUSED"
    assert fields["reason"] == "manifest-complete-other-lineage"
    assert state() == before
    word, fields = _finish(repos, "v1.0.0", rel, "passed")
    assert word == "DONE" and fields["mode"] == "inplace"
    assert state() == before


def test_finish_completes_a_run_stopped_after_the_report_was_written(tmp_path):
    repos = make_repos(tmp_path)
    _stub(repos, "v1.0.0", "out")
    report = repos.work / "out" / _REPORT_NAME
    report.write_text(
        report.read_text(encoding="utf-8").replace("incomplete", "complete", 1),
        encoding="utf-8",
    )
    word, _ = _finish(repos, "v1.0.0", "out")
    assert word == "DONE"
    assert json.loads(_read(repos, "out", _MANIFEST_NAME))["status"] == "complete"


@pytest.mark.parametrize("pair", [False, True], ids=["inplace", "beside"])
def test_finish_writes_the_report_before_the_manifest_becomes_complete(
    tmp_path, monkeypatch, pair
):
    # The manifest is what makes a run a baseline, so it must be written last, after the report
    # already says `Status: complete`. Only a comment in the script says so; this observes it.
    repos = make_repos(tmp_path)
    rel = ".dev/releases/v1.0.0"
    _stub(repos, "v1.0.0", rel)
    if pair:  # a finished manifest exists, so the second stub writes the `.new` pair
        _finish(repos, "v1.0.0", rel)
        _stub(repos, "v1.0.0", rel)
    suffix = ".new" if pair else ""
    out = repos.work / rel
    spec = importlib.util.spec_from_file_location("resolve_write_order", SCRIPT)
    resolver = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(resolver)
    original = resolver._write_text
    writes = []

    def recording(path, text):
        report = (out / (_REPORT_NAME + suffix)).read_text(encoding="utf-8")
        writes.append((path.name, report.splitlines()[0]))
        original(path, text)

    monkeypatch.setattr(resolver, "_write_text", recording)
    resolver.cmd_finish(["v1.0.0", "--dir", str(out), "--lineage", "passed"])
    assert [name for name, _ in writes] == [
        _REPORT_NAME + suffix,
        _MANIFEST_NAME + suffix,
    ]
    # when the manifest is written, the report on disk already says complete
    assert writes[1][1] == "Status: complete"


@pytest.mark.parametrize(
    "existing",
    [
        "{ broken",
        json.dumps({"version": "v1.0.0", "tag": "v1.0.0", "status": "complete"}),
    ],
)
def test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for(tmp_path, existing):
    """Regression guard: an earlier refusal kept unchanged."""
    repos = make_repos(tmp_path)
    _put_raw(repos, "out", existing)
    word, fields = _stub(repos, "v1.1.0", "out")
    assert word == "REFUSED" and fields["reason"] == "existing-manifest-not-replaceable"
    assert _read(repos, "out", _MANIFEST_NAME) == existing
    assert not (repos.work / "out" / _REPORT_NAME).exists()


def test_stub_refuses_when_a_template_is_missing(tmp_path):
    """Regression guard: an earlier refusal kept unchanged."""
    repos = make_repos(tmp_path)
    word, fields = _stub(repos, "v1.1.0", "out", templates=repos.work / "no-templates")
    assert word == "REFUSED" and fields["reason"] == "template-missing"
    assert not (repos.work / "out").exists()


def test_finish_refuses_a_manifest_that_is_missing_for_another_version_or_broken(
    tmp_path,
):
    """Regression guard: the earlier finish refusals kept unchanged."""
    repos = make_repos(tmp_path)
    word, fields = _finish(repos, "v1.1.0", "none-here")
    assert word == "REFUSED" and fields["reason"] == "manifest-missing"
    _stub(repos, "v1.0.0", "other")
    before = _read(repos, "other", _MANIFEST_NAME)
    word, fields = _finish(repos, "v1.1.0", "other")
    assert word == "REFUSED" and fields["reason"] == "manifest-other-version"
    assert _read(repos, "other", _MANIFEST_NAME) == before
    _put_raw(repos, "broken", "{ broken")
    word, fields = _finish(repos, "v1.1.0", "broken")
    assert word == "REFUSED" and fields["reason"] == "manifest-invalid"
    assert _read(repos, "broken", _MANIFEST_NAME) == "{ broken"
    # A stub that lost its report is not finished either.
    _stub(repos, "v1.1.0", "lost")
    (repos.work / "lost" / _REPORT_NAME).rename(repos.work / "lost" / "moved.md")
    word, fields = _finish(repos, "v1.1.0", "lost")
    assert word == "REFUSED" and fields["reason"] == "report-missing"
    assert json.loads(_read(repos, "lost", _MANIFEST_NAME))["status"] == "incomplete"


def test_finish_refuses_a_manifest_whose_tag_differs_from_the_version(tmp_path):
    """Regression guard: an earlier refusal kept unchanged."""
    # PR 1389 review: `baseline` orders releases by the manifest tag, so a manifest finished for
    # one version under another tag would be taken as that other release.
    repos = make_repos(tmp_path)
    _stub(repos, "v1.1.0", "out")
    data = json.loads(_read(repos, "out", _MANIFEST_NAME))
    data["tag"] = "v1.2.0"
    _put_raw(repos, "out", json.dumps(data))
    before = _read(repos, "out", _MANIFEST_NAME)
    word, fields = _finish(repos, "v1.1.0", "out")
    assert word == "REFUSED" and fields["reason"] == "manifest-other-tag"
    assert _read(repos, "out", _MANIFEST_NAME) == before
    assert json.loads(before)["status"] == "incomplete"
    assert _read(repos, "out", _REPORT_NAME).splitlines()[0] == "Status: incomplete"


# --- symlinks in the output folder (PR 1389 review, Codex security finding) -------------------------


@pytest.mark.parametrize("target_exists", [True, False], ids=["existing", "dangling"])
@pytest.mark.parametrize("temp_name", [_MANIFEST_NAME, _REPORT_NAME])
def test_a_planted_symlink_at_the_old_temp_name_is_never_written_through(
    tmp_path, temp_name, target_exists
):
    repos = make_repos(tmp_path)
    outside = tmp_path / "outside.txt"
    if target_exists:
        outside.write_text("keep\n", encoding="utf-8")
    (repos.work / "out").mkdir()
    (repos.work / "out" / (temp_name + ".tmp")).symlink_to(outside)
    word, fields = _stub(repos, "v1.1.0", "out")
    assert word == "CREATED"
    assert (
        (outside.read_text(encoding="utf-8") == "keep\n")
        if target_exists
        else not outside.exists()
    )
    word, _ = _finish(repos, "v1.1.0", "out")
    assert word == "DONE"
    assert (
        (outside.read_text(encoding="utf-8") == "keep\n")
        if target_exists
        else not outside.exists()
    )
    for name in (_MANIFEST_NAME, _REPORT_NAME):
        assert not (repos.work / "out" / name).is_symlink()


def test_stub_and_finish_refuse_an_output_folder_reached_through_a_symlink(tmp_path):
    """Regression guard: an earlier refusal kept unchanged."""
    repos = make_repos(tmp_path)
    (repos.work / "real").mkdir()
    (repos.work / "link").symlink_to(repos.work / "real")
    for dir_ in ("link", "link/inner"):
        word, fields = _stub(repos, "v1.1.0", dir_)
        assert word == "REFUSED" and fields["reason"] == "output-symlink"
        word, fields = _finish(repos, "v1.1.0", dir_)
        assert word == "REFUSED" and fields["reason"] == "output-symlink"
    assert list((repos.work / "real").iterdir()) == []


def test_stub_refuses_a_manifest_or_report_that_is_itself_a_symlink(tmp_path):
    """Regression guard: an earlier refusal kept unchanged."""
    repos = make_repos(tmp_path)
    other = tmp_path / "other"
    other.mkdir()
    (repos.work / "out").mkdir()
    (repos.work / "out" / _MANIFEST_NAME).symlink_to(other / "m.json")
    word, fields = _stub(repos, "v1.1.0", "out")
    assert word == "REFUSED" and fields["reason"] == "output-symlink"
    assert list(other.iterdir()) == []


def test_an_output_folder_outside_the_repository_is_refused_through_a_linked_ancestor(
    tmp_path,
):
    # PR 1389 review: only the last part of such a path used to be looked at.
    repos = make_repos(tmp_path)
    real = tmp_path / "elsewhere"
    real.mkdir()
    link = tmp_path / "link"
    link.symlink_to(real)
    for dir_ in (link / "release", link / "deeper" / "release"):
        word, fields = _stub(repos, "v1.1.0", str(dir_))
        assert word == "REFUSED" and fields["reason"] == "output-symlink"
        word, fields = _finish(repos, "v1.1.0", str(dir_))
        assert word == "REFUSED" and fields["reason"] == "output-symlink"
    assert list(real.iterdir()) == []
    # The same folder reached by its real path is fine.
    word, _ = _stub(repos, "v1.1.0", str(real / "release"))
    assert word == "CREATED"


def test_a_folder_with_spaces_round_trips_through_stub_finish_and_baseline(tmp_path):
    # PR 1389 review: printing a path with its spaces turned into `_` named a file that is not there.
    repos = make_repos(tmp_path)
    rel = "docs/testing/with spaces"
    word, fields = _stub(repos, "v1.1.0", rel)
    assert word == "CREATED"
    assert fields["manifest"] == f"{rel}/{_MANIFEST_NAME}"
    assert (repos.work / fields["manifest"]).is_file()
    assert (repos.work / fields["report"]).is_file()
    word, fields = _finish(repos, "v1.1.0", rel)
    assert word == "DONE"
    assert (repos.work / fields["manifest"]).is_file()
    assert (repos.work / fields["report"]).is_file()
    word, fields = _baseline(repos, "v1.2.0")
    assert word == "FOUND" and fields["path"] == f"{rel}/{_MANIFEST_NAME}"
    assert (repos.work / fields["path"]).is_file()


def test_a_free_text_value_still_shows_its_spaces_as_underscores(tmp_path):
    # Only the three path keys are quoted; other text keeps the one-word rule.
    repos = make_repos(tmp_path)
    repos.break_origin()
    _, word, fields, _ = run_resolve(repos.work, "lineage", "v9.9.9")
    assert all(" " not in value for value in fields.values()), fields


def test_finish_with_an_unknown_lineage_is_a_usage_error(tmp_path):
    repos = make_repos(tmp_path)
    _stub(repos, "v1.1.0", "out")
    args = ("finish", "v1.1.0", "--dir", "out", "--lineage", "maybe")
    result = subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=repos.work,
        env=env(),
        text=True,
        capture_output=True,
    )
    assert result.returncode == 2 and "passed|failed|unverified" in result.stderr
    assert json.loads(_read(repos, "out", _MANIFEST_NAME))["status"] == "incomplete"


# A value is plain text or a shell-quoted word (a folder name with spaces is printed quoted).
_LINE = re.compile(
    r"^RESOLVE (tag|lineage|anchor|baseline|stub|finish) [A-Z_]+( [a-z_]+=(?:[^\s']|'[^']*')*)*$"
)


def _prep_tag(repos):
    repos.tag_seed("v1.1.0")
    git(repos.work, "fetch", "-q", "origin")


def _prep_stub(repos):
    _stub(repos, "v1.1.0", "o")


def _prep_finished(repos):
    _stub(repos, "v1.1.0", "o")
    _finish(repos, "v1.1.0", "o")


_STUB = ("stub", "v1.1.0", "--dir", "o", "--templates", str(TEMPLATES))
# One case per subcommand and per kind of answer: the prepared state, the call and the word.
_SHAPE_CASES = [
    pytest.param(_prep_tag, ("tag", "v1.1.0"), "TAG_OK", id="tag-ok"),
    pytest.param(None, ("tag", "bad..name"), "TAG_BAD_NAME", id="tag-bad-name"),
    pytest.param(_prep_tag, ("lineage", "v1.1.0"), "PASSED", id="lineage-passed"),
    pytest.param(None, ("lineage", "v9.9.9"), "TAG_MISSING", id="lineage-missing"),
    # Regression guards: the two `anchor` cases below already hold on the code before this task
    # (the subcommand came in the task before); they keep its lines in the one documented shape.
    pytest.param(
        None,
        ("anchor", "v1.1.0", "--commit", "no-such-ref"),
        "ANCHOR_BAD_REF",
        id="anchor-bad-ref-regression-guard",
    ),
    pytest.param(
        None,
        ("anchor", "v1.1.0", "--commit", "HEAD"),
        "ANCHOR_VERSION_UNKNOWN",
        id="anchor-version-unknown-regression-guard",
    ),
    pytest.param(None, ("baseline", "v1.1.0"), "NONE", id="baseline-none"),
    pytest.param(
        _prep_finished,
        ("baseline", "v1.2.0", "--output", "o"),
        "FOUND",
        id="baseline-found",
    ),
    pytest.param(None, _STUB, "CREATED", id="stub-created"),
    pytest.param(
        None,
        (*_STUB, "--anchor", "a" * 40, "--since", "b" * 40),
        "CREATED",
        id="stub-created-anchor",
    ),
    pytest.param(
        None,
        ("stub", "v1.1.0", "--dir", "o", "--templates", "nowhere"),
        "REFUSED",
        id="stub-refused",
    ),
    pytest.param(
        _prep_stub,
        ("finish", "v1.1.0", "--dir", "o", "--lineage", "passed"),
        "DONE",
        id="finish-done",
    ),
    pytest.param(
        None,
        ("finish", "v1.1.0", "--dir", "nothing", "--lineage", "passed"),
        "REFUSED",
        id="finish-refused",
    ),
]


@pytest.mark.parametrize("prep, call, word", _SHAPE_CASES)
def test_every_output_line_has_the_one_documented_shape(tmp_path, prep, call, word):
    repos = make_repos(tmp_path)
    if prep:
        prep(repos)
    result = subprocess.run(
        [sys.executable, str(SCRIPT), *call],
        cwd=repos.work,
        env=env(),
        text=True,
        capture_output=True,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.count("\n") == 1, result.stdout
    assert _LINE.match(result.stdout.rstrip("\n")), result.stdout
    _, subcommand, got = result.stdout.split()[:3]
    assert (subcommand, got) == (call[0], word)


# --- the audit log is checked before it is opened (security review finding on the pull request) -------


def _outdir(repos, version, dir_):
    _, word, fields, _ = run_resolve(repos.work, "outdir", version, "--dir", dir_)
    return word, fields


def test_outdir_accepts_a_plain_output_folder_and_writes_nothing(tmp_path):
    repos = make_repos(tmp_path)
    word, _ = _outdir(repos, "v1.1.0", "out")
    assert word == "OK"
    assert not (repos.work / "out").exists()


def test_outdir_refuses_a_symlinked_audit_log_before_anything_is_opened(tmp_path):
    repos = make_repos(tmp_path)
    outside = tmp_path / "outside.txt"
    outside.write_text("keep\n", encoding="utf-8")
    (repos.work / "out").mkdir()
    (repos.work / "out" / "audit.log").symlink_to(outside)
    word, fields = _outdir(repos, "v1.1.0", "out")
    assert word == "REFUSED" and fields["reason"] == "output-symlink"
    assert outside.read_text(encoding="utf-8") == "keep\n"


def test_outdir_refuses_an_output_folder_reached_through_a_symlink(tmp_path):
    repos = make_repos(tmp_path)
    (repos.work / "real").mkdir()
    (repos.work / "link").symlink_to(repos.work / "real")
    for dir_ in ("link", "link/inner"):
        word, fields = _outdir(repos, "v1.1.0", dir_)
        assert word == "REFUSED" and fields["reason"] == "output-symlink"


def test_stub_also_refuses_a_symlinked_audit_log(tmp_path):
    repos = make_repos(tmp_path)
    outside = tmp_path / "outside.txt"
    (repos.work / "out").mkdir()
    (repos.work / "out" / "audit.log").symlink_to(outside)
    word, fields = _stub(repos, "v1.1.0", "out")
    assert word == "REFUSED" and fields["reason"] == "output-symlink"
    assert not outside.exists()
