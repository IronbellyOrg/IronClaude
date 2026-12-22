# Diff Analysis: reviewer-card comparison (reflect Wave 4, UC-1 pre, second review of the regenerated plan)

## Metadata
- Generated: 2026-12-21T21:20:00Z
- Variants compared: 2 (variant-1 = reviewer 1, analyzer lens, haiku class, FAIL 0.91, calibrated C 0.85; variant-2 = reviewer 2, qa lens, opus class, FAIL 0.80, calibrated C 0.89)
- Focus: correctness, coverage, deviation-classification
- Subject: plan `.dev/tasks/to-do/TASK-WF-designSpec-20261221-210348/TASK-WF-designSpec-20261221-210348.md` against `source.md` in the same folder; the first review (superseded plan) is `.dev/reflect/pre-designSpec-20261221200802/REPORT.md`
- Total differences: 21 (structural 2, content 13, contradictions 3, promoted shared assumptions 3)
- Taxonomy: L1 surface S-001, S-002; L3 state mechanics C-001, C-002, C-003, C-005, X-003, A-001..A-003; the rest L2

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|------|-----------|-----------|----------|-------|
| S-001 | Card form | YAML with extra keys `category`, `severity`, `adherence_summary`, `limitations`; `model_class: null`; HTML-style folded text | YAML with `fixed_checks`, `inferred`; `model_class: opus` | Low | L1 |
| S-002 | Grade vs label | A3 labelled severity MEDIUM but graded Blocking (Decision) | grades and labels agree | Low | L1 |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Severity | Level |
|---|-------|-----------|-----------|----------|-------|
| C-001 | Task 4 upgrade rule (F13) | A1 Blocking (Decision): marker initialised from stored rows misses a source whose earlier result had no rows (empty baseline, or only another row kind) | Q4 Medium: the plan never says which source a row belongs to (`Row` and baseline records carry no source field), so the marker rule cannot be computed | High | L3 |
| C-002 | Held record on an older pending slot (F6) | A2 Blocking (Decision): `_accept` and retries use the older slot snapshot, so Task 5's two-map write does not preserve the hold | Q2 Blocking (Decision): same mechanism; the retry test cannot pass with changes.py-only edits | High | L3 |
| C-003 | Task 7 fault state vs the never-reset sentence (F10) | A3 Blocking (Decision): "an unseeded tick leaves both files as they are" contradicts incrementing `count` and storing notice progress | Not raised; F10 graded fixed | High | L3 |
| C-004 | Fixture search scope (F1) | F1 graded fixed (3 files named at plan:124) | Q1 Blocking (Decision): at least four more test files expect a wake from a row the hold silences (`test_pending.py:40`, `test_send.py:153-173`, `test_module.py:42`, `test_cli.py:565, :606-616`) | High | L2 |
| C-005 | New kinds used before they exist (F5) | F5 graded fixed | Q3 Blocking (Decision): Task 5 emits and tests `pr_new`/`inbox_new`, but KIND_ORDER gets them only in Tasks 11 and 12; `_sorted` uses `KIND_ORDER.index` (`changes.py:128-131`) | High | L3 |
| C-006 | Task 3 test helper | Not raised | Q5 Medium: `test_host_shape_seeds_through_run_tick` needs `tests/engine/fake_modules.py` extended; the file is not named | Medium | L2 |
| C-007 | Static call-site audit of gh | F8 graded fixed | Q6 Medium: `VERBS` lacks `gh` and `probes.py` is not scanned (`tests/engine/test_callsite_static.py:27-31`) | Medium | L2 |
| C-008 | Start state applied unevenly | F14 graded fixed | Q7 Medium: Tasks 3, 4, 11 have no bullet; Task 9 uses the opt-out the Constraints do not name | Medium | L2 |
| C-009 | Task 13 start-up read vs existing contract lines | Not raised | Q8 Medium: `WORKER-CONTRACT.md:165, :167` already say every start, wake and wait timeout reads `engine status` | Medium | L2 |
| C-010 | Task 14 date lines | Not raised | Q9 Medium: `sweep-engine.md:164-165` repeat the disputed date | Medium | L2 |
| C-011 | Coverage matrix of Revision 1 | Not raised | Q10 Note | Low | L2 |
| C-012 | Small slips | Not raised | Q11 Note (`_wire` payload shape, `rule` required by `_parse_row`, `_isolated_orca` at `workspace.py:105`) | Low | L2 |
| C-013 | Verdicts on the first review's F1 to F14 | F1, F5, F10, F13, F6 as stated | differ on F1 (V2 partly), F10 (V2 fixed), F5 (V2 fixed in intent) | Medium | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Is F1 fixed? | fixed (plan:124-130) | partly: the search names 3 files, 4 more need the move (Q1) | High |
| X-002 | Is F10 fixed? | partly: the never-reset wording contradicts fault tracking (A3) | fixed (plan:161, :164, :299) | High |
| X-003 | Consequence of the older slot overriding the baseline (A2/Q2) | rows discarded silently; the timer is lost | a test that only asserts "kept" during the retry could pass; the loss shows at a later accept; calibrators call both statements overstated | Medium | 

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | 1 | A3 (Task 7 contradiction) | High |
| U-002 | 1 | A1 framing: empty old baseline or other row kind only | High |
| U-003 | 2 | Q1 wider fixture search | High |
| U-004 | 2 | Q3 KIND_ORDER ordering between Tasks 5 and 11/12 | High |
| U-005 | 2 | Q4-Q9 Medium findings | Medium |
| U-006 | 2 | Q10, Q11 notes | Low |

## Shared Assumptions

| # | Assumption | Source Agreement | Classification | Promoted | Impact |
|---|------------|------------------|----------------|----------|--------|
| A-001 | Findings that rest on code behaviour were read, not run | C-001, C-002, C-005 | UNSTATED | Yes | High |
| A-002 | An executor follows the plan text literally, so a plan line that cannot pass with the named edits is a defect | C-002, C-003, C-005 | UNSTATED | Yes | High |
| A-003 | Task 5 changes only `changes.py` (R2 says so as an [INFERRED] assumption); if the executor also edits `pending.py` the retry test could pass | C-002 | UNSTATED | Yes | Medium |
| A-004 | The first review's validated line cites still match the working tree | C-004, C-009 | STATED (no src or tests file changed since) | No | Low |

## Summary
- Structural 2, content 13, contradictions 3, unique contributions 6, shared assumptions 4 (3 promoted)
- Highest-severity items: C-001, C-002, C-003, C-004, C-005, X-001, X-002
