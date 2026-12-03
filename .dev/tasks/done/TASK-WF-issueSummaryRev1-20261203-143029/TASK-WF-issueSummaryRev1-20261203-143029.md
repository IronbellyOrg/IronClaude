---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummaryRev1-20261203-143029
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Bind full-submit pushes to the issue's own branch and refuse forced adds

Source: ./source.md
Goal: A launch session at level full-submit can push only to the branch recorded for its issue, read from the worktree by a script and not typed by an agent, and cannot force-add files, in both guard layers, with the main, master and integration refusals and every lower level unchanged, and with every existing test and mirror kept consistent.

## Constraints

- Level records for `worktree` and `full` stay exactly one word; only a `full-submit` record gains a second line holding the branch. No lower level gains a permission or a new refusal, and a launch at `worktree` or `full` must behave exactly as today.
- Fail closed: a `full-submit` record whose second line is missing or invalid allows commits but refuses every push, in both layers.
- The branch is never taken from agent-typed text. It is read from the worktree with `git -C <worktree path> symbolic-ref --short HEAD` by the script that writes the record, and must be the issue's own branch: its last path component is `issue-<N>` or starts with `issue-<N>-`.
- Forced-add handling is the narrower option the issue allows (refuse the forced add at level full-submit). An approved-path list is not built; the limits of the refusal are declared in the design document.
- Each hook script under `src/superclaude/hooks/scripts/` has a byte-identical copy under `plugins/superclaude/hooks/scripts/`; every task that edits a script copies it over its mirror. Edit installed primitives under `src/superclaude/` only; run `make sync-dev` afterwards and stage nothing under `.claude/`.
- Posting to GitHub, including the reply on the PR 1125 thread, is the coordinator's step and is not done by the executor.

## Phase 1: The launch record carries a checked branch

