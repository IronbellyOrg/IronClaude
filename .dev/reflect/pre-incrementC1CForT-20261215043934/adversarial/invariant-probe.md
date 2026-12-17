# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

Fault-finder: one Agent-tool subagent (general-purpose type), independent of both advocates, given the emerging consensus K1 to K14, all Round 1 and Round 2 transcripts and `diff-analysis.md`. Its full output is `rounds/round-2-5-fault-finder.md`; the table below is that output with the evidence column shortened. "plan" is the plan file; paths without a folder are under `src/superclaude/skills/sc-iteration-clickup-protocol/`.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | K12's reverse-edit undo restores `data/error-codes.json` and `test_finish.py` byte for byte; nothing checks it, and Task 1's diff check (plan:40) allows only four changes | UNADDRESSED | MEDIUM | plan:89, plan:40; `~/.claude/skills/sc-implement-protocol/SKILL.md:128-129` |
| INV-002 | state_variables | The stale `.claude/` copy between Tasks 1 and 11 affects no task's tests | ADDRESSED | LOW | `tests/skills/iteration_clickup/loader.py:14-16`; `scripts/lib/state.py:24` |
| INV-003 | state_variables | The driver might not stop at S9, leaving Task 1's data edit with no way back | ADDRESSED | LOW | `scripts/iterclick.py:3337-3339`, `:847-855` |
| INV-004 | state_variables | K10: a push after `/sc:implement` carries the result file and the plan review reports, though Task 11 stages only `.dev/tasks` | UNADDRESSED | LOW | plan:151; brief:3, :16-17 |
| INV-005 | guard_conditions | Task 6 equates "really read" with "flagged True"; the flag means "I-1 writes the key", and `plan/map.json` `iteration` (True) is never read by name | UNADDRESSED | MEDIUM | plan:96, :99, :107; `scripts/lib/inputs.py:49-53`, `:94`, `:350-353`, `:493-553` |
| INV-006 | guard_conditions | A read failure "survives its retries"; the helper retries only a GET 429, so "A read failed after its retries" in the `E-CLK-READ` meaning is not backed by the driver | UNADDRESSED | MEDIUM | plan:80, plan:36; `scripts/lib/clickup_api.py:172`, `:186-195`, `:216-223`; `data/error-codes.json:167-168` |
| INV-007 | guard_conditions | Task 11's "failures that also occur on commit `1ba4ac196`" needs a baseline; rerunning that commit with uncommitted work needs a checkout or a shared stash | UNADDRESSED | MEDIUM | plan:154; `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1b.md:26-27` |
| INV-008 | guard_conditions | Task 8's pytest line guards its edits ("the tests that read the design page"); neither file reads the page | UNADDRESSED | LOW | plan:126; `tests/skills/test_iteration_clickup_protocol.py:39-41`; `tests/commands/test_iteration_clickup_command.py:17` |
| INV-009 | guard_conditions | Task 1's dependents list is complete; `state.py` and `iterclick.py` also load the data (read `exit` and `kind` only) | UNADDRESSED | LOW | plan:42; `scripts/lib/state.py:32`; `scripts/iterclick.py:635-640`, `:854` |
| INV-010 | count_divergence | N-1's other guide lines (53, 54, 686, 703) still hold | ADDRESSED | LOW | page:226, :1322; guide:53, 54, 686, 703 |
| INV-011 | count_divergence | Kept case names "33rd code" and "third wait" state counts nothing enforces once `KIND_COUNTS` goes | UNADDRESSED | LOW | `tests/skills/iteration_clickup/test_data_files.py:316`, `:324`; plan:20 |
| INV-012 | count_divergence | After K4 the test name `test_every_expected_code_is_named_once_with_its_exit_and_kind` promises "once" and "exit" but checks neither | UNADDRESSED | LOW | `test_data_files.py:341`; plan:58 |
| INV-013 | collection_boundaries | `handoff/features/*.md` (its one key False) can be called "not read", but `plan_hash` reads every file under `handoff/` | UNADDRESSED | MEDIUM | `scripts/lib/inputs.py:99`, `:105`, `:325-331`, `:354-356`; `tests/skills/iteration_clickup/test_inputs_contract.py:455-458` |
| INV-014 | collection_boundaries | A plain name match finds short True keys (`key`, `line`, `iteration`, `schema`) inside other words, so a missing one is never reported | UNADDRESSED | MEDIUM | `scripts/lib/inputs.py:64`, `:73`, `:83`, `:85`, `:94`; plan:107 |
| INV-015 | collection_boundaries | Greps with zero or two matches: only "what the planning skill reads" matches twice per file | ADDRESSED | LOW | page:125, :163, :226, :235, :255, :1322 |
| INV-016 | interaction_effects | K5's per-file scope suffices; Task 6 fixes no layout, its "not read" sentence names False keys, and near names cross files (`iteration.end` True, `iteration end` False) | UNADDRESSED | MEDIUM | plan:96, :107; `scripts/lib/inputs.py:61`, `:71`, `:73`, `:95-97` |
| INV-017 | interaction_effects | K1's narrower phrase check agrees with Task 2's 32-cell told comparison | ADDRESSED | LOW | `refs/errors.md:31-32`; `data/error-codes.json:209`, `:217` |
| INV-018 | interaction_effects | Task 8 (no declared dependency) runs the protocol test, which fails between Tasks 1 and 2; safe only because tasks run in file order | ADDRESSED | LOW | plan:126; `~/.claude/skills/sc-implement-protocol/SKILL.md:115` |
| INV-019 | sufficiency_challenge | K2's option (b), moving only Task 3's pytest line to Task 4, makes Task 3 pass; it does not, because Task 3's own new test (plan:62) fails while `SECOND_FIELDS` expects `note_in_s9` | UNADDRESSED | HIGH | plan:62-64; `test_data_files.py:64-65`, `:164-167`, `:328` |
| INV-020 | sufficiency_challenge | K6's before-and-after `git status` proves "no other file touched"; status shows an untracked file's path, not its content, and the worktree belongs to another session | UNADDRESSED | MEDIUM | plan:141, :144-145; brief:10; folder listing of the planning worktree's `.dev/brainstorms/20261210-iteration-clickup-skill/` |
| INV-021 | sufficiency_challenge | K1 alone lets Tasks 1 and 2 pass (all their checks enumerated); what is left is plan:42's "must keep working", which could fail a strict Task 1 reviewer | UNADDRESSED | LOW | plan:40-42, :51-52 |
| INV-022 | sufficiency_challenge | K14 alone lets Task 8 pass (all six checks enumerated) | ADDRESSED | LOW | plan:124-126 |

