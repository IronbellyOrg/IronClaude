<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (reviewer 1, analyzer, sonnet) -->
<!-- Merge date: 2026-12-25T15:40:00Z -->

<!-- Source: Variant 2, lines 6-12, and Base (original, modified), Change 1 -->
merged_from: reviewer-1 (analyzer, sonnet), reviewer-2 (qa, haiku pin, observed gpt-6.1-sol)
base_variant: variant-1
merge_method: adversarial

**Verdict: FAIL.** 3 blocking, 3 medium and 11 note findings.

## In plain words

<!-- Source: Variant 2, lines 8-12, modified, Change 1 -->
- **Background:** this card merges two independent reviews of the task plan for the analysis plan of the claim pre-check experiment, after a debate and a probe for missed assumptions.
- **What each answer does:** No answer needed. The three blocking findings are repaired on a copy of the plan before approval is asked.
- **Risks:** without the repairs the readers would label past claims without the claim moment and the labelling rules, the result file layout would not be on record, and the last task would leave checks that contradict the finished plan.

Short names used below:

- **PLAN:** the task plan under review, `.dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md`.
- **SRC:** `source.md` in the same folder as PLAN.
- **SUB:** the sub-issue, `.dev/issues/1673/sub-issues/01-analysis-plan.md`.
- **REQ:** the requirements, `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md`.
- **DESIGN:** the design, `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md`.
- **QA:** the check rules of the implement command, `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md`.

## Blocking

<!-- Source: Base (original, modified), Change 2, with Variant 2, line 20, and invariant probe INV-011 -->
**M1. The result file layout is missing (undeclared departure from the source). Blocking (Missing).**

- The sub-issue asks the plan to fix the saved record layouts from "design sections 4 and 5.2" (SUB:23, also DESIGN:195).
- Design section 4 includes part 4.6 (DESIGN:123-125): the layout of `result.json` and `result.md`, including the one-word PASS or FAIL last line.
- Task 6 copies parts 4.1 to 4.5 and 5.2 only (PLAN:131-135). Its check at PLAN:138 would pass without 4.6.
- Consequently, all tasks could pass without fixing the machine-readable result structure or requiring the readable result to open with `## In plain words` and end with one word, PASS or FAIL.
- **Fix:** add design part 4.6 as a new part `### 8.8 result.json and result.md` copied word for word, name it in the check at PLAN:138, and add one sentence that on an early stop the fields of unrun checks are left out and each unrun pass line reads `not measured: stopped early` (REQ:292, PLAN:120).

<!-- Source: Base (original, modified), Change 3, with invariant probe INV-001, INV-004, INV-009 -->
**M2. The file the label readers see has no claim moment and lacks labelling rules. Blocking (Decision): the labels decide the draw and every pass line.**

- Two small models label each past claim from one fixed file and have no tools (REQ:117).
- Label questions 2 to 4 ask what was true "at T", the moment the issue was claimed (REQ:162-164).
- The eight blocks fixed at PLAN:132 include neither T nor the rule for working it out.
- The made-up practice histories do give T (PLAN:151). The readers' trial therefore uses input that real cases never get.
- The requirements and design have the same gap, but this plan freezes the layout.
- The readers also lack the labelling rules that sit outside the six questions: what "delivered" means (REQ:159), what a sign of work is (REQ:168), the reasons under "neither" (REQ:169), and the evidence rule with the merge-conflict exception (REQ:170). Readers see one file only (DESIGN:30, REQ:117).
- **Fix:** (a) add to the reader case file the claim moment T with the claimer's name, and the rule for T of REQ:24 in one line; (b) Block 7 holds the opening paragraph of section 3, Question 1 to Question 6 and the three rule bullets, taken from section 3 of `plan.md`, not only the questions; (c) part 8.4 says in one sentence that these items add to the lists copied from REQ part 2.6 and DESIGN part 4.4, and the check at PLAN:139 names them; (d) the practice histories of Task 7 (PLAN:151, PLAN:169) carry the same blocks, including the claimer's name.

<!-- Source: invariant probe INV-008 with INV-007, Change 4 -->
**M3. The last task contradicts checks of earlier tasks, and an overrule can leave the made-up examples wrong. Blocking (Decision): acceptance checks.**

- PLAN:44 and PLAN:172 require `Answer: OPEN (waits for the owner)` to be the only open field and PLAN:44 counts five quoted answers. Task 8 replaces that line (PLAN:184) and its own check requires it gone (PLAN:190).
- The final review of the package judges every check on the end state and reports a check that a later change contradicts (QA:311), so the package could not be closed.
- If the owner overrules one of the answers from Decide (the automated answering pipeline), PLAN:184 changes only the rules resting on it and forbids other edits. With another hold limit (REQ:359) the set "11 holds among 40, not met" (PLAN:166) would be wrong against the check at PLAN:170.
- This is read from the rule text. No run has shown it.
- **Fix:** word PLAN:44 and PLAN:172 as "point 4 holds the open line or, after Task 8, the recorded answer; no other field is open" and "at least five". Let Task 8 also change every made-up example of section 10 that rests on an overruled answer and re-check it against section 6 before the hash.

