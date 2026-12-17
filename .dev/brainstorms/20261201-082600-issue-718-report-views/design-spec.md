---
issue: 718
type: component
format: spec
source: .dev/brainstorms/20261201-082600-issue-718-report-views/merged-requirements.md
created: 2026-12-01
status: draft design, nothing built, issue held by the owner (2026-11-22)
---

# Issue 718 report views: component design (draft)

Grounding: index_state: fresh (`codegraph_status`, checked_at 2026-12-01T09:04:06Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-718); codegraph tools used: `codegraph_status`, `codegraph_files`, `codegraph_node` (symbolsOnly), `codegraph_callers`, `codegraph_search`. Every `file:line` below was re-read with Read; graph rows only located code. Markdown files are not indexed, so the plan and technical reference were read directly.

## 1. Purpose and status

This designs the components that the merged requirements for issue 718 (`merged-requirements.md`, convergence 0.79, adversarial status partial) would need if the owner un-parks the report tool. It is a design only. It builds nothing, restores nothing, and does not answer any question that belongs to the owner. Everything marked UNVERIFIED waits for a fact that does not exist in this checkout: the issue-716 C14 record, the restore of the report skill, or plan stages S5, S12 and S15c.

Covered: D2 display (R-D2-1 to R-D2-13), the reading side of D1 (R-D1-2 to R-D1-8) and the test plan (AT-D1-1 to AT-D2-10). Not designed: the restored report skill itself (D1 lives there; only its contract is given), D3 and D4 (not pursued; the requirements record only invariants).

## 2. What already exists and is reused

| Existing piece | Where | Why it matters to this design |
|---|---|---|
| `sanitize(text, mode)` | `src/superclaude/cli/observe/sanitize.py:27` (None gives "", non-text goes through `str()`, lines 35-40) | The only text cleaner; it removes escapes and control characters and says markup safety and targets are not its job (lines 1-6) |
| `clip(text, width, policy)` | `src/superclaude/cli/observe/terminal.py:170` | The single column-cut helper; it is not the owner's content cap (R-D2-5) |
| `Row`, `_FIELDS`, `_BLOCK_FIELDS`, `_value` | `src/superclaude/cli/observe/parse.py:58-93, 110, 301` | The pattern for turning untrusted source values into cleaned text: one table of fields, one rule for which fields may keep newlines |
| `RowView`, `QuestionsPanel`, `DeskView`, `View` | `src/superclaude/cli/observe/view.py:179, 268, 254, 335` | Display-ready frozen dataclasses; the entry display follows the same shape |
| `build_view(result, session, clock)` | `src/superclaude/cli/observe/view.py:968` (docstring: "Pure") | Content decisions live here; it must stay pure, so entries are read before it, not inside it |
| `CycleResult` with optional source fields whose defaults mean "off" | `src/superclaude/cli/observe/collector.py:37-68` (the `question_*` fields) | The pattern for adding a new optional source without changing existing callers |
| `Deps` (injectable runner, clock, state directory) | `src/superclaude/cli/observe/commands.py:132-147` | The pattern for replacing outside effects in tests |
| Exact join by `dispatch_id` | `src/superclaude/cli/observe/view.py:898-902` (docstring: "The join is exact") | A safety pattern to copy; it joins a different identifier than a report entry holds (R-D2-13) |
| The Orca CLI edge | `src/superclaude/cli/observe/adapter.py:1-7, 29-32, 135-170` | Runs only the `orca` binary with three allow-listed argv shapes; `superclaude ...` commands do not fit it |
| Observer registration | `src/superclaude/cli/main.py:596`; `observe_group` takes a `click.Context` (`commands.py:498`) | The observer runs inside the `superclaude` command tree |
| Closeout's writer probe | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037` | The only existing signal for "writer absent" |

Checked and absent: no `orchestrator` command group is registered in `main.py` (lines 559-596 list eval, swarm, recommend, init-lite, reflect, issue-watch, issue-pipeline, sweep, review, observe), no `report-entry` outside closeout, no `orca://` under `src/`.

## 3. Component overview

```
 per-user entry folder (written only by report-entry, read-only here)
          |
          v
  [C1 EntrySource] ---- state: entries | zero entries | could not read | wrong root
          |
  [C2 WriterPresence] -- state: present | absent | unchecked(reason)
          |                                   (in-process lookup, section 6)
  [C3 LivenessLookup] -- per session id: SessionFact (provider chosen by C14, section 7)
          |
          v   all three arrive as optional fields of the cycle result
  [C4 EntryViewBuilder]  (view.py, pure)  ->  EntryView tuples + display mode
          |
          v
  [C5 EntryRenderer]     (render.py, layout only, uses clip)  ->  screen lines
          |
   [C6 export record]    (export.py, same cleaned text)

  Daily report (restored skill, outside the observer):
  [C7 DailyExclusion]  reads the same entries, same key, same states -> kept issues + incomplete flag
```

