```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.73
citations_total: 79
citations_revalidated: 79
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the pre-execution review of the 16-task plan for issue 1099 (progress bars and compact KPIs in the terminal dashboard), checked against its source `source.md`, the design spec of the same issue. Two reviewers on different model classes read it, a debate merged their findings (23 of 25 points agreed, two advocates, one judge on a third class), and every citation was re-read.
What each answer does: No answer needed. The plan fails as written: the workflow repairs the blocking findings itself (seven blocking, more than six, so its routing rule regenerates the plan once) and reviews the result again.
Risks: as written, seven of the plan's own checks or steps cannot pass or are missing (a sweep test that pins the JSON keys, the second size-fit step, the whole-sweep timing, the unread-worktree path, the spec-run activity clause, the locator reads against the read allow-list, the untouched-task count), and the repairs of the first two touch two sentences of the plan that the review cannot yet vouch for, so a second review is needed.

## Inferred requirements (Pass 2)

The source has six parsed requirement ids (REQ-1099001 to REQ-1099006, all matched), so 32 more rows were inferred, each quote-pinned to its source line. Coverage over the union: 31 of 38 (0.8158); unmapped: INF-001, INF-013, INF-016, INF-024, INF-029, INF-030, INF-032 (five are artefacts of the single-task matching rule; INF-013 is a true gap and is D-002 here; INF-030, the final `make test` and `make lint` of WP8, is not a plan defect because `quality-gates.md:22` leaves final verification to the executor). All 32 quotes matched on re-read; nothing was dropped and no coverage figure changed.

| INF id | Verbatim quote (cut at 220 characters) | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | The size budget is enforced inside `to_json` too, on the whole serialized document | source.md:28 | MATCH; tasks: unmapped |
| INF-002 | `progress` is NOT added to `WATCH_CONSUMED_FIELDS`, so it never makes a tick non-quiet | source.md:29 | MATCH; tasks: Task 9 |
| INF-003 | A central PostgreSQL database (OD-1), a new per-task write (OD-2), a spec-record writer (OD-3), the host timer (OD-4), a watcher or an observer-side derivation (OD-5). | source.md:33 | MATCH; tasks: Task 16 |
| INF-004 | `cli/observe` never imports `cli/sweep` and the reverse; both import `contracts.progress` only. | source.md:70 | MATCH; tasks: Task 9 |
| INF-005 | No percent is stored. Unknown is JSON null plus a `reason` (a deliberate difference from the snapshot's string UNKNOWN). | source.md:120 | MATCH; tasks: Task 1 |
| INF-006 | No write, no process, no git call is added (the existing `git status` call per worktree already supplies `changed_paths`, `probes.py:1423`). | source.md:140 | MATCH; tasks: Task 6 |
| INF-007 | Folder presence never binds; `PackageRecord.active` is not the activity rule | source.md:163 | MATCH; tasks: Task 7 |
| INF-008 | A line that matches no pattern gives `ledger-nonconforming` with its line number and no counts; a cut last line gives `ledger-truncated`; unknown task ids and duplicate headings give `conflict`. | source.md:180 | MATCH; tasks: Task 3 |
| INF-009 | A worktree whose stage word is `plan`, `implement` or `debug` with no bound package gets index null, reason `package-unbound`. | source.md:192 | MATCH; tasks: Task 4 |
| INF-010 | Equal normalized facts across worktrees count once; differing facts exclude the package from sums with reason `conflict` and set coverage `partial`; never choose by newest time. | source.md:196 | MATCH; tasks: Task 4 |
| INF-011 | `revision` = first 16 hex characters of SHA-256 over the canonical JSON (sorted keys, no spaces) of the document without `generatedAt`, `observedAt` and `revision`; repeated sweeps over identical facts give the same v... | source.md:200 | MATCH; tasks: Task 4 |
| INF-012 | Order for display: blocked rows first, then stage index, then `worktreeKey`; never by ratio. | source.md:201 | MATCH; tasks: Task 4 |
| INF-013 | (2) if still over, shrink the existing `worktrees[].packages` lists of the sweep section (these are the 235-package lists the invariant probe measured); (3) never touch `rows[]` (session rows) and never truncate JSON ... | source.md:205 | MATCH; tasks: unmapped |
| INF-014 | otherwise `View.progress` is None and the screen is byte-identical to the release-1 surface (test T30 against `tests/observe/golden_release1_surface.json`) | source.md:235 | MATCH; tasks: Task 13 |
| INF-015 | Budget 0: no band and nothing else changes. Budget 1: project row only. | source.md:243 | MATCH; tasks: Task 15 |
| INF-016 | No new focus mode and no new key in v1; hidden rows are reachable only through the snapshot export (recorded follow-up). | source.md:244 | MATCH; tasks: unmapped |
| INF-017 | `find_sweep_dir` keeps `--sweep-dir` first, then the ancestors of the current folder, then the main checkout found from the worktree's `.git` pointer file with the 4096-byte cap (INV-011); it runs no process and no git | source.md:248 | MATCH; tasks: Task 12 |
| INF-018 | both published files carry an identical `progress` for identical facts; a changed ledger changes `progress` on a quiet tick and creates no new report pair | source.md:289 | MATCH; tasks: Task 9 |
| INF-019 | the screen stays on the same layout path it would take with no band; band rows never push ledger rows below `min(MIN_LEDGER_ROWS, ...)`; every band line is one line | source.md:292 | MATCH; tasks: Task 15 |
| INF-020 | bindings with the per-tick memo equal bindings without it on a 105-package fixture; a changed `source.md` (size or mtime) invalidates its entry | source.md:293 | MATCH; tasks: Task 7 |
| INF-021 | passes: schema version and bounds are defined once, in `contracts/progress.py`, and imported elsewhere | source.md:294 | MATCH; tasks: Task 5 |
| INF-022 | finds the main checkout's `.dev/sweeps`; parity test against `scope.project_scope` on the same fixture | source.md:295 | MATCH; tasks: Task 12 |
| INF-023 | Contract and producer: schema, `progress.py` (ledger parse, plan ids, measure, build, fit, validate, consume), pin test | source.md:305 | MATCH; tasks: Task 3 |
| INF-024 | Sweep reads: `WorktreeState.progress`, `read_progress_inputs`, bounded paired read, stage-file guard, locator and memo, brainstorm folder binding | source.md:306 | MATCH; tasks: unmapped |
| INF-025 | one measured sweep on this checkout stays inside the 90 s budget (measurement recorded, not assumed) | source.md:306 | MATCH; tasks: Task 9 |
| INF-026 | Sweep publish: `to_json` key, `fit_budget`, both publication paths | source.md:307 | MATCH; tasks: Task 9 |
| INF-027 | Observer data: `SweepRead.progress`, `parse_sweep`, `View.progress`, `build_view`, export, snapshot schema, sweep-file discovery | source.md:308 | MATCH; tasks: Task 13 |
| INF-028 | Rendering: glyph, band lines, two-pass budget on both paths, goldens | source.md:309 | MATCH; tasks: Task 15 |
| INF-029 | meanings of stage, done, unknown, KPIs, update timing and the contract are described; the sweep-timer dependency is stated | source.md:311 | MATCH; tasks: unmapped |
| INF-030 | `make test`, `make lint` pass; T15 empty diff; a live look at the screen on a known fixture matches the counts | source.md:312 | MATCH; tasks: unmapped |
| INF-031 | It does depend on a host cron line that exists outside this repository (OD-4); the plan must state that dependency and must not install or edit it. | source.md:347 | MATCH; tasks: Task 16 |
| INF-032 | the plan must keep WP1 first, state the OD-4 dependency, and carry the acceptance block of the issue (`criteria.md` append) unchanged | source.md:392 | MATCH; tasks: unmapped |

Postscript: no INF row was dropped.

## Verdict

FAIL as a plan to execute: 7 blocking, 5 medium, 2 note (finding_counts `{blocking: 7, label_high: 0, medium: 5, note: 2}`). Merge: `sc-adversarial-protocol` Mode A, base reviewer 1 (analyzer, sonnet class), convergence 0.92 (23 of 25 points; S-001 and the grade of D-010 stayed split), status partial because three HIGH invariant-probe items were resolved in the merge and not by a third round. Two findings of the second card were ruled invalid and dropped (a verification-only final task is barred by `quality-gates.md:22`; the acceptance block cannot be copied into the plan under `quality-gates.md:30`). Full rows with provenance: `adversarial/merged-output.md`; citation check: `artifacts/evidence-validation.md` (79 re-read, 1 dropped, which forces status partial: the claim that `source.md:104` names only the retry and halt forms is not supported by that line and was removed from this report and from `adversarial/adversarial/refactor-plan.md`; it was not load-bearing, because the Medium grade of D-010 rests on the wording of Task 2).

## Deviations

"Plan" is `.dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md`; "source.md" is `.dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md` (the byte-exact snapshot of the design spec). The finding ids below are the ids of this review; the grade at the start of each headline is the grade.

### Deviation D-001: Blocking (Decision): a new `progress` key breaks the sweep tests that pin the exact JSON keys
- **Location:** plan:153-158 (Task 9); `tests/sweep/test_cli_contract.py:1110-1132`; `tests/sweep/test_report.py:2036-2044`
- **Mapped tasklist item:** Task 9
- **Spec section:** n/a (no spec section names these tests)
- **Evidence:** plan:158 says the existing callers of `to_json` "pass unchanged"; `test_cli_contract.py:1115-1132` asserts the exact 15-key set and `len(payload) == 15` and a `GOLDEN_V1` map, and `test_report.py:2044` asserts `set(payload) == set(PRE_706_TOP) | {"ask_coverage"}`. The first test drives the real `collect`, where every worktree gets facts. No task names or edits these tests, and the repo's own earlier additive keys were added by editing the 15-key test (its comments on `asks`, `safety_net`, `ask_coverage`).
- **Classification:** drift
- **Classification rationale:** a check the plan promises cannot pass once the key exists; both advocates agreed (82 and 85 percent); the first card found it, the second card declined to count it.
- **Default remediation:** Task 9: add both test files to the edited files, extend the key set (15 to 16) and `GOLDEN_V1`, state that `progress` is present only when at least one worktree carries facts (so a result with no worktrees stays byte-equal), reword "pass unchanged" and the Constraints sentence about existing tests, and name the real sweep callers instead of "48" (that number counts the 48 files that contain any `to_json(`, most of them other classes).

### Deviation D-002: Blocking (Missing): no task builds the second size-fit step (shrink `worktrees[].packages`), and Task 9 forbids it
- **Location:** plan:90-95 (Task 5); plan:158-159 (Task 9)
- **Mapped tasklist item:** Tasks 5 and 9
- **Spec section:** source.md:203-205 (4.6 step 2)
- **Evidence:** source.md:205 says that when the document is still over budget the existing `worktrees[].packages` lists are shrunk; plan:90 (`fit_budget`) drops only worktree rows of the progress document and plan:158 says "only the new `progress` key differs". Both advocates measured the live sweep file: about 86 bytes per package entry and 235 entries per worktree, so 100 worktrees give about 2.0 MB of package lists against the 2 MiB cap (the check cannot pass for realistic entry sizes; a fixture with entries under about 57 bytes would pass).
- **Classification:** drift
- **Classification rationale:** a required step of the spec is built by no task and the plan's own sentence forbids it; both cards raised it, both advocates agreed (85 percent).
- **Default remediation:** Task 9 and Task 5: add step 2 inside `to_json` (shrink the package lists, keep the session rows and every other key, mark the cut), say where the byte budget constant lives, reword "only the new `progress` key differs"; check with a 100-worktree fixture at the real entry size.

### Deviation D-003: Blocking (Missing): the whole-sweep timing of the spec is replaced by a synthetic one-function timing with no pass line
- **Location:** plan:153-161 (Task 9)
- **Mapped tasklist item:** Task 9
- **Spec section:** source.md:306 (WP2 done when)
- **Evidence:** source.md:306 requires "one measured sweep on this checkout stays inside the 90 s budget (measurement recorded, not assumed)"; plan:153 times `read_progress_inputs` on a synthetic 29-worktree fixture and plan:161 records it "as a design check, not a guarantee".
- **Classification:** drift
- **Classification rationale:** a done-when condition of the spec is weakened to something that cannot fail; both cards raised it, agreed 85 percent. The repair must be an acceptance bullet of Task 9 with a number (the gate bars a verification-only task and a sweep writes outside `./artifacts/`).
- **Default remediation:** Task 9: add a bullet that one real sweep collect on this checkout is run after the change, wall time and `Budget.spent()` recorded in `./artifacts/t9-timing.md`, pass line under 90 s and no worktree marked unscanned by the budget.

### Deviation D-004: Blocking (Missing): a worktree that is not read (four early exits) keeps `progress` None and no task makes it an unknown row
- **Location:** plan:106-114 (Task 6); `src/superclaude/cli/sweep/probes.py:1402-1443`
- **Mapped tasklist item:** Tasks 6 and 9
- **Spec section:** source.md:163-169 (4.1)
- **Evidence:** plan:106 puts the new call "right after `_worktree_state` has the status (line 1429)"; `probes.py:1411`, `:1416`, `:1421` and `:1427` return through `_failed_worktree` before that line, so `progress` stays None; plan:114 requires an unread worktree to come back with `active` null and coverage partial, and no task says where the unknown row for a None progress is made. The first card's claim that Task 6 "cannot pass alone" was withdrawn in the debate (`_package_active` exists at `probes.py:1315-1319`); only this half stands. Grade is borderline (55 percent from both advocates).
- **Classification:** drift
- **Classification rationale:** the plan's insertion point skips the paths its own check needs; without a rule an unread worktree can drop out of the discovered and unknown counts.
- **Default remediation:** Task 6 or Task 4: say `_failed_worktree` attaches facts with `active` null and a reason, or that `build_document` turns None into an unknown worktree; the budget-spent exit must not start the new reads; check that such a worktree appears as unknown and in `unknownWorktrees`.

### Deviation D-005: Blocking (Missing): the spec's "bound spec run" activity clause is in no task, so a brainstorm-only worktree is not active
- **Location:** plan:121 (Task 7); plan:170-176 (Task 10)
- **Mapped tasklist item:** Tasks 7 and 10
- **Spec section:** source.md:166-169 (4.1 step 5)
- **Evidence:** source.md:167 contains "or a bound spec run whose four milestones are not all present"; plan:121 says a worktree is active when it has a bound package that is not finished, and Task 10 adds no activity clause, so the stage-1-of-3 worktree of REQ-1099002 is excluded from the active count and the project sums. Both advocates confirmed it (80 and 82 percent); the second card never raised it.
- **Classification:** drift
- **Classification rationale:** a required behaviour of the spec is absent from every task.
- **Default remediation:** Task 7 and Task 10: add the clause, define the worktree with no evidence and the one with a finished spec run; check that a brainstorm-only worktree is active and shows stage 1 of 3.

### Deviation D-006: Blocking (Decision): Task 7's locator needs reads that Task 8's allow-list test forbids
- **Location:** plan:121 (Task 7); plan:137-143 (Task 8)
- **Mapped tasklist item:** Tasks 7 and 8
- **Spec section:** source.md:138-140 (3.3 item 4)
- **Evidence:** source.md:138 has the locator read the first five lines of `source.md` and the contract status of every to-do package; plan:137 allows reads of `source.md` and `return-contract.yaml` only "of a bound package" and plan:143's wrapped-`open` test fails any other path, so correct locator code fails the planned test. Found by the second card, confirmed by both advocates (66 and 75 percent).
- **Classification:** drift
- **Classification rationale:** a check the plan runs cannot pass with correct code.
- **Default remediation:** Task 8: list the locator's bounded reads (first five lines of `source.md`, the contract status of every to-do package, regular file only, no follow) in the allow-list.

### Deviation D-007: Blocking (Decision): Task 2's parser check expects an untouched task to count as open, but a ledger-only parser cannot see it
- **Location:** plan:45-50 (Task 2); plan:60 (Task 3)
- **Mapped tasklist item:** Tasks 2 and 3
- **Spec section:** source.md:185-187 (4.3)
- **Evidence:** plan:45 gives `parse_ledger(text) -> LedgerFacts` (ledger text only) and plan:50 expects four tasks (two complete, one blocked, one untouched) to give "open 2"; an untouched task has no ledger record and plan task ids come from plan headings, which Task 3 (plan:60) adds. Found by the second card, confirmed by both advocates (78 and 80 percent).
- **Classification:** drift
- **Classification rationale:** an acceptance check that cannot pass as declared.
- **Default remediation:** Task 2: take the untouched task out of the parser check (or add the plan text as an input) and keep "open 2" in Task 3.

### Deviation D-008: Medium: Task 2 says stdlib only, spec 3.1 says no I/O, Task 5 reads a schema file with `jsonschema`
- **Location:** plan:45, plan:90; source.md:76
- **Mapped tasklist item:** Tasks 2 and 5
- **Spec section:** source.md:76 (3.1)
- **Evidence:** plan:45 "imports only the standard library"; plan:90 `validate_document` "applies the schema file ... with the installed `jsonschema` package"; source.md:76 heads 3.1 "new, pure, no I/O, no process, no git". `jsonschema` is a runtime dependency (`pyproject.toml`) and no named check fails.
- **Classification:** drift
- **Classification rationale:** the plan contradicts itself; the first card graded it MINOR, the second blocking, both advocates settled on Medium.
- **Default remediation:** Make Task 2's import sentence say what `progress.py` may import, or move `validate_document` to a module that may read the schema file.

### Deviation D-009: Medium: Task 15 says the render test "registers" `_framed_ledger`; it is an allow-list guard that `view.progress` would fail
- **Location:** plan:243 (Task 15); `tests/observe/test_render.py:2421-2447`; plan:222
- **Mapped tasklist item:** Tasks 13 and 15
- **Spec section:** n/a
- **Evidence:** `test_render.py:2421` is `test_the_ledger_panes_are_built_from_the_allowed_fields_only`: it collects every `view.<name>` read inside `_framed_ledger` and asserts the set is inside a 15-name list; reading `view.progress` there fails it; plan:222 promises no edit to an existing assertion.
- **Classification:** drift
- **Classification rationale:** passable by one explicit allow-list edit or by passing the band in as an argument, so nothing named fails; both advocates agreed on Medium.
- **Default remediation:** Task 15: pass the band lines into `_framed_ledger` from `_compose`, or approve one edit of the allow-list (`test_render.py:2428-2444`) in the acceptance bullet; keep the words `owner`, `requester`, `mapped`, `SIGNALS`, `affected` out of the function.

### Deviation D-010: Medium: Task 2's pin test reaches 2 of the 9 ledger forms, and its pattern count is wrong
- **Location:** plan:45-53 (Task 2); `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:92-104`
- **Mapped tasklist item:** Task 2
- **Spec section:** source.md:104
- **Evidence:** ledger.md has two `ledger-grammar-block` markers (lines 92 and 100) and only the retry and halt regexes sit behind them; plan:45 says "six compiled patterns" and lists seven names; plan:53 "fails when one pattern ... drifts"; the header and ARCHIVE forms (source.md:176) are not listed. `archive_workspace.py:44-67` holds nine forms.
- **Classification:** drift
- **Classification rationale:** the spec's own pin test also reads only the `ledger-grammar-block` fenced text (source.md:104), so the check is an overclaim in wording, not a check that cannot pass. Ruling: Medium; the first card's advocate argued Blocking (dissent recorded in `adversarial/adversarial/refactor-plan.md`).
- **Default remediation:** Task 2: list all nine forms, say which the pin test reaches, fix "six patterns".

### Deviation D-011: Medium: Task 5 says the lint passes "because" the constants are defined once, but the lint cannot see that
- **Location:** plan:97 (Task 5); `Makefile:519-523`
- **Mapped tasklist item:** Task 5
- **Spec section:** source.md:294 (T38)
- **Evidence:** Makefile Check 11 runs `--check-contracts src/superclaude/contracts/__init__.py --scan-paths src/superclaude/cli/`, so it cannot see a second definition of the schema version or the bounds in another module; the lint run itself still passes.
- **Classification:** drift
- **Classification rationale:** the reason is unsupported, the named check is unaffected; both advocates agreed on Medium.
- **Default remediation:** Task 5: keep the lint run and add a test that the constants are assigned in one module only.

### Deviation D-012: Medium: two reader rules of the requirements file are in no task
- **Location:** `.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md:211`; plan:186-193 (Task 11); plan:214-222 (Task 13)
- **Mapped tasklist item:** Tasks 11 and 13
- **Spec section:** merged-requirements.md:211
- **Evidence:** merged-requirements.md:211 holds "an older `observedAt` than the last accepted one is not shown as newer" and "a clock more than 30 s ahead is an error"; neither appears in the plan or in `source.md` (searched by both advocates), and no acceptance item REQ-1099001 to 006 names them.
- **Classification:** drift
- **Classification rationale:** an inherited spec gap, not a plan-only defect; Medium by both advocates (58 percent each).
- **Default remediation:** Define the two rules in the spec, or add one check for each to Task 11 and Task 13.

### Deviation D-013: Note: Task 7's per-collect memo has no parameter to carry it
- **Location:** plan:121 (Task 7); `src/superclaude/cli/sweep/probes.py:1402-1436`
- **Mapped tasklist item:** Task 7
- **Spec section:** n/a
- **Evidence:** `_read_worktree(path, budget)` has no memo parameter and no task adds one; an optional parameter or a field of `Budget` would do.
- **Classification:** drift
- **Classification rationale:** form; both advocates agreed on Note.
- **Default remediation:** Name the carrier in Task 7.

### Deviation D-014: Note: probe observations that no advocate confirmed
- **Location:** plan:153, plan:214, source.md:200-205
- **Mapped tasklist item:** Tasks 9 and 13
- **Spec section:** source.md:200-205
- **Evidence:** UNCONFIRMED (invariant probe only): no source is named for `projectKey`, `worktreeKey`, `discovered`, `unreadable` in Task 9; the 1.75 MiB budget has no home among the spec's constants; `revision` (source.md:200) is not recomputed after `fit_budget`; Task 13 says the snapshot holds "the same document unchanged" while the view keeps a sanitized band. Also unconfirmed: the two spec-run worktrees (no evidence, finished run) fit no activity bucket.
- **Classification:** drift
- **Classification rationale:** kept as a Note so that an unconfirmed observation does not drive a repair pass.
- **Default remediation:** Read each of the four points against the spec before the next review.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 79` = 0.00

## Recommendations

### Recommendation R-001: Repair the seven blocking findings on a copy of the plan
- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md (copy only)
- **Change:** apply the default remediation of D-001 to D-007 (the repair notes of `adversarial/merged-output.md` carry the checks); the first two touch Task 9's sentence "only the new `progress` key differs" and the Constraints sentence about existing tests, so the repaired plan needs a second review.
- **Verifier:** the re-review marks D-001 to D-007 resolved and finds no new blocking finding.
- **Linked deviation(s):** D-001, D-002, D-003, D-004, D-005, D-006, D-007
- **Priority:** P0

### Recommendation R-002: Settle the two reader rules and the Medium wording defects
- **File:** .dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md and the plan (copy only)
- **Change:** define the older-observation and the 30 s clock rules where the spec can carry them, or add a check for each to Tasks 11 and 13 (D-012); fix the Medium wording defects D-008, D-009, D-010, D-011 in the one Medium pass.
- **Verifier:** the final review shows no Medium finding of this list open.
- **Linked deviation(s):** D-008, D-009, D-010, D-011, D-012
- **Priority:** P1

