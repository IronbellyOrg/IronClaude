"""Open check before every remediation push (issue 1153).

Static pins for step 10(d) of the conflict publication reference, and (below them) the
replay of the written protocol against a real local origin.
"""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

import pytest

from superclaude.pr_submit.fsm import pr_head_ok, pr_open_ok
from tests.pr_submit.test_conflict_scripts import GIT, make_repos
from tests.pr_submit.test_static_grep import _repo_scoped

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-pr-submit-protocol"
MECHANICAL_REF = SKILL_DIR / "refs" / "conflict-mechanical.md"

STEP_10D = "**Step 10(d). Open check.**"
STEP_10D_END = "Every step 10 failure:"
# step 10(d) reads the name into a variable first (no pasted branch name)
STEP_10D_HEAD = (
    'HEAD_BRANCH="$(gh pr view <N> --repo "${REPO:?}" --json headRefName '
    '-q .headRefName)" &&'
)
STEP_10D_STATE = 'gh pr view <N> --repo "${REPO:?}" --json state -q .state &&'
STEP_10D_BRANCH = 'git ls-remote origin "refs/heads/${HEAD_BRANCH:?}"'


def _ref() -> str:
    return MECHANICAL_REF.read_text(encoding="utf-8")


def _step_10d() -> str:
    text = _ref()
    assert text.count(STEP_10D) == 1
    start = text.index(STEP_10D)
    return text[start : text.index(STEP_10D_END, start)]


def _fenced_lines(section: str) -> list[str]:
    lines, inside = [], False
    for line in section.splitlines():
        if line.startswith("```"):
            inside = not inside
        elif inside:
            lines.append(line)
    return lines


def test_step_10d_sits_between_the_ancestry_read_and_the_core_decision():
    text = _ref()
    positions = [
        text.index("--is-ancestor"),
        text.index(STEP_10D),
        text.index(STEP_10D_END),
        text.index("The deterministic core DECIDES"),
    ]
    assert positions == sorted(positions)


def test_step_10d_fence_reads_the_name_then_the_state_and_the_branch():
    section = _step_10d()
    lines = _fenced_lines(section)
    assert lines[0].startswith('REPO="$(git remote get-url origin | ')
    assert lines[1:] == [STEP_10D_HEAD, STEP_10D_STATE, STEP_10D_BRANCH]
    assert _repo_scoped(STEP_10D_STATE)
    # neither the heads option nor the exit-code option of the branch read
    assert "--heads" not in section and "--exit-code" not in section


def test_step_10d_names_the_helper_the_code_and_the_halted_record_order():
    section = " ".join(_step_10d().split())
    assert "superclaude.pr_submit.fsm.pr_open_ok(state, HEAD_BRANCH," in section
    assert "a failed, unparsable or empty read counts as False" in section
    assert "Failure: `pr_not_open`" in section
    assert "never renamed with a `sync_` prefix" in section
    first = section.index("`sync_concluded{halted, reason: pr_not_open}`")
    second = section.index(
        "`terminal_halted{reason: pr_not_open, pr_state, remote_branch}`"
    )
    assert first < second
    assert "name the local merge commit" in section
    assert "does not push" not in section


def test_step_10d_says_a_redrive_of_kind_merge_sync_or_ci_runs_the_check():
    section = " ".join(_step_10d().split())
    assert (
        "A Branch B re-drive of kind `merge`, `sync` or `ci` (section 10) runs this "
        "open check before its push too."
    ) in section


def test_the_guard_wording_names_four_deltas_with_the_open_check_fourth():
    text = " ".join(_ref().split())
    assert (
        "with four deltas, in this order: head, parent, base ancestry and, as the "
        "fourth, the open check (X-009)."
    ) in text
    assert "three deltas" not in text


