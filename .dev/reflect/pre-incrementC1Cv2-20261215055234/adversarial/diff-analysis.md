# Diff Analysis: reviewer card comparison (second plan of increment C-1c)

## Metadata
- Generated: 2026-12-15T06:07:30Z
- Mode: A (compare existing files), `--depth standard`, `--convergence 0.80`, `--focus correctness,coverage,deviation-classification`
- Variants compared: 2
  - Variant 1 (`variant-1-original.md`): reviewer card 1, persona analyzer, model class sonnet (51 lines, 961 words). Source `.dev/reflect/pre-incrementC1Cv2-20261215055234/reviewer-cards/reviewer-1-card.yaml`.
  - Variant 2 (`variant-2-original.md`): reviewer card 2, persona qa, model class haiku (70 lines, 1135 words; its self-report names another vendor, which the calibrator flagged as identity_mismatch_suspected). Source `.dev/reflect/pre-incrementC1Cv2-20261215055234/reviewer-cards/reviewer-2-card.yaml`.
- Input type warning: both inputs are `.yaml` files holding Markdown bodies; they were copied as `.md` with trailing spaces stripped. Proceeding.
- What both cards review: the plan `.dev/tasks/to-do/TASK-WF-incrementC1Cv2-20261215-055028/TASK-WF-incrementC1Cv2-20261215-055028.md` ("plan") against `source.md` beside it and the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1c.md` ("brief").
- Total differences found: 18 counted diff points (structural 3, content 7, contradictions 3, shared assumptions 5) plus 8 unique contributions (not in the convergence denominator).
- Categories: structural (3), content (7), contradictions (3), unique (8), shared assumptions (5 promoted or flagged; 1 stated, not promoted)

## Structural Differences

| # | Area | Variant 1 (analyzer) | Variant 2 (qa) | Severity |
|---|------|----------------------|----------------|----------|
| S-001 | Section layout | Verdict; M1 to M4 status table; a list of cited lines it confirmed in the code; a findings table; a `findings-v2` block; a closing line of negative evidence (it did not open `verification-clickup.md`) | Verdict; grounding root and scope header; M1 to M4 status table; a task-by-task coverage table for all 11 tasks; a paragraph on the brief's rules; a findings table; an adherence summary with deviation counts; a `findings-v2` block | Medium |
| S-002 | Findings table columns | `#`, Grade, Location, Finding | Finding, Category, Grade, Evidence and affected action | Low |
| S-003 | Line citation style | short form `plan:NNN` | absolute plan path plus line, with a note that lines refer to that path | Low |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Evidence and fix for the shared blocking finding (F1 in both: Task 11's `git diff HEAD -U0` size-limit check) | Cites plan:166 (`MAX_LINES` inside the regex) and plan:151 (`at most 127`), adds that the archived first plan also matches once; fix: scope the diff to `src/`, `tests/`, `docs/`, or exclude `.dev/` | Cites plan:160 (stage `.dev/tasks`), plan:166, plan:151 and plan:162 (the commit comes only after the check); fix left general: "correcting the search scope or handling of quoted check text" | Medium |
| C-002 | Deviation classification | Gives no deviation class for any finding and no deviation counts | Labels F1 "Drift" in its table (its block says `unpassable-check`); adherence summary: Drift 1, Authorized expansion 0, Necessary deviation 0, Regression 0 | Medium |
| C-003 | Evidence for M1 to M4 resolved | Cites the live source lines too (`error-codes.json:209`, `:217`, `refs/errors.md:31`, `:32`, `test_data_files.py:63-65`, `:328`, `:69`, `:168`, page:255, copy:257) | Cites plan lines only (42, 53, 59-63, 67, 148-152, 127, 131) | Low |
| C-004 | How coverage was checked | A list of cited code lines it re-read (driver lines, developer-guide lines, `READ_CONTRACT`, `exit_of`, the C-1b log with 3584 passed and 0 failed) | A task-by-task table judging each task's acceptance, and a paragraph mapping the brief's rules to plan lines 19-28 and 158-167 | Medium |
| C-005 | Completeness of Task 4 | Notes the `counts` dict in `check_error_codes` is left as dead code once the `KIND_COUNTS` loop goes (F3) | Judges Task 4 complete; silent on the `counts` dict | Low |
| C-006 | The T1 card's coverage account | Silent | F2: the T1 card maps M1 to M15 and M17 but not M16, M18, M19; the plan covers them (lines 59, 69, 72, 133); not a plan defect | Low |
| C-007 | Limits each card discloses | Did not open `verification-clickup.md` (a root-wide search timed out); relied on the brief and plan quotes | Ran no command, test, lint or live call; runtime results unverified | Low |

## Contradictions

| # | Point of Conflict | Variant 1 position | Variant 2 position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Is Task 7's read-section checker specified well enough? | F2 (Note): plan:114 leaves to the builder the markers that separate "read" from "not read" and how a file's block is found; `plan/*` and `plan/map.json`, `handoff/*` and `handoff/features/*.md` share prefixes; Task 6 (plan:99) groups the hash-only files as one item though each needs its own block | Task 7 row: "Whole-token matching within each file's block avoids the earlier cross-file ambiguity. Passing and failing cases are specified." | Medium |
| X-002 | Are Task 10's checks and Task 5's evidence paths unambiguous? | F4 (Note): plan:151's `rg` target "the planning worktree copy" is unambiguous only if it means `design-spec.md` (other files in that folder hold the phrase); F5 (Note): Tasks 5 and 10 write `./artifacts/` without saying it is this package's folder | Task 10 row: "File comparison and before-and-after hashes provide a runnable check within the allowed write boundary." | Low |
| X-003 | What class is the shared blocking finding? (intra-variant in Variant 2, cross-variant against Variant 1) | A defect in the plan, category `unpassable-check`; no deviation class | Table: "Drift"; block: `unpassable-check`; adherence summary counts it as the one spec-relative deviation (Drift: 1) | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | F2: Task 7's checker leaves the read/not-read markers and the block-finding rule open; prefix-sharing file patterns; Task 6 groups the hash-only files | Medium |
| U-002 | 1 | F3: the `counts` dict of `check_error_codes` becomes dead code when Task 4 removes the `KIND_COUNTS` loop | Low |
| U-003 | 1 | F4: Task 10's `rg` target is named only as "the planning worktree copy"; other files of that folder hold the phrase | Low |
| U-004 | 1 | F5: `./artifacts/` in Tasks 5 and 10 is not said to be this package's folder | Low |
| U-005 | 1 | The archived first plan also adds a matching line when `.dev/tasks` is staged, and a concrete scoped-diff fix | Medium |
| U-006 | 1 | A list of the plan's cited code lines confirmed in the live files (driver, developer guide, `READ_CONTRACT`, `exit_of`), and that the C-1b log has 0 failures, so Task 11's "except failures also in the recorded run" excuses nothing | Medium |
| U-007 | 2 | A task-by-task acceptance table for Tasks 1 to 11 and a mapping of the brief's rules to plan lines | Medium |
| U-008 | 2 | F2: the T1 card's coverage account omits M16, M18 and M19 (a review-reporting gap, not a plan defect) | Low |

## Shared Assumptions

Agreement points: both cards fail the plan; both find M1 to M4 resolved; both find the same one blocking defect (Task 11's size-limit diff check); both say every requirement R-1 to R-10 has planned work; neither gives a status for M5 to M19; neither checks whether the plan's other acceptance greps can match text they should not; neither names a deviation class for Task 8's reword of the page's `refs/return-contract.md` row.

Stated, not promoted:
- `git diff HEAD` (no `--cached`) shows a newly staged file as added lines. Stated by Variant 1 ("A staged new file is an added line in `git diff HEAD`"); Variant 2 relies on it.

Promoted (UNSTATED) or flagged (CONTRADICTED):

| A-NNN | Assumption | Source agreement | Classification | Impact | Status |
|-------|------------|------------------|----------------|--------|--------|
| A-001 | [SHARED-ASSUMPTION] The plan's other acceptance greps and diffs (Tasks 1, 4, 8, 9, 10 and the `git status` bullet of Task 11) cannot match their own or other unintended text, so F1 is the only self-matching check | Both cards name only Task 11's diff as unpassable; neither runs the other greps against the files they scan | UNSTATED | High: a second self-matching check would be a second blocking defect (the caller's question c) | Promoted |
| A-002 | [SHARED-ASSUMPTION] Any fix for F1 that drops `.dev/tasks` from the diff still checks every delivered file, including the tracked design copy `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` that Task 8 edits, and stays correct if other review records are staged before the check | Both cards agree the check must be scoped; Variant 1's two forms (`src/ tests/ docs/`, or exclude `.dev/`) both drop the tracked copy | UNSTATED | Medium: decides the fix wording | Promoted |
| A-003 | [SHARED-ASSUMPTION] Reporting M1 to M4 is enough; M5 to M19 need no status | Both cards give a status for M1 to M4 only, though the calibrator asked for M5 to M19 (`calibration.md`) | UNSTATED | Medium: coverage of the first review's fixes; the merged review must give all 19 | Promoted |
| A-004 | [SHARED-ASSUMPTION] A defect inside the plan (a check that cannot pass) is not a deviation from the brief or spec | Variant 1 assumes it (no deviation class); Variant 2 labels F1 "Drift" | CONTRADICTED | Medium: deviation-classification focus | Flagged for debate |
| A-005 | [SHARED-ASSUMPTION] The plan holds no spec deviation that needs a class (Variant 2: Authorized 0, Necessary 0; Variant 1 silent), although Task 8 rewords the page row (plan:127) that the brief does not order, citing source.md "Revision 1" M14 | Neither card classifies the reword | UNSTATED | Medium: deviation-classification focus | Promoted |

## Taxonomy Levels

Auto-tagged by signal words (L3 over L2 over L1; L2 when nothing matches):

| Level | Points |
|-------|--------|
| L1 surface (wording, formatting, style) | S-002, S-003, C-006, C-007, X-002 |
| L2 structural (organization, coverage, classification) | S-001, C-002, C-003, C-004, C-005, X-003, A-003, A-004, A-005 |
| L3 state mechanics (guard, boundary, validation rule) | C-001, X-001, A-001, A-002 |

Every level has at least one point, so the taxonomy coverage gate can be met.

## Similarity Check
- Counted diff points: 18; unique contributions: 8; agreement points: 7 (listed under Shared Assumptions).
- Share of comparable items that differ: 26 of 33, about 79 percent. This is far above the 10 percent line, so the variants are not substantially identical and the debate runs (Rounds 1, 2 and 2.5).

## Summary
- Total structural differences: 3
- Total content differences: 7
- Total contradictions: 3
- Total unique contributions: 8
- Total shared assumptions surfaced: 6 (UNSTATED: 4, STATED: 1, CONTRADICTED: 1)
- Highest-severity items: A-001 (High). Medium: S-001, C-001, C-002, C-004, X-001, X-003, A-002, A-003, A-004, A-005.
- For the debate: the shared blocking finding (C-001) is the point the caller asks to settle first (question a); X-002 holds question b (`./artifacts/`); A-001 is question c (other self-matching checks).
