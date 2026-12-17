# Release PR: integration into master (ship gate open)

- PR: https://github.com/IronbellyOrg/IronClaude/pull/856 (state OPEN, not draft, MERGEABLE, head integration at 6011aaa18, base master)
- Opened 2026-11-26 on the fork only. Nothing was pushed, merged, tagged or released. No version bump. Nothing under `.claude/` was staged.
- Body file: /tmp/release-pr-gate-flip-body.md (ends with "Merge with a merge commit.")

## Checks before opening
- No other open PR targeted master.
- Commits promoted: 8 (PR 851 and its review fixes, 48 files). Model PR: 854.
- PR 844 (tag update rule) is already merged and already on master (merge commit 3cf7e2259), so it is not in this PR. The body says so.

## Review outcome (monitor 3, one round, no fix applied)
- Codex code review: completed, no findings.
- Codex security review: completed (04:24:50Z), no findings reported.
- Augment: one medium finding, thread still open and unreplied: `tests/hooks/fixtures/launch_level/ob_ctx_check.py:114`. `verdicts()` drops a verdict object whose status is outside `STATUS`, so a malformed verdict next to one valid verdict is invisible and `check()` can pass P5 without checking every verdict. Read against the code: plausible. It is test-helper hardening in code PR 851 merged, not the gate switch.
- CI: all checks listed passed (lint/plugin/sync/deps, doctor, swarm lanes, Test Summary, Python 3.10 tests).

## What I could not do
- Fix the Augment finding. The fix commit would be pushed to `integration`, which you forbade. No reply or resolve was posted on the thread.
- `/sc:pr-submit` has no `--body-file` flag, so the PR was opened with `gh pr create --repo IronbellyOrg/IronClaude --body-file`, then the monitor ran on it.
- The monitor needs the checkout on the PR head branch, so in the release-gate-flip worktree I ran `git switch -c integration origin/integration` (same commit 6011aaa18, nothing pushed). That worktree is now on local branch `integration`.

## Recommendation
Merge with a merge commit. File the checker hardening as a separate follow-up PR against integration.
