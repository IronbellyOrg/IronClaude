---
variant: 2
model: sonnet
persona: analyzer
issue: 1099
created: 2026-12-22
status: draft-input-to-adversarial-merge
---

# Issue 1099 requirements specification, variant 2 (analyzer)

Paths are relative to the worktree root. `file:line` was read on 2026-12-22. UNVERIFIED marks anything I did not read.

## 1. Summary and recommendation

- Recommendation: derive progress at read time from files that already exist: the package ledger `<pkg>/progress.md` (numerator) and the pinned plan `<pkg>/<id>.md` (denominator). Add no new write to `/sc:implement`, no new service, no database.
- Root cause of "completed over total" disagreeing: the ledger has no total. It lists only task ids that were started (`unattended_report.py:556-566`). The total is counted by the executor at Wave 0 and handed on as `--tasks-total`, never stored in the ledger (`unattended.md:38,103`).
- The one reliable guard is the plan pin: line 2 of a managed ledger holds `PLAN: sha256=...` of the plan bytes (`managed-workspace.md:41-44`). A reader that re-hashes the plan can say "total exact" or "plan changed, total unknown" instead of printing a wrong fraction.
- Producer: one pure function in a new contract module, called by the sweep probe that already opens every package ledger (`probes.py:904`) and published as an additive field in the sweep JSON the observer already reads (`sweepfile.py:268-290`). Freshness equals the age of the sweep file, which the observer already prints (`view.py:586`).
- Spec stage: nothing machine-readable gives sub-stage counts today. v1 ships the stage word and index only; sub-stage progress needs an owner-approved marker (section 7). REQ-1099002 is therefore met in part by v1.
- Owner gates: no central database and no new running service are needed. Whether to add either is the owner's decision (section 9).

## 2. Requirements

### REQ-1099001: each active worktree shows a progress bar in the TUI dashboard

- Design: one row per active worktree in a new PROGRESS band of the observer (section 5), fed by `units[]` of the contract (section 4).
- Define "active worktree" in the contract: a worktree that has at least one package folder under `.dev/tasks/to-do/` (`PackageRecord.location` is `to-do` or `both`, `models.py:329-331`). The sweep's own `PackageRecord.active` is not usable: it means "the one git status call lists a path inside the package folder" (`probes.py:1315-1316`), so a package whose task commits are already made reads inactive.
- Acceptance check: with 2 fixture worktrees (one package each, in `to-do/`) and 1 worktree with only a `done/` package, the band shows exactly 2 worktree rows.
- Source: issue-summary.md REQ-1099001; `probes.py:864-912`.

### REQ-1099002: spec shows "stage 1 of 3" plus sub-stage progress; with a tasklist, completed over total

- Design, stage: `stage.index` is 1 for spec, 2 for plan (tasklist being made), 3 for implement; `of` is 3. This follows the watcher's own stage words `spec`, `plan`, `implement` (`docs/designs/issue-watcher-status-pipelines.md:43`). `research` and `debug` get `index: null` (not part of the three). The owner must confirm that "3" means these three (section 9, D1).
- Design, completed over total: `done` = number of task ids whose latest verdict is `complete` and whose latest `start` precedes it (rule at `unattended_report.py:576-585`); `total` = count of tasks in the plan by the Wave 0 enumeration rules (`SKILL.md:90-98`), valid only when the plan sha256 equals the latest `PLAN:` pin; otherwise `total` is the string `UNKNOWN` and `totalState` is `plan-changed`.
- Design, sub-stage: `substages` is `null` in v1 (section 7).
- Acceptance checks: (1) fixture with 12 tasks, 8 complete, plan hash matching: the unit reads `done=8,total=12,totalState=exact`. (2) same fixture with one byte appended to the plan: `total=UNKNOWN,totalState=plan-changed`, bar drawn as unknown, never 8/12. (3) a stage-only fixture (`.dev/issues/<N>/stage.md` holding `stage: spec`) reads `stage.index=1,of=3`.
- Source: issue-summary.md REQ-1099002; section 7.

