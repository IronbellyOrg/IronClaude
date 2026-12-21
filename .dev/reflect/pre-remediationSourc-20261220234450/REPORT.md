```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.73
citations_total: 90
citations_revalidated: 90
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report: plan for issue 1153 (pre-execution review)

## In plain words

Background: this review checked the seven-task plan that fixes issue 1153 (the pull-request tool pushed repairs to merged or closed pull requests) against its source text, before anyone runs the plan. Two reviewers on different model families audited it and a debate merged what they found.
What each answer does: No answer needed. The plan workflow's repair step reads this report next: it repairs the one blocking finding (M1) and the six Medium findings (M2 to M7) on a copy of the plan and leaves the three Notes (M8 to M10) unchanged.
Risks: the plan as written breaks its own scope rule (it edits two test files the source does not allow) and two acceptance checks could not pass when their tasks end. Run unrepaired, an executor meets red tests mid-run. Reviewer independence is not proven: one reviewer's own report named a different model than the one requested, and the executor's model class could not be resolved.

## Review summary

- Mode pre (UC-1). Tier 2, because the spec has only 2 labelled requirement ids against 21 inferred requirement rows (parse-density guard) and the calibrated confidence of the first-pass card was 0.62 (`.dev/reflect/pre-remediationSourc-20261220234450/artifacts/tier1-calibration.yaml:10`).
- Panel (template wonsol, anthropic-only): reviewer 1 analyzer on sonnet, reviewer 2 qa on haiku; blind calibration on opus (calibrated confidence 0.75 and 0.71); adversarial merge with two sonnet advocates, two rounds and an invariant probe.
- Merged verdict: FAIL, one blocking finding (M1). Convergence 0.80 (12 of 15 debate points agreed) but blocked by two HIGH unaddressed invariants (INV-001, INV-007), so the adversarial run's own status is partial (`.dev/reflect/pre-remediationSourc-20261220234450/adversarial/adversarial/return-contract.yaml:1-19`).
- Base selection: reviewer 1 card, 22 of 30 criteria, combined score 0.7917 against 0.6125 (`.dev/reflect/pre-remediationSourc-20261220234450/adversarial/adversarial/base-selection.md:126-127`).

## Coverage

- Parsed requirement ids: 2 (REQ-1153001 and REQ-1153002 at `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:26-27`); neither appears in the plan, so parsed coverage_pct is 0.0 (`.dev/reflect/pre-remediationSourc-20261220234450/artifacts/coverage-matrix.yaml:4-11`).
- Inferred rows: 21; union coverage_pct_union 0.6522 (15 of 23 matched); S_dev_density 0.3478; coverage_degraded parsed-sparse.
- Unmapped in the union: REQ-1153001, REQ-1153002, INF-002, INF-005, INF-006, INF-019, INF-020, INF-021. The matcher reads only the Task sections; INF-002, INF-019, INF-020 and INF-021 are carried by the Constraints list and the Pipeline Hardening block of the plan (`.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:19-24` and `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:112-120`). INF-005 and INF-006 are not carried anywhere (finding M2 covers INF-006).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | The pure helper test shows that pr_head_ok is True for the merged pull request with a deleted branch while pr_open_ok is False, and that a decoy ref refs/heads/refs/heads/branch, a refs/tags line, a short commit id, a space instead of a tab, an empty read and a state of CLOSED, open, null or None are all False | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:28` | containment (Task 1, 0.7879) |
| INF-002 | No sentence pinned by tests/pr_submit/test_merge_guard_protocol.py (lines 682-687 and 849-857) is edited, and the existing suites tests/pr_submit, tests/skills/test_worker_contract.py and tests/skills/test_post_release_resolve.py keep passing | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:29` | none (best Task 3, 0.4737) |
| INF-003 | The helper and every new line of fsm.py and refs/state-machine.md contain no gh or git word (tests/pr_submit/test_static_grep.py lines 136-147), and every new gh command keeps --repo "$REPO" | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:30` | containment (Task 3, 0.6818) |
| INF-004 | Run make sync-dev then make verify-sync; stage only src/ files, docs and tests, never anything under .claude/ | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:31` | containment (Task 5, 0.6923) |
| INF-005 | The change is limited to the files listed under Files | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:32` | none (best Task 4, 0.25) |
| INF-006 | No new lint or type errors introduced | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:33` | none (best Task 2, 0.2) |
| INF-007 | src/superclaude/pr_submit/fsm.py: add the pure helper pr_open_ok(state, head_branch, remote_refs) after pr_head_ok; it returns True only when the stripped state equals OPEN, the head branch is a real name (not empty, null or HEAD), and some line of the printed ls-remote output splits on the tab into a full 40-hex commit id and a ref exactly equal to refs/heads/ plus the branch; it compares by equality, never by pattern; its text, docstring included, contains no gh or git word | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:11` | containment (Task 1, 0.9259) |
| INF-008 | src/superclaude/pr_submit/conflicts.py: add pr_not_open to HALT_REASONS | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:12` | containment (Task 2, 1.0) |
| INF-009 | src/superclaude/skills/sc-pr-submit-protocol/SKILL.md: add one new bullet on its own line right after the Wave 6 line, titled so that neither the title nor the body contains merge-guard, merge_guard or merge guard; it runs immediately before push_decision, after the head and parent checks, for the Wave 6 fix push, the Branch B crash re-drive and the Wave 8 CI repair push; it reads the PR state word with gh pr view <N> --repo "$REPO" --json state -q .state and the head branch with ls-remote origin "refs/heads/$HEAD_BRANCH" (with git -C "$WT" under --worktree), using neither the deprecated heads option nor the exit-code option; it requires pr_open_ok; on False or an unreadable read it appends terminal_halted with reason pr_not_open plus pr_state and remote_branch, pushes nothing, writes no push record and names the local commit; a zero-edit cycle skips it; also add one row to the Error Handling table | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:13` | containment (Task 3, 0.954) |
| INF-010 | src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md: add step 10(d) Open check after step 10(c) and before the paragraph that starts Every step 10 failure, with the same two reads in a fenced block, the same helper, failure pr_not_open preceded by the existing sync_concluded halted record, a pr_not_open row in the reason table next to sync_base_moved, and the three deltas wording at its start changed to four | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:14` | containment (Task 4, 0.9762) |
| INF-011 | src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md: one sentence in section 3 saying the same check runs without the guard; keep the tokens OPEN, pr_not_open, before push_decision and disabled that tests pin | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:15` | containment (Task 5, 0.9615) |
| INF-012 | src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md: one sentence after the pre-push exception paragraph saying the open check appends terminal_halted pr_not_open and writes no push_decision, using no gh or git word | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:16` | containment (Task 5, 1.0) |
| INF-013 | docs/developer-guide/pr-submit-merge-guard.md: one sentence under When the guard acts saying that mode_off does not disable the universal open check | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:17` | containment (Task 5, 1.0) |
| INF-014 | tests/skills/test_worker_contract.py: two new WRITE_VERB_CLASSIFICATION keys with verb gh pr and category never-worker, one for the whole new SKILL.md bullet and one for the state read line in conflict-mechanical.md | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:18` | containment (Task 3, 0.875) |
| INF-015 | tests/pr_submit/test_pre_pr_checks.py: pure tests for the helper, including fixtures with the captured live values of merged pull requests 1556 and 1559 and the measured decoy line | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:19` | containment (Task 1, 0.9474) |
| INF-016 | tests/pr_submit/test_pr_open_check.py: new file using a real local bare origin (the make_repos helper of tests/pr_submit/test_conflict_scripts.py) and static pins on the new bullet and on step 10(d) | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:20` | containment (Task 7, 0.8421) |
| INF-017 | tests/pr_submit/test_merge_guard_scenarios.py: add a branch_present keyword to the Guarded driver and a mode-independent open_check step; leave pre_push unchanged | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:21` | containment (Task 6, 0.9375) |
| INF-018 | tests/pr_submit/test_static_grep.py: static pins for the new bullet and for step 10(d) where they fit that file | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:22` | containment (Task 4, 0.6923) |
| INF-019 | Blocker HC1 (runtime entrypoint): add a replay that reaches the real boundary, namely the written protocol run against a local bare origin and a stub gh, as the conflict end-to-end tests do, with a fix-reverted run showing that the merged-pull-request plus deleted-branch push is not stopped and a fix-applied run showing that it is, and the decoy-ref negative witness for the helper | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:54` | none (best Task 7, 0.5897) |
| INF-020 | Blocker HC3 (unmask and sweep): add the positive, sibling-negative and mixed full-output fixtures for the helper with per-consumer stop assertions for the Wave 6 push, the CI push, the Branch B re-drive and the sync push | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:55` | none (best Task 7, 0.5217) |
| INF-021 | Blocker HC5 (off-path review): obtain an independent review of the implemented change that did not write it, through the reflect pre and post gates of the plan route or a separate reviewer | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:56` | none (best Task 3, 0.1053) |

