# Refactoring Plan: Merge into Base (Variant 3)

## Overview
- Base: Variant 3 (`haiku:backend`), `variant-3-haiku-backend.md`, selected in `base-selection.md` (tiebreaker level 1, debate wins 14 / 11 / 7).
- Incorporating strengths from: Variant 1 (`opus:architect`, `variant-1-opus-architect.md`), Variant 2 (`sonnet:analyzer`, `variant-2-sonnet-analyzer.md`), the Round 2 merged-spec resolutions of all three advocates, and the Round 2.5 invariant probe (`invariant-probe.md`).
- Planned changes: 33.
- Owner decisions the merged specification lists: 13 (OD-1 to OD-13, Change 30).
- Risk level: Medium overall. Most changes rewrite prose inside one section; the High ones (Changes 4, 5, 22, 28) replace a base rule that other sections depend on.
- Short names used below: DA = `diff-analysis.md`; R2-V1, R2-V2, R2-V3 = `round2-v1-opus-architect.md`, `round2-v2-sonnet-analyzer.md`, `round2-v3-haiku-backend.md`; INV = `invariant-probe.md`; BS = `base-selection.md`. All live in folder D (`.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/adversarial/adversarial/`). Code paths are relative to the worktree root.
- Checked by this planner on 2026-12-22 (read-only): `cli/sweep/module.py:410` is `cadence_s=300.0`; `cli/observe/sweepfile.py:26` is `SWEEP_FILE_MAX_BYTES = 2 * 1024 * 1024`; `cli/observe/commands.py:272` passes `True` as the sweep-display argument of `build_view`; `cli/engine/cli.py:3` says nothing starts `engine tick` ("no crontab line"); `skills/sc-implement-protocol/refs/ledger.md:149` says "there is no lock"; `archive_workspace.py:68` defines `_TASK_HEADING`; `cli/review/telemetry.py:12` imports `sqlite3`; a search of `src` and `pyproject.toml` for psycopg, asyncpg and sqlalchemy finds one hit, in eval fixture text (`cli/eval/suites/adversarial_merge_consistency.yaml:201`), not a client; `src/superclaude/contracts/` holds only `__init__.py`; the test files named in Change 31 exist except the new `tests/test_progress.py`. Every other code fact below is taken from a debate file that cites it, and the merged specification must carry the same citation.

## Planned Changes

### Point-to-action table (Round 2 majority over the three verdict tables)
"Base kept" means at least two advocates named V3 superior; the change only edits wording the other rows force.

| Points | Round 2 majority | Change |
|---|---|---|
| S-001 MERGE, S-002 V2 | numbered H1/H2 layout, front matter with `issue`, `created`, `status` | 1 |
| S-003 V2, S-005 MERGE, S-006 V2 | `Source:` line per REQ, relative `file:line` with root and read date, one UNVERIFIED label | 2 |
| C-009 MERGE, X-004 V2 | derive inside the sweep; no new write in v1; spec writer deferred | 3, 9, 28 |
| C-001 MERGE (V3: NEITHER), A-006 REJECT | `changed_paths` binding, folder presence never counts | 4 |
| C-003 MERGE, X-002 V3, X-016 MERGE | V3 lifecycle as default, watcher word display only, empty plan index null | 5, 28 |
| C-004 MERGE, A-002 REJECT, C-030 MERGE | `_TASK_HEADING` with uniqueness, managed plans only, others unknown | 5, 14 |
| C-005 V2, X-003 V2 | latest `complete` after latest `start`; ruled counted and labelled | 5, 15 |
| C-007 V3 (base kept), C-008 MERGE, X-001 MERGE, A-007 QUALIFY | one sweep plus one poll; 300 s cadence; observer's single 1200 s threshold | 6 |
| C-002 V3, C-017 V3, C-018 V3, X-006 V3 (base kept), A-005 REJECT, X-007 V2 | `packages[]` summed; dedupe by logical package; `FINAL:` package stays visible | 7 |
| C-031 MERGE, A-015 QUALIFY | allowlist, AST and session-free tests; named v1 location | 8, 31 |
| S-007 MERGE, C-010 V3 (base kept), C-033 V2 | lettered options, effort in words, recorded database search | 9 |
| C-011 MERGE | V3 envelope and packages, V1 `basis`/`steps`/typed stage, V2 `phase` and no stored percent | 10 |
| C-012 V3 (base kept), C-013 MERGE, X-010 MERGE | null plus reason declared as a deviation; producer exact, consumer projection | 11 |
| S-004 MERGE, C-014 MERGE | producer-rules section; pure module; parity tests with recorded difference | 13 |
| C-006 V3, C-015 V3, X-008 V3, X-013 V3 (base kept), A-004 REJECT | pin guard after first start for plan and source; over bound unknown | 14 |
| C-016 MERGE, X-009 V2 | keep existing hard-link then in-place `flock` publisher; paired read | 16 |
| A-008 QUALIFY | heavy reads only for bound packages; scale test | 17 |
| C-027 V3 (base kept), X-011 V3, A-010 REJECT | `SweepRead` gains `progress`; own version check | 20 |
| A-016 REJECT (V1: QUALIFY) | `sanitize` every displayed string; raw identity apart | 21 |
| C-019 NEITHER, A-009 REJECT | OBSERVATION pane and plain head | 22 |
| C-021 V1, C-023 MERGE, X-012 V1, X-014 NEITHER, X-015 V1 | one capacity formula; `+k more`; no focus mode | 23 |
| S-008 V2, C-022 V1 | mock-ups per width class at 80/116/160 | 24 |
| C-024 MERGE, C-025 MERGE | blocked first, then stage, then identity; reason words | 25 |
| C-020 V1, C-026 V1, X-017 V1 | follow `show_sweep`; export the same document | 26 |
| C-028 MERGE (V3: V3) | Active `+?`, done/total, Open, Blocked, Known, last change, awaiting final | 27 |
| C-029 MERGE, X-005 MERGE, A-014 QUALIFY | brainstorm artifact milestones, bound run only | 28 |
| S-011 V2 | risk ids, corrected R6 | 29 |
| S-010 MERGE, C-032 MERGE | one owner-decision list with alternatives | 30 |
| S-009 MERGE, C-034 MERGE | test ids, file map, failure rows, parity and layout tests | 31 |

### Change 1: Ten-section layout, title and front matter (from Variants 1 and 2)
- **Source**: V1 and V2 headings and front matter | **Target**: whole base (restructure) | **Risk**: Low, headings only.
- **Rationale**: S-001 MERGE and S-002 V2 in all three R2 tables; DA S-001, S-002.
- **Write**: an H1 "Issue 1099 progress bars and KPIs: merged requirements specification"; front matter `variant: merged`, `base: haiku:backend`, `issue: 1099`, `created: 2026-12-22`, `status: draft-merged-spec`. Numbered H2 sections in this order: 1 Summary and recommendation; 2 Requirements (REQ-1099001 to REQ-1099006, each with Design, Acceptance check, Source); 3 Storage and update options compared; 4 Progress contract (fields, compatibility rule, example JSON, then a sub-section "Producer rules"); 5 Dashboard placement and UI; 6 Compact KPIs; 7 Spec-stage sub-progress; 8 Risks and open questions; 9 Owner decisions; 10 Test plan; then 11 Invariant resolutions (Change 32) and 12 Debate record (Change 33).

