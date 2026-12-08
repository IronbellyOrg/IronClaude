---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-140954
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Bind full-submit pushes to the issue's own branch and refuse forced adds

Source: ./source.md
Goal: A launch session at level full-submit can push only to the branch recorded for its issue and cannot force-add ignored files, in both guard layers, with the main, master and integration refusals and every lower level unchanged.

## Constraints

- Level word records for `worktree` and `full` stay exactly one word; only a `full-submit` record gains a second line holding the branch. No lower level gains a permission or a new refusal.
- Fail closed: a `full-submit` record with no branch line allows commits but refuses every push, in both layers.
- The branch comes from a trusted source only: the launch script reads it from the worktree before the agent starts, or the coordinator passes the branch stored in the handoff record. The agent never supplies it.
- Forced-add handling is the issue's narrower option (refuse the forced add at level full-submit). A general approved-path list is not built.
- Edit installed primitives under `src/superclaude/` only. Run `make sync-dev` afterwards; never stage anything under `.claude/`. Posting to GitHub, including the reply on the PR 1125 thread, is the coordinator's step and is not done here.

## Phase 1: The launch record carries the branch

## Task 1: Write the branch into a full-submit launch record

Change `publish_pending` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (lines 1664-1688) to take an optional branch and, for the word `full-submit`, write `full-submit` then a newline, the branch and a newline. Refuse (`OSError` path already reported by `cmd_pending` and `cmd_launch`) a `full-submit` call with no branch and a branch that does not match `[A-Za-z0-9_][A-Za-z0-9._/-]*` (the same characters the push regex of the guard accepts). Add `--branch` to the `pending` parser (lines 2125-2132), required with `--level full-submit` and refused with the other levels, and print it back in the `cmd_pending` JSON. In `cmd_launch` (line 1995) read the current branch of the worktree `wt` with `git -C <wt> symbolic-ref --short HEAD` before `publish_pending` runs; a detached HEAD or a failure is a launch refusal with no record written.

Acceptance criteria:
- `publish_pending("worktree")` and `publish_pending("full")` still write exactly the word, and `publish_pending("full-submit", "x/issue-1")` writes `full-submit\nx/issue-1\n` with mode 0600.
- A `full-submit` call without a branch, and a branch with a space, a colon or a leading dash, raise an error and leave no file in `pending/`.
- `pending --level full-submit --branch <b>` prints `{"ok": true, "nonce": ..., "level": "full-submit", "branch": "<b>"}`; `pending --level full --branch <b>` exits with a parser error.
- `tests/skills/test_issue_orca_worktree.py` gains cases for the record text, both refusals, the parser rules and a launch on a detached HEAD; the existing launch tests that expect a `full-submit` record are updated to the two-line text and pass.
- Dependents still working: `cmd_pending` and `cmd_launch` (the only callers of `publish_pending`), and the `launch` parser, which needs no new flag.

## Task 2: Let the identity script accept the two-line record

Depends on: Task 1

In `src/superclaude/hooks/scripts/launch-job-identity.sh`, change `governed` (lines 177-186, with `LEVELS` at line 74) so the record is valid when its first line is one of the three level words and, only for `full-submit`, an optional second line is a branch of the allowed characters; any other extra text stays `invalid level`. The `worktree` and `full` records must still match only the bare word or the word with one trailing newline.

Acceptance criteria:
- `tests/hooks/test_launch_job_identity.py` shows `full-submit\nx/issue-1\n` and the bare `full-submit` governed, and `full\nx\n`, `worktree\nx\n` and `full-submit\nbad branch\n` refused as `invalid level`.
- The pre-push hook, which calls `launch-job-identity.sh identify` (`src/superclaude/hooks/scripts/launch-level-pre-push.sh:65`), still receives one of its four expected output lines for each record; `tests/hooks/test_launch_level_guard_with_identity.py` still passes.

## Phase 2: First-layer guard enforcement

## Task 3: Bind full-submit pushes to the recorded branch in the guard

Depends on: Task 2

