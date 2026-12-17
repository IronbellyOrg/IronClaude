# Merge Log

## Metadata
- Base variant: Variant 2 (opus alias, reviewer-2 card) at /home/coder/workspaces/worktrees/IronClaude/issue-787/.dev/reflect/pre-issueSummary-20261203224736/adversarial/adversarial/variant-2-original.md
- Incorporated from: Variant 1 (haiku alias, reviewer-1 card) at /home/coder/workspaces/worktrees/IronClaude/issue-787/.dev/reflect/pre-issueSummary-20261203224736/adversarial/adversarial/variant-1-original.md; debate-transcript.md; invariant-probe.md
- Refactoring plan: /home/coder/workspaces/worktrees/IronClaude/issue-787/.dev/reflect/pre-issueSummary-20261203224736/adversarial/adversarial/refactor-plan.md (9 changes, auto-approved 2026-12-04T00:10:00Z)
- Merged output: /home/coder/workspaces/worktrees/IronClaude/issue-787/.dev/reflect/pre-issueSummary-20261203224736/adversarial/merged-output.md
- Merge date: 2026-12-04
- Status: success
- Changes planned: 9; applied: 9; failed: 0; skipped: 0

## Changes Applied

### Change 1: Add finding B1 (from Variant 1, F1)
- Status: Applied
- Before: the base card had no finding on the Task 1 acceptance sentence (reviewer 2 said the planned edit passes the checks but did not read plan:35).
- After: row B1, Blocking (Decision), with the claim text of the plan, citations plan:35, plan:24, plan:37, skill:105, tests:234-244, cmdtests:83-90, raised-by line as given, and the one-line fix `no occurrence of "interrupt" (case-insensitive) outside ## Will Not Do; retain the existing Will Not Do bullets`.
- Provenance tag: Source: Variant 1 F1 (calibrator-confirmed), recorded in the row comment of the Findings section.
- Validation: citations re-read (see Post-Merge Validation). skill:105 is the bullet "Interrupt a worker or answer any of its permission prompts."; tests:234-244 holds the Will Not Do needles and the `interrupt` ban outside the section; cmdtests:83-90 is `check_boundaries`.

### Change 2: Merge finding B2 (both cards, F2 and R2-2)
- Status: Applied
- Before: base R2-2 said "8 files" and proposed `git status --short -- src tests`; Variant 1 F2 proposed a recorded baseline.
- After: one row B2, Blocking (Decision); count corrected to 9 files (re-checked by Glob of .dev/issues/787: 9 entries including analysis/); fix is the orchestrator's `git status --short -- . ':(exclude).dev'` wording with "and the plan package" dropped; the baseline alternative is recorded in the unresolved-conflicts section.
- Provenance tag: Source: V1+V2 (R2-2 base, F2), fix by the orchestrator.
- Validation: plan:87 re-read; the session git status (re-run read-only in this merge) shows the three untracked folders `.dev/issues/787/`, `.dev/reflect/pre-issueSummary-20261203224736/` and `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/`.

### Change 3: Keep finding B3 (Variant 2, R2-1)
- Status: Applied
- Before: R2-1 offered three fixes, including `pytest.raises(..., match=<deny message>)`, and said the allowed-table check "raises first".
- After: row B3, Blocking (Decision); the `match=` option removed (both messages name the file and command, plan:46 and plan:59); "raises first" replaced by "the allowed-table check of Task 2 alone rejects them" and "the order is not fixed by plan:59"; fix as given in the plan. The plan's rationale lines plan:62 and plan:75 are in the claim and in the citation list.
- Provenance tag: Source: Base V2 R2-1.
- Validation: plan:46, 59, 62, 75, 82, 85 re-read; the claim agrees with the text of each.

### Change 4: Re-grade R2-5 to Medium (finding M1)
- Status: Applied
- Before: R2-5, Note, "loosely worded".
- After: row M1, Medium; claim states that the literal rule at plan:46 yields the word with its closing backtick and comma for startw:6 and skill:61, that the new SKILL.md table rows are scanned too, and that plan:49 forces the right outcome; fix as given. The pipe token in the fix is written `\|` so the table cell does not split.
- Provenance tag: Source: Base V2 R2-5, grade by the debate (C-006, INV-009).
- Validation: startw:6, skill:61 and loader:17 re-read (the loader line has `2>/dev/null`).

### Change 5: Keep R2-3 as Note N1 (both cards)
- Status: Applied
- Before: R2-3, "the test must add 11 rows".
- After: row N1, Note; 13 rows in total, 11 added, distinct and not on the deny list (INV-005); citations plan:72, plan:46, plan:30.
- Provenance tag: Source: V1+V2 (C1, R2-3), probe INV-005.
- Validation: plan:30 states two rows; plan:46 states the cap above 12; plan:72 states the thirteenth row.

### Change 6: Add probe notes N2 to N5
- Status: Applied
- Before: not present in either card.
- After: rows N2 (INV-004), N3 (INV-008), N4 (INV-011), N5 (INV-002), each marked "raised by the probe". The plan gives the content of each note but no separate fix line for N1 to N5, so each fix cell restates the corrective action in the plan's own note text (presence assert; add the two suites to the pytest lists; case-insensitive and relative path; reword plan:87).
- Provenance tag: Source: Probe.
- Validation: tests:51-54 confirms `_section` uses `text.index`; dual:50-63 and wctest:2801-2805 re-read and confirmed to read skill text.

