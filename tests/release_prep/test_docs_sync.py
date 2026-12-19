"""The docs-update state of scripts/release_prep.py (issue 1374).

`propose` says whether the docs commit of release prep exists (`state=synced`) or not
(`state=committed`), prints the `protect:` line above its last line, accepts the leftovers of an
interrupted docs update when HEAD already holds the prep, and does not refuse a prep branch for
being behind a development tip that changed nothing it owns.

The fake world of conftest.py answers every git read with an empty success. The three reads this
file adds (the first-parent log, the branch point and the changelog diff of development) are
answered by the fixture below. A case that already holds on the script before the change is a
regression guard and says so in its docstring.
"""

import re

import pytest

from tests.release_prep.conftest import DEV, SHA, git_listing, rp
from tests.release_prep.test_check import BASE, FIVE, _legs_in, prep
from tests.release_prep.test_propose import _committed
from tests.release_prep.test_script_rules import SHAPE

SUBJECT = "docs(release): sync the docs of 6.2.0"
PROTECT_LINE = (
    "protect: pyproject.toml,src/superclaude/__init__.py,CHANGELOG.md,"
    "src/superclaude/cli/install_retired_data.py,docs/releases/v6.2.0.md,"
    "src/,tests/,.github/,plugins/,scripts/,docs/testing/release/,.dev/"
)
LOG_READ = ["git", "log", "--first-parent", "--format=%s", f"origin/{DEV}..HEAD"]
BRANCH_POINT = ["git", "merge-base", f"origin/{DEV}", "HEAD"]


@pytest.fixture
def docs_world(world, monkeypatch):
    """The fake world plus the reads the docs-update rules add.

    world.log: the subjects `git log --first-parent` prints between origin/<development> and HEAD.
    world.log_fails / world.branch_point_fails: that read fails.
    world.dev_changed: what the changelog diff of development since the branch point lists.
    world.pr_commits: (sha, subject) pairs `git log --no-merges <merge>^1..<merge>^2` prints.
    world.commit_paths: sha -> the paths `git diff --name-only <sha>^ <sha>` prints.
    world.pr_log_fails / world.commit_diff_fails: that read fails.
    """
    world.log, world.dev_changed = [], []
    world.log_fails = world.branch_point_fails = False
    world.pr_commits, world.commit_paths = [], {}
    world.pr_log_fails = world.commit_diff_fails = False
    inner = world.run

    def run(argv):
        if argv[:2] == ["git", "log"] and "--no-merges" in argv:
            world.calls.append(list(argv))
            if world.pr_log_fails:
                return 1, ""
            return 0, "".join(
                f"{sha}\t{subject}\n" for sha, subject in world.pr_commits
            )
        if argv[:2] == ["git", "diff"] and argv[-1] in world.commit_paths:
            world.calls.append(list(argv))
            if world.commit_diff_fails:
                return 1, ""
            return 0, git_listing(world.commit_paths[argv[-1]], argv)
        if argv[:2] == ["git", "log"]:
            world.calls.append(list(argv))
            if world.log_fails:
                return 1, ""
            return 0, "".join(f"{subject}\n" for subject in world.log)
        if argv[:2] == ["git", "merge-base"] and "--is-ancestor" not in argv:
            world.calls.append(list(argv))
            return (1, "") if world.branch_point_fails else (0, "b" * 40 + "\n")
        if (
            argv[:2] == ["git", "diff"]
            and "--cached" not in argv
            and "CHANGELOG.md" in argv
        ):
            world.calls.append(list(argv))
            return 0, "".join(f"{path}\n" for path in world.dev_changed)
        return inner(argv)

    monkeypatch.setattr(rp, "_run", run)
    return world


def _protect_lines(out):
    return [ln for ln in out.splitlines() if ln.startswith("protect:")]


# --- the state and the protect line (cases 1 to 3) ---------------------------------------------


def test_a_prep_without_a_docs_commit_prints_the_protect_line_above_its_last_line(
    docs_world, call
):
    _committed(docs_world)
    code, last, out = call("propose", "6.2.0")
    lines = out.strip().splitlines()
    assert code == 0 and " state=committed " in last
    assert lines[-2] == PROTECT_LINE
    assert "docs update comes next" in last.split(" next: ", 1)[1]