| Id | Component | Home (proposed, none created) | Reads | Writes |
|---|---|---|---|---|
| C1 | EntrySource | new `src/superclaude/cli/observe/entries.py` | entry files | nothing |
| C2 | WriterPresence | same new module | the command tree of the running `superclaude` | nothing |
| C3 | LivenessLookup | same new module (protocol), providers in `collector.py` or `entries.py` | rows the observer already read, or a saved sweep (S5) | nothing |
| C4 | EntryViewBuilder | `view.py`, called from `build_view` | C1, C2, C3 results | nothing |
| C5 | EntryRenderer | `render.py` | `EntryView` | the screen |
| C6 | Export of entries | `export.py` | `EntryView` | the existing export file |
| C7 | DailyExclusion | the restored report skill (location set by the restore PR) | entries, candidates | its own report only |

## 4. Interfaces and data contracts

All field names for the entry record are provisional until C14 lands (R-D2-1). The names below are the archived entry contract's (`techref` line 805) and are marked as expected only.

### 4.1 EntryRecord (read side, expected fields)

| Field | Type | Rule |
|---|---|---|
| key | text | repository-qualified issue identity; shape UNVERIFIED (three candidates in the evidence, R-D1-2) |
| url, title | text | shown through the sanitiser |
| human_assignee | text, list of text, or null | never inferred from `assignees` (R-D2-7); null or empty shows "no human assignee" |
| coordinator_session_id, worker_session_id | text or null | only `session_id` is stored in the record (FR-46); no liveness in the record |
| pr_url | text or null | used by D1 exclusion, not shown by D2 |
| recommend, suggested, how | text | never shown (`how` hidden until reviewed, R-D2-3) |

### 4.2 Results the cycle carries

| Name | Values | Source requirement |
|---|---|---|
| EntrySourceResult | state: `entries`, `zero_entries`, `could_not_read`, `wrong_root`, `not_checked`; `entries`: tuple of EntryRecord in sorted key order; `reason`: cleaned text | R-D1-4, R-D1-5 |
| WriterState | `present`, `absent`, `unchecked` with a cleaned reason | R-D2-8 |
| SessionFact | `state`: `live`, `not_live`, `unknown`; `reason`: text or none; `read`: `current`, `old`, `failed`, `none` | R-D2-6 |
| SessionDisplay | one of `id`, `no_live_session_reason`, `no_live_session_unrecorded`, `unknown` plus its text | R-D2-6 |
| EntryView | issue key, title, link text, assignee text, two SessionDisplay values, mode note | R-D2-3, R-D2-5, R-D2-7 |
| DisplayMode | `full`, `titles_and_links`, `state_line_only` | R-D2-8 |

Following the `question_*` pattern in `CycleResult`, the cycle result gets three optional fields (entry source, writer state, liveness facts) whose defaults mean "entries off". A cycle without them builds the same view as today.

### 4.3 Operations (contracts, not code)

| Operation | Input | Output | Properties |
|---|---|---|---|
| `read_entries(root)` | the per-user entry root | EntrySourceResult | read-only; never creates a folder; sorted by key; one bad file marks the result incomplete and does not stop the others (R-D1-5) |
| `check_writer()` | the running command tree | WriterState | no subprocess, no file read, never runs `report-entry --closed` (R-D2-8) |
| `liveness(session_id)` | an id | SessionFact | follows section 7 |
| `build_entry_views(entries, writer, liveness)` | the three results | tuple of EntryView and DisplayMode | pure: equal inputs give equal outputs (as `build_view`) |
| `render_entry_lines(views, mode, policy)` | views | lines | layout and column cut only |
| `exclude(candidates, entries)` | daily candidates, EntrySourceResult | kept candidates, dropped count, incomplete flag | drops the issue url, `pr_url` and each session id of every matching entry; writes no entry |

## 5. Behavior

### 5.1 Display mode (R-D2-8, R-D1-5, R-D1-8)

