# Refactoring Plan: Merge into Base (V2)

## Overview

- Base: V2, `variant-2-original.md` (reviewer 2 card, haiku:qa). It was selected in `base-selection.md` with a combined score of 0.728 against 0.622.
- Incorporating from:
  - V1, `variant-1-original.md` (reviewer 1 card, sonnet:analyzer);
  - `invariant-probe.md` (Round 2.5 fault-finder);
  - `diff-analysis.md`;
  - the grades, evidence and repairs of `adjudication.md`, which govern every grade below.
- Output: one unified merged review card. Its closing section is `## Findings block`, which holds one fenced `findings-v2` block.
- Planned changes: 12.
- Risk level: Medium overall. The block must pass the format check, with claims of at most 300 characters, repo-relative paths and verbatim quotes. The two blocking repairs must carry their full scope (INV-003, INV-005).

Short names used below:
- PLAN = `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md`
- SOURCE = `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md`
- WTEST = `tests/skills/test_worker_contract.py`
- QTEST = `tests/commands/test_closeout_command.py`
- CTEST = `tests/skills/test_closeout_protocol.py`
- COMMAND = `src/superclaude/commands/closeout.md`

All paths are relative to the repository root `/home/coder/workspaces/worktrees/IronClaude/issue-1209`.

## Mandatory content of the merged card

The merged card MUST carry all fourteen adjudicated items, each with the final grade from `adjudication.md`:
- the two blocking findings, M-1 and M-2;
- the four Medium findings, M-3, M-4, M-5 and M-6;
- the eight notes, N-1 to N-8.

A merged card missing any of M-1 to M-6 fails this plan. Each item carries:
- its evidence, as file:line from the cards or the adjudication;
- for M-1 and M-2 only, the repair from `adjudication.md`, including the repair scope that INV-003 and INV-005 add.

Grade mapping for the block:
- blocking: `"severity":"MAJOR","blocking":true`;
- Medium: `"severity":"MAJOR","blocking":false`;
- Note: `"severity":"MINOR","blocking":false`.

### Provenance of each statement (each must carry this source tag in the merged card)

| Id | Final grade | Statement comes from | Card evidence | Adjudication / probe evidence |
|----|-------------|----------------------|---------------|-------------------------------|
| M-1 | Blocking | V2 (F2) | V2:34-48, V2:65, V2:88 | adjudication.md:11; INV-001, INV-003 |
| M-2 | Blocking | V2 (F3) | V2:50-58, V2:66, V2:89 | adjudication.md:12; INV-003, INV-004, INV-005 |
| M-3 | Medium | V1 (F1) | V1:32 | adjudication.md:18; debate-transcript.md:56, 71 |
| M-4 | Medium | V1 (F3) | V1:34 | adjudication.md:19; debate-transcript.md:59, 72 |
| M-5 | Medium | V2 (F1), cause narrowed by the adjudication | V2:22-32, V2:64, V2:87 | adjudication.md:20; debate-transcript.md:58, 73 |
| M-6 | Medium | invariant probe (INV-006) | none | invariant-probe.md:14; adjudication.md:21 |
| N-1 | Note | V1 (F2) | V1:33 | adjudication.md:25 |
| N-2 | Note | V1 (F4) | V1:35 | adjudication.md:25 |
| N-3 | Note | V1 (F5) | V1:36 | adjudication.md:25 |
| N-4 | Note | V1 (F6) | V1:37 | adjudication.md:25 |
| N-5 | Note | invariant probe (INV-007) | none | invariant-probe.md:15 |
| N-6 | Note | invariant probe (INV-008) | none | invariant-probe.md:16 |
| N-7 | Note | invariant probe (INV-010) | none | invariant-probe.md:18 |
| N-8 | Note | diff analysis (X-002, S-004) | V2:64-66 against V2:87-89 | diff-analysis.md:19, 40 |

Provenance tags in the merged card follow artifact-templates Section 6. Examples:
- `<!-- Source: Base V2, F2 (V2:34-48), regraded per adjudication.md M-1 -->`
- `<!-- Source: V1, F1 (V1:32), merged per Change 5 -->`
- `<!-- Source: invariant-probe.md INV-006, merged per Change 8 -->`
- `<!-- Source: diff-analysis.md X-002, merged per Change 10 -->`

