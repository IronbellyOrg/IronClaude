# Diff Analysis: reflect reviewer cards comparison (pre-execution review of TASK-WF-designSpec-20261222-214430)

## Metadata

- Generated: 2026-12-22T22:25:00Z
- Variants compared: 2 (V1 = reviewer-1 analyzer card, V2 = reviewer-2 qa card; saved as `variant-1-original.md` and `variant-2-original.md`)
- Subject under review: plan `.dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md` against its source `.dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md`
- Total differences found: 3 structural, 15 content, 4 contradictions, 9 unique contributions, 4 shared assumptions
- Focus: correctness, coverage, deviation-classification
- Debate denominator (S + C + X + promoted A) = 3 + 15 + 4 + 3 = 25 points (A-003 is STATED and not promoted). Unique contributions (U) are valued here and debated through their C row.

Reading note for advocates: line numbers below are the card authors' own; verify each against the file before relying on it. The plan and source paths are abbreviated `PLAN` and `SPEC` (`SPEC` = `source.md`, `PLAN` = the plan file, both in the package folder above). Code files cited by the cards are in the repository root of this worktree.

## Structural Differences

| # | Area | V1 (analyzer) | V2 (qa) | Severity |
|---|------|---------------|---------|----------|
| S-001 | Card framing | Summary lists a verdict, then confirms ten Tier 1 ids by name; ten findings F1 to F10 | Summary, an adherence summary (Drift 8, others 0), notes, eight findings F1 to F8; its long Deviations table is left out of the saved card (card_note) | Low |
| S-002 | Blocking designation | 5 blocking (F1 to F5), 5 non-blocking (F6, F7 MAJOR; F8 to F10 MINOR) | All 8 findings blocking, each prefixed `Blocking (Missing)` or `Blocking (Decision)` | Medium |
| S-003 | Citation base | Cites code and test files outside the snapshot (`tests/sweep/test_cli_contract.py`, `src/superclaude/cli/sweep/report.py`, `probes.py`, `Makefile`) with role `plan` | Cites only plan, spec and `merged-requirements.md` lines in its findings; code files appear only in its notes | Low |

## Content Differences