### Change 2: Citation form, one UNVERIFIED label, Source lines (from Variant 2)
- **Source**: V2 preamble line 12 and its `Source:` lines | **Target**: preamble and every REQ block (replace) | **Risk**: Low.
- **Rationale**: S-003 V2 (R2-V1, R2-V2), S-005 MERGE (R2-V2, R2-V3), S-006 V2 in all three tables.
- **Write**: a preamble: "Paths are relative to the worktree root; `file:line` citations were read on 2026-12-22 by the debate files named; UNVERIFIED marks every fact nobody opened, tables included." Convert the base's absolute paths to relative ones (absolute only for files outside the repository, such as the live sweep file). Each REQ keeps a `Source:` line naming `.dev/issues/1099/issue-summary.md:59-64` plus the code lines its design rests on.

### Change 3: Summary and recommendation with the owner gates (from all three, R2 resolutions)
- **Source**: R2-V1, R2-V2, R2-V3 "Merged-spec resolutions" C-009 | **Target**: base section "Summary and recommendation" (replace) | **Risk**: Medium, it sets the frame every later section follows.
- **Rationale**: C-009 MERGE 80/80/88; X-004 V2 85/85 and MERGE 94; seed brief Constraints lines 36 and 38.
- **Write**: (1) Recommend deriving progress at read time inside the existing sweep run, from the pinned plan, its source and its ledger, and publishing one standalone progress document under one key, `progress`, of the existing sweep file `latest.json`. (2) This needs NO central PostgreSQL database and NO new running service; it adds no new per-task write to `/sc:implement` and no new spec-record writer in v1. (3) Spec sub-progress in v1 is a count of brainstorm artifact milestones for a bound brainstorm run only; other spec routes show unknown. (4) A central database, a new spec-record writer, a new per-task write and the host timer that runs the sweep are owner decisions (section 9). (5) The triage line "Needs a decision from the owner first: yes" in `.dev/issues/1099/issue-summary.md:12` was written by an agent and no person has checked it; the specification does not treat it as an owner answer (OD-13). (6) Keep the base sentences "Do not report unknown, changing or conflicting evidence as zero or complete" and "A bar measures tasks, not release readiness". Delete the base sentence "Add one small, explicit spec-stage record".

### Change 4: REQ-1099001 active-worktree rule (from Variants 1 and 2, R2 binding, INV-001, INV-010, INV-014)
- **Source**: R2-V1 C-001 and A-006 bullets, R2-V2 C-001, R2-V3 C-001, INV rows 1, 10, 14 | **Target**: base REQ-1099001 Design and Acceptance (replace) | **Risk**: High, the Active KPI, the roll-up and the row list all read this rule.
- **Rationale**: C-001 MERGE 75/80 (V3 NEITHER 90); A-006 REJECT 88/90/97; DA A-006 (`.dev/tasks` is tracked, 3029 to-do folders across 29 worktrees); `probes.py:1315-1316` makes `PackageRecord.active` mean "changed in git status" (DA U-008, BS "Strengths to incorporate" row 2).
- **Write**: "A package is bound to a worktree when that worktree's own sweep `changed_paths` (status call with `--untracked-files=all`, `probes.py:103-109`) names a path inside it (`_package_active`, `probes.py:1315-1319`), or through the tasklist locator (`skills/sc-issue-protocol/refs/claim.md:136`) once the worktree's issue number is known. Folder presence never binds. `PackageRecord.active` is not the active rule. A worktree is active only when it has at least one bound package that is not finished (some task open, or all tasks complete with no `FINAL:` yet), or a bound brainstorm run whose milestones are not all present (Change 28; this second clause is a planner consistency fix so spec-stage work, which has no package yet, stays visible, and it is part of OD-8). A `.dev/issues/<N>/stage.md` or `stage.done` proves only that the worktree has had an issue stage (INV-001: nothing deletes it; 28 of 30 worktrees hold one). Stated default, owner question OD-8: a worktree whose only evidence is a stage file, or whose bound packages are all finished or archived, counts in `finishedOrIdleWorktrees`, not in `activeWorktrees`; a worktree with ambiguous evidence counts in `unknownWorktrees`. Binding also accepts a package whose last ledger record is a `start`, or a `complete` with tasks still open, when the locator ties it to the worktree's issue number (INV-010), so a `--commit-tasks` run that stops between tasks (`refs/commit-step.md:123,137`) stays active; a package with no locator line in that state drops out, and the spec states this as a v1 limit (risk R-commit). Stated default (INV-014, LOW): the main checkout is read like any worktree (`probes.py:1992`) and is labelled `main checkout`; it is active only by the same package rule." Acceptance: three worktrees with bound unfinished packages and five sessions give three rows; a fixture with the `issue-1454` shape (stage `implement`, no `.dev/tasks` change, branch merged) is not active; a fixture stopped at commit point Q8a with a locator line stays active.

### Change 5: REQ-1099002 stage, total and done (from Variant 2 done rule, R2 stage default, INV-002)
- **Source**: R2-V1 C-003, C-004, C-005; R2-V2 C-003, C-004, C-005; R2-V3 C-003 and response 9; INV row 2 | **Target**: base REQ-1099002 (replace) | **Risk**: High, stage and count rules drive bars, KPIs and fixtures.
- **Rationale**: C-003 MERGE 65/80 (V1: V3 60); X-002 V3 60/60 (V3 MERGE 85); C-004 MERGE in all three; C-005 V2 92/92 (V3 MERGE 97); X-016 MERGE/MERGE/NEITHER; INV-002 HIGH.
- **Write**: "Stage index (default, owner decision OD-7): 1 = specification, 2 = task execution, 3 = whole-list review or closeout; `of` is 3. Stage 1 needs positive specification evidence: a stage word `research` or `spec`, or a bound brainstorm folder. A worktree whose stage word is `plan`, `implement` or `debug` and that has no bound package gets index null with reason `package-unbound`, never 1. Index 2 when a bound valid plan has a task not complete; index 3 when all tasks of a nonempty plan are complete, the package awaiting final review, `FINAL:` or archive; a package the archive moved to `done/` stays bound through the `done` prefix of `_package_active` (`probes.py:1317-1318`) and shows stage 3 with phase `archived`. An empty or headingless plan gets index null and unknown counts, never 3 and never `0 tasks` (`archive_workspace.py:336-338` refuses it). The raw watcher word is carried for display only (`.dev/issues/1099/issue-summary.md:49` keeps it apart from 1-of-3). Record that V3 rejected 'no valid plan means stage 1' (R2-V3 C-003) and that V1 and V2 R2 had proposed it. Total: the count of `_TASK_HEADING` matches (`archive_workspace.py:68-70`), unique and nonempty, for a managed plan only. Done: a task id whose latest verdict is `complete` and whose latest `start` precedes it (`unattended_report.py:576-585`); a reopened task is not done; blocked then ruled then complete counts as done and adds to `ruled`; the orphan case follows Change 15." Acceptance: 4-task plan, 2 complete gives `2/4 tasks, 50%`; stage `implement` with no bound package gives index null `package-unbound`; brainstorm-bound spec gives `stage 1 of 3` with the milestone count.

### Change 6: REQ-1099003 freshness and cadence (from R2 resolutions; base stale policy removed)
- **Source**: R2-V1 C-007, X-001; R2-V2 C-007, X-001, N-1, N-2; R2-V3 C-007, X-001, response 3; INV row 12 | **Target**: base REQ-1099003 and contract field `maxAgeSeconds` (replace) | **Risk**: Medium.
- **Rationale**: C-007 V3 80/80 (V3 MERGE 95); C-008 MERGE in all three; X-001 MERGE 85/85/96; A-007 QUALIFY in all three; DA X-001 (runs 270 to 330 s apart, `cli/engine/schedule.py:19-20,75`).
- **Write**: "No new write: the task-end ledger line (`refs/ledger.md:57-60`) is the update. The next sweep run derives counts; the observer re-reads `latest.json` on its poll. The promise is one sweep run plus one observer poll, conditional on the sweep running. The sweep module is due every 300 s with a 100 s timeout (`cli/sweep/module.py:410-411`); ticks come from a host cron line that no `superclaude` command installs (`cli/engine/cli.py:3`, `core/WORKER-CONTRACT.md:161-168`) (OD-4). The contract carries `observedAt` and no `maxAgeSeconds`. Stale uses the observer's single `--sweep-max-age` threshold, default 1200 s (`observe/commands.py:102-104`); the stale '10 minute sweep job' comments at `observe/commands.py:103,529-530` are corrected. Stated default (INV-012, LOW): the band's stale state uses the same sweep age the observer already computes from `collected.end` (`view.py:624-631`), so the sweep line and the band never disagree; `observedAt` is shown and serves standalone consumers. The 600 s engine-health figure (`engine/cli.py:25-26`) against 1200 s goes to OD-4." Acceptance: append one valid `complete`, run one sweep, poll once: done rises by exactly 1; repeating changes nothing; a fixture age past the threshold shows `stale`.