## Target layout of the merged card

1. Header lines:
   - persona: merged (base reviewer 2, qa; reviewer 1, analyzer, incorporated);
   - lens reflect-pre;
   - the plan and design paths, repo-relative;
   - the model lines of both source cards, kept as information.
2. `# Reflect Reviewer: Merged Findings (pre-execution review, issue 1209 regenerated plan)`.
3. Short-name key: PLAN, SOURCE, WTEST, QTEST, CTEST and COMMAND, all repo-relative. This replaces the absolute key at V2:15-18.
4. Verdict line: "FAIL: two blocking findings (M-1, M-2), four Medium (M-3 to M-6), eight notes (N-1 to N-8)."
5. `## Analysis`:
   - `### M-1` and `### M-2`, each with the defect, the evidence and the repair;
   - `### M-3` to `### M-6`, each with the defect and the evidence;
   - `### What traces cleanly`, from V1:11-25, with V1:14 qualified.
6. `## Findings table`. This replaces V2's `## Deviations`. Columns: id, grade, location, defect, evidence, source.
7. `## Adherence summary`, revised.
8. `## Notes`: N-1 to N-8 in prose, then V2's method notes V2:77-80.
9. `## Findings block`, the closing section, holding exactly the fenced block given in Change 12.

## Planned Changes

### Change 1: Repo-relative paths and short-name key (from V1's citation form)
- **Source**: V1 citation form (V1:32-37). Format check described at debate-transcript.md:12.
- **Target**: Base header key V2:15-18 and every citation in V2:87-89 (replace).
- **Rationale**: S-003, won by V1 at 60%. V2 carries 10 absolute citation paths, which the findings-v2 contract forbids.
- **Integration point**: Rewrite the key with repo-relative paths. Strip `/home/coder/workspaces/worktrees/IronClaude/issue-1209/` from every path in prose and in the block.
- **Risk**: Low. This is mechanical.

### Change 2: Verdict, counts and grades follow the adjudication (base, modified)
- **Source**: Base V2:12-13 and V2:82; adjudication.md:7, 14, 23 and 27-29.
- **Target**: Base verdict line, "Total deviations" line, and recommended action (replace).
- **Rationale**: S-002 and X-001 were won by V2: a blocking defect exists. But V2's "three blocking" over-grades F1 (C-007), and both advocates agreed on MEDIUM (debate-transcript.md:65, 76).
- **Integration point**: The verdict line becomes "FAIL: two blocking (M-1, M-2), four Medium (M-3 to M-6), eight notes (N-1 to N-8)". The recommended action becomes "Repair M-1 and M-2 on a copy of the plan, with the matching edits in the copy's source.md, before executing; M-3 to M-6 and N-1 to N-8 are reported, not repaired by the surgical fix".
- **Risk**: Low.

### Change 3: M-1, O9 limit overlaps the key phrase (from base V2 F2; repair from adjudication.md)
- **Source**: V2:34-48. Repair from adjudication.md:11. Scope from INV-003 (invariant-probe.md:11) and INV-001 (invariant-probe.md:9).
- **Target**: Base `### F2`, renamed `### M-1 (blocking, Decision)`. Restructure.
- **Rationale**: C-008, X-003 and V2-F2 were won by V2 at 95%. Both advocates and the orchestrator verified it on the real test.
- **Integration point**: Keep V2's mechanism text and add the cited evidence:
  - PLAN:196-201 pins the literal `` `/sc:closeout` itself ends `` as a new limit.
  - The retained key phrase starts with "ends": WTEST:4588 `ends the finished worker's terminal by Orca's release operation`.
  - `_check_standing_orders` asserts the key phrase first (WTEST:4617-4618) and the limits second (WTEST:4619-4620).
  - `test_deleting_one_limit_fails_only_its_order` runs `text.replace(limit, "")` and expects "O9 limit" (WTEST:4641-4647). It therefore gets "O9 key phrase", and Task 12's whole-file acceptance cannot pass.
  - The design prescribes the same pin (SOURCE:310, 312, 440), so this is a plan and design reconciliation, not plan drift.
