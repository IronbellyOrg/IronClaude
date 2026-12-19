"""The anchor, stub, finish and drift answers of scripts/resolve.py (issue 1374).

Every case runs the script against real git repositories: a local bare `origin`, a seed clone that
pushes to it and a `work` clone the script runs in (tests/skills/post_release_fixtures.py). No
network is used. A case of new behaviour fails first on the unchanged script (`anchor` is not a
subcommand: exit 2); a case that already holds is labelled a regression guard in its docstring.
"""

import json
import shlex
import subprocess
import sys

import pytest

from tests.skills.post_release_fixtures import (
    SCRIPT,
    TEMPLATES,
    env,
    git,
    make_repos,
    run_resolve,
    run_resolve_lines,
    snapshot,
)

SHA_A = "a" * 40


def _manifest(repos, folder, **fields):
    """Write a complete manifest under docs/testing/<folder>/ of the work clone."""
    data = {"version": folder, "tag": folder, "status": "complete", "schema_version": 2}
    data.update(fields)
    target = repos.work / "docs" / "testing" / folder
    target.mkdir(parents=True, exist_ok=True)
    path = target / "post-release-manifest.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def _anchor(repos, version, ref):
    sub, word, fields, code = run_resolve(
        repos.work, "anchor", version, "--commit", ref
    )
    assert sub == "anchor" and code == 0
    return word, fields


def _pyproject(version):
    return f'[project]\nname = "x"\nversion = "{version}"\n'


# --- anchor: the commit, its version and its lineage (test group 7.1, anchor file, cases 1 and 2) --


def test_anchor_on_an_untagged_commit_that_holds_the_default_branch_tip_passes(
    tmp_path,
):
    repos = make_repos(tmp_path)
    commit = repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
    word, fields = _anchor(repos, "v2.0.0", commit)
    assert word == "ANCHOR_OK"
    assert fields["commit"] == commit
    assert fields["version"] == "2.0.0"
    assert fields["lineage"] == "passed"
    assert fields["default_branch"] == "prod"
    assert fields["source"] == "live"
    assert "reason" not in fields


def test_anchor_whose_history_lacks_the_default_branch_tip_is_failed(tmp_path):
    repos = make_repos(tmp_path)
    commit = repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
    repos.commit(repos.seed, "newer.txt")
    repos.push_seed()  # the default branch moved on: the anchor is cut from history that lacks it
    word, fields = _anchor(repos, "v2.0.0", commit)
    assert word == "ANCHOR_OK"
    assert fields["lineage"] == "failed"


def test_anchor_is_unverified_when_the_fetch_fails(tmp_path):
    repos = make_repos(tmp_path)
    commit = repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
    repos.break_origin()
    word, fields = _anchor(repos, "v2.0.0", commit)
    assert word == "ANCHOR_OK"
    assert fields["lineage"] == "unverified"
    assert fields["reason"]
    assert fields["source"] == "fallback"


def test_anchor_that_is_not_a_commit_is_bad_ref(tmp_path):
    repos = make_repos(tmp_path)
    word, fields = _anchor(repos, "v2.0.0", "no-such-ref")
    assert word == "ANCHOR_BAD_REF"


def test_anchor_holding_another_version_is_wrong_version(tmp_path):
    repos = make_repos(tmp_path)
    commit = repos.commit(repos.work, "pyproject.toml", _pyproject("1.9.0"))
    word, fields = _anchor(repos, "v2.0.0", commit)
    assert word == "ANCHOR_WRONG_VERSION"
    assert fields["found"] == "1.9.0"


def test_anchor_with_no_package_metadata_is_version_unknown(tmp_path):
    repos = make_repos(tmp_path)
    commit = repos.commit(repos.work, "notes.txt", "nothing here\n")
    word, fields = _anchor(repos, "v2.0.0", commit)
    assert word == "ANCHOR_VERSION_UNKNOWN"
    assert fields["commit"] == commit


