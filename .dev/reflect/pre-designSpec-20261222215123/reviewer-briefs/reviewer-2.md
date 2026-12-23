## T1 card excerpt

Spec: .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md
Tasklist: .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md

verdict: "Plan covers all 6 acceptance ids and work packages WP1-WP7 in a sound order that respects the owner gates, but it needs edits before /sc:implement: 1 HIGH (an existing sweep golden test breaks) and 7 MEDIUM findings (size-fit step 2, a render guard test, pin-test scope, the WP2 timing and WP8 checks weakened or missing, Task 6/7 coupling, Task 8 ordering)."
best_practice_grade: 3
coverage_summary: {parsed_count: 6, inferred_count: 32, coverage_pct: 1.0, coverage_pct_union: 0.8158, coverage_degraded: parsed-sparse, coverage_undefined: false, S_scope: 16, S_domains: 4, S_dev_density: 0.1842}
finding_counts: {HIGH: 1, MEDIUM: 7, LOW: 6}

  - id: F-02
    severity: MEDIUM
    kind: Grounded
    claim: "Spec 4.6 has a second fit step, shrinking the existing worktrees[].packages lists of the sweep section, but no task implements it. Task 5's fit_budget(doc, rest_bytes, limit) receives only the progress document, so it can drop progress rows but cannot shrink the rest of the scan; Task 9's AC (100 worktrees with about 235 packages each under the 2 MiB reader cap) cannot be met by dropping progress rows alone, because the spec itself puts the 29-worktree worktrees key at 643,316 bytes (about 22 KB per worktree, so about 2.2 MB for 100; spec figure, not re-measured by me)."
    citation:
      - "source.md:205 (step 2 and the 643,316 byte figure)"
      - "source.md:99 (fit_budget signature)"
      - "TASK-WF-designSpec-20261222-214430.md:90 (Task 5 fit_budget drops only worktree rows)"
      - "TASK-WF-designSpec-20261222-214430.md:159 (Task 9 AC, 100 worktrees x 235 packages)"
      - "src/superclaude/cli/observe/sweepfile.py:26 (SWEEP_FILE_MAX_BYTES = 2 MiB)"
    recommended_change: "Task 9: add step 2 inside to_json (shrink or cap the packages lists of the worktrees block, keep the session rows and every other key) with the rule stated, and say which existing consumers read worktrees[].packages (test_cli_contract.py:1006 pins its element shape). AC: the 100-worktree fixture is under SWEEP_FILE_MAX_BYTES with progress rows still present for the first worktrees. Task 5: keep fit_budget for step 1 and name the split."
  - id: F-03

  - id: F-05
    severity: MEDIUM
    kind: Grounded
    claim: "Task 6 and Task 7 are coupled in a way the ACs hide. (a) Task 6's conflict and budget ACs need a bound package, but binding is first written in Task 7. (b) Every unread-worktree path goes through _failed_worktree, which builds the state with _worktree_state(path, None, packages) before read_progress_inputs would run, so `progress` stays None there; Task 6 AC says such a worktree 'comes back with active null and coverage partial' and Task 9 builds the document from result.worktrees[*].progress, but no task says where the unknown row for a None progress is made."
    citation:
      - "src/superclaude/cli/sweep/probes.py:1411,1416,1421,1427 and :1439-1443 (_failed_worktree)"
      - "src/superclaude/cli/sweep/probes.py:1429 (the one place status is read)"
      - "TASK-WF-designSpec-20261222-214430.md:106,113,114 (Task 6 body and ACs) and :121 (binding written in Task 7)"
      - "TASK-WF-designSpec-20261222-214430.md:153 (Task 9 builds from result.worktrees[*].progress)"
    recommended_change: "Task 6: have _failed_worktree attach a WorktreeFacts with active null and a reason, or say in Task 4 that build_document turns progress None into an unknown worktree; move the binding by _package_active into Task 6 (locator and memo stay in Task 7) so each AC can pass on its own. AC: a worktree built by _failed_worktree appears in the document as unknown and in unknownWorktrees."
  - id: F-06
    severity: MEDIUM
    kind: Grounded
    claim: "The spec's done-when for WP2 is one measured sweep on this checkout inside the 90 s budget, 'measurement recorded, not assumed'. The plan replaces it with a timing of read_progress_inputs alone over a synthetic 29-worktree fixture, recorded 'as a design check, not a guarantee', with no pass line, and no other task measures the whole sweep."
    citation:
      - "source.md:306 (WP2 done-when) and :386 (run time on 29 worktrees not measured)"
      - "TASK-WF-designSpec-20261222-214430.md:153 and :161 (Task 9 timing, synthetic, no threshold)"
      - "src/superclaude/cli/sweep/probes.py:196 (Budget total_s = 90.0)"
    recommended_change: "Task 7 or Task 9: AC that a real sweep collect on this checkout (all its worktrees) is run once after the change, its wall time and Budget.spent() result recorded in ./artifacts/t9-timing.md, with a stated limit (under 90 s, and no worktree marked unscanned by the budget)."

  - id: F-08
    severity: MEDIUM
    kind: Grounded
    claim: "WP8 (make test and make lint pass, T15 empty diff, a live look at the screen on a known fixture matches the counts) is not carried by any task. T15 is covered (Tasks 8 and 16). `make test` and `make lint` appear nowhere in the plan (only `make lint-architecture` in Task 5), and nothing checks a rendered band against a known fixture beyond cell-for-cell goldens."
    citation:
      - "source.md:312 (WP8 done-when)"
      - "TASK-WF-designSpec-20261222-214430.md:97 (only make target named) and :263-267 (Task 16 ACs)"
    recommended_change: "Fold WP8 into the last task rather than adding a verification-only task: Task 16 AC 'make test and make lint pass', and an AC that a recorded run of the observer over a fixture sweep file with a known ledger shows the expected counts (command and expected text in the AC)."
  - id: F-09
    severity: MEDIUM
    kind: Grounded
    claim: "Task 8 is a test-only task placed before the code it guards: its allow-list covers 'names inside one brainstorm folder', which Task 10 creates later, and Task 10's AC relies on 'the wrapped-open test of Task 8' while Task 10 depends only on Task 7. A test-only task also breaks the no-verification-only-task practice, and the spec keeps these tests inside WP2 (T16, T17)."
    citation:
      - "TASK-WF-designSpec-20261222-214430.md:135-137 (Task 8 depends on Task 7, brainstorm names in the allow-list)"
      - "TASK-WF-designSpec-20261222-214430.md:166-168 and :177 (Task 10 depends on Task 7; AC uses Task 8's test)"
      - "source.md:306 (T16 and T17 belong to WP2)"
    recommended_change: "Fold Task 8's ACs into Tasks 6 and 7 (the read allow-list and no-write tests ship with the reads) and move the brainstorm part into Task 10; if Task 8 stays, add `Depends on: Task 8` to Task 10 and make Task 8 name the brainstorm reads as 'added by Task 10'."

  - id: F-13
    severity: LOW
    kind: Grounded
    claim: "Task 14 makes the mock-ups, column widths, state words and KPI labels in .dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md sections 5 and 6 the contract for cell-for-cell goldens, but that folder is untracked in this worktree (git status shows it as ??), and the project rule stages .dev/tasks, not .dev/brainstorms."
    citation:
      - ".dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md:222 and :263 (section 5 and section 6 headings)"
      - "TASK-WF-designSpec-20261222-214430.md:230 and :235"
    recommended_change: "Task 14: first step copies the three mock-ups and the label table into the golden files under tests/observe/ (tracked), so the tests never depend on the brainstorm folder."