- **Repair** (verbatim scope, adjudication.md:11 plus INV-003), applied on a copy of the plan:
  - (a) In Task 12, pin the limit as `` `/sc:closeout` itself `` (without "ends"). Keep the second limit `releases only a terminal that closeout kept, before a hand-back round`, and drop the words "key phrase" for the new pin.
  - (b) In the copy's source.md, change Correction 4 (SOURCE:440) and section 8 (SOURCE:312) to the shortened pin. Otherwise section 13, which wins per PLAN:20, overrules the plan.
  - (c) INV-001 confirms that the repaired limit leaves the key phrase whole and that no other `` `/sc:closeout` itself `` occurs in `src/`, `tests/` or `docs/`.
- **Risk**: Medium. If the design copy is not reconciled (b), the repair is silently overruled.

### Change 4: M-2, STOP rule refuses the value-less flag (from base V2 F3; repair from adjudication.md)
- **Source**: V2:50-58. Repair from adjudication.md:12. Scope from INV-003 (invariant-probe.md:11), INV-004 (:12) and INV-005 (:13). Evidence on the sole gate from debate-transcript.md:57.
- **Target**: Base `### F3`, renamed `### M-2 (blocking, Missing)`. Restructure.
- **Rationale**: C-009 was won by V2 at 90%. V1's advocate conceded BLOCKING (Missing) after finding that the command is the only argument gate.
- **Integration point**: Keep V2's analysis and add the evidence:
  - COMMAND:41 says stop for "a flag with no value". The pin is at QTEST:91-104 (substring "a flag with no value", line 100).
  - Task 5 adds the option `--handback-clear` "(no value)" (PLAN:98; SOURCE:274) and never touches line 41.
  - The command is closeout's only argument gate (`src/superclaude/skills/sc-closeout-protocol/SKILL.md:60, 77`). So the only invocation that can release a terminal (REQ-1209001) is refused before Activation.
- **Repair** (verbatim scope, adjudication.md:12 plus INV-003, INV-004, INV-005), applied on a copy of the plan:
  - (a) In Task 5's FIRST paragraph, BEFORE the `cp -p` copy step (INV-005, PLAN:98-100), edit COMMAND line 41 in place to "a flag with no value, except `--handback-clear`, which takes none". This keeps the substring "a flag with no value". It adds no line, so the 100-line budget holds (INV-004).
  - (b) Add one acceptance bullet to Task 5 for the edit.
  - (c) In Task 11, add one assertion that the STOP-rules text names `--handback-clear`, and keep the test at QTEST:100 passing.
  - (d) Add a correction to the copy's source.md section 13 for the STOP-rule edit. Section 6 (SOURCE:277) and section 9.2 never mention it (INV-003).
- **Risk**: Medium. If the edit lands after the `cp -p` step, Task 11's byte-copy test (QTEST:166-168) fails.

### Change 5: M-3, Task 10 omits Task 7 (from V1 F1)
- **Source**: V1:32. Grade and executor evidence from debate-transcript.md:56 and 71.
- **Target**: Base `## Analysis`, new `### M-3 (Medium)` (insert after M-2).
- **Rationale**: C-001 was won by V1 at 80%; both advocates agreed MEDIUM.
- **Integration point**:
  - Task 10's "Depends on: Task 9, Task 3, Task 5" (PLAN:165) omits Task 7.
  - Task 7 writes the never-as-worker clause (PLAN:126) that Task 10 pins (PLAN:169).
  - The executor runs tasks in source order (`src/superclaude/skills/sc-implement-protocol/SKILL.md:97, 115`), so no check fails today. The defect is in the dependency description.
  - Replace V1's "Run in dependency order, the pin would fail" with that executor fact.
- **Risk**: Low.

### Change 6: M-4, classification scope (from V1 F3)
- **Source**: V1:34. Grade from debate-transcript.md:59 and 72.
- **Target**: New `### M-4 (Medium, conditional)` (insert).
- **Rationale**: C-003 was won by V1 at 75%; both agreed MEDIUM.
- **Integration point**:
  - PLAN:196 lists only the `gh pr` or `gh api` lines Task 2 adds to `settle.sh`.
  - `AUDIT_ROOTS` and `WRITE_VERB_RE` (WTEST:2815-2826) scan every file under the skills, commands and agents roots, Markdown included.
  - Tasks 3 to 5 may name such a command with `--repo` (PLAN:70). No such line exists today.
