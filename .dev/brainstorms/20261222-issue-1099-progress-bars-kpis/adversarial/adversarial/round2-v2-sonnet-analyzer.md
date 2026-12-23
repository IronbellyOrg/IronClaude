# Round 2 rebuttal: Variant 2 (sonnet, analyzer)

Paths are under `src/superclaude/` unless they start with `.dev/` or `docs/`. "Opened" means I read the lines in this round on 2026-12-22. "Counted" means a read-only shell count in this worktree. UNVERIFIED means I did not open it. I speak second: this answers V1's Round 1, V3's finished Round 1 (144 lines; its two placeholders are filled and it gives verdicts on every S-, C-, X- and A- point) and V1's Round 2.

## Responses to criticisms
1. **Done rule, hash guard, cadence, placement, active rule, stage words, row count, `UNKNOWN` union, `show_progress` default, "reader already tolerates extra keys", weak dedupe key, no aggregation rule (V1 and V3 Round 1).** All conceded in my Round 1 and still conceded. Nothing here needs a new defence. The one fix I now change again is placement (response 9).
2. **"V2 does not meet REQ-1099002 in v1" (V1 weakness 1).** Fair, and I now move. V1's four brainstorm artifacts are the wave exit files (diff C-029; V1 R2 resp. 7). Ship them as "artifact milestones" with `basis: artifact-presence`, never inside the task total, with V1's skip rule (a later file marks an earlier missing step `skipped`). My `substages: null` stays for every route that is not brainstorm. I still hold that file presence is not proof of success (V3 weakness 3); the label says so.
3. **"Open `kind` pushes branching onto consumers" (V1 strength 2).** Partly countered. `kind` is a display label, not a branch: REQ-1099006 asks for a source-agnostic contract, and a CI or database feed has no worktree. V1's R2 shape `worktrees[]` bakes the worktree into the wire format. I keep a generic `units[]` and take V3's `packages[]` and V1's `basis` inside it (C-011).
4. **"Wave 0 rules cover more plans than a heading regex" (my own Round 1 weakness 2; V1 R2 resp. 2).** I withdraw it. Opened: `skills/sc-implement-protocol/scripts/archive_workspace.py:68-70` defines `_TASK_HEADING`, and `:336-338` refuses an archive without unique headings. Managed means front matter `schema: workflow-plan/1.2` (`refs/managed-workspace.md:7`). Counted: 62 of the 108 to-do folders carry that schema line and all 62 plans have task headings. The 29 plans with no heading are research task files with 64-85 checkboxes each (for example `TASK-RESEARCH-issue-watcher-20261107-064950`), which are not managed. So the total is `_TASK_HEADING` with uniqueness, valid only for a managed plan. My copied Wave 0 enumerator is dropped.
5. **My R6 "14 of 35 to-do ledgers disagree with their plan" (V1 and the diff repeated it).** I withdraw it as a drift number. Counted today: only 3 of 35 ledgers have a plan hash that differs from the latest pin (2 of them with a start line), and 1 has a differing source hash. The other 11 of the 14 are packages still in progress (fewer `complete` ids than headings), which is normal. The honest drift rate is about 2 of 28 started packages, so the hash guard is a rare-case guard and `plan-changed` must stay rare.
6. **Row order "lowest ratio first" (V1 R2 resp. 13; V3 verdict C-024).** Conceded: ratio ordering makes rows jump at every task end. Blocked first, then stage, then label.
7. **Export "counts and states only" (V1 resp. 12).** Conceded. One document, one schema, exported unchanged under `progress`; every string goes through `sanitize` and the raw identity is kept separately (V3 A-016 point: cleaning must not merge two identities).
8. **Hours in the effort column (V3 verdict C-010).** Conceded: they were my estimate and unmeasured. Use words.
9. **My concession-1 fix, a separate PROGRESS frame (V1 N-5).** Withdrawn. Opened: `cli/observe/render.py:1222-1224` returns `None` from `_framed_ledger` when `capacity` falls under `MIN_LEDGER_ROWS`, and `:1427-1436` then falls back to the plain head. A frame costs two border rows (V1's `FRAME_ROWS`, UNVERIFIED by me), so my frame would flip a short framed screen to the plain one. Lines inside the OBSERVATION pane (`:1205-1210`) cost no border rows.
10. **V3's point that a tolerant consumer cannot validate against a closed schema (V3 weakness 7).** Conceded. Producer output validates against the closed schema; a consumer validates only the fields it knows (a projection) and ignores the rest.
11. **V1 weakness 2 and V3 weakness 6 (invisible default).** Conceded; progress follows `show_sweep` (`observe/commands.py:272` passes it on, per the diff). I keep one golden test that a run with the switch off is byte-identical to release 1.

## Updated assessment of the other variants
- **V1 (opus, architect).** Went from my main target to my closest ally. It conceded the done rule, cadence, placement, active rule, roll-up and pin guard, and its Round 2 added three facts I had missed and have now opened: the tasklist locator (`skills/sc-issue-protocol/refs/claim.md:136`), the archive script as a second parser (`archive_workspace.py:344-368`), and the OBSERVATION-pane placement. I now rank V1's producer location, allowlist tests and milestone count above my equivalents. Two V1 positions I still reject: the "lexically greatest brainstorm folder" fallback (see New evidence N-3) and a `worktrees[]` wire format.
- **V3 (haiku, backend).** Judged on the finished file, V1's "missing verdicts" complaint is a timing artifact and does not stand: every S-, C-, X- and A- row is there. V1's other complaint does stand: confidence is 90-98 on cosmetic rows (S-001 at 92), so V3's numbers do not separate strong from weak. V3 withdrew atomic replace, the 300 s stale limit, the 120-column edge and its two contradictions, and conceded that a folder is not ownership. What I take from it: `packages[]`, `revision`, `observedAt`, `coverage`, pre-start versus post-start pin rule (including `source_sha256`), strict full parse with unknown over a size bound, and the "100% grants no permission" rule.
- **What changed in my view.** I no longer think "derive from the ledger" needs a Wave 0 copy; I thought V1's heading rule was weak and it is the code's own definition. I now think the biggest unsolved risk is ownership (which worktree owns a package), not counting. The counting core is settled by three independent parsers that agree.

## New evidence
- **N-1: who runs the sweep on a timer.** Grep for `crontab` under `src/superclaude` finds exactly two lines. `cli/engine/cli.py:3` (opened) says "Nothing starts `engine tick` in Stage 1: no crontab line". `core/WORKER-CONTRACT.md:168` (opened) says the `coord_watch` module of the same tick "runs from one owner-approved crontab line", and that `superclaude engine status` shows its health. So an approved host line is documented, and no command in the repo installs it. The sweep module is due every 300 s (`cli/sweep/module.py:410`), and `cli/engine/schedule.py:20,61,75` (opened) lets a run start `cadence_s - 30` after the last cycle, so runs are 270 to 330 s apart.
- **N-2: three different "stale" numbers exist.** `engine status` calls a tick module unhealthy when its last complete scan is older than 600 s (`cli/engine/cli.py:25-26,134-145`, opened). The observer defaults `--sweep-max-age` to 1200 s with a stale comment about a "10 minute sweep job" (`cli/observe/commands.py:102-104`, opened). V3 proposed 300 s. A dashboard that shows "fresh" for 600-1200 s while `engine status` says unhealthy is a wrong-signal window. This belongs in owner decision D5, not in the contract.
- **N-3: `.dev/brainstorms` and `.dev/issues` are tracked, like `.dev/tasks`.** Counted: `git ls-files` lists 3761 files under `.dev/brainstorms` (108 folders, only 11 with `issue-<digits>` in the name) and 4878 under `.dev/issues`. So V1's last fallback for binding a spec folder, "the lexically greatest name", picks the newest committed folder in every worktree: the same trap as A-006. Untracked evidence (this run's own folder and `stage.md` show as `??`) is per worktree. Counted: 29 `stage.md` files across 31 worktrees, and no `stage.done` anywhere right now.
- **N-4: the tasklist locator binds almost nothing today.** Counted: only 2 of 63 to-do `source.md` files have a `# Summary: #<N> ` line in the first five lines (V1 said 4; I did not reproduce 4). The rule (`claim.md:136`, opened) is correct and strict, but it cannot be the main binding. `changed_paths` is: the sweep's one status call uses `--untracked-files=all` (`cli/sweep/probes.py:103-109`), `_package_active` tests it per worktree (`:1315-1319`), and `WorktreeState` already carries `dev_tasks_unsaved` (`:1304`).
- **N-5: parsers.** No module under `cli/` imports a skill script. Grep for `superclaude.skills`, the script folder and both script names finds one hit: a docstring at `cli/swarm/recipes/bare_review_v1.py:208`. V1's "0 imports" holds. So the producer is a third copy, and the drift guard is a parity test over shared fixtures plus my grammar pin against `ledger.md`.
- **N-6: counted census today (the tree moved since the diff).** 108 to-do folders (diff: 105); 35 with a ledger; 28 with a start and no `FINAL:`; 6 with `FINAL:`; 70 with no `progress.md`; 13 with no plan file. These are consistent with the diff apart from the folder total.
- **N-7: width classes.** `observe/terminal.py:21-24` (opened): `MIN_WIDTH` 80, `LINE_WIDTH` 116, `FULL_WIDTH` 160. V1 is right that the house edges are 116 and 160.

