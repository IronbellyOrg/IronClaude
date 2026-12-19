# Issue 795 relevancy: design and architecture document conflicts

Slice: design and architecture documents (docs/designs, docs/architecture, WORKER-CONTRACT, closeout skill, owner decisions in issues 992, 716, 409).
Method: /sc:analyze --focus architecture --depth deep --format report. Report-only; no source edit, no commit, no GitHub write.
Analyst: design-conflicts. Run started 2026-12-02T17:03:29Z.

## 1. Documents read

**Base used.** This worktree's HEAD is `e20e8cce6` (2026-11-26). `origin/integration` is `347d0049d` (2026-12-02 11:52 -0500) and differs in 21 of the slice files (`git diff --stat HEAD origin/integration`). Every citation marked `integration:` below was read with `git show origin/integration:<path>`, so it reflects the current base, not this stale checkout. Citations without a prefix are files on disk in this worktree that the diff showed unchanged, or local untracked files.

Design and architecture documents (Glob of both folders, then picked by name and by a grep for `report-entry`, `report entry`, `work report`, `milestone`, `allowlist`, `recommend`, `suggested`):

- /home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/sc-closeout.md (read at `integration:`; sections 1.1, 1.3, 5.3, 5.6, 6, 11, 12, 12.2)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/orchestrator-mode.md (the #339 sweep design; grep only: its allowlist is the Orca read allowlist, not an entry-field allowlist)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher.md, issue-watcher-status-pipelines.md, issue-watcher-setup.md, issue-watcher-live-test.md, issue-pipeline-fu1.md (all at `integration:`, grep only: no report entry, no milestone list)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/sc-issue-command.md, sc-issue-claim-pipeline-flag.md (at `integration:`, grep only: `recommend` hits are `/sc:recommend`, not the entry field)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (at `integration:`, grep only: no report entry)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/user-guide/orchestrator-mode.md and docs/user-guide/observer.md (unchanged on integration; observer guide has no entry, allowlist or recommend term)
- The 655 orchestrator design, which is not on integration: `origin/clayphi/archive-orchestrator-655-20261120:docs/designs/orchestrator.md` (commit `d7d645ddd`, the archive tag `archive/pr-684-agent-work-report` named in issue 720), lines 44-49, 558, 574

Contract, skill and code:

- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md (at `integration:`; lines 42, 73, 276, 278, 326-362)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-closeout-protocol/SKILL.md, refs/settle.md, refs/result.md, scripts/settle.sh (at `integration:`)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/main.py (at `integration:`, lines 559-600: the registered command groups)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/observe/ (at `integration:`, grep for `allowlist|recommend|suggested|entry`: only fixture `entry` variables in `collector.py:118-123`, no entry-field display)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_closeout_protocol.py:396 (the fake `superclaude orchestrator report-entry`, found through codegraph)

Plan documents named by 795 (local, untracked, dated 2026-11-27 on disk):

- /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md (lines 62, 116, 180, 215, 228, 257, 259, 263, 319, 499, 500, 559, 778, 786)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/analysis/795-relevancy/issue-795-snapshot.md

GitHub (read-only, `--repo IronbellyOrg/IronClaude`): issue 795 (body snapshot plus its one comment), 716 (all six comments), 409 (body "Alignment decisions" section and all eleven comments), 992 (body and five comments, grep), and 720 (body, state and last comments), which the 716 parking comment points to.

## 2. Agreement / conflict table

Verdict words: **agree**, **conflict** (the two texts cannot both be built as written), **tension** (both can be built, but one undercuts the other or needs a ruling), **silent** (the document does not address the point). "655 archive" is `origin/clayphi/archive-orchestrator-655-20261120:docs/designs/orchestrator.md`, a design that is not on integration and whose report half was rolled back by PR 700 (SPEC.md:393).

### 2.1 Entry created at claim

| Document | file:line | What it says | Verdict | Which side should change, and why |
|---|---|---|---|---|
| 655 archive | orchestrator.md:44, :49 | Wave 3 "report entry" runs after wave 1 claim and wave 2 plan record; "an entry is added at claim, updated at milestones and removed at close". | agree | None. 795 copies this. |
| WORKER-CONTRACT | integration:WORKER-CONTRACT.md:328 | The watcher claims (`/sc:issue --claim ... --pipeline <level>`); the coordinator then owns the issue. At level `none` the claim creates no worktree and ends; the coordinator adopts it from `dispatch.json` and `issue-summary.md`. | silent (needs mapping) | 795. Under the current design the claim is run by a watcher-started session that ends after its comments, and every write is the coordinator's (WC-9, :42; :276-278). "At claim" has no actor today. 795 should say "when the coordinator adopts a claimed issue (at `adopt-create`, :332, or H6 at :341 for a handoff)", the first point where the coordinator acts on the issue. |
| SPEC | SPEC.md:215 (NFR-02), :259 (FR-48) | One writer per file; `report-entry` is the only writer of an entry file. | agree | None. |

### 2.2 Updated only at named milestones

| Document | file:line | What it says | Verdict | Which side should change, and why |
|---|---|---|---|---|
| 655 archive | orchestrator.md:574 | `report-entry-update.md` "at each milestone (plan done, blocked or asking, PR opened, review rounds summarized, PR ready, merged)"; "not updated on every message or CI change, and not hourly for an issue whose pull request is green and waiting". | agree | None. 795 S07-F8 and S08-F11 copy this list word for word. |
| WORKER-CONTRACT | integration:WORKER-CONTRACT.md:352 (Plan approval), :354 (Completion), :356 (Saved number and notice), :357 (Merge check) | The current coordinator duties already have one hook per milestone except one: the worker's plan `ask` with the plan hash (plan done), a worker `ask` or a `blocked` contract (blocked or asking), `result.md` with a `pull_request:` line (PR opened), the notice when every `gh pr checks` bucket is `pass` (PR ready), `branch-landed.sh` answering `MERGED` (merged). There is no coordinator hook for "review rounds": the review loop runs inside the worker's `/sc:pr-submit --monitor 3`. | silent (needs mapping) | 795. It names milestones from the 655 wave model, which is not the built design. It should map each milestone to the duty line above, and either drop "review rounds" or name the signal the coordinator reads for it (UNVERIFIED that any coordinator-visible signal exists today). |
| SPEC | SPEC.md (grep `milestone`: no hit) | The plan has no milestone list; rows.json S02-F19 "current plan: none found for the lifecycle rules". | silent | 795 is the only home of this rule; no change needed in SPEC unless 795 survives. |

### 2.3 Removed at close

| Document | file:line | What it says | Verdict | Which side should change, and why |
|---|---|---|---|---|
| sc-closeout design | integration:sc-closeout.md:362 | Quotes the 655 design (its lines 484, 520): `report-entry --key <key> --closed` "moves the entry file to `orchestrated/closed/`". | conflict (wording) | 795. Its "removes it when the issue closes" and Done-when "is gone after close" read as a delete. The closeout contract needs a closed entry to stay findable: a rerun must answer `already_closed`, not `no_entry` (sc-closeout.md:371-372; :427 row 3 "an entry already closed answers `already_closed`"). If the file is deleted, a rerun prints `no_entry` and closeout reports `none_found` for an issue that had an entry, a wrong final status. 795 should say "moved out of the open set into a closed folder" and change the Done-when to "no open entry remains and one closed entry exists". |
| sc-closeout design | integration:sc-closeout.md:368 | With `--issue-open` (done-check `not_done`, `unclear`, `no_verdict`, `reopened`) the entry is not closed and the command is not run; for `not_done` the coordinator continues the work and updates the entry (ruling 36). | agree | None. 795 closes at issue close, not at merge, which matches. |
| WORKER-CONTRACT | integration:WORKER-CONTRACT.md:357 | `/sc:closeout <PR>` runs only after the person's yes in chat, and only for a `MERGED` pull request; `CLOSED` and `NONE` are report-only. | tension | 795. An issue closed without a merge (closed by a person, or its PR closed unmerged) never reaches closeout, so its entry is never closed. The 655 archive covered this with a refresh that moved `closed_elsewhere` and `unassigned` entries (orchestrator.md:571, wave 5 Inputs; :1109, PR B row "closed or unassigned elsewhere"). 795 is silent; it should name who closes the entry of an issue that closes without a merge, or state that such entries stay open and are listed. |

### 2.4 The five fields, and links

| Document | file:line | What it says | Verdict | Which side should change, and why |
|---|---|---|---|---|
| 795 itself | issue-795-snapshot.md:14 vs :16 | "What to build" lists assignee, coordinator and worker links (or "no live session" with the reason) and a last-update time. S04-F33 says "the five fields" without naming them. The source row (rows.json:2117, quoting 655 ISSUE line 67) names them: "the assignee, the session links, the follow-up state, the last update, the PR and CI state". | conflict (internal) | 795. Its main line omits two of the five (follow-up state, PR and CI state) and adds "no live session with the reason". It should list the five fields once, by name. |
| 795 itself | issue-795-snapshot.md:16 vs :17 | A "PR and CI state" field, while S07-F8 forbids an update on a CI change. | tension (internal) | 795. A CI field written only at milestones is stale between them by design. Either drop CI state from the entry (the observer and sweep read CI live) or say the field is "CI state at the last milestone". |
| SPEC | SPEC.md:257 (FR-46) | "store only `session_id` in entry files". | conflict with 795:14 | 795. Its "What to build" says the entry "carries ... coordinator and worker links", which contradicts FR-46 and 795's own Watch out (:29-30). It should say the entry stores the coordinator's and the worker's `session_id`, and links are derived at render time. |
| 655 archive | orchestrator.md:558 | The entry's slot set is every slot of `WRITTEN` (`state`, `next`, `what`, `state_text`, `done`, `todo`, `happened`, `recommend`, `needs`, `how`), plus `suggested` and `priority_why`, plus a `session_status` map; fixed fields include "the orchestrator id with its session link, the worker's session link"; `report-entry` refuses an entry that lacks a part (`check.py template_problems`). | conflict | 655 side, which is superseded: the report skill is not restored (issue 720, closed not planned 2026-12-02) and 716's backlog review says to keep "retained engineering requirements distinct from rejected architecture" (716 comment 2026-11-24, step 1). 795 should say in one line that it does not adopt the 655 `WRITTEN` slot set or its `check.py` completeness rule. |
| sc-closeout design and SPEC | integration:sc-closeout.md:155; SPEC.md:180 row 10; 655 archive orchestrator.md:558 | Entry key: closeout's `--entry-key` defaults to `<owner>__<repo>__<issue number>`. SPEC: file `<report_state_dir>/<repo-key>__<N>.json`. 655: `.dev/coordinator/orchestrated/<key>.json`. | silent (in 795) | 795. It names neither the key nor the folder. If the key differs from closeout's default, every closeout gets `no_entry` (`none_found`) for an entry that exists. 795 should fix the key to closeout's default and name the state folder. |

### 2.5 Owner allowlist for what the observer shows

| Document | file:line | What it says | Verdict | Which side should change, and why |
|---|---|---|---|---|
| SPEC | SPEC.md:263 (FR-80), :116 (OA-17a, HYBRID, 72%), :500 (S16 "owner fills the FR-80 allowlist and cap"), :559 (open: "observer allowlist fields, cap value, whether `how` may show"; default "titles and links only until `report-entry` exists") | Observer shows entry fields only from an owner-named allowlist, each through `sanitize()`, block fields length-capped. | agree, but gated | None in the documents. 795's Done-when "the observer shows exactly the allowlisted ones" cannot be met until the owner names the list; 795 should name that owner decision as a blocker. |
| Observer code | integration:src/superclaude/cli/observe/ (grep) | The built observer reads no entry file and has no field allowlist. | silent | 795. Its Done-when needs observer code (read entries, apply the allowlist, sanitize, cap) that 795 does not list in "What to build". Either add it or move the display half to #718 or #706. |
| Issue 409 | body, "Still open" item 1; "Decided" item 3 | Where the observer gets its facts is still open (#706 items 1-4); #727 puts an architecture and storage evaluation (a per-project database) first. The report-entry work that would carry summaries was "parked by the owner on 2026-11-22". | tension | 795. Entry files as the observer's source pre-empt the open #727 storage choice. 795 should say the display half waits for #706 item 1 and #727's storage evaluation. |

### 2.6 No `recommend` or `suggested` fields

| Document | file:line | What it says | Verdict | Which side should change, and why |
|---|---|---|---|---|
| SPEC | SPEC.md:263 (FR-80) | Never show `recommend` or `suggested` (model-written, `skills/agent-work-report/scripts/common.py:139-141`); `how` hidden until reviewed. | agree, 795 is stricter | None. FR-80 forbids showing them; 795 (:30) also keeps them out of the template. Stricter is compatible. The reason (the report skill writes them) no longer applies on integration because the skill is not restored (720). |
| 655 archive | orchestrator.md:558 | `recommend` is a required `WRITTEN` slot and `suggested` is required when priority is Unset. | conflict | 655 side (superseded; see 2.4). |
| Issue 409 | body, "Decided" item 2 | Read-only recommendation text on the dashboard is allowed "in direction", a reading of the owner's 2026-11-22 ruling, "not a separate owner answer about recommendation text; the owner can overrule it". | tension | Neither now. FR-80 bans model-written recommendation fields; 409 item 2 allows recommendation text in direction. They meet when #727 builds a recommendation view. 795 should keep the ban and cite FR-80 as its source; the owner rules if the two meet. |

### 2.7 `superclaude orchestrator report-entry` and creating the `superclaude orchestrator` group

| Document | file:line | What it says | Verdict | Which side should change, and why |
|---|---|---|---|---|
| sc-closeout design | integration:sc-closeout.md:66 (D10), :369-370 | The entry is settled only through `superclaude orchestrator report-entry --key <key> --closed`. | agree | None. |
| Closeout skill | integration:SKILL.md:21; integration:settle.sh:1138, :1143; tests/skills/test_closeout_protocol.py:396 | The merged script probes `superclaude orchestrator report-entry --help` and calls the verb by that exact name; a test fake pins it. | agree | None. |
| CLI | integration:src/superclaude/cli/main.py:559-600 | Registered groups: eval, swarm, recommend, init-lite, reflect, issue-watch, issue-pipeline, sweep, review, observe, estimate. No `orchestrator` and no `coordinator` group. | agree with 795's 2026-12-02 note | None. 795's statement that the group does not exist holds on integration. |
| SPEC | SPEC.md:228 (FR-26), :319 (FR-62) | FR-26: "one verb group `superclaude coordinator` (wake-check, ..., audit, report-entry, escalate, handback)". FR-62: "coordinator" for the session role; "orchestrator" only for Orca's layer, the parent-session sense, quoted titles and "orchestrated issue flow". | conflict | Owner decision. Merged code (closeout) and 795 say `superclaude orchestrator`; the unification plan says `superclaude coordinator`. A third reading is the built `superclaude issue-pipeline` group, which already holds the coordinator's verbs (integration:WORKER-CONTRACT.md:328 "The CLI verbs named here are the `superclaude issue-pipeline` group"). Changing the name later costs one probe string in `settle.sh`, its test fake and two docs. Recommendation: keep `superclaude orchestrator` (the only name in merged code and tests) unless the owner applies FR-62; 795 should record the FR-62 conflict so the builder does not have to discover it. |
| Issue 720 | body, "Trigger" (b) | "stage S15c (the build of `superclaude orchestrator report-entry`, issue 716 items C14 and C8)". | agree | None. |

### 2.8 The `--closed` first-word contract

| Document | file:line | What it says | Verdict | Which side should change, and why |
|---|---|---|---|---|
| sc-closeout design | integration:sc-closeout.md:370-375, :631 (U1) | First stdout word `moved`, `already_closed` or `no_entry`, exit 0; anything else or a non-zero exit is `escalated why=entry_command_failed`. U1: "not yet written anywhere". | agree | None. 795's citations "lines 375 and 631" are correct on integration (on this stale checkout they are 374 and 629). |
| Closeout script | integration:settle.sh:1143-1162 | Reads the first word of the first stdout line, ignores stderr, needs `rc == 0`. | agree | None. 795 should add that the word must be on the first line of stdout and that stderr is ignored, so a builder does not print a banner first. |
| sc-closeout design | integration:sc-closeout.md:681 (12.2 row 2) | The 655 wave 8 call added `--audit-result` and `--closeout-result` to an already-closed entry; "the verb has to accept the skill's call without them". | silent (in 795) | 795. It should state that `--key` and `--closed` alone are a complete call. Whether the verb also takes result inputs is open, because 655 wave 8 is not the built design. |
| sc-closeout design | integration:sc-closeout.md:656 | Until the verb exists, every hand run ends `partial` with the entry item escalated: "truthful, and noisy by design". | tension | 795 or closeout. With the report skill not restored (720), no reader of entry content exists, but every closeout still escalates the entry item. Either 795 builds the verb, or closeout is changed to treat an absent report surface as `none_found`. That choice is the owner's (see section 3). |

### 2.9 Overall relevance (from this slice)

The `--closed` verb half of 795 has one live consumer: `/sc:closeout`, merged, which escalates `surface_absent` on every run until the verb exists (integration:sc-closeout.md:656; integration:settle.sh:1138-1140). The entry-content half (create at adoption, milestone updates, five fields, observer allowlist) has no live reader: the work report was its reader and is not restored (720 closed not planned 2026-12-02), and the observer reads no entries and waits on open storage decisions (409 "Still open" item 1). SPEC.md:786 says that when the report skill is not restored, "FR-45, FR-46 and FR-48 are dropped or rewritten against a new report skill", and FR-46 and FR-48 are what 795 rests on (snapshot :25-27).

## 3. Owner decisions that bind 795

Authority labels follow issue 992's rule (992 body, "Each premise carries one authority label"): only an owner answer, owner ruling or owner direction counts as decided.

| # | Source | Quote | Label | Effect on 795 |
|---|---|---|---|---|
| O1 | Issue 716, comment by ironbelly, 2026-11-22T11:06:41Z | "Status note (owner decision, 2026-11-22): the work-report tool is parked and is not being restored now. Items C8 (the report-entry line) and C14 (report entry content) depend on it, so they are on hold until the owner asks for a daily report page or the report-entry writer stage (S15c) starts." | Owner decision, recorded by an agent | 795 (C14) is on hold. Two release triggers: a daily page request, or S15c starting. |
| O2 | Issue 720, closing comment by ironbelly, 2026-12-02T04:59:42Z (state NOT_PLANNED) | "Closed as not planned, on the owner's typed instruction (2026-12-02). The 2026-11-21 decision stands: the work-report skill is not restored. ... Issues 716 and 718 still list report items that depended on this restore; they are not changed here." | Owner instruction | The work report, the reader of entry content, will not come back. By SPEC.md:786 ("No: FR-45, FR-46 and FR-48 are dropped or rewritten against a new report skill"), the requirements 795 rests on (FR-46 storage, FR-48 single writer) must be dropped or rewritten. 795 was not updated after this closure (720's comment says so). |
| O3 | Issue 720 body, "Trigger" and step 3 | Trigger (b): "stage S15c (the build of `superclaude orchestrator report-entry`, issue 716 items C14 and C8) is about to start"; living half "restore it only together with the writer, with entries storing only `session_id` and links derived at render (second half of FR-46), and no `recommend` or `suggested` text shown (FR-80)". | Issue text the owner closed; no longer an active plan | Historical support for 795's `session_id` and no-`recommend` rules and for the `superclaude orchestrator` name; it no longer schedules anything. |
| O4 | Issue 716, comment by ironbelly, 2026-11-24T20:53:53Z | "Determine the current full handoff process before anything else is adopted. Watcher should be purely on the programmatic side ... throws information coordinator needs at the coordinator." | Owner direction | 795's trigger points must come from the current handoff process (WORKER-CONTRACT issue pipeline duties, :326-362), not from the 655 wave model. See 2.1 and 2.2. |
| O5 | Issue 409 body, "Decided" item 3 (rechecked 2026-11-27) | "Plain-English summaries, issue and PR links and named stages come first in the coordinator and sweep report; Fleet Quilt and Decision Desk come later ... (Q19, owner, 2026-11-15). The report-entry work that would carry them (#716 item C14, #718 items D1 and D2) was parked by the owner on 2026-11-22." | Owner answer (Q19) plus the O1 parking | Per-issue summaries go to the coordinator and sweep report first, not to entry files. |
| O6 | Issue 409 body, "Decided" item 2 and "Still open" item 1 | Dashboard read-only rule relaxed toward a two-way platform (#727), "a reading of that ruling, not a separate owner answer about recommendation text". The observer's fact source is still open; #727 puts a storage evaluation (a per-project database) first. | Owner ruling 2026-11-22 (as read by an agent); item 1 open | The observer-display half of 795 waits for #706 item 1 and #727. The `recommend` ban (FR-80) is not an owner answer. |
| O7 | sc-closeout design header, rulings 36 and 37 (integration:sc-closeout.md:24) | A `not_done` verdict hands back to the orchestrator; "Ruling 37: Clay approves this spec with ruling 36." | Clay's rulings (collaborator, not the owner) | The entry of a not-done issue stays open (integration:sc-closeout.md:368). 795 already agrees. |

Not owner decisions (plan items; their owner approval is UNVERIFIED in this slice): FR-26 (`superclaude coordinator` group), FR-46, FR-48, FR-62 (naming), FR-80 (allowlist, no `recommend`), all in the local, unpushed SPEC.md. Issue 992 holds no decision about report entries; grep of its body and five comments for `report-entry`, `report entry`, `work report`, `superclaude orchestrator`, `entry allowlist`, `milestone`, `#795` and `issue 795` counted 0 matching lines.

## 4. Suggested edits to 795

Report-only: none of these was made. Each is text for the issue body, given in the order a reader meets it.

1. **Split the issue in two, or mark the halves.** (a) The `--closed` verb and the `superclaude orchestrator` group: a live consumer exists (`/sc:closeout`, which escalates `surface_absent` on every run, integration:sc-closeout.md:656). (b) Entry content, milestone updates and the observer allowlist: no reader exists after issue 720 closed (O2). Add a status line under "What was tried": "Issue 720 was closed not planned on 2026-12-02 (owner): the work report is not restored. Half (b) has no reader; by SPEC.md:786 its FR-46 and FR-48 basis must be dropped or rewritten. Half (a) still serves `/sc:closeout`."
2. **Ask the owner one question before any build:** build the verb (half a), or change closeout to treat an absent report surface as `none_found` and close 795? Yes, build: 795 shrinks to half (a). No: closeout's entry item stops escalating, and 795 closes as not planned. (This is the decision in 2.8, last row.)
3. **"What to build", the links.** Replace "the entry carries assignee, coordinator and worker links" with "the entry stores the assignee login and the coordinator's and worker's `session_id` (FR-46); links are built at render time". Removes the contradiction with the Watch out lines (2.4).
4. **Name the five fields once:** assignee, session ids (coordinator, worker; or "no live session" with the reason), follow-up state, last-update time, and either drop "PR and CI state" or call it "PR and CI state at the last milestone" (2.4, rows 1-2).
5. **Replace "at claim" with "when the coordinator adopts a claimed issue (`adopt-create`, WORKER-CONTRACT.md:332)"** and map each milestone to its duty line: plan done = plan `ask` (:352); blocked or asking = worker `ask` or `blocked` contract; PR opened = `result.md` `pull_request:` (:354); PR ready = all-pass notice (:356); merged = `MERGED` from the merge check (:357). Drop "review rounds" or name its signal (2.2).
6. **Replace "removes it" and "is gone after close" with "moves it to the closed set"**, and change the Done-when to "no open entry remains and one closed entry exists; a second `--closed` prints `already_closed`" (2.3, row 1).
7. **Add: who closes the entry of an issue closed without a merge** (closeout never runs for it; integration:WORKER-CONTRACT.md:357) (2.3, row 3).
8. **Fix the key and folder:** key `<owner>__<repo>__<issue number>`, equal to closeout's `--entry-key` default (integration:sc-closeout.md:155), and name the state folder (SPEC.md:180 row 10) (2.4, last row).
9. **Contract details for the `--closed` line:** the word is the first word of the first stdout line, stderr is ignored, exit 0; `--key` and `--closed` alone are a complete call (integration:settle.sh:1143-1162; integration:sc-closeout.md:681).
10. **Record the naming conflict:** "SPEC FR-26 and FR-62 name the group `superclaude coordinator`; the merged closeout script and its test use `superclaude orchestrator`. The owner picks; changing later touches `settle.sh`, its test fake and two docs." (2.7, SPEC row.)
11. **Move the observer half** ("the observer shows exactly the allowlisted ones") to #718 or #706, or list the observer code it needs; name the owner's FR-80 allowlist and #727's storage evaluation as blockers (2.5).
12. **Say that the 655 `WRITTEN` slot set and its `check.py` completeness rule are not adopted** (2.4, 655 row; 2.6, 655 row).

## 5. Codegraph

Codegraph: index_state=fresh, checked_at=2026-12-02T17:03:29Z; degraded: none

Notes on the line: `access: mcp`. The index belongs to this worktree's HEAD (`e20e8cce6`, 2026-11-26), which is behind `origin/integration`; every integration fact above was read with `git show`, not from the graph. Two lookups were made (`codegraph_search report_entry`, `codegraph_search orchestrator` kind function); both returned rows, and the one cited (tests/skills/test_closeout_protocol.py:396) is the fake `superclaude orchestrator report-entry`. Shell scripts are not in the index's language list, so `settle.sh` was read from git. This slice is design documents, so most evidence is text read with Read, Grep and `git show`.
