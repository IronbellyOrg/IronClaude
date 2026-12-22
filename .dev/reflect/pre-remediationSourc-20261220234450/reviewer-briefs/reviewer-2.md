<!-- trimmed 2026-12-22 from 1064 lines; full copy: git show e133ffb4513b:.dev/reflect/pre-remediationSourc-20261220234450/reviewer-briefs/reviewer-2.md -->
# Reviewer brief 2: qa

Persona: qa

You are the QA reviewer. Audit whether the plan's Acceptance criteria are observable and sufficient: every acceptance criterion of the spec must be delivered by a task with a check that would fail if the behaviour broke; the tests the plan asks for must be able to fail for the stated reason (negative witnesses), and the plan must not leave a source requirement without a verifier. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

Rules for every reviewer. You are read-only: do not edit or write any file, run no shell and no git. Return your card as your reply text; the orchestrator saves it. Ground every claim in a real file and line you have Read; a finding without a real citation is dropped. Grade each finding by what changes if the text is corrected: BLOCKING only when correcting it would change a named decision, required behaviour, outcome or acceptance check the plan rests on, or a required deliverable is absent in substance, or following the plan would lose data, expose a secret or break a safety boundary; a real defect that nothing named rests on is MAJOR with blocking false; a defect of wording or form only is MINOR. The label is not the grade. A card with zero findings is valid when you state what you checked and why no defect exists. Do not invent findings. Card shape: `## Verdict` (one line PASS or FAIL, PASS when no blocking finding), `## What I checked` (scope and claims verified), `## Findings` (prose, one short paragraph each, with file:line), then the final `## Findings block`.

## T1 card excerpt

### Claim

The tasklist delivers the spec's two labelled acceptance criteria and its twelve file deliverables in substance. Two real traceability and acceptance gaps remain. Neither blocks execution.


### Coverage (Step 1B.0, deterministic; artifacts/coverage-matrix.yaml)

- Pass 1 (regex): 2 parsed IDs, REQ-1153001 (source.md:26) and REQ-1153002 (source.md:27). The tasklist holds no REQ token, so exact matching gives coverage_pct 0.0 (0 of 2).
- Pass 2 (quote-pinned inference): 21 inferred rows INF-001..021 (six acceptance bullets source.md:28-33, twelve Files bullets source.md:11-22, three hardening blockers source.md:54-56).
- Union coverage_pct_union 0.6522 (15 of 23). Unmapped union rows: REQ-1153001, REQ-1153002, INF-002, INF-005, INF-006, INF-019, INF-020, INF-021. S_dev_density 0.3478.
- coverage_degraded: parsed-sparse (21 inferred > 2 parsed).
- INF-002, INF-019, INF-020, INF-021 are covered in substance outside the Task sections (the Constraints list and the Pipeline Hardening block), which the matcher does not read. INF-005 and INF-006 are not covered anywhere (finding 2).


### Findings

1. Medium, traceability. No task cites REQ-1153001 or REQ-1153002 (grep of the plan folder finds the tokens only in source.md:26-27). The semantic coverage is complete (Tasks 3, 4 and 7 deliver REQ-1153001; Tasks 6 and 7 deliver REQ-1153002), but the executor and the later Fixes-or-Refs decision for issue 1153 cannot show per-criterion delivery without the IDs.
2. Medium, missing acceptance. The source requires "No new lint or type errors introduced" (source.md:33) and "The change is limited to the files listed under Files" (source.md:32). A grep of the plan for lint, ruff and type error finds nothing. No task carries a lint check or a changed-files check.
3. Note, wording. Task 3 says the new bullet goes before "the Wave 6 merge guard bullet or the Wave 6b bullet". Placing it directly after SKILL.md:338 satisfies both readings and the Acceptance criteria already say "before the Wave 6b line".


End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-20T23:47:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1153 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1153

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:1-120

````markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261220-234135
version: "1"
priority: Medium
created_date: "2026-12-20"
---

# Stop /sc:pr-submit repair pushes to merged, closed or branch-less pull requests (issue 1153)

Source: ./source.md
Goal: Before every remediation push of /sc:pr-submit (the Wave 6 fix push, the Branch B crash re-drive, the Wave 8 CI repair push and the Tier 1 sync and Tier 2 merge push), whatever --merge-guard says, a pure check requires the pull request state to be OPEN and the head branch to exist on origin, and otherwise the run halts with the existing code pr_not_open, pushes nothing and writes no push record; a test with a merged pull request and a deleted branch proves the halt in draft and off guard modes.

## Constraints

- Edit no sentence that tests pin: the Wave 6 line of src/superclaude/skills/sc-pr-submit-protocol/SKILL.md stays byte-identical (tests/pr_submit/test_merge_guard_protocol.py lines 682-687 and 849-857 and the key at tests/skills/test_worker_contract.py lines 3472-3475); the new SKILL.md text is a new bullet on its own line, and the step 10(a) read of src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md stays unchanged.
- The helper in src/superclaude/pr_submit/fsm.py and every new line of src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md contain no gh or git word (tests/pr_submit/test_static_grep.py lines 136-147); the reads live in protocol prose, the decision in the pure helper.
- Reuse the existing stop code pr_not_open; add no second code. Use neither the deprecated heads option nor the exit-code option of the remote branch read: the exit-code form was measured to report a deleted branch as present when a decoy ref refs/heads/refs/heads/branch exists.
- Every new gh command keeps --repo "$REPO" (tests/pr_submit/test_static_grep.py lines 107-133); a line of SKILL.md that contains merge-guard or merge_guard holds no gh pr or gh api text (tests/pr_submit/test_merge_guard_protocol.py lines 652-666).
- Never push, never merge, and never stage the project mirror folder that make sync-dev fills; no change touches the other readers of ls-remote output (release.sh and promote.sh), which are a follow-up.
- Review the finished change with a reviewer that did not write it (the per-task review of the executor and the post-execution reflect gate); no waiver is recorded.

## Phase 1: Pure decision core

## Task 1: Add the pure helper pr_open_ok with its pure tests

Edit src/superclaude/pr_submit/fsm.py: add the function pr_open_ok(state, head_branch, remote_refs) after pr_head_ok (which ends at line 689), reusing the existing _SHA40 and _BAD_BRANCH_NAMES (lines 634-635). It returns True only when state is a str whose stripped value equals OPEN, head_branch is a str that is not empty, null or HEAD, remote_refs is a str, and some line of remote_refs splits on the tab into exactly two parts, the first a full 40-hex commit id and the second exactly equal to refs/heads/ plus head_branch. It compares by equality, never by pattern, and fails closed on every other input. Its text, docstring and comments contain no gh or git word. Add the matching pure tests to tests/pr_submit/test_pre_pr_checks.py (add pr_open_ok to its import of superclaude.pr_submit.fsm at lines 19-27), including fixtures built from the captured live values in .dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/repro/live-merged-pr-observation.txt and repro/ls-remote-measure.txt.

