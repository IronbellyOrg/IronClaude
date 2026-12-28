"""Pre-PR check tests (spec FR-1.4).

T-106 origin must match the RESOLVED target repo (else HALT); T-107 behind the base
branch → auto-rebase before create; T-108 a returned PR URL whose ``owner/repo`` ≠ the
resolved target → HALT + instruct the operator to close the misrouted PR (the FM-11
tie). The target repo is RESOLVED at runtime from origin (``git remote get-url
origin``, fallback ``gh repo view --json nameWithOwner``) and passed into the pure
checks — NOT a hardcoded fork — so every assertion parametrizes over an arbitrary
``owner/repo``. The de-hardcoding regression is the ``acme/widgets`` row: an unrelated
third-party repo must pass identically to this project's own origin, proving nothing is
pinned to one fork.
"""

from __future__ import annotations

import pytest

from superclaude.pr_submit.conflicts import (
    HALT_REASONS,
    REPORT_REASONS,
    merge_parent_ok,
)
from superclaude.pr_submit.fsm import (
    needs_rebase,
    origin_ok,
    plan_gate_ok,
    pr_branch_ok,
    pr_head_ok,
    pr_open_ok,
    pr_target_ok,
    push_parent_ok,
)


@pytest.mark.parametrize(
    "repo, origin_https, origin_ssh, foreign_origin",
    [
        # This project's own origin (regression: the prior hardcoded slug still works).
        (
            "IronbellyOrg/IronClaude",
            "https://github.com/IronbellyOrg/IronClaude.git",
            "git@github.com:IronbellyOrg/IronClaude.git",
            # A DIFFERENT origin (the public upstream parent) → must be rejected.
            "https://github.com/SuperClaude-Org/SuperClaude_Framework.git",
        ),
        # An unrelated third-party repo (the de-hardcoding proof).
        (
            "acme/widgets",
            "https://github.com/acme/widgets.git",
            "git@github.com:acme/widgets.git",
            # A genuinely different repo → must be rejected.
            "https://github.com/contoso/gadgets.git",
        ),
    ],
)
def test_t106_origin_must_match_resolved_repo(
    repo, origin_https, origin_ssh, foreign_origin
):
    """T-106: origin must match the RESOLVED target repo; any other origin → HALT."""
    # The resolved repo (https and ssh origin forms, with/without the .git suffix) passes.
    assert origin_ok(origin_https, repo) is True
    assert origin_ok(origin_ssh, repo) is True
    assert origin_ok(origin_https.removesuffix(".git"), repo) is True
    # A different origin (e.g. an upstream parent) is rejected → HALT before opening the PR.
    assert origin_ok(foreign_origin, repo) is False
    # Degenerate inputs never pass.
    assert origin_ok("", repo) is False
    assert origin_ok(origin_https, "") is False


def test_t107_behind_base_triggers_rebase():
    """T-107: a branch behind its base branch (``origin/<default>``) must auto-rebase before `gh pr create`.

    ``needs_rebase`` is pure arithmetic over ``commits_behind`` — the SKILL computes the
    distance against the repo's ACTUAL default branch (or the ``--base`` override), so
    this carries no literal ``master`` assumption.
    """
    assert needs_rebase(commits_behind=3) is True
    assert needs_rebase(commits_behind=0) is False


@pytest.mark.parametrize(
    "repo, good, misrouted",
    [
        (
            "IronbellyOrg/IronClaude",
            "https://github.com/IronbellyOrg/IronClaude/pull/42",
            # gh's default-to-upstream-parent trap.
            "https://github.com/SuperClaude-Org/SuperClaude_Framework/pull/42",
        ),
        (
            "acme/widgets",
            "https://github.com/acme/widgets/pull/7",
            "https://github.com/contoso/gadgets/pull/7",
        ),
    ],
)
def test_t108_wrong_owner_url_halts_and_instructs_close(repo, good, misrouted):
    """T-108: a returned PR URL whose ``owner/repo`` ≠ the resolved target → HALT + instruct close (FM-11 tie)."""
    assert pr_target_ok(good, repo) is True
    # A misrouted URL → HALT, instruct the operator to close the misrouted PR.
    assert pr_target_ok(misrouted, repo) is False
    # Degenerate inputs never pass.
    assert pr_target_ok(good, "") is False
    assert pr_target_ok("", repo) is False