def test_the_reason_table_has_a_pr_not_open_row_next_to_sync_base_moved():
    rows = [ln for ln in _ref().splitlines() if re.match(r"\| `[a-z_0-9]+`[ ,]", ln)]
    names = [re.match(r"\| `([a-z_0-9]+)`", ln).group(1) for ln in rows]
    assert names.count("pr_not_open") == 1
    assert names.index("pr_not_open") == names.index("sync_base_moved") + 1
    row = rows[names.index("pr_not_open")]
    assert "step 10(d)" in row
    assert "the Wave 6 open check of `SKILL.md`" in row
    assert "not renamed with a `sync_` prefix" in row


def test_step_10a_is_unchanged_and_the_file_adds_no_forbidden_git_use():
    text = _ref()
    assert "Failure: `sync_head_mismatch`." in text
    a_start = text.index("**Step 10(a). Head re-read.**")
    assert "pr_not_open" not in text[a_start : text.index("**Step 10(b).", a_start)]
    # the same words the prohibited-operation scan of test_conflict_sync_protocol.py uses
    for forbidden in (r"\bgit\s+config\b", r"\bgit\s+worktree\b", r"\bgit\s+rebase\b"):
        assert not re.search(forbidden, text), forbidden
    assert not re.search(r"\bgit\s+stash\b", text)


def test_the_push_check_still_refuses_a_merged_pr_and_a_missing_branch():
    # Issue 1593: the exit report names a merge with merged_read; this check is unchanged.
    refs = f"{'a' * 40}\trefs/heads/pr\n"
    assert pr_open_ok("MERGED", "pr", refs) is False
    assert pr_open_ok("OPEN", "pr", "") is False
    assert pr_open_ok("OPEN", "pr", refs) is True


# --- Replay of the written protocol against a real local origin ------------------
# Only temporary bare repositories: no network, no push to a real remote, no real PR.
# The state read is a stub value, because it comes from the pull request, not from git.

BRANCH = "pr"  # the branch make_repos checks out in the work clone
needs_git = pytest.mark.skipif(GIT is None, reason="git is not on PATH")


def _read_branch(repos, *extra):
    """The branch read of the written protocol, run in the work clone against origin."""
    return subprocess.run(
        [GIT, "ls-remote", *extra, "origin", f"refs/heads/{BRANCH}"],
        cwd=repos.work,
        env=repos.env,
        text=True,
        capture_output=True,
        timeout=60,
    )


def _origin_with_branch(tmp_path, name):
    """A local bare origin that holds the PR branch; returns (repos, branch commit id)."""
    root = tmp_path / name
    root.mkdir()
    repos = make_repos(root)
    repos.git(repos.work, "push", "-q", "origin", f"{BRANCH}:refs/heads/{BRANCH}")
    return repos, repos.git(repos.work, "rev-parse", "HEAD").strip()


def _delete_branch_on_origin(repos):
    repos.git(repos.work, "push", "-q", "origin", f":refs/heads/{BRANCH}")


@needs_git
def test_the_branch_read_prints_the_exact_line_then_nothing_after_the_deletion(
    tmp_path,
):
    repos, sha = _origin_with_branch(tmp_path, "present")
    present = _read_branch(repos)
    assert present.returncode == 0
    assert present.stdout == f"{sha}\trefs/heads/{BRANCH}\n"
    assert pr_open_ok("OPEN", BRANCH, present.stdout) is True
    _delete_branch_on_origin(repos)
    gone = _read_branch(repos)
    assert (gone.returncode, gone.stdout) == (0, "")
    assert pr_open_ok("OPEN", BRANCH, gone.stdout) is False


@needs_git
def test_a_decoy_ref_fools_the_exit_status_but_not_the_helper(tmp_path):
    repos, sha = _origin_with_branch(tmp_path, "decoy")
    _delete_branch_on_origin(repos)
    repos.git(
        repos.work, "push", "-q", "origin", f"{BRANCH}:refs/heads/refs/heads/{BRANCH}"
    )
    plain = _read_branch(repos)
    assert plain.stdout == f"{sha}\trefs/heads/refs/heads/{BRANCH}\n"
    assert pr_open_ok("OPEN", BRANCH, plain.stdout) is False
    # The negative witness for a design that trusts the exit status: the deleted branch
    # still reads as present.
    assert _read_branch(repos, "--exit-code").returncode == 0


