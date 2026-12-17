# Scoring, Pass 2 (reverse order: Variant 2 evaluated first, then Variant 1)

Judge: independent pass-2 judge; the pass-1 output was not looked for or read.
Variant 1 = reviewer-1 card (analyzer persona), `variant-1-original.md`. Variant 2 = reviewer-2 card (qa persona), `variant-2-original.md`.
"V1:NN" and "V2:NN" are line numbers of those card files. "plan:NN" is a line of `TASK-WF-issueSummary-20261201-052035.md`.
Method: `~/.claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md` (A.1 to A.3), with the fixed definitions from the dispatch prompt. Ground truth for correctness: the final grades in `debate-transcript.md` (Round 2 final grades and the Scoring Matrix).

Spot checks made in the repo for this pass (Read/Grep only): `commands.py:222-281` (the `--run`, `--root` options and the bound-Run, then ledger, fallback, as both cards say); `report.py:610-612` (`render` runs every `SECTIONS` block, as V1:31 says); `test_report.py:327-340` (fixture rows U1 and U2 carry SP16 and WC13, not the no-contract note, as V1:30 says); `test_probes_allowlist.py` (tests at 1224, 1242, 1312, 1615; V2:36's 1311 and 1614 are the decorator lines just above, so they resolve).

## Quantitative

| Metric (weight) | Variant 1 numbers | Variant 1 | Variant 2 numbers | Variant 2 |
|---|---|---|---|---|
| Requirement coverage RC (0.30) | 7 of 7 targets: Task 1 (R1, V1:15), Task 2 (R1, V1:15; F4 disposition, V1:27), Task 3 (F2 disposition, V1:25), Task 4 (R3 on plan:64, V1:17; F3 disposition, V1:26), Task 5 (checked "fully adherent", V1:36, with "collector bounds" checked, V1:40), Task 6 (R2, R4, V1:16, :18), Constraints (R3 on plan:21, V1:17) | 1.000 | 7 of 7: Task 1 (F1, F11, V2:15, :25), Task 2 (F1, F8, F14; checked claims V2:31-32), Task 3 (F7, V2:21; V2:34), Task 4 (F5, V2:19; V2:37), Task 5 (F6, V2:20; V2:35), Task 6 (F2, F3, F4, F9), Constraints (INF-006/010/012/016 readings of plan:19, :20, :23, V2:42; F9 on plan:22) | 1.000 |
| Internal consistency IC (0.25) | 41 scorable claims; 3 contradictions: Task 4 "fully adherent" (V1:36) vs R3 on plan:64 (V1:17) [X-003]; R3 "Drift" (V1:17) vs "a plan contradiction, not ... regressed" (V1:20) [X-004]; "Blocking" labels vs severity column MEDIUM/HIGH and "four blocking findings" (V1:9, :15-18) [S-001, counted once]. 1 - 3/41 | 0.927 | 76 scorable claims; 0 contradictions found (header count 2 Blocking / 8 Medium / 4 Notes at V2:9 matches F1-F14; V2:42 agrees with F1 and F13; V2:46 lists F3 as an addition and leaves "the Medium findings" optional, read as the remaining ones). 1 - 0/76 | 1.000 |
| Specificity SR (0.15) | 57 substantive statements with an indicator: 55 concrete (file:line, line numbers, counts), 2 vague ("it may sweep", V1:16; "useful for comparable scope", V1:24). 55/57 | 0.965 | 74: 71 concrete, 3 vague ("may not meet", V2:15; "probably ... likely", V2:21; "may be a dispatched worker ... could run", V2:23). 71/74 | 0.959 |
| Dependency completeness DC (0.15) | 37 references (plan, source, code lines; R numbers; Tier 1 F labels excluded as external); 37 resolve | 1.000 | 88 references (plan, source, analysis, code lines; F numbers; INF and T1 labels excluded as external); 87 resolve; 1 does not hold what the card says: `test_sweep_command.py:162-168` "check that sentences are present" (V2:19), confirmed as a slip in the debate citation re-check | 0.989 |
| Section coverage SC (0.15) | 4 H2 sections (Deviations; Disposition of Tier 1 findings; Adherence summary; Notes and limits); max 4 | 1.000 | 3 H2 sections (1. Findings; 2. Unmatched rows; 3. Recommended action); 3/4 | 0.750 |

| | Variant 1 | Variant 2 |
|---|---|---|
| RC x 0.30 | 0.3000 | 0.3000 |
| IC x 0.25 | 0.2317 | 0.2500 |
| SR x 0.15 | 0.1447 | 0.1439 |
| DC x 0.15 | 0.1500 | 0.1483 |
| SC x 0.15 | 0.1500 | 0.1125 |
| **quant_score** | **0.976** | **0.955** |

## Qualitative

Claim-Evidence-Verdict applied to each criterion; MET only with a cited card line. Grade-class mapping used for Correctness: a stated finding the debate showed false, or a weak support the debate withdrew, fails criterion 1; a grade a full class away from the agreed grade (Blocking / Medium / Note) fails criterion 3.

### 1. Completeness

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|---|---|---|---|---|
| 1. Covers all explicit requirements (7 audit targets) | MET | All 7 covered (see RC row): R1 V1:15, R2 V1:16, R3 V1:17, R4 V1:18, V1:25, V1:36 | MET | All 7 covered: F1 V2:15, F2 V2:16, F5 V2:19, F6 V2:20, F7 V2:21, V2:42 (Constraints rows) |
| 2. Edge cases and failure scenarios | MET | R4 blocked outcome vs bullet 2 (V1:18); F4 empty section, `report.py:328-345` (V1:27) | MET | F8 "when every unknown row carries the note" (V2:22); F2 ledger with several Runs (V2:16) |
| 3. Dependencies and prerequisites | MET | "Task 2 depends only on Task 1 at line 40" (V1:15) | MET | "Task 2 depends only on Task 1 existing, not on the owner's answer" (V2:15) |
| 4. Success / completion criteria | MET | Verdict "FAIL — four blocking findings" (V1:9) and the four fixes needed (V1:42) | MET | Verdict (V2:9) and "Before execution add: ..." (V2:46) |
| 5. States what is out of scope | MET | "No shell commands, tests, live sweeps or writes were performed. Live Run availability and historical baseline contents were not verified." (V1:40) | MET | "Not checked: whether the captured fixture world ... and which Run the Orca terminal is bound to. No tests were run." (V2:48) |
| **Subtotal** | **5/5** | | **5/5** | |

### 2. Correctness

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|---|---|---|---|---|
| 1. No factual errors | NOT MET | Cites `source.md` line 26 as requiring the gate (V1:15); the debate (Round 2 sycophancy check (a), A-001 row of the Scoring Matrix) showed line 26 binds no Task | NOT MET | Same source-line-26 support (V2:15); "the root decides which transcript folders are read" (V2:16) withdrawn as overstated (V2 rebuttal point 5); `test_sweep_command.py:162-168` mischaracterised (V2:19) |
| 2. Approaches feasible within constraints | MET | Fixes: "resolve the owner gate, select and disclose the live scope explicitly, preserve the guard-refused exception, and separate successful-run acceptance from blocked acceptance" (V1:42); debate adopted all four | MET | "add 'Task 2 starts only after the owner confirms in chat' plus a branch for 'wording not retained'" (V2:15); `--run <id>` (V2:16); "narrowing the Goal is the smaller fix" (V2:20) |
| 3. Grades accurate and terms consistent | NOT MET | R3 graded "Blocking (Decision)" with severity HIGH (V1:17); agreed grade C-003 = Medium. Severity column MEDIUM on Blocking rows (V1:15-16, :18), conceded as S-001/X-001 | NOT MET | F7 Medium (V2:21), agreed C-005 = Note; F9 Medium (V2:23), agreed C-010 = Note; F8 Medium (V2:22), agreed C-012 = Note |
| 4. No internal contradictions | NOT MET | Task 4 "fully adherent" (V1:36) vs R3 targets plan:64, Task 4 (V1:17) [X-003]; Drift vs "not ... regressed" (V1:17, :20) [X-004] | MET | No contradiction found; header counts (V2:9) match the grades of F1-F14 (V2:15-28); IC = 1.000 |
| 5. Claims supported by evidence | MET | Evidence column with file:line on every row, e.g. "`classify.py:273-279` returns finished for a first-line guard refusal" (V1:17) | MET | Citations column on every row, e.g. "commands.py:266-280; source.md:23; baseline 20261117-065633-sweep.md:2" (V2:16); [INFERRED] tags on unconfirmed rows (V2:21, :23) |
| **Subtotal** | **2/5** | | **3/5** | |

### 3. Structure

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|---|---|---|---|---|
| 1. Logical ordering | MET | Verdict (V1:9) → Deviations (V1:11) → Tier 1 disposition (V1:22) → Adherence summary (V1:34) → Notes (V1:38) | MET | Verdict (V2:9) → Findings (V2:11) → matrix rows (V2:40) → Recommended action (V2:44) → not checked (V2:48) |
| 2. Consistent hierarchy, no orphans | MET | One H1 (V1:7), four H2 (V1:11, :22, :34, :38), no orphan H3 | MET | One H1 (V2:7), three numbered H2 (V2:11, :40, :44) |
| 3. Separation of concerns | MET | Deviations, Tier 1 disposition and adherence each in own section (V1:11, :22, :34) | MET | Findings, matrix reading and action each in own section (V2:11, :40, :44) |
| 4. Navigation aids (cross-references) | MET | "as R2" (V1:24), "as R1" (V1:29), "This exposes R3" (V1:32) | MET | "feeds F1", "feeds F2" (V2:26); "(F13)", "(F9)", "(F6)" (V2:42); "(this agrees with T1 F3)" (V2:19) |
| 5. Follows artifact-type conventions | MET | Finding table with Blocking class labels and evidence (V1:13-18) plus deviation-taxonomy category and drift/regression counts (V1:36) | MET | Finding table with one Blocking/Medium/Note grade, consequence and citations per row (V2:13) |
| **Subtotal** | **5/5** | | **5/5** | |

### 4. Clarity

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|---|---|---|---|---|
| 1. Unambiguous language | NOT MET | Each row says "Blocking" in the text and MEDIUM or HIGH in the Severity column (V1:15-18), so the grade of each finding is ambiguous | MET | One grade per row and a matching header count "2 blocking findings, 8 Medium findings, 4 Notes" (V2:9); uncertainty is labelled [INFERRED] (V2:21, :23) rather than left vague |
| 2. Concrete, not abstract | MET | "Make success metadata conditional on a live sweep actually occurring" (V1:18) | MET | "Fix: `uv run superclaude sweep run --run <id> --root /home/coder/workspaces/IronClaude`" (V2:16) |
| 3. Each section has a clear purpose | MET | Headings "Deviations", "Disposition of Tier 1 findings F1-F9", "Adherence summary", "Notes and limits" (V1:11, :22, :34, :38) | MET | Headings "1. Findings", "2. Unmatched rows INF-006 to INF-018 (reviewer's reading)", "3. Recommended action" (V2:11, :40, :44) |
| 4. Terms defined on first use | NOT MET | "Tier 1 findings F1-F9" (V1:22) and "Drift" (V1:15) used without definition; Tier 1 labels are never quoted | NOT MET | "INF-002", "INF-005", "the matrix" (V2:15) and "T1 F3" (V2:19) used without definition |
| 5. Actionable next steps | MET | "Recommendation (reviewer): resolve the owner gate, select and disclose the live scope explicitly, ..." (V1:42) | MET | "Before execution add: an owner-confirmation gate ... `--run <id>` ... a measurement method ..." (V2:46) |
| **Subtotal** | **3/5** | | **4/5** | |

### 5. Risk Coverage

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|---|---|---|---|---|
| 1. At least 3 risks with probability and impact | NOT MET | Impact stated per row ("The affected outcome is ...", V1:16-18) but no likelihood statement anywhere; searched V1:13-42 | MET | Consequence column on 14 rows (V2:13-28) plus likelihood: "The risk of a break is low" (V2:19), "Owner authorization is required (plan:87), which reduces this risk" (V2:23), "the note likely appears" (V2:21) |
| 2. Mitigation for each risk | MET | R1 gate (V1:42), R2 "select and disclose the live scope" (V1:42), R3 "Narrow the claim" (V1:17), R4 "Make success metadata conditional" (V1:18): all four rows have one | NOT MET | No mitigation for F5, F7, F8, F9, F10 (V2:19, :21-24); V2:46 says "The Medium findings can be fixed in the same pass or left as notes" without fixes |
| 3. Failure modes and recovery | MET | R4: a "correctly blocked execution" is rejected or metadata is invented; recovery: make bullet 2 conditional (V1:18) | MET | F2: "The live comparison can measure the wrong Run or Runs. Fix: ..." (V2:16) |
| 4. External dependencies and their failures | MET | R2: no bound Run means it "may sweep ... every Run in the ledger, or fail despite the intended Run being reachable" (V1:16); "Live Run availability ... not verified" (V1:40) | MET | F2: terminal-bound Run and Run ledger (V2:16); F9: worker contract keeps `/sc:sweep` for the coordinator (V2:23) |
| 5. Validation mechanism for detection | MET | "Adding the planned assertion to the existing JSON test is viable" (V1:25); command-file tests pinned at `test_sweep_command.py:523-532` (V1:26) | MET | "such as git status or a worktree list before and after the run" (V2:18); run `tests/sweep/test_readonly.py` and `test_sweep_command.py` (V2:19) |
| **Subtotal** | **4/5** | | **4/5** | |

### 6. Invariant and Edge Case Coverage

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|---|---|---|---|---|
| 1. Collection boundaries | MET | "The renderer handles an entirely empty unknown section at `report.py:328-345`. Omitting the table or printing an empty table both satisfy grouping." (V1:27) | MET | "when every unknown row carries the note: does the first table print `NO_RECORDS`, an empty table, or nothing?" (V2:22) |
| 2. State interactions across component boundaries | MET | R2: CLI default falls through bound Run, then ledger; root defaults to the current checkout (`commands.py:268-280`, `:235-238`, V1:16) | MET | F2: bound Run or Run ledger, and `--root` default changing what `probes.py` reads (V2:16) |
| 3. Guard-condition gaps | MET | R3: guard-refused branch returns finished before any contract check (`classify.py:273-279`, V1:17); R1: no owner-confirmation guard before Task 2 (V1:15) | MET | F1: Task 2 depends on Task 1 existing, "not on the owner's answer" (V2:15); F10: `_force_unknown` rows keep their own notes (V2:24) |
| 4. Count divergence | NOT MET | No count-mismatch finding; searched R1-R4 (V1:15-18), dispositions (V1:24-32), adherence (V1:36) | MET | "names the Run id (singular) can fail when the ledger supplies several Runs" (V2:16); "(N) does not say whether N counts rows or distinct ids" (V2:28); counts with no measurement method (V2:17) |
| 5. Interaction effects | MET | R3: Task 4's published sentence combined with Task 2's "do not change classification" and the existing exception (V1:17, plan:64) | MET | F6: Task 5 docstring cites the design doc that keeps `min(D, 50)` while the Goal promises no obsolete numbers (V2:20); F10 rule ordering vs group (V2:24) |
| **Subtotal** | **4/5** | | **5/5** | |

### Qualitative summary

| Dimension | Variant 1 | Variant 2 |
|---|---|---|
| Completeness | 5 | 5 |
| Correctness | 2 | 3 |
| Structure | 5 | 5 |
| Clarity | 3 | 4 |
| Risk Coverage | 4 | 4 |
| Invariant and Edge Case Coverage | 4 | 5 |
| **Total met** | **23/30** | **26/30** |
| **qual_score** | **0.767** | **0.867** |

## Edge case floor

| Variant | Dimension 6 score | Floor (>= 1/5) | Eligible as base |
|---|---|---|---|
| Variant 1 | 4/5 | passes | yes |
| Variant 2 | 5/5 | passes | yes |

Floor not suspended (no variant scored 0/5).

## Pass 2 combined

| | quant_score | qual_score | 0.50 x quant | 0.50 x qual | Combined |
|---|---|---|---|---|---|
| Variant 1 | 0.976 | 0.767 | 0.488 | 0.383 | **0.872** |
| Variant 2 | 0.955 | 0.867 | 0.477 | 0.433 | **0.911** |

- Margin: 0.911 - 0.872 = 0.039, which is under 0.05, so the A.4 tiebreaker applies.
- Tiebreaker 1 (debate performance, Scoring Matrix in `debate-transcript.md`): Variant 2 won 13 diff points (S-001, C-001 fix text, C-002, C-006, C-007, C-008, C-009, C-011, C-014, X-001, X-002, X-003, X-004); Variant 1 won 5 (C-003, C-005, C-010, C-012, C-013); S-002, C-004 and A-005 are unresolved and A-001 to A-003 are shared. Not tied: Variant 2 wins.
- **Selected base for this pass: Variant 2** (reviewer-2 card, qa persona). It leads on the combined score and wins the tiebreaker.
- Strengths of Variant 1 to carry into the merge: R3 (Constraints line 21 and the Task 4 sentence are false for guard-refused rows, agreed Medium), R4 (acceptance bullet 2 not conditional on a live run; C-004 grade unresolved), and its Note-level dispositions of the fixture (C-005) and empty-table (C-012) points.
