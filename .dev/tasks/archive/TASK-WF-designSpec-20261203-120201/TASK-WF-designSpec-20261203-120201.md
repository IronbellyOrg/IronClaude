---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261203-120201
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Observer follow-up for issue 706: guide fixes, scale tests, a sweep JSON file and an observer join

Source: ./source.md
Goal: Deliver the work packages of the merged design for issue 706 (design file merged in pull request 1126): the three guide fixes, the scale-test grid, the sweep's JSON file with extra per-session facts, and the observer's read-only join that shows those facts in the row detail. Everything that depends on an open owner decision is gated, and stops and reports instead of guessing.

## Constraints

- Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep fixture field is never presented as an Orca field; every fact names its source.
- The three owner points below are open. Do not decide them. A task that is marked as gated must stop and report when its decision has no recorded answer.

DECISION NEEDED: Data source for items 1 to 4. The merged design assumes option (a): the sweep's version 1 JSON plus additive keys, saved as a file beside the report that the observer reads. The owner's ruling D1 on issue 409 (2026-12-03, as relayed by the coordinator; this run could not find it in the issue 409 comments, so it is unverified here) says to keep the observer's own collection, which is option (d) and reverses (a). On issue 706 the owner's comment of 2026-12-03 09:08Z answered "1) A", which is option (a). The two records conflict, so the owner must say which one stands. Phases 3, 4 and 5 and the sweep-file cases of Phase 6 depend on this answer; Phases 1 and 2 do not.

DECISION NEEDED: Who runs the sweep, and how often (question iv of the design). The observer never runs the sweep, so the age limit that decides when a sweep fact is called stale cannot be set until the owner names the runner and the interval (a scheduled job, the coordinator in its loop, or by hand only). Until then the view shows each fact's age and the note "no age limit set", never labels a fact stale, and shows "unknown" after a failed read.

DECISION NEEDED: Item 7 (recommendation text and watcher state). Found while planning, not part of the coordinator's two points: the merged design recommends facts only with watcher state listed as unavailable, but the owner's comment on issue 706 of 2026-12-03 09:08Z answered "3) B and c", which is read-only recommendation text and showing watcher state. Task 15 is gated on this answer.

- Release gate that needs a person with Orca access, outside this plan: the design's check V-8 (the observer's runtime dispatch id has the same text form as the sweep's `<dispatch>` in `orca:<dispatch>`) must be recorded as VERIFIED before the join of Task 13 is turned on for users. No task here can verify it without running an Orca command.

## Phase 1: Guide fixes left by pull request 708

## Task 1: Correct the frozen-marker sentence in the observer guide

Edit `docs/user-guide/observer.md` line 47, which says "A frozen worker carries the frozen marker in its status cell." The view sets that marker only when replaying a fixture: `src/superclaude/cli/observe/view.py` line 560 reads `frozen = bool(row.fixture_frozen) and mode == "fixture"`, and the guide itself says at line 43 and line 138 that Orca does not report a policy-frozen state. Rewrite the sentence so it says the marker appears only in a fixture replay (`--fixture`) and never in a live run.

Acceptance criteria:
- `docs/user-guide/observer.md` line 47 states that the frozen marker appears only when a fixture is replayed, and the sentence no longer contradicts lines 43 and 138 of the same file.
- Only `docs/user-guide/observer.md` changes; no file under `src/` or `tests/` is touched.
- A search of `docs/user-guide/observer.md` for "frozen marker" finds only the conditioned sentence.

## Task 2: Document the same-second export overwrite in the observer guide

Edit `docs/user-guide/observer.md`: the `e` key row (line 103) and the Files table row for the plain-text record (line 123) must say that two exports made in the same second overwrite each other. The code: `record_path` in `src/superclaude/cli/observe/export.py` (line 247) builds the file name from `view.meta.generated_at.replace(":", "-")`, and `write_atomic` (line 257) ends with `os.replace`, which replaces an existing file of the same name. Before writing the sentence, read where `generated_at` is set (the `SnapshotMeta` class at `src/superclaude/cli/observe/view.py` line 204 and its builder `_meta`) and state the real granularity.