| Writer | Entry source | Display mode | What the screen says | Daily suppression |
|---|---|---|---|---|
| present | entries | full | assignee and two session displays per entry | on |
| present | zero entries | full | "no entries" (zero rows, not an error) | on (nothing to drop) |
| present | could not read | state line only | "could not read entries" | off for the unreadable part; valid entries still counted; result marked incomplete |
| present | wrong root | state line only | "wrong root" | off |
| absent | any | titles and links | titles and links; note that the writer is absent | off |
| unchecked | any | titles and links | "could not check the writer" | off |

The last column is the rule of R-D1-8: the daily report keeps every issue unless the full display is on, so a waiting owner decision is always visible in at least one place.

### 5.2 Session display (R-D2-6)

| Id in record | Liveness read | Fact | Reason | Shown |
|---|---|---|---|---|
| none | any | any | any | session availability unknown |
| yes | old, failed or none | any | any | session availability unknown |
| yes | current but partial (see section 7) | not found | any | session availability unknown |
| yes | current and complete | live | any | the session id (plain text until gate G6) |
| yes | current and complete | not live | given | no live session: <reason> |
| yes | current and complete | not live | none | no live session, reason not recorded |

The reason text comes from the source and is never made up. No row of this table produces an empty cell.

### 5.3 Text pipeline (R-D2-3, R-D2-4, R-D2-5, R-D2-7)

1. Take the value from the record; accept only fields on the owner-named allowlist.
2. Convert any non-text value to text one item at a time (a list shows each person), never as a program representation.
3. `sanitize(value, "line")`, or `"block"` for block fields.
4. Apply the owner's block cap (value unset, no default) when it exists.
5. Build `rich.text.Text` from the cleaned data; never from markup.
6. `clip` to the column in the renderer.

Steps 3 and 5 are the existing pattern; steps 2 and 4 are new. The exported record uses the output of step 3 or 4, so the screen and the export cannot disagree.

### 5.4 Links (R-D2-10, R-D2-13)

Session ids are plain text until gate G6 (a live check of the Orca link scheme) passes. After that, one function checks scheme and id shape before any id becomes a link; it is separate from the sanitiser. A target that fails the check stays plain text.

### 5.5 Daily exclusion (C7, R-D1-2 to R-D1-8)

For each entry that matches a candidate by repository-qualified key, drop the candidate's issue url, the entry's `pr_url` and each session id the entry names. Entries under `closed/` and `info/` match nothing. Read entries in sorted key order. When the entry source is `could_not_read`, keep what is unreadable, process the valid entries and set the incomplete flag; the report says it is incomplete. The exclusion never writes, moves or rewrites an entry (FR-48).

## 6. Decision: how writer presence is checked (R-D2-8)

