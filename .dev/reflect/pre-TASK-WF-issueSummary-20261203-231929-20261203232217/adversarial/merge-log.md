# Merge log (second review, issue 823)

Base: variant 3 (`variant-3-original.md`). Plan executed: `refactor-plan.md`, Changes #1 to #8. Output: `merged-verdict.md`.
All paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-823/.dev/reflect/pre-TASK-WF-issueSummary-20261203-231929-20261203232217/adversarial/`.

## Per-change execution

| # | Plan change | Status | Finding ids produced | Before / after |
|---|---|---|---|---|
| 1 | Keep V3 R3-1 as Blocking (Missing); merge V1 R1-1 and probe INV-001 to INV-004 into it with the V3 and V1 fix text | Applied | M2-1 | Before: R3-1 (Blocking, V3) and R1-1 (Medium, V1) as separate rows. After: one row M2-1, Blocking (Missing), HIGH; fix text is the re-runnable Task 9 (pull request listing with state, `gh pr diff <n> --repo IronbellyOrg/IronClaude --name-only`, open, two-open or merged-only, and none cases, `./artifacts/task9-pending.md`, re-run after the push with its own check). |
| 2 | Drop R3-2 and R1-6 as separate Mediums; keep one Note for the M-16 residue and the "Tasks 6 to 9 did not start" wording | Applied | N2-1 | Before: R3-2 Medium, R3-7 Note, R1-6 Note. After: one Note, LOW. R3-2's Medium grade and the "pushes nothing" demand go to "Rejected after debate". |
| 3 | Add V2 QA-1 as Blocking (Decision) | Applied | M2-2 | Added from variant 2; grade Blocking (Decision), HIGH; fix text scopes the count to lines starting "Runbook rewrite for issue 823:" and pins line 93. |
| 4 | Add V1 R1-3 as Medium (record line cites) | Applied | M2-5 | Added from variant 1; Medium, MEDIUM. |
| 5 | Add V1 R1-4 as Medium consumer-unknown | Applied | M2-6 | Added from variant 1; grade "Medium (consumer-unknown)", label LOW (as on the card and as the task fixed). |
| 6 | Add V2 QA-2 and V1 R1-5 as one Medium | Applied | M2-3 | Before: QA-2 Blocking (Decision), R1-5 Note. After: one Medium, MEDIUM. QA-2's Blocking grade is listed under "Rejected after debate". |
| 7 | Keep V3 R3-3; merge R3-4 with V1 R1-2 as Medium | Applied | M2-7 (R3-3), M2-4 (R3-4 with R1-2) | Both Medium, MEDIUM. |
| 8 | Carry INV-004 as an unaddressed invariant; list INV-005, INV-006, R1-7, R3-5, R3-6, QA-3 as Notes | Applied | N2-2 (R1-7, R3-5, R3-6), N2-3 (QA-3), N2-4 (INV-005), N2-5 (INV-006); INV-004 in `## Unaddressed invariants` | Four Notes, LOW; INV-004 (HIGH, UNADDRESSED) carried with the BLOCKED_BY_INVARIANTS note. |

"Changes NOT Being Made" (C-003 grade, C-007 as Medium, "pushes nothing") are recorded under `### Rejected after debate`. Nothing was skipped.

## Post-merge validation

Counts were taken from the written table with grep on the rows `| M2-n |` and `| N2-n |`.

| Check | Result |
|---|---|
| Heading hierarchy | PASS. `#` Merged review verdict; `##` Findings, Coverage verdict, Finding counts, Unaddressed invariants, Debate result, in the order requested; `###` Rejected after debate sits under Findings, below the table. No level skipped. Each section has a `<!-- Source: ... -->` tag; a provenance header comment opens the file. |
| Each of M2-1 to M2-7 and N2-1 to N2-5 appears once as a table row | PASS. 12 rows, each id once; every row has 7 columns. |
| Counts equal the table | PASS. Table: Blocking 2 (M2-1, M2-2); label HIGH 2 (M2-1, M2-2); Medium grade 5 (M2-3 to M2-7); Note 5 (N2-1 to N2-5). The `## Finding counts` section states the same. |
| No invented citation | PASS with one exception below. Every location string was searched in the reviewer cards, the variant files, the probe, the round-2 files, `diff-analysis.md`, `refactor-plan.md` and `t1-card.md`; each was found there. The plan file itself was not re-read, so plan line numbers are as the cards cite them. |

## Mismatches and observations (reported, not fixed)

1. The literal string `plan:104-105` is not in any card or debate file. It comes from the task's text for M2-3. The files say `plan:104` (round-2-v1, round-2-v3, refactor-plan) and `plan:103-105` (round-2-v2). I kept the task's wording in M2-3 and in "Rejected after debate". The citation falls inside the range the debate files cite, but it is not verbatim.
2. Change #3's rationale "(70, 85, 85)" does not match `round-2-v1.md`, `round-2-v2.md` and `round-2-v3.md`: those give C-002 as 80 (V1), 85 (V2), 85 (V3). 70 is the Round 1 figure for all three. The verdict does not quote these numbers.
3. `## Unaddressed invariants` lists only INV-004, as the task fixed. The probe also lists INV-001 to INV-003 (MEDIUM) and INV-005, INV-006 (LOW) as UNADDRESSED. They are folded into M2-1 (INV-001 to INV-003), N2-4 (INV-005) and N2-5 (INV-006), so they are not lost. Whether they should also appear in that section is for the orchestrator.
4. "convergence_score 1.0 (17 of 17 diff points agreed after Round 2)" is taken from the task. `diff-analysis.md` confirms total_diff_points 17, but none of the files read carries a per-point agreement tally for Round 2 (the transcript holds Round 1 only; the Round 2 files give grades for C-001, C-002, C-003 and C-007).
5. M2-4's consequence text offers two fixes, taken from R1-2 and R3-4; the debate (V3 Round 2: "plan:53 is satisfiable without a code change") did not choose one.
6. The N2-4 consequence ("say where the decision 3 name goes relative to the prefix") is my wording of INV-005, which gives no fix text.