@pytest.mark.parametrize(
    "name,text",
    [
        ("package.json", json.dumps({"name": "x", "version": "2.0.0"})),
        ("Cargo.toml", '[package]\nname = "x"\nversion = "2.0.0"\n'),
        ("pyproject.toml", _pyproject("2.0.0")),
    ],
)
def test_anchor_reads_the_version_of_each_packaging_manifest(tmp_path, name, text):
    repos = make_repos(tmp_path)
    commit = repos.commit(repos.work, name, text)
    word, fields = _anchor(repos, "v2.0.0", commit)
    assert (word, fields["version"]) == ("ANCHOR_OK", "2.0.0")
    wrong = repos.commit(repos.work, name, text.replace("2.0.0", "1.0.0"))
    word, fields = _anchor(repos, "v2.0.0", wrong)
    assert (word, fields["found"]) == ("ANCHOR_WRONG_VERSION", "1.0.0")


def test_anchor_without_arguments_is_a_usage_error(tmp_path):
    """Regression guard: an unknown subcommand already exits 2; this keeps `anchor` at 2 too."""
    repos = make_repos(tmp_path)
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "anchor"],
        cwd=repos.work,
        env=env(),
        text=True,
        capture_output=True,
    )
    assert result.returncode == 2


def test_anchor_writes_nothing_but_the_tracking_ref(tmp_path):
    repos = make_repos(tmp_path)
    commit = repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
    before_tags = git(repos.work, "tag", "--list")
    before_status = git(repos.work, "status", "--porcelain")
    _anchor(repos, "v2.0.0", commit)
    assert git(repos.work, "tag", "--list") == before_tags
    assert git(repos.work, "status", "--porcelain") == before_status
    assert git(repos.work, "rev-parse", "HEAD") == commit


# --- baseline: the stored anchor of the chosen manifest (case 3) -----------------------------------


def _baseline(repos, version):
    sub, word, fields, code = run_resolve(repos.work, "baseline", version)
    assert sub == "baseline" and code == 0
    return word, fields


def test_baseline_prints_the_stored_anchor_and_that_its_object_exists(tmp_path):
    repos = make_repos(tmp_path)
    commit = git(repos.work, "rev-parse", "HEAD")
    _manifest(repos, "v1.0.0", anchor_commit=commit)
    word, fields = _baseline(repos, "v2.0.0")
    assert word == "FOUND"
    assert fields["tag"] == "v1.0.0"
    assert fields["anchor_commit"] == commit
    assert fields["anchor_check"] == "OBJECT_OK"


def test_baseline_says_when_the_stored_anchor_object_is_missing(tmp_path):
    repos = make_repos(tmp_path)
    _manifest(repos, "v1.0.0", anchor_commit=SHA_A)
    word, fields = _baseline(repos, "v2.0.0")
    assert word == "FOUND"
    assert fields["anchor_commit"] == SHA_A
    assert fields["anchor_check"] == "OBJECT_MISSING"


def test_baseline_of_a_manifest_without_an_anchor_prints_neither_key(tmp_path):
    """Regression guard for the tag fallback: the 6.4.0 and 6.4.1 manifests hold no anchor."""
    repos = make_repos(tmp_path)
    _manifest(repos, "v1.0.0")
    word, fields = _baseline(repos, "v2.0.0")
    assert word == "FOUND"
    assert fields["tag"] == "v1.0.0"
    assert "anchor_commit" not in fields
    assert "anchor_check" not in fields


def test_baseline_ignores_a_stored_anchor_that_is_not_40_hex(tmp_path):
    """Regression guard: holds on today's script too, and must keep holding with the new keys."""
    repos = make_repos(tmp_path)
    _manifest(repos, "v1.0.0", anchor_commit="not-a-commit")
    word, fields = _baseline(repos, "v2.0.0")
    assert word == "FOUND"
    assert "anchor_commit" not in fields


# --- stub: the anchor fields and the carry rule (case 4) -------------------------------------------

