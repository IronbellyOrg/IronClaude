"""propose: the fourteen refusal tokens, the order of reads and the resume words."""

import pytest

from tests.release_prep.conftest import DEV, REL, rp

REFUSAL_TOKENS = (
    "no_role",
    "origin",
    "bad_version",
    "not_above",
    "tag_exists",
    "tag_list_failed",
    "open_prep_pr",
    "gh_failed",
    "role_branch",
    "not_merged_back",
    "release_pending",
    "dirty",
    "not_from_development",
    "no_entries",
)


def _no_role(w):
    w.roles = None


def _origin(w):
    w.origin = "https://github.com/SuperClaude-Org/SuperClaude_Framework"


def _tag_list_failed(w):
    w.tag_text = None


def _open_other(w):
    w.pr(9, "6.3.0", "OPEN")


def _gh_failed(w):
    w.gh_fails = True


def _role_branch(w):
    w.head = DEV


def _not_merged_back(w):
    w.merged_back = False


def _release_pending(w):
    w.at_ref[f"origin/{DEV}"]["CHANGELOG.md"] = (
        "## [Unreleased]\n\n## [6.1.1] - x\n- a\n## [6.1.0]\n"
    )


def _dirty(w):
    w.status = " M README.md\n"


def _not_from_dev(w):
    w.has_dev_tip = False


def _no_entries(w):
    w.working["CHANGELOG.md"] = "## [Unreleased]\n\n## [6.1.0] - x\n- old\n"


CASES = {
    "no_role": ("6.2.0", _no_role),
    "origin": ("6.2.0", _origin),
    "bad_version": ("v6.2.0", lambda w: None),
    "not_above": ("6.0.5", lambda w: None),
    "tag_exists": ("6.1.0", lambda w: None),
    "tag_list_failed": ("6.2.0", _tag_list_failed),
    "open_prep_pr": ("6.2.0", _open_other),
    "gh_failed": ("6.2.0", _gh_failed),
    "role_branch": ("6.2.0", _role_branch),
    "not_merged_back": ("6.2.0", _not_merged_back),
    "release_pending": ("6.2.0", _release_pending),
    "dirty": ("6.2.0", _dirty),
    "not_from_development": ("6.2.0", _not_from_dev),
    "no_entries": ("6.2.0", _no_entries),
}


def test_the_table_covers_all_fourteen_tokens():
    assert tuple(CASES) == REFUSAL_TOKENS


@pytest.mark.parametrize("token", REFUSAL_TOKENS)
def test_refusal_token(token, world, call):
    version, mutate = CASES[token]
    mutate(world)
    code, last, _ = call("propose", version)
    assert code == 1
    assert last.startswith("RELEASE_PREP REFUSED ")
    assert f" token={token} " in last
    assert " next: " in last and last.split(" next: ", 1)[1].strip()


def test_clean_tree_proposes_the_version(world, call):
    code, last, _ = call("propose", "6.2.0")
    assert code == 0
    assert last.startswith("RELEASE_PREP PROPOSED version=6.2.0 base=" + DEV)


def test_release_tags_sort_by_number_and_ignore_other_names():
    lines = "\n".join(
        f"x\trefs/tags/{name}"
        for name in (
            "v6.9.0",
            "v6.10.0",
            "v3.9",
            "archive/pr-682-issue-pipeline-removal",
            "v6.1.0",
            "v6.1.0^{}",
        )
    )
    rp_run = rp._run
    rp._run = lambda argv: (0, lines)
    try:
        assert rp._tags() == [(6, 1, 0), (6, 9, 0), (6, 10, 0)]
    finally:
        rp._run = rp_run


def test_merged_pr_is_found_before_the_tree_is_tested(world, call):
    world.pr(5, "6.2.0", "MERGED")
    world.has_dev_tip = False  # after the merge the prep branch is behind development
    code, last, _ = call("propose", "6.2.0")
    assert code == 0
    assert last.startswith(
        "RELEASE_PREP PREP_PR_MERGED version=6.2.0 base=" + DEV + " pr=5"
    )
    names = [c[1] for c in world.calls]
    assert (
        "status" not in names and "merge-base" not in names
    )  # the tree was never tested


def test_open_pr_stops_with_the_merge_instruction(world, call):
    world.pr(6, "6.2.0", "OPEN")
    code, last, _ = call("propose", "6.2.0")
    assert code == 0
    assert "PREP_PR_OPEN" in last and "pr=6" in last
    assert "merge PR 6 in GitHub (the Merge commit button)" in last


def test_two_merged_prs_need_a_pinned_number(world, call):
    world.pr(5, "6.2.0", "MERGED")
    world.pr(8, "6.2.0", "MERGED")
    code, last, _ = call("propose", "6.2.0")
    assert code == 1 and "token=open_prep_pr" in last and "--pr" in last


