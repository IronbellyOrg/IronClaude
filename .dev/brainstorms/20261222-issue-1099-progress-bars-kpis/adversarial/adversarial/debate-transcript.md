# Adversarial Debate Transcript

## Metadata

- Depth: standard (Round 1, Round 2, Round 2.5 invariant probe)
- Rounds completed: 3 (Round 1, Round 2, Round 2.5); Round 3 not run (depth is not deep)
- Convergence achieved: 100.0% (73 of 73 points; 51 unanimous, 22 majority)
- Convergence threshold: 75% (`--convergence 0.75`)
- Focus areas: All
- Advocate count: 3 (opus:architect, sonnet:analyzer, haiku:backend)
- Diff points: 11 structural (S), 34 content (C), 17 contradiction (X), 11 promoted shared assumptions (A) = 73
- Process notes: (1) the Round 2 advocate of Variant 1 read the Variant 3 Round 1 file while its author was still writing it and reported unfilled placeholders; the file was complete before Variants 2 and 3 spoke in Round 2, and their statements judge the finished file. (2) The invariant probe found 3 HIGH and 7 MEDIUM unaddressed items; they are carried into the refactor plan (see `invariant-probe.md`). The probe also reports that the premise "all three agree on all 73 points" is weak on the stage-1 rule (INV-002) and on `units[]` against `worktrees[]`.

## Round 1: Advocate Statements

### Variant 1 Advocate (opus:architect)

### Round 1 opening statement: Variant 1 (opus, architect)

Code facts below were re-read on 2026-12-22 in this worktree; paths are under `src/superclaude/` unless stated. UNVERIFIED marks what I did not open.

#### Position summary (1-3 sentences)
The merged spec should keep V1's skeleton: one pure producer library with a per-source adapter seam, a closed input allowlist enforced by tests, and the only v1 design that meets REQ-1099002's spec sub-stage count without a protocol change. Its counting rules, activity rule and screen placement are wrong in ways the code proves, and must be replaced by V2's done rule (`unattended_report.py:576-585`), a per-worktree ownership signal that tracked `.dev/tasks` folders cannot fake, and a view field drawn by both screen paths in `render.py`.

#### Steelman (one H3 per opposing variant)

##### V2 (sonnet, analyzer)
Strongest form: the safest spec is the one whose every number is provably right or visibly unknown. V2 ties the done rule to the executor's own code (`unattended_report.py:576-585`: a `complete` counts only when the latest start precedes the latest verdict), measured that 14 of 35 to-do ledgers disagree with a heading count (U-009), refused `PackageRecord.active` for the right reason (`probes.py:1315-1319` is "changed in git status"), and pins its re-implemented regexes to `ledger.md` by test (U-010) so the third copy of the grammar cannot drift. Shipping `substages: null` rather than a file-presence guess honours the issue's warning against guessed progress. What it gets right: the done rule, the measured disagreement, the grammar pin, the "percent never stored" invariant, T15 (no diff to the implement protocol), and naming the sweep-timer owner question (D5).
Critique: V2 does not meet REQ-1099002 in v1 (it says so, section 1), its de-duplication by `shared_package_ids` only fires for packages changed in `git status` in two worktrees (`classify.py:590-596`), its `show_progress` switch is off by default with nobody turning it on (X-017; `observe/commands.py:272` passes `True` only for `show_sweep`), it calls the observer reader tolerant when `parse_sweep` drops every field it does not name (`sweepfile.py:298-314`), and its generic `units[]{kind}` with an open `kind` string pushes branching into every consumer instead of into adapters.

##### V3 (haiku, backend)
Strongest form: a progress feed that other dashboards trust needs data-integrity rules, not only shapes. V3 alone states read-pair consistency (U-019), strict parse with truncation as unknown (U-020), a content `revision` so identical facts give identical documents (U-018), `observedAt` separate from `generatedAt`, `coverage` and `omittedWorktrees` under a size budget measured against the real 2 MiB cap (`sweepfile.py:26`), the single-writer limit of the ledger (U-023), and the meaning limit that 100% grants no permission to archive or merge (U-025). Its `packages[]` level is the only shape that admits several live plans per worktree (A-005), and it is right that the observer reader must change (X-011, `sweepfile.py:268-314`) and that the existing probe cannot count tasks (`probes.py:810-822`). What it gets right: nearly every failure-mode rule, the nested package level, and the 300 s figure that matches `sweep/module.py:410`.
Critique: its recommended hybrid adds a new write to the spec skills while rejecting a per-task file for "expanding executor writes" (X-004), and lists no `plugins/` mirror risk; its atomic-replace-plus-lockfile publication contradicts the sweep's deliberate hard-link then in-place-under-flock design (`sweep/commands.py:299-351`, the docstring at 302-304 says a replace "would detach a viewer"); `maxAgeSeconds` 300 equal to the cadence shows `stale` on a healthy sweep (X-001); it names no module, path or test file (S-009, C-014); and two internal contradictions (X-015, X-016).

#### Strengths claimed (numbered, each with evidence)
1. Only v1 design that meets REQ-1099002 in full with no protocol edit. The four counted files are the brainstorm protocol's own wave exit criteria (`skills/sc-brainstorm-protocol/SKILL.md:170,308,317,337`, confirmed by the diff analysis C-029). V2 ships `n/a`; V3 needs a new writer in the spec skills and their `plugins/` mirror. Counting files, not waves, sidesteps Wave 2B leaving none (X-005): V1 never claims 2B. The folder-match rule must change (Concession 6), but the source is sound.
2. Extension seam an architect can defend. The schema names no file, ledger record or Orca term; only adapters in `contracts/progress.py` know sources, through one dict `stage word -> (worktree path) -> measure | None` plus one task adapter (U-005). A database feed, a CI feed, or V3's `spec-progress.json` (if the owner later approves D4/V2-D4) plugs in as one function with no schema change. V2's open `kind` and V3's nested `spec` object put the same variation in the wire format instead.
3. Independence of REQ-1099006 enforced mechanically, not by grep for a word (U-004): a test wraps `open` and `os.scandir` and asserts every path is on the allowlist, an AST scan bans imports from the sweep report, the observer and skill folders, and the producer runs on a read-only copy. V2's T9 grep for `report` is weaker (a renamed import passes); V3 has no import test.
4. Read-time derivation verified on real data before being proposed (U-001): plan hash equals pin and heading count equals distinct complete ids in 3 of 3 packages; the diff analysis extended it to 134 of 134 done packages.
5. Layout worked out to the cell (U-003): 80-column sum 67 + 13 signals, a closed height formula, and explicit behaviour when the questions panel wins (`render.py:1318-1327` budget questions first, re-read). This is the only variant a tester can turn into golden screens without new decisions; V2 leaves head length UNVERIFIED and V3 sets bounds but no arithmetic.
6. Gating on the existing `show_sweep` switch keeps the release-1 surface byte for byte (`view.py:1329-1335`, re-read: off means "the recorded release-1 and link-off surface") while the shipped CLI turns it on (`observe/commands.py:272` passes `True`). So progress is visible by default and the goldens hold; V2's `show_progress` off by default fails REQ-1099001 (X-017).
7. One reader of package ledgers: the producer runs inside the sweep, which already has the inside-root check, stable read and budget (`probes.py:793-807,825-839`), so the observer keeps its "one local file" rule (`sweepfile.py:3`).
8. Spec sub-steps never count toward `project.tasks`, and `basis` names the evidence kind, so a consumer can tell artifact presence from ledger facts.

#### Weaknesses identified in other variants (numbered, each with evidence)
1. V2, REQ-1099002 unmet in v1: `substages: null` and "sub-stages n/a" (V2 section 7). The requirement asks for sub-stage progress; V2 meets it only after an owner-gated protocol change.
2. V2, `show_progress` off by default: `build_view` already has the right switch (`view.py:1329`), and the CLI passes `True` (`commands.py:272`). A second switch off by default hides the deliverable (X-017).
3. V2, de-duplication by `shared_package_ids`: `mark_shared_packages` counts only packages with `p.active is True` (`classify.py:594`), which is "changed in git status" (`probes.py:1315-1319`). The common case, the same tracked folder unchanged in many worktrees, is not caught (X-006).
4. V2, observer reader: "already tolerates a versioned file with extra fields" is true but hides that `SweepRead` has no `progress` or `worktrees` field (`sweepfile.py:298-314`); reader work is required (X-011).
5. V2, `total` as integer or `"UNKNOWN"` string: every consumer must type-switch on a numeric field. The house rule does say UNKNOWN (`snapshot.schema.json:4`), so this is style-consistent; but V2's own `totalState` already carries the reason, so the string adds nothing a null does not.
6. V2, internal row count conflict 4 against 5 (X-014).
7. V3, new write in the spec skills (X-004): "The spec command creates it" (V3 spec-stage section) edits `sc-brainstorm-protocol` and others plus their `plugins/superclaude/` mirrors, the same objection V3 raises against the per-task file. Not listed as a risk.
8. V3, publication rule contradicts the existing writer: atomic replace with a separate lockfile, versus `_latest_create` hard-linking once then writing in place under `flock` (`sweep/commands.py:299-351`), whose docstring says a replace "would detach a viewer that already opened the first one" (302-304). V3 admits it did not read the writer.
9. V3, `maxAgeSeconds` 300 equals `cadence_s=300.0` (`sweep/module.py:410`); with runs up to `timeout_s=100.0` (411) and a 15 s observer poll, a healthy sweep reads stale (X-001).
10. V3, no named module, path or test file; "inspect the existing plan parser first" leaves the parser choice to implementation (C-014, S-009).
11. V3, internal contradictions: reachable-by-scroll against project-row-only when fewer than three rows fit (X-015); empty plan stage undefined (X-016).
12. V3, Tab and arrow keys add a third focus beside the inspector and filter (`render.py:1287,1300`): a new key scheme REQ-1099001 does not ask for.

#### Concessions (weaknesses of your own variant)
1. Done rule wrong (X-003). V1's "latest `complete`/`blocked` line is `complete`" ignores start order; the executor's rule needs `0 <= last_s < last_v` (`unattended_report.py:579-582`, re-read). On `TASK-WF-addMuseEmber10To-20261209-032024` V1 gives 28, the executor 25. Adopt V2's rule and its T4/T5 fixtures.
2. Cadence wrong (X-001). "10 minutes" came from a stale comment (`observe/commands.py:103`); the sweep is a tick module with `cadence_s=300.0` (`sweep/module.py:410`) driven by a host cron line no command installs (`core/WORKER-CONTRACT.md:163`, re-read).
3. Placement does not work as written (A-009). When no questions panel is in the gap, `_compose` calls `_framed_ledger(view, policy, title_lines, outside, footer_height)` (`render.py:1427-1431`) and replaces `top` with panes built from view fields (`render.py:1205-1214`), so rows added to `head` vanish on the common screen. Progress must be a `View` field rendered by both `_framed_ledger` and the plain path.
4. Active-worktree rule clause two fails (A-006): `.dev/tasks` is tracked, so "a to-do package whose ledger has no `FINAL:`" makes every worktree active. It also hides the 6 to-do packages that carry `FINAL:` (X-007).
5. Roll-up multiplies a shared package (X-006); no de-duplication.
6. Spec folder match `issue-<N>-` fits 11 of 108 brainstorm folders (C-029); most past runs show unknown. It covers only the brainstorm route (A-014).
7. Plan-hash guard treats a legal pre-start re-pin as `mismatch` (X-008, `managed-workspace.md:44`, re-read: before the first start a new `PLAN:` line re-pins). Compare against the latest pin and only after the first start; also compare `source_sha256`.
8. Over-limit ledger: `partial` is undefined because `_ledger_has_final` returns only a bool (`probes.py:810-822`); contradicts my own option (a) row (X-013). Use V3's rule: over a bounded full read, unknown.
9. "Compatibility rule copied from `snapshot.schema.json:4`" is not accurate: that text says unknown values are the string UNKNOWN and says nothing about enum additions (re-read line 4). My enum rule is a stricter extension and null is a deviation; both must be stated as such, not as copies.
10. One `measure` and one `issue` per worktree (A-005, C-002). V3's `packages[]` is needed.
11. Reader change for `parse_sweep` never stated (X-011); I only wrote tests that imply it.
12. Two lists (Q1-Q4 and D1-D5) for the same decisions (S-010).