## Merged-spec resolutions
- **C-001 (active worktree).** A worktree is active when its own sweep `changed_paths` names a path inside a managed package folder or a `.dev/issues/<N>/stage.md` or `stage.done`; folder presence alone never counts, and a worktree with only weak evidence goes to `unknownWorktrees`. Changed my mind: my "any package under `to-do/`" rule is dead; I take V1's `changed_paths` binding. Stated limit: committed, idle work drops out of the active count.
- **C-002 (several packages).** Each unit has `packages[]`; the unit's task count is the sum over its distinct owned packages and the label shows `+n pkgs` above one. Changed: V3's shape replaces my `sources[]` with no aggregation rule.
- **C-003 (stage "of 3").** The raw watcher word is carried for display only; `index` and `of` come from one adapter, with the default: 1 when no valid managed plan is bound, 2 when a bound plan has an incomplete task, 3 when all tasks are complete and the package awaits final review or archive, null for an empty or headingless plan. It stays an owner decision (D1; `.dev/issues/1099/issue-summary.md:49` keeps the two apart). Changed: dropped watcher words as the index.
- **C-005 (done).** A task is done when its latest verdict is `complete` and its latest start precedes it (`unattended_report.py:576-585`); `archive_workspace.py:366-368` independently clears a completion on a new start. Ruled completions count and carry a `ruled` count. Unchanged, now backed by two parsers and a parity test.
- **C-007 (freshness).** The spec promises "one sweep run plus one observer poll", states the 300 s cadence and the host-line dependency (N-1), shows `observedAt` on screen, and carries no `maxAgeSeconds`. Changed: I now state the cadence; D5 also asks the owner to reconcile 600 s (engine health) with 1200 s (observer).
- **C-009 (storage).** Derive at read time inside the sweep and publish under key `progress` of `latest.json`; V3's `spec-progress.json` writer is a later, owner-gated adapter; T15 proves `sc-implement-protocol/` has no diff. Changed: brainstorm milestones (V1) are the v1 spec adapter.
- **C-011 (contract).** Envelope `schemaVersion, revision, generatedAt, observedAt, coverage` (V3); `project{...}` roll-up; `units[]{id, kind, label, stage{word,index,of}, packages[]{packageKey, planSha, state, tasks{done,total,blocked,ruled}}, steps, basis, phase}`. Unknown is null plus a `state` word, declared as a deviation from `snapshot.schema.json:4`; no percent is stored. Changed: dropped the `"UNKNOWN"` union and flat `items`. Still disputed with V1: `units[]` against `worktrees[]`.
- **X-001 (cadence against stale).** Cadence 300 s; the stale test is the observer's single threshold applied to `observedAt`, with no second clock in the contract (a healthy run can be 330 s apart plus up to 100 s of run time, `module.py:411`). Changed: I concede the number and credit V3 for it.
- **A-005 (one package per worktree).** REJECT. The roll-up keys a package by (package id, plan hash) and counts it once; copies with different hashes are excluded and `coverage` becomes `partial`.
- **A-006 (folder presence means work).** REJECT. Evidence per worktree only (C-001); the brainstorm folder is bound by `changed_paths` or an explicit `issue-<N>-` name, else the spec steps show unknown (N-3). Changed: I also reject V1's lexically-greatest fallback.
- **A-007 (sweep runs often enough).** QUALIFY. See C-007 and N-1, N-2; the host line is an owner fact, and the screen shows age either way.
- **A-009 (head rows are absorbed).** REJECT. Progress lines go inside the OBSERVATION pane (`render.py:1205-1210`) and into the plain head; rows shown = `min(wanted, capacity_without_progress - MIN_LEDGER_ROWS)` so `_framed_ledger` never returns `None` because of progress (`:1222-1224`); golden tests at heights 8, 12, 16, 24, 40 on both paths. Changed: I dropped my own PROGRESS-pane fix.

