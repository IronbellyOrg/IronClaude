# Round 1: advocate for Variant 2 (qa, haiku card)

## 1. Steelman of Variant 1 (analyzer, sonnet card)
V1's strongest point is C-001, and I verified it myself. `tests/cli/test_install_hooks.py:89-108` hard-codes a fake scripts folder of 18 names ending at `run-ledger-record.sh`. It has no `worker-stop-guard.sh`. `src/superclaude/cli/install_hooks.py:269-282` loops over the real `_FRESHNESS_SCRIPTS` and appends "source missing" to `failed` when the file is absent. Line 247 then sets `overall = success_settings and not failed`, so the install returns False. Many tests that use `fake_source_hooks` assert `ok` (for example lines 156, 177, 212, 254, 413, 491, 559-568, 618, 646, 682). Task 3 (plan line 78) says these keep passing "without edit" and names `test_case_3_unrelated_events_preserved`. Task 6 (plan line 119) says no existing test is edited. Both statements are false as written, and the plan hands the executor a red suite.
V1 also separates real defects from form, grading C-006 Medium, C-007 Medium and C-008 Note, and it lists what it checked (line numbers, Makefile order, the mirror). That is careful calibration.

## 2. Variant 2 strengths
- It reads the plan against itself and finds internal contradictions that need no code lookup: C-003 and C-004.
- It tests the plan against the source wording (C-002), which V1 never grades as a defect.
- Its "Checked, no defect" list is honest: Task 4 mutations, Task 7 exit checks and the exclusions.
- It gives a concrete fix for each finding.
- It is weaker on code-grounded checks. It never opened the installer or the fixture, which is exactly where its blind spot (C-001) lies.

## 3. Critique of Variant 1 (plan lines Read)
- V1 never reads plan lines 41, 51, 59 against each other. Plan line 41 says "the same" `$HOME/.claude/state does not exist` for a mode-file-`off` case, and a mode file lives under that folder. Plan line 51 logs an environment value (`env_session_id`) while line 23 and line 59 forbid every environment value. V1 passed over both.
- V1 grades C-006 Medium. Plan line 94 gives an observable clause: both tests assert on the absence of `decisions.jsonl` and `.claude/state`. Line 89 also reuses the `_faulty_copy` technique. A throwaway-copy mutation is an executor action, not a delivered file, so it is a verification step, not a defect.
- V1's C-007 is built on a brief's T1 card that I cannot re-read from the plan. The plan states a baseline (line 131), and V1 has not shown it false.
- V1 treats C-002 as a Note because "it is stated". That is only partly right (see C-002 below).

## 4. Grades I hold
| ID | Grade | Evidence | Conf |
|---|---|---|---|
| C-001 | Concede: V1 right, Blocking (Decision) | The code path above. Plan acceptance lines 77 and 131 ("tests/cli passes") cannot be met without a fixture edit, and line 78 and line 119 claim "no edit". Decision-class under the rule. | 0.92 |
| C-002 | Medium (I lower V2's Blocking) | Design row W1 (`design-report.md:247`) says "It cannot block" and lists the facts to record. It does not require would-block rows. `would-block` appears only at design lines 139 and 174, in the later packages. Plan line 24 discloses the difference and offers it for the owner to reject. The source wording ("logs would-block decisions") is the coordinator's, and the row it cites does not carry it. Real tension, but disclosed and not named in the exit check. | 0.6 |
| C-003 | Blocking (Decision) | Plan line 41 gives acceptance "`$HOME/.claude/state` does not exist afterwards. The same for ... a mode file holding `off`". Task 4 line 94 limits the `.claude/state` absence to the no-handle case, but Task 1 line 41 as written cannot be met when setup creates `state/worker-stop/mode`. The rule says an acceptance line that cannot be met as written is Decision-class. Counterpoint: "the same" may mean "writes nothing" and line 94 shows intent, so a cheap fix exists. | 0.6 |
| C-004 | Blocking (Decision) | Plan line 51 has `env_session_id` carry the `CLAUDE_CODE_SESSION_ID` value. Line 23 says "never their values". Line 59 says "no environment variable value appears anywhere in the log". With the variable set, line 59 as written fails. The concrete marker tests (line 101) would still pass because they use other variables, which softens the practical effect. | 0.6 |
| C-005 | Note (I drop V2's Blocking) | Plan line 101 names "every field", and line 51 defines the fields. Task 5 depends on Task 4 (line 99), which depends on Task 2 (line 85). The plan is read as one file. No source deliverable is absent. The claim that a reviewer sees only Task 5 is V2's assumption. | 0.7 |
| C-006 | Note (V2's "no defect" is close; V1's Medium is too high) | Plan line 94 clause is observable and the mutation is an executor check. If forced, Medium is the ceiling. | 0.6 |
| C-007 | Medium (concede V1) | Plan line 131 asserts "the same folders passed before the change" with no baseline run recorded. I cannot confirm V1's source for the narrow baseline. The acceptance mixes an unverified claim with a required pass. Nothing named rests on the claim itself. | 0.55 |
| C-008 | Note (concede V1) | Plan line 55 uses `stat -c %s`. GNU-only is acceptable on Linux, and a failed read only skips rotation. | 0.8 |

## Net position
Concede C-001 fully (it is the single finding that changes whether the plan can be executed green). Hold C-003 and C-004 as Blocking on the "cannot be met as written" rule, with moderate confidence. Lower C-002 to Medium and C-005 to Note.
