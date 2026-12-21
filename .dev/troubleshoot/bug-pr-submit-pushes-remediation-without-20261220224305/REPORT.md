# Troubleshoot Report

**Target**: /sc:pr-submit pushes a remediation without checking that the pull request is still open, so a fix can reach a merged or closed pull request's obsolete branch (issue 1153; scope `src/superclaude/pr_submit`)
**Type**: bug
**Tier reached**: 2
**Confidence**: 0.83
**Status**: success
**Escalation reason**: low_confidence
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/doc-context.md
**Duration**: 3095
**Date**: 2026-12-20T23:34:40Z

---

## In plain words

Background: When the PR-repair command runs with its draft protection turned off, nothing checks that the pull request is still open or that its branch still exists before it pushes a fix, and the check it does have for the draft case is missing from the push path that handles merge conflicts.
What each answer does: No answer needed. The launch of this issue (level full, with `--fix`) already asks for the plan, so the next step builds the repair plan; the report leaves no other decision open.
Risks: The fix adds one check in text that an agent follows, so the agent can still skip it; a flaky network read would stop a push that was fine (the safe direction, re-run to continue); and no live push was tried; that GitHub keeps a merged pull request's branch fields was checked by a read-only look at a merged pull request of this fork (number 1556), not by a push.

## Summary

The only check that a pull request is still OPEN before a repair push lives in the draft-protection step, which runs only when `--merge-guard draft` is on; the general pre-push guard reads the branch name and commit ids, which GitHub still returns for a merged pull request whose branch was deleted, and nothing reads whether the branch still exists on the remote. The conflict-sync push path repeats that guard and has no OPEN check even in draft mode. The supported fix is one small pure check beside `pr_head_ok`, fed by a fresh state read and the exact `ls-remote` line, run from one new always-loaded step before every push and from a matching step 10(d) in the sync path, reusing the stop code `pr_not_open`. The diagnosis rests on source reading, a model of the protocol and a read-only look at two merged pull requests of this fork; no push was made.

## Documentation Context

- **Relevant refs**: `.dev/iterations/iteration-4/stories/1153.md`, `docs/developer-guide/pr-submit-merge-guard.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md` (plus seven index or pointer pages)
- **Documented behavior**: the story records the decision "reuse the existing stop code `pr_not_open` and the section 3 wording of `refs/merge-guard.md` (no second code), run the check before every remediation push whatever `--merge-guard` says, and treat an unreadable state as a stop"; `refs/merge-guard.md` section 3 promises the OPEN read "whatever the guard phase is"; no user or developer doc states the contract or the code `pr_not_open`.
- **Restrictions honored**: a new helper in `fsm.py` and any new line in `refs/state-machine.md` contain no `gh` or `git` word; every `gh` command keeps `--repo "$REPO"`; the existing stop code is reused; no push is forced.
- **Restrictions overridden**: None
- **Card path**: .dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/doc-context.md

## Diagnosability Context

**Verdict**: partial
**Complexity classification**: trivial
**Captured-bytes (failing run)**: n/a

The run log records push events with commit ids and branch names but no pull request state, so nothing after the fact shows that the state was never checked; the console notice for `--merge-guard off` does not mention state. The diagnosis does not depend on a failing run (it is a missing check read from source), but no live pull request was read. The fix adds the observed state and branch presence to the halt event.

(Full card: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/diagnosability-context.md)
(Tasklist (informational): /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/diagnosability-tasklist.md)

## Diagnosis

**Root cause**: With `--merge-guard off` (and in the sync push path in any mode) no step the protocol prescribes reads the pull request's `state` or checks that the remote head branch exists before `git push`; the head guard's fields survive a merge and a branch deletion, so the guard passes for a merged pull request.

**Cause class**: Missing precondition check (protocol text and its pure helpers); not a coding slip.

