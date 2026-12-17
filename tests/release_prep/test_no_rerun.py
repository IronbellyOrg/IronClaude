"""Release prep ends at its open pull request: the script prints no command for a person (issue 1374).

Owner decision of 17 Dec 2026: after a merge prep is not run again. The words that used to send a
person back to `/sc:release-prep` after the merge now only state a fact; release testing is the
caller of `check --pr` and takes the commit to test from its `commit=` field. Every case here
failed on the script before the change.
"""

from tests.release_prep.conftest import DEV, SHA
from tests.release_prep.test_check import prep


def _next(last: str) -> str:
    return last.split(" next: ", 1)[1]


def test_an_open_prep_pr_prints_a_fact_and_no_command(world, call):
    world.pr(6, "6.2.0", "OPEN")
    code, last, _ = call("propose", "6.2.0")
    assert code == 0 and "PREP_PR_OPEN" in last and "pr=6" in last
    text = _next(last)
    assert "merge PR 6 in GitHub (the Merge commit button)" in text
    assert "/sc:" not in text and "then run" not in text


def test_a_merged_prep_pr_prints_a_fact_and_no_command(world, call):
    world.pr(5, "6.2.0", "MERGED")
    world.has_dev_tip = False
    code, last, _ = call("propose", "6.2.0")
    assert code == 0 and "PREP_PR_MERGED" in last and "pr=5" in last
    text = _next(last)
    assert "PR 5 is merged" in text
    assert "/sc:" not in text and "run check" not in text


def test_a_passing_merge_check_names_the_commit_to_test_and_no_command(world, call):
    prep(world)
    code, last, _ = call("check", "6.2.0", "--pr", "7")
    assert code == 0
    assert last == (
        f"RELEASE_PREP PREP_MERGED version=6.2.0 base={DEV} pr=7 commit={SHA} "
        f"next: the merge commit {SHA} is the commit to test"
    )


def test_a_failing_merge_check_does_not_send_a_person_back_to_prep(world, call):
    prep(world, **{"docs/releases/v6.2.0.md": "# X.Y.Z\n"})
    code, last, _ = call("check", "6.2.0", "--pr", "7")
    assert code == 1 and " leg=notes " in last
    text = _next(last)
    assert "fix on a fresh branch from the development tip" in text
    assert "/sc:release-prep" not in text and "--pr <the fix PR number>" not in text


def test_a_failing_merge_check_says_how_release_testing_checks_the_fix(world, call):
    """Augment medium: the recovery path must name the way the repaired merge is checked."""
    prep(world, **{"docs/releases/v6.2.0.md": "# X.Y.Z\n"})
    _, last, _ = call("check", "6.2.0", "--pr", "7")
    assert "with --commit set to the merge commit of the fix PR" in _next(last)