def test_a_pinned_pr_number_is_read_with_pr_view(world, call):
    world.pr(5, "6.2.0", "MERGED")
    code, last, _ = call("propose", "6.2.0", "--pr", "5")
    assert code == 0 and "PREP_PR_MERGED" in last
    assert any(c[:3] == ["gh", "pr", "view"] for c in world.calls)


def test_role_branch_is_refused_but_a_merged_rerun_works_from_it(world, call):
    world.head = DEV
    code, last, _ = call("propose", "6.2.0")
    assert code == 1 and "token=role_branch" in last
    world.pr(5, "6.2.0", "MERGED")
    code, last, _ = call("propose", "6.2.0")
    assert code == 0 and "PREP_PR_MERGED" in last


def test_a_staging_or_release_branch_is_also_a_role_branch(world, call):
    world.head = REL
    code, last, _ = call("propose", "6.2.0")
    assert code == 1 and "token=role_branch" in last


def test_untracked_work_files_are_not_dirty(world, call):
    world.status = "?? .dev/designs/x/\n?? .dev/issues/1321/\n"
    code, last, _ = call("propose", "6.2.0")
    assert code == 0 and "PROPOSED" in last


def test_an_untracked_file_outside_dev_is_dirty(world, call):
    world.status = "?? scripts/x.py\n"
    assert call("propose", "6.2.0")[1].count("token=dirty") == 1


def test_a_staged_task_file_is_a_tracked_change_and_dirty(world, call):
    world.status = "A  .dev/tasks/x/y.md\n"
    assert "token=dirty" in call("propose", "6.2.0")[1]


def test_prep_paths_and_a_notes_file_are_not_dirty(world, call):
    world.status = " M pyproject.toml\n M CHANGELOG.md\n?? docs/releases/v6.2.0.md\n"
    assert "PROPOSED" in call("propose", "6.2.0")[1]


def test_release_pending_reads_the_development_branch_not_the_working_tree(world, call):
    # a prep in progress puts [6.2.0] in the working tree; that is not a pending release
    world.working["CHANGELOG.md"] = (
        "## [Unreleased]\n\n## [6.2.0] - x\n- a\n## [6.1.0]\n"
    )
    world.working["pyproject.toml"] = 'version = "6.2.0"\n'
    code, last, _ = call("propose", "6.2.0")
    assert code == 0 and "token=release_pending" not in last


def test_prep_in_progress_after_a_first_edit(world, call):
    world.working["pyproject.toml"] = 'version = "6.2.0"\n'
    code, last, _ = call("propose", "6.2.0")
    assert code == 0
    assert last.startswith("RELEASE_PREP PREP_IN_PROGRESS version=6.2.0 base=" + DEV)


def test_a_failed_tag_listing_is_a_stop_not_an_empty_list(world, call):
    world.tag_text = ""
    assert "token=tag_list_failed" in call("propose", "6.2.0")[1]


def test_no_version_prints_facts_and_picks_none(world, call):
    world.working["CHANGELOG.md"] = (
        "## [Unreleased]\n### New: a\n- x\n### Breaking: b\n- y\n## [6.1.0] - x\n### Breaking: old\n"
    )
    code, last, out = call("propose")
    assert code == 0
    assert "current version: 6.1.0" in out and "newest release tag: v6.1.0" in out
    assert (
        "1 Breaking, 1 New, 2 in all" in out
    )  # the Breaking heading of 6.1.0 is not counted
    assert "candidates: 6.1.1 (patch), 6.2.0 (minor), 7.0.0 (major)" in out
    assert last.startswith("RELEASE_PREP PROPOSED base=" + DEV)
    assert last.endswith("run /sc:release-prep X.Y.Z")


def test_pr_flag_without_a_version_is_a_usage_error(world):
    assert rp.main(["propose", "--pr", "5"]) == 2


def _fetches(world):
    return [c for c in world.calls if c[:2] == ["git", "fetch"]]


def test_no_fetch_runs_when_origin_is_the_upstream_project(world, call):
    world.origin = "https://github.com/SuperClaude-Org/SuperClaude_Framework"
    code, last, _ = call("propose")
    assert "REFUSED" in last and "token=origin" in last
    assert _fetches(world) == []


def test_no_fetch_runs_when_the_role_file_is_missing(world, call):
    world.roles = {}
    call("propose")
    assert _fetches(world) == []


def test_the_fetch_runs_once_after_the_checks_pass(world, call):
    call("propose")
    assert _fetches(world) == [["git", "fetch", "origin", "--tags", "--quiet"]]


def test_a_pr_merged_into_another_branch_is_not_landed_prep(world, call):
    world.pr(5, "6.2.0", "MERGED")
    world.prs[0]["baseRefName"] = "some-feature"
    _, last, _ = call("propose", "6.2.0")
    assert "PREP_PR_MERGED" not in last