Acceptance criteria:
- pr_open_ok returns True for state OPEN (also OPEN followed by a newline) with a real branch and the line of a 40-hex commit id, a tab and refs/heads/ plus the branch, and returns True when that exact line appears among decoy lines
- pr_open_ok returns False for the states MERGED, CLOSED, open, an empty string, None, null, True and 1, and for unusable output: an empty string, None, a lone newline, a line for the branch with a suffix, the decoy refs/heads/refs/heads/branch, a refs/tags line, a bare branch name, a 7-character commit id, a space in place of the tab, and a fatal message
- Branch names containing + ( ) . $ { } and | are compared by equality, a line for a different branch never matches, and the names empty, null, HEAD and None never give True even when a matching line exists
- The live fixtures hold: for pull request 1556 (branch clayphi/issue-1472, commit id 8337fa9dfd3185eac3330c16965f4744154787b5, empty branch read) pr_head_ok is True and pr_open_ok with state MERGED is False; for pull request 1559 the captured line 2e6168b6e4f57fd6d38984107818c1daf8d3d500 tab refs/heads/ironbelly/ember-seat-5c with state MERGED is False; the measured decoy line 5ad93b4daf6b25ba82a3123f351acf2f8901d3f0 tab refs/heads/refs/heads/fix/x with state OPEN and branch fix/x is False; each fixture comment names its capture file and run time
- tests/pr_submit/test_static_grep.py::test_tn50_core_pure_no_gh_git_tokens still passes, so fsm.py holds no gh or git word, and tests/pr_submit/test_pre_pr_checks.py passes

## Task 2: Add pr_not_open to HALT_REASONS

Edit src/superclaude/pr_submit/conflicts.py: add the string pr_not_open to the frozenset HALT_REASONS (lines 151-178), whose comment says it lists every reason written to terminal_halted by a conflict path; the sync push now writes it at step 10(d). Add one test to tests/pr_submit/test_conflicts_core.py, next to the overlap test at lines 1304-1314, asserting that pr_not_open is in HALT_REASONS and not in REPORT_REASONS.

Acceptance criteria:
- HALT_REASONS in src/superclaude/pr_submit/conflicts.py contains pr_not_open and REPORT_REASONS does not
- The existing test test_report_and_halt_reasons_overlap_in_exactly_eight in tests/pr_submit/test_conflicts_core.py still passes, so the overlap stays at eight reasons
- The new membership test passes and tests/pr_submit/test_conflicts_core.py passes

## Phase 2: Open check on the Wave 6, CI and re-drive pushes

## Task 3: Add the Wave 6 open check bullet to SKILL.md

Depends on: Task 1

Edit src/superclaude/skills/sc-pr-submit-protocol/SKILL.md: add one new bullet on its own line directly after the line that starts with the Wave 6 L3 only heading (line 338) and before the Wave 6 merge guard bullet or the Wave 6b bullet that follows, titled for example Wave 6 open check (L3 only; runs with the draft guard on or off), whose title and body contain none of merge-guard, merge_guard or merge guard. The bullet states that it runs immediately before push_decision, after the head and parent checks, for the Wave 6 fix push, the Branch B crash re-drive and the Wave 8 CI repair push; it reads the PR state with gh pr view <N> --repo "$REPO" --json state -q .state and the head branch with ls-remote origin "refs/heads/$HEAD_BRANCH" (with git -C "$WT" in front under --worktree), using neither the heads option nor the exit-code option; it requires superclaude.pr_submit.fsm.pr_open_ok(state, HEAD_BRANCH, output) and counts a failed or empty read as False; on False it appends terminal_halted with reason pr_not_open plus pr_state and remote_branch, pushes nothing, writes no push record and tells the operator that the pull request is not open or its branch is gone, that nothing was pushed and that the cycle fixes are in the named local commit; a zero-edit cycle skips it like the parent check. Add one row for pr_not_open to the Error Handling table (it starts at line 384) without the text gh pr or git push. Add two tests: the whole-line classification key for the new bullet in WRITE_VERB_CLASSIFICATION of tests/skills/test_worker_contract.py (verb gh pr, category never-worker, with the standard pr-submit reason used by its neighbours), and static pins for the bullet in tests/pr_submit/test_static_grep.py.