MANIFEST = "post-release-manifest.json"
REPORT = "post-release-report.md"
SHA_B = "b" * 40


def _stub(repos, version, rel, *extra):
    args = ("stub", version, "--dir", rel, "--templates", str(TEMPLATES), *extra)
    sub, word, fields, code = run_resolve(repos.work, *args)
    assert sub == "stub" and code == 0
    return word, fields


def _finish(repos, version, rel, lineage="passed"):
    args = ("finish", version, "--dir", rel, "--lineage", lineage)
    sub, word, fields, code = run_resolve(repos.work, *args)
    assert sub == "finish" and code == 0
    return word, fields


def _load(repos, rel, name=MANIFEST):
    return json.loads((repos.work / rel / name).read_text(encoding="utf-8"))


def test_stub_with_an_anchor_writes_the_three_keys_before_any_tag_exists(tmp_path):
    repos = make_repos(tmp_path)
    assert git(repos.work, "tag", "--list") == ""
    word, fields = _stub(repos, "v2.0.0", "out", "--anchor", SHA_A, "--since", SHA_B)
    assert word == "CREATED" and fields["mode"] == "fresh"
    data = _load(repos, "out")
    assert data["anchor_kind"] == "commit"
    assert data["anchor_commit"] == SHA_A
    assert data["since"] == SHA_B
    assert data["version"] == data["tag"] == "v2.0.0"
    assert data["status"] == "incomplete"
    e2e = data["workstreams"]["C_install_deploy"]["e2e"]
    assert e2e["ran"] is False and e2e["result"] == "not-applicable"
    assert "release testing" in e2e["note"]


def test_stub_without_an_anchor_is_the_tag_route(tmp_path):
    repos = make_repos(tmp_path)
    _stub(repos, "v2.0.0", "out")
    data = _load(repos, "out")
    assert data["anchor_kind"] == "tag"
    assert data["anchor_commit"] is None and data["since"] is None
    assert data["workstreams"]["C_install_deploy"]["e2e"]["note"] is None


def test_stub_takes_a_starting_commit_without_an_anchor(tmp_path):
    repos = make_repos(tmp_path)
    _stub(repos, "v2.0.0", "out", "--since", SHA_B)
    data = _load(repos, "out")
    assert data["anchor_kind"] == "tag" and data["since"] == SHA_B


def test_the_tag_route_stub_beside_a_finished_manifest_carries_its_anchor(tmp_path):
    repos = make_repos(tmp_path)
    rel = "docs/testing/v2.0.0"
    _manifest(repos, "v2.0.0", anchor_commit=SHA_A)
    (repos.work / rel / REPORT).write_text(
        "Status: complete\n\nold\n", encoding="utf-8"
    )
    word, fields = _stub(repos, "v2.0.0", rel)
    assert word == "CREATED" and fields["mode"] == "beside"
    assert _load(repos, rel, MANIFEST + ".new")["anchor_commit"] == SHA_A
    # the finished pair beside it is untouched
    assert _load(repos, rel)["anchor_commit"] == SHA_A


def test_the_anchor_report_names_the_exact_commit_and_what_needs_the_tag(tmp_path):
    repos = make_repos(tmp_path)
    _stub(repos, "v2.0.0", "out", "--anchor", SHA_A)
    report = (repos.work / "out" / REPORT).read_text(encoding="utf-8")
    body = report.split("-->", 1)[1]
    assert f"`v2.0.0` at `{SHA_A}`" in body
    assert "untagged" in body
    assert "Needs the tag:" in body
    assert "<anchor_commit>" not in body


@pytest.mark.parametrize(
    "extra",
    [
        ("--bogus", "x"),
        ("--anchor",),
        ("--anchor", SHA_A, "--anchor", SHA_B),
        ("--since",),
    ],
)
def test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat(
    tmp_path, extra
):
    """Regression guard for the strict parser: the optional flags must not loosen it."""
    repos = make_repos(tmp_path)
    result = subprocess.run(
        [
            sys.executable,
            str(SCRIPT),
            "stub",
            "v2.0.0",
            "--dir",
            "out",
            "--templates",
            str(TEMPLATES),
            *extra,
        ],
        cwd=repos.work,
        env=env(),
        text=True,
        capture_output=True,
    )
    assert result.returncode == 2
    assert not (repos.work / "out").exists()


