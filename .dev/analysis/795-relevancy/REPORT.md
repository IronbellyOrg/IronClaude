# Issue 795 relevancy report

- Issue: 795 in IronbellyOrg/IronClaude, "Coordinator C14: Report entry: content, milestones-only updates, removal at close". It is a sub-issue of 716. It was created 2026-11-24T20:51:38Z and last edited 2026-12-02T16:57:46Z, both times by the `ironbelly` account (GraphQL `userContentEdits`).
- Written 2026-12-02. Report-only: no source edit, no commit, no GitHub write.
- Inputs: the eight files in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/analysis/795-relevancy/`.
- Every `integration:` citation was read from `origin/integration` at `347d0049d` (merge of PR 1085, 2026-12-02 11:52 -0500). This worktree's HEAD, `e20e8cce6` from 2026-11-26, is stale. It is cited only where marked `HEAD:`.

## 1. Verdict per part

| Part | Verdict | Evidence |
|---|---|---|
| S02-F19 (the entry carries the assignee, coordinator and worker links or "no live session" with a reason, and a last-update time; it rests on FR-45, FR-46 and FR-48) | **Superseded as written** | Nothing builds it on integration, HEAD or the archive branch (code-reality.md section 1). Its basis says "blocked until the skill is restored" (integration:SPEC.md:778). The skill will not be restored: issue 720 was closed NOT_PLANNED at 2026-12-02T04:59:43Z with "the work-report skill is not restored". Under SPEC.md:786, that means "FR-45, FR-46 and FR-48 are dropped or rewritten against a new report skill". Owner ruling R38 clause C lists "living work report" among the parts not adopted (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64`). 795's phrase "carries ... links" also conflicts with FR-46, which says "store only `session_id`" (SPEC.md:257). 718 D2 duplicates the display of this content (issues-overlap-b.md row 6). |
| S04-F33 (the five fields are written through a template; the owner's allowlist decides what the dashboard shows) | **Partly relevant, display half conflicting** | The five fields are named in the source row but not in 795: "assignee, session links, follow-up state, last update, PR and CI state" (integration:`.dev/implement/reference-our-research-a-3463b8ef/aggregate/rows.json:2115-2117`). The allowlist has not been filled by the owner (SPEC.md:500, :559). The display half has no home. The built observer reads only Orca, through three fixed command shapes (integration:`src/superclaude/cli/observe/adapter.py:1-7`). Where the observer gets its facts is still an open question (409 "Still open" item 1; 727 storage evaluation). |
| S07-F8 (write only at claim and at named milestones; never on chatter, a CI change or an hourly timer) | **Partly relevant, conflicting with sibling items** | The rule hangs together, but other issues write into the same entry outside the list. 789 C8 adds "one line to that issue's work-report entry" on a body edit (789 body lines 17 and 20). Issue 799 C18 and issue 793 C12 also write escalation lines (issues-overlap-b.md rows 9 and 10). "At claim" also has no actor today. The claim is run by a session the watcher starts, and the coordinator acts first at `adopt-create` (integration:WORKER-CONTRACT.md:328, :332). |
| S08-F11 (a named milestone list, then removal at close) | **Conflicting** | Closeout expects the entry to be moved, not deleted. It maps the first word `moved` or `already_closed` (integration:settle.sh:1148-1155), and its design quotes "moves the entry file to `orchestrated/closed/`" (integration:sc-closeout.md:362). The "review rounds" milestone has no signal the coordinator can see, because that loop runs inside the worker's `/sc:pr-submit` (integration:WORKER-CONTRACT.md:352-357; design-conflicts.md 2.2). An issue that closes without a merge never reaches closeout (WORKER-CONTRACT.md:357), so its entry is never closed. |
| 2026-12-02 addition: create the `superclaude orchestrator` command group | **Relevant only if the command is kept; name conflicting** | The group really is absent. integration:`src/superclaude/cli/main.py:559-600` registers eval, swarm, recommend, init-lite, reflect, issue-watch, issue-pipeline, sweep, review, observe and estimate. Merged code calls it: settle.sh:1138 and :1143, and the test fake at integration:`tests/skills/test_closeout_protocol.py:397-408`. The name clashes with FR-26 (SPEC.md:228, "one verb group `superclaude coordinator` (... report-entry ...)"), with FR-62 (SPEC.md:319) and with R38 ("Names stay coordinator and `/sc:coordinator`", requirements.md:64). |
| 2026-12-02 addition: `report-entry --closed` prints `moved`, `already_closed` or `no_entry` as its first word | **Relevant (the only part with a live consumer), but underspecified** | Every closeout prints `ENTRY escalated ... why=surface_absent` today (integration:settle.sh:1138-1140; sc-closeout.md:656, "noisy by design"). 795 omits four contract facts. (1) A call with only `--key` and `--closed` is complete (sc-closeout.md:681; issue 674 F58). (2) The word must be the first word of the first stdout line, and stderr is ignored (settle.sh:1143-1145). (3) `--help` must exit 0 (settle.sh:1138). (4) The call is a write (674 F56). Note: without a writer at claim, no entry ever exists, so this command could only answer `no_entry`, which closeout reports as `ENTRY none_found`. |

**Overall:** 795 is parked as written, and its basis has been removed. The `--closed` command has a live consumer but no producer of entries. Section 5 Q1 is the deciding question.

## 2. Duplicates already merged or open

**Merged pull requests.** None builds any part of 795 (pr-window-1.md, pr-window-2.md, pr-window-3.md; 147 merged pull requests scanned). The related ones:

| Pull request | What overlaps | What is left for 795 |
|---|---|---|
| 835 (commit `d0723cb4b`, synced to integration by 846) | Pushed the plan files 795 calls "local files, not pushed". SPEC.md is on integration as blob `3b649f61`, identical to the local copy. | 795's wording is stale (section 4.2, S1). |
| 860 | Round 2 findings (`.dev/issuecleanup/b/5/795/findings.md`), linked from 795's only comment. They flag the unnamed fields, the FR-26 group name and the clash with 789. | Its suggestion to park C14 on 720 and 719 is out of date now that 720 is closed. |
| 1025, 1038, 1039 | Ship the closeout caller in the plugin too. The test `tests/commands/test_closeout_command.py:135` checks that the two copies are byte-identical. | Any `settle.sh` change made with 795 must touch both copies. |
| 1046 | The entry step now requires `--pr` and refuses an unmerged pull request before it calls `report-entry` (integration:settle.sh:1121-1133). | `report-entry --closed` needs no merge check of its own. |
| 968 | Adds the handoff record holding `claim.session_id`, `coordinator_id` and `execution.*` (`src/superclaude/cli/issue_pipeline/handoff.py`; pr-window-2.md). | A natural source of session facts for S02-F19 if it is kept. Lines not re-read by me (UNVERIFIED). |
| 944, 946, 1012, 987, 978 | Status moves (`advance`, `complete`) and the post-merge finish (WORKER-CONTRACT.md:355-357). | Candidate milestone triggers. None writes an entry. |
| 988, 977 | Each open Task title is `<owner>/<repo>#<N>` (WORKER-CONTRACT.md:97). | This is a different format from the entry key `<owner>__<repo>__<N>` (closeout.md:38). |
| 853, 1028, 962 | Iteration 3 schedules 771 (the closeout trigger) and assumes "closeout settles ... the work report entry". | That plan assumes a step that always escalates today. |

**Open pull requests.** There are nine (951, 952, 953, 1034, 1065, 1069, 1073, 1074, 1076). None touches `report-entry` or the group (pr-window-3.md).

**Open issues.**

| Issue | Overlap | What is left |
|---|---|---|
| 718 D2 | **Duplicate of content**: "assignee, coordinator and worker links, or no live session". 716's review point 3 says to build it once, in C14. | D2 only displays. It is parked with C14. |
| 718 D1 | The daily run skips issues that have an entry. | Moot: there is no daily run after 720 closed. |
| 674 F56, F58, F64 | Three closeout review findings on the same command. F56: `--closed` is a write. F58: the command must accept a call without result inputs and add results to an already closed entry. F64: how closeout's `partial` maps to retries. Verified in the 674 body, lines 95, 100 and 110. | 795 must carry F58 if the command is kept. |
| 789 C8 | Dependency and conflict: an entry line written on a body edit, which is not a 795 milestone. | Settle it in one of the two issues (Q5). |
| 799 C18, 793 C12 | Escalation or named-state lines written into "the issue's entry" (issues-overlap-b.md row 10). | Same question as 789. |
| 788, 801, 808 | Escalation-entry writes. Whether they mean the report entry: UNVERIFIED (issues-overlap-b.md). | Same question. |
| 802 C21 | Its test runs text through `report-entry`, so it cannot pass before 795. | Retarget it if 795 closes. |
| 771 | Wires `/sc:closeout` into the coordinator's finish; it is the caller. | No hard order with 795. |
| 706 | Builds observer links from the sweep, not from entry files. | Possible home for the display half. |
| 989 | A ledger of owner questions. It overlaps the "blocked or asking" milestone. | Cross-link only. |
| 409 | Records C14 as parked (body line 115). | Status (section 3, row 4). |
| 339, 423 | Sibling lifecycle and timer rules. Adjacent, not duplicates. | Optional cross-link. |
| 1053 | Edits sc-closeout.md section 5.3, so the line numbers will move. | Cite by section. |
| 719 | Its gate applied only to 720, now closed. | Moot for 795. |

## 3. Conflicts with architecture or design

| # | Document and line | Conflict | Side that should change, and why |
|---|---|---|---|
| 1 | integration:settle.sh:1148-1159; integration:sc-closeout.md:362, :370-372 | 795 says the entry is "removed" and "gone after close". Closeout expects `moved`, and `already_closed` on a rerun. A builder who deletes the file makes a rerun answer `no_entry`, so closeout reports `none_found` for an issue that had an entry. | **795.** Closeout is merged and tested code. |
| 2 | requirements.md:64 (R38 clause C); issue 720 closing comment, 2026-12-02 | The owner rejected the "living work report" and declined the restore. The content half of 795 feeds that report. | **795.** The owner's rulings bind. |
| 3 | SPEC.md:228 (FR-26), :319 (FR-62); requirements.md:64 (R38) | The plan says `superclaude coordinator`. Merged closeout, its test fake, sc-closeout.md:66 (D10) and 795 say `superclaude orchestrator`. | **Owner (Q3).** **CONTRADICTION:** design-conflicts.md 2.7 recommends keeping `orchestrator`, because it is the only name in merged code. issues-overlap-b.md row 1 and edit 4 read R38 as ruling against it. R38's sentence covers the session and slash-command names. Whether it also binds a CLI group name cannot be settled from the text. |
| 4 | 716 comment, 2026-11-22T11:06:41Z; 409 body line 115 | Both record C14 as parked. 795's body never says so, and its 2026-12-02 additions read as active work. | **795.** It must state its status. |
| 5 | SPEC.md:257 (FR-46) | "Store only `session_id`" conflicts with 795's main line, "carries ... links" (snapshot line 14). 795's own Watch out lines agree with FR-46. | **795.** |
| 6 | rows.json:2115-2117 | The five fields are assignee, session links, follow-up state, last update, and PR and CI state. 795's main line drops follow-up state and PR and CI state, and adds "no live session" with a reason. | **795.** |
| 7 | 795 S04-F33 against its own S07-F8 | A "PR and CI state" field, while updates on CI changes are forbidden. | **795.** Drop the field, or call it "state at the last milestone". |
| 8 | WORKER-CONTRACT.md:328, :332 | "At claim" has no actor. The coordinator first acts at `adopt-create`. | **795.** |
| 9 | WORKER-CONTRACT.md:352-357 | There is no coordinator signal for "review rounds". | **795.** Drop the milestone or name its signal. |
| 10 | WORKER-CONTRACT.md:357 | Closeout runs only for a `MERGED` pull request, so the entry of an issue closed without a merge is never closed. | **795** (it is silent on this). |
| 11 | integration:observe/adapter.py:1-7; `tests/observe/test_render.py:325` (code-reality.md C5) | The observer is Orca-only by design. Showing entry fields there would add a file source and change a pinned design. | **795.** Move the display half to 718 or 706, or drop it. |
| 12 | 789 body lines 17, 20; 799; 793 | Entry writes outside the milestone list. 789's test ("exactly one new line") and 795's test ("exactly one per milestone") cannot both pass. | **Owner (Q5).** |
| 13 | 655 archive `docs/designs/orchestrator.md:558`; archive `common.py:146-147` | The archived schema requires `recommend` and `suggested` and stores links, against FR-80 (SPEC.md:263) and FR-46. | **The 655 side**, which is superseded. 795 should say it does not adopt the archived schema. |
| 14 | closeout.md:38; sc-closeout.md:155 | The key is `<owner>__<repo>__<issue number>`. 795 names no key, and a mismatch would give `none_found` every time. | **795.** |
| 15 | integration:`issue_watch/record.py:37`, :72 | The word "entry" is already used for watcher rows. | Note only: do not reuse the `Entry` name. |

## 4. Recommended changes to 795

### 4.1 Big changes

- **B1. Add a status line** at the top of "What was tried". New text: "Status (2026-12-02): parked by the owner on 2026-11-22 (716 comment: 'C8 ... and C14 ... are on hold until the owner asks for a daily report page or the report-entry writer stage (S15c) starts'). Issue 720 (restore the work report) was closed not planned on 2026-12-02, and owner ruling R38 (requirements.md:64) does not adopt the living work report. The content half below has no reader. Only `/sc:closeout` calls this command."
- **B2. Decide the fate (Q1).** I recommend closing 795 as not planned, the way 796, 803 and 805 were closed under R38. Then file a new issue titled **"Closeout: settle the work report entry step when no report surface is planned"**. Its options: drop the step, or map `surface_absent` to a non-escalating status. Changing closeout also touches settle.sh:1138-1140, its plugin copy (byte test, `test_closeout_command.py:135`), the test at `test_closeout_protocol.py:397-408`, `refs/settle.md` and sc-closeout.md 5.3 and U1.
- **B3. If the owner keeps 795, split it in two.**
  - (a) **"Coordinator: `report-entry --closed` command, entry store and key"**: the group, the command, the store folder, the key and the closeout contract.
  - (b) **"Coordinator: entry content and milestone writes (parked)"**: S02-F19, S07-F8, S08-F11 and the write side of S04-F33.
  - (a) is only useful if (b), or some other writer, creates entries.
- **B4. If kept, replace "remove" with "move".** Old text: "removes it when the issue closes" and "is gone after close". New text: "moves it to the closed folder; a repeat `--closed` prints `already_closed`; an unknown key prints `no_entry`". New Done-when: "no open entry remains, one closed entry exists, and a second `--closed` prints `already_closed`".
- **B5. Move the display half of S04-F33 out.** Old text: "the observer shows exactly the allowlisted ones". Move it to 718 or 706, or drop it. Keep the field list in 795 as a write-side rule.
- **B6. Close the milestone list.** Either add "issue body edited by another login" and "escalation recorded" as milestones, or say that escalations go to a separate record and that 789's entry line is dropped (Q5).

### 4.2 Small changes

- **S1.** Lines 6 and 7 and the Pick-up note: replace "(local files, not pushed)" with "(on `integration` since PR 835, commit `d0723cb4b`)".
- **S2.** Name the five fields: assignee, session ids, follow-up state, last-update time, and PR and CI state at the last milestone (rows.json:2115).
- **S3.** Main line, old: "the entry carries assignee, coordinator and worker links". New: "the entry stores the assignee login and the coordinator's and worker's `session_id` (FR-46); links are built when shown".
- **S4.** "at claim" becomes "when the coordinator adopts the claimed issue (`adopt-create`, WORKER-CONTRACT.md:332)". Map each milestone to its duty line in WORKER-CONTRACT.md:352-357, and drop "review rounds" or name its signal.
- **S5.** Add the key: `<owner>__<repo>__<issue number>` (closeout.md:38). Name the store folder.
- **S6.** Extend the `--closed` line: "`--key` and `--closed` alone are a complete call (sc-closeout.md:681; 674 F58); the word is the first word of the first stdout line and stderr is ignored; `report-entry --help` exits 0; `--closed` is a write (674 F56); closeout checks the merge first (PR 1046), so the command needs no merge check."
- **S7.** Add the naming conflict: "SPEC FR-26 and FR-62 and R38 name the group `coordinator`; merged closeout uses `orchestrator`. Owner picks (Q3)."
- **S8.** Research lines quoting SPEC.md:778 ("blocked until the skill is restored"): add that, under SPEC.md:786, FR-45, FR-46 and FR-48 "are dropped or rewritten" now that 720 is closed.
- **S9.** Cross-links to add: 720, R38, 771, 674, 789, 799, 793, 802, 718 D2, 989, 1053, 409, and 968 (the session-fact source).
- **S10.** The citation "lines 375 and 631" is correct on integration (Appendix A). Optionally write it as "section 5.3 and section 11, U1", because 1053 will shift the lines.
- **S11.** Name both copies of the consumer: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` (`cmd_entry` at :1097) and its plugin twin.
- **S12.** One line saying the 655 `WRITTEN` slot set and the archived `check.py` completeness rule are not adopted.
- **S13.** Name who closes the entry of an issue that closes without a merge.
- **S14.** Add checks:
  - Two milestone calls at once give one write.
  - A repeated call writes nothing.
  - The closeout `settle.sh entry` tests pass against the real command, replacing the fake (code-reality.md edits 4 and 5).

## 5. Open questions for the owner

- **Q1. What happens to 795?**
  - Close it as not planned: closeout's entry step is changed by a new issue (B2), and 718 D2 and 802 are retargeted.
  - Narrow it to the `--closed` command and store: closeout stops escalating, but it only ever sees `no_entry` unless something writes entries.
  - Keep it whole: un-park it, rewrite it against R38 and FR-46, and apply all of section 4.
- **Q2. Was the 2026-12-02 edit meant to un-park C14?**
  - Yes: record the date and channel in 795.
  - No: add the parked status line (B1).
- **Q3. Which command group name? (only if the command is kept)**
  - `orchestrator`: no change to merged code, but it departs from FR-26, FR-62 and R38.
  - `coordinator`: matches the plan and R38, and needs changes to settle.sh in both copies, the test fake, refs/settle.md, SKILL.md and sc-closeout.md.
  - `issue-pipeline`: reuses the built group that already holds the coordinator's commands, with the same change cost as `coordinator`.
- **Q4. If 795 closes, what does closeout's entry step do?**
  - Drop the step: three items to settle instead of four.
  - Report `none_found` or `not_applicable` when the surface is absent: the result stops being `partial`.
  - Keep escalating: no change, and every run stays `partial`.
- **Q5. What about entry writes outside the milestone list (789, 799, 793)? (only if kept)**
  - Add them as milestones: 795's Done-when changes.
  - Send them to a separate escalation record: 789's entry line and its test are dropped or retargeted.
- **Q6. Where does the observer display of entry fields go? (only if kept)**
  - 718: the dashboard displays what C14 writes.
  - 706: the observer reads entry files, which changes `observe/adapter.py` and its tests.
  - Drop it: nothing is displayed.
- **Q7. Which fields does the FR-80 allowlist hold? (only if display is kept)** Name the list, or keep the plan's default of "titles and links only" (SPEC.md:559).

## 6. Gaps and unverified points

- **Who made the 2026-12-02 edit.** Both 795 edits were made by the `ironbelly` account, which the owner and agents both use (design-conflicts.md labels the 716 parking note "recorded by an agent"). Whether that edit reflects an owner ruling is UNVERIFIED. Owner chat rulings are not visible to the analysts (issues-overlap-b.md).
- **Pull request coverage.** pr-window-1.md did not read review threads, triaged 59 pull requests by path only, and could not list PR 876's files because of the API ceiling. pr-window-2.md left two points UNVERIFIED: whether PR 1018 changed settle.sh:1145, and whether the `--audit-result` input in sc-closeout.md:681 is PR 1029's `settle.sh audit`. On integration, :1145 now reads the first line with a here-string.
- **Issue coverage, slice A.** issues-overlap-a.md did not read 27 issues beyond keywords and scanned only the newest 60 comments per issue. Hits in 555, 561, 562, 564 and 601-603 were not read line by line.
- **Issue coverage, slice B.** issues-overlap-b.md only keyword-scanned 12 C-items (782-788, 792, 794, 797, 800, 807). Whether 788, 801 and 808 mean the report entry is UNVERIFIED.
- **Design points.** design-conflicts.md marks as UNVERIFIED any coordinator signal for "review rounds", and owner approval of FR-26, FR-46, FR-48, FR-62 and FR-80 (they are plan rows, not owner answers).
- **Code points.** code-reality.md did not run `superclaude orchestrator --help` on integration. issues-overlap-a.md ran it on HEAD and got "No such command", and integration's main.py:559-600 registers no such group. Its "line 491" stale-reference lead was not checked. I confirmed only that `docs/designs/orchestrator.md` is not on integration; sc-closeout.md cites it at lines 458, 484 and 520 "on the 655 branch".
- **What I did not re-read myself.** The text of 718 D2, 799, 793, 788, 801, 808, 802, 771 and 989; the line numbers in `handoff.py` from PR 968; and the full findings file of PR 860. These rest on the analyst reports.
- **Codegraph.** Every analyst's index covered stale HEAD `e20e8cce6`, so all integration facts come from `git show` and `gh`, not the graph.

## Appendix A. Points the lead asked me to settle

1. **Line numbers. Settled: 795 is correct.** On integration, the first-word contract paragraph is at sc-closeout.md:375 and U1 is at :631. On HEAD `e20e8cce6` they are 374 and 629. issues-overlap-a.md read the stale checkout, so its proposed fix ("374 and 629") should not be applied.
2. **Parked status. Settled.** Issue 720 is CLOSED, stateReason NOT_PLANNED, closedAt 2026-12-02T04:59:43Z. The parking line, from the 716 comment by ironbelly at 2026-11-22T11:06:41Z: "Status note (owner decision, 2026-11-22): the work-report tool is parked and is not being restored now. Items C8 (the report-entry line) and C14 (report entry content) depend on it, so they are on hold until the owner asks for a daily report page or the report-entry writer stage (S15c) starts." 409 body line 115 says: "The report-entry work that would carry them (#716 item C14, #718 items D1 and D2) was parked by the owner on 2026-11-22." 795 was created on 2026-11-24, after the parking.
3. **R38 (requirements.md:64, the same on local and integration).** "Owner 2026-11-21 ... no element of Clay's orchestrator design for issue 655 ... is adopted ... (C) ... Clay's on-demand orchestrators, registry, ... living work report, read-only merge gate and flags are not adopted. ... Names stay coordinator and `/sc:coordinator`." Its status column reads "decided (nothing to build)".
4. **Group name. Confirmed.** The SPEC is at `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`, on integration and identical to the local copy. FR-26 at :228 reads "one verb group `superclaude coordinator` (... audit, report-entry, escalate, handback)". FR-62 at :319 reads "'coordinator' for the session role; 'orchestrator' only for Orca's layer ...". 795 and the closeout code use `orchestrator`. Unresolved, marked CONTRADICTION in section 3, row 3.
5. **Remove versus move. Confirmed as move.** integration:settle.sh:1138 probes `--help`, :1143 calls `--key "$key" --closed`, and :1148-1159 accept only `moved`, `already_closed` and `no_entry`. sc-closeout.md:362 quotes the 655 design: "moves the entry file to `orchestrated/closed/`".