Acceptance criteria:
- The new bullet is the only line starting with its title, sits after the Wave 6 L3 only line and before the Wave 6b line, contains pr_open_ok(, --json state -q .state, ls-remote origin "refs/heads/$HEAD_BRANCH", pr_not_open, before push_decision, Wave 8, Branch B, zero-edit, git -C "$WT", the local commit marker and --repo "$REPO", and contains none of --heads, --exit-code, merge-guard, merge_guard, merge guard, src/superclaude, git push, git add, git commit, git merge, gh api or the phrase the fixes are still in your working tree
- The Wave 6 line itself is byte-identical: tests/pr_submit/test_merge_guard_protocol.py (including the tests at lines 849-857 and 652-666) and tests/pr_submit/test_static_grep.py pass, and the new key makes tests/skills/test_worker_contract.py pass with no unclassified or stale key
- The Error Handling table of SKILL.md has a pr_not_open row naming the three causes (not OPEN, unreadable state, head branch not on origin) and the stop with nothing pushed
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338

## Phase 3: Open check on the sync push, text and mirror

## Task 4: Add step 10(d) to the conflict publication reference

Depends on: Task 1, Task 2

Edit src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md: add the step 10(d) Open check after step 10(c) (which ends at line 177) and before the paragraph that starts Every step 10 failure (line 179), with the same two reads in a fenced block (gh pr view <N> --repo "$REPO" --json state -q .state and ls-remote origin "refs/heads/<HEAD_BRANCH>"), the helper pr_open_ok, the failure code pr_not_open preceded by the sync_concluded halted record that line 284 requires, and the local merge commit named; add a pr_not_open row to the halt reason table next to sync_base_moved (line 304); change the wording three deltas head, parent, base ancestry at line 156 to name four deltas. Leave step 10(a) and its sync_head_mismatch code unchanged. Add the whole-line classification key for the new state read line to WRITE_VERB_CLASSIFICATION in tests/skills/test_worker_contract.py (verb gh pr, category never-worker), and static pins for step 10(d) in tests/pr_submit/test_conflict_sync_protocol.py.

Acceptance criteria:
- Step 10(d) lies between the --is-ancestor read of step 10(c) and the sentence The deterministic core DECIDES, so the order pinned at tests/pr_submit/test_conflict_sync_protocol.py lines 165-170 still holds, and its fenced block holds the two reads while the file contains none of git config, git worktree, git rebase or git stash (lines 629-645 of that test file)
- The reason table has a pr_not_open row that says it is raised at step 10(d) with the same code as the Wave 6 check and is not renamed with a sync prefix, and the wording at line 156 names four deltas
- The existing key for the step 10(a) read at tests/skills/test_worker_contract.py lines 3536-3543 stays valid, the new key is present, and tests/skills/test_worker_contract.py, tests/pr_submit/test_conflict_sync_protocol.py and tests/pr_submit/test_conflict_e2e.py pass
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:156

## Task 5: Align the guard reference, the state machine text and the developer page

Depends on: Task 3, Task 4

Edit three texts: src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md section 3 gets one sentence saying that the same open check runs without the guard through the Wave 6 open check of SKILL.md, keeping the tokens OPEN, pr_not_open, before push_decision and disabled that tests/pr_submit/test_merge_guard_protocol.py lines 172-177 pin; src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md gets one sentence after the pre-push exception paragraph (it ends at line 220) saying that the open check appends terminal_halted with reason pr_not_open and writes no push_decision record, using no gh or git word; docs/developer-guide/pr-submit-merge-guard.md gets one sentence under the heading When the guard acts saying that mode_off does not disable the universal open check. Then run make sync-dev so the project mirror copies the edited skill files and make verify-sync so it reports agreement.

Acceptance criteria:
- The three sentences are present and name the Wave 6 open check and step 10(d) of the conflict publication reference where relevant
- tests/pr_submit/test_merge_guard_protocol.py and tests/pr_submit/test_static_grep.py pass, so refs/state-machine.md still holds no gh or git word and the pinned tokens of refs/merge-guard.md are intact
- make verify-sync reports that src and the project mirror agree, and no file of the mirror folder is staged

## Phase 4: Behaviour tests at the boundary

## Task 6: Add the open check step to the scenario driver and its scenario tests

Depends on: Task 1

Edit tests/pr_submit/test_merge_guard_scenarios.py: give Guarded.__init__ (lines 58-70) a branch_present keyword (default True) and add a method open_check that does not read self.active, reads the state through the fake gh (pr view with the json state field, state None on a nonzero exit), builds the printed branch line from HEAD and BRANCH when branch_present is true, and on pr_open_ok False appends terminal_halted with reason pr_not_open plus pr_state and remote_branch and returns False. Leave pre_push unchanged. Add the scenario tests: a merged pull request with a deleted branch in the DRAFT and OFF guard modes at ordinal 3; the matrix of OPEN with the branch present (passes) and OPEN with the branch absent, CLOSED with the branch present, MERGED with the branch present and CLOSED with the branch absent (all halt) in both modes; a failed state read through the fake gh fail_view flag; and a crash re-drive whose pull request turns MERGED after push_start.

Acceptance criteria:
- With a MERGED pull request and a deleted branch, in both the DRAFT and OFF modes, pr_head_ok is True, open_check returns False, the only terminal_halted event has reason pr_not_open with pr_state MERGED and remote_branch False, and the run log holds no push_decision, push_initiated or push_completed event; in OFF mode run.script_calls is empty
- The matrix and failed-read scenarios behave as listed (only OPEN with the branch present passes; a failed state read halts with pr_state None), and the re-drive scenario halts with no push_completed event
- The existing off-mode tests at lines 884, 892 and 2468-2478 and the whole of tests/pr_submit/test_merge_guard_scenarios.py pass unchanged, and the new tests do not assert an empty fake gh call list

## Task 7: Replay the open check against a real local origin and pin every consumer

Depends on: Task 1, Task 3, Task 4

Create tests/pr_submit/test_pr_open_check.py using make_repos from tests/pr_submit/test_conflict_scripts.py (defined at line 161) and its env, with git called through subprocess against a local bare origin and a stub for the state read. Tests: the exact branch present gives its line and pr_open_ok True, and after the branch is deleted on origin the printed output is empty and pr_open_ok is False; a decoy refs/heads/refs/heads/branch pushed after the deletion prints the decoy line and pr_open_ok stays False while the exit status of the exit-code form is 0 (the negative witness for an exit-status design); an unreachable origin (the origin directory removed) gives a nonzero return, empty output and False; a replay of the written protocol for a MERGED pull request whose branch was deleted, in which the old guard alone (pr_head_ok) lets the push proceed and the push into the local bare origin recreates the deleted branch, while the new check stops before the push and the branch stays absent on origin (the fix-reverted and fix-applied pair); and a parametrized static test over the four consumers (Wave 6 fix push, CI repair push, Branch B re-drive, Tier 1 sync and Tier 2 merge push) asserting that the new SKILL.md bullet names the first three and step 10(d) of the conflict publication reference covers the fourth, each ending in the stop terminal_halted with reason pr_not_open.

Acceptance criteria:
- All the real-origin tests pass using only a temporary local bare repository, with no network access, no push to any real remote and no read of a real pull request
- The replay shows the fix-reverted result (the old guard alone passes and the deleted branch is recreated on the local origin) and the fix-applied result (the push is not made and the branch stays absent), which are the negative and positive witnesses the Pipeline Hardening block asks for
- The consumer test fails if the new bullet stops naming the Wave 6 push, the CI repair push or the Branch B re-drive, or if step 10(d) is removed
- tests/pr_submit passes as a whole, and tests/skills/test_post_release_resolve.py still passes

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure - spec 5.4 L411.)

- Blocker HC1 is delivered by Task 7 (the replay against a real local origin with the fix-reverted and fix-applied pair and the decoy witness)
- Blocker HC3 is delivered by Tasks 1, 6 and 7 (positive, sibling-negative and mixed fixtures and the per-consumer stop assertions)
- Blocker HC5 needs a review of the finished change by a reviewer that did not write it; this plan does not clear it by itself
````

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:1-57

````markdown
# Remediation: /sc:pr-submit pushes a remediation without checking that the pull request is still open (issue 1153)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/REPORT.md

## Summary

The only check that a pull request is still OPEN before a repair push lives in the draft-protection step of /sc:pr-submit, which runs only when --merge-guard draft is on. The general pre-push head guard reads the branch name and commit ids, which GitHub still returns for a merged pull request whose branch was deleted (observed on pull request 1556 of the fork), and nothing reads whether the head branch still exists on the remote. The conflict-sync push path repeats that guard and has no OPEN check even in draft mode. The fix is one small pure check beside pr_head_ok, fed by a fresh state read and the exact ls-remote line, run from one new always-loaded step before every push and from a matching step 10(d) in the sync path, reusing the existing stop code pr_not_open. Issue 1153 asks for two outcomes: before each remediation push the pull request state must be OPEN and the head branch must exist, otherwise stop with a clear code and push nothing; and a test with a merged pull request and a deleted branch halts before the push.

## Files