## Per-point verdicts, round 2
| point | superior approach | confidence % | evidence (at most 2 sentences) |
|---|---|---|---|
| S-001 | MERGE | 50 | H1 plus numbered H2 (V1, V2) lets sections be cited; V3's unnumbered form loses nothing else. Cosmetic. |
| S-002 | V2 | 60 | `issue`, `created` and `status` say what the file is; V3 drops `issue`. |
| S-003 | V2 | 60 | A `Source:` line per REQ with relative paths is checkable; V3's absolute paths name one checkout. |
| S-004 | MERGE | 75 | All three agree V3's integrity rules matter; give them a producer-rules section, not the contract field list. |
| S-005 | MERGE | 50 | Relative `file:line` with a stated root and read date; absolute paths only for files outside the repo. |
| S-006 | V2 | 70 | One defined UNVERIFIED label used on every unchecked fact, tables included. |
| S-007 | MERGE | 55 | Lettered rows (V1 and V2) let decisions point at one option; V3's table has no letters. |
| S-008 | V2 | 65 | One mock per width class turns straight into golden screens. |
| S-009 | MERGE | 80 | V2's T-ids mapped to existing test files plus V3's failure-injection rows plus V1's parity and allowlist tests. |
| S-010 | MERGE | 65 | One list (V2) with accept-or-request alternatives (V3); V1's Q and D duplicate each other. |
| S-011 | V2 | 60 | Risk ids with a measured count beat bullets, but R6 must be corrected (response 5). |
| C-001 | MERGE | 80 | `changed_paths` binding (V1 R2; `probes.py:103-109,1315-1319`); the three original rules all fail on tracked `.dev/tasks`. |
| C-002 | V3 | 85 | `packages[]` with a sum is the only shape that fits 28 started packages (counted). |
| C-003 | MERGE | 65 | V3's lifecycle as default, raw word display-only; owner decision, per `issue-summary.md:49`. |
| C-004 | MERGE | 75 | `_TASK_HEADING` with uniqueness (`archive_workspace.py:68-70,336-338`) for managed plans only; 62 of 62 managed plans have headings (counted). V2's Wave 0 copy is dropped. |
| C-005 | V2 | 92 | `unattended_report.py:576-585` and `archive_workspace.py:366-368` agree with V2 and V3, not with V1's original. |
| C-006 | V3 | 90 | Guard only after the first start and check `source_sha256` too (`archive_workspace.py:347-352`); 2 of 28 started packages differ (counted). |
| C-007 | V3 | 80 | "One sweep plus one poll" is the only promise the evidence supports (N-1). |
| C-008 | MERGE | 70 | Observer's single threshold plus `observedAt` in the contract; engine 600 s against observer 1200 s goes to D5 (N-2). |
| C-009 | MERGE | 80 | Derive in the sweep (V1, V2); brainstorm milestones as the v1 spec adapter; V3's writer later and gated. |
| C-010 | V3 | 55 | Relative words; hour figures were unmeasured. |
| C-011 | MERGE | 75 | V3's envelope and `packages[]`, V1's `basis` and typed stage, V2's generic `units[]` and no stored percent. |
| C-012 | V3 | 70 | Null plus a state word; declared deviation, because `snapshot.schema.json:4` says the string UNKNOWN. |
| C-013 | MERGE | 70 | House additive rule, V3's closed-object honesty, V1's enum rule marked as an extension. |
| C-014 | MERGE | 80 | `contracts/progress.py` (V1) plus a parity test over `unattended_report.py`, `archive_workspace.py` and the `ledger.md` grammar block (V2). No `cli/` module imports a skill script (N-5). |
| C-015 | V3 | 85 | Full bounded parse, unknown over the bound; `_ledger_has_final` returns only a flag (`probes.py:810-822`, per diff). |
| C-016 | MERGE | 80 | Keep the existing in-place `flock` writer (V2); add V3's paired plan-and-ledger read. |
| C-017 | V3 | 80 | Key by package and plan hash; V2's `shared_package_ids` only fires for changed packages (`classify.py:587-603`, per diff). |
| C-018 | V3 | 75 | `complete + open = total` and `blocked <= open` are testable invariants. |
| C-019 | NEITHER | 90 | Inside the OBSERVATION pane and the plain head (`render.py:1205-1210,1222-1224,1427-1436`). |
| C-020 | V1 | 85 | Tie to `show_sweep`; keep a golden test with it off. |
| C-021 | V1 | 60 | No new focus mode in v1; reachability of hidden rows is a recorded follow-up and the export carries every row. |
| C-022 | V1 | 60 | 116 and 160 are the house edges (`observe/terminal.py:21-24`); V3's 120 was withdrawn. |
| C-023 | MERGE | 65 | V1's closed formula rebased on `capacity` (`render.py:1222`) with the `MIN_LEDGER_ROWS` floor. |
| C-024 | MERGE | 60 | Blocked first, then stage and label; never ratio, because rows would jump. |
| C-025 | MERGE | 65 | V1's reason words, V2's `4/?`, V3's zero-task and stale rules. |
| C-026 | V1 | 60 | Export the same document unchanged; strings through `sanitize`. |
| C-027 | V3 | 90 | `parse_sweep` keeps named fields only (`sweepfile.py:298-314`). |
| C-028 | MERGE | 65 | Active (with `+?`), done/total, Open, Blocked, Known, last change; retries only on worktree rows. |
| C-029 | MERGE | 70 | V1's milestones with the skip rule, bound by `changed_paths` or an `issue-<N>-` name and never by "greatest" (N-3); V3's writer gated. |
| C-030 | V2 | 65 | Managed packages only; the 29 checkbox research files (counted) and legacy ledgers stay out as unknown. |
| C-031 | MERGE | 75 | V1's `open`/`scandir` allowlist and AST import ban plus V3's session-free fixture. |
| C-032 | MERGE | 75 | One list: storage, item scope, stage map, tick owner and 600 s against 1200 s, spec writer, legacy, the triage line. |
| C-033 | V2 | 65 | A recorded search with 0 hits beats a single cited use. |
| C-034 | MERGE | 80 | V1 F1-F10, V2 T3/T4/T5/T15, V3 truncation and size rows, plus parity and layout tests; drop V3's atomic-replace row. |
| X-001 | MERGE | 85 | Cadence 300 s (V3); the stale rule must be the observer's single threshold, not 300 s (`schedule.py:61,75`, `module.py:410-411`). |
| X-002 | V3 | 60 | Watcher words are not the "of 3" measure (`issue-summary.md:49`); owner decision. |
| X-003 | V2 | 92 | Two executor scripts agree on start-before-verdict (opened). |
| X-004 | V2 | 85 | The seed limits `/sc:implement` writes; V3's spec writer edits other skills and their mirrors. |
| X-005 | MERGE | 65 | V1's count named "artifact milestones" for brainstorm only; V2 and V3 are right that waves are not countable. |
| X-006 | V3 | 80 | Package and plan-hash dedupe on top of the ownership binding. |
| X-007 | V2 | 70 | A `FINAL:` package awaiting archive stays visible as stage 3; 6 to-do packages here carry `FINAL:` (counted). |
| X-008 | V3 | 90 | Pins may be added only before the first start (`archive_workspace.py:347-352`, `managed-workspace.md:44`). |
| X-009 | V2 | 90 | Hard link once, then in-place `flock` by design (`sweep/commands.py:299-351`, per diff); V3 withdrew its replace rule. |
| X-010 | MERGE | 65 | Null plus state, declared; V1's "copied from the snapshot" claim was false. |
| X-011 | V3 | 90 | The reader must change; extra keys are dropped. |
| X-012 | V1 | 65 | No new key scheme in v1. |
| X-013 | V3 | 85 | Over the bound the answer is unknown, never tail-derived. |
| X-014 | NEITHER | 90 | My 4 against 5 error; one formula from `capacity` replaces both. |
| X-015 | V1 | 60 | `+k more` makes no promise it cannot keep. |
| X-016 | MERGE | 70 | An empty or headingless plan gets index null; the archive script already refuses `not tasks` (`archive_workspace.py:337`). |
| X-017 | V1 | 85 | Tie to `show_sweep`, which the CLI turns on. |
| A-002 | REJECT | 90 | Counted: 62 of 108 folders are managed; 29 plans are checkbox files without task headings, 13 have no plan file. |
| A-004 | REJECT | 92 | A pre-start re-pin is legal; only 2 of 28 started packages differ from their pin (counted). |
| A-005 | REJECT | 85 | 28 started packages with no `FINAL:` here (counted). |
| A-006 | REJECT | 90 | `.dev/tasks`, `.dev/brainstorms` and `.dev/issues` are all tracked (counted), so presence is the same everywhere. |
| A-007 | QUALIFY | 80 | 300 s only if the owner-approved host line runs (`WORKER-CONTRACT.md:168`); show age and use one stale threshold. |
| A-008 | QUALIFY | 65 | Hash and parse only the packages bound by `changed_paths`, with a 29-worktree time test; cost still unmeasured. |
| A-009 | REJECT | 92 | `render.py:1427-1436` drops `head` on the framed screen; use the OBSERVATION pane. |
| A-010 | REJECT | 90 | `SweepRead` needs a `progress` field and its own version check; a new key alone delivers nothing. |
| A-014 | QUALIFY | 75 | Brainstorm route only in v1, bound to one process instance; other routes show unknown. |
| A-015 | QUALIFY | 70 | Standalone schema; `latest.json` key `progress` is the one named v1 location. |
| A-016 | REJECT | 80 | Changed from QUALIFY: file-derived strings are unsafe until `sanitize`; keep raw identity apart from cleaned labels (V3). |

Not checked: sweep run time on 29 worktrees, `FRAME_ROWS`, and whether the approved host line is actually installed.