Acceptance criteria:
- Both `docs/user-guide/observer.md` line 103 and line 123 carry the overwrite note, and the stated granularity matches the format of `generated_at` found in `view.py`.
- No file other than `docs/user-guide/observer.md` changes.
- The note is a plain statement of behaviour and does not promise a change to `record_path` or `write_atomic`.

## Task 3: Add the parallel-experiment case to the child-worktree bullet

Edit `docs/user-guide/orchestrator-mode.md` line 24, the bullet that starts "Workers that edit project files need their own worktree". Rule WC-11 in `src/superclaude/core/WORKER-CONTRACT.md` line 49 gives a worker its own child worktree "when it is a parallel experiment to compare or discard", a case the bullet does not name. Add that case with the wording of WC-11. Search `docs/` for other copies of the same bullet and list them in the task result; edit only copies that state the same two-case rule.

Acceptance criteria:
- The bullet in `docs/user-guide/orchestrator-mode.md` names the parallel-experiment case and still points to rule WC-11 in the worker contract.
- The added wording matches the condition quoted from `src/superclaude/core/WORKER-CONTRACT.md` line 49 and adds no case that WC-11 does not state.
- `src/superclaude/core/WORKER-CONTRACT.md` itself is not changed.

## Phase 2: Scale-test grid (item 6)

## Task 4: Map the existing fixtures to the scale grid

Write `./artifacts/scale-grid-inventory.md` in this package. Inputs: the `make_rows` helper and its callers in `tests/observe/test_fixtures.py` (`make_rows(50, 5)` near line 289 and the size pairs after it), and the fixture variants in `src/superclaude/cli/observe/fixtures/` (`base`, `uneven`, `shared-unmapped`, `historical`, `duplicate-out-of-order`, `missing-fields`, `source-loss` and the others in that folder). The grid is 5, 8 and 10 Runs against 50, 80 and 100 sessions, with these cases: uneven ownership, shared or unmapped worktrees, historical records, duplicate and out-of-order events, stale sources and missing fields. For every cell and case, record the test that covers it, or "missing". Synthetic Run counts are never described as real orchestrator capacity.

Acceptance criteria:
- `./artifacts/scale-grid-inventory.md` lists all nine size cells and all six cases, each with a covering test name from `tests/observe/` or the word "missing".
- Every statement about coverage names a test file and test function that exists on this branch.
- The file says in one sentence that synthetic Run counts are not real capacity.

## Task 5: Add the missing scale-grid combinations

Depends on: Task 4

Add only the combinations that `./artifacts/scale-grid-inventory.md` marks "missing", as tests in `tests/observe/test_fixtures.py` or a new `tests/observe/test_scale_grid.py`. Use `make_rows` and the existing fixture variants; render through the same helpers `tests/observe/test_render.py` uses, at 160, 116 and 80 columns, with NO_COLOR and with ASCII output.

Acceptance criteria:
- Every cell and case marked "missing" in `./artifacts/scale-grid-inventory.md` now has a named test, and `uv run pytest tests/observe/ -v` passes.
- Each new render test asserts the visible counts line (the "collected N / reported N" style line the guide shows at `docs/user-guide/observer.md` line 59) and that no row is dropped silently.
- No test calls synthetic Run counts real orchestrator capacity, and none changes a file under `src/`.

## Phase 3: Sweep writes a JSON file with extra per-session facts (gated on the data-source decision)

## Task 6: Publish the sweep JSON as a file beside the report

Gate: do not start until the owner has answered the first DECISION NEEDED line with option (a). If the answer is anything else, stop and report; do not improvise another source.

