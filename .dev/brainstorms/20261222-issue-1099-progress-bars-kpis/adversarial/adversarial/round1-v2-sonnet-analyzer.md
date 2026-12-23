---
round: 1
advocate: V2 (sonnet, analyzer)
issue: 1099
checked_on: 2026-12-22
---

# Round 1 opening statement: Variant 2 (analyzer)

Paths are under `src/superclaude/` unless stated. "Checked" means I opened the file or ran a read-only count in this worktree on 2026-12-22. UNVERIFIED means I did not.

## Position summary

V2 has the best root-cause account of why "done over total" goes wrong, the only correct done rule (checked at `skills/sc-implement-protocol/scripts/unattended_report.py:576-585`), and the cleanest "no protocol change" path. The merge should keep V2's counting core, but V2's placement, active-worktree rule and stage mapping are broken, and the merge should take V1's spec-step idea and V3's read and publication discipline where they are better.

## Steelman

### Variant 1 (opus, architect)

V1's strongest argument is that it is the only variant that delivers every requirement in v1. It counts four spec steps (`seed-brief.md`, one file in `enrichment/`, `merged-requirements.md`, `return-contract.yaml`) from the brainstorm's own wave exit criteria (V1 section 7, citing `skills/sc-brainstorm-protocol/SKILL.md:170,308,317,337`), labels them `basis: artifact-presence`, and never shows them as a percentage of effort. That is honest, and it needs no protocol edit. V1 also has the best independence test: wrap `open` and `os.scandir`, check every path against an allowlist, and ban imports by AST scan (V1 REQ-1099006), which is stronger than my grep for the word "report". Its adapter seam (a dict from stage word to a function) is a clean extension point, and tying the block to `show_sweep` avoids an invisible default. It also correctly leaves the screen non-interactive in v1, which is scope discipline.

### Variant 3 (haiku, backend)

V3's strongest argument is that a progress bar is only as good as its failure behaviour, and V3 is the only variant that designs it. It reads plan and ledger as a pair with one retry then `conflict`, parses strictly (a truncated tail gives unknown, never a new completion), and refuses a tail-derived total over the size limit. It adds `revision`, `coverage` and `omittedWorktrees`, so a consumer can tell "partial" from "complete". It is right that `parse_sweep` must change: the reader keeps only named fields (`cli/observe/sweepfile.py:280-314`, checked). It is right that the existing probe cannot count tasks (`cli/sweep/probes.py:810-822`). And it is the only variant that says plainly that the ledger has no writer lock, so a reader cannot detect valid-looking concurrent appends (`ledger.md:149`). On several points it is better than V2.

## Strengths claimed

1. **Root cause of the mismatch, stated and checked.** The ledger lists only task ids that were started; the total is counted once at Wave 0 and passed as `--tasks-total`, never stored (`skills/sc-implement-protocol/refs/unattended.md:38,103`, checked). So any "completed over total" needs a second source, and that source can change. V1 and V3 reach a hash guard without naming this cause, so they cannot tell when it is needed.
2. **The only done rule that matches the executor.** `unattended_report.py:576-585` counts a task only when `0 <= last_start < last_verdict` and the latest verdict is `complete` (checked). V2 and V3 match; V1's "latest complete or blocked line is complete" counts orphan and reopened tasks (diff X-003, C-005). My measured case, `TASK-WF-addMuseEmber10To-20261209-032024`, has 28 distinct `complete` ids but 25 start lines: V1 shows 28, the executor shows 25.
3. **Correctly refuses `PackageRecord.active`.** `probes.py:1315-1319` defines active as "the one status call lists a path inside the package folder", so committed work reads inactive (checked). V1 and V3 never examine it. (My replacement rule fails; see Concessions.)
4. **No new write, with a test that proves it.** T15 asserts the diff of `skills/sc-implement-protocol/` is empty. V3's `spec-progress.json` edits spec skills and their `plugins/` mirrors, which V3 never lists as a risk (diff X-004).
5. **Publication matches the existing writer.** The sweep creates `latest.json` once by hard link ("a replace would detach a viewer that already opened the first one") and later writes in place under `flock` (`cli/sweep/commands.py:299-317`, checked). V2 relies on that. V3's atomic-replace rule contradicts it (diff X-009).
6. **Parser placement and a drift guard.** Whether package code may import a skill script after install is unknown, so V2 re-implements six regexes and pins them to the `ledger-grammar-block` text with test T3. V1 and V3 leave it open (V3: "inspect first").
7. **Never prints a wrong fraction.** `total=UNKNOWN` with `totalState`, a bar drawn as unknown, and a percent that is never stored (U-013) mean two fields cannot disagree.
8. **Measured, not asserted.** R6 measures 14 of 35 to-do ledgers disagree with their plan headings, which the diff reproduced. V1's evidence is 3 done packages.
9. **Owner questions the others skip.** D5 (who runs the sweep on a timer) and D6 (what the triage line "needs a decision from the owner: yes" means).