# --- finish: the anchor refusals and the anchored finish (case 5) ----------------------------------


def test_finish_refuses_a_tag_route_pair_that_dropped_the_stored_anchor(tmp_path):
    repos = make_repos(tmp_path)
    rel = "docs/testing/v2.0.0"
    _manifest(repos, "v2.0.0", anchor_commit=SHA_A)
    (repos.work / rel / REPORT).write_text(
        "Status: complete\n\nold\n", encoding="utf-8"
    )
    _stub(repos, "v2.0.0", rel)
    new = _load(repos, rel, MANIFEST + ".new")
    new["anchor_commit"] = None
    (repos.work / rel / (MANIFEST + ".new")).write_text(
        json.dumps(new), encoding="utf-8"
    )
    word, fields = _finish(repos, "v2.0.0", rel)
    assert word == "REFUSED" and fields["reason"] == "manifest-anchor-dropped"
    assert _load(repos, rel, MANIFEST + ".new")["status"] == "incomplete"
    assert (
        _load(repos, rel)["anchor_commit"] == SHA_A
    )  # the old pair is still the finished one


def test_finish_refuses_a_tag_route_pair_that_replaced_the_stored_anchor(tmp_path):
    repos = make_repos(tmp_path)
    rel = "docs/testing/v2.0.0"
    _manifest(repos, "v2.0.0", anchor_commit=SHA_A)
    (repos.work / rel / REPORT).write_text(
        "Status: complete\n\nold\n", encoding="utf-8"
    )
    _stub(repos, "v2.0.0", rel)
    new = _load(repos, rel, MANIFEST + ".new")
    new["anchor_commit"] = (
        SHA_B  # for example the tagged commit instead of the stored anchor
    )
    (repos.work / rel / (MANIFEST + ".new")).write_text(
        json.dumps(new), encoding="utf-8"
    )
    word, fields = _finish(repos, "v2.0.0", rel)
    assert word == "REFUSED" and fields["reason"] == "manifest-anchor-dropped"
    assert _load(repos, rel)["anchor_commit"] == SHA_A


def test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own(tmp_path):
    """The carry rule is for the tag route: an anchored rerun stores its own new anchor."""
    repos = make_repos(tmp_path)
    rel = "docs/testing/v2.0.0"
    _manifest(repos, "v2.0.0", anchor_commit=SHA_A)
    (repos.work / rel / REPORT).write_text(
        "Status: complete\n\nold\n", encoding="utf-8"
    )
    _stub(repos, "v2.0.0", rel, "--anchor", SHA_B)
    word, fields = _finish(repos, "v2.0.0", rel)
    assert word == "DONE" and fields["mode"] == "beside"
    assert _load(repos, rel)["anchor_commit"] == SHA_B


def test_finish_keeps_the_carried_anchor_of_a_repair_run(tmp_path):
    repos = make_repos(tmp_path)
    rel = "docs/testing/v2.0.0"
    _manifest(repos, "v2.0.0", anchor_commit=SHA_A)
    (repos.work / rel / REPORT).write_text(
        "Status: complete\n\nold\n", encoding="utf-8"
    )
    _stub(repos, "v2.0.0", rel)
    word, fields = _finish(repos, "v2.0.0", rel)
    assert word == "DONE" and fields["mode"] == "beside"
    data = _load(repos, rel)
    assert data["status"] == "complete" and data["anchor_commit"] == SHA_A