**Detailed explanation**: The general pre-push head guard re-reads only `headRefName`, `headRefOid` and `isCrossRepository` and requires `pr_head_ok` (Evidence 1, 5). GitHub documents these fields as returned "even if the ref has been deleted" (behaviour row 1), and a read of pull request 1556 on this fork (MERGED, branch gone from origin) still returned both fields (Evidence 13), so a merged pull request with a deleted branch passes. The one OPEN rule sits in a bullet headed "L3 with `--merge-guard draft` only" (Evidence 2), and the code that maps a non-OPEN state to `pr_not_open` is reached only through the guard's own decisions, which return `mode_off` first when the guard is off (Evidence 6). The sync push repeats the head guard without an OPEN rule (Evidence 4). The model driver confirms the written protocol lets a MERGED pull request through in off mode (Evidence 8). The narrower reading from the calibrator: a resumed off-mode run loads the exit and resume sections of `refs/merge-guard.md`, which are inert in off mode, so resume does not close the gap either.

The reported headline is a missing check, not an emitted value, so the rule for headlines absent from a failing run does not apply (calibrated confidence is 0.83, above 0.5).

## Evidence

1. `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338` — "**Pre-push head guard, before `push_decision`:** re-read `gh pr view <N> --repo "$REPO" --json headRefName,headRefOid,isCrossRepository` and require `pr_head_ok(...)`"; the field list has no `state`.
2. `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:339` — "**Wave 6 merge guard (L3 with `--merge-guard draft` only):** ... the guard's read must show the PR `OPEN`, otherwise append `terminal_halted` with reason `pr_not_open`".
3. `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:155-158` — "The PR must show `OPEN`; otherwise halt ... This read applies whatever the guard phase is, including `disabled`, and at every ordinal that reaches the push." (the ref is loaded for the draft guard; the written promise and the loading rule disagree)
4. `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:156-164` — step 10 "is the Wave 6 pre-push head guard with three deltas", its read is `--json headRefName,headRefOid,isCrossRepository`, failure `sync_head_mismatch`; the push at line 197 is `git push origin <target_sha>:<HEAD_BRANCH>`.
5. `src/superclaude/pr_submit/fsm.py:665-689` — `pr_head_ok(local_branch, local_sha, head_ref_name, head_ref_oid, cross_repo, ...)` is a pure string check with no state and no remote-branch input.
6. `src/superclaude/pr_submit/merge_guard.py:515-516` and `:578-579` — `if read.state != "OPEN":` returns `GuardDecision(GuardAction.HALT_PR_NOT_OPEN, "pr_not_open")`; the guard's engage, checkpoint and final-release decisions call `_inert` first (`:488-495`), which returns `"mode_off"`, and `_open_gate` is reached only from those decisions and the post-ready decision (the post-ready window runs only after a guarded release).
7. `tests/pr_submit/test_merge_guard_scenarios.py:290-298` — `def pre_push(self):` returns `True` at once when `not self.active` (a mode-off run makes no read).
8. Command: `uv run pytest .dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/repro/test_repro_unchecked_state.py -q -p no:cacheprovider -o pythonpath=.` → `3 passed in 0.65s`: `pr_head_ok("fix/x", "a"*40, "fix/x", "a"*40, False)` is `True`; with the guard off a MERGED pull request passes `pre_push()` with no `terminal_halted` event and no PR read; in draft mode it halts with `pr_not_open` (this models the protocol text; it is not a live run).
9. Command: `uv run pytest .dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/repro/test_repro_ls_remote_tail.py -q -s -p no:cacheprovider -o pythonpath=.` → `1 passed in 0.13s`; with the branch deleted and a decoy ref `refs/heads/refs/heads/fix/x` present, `ls-remote --exit-code origin refs/heads/fix/x` exited 0 and printed the decoy line (raw output: `repro/ls-remote-measure.txt`; git 2.47.3, local bare repository).
10. `src/superclaude/pr_submit/conflicts.py:151-178` — `HALT_REASONS` lists the conflict-path halt reasons and does not contain `pr_not_open`.
11. `tests/pr_submit/test_merge_guard_protocol.py:682-687` and `:849-857` — the pre-push sentence containing `--json headRefName,headRefOid,isCrossRepository` is pinned byte for byte, exactly once, inside the Wave 6 line; `tests/skills/test_worker_contract.py:3472-3475` keys the whole Wave 6 line by its exact text.
12. behaviour-definition: row 1 (GraphQL `PullRequest.headRefName` and `headRefOid` are returned "even if the ref has been deleted"), row 3 (`ls-remote --exit-code` exits 2 when no matching ref is found) and row 4 (the measurement of Evidence 9), in `.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/behaviour-definitions.md`.
13. Command (read-only, against the fork only, run at 2026-12-20T23:21:06Z; raw output in `repro/live-merged-pr-observation.txt`): `gh pr view 1556 --repo IronbellyOrg/IronClaude --json number,state,headRefName,headRefOid,isCrossRepository` → `{"headRefName":"clayphi/issue-1472","headRefOid":"8337fa9dfd3185eac3330c16965f4744154787b5","isCrossRepository":false,"number":1556,"state":"MERGED"}`, and an `ls-remote` of `refs/heads/clayphi/issue-1472` on origin printed nothing (branch gone). For pull request 1559 the same read gave `state` `MERGED` with the head fields, and its branch `ironbelly/ember-seat-5c` is still on origin at the same commit id. A merged pull request whose branch was deleted therefore still passes the head fields that `pr_head_ok` compares.
14. Command (read-only, fork only; raw output in `repro/live-state-word-observation.txt`, run at 2026-12-20T23:30:53Z and 23:30:58Z): `gh pr view 1556 --repo IronbellyOrg/IronClaude --json state -q .state | od -c` → `M E R G E D \n`; the same kind of read on open pull request 1563 (`--json state,isDraft,headRefName -q '.state'`) → `O P E N \n`; `ls-remote origin refs/heads/clayphi/issue-1472` exited 0 with no output, and exited 2 with the exit-code option. So the bare state word the helper compares is what live `gh` prints, and the deleted branch of 1556 behaves as behaviour row 3 says.