In `src/superclaude/hooks/scripts/launch-level-guard.sh` read the whole record with a bounded read instead of `read -r -N 13` (lines 264-267 and the same read in `ll_link_take`, lines 303-311): split the first line (level word, as now) from the optional second line (branch, set as `LL_BR` only for `full-submit` and only when it matches the allowed characters). In the canonical push block (lines 736-747) add the class `OFFBRANCH` when the level is `FS` and the checked destination `LL_D` is not exactly `LL_BR`, or `LL_BR` is empty. Add `OFFBRANCH` to the decision loop (lines 809-830): `OFFBRANCH:FS` denies with a new message id `LL-OFF-BRANCH`, and the other levels never get the class. Put the new message in `ll_say` (lines 41-113; what it blocks, why: a full-submit session publishes only its own issue branch, how to continue: push `git push origin <recorded branch>`), keep the existing `PROTECTED` and `PUSHFORM` classes and their precedence, and raise the stamp on line 10 to `launch-level-guard-version: 4` together with `GUARD_VERSION_LINE` at `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1015`. Add the message row to the table in `docs/designs/sc-issue-launch-level-hook.md` next to the `LL-PROTECTED` row (line 243) and mention the class in the precedence line (line 100).

Acceptance criteria:
- At `FS` with branch `x/issue-1`: `git push origin x/issue-1`, `git push -u origin x/issue-1` and `git push origin HEAD:x/issue-1` style forms the guard already accepts pass; `git push origin attacker`, `git push origin x/issue-1:attacker` and `git push origin refs/heads/other` are blocked with `LL-OFF-BRANCH`; `git push origin main`, `master` and `integration` are still blocked with `LL-PROTECTED`.
- A bare `full-submit` record (no branch line) blocks every push with `LL-OFF-BRANCH` but still allows `git commit`.
- At `W`, `WA` and `F` every command gets the same decision as before; the class x level matrix in `tests/hooks/test_launch_level_guard.py` (around lines 783-872) is extended with `OFFBRANCH` and its existing rows are unchanged.
- `tests/hooks/test_launch_level_guard.py` (its `IDS` list and the comparison with the design table of section 9), `tests/hooks/test_launch_level_guard_worker.py` (nonce tests near lines 338-417) and `tests/hooks/test_launch_level_guard_with_identity.py` pass after their `full-submit` records are changed to the two-line text; a successful approved-branch push is one of the new tests.
- `tests/skills/test_issue_orca_worktree.py` passes with the new `GUARD_VERSION_LINE`; `make verify-sync` passes after `make sync-dev`.

## Task 4: Refuse forced adds of ignored files at full-submit

Depends on: Task 3

In the git subcommand table of `src/superclaude/hooks/scripts/launch-level-guard.sh` (line 727) take `add` out of the no-class list and give it its own branch that scans the words after the subcommand (index `LL_SI`) up to a bare `--`: a word `-f`, a short-option cluster that contains `f` (for example `-fA`, `-Af`), or a long option that is a prefix of `--force` of at least `--f` adds the class `FORCEADD`. Handle `apply` the same way when its options include `--index`, `--cached` or an abbreviation of them, because `git apply --cached` stages a new file without consulting ignore rules. Add `FORCEADD` to the decision loop (lines 809-830): `FORCEADD:FS` denies with a new message id `LL-FORCE-ADD`, and `W`, `WA` and `F` allow it exactly as today. Add the message to `ll_say`, the table in `docs/designs/sc-issue-launch-level-hook.md`, and a "declared limits" note in that design doc that editing `.gitignore` and then running a plain `git add` is not caught, with the approved-path list named as the follow-up if the owner wants it closed.

