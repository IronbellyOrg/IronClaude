# Diff Analysis: Reviewer-card Comparison (two reflect Tier 2 cards on one plan)

## Metadata
- Generated: 2026-12-14T03:25:00Z
- Variants compared: 2 (Variant A = `variant-1-original.md`, reviewer 1, analyzer lens, haiku class; Variant B = `variant-2-original.md`, reviewer 2, qa lens, opus class)
- Total differences found: 22
- Categories: structural (4), content (10), contradictions (3), unique (9), shared assumptions (4, of which 3 UNSTATED promoted)
- Subject of both variants: the plan `TASK-WF-implUnattended-20261214-025541.md` (14 tasks) reviewed against `source.md` (issue 733)

## Structural Differences

| # | Area | Variant A | Variant B | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Top-level keys | `reviewer_id, persona, model_class, model_self_report, verdict, scope_checked, findings, unverified_items, self_reported_confidence` | the same keys plus `matrix_gaps` (14 spans of the spec absent from the coverage matrix) | Medium |
| S-002 | Grade distribution | 4 findings, all `Blocking`, none `Medium` or `Note` | 7 findings: 2 `Blocking`, 3 `Medium`, 2 `Note` | Medium |
| S-003 | Citation path form | plan cited by absolute path in the reply (repo paths relative) | all paths repo-relative | Low |
| S-004 | Scope statement | one prose paragraph naming categories of files | paragraph with explicit line ranges per file, plus spans of the spec walked that Pass 2 skipped | Low |

## Content Differences

| # | Topic | Variant A Approach | Variant B Approach | Severity |
|---|-------|-------------------|-------------------|----------|
| C-001 | `EXPECTED_NESTING` and its literal pin test missing from Task 6 | R1-2 Blocking (Missing); cites test_worker_contract.py:2480, 2493, 2494, 2552, 2570 | R2-F1 Blocking (Missing); cites :2480, 2492, 2494, 2551, 2552 | Low (same finding, same grade) |
| C-002 | `write` interface has no plan input for pre-ledger refusals and `--plan-only` (`plan_sha256`, `tasks_total`) | R1-1 Blocking (Missing): preflight and pre-ledger refusals cannot produce the plan hash and the task list | R2-F3 Medium: name a `--plan` input, count tasks with `_TASK_HEADING`, assert values in Task 5 tests | High (grade disagreement on a shared finding) |
| C-003 | `blocked_question` content has no input in `write` | not raised | R2-F2 Blocking (Missing): proposed acceptance, reason and cost-if-wrong are executor text, not in the ledger; add `--question-file`; test the fix-or-resume wording for `no-snapshot`, `head-moved`, `no-evidence` | High |
| C-004 | Intermediate acceptance checks versus the plugin mirror task | R1-3 Blocking (Decision): `test_plugin_twins_are_byte_identical` (test_implement_commit_option.py:136 to 138) fails after Task 6/7 edits until Task 14 copies; `-k implement` checks in Tasks 7 to 10 cannot pass | not raised; lists "did not read test_implement_*.py" as unverified | High |
| C-005 | Resume Task after a relayed Ruling versus the brief guard | R1-4 Blocking (Decision): Task 11 keeps the resume `Command:` line flag-free, but guard case 1 (WORKER-CONTRACT.md:16-17) refuses a flag-free line once both copies carry the section | not raised; read WORKER-CONTRACT.md 341-365 and found no defect | High |
| C-006 | `index.lock` mapping to blocked | not raised | R2-F4 Medium: no STOP token or argument is defined for the executor to pass | Medium |
| C-007 | Ledger regex test | not raised | R2-F5 Medium: Task 3 checks only object identity with `archive_workspace.py`, not the `ledger-grammar-block` examples (Test plan source.md:256) | Medium |
| C-008 | Model-run acceptance lines proved only by text pins | not raised | R2-F6 Note: source.md:177, 179, 183 | Low |
| C-009 | Banned prefix forms `--type=` and `--framework=` in `parse` | not raised | R2-F7 Note | Low |
| C-010 | Coverage-matrix audit against the spec body | none (not its lens) | 14 `matrix_gaps`, all noted as covered by a task except R2-F5 and R2-F1 | Medium |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Impact |
|---|-------------------|-------------------|-------------------|--------|
| X-001 | Grade of the missing plan input in `write` (C-002) | Blocking: acceptance check "fresh preflight" cannot produce `plan_sha256` and `tasks_total` | Medium: an implementer can add the input; Task 5 only needs to name the source | High |
| X-002 | Whether the plan's per-task `-k implement` checks can pass | cannot pass (C-004) | assumes they can; has not read `test_implement_*.py` (unverified item 4) | High |
| X-003 | Whether the resume-after-relay route is consistent with the guard | inconsistent (C-005) | read the same D2 text (WORKER-CONTRACT.md 341-365) and reports no defect | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | A | Mirror-refresh ordering defect (C-004) with a concrete failing test | High |
| U-002 | A | Guard-versus-resume conflict (C-005) | High |
| U-003 | B | `blocked_question` has no input source (C-003), proposes `--question-file` | High |
| U-004 | B | `index.lock` has no STOP token (C-006) | Medium |
| U-005 | B | Ledger grammar-example test missing (C-007) | Medium |
| U-006 | B | Coverage-matrix audit: 14 `matrix_gaps` mapped to tasks | Medium |
| U-007 | B | Model-run acceptance proven only by text pins (C-008) | Low |
| U-008 | B | Banned prefix forms (C-009) | Low |
| U-009 | B | Unverified item: `__pycache__` could make Task 14's `diff -r` print a line | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|-----------|----------------|----------|
| A-001 | C-001 (both Blocking) | `tests/skills/test_worker_contract.py` holds all nesting and set pins; no other test iterates `UNATTENDED_EXPECT` | STATED by B as unverified item 3, UNSTATED by A | Yes |
| A-002 | S-001, both verdict FAIL | A plan that fails review is revised and re-reviewed (workflow Wave 4R, at most 2 fix cycles) and the findings reach the plan's tasks, not the source issue | UNSTATED | Yes |
| A-003 | C-002 and C-003 (both treat `write` as the sole contract writer fed by flags) | The helper must not be given free text by the executor, or, if it is, that text is trusted | UNSTATED | Yes |
| A-004 | whole of both cards | Each task's acceptance check is run by the executor at that task's completion, in plan order, in a tree where only earlier tasks have been applied | STATED (plan Constraints and task text) | No |

## Summary
- Total structural differences: 4
- Total content differences: 10
- Total contradictions: 3
- Total unique contributions: 9
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-002, C-003, C-004, C-005, X-001, X-002
