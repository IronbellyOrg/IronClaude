```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.74
citations_total: 126
citations_revalidated: 126
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the second pre-execution review of the plan for issue 1099 (progress bars and compact KPIs in the terminal dashboard): the plan was regenerated after the first review (7 blocking findings) and checked again against its source `source.md` (the design spec plus a closing Revision 1 section). Two reviewers on different model classes read it, a debate merged their findings (17 of 20 points agreed), the fault-finder's two plan defects were checked by hand against the repository and the spec, and every citation was re-read.
What each answer does: No answer needed. The plan fails again (7 blocking, 11 medium): the workflow repairs the blocking findings on a copy of the plan (fix cycle 2 of at most 3) and reviews the copy.
Risks: the regenerated plan still has a size check that cannot pass, a phase check that contradicts the spec, an export that drops fields, a check that no other module assigns `SCHEMA_VERSION` (ten do), and unknown worktree rows with no valid reason word; the repairs touch several tasks, so a third review is needed before the plan can be implemented.

## Inferred requirements (Pass 2)

The source has six parsed requirement ids (REQ-1099001 to REQ-1099006, all matched), so 60 more rows were inferred, each quote-pinned to its source line. Coverage over the union: 60 of 66 by the matrix (0.9091; the matrix notes one word-only false match, INF-035, so 59 of 66 or 0.8939 by hand). Unmapped: INF-010, INF-012, INF-026, INF-042, INF-043, INF-045 (INF-043 is WP8, the live look at the screen, which the plan gate leaves to the executor and which is D-012 here). All 60 quotes matched on re-read; see the evidence file.

| INF id | Verbatim quote (cut at 220 characters) | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | The size budget is enforced inside `to_json` too, on the whole serialized document | source.md:28 | MATCH; tasks: Task 5 |
| INF-002 | `progress` is NOT added to `WATCH_CONSUMED_FIELDS`, so it never makes a tick non-quiet | source.md:29 | MATCH; tasks: Task 9 |
| INF-003 | A central PostgreSQL database (OD-1), a new per-task write (OD-2), a spec-record writer (OD-3), the host timer (OD-4), a watcher or an observer-side derivation (OD-5). | source.md:33 | MATCH; tasks: Task 16 |
| INF-004 | `cli/observe` never imports `cli/sweep` and the reverse; both import `contracts.progress` only. | source.md:70 | MATCH; tasks: Task 5 |
| INF-005 | No percent is stored. Unknown is JSON null plus a `reason` | source.md:120 | MATCH; tasks: Task 1 |
| INF-006 | opened with `O_NOFOLLOW / O_NONBLOCK`, only if `S_ISREG`, inside the root, at most 256 bytes, first line must match `^stage: [a-z][a-z-]{0,31}$` | source.md:136 | MATCH; tasks: Task 6 |
| INF-007 | No write, no process, no git call is added | source.md:140 | MATCH; tasks: Task 12 |
| INF-008 | a bad object sets only `progress_state` and leaves every other field as before | source.md:146 | MATCH; tasks: Task 11 |
| INF-009 | optional root `progress` holding the same document | source.md:151 | MATCH; tasks: Task 1 |
| INF-010 | The renderer decides how many rows fit; the snapshot export carries all of them. | source.md:154 | MATCH; tasks: unmapped |
| INF-011 | Folder presence never binds; `PackageRecord.active` is not the activity rule | source.md:163 | MATCH; tasks: Task 7 |
| INF-012 | when `last_verdict` is `complete` and `last_start < last_verdict` | source.md:178 | MATCH; tasks: unmapped |
| INF-013 | A line that matches no pattern gives `ledger-nonconforming` with its line number and no counts; a cut last line gives `ledger-truncated`; unknown task ids and duplicate headings give `conflict`. | source.md:180 | MATCH; tasks: Task 2 |
| INF-014 | after it, the latest `PLAN:` pin must equal `(plan_sha, source_sha)` (`archive_workspace.py:344-352`), else `conflict`, reason `plan-changed` or `source-changed`, null counts. | source.md:186 | MATCH; tasks: Task 3 |
| INF-015 | `phase`: `not-started` (no start), `running`, `blocked` (any blocked task and none running), `awaiting-final` (all done, no `FINAL:`), `complete` (`FINAL:` present, still in `to-do/`), `archived` (in `done/`). | source.md:188 | MATCH; tasks: Task 3 |
| INF-016 | A worktree whose stage word is `plan`, `implement` or `debug` with no bound package gets index null, reason `package-unbound`. | source.md:192 | MATCH; tasks: Task 4 |
| INF-017 | Equal normalized facts across worktrees count once; differing facts exclude the package from sums with reason `conflict` and set coverage `partial`; never choose by newest time. | source.md:196 | MATCH; tasks: Task 4 |
| INF-018 | `revision` = first 16 hex characters of SHA-256 over the canonical JSON (sorted keys, no spaces) of the document without `generatedAt`, `observedAt` and `revision`; repeated sweeps over identical facts give the same v... | source.md:200 | MATCH; tasks: Task 4 |
| INF-019 | Order for display: blocked rows first, then stage index, then `worktreeKey`; never by ratio. | source.md:201 | MATCH; tasks: Task 4 |
| INF-020 | (2) if still over, shrink the existing `worktrees[].packages` lists of the sweep section | source.md:205 | MATCH; tasks: Task 9 |
| INF-021 | (3) never touch `rows[]` (session rows) and never truncate JSON text. | source.md:205 | MATCH; tasks: Task 1 |
| INF-022 | plus one new glyph `bar_empty` (unicode `░`, ASCII `-`) added to `GLYPHS` | source.md:231 | MATCH; tasks: Task 14 |
| INF-023 | otherwise `View.progress` is None and the screen is byte-identical to the release-1 surface | source.md:235 | MATCH; tasks: Task 13 |
| INF-024 | `allowed = max(0, min(W, capacity0 - min(MIN_LEDGER_ROWS, max(len(visible_rows), 1))))` | source.md:241 | MATCH; tasks: Task 15 |
| INF-025 | Budget 0: no band and nothing else changes. Budget 1: project row only. | source.md:243 | MATCH; tasks: Task 15 |
| INF-026 | No new focus mode and no new key in v1; hidden rows are reachable only through the snapshot export (recorded follow-up). | source.md:244 | MATCH; tasks: unmapped |
| INF-027 | `find_sweep_dir` keeps `--sweep-dir` first, then the ancestors of the current folder, then the main checkout found from the worktree's `.git` pointer file with the 4096-byte cap (INV-011); it runs no process and no git | source.md:248 | MATCH; tasks: Task 12 |
| INF-028 | `WorktreeState(...)` built exactly as in every existing test (no `progress` argument) | source.md:288 | MATCH; tasks: Task 6 |
| INF-029 | both published files carry an identical `progress` for identical facts; a changed ledger changes `progress` on a quiet tick and creates no new report pair | source.md:289 | MATCH; tasks: Task 9 |
| INF-030 | `parse_sweep` over a file with a corrupt `progress` object, with an unknown major version, and with none | source.md:291 | MATCH; tasks: Task 11 |
| INF-031 | the screen stays on the same layout path it would take with no band; band rows never push ledger rows below `min(MIN_LEDGER_ROWS, ...)`; every band line is one line | source.md:292 | MATCH; tasks: Task 15 |
| INF-032 | bindings with the per-tick memo equal bindings without it on a 105-package fixture; a changed `source.md` (size or mtime) invalidates its entry | source.md:293 | MATCH; tasks: Task 7 |
| INF-033 | passes: schema version and bounds are defined once, in `contracts/progress.py`, and imported elsewhere | source.md:294 | MATCH; tasks: Task 3 |
| INF-034 | finds the main checkout's `.dev/sweeps`; parity test against `scope.project_scope` on the same fixture | source.md:295 | MATCH; tasks: Task 12 |
| INF-035 | then `make test` and `make lint` | source.md:297 | MATCH; tasks: Task 5 |
| INF-036 | Contract and producer: schema, `progress.py` (ledger parse, plan ids, measure, build, fit, validate, consume), pin test | source.md:305 | MATCH; tasks: Task 3 |
| INF-037 | Sweep reads: `WorktreeState.progress`, `read_progress_inputs`, bounded paired read, stage-file guard, locator and memo, brainstorm folder binding | source.md:306 | MATCH; tasks: Task 8 |
| INF-038 | one measured sweep on this checkout stays inside the 90 s budget (measurement recorded, not assumed) | source.md:306 | MATCH; tasks: Task 9 |
| INF-039 | Sweep publish: `to_json` key, `fit_budget`, both publication paths | source.md:307 | MATCH; tasks: Task 9 |
| INF-040 | Observer data: `SweepRead.progress`, `parse_sweep`, `View.progress`, `build_view`, export, snapshot schema, sweep-file discovery | source.md:308 | MATCH; tasks: Task 13 |
| INF-041 | Rendering: glyph, band lines, two-pass budget on both paths, goldens | source.md:309 | MATCH; tasks: Task 15 |
| INF-042 | meanings of stage, done, unknown, KPIs, update timing and the contract are described; the sweep-timer dependency is stated | source.md:311 | MATCH; tasks: unmapped |
| INF-043 | `make test`, `make lint` pass; T15 empty diff; a live look at the screen on a known fixture matches the counts | source.md:312 | MATCH; tasks: unmapped |
| INF-044 | It does depend on a host cron line that exists outside this repository (OD-4); the plan must state that dependency and must not install or edit it. | source.md:347 | MATCH; tasks: Task 16 |
| INF-045 | the plan must keep WP1 first, state the OD-4 dependency, and carry the acceptance block of the issue (`criteria.md` append) unchanged | source.md:392 | MATCH; tasks: unmapped |
| INF-046 | `to_json` adds the top-level key `progress` only when at least one worktree carries progress facts; a result with no worktrees or with no facts stays byte-equal to today. | source.md:400 | MATCH; tasks: Task 9 |
| INF-047 | from the last worktree backwards, each cut list is emptied and its entry gets one new key `packages_omitted` (an integer, present only on a cut entry); session rows are never touched. | source.md:401 | MATCH; tasks: Task 9 |
| INF-048 | One real run of the sweep on this checkout after the change is an acceptance bullet of the task that publishes the key (not a new task) | source.md:402 | MATCH; tasks: Task 9 |
| INF-049 | a pass line: under 90 seconds and no worktree row marked unscanned because of the budget | source.md:402 | MATCH; tasks: Task 9 |
| INF-050 | `build_document` also treats a None as an unknown worktree with reason `unread`, so no worktree drops out of the discovered and unknown counts. | source.md:403 | MATCH; tasks: Task 4 |
| INF-051 | A worktree is active also when it has a bound spec run (section 4.1 step 3) whose four milestones are not all present | source.md:404 | MATCH; tasks: Task 7 |
| INF-052 | The allow-list test of the read-only guard names the locator's own bounded reads: the first five lines of `source.md` and the status lines of `return-contract.yaml` of every to-do package | source.md:405 | MATCH; tasks: Task 8 |
| INF-053 | The parser check of the ledger task uses only ledger records (for example two complete, one blocked, one retrying) | source.md:406 | MATCH; tasks: Task 2 |
| INF-054 | `validate_document` imports `jsonschema` inside the function and reads the schema file | source.md:410 | MATCH; tasks: Task 5 |
| INF-055 | The band lines are built in `_compose` and handed to `_framed_ledger` as an argument, so the function reads no new `view` field and the guard passes unchanged. | source.md:411 | MATCH; tasks: Task 15 |
| INF-056 | reads every fenced line of `ledger.md` that begins with `^` | source.md:412 | MATCH; tasks: Task 2 |
| INF-057 | the plan adds an AST test that the schema version and the byte bounds are assigned in the producer module only | source.md:413 | MATCH; tasks: Task 5 |
| INF-058 | within one observer session an `observedAt` older than the last accepted one is not shown as newer (the last accepted document and its age stay) | source.md:414 | MATCH; tasks: Task 11 |
| INF-059 | a document whose `generatedAt` or `observedAt` is more than 30 seconds ahead of the reader's clock is rejected as invalid | source.md:414 | MATCH; tasks: Task 11 |
| INF-060 | The memo of Task 7 lives in the `Budget` object of the collect call (one new field) | source.md:418 | MATCH; tasks: Task 7 |

Postscript: no INF row was dropped.

## Verdict

FAIL as a plan to execute: 7 blocking, 11 medium, 2 note (finding_counts `{blocking: 7, label_high: 0, medium: 11, note: 2}`). Merge: `sc-adversarial-protocol` Mode A, base reviewer 2 (qa, haiku class), convergence 0.85 (17 of 20 points; strict equality of position labels is 0.65), status partial because four HIGH invariant-probe items were resolved in the merge and not by a third round. Two of the seven blocking findings (D-006, D-007) come from the invariant probe and were checked by the orchestrator against the repository and the spec; the other five were found by the cards and confirmed by both advocates. Full rows with provenance: `adversarial/merged-output.md`; citation check: `artifacts/evidence-validation.md` (126 re-read, 1 dropped; the one dropped citation is plan line 156 of finding D-008, which did not support the identity claim).

## Deviations

"Plan" is `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-230129/TASK-WF-designSpecR1-20261222-230129.md`; "source.md" is `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-230129/source.md`. The finding ids below are the ids of this review; the grade at the start of each headline is the grade.

### Deviation D-001: Blocking (Decision): Task 9's check that the first worktrees keep their progress rows cannot pass once step 2 runs
- **Location:** plan:92-97 (Task 5); plan:156-162 (Task 9)
- **Mapped tasklist item:** Tasks 5 and 9
- **Spec section:** source.md:205 (4.6) and :401 (Revision 1, D-002)
- **Evidence:** plan:92 defines `still_over_by` as the overage after every row that may be dropped is dropped, and plan:97's second fixture "drops every row"; plan:162 expects the 100-worktree fixture (235 package entries of about 86 bytes, about 2,021,000 bytes; about 2.14 MB at the 91 bytes the live file writes) to keep rows for the first worktrees, while the budget is 1,835,008 bytes. Step 2 runs only after every row is gone, so both cannot hold. The same bullet says "under 2 MiB" where step 2 stops at 1.75 MiB.
- **Classification:** drift
- **Classification rationale:** an unpassable check; both cards and both advocates agreed (88 percent). The spec order (source.md:205, :401) stays, so the repair rewords the check, not the order.
- **Default remediation:** Reword plan:162: the fixture's scan without `progress` already exceeds the budget; after both steps `progress.omittedWorktrees` is 100, coverage is `partial`, cut entries (last first) have an empty `packages` list and an integer `packages_omitted`, the file is at or under 1.75 MiB, session rows are byte-equal, `parse_sweep` returns ok; add a second fixture where only `progress` pushes the file over the budget (it keeps the first rows); state the stop rule when the session rows alone exceed the budget.

### Deviation D-002: Blocking (Decision): Task 3 expects phase `running` for a fixture the spec calls `blocked`
- **Location:** plan:69 (Task 3)
- **Mapped tasklist item:** Task 3
- **Spec section:** source.md:188 (4.3)
- **Evidence:** plan:69 expects phase `running` for two complete, one blocked and one untouched task; source.md:188 defines `blocked` as any blocked task and none running, and no task in that fixture is running; `running` is never defined.
- **Classification:** drift
- **Classification rationale:** an acceptance check that contradicts the spec; both cards and both advocates agreed (90 percent).
- **Default remediation:** Task 3: expect `blocked`; define `running` (a task whose latest start has no later verdict, a retrying task counting as running) and add a fixture for each phase.

### Deviation D-003: Blocking (Decision): Task 13 exports the consumed fields, not the document, and has no carrier for the rest
- **Location:** plan:218 (Task 13); plan:92 (Task 5); `src/superclaude/cli/observe/export.py:192-231`
- **Mapped tasklist item:** Tasks 5, 11 and 13
- **Spec section:** source.md:248 (6.4)
- **Evidence:** plan:218 gives the snapshot root `progress` as "the consumed progress object (the fields `parse_consumer` keeps)"; source.md:248 says the snapshot holds the document unchanged; plan:92 gives `ConsumedProgress` no field list and ignores unknown fields; the `View` carries only a `ProgressBand`; the root of the snapshot schema is closed. A tolerated optional field would vanish from the snapshot while every listed check passes.
- **Classification:** drift
- **Classification rationale:** the plan's own text, followed literally, builds the wrong export; both advocates graded it Blocking in Round 2 (55 percent each); the repair spans Tasks 5, 11 and 13.
- **Default remediation:** Keep a sanitized, depth- and size-bounded copy of the whole document in `ConsumedProgress`, carry it through the `View` to the export, declare the inner schema open, add a bullet that an unknown optional field survives, and check the snapshot-schema guard on banned words.

### Deviation D-004: Blocking (Decision): Task 9's check that only `progress` and `packages_omitted` differ is false after a cut
- **Location:** plan:156 and plan:161 (Task 9)
- **Mapped tasklist item:** Task 9
- **Spec section:** source.md:401 (Revision 1, D-002)
- **Evidence:** plan:156 says step 2 empties the `packages` list of each cut `worktrees[]` entry; plan:161 says that after a cut only `progress` and the new `packages_omitted` key differ, so a third value differs.
- **Classification:** drift
- **Classification rationale:** a check that cannot pass as written; both advocates agreed (58 and 60 percent); the first review graded the older version of the same sentence Blocking.
- **Default remediation:** Reword plan:161: only `progress`, the emptied `packages` lists and the new `packages_omitted` keys of the cut entries differ.

### Deviation D-005: Blocking (Decision): Task 13 pins the Known measure to the wrong denominator
- **Location:** plan:225 (Task 13)
- **Mapped tasklist item:** Tasks 13 and 14
- **Spec section:** merged-requirements.md:275; source.md:115 (project fields)
- **Evidence:** plan:225 says "known worktrees over discovered"; merged-requirements.md:275 defines Known as fully measurable active worktrees over active plus unknown worktrees, and Task 14 sends the implementer to that file for the KPI labels; `discovered` is not a project field (source.md:115). A fixture with an idle worktree gives a different denominator.
- **Classification:** drift
- **Classification rationale:** a named acceptance check pins a wrong value; both advocates agreed (58 and 68 percent).
- **Default remediation:** Replace the phrase, say whether the project counts are decremented when rows are dropped, and add a fixture with an idle worktree.

### Deviation D-006: Blocking (Decision): Task 5's AST check that no other module assigns `SCHEMA_VERSION` fails on day one
- **Location:** plan:99 (Task 5); `src/superclaude/cli/observe/export.py:20`; `src/superclaude/cli/engine/cli.py:24`
- **Mapped tasklist item:** Task 5
- **Spec section:** source.md:294 (T38), :413 (D-011)
- **Evidence:** plan:99 asserts the four constants are assigned in `src/superclaude/contracts/progress.py` only, and that no other module under `src/superclaude/` assigns those names; ten modules assign `SCHEMA_VERSION` (`observe/export.py:20`, `engine/cli.py:24`, `coord_watch/state.py:27`, `estimate/estimate_table.py:37` and six more). The orchestrator confirmed the list with a search for `^SCHEMA_VERSION`. The repair of D-011 of the first review introduced this check.
- **Classification:** drift
- **Classification rationale:** an acceptance check that cannot pass; found by the invariant probe and checked by the orchestrator (not debated by the advocates).
- **Default remediation:** Rename the progress constant (for example `PROGRESS_SCHEMA_VERSION`) in Tasks 2 and 5 and word the AST test for the four progress names only.

### Deviation D-007: Blocking (Decision): unknown worktree rows carry reasons that the closed `reason` enum does not contain, and `worktrees[]` has no reason field
- **Location:** plan:31 (Task 1); plan:84-86 (Task 4); plan:108 (Task 6); plan:123 and plan:131 (Task 7)
- **Mapped tasklist item:** Tasks 1, 4, 6 and 7
- **Spec section:** source.md:116 and :118 (3.2)
- **Evidence:** Tasks 4, 6 and 7 give unknown rows the reasons `unread`, `no-evidence` and the existing free unscanned text; source.md:118 closes `reason` to eleven package-level words and source.md:116 lists no `reason` among the `worktrees[]` fields, so Task 4's check that the document validates against the schema conflicts with them. The orchestrator read both spec lines.
- **Classification:** drift
- **Classification rationale:** a data-model gap across four tasks that the debate's advocates did not see; found by the invariant probe and checked by the orchestrator.
- **Default remediation:** Add a closed `reason` enum to `worktrees[]` in Task 1 (`unread`, `no-evidence`, `unscanned-budget`, `worktree-not-readable`, `git-filter-blocked`), map the unscanned texts to those words, and have Tasks 4, 6 and 7 use only them.

### Deviation D-008: Medium: unknown rows have no `worktreeKey` or `label`
- **Location:** plan:76 (Task 4)
- **Mapped tasklist item:** Task 4
- **Spec section:** source.md:87 and :201
- **Evidence:** `unknown_worktree(reason)` takes neither key nor label and a None entry carries no identity, so unread worktrees have no sort position in the display order (blocked, stage index, `worktreeKey`).
- **Classification:** drift
- **Classification rationale:** real but the obvious completion (pass them in) is right; both advocates graded Medium.
- **Default remediation:** Pass the key and label to `unknown_worktree` and build a None entry from the worktree path.

### Deviation D-009: Medium: the 30 second clock rule is placed where no clock exists, and the collector cache freezes a verdict
- **Location:** plan:189 and plan:196 (Task 11); `src/superclaude/cli/observe/sweepfile.py:268`; `src/superclaude/cli/observe/view.py:540-542`; `src/superclaude/cli/observe/collector.py:276-277`
- **Mapped tasklist item:** Task 11
- **Spec section:** merged-requirements.md:211
- **Evidence:** `parse_sweep(data, file_name)` has no clock; the observer's clock and the 1 s skew rule are in `build_view`; the collector returns the cached read while the file is unchanged, so a verdict computed at read time stays until the file is rewritten; which rule wins is unstated.
- **Classification:** drift
- **Classification rationale:** two clean placements exist; both advocates graded Medium (68 and 72 percent).
- **Default remediation:** Apply the rule in `build_view` next to the skew rule, state which rule wins, keep the last accepted object in the collector.

### Deviation D-010: Medium: Task 11 does not test a future `generatedAt` or the retained object's age
- **Location:** plan:189 and plan:196 (Task 11)
- **Mapped tasklist item:** Task 11
- **Spec section:** source.md:414 (Revision 1, D-012)
- **Evidence:** plan:189 names `generatedAt` in the rule, but the checks at plan:196 test only `observedAt` 31 and 29 seconds ahead and keeping the previous object; a reader that ignores `generatedAt` or resets the age on a rollback passes them.
- **Classification:** drift
- **Classification rationale:** the behaviour is in the task text; only the checks are thin; Medium by both advocates.
- **Default remediation:** Add the two checks.

### Deviation D-011: Medium: Task 3 returns `PackageFacts`, which is introduced in Task 4
- **Location:** plan:61-70 (Task 3); plan:74-76 (Task 4)
- **Mapped tasklist item:** Tasks 3 and 4
- **Spec section:** source.md:93-94
- **Evidence:** Task 3's `measure_package` must return the package result type of the spec; the plan adds that type in Task 4, which depends on Task 3; Task 3's checks assert counts and phases and can pass if the type is defined early.
- **Classification:** drift
- **Classification rationale:** an ordering gap with an obvious completion; Medium by both advocates.
- **Default remediation:** Define `PackageFacts` in Task 2 or at the start of Task 3.

### Deviation D-012: Medium: no task carries the live look at the screen on known fixture counts
- **Location:** source.md:312 (WP8); `src/superclaude/cli/observe/collector.py:250-260`; `src/superclaude/cli/observe/commands.py:179-185`
- **Mapped tasklist item:** Task 15
- **Spec section:** source.md:312
- **Evidence:** WP8 asks for a live look at the screen on a known fixture; a verification-only task is barred (`quality-gates.md:22`), so it can only be a bullet of Task 15; `observe --fixture` ignores `--sweep-dir` (`collector.py:250-260`), so the command the first advocate offered does not work; whether `observe --once` renders the band without an Orca runtime is unverified.
- **Classification:** drift
- **Classification rationale:** the need is real, a bullet can carry it without changing a named check; Medium by both advocates.
- **Default remediation:** Add one bullet to Task 15 that renders the band for a hand-built sweep folder through the `Collector(sweep_dir=...)` seam and saves the screen under `./artifacts/`.

### Deviation D-013: Medium: Task 4 omits the rule that project stage counts use the stage word
- **Location:** plan:76 (Task 4)
- **Mapped tasklist item:** Tasks 1 and 4
- **Spec section:** source.md:192
- **Evidence:** source.md:192 ends with "use the word, not the index"; Task 4 copies the rest of the line and Task 1 lists `stageCounts` without a key rule; no check tests it. The first advocate called it a Note, the second Medium; ruled Medium because the sentence is absent from the plan.
- **Classification:** drift
- **Classification rationale:** an omitted requirement sentence nothing named rests on.
- **Default remediation:** Add the sentence and one check to Task 4.

### Deviation D-014: Medium: `revision` is not recomputed after `fit_budget` changes the document
- **Location:** plan:76 (Task 4); plan:92 (Task 5)
- **Mapped tasklist item:** Tasks 4 and 5
- **Spec section:** source.md:200
- **Evidence:** `build_document` computes `revision` from the document; `fit_budget` then drops rows and changes sums; nothing says `revision` is recomputed, so a cut and an uncut document can carry the same `revision`; T34 passes either way. Found by the invariant probe.
- **Classification:** drift
- **Classification rationale:** a state gap with an obvious fix; probe finding, not debated.
- **Default remediation:** Say `revision` is recomputed after the fit and add one check.

### Deviation D-015: Medium: `generatedAt` is the sweep start time and can precede `observedAt`
- **Location:** plan:156 (Task 9); `src/superclaude/cli/sweep/commands.py:606-607, :661`; `src/superclaude/cli/sweep/probes.py:2185-2186`
- **Mapped tasklist item:** Task 9
- **Spec section:** merged-requirements.md:129
- **Evidence:** plan:156 sets `generatedAt` to the scan's `observed_at`, which is built before collection (`commands.py:606-607, :661`), while `observedAt` is the end of collection (`probes.py:2185-2186`); the requirements call `generatedAt` the publication time. Found by the invariant probe.
- **Classification:** drift
- **Classification rationale:** a contract-meaning gap; probe finding, not debated.
- **Default remediation:** Set `generatedAt` after collection or state that it is the sweep start.

### Deviation D-016: Medium: an optional `enrichment/` folder makes the spec run never reach 4 of 4, and stage precedence is undefined
- **Location:** plan:76, plan:123 and plan:173 (Tasks 4, 7 and 10); `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:57-58`
- **Mapped tasklist item:** Tasks 4, 7 and 10
- **Spec section:** source.md:166-169 (4.1)
- **Evidence:** the brainstorm protocol writes `enrichment/` only when applicable, so a spec run can stay below 4 of 4 and its worktree stays active; when a brainstorm and a plan are both bound Task 4 gives stage 1 and stage 2 without a precedence. Found by the invariant probe.
- **Classification:** drift
- **Classification rationale:** an edge case of the activity rule; probe finding, not debated.
- **Default remediation:** Say a missing optional enrichment counts as not applicable and give the precedence.

### Deviation D-017: Medium: when every row is dropped the project sums are 0 of 0 while active worktrees can be above 0
- **Location:** plan:234 and plan:240 (Task 14)
- **Mapped tasklist item:** Task 14
- **Spec section:** merged-requirements.md:250
- **Evidence:** Task 14 fills the bar from complete over total (a zero division at total 0) and its only zero rule covers no active worktree. Found by the invariant probe.
- **Classification:** drift
- **Classification rationale:** a boundary case that the first finding makes real; probe finding, not debated.
- **Default remediation:** Add a rule and a check for total 0 with active worktrees above 0.

### Deviation D-018: Medium: the `+k more` project row depends on a budget that is known only inside `_framed_ledger`
- **Location:** plan:247 (Task 15); `src/superclaude/cli/observe/render.py:1222`
- **Mapped tasklist item:** Task 15
- **Spec section:** source.md:243
- **Evidence:** Task 15 builds the band lines in `_compose` and hands them to `_framed_ledger`, but `k` depends on the row budget computed there from `capacity0` after the first pass. Found by the invariant probe.
- **Classification:** drift
- **Classification rationale:** an implementation-order gap; probe finding, not debated.
- **Default remediation:** Pass a builder for the project row, or compute the budget before `_compose` builds it.

### Deviation D-019: Note: Task 12 corrects comments about the ten minute sweep but not the help string that repeats it
- **Location:** plan:203 (Task 12); `src/superclaude/cli/observe/commands.py:530`
- **Mapped tasklist item:** Task 12
- **Spec section:** n/a
- **Evidence:** `commands.py:530` holds "is two intervals of the 10 minute sweep job"; Task 12's own search for `10 minute` finds it, so the obvious implementation catches it.
- **Classification:** drift
- **Classification rationale:** form; both advocates agreed on Note.
- **Default remediation:** Name the help string in Task 12.

### Deviation D-020: Note: Task 8's allow-list names brainstorm reads that Task 10 adds
- **Location:** plan:140, plan:171 and plan:180 (Tasks 8 and 10)
- **Mapped tasklist item:** Tasks 8 and 10
- **Spec section:** n/a
- **Evidence:** Task 10's check uses Task 8's wrapped-open test while declaring `Depends on: Task 7` only; numeric order makes it work.
- **Classification:** drift
- **Classification rationale:** form; both advocates agreed on Note.
- **Default remediation:** Add `Task 8` to Task 10's dependencies.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 126` = 0.00

## Recommendations

### Recommendation R-001: Repair the seven blocking findings on a copy of the plan
- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-230129/TASK-WF-designSpecR1-20261222-230129.md (copy only)
- **Change:** apply the default remediation of D-001 to D-007 (the repair notes of `adversarial/merged-output.md` carry the checks).
- **Verifier:** the re-review marks D-001 to D-007 resolved and finds no new blocking finding.
- **Linked deviation(s):** D-001, D-002, D-003, D-004, D-005, D-006, D-007
- **Priority:** P0

### Recommendation R-002: Settle the Medium findings in the one Medium pass
- **File:** the plan (copy only)
- **Change:** repair D-008 to D-018 once no blocking finding is open (the clock rule, the `PackageFacts` order, the live look as a Task 15 bullet, `revision`, `generatedAt`, the activity edge cases, the zero-total bar, the `+k more` row).
- **Verifier:** the final review shows no Medium finding of this list open.
- **Linked deviation(s):** D-008, D-009, D-010, D-011, D-012, D-013, D-014, D-015, D-016, D-017, D-018
- **Priority:** P1