### Change 7: Dropped-findings section
- Status: Applied
- Before: R2-4, R2-6 and R2-7 sat in the base table as Notes; Variant 1 carried Drift and Regression labels.
- After: section "Dropped as not real" with four items and one reason each; none of them appears in the Findings table (N4 is a different point from R2-4, and the dropped row says so).
- Provenance tag: Source: Debate (C-005, C-007, C-008) and Base V2.
- Validation: source:21, 28, 31 and plan:19, 30-32 re-read for R2-6; plan:22, contract:175, contract:177 re-read for R2-7; plan:59, plan:62 re-read for R2-4.

### Change 8: "Checked and found sound" list
- Status: Applied
- Before: two separate lists, one per card.
- After: one list in three groups (base card, other card, debate-verified), base line numbers kept; V1's four items and the debate-verified items added; cites added where re-read in this merge.
- Provenance tag: Source: V1+V2 and Debate.
- Validation: the four lowercase command hits re-checked by a read-only search of the skill folder (skill:61, startw:6, watch:6, loader:17; no other hit, templates have none); guideload:78-82 confirms the count is of the loader script text.

### Change 9: Verdict and header
- Status: Applied
- Before: base header said "2 blocking findings with one-line fixes, 5 notes".
- After: header with plan, grounding root, base variant, debate depth standard, rounds 2 plus probe, convergence 0.88, author classes and run notes; unresolved conflicts C-002 (fix choice) and C-006 (grade) with the orchestrator's reasons; `Verdict: FAIL (3 Blocking findings: B1, B2, B3; 1 Medium: M1; 5 Notes: N1 to N5)`.
- Provenance tag: Source: Orchestrator and Debate.
- Validation: counts match the table (3 Blocking, 1 Medium, 5 Notes).

## Deviations from the plan (all minor, for the orchestrator)
1. The base card's "all 41 lines of source.md re-read" became "source.md was re-read in full": source.md has 40 lines (wc -l = 40), and the count is not a citation.
2. The plan fixes the three root aliases; the card also needed `cmdtests`, `startup`, `guideload`, `dual`, `wctest`, `startw`, `watch`, `loader`, `source` and `contract`. Each is given once as a full absolute path in the legend, so every table cell is still path:line.
3. B3's citation list is longer than the plan's "Cited" line (plan:46, 59, 82): plan:62, 75 and 85 are added from the plan's own rationale and the base card.
4. N1 to N5 fix cells are worded from the plan's note text (the plan has no separate fix line for them).
5. The Task 1 sound-list line keeps the base card's "remain satisfied by the planned edit". B1 says the edit is fine and the acceptance sentence is wrong, so the two statements agree.

## Post-Merge Validation

### Structural integrity
- Result: PASS
- Heading levels: one H1 (title), H2 sections Legend, Findings, Dropped as not real, Checked and found sound, Unresolved conflicts, Verdict; no skipped levels.
- Required order: provenance comments, header, (legend), findings table, dropped list, sound list, unresolved conflicts, verdict line. All present.
- Table: six columns on every row of the Findings table; ids B1 to B3, M1, N1 to N5 all present; the one pipe inside a cell is escaped.
- Verdict line begins `Verdict: FAIL` and states 3 Blocking findings.

### Internal references
- Total citations (every path:line occurrence in the table, the dropped list and the sound list, counted per occurrence): 84
- Resolved: 84
- Broken: 0
- Method: each cited file was read in this merge (plan; skill SKILL.md; tests; cmdtests; startup; guideload; dual; wctest; startw; watch; loader; source; contract) and each line or range checked against the claim. Specific confirmations: plan:24, 35, 37, 87 as quoted; skill:105 is the Interrupt bullet; skill:61 is the Wave 2 row; skill:23, 38, 53 are the file-table row, the Wave 0 heading and the Waves heading; tests:30 is `MAX_SKILL_LINES = 200`; tests:51-54 is `_section`; tests:234-244, 229-244 are `check_text_rules`; cmdtests:83-90 is `check_boundaries`; startw:6, watch:6 and loader:17 carry the lowercase commands; dual:50-63 names the coordinator SKILL.md and scans text lines; wctest:2801-2805 lists the skills folder among the audit roots; source:21, 28, 31 and contract:175, 177 as described.
- Corrections to citations: none needed. One count corrected (see Deviations 1); the base card's "8 files" was corrected to 9 (plan Change 2).
- Dropped versus table: R2-4, R2-6, R2-7 and the labels do not appear as table rows; no overlap.

### Contradiction re-scan
- Result: no contradiction found.
- Checked pairs: B1 (acceptance sentence wrong) against the sound-list line that Task 1 keeps `check_text_rules` satisfied (the edit passes, the sentence does not; both are stated); B3 (Task 5 fixtures cannot discriminate) against the sound-list line that the coordinator's own `worker-start` is protected by plan:62 and plan:82 (that is the pass side, B3 is the fail side); M1 Medium against the grade in the unresolved list (same grade); dropped R2-4 against N4 (different points, stated in the dropped row); the claim "No other acceptance check fails as written" against B1, B2 (named as exceptions).

## Summary
- Changes planned: 9; applied: 9; failed: 0; skipped: 0
- Findings in the merged card: 3 Blocking (B1, B2, B3), 1 Medium (M1), 5 Notes (N1 to N5); 4 items dropped as not real
- Citations: 84 total, 84 resolved, 0 broken
- Unresolved conflicts: 2 (C-002 fix choice, C-006 grade), both settled by the orchestrator with reasons recorded in the merged card
- Final status: success; verdict FAIL
