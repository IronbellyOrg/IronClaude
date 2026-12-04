# Reflect report (UC-1, pre): plan TASK-WF-issueSummary-20261203-223214

Status: partial (see header flags). Verdict: FAIL, 3 blocking findings. Tier reached: 2 (forced by coverage_degraded = parsed-sparse; T1 calibrated confidence 0.58).

- Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/TASK-WF-issueSummary-20261203-223214.md
- Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/source.md
- Reviewers: analyzer (haiku alias), qa (opus alias); calibrator sonnet alias; debate convergence 0.88 (CONVERGED); merge_method adversarial
- Diversity: t2_model_class_diversity degraded (N=2), t2_vendor_diversity single, calibrator_diversity full
- Codegraph: index_state stale (an init was running), graph:stale; Grep/Read floor used
- Coverage: source has no ID labels. parsed 0, inferred 11 (Pass 2). coverage_pct null, coverage_pct_union 0.8182 (9/11; the 2 unmatched are non-goals handled by Constraints). coverage_degraded: parsed-sparse
- Evidence validator: citations_total 84, revalidated 84, dropped 0. zero-drop-flag: true (a zero-drop pass is an audit flag, not a clean signal). Loose points kept: wctest:2801-2805 shows only AUDIT_ROOTS; skill:23 vs skill:24 for the capital "Orca"; tests:57-62 also skips __pycache__.

The full merged findings card is adversarial/merged-output.md. Finding counts: blocking 3, label_high 0, medium 1, note 5.

## Findings (merged, graded)

| id | grade | claim (short) | fix |
|---|---|---|---|
| B1 | Blocking (Decision) | Task 1 acceptance "no word interrupt" contradicts the required Will Not Do bullet at SKILL.md:105 | Say: no occurrence of "interrupt" (case-insensitive) outside ## Will Not Do; retain the existing bullets |
| B2 | Blocking (Decision) | Task 5 last check (git status lists only planned paths) cannot pass; untracked .dev folders exist | `git status --short -- . ':(exclude).dev'` lists only the three planned paths; drop "and the plan package" |
| B3 | Blocking (Decision) | Task 5 worker-stop, terminal-send and run-create (no row) tests pass even without a deny branch | Also call `check_orca_deny(copy)` directly for those copies, or add a table row to each |
| M1 | Medium | The rule for where command words stop leaves backticks and commas on words and does not stop at a pipe or `2>/dev/null` | Strip backticks and trailing punctuation; stop at `\|` and fd redirects |
| N1 to N5 | Note | 11 distinct rows for the row-cap test; ValueError from `_section`; two more suites to run; actor regex case and relative-path wording; plan:87 wording | see the merged card |

## Deviation classes

Pre-execution review: no deviation ledger. Drift and Regression labels used by one reviewer were dropped as post-execution terms.

## Grounding gaps

None written. Unverified: the count of 9 files in .dev/issues/787/; the INF ids (reflect-internal, not in the spec).
