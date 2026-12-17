# SPEC variant 1 (architect): observer follow-up for #706, owner decisions on items 1, 5, 7 and the read-only rule

Persona: architect. Priority: maintainability and room to extend. Sources: `seed-brief.md`, `enrichment/codebase-context.md`, and the four code files below, read on 2026-12-03. No `orca` command was run.

## 0. Verified facts this spec rests on

| ID | Fact | Status |
|---|---|---|
| E1 | Sweep JSON is version 1 (`JSON_SCHEMA_VERSION = 1`) | VERIFIED `sweep/models.py:20` |
| E2 | Each row in the JSON has `row_id`, `class`, `waiting_kind`, `rule`, `evidence`, `notes`, `policy`, `person_started` and `safe_to_close`. It has no worktree path, session id, issue or PR link, summary or steps | VERIFIED `sweep/report.py:838-857` |
| E3 | The `asks` key was added with the schema still at version 1 | VERIFIED `sweep/report.py:882`, `models.py:20` |
| E4 | The nine #409 dimensions are fields on `SessionRow`. A code comment says they are "report-only, never JSON keys" (decision OQ-11) | VERIFIED `sweep/models.py:227-248`, comment at `:238` |
| E5 | The JSON already has `safety_net` (`last_scan_at`, `limit_seconds`, `lapsed`) and `report_path` | VERIFIED `sweep/report.py:919-926` |
| E6 | The observer runs exactly three Orca command shapes: worker-list, skills list (the discovery probe) and the question check. It also blocks a set of forbidden commands that "only ever grows" | VERIFIED `observe/adapter.py:6,29-32,34-50` |
| E7 | The observer makes at most 5 calls per cycle | VERIFIED `observe/adapter.py:57` |
| E8 | The view already has a READ ONLY badge, a Decision Desk and `UNAVAILABLE_FACTS`, shown as "unavailable (no source)" | VERIFIED `observe/view.py:96,113,124,134` |
| E9 | Orca has a command or deep link that opens or focuses a session | UNVERIFIED. No allow-listed command exists (`adapter.py:29-32`). #409 lists deep links as unverified |
| E10 | Orca `worker-list --json` returns an issue link, PR link, branch or worktree path for each worker | UNVERIFIED. Not checked; no file read here shows it |
| E11 | `superclaude sweep run` writes its JSON to a stable file path that another process can read | UNVERIFIED. `report_path` exists, but the JSON file's location was not read |
| E12 | Sweep row `row_id` equals the Orca worker id the observer lists | UNVERIFIED. `SessionRow` has both `id` and `row_id` (`models.py:228,236`); how they relate was not read |

## 1. Decision: item 1, where the data comes from

**Recommended: (a) sweep JSON v1 plus new keys, read from the file the sweep writes. The observer never runs the sweep itself.**

- **Why.** One classifier yields one set of facts. The issue requires the dashboard to show "the same facts as the sweep", and only (a) or (b) can guarantee that. Option (a) follows E3, where a new key was added without breaking anything. Grouping the new keys under one namespace per row means items 2 to 4, and later dimensions, can be added without another version bump. The observer stays a thin view: it opens one local file and adds no git calls and no transcript reads.
- **Cost.** About 5 new keys per row in `to_json` (see FR-1 to FR-4), 1 file reader in the observer, a join on a stable id, and tests. Reverses OQ-11 (E4) for the dimensions.
- **Risk.** (1) The sweep file goes stale between runs. Mitigation: show its age (FR-7). (2) The join key may not match (E12). Mitigation: the sweep writes the key explicitly (FR-1). (3) An old v1 reader may reject unknown keys. Mitigation: V-3.
- **Unlocks.** Item 4 (named steps) from `phase` and the other dimensions. Item 2 (summary) from `class`, `evidence` and `rule`, without new prose. Item 3: the issue link from the branch name, once the sweep adds the branch (FR-3). The PR link stays BLOCKED: no source in the sweep has it, and E10 is unverified.
- **Rejected.** (b) v2 forces a migration on every v1 reader, including the ask relay that reads `project_key` (`report.py:903-908`), and buys nothing that (a) lacks. (c) Parsing the report ties the observer to report wording; any edit to a section silently breaks it. (d) A second collection duplicates the sweep's classification, and the two views then drift.