## Weaknesses identified in other variants

1. **V1 done rule is wrong** (see Strength 2). Its fixture F2 tests duplicate `complete` lines but not orphan or reopened ones, so its tests would pass the wrong rule.
2. **V1 total rule is a heading regex.** V1 admits `/sc:implement` also accepts checkbox and numbered plans (its risk 2, `skills/sc-implement-protocol/SKILL.md:94-96`) and returns `total unknown`. V2's Wave 0 rules plus the hash pin cover more plans. Cost: V2 must copy those rules (R2 drift risk).
3. **V1 states a stale cadence.** "10 min per `commands.py:103`" is a stale comment; the sweep is a tick module with `cadence_s=300.0` (`cli/sweep/module.py:410`, checked). V1's stale flag at 1200 s inherits the error.
4. **V1 is inconsistent on large ledgers.** Section 3 says tail read, counts unknown; section 4 says `partial`. `probes.py:810-822` returns only a `FINAL:` flag, so no tail count exists (X-013).
5. **V1 and V3 hide the plan edit rule.** Both flag a changed plan hash without separating before and after the first start (A-004). V3 at least says "after execution starts".
6. **V3 adds a spec writer in v1.** `spec-progress.json` with generation counter, lock and fsync is a new protocol others depend on, for a value (sub-stage count) V3 cannot show until every spec skill adopts it. REQ-1099002 stays unmet.
7. **V3's stale rule can misfire.** `maxAgeSeconds` 300 from `observedAt`, while the sweep runs about every 300 s (`module.py:410`; the diff puts runs 270 to 330 s apart, UNVERIFIED by me) plus up to 100 s run time (`module.py:411`), so a healthy sweep can show stale. The observer's existing `--sweep-max-age` avoids a second clock.
8. **V3 defers core decisions.** No module, no reuse decision ("inspect the existing plan parser first"), no mock-ups, no test-file mapping; about a third of the text is publication rules. Several are right (U-019 to U-023) but belong in a producer-rules section, not the contract section.
9. **V3 contradicts itself on reach.** "Only the project row when fewer than three rows fit" cannot coexist with "all reachable by scrolling" (X-015). Tab focus and arrow selection are new interaction for a v1 the issue did not ask to be interactive.
10. **None of the three** checked that `.dev/tasks` is tracked (see A-006) or where the band lands in the framed screen (see A-009). V2 shares both faults.

## Concessions

1. **Placement is wrong as written.** `render.py:1418` builds `top = head + gap_part + tail`, but the framed ledger receives only `title_lines` and `outside` (`render.py:1427-1431`) and builds its own panes (`render.py:1205-1214`). In the common framed screen my head band never appears. The fix is a PROGRESS pane inside `_framed_ledger` (sized by `render.py:1222`) plus the plain-head fallback.
2. **My active-worktree rule fails.** "At least one package folder under `to-do/`" is true of every worktree (A-006). Rejecting `PackageRecord.active` was right; replacing it with folder presence was not.
3. **Stage mapping contradicts the source note.** `.dev/issues/1099/issue-summary.md:49` says the watcher stage words are "not the same as the proposed 1-of-3 measure" (checked). I raised it as D1 but still defaulted to those words.
4. **I missed `module.py`.** I wrote that no timer exists and left cadence UNVERIFIED because I read only `sweep/commands.py`; `module.py:410` has `cadence_s=300.0`.
5. **Hash guard is too eager.** Before the first `start` a differing hash is re-pinned legally (`skills/sc-implement-protocol/refs/managed-workspace.md:44`, checked). `plan-changed` must apply only once a start line exists.
6. **Internal arithmetic error.** "Up to 4 worktree rows" against "band-1 rows" (5 at band 6) (X-014).
7. **Dedupe key is weak.** `shared_package_ids` flags only packages changed in two worktrees (diff on `classify.py:587-603`, UNVERIFIED by me).
8. **No aggregation rule** for two live packages in one worktree (C-002); V3's sum rule is better.
9. **REQ-1099002 is only partly met in v1** (`substages: null`), and `show_progress` default-off hides REQ-1099001 (X-017). `parse_sweep` needs real work; my "already tolerates extra fields" hid that (X-011).
10. **The `int | "UNKNOWN"` union** in `items.total` is awkward for non-Python consumers; null plus a state enum is simpler.