### Forced round on the open items (gate resolution)

The HIGH UNADDRESSED item INV-019 blocked convergence. Both advocates were resumed for a forced round on INV-019 and on the eight MEDIUM items (`rounds/round-2-5-forced-advocate-1.md`, `rounds/round-2-5-forced-advocate-2.md`). The orchestrator re-read the code behind each item before ruling (`scripts/lib/inputs.py:94`, `:350-356`, `:410-422`, `:479-563`; `scripts/lib/clickup_api.py:13`, `:165-224`; `data/error-codes.json:160-169`; `result-build-c1b.md:20-31`; no reference to the design page in either Task 8 test file).

| ID | Variant 1 advocate | Variant 2 advocate | Resolution | Status after |
|----|----|----|----|----|
| INV-019 | QUALIFY: (b) fails; swapping the order (Task 4 after Task 1, Task 3 after Task 4) also works, since Task 1 changes no `kind` | ACCEPT: keep only fix (a) | The K2 fix is narrowed to: the `SECOND_FIELDS` edit and the `:328` repair land before any Task 3 check runs (merge them into Task 3, or run Task 4 before Task 3); option (b) is dropped | ADDRESSED |
| INV-001 | ACCEPT, Medium | QUALIFY, Medium | Folded into the K12 fix: save a checksum before the temporary edit, require equality after the undo | ADDRESSED in the merge |
| INV-005 | ACCEPT, Medium | ACCEPT, Medium | New merged finding (Medium) | ADDRESSED in the merge |
| INV-006 | QUALIFY, Medium (meaning only) | QUALIFY, Medium | New merged finding (Medium); the told sentence is recorded, not fixed | ADDRESSED in the merge |
| INV-007 | QUALIFY, Medium | ACCEPT, Medium | New merged finding (Medium) | ADDRESSED in the merge |
| INV-013 | QUALIFY, Medium (fold into K5) | QUALIFY, Note | Folded into the K5 fix | ADDRESSED in the merge |
| INV-014 | ACCEPT, Medium (fold into K5) | QUALIFY, Medium (fold into K5) | Folded into the K5 fix | ADDRESSED in the merge |
| INV-016 | ACCEPT, Medium (fold into K5) | ACCEPT, Medium (fold into K5) | Folded into the K5 fix | ADDRESSED in the merge |
| INV-020 | QUALIFY, Medium; K6 stays Blocking | ACCEPT, Medium; sets K6's fix | Folded into the K6 fix: a checksum of that folder before and after, no git command there | ADDRESSED in the merge |

The LOW items INV-004, INV-008, INV-011 and INV-012 are folded into merged findings (INV-004 into K10's fix; INV-008, INV-011 and INV-012 as Notes). INV-009 and INV-021 need no plan change: the two extra loaders read only `exit` and `kind`, which Task 1 does not change, and plan line 42 itself names the later tasks that update the dependents.

## Summary

- **Total findings**: 22
- **ADDRESSED** (as the fault-finder found them): 7 (INV-002, INV-003, INV-010, INV-015, INV-017, INV-018, INV-022)
- **UNADDRESSED** (as found): 15
  - HIGH: 1 (INV-019)
  - MEDIUM: 8 (INV-001, INV-005, INV-006, INV-007, INV-013, INV-014, INV-016, INV-020)
  - LOW: 6 (INV-004, INV-008, INV-009, INV-011, INV-012, INV-021)
- **After the forced round**: HIGH UNADDRESSED 0, so the invariant gate no longer blocks convergence. The MEDIUM items were logged as warnings and are carried into the refactor plan.