| Option | Fit | Verdict |
|---|---|---|
| A. Run `superclaude orchestrator report-entry --help` through the observer's adapter | The adapter runs only the `orca` binary and only three argv shapes; argv[0] cannot be `superclaude` (`adapter.py:135-170`) | Rejected |
| B. Add a second subprocess edge for that one command | A new edge with its own allow-list, timeout and failure codes, run at every refresh | Not recommended |
| C. Look the command up in the running command tree: from the `click.Context` that `observe_group` already receives (`commands.py:498`), find the root group and ask whether an `orchestrator` group with a `report-entry` command is registered | No subprocess, no file read, same view of the world as closeout's probe (it asks the same installed `superclaude`); `main.py` registers commands at lines 559-596 and has no `orchestrator` group today, so the check returns "absent" today | **Recommended** |
| D. A marker file the writer leaves | A file proves a file, not a writer (R-D2-8; the archive's `move_to_closed` also writes entry files, techref lines 805-806) | Rejected |

Rules for option C: the lookup is computed at start-up and again on an explicit refresh, and is never kept across a refresh; any exception gives `unchecked` with a cleaned reason, never `absent`; a pass proves only that the command exists, so full display still needs `read_entries` to return `entries` or `zero_entries`. The check is passed in through `Deps` (the existing replacement point, `commands.py:132-147`), so tests can supply present, absent and failing versions (AT-D2-9). UNVERIFIED: the click calls used (`Context.find_root`, the group's registered commands) are standard click API but were not run in this repository.

## 7. Decision: where liveness comes from (R-D2-6, R-D2-13)

The record holds only a session id (FR-46), so liveness must come from a source. The design defines one interface, `liveness(session_id) -> SessionFact`, and two providers; C14 decides which one is valid by naming the id the record holds.

| Provider | Data | Join | Usable when | Caveat found in the code |
|---|---|---|---|---|
| P1 rows the observer already reads | the worker-list rows (`Row`, `parse.py:110`) | exact match on `dispatch_id`, as `view.py:898-902` | the record's session id is an Orca dispatch id (UNVERIFIED) | the read is bounded and can be partial: the screen already says "newest first; oldest rows not read; long-running active workers may be among them" (`view.py:115`, cycle state `PARTIAL` in `collector.py:44`). An id missing from a partial read is not absent. |
| P2 a saved sweep (stage S5) | sweep rows with `session_id` (FR-41, not built) | exact match | after S5 lands and the id is the sweep's transcript id (UNVERIFIED) | its missing, old and wrong-root states are separate states (FR-79) |

Design rules:

1. A fact is `not_live` only from a current and complete read that lists the session as absent or finished. P1 with state `PARTIAL`, `FAILED`, `STALE` or `NOT_POLLED` gives `unknown` for every id.
2. If C14 does not name the id namespace, every session shows "session availability unknown". That is the safe default.
3. Neither provider calls Orca for a single id. The observer stays read-only on the three existing argv shapes.

Rule 1 adds one condition to R-D2-6: "a current successful read" must also be complete. This is a gap in the merged requirement that the code review exposed (the worker read is capped); it is listed in section 11.

## 8. File and test plan (proposed; no file is created now)

| Change | File | Notes |
|---|---|---|
| new module | `src/superclaude/cli/observe/entries.py` | EntryRecord parsing, `read_entries`, `check_writer`, the `liveness` protocol |
| extend | `src/superclaude/cli/observe/collector.py` | optional entry-source fields on `CycleResult`, default "off" |
| extend | `src/superclaude/cli/observe/view.py` | `EntryView`, `build_entry_views`, one call in `build_view` |
| extend | `src/superclaude/cli/observe/render.py` | one render function |
| extend | `src/superclaude/cli/observe/export.py` | entries in the export from the cleaned text |
| extend | `src/superclaude/cli/observe/commands.py` | `Deps` gets the writer check |
| tests | `tests/observe/test_entries.py`, `test_entry_view.py` | fixtures in `tests/observe/` beside the existing ones; one shared fixture file with the writer's tests once C14 exists |

Nothing above is written before issue 716 C14 lands and the owner gives a go (Decision 2 of the merged requirements).

## 9. Traceability

| Requirement | Component | Test |
|---|---|---|
| R-D1-2, R-D1-4 | C7, C1 | AT-D1-1, AT-D1-3, AT-D1-4, AT-D1-5, AT-D1-8 |
| R-D1-5 | C1, C7 | AT-D1-2, AT-D1-7 |
| R-D1-8 | C4 (mode), C7 | AT-D1-6 |
| R-D2-2 | C1, C4 | AT-D2-6, AT-D2-8 |
| R-D2-3, R-D2-4, R-D2-5 | C4, C5 | AT-D2-3, AT-D2-4, AT-D2-5 |
| R-D2-6 | C3, C4 | AT-D2-1, AT-D2-2 |
| R-D2-7 | C4 | AT-D2-10 |
| R-D2-8 | C2, C4 | AT-D2-9 |
| R-D2-9 | C4, C5 | by structure (one builder, one render function) |
| R-D2-10, R-D2-13 | C3, C5 | AT-D2-7 (live, gated) |
| R-D2-12 | gates G3, G4, G5, G7, G9 | none (a trigger, not behavior) |

New tests this design adds (to be added to the merged requirements if the owner accepts them): a partial worker read gives "session availability unknown" for an id that is not listed; an entry-source test with a missing folder, an empty folder and an unreadable folder; the writer check supplied as present, absent and raising.

## 10. Build order if un-parked

Same order as the merged requirements, completed with this design: issue 719 (server safety), issue 716 C14 (record and id namespace), the restore decision (issue 720), stages S5, S12 and S15c, then C1 to C6 behind the owner's go; C7 is built inside the restored skill. Until S15c lands the display stays at titles and links (R-D2-12).

## 11. Open design points and facts this design could not settle

1. Which id the record's session id holds, and so which provider (P1 or P2) is valid. Decided by C14.
2. A completeness condition on the liveness read (section 7, rule 1) is new relative to R-D2-6; the merged requirements should say "current and complete".
3. The merged requirement R-D2-8 says the collector "runs only three fixed command shapes". True, but they are all `orca` commands; the design closes the open choice (option C) and the requirement text can be tightened to match.
4. The click lookup (option C) was not exercised here.
5. The key shape of a repository-qualified issue (R-D1-2) is still open.
6. The owner's inputs (field allowlist, block cap, meaning of "old") are not designed; the pipeline in 5.3 has a slot for each.
7. No independent review of this design was run. It was written by the same session that ran the brainstorm.

No owner decision is needed to keep the hold.