## Merged findings

### M1 (Blocking, contradiction)

- Claim: Source scope line limits the change to its listed Files, but Task 2 edits test_conflicts_core.py and Task 4 edits test_conflict_sync_protocol.py, neither listed; the first repair (move the tests) also left Task 4 and Task 2 acceptance unpassable.
- Repair: Do not widen Files. Create test_pr_open_check.py in Task 4 (Task 7 appends), move the HALT_REASONS test to test_pre_pr_checks.py with Depends on Task 1 for Task 2, and rewrite Task 2 acceptance to name that file.
- Sources: v1.F1, v2.F2, INV-001, INV-002, INV-007
- Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:32`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:9-22`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:19`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:20`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:22`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:41`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:46`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:66`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:68`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:104`; `tests/pr_submit/test_pre_pr_checks.py:18`; `tests/pr_submit/test_pre_pr_checks.py:19-27`; `src/superclaude/pr_submit/conflicts.py:151`; `tests/pr_submit/test_conflicts_core.py:1305`

### M2 (Medium, missing-requirement)

- Claim: Source requires no new lint or type errors, but no task or final check runs a lint or type check; the worker brief regression gate backstops it only at level full-submit.
- Repair: Add one line to one task's acceptance criteria (for example Task 7) that runs make lint.
- Sources: v1.F4, v2.F1
- Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:33`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:106-110`; `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:13`; `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:37`

