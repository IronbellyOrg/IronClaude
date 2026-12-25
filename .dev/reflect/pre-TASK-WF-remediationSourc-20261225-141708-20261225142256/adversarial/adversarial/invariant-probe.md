# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: independent agent, session default model (observed claude-fable-5-2), read-only. Full evidence text for each row follows the table, as the agent returned it.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | count_divergence | The example "3,000 repeats, 48,019 bytes" keeps a timing row under the limit in each name form | UNADDRESSED | MEDIUM | Holds for the bare name only; the path form at 3,000 repeats is 120,019 bytes; largest path-form counts 1,985 / 1,819 / 1,637 / 1,393 |
| INV-002 | count_divergence | The swapped timing rows can be brought under the limit while still coming from the swap helper of plan line 44 | UNADDRESSED | MEDIUM | Repeat counts are fixed inside the existing rows (worker tests lines 93-96); only one of eight swapped rows is under 65,536 |
| INV-003 | count_divergence | The limit is 65,536 bytes and "under 65,536" is the right side of it | ADDRESSED | LOW | Guard line 537 uses `-gt 65536`; all byte figures of the debate recomputed and hold |
| INV-004 | count_divergence | C-005 names every line of the technical reference that turns false (84, 1494, 1698) | UNADDRESSED | LOW | Lines 2021 and 2033 of the same file go stale too |
| INV-005 | interaction_effects | Moving the timing rows into "stays refused" touches no other quoted number in the plan | UNADDRESSED | MEDIUM | Plan line 138 says "the four other 'stay refused' rows of Task 1" |
| INV-006 | interaction_effects | The path-form repair of C-003 cannot create rows already refused today | ADDRESSED | LOW | All 26 swappable rows walked against worktree guard lines 86 and 145; the worktree guard has no size limit |
| INV-007 | interaction_effects | Adding Task 5 to Task 6's dependencies creates no cycle and no new unmet dependency | ADDRESSED | LOW | Chain 1, 3, 4, 5, 6, 7 with Task 2 feeding Task 5 (plan lines 101, 119, 145, 162, 178) |
| INV-008 | collection_boundaries | "Task 2 reuses the two-form helper" yields one test per row per form | UNADDRESSED | MEDIUM | `BLOCKED` is a dictionary keyed by row name (worktree tests line 57); same keys for both forms would replace rows silently; Task 2 acceptance holds no row count |
| INV-009 | collection_boundaries | After the split, the set of swapped rows "already refused today" is known | ADDRESSED | LOW | By reading guard lines 500-978 the set is exactly the timing rows |
| INV-010 | guard_conditions | A timing row of many words under 65,536 bytes times all the new code | UNADDRESSED | MEDIUM | The send-or-ask check runs only at or under 8,192 bytes (guard line 649); its own timing test (worker tests lines 81-87) is not re-run under the second name; the requirements ask for one timing row only |
| INV-011 | guard_conditions | The swapped timing rows are refused today "because of the leading push" | ADDRESSED | LOW | Over the limit the refusal is the size class (guard lines 947, 969), under it the push; exit code 2 either way |
| INV-012 | state_variables | "Refused today" and "allowed today" hold as read, with no run behind them | ADDRESSED | LOW | Plan lists traced against guard lines 584-678; the pattern name is reset per command at line 584 |
| INV-013 | sufficiency_challenge | The two blocking repairs alone leave no blocking defect in the plan | UNADDRESSED | MEDIUM | Gate enumeration: the path-form timing rows and the "four other" count are not shown to pass; falsified if the reviser copies 3,000 into the path form or keeps the path-form swap of the timing list |

## Summary

- **Total findings**: 13
- **ADDRESSED**: 6
- **UNADDRESSED**: 7
  - HIGH: 0
  - MEDIUM: 6
  - LOW: 1

Convergence gate: 0 HIGH-severity UNADDRESSED items, so convergence is not blocked. The 6 MEDIUM items are warnings and are carried into the refactoring plan as repair conditions.

Note: the agent's own status line counts "8 unaddressed (6 MEDIUM, 2 LOW)"; its entries show 7 unaddressed (6 MEDIUM, 1 LOW: INV-004). The table follows the entries.

## Full agent reply

| Status | Result |
|---|---|
| DONE | Probed all 6 categories by reading only (nothing run): 13 findings, 8 unaddressed (0 HIGH, 6 MEDIUM, 2 LOW) and 5 addressed. |
| NEXT | None for me. The merge step should carry INV-001, INV-002, INV-006, INV-009 and INV-011 into the repair text. |