### Change 7: REQ-1099004 roll-up, several packages, duplicates (base kept, X-007 and INV-005 added)
- **Source**: base REQ-1099004 and integrity rule 6; R2-V1/V2/V3 C-002, A-005; R2-V3 response 6 | **Target**: base REQ-1099004 (replace Design, keep Acceptance numbers) | **Risk**: Medium.
- **Rationale**: C-002 V3 85/85/90; C-017 and X-006 V3 in all three; A-005 REJECT in all three; X-007 V2 70/70 (V3 MERGE 95).
- **Write**: keep the base sum over distinct eligible task identities and `complete + open = total`, `blocked <= open`. Add: "Group by logical package (project, `packageKey`) first, then compare plan, source and facts: equal copies count once; divergent copies are excluded with reason `conflict` and coverage `partial`; different plan hashes never create two counted packages (R2-V3 response 6). A worktree's measure is the sum over its distinct bound packages; its label shows `+n pkgs` above one and a mixed-stage word when stages differ. A to-do package with `FINAL:` stays visible at stage 3, phase `awaiting-final` (6 such packages counted, R2-V2 X-007). Items are plan tasks only in v1 (OD-6); spec milestones never enter task sums. Blocked follows Change 15."

### Change 8: REQ-1099005 and REQ-1099006 acceptance (from Variants 1 and 2, A-015)
- **Source**: V1 REQ-1099006 acceptance, V2 T9 and T15, base session-free fixture, R2 A-015 rows | **Target**: base REQ-1099005 and REQ-1099006 (replace Acceptance, append Design) | **Risk**: Low.
- **Rationale**: C-031 MERGE 75/75/90; X-004 V2 (T15); A-015 QUALIFY 70/70/92.
- **Write**: REQ-1099005 acceptance: section 3 has lettered options with all five columns and one recommendation; section 5 has mock-ups at 80, 116 and 160 columns; section 9 lists every owner gate. REQ-1099006 design adds: "The standalone schema `src/superclaude/contracts/progress.schema.json` is the contract; `latest.json` key `progress` is the one named v1 location. Another dashboard must configure the local sweep source, check `projectKey`, read under the reader's shared lock (`sweepfile.py:28-36`) and extract the standalone object (R2-V3 A-015)." Acceptance: (1) a test wraps `open` and `os.scandir` during production and asserts every path is on the input allowlist; (2) an AST scan finds no import from the sweep report, the observer or any skill folder; (3) a fixture with no sessions, report entries or work-report output gives the same facts; (4) T15: the diff of `src/superclaude/skills/sc-implement-protocol/` is empty for this feature.

### Change 9: Storage options lettered, one recommendation, database evidence (from Variants 1 and 2)
- **Source**: V1 section 3 rows (a)-(g), V2 rows and recorded search | **Target**: base "Storage and update options compared" (restructure) | **Risk**: Medium, the recommendation changes from hybrid to pure derive.
- **Rationale**: S-007 MERGE (V1: V1); C-009 MERGE in all three; C-010 V3 in all three (effort in words); C-033 V2 70/65 (V3: V3).
- **Write**: rows (a) derive at read time inside the sweep, publish under `progress` of `latest.json` (recommended); (b) new per-task status file written by `/sc:implement`; (c) polled status record (the existing `latest.json` already is this record; a second timer duplicates it); (d) central PostgreSQL; (e) embedded local SQLite file; (f) observer derives on its own 15 s cycle (breaks the reader's "runs no process, one local file" rule, `sweepfile.py:3-6`); (g) file-change watcher. Keep the base columns and effort words; replace the base hybrid sentence with "Recommended: (a) only. No new running service and no central database. Option (b) is OD-2, (d) is OD-1, (f) and (g) are OD-5, the spec record is OD-3." Database evidence: "no PostgreSQL client in `src` or `pyproject.toml` (V2's search, repeated by the planner on 2026-12-22: the only hit is eval fixture text); the only database use is `sqlite3` at `cli/review/telemetry.py:12`." Keep the base lines on `probes.py:810-822` and `:793-807`.

### Change 10: Contract field list (merge of all three)
- **Source**: base contract; V1 `basis`, `steps[]`, typed stage, `signals`; V2 `phase`, no stored percent; R2-V1 C-011 | **Target**: base "Progress contract" field bullets (replace) | **Risk**: Medium, the example, KPIs and tests follow these names.
- **Rationale**: C-011 MERGE 75/75/88; U-012, U-013 (BS incorporate row 3); U-005 (BS row 4); INV-008 (LOW).
- **Write**: root `schemaVersion` (1), `producer {name, version}`, `projectKey`, `revision`, `generatedAt`, `observedAt`, `coverage` (`complete|partial`); `project {activeWorktrees, unknownWorktrees, omittedWorktrees, finishedOrIdleWorktrees, tasks {total, complete, open, blocked, ruled}, stageCounts}`; `worktrees[] {worktreeKey, label, active (bool or null), stage {word, index, of}, basis, signals {retries, lastChangeAt}, steps[] {name, state}, packages[] {packageKey, planRevision, sourceRevision, inputRevision, stage {index, of}, phase, state, reason, tasks {total, complete, open, blocked, ruled, retrying, unstarted} or null, spec {completed, total} or null}}`. `state` stays `ok|unknown|conflict|error`; specific causes go in `reason` (`plan-changed`, `source-changed`, `ledger-over-bound`, `ledger-truncated`, `ledger-nonconforming`, `orphan-complete`, `package-unbound`, `stage-unreadable`, `duplicate-task-id`, `unknown-task-id`, `unsupported-plan`). `phase`: `not-started|running|blocked|awaiting-final|complete|archived`. `stage.word` is a free string (live `stage: submit` in issue-1623, INV-008), cleaned and display only. Names are camelCase inside the document; the sweep envelope stays snake_case. No percent is stored. `steps[]` and `spec` never enter `tasks`. Delete `maxAgeSeconds`. Keep the base paragraph "The schema carries facts, not terminal glyphs ... Source-specific locations stay inside adapters", plus V1's adapter seam (one function per stage word or source, one task adapter, no schema change for a new source).

### Change 11: Compatibility rule and unknown values (merge)
- **Source**: base compatibility paragraph; R2-V2 response 10; R2-V3 C-013; V2 R8 | **Target**: base compatibility paragraph (replace) | **Risk**: Low.
- **Rationale**: C-012 V3 70/90 (V1 MERGE); C-013 MERGE in all three; X-010 MERGE/MERGE/V2.
- **Write**: "Within `schemaVersion` 1 a reviewed edit may add an optional field (the additive rule of `snapshot.schema.json:4`). Removing, renaming or retyping a field, adding a required field, or adding a value to a closed enum (`state`, `phase`, `stage.index`) needs `schemaVersion` 2; the enum clause is this contract's own extension, not a copied rule. Producer output validates against the exact closed schema; a consumer validates only the fields it knows, ignores unknown fields and shows unknown enum values as raw text, and rejects an unknown major version for progress only, leaving session display intact. Unknown is JSON null plus a `reason`; this deliberately differs from the snapshot's string UNKNOWN (`snapshot.schema.json:4`) and is not attributed to it. The schema header says 'PROPOSED, not an Orca contract', like `snapshot.schema.json:3`."

