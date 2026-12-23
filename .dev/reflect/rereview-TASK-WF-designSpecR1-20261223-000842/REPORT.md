review: 3 of 4

# Re-review of the repair cycle (plan for issue 1099)

Plain-words summary: the repair fixed all seven blocking findings, and I found no new blocking defect in the changed lines. I found five lesser issues, which are listed as follow-up candidates.

## Step 1: evidence block

Source of the lines below: `/tmp/ic-1099-diff3.txt`. Lines starting `<` are BEFORE (baseline). Lines starting `>` are AFTER (candidate). I did not quote the `slug:` header line (6c6) again.

I ran the self-check by Grep:
- The old strings `constants `SCHEMA_VERSION = 1``, `known worktrees over discovered` and `only `progress` and the new `packages_omitted` key of a cut` are found in the baseline (3 matching lines). They are not found in the candidate (0 matches).
- Each AFTER line below was read in the candidate at the line number given.

### BEFORE (baseline)

Hunk 31c31, Task 1, candidate line 31:
```
< Create `src/superclaude/contracts/progress.schema.json` (the folder `src/superclaude/contracts/` holds only `__init__.py` today) and its schema tests in a new file `tests/test_progress.py`. The schema is JSON Schema draft-07, the dialect that `tests/observe/test_snapshot_schema.py` already validates with `Draft7Validator` from the installed `jsonschema` package. Its description carries the words "PROPOSED, not an Orca contract". Define the fields exactly as the table in section 3.2 of `./source.md`: root `schemaVersion` (const 1), `producer {name, version}`, `projectKey`, `revision`, `generatedAt`, `observedAt`, `coverage`; `project` with the worktree counts, `tasks {total, complete, open, blocked, ruled}` and `stageCounts`; `worktrees[]` with `worktreeKey`, `label`, `active` (boolean or null), `stage {word, index, of}`, `basis`, `signals {retries, lastChangeAt}`, `steps[]`, `packages[]`; `packages[]` with `tasks` (object or null) and `spec` (object or null). Producer objects are closed (`additionalProperties: false`); `state`, `phase`, `reason` and `stage.index` are closed enums as listed in the section; no percent field exists.
```

Hunk 38c38, Task 1 acceptance:
```
< - A package with `tasks` null and a `reason` validates, so unknown is null plus a reason and never a guessed number.
```

Hunk 45c45, Task 2:
```
< Create `src/superclaude/contracts/progress.py` with the constants `SCHEMA_VERSION = 1`, `LEDGER_BOUND_BYTES` (2 MiB), `STAGE_FILE_BOUND_BYTES` (256) and `SWEEP_FILE_BUDGET_BYTES` (1.75 MiB, the design budget below the observer's 2 MiB cap), the frozen dataclasses `TaskCounts` and `LedgerFacts`, and the pure function `parse_ledger(text) -> LedgerFacts` that follows section 4.2 of `./source.md`: strict UTF-8 and one terminating newline, nine compiled patterns re-implemented from `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` (header, start, verdict, Ruling, retry, halt, `PLAN:` pin, `FINAL:` and the archive marker; the header, the `PLAN:` pin, the `FINAL:` line and the archive marker are bookkeeping records that are legal but add no task fact), per-task latest start, latest verdict, Ruling and last record, done when the latest verdict is `complete` and the latest start precedes it, an orphan `complete` counted as done and added to `unstarted`, a new start after a complete reopening the task, blocked when the last record after the latest start is a `blocked` verdict or a halt, retrying when it is a retry line. A line matching no pattern gives reason `ledger-nonconforming` with the first bad line number and no counts; a cut last line gives `ledger-truncated`. The module imports only the standard library at module level (Task 5 adds the one function that imports `jsonschema` inside its body). Add the grammar pin test in `tests/test_progress.py`: it reads every fenced line of `ledger.md` that begins with `^` at test time (nine pattern lines, whether or not they sit behind a `ledger-grammar-block` marker) and asserts that each of the nine patterns in `progress.py` equals one of them.
```

Hunk 69c69,70, Task 3:
```
< - A four-task plan with two completed tasks, one blocked and one untouched (no ledger record at all) gives total 4, complete 2, open 2 and phase `running`; all four complete with no `FINAL:` line gives phase `awaiting-final`.
```

Hunk 76c77, Task 4:
```
< In `src/superclaude/contracts/progress.py` add `stage_for(...)`, the frozen dataclasses `PackageFacts` and `WorktreeFacts`, the helper `unknown_worktree(reason)` (a `WorktreeFacts` with `active` null, no packages and the given reason) and `build_document(...)` as in sections 4.4 and 4.5 of `./source.md`. A worktree whose `progress` is None is treated by `build_document` as `unknown_worktree("unread")`, so no worktree drops out of the discovered and unknown counts. Stage `of` is 3. Index 1 needs positive specification evidence (stage word `research` or `spec`, or a bound brainstorm run); index 2 when a bound valid plan has a task not done; index 3 when all tasks of a nonempty plan are done; a worktree whose stage word is `plan`, `implement` or `debug` with no bound package gets index null with reason `package-unbound`; the raw stage word is a free string for display only. `build_document` groups packages by project and package key, counts equal copies once, excludes copies with differing facts (reason `conflict`, coverage `partial`), sums distinct packages per worktree, sums project task counts over eligible known packages of active worktrees keeping `complete + open = total` and `blocked <= open`, sets `coverage` to `complete` only when nothing is unknown, conflicting or omitted, computes `revision` as the first 16 hex characters of the SHA-256 of the canonical JSON of the document without `generatedAt`, `observedAt` and `revision`, and orders worktrees blocked first, then stage index, then `worktreeKey`.
```