@pytest.mark.parametrize("bad", ["abc123", "Z" * 40, SHA_A[:-1], SHA_A + "a"])
def test_finish_refuses_an_anchor_route_anchor_that_is_not_40_hex(tmp_path, bad):
    repos = make_repos(tmp_path)
    _stub(repos, "v2.0.0", "out", "--anchor", bad)
    word, fields = _finish(repos, "v2.0.0", "out")
    assert word == "REFUSED" and fields["reason"] == "manifest-anchor-invalid"
    assert _load(repos, "out")["status"] == "incomplete"
    first_line = (repos.work / "out" / REPORT).read_text().splitlines()[0]
    assert first_line == "Status: incomplete"


def test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes(tmp_path):
    repos = make_repos(tmp_path)
    _stub(repos, "v2.0.0", "out", "--anchor", SHA_A)
    word, fields = _finish(repos, "v2.0.0", "out", "unverified")
    assert word == "DONE" and fields["mode"] == "inplace"
    data = _load(repos, "out")
    assert data["status"] == "complete" and data["lineage"] == "unverified"
    assert data["anchor_commit"] == SHA_A and data["tag"] == "v2.0.0"
    # and it is the baseline of the next release, with its stored anchor
    sub, word, fields, code = run_resolve(
        repos.work, "baseline", "v2.1.0", "--output", "out"
    )
    assert word == "FOUND" and fields["anchor_commit"] == SHA_A


# --- drift: what reached the head after the docs commit (case 6) -----------------------------------

DRIFT_MANIFEST = "docs/testing/v2.0.0/post-release-manifest.json"


def _commit_all(repos, message):
    git(repos.work, "add", "-A")
    git(repos.work, "commit", "-q", "-m", message)
    return git(repos.work, "rev-parse", "HEAD")


def _write(repos, rel, text="x\n"):
    path = repos.work / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _drift_repo(tmp_path):
    """prep commit (the anchor), then a docs commit that adds the manifest and the docs it wrote."""
    repos = make_repos(tmp_path)
    prep = repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
    _write(repos, "docs/guide.md", "guide\n")
    _write(repos, "docs/install.sh", "#!/bin/sh\n")
    _write(repos, "src/app.py", "x = 1\n")
    _write(repos, "docs/old.md", "old\n")
    manifest = {"version": "v2.0.0", "tag": "v2.0.0", "anchor_commit": prep}
    _write(repos, DRIFT_MANIFEST, json.dumps(manifest))
    _write(repos, "docs/testing/v2.0.0/post-release-report.md", "Status: complete\n")
    docs = _commit_all(repos, "docs(release): sync the docs of 2.0.0")
    return repos, prep, docs


def _drift(repos, head="HEAD", manifest=DRIFT_MANIFEST):
    lines, code = run_resolve_lines(
        repos.work, "drift", "--manifest", manifest, "--head", head
    )
    assert code == 0, lines
    summary = shlex.split(lines[0])
    assert summary[:2] == ["RESOLVE", "drift"], lines[0]
    fields = dict(p.split("=", 1) for p in summary[3:] if "=" in p)
    paths = [shlex.split(ln)[3:] for ln in lines[1:]]
    return summary[2], fields, paths