#### Shared assumptions (one line per A-point)
- A-002: REJECT. 13 of 105 to-do folders have no `<id>.md` (diff analysis count, not re-run by me). Merged spec: a folder without a plan file is not a task unit and never makes a worktree active; it is listed only under `unknownWorktrees` if it is the sole evidence.
- A-004: REJECT. `managed-workspace.md:44` (re-read): before the first `T<id>: start` a differing hash is legally re-pinned by a new `PLAN:` line. Merged spec: compare plan and source hashes with the latest pin, and call it `plan-changed`/`conflict` only when a start line exists; before that, the total is the current plan's count.
- A-005: REJECT. 28 to-do packages here have a start and no `FINAL:` (diff analysis). Merged spec: adopt V3's `worktrees[].packages[]`; the worktree bar sums task counts of its owned live packages, and the worktree label shows the package count when above 1.
- A-006: REJECT. `.dev/tasks` is tracked (project CLAUDE.md "`.dev/tasks/` Is Always Staged"), so folder presence is the same in every worktree. Per-worktree evidence exists: `.dev/issues/<N>/stage.md` is untracked in this checkout (session git status lists `?? .dev/issues/1099/stage.md`), and `_package_active` is per worktree (`probes.py:1315-1319`). Merged spec: a package belongs to a worktree only through such per-worktree evidence (changed in `git status`, or named by that worktree's issue stage file); a mapping for a package whose edits are already committed is an open design item, not folder presence.
- A-007: QUALIFY. The sweep is due every 300 s (`sweep/module.py:410`) only if the host cron runs `superclaude engine tick`, which no command installs (`core/WORKER-CONTRACT.md:163`). Merged spec: promise "one sweep plus one observer poll", state the cron dependency, fix the stale 10-minute comment at `observe/commands.py:103`, and keep "who installs the tick" as an owner question.
- A-008: QUALIFY. The budget is 90 s total and 10 s per call (`probes.py:196-197`, diff-analysis citation, not re-read) inside `timeout_s=100.0` (`sweep/module.py:411`, re-read). Merged spec: the progress pass gets its own sub-budget, reads only owned packages (not every tracked folder in every worktree), and degrades to `unknown` per worktree when the budget is spent; a test measures it on 29 worktrees; the read-only and allowlist tests (`tests/sweep/test_readonly.py`, `test_probes_allowlist.py`, UNVERIFIED by me) gain the new paths.
- A-009: REJECT. `render.py:1427-1433` (re-read): on the framed screen `top` is replaced by `_framed_ledger`'s panes, built only from view fields (`render.py:1205-1214`), so `head` rows are dropped. Merged spec: progress is a `View` field; `_framed_ledger` draws it as its own pane (or inside OBSERVATION) and the plain path adds it to `head`; both budgets count it; goldens cover both paths.
- A-010: REJECT. `parse_sweep` returns a `SweepRead` built from named fields only (`sweepfile.py:298-314`, re-read). Merged spec: add a `progress` field to `SweepRead`, validated against the progress schema with its own version check, failure dropping progress but keeping rows; envelope stays snake_case, the embedded contract camelCase, stated as deliberate.
- A-014: QUALIFY. True for brainstorm-route issues (the four exit files, `sc-brainstorm-protocol/SKILL.md:170,308,317,337` per diff analysis). Merged spec: the spec adapter table is keyed by route; v1 ships the brainstorm adapter; `/sc:workflow` and `/sc:design` routes show `sub-steps unknown` until an adapter with a verified file list exists.
- A-015: QUALIFY. Embedding makes it readable only by consumers that know the sweep output folder. Merged spec: the schema is standalone (V3: validates without the envelope), the v1 published location is key `progress` of the sweep's `latest.json`, and any second location (own file, database) is an additive transport decision for the owner, not a contract change.
- A-016: QUALIFY. Safe only after `sanitize`: the observer reader passes every kept string through it (`sweepfile.py:3-5,20`, re-read). Merged spec: every string field of the progress document (`label`, `key`, `reason`, `sources[].ref`) passes `sanitize` in the reader, and the producer rejects control characters; a test feeds an escape sequence in a branch name.

#### Per-point verdicts

| point | superior approach | confidence % | evidence |
|---|---|---|---|
| S-001 | V1 | 55 | Numbered H2 and an H1 let other sections cite "section 4"; V2 equal, V3 lacks both. |
| S-002 | V2 | 60 | `issue` plus `created` and `status` say what the file is; V3 drops `issue`. |
| S-003 | V2 | 70 | A `Source:` line per REQ makes traceability checkable; V1 has none. |
| S-004 | MERGE | 70 | Keep V3's integrity rules but in their own section, not inside the contract field list. |
| S-005 | V1 | 55 | Relative `file:line` survives worktree moves; V3's absolute paths name one checkout. |
| S-006 | V2 | 75 | A defined UNVERIFIED label used consistently beats V1's mixed wording. |
| S-007 | V1 | 60 | Lettered rows let the recommendation and owner decisions point at one option. |
| S-008 | V2 | 65 | Mock-ups per width class plus unknown and spec lines are easier to turn into goldens. |
| S-009 | V2 | 75 | Ids plus a map to existing test files; V3 has neither. |
| S-010 | V3 | 70 | One decision list with alternatives; V1 duplicates Q and D lists. |
| S-011 | V2 | 65 | Ids plus a measured count. |
| C-001 | MERGE | 70 | No rule survives tracked `.dev/tasks` (A-006); use per-worktree evidence: untracked `stage.md` or `_package_active` (`probes.py:1315-1319`). |
| C-002 | V3 | 85 | `packages[]` is the only shape admitting 28 live packages across worktrees (A-005). |
| C-003 | NEITHER | 55 | Owner decision; diff analysis cites `issue-summary.md:49` that watcher words differ from 1-of-3 (UNVERIFIED by me); V1's `stage.md` source stays usable as input. |
| C-004 | MERGE | 65 | `## Task <n>` headings from the managed template, plus V3's duplicate-id and unknown-id rejection; V2's "Wave 0 rules" cannot be coded without a second definition. |
| C-005 | V2 | 90 | `unattended_report.py:579-582` requires the latest start before the latest verdict. |
| C-006 | V3 | 80 | Only after the first start (`managed-workspace.md:44`), and compare source hash too. |
| C-007 | V3 | 75 | Promise one sweep plus one poll; cadence is 300 s via host cron (`sweep/module.py:410`). |
| C-008 | MERGE | 70 | Keep the observer's `--sweep-max-age`; default above cadence plus timeout (300+100), not 300; contract carries `observedAt`. |
| C-009 | MERGE | 75 | V1 and V2 agree on pure derive; V3's spec writer is a later adapter if the owner approves. |
| C-010 | V3 | 55 | Relative words; hour figures were unmeasured. |
| C-011 | MERGE | 70 | V1 typed `stage`/`measure`/`basis` + V3 `packages[]`, `revision`, `observedAt`, `coverage` + V2 `sources[]`. |
| C-012 | V2 | 55 | House rule says string UNKNOWN (`snapshot.schema.json:4`); null is my deviation and must be justified or dropped. |
| C-013 | MERGE | 70 | House additive rule, V3's honest closed-object note, V1's enum rule labelled as an extension. |
| C-014 | MERGE | 80 | V1's `contracts/progress.py` location and allowlist plus V2's regex pin against `ledger.md`. |
| C-015 | V3 | 80 | Full bounded read, over it unknown; `_ledger_has_final` gives only a bool (`probes.py:810-822`). |
| C-016 | MERGE | 75 | Keep the existing writer (V2); add V3's paired plan-plus-ledger stable read. |
| C-017 | V3 | 80 | Key by package, plan and task; `shared_package_ids` misses unchanged folders (`classify.py:594`). |
| C-018 | V3 | 75 | `complete + open = total`, `blocked <= open` are testable invariants. |
| C-019 | NEITHER | 85 | All three target `head`, which the framed screen drops (`render.py:1427-1433`); needs a view field drawn by both paths. |
| C-020 | V1 | 80 | `show_sweep` already keeps release-1 goldens and is on in the CLI (`observe/commands.py:272`). |
| C-021 | V1 | 70 | No new key scheme in v1; inspector already shows detail. |
| C-022 | V1 | 55 | Cell arithmetic given; V3's wider labels are a fair alternative. |
| C-023 | MERGE | 60 | V1's closed formula, measured against the framed panes, with V2's `MIN_LEDGER_ROWS` floor (`render.py:1169`). |
| C-024 | V2 | 50 | Blocked first surfaces what needs a person; stage order is a reasonable tie-break. |
| C-025 | MERGE | 60 | V1's reason words in place of the bar plus V3's zero-denominator and stale rules. |
| C-026 | V2 | 55 | Exporting counts and states only limits file-derived text in the snapshot. |
| C-027 | V3 | 85 | `SweepRead` names its fields (`sweepfile.py:298-314`). |
| C-028 | MERGE | 65 | Active, done/total, Open, Blocked, Known, last change; drop stage mix if width is short. |
| C-029 | V1 | 65 | Only v1 count with no protocol edit; folder match must change from name to the issue's own link. |
| C-030 | V2 | 60 | Names the legacy root explicitly and its `unpinned` state. |
| C-031 | V1 | 75 | Open/scandir allowlist and AST import scan are mechanical; a grep is not. |
| C-032 | MERGE | 75 | One list: storage/service, item scope, stage meaning, freshness and tick owner, spec marker writes, legacy coverage. |
| C-033 | V2 | 70 | A recorded search with 0 hits beats a single cited use. |
| C-034 | MERGE | 80 | V1 F1-F10 + V2 T3/T4/T5/T15 + V3 truncation, skew and size-budget rows; drop V3's atomic-replace row. |
| X-001 | MERGE | 80 | Cadence 300 s (V3 right); stale threshold above cadence plus 100 s timeout (V3 wrong). |
| X-002 | NEITHER | 60 | Owner decision; contract must not freeze the words before it. |
| X-003 | V2 | 90 | `unattended_report.py:579-582`. |
| X-004 | V2 | 80 | No new write in v1; any spec marker is a gated later adapter. |
| X-005 | V1 | 60 | The four files are exit criteria; counting files, not waves, is honest when `basis` says `artifact-presence`. |
| X-006 | V3 | 75 | Package-keyed de-duplication; V1 multiplies, V2 misses unchanged folders. |
| X-007 | V2 | 70 | A `FINAL:` package awaiting archive is still work in a worktree; show `awaiting-final`. |
| X-008 | V3 | 85 | `managed-workspace.md:44` re-pin rule. |
| X-009 | V2 | 90 | `sweep/commands.py:299-351` hard link then in-place under `flock` by design. |
| X-010 | V2 | 55 | `snapshot.schema.json:4` says string UNKNOWN; V1's "copied" claim is false. |
| X-011 | V3 | 90 | `sweepfile.py:298-314`. |
| X-012 | V1 | 70 | No new focus in v1; `render.py:1287,1300` already have inspector and filter focus. |
| X-013 | V3 | 80 | Over-limit is unknown, never tail-derived. |
| X-014 | V1 | 60 | V1's single formula has no such conflict. |
| X-015 | V1 | 65 | `+k more` on the project row needs no scrolling promise. |
| X-016 | V1 | 55 | Stage index from the stage file avoids the vacuous all-complete case; zero tasks still shows `0 tasks`. |
| X-017 | V1 | 85 | `show_sweep` is on in the CLI (`observe/commands.py:272`). |
| A-001 | ACCEPT | 90 | Verdict line exists per task end (`ledger.md:41-60`). |
| A-002 | REJECT | 80 | Non-plan folders exist in `to-do/`. |
| A-003 | ACCEPT | 80 | Pin present once a ledger exists. |
| A-004 | REJECT | 90 | `managed-workspace.md:44`. |
| A-005 | REJECT | 85 | Several live packages exist. |
| A-006 | REJECT | 85 | `.dev/tasks` is tracked. |
| A-007 | QUALIFY | 80 | 300 s only with host cron (`WORKER-CONTRACT.md:163`). |
| A-008 | QUALIFY | 65 | Budget exists, cost unmeasured. |
| A-009 | REJECT | 90 | `render.py:1427-1433`. |
| A-010 | REJECT | 90 | `sweepfile.py:298-314`. |
| A-011 | ACCEPT | 80 | All three make it an owner decision. |
| A-012 | ACCEPT | 80 | `_stable` retry (`probes.py:793-807`). |
| A-013 | ACCEPT | 85 | No new service needed; owner gate stated. |
| A-014 | QUALIFY | 70 | Brainstorm route only in v1. |
| A-015 | QUALIFY | 70 | Standalone schema; one named v1 location. |
| A-016 | QUALIFY | 80 | Strings safe only after `sanitize` (`sweepfile.py:20`). |

### Variant 2 Advocate (sonnet:analyzer)

---
round: 1
advocate: V2 (sonnet, analyzer)
issue: 1099
checked_on: 2026-12-22
---

### Round 1 opening statement: Variant 2 (analyzer)

Paths are under `src/superclaude/` unless stated. "Checked" means I opened the file or ran a read-only count in this worktree on 2026-12-22. UNVERIFIED means I did not.

#### Position summary

V2 has the best root-cause account of why "done over total" goes wrong, the only correct done rule (checked at `skills/sc-implement-protocol/scripts/unattended_report.py:576-585`), and the cleanest "no protocol change" path. The merge should keep V2's counting core, but V2's placement, active-worktree rule and stage mapping are broken, and the merge should take V1's spec-step idea and V3's read and publication discipline where they are better.

#### Steelman

##### Variant 1 (opus, architect)

V1's strongest argument is that it is the only variant that delivers every requirement in v1. It counts four spec steps (`seed-brief.md`, one file in `enrichment/`, `merged-requirements.md`, `return-contract.yaml`) from the brainstorm's own wave exit criteria (V1 section 7, citing `skills/sc-brainstorm-protocol/SKILL.md:170,308,317,337`), labels them `basis: artifact-presence`, and never shows them as a percentage of effort. That is honest, and it needs no protocol edit. V1 also has the best independence test: wrap `open` and `os.scandir`, check every path against an allowlist, and ban imports by AST scan (V1 REQ-1099006), which is stronger than my grep for the word "report". Its adapter seam (a dict from stage word to a function) is a clean extension point, and tying the block to `show_sweep` avoids an invisible default. It also correctly leaves the screen non-interactive in v1, which is scope discipline.

##### Variant 3 (haiku, backend)

V3's strongest argument is that a progress bar is only as good as its failure behaviour, and V3 is the only variant that designs it. It reads plan and ledger as a pair with one retry then `conflict`, parses strictly (a truncated tail gives unknown, never a new completion), and refuses a tail-derived total over the size limit. It adds `revision`, `coverage` and `omittedWorktrees`, so a consumer can tell "partial" from "complete". It is right that `parse_sweep` must change: the reader keeps only named fields (`cli/observe/sweepfile.py:280-314`, checked). It is right that the existing probe cannot count tasks (`cli/sweep/probes.py:810-822`). And it is the only variant that says plainly that the ledger has no writer lock, so a reader cannot detect valid-looking concurrent appends (`ledger.md:149`). On several points it is better than V2.

#### Strengths claimed

1. **Root cause of the mismatch, stated and checked.** The ledger lists only task ids that were started; the total is counted once at Wave 0 and passed as `--tasks-total`, never stored (`skills/sc-implement-protocol/refs/unattended.md:38,103`, checked). So any "completed over total" needs a second source, and that source can change. V1 and V3 reach a hash guard without naming this cause, so they cannot tell when it is needed.
2. **The only done rule that matches the executor.** `unattended_report.py:576-585` counts a task only when `0 <= last_start < last_verdict` and the latest verdict is `complete` (checked). V2 and V3 match; V1's "latest complete or blocked line is complete" counts orphan and reopened tasks (diff X-003, C-005). My measured case, `TASK-WF-addMuseEmber10To-20261209-032024`, has 28 distinct `complete` ids but 25 start lines: V1 shows 28, the executor shows 25.
3. **Correctly refuses `PackageRecord.active`.** `probes.py:1315-1319` defines active as "the one status call lists a path inside the package folder", so committed work reads inactive (checked). V1 and V3 never examine it. (My replacement rule fails; see Concessions.)
4. **No new write, with a test that proves it.** T15 asserts the diff of `skills/sc-implement-protocol/` is empty. V3's `spec-progress.json` edits spec skills and their `plugins/` mirrors, which V3 never lists as a risk (diff X-004).
5. **Publication matches the existing writer.** The sweep creates `latest.json` once by hard link ("a replace would detach a viewer that already opened the first one") and later writes in place under `flock` (`cli/sweep/commands.py:299-317`, checked). V2 relies on that. V3's atomic-replace rule contradicts it (diff X-009).
6. **Parser placement and a drift guard.** Whether package code may import a skill script after install is unknown, so V2 re-implements six regexes and pins them to the `ledger-grammar-block` text with test T3. V1 and V3 leave it open (V3: "inspect first").
7. **Never prints a wrong fraction.** `total=UNKNOWN` with `totalState`, a bar drawn as unknown, and a percent that is never stored (U-013) mean two fields cannot disagree.
8. **Measured, not asserted.** R6 measures 14 of 35 to-do ledgers disagree with their plan headings, which the diff reproduced. V1's evidence is 3 done packages.
9. **Owner questions the others skip.** D5 (who runs the sweep on a timer) and D6 (what the triage line "needs a decision from the owner: yes" means).

#### Weaknesses identified in other variants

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

#### Concessions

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

#### Shared assumptions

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

#### Per-point verdicts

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

### Variant 3 Advocate (haiku:backend)

#### Position summary (1-3 sentences)
Variant 3, the backend proposal (V3), supplies the strongest rules for repeatable counts, missing evidence and conflicting copies, but it is not ready to implement unchanged. Merge those rules with Variant 2's task-completion tests and Variant 1's reusable producer and export, while correcting worktree ownership, publication and both screen layouts. Specification sub-stage counts need either an explicitly limited artifact measure or an approved new writer; none of the proposals has earned an unconditional claim that this requirement is complete.

#### Steelman
##### Variant 1, the architecture proposal
The strongest argument in /home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/adversarial/adversarial/variant-1-opus-architect.md is that progress should be a read-only view of existing evidence, not another editable counter. Its sections 3-4 give a pure producer and source adapters, section 5 exports the same document, and section 10 checks independence with file-access and import tests. Its four artifact milestones are a real, low-write option for a specifically identified brainstorm run, provided the display calls them artifact milestones rather than all specification steps.
##### Variant 2, the analysis proposal
The strongest argument in /home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/adversarial/adversarial/variant-2-sonnet-analyzer.md is that a plausible percentage is worse than an honest unknown. Sections 2, 7 and 10 correctly require a start before a completion, test reopened and orphan tasks, and admit that generic specification sub-stage progress is not yet available. Its section 7 also names the changes to specification skills and their plugin mirrors that V3 understates. V3's source is /home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/adversarial/adversarial/variant-3-haiku-backend.md; references to its named sections below describe proposals, not working features.

#### Strengths claimed
1. **Read complete evidence, not a final-marker shortcut.** V3, Integrity rules 1-3, requires full bounded reads of the plan and ledger together, retries a changing pair once, and rejects truncated records. This is necessary: /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/probes.py:810-822 searches only for `FINAL:` and may read a tail; /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:524-545 rejects invalid text and a cut last line. Pair checking catches ordinary overlapping edits, not every possible concurrent rewrite.
2. **Repeated collection must not add completion.** V3, Integrity rules 3 and 9, counts each task once and gives unchanged normalized facts the same content identity. The current completion check requires the latest start before the latest verdict at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:576-585. V2 gets this equally right; merge its reopened-task and orphan-task fixtures rather than treating V3 as uniquely correct.
3. **Keep tasks separate from specification steps and closing permission.** V3, Integrity rules 5-6 and Compact KPIs, defines completed plus open equals total, with blocked inside open, and excludes specification steps from task sums. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:46-60 requires a fresh whole-list review and archive checks even after all tasks complete. A full bar cannot authorize archive or merge.
4. **Expose incomplete coverage instead of silently shrinking the denominator.** V3, Progress contract and Integrity rule 6, preserves packages within worktrees, counts equal copies once, excludes conflicting copies, and labels known totals as partial. Existing duplicate detection is insufficient: /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/classify.py:587-603 checks only packages marked active; /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/probes.py:1315-1319 defines that flag as changed paths, not ownership. My revised grouping must compare a package's revisions before accepting tasks, as conceded below.
5. **Keep the transport separate from the data contract.** V3 explicitly says publishing another key is insufficient. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/sweepfile.py:268-314 reduces input into selected fields and currently discards progress. Add a typed progress field, validate it separately, and keep session display usable when progress has an unsupported version; retain V1's export of the same standalone document.
6. **Bound growth and tell the truth about concurrency.** V3, Risks and Integrity rule 10, budgets progress and admits that a reader cannot reliably detect valid-looking simultaneous ledger writes. The existing envelope limit is 2 MiB at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/sweepfile.py:22-26; the single-writer precondition explicitly has no lock at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/ledger.md:149. Whole-record omission must retain accurate project summaries and mark detail coverage incomplete, not silently remove tasks from a supposedly exact total.
7. **A new specification record needs safe retry rules.** V3, Spec-stage sub-progress, makes an identical update a no-op and rejects a stale writer's expected generation. That is a sound proposed interface for a new file, not evidence of a current writer. It avoids the claim that mere file presence proves successful completion; the brainstorm's enrichment step can proceed when every source failed at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:195-205.

#### Weaknesses identified in other variants
1. **V1's completion rule counts work that did not finish after its latest start.** V1, Measure state rules, uses only the latest verdict. The actual check at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:576-585 excludes both orphan completions and reopened tasks. V2's rule and fixtures are superior here.
2. **V1's stage and freshness claims use the wrong evidence.** V1 and V2 map watcher words directly to the three product stages, despite the explicit distinction in /home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/issues/1099/issue-summary.md:49. V1's ten-minute cadence also loses to the live five-minute module setting at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/module.py:406-411. V2's narrow search in the command file was honestly labelled but incomplete.
3. **V1's artifact count is useful only with a narrow name and scope.** Its Spec-stage sub-progress counts four files, not every wave or every specification route. Agent selection ends in memory at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:246-259; enrichment may be skipped or degraded at :180-205. Keep a specifically bound, declared artifact milestone measure if selected, but do not call it universal specification completion. V2 is honest that its default leaves the sub-stage requirement unmet.
4. **Neither worktree roll-up establishes ownership.** V1 sums copies without deduplication; V2 cites an activity-based duplicate flag, not an ownership binding. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/probes.py:865-912 lists every package folder without proving which worktree owns it; /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/classify.py:590-603 ignores unchanged duplicates. V3 also fails this membership problem and must not claim victory merely for having a package array.
5. **Adding rows to the ordinary header does not cover the normal framed screen.** V1 and V2 assume otherwise, and V3 shares the omission. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/render.py:1205-1214 rebuilds the observation pane; :1427-1436 selects it instead of the ordinary header. The merged design needs a shared progress block used by both paths with independent height tests.
6. **Tolerating an extra input key is not forwarding it, and preserving an old screen is not shipping progress.** V2's storage rationale says extra fields are ignored, but /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/sweepfile.py:298-314 returns no progress field. Its default-off display has no enabling path. Keep tests for the disabled feature, but enable progress in the normal sweep-enabled dashboard once the new path is wired.
7. **Compatibility must distinguish validation from consumption.** V1 misattributes its null convention to the snapshot, while V2's unknown-extra-field validation promise conflicts with closed objects. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/snapshot.schema.json:4-6 says missing values use the string `UNKNOWN` and forbids unknown root keys. V3 honestly admits the tension: specify that a tolerant consumer validates a projection of known fields, while exact producer output validates against its own schema.

#### Concessions (weaknesses of your own variant)
1. **I withdraw atomic replacement of the sweep file.** V3, Integrity rule 7, would break deliberate open-file viewer behavior. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/commands.py:400-413 requires rewriting the same file under an exclusive lock, with backup and recovery, because replacement detaches a viewer. Preserve that publisher; V2 is better on this point. Abrupt process death during rewriting is not guaranteed to leave old-or-new valid bytes. Test unavailable progress and recovery instead of promising durability the code does not provide.
2. **The 300-second stale default is too aggressive as a healthy-run guarantee.** The due rule allows cadence minus 30 seconds at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/engine/schedule.py:56-76, and collection has a 100-second timeout at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/module.py:410-411. Reuse the observer's configured freshness policy initially, show observation time, and set any tighter bound only after accounting for scheduling, collection and polling. A five-minute module setting does not prove a working host timer.
3. **The new specification writer is real scope, not a free read-only improvement.** V3 must list the selected specification skills, their plugin mirrors, lifecycle binding, writer failures and tests as proposed changes. V2 is better at naming this gate. Until a writer or an explicitly limited artifact adapter is selected, the requirement remains partially unmet; do not mark it done because a schema can represent it.
4. **A package folder is neither a validated plan nor worktree ownership.** Validate managed identity before counting tasks. Require evidence binding an active worktree to its packages; show uncertain membership separately, not every inherited folder as active. The existing managed identity checks at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:7-14 identify a managed plan but do not by themselves identify the current worktree doing that work.
5. **V3's duplicate key needs a stronger boundary.** Group first by project and package. If copies disagree on the pinned revision, treat that package as conflicting unless an authoritative ownership binding selects the applicable copy; do not let different pins create separate task totals. Deduplication fixes multiplication, not false worktree activity.
6. **The screen and empty-plan rules contradict themselves.** With two available rows, show a project row plus one scrollable worktree row, moving coverage and age into compact text; never claim scrolling while allocating no list row. With room for no list row, state that worktree detail is unavailable at that height. An empty input is unknown or invalid by default, not automatically stage 3: /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/SKILL.md:75-76 rejects empty input and treats non-empty prose as one task. Only an explicitly supported zero-task contract may show `0 tasks`, without an automatic closing transition.
7. **V3 overstates what timestamps and stat checks prove.** Modification checks cannot guarantee a coherent snapshot against every concurrent replacement, and source bytes must join the stable input set when their hash is checked, not just the plan and ledger. Wall-clock times are not a universal ordering mechanism across producer restarts or clock corrections; keep last-good values stale, surface clock faults and do not promise rollback prevention across such boundaries without an ordering contract.
8. **Implementation placement, text cleaning, export and width reuse need explicit work.** Prefer V1's pure package-code producer, V2's grammar parity tests, V1's unchanged progress export, the existing text cleaner, and the existing 116-column width boundary rather than V3's 120-column boundary. Runtime tests, host timer state, local package census, database-client absence and all reusable parser candidates remain UNVERIFIED in this debate; no commands, network calls or subagents were used.

#### Shared assumptions
A-002: REJECT
A folder is not necessarily an executable plan. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:7-14 requires matching identity, schema, successful contract and source; the sweep's directory scan at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/probes.py:873-912 does not establish them. The merged spec must distinguish non-plan packages, invalid plans and missing evidence; the diff's exact census is UNVERIFIED here.
A-004: REJECT
A differing hash does not prove an illegal edit after execution began. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:38-44 permits a new pin before the first start and protects both plan and source afterward. The merged reader stays read-only and treats a pre-start changed plan as not started, not execution corruption.
A-005: REJECT
One worktree need not mean one live package. The sweep returns a package collection at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/probes.py:897-913, not a unique active package. Preserve V3's package array, sum only proven-owned packages, and show mixed stages rather than inventing a single issue or stage.
A-006: REJECT
Folder presence does not establish where work is being done. Package data is explicitly staged by /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:36, and the sweep scans folders without ownership evidence at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/probes.py:865-912. The merged design must specify and test an ownership binding before claiming exact active-worktree counts; its source remains unresolved, and the diff's cross-worktree census is UNVERIFIED here.
A-007: QUALIFY
Collection can deliver periodic progress only where the host tick actually runs. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/core/WORKER-CONTRACT.md:161-164 says no command installs that host timer, while /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/module.py:406-411 defines the module cadence. Require operational verification, age display and a stale state; do not promise a healthy five-minute maximum.
A-008: QUALIFY
Added reads must obey the sweep's 90-second budget at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/probes.py:190-197 and 100-second module timeout at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/module.py:410-411. The merged spec needs bounded reads, cached equal evidence only within a collection, a scale test and partial coverage on budget exhaustion; existing read-only and allowlist tests must remain passing, which has not been tested here.
A-009: REJECT
The normal framed screen rebuilds the observation pane at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/render.py:1205-1214 and replaces the ordinary header path at :1427-1436. Wire progress into both layouts and budget each against questions, footer and usable session rows; merely extending the header fails.
A-010: QUALIFY
An additional key is viable only with explicit reader, typed-view and export changes. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/sweepfile.py:268-314 retains only selected fields; /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/snapshot.schema.json:6 closes the root. Keep the existing envelope version and spelling, version the nested contract independently, and isolate progress validation failure from session display.
A-014: QUALIFY
Specification progress needs a bound process instance, declared milestone set and revision, not an issue number or newest matching folder. The brainstorm alone permits skipped enrichment at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:180-205 and an in-memory agent-selection step at :259. The merged spec must name the supported route and reset or retire its record explicitly; other routes remain unknown until supported.
A-015: QUALIFY
Transport independence does not provide discovery or trust. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/sweepfile.py:120-137 already accepts an explicit directory or searches ancestor sweep folders. Specify an explicitly configured local sweep source for other dashboards, the nested progress extraction, full-document validation and locking rules, plus project identity checks; a consumer that cannot follow that protocol needs a separately agreed standalone delivery path.
A-016: REJECT
File-derived text is not automatically safe display text. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/sanitize.py:27-48 removes control sequences and normalizes line breaks. Apply that cleaner before display and width calculation to labels, reasons and inspector text; preserve opaque identity separately so cleaning cannot merge two task or worktree identities.

#### Per-point verdicts
The table covers all 11 structural, 34 content and 17 contradiction points, plus all 16 assumption points, including the five not promoted. Confidence measures support for this opening position, not agreement from advocates who have not yet responded.

| point | superior approach (V1, V2, V3, MERGE or NEITHER) | confidence % | evidence in at most 2 sentences |
|---|---|---|---|
| S-001 | V1 | 92 | Numbered sections and a title make a long specification easier to reference; V1's structure loses no backend rules. |
| S-002 | V2 | 93 | V2's front matter identifies the issue, draft status and date; V3 omits useful provenance. |
| S-003 | MERGE | 94 | Keep explicit requirement headings and V3's source-and-acceptance structure. Traceability matters more than heading punctuation. |
| S-004 | V3 | 95 | V3's Integrity and publication rules make count, conflict and consumer behavior testable; replace its mistaken sweep replacement rule. |
| S-005 | V3 | 95 | V3 uses absolute evidence paths, matching the task's path requirement; use exact line spans consistently. |
| S-006 | V2 | 96 | V2 states what UNVERIFIED means and marks individual gaps; retain that discipline without treating a narrow search as proof of absence. |
| S-007 | MERGE | 92 | Compare the requested storage choices in a named table, and separately disclose that V3's recommendation adds a specification-only writer. |
| S-008 | V2 | 91 | V2's width-specific examples expose intended truncation and unknown states more clearly than V3's prose alone. |
| S-009 | MERGE | 96 | Combine V2's named fixtures and test-file mapping with V3's failure-injection cases; neither fixture list alone covers all failure boundaries. |
| S-010 | V2 | 93 | One owner-decision list avoids V1's repeated questions; include V3's distinct stage proposal and the new writer decision. |
| S-011 | V2 | 91 | V2's numbered risks make follow-up checks traceable; give each a concrete mitigation rather than copying unchecked census totals. |
| C-001 | NEITHER | 96 | Every activity rule mistakes package presence for worktree ownership; /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/probes.py:897-920 establishes no such ownership. Exact active-worktree counts require a separately specified binding, not a folder-count shortcut. |
| C-002 | V3 | 94 | V3's package collection supports several proven-owned live packages per worktree; keep stages per package and use a mixed-stage summary when needed. An array does not itself prove ownership. |
| C-003 | MERGE | 92 | V3 distinguishes the proposed three-stage product measure from watcher routing, as required by /home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/issues/1099/issue-summary.md:49. Retain an explicit owner decision and do not silently promote any proposed stage definition into fact. |
| C-004 | MERGE | 94 | Use V2's executor-compatible identity enumeration plus V3's duplicate-ID rejection and bounded supported formats. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/SKILL.md:90-98 accepts more than V1's heading pattern. |
| C-005 | MERGE | 97 | V2 and V3 respect reopened tasks; use V2's fixtures and V3's strict full-input validation. The decisive start-before-verdict check is /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:576-585. |
| C-006 | V3 | 95 | V3 correctly distinguishes edits before and after execution, and checks source as well as plan. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:41-44 protects both hashes after the first start. |
| C-007 | MERGE | 96 | Keep V3's promise of one sweep plus one observer poll, but document the existing module and verify its host timer. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/module.py:406-411 sets five minutes, not V1's ten. |
| C-008 | MERGE | 95 | Preserve observation time from V3 and one observer freshness policy rather than independent competing thresholds. The scheduler and timeout cited in Concessions invalidate a claim that age above 300 seconds necessarily means an unhealthy collector. |
| C-009 | MERGE | 94 | Derive implementation counts without new task-end writes; gate V3's specification writer explicitly as V2 does. The seed brief forbids changing implementation ledger behavior, not all specification writes. |
| C-010 | V3 | 92 | Relative effort with an explicit non-estimate label is better supported than unmeasured hour figures. No performance or implementation effort was measured in this opening. |
| C-011 | V3 | 93 | V3's nested packages, observation time, content identity and coverage carry the facts needed for repeatable roll-ups. Clarify ownership, duplicate revision conflicts and producer ordering before freezing the interface. |
| C-012 | V3 | 92 | Null counts plus a separate reason avoid mixing numbers and strings in arithmetic. This is a deliberate new-contract choice, not the existing snapshot's convention at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/snapshot.schema.json:4. |
| C-013 | V3 | 94 | V3 alone acknowledges that a closed old schema cannot validate new optional keys unchanged. Require exact producer validation and tolerant known-field consumer validation, with unsupported major versions isolated to progress. |
| C-014 | MERGE | 95 | Adopt V1's pure package-code producer and V2's grammar parity tests, with V3's full-input rules. Do not commit to copying six expressions before checking reusable parsing code and semantic parity. |
| C-015 | V3 | 97 | A bounded full parse or unknown is correct; a tail is not a task history. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/probes.py:810-822 only answers whether a final marker exists. |
| C-016 | MERGE | 97 | Combine V3's stable input-set reads with V2's reuse of the locked publisher. Preserve in-place publication at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/commands.py:400-413 and test recovery rather than claiming guaranteed old-or-new bytes after a kill. |
| C-017 | V3 | 94 | Equal-copy deduplication and conflict exclusion are stronger than V1's sum or V2's activity-based flag. First group by logical package and resolve different plan revisions, then count tasks; neither freshness nor different pins establishes a second package. |
| C-018 | V3 | 97 | V3 explicitly defines open as total minus completed, including blocked and untouched tasks, with blocked no greater than open. Validate these relations once for every accepted package and project summary. |
| C-019 | NEITHER | 97 | None wires both layouts: /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/render.py:1205-1214 reconstructs the framed observation pane. Add the same progress content to framed and plain layouts before choosing its exact position. |
| C-020 | V1 | 93 | V1's existing sweep-display gate preserves the genuinely disabled surface without leaving the requested feature off in normal use. V2's default-off proposal lacks an enabling path. |
| C-021 | MERGE | 90 | V3 is right that retained rows need a way to be reached; V1 is right that a third focus mode adds work. Specify and test either paging or an existing detail route for every retained worktree, not a permanently hidden `more` count. |
| C-022 | MERGE | 95 | Use V2's concrete width examples with V3's explicit numeric/state text, but retain house boundaries. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/terminal.py:21-24 puts the middle boundary at 116, not 120. |
| C-023 | NEITHER | 96 | No proposed height formula handles both actual screen paths and V3's two-row contradiction. Budget against the framed and plain paths, preserve questions and usable session rows, and allocate one worktree row when a two-row progress area is available. |
| C-024 | V3 | 90 | Canonical identity order and identity-based selection reduce refresh movement. Severity-first sorting can be added only if demanded; it is not needed to compute correct counts. |
| C-025 | MERGE | 95 | Keep explicit unknown and stale labels and never turn unknown into zero. V3's zero-task display needs the empty-input qualification in Concessions, not an automatic 100% or stage-3 transition. |
| C-026 | V1 | 95 | V1 exports the same independent progress document rather than a second reduced representation; V3 omits this integration. The existing snapshot root is closed at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/snapshot.schema.json:6, so the exporter and schema both need deliberate changes. |
| C-027 | V3 | 98 | The reader must retain and validate progress explicitly; extra keys are currently discarded by /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/sweepfile.py:298-314. Tolerance alone does not deliver data to a view. |
| C-028 | V3 | 93 | Active, Open, Blocked and Known directly answer the requested project view while disclosing uncertainty. Avoid presenting file modification times as task completion timestamps or productivity. |
| C-029 | MERGE | 93 | V3 provides a retry-safe proposed marker; V2 correctly gates the protocol changes; V1 offers a limited no-write brainstorm-artifact adapter. Select the scope explicitly and leave universal sub-stage progress incomplete until the corresponding writer or supported adapter exists. |
| C-030 | MERGE | 94 | Start with validated managed plans, retain unsupported work visibly as unknown, and do not silently rewrite legacy evidence. The managed-versus-legacy distinction is explicit at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:7-14. |
| C-031 | MERGE | 95 | V1's file-access/import tests plus V3's session-free fixture test prove more than either alone. A grep banning the word report is neither necessary nor sufficient to prove data independence. |
| C-032 | MERGE | 94 | Use one decision list covering storage/services, item units, stage meaning, freshness, supported plans and any new specification writer. Add ownership and supported specification route as unresolved design requirements, not invented owner answers. |
| C-033 | V3 | 92 | V3's recommendation rests on avoiding duplicate implementation state and operating burden, not an unproven repository-wide absence of database clients. Database presence remains UNVERIFIED in this opening. |
| C-034 | MERGE | 96 | Combine V2's task grammar and reopen fixtures, V1's independent-producer/export tests and V3's malformed-input, concurrency and size-limit cases. Replace V3's false sweep replacement and kill guarantees with tests of the real publisher. |
| X-001 | MERGE | 97 | The live setting is 300 seconds at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/module.py:410, with slack at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/engine/schedule.py:19-20 and :75. Neither V1's ten-minute assertion nor V3's healthy-within-300 implication survives those settings and the collection timeout. |
| X-002 | MERGE | 94 | V3's separate product lifecycle avoids confusing watcher routing with the requested measure. Its exact three stages are still a proposal needing the owner decision, not a fact derived from a watcher word. |
| X-003 | MERGE | 98 | V2 and V3 match the latest-start requirement at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:576-585. V1's latest-verdict-only rule counts orphan and reopened completions incorrectly. |
| X-004 | MERGE | 95 | V3 adds a real specification write, while the seed's no-change constraint concerns implementation task-end writes. Keep derivation for tasks and explicitly gate the selected specification skills, mirrors and retry-safe writer. |
| X-005 | MERGE | 94 | V1 can measure named brainstorm artifact milestones; V2 and V3 are right that this is not a generic wave or cross-command completion count. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:259 ends agent selection in memory, so a complete specification-route measure needs additional declared evidence. |
| X-006 | V3 | 95 | V3's equal-copy deduplication and disagreement exclusion prevent task multiplication better than the other roll-ups. Ownership must still be proven, and different pin values for one logical package cannot bypass conflict handling. |
| X-007 | MERGE | 96 | V2 and V3 correctly keep proven-owned all-complete packages visible before archive. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:46-50 calls an unarchived all-complete package active and requires a fresh final review, not mere marker presence. |
| X-008 | V3 | 98 | Only V3 applies the first-start boundary correctly and includes the source hash. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:44 explicitly permits repinning before that boundary. |
| X-009 | V2 | 98 | V2 describes a locked rewrite correctly; V3 must withdraw replacement of the sweep file. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/commands.py:400-413 explains why replacing the inode breaks persistent viewers. |
| X-010 | V2 | 98 | V2 correctly reports that the existing snapshot uses the string `UNKNOWN` at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/snapshot.schema.json:4 and :41. A new progress contract may deliberately choose V3's null design, but must not call that a copied house rule. |
| X-011 | V3 | 98 | /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/sweepfile.py:298-314 returns selected fields and no progress. V3 names the required reader change rather than equating ignored keys with usable data. |
| X-012 | MERGE | 91 | V3's reachability requirement is valuable, but its new focus and key behavior is additional implementation scope. Prefer the smallest tested paging/detail path that exposes every retained row; V1's permanently hidden rows are not enough. |
| X-013 | V3 | 97 | V3 gives one unambiguous result for an oversized ledger: unknown task counts, never a tail-derived fraction. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/probes.py:810-822 cannot establish a task denominator or numerator. |
| X-014 | NEITHER | 98 | V2's six-row band means project plus five worktree rows unless one slot is reserved, contradicting its four-row statement. Specify a single budget and charge the overflow indicator to it. |
| X-015 | NEITHER | 98 | V3 cannot promise access to worktree rows while showing only a project row when two rows fit. Allocate the second row to the list or state that detail is unavailable; my concession repairs the proposal rather than defending it. |
| X-016 | NEITHER | 97 | V3 leaves the empty-plan lifecycle undefined. /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/SKILL.md:75-76 rejects empty input, so do not infer closing stage from zero complete tasks. |
| X-017 | V1 | 95 | V1's normal sweep-enabled display meets the visibility requirement; V2's default-off switch has no named enabling path. Preserve disabled-mode goldens without making the first deliverable invisible. |
| A-001 | ACCEPT | 96 | Existing task-end verdict lines support read-time derivation without a second implementation write; keep the single-writer and freshness qualifications already made explicit. |
| A-002 | REJECT | 96 | Folder enumeration is not managed-plan validation; require the identity and source checks cited in Shared assumptions. Exact local census counts were not independently checked. |
| A-003 | QUALIFY | 96 | A managed ledger has a pin once created, but a not-yet-started plan can have no ledger. Distinguish pre-start zero completion from unreadable or invalid evidence. |
| A-004 | REJECT | 98 | The first start, not pin existence alone, freezes plan and source hashes under the managed-workspace rule. The progress reader never writes a replacement pin itself. |
| A-005 | REJECT | 95 | A worktree can contain multiple package records and needs per-package facts plus a mixed-stage summary. Do not infer one issue or one package from a single progress row. |
| A-006 | REJECT | 97 | Tracked package presence and changed paths do not prove worktree ownership. No variant yet specifies a sufficient binding, so exact membership remains a design blocker. |
| A-007 | QUALIFY | 97 | A configured module cadence is useful only with a running host timer. Keep age and stale states and verify deployment instead of promising an installed timer. |
| A-008 | QUALIFY | 95 | Additional full reads need time, byte and discovery bounds, with partial coverage on exhaustion. No timing or scale result was measured here. |
| A-009 | REJECT | 98 | The framed screen rebuilds its own panes rather than consuming the ordinary header. Both layout paths need explicit progress integration and height tests. |
| A-010 | QUALIFY | 98 | A new key works only after reader, view, exporter and closed-schema changes. Preserve the existing envelope and version the independent nested progress contract separately. |
| A-011 | QUALIFY | 94 | Task-only arithmetic is coherent if selected explicitly, but it measures task counts, not equal effort or all project work. Keep issues, pull requests and specification steps out of the same fraction. |
| A-012 | ACCEPT | 97 | All variants recognize changing ledger input; V3 adds the strongest bounded full-input treatment. This does not make concurrent ledger writers supported. |
| A-013 | QUALIFY | 95 | A local read-time design needs neither a database nor a new service, provided the existing collector operates. New infrastructure still needs its separate owner decision. |
| A-014 | QUALIFY | 95 | Bind sub-stage counts to one declared process instance, route and revision. An issue number or artifact folder name alone cannot provide that binding. |
| A-015 | QUALIFY | 95 | A source-agnostic document is not a discovery or trust protocol. Explicitly configure its local source and project identity, then specify extraction, validation and reader locking. |
| A-016 | REJECT | 98 | File-derived strings need the existing terminal text cleaner before display and width calculation. Keep canonical identities separate from cleaned labels to avoid merging distinct records. |

## Round 2: Rebuttals

### Variant 1 Advocate (opus:architect)

### Round 2 rebuttal: Variant 1 (opus, architect)

Paths are under `src/superclaude/` unless they start with `.dev/` or `docs/`. Every `file:line` below was opened in this round on 2026-12-22 unless marked "per diff analysis" or UNVERIFIED. I speak first in Round 2, so this answers the three Round 1 statements only.

#### Responses to criticisms
1. **Done rule (V2 weakness 1, V3 weakness 1; X-003). Concession stands.** `skills/sc-implement-protocol/scripts/unattended_report.py:576-585` counts a `complete` only when `0 <= last_s < last_v`. A second executor script agrees independently: `scripts/archive_workspace.py:366-368` drops a task's latest verdict on every new `start`. V1's rule was wrong; adopt V2's rule and its T4 and T5 fixtures.
2. **"A heading regex covers fewer plans than the executor's Wave 0 enumeration" (V2 weakness 2; V3 verdict C-004 citing `SKILL.md:90-98`). Partly countered.** V2 is right that `sc-implement-protocol/SKILL.md:94-96` accepts checkbox items, numbered items and headings, and `:76` makes a prose-only file one task T1. But this feature counts managed packages under `.dev/tasks`, and the executor's own archive step refuses a managed plan without unique task headings: `_TASK_HEADING` at `archive_workspace.py:68-70`, and `E-ARCHIVE-TASKS "plan needs unique '## Task N' headings"` at `:336-338`. A checkbox plan in `.dev/tasks` can never be archived, so headings already are the code's definition of a managed total. Copying all of Wave 0 is not needed. Concession: V1's `^## Task [0-9]+` is narrower than that regex. It misses `### T1` and ids such as `3a`, so adopt `_TASK_HEADING` exactly, plus its uniqueness rule.
3. **Cadence (V2 weakness 3, V3 weakness 2; X-001). Conceded.** The sweep runs every 300 s (`cli/sweep/module.py:410`), with a 100 s timeout (`:411`). The observer default of 1200 s (`cli/observe/commands.py:104`) is still sound. Only its stated reason is stale: "two intervals of the 10 minute sweep job" (`:103`, `:529-530`). At 300 s plus 100 s, 1200 s means about three missed runs, which is a fair stale signal, so I keep the value and correct the comment.
4. **Over-limit ledger is undefined (V2 weakness 4; X-013). Conceded.** Over the bound, the result is unknown and is never derived from the tail.
5. **Pin guard too eager (V2 weakness 5, A-004; X-008). Conceded, now with the exact rule.** `archive_workspace.py:344-352`: pins may be appended only before the first start. The latest pin must equal both the plan hash and the source hash, or the result is `E-PLAN-CHANGED`. My "last pin against plan hash only" misses the source and the pre-start re-pin.
6. **Watcher stage words used as "of 3" (V3 weakness 2; X-002). Conceded as the default.** `.dev/issues/1099/issue-summary.md:49` says the watcher's stage routing is "not the same as the proposed 1-of-3 measure". An agent wrote that line and the owner did not, so it informs the choice without settling it. Still, the contract must not freeze watcher words as the index. A new fact also hurts my source: the coordinator renames `stage.md` to `stage.done` right after it advances (`docs/designs/issue-watcher-status-pipelines.md:198`), so reading only `stage.md` loses the stage partway through a run.
7. **Artifact count is narrow, and enrichment can be skipped (V3 weakness 3; X-005). Partly conceded.** `sc-brainstorm-protocol/SKILL.md:188` ("Otherwise | Skip enrichment") and `:205` ("Wave proceeds even if all sources failed") mean my "enrichment done when `enrichment/` holds a file" rule would leave a skipped run at 3 of 4 forever. Fix: the steps are ordered, so a later step's file marks an earlier missing step `skipped`, which counts as passed and is shown as `skipped`. Counter: V3's demand that file presence prove *successful* completion goes beyond REQ-1099002. With V3's own name, "artifact milestones", and `basis: artifact-presence`, the count is honest, and it is the only v1 option with no protocol write (V3 concession 3 agrees that the writer is real scope).
8. **Ownership and multiplied roll-up (V2 weakness 10, V3 weakness 4; A-006, X-006). Conceded.** A concrete binding built from code that already exists is in New evidence N-2 and N-3.
9. **Head placement (V2 weakness 10, V3 weakness 5; A-009). Conceded.** There is a new reason why V2's separate PROGRESS frame is also wrong; see N-5.
10. **Null attributed to the snapshot (V3 weakness 7; V2 verdict X-010). Conceded.** Null stays, stated as a deliberate deviation. V2 (concession 10) and V3 (verdict C-012) now both prefer null plus a state word.
11. **`+k more` hides rows that cannot be reached (V3 verdict C-021). Partly conceded.** No route in the TUI reaches hidden rows. A third focus mode is a new key scheme, though, and REQ-1099001 asks only that progress "is shown". Merged: v1 keeps `+k more` and hides the least urgent rows first. The snapshot export carries every worktree (C-026), and reachability is recorded as a follow-up.
12. **Export counts and states only (V2 verdict C-026). Countered.** A reduced export would be a second representation with its own version. Exporting the same document keeps one schema, and the label risk is handled by `sanitize` (A-016). V3 sides with V1 here.
13. **Row order (V2 and V3 verdicts C-024). Partly conceded.** Put blocked rows first, because people need to see them. Then sort by stage and label. Never sort by ratio, because rows would then jump at every task end.

#### Updated assessment of the other variants
- **V2 (sonnet, analyzer).** In Round 1, V2 conceded its placement, its activity rule, its stage default, its cadence, its pin guard, its missing aggregation rule and the `int | "UNKNOWN"` union. It also took up three V1 positions: the `show_sweep` tie (X-017), the open and scandir allowlist plus AST import tests (C-031), and brainstorm artifact steps for the brainstorm route (A-014). That leaves one real dispute with me, the total rule (C-004), and N-1 below settles it in favour of headings for managed packages. V2's lasting contributions are the done rule with T4 and T5, the grammar pin, "a percent is never stored", the T15 empty-diff test, the owner questions D5 and D6, and a count I did not have: `stage.md` is present in 27 of 29 worktrees. That count is V2's own and I did not re-run it.
- **V3 (haiku, backend).** V3 withdrew atomic replace (concession 1) and the 300 s stale limit (concession 2), accepted that the spec writer is real scope (concession 3) and that a package folder does not prove ownership (concession 4), and fixed its own row and empty-plan contradictions (concession 6). It now prefers V1's producer location, V1's unchanged export, the existing text cleaner and the 116-column boundary (concession 8). Its stage model is a better default than mine (C-003). Its `packages[]`, `coverage`, `revision` and `observedAt` fields are the right additions to the contract. Two gaps lower my trust in its table:
  - It ends with two unfilled placeholders (`round1-v3-haiku-backend.md:112-113`), so V3 gave no verdict rows for any X- or A- point. Its positions on those points come only from its prose.
  - It gives 90-98 % confidence even to cosmetic rows (S-001: 92 %), so its confidence numbers do not separate strong claims from weak ones.
- **What changed in my view.** I now take V3's stage model as the default and V3's package level and coverage fields, and I keep V2's done rule. I no longer think any proposed placement works, mine included, and I now think ownership can be decided from data the sweep already collects (N-2, N-3).

#### New evidence
- **N-1: the repository already has two parsers of the managed ledger, and they define the total.** `archive_workspace.py:68-70` defines the task-heading regex. `:336-338` requires the headings to be present and unique, `:344-352` holds the pin rule (append-only before the first start; the latest pin must equal the plan and source hashes), `:356-363` makes an unknown ledger id an error (V3's U-019), and `:366-368` lets a new start clear an earlier completion. `unattended_report.py:576-585` is the second parser. No module under `cli/` imports a skill script: Grep for `from superclaude.skills`, `import superclaude.skills` and `skills/sc-implement-protocol/scripts` under `src/superclaude/cli` found 0 hits. So the producer is a third copy, as V2 says (U-010), and its drift guard should be a parity test: the same fixture ledgers go through both scripts and through `contracts/progress.py`, and the task sets, done ids and pin verdicts must match.
- **N-2: an owner-approved issue-to-package binding already exists.** The tasklist locator (`skills/sc-issue-protocol/refs/claim.md:136`) defines the package of issue N as "the one package in the `to-do` folder ... whose `source.md` has a line starting `# Summary: #<N> ` within its first five lines". It skips failed contracts and refuses to choose when there are zero or several matches ("nothing picks a tasklist by name pattern, date or guess"). Coverage is low: only 4 of the 63 to-do `source.md` files in this checkout carry that line (Grep count). So the binding is needed but not enough on its own.
- **N-3: the sweep already sees each worktree's own files, untracked ones included.** Its status call uses `--porcelain=v1` and `--untracked-files=all` (`cli/sweep/probes.py:103-107`). `_package_active` checks that per-worktree list (`:1315-1319`), and `WorktreeState` carries `branch` (`:1310`). A fresh `.dev/issues/<N>/stage.md`, an uncommitted brainstorm folder (git status lists this run's folder `?? .dev/brainstorms/20261222-issue-1099-progress-bars-kpis/`) and a ledger being appended all appear in that worktree's `changed_paths` without any new read. In this checkout, `.dev/issues/*/stage.*` matches only `1099/stage.md`, although other issue folders such as `1002/result.md` are present. So stage files do not spread across worktrees the way tracked `.dev/tasks` folders do.
- **N-4: `stage.md` is short-lived.** Workers write it at the start of every stage (`skills/sc-issue-protocol/templates/launch-prompt.md:32`), and the coordinator renames it to `stage.done` after it advances (`docs/designs/issue-watcher-status-pipelines.md:198`). The reader must take `stage.md`, else `stage.done`. `cli/issue_pipeline/discover.py:280-328` already scans these files with lstat only, refuses symlinks and caps the scan at `MAX_NAMES = 500` (`:242`); reuse those guards rather than write a new scanner.
- **N-5: a separate PROGRESS frame would switch the whole screen to the other layout.** A frame costs two border rows (`FRAME_ROWS = 2`, `cli/observe/render.py:238`). `_framed_ledger` returns `None` when `capacity < min(MIN_LEDGER_ROWS, ...)` (`:1222-1224`), and the caller then falls back to the plain head (`:1427-1436`). V2's PROGRESS pane (V2 concession 1) would therefore turn the framed screen into the plain one on a short terminal as soon as a worktree becomes active. The OBSERVATION pane is already built from view fields (`:1205-1210`), so progress lines added there cost no border rows.
- **N-6: V1's widths already match the house boundaries.** `LINE_WIDTH = 116` and `FULL_WIDTH = 160` (`cli/observe/terminal.py:23-24`) are the classes V1 used, and V3 withdrew its 120 (concession 8).
- **N-7: A-008 costs little once ownership is bound.** Membership comes from the `changed_paths` that are already collected (N-3) and from one `source.md` head read per to-do package for issue lines (N-2). Plan and source hashing and the full ledger parse then run only for owned packages, a handful per worktree, not 105 packages times 29 worktrees. The 90 s budget figure is cited per the diff analysis.

#### Merged-spec resolutions
- **C-001 (active worktree).** A worktree is active when its own sweep `changed_paths` names a `.dev/issues/<N>/stage.md` or `stage.done` (whose N must match the `issue-<N>` part of its branch name, when the branch has one) or a path inside a to-do package (`_package_active`). Folder presence alone never counts. *Changed:* I dropped my "to-do package with no `FINAL:`" clause.
- **C-002 (several packages).** Each worktree has `packages[]`. A package belongs to a worktree through the tasklist locator rule for its issue N (N-2) or through `_package_active` (N-3). The worktree measure is the sum over its distinct owned packages, and the label shows `+n pkgs` when there is more than one. *Changed:* this replaces my single `measure` and `issue`.
- **C-003 (stage 1 of 3).** The contract carries `stage.word` (the raw watcher word from `stage.md`, else `stage.done`, shown as display only) and `stage.index`/`of`, set by one adapter function. The default mapping is V3's: 1 when no valid managed plan is bound; 2 when a bound plan has at least one task not complete; 3 when all tasks are complete and the package is awaiting review, `FINAL:` or archive. A headingless or empty plan gets index null, never 3. The mapping stays an owner decision. *Changed:* I dropped watcher words as the index.
- **C-005 (done).** Use V2's rule: the latest verdict is `complete` and the task's latest `start` comes before it. Ruled completions count as done and carry a `ruled` count. A parity test against `unattended_report.py` and `archive_workspace.py` guards the rule (N-1). *Changed:* this replaces my latest-verdict rule.
- **C-007 (freshness).** No new write. The spec promises "one sweep run plus one observer poll". It names the 300 s cadence and the host cron dependency (`core/WORKER-CONTRACT.md:161-163`, per diff analysis) as owner question D5, and corrects the "10 minute" comments at `observe/commands.py:103,529-530`. *Changed:* I dropped my 10-minute promise.
- **C-009 (storage).** Choose option (a): derive inside the sweep and publish under key `progress` of `latest.json`. V3's `spec-progress.json` writer and V1's option (f), where the observer derives on its own cycle, are listed as later options gated on the owner. Unchanged.
- **C-011 (contract shape).** The root carries `schemaVersion`, `producer`, `generatedAt`, `observedAt`, `revision` and `coverage`, plus `project{activeWorktrees, unknownWorktrees, omittedWorktrees, tasks{done,total,open,blocked}, stageCounts}` and `worktrees[]{key, label, issue, stage{word,index,of}, packages[]{packageKey, planSha, sourceSha, state, tasks{done,total,blocked,ruled}}, steps[], signals, basis}`. Unknown values are null plus a `state` word. Names are camelCase, like the snapshot the document is exported into, and the sweep envelope stays snake_case. No percent is ever stored. *Changed:* I added V3's package level and envelope fields.
- **X-001 (cadence against stale).** The cadence is 300 s. The spec keeps the observer's single `--sweep-max-age` threshold (default 1200 s) and puts no `maxAgeSeconds` in the contract, only `observedAt`. *Changed:* I keep the value but correct its reason.
- **A-005.** REJECT: the contract uses `packages[]` with a sum, as in C-002.
- **A-006.** REJECT: the binding is the one in C-001 and C-002.
  - A package is identified by `packageKey` plus `planSha`, and appears once in the project totals. When two worktrees own the same package, it is counted once with state `conflict`.
  - A worktree whose only evidence is uncertain (for example, issue files but no bound package) is counted in `unknownWorktrees` and never in `activeWorktrees`.
  - Committed, idle work drops out of the active count. This limit is stated in the spec.
- **A-007.** QUALIFY: as in C-007. Age is shown on screen, and the spec states that no `superclaude` command installs the tick.
- **A-009.** REJECT, and replace the head placement with this:
  - The framed path puts progress lines inside the OBSERVATION pane, after `changes_line`. The plain path adds them to `head` after the changes line.
  - The row count is `min(wanted, capacity_without_progress - MIN_LEDGER_ROWS)`, so progress never makes `_framed_ledger` return `None` (N-5).
  - Golden screens cover both paths at 80x10, 116x24 and 160x40, plus ASCII mode.
  - *Changed:* this replaces my head-only design.
- **Also settled (C-004, C-029).** The task total is `_TASK_HEADING` with uniqueness (N-1). The spec stage counts brainstorm artifact milestones, with the skip rule from response 7. A brainstorm folder is bound to a worktree by that worktree's `changed_paths`, then by the `issue-<N>-` part of the folder name, then by the lexically greatest name. Other spec routes show unknown.

#### Per-point verdicts, round 2

| point | superior approach | confidence % | evidence |
|---|---|---|---|
| S-001 | MERGE | 55 | V1 and V2 are the same: an H1 and numbered H2 headings let sections be cited. Cosmetic. |
| S-002 | V2 | 60 | `issue`, `created` and `status` say what the file is. |
| S-003 | V2 | 70 | A `Source:` line per REQ makes traceability checkable. |
| S-004 | MERGE | 75 | Keep V3's integrity rules, in a producer-rules section of their own. |
| S-005 | V2 | 60 | Relative `file:line` plus a read date; I moved from V1 because the date makes citations checkable. |
| S-006 | V2 | 75 | One defined UNVERIFIED label, used consistently. |
| S-007 | V1 | 60 | Lettered rows (V1 and V2) let decisions point at one option. |
| S-008 | V2 | 65 | Mock-ups per width class turn straight into golden screens. |
| S-009 | MERGE | 75 | V2's ids and test-file map, plus V3's failure-injection rows. |
| S-010 | MERGE | 70 | One decision list (V2's form, plus V3's alternatives). |
| S-011 | V2 | 65 | Ids plus a measured risk. |
| C-001 | MERGE | 75 | Use per-worktree `changed_paths` evidence (`probes.py:103-107,1315-1319`); folder presence fails (A-006). |
| C-002 | V3 | 85 | `packages[]`, bound through the locator rule (`claim.md:136`) or `_package_active`. |
| C-003 | V3 | 60 | `issue-summary.md:49` keeps watcher words apart from 1-of-3; an empty plan gets index null. Owner decision. |
| C-004 | MERGE | 75 | `_TASK_HEADING` plus uniqueness (`archive_workspace.py:68-70,336-338`) plus V3's unknown-id conflict (`:356-363`). |
| C-005 | V2 | 92 | `unattended_report.py:576-585`; `archive_workspace.py:366-368` agrees. |
| C-006 | V3 | 90 | After the first start, compare both hashes against the latest pin (`archive_workspace.py:344-352`). |
| C-007 | V3 | 80 | Promise one sweep plus one poll; the cadence is 300 s (`module.py:410`) and needs a host cron. |
| C-008 | MERGE | 75 | Keep the observer's single `--sweep-max-age` (V1, V2) and V3's `observedAt`; no second clock. |
| C-009 | MERGE | 80 | Derive (V1, V2); V3's spec writer is a later option gated on the owner. |
| C-010 | V3 | 55 | Effort as relative words; the hour figures were not measured. |
| C-011 | MERGE | 75 | V1's typed stage and basis, V3's packages and envelope fields, V2's "no stored percent". |
| C-012 | MERGE | 70 | Null plus a state word (V3; V2 conceded), declared as a deviation from `snapshot.schema.json:4`. |
| C-013 | MERGE | 70 | House additive rule, V3's closed-object note, V1's enum rule labelled as an extension. |
| C-014 | MERGE | 80 | V1's `contracts/progress.py`, V2's re-implementation, and a parity test against both scripts (N-1). |
| C-015 | V3 | 85 | Bounded full parse; over the bound, unknown. |
| C-016 | MERGE | 80 | Keep the existing in-place `flock` writer (V2) and add V3's paired plan-and-ledger read. |
| C-017 | V3 | 80 | Dedupe by package and plan hash; V1 multiplied counts and V2's key misses unchanged folders. |
| C-018 | V3 | 80 | `complete + open = total` and `blocked <= open` are testable invariants. |
| C-019 | NEITHER | 85 | Progress goes inside the OBSERVATION pane and the plain head (N-5, `render.py:1205-1210,1222-1224`). |
| C-020 | V1 | 85 | `show_sweep` is on in the CLI (`observe/commands.py:272`); V2 and V3 agree. |
| C-021 | V1 | 60 | No new focus mode in v1; the export carries every row; reachability is a follow-up. |
| C-022 | V1 | 60 | The 116 and 160 boundaries match `terminal.py:23-24`. |
| C-023 | MERGE | 65 | V1's closed formula, rebased on `capacity` (`render.py:1222`) with the `MIN_LEDGER_ROWS` floor. |
| C-024 | MERGE | 55 | Blocked first (V2), then stage and label (V1); no sort by ratio. |
| C-025 | MERGE | 65 | V1's reason words in place of the bar, plus V3's zero and stale rules. |
| C-026 | V1 | 60 | Export the same document; one schema; strings sanitized. |
| C-027 | V3 | 90 | `parse_sweep` keeps only the fields it names. |
| C-028 | MERGE | 65 | Active (with `+?`), done/total, Open, Blocked, Known, last change; retries only on worktree rows. |
| C-029 | MERGE | 70 | V1's milestones with the skip rule (`SKILL.md:188,205`) and the `changed_paths` binding; V3's writer gated. |
| C-030 | MERGE | 65 | Managed packages only; legacy out (V2); unrecognised plans shown unknown (V3). |
| C-031 | MERGE | 75 | V1's allowlist and AST tests, plus V3's session-free fixture. |
| C-032 | MERGE | 75 | One list: storage, item scope, stage map, tick owner, spec writer, legacy, the D6 triage line. |
| C-033 | V2 | 70 | A recorded search with 0 hits. |
| C-034 | MERGE | 80 | V1 F1-F10, V2 T3/T4/T5/T15, V3 failure rows, plus the N-1 parity test and N-5 layout tests. |
| X-001 | MERGE | 85 | Cadence 300 s (V3); stale at the observer's 1200 s (V1's value, corrected reason). |
| X-002 | V3 | 60 | Watcher words are not the index; owner decision. |
| X-003 | V2 | 92 | `unattended_report.py:576-585`. |
| X-004 | V2 | 85 | No new write in v1. |
| X-005 | MERGE | 65 | V1's count, named "artifact milestones", with the skip rule. |
| X-006 | V3 | 80 | Package-keyed dedupe on top of the ownership binding. |
| X-007 | V2 | 70 | A package with `FINAL:` awaiting archive is shown as stage 3, `awaiting-final`. |
| X-008 | V3 | 90 | `archive_workspace.py:344-352`. |
| X-009 | V2 | 90 | The existing writer keeps its hard-link-then-`flock` design; V3 withdrew its replace rule. |
| X-010 | MERGE | 65 | Null plus a state word, declared; V1's "copied" claim was false. |
| X-011 | V3 | 90 | The reader must change. |
| X-012 | V1 | 65 | No new key scheme in v1. |
| X-013 | V3 | 85 | Over the bound, unknown. |
| X-014 | V1 | 55 | A single formula; the merged formula is rebased (C-023). |
| X-015 | V1 | 60 | `+k more` makes no scrolling promise. |
| X-016 | MERGE | 70 | A headingless or empty plan cannot be archived (`archive_workspace.py:337`), so it is unknown, not stage 3. |
| X-017 | V1 | 85 | Tie to `show_sweep`. |
| A-002 | REJECT | 85 | Non-plan folders exist; only a bound package with a unique-heading plan is measured. |
| A-004 | REJECT | 92 | A pre-start re-pin is legal (`archive_workspace.py:344-348`). |
| A-005 | REJECT | 85 | `packages[]` with a sum. |
| A-006 | REJECT | 88 | Tracked folders; bind through `changed_paths` and the locator (N-2, N-3). |
| A-007 | QUALIFY | 80 | 300 s only if the host cron runs; show age. |
| A-008 | QUALIFY | 70 | Ownership confines the heavy reads to bound packages (N-7); a scale test is still needed. |
| A-009 | REJECT | 92 | `render.py:1427-1436`; use the OBSERVATION pane (N-5). |
| A-010 | REJECT | 90 | `SweepRead` needs a `progress` field. |
| A-014 | QUALIFY | 75 | Brainstorm route only in v1; other routes unknown. |
| A-015 | QUALIFY | 70 | Standalone schema; `latest.json` key `progress` is the named v1 location. |
| A-016 | QUALIFY | 80 | `sanitize` every displayed string; keep the raw identity apart (V3). |