| # | Topic | V1 approach | V2 approach | Severity |
|---|-------|-------------|-------------|----------|
| C-001 | Size fit: second step (shrink `worktrees[].packages`) has no task | F2 blocking: no task builds spec 4.6 step 2; Task 9's 100 x 235 check cannot pass by dropping progress rows | F1 blocking: same gap, plus Task 9 requires every old key unchanged, which forbids the fallback | Low (same conclusion) |
| C-002 | WP2 timing: measured whole sweep inside 90 s replaced by a synthetic one-function timing | F4 blocking | F2 blocking | Low (same conclusion) |
| C-003 | Producer module imports: Task 2 says stdlib only; Task 5 adds `jsonschema` and a schema file in the same module | F9 MINOR, non-blocking | F4 MAJOR, blocking (Decision) | Medium (grade differs) |
| C-004 | Existing exact-key pins in `tests/sweep/test_cli_contract.py` versus a new top-level `progress` key and Task 9's "existing callers pass unchanged" | F1 blocking: key set pinned to 15 and a golden map; no task edits the file | Notes only: "real compatibility risk" but conditional on fixtures, so not counted as a finding | High |
| C-005 | Task 6 / Task 7 coupling; `_failed_worktree` leaves `progress` None | F3 blocking: Task 6 ACs cannot pass alone | Notes: required outcome already in Task 6, an implementation obligation, not missing coverage | High |
| C-006 | Spec 4.1 step 5 "bound spec run" clause in the activity rule | F5 blocking | not raised | High |
| C-007 | Render allow-list guard at `tests/observe/test_render.py:2421-2447` versus reading `view.progress` in `_framed_ledger` | F6 non-blocking MAJOR | not raised | Medium |
| C-008 | Task 2 pin test reads `ledger-grammar-block` markers; ledger.md has 2 markers for 9 patterns; header and ARCHIVE patterns omitted | F7 non-blocking MAJOR | not raised | Medium |
| C-009 | Task 5 `make lint-architecture` AC cannot detect a second definition of the schema version or bounds | F8 MINOR | not raised | Low |
| C-010 | Task 7 per-collect memo has no parameter path into `_read_worktree` | F10 MINOR | not raised | Low |
| C-011 | Final verification: `make test`, `make lint`, live screen check (WP8) absent from the final task's acceptance | not raised (its Tier 1 input F-08 is not confirmed or denied) | F3 blocking (Missing) | Medium |
| C-012 | Task 7's locator must inspect candidate packages to bind; Task 8's wrapped-`open` test allows package source and contract reads only for a bound package | not raised | F5 blocking (Decision) | Medium |
| C-013 | Task 2's ledger-only parser is expected to count an untouched task as open; headings come only in Task 3 | not raised | F6 blocking (Decision) | Medium |
| C-014 | Reader time rules (older observation must not look newer inside one session; a clock more than 30 s ahead is an error) missing from Task 11 and Task 13 | not raised | F7 blocking (Missing) | Medium |
| C-015 | The plan lacks the issue's acceptance block that the spec says the plan must carry unchanged | not raised | F8 blocking (Missing) | Medium |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | Impact |
|---|-------------------|-------------|-------------|--------|
| X-001 | Is the exact-key test pin (C-004) a blocking defect of the plan? | Yes: `test_cli_contract.py:1110-1132` asserts `len(payload) == 15` and an exact-key `GOLDEN_V1`; a new `progress` key fails both (F1) | Not counted: "their failure depends on which fixtures receive progress facts" (Summary line, Notes line 27) | High |
| X-002 | Does Task 6 fail to cover the unread-worktree path (C-005)? | Yes: `_failed_worktree` builds state with `status` None, so `progress` stays None and no task says where the unknown row is made (F3) | No: Task 6 "explicitly requires the unknown-worktree outcome and checks it", so it is an implementation obligation (Notes line 26) | High |
| X-003 | Grade of the stdlib vs `jsonschema` conflict (C-003) | MINOR, non-blocking (F9) | MAJOR, blocking Decision (F4) | Medium |
| X-004 | Should the plan carry the acceptance block verbatim (C-015)? | not raised (F-08 style delivery checks only) | Yes, blocking (F8), because the spec 12.4 says "carry the acceptance block of the issue unchanged" | High: `~/.claude/skills/sc-workflow-protocol/refs/quality-gates.md` line 30 says every REQ id of the block appears on a `Covers:` line and "no block ID appears on any other plan line", so a verbatim block would fail the plan gate (requirement-constraint conflict) |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | V1 | Spec-run activity clause dropped (C-006); names the brainstorm-only worktree consequence | High |
| U-002 | V1 | Render allow-list guard (C-007): a named test that fails when `view.progress` is read in `_framed_ledger` | Medium |
| U-003 | V1 | Ledger pin covers 2 of 9 patterns; header and ARCHIVE patterns omitted (C-008) | Medium |
| U-004 | V1 | Lint AC cannot see a second definition (C-009) | Low |
| U-005 | V1 | Memo has no path into `_read_worktree` (C-010) | Low |
| U-006 | V2 | WP8 final verification missing (C-011) | Medium |
| U-007 | V2 | Locator reads versus Task 8 allow-list (C-012) | Medium |
| U-008 | V2 | Untouched task count impossible for a ledger-only parser (C-013) | Medium |
| U-009 | V2 | Reader time rules missing (C-014) | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | The plan text the cards cite equals the snapshot `source.md`-bound plan on disk now (line numbers stable) | Every citation | Wrong line numbers would drop findings at the evidence gate | UNSTATED, promoted |
| A-002 | The spec figures (643,316 bytes for 29 worktrees, 1,229,720 total) are accurate enough to conclude Task 9's 2 MiB check cannot pass without step 2 | C-001 (both cards) | If the figures are off by a third the conclusion may not hold; V1 says "not re-measured", V2 does not check | UNSTATED, promoted |
| A-003 | `source.md` plus its rules (including `merged-requirements.md` line 211, which `source.md` line 17 says win) is the authoritative requirement set for a plan finding | C-011 to C-015 | A finding against a requirement that the spec does not carry is not a plan defect | STATED (SPEC line 17), not promoted |
| A-004 | A plan finding is "blocking" when correcting the text would change a named acceptance check, a required behaviour, or a required deliverable (the Decision / Missing / Safety rule of the output style) | S-002, X-003 | Decides which of 18 findings fail the review | UNSTATED, promoted |

## Summary

- Total structural differences: 3
- Total content differences: 15
- Total contradictions: 4
- Total unique contributions: 9
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-004, C-005, C-006, X-001, X-002, X-004