### REQ-1099003: progress updates at the end of each task and reaches the dashboard at intervals, or a better way

- Design: the ledger append that `/sc:implement` already writes at every task end (`ledger.md:41-60`, a `complete` or `blocked` line) is the update. No second write exists. Reaching the dashboard: the next sweep run reads the ledger (probe) and rewrites `latest.json` under an exclusive lock (`sweep/commands.py:306-317,341-346`); the observer re-reads it each poll with a shared lock (`sweepfile.py:30-36`).
- Why this is "more elegant" than a per-task status file: a second file written next to the ledger is a second source of truth for the same fact. Option (b) in section 3 shows the failure.
- Acceptance check: append one `T9: complete ...` line to a fixture ledger, run the sweep once, and the observer view reads `done` plus one with no change to any protocol file. A test asserts `git diff` of `src/superclaude/skills/sc-implement-protocol/` is empty for this feature.
- Freshness limit, stated plainly: progress is as fresh as the last sweep. I found no timer that runs the sweep in `sweep/commands.py` (`sweep/commands.py:658`: "Collect, classify and publish one read-only report"); who runs it on a schedule is UNVERIFIED (section 8, R3).
- Source: issue-summary.md REQ-1099003.

### REQ-1099004: local-project bar with active worktree count and known open and completed items

- Design: `project` unit = `activeWorktrees` count plus the sum of `done`, `total`, `blocked` over the active worktrees whose `totalState` is `exact`. "Items" means plan tasks only in v1. Worktrees whose total is `UNKNOWN` are counted in `activeWorktrees` and listed in `project.unknownUnits`; they add nothing to `done`/`total`, so the bar never mixes exact and guessed numbers.
- De-duplication: one package id seen in two worktrees counts once. The sweep already finds these (`classify.py:587-596`, `shared_package_ids`).
- Acceptance check: fixtures A (8/12), B (3/5), C (plan-changed): project reads `activeWorktrees=3, done=11, total=17, unknownUnits=[C]`, bar 11/17 and the note `1 unknown`.
- Source: issue-summary.md REQ-1099004. Pull requests and issues are out of v1 (section 9, D3).

### REQ-1099005: brainstorm UI/UX and placement, compact KPIs, storage and update, centralization including PostgreSQL

- Design answers: placement section 5, KPIs section 6, storage comparison section 3, PostgreSQL decision section 9 (D2).
- Acceptance check: this document has each of those sections, and section 3 names a recommended choice with the owner gate stated.
- Source: issue-summary.md REQ-1099005.

### REQ-1099006: versioned, declarative, source-agnostic contract, no report entries, no work report skill

- Design: JSON Schema file `src/superclaude/contracts/progress.schema.json` with an integer `schemaVersion` (section 4). The directory name `contracts/` is listed as package code in `CLAUDE.md`; the files are new (the estimate in issue-summary.md line 20 also assumes new).
- Independence: the producer's only inputs are a ledger file and a plan file named in section 4. It reads nothing under `.dev/coordinator/` and calls no report writer (`unattended_report.py` is only the source of rules to copy, not a dependency; section 8, R2).
- Acceptance checks: (1) a test validates the example document of section 4 against the schema. (2) a test greps the contract module and schema for the strings `report` and `work-report` and finds none. (3) a consumer test reads a document with an unknown extra field and an unknown `kind` value and still renders.
- Source: issue-summary.md REQ-1099006; `snapshot.schema.json:4,9` as the house style.

## 3. Storage and update options compared

Evidence used: ledger grammar `ledger.md:29-60`; sweep probe `probes.py:810-856,904`; sweep file lock `sweep/commands.py:306-346`; observer poll cap "one read every 15 s" `observe/commands.py:87`; no PostgreSQL driver in `pyproject.toml` or `src/superclaude/**/*.py` (I searched for psycopg, asyncpg, sqlalchemy, postgres: 0 matches).

