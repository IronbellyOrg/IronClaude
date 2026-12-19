"""propose: the fifteen refusal tokens, the order of reads and the resume words."""

import subprocess

import pytest

from tests.release_prep.conftest import DEV, REL, ROOT, rp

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
    "git_failed",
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


def _git_failed(w):
    w.fail["status"] = 128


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
    "git_failed": ("6.2.0", _git_failed),
}


def test_the_table_covers_all_fifteen_tokens():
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


# Each failed git read: (the read that fails, its exit code, the words the next text must hold).
FAILED_READS = {
    "fetch": ("fetch", 128, "git fetch"),
    "rev-parse": ("rev-parse", 128, "git rev-parse"),
    "status": ("status", 128, "git status"),
    "ancestry-back": ("merge-base-back", 128, "ancestry read"),
    "ancestry-tip": ("merge-base-tip", 128, "ancestry read"),
}


@pytest.mark.parametrize("name", sorted(FAILED_READS))
def test_a_failed_git_read_is_a_stop_not_a_clean_result(name, world, call):
    key, exit_code, words = FAILED_READS[name]
    world.fail[key] = exit_code
    code, last, _ = call("propose", "6.2.0")
    assert code == 1
    assert last.startswith("RELEASE_PREP REFUSED ")
    assert " token=git_failed " in last
    assert words in last.split(" next: ", 1)[1]
    for other in (
        "PROPOSED",
        "PREP_IN_PROGRESS",
        "not_merged_back",
        "not_from_development",
    ):
        assert other not in last


def test_a_failed_fetch_also_stops_check(world, call):
    world.fail["fetch"] = 1
    code, last, _ = call("check", "6.2.0")
    assert code == 1 and " token=git_failed " in last and "git fetch" in last


@pytest.mark.parametrize("key", ["merge-base-back", "merge-base-tip"])
def test_an_ancestry_exit_of_one_still_means_not_an_ancestor(key, world, call):
    world.fail[key] = 1
    token = "not_merged_back" if key == "merge-base-back" else "not_from_development"
    _, last, _ = call("propose", "6.2.0")
    assert f" token={token} " in last


def test_clean_tree_proposes_the_version(world, call):
    code, last, _ = call("propose", "6.2.0")
    assert code == 0
    assert last.startswith("RELEASE_PREP PROPOSED version=6.2.0 base=" + DEV)


def test_tag_sort_release_tags_sort_by_number_and_ignore_other_names():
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


def test_order_of_reads_merged_pr_is_found_before_the_tree_is_tested(world, call):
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


@pytest.mark.parametrize(
    "line",
    [
        "A  .dev/tasks/x/y.md",
        "M  .dev/tasks/x/progress.md",
        " M .dev/tasks/x/progress.md",
        "?? .dev/tasks/x/",
        "R  .dev/tasks/a/y.md -> .dev/tasks/b/y.md",
    ],
)
def test_a_task_file_in_any_state_is_not_dirty(line, world, call):
    # The repository rule is that task packages are always staged.
    world.status = line + "\n"
    code, last, _ = call("propose", "6.2.0")
    assert code == 0 and "PROPOSED" in last and "token=dirty" not in last


@pytest.mark.parametrize("line", ["A  .dev/tasksx/y.md", "A  .dev/other/y.md"])
def test_only_the_tasks_folder_is_let_through_when_staged(line, world, call):
    world.status = line + "\n"
    assert call("propose", "6.2.0")[1].count("token=dirty") == 1


def test_a_task_file_moved_to_a_path_outside_the_tasks_folder_is_dirty(world, call):
    world.status = "R  .dev/tasks/a/y.md -> docs/y.md\n"
    last = call("propose", "6.2.0")[1]
    assert "token=dirty" in last and "docs/y.md" in last


def test_prep_paths_and_a_notes_file_are_not_dirty(world, call):
    world.status = " M pyproject.toml\n M CHANGELOG.md\n?? docs/releases/v6.2.0.md\n"
    assert "PROPOSED" in call("propose", "6.2.0")[1]


def test_a_staged_notes_file_of_another_version_is_dirty(world, call):
    world.status = "A  docs/releases/v9.9.9.md\n"
    code, last, _ = call("propose", "6.2.0")
    assert code == 1
    assert " token=dirty " in last and "docs/releases/v9.9.9.md" in last


def test_no_notes_file_is_accepted_when_no_version_is_typed(world, call):
    world.status = "?? docs/releases/v6.2.0.md\n"
    last = call("propose")[1]
    assert " token=dirty " in last and "docs/releases/v6.2.0.md" in last


def _committed(w, version="6.2.0", notes=True):
    """HEAD already holds the prep commit: the version, the section and the notes page."""
    head = {
        "pyproject.toml": f'version = "{version}"\n',
        "CHANGELOG.md": f"## [Unreleased]\n\n## [{version}] - x\n- an entry\n",
    }
    w.working = dict(head)
    if notes:
        head[f"docs/releases/v{version}.md"] = "notes\n"
    w.at_ref["HEAD"] = head


