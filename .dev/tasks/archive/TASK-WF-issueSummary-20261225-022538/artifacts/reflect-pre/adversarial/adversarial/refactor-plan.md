# Refactoring Plan: Merge into Base (Variant 2)

## Overview
- Base: Variant 2 (haiku:qa), `variant-2-original.md`
- Incorporating strengths from: Variant 1 (sonnet:analyzer) and the invariant probe (`invariant-probe.md`)
- Planned changes: 6
- Risk level: Medium (the base's findings are replaced by the merged set)
- Result: one merged verdict card on the plan. Verdict FAIL, 13 findings, 5 of them blocking.

Words used here: "plan" is `TASK-WF-issueSummary-20261225-022538.md`; a "Run" is Orca's record that groups a project's workers; `run-use` is the command that binds a session to a Run; "worker rules" is `src/superclaude/core/WORKER-CONTRACT.md`.

**What counts as blocking.** A finding blocks only when correcting it would change a required behaviour, an acceptance check or a named outcome of the plan, when a required deliverable is missing in substance, or when following the text would break a safety boundary.

**What the severities mean here.** MAJOR is a defect of substance. MINOR is a small gap or a wording fault; a MINOR finding never blocks. No finding reaches CRITICAL.

### Required shape of the merged card

The merge executor produces these parts in this order, and nothing after the last one:

1. Title, header block and verdict (from the base, Change 1).
2. `## Why the blocking findings block, and what to change` (Changes 2 and 3).
3. `## Repairs for the non-blocking findings` (Change 3).
4. `## Checked and found consistent` (Change 4).
5. `## Scope and limits` (Change 5).
6. `## Merged findings`, the last section of the card, holding only the table of Change 6.

Provenance comments are added as Section 6 of the artifact templates asks. The old `findings-v2` blocks, the self-report lines and the calibration blocks of both cards are not copied, so no reader or program finds two competing sets of findings.

## Planned Changes

### Change 1: New verdict and header (base, updated)
- **Source**: Variant 2, lines 6 to 13; count from Change 6
- **Target**: Base, header block (replace)
- **Rationale**: S-003, 94%: an explicit verdict is clearer. The count of two blockers no longer holds.
- **Integration point**: Keep the title and the "Pre-execution plan review; no implementation diff supplied" scope line. Name both reviewers (analyzer and qa). Set the verdict to "FAIL: 13 findings, 5 blocking (M1 to M5), 8 not blocking (M6 to M13)". State the debate result in one line: agreement 0.80 of a 0.80 threshold, status BLOCKED_BY_INVARIANTS because of INV-001, which is M5 here. Include the definition of blocking and the severity meanings from the Overview above.
- **Risk**: Low: header text only

### Change 2: Replace the Deviations table with the merged blocking findings
- **Source**: Variant 2 rows 1 and 2; Variant 1 F1 and F4; INV-001, INV-004, INV-009, INV-010
- **Target**: Base, section "Deviations" (restructure, renamed as in the shape above)
- **Rationale**: X-001 (97%), X-002 (98%), U-001 (96%), U-004 (80%); INV-001 was read and confirmed in the files.
- **Integration point**: One short entry for each blocking finding, with why it blocks and what to change. Use this content:

| Merged id | Which condition makes it block | Repair the plan needs |
|---|---|---|
| M1 | An acceptance check: plan line 114 requires a false statement in the guide | In plan lines 111 and 114, take `watch` out of the placeholder list and keep the seven files of plan line 20. Let the paragraph say which steps are built. Do not claim that the coordinator is complete. |
| M2 | A required behaviour and an acceptance check: rebinding after every restart or resume | In plan lines 54 and 65, say that after every restart or resume the session runs `run-use` on the project's existing Run, also when `run-current` still shows it bound. In lines 58 and 59, add a check and a negative test that fail when only the resume condition is removed. No live restart test is needed. |
| M3 | An acceptance check that cannot pass: `make verify-sync` (plan line 101) | Add one step to Task 4 that removes the generated `.claude/skills/sc-coordinator-protocol/templates/entry.md`, and name it as the one exception to "not edited by hand" in plan line 25. Do not rewrite the sync command. See M13 before the deletion is admitted. |
| M4 | An acceptance check: plan line 79 passes while a clause the owner asked for is gone | In plan lines 74 and 79, require the test to pin both clauses (the screen read after every typed send, and the proxy check after a refused connection). Each pinned phrase must occur only in the new bullet, and the test must show that removing either clause alone fails. |
| M5 | A required behaviour: the Run step must run before the later steps | Add to Task 2 the edit of both "go to Wave 1" sentences (`SKILL.md:48` and `refs/orca-guide.md:13` in the coordinator skill) so that they send the session to the Run rule step first and then to Wave 1. Add an acceptance check with a negative test that fails when either sentence skips the step. |

- **Risk**: Medium: it replaces the base's main table

### Change 3: Add the non-blocking findings and a remedy for each
- **Source**: Variant 1 F2, F3 and F5; INV-002, INV-003, INV-005, INV-008, INV-011
- **Target**: Base, new section after Change 2 (insert)
- **Rationale**: X-003 (92%): these gaps defeat the base's blanket pass. C-007 (92%): a finding should come with its repair.
- **Integration point**: Use this content:

| Merged id | Repair |
|---|---|
| M6 | Say in the step that it is repeated on every restart or resume, and not only after the first Wave 0. Do it in the same edit as M2. |
| M7 | Let Task 5 correct guide lines 48 and 555. Line 555 quotes the command file, so correct `src/superclaude/commands/coordinator.md` line 16 in the same change; Task 4 already edits that line. |
| M8 | Say that the Run id field is left out of this plan. Do not give "read from Orca" as the reason it is not printed. No field has to be added. |
| M9 | Name the source of the port in the bullet: a worker started through ccsession has it in its `ANTHROPIC_BASE_URL`. Say what to do when a worker has no local proxy. |
| M10 | Always run both `run-current` and `run-list` before a worker start. Do it in the same edit as M2. |
| M11 | Put the new bullet after the relayed-Ruling bullet (line 203), or change the two references in lines 198 and 200 to name the rule and not its position. |
| M12 | Say what the order check does when a verb does not occur in `SKILL.md`, and make a missing `worker-start` or `task-create` fail with an AssertionError. |
| M13 | Note in Task 4 that the coordinator may have to ask the person before the template deletion is admitted. |

- **Risk**: Low: additive

### Change 4: Bring in Variant 1's named checks, with one corrected
- **Source**: Variant 1, "Checked and found consistent", lines 24 to 28
- **Target**: Base, section "Adherence summary" (replace, renamed)
- **Rationale**: S-004 (93%), U-010 (85%): named checks can be tested again, while the base's total of 27 was withdrawn by its own advocate in Round 2.
- **Integration point**: Keep the four bullets and make three corrections. In the first, "every spec item is covered by some task" means that each of the 27 ids stands on a `Covers:` line; it does not mean that every item is planned without a fault. The third, on the template, must say that the source file count and the listed test edits match, but that the generated copy was missed (M3). The bullets rest on reading and not on a test run.
- **Risk**: Low

### Change 5: Merge scope readings and limits
- **Source**: Variant 2 lines 28, 29, 33 and 34; Variant 1 line 30; Round 1 and Round 2 limits
- **Target**: Base, section "Notes" (append, renamed)
- **Rationale**: C-006 (93%), U-011 (88%), A-001 (90%).
- **Integration point**: State these points:
  - The absence of a live restart test is not a finding, and done or dropped items are not to be rebuilt.
  - The statuses of the 27 items are the scope baseline; nobody tested them all.
  - No test, `make` target or live Orca check was run. Issue 786 on GitHub was not read.
  - The four deviation categories are not used, because nothing has been built yet. Read as a forecast, M2 would weaken an existing rule.
  - The four points the debate left open are C-002, C-003, C-004 and A-003. None changes a finding.
  - Whether a template counts as a "skill file" under the worker rules is open (M13). This card gives no permission to delete a file.
- **Risk**: Low

### Change 6: Add the closing table of merged findings
- **Source**: All surviving findings
- **Target**: Base, section "Findings block" (replace with `## Merged findings` as the last section)
- **Rationale**: One authoritative list for the steps that follow.
- **Integration point**: Copy the table below as it stands: 13 rows, same ids, same cells. The judge read every cited line range on 2026-12-25.
- **Risk**: Medium: later steps read this table

#### Table to copy under `## Merged findings`

| Merged id | Source | Severity | Blocking | Category | Claim | Citations |
|---|---|---|---|---|---|---|
| M1 | variant-1 F1 | MAJOR | true | contradiction | Task 5 requires the user guide to keep listing `watch` as a placeholder step, but that step is built. Passing the check ships a false statement. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:111-114`; `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:15-15`; `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:1-36`; `docs/user-guide/commands.md:559-559` |
| M2 | variant-2 F1, INV-009 | MAJOR | true | contradiction | Task 2 accepts plain reuse of a bound Run after a restart, while the worker rules require rebinding with `run-use` after every restart or resume. The planned text checks can pass without that rule. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-59`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:65-65`; `src/superclaude/core/WORKER-CONTRACT.md:106-106`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:74-74` |
| M3 | variant-2 F2, INV-010 | MAJOR | true | unpassable-check | Task 4 deletes the source report-entry template but not its generated copy. The sync command only copies, so the required `make verify-sync` check fails, and the plan forbids editing the copies by hand. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:25-25`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:92-101`; `Makefile:128-141`; `Makefile:196-207` |
| M4 | variant-1 F4, INV-004 | MAJOR | true | other | Task 3 accepts a test that pins only the new bullet's opening words, so the screen read or the proxy check could be deleted and the test would still pass. The file's own negative test blanks all phrases of a rule at once, so it proves nothing about one clause. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:74-79`; `tests/skills/test_worker_contract.py:565-574`; `tests/skills/test_worker_contract.py:1436-1447`; `tests/skills/test_worker_contract.py:1914-1921` |
| M5 | INV-001 | MAJOR | true | contradiction | Task 2 puts the Run rule step after Wave 0, but Wave 0 tells the session to go straight to Wave 1 in two places the plan does not edit. A session that follows the text skips the new step, and the planned checks still pass. | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:48-48`; `src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md:13-13`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-59` |
| M6 | INV-002 | MAJOR | false | other | The new step is tied to the end of Wave 0, which runs once, and the skill has no instruction for a resumed session. A resumed session is not told to repeat the step; only the worker rules still require the rebind. | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:40-40`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-54`; `src/superclaude/core/WORKER-CONTRACT.md:106-106` |
| M7 | INV-005, variant-1 F1 | MAJOR | false | contradiction | Guide lines 48 and 555 say that only Wave 0 is built, while the skill says waves 0, 5 and 9 are. Task 5 forbids changing any other paragraph, so the guide would contradict itself after the plan. | `docs/user-guide/commands.md:48-48`; `docs/user-guide/commands.md:555-555`; `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:15-15`; `src/superclaude/commands/coordinator.md:16-16`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:111-115` |
| M8 | variant-1 F2 | MINOR | false | other | Task 2 replaces "the Run id field waits for issue 786" with "no Run id field is added, because the Run id is always read from Orca". That is a reason not to store the id, not a reason not to print it, and the source lists it as printed. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-54`; `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md:34-34`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:72-72`; `.dev/issues/716/accuracy-check.md:30-30` |
| M9 | variant-1 F3 | MINOR | false | other | Task 3 tells the coordinator to probe the worker's own proxy port but does not say where to find it. The launcher sets the address in the worker's `ANTHROPIC_BASE_URL`; whether a coordinator can read it from a live worker was not tested. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:74-74`; `src/superclaude/skills/ccsession-tag/ccsession:1391-1395` |
| M10 | variant-1 F5, INV-006 | MINOR | false | contradiction | Task 2 runs `run-list` only when no Run is bound, while the worker rules say to run both `run-current` and `run-list` before any worker start. When a Run is bound, the Run that gets used is the same. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-54`; `src/superclaude/core/WORKER-CONTRACT.md:105-105` |
| M11 | INV-003 | MINOR | false | other | Task 3 inserts the new bullet directly after `Input veto`. Two existing bullets point to "the bullet after Input veto" and mean the relayed-Ruling rule, so both references would point at the wrong rule. | `src/superclaude/core/WORKER-CONTRACT.md:198-203`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:74-77` |
| M12 | INV-008 | MINOR | false | other | The planned order check needs the first occurrence of `worker-start`, `task-create` and `dispatch` in `SKILL.md`, but only `worker-start` occurs there today and the plan adds no text with `dispatch`. The plan does not say what the check does when a verb is absent. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:58-58`; `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:61-61`; `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:79-79` |
| M13 | INV-011 | MINOR | false | other | The worker rules make a coordinator ask the person before it admits a change that deletes a skill file the issue text does not name. Task 4 deletes a template of the skill and does not mention this possible hold; whether a template counts is not settled. | `src/superclaude/core/WORKER-CONTRACT.md:446-446`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:92-92`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:83-83` |

### Rulings on disputed severity and blocking

- **M4 blocks, against advocate 1's Round 2 view.** Advocate 1 said plan line 77 separately requires both clauses. That protects the text on the day it is written. The repair still has to change the acceptance check in line 79, which is one of the blocking conditions, and `src/superclaude/agents/reflect-reviewer.md:122` names a check that passes while a stated behaviour is absent as blocking. The files make it worse: line 79 lets the builder use the file's own negative-test pattern, and that test blanks every phrase of the rule at once. Advocate 1's downgrade to MINOR is therefore not followed.
- **M2 and M3 are MAJOR and blocking.** The base's table calls them HIGH and MEDIUM, but those are labels; its findings block has both as MAJOR and blocking, and advocate 1 accepted both.
- **M8 is lowered from MAJOR to MINOR and does not block.** Correcting the sentence changes the reason only. The field stays out, the test that pins this stays unchanged (plan line 61), and the accuracy check records the smaller block as done. Advocate 1 called blocking "arguable" because the reviewer rules also block an unsupported reason. The definition used for this merge has no such clause.
- **M9 is lowered from MAJOR to MINOR.** Advocate 1 conceded this in Round 1, and advocate 2 asked only for a short reference.
- **M10 stays MINOR and does not block.** INV-006 asks for the blocking test to be applied to it. Applied: the literal rule is not followed, but with a Run bound the rule's own outcome is to reuse that Run whatever `run-list` prints. Both advocates held it to be a minor mismatch. It must still be fixed together with M2.
- **M6 and M7 are MAJOR but do not block.** For M6, the worker rules still impose the duty from another file, and the repair of M2 covers it. For M7, no plan check requires the two old sentences; M1 blocks because a check does require the false one.
- **M5 is MAJOR and blocking.** Its probe grade is HIGH and the files confirm it.
- **The number of blockers is five.** This settles INV-007: the three both advocates accept, plus M4 and M5.

## Changes NOT Being Made (with rationale)

| Diff Point | Approach not taken | Rationale |
|------------|-------------------|---------------------------|
| U-006 (Variant 1 F6) | Report a contradiction in Task 1's rows for the dropped items C14, C16 and C17 | Wrong. Plan line 92 only removes old mentions, so an item can be dropped and still name Task 4. Advocate 1 withdrew it in Round 1. |
| U-009 (Variant 2 F3) | Report the coverage table's missing question and "unmapped" hand-over option | True, but about the reviewer's brief and not the plan. Both advocates agreed in Round 2. Whoever keeps the coverage score can use it. |
| X-003 (Variant 2 line 26) | Keep "Fully adherent at plan-review level: 27" | Withdrawn by advocate 2. No new total replaces it, because nobody listed and rechecked the units. |
| X-002 (Variant 1 line 27) | Keep the template removal as fully consistent | Disproved by `Makefile:128-141` and `Makefile:196-207`; replaced by M3. |
| U-002 (Variant 1 line 18) | Keep the citation of `.dev/decisions/issue-716.jsonl` line 4 as the recorded ruling, and the words "will ever be added" | Both were conceded: the line is a flagged, unverified source, and the plan says only "is added". |
| C-002 | Use the four deviation categories for each finding | Unresolved. They are defined for completed work, and the brief asked for other categories. One forecast sentence is kept (Change 5). |
| C-003 | Keep the HIGH, MEDIUM, LOW column beside the severity | Unresolved. One scale and one flag are enough, and the merged table must have a single severity. |
| C-008 | Carry over the calibration scores | Each score came from the card alone, and the merged findings are not the ones that were scored. |
| A-003 | State that no owner answer can be needed | Unresolved. The plan edits need none, but the template deletion may be held (M13). |
| INV-006, INV-007 | Add them as findings | They are about how the review grades and counts, not about the plan. The rulings above answer them. |

**HIGH UNADDRESSED probe rows that could not be verified:** none. INV-001, the only one, was verified and is M5.

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | The verdict line and the table give different counts | Recount from the table: 13 findings, 5 blocking |
| 2 | Medium | A blocker loses its reason or its repair | Copy the entry again from Change 2 |
| 3 | Low | A non-blocking finding has no repair | Copy the entry again from Change 3 |
| 4 | Low | The withdrawn total or the wrong template bullet returns | Remove the line; M3 stands |
| 5 | Low | A limit is lost and the card claims too much | Copy the points again from Change 5 |
| 6 | Medium | Later steps read wrong grades or ids | Copy the table again; it must be the last section |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-25T03:14:35Z