## Proposed Fix

**Design (the merged proposal; `candidate-fixes.md`)**: an additive change that edits no pinned sentence.

1. `src/superclaude/pr_submit/fsm.py`, after `pr_head_ok`: add `pr_open_ok(state, head_branch, remote_refs) -> bool`. True only when `state` (stripped) equals `OPEN`, `head_branch` is a real name (not empty, `null` or `HEAD`), and some line of `remote_refs` splits on the tab into a full 40-hex commit id and a ref exactly equal to `refs/heads/` plus the branch. It compares by equality, never by pattern. Its text, docstring included, contains no `gh` or `git` word (`test_static_grep.py:136-147`).
2. `src/superclaude/pr_submit/conflicts.py`: add `"pr_not_open"` to `HALT_REASONS`.
3. `SKILL.md`: one new bullet on its own line right after the Wave 6 line, titled so it does not contain `merge-guard` or `merge_guard` (for example "Wave 6 open check (L3 only; runs with the draft guard on or off)"). Immediately before `push_decision`, after the head and parent checks, for the Wave 6 fix push, the Branch B re-drive and the Wave 8 CI repair push: read `gh pr view <N> --repo "$REPO" --json state -q .state` and `git ls-remote origin "refs/heads/$HEAD_BRANCH"` (`git -C "$WT" ls-remote ...` under `--worktree`; no `--heads` because it is deprecated, no `--exit-code` because it is fooled by a decoy); require `pr_open_ok(<state>, HEAD_BRANCH, <output>)`; a failed or empty read counts as False. On False append `terminal_halted` with reason `pr_not_open` plus `pr_state` and `remote_branch`, push nothing, write no push record, name the local commit `<target_sha>`. A zero-edit cycle skips it like the parent check.
4. `refs/conflict-mechanical.md`: a new step 10(d) after 10(c) and before "Every step 10 failure": the same two reads in a fenced block, the same helper, failure `pr_not_open` (preceded by the existing `sync_concluded{halted}` record), and a row for `pr_not_open` in the reason table; reword "three deltas" at line 156 to name the fourth.
5. Text changes: one sentence in `refs/merge-guard.md` section 3 (the same check runs without the guard; keep `OPEN`, `pr_not_open`, "before `push_decision`" and `disabled`, which tests pin); one row in the SKILL.md Error Handling table; one sentence in `refs/state-machine.md` after line 220 (no `gh` or `git` word); one sentence in `docs/developer-guide/pr-submit-merge-guard.md` under "When the guard acts".
6. `make sync-dev`, then `make verify-sync`; stage only `src/` and the tests, never `.claude/`.