### Change 12: Example JSON (new, matching Change 10)
- **Source**: base example plus V1 spec example | **Target**: base example block (replace) | **Risk**: Medium, must validate against the schema in the test plan.
- **Rationale**: success criterion "contract has a version field" (seed brief line 47); C-011 MERGE.
- **Write**: one document with `coverage: complete`, two worktrees: (1) `example-spec`, stage `{word: "spec", index: 1, of: 3}`, `basis: "artifact-presence"`, `steps` seed-brief present, enrichment present, merged-requirements absent, return-contract absent, `packages: []`; (2) `example-impl`, stage word `implement`, one package with `planRevision`, `sourceRevision`, `stage {index: 2, of: 3}`, `phase: running`, `state: ok`, `reason: null`, `tasks {total: 4, complete: 2, open: 2, blocked: 1, ruled: 0, retrying: 0, unstarted: 0}`, `spec: null`; project `activeWorktrees 2`, `finishedOrIdleWorktrees 0`, tasks summed from worktree 2 only. Illustrative identities only; no report references.

### Change 13: Producer-rules section, module location, parity tests (from Variants 1 and 2, R2-V3 N-1, N-2, N-4)
- **Source**: base "Integrity and publication rules"; V1 section 4 file list; V2 "Where the parser lives"; R2-V1 N-1; R2-V2 N-5; R2-V3 new evidence 1, 2, 4 | **Target**: base sub-section "Integrity and publication rules", renamed "Producer rules" (restructure) | **Risk**: Medium.
- **Rationale**: S-004 MERGE in all three; C-014 MERGE 80/80/88; U-010 (BS incorporate row 2).
- **Write**: "The producer is pure functions in a new `src/superclaude/contracts/progress.py` (the folder holds only `__init__.py` today): no process, no git, no write. The sweep calls it with its in-memory worktree facts, before the report reduction drops `changed_paths` and the activity flag (`report.py:1119-1141`, R2-V3 new evidence 4). No module under `cli/` imports a skill script (R2-V1 N-1, R2-V2 N-5), so the producer re-implements the ledger regexes and a test pins them against the `ledger-grammar-block` text of `refs/ledger.md` (V2 T3). Parity fixtures run through `unattended_report.py`, `archive_workspace.py` and the producer and compare task sets, done ids and pin verdicts; they record, not hide, two known differences: the archive helper accepts a completion with no start (`archive_workspace.py:366-389`), and the report helper loads its patterns from the archive helper (`unattended_report.py:508-521`), so grammar agreement is not independent proof." Keep base rules 2, 3, 5, 6, 9 and 10 with the edits of Changes 14-17.

### Change 14: Plan validity, total and pin rules (base kept, edited)
- **Source**: base rules 1, 2 and 4; R2-V1 response 2 and 5; R2-V2 response 4 | **Target**: Producer rules 1, 2, 4 (replace wording) | **Risk**: Medium.
- **Rationale**: C-004 MERGE; C-006 V3 90/90/95; X-008 V3; A-002 and A-004 REJECT in all three; C-015 and X-013 V3; C-030 MERGE/V2/MERGE; X-016 MERGE.
- **Write**: rule 1: "A package is measured only when it is managed (front matter `schema: workflow-plan/1.2`, `refs/managed-workspace.md:7`; 62 of 108 to-do folders, R2-V2 response 4) and its plan has nonempty unique `_TASK_HEADING` matches. Research checkbox files, folders with no plan file and legacy `.dev/implement/<slug>/` ledgers show reason `unsupported-plan` with null counts. Duplicate headings and ledger ids outside the plan are `conflict`." Rule 2: "Read the plan, the source, the managed contract and the ledger as one bounded input set with identity, size and modification checks before and after; retry once; a second change is `conflict`. Each input is limited to 2 MiB; over the bound the counts are unknown, reason `ledger-over-bound`, never taken from a tail." Rule 4: "Before the first `T<id>: start`, a differing hash is a legal re-pin (`refs/managed-workspace.md:44`); the reader never appends a pin. After the first start, the latest pin must equal both the plan hash and the source hash (`archive_workspace.py:344-352`), else `conflict` with reason `plan-changed` or `source-changed`, null counts, and never an old numerator over a new denominator."

### Change 15: Done, orphan, blocked and nonconforming-ledger rules (from Variant 2, INV-004, INV-005, INV-006)
- **Source**: V2 REQ-1099002 and T4-T6; base rule 3; INV rows 4, 5, 6 | **Target**: Producer rule 3 (replace) | **Risk**: Medium.
- **Rationale**: C-005 V2 92/92 (V3 MERGE 97); X-003 V2 92/92; INV-004, INV-005, INV-006 MEDIUM.
- **Write**: "Strict UTF-8, a terminating newline and legal grammar for every record; a cut last line gives unknown, reason `ledger-truncated`, never a new completion. Done is the Change 5 rule. Orphan completion (INV-004), stated default with owner question OD-9: a `complete` line with no earlier `start` counts as done and adds to `unstarted`, matching the executor's resume (`refs/ledger.md:129-132`) and archive (`archive_workspace.py:386-389`); if the owner keeps the stricter rule, the package shows reason `orphan-complete` with the ids and never a lower done count without a reason. Blocked (INV-005): a task is blocked when its last task record after its latest `start` is a `blocked` verdict or a `halt`; a task whose last record is a `retry` line (step `open`, `revert` or `review`, `refs/ledger.md:108`) counts as `retrying`, not blocked. Nonconforming ledger (INV-006): a line that matches no grammar pattern gives reason `ledger-nonconforming` with the first bad line number and no counts. The spec records the measured rate (4 of 35 to-do ledgers on 2026-12-22, INV-006) and asks the owner (OD-10) whether lines shaped `T<id>-<suffix>:` are ignored, as the executor's last-line-only check (`refs/ledger.md:127`) effectively does."

### Change 16: Publication and consumer rules (from Variant 2; base rule 7 withdrawn by its own advocate)
- **Source**: R2-V3 responses 2 and 12; DA X-009 | **Target**: Producer rules 7 and 8 (replace 7, trim 8) | **Risk**: Medium, removes a durability claim.
- **Rationale**: X-009 V2 90/90/98; C-016 MERGE 80/80/96.
- **Write**: rule 7: "Publication keeps the existing writer: the sweep creates `latest.json` once by hard link, then rewrites it in place under an exclusive `flock` with a backup and restore on failure (`sweep/commands.py:299-351,400-413`), because a replace would detach a viewer that already opened the file. The progress producer adds no lockfile, no temporary file and no rename. Durability after a killed process is not claimed; tests check failure recovery of the existing writer." Rule 8: keep "a consumer accepts only whole validated documents, keeps the last good one on read failure, marks it stale at once and labels its age, and never merges fields of two revisions; no progress evidence is a neutral unknown row; a clock more than 30 s ahead is an error". Replace "An observation older than the last accepted observation is rejected" with "within one observer session an older `observedAt` than the last accepted one is not shown as newer; no cross-restart rollback protection is claimed (R2-V3 response 12)".

