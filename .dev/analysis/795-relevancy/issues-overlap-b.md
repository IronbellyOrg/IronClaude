# Issue 795 relevancy: overlap with open issues 701 and above (slice B)

- Analyst: issues-overlap-b
- Command: /sc:analyze (focus architecture, depth deep, format report)
- Subject: issue 795 (Coordinator C14: report entry content, milestones-only updates, removal at close)
- Repo: IronbellyOrg/IronClaude (read-only `gh` calls, all with `--repo IronbellyOrg/IronClaude`)
- Run started (UTC): 2026-12-02T17:03:20Z

## 1. Slice covered

- **Scanned:** 129 open issues numbered 701 and above, excluding 795 (`gh issue list --state open --limit 1000`, run 2026-12-02T17:03Z). Every title was triaged. Five exact-phrase searches (`superclaude orchestrator`, `report-entry`, `report entry`, `work report`, `superclaude coordinator`) over open issues returned only 706, 716, 717, 718, 719, 771, 776, 789, 793, 802 in this slice; all were read.
- **Read in full (body and all comments):** 716 (parent), 718, 789, 793, 802, 939, 989, 1053, 1082 (all required, all OPEN), plus 706, 771 and 720 (720 is CLOSED, not in the open list, but it is the restore issue 716 and 718 hang C14 on).
- **Read in part:** 717 (its copy of the joint review, lines 176-198), 719 (body, Done-when, review comment), 761 (gap table and the 2026-12-02 closeout comment), 727 (dependency section), 776 (only hit: a link to 720).
- **C-items of 716:** found from 716 body lines 14-386 and the titles "Coordinator C1" to "C27" (issues 782 to 808). All 27 were fetched with comments. Read in full: 789 (C8), 793 (C12), 802 (C21), plus the item sections of 791 (C10), 799 (C18), 801 (C20), 808 (C27) and the closing comment of each closed one (790, 796, 798, 803, 804, 805, 806). The other open C-items (782-788, 792, 794, 797, 800, 807) were keyword-scanned for entry, report, milestone, observer, dashboard and allowlist text; the hits are quoted in section 2. Not read line by line: UNVERIFIED that they hold no other entry write.
- **Code and design checked:** `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037-1060` (entry step), `src/superclaude/cli/main.py:559-596` (command groups, no `orchestrator`; same on `origin/integration`), `docs/designs/sc-closeout.md` on `origin/integration` 347d0049d (lines 66, 362, 369-375, 631), `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64` (owner ruling R38).
- **Issue 795 itself:** the body on GitHub equals the snapshot (`diff` empty); last edited 2026-12-02T16:57:46Z by the owner account; one comment (findings-file pointer, PR 860); no cross-reference events in its timeline.

## 2. Issue 716 C-items and their relation to 795

716's joint review puts C14 in phase 2, "one cluster that must be built together" with C3, C5, C7-C15, C19, C25, C27 (716 body, "How the items relate" point 2). Its 2026-11-22 owner comment parks C14 and the entry line of C8 until #720's trigger; its 2026-11-24 backlog comment step 3 repeats that.