**Question to the owner.** "Should the observer get the extra facts (step, health, issue link and so on) from new fields added to the sweep's existing JSON file, which keeps version 1?"
- a: yes, add fields to the v1 JSON. The observer reads that file and shows how old it is (recommended).
- b: no, make a version 2 JSON. Every current reader must be updated first.
- c: no, have the observer read the sweep's text report. Cheap now, breaks whenever the report wording changes.
- d: no, the observer collects its own facts. Two copies of the rules that can disagree.

Follow-up question, only if (a) or (b): "Is it OK that the observer reads one local file written by the sweep, in addition to Orca? It still runs no git commands and reads no transcripts."
- yes: the "reads Orca only" rule becomes "reads Orca, plus the sweep's JSON file".
- no: items 2 to 4 stay blocked until the sweep's facts reach Orca by some other path.

## 2. Decision: item 5, opening a session

**Recommended: (b) say plainly that the view cannot open sessions, and show the worktree path as text the person can copy. Switch to (a) only after E9 is verified.**

- **Why.** E9 is unverified, and the constraints forbid inventing an Orca mechanism. A path the person can copy is a fact (the sweep's `worktrees[].path`, `report.py:860`). It needs no new Orca command, so the forbidden-command guard in `adapter.py` is not touched.
- **Cost.** One line in the inspector and one per-row key (FR-1). No new command shape.
- **Risk.** The person must switch windows by hand. That is low risk, since it is how things work today.
- **Unlocks.** Nothing new for items 2 to 4. Leaves room for (a) as one new allow-listed command once verified (FR-12).

**Question to the owner.** "Orca's way to open a session from outside is not verified. Until it is, should the view say it cannot open sessions and show the worktree path for you to copy?"
- yes: the view shows "cannot open sessions from here" plus the path (recommended).
- no, find out first: hold item 5 until someone checks the Orca command list by hand and records the result.

## 3. Decision: item 7, recommendation text and watcher state

**Recommended: (a) navigation only, plus (c) limited to the sweep's existing `safety_net` fields, shown under the label "last sweep scan" and not called "watcher".**

- **Why.** No source in the sweep produces recommendation text: the `/sc:sweep` skill "recommends nothing". Option (b) would mean writing a new generator inside the view. That is exactly how invented guidance appears, and it blurs the line #727 has to draw. The `safety_net` fields already exist in v1 (E5) and are facts. Any other watcher state (issue 717) has no verified source, so it is left out.
- **Cost.** About 3 rendered fields, no new keys.
- **Risk.** The owner may want "what to do next" on screen. The Decision Desk (`view.py:254-255`) already shows the evidence, which is the read-only part of that need.
- **Unlocks.** Nothing for items 2 to 4. Keeps item 2's summary factual and free of advice.

**Question to the owner.** "Should the view only help you find sessions, with no advice text, and show when the sweep last scanned and whether that scan is overdue?"
- a + c: navigation only, plus the last-scan time and an overdue flag (recommended).
- a + d: navigation only, no scan or watcher line.
- b: also show advice text. A new text generator must be specified and reviewed first.

## 4. Decision: the read-only rule

**Recommended: (a) keep the observer read-only. Prepare for two-way work only by keeping stable ids, not by adding code.**

- **Why.** #726 makes two-way the goal, but #727 gates every write path. A disabled button or an empty action interface is code with no tested owner, and whatever #727 decides could make it wrong. The ids that a later write path needs (`row_id`, `ask_id`, the run id, the worktree path) already exist or are added by FR-1. That is the only scaffolding worth having now.
- **Cost.** Zero.
- **Risk.** #727 may later need a refactor in the view layer. The view's split into pure functions keeps that cost small.
- **Unlocks.** Nothing is blocked by it.

**Question to the owner.** "Until the #727 evaluation is done, should the observer stay strictly read-only, with no buttons or hooks for future actions?"
- a: yes, read-only, with stable ids only (recommended).
- b: add an action layer now that does nothing. Code that #727 may throw away.

## 5. Requirements (these apply if the recommended options are accepted)

- **FR-1** Each sweep JSON row gains `session_id` (`SessionRow.id`) and `worktree_path`, or `null` when the row has none.
- **FR-2** Each row gains one object, `dimensions`, holding the nine #409 fields with their current string values. "unknown" stays "unknown". OQ-11's "never JSON keys" comment (`models.py:238`) is updated in the same change.
- **FR-3** Each row gains `branch` (string or `null`) and `links: {issue, pr}`. `issue` is set only when the branch matches the naming pattern `issue-<N>`. `pr` is always `null` until a verified source exists.
- **FR-4** `schema_version` stays 1. A test checks that every v1 key is still present, with the same type.
- **FR-5** The observer reads the sweep JSON from one path the user gives it. It never runs the sweep and never runs git.
- **FR-6** The observer joins sweep rows to Orca workers on `session_id` only. A worker with no sweep row shows every sweep fact as "unknown (no sweep row)". It never fills the gap with a guess.
- **FR-7** The view shows the sweep file's `observed_at` and its age. When the age is past `safety_net.limit_seconds`, the sweep facts are marked stale.
- **FR-8** Item 4: named steps come from `dimensions.phase` and `dimensions.lifecycle`. State colours map 1:1 from a fixed table. Under NO_COLOR, a text tag carries the same meaning.
- **FR-9** Item 2: the summary is built only from `class`, `rule`, `evidence` and `dimensions`. No free text is generated.
- **FR-10** Item 5: the inspector shows "cannot open sessions from here" and `worktree_path`.
- **FR-11** Item 7: the view shows `safety_net.last_scan_at` and `lapsed` under "last sweep scan". It shows no recommendation text.
- **FR-12** Adding an Orca command later means adding exactly one template next to `adapter.py:29-32`. `FORBIDDEN_PREFIXES` is never shrunk.

## 6. Constraints

- C-1 Read-only: there is no write, send or dispatch path, and the forbidden set only grows (`adapter.py:6`).
- C-2 A sweep fixture field is never presented as an Orca field. Every fact names its source (Orca or the sweep).
- C-3 Question text appears on screen only. It is never written to a record or snapshot.
- C-4 The view renders at 160, 116 and 80 columns, with NO_COLOR and ASCII.
- C-5 The cycle limits stay as they are: 15 s, at most 5 Orca calls (E7). Reading the sweep file is not an Orca call, but it must fit inside the 15 s budget.
- C-6 Every Orca-capability claim stays marked VERIFIED or UNVERIFIED until it is checked.

## 7. Still blocked after these decisions

- The PR link (FR-3 `pr`) is blocked until a PR source is verified: Orca (E10), or a sweep read of GitHub, which would need an owner ruling.
- Opening a session (item 5a) is blocked on E9.
- The join depends on E11 and E12. V-1 and V-2 check them.

## 8. Verification

- **V-1** Read the code where `sweep run` writes its JSON and record the path, and whether it is stable between runs (E11). If it is not stable, FR-5 needs a `--json-out` path, which is a sweep change.
- **V-2** Show, from code, how `SessionRow.id` relates to the Orca worker id that `worker-list` returns (E12). FR-6 must not ship before this.
- **V-3** Find every reader of the sweep JSON, starting with the ask relay, and confirm that each ignores unknown keys. A unit test feeds each reader a row that has the FR-1 to FR-3 keys.
- **V-4** A schema test fails if any v1 key is removed or changes type (FR-4).
- **V-5** A view test: a worker with no sweep row shows "unknown (no sweep row)" and no coloured step (FR-6).
- **V-6** A view test: a sweep file older than the limit shows the stale marker (FR-7).
- **V-7** Snapshot tests at 160, 116 and 80 columns, with NO_COLOR and ASCII, cover FR-8, FR-10 and FR-11.
- **V-8** A grep test finds no Orca template in `adapter.py` beyond the three at lines 29-32, and no recommendation strings in the view (FR-11, FR-12).
- **V-9** A person checks the Orca command list by hand for a focus or open command and records the result as VERIFIED or UNVERIFIED in the #409 unverified register (E9).