## Medium

<!-- Source: M4 Base (original, modified); M5 invariant probe INV-010; M6 invariant probe INV-013; all Change 5 -->
- **M4. A stale line gets frozen.** "Point 4 is open" (PLAN:35) stays in the fingerprinted file, because the last task changes only the answer line (PLAN:184).
- **M5. "The claim's own work" is not defined for readers (consumer-unknown, inherited from the requirements).** The label questions speak of it (REQ:159-166), but nothing given to the readers says which pull requests count as the claim's own. A definition would be a new rule, so the approver is told of the gap.
- **M6. One `delivering_pr` number is kept (inherited).** REQ:85 allows several pull requests for one issue. The choice of number moves only the mark "finished an already open pull request" (REQ:242) and changes no pass line.

## Notes

<!-- Source: M7 to M12 Base (original, modified), M7 with invariant probe INV-003; M13 Variant 2, line 27 (its finding 2, regraded); M14 to M17 invariant probe INV-005, INV-006, INV-002, INV-012; all Change 5 -->
- **M7. Who answered is misstated.** PLAN:76 copies REQ:181 word for word, so the plan file will say it holds "the owner's answers to section 9". SRC:1 requires four of them to be recorded as answers from Decide, not the owner. No listed edit fixes the sentence. SUB:21 also says "owner's six answers".
- **M8. Broken cross-references.** Design part 5.2, copied word for word, points to parts "4.1" and "4.2" (DESIGN:155). In the plan file those parts are 8.1 and 8.2. The check at PLAN:138 does not allow the correction.
- **M9. The earlier reader's pass-number finding is right.** The "Risks" text taken from REQ:12 says "fewer than 6" (PLAN:35). Only Task 4 checks for that (PLAN:104), and it has no edit for that section. The general rule at PLAN:22 already binds Task 1, so this does not block.
- **M10. Wrong count.** The Task 7 title says "ten made-up case sets" (PLAN:145), but PLAN:162-166 lists fifteen.
- **M11. Wording.** "That criterion" (PLAN:116) has nothing to point back to. Decide's answer named it (line 79 of the earlier reader's report).
- **M12. Wording.** REQ:292 gives the early-stop number twice, but PLAN:116 describes one replacement. The check at PLAN:121 would catch a miss.
- **M13. The "one quarter" limit appears twice inside section 6.** Pass line 5 and the sentence on Decide's answer both name it (PLAN:94-104). PLAN:22 defines "once" as one section, and REQ:233 repeats the number in text that must be copied, so no number or outcome changes.
- **M14. Made-up numbers and comment wording.** The writing rule asks for made-up numbers from 9001 (PLAN:26) while copied requirement text keeps its own numbers. The plan says "source comments" in one place (PLAN:21) and "HTML comments" in another (PLAN:43), although the claim marker in the definition of T (REQ:24) must stay.
- **M15. The failing-first check could give stronger evidence.** It asks for FAILED and a non-zero exit code (PLAN:186-192). Naming the exact line for the changed copy would be stronger.
- **M16. One read is not named (inherited from the design).** The saved seconds object lists the issue, timeline, blockers and cross-referenced pull requests but does not name the read of the open pull request list (DESIGN:82).
- **M17. A reader field is not stored (inherited from the design).** The answer form has a field `kind` for each reader, but the reader objects of `labels.jsonl` do not store it (DESIGN:109).

## For the approver

<!-- Source: Base (original, modified), Change 6 -->
- The fingerprint is kept in `artifacts/plan.sha256` and `progress.md` only points to it. This is a necessary departure that the plan declares, so it is not a defect. The progress ledger rejects an unknown last line (`/home/coder/.claude/skills/sc-implement-protocol/refs/ledger.md:127`).
- SUB:21 asks for the owner's six answers, while four are Decide's and one is the coordinator's, as the request orders (SRC:1).
- The plan fixes seed 1673 and collection date 2026-12-25 itself.

## About the review record

<!-- Source: Variant 2, lines 37-41, Change 6 -->
- Variant 2's medium finding that the coverage table lacks two rows (use the rules of the requirements file and the layouts of the design file; rules on record before any past claim is looked at) is accepted. It is corrected in the report's coverage table, not in the plan.

## Dropped

<!-- Source: debate round 2, Change 6 -->
- Base item 4 (the collection cutoff rule was said to be an undeclared addition): withdrawn by its advocate, because REQ:159 and DESIGN:134 already give the collection date.

## What I checked

