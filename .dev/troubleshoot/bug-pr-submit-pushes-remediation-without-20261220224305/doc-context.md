# Documentation Context Card

**Generated**: 2026-12-20T22:50:02Z
**Wave**: 1.5
**Scope**: src/superclaude/pr_submit

## Release context

- **Release**: None found under `.dev/releases/current/` or `.dev/releases/complete/` (the second folder does not exist). The only scoping artifact is the iteration story `/home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/iterations/iteration-4/stories/1153.md`.
- Line 23 of the story: "reuse the existing stop code `pr_not_open` and the section 3 wording of `refs/merge-guard.md` (no second code), run the check before every remediation push whatever `--merge-guard` says, and treat an unreadable state as a stop." It names a small pure helper next to `pr_head_ok` in `fsm.py` plus a state field added to the pre-push `gh pr view` read in Wave 6. Required test: a merged pull request with a deleted branch halts before the push.
- Cross-issue notes in the story (lines 24-26): issue 1047 must keep the OPEN stop and 1153 makes it independent of guard mode (1047 is already merged, so this is historical); issue 1102 touches only the round constants and does not conflict. The story's own line numbers are historical and were not used.

## Architectural docs consulted

| Doc | Currency | What it says |
|---|---|---|
| `docs/developer-guide/pr-submit-merge-guard.md` | current (CAUTION: its line numbers are pinned to tag v6.4.0) | Guard acts only at `--monitor 3`; `--merge-guard off` is a no-op (`mode_off`) and prints "Remediation is unprotected: --merge-guard off."; `checkpoint_decision` answers `HALT_PR_NOT_OPEN`. It does not describe the pre-push OPEN check as its own contract. |
| `docs/user-guide/commands.md` (735-752) | current | Names `pr_head_mismatch` for `--worktree`; no mention of `pr_not_open`. |
| `docs/user-guide/flags.md` (228-235) | current | `--merge-guard {draft,off}`, monitor 3 only; `off` is the supported path for draft-skipping workflows. |
| Seven pointer or index pages (branch-protection, upgrading, release-pipeline, test-suite-and-ci, contributing-code, developer-guide README and documentation-index) | current | No head-guard or OPEN content. |

No document states the contract that a remediation push first re-checks that the PR is OPEN. The code `pr_not_open` appears in no user or developer doc. Nothing in `PLANNING.md`, `CLAUDE.md`, `KNOWLEDGE.md`, `docs/reference`, `docs/analysis` or `docs/troubleshooting` matches.

## Restrictions / decisions that constrain the fix

1. A pure helper in `src/superclaude/pr_submit/fsm.py` must contain no `gh` or `git` word, anywhere in its text (`fsm.py:8-12`; test `tests/pr_submit/test_static_grep.py:136-147`, regex `\bgh\b|\bgit\b`). The same applies to `refs/state-machine.md` (its header, lines 8-12). The read itself lives in `SKILL.md`; the helper "consumes already-fetched data" (C10, C12).
2. Existing helpers are "Core-pure: a pure string check" that fail closed on `None`, `"null"` and malformed values, with no code caller, only SKILL prose callers (C13). The new helper follows that pattern.
3. Reuse the existing code `pr_not_open`; add no second stop code (story line 23).
4. The check must run whatever `--merge-guard` says, at every ordinal that reaches a push (story line 23; `refs/merge-guard.md:157`).
5. Keep the existing `pr_head_ok`, `headRefName == HEAD_BRANCH`, `push_parent_ok` and `merge_parent_ok` checks; the check is added, never replaces them (`refs/merge-guard.md:158`).
6. Every `gh` command in SKILL.md and its refs must carry `--repo "$REPO"` (test `tests/pr_submit/test_static_grep.py:107-133`, repo-scoping rule), and pinned phrases in tests quote the current `--json headRefName,headRefOid,isCrossRepository` string (`tests/pr_submit/test_static_grep.py:641`, `tests/pr_submit/test_merge_guard_protocol.py:684`).
7. No force push, push only to the PR head branch on origin, no push below L3 or under `--frozen-head` (SKILL.md:373-380; unchanged).

## Re-frame signals

- The issue's blanket claim that the flow never reads PR state is too broad: draft mode already reads it (`SKILL.md:339`). The real gap is that the read is conditional on `--merge-guard draft` and nothing checks the remote head branch.
- `refs/merge-guard.md:157` ("whatever the guard phase is, including `disabled`") reads as if the check were universal, but the ref is loaded only for draft mode, so the written promise and the loading rule disagree.
- No document, in any state, tells an operator or agent that a push to a merged or closed PR is refused.