def test_a_first_parent_docs_commit_of_this_version_makes_the_state_synced(
    docs_world, call
):
    _committed(docs_world)
    docs_world.log = [SUBJECT, "chore(release): prepare 6.2.0"]
    code, last, out = call("propose", "6.2.0")
    assert code == 0 and SHAPE.match(last), last
    assert " state=synced " in last and _protect_lines(out) == []
    assert "pull request comes next" in last.split(" next: ", 1)[1]


def test_the_log_read_is_the_first_parent_commits_between_development_and_head(
    docs_world, call
):
    _committed(docs_world)
    call("propose", "6.2.0")
    assert LOG_READ in docs_world.calls


def test_a_docs_commit_of_another_version_does_not_count(docs_world, call):
    """Regression guard: holds before the change too, because the state was always committed."""
    _committed(docs_world)
    docs_world.log = ["docs(release): sync the docs of 6.3.0"]
    last = call("propose", "6.2.0")[1]
    assert " state=committed " in last


def test_a_failed_log_read_is_the_git_failed_refusal_not_a_clean_state(
    docs_world, call
):
    _committed(docs_world)
    docs_world.log_fails = True
    code, last, _ = call("propose", "6.2.0")
    assert code == 1 and " token=git_failed " in last


def test_the_synced_line_is_in_the_fixed_shape_and_ends_the_output(docs_world, call):
    _committed(docs_world)
    docs_world.log = [SUBJECT]
    code, last, out = call("propose", "6.2.0")
    assert " state=synced " in last
    assert SHAPE.match(last) and out.strip().splitlines()[-1] == last


# --- the dirty rule for a resume (case 4) ------------------------------------------------------

DOCS_LEFTOVERS = (
    " M docs/user-guide/x.md\n?? docs/testing/v6.2.0/post-release-report.md\n"
)


def test_leftovers_of_an_interrupted_docs_update_are_not_dirty_while_no_docs_commit_exists(
    docs_world, call
):
    _committed(docs_world)
    docs_world.status = DOCS_LEFTOVERS
    code, last, _ = call("propose", "6.2.0")
    assert code == 0 and " state=committed " in last


def test_the_same_leftovers_are_dirty_once_the_docs_commit_exists(docs_world, call):
    """Regression guard: a docs path was always dirty after the prep commit."""
    _committed(docs_world)
    docs_world.log = [SUBJECT]
    docs_world.status = DOCS_LEFTOVERS
    code, last, _ = call("propose", "6.2.0")
    assert code == 1 and " token=dirty " in last and "docs/user-guide/x.md" in last


@pytest.mark.parametrize("docs_commit", [False, True], ids=["before", "after"])
def test_a_changed_product_file_is_dirty_in_both_states(docs_world, call, docs_commit):
    """Regression guard: a path in a protected folder was always dirty."""
    _committed(docs_world)
    docs_world.log = [SUBJECT] if docs_commit else []
    docs_world.status = " M src/superclaude/cli/x.py\n"
    code, last, _ = call("propose", "6.2.0")
    assert code == 1 and " token=dirty " in last and "src/superclaude/cli/x.py" in last


@pytest.mark.parametrize("path", ["tests/x.py", ".github/x.yml", "scripts/x.py"])
def test_every_protected_folder_stays_dirty_while_no_docs_commit_exists(
    docs_world, call, path
):
    """Regression guard: a path in a protected folder was always dirty."""
    _committed(docs_world)
    docs_world.status = f" M {path}\n"
    code, last, _ = call("propose", "6.2.0")
    assert code == 1 and " token=dirty " in last and path in last


def test_a_changed_prep_path_turns_the_state_back_to_uncommitted(docs_world, call):
    """The docs leftovers pass (a resume) and the changed prep path still turns the state off."""
    _committed(docs_world)
    docs_world.status = " M CHANGELOG.md\n" + DOCS_LEFTOVERS
    code, last, _ = call("propose", "6.2.0")
    assert code == 0 and "PREP_IN_PROGRESS" in last and "state=" not in last


def test_a_resume_needs_a_version_so_a_proposal_run_keeps_the_old_rule(
    docs_world, call
):
    """Regression guard: with no version typed, a docs path stays dirty as it always was."""
    _committed(docs_world)
    docs_world.status = DOCS_LEFTOVERS
    last = call("propose")[1]
    assert " token=dirty " in last


