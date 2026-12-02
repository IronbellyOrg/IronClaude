---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261201-074621
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Sweep issue 590: show settled workers with no contract read as their own group, document the bounds, record live counts

Source: ./source.md
Goal: A sweep on a large Run shows every worker it could not read a contract for in a clearly labelled group of its own (not mixed into the general could-not-determine rows), the read bounds are documented without obsolete numbers, and the before/after counts are recorded.

## Constraints

- Scope is the sweep subsystem only (`src/superclaude/cli/sweep/`, `tests/sweep/`, the sweep command and skill text). Do not build contract storage or retention; that is open issue 954.
- Do not reimplement the delivered fixes of PRs 937, 945 and 948 (paged worker list, demand-sized reads, relative contract paths, removed-worktree reason). Reuse their tests.
- Keep the eight class names in `src/superclaude/cli/sweep/models.py` (`CLASSES`) and the JSON `summary` key set unchanged: `tests/sweep/test_cli_contract.py` pins both exactly. A settled worker without a parsed contract stays classed "could not determine" and is never reported as finished.
- The sweep stays read-only. Keep the five-minute minimum between coordinator sweeps and no cleanup or retry from a label (WC-16).
- Accepted limitations FIN-F7 and D-01 on parent issue 534 and the 194 contracts accepted as lost on issue 766 stay out of scope.
- Edit `src/superclaude/` sources only, then run `make sync-dev`; never stage `.claude/` mirrors. Primitive text names installed paths, not `src/superclaude/...`.

## Phase 1: Reconcile the issue with delivered work

## Task 1: Write the scope reconciliation record