| Item | Issue | State | Relation to 795 | Evidence |
|---|---|---|---|---|
| C1 skill layout | 782 | OPEN | Adjacent: S04-F10 asks every output file, "entry" included, to be written stub-first. 795's entry writer must follow it. | 782 item C1, row S04-F10 |
| C2 STOP codes | 783 | OPEN | None found (keyword scan). | - |
| C3 return contract | 784 | OPEN | None found (keyword scan). | - |
| C4 Orca skill load | 785 | OPEN | None found. | - |
| C5 Run lifecycle | 786 | OPEN | None (mentions observer read-only rule only). | 786 Watch out |
| C6 Orca verb list | 787 | OPEN | None found. | - |
| C7 worker start | 788 | OPEN | Adjacent: "the second failure writes an escalation entry". Not in 795's milestone list. | 788 Done-when |
| C8 body hash | 789 | OPEN | **Dependency and conflict.** S05-F18 adds "one line to that issue's work-report entry" on a body edit by another login. That write needs 795's writer, and it is not one of 795's milestones. Both parked together (716 comment 2026-11-22). | 789 item C8: S05-F18, its Done-when, its Watch out |
| C9 handoff template | 790 | CLOSED 2026-12-01 (PR 1029) | None. | 790 closing comment |
| C10 check-in, hourly pass | 791 | OPEN | Adjacent: lists C14 as related; 795 forbids an entry write on an hourly timer, so the hourly pass must write nothing to the entry unless a milestone fires. | 791 "Related items" line |
| C11 worker_done | 792 | OPEN | None found. | - |
| C12 playbook | 793 | OPEN | **Partial overlap.** S14-F14 "records a named state for it in the issue's entry" for an exited or silent worker. 795's "blocked or asking" milestone covers only part of that. | 793 row S14-F14 |
| C13 decision gates | 794 | OPEN | None (allowlist there is the sweep's, not the entry's). | 794 row S06-F5 |
| C15 plan request | 796 | CLOSED 2026-11-24, not relevant (R38) | None now. | 796 closing comment |
| C16 merge gate | 797 | OPEN | None found. | - |
| C17 merge-safety files | 798 | CLOSED, merged into 797 | None. | 798 closing comment |
| C18 hand-back rounds | 799 | OPEN | **Partial conflict.** S07-F35: "one escalation line in the issue's entry" for a failed re-plan or unusable worktree, not a 795 milestone. | 799 item section |
| C19 settle worker | 800 | OPEN | None found. | - |
| C20 limits | 801 | OPEN | Adjacent: "a held entry naming row 5", "an entry naming row 8". Whether this is the report entry or a separate escalation entry is not stated: UNVERIFIED. | 801 item section |
| C21 text hygiene | 802 | OPEN | **Dependency.** Its Done-when feeds `report-entry` a text with dashes and a token-shaped string. It cannot pass until 795 ships `report-entry`. | 802 Done-when |
| C22 tiers | 803 | CLOSED, not relevant (R38) | None. | 803 closing comment |
| C23 repo overview | 804 | CLOSED, not relevant | None. | 804 closing comment |
| C24 spec home | 805 | CLOSED, not relevant (R38) | Note: its revive rule says "no FR-2 or FR-19 while the report is parked". | 805 closing comment |
| C25 template tests | 806 | CLOSED, merged into 782 | Adjacent: 795's S04-F33 writes "through the template"; 782 now carries "every writing step names a template". | 806 closing comment |
| C26 build process | 807 | OPEN | Applies to every coordinator PR, 795's included. | 716 review point 2 |
| C27 capped notice | 808 | OPEN | Adjacent: it acts "after an escalation entry is written". If escalation entries live in the report entry, this is one more non-milestone write. UNVERIFIED which entry is meant. | 808 item section |

Seven of 27 C-items are closed (790, 796, 798, 803, 804, 805, 806). Three closures (796, 803, 805) cite owner ruling R38 by name; 804 cites the rejected registry repository. 795 has not been put through that same test (section 3, row 1).

## 3. Overlaps found

Severity is by consequence for 795: **Blocking** means correcting it changes whether or how 795 is built.

