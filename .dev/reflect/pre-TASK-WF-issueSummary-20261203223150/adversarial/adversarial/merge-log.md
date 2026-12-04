# Merge Log

## Metadata

- Merge date: 2026-12-03T23:05:54Z
- Base variant: Variant 2 (`variant-2-original.md`, qa persona)
- Other variant: Variant 1 (`variant-1-original.md`, analyzer persona)
- Plan: `refactor-plan.md` (changes C-1 to C-8; final merged finding list F-01..F-11, N-01..N-07)
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-572/.dev/reflect/pre-TASK-WF-issueSummary-20261203223150/adversarial/merged-card.md`
- Changes planned: 8. Applied: 8. Skipped: 0.

## Changes Applied

| Change | Status | Before / after |
|--------|--------|----------------|
| C-1 | applied | Before: Variant 2 rows had id, grade, claim, citations, tag only. After: each row also carries a class column (Drift, Necessary or Note). The Variant 1 `location` line is not a separate column; the first citation in each row (PLAN or file:line) serves as the location, so the table stays a single-row-per-finding table as the plan requires. |
| C-2 | applied | Before: R2-01, R2-06, R2-08 Blocking; R2-07 Blocking (Decision); R2-09 to R2-12 Medium or Note. After: F-07, F-08, F-09 Medium; F-05 Blocking (Missing); N-01 to N-04 Note. |
| C-3 | applied | Before: F-01 and F-02 cited only the Variant 2 paths. After: F-01 carries `src/superclaude/agents/rf-team-lead.md:44-78` and F-02 carries the test range `tests/skills/test_review_severity_rule.py:255-305` (the plan's range, which covers the Variant 1 range 255-287). Citations copied from the plan, not re-derived. |
| C-4 | applied | Before: Variant 1 clean adherence statement (Tasks 1, 2, 6, 7 clean). After: `## Per-task summary` with Tasks 1, 3, 4, 5, 7 carrying blocking or Medium findings and Tasks 2 and 6 only Notes, finding ids named per task. |
| C-5 | applied | Before: no NEW-1 or NEW-2. After: F-10 (NEW-1) and F-11 (NEW-2) added as Medium. |
| C-6 | applied | Before: no invariant findings. After: F-06 (INV-011, Blocking (Decision)) added; INV-006 and INV-012 folded into F-01. Risk noted by the plan as Medium (not debated in a third round). |
| C-7 | applied | Before: R1, R2-04, INV-006, INV-012; R2, R2-03; R3, R2-02, INV-005 as separate items. After: one row each: F-01, F-02, F-03. |
| C-8 | applied | Before: base Not checked list had one line (v6.1.0 tag). After: base line kept plus three additions (how installs reach users; whether CI fetches tags; no reviewer ran tests). |

Notes on execution:

- The plan's authoritative final list was copied into the table character for character; the Variant 1 and Variant 2 originals were used only for the base sections (Confirmed holds, Not checked) and provenance.
- N-07 has no matching finding in either variant card or in the debate files I searched (`debate-transcript.md`, `invariant-probe.md`, `base-selection.md` returned no hit). The row is copied from the plan only, and its provenance comment says so.
- F-08's claim says "Tasks 1 and 2 belong to no PR", while the required per-task summary says Task 2 carries only Notes. The claim text was left as the plan has it; the summary lists F-08 under Tasks 1 and 3 to 5 and not under Task 2. The orchestrator may want to reword F-08 or the summary.
- The `Grep` tool failed in this environment (`rg` not executable), so the checks below were run with a small Python script run through `uv run python -I`, reading both files.

## Post-Merge Validation

| Check | Result |
|-------|--------|
| (a) Findings table has 18 rows, ids F-01..F-11 and N-01..N-07 each exactly once | Pass. 18 rows; every id appears once in the card and once in the plan list. |
| (b) Every `file:line` citation in the merged card appears character for character in the plan's final list | Pass. For all 18 rows, grade, class, claim and citations are identical to the plan's row. Every file:line string found anywhere in the card (table and comments) occurs in the plan text. One provenance comment first named a Variant 1 line range (255-287) and was reworded to avoid a citation string not in the plan. |
| (c) No heading level gaps | Pass. Levels in order: 1, 2, 3, 2, 2, 2 (`#` title, `## Findings`, `### Provenance by finding`, then `## Per-task summary`, `## Confirmed holds`, `## Not checked`). |
| (d) Counts line matches the table | Pass. Table grades: 6 Blocking, 5 Medium, 7 Note. Counts line reads `blocking 6, label_high 0, medium 5, note 7`. |
| Tags | Grounded for all rows except N-03 (INFERRED). |
| Contradiction re-scan | One item flagged: the F-08 wording about Task 2 against the per-task summary (see notes above). No other contradiction found. |

## Summary

All 8 planned changes were applied and none skipped. The merged card has verdict FAIL, confidence 0.80, 18 findings (6 Blocking, 5 Medium, 7 Note), the corrected per-task summary, the base Confirmed holds, and the extended Not checked list, with provenance comments for each finding and each C-n. All four validation checks passed. One open point for the orchestrator: the F-08 claim names Task 2 although the plan's summary rule says Task 2 carries only Notes.
