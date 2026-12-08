# Diff Analysis: plan-review card comparison (issue 1118, pre-execution reflect)

## Metadata
- Generated: 2026-12-03
- Variants compared: 3
  - Variant 1 = reviewer-1-card.md (analyzer, sonnet class, calibrated 0.78), 9 findings
  - Variant 2 = reviewer-2-card.md (qa, haiku class, calibrated 0.75, model identity unverified), 3 findings
  - Variant 3 = reviewer-3-card.md (refactorer, opus class, calibrated 0.80), 10 findings
- Plan under review: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-072255/TASK-WF-issueSummary-20261203-072255.md; spec: source.md
- Focus: correctness, coverage, deviation-classification
- Total differences found: 18 debate points (S 2, C 7, X 6, A 3) plus 5 unique contributions
- Categories: structural (2), content (7), contradictions (6), unique (5), shared assumptions (3)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|---|---|---|---|---|
| S-001 | Blocking-reason labelling | Inline "Decision:" / "Missing:" in consequence | Inline "Decision:" / "Missing:" | "Blocking (Decision)" in the grade field | Low |
| S-002 | Granularity | 9 findings incl. Notes | 3 findings, Blocking only, no Medium or Note | 10 findings incl. Notes | Medium |

## Content Differences (same plan defect, compared)

| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|---|---|---|---|---|
| C-001 | Task 3 busy window uses `mailbox_arrival` (a read time) | F1 Blocking; fix: compare worker ask time `when` | F1 Blocking; fix: "correct the event" (unspecified) | F1 Blocking; fix: ledger `delivered_at` or ask time, arrival at or after window end | Medium (fix differs) |
| C-002 | Task 7 omits `ADMIT_USD` / `ADMIT_CALLS` | F3 Medium | F2 Blocking (Missing) | F4 Blocking (Decision) | High (grade split) |
| C-003 | Task 8 cleanup check | F7 Medium: "in the scratch worktree" is wrong, list is global | F3 Blocking: name `install-net-c5-*` never matches `ironclaude-ask-net-c5-<hex>` | F5 Blocking: both the name and the location | High (grade split, scope split) |
| C-004 | Task 2 exact whole-command match brittle | F4 Medium | not raised (Task 2 found sound) | F10 Note | Medium |
| C-005 | `[ASK-RELAY]` decision gate before paid rerun | F5 Medium: no owner gate before Task 5/8 | not raised | F7 Medium: no gate AND option a, as the analysis defines it, also changes the push body; Task 5 restates the rule that failed | Medium |
| C-006 | Task 8 "rerun only what the suite's own rules allow" | F9 Note: vague; halted suite needs a new process | not raised | F8 Medium: `take_retry` is never called by the suite; carry-over variables unnamed | Medium |
| C-007 | Task 1 whole-question equality vs multi-line marker body | F2 Blocking | not raised; "Task 1 has the short-versus-long counterexample" found sound | F3 Blocking | High |

## Contradictions

| # | Point of Conflict | Variant 1 | Variant 2 | Variant 3 | Impact |
|---|---|---|---|---|---|
| X-001 | Grade of the admission-ceiling defect | "grade: Medium" (F3) | "grade: Blocking" (F2) | "grade: Blocking (Decision)" (F4) | High |
| X-002 | Grade of the cleanup-check defect | "grade: Medium" (F7) | "grade: Blocking" (F3) | "grade: Blocking (Decision)" (F5) | High |
| X-003 | Is Task 2's exact match sound? | "Exact match to `sleep 240` is brittle" Medium | "Task 2 has exact positive and negative cases" (sound) | "exact whole-command matching rejects `sleep 240 && echo done`" Note | Medium |
| X-004 | Grade of the vague rerun rule | Note (F9) | silent | Medium (F8) | Medium |
| X-005 | Is Task 1's rule correct? | F2: wrong for real multi-line markers | Checked-sound: "Task 1 has the short-versus-long counterexample and the same-exchange limit" | F3: wrong for multi-line markers | High |
| X-006 | Spec coverage complete? | "spec coverage complete except the F5 gate" | "no additional requirement-bearing span missing (budget mapping incomplete in substance per F2)" | F6: acceptance accepts OPEN BLOCKER although spec says PASS or FAIL | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 3 | F2: even with the right comparison, the 240 s sleep (started before the worker) and the `*/5` automation trigger may not overlap; Bash default timeout also unconfirmed | High |
| U-002 | 3 | F6: Task 8 accepts OPEN BLOCKER rows; `MAX_FAILED_CASES` 2 halts the suite and skips later cases | High |
| U-003 | 1 | F6: Task 7 invalid-value behaviour self-contradictory ("falls back with an error") | Medium |
| U-004 | 1 | F8: `./artifacts/paid-run/` relative path resolves to the never-staged project-root `artifacts/` | Medium |
| U-005 | 3 | F9: Task 6 titled "Fail fast" while `wait_relay` still waits 720 s | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | The coordinator cannot run `orchestration check` (and so cannot read the mailbox) while its `sleep 240` Bash call is open: tool use is sequential. | C-001 (all three) | Decides whether C-001 is a defect at all | UNSTATED, promoted [SHARED-ASSUMPTION] |
| A-002 | Spend in the paid run can reach the admission ceiling (22 USD, 540 calls) before the last case, so the ceiling binds. | C-002 (all three name it) | Decides whether C-002 changes the plan's outcome | UNSTATED, promoted [SHARED-ASSUMPTION] |
| A-003 | A Task acceptance criterion and the plan's Goal line count as "named" items under the caller's grading rule, so a defect that makes an acceptance check wrong is Blocking. | All Blocking grades | Decides grade boundaries across C-002, C-003, X-006 | UNSTATED, promoted [SHARED-ASSUMPTION] |

STATED (not promoted): pytest runs from the repo root (Variant 1 F8); the cited plan line numbers match the plan file (all three).

## Summary
- Total structural differences: 2
- Total content differences: 7
- Total contradictions: 6
- Total unique contributions: 5
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 2, CONTRADICTED: 0)
- Highest-severity items: C-002, C-003, C-007, X-001, X-002, X-005, X-006, U-001, U-002
- Similarity check: differences well above 10%; debate proceeds.
- Taxonomy: L1 = S-001; L2 = S-002, C-005, C-006, X-004, X-006, A-003; L3 = C-001, C-002, C-003, C-004, C-007, X-001, X-002, X-003, X-005, A-001, A-002. All three levels covered.
