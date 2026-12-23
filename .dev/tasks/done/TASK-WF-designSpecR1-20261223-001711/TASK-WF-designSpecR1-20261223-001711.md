---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpecR1-20261223-001711
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Worktree and project progress bars and KPIs in the terminal dashboard

Source: ./source.md
Goal: Each active worktree and the local project show task progress and a few short numbers in the terminal dashboard (the observer), computed at sweep time from the task ledger and plan files that already exist, published as one versioned `progress` object inside the sweep file the observer already reads, with no new running service, no database and no new write by the implement protocol.

## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.

## Phase 1: Contract and pure producer

## Task 1: Add the progress JSON Schema file

Create `src/superclaude/contracts/progress.schema.json` (the folder `src/superclaude/contracts/` holds only `__init__.py` today) and its schema tests in a new file `tests/test_progress.py`. The schema is JSON Schema draft-07, the dialect that `tests/observe/test_snapshot_schema.py` already validates with `Draft7Validator` from the installed `jsonschema` package. Its description carries the words "PROPOSED, not an Orca contract". Define the fields exactly as the table in section 3.2 of `./source.md`: root `schemaVersion` (const 1), `producer {name, version}`, `projectKey`, `revision`, `generatedAt`, `observedAt`, `coverage`; `project` with the worktree counts, `tasks {total, complete, open, blocked, ruled}` and `stageCounts`; `worktrees[]` with `worktreeKey`, `label`, `active` (boolean or null), `stage {word, index, of}`, `basis`, `signals {retries, lastChangeAt}`, `steps[]`, `packages[]` and a `reason` (D-007: a closed enum of exactly `unread`, `no-evidence`, `unscanned-budget`, `worktree-not-readable`, `git-filter-blocked`, and the two stage reasons `package-unbound` and `stage-unreadable` (R1:F3), or null; the first five are set only on an unknown row, the two stage reasons on a row whose stage index is null (R1:F3), and no free text is published; the existing unscanned texts map as `worktree not readable` to `worktree-not-readable`, the time-budget text to `unscanned-budget` and the git filter text to `git-filter-blocked`); `packages[]` with `tasks` (object or null) and `spec` (object or null). Producer objects are closed (`additionalProperties: false`); `state`, `phase`, `reason` and `stage.index` are closed enums as listed in the section; no percent field exists.

Covers: REQ-1099006

Acceptance criteria:
- `src/superclaude/contracts/progress.schema.json` parses as JSON and is itself a valid draft-07 schema (`Draft7Validator.check_schema` passes).
- A minimal valid document built by hand in `tests/test_progress.py` validates; the same document with an unknown top-level key, with `schemaVersion` 2, with an unknown `state` value, and with a stored `percent` field each fail validation.
- A package with `tasks` null and a `reason` validates, so unknown is null plus a reason and never a guessed number; a `worktrees[]` entry with `reason` `unread` validates and one with a free text reason fails (D-007).
- The schema file names no report entry, no work report skill and no Orca session id anywhere in its text (a test greps its text for those words).

## Task 2: Implement the ledger parser in the producer module

Depends on: Task 1