- **Risk**: Low.

### Change 7: M-5, run after every edit group (from base V2 F1, cause narrowed)
- **Source**: V2:22-32. Cause and grade from adjudication.md:20 and debate-transcript.md:58 and 73.
- **Target**: Base `### F1`, renamed `### M-5 (Medium)`. Replace the grade and narrow the cause.
- **Rationale**: C-007 was won by V2 at 75% on detection. V2 conceded MEDIUM; its "cannot pass" framing is withdrawn.
- **Integration point**:
  - SOURCE:333 says "Run after every edit group".
  - The three-file command appears only at Task 13 (PLAN:219). Tasks 8 to 12 name single-file runs (PLAN:145, 161, 175, 186, 199). Tasks 4 to 7 name no run.
  - Correction 2 (SOURCE:436) accepts the interim failures, so the defect is the missing runs, not an impossible check.
  - Delete V2's "Blocking (Missing)" and its "Drift" label.
- **Risk**: Low.

### Change 8: M-6, stale design document (from invariant probe INV-006)
- **Source**: invariant-probe.md:14; adjudication.md:21.
- **Target**: New `### M-6 (Medium)` (insert).
- **Rationale**: The invariant gate carried INV-006 (MEDIUM, UNADDRESSED) into the merged card (invariant-probe.md:30).
- **Integration point**:
  - `docs/designs/sc-closeout.md` still shows four stale lines:
    - 144, the old command line;
    - 153, "Used only to find the worker's task";
    - 155, "The two optional flags";
    - 157, the STOP rule with no exception.
  - Task 13 edits only lines 70, 366, 492 and 577 (PLAN:211), and forbids other edits (PLAN:216).
  - No test reads the document.
- **Risk**: Low.

