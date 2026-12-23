---
title: "Issue 1099 progress bars and KPIs: merged requirements specification"
issue: 1099
source: adversarial merge of three variants
base: haiku:backend
status: draft requirements
created: 2026-12-22
---
<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 3 (haiku:backend) -->
<!-- Merge date: 2026-12-22T21:27:25Z -->

# Issue 1099 progress bars and KPIs: merged requirements specification

<!-- Source: Variant 2 (sonnet:analyzer), preamble line 12 - merged per Change #2; last sentence Base (original) -->
Paths are relative to the worktree root; `file:line` citations were read on 2026-12-22 by the debate files named; UNVERIFIED marks every fact nobody opened, tables included. Absolute paths are used only for files outside the repository, such as the live sweep file. All behavior below is proposed unless a citation explicitly describes current code; no implementation changes are made.

Short file names, after first use: `archive_workspace.py` and `unattended_report.py` are in `src/superclaude/skills/sc-implement-protocol/scripts/`; `refs/<file>` is `src/superclaude/skills/sc-implement-protocol/refs/<file>`; `probes.py`, `report.py`, `module.py`, `models.py` and `contract.py` are in `src/superclaude/cli/sweep/`; `sweepfile.py`, `view.py`, `render.py`, `terminal.py`, `sanitize.py`, `collector.py` and `snapshot.schema.json` are in `src/superclaude/cli/observe/`; `observe/commands.py` and `sweep/commands.py` name the `commands.py` of those two folders; `engine/cli.py` is `src/superclaude/cli/engine/cli.py`.

## 1. Summary and recommendation

<!-- Source: Base (original, modified) - rewritten per Change #3 from the Round 2 resolutions of all three advocates (C-009, X-004) -->
Background: worktree progress needs reliable task counts, not another editable copy of them.

1. **Recommendation.** Derive progress at read time inside the existing sweep run, from the pinned plan, its source and its ledger, and publish one standalone progress document under one key, `progress`, of the existing sweep file `latest.json`.
2. **No database, no new service.** This recommendation needs NO central PostgreSQL database and NO new running service. It adds no new per-task write to `/sc:implement` and no new spec-record writer in v1.
3. **Spec stage in v1.** Spec sub-progress in v1 is a count of brainstorm artifact milestones for a bound brainstorm run only; other spec routes show unknown (section 7).
4. **Owner gates.** A central database, a new spec-record writer, a new per-task write and the host timer that runs the sweep are owner decisions (section 9). None of them is answered here; the recommendation is not consent to operate infrastructure.
5. **Triage line.** The triage line "Needs a decision from the owner first: yes" in `.dev/issues/1099/issue-summary.md:12` was written by an agent and no person has checked it; this specification does not treat it as an owner answer (OD-13).
6. **Meaning limits.** Do not report unknown, changing or conflicting evidence as zero or complete. A bar measures tasks, not release readiness.

## 2. Requirements

<!-- Source: Base (original, modified) - REQ ids and Source lines kept; citation form per Change #2 -->
Each requirement has a Design, an Acceptance check and a Source line.

### REQ-1099001: per-worktree terminal display

<!-- Source: Variant 1 (opus:architect) and Variant 2 (sonnet:analyzer), Section 2 REQ-1099001, with the Round 2 binding and INV-001, INV-010, INV-014 - merged per Change #4; first sentence Base (original) -->
- **Design.** Add a worktree progress list, separate from worker/session rows. One canonical worktree path means one row even if several sessions use it.
  - *Binding.* A package is bound to a worktree when that worktree's own sweep `changed_paths` (status call with `--untracked-files=all`, `src/superclaude/cli/sweep/probes.py:103-109`) names a path inside it (`_package_active`, `probes.py:1315-1319`), or through the tasklist locator (`src/superclaude/skills/sc-issue-protocol/refs/claim.md:136`) once the worktree's issue number is known. Folder presence never binds. `PackageRecord.active` is not the active rule.
  - *Active.* A worktree is active only when it has at least one bound package that is not finished (some task open, or all tasks complete with no `FINAL:` yet), or a bound brainstorm run whose milestones are not all present (section 7). The second clause is a planner consistency fix so spec-stage work, which has no package yet, stays visible; it is part of owner decision OD-8.
  - *Stage files.* A `.dev/issues/<N>/stage.md` or `stage.done` proves only that the worktree has had an issue stage (INV-001: nothing deletes it; 28 of 30 worktrees hold one). Stated default, owner question OD-8: a worktree whose only evidence is a stage file, or whose bound packages are all finished or archived, counts in `finishedOrIdleWorktrees`, not in `activeWorktrees`; a worktree with ambiguous evidence counts in `unknownWorktrees`.
  - *Commit-tasks runs.* Binding also accepts a package whose last ledger record is a `start`, or a `complete` with tasks still open, when the locator ties it to the worktree's issue number (INV-010), so a `--commit-tasks` run that stops between tasks (`src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:123,137`) stays active. A package with no locator line in that state drops out; this is a v1 limit (risk R-commit, section 8).
  - *Main checkout.* Stated default (INV-014, LOW): the main checkout is read like any worktree (`probes.py:1992`) and is labelled `main checkout`; it is active only by the same package rule.
- **Acceptance check.** Three worktrees with bound unfinished packages and five sessions give three rows; a fixture with the `issue-1454` shape (stage `implement`, no `.dev/tasks` change, branch merged) is not active; a fixture stopped at commit point Q8a with a locator line stays active.
- **Source.** `.dev/issues/1099/issue-summary.md:59`; `probes.py:103-109,1315-1319,1992`; `refs/commit-step.md:123,137`.

### REQ-1099002: stage, total and done

<!-- Source: Variant 2 (sonnet:analyzer), Section 2 REQ-1099002 done rule, with the Round 2 stage default and INV-002 - merged per Change #5 -->
- **Design.**
  - *Stage index* (default, owner decision OD-7): 1 = specification, 2 = task execution, 3 = whole-list review or closeout; `of` is 3. Stage 1 needs positive specification evidence: a stage word `research` or `spec`, or a bound brainstorm folder. A worktree whose stage word is `plan`, `implement` or `debug` and that has no bound package gets index null with reason `package-unbound`, never 1.
  - Index 2 when a bound valid plan has a task not complete; index 3 when all tasks of a nonempty plan are complete, the package awaiting final review, `FINAL:` or archive. A package the archive moved to `done/` stays bound through the `done` prefix of `_package_active` (`probes.py:1317-1318`) and shows stage 3 with phase `archived`.
  - An empty or headingless plan gets index null and unknown counts, never 3 and never `0 tasks` (`archive_workspace.py:336-338` refuses it).
  - The raw watcher word is carried for display only (`.dev/issues/1099/issue-summary.md:49` keeps it apart from 1-of-3). Record of the debate: V3 rejected "no valid plan means stage 1" (Round 2, V3 C-003); V1 and V2 had proposed it in Round 2.
  - *Total:* the count of `_TASK_HEADING` matches (`archive_workspace.py:68-70`), unique and nonempty, for a managed plan only (Producer rule 1).
  - *Done:* a task id whose latest verdict is `complete` and whose latest `start` precedes it (`unattended_report.py:576-585`). A reopened task is not done; blocked then ruled then complete counts as done and adds to `ruled`; the orphan case follows Producer rule 3.