### Variant 2 Advocate (sonnet:analyzer)

### Round 2 rebuttal: Variant 2 (sonnet, analyzer)

Paths are under `src/superclaude/` unless they start with `.dev/` or `docs/`. "Opened" means I read the lines in this round on 2026-12-22. "Counted" means a read-only shell count in this worktree. UNVERIFIED means I did not open it. I speak second: this answers V1's Round 1, V3's finished Round 1 (144 lines; its two placeholders are filled and it gives verdicts on every S-, C-, X- and A- point) and V1's Round 2.

#### Responses to criticisms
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

#### Updated assessment of the other variants
- **V1 (opus, architect).** Went from my main target to my closest ally. It conceded the done rule, cadence, placement, active rule, roll-up and pin guard, and its Round 2 added three facts I had missed and have now opened: the tasklist locator (`skills/sc-issue-protocol/refs/claim.md:136`), the archive script as a second parser (`archive_workspace.py:344-368`), and the OBSERVATION-pane placement. I now rank V1's producer location, allowlist tests and milestone count above my equivalents. Two V1 positions I still reject: the "lexically greatest brainstorm folder" fallback (see New evidence N-3) and a `worktrees[]` wire format.
- **V3 (haiku, backend).** Judged on the finished file, V1's "missing verdicts" complaint is a timing artifact and does not stand: every S-, C-, X- and A- row is there. V1's other complaint does stand: confidence is 90-98 on cosmetic rows (S-001 at 92), so V3's numbers do not separate strong from weak. V3 withdrew atomic replace, the 300 s stale limit, the 120-column edge and its two contradictions, and conceded that a folder is not ownership. What I take from it: `packages[]`, `revision`, `observedAt`, `coverage`, pre-start versus post-start pin rule (including `source_sha256`), strict full parse with unknown over a size bound, and the "100% grants no permission" rule.
- **What changed in my view.** I no longer think "derive from the ledger" needs a Wave 0 copy; I thought V1's heading rule was weak and it is the code's own definition. I now think the biggest unsolved risk is ownership (which worktree owns a package), not counting. The counting core is settled by three independent parsers that agree.

