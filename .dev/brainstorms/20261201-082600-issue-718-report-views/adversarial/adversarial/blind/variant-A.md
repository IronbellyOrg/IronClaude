---
variant: 1
persona: architect
issue: 718
status: complete
created: 2026-12-01
---

# Issue 718 report views (D1 to D4): requirements specification, architect variant

## Scope and Status

This document specifies issue 718 (four report-view features from the closed design in issue 655 that the current plan does not cover) for a held issue. It does not un-park anything. It records, for each item, what would be built if the owner un-parks it, where the code would live, how it would be tested, what it depends on and what restarts it.

Status as of 2026-12-01, taken from the seed brief and the accuracy check:

| Item | Plain meaning | Owner status (2026-11-22) | Built |
|---|---|---|---|
| D1 | The daily report leaves out issues that already have a living-report entry | on hold with the parked report tool | no |
| D2 | Each report entry shows the human assignee and links to the coordinator and worker sessions, or "no live session" with a reason | on hold with the parked report tool | no |
| D3 | The owner picks where the report session and its state live | not pursued | no |
| D4 | The IronFlow copy of the report skill is kept in step | not pursued | no |

Verified facts this spec rests on:

- The report skill (`agent-work-report`) is not on the default branch; PR 700 removed it, and the only copy is the archive (accuracy-check.md:12, SPEC.md:758).
- `superclaude orchestrator report-entry` (the planned single writer of entry files) does not exist. Closeout probes for it and escalates `why=surface_absent` (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037-1039`; `refs/settle.md:99`). A search of `src/` for `report-entry` finds only closeout.
- No code under `src/` contains `orca://` (Grep over `src/`, 2026-12-01). The only `orca://session/<id>` mention seen is the techref's description of the archived `exclude.py` (techref:809).
- The observer already has a sanitizer that drops escape sequences and control, format and surrogate characters (`src/superclaude/cli/observe/sanitize.py:15-48`), and a renderer that builds `rich.text.Text` from data, never markup, with every cut through `terminal.clip` (`src/superclaude/cli/observe/render.py:1-10`).
- The plan places this work in stage S16 (observability glue), which depends on stages S5 and S12 and on the owner filling the FR-80 allowlist (SPEC.md:500).

Architectural stance of this variant: split each item into a contract layer (a data shape and display rules that can be written and fixture-tested without the archived skill) and a wiring layer (code that only makes sense once the skill or the single writer exists). Only contract layers may be specified as buildable today, and even those are not started without an owner go (Owner Decisions, decision 2).

## Requirements D1

D1 is gated in full. Nothing in it can run without the daily pipeline, and the daily pipeline exists only in the archive.

- R-D1-1. Status: on hold. No D1 code is written while the report tool is parked.
- R-D1-2. If the skill is restored, the exclusion rule is: an issue is left out of the daily candidate list when a live entry file exists for it in the living report's `orchestrated/` folder. Entries under `closed/` and `info/` exclude nothing. This matches the archived `exclude.py` as described in techref:809; the archived code itself was not read (UNVERIFIED against source).
- R-D1-3. The exclusion reads entry files only. It never writes, moves or rewrites an entry (FR-48 makes `report-entry` the only writer, SPEC.md:259).
- R-D1-4. The exclusion is idempotent: a rerun over the same inputs gives the same candidate list (techref:809 says the archived version keeps unreduced copies for this).
- R-D1-5. When the entry folder is missing or unreadable, D1 shows "could not read entries" and excludes nothing, rather than silently treating the folder as empty. This follows the three-state rule the plan sets for the observer (empty, zero rows, could not read; FR-44, SPEC.md:255).
- R-D1-6. D1 must not be built if the owner instead adopts the plan's "daily report phased out for the living report" direction (techref:823, owner ruling 1, whose author is UNVERIFIED). In that case D1 is moot and is recorded as superseded, not built.
- R-D1-7. Restart trigger: the owner approves the restore in issue 720 (restore plan for the report skill) AND issue 719 (page-server safety) is resolved AND the owner confirms the daily run continues (decision 3).

## Requirements D2

D2 has a contract layer that can be specified today and a wiring layer that is gated.

Placement: this variant puts the D2 display in the observer (`src/superclaude/cli/observe/`), not in the restored report skill. Reasons: the observer already owns sanitizing and rendering (sanitize.py, render.py), the plan's FR-80 already describes "observer entry fields" (SPEC.md:263), and a display that only reads one record keeps a single writer (FR-48). The report skill page, if restored, should consume the same view contract rather than build its own. This is a recommendation for decision 1, not a settled fact.

Contract layer (specifiable now, not started without a go):

- R-D2-1. Single record. D2 displays only the entry record produced by issue 716 item C14 (report-entry content). It defines no second entry format and no second writer. If C14 changes a field name, D2 follows C14. The C14 field list was not found in this checkout (Grep for C14 under `.dev/**/716/**` returned nothing), so every field name below is a placeholder until C14 lands (UNVERIFIED).
- R-D2-2. Read-only. The D2 display opens entry files read-only and never writes, moves or deletes them.
- R-D2-3. Allowlist. Only fields on an owner-named allowlist are shown (FR-80, SPEC.md:263). D2 asks for exactly these: the human assignee, the coordinator session id, the worker session id, and a "no live session" reason. `recommend` and `suggested` are never shown, whatever the allowlist says, because they are model-written (FR-80).
- R-D2-4. Sanitize. Every shown string goes through `sanitize()` in line mode (`sanitize.py:27-48`) and is built as `rich.text.Text` from data, never parsed as markup (render.py:4). A test proves `[bold red]x[/]` shows literally (FR-80 test text, SPEC.md:263).
- R-D2-5. Length cap. Every shown field is cut through `terminal.clip` (render.py:4). A 5,000-character field is clipped (FR-80 test text).
- R-D2-6. Session states. For each of the two sessions the display shows exactly one of: the session id (session id known and session live; shown as plain text until R-D2-10 allows a link), "no live session: <reason>" (id known, session not live, reason from the record), or "no live session: unknown" (no id or no reason). It never shows an empty cell.
- R-D2-7. Assignee. The human assignee is shown as the record gives it. If the record has none, the display shows "no human assignee". Nothing person-specific is hardcoded in shipped code or config (FR-46, SPEC.md:257).
- R-D2-8. Degraded mode. While `report-entry` is absent, the display shows titles and links only (FR-80). D2 fields appear only once the single writer exists. The display decides this from the presence of entry files with C14's shape, not by calling `report-entry --help` itself.
- R-D2-9. Extension seam. The entry display is one view builder function in `view.py` that takes a parsed record and returns display fields, plus one render function in `render.py`. Adding a field later means adding it to the allowlist and to that one builder; no other module changes. This keeps the observer's existing split: view decides content, render only lays out (render.py:1-6).

Wiring layer (gated):

- R-D2-10. Click-to-open. No session link may be presented as clickable until the supported Orca link scheme is confirmed by a live check against the installed Orca (gate G6). This is a fact to check, not an owner decision. `orca://session/<id>` appears only in the archived skill's description (techref:809) and in no code under `src/`. Until confirmed, the display shows the session id as plain text.
- R-D2-11. The D2 view reads entries from the per-user state path that FR-46 defines (SPEC.md:257). It does not read a path containing a person's login hardcoded in config.
- R-D2-12. Restart trigger: issue 716 C14 has landed (the record shape exists) AND plan stages S5 and S12 have landed (SPEC.md:500) AND the owner has named the FR-80 allowlist.

## Requirements D3

D3 is not pursued (owner, 2026-11-22). This section records what remains true so the item does not drift, and nothing more.

- R-D3-1. Status: not pursued. No D3 config option, picker or prompt is built.
- R-D3-2. The safety parts of D3 are already owned elsewhere and stay there: FR-46 removes `"person": "clayphi"` from shipped config and makes the state path per-user (SPEC.md:257); issue 719 owns the page server, which the techref says runs `python -m http.server 8765 --bind 127.0.0.1 --directory <.dev/coordinator>` and so serves the whole state folder, including ClickUp user and channel ids and the action log (techref:799). This spec adds no third owner for either.
- R-D3-3. Any future work in this area, under whatever item, must keep two invariants: no shipped file names a person, and no server serves a whole state folder. These come from the seed brief constraints and FR-46.
- R-D3-4. Restart trigger: the owner explicitly changes scope in chat. Until then, the recommended record is "covered by FR-46 and issue 719" (decision 4).

## Requirements D4

D4 is not pursued (owner, 2026-11-22), and it has no object today: the skill it would keep in step is not on the default branch.

- R-D4-1. Status: not pursued. Nothing reads, diffs or writes any IronFlow file.
- R-D4-2. Which repository and files "the IronFlow copy" means is UNVERIFIED; no file in this checkout was read for it (accuracy-check.md:17).
- R-D4-3. If ever un-parked, D4 is a one-way check, not a sync: a script compares the IronClaude skill files with the named IronFlow files and reports differences. Writing to IronFlow needs its own owner go. Nothing in D4 may touch SuperClaude-Org.
- R-D4-4. Restart trigger: the skill is restored (gate G1 passed) AND the owner names the IronFlow repository and paths AND the owner changes D4's scope.

## Dependencies and Gates

| Gate | Blocks | Source | State today |
|---|---|---|---|
| G1 Restore approved (issue 720, Appendix B.3 action 1) | D1, D4, FR-45, FR-46, FR-48 wiring | SPEC.md:778, 786 | open, no owner answer |
| G2 Page-server safety (issue 719) | any restore that starts the server | techref:799 | open |
| G3 Stages S5 and S12 landed | S16, so all D2 work | SPEC.md:500 | not built (accuracy-check.md:29) |
| G4 Issue 716 C14 record defined | D2 field names | seed brief; C14 text not in this checkout | open (UNVERIFIED content) |
| G5 FR-80 allowlist named by owner | every shown D2 field | SPEC.md:263, 500 | not named |
| G6 Orca link scheme confirmed live | clickable links only | techref:809; no `orca://` in `src/` | not checked |
| G7 Owner un-parks the report tool | everything in D1 and D2 | owner comment 2026-11-22 | parked |
| G8 Issue 716 C8 integration landed | D2 wiring layer | seed brief | open (UNVERIFIED content) |

Gates per item: D1 needs G1, G2 and G7. The D2 contract layer needs G3, G4, G5 and G7 (decision 2 may relax G7 for the contract layer only). The D2 wiring layer also needs G6 and G8. D3 and D4 need an explicit owner scope change first.

Single-writer rule across all items: `report-entry` is the only writer of entry files (FR-48). Closeout already calls it and escalates while it is absent (settle.sh:1037-1042); D1 and D2 must be readers so that, when `report-entry` lands, no second writer exists to reconcile.

## Acceptance Tests

The issue's own acceptance lines are quoted from the accuracy check (rows 3 to 7, accuracy-check.md:13-17); the full issue body was not re-read for this variant.

| ID | Item | Test | Runnable today | Kind |
|---|---|---|---|---|
| AT-D1-1 | D1 | Issue text: "The daily report run leaves out every issue that has a living-report entry". Fixture: three candidate issues, one with an entry in `orchestrated/`, one in `closed/`, one with none. Expected candidates: the `closed/` one and the one with none. | no (needs G1, G7) | fixture |
| AT-D1-2 | D1 | Entry folder unreadable: the run says "could not read entries" and excludes nothing (R-D1-5). | no | fixture |
| AT-D1-3 | D1 | Two runs over the same inputs give identical candidate lists (R-D1-4). | no | fixture |
| AT-D2-1 | D2 | Issue text: "Show, in each report entry, the human assignee and links ... that open in Orca". Fixture record in C14's shape with assignee and both session ids, both live: all three shown. | contract layer only, after G3, G4, G5 | fixture |
| AT-D2-2 | D2 | Same record, worker session not live, reason "worktree removed": shows "no live session: worktree removed". No reason: "no live session: unknown". Never an empty cell (R-D2-6). | same | fixture |
| AT-D2-3 | D2 | A field holding `[bold red]x[/]` shows those characters literally; a field holding an escape sequence shows it stripped (R-D2-4; sanitize.py:15-20). | same | fixture |
| AT-D2-4 | D2 | A 5,000-character assignee field is clipped to the column (R-D2-5). | same | fixture |
| AT-D2-5 | D2 | A record carrying `recommend` and `suggested` never shows them, even if a test allowlist names them (R-D2-3). | same | fixture |
| AT-D2-6 | D2 | The display code opens no file for writing: a test runs it on a read-only fixture folder and the folder's contents and times are unchanged (R-D2-2). | same | fixture |
| AT-D2-7 | D2 | With Orca running, opening a shown session link focuses that session. | no (needs G6, C8) | live |
| AT-D3-1 | D3 | Issue text: "The owner records where the report session and its state ... live". Not tested: item not pursued. Standing check instead: a search of shipped report config for a `"person"` key finds no login (FR-46). | no (no report config on the default branch) | static |
| AT-D4-1 | D4 | Issue text: "the copy in the IronFlow repo is updated to match". Not tested: item not pursued and target UNVERIFIED. | no | none |

Test placement: D2 fixture tests go in `tests/observe/`, beside the observer's existing tests, as FR-44 already plans for its own tests (SPEC.md:255). Fixtures are hand-built JSON in C14's shape; when C14 lands, one shared fixture file is used by both the writer's tests and these display tests so the two cannot drift.

## Owner Decisions

The restore itself (Appendix B.3 action 1, SPEC.md:786; issue 720) is the decision that unlocks most of this issue. It belongs to issue 720 and is not asked again here, and this spec does not recommend an answer to it. The decisions below are asked one at a time, in this order, and only the first two are worth asking before the restore is decided.

**Decision 1. Where does the D2 display live?** Context: D2 shows assignee and session links for each entry. It could be built into the observer, which already sanitizes and renders text and can be tested now, or into the report skill page, which exists only in the archive. Risk: building it in both places creates two displays of one record that drift apart.
Recommended answer: the observer, with any restored report page reading the same view contract.
- Observer: D2 is specified against fixtures in `tests/observe/` and can be built once its gates pass, without waiting for the restore.
- Report skill: D2 waits for the restore in issue 720 and is built inside the restored skill; nothing is specified for the observer.
- Both: two displays of one record; this spec would need a shared view module, which adds work and a drift risk.

**Decision 2. May the D2 contract layer (fixtures and tests, no live wiring) be written before the report tool is un-parked?** Context: the owner parked the tool on 2026-11-22. The contract layer touches only the observer and test fixtures, but it is still work on a held item. Risk: work done before issue 716 C14 lands may need rewriting.
Recommended answer: No. Keep D2 fully on hold; this spec stands as the record until C14 lands and the owner un-parks.
- No: nothing is built; this spec is kept as the design record and reused when the hold lifts.
- Yes: once gates G3, G4 and G5 pass, the fixture tests AT-D2-1 to AT-D2-6 and the view builder are written; no live link and no report wiring.

**Decision 3. Does D1 stay a requirement if the report is restored?** Context: the plan says the daily report is to be phased out for the living report (techref:823; who ruled is UNVERIFIED). If the daily run ends, D1 has nothing to filter. The issue also warns that retiring the daily report removes the surface that re-lists a waiting owner decision (OA-25a).
Recommended answer: keep D1 as a conditional requirement, built only if the daily run survives the restore; do not retire the daily report through this issue.
- Conditional: D1 stays on hold and is built only if the restored skill keeps the daily run.
- Drop D1: D1 is recorded as superseded by the living report; a daily-report retirement still needs its own owner decision.
- Build regardless: D1 is built on restore even if the daily run is later retired, which may be wasted work.

**Decision 4. How is D3 recorded?** Context: D3's safety parts (no person in shipped config, per-user state path, no whole-folder server) are already owned by FR-46 and issue 719. The owner said D3 is not pursued and nothing is closed.
Recommended answer: keep D3 "not pursued", and add the note "safety parts covered by FR-46 and issue 719" to the issue record.
- Not pursued plus note: status unchanged; readers see where the safety work lives.
- Not pursued, no note: status unchanged; readers must find FR-46 and issue 719 themselves.
- Closed by reference: D3 is marked done by FR-46 and issue 719; this changes the owner's "nothing is closed" status and needs the owner's explicit go.

**Decision 5. What does "the IronFlow copy" mean for D4?** Context: no file was read for it; the skill it would track is not on the default branch.
Recommended answer: do not answer now; ask only if D4 is ever un-parked.
- Defer: D4 stays not pursued with its target UNVERIFIED.
- Name the repository and paths now: recorded in this spec; D4 still stays not pursued.

**Decision 6. Should issue 718 be narrowed or split?** Context: the issue holds two held items and two not-pursued items, so it has no clear finish line. The owner said nothing is closed.
Recommended answer: no change now; revisit when issue 720 (restore) is decided.
- No change: the issue stays open with all four items and the owner's status comment.
- Narrow: the issue keeps D1 and D2; D3 and D4 are recorded as not pursued in a comment and removed from its scope (the coordinator makes the GitHub edit).
- Split: D2 moves to its own issue tied to issue 716 C14; D1 stays with the restore in issue 720.

## Risks

| ID | Risk | Likelihood | Effect | Mitigation |
|---|---|---|---|---|
| RK-1 | A second entry format or writer appears (D2 or D1 writes or reshapes entries) | Medium if D2 is built in the skill | Closeout, the observer and the report disagree on one record | R-D1-3, R-D2-1, R-D2-2; one shared fixture with C14 |
| RK-2 | D2 is built before issue 716 C14 defines the record | Medium | Field names change and the display is rewritten | Gate G4; decision 2 recommends No |
| RK-3 | A model-written field (`recommend`, `suggested`) or terminal escape reaches the screen | Low with sanitize | Misleading advice shown as fact, or a corrupted terminal | R-D2-3, R-D2-4, AT-D2-3, AT-D2-5 |
| RK-4 | A restore brings back the whole-folder page server | Medium on restore | ClickUp ids and the action log are served on port 8765 (techref:799) | Gate G2 (issue 719) before any restore that serves a page |
| RK-5 | A clickable link is shipped for a scheme Orca does not support | Medium | Dead links presented as working | R-D2-10, gate G6; plain text until a live check passes |
| RK-6 | Retiring the daily report through D1 removes the surface that re-lists a waiting owner decision (OA-25a) | Low if decision 3 is followed | An owner decision goes unseen | Decision 3; retirement needs its own owner decision |
| RK-7 | Line numbers in the techref and issue have drifted (accuracy-check.md:27) | High | Wrong citations steer work | Re-read every cited line at restart |
| RK-8 | Person-specific config comes back with the skill | Medium on restore | A login ships to every install | FR-46 (SPEC.md:257) in the restore PR itself |
## Out of Scope

- Restoring the `agent-work-report` skill, or recommending that it be restored. That is issue 720 and Appendix B.3 action 1.
- The page-server fix. That is issue 719.
- Defining the entry record or building `superclaude orchestrator report-entry`. That is issue 716 C14 and C8, and plan stage S15c (SPEC.md:499).
- Retiring the daily report.
- Any D3 config option or session-placement picker, and any D4 read of, diff against or write to an IronFlow repository.
- Any GitHub change (issue edits, labels, comments, Projects), commit, push or pull request. Any interaction with SuperClaude-Org.
- Observer features unrelated to report entries (issues 409 and 706).