- src/superclaude/pr_submit/fsm.py: add the pure helper pr_open_ok(state, head_branch, remote_refs) after pr_head_ok; it returns True only when the stripped state equals OPEN, the head branch is a real name (not empty, null or HEAD), and some line of the printed ls-remote output splits on the tab into a full 40-hex commit id and a ref exactly equal to refs/heads/ plus the branch; it compares by equality, never by pattern; its text, docstring included, contains no gh or git word
- src/superclaude/pr_submit/conflicts.py: add pr_not_open to HALT_REASONS
- src/superclaude/skills/sc-pr-submit-protocol/SKILL.md: add one new bullet on its own line right after the Wave 6 line, titled so that neither the title nor the body contains merge-guard, merge_guard or merge guard; it runs immediately before push_decision, after the head and parent checks, for the Wave 6 fix push, the Branch B crash re-drive and the Wave 8 CI repair push; it reads the PR state word with gh pr view <N> --repo "$REPO" --json state -q .state and the head branch with ls-remote origin "refs/heads/$HEAD_BRANCH" (with git -C "$WT" under --worktree), using neither the deprecated heads option nor the exit-code option; it requires pr_open_ok; on False or an unreadable read it appends terminal_halted with reason pr_not_open plus pr_state and remote_branch, pushes nothing, writes no push record and names the local commit; a zero-edit cycle skips it; also add one row to the Error Handling table
- src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md: add step 10(d) Open check after step 10(c) and before the paragraph that starts Every step 10 failure, with the same two reads in a fenced block, the same helper, failure pr_not_open preceded by the existing sync_concluded halted record, a pr_not_open row in the reason table next to sync_base_moved, and the three deltas wording at its start changed to four
- src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md: one sentence in section 3 saying the same check runs without the guard; keep the tokens OPEN, pr_not_open, before push_decision and disabled that tests pin
- src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md: one sentence after the pre-push exception paragraph saying the open check appends terminal_halted pr_not_open and writes no push_decision, using no gh or git word
- docs/developer-guide/pr-submit-merge-guard.md: one sentence under When the guard acts saying that mode_off does not disable the universal open check
- tests/skills/test_worker_contract.py: two new WRITE_VERB_CLASSIFICATION keys with verb gh pr and category never-worker, one for the whole new SKILL.md bullet and one for the state read line in conflict-mechanical.md
- tests/pr_submit/test_pre_pr_checks.py: pure tests for the helper, including fixtures with the captured live values of merged pull requests 1556 and 1559 and the measured decoy line
- tests/pr_submit/test_pr_open_check.py: new file using a real local bare origin (the make_repos helper of tests/pr_submit/test_conflict_scripts.py) and static pins on the new bullet and on step 10(d)
- tests/pr_submit/test_merge_guard_scenarios.py: add a branch_present keyword to the Guarded driver and a mode-independent open_check step; leave pre_push unchanged
- tests/pr_submit/test_static_grep.py: static pins for the new bullet and for step 10(d) where they fit that file

## Acceptance

- Before each remediation push (Wave 6 fix push, Branch B re-drive, Wave 8 CI repair push, Tier 1 sync and Tier 2 merge push), whatever --merge-guard says, the protocol requires the pull request state to be OPEN and the head branch to exist on origin; otherwise it stops with the existing code pr_not_open, pushes nothing and writes no push record (issue criterion REQ-1153001)
- A test with a merged pull request and a deleted branch halts before the push in both draft and off guard modes, with no push_decision, push_initiated or push_completed event, and in off mode with no set-draft-state.sh call (issue criterion REQ-1153002)
- The pure helper test shows that pr_head_ok is True for the merged pull request with a deleted branch while pr_open_ok is False, and that a decoy ref refs/heads/refs/heads/branch, a refs/tags line, a short commit id, a space instead of a tab, an empty read and a state of CLOSED, open, null or None are all False
- No sentence pinned by tests/pr_submit/test_merge_guard_protocol.py (lines 682-687 and 849-857) is edited, and the existing suites tests/pr_submit, tests/skills/test_worker_contract.py and tests/skills/test_post_release_resolve.py keep passing
- The helper and every new line of fsm.py and refs/state-machine.md contain no gh or git word (tests/pr_submit/test_static_grep.py lines 136-147), and every new gh command keeps --repo "$REPO"
- Run make sync-dev then make verify-sync; stage only src/ files, docs and tests, never anything under .claude/
- The change is limited to the files listed under Files
- No new lint or type errors introduced

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/tier2-quality-engineer-revised-hypothesis.md
- Candidate fixes and the measurement that chose the helper input: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/candidate-fixes.md
- Live observations: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/repro/live-merged-pr-observation.txt and repro/live-state-word-observation.txt and repro/ls-remote-measure.txt in the same folder
- Impact report (index stale, counts are floors): /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/impact/impact.md
- Hardening closure and cards: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/hardening-closure.md
- Story: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/iterations/iteration-4/stories/1153.md

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure - spec 5.4 L411.)

The closure blockers are carried as work the plan must deliver, so that a later run can clear them:

- Blocker HC1 (runtime entrypoint): add a replay that reaches the real boundary, namely the written protocol run against a local bare origin and a stub gh, as the conflict end-to-end tests do, with a fix-reverted run showing that the merged-pull-request plus deleted-branch push is not stopped and a fix-applied run showing that it is, and the decoy-ref negative witness for the helper
- Blocker HC3 (unmask and sweep): add the positive, sibling-negative and mixed full-output fixtures for the helper with per-consumer stop assertions for the Wave 6 push, the CI push, the Branch B re-drive and the sync push
- Blocker HC5 (off-path review): obtain an independent review of the implemented change that did not write it, through the reflect pre and post gates of the plan route or a separate reviewer
- Out of scope, follow-up only: other readers of ls-remote output that take the first line without checking the ref name (release.sh lines 372, 460 and 492, promote.sh lines 411 to 415)
````

### src/superclaude/pr_submit/fsm.py:630-690
[trimmed: 65 lines copied from .dev/reflect/pre-remediationSourc-20261220234450/reviewer-briefs/reviewer-1.md lines 169-233]
### src/superclaude/pr_submit/conflicts.py:119-182
[trimmed: 68 lines copied from .dev/reflect/pre-remediationSourc-20261220234450/reviewer-briefs/reviewer-1.md lines 235-302]
### src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338-340

