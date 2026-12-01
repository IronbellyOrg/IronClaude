# Scope reconciliation for issue 590

Issue 590: the first live sweep classified 1 of 264 sessions (show cap of 50, finished workers need an unread contract). Base checked: `origin/integration` as the issue summary names it (`2eba2d81f`). Sources: `./source.md` and the tests named below, read on disk on 2026-12-01.

| Done-when item of issue 590 | Status | Delivered by or owned by | Test or evidence that pins it |
|---|---|---|---|
| 1. Read workers beyond the old 50-detail limit, or explain every skip | Delivered (code); one comment still says the old cap | PR 937 (paged worker list, demand-sized detail reads, threads; commit fceddeb72). Task 5 only fixes the stale `min(D, 50)` comment and documents the bounds. | `tests/sweep/test_probes_allowlist.py`: `test_large_runs_get_one_worker_show_per_worker` (101 and 250 workers, line 1312), `test_every_worker_page_is_followed_for_a_large_run` (100, 101, 250, line 1615), `test_sequential_and_parallel_shows_give_equal_rows` (threaded equality, line 1334), `test_an_explicit_show_cap_of_50_still_cuts_60_rows_to_50_shows` (show-cap reason, line 1242), `test_shows_the_time_budget_cuts_are_reported_unscanned_with_the_existing_reason` (line 1394) |
| 2. Show settled workers with no read contract separately, not mixed into the general "could not determine" rows | Remaining | Owned by Task 2 (report split), Task 3 (tests), Task 4 (command text). PRs 945 and 948 improved contract discovery and the removed-worktree reason (commits 381045fc1, 12e440692), so fewer workers land here, but a settled worker without a parsed contract still prints in the general table. | `tests/sweep/test_classify.py` lines 645-673 pin the current unknown fallback (note `NOTE_NO_CONTRACT`, `classify.py:87`). Removed-worktree reason: `test_a_contract_in_a_removed_worktree_says_the_worktree_is_gone` (`test_probes_allowlist.py:2516`), delivered by PR 948. |
| 3. Regression checks | Partly delivered, partly remaining | Paging, demand sizing, equality and skip reasons: delivered by PR 937 with the tests in row 1; reuse them, do not duplicate. Grouping and the literal: Task 3. | New tests in `tests/sweep/test_report.py` and one assertion in `tests/sweep/test_cli_contract.py` (Task 3). |
| 4. Record before and after live counts | Remaining | Owned by Task 6 (one live read-only sweep, owner granted in chat), after Task 5 and, with the wording retained, Task 2. | `./artifacts/live-comparison.md` (Task 6). Baseline: `/home/coder/workspaces/IronClaude/.dev/sweeps/20261117-065633-sweep.md`. |

## Not folded in

- Issue 954 (keep contracts for future sweeps, a checked fallback in the sweep) is not part of this work. It stays open and no contract storage or retention is built here.
- The 194 contracts accepted as lost on issue 766, and accepted limitations FIN-F7 and D-01 on parent issue 534, stay out of scope.

## Decision

Decision (confirmed by the owner in chat on 2026-12-01): the settled-with-no-contract wording is shown as a separate group inside "could not determine", titled "Settled workers with no contract read", rather than as a ninth class. A ninth class would change `CLASSES` in `src/superclaude/cli/sweep/models.py` and the JSON `summary` key set that `tests/sweep/test_cli_contract.py` pins exactly. Owner's words (relayed by the coordinator): "yes, keep the finished-but-unread group as a separate group inside could not determine (no ninth class)". The owner also said Task 6 may run one live read-only sweep. (B1)