Acceptance criteria:
- At `FS`: `git add -f .env`, `git add --force .env`, `git add --fo .env`, `git add -Af`, `git -C sub add -f x`, `git-add -f x` and `git apply --cached p.patch` are blocked with `LL-FORCE-ADD`; `git add .`, `git add src/a.py`, `git add -A`, `git add -- -f` (a file named `-f`) and `git apply p.patch` still pass.
- At `W`, `WA` and `F` the same commands get the decision they get today.
- Message precedence in the loop leaves every existing refusal (TAMPER, MERGE, PROTECTED and the others) ahead of the new classes; the `IDS` list and design-table comparison in `tests/hooks/test_launch_level_guard.py` include the two new ids and pass.
- Dependents checked: `LL_CLASSES` consumers in the decision loop only; `tests/hooks/test_launch_level_guard_l2_tokens.py` and `tests/hooks/test_launch_level_observations.py` still pass.

## Phase 3: Second-layer push hook

## Task 5: Bind the git push hook to the recorded branch

Depends on: Task 3

In `src/superclaude/hooks/scripts/launch-level-pre-push.sh`, when the actor is `governed` (session id from the identity line, `l2_actor` at lines 52-101), read that session's record from `$L2_HOME/.claude/state/launch-level/sessions/<session id>` (a regular file owned by the user, not a symlink, read with a bounded read) and, only when its first line is `full-submit`, refuse any pushed record whose destination `F3` is not exactly `refs/heads/<branch>` from the second line, or when the second line is missing. Keep the three protected refs and the malformed-stream refusal as they are, keep the exit codes (1 refuses, 2 refuses a malformed stream) and keep the rule that an ordinary actor exits 0 without reading stdin. A record that cannot be read for a `governed` full-submit session counts as no branch. Add a refusal message with its own id `L2-OFF-BRANCH` next to `L2-PROTECTED` (line 198). Raise the stamp at line 2 to `launch-level-pre-push-version: 3` together with `L2_VERSION_LINE` at `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1016`.

Acceptance criteria:
- `tests/hooks/test_launch_level_pre_push.py` shows: a governed full-submit session pushing `refs/heads/x/issue-1` exits 0; `refs/heads/attacker`, `refs/tags/v1` and a push of several refs where one is off-branch exit 1 with `L2-OFF-BRANCH`; a missing branch line exits 1; a governed session at `worktree` or `full` behaves as before (only the three protected refs refused); an ordinary actor still exits 0 silently.
- The existing protected-ref cases for `governed`, `unknown` and `human` actors in `test_launch_level_pre_push.py` and the malformed-record cases in `tests/hooks/test_launch_level_pre_push_records.py` are unchanged and pass.
- `tests/skills/test_issue_orca_worktree.py` passes with the new `L2_VERSION_LINE` (it checks the packaged hook text at `orca_worktree.py:1380`).

## Phase 4: Coordinator route and thread reply

## Task 6: Tell the coordinator to pass the branch to pending

Depends on: Task 1

In `src/superclaude/core/WORKER-CONTRACT.md`, change step H7 (line 417) so that for level `full-submit` the coordinator runs `pending --level full-submit --branch <the branch field of the handoff record>`, and state in the full-submit worker exception (around line 300) that the permission to push is the recorded issue branch only. Leave the text for the other levels as it is.

Acceptance criteria:
- H7 names `--branch` for `full-submit` only and says the branch is taken from the handoff record (`branch`, validated at `src/superclaude/cli/issue_pipeline/handoff.py:167-176`), never from the worker.
- Tests that read this contract text, if any (found with a search for `H7` and `pending --level` under `tests/`), pass; no file under `.claude/` is staged after `make sync-dev`.

## Task 7: Write the reply for the Codex thread on PR 1125

Depends on: Task 5

Write `./artifacts/pr1125-thread-reply.md` in this package: the reply text for the Codex security thread at https://github.com/IronbellyOrg/IronClaude/pull/1125#discussion_r4782991563, saying in plain words which refusals now exist (off-branch push in both layers, forced add), what is still not covered (the `.gitignore` edit route and the approved-path option), and the pull request that carries the fix once its number is known. The executor does not post it and does not resolve the thread; the coordinator does both after merge.

Acceptance criteria:
- The file exists under `./artifacts/`, names the guard layers and the two new message ids `LL-OFF-BRANCH` and `LL-FORCE-ADD`, and states the declared limit from Task 4.
- Nothing is posted to GitHub by this task.