````markdown
- **Wave 6 (L3 only):** load `refs/thread-reply.md`. **Fix commit:** when the cycle applied edits (`applied_edits > 0`) and VAL is green, commit all of them as exactly one commit (one per cycle, never one per finding; VAL has already passed, so a validation retry never adds a second commit), staging only the files those edits changed (`git add -- <paths>`, never `git add -A` or `git add .`, which would sweep in run artifacts and other untracked files) and committing with `git commit --only -- <paths>` so nothing else already in the index is committed, and set `target_sha := git rev-parse HEAD`; every thread replied to in this cycle cites that one SHA. Before staging anything (before the `git add` above), if a path to commit is in `OPERATOR_PENDING`, append `terminal_halted` (reason `fix_commit_failed`), HALT with nothing committed or pushed, and tell the operator: "The fix touched files that had your own uncommitted changes: <paths>. Nothing was committed or pushed. Those files now hold both your changes and the fix: separate them by hand (do not discard the files), then re-run with `--pr <N>`." Otherwise, if the commit fails (for example a pre-commit hook rejects it) or HEAD did not advance, append `terminal_halted` (reason `fix_commit_failed`), HALT with nothing pushed, and tell the operator: "The fix commit failed (<error>). Nothing was pushed; the edits, and any changes a hook made, are in your working tree. Fix the cause, then either commit and push the fix yourself or discard it, and re-run with `--pr <N>`." A halted cycle replies to and resolves no thread. A crash re-drive (Branch B) skips this step and pushes the record's `target_sha`. **Pre-push head guard, before `push_decision`:** re-read `gh pr view <N> --repo "$REPO" --json headRefName,headRefOid,isCrossRepository` and require `pr_head_ok(<local branch>, pre_push_sha, headRefName, headRefOid, isCrossRepository)` and `headRefName == HEAD_BRANCH`. Compare the stored `pre_push_sha`, never local HEAD (local HEAD is the new fix commit). False → append `terminal_halted` (reason `pr_head_mismatch`), HALT with nothing pushed, write no push record, and tell the operator: "PR #<N>'s head moved from <pre_push_sha> to <headRefOid> (or its branch is no longer `<HEAD_BRANCH>`) during the run. Nothing was pushed. Review the new PR commits, make your checkout equal the new PR head, then re-run with `--pr <N>`." When this cycle made a fix commit, the message adds: "This cycle's fixes are in local commit <target_sha>: drop it, or rebase it onto the new head and push it yourself." Next, when the cycle applied edits (a zero-edit cycle has no fix commit; INV-016 predicate 5 blocks its push and still records `push_decision`), read the parents of the commit to push (`git rev-list --parents -n 1 <target_sha>`, dropping the first id) and require `superclaude.pr_submit.fsm.push_parent_ok(<parents>, pre_push_sha)`: a fast-forward push publishes every commit between the PR head and `target_sha`, so the push may carry only this cycle's fix commit. False → append `terminal_halted` (reason `push_range_mismatch`), HALT with nothing pushed and no push record, and tell the operator: "Nothing was pushed. The fix commit <target_sha> sits on top of local commits that are not on PR #<N>: <`git log --oneline <pre_push_sha>..<target_sha>^`>. Publish those commits yourself if you want them on the PR, otherwise drop them; make your checkout equal the PR head, then re-run with `--pr <N>` (the open review threads are fixed again)." Then set `target_branch := HEAD_BRANCH`. The deterministic core DECIDES (evaluates the INV-016 conjunction, records the write-ahead push triad `push_decision` → `push_initiated` (fsynced BEFORE the push) → `push_completed`, keyed on the PRE-push idempotency key `push:<run_id>:<cycle_id>:<pre_push_sha>:<target_branch>`); the SKILL performs the actual `git push origin <target_sha>:<target_branch>` (never an upstream parent remote, never the repo's default/protected branch, never a force push) ONLY when the conjunction holds, then set `pre_push_sha := target_sha`, then reply (citing `applied_edits` status — `applied_edits==0` says "no code change applied", never "resolved") and resolve via `scripts/reply-resolve-thread.sh` (reply FIRST, then resolve; the script finds the thread by its root comment id, so an Augment or a Codex root works the same). In a dedup group, **every verified member's thread** is replied to and resolved, all citing the cycle's one fix SHA; an unverified or Low/Nit member gets no reply here (its disposition reply and resolve come in the Wave 8b final disposition step), and the report lists the group once with "flagged by: augment, codex". **S5a re-trigger (FR-8):** load `refs/review-retrigger.md`; a push does NOT auto-trigger a re-review by either bot — AFTER resolve, and ONLY when this cycle applied edits (`applied_edits > 0`) or is a Tier 2 merge cycle (push kind `merge`; `superclaude.pr_submit.fsm.should_retrigger`), post **one re-trigger comment per present reviewer** BEFORE re-entering the S5 poll: for each reviewer in `pending_retriggers(<run-log events>, cycle_id, <present reviewers>)` (the present reviewers that have no `rereview_requested` for this `cycle_id` yet), run `scripts/retrigger-review.sh --pr <N> --repo "$REPO" --body "<retrigger_phrase(contract, reviewer)>"` (`auggie review` for Augment, `@codex review` for Codex). The core decides whether/when to re-trigger (`do_retrigger` seam, INV-R1: at most once per push cycle, `rereview_request_count <= max_rounds`, counted per cycle, not per comment); the script does the `gh api` issue-comment POST (NFR-6). Right after each reviewer's successful POST, take that reviewer's UTC watermark and append a **`rereview_requested{cycle_id, reviewer, timestamp}`** run-log event with that time (the INV-R1 producer — folded into `rereview_request_count` by distinct `cycle_id` in `rebuild_state`, and consumed by crash recovery's OQ-1 resume decision: a landed-push crash with NO `rereview_requested` for its cycle resumes at `S5a_RETRIGGER_REVIEW` to re-post; one WITH it resumes at `S5_AWAITING_REREVIEW`). **Resume of a re-triggered cycle:** reuse the `cycle_id` of the dangling push record (never a new one); on every resume at `S5a_RETRIGGER_REVIEW` or `S5_AWAITING_REREVIEW`, first call `pending_retriggers` and post the reviewers still missing (a crash between the Augment and the Codex post neither skips Codex nor re-posts Augment), then take each reviewer's watermark from the `timestamp` of its latest `rereview_requested` for the cycle before the S5 poll. The `round_counter` ticks only when the subsequent poll attributes the re-review to our pushed SHA (the relocated INV-001 increment) — a timed-out re-trigger does NOT advance the counter.
- **Wave 6 merge guard (L3 with `--merge-guard draft` only):** load `refs/merge-guard.md` (Pre-push and Checkpoint). Pre-push runs at the pre-push head guard step before `push_decision`: the guard's read must show the PR `OPEN`, otherwise append `terminal_halted` with reason `pr_not_open`, push nothing and report the local commit. After `push_completed` (a sync push included) run the checkpoint, and only then reply, resolve and the S5a re-trigger; nothing in Wave 6 marks the PR ready, so the re-trigger comments go out while the PR is a draft. The cycle id is the one the Wave 3 guard bullet minted; when the PR stays a draft, print the clear command from the ref.
- **Wave 6b (L1+ decline fallback, FR-9/FR-10):** load `refs/auggie-fallback.md`. When the classifier returns `declined` (an Augment "abnormally large" decline observed at the initial S2 poll OR the S5 re-trigger poll), append a **`decline_detected`** run-log event, then engage the single-shot fallback: gate **strict-once** on the durable `auggie_review_invoked` idempotency record (comment-independent, survives resume — INV-R2; on engage, append an **`auggie_fallback_invoked{pr_number}`** event, the producer folded into that set), clamp the effective budget `effective_max_rounds := min(effective_max_rounds, 1)` (the `clamp_max_rounds` helper, recorded once via the **`max_rounds_clamped{effective_max_rounds}`** event — INV-R3 monotone-min fold), then invoke `> Skill sc:auggie-review-protocol --depth quick --remediation-offer` (a frozen run passes `--no-remediation-offer` instead of `--remediation-offer`) and re-enter Waves 2-6 ONCE under the clamp, with the fallback's findings plus any merged Codex `findings` of the same round (verify-before-remediate still applies — fallback findings are NOT trusted verbatim, FR-9.4). At L1 the fallback review's verified findings are only proposed and no edit is applied. At L2 this can apply and validate local fixes but still halts before push/reply per Wave 5; only L3 performs push, reply, resolve, and re-trigger side effects. NO second invoke, NO second re-trigger (for either reviewer), NO loop-back; `push_count <= max_rounds + 1` for the whole run. This is `sc:pr-submit` invoking its OWN review — do **NOT** "take the App's bait" by treating the App's `augment review` decline comment as our operator re-trigger. (`--depth quick` here targets `/sc:auggie-review` — a review, no `--fix` — so it does NOT conflict with the severity-routing STOP on `--depth quick --fix`.)
````