## Shared assumptions

A-002: REJECT
Checked: `.dev/tasks/to-do` has 105 folders, 13 with no `<id>.md`, 70 with no `progress.md`. Merged spec: a package is measurable only when `<id>.md` exists; other folders are excluded from bars and counted as `not-a-plan`, never as active.

A-004: REJECT
`managed-workspace.md:44`: before the first `T<id>: start`, a differing hash is re-pinned by a new `PLAN:` line. Merged spec: `plan-changed` only when a start line exists; with zero starts, count from the current plan bytes and mark `unstarted`. Also compare `source_sha256` (`ledger.md:242`).

A-005: REJECT
One bar per worktree assumes one live plan. The diff counts 28 to-do packages with a start and no `FINAL:` (UNVERIFIED by me). Merged spec: the unit is (worktree, package); the worktree row shows the most recently active live package plus `+N`, and the roll-up sums distinct packages.

A-006: REJECT
Checked: each worktree holds its own checkout of `.dev/tasks/to-do` (Coordinator 109, issue-1099 108, issue-1301 108, issue-1104 107, issue-1332 107; 29 worktrees). Folder presence says nothing about who works on it. Merged spec: active needs per-worktree evidence: the package has a `start` and no `FINAL:` and is changed in this worktree (sweep `active`) or its ledger is newer than a stated window, and the worktree issue comes from the untracked `.dev/issues/<N>/stage.md` (V1's clause; present in 27 of 29 worktrees, checked).

A-007: QUALIFY
`module.py:410` gives `cadence_s=300.0`; whether a host cron runs the tick is not provable from the repo (`core/WORKER-CONTRACT.md:161-163` per the diff, UNVERIFIED by me). Merged spec: promise "one sweep plus one observer poll", show age, use the observer's existing stale threshold, and list the cron line as owner decision D5.

A-008: QUALIFY
The sweep reads only the 35 to-do ledgers that exist (budget 90 s total, 10 s per call, `probes.py:196-197`), but adding a plan read and hash per package times 29 worktrees is unmeasured. Merged spec: a fixture test with 29 worktrees and a time bound, and the added reads inside the existing `_inside` and size guards.

A-009: REJECT
Checked: `render.py:1418,1427-1433` discard `head` on the framed screen. Merged spec: add a PROGRESS pane to `_framed_ledger` (reduce `capacity` at `render.py:1222`) and to `_plain_ledger`; test at heights 8, 12, 16, 24, 40.

A-010: REJECT
Checked: `parse_sweep` (`sweepfile.py:268-314`) builds `SweepRead` from named fields only; unknown keys are dropped, so "one more key" delivers nothing. Merged spec: extend `SweepRead` and the parser, pass every progress string through `sanitize`, and note the sweep envelope is snake_case while the contract is camelCase (pick one casing and say so).

A-014: QUALIFY
`stage.md` is written only by issue-pipeline workers (`cli/issue_pipeline/discover.py:240,283`) and renamed `stage.done` after the coordinator acts. Merged spec: sub-stage progress is defined per spec route; brainstorm gets artifact-presence steps (V1) labelled by `basis`, other routes show n/a until a gated marker (D4) exists.

A-015: QUALIFY
The contract itself is transport-free, but all three embed it only in `latest.json`. Merged spec: define the standalone document as the contract (same object, validated alone), name `latest.json` key `progress` as the first transport, and say where another dashboard reads it. No new command in v1.

A-016: QUALIFY
`sweepfile.py:4,197,264,303` pass kept strings through `sanitize`. Safe only if the new reader goes through the same path. Merged spec: every file-derived string (`label`, `sources[].ref`, package id) is sanitized and length-capped in the reader, and a test injects control characters.

## Per-point verdicts

| point | superior approach | confidence % | evidence (at most 2 sentences) |
|---|---|---|---|
| S-001 | V2 | 55 | Numbered H2 and H3 per REQ keep REQ-to-section traceability. Cosmetic. |
| S-002 | MERGE | 50 | `issue` key (V1, V2) plus `status` and `created` (V2) all help the merge. |
| S-003 | V2 | 60 | A `Source:` line per REQ with relative paths is traceable and short. V3's absolute paths are long. |
| S-004 | MERGE | 60 | V3's integrity rules are valuable but belong in a producer-rules section, not inside the contract. |
| S-005 | V2 | 60 | Relative `file:line` with a read-date stamp is checkable. |
| S-006 | V2 | 70 | The preamble defines UNVERIFIED and uses it on every unchecked fact, including table cells. |
| S-007 | V2 | 55 | Lettered rows let owner decisions refer to an option. |
| S-008 | V2 | 65 | One mock per width class is directly testable. |
| S-009 | MERGE | 60 | V2's T-ids mapped to existing test files, plus V3's failure injection. |
| S-010 | V2 | 60 | One list D1-D6 avoids V1's Q-to-D duplication. |
| S-011 | V2 | 65 | Ids and a measured risk (R6) beat unlabelled bullets. |
| C-001 | MERGE | 70 | A-006 breaks all three rules; V2 is right to refuse sweep `active` (`probes.py:1315-1319`), V1's untracked `stage.md` is the only per-worktree signal. |
| C-002 | V3 | 60 | `packages[]` with a sum rule; V2 has `sources[]` but no aggregation rule. |
| C-003 | MERGE | 55 | `issue-summary.md:49` says watcher words are not the 1-of-3 measure; V3 defines its own but "stage 3 = all done" is vacuous for an empty plan (X-016). Owner decision either way. |
| C-004 | V2 | 70 | Wave 0 rules plus hash pin cover more plan forms than V1's heading regex. Cost is a second copy of the rules. |
| C-005 | V2 | 90 | `unattended_report.py:576-585` is exactly V2's rule (checked). |
| C-006 | MERGE | 65 | V2's UNKNOWN guard plus V3's "only after execution starts" (`managed-workspace.md:44`). |
| C-007 | V3 | 60 | V3 promises only one sweep plus one poll; V1's 10 min is stale and V2 missed `module.py:410`. |
| C-008 | V2 | 65 | Reusing the observer's `--sweep-max-age` avoids V3's second clock, which can flag a healthy 300 s sweep stale. |
| C-009 | V2 | 70 | Pure derive needs no spec writer; V3's hybrid adds one (X-004). |
| C-010 | V2 | 50 | Hours marked "my estimate" are falsifiable, though unmeasured. |
| C-011 | MERGE | 60 | V2's generic `units[]` fits "source-agnostic"; V3's `revision`, `coverage`, `observedAt` envelope is worth adding. |
| C-012 | MERGE | 55 | The snapshot says UNKNOWN is a string (`snapshot.schema.json:4`), but a union type is awkward; use null plus a state enum. |
| C-013 | V2 | 55 | Ignoring unknown enum values keeps v1 stable; V3 is honest that closed objects need schema edits. |
| C-014 | MERGE | 65 | V1's module location and import ban plus V2's regex pin against `ledger.md`. |
| C-015 | V3 | 65 | Full bounded parse, unknown when over limit; V1's tail read has no defined result (X-013). |
| C-016 | V2 | 70 | Matches the writer's hard-link-then-flock design (`commands.py:299-317`). V3 adds paired reads, worth taking. |
| C-017 | V3 | 65 | Dedupe by package, plan hash and task id survives unchanged packages; V2's `shared_package_ids` does not (diff, UNVERIFIED). |
| C-018 | V3 | 55 | Invariants `complete + open = total` are testable. |
| C-019 | NEITHER | 70 | Head placement is discarded by the framed ledger (`render.py:1418,1427-1431`); a pane is needed. |
| C-020 | MERGE | 55 | A `show_progress` switch with a golden test, but default tied to `show_sweep` so it is visible. |
| C-021 | V1 | 60 | No interaction in v1 is scope discipline. |
| C-022 | NEITHER | 50 | Widths are tunable; any set passes if tests bound line width. |
| C-023 | V2 | 50 | Formula tied to `MIN_LEDGER_ROWS` with a measuring test, but it must be rebased on `render.py:1222`. |
| C-024 | V2 | 55 | Blocked first surfaces attention. |
| C-025 | MERGE | 50 | V2's `4/?` plus V1's named reasons (`plan changed`). |
| C-026 | V2 | 55 | Counts and states only, no label text, limits the export surface. |
| C-027 | V3 | 80 | `parse_sweep` keeps named fields only (checked). |
| C-028 | MERGE | 50 | Four KPIs at 80 columns (V3) from a six-item catalogue (V2). |
| C-029 | MERGE | 55 | V1 gives a labelled v1 count; V2 and V3 correctly say prose cannot be counted. Brainstorm artifact steps with `basis`; other routes n/a. |
| C-030 | V2 | 55 | Legacy ledgers are `unpinned`, out of v1; the sweep scans only `.dev/tasks`. |
| C-031 | V1 | 65 | `open`/`scandir` allowlist and AST ban beat a grep for "report". |
| C-032 | V2 | 60 | D5 (sweep timer) and D6 (triage line) are real gates the others skip. |
| C-033 | V2 | 70 | Searched for psycopg, asyncpg, sqlalchemy, postgres (0 hits). |
| C-034 | MERGE | 65 | V2's grammar pin and T15, V1's AST test, V3's failure injection. |
| X-001 | MERGE | 70 | Cadence is 300 s (`module.py:410`); V3's value is right but its staleness rule misfires. |
| X-002 | MERGE | 55 | See C-003; owner decision D1. |
| X-003 | V2 | 90 | Code matches V2 and V3 (checked). |
| X-004 | V2 | 85 | The seed constrains `/sc:implement` writes, and V3's spec write edits other protocols and mirrors. |
| X-005 | MERGE | 55 | See C-029. |
| X-006 | V3 | 65 | V2 has the right idea with a wrong key; dedupe by identity and plan hash. |
| X-007 | V2 | 55 | Show `awaiting-final` rather than hide packages waiting for archive. |
| X-008 | V3 | 70 | Only after execution starts (`managed-workspace.md:44`); V2 and V1 need the fix. |
| X-009 | V2 | 85 | Existing writer is hard link then in-place `flock`; V3's replace contradicts it. |
| X-010 | V2 | 70 | The snapshot schema line 4 says UNKNOWN is a string; V1 attributes a null rule to it that is not there. |
| X-011 | V3 | 80 | See C-027. |
| X-012 | V1 | 60 | See C-021. |
| X-013 | V3 | 70 | V1 contradicts itself; V3's rule is defined. |
| X-014 | NEITHER | 90 | My own 4 against 5 rows error; the merged spec has one rule from the band formula. |
| X-015 | NEITHER | 75 | V3 contradiction; resolved by the V1 and V2 no-interaction v1. |
| X-016 | V2 | 55 | V2's stage by package and start-line presence needs no vacuous case, but must say empty plan is `not-started`. |
| X-017 | MERGE | 55 | Default must be visible; tie to `show_sweep` as V1 does, keep V2's golden test. |
| A-002 | REJECT | 90 | 13 of 105 to-do folders have no plan file (checked). |
| A-004 | REJECT | 90 | `managed-workspace.md:44` (checked). |
| A-005 | REJECT | 70 | Many live packages per checkout; count UNVERIFIED by me. |
| A-006 | REJECT | 90 | Every worktree holds about 105 to-do folders (checked). |
| A-007 | QUALIFY | 70 | Cadence is in `module.py:410`; the cron line is unprovable from the repo. |
| A-008 | QUALIFY | 60 | Cost unmeasured; needs a bounded fixture test. |
| A-009 | REJECT | 90 | `render.py:1418,1427-1433` (checked). |
| A-010 | REJECT | 90 | `sweepfile.py:268-314` (checked). |
| A-014 | QUALIFY | 70 | `stage.md` is issue-pipeline only (`discover.py:240`). |
| A-015 | QUALIFY | 65 | Contract is transport-free but no consumer path is named. |
| A-016 | QUALIFY | 70 | `sanitize` covers the reader only if the new fields go through it. |