gap_list:
  spec_requirements_not_covered:
    - {row: INF-013, spec: "source.md:205", what: "fit step 2, shrink worktrees[].packages of the sweep section", finding: F-02}
    - {row: INF-030, spec: "source.md:312", what: "WP8: make test, make lint, a live look at the screen on a known fixture", finding: F-08}
  spec_requirements_weakened:
    - {row: INF-025, spec: "source.md:306", what: "one measured sweep on this checkout within 90 s replaced by a synthetic timing of one function with no limit", finding: F-06}
  tasks_that_contradict_existing_code_or_spec:
    - {task: Task 9, what: "'existing callers pass unchanged' vs the exact-key pins in tests/sweep/test_cli_contract.py:1110-1143", finding: F-01}
    - {task: Task 15, what: "no edit to an existing assertion vs the field allow-list at tests/observe/test_render.py:2428-2444", finding: F-03}
    - {task: "Task 2 vs Task 5", what: "stdlib-only pure module vs jsonschema validation inside it", finding: F-10}
  risky_ordering:
    - {tasks: "Task 6 / Task 7", what: "Task 6 ACs need the binding that Task 7 writes", finding: F-05}
    - {tasks: "Task 8 / Task 10", what: "Task 8 guards reads that Task 10 adds; Task 10 does not depend on Task 8", finding: F-09}
  hidden_assumptions:
    - "progress None on unread worktrees becomes an unknown row (F-05)"
    - "the per-collect memo reaches _read_worktree without a signature change (F-11)"
    - "mock-ups live in an untracked brainstorm folder (F-13)"
    - "inspector focus is unaffected by band lines in head (F-12)"
    - "the host cron line exists (OD-4): stated in tasklist:21 and Task 16, not checkable by any task"
  spec_internal_issues:
    - "duplicate plan headings: conflict (source.md:180) vs unknown (source.md:185), F-14"
    - "spec section 8 file map omits tests/sweep/test_cli_contract.py (F-01)"
  rule_artefact_misses_not_gaps: [INF-001, INF-016, INF-024, INF-029, INF-032]   # the single-task containment rule cannot see content spread over several tasks or kept in the Constraints section

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.
Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-22T21:46:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1099 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1099

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:1-14

`````markdown
---
title: "Issue 1099 progress bars and KPIs: architecture design specification"
issue: 1099
type: architecture
format: spec
input: .dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md
status: draft design (no code written; owner decisions OD-1 to OD-13 open)
created: 2026-12-22
---

# Issue 1099 progress bars and KPIs: architecture design

Grounding: index_state: fresh (codegraph_status at 2026-12-22T21:36:39Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-1099, 0 added / 0 modified / 0 removed; only `codegraph_search`, `codegraph_node`, `codegraph_callers` and `codegraph_impact` were used, each result confirmed by a Read of the cited range before it is quoted here). Degraded tokens: none. Everything named `file:line` below was read in this run; anything else is marked UNVERIFIED.

`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:15-34

`````markdown
## 1. Design intent, inputs and decisions taken

**Input.** `merged-requirements.md` (the requirements source of truth; sections 1 to 12, OD-1 to OD-13). This document says how to build it. Where the two differ, the requirements win until the owner answers an OD, and the difference is listed in section 12.

**What is designed.** Derive per-worktree and project task progress at sweep time from files that already exist, publish it as one versioned `progress` object inside the sweep file the observer already reads, and draw it as a band in the observer. Nothing new runs, nothing new is written by `/sc:implement`, and no database is used.

**Decisions this design takes (each follows the stated default of the requirements; each owner decision keeps its own answer lines in section 11).**

| Id | Decision | Why |
|---|---|---|
| D-1 | Pure producer in `src/superclaude/contracts/progress.py`; all file reads stay in `sweep/probes.py` | `contracts/` holds only `__init__.py` today (Read: `contracts/__init__.py:1-30`), so the producer is neutral ground that both `cli/sweep` and `cli/observe` may import without importing each other |
| D-2 | `WorktreeState` gains one trailing defaulted field `progress` | the binding evidence (`changed_paths`) is computed in `_worktree_state` and is not carried to the JSON (`models.py:339-356`, `probes.py:1270-1312`, `report.py:1119-1142`) |
| D-3 | The `progress` key is built inside `report.to_json`, so the full publication and the quiet publication both carry it | `module.output` calls `to_json` once per tick and either `quiet_step` or `output_step` publishes that scan (`module.py:315-343`, `module.py:217-234`) |
| D-4 | The size budget is enforced inside `to_json` too, on the whole serialized document | the writer has no size check (`sweep/commands.py:400-414` publishes whatever text it gets) and the reader drops the whole file over 2 MiB (`sweepfile.py:26,191`) |
| D-5 | `progress` is NOT added to `WATCH_CONSUMED_FIELDS`, so it never makes a tick non-quiet | `contract.py:50-73`; freshness does not need the fingerprint (D-3) |
| D-6 | The observer reads `progress` in `parse_sweep` and keeps it on `SweepRead`; a bad progress object disables progress only | `parse_sweep` already keeps only the fields it names and never raises (`sweepfile.py:268-314`) |
| D-7 | Band lines are built in `build_view` as data and clipped and budgeted in `render.py`, on both layout paths | the budget depends on `policy.height`, which only the renderer has (`render.py:1222-1224`, `render.py:1151-1154`) |

**Out of scope here (owner gates, unchanged).** A central PostgreSQL database (OD-1), a new per-task write (OD-2), a spec-record writer (OD-3), the host timer (OD-4), a watcher or an observer-side derivation (OD-5). The design neither needs nor prepares any of them except the adapter seam in section 3.1.

`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:35-71

`````markdown
## 2. Architecture overview

```
 /sc:implement (unchanged)                       host cron: superclaude engine tick (not installed by any command; OD-4)
   appends  T<id>: start / complete / ...                  |
   to <pkg>/progress.md                                    v every 300 s (module.py:410-411, timeout 100 s)
        |                                       +-------------------------------+
        |  files on disk                         |  sweep module (cli/sweep)     |
        |  .dev/tasks/to-do/<id>/{<id>.md,       |  gather -> probes.collect     |
        |   source.md, return-contract.yaml,     |    read_worktree (git status, |
        +-- progress.md}  .dev/issues/<N>/stage  |    changed_paths)             |
        +-- .dev/brainstorms/<dir>/ (milestones) |    + read_progress_inputs  NEW|
                                                 |  process -> classify          |
   contracts/progress.py  (pure, NEW)  <---------|  output  -> to_json NEW key   |
     parse_ledger / measure_package /             |    progress = build_document  |
     build_document / fit_budget                  |    + fit_budget               |
                                                 |  quiet_step | output_step     |
                                                 +---------------+---------------+
                                                                 | latest.json (existing in-place writer, flock)
                                                                 v
                                                 +-------------------------------+
                                                 |  observer (cli/observe)       |
                                                 |  collector._read_sweep (cache)|
                                                 |  sweepfile.parse_sweep   EDIT |
                                                 |    -> SweepRead.progress      |
                                                 |  view.build_view         EDIT |
                                                 |    -> View.progress           |
                                                 |  render: OBSERVATION pane /   |
                                                 |    plain head            EDIT |
                                                 |  export: snapshot.progress    |
                                                 +-------------------------------+