### src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:384-396

````markdown
## Error Handling

| Scenario | Behavior |
|----------|----------|
| Wrong origin / wrong-owner URL | HALT; instruct operator to close the misrouted PR (FM-11). |
| Behind base branch (create path at L1+, or `--pr`) | Tier 0 report ("<N> commits behind"); no rebase, no halt. At L0 the create path still rebases. |
| A merge, rebase, cherry-pick, revert or sequencer operation is in progress (L1+) | `terminal_halted`, reason `foreign_op_in_progress`, before anything is created; finish or abort that operation yourself, then re-run. |
| `--worktree <path>` is not a worktree of this repository, or its folders cannot be read (`worktree_same_repo` False) | `terminal_halted`, reason `worktree_invalid`, before Wave 0 creates or touches anything; pass the folder where the PR branch is checked out (or run from it), then re-run. |
| Merge conflict that needs a human (Tier 3: submodule, symlink, mode change, protected or migration path, binary, lock or generated file without a rule, more than 8 text files, unclassifiable) | L3: `terminal_halted` at the end of Wave 0, reason `conflict_tier3`, nothing touched or pushed; L1/L2: reported and the run continues; HALT message from `refs/conflict-mechanical.md`. |
| A conflict cycle stops (dirty tree, foreign merge, guard, finish gate, VAL, rejected or failed push) | `terminal_halted` with the reason from `refs/conflict-mechanical.md` (`merge_preflight_dirty`, `sync_*`, `push_rejected`, `push_failed`); nothing pushed unless the message says the push landed; never stash, never discard your files. |
| Checkout is not the PR head (Wave 0 head binding) or the PR head moved before a push (pre-push head guard) | `terminal_halted`, reason `pr_head_mismatch`; nothing pushed; do NOT close the PR; give the recovery steps from the HALT message. |
| The commit to push is not exactly one commit on top of the PR head (the pre-push head guard's parent check) | `terminal_halted`, reason `push_range_mismatch`; nothing pushed; do NOT close the PR; list the other local commits and tell the operator to make the checkout equal the PR head, then re-run with `--pr <N>`. |
| The fix touched a file with the operator's own pending changes, the fix commit fails, or HEAD does not advance (Wave 6 fix commit) | `terminal_halted`, reason `fix_commit_failed`; nothing pushed; do NOT close the PR; edits (and any hook changes) left in the working tree; never tell the operator to discard a file that holds their own changes; give the recovery steps from the HALT message. |
````

### src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:150-200

````markdown
```

The impact advisory of VG-1 is not invoked for conflict cycles.

## 7. Publish
[trimmed: 48 lines copied from .dev/reflect/pre-remediationSourc-20261220234450/reviewer-briefs/reviewer-1.md lines 337-384]
### src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:280-306

````markdown
Never stash (the stash stack is shared by every worktree), never skip hooks, never amend, never stage everything, never take one side for a whole tree or a whole merge (only the one named lock file is seeded from the PR side), never hard-reset, never check out the base branch or touch another worktree or branch, never write stored git configuration, never replay a recorded resolution, never push anywhere but `origin` and the PR head branch, never push a rewritten history.

## 12. Halt reasons and messages

Every halt is `terminal_halted{reason, ...}`, preceded by `sync_concluded{halted or aborted, reason}` when a cycle had started. Nothing is pushed unless the row says so. No message tells the operator to discard a file holding their own changes, and none suggests stashing.

The `merge_preflight_dirty` message: "Your checkout has uncommitted changes to tracked files: <paths>. Nothing was merged or pushed. Commit or discard those changes yourself (never stash: the stash is shared by every worktree), then re-run with `--pr <N>`."

| Reason | Raised at | Operator message and recovery |
|---|---|---|
| `foreign_op_in_progress` | Wave 0 operation check; resume row 3 | A merge, rebase, cherry-pick, revert or sequencer operation is in progress (named). Nothing was created or pushed. Finish or abort it yourself, then re-run. For a merge left by an earlier L2 run: commit and push it yourself, or abort it, then re-run. |
| `conflict_tier3` | Wave 0 (L3); `C-initial`; Wave 8a from `clean` / `REPORT_ONLY` | The Tier 3 template of section 4. |
| `late_conflict` | Wave 8a Tier 2 with `--conflict-max-tier 2`; the end-of-wait `mergeable` re-read when it reads `CONFLICTING` (it needs no earlier conflict cycle, only an earlier `conflicting` read or a resume) | PR #N conflicts with `origin/<base>`; a text conflict is resolved only before the first review (`--conflict-max-tier 2`, L3). Nothing was pushed for it. A Tier 1 conflict first seen during the CI wait gets the one allowed cycle only when no conflict cycle started earlier and `--conflict-max-tier` is at least 1: at L3 it merges and pushes, at L2 it resolves locally and halts before the push, and at L1 it only proposes; after a preserved review outcome (`HALT_MAX_ROUNDS`, `TERMINAL_AUGMENT_NO_RESPONSE`) the outcome is only reported and that terminal status is kept. |
| `tier_above_cap` | Wave 8a | The conflict is Tier t, above `--conflict-max-tier c`. Nothing was pushed. Re-run with a higher cap or resolve it yourself. |
| `github_disagrees` | Wave 8a | GitHub reads conflicting, a local merge of `origin/<base>`@<base_sha> is clean; CI was not waited for. Re-run in a few minutes. |
| `probe_failed`, `merge_tree_unsupported` | Wave 8a (tier unclassified) | Conflict detection could not run (reason); the PR reads conflicting, so CI was not waited for. |
| `sync_cap` | Wave 8a; `sync_fail_state` (s4) | A conflict cycle already ran in this run (at most one). Nothing more was pushed. |
| `merge_preflight_dirty` | step 2; precheck `tree_dirty`; commit-mode `tree_dirty` (step 3 before the commit, step 8 after it) | The message above. Raised after the commit, the local merge commit is named; raised before it, the merge stays in progress with nothing committed. When finish-merge.sh's stderr says `not the validated index tree` (the commit's tree differs from the validated index), the message instead says: "A commit hook changed the local merge commit `<local HEAD>` after the finish gate checked it (finish-merge.sh output above). Nothing was pushed. Inspect it, then reset the branch to `<pre_push_sha>` yourself or publish it yourself." |
| `sync_foreign_operation` | step 2 `foreign_op`; `FINISH_FAIL no_merge_head` / `foreign_merge`; resume row 6 | Another operation owns the checkout. It was not touched. |
| `sync_merge_failed` | step 4 (git refused, or the probe and the merge disagree); step 5 `uv` failure | git's own file list, or the failing command's output; the merge was aborted. |
| `sync_marker_left`, `sync_unmerged_left`, `sync_staged_unexpected` | step 9 finish gate | The guard that failed and the paths; the merge stays in progress with nothing committed. |
| `sync_commit_failed` | step 9 `hook_rejected` (or `usage`) | Hook output verbatim; the merge stays in progress with the resolution intact; commit it yourself after fixing the cause, or abort it. |
| `sync_head_mismatch` | step 1; step 10(a) | The PR head moved or the checkout is not the PR head; the local merge commit is named when one exists. |
| `sync_range_mismatch` | step 10(b); `FINISH_FAIL parents_mismatch` | The commit's parents are not exactly the PR head and the recorded base tip. |
| `sync_base_moved` | step 10(c) | The recorded base tip is no longer on `origin/<base>` (the base was rewritten). |
| `sync_tier3` | steps 5 to 6 (Tier 2 escalation: semantic, intent not statable, validator disagreement, evidence failure, unreadable file); step 5 lock trust gate (Tier 1 or Tier 2: the merged `pyproject.toml` names code `uv lock` would run) | The Tier 3 template plus the reason (for the lock trust gate, each finding); the merge was aborted; `resolution.md` kept (Tier 2). |
| `sync_validation_failed` | step 7 | The red gate; a red base can cause this (the section 6 command shows the checks of `origin/<base>`); the merge was aborted. |
````

### src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:150-170

````markdown
`terminal_augment_no_response` or `terminal_timeout`. `terminal_augment_no_response` reaches the Final
release, which releases; `terminal_timeout` never reaches a clean CI, so the draft stays held.

## 3. Pre-push (Wave 6, at the pre-push head guard step, before `push_decision`)

Read with the script. The PR must show `OPEN`; otherwise halt `terminal_halted` with reason
`pr_not_open`, push nothing, and report the local commit `<target_sha>` that holds the fixes. This
read applies whatever the guard phase is, including `disabled`, and at every ordinal that reaches the
push. It comes in addition to the head check of the pre-push head guard, never in place of it. After
the pre-push check comes the checkpoint of section 4.

## 4. Checkpoint, final release and post-ready window

### Checkpoint (hold, never release)

Four sites, each: read, decide with
`checkpoint_decision(mode=..., ordinal=..., guard=..., read=...)`, act: (1) the end of Wave 3; (2) the
Wave 6 pre-push head guard, after the OPEN check; (3) right after every `push_completed`, a sync push
included; (4) the start of the Wave 8 CI wait. A checkpoint never marks the PR ready. The per-cycle
bullets only mint ids and run these checkpoints; they never call the engage decision while the guard is
held. After a push the order is checkpoint, reply and resolve, then the S5a re-trigger, so re-trigger
````

### src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md:205-222

````markdown
> format all green this cycle); (3) `needs_human_decision == false` for every finding in the cycle;
> (4) `round_counter < max_rounds`; (5) the cycle produced at least one grounded, applied edit
> (`applied_edits > 0` — never push an empty or ungroundable-only cycle). If any predicate is false
> the FSM routes to `HALT_*` (HALT_HUMAN for (3), HALT_MAX_ROUNDS for (4), TERMINAL_CLEAN/report for
> (5), report-only for (1)–(2)) and NO push occurs. Every push, authorized or blocked, writes a
> **write-ahead `push_decision` audit record** to the run-log naming which predicates held; this
> record is mandatory at L3 and is the audit primitive (not a per-push interactive prompt). There is
> no interactive confirmation before a push (Wave 6 has no confirm step): the `push_decision`
> record + the `--monitor 3` arming (typed or the default) is the recorded authorization. Use `--monitor 2` to stop before any push.
> One exception: the SKILL's pre-push head guard (the PR head must still equal the stored pre-push
> SHA on the bound branch, and the commit to push must have exactly one parent, that same SHA, so a
> fast-forward carries only the cycle's fix commit) runs BEFORE this conjunction. A guard failure is
> not a push decision: it appends `terminal_halted` with reason `pr_head_mismatch` or
> `push_range_mismatch` and HALTs, and no `push_decision` record is written. The parent check applies
> only when the cycle applied edits: a zero-edit cycle has no fix commit, so predicate (5) blocks its
> push and the `push_decision` record is still written.

Predicate (5) closes the "announce-resolved with nothing actually changed" hole. The
````

### tests/skills/test_worker_contract.py:3240-3250

````python
# Whole words, not followed by a word character or "-", so `git merge-base`
# is not `git merge`. `git -C <path> <verb>` counts as `git <verb>`.
WRITE_VERB_RE = re.compile(
    r"\b(?:git(?:\s+-C\s+\S+)?\s+(?:add|commit|push|merge|stash|update-ref|worktree\s+(?:add|remove))"
    r"|gh\s+(?:pr|api))(?![\w-])"
)

_CATEGORY_RE = re.compile(
    r"^(?:wc9-allowed|deferred:P[1-4]|never-worker|no-command|read-only)$"
)

````

### tests/skills/test_worker_contract.py:3283-3296

````python
                text = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for n, line in enumerate(text.splitlines(), 1):
                found = WRITE_VERB_RE.findall(line)
                if not found:
                    continue
                verbs = []
                for m in found:
                    verb = re.sub(r"\s+", " ", re.sub(r"\s+-C\s+\S+", "", m))
                    if verb not in verbs:
                        verbs.append(verb)
                hits.append((_rel(p, root), "+".join(verbs), line.strip(), n))
    return hits
````

### tests/pr_submit/test_static_grep.py:107-147
[trimmed: 45 lines copied from .dev/reflect/pre-remediationSourc-20261220234450/reviewer-briefs/reviewer-1.md lines 502-546]
### tests/pr_submit/test_static_grep.py:668-698
[trimmed: 35 lines copied from .dev/reflect/pre-remediationSourc-20261220234450/reviewer-briefs/reviewer-1.md lines 548-582]
### tests/pr_submit/test_conflict_sync_protocol.py:160-172

````python
    _assert_in_order(text, ("**Step 1. Head check.**", "sync_started", merge_cmd))
    _assert_in_order(text, ("merge_preflight_ok", "sync_started", merge_cmd))
    _assert_in_order(
        text,
        (
            "**Step 10(a). Head re-read.**",
            "merge_parent_ok(<parents>, pre_push_sha, base_sha)",
            "--is-ancestor",
            "The deterministic core DECIDES",
            PUSH_LINE,
        ),
    )

````

### tests/pr_submit/test_conflict_sync_protocol.py:625-648

````python


# --- FR-21 prohibited-operation scan -----------------------------------------

PROHIBITED_OPERATIONS = (
    r"\bgit\s+stash\b",
    r"--no-verify\b",
    r"--amend\b",
    r"\badd\s+(-A|--all|\.)(\s|$|`)",
    r"--(ours|theirs)\s+(--\s+)?\.(\s|$|`)",
    r"\bcheckout\s+--(ours|theirs)\s*(`|$)",
    r"-X\s*(ours|theirs)\b",
    r"-s\s+ours\b",
    r"\breset\s+--hard\b",
    r"\bcommit\s+--only\b",
    r"\bcommit\s+(-a|--all)\b",
    r"\bgit\s+config\b",
    r"\bgit\s+worktree\b",
    r"\bgit\s+rebase\b",
    r"rerere\.enabled=true",
)
_CHECKOUT_OR_SWITCH = re.compile(r"\bgit\s+(checkout|switch)\b")
_ONLY_CHECKOUT = "git checkout --ours -- uv.lock"

