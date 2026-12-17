# Diff Analysis: reviewer-card Comparison

## Metadata

- Generated: 2026-12-04T06:12:00Z
- Variants compared: 2 (variant-1 = reviewer 1 card, analyzer, haiku class; variant-2 = reviewer 2 card, qa, opus class)
- Mode: A (`--compare`), depth standard, focus: correctness, coverage, deviation-classification
- Total differences found: 30
- Categories: structural (4), content (8), contradictions (3), unique (9), shared assumptions (6)
- Subject of both variants: the same plan (`.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md`) audited against the same spec (`.../source.md`). Plan line numbers cited below are lines of that plan file; "spec" lines are lines of source.md.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Coverage verdict section | none | "Coverage verdict" with one line per unmapped matrix row (10 rows) | Medium |
| S-002 | Grade ladder used | all 3 findings graded Blocking | Blocking (4), Medium (5), Note (3) | Medium |
| S-003 | Label column | every row labelled "MEDIUM" (a grade word, not a severity label) | HIGH on one row, blank on the rest | Low |
| S-004 | Finding granularity | 3 rows, each bundling several claims | 12 rows, one claim each | Low |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Level |
|---|-------|--------------------|--------------------|----------|-------|
| C-001 | Task 5 read-only test is weaker than spec line 131 | R2: Blocking (Missing); fix = also run the command with write-capable calls guarded | D1: Blocking (Decision), label HIGH; fix = CliRunner run, patch `builtins.open` write modes, `os.open`, `Path.write_*`, `os.mkdir`, recursive snapshot | High | L3 |
| C-002 | Task 8 acceptance "the only remaining `/sc:sweep` mentions are ..." (plan line 114) cannot pass | R3: Blocking (Decision); fix = keep first half, drop blanket restriction | D4: Blocking (Decision); fix = limit to sentences that mention `result.md` or `stage.md` with `/sc:sweep` | Medium | L1 |
| C-003 | Task 3 duplicate `Stage:`/`Level:` lines | listed under "Could not verify", "not counted as another deviation" | D6: Medium; confirms the T1 card's F1 | Medium | L3 |
| C-004 | Task 4 stage and level validation before `adopt_show` | R1: Blocking (Decision) | none; lists Task 4 as sound | Medium | L3 |
| C-005 | Output schema and safety property pins | none | D2 (no pin for "authorizes nothing" or no `approved` word), D3 (schema, counts keys, row fields, sort order not pinned) | Medium | L2 |
| C-006 | Task dependency declarations | none | D5 (Task 8 needs Task 7), D10 (Task 9 needs Tasks 7 and 8) | Medium | L2 |
| C-007 | Constraints claim that the import-boundary scan covers the new module | none | D7: scan covers only `issue_watch`; Task 4's "imports no subprocess" has no mechanical check | Medium | L2 |
| C-008 | Minor test hygiene of the plan | none | D8 (grep for `_read_prompts` trips on test names), D9 (sort key for rows without `issue`), D12 (no CLI case for `worktree-too-large`) | Low | L3 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Grade and class of the Task 5 read-only test defect | R2: Blocking (Missing), label MEDIUM | D1: Blocking (Decision), label HIGH | Medium |
| X-002 | Whether Task 4 is sound | R1: Task 4 can list an unsupported stage as a candidate (plan line 60) | "Checked and found sound": Task 4 `adopt_show` and `_read_row` behave as the plan says (it did not test stage validation) | Medium |
| X-003 | Whether the Task 3 duplicate-line gap is a deviation | "not counted as another deviation" | D6 counts it as Medium | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | R1: raw next-steps `Stage:`/`Level:` text can reach `adopt_show` and become an `unadopted` row | Medium |
| U-002 | 2 | Coverage verdict: per-row agreement on the ten unmapped rows, with plan lines | High |
| U-003 | 2 | D2: no pin for "authorizes nothing" and no `approved` word | Medium |
| U-004 | 2 | D3: no golden-output test of the schema | Medium |
| U-005 | 2 | D5 and D10: dependency declarations too weak for the checks they hold | Medium |
| U-006 | 2 | D7: module-boundary scan scope misstated in Constraints | Medium |
| U-007 | 2 | D9: sort key undefined for report rows without `issue` | Low |
| U-008 | 2 | D8: substring grep in Task 1 acceptance | Low |
| U-009 | 2 | Launch-level guard pattern does not match `pending-list`, so spec line 51 (no write verb allowlist) needs no action | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | C-001, C-002 | The plan's acceptance wording, read literally, is what `/sc:implement` per-task QA will enforce | UNSTATED | yes |
| A-002 | C-001, C-005 | Spec sentences such as spec line 131 ("runs the command with ...") are binding requirements, not illustrations | UNSTATED | yes |
| A-003 | all | Static reading is enough: no tests, lint or CLI were run (both say so under "Could not verify") | STATED | no |
| A-004 | all | The spec (source.md) is the only requirement source for the plan (not the issue text or the accuracy check) | UNSTATED | yes |
| A-005 | C-001, C-002, C-004 | A test or acceptance check that is weaker than its requirement, or an unpassable one, justifies the Blocking grade | UNSTATED | yes |
| A-006 | all | Line numbers cited (plan lines, code lines) are current at the audited HEAD (no concurrent edit during the review) | UNSTATED | yes |

## Summary

- Total structural differences: 4
- Total content differences: 8
- Total contradictions: 3
- Total unique contributions: 9
- Total shared assumptions surfaced: 6 (UNSTATED: 5, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001
- Taxonomy levels (debate points): L1: C-002; L2: C-005, C-006, C-007; L3: C-001, C-003, C-004, C-008. All three levels are populated.