## Task 1: Write the checked branch into a full-submit launch record

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` add a helper `issue_branch(wt, number)` that runs `git -C <wt> symbolic-ref --short HEAD` and returns the branch, or raises when HEAD is detached, the lookup fails, the name does not match `[A-Za-z0-9_][A-Za-z0-9._/-]*`, or its last path component is not `issue-<number>` or `issue-<number>-...`. Change `publish_pending` (lines 1664-1688) to take an optional branch: for the word `full-submit` it requires a branch and writes `full-submit`, a newline, the branch and a newline (mode 0600); for `worktree` and `full` it writes the bare word as today and refuses a branch. In `cmd_launch` (line 1995) call `issue_branch(wt, number)` only when `args.submit` is set, before `publish_pending`; a refusal there is a failed launch with no record written and an unchanged result for the other levels. Extend the `pending` parser (lines 2125-2132) with `--number`, `--worktree` and `--branch`: for `--level full-submit` all three are required and `cmd_pending` (line 1691) writes the record with the branch that `issue_branch` reads from `--worktree`, refusing when it differs from `--branch` (the handoff record's value) or does not belong to `--number`; for the other levels the three flags are refused. `cmd_pending` prints the branch it wrote.

Acceptance criteria:
- `publish_pending("worktree")` and `publish_pending("full")` still write exactly the word; `publish_pending("full-submit", "x/issue-1")` writes `full-submit\nx/issue-1\n`; a full-submit call without a branch, and a branch with a space, a colon or a leading dash, raise and leave nothing in `pending/`.
- `issue_branch` returns `ironbelly/issue-1143` for number 1143 and refuses a detached HEAD, a branch `ironbelly/issue-11430`, a branch `attacker` and a branch `x/issue-1143/../y`.
- `pending --level full-submit --number 1143 --worktree <wt> --branch <b>` succeeds only when `<b>` equals the worktree's branch; `pending --level full --worktree <wt>` exits with a parser error; `pending --level full-submit` with a `--branch` that is not the worktree's branch is refused.
- A launch at `worktree` or `full` from a worktree on a detached HEAD still succeeds exactly as before (regression test); a launch with `--submit` from a detached HEAD fails with no record written.
- `tests/skills/test_issue_orca_worktree.py` gains these cases, and its existing launch and pending tests that build a `full-submit` record are updated to the two-line text and pass. The callers `cmd_pending` and `cmd_launch` are the only callers of `publish_pending`.

## Task 2: Let the identity script accept the two-line record

Depends on: Task 1

In `src/superclaude/hooks/scripts/launch-job-identity.sh` change `governed` (lines 177-186, with `LEVELS` at line 74) so a record is valid when its first line is a level word and, only for `full-submit`, an optional second line is any single printable line of at most 255 characters (the two guards judge the branch value, not the selector; F1); any other extra text stays `invalid level`. `worktree` and `full` records still match only the bare word or the word with one trailing newline. Copy the edited script over `plugins/superclaude/hooks/scripts/launch-job-identity.sh`.

Acceptance criteria:
- `tests/hooks/test_launch_job_identity.py` shows `full-submit\nx/issue-1\n` and bare `full-submit` governed, and `full-submit\nbad branch\n` governed (F1); `full\nx\n` and `worktree\nx\n` are refused as `invalid level`.
- The bound-session adapter (`launch-job-identity.sh` line 451 onward) and the pre-push hook call at `src/superclaude/hooks/scripts/launch-level-pre-push.sh:65` still get one of their expected output lines for each record; `tests/hooks/test_launch_level_guard_with_identity.py` passes.
- `tests/cli/test_install_hooks.py` (the mirror byte-equality check near line 977) passes with the copied plugin mirror.

## Phase 2: First-layer guard enforcement

## Task 3: Bind full-submit pushes to the recorded branch in the guard

Depends on: Task 2

In `src/superclaude/hooks/scripts/launch-level-guard.sh` replace the 13-byte record read at lines 264-267 and the same read in `ll_link_take` (lines 303-311) with a bounded read of the whole record: the first line is the level word as now; for `full-submit` an optional second line that matches the allowed branch characters is `LL_BR`, and a record whose second line is present but invalid is treated as `full-submit` with an empty `LL_BR` (every push refused, commits still allowed). In the canonical push block (lines 736-747) add the class `OFFBRANCH` when the level is `FS` and the checked destination `LL_D` is not exactly `LL_BR`, `LL_BR` is empty, or the source (the part before the colon) is neither `LL_BR` nor `HEAD` (F3). Add `OFFBRANCH` to the decision loop (lines 809-830): `OFFBRANCH:FS` denies with the new message id `LL-OFF-BRANCH` (added to `ll_say`, lines 41-113: what is blocked, why a full-submit session publishes only its own issue branch, and the exact command to run), and the other levels never get the class. Keep `PROTECTED` and `PUSHFORM` and their precedence. Raise the stamp on line 10 to `launch-level-guard-version: 4` together with `GUARD_VERSION_LINE` at `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1015`. Update every test that hard-codes version 3: `tests/hooks/test_launch_level_guard.py` (lines 265 and 4756-4758) and `tests/skills/test_issue_orca_worktree.py` (lines 1426, 2192, 2198 and 2356). Add the message row next to `LL-PROTECTED` (line 243) of `docs/designs/sc-issue-launch-level-hook.md` and the class to the precedence line (line 100). Copy the edited guard over `plugins/superclaude/hooks/scripts/launch-level-guard.sh`.

Acceptance criteria:
- At `FS` with branch `x/issue-1`: `git push origin x/issue-1`, `git push -u origin x/issue-1`, `git push origin HEAD:x/issue-1` and `git push origin x/issue-1:x/issue-1` (F3) pass; `git push origin attacker`, `git push origin x/issue-1:attacker`, `git push origin refs/heads/other` and `git push origin refs/stash:x/issue-1` (F3) are blocked with `LL-OFF-BRANCH`; `git push origin main`, `master` and `integration` are still blocked with `LL-PROTECTED`.
- A bare `full-submit` record, and one whose second line is invalid, block every push with `LL-OFF-BRANCH` and still allow `git commit`; the invalid-line case is tested with the real identity selector, and a second line that does not match the branch pattern counts as no branch (F1).
- At `W`, `WA` and `F` every command gets the decision it gets today; the class x level matrix in `tests/hooks/test_launch_level_guard.py` (around lines 783-872) gains an `OFFBRANCH` row and its existing rows are unchanged.
- `tests/hooks/test_launch_level_guard.py` (the `IDS` list and the comparison with the design table), `tests/hooks/test_launch_level_guard_worker.py` (nonce tests near lines 338-417) and `tests/hooks/test_launch_level_guard_with_identity.py` pass after their `full-submit` records are changed to the two-line text; a successful approved-branch push is one of the new tests.
- `tests/skills/test_issue_orca_worktree.py` and `tests/cli/test_install_hooks.py` (guard mirror check at line 1145) pass.

## Task 4: Refuse forced adds at full-submit

Depends on: Task 3

In the git subcommand table of `src/superclaude/hooks/scripts/launch-level-guard.sh` (line 727) take `add` and `apply` out of the no-class list and give each its own branch. For `add`, scan the words after the subcommand (index `LL_SI`) up to a bare `--`: a word `-f`, a short-option cluster that contains `f` (for example `-fA`, `-Af`), or a long option that is a prefix of `--force` of at least `--f` gives the class `FORCEADD`. For `apply`, the options `--index`, `--cached`, `-3`, `--3way` and unambiguous prefixes of them give `FORCEADD`. Because the flattened word view (line 436) hides brace expansion, variables and substitutions, an `add` or `apply` word whose own segment holds `$`, a backtick, or a glob or brace character (`LL_GLOB`, set at line 465) also gives `FORCEADD`. Run this scan for every `git` word and every dashed git word (`git-add`) in the command, ahead of the command-position `continue`, checking the options in that word's own segment (F2). Give `stash` its own branch in the same table and the same every-git-word scan, with the same matching as `add` (F3): scan the words after the subcommand up to a bare `--`; a word `-a`, a short-option cluster that contains `a` (for example `-ua`, `-au`), or a long option that is a prefix of `--all` of at least `--a` gives `FORCEADD`, and so does a `stash` word whose own segment holds `$`, a backtick, or a glob or brace character (F3). Add `FORCEADD` to the decision loop (lines 809-830): `FORCEADD:FS` denies with the new message id `LL-FORCE-ADD` (added to `ll_say` and to the table in `docs/designs/sc-issue-launch-level-hook.md`), and `W`, `WA` and `F` allow it exactly as today. Add a "declared limits" note to that design document: editing `.gitignore` and then a plain `git add`, and copying or renaming an ignored secret to a non-ignored name and then a plain `git add`, are not caught, and an approved-path list is the follow-up that would close them. Copy the guard over its plugin mirror.

Acceptance criteria:
- At `FS` these are blocked with `LL-FORCE-ADD`: `git add -f .env`, `git add --force .env`, `git add --fo .env`, `git add -Af`, `git -C sub add -f x`, `git-add -f x`, `git add -{f,f} .env`, `git add $F .env`, `git add $(printf -- -f) .env`, `git add -[f] .env`, `git apply --cached p.patch`, `git apply -3 p.patch`, `find . -name .env -exec git add -f {} +` (F2), `git stash -a`, `git stash --all`, `git stash --al`, `git stash --a`, `git stash -ua`, `git stash -{a,a}`, `git stash $A` and `find . -name x -exec git stash -a \;` (F3).
- At `FS` these still pass: `git add .`, `git add src/a.py`, `git add -A`, `git add -- -f` (a file named `-f`, with no glob character), `git apply p.patch`, `git add . && ls *.py` and `git add . && git commit -m "fix {x}"` (F2), `git stash` and `git stash -u` (F3).
- At `W`, `WA` and `F` the same commands get the decision they get today.
- Existing refusals (TAMPER, MERGE, PROTECTED and the others) keep their precedence over the new classes; the `IDS` list and design-table comparison in `tests/hooks/test_launch_level_guard.py` include `LL-OFF-BRANCH` and `LL-FORCE-ADD` and pass; `tests/hooks/test_launch_level_guard_l2_tokens.py` and `tests/hooks/test_launch_level_observations.py` still pass.

## Phase 3: Second-layer push hook

## Task 5: Bind the git push hook to the recorded branch

Depends on: Task 3

In `src/superclaude/hooks/scripts/launch-level-pre-push.sh`, when the actor is `governed` (session id from the identity line, `l2_actor` at lines 52-101), read that session's record from `$L2_HOME/.claude/state/launch-level/sessions/<session id>` (a regular file owned by the user, not a symlink, bounded read) and, only when its first line is `full-submit`, refuse any pushed record whose destination `F3` is not exactly `refs/heads/<branch>` from the second line, or when that line is missing, invalid or unreadable. Keep the three protected refs, the malformed-stream refusal (exit 2), exit 1 for a refusal, and the rule that an ordinary actor exits 0 without reading stdin; a governed session at `worktree` or `full` behaves as before. Add the refusal message `L2-OFF-BRANCH` next to `L2-PROTECTED` (line 198). Raise the stamp at line 2 to `launch-level-pre-push-version: 3` together with `L2_VERSION_LINE` at `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1016`; copy the hook over `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`; then set `L2_VERSION_LINE` in `tests/cli/test_install_hooks.py` (line 1151) to the new line and `L2_HOOK_SHA256` (line 1152) to the sha256 of the new file.

Acceptance criteria:
- `tests/hooks/test_launch_level_pre_push.py` shows: a governed full-submit session pushing `refs/heads/x/issue-1` exits 0; `refs/heads/attacker`, `refs/tags/v1` and a multi-ref push with one off-branch ref exit 1 with `L2-OFF-BRANCH`; a missing or invalid branch line exits 1, tested with the real identity selector (F1); governed `worktree` and `full` sessions refuse only the three protected refs; an ordinary actor exits 0 silently.
- The existing protected-ref cases for the `governed`, `unknown` and `human` actors and the malformed-record cases in `tests/hooks/test_launch_level_pre_push_records.py` pass unchanged.
- `tests/cli/test_install_hooks.py` (version line at 1166, sha256 pin at 1169-1175, mirror equality at 1163) and `tests/hooks/test_launch_level_pre_push.py` (version and hash read at 1108-1113) pass; `tests/skills/test_issue_orca_worktree.py` passes with the new `L2_VERSION_LINE` (checked at `orca_worktree.py:1380`).

## Phase 4: Coordinator route and thread reply

## Task 6: Tell the coordinator to pass the worktree to pending

Depends on: Task 1

In `src/superclaude/core/WORKER-CONTRACT.md` change step H7 (line 417) so that for level `full-submit` the coordinator runs `pending --level full-submit --number <N> --worktree <the worktree_path of the handoff record> --branch <the branch of the handoff record>`; the script reads the branch from the worktree and refuses a mismatch, so the handoff value is only a cross-check. State in the full-submit worker exception (around line 300) that the permission to push is the recorded issue branch only, read by the script. Leave the text for the other levels as it is.

Acceptance criteria:
- H7 names the three flags for `full-submit` only and says the script, not the worker, reads the branch.
- A search for `H7` and `pending --level` under `tests/` finds the tests that read this contract text, and they pass; `make sync-dev` leaves no `.claude/` path staged.

## Task 7: Write the reply for the Codex thread on PR 1125

Depends on: Task 5

Write `./artifacts/pr1125-thread-reply.md` in this package: the reply text for the Codex security thread at https://github.com/IronbellyOrg/IronClaude/pull/1125#discussion_r4782991563. It states which refusals now exist (off-branch push in both layers, forced add), that the branch is read from the worktree by the script on both routes, what is still not covered (the `.gitignore` edit route and the rename-then-plain-add route, with the approved-path list as the follow-up), and the pull request that carries the fix once its number is known. The executor does not post it and does not resolve the thread; the coordinator posts the reply and resolves the thread after merge, and records that in the issue's result file.

Acceptance criteria:
- The file exists under `./artifacts/`, names both guard layers and the message ids `LL-OFF-BRANCH`, `LL-FORCE-ADD` and `L2-OFF-BRANCH`, and states both declared limits from Task 4.
- The file names the coordinator as the owner of posting and resolving; nothing is posted to GitHub by this task.
