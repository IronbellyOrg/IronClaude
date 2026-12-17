---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261203-134138
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Observer follow-up for issue 706: guide fixes, scale tests, a sweep JSON file and an observer join

Source: ./source.md
Goal: Deliver the work packages of the merged design for issue 706 (design file merged in pull request 1126): the three guide fixes, the scale-test grid, the sweep's JSON file with extra per-session facts, and the observer's read-only join that shows those facts in the row detail. This is the third version of the plan: the first (package TASK-WF-designSpec-20261203-120201) and the second (package TASK-WF-designSpec-20261203-123603, merged in pull request 1137) were reviewed and replaced; the review findings of both are listed at the end of the source. Everything that depends on an open owner decision is gated, and stops and reports instead of guessing.

## Constraints

- Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep fixture field is never presented as an Orca field; every fact names its source.
- The two owner points below (Q4; Q5 to Q7) are open. Do not decide them. A task that is marked as gated must stop and report when its decision has no recorded answer.
- An owner answer counts as recorded only when the executor can read it in the run's brief or in a file the brief names. An answer that this plan quotes but the executor cannot find is unrecorded. When two recorded answers conflict, stop and report; never pick one.
- The quoted owner answers about items 5 and 7 ("2) B", "3) B and c" in the owner's comment of 2026-12-03 09:08Z on issue 706) were relayed to the planner by the coordinator. The planner could not find them in a file in the repository, so they are unverified here.
- OWNER RULING RECORDED (2026-12-03, final, relayed by the coordinator and written to `./artifacts/owner-answers.md` in this package): the dashboard does not read Orca directly; it reads the sweep report. Q1 is answered with option (a): the sweep's version 1 JSON plus additive keys, saved as a file beside the report that the observer reads. Q2 is answered yes: the observer may read that one local file besides Orca. Q3 is answered yes: the four dimensions become JSON keys (`detail.dimensions`). This reverses the ruling D1 on issue 409. The gates of Tasks 6, 8 and 10 are met by this record; a task still stops and reports if the record names anything other than (a), yes and yes.

DECISION NEEDED: Who runs the sweep, and how often (question Q4 of the design). The observer never runs the sweep, so the age limit that decides when a sweep fact is called stale cannot be given a number until the owner names the runner and the interval (a scheduled job, the coordinator in its loop, or by hand only). The limit option and the stale label are built anyway (Tasks 11 and 12) and are only active when `--sweep-max-age` is passed; until a number exists the view shows each fact's age and the note "no age limit set", never labels a fact stale, and shows "unknown" after a failed read.

DECISION NEEDED: Items 5 and 7 and the read-only boundary (questions Q5, Q6 and Q7). Item 7 (recommendation text and watcher state): the merged design recommends facts only with watcher state listed as unavailable, but the owner's comment of 2026-12-03 09:08Z on issue 706 answered "3) B and c", which is read-only recommendation text and showing watcher state. Item 5 (opening a session) follows the owner's relayed answer "2) B": disclose that the view cannot open sessions. The read-only boundary (Q7, "read-only here; stable ids only") has no recorded answer. Task 15 needs Q5 and Q7 recorded for the open-session line, and builds the ask-relay line only when Q6 is also recorded as facts only; Task 13 needs Q7 recorded as "read-only here; stable ids only" and stops and reports on any other answer, and Task 16 needs Q6 recorded.

- Release gate that needs a person with Orca access, outside this plan: the design's check V-8 (the observer's runtime dispatch id has the same text form as the sweep's `<dispatch>` in `orca:<dispatch>`) must be recorded as VERIFIED before the join of Task 13 reaches users. No task here can verify it without running an Orca command. The join is built behind one constant `JOIN_ENABLED` in `src/superclaude/cli/observe/view.py`, set to True only when V-8 is recorded as verified; until then, or when V-8 is recorded as failed, every row reads "unknown (no sweep row)" and everything else in Tasks 13 to 18 ships normally. The merge hold covers only the change that sets `JOIN_ENABLED` to True.

## Phase 1: Guide fixes left by pull request 708

## Task 1: Correct the frozen-marker sentence in the observer guide

Edit `docs/user-guide/observer.md` line 47, which says "A frozen worker carries the frozen marker in its status cell." The view sets that marker only when replaying a fixture: `src/superclaude/cli/observe/view.py` line 560 reads `frozen = bool(row.fixture_frozen) and mode == "fixture"`, and the guide itself says at line 43 and line 138 that Orca does not report a policy-frozen state. Rewrite the sentence so it says the marker appears only in a fixture replay (`--fixture`) and never in a live run.

Acceptance criteria:
- `docs/user-guide/observer.md` line 47 states that the frozen marker appears only when a fixture is replayed, and the sentence no longer contradicts lines 43 and 138 of the same file.
- Only `docs/user-guide/observer.md` changes; no file under `src/` or `tests/` is touched.
- A search of `docs/user-guide/observer.md` for "frozen marker" finds only the conditioned sentence.

## Task 2: Document the same-second export overwrite in the observer guide

Edit `docs/user-guide/observer.md`: the `e` key row (line 103) and the Files table row for the plain-text record (line 123) must say that two exports made in the same second overwrite each other. The code: `record_path` in `src/superclaude/cli/observe/export.py` (line 247) builds the file name from `view.meta.generated_at.replace(":", "-")`, and `write_atomic` (line 257) ends with `os.replace`, which replaces an existing file of the same name. Before writing the sentence, read where `generated_at` is set (the `SnapshotMeta` class at `src/superclaude/cli/observe/view.py` line 204 and its builder `_meta`) and state the real granularity (`format_utc_iso` in `src/superclaude/cli/observe/parse.py` writes whole seconds).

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

Write `./artifacts/scale-grid-inventory.md` in this package. Inputs: the `make_rows` helper, defined in `tests/observe/conftest.py` (near line 179), and its callers in `tests/observe/test_fixtures.py` (`make_rows(50, 5)` near line 289 and the size pairs after it), and the fixture variants in `src/superclaude/cli/observe/fixtures/` (`base`, `uneven`, `shared-unmapped`, `historical`, `duplicate-out-of-order`, `missing-fields`, `source-loss` and the others in that folder). The grid is 5, 8 and 10 Runs against 50, 80 and 100 sessions, with these cases: uneven ownership, shared or unmapped worktrees, historical records, duplicate and out-of-order events, stale sources and missing fields. For every cell and case, record the test that covers it, or "missing". Synthetic Run counts are never described as real orchestrator capacity.

Acceptance criteria:
- `./artifacts/scale-grid-inventory.md` lists all nine size cells and all six cases, each with a covering test name from `tests/observe/` or the word "missing".
- Every statement about coverage names a test file and test function that exists on this branch.
- The file names `tests/observe/conftest.py` as the home of `make_rows` and `tests/observe/test_fixtures.py` as a caller, and says in one sentence that synthetic Run counts are not real capacity.

## Task 5: Add the missing scale-grid combinations

Depends on: Task 4

Add only the combinations that `./artifacts/scale-grid-inventory.md` marks "missing", as tests in `tests/observe/test_fixtures.py` or a new `tests/observe/test_scale_grid.py`. Use `make_rows` and the existing fixture variants; render through the same helpers `tests/observe/test_render.py` uses, at 160, 116 and 80 columns, with NO_COLOR and with ASCII output.

Acceptance criteria:
- Every cell and case marked "missing" in `./artifacts/scale-grid-inventory.md` now has a named test, and `uv run pytest tests/observe/ -v` passes.
- Each new render test asserts the visible counts line (the "collected N / reported N" style line the guide shows at `docs/user-guide/observer.md` line 59) and that no row is dropped silently.
- No test calls synthetic Run counts real orchestrator capacity, and none changes a file under `src/`.

## Phase 3: Sweep writes a JSON file with extra per-session facts (gated on the data-source decision)

## Task 6: Publish the sweep JSON as a file beside the report

Gate: the owner ruling recorded in the Constraints (Q1 = option (a)) must be readable in `./artifacts/owner-answers.md`. If the record names anything else, stop and report; do not improvise another source.

In `src/superclaude/cli/sweep/commands.py`, generalise `_publish` (line 155) so that a second call after the report is published takes the exact path of the report just published (returned by the first call) and the suffix `.json`, and tries only the name `<report stem>.json` under the same temp-file-then-link rule, never probing for another free name; so `<stem>-2.md` pairs with `<stem>-2.json`, and when that one name is taken or the write fails the JSON is not written. The JSON is still printed to standard output (lines 317 to 320), unchanged. A failure to publish the JSON file is not fatal: one stderr line `[sweep publish] json file not written: <reason>`, exit code 0, report and standard output unchanged. Update the module docstring (lines 5 and 6) that calls `_publish` the only writer. The caller of `_publish` is the `run` command only. The reader of the standard output is `src/superclaude/cli/asks/relay.py` (`run_sweep` reads `payload["asks"]`); Task 8 lists every reader found by search.

Acceptance criteria:
- After `superclaude sweep run`, the sweeps folder holds the report and its `.json` pair; a same-second second run gives `-2.md` and `-2.json`.
- `tests/sweep/test_readonly.py` line 445 now expects exactly the report name and its `.json` name, and its snapshot diff still finds no other write; `uv run pytest tests/sweep -q` passes.
- A test for the failing JSON publish shows exit code 0, one stderr line of the stated form, the report present and the standard output identical to a normal run.
- A test shows a failed JSON publish followed by a same-second second run never leaves a mismatched pair: the second report is `-2.md` and its JSON is `-2.json`, or no JSON is written for it.
- The existing relay tests in `tests/asks/` still pass.

## Task 7: Carry the branch name and the origin repository in each worktree record

Depends on: Task 6

Gate: same as Task 6.

In `src/superclaude/cli/sweep/models.py`, add optional `branch` and `origin_repo` fields (default None) to `WorktreeState` (line 275). `StatusParse.branch_header` (line 256) holds the whole status header, for example `name...origin/name [ahead 1]` (`parse_status` in `src/superclaude/cli/sweep/probes.py`, lines 608 to 649, keeps it unsplit). Carry the branch name only: the text before `...` and before ` [`; `No commits yet on <name>` gives `<name>`; `HEAD (no branch)` gives None. In `src/superclaude/cli/sweep/probes.py`, add a reader over the same `git config --show-origin --list -z` bytes that `_filter_drivers` (line 1076) already parses (today `_filter_blocks_status` at line 1101 reads those bytes and returns only a bool, and `_worktree_state(path, status, packages)` at line 1026 never receives them: change both so the bytes or the parsed `origin_repo` reach `_worktree_state`; a worktree whose status was blocked by a filter driver is built with status None and keeps branch None and origin_repo None), to extract `remote.origin.url` and store a lower-cased `owner/name`, or None when the URL is not a plain GitHub https or ssh form. The git allow-list `ALLOWED_GIT` (lines 89 to 101) and `check_git_args` (line 312) stay exactly as they are: no new git command.

Acceptance criteria:
- A table-driven test covers these headers and shows the stored branch: `main`, `ironbelly/issue-706...origin/ironbelly/issue-706 [ahead 1]`, `ironbelly/issue-706...origin/ironbelly/issue-706 [gone]`, `main...origin/main`, `No commits yet on main`, `HEAD (no branch)`.
- A test with canned config output covers an https URL, an ssh URL and an unrecognised URL and shows `origin_repo` as `owner/name` lower-cased or None.
- A test shows a worktree whose status was blocked by a filter driver has branch None and origin_repo None.
- A test shows `ALLOWED_GIT` equals a stored copy of today's four entries.
- Every existing construction of `WorktreeState` in `src/superclaude/cli/sweep/` and `tests/sweep/` still works because the new fields default to None; `uv run pytest tests/sweep -q` passes.

## Task 8: Add the per-row detail object to the sweep JSON

Depends on: Task 7

Gate: same as Task 6, and the recorded owner ruling answers Q3 yes. If the record says Q3 is no, add everything below except `dimensions`, and say so in the task result.

In `src/superclaude/cli/sweep/report.py`, change `to_json` (line 809) so each row gains one object `detail` and each worktree entry gains `branch` and `origin_repo`. Row `detail` holds: `worktree_path` (from `row.orca.worktree_path`, `src/superclaude/cli/sweep/models.py` line 150), `branch`, `origin_repo`, `links` (`issue` with number, url and basis "branch name"; `pull_request` always null), `dimensions` (`lifecycle`, `health`, `result`, `freshness` as the strings on `SessionRow`), `summary` and a per-field `source` tag. The summary is the fixed template `"{class}: {evidence}"` over `classification.class_name` and `classification.evidence`, with no free text. The issue number comes from the branch name with an optional `<login>/` prefix, then `issue-<N>`, then an optional `-<words>`; the URL is built as `https://github.com/<origin_repo>/issues/<N>` only when `origin_repo` is in a one-entry constant `LINKABLE_REPOS = {"ironbellyorg/ironclaude"}`, never from Orca's stored project id. `schema_version` stays 1 (`JSON_SCHEMA_VERSION` at `src/superclaude/cli/sweep/models.py` line 20). A row with no worktree has null `worktree_path`, `branch`, `origin_repo` and issue link only; its dimensions, summary and source tags are still written. Migrate the existing guard `test_ten_dimensions_are_sessions_columns_and_not_json_keys` in `tests/sweep/test_report.py` (R1-01): it defines `DIMENSION_KEYS` and `ROW_KEYS` near lines 1590 to 1612, and near lines 1659 and 1660 asserts that `json_keys(payload)`, which walks every nesting level, is disjoint from `DIMENSION_KEYS` and that every row's keys equal `ROW_KEYS`; both assertions fail once `detail` exists. The migrated guard allows the additive row key `detail` (so a row's keys equal `ROW_KEYS` plus `detail`), allows the four keys `lifecycle`, `health`, `result` and `freshness` only under `detail.dimensions` and only when Q3 is answered yes, and still fails when any dimension key appears at the row top level or anywhere else in the payload (`phase`, `approval`, `admission`, `evidence_packet`, `tests_review` and `freshness_age_s` never appear). The Sessions table column assertions in the same test stay as they are. Also migrate the exact-key golden test in `tests/sweep/test_cli_contract.py` (N1), a second guard beside the one in `tests/sweep/test_report.py` named above: `_misfits` (near lines 1028 to 1035) fails on any key set that differs from the spec, so `test_golden_v1_keys_and_types_at_every_level` (near line 1079) fails once `detail` exists. Extend `_ROW` (near line 947) with `detail`, given its own key and type structure matching what this task writes (`worktree_path`, `branch`, `origin_repo` string or None; `links`; `dimensions`; `summary`; `source`), and extend `_WORKTREE` (near line 962) with `branch` and `origin_repo`, each string or None. The rest of the golden key set stays unchanged. List in the task result every reader of the sweep JSON found by a search of `src/` and `tests/` (the first is `src/superclaude/cli/asks/relay.py`, `run_sweep`, line 37); a name that only tests transcript parsing, such as `tests/sweep/test_asks.py`, is not an output reader.

Acceptance criteria:
- A key-survival test in `tests/sweep/test_report.py` loads the JSON shape produced before this change and shows every existing key is still present with the same type, and `schema_version` is still 1.
- A table-driven test covers branch to issue number for `ironbelly/issue-706`, a login-less `issue-706-words`, `ironbelly/issue-706-plan`, `main` and `feature/x`, and shows a URL only for `ironbellyorg/ironclaude`.
- A row with no worktree gives null path, branch, origin and issue link, still gives its dimension strings, summary and source tags, and `phase`, `approval`, `admission`, `evidence_packet` and `tests_review` do not appear.
- The migrated guard in `tests/sweep/test_report.py` (R1-01) passes on the changed `to_json`: a row's keys equal `ROW_KEYS` plus `detail`, the four dimension keys appear only under `detail.dimensions` (and only when Q3 is answered yes), and a test that injects a dimension key at a row's top level, or a key such as `phase` anywhere, makes the guard fail; the report-column assertions of that test still hold.
- The golden test `test_golden_v1_keys_and_types_at_every_level` in `tests/sweep/test_cli_contract.py` passes on the changed `to_json` with `_ROW` extended by `detail` and `_WORKTREE` extended by `branch` and `origin_repo`, and the rest of `GOLDEN_V1` is unchanged (N1).
- A test in `tests/asks/` runs `run_sweep` in `src/superclaude/cli/asks/relay.py` with a stand-in sweep process whose standard output is the JSON produced by the changed `to_json`, and shows the `asks` list is read and the call returns a payload.
- The task result lists every reader found by search, and `uv run pytest tests/sweep tests/asks -q` passes.

## Task 9: Map every sweep report section to a JSON key

Depends on: Task 8

Gate: same as Task 6.

Write `./artifacts/report-json-inventory.md` in this package. Read `SECTIONS` and `render` in `src/superclaude/cli/sweep/report.py` (the report is assembled near line 805) and `to_json` (line 809). For every report section, record the JSON key that carries it, or name it as an intended omission, or list it as blocked. The statement "the observer shows the same facts as the sweep" is made only for the mapped sections.

Acceptance criteria:
- `./artifacts/report-json-inventory.md` lists every entry of `SECTIONS` with one of: the JSON key, "intended omission" with a reason, or "blocked" with the blocker.
- Every JSON key it names exists in the output of `to_json` after Task 8.
- The file ends with one sentence stating which sections the observer may claim to match.

## Phase 4: Observer reads the file (gated on the data-source decision)

## Task 10: Create the observer's sweep-file reader

Depends on: Task 8

Gate: the recorded owner ruling must say option (a) and that the observer may read one local file besides Orca (Q2 = yes); if the record says anything else, stop and report.

Create `src/superclaude/cli/observe/sweepfile.py` with the frozen `SweepRead` and `SweepRowFacts` types and the reader. Folder: `--sweep-dir` if given; otherwise, only when the caller allows the automatic search (the live run does, a fixture replay does not, see Task 11), the nearest ancestor of the current directory that holds `.dev/sweeps`, found by a filesystem check only, with no git. With neither a folder nor the automatic search the state is NOT_CONFIGURED. File: names matching `^\d{8}-\d{6}-sweep(-\d+)?\.json$` in that folder, found with `scandir` and `is_file(follow_symlinks=False)`, newest by `st_mtime_ns` with ties broken by the numeric suffix. The scan stops after `SWEEP_DIR_MAX_ENTRIES` entries (a named constant, chosen from the folder sizes the sweep can reach, because the sweep never deletes old reports and now leaves two files per run) and a folder over the bound gives state UNAVAILABLE with reason `too-many`. Open once with `O_RDONLY | O_NOFOLLOW | O_CLOEXEC`, check `S_ISREG` on the opened descriptor, read at most `SWEEP_FILE_MAX_BYTES + 1` bytes from it, parse with a hook that rejects duplicate object keys, require `schema_version == 1` and require `observed_at`, `collected`, `scope` and `rows` to be present with the right types (a miss gives reason `schema`), drop `asks` right after parsing, skip rows that are not objects or lack a string `row_id` and count them in `bad_rows`, and drop both copies of a repeated `row_id`. Rows are keyed by the text after `orca:` in `row_id`; a row whose `row_id` does not start with `orca:` (for example `transcript:<sid>`) is kept out of the join key map, counts in `sweep_rows` and not in `bad_rows`. `collected_end` is the epoch value converted from the ISO text of `collected.end` (`to_json` writes it as ISO text, `src/superclaude/cli/sweep/report.py` lines 818 to 821). `SweepRowFacts` carries `cls`, `rule`, `evidence`, `policy`, `safe_to_close_reason`, `lifecycle`, `health`, `result`, `summary`, `worktree_path`, `branch`, `issue_number`, `issue_url` and `duplicate_note`; the design's own type at `source.md` lines 175 to 178 lacks `policy` and `safe_to_close_reason` although its line 194 requires them, and this task overrides the design there. Every string kept passes `sanitize` from `src/superclaude/cli/observe/sanitize.py` (line 27). Failure reasons are fixed codes (`no-file`, `not-regular`, `too-large`, `too-many`, `parse`, `duplicate-key`, `schema`, `unreadable`) and never quote file content. Set `SWEEP_FILE_MAX_BYTES` from a measured file: build the 100-session fixture of the largest grid cell with person rows (`transcript:` ids), an `asks` list and the `detail` object on every row, measure its JSON, and set the limit at a stated multiple, recording the number in the test. A valid version-1 file whose rows lack `detail` (written by Task 6 before Task 8) is read as state OK: those rows give unknown facts and are not bad rows.

Acceptance criteria:
- `tests/observe/test_sweepfile.py` covers absent folder, empty folder, `-10` against `-2` names, a `.tmp` file, a symlink, a directory with a `.json` name, an oversize file, a folder with more entries than `SWEEP_DIR_MAX_ENTRIES`, malformed JSON, duplicate keys, a wrong `schema_version`, and a version-1 file with `rows` as a string, with `collected` missing and with `scope` of the wrong type, and each gives the stated state and reason without raising.
- A test with an `asks` entry holding a marker string shows the marker appears in no `SweepRead` field and no reason code.
- A test with control sequences in `report_path`, a worktree path and `evidence` shows they are sanitized in the returned values.
- A test shows a `transcript:` row counts in `sweep_rows`, is absent from the join key map and does not count in `bad_rows`, and a non-object row counts in `bad_rows`.
- A test shows `policy` and `safe_to_close_reason` are present and sanitized in `SweepRowFacts`, and `collected_end` equals the epoch of the ISO text.
- A test shows a version-1 file whose rows have no `detail` reads as state OK with unknown facts for those rows and nothing in `bad_rows`.
- A test shows a missing `observed_at` and an `observed_at` of the wrong type each give reason `schema`.
- A test shows that with the automatic search switched off and no `--sweep-dir` the state is NOT_CONFIGURED even when an ancestor holds `.dev/sweeps`.
- `src/superclaude/cli/observe/` has no new `subprocess` import and no git, Orca or `sweep run` call other than the file reader, shown by a test that checks imports and call sites against a stored baseline (the check does not search for the bare text `git` or `transcript`, which already match unrelated words such as "digit" in `render.py`, `terminal.py` and `view.py`).

## Task 11: Wire the reader into the collector and the command line

Depends on: Task 10

Gate: same as Task 10.

In `src/superclaude/cli/observe/collector.py`, add one optional field `sweep: SweepRead | None = None` to `CycleResult` (line 38) and carry it in `_carry` (line 193); the constructors at lines 159, 256, 308 and 323 stay valid because of the default. In `Collector.run_once` (line 248) read the file after the Orca read, in the same thread, and skip the read when the chosen file's `st_mtime_ns` and size are unchanged and the previous read succeeded; a skipped read reuses the previous `SweepRead` and the view still recomputes the age on every cycle. A failed read, a deleted file or a different newest file is never reused and is read again on the next cycle. The collector decides nothing about staleness (its own contract, `src/superclaude/cli/observe/collector.py` lines 1 to 5): it only keeps the previous good read as `last_good` when `--sweep-max-age` is set, and keeps nothing when no limit is set. Add the options `--sweep-dir` and `--sweep-max-age` to the `observe` group in `src/superclaude/cli/observe/commands.py` (the option list starts near line 450) and pass them to the collector. A fixture replay (`--fixture`, `FixtureSource` at line 92) switches the automatic folder search off, so it never reads the real `.dev/sweeps` folder, and `FixtureSource` gets matching sweep fixtures, which it hands to the reader as an explicit folder.

Acceptance criteria:
- `tests/observe/test_collector.py` shows a failed sweep read leaves every Orca-derived field unchanged, shows `last_good` is kept after a failed read only when a limit is set and is empty when no limit is set, and shows no staleness field is added to `CycleResult`.
- A test shows a skipped read (same `st_mtime_ns` and size) reuses the previous `SweepRead` without opening the file again, and a failed previous read, a deleted file and a different newest file are each read again on the next cycle.
- `tests/observe/test_adapter.py` (or a new stored-copy test) shows the allowed argv shapes and `FORBIDDEN_PREFIXES` are unchanged and the call cap of 5 per cycle is unchanged.
- `tests/observe/test_commands.py` shows both new options parse, are optional, and that with neither set (run from a temporary folder with no ancestor `.dev/sweeps`) the reader state is NOT_CONFIGURED; the on-screen text "sweep file: not configured" is checked in Task 12.
- A test run from inside this repository checkout with `--fixture` shows the sweep state comes from the fixture's own sweep files and the real `.dev/sweeps` folder is never opened.
- Every existing `CycleResult(` construction in `src/superclaude/cli/observe/collector.py` and `tests/observe/` still passes without edits.

## Task 12: Show the age, the skew label and the stale label in the view

Depends on: Task 11

Gate: same as Task 10. The stale label needs no number from the owner: it is built behind `--sweep-max-age` now and only the choice of a number waits for the first DECISION NEEDED line.

In `src/superclaude/cli/observe/view.py`, compute the sweep file's age as the injected clock's wall time (`view.py` line 559) minus `collected_end`, on every cycle. A `collected_end` more than `SKEW_TOLERANCE_S = 1.0` seconds in the future shows the label "clock skew" and no age, and a skewed read is never used as last good. With no limit set the view shows the age and the note "no age limit set", never the word stale, and after a failed read shows "unknown" at once with no last-good fact. With `--sweep-max-age` set, a good read whose age is over the limit is labelled "stale"; after a failed read the previous good facts are labelled "stale (last good, read <age> ago)" only while the sweep folder the reader resolved is the folder of that last good read and the Run set the observer shows equals the `scope.runs` recorded in that last good read (read how `view.py` near line 603 and `snapshot.scope` expose the Runs first, and state the comparison used in the task result) and its age is under four times the limit, and then show "unknown". The constant `SKEW_TOLERANCE_S` has no field evidence behind it; say so in a code comment.

Acceptance criteria:
- `tests/observe/test_view.py` covers: no file, a good read under the limit, a good read over the limit labelled stale, a skewed read (label "clock skew", no age), no limit with the note "no age limit set", a failed read with no limit (unknown at once, no last-good fact, no stale label, and the note "no age limit set" still shown), and a failed read with a limit (last good labelled stale until four times the limit, then unknown).
- A test shows a skewed read followed by a failed read, with a limit set, gives "unknown" and never shows the skewed read's facts as last good.
- A test shows a cycle whose read was skipped still gets a newer age than the cycle before it.
- A test shows the last-good facts are dropped when the resolved sweep folder or the Run set differs from the recorded one.
- A test run from a temporary folder with no ancestor `.dev/sweeps` shows the view says "sweep file: not configured".
- Orca-derived lines are identical in every case above.

## Phase 5: View shows the facts, the export stays clean (gated)

## Task 13: Join the sweep rows to the observer rows and show them in the row detail

Depends on: Task 9, Task 12

Gate: same as Task 10, and the owner has recorded Q7 as "read-only here; stable ids only" (second DECISION NEEDED line); if Q7 has no recorded answer or any other recorded answer, stop and report (R3-B3). The join is behind `JOIN_ENABLED` (see Constraints): it stays False until the Orca-access release gate (V-8) is recorded as verified, and only the change that sets it True is held.

In `src/superclaude/cli/observe/view.py`, join the observer row's `dispatch_id` to the sweep key `orca:<dispatch>`: an empty, absent or UNKNOWN dispatch id never joins (`_sort_key` at line 480 already turns a missing id into an empty string). Outcomes are matched, "unknown (no sweep row)", "unknown (outside sweep scope)" when the row's Run is not in the file's `scope.runs`, "sweep data unavailable" and "not configured". Add a "sweep" group to `_inspector` (line 491) before the unavailable-facts lines, in this order: sweep file and age (from Task 12); class and rule; evidence; policy; safe-to-close reason; summary; the lifecycle word with a text label that reads under NO_COLOR and ASCII; the issue as "#N (from branch name)" with its URL when set; pull request "unknown (no source)"; branch; worktree path as copyable text; dispatch id; the duplicate note when present. Add one counts line "sweep rows N, observer rows M, sweep cut: yes or no" where N counts every valid sweep row including `transcript:` rows. The `LINKED SESSION` desk pane built by `_desk` (line 888) reuses the group. No new list column. Check `inspector_line_bound` (line 1227; used at line 1264 and in `tests/observe/test_inspector_scroll.py`): it sums over any number of fields, so change it only if the check shows it is wrong. The statement that the observer shows the same facts as the sweep is made only for the sections `./artifacts/report-json-inventory.md` maps.

Acceptance criteria:
- `tests/observe/test_view.py` covers an empty id, an unknown id, no sweep row, outside scope, matched and a duplicate row id, and each shows the stated text with no merge by guess.
- A test shows a matched row displays the verbatim class, rule, evidence, policy and safe-to-close reason from the file, and the lifecycle word.
- A test shows `transcript:` rows count in "sweep rows N" and never join.
- A test shows that with `JOIN_ENABLED` False every row reads "unknown (no sweep row)" and the rest of the sweep group still shows, and with it True a matched row shows its facts.
- `tests/observe/test_inspector_scroll.py` passes with the longer inspector, and a row with no sweep data shows the inspector lines it had before this task, unchanged, plus the "sweep" group saying unknown (the test names the later lines of Tasks 15 and 16 that it ignores, so it stays true after they land).
- Orca-derived lines are identical with and without a sweep file.

## Task 14: Keep sweep content out of the export and the logs

Depends on: Task 13

Gate: same as Task 10.

In `src/superclaude/cli/observe/export.py` (`record_path` line 247, `write_atomic` line 257; the row builders to change are `_row_line` near line 53, `_row_dict` near line 141 and `snapshot_dict` near line 183, and the question builders near lines 89 to 102 and 158 are not row builders), allow only these new fields into the record and the snapshot: the sweep state code, the file age in whole seconds (left out when the read is skewed or absent) and, per row, the lifecycle word. Evidence, summary, policy, safe-to-close reason, worktree path, branch, links, `asks` and question text never enter the record, the snapshot or any log, and error messages use fixed reason codes only.

Acceptance criteria:
- A test in `tests/observe/test_export.py` feeds a sweep file whose `asks` hold a marker string and whose `evidence`, `policy`, `safe_to_close.reason`, `summary`, `branch`, issue link and `worktree_path` hold other markers, exports while the question text is on screen, and shows none of the markers appear in the record, the snapshot or any log line.
- The existing export tests in `tests/observe/test_export.py` and `tests/observe/test_snapshot_schema.py` still pass, and the snapshot schema gains only the three allowed fields.

## Task 15: Show the item-5 disclosure and the ask-relay line

Depends on: Task 13

Gate: same as Task 10, plus recorded answers to Q5 and Q7 for the open-session line (second DECISION NEEDED line), where Q7 must be recorded as "read-only here; stable ids only"; on no recorded Q7 answer or any other recorded answer, stop and report (R3-B3). Item 5 follows the owner's relayed answer "2) B" on issue 706 (disclose that the view cannot open sessions); if that answer is not recorded where the executor can read it, stop and report. The ask-relay line has its own gate (R3-B1): it sits behind one constant `ASK_RELAY_LINE_ENABLED` in `src/superclaude/cli/observe/view.py`, set to True only when Q6 is recorded as facts only (the design ties it to the item-7 answer; same pattern as `JOIN_ENABLED`). If Q6 has no recorded answer, or the recorded answer is not facts only, the constant stays False, the view shows the open-session line only and no ask-relay line; Task 16 then decides item 7. These lines need no sweep file, but they are part of the same row-detail group as Task 13, so they wait for that task on purpose.

In `src/superclaude/cli/observe/view.py`, add `("open session", "cannot open sessions from here")` to the unavailable-facts entries (the pattern at `UNAVAILABLE_FACTS`, line 134), and show it in the row detail next to the dispatch id and the copyable worktree path. When `ASK_RELAY_LINE_ENABLED` is True, add one screen-only line "ask relay: last complete scan <time>" with its lapsed flag shown only as an "ask delivery overdue" warning. Do not draw it through `_meta` (near line 664): `_meta` returns `SnapshotMeta` (line 204), the typed values the JSON snapshot reads, and draws nothing on screen. Draw it in a screen-only place instead, a header line field such as `screen_header2` near line 374 if it exists on this branch, else the inspector; the scan time and the lapsed flag are never added to the JSON snapshot or the plain-text record (Task 14 allows three fields only). The `safety_net` values are the ask relay's scan and its 600 second delivery limit (`src/superclaude/cli/sweep/report.py` lines 18 to 21 and 919 to 925); they are never called sweep freshness or watcher health. No Orca command is added.

Acceptance criteria:
- The row detail of a joined row and of an unjoined row both show "cannot open sessions from here".
- With `ASK_RELAY_LINE_ENABLED` True (set only for a recorded Q6 answer of facts only), the view shows the ask-relay line, it names the ask relay and never the sweep or the watcher, it shows nothing when the file has no recorded scan, and a test shows neither the scan time nor the lapsed flag reaches the snapshot or the record.
- With `ASK_RELAY_LINE_ENABLED` False, the view shows the open-session line and no ask-relay line; a test sets the constant to each of its two values and shows both outcomes (R3-B1). The constant is True in the shipped code only when Q6 is recorded as facts only.
- A test shows the adapter's allowed argv shapes are unchanged.

## Task 16: Item 7, recommendation text and watcher state (gated on the item-7 decision)

Depends on: Task 15

Gate: do not start until the owner has recorded an answer to Q6 (second DECISION NEEDED line). If there is no recorded answer, or two recorded answers conflict, stop and report. This task waits for Task 15 and through it for the whole data-source chain on purpose: it adds its line to the same row-detail group, and a line built before that group exists would be thrown away.

Implement exactly the owner's answer in `src/superclaude/cli/observe/view.py`. If the answer is facts only: add ("watcher state", UNAVAILABLE) to the row detail, using `UNAVAILABLE` from `src/superclaude/cli/observe/view.py` line 113, and add no advice sentence. Also set `ASK_RELAY_LINE_ENABLED` in `src/superclaude/cli/observe/view.py` to True if Task 15 shipped it False (N2). If the answer is read-only recommendation text and watcher state: the plan stops and reports, because no producer for recommendation text and no verified watcher source exist yet (the design lists both as unavailable), so a separate design step is needed first.

Acceptance criteria:
- With the facts-only answer, the row detail shows the watcher state as unavailable and `tests/observe/test_view.py` shows no advice string appears anywhere in the rendered view.
- With the facts-only answer, `ASK_RELAY_LINE_ENABLED` is True and the ask-relay line shows in the view (N2).
- With the other answer, the result of this task is a written stop report naming the missing producer, and no view code changes.
- After a facts-only run, the existing `tests/observe/test_render.py` and `tests/observe/test_height_budget.py` are run again and pass at 160, 116 and 80 columns.

## Task 17: Render checks for the new row detail

Depends on: Task 15

Gate: same as Task 10. Task 16 may end as a stop report, so this task does not depend on it.

Add render tests at 160, 116 and 80 columns, each with NO_COLOR and with ASCII output, with the "sweep" group present and absent, in `tests/observe/test_render.py` and `tests/observe/test_height_budget.py`. Include the case of a failed read after a good read with no age limit set, the skewed read, and the lines added by Task 15.

Acceptance criteria:
- The lifecycle word is readable by text alone in the NO_COLOR and ASCII renders, and `tests/observe/test_height_budget.py` still passes at all three widths.
- The no-limit failed-read case shows "unknown" at once, no last-good fact, no "stale" label and the note "no age limit set", and the same failure with a limit set shows the last-good facts labelled stale until the expiry.
- `uv run pytest tests/observe/ -v` passes.

## Phase 6: Sweep-file cases in the scale grid

## Task 18: Add the sweep-file cases to the scale grid

Depends on: Task 4, Task 5, Task 12

Gate: same as Task 10.

Extend the grid tests of Task 5 with three sweep-file cases (R3-B2): file absent, stale and oversize, at the same sizes (5, 8 and 10 Runs against 50, 80 and 100 sessions) and the same widths, NO_COLOR and ASCII. Use the sweep fixtures that Task 11 added to `FixtureSource`; no live sweep or Orca call. These cases need only Task 12. The ambiguous-join case is Task 19.

Acceptance criteria:
- Each of the three sweep-file cases has a named test at each of the nine size cells, or a documented reason in `./artifacts/scale-grid-inventory.md` why a cell is not applicable.
- `uv run pytest tests/observe/ -v` passes and no test calls synthetic Run counts real orchestrator capacity.

## Task 19: Add the ambiguous-join case to the scale grid

Depends on: Task 13, Task 18

Gate: same as Task 13.

Split out of Task 18 (R3-B2) because it needs the join of Task 13 and that task's gates. Add the ambiguous-join case (a sweep file with a repeated `row_id`) to the grid tests, at the same sizes (5, 8 and 10 Runs against 50, 80 and 100 sessions) and the same widths, NO_COLOR and ASCII, using the sweep fixtures that Task 11 added to `FixtureSource`; no live sweep or Orca call.

Acceptance criteria:
- The ambiguous-join case has a named test at each of the nine size cells, or a documented reason in `./artifacts/scale-grid-inventory.md` why a cell is not applicable.
- `uv run pytest tests/observe/ -v` passes and no test calls synthetic Run counts real orchestrator capacity.