In `src/superclaude/cli/sweep/commands.py`, generalise `_publish` (line 155) by one parameter, the file suffix, and call it a second time after the report is published, with the JSON text and the name `<report stem>.json` so that `<stem>-2.md` pairs with `<stem>-2.json`. The JSON is still printed to standard output (lines 317 to 320), unchanged. A failure to publish the JSON file is not fatal: one stderr line `[sweep publish] json file not written: <reason>`, exit code 0, report and standard output unchanged. Update the module docstring (lines 5 and 6) that calls `_publish` the only writer. The caller of `_publish` is the `run` command only; the other readers of the standard output are `src/superclaude/cli/asks/relay.py` (`run_sweep` reads `payload["asks"]`) and the sweep tests.

Acceptance criteria:
- After `superclaude sweep run`, the sweeps folder holds the report and its `.json` pair; a same-second second run gives `-2.md` and `-2.json`.
- `tests/sweep/test_readonly.py` line 445 now expects exactly the report name and its `.json` name, and its snapshot diff still finds no other write; `uv run pytest tests/sweep -q` passes.
- A test for the failing JSON publish shows exit code 0, one stderr line of the stated form, the report present and the standard output identical to a normal run.
- `tests/sweep/test_asks.py` and any test that feeds `src/superclaude/cli/asks/relay.py` still pass.

## Task 7: Carry the branch and the origin repository in each worktree record

Depends on: Task 6

Gate: same as Task 6.

In `src/superclaude/cli/sweep/models.py`, add optional `branch` and `origin_repo` fields (default None) to `WorktreeState` (line 275). First check whether `StatusParse.branch_header` (line 256) already reaches `WorktreeState`; if it does not, carry it. In `src/superclaude/cli/sweep/probes.py`, add a reader over the same `git config --show-origin --list -z` bytes that `_filter_drivers` (line 1076) already parses, to extract `remote.origin.url` and store a lower-cased `owner/name`, or None when the URL is not a plain GitHub https or ssh form. The git allow-list `ALLOWED_GIT` (lines 89 to 101) and `check_git_args` (line 312) stay exactly as they are: no new git command.

Acceptance criteria:
- A test with canned config output covers an https URL, an ssh URL and an unrecognised URL and shows `origin_repo` as `owner/name` lower-cased or None.
- A test shows `ALLOWED_GIT` equals a stored copy of today's four entries.
- Every existing construction of `WorktreeState` in `src/superclaude/cli/sweep/` and `tests/sweep/` still works because the new fields default to None; `uv run pytest tests/sweep -q` passes.

## Task 8: Add the per-row detail object to the sweep JSON

Depends on: Task 7

Gate: same as Task 6.