# --- development moved while the docs update ran (cases 8 and 9) -----------------------------------


def test_a_development_tip_that_did_not_touch_the_changelog_does_not_block_a_rerun(
    docs_world, call
):
    _committed(docs_world)
    docs_world.has_dev_tip = False  # development gained a commit that HEAD lacks
    docs_world.dev_changed = []
    code, last, _ = call("propose", "6.2.0")
    assert code == 0 and " state=committed " in last
    assert BRANCH_POINT in docs_world.calls


def test_a_development_tip_that_changed_the_changelog_is_refused_with_the_merge_by_hand_text(
    docs_world, call
):
    _committed(docs_world)
    docs_world.has_dev_tip = False
    docs_world.dev_changed = ["CHANGELOG.md"]
    code, last, _ = call("propose", "6.2.0")
    text = last.split(" next: ", 1)[1]
    assert code == 1 and " token=not_from_development " in last
    assert "merge" in text and "by hand" in text and "never a rebase" in text
    assert re.search(r"changelog", text, re.I)
    # A line left under [Unreleased] fails unreleased_empty, and after the merge entries_kept owes
    # it in the release section: the text must send the new lines to the release section.
    assert "[6.2.0] section" in text and "not under [Unreleased]" in text
    assert "stay under [Unreleased]" not in text


def test_without_a_prep_commit_a_development_tip_behind_head_is_refused_as_before(
    docs_world, call
):
    """Regression guard: the refusal is unchanged when HEAD does not hold the prep."""
    docs_world.has_dev_tip = False
    code, last, _ = call("propose", "6.2.0")
    assert code == 1 and " token=not_from_development " in last
    assert "make the prep branch from the development tip" in last


def test_after_the_docs_commit_a_later_changelog_change_of_development_is_refused(
    docs_world, call
):
    """Regression guard: the late refusal that the last step of the docs update prints."""
    _committed(docs_world)
    docs_world.log = [SUBJECT]
    docs_world.has_dev_tip = False
    docs_world.dev_changed = ["CHANGELOG.md"]
    code, last, _ = call("propose", "6.2.0")
    assert code == 1 and " token=not_from_development " in last


def test_a_failed_branch_point_read_is_the_git_failed_refusal(docs_world, call):
    _committed(docs_world)
    docs_world.has_dev_tip = False
    docs_world.branch_point_fails = True
    code, last, _ = call("propose", "6.2.0")
    assert code == 1 and " token=git_failed " in last


# --- check --docs: the scope of the staged docs paths (case 5) --------------------------------

POINT = "b" * 40
CHECK_DOCS = ("check", "6.2.0", "--base", f"origin/{DEV}", "--docs")


def _docs_check(docs_world, call, staged):
    prep(docs_world)
    docs_world.at_ref[POINT] = {"CHANGELOG.md": BASE}
    docs_world.staged = staged
    return call(*CHECK_DOCS)


def test_staged_docs_paths_pass_the_scope_leg_with_the_docs_count(docs_world, call):
    code, last, out = _docs_check(
        docs_world, call, ["docs/user-guide/x.md", "README.md"]
    )
    scope = next(line for line in out.splitlines() if line.startswith("CHECK scope"))
    assert code == 0 and last.startswith("RELEASE_PREP CHECKED_OK")
    assert scope.startswith("CHECK scope pass") and "2 docs path(s)" in scope


@pytest.mark.parametrize(
    "path",
    [
        "src/superclaude/cli/x.py",
        "tests/x.py",
        ".github/workflows/x.yml",
        "plugins/superclaude/x.md",
        "scripts/x.py",
        "docs/testing/release/x.md",
        ".dev/issues/1/x.md",
    ],
)
def test_a_staged_path_in_a_protected_folder_fails_the_scope_leg_and_is_named(
    docs_world, call, path
):
    code, last, out = _docs_check(docs_world, call, ["docs/user-guide/x.md", path])
    assert code == 1 and " leg=scope " in last
    assert path in out and "protected folder" in out


@pytest.mark.parametrize("path", [*FIVE])
def test_a_staged_prep_path_fails_the_docs_check_with_the_must_not_change_text(
    docs_world, call, path
):
    code, last, out = _docs_check(docs_world, call, [path])
    assert code == 1 and " leg=scope " in last
    assert f"{path} is staged but the docs commit must not change it" in out