### M3 (Medium, missing-requirement)

- Claim: No task cites REQ-1153001 or REQ-1153002, so delivery per criterion cannot be traced, although Tasks 6 and 7 deliver both in substance.
- Repair: Cite REQ-1153001 in the acceptance criteria of Tasks 3 and 4, REQ-1153002 in Tasks 6 and 7, and both in the Goal line.
- Sources: v1.F3
- Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:26-27`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:96-97`

### M4 (Medium, unpassable-check)

- Claim: Tasks 3 and 4 quote the remote read as ls-remote origin without git; a fence line starting ls-remote fails test_allowed_tools_cover_every_program, which allows only git, gh, uv, make and jq as first words.
- Repair: Write git ls-remote origin refs/heads/<HEAD_BRANCH>; the step 10(d) fence holds exactly two plain command lines (gh pr view and git ls-remote), no comments, none mentioning push, placed after line 176 and before line 185.
- Sources: v1.F2, INV-005
- Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:54`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:68`; `tests/pr_submit/test_conflict_sync_protocol.py:724-746`; `tests/pr_submit/test_conflict_sync_protocol.py:40`; `tests/pr_submit/test_conflict_sync_protocol.py:720-746`; `tests/pr_submit/test_conflict_sync_protocol.py:754-767`; `tests/pr_submit/test_conflict_sync_protocol.py:158-170`