### Change 17: Bounded and ownership-limited reads, stage-file open guard (A-008, INV-007)
- **Source**: R2-V1 N-7; R2-V2 A-008; R2-V3 A-008; INV row 7 | **Target**: Producer rules, new rule 11 (insert) | **Risk**: Low.
- **Rationale**: A-008 QUALIFY 70/65/92; INV-007 MEDIUM.
- **Write**: "Plan and source hashing and the full ledger parse run only for bound packages, inside the sweep's 90 s budget (`probes.py:190-196`) and the 100 s module limit (`module.py:411`); on budget exhaustion the remaining worktrees are `unknown` with coverage `partial`. `stage.md` and `stage.done` are opened with `O_NOFOLLOW` and `O_NONBLOCK`, only when `S_ISREG`, inside the worktree root, reading at most 256 bytes; only the first line is used and it must match `^stage: [a-z][a-z-]{0,31}$`, else the word is null with reason `stage-unreadable` (the guard pattern of `sweepfile.py:160-193`; `discover.py:286` opens no file, so its guards are not enough). The reader takes `stage.md`, else `stage.done` (`docs/designs/issue-watcher-status-pipelines.md:198`)."

### Change 18: Whole sweep-file size budget (INV-003, replaces the base 256 KiB reserve)
- **Source**: INV row 3 and item 3 | **Target**: base risk bullet on transport budget and a new Producer rule 12 (replace and insert) | **Risk**: Medium, it changes how the existing `packages` list is reduced when over budget.
- **Rationale**: INV-003 HIGH: the live `/home/coder/workspaces/IronClaude/.dev/sweeps/latest.json` measured 1,229,720 bytes (59 % of the 2 MiB cap); its `worktrees` key alone is 643,316 bytes; the writer has no size check (`sweep/commands.py:400`); the reader drops the whole file over the cap (`sweepfile.py:191-192`).
- **Write**: "Before writing, the sweep measures the whole serialized `latest.json` and keeps it under a budget below `SWEEP_FILE_MAX_BYTES` (for example 1.75 MiB). Over budget, it drops progress worktrees first, counted in `omittedWorktrees` with coverage `partial`, then reduces the existing per-worktree `packages` list, never the session rows, and never truncates JSON." Cite the measured live file, not the 224,719-byte fixture of DA U-021. Fixture: 100 worktrees each listing every tracked package (about 235 today); the observer still reads the file.

### Change 19: Quiet-tick guard (INV-013, LOW)
- **Source**: INV row 13 | **Target**: Producer rules, new rule 13 (insert) | **Risk**: Low.
- **Rationale**: INV-013: the quiet-tick fingerprint covers a fixed field list without `observed_at` (`cli/sweep/contract.py:50-73,137`).
- **Write**: "The `progress` key is not added to `WATCH_CONSUMED_FIELDS`, or it enters the fingerprint only through `revision`, never through `generatedAt` or `observedAt`; a test asserts two ticks over unchanged facts stay quiet."

### Change 20: Observer reader change and locating the sweep file (C-027, A-010, INV-011)
- **Source**: base contract paragraph on `sweepfile.py:280-314`; R2 A-010 rows; INV row 11 | **Target**: base contract section (append) and section 5 (insert) | **Risk**: Medium.
- **Rationale**: C-027 and X-011 V3 in all three; A-010 REJECT/REJECT/QUALIFY; INV-011 MEDIUM: an observer started in an Orca worktree finds no `.dev/sweeps` (`sweepfile.py:120-137`, `collector.py:262,278`).
- **Write**: keep the base sentence that the reader needs a deliberate change. Add: "`SweepRead` gains a `progress` field with its own `schemaVersion` check; a bad progress object makes progress unavailable and leaves every other sweep fact intact." Stated default for INV-011: "When no sweep folder is found from the current folder, the observer also looks at the main checkout of the current repository, found by reading the worktree's `.git` pointer file with a byte cap as `cli/sweep/scope.py:15,84-87` does, never by running git (`sweepfile.py:3-4`)." Alternative recorded: require `--sweep-dir` inside a worktree and say so in the help text. Fixture: observer started in a worktree with the sweep folder only in the main checkout.

### Change 21: Clean every displayed string (A-016)
- **Source**: R2-V1 A-016, R2-V2 A-016, R2-V3 response 11 | **Target**: section 5, new bullet (insert) | **Risk**: Low.
- **Rationale**: A-016 REJECT 80/98 (V1 QUALIFY 80); INV-020 ADDRESSED.
- **Write**: "Every file-derived string (labels, branch names, package ids, stage words, reasons) passes `sanitize` (`cli/observe/sanitize.py:15-48`) before width calculation and rendering; the raw identity (`worktreeKey`, `packageKey`) is kept apart so cleaning cannot merge two records."

### Change 22: Screen placement inside the existing panes (debate, all three)
- **Source**: R2-V1 A-009 and N-5; R2-V2 A-009 and response 9; R2-V3 response 8 | **Target**: base "Dashboard placement and UI" first paragraph (replace) | **Risk**: High, a wrong placement makes the band invisible or flips the layout.
- **Rationale**: C-019 NEITHER 85/90/96; A-009 REJECT 92/92/98; DA A-009 (`render.py:1418,1427-1433`: the framed screen drops `head`); BS incorporate row 6.
- **Write**: "Framed screen: progress lines go inside the existing OBSERVATION pane, after the changes line (`render.py:1205-1210`); no new frame, because a frame costs two border rows (`FRAME_ROWS = 2`, `render.py:238`) and `_framed_ledger` returns `None` under its capacity test (`render.py:1222-1224`), which falls back to the plain screen (`render.py:1427-1436`). Plain screen: the same lines are added to `head` after the changes line (`render.py:1283`). Progress never hides required questions or the selected session; keep the base sentences citing `render.py:1318-1339` and `render.py:1148-1155`." Keep the base sentence that `view.py` needs a separate typed worktree-progress collection (`view.py:373-427`). Delete "Add progress immediately after the count strip".

### Change 23: One height budget, one-line clipping, hidden rows (from Variant 1, INV-009)
- **Source**: V1 section 5 height formula; R2-V1/V2/V3 A-009 and C-023; INV row 9 | **Target**: base "Height budget" bullet and Tab/arrow sentences (replace) | **Risk**: Medium.
- **Rationale**: C-023 MERGE in all three; X-014 NEITHER 90/96 (V1: V1); X-015 V1 60/60 (V3 NEITHER 97); C-021 and X-012 V1 in all three; INV-009 MEDIUM.
- **Write**: "Progress rows shown = min(wanted, capacity without progress minus the rows the ledger needs), where 'the rows the ledger needs' uses the same test as `render.py:1223` (`min(MIN_LEDGER_ROWS, max(len(view.visible_rows), 1))`), computed separately for the framed and the plain path, after footer, question minimum, session title and heading. Every progress item is clipped to the pane's inner width: one screen line per item, never wrapped (text in that pane otherwise goes through `_wrapped`, `render.py:319-320`). Budget 0: no band, nothing else changes. Budget 1: project row only. Budget n ≥ 2: project row plus n-1 worktree rows; hidden worktrees show as `+k more` on the project row. No new focus mode or key in v1; no scrolling promise; the snapshot export carries every row; reachability of hidden rows is a recorded follow-up." Delete the base second project row (`Worktree progress 2/7 shown | known 2/3 | age 40s`) and the Tab/arrow sentences.