- **Acceptance check.** A 4-task plan with 2 complete gives `2/4 tasks, 50%`; stage `implement` with no bound package gives index null `package-unbound`; a brainstorm-bound spec gives `stage 1 of 3` with the milestone count.
- **Source.** `.dev/issues/1099/issue-summary.md:60`; `archive_workspace.py:68-70,336-338`; `unattended_report.py:576-585`; `probes.py:1317-1318`.

### REQ-1099003: end-of-task freshness

<!-- Source: Base (original, modified) - replaced per Change #6 from the Round 2 resolutions (C-007, C-008, X-001) and INV-012; base 300 s stale policy removed -->
- **Design.** No new write: the task-end ledger line (`src/superclaude/skills/sc-implement-protocol/refs/ledger.md:57-60`) is the update. The next sweep run derives counts; the observer re-reads `latest.json` on its poll. The promise is one sweep run plus one observer poll, conditional on the sweep running.
  - The sweep module is due every 300 s with a 100 s timeout (`src/superclaude/cli/sweep/module.py:410-411`); ticks come from a host cron line that no `superclaude` command installs (`src/superclaude/cli/engine/cli.py:3`, `src/superclaude/core/WORKER-CONTRACT.md:161-168`) (OD-4).
  - The contract carries `observedAt` and no `maxAgeSeconds`. Stale uses the observer's single `--sweep-max-age` threshold, default 1200 s (`src/superclaude/cli/observe/commands.py:102-104`); the stale "10 minute sweep job" comments at `observe/commands.py:103,529-530` are corrected.
  - Stated default (INV-012, LOW): the band's stale state uses the same sweep age the observer already computes from `collected.end` (`src/superclaude/cli/observe/view.py:624-631`), so the sweep line and the band never disagree; `observedAt` is shown and serves standalone consumers.
  - The 600 s engine-health figure (`engine/cli.py:25-26`) against 1200 s goes to OD-4.
- **Acceptance check.** Append one valid `complete`, run one sweep, poll once: done rises by exactly 1; repeating changes nothing; a fixture age past the threshold shows `stale`.
- **Source.** `.dev/issues/1099/issue-summary.md:61`; `refs/ledger.md:57-60`; `module.py:410-411`; `observe/commands.py:102-104`; `view.py:624-631`.

### REQ-1099004: local-project roll-up

<!-- Source: Base (original, modified) - base sum and Acceptance kept; X-007 and duplicate grouping added per Change #7 -->
- **Design.** Local project scope is the sweep's project root and discovered worktrees, not all repositories. Sum distinct eligible task identities across active worktrees, keeping `complete + open = total` and `blocked <= open`. Open equals total minus complete, including blocked and not-started tasks. Exclude issue/PR counts and spec sub-stage units from task arithmetic. Mark partial coverage when discovery or any task total is unknown.
  - Group by logical package (project, `packageKey`) first, then compare plan, source and facts: equal copies count once; divergent copies are excluded with reason `conflict` and coverage `partial`; different plan hashes never create two counted packages (Round 2, V3 response 6).
  - A worktree's measure is the sum over its distinct bound packages; its label shows `+n pkgs` above one and a mixed-stage word when stages differ.
  - A to-do package with `FINAL:` is finished for the active test of REQ-1099001: its worktree is not counted as active and the package is not counted under Awaiting final (section 6); it keeps stage 3 and phase `complete` until the archive moves it to `done/` (6 such packages counted, Round 2, V2 X-007). [orchestrator consistency fix NC-3: the draft text said `awaiting-final` here, which contradicted section 6 and REQ-1099001]
  - Items are plan tasks only in v1 (OD-6); spec milestones never enter task sums. Blocked follows Producer rule 3.
- **Acceptance check.** Plans of 4 and 6 tasks with 2 and 3 complete yield `5/10 tasks, 5 open, 2 active worktrees`; a third unknown plan changes coverage to partial without turning unknown tasks into zero.
- **Source.** `.dev/issues/1099/issue-summary.md:62`.

### REQ-1099005: explicit comparison and screen design

<!-- Source: Base (original, modified) - Design kept with the option and KPI counts pointed at sections 3 and 6; Acceptance replaced per Change #8 -->
- **Design.** Compare the storage choices of section 3; use a short project line, worktree rows and the compact KPIs of section 6. Central storage remains an owner decision (OD-1), not an implementation assumption.
- **Acceptance check.** Section 3 has lettered options with all five comparison columns and one recommendation; section 5 has mock-ups at 80, 116 and 160 columns; section 9 lists every owner gate.
- **Source.** `.dev/issues/1099/issue-summary.md:63`.

### REQ-1099006: independent data contract

<!-- Source: Base (original), Design first paragraph; appended and Acceptance replaced per Change #8 from Variant 1 (opus:architect) REQ-1099006, Variant 2 (sonnet:analyzer) T9 and T15, and Round 2 A-015 -->
- **Design.** A standalone JSON Schema defines progress. The sweep transports an optional `progress` object; standalone consumers can receive the identical object without the sweep envelope. No report-entry identifier, report-entry content or work report skill input is permitted.
  - The standalone schema `src/superclaude/contracts/progress.schema.json` is the contract; `latest.json` key `progress` is the one named v1 location.
  - Another dashboard must configure the local sweep source, check `projectKey`, read under the reader's shared lock (`src/superclaude/cli/observe/sweepfile.py:28-36`) and extract the standalone object (Round 2, V3 A-015).
- **Acceptance check.** (1) A test wraps `open` and `os.scandir` during production and asserts every path is on the input allowlist; (2) an AST scan finds no import from the sweep report, the observer or any skill folder; (3) a fixture with no sessions, report entries or work-report output gives the same facts; (4) T15: the diff of `src/superclaude/skills/sc-implement-protocol/` is empty for this feature.
- **Source.** `.dev/issues/1099/issue-summary.md:64`; `sweepfile.py:28-36`.

## 3. Storage and update options compared

<!-- Source: Base (original, modified) - restructured per Change #9 into lettered rows (a) to (g) from Variant 1 (opus:architect), Section 3, with Variant 2 (sonnet:analyzer) database search; base columns and effort words kept -->
Comparison is of proposed designs, not measured performance. Effort is relative implementation effort, not an hours estimate.

| Option | Freshness | New services | Failure modes and recovery | Fit with sweep and ledger | Effort |
|---|---|---|---|---|---|
| (a) Derive at read time inside the sweep from ledger plus plan, publish under `progress` of `latest.json` (recommended) | Next sweep plus next observer poll | None | Moving inputs produce unknown counts; retry once; next sweep repairs the view | Reuses task-end evidence; adds plan parsing | Lowest for task progress |
| (b) New per-task status file written by `/sc:implement` at task end | Next poll after writer succeeds | None | Ledger succeeds but status write fails; retries duplicate files or preserve stale completions unless keyed by plan and task | Duplicates ledger truth and expands executor writes | Medium |
| (c) Polled status record | Writer publication plus poll | None while the record is the sweep's own `latest.json`; a second timer would be a new service | Last writer can overwrite newer state; needs locking and revision checks | The existing `latest.json` already is this record; a second timer duplicates it | Low if reused, medium if new |
| (d) Central PostgreSQL database | Each successful publication plus consumer refresh | Database service, connection configuration and operations | Publication outage splits local completion from central status; needs retry, unique identities and stale-state rules | Additional producer and consumer path, not a replacement for the existing ledger | Highest |
| (e) Embedded local SQLite file | Next transaction plus observer poll | No separate database server | File ownership, stale writers and local database recovery become additional responsibilities | Another state store beside the ledger; no cross-machine benefit in this scope | Medium-high |
| (f) Observer derives on its own 15 s cycle (`observe/commands.py:408`, per Variant 1) | Observer interval | None | Observer reads many files each cycle and needs the worktree list, which today comes only from the sweep file | Breaks the reader's "runs no process, one local file" rule (`sweepfile.py:3-6`) | Low once (a) exists |
| (g) File-change watcher (inotify on ledgers) | Sub-second | A watcher process per machine | Platform-specific; missed events on network filesystems | Weak | Medium |