<!-- Source: Base (original, modified), Change 7, with Variant 2, line 56 -->
- **Files read:** all of PLAN, SRC, SUB, REQ and DESIGN, plus lines 67-83 of the earlier reader's report (the brief's REPORT1).
- **Quotes and references:** the line numbers and message ids in PLAN:38 match the report. The claim-rule line range is correct.
- **Ledger rules:** read in the ledger file and the managed-package rules.
- **Passable checks:** REQ and DESIGN contain no em or en dashes, so the no-dash check can pass on copied text.
- **Made-up sets:** the expected outcomes for pass lines 2 and 5 are arithmetically right.
- **Reader models:** both gateway names appear in `src/superclaude/agents/`.
- **Not done:** nothing was run and the code index was not used, since no code symbols are at issue.
- **Debate:** two rounds, 10 of 10 diff points agreed. Probe: 13 entries, 5 agreed and 8 ruled (`adversarial/invariant-probe.md`).
- No commands or tests were run. This is a pre-execution document review, not verification of an implemented experiment.

## Findings block

<!-- Source: refactor plan Change 8, replacing the Base findings block -->
```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): Task 6 omits design part 4.6, the layout of result.json and result.md, though the sub-issue requires the saved-record layouts of design section 4; its check passes without it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":129,"line_end":141},{"role":"spec","path":".dev/issues/1673/sub-issues/01-analysis-plan.md","line_start":23,"line_end":23},{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md","line_start":123,"line_end":125}]}
{"id":"M2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Decision): the fixed reader case file lacks the claim moment T, the claimer's name and the labelling rules outside the six questions (delivered, sign of work, neither reasons, evidence rule); readers see only that file, and the practice histories use a different frame.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":132,"line_end":132},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":151,"line_end":151},{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md","line_start":117,"line_end":117},{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md","line_start":159,"line_end":159},{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md","line_start":168,"line_end":170},{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md","line_start":115,"line_end":115}]}
{"id":"M3","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): Task 8 removes the open line that the checks of Task 1 and Task 7 require as the only open field, so those checks are contradicted at the end state; an owner overrule changes rules only and can leave a made-up example of section 10 wrong against its check.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":44,"line_end":44},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":172,"line_end":172},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":184,"line_end":190},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":166,"line_end":170},{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md","line_start":359,"line_end":359}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Medium: the hashed plan.md keeps 'point 4 is open' in its first section, because Task 8 changes only the point 4 answer line.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":35,"line_end":35},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":184,"line_end":184}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium (consumer-unknown, inherited from the requirements): the label questions speak of the claim's own work, but nothing given to the readers says which pull requests count as the claim's own.","refs":[],"citations":[{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md","line_start":159,"line_end":166},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":132,"line_end":132}]}
{"id":"M6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium (inherited from the design): the answer form and labels.jsonl hold one delivering pull request number, though one issue can need several pull requests; with several, the mark 'finished an already open pull request' depends on which one is written.","refs":[],"citations":[{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md","line_start":85,"line_end":85},{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md","line_start":109,"line_end":109},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":132,"line_end":132}]}
{"id":"M7","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Note: section 4 is copied word for word and will say plan.md holds 'the owner's answers to section 9', though four answers are Decide's and one is the coordinator's.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":76,"line_end":76},{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md","line_start":181,"line_end":181}]}
{"id":"M8","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Note: part 8.6 is copied word for word and refers to parts 4.1 and 4.2, which in plan.md are 8.1 and 8.2; no named edit allows the correction.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":134,"line_end":138},{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md","line_start":155,"line_end":155}]}
{"id":"M9","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Note: Task 1 takes the Risks line with 'fewer than 6' in substance, while Task 4 later fails any pass number outside sections 6, 9 and 10 and has no edit for that line.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":35,"line_end":35},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":104,"line_end":104}]}
{"id":"M10","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Note: the Task 7 title says ten made-up case sets but its body lists fifteen.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":145,"line_end":166}]}
{"id":"M11","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: the replacement sentence in section 7 says 'that criterion' after the sentence naming the criterion has been removed.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":116,"line_end":116}]}
{"id":"M12","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: the early stop bullet carries the number twice but the edit instruction is worded for one occurrence.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":116,"line_end":121},{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md","line_start":292,"line_end":292}]}
{"id":"M13","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: section 6 names the quarter limit in pass line 5 and again in the sentence on Decide's answer; the plan defines 'once' as one section and the requirements repeat the number in text that is copied, so no number or outcome changes.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":94,"line_end":104},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":22,"line_end":22},{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md","line_start":233,"line_end":233}]}
{"id":"M14","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: the writing rule asks for made-up numbers from 9001 while copied requirement text keeps its own numbers, and the plan says 'source comments' in one place and 'HTML comments' in another although the claim marker in the definition of T must stay.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":21,"line_end":26},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":43,"line_end":43},{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md","line_start":24,"line_end":24}]}
{"id":"M15","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: the failing-first check asks for FAILED and a non-zero exit code; naming the exact line for the changed copy would make the evidence stronger.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":186,"line_end":192}]}
{"id":"M16","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note (inherited from the design): the saved seconds object lists the issue, timeline, blockers and cross-referenced pull requests but does not name the read of the open pull request list.","refs":[],"citations":[{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md","line_start":82,"line_end":82}]}
{"id":"M17","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note (inherited from the design): the answer form has a field kind for each reader, but the reader objects of labels.jsonl do not store it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md","line_start":132,"line_end":132},{"role":"spec","path":".dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md","line_start":109,"line_end":109}]}
```