### Change 24: Width classes and mock-ups (from Variants 1 and 2)
- **Source**: V1 section 5 columns and mock; V2 six width mocks | **Target**: base width bullet (replace) plus new mock-up block (insert) | **Risk**: Medium, the mocks become golden screens.
- **Rationale**: S-008 V2 in all three; C-022 V1 60/60 (V3 MERGE 88); house edges `terminal.py:21-24` (80, 116, 160); U-003 (BS incorporate row 5).
- **Write**: classes short 80-115, line 116-159, full 160+. Columns (V1): indent 2, label 24 cells cut with the house truncate glyph (`terminal.py:32`), stage 13, bar 10 / 14 / 20 cells, measure 15, signals take the rest and drop first; at 80 columns 2+24+1+13+1+10+1+15 = 67 cells, leaving 13. Monochrome `#` and `-` with state words and numbers (base accessibility note kept); a Unicode form may use the existing `block` glyph and one new `bar_empty` glyph (`terminal.py:35`). Mock-ups (illustrative identities; exact cells are checked by the golden tests):
```
80:  PROJECT 3 active  [#####-----]  5/10 tasks  open 5  blocked 1  +1 more
       issue-1374              stage 2/3      [######----]   3/5 tasks
       issue-1099              stage 1/3      [#####-----]   2/4 milestones
116: PROJECT 2 active +?  [#######-------]  5/10 tasks  open 5  blocked 1  known 2/3  awaiting final 0  age 40s
       issue-1374              stage 2/3      [########------]   3/5 tasks    1 blocked  retries 1  20m
       issue-1301              stage 2/3      plan changed       4/? tasks
160: PROJECT 2 active +?  [##########----------]  5/10 known tasks  open 5  blocked 1  known 2/3  awaiting final 0  age 40s
       issue-1374 +2 pkgs      stage 2/3      [############--------]   3/5 tasks    1 blocked  retries 1  last change 20m
       issue-1099              stage 1/3 spec [##########----------]   2/4 milestones  basis artifact-presence
```

### Change 25: Row order and unknown, zero and stale display (merge)
- **Source**: R2 C-024 and C-025 rows; base display bullet | **Target**: base display bullet (replace) | **Risk**: Low.
- **Rationale**: C-024 MERGE 55/60/75; C-025 MERGE 65/65/93; X-016 MERGE.
- **Write**: "Order: blocked rows first, then stage index, then stable identity (`worktreeKey`, not cleaned text); never by ratio, so rows do not jump at each task end. Filled cells = floor(width x complete / total); percent = floor(100 x complete / total), computed, never stored. A known reason replaces the bar with its words (`plan changed`, `source changed`, `ledger too large`, `ledger nonconforming`, `package unbound`), with `n/?` when only the numerator is known. Unknown with no reason shows `unknown`. An empty or headingless plan is unknown, not `0 tasks`. A project with 0 active worktrees shows `0 active` and no percent. Stale keeps the last fraction with `stale` beside it. Partial coverage labels the fraction `known tasks`."

### Change 26: Display switch and snapshot export (from Variant 1)
- **Source**: V1 REQ-1099001 and section 5 export; R2 C-020, C-026, X-017 | **Target**: section 5 (insert two bullets) | **Risk**: Low.
- **Rationale**: C-020, X-017 and C-026 V1 in all three; `observe/commands.py:272` passes `True` for the sweep display (checked).
- **Write**: "The band appears whenever the sweep group is shown (`show_sweep`); no new default-off switch. A golden test keeps the screen with the sweep group off byte-identical to the release-1 surface (`view.py:1331-1335`; `tests/observe/golden_release1_surface.json`). `snapshot.schema.json` gains an optional root `progress` holding the same document unchanged; the root is closed (`additionalProperties: false`, line 6), so the field must be declared; `schemaVersion` of the snapshot stays 1."

### Change 27: Compact KPIs (merge)
- **Source**: base KPI table; V1 and V2 KPI tables | **Target**: base "Compact KPIs" table (replace) | **Risk**: Low.
- **Rationale**: C-028 MERGE 65/65 (V3: V3 88); U-012 awaiting final (BS incorporate row 3); U-026 Known kept (BS preserve 5); U-006 retries.
- **Write**: rows Active (known-active worktrees, `+?` when coverage is partial or `unknownWorktrees` > 0); Tasks done/total (sums over known packages, labelled `known tasks` under partial coverage); Open (total minus complete, includes not-started and blocked); Blocked (Change 15 rule, a subset of Open); Known (fully measurable active worktrees over active plus unknown); Awaiting final (bound packages with all tasks complete and no `FINAL:`); Last change (age of the newest ledger modification time, worktree rows only; ledger lines carry no time, `refs/ledger.md:33-35`); Retries (count of `retry` lines, worktree rows only). At 80 columns the project row shows Active, done/total, Open, Blocked; Known, Awaiting final and age join at 116+. Keep the base sentence excluding velocity, finish time, percent of effort and issue or pull-request throughput, and the base "Age is a freshness label" sentence.

### Change 28: Spec-stage sub-progress: brainstorm artifact milestones, writer deferred (from Variant 1, R2 all three)
- **Source**: V1 section 7; R2-V1 response 7 and "Also settled"; R2-V2 response 2 and N-3; R2-V3 response 4 and new evidence 3 | **Target**: base "Spec-stage sub-progress" (replace; base writer design moved to a "Later option (owner-gated)" paragraph) | **Risk**: High, it changes REQ-1099002 coverage and removes the base's new writer.
- **Rationale**: C-029 MERGE 70/70/88; X-005 MERGE 65/65/92; A-014 QUALIFY 75/75/94; X-004; U-002 (BS incorporate row 4).
- **Write**: "v1 spec measure: four brainstorm artifact milestones, `basis: artifact-presence`: `seed-brief.md` (`sc-brainstorm-protocol/SKILL.md:170`), at least one regular file in `enrichment/` (`:205`), `merged-requirements.md` (`:308,317`), `return-contract.yaml` (`:337`). The row says `milestones`, never a percent of effort, and the count never proves a wave succeeded. The folder binds to a worktree only through that worktree's `changed_paths`, then through an explicit `issue-<N>-` part of the folder name with N from the worktree's issue; several matches or none give unknown; never the lexically greatest name, because `.dev/brainstorms` is tracked (R2-V2 N-3). Stated default, owner question OD-12: count present artifacts only; an earlier missing artifact with a later one present shows `missing` and is not counted. V1 and V2 R2 proposed counting it as `skipped`; V3 R2 new evidence 3 (`SKILL.md:188-205,308-317,337-345`) showed a later file does not prove a deliberate skip. Other spec routes (`/sc:workflow`, `/sc:design`) show unknown sub-stage progress in v1, so REQ-1099002 is met for the brainstorm route only; that limit is OD-12." Later option (OD-3): summarise the base `spec-progress.json` design (declared list, generation counter, expected-generation compare, identical retry is a no-op, tasklist takes precedence) and V2's wave-marker option S2, both needing edits to the spec skills and their `plugins/superclaude/` mirrors.

### Change 29: Risks and open questions with ids (from Variant 2)
- **Source**: base risk bullets; V1 risks; V2 R1-R8; INV measurements | **Target**: base "Risks and open questions" (restructure) | **Risk**: Low.
- **Rationale**: S-011 V2 in all three; R2-V2 response 5 corrects V2 R6.
- **Write**: ids R1 onward: R1 evidence limits (base bullet, plus INV "Not checked" list); R2 done-rule and grammar drift across three parsers (Change 13); R3 freshness depends on the uninstalled host line; R4 sweep-file size (1,229,720 bytes live, INV-003); R5 nonconforming ledgers (4 of 35, INV-006); R6 corrected: only 3 of 35 ledgers have a pin that differs from the plan or source (R2-V2 response 5, INV-016), not 14 of 35; R7 orphan completions (4 tasks in 2 of 35 ledgers, INV-004); R8 activity: stage files persist (28 of 30 worktrees, INV-001) and the locator binds only 2-4 of 63 `source.md` files (R2-V1 N-2, R2-V2 N-4); R-commit: committed-between-tasks work without a locator line drops out (INV-010); R9 single writer per ledger, no lock (`refs/ledger.md:149`, base kept); R10 a 100 % bar grants no permission to archive, close terminals, commit or merge, and stage 3 is review or closeout, never finished (base kept); R11 replaced plans: a repair package starts at 0/N (V2 R5); R12 legacy and unsupported plans stay unknown.

