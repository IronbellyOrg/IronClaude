# Round 1 opening statement: Variant 1 (opus, architect)

Code facts below were re-read on 2026-12-22 in this worktree; paths are under `src/superclaude/` unless stated. UNVERIFIED marks what I did not open.

## Position summary (1-3 sentences)
The merged spec should keep V1's skeleton: one pure producer library with a per-source adapter seam, a closed input allowlist enforced by tests, and the only v1 design that meets REQ-1099002's spec sub-stage count without a protocol change. Its counting rules, activity rule and screen placement are wrong in ways the code proves, and must be replaced by V2's done rule (`unattended_report.py:576-585`), a per-worktree ownership signal that tracked `.dev/tasks` folders cannot fake, and a view field drawn by both screen paths in `render.py`.

## Steelman (one H3 per opposing variant)

### V2 (sonnet, analyzer)
Strongest form: the safest spec is the one whose every number is provably right or visibly unknown. V2 ties the done rule to the executor's own code (`unattended_report.py:576-585`: a `complete` counts only when the latest start precedes the latest verdict), measured that 14 of 35 to-do ledgers disagree with a heading count (U-009), refused `PackageRecord.active` for the right reason (`probes.py:1315-1319` is "changed in git status"), and pins its re-implemented regexes to `ledger.md` by test (U-010) so the third copy of the grammar cannot drift. Shipping `substages: null` rather than a file-presence guess honours the issue's warning against guessed progress. What it gets right: the done rule, the measured disagreement, the grammar pin, the "percent never stored" invariant, T15 (no diff to the implement protocol), and naming the sweep-timer owner question (D5).
Critique: V2 does not meet REQ-1099002 in v1 (it says so, section 1), its de-duplication by `shared_package_ids` only fires for packages changed in `git status` in two worktrees (`classify.py:590-596`), its `show_progress` switch is off by default with nobody turning it on (X-017; `observe/commands.py:272` passes `True` only for `show_sweep`), it calls the observer reader tolerant when `parse_sweep` drops every field it does not name (`sweepfile.py:298-314`), and its generic `units[]{kind}` with an open `kind` string pushes branching into every consumer instead of into adapters.

### V3 (haiku, backend)
Strongest form: a progress feed that other dashboards trust needs data-integrity rules, not only shapes. V3 alone states read-pair consistency (U-019), strict parse with truncation as unknown (U-020), a content `revision` so identical facts give identical documents (U-018), `observedAt` separate from `generatedAt`, `coverage` and `omittedWorktrees` under a size budget measured against the real 2 MiB cap (`sweepfile.py:26`), the single-writer limit of the ledger (U-023), and the meaning limit that 100% grants no permission to archive or merge (U-025). Its `packages[]` level is the only shape that admits several live plans per worktree (A-005), and it is right that the observer reader must change (X-011, `sweepfile.py:268-314`) and that the existing probe cannot count tasks (`probes.py:810-822`). What it gets right: nearly every failure-mode rule, the nested package level, and the 300 s figure that matches `sweep/module.py:410`.
Critique: its recommended hybrid adds a new write to the spec skills while rejecting a per-task file for "expanding executor writes" (X-004), and lists no `plugins/` mirror risk; its atomic-replace-plus-lockfile publication contradicts the sweep's deliberate hard-link then in-place-under-flock design (`sweep/commands.py:299-351`, the docstring at 302-304 says a replace "would detach a viewer"); `maxAgeSeconds` 300 equal to the cadence shows `stale` on a healthy sweep (X-001); it names no module, path or test file (S-009, C-014); and two internal contradictions (X-015, X-016).

## Strengths claimed (numbered, each with evidence)
1. Only v1 design that meets REQ-1099002 in full with no protocol edit. The four counted files are the brainstorm protocol's own wave exit criteria (`skills/sc-brainstorm-protocol/SKILL.md:170,308,317,337`, confirmed by the diff analysis C-029). V2 ships `n/a`; V3 needs a new writer in the spec skills and their `plugins/` mirror. Counting files, not waves, sidesteps Wave 2B leaving none (X-005): V1 never claims 2B. The folder-match rule must change (Concession 6), but the source is sound.
2. Extension seam an architect can defend. The schema names no file, ledger record or Orca term; only adapters in `contracts/progress.py` know sources, through one dict `stage word -> (worktree path) -> measure | None` plus one task adapter (U-005). A database feed, a CI feed, or V3's `spec-progress.json` (if the owner later approves D4/V2-D4) plugs in as one function with no schema change. V2's open `kind` and V3's nested `spec` object put the same variation in the wire format instead.
3. Independence of REQ-1099006 enforced mechanically, not by grep for a word (U-004): a test wraps `open` and `os.scandir` and asserts every path is on the allowlist, an AST scan bans imports from the sweep report, the observer and skill folders, and the producer runs on a read-only copy. V2's T9 grep for `report` is weaker (a renamed import passes); V3 has no import test.
4. Read-time derivation verified on real data before being proposed (U-001): plan hash equals pin and heading count equals distinct complete ids in 3 of 3 packages; the diff analysis extended it to 134 of 134 done packages.
5. Layout worked out to the cell (U-003): 80-column sum 67 + 13 signals, a closed height formula, and explicit behaviour when the questions panel wins (`render.py:1318-1327` budget questions first, re-read). This is the only variant a tester can turn into golden screens without new decisions; V2 leaves head length UNVERIFIED and V3 sets bounds but no arithmetic.
6. Gating on the existing `show_sweep` switch keeps the release-1 surface byte for byte (`view.py:1329-1335`, re-read: off means "the recorded release-1 and link-off surface") while the shipped CLI turns it on (`observe/commands.py:272` passes `True`). So progress is visible by default and the goldens hold; V2's `show_progress` off by default fails REQ-1099001 (X-017).
7. One reader of package ledgers: the producer runs inside the sweep, which already has the inside-root check, stable read and budget (`probes.py:793-807,825-839`), so the observer keeps its "one local file" rule (`sweepfile.py:3`).
8. Spec sub-steps never count toward `project.tasks`, and `basis` names the evidence kind, so a consumer can tell artifact presence from ledger facts.

## Weaknesses identified in other variants (numbered, each with evidence)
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

## Concessions (weaknesses of your own variant)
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

## Shared assumptions (one line per A-point)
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

## Per-point verdicts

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
