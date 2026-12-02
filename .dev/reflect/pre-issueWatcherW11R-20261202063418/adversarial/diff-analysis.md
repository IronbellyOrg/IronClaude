# Diff Analysis: reviewer-card Comparison (pre-execution review, issue-819 W11R plan)

## Metadata
- Generated: 2026-12-02
- Variants compared: 3 (variant-1 = reviewer-1 analyzer/sonnet, variant-2 = reviewer-2 qa/haiku, variant-3 = reviewer-3 refactorer/opus)
- Mode: A (--compare), depth standard
- Total differences found: 23 (structural 3, content 9, contradictions 3, unique 5, shared assumptions 3)
- Plan: /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844/TASK-WF-issueWatcherW11R-20261202-062844.md ("plan")
- Spec: /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844/source.md ("source")
- Source tree: /home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/ (cycle.py, record.py, predicates.py, cli.py)

## Citation verification (orchestrator re-Read from the worktree before the debate)

H = holds, P = holds in part (correction given), N = does not hold.

| Card cite | Result |
|---|---|
| cycle.py:1403-1419 (`_commit_shadow`: `launched = self.would_launch is not None`, then `record.save_dry_run`) | H |
| cli.py:147-148 dry-run prints `would_launch: N`; no "would retry" string in cli.py | H |
| plan:128 "prints 'would retry'"; plan:54 "bytes of dispatch.json are identical"; plan:23 (owner answers, no doc approval) | H |
| source.md:379 "Docs edits need the owner's approval in chat before they are made."; plan Tasks 12/13 (plan:157-177) have no precondition | H |
| source.md:177 (D-12: writes neither store nor shadow file) and source.md:165 (step 1 sets `would_launch = n`) | H (reviewer 1 cited :55,:67; those lines are a diagram and a table row; content is at :165,:177) |
| cycle.py:1391-1400 (`_commit_store` updates considered time and last_completed) | H |
| source.md:324 (`retry_no_prompt`, `retry_id_unusable` not written to audit log); source.md:71 ("nine retry_* audit rows") vs plan Task 7 (11 rows) | H |
| source.md:143-145 (3.1 stop if halt/timeout None; 3.3 stop whatever the result) vs plan Task 9 text | H |
| cycle.py:1189-1190 (`_Skip("budget_exhausted")`), 1247-1250 (`implement_source_*`) | H |
| reviewer 1 F5 cite "source.md:57" for the "definite no" list | N as a line (it is a diagram); P in substance: the list is at source.md:167 (step 3 row) |
| record.py:399-400 (migrate before validate; catches only ValueError, RecursionError); record.py:272-274 (1-to-2 copies dict) | H |
| test_cycle.py:1690 (`{"schema_version": 1}`), test_no_text.py:692 and :706 (exit 6) | H (a store_invalid expectation sits at test_cycle.py:1707 region) |
| cycle.py:1135 `c.issue.assignees` and :962 `c.issue.labels`; plan Task 8 and source.md:154 name `_approve` only | H |
| record.py:794-799 (`set_seen_status` with `discovered` prunes `seen_status`); predicates.py:340-355 (`implement_source_check(Implement, None)` gives `implement_source_unknown`) | H as code; whether a retained undiscovered entry reaches that path was not read (discovery selection) |
| test_record.py:86, 420, 453, 477, 484, 509, 2417; test_cycle.py:3473, 5146 | H (lines exist and match the descriptions; none is in Task 4's list) |
| source.md:362 ("Implement entry skipped") vs source.md:24 (D-8) and :285 (rejected row) | H |
| source.md:354 test_security_invariants.py; plan has no mention of it | H |
| merged-requirements.md:219-222 ("Only then merge W11") and :269-280 test list | H; source.md:383-385 does NOT say "only then merge" (it says "Useful alone") | so P for reviewer 2 F6 |
| artifacts/coverage-matrix.json:18-22 (union_total 24, matched 18, 0.75, coverage_degraded "parsed-sparse") | H (path is under the reflect dir, not the plan dir) |
| cycle.py:635-639 (`_save` turns OSError into `_Stop("state_dir_unwritable")`); test_predicates.py:766 is a `def` line | H |

No card cite is refuted outright. Two cites are corrected (reviewer 1 F1 source lines, F5 source line) and one is narrowed (reviewer 2 F6).

## Structural Differences

| # | Area | V1 (analyzer) | V2 (qa) | V3 (refactorer) | Severity |
|---|------|---------------|---------|-----------------|----------|
| S-001 | Format | F1-F10 numbered, label plus category, grounding line, "not verified" list | Verdict line, F1-F7, adherence tally, matrix mapping errors | F1-F6, "checked and correct" list, "not checked" | Low |
| S-002 | Severity labelling | Blocking only with a category tag (Decision/Missing) | Label and a separate severity column that disagrees on F2, F4, F6 | Blocking tagged by category | Medium |
| S-003 | Scope of review | Source-and-code trace of the Implement re-arm and dry-run paths | Spec-coverage and test-inventory audit | Code-citation audit of Tasks 4 and 8 | Medium |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|-------|----|----|----|----------|
| C-001 | Dry-run shadow file | F1(b): `would_launch` makes `_commit_shadow` save a shadow file | F3: same | not raised | Medium |
| C-002 | "would retry" output text | F1(a): no source text; cli prints `would_launch: N` | not raised | not raised | Medium |
| C-003 | Docs approval gate | F2 Blocking Missing | F5 Blocking Safety | not raised | Low |
| C-004 | Task 3 byte-identical dispatch.json | not raised | F2 (label Blocking, column Medium) | not raised | High |
| C-005 | Test inventory gaps | F8 (security invariants file) Medium | F4 Blocking Missing (6 named gaps) | not raised | High |
| C-006 | Extra audit reason rows | F3 Medium | F7 Note | not raised | Low |
| C-007 | Task 9 stop and "definite no" rules | F4, F5 Medium | not raised | not raised | Medium |
| C-008 | Task 4 test-edit list | F6 (3 lines) Medium | not raised | F3 (about 9 spots) Medium | Low |
| C-009 | `_Cand.issue` readers | not raised | not raised | F2 Blocking Decision | Medium |

## Contradictions

| # | Point of Conflict | V1 | V2 | V3 | Impact |
|---|-------------------|----|----|----|--------|
| X-001 | Grade of the audit-row defect | Medium | Note | n/a | Low |
| X-002 | Grade of the test-inventory gap | Medium (F8 only) | Blocking (F4) | n/a | Medium |
| X-003 | Grade of the `_Cand.issue` reader error | n/a | n/a | Blocking (Decision) while stating the change is safe | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V3 | Damaged-store failure of the 2-to-3 migration (record.py:399-400, test_no_text.py:692) | High |
| U-002 | V2 | Byte-identical dispatch.json acceptance cannot hold (cycle.py:1391-1400) | High |
| U-003 | V2 | Operation-id path fix has no external prerequisite note; matrix mapping errors; 75% union coverage | Medium |
| U-004 | V1 | "would retry" has no source text; Task 9 stop rule and "definite no" ambiguity; undiscovered Implement entry correctness gap | Medium |
| U-005 | V1 | Source 7.2 contradicts D-8 (source defect) | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Impact | Status |
|---|---|---|---|---|---|
| A-001 | source.md is the authority; requirements text (merged-requirements.md) is an acceptable second authority | V1 and V2 cite source, V2 also cites merged-requirements | UNSTATED | Decides C-005 and the operation-id finding | Promoted |
| A-002 | Reviewer line cites are valid at the current worktree HEAD | All three | UNSTATED | Cites were re-Read (table above); two corrected | Promoted, resolved by re-Read |
| A-003 | The reviewer's own label is the grade | V1, V2, V3 label Blocking freely | CONTRADICTED by the severity rule given for this merge | Regrade by consequence | Promoted |

## Taxonomy tags (for the debate)

| Diff point | Covers | Level |
|---|---|---|
| DP-1 | C-009 / X-003 | L2 structural (component readers) |
| DP-2 | C-004 | L3 state mechanics (what a cycle writes) |
| DP-3 | U-003 operation-id | L2 structural (dependency) |
| DP-4 | C-005 / X-002 | L2 structural |
| DP-5 | C-006 / X-001 | L1 surface |
| DP-6 | U-004 undiscovered Implement entry | L3 state mechanics (seen_status prune) |
| DP-7 | U-001 migration | L3 state mechanics (guard on damaged input) |
| DP-8 | C-001 / C-002 | L3 state mechanics (dry-run shadow) |

## Summary
- Total structural differences: 3
- Total content differences: 9
- Total contradictions: 3
- Total unique contributions: 5
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 0, CONTRADICTED: 1)
- Highest-severity items: C-004, C-005, U-001, U-002
- Cites refuted: 0. Cites corrected: 2. Cites narrowed: 1.