def test_t108_prefix_collision_does_not_falsely_pass():
    """A target that is a string-PREFIX of the URL's repo must NOT falsely pass (the
    ``/owner/repo/`` boundary guard). e.g. target ``acme/widgets`` vs a PR on
    ``acme/widgets-fork`` — the misroute must be caught."""
    assert (
        pr_target_ok("https://github.com/acme/widgets-fork/pull/7", "acme/widgets")
        is False
    )
    assert (
        pr_target_ok("https://github.com/acme/widgets/pull/7", "acme/widgets") is True
    )


def test_t106_origin_substring_collision_does_not_falsely_pass():
    """origin_ok must NOT falsely pass when the target is a string-PREFIX of the origin's
    repo (the ``/owner/repo`` boundary guard, symmetric with ``pr_target_ok``).

    e.g. target ``acme/widgets`` against an origin of ``acme/widgets-upstream`` /
    ``acme/widgets-fork`` is a different repo → must be rejected. The exact repo (in
    https, scp-style ssh, and url-style ssh forms, with/without ``.git``) still passes.
    """
    # Prefix-collision origins → rejected (the de-hardcoding-audit D1 regression guard).
    assert (
        origin_ok("https://github.com/acme/widgets-upstream.git", "acme/widgets")
        is False
    )
    assert origin_ok("git@github.com:acme/widgets-fork.git", "acme/widgets") is False
    # The exact repo passes across all remote-URL shapes, incl. url-style ssh.
    assert origin_ok("https://github.com/acme/widgets.git", "acme/widgets") is True
    assert origin_ok("git@github.com:acme/widgets.git", "acme/widgets") is True
    assert origin_ok("ssh://git@github.com/acme/widgets.git", "acme/widgets") is True


# --- Head binding (PR #287 review finding): the checkout and push target must be the PR head.

BRANCH = "fix/pr-submit-skill-cleanup"
SHA = "2916e0627c5d2c96aed50fab61748ff4df24d984"
OTHER_SHA = "070399eb" + "0" * 32


def test_head_binding_matches_pr_head():
    assert pr_head_ok(BRANCH, SHA, BRANCH, SHA, False) is True
    # Commit ids compare case-insensitively.
    assert pr_head_ok(BRANCH, SHA.upper(), BRANCH, SHA, False) is True


@pytest.mark.parametrize(
    "local_branch",
    ["fix/other", f"{BRANCH}/b", f"{BRANCH}-2", f"refs/heads/{BRANCH}", BRANCH.upper()],
)
def test_head_binding_requires_exact_branch(local_branch):
    """A different, descendant, prefixed or case-folded branch name is a different branch."""
    assert pr_head_ok(local_branch, SHA, BRANCH, SHA, False) is False
    assert pr_head_ok(BRANCH, SHA, local_branch, SHA, False) is False


def test_head_binding_rejects_local_commit_ahead_or_behind():
    assert pr_head_ok(BRANCH, OTHER_SHA, BRANCH, SHA, False) is False


@pytest.mark.parametrize("bad_branch", ["", "HEAD", "null", None])
def test_head_binding_fails_closed_on_missing_or_detached_branch(bad_branch):
    assert pr_head_ok(bad_branch, SHA, BRANCH, SHA, False) is False
    assert pr_head_ok(BRANCH, SHA, bad_branch, SHA, False) is False
    # Equal on both sides (a detached checkout and an unparsed head) must still fail.
    assert pr_head_ok(bad_branch, SHA, bad_branch, SHA, False) is False
    assert pr_branch_ok(bad_branch, bad_branch, False) is False


@pytest.mark.parametrize("bad_sha", ["", "null", None, SHA[:7], SHA + "0", "g" * 40])
def test_head_binding_fails_closed_on_bad_commit_ids(bad_sha):
    assert pr_head_ok(BRANCH, bad_sha, BRANCH, SHA, False) is False
    assert pr_head_ok(BRANCH, SHA, BRANCH, bad_sha, False) is False
    # Equal on both sides (e.g. two identical short ids) must still fail.
    assert pr_head_ok(BRANCH, bad_sha, BRANCH, bad_sha, False) is False


def test_head_binding_cross_repo_rule():
    """A fork-hosted head passes only when the caller allows it (below L3); None fails."""
    assert pr_head_ok(BRANCH, SHA, BRANCH, SHA, True) is False
    assert pr_head_ok(BRANCH, SHA, BRANCH, SHA, True, allow_cross_repo=True) is True
    for unknown in (None, "false"):
        assert pr_head_ok(BRANCH, SHA, BRANCH, SHA, unknown) is False
        assert (
            pr_head_ok(BRANCH, SHA, BRANCH, SHA, unknown, allow_cross_repo=True)
            is False
        )


