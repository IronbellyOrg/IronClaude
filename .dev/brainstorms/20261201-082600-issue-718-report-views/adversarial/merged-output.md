---
variant: merged
persona: merged (base Variant A)
issue: 718
status: complete
created: 2026-12-01
---
<!-- Provenance: produced by /sc:adversarial merge; base Variant A; merge date 2026-12-01 -->
<!-- Source: Base (original) front matter, replaced per change CH-20 -->

# Issue 718 report views (D1 to D4): merged requirements specification
<!-- Source: Variant A, title replaced, change CH-20 -->

## Scope and Status
<!-- Source: Base (original), with CH-01 and CH-02 inserted and CH-20 wording applied -->

This document specifies issue 718 (four report-view features from the closed design in issue 655 that the current plan does not cover) for a held issue. It does not un-park anything. It records, for each item, what would be built if the owner un-parks it, where the code would live, how it would be tested, what it depends on and what restarts it.

Status as of 2026-12-01, taken from the seed brief and the accuracy check:

| Item | Plain meaning | Owner status (2026-11-22) | Built |
|---|---|---|---|
| D1 | The daily report leaves out issues that already have a living-report entry | on hold with the parked report tool | no |
| D2 | Each report entry shows the human assignee and links to the coordinator and worker sessions, or "no live session" with a reason (or "session availability unknown" when that cannot be shown; R-D2-6) | on hold with the parked report tool | no |
| D3 | The owner picks where the report session and its state live | not pursued | no |
| D4 | The IronFlow copy of the report skill is kept in step | not pursued | no |

Verified facts this spec rests on:

- The report skill (`agent-work-report`) is not on the default branch; PR 700 removed it, and the only copy is the archive (accuracy-check.md:12, SPEC.md:758).
- `superclaude orchestrator report-entry` (the planned single writer of entry files) does not exist. Closeout probes for it and escalates `why=surface_absent` (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037-1039`; `refs/settle.md:99`). A search of `src/` for `report-entry` finds only closeout.
- No code under `src/` contains `orca://` (Grep over `src/`, 2026-12-01). The only `orca://session/<id>` mention seen is the techref's description of the archived `exclude.py` (techref:809).
- The observer already has a sanitizer that drops escape sequences and control, format and surrogate characters (`src/superclaude/cli/observe/sanitize.py:15-48`), and a renderer that builds `rich.text.Text` from data, never markup, with every cut through `terminal.clip` (`src/superclaude/cli/observe/render.py:1-10`).
- The plan places this work in stage S16 (observability glue), which depends on stages S5 and S12 and on the owner filling the FR-80 allowlist (SPEC.md:500).

<!-- Source: Variant B, point U-005, probe INV-016, change CH-01 -->
Root cause of the hold: PR 700 removed the report skill, so D1 has nothing to change; the single writer `report-entry` does not exist, so D2 has no record to show; D3 and D4 touch things that are not on the default branch (accuracy-check.md:12-17, settle.sh:1037). Build order if the owner ever un-parks the work: issue 719 (page-server safety), then issue 716 C14 (the record), then the restore decision in issue 720, then plan stages S5, S12 and S15c (S15c holds `report-entry`, SPEC.md:499), then S16 (SPEC.md:500), then the D2 display. D1 follows the restore and does not depend on D2.

<!-- Source: Base (original), "Architectural stance" with this-variant wording removed (CH-20) and CH-02 appended (probe INV-015, point X-002) -->
Architectural stance: split each item into a contract layer (a data shape and display rules that can be written and fixture-tested without the archived skill) and a wiring layer (code that only makes sense once the skill or the single writer exists). Only contract layers may be specified as buildable today, and even those are not started without an owner go (Owner Decisions, decision 2). Reading of the seed's "specified and tested today": acceptance examples, fixture records and expected outcomes are written in this document now; no test file, view builder or fixture file is written before issue 716 C14 lands and the owner gives a go (Decision 2).

## Requirements D1
<!-- Source: Base (original), with CH-03, CH-04 and CH-05 applied -->

D1 is gated in full. Nothing in it can run without the daily pipeline, and the daily pipeline exists only in the archive.

- R-D1-1. Status: on hold. No D1 code is written while the report tool is parked.
<!-- Source: Variant C, R-D1-1 (debate point C-002), probe INV-009, INV-011, change CH-03 -->
- R-D1-2. If the skill is restored, an issue is left out of the daily candidate list when a live entry exists for the same repository-qualified issue (repository owner, repository name and issue number). The same number in two repositories stays separate. For each matching entry the daily run also drops the entry's `pr_url` and each session id the entry names, as the archived `exclude.py` did (techref:809; the archived code was not read: UNVERIFIED). Entries under `closed/` and `info/` exclude nothing. The exact key shape is UNVERIFIED: the evidence shows three (archive file name `<owner>__<repo>__<number>.json`, techref:321; plan row `<repo-key>__<N>.json`, SPEC.md:180; closeout's `--key`, settle.sh:1025-1028, which accepts a limited character set), and the restore pull request must pick one.
<!-- Source: Base (original) -->
- R-D1-3. The exclusion reads entry files only. It never writes, moves or rewrites an entry (FR-48 makes `report-entry` the only writer, SPEC.md:259).
<!-- Source: Base (original) with one sentence appended from Variant C, probe INV-012, change CH-04 -->
- R-D1-4. The exclusion is idempotent: a rerun over the same inputs gives the same candidate list (techref:809 says the archived version keeps unreduced copies for this). Entries are read in sorted key order so repeated runs give identical output.
<!-- Source: Variant C, R-D1-3 and Variant A, R-D1-5 (debate point C-003), probe INV-010, INV-013, change CH-04 -->
- R-D1-5. The entry source follows the read states of FR-44 (SPEC.md:255) and adds one. The states are: "could not read" (the entry folder or one entry is unreadable or malformed), "zero entries" (the writer is present and the folder is empty or does not exist yet because nothing was written), "entries", and "wrong root" (the observer and the writer resolve different per-user roots, FR-46; its own state as in FR-79, never "zero entries"). On "could not read" the run says so, excludes nothing from the unreadable part, still processes valid unrelated entries, and marks the result incomplete; it never claims to be complete. A missing folder with the writer present is "zero entries", not "could not read".
<!-- Source: Base (original) -->
- R-D1-6. D1 must not be built if the owner instead adopts the plan's "daily report phased out for the living report" direction (techref:823, owner ruling 1, whose author is UNVERIFIED). In that case D1 is moot and is recorded as superseded, not built.
- R-D1-7. Restart trigger: the owner approves the restore in issue 720 (restore plan for the report skill) AND issue 719 (page-server safety) is resolved AND the owner confirms the daily run continues (decision 3).
<!-- Source: Variant C, R-D1-5 and AT-2 (debate point C-004), probe INV-001, change CH-05 -->
- R-D1-8. Suppression is on only while the full entry display is on (the writer is present and the entries are readable; see R-D2-8). While the display is limited to titles and links, the daily report keeps every issue, so a waiting owner decision is always visible in at least one place. Retiring the daily report is not part of D1 and needs its own owner decision (OA-25a in the seed brief).

## Requirements D2
<!-- Source: Base (original), with CH-06 to CH-12 applied -->

D2 has a contract layer that can be specified today and a wiring layer that is gated.

Placement: this spec puts the D2 display in the observer (`src/superclaude/cli/observe/`), not in the restored report skill. Reasons: the observer already owns sanitizing and rendering (sanitize.py, render.py), the plan's FR-80 already describes "observer entry fields" (SPEC.md:263), and a display that only reads one record keeps a single writer (FR-48). The report skill page, if restored, should consume the same view contract rather than build its own. This is a recommendation for decision 1, not a settled fact.

Contract layer (specifiable now, not started without a go):