### Change 9: N-1 to N-4 (from V1 F2, F4, F5, F6)
- **Source**: V1:33, 35, 36 and 37; adjudication.md:25.
- **Target**: Base `## Notes` (append, before V2's method notes).
- **Rationale**: C-002, C-004, C-005 and C-006 were each won by V1; both advocates agreed NOTE.
- **Integration point**: One short paragraph each, with the evidence of adjudication.md:25.
  - N-1: PLAN:132; SOURCE:329.
  - N-2: PLAN:142; CTEST:4137-4151.
  - N-3: PLAN:98, 104; QTEST:131-140.
  - N-4: PLAN:50; `settle.sh:259`.
- **Risk**: Low. Trim V1's over-long claims (F2 379 characters, F3 346, F6 301) to 300 or fewer in the block.

### Change 10: N-5 to N-8 (from invariant probe and diff analysis)
- **Source**:
  - N-5: invariant-probe.md:15, INV-007.
  - N-6: invariant-probe.md:16, INV-008.
  - N-7: invariant-probe.md:18, INV-010.
  - N-8: diff-analysis.md:19 and 40 (S-004, X-002).
- **Target**: `## Notes` (append).
- **Rationale**: These are UNADDRESSED LOW probe items and a label-only contradiction. The adjudication grades all four as notes.
- **Integration point**:
  - N-5: `src/superclaude/skills/sc-closeout-protocol/SKILL.md:18` lists only `<PR>`, `--issue` and `--dispatch`.
  - N-6: COMMAND:41 does not cover a stray value after `--handback-clear`. A stray value can only keep a terminal.
  - N-7: Task 5 fixes neither the row position nor the end of the hint, and QTEST:55-61 compares both in order.
  - N-8: reviewer 2's table labels differ from its block.
- **Risk**: Low.

### Change 11: Findings table, adherence summary and "What traces cleanly" (restructure)
- **Source**:
  - Base V2:60-73.
  - V1:11-25 for the coverage list.
  - base-selection.md "Strengths to Incorporate" item 4.
- **Target**: Base `## Deviations`, which becomes `## Findings table`, plus `## Adherence summary` and a new `### What traces cleanly`.
- **Rationale**:
  - S-004 and X-002 were won by V1: V2's table and block labels disagree.
  - Deviation-taxonomy labels ("Drift", "Regression") do not fit a pre-execution review (base-selection.md, Correctness 3).
- **Integration point**:
  - The table has one row per M and N id, with the grade from adjudication.md and a source column (V1, V2, probe, diff analysis).
  - The adherence summary keeps V2's REQ count (V2:70-73) and reports 2 blocking, 4 Medium and 8 notes.
  - "What traces cleanly" is V1:11-25 with V1:14 qualified. The six existing O9 pins hold, but the new limit breaks the deletion test (see M-1).
- **Risk**: Low.

### Change 12: Closing `## Findings block` (replace V2:84-90)
- **Source**: adjudication.md for grades. The variants, the probe and the diff analysis for evidence. Every quote was checked verbatim against the cited lines during Step 4.
- **Target**: The last section of the merged card. Nothing may follow it except the reviewer self-report lines, and those are dropped from the merged card.
- **Integration point**: Write exactly the block below.
  - Fields per line: id, severity, blocking, category, lens, claim (300 characters or fewer), refs, and citations (role plan or spec, repo-relative path, line_start, line_end, optional quote of 12 or more characters).
  - For files that are neither the plan nor its design, `role` is `spec`, following V1's precedent (V1:34, V1:35).
  - N-8 cites reviewer 2's card, because the defect is in that card. The schema has no third role, so it uses `spec`.
- **Risk**: Medium. A changed claim or quote can fail the format check or the quote check.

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

Block checks run during Step 4 on the text above:
- every line parses as JSON;
- 14 ids;
- 2 lines are `blocking:true`;
- every claim is 300 characters or fewer;
- no path starts with `/`;
- every quote is 12 characters or more and occurs verbatim within its cited line range.

The merge-executor must re-run these checks on the merged card.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-002 / X-001 | V1's verdict "no blocking defect" (V1:9) | Refuted. M-1 is verified on WTEST:4617-4647 and M-2 on COMMAND:41. V1's advocate conceded both (debate-transcript.md:28, 57) |
| S-001 | V1's prose-only layout with two H2 headings | V2's sections (verdict, table, summary, notes) carry the verdict and scope statements that V1 lacks (base-selection.md, Completeness 4 and 5) |
| C-001 | V1's grade logic "Run in dependency order, the pin would fail" | The executor runs in source order (`src/superclaude/skills/sc-implement-protocol/SKILL.md:115`). M-3 keeps V1's defect with the corrected consequence |
| C-007 | V2's BLOCKING (Missing) for F1 | Both advocates agreed MEDIUM in Round 2 (debate-transcript.md:65, 76). Correction 2 (SOURCE:436) sanctions the interim failures |
| C-009 grade | V1's Round 1 MEDIUM for the STOP rule | Superseded. V1 conceded BLOCKING (Missing) in Round 2 (debate-transcript.md:57) |
| V1:14 | "keeps all six pinned phrases" as an unqualified clean trace | Kept only with the M-1 qualification. The six old pins hold, but the new limit breaks the deletion test |
| A-002 | V2 REJECT (tests may be changed) | Both advocates place the repair inside the plan's own edit list. The repairs of M-1 and M-2 change the plan and its design copy, and keep the pins at WTEST:4641-4647 and QTEST:100 |
| Repair of M-3 to M-6 and N-1 to N-8 | Reviewer suggestions to fix them now | adjudication.md:14 reports them and does not repair them in the surgical fix. The merged card states them without a repair |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Format check rejects absolute paths | Re-strip the repository prefix |
| 2 | Low | Verdict and counts disagree with the adjudication | Restore the adjudication counts (2, 4, 8) |
| 3 | Medium | Repair lacks the SOURCE:440 and :312 edits, so section 13 overrules the plan (INV-003) | Re-add scope (b) from adjudication.md:11 |
| 4 | Medium | The STOP edit lands after `cp -p`, so the byte-copy test fails (INV-005). Or the substring "a flag with no value" is lost and QTEST:100 fails | Re-add scope (a) and (d) from adjudication.md:12 |
| 5 to 8 | Low | Additive sections | Remove the inserted section |
| 9, 10 | Low | Additive notes | Remove the inserted paragraph |
| 11 | Low | Table rows disagree with block grades | Regenerate the table from the block |
| 12 | Medium | A claim over 300 characters, an absolute path or a quote that is not verbatim fails the check | Restore the block from this plan verbatim |

## Review Status

- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-11