# --- Open check (issue 1153): the PR must still be OPEN and its head branch must exist on origin.

OPEN_LINE = f"{SHA}\trefs/heads/{BRANCH}\n"


def test_open_check_passes_for_an_open_pr_with_its_branch_on_origin():
    assert pr_open_ok("OPEN", BRANCH, OPEN_LINE) is True
    # The state read prints a trailing newline.
    assert pr_open_ok("OPEN\n", BRANCH, OPEN_LINE) is True
    # The exact line among decoy lines still counts.
    decoys = (
        f"{OTHER_SHA}\trefs/heads/{BRANCH}-2\n"
        f"{OTHER_SHA}\trefs/heads/refs/heads/{BRANCH}\n"
        f"{OTHER_SHA}\trefs/tags/{BRANCH}\n"
    )
    assert pr_open_ok("OPEN", BRANCH, decoys + OPEN_LINE) is True
    assert pr_open_ok("OPEN", BRANCH, OPEN_LINE.rstrip("\n")) is True


@pytest.mark.parametrize(
    "state", ["MERGED", "CLOSED", "open", "", None, "null", True, 1]
)
def test_open_check_fails_for_every_state_but_open(state):
    assert pr_open_ok(state, BRANCH, OPEN_LINE) is False


@pytest.mark.parametrize(
    "refs",
    [
        "",
        None,
        "\n",
        f"{SHA}\trefs/heads/{BRANCH}-x\n",  # suffix
        f"{SHA}\trefs/heads/refs/heads/{BRANCH}\n",  # decoy
        f"{SHA}\trefs/tags/{BRANCH}\n",
        f"{BRANCH}\n",  # bare branch name
        f"{SHA[:7]}\trefs/heads/{BRANCH}\n",  # short commit id
        f"{SHA} refs/heads/{BRANCH}\n",  # a space in place of the tab
        f"{SHA}\trefs/heads/{BRANCH}\textra\n",
        "fatal: unable to access the remote\n",
    ],
)
def test_open_check_fails_closed_on_unusable_branch_output(refs):
    assert pr_open_ok("OPEN", BRANCH, refs) is False


@pytest.mark.parametrize("branch", ["a+b", "a(b)", "a.b", "a$b", "a{b}", "a|b", "a.*"])
def test_open_check_compares_the_branch_by_equality(branch):
    assert pr_open_ok("OPEN", branch, f"{SHA}\trefs/heads/{branch}\n") is True
    # A line for a different branch never matches, whatever the pattern characters say.
    assert pr_open_ok("OPEN", branch, f"{SHA}\trefs/heads/axb\n") is False
    assert pr_open_ok("OPEN", branch, f"{SHA}\trefs/heads/a\n") is False


@pytest.mark.parametrize("bad_branch", ["", "null", "HEAD", None])
def test_open_check_never_passes_a_missing_or_detached_branch(bad_branch):
    line = f"{SHA}\trefs/heads/{bad_branch}\n"
    assert pr_open_ok("OPEN", bad_branch, line) is False
    assert pr_open_ok("OPEN", bad_branch, OPEN_LINE) is False


def test_open_check_accepts_the_string_none_as_a_branch_name():
    assert pr_open_ok("OPEN", "None", f"{SHA}\trefs/heads/None\n") is True


def test_open_check_live_fixtures():
    """Captured live values, kept under
    .dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/repro/."""
    # Pull request 1556, from live-merged-pr-observation.txt (run 2026-12-20T23:21:06Z):
    # MERGED, head branch gone from origin (empty read), yet the head binding still
    # passes, which is why it cannot see the problem.
    sha_1556 = "8337fa9dfd3185eac3330c16965f4744154787b5"
    assert pr_head_ok(
        "clayphi/issue-1472", sha_1556, "clayphi/issue-1472", sha_1556, False
    )
    assert pr_open_ok("MERGED", "clayphi/issue-1472", "") is False
    # Pull request 1559, from live-merged-pr-observation.txt (run 2026-12-20T23:21:06Z):
    # MERGED, branch still on origin: only the state read catches it.
    line_1559 = (
        "2e6168b6e4f57fd6d38984107818c1daf8d3d500\trefs/heads/ironbelly/ember-seat-5c\n"
    )
    assert pr_open_ok("MERGED", "ironbelly/ember-seat-5c", line_1559) is False
    assert pr_open_ok("OPEN", "ironbelly/ember-seat-5c", line_1559) is True
    # The measured decoy, from ls-remote-measure.txt (run between 2026-12-20T23:06Z and
    # 23:07Z): the plain read prints a line for refs/heads/refs/heads/fix/x.
    decoy = "5ad93b4daf6b25ba82a3123f351acf2f8901d3f0\trefs/heads/refs/heads/fix/x\n"
    assert pr_open_ok("OPEN", "fix/x", decoy) is False