def test_staged_task_files_pass_the_docs_check_and_stay_out_of_the_docs_commit(
    docs_world, call
):
    code, _, out = _docs_check(
        docs_world, call, [".dev/tasks/to-do/x/x.md", "docs/user-guide/x.md"]
    )
    scope = next(line for line in out.splitlines() if line.startswith("CHECK scope"))
    assert code == 0 and "1 task path(s)" in scope and "docs commit" in scope


def test_a_task_folder_lookalike_is_a_protected_path_in_the_docs_check(
    docs_world, call
):
    assert _docs_check(docs_world, call, [".dev/tasksx/y.md"])[0] == 1


def test_the_docs_flag_with_pr_is_refused_with_the_new_text_and_exit_2(world, capsys):
    with pytest.raises(SystemExit) as stop:
        rp.main(["check", "6.2.0", "--docs", "--pr", "7"])
    err = capsys.readouterr().err
    assert stop.value.code == 2
    assert "--docs" in err and "cannot be used with --pr" in err


def test_the_docs_flag_with_no_version_exits_2(world):
    """Regression guard: argparse already requires the version, so this held before."""
    with pytest.raises(SystemExit) as stop:
        rp.main(["check", "--docs"])
    assert stop.value.code == 2


def test_an_unknown_flag_exits_2(world):
    """Regression guard: argparse already refuses an unknown flag."""
    with pytest.raises(SystemExit) as stop:
        rp.main(["check", "6.2.0", "--nope"])
    assert stop.value.code == 2


# --- check --docs: the base of entries_kept is the branch point (case 7) ------------------------

GAINED = BASE.replace("- kept entry\n", "- kept entry\n- gained later\n")


def test_development_gaining_a_line_after_the_prep_commit_passes_entries_kept_with_docs(
    docs_world, call
):
    prep(docs_world, base=GAINED)  # the moving tip holds a line the prep commit lacks
    docs_world.at_ref[POINT] = {"CHANGELOG.md": BASE}
    code, last, out = call(*CHECK_DOCS)
    assert code == 0 and _legs_in(out)["entries_kept"] == "pass"
    assert ["git", "merge-base", f"origin/{DEV}", "HEAD"] in docs_world.calls


def test_the_same_check_without_docs_still_reads_the_moving_tip(docs_world, call):
    """Regression guard: without the flag the base is the passed ref, as it always was."""
    prep(docs_world, base=GAINED)
    code, last, out = call("check", "6.2.0", "--base", f"origin/{DEV}")
    assert code == 1 and " leg=entries_kept " in last


def test_a_branch_that_lost_a_carried_line_still_fails_entries_kept_with_docs(
    docs_world, call
):
    prep(docs_world)
    lost = BASE.replace("- kept entry\n", "- kept entry\n- lost entry\n")
    docs_world.at_ref[POINT] = {"CHANGELOG.md": lost}
    code, last, out = call(*CHECK_DOCS)
    assert code == 1 and " leg=entries_kept " in last and "lost entry" in out


def test_a_failed_branch_point_read_fails_entries_kept_and_never_falls_back_to_the_tip(
    docs_world, call
):
    prep(docs_world, base=BASE)  # the tip would pass: a fallback would hide the failure
    docs_world.branch_point_fails = True
    code, last, out = call(*CHECK_DOCS)
    assert code == 1 and " leg=entries_kept " in last
    assert "the branch point could not be read" in out
    assert not [
        c
        for c in docs_world.calls
        if c[:2] == ["git", "show"] and c[2].startswith(f"origin/{DEV}:")
    ]


# --- check --pr: the paths a docs commit changed (case 6) ----------------------------------------

DOCS_SUBJECT = "docs(release): sync the docs of 6.2.0"
DOCS_SHA, FIX_SHA = "d" * 40, "e" * 40


def _merged(docs_world, call, merge_paths, commits, commit_paths):
    prep(docs_world)
    docs_world.merge_paths = [*FIVE, *merge_paths]
    docs_world.pr_commits = commits
    docs_world.commit_paths = commit_paths
    return call("check", "6.2.0", "--pr", "7")