**Files to change**:
- `src/superclaude/pr_submit/fsm.py` — add `pr_open_ok`
- `src/superclaude/pr_submit/conflicts.py` — add `pr_not_open` to `HALT_REASONS`
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` — new open-check bullet, Error Handling row
- `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md` — step 10(d), reason row
- `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` — one sentence in section 3
- `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` — one sentence
- `docs/developer-guide/pr-submit-merge-guard.md` — one sentence
- `tests/skills/test_worker_contract.py` — two new `WRITE_VERB_CLASSIFICATION` keys (new SKILL.md bullet; the state read in `conflict-mechanical.md`)
- `tests/pr_submit/test_pre_pr_checks.py`, `tests/pr_submit/test_merge_guard_scenarios.py` (new mode-independent step; `pre_push` itself stays unchanged), new `tests/pr_submit/test_pr_open_check.py`, `tests/pr_submit/test_static_grep.py` (new pins)

**Test to verify**:
- `tests/pr_submit/test_pre_pr_checks.py`: a merged pull request with a deleted branch passes `pr_head_ok(BRANCH, SHA, BRANCH, SHA, False)` but `pr_open_ok("MERGED", BRANCH, "")` is False; the OPEN plus exact-line case is True; CLOSED, `open`, `None`, `"null"`, a decoy line, a `refs/tags/` line, a short id and a space instead of a tab are False.
- Live-data fixtures in the same file (each cites its capture file and time): the values of pull request 1556 (branch `clayphi/issue-1472`, commit id `8337fa9d...`, empty branch read) give `pr_head_ok` True and `pr_open_ok("MERGED", ...)` False; the captured line of pull request 1559 with state MERGED gives False; the measured decoy line with state OPEN gives False.
- `tests/pr_submit/test_pr_open_check.py` (new, real local bare origin): the exact branch present gives True; after deleting it, False; a decoy `refs/heads/refs/heads/<branch>` alone gives False.
- `tests/pr_submit/test_merge_guard_scenarios.py` (acceptance item 2): with `mode` DRAFT and OFF, `ordinal=3`, state MERGED and the branch deleted, the new step halts with `pr_not_open`, appends no `push_decision`, `push_initiated` or `push_completed`, and in off mode makes no `set-draft-state.sh` call.
- Existing tests that must keep passing: `tests/pr_submit/test_merge_guard_protocol.py:849-857`, `tests/pr_submit/test_static_grep.py:136-147`, `tests/pr_submit/test_conflict_sync_protocol.py:165-170`, `tests/pr_submit/test_conflicts_core.py:1304-1314`.

**Apply with**: `/sc:troubleshoot --fix ...` (this run already carries `--fix`); the plan route follows below.

## Alternative Fixes Considered

- **Fix F1: append `,state` to the existing pre-push read and add an exit-status read** (from the Tier 1 card)
  - Rejected because: it rewrites the byte-pinned sentence (`test_merge_guard_protocol.py:682-687,849-857`) and two classification keys (`test_worker_contract.py:3472-3475` and the key at `:3536-3543`), and its exit-status helper is fooled by a decoy ref (Evidence 9).
- **Fix F2: new bullet with a helper over `(state, exit_status)`** (from the root-cause and system-architect cards)
  - Rejected because: same placement as the chosen fix, but the exit status of `ls-remote --exit-code` is 0 for a decoy (Evidence 9); the helper must read the printed ref line instead.
- **Reuse `scripts/set-draft-state.sh --read`**
  - Rejected because: it contradicts "make no draft-state call" for off mode (`SKILL.md:329`) and adds a timeline call; the scenario tests assert zero script calls in off mode.
- **Put the OPEN check inside `evaluate_push_decision`**
  - Rejected because: it takes only ordinal, validation, human decision, round counter and edit count, and widening a function with many callers is not needed.
- **Make the draft guard's inert state not inert for the OPEN gate**
  - Rejected because: the off-mode no-op is documented and `GuardRead` needs timeline data.
- **Wave 4 debate**: not run. The single disputed variable (the helper input) was settled by an observation in this run (Evidence 9), so one viable proposal remained.

## Risk + Rollback

- **Likelihood of regression**: low in `fsm.py` and `conflicts.py` (a new function and one set entry); medium in the protocol text, where pinned wording tests and the exact-text classification keys must be updated together.
- **Test coverage of the changed code**: partial today (the model driver covers the prose, not an agent); the plan adds pure, real-`git` and scenario tests.
- **Rollback**: revert the commit; the guard returns to its present behaviour.
- The new step is prose placed beside the pinned Wave 6 line, so an agent could skip it; a static pin keeps the wording from being dropped but cannot force the agent to follow it.
- Two reads are not atomic with the head read; a pull request can still change between the read and the push, and git's refusal of a non-fast-forward is the backstop.
- A network blip stops the run (the safe direction); recovery is a re-run with `--pr <N>`.
- Reusing `pr_not_open` for a missing branch is slightly misleading; the `pr_state` and `remote_branch` fields on the halt event tell the cases apart.

## Follow-up tasks

- Other readers of `ls-remote` output treat the first line as the exact ref without checking its name: `src/superclaude/skills/sc-release-protocol/scripts/release.sh:372,460,492` and `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:411-415` (`remote_tip` prints the first token of the `ls-remote origin "refs/heads/$1"` output); `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:107` already documents the tail-match hazard. Suggested type: bug (not verified exploitable).
- `docs/developer-guide/pr-submit-merge-guard.md` pins its line references to tag v6.4.0, so its line numbers are not current. Suggested type: docs.

## Grounding Gaps

- Nothing was pushed (this worker takes no outward action) and no push to a merged pull request was tried. The pull request 368 incident in the issue was not checked. Two merged pull requests of the fork (1556 and 1559) were read, read-only, after the Tier 2 cards were graded.
- That `gh` returns the head fields for a merged pull request whose branch was deleted was observed once (pull request 1556, Evidence 13) and is documented by GitHub (behaviour row 1, fetched through a search snippet); one observation is not a survey of every merge setting.
- The confidence 0.83 is the calibrated value of the revised chosen card (`tier2-quality-engineer-revised-hypothesis.md`, graded after the live observations of Evidence 13 and 14). The three superseded cards keep their earlier gradings (Tier 1 0.67, root-cause-analyst 0.67, system-architect 0.75, first quality-engineer card 0.75), written before those observations.
- Validation history: the first validation of this report dropped one follow-up citation (a mis-quoted `promote.sh:413` form) and fired rule A5 (agreement between cards on a behaviour that had been documented but not observed). The citation was corrected and the observations of Evidence 13 and 14 were made. The second validation found no drop and A5 again, because the calibration files still described the dynamic claim as backed by static evidence. The chosen card was then revised with the observations, graded again, and the report validated a third time; the status above is the result of that third validation.
- One judgement call remains open for a reviewer: the third validation read rule A5 as concerning the calibration of the card the report adopts. The calibration files of the superseded cards (written before the observations) still describe the dynamic claim as backed by static evidence and were not re-graded, because the report relies on none of them. A reader who applies A5 to every calibration file on disk would make this report `partial` (`evidence-validation-3.md`, note 1).
- That `gh pr view --json state -q .state` prints the bare word was observed on live fork pull requests (Evidence 14: `MERGED` for 1556, `OPEN` for 1563, the latter with a longer `--json` list and the same `-q '.state'`); it is not in the `gh` manual (row 2 lists only the field name).
- Whether git refuses a push to a branch that no longer exists on the remote was not measured; the fix does not rely on it.
- The claim that the draft guard's `--resume` path loads only inert sections in off mode comes from the root-cause card and was re-read by the calibrator, not run.
- The reproduction driver is a model of the protocol text and is circular for off mode; it shows what the text asks for, not what an agent does.
- Context7 had no quota; the behaviour rows came from page fetches and one measurement.
- Codegraph index was stale and not used; the work used Grep and Read, and Augment search on the pushed `integration` branch.
- Diagnosability verdict: partial (see the card above).

## Next Steps

- A tasklist row is pending: Task 1 of `diagnosability-tasklist.md` (print the PR state next to the push decision at the invocation site) is informational; `re-run permitted: unknown`, so it is not run.
- Tier 2 with `--fix`: the remediation chain proceeds to its plan route (`sc:workflow`), because the launch of this issue asked for it with `--fix` at level full; the plan is then reviewed and approved through the coordinator before `/sc:implement` runs.
- After `/sc:implement`, run `/sc:reflect --mode post --spec <REPORT.md> --tasklist <pkg-now>/<id>.md --task-log <pkg-now>/progress.md --diff <baseline_ref>` before committing.

## Audit

- **Hypothesis cards**: `tier1-hypothesis.md`, `tier2-root-cause-analyst-hypothesis.md`, `tier2-system-architect-hypothesis.md`, `tier2-quality-engineer-hypothesis.md`, and the chosen `tier2-quality-engineer-revised-hypothesis.md` (all under `.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/`; calibrations next to them, `*-calibration.md`)
- **Adversarial artifacts** (Tier 2 only): Not invoked — single proposal after an observation (`candidate-fixes.md`)
- **Self-review** (Tier 2 only): Not run (Wave 4 skipped)
- **Task file** (Tier 3 only): none (the task-file route is retired). Plan route taken: `remediation_route` plan, `remediation_accepted` true (the launch asked for `--fix`), `plan_path` `/home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-003117/TASK-WF-remediationSourc-20261221-003117.md`, `baseline_ref` `acddaf156ae4971740705ebad8691f198bc4e06d`. The plan's reflect pre-review (`/home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/reflect/pre-remediationSourc-20261220234450/REPORT.md`) found 1 blocking and 6 Medium findings; the workflow repair step fixed them and a final review passed.
- **Audit log**: `.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/audit.log`

## Pipeline Hardening Closure

**Applicable**: true
**Closure verdict**: blocked
**Waiver status**: none
**Backtest status**: not_run
**Off-path review**: required

**Wave statuses**:

- **HC0 Applicability + Boundary Scan**: PASS — a parsed `gh` and `git` read decides a push stop, with a duplicate guard in the sync path.
- **HC1 Runtime-Entrypoint Verification**: FAIL — only a model of the protocol and a local tool run exist; no replay reaches the real entrypoint and no fix-reverted or fix-applied pair exists.
- **HC2 Contract Enumeration**: PASS — 14 ledger rows, two push command sites found by search, none unclassified.
- **HC3 Unmask + Sweep**: FAIL — the sibling readers of `ls-remote` output were searched (12 command sites) but the positive, sibling-negative and mixed fixtures for the new helper do not exist yet.
- **HC4 Effective-Input Proof**: N/A — no independent review gate selects its surface through an indirect selector in this change.
- **HC5 Off-Path Reviewer + Waiver**: FAIL — off-path review is required and cannot be performed before a fix exists; no waiver was used.

**Evidence cards**:

- Runtime-entrypoint card: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/runtime-entrypoint-card.md
- Contract ledger: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/contract-ledger.md
- Unmask/sweep card: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/unmask-sweep.md
- Effective-input card: —

**Known escapes caught**: None claimed

**Closure blockers**:

- NOT PROVEN — failed hardening wave: HC1
- NOT PROVEN — failed hardening wave: HC3
- NOT PROVEN — failed hardening wave: HC5

(Detail and what the plan must deliver to clear each blocker: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/hardening-closure.md)