@needs_git
def test_an_unreachable_origin_gives_a_failed_read_and_false(tmp_path):
    repos, _sha = _origin_with_branch(tmp_path, "unreachable")
    shutil.rmtree(repos.origin)
    failed = _read_branch(repos)
    assert failed.returncode != 0
    assert failed.stdout == ""
    assert pr_open_ok("OPEN", BRANCH, failed.stdout) is False


def _replay_push(repos, pr_state, *, with_open_check):
    """The Wave 6 push of the written protocol: head guard, the open check when asked for,
    then the push. Returns whether the push was made."""
    pre_push_sha = repos.git(repos.work, "rev-parse", "HEAD").strip()
    target_sha = repos.commit(repos.work, {"fix.txt": "fix\n"}, "cycle fix")
    # GitHub still returns the head of a merged PR, so the head guard passes.
    if not pr_head_ok(BRANCH, pre_push_sha, BRANCH, pre_push_sha, False):
        return False
    if with_open_check and not pr_open_ok(pr_state, BRANCH, _read_branch(repos).stdout):
        return False
    repos.git(repos.work, "push", "-q", "origin", f"{target_sha}:refs/heads/{BRANCH}")
    return True


@needs_git
def test_replay_the_old_guard_recreates_the_deleted_branch_and_the_check_stops_first(
    tmp_path,
):
    old, _ = _origin_with_branch(tmp_path, "old")
    new, _ = _origin_with_branch(tmp_path, "new")
    for repos in (old, new):  # the merge deleted the head branch on origin
        _delete_branch_on_origin(repos)
        assert _read_branch(repos).stdout == ""
    # Fix reverted: the head guard alone lets the push go and it recreates the branch.
    assert _replay_push(old, "MERGED", with_open_check=False) is True
    assert _read_branch(old).stdout.endswith(f"\trefs/heads/{BRANCH}\n")
    # Fix applied: the open check stops before the push, and the branch stays absent.
    assert _replay_push(new, "MERGED", with_open_check=True) is False
    assert _read_branch(new).stdout == ""
    # Control: a PR that is open with its branch on origin still pushes.
    live, _ = _origin_with_branch(tmp_path, "live")
    assert _replay_push(live, "OPEN", with_open_check=True) is True


_SKILL = SKILL_DIR / "SKILL.md"


def _open_check_bullet() -> str:
    lines = _SKILL.read_text(encoding="utf-8").splitlines()
    return " ".join(
        next(ln for ln in lines if ln.startswith("- **Wave 6 open check")).split()
    )


_SKILL_STOP = "append `terminal_halted` (reason `pr_not_open`"
_REF_STOP = "`terminal_halted{reason: pr_not_open, pr_state, remote_branch}`"


@pytest.mark.parametrize(
    "where, phrases",
    [
        pytest.param("skill", ("the Wave 6 fix push",), id="wave6-fix-push"),
        pytest.param(
            "skill", ("the Wave 8 CI repair push",), id="wave8-ci-repair-push"
        ),
        pytest.param("skill", ("the Branch B crash re-drive",), id="branch-b-redrive"),
        pytest.param(
            "skill",
            (
                "the Tier 1 sync and Tier 2 merge push run the same check at "
                "step 10(d) of `refs/conflict-mechanical.md`",
            ),
            id="sync-and-merge-push-named-in-skill",
        ),
        pytest.param(
            "ref",
            (
                "The sync push needs the same open check as the Wave 6 fix push",
                "A Branch B re-drive of kind `merge`, `sync` or `ci` (section 10) runs "
                "this open check before its push too.",
            ),
            id="sync-and-merge-push-covered-by-step-10d",
        ),
    ],
)
def test_every_consumer_is_covered_and_ends_in_the_pr_not_open_stop(where, phrases):
    text = _open_check_bullet() if where == "skill" else " ".join(_step_10d().split())
    stop = _SKILL_STOP if where == "skill" else _REF_STOP
    for phrase in (*phrases, stop):
        assert phrase in text, phrase
