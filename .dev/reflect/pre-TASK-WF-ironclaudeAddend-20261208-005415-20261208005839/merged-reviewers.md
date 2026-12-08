# Merged reviewers verdict (UC-1, addendum plan)

Produced by the merge-executor agent (7 labelled parts), assembled verbatim by the main session. Part 1 was cut off inside M3; Part 2 repeated the rest of M3, so M3 below joins the two.

Verdict: FAIL
Counts: Blocking 3 (M1, M2, M3), Medium 7 (M4 to M10), Note 3 (N1 to N3). Both source cards (V1 analyzer, V2 qa) said FAIL. The merge follows the refactor plan. Orchestrator adjudication: M3 is Blocking (Missing), narrowed to combined review scope.

Plan file (all "plan:N" references): .dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-005415/TASK-WF-ironclaudeAddend-20261208-005415.md

## Findings

| id | grade | location | finding | evidence (file:line) | affected action |
|---|---|---|---|---|---|
| M1 | Blocking (Decision) | plan:82, plan:87 (Task 4, T4.AC3) | Task 4 cannot pass its own check. It prescribes a new ledger sentence starting "The same Ruling recorded from a coordinator's relay...". Its first 20 characters ("The same Ruling reco") equal an existing allow-list entry that already matches the dashboard sentence. The test needs unique entries, exactly one entry per matching line and exactly one hit per entry. A 20-character entry is a duplicate. A longer new entry leaves the existing short entry matching two lines and the new line matching two entries. The only fix is to lengthen the existing entry, and Task 4 forbids that ("change nothing else in that test file"). The entry count is also unsettled: the Task 4 body says "one entry", T4.AC3 says "two new allow-list entries". A line is a site only if it contains "Ruling" or "halt"; matching is a substring test, and a 0-hit entry is stale. If the reworded sentence drops both words, its new entry hits nothing and the test fails. The new example line also matches neither existing example prefix. | tests/skills/test_implement_severity_static.py:326; :429-431 (uniqueness); :441-448 (one entry per line, one hit per entry); :296 (site words); :446-448 (stale entry); :329, :334 (existing example prefixes); src/superclaude/skills/sc-implement-protocol/refs/ledger.md:199 | Task 4, T4.AC3, the severity-static run in T8.AC1 and T9.AC2. V1 f1 + V2 f1 + INV-001 + INV-003 (count part) + V1-advocate round 2 |
| M2 | Blocking (Decision) | plan:115 (Task 7, T7.AC1); sentence prescribed at plan:82 | Task 7 exempts only the clause-(c) definition and requires a negator on every other line naming a coordinator's reply or relay. Task 4's required sentence, "The same Ruling recorded from a coordinator's relay of the person's own confirmation...", is not the definition and has no negator, so the relay scan fails on text Task 4 mandates. The other new relay lines pass only through incidental negators: "never" at WORKER-CONTRACT.md:59, :67, :453; "never-counts" at :61; "not acceptance" and "never counting" at qa.md:254. The scan therefore no longer says what its comment claims (V1 note 7, folded in). The Halt row at qa.md:248 has no negator and passes only because the plan words it "coordinator's specific relay", which the regex does not match; "coordinator's relay" there would fail. The clause (c) definition at :60 has no negator and needs the exemption, but the plan does not say which line the exemption keys on. | tests/skills/test_confirmation_channels.py:46-48; :47 (pattern); :48 (negators); :173-179 (scan of contract, QA reference, ledger); src/superclaude/core/WORKER-CONTRACT.md:59, :60, :61, :67, :453; src/superclaude/skills/sc-implement-protocol/refs/qa.md:248, :254 | Task 4 sentence, Task 7, T7.AC1, targeted validation in Task 9. V2 f2 + V1 note 7 + INV-002 |
| M3 | Blocking (Missing) | plan:19 (Constraints); Tasks 1-9 | The plan names an independent final review but not the review contract in the source: independent per-task reviews by fresh read-only reviewers, then a final review covering the merge commit and the follow-up together. The orchestrator narrowed the grade to the combined scope: /sc:implement already supplies fresh per-task subagent reviews, but its managed final review checks delivery files against the plan and its constraints, not the earlier merge commit 9f048cc63. No Constraint or acceptance criterion states the combined scope. | source.md:30 (combined scope required); src/superclaude/skills/sc-implement-protocol/refs/qa.md:311 (final review scope), :315-317 (fresh subagent reviews), :224, :317; plan:19 | Accepting per-task completion and authorizing the follow-up commit after the final review (Task 9). V2 f3 + INF-020 coverage row + orchestrator adjudication (invariant-probe.md) |
| M4 | Medium | plan:115 (Task 7 edit list) | Task 7 lists tests and constants to update but omits the pin "the person's dashboard response as WC-3 defines it". Task 2 rewrites that phrase into "...dashboard response, or the coordinator's relay of the person's approval, each as WC-3 defines it", so the pin breaks. Task 7 depends only on Task 3, not on Task 2. T7.AC1 and T9.AC2 require the file to pass, so an executor who runs the test finds it; recoverable by the plan's own rule to replace intentionally changed pins. The probe labelled this HIGH; graded Medium by orchestrator adjudication. | tests/skills/test_confirmation_channels.py:95 (test_a_dashboard_response_counts_everywhere_the_person_confirms); src/superclaude/core/WORKER-CONTRACT.md:67 | Task 7 edit list. V1 f2 + INV-007 + INV-011 (resolved by repair list) |
| M5 | Medium | plan:54 (Task 2 body) vs plan:58 (T2.AC2) and Task 8 | The Task 2 body merges the two sentences of the Plan approval bullet into one, joined by "; and reading a dashboard response or a relay in this flow is a code follow-up (...)", lowercase "reading" with brackets instead of a colon. T2.AC2 and Task 8 pin "Reading a dashboard response or a relay in this flow is a code follow-up" with a capital R, and the existing test is case-sensitive. An executor who follows the body literally fails the plan's own pin. | tests/skills/test_worker_contract.py:5918 (also :5917); src/superclaude/core/WORKER-CONTRACT.md:453 | Task 2 wording and the T2.AC2 / Task 8 pin. V1 f3 + INV-007 (second defect) |
| M6 | Medium | plan:33 (Task 1, Scope bullet) and plan:138 (Task 9) | After the edit the Scope bullet says a relay counts "wherever this contract asks for the person's go". The unchanged S14 rule says only a later human record in the worker's transcript settles a terminal ask, and a coordinator message settles nothing. The plan explains how they read together only in ./artifacts/addendum-decisions.md, which no coordinator reads at run time. The source orders S14 unchanged, so this is not drift, but the carve-out can be written inside WC-3. The tension also reaches the lines that say only the person's yes in chat starts closeout or allows archive and retire; the Task 9 place list names none of :148, :150, :458, :463. | src/superclaude/core/WORKER-CONTRACT.md:61, :148, :150, :174, :328, :458, :463; tests/skills/test_worker_contract.py:5437, :5472 | How a coordinator handles a terminal ask after the change; Task 1 Scope bullet; Task 9 place list. V1 f4 + INV-005 + X-002 |
| M7 | Medium | plan:31 (Task 1, Ruling-halt bullet) | The plan adds "the coordinator then relays it, as clause (c) says, to the agent that records it", which the source does not ask for (R1 asks only for the own-reply versus relay reason). The bullet keeps "the agent in that session records the Ruling line", so it names two recorders when the person speaks in the coordinator's session. The "because" reason for never asking also weakens: once a relay is acceptance, "a coordinator's own reply is not acceptance" no longer fully explains why a Ruling halt is never asked. | src/superclaude/core/WORKER-CONTRACT.md:59, :64 | Who records a Ruling given in the coordinator's chat. V1 f5 |
| M8 | Medium | plan:138, plan:143 (Task 9, T9.AC3) | Task 9 says to stage after the last edit, then record the status in ./artifacts/final-state.log, while T9.AC3 requires the log to show no untracked or unstaged entry under the task directory. Writing the log creates a new untracked file, so the recorded status can be true only if the log is written first or staged again afterwards without another write. The plan does not forbid that, so it is not forced failure (V2's advocate conceded after round 2; both advocates ended at Medium), but the finalization sequence and the file list the check covers are unstated. | plan:138, plan:143 | Truthful final-state evidence and T9.AC3. V2 f4 + C-004 (graded Medium, round 2) |
| M9 | Medium | plan:115-120 (Tasks 7, 8, T8.AC2); Tasks 5, 6, 9 | Restatements of the rule that no test pins: no test reads the SKILL.md E-NO-RULING row or pins qa.md:217, :248, :256, the ledger.md:68 relay provenance, HOW-WE-WORK.md:114 or the three docs/architecture lines. T8.AC2 lists mutation targets only in the contract, WC-17, the Plan approval bullet and qa.md:254, so removing the relay from any other restatement passes every test. Also src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md:30 ("A person answers in chat, by a dashboard response or through the coordinator relay.") states the channel list with no quote or exact-scope requirement and is named by no task or decisions-list entry. | tests grep for "E-NO-RULING", "Halt table", "clear user confirmation", "specific relay" finds no reader; SKILL.md:42; qa.md:217, :248, :256; ledger.md:68; HOW-WE-WORK.md:114 (both mirrors); docs reference lines :720, :725, :2207; return-contract.md:30; plan:130 | Whether the planned tests can detect loss of the relay wording; whether return-contract.md:30 is consciously left. INV-010 + INV-006 + V1 coverage note |
| M10 | Medium | Tasks 7 and 8 Depends-on; Tasks 1 and 2 wording | Task 7 depends only on Task 3, but its relay scan reads WORKER-CONTRACT.md (Tasks 1, 2) and qa.md and ledger.md (Tasks 3, 4). Task 8 depends only on Task 7, but T8.AC1 runs the severity-static test that reads Task 4's output. The gates are green only in numeric order. A guard bars "peer" (any case), "WC-18" and "WC-19" from the first WC-3 and WC-17 lines, where Tasks 1 and 2 add relay wording; the plan does not mention it. | tests/skills/test_worker_contract.py:1785-1797; src/superclaude/core/WORKER-CONTRACT.md:67; tests/skills/test_confirmation_channels.py:173-179 | Execution order of the gates; wording of the WC-3 and WC-17 lines. INV-008 + INV-004 |
| N1 | Note | plan:44 (T1.AC5) | "Hunks only inside the lines of the WC-3 block" is false as written: git diff adds 3 lines of context around each change, and the context reaches lines 56-58 and 66-68. The intended meaning is "changed lines only". | src/superclaude/core/WORKER-CONTRACT.md:56-68 | Wording of the T1.AC5 check. V1 f6 |
| N2 | Note | artifacts/coverage-matrix.md:14 | The matrix samples requirements, not every requirement-bearing span. Its QA-reference row omits relay provenance and the single-line constraint; its routing-guide row omits checking other relay mentions; its test row omits preservation of unchanged checks and equivalent replacement of intentionally changed pins. The plan covers them, so this is traceability, not missing scope. | source.md:17, :19, :21; artifacts/coverage-matrix.md:14, :16, :18; plan:70-71, :93, :115-120 | Reading the coverage score as a full inventory. V2 f5 (C-010) |
| N3 | Note | plan:143 (T9.AC3) | T9.AC3 names four WC-3 related files, but about 16 files change. After the staging step, git diff --quiet compares the index with the working tree, so it exits 0 whatever was edited and shows neither that the edits are staged nor that they match the merge commit. | plan:143 | Strength of the T9.AC3 check. INV-003 |

## Recommendations (repair brief)

All entries edit the plan file `.dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-005415/TASK-WF-ironclaudeAddend-20261208-005415.md`. Only R-001 to R-003 (the Blocking items) are applied in Wave 4R. R-004 to R-013 are recorded and not applied (see "Not repaired by design").

### R-001: Make Task 4's ledger sentence and allow-list count pass the severity-static test (fixes M1)
- File: the plan file above
- Change: In Task 4, reword the new ledger sentence (plan:82) so that it does not start with "The same Ruling reco". Word it so that it either avoids the words "coordinator's relay", or contains a negator word from the scan list (never, not acceptance, is not, not count), so the relay scan (M2) also passes. Keep "change nothing else in that test file" and do not lengthen the existing entry at test_implement_severity_static.py:326. Add one sentence to Task 4: the number of new allow-list entries must equal the number of new ledger lines that contain "Ruling" or "halt", each new entry must match exactly one line, and a new line without either word needs no entry. Then make the Task 4 body (currently "one entry") and T4.AC3 (currently "two new allow-list entries") give that same number.
- Verifier: Read Task 4 and T4.AC3 and confirm the new sentence does not begin with "The same Ruling reco", the entry count in the body equals the count in T4.AC3, and the count equals the number of new ledger lines containing "Ruling" or "halt".
- Linked findings: M1, M2 (shared sentence), INV-001, INV-003
- Priority: P1 (Blocking)

### R-002: Make Task 7's relay scan and the relay lines agree (fixes M2)
- File: the plan file above
- Change: In Task 7 (plan:115), after the sentence that exempts the clause-(c) definition, add: the exemption keys on the clause (c) definition line in src/superclaude/core/WORKER-CONTRACT.md (the line at :60, by its text anchor "(c)"), and every other new line that names a coordinator's reply or relay must contain a negator from the scan list or avoid the phrase "coordinator's relay". Add that the Task 4 ledger sentence is the one new line that must meet this, as repaired by R-001, and that the Halt row at qa.md:248 (Task 3) keeps the wording "coordinator's specific relay" or adds a negator. Add to T7.AC1 that the scan run passes with no change to the scan's logic other than the clause-(c) exemption.
- Verifier: Read Task 7, T7.AC1 and Task 3 and confirm that the exemption line is named, and the Task 4 sentence and the qa.md:248 row each have a stated way to pass the scan.
- Linked findings: M2, M1, INV-002, V1 note 7
- Priority: P1 (Blocking)

### R-003: Carry the combined review scope into the plan (fixes M3)
- File: the plan file above
- Change: In the plan's Constraints (plan:19, next to the independent final review sentence) add: the final independent review covers the merge commit 9f048cc63 and this follow-up together, not the follow-up alone; per-task reviews by fresh reviewers are the executor's own and are stated once. In Task 9's acceptance criteria add one criterion with the same statement: the final review's scope names commit 9f048cc63 and the follow-up diff, and the review result is recorded in the Task 9 final-state record.
- Verifier: Grep the plan for "9f048cc63" and confirm it appears in both the Constraints and a Task 9 acceptance criterion, and that the per-task review statement appears once.
- Linked findings: M3, INF-020
- Priority: P1 (Blocking)

### R-004: Add the broken pin to Task 7 (fixes M4)
- File: the plan file above
- Change: In Task 7's edit list (plan:115) add the pin "the person's dashboard response as WC-3 defines it" at tests/skills/test_confirmation_channels.py:95 (test_a_dashboard_response_counts_everywhere_the_person_confirms), to be replaced by the WC-17 wording Task 2 writes; or add Task 2 to Task 7's Depends-on.
- Verifier: Grep the plan for ":95" or the quoted phrase in Task 7.
- Linked findings: M4, INV-007, INV-011
- Priority: P2 (Medium; not applied in Wave 4R)

### R-005: Align Task 2's Plan approval wording with the capital-R pin (fixes M5)
- File: the plan file above
- Change: In Task 2's body (plan:54) keep the Plan approval bullet as two sentences and start the second with "Reading a dashboard response or a relay in this flow is a code follow-up" (capital R, as pinned at test_worker_contract.py:5918), instead of the lowercase "; and reading ..." join.
- Verifier: Grep the plan for "; and reading" (should be absent) and confirm T2.AC2 and Task 8 use the same capital-R text.
- Linked findings: M5, INV-007
- Priority: P2 (Medium; not applied in Wave 4R)

### R-006: Scope the S14 and person's-yes lines (fixes M6)
- File: the plan file above
- Change: In Task 1 (Scope bullet, plan:33) add a clause that the S14 pending-ask rule is unaffected, and extend it to WORKER-CONTRACT.md :148, :150, :458 and :463 (the lines pinned at test_worker_contract.py:5437 and :5472). Add those four line numbers to the Task 9 place list (plan:138) and the decisions record.
- Verifier: Grep the plan for ":148", ":150", ":458", ":463".
- Linked findings: M6, INV-005
- Priority: P2 (Medium; not applied in Wave 4R)

### R-007: Name one recorder in the Ruling-halt bullet (fixes M7)
- File: the plan file above
- Change: In Task 1 (plan:31) delete "the coordinator then relays it, as clause (c) says, to the agent that records it", or reword so the agent in that session is the only recorder; keep the source's own-reply versus relay reason as the sole "because" for never asking.
- Verifier: Read plan:31 and confirm one recorder is named.
- Linked findings: M7
- Priority: P2 (Medium; not applied in Wave 4R)

### R-008: Give Task 9 a finalization order that includes the log (fixes M8)
- File: the plan file above
- Change: In Task 9 (plan:138) order the steps: write the ./artifacts/final-state.log content, run git add .dev/tasks, then take the status check without writing to the task directory again; state that no task-directory write follows the last git add. Replace the "four WC-3 related files" list in T9.AC3 with the actual changed files.
- Verifier: Read Task 9 and confirm the log is written before the last git add.
- Linked findings: M8, N3
- Priority: P2 (Medium; not applied in Wave 4R)

### R-009: Pin or consciously leave the unpinned restatements (fixes M9)
- File: the plan file above
- Change: In Task 8 and T8.AC2 (plan:130) add mutation targets for SKILL.md:42, qa.md:217, :248, :256, ledger.md:68, HOW-WE-WORK.md:114 and the three docs lines, or state in the decisions record that they are unpinned. Name src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md:30 in a task or in the decisions list as left unchanged on purpose.
- Verifier: Grep the plan for "return-contract.md".
- Linked findings: M9, INV-010, INV-006
- Priority: P2 (Medium; not applied in Wave 4R)

### R-010: Fix the Depends-on order and add the guard words (fixes M10)
- File: the plan file above
- Change: Add Tasks 1, 2 and 4 to Task 7's Depends-on and Task 4 to Task 8's. In Tasks 1 and 2 add: the first WC-3 and WC-17 lines must not contain "peer" (any case), "WC-18" or "WC-19" (test_worker_contract.py:1785-1797).
- Verifier: Read the two Depends-on lines and grep the plan for "WC-18".
- Linked findings: M10, INV-008, INV-004
- Priority: P2 (Medium; not applied in Wave 4R)

### R-011: Reword T1.AC5 (fixes N1)
- File: the plan file above
- Change: In T1.AC5 (plan:44) replace "Hunks only inside the lines of the WC-3 block" with "Changed lines only inside the lines of the WC-3 block".
- Verifier: Grep the plan for "Hunks only".
- Linked findings: N1
- Priority: P3 (Note; not applied in Wave 4R)

### R-012: Mark the coverage matrix as a sample (fixes N2)
- File: the plan file above
- Change: Where the plan cites artifacts/coverage-matrix.md, add that the matrix is a sample of requirement spans, not the full inventory, and that no gate keys on it alone.
- Verifier: Read the sentence that cites the matrix.
- Linked findings: N2
- Priority: P3 (Note; not applied in Wave 4R)

### R-013: Strengthen the T9.AC3 file check (fixes N3)
- File: the plan file above
- Change: In T9.AC3 (plan:143) list all changed files instead of "the four WC-3 related files", and replace the git diff --quiet check by one that compares staged names, for example git diff --cached --name-only, with the expected list.
- Verifier: Read T9.AC3.
- Linked findings: N3, INV-003
- Priority: P3 (Note; not applied in Wave 4R)

## Not repaired by design

A Wave 4R reviser repairs only the Blocking findings (M1, M2, M3). It must not touch these Medium and Note items:
- Medium: M4, M5, M6, M7, M8, M9, M10
- Note: N1, N2, N3

## Merge log

| Refactor-plan change | Produced |
|---|---|
| Change 1 (V1 f1 + V2 f1 + INV-001, Blocking) | M1 in Findings (INV-003 count part included); R-001 |
| Change 2 (V2 f2, V1 note 7, INV-002, Blocking) | M2 in Findings; R-002 |
| Change 3 (V2 f3, Blocking Missing, narrowed) | M3 in Findings; R-003; header adjudication line |
| Change 4 (V1 f2 to f5, INV-005, INV-007, INV-010, INV-006, INV-008, V2 f4, Medium) | M4 to M10 in Findings; R-004 to R-010 |
| Change 5 (V1 f6, V2 f5, INV-003, Note) | N1 to N3 in Findings; R-011 to R-013 |
| "Changes NOT being made" | V2's Blocking grade for the final-state log ordering not adopted (M8 stays Medium); per-task fresh-review gap not adopted (M3 narrowed to the combined scope); INV-007 graded Medium (M4) |
| Sections 3 and 4 of the brief | "Not repaired by design" and this log |

End of merged verdict (Part 1 as first sent, plus Parts 2/7 to 7/7).