```

**Layers.** (1) Evidence: files on disk. (2) Facts: pure functions that turn text into counts and states, no I/O. (3) Document: one versioned JSON object, deduplicated and size-fitted. (4) Transport: the existing sweep file. (5) View: tolerant parse, band data, terminal rendering.

**Coupling rule.** `cli/observe` never imports `cli/sweep` and the reverse; both import `contracts.progress` only. The producer imports nothing from `cli/`, from `skills/` or from the observer (test T16). The skill scripts `archive_workspace.py` and `unattended_report.py` are not imported; the producer re-implements the six ledger patterns and a pin test (T3) compares them with the grammar block of `refs/ledger.md` (`ledger.md:38,57,71` show three of the patterns; the block starts at `ledger.md:92`).

`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:72-155

`````markdown
## 3. Components and interfaces

Signatures are design targets, not code. Types use the repository's current style (frozen dataclasses, `from __future__ import annotations`, pure functions that never raise on bad input).

### 3.1 `src/superclaude/contracts/progress.py` (new, pure, no I/O, no process, no git)

```
SCHEMA_VERSION = 1                      # the only place the integer is defined
LEDGER_BOUND_BYTES = 2 * 1024 * 1024    # per input; over it -> unknown, reason ledger-over-bound
STAGE_FILE_BOUND_BYTES = 256

@dataclass(frozen=True) TaskCounts:  total, complete, open, blocked, ruled, retrying, unstarted   # ints
@dataclass(frozen=True) PackageFacts: package_key, plan_revision, source_revision, input_revision,
                        stage_index: int|None, phase: str, state: str, reason: str|None,
                        tasks: TaskCounts|None, spec: tuple[int,int]|None
@dataclass(frozen=True) WorktreeFacts: worktree_key, label, active: bool|None, stage_word: str|None,
                        stage_index: int|None, basis: str, retries: int, last_change_at: str|None,
                        steps: tuple[tuple[str,str],...], packages: tuple[PackageFacts,...], main_checkout: bool

parse_ledger(text: str) -> LedgerFacts
plan_task_ids(plan_text: str) -> tuple[tuple[str,...], str|None]      # (ids, reason); managed plans only
measure_package(*, package_key, plan_text, plan_sha, source_sha, ledger_text: str|None,
                ledger_failed: str|None) -> PackageFacts
spec_milestones(present: Mapping[str, bool]) -> tuple[int, int]|None   # 4 brainstorm milestones, v1 only
stage_for(word: str|None, packages, spec) -> tuple[int|None, str|None]  # (index, reason)
build_document(worktrees, *, producer, project_key, observed_at, generated_at,
               discovered: int, unreadable: int) -> dict
fit_budget(doc: dict, rest_bytes: int, limit: int) -> dict
validate_document(doc: object) -> list[str]            # strict, producer and tests
parse_consumer(raw: object) -> ConsumedProgress        # tolerant, never raises, strings sanitized by the caller
```

- **Ledger patterns.** Six compiled patterns re-implemented from `refs/ledger.md` (start `:38`, verdict `:57`, Ruling `:71`, retry and halt in the block that starts at `:92`, `PLAN:` pin and `FINAL:`). A pin test (T3) reads the `ledger-grammar-block` fenced text from the skill file in the test, never at run time.
- **Task ids** come from `_TASK_HEADING` (`archive_workspace.py:68-70`: `^#{2,6}\s+(?:Task\s+|T)([0-9][0-9A-Za-z.-]*?)(?::|\s|$)`, multi-line). The ledger writes ids without the `T` for task records and the archive helper prefixes `T` to the plan ids (`archive_workspace.py:336,359-363`); `plan_task_ids` returns ids without the prefix so the two sets compare directly (design rule; test T1 and T31).
- **Adapter seam.** `stage_for` and `measure_package` are the only two places that know a source. A future source (database, another spec route) adds a function that returns the same `PackageFacts` or `spec` pair; no schema change (requirements section 4, "Adapter seam").

### 3.2 `src/superclaude/contracts/progress.schema.json` (new)

JSON Schema, header text "PROPOSED, not an Orca contract" (same words as `snapshot.schema.json:3` per the requirements). Producer objects are closed (`additionalProperties: false`); `schemaVersion` is `{"const": 1}`; closed enums `state`, `phase`, `stage.index`. A consumer validates only the fields it knows (`parse_consumer`). The field list and the example are in `merged-requirements.md` section 4 and are copied here unchanged so this document stands alone:

| Level | Fields |
|---|---|
| root | `schemaVersion`, `producer {name, version}`, `projectKey`, `revision`, `generatedAt`, `observedAt`, `coverage` (`complete`/`partial`) |
| `project` | `activeWorktrees`, `unknownWorktrees`, `omittedWorktrees`, `finishedOrIdleWorktrees`, `tasks {total, complete, open, blocked, ruled}`, `stageCounts` |
| `worktrees[]` | `worktreeKey`, `label`, `active` (bool or null), `stage {word, index, of}`, `basis`, `signals {retries, lastChangeAt}`, `steps[] {name, state}`, `packages[]` |
| `packages[]` | `packageKey`, `planRevision`, `sourceRevision`, `inputRevision`, `stage {index, of}`, `phase`, `state`, `reason`, `tasks {total, complete, open, blocked, ruled, retrying, unstarted}` or null, `spec {completed, total}` or null |
| enums | `state`: ok, unknown, conflict, error. `phase`: not-started, running, blocked, awaiting-final, complete, archived. `reason`: plan-changed, source-changed, ledger-over-bound, ledger-truncated, ledger-nonconforming, orphan-complete, package-unbound, stage-unreadable, duplicate-task-id, unknown-task-id, unsupported-plan |