### M5 (Medium, unpassable-check)

- Claim: Task 5 edits refs/merge-guard.md under the root scanned by test_worker_contract.py but its acceptance does not run it; that test needs an exact whole-line key for every new line matching the write-verb pattern.
- Repair: Add tests/skills/test_worker_contract.py to Task 5 acceptance, and have Tasks 3 and 4 key every new write-verb line, not one.
- Sources: INV-003
- Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:82-85`; `tests/skills/test_worker_contract.py:3234-3245`; `tests/skills/test_worker_contract.py:3299-3306`; `tests/skills/test_worker_contract.py:5229`

### M6 (Medium, missing-requirement)

- Claim: No text says a Branch B re-drive of kind merge, sync or ci runs the step 10(d) open check before its push; the re-drive rows and the Branch B text name only the full head guard.
- Repair: State in step 10(d) or the re-drive rows that a re-drive of kind merge, sync or ci runs the open check before its push, and make Task 7 consumer assertions cover it.
- Sources: INV-008
- Citations: `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:270-272`; `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:327`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:26`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:104`

### M7 (Medium, other)

- Claim: Task 1 says names empty, null, HEAD and None never give True, but fsm.py rejects Python None only as a non-string; the string None is a legal branch name and is accepted. The line-156 rewrite must also move from three deltas to four.
- Repair: Task 1 must say Python None (not the string None), and the line-156 rewrite must list the open check as the fourth delta after head, parent and base ancestry.
- Sources: INV-006
- Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:35`; `src/superclaude/pr_submit/fsm.py:635`; `src/superclaude/pr_submit/fsm.py:656`; `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:156`

### M8 (Note, other)

- Claim: The reflect coverage matrix has no rows for source.md lines 48-50 (blocked status, no waiver) or line 57 (other remote readers excluded); the plan carries both, so this is traceability only.
- Repair: Add matrix rows for source.md:48-50 and source.md:57; no plan change.
- Sources: v2.F3
- Citations: `.dev/reflect/pre-remediationSourc-20261220234450/artifacts/coverage-matrix.yaml:13-35`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:48-50`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:57`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:23`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:114-116`

### M9 (Note, other)

- Claim: Task 6 says the driver reads state through the fake gh with the json state field, but the fake pr view ignores --json and -q and prints the whole view.json.
- Repair: Reword Task 6 so the driver parses view.json and takes its state field.
- Sources: v1.F5
- Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:93`; `tests/pr_submit/test_set_draft_state.py:41-46`; `tests/pr_submit/test_merge_guard_scenarios.py:127-130`

### M10 (Note, other)

- Claim: Task 3 says to place the new SKILL.md bullet before the Wave 6 merge guard bullet or the Wave 6b bullet, which leaves the position open.
- Repair: Name one position: directly after the Wave 6 L3 only bullet (line 338) and before the Wave 6 merge guard bullet.
- Sources: tier1.F3
- Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:54`

## Validator notes

The evidence validator re-read all 90 citations (every one, although the total is above 20 and policy would allow sampling) and dropped none. A zero-drop pass on a report of this size is an audit flag, not a clean signal (`zero-drop-flag: true` in audit.log). Four citations were kept with a note:

- M4: `tests/pr_submit/test_conflict_sync_protocol.py:724-746` scans only the fenced lines of conflict-mechanical.md and conflict-intent.md, so the first-word failure is real for Task 4 and cannot occur for Task 3's inline SKILL.md prose; recommendation R-004 for Task 3 is harmless but not test-driven. The placement bound "after line 176 and before line 185" is looser than the plan's "before the Every step 10 failure paragraph at line 179".
- M5: `tests/skills/test_worker_contract.py:5229` supports the stale-key side; the missing-key side is lines 3299-3306.
- M9: `tests/pr_submit/test_merge_guard_scenarios.py:127-130` is a precedent for JSON parsing in the driver, not a read of the fake gh output.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 90` = 0.00

## Recommendations

### Recommendation R-001: Keep every task inside the source's Files list

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
- **Change:** Repair Tasks 2, 4 and 7 so no task edits a file outside the source's Files list: create tests/pr_submit/test_pr_open_check.py in Task 4 and have Task 7 append to it (change Task 7's "Create" wording); move Task 2's HALT_REASONS membership test into tests/pr_submit/test_pre_pr_checks.py, add `Depends on: Task 1` to Task 2 and rewrite its acceptance text to name that file.
- **Verifier:** grep of the plan finds no task that edits tests/pr_submit/test_conflicts_core.py or tests/pr_submit/test_conflict_sync_protocol.py, and Task 2 carries `Depends on: Task 1`; when the plan is run, `uv run pytest tests/pr_submit -q` passes at the end of each of Tasks 2, 4 and 7.
- **Linked deviation(s):** M1
- **Priority:** P0

### Recommendation R-002: Add a lint check to Task 7

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
- **Change:** Add one acceptance line to Task 7 that runs the repository's `make lint`.
- **Verifier:** grep of the plan for `make lint` finds the line; at run time `make lint` exits 0.
- **Linked deviation(s):** M2
- **Priority:** P1

### Recommendation R-003: Trace REQ-1153001 and REQ-1153002 in the tasks

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
- **Change:** Cite REQ-1153001 in the Acceptance criteria of Tasks 3 and 4, REQ-1153002 in Tasks 6 and 7, and both in the Goal line.
- **Verifier:** grep of the plan for REQ-1153001 and REQ-1153002 finds each in the named tasks.
- **Linked deviation(s):** M3
- **Priority:** P1

### Recommendation R-004: Write the fenced remote read with a leading git

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
- **Change:** In Tasks 3 and 4 write the remote read as `git ls-remote origin "refs/heads/<HEAD_BRANCH>"` and state that the step 10(d) fence holds exactly two plain command lines.
- **Verifier:** `uv run pytest tests/pr_submit/test_conflict_sync_protocol.py -q` passes after Task 4, including test_allowed_tools_cover_every_program.
- **Linked deviation(s):** M4
- **Priority:** P1

### Recommendation R-005: Run the write-verb classification test in Task 5 and key every new line

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
- **Change:** Add `tests/skills/test_worker_contract.py` to Task 5's acceptance and tell Tasks 3 and 4 to key every new line that matches the write-verb pattern.
- **Verifier:** `uv run pytest tests/skills/test_worker_contract.py -q` passes after Tasks 3, 4 and 5.
- **Linked deviation(s):** M5
- **Priority:** P1

### Recommendation R-006: Cover the Branch B re-drive in step 10(d) and Task 7

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
- **Change:** State in Task 4 (step 10(d) or the re-drive row) that a re-drive of kind merge, sync or ci runs the open check before its push, and add it to Task 7's consumer assertions.
- **Verifier:** Task 7's consumer test fails when the re-drive coverage is removed.
- **Linked deviation(s):** M6
- **Priority:** P1

### Recommendation R-007: Say Python None in Task 1 and list four deltas in Task 4

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
- **Change:** In Task 1 say Python None (not the string "None") and, in Task 4, list the open check as the fourth delta at line 156.
- **Verifier:** grep of the plan finds `Python None` in Task 1 and `four deltas` with the open check named in Task 4.
- **Linked deviation(s):** M7
- **Priority:** P1

### Recommendation R-008: Add the two missing rows to the coverage matrix

- **File:** .dev/reflect/pre-remediationSourc-20261220234450/artifacts/coverage-matrix.yaml
- **Change:** Add rows for source.md lines 48-50 and 57 in the next reflect run's matrix; no plan change.
- **Verifier:** A rerun's matrix lists both spans.
- **Linked deviation(s):** M8
- **Priority:** P2

### Recommendation R-009: Reword Task 6's state read

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
- **Change:** Reword Task 6 so the driver parses view.json and takes its state field.
- **Verifier:** grep of the plan finds the reworded sentence.
- **Linked deviation(s):** M9
- **Priority:** P2

### Recommendation R-010: Name one position for the Task 3 bullet

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
- **Change:** Name one position for the new SKILL.md bullet in Task 3: directly after the Wave 6 L3 only bullet and before the Wave 6 merge guard bullet.
- **Verifier:** grep of Task 3 finds one position.
- **Linked deviation(s):** M10
- **Priority:** P2

## Not adopted

- Variant 2 F1 (lint gap graded blocking): its own advocate conceded, nothing named rests on it, partial backstops exist, and its own table rates it MEDIUM.
- Widening the Files list instead of moving the tests: it changes an owner-approved line (`source.md:32`) and the repair needs no owner decision.
- Variant 2's Deviations table and adherence counts (25 units, 23 covered): the counts are unverified and the table contradicts the card's own grades.
- Treating Variant 2's identity mismatch as a plan finding: it concerns the reviewer, not the plan, and is recorded in telemetry only.

## Reviewer identity and independence

- identity_source requested-pinned: neither reviewer's model id was read from a transcript. Reviewer 1 reported itself as claude-gw-tier1b and reviewer 2 as "OpenAI ChatGPT" while the panel pinned claude-sonnet-5-5 and claude-haiku-5-5 (`.dev/reflect/pre-remediationSourc-20261220234450/panel/resolution.json:1-40`; self-reports at `.dev/reflect/pre-remediationSourc-20261220234450/panel/cards/reviewer-1.md:4` and `.dev/reflect/pre-remediationSourc-20261220234450/panel/cards/reviewer-2.md:4`). identity_mismatch_suspected is true.
- executor_class_resolved false: no executor flag, env variable or log hint existed, so the anti-self-confirmation guarantee is weakened and no claim of verified independence is made.
- The panel resolved 2 of 3 requested reviewers (the template's third slot had no model under anthropic-only); the floor of 2 is met.

## Findings block

The merged findings in findings-v2 form (blocking = M1, Medium = M2 to M7, Note = M8 to M10). The `anchor` of a repairable finding is an exact, unique string of the plan.

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Source scope line limits the change to its listed Files, but Task 2 edits test_conflicts_core.py and Task 4 edits test_conflict_sync_protocol.py, neither listed; the first repair (move the tests) also left Task 4 and Task 2 acceptance unpassable.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md","line_start":32,"line_end":32},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md","line_start":9,"line_end":22},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":41,"line_end":41},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":46,"line_end":46},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":66,"line_end":66},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":68,"line_end":68},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":104,"line_end":104},{"role":"plan","path":"tests/pr_submit/test_pre_pr_checks.py","line_start":18,"line_end":18}],"anchor":"Add one test to tests/pr_submit/test_conflicts_core.py, next to the overlap test"}
{"id":"M2","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Source requires no new lint or type errors, but no task or final check runs a lint or type check; the worker brief regression gate backstops it only at level full-submit.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md","line_start":33,"line_end":33},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":106,"line_end":110},{"role":"plan","path":"src/superclaude/cli/issue_pipeline/templates/worker-brief.txt","line_start":13,"line_end":13},{"role":"plan","path":"src/superclaude/cli/issue_pipeline/templates/worker-brief.txt","line_start":37,"line_end":37}],"anchor":"- tests/pr_submit passes as a whole, and tests/skills/test_post_release_resolve.py still passes"}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No task cites REQ-1153001 or REQ-1153002, so delivery per criterion cannot be traced, although Tasks 6 and 7 deliver both in substance.","refs":["REQ-1153001","REQ-1153002"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md","line_start":26,"line_end":27},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":96,"line_end":97}],"anchor":"Goal: Before every remediation push of /sc:pr-submit"}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Tasks 3 and 4 quote the remote read as ls-remote origin without git; a fence line starting ls-remote fails test_allowed_tools_cover_every_program, which allows only git, gh, uv, make and jq as first words.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":54,"line_end":54},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":68,"line_end":68},{"role":"plan","path":"tests/pr_submit/test_conflict_sync_protocol.py","line_start":724,"line_end":746},{"role":"plan","path":"tests/pr_submit/test_conflict_sync_protocol.py","line_start":40,"line_end":40},{"role":"plan","path":"tests/pr_submit/test_conflict_sync_protocol.py","line_start":720,"line_end":746},{"role":"plan","path":"tests/pr_submit/test_conflict_sync_protocol.py","line_start":754,"line_end":767},{"role":"plan","path":"tests/pr_submit/test_conflict_sync_protocol.py","line_start":158,"line_end":170}],"anchor":"and ls-remote origin \"refs/heads/<HEAD_BRANCH>\""}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 5 edits refs/merge-guard.md under the root scanned by test_worker_contract.py but its acceptance does not run it; that test needs an exact whole-line key for every new line matching the write-verb pattern.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":82,"line_end":85},{"role":"plan","path":"tests/skills/test_worker_contract.py","line_start":3234,"line_end":3245},{"role":"plan","path":"tests/skills/test_worker_contract.py","line_start":3299,"line_end":3306},{"role":"plan","path":"tests/skills/test_worker_contract.py","line_start":5229,"line_end":5229}],"anchor":"- make verify-sync reports that src and the project mirror agree, and no file of the mirror folder is staged"}
{"id":"M6","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No text says a Branch B re-drive of kind merge, sync or ci runs the step 10(d) open check before its push; the re-drive rows and the Branch B text name only the full head guard.","refs":[],"citations":[{"role":"plan","path":"src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md","line_start":270,"line_end":272},{"role":"plan","path":"src/superclaude/skills/sc-pr-submit-protocol/SKILL.md","line_start":327,"line_end":327},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md","line_start":26,"line_end":26},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":104,"line_end":104}],"anchor":"a parametrized static test over the four consumers"}
{"id":"M7","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 1 says names empty, null, HEAD and None never give True, but fsm.py rejects Python None only as a non-string; the string None is a legal branch name and is accepted. The line-156 rewrite must also move from three deltas to four.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":35,"line_end":35},{"role":"plan","path":"src/superclaude/pr_submit/fsm.py","line_start":635,"line_end":635},{"role":"plan","path":"src/superclaude/pr_submit/fsm.py","line_start":656,"line_end":656},{"role":"plan","path":"src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md","line_start":156,"line_end":156}],"anchor":"and the names empty, null, HEAD and None never give True"}
{"id":"M8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The reflect coverage matrix has no rows for source.md lines 48-50 (blocked status, no waiver) or line 57 (other remote readers excluded); the plan carries both, so this is traceability only.","refs":[],"citations":[{"role":"plan","path":".dev/reflect/pre-remediationSourc-20261220234450/artifacts/coverage-matrix.yaml","line_start":13,"line_end":35},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md","line_start":48,"line_end":50},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md","line_start":57,"line_end":57},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":23,"line_end":23},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":114,"line_end":116}]}
{"id":"M9","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 6 says the driver reads state through the fake gh with the json state field, but the fake pr view ignores --json and -q and prints the whole view.json.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":93,"line_end":93},{"role":"plan","path":"tests/pr_submit/test_set_draft_state.py","line_start":41,"line_end":46},{"role":"plan","path":"tests/pr_submit/test_merge_guard_scenarios.py","line_start":127,"line_end":130}]}
{"id":"M10","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 says to place the new SKILL.md bullet before the Wave 6 merge guard bullet or the Wave 6b bullet, which leaves the position open.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md","line_start":54,"line_end":54}]}
```