def test_the_paths_of_a_docs_commit_pass_the_scope_leg_after_the_merge(
    docs_world, call
):
    code, last, out = _merged(
        docs_world,
        call,
        ["docs/user-guide/x.md", "README.md"],
        [(DOCS_SHA, DOCS_SUBJECT)],
        {DOCS_SHA: ["docs/user-guide/x.md", "README.md"]},
    )
    scope = next(line for line in out.splitlines() if line.startswith("CHECK scope"))
    assert code == 0 and "PREP_MERGED" in last
    assert "2 docs path(s)" in scope and "5 prep path(s)" in scope


def test_the_pull_request_commits_are_read_between_the_two_parents_of_the_merge(
    docs_world, call
):
    _merged(docs_world, call, [], [], {})
    assert [
        "git",
        "log",
        "--no-merges",
        "--format=%H%x09%s",
        f"{SHA}^1..{SHA}^2",
    ] in docs_world.calls


def test_each_docs_commit_is_read_with_diff_name_only_no_renames(docs_world, call):
    _merged(
        docs_world,
        call,
        ["docs/x.md"],
        [(DOCS_SHA, DOCS_SUBJECT)],
        {DOCS_SHA: ["docs/x.md"]},
    )
    assert [
        "git",
        "diff",
        "--name-only",
        "-z",
        "--no-renames",
        f"{DOCS_SHA}^",
        DOCS_SHA,
    ] in docs_world.calls


def test_a_path_changed_by_the_docs_commit_and_a_later_review_fix_passes(
    docs_world, call
):
    code, last, _ = _merged(
        docs_world,
        call,
        ["docs/user-guide/x.md"],
        [(FIX_SHA, "fix: review comment"), (DOCS_SHA, DOCS_SUBJECT)],
        {DOCS_SHA: ["docs/user-guide/x.md"], FIX_SHA: ["docs/user-guide/x.md"]},
    )
    assert code == 0 and "PREP_MERGED" in last


def test_a_review_fix_that_edits_a_doc_the_docs_commit_did_not_touch_passes(
    docs_world, call
):
    """A review fix on the pull request may edit a doc the docs commit left alone."""
    code, last, out = _merged(
        docs_world,
        call,
        ["docs/user-guide/x.md", "README.md"],
        [(DOCS_SHA, DOCS_SUBJECT), (FIX_SHA, "fix: review comment")],
        {DOCS_SHA: ["docs/user-guide/x.md"], FIX_SHA: ["README.md"]},
    )
    scope = next(line for line in out.splitlines() if line.startswith("CHECK scope"))
    assert code == 0 and "PREP_MERGED" in last
    assert "2 docs path(s)" in scope


def test_a_path_changed_by_a_commit_under_another_docs_title_passes(docs_world, call):
    code, last, _ = _merged(
        docs_world,
        call,
        ["docs/user-guide/x.md"],
        [(DOCS_SHA, "docs(release): sync the docs of 6.3.0")],
        {DOCS_SHA: ["docs/user-guide/x.md"]},
    )
    assert code == 0 and "PREP_MERGED" in last


def test_a_path_no_commit_of_the_pull_request_changed_fails_the_scope_leg(
    docs_world, call
):
    """The merge itself changed README.md (no commit of the pull request did)."""
    code, last, out = _merged(
        docs_world,
        call,
        ["docs/user-guide/x.md", "README.md"],
        [(DOCS_SHA, DOCS_SUBJECT)],
        {DOCS_SHA: ["docs/user-guide/x.md"]},
    )
    assert code == 1 and " leg=scope " in last
    assert "README.md is changed by the merge but is not a prep path" in out


def test_a_review_fix_path_in_a_protected_folder_still_fails_and_says_so(
    docs_world, call
):
    code, last, out = _merged(
        docs_world,
        call,
        ["src/superclaude/cli/x.py"],
        [(FIX_SHA, "fix: review comment")],
        {FIX_SHA: ["src/superclaude/cli/x.py"]},
    )
    assert code == 1 and " leg=scope " in last
    assert "src/superclaude/cli/x.py" in out and "protected folder" in out


def test_a_docs_commit_path_in_a_protected_folder_fails_and_says_so(docs_world, call):
    code, last, out = _merged(
        docs_world,
        call,
        ["src/superclaude/cli/x.py"],
        [(DOCS_SHA, DOCS_SUBJECT)],
        {DOCS_SHA: ["src/superclaude/cli/x.py"]},
    )
    assert code == 1 and " leg=scope " in last
    assert "src/superclaude/cli/x.py" in out and "protected folder" in out