#### New evidence
- **N-1: who runs the sweep on a timer.** Grep for `crontab` under `src/superclaude` finds exactly two lines. `cli/engine/cli.py:3` (opened) says "Nothing starts `engine tick` in Stage 1: no crontab line". `core/WORKER-CONTRACT.md:168` (opened) says the `coord_watch` module of the same tick "runs from one owner-approved crontab line", and that `superclaude engine status` shows its health. So an approved host line is documented, and no command in the repo installs it. The sweep module is due every 300 s (`cli/sweep/module.py:410`), and `cli/engine/schedule.py:20,61,75` (opened) lets a run start `cadence_s - 30` after the last cycle, so runs are 270 to 330 s apart.
- **N-2: three different "stale" numbers exist.** `engine status` calls a tick module unhealthy when its last complete scan is older than 600 s (`cli/engine/cli.py:25-26,134-145`, opened). The observer defaults `--sweep-max-age` to 1200 s with a stale comment about a "10 minute sweep job" (`cli/observe/commands.py:102-104`, opened). V3 proposed 300 s. A dashboard that shows "fresh" for 600-1200 s while `engine status` says unhealthy is a wrong-signal window. This belongs in owner decision D5, not in the contract.
- **N-3: `.dev/brainstorms` and `.dev/issues` are tracked, like `.dev/tasks`.** Counted: `git ls-files` lists 3761 files under `.dev/brainstorms` (108 folders, only 11 with `issue-<digits>` in the name) and 4878 under `.dev/issues`. So V1's last fallback for binding a spec folder, "the lexically greatest name", picks the newest committed folder in every worktree: the same trap as A-006. Untracked evidence (this run's own folder and `stage.md` show as `??`) is per worktree. Counted: 29 `stage.md` files across 31 worktrees, and no `stage.done` anywhere right now.
- **N-4: the tasklist locator binds almost nothing today.** Counted: only 2 of 63 to-do `source.md` files have a `# Summary: #<N> ` line in the first five lines (V1 said 4; I did not reproduce 4). The rule (`claim.md:136`, opened) is correct and strict, but it cannot be the main binding. `changed_paths` is: the sweep's one status call uses `--untracked-files=all` (`cli/sweep/probes.py:103-109`), `_package_active` tests it per worktree (`:1315-1319`), and `WorktreeState` already carries `dev_tasks_unsaved` (`:1304`).
- **N-5: parsers.** No module under `cli/` imports a skill script. Grep for `superclaude.skills`, the script folder and both script names finds one hit: a docstring at `cli/swarm/recipes/bare_review_v1.py:208`. V1's "0 imports" holds. So the producer is a third copy, and the drift guard is a parity test over shared fixtures plus my grammar pin against `ledger.md`.
- **N-6: counted census today (the tree moved since the diff).** 108 to-do folders (diff: 105); 35 with a ledger; 28 with a start and no `FINAL:`; 6 with `FINAL:`; 70 with no `progress.md`; 13 with no plan file. These are consistent with the diff apart from the folder total.
- **N-7: width classes.** `observe/terminal.py:21-24` (opened): `MIN_WIDTH` 80, `LINE_WIDTH` 116, `FULL_WIDTH` 160. V1 is right that the house edges are 116 and 160.