| Option | Freshness | New services | Failure modes | Fit with sweep and ledger | Effort (my estimate) |
|---|---|---|---|---|---|
| (a) derive at read time from ledger + plan, publish via sweep JSON | age of last sweep (observer already shows it) | none | plan edited after start (caught by hash); legacy ledger without pin (unsupported, `totalState=unpinned`); sweep not run (shows `stale`, `view.py:586-591`) | best: sweep already opens each ledger (`probes.py:904-905`) and has the lock, size limit (`LEDGER_LIMIT` 1 MiB, `probes.py:119`), and `_inside` checks | ~6 h: parser, schema, probe field, tests |
| (a2) same function called by the observer on each poll for worktree paths from `latest.json` | 15 s poll | none | the observer would open paths read from a file (needs the sweep's `_inside` guard); breaks the stated rule that `sweepfile` "runs no process" and reads one local file (`sweepfile.py:3-6`) | medium: new read path in the observer | +3 h, plus a design change of the observer |
| (b) new per-task status file written at each task end | fresh at task end, but only for tasks run after the change | none | two files for one fact: crash between ledger append and status write leaves them different; resume rules read only the ledger (`ledger.md:124-165`); changes `/sc:implement` and its `plugins/` mirror (CLAUDE.md "protocol files exist twice") | poor: adds a record kind other work depends on; the ledger grammar is closed (`ledger.md:127`: an unknown last line is `E-LEDGER-CORRUPT`) | ~8 h plus protocol review |
| (c) polled status record (a file refreshed by a timer) | the timer period | one timer process | timer dies silently; record shows old data as current unless age is checked | the sweep `latest.json` already is this record; a second one duplicates it | ~5 h plus owning the timer |
| (d) central PostgreSQL | seconds, if every writer pushes | a database server, credentials, a client library (first in the package) | server down hides all progress; schema drift; writers on a laptop offline; secrets handling | none today: the only database use is `sqlite3` in `cli/review/telemetry.py` (enrichment note, UNVERIFIED by me) | 20 h or more, plus operations |
| (e) observer tails the ledger files with a file watcher | sub-second | none | needs the worktree path list; watcher limits on many files; platform differences (UNVERIFIED) | same parser as (a); different delivery | +4 h over (a2) |
| (f) store counts in Orca task metadata | UNVERIFIED | none | UNVERIFIED | UNVERIFIED: I read no Orca write API for this | UNVERIFIED |

Recommended: **(a)**, with (a2) kept as a later, separate step if 15 s freshness is wanted.

Reasons, each tied to evidence:
1. The numerator already exists and is written at the right moment: every task end appends a verdict line (`ledger.md:44`). A new write cannot be fresher than that.
2. The denominator is recoverable and checkable: plan bytes plus the `PLAN:` pin (`managed-workspace.md:41-44`). Option (b) would have to copy the total too, and would then disagree with the plan after a plan change, which is the very root cause.
3. The sweep already has the safe-read machinery: stable-read retry (`probes.py:793-807`), size cap (`probes.py:810-822`), inside-root check (`probes.py:866,889`), time budget (`probes.py:196-197`: 90 s total, 10 s per call).
4. The observer already tolerates a versioned file with extra fields: it checks `schema_version == 1` and ignores what it does not read (`sweepfile.py:280-290`).

State plainly: option (a) needs **no new running service and no central database**. It does need the sweep to run often enough; that is an existing job. Adding a database or a service is the owner's decision (section 9, D2).

## 4. Progress contract

Fields (all objects are closed in the schema; consumers ignore unknown fields, as `snapshot.schema.json:4` states for the snapshot):

- `schema` (const `"superclaude.progress"`), `schemaVersion` (integer, 1), `generatedAt` (UTC `YYYY-MM-DDTHH:MM:SSZ`, the `utcTime` pattern of `snapshot.schema.json:100-103`), `producer {name, version}`.
- `project {name, activeWorktrees, items{done,total,blocked}, unknownUnits[]}`.
- `units[]`: `id` (opaque string), `kind` (open string; v1 value `worktree`), `label`, `active` (bool), `stage {word, index, of}` (index and of may be null), `substages` (null or array of `{name,state}`), `items {done, total, blocked, unknown}` where `total` is an integer or `"UNKNOWN"`, `totalState` (`exact | plan-changed | unpinned | unknown`), `phase` (`running | blocked | awaiting-final | complete | not-started`), `lastActivityAt` (file modification time, or `"UNKNOWN"`), `sources[] {kind, ref}`.
- A percent is never stored. Readers compute `done/total` themselves, so two fields cannot disagree.
- `UNKNOWN` is a string, as in the snapshot (`snapshot.schema.json:4,28,41`).

Compatibility rule (copied from the house style, `snapshot.schema.json:4`): adding an optional field is allowed by a reviewed edit and keeps `schemaVersion` 1. Removing, renaming or retyping a field, or adding a required field, needs `schemaVersion` 2. A consumer rejects an unknown major version and ignores unknown fields and unknown `kind`, `phase` and `sources.kind` values (it shows them as raw text, never as an error).

Example:

```json
{
  "schema": "superclaude.progress",
  "schemaVersion": 1,
  "generatedAt": "2026-12-22T21:10:00Z",
  "producer": {"name": "superclaude-sweep", "version": "0.0.0"},
  "project": {"name": "IronClaude", "activeWorktrees": 3,
              "items": {"done": 11, "total": 17, "blocked": 1},
              "unknownUnits": ["issue-1301"]},
  "units": [
    {"id": "issue-1099", "kind": "worktree", "label": "issue-1099", "active": true,
     "stage": {"word": "implement", "index": 3, "of": 3}, "substages": null,
     "items": {"done": 8, "total": 12, "blocked": 0, "unknown": 0},
     "totalState": "exact", "phase": "running",
     "lastActivityAt": "2026-12-22T21:07:41Z",
     "sources": [{"kind": "task-ledger", "ref": "TASK-WF-example-20261222-000000"}]},
    {"id": "issue-1301", "kind": "worktree", "label": "issue-1301", "active": true,
     "stage": {"word": "implement", "index": 3, "of": 3}, "substages": null,
     "items": {"done": 4, "total": "UNKNOWN", "blocked": 0, "unknown": 0},
     "totalState": "plan-changed", "phase": "running",
     "lastActivityAt": "UNKNOWN",
     "sources": [{"kind": "task-ledger", "ref": "TASK-WF-example-20261222-000001"}]}
  ]
}
```

Source-agnostic: nothing in the schema names a ledger line, a report entry or a skill. `sources[].kind` is an open label. A different producer (a CI job, a database export) can fill `units[]` without a ledger. `stage.word` is free text; only `index` and `of` carry meaning.

Independent of report entries and the work report skill: the producer's inputs are exactly `<pkg>/progress.md`, `<pkg>/<id>.md` and, for stage only, `.dev/issues/<N>/stage.md`. Test T9 (section 10) fails the build if the producer module imports or opens anything else.

Where the parser lives: the ledger reader that already exists is `read_ledger` / `ledger_facts` in `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:524-603`; it loads `archive_workspace.py` regexes at run time (`:508-521`). Whether package code under `cli/sweep/` may import a skill script after `superclaude install` is UNVERIFIED. Safe choice: re-implement the six regexes in the contract module and pin them with a test that compares them with the `ledger-grammar-block: regexes` text in `ledger.md:100-104` and `:241-244` (the same technique `sweepfile.py:44-45` uses for its duplicate note).

## 5. Dashboard placement and UI

Facts: the screen is built in `_compose` as title, freshness strip, counts strip, optional changes line (`render.py:1276-1283`), then the questions panel or gap notice, then the ledger and footer. The ledger gets what is left: `capacity = height - (top_len + len(body) + footer_height)` (`render.py:1153-1154`); the framed ledger needs `MIN_LEDGER_ROWS = 3` (`render.py:1169,1223`); the terminal floor is 80 columns and 8 rows (`terminal.py:21-22`); width classes are short 80-115, line 116-159, full 160+ (`terminal.py:23-24`).

Placement: a PROGRESS band appended to `head` right after the changes line (`render.py:1283`). Because the ledger's capacity is computed from `top_len`, adding band lines to `head` shrinks the ledger automatically and the existing height tests keep their meaning.

Rows, top to bottom:
1. One project row (always, when progress data exists).
2. Up to 4 worktree rows, active worktrees sorted blocked first, then lowest ratio, then label.
3. One `+N more` row only when worktrees were cut.

Height budget: `band = clamp(height - (top_len + footer_height + ledger_title + heading + MIN_LEDGER_ROWS), 0, 6)`. The exact head length is UNVERIFIED (depends on the counts strip, `counts_line_objects`), so the test measures it (T12). Rules: band 0 drops the band and nothing else changes; band 1 shows the project row only; band 2 to 6 shows the project row plus `band-1` worktree rows, the last one replaced by `+N more` when cut. The ledger never drops below `MIN_LEDGER_ROWS`.

Bar text (ASCII form in brackets; the glyph table needs two new glyphs next to `block`, `terminal.py:35`: `bar_empty` as `░` or `.`):

```
short (80-115): PROJECT 3 wt   [██████░░░░]  11/17  65%  1 blocked
short:          issue-1099     [████████░░]   8/12  67%  impl 3/3  T9
line  (116-159): issue-1099    [████████████░░░░░░]   8/12  67%  stage 3/3 implement  T9 running  2m
full  (160+):   issue-1099     [████████████████░░░░░░░░]   8/12  67%  stage 3/3 implement  T9 running  last task end 2m ago
unknown total:  issue-1301     [··········]   4/?   --  plan changed
spec stage:     issue-1142     [░░░░░░░░░░]   stage 1/3 spec  sub-stages n/a
```

Widths: bar cells 10 (short), 18 (line), 24 (full); label column 14 cells, cut with the existing `>` truncate glyph (`terminal.py:32`); the fraction right-aligned in 6 cells; every row is at most `policy.width` cells. In ASCII mode use `[####......]`. Colours use the existing roles `body`, `muted`, `attention` seen in `render.py:1268-1301`; theme role names beyond those are UNVERIFIED.

Gating: the observer's default screen must stay byte-for-byte equal to the recorded release-1 surface (`view.py:1333-1335`; goldens in `tests/observe/golden_release1_surface.json`). So the band is behind a `show_progress` switch like `show_sweep`, off by default, and the export field is optional.

Export: add an optional root field `progress` to `snapshot.schema.json` (root has `additionalProperties: false`, line 6, so it must be declared). The field holds only counts and states, no label text from files. This is an additive edit under `snapshot.schema.json:4`; `schemaVersion` stays 1.

## 6. Compact KPIs

Shown on the project row's tail or one line under it, at most 4 at width 80:

| KPI | Definition | Data source |
|---|---|---|
| active worktrees | worktrees with a `to-do` package (REQ-1099001 definition) | `PackageRecord.location` (`models.py:331`) |
| tasks done/total | sum of `done` and `total` over units with `totalState=exact` | ledger latest-verdict rule (`unattended_report.py:576-585`) plus plan count |
| blocked | tasks whose latest record is a `blocked` verdict or a `halt` (first such per ledger, `unattended_report.py:587-591`) | ledger |
| awaiting final | all tasks done and no `FINAL:` line yet | ledger prefix check as in `probes.py:822` |
| last activity | age of the newest ledger file modification time | file stat (`probes.py:_stat_key`) |
| retries | count of `retry` and `halt` lines | ledger grammar (`ledger.md:94-97`) |

Excluded on evidence: throughput, ETA and "tasks per hour". Ledger lines carry no timestamp; only the header has `created:` (`ledger.md:17-27`, the verdict and start grammars have no time field). A rate would need a new write, which section 3 rejects. File modification time is the only clock, and it moves on any append (including `retry` lines), so it is shown as "last activity" and never as a rate.

## 7. Spec-stage sub-progress

What exists today (read):
- A one-word stage file `.dev/issues/<N>/stage.md` with `stage: <research|spec|plan|implement|debug>`, written by the agent at the start of each stage and renamed `stage.done` after the coordinator acts (`issue-watcher-status-pipelines.md:195,199`). In this worktree it reads `stage: spec`.
- `/sc:brainstorm` has Waves 0, 1, 2A, 2B, 3, 4 (`sc-brainstorm-protocol/SKILL.md:89-319`). Each prints `Wave X complete` text; state is held in memory and, for resume, `--resume-from` and `seed-brief-partial.md` (`SKILL.md:125,409`). I found no file that records which wave finished.
- `/sc:workflow` has Waves 0 to 5 and writes a package `<id>.md`, `source.md`, `return-contract.yaml` (`sc-workflow-protocol/SKILL.md:105-115`).
- Files a brainstorm leaves behind (this run): `seed-brief.md`, `enrichment/`, `adversarial/`. These show that a wave ran, but Wave 2B (agent-spec) leaves no file (`SKILL.md:259`, "agent-spec in state").

So no machine-readable sub-stage count exists. A count made from file presence would be a guess for 2B and for any command other than brainstorm.

Definition proposed for "stage 1 of 3": index of the pipeline stage, spec = 1, plan = 2, implement = 3 (D1). Rule when stage.md is absent: a package in `to-do` with no `T<id>: start` line is stage 2; a ledger with at least one start is stage 3; no package and no stage file gives `index: null`.

Sub-stage options:
- S1, infer from file presence: cheap, no protocol change, wrong for Wave 2B and for `/sc:design`. Rejected as a default because the issue warns against guessed progress (issue-summary.md "Risks").
- S2, each spec skill appends one line to a `substages.md`-style marker at wave exit, for example `wave=2A state=done total=6`: exact, but edits `sc-brainstorm-protocol`, `sc-workflow-protocol` (and `/sc:design`, UNVERIFIED) plus their `plugins/` mirrors. This changes protocols others depend on, so it is an owner decision (D4).
- Recommendation: ship v1 with `substages: null` and show `sub-stages n/a`, and plan S2 as a separate gated step. `total` of the sub-stages would be the wave count of the skill that wrote the marker, not a constant.

## 8. Risks and open questions

- R1, legacy ledgers (`.dev/implement/<slug>/`): no `PLAN:` pin, so the total cannot be proven (`ledger.md:3-13`). The sweep only scans `.dev/tasks/{to-do,done}` (`probes.py:864`), so legacy work is out of v1; units from them would carry `totalState=unpinned`.
- R2, duplicated rules: the done rule lives in `unattended_report.py` and the sweep has its own, weaker ledger read (`FINAL:` only, `probes.py:822`). A third copy can drift. Mitigation: pin test T3 against the grammar text.
- R3, freshness: the sweep is one on-demand run with a 90 s budget (`probes.py:196`). Who runs it on a timer is UNVERIFIED. Without a run, the band shows the sweep age and a stale mark; it never shows old counts as current.
- R4, `done/` packages: the probe opens only `to-do` ledgers (`probes.py:903-905`), so an archived package's counts are not read. v1 counts only active work; completed history is out of scope.
- R5, replaced plans: `/sc:workflow` places a repair as a new package and archives the old one (`sc-workflow-protocol/SKILL.md:115`). A new package id starts at 0/N; the bar for the same issue drops back. The unit id should be the worktree, with `sources[]` listing the package, so a reader can see the reset.
- R6, measured disagreement on this checkout (2026-12-22, rough heading regex `^#{2,3} Task N` in the plan, so approximate): among 35 `to-do` packages with a ledger, 14 had a different number of plan task headings and distinct `complete` ids. Most are unfinished work (for example 8 headings, 0 started). One package, `TASK-WF-addMuseEmber10To-20261209-032024`, has 28 distinct complete ids but only 25 start lines. A raw count of `complete` lines would say 28; the rule at `unattended_report.py:576-585` can never exceed the 25 started ids. This shows why a reader must use the rule and not `grep`.
- R7, unreadable or half-written ledgers: a ledger whose last line is cut is corrupt (`unattended_report.py:532-533`). The unit then reads `phase=unknown`, with the counts omitted, and carries the sweep's reason string.
- R8, `snapshot.schema.json` says "PROPOSED, not an Orca contract" (line 3). The progress schema should say the same.
- Open: whether a task with `blocked` but a later ruling counts as done (the rule counts the post-ruling `complete` line as done, marked `ruled`, `unattended_report.py:584-585`; the bar should not hide that, so `items.ruled` may be worth adding in a later minor version).

## 9. Owner decisions

- D1: Does "stage 1 of 3" mean spec, plan, implement? If it means something else (for example the three steps inside spec), the stage index in section 7 changes. My default: spec 1, plan 2, implement 3.
- D2: Central PostgreSQL database, or any new running service (timer, daemon, poller)? **Not needed for the recommended path (a).** Choosing (c) or (d) adds a service to run and a dependency the package has never had. This is the owner's decision; I recommend no.
- D3: Which items count as "known open and completed items" (REQ-1099004)? Default: plan tasks only. Alternatives: add open pull requests (sweep rows already carry them, `report.py:1114-1118`, `models.py:385`) or issues.
- D4: May the spec skills (`sc:brainstorm`, `sc:workflow`, and `sc:design` if it applies) write a wave marker at wave exit (option S2)? Without it, spec sub-stage progress stays "n/a".
- D5: Should the sweep be run on a timer so that progress is fresh within a stated limit, and by whom? (Not a new service if an existing cron or loop is used; UNVERIFIED which exists.)
- D6: Does the issue's triage line "Needs a decision from the owner first: yes" mean D2? The summary says an agent wrote it unchecked (issue-summary.md line 12).

## 10. Test plan

The example package named in the issue was removed on 2026-12-17, so no test may read a repo package. All fixtures are built in `tmp_path` by one helper, `make_package(tmp_path, tasks, ledger_lines, plan_edit=None)`. It writes `<id>.md` with `## Task N:` headings, computes the plan sha256, and writes `progress.md` using the grammar examples of `ledger.md:172-262` (header, `PLAN:`, `start`, `complete`, `blocked`, `Ruling`, `retry`, `FINAL`). The shipped `src/superclaude/cli/observe/fixtures/sweeps/latest.json` (it has `scope.worktrees` and a `worktree_path`, line 5 and 17) is extended with the new field for observer tests.

| # | Test | Fixture | Expected |
|---|---|---|---|
| T1 | exact total | 12 tasks, 8 complete, hash matches | `8/12 exact` |
| T2 | plan changed | T1 plus one appended byte | `total=UNKNOWN, plan-changed` |
| T3 | grammar pin | regexes in the module vs the fenced blocks of `ledger.md` | equal text |
| T4 | reopened task | `T3: complete` then a later `T3: start` | T3 not counted done |
| T5 | orphan complete | `complete` line with no start | not counted done |
| T6 | blocked and ruled | blocked then Ruling then complete | counted done, `ruled` |
| T7 | cut last line | ledger without final newline | `phase=unknown`, no counts |
| T8 | shared package | same package id in two worktrees | counted once in project |
| T9 | independence | import and open audit of the module | no report path, no work-report import |
| T10 | schema | example of section 4 against the schema; unknown field and unknown `kind` accepted | passes |
| T11 | version | `schemaVersion: 2` document | consumer rejects, band hidden with a note |
| T12 | height budget | heights 8, 12, 16, 24, 40 at widths 80, 116, 160 | ledger rows never below `MIN_LEDGER_ROWS`, no line wider than `policy.width`, band 0/1/n rows as section 5 |
| T13 | golden | `show_progress` off | release-1 goldens unchanged |
| T14 | stage | stage files `spec`, `plan`, `implement`, `debug`, `research` | index 1, 2, 3, null, null |
| T15 | no protocol change | diff of `sc-implement-protocol/` | empty |
| T16 | freshness | sweep file older than `--sweep-max-age` | band shows `stale`, not current counts |

Fit with existing test files: T12, T13, T16 extend `tests/observe/test_height_budget.py`, `tests/observe/test_golden_contract.py` and the observer sweep-file tests; T1 to T9 are new tests under `tests/` for the contract module; T10 and T11 sit beside the snapshot schema test. Run with `uv run pytest tests/observe -v`.
