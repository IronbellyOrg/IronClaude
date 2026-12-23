# Round 2 rebuttal: Variant 1 (opus, architect)

Paths are under `src/superclaude/` unless they start with `.dev/` or `docs/`. Every `file:line` below was opened in this round on 2026-12-22 unless marked "per diff analysis" or UNVERIFIED. I speak first in Round 2, so this answers the three Round 1 statements only.

## Responses to criticisms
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

## Updated assessment of the other variants
- **V2 (sonnet, analyzer).** In Round 1, V2 conceded its placement, its activity rule, its stage default, its cadence, its pin guard, its missing aggregation rule and the `int | "UNKNOWN"` union. It also took up three V1 positions: the `show_sweep` tie (X-017), the open and scandir allowlist plus AST import tests (C-031), and brainstorm artifact steps for the brainstorm route (A-014). That leaves one real dispute with me, the total rule (C-004), and N-1 below settles it in favour of headings for managed packages. V2's lasting contributions are the done rule with T4 and T5, the grammar pin, "a percent is never stored", the T15 empty-diff test, the owner questions D5 and D6, and a count I did not have: `stage.md` is present in 27 of 29 worktrees. That count is V2's own and I did not re-run it.
- **V3 (haiku, backend).** V3 withdrew atomic replace (concession 1) and the 300 s stale limit (concession 2), accepted that the spec writer is real scope (concession 3) and that a package folder does not prove ownership (concession 4), and fixed its own row and empty-plan contradictions (concession 6). It now prefers V1's producer location, V1's unchanged export, the existing text cleaner and the 116-column boundary (concession 8). Its stage model is a better default than mine (C-003). Its `packages[]`, `coverage`, `revision` and `observedAt` fields are the right additions to the contract. Two gaps lower my trust in its table:
  - It ends with two unfilled placeholders (`round1-v3-haiku-backend.md:112-113`), so V3 gave no verdict rows for any X- or A- point. Its positions on those points come only from its prose.
  - It gives 90-98 % confidence even to cosmetic rows (S-001: 92 %), so its confidence numbers do not separate strong claims from weak ones.
- **What changed in my view.** I now take V3's stage model as the default and V3's package level and coverage fields, and I keep V2's done rule. I no longer think any proposed placement works, mine included, and I now think ownership can be decided from data the sweep already collects (N-2, N-3).

## New evidence
- **N-1: the repository already has two parsers of the managed ledger, and they define the total.** `archive_workspace.py:68-70` defines the task-heading regex. `:336-338` requires the headings to be present and unique, `:344-352` holds the pin rule (append-only before the first start; the latest pin must equal the plan and source hashes), `:356-363` makes an unknown ledger id an error (V3's U-019), and `:366-368` lets a new start clear an earlier completion. `unattended_report.py:576-585` is the second parser. No module under `cli/` imports a skill script: Grep for `from superclaude.skills`, `import superclaude.skills` and `skills/sc-implement-protocol/scripts` under `src/superclaude/cli` found 0 hits. So the producer is a third copy, as V2 says (U-010), and its drift guard should be a parity test: the same fixture ledgers go through both scripts and through `contracts/progress.py`, and the task sets, done ids and pin verdicts must match.
- **N-2: an owner-approved issue-to-package binding already exists.** The tasklist locator (`skills/sc-issue-protocol/refs/claim.md:136`) defines the package of issue N as "the one package in the `to-do` folder ... whose `source.md` has a line starting `# Summary: #<N> ` within its first five lines". It skips failed contracts and refuses to choose when there are zero or several matches ("nothing picks a tasklist by name pattern, date or guess"). Coverage is low: only 4 of the 63 to-do `source.md` files in this checkout carry that line (Grep count). So the binding is needed but not enough on its own.
- **N-3: the sweep already sees each worktree's own files, untracked ones included.** Its status call uses `--porcelain=v1` and `--untracked-files=all` (`cli/sweep/probes.py:103-107`). `_package_active` checks that per-worktree list (`:1315-1319`), and `WorktreeState` carries `branch` (`:1310`). A fresh `.dev/issues/<N>/stage.md`, an uncommitted brainstorm folder (git status lists this run's folder `?? .dev/brainstorms/20261222-issue-1099-progress-bars-kpis/`) and a ledger being appended all appear in that worktree's `changed_paths` without any new read. In this checkout, `.dev/issues/*/stage.*` matches only `1099/stage.md`, although other issue folders such as `1002/result.md` are present. So stage files do not spread across worktrees the way tracked `.dev/tasks` folders do.
- **N-4: `stage.md` is short-lived.** Workers write it at the start of every stage (`skills/sc-issue-protocol/templates/launch-prompt.md:32`), and the coordinator renames it to `stage.done` after it advances (`docs/designs/issue-watcher-status-pipelines.md:198`). The reader must take `stage.md`, else `stage.done`. `cli/issue_pipeline/discover.py:280-328` already scans these files with lstat only, refuses symlinks and caps the scan at `MAX_NAMES = 500` (`:242`); reuse those guards rather than write a new scanner.
- **N-5: a separate PROGRESS frame would switch the whole screen to the other layout.** A frame costs two border rows (`FRAME_ROWS = 2`, `cli/observe/render.py:238`). `_framed_ledger` returns `None` when `capacity < min(MIN_LEDGER_ROWS, ...)` (`:1222-1224`), and the caller then falls back to the plain head (`:1427-1436`). V2's PROGRESS pane (V2 concession 1) would therefore turn the framed screen into the plain one on a short terminal as soon as a worktree becomes active. The OBSERVATION pane is already built from view fields (`:1205-1210`), so progress lines added there cost no border rows.
- **N-6: V1's widths already match the house boundaries.** `LINE_WIDTH = 116` and `FULL_WIDTH = 160` (`cli/observe/terminal.py:23-24`) are the classes V1 used, and V3 withdrew its 120 (concession 8).
- **N-7: A-008 costs little once ownership is bound.** Membership comes from the `changed_paths` that are already collected (N-3) and from one `source.md` head read per to-do package for issue lines (N-2). Plan and source hashing and the full ledger parse then run only for owned packages, a handful per worktree, not 105 packages times 29 worktrees. The 90 s budget figure is cited per the diff analysis.

## Merged-spec resolutions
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

## Per-point verdicts, round 2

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