def test_pr_not_open_is_a_halt_reason_and_not_a_report_reason():
    """The open check at step 10(d) of the sync push writes it to terminal_halted."""
    assert "pr_not_open" in HALT_REASONS
    assert "pr_not_open" not in REPORT_REASONS


def test_plan_gate_ok_accepts_only_an_ok_result():
    """Issue 1147: Wave 0 reads the workflow gate's JSON with this check."""
    assert plan_gate_ok('{"status": "ok", "refusals": [], "packages": []}') is True
    assert plan_gate_ok('{"status": "ok"}') is True


@pytest.mark.parametrize(
    "result",
    [
        '{"status": "refused", "refusals": [{"package": "TASK-WF-x-20260101-000000"}]}',
        '{"status": "ok", "refusals": [{"package": "TASK-WF-x-20260101-000000"}]}',
        '{"refusals": []}',
        '{"status": "OK"}',
        "not json",
        '{"status": "ok"',
        "[]",
        '"ok"',
        "null",
        "",
        "   ",
        None,
        0,
    ],
)
def test_plan_gate_ok_fails_closed(result):
    assert plan_gate_ok(result) is False


def test_resume_branch_only_check():
    """On resume with a dangling push, only the branch is checked (local HEAD may already
    be the fix commit); the recorded target branch must be the PR head branch."""
    assert pr_branch_ok(BRANCH, BRANCH, False) is True
    assert pr_branch_ok("fix/other", BRANCH, False) is False
    assert pr_branch_ok(BRANCH, BRANCH, None) is False


# --- Push range (PR #287 review round 2): a push carries only the cycle's fix commit.


def test_push_parent_ok_single_commit_on_pr_head():
    assert push_parent_ok([SHA], SHA) is True
    assert push_parent_ok([SHA.upper()], SHA) is True
    assert push_parent_ok([SHA], SHA.upper()) is True
    # Unstripped history output (a trailing newline or space) fails closed.
    assert push_parent_ok([SHA + "\n"], SHA) is False
    assert push_parent_ok([SHA], " " + SHA) is False


def test_push_parent_ok_rejects_extra_local_commit():
    """An unreviewed local commit between the PR head and the fix becomes the fix's
    parent, so the fast-forward push would publish it too."""
    assert push_parent_ok([OTHER_SHA], SHA) is False


@pytest.mark.parametrize(
    "parents",
    [[], [SHA, OTHER_SHA], None, "not-a-list", [None]],
    ids=["root", "merge", "none", "string", "null-entry"],
)
def test_push_parent_ok_fails_closed_on_parent_shape(parents):
    assert push_parent_ok(parents, SHA) is False


@pytest.mark.parametrize("bad_sha", ["", "null", None, SHA[:7], SHA + "0", "g" * 40])
def test_push_parent_ok_fails_closed_on_bad_ids(bad_sha):
    assert push_parent_ok([bad_sha], SHA) is False
    assert push_parent_ok([SHA], bad_sha) is False
    # Equal on both sides must still fail.
    assert push_parent_ok([bad_sha], bad_sha) is False


def test_push_parent_ok_still_rejects_a_valid_merge_commit():
    """Issue #305: a conflict cycle's merge commit passes its own gate
    (`merge_parent_ok`) and is still refused by the fix-push gate, so the two parent
    checks stay disjoint and `push_parent_ok` is unchanged."""
    assert merge_parent_ok([SHA, OTHER_SHA], SHA, OTHER_SHA) is True
    assert push_parent_ok([SHA, OTHER_SHA], SHA) is False