def test_an_unreadable_commit_list_fails_the_scope_leg(docs_world, call):
    docs_world.pr_log_fails = True
    code, last, out = _merged(docs_world, call, [], [], {})
    assert code == 1 and " leg=scope " in last
    assert "the commits of the pull request could not be read" in out


def test_an_unreadable_docs_commit_diff_fails_the_scope_leg(docs_world, call):
    docs_world.commit_diff_fails = True
    code, last, out = _merged(
        docs_world,
        call,
        ["docs/x.md"],
        [(DOCS_SHA, DOCS_SUBJECT)],
        {DOCS_SHA: ["docs/x.md"]},
    )
    assert code == 1 and " leg=scope " in last
    assert "the commits of the pull request could not be read" in out


def test_with_no_commit_naming_the_path_a_sixth_path_fails(docs_world, call):
    code, last, out = _merged(
        docs_world,
        call,
        ["README.md"],
        [(FIX_SHA, "fix: other")],
        {FIX_SHA: ["docs/other.md"]},
    )
    assert code == 1 and " leg=scope " in last and "README.md" in out


# --- a path with a non-ASCII character: git quotes it unless the listing is NUL-separated -----------


def test_a_staged_non_ascii_path_in_a_protected_folder_fails_the_scope_leg(
    docs_world, call
):
    """Codex P2: git prints "src/caf\\303\\251.py" in quotes, which hid the protected prefix."""
    code, last, out = _docs_check(
        docs_world, call, ["docs/user-guide/x.md", "src/café.py"]
    )
    assert code == 1 and " leg=scope " in last
    assert "src/café.py" in out and "protected folder" in out


def test_a_merged_non_ascii_path_in_a_protected_folder_still_fails(docs_world, call):
    code, last, out = _merged(
        docs_world,
        call,
        ["src/café.py"],
        [(FIX_SHA, "fix: review comment")],
        {FIX_SHA: ["src/café.py"]},
    )
    assert code == 1 and " leg=scope " in last
    assert "src/café.py" in out and "protected folder" in out


def test_the_path_listings_are_read_with_nul_separators(docs_world, call):
    _docs_check(docs_world, call, ["docs/user-guide/x.md"])
    assert [
        c
        for c in docs_world.calls
        if c[:3] == ["git", "diff", "--cached"] and "-z" not in c
    ] == []


# --- the writer's docs commit, on a real repository (conftest `writer_repo`) -------------------------


def test_writer_docs_commit_stays_in_scope_and_handles_paths(writer_repo):
    w = writer_repo
    assert w.run("edit", "6.2.0") == 0
    w.put("docs/releases/v6.2.0.md", "Notes for 6.2.0\n")
    assert w.run("commit", "6.2.0", "--base", w.base) == 0
    # what the docs update wrote: names with a space and shell characters, a staged rename
    w.put("docs/new page.md", "a\n")
    w.put("docs/a$b;c.md", "b\n")
    w.git("mv", "docs/old.md", "docs/renamed.md")
    w.put(".dev/tasks/x/x.md", "task\n")
    w.git("add", ".dev/tasks")
    assert w.run("commit-docs", "6.2.0", "--base", w.base) == 0
    shown = w.git("show", "--no-renames", "--name-only", "--format=", "-z", "HEAD")
    assert set(shown.split("\0")) - {""} == {
        "docs/new page.md",
        "docs/a$b;c.md",
        "docs/renamed.md",
        "docs/old.md",
    }  # both sides of the rename, no prep path, no task file
    assert w.git("diff", "--cached", "--name-only").split() == [".dev/tasks/x/x.md"]
    head = w.git("rev-parse", "HEAD")
    assert (
        w.run("commit-docs", "6.2.0", "--base", w.base) == 0
    )  # a rerun makes no commit
    assert w.git("rev-parse", "HEAD") == head
    w.put(
        "docs/left-by-a-hook.md", "x\n"
    )  # a rerun stops on a file left after the commit
    assert w.run("commit-docs", "6.2.0", "--base", w.base) == 1
    assert w.git("rev-parse", "HEAD") == head