Hunk 86c87, Task 4 acceptance:
```
< - No percentage is present anywhere in the returned document, and the returned document validates against `src/superclaude/contracts/progress.schema.json` when Task 1 is present.
```

Hunk 92c93, Task 5:
```
< In `src/superclaude/contracts/progress.py` add `fit_budget(doc, rest_bytes, limit)`, `validate_document(doc)` and `parse_consumer(raw)` with the frozen dataclass `ConsumedProgress`, as in sections 3.1 and 4.6 of `./source.md`. `fit_budget` is step 1 of the size fit: it drops worktree rows from the end of the display order until `rest_bytes` plus the serialized document is under `limit`, counts the dropped rows in `omittedWorktrees`, removes their tasks from the sums, sets coverage `partial`, never truncates JSON text, and returns the fitted document together with `still_over_by` (the bytes by which `rest_bytes` plus the document still exceeds `limit` after every row that may be dropped is dropped; 0 when it fits), so that Task 9 can run step 2 on the sweep section. `validate_document` is strict (it applies the schema file from Task 1 with the `jsonschema` package, imported inside the function body); it is the one function of the module that reads a file, it is never called on the producer path (`build_document`, `to_json`), and it serves tests and consumers that want strict validation. `parse_consumer` is tolerant: it never raises, validates only the fields it knows, ignores unknown fields, shows an unknown enum value as raw text, and rejects an unknown major `schemaVersion` for progress only.
```

Hunk 98,99c99,100, Task 5 acceptance:
```
< - `parse_consumer` on a document with an unknown extra field and an unknown enum value returns the known fields and keeps the unknown enum value as text; on `schemaVersion` 2 it returns an unsupported-version result; on a non-object it returns an invalid result; none of the three raises.
< - `make lint-architecture` passes, and an AST test in `tests/test_progress.py` asserts that `SCHEMA_VERSION`, `LEDGER_BOUND_BYTES`, `STAGE_FILE_BOUND_BYTES` and `SWEEP_FILE_BUDGET_BYTES` are assigned in `src/superclaude/contracts/progress.py` only (no other module under `src/superclaude/` assigns those names) and are imported, not redefined, by `cli/sweep` and `cli/observe`; the lint run alone cannot see a second definition, so the test carries that claim.
```

Hunk 108c109, Task 6:
```
< Edit `src/superclaude/cli/sweep/models.py`: `WorktreeState` (line 339) gets a trailing field `progress: WorktreeFacts | None = None`, so every existing constructor call stays valid. Edit `src/superclaude/cli/sweep/probes.py`: add `read_progress_inputs(path, packages, changed, branch, budget)` (section 3.3 of `./source.md`) and call it from `_read_worktree` (line 1402) right after `_worktree_state` has the status (line 1429), so both `collect` (line 2050) and `read_worktree` (line 1433) receive the facts. The four exits that go through `_failed_worktree` (lines 1411, 1416, 1421 and 1427; line 1416 is the budget-spent exit) never reach line 1429, so `_failed_worktree` (line 1439) attaches `unknown_worktree(reason)` from Task 4 to the state it builds (reason `unread` for an unreadable worktree, the existing unscanned reason otherwise) and starts no new read; `progress` is therefore None only for states built outside `_read_worktree`. The new reads run only after the status was read. It reads, bounded and inside the worktree root, for each bound package its plan, `source.md`, `return-contract.yaml` and `progress.md`, hashes the bytes with SHA-256, and reads the set as a pair with one retry (extending `_stable`, line 793, from one path to a set of paths) and then `conflict`. It reads `.dev/issues/<N>/stage.md`, else `stage.done`, where `<N>` is the `issue-<N>` part of the branch, opened with `O_NOFOLLOW | O_NONBLOCK`, only when it is a regular file, at most 256 bytes, and only when its first line matches `^stage: [a-z][a-z-]{0,31}$`; otherwise the stage word is null with reason `stage-unreadable`. When the sweep budget is spent or `git status` was not read, the worktree is `unknown` and coverage becomes `partial`. It runs no process and calls no git beyond the status call that already exists.
```