````

### tests/pr_submit/test_conflict_sync_protocol.py:773-789

````python
def test_spec_byte_identical_fragments_survive():
    skill = _read(SKILL_MD)
    assert "with `--pr <N>`, at any level, do not rebase" in skill
    assert "rebase if behind `origin/<base>`" in skill
    wave6 = skill[skill.index("- **Wave 6 (L3 only):**") :]
    wave6 = wave6[: wave6.index("\n- **Wave 6b")]
    for fragment in (
        "pr_head_ok(<local branch>, pre_push_sha,",
        "push_parent_ok(<parents>, pre_push_sha)",
        "The deterministic core DECIDES",
        "then set `pre_push_sha := target_sha`",
    ):
        assert fragment in wave6, fragment
    assert "push any commit besides the cycle's one fix commit" in _read(COMMAND_MD)
    machine = _prose(STATE_MACHINE_REF)
    assert "the commit to push must have exactly one parent, that same SHA" in machine
    assert "The parent check applies only when the cycle applied edits" in machine
````

### tests/pr_submit/test_merge_guard_protocol.py:645-690
[trimmed: 50 lines copied from .dev/reflect/pre-remediationSourc-20261220234450/reviewer-briefs/reviewer-1.md lines 653-702]
### tests/pr_submit/test_merge_guard_protocol.py:845-860

