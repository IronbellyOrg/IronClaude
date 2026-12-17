# Variant 2 (analyzer): requirements specification for issue 718, report views D1 to D4

Method: root cause first, then requirements. All paths below are under /home/coder/workspaces/worktrees/IronClaude/issue-718. "Verified" means I read the line in this worktree today (2026-12-01). Anything else is marked UNVERIFIED.

## Scope and Status

Root cause of the held state (verified): PR 700 removed the report skill (`agent-work-report`) from the default branch (`.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:393`, `:752-778`). The daily pipeline, `exclude.py` and the page server lived in that skill (techref `.dev/brainstorms/20261120-pr686-unify/techref/OBSERVER-SWEEP-DASHBOARD-TECHNICAL-REFERENCE.md:799, 809`). So D1 has nothing to change, and D2, D3 and D4 each touch something that does not exist on the default branch. The writer of the data D2 would show, `superclaude orchestrator report-entry`, does not exist either: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037` probes it and prints `why=surface_absent`, and `src/superclaude/skills/sc-closeout-protocol/refs/settle.md:95-99` (item U1) says it is not written anywhere.

Status table (from the owner's 2026-11-22 comment and the 2026-11-24 backlog review, as quoted in `.dev/issues/718/accuracy-check.md:13-17`):

| Item | Status | Meaning |
|---|---|---|
| D1 | On hold with the parked report tool | Specified here, not built, restart trigger in #720 |
| D2 | On hold with the parked report tool | Display contract specified here against a record that does not exist yet |
| D3 | Not pursued | Recorded only; no requirement is active |
| D4 | Not pursued | Recorded only; no requirement is active |

Nothing is closed. This document restores nothing, starts nothing, and changes no owner decision. Every requirement below is a conditional: "if the owner un-parks the item, then ...". The word SHALL means "when un-parked", not "now".

## Requirements D1

Item: the daily report leaves out every issue that already has a living-report entry.

- R-D1-1: When un-parked, the daily run SHALL drop each issue whose entry file exists in `orchestrated/` (not `closed/` or `info/`). Reference behaviour from the archived skill: `exclude.py` removes the issue URL, the entry's `pr_url`, and each `orca://session/<id>`, and with no entry files it excludes nothing (techref line 809, verified).
- R-D1-2: The exclusion SHALL keep an unreduced copy of its inputs so a rerun gives the identical result (techref line 809).
- R-D1-3: D1 SHALL NOT be built before the skill is restored (#720) and the entry writer exists. Today it has no code to change (accuracy-check rows 1 and 2).
- R-D1-4: Retiring the daily report is NOT part of D1 and needs its own owner decision. The issue warns it removes the surface that re-lists a waiting owner decision (OA-25a, per the seed brief; UNVERIFIED by me, I did not open OA-25a).
- R-D1-5: Restart trigger: the owner approves the restore in #720 (SPEC Appendix B.3 action 1, `SPEC.md:786`, still open) AND the `report-entry` writer lands.

Analysis note: the plan says the living report supersedes the daily run (techref line 823: "designed; code still runs the daily pipeline"). If that ruling stands, D1 describes a bridge between two surfaces the plan intends to merge. The owner should say whether D1 is still wanted (Owner Decision 2).

## Requirements D2

Item: each report entry shows the human assignee and links to the coordinator and worker sessions, or "no live session" with a reason.

Root-cause finding that shapes this section: the display side and the record side are separate. The observer already cleans untrusted text at parse time (`src/superclaude/cli/observe/parse.py:282-309`, using `sanitize()` from `src/superclaude/cli/observe/sanitize.py:27-48`) and builds `rich.text.Text` objects from data, never from markup (`sanitize.py:1-6`). It has no `orca://` link and no report-entry display (a grep over `src/superclaude/cli/observe/*.py` found neither). So a display rule can follow the observer's existing pattern without the restored skill. The record it must read does not exist yet.

- R-D2-1: D2 SHALL only read the single entry record that #716 items C14 (content) and C8 (integration) define. It SHALL NOT create a second writer or a second format. This follows FR-48: `report-entry` is the only writer of an entry file (`SPEC.md:259`).
- R-D2-2: The record SHALL carry only `session_id` for each session, never a person-specific value, a user path or a full URL (FR-46, `SPEC.md:257`).
- R-D2-3: Shown fields SHALL come from an owner-named allowlist. `recommend` and `suggested` are model-written and SHALL never be shown. `how` stays hidden until reviewed (FR-80, `SPEC.md:263`).
- R-D2-4: Every shown field SHALL go through `sanitize()` and render as `rich.Text`. Block fields SHALL be length-capped. The cap value is an owner input (FR-80 and S16 say the owner fills it; the value is not stated anywhere I read).
- R-D2-5: While `report-entry` is absent, the display SHALL show titles and links only (FR-80).
- R-D2-6: A missing session SHALL show "no live session" plus a reason from a fixed list. Three states stay distinct, as FR-44 requires for the observer: empty folder, zero rows, "could not read" (`SPEC.md:255`).
- R-D2-7: The human assignee SHALL be shown as the record gives it (`human_assignee`, the field name in the entry contract at techref line 805). If the field is empty the display says so; it never guesses from the issue's `assignees`.
- R-D2-8: Click-to-open SHALL NOT be claimed until the Orca link form is rechecked against the installed Orca. The `orca://session/<id>` form appears in the archived `exclude.py` as an identifier to remove (techref line 809, verified), which does not prove Orca opens it. The seed brief states click-to-open does not exist today. Treat the scheme as UNVERIFIED.
- R-D2-9: Restart trigger: the #716 C14 record format lands, plus the owner un-parks D2. The observer-side rule and its fixture test can be written earlier but built only on the owner's go (Owner Decision 1).

## Requirements D3

Item: the owner picks where the report session and its state live. Status: not pursued.

- R-D3-1: No requirement is active. Recorded as "not pursued by the owner's 2026-11-22 decision, nothing closed".
- R-D3-2: If the owner ever changes scope, the work would be: no person-specific config (`"person": "clayphi"` removed), a per-user state path, and no serving of the whole state folder (FR-46). Techref line 799 (verified): the archived run starts `python -m http.server 8765 --bind 127.0.0.1 --directory <.dev/coordinator>`, which exposes `settings.json` with ClickUp ids, `action-log.jsonl` and run folders.
- R-D3-3: The safety half of D3 is already owned by #719 (page-server safety). Any restore (#720) SHALL NOT go live before #719 lands. This is a restore gate, not a D3 requirement.
- R-D3-4: Root-cause note: FR-46 and #719 cover the config and security parts of D3. What neither covers is the owner's choice of where the session lives. That choice is the only part D3 adds, and the owner has said not to pursue it.

## Requirements D4

Item: keep the IronFlow copy of the report skill in step. Status: not pursued.

- R-D4-1: No requirement is active.
- R-D4-2: Which repository and files the "IronFlow copy" means is UNVERIFIED. No file in this checkout reads it (accuracy-check row 7) and I did not open that repository. Touching it needs an owner go.
- R-D4-3: While the skill is absent from the default branch, there is nothing to keep in step. A diff of an absent skill cannot be run.
- R-D4-4: Nothing under SuperClaude-Org SHALL be touched for D4, per the project instruction file.

## Dependencies and Gates

| Gate | Needed by | State today |
|---|---|---|
| #720 restore plan and the owner's yes to Appendix B.3 action 1 (`SPEC.md:786`) | D1, D2 skill-side | open, undecided |
| #719 page-server safety | any restore | open |
| #716 C14 record content, C8 integration | D2 | open (accuracy-check row 9) |
| Plan stages S5 and S12 landed; S16 extends FR-44 to FR-47 (`SPEC.md:500`) | D1, D2 | not built |
| Owner fills the FR-80 allowlist and cap (`SPEC.md:500`) | D2 | not given |
| `report-entry` exists | D1, D2 data | absent (`settle.sh:1037`) |
| Orca link form rechecked | D2 links | UNVERIFIED |

Order if ever un-parked: #719, then #716 C14, then #720 restore, then D1, then D2 display. Do not start an item before the stage it extends has landed (accuracy-check row 19).

## Acceptance Tests

From the issue and the plan; none runs today.

- AT-D1: With one entry file for issue X in `orchestrated/` and X assigned to the person, the daily run's output lacks X. With an empty `orchestrated/`, the output is unchanged. A re-run gives identical output. (Needs the restore.)
- AT-D2a (fixture, buildable without the skill): a fixture entry holding `[bold red]x[/]` shows literally, a 5,000-character block field is clipped at the cap, and a field named `recommend` or `suggested` never appears. Pattern: `SPEC.md:263`.
- AT-D2b: a fixture with a coordinator session and a worker session shows the assignee and two links; a fixture with neither shows "no live session" and a reason; an empty folder, zero rows and an unreadable folder show three different messages.
- AT-D2c: the link test is written only after the Orca link form is verified by a live check.
- AT-D3, AT-D4: none. Not pursued.

## Owner Decisions

Ask one at a time, in chat, in this order. Do not ask the owner to write a file.

**Decision 1: May the observer-side D2 display rule and its fixture test be written now, with no restore?**
Context: it needs no restored skill, but the record it reads is undefined until #716 C14 lands, so fixtures would be guesses. Risk: wasted work if C14 changes shape.
Recommended answer: No, keep D2 fully parked until C14 lands.
- Yes: a spec-only note and a fixture test are drafted in the observer; no skill restore.
- No: nothing is drafted; D2 waits for C14 and the owner's go.

**Decision 2: Is D1 still wanted, given the plan's living report replaces the daily run?**
Context: the "owner ruling 1" behind that is UNVERIFIED as to who ruled (seed brief).
Recommended answer: Keep D1 on hold; do not decide until the owner answers the restore question in #720.
- Keep on hold: no change; D1 stays a conditional requirement.
- Drop: D1 is recorded as superseded; the issue shrinks to D2.
- Make it active: not possible, the skill is absent.

**Decision 3: Should D3 and D4 be recorded as "not pursued" or as "closed by reference" to FR-46 and #719?**
Recommended answer: Keep "not pursued"; only the owner's later word changes it.
- Not pursued: wording stays as the owner wrote it; the issue stays open.
- Closed by reference: D3 is marked covered by FR-46 and #719; D4 still needs a meaning for "IronFlow copy".

**Decision 4: Who fills the FR-80 field allowlist and the length cap?**
Recommended answer: the owner, when D2 is un-parked, not before.
- Owner now: the list is recorded in chat and the display rule is finalised.
- Later: R-D2-3 and R-D2-4 stay open until un-parking.

## Risks

- Stale line numbers: techref line 891 drifted (accuracy-check row 17); I re-read only lines 799, 805, 809, 823. Others may have moved.
- Fixture drift: an observer fixture written before #716 C14 may not match the real record.
- Two writers: building D2 before `report-entry` tempts a second entry format; R-D2-1 forbids it.
- Page-server exposure: any restore before #719 serves the whole state folder (techref line 799).
- Model-written text shown to the owner (`recommend`, `suggested`) is a prompt-injection path; R-D2-3 blocks it.
- Retiring the daily report would hide a waiting owner decision (R-D1-4).
- An open-ended issue with two held and two unpursued items never closes; a narrowing owner decision would fix that, but it is the owner's to make.

## Out of Scope

- Restoring the skill from `archive/pr-684-agent-work-report`, or deciding that it should be restored.
- Any code, commit, push, PR, label or GitHub change.
- Building `report-entry` or the coordinator (#716).
- Fixing the page server (#719).
- Any read or edit of the IronFlow repo, and anything under SuperClaude-Org.
- Retiring the daily report.
- Reviving D3 or D4.