Create `src/superclaude/contracts/progress.py` with the constants `PROGRESS_SCHEMA_VERSION = 1` (named so that it does not clash with the `SCHEMA_VERSION` that other modules assign; D-006), `LEDGER_BOUND_BYTES` (2 MiB), `STAGE_FILE_BOUND_BYTES` (256) and `SWEEP_FILE_BUDGET_BYTES` (1.75 MiB, the design budget below the observer's 2 MiB cap), the frozen dataclasses `TaskCounts` and `LedgerFacts`, and the pure function `parse_ledger(text) -> LedgerFacts` that follows section 4.2 of `./source.md`: strict UTF-8 and one terminating newline, nine compiled patterns re-implemented from `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` (header, start, verdict, Ruling, retry, halt, `PLAN:` pin, `FINAL:` and the archive marker; the header, the `PLAN:` pin, the `FINAL:` line and the archive marker are bookkeeping records that are legal but add no task fact), per-task latest start, latest verdict, Ruling and last record, done when the latest verdict is `complete` and the latest start precedes it, an orphan `complete` counted as done and added to `unstarted`, a new start after a complete reopening the task, blocked when the last record after the latest start is a `blocked` verdict or a halt, retrying when it is a retry line. A line matching no pattern gives reason `ledger-nonconforming` with the first bad line number and no counts; a cut last line gives `ledger-truncated`. The module imports only the standard library at module level (Task 5 adds the one function that imports `jsonschema` inside its body). Add the grammar pin test in `tests/test_progress.py`: it reads every fenced line of `ledger.md` that begins with `^` at test time (nine pattern lines, whether or not they sit behind a `ledger-grammar-block` marker) and asserts that each of the nine patterns in `progress.py` equals one of them.

Covers: REQ-1099002, REQ-1099003

Acceptance criteria:
- A fixture ledger with four tasks (two complete, one blocked, one retrying) yields complete 2, blocked 1, retrying 1; a second parse of the same text yields an equal result. A task with no ledger record is not seen by this parser: counting it as open belongs to Task 3, which adds the plan headings.
- A ledger holding the header line, a `PLAN:` pin, task records, a `FINAL:` line and an archive marker is conforming: the header and the three other bookkeeping lines are legal and add no task fact.
- A repeated re-review `complete` line for one task counts that task once; a task completed and then started again is not done; an orphan `complete` is done and adds 1 to `unstarted`; blocked, then a Ruling, then `complete` is done and adds 1 to `ruled`; blocked then a retry line is `retrying`, not blocked.
- A ledger whose last line is cut gives reason `ledger-truncated` and no new completion; a ledger with the line `T28-followup: note` gives reason `ledger-nonconforming` with that line number.
- The pin test fails when any one of the nine patterns in `progress.py` (including the start, verdict and Ruling patterns) is edited to drift from `ledger.md`, and passes on the unedited module.
- An AST test asserts `progress.py` imports nothing from `superclaude.cli`, from any skill script or from the observer.

## Task 3: Implement plan task ids and package measurement

Depends on: Task 2

In `src/superclaude/contracts/progress.py` add the frozen dataclass `PackageFacts` (the package result of section 3.1 of `./source.md`, used here first; R2:F11), `plan_task_ids(plan_text)` and `measure_package(...)` (which returns `PackageFacts`) as in section 4.3 of `./source.md`. Task ids come from a re-implementation of `_TASK_HEADING` (defined at `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:68`: `^#{2,6}\s+(?:Task\s+|T)([0-9][0-9A-Za-z.-]*?)(?::|\s|$)`, multi-line) and are returned without the `T` prefix so they compare directly with ledger ids. A package is measured only when it is managed (front matter `schema: workflow-plan/1.2` and `slug` equal to the package id, and a contract file present); otherwise reason `unsupported-plan` with null counts. Pins: before the first start line a differing hash is a legal re-pin; after it the latest `PLAN:` pin must equal the plan hash and source hash passed in, else state `conflict` with reason `plan-changed` or `source-changed` and null counts. Duplicate headings and ledger ids outside the plan give `conflict`; a valid plan with no ledger means zero complete. Compute `open = total - done` and the `phase` values `not-started`, `running`, `blocked`, `awaiting-final`, `complete`, `archived`. Add the parity test T31 in `tests/test_progress.py`: the same fixture packages run through the producer, `unattended_report.py` and `archive_workspace.py` (both in `src/superclaude/skills/sc-implement-protocol/scripts/`, imported only by the test) give the same task sets, done ids and pin verdicts, and the known orphan-completion difference is asserted, not hidden.

Covers: REQ-1099002

Acceptance criteria:
- A plan with an empty set of task headings or with only checkbox lines gives null counts and stage index null, never `0 tasks` and never stage 3; a checkbox-only research file gives reason `unsupported-plan`.
- A plan hash that differs from the pin before the first start line is a legal re-pin and counts are shown; a plan or source change after the first start gives `conflict` with null counts and never an old numerator over a new denominator.
- A ledger over 2 MiB gives reason `ledger-over-bound` and unknown counts; it is never counted from its tail.
- A task is running (D-002) when its latest start has no later verdict; a `retrying` task counts as running. `blocked` is any blocked task and no running task (section 4.3 of `./source.md`).
- A four-task plan with two completed tasks, one blocked and one untouched (no ledger record at all) gives total 4, complete 2, open 2 and phase `blocked` (D-002); a second fixture with two completed tasks, one started task with no verdict and one untouched task gives phase `running`, and the same fixture with the started task replaced by a `retrying` task also gives `running` (D-002); all four complete with no `FINAL:` line gives phase `awaiting-final`.
- The parity test passes on the fixture set and records the orphan-completion difference between the producer and the archive helper.

## Task 4: Implement stage index and document assembly

Depends on: Task 3

In `src/superclaude/contracts/progress.py` add `stage_for(...)`, the frozen dataclass `WorktreeFacts` (`PackageFacts`, which `measure_package` returns, is introduced in Task 3; R2:F11), the helper `unknown_worktree(worktree_key, label, reason)` (a `WorktreeFacts` with the given key and label, so the row has a sort position (R2:F8), `active` null, no packages and the given reason, one of the first five words of the Task 1 `reason` enum (R1:F3); D-007) and `build_document(...)` as in sections 4.4 and 4.5 of `./source.md`. A worktree whose `progress` is None reaches `build_document` as `unknown_worktree(worktree_key, label, "unread")`, which Task 9 builds from the worktree path (R2:F8), so no worktree drops out of the discovered and unknown counts. Stage `of` is 3. Index 1 needs positive specification evidence (stage word `research` or `spec`, or a bound brainstorm run); index 2 when a bound valid plan has a task not done; index 3 when all tasks of a nonempty plan are done; a worktree whose stage word is `plan`, `implement` or `debug` with no bound package gets index null with reason `package-unbound`, carried in the worktree-level `reason` of Task 1 (R1:F3); the raw stage word is a free string for display only. `project.stageCounts` counts worktrees by the stage word, not by the index (R2:F13). `build_document` groups packages by project and package key, counts equal copies once, excludes copies with differing facts (reason `conflict`, coverage `partial`), sums distinct packages per worktree, sums project task counts over eligible known packages of active worktrees keeping `complete + open = total` and `blocked <= open`, sets `coverage` to `complete` only when nothing is unknown, conflicting or omitted, computes `revision` as the first 16 hex characters of the SHA-256 of the canonical JSON of the document without `generatedAt`, `observedAt` and `revision`, and orders worktrees blocked first, then stage index, then `worktreeKey`.

Covers: REQ-1099002, REQ-1099004

Acceptance criteria:
- Two worktrees that share one package with equal facts count its tasks once; the same package with differing facts is excluded from the sums and sets coverage `partial`.
- Two bound packages in one worktree add their task counts and the worktree label shows `+2 pkgs`.
- A worktree with stage word `implement` and no bound package gets stage index null and reason `package-unbound`; a worktree whose only evidence is a stage file counts in `finishedOrIdleWorktrees`, not in `activeWorktrees`; an ambiguous worktree counts in `unknownWorktrees`.
- A worktree handed in as `unknown_worktree(worktree_key, label, "unread")` for a `progress` None appears as an unknown row with its key and label, placed by `worktreeKey` in the display order (R2:F8), with reason `unread`, counts in `unknownWorktrees` and in the discovered count, and sets coverage `partial`; it never vanishes from the counts.
- Two active worktrees with stage word `implement`, bound to packages at index 2 and index 3, give `stageCounts` `{"implement": 2}`, so the counts are keyed by the word, not the index (R2:F13).
- Running `build_document` twice over identical facts with different `generatedAt` and `observedAt` gives an identical `revision` and identical counts.
- No percentage is present anywhere in the returned document, and the returned document validates against `src/superclaude/contracts/progress.schema.json` when Task 1 is present, and this check also covers a document that holds an unknown row (reason `unread`) (D-007).

## Task 5: Implement the size fit, strict validation and tolerant consumer

Depends on: Task 4

In `src/superclaude/contracts/progress.py` add `fit_budget(doc, rest_bytes, limit)`, `validate_document(doc)` and `parse_consumer(raw)` with the frozen dataclass `ConsumedProgress`, as in sections 3.1 and 4.6 of `./source.md`. `fit_budget` is step 1 of the size fit: it drops worktree rows from the end of the display order until `rest_bytes` plus the serialized document is under `limit`, counts the dropped rows in `omittedWorktrees`, removes their tasks from the sums, sets coverage `partial`, recomputes `revision` over the fitted document by the rule of Task 4 (R2:F14), never truncates JSON text, and returns the fitted document together with `still_over_by` (the bytes by which `rest_bytes` plus the document still exceeds `limit` after every row that may be dropped is dropped; 0 when it fits), so that Task 9 can run step 2 on the sweep section. `validate_document` is strict (it applies the schema file from Task 1 with the `jsonschema` package, imported inside the function body); it is the one function of the module that reads a file, it is never called on the producer path (`build_document`, `to_json`), and it serves tests and consumers that want strict validation. `parse_consumer` is tolerant: it never raises, validates only the fields it knows, shows an unknown enum value as raw text, and `ConsumedProgress` keeps, besides the known fields, a sanitized copy of the whole document with its unknown fields, bounded in depth and size (D-003), and rejects an unknown major `schemaVersion` for progress only.

Covers: REQ-1099006

Acceptance criteria:
- A synthetic progress document of 100 worktree rows, each row holding 4 package facts, fitted against a `rest_bytes` of 1.7 MB and the 1.75 MiB budget, loses rows from the end of the display order: `omittedWorktrees` equals the number of dropped rows, coverage is `partial`, the kept rows keep their order, and `still_over_by` is 0. A second fixture whose `rest_bytes` alone exceeds the budget drops every row and returns a positive `still_over_by`. The fitted document and the same document before the cut carry different `revision` values (R2:F14).
- `parse_consumer` on a document with an unknown extra field and an unknown enum value returns the known fields, keeps the unknown enum value as text and keeps the unknown field in the sanitized copy of the document (D-003); on `schemaVersion` 2 it returns an unsupported-version result; on a non-object it returns an invalid result; none of the three raises.
- `make lint-architecture` passes, and an AST test in `tests/test_progress.py` asserts that the four progress constants `PROGRESS_SCHEMA_VERSION`, `LEDGER_BOUND_BYTES`, `STAGE_FILE_BOUND_BYTES` and `SWEEP_FILE_BUDGET_BYTES` are assigned in `src/superclaude/contracts/progress.py` only and are imported, not redefined, by `cli/sweep` and `cli/observe` (other modules keep their own `SCHEMA_VERSION`, for example `src/superclaude/cli/observe/export.py`; D-006); the lint run alone cannot see a second definition, so the test carries that claim.
- Callers and dependents: `src/superclaude/contracts/__init__.py` is unchanged and still the source of truth for its own constants.

## Phase 2: Sweep reads

## Task 6: Add the progress field and the bounded input reader to the sweep probes

Depends on: Task 5

Edit `src/superclaude/cli/sweep/models.py`: `WorktreeState` (line 339) gets a trailing field `progress: WorktreeFacts | None = None`, so every existing constructor call stays valid. Edit `src/superclaude/cli/sweep/probes.py`: add `read_progress_inputs(path, packages, changed, branch, budget)` (section 3.3 of `./source.md`) and call it from `_read_worktree` (line 1402) right after `_worktree_state` has the status (line 1429), so both `collect` (line 2050) and `read_worktree` (line 1433) receive the facts. The four exits that go through `_failed_worktree` (lines 1411, 1416, 1421 and 1427; line 1416 is the budget-spent exit) never reach line 1429, so `_failed_worktree` (line 1439) attaches `unknown_worktree(worktree_key, label, reason)` from Task 4, with the key and label taken from the worktree path it already holds (R2:F8), to the state it builds (only the Task 1 `reason` words, D-007: `worktree-not-readable` for the `os.stat` exit and for a failed git call that is not a budget cut, `git-filter-blocked` for the filter exit, `unscanned-budget` for the two budget exits; no free text is published) and starts no new read; `progress` is therefore None only for states built outside `_read_worktree`. The new reads run only after the status was read. It reads, bounded and inside the worktree root, for each bound package its plan, `source.md`, `return-contract.yaml` and `progress.md`, hashes the bytes with SHA-256, and reads the set as a pair with one retry (extending `_stable`, line 793, from one path to a set of paths) and then `conflict`. It reads `.dev/issues/<N>/stage.md`, else `stage.done`, where `<N>` is the `issue-<N>` part of the branch, opened with `O_NOFOLLOW | O_NONBLOCK`, only when it is a regular file, at most 256 bytes, and only when its first line matches `^stage: [a-z][a-z-]{0,31}$`; otherwise the stage word is null with reason `stage-unreadable`, carried in the worktree-level `reason` of Task 1 (R1:F3). When the sweep budget is spent or `git status` was not read, the worktree is `unknown` and coverage becomes `partial`. It runs no process and calls no git beyond the status call that already exists.

Covers: REQ-1099001, REQ-1099003

Acceptance criteria:
- `uv run pytest tests/sweep -q` passes with no edit to any existing test, which shows that every existing `WorktreeState(...)` construction still works without the new argument; dependents checked: `tests/sweep/test_report.py:219`, `tests/sweep/test_classify.py:2276` and `tests/asks/test_asks.py:1941`.
- New tests in `tests/sweep/test_probes_allowlist.py` show that a stage file that is a FIFO, a symlink, longer than 256 bytes, has a bad first line, or reads `stage: submit` is handled as stated: the first four give `stage-unreadable`, the last gives the free word `submit`.
- A plan or ledger that changes between the two reads of the pair gives `conflict` with null counts after exactly one retry.
- A worktree whose `git status` could not be read, or whose budget is spent, comes back from each of the four `_failed_worktree` exits with unknown facts (`active` null, a reason, coverage `partial`) and with no new read started (a wrapped-`open` check shows no progress read on the budget-spent exit).
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/module.py:406

## Task 7: Bind packages to worktrees and decide activity

Depends on: Task 6

In `src/superclaude/cli/sweep/probes.py` implement the binding and activity rules of section 4.1 of `./source.md` inside `read_progress_inputs`. A package is bound when `_package_active(pkg, changed)` (line 1315) is true, or when the issue number parsed from the branch (`issue-<N>`) is known and the tasklist locator names the package. The locator is the rule written in `src/superclaude/skills/sc-issue-protocol/refs/claim.md` under "Tasklist locator": a to-do package whose `source.md` has a line starting `# Summary: #<N> ` within its first five lines, ignoring a package whose `return-contract.yaml` says `status: failed` or `review_verdict: FAIL`. Folder presence never binds and `PackageRecord.active` is not the activity rule. Keep a per-collect memo, keyed by package id, size and `mtime_ns` of `source.md`, shared across worktrees inside one `collect` call, held in one new field of the `Budget` object that `collect` creates and passes to every `_read_worktree(path, budget)` call (so no signature changes and there is no module-level mutable state), because `.dev/tasks` is tracked and every worktree lists the same to-do folders. A worktree is active when it has a bound package that is not finished, or a bound spec run whose four milestones are not all present (section 4.1 step 5 of `./source.md`; Task 10 binds and measures the spec run and feeds this rule, so the rule is stated here once); finished-or-idle when its evidence is only finished, archived or a stage file, or only a finished spec run (four milestones, no package); and unknown when the evidence is ambiguous or absent (reason `no-evidence` for a worktree with no evidence at all, reason null for an ambiguous one; only the Task 1 `reason` words are used, D-007). The main checkout is read like any worktree and labelled `main checkout`.

Covers: REQ-1099001, REQ-1099004

Acceptance criteria:
- Three worktrees each with a bound unfinished package and five sessions give three worktree rows; a fixture with the shape of a finished worktree (stage `implement`, no `.dev/tasks` change, branch already merged) is not active.
- A package stopped between tasks under a commit-after-each-task run, whose last ledger record is a start or a complete with tasks still open and which the locator ties to the worktree's issue number, stays bound and active; the same package without a locator line drops out, and a test records that as the stated version-one limit.
- Two bound packages in one worktree produce two package facts that `build_document` sums.
- A worktree with no package, no stage file and no brainstorm folder is unknown with reason `no-evidence` (the spec-run cases of this rule are checked in Task 10, which adds the brainstorm binding).
- The memoized bindings equal the bindings computed without the memo on a fixture with 105 to-do packages, and changing a package's `source.md` size or modification time invalidates its memo entry.
- `uv run pytest tests/sweep -q` still passes unchanged for the existing tests.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/module.py:406

## Task 8: Extend the read-only and allowlist tests for the new reads

Depends on: Task 7

Edit `tests/sweep/test_readonly.py` and `tests/sweep/test_probes_allowlist.py` so the new read paths of Task 6 and Task 7 are covered by the same guards as the existing ones: allowed reads are the plan, `source.md`, `return-contract.yaml` and `progress.md` of a bound package, the stage file, names inside one brainstorm folder, and the locator's own bounded reads of Task 7 (the first five lines of `source.md` and the status lines of `return-contract.yaml` of every to-do package, regular files only, opened without following links, at most 4096 bytes each); no write, no process and no other path is allowed. Add a producer-independence test in `tests/test_progress.py` that wraps `open` and `os.scandir` while the producer and the new probe run over a fixture and asserts every path touched is on the input allowlist, and a second fixture with no sessions, no report entries and no work report output that yields the same document facts.

Covers: REQ-1099006

Acceptance criteria:
- A deliberately added write in a copy of `read_progress_inputs` makes `tests/sweep/test_readonly.py` fail, and the unmodified code passes it.
- A read of a path outside the worktree root or outside the allowlist fails the wrapped-`open` test, and the locator of Task 7 run over a fixture with 105 to-do packages passes it (its first-five-lines and contract-status reads of unbound packages are on the allowlist).
- The fixture with no sessions, no report entries and no work report output gives the same document facts as the fixture with them.
- The diff of `src/superclaude/skills/sc-implement-protocol/` and of `plugins/superclaude/skills/sc-implement-protocol/` is empty for this change.

## Phase 3: Sweep publication

## Task 9: Publish the progress object through to_json with the size fit

Depends on: Task 7

Edit `src/superclaude/cli/sweep/report.py`: `to_json` (line 1063) builds `build_document(...)` from `result.worktrees[*].progress` (for a worktree whose `progress` is None, once other worktrees carry facts, it builds `unknown_worktree(worktree_key, label, "unread")` from that worktree's path; R2:F8), applies `fit_budget` (step 1) against the byte length of the rest of the scan, and adds the key `progress` beside `worktrees` (block at lines 1119 to 1142) only when at least one worktree carries progress facts: a result with no worktrees, or with every `progress` None, gets no `progress` key and its output stays byte-equal to today. Step 2 of the size fit (section 4.6 of `./source.md`, Revision 1) runs here when `fit_budget` returns `still_over_by` above 0: from the last worktree backwards, `to_json` empties the `packages` list of each `worktrees[]` entry and gives that entry one new key `packages_omitted` (an integer, present only on a cut entry) until the file fits; session rows are never touched. `observedAt` is the sweep's `collected.end` and `generatedAt` is the scan's `observed_at` (R2:F15: that is the sweep run's own `SweepContext.now`, built before collection starts in `src/superclaude/cli/sweep/commands.py`, so it precedes `observedAt` by up to the run's duration; `to_json` is pure and `Module.output` is not edited, so no later publication clock exists, and the plan states this instead of the requirement's wording "publication time"). The module is not edited: `Module.output` in `src/superclaude/cli/sweep/module.py` calls `to_json` once per tick and both `quiet_step` (line 217) and `output_step` (line 99) publish that scan, so the key rides both publications. `src/superclaude/cli/sweep/contract.py` is not edited: `progress` stays out of `WATCH_CONSUMED_FIELDS` (line 50). Edit `tests/sweep/test_cli_contract.py` on purpose: that file drives the real collect, so every worktree carries facts and the exact top-level key set (`test_golden_v1_top_level_key_set_is_fifteen_keys_with_schema_version_1`, lines 1110 to 1132, `len(payload) == 15`) and the exact-key map `GOLDEN_V1` (line 1014) must gain `progress`; rename that test to say sixteen keys, add the key to its set and to `GOLDEN_V1`, in the same additive style as the earlier `asks`, `safety_net` and `ask_coverage` entries (the schema version stays 1). `tests/sweep/test_report.py:2036-2044` builds its worktrees without facts, so it gets no `progress` key and passes unchanged. Add tests: `tests/sweep/test_report.py` (the key is additive and every earlier key is byte-equal when facts are present; absent when no worktree carries facts; step 2 cuts the lists and marks them), `tests/sweep/test_quiet_publication.py` (a changed ledger changes `progress` on a quiet tick and creates no new report pair, and two ticks over unchanged facts stay quiet), `tests/sweep/test_watch_contract.py` (a pin that no `progress` path is in `WATCH_CONSUMED_FIELDS`). Record two timing figures in `./artifacts/t9-timing.md`: `read_progress_inputs` over a synthetic 29-worktree fixture, each listing 105 to-do packages, and the wall time of one real run of the sweep on this checkout after the change (`uv run superclaude sweep run`, all its worktrees).

Covers: REQ-1099003, REQ-1099004, REQ-1099006

Acceptance criteria:
- `to_json` output for a result with no progress facts (no worktrees, or every `progress` None) is byte-equal to its output before this change; with progress facts and no cut, only the new `progress` key differs; after a step 2 cut, only `progress`, the emptied `packages` lists and the new `packages_omitted` keys of the cut `worktrees[]` entries differ (D-004). The callers that read the sweep JSON pass: `tests/sweep/test_report.py`, `tests/sweep/test_terminal_ask.py`, `tests/sweep/test_classify.py`, `tests/asks/test_asks.py` and `src/superclaude/cli/sweep/module.py`, and `uv run pytest tests/sweep -q` passes with the one edit to `tests/sweep/test_cli_contract.py` named above and no other edited assertion.
- A 100-worktree sweep file built by the test, each worktree listing 235 package entries of the real entry size (about 86 bytes compact, about 91 bytes as the live file is written), has a scan without `progress` that already exceeds `SWEEP_FILE_BUDGET_BYTES` (1,835,008 bytes, 1.75 MiB; the test asserts this before the cut). After both fit steps (D-001): `progress.omittedWorktrees` is 100, coverage is `partial`, the `worktrees[]` entries cut from the last backwards have an empty `packages` list and an integer `packages_omitted`, the whole file is at or under 1.75 MiB (so under `SWEEP_FILE_MAX_BYTES`, `src/superclaude/cli/observe/sweepfile.py:26`), the session rows are byte-equal to the uncut output and the existing `parse_sweep` returns state ok.
- A second fixture with shorter package lists, built so that the scan without `progress` is under the budget and with `progress` is over it (the test asserts both before the cut), keeps the first `progress` rows after step 1: `omittedWorktrees` is above 0 and no `worktrees[]` entry has `packages_omitted` (D-001).
- Stop rule (D-001): when the session rows alone exceed the budget, every list is emptied and the file is published over the budget with coverage `partial` (R1:F1), and the test asserts the file size is above the budget; it is never truncated and session rows are never dropped.
- A quiet-tick test shows the published `latest.json` carries the new fraction after one appended `complete` line, with no new report pair written.
- `./artifacts/t9-timing.md` holds the measured seconds and the fixture size of the synthetic read, and the wall time of one real run of `uv run superclaude sweep run` on this checkout after the change; the pass line is under 90 seconds for the real run with no worktree row marked unscanned because of the budget.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/module.py:406

## Phase 4: Spec-stage measure

## Task 10: Add the brainstorm milestone measure for the spec stage

Depends on: Task 7

In `src/superclaude/contracts/progress.py` add `spec_milestones(present)` and in `src/superclaude/cli/sweep/probes.py` bind one brainstorm folder per worktree and read only names, as in sections 3.3 and 4.1 of `./source.md`. The four milestones are the artifacts the brainstorm protocol writes: `seed-brief.md`, at least one regular file inside `enrichment/`, `merged-requirements.md`, and `return-contract.yaml` (see the output artifacts of `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`). The folder binds to a worktree through that worktree's changed paths, then through an explicit `issue-<N>-` part of the folder name, never through the lexically greatest name; several matches or none give unknown. Stated default: an earlier milestone that is missing while a later one is present shows `missing` and is not counted; the count carries `basis: artifact-presence`; other specification routes show unknown sub-progress. The row for such a worktree reads `stage 1 of 3` with the milestone count, never a percent of effort.

Covers: REQ-1099002

Acceptance criteria:
- A fixture brainstorm folder with all four artifacts gives 4 of 4 milestones; with `seed-brief.md` and `merged-requirements.md` but no `enrichment/` file it gives 2 of 4 and the enrichment step reads `missing`; with two folders matching the same issue number the result is unknown.
- A worktree bound to a brainstorm folder with 2 of 4 milestones and no package gets stage index 1 of 3 and basis `artifact-presence`, and it is active under the rule of Task 7 (a bound spec run whose four milestones are not all present); a worktree whose brainstorm folder holds all four milestones and no package is finished-or-idle; the first is counted in `activeWorktrees` and the project sums, the second in `finishedOrIdleWorktrees`.
- No brainstorm file content is read: the wrapped-`open` test of Task 8 sees only directory listings and regular-file checks for this folder.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/module.py:406

## Phase 5: Observer data path

## Task 11: Read the progress object in parse_sweep

Depends on: Task 5

Edit `src/superclaude/cli/observe/sweepfile.py`: `SweepRead` (line 73) gets `progress: ConsumedProgress | None = None` and `progress_state: str | None = None` with the values `ok`, `absent`, `invalid` and `unsupported-version`; `parse_sweep` (line 268) fills them from `doc.get("progress")` through `parse_consumer`, which also fills the bounded whole-document copy with its unknown fields (D-003), every string passes `sanitize`, and a bad object sets only `progress_state`, leaving every other field exactly as before. Two reader rules of `merged-requirements.md` (section 4, consumer rule 8) are implemented here. First, `build_view` in `src/superclaude/cli/observe/view.py`, next to the existing skew rule (`_sweep_skewed`), where the observer's clock is (R2:F9; `parse_sweep` has no clock and stays pure), treats a document whose `generatedAt` or `observedAt` is more than 30 seconds ahead of that clock (the value already used for `sweep_age_seconds`) as `invalid` and draws no band; no band is drawn either while the sweep read is `skewed` (R2:F9). Second, within one observer session an `observedAt` older than the last accepted one is not shown as newer: `Collector._read_sweep` (line 244), which already caches the whole `SweepRead` by folder, inode, modification time and size, keeps the last accepted progress object of the session and, when a newly read document has an older `observedAt`, keeps the last accepted object and marks it stale, and keeps that object across a cached read of an unchanged file (R2:F9); no protection across restarts is claimed. Dependents that must keep working: `read_sweep` (line 317), the collector, `src/superclaude/cli/observe/commands.py` and the observer tests that build a `SweepRead` (for example `tests/observe/test_sweepfile.py`, `tests/observe/test_collector.py`, `tests/observe/test_sweep_join.py`).

Covers: REQ-1099001, REQ-1099006

Acceptance criteria:
- A sweep file with a valid `progress` object gives `progress_state` `ok` and the parsed band data; a file with a corrupt object gives `invalid`, with an unknown major version gives `unsupported-version`, and without the key gives `absent`; in the three failure cases every other `SweepRead` field equals the value read from the same file without `progress`.
- Strings carrying control characters or terminal escapes come out sanitized, and the raw keys are kept apart from the cleaned labels.
- A document whose `observedAt` is 31 seconds ahead of the observer's clock gives `invalid`, one that is 29 seconds ahead is accepted; in one collector session a second read whose `observedAt` is older than the first accepted one keeps the first object, marked stale, and is never shown as newer.
- A document whose `generatedAt` is 31 seconds ahead of the observer's clock while its `observedAt` is fine gives `invalid`; the retained object keeps its own age (counted from its own `observedAt`) and the age is not reset when a read with an older `observedAt` is refused (R2:F10).
- `uv run pytest tests/observe -q` passes with no edit to an existing test.

## Task 12: Find the sweep folder from a linked worktree and correct the stale texts

Depends on: Task 11

Edit `find_sweep_dir` in `src/superclaude/cli/observe/sweepfile.py` (line 120): keep `--sweep-dir` first, then the nearest ancestor holding `.dev/sweeps`, then, when none is found, the main checkout of the current repository read from the worktree's `.git` pointer file with a 4096-byte cap, running no process and no git. `src/superclaude/cli/observe/` imports nothing from `src/superclaude/cli/sweep/`, so write a small own helper and add a parity test against `project_scope` in `src/superclaude/cli/sweep/scope.py` (line 73, cap at line 15). In `src/superclaude/cli/observe/commands.py` correct the `--sweep-dir` help text so it names the worktree case, and correct the comments that call the sweep a ten minute job to the 300 second module cadence (open the file and locate them with a search for `10 minute`; the stale-limit default is near line 102).

Covers: REQ-1099003

Acceptance criteria:
- An observer started in a linked worktree whose own folders hold no `.dev/sweeps` finds the main checkout's `.dev/sweeps`; a `.git` pointer file longer than 4096 bytes or of an unexpected shape gives not-configured, not an error.
- The parity test shows the helper and `project_scope` find the same main checkout on the same fixture.
- `tests/observe/test_sweepfile.py:685` (nearest-ancestor search) and `tests/observe/test_collector.py:874` pass unchanged.
- The help text for `--sweep-dir` mentions running inside a worktree, and no comment in `observe/commands.py` says the sweep runs every ten minutes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/observe/sweepfile.py:120

## Task 13: Carry the progress band through the view and the snapshot export

Depends on: Task 11

Edit `src/superclaude/cli/observe/view.py`: `View` (line 373) gets a trailing field `progress: ProgressBand | None = None` after `sweep_age_seconds` (the band also carries the whole-document copy of `ConsumedProgress`, so the export reads it from the `View`; D-003), plus the frozen dataclasses `ProgressBand`, `ProjectRow` and `WorktreeRow` (section 3.4 and 6.2 of `./source.md`); `build_view` (line 1324) fills it only when `show_sweep` is true and `SweepRead.progress` is present. The band carries every worktree row in display order, the age in seconds, the stale flag and the coverage. Edit `src/superclaude/cli/observe/export.py` and `src/superclaude/cli/observe/snapshot.schema.json` so the snapshot gains an optional root `progress` holding the producer's progress document unchanged (the sanitized, bounded whole-document copy of Task 5, unknown fields included; D-003). The root of the snapshot stays closed, so the field `progress` is declared, and its inner schema is open (no `additionalProperties: false` inside it); the snapshot `schemaVersion` stays 1. The guard in `tests/observe/test_snapshot_schema.py` (`test_snapshots_carry_no_forbidden_keys_words_or_fixture_input_values`) lowercases the snapshot text and bans the word `worktree`, which the progress document's own keys `worktrees` and `worktreeKey` contain; that guard runs only over the fixture variants, which are built with `show_sweep` off and so carry no `progress`, and it stays unedited (D-003). The snapshot with a `progress` root is checked by a new test beside it that applies the same banned keys and the other banned words and allows `worktree` only inside the progress object's own key names and inside the `reason` values of the Task 1 enum (`worktree-not-readable`; R1:F2). With the sweep group off, the screen and the record stay byte-identical to the recorded release-1 surface. Dependents: `build_view` has 109 callers, mostly tests (`tests/observe/test_view.py`, `test_session.py`, `test_export.py`, `test_snapshot_schema.py`, `test_golden_contract.py`, `test_deep_nesting.py`, `test_sweep_join.py`).

Covers: REQ-1099001, REQ-1099004, REQ-1099006

Acceptance criteria:
- With `show_sweep` false, `tests/observe/test_golden_contract.py` and the comparison against `tests/observe/golden_release1_surface.json` pass byte for byte.
- `tests/observe/test_snapshot_schema.py` validates a snapshot with and without the root `progress` object, and rejects an unknown root key other than the declared one.
- A sweep file whose `progress` object holds an unknown optional field (for example an extra key inside a package entry) gives a snapshot whose root `progress` still holds that field, and that snapshot validates (D-003).
- `tests/observe/test_view.py` shows the band data for a fixture read: the project row holds the active count (with a `+?` marker when coverage is partial), done over total labelled `known tasks` under partial coverage, open, blocked, the Known measure (fully measurable active worktrees over active plus unknown worktrees, from the project counts of the document, as in `merged-requirements.md` section 6; D-005), awaiting final and the age. When `fit_budget` drops rows, only the task sums lose their tasks and `omittedWorktrees` counts the rows; the worktree counts `activeWorktrees` and `unknownWorktrees` are not decremented (section 4.6 of `./source.md`; D-005). A fixture with one fully measurable active worktree, one unknown worktree and one idle worktree gives Known 1 of 2: the idle worktree is in neither the numerator nor the denominator (D-005).
- `uv run pytest tests/observe -q` passes with no edit to an existing assertion.

## Phase 6: Terminal rendering

## Task 14: Add the bar glyph and the band line builders

Depends on: Task 13

Edit `src/superclaude/cli/observe/terminal.py`: add one glyph `bar_empty` (unicode `░`, ASCII `-`) to `GLYPHS` (line 30) next to the existing `block` glyph (line 35, `#` in ASCII); every glyph is read through `glyph()`. Edit `src/superclaude/cli/observe/render.py`: add pure helpers that turn a `ProgressBand` into one clipped line per item for the three width classes of `terminal.py` (80 to 115, 116 to 159, 160 and up; `MIN_WIDTH`, `LINE_WIDTH`, `FULL_WIDTH` at lines 21 to 24). The mock-ups, the column widths, the order rule, the state words and the KPI labels are in `.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md`, sections 5 and 6; the layout arithmetic is in section 6 of `./source.md`. Filled cells are the floor of width times complete over total; a known reason (`plan changed`, `source changed`, `ledger too large`, `ledger nonconforming`, `package unbound`) replaces the bar and the counts with its words; unknown with no reason shows `unknown`; a project with no active worktree shows `0 active` and no percent; a project whose task total is 0 while the active count is above 0 (for example after `fit_budget` dropped every row) shows the active count and no bar and no percent, and divides nothing (R2:F17); stale keeps the last fraction with `stale` beside it; partial coverage labels the fraction `known tasks`; the fraction and the state word are never truncated and the label is cut with the existing truncate glyph. Every file-derived string is cleaned before width calculation.

Covers: REQ-1099001, REQ-1099004

Acceptance criteria:
- `tests/observe/test_render.py` holds line-level tests at widths 80, 116 and 160 that match the three mock-ups of the requirements file cell for cell, in unicode and in ASCII mode.
- A worktree label that would wrap at 80 columns is clipped to exactly one line; a worktree with reason `plan changed` shows the words and no counts; a project with zero active worktrees shows `0 active` and no percent; a project with total 0 and 3 active worktrees shows `3 active`, no bar and no percent, and raises no division error (R2:F17).
- No rendered line is wider than the width given, measured with the same cell-length function the renderer already uses.

## Task 15: Fit the band into both layouts with the row budget

Depends on: Task 14

Edit `src/superclaude/cli/observe/render.py` as in section 6.3 of `./source.md`. Framed path (`_framed_ledger`, line 1172): build the panes once with no band lines, compute `capacity0` with the expression at line 1222, allow `max(0, min(W, capacity0 - min(MIN_LEDGER_ROWS, max(len(visible_rows), 1))))` band lines (`MIN_LEDGER_ROWS` is 3, line 1169), rebuild the OBSERVATION pane with the allowed lines after the changes line (lines 1205 to 1210); `_frame` (line 263) adds exactly one screen row per body line plus two borders, so the pane grows by exactly the allowed rows and the capacity test at line 1223 still passes. Plain path: add the allowed lines to the head after the changes line (`top = head + gap_part + tail`, line 1418) using the same reservation arithmetic as `_plain_ledger` (lines 1151 to 1154) with that path's floor of one ledger row. Budget 0 shows no band, budget 1 shows the project row only, budget n of 2 or more shows the project row and n minus 1 worktree rows with `+k more` on the project row. Questions keep their reserved row and the selected session keeps its row. `_compose` (line 1260) hands `_framed_ledger` a builder, a function that takes the allowed band line count and returns the lines, made from `view.progress` (R2:F18: the `+k more` text on the project row depends on the budget that `_framed_ledger` computes from `capacity0`, so finished lines cannot be built in `_compose`), so `_framed_ledger` reads no new `view` field. Dependents: `_compose` calls `_framed_ledger`; `tests/observe/test_render.py:2421` (`test_the_ledger_panes_are_built_from_the_allowed_fields_only`) is a guard that collects every `view.<name>` read inside `_framed_ledger` and allows 15 named fields only, and it also forbids the words `owner`, `requester`, `mapped`, `SIGNALS` and `affected` in that function; the new code keeps both rules.

Covers: REQ-1099001

Acceptance criteria:
- `tests/observe/test_render.py` and `tests/observe/test_height_budget.py` show, at heights 8, 12, 16, 24 and 40 with 0, 1, 3 and 20 worktrees, that the screen takes the same layout path (framed or plain) as it takes with no band, that ledger rows never fall below the stated floor of each path, and that every band line is one screen line.
- Golden screens at 80 by 10, 116 by 24 and 160 by 40 hold the band on both paths and in ASCII mode; the sweep-off golden of Task 13 still passes unchanged.
- A hand-built sweep folder with known fixture counts is rendered through the `Collector(sweep_dir=...)` seam (not `observe --fixture`, which ignores `--sweep-dir`); the screen is saved under `./artifacts/` and its counts equal the fixture counts (R2:F12).
- Below 80 columns and in the existing too-small mode the existing fallback text is unchanged and no band is drawn.
- `tests/observe/test_render.py:2421` passes unchanged with the band on the framed path.
- `uv run pytest tests/observe -q` passes.

## Phase 7: Documentation

## Task 16: Document the progress band, the contract and the open owner decisions

Depends on: Task 15

Edit `docs/user-guide/observer.md` (the file exists): describe the project row and the worktree rows as the user sees them, the meaning of stage 1 of 3 (specification, task execution, review or closeout) and that stage 3 does not mean merged or released, how done, open, blocked and unknown are counted and why a plan edited after work began shows `plan changed` instead of a number, the KPI labels and what each one measures, that spec-stage progress is a count of four brainstorm artifacts for the brainstorm route only and other routes show unknown, how fresh the numbers are (one sweep run plus one observer poll, with the age on screen) and that this depends on a host cron line running the sweep tick, which this repository does not install, the `--sweep-dir` worktree case, where the contract lives (`src/superclaude/contracts/progress.schema.json`, `schemaVersion` 1, the additive compatibility rule and the closed-enum rule) and that it needs no report entry and no work report skill. Record the storage comparison outcome in a short table (derive at read time from the ledger and plan: chosen; a new per-task status write; a polled status record; a central PostgreSQL database; an embedded SQLite file; an observer-side derivation; a file watcher) with one line each on freshness and new services, and list the owner decisions that stay open (central database, new per-task write, spec-record writer, host timer, other services, item scope, stage meaning, activity, orphan completion, nonconforming lines, rollout coverage, spec-route scope).

Covers: REQ-1099005, REQ-1099006

Acceptance criteria:
- `docs/user-guide/observer.md` contains a section on progress with the project row, the worktree rows, the KPI list, the freshness promise with the host-timer dependency, and the contract location and version rule.
- The storage comparison table lists all seven options and marks exactly one as chosen, and the page names the central PostgreSQL database as an open owner decision, not as a plan.
- The page states that no percent is stored and that unknown is shown as unknown.
- The diff of `src/superclaude/skills/sc-implement-protocol/` is empty and nothing under `.claude/` is changed by this plan (a search of the final change list for those two prefixes finds nothing).
