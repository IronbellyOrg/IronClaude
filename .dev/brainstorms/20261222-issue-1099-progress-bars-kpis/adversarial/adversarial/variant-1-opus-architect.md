---
variant: 1
model: opus
persona: architect
issue: 1099
---

# Issue 1099 progress bars and KPIs: requirements specification (variant 1, architect)

## 1. Summary and recommendation

- Recommend: derive progress at read time from files that already exist (the task ledger `progress.md`, the plan file, `.dev/issues/<N>/stage.md`, the brainstorm folder). No new end-of-task write, no new service, no database.
- One pure producer library (`superclaude.contracts.progress`, a new module) builds a versioned progress document. The existing sweep job calls it where it already visits every package ledger (`src/superclaude/cli/sweep/probes.py:903-905`) and carries the document as a new additive key `progress` in its JSON v1 file `latest.json`, which the observer already reads every cycle (`src/superclaude/cli/observe/collector.py:387`).
- Evidence that read-time totals work: in 3 of 3 checked done packages the plan file's SHA-256 equals the ledger's `PLAN:` pin, and the count of `## Task <n>` headings equals the count of distinct task ids with a `complete` line (14/14, 8/8, 6/6; see section 10).
- The ledger's verdict line already is the end-of-task record REQ-1099003 asks for (`src/superclaude/skills/sc-implement-protocol/refs/ledger.md:41-60`), so the implement protocol stays unchanged.
- Extension scaffolding: the contract knows only stages and `{done, total}` measures; each evidence source is one adapter function, so a later source (a database, another tool's feed) is added without a contract change.
- Cost of the choice: freshness is bounded by the sweep cadence (10 minutes per the comment at `src/superclaude/cli/observe/commands.py:103`). If that is too slow, the observer calls the same library on its own 15 s cycle (option f below) with no contract change.

## 2. Requirements

### REQ-1099001: TUI first; each active worktree's progress is shown

- Design: a progress block in the observer between the counts strip and the session ledger: one row per active worktree plus one project row (section 5). Shown only when the sweep group is on (`show_sweep`), so the surface with the sweep off stays byte-for-byte as `build_view` promises (`src/superclaude/cli/observe/view.py:1331-1335`).
- Active worktree: a sweep `worktrees[]` entry (`src/superclaude/cli/sweep/report.py:1119-1142`) that has a `stage.md` with a stage word, or a package in `.dev/tasks/to-do/` whose ledger has no `FINAL:` line (`probes.py:810-822`).
- Acceptance check: a fixture sweep file with 3 active worktrees at 160x40 gives `screen_lines` (`src/superclaude/cli/observe/render.py:1250`) exactly 3 worktree progress rows and 1 project row; with `show_sweep=False` the output equals the existing golden output.

### REQ-1099002: spec shows stage 1 of 3 plus its sub-stages; with a tasklist, done over total

- Design: stage index from `stage.md` (`spec`=1, `plan`=2, `implement`=3, of 3). Spec sub-stages are 4 brainstorm artifacts (section 7). Once a tasklist exists (a to-do package whose plan file has at least one `## Task <n>` heading), the measure is tasks: `done` = distinct ids whose latest verdict line is `complete`; `total` = count of `^## Task [0-9]+` headings in the plan file the ledger header names after `source:` (`ledger.md:17-19`).
- Acceptance check: fixture A (stage spec, seed brief and enrichment present) renders `spec 1/3` and `2/4`; fixture B (plan with 3 task headings, ledger with T1 complete, T2 blocked) renders `1/3 tasks`.

### REQ-1099003: updated at the end of each task, available at intervals

- Design: no new write. The end-of-task record is the existing verdict line `T<id>: complete|blocked verdict=...` (`ledger.md:43-47`). The sweep derives counts on each run; the observer re-reads `latest.json` each cycle (default 15 s, `commands.py:408`). Staleness uses the sweep's existing age text (`view.py:574-608`), not a second clock.
- Acceptance check: appending one `complete` line for a new id to a fixture ledger and running the producer again raises `done` by exactly 1; the producer writes no file (run against a read-only temporary directory).

### REQ-1099004: local-project bar: active worktree count, known open and completed items

- Design: roll-up = sums over active worktrees of task `done` and `total`; `open = total - done` only where `total` is known; worktrees with unknown total are counted in `unknownWorktrees`, never guessed. Items are ledger tasks only in version 1 (issues and pull requests: section 8).
- Acceptance check: worktrees at 3/5 tasks, 0/2 tasks and spec (no tasklist) give a project row containing `3 active` and `3/7 tasks`, and the document has `project.tasks = {done: 3, total: 7}`, `project.unknownWorktrees = 0`, `project.stageCounts.spec = 1`.

### REQ-1099005: brainstorm placement, KPIs, storage, centralization

- Design: sections 3, 5, 6 and 9. PostgreSQL and any running service are owner decisions (section 9), not planned.
- Acceptance check: each of the four storage options the issue names has a row in the section 3 table with all five comparison columns filled.

### REQ-1099006: versioned, declarative, source-agnostic contract; no report entries, no work report skill

- Design: JSON Schema `progress.schema.json`, `schemaVersion` const 1, with the additive-only rule copied from the observer snapshot schema (`src/superclaude/cli/observe/snapshot.schema.json:4`). The producer has a closed input allowlist (ledger, plan file, `stage.md`, brainstorm folder) and opens nothing else.
- Acceptance check: (1) every fixture document validates against the schema; (2) a test wraps `open` and `os.scandir` during production and asserts every path matches the allowlist; (3) an AST import scan of the producer finds no import from the sweep report, the observer or any skill folder.

## 3. Storage and update options compared

| Option | Freshness | New services to run | Failure modes | Fit with sweep and ledger | Effort |
|---|---|---|---|---|---|
| (a) Derive at read time from ledger + plan file (+ `stage.md`, brainstorm folder), run inside the sweep | Sweep cadence: 10 min per `commands.py:103`; stale flag at 1200 s (`commands.py:104`) | None | Plan edited after first task: detectable, since the `PLAN:` pin hash then differs from the plan (`ledger.md:247`); ledger over 1 MiB: the sweep reads only its tail (`probes.py:119-120,813-818`), so counts become unknown; plan without `## Task` headings: total unknown | Best: the sweep already opens each to-do `progress.md` (`probes.py:903-905`) with path and stability guards (`probes.py:825-839`) | Low: one library, one additive sweep key, one view block |
| (b) New per-task status file written by `/sc:implement` at each task end | Immediate on disk; the dashboard still sees it only when something reads it | None | A second record of the same fact can disagree with the ledger; a crash between the ledger line and the status write leaves them out of step; every protocol mirror must change | Poor: duplicates the verdict line (`ledger.md:43-60`); touches a protocol other work depends on (seed brief Constraints) | Medium: protocol edit in `src/` and `plugins/` mirror plus tests |
| (c) Polled status record: a producer writes one status file on a timer, readers poll it | Timer period | A timer, unless the existing sweep job is that timer | Torn reads (the sweep solves this with lock + rename, `src/superclaude/cli/sweep/commands.py:306-317,346`) | Good when the record is the sweep's own `latest.json`; a separate timer duplicates the sweep | Low if reused, medium if new |
| (d) Central PostgreSQL database | Seconds, if every writer writes | A database server, credentials, a network path, a schema migration tool | Database down means no progress; worktrees without network write nothing; first server dependency (no PostgreSQL client in package code; the only database use is `sqlite3` at `src/superclaude/cli/review/telemetry.py:12,544`; `src/superclaude/mcp/MCP_Mindbase.md:3` only documents an outside MCP server) | None today; needs a writer in the implement protocol, the same problem as (b) | High |
| (e) Local SQLite file per machine | Same as its writer | None | Same writer problem as (b); file locking across worktrees | Weak; adds a second store beside the ledger | Medium |
| (f) Observer derives directly on each cycle with the same library | Observer interval, 15 s default (`commands.py:408`) | None | Observer reads many files each cycle; it then needs the worktree list, which today comes only from the sweep file; breaks the reader's "one local file" rule (`src/superclaude/cli/observe/sweepfile.py:3-4`) | Medium | Low once (a) exists |
| (g) File-change events (inotify on ledgers) | Sub-second | A watcher process per machine | Platform-specific; missed events on network filesystems | Weak | Medium |

Recommended: (a), with the sweep's existing `latest.json` as the polled record of (c). Reasons: the end-of-task fact already exists on disk; the verified hash pin and heading count make totals checkable rather than guessed; one reader of package ledgers stays one reader; the contract is transport-free, so (f) or (d) can later feed the same document.

Plainly: the recommendation needs no new running service and no central database. It uses only files and the sweep job that already exist. Whether the sweep job is actually scheduled every 10 minutes on every machine was not checked (only the code comment was read).

## 4. Progress contract

Files (new): `src/superclaude/contracts/progress.schema.json` (draft-07, like `snapshot.schema.json:2`) and `src/superclaude/contracts/progress.py` (pure functions, no process, no git, no write). `src/superclaude/contracts/` exists today with only `__init__.py`.

Fields (root `additionalProperties: false`, as `snapshot.schema.json:6`):

| Field | Type | Meaning |
|---|---|---|
| `schemaVersion` | const 1 | Major version of this contract |
| `producer` | `{name, version}` | Who built it (`superclaude sweep`, a future feed) |
| `generatedAt` | UTC time string | When the producer finished |
| `project` | object | Roll-up: `activeWorktrees` int, `tasks {done, total}`, `unknownWorktrees` int, `stageCounts` map of stage word to int, `blockedTasks` int |
| `worktrees[]` | array | One entry per active worktree |
| `worktrees[].key` | string | Stable id: the worktree path as the sweep reports it |
| `worktrees[].label` | string | Short display name (branch, else folder name) |
| `worktrees[].issue` | int or null | Issue number from `.dev/issues/<N>/stage.md`, null when none or several |
| `worktrees[].stage` | `{name, index, of}` | `name` in `research, spec, plan, implement, debug, unknown`; `index` 1-3 or null; `of` const 3 |
| `worktrees[].measure` | `{unit, done, total, state}` | `unit` in `substep, task`; `done` int; `total` int or null; `state` in `ok, partial, mismatch, unknown` |
| `worktrees[].steps[]` | `{name, done}` | Optional named sub-stages (spec only in v1) |
| `worktrees[].signals` | `{blocked, retries, lastChangeAt}` | Ints and a UTC time or null (section 6) |
| `worktrees[].basis` | string | Free text naming the evidence kind (`ledger+plan`, `artifact-presence`); display only |

Compatibility rule (copied from `snapshot.schema.json:4`): within `schemaVersion` 1 a reviewed edit may add an optional field; removing, renaming or retyping a field, or adding an enum value to `stage.name`, `measure.unit` or `measure.state`, needs `schemaVersion` 2. Consumers reject an unknown major version and ignore unknown fields. Producers write null for an unknown number, never a guess and never 0.

```json
{
  "schemaVersion": 1,
  "producer": {"name": "superclaude sweep", "version": "7.0.0"},
  "generatedAt": "2026-12-22T20:30:00Z",
  "project": {"activeWorktrees": 2, "tasks": {"done": 3, "total": 5},
              "unknownWorktrees": 0, "stageCounts": {"spec": 1, "implement": 1}, "blockedTasks": 1},
  "worktrees": [
    {"key": "/w/issue-1099", "label": "ironbelly/issue-1099", "issue": 1099,
     "stage": {"name": "spec", "index": 1, "of": 3},
     "measure": {"unit": "substep", "done": 2, "total": 4, "state": "ok"},
     "steps": [{"name": "seed-brief", "done": true}, {"name": "enrichment", "done": true},
               {"name": "merged-requirements", "done": false}, {"name": "return-contract", "done": false}],
     "signals": {"blocked": 0, "retries": 0, "lastChangeAt": null}, "basis": "artifact-presence"},
    {"key": "/w/issue-1374", "label": "ironbelly/issue-1374", "issue": 1374,
     "stage": {"name": "implement", "index": 3, "of": 3},
     "measure": {"unit": "task", "done": 3, "total": 5, "state": "ok"},
     "signals": {"blocked": 1, "retries": 1, "lastChangeAt": "2026-12-22T20:12:04Z"}, "basis": "ledger+plan"}
  ]
}
```

Source-agnostic: the schema names no file, no ledger record kind and no Orca term; only adapters in `progress.py` know sources. Adapter seam: one plain dict from stage word to a function `(worktree path) -> measure or None`, plus one task adapter; a new source is a new function plus a fixture, with no schema change. Independence from report entries and the work report skill: the input allowlist of REQ-1099006 is enforced by a test, and the sweep embeds the document under its own key `progress` (additive, as `report.py:27-38` documents earlier additive keys), so the sweep's Markdown report is never an input. Spec sub-stages count toward `stageCounts` but never toward `project.tasks`.

Measure state rules: `mismatch` when the plan file's SHA-256 differs from the last `PLAN:` pin (`ledger.md:242,247`) or the ledger names an id with no heading; `partial` when the ledger is over the sweep's 1 MiB limit (`probes.py:119`); `unknown` when the plan has no `## Task` heading or is missing. A task is done when its latest `complete`/`blocked` line is `complete` (`ledger.md:47`); repeated `complete` lines from re-review (`ledger.md:86`) count once.

## 5. Dashboard placement and UI

Placement: today the screen head is the title bar, the freshness strip (with the sweep age appended, `view.py:1400-1406`), the counts strip and the optional changes line (`render.py:1276-1283`), then the session ledger. The progress block goes directly under that head and above the ledger, so the ledger's existing capacity arithmetic (`render.py:1151-1154`, `render.py:1222`) absorbs it as extra head rows with no new layout code path. It is not selectable and adds no key in v1.

Rows (unicode form; ASCII form uses `#` and `-`):

```
PROJECT  4 active   ████████░░░░░░░░░░░░   3/7 tasks   1 blocked   +1 more
  ironbelly/issue-1374     implement 3/3  ████████████░░░░░░░░   3/5 tasks   1 blocked  20m
  ironbelly/issue-1201     plan 2/3       ░░░░░░░░░░░░░░░░░░░░   0/2 tasks              1h
  ironbelly/issue-1099     spec 1/3       ██████████░░░░░░░░░░   2/4 spec steps         4m
```

- Columns: indent 2; label 24 cells (cut with the existing `truncate` glyph, `terminal.py:32`); stage 13 (`implement 3/3` is the longest); bar 20 cells at width 160+, 14 at 116-159, 10 at 80-115 (width classes `terminal.py:21-24`); measure 15; signals take the rest and are dropped first. At 80 columns: 2+24+1+13+1+10+1+15 = 67 cells, leaving 13 for signals.
- Bar: filled cells = floor(done / total x bar width); the filled glyph is the existing `block` (`terminal.py:35`); one new glyph pair `bar_empty` = (`░`, `-`) goes in `GLYPHS`. Unknown total: bar replaced by `total unknown`; `mismatch`: `plan changed`; `partial`: `ledger too large`; these use the `attention` role (`render.py:1268`), the rest `body`, the signals `muted`.
- Order: implement, plan, spec, research, debug, unknown; ties by label.
- Height budget (H = terminal height, MIN_ROWS = 8 at `terminal.py:22`): progress rows = 0 when H < MIN_ROWS + 2; else 1 project row + min(active worktrees, 8, max(0, H - MIN_ROWS - 4)) worktree rows; hidden worktrees show as `+k more` on the project row. So at H = 8 the screen is unchanged, at H = 10 only the project row shows, at H = 40 up to 8 worktree rows show and the ledger keeps at least 4 rows beyond its minimum.
- When the questions panel replaces the gap notice (`render.py:1318-1327`, where questions win on a short terminal by owner decision), the block shrinks to the project row only. Too narrow or too small (`render.py:1265-1274`): no block.
- Export: `snapshot.schema.json` gains an optional root `progress` holding the contract document unchanged (additive under its rule at line 4; the root forbids unknown keys at line 6, so this edit is required).

## 6. Compact KPIs

| KPI | Definition | Data source |
|---|---|---|
| Active worktrees | Count of contract `worktrees[]` entries | Sweep `worktrees[]` (`report.py:1119-1142`) filtered by `stage.md` or an unfinished to-do package (`probes.py:903-905`) |
| Tasks done / total | Sum of `measure.done` and `measure.total` over task-unit worktrees with known total | Ledger verdict lines (`ledger.md:43-47`) and `## Task` headings in the plan file |
| Blocked | Task ids whose latest verdict is `blocked`, including those with a later `halt` record | `ledger.md:47`, `ledger.md:97` |
| Retries | Count of `retry n=<3-5> step=open` lines in active ledgers (rework pressure) | `ledger.md:94,108` |
| Stage mix | Count of worktrees per stage word | `.dev/issues/<N>/stage.md`, one line `stage: <research|spec|plan|implement|debug>` (`src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:32`) |
| Last change | Age since the ledger file's modification time; project row shows none, worktree rows show `20m`, `1h` | `os.stat` of `progress.md`; ledger lines carry no time (`ledger.md:33-35`) |

No KPI needs a field outside the contract; a second dashboard computes the same six from the document alone.

## 7. Spec-stage sub-progress

- "Stage 1 of 3": the three stages are `spec`=1, `plan`=2, `implement`=3, read from the existing `stage.md` that each worker writes at the start of every stage (`launch-prompt.md:32`) and the coordinator already reads (`src/superclaude/cli/issue_pipeline/discover.py:239-240`). `research` and `debug` are shown by name with no "of 3" (index null); see section 8.
- Sub-stage counts: nothing writes sub-stage progress today. The closest machine-checkable evidence is the brainstorm protocol's own wave exit criteria, which are defined as files existing: `seed-brief.md` (Wave 1, `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:170`), enrichment artifacts (Wave 2A, `SKILL.md:205`), `merged-requirements.md` (Wave 3, `SKILL.md:308,317`), `return-contract.yaml` (`SKILL.md:337`). v1 counts these 4 as steps: `enrichment` is done when `enrichment/` holds at least one regular file.
- Which folder: brainstorm output is `.dev/brainstorms/<ts>-<slug>/` (`SKILL.md:108`). The adapter takes folders in the worktree whose name contains `issue-<N>-` with N from the issue folder of `stage.md`; with several matches it takes the lexically greatest name (timestamp prefix); with none the measure is `unknown`. This run's folder `20261222-issue-1099-progress-bars-kpis` matches.
- Basis is `artifact-presence`; the row text says `spec steps`, never a percentage of effort.
- The `/sc:design` step that follows the brainstorm (issue-summary spec-route line) is not counted: its output location was not checked (UNVERIFIED), so adding it waits for a verified path; it would be a fifth step, an additive change.
- Plan stage: `plan 2/3` with `0/N tasks` once the plan file has task headings, else `total unknown`.

## 8. Risks and open questions

Risks:

1. Freshness: up to one sweep interval plus one observer cycle (10 min + 15 s by the comments and defaults cited in section 3). A user watching a task finish sees it late. Mitigation without a contract change: option (f).
2. Task total rule: `## Task <n>` headings match plans from the workflow template (`src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:44`) and all 3 checked packages, but `/sc:implement` also accepts checkbox and numbered-item plans (`src/superclaude/skills/sc-implement-protocol/SKILL.md:94-96`). Those give `total unknown`, never a wrong total. Copying the implement protocol's full enumeration rules into code would create a second definition that can drift; not proposed.
3. The sweep reads only the last 512 KiB of a ledger over 1 MiB (`probes.py:813-818`); counts then go `partial`. No checked ledger is near that size (not measured beyond the 3 packages).
4. Folder-name matching for brainstorm folders depends on the slug containing `issue-<N>-`; a brainstorm started with another topic text shows `unknown`.
5. Active-worktree rule depends on `stage.md`, which only workers launched through the issue pipeline write (`launch-prompt.md:32`); a hand-started worktree counts only through an unfinished to-do package.
6. Sweep coupling: the contract is produced inside the sweep, so a sweep failure blanks progress; the observer already shows the sweep's failure state (`view.py:593-608`) and keeps the last good read (`collector.py:282-286`).
7. Sweep JSON size: the observer rejects a sweep file over 2 MiB (`sweepfile.py:26`); 100 worktrees at about 600 bytes each add about 60 KB (estimate, not measured).

Open questions:

- Q1: Do "known open and completed items" include GitHub issues and pull requests? v1 counts ledger tasks only; the sweep already lists pull request rows (`report.py:1114-1117`), so adding them is an additive field.
- Q2: Do `research` and `debug` belong on the 3-stage track? v1 shows them by name without an index.
- Q3: Should the `/sc:design` output count as a fifth spec step once its location is verified?
- Q4: Is the 10-minute freshness enough, or should the observer derive progress itself on every cycle (option f)?

## 9. Owner decisions

- D1 (central database): whether a central PostgreSQL database is wanted at all. This spec does not need one and plans none. Choosing it adds the package's first server dependency and a writer inside `/sc:implement`.
- D2 (new running service): whether any new long-running process (a database server, a file watcher, a separate progress timer) is acceptable. This spec needs none; it reuses the existing sweep job.
- D3 (freshness): answer to Q4; choosing option (f) changes the observer's "one local file" read rule (`sweepfile.py:3-4`), which was a design decision of issue 706.
- D4 (item scope): answer to Q1.
- D5 (stage track): answer to Q2; it fixes the meaning of "of 3" in the contract enum, which after release needs `schemaVersion` 2 to change.

## 10. Test plan

The example package named in the issue was removed on 2026-12-17, so all fixtures are new, synthetic and committed under `tests/fixtures/progress/`. Evidence they mirror real shapes: in this worktree, `.dev/tasks/done/TASK-WF-design-20261217-125952`, `TASK-WF-designSpec-20261222-030233` and `TASK-WF-brainstormMerged-20261220-201052` each have a plan whose SHA-256 equals the ledger `PLAN:` pin and a `## Task` heading count equal to the distinct `complete` ids (14, 8, 6), checked with `sha256sum` and `grep -c` on 2026-12-22. Tests must not read those live folders.

Fixtures (each a worktree tree with `.dev/tasks`, `.dev/issues/<N>/stage.md` and, where named, `.dev/brainstorms`):

| Id | Content | Expected |
|---|---|---|
| F1 | Plan with 3 `## Task` headings; ledger T1 complete, T2 blocked then `retry n=3 step=open`, no T3 | `task 1/3 ok`, blocked 1, retries 1 |
| F2 | F1 plus a re-review duplicate `complete` line for T1 (`ledger.md:86`) | done stays 1 |
| F3 | Plan edited after the first `start` (hash differs from `PLAN:` pin) | state `mismatch` |
| F4 | Plan with checkbox items only, no `## Task` heading | total null, state `unknown` |
| F5 | Ledger over 1 MiB | state `partial` |
| F6 | `stage: spec`, brainstorm folder with `seed-brief.md` and one file in `enrichment/` | `substep 2/4`, stage index 1 |
| F7 | Two brainstorm folders matching `issue-<N>-` | the lexically greatest is used |
| F8 | `stage: debug`, no package | stage index null, measure `unknown` |
| F9 | Worktree with a `FINAL:` ledger and no `stage.md` | not active, absent from `worktrees[]` |
| F10 | The managed ledger example of `ledger.md:255-262` with a matching 1-task plan | `task 1/1` |

Tests:

- `tests/test_progress.py` (new): F1-F10 through the producer; every document validates against `progress.schema.json`; schema rejects `schemaVersion` 2 and an unknown stage word; the opened-path allowlist test and the AST import ban of REQ-1099006; producer run on a read-only copy writes nothing.
- `tests/sweep/test_report.py` (existing): JSON v1 gains `progress`; all earlier keys unchanged (additive).
- `tests/observe/test_sweepfile.py` (existing): a sweep file with `progress` parses; one with `progress.schemaVersion` 2 drops progress but keeps rows; the size bound test still passes with 100 fixture worktrees.
- `tests/observe/test_render.py` and `tests/observe/test_height_budget.py` (existing): golden screens at 80x10, 116x24, 160x40 and ASCII mode; H = 8 equals today's output; H = 10 shows only the project row; `show_sweep=False` equals today's golden output byte for byte.
- `tests/observe/test_snapshot_schema.py` (existing): a snapshot with and without root `progress` validates.
- Not covered: live Orca, a real sweep schedule, and PostgreSQL (none is planned).
