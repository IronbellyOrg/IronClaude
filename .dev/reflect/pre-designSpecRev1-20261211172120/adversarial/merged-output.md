<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (reviewer 2, qa) -->
<!-- Merge date: 2026-12-11T17:58:27Z -->
<!-- Plan executed: adversarial/refactor-plan.md (12 planned changes); grades: adversarial/adjudication.md -->

<!-- Source: Base V2 header (V2:1-5), modified per the plan's target layout item 1; V1 header (V1:1-5) kept as information -->
persona: merged (base reviewer 2, qa; reviewer 1, analyzer, incorporated)
lens: reflect-pre
plan: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md
design: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md
reviewer_2_model_class: haiku
reviewer_2_model: claude-haiku-5-5
reviewer_2_model_observed: unknown (the reviewer reported itself as "ChatGPT by OpenAI; exact model identifier unavailable"; the haiku alias resolves to claude-gw-tier2[1m] in this environment)
reviewer_2_id: t5b-1
reviewer_1_model_class: sonnet
reviewer_1_model: claude-sonnet-5-5
reviewer_1_model_observed: claude-gw-tier1b (the reviewer's own report; the sonnet alias resolves to claude-gw-tier1b[1m] in this environment)
reviewer_1_id: t5a-1

# Reflect Reviewer: Merged Findings (pre-execution review, issue 1209 regenerated plan)

<!-- Source: Base V2 (V2:15-18), modified per Change 1: repo-relative paths; key extended to the six short names of the plan -->
Short names used below. Every path is relative to the repository root.

- **PLAN** = `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md`
- **SOURCE** = `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md` (the design, with its section 13 corrections)
- **WTEST** = `tests/skills/test_worker_contract.py`
- **QTEST** = `tests/commands/test_closeout_command.py`
- **CTEST** = `tests/skills/test_closeout_protocol.py`
- **COMMAND** = `src/superclaude/commands/closeout.md`
- **V1** = `.dev/reflect/pre-designSpecRev1-20261211172120/adversarial/adversarial/variant-1-original.md` (reviewer 1's card)
- **V2** = `.dev/reflect/pre-designSpecRev1-20261211172120/adversarial/adversarial/variant-2-original.md` (reviewer 2's card)

The adjudication, debate, probe and diff files named below (`adjudication.md`, `debate-transcript.md`, `invariant-probe.md`, `diff-analysis.md`, `base-selection.md`) are in `.dev/reflect/pre-designSpecRev1-20261211172120/adversarial/adversarial/`.

<!-- Source: Base V2 (V2:9-13), modified per Change 2: counts and grades follow adjudication.md:7, 14, 23 and 27-29 -->
**Reviewer personas**: qa (reviewer 2, base) and analyzer (reviewer 1)
**Diff scope**: Pre-execution review of the supplied 14-task plan against its design; no commit range supplied
**Total findings**: 14 (2 blocking, 4 Medium, 8 notes)
**Verdict**: **FAIL: two blocking findings (M-1, M-2), four Medium (M-3 to M-6), eight notes (N-1 to N-8).**

Grades follow the adjudication's rule (adjudication.md:3): BLOCKING only when correcting the text would change a named task, acceptance check, decision or quoted number the plan rests on (Decision), or a required deliverable, step or behaviour is absent in substance (Missing); a real defect that nothing named rests on is Medium; a defect of form only is a note.

## Analysis

<!-- Source: Base V2, F2 (V2:34-48), regraded per adjudication.md M-1 (adjudication.md:11); evidence and repair scope added from INV-001 and INV-003 (invariant-probe.md:9, 11); merged per Change 3 -->
### M-1 (blocking, Decision): The new O9 limit makes the existing deletion test fail for the wrong reason

PLAN:196-201 requires Task 12 to pin the literal `` `/sc:closeout` itself ends `` as a new limit of the O9 row, while retaining the existing key phrase, which starts with "ends": `ends the finished worker's terminal by Orca's release operation` (WTEST:4588). The new O9 text in the design reads "`/sc:closeout` itself ends the finished worker's terminal by Orca's release operation" (SOURCE:310).

The real test deletes each limit using `text.replace(limit, "")`, then requires an assertion whose message matches "O9 limit" (`test_deleting_one_limit_fails_only_its_order`, WTEST:4641-4647). Deleting the proposed limit also deletes "ends", which is part of the retained key phrase. `_check_standing_orders` tests the key phrase first (WTEST:4617-4618) and the limits second (WTEST:4619-4620).

The resulting assertion is therefore "O9 key phrase", not "O9 limit". The deletion test fails because the expected message does not match. Consequently, Task 12's whole-file acceptance check cannot pass with the exact pin and unchanged deletion mechanism the plan prescribes.

The design prescribes the same overlapping pin (SOURCE:310, 312, 440), and the plan follows Correction 4 exactly. This is therefore a plan and design reconciliation, not plan drift: the prescribed choice breaks a named acceptance check.

**Repair** (adjudication.md:11, with the scope that INV-003 adds), applied on a copy of the plan:

- (a) In Task 12, pin the limit as `` `/sc:closeout` itself `` (without "ends"). Keep the second limit `releases only a terminal that closeout kept, before a hand-back round`, and drop the words "key phrase" for the new pin.
- (b) In the copy's source.md, change Correction 4 (SOURCE:440) and section 8 (SOURCE:312) to the shortened pin. Otherwise section 13, which wins per PLAN:20, overrules the plan (INV-003, invariant-probe.md:11).
- (c) INV-001 (invariant-probe.md:9) confirms that the repaired limit leaves the key phrase "ends the finished worker's terminal by Orca's release operation" whole, and that no other `` `/sc:closeout` itself `` occurs in `src/`, `tests/` or `docs/`.

<!-- Source: Base V2, F3 (V2:50-58), regraded per adjudication.md M-2 (adjudication.md:12); sole-gate evidence from debate-transcript.md:57; repair scope from INV-003, INV-004 and INV-005 (invariant-probe.md:11-13); merged per Change 4 -->
### M-2 (blocking, Missing): The new no-value option conflicts with the unchanged STOP rule

PLAN:98 adds `--handback-clear` as an option taking no value, as SOURCE:274 requires. However, Task 5's list of command edits omits the existing STOP rule, which says to stop for "a flag with no value" (COMMAND:41, within the rule at COMMAND:39-41) and applies before Activation. The pin for that rule is at QTEST:91-104, which looks for the substring "a flag with no value" (QTEST:100). Task 5 adds the option `--handback-clear` "(no value)" (PLAN:98; SOURCE:274) and never touches line 41.

The command is closeout's only argument gate: the skill's Wave 0 says "Read the arguments the command validated" (`src/superclaude/skills/sc-closeout-protocol/SKILL.md:60`), and its error table says "The command STOPs with usage before Activation" (`src/superclaude/skills/sc-closeout-protocol/SKILL.md:77`). Following the resulting command text literally therefore refuses the only invocation that can release a terminal (REQ-1209001) before Activation. The rule must distinguish an option that requires a value from a deliberately value-less option.

**Repair** (adjudication.md:12, with the scope that INV-003, INV-004 and INV-005 add), applied on a copy of the plan:

- (a) In Task 5's FIRST paragraph, BEFORE the `cp -p` copy step (INV-005, PLAN:98-100), edit COMMAND line 41 in place to "a flag with no value, except `--handback-clear`, which takes none". This keeps the substring "a flag with no value". It adds no line, so the 100-line budget holds (INV-004, invariant-probe.md:12).
- (b) Add one acceptance bullet to Task 5 for the edit.
- (c) In Task 11, add one assertion that the STOP-rules text names `--handback-clear`, and keep the test at QTEST:100 passing.
- (d) Add a correction to the copy's source.md section 13 for the STOP-rule edit. Section 6 (SOURCE:277) and section 9.2 never mention it (INV-003, invariant-probe.md:11).

If the edit lands after the `cp -p` step, Task 11's byte-copy test (QTEST:166-168) fails (INV-005, invariant-probe.md:13).

<!-- Source: V1, F1 (V1:32), merged per Change 5; grade and executor evidence from adjudication.md:18 and debate-transcript.md:56, 71 -->
### M-3 (Medium): Task 10's dependency list omits Task 7

Task 10's "Depends on: Task 9, Task 3, Task 5" (PLAN:165) omits Task 7. Task 7 writes the never-as-worker clause (PLAN:126) that Task 10 pins (PLAN:169).

The executor runs tasks in source order (`src/superclaude/skills/sc-implement-protocol/SKILL.md:97, 115`), so Task 7 runs before Task 10 and no check fails today. The defect is in the dependency description: the plan states a dependency list that does not match the text Task 10 relies on.

<!-- Source: V1, F3 (V1:34), merged per Change 6; grade from adjudication.md:19 and debate-transcript.md:59, 72 -->
### M-4 (Medium, conditional): Task 12's classification scope is narrower than the scan

PLAN:196 lists only the `gh pr` or `gh api` lines Task 2 adds to `settle.sh`. `AUDIT_ROOTS` and `WRITE_VERB_RE` (WTEST:2815-2826) scan every file under the skills, commands and agents roots, Markdown included. Tasks 3 to 5 may name such a command with `--repo` (PLAN:70), and an unlisted hit would fail Task 12's full-file acceptance. The finding is conditional: no such line exists today.

<!-- Source: Base V2, F1 (V2:22-32), regraded and cause narrowed per adjudication.md:20 and debate-transcript.md:58, 73; merged per Change 7 -->
### M-5 (Medium): The plan does not name a run after every edit group

SOURCE:333 says "Run after every edit group" for the three test files. The three-file command appears only at Task 13 (PLAN:219). Tasks 8 to 12 name single-file runs (PLAN:145, 161, 175, 186, 199), and Tasks 4 to 7 name no run.

Correction 2 (SOURCE:436) moves the forced test edits to the first test task and accepts the interim failures, so the defect is the missing runs, not an impossible check. The coverage matrix credits SOURCE:333 to the final check at Task 13, which loses the required frequency.

<!-- Source: invariant-probe.md INV-006 (invariant-probe.md:14), merged per Change 8; grade from adjudication.md:21 -->
### M-6 (Medium): The design document still describes the old command

`docs/designs/sc-closeout.md` still shows four stale lines:

- 144, the old command line;
- 153, "Used only to find the worker's task" for `--dispatch`;
- 155, "The two optional flags";
- 157, the STOP rule "a flag with no value" with no exception.

Task 13 edits only lines 70, 366, 492 and 577 of that document (PLAN:211), and forbids other edits (PLAN:216). No test reads the document.

<!-- Source: V1, "What traces cleanly" (V1:11-25), merged per Change 11; V1:14 qualified per base-selection.md "Strengths to Incorporate" item 4 -->
### What traces cleanly

Reviewer 1 traced DD-1 to DD-13, gates 0 to 13, the section 13 corrections and REQ-1209001 to 005 to the tasks that carry them, and checked the plan's pass claims against the real test files and sources. Apart from M-1 to M-6 and N-1 to N-8, the following holds.

- **Gates and tokens.** Gates 0 to 13 map to Tasks 1 and 2 (code), Task 8 (gates 0 to 9) and Task 9 (gates 10 to 13). The 19 printed `kept` tokens, `not_reached`, `no_dispatch`, `released`, `already_released` and the three `failed` tokens each have a Task 3 reference row and a Task 8 or 9 test.
- **Correction 6.** A missing `dispatch=` value gives `dispatch_not_completed`. It is in Task 2 and in Task 8 as a named test.
- **Pinned wording, qualified.** The new O9 text keeps all six existing pinned phrases of WTEST:4585-4596, but the new limit `` `/sc:closeout` itself ends `` breaks the deletion test (see M-1). The Terminal settlement edits keep pins WTEST:5477-5485, WTEST:5496-5500 and the mutations at WTEST:5691-5708. The mapping sentence uses only hyphenated tokens inside the 13-token set, and `shared-handle` shares a sentence with `waiting-on-person`, as `_settlement_vocabulary_is_closed` (WTEST:6012-6027) requires.
- **Task 1 acceptance.** The existing source scan (CTEST:1433-1464) and `NEVER_IN_A_SCRIPT` (CTEST:4137-4165) fail only on `worker-release`, which Task 1 does not add. The `orca` line scans do not trip on the sketched helpers. The `worker-release` count is 0 after Task 1 and 1 after Task 2.
- **Task 8's three forced edits.** They are accurate. `test_settle_script_source_scan` bans `worker-release` (CTEST:1438), `NEVER_IN_A_SCRIPT` lists it (CTEST:4138), and the template test hard-codes the `task` key set (CTEST:3933).
- **`check`.** `cmd_check` (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:131-162`) reads only the first `ISSUE` and `TASK` lines. It builds its token list from first cells `issue|task|both|any` only (line 136). So `terminal` first-cell rows and a `TERMINAL` line are ignored, as DD-13 and Task 3 say.
- **Task 5 line budget.** The command is 98 lines now. One option row plus one Will bullet gives exactly 100. The Will Not line (COMMAND:75) and Orca scope line (COMMAND:81) match the lines to edit. M-2's repair adds no line, so the budget still holds.
- **Plugin mirror.** QTEST:151-168 compares the whole tree and the command byte for byte. Correction 1's `cp -p` approach fits it, provided the STOP-rule edit of M-2 lands before the copy.
- **Existing `check` tests.** `RELEASED_WORD` is "deployed" (CTEST:3711), so the new "released" wording is safe.
- **Other test files.** No test outside the three run files (WTEST, QTEST and CTEST) pins the edited contract paragraphs. Reviewer 1 grepped for the Closeout and Merge check phrases, "never-as-worker list for this duty" and the standing-order text.
- **PROVENANCE.** The old-rule grep in the closeout skill's `PROVENANCE.md` finds nothing. Task 13's PROVENANCE edit may be a no-op, which is harmless.

<!-- Source: Base V2, Deviations (V2:60-66), restructured per Change 11: one row per adjudicated id, grades from adjudication.md, source column added; V2's Drift and Regression labels removed (S-004, X-002) -->
## Findings table

| Id | Grade | Location | Defect | Evidence | Source |
|----|-------|----------|--------|----------|--------|
| M-1 | Blocking (Decision) | PLAN:196-201 | The new O9 limit `` `/sc:closeout` itself ends `` overlaps the retained key phrase, so the deletion test raises "O9 key phrase" and Task 12's whole-file acceptance cannot pass | WTEST:4588, 4617-4620, 4641-4647; SOURCE:310, 312, 440; adjudication.md:11 | V2 (F2); INV-001, INV-003 |
| M-2 | Blocking (Missing) | PLAN:98 | Task 5 adds the value-less `--handback-clear` but leaves the STOP rule "a flag with no value"; the command is the only argument gate, so the release invocation is refused before Activation | COMMAND:39-41; QTEST:91-104; `src/superclaude/skills/sc-closeout-protocol/SKILL.md:60, 77`; SOURCE:274-277; adjudication.md:12 | V2 (F3); INV-003, INV-004, INV-005 |
| M-3 | Medium | PLAN:165-169 | Task 10 pins the clause Task 7 writes, but its Depends on omits Task 7; no check fails under the source-order executor | PLAN:126; `src/superclaude/skills/sc-implement-protocol/SKILL.md:97, 115`; adjudication.md:18 | V1 (F1) |
| M-4 | Medium (conditional) | PLAN:196 | Task 12 classifies only the `gh pr` or `gh api` lines Task 2 adds to `settle.sh`, while the scan walks every file under three roots | WTEST:2815-2826; PLAN:70; adjudication.md:19 | V1 (F3) |
| M-5 | Medium | PLAN:219 | The design asks for a run after every edit group; Tasks 4 to 7 name no run | SOURCE:333, 436; PLAN:145, 161, 175, 186, 199, 219; adjudication.md:20 | V2 (F1), cause narrowed |
| M-6 | Medium | PLAN:211, 216 | `docs/designs/sc-closeout.md` still describes the old command and STOP rule; Task 13 does not edit those lines | `docs/designs/sc-closeout.md:144, 153, 155, 157`; adjudication.md:21 | invariant probe (INV-006) |
| N-1 | Note | PLAN:132 | Task 7's last acceptance bullet says line 459 "carries" the no-send rule, which it does not | SOURCE:329; adjudication.md:25 | V1 (F2) |
| N-2 | Note | PLAN:142 | Task 8 says terminal close "stay banned" in `NEVER_IN_A_SCRIPT`, which has no such entry | CTEST:4137-4151; adjudication.md:25 | V1 (F4) |
| N-3 | Note | PLAN:98, 104 | Task 5's acceptance does not check the Will bullet against the `SKILL.md` Will Do line | QTEST:131-140; adjudication.md:25 | V1 (F5) |
| N-4 | Note | PLAN:50 | Task 2 does not name `make_work`, `resolve_repo` or the source of gate 8's issue number | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:259`; SOURCE:126; adjudication.md:25 | V1 (F6) |
| N-5 | Note | `src/superclaude/skills/sc-closeout-protocol/SKILL.md:18` | The skill lists only `<PR>`, `--issue` and `--dispatch` as validated arguments | SOURCE:260; invariant-probe.md:15 | invariant probe (INV-007) |
| N-6 | Note | COMMAND:41 | The STOP rules do not cover a stray value after `--handback-clear` | PLAN:50, 98; invariant-probe.md:16 | invariant probe (INV-008) |
| N-7 | Note | PLAN:98 | Task 5 fixes neither the row position nor the end of the argument hint, which the tests compare in order | QTEST:55-61; invariant-probe.md:18 | invariant probe (INV-010) |
| N-8 | Note | reviewer 2's card, V2:64-66 against V2:87-89 | Reviewer 2's table labels differ from its block | diff-analysis.md:19, 40 | diff analysis (X-002, S-004) |

<!-- Source: Base V2, Adherence summary (V2:68-73), modified per Change 11: REQ count kept, counts follow adjudication.md:29, deviation-taxonomy counts removed -->
## Adherence summary

- Spec units audited: **5 parsed requirement IDs**, with their supporting design obligations and all 14 planned tasks reviewed.
- Findings by grade: **2 blocking** (M-1, M-2), **4 Medium** (M-3 to M-6), **8 notes** (N-1 to N-8).
- Requirement IDs carrying a finding (from the findings block refs): REQ-1209001 (M-2, N-4, N-5, N-6), REQ-1209003 (M-1, M-2, M-3, M-4, M-6, N-1, N-3, N-7) and REQ-1209004 (M-3, N-2). REQ-1209002 and the expressly deferred live-verification treatment of REQ-1209005 carry no finding.
- All five requirement IDs appear in the coverage matrix. That does not establish full adherence: the matrix's mapping of SOURCE:333 to the final check loses its required frequency (M-5).

## Notes

<!-- Source: V1, F2 (V1:33), merged per Change 9; grade from adjudication.md:25 -->
**N-1.** Task 7's last acceptance bullet says that leaving the Not-done result duty (line 459) unchanged "carries" the rule that no send targets a released terminal (PLAN:132). Line 459 holds no such rule, and the design says it does not edit that line (SOURCE:329). Task 14 carries the rule, so the bullet cannot check what it claims.

<!-- Source: V1, F4 (V1:35), merged per Change 9; grade from adjudication.md:25 -->
**N-2.** Task 8 says send and terminal close "stay banned everywhere" in `NEVER_IN_A_SCRIPT` (PLAN:142), but the tuple has no terminal-close entry today (CTEST:4137-4151), and nothing tells the implementer to add one.

<!-- Source: V1, F5 (V1:36), merged per Change 9; grade from adjudication.md:25 -->
**N-3.** Task 5 says only "add the one Will bullet" (PLAN:98), and its acceptance (PLAN:104) does not check that the bullet uses the same words as the `SKILL.md` Will Do line. The equality test (QTEST:131-140) catches a mismatch, but only at Task 11.

<!-- Source: V1, F6 (V1:37), merged per Change 9; grade from adjudication.md:25 -->
**N-4.** Task 2 (PLAN:50) does not say that `cmd_terminal` must call `make_work` and `resolve_repo` as `cmd_task` does, nor that gate 8's issue number comes from the `n=` of the final `ISSUE` line (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:259`), since the interface has no `--issue`. The implementer must infer all three.

<!-- Source: invariant-probe.md INV-007 (invariant-probe.md:15), merged per Change 10 -->
**N-5.** `src/superclaude/skills/sc-closeout-protocol/SKILL.md:18` still lists only `<PR>`, `--issue` and `--dispatch` as the arguments the command validated. Task 4 passes `--handback-clear` to `settle.sh terminal` (SOURCE:260) but never edits line 18, and no test pins it.

<!-- Source: invariant-probe.md INV-008 (invariant-probe.md:16), merged per Change 10 -->
**N-6.** The STOP rules (COMMAND:41) do not cover a stray value given after `--handback-clear`. The risk is low: a stray value can only keep a terminal, because `settle.sh` checks the release conditions again (PLAN:50).

<!-- Source: invariant-probe.md INV-010 (invariant-probe.md:18), merged per Change 10 -->
**N-7.** Task 5 (PLAN:98) fixes neither the position of the new `--handback-clear` row in the options table nor that the argument hint ends with `[--handback-clear]`. QTEST:55-61 compares both in order, so Task 11 must match whatever Task 5 wrote.

<!-- Source: diff-analysis.md X-002 and S-004 (diff-analysis.md:19, 40), merged per Change 10 -->
**N-8.** Reviewer 2's card labels F1 and F3 MEDIUM and F2 HIGH in its table (V2:64-66) but marks all three MAJOR and blocking in its block (V2:87-89). This is a label difference only; the grades in this merged card follow the adjudication.

<!-- Source: Base V2, Notes (V2:77-80), modified: reviewer attribution added, F2 renamed M-1 -->
**Method notes (reviewer 2).**

- Reviewer 2 read the complete reviewer brief, the plan and design, the relevant real sources, and all three named test files at the relevant assertions.
- The planned pagination guards, release readback, terminal result fields, closed vocabulary preservation, plugin copying, and live-check handoff are substantially represented.
- The expressly deferred live checks and owner questions are not counted as omitted implementation work.
- Reviewer 2 ran no command or test and changed no file. The predicted test failure in M-1 follows directly from the checked source; it is not a reported execution result. The orchestrator later read the O9 deletion test (WTEST:4610-4650) and the STOP rule (COMMAND:39-41) directly (adjudication.md:5).

<!-- Source: Base V2 (V2:82), modified per Change 2 -->
**Recommended action:** Repair M-1 and M-2 on a copy of the plan, with the matching edits in the copy's source.md, before executing; M-3 to M-6 and N-1 to N-8 are reported, not repaired by the surgical fix.

<!-- Source: refactor-plan.md Change 12 (block written verbatim); grades from adjudication.md; replaces Base V2 Findings block (V2:84-90) -->
## Findings block

```findings-v2
{"id":"M-1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 pins the O9 limit `/sc:closeout` itself ends, but 'ends' opens the kept key phrase. The deletion test removes the limit, the key-phrase assert fires first and raises 'O9 key phrase', not 'O9 limit', so Task 12's whole-file acceptance cannot pass.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md","line_start":196,"line_end":201,"quote":"`` `/sc:closeout` itself ends `` with its backticks"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md","line_start":440,"line_end":440,"quote":"the pin is the literal `` `/sc:closeout` itself ends ``"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md","line_start":312,"line_end":312,"quote":"The O9 key-phrase tuple gains `/sc:closeout itself ends`"},{"role":"spec","path":"tests/skills/test_worker_contract.py","line_start":4617,"line_end":4620,"quote":"assert phrase in bullet, f\"{oid} key phrase\""},{"role":"spec","path":"tests/skills/test_worker_contract.py","line_start":4641,"line_end":4647,"quote":"text.replace(limit, \"\")"}]}
{"id":"M-2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 5 adds the value-less option --handback-clear but leaves the STOP rule 'a flag with no value' at closeout.md:41. The command is closeout's only argument gate, so the one invocation that can release a terminal is refused before Activation.","refs":["REQ-1209001","REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md","line_start":98,"line_end":98,"quote":"add the option row `--handback-clear` (no value)"},{"role":"spec","path":"src/superclaude/commands/closeout.md","line_start":41,"line_end":41,"quote":"a flag with no value; a repeated flag"},{"role":"spec","path":"tests/commands/test_closeout_command.py","line_start":91,"line_end":104,"quote":"a flag with no value"},{"role":"spec","path":"src/superclaude/skills/sc-closeout-protocol/SKILL.md","line_start":77,"line_end":77,"quote":"The command STOPs with usage before Activation"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md","line_start":274,"line_end":277,"quote":"New option row `--handback-clear` (no value)"}]}
{"id":"M-3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 10 pins the never-as-worker clause that Task 7 writes, but its Depends on omits Task 7. The executor runs tasks in source order, so no check fails today; the dependency list is still wrong.","refs":["REQ-1209003","REQ-1209004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md","line_start":165,"line_end":169,"quote":"Depends on: Task 9, Task 3, Task 5"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md","line_start":126,"line_end":126,"quote":"edit the Terminal settlement sub-bullet (line 461)"},{"role":"spec","path":"src/superclaude/skills/sc-implement-protocol/SKILL.md","line_start":115,"line_end":115,"quote":"Default sequential in source order"}]}
{"id":"M-4","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 classifies only gh pr/gh api lines that Task 2 adds to settle.sh, but the write-verb scan walks every file under the skills, commands and agents roots, Markdown included. A gh pr line added in Tasks 3 to 5 would be unlisted. Conditional: none exists today.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md","line_start":196,"line_end":196,"quote":"for the exact stripped text of every `gh pr` or `gh api` line that Task 2 added to `settle.sh`"},{"role":"spec","path":"tests/skills/test_worker_contract.py","line_start":2815,"line_end":2826,"quote":"AUDIT_ROOTS = ("}]}
{"id":"M-5","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The design says to run the three test files after every edit group. The plan names the three-file run only at Task 13 and single-file runs at Tasks 8 to 12, so Tasks 4 to 7 name no run. Correction 2 accepts interim failures; the gap is the missing runs.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md","line_start":333,"line_end":333,"quote":"Run after every edit group"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md","line_start":219,"line_end":219,"quote":"uv run pytest tests/commands/test_closeout_command.py tests/skills/test_closeout_protocol.py tests/skills/test_worker_contract.py -q"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md","line_start":436,"line_end":436,"quote":"test edits that the first tasks break"}]}
{"id":"M-6","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"docs/designs/sc-closeout.md still shows the old command line, --dispatch 'Used only to find the worker's task', 'The two optional flags' and a STOP rule with no exception (lines 144-157). Task 13 edits only lines 70, 366, 492 and 577; no test reads the document.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md","line_start":211,"line_end":216,"quote":"Edit `docs/designs/sc-closeout.md` (lines 70, 366, 492 and 577)"},{"role":"spec","path":"docs/designs/sc-closeout.md","line_start":153,"line_end":153,"quote":"Used only to find the worker's task"},{"role":"spec","path":"docs/designs/sc-closeout.md","line_start":155,"line_end":155,"quote":"The two optional flags"}]}
{"id":"N-1","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 7's last acceptance bullet says the unchanged Not-done duty (line 459) 'carries' the rule that no send targets a released terminal. Line 459 holds no such rule; Task 14 carries it, so the bullet cannot check what it claims.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md","line_start":132,"line_end":132,"quote":"which carries the requirement of section 8"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md","line_start":329,"line_end":329,"quote":"This design does not resolve it and does not edit `:459`"}]}
{"id":"N-2","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 8 says send and terminal close 'stay banned everywhere' in NEVER_IN_A_SCRIPT, but the tuple has no terminal-close entry today, and nothing tells the implementer to add one.","refs":["REQ-1209004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md","line_start":142,"line_end":142,"quote":"send and terminal close stay banned everywhere"},{"role":"spec","path":"tests/skills/test_closeout_protocol.py","line_start":4137,"line_end":4151,"quote":"NEVER_IN_A_SCRIPT = ("}]}
{"id":"N-3","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 5 adds 'the one Will bullet' without saying it must use the same words as SKILL.md's Will Do line, and its acceptance does not check that; the equality test in test_closeout_command.py catches a mismatch only at Task 11.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md","line_start":98,"line_end":98,"quote":"and add the one Will bullet"},{"role":"spec","path":"tests/commands/test_closeout_command.py","line_start":131,"line_end":140,"quote":"assert will == skill_will"}]}
{"id":"N-4","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 2 does not say cmd_terminal must call make_work and resolve_repo as cmd_task does, nor that gate 8's issue number comes from the n= of the final ISSUE line, since the interface has no --issue. The implementer must infer all three.","refs":["REQ-1209001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md","line_start":50,"line_end":50,"quote":"`gh issue view ... --json state,stateReason` as at line 405"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md","line_start":126,"line_end":126,"quote":"`gh issue view <N> --repo <R> --json state,stateReason`"}]}
{"id":"N-5","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"SKILL.md:18 still lists only <PR>, --issue and --dispatch as the arguments the command validated. Task 4 passes --handback-clear to settle.sh terminal but never edits line 18; no test pins it.","refs":["REQ-1209001"],"citations":[{"role":"spec","path":"src/superclaude/skills/sc-closeout-protocol/SKILL.md","line_start":18,"line_end":18,"quote":"the optional `--issue <N>` and `--dispatch <id>`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md","line_start":260,"line_end":260,"quote":"settle.sh terminal <PR> [--dispatch <id>] [--handback-clear]"}]}
{"id":"N-6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The STOP rules do not cover a stray value given after --handback-clear. Low risk: a stray value can only keep a terminal, because settle.sh checks the release conditions again.","refs":["REQ-1209001"],"citations":[{"role":"spec","path":"src/superclaude/commands/closeout.md","line_start":41,"line_end":41,"quote":"an unknown flag; a flag with no value"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md","line_start":98,"line_end":98,"quote":"add the option row `--handback-clear` (no value)"}]}
{"id":"N-7","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 5 fixes neither where the --handback-clear row goes in the options table nor that the argument hint ends with [--handback-clear]; test_closeout_command.py compares both in order, so Task 11 must guess what Task 5 wrote.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md","line_start":98,"line_end":98,"quote":"in place to the argument-hint (line 9)"},{"role":"spec","path":"tests/commands/test_closeout_command.py","line_start":55,"line_end":62,"quote":"def test_options_table_lists_exactly_the_three_arguments"}]}
{"id":"N-8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Reviewer 2's card labels F1 and F3 MEDIUM and F2 HIGH in its table but marks all three MAJOR and blocking in its block. A label difference only; the merged grades follow the adjudication.","refs":[],"citations":[{"role":"spec","path":".dev/reflect/pre-designSpecRev1-20261211172120/adversarial/adversarial/variant-2-original.md","line_start":64,"line_end":66,"quote":"Blocking (Missing)"},{"role":"spec","path":".dev/reflect/pre-designSpecRev1-20261211172120/adversarial/adversarial/variant-2-original.md","line_start":87,"line_end":89}]}
```