In `src/superclaude/cli/sweep/report.py`, change `to_json` (line 809) so each row gains one object `detail` and each worktree entry gains `branch` and `origin_repo`. Row `detail` holds: `worktree_path` (from `row.orca.worktree_path`, `src/superclaude/cli/sweep/models.py` line 150), `branch`, `origin_repo`, `links` (`issue` with number, url and basis "branch name"; `pull_request` always null), `dimensions` (`lifecycle`, `health`, `result`, `freshness` as the strings on `SessionRow`; this includes the owner's answer that these four may become JSON keys, part of the first DECISION NEEDED line), `summary` and a per-field `source` tag. The summary is the fixed template `"{class}: {evidence}"` over `classification.class_name` and `classification.evidence`, with no free text. The issue number comes from the branch name with an optional `<login>/` prefix, then `issue-<N>`, then an optional `-<words>`; the URL is built as `https://github.com/<origin_repo>/issues/<N>` only when `origin_repo` is in a one-entry constant `LINKABLE_REPOS = {"ironbellyorg/ironclaude"}`, never from Orca's stored project id. `schema_version` stays 1 (`JSON_SCHEMA_VERSION` at `src/superclaude/cli/sweep/models.py` line 20). The only other producer of `to_json` output is `src/superclaude/cli/sweep/commands.py` line 319.

Acceptance criteria:
- A key-survival test in `tests/sweep/test_report.py` loads the JSON shape produced before this change and shows every existing key is still present with the same type, and `schema_version` is still 1.
- A table-driven test covers branch to issue number for `ironbelly/issue-706`, a login-less `issue-706-words`, `ironbelly/issue-706-plan`, `main` and `feature/x`, and shows a URL only for `ironbellyorg/ironclaude`.
- A row with no worktree gives null `detail` fields, never empty strings, and `phase`, `approval`, `admission`, `evidence_packet` and `tests_review` do not appear.
- `tests/sweep/test_asks.py` and `src/superclaude/cli/asks/relay.py` still read the `asks` list from the output; `uv run pytest tests/sweep -q` passes.

## Task 9: Map every sweep report section to a JSON key

Depends on: Task 8

Gate: same as Task 6.

Write `./artifacts/report-json-inventory.md` in this package. Read `SECTIONS` and `render` in `src/superclaude/cli/sweep/report.py` (the report is assembled near line 805) and `to_json` (line 809). For every report section, record the JSON key that carries it, or name it as an intended omission, or list it as blocked. The statement "the observer shows the same facts as the sweep" is made only for the mapped sections.

Acceptance criteria:
- `./artifacts/report-json-inventory.md` lists every entry of `SECTIONS` with one of: the JSON key, "intended omission" with a reason, or "blocked" with the blocker.
- Every JSON key it names exists in the output of `to_json` after Task 8.
- The file ends with one sentence stating which sections the observer may claim to match.

## Phase 4: Observer reads the file (gated on the data-source decision; the stale label also on the sweep-runner decision)

## Task 10: Create the observer's sweep-file reader

Depends on: Task 8

Gate: do not start until the owner has answered the first DECISION NEEDED line with option (a), including that the observer may read one local file besides Orca.

Create `src/superclaude/cli/observe/sweepfile.py` with the frozen `SweepRead` and `SweepRowFacts` types and the reader. Folder: `--sweep-dir` if given, otherwise the nearest ancestor of the current directory that holds `.dev/sweeps`, found by a filesystem check only, with no git. File: names matching `^\d{8}-\d{6}-sweep(-\d+)?\.json$` in that folder, found with `scandir` and `is_file(follow_symlinks=False)`, newest by `st_mtime_ns` with ties broken by the numeric suffix. Open once with `O_RDONLY | O_NOFOLLOW | O_CLOEXEC`, check `S_ISREG` on the opened descriptor, read at most `SWEEP_FILE_MAX_BYTES + 1` bytes from it, parse with a hook that rejects duplicate object keys, require `schema_version == 1`, drop `asks` right after parsing, skip rows that are not objects or lack a string `row_id`, and drop both copies of a repeated `row_id`. Every string kept passes `sanitize` from `src/superclaude/cli/observe/sanitize.py` (line 27). Failure reasons are fixed codes (`no-file`, `not-regular`, `too-large`, `parse`, `duplicate-key`, `schema`, `unreadable`) and never quote file content. Set `SWEEP_FILE_MAX_BYTES` from a measured file: build the 100-session fixture of the largest grid cell, measure its JSON, and set the limit at a stated multiple, recording the number in the test.

Acceptance criteria:
- `tests/observe/test_sweepfile.py` covers absent folder, empty folder, `-10` against `-2` names, a `.tmp` file, a symlink, a directory with a `.json` name, an oversize file, malformed JSON, duplicate keys and a wrong `schema_version`, and each gives the stated state and reason without raising.
- A test with an `asks` entry holding a marker string shows the marker appears in no `SweepRead` field and no reason code.
- A test with control sequences in `report_path`, a worktree path and `evidence` shows they are sanitized in the returned values.
- The reader imports no `subprocess` and runs no git or sweep command, shown by a test or grep check against a stored baseline of `src/superclaude/cli/observe/`.

## Task 11: Wire the reader into the collector and the command line

Depends on: Task 10

Gate: same as Task 10; the `--sweep-max-age` meaning also needs the second DECISION NEEDED line (until it is answered, an unset limit is the supported case).

In `src/superclaude/cli/observe/collector.py`, add one optional field `sweep: SweepRead | None = None` to `CycleResult` (line 38) and carry it in `_carry` (line 193); the constructors at lines 159, 256, 308 and 323 stay valid because of the default. In `Collector.run_once` (line 248) read the file after the Orca read, in the same thread, and skip the read when the chosen file's `st_mtime_ns` and size are unchanged. Keep the last good read only when a limit is set: with `--sweep-max-age` set, a failed read keeps the previous good facts labelled "stale (last good, read <age> ago)" while the scope root and Runs match and the age is under four times the limit, then "unknown"; with no limit set, nothing is kept and the sweep facts show "unknown" at once. Add the options `--sweep-dir` and `--sweep-max-age` to the `observe` group in `src/superclaude/cli/observe/commands.py` (the option list starts near line 450) and pass them to the collector. Give `FixtureSource` (line 92) matching sweep fixtures.

Acceptance criteria:
- `tests/observe/test_collector.py` shows a failed sweep read leaves every Orca-derived field unchanged, and shows the no-limit case gives "unknown" at once while the with-limit case keeps last-good facts until four times the limit.
- `tests/observe/test_adapter.py` (or a new stored-copy test) shows the allowed argv shapes and `FORBIDDEN_PREFIXES` are unchanged and the call cap of 5 per cycle is unchanged.
- `tests/observe/test_commands.py` shows both new options parse, are optional, and that the observer starts with neither set and says "sweep file: not configured".
- Every existing `CycleResult(` construction in `src/superclaude/cli/observe/collector.py` and `tests/observe/` still passes without edits.

## Task 12: Keep sweep content out of the export and the logs

Depends on: Task 11

Gate: same as Task 10.

In `src/superclaude/cli/observe/export.py` (`record_path` line 247, `write_atomic` line 257 and the record builders near lines 89 to 102, 158 and 207, which must be re-read first), allow only these new fields into the record and the snapshot: the sweep state code, the file age in whole seconds and, per row, the lifecycle word. Evidence, summary, worktree path, branch, links, `asks` and question text never enter the record, the snapshot or any log, and error messages use fixed reason codes only.

Acceptance criteria:
- A test in `tests/observe/test_export.py` feeds a sweep file whose `asks` hold a marker string and whose `evidence` and `worktree_path` hold other markers, exports while the question text is on screen, and shows none of the markers appear in the record, the snapshot or any log line.
- The existing export tests in `tests/observe/test_export.py` and `tests/observe/test_snapshot_schema.py` still pass, and the snapshot schema gains only the three allowed fields.

## Phase 5: View shows the facts (gated on the data-source decision; the item-7 task on its own decision)

## Task 13: Join the sweep rows to the observer rows and show them in the row detail

Depends on: Task 11

Gate: same as Task 10. The join is switched on for users only after the Orca-access release gate in Constraints is recorded as verified.

In `src/superclaude/cli/observe/view.py`, join the observer row's `dispatch_id` to the sweep key `orca:<dispatch>`: an empty, absent or UNKNOWN dispatch id never joins (`_sort_key` at line 480 already turns a missing id into an empty string). Outcomes are matched, "unknown (no sweep row)", "unknown (outside sweep scope)" when the row's Run is not in the file's `scope.runs`, "sweep data unavailable" and "not configured". Add a "sweep" group to `_inspector` (line 491) before the unavailable-facts lines, in this order: sweep file and age; class and rule; summary; the lifecycle word with a text label that reads under NO_COLOR and ASCII; the issue as "#N (from branch name)" with its URL when set; pull request "unknown (no source)"; branch; worktree path as copyable text; dispatch id; the duplicate note when present. Add one counts line "sweep rows N, observer rows M, sweep cut: yes or no". The `LINKED SESSION` desk pane built by `_desk` (line 888) reuses the group. No new list column. Update `inspector_line_bound` (line 1227; used at line 1264 and in `tests/observe/test_inspector_scroll.py`) for the longer detail.

Acceptance criteria:
- `tests/observe/test_view.py` covers an empty id, an unknown id, no sweep row, outside scope, matched and a duplicate row id, and each shows the stated text with no merge by guess.
- `tests/observe/test_inspector_scroll.py` passes with the longer inspector, and a row with no sweep data shows exactly the previous inspector lines plus the "sweep" group saying unknown.
- Orca-derived lines are identical with and without a sweep file.

## Task 14: Show the item-5 disclosure and the ask-relay line

Depends on: Task 13

Gate: same as Task 10. Item 5 follows the owner's answer "2) B" on issue 706 (disclose that the view cannot open sessions).

In `src/superclaude/cli/observe/view.py`, add to the row detail the line `("open session", "cannot open sessions from here")` next to the dispatch id and copyable worktree path, and add one snapshot-meta line "ask relay: last complete scan <time>" with its lapsed flag shown only as an "ask delivery overdue" warning (`SnapshotMeta` at line 204 and `_meta` near line 664). The `safety_net` values are the ask relay's scan and its 600 second delivery limit (`src/superclaude/cli/sweep/report.py` lines 18 to 21 and 919 to 925); they are never called sweep freshness or watcher health. No Orca command is added.

Acceptance criteria:
- The row detail of a joined row and of an unjoined row both show "cannot open sessions from here".
- The meta line names the ask relay, never the sweep or the watcher, and shows nothing when the file has no recorded scan.
- A test shows the adapter's allowed argv shapes are unchanged.

## Task 15: Item 7, recommendation text and watcher state (gated on the item-7 decision)

Depends on: Task 14

Gate: do not start until the owner has answered the third DECISION NEEDED line. If there is no recorded answer, stop and report.

Implement exactly the owner's answer in `src/superclaude/cli/observe/view.py`. If the answer is facts only: add ("watcher state", UNAVAILABLE) to the row detail, using `UNAVAILABLE` from `src/superclaude/cli/observe/view.py` line 113, and add no advice sentence. If the answer is read-only recommendation text and watcher state: the plan stops and reports, because no producer for recommendation text and no verified watcher source exist yet (the design lists both as unavailable), so a separate design step is needed first.

Acceptance criteria:
- With the facts-only answer, the row detail shows the watcher state as unavailable and `tests/observe/test_view.py` shows no advice string appears anywhere in the rendered view.
- With the other answer, the result of this task is a written stop report naming the missing producer, and no view code changes.

## Task 16: Render checks for the new row detail

Depends on: Task 13

Gate: same as Task 10.

Add render tests at 160, 116 and 80 columns, each with NO_COLOR and with ASCII output, with the "sweep" group present and absent, in `tests/observe/test_render.py` and `tests/observe/test_height_budget.py`. Include the case of a failed read after a good read with no age limit set.

Acceptance criteria:
- The lifecycle word is readable by text alone in the NO_COLOR and ASCII renders, and `tests/observe/test_height_budget.py` still passes at all three widths.
- The no-limit failed-read case shows "unknown" at once, no last-good fact and no "stale" label, and the same failure with a limit set shows the last-good facts labelled stale until the expiry.
- `uv run pytest tests/observe/ -v` passes.

## Phase 6: Sweep-file cases in the scale grid

## Task 17: Add the sweep-file cases to the scale grid

Depends on: Task 16

Gate: same as Task 10. This task also builds on the grid tests of Task 5 and the sweep fixtures of Task 11.

Extend the grid tests of Task 5 with the sweep-file cases: file absent, stale, oversize and an ambiguous join, at the same sizes (5, 8 and 10 Runs against 50, 80 and 100 sessions) and the same widths, NO_COLOR and ASCII. Use the sweep fixtures that Task 11 added to `FixtureSource`; no live sweep or Orca call.

Acceptance criteria:
- Each of the four sweep-file cases has a named test at each of the nine size cells, or a documented reason in `./artifacts/scale-grid-inventory.md` why a cell is not applicable.
- `uv run pytest tests/observe/ -v` passes and no test calls synthetic Run counts real orchestrator capacity.