#### Merged-spec resolutions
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

#### Per-point verdicts, round 2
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

### Variant 3 Advocate (haiku:backend)

### Round 2 rebuttal: Variant 3, the backend proposal

Background: the dashboard needs trustworthy counts, not another editable counter. The merged design should derive task facts during the existing sweep, publish one independent progress document, and show missing coverage explicitly. The remaining risks are ownership, specification milestones and the difference between collected facts and permission to close work.

Read on 2026-12-22: all three proposals, the comparison, all three first-round statements and both earlier second-round rebuttals. Code citations below were opened directly in excerpts of at most 80 lines. This is a specification proposal, not implemented behavior or an owner decision; runtime tests, host scheduling, repository-wide database searches and the other advocates' package censuses remain UNVERIFIED here.

#### Responses to criticisms

1. **The strongest opposing cases.** V1, the architecture proposal, rightly puts source-specific reading behind a pure producer and tests which files it opens; its unchanged export avoids two competing representations. V2, the analysis proposal, rightly insists that a completion needs a preceding start, supplies the reopened-task and orphan-completion tests, and names changes to specification skills as real scope. I accept those arguments before defending V3's remaining integrity rules.

2. **Replacing the sweep file breaks existing viewers. Conceded, without qualification.** Both opponents' first-round criticism and V1's second-round publication verdict are correct: /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/commands.py:400-413 explicitly preserves the same file identity, rewrites under an exclusive lock and attempts backup restoration after failure. Withdraw V3's replacement rule and its guaranteed old-or-new bytes after process death; preserve the publisher, test failure recovery, and retain only whole validated last-good progress, visibly stale. A lock around publication does not itself prove that collection was serialized.