| # | Issue | What it asks | 795 part touched | Kind | Severity | Evidence |
|---|---|---|---|---|---|---|
| 1 | Owner ruling R38 (not an issue; cited by 796, 803, 805) | "no element of Clay's orchestrator design for issue 655 ... is adopted"; clause C lists "living work report" among the parts not adopted; "Names stay coordinator and `/sc:coordinator`". | All of 795: its entry files are the "living report of one entry file per held issue" (720 body, first paragraph). Also the 2026-12-02 line that creates a `superclaude orchestrator` command group, against "Names stay coordinator". Caveat: R38 is dated 2026-11-21, 795 was filed 2026-11-24 and the owner account edited it on 2026-12-02, so the owner may mean to keep a narrower writer; no recorded ruling says so (UNVERIFIED). | **Conflict** | Blocking (Decision) | `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64` |
| 2 | 720 (CLOSED not planned 2026-12-02, owner's typed instruction) | Restore the work-report skill. Closed: "the work-report skill is not restored". | The gate in 716's review point 4 and 716's 2026-11-22 comment ("on hold until ... #720"). That trigger can now never fire; 795 needs a new basis or a drop. | **Dependency (now void)** | Blocking (Decision) | 720 last comment; 716 comment 2026-11-22 |
| 3 | `/sc:closeout` (merged code, not an issue) and 1053 | Closeout calls `superclaude orchestrator report-entry --key <key> --closed` and needs first word `moved`, `already_closed` or `no_entry`. Design says `--closed` "moves the entry file to `orchestrated/closed/`". | 795 "removes it when the issue closes" / "is gone after close". | **Conflict (wording)** | Blocking (Decision): a builder who deletes the file cannot later answer `already_closed`, so a repeat closeout would print `no_entry`. | `settle.sh:1037-1060`; `sc-closeout.md:362`, `:369-375`, `:631` (integration) |
| 4 | Closeout default key | Entry key default is `<owner>__<repo>__<issue number>`. | 795's `--key <key>` names no format. | **Partial (missing contract)** | Medium | `docs/user-guide/orchestrator-mode.md:90` (integration); `src/superclaude/commands/closeout.md:38` (integration) |
| 5 | 771 (OPEN) | Wire `/sc:closeout` into the coordinator's finish. | 795's `--closed` contract: 771 decides who triggers closeout; 795 supplies the command closeout calls. | **Adjacent** | Medium | 771 body (Problem Statement, closeout bullet) |
| 6 | 718 D2 (OPEN, parked) | Entry shows assignee, coordinator and worker links, or "no live session" with a reason. | S02-F19 (entry content). | **Duplicate (content)**; 716 review point 3 already says build content once in C14, D2 only adds display. | Medium | 718 item D2; 718 review point 3; 718 backlog comment step 3 |
| 7 | 718 D1 (OPEN, parked) | Daily run skips issues that have an entry. | Entry existence (S08-F11). | **Adjacent; moot** since 720 closed (no daily run in IronClaude). | Note | 718 item D1; 720 last comment |
| 8 | 706 (OPEN) | Observer item 3: "Issue and pull request links per session"; item 5: open a session. | S04-F33 "the observer shows exactly the allowlisted ones" and S02-F19 links. | **Partial / home question.** 706 builds observer links from the sweep, not from entry files; nothing in 706 reads entry files. S04-F33's display half has no live home once 718 D1/D2 are parked. | Medium | 706 items 3, 5; 706 backlog comment, Dependencies ("#718 is not a required predecessor") |
| 9 | 789 C8 (OPEN) | One entry line on a body edit by another login. | S07-F8 / S08-F11 "only at named milestones". | **Conflict** (non-milestone write) and **dependency** (needs the writer). | Blocking (Decision): the Done-when "exactly one per milestone" and C8's "entry gains exactly one new line" cannot both pass unless the list names body edits. | 789 S05-F18 and its Done-when; 795 Done-when |
| 10 | 799 C18, 793 C12, 788 C7, 801 C20, 808 C27 (OPEN) | Escalation lines or named states written "in the issue's entry". | Milestone list. | **Partial conflict** (same pattern as row 9; only "blocked or asking" partly covers them). Whether 788/801/808 mean the report entry or a separate escalation record is UNVERIFIED. | Medium | 799 S07-F35; 793 S14-F14; 788, 801 and 808 Done-when lines |
| 11 | 802 C21 (OPEN) | Dash and secret check, tested through `report-entry`. | The writer itself. | **Dependency** (802 after 795). | Medium | 802 Done-when |
| 12 | 791 C10 (OPEN) | Hourly status pass per worker. | S07-F8 "never on ... an hourly timer". | **Adjacent** (consistent if the pass writes no entry). | Note | 791 item section |
| 13 | 989 (OPEN) | On-disk ledger of unresolved owner questions, closed only by an owner answer. | 795 milestone "blocked or asking". | **Adjacent**: two stores could both record the same ask. Cross-link so the entry points to the ledger instead of copying the question. | Medium | 989 Proposed Solution, Acceptance Criteria |
| 14 | 719 (OPEN) | Page-server security fix on the archived report skill. | None directly; it gated only the restore (720), now not planned. | **Adjacent; gate now moot for 795.** | Note | 719 "Relevant files"; 720 last comment |
| 15 | 1053 (OPEN) | Closeout docs and a missing `entry --match differs` test; adds `not_merged` rows to `sc-closeout.md` section 5.3. | The two line numbers 795 cites (375, 631). | **Adjacent**: line numbers will drift if 1053 lands first; cite "section 5.3" and "section 11, U1" instead. | Note | 1053 Done when 3 |
| 16 | 939, 1082, 1022 (OPEN) | Sweep output size; coordinator starts sessions for guarded workers; flaky closeout test. | None. | **No relation** (939's "report" is the sweep report; 1082 is session launching; 1022 is an unrelated closeout test). | - | 939 and 1082 read in full; 1022 keyword scan only |

Triaged by title, no relation to 795 found: the watcher W-items (812-823, 1062), review-panel and review-engine items (992-1011, 1040-1043), complexity evaluator (991-996), branch protection (702, 825, 837, 839), unattended modes (733, 734, 1077), dashboard vote and roadmap (726, 727: 727's dependency section names 718 as context only), and the rest of the list. Search coverage is the five phrase searches in section 1; an issue that describes the entry in other words would be missed: UNVERIFIED.

## 4. Ordering dependencies

1. **First, an owner ruling on 795 against R38** (section 3, rows 1 and 2). The old gate (restore of the report skill, #720) is closed as not planned, so "parked until #720's trigger" in 716's 2026-11-22 comment no longer names any event that can happen. Until the owner rules, nothing below should start.
2. **If kept, 795 lands before:** 802 (C21: its test calls `report-entry`), the entry line of 789 (C8, S05-F18), the entry writes of 799 (C18, S07-F35) and 793 (C12, S14-F14), and 718 D2 (display only, 716 review point 3). Each of those writes either becomes a named milestone in 795 or moves to another record.
3. **795 and 771 have no hard order.** Closeout already calls the command and today prints `ENTRY escalated ... why=surface_absent` (`settle.sh:1037-1039`); 795 makes that step work whoever triggers closeout (771). 771 does not need 795 to land.
4. **1053 can land either side of 795.** It edits `docs/designs/sc-closeout.md` section 5.3, so 795 should cite sections, not line numbers.
5. **Phase position:** 716's review keeps C14 in phase 2 with C1 (782) first; 782 now also carries the template-naming test from closed 806, which 795's "through the template" rule must satisfy (806 closing comment).
6. **No order with:** 939, 989, 1082, 1022, 706 (706 explicitly does not depend on 718: 706 backlog comment, Dependencies).

## 5. Suggested edits to 795

Recommendations only; nothing was written to GitHub.

1. **State the basis after R38 and #720** (owner decision). Add one line under "What was tried": R38 (2026-11-21) does not adopt Clay's living work report, and #720 was closed as not planned on 2026-12-02. Then either (a) narrow 795 to the one consumer that exists today, the closeout contract (`--closed` with its first-word reply) plus the smallest entry file that contract needs, with the owner's ruling recorded, or (b) close 795 as no longer relevant like 796, 803, 805, and change `/sc:closeout` to drop the entry step instead. Without this line a builder follows parts R38 rejects.
2. **Replace "removes it at close" with the closeout meaning.** The design says `--closed` "moves the entry file to `orchestrated/closed/`" (`sc-closeout.md:362`, integration). Write: "at close the entry moves to the closed folder; a repeat `--closed` prints `already_closed`; an unknown key prints `no_entry`". Change the first Done-when from "is gone after close" to "is no longer in the live folder and is in the closed folder".
3. **Name the key format:** `<owner>__<repo>__<issue number>`, the closeout default (`src/superclaude/commands/closeout.md:38`, integration).
4. **Settle the command name with R38.** R38 says "Names stay coordinator and `/sc:coordinator`", while closeout hard-codes `superclaude orchestrator report-entry` (`settle.sh:1037`, `:1042`). Either the owner accepts `orchestrator` as the CLI group name, or 795 builds `superclaude coordinator report-entry` and the same change updates `settle.sh`, `refs/settle.md:99` and `docs/designs/sc-closeout.md`. One sentence in 795 should say which.
5. **Make the milestone list closed and complete, or move the extra writes out.** Today 789 (C8 body-edit line), 799 (C18 escalation line), 793 (C12 named state) and possibly 788, 801, 808 write into "the issue's entry" outside 795's list. Either add "issue body edited by another login" and "escalation recorded" as milestones, or state that escalations go to a separate escalation record and 789's line is dropped. Otherwise 795's Done-when ("exactly one per milestone") and 789's ("gains exactly one new line") conflict.
6. **Move or drop the display half of S04-F33.** "The observer shows exactly the allowlisted ones" has no live home: 718 D1/D2 hang on the closed #720, and 706 builds observer links from the sweep, not from entry files. Keep the allowlist field list in 795 (it is a write-side rule) and move the display test to 706 or drop it.
7. **Cite sections, not lines,** for the closeout design: "section 5.3" and "section 11, U1" instead of "lines 375 and 631" (1053 will shift them; the current integration lines are 369-375 and 631).
8. **Cross-links to add** under "Relevant files and links": #720 (closed, not planned), R38 (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64`), #771 (who triggers closeout), #802 (tests through `report-entry`), #789 (writes into the entry), #799 and #793 (entry writes), #718 D2 (display of the same content), #989 (owner-question ledger, so "blocked or asking" points at it rather than copying the question), #1053 (edits the closeout section 5.3 table).
9. **Parts that belong in a sibling issue:** the S04-F33 display test (to 706, or drop); the S02-F19 link rendering (stay with 718 D2, which already says it only displays C14's content); everything else stays in 795.

## 6. Codegraph

Codegraph: index_state=fresh, checked_at=2026-12-02T17:03:20Z; degraded: none

The target is GitHub issues, not code, so no graph lookup was needed; the few code facts were read with Grep, Read and `git show origin/integration:<path>`. This checkout's HEAD is e20e8cce6 (2026-11-26); every closeout citation marked "integration" was read from `origin/integration` 347d0049d (fetched 2026-12-02). `src/superclaude/cli/main.py` has no `orchestrator` group on either.

## Limits

- Report only: no source edit, no commit, no GitHub write. Every `gh` call named `--repo IronbellyOrg/IronClaude`; nothing touched SuperClaude-Org.
- 12 open C-items (782-788, 792, 794, 797, 800, 807) were keyword-scanned, not read line by line (section 1).
- Owner chat rulings after 2026-12-02 are not visible here; whether the 2026-12-02 edit of 795 reflects an owner decision to keep it despite R38 is UNVERIFIED.