### Change 30: One owner-decision list (merge; owner gates)
- **Source**: base owner decisions 1-5; V1 D1-D5; V2 D1-D6; INV items | **Target**: base "Owner decisions" (replace) | **Risk**: Medium, it is the gate list the owner reads.
- **Rationale**: C-032 MERGE 75/75/86; S-010 MERGE; U-016 (BS incorporate row 2); seed brief line 36.
- **Write**: an opening line: "None of these is answered; recommendations are not consent." Then, each with what each answer does: OD-1 central PostgreSQL database: no (recommended) keeps files only; yes adds a database server, credentials, a client library (the package's first) and a writer inside `/sc:implement`. OD-2 new per-task write at task end: no (recommended) keeps the ledger line as the only record; yes edits `/sc:implement` and its mirror and creates a second record that can disagree. OD-3 new spec-record writer (`spec-progress.json` or a wave marker): no in v1 (recommended) leaves non-brainstorm routes unknown; yes edits the spec skills and their mirrors. OD-4 host timer: who installs and owns the `engine tick` cron line (no command installs it) and which stale figure wins, engine health 600 s or observer 1200 s; without it progress is only as fresh as manual sweeps. OD-5 any other new running service (file watcher, separate timer) or the observer deriving on its own cycle: no (recommended); yes changes the reader's one-local-file rule. OD-6 item scope: tasks only (recommended) or also issues and pull requests. OD-7 stage meaning: the three product stages, positive evidence for stage 1, whether `research` counts as stage 1 (V1 and V2 Round 1 gave it index null). OD-8 activity: whether a recent stage-file change counts as active and for how long, and whether finished or idle worktrees get their own count or go under unknown. OD-9 orphan completion: count as done with `unstarted` (default) or keep the stricter rule with reason `orphan-complete`. OD-10 nonconforming ledger lines: unknown (default) or ignore `T<id>-<suffix>:` lines. OD-11 coverage at rollout: unknown rows for legacy and unsupported plans (default) or support them first. OD-12 spec-route scope: brainstorm-only milestones in v1, and the `missing` against `skipped` rule. OD-13 the triage line "Needs a decision from the owner first: yes" (`.dev/issues/1099/issue-summary.md:12`): written by an agent and checked by no person; does it mean OD-1, or something else?

### Change 31: Test plan with ids, fixtures and named test files (merge)
- **Source**: V1 F1-F10 and test-file bullets; V2 T1-T16; base failure rows; R2-V1 N-1 parity; INV fixtures | **Target**: base "Test plan" (replace) | **Risk**: Medium.
- **Rationale**: S-009 MERGE in all three; C-034 MERGE 80/80/94 (drop the atomic-replace and kill-before-rename rows, R2-V2 C-034); U-004, U-015, U-017.
- **Write**: keep the base opening (future checks, fresh fixtures built in `tmp_path`, the removed example package not used, grammar examples from `refs/ledger.md:44-86`). Fixture ids T1-T31, one row each: T1 4 tasks, 2 complete, 1 blocked; T2 re-review duplicate `complete` counts once; T3 regex pin against the `ledger.md` grammar block; T4 reopened task not done; T5 orphan `complete` (copy of `TASK-WF-addMuseEmber10To-20261209-032024` T26-T28) per OD-9 default; T6 blocked, Ruling, complete counts done and `ruled`; T7 cut last line unknown; T8 nonconforming line (`T28-followup: ...`) gives `ledger-nonconforming` with the line number; T9 blocked then `retry` gives `retrying`; T10 pre-start re-pin legal; T11 post-start plan or source change gives `conflict`; T12 empty or headingless plan gives index null; T13 checkbox research file gives `unsupported-plan`; T14 ledger over bound unknown; T15 diff of `sc-implement-protocol/` empty; T16 open/scandir allowlist and AST import ban; T17 session-free fixture gives the same facts; T18 shared package equal then divergent; T19 two bound packages in one worktree sum with `+2 pkgs`; T20 `issue-1454` shape not active; T21 `--commit-tasks` stop at Q8a with locator line stays active; T22 stage `implement` with no bound package gives `package-unbound`; T23 `stage.md` as FIFO, symlink, over 256 bytes, bad first line, and `stage: submit`; T24 brainstorm milestones present, missing-earlier, two matching folders; T25 schema: example validates, unknown field and enum value tolerated by the consumer, `schemaVersion` 2 rejected; T26 100-worktree sweep file stays under the budget and is read; T27 two ticks over unchanged facts stay quiet; T28 observer started in a worktree finds the main-checkout sweep folder; T29 goldens on both paths at 80x10, 116x24, 160x40 and heights 8, 12, 16, 24, 40, ASCII mode, an 80-column label that would wrap is clipped; T30 sweep group off equals the release-1 golden; T31 parity run against `unattended_report.py` and `archive_workspace.py` with the orphan difference recorded. File map: `tests/test_progress.py` (new: T1-T25, T31); `tests/sweep/test_report.py` (`progress` key additive, earlier keys unchanged); `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` (new reads allowed, no writes); `tests/observe/test_sweepfile.py` (T25 consumer side, T26, T28); `tests/observe/test_view.py` (band data from `SweepRead.progress`); `tests/observe/test_render.py` and `tests/observe/test_height_budget.py` (T29, T30); `tests/observe/test_snapshot_schema.py` (snapshot with and without root `progress`). The file for T27 is UNVERIFIED (the sweep module tests were not opened).

### Change 32: Invariant resolutions table (new section 11, from the invariant probe)
- **Source**: INV table and "What to add to the merged specification" | **Target**: new section 11 (append) | **Risk**: Low.
- **Rationale**: INV summary: 14 unaddressed (3 HIGH, 7 MEDIUM, 4 LOW); BS incorporate row 7.
- **Write**: a table with columns id, severity, requirement the spec now states, where, fixture: INV-001 HIGH Change 4, T20; INV-002 HIGH Change 5, T22; INV-003 HIGH Change 18, T26; INV-004 MEDIUM Change 15, T5; INV-005 MEDIUM Change 15, T9; INV-006 MEDIUM Change 15, T8; INV-007 MEDIUM Change 17, T23; INV-009 MEDIUM Change 23, T29; INV-010 MEDIUM Change 4, T21; INV-011 MEDIUM Change 20, T28; INV-008 LOW Change 10 (free-string stage word), T23; INV-012 LOW Change 6 (one stale clock), fixture with `observedAt` 100 s before `collected.end`; INV-013 LOW Change 19, T27; INV-014 LOW Change 4 (main checkout labelled), fixture with a package change in the root checkout. One line notes INV-015 to INV-025 were already addressed. Mark the defaults that wait on the owner: INV-001 (OD-8), INV-002 (OD-7), INV-004 (OD-9), INV-006 (OD-10).

### Change 33: Debate record paragraph (new section 12)
- **Source**: BS metadata and margin analysis; INV summary | **Target**: new section 12 (append) | **Risk**: Low.
- **Rationale**: task requirement; BS lines 8-9, 135-141.
- **Write**: "Three variants (opus architect, sonnet analyzer, haiku backend) were debated over two rounds. Convergence reached 1.0 on 73 points (51 unanimous, 22 by majority). Combined scores of the top two were 0.0045 apart, inside the 0.05 tiebreaker window; the base `haiku:backend` was chosen on debate wins (14 against 11 and 7). The Round 2.5 invariant probe found 25 items, 14 unaddressed (3 HIGH, 7 MEDIUM, 4 LOW), resolved in section 11; it also showed the stage-1 rule and the `units[]` against `worktrees[]` shape were not truly agreed. Owner decisions OD-1 to OD-13 remain open; no person has answered any of them."


## Base weaknesses to fix

| Base weakness | Better source | Fixed by |
|---|---|---|
| Requires a new `spec-progress.json` writer in the recommendation (X-004; withdrawn by its advocate, R2-V3 response 4) | V1 artifact milestones; V2 "no new write" | Changes 3, 9, 28 |
| Atomic replace with a separate lockfile contradicts the existing hard-link then `flock` writer (X-009; withdrawn, R2-V3 response 2) | V2 | Change 16 |
| 300 s `maxAgeSeconds` flags healthy runs as stale (X-001; withdrawn, R2-V3 response 3) | V1 value 1200 s with corrected reason; V2 | Change 6 |
| "Active" from non-archived package or spec record: counts tracked folders in every worktree (A-006) | V1 and V2 R2 `changed_paths` binding, plus INV-001 | Change 4 |
| "No valid plan" left as stage 1 in practice; finished work shows stage 1 (INV-002); empty plan vacuously stage 3 (X-016) | R2-V3 response 9 and INV item 2 | Change 5 |
| Placement "after the count strip" misses the framed path (A-009) | debate, all three | Change 22 |
| Tab/arrow focus and a promise that unreachable rows can be scrolled (X-015, X-012) | V1 | Change 23 |
| Width edges 120/160 instead of the house 116/160 (C-022) | V1 | Change 24 |
| No mock-ups (S-008), no test ids or file map (S-009) | V2 mocks; V1 and V2 tests | Changes 24, 31 |
| 256 KiB progress reserve sized from a fixture, not the 1.23 MB live file (INV-003) | invariant probe | Change 18 |
| Dedupe keys that let different plan hashes count twice (R2-V3 response 6) | R2-V3 itself | Change 7 |
| Absolute citations, no H1, no `issue` front matter (S-001, S-002, S-005) | V1, V2 | Changes 1, 2 |
| Producer location and parser reuse left open (C-014) | V1 module, V2 pin test | Change 13 |
| Database absence left UNVERIFIED (C-033) | V2 recorded search, repeated by the planner | Change 9 |

## Changes NOT Being Made (with rationale)

| Diff point | Non-base approach | Rationale for keeping the base (or the merged choice) |
|---|---|---|
| C-011 | V2 generic `units[] {id, kind}` | V1 (R2-V1 C-011) and V3 (R2-V3 response 11) keep `worktrees[]`; this issue is a worktree dashboard. V2's dissent (R2-V2 C-011, "Still disputed") is recorded in the merged spec's section 4 as a rejected alternative, not hidden (INV summary line 41). |
| C-029, A-006 | V1 "lexically greatest brainstorm folder" fallback | `.dev/brainstorms` is tracked, so it picks the same newest folder in every worktree (R2-V2 N-3; R2-V3 A-006). |
| C-007, X-001 | V1 "10 minute" cadence | Stale comment; the module cadence is 300 s (`module.py:410`, checked). |
| C-020, X-017 | V2 `show_progress` switch off by default | Leaves REQ-1099001 invisible; V2 conceded (R2-V2 response 11). |
| C-026 | V2 reduced export (counts and states only) | A second representation with its own version; V2 conceded (R2-V2 response 7). |
| C-010 | V2 hour estimates | Unmeasured; V2 conceded (R2-V2 response 8). |
| C-004 | V2 copy of the Wave 0 enumerator | `_TASK_HEADING` is the code's managed definition; V2 withdrew (R2-V2 response 4). |
| C-012, X-010 | V2 `int` or string `UNKNOWN` union | Number and string arithmetic; V2 conceded; null plus reason declared instead (Change 11). |
| C-024 | V2 sort by lowest ratio | Rows jump at every task end; V2 conceded (R2-V2 response 6). |
| C-019 | V2 separate PROGRESS frame | Two border rows flip a short framed screen to the plain one (R2-V1 N-5); V2 withdrew (R2-V2 response 9). |
| C-005, X-003 | V1 latest-verdict-only done rule | Counts orphan and reopened tasks (`unattended_report.py:576-585`); V1 conceded (R2-V1 response 1). |
| C-001, X-007 | V1 "to-do package without `FINAL:`" active clause | Tracked folders; `FINAL:` packages awaiting archive must stay visible (X-007 V2). |
| C-003, X-002 | V1 and V2 watcher words as the index | `issue-summary.md:49`; both conceded (R2-V1 response 6, R2-V2 C-003). |
| C-009 | V1 option (f), observer derives each cycle | Breaks the reader's one-local-file rule; kept only as owner decision OD-5. |
| C-029 | V1 and V2 R2 `skipped` inference | V3 R2 new evidence 3; kept as owner question OD-12 with `missing` as the default. |
| C-021, X-012 | V3 Tab/arrow focus list | New key scheme; V3 withdrew (R2-V3 response 8). |
| X-009, C-016 | V3 atomic replace and kill durability | Contradicts the deliberate in-place writer; V3 withdrew. |
| C-006, C-015, C-017, C-018, C-027, X-006, X-008, X-011, X-013 | V1 or V2 forms | V3 judged superior in at least two Round 2 tables; base text kept with the wording edits of Changes 7, 14, 20. |

## Risk Summary

| Change # | Risk | Impact if failed | Rollback |
|---|---|---|---|
| 1, 2 | Low | Headings or citations inconsistent | Restore base headings and citation form |
| 3 | Medium | Summary contradicts later sections | Revert to base summary minus the spec-record sentence |
| 4 | High | Active count wrong; roll-up and rows follow it | Revert to the R2 `changed_paths` rule alone, keep INV-001 as an open risk |
| 5 | High | Bars show the wrong stage or count | Revert to base REQ-1099002 plus the Change 15 done rule |
| 6 | Medium | Stale state disagrees with the sweep line | Keep 1200 s threshold on `observedAt` (R2 consensus) |
| 7 | Medium | Duplicates counted twice or excluded wrongly | Base REQ-1099004 text |
| 8 | Low | Independence untested | Base acceptance lines |
| 9 | Medium | Storage section and summary disagree | Base table plus a note that the spec record is deferred |
| 10, 11, 12 | Medium | Example fails the schema; KPIs name missing fields | Base field list with `maxAgeSeconds` removed |
| 13 | Medium | Parity test hides a real difference | Drop parity, keep the grammar pin |
| 14, 15 | Medium | Rules reject real packages too often (INV-006 rate) | Keep base rules 1-4 with the reason codes only |
| 16 | Medium | Durability claim lost | None needed: the claim was false (X-009) |
| 17, 19, 21 | Low | Guard or test missing | Remove the inserted rule |
| 18 | Medium | Existing `packages` list reduced unexpectedly | Drop progress only, never reduce `packages`, and record INV-003 as open |
| 20 | Medium | Observer still finds no sweep file in a worktree | Fall back to the documented `--sweep-dir` requirement |
| 22 | High | Band invisible or layout flips | Plain-path only, framed path documented as a gap |
| 23, 24, 25 | Medium | Golden screens fail on width or height | V1 formula and V1 column widths |
| 26 | Low | Default screen changes | Base text plus a sweep-off golden |
| 27 | Low | KPI names drift from the contract | Base four KPIs |
| 28 | High | REQ-1099002 coverage misstated | Base section with the writer marked as owner-gated |
| 29, 30 | Low / Medium | A gate or risk missing from the owner list | Base list plus OD-13 |
| 31 | Medium | Test ids do not match fixtures | Base test table plus V2 T3-T5, T15 |
| 32, 33 | Low | Record incomplete | Remove the appended sections |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-22T21:20:00Z
- Note: auto-approval covers this plan only; it answers none of the owner decisions OD-1 to OD-13.