Create `./artifacts/scope-reconciliation.md` in this package. For each "Done when" item of issue 590 (read workers beyond 50 or explain every skip; show settled workers with no read contract separately; regression checks; before/after live counts) give one row: delivered by PR 937, 945 or 948 with the test that pins it (for example `tests/sweep/test_probes_allowlist.py` 101 and 250 worker paging, threaded equality, show-cap reason, removed-worktree reason), or remaining and owned by Task 2 to Task 6. Record the one open decision: the unread-result wording is shown as a separate group inside "could not determine" (this plan's choice) rather than as a ninth class, because a ninth class would change `CLASSES` and the pinned JSON contract; state this as UNRESOLVED for the owner to confirm and name issue 954 as not folded in.

Acceptance criteria:
- `./artifacts/scope-reconciliation.md` exists and has one row per Done-when item, each naming either a PR number plus a test file or one of Task 2 to Task 6.
- The file contains a line starting `Decision (unresolved, owner to confirm):` that names the separate group choice and the ninth-class alternative, or, once the owner has answered in chat, a line starting `Decision (confirmed by the owner in chat on <date>):` that names the retained choice (B1). Task 1 records the confirmed decision in this same file (B1).

## Phase 2: Show unread-result workers as their own group

## Task 2: Split the "Could not determine" section into two tables

Depends on: Task 1, and the owner's confirmation in chat of the wording choice (B1)

Wording not retained (B1): if the owner does not confirm the separate group, Tasks 2, 3 and 4 are skipped and Task 6 omits the group-size column (B1).

In `src/superclaude/cli/sweep/report.py`, change `_could_not_determine` (the only caller is the `SECTIONS` tuple) so rows whose `classification.notes` contain the missing-contract note are printed in a second table under the heading `### Settled workers with no contract read (N)`, with a one-line plain explanation that the worker has settled in Orca but no parsed contract was read, so it is not counted as finished and nothing is implied about safe closure. Match the note with a local literal in `report.py` next to `COULD_NOT_JOIN` (`report.py:40`), the same pattern that file already uses; the value must equal `NOTE_NO_CONTRACT` in `src/superclaude/cli/sweep/classify.py:87`. All other unknown rows stay in the first table, and the existing distinct-id line at the end covers both tables. Do not change `classify.py`, `models.py`, `to_json` or the JSON `summary` keys.

Acceptance criteria:
- A report with one unknown row carrying the missing-contract note and one without prints the first row only under the new `### Settled workers with no contract read` heading and the second only in the original table; a report with no such row prints no new heading.
- `shift brief` and the counts of the `could not determine` class are unchanged (the group is a subset of that class).
- `render` output for a result with no missing-contract rows is byte-identical to before for the `## Could not determine` section, so `tests/sweep/test_report.py::test_sp16_literal_is_printed_under_could_not_determine` still passes unchanged.

## Task 3: Add regression tests for the grouping and the literal

Depends on: Task 2

In `tests/sweep/test_report.py` add three tests next to `test_sp16_literal_is_printed_under_could_not_determine` (line 1272), using its `crow`, `result_of`, `block` and `tables` helpers: (a) a row with the missing-contract note appears under the new heading and not in the first table, and a row without it does the opposite; (b) no heading is printed when no row has the note; (c) the local literal in `report.py` equals `NOTE_NO_CONTRACT` imported from `superclaude.cli.sweep.classify`. In `tests/sweep/test_cli_contract.py` keep the exact JSON key spec at lines 960-967 untouched and add an assertion in the existing JSON test that the missing-contract row keeps `class` equal to `could not determine` and its `notes` list holds the note, so the JSON stays the machine-readable source of the group.

Acceptance criteria:
- `uv run pytest tests/sweep/test_report.py tests/sweep/test_cli_contract.py tests/sweep/test_classify.py -v` passes, including the three new tests.
- Breaking the literal in `report.py` makes test (c) fail, and removing the second table makes test (a) fail.
- `tests/sweep/test_classify.py` tests at lines 645-673 (`N_NO_CONTRACT` note only on a settled row without a contract) pass unchanged.

## Task 4: Describe the group in the sweep command text

Depends on: Task 2

In `src/superclaude/commands/sweep.md`, add one sentence at the line-14 description of what the report contains (the `could not determine` class is named there): workers that settled in Orca but have no readable contract are listed under "Settled workers with no contract read" inside "could not determine", and they are never treated as finished or as safe to close. `src/superclaude/skills/sc-sweep-protocol/SKILL.md` only prints the counts and the report path and does not describe the classes, so it is not edited. Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- `src/superclaude/commands/sweep.md` contains the heading text `Settled workers with no contract read` exactly once and no `src/superclaude/` path.
- `make verify-sync` exits 0 and `git status --short` shows no staged `.claude/` path.

## Phase 3: Document the read bounds

## Task 5: Replace the obsolete show-cap wording and state the bounds in one place

In `src/superclaude/cli/sweep/probes.py` rewrite the `_orca_reads` docstring (lines 1314-1318), which still says `min(D, 50)`, to describe the current rule: the default `Budget(shows=None)` sizes the detail reads from worker demand, so only the 90-second time budget bounds them, and an explicit integer cap is split across Runs. Extend the comment block above `WORKER_LIST_PAGE` (lines 108-112) with the single list of bounds: page size 100, at most 50 pages, five threads, 90-second total, 10-second per call, and that every skipped read is recorded as an unscanned source with its reason. Change comments only; no behavior change.

Acceptance criteria:
- `grep -n "min(D, 50)" src/superclaude/cli/sweep/probes.py` prints nothing.
- The bounds comment names `WORKER_LIST_PAGE`, `WORKER_LIST_MAX_PAGES`, `SHOW_THREADS` and the 90- and 10-second budget values that `Budget.__init__` (`probes.py:160-169`) actually uses.
- `uv run pytest tests/sweep/test_probes_allowlist.py -v` passes unchanged, including the default-versus-explicit-cap test near line 1224 and the 101 and 250 worker paging tests.

## Phase 4: Record the live before and after counts

## Task 6: Run one read-only live sweep and write the comparison

Depends on: Task 5, and Task 2 only when the wording is retained (B1)

With the owner's authorization for a live read-only sweep, run `uv run superclaude sweep run --run <id>`, where `<id>` is `run_93bfa00cae2b` (the original Run) or the Run the owner names (B2). If Orca does not list that Run, write the `blocked:` outcome; the owner may name another Run, which then also goes in the file as not the original (B2). Before any count is tabled, the JSON `sources` entry named `orca worker-list <id>` must have `coverage` equal to `read`, else write the `blocked:` outcome (B2). Write `./artifacts/live-comparison.md`. Table the baseline from `/home/coder/workspaces/IronClaude/.dev/sweeps/20261117-065633-sweep.md` (264 rows: 1 waiting, 263 could not determine, 50 skipped worker reads, 45 read workers with no contract, 5 working-rule matches overridden, 163 transcript rows) against the new run: counts per class, the size of the new "Settled workers with no contract read" group, the number of cap-skipped or time-budget-skipped reads and their reasons, and the elapsed time. State which Run was used and, if it is not the original, that the comparison is not matched. If no live Run is reachable or the owner has not authorized it, write the file with outcome `blocked` and the reason; do not substitute invented numbers.

Acceptance criteria:
- `./artifacts/live-comparison.md` exists with a baseline column and a new-run column for each count above (except the group-size column when the wording is not retained (R3-1)), or a single `blocked:` line with the reason.
- When a live sweep ran: the file names the Run id, the sweep report path and the date, and says whether the Run is the original. A file holding only the `blocked:` line satisfies this list (B3).
- No file outside this package and the sweep report directory was written by the live run, and no worktree or terminal was closed.