3. **The 300-second stale threshold can flag healthy collection. Conceded.** /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/module.py:406-411 sets a 300-second cadence and 100-second timeout; /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/engine/schedule.py:56-76 permits early scheduling and clock recovery. Remove the second threshold from the document, keep observation time, and initially use the observer's configured policy, whose default is 1200 seconds at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/commands.py:102-104. V2's second-round warning about engine health is useful, but data age and collector health are different claims: neither threshold proves the other is healthy.

4. **The specification writer is extra work, lacks a mirror-change risk and cannot satisfy the requirement merely by existing in a schema. Conceded.** V3's “Spec-stage sub-progress” proposes a new writer, not an existing capability. Unlike a second task counter, it records evidence the task ledger does not contain, so the two writes are not equivalent; nevertheless the selected specification skills, plugin mirrors, process binding, resets, retries and failures all need explicit scope and approval. Move that writer out of the first delivery recommendation; accept a narrowly labelled brainstorm-artifact adapter only for an unambiguously bound run, without claiming universal sub-stage coverage.

5. **V3's activity rule counts inherited folders. Conceded; both second-round replacements still need a qualification.** /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/probes.py:1315-1319 defines activity as changed paths inside either the to-do or done package location, not a durable assignment. Changed paths identify useful local evidence, but any edit under an archived package can trigger this flag and committing a live ledger removes that evidence. The strict issue-to-package locator at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-issue-protocol/refs/claim.md:134-136 proves a package's issue, not which worktree owns it; reject folder presence, newest-folder guesses and “clean means inactive” as exact membership rules.

6. **One bar hides multiple packages and conflicting revisions. Conceded in part, defended in part.** V3 already has a package collection and a sum rule, unlike the original alternatives, but its worktree flag does not solve ownership. Keep package-level stages and counts, use a mixed-stage worktree label when necessary, group project totals by project and logical package before comparing revisions, count equal evidence once, and exclude divergent evidence with partial coverage. Different plan hashes must not turn one logical package into two counted packages.

7. **The parser and task-total decision were deferred. Conceded and now resolved more narrowly.** /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:68-70 defines the managed task-heading pattern, and :336-338 requires a nonempty unique task set. Adopt that supported form, not a copy of the executor's broader informal-plan enumeration; validate managed identity first. Keep the start-before-completion rule at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:576-585, and preserve the first-start pin boundary for both plan and source at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:38-44. Do not claim the two existing scripts agree on every malformed ledger; see New evidence.

8. **Placement, height arithmetic and a third keyboard focus were not implementable as written. Conceded.** /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/render.py:1205-1224 builds the framed observation pane and computes remaining session capacity; :1427-1436 chooses that pane instead of the ordinary header. Put the same progress content inside the existing observation pane and ordinary header, not a new frame; budget it after mandatory questions, footer and usable session rows. Withdraw V3's new Tab/arrow focus for the first delivery, state how many rows are hidden, and export all retained rows; this is a deliberate limit, not a claim that hidden terminal rows are reachable. The original two-row scrolling promise is withdrawn.

9. **Empty-plan stages and width boundaries contradict V3's own rules. Conceded.** An empty or headingless managed task set is unmeasurable, never automatically review/closeout, because the managed archive check rejects it at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:336-338. Use the existing 80, 116 and 160-column boundaries at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/terminal.py:21-24. A missing valid plan is not by itself proof of specification stage either: unreadable evidence stays unknown; stage 1 requires positive specification evidence.

10. **No module, test mapping or concrete screen examples were named. Conceded.** Propose a new pure producer at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/contracts/progress.py and new producer/schema fixtures at /home/coder/workspaces/worktrees/IronClaude/issue-1099/tests/test_progress.py; those are proposed paths, not claims of existing files. Map bounded reads and no-write checks into the existing suites /home/coder/workspaces/worktrees/IronClaude/issue-1099/tests/sweep/test_probes_allowlist.py and /home/coder/workspaces/worktrees/IronClaude/issue-1099/tests/sweep/test_readonly.py, whose test purposes I opened. Adopt V2's width-specific examples, corrected to the merged stage meanings, plus golden checks for both screen paths, unsupported progress versions, snapshot export and the disabled sweep surface; observer test-file contents remain UNVERIFIED here.

11. **V3's wire format, compatibility and export need a firmer choice. Partly conceded.** Keep a worktree collection with nested packages: different data producers can emit worktree facts without making the contract ledger-dependent; generic CI-only units are not needed for this worktree-dashboard issue. Accept V1's unchanged nested export, V2's rule that percentage is computed rather than stored, and exact producer validation versus tolerant known-field consumer validation. Null plus a reason remains deliberate: /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/snapshot.schema.json:4-6 instead specifies the string UNKNOWN and closes its root, so the new choice and export change must be explicit. File-derived display strings must use the existing cleaner at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/sanitize.py:27-48; keep opaque identity separate from cleaned labels.

12. **Strict consistency and rollback claims were overstated. Conceded.** Read the plan, source, managed contract and ledger as one bounded input set, retry one observed change, then report conflict; this detects ordinary overlapping edits, not every possible simultaneous rewrite. A content revision proves equal normalized facts, not chronological order; neither wall-clock time nor a fresh publication timestamp proves newer task evidence. Keep whole last-good data stale on failure without claiming cross-restart rollback prevention. The single-writer precondition remains explicit at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/ledger.md:149.

13. **Overconfident cosmetic verdicts and missing verdict rows. One concession, one correction.** The 90-plus confidence values on cosmetic preferences were poorly calibrated; this table separates preferences from directly verified mechanics. V1's second-round claim of two unfinished placeholders is no longer true of the file I opened: /home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/adversarial/adversarial/round1-v3-haiku-backend.md:112-144 contains the contradiction and assumption verdicts, as V2's second-round introduction acknowledges. Treat the earlier observation as a timing difference, not evidence of missing analysis now.

#### Updated assessment of the other variants

- **The architecture proposal improved substantially.** I now prefer its managed-heading total, existing observation-pane placement, pure producer, file-access/import checks and identical export. Its labelled artifact measure is the smallest useful specification adapter, but its newest-folder fallback and inferred skip reason are not defensible, and its changed-path binding does not restore committed assignments.
- **The analysis proposal improved substantially.** I accept its withdrawal of broad task enumeration, separate progress frame, default-off switch, mixed number/string total and reduced export. Its correction of the “14 of 35” count is important: unfinished work is not evidence of plan drift; the replacement census is still UNVERIFIED by me and is not needed to justify integrity checks.
- **The remaining disagreement is about certainty, not storage.** Both opponents now combine V3's observation time, content identity, package collection and coverage with derivation during the sweep. I agree on that core, but would not label active membership, inferred skips or malformed-ledger agreement exact before their specific evidence supports it; no 100% bar authorizes archive, commit, terminal closure or merge.

#### New evidence