Hunk 123c124, Task 7:
```
< In `src/superclaude/cli/sweep/probes.py` implement the binding and activity rules of section 4.1 of `./source.md` inside `read_progress_inputs`. A package is bound when `_package_active(pkg, changed)` (line 1315) is true, or when the issue number parsed from the branch (`issue-<N>`) is known and the tasklist locator names the package. The locator is the rule written in `src/superclaude/skills/sc-issue-protocol/refs/claim.md` under "Tasklist locator": a to-do package whose `source.md` has a line starting `# Summary: #<N> ` within its first five lines, ignoring a package whose `return-contract.yaml` says `status: failed` or `review_verdict: FAIL`. Folder presence never binds and `PackageRecord.active` is not the activity rule. Keep a per-collect memo, keyed by package id, size and `mtime_ns` of `source.md`, shared across worktrees inside one `collect` call, held in one new field of the `Budget` object that `collect` creates and passes to every `_read_worktree(path, budget)` call (so no signature changes and there is no module-level mutable state), because `.dev/tasks` is tracked and every worktree lists the same to-do folders. A worktree is active when it has a bound package that is not finished, or a bound spec run whose four milestones are not all present (section 4.1 step 5 of `./source.md`; Task 10 binds and measures the spec run and feeds this rule, so the rule is stated here once); finished-or-idle when its evidence is only finished, archived or a stage file, or only a finished spec run (four milestones, no package); and unknown when the evidence is ambiguous or absent (reason `no-evidence` for a worktree with no evidence at all). The main checkout is read like any worktree and labelled `main checkout`.
```

Hunk 161,162c162,165, Task 9 acceptance:
```
< - `to_json` output for a result with no progress facts (no worktrees, or every `progress` None) is byte-equal to its output before this change; with progress facts and no cut, only the new `progress` key differs; after a step 2 cut, only `progress` and the new `packages_omitted` key of a cut `worktrees[]` entry differ. The callers that read the sweep JSON pass: `tests/sweep/test_report.py`, `tests/sweep/test_terminal_ask.py`, `tests/sweep/test_classify.py`, `tests/asks/test_asks.py` and `src/superclaude/cli/sweep/module.py`, and `uv run pytest tests/sweep -q` passes with the one edit to `tests/sweep/test_cli_contract.py` named above and no other edited assertion.
< - A 100-worktree sweep file built by the test, each worktree listing 235 package entries of the real entry size (about 86 bytes each, as serialized by `to_json`), stays under `SWEEP_FILE_MAX_BYTES` (2 MiB, `src/superclaude/cli/observe/sweepfile.py:26`) after both steps of the fit, keeps `progress` rows for the first worktrees, and is still read by the existing `parse_sweep` with state ok; session rows are never dropped.
```

Hunk 189c192, Task 11:
```
< Edit `src/superclaude/cli/observe/sweepfile.py`: `SweepRead` (line 73) gets `progress: ConsumedProgress | None = None` and `progress_state: str | None = None` with the values `ok`, `absent`, `invalid` and `unsupported-version`; `parse_sweep` (line 268) fills them from `doc.get("progress")` through `parse_consumer`, every string passes `sanitize`, and a bad object sets only `progress_state`, leaving every other field exactly as before. Two reader rules of `merged-requirements.md` (section 4, consumer rule 8) are implemented here. First, a document whose `generatedAt` or `observedAt` is more than 30 seconds ahead of the observer's clock (the value already used for `sweep_age_seconds`) sets `progress_state` `invalid`. Second, within one observer session an `observedAt` older than the last accepted one is not shown as newer: `Collector._read_sweep` (line 244), which already caches the whole `SweepRead` by folder, inode, modification time and size, keeps the last accepted progress object of the session and, when a newly read document has an older `observedAt`, keeps the last accepted object and marks it stale; no protection across restarts is claimed. Dependents that must keep working: `read_sweep` (line 317), the collector, `src/superclaude/cli/observe/commands.py` and the observer tests that build a `SweepRead` (for example `tests/observe/test_sweepfile.py`, `tests/observe/test_collector.py`, `tests/observe/test_sweep_join.py`).
```

Hunk 218c221, Task 13:
```
< Edit `src/superclaude/cli/observe/view.py`: `View` (line 373) gets a trailing field `progress: ProgressBand | None = None` after `sweep_age_seconds`, plus the frozen dataclasses `ProgressBand`, `ProjectRow` and `WorktreeRow` (section 3.4 and 6.2 of `./source.md`); `build_view` (line 1324) fills it only when `show_sweep` is true and `SweepRead.progress` is present. The band carries every worktree row in display order, the age in seconds, the stale flag and the coverage. Edit `src/superclaude/cli/observe/export.py` and `src/superclaude/cli/observe/snapshot.schema.json` so the snapshot gains an optional root `progress` holding the consumed progress object (the fields `parse_consumer` keeps, strings sanitized; the root is closed, so the field is declared; the snapshot `schemaVersion` stays 1). With the sweep group off, the screen and the record stay byte-identical to the recorded release-1 surface. Dependents: `build_view` has 109 callers, mostly tests (`tests/observe/test_view.py`, `test_session.py`, `test_export.py`, `test_snapshot_schema.py`, `test_golden_contract.py`, `test_deep_nesting.py`, `test_sweep_join.py`).
```

Hunk 225c228,229, Task 13 acceptance:
```
< - `tests/observe/test_view.py` shows the band data for a fixture read: the project row holds the active count (with a `+?` marker when coverage is partial), done over total labelled `known tasks` under partial coverage, open, blocked, known worktrees over discovered, awaiting final and the age.
```

### AFTER (candidate)

Hunk 31c31, Task 1, candidate line 31:
```
> Create `src/superclaude/contracts/progress.schema.json` (the folder `src/superclaude/contracts/` holds only `__init__.py` today) and its schema tests in a new file `tests/test_progress.py`. The schema is JSON Schema draft-07, the dialect that `tests/observe/test_snapshot_schema.py` already validates with `Draft7Validator` from the installed `jsonschema` package. Its description carries the words "PROPOSED, not an Orca contract". Define the fields exactly as the table in section 3.2 of `./source.md`: root `schemaVersion` (const 1), `producer {name, version}`, `projectKey`, `revision`, `generatedAt`, `observedAt`, `coverage`; `project` with the worktree counts, `tasks {total, complete, open, blocked, ruled}` and `stageCounts`; `worktrees[]` with `worktreeKey`, `label`, `active` (boolean or null), `stage {word, index, of}`, `basis`, `signals {retries, lastChangeAt}`, `steps[]`, `packages[]` and a `reason` (D-007: a closed enum of exactly `unread`, `no-evidence`, `unscanned-budget`, `worktree-not-readable`, `git-filter-blocked`, or null; it is set only on an unknown row, and no free text is published; the existing unscanned texts map as `worktree not readable` to `worktree-not-readable`, the time-budget text to `unscanned-budget` and the git filter text to `git-filter-blocked`); `packages[]` with `tasks` (object or null) and `spec` (object or null). Producer objects are closed (`additionalProperties: false`); `state`, `phase`, `reason` and `stage.index` are closed enums as listed in the section; no percent field exists.
```

Hunk 38c38, candidate line 38:
```
> - A package with `tasks` null and a `reason` validates, so unknown is null plus a reason and never a guessed number; a `worktrees[]` entry with `reason` `unread` validates and one with a free text reason fails (D-007).
```

Hunk 45c45, candidate line 45:
```
> Create `src/superclaude/contracts/progress.py` with the constants `PROGRESS_SCHEMA_VERSION = 1` (named so that it does not clash with the `SCHEMA_VERSION` that other modules assign; D-006), `LEDGER_BOUND_BYTES` (2 MiB), `STAGE_FILE_BOUND_BYTES` (256) and `SWEEP_FILE_BUDGET_BYTES` (1.75 MiB, the design budget below the observer's 2 MiB cap), the frozen dataclasses `TaskCounts` and `LedgerFacts`, and the pure function `parse_ledger(text) -> LedgerFacts` that follows section 4.2 of `./source.md`: strict UTF-8 and one terminating newline, nine compiled patterns re-implemented from `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` (header, start, verdict, Ruling, retry, halt, `PLAN:` pin, `FINAL:` and the archive marker; the header, the `PLAN:` pin, the `FINAL:` line and the archive marker are bookkeeping records that are legal but add no task fact), per-task latest start, latest verdict, Ruling and last record, done when the latest verdict is `complete` and the latest start precedes it, an orphan `complete` counted as done and added to `unstarted`, a new start after a complete reopening the task, blocked when the last record after the latest start is a `blocked` verdict or a halt, retrying when it is a retry line. A line matching no pattern gives reason `ledger-nonconforming` with the first bad line number and no counts; a cut last line gives `ledger-truncated`. The module imports only the standard library at module level (Task 5 adds the one function that imports `jsonschema` inside its body). Add the grammar pin test in `tests/test_progress.py`: it reads every fenced line of `ledger.md` that begins with `^` at test time (nine pattern lines, whether or not they sit behind a `ledger-grammar-block` marker) and asserts that each of the nine patterns in `progress.py` equals one of them.
```

Hunk 69c69,70, candidate lines 69-70:
```
> - A task is running (D-002) when its latest start has no later verdict; a `retrying` task counts as running. `blocked` is any blocked task and no running task (section 4.3 of `./source.md`).
> - A four-task plan with two completed tasks, one blocked and one untouched (no ledger record at all) gives total 4, complete 2, open 2 and phase `blocked` (D-002); a second fixture with two completed tasks, one started task with no verdict and one untouched task gives phase `running`, and the same fixture with the started task replaced by a `retrying` task also gives `running` (D-002); all four complete with no `FINAL:` line gives phase `awaiting-final`.
```

Hunk 76c77, candidate line 77:
```
> In `src/superclaude/contracts/progress.py` add `stage_for(...)`, the frozen dataclasses `PackageFacts` and `WorktreeFacts`, the helper `unknown_worktree(reason)` (a `WorktreeFacts` with `active` null, no packages and the given reason, one of the five words of the Task 1 `reason` enum; D-007) and `build_document(...)` as in sections 4.4 and 4.5 of `./source.md`. A worktree whose `progress` is None is treated by `build_document` as `unknown_worktree("unread")`, so no worktree drops out of the discovered and unknown counts. Stage `of` is 3. Index 1 needs positive specification evidence (stage word `research` or `spec`, or a bound brainstorm run); index 2 when a bound valid plan has a task not done; index 3 when all tasks of a nonempty plan are done; a worktree whose stage word is `plan`, `implement` or `debug` with no bound package gets index null with reason `package-unbound`; the raw stage word is a free string for display only. `build_document` groups packages by project and package key, counts equal copies once, excludes copies with differing facts (reason `conflict`, coverage `partial`), sums distinct packages per worktree, sums project task counts over eligible known packages of active worktrees keeping `complete + open = total` and `blocked <= open`, sets `coverage` to `complete` only when nothing is unknown, conflicting or omitted, computes `revision` as the first 16 hex characters of the SHA-256 of the canonical JSON of the document without `generatedAt`, `observedAt` and `revision`, and orders worktrees blocked first, then stage index, then `worktreeKey`.
```

Hunk 86c87, candidate line 87:
```
> - No percentage is present anywhere in the returned document, and the returned document validates against `src/superclaude/contracts/progress.schema.json` when Task 1 is present, and this check also covers a document that holds an unknown row (reason `unread`) (D-007).
```

Hunk 92c93, candidate line 93:
```
> In `src/superclaude/contracts/progress.py` add `fit_budget(doc, rest_bytes, limit)`, `validate_document(doc)` and `parse_consumer(raw)` with the frozen dataclass `ConsumedProgress`, as in sections 3.1 and 4.6 of `./source.md`. `fit_budget` is step 1 of the size fit: it drops worktree rows from the end of the display order until `rest_bytes` plus the serialized document is under `limit`, counts the dropped rows in `omittedWorktrees`, removes their tasks from the sums, sets coverage `partial`, never truncates JSON text, and returns the fitted document together with `still_over_by` (the bytes by which `rest_bytes` plus the document still exceeds `limit` after every row that may be dropped is dropped; 0 when it fits), so that Task 9 can run step 2 on the sweep section. `validate_document` is strict (it applies the schema file from Task 1 with the `jsonschema` package, imported inside the function body); it is the one function of the module that reads a file, it is never called on the producer path (`build_document`, `to_json`), and it serves tests and consumers that want strict validation. `parse_consumer` is tolerant: it never raises, validates only the fields it knows, shows an unknown enum value as raw text, and `ConsumedProgress` keeps, besides the known fields, a sanitized copy of the whole document with its unknown fields, bounded in depth and size (D-003), and rejects an unknown major `schemaVersion` for progress only.
```

Hunk 98,99c99,100, candidate lines 99-100:
```
> - `parse_consumer` on a document with an unknown extra field and an unknown enum value returns the known fields, keeps the unknown enum value as text and keeps the unknown field in the sanitized copy of the document (D-003); on `schemaVersion` 2 it returns an unsupported-version result; on a non-object it returns an invalid result; none of the three raises.
> - `make lint-architecture` passes, and an AST test in `tests/test_progress.py` asserts that the four progress constants `PROGRESS_SCHEMA_VERSION`, `LEDGER_BOUND_BYTES`, `STAGE_FILE_BOUND_BYTES` and `SWEEP_FILE_BUDGET_BYTES` are assigned in `src/superclaude/contracts/progress.py` only and are imported, not redefined, by `cli/sweep` and `cli/observe` (other modules keep their own `SCHEMA_VERSION`, for example `src/superclaude/cli/observe/export.py`; D-006); the lint run alone cannot see a second definition, so the test carries that claim.
```

Hunk 108c109, candidate line 109:
```
> Edit `src/superclaude/cli/sweep/models.py`: `WorktreeState` (line 339) gets a trailing field `progress: WorktreeFacts | None = None`, so every existing constructor call stays valid. Edit `src/superclaude/cli/sweep/probes.py`: add `read_progress_inputs(path, packages, changed, branch, budget)` (section 3.3 of `./source.md`) and call it from `_read_worktree` (line 1402) right after `_worktree_state` has the status (line 1429), so both `collect` (line 2050) and `read_worktree` (line 1433) receive the facts. The four exits that go through `_failed_worktree` (lines 1411, 1416, 1421 and 1427; line 1416 is the budget-spent exit) never reach line 1429, so `_failed_worktree` (line 1439) attaches `unknown_worktree(reason)` from Task 4 to the state it builds (only the Task 1 `reason` words, D-007: `worktree-not-readable` for the `os.stat` exit and for a failed git call that is not a budget cut, `git-filter-blocked` for the filter exit, `unscanned-budget` for the two budget exits; no free text is published) and starts no new read; `progress` is therefore None only for states built outside `_read_worktree`. The new reads run only after the status was read. It reads, bounded and inside the worktree root, for each bound package its plan, `source.md`, `return-contract.yaml` and `progress.md`, hashes the bytes with SHA-256, and reads the set as a pair with one retry (extending `_stable`, line 793, from one path to a set of paths) and then `conflict`. It reads `.dev/issues/<N>/stage.md`, else `stage.done`, where `<N>` is the `issue-<N>` part of the branch, opened with `O_NOFOLLOW | O_NONBLOCK`, only when it is a regular file, at most 256 bytes, and only when its first line matches `^stage: [a-z][a-z-]{0,31}$`; otherwise the stage word is null with reason `stage-unreadable`. When the sweep budget is spent or `git status` was not read, the worktree is `unknown` and coverage becomes `partial`. It runs no process and calls no git beyond the status call that already exists.
```

Hunk 123c124, candidate line 124:
```
> In `src/superclaude/cli/sweep/probes.py` implement the binding and activity rules of section 4.1 of `./source.md` inside `read_progress_inputs`. A package is bound when `_package_active(pkg, changed)` (line 1315) is true, or when the issue number parsed from the branch (`issue-<N>`) is known and the tasklist locator names the package. The locator is the rule written in `src/superclaude/skills/sc-issue-protocol/refs/claim.md` under "Tasklist locator": a to-do package whose `source.md` has a line starting `# Summary: #<N> ` within its first five lines, ignoring a package whose `return-contract.yaml` says `status: failed` or `review_verdict: FAIL`. Folder presence never binds and `PackageRecord.active` is not the activity rule. Keep a per-collect memo, keyed by package id, size and `mtime_ns` of `source.md`, shared across worktrees inside one `collect` call, held in one new field of the `Budget` object that `collect` creates and passes to every `_read_worktree(path, budget)` call (so no signature changes and there is no module-level mutable state), because `.dev/tasks` is tracked and every worktree lists the same to-do folders. A worktree is active when it has a bound package that is not finished, or a bound spec run whose four milestones are not all present (section 4.1 step 5 of `./source.md`; Task 10 binds and measures the spec run and feeds this rule, so the rule is stated here once); finished-or-idle when its evidence is only finished, archived or a stage file, or only a finished spec run (four milestones, no package); and unknown when the evidence is ambiguous or absent (reason `no-evidence` for a worktree with no evidence at all, reason null for an ambiguous one; only the Task 1 `reason` words are used, D-007). The main checkout is read like any worktree and labelled `main checkout`.
```

Hunk 161,162c162,165, candidate lines 162-165:
```
> - `to_json` output for a result with no progress facts (no worktrees, or every `progress` None) is byte-equal to its output before this change; with progress facts and no cut, only the new `progress` key differs; after a step 2 cut, only `progress`, the emptied `packages` lists and the new `packages_omitted` keys of the cut `worktrees[]` entries differ (D-004). The callers that read the sweep JSON pass: `tests/sweep/test_report.py`, `tests/sweep/test_terminal_ask.py`, `tests/sweep/test_classify.py`, `tests/asks/test_asks.py` and `src/superclaude/cli/sweep/module.py`, and `uv run pytest tests/sweep -q` passes with the one edit to `tests/sweep/test_cli_contract.py` named above and no other edited assertion.
> - A 100-worktree sweep file built by the test, each worktree listing 235 package entries of the real entry size (about 86 bytes compact, about 91 bytes as the live file is written), has a scan without `progress` that already exceeds `SWEEP_FILE_BUDGET_BYTES` (1,835,008 bytes, 1.75 MiB; the test asserts this before the cut). After both fit steps (D-001): `progress.omittedWorktrees` is 100, coverage is `partial`, the `worktrees[]` entries cut from the last backwards have an empty `packages` list and an integer `packages_omitted`, the whole file is at or under 1.75 MiB (so under `SWEEP_FILE_MAX_BYTES`, `src/superclaude/cli/observe/sweepfile.py:26`), the session rows are byte-equal to the uncut output and the existing `parse_sweep` returns state ok.
> - A second fixture with shorter package lists, built so that the scan without `progress` is under the budget and with `progress` is over it (the test asserts both before the cut), keeps the first `progress` rows after step 1: `omittedWorktrees` is above 0 and no `worktrees[]` entry has `packages_omitted` (D-001).
> - Stop rule (D-001): when the session rows alone exceed the budget, every list is emptied and the file is published over the budget with a reason recorded (the remaining overage in bytes, asserted by the test); it is never truncated and session rows are never dropped.
```

Hunk 189c192, candidate line 192:
```
> Edit `src/superclaude/cli/observe/sweepfile.py`: `SweepRead` (line 73) gets `progress: ConsumedProgress | None = None` and `progress_state: str | None = None` with the values `ok`, `absent`, `invalid` and `unsupported-version`; `parse_sweep` (line 268) fills them from `doc.get("progress")` through `parse_consumer`, which also fills the bounded whole-document copy with its unknown fields (D-003), every string passes `sanitize`, and a bad object sets only `progress_state`, leaving every other field exactly as before. Two reader rules of `merged-requirements.md` (section 4, consumer rule 8) are implemented here. First, a document whose `generatedAt` or `observedAt` is more than 30 seconds ahead of the observer's clock (the value already used for `sweep_age_seconds`) sets `progress_state` `invalid`. Second, within one observer session an `observedAt` older than the last accepted one is not shown as newer: `Collector._read_sweep` (line 244), which already caches the whole `SweepRead` by folder, inode, modification time and size, keeps the last accepted progress object of the session and, when a newly read document has an older `observedAt`, keeps the last accepted object and marks it stale; no protection across restarts is claimed. Dependents that must keep working: `read_sweep` (line 317), the collector, `src/superclaude/cli/observe/commands.py` and the observer tests that build a `SweepRead` (for example `tests/observe/test_sweepfile.py`, `tests/observe/test_collector.py`, `tests/observe/test_sweep_join.py`).
```

Hunk 218c221, candidate line 221:
```
> Edit `src/superclaude/cli/observe/view.py`: `View` (line 373) gets a trailing field `progress: ProgressBand | None = None` after `sweep_age_seconds` (the band also carries the whole-document copy of `ConsumedProgress`, so the export reads it from the `View`; D-003), plus the frozen dataclasses `ProgressBand`, `ProjectRow` and `WorktreeRow` (section 3.4 and 6.2 of `./source.md`); `build_view` (line 1324) fills it only when `show_sweep` is true and `SweepRead.progress` is present. The band carries every worktree row in display order, the age in seconds, the stale flag and the coverage. Edit `src/superclaude/cli/observe/export.py` and `src/superclaude/cli/observe/snapshot.schema.json` so the snapshot gains an optional root `progress` holding the producer's progress document unchanged (the sanitized, bounded whole-document copy of Task 5, unknown fields included; D-003). The root of the snapshot stays closed, so the field `progress` is declared, and its inner schema is open (no `additionalProperties: false` inside it); the snapshot `schemaVersion` stays 1. The guard in `tests/observe/test_snapshot_schema.py` (`test_snapshots_carry_no_forbidden_keys_words_or_fixture_input_values`) lowercases the snapshot text and bans the word `worktree`, which the progress document's own keys `worktrees` and `worktreeKey` contain; that guard runs only over the fixture variants, which are built with `show_sweep` off and so carry no `progress`, and it stays unedited (D-003). The snapshot with a `progress` root is checked by a new test beside it that applies the same banned keys and the other banned words and allows `worktree` only inside the progress object's own key names. With the sweep group off, the screen and the record stay byte-identical to the recorded release-1 surface. Dependents: `build_view` has 109 callers, mostly tests (`tests/observe/test_view.py`, `test_session.py`, `test_export.py`, `test_snapshot_schema.py`, `test_golden_contract.py`, `test_deep_nesting.py`, `test_sweep_join.py`).
```

Hunk 225c228,229, candidate lines 228-229:
```
> - A sweep file whose `progress` object holds an unknown optional field (for example an extra key inside a package entry) gives a snapshot whose root `progress` still holds that field, and that snapshot validates (D-003).
> - `tests/observe/test_view.py` shows the band data for a fixture read: the project row holds the active count (with a `+?` marker when coverage is partial), done over total labelled `known tasks` under partial coverage, open, blocked, the Known measure (fully measurable active worktrees over active plus unknown worktrees, from the project counts of the document, as in `merged-requirements.md` section 6; D-005), awaiting final and the age. When `fit_budget` drops rows, only the task sums lose their tasks and `omittedWorktrees` counts the rows; the worktree counts `activeWorktrees` and `unknownWorktrees` are not decremented (section 4.6 of `./source.md`; D-005). A fixture with one fully measurable active worktree, one unknown worktree and one idle worktree gives Known 1 of 2: the idle worktree is in neither the numerator nor the denominator (D-005).
```

## Prior blockers

**D-001 (Task 9 size check cannot pass): resolved.**
- The new fixture arithmetic holds. 100 × 235 × 86 = 2,021,000 bytes and 100 × 235 × 91 = 2,138,500 bytes. Both exceed 1.75 MiB = 1,835,008 bytes, so the scan without `progress` already exceeds the budget.
- With the rest of the scan alone over the budget, step 1 drops all 100 rows, so `omittedWorktrees` 100 is reachable. Step 2 then empties the lists until the file is at or under 1.75 MiB.
- The second fixture (scan under the budget, scan with `progress` over it) is consistent with step 1 alone. The stop rule is stated, but where the overage is recorded is not (see F1).
- The old "under 2 MiB" wording is gone.

**D-002 (Task 3 phase `running` against spec `blocked`): resolved.**
- The new definition says a task is running when its latest start has no later verdict, and a `retrying` task counts as running.
- The four-task fixture (2 complete, 1 blocked, 1 untouched) now expects `blocked`. That matches source.md:188, because no task is running.
- The fixtures with a started task and with a `retrying` task expect `running`.
- A halt always follows a `blocked` verdict in `ledger.md`, so a halted task is not running and no contradiction arises.

**D-003 (export drops fields): resolved.**
- `ConsumedProgress` now keeps a sanitized, bounded copy of the whole document (Task 5). Task 11 fills it. Task 13 carries it through `View.progress` to the export.
- The inner snapshot schema is declared open and a bullet checks that an unknown field survives.
- Guard text against `tests/observe/test_snapshot_schema.py` matches the real file.
  - The test name is correct.
  - It does lowercase `json.dumps(snapshot)` and test it against `FORBIDDEN_WORDS`, which contains `"worktree"` (lines 283-289, 320-324).
  - `every_snapshot` calls `build_view(..., Session(), clock)` without `show_sweep`, and `show_sweep` defaults to False at `view.py:1329`. So the variants carry no `progress`.
  - `FORBIDDEN_KEYS` holds `worktreeId`, not `worktreeKey`, so the new keys do not collide.

**D-004 (Task 9 "only progress and packages_omitted differ"): resolved.** The sentence now names `progress`, the emptied `packages` lists and the `packages_omitted` keys of the cut entries.

**D-005 (wrong Known denominator): resolved.**
- "known worktrees over discovered" is gone from the candidate (0 matches).
- The new text uses the `merged-requirements.md` line 275 definition: fully measurable active worktrees over active plus unknown worktrees.
- The fixture of 1 measurable active, 1 unknown and 1 idle gives 1 of 2, which is arithmetically consistent.
- It states that `activeWorktrees` and `unknownWorktrees` are not decremented when rows are dropped.

**D-006 (`SCHEMA_VERSION` assigned in ten modules): resolved.**
- The constant is renamed `PROGRESS_SCHEMA_VERSION`. Candidate lines 45 and 100 are the only mentions of `SCHEMA_VERSION`, and both are either the new name or the explanation of the clash.
- A search of `src` shows `^SCHEMA_VERSION` assigned in ten modules and no existing `PROGRESS_SCHEMA_VERSION`. A search of `src` for `LEDGER_BOUND_BYTES`, `STAGE_FILE_BOUND_BYTES` and `SWEEP_FILE_BUDGET_BYTES` also finds nothing. So the four-name AST test can pass.

**D-007 (unknown rows with reasons outside the enum): resolved.**
- Task 1 adds a closed `reason` enum to `worktrees[]` with five words plus null. It is documented as set only on unknown rows and as the mapping of the three existing unscanned texts.
- The mapping of the four `_failed_worktree` exits matches the real code at `probes.py:1411-1427`:
  - 1411 is the `os.stat` failure, mapped to `worktree-not-readable`.
  - 1416 is the budget exit, mapped to `unscanned-budget`.
  - 1421 is the filter exit, mapped to `git-filter-blocked`.
  - 1427 is the git failure, mapped to `unscanned-budget` on a budget cut and otherwise `worktree-not-readable`.
- Task 4 uses `unread`. Task 7 uses `no-evidence` and null. Task 4's validation check now covers an unknown row.

## New findings

No new blocking finding. The five findings below are not blocking. Each is a gap that needs a guess about which reading the implementer takes, or a defect of form.

- **F1 (origin=changed, Medium).** Task 9's stop rule says the file is "published over the budget with a reason recorded (the remaining overage in bytes, asserted by the test)", but it names no place to record it.
  - The `progress` schema is closed and the sweep top-level key set is pinned at sixteen keys. So a test can read the overage only through some channel the plan does not name.
  - An implementer has to guess the channel.
- **F2 (origin=changed, Medium).** The D-007 value `worktree-not-readable` contains the banned word `worktree`.
  - Task 13's new test "allows `worktree` only inside the progress object's own key names". A fixture that carries that reason as a value would fail it.
  - Whether the fixture includes that reason is the implementer's choice.
- **F3 (origin=unchanged, Medium).** Task 4 gives a worktree with stage word `plan`, `implement` or `debug` and no bound package the reason `package-unbound`. Task 6 gives a bad stage file the reason `stage-unreadable`. Such a worktree has no `packages[]` entry to hold either reason. The new worktree-level enum lists exactly five other words. The plan names no other home for either, so the implementer has to choose a placement.
- **F4 (origin=changed, minor).** Task 6's acceptance bullet requires only "a reason" from each of the four exits. It does not name the mapped word, and the producer path never calls `validate_document`. A free-text reason could pass every check.
- **F5 (origin=changed, minor).** Task 13 says Known is computed "from the project counts of the document". The numerator (fully measurable active worktrees) is not a project field. `merged-requirements.md:275` derives it from package `state` and null `tasks` in `worktrees[]`. The citation "(section 4.6 of `./source.md`; D-005)" for the not-decremented rule points at a spec line that is silent on it. The fixture result is unaffected.

## Follow-up candidates (none blocking)

- F1 to F5 above.
- Task 14 lists display words for package reasons only. The new worktree-level words (`unread`, `no-evidence`, `unscanned-budget` and the others) have no display word, so a row with one of them would show `unknown`.
- Task 5's first fixture (1.7 MB of `rest_bytes`, 100 rows of 4 package facts) may not lose any rows if "MB" is decimal. This text is unchanged from the baseline and I did not verify it.

## Coverage

I covered:
- Every changed hunk in the diff (31, 38, 45, 69-70, 77, 87, 93, 99-100, 109, 124, 162-165, 192, 221, 228-229).
- The seven prior blockers.
- The byte arithmetic of the Task 9 fixtures.
- The `reason` words across Tasks 1, 4, 6 and 7 against `probes.py:1402-1443`.
- The old constant name and the old Known denominator (no stale mention left).
- The guard text of Task 13 against `tests/observe/test_snapshot_schema.py`.

I did not re-grade D-008 to D-020.

scoped PASS: changed lines + prior blockers

verdict: PASS

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "the file is published over the budget with a reason recorded (the remaining overage in bytes, asserted by the test)", "refs": ["D-001"], "claim": "The stop rule names no place where the overage is recorded, so the implementer must guess a channel when the schema and the sixteen-key set are both closed."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "allows `worktree` only inside the progress object's own key names", "refs": ["D-003", "D-007"], "claim": "The reason value `worktree-not-readable` contains the banned word, so a fixture that carries it as a value fails the new snapshot test as written."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "index null with reason `package-unbound`", "refs": ["D-007"], "claim": "The reasons `package-unbound` and `stage-unreadable` have no stated home when a worktree has no package entry and the worktree reason enum holds five other words (unchanged text)."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "`unscanned-budget` for the two budget exits; no free text is published", "refs": ["D-007"], "claim": "No Task 6 acceptance check pins the mapped reason word of each exit, so free text could pass."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "from the project counts of the document, as in `merged-requirements.md` section 6; D-005", "refs": ["D-005"], "claim": "The Known numerator is derived from the worktree rows in the requirements, not from project counts, and the not-decremented rule cites a spec line that is silent on it."}
{"prior": "D-001", "status": "resolved"}
{"prior": "D-002", "status": "resolved"}
{"prior": "D-003", "status": "resolved"}
{"prior": "D-004", "status": "resolved"}
{"prior": "D-005", "status": "resolved"}
{"prior": "D-006", "status": "resolved"}
{"prior": "D-007", "status": "resolved"}
```