def test_drift_lists_what_reached_the_head_after_the_docs_commit_grouped(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    _write(repos, "docs/guide.md", "guide, fixed\n")
    _write(repos, "docs/install.sh", "#!/bin/sh\necho fixed\n")
    _write(repos, "src/app.py", "x = 2\n")
    head = _commit_all(repos, "fix: three files")
    word, fields, paths = _drift(repos)
    assert word == "DRIFT_OK" and fields["manifest"] == "present"
    assert (fields["anchor"], fields["docs_commit"], fields["head"]) == (
        prep,
        docs,
        head,
    )
    assert sorted(paths) == [
        ["M", "code", "src/app.py"],
        ["M", "docs", "docs/guide.md"],
        ["M", "install", "docs/install.sh"],
    ]
    counts = {k: int(fields[k]) for k in ("changed", "code", "install", "docs")}
    assert counts == {"changed": 3, "code": 1, "install": 1, "docs": 1}
    # the docs commit's own files are not in the list
    assert not [p for p in paths if p[-1].startswith("docs/testing/v2.0.0/")]


def test_drift_lists_nothing_for_a_changed_dev_file(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    _write(repos, ".dev/issues/9/notes.md", "working record\n")
    _write(repos, "src/app.py", "x = 2\n")
    _commit_all(repos, "fix: one real file and one working record")
    word, fields, paths = _drift(repos)
    assert word == "DRIFT_OK" and fields["changed"] == "1"
    assert paths == [["M", "code", "src/app.py"]]


def test_drift_with_nothing_after_the_docs_commit_is_ok_with_zero_paths(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    word, fields, paths = _drift(repos)
    assert word == "DRIFT_OK" and fields["changed"] == "0" and paths == []
    assert fields["docs_commit"] == docs


def _unknown(repos, **kwargs):
    word, fields, paths = _drift(repos, **kwargs)
    assert word == "DRIFT_UNKNOWN" and paths == []
    return fields


def test_drift_says_unknown_when_a_later_commit_removed_the_manifest(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    git(repos.work, "rm", "-q", DRIFT_MANIFEST)
    git(repos.work, "commit", "-q", "-m", "fix: drop it")
    fields = _unknown(repos)
    assert fields["manifest"] == "missing" and fields["reason"] == "manifest-missing"


def test_drift_says_unknown_for_a_manifest_that_is_not_json(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    _write(repos, DRIFT_MANIFEST, "{ broken")
    _commit_all(repos, "fix: break it")
    fields = _unknown(repos)
    assert fields["manifest"] == "invalid" and fields["reason"] == "manifest-invalid"


def test_drift_says_unknown_for_a_manifest_that_stores_no_anchor(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    _write(repos, DRIFT_MANIFEST, json.dumps({"version": "v2.0.0", "tag": "v2.0.0"}))
    _commit_all(repos, "fix: old style manifest")
    assert _unknown(repos)["reason"] == "no-anchor"


def test_drift_says_unknown_when_no_commit_added_the_manifest(tmp_path):
    repos = make_repos(tmp_path)
    prep = repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
    git(repos.work, "checkout", "-q", "-b", "side")
    repos.commit(repos.work, "side.txt")
    git(repos.work, "checkout", "-q", "-")
    # the manifest only arrives inside a merge commit, which the search skips
    git(repos.work, "merge", "-q", "--no-ff", "--no-commit", "side")
    manifest = {"version": "v2.0.0", "tag": "v2.0.0", "anchor_commit": prep}
    _write(repos, DRIFT_MANIFEST, json.dumps(manifest))
    git(repos.work, "add", "-A")
    git(repos.work, "commit", "-q", "-m", "merge with the manifest")
    assert _unknown(repos)["reason"] == "no-docs-commit"


def test_drift_says_unknown_for_an_anchor_outside_the_history_of_the_head(tmp_path):
    repos = make_repos(tmp_path)
    repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
    git(repos.work, "checkout", "-q", "-b", "side")
    elsewhere = repos.commit(repos.work, "side.txt")
    git(repos.work, "checkout", "-q", "-")
    manifest = {"version": "v2.0.0", "tag": "v2.0.0", "anchor_commit": elsewhere}
    _write(repos, DRIFT_MANIFEST, json.dumps(manifest))
    _commit_all(repos, "docs commit with a foreign anchor")
    assert _unknown(repos)["reason"] == "unrelated-history"


def test_drift_says_unknown_for_a_head_that_is_not_a_commit(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    assert _unknown(repos, head="no-such-ref")["reason"] == "head-unreadable"


def test_drift_keeps_renames_and_deletions(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    git(repos.work, "mv", "docs/guide.md", "docs/handbook.md")
    git(repos.work, "rm", "-q", "docs/old.md")
    _commit_all(repos, "fix: move and drop")
    word, fields, paths = _drift(repos)
    assert word == "DRIFT_OK"
    assert ["R", "docs", "docs/guide.md", "docs/handbook.md"] in paths
    assert ["D", "docs", "docs/old.md"] in paths
    assert (fields["changed"], fields["renamed"], fields["deleted"]) == ("2", "1", "1")


def test_drift_prints_every_path_of_a_long_list(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    for i in range(75):
        _write(repos, f"src/mod{i}.py", f"v = {i}\n")
    _commit_all(repos, "fix: many files")
    word, fields, paths = _drift(repos)
    assert fields["changed"] == "75" and len(paths) == 75
    assert fields["code"] == "75"


def test_drift_groups_in_the_order_that_never_hides_an_executable_under_docs(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    expected = {
        "docs/run.sh": "install",
        "install.py": "install",
        "Makefile": "install",
        "deploy/up.yaml": "install",
        "migrations/001.sql": "install",
        ".github/workflows/ci.yml": "workflows",
        "docs/testing/v2.0.0/post-release-report.md": "record",
        "docs/testing/v2.0.0/audit.log": "record",
        "README.md": "docs",
        "docs/page.txt": "docs",
        "src/lib.py": "code",
    }
    for rel in expected:
        _write(repos, rel, "changed\n")
    _commit_all(repos, "fix: one of each kind")
    word, fields, paths = _drift(repos)
    assert {p[-1]: p[1] for p in paths} == expected


def test_drift_reports_a_manifest_that_a_later_commit_edited_as_changed(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    manifest = {"version": "v2.0.0", "tag": "v2.0.0", "anchor_commit": prep, "x": 1}
    _write(repos, DRIFT_MANIFEST, json.dumps(manifest))
    _commit_all(repos, "fix: edit the manifest")
    word, fields, paths = _drift(repos)
    assert word == "DRIFT_OK" and fields["manifest"] == "changed"
    assert ["M", "record", DRIFT_MANIFEST] in paths


def test_drift_takes_the_manifest_as_a_dot_slash_or_an_absolute_path(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    for value in ("./" + DRIFT_MANIFEST, str(repos.work / DRIFT_MANIFEST)):
        word, fields, paths = _drift(repos, manifest=value)
        assert word == "DRIFT_OK" and fields["docs_commit"] == docs


def test_drift_says_unknown_for_a_manifest_path_outside_the_repository(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    for value in ("../outside.json", str(tmp_path / "outside.json")):
        assert _unknown(repos, manifest=value)["reason"] == "manifest-missing"


def test_drift_writes_nothing(tmp_path):
    repos, prep, docs = _drift_repo(tmp_path)
    _write(repos, "src/app.py", "x = 3\n")
    _commit_all(repos, "fix: one file")
    _write(repos, "untracked.txt", "left alone\n")
    before = (snapshot(repos.work), git(repos.work, "status", "--porcelain"))
    word, fields, paths = _drift(repos)
    assert word == "DRIFT_OK" and len(paths) == 1
    assert (snapshot(repos.work), git(repos.work, "status", "--porcelain")) == before
    assert (repos.work / "untracked.txt").read_text() == "left alone\n"


@pytest.mark.parametrize(
    "args",
    [
        ("drift",),
        ("drift", "--manifest", DRIFT_MANIFEST),
        ("drift", "--head", "HEAD"),
        ("drift", "--manifest", DRIFT_MANIFEST, "--head", "HEAD", "--anchor", SHA_A),
        ("drift", "--manifest", DRIFT_MANIFEST, "--manifest", DRIFT_MANIFEST),
        ("drift", "--manifest", DRIFT_MANIFEST, "--head", "HEAD", "stray"),
    ],
)
def test_drift_with_a_wrong_argument_list_is_a_usage_error(tmp_path, args):
    """Regression guard: an unknown subcommand already exits 2, and `drift` must keep it."""
    repos = make_repos(tmp_path)
    lines, code = run_resolve_lines(repos.work, *args)
    assert code == 2 and lines == []