1. **The archive gate does not independently enforce the orphan-completion rule.** In /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:366-385 a start clears previous verdicts, but a compliant completion can populate the latest-verdict map without a start; :386-389 checks that map for completion, not the existence of a preceding start. By contrast, /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:576-585 explicitly rejects that orphan from its completed set. This is a source-level difference, not an executed exploit or test result. Require the new producer to match the latter on orphan completions; parity fixtures must record this known difference instead of demanding identical success from both helpers.
2. **The supposed independent parsers already share their grammar.** /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:508-521 obtains every ledger pattern from the archive helper. This makes grammar comparison useful but not independent proof of semantic agreement; test task sets, first-start rules and completion outcomes separately, including the difference above.
3. **A downstream artifact cannot prove why an earlier artifact is absent.** /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:308-317 produces merged requirements after either full or partial convergence, while :337-345 defines a return contract that can also report failure or dry-run. Combined with skipped and all-failed enrichment at :188-205, this means a later file does not prove an earlier absent enrichment file was deliberately skipped rather than failed, removed or never saved. Count present declared artifacts as present; do not manufacture a `skipped` reason or call it a successful phase.
4. **The existing JSON worktree export does not contain changed paths or the package activity flag.** /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/report.py:1119-1141 exports path, branch and package identity/location/state, but neither of those local evidence fields. The ownership adapter must therefore consume the sweep's in-memory worktree facts before this reduction, not try to reconstruct ownership from its published package list; this supports the shared producer location without expanding the external contract with raw change lists.

#### Merged-spec resolutions

- **Active worktrees (C-001).** Require positive worktree-to-package or worktree-to-specification-run evidence, use local changed paths as a bounded evidence source and the strict issue locator only after a worktree-to-issue link is established, and represent unresolved assignment as unknown rather than inactive. Changed my mind: neither package presence nor clean status is sufficient, and the current-source binding's committed-work limitation must remain visible rather than be called a complete solution.
- **Several packages (C-002).** Keep per-worktree packages, sum distinct proven-owned task packages and show mixed stages where necessary; specification milestones never enter task sums. Changed my mind: a package array alone does not justify a single worktree stage or prove ownership.
- **Stage meaning (C-003).** Propose specification, task execution and review/closeout as the three product stages, retain watcher words only as display information, and use null when stage evidence is invalid or absent; nonempty all-complete task sets can enter stage 3 without implying finished delivery. Changed my mind: “no valid plan” cannot automatically imply stage 1, and an empty task set never implies stage 3; the product meaning still needs its recorded decision.
- **Completed tasks (C-005).** Count a task once only when its latest verdict is complete and its latest start precedes that verdict; accepted non-compliant completion requires the applicable recorded acceptance and remains labelled. No change to that rule, but I withdraw the claim that the archive helper independently verifies its orphan case; grammar and outcome comparisons need separate expected results.
- **Update and freshness (C-007).** Reuse task-end ledger evidence, derive on one sweep and display after one observer poll, with observation age and explicit stale/unavailable states; state the 300-second module cadence and unverified host timer, not a maximum delivery guarantee. Changed my mind: remove the document's 300-second stale policy and do not equate data freshness with engine health.
- **Storage (C-009).** Select derivation inside the existing sweep with no new task-end write, database or running service; use a narrowly bound brainstorm-artifact measure for first-delivery specification detail where supported, otherwise unknown. Changed my mind: defer the new specification record to an explicitly approved adapter, and do not declare the general sub-stage requirement complete without its supported scope being accepted.
- **Contract shape (C-011).** Use a versioned standalone document with producer, project identity, observation/publication times, content revision, coverage, project summary and worktrees containing packages, per-package stage/state/reason, task counts and separate specification measures; unknown is null plus a reason, and no percentage is stored. Changed my mind: retain the worktree-specific target rather than generic units, export the same document, and use camelCase only inside this independent object while preserving the existing snake_case sweep envelope.
- **Cadence and stale data (X-001).** Apply the observer's one configured stale threshold to the progress observation time, retain the existing default initially and correct the stale ten-minute cadence explanation; deployment must verify the host timer before any stronger freshness claim. Changed my mind: cadence is not a freshness limit, and observation timestamps do not provide a universal revision-order rule.
- **One package per worktree (A-005).** Reject the assumption, retain per-package facts and deduplicate project totals by logical package before resolving plan/source/fact disagreement. Changed my mind: different pins cannot bypass conflict exclusion by creating separate count keys.
- **Folder presence proves assignment (A-006).** Reject the assumption and newest-folder fallback; ambiguous, inherited or no-longer-locally-changed evidence yields partial assignment coverage until a durable binding is available. Changed my mind: the opponents' changed-path proposal is useful evidence but cannot silently classify committed ongoing work as inactive or make edits to archived packages active work.
- **The collector runs often enough (A-007).** Qualify the assumption with the host timer dependency at /home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/core/WORKER-CONTRACT.md:161-164, visible observation age and deployment verification. Changed my mind: no running service is added, but that does not prove the existing scheduled collector is running.
- **Header rows fit both layouts (A-009).** Reject the assumption; render shared progress inside the existing observation pane and the plain header with separate capacity calculations, preserve questions and session minimums, and reduce progress to zero when necessary without forcing a layout switch. Changed my mind: no new focus mode, no new framed pane, and no scrolling promise; hidden worktree count and complete export disclose the first-delivery limit.

#### Per-point verdicts, round 2

Confidence rates the evidence for the verdict, not approval to implement. Cosmetic choices have lower values than verified counting and publication rules. This table covers all 11 structural, 34 content and 17 contradiction points, followed by the 11 requested shared assumptions.

| point | superior approach (V1, V2, V3, MERGE or NEITHER; assumptions use ACCEPT, REJECT or QUALIFY) | confidence % | evidence in at most 2 sentences |
|---|---|---|---|
| Heading layout (S-001) | MERGE | 60 | Use V1/V2's title and numbered sections without losing V3's integrity rules. This is a navigation preference, not a correctness result. |
| Front matter (S-002) | V2 | 65 | Issue, creation date and draft status make the proposal's origin explicit; V3 omitted useful context. |
| Requirement traceability (S-003) | MERGE | 80 | Retain explicit requirement headings, source evidence and acceptance checks from V2/V3. Punctuation is secondary. |
| Location of integrity rules (S-004) | MERGE | 80 | Keep V3's bounded-input and count invariants in a producer-rules section, separate from the field list. Replace its false publication guarantees. |
| Citation style (S-005) | MERGE | 65 | Every citation needs a declared root and verified line span; this debate uses absolute paths as required. Path length does not establish evidence quality. |
| Evidence labels (S-006) | V2 | 85 | A single defined UNVERIFIED label is clearer than inconsistent qualifications. A narrow search still cannot prove global absence. |
| Storage table references (S-007) | MERGE | 65 | Name each option and point the recommendation to it unambiguously. Disclose the separate specification-writer decision. |
| Screen examples (S-008) | V2 | 75 | Width-specific examples expose truncation and unknown states; update their stages and placement before using them as expected screens. |
| Test organization (S-009) | MERGE | 85 | Combine V2's named fixtures, V1's file/import checks and V3's malformed-input/failure cases. Response 10 supplies the missing producer and sweep test placement. |
| Decision lists (S-010) | MERGE | 75 | Use one list with clear alternatives and no invented answers. Include ownership, supported specification route and scheduling dependencies. |
| Risk organization (S-011) | V2 | 70 | Numbered risks are easier to follow, but V2's withdrawn mismatch-as-drift interpretation must not survive. |
| Active worktree definition (C-001) | NEITHER | 90 | All original definitions confuse folder presence with assignment; changed-path evidence still loses committed work. See response 5 and the active-worktree resolution. |
| Multiple packages (C-002) | V3 | 90 | V3 explicitly represents and sums several distinct task packages. Keep per-package stages and require assignment evidence first. |
| Three product stages (C-003) | MERGE | 80 | Use V3's separate lifecycle as the proposed default, with unknown and empty-input guards. The source note distinguishes watcher routing from this measure; no proposal is an owner answer. |
| Task denominator (C-004) | MERGE | 92 | The archive helper's heading pattern plus nonempty uniqueness check defines the supported managed set, as opened in response 7. Reject duplicate and unknown task identities rather than copy every informal-plan form. |
| Task numerator (C-005) | MERGE | 97 | V2's start-before-verdict rule and reopened/orphan fixtures combine with V3's strict full parse. New evidence disproves complete semantic agreement between both existing helpers. |
| Plan/source change guard (C-006) | V3 | 95 | The first start freezes both hashes, not merely the plan hash. Legal pre-start repinning must not be called execution corruption. |
| Update path (C-007) | MERGE | 95 | Derive from existing task-end evidence and promise one sweep plus one poll, conditional on collection running. Publication time is not task-completion time. |
| Stale policy location (C-008) | MERGE | 94 | Keep V3's observation time and the observer's single configured threshold; withdraw the document's second policy. See response 3. |
| Storage recommendation (C-009) | MERGE | 88 | Derive task facts inside the sweep and restrict first-delivery specification detail to a bound artifact measure. A new specification writer is separate approved scope, not free infrastructure. |
| Effort estimates (C-010) | V3 | 75 | Relative effort words do not imply measured hours. No implementation timing was established here. |
| Wire shape (C-011) | MERGE | 88 | Keep V3's envelope and nested packages, V1's evidence basis and unchanged export, and V2's computed percentage. A worktree target is compatible with different producers. |
| Unknown numbers (C-012) | V3 | 90 | Null plus state/reason avoids number/string arithmetic. State explicitly that this differs from the snapshot's UNKNOWN convention. |
| Compatibility (C-013) | MERGE | 92 | Validate producer output against its exact closed schema and consumers against known fields, with major-version rejection isolated to progress. Do not describe enum policy or null as copied snapshot rules. |
| Producer and parser location (C-014) | MERGE | 88 | Use the proposed pure contract module, bounded source adapters and grammar/outcome fixtures. Do not import mutation-capable archive behavior as the progress producer or demand false parity on orphan completions. |
| Ledger read bound (C-015) | V3 | 97 | Full bounded parse or unknown; never tail-derived counts. The existing probe answers only whether FINAL appears, as opened in response 7's supporting investigation. |
| Read/publication consistency (C-016) | MERGE | 96 | Keep the existing in-place locked publisher and V3's bounded stable input-set check. Neither guarantees a transaction across all source files or durability after every process kill. |
| Project deduplication (C-017) | V3 | 94 | Group by logical package first, compare revisions and facts, count equal copies once and exclude conflicting evidence. Different hashes cannot create independent totals for one package. |
| Open and blocked arithmetic (C-018) | V3 | 95 | Completed plus open equals total, and blocked is a subset of open. Untouched tasks belong in open, not outside the denominator. |
| Screen placement (C-019) | NEITHER | 96 | Original placements miss the framed path. Both paths need explicit integration, preferably inside the existing observation pane rather than another frame. |
| Display switch (C-020) | V1 | 93 | Follow the existing sweep-enabled surface and preserve disabled-mode output. The normal one-shot view passes the sweep display argument as true, opened at the observer command's line 272. |
| Interaction scope (C-021) | V1 | 80 | No new focus mode in the first delivery. Disclose hidden rows and retain all rows in export instead of promising terminal reachability that is not implemented. |
| Width layout (C-022) | MERGE | 88 | Use house edges 80/116/160, V2's concrete examples and explicit numeric/state text. Never let labels displace the fraction or reason. |
| Height budget (C-023) | MERGE | 90 | Budget separately for framed and plain paths after mandatory content; charge every progress line to the same budget. Two available progress rows mean project plus one worktree, not a second heading instead of detail. |
| Row order (C-024) | MERGE | 75 | Blocked first, then stage and stable identity is a useful compromise. Avoid ratio sorting, and use identity rather than cleaned display text for ties. |
| Unknown/zero/stale display (C-025) | MERGE | 93 | Use explicit reason words and stale last-good values. An empty managed input is unmeasurable, not automatic 0/0 completion. |
| Snapshot export (C-026) | V1 | 92 | Export the same versioned progress document, not a second reduced contract. The closed snapshot root needs an explicit optional field. |
| Sweep reader work (C-027) | V3 | 97 | The reader currently constructs only named fields; extra-key tolerance is not retention. Add explicit progress validation and view/export wiring. |
| Compact project measures (C-028) | V3 | 88 | Active with uncertainty, Open, Blocked and Known disclose the useful facts without pretending to measure productivity. Show observation age separately; omit velocity and finish-time guesses. |
| Specification sub-stages (C-029) | MERGE | 88 | Accept a bound brainstorm artifact measure, not generic phase success. Reject inferred skip reasons and defer the new writer unless its scope is approved. |
| Legacy formats (C-030) | MERGE | 90 | First support validated managed task sets; other formats remain visibly unsupported or unknown. Do not rewrite legacy evidence to make the bar fit. |
| Data independence checks (C-031) | MERGE | 90 | V1's file-access/import tests and V3's session-free fixture test complementary boundaries. A word grep alone cannot prove independence. |
| Owner decisions (C-032) | MERGE | 86 | One list covers storage/services, item units, stages, scheduling, ownership and supported specification/plan formats. Do not treat an agent-written triage note as approval. |
| Database evidence (C-033) | V3 | 90 | Avoiding duplicated state and a new operating dependency justifies the local recommendation. Repository-wide database-client absence is UNVERIFIED here and unnecessary to that argument. |
| Test coverage (C-034) | MERGE | 94 | Combine grammar, orphan/reopen, coverage, publication failure, bounds and both-layout fixtures. Record the archive-helper semantic difference instead of hiding it with a parity assertion. |
| Cadence versus staleness (X-001) | MERGE | 96 | The module says 300 seconds; scheduling and collection make a 300-second stale guarantee false. Reuse configured age policy and verify deployment. |
| Watcher versus product stages (X-002) | MERGE | 85 | Separate the watcher word from V3's proposed lifecycle index. Unknown evidence cannot select a stage automatically. |
| Reopened and orphan completions (X-003) | MERGE | 98 | V2/V3 match the report helper's explicit preceding-start check. The archive helper clears reopened completion but does not independently reject every orphan. |
| Extra specification write (X-004) | MERGE | 94 | V3 proposes a real new writer, whereas tasks need no duplicate counter. Defer it and name the selected skills, mirrors and retry tests if later approved. |
| Artifact measure versus phase count (X-005) | MERGE | 92 | Present files can measure declared artifact presence, not every phase or successful outcome. New evidence rules out inferring deliberate skip from a downstream artifact. |
| Same package in several worktrees (X-006) | V3 | 95 | Equal evidence counts once; divergent revisions/facts are excluded with partial coverage. Assignment and deduplication are separate checks. |
| All-complete package before archive (X-007) | MERGE | 95 | Keep proven-owned unarchived packages visible through review/closeout, including those with FINAL. The managed rules require fresh review and do not equate marker presence with archived delivery. |
| Legal pre-start repin (X-008) | V3 | 97 | First start is the immutability boundary for both plan and source. A read-only progress collector never appends a pin itself. |
| Sweep file replacement (X-009) | V2 | 98 | The existing publisher deliberately rewrites the same file under lock. V3 withdraws replacement and unconditional kill durability. |
| House UNKNOWN convention (X-010) | V2 | 98 | The snapshot explicitly says UNKNOWN is a string. The new contract may choose null, but cannot attribute it to that text. |
| Retaining progress in the reader (X-011) | V3 | 98 | The current named-field reduction returns no progress field. Explicit parser, view and export work is required. |
| New keyboard focus (X-012) | V1 | 82 | Remove V3's first-delivery focus expansion. Hidden-count text and full export are an honest bounded alternative, not equivalent terminal scrolling. |
| Oversized ledger semantics (X-013) | V3 | 97 | Over the full-read bound, task counts are unknown with a reason. A tail containing FINAL is not a task history. |
| Conflicting row counts (X-014) | NEITHER | 96 | Replace V2's four-versus-five conflict with one capacity-based row allocation. Overflow text must fit inside that allocation. |
| V3's unreachable list (X-015) | NEITHER | 97 | Withdraw the scrolling promise and allocate detail only when a row fits. Never claim a focusable list while showing only a project row. |
| V3's empty-plan stage (X-016) | NEITHER | 98 | Nonempty unique managed task headings are required. Empty input gets unknown stage/counts rather than vacuous stage 3. |
| Invisible default (X-017) | V1 | 94 | Use the existing sweep display gate rather than a new default-off feature. Keep a disabled-surface regression check. |
| Every package folder is a plan (A-002) | REJECT | 96 | Managed identity, successful/partial contract, source and supported task set must be validated. Folder enumeration is not that validation. |
| Every pin mismatch is an illegal edit (A-004) | REJECT | 98 | Pre-start repinning is legal; both hashes freeze at first start. Before then, a current valid plan can show zero completed without the collector repairing its pin. |
| One package per worktree (A-005) | REJECT | 95 | Keep nested packages and mixed-stage summaries. One progress row is a display choice, not a uniqueness guarantee. |
| Folder presence proves assignment (A-006) | REJECT | 97 | Neither inherited folders nor changed-path absence proves who owns ongoing work. Unresolved assignment stays explicit, and archived-package edits do not activate task work. |
| Sweep scheduling is sufficient (A-007) | QUALIFY | 97 | The host timer is not installed by the application and was not checked here. Promise collection-to-display behavior, not an unverified wall-clock bound. |
| Added reads fit the sweep budget (A-008) | QUALIFY | 92 | Read only bound candidates with byte/time limits and partial coverage on exhaustion. No scale or runtime measurement was performed. |
| Header arithmetic covers all layouts (A-009) | REJECT | 98 | The framed path reconstructs its own panes and can reject insufficient session capacity. Integrate and test progress separately on both paths. |
| A new JSON key is sufficient (A-010) | QUALIFY | 98 | The nested document is viable only with explicit reader, view, exporter and closed-schema changes. Keep progress failure isolated from otherwise valid session data. |
| One universal specification process (A-014) | QUALIFY | 94 | Bind one run and its declared artifact set; other routes remain unknown until supported. Later artifacts do not prove missing earlier steps were skipped successfully. |
| Embedded JSON is discoverable and trusted (A-015) | QUALIFY | 92 | Other dashboards must configure the local sweep source, check project identity, follow reader locking and extract the standalone object. Schema independence alone supplies none of those operations. |
| File-derived text is terminal-safe (A-016) | REJECT | 98 | Clean display strings before width calculation and rendering with the existing sanitizer. Preserve canonical identity separately so cleaning cannot merge records. |