def test_state_committed_after_the_first_prep_commit(world, call):
    _committed(world)
    code, last, _ = call("propose", "6.2.0")
    assert code == 0
    assert last.startswith(
        f"RELEASE_PREP PREP_IN_PROGRESS version=6.2.0 base={DEV} state=committed next: "
    )


def test_state_committed_ignores_staged_task_files(world, call):
    _committed(world)
    world.status = "A  .dev/tasks/x/y.md\n?? .dev/issues/9/\n"
    assert " state=committed " in call("propose", "6.2.0")[1]


@pytest.mark.parametrize(
    "status",
    [" M CHANGELOG.md\n", "M  pyproject.toml\n", "?? docs/releases/v6.2.0.md\n"],
)
def test_no_state_field_while_prep_edits_are_uncommitted(status, world, call):
    _committed(world)
    world.status = status
    code, last, _ = call("propose", "6.2.0")
    assert code == 0 and "PREP_IN_PROGRESS" in last and "state=" not in last


def test_no_state_field_before_the_commit(world, call):
    world.working["pyproject.toml"] = 'version = "6.2.0"\n'  # first edit, not committed
    last = call("propose", "6.2.0")[1]
    assert "PREP_IN_PROGRESS" in last and "state=" not in last


def test_no_state_field_when_head_lacks_the_notes_page(world, call):
    _committed(world, notes=False)
    last = call("propose", "6.2.0")[1]
    assert "PREP_IN_PROGRESS" in last and "state=" not in last


def test_no_state_field_when_head_holds_another_version(world, call):
    _committed(world, version="6.3.0")
    world.working["pyproject.toml"] = 'version = "6.2.0"\n'
    last = call("propose", "6.2.0")[1]
    assert "PREP_IN_PROGRESS" in last and "state=" not in last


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


def test_propose_readonly_no_version_picks_one_by_the_rule_and_prints_why(world, call):
    world.shipped["v6.1.0"] = ({"tdd"}, set(), set())  # a command users type is gone
    code, last, out = call("propose")
    assert code == 0
    assert "proposed 7.0.0 (part X): removed commands tdd" in out
    assert last.startswith("RELEASE_PREP PROPOSED version=7.0.0 base=" + DEV)


def test_an_unlabelled_heading_is_named_and_no_version_is_picked(world, call):
    world.at_ref[f"origin/{DEV}"]["CHANGELOG.md"] = (
        "## [Unreleased]\n### Added: x\n- y\n## [6.1.0] - x\n"
    )
    code, last, out = call("propose")
    assert code == 1 and " token=unlabelled_heading " in last
    assert "### Added: x" in out and "proposed" not in out and "version=" not in last


@pytest.mark.parametrize(
    ("newest", "then", "now", "heads", "expect"),
    [
        ((6, 1, 0), ({"a"}, set(), set()), (set(),) * 3, [], ("7.0.0", "X")),
        ((6, 1, 0), (set(), set(), {"a"}), (set(),) * 3, [], ("6.2.0", "Y")),
        ((6, 1, 0), (set(),) * 3, (set(),) * 3, ["### Fixed: a"], ("6.1.1", "Z")),
        # no roll over: a minor part after 6.9.0 is 6.10.0
        ((6, 9, 0), (set(),) * 3, (set(),) * 3, ["### New: a"], ("6.10.0", "Y")),
        # the cutoff: 19 headings that are not Fixed give Y, 20 give X
        ((6, 1, 0), (set(),) * 3, (set(),) * 3, ["### New: a"] * 19, ("6.2.0", "Y")),
        ((6, 1, 0), (set(),) * 3, (set(),) * 3, ["### New: a"] * 20, ("7.0.0", "X")),
    ],
)
def test_pick_raises_the_part_the_rule_gives(newest, then, now, heads, expect):
    assert rp._pick(newest, then, now, heads)[:2] == expect


# (release, the release before it, the ref of the release, the part the rule gives, a reason).
# Past headings carry no labels, so a heading counts unless it starts with Fixed. The rule differs
# from what shipped for 6.1.0 (shipped as a minor), 6.4.0 (shipped as a minor) and 6.4.1 (shipped
# as a patch). 6.5.0 is read at its prep commit because its tag is not made yet; 5.0.0 follows v3.9
# because there is no tag for 4.3.5.
REPLAY = [
    ("5.0.0", "v3.9", "v5.0.0", "X", "1 Breaking heading"),
    ("6.0.0", "v5.0.0", "v6.0.0", "X", "removed commands"),
    ("6.1.0", "v6.0.0", "v6.1.0", "X", "removed commands tdd"),
    ("6.4.0", "v6.1.0", "v6.4.0", "X", "3 Breaking heading"),
    ("6.4.1", "v6.4.0", "v6.4.1", "Y", "added commands handoff"),
    (
        "6.5.0",
        "v6.4.1",
        "52558486afbb39c5121f05ac8253f997058fe8a2",
        "Y",
        "added commands iteration-clickup",
    ),
]