- R-D2-1. Single record. D2 displays only the entry record produced by issue 716 item C14 (report-entry content). It defines no second entry format and no second writer. If C14 changes a field name, D2 follows C14. The C14 field list was not found in this checkout (Grep for C14 under `.dev/**/716/**` returned nothing), so every field name below is a placeholder until C14 lands (UNVERIFIED).
- R-D2-2. Read-only. The D2 display opens entry files read-only and never writes, moves or deletes them.
<!-- Source: Base (original) with one sentence appended from Variant C, change CH-07 -->
- R-D2-3. Allowlist. Only fields on an owner-named allowlist are shown (FR-80, SPEC.md:263). D2 asks for exactly these: the human assignee, the coordinator session id, the worker session id, and a "no live session" reason. `recommend` and `suggested` are never shown, whatever the allowlist says, because they are model-written (FR-80). The field `how` stays hidden until it is reviewed (SPEC.md:263).
- R-D2-4. Sanitize. Every shown string goes through `sanitize()` in line mode (`sanitize.py:27-48`) and is built as `rich.text.Text` from data, never parsed as markup (render.py:4). A test proves `[bold red]x[/]` shows literally (FR-80 test text, SPEC.md:263).
<!-- Source: Variant B, R-D2-4 (debate point C-007), probe INV-005, change CH-08 -->
- R-D2-5. Length cap. Block fields are length-capped (FR-80, SPEC.md:263). The cap value, the field allowlist, whether `how` may show, and what "old" means for a sweep read are the owner's inputs (SPEC.md:500, 559); this spec states no number. `terminal.clip` (render.py:4) is the column cut only, not the FR-80 cap. A test uses a field longer than whatever cap is set (the plan's example is 5,000 characters, SPEC.md:263).
<!-- Source: Variant C, R-D2-4 (debate points C-005, X-001), probe INV-002, change CH-06 -->
- R-D2-6. Session display. The entry record holds only `session_id` for each session (FR-46, SPEC.md:257), so it cannot say whether a session is alive. Liveness comes from the observer's own current sweep read, whose states follow FR-79 (SPEC.md:262: a missing, old or wrong-root file is its own state, never "no sessions"), or from a record field only if issue 716 C14 defines one (UNVERIFIED). For each of the two sessions the display shows exactly one of: (1) the session id, when a current read shows the session live; (2) "no live session: <reason>", when a current read shows it absent or finished and that source gives a reason; (3) "no live session, reason not recorded", when a current read shows it absent or finished and no reason exists; (4) "session availability unknown", when there is no id, the read failed, or the read is old. Reasons come only from a source; the display never invents one. "No live session" is never shown without a current successful read. The display never shows an empty cell.
<!-- Source: Variant B, R-D2-7 (point A-001), probe INV-007, change CH-09 -->
- R-D2-7. Assignee. Show `human_assignee` as the record gives it (a field of the archived entry contract, techref:805; UNVERIFIED for C14); never infer it from the issue's `assignees`. If it is null or empty, show "no human assignee". If a value is not text or names more than one person, show each as text through the sanitiser, never as a program representation of the value. Nothing person-specific is hardcoded in shipped code or config (FR-46, SPEC.md:257).
<!-- Source: Variant A, R-D2-8 conceded flaw (points C-008, A-005), probe INV-003, INV-004, change CH-10 -->
- R-D2-8. Writer presence. One shared check decides whether the writer exists. It does not read entry files (a hand-built entry, or an entry the archive's `move_to_closed` wrote, does not prove a writer: techref:805-806), and it never runs the closing operation `report-entry --closed`, which changes state. The nearest existing signal is closeout's probe (`superclaude orchestrator report-entry --help` failing means absent, settle.sh:1037). Limits: a failed check can also mean the command is not on the observer's path or is broken, so the display says "could not check the writer" and not "absent"; a passing check proves only that the command exists, so full display also needs a separate successful read of the entries. The observer's collector runs only three fixed command shapes (adapter.py:1-7), so the design must either add this check to that list or use an in-process lookup; which one is UNVERIFIED and left to the design stage. The result is computed at start-up and again on an explicit refresh and is never kept across a refresh. While the writer is absent or unchecked the display shows titles and links only (FR-80, SPEC.md:263).
<!-- Source: Base (original) -->
- R-D2-9. Extension seam. The entry display is one view builder function in `view.py` that takes a parsed record and returns display fields, plus one render function in `render.py`. Adding a field later means adding it to the allowlist and to that one builder; no other module changes. This keeps the observer's existing split: view decides content, render only lays out (render.py:1-6).

Wiring layer (gated):

- R-D2-10. Click-to-open. No session link may be presented as clickable until the supported Orca link scheme is confirmed by a live check against the installed Orca (gate G6). This is a fact to check, not an owner decision. `orca://session/<id>` appears only in the archived skill's description (techref:809) and in no code under `src/`. Until confirmed, the display shows the session id as plain text.
- R-D2-11. The D2 view reads entries from the per-user state path that FR-46 defines (SPEC.md:257). It does not read a path containing a person's login hardcoded in config.
<!-- Source: Variant B build order, probe INV-016, change CH-12 -->
- R-D2-12. Restart trigger: the owner has un-parked D2 (G7); issue 716 C14 has landed; plan stages S5 and S12 have landed; the owner has named the FR-80 allowlist. For anything beyond titles and links, `report-entry` (S15c, SPEC.md:499) must also have landed; until then the display stays at titles and links (FR-80).
<!-- Source: Variant C, R-D2-3 and R-D2-7 (point C-006), probe INV-006, change CH-11 -->
- R-D2-13. Session match and links. A session in an entry is matched to a live session only by exact id. The existing exact join (view.py:898-902) matches a question's `dispatch_id`, a different identifier; which id the entry's `session_id` holds (an Orca dispatch id, a transcript id or a terminal handle) is UNVERIFIED and must be fixed in C14 before the match is written. Checking a link target (scheme and id shape) is a separate step from cleaning text; the sanitiser only removes unprintable characters and leaves markup and targets to other code (sanitize.py:1-6, 27-48), so it does not validate a target. An unsupported or invalid target stays plain text.

## Requirements D3
<!-- Source: Base (original), with CH-13 appended to R-D3-2 -->

D3 is not pursued (owner, 2026-11-22). This section records what remains true so the item does not drift, and nothing more.

- R-D3-1. Status: not pursued. No D3 config option, picker or prompt is built.
<!-- Source: Base (original) with sentences appended from Variant B, R-D3-4 (point C-014), change CH-13 -->
- R-D3-2. The safety parts of D3 are already owned elsewhere and stay there: FR-46 removes `"person": "clayphi"` from shipped config and makes the state path per-user (SPEC.md:257); issue 719 owns the page server, which the techref says runs `python -m http.server 8765 --bind 127.0.0.1 --directory <.dev/coordinator>` and so serves the whole state folder, including ClickUp user and channel ids and the action log (techref:799). This spec adds no third owner for either. What neither FR-46 nor issue 719 covers is where the report session itself lives; the owner has said not to pursue it. If the scope is ever reopened, migration and rollback are defined only after the chosen locations have been inspected.
<!-- Source: Base (original) -->
- R-D3-3. Any future work in this area, under whatever item, must keep two invariants: no shipped file names a person, and no server serves a whole state folder. These come from the seed brief constraints and FR-46.
<!-- Source: Base (original) with the decision reference renumbered by the merge executor after CH-18 removed old Decision 4 -->
- R-D3-4. Restart trigger: the owner explicitly changes scope in chat. Until then, the recommended record is "covered by FR-46 and issue 719" (Deferred findings, Owner Decisions).

## Requirements D4
<!-- Source: Base (original), with CH-14 replacing R-D4-3 -->

D4 is not pursued (owner, 2026-11-22), and it has no object today: the skill it would keep in step is not on the default branch.

- R-D4-1. Status: not pursued. Nothing reads, diffs or writes any IronFlow file.
- R-D4-2. Which repository and files "the IronFlow copy" means is UNVERIFIED; no file in this checkout was read for it (accuracy-check.md:17).
<!-- Source: Variant C, R-D4-3 (point C-010), change CH-14 -->
- R-D4-3. If D4 is ever un-parked and the owner has named the repository, the exact files, the canonical version and the permitted operation: compare the two copies and report the differences; obtain a separate owner go for any write; apply only the approved changes; compare again. There is no automatic synchronisation loop and no write without that go. Nothing in D4 may touch SuperClaude-Org.
<!-- Source: Base (original) -->
- R-D4-4. Restart trigger: the skill is restored (gate G1 passed) AND the owner names the IronFlow repository and paths AND the owner changes D4's scope.

## Dependencies and Gates
<!-- Source: Base (original), with CH-15 applied -->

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
| G9 `report-entry` landed (S15c) | any D2 display beyond titles and links | SPEC.md:499, 263 | not built |

<!-- Source: Probe INV-016, change CH-15 (row G9 and the added sentence below) -->
Gates per item: D1 needs G1, G2 and G7. The D2 contract layer needs G3, G4, G5 and G7 (decision 2 may relax G7 for the contract layer only). The D2 wiring layer also needs G6 and G8. Full D2 display (more than titles and links) also needs G9. D3 and D4 need an explicit owner scope change first.

<!-- Source: Base (original) -->
Single-writer rule across all items: `report-entry` is the only writer of entry files (FR-48). Closeout already calls it and escalates while it is absent (settle.sh:1037-1042); D1 and D2 must be readers so that, when `report-entry` lands, no second writer exists to reconcile.

## Acceptance Tests
<!-- Source: Base (original), with CH-16 rows inserted and AT-D2-2 replaced -->

The issue's own acceptance lines are quoted from the accuracy check (rows 3 to 7, accuracy-check.md:13-17); the full issue body was not re-read for this spec.

| ID | Item | Test | Runnable today | Kind |
|---|---|---|---|---|
| AT-D1-1 | D1 | Issue text: "The daily report run leaves out every issue that has a living-report entry". Fixture: three candidate issues, one with an entry in `orchestrated/`, one in `closed/`, one with none. Expected candidates: the `closed/` one and the one with none. | no (needs G1, G7) | fixture |
| AT-D1-2 | D1 | Entry folder unreadable: the run says "could not read entries", excludes nothing from the unreadable part and marks the result incomplete (R-D1-5). | no | fixture |
| AT-D1-3 | D1 | Two runs over the same inputs give identical candidate lists (R-D1-4). | no | fixture |
| AT-D1-4 | D1 | Two repositories, each with issue number 12, one has an entry; only the matching repository's issue is excluded (R-D1-2). | no (needs G1, G7) | fixture |
| AT-D1-5 | D1 | For one entry, the daily output drops the issue url, the entry's `pr_url` and each session id named by the entry (R-D1-2). | no (needs G1, G7) | fixture |
| AT-D1-6 | D1 | With the display limited to titles and links, the daily report keeps the issue; with full display on, the issue is excluded and its waiting question is still shown in the entry (R-D1-8). | no (needs G1, G7) | fixture |
| AT-D1-7 | D1 | The entry folder is missing with the writer present gives "zero entries"; an unreadable folder gives "could not read" and an incomplete result with valid entries still processed; a different root gives "wrong root" (R-D1-5). | no (needs G1, G7) | fixture |
| AT-D1-8 | D1 | The same inputs read twice in a different directory order give identical output (R-D1-4). | no (needs G1, G7) | fixture |
| AT-D2-1 | D2 | Issue text: "Show, in each report entry, the human assignee and links ... that open in Orca". Fixture record in C14's shape with assignee and both session ids, both live: all three shown. | contract layer only, after G3, G4, G5 | fixture |
| AT-D2-2 | D2 | Same record. Four session cases: live (id shown); not live with reason ("no live session: worktree removed"); not live without reason ("no live session, reason not recorded"); no id, failed read or old read ("session availability unknown"). Never an empty cell and never "no live session" without a current successful read (R-D2-6). | same | fixture |
| AT-D2-3 | D2 | A field holding `[bold red]x[/]` shows those characters literally; a field holding an escape sequence shows it stripped (R-D2-4; sanitize.py:15-20). | same | fixture |
| AT-D2-4 | D2 | A 5,000-character assignee field is clipped to the column; a second case uses a field longer than whatever cap the owner sets and checks it is cut at that cap (R-D2-5). | same | fixture |
| AT-D2-5 | D2 | A record carrying `recommend` and `suggested` never shows them, even if a test allowlist names them (R-D2-3). | same | fixture |
| AT-D2-6 | D2 | The display code opens no file for writing: a test runs it on a read-only fixture folder and the folder's contents and times are unchanged (R-D2-2). | same | fixture |
| AT-D2-8 | D2 | A refresh while an entry is half written shows no mixed record, writes nothing, and other valid entries stay usable (R-D2-2). | contract layer only, after G3, G4, G5 and G7 | fixture |
| AT-D2-9 | D2 | The writer check fails (command missing, or not found on the path); the display shows "could not check the writer" and titles and links only, never "absent" (R-D2-8). | contract layer only, after G3, G4, G5 and G7 | fixture |
| AT-D2-10 | D2 | A null, empty and two-person assignee show "no human assignee", the same, and two names as text (R-D2-7). | contract layer only, after G3, G4, G5 and G7 | fixture |
| AT-D2-7 | D2 | With Orca running, opening a shown session link focuses that session. | no (needs G6, C8) | live |
| AT-D3-1 | D3 | Issue text: "The owner records where the report session and its state ... live". Not tested: item not pursued. Standing check instead: a search of shipped report config for a `"person"` key finds no login (FR-46). | no (no report config on the default branch) | static |
| AT-D4-1 | D4 | Issue text: "the copy in the IronFlow repo is updated to match". Not tested: item not pursued and target UNVERIFIED. | no | none |

<!-- Source: Variant C, AT-1, AT-2, AT-5, probe INV-001, INV-006, INV-007, INV-010, INV-012, change CH-16 (rows AT-D1-4 to AT-D1-8, AT-D2-8 to AT-D2-10 inserted; AT-D2-2 replaced) -->
Test placement: D2 fixture tests go in `tests/observe/`, beside the observer's existing tests, as FR-44 already plans for its own tests (SPEC.md:255). Fixtures are hand-built JSON in C14's shape; when C14 lands, one shared fixture file is used by both the writer's tests and these display tests so the two cannot drift.

## Owner Decisions
<!-- Source: Base (original), with CH-17 and CH-18 applied -->

<!-- Source: Variant C ordering rule, points S-003, C-012, A-003, change CH-17 -->
None of these questions is needed to keep the hold. Ask only the next applicable one, in chat, after the owner reopens work, and record the answer; never ask the owner to write a file. The restore itself (Appendix B.3 action 1, SPEC.md:786; issue 720) belongs to issue 720 and is not asked again here. On a "No" there, FR-45, FR-46 and FR-48 are dropped or rewritten (SPEC.md:786): D1 has no daily run to filter, D2 re-targets whatever replaces the writer, and neither is cancelled automatically.

<!-- Source: Base (original) -->
**Decision 1. Where does the D2 display live?** Context: D2 shows assignee and session links for each entry. It could be built into the observer, which already sanitizes and renders text and can be tested now, or into the report skill page, which exists only in the archive. Risk: building it in both places creates two displays of one record that drift apart.
Recommended answer: the observer, with any restored report page reading the same view contract.
- Observer: D2 is specified against fixtures in `tests/observe/` and can be built once its gates pass, without waiting for the restore.
- Report skill: D2 waits for the restore in issue 720 and is built inside the restored skill; nothing is specified for the observer.
- Both: two displays of one record; this spec would need a shared view module, which adds work and a drift risk.

**Decision 2. May the D2 contract layer (fixtures and tests, no live wiring) be written before the report tool is un-parked?** Context: the owner parked the tool on 2026-11-22. The contract layer touches only the observer and test fixtures, but it is still work on a held item. Risk: work done before issue 716 C14 lands may need rewriting.
Recommended answer: No. Keep D2 fully on hold; this spec stands as the record until C14 lands and the owner un-parks.
- No: nothing is built; this spec is kept as the design record and reused when the hold lifts.
- Yes: once gates G3, G4 and G5 pass, the fixture tests AT-D2-1 to AT-D2-6 and the view builder are written; no live link and no report wiring.

<!-- Source: Base (original) with one sentence added in Context from Variant C, points S-003, C-012, A-003, change CH-17 -->
**Decision 3. Does D1 stay a requirement if the report is restored?** Context: the plan says the daily report is to be phased out for the living report (techref:823; who ruled is UNVERIFIED). If the daily run ends, D1 has nothing to filter. The issue also warns that retiring the daily report removes the surface that re-lists a waiting owner decision (OA-25a). On a restore "No" (see above) D1 and D2 are reassessed against any replacement skill.
Recommended answer: keep D1 as a conditional requirement, built only if the daily run survives the restore; do not retire the daily report through this issue.
- Conditional: D1 stays on hold and is built only if the restored skill keeps the daily run.
- Drop D1: D1 is recorded as superseded by the living report; a daily-report retirement still needs its own owner decision.
- Build regardless: D1 is built on restore even if the daily run is later retired, which may be wasted work.

<!-- Source: Variant C, points C-009, X-003, C-007, probe INV-005, change CH-18 (new Decision 4; old Decisions 4 and 5 removed) -->
**Decision 4. Which fields may the observer show, and what are the limits?** Context: FR-80 shows entry fields only from an owner-named list and caps block fields; the plan leaves the list, the cap, whether `how` may show and the meaning of "old" to the owner (SPEC.md:500, 559). Risk: an arbitrary number or age would become a default.
Recommended answer: record the list and the numbers in chat when D2 is un-parked, not before.
- Name them now: recorded in this spec's tests; D2 stays held.
- Later: R-D2-3, R-D2-5 and the "old" meaning stay open until un-parking.

<!-- Source: Base (original), old Decision 6 renumbered as Decision 5, change CH-18 -->
**Decision 5. Should issue 718 be narrowed or split?** Context: the issue holds two held items and two not-pursued items, so it has no clear finish line. The owner said nothing is closed.
Recommended answer: no change now; revisit when issue 720 (restore) is decided.
- No change: the issue stays open with all four items and the owner's status comment.
- Narrow: the issue keeps D1 and D2; D3 and D4 are recorded as not pursued in a comment and removed from its scope (the coordinator makes the GitHub edit).
- Split: D2 moves to its own issue tied to issue 716 C14; D1 stays with the restore in issue 720.

<!-- Source: Variant C, points C-009, X-003, change CH-18 (Deferred findings paragraph) -->
Deferred findings, not questions. D3 is "not pursued; its safety parts are covered by FR-46 and issue 719; what remains is where the session lives". D4 is "not pursued; the target of the IronFlow copy is UNVERIFIED". These are asked only if the owner changes scope.

## Risks
<!-- Source: Base (original), with CH-19 rows RK-9 to RK-12 appended -->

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
| RK-9 | A session is shown as gone when it was only unproven | Medium | The owner is told a live worker is dead | R-D2-6, AT-D2-2 |
| RK-10 | Suppression plus a titles-and-links display hides a waiting owner decision | Medium on restore | The decision is visible nowhere | R-D1-8, AT-D1-6 |
| RK-11 | The entry's session id and the join id are different identifiers | Medium | Every session reads "unknown" or matches across namespaces | R-D2-13 |
| RK-12 | A failed writer check is shown as "absent" | Medium | Full display is turned off by an unrelated fault, or on over unreadable records | R-D2-8, AT-D2-9 |

<!-- Source: Probe INV-001, INV-002, INV-003, INV-006, change CH-19 (rows RK-9 to RK-12) -->

## Out of Scope
<!-- Source: Base (original), with CH-21 bullet appended -->

- Restoring the `agent-work-report` skill, or recommending that it be restored. That is issue 720 and Appendix B.3 action 1.
- The page-server fix. That is issue 719.
- Defining the entry record or building `superclaude orchestrator report-entry`. That is issue 716 C14 and C8, and plan stage S15c (SPEC.md:499).
- Retiring the daily report.
- Any D3 config option or session-placement picker, and any D4 read of, diff against or write to an IronFlow repository.
- Any GitHub change (issue edits, labels, comments, Projects), commit, push or pull request. Any interaction with SuperClaude-Org.
- Observer features unrelated to report entries (issues 409 and 706).
<!-- Source: Variant B, Variant C, probe INV-005, change CH-21 -->
- Choosing numeric caps, the field allowlist or the meaning of "old"; those are the owner's inputs (SPEC.md:500, 559).

## Open Items
<!-- Source: Probe, change CH-22 -->

- How the writer-presence check runs (R-D2-8) and what the entry's session id holds (R-D2-13): UNVERIFIED until C14 and the design stage.
- The key shape for a repository-qualified issue (R-D1-2).
- What "old" means for a sweep read (R-D2-5; owner input).
- The C14 field list (every D2 field name is provisional).