Not checked: live screen behavior, process-kill recovery, deployment scheduling, package censuses, database-client absence or performance. The unresolved risk is exact committed-work assignment; the merged specification must retain unknown coverage rather than manufacture a complete active-worktree count.

## Round 2.5: Invariant Probe

Full table in `invariant-probe.md` (25 findings: 11 ADDRESSED, 14 UNADDRESSED = 3 HIGH, 7 MEDIUM, 4 LOW). Convergence is blocked by the invariant gate while the 3 HIGH items (INV-001, INV-002, INV-003) are open; at depth standard there is no Round 3, so they are resolved in the refactor plan and re-checked after the merge.

## Scoring Matrix

Winner is the choice named by at least two of the three advocates in Round 2; confidence is the mean confidence of the advocates who agree (capped at 99); MERGE means the merged specification takes parts of several variants, NEITHER means no variant's approach is kept; ACCEPT, REJECT and QUALIFY are the stance on a shared assumption.

| Diff Point | Level | Winner | Agreement | Confidence | Evidence Summary |
|---|---|---|---|---|---|
| A-002 | L3 | REJECT | unanimous | 90% | Managed identity, successful/partial contract, source and supported task set must be validated. Folder enumeration is not that validation. |
| A-004 | L3 | REJECT | unanimous | 94% | Pre-start repinning is legal; both hashes freeze at first start. Before then, a current valid plan can show zero completed without the collector repairing its pin. |
| A-005 | L3 | REJECT | unanimous | 88% | Keep nested packages and mixed-stage summaries. One progress row is a display choice, not a uniqueness guarantee. |
| A-006 | L3 | REJECT | unanimous | 92% | Neither inherited folders nor changed-path absence proves who owns ongoing work. Unresolved assignment stays explicit, and archived-package edits do not activate task work. |
| A-007 | L3 | QUALIFY | unanimous | 86% | The host timer is not installed by the application and was not checked here. Promise collection-to-display behavior, not an unverified wall-clock bound. |
| A-008 | L3 | QUALIFY | unanimous | 76% | Read only bound candidates with byte/time limits and partial coverage on exhaustion. No scale or runtime measurement was performed. |
| A-009 | L2 | REJECT | unanimous | 94% | The framed path reconstructs its own panes and can reject insufficient session capacity. Integrate and test progress separately on both paths. |
| A-010 | L2 | REJECT | majority | 90% | `SweepRead` needs a `progress` field. |
| A-014 | L3 | QUALIFY | unanimous | 81% | Bind one run and its declared artifact set; other routes remain unknown until supported. Later artifacts do not prove missing earlier steps were skipped successfully. |
| A-015 | L2 | QUALIFY | unanimous | 77% | Other dashboards must configure the local sweep source, check project identity, follow reader locking and extract the standalone object. Schema independence alone supplies none of those operations. |
| A-016 | L1 | REJECT | majority | 89% | Clean display strings before width calculation and rendering with the existing sanitizer. Preserve canonical identity separately so cleaning cannot merge records. |
| C-001 | L3 | MERGE | majority | 78% | `changed_paths` binding (V1 R2; `probes.py:103-109,1315-1319`); the three original rules all fail on tracked `.dev/tasks`. |
| C-002 | L3 | V3 | unanimous | 87% | V3 explicitly represents and sums several distinct task packages. Keep per-package stages and require assignment evidence first. |
| C-003 | L3 | MERGE | majority | 72% | Use V3's separate lifecycle as the proposed default, with unknown and empty-input guards. The source note distinguishes watcher routing from this measure; no proposal is an owner answer. |
| C-004 | L3 | MERGE | unanimous | 81% | The archive helper's heading pattern plus nonempty uniqueness check defines the supported managed set, as opened in response 7. Reject duplicate and unknown task identities rather than copy every informal-plan form. |
| C-005 | L3 | V2 | majority | 92% | `unattended_report.py:576-585`; `archive_workspace.py:366-368` agrees. |
| C-006 | L3 | V3 | unanimous | 92% | The first start freezes both hashes, not merely the plan hash. Legal pre-start repinning must not be called execution corruption. |
| C-007 | L3 | V3 | majority | 80% | Promise one sweep plus one poll; the cadence is 300 s (`module.py:410`) and needs a host cron. |
| C-008 | L3 | MERGE | unanimous | 80% | Keep V3's observation time and the observer's single configured threshold; withdraw the document's second policy. See response 3. |
| C-009 | L2 | MERGE | unanimous | 83% | Derive task facts inside the sweep and restrict first-delivery specification detail to a bound artifact measure. A new specification writer is separate approved scope, not free infrastructure. |
| C-010 | L1 | V3 | unanimous | 62% | Relative effort words do not imply measured hours. No implementation timing was established here. |
| C-011 | L2 | MERGE | unanimous | 79% | Keep V3's envelope and nested packages, V1's evidence basis and unchanged export, and V2's computed percentage. A worktree target is compatible with different producers. |
| C-012 | L2 | V3 | majority | 80% | Null plus state/reason avoids number/string arithmetic. State explicitly that this differs from the snapshot's UNKNOWN convention. |
| C-013 | L3 | MERGE | unanimous | 77% | Validate producer output against its exact closed schema and consumers against known fields, with major-version rejection isolated to progress. Do not describe enum policy or null as copied snapshot rules. |
| C-014 | L2 | MERGE | unanimous | 83% | Use the proposed pure contract module, bounded source adapters and grammar/outcome fixtures. Do not import mutation-capable archive behavior as the progress producer or demand false parity on orphan completions. |
| C-015 | L3 | V3 | unanimous | 89% | Full bounded parse or unknown; never tail-derived counts. The existing probe answers only whether FINAL appears, as opened in response 7's supporting investigation. |
| C-016 | L3 | MERGE | unanimous | 85% | Keep the existing in-place locked publisher and V3's bounded stable input-set check. Neither guarantees a transaction across all source files or durability after every process kill. |
| C-017 | L3 | V3 | unanimous | 85% | Group by logical package first, compare revisions and facts, count equal copies once and exclude conflicting evidence. Different hashes cannot create independent totals for one package. |
| C-018 | L3 | V3 | unanimous | 83% | Completed plus open equals total, and blocked is a subset of open. Untouched tasks belong in open, not outside the denominator. |
| C-019 | L2 | NEITHER | unanimous | 90% | Original placements miss the framed path. Both paths need explicit integration, preferably inside the existing observation pane rather than another frame. |
| C-020 | L2 | V1 | unanimous | 88% | Follow the existing sweep-enabled surface and preserve disabled-mode output. The normal one-shot view passes the sweep display argument as true, opened at the observer command's line 272. |
| C-021 | L2 | V1 | unanimous | 67% | No new focus mode in the first delivery. Disclose hidden rows and retain all rows in export instead of promising terminal reachability that is not implemented. |
| C-022 | L1 | V1 | majority | 60% | The 116 and 160 boundaries match `terminal.py:23-24`. |
| C-023 | L3 | MERGE | unanimous | 73% | Budget separately for framed and plain paths after mandatory content; charge every progress line to the same budget. Two available progress rows mean project plus one worktree, not a second heading instead of detail. |
| C-024 | L2 | MERGE | unanimous | 63% | Blocked first, then stage and stable identity is a useful compromise. Avoid ratio sorting, and use identity rather than cleaned display text for ties. |
| C-025 | L1 | MERGE | unanimous | 74% | Use explicit reason words and stale last-good values. An empty managed input is unmeasurable, not automatic 0/0 completion. |
| C-026 | L2 | V1 | unanimous | 71% | Export the same versioned progress document, not a second reduced contract. The closed snapshot root needs an explicit optional field. |
| C-027 | L2 | V3 | unanimous | 92% | The reader currently constructs only named fields; extra-key tolerance is not retention. Add explicit progress validation and view/export wiring. |
| C-028 | L2 | MERGE | majority | 65% | Active (with `+?`), done/total, Open, Blocked, Known, last change; retries only on worktree rows. |
| C-029 | L3 | MERGE | unanimous | 76% | Accept a bound brainstorm artifact measure, not generic phase success. Reject inferred skip reasons and defer the new writer unless its scope is approved. |
| C-030 | L3 | MERGE | majority | 78% | First support validated managed task sets; other formats remain visibly unsupported or unknown. Do not rewrite legacy evidence to make the bar fit. |
| C-031 | L2 | MERGE | unanimous | 80% | V1's file-access/import tests and V3's session-free fixture test complementary boundaries. A word grep alone cannot prove independence. |
| C-032 | L2 | MERGE | unanimous | 79% | One list covers storage/services, item units, stages, scheduling, ownership and supported specification/plan formats. Do not treat an agent-written triage note as approval. |
| C-033 | L2 | V2 | majority | 68% | A recorded search with 0 hits. |
| C-034 | L2 | MERGE | unanimous | 85% | Combine grammar, orphan/reopen, coverage, publication failure, bounds and both-layout fixtures. Record the archive-helper semantic difference instead of hiding it with a parity assertion. |
| S-001 | L1 | MERGE | unanimous | 55% | Use V1/V2's title and numbered sections without losing V3's integrity rules. This is a navigation preference, not a correctness result. |
| S-002 | L1 | V2 | unanimous | 62% | Issue, creation date and draft status make the proposal's origin explicit; V3 omitted useful context. |
| S-003 | L2 | V2 | majority | 65% | A `Source:` line per REQ makes traceability checkable. |
| S-004 | L3 | MERGE | unanimous | 77% | Keep V3's bounded-input and count invariants in a producer-rules section, separate from the field list. Replace its false publication guarantees. |
| S-005 | L1 | MERGE | majority | 58% | Every citation needs a declared root and verified line span; this debate uses absolute paths as required. Path length does not establish evidence quality. |
| S-006 | L1 | V2 | unanimous | 77% | A single defined UNVERIFIED label is clearer than inconsistent qualifications. A narrow search still cannot prove global absence. |
| S-007 | L2 | MERGE | majority | 60% | Name each option and point the recommendation to it unambiguously. Disclose the separate specification-writer decision. |
| S-008 | L1 | V2 | unanimous | 68% | Width-specific examples expose truncation and unknown states; update their stages and placement before using them as expected screens. |
| S-009 | L2 | MERGE | unanimous | 80% | Combine V2's named fixtures, V1's file/import checks and V3's malformed-input/failure cases. Response 10 supplies the missing producer and sweep test placement. |
| S-010 | L2 | MERGE | unanimous | 70% | Use one list with clear alternatives and no invented answers. Include ownership, supported specification route and scheduling dependencies. |
| S-011 | L1 | V2 | unanimous | 65% | Numbered risks are easier to follow, but V2's withdrawn mismatch-as-drift interpretation must not survive. |
| X-001 | L3 | MERGE | unanimous | 89% | The module says 300 seconds; scheduling and collection make a 300-second stale guarantee false. Reuse configured age policy and verify deployment. |
| X-002 | L3 | V3 | majority | 60% | Watcher words are not the index; owner decision. |
| X-003 | L3 | V2 | majority | 92% | `unattended_report.py:576-585`. |
| X-004 | L2 | V2 | majority | 85% | No new write in v1. |
| X-005 | L3 | MERGE | unanimous | 74% | Present files can measure declared artifact presence, not every phase or successful outcome. New evidence rules out inferring deliberate skip from a downstream artifact. |
| X-006 | L3 | V3 | unanimous | 85% | Equal evidence counts once; divergent revisions/facts are excluded with partial coverage. Assignment and deduplication are separate checks. |
| X-007 | L3 | V2 | majority | 70% | A package with `FINAL:` awaiting archive is shown as stage 3, `awaiting-final`. |
| X-008 | L3 | V3 | unanimous | 92% | First start is the immutability boundary for both plan and source. A read-only progress collector never appends a pin itself. |
| X-009 | L3 | V2 | unanimous | 93% | The existing publisher deliberately rewrites the same file under lock. V3 withdraws replacement and unconditional kill durability. |
| X-010 | L2 | MERGE | majority | 65% | Null plus a state word, declared; V1's "copied" claim was false. |
| X-011 | L2 | V3 | unanimous | 93% | The current named-field reduction returns no progress field. Explicit parser, view and export work is required. |
| X-012 | L2 | V1 | unanimous | 71% | Remove V3's first-delivery focus expansion. Hidden-count text and full export are an honest bounded alternative, not equivalent terminal scrolling. |
| X-013 | L3 | V3 | unanimous | 89% | Over the full-read bound, task counts are unknown with a reason. A tail containing FINAL is not a task history. |
| X-014 | L3 | NEITHER | majority | 93% | Replace V2's four-versus-five conflict with one capacity-based row allocation. Overflow text must fit inside that allocation. |
| X-015 | L3 | V1 | majority | 60% | `+k more` makes no scrolling promise. |
| X-016 | L3 | MERGE | majority | 70% | A headingless or empty plan cannot be archived (`archive_workspace.py:337`), so it is unknown, not stage 3. |
| X-017 | L2 | V1 | unanimous | 88% | Use the existing sweep display gate rather than a new default-off feature. Keep a disabled-surface regression check. |

## Convergence Assessment

- Points resolved: 73 of 73
- Alignment: 100.0%
- Threshold: 75%
- Status: BLOCKED_BY_INVARIANTS (agreement and taxonomy gates pass; 3 HIGH UNADDRESSED invariants open until the refactor plan resolves them)
- Taxonomy coverage: L1 10 points, L2 27 points, L3 36 points; every level had all of its points answered by all three advocates
- Unresolved points: none by vote; open owner decisions are listed in the refactor plan
- Generated: 2026-12-22T21:17:03Z