def test_wave0_plan_gate_bullet_is_in_the_skill_and_says_what_it_is():
    """Issue 1147: Wave 0 runs the gate before creating anything, and says it is prose."""
    from pathlib import Path

    skill = (
        Path(__file__).resolve().parents[2]
        / "src/superclaude/skills/sc-pr-submit-protocol/SKILL.md"
    ).read_text(encoding="utf-8")
    bullet = next(
        ln for ln in skill.splitlines() if ln.startswith("- **Wave 0 plan gate")
    )
    assert "before `gh pr create` and before a `--pr <N>` attach" in bullet
    assert 'remediate.py gate --root . --base "origin/${BASE:?}"' in bullet
    assert "publish-ok record for that issue can lift a failed review" in bullet
    # pull request 1214, finding 3: a run with no issue context can still form the command
    assert "adding `--issue <N>` only when the launch prompt names an issue" in bullet
    assert "with no issue context omits `--issue`" in bullet
    assert "the gate then lifts nothing, so a refusal stands" in bullet
    assert "--base origin/<base> --issue <N>`" not in bullet
    # finding 4: with --pr the base is the PR's own base, read before the gate runs
    assert "for `--pr <N>`, the PR's own base branch, read first with" in bullet
    assert (
        '`gh pr view <N> --repo "${REPO:?}" --json baseRefName -q .baseRefName`'
        in bullet
    )
    assert "reason `plan_gate_base_unreadable`" in bullet
    assert "never the repository default" in bullet
    assert "superclaude.pr_submit.fsm.plan_gate_ok(result_json)" in bullet
    assert "status `terminal_halted`, reason `plan_gate_refused`" in bullet
    assert "a convergence point, not a deterministic layer" in bullet
    assert "may already have pushed" in bullet
    # it sits inside Wave 0, before the head binding that follows `gh pr create`
    assert skill.index("- **Wave 0 (all ordinals):**") < skill.index(bullet)
    assert skill.index(bullet) < skill.index("- **Wave 0 head binding")


def test_wave0_branch_name_note_warns_at_every_ordinal_and_never_refuses():
    """Issue 1418: the naming note is a warning, and L0 gets it too."""
    from pathlib import Path

    skill = (
        Path(__file__).resolve().parents[2]
        / "src/superclaude/skills/sc-pr-submit-protocol/SKILL.md"
    ).read_text(encoding="utf-8")
    notes = [
        ln for ln in skill.splitlines() if ln.startswith("- **Wave 0 branch-name note")
    ]
    assert len(notes) == 1
    note = notes[0]
    assert "every ordinal" in note
    assert "never a refusal" in note
    assert "~/.claude/HOW-WE-WORK.md" in note and "Worktrees and branches" in note
    assert "then continue the run" in note
    assert "src/superclaude" not in note
    # before the head binding bullet, which L0 skips
    assert skill.index("- **Wave 0 (all ordinals):**") < skill.index(note)
    assert skill.index(note) < skill.index("- **Wave 0 head binding")


def test_wave0_evidence_range_check_bullet_names_the_command_and_the_stop():
    """Issue 1591: Wave 0 refuses bulky evidence before the PR, and never skips silently."""
    from pathlib import Path

    skill = (
        Path(__file__).resolve().parents[2]
        / "src/superclaude/skills/sc-pr-submit-protocol/SKILL.md"
    ).read_text(encoding="utf-8")
    bullet = next(
        ln
        for ln in skill.splitlines()
        if ln.startswith("- **Wave 0 evidence range check")
    )
    # the base is a branch role, never a typed name (issue 1392)
    assert (
        '`superclaude evidence check --range "origin/${BASE:?}...HEAD"'
        ' --exclude "refs/remotes/origin/${NAME:?}"`' in bullet
    )
    assert "only commits on none of the protected remote branches" in bullet
    # the names come from the base branch's copy, and an unreadable file excludes nothing
    assert (
        '`git config --blob "origin/${BASE:?}:.github/branch-roles.conf" --get-regexp'
        in bullet
    )
    assert "pass no `--exclude`, so every commit of the range is checked" in bullet
    assert "before the first push of the run" in bullet
    assert "Only exit 0 passes" in bullet
    assert "`E-EVIDENCE-GUARD`" in bullet and "refusal lines" in bullet
    assert "has no `evidence` command also stops" in bullet
    assert "never a skip" in bullet
    assert "only when the repository owner makes it a required check" in bullet
    assert "src/superclaude" not in bullet
    assert skill.index("- **Wave 0 (all ordinals):**") < skill.index(bullet)
    assert skill.index(bullet) < skill.index("- **Wave 0 head binding")


def test_origin_suffix_other_than_git_is_refused():
    assert (
        origin_ok("https://github.com/acme/widgets.github.io", "acme/widgets") is False
    )


def test_pr_url_ending_in_the_target_needs_a_slash():
    assert (
        pr_target_ok("https://example.test/evilacme/widgets", "acme/widgets") is False
    )