````python
    bullet = _guard_bullet(_skill(), 8)
    assert bullet and "kind `ci`" in bullet and "`ci-<n>`" in bullet


def test_the_s5a_and_pre_push_sentences_are_byte_identical_to_the_recorded_text():
    text = _skill()
    wave6 = [line for line in text.splitlines() if line.startswith(WAVE6_LINE_START)]
    assert len(wave6) == 1
    for sentence in (S5A_START, PREPUSH_SENTENCE):
        assert text.count(sentence) == 1, sentence[:40]
        assert sentence in wave6[0], sentence[:40]
    # The new bullet is its own line: it never sits inside the pinned Wave 6 line.
    assert "merge guard" not in wave6[0]


def test_the_state_machine_overlay_says_guard_phases_are_folded_values():
````

### tests/pr_submit/test_merge_guard_scenarios.py:55-120
[trimmed: 70 lines copied from .dev/reflect/pre-remediationSourc-20261220234450/reviewer-briefs/reviewer-1.md lines 725-794]
### tests/pr_submit/test_merge_guard_scenarios.py:285-300

````python

    def edit(self, cycle):
        if "terminal_halted" not in self.types():
            self.append("fix_applied", cycle_id=cycle)

    def pre_push(self):
        """The Pre-push step: the PR must be OPEN before ``push_decision``."""
        if not self.active:
            return True
        read = self.read()
        if not read.ok or read.state != "OPEN":
            self.append("terminal_halted", reason="pr_not_open")
            return False
        return True

    def push_start(self, cycle, target=TARGET):
````

### tests/pr_submit/test_conflict_scripts.py:155-200
[trimmed: 50 lines copied from .dev/reflect/pre-remediationSourc-20261220234450/reviewer-briefs/reviewer-1.md lines 817-866]
### tests/pr_submit/test_conflicts_core.py:1300-1316

````python
            )
            assert got == DEFAULT_ACTION


def test_report_and_halt_reasons_overlap_in_exactly_eight():
    assert c.REPORT_REASONS & c.HALT_REASONS == {
        "tier_above_cap",
        "conflict_tier3",
        "probe_failed",
        "merge_tree_unsupported",
        "github_disagrees",
        "sync_cap",
        "late_conflict",
        "router_unreachable",
    }


````

### .dev/reflect/pre-remediationSourc-20261220234450/artifacts/coverage-matrix.yaml:1-99

````yaml
[trimmed: 99 lines copied from .dev/reflect/pre-remediationSourc-20261220234450/artifacts/coverage-matrix.yaml lines 1-99]
````

## Coverage slice

| Row | Source | Spec line | Match | Best task (ratio) |
|---|---|---|---|---|
| REQ-1153001 | parsed | 26 | none | None (None) |
| REQ-1153002 | parsed | 27 | none | None (None) |
| INF-001 | inferred | 28 | containment | Task 1 (0.7879) |
| INF-002 | inferred | 29 | none | Task 3 (0.4737) |
| INF-003 | inferred | 30 | containment | Task 3 (0.6818) |
| INF-004 | inferred | 31 | containment | Task 5 (0.6923) |
| INF-005 | inferred | 32 | none | Task 4 (0.25) |
| INF-006 | inferred | 33 | none | Task 2 (0.2) |
| INF-019 | inferred | 54 | none | Task 7 (0.5897) |
| INF-020 | inferred | 55 | none | Task 7 (0.5217) |
| INF-021 | inferred | 56 | none | Task 3 (0.1053) |