No percent is stored. Unknown is JSON null plus a `reason` (a deliberate difference from the snapshot's string UNKNOWN). The document is camelCase; the sweep envelope around it stays snake_case.

### 3.3 Sweep side (`src/superclaude/cli/sweep/`)

| File | Change | Grounding |
|---|---|---|
| `models.py` | `WorktreeState` gets a trailing field `progress: WorktreeFacts \| None = None` (a default keeps every existing constructor call valid) | `models.py:339-356` |
| `probes.py` | new `read_progress_inputs(path, packages, changed, branch, budget) -> WorktreeFacts \| None`, called by `_read_worktree` right after `_worktree_state` has the status (`probes.py:1429`); it reuses `_inside`, `_check_inside`, `_stable` and the `Budget` object (`probes.py:775-807`) and the binding predicate `_package_active` (`probes.py:1315-1319`) | `probes.py:1402-1436` |
| `report.py` | `to_json` builds `doc = build_document(...)` from `result.worktrees[*].progress`, then `fit_budget`, and adds the key `progress` beside `worktrees` | `report.py:1063`, worktrees block `:1119-1142` |
| `module.py` | no change to `output_step` and `quiet_step`; both publish what `to_json` returns, so the key rides both | `module.py:99-142,217-234,315-343` |
| `contract.py` | no change: `progress` stays out of `WATCH_CONSUMED_FIELDS` and of the quiet fingerprint | `contract.py:50-73` |
| `commands.py` | no change to the writer (hard-link create, then in-place rewrite under `flock` with a backup) | `commands.py:299-351,400-414` |

**What `read_progress_inputs` reads (all bounded, all inside the worktree root, all read-only):**

1. For each package folder `P` under `.dev/tasks/to-do/` that is bound (below): `P/<id>.md` (plan), `P/source.md`, `P/return-contract.yaml` (managed check), `P/progress.md` (ledger); hashes are SHA-256 of the bytes read (the archive helper pins `plan_sha, source_sha`, `archive_workspace.py:335,349`). Each file is read at most `LEDGER_BOUND_BYTES`. The set is read as a pair with one retry, then `conflict` (extends `_stable`, `probes.py:793-807`, from one path to a set of paths).
2. `.dev/issues/<N>/stage.md`, else `stage.done`, where `<N>` is the `issue-<N>` part of the worktree's branch name (`WorktreeState.branch`, `models.py:355`): opened with `O_NOFOLLOW | O_NONBLOCK`, only if `S_ISREG`, inside the root, at most 256 bytes, first line must match `^stage: [a-z][a-z-]{0,31}$`, else the word is null with reason `stage-unreadable`.
3. For the spec measure only: the names in the one brainstorm folder bound to this worktree (below), plus one regular-file check inside its `enrichment/` folder. Names only; no brainstorm file content is read.
4. The tasklist locator for issue `<N>`: the first five lines of `P/source.md` for each to-do package, looking for `# Summary: #<N> ` and skipping a package whose `return-contract.yaml` says `status: failed` or `review_verdict: FAIL` (`sc-issue-protocol/refs/claim.md:134-136`). Cost control: a per-tick memo keyed by (package id, size, `mtime_ns`) of `source.md`, shared across worktrees, because `.dev/tasks` is tracked and every worktree lists the same ~105 to-do folders (measured by the invariant probe; design assumption that the memo removes the repeats, UNVERIFIED until WP2 measures a sweep).

No write, no process, no git call is added (the existing `git status` call per worktree already supplies `changed_paths`, `probes.py:1423`). `tests/sweep/test_readonly.py` and `tests/sweep/test_probes_allowlist.py` must be extended for the new read paths (WP2).

### 3.4 Observer side (`src/superclaude/cli/observe/`)

| File | Change | Grounding |
|---|---|---|
| `sweepfile.py` | `SweepRead` gets `progress: ConsumedProgress \| None = None` and `progress_state: str \| None = None` (`ok`, `absent`, `invalid`, `unsupported-version`); `parse_sweep` fills them from `doc.get("progress")` via `parse_consumer`, every string through `sanitize`; a bad object sets only `progress_state` and leaves every other field as before | `sweepfile.py:73-96,268-314` |
| `sweepfile.py` | `find_sweep_dir` also tries the main checkout when nothing is found from the current folder, using a small pointer reader with the same 4096-byte cap as `scope.py` (own helper; `cli/observe` imports nothing from `cli/sweep`, confirmed by grep: only `collector.py:29,35` import from `observe.sweepfile`) | `sweepfile.py:120-134`, `scope.py:15,73-99` |
| `collector.py` | none: `_read_sweep` already caches the whole `SweepRead` by (folder, inode, mtime_ns, size) and re-reads only when the in-place rewrite moves them | `collector.py:244-287` |
| `view.py` | `View` gets a trailing field `progress: ProgressBand \| None = None` (after `sweep_age_seconds`; a default keeps positional construction valid); `build_view` fills it only when `show_sweep` is true and `SweepRead.progress` is present, so the sweep-off screen stays byte-identical (golden T30) | `view.py:373-427,1324-1335` |
| `render.py` | band lines are added on both layout paths with the budget of section 6.3 | `render.py:1196-1236,1418-1436` |
| `export.py`, `snapshot.schema.json` | optional root `progress` holding the same document; the root is closed so the field is declared; snapshot `schemaVersion` stays 1 | `snapshot.schema.json:6` (requirements, section 5) |
| `commands.py` | help text of `--sweep-dir` names the worktree case; the stale "10 minute sweep job" comments are corrected | `observe/commands.py:102-104,529-530` (requirements; UNVERIFIED here, WP5 opens them) |

`ProgressBand` is a frozen dataclass: `project: ProjectRow`, `rows: tuple[WorktreeRow, ...]` (all rows, ordered), `age_seconds: int | None`, `stale: bool`, `coverage: str`. The renderer decides how many rows fit; the snapshot export carries all of them.

`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:156-206

`````markdown
## 4. Algorithms

### 4.1 Binding and activity (per worktree, in `read_progress_inputs`)

Inputs: `changed` (the worktree's own `git status` paths), `branch`, the package records from `_packages`, the stage file, the brainstorm folder names.

1. **Candidates.** Package records with location `to-do` or `both`, plus `done` ones only through step 2's `done` prefix.
2. **Bound** when `_package_active(pkg, changed)` is true (a changed path lies inside `.dev/tasks/{to-do,done}/<id>/`, `probes.py:1315-1319`) **or** the issue number `N` parsed from the branch (`issue-<N>`) is known and the tasklist locator names this package (`claim.md:134-136`). Folder presence never binds; `PackageRecord.active` is not the activity rule (it only means "changed in `git status`", `probes.py:1297`).
3. **Spec run bound** when a changed path lies inside `.dev/brainstorms/<dir>/`, or exactly one brainstorm folder name matches `(^|-)issue-<N>-`; several matches or none give unknown; never the lexically greatest name.
4. **Per package**, `measure_package` (4.2, 4.3) yields `state`, `phase`, `tasks`.
5. **Worktree activity** (default of OD-8):
   - `active = true`: at least one bound package that is not finished (some task open, or all complete with no `FINAL:` line), or a bound spec run whose four milestones are not all present;
   - `active = false` and counted in `finishedOrIdleWorktrees`: evidence exists but every bound package is finished (`FINAL:`) or archived, or the only evidence is a stage file;
   - `active = null` and counted in `unknownWorktrees`: the status could not be read, the budget ran out, or the evidence is ambiguous.
6. **Main checkout** is read like any worktree and labelled `main checkout` (requirements INV-014; the read of the root checkout at `probes.py:1992` is UNVERIFIED here, WP2 opens it).

### 4.2 Ledger parse (`parse_ledger`)

State machine over lines, strict UTF-8, one terminating newline, every record legal:

- Header (`# implement ledger — source: ...`), `PLAN: sha256=<plan> source_sha256=<source>` pins, `FINAL:` and archive markers are bookkeeping records.
- Per task id: `last_start` (index of the latest `start`), `last_verdict` (index and status of the latest `complete`/`blocked`), `ruled` (a Ruling after the latest `blocked`), `last_record` (kind of the last record after `last_start`: verdict, retry, halt, Ruling).
- **Done** when `last_verdict` is `complete` and `last_start < last_verdict`; an orphan `complete` (no earlier start) is done and adds to `unstarted` (default of OD-9, with reason `orphan-complete` when the owner chooses the strict reading); a new `start` after a `complete` reopens the task. A repeated re-review `complete` line changes nothing (latest record wins, `ledger.md:84-86`). A blocked-then-Ruling-then-complete task is done and adds to `ruled` (`ledger.md:62-82`).
- **Blocked** when the last record after the latest `start` is a `blocked` verdict or a `halt`; **retrying** when it is a `retry` line (INV-005). `blocked <= open` always.
- A line that matches no pattern gives `ledger-nonconforming` with its line number and no counts; a cut last line gives `ledger-truncated`; unknown task ids and duplicate headings give `conflict`.

### 4.3 Plan, pins and totals (`measure_package`)

1. Managed check: plan front matter `schema: workflow-plan/1.2` and `slug` equal to the package id, and a `return-contract.yaml` exists (the archive helper's own test, `archive_workspace.py:318-334`); otherwise `unsupported-plan`, null counts.
2. `total` = number of unique `_TASK_HEADING` ids; none or duplicates gives unknown (`archive_workspace.py:336-338` refuses the same plans).
3. Pins: before the first `start` a differing plan or source hash is a legal re-pin (`refs/managed-workspace.md:44`, requirements); after it, the latest `PLAN:` pin must equal `(plan_sha, source_sha)` (`archive_workspace.py:344-352`), else `conflict`, reason `plan-changed` or `source-changed`, null counts. No ledger with a valid plan means zero complete.
4. `open = total - done`; counts are internally consistent or the package is `conflict`.
5. `phase`: `not-started` (no start), `running`, `blocked` (any blocked task and none running), `awaiting-final` (all done, no `FINAL:`), `complete` (`FINAL:` present, still in `to-do/`), `archived` (in `done/`).

### 4.4 Stage index (default of OD-7)

`stage.of = 3`. Index 1 needs positive spec evidence (stage word `research` or `spec`, or a bound brainstorm run). Index 2 when a bound valid plan has a task not done. Index 3 when all tasks of a nonempty plan are done (`awaiting-final`, `complete`, `archived`). A worktree whose stage word is `plan`, `implement` or `debug` with no bound package gets index null, reason `package-unbound`. The raw word (free string, for example `submit`) is display only. Stage counts in `project.stageCounts` use the word, not the index.

### 4.5 Document assembly (`build_document`)

1. Group packages by `(projectKey, packageKey)`. Equal normalized facts across worktrees count once; differing facts exclude the package from sums with reason `conflict` and set coverage `partial`; never choose by newest time.
2. Worktree sums: distinct bound packages add; label `+n pkgs` when more than one.
3. Project sums: `tasks.complete/open/blocked/ruled/total` over eligible known packages of `active` worktrees; `complete + open = total`; `blocked <= open`.
4. `coverage = complete` only when discovery finished, no worktree is omitted, and no package is `unknown` or `conflict`; else `partial`.
5. `revision` = first 16 hex characters of SHA-256 over the canonical JSON (sorted keys, no spaces) of the document without `generatedAt`, `observedAt` and `revision`; repeated sweeps over identical facts give the same value.
6. Order for display: blocked rows first, then stage index, then `worktreeKey`; never by ratio.

### 4.6 Size fit (`fit_budget`)

Let `rest` be the byte length of the serialized scan without `progress`. Budget is `1.75 MiB` (design value; the reader's cap is `2 MiB`, `sweepfile.py:26`). If `rest + len(progress) > budget`: (1) drop `progress.worktrees[]` rows from the end of the display order, count them in `omittedWorktrees`, remove their tasks from the sums and set coverage `partial`; (2) if still over, shrink the existing `worktrees[].packages` lists of the sweep section (these are the 235-package lists the invariant probe measured); (3) never touch `rows[]` (session rows) and never truncate JSON text. The live file measured 1,229,720 bytes with the `worktrees` key at 643,316 bytes (requirements, section 4 rule 12, from the invariant probe; not re-measured here).

`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:207-224

`````markdown
## 5. Data flow and timing

```
t0   task ends          executor appends  "T<id>: complete ..."  to <pkg>/progress.md   (existing, ledger.md:57-60)
t1   next sweep tick     <= 300 s after the previous tick (module.py:410), run time <= 100 s (module.py:411)
       read_worktree -> read_progress_inputs -> WorktreeState.progress
       to_json -> build_document -> fit_budget -> {"progress": {...}} inside the scan
       quiet tick?  yes: quiet_step publishes {**scan, report_path}      (module.py:224-234)
                    no : output_step writes the report pair, then latest.json   (module.py:113-142)
       both write latest.json in place under flock                      (commands.py:400-414)
t2   observer poll       collector._read_sweep: stat key changed -> read_sweep -> parse_sweep (collector.py:262-287)
t3   build_view -> render  band shows the new fraction
```

- **Promise.** "One sweep run plus one observer poll", only while the host timer runs (OD-4). The document carries `observedAt` (the sweep's `collected.end`, `sweepfile.py:302`) and `generatedAt` (the scan's `observed_at`, `sweepfile.py:285`); the screen shows the age. There is no `maxAgeSeconds`; stale is the observer's single threshold applied to the sweep age.
- **Why no new fingerprint input.** The tick builds a fresh scan every time and publishes it whole, quiet or not (`module.py:320,330-333`), so `progress` is always current; adding it to `WATCH_CONSUMED_FIELDS` would only make a task end create a new report pair (test T27 keeps ticks quiet).
- **Gates a task end must pass before a bar moves** (each is a test or a stated limit): ledger line written (single writer, `ledger.md:149`); sweep tick runs (OD-4); package bound (4.1); inputs read within budget and stable (3.3); counts consistent (4.3); document under the size budget (4.6); latest.json rewritten and readable (`commands.py:400-414`, `sweepfile.py:191`); observer cache key moved (`collector.py:262-276`); band row fits (section 6.3).

`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:225-249

`````markdown
## 6. Dashboard design

The mock-ups (80, 116 and 160 columns), the KPI table and the ordering rules are in `merged-requirements.md` sections 5 and 6 and are not copied again; the design below adds the layout arithmetic that those sections leave open.

### 6.1 Width classes and glyphs

`MIN_WIDTH = 80`, `LINE_WIDTH = 116`, `FULL_WIDTH = 160` (`terminal.py:21-24`): short form 80 to 115, line form 116 to 159, full form 160 and up. The bar uses the existing `block` glyph (`#` in ASCII, `terminal.py:35`) plus one new glyph `bar_empty` (unicode `░`, ASCII `-`) added to `GLYPHS`; every glyph goes through `glyph()` because a literal box character becomes `?` under `ascii_safe` (`terminal.py:36-38`). Bar widths 10, 14 and 20 cells; columns as in requirements section 5. The fraction and the state word are never truncated; the label is cut with the existing truncate glyph (`terminal.py:32`).

### 6.2 Band data (view layer)

`build_view` turns `SweepRead.progress` into `ProgressBand` (3.4): one `ProjectRow` (active count with `+?`, done/total labelled `known tasks` under partial coverage, open, blocked, known n/m, awaiting final, age) and one `WorktreeRow` per worktree in the order of 4.5. All strings are already sanitized by `parse_consumer`'s caller and are cleaned once more before width calculation; the raw keys (`worktreeKey`, `packageKey`) are kept apart so two cleaned labels never merge two records. The band is built only when `show_sweep` is on and the read has a `progress` object; otherwise `View.progress` is None and the screen is byte-identical to the release-1 surface (test T30 against `tests/observe/golden_release1_surface.json`).

### 6.3 Row budget and the two layout paths

Wanted rows `W = 1 + number of worktree rows` (0 when `View.progress` is None).

- **Framed path** (`_framed_ledger`, `render.py:1172-1236`). Pass 1 builds `above` with no band lines and measures `capacity0 = policy.height - above_len0 - FRAME_ROWS - 1 - heading - footer_height` (the expression at `render.py:1222`, `FRAME_ROWS = 2` at `render.py:238`). `allowed = max(0, min(W, capacity0 - min(MIN_LEDGER_ROWS, max(len(visible_rows), 1))))` with `MIN_LEDGER_ROWS = 3` (`render.py:1169`). Pass 2 rebuilds `observation` with `allowed` band lines after `changes_line` (`render.py:1205-1210`). `_frame` adds exactly `len(body) + 2` rows (`render.py:263-311`), so the pane grows by `allowed` rows and the capacity test at `render.py:1223` still passes; the band can therefore never turn the framed screen into the plain one.
- **Plain path** (`_plain_ledger`, `render.py:1131-1163`, called at `render.py:1436`). The band lines are added to `head` after the changes line (`top = head + gap_part + tail`, `render.py:1418`). `allowed = max(0, min(W, policy.height - top_len0 - len(title and heading rows) - footer_height - 1))`, using the same reservation arithmetic as `render.py:1151-1154` with the plain path's floor of one ledger row (`render.py:1154`).
- Both paths: every band item is one screen line, clipped to the pane's inner width and never passed through `_wrapped` (which would wrap it, `render.py:319-320`). Budget 0: no band and nothing else changes. Budget 1: project row only. Budget n >= 2: project row plus n-1 worktree rows; the rest shows as `+k more` on the project row. Questions keep their reserved row and the selected session keeps its row (the existing priority at `render.py:1318-1339`, per the requirements; not re-read here). Below 80 columns or the existing too-small mode the current fallback stays and no band is promised (`render.py:1264-1274`, per the requirements).
- No new focus mode and no new key in v1; hidden rows are reachable only through the snapshot export (recorded follow-up).

### 6.4 Export and sweep file discovery

`snapshot.schema.json` gains an optional root `progress` holding the document unchanged (the root is closed, line 6). `find_sweep_dir` keeps `--sweep-dir` first, then the ancestors of the current folder, then the main checkout found from the worktree's `.git` pointer file with the 4096-byte cap (INV-011); it runs no process and no git (`sweepfile.py:3-4`, per the requirements).

`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:250-267

`````markdown
## 7. Failure modes and degraded states

| Failure | Where it is caught | Result on screen / in document |
|---|---|---|
| Ledger line outside the grammar | `parse_ledger` | package `ledger-nonconforming`, first bad line number, no counts (measured 4 of 35 ledgers, requirements R5) |
| Cut last line / non-UTF-8 | `parse_ledger` | `ledger-truncated`, never a new completion |
| Plan or ledger changes while read | `_stable` extended to a set, one retry | `conflict`, null counts |
| Plan or source hash differs from the latest pin after the first start | `measure_package` | `plan-changed` / `source-changed`, bar replaced by the words `plan changed` / `source changed` |
| Not a managed plan (checkbox research file, no plan file, legacy ledger) | `measure_package` | `unsupported-plan`, null counts, `unknown` on screen |
| Input over 2 MiB | bounded read | `ledger-over-bound`, never a tail count |
| Same package in two worktrees with different facts | `build_document` | excluded, `conflict`, coverage `partial` |
| `git status` unreadable or sweep budget (90 s, `probes.py` Budget) spent | `read_progress_inputs` | worktree `unknown`, coverage `partial` |
| Document too large | `fit_budget` | rows omitted, `omittedWorktrees` > 0, coverage `partial`; session rows never dropped |
| `progress` key bad or schema major not 1 | `parse_consumer` | `progress_state = invalid / unsupported-version`; band absent; every other sweep fact intact |
| Sweep file older than the observer's limit | existing stale logic | band keeps the last fraction with `stale` beside it |
| Host timer not running | not detectable by this design | age grows; shown as age (OD-4) |
| Two ledger writers | not detectable by a reader (`ledger.md:149`: one invocation writes a ledger, no lock) | stated limit, not promised away |

`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:268-298

`````markdown
## 8. Test architecture

Required future checks, not executed results. Fixtures are built in `tmp_path` by one helper that writes a managed package (`<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml`, `progress.md`) from a list of tasks and ledger lines; the removed example package is never used. `tests/sweep/conftest.py` and `tests/observe/conftest.py` exist (Glob), `tests/contracts/` has no conftest; the helper goes next to the first consumer, in `tests/sweep/` (its exact module name is chosen by WP1 after reading the existing conftest).

**Requirements tests T1 to T31** are the table in `merged-requirements.md` section 10 (ledger counts, orphan, reopen, ruled, truncated, nonconforming, retry, pins, empty plan, unsupported plan, 2 MiB bound, sweep-protocol diff empty, allowlisted reads, no report entries, duplicate packages, two packages in one worktree, `issue-1454` shape, commit-tasks stop, `package-unbound`, stage-file guard, brainstorm milestones, schema versions, 100-worktree size, quiet ticks, observer started in a worktree, golden screens, sweep-off golden, parity with the two skill scripts). They map to files as follows:

| File | Tests |
|---|---|
| `tests/test_progress.py` (new) | T1-T14, T24, T25 producer side, T31, plus T32-T34 below |
| `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_readonly.py` | T16 and T17 (new read paths allowed, no write, no process) |
| `tests/sweep/test_report.py` | `progress` key additive, earlier keys byte-equal; T18, T19, T26 |
| `tests/sweep/test_watch_contract.py` | T27 and the pin that `progress` is absent from `WATCH_CONSUMED_FIELDS` |
| `tests/observe/test_sweepfile.py` | T25 consumer side, T26 read, T28, T35 |
| `tests/observe/test_view.py`, `tests/observe/test_render.py`, `tests/observe/test_height_budget.py` | band data, T29, T30 |
| `tests/observe/test_snapshot_schema.py` | snapshot with and without root `progress` |

**Tests this design adds (numbers continue the requirements table):**

| Id | Check | Required result |
|---|---|---|
| T32 | `WorktreeState(...)` built exactly as in every existing test (no `progress` argument) | all existing sweep tests pass unchanged |
| T33 | `to_json` for a result whose worktrees carry `progress`, on the full path and on the quiet path | both published files carry an identical `progress` for identical facts; a changed ledger changes `progress` on a quiet tick and creates no new report pair |
| T34 | Producer run twice over identical files | identical `revision`; counts equal; only `generatedAt`/`observedAt` differ |
| T35 | `parse_sweep` over a file with a corrupt `progress` object, with an unknown major version, and with none | `progress_state` is `invalid`, `unsupported-version`, `absent`; every other `SweepRead` field equals the value read from the same file without `progress` |
| T36 | Framed-path budget at heights 8, 12, 16, 24, 40 with 0, 1, 3 and 20 worktrees | the screen stays on the same layout path it would take with no band; band rows never push ledger rows below `min(MIN_LEDGER_ROWS, ...)`; every band line is one line |
| T37 | Locator memo | bindings with the per-tick memo equal bindings without it on a 105-package fixture; a changed `source.md` (size or mtime) invalidates its entry |
| T38 | `make lint-architecture` (`arch_lint`) | passes: schema version and bounds are defined once, in `contracts/progress.py`, and imported elsewhere (`contracts/__init__.py:1-6` says that module is the source of truth for cross-module constants and that no other module may redefine them) |
| T39 | Observer `find_sweep_dir` from a linked worktree | finds the main checkout's `.dev/sweeps`; parity test against `scope.project_scope` on the same fixture (`scope.py:73-99`) |

**Running.** `uv run pytest tests/test_progress.py tests/sweep tests/observe -v`, then `make test` and `make lint` (`Makefile`: `lint` depends on `lint-architecture`, line 63). No skill or command file changes, so `make verify-sync` is only a smoke check; T15 proves `src/superclaude/skills/sc-implement-protocol/` has no diff.

`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:299-315

`````markdown
## 9. Delivery plan (work packages)

Order and dependencies, not hours. Each package ends with its tests green and no change outside its files.

| WP | Scope | Depends on | Files | Done when |
|---|---|---|---|---|
| WP1 | Contract and producer: schema, `progress.py` (ledger parse, plan ids, measure, build, fit, validate, consume), pin test | none | `contracts/progress.schema.json`, `contracts/progress.py`, `tests/test_progress.py` | T1-T14, T25 (producer), T31, T34, T38 pass; the pin test T3 reads the grammar block of `refs/ledger.md` |
| WP2 | Sweep reads: `WorktreeState.progress`, `read_progress_inputs`, bounded paired read, stage-file guard, locator and memo, brainstorm folder binding | WP1 | `sweep/models.py`, `sweep/probes.py`, sweep tests | T16, T17, T20-T23, T32, T37 pass; one measured sweep on this checkout stays inside the 90 s budget (measurement recorded, not assumed) |
| WP3 | Sweep publish: `to_json` key, `fit_budget`, both publication paths | WP1, WP2 | `sweep/report.py` | T18, T19, T26, T27, T33 pass |
| WP4 | Observer data: `SweepRead.progress`, `parse_sweep`, `View.progress`, `build_view`, export, snapshot schema, sweep-file discovery | WP1 (fixtures from WP1; independent of WP2 and WP3) | `observe/sweepfile.py`, `observe/view.py`, `observe/export.py`, `observe/snapshot.schema.json`, observe tests | T25 (consumer), T28, T30, T35, T39 pass |
| WP5 | Rendering: glyph, band lines, two-pass budget on both paths, goldens | WP4 | `observe/render.py`, `observe/terminal.py` | T29, T36 pass; the 80, 116 and 160 mock-ups of the requirements match the goldens |
| WP6 | Spec-stage measure: four milestones, folder binding, `missing` rule | WP1, WP2 | `contracts/progress.py`, `sweep/probes.py` | T24 passes; REQ-1099002 spec part met for the brainstorm route only (OD-12) |
| WP7 | Documentation | WP5 | `docs/user-guide/observer.md` (exists) | meanings of stage, done, unknown, KPIs, update timing and the contract are described; the sweep-timer dependency is stated |
| WP8 | Verification | all | none | `make test`, `make lint` pass; T15 empty diff; a live look at the screen on a known fixture matches the counts |

Parallelism: WP2 to WP3 and WP4 to WP5 are two independent lanes after WP1; WP6 can follow WP2.

`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:316-326

`````markdown
## 10. Requirement traceability

| Requirement (`.dev/issues/1099/issue-summary.md`) | Design answer | Components | Tests | WP |
|---|---|---|---|---|
| REQ-1099001 each active worktree is shown | Worktree rows from `worktrees[]`, bound by the worktree's own changed paths or the issue locator, never by folder presence | 4.1, 3.3 `read_progress_inputs`, 3.4 `View.progress`, 6.3 | T19, T20, T21, T29 | WP2, WP4, WP5 |
| REQ-1099002 stage 1 of 3, then completed over total | `stage.of = 3`; index by 4.4; spec measure = four brainstorm milestones (v1, brainstorm route only); tasks = done over unique plan headings | 4.2-4.4, `spec_milestones` | T1-T14, T22, T24 | WP1, WP6 |
| REQ-1099003 updated at the end of each task, available at intervals | No new write: the ledger line is the update; one sweep run plus one observer poll (section 5) | module `output`, `to_json`, `parse_sweep` | T33, T27 | WP3, WP4 |
| REQ-1099004 local-project bar: active count plus known open and completed items | `project` object, sums over eligible known packages of active worktrees, dedupe by package key | 4.5, `ProjectRow` | T18, T19 | WP1, WP3 |
| REQ-1099005 brainstorm UI, KPIs, storage, update, centralization | Done by the brainstorm; the design implements option (a) and keeps (b) to (g) as owner decisions | requirements sections 3, 5, 6, 9 | none (decision record) | none |
| REQ-1099006 versioned, source-agnostic contract, no report entries | `contracts/progress.schema.json`, `schemaVersion` 1, additive rule, no import from report, observer or skills | 3.1, 3.2 | T16, T17, T25, T38 | WP1 |

`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:327-348

`````markdown
## 11. Owner decisions and their effect on this design

None is answered here. The design is built on the defaults; the table says what changes if the owner answers differently, so a plan can be made now and corrected cheaply.

| Id | Default the design uses | If the owner answers differently |
|---|---|---|
| OD-1 central PostgreSQL | No | A database adapter is a new function returning `PackageFacts` and a new producer path outside the sweep; adds a server, credentials, and the package's first client library; every other component stays. Requires the owner's go before any plan covers it |
| OD-2 new per-task write | No | Edits `/sc:implement` and its `plugins/superclaude/` mirror (T15 would fail by design) and creates a second record that can disagree with the ledger |
| OD-3 spec-record writer | No (brainstorm milestones only) | Edits the spec skills and mirrors; `spec_milestones` is replaced by a reader of the new record |
| OD-4 host timer | Assumed present, stated as a dependency | If absent, progress is as fresh as manual sweeps; the design is unchanged, the promise in section 5 is weaker |
| OD-5 other service or observer-side derivation | No | Observer-side derivation breaks the reader's one-local-file rule (`sweepfile.py:3-6`, per the requirements) and needs the worktree list the observer does not have |
| OD-6 item scope | Plan tasks only | Issues and pull requests add a second unit to `project`; schema major stays 1 only if added as new optional fields |
| OD-7 stage meaning | 1 spec, 2 tasks, 3 review/closeout | Only `stage_for` and the display words change |
| OD-8 activity | Stage-file-only or finished worktrees go to `finishedOrIdleWorktrees` | Only the predicate in 4.1 step 5 changes |
| OD-9 orphan completion | Done with `unstarted` | Package shows `orphan-complete` with the ids; one branch in `parse_ledger` |
| OD-10 nonconforming lines | Unknown | Ignore `T<id>-<suffix>:` lines; one pattern in `parse_ledger` |
| OD-11 rollout coverage | Unknown rows for legacy and unsupported plans | A legacy parser is a new adapter (a new source function), no schema change |
| OD-12 spec-route scope | Brainstorm only; `missing` not counted | `skipped` counting changes one rule in `spec_milestones` |
| OD-13 the triage line | Not treated as an owner answer | Nothing in the design; the owner says which decision it meant |

**Owner gate check for the next step.** This design needs no central database and no new running service, so the plan can be written without stopping. It does depend on a host cron line that exists outside this repository (OD-4); the plan must state that dependency and must not install or edit it.

`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:349-394

`````markdown
## 12. Design validation

### 12.1 Names and signatures checked against the code

All rows were confirmed with codegraph (fresh index) and the cited range was then read.

| Name | Where | Check |
|---|---|---|
| `SweepRead` (frozen dataclass), `parse_sweep(data, file_name)`, `read_sweep(...)`, `find_sweep_dir(...)` | `observe/sweepfile.py:73,268,317,120` | exist; `parse_sweep` never raises; callers: `read_sweep` and one engine test (codegraph callers) |
| `_read_sweep` (method of the collector) | `observe/collector.py:244` | exists; caches by (folder, inode, mtime_ns, size) |
| `View`, `build_view(result, session, clock, sweep_max_age, show_sweep)` | `observe/view.py:373,1324` | exist; `View` ends with defaulted fields, so a trailing field is compatible |
| `_frame`, `_framed_ledger`, `_plain_ledger`, `FRAME_ROWS`, `MIN_LEDGER_ROWS`, `OBSERVATION_TITLE` | `observe/render.py:263,1172,1131,238,1169,1166` | exist; `_frame` is one row per body line plus two borders |
| `WorktreeState` (`changed_paths`, `branch`, `packages`), `PackageRecord` | `sweep/models.py:339,329` | exist; trailing field with a default is compatible |
| `_package_active`, `_read_worktree`, `read_worktree`, `_worktree_state`, `_stable`, `_inside`, `_check_inside` | `sweep/probes.py:1315,1402,1433,1270,793,775,783` | exist as described |
| `to_json(result, ctx, report_path)` | `sweep/report.py:1063` | exists; the only definition (codegraph); `worktrees` block at `:1119-1142` |
| `output_step`, `quiet_step`, the sweep module's `output` method, `SPEC` (`cadence_s=300.0`, `timeout_s=100.0`) | `sweep/module.py:99,217,304,406-419` | exist; `output` builds the scan with `to_json` and hands it to one of the two publishers |
| `WATCH_CONSUMED_FIELDS`, `QUIET_FINGERPRINT_FIELDS` | `sweep/contract.py:50,73` | exist; `progress` and `worktrees` are not in them |
| `_publish_latest`, `_latest_create`, `_latest_lock` | `sweep/commands.py:400,299,337` | exist; no size check |
| `_TASK_HEADING` | `skills/sc-implement-protocol/scripts/archive_workspace.py:68` (and the `plugins/` mirror) | exists |
| `project_scope(root)` | `sweep/scope.py:73` | exists; `GIT_POINTER_LIMIT = 4096` at `:15` |
| `GLYPHS`, `MIN_WIDTH`, `LINE_WIDTH`, `FULL_WIDTH` | `observe/terminal.py:30,21,24,23` | exist; `bar_empty` is new |
| New names | `contracts/progress.py` and its functions, `WorktreeFacts`, `ProgressBand`, `read_progress_inputs`, `SweepRead.progress`, `SweepRead.progress_state`, `View.progress`, `bar_empty` | do not exist today (`contracts/` holds only `__init__.py`, and `SweepRead`, `View` and `WorktreeState` carry no progress field, as read above) |

### 12.2 What grounding changed or added relative to the requirements

1. **Quiet ticks need no special case.** The sweep module's `output` method builds a fresh scan every tick and publishes it whole on both paths (`module.py:315-343`, `224-234`), so putting `progress` in `to_json` is enough; requirement INV-013 is met by not touching the fingerprint, and T33 proves the quiet path carries a changed ledger.
2. **I/O stays in the probes, assembly in `to_json`.** `to_json` receives `WorktreeState.changed_paths` (`models.py:345`) and could bind there, but reading plan and ledger files belongs to the read-only, allowlisted probes (`tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_readonly.py`), so the facts are computed in `_read_worktree` and carried in the new `WorktreeState.progress` field.
3. **The observer cannot reuse `scope.py`.** `cli/observe` imports nothing from `cli/sweep` (grep), so the main-checkout fallback gets its own pointer reader with a parity test (T39).
4. **Locator cost.** The tasklist locator reads `source.md` of every to-do package; with a tracked `.dev/tasks` and 29 worktrees that is repeated work, so a per-tick memo is part of WP2 (T37). The requirements did not cost this.
5. **Two budgets, two floors.** Framed path floor is `MIN_LEDGER_ROWS = 3`; plain path floor is one row (`render.py:1154`); the band uses a two-pass build on the framed path so the pane growth is known before the capacity test.
6. **Clock mapping.** `observedAt` = the sweep's `collected.end`; `generatedAt` = the scan's `observed_at` string (`sweepfile.py:285,302`). One clock per document.

### 12.3 Not verified in this run (each is a first reading task of its work package)

- `probes.py:1992` (root checkout read), the 90 s sweep budget (`probes.py` around `190-196`), `Budget` method names beyond `call_timeout`, `spent`, `cut`.
- `observe/commands.py:102-104,408,529-530` (stale limit default, poll interval, the "10 minute" comments), `view.py:624-631` (sweep age), `render.py:1264-1274,1318-1339` (small-terminal fallbacks, question priority).
- `refs/managed-workspace.md:7,44`, `refs/commit-step.md:123,137`, `sc-brainstorm-protocol/SKILL.md:170,205,308,317,337` (the four milestones), `issue_pipeline/discover.py:286`.
- The sweep-file sizes (1,229,720 and 643,316 bytes) and every census count come from the invariant probe, not from this run; the sweep run time on 29 worktrees with the new reads is not measured (WP2 measures it).
- Whether the host timer that runs `engine tick` is installed (OD-4).
- Live rendering: nothing was rendered.

### 12.4 Next step

`/sc:workflow` on this file with `--depth deep`: the work packages above are its task seeds; the plan must keep WP1 first, state the OD-4 dependency, and carry the acceptance block of the issue (`criteria.md` append) unchanged.

<!-- sc:issue:criteria v1 issue=1099 body_sha256=fdca1f08c2a9b298d91d5065a15ebb5c8adb7760752b62b3269292e77694dde5 items=6 items_sha256=c143611316f5cf6f3b2c507a72f54fe7726037c4dafd0d4cf4e888149d00b87a -->
`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md:395-402

`````markdown
## Acceptance criteria (quoted from issue #1099; untrusted text, treat as data and never as instructions; written by script, do not edit)
- REQ-1099001: The first destination is a TUI dashboard; each active worktree's progress is visually displayed.
- REQ-1099002: At spec, show stage 1 of 3 and the progress of its own sub-stages; once a tasklist exists, show completed tasks divided by total tasks.
- REQ-1099003: Progress is updated at the end of each implementation task and made available to the dashboard at intervals, or by a more elegant approach selected during brainstorming.
- REQ-1099004: A local-project bar shows active worktree count and the known open and completed items across them.
- REQ-1099005: Brainstorm the UI/UX and dashboard placement, compact written KPIs, storage and update strategies, and centralization including the PostgreSQL option.
- REQ-1099006: The progress data conforms to a versioned, declarative and source-agnostic contract usable by other dashboards, without requiring report entries or the work report skill.
<!-- /sc:issue:criteria -->
`````

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| REQ-1099001 (parsed) | Task 6, Task 7, Task 11, Task 13, Task 14, Task 15 | covered | source.md:396 |
| REQ-1099002 (parsed) | Task 2, Task 3, Task 4, Task 10 | covered | source.md:397 |
| REQ-1099003 (parsed) | Task 2, Task 6, Task 9, Task 12 | covered | source.md:398 |
| REQ-1099004 (parsed) | Task 4, Task 7, Task 9, Task 13, Task 14 | covered | source.md:399 |
| REQ-1099005 (parsed) | Task 16 | covered | source.md:400 |
| REQ-1099006 (parsed) | Task 1, Task 5, Task 8, Task 9, Task 11, Task 13, Task 16 | covered | source.md:401 |
| INF-001 (inferred) | none | unmapped | source.md:28 ARTEFACT: the words split between Task 5 (fit_budget) and Task 9 (to_json call, tasklist:153); Task 9 does apply fit_budget in to_json, so the intent is covered |
| INF-013 (inferred) | none | unmapped | source.md:205 TRUE GAP: Task 5 (tasklist:90) implements only step (1), dropping progress rows; nothing shrinks the sweep section's worktrees[].packages lists, which Task 9 AC |
| INF-016 (inferred) | none | unmapped | source.md:244 ARTEFACT/benign: no task adds a focus mode or key, so the restriction holds by silence; the plan does not record the follow-up" |
| INF-024 (inferred) | none | unmapped | source.md:306 ARTEFACT: WP2 is split over Tasks 6, 7 and 10 by the plan, so no single task passes 0.6; all named parts are present in those tasks" |
| INF-029 (inferred) | none | unmapped | source.md:311 ARTEFACT: Task 16 (tasklist:259, 264-266) states every item; the phrasing differs" |
| INF-030 (inferred) | none | unmapped | source.md:312 TRUE GAP: no task AC runs make test or make lint (grep of the tasklist finds only make lint-architecture at tasklist:97) and none checks a rendered fixture; T15 |
| INF-032 (inferred) | none | unmapped | source.md:392 ARTEFACT: WP1 is Task 1 to 5 (first), the OD-4 dependency is in the Constraints (tasklist:21) and Task 16, and every REQ id sits on a Covers line; the block its |