Paths used below:
- Guard: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/launch-level-guard.sh`
- Worktree guard: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`
- Worker tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/hooks/test_launch_level_guard_worker.py`
- Launch guard tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/hooks/test_launch_level_guard.py`
- Worktree tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/hooks/test_require_orca_worktree_agent.py`
- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md`
- Technical reference: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`

## Category 3: count divergence

**ID: INV-001**
CATEGORY: count_divergence
ASSUMPTION: The example in the size repair (C-002), "3,000 repeats, 48,019 bytes", keeps a timing row under the limit "in each name form".
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The example holds for the bare name only: 19 + 16 x 3,000 = 48,019. Plan line 44 gives the helper a path form, `/opt/Orca/resources/bin/orca-ide` (32 bytes). `"/opt/Orca/resources/bin/orca-ide status "` is 40 bytes, so 3,000 repeats is 120,019 bytes, over the limit. The largest counts that fit are:

| Row shape | Bare `orca-ide` | Path form |
|---|---|---|
| name only | 7,279 | 1,985 |
| name `-x` | 5,459 | 1,819 |
| name `status` | 4,094 | 1,637 |
| name `worktree list` | 2,848 | 1,393 |

A reviser who copies the example into both forms rebuilds the C-002 defect for the path form.

**ID: INV-002**
CATEGORY: count_divergence
ASSUMPTION: The swapped timing rows can be brought under the limit while still coming from the swap helper of plan line 44.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The repeat counts are fixed inside the existing rows (worker tests lines 93-96: 12,000, 4,000, 5,000, 3,000). A name swap cannot change them. Swapped sizes are 108,019, 48,019, 80,019 and 69,019 bytes bare, and 396,019, 144,019, 200,019 and 141,019 in the path form. Only one of eight is under 65,536. So the C-002 repair forces new hand-sized rows, and the timing test must leave the helper's list in plan line 44. The consensus adopts Variant 2's wording for C-001 but never says this. Lowering the counts of the existing `orca` rows instead would weaken tests that exist today.

**ID: INV-003**
CATEGORY: count_divergence
ASSUMPTION: The limit is 65,536 bytes and "under 65,536" is the right side of it.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Guard line 537 reads `[ "${#cmd}" -gt 65536 ]`, so exactly 65,536 is still scanned and "under" is safe by one byte. What is counted is the decoded command text only (guard line 536). All test rows are plain ASCII, so characters equal bytes. I recomputed every byte figure in the debate (prefix `"git push origin x; "` is 19 bytes) and all hold. I did not read where the script sets its locale.

**ID: INV-004**
CATEGORY: count_divergence
ASSUMPTION: The stale-document finding (C-005) names every line of the technical reference that turns false after the fix: 84, 1494 and 1698.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Two more lines of the same file go stale. Line 2021 says running the printed `orca-ide` commands "would bypass both scripts". Line 2033 says no test "runs the guard or gate under `orca-ide`/`orca-dev`", which the plan's own Tasks 1 and 2 make false for `orca-ide`. The repair list of three is short by at least two. The grade stays Medium.

## Category 5: interaction effects

**ID: INV-005**
CATEGORY: interaction_effects
ASSUMPTION: Moving the timing rows into "refused today and stays refused" (C-001 repair) touches no other quoted number in the plan.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 138 (Task 4 acceptance) says the quoted-message send "and the four other 'stay refused' rows of Task 1" are still refused. That count matches the bullets at plan lines 55-58 today. Line 58 is already two commands, so the count is loose even now. If the reviser adds the timing rows to that list, "four other" is wrong in an acceptance line. The repair must either keep the timing rows in their own group or fix line 138.

**ID: INV-006**
CATEGORY: interaction_effects
ASSUMPTION: The path-form repair (C-003) cannot create rows that are already refused today, so it does not rebuild the fail-first defect inside Task 2.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The worktree guard refuses only when the last path part is `orca` or starts with `$` (worktree guard line 145, with `base` at line 86). I walked all 26 swappable rows of `BLOCKED` (worktree tests lines 58-93). In both forms the command word becomes `orca-ide`, so each is allowed today and refused after Task 5. The four `$` rows (lines 95-98) are excluded by plan line 82. The new `!isorca[o]` clause is reached only after an empty `()` (worktree guard line 234), which no `BLOCKED` row has. The worktree guard has no size limit, so C-003 does not meet C-002.

**ID: INV-007**
CATEGORY: interaction_effects
ASSUMPTION: Adding Task 5 to Task 6's dependencies (C-004) creates no cycle and no new unmet test dependency.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The chain becomes 1, 3, 4, 5, 6, 7 with Task 2 feeding Task 5 (plan lines 101, 119, 145, 162, 178). I checked the reverse risk, that the Task 4 or Task 5 test runs need Task 6's constant. They do not: the only test that copies the real guard and checks it against the claim constant is in `tests/skills/test_issue_orca_worktree.py` (line 2487), which only Task 6 runs (plan lines 137, 156, 170). The worker tests import only the script path from that file (worker tests lines 448, 480) and call its `pending` command.

## Category 4: collection boundaries

**ID: INV-008**
CATEGORY: collection_boundaries
ASSUMPTION: "Task 2 reuses Task 1's two-form helper over the swappable rows" yields one test per row per form.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `BLOCKED` is a dictionary keyed by row name (worktree tests line 57) and the tests take ids from the keys (line 128). Plan line 82 asks for "a second pair of dictionaries". If both forms go into one dictionary under the same keys, the second form silently replaces the first. Task 2's acceptance lines (plan lines 94-96) hold no row count, so the loss would not show. The repair should require distinct keys per form or a count.

**ID: INV-009**
CATEGORY: collection_boundaries
ASSUMPTION: After the C-001 split, the set of swapped rows that are "already refused today" is known.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: By reading, that set is exactly the timing rows. The only reasons the guard refuses that do not depend on the `orca` word are:
- size (guard line 537);
- a line continuation inside a word (line 544);
- tamper text (lines 563, 583, 593-594, 919-939);
- the words `ccsession*`, `tmux`, `screen`, `xdotool`, `ydotool` (line 599);
- a `claude` word with a launch flag (line 638);
- the git and gh rules (lines 683-886).

None of the swapped rows of the two other worker lists (worker tests lines 113-186 and 286-305) or of the `orca` rows in the launch guard tests (lines 3276-3303, 3699-3700, 4609) carries any of these. Limits: I did not read guard lines 1-499, and nothing was run. Rows with no literal `orca` word (`"ccsession-orca 'x'"` at launch guard tests line 3292, `"or\\\nca ..."` at lines 1833 and 4594) swap to themselves. Plan line 44 already limits the swap to rows that start a call of `orca`.

## Category 2: guard conditions

**ID: INV-010**
CATEGORY: guard_conditions
ASSUMPTION: A timing row of many `orca-ide status` words under 65,536 bytes times all the new code.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: A second size limit exists. The send-or-ask check runs only when the command is at most 8,192 bytes (guard line 649). That check is where Task 4 changes the pattern text (plan lines 128-129, guard lines 628 and 645). Its own timing test, `test_the_address_check_ends_well_inside_the_hook_time_limit` (worker tests lines 81-87, 7,824 bytes), is not among the three lists plan line 44 re-runs. A swap would fit: 7,828 bytes bare, 7,852 in the path form. The requirements ask for one timing row only (source line 77), so this is a coverage weakness, not a missing deliverable.

**ID: INV-011**
CATEGORY: guard_conditions
ASSUMPTION: The swapped timing rows are refused today "because of the leading push" (diff analysis, shared assumptions table).
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: For rows over the limit the refusal is the size class, which is taken first (guard lines 947 and 969). For rows under it, it is the push (lines 853, 954). The exit code is 2 either way and the test asserts only that (worker tests line 106), so the C-001 conclusion stands. The stated reason is imprecise for the over-size rows.

## Category 1: state variables

**ID: INV-012**
CATEGORY: state_variables
ASSUMPTION: "Refused today" and "allowed today" hold as read, with no run behind them.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Both advocates state that nothing was run (round 1 "Not checked" lines; both round 2 files). I traced the plan's fixed lists against guard lines 584-678 and found none wrong: the stay-refused rows at plan lines 54-58 are refused today (the pattern at line 645 demands `orca` at the start), and the stay-allowed rows at lines 62-66 are allowed before and after. The pattern name is reset for every command at guard line 584, so no state leaks between test rows. Each test binds its own temporary folder (worker tests line 42).

## Category 6: sufficiency challenge

**ID: INV-013**
CATEGORY: sufficiency_challenge
ASSUMPTION: The two blocking repairs alone leave no blocking defect in the plan.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Gate-by-gate enumeration, from reading:

| Gate | Shown to pass? | Basis |
|---|---|---|
| New bare timing row reaches the word loop | Yes | 48,019 bytes is under guard line 537; the loop starts at line 587 |
| It stays inside 3 seconds after Task 4 | Yes, by size | 6,000 words against 10,000 in the existing row at worker tests line 95; the inner loop stops at the second verb word (guard lines 606-622) |
| It passes before Task 4 | Yes | Refused by the push; it belongs in "pass before and after" |
| Swapped timing rows are under the limit in both forms | No | INV-001 and INV-002: no count is given for the path form, and helper-swapped rows cannot be resized |
| Task 1 fail-first line (plan line 72) can be met after the split | Yes, if the timing test leaves the helper's list | INV-009 |
| Task 4 "four other" count (plan line 138) stays true | Not shown | INV-005 |
| Task 2 fail-first line (plan line 95) holds with path rows | Yes | INV-006 |
| Task 2 actually runs both forms | Not shown | INV-008 |

Falsifying condition: the reviser applies the size rule with the consensus's own example (3,000) to the path form, or leaves the path-form swap of the timing list in place. Then every path-form timing row is still over 65,536 bytes and still times nothing, which is C-002 again. The consensus states the rule ("each name form") but gives no path-form count and does not say the timing list must leave the helper. A second condition both advocates left open: whether this review flow repairs Medium findings before implementation (round 2, both "Not checked" lines). If it does not, the path rows of C-003 are never written.

Not checked: nothing was run; guard lines 1-499, the draft patch `/home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/issues/1853/task1-1816-tests.patch` and the probe scripts were not opened. Risk to know: INV-009 (only the timing rows are refused today) rests on reading guard lines 500-978 alone.