**Recommended: (a) only. No new running service and no central database.** Option (b) is OD-2, (d) is OD-1, (f) and (g) are OD-5, the spec record is OD-3. Do not store implementation counters separately.

- *Transport.* The existing sweep JSON exports worktree paths and package identities but only package location/state, so add the independent progress object rather than overloading those state strings (`src/superclaude/cli/sweep/report.py:1119-1141`).
- *Ledger reader.* The current ledger reader only detects a final marker and may read a bounded tail, so it cannot be reused unchanged as a task counter (`probes.py:810-822`). Use a full bounded parse; exceeding the bound yields unknown, never a tail-derived total. Reuse the existing retry-on-changing-file policy, extended across the plan and ledger together (`probes.py:793-807`).
- *Database evidence.* There is no PostgreSQL client in `src` or `pyproject.toml` (Variant 2's search, repeated by the planner on 2026-12-22: the only hit is eval fixture text, `src/superclaude/cli/eval/suites/adversarial_merge_consistency.yaml:201`); the only database use is `sqlite3` at `src/superclaude/cli/review/telemetry.py:12`. PostgreSQL remains an owner decision (OD-1).

## 4. Progress contract

<!-- Source: Base (original), wire-field sentence -->
Names in backticks below are wire fields, meaning literal JSON keys, not UI labels. Names are camelCase inside the document; the sweep envelope stays snake_case. No percent is stored.

**Fields.**

<!-- Source: Base (original, modified) - field list merged per Change #10 from the base envelope, Variant 1 (opus:architect) Section 4 `basis`, `steps[]`, typed stage and `signals`, and Variant 2 (sonnet:analyzer) Section 4 `phase`; `maxAgeSeconds` deleted -->
- **Root:** `schemaVersion` (integer major version, 1), `producer {name, version}`, `projectKey` (stable project identity supplied by the scope adapter), `revision` (content identity of sorted normalized progress facts, excluding publication times; unchanged evidence yields the same identity), `generatedAt` (UTC publication time), `observedAt` (UTC end of input collection), `coverage` (`complete|partial`).
- **`project`:** `activeWorktrees`, `unknownWorktrees`, `omittedWorktrees`, `finishedOrIdleWorktrees`, `tasks {total, complete, open, blocked, ruled}`, `stageCounts`. Project task counts are sums of eligible known tasks, with partial coverage explicitly attached. Omitted means a discovered worktree excluded from this document for size; unknown includes unreadable or uncertain discovered worktrees. Undiscovered worktrees are represented by partial coverage, not a fabricated count.
- **`worktrees[]`:** `worktreeKey`, `label`, `active` (boolean or null), `stage {word, index, of}`, `basis`, `signals {retries, lastChangeAt}`, `steps[] {name, state}`, `packages[]`.
- **`packages[]`:** `packageKey`, `planRevision`, `sourceRevision`, `inputRevision`, `stage {index, of}`, `phase`, `state`, `reason`, `tasks {total, complete, open, blocked, ruled, retrying, unstarted}` or null, `spec {completed, total}` or null.
- **`state`** stays `ok|unknown|conflict|error`; specific causes go in `reason`: `plan-changed`, `source-changed`, `ledger-over-bound`, `ledger-truncated`, `ledger-nonconforming`, `orphan-complete`, `package-unbound`, `stage-unreadable`, `duplicate-task-id`, `unknown-task-id`, `unsupported-plan`.
- **`phase`:** `not-started|running|blocked|awaiting-final|complete|archived`.
- **`stage.word`** is a free string (live `stage: submit` in issue-1623, INV-008), cleaned and display only.
- `steps[]` and `spec` never enter `tasks`. Stages are labels, not weights in an overall percentage.

<!-- Source: Variant 2 (sonnet:analyzer), Round 2 C-011 dissent - recorded per the plan's "Changes NOT Being Made" row C-011 -->
Rejected alternative: Variant 2 proposed a generic `units[] {id, kind}` array so that a feed with no worktree (CI, a database) fits the wire format; it still disputed `worktrees[]` at the end of Round 2. V1 and V3 kept `worktrees[]` because this issue is a worktree dashboard, and the merge follows them.

**Compatibility rule.**

<!-- Source: Base (original, modified) - replaced per Change #11 (merge of base, Round 2 V2 response 10, Round 2 V3 C-013, Variant 2 R8) -->
Within `schemaVersion` 1 a reviewed edit may add an optional field (the additive rule of `snapshot.schema.json:4`). Removing, renaming or retyping a field, adding a required field, or adding a value to a closed enum (`state`, `phase`, `stage.index`) needs `schemaVersion` 2; the enum clause is this contract's own extension, not a copied rule. Producer output validates against the exact closed schema; a consumer validates only the fields it knows, ignores unknown fields and shows unknown enum values as raw text, and rejects an unknown major version for progress only, leaving session display intact. Unknown is JSON null plus a `reason`; this deliberately differs from the snapshot's string UNKNOWN (`snapshot.schema.json:4`) and is not attributed to it. The schema header says "PROPOSED, not an Orca contract", like `snapshot.schema.json:3`.

<!-- Source: Base (original) sentence on the reader; appended per Change #20 (C-027, A-010) -->
The existing sweep parser accepts envelope version 1 but currently reduces only selected fields, so passing through progress requires a deliberate reader change, not just publishing another JSON key (`sweepfile.py:280-314`). `SweepRead` gains a `progress` field with its own `schemaVersion` check; a bad progress object makes progress unavailable and leaves every other sweep fact intact.

**Example document.**

<!-- Source: Base (original, modified) - example replaced per Change #12 to match the Change #10 fields; spec worktree from Variant 1 (opus:architect), Section 4 example -->
Illustrative identities only; no report references.

```json
{
  "schemaVersion": 1,
  "producer": {"name": "superclaude sweep", "version": "example"},
  "projectKey": "example-project",
  "revision": "facts-7",
  "generatedAt": "2026-12-22T20:00:01Z",
  "observedAt": "2026-12-22T20:00:00Z",
  "coverage": "complete",
  "project": {
    "activeWorktrees": 2, "unknownWorktrees": 0, "omittedWorktrees": 0, "finishedOrIdleWorktrees": 0,
    "tasks": {"total": 4, "complete": 2, "open": 2, "blocked": 1, "ruled": 0},
    "stageCounts": {"spec": 1, "implement": 1}
  },
  "worktrees": [
    {"worktreeKey": "example-spec", "label": "example-spec", "active": true,
     "stage": {"word": "spec", "index": 1, "of": 3}, "basis": "artifact-presence",
     "signals": {"retries": 0, "lastChangeAt": null},
     "steps": [{"name": "seed-brief", "state": "present"}, {"name": "enrichment", "state": "present"},
               {"name": "merged-requirements", "state": "absent"}, {"name": "return-contract", "state": "absent"}],
     "packages": []},
    {"worktreeKey": "example-impl", "label": "example-impl", "active": true,
     "stage": {"word": "implement", "index": 2, "of": 3}, "basis": "ledger+plan",
     "signals": {"retries": 0, "lastChangeAt": null},
     "steps": [],
     "packages": [{
       "packageKey": "example-package", "planRevision": "plan-a", "sourceRevision": "source-a",
       "inputRevision": "inputs-b", "stage": {"index": 2, "of": 3}, "phase": "running",
       "state": "ok", "reason": null,
       "tasks": {"total": 4, "complete": 2, "open": 2, "blocked": 1, "ruled": 0, "retrying": 0, "unstarted": 0},
       "spec": null
     }]}
  ]
}
```

<!-- Source: Base (original) paragraph; adapter seam from Variant 1 (opus:architect), Section 4 - merged per Change #10 -->
The schema carries facts, not terminal glyphs, filesystem requirements or Orca session IDs. A ledger adapter and a future database adapter must produce the same facts. Source-specific locations stay inside adapters. The containing sweep file is transport, not a report-entry dependency; standalone validation needs none of its other fields. Adapter seam: one function per stage word or source, one task adapter; a new source is a new function plus a fixture, with no schema change.

### Producer rules

<!-- Source: Base (original, modified) - "Integrity and publication rules" renamed and introduced per Change #13 from Variant 1 (opus:architect) Section 4 file list, Variant 2 (sonnet:analyzer) parser placement, Round 2 V3 new evidence 1, 2, 4 -->
The producer is pure functions in a new `src/superclaude/contracts/progress.py` (the folder holds only `__init__.py` today): no process, no git, no write. The sweep calls it with its in-memory worktree facts, before the report reduction drops `changed_paths` and the activity flag (`report.py:1119-1141`, Round 2 V3 new evidence 4). No module under `cli/` imports a skill script (Round 2 V1 N-1, V2 N-5), so the producer re-implements the ledger regexes and a test pins them against the `ledger-grammar-block` text of `refs/ledger.md` (T3). Parity fixtures run through `unattended_report.py`, `archive_workspace.py` and the producer and compare task sets, done ids and pin verdicts; they record, not hide, two known differences: the archive helper accepts a completion with no start (`archive_workspace.py:366-389`), and the report helper loads its patterns from the archive helper (`unattended_report.py:508-521`), so grammar agreement is not independent proof.

<!-- Source: Base (original, modified) - rules 1, 2, 4 reworded per Change #14 (Round 2 V1 responses 2 and 5, V2 response 4) -->
1. **Plan validity.** A package is measured only when it is managed (front matter `schema: workflow-plan/1.2`, `refs/managed-workspace.md:7`; 62 of 108 to-do folders, Round 2 V2 response 4) and its plan has nonempty unique `_TASK_HEADING` matches. Research checkbox files, folders with no plan file and legacy `.dev/implement/<slug>/` ledgers show reason `unsupported-plan` with null counts. Duplicate headings and ledger ids outside the plan are `conflict`. A missing ledger with a valid plan means zero complete; an unreadable ledger means unknown.
2. **Bounded paired read.** Read the plan, the source, the managed contract and the ledger as one bounded input set with identity, size and modification checks before and after; retry once; a second change is `conflict`. Each input is limited to 2 MiB; over the bound the counts are unknown, reason `ledger-over-bound`, never taken from a tail.
<!-- Source: Variant 2 (sonnet:analyzer), Section 2 REQ-1099002 and T4-T6, with INV-004, INV-005, INV-006 - merged per Change #15 -->
3. **Ledger grammar, done, orphan, blocked.** Strict UTF-8, a terminating newline and legal grammar for every record; a cut last line gives unknown, reason `ledger-truncated`, never a new completion. Done is the REQ-1099002 rule. Orphan completion (INV-004), stated default with owner question OD-9: a `complete` line with no earlier `start` counts as done and adds to `unstarted`, matching the executor's resume (`refs/ledger.md:129-132`) and archive (`archive_workspace.py:386-389`); if the owner keeps the stricter rule, the package shows reason `orphan-complete` with the ids and never a lower done count without a reason. Blocked (INV-005): a task is blocked when its last task record after its latest `start` is a `blocked` verdict or a `halt`; a task whose last record is a `retry` line (step `open`, `revert` or `review`, `refs/ledger.md:108`) counts as `retrying`, not blocked. Nonconforming ledger (INV-006): a line that matches no grammar pattern gives reason `ledger-nonconforming` with the first bad line number and no counts. Measured rate: 4 of 35 to-do ledgers on 2026-12-22 (INV-006); the owner decides (OD-10) whether lines shaped `T<id>-<suffix>:` are ignored, as the executor's last-line-only check (`refs/ledger.md:127`) effectively does.
<!-- Source: Base (original, modified) - rule 4 reworded per Change #14 -->
4. **Pins.** Before the first `T<id>: start`, a differing hash is a legal re-pin (`refs/managed-workspace.md:44`); the reader never appends a pin. After the first start, the latest pin must equal both the plan hash and the source hash (`archive_workspace.py:344-352`), else `conflict` with reason `plan-changed` or `source-changed`, null counts, and never an old numerator over a new denominator.
<!-- Source: Base (original, modified) - "of a nonempty plan" added for consistency with REQ-1099002 (Change #5, X-016) -->
5. **Consistency.** Keep task counts consistent: `complete + open = total`, `blocked <= open`, `complete <= total`. Task completion does not establish final-review validity or archive readiness. Derive stage 3 from all tasks of a nonempty plan complete; display `review/closeout`, not `finished`.
<!-- Source: Base (original, modified) - dedupe key aligned with REQ-1099004 grouping (Change #7; base weakness "different plan hashes count twice") -->
6. **Duplicates.** Deduplicate project tasks by logical package first (project, `packageKey`), then compare plan, source and facts, as REQ-1099004 states. Shared packages with identical normalized facts count once; shared identities with different facts are excluded and mark coverage partial. Do not choose an owner by freshest wall-clock time. Distinct active packages in one worktree sum task counts; spec-only work adds a written count, not task units.
<!-- Source: Variant 2 (sonnet:analyzer), publication facts, with Round 2 V3 responses 2 and 12 - merged per Change #16; base rule 7 withdrawn by its own advocate -->
7. **Publication.** Publication keeps the existing writer: the sweep creates `latest.json` once by hard link, then rewrites it in place under an exclusive `flock` with a backup and restore on failure (`src/superclaude/cli/sweep/commands.py:299-351,400-413`), because a replace would detach a viewer that already opened the file. The progress producer adds no lockfile, no temporary file and no rename. Durability after a killed process is not claimed; tests check failure recovery of the existing writer.
8. **Consumer.** A consumer accepts only whole validated documents, keeps the last good one on read failure, marks it stale at once and labels its age, and never merges fields of two revisions. Within one observer session an older `observedAt` than the last accepted one is not shown as newer; no cross-restart rollback protection is claimed (Round 2 V3 response 12). No progress evidence is a neutral unknown row. A clock more than 30 s ahead is an error.
<!-- Source: Base (original) - rules 9 and 10; path made relative per Change #2 -->
9. **Repeatability.** Repeated sweeps over identical facts yield identical count values and content revision. New publication timestamps do not make old task evidence newer. A crash before task-end evidence leaves the task open on the next sweep; the progress producer never repairs or writes the ledger.
10. **Single writer.** Two writers to one ledger are outside the current protocol: it explicitly requires one invocation and has no lock (`refs/ledger.md:149`). Reject observable corruption or changing reads. Valid-looking concurrent appends cannot reliably be detected by a reader; this design must not promise otherwise.
<!-- Source: Round 2 A-008 rows and INV-007 - inserted per Change #17 -->
11. **Bounded reads and stage-file guard.** Plan and source hashing and the full ledger parse run only for bound packages, inside the sweep's 90 s budget (`probes.py:190-196`) and the 100 s module limit (`module.py:411`); on budget exhaustion the remaining worktrees are `unknown` with coverage `partial`. `stage.md` and `stage.done` are opened with `O_NOFOLLOW` and `O_NONBLOCK`, only when `S_ISREG`, inside the worktree root, reading at most 256 bytes; only the first line is used and it must match `^stage: [a-z][a-z-]{0,31}$`, else the word is null with reason `stage-unreadable` (the guard pattern of `sweepfile.py:160-193`; `src/superclaude/cli/issue_pipeline/discover.py:286` opens no file, so its guards are not enough). The reader takes `stage.md`, else `stage.done` (`docs/designs/issue-watcher-status-pipelines.md:198`).
<!-- Source: invariant probe INV-003 - inserted per Change #18; replaces the base 256 KiB reserve -->
12. **Sweep-file size budget.** Before writing, the sweep measures the whole serialized `latest.json` and keeps it under a budget below `SWEEP_FILE_MAX_BYTES` (`sweepfile.py:26`; for example 1.75 MiB). Over budget, it drops progress worktrees first, counted in `omittedWorktrees` with coverage `partial`, then reduces the existing per-worktree `packages` list, never the session rows, and never truncates JSON. Evidence: the live `/home/coder/workspaces/IronClaude/.dev/sweeps/latest.json` measured 1,229,720 bytes (59 % of the 2 MiB cap), its `worktrees` key alone 643,316 bytes; the writer has no size check (`sweep/commands.py:400`); the reader drops the whole file over the cap (`sweepfile.py:191-192`).
<!-- Source: invariant probe INV-013 - inserted per Change #19 -->
13. **Quiet ticks.** The `progress` key is not added to `WATCH_CONSUMED_FIELDS`, or it enters the fingerprint only through `revision`, never through `generatedAt` or `observedAt` (`contract.py:50-73,137`); a test asserts two ticks over unchanged facts stay quiet (T27).

## 5. Dashboard placement and UI

<!-- Source: Round 2 debate, all three advocates (A-009, C-019) - placement replaced per Change #22; base sentences on questions, session capacity and view.py kept -->
**Placement.** Framed screen: progress lines go inside the existing OBSERVATION pane, after the changes line (`render.py:1205-1210`); no new frame, because a frame costs two border rows (`FRAME_ROWS = 2`, `render.py:238`) and `_framed_ledger` returns `None` under its capacity test (`render.py:1222-1224`), which falls back to the plain screen (`render.py:1427-1436`). Plain screen: the same lines are added to `head` after the changes line (`render.py:1283`). Do not insert a duplicate bar into every session row.

Progress never hides required questions or the selected session. Existing question priority reserves a session row under pressure (`render.py:1318-1339`); keep that rule. Existing session capacity is calculated from header/footer reservations, so include progress rows in that reservation (`render.py:1148-1155`). The view currently carries session row collections and sweep freshness, not a worktree progress collection; add a separate typed collection (`view.py:373-427`).

<!-- Source: Base (original, modified) - base row bullets reduced to the row structure; Row 2 and the Tab/arrow sentences deleted per Change #23; examples moved to the mock-ups of Change #24 -->
- **Rows.** The band is one project row followed by worktree rows, one row per worktree, as the mock-ups below show.
<!-- Source: Variant 1 (opus:architect), Section 5 columns, and Variant 2 (sonnet:analyzer) width mocks - merged per Change #24; base accessibility note kept -->
- **Width classes and columns.** Classes: short 80-115, line 116-159, full 160+ (`terminal.py:21-24`). Columns: indent 2, label 24 cells cut with the house truncate glyph (`terminal.py:32`), stage 13, bar 10 / 14 / 20 cells, measure 15; signals take the rest and drop first. At 80 columns 2+24+1+13+1+10+1+15 = 67 cells, leaving 13. Never truncate the fraction or state; full identity and reason appear in the inspector.
- **Glyphs and text alternative.** Use monochrome `#` and `-`, explicit state words and numeric labels. No color palette or pointer hover is required for this terminal-only proposal. The list plus exported values serves as the text alternative. A Unicode form may use the existing `block` glyph and one new `bar_empty` glyph (`terminal.py:35`).

Mock-ups (illustrative identities; exact cells are checked by the golden tests):

```
80:  PROJECT 3 active  [#####-----]  5/10 tasks  open 5  blocked 1  +1 more
       issue-1374              stage 2/3      [######----]   3/5 tasks
       issue-1099              stage 1/3      [#####-----]   2/4 milestones
116: PROJECT 2 active +?  [#######-------]  5/10 known tasks  open 5  blocked 1  known 2/3  awaiting final 0  age 40s
       issue-1374              stage 2/3      [########------]   3/5 tasks    1 blocked  retries 1  20m
       issue-1301              stage 2/3      plan changed
160: PROJECT 2 active +?  [##########----------]  5/10 known tasks  open 5  blocked 1  known 2/3  awaiting final 0  age 40s
       issue-1374 +2 pkgs      stage 2/3      [############--------]   3/5 tasks    1 blocked  retries 1  last change 20m
       issue-1099              stage 1/3 spec [##########----------]   2/4 milestones  basis artifact-presence
```

<!-- Source: Base (original, modified) - display bullet replaced per Change #25 (C-024, C-025, X-016) -->
- **Order and states.** Order: blocked rows first, then stage index, then stable identity (`worktreeKey`, not cleaned text); never by ratio, so rows do not jump at each task end. Filled cells = floor(width x complete / total); percent = floor(100 x complete / total), computed, never stored. A known reason replaces the bar and the counts with its words (`plan changed`, `source changed`, `ledger too large`, `ledger nonconforming`, `package unbound`), because Producer rule 4 gives these states null counts; `n/?` appears only when the ledger is valid and the plan total alone is unknown. [orchestrator consistency fix NC-2] Unknown with no reason shows `unknown`. An empty or headingless plan is unknown, not `0 tasks`. A project with 0 active worktrees shows `0 active` and no percent. Stale keeps the last fraction with `stale` beside it. Partial coverage labels the fraction `known tasks`.
<!-- Source: Variant 1 (opus:architect), Section 5 height formula, with INV-009 - merged per Change #23 -->
- **Height budget.** Progress rows shown = min(wanted, capacity without progress minus the rows the ledger needs), where "the rows the ledger needs" uses the same test as `render.py:1223` (`min(MIN_LEDGER_ROWS, max(len(view.visible_rows), 1))`), computed separately for the framed and the plain path, after footer, question minimum, session title and heading. Every progress item is clipped to the pane's inner width: one screen line per item, never wrapped (text in that pane otherwise goes through `_wrapped`, `render.py:319-320`). Budget 0: no band, nothing else changes. Budget 1: project row only. Budget n ≥ 2: project row plus n-1 worktree rows; hidden worktrees show as `+k more` on the project row. No new focus mode or key in v1; no scrolling promise; the snapshot export carries every row; reachability of hidden rows is a recorded follow-up.
<!-- Source: Base (original) -->
- **Small terminals.** Below 80 columns or in the existing too-small mode, retain the current fallback; no progress rows are promised there. Current fallbacks are explicit early returns (`render.py:1264-1274`).
<!-- Source: Round 2 A-016 rows (V1, V2, V3 response 11) - inserted per Change #21 -->
- **Clean text.** Every file-derived string (labels, branch names, package ids, stage words, reasons) passes `sanitize` (`sanitize.py:15-48`) before width calculation and rendering; the raw identity (`worktreeKey`, `packageKey`) is kept apart so cleaning cannot merge two records.
<!-- Source: Variant 1 (opus:architect), Section 2 REQ-1099001 and Section 5 export - merged per Change #26 -->
- **Display switch.** The band appears whenever the sweep group is shown (`show_sweep`; `observe/commands.py:272` passes `True`); no new default-off switch. A golden test keeps the screen with the sweep group off byte-identical to the release-1 surface (`view.py:1331-1335`; `tests/observe/golden_release1_surface.json`).
- **Snapshot export.** `snapshot.schema.json` gains an optional root `progress` holding the same document unchanged; the root is closed (`additionalProperties: false`, line 6), so the field must be declared; `schemaVersion` of the snapshot stays 1.
<!-- Source: invariant probe INV-011 - inserted per Change #20 -->
- **Finding the sweep file.** Stated default (INV-011): when no sweep folder is found from the current folder, the observer also looks at the main checkout of the current repository, found by reading the worktree's `.git` pointer file with a byte cap as `scope.py:15,84-87` does (`src/superclaude/cli/sweep/scope.py`), never by running git (`sweepfile.py:3-4`). Today the observer looks only in the current folder and the folders above it (`sweepfile.py:120-137`, `collector.py:262,278`). Alternative recorded: require `--sweep-dir` inside a worktree and say so in the help text.

## 6. Compact KPIs

<!-- Source: Base (original) -->
All KPIs, meaning short written measures, come from the same validated progress document as the bars, not independent counters.

<!-- Source: Base (original, modified) - table merged per Change #27 from the base table and the Variant 1 (opus:architect) and Variant 2 (sonnet:analyzer) Section 6 tables -->
| Label | Definition | Data source |
|---|---|---|
| Active | Known-active worktrees (REQ-1099001); add `+?` when coverage is partial or `unknownWorktrees` > 0 | `project.activeWorktrees`, `project.unknownWorktrees`, `coverage` |
| Tasks done/total | Sums over known packages; labelled `known tasks` under partial coverage | `project.tasks.complete`, `project.tasks.total` |
| Open | Total minus complete; includes not-started and blocked tasks | `project.tasks.open` |
| Blocked | Producer rule 3; a subset of Open, not another addition to it | `project.tasks.blocked` |
| Known | Fully measurable active worktrees over active plus unknown worktrees | Package `state` and null `tasks` in `worktrees[]` |
| Awaiting final | Bound packages with all tasks complete and no `FINAL:` | `packages[].phase` = `awaiting-final` |
| Last change | Age of the newest ledger modification time; worktree rows only (ledger lines carry no time, `refs/ledger.md:33-35`) | `worktrees[].signals.lastChangeAt` |
| Retries | Count of `retry` lines; worktree rows only | `worktrees[].signals.retries` |

At 80 columns the project row shows Active, done/total, Open, Blocked; Known, Awaiting final and age join at 116 columns and wider.

<!-- Source: Base (original, modified) - age sentence kept; its stale clause now points at REQ-1099003 because `maxAgeSeconds` was deleted (Changes #6, #10) -->
Age is a freshness label beside Known, not a productivity score: current time minus `observedAt`; the stale state follows REQ-1099003 (the observer's sweep age and `--sweep-max-age`), not this age. Do not display velocity, estimated finish time, percent of effort or issue/PR throughput; the proposed inputs do not measure those.

## 7. Spec-stage sub-progress

<!-- Source: Base (original, modified) - seed-brief citation kept; stage meaning now points at REQ-1099002 per Change #5 -->
The stage index and its evidence rules are those of REQ-1099002 (default, OD-7). Stage 3 is review or closeout; never infer that it means merged or released. The seed brief says there is no machine-readable spec sub-stage source today (`.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/seed-brief.md:29`).

<!-- Source: Variant 1 (opus:architect), Section 7, with Round 2 resolutions of all three advocates (C-029, X-005, A-014) - replaced per Change #28 -->
**v1 spec measure.** Four brainstorm artifact milestones, `basis: artifact-presence`, from `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`:

1. `seed-brief.md` (`SKILL.md:170`);
2. at least one regular file in `enrichment/` (`SKILL.md:205`);
3. `merged-requirements.md` (`SKILL.md:308,317`);
4. `return-contract.yaml` (`SKILL.md:337`).

- The row says `milestones`, never a percent of effort, and the count never proves a wave succeeded.
- **Binding.** The folder binds to a worktree only through that worktree's `changed_paths`, then through an explicit `issue-<N>-` part of the folder name with N from the worktree's issue; several matches or none give unknown; never the lexically greatest name, because `.dev/brainstorms` is tracked (Round 2 V2 N-3).
- **Missing milestones.** Stated default, owner question OD-12: count present artifacts only; an earlier missing artifact with a later one present shows `missing` and is not counted. V1 and V2 in Round 2 proposed counting it as `skipped`; V3 Round 2 new evidence 3 (`SKILL.md:188-205,308-317,337-345`) showed a later file does not prove a deliberate skip.
- **Other routes.** Other spec routes (`/sc:workflow`, `/sc:design`) show unknown sub-stage progress in v1, so REQ-1099002 is met for the brainstorm route only; that limit is OD-12.

<!-- Source: Base (original, modified) - base `spec-progress.json` writer design moved to an owner-gated later option per Change #28; wave marker S2 from Variant 2 (sonnet:analyzer), Section 7 -->
**Later option (owner-gated, OD-3).** Two writer designs are recorded and not planned for v1, both needing edits to the spec skills and their `plugins/superclaude/` mirrors:

- *Spec-progress record (base design).* One `spec-progress.json` beside the selected specification source (a new filename, not an existing file). The spec process declares its whole ordered list of sub-stages before completing the first; each update carries an increasing generation and is written only against the expected generation, so a stale writer fails with conflict; retrying the same desired state for the same spec revision is a no-op; changing the list or revision resets unchecked states to pending; a valid tasklist takes precedence over the record; an absent or malformed record shows unknown, not `0/3`.
- *Wave marker (Variant 2 option S2).* Each spec skill appends one line such as `wave=2A state=done total=6` at wave exit; exact, but it edits `sc-brainstorm-protocol`, `sc-workflow-protocol` and possibly `/sc:design` (UNVERIFIED).

## 8. Risks and open questions

<!-- Source: Base (original, modified) - restructured with risk ids per Change #29 from the base bullets, Variant 1 (opus:architect) Section 8, Variant 2 (sonnet:analyzer) Section 8 R1-R8 and the invariant probe measurements -->
- **R1 Evidence limits.** The debate files read the code in excerpts of at most 80 lines; no runtime tests were run. Legacy plan formats and plan parsers beyond `unattended_report.py` and `archive_workspace.py` remain UNVERIFIED. The invariant probe did not check live screen rendering, run time against the 90 s budget, or whether the host cron line runs; its sweep-file sizes are from one live file at 2026-12-22T21:05:05Z, and the 100-worktree figure is a straight-line projection, not a measurement.
- **R2 Grammar drift across three parsers.** The done rule exists in `unattended_report.py`, `archive_workspace.py` and the new producer. Completion is not a count of `complete` strings: the grammar allows accepted non-compliant completion and repeated re-review completion, and later blocks or starts invalidate acceptance (`refs/ledger.md:60-86`). Mitigation: the grammar pin test T3 and the parity run T31 (Producer rules).
- **R3 Freshness depends on an uninstalled host line.** The sweep runs only when the host cron line for `engine tick` runs, and no command installs it (`engine/cli.py:3`). Without it progress is only as fresh as manual sweeps (OD-4).
- **R4 Sweep-file size.** The live `latest.json` is already 1,229,720 bytes against the 2 MiB cap, and the reader drops the whole file over the cap (INV-003). Mitigation: Producer rule 12 and T26.
- **R5 Nonconforming ledgers.** 4 of 35 to-do ledgers hold a line outside the grammar and would show `ledger nonconforming` for the rest of their life (INV-006, OD-10).
- **R6 Pin mismatches (corrected).** Only 3 of 35 ledgers have a latest pin that differs from the plan or source on disk (Round 2 V2 response 5, INV-016), not 14 of 35.
- **R7 Orphan completions.** 4 tasks in 2 of 35 ledgers are `complete` with no `start` (INV-004); the shown count depends on OD-9.
- **R8 Activity evidence.** Stage files persist (28 of 30 worktrees, INV-001), and the locator binds only 2-4 of 63 `source.md` files (Round 2 V1 N-2, V2 N-4), so many worktrees rest on `changed_paths` alone (OD-8).
- **R-commit Committed between tasks.** Under `--commit-tasks`, work committed between tasks without a locator line drops out of the active count until the next `start` (INV-010).
- **R9 Single writer per ledger.** Two valid-looking concurrent ledger writers can produce misleading facts even when reads are stable; the protocol has no lock (`refs/ledger.md:149`). Keep the single-writer precondition explicit; adding writer exclusion is a separately approved protocol change, not a guarantee provided by this reader.
- **R10 Meaning of a full bar.** Current package records expose final-marker and active/state information but no task counts (`models.py:329-347`); extending them must not change existing cleanup classifications. A 100 % task bar grants no permission to archive, close terminals, commit or merge, and stage 3 is review or closeout, never finished.
- **R11 Replaced plans.** A repair placed as a new package starts at 0/N, so the bar for the same issue drops back (Variant 2 R5).
- **R12 Legacy and unsupported plans.** First implementation scope is managed packages with pinned plans. Legacy or unsupported plan formats stay visible with unknown counts; whether supporting them is required before rollout is OD-11.

## 9. Owner decisions

<!-- Source: Base (original, modified) - replaced per Change #30 by one list merged from base decisions 1-5, Variant 1 (opus:architect) D1-D5, Variant 2 (sonnet:analyzer) D1-D6 and the invariant probe -->
None of these is answered; recommendations are not consent. Each line says what each answer does. A "default" below is the behaviour this specification describes until the owner answers; it is not an owner answer.

| Id | Decision | What each answer does |
|---|---|---|
| OD-1 | Central PostgreSQL database | No (recommended): keeps files only. Yes: adds a database server, credentials, a client library (the package's first) and a writer inside `/sc:implement`. |
| OD-2 | New per-task write at task end | No (recommended): keeps the ledger line as the only record. Yes: edits `/sc:implement` and its mirror and creates a second record that can disagree. |
| OD-3 | New spec-record writer (`spec-progress.json` or a wave marker, section 7) | No in v1 (recommended): non-brainstorm routes stay unknown. Yes: edits the spec skills and their mirrors. |
| OD-4 | Host timer | Who installs and owns the `engine tick` cron line (no command installs it), and which stale figure wins, engine health 600 s or observer 1200 s. Without the timer, progress is only as fresh as manual sweeps. |
| OD-5 | Any other new running service (file watcher, separate timer) or the observer deriving on its own cycle | No (recommended): the reader keeps its one-local-file rule. Yes: changes that rule. |
| OD-6 | Item scope | Tasks only (recommended): issue and pull-request counts stay out of every percentage. Also issues and pull requests: adds unlike units to the roll-up. |
| OD-7 | Stage meaning | The three product stages (default), positive evidence for stage 1, and whether `research` counts as stage 1 (V1 and V2 Round 1 gave it index null). Another meaning changes REQ-1099002 and section 7. |
| OD-8 | Activity | Whether a recent stage-file change counts as active and for how long, and whether finished or idle worktrees get their own count (default `finishedOrIdleWorktrees`) or go under unknown. |
| OD-9 | Orphan completion | Count as done with `unstarted` (default), or keep the stricter rule with reason `orphan-complete`. |
| OD-10 | Nonconforming ledger lines | Unknown (default), or ignore `T<id>-<suffix>:` lines. |
| OD-11 | Coverage at rollout | Unknown rows for legacy and unsupported plans (default), or support them first. |
| OD-12 | Spec-route scope | Brainstorm-only milestones in v1 (default), and the `missing` (default) against `skipped` rule. |
| OD-13 | The triage line "Needs a decision from the owner first: yes" (`.dev/issues/1099/issue-summary.md:12`) | Written by an agent and checked by no person. Does it mean OD-1, or something else? |

## 10. Test plan

<!-- Source: Base (original) opening -->
Tests below are required future checks, not executed results. Build fresh temporary managed packages in `tmp_path`; do not restore or depend on the issue's removed example package. Use ledger grammar examples as fixture syntax, including user-accepted completion and repeated re-review (`refs/ledger.md:44-86`).

<!-- Source: Base (original, modified) - table replaced per Change #31 by ids T1-T31 merged from Variant 1 (opus:architect) F1-F10, Variant 2 (sonnet:analyzer) T1-T16, base failure rows and invariant-probe fixtures; atomic-replace and kill-before-rename rows dropped -->
| Id | Fixture or injected event | Required result |
|---|---|---|
| T1 | 4 plan tasks; 2 complete, 1 blocked, 1 untouched | 2/4, open 2, blocked 1; repeat collection unchanged |
| T2 | Re-review writes a duplicate `complete` | Counts once |
| T3 | Producer regexes against the `ledger-grammar-block` of `refs/ledger.md` | Pin test passes; any drift fails |
| T4 | Task completed, then a new `start` | Reopened task is not done |
| T5 | Orphan `complete` (copy of `TASK-WF-addMuseEmber10To-20261209-032024` T26-T28) | Per the OD-9 default: done, added to `unstarted` |
| T6 | `blocked`, then Ruling, then `complete` | Counts done and adds to `ruled` |
| T7 | Cut last line | Unknown, reason `ledger-truncated`; no invented completion |
| T8 | Nonconforming line (`T28-followup: ...`) | Reason `ledger-nonconforming` with the line number |
| T9 | `blocked`, then `retry` | Counts as `retrying`, not blocked |
| T10 | Plan hash differs from the pin before the first `start` | Legal re-pin; counts shown |
| T11 | Plan or source changes after the first `start` | `conflict`, null counts |
| T12 | Empty or headingless plan | Stage index null, unknown counts |
| T13 | Checkbox research file | Reason `unsupported-plan` |
| T14 | Ledger over the 2 MiB bound | Unknown, reason `ledger-over-bound`; never a tail count |
| T15 | Diff of `src/superclaude/skills/sc-implement-protocol/` | Empty for this feature |
| T16 | `open` and `os.scandir` wrapped; AST scan of the producer | Every path on the allowlist; no import from the sweep report, the observer or a skill folder |
| T17 | Same inputs with no sessions, report entries or work-report output | Same document facts |
| T18 | Two worktrees share one package, first equal then divergent | Counted once when equal; excluded with `conflict` and coverage `partial` when divergent |
| T19 | Two bound packages in one worktree | Counts summed; label shows `+2 pkgs` |
| T20 | `issue-1454` shape: stage `implement`, no `.dev/tasks` change, branch merged | Not active |
| T21 | `--commit-tasks` run stopped at Q8a with a locator line | Stays active |
| T22 | Stage `implement` with no bound package | Index null, reason `package-unbound` |
| T23 | `stage.md` as FIFO, symlink, over 256 bytes, bad first line, and `stage: submit` | Guarded reads; `stage-unreadable` for the bad cases; `submit` shown as a free word |
| T24 | Brainstorm milestones: all present, missing-earlier, two matching folders | Count of present; `missing` not counted; unknown for two matches |
| T25 | Schema: the example document; an unknown field and enum value; `schemaVersion` 2 | Example validates; consumer tolerates the unknown field and value; version 2 rejected for progress only |
| T26 | 100-worktree sweep file | Stays under the budget and is read by the observer |
| T27 | Two ticks over unchanged facts | Ticks stay quiet |
| T28 | Observer started in a worktree with the sweep folder only in the main checkout | Finds the main-checkout sweep folder |
| T29 | Goldens on both paths at 80x10, 116x24, 160x40 and heights 8, 12, 16, 24, 40, ASCII mode; an 80-column label that would wrap | Bounds hold; the label is clipped to one line |
| T30 | Sweep group off | Byte-identical to the release-1 golden |
| T31 | Parity run against `unattended_report.py` and `archive_workspace.py` | Same task sets, done ids and pin verdicts; the orphan difference recorded |

<!-- Source: Variant 1 (opus:architect) Section 10 test-file bullets and Variant 2 (sonnet:analyzer) Section 10 - merged per Change #31 -->
File map:

- `tests/test_progress.py` (new): T1-T25, T31.
- `tests/sweep/test_report.py`: `progress` key additive, earlier keys unchanged.
- `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py`: new reads allowed, no writes.
- `tests/observe/test_sweepfile.py`: T25 consumer side, T26, T28.
- `tests/observe/test_view.py`: band data from `SweepRead.progress`.
- `tests/observe/test_render.py` and `tests/observe/test_height_budget.py`: T29, T30.
- `tests/observe/test_snapshot_schema.py`: snapshot with and without root `progress`.
- The file for T27 is UNVERIFIED (the sweep module tests were not opened).

<!-- Source: Base (original, modified) - closing sentence kept without the parser-reuse decision, which the Producer rules now settle (Change #13) -->
This design stage adds no test runner command or new service. Live UI rendering and the existing writer's failure recovery remain untested until the implementation checks above run.

## 11. Invariant resolutions

<!-- Source: invariant probe (invariant-probe.md), table and "What to add to the merged specification" - appended per Change #32 -->
The Round 2.5 invariant probe left 14 items unaddressed. Each is now stated in this specification. "Owner" marks a stated default that waits on an owner decision.

| Id | Severity | Requirement the spec now states | Where | Fixture |
|---|---|---|---|---|
| INV-001 | HIGH | A stage file proves only that a worktree had an issue stage; stage-file-only or finished worktrees count in `finishedOrIdleWorktrees` (owner: OD-8) | REQ-1099001 | T20 |
| INV-002 | HIGH | Stage 1 needs positive evidence; `plan`, `implement` or `debug` with no bound package is index null `package-unbound`; `done/` packages stay bound at stage 3 `archived` (owner: OD-7) | REQ-1099002 | T22 |
| INV-003 | HIGH | Whole sweep file kept under a budget below the 2 MiB cap; progress dropped first, then `packages`, never session rows | Producer rule 12 | T26 |
| INV-004 | MEDIUM | Orphan `complete` counts as done with `unstarted`, or reason `orphan-complete` (owner: OD-9) | Producer rule 3 | T5 |
| INV-005 | MEDIUM | Blocked is a last `blocked` or `halt` after the latest `start`; a last `retry` is `retrying` | Producer rule 3 | T9 |
| INV-006 | MEDIUM | A nonconforming line gives `ledger-nonconforming` with its line number (owner: OD-10) | Producer rule 3 | T8 |
| INV-007 | MEDIUM | Guarded open of `stage.md` and `stage.done`, 256-byte cap, first-line pattern | Producer rule 11 | T23 |
| INV-009 | MEDIUM | One screen line per progress item, clipped; budget uses the `render.py:1223` test | Section 5, Height budget | T29 |
| INV-010 | MEDIUM | A locator-tied package stopped between tasks stays bound | REQ-1099001 | T21 |
| INV-011 | MEDIUM | Observer also looks in the main checkout, or `--sweep-dir` is required | Section 5, Finding the sweep file | T28 |
| INV-008 | LOW | `stage.word` is a free string, display only | Section 4, Fields | T23 |
| INV-012 | LOW | One stale clock: the band uses the observer's sweep age from `collected.end` | REQ-1099003 | Fixture with `observedAt` 100 s before `collected.end` |
| INV-013 | LOW | `progress` never changes the quiet-tick fingerprint except through `revision` | Producer rule 13 | T27 |
| INV-014 | LOW | The main checkout is read like any worktree and labelled `main checkout` | REQ-1099001 | Fixture with a package change in the root checkout |

INV-015 to INV-025 were already addressed in the debate and need no new requirement.

## 12. Debate record

<!-- Source: base-selection.md metadata and margin analysis, invariant-probe.md summary - appended per Change #33 -->
Three variants (opus architect, sonnet analyzer, haiku backend) were debated over two rounds. Convergence reached 1.0 on 73 points (51 unanimous, 22 by majority). Combined scores of the top two were 0.0045 apart, inside the 0.05 tiebreaker window; the base `haiku:backend` was chosen on debate wins (14 against 11 and 7). The Round 2.5 invariant probe found 25 items, 14 unaddressed (3 HIGH, 7 MEDIUM, 4 LOW), resolved in section 11; it also showed the stage-1 rule and the `units[]` against `worktrees[]` shape were not truly agreed. Owner decisions OD-1 to OD-13 remain open; no person has answered any of them.