@pytest.mark.parametrize(("version", "before", "ref", "part", "reason"), REPLAY)
def test_the_rule_replayed_on_past_releases(
    version, before, ref, part, reason, monkeypatch
):
    monkeypatch.chdir(ROOT)
    for name in (before, ref):
        if subprocess.run(["git", "cat-file", "-e", name]).returncode:
            pytest.skip(f"{name} is not present (shallow clone or no tags fetched)")
    heads = rp._heads(rp._show(ref, "CHANGELOG.md"), version)
    got = rp._pick((0, 0, 0), rp._shipped(before), rp._shipped(ref), heads)
    assert got[1] == part and reason in got[2]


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


def _wrong_base(world, number, state):
    world.pr(number, "6.2.0", state)
    world.prs[-1]["baseRefName"] = "some-feature"


def test_an_open_prep_pr_into_another_base_never_gets_the_merge_line(world, call):
    _wrong_base(world, 6, "OPEN")
    code, last, _ = call("propose", "6.2.0")
    assert code == 1 and " token=open_prep_pr " in last
    assert "PREP_PR_OPEN" not in last and "merge PR 6 in GitHub" not in last
    text = last.split(" next: ", 1)[1]
    assert "some-feature" in text and DEV in text


@pytest.mark.parametrize("state", ["OPEN", "MERGED"])
def test_a_pr_named_by_pr_into_another_base_is_refused(state, world, call):
    _wrong_base(world, 6, state)
    code, last, _ = call("propose", "6.2.0", "--pr", "6")
    assert code == 1 and " token=open_prep_pr " in last
    assert "PREP_PR_" not in last
    text = last.split(" next: ", 1)[1]
    assert "some-feature" in text and DEV in text


def test_a_pr_named_by_pr_into_the_development_base_still_passes(world, call):
    world.pr(6, "6.2.0", "OPEN")
    assert "PREP_PR_OPEN" in call("propose", "6.2.0", "--pr", "6")[1]


def test_a_pr_merged_into_another_branch_is_not_landed_prep(world, call):
    world.pr(5, "6.2.0", "MERGED")
    world.prs[0]["baseRefName"] = "some-feature"
    _, last, _ = call("propose", "6.2.0")
    assert "PREP_PR_MERGED" not in last


PENDING = "## [Unreleased]\n\n## [6.2.0] - x\n- a\n## [6.1.0]\n"


def _pending_release(world):
    """The development branch holds an untagged 6.2.0 heading: the prep PR has merged."""
    world.at_ref[f"origin/{DEV}"]["CHANGELOG.md"] = PENDING


@pytest.mark.parametrize("head", ["work-branch", DEV])
def test_a_no_version_rerun_after_the_merge_names_the_version_and_the_pr(
    head, world, call
):
    # from the development branch itself, the role_branch refusal must not come first
    _pending_release(world)
    world.pr(5, "6.2.0", "MERGED")
    world.head = head
    code, last, _ = call("propose")
    assert code == 0
    assert last.startswith(
        "RELEASE_PREP PREP_PR_MERGED version=6.2.0 base=" + DEV + " pr=5"
    )
    assert "PR 5 is merged" in last.split(" next: ", 1)[1]
    names = [c[1] for c in world.calls]
    assert (
        "status" not in names and "rev-parse" not in names
    )  # the tree was never tested


def test_a_no_version_rerun_with_the_prep_pr_still_open_prints_pr_open(world, call):
    _pending_release(world)
    world.pr(6, "6.2.0", "OPEN")
    code, last, _ = call("propose")
    assert code == 0
    assert last.startswith(
        "RELEASE_PREP PREP_PR_OPEN version=6.2.0 base=" + DEV + " pr=6"
    )


def test_a_no_version_rerun_without_a_merged_pr_keeps_release_pending(world, call):
    _pending_release(world)
    code, last, _ = call("propose")
    assert code == 1 and " token=release_pending " in last
    text = last.split(" next: ", 1)[1]
    assert "/sc:release-prep 6.2.0" in text and "--commit" in text
    assert text.index("/sc:release-prep 6.2.0") < text.index("/sc:release-testing")


def test_a_tagged_newest_heading_starts_no_pr_lookup_for_a_no_version_run(world, call):
    code, last, _ = call(
        "propose"
    )  # the development changelog's newest heading is 6.1.0
    assert code == 0 and "PROPOSED" in last
    assert not [c for c in world.calls if c[:3] == ["gh", "pr", "view"]]


ARCHIVE_ONLY = "a\trefs/tags/archive/pr-682-issue-pipeline-removal\nb\trefs/tags/v3.9\n"


def test_a_list_of_only_archive_tags_holds_no_release_tag(world):
    world.tag_text = ARCHIVE_ONLY
    assert rp._tags() is None


@pytest.mark.parametrize("argv", [("propose",), ("propose", "6.2.0")])
def test_an_archive_only_tag_list_is_refused_not_proposed(argv, world, call):
    world.tag_text = ARCHIVE_ONLY
    code, last, out = call(*argv)
    assert code == 1 and " token=tag_list_failed " in last
    assert "0.0.0" not in out and "PROPOSED" not in last
