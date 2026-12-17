Status: complete

# Result, revision 2: iteration-planning design after Clay's review

Written 10 December 2026, 2:15 PM Central. Design only: nothing built, installed, committed, pushed or written to GitHub (the Project and field reads were read-only `gh` calls). All files are in `.dev/brainstorms/20261209-iteration-planning-skill/` (untracked). The first result is `result.md`; this one replaces its open questions and verdict.

| Status | Result |
|---|---|
| DONE | All three of Clay's decisions are applied to `design-spec.md` (now 1,060 lines) and the new table `release-pieces.md`. |
| DONE | The fresh review ended in **PASS**: no blocking finding, 4 medium follow-ups, 6 notes (`review-r2/review-r2-2.md`). |
| NEXT | Your answers to the 11 decisions in section 6 (the first two matter most), then a written plan for the first build increment. |

## 1. What changed, per decision

**A. Workers write files, and the guard finding is closed.**
- Every worker agent now writes its output to a file that the next stage reads. The "return-text" option is gone from the design (decision 6, Q6, risk rows, rules table). A worker may add a short text reply, but a job whose file is missing or still an empty stub counts as failed, whatever the reply says.
- The five fixes for finding B3-1 are in: a check before any worker starts that the guard script, its tools, the agent file and its frontmatter are all in order; a comparison of install-folder hashes at the end of every wave; `onFailure: block` on the guard hook; the corrected risk row; a test file for the check. Also applied: the reviewer's medium findings on pointer files, narrower read rights and extra guard tests.
- **The safest shape I picked:** the driver creates each worker's output file first (a stub with the template and the driver's own facts), and the worker only fills it in place with the Edit tool under the guard; no Write tool. Why: Write can create any file and can overwrite the driver's own facts in a stub; Edit changes only text that matches, the guard allows it only on that worker's own existing stub while its first line says incomplete, and the checker verifies every byte outside the fill markers is unchanged.
- **Residual risk, stated in the design:** a guard hook switched off by user settings is seen only after the wave; whether hooks hold under bypassed permissions and whether every call carries the agent id are unverified; text injected inside the worker's own stub (a false card) passes the guard and is caught only by the checkers and the review; the driver that computes the hashes is itself in the hashed folder.

**B. The release sets every piece the infrastructure requires, `Approved` included.** Section 2 has the table. The skill now writes **seven pieces for a watcher story, in this order:** add to the Project, Iteration, assignee, trigger label, Pipeline level, Status, and last `Approved`; plus an optional blocked-by link (off by default). A story whose owner claims by hand gets the first three only.
- **The conflict with "`/sc:issue --prepare` never writes `Approved`" is resolved explicitly** (design 11.2): that rule binds the `/sc:issue` helper, which runs on a typed flag. This skill is run only by the approver (or a coordinator carrying the approver's quoted exact line) and writes `Approved` only from the config's `writer` account, whose person must be an approver, after the exact approval line, after the trigger label, and never on an issue already approved. Checks that fail the wave otherwise: the writer account check at wave 0 and again before the write; one single function that holds the only `Approved` write and refuses without the approvals row and the order conditions; a static test that finds no other `Approved` write; a read-back check, `ready-check`, that reproduces the watcher's own judgment from live reads and fails the wave with the new error `E-ITER-WATCH-NOT-READY` if the watcher would skip a story this run approved.
- **The approval brief now says in plain words what `Approved` lets the watcher do:** from that moment the watcher on the owner's machine may start an agent on the issue in its next cycle (one start per cycle, 50 per 24 hours), at the level shown per story: Worktree stops at the plan boundary; Full runs every step including implement with no commit or push; Full Submit also commits, pushes the branch and opens the pull request, never merges. It also lists the stories held back and why, and tells the approver that a coordinator must be running for the repository. `without approved` (and every other `without <kind>`) stays available in the one approval line.
- **Pipeline level per story** (design 7.1, first match wins): your per-run `pipeline` ruling; Full Submit only by ruling; needs plan approval (card gate or architecture change) gives Worktree; bug gives Full; a feature that is Complex, large or unreadable gives Worktree; other features give Full; never None. Uses size and complexity, never hours.
- **Priority and milestone stay out**, because the table shows nothing in the watcher, pipeline, coordinator, contract or `/sc:issue` reads or requires either. The same is true for issue type, mode label, Complexity, parent or sub-issue links, ClickUp, Size, Estimate, Effort and the date fields.
- Names (trigger label, Status and Pipeline field names, the Approved field and option) come from the config's `release` object and are resolved live; a drift test compares the config example with the watcher's constants. Label, Pipeline and Status option ids are never stored.

**C. Small additions.** The team file path is the `--config` flag and a config default; the install default (`~/.config/superclaude/iteration-plan.json`) stays and may be a small pointer file (followed one level only) to a team file in a repository the team controls, because a workspace rebuild can reset the home folder. People, areas and capabilities stay in the one team file.

## 2. The release pieces, short form

Full table with `file:line` for every row: `release-pieces.md` (24 rows). Evidence behind it: `release-pieces-parts/`.

| Piece | Infrastructure needs it? | Written by the release? | Order / note |
|---|---|---|---|
| Issue open | yes (watcher, claim) | read only; closed issues skipped and listed | checked again before `Approved` |
| Project item | yes (watcher, coordinator) | **yes** | first |
| Iteration | no (the plan's own) | **yes** | after the item exists |
| Assignee (exactly the owner's login) | yes (watcher: exact set; claim: unassigned or own) | **yes**, plus exact removals | before the label |
| Trigger label | yes (watcher) | **yes**, only where the label exists; never created | `Approved` must come strictly after its event |
| Pipeline level | yes for Ready and Implement | **yes** | before Status |
| Status (acting option) | yes (watcher) | **yes**, only from empty or Backlog, only six words | last of the field writes |
| `Approved` | yes (watcher, coordinator) | **yes**, approver account only | last; at least one whole second after the label; no comment or edit after |
| Blocked-by link | claim needs no open blocker | optional, off by default | the story is held back (no `Approved`) while a blocker is open |
| Issue type, mode label, Complexity, Priority, milestone, parent or sub-issue, ClickUp, Size, Estimate, Effort, dates | no | **no** (evidence in each row) | Complexity is read for the level rule |
| Approvers list and roles, coordinator running, Task title, grant row, worktree name | duties of hosts and the coordinator | no | the brief tells the approver |
| Trigger-label cap (80 warn, 100 stop per login) | yes | respected: stories beyond 80 are left to a person | counted live |

## 3. Review verdict

- **PASS**, 0 blocking, after one fix cycle. First review of this revision: FAIL on one finding (R2-1): the first design wrote `Approved` on stories the claim would refuse because of an open blocker, or whose planned prerequisite was not closed. Fixed once (condition f: no `Approved` on such a story; it gets every other piece and is listed "start left to a person"), plus condition g (assignee set exactly the owner), the GitHub clock for the one-second gap, the dropped "Plan approval" trigger, card facts shown in the brief, and 7 notes. The final review closed R2-1 and B3-1 and found no new blocking finding.
- All 24 rows of `release-pieces.md` are covered in the design; about 40 `file:line` citations were re-read by the reviewer and are right. The name-set script (`design-checks/check_design_vs_requirements.py`) passes: 15 waves, 32 verbs, 25 templates, 14 gates, 36 error codes (REQ's 35 plus one), 38 config fields.
- **Four medium follow-ups, recorded, not applied** (`review-r2/review-r2-2.md`): a held-back story has no durable next step; the "after-dependency tier" wording of condition (f) is wider than the rule it supports; a blocker read that fails holds every story there with no per-run override; no repair text for a story found blocked after approval. Six more mediums from the first review are in design section 18, "follow-up candidates". I filed no issue.

## 4. The whole skill, fresh overview

- **Name and place:** command `/sc:iteration-plan` (100 lines at most) and protocol skill `sc-iteration-plan-protocol` (router of 127 lines at most, one reference file of 60 lines at most per wave, long tables in `data/`), Python scripts in the skill folder run with `uv run --no-project python`; follows the IronClaude skill rules R1 to R24 row by row (design 13), modeled on `sc-coordinator-protocol` (structure) and `sc-closeout-protocol` (scripts decide, the model judges, scripts write after a read).
- **Who runs it:** a person, or a coordinator on the person's recorded authorization; never a worker. Flags: `--config`, `--iteration`, `--resume`, `--refresh`, `--status`, `--take-over`, `--amend-config`. Four waits only (approval, review cap, an unresolved branch role, who publishes), each ending in a `DECISION NEEDED:` line.
- **Steps (15 waves):** 0 intake (checks config and live facts, the writer's rights, approver rule per repository); 1 snapshot (pull GitHub, carry-over, work already picked up); 2 cards (agents write one card per issue); 3 themes and dependencies; 4 cross-issue analysis (mandatory); 5 selection (every issue in or out, one closed reason each); 6 assignment; 7 work map and the producer's own checks; 8 handoff files (epic per owner, feature per theme, story per issue); 9 independent review against live GitHub; 10 live check, plan the writes, approval brief, the approver's one exact line; 11 apply to the board with read-back and `ready-check`; 12 publish brief and owner messages; 13 close; R refresh.
- **How it weighs:** no scores. Tiers and closed reasons: ready first, then dependency-ready, then questions answered in the work; large changes, closed issues and pure umbrella issues left out; hard dependency closure; carry-over joins; claimed work is kept with its owner. Order inside a feature by a fixed sort (prerequisite first, selected before later, priority, issues unblocked, complexity, size, key) and lanes from a topological order of each owner's stories. Owner holds, permission, spend and removal are gates no agent decides.
- **How it assigns:** whole themes to one person by owned area, then repository access (write access is mandatory), then capability tags, then share; a light profile for newer people with a ceiling, never a quota; a person marked leaving gets nothing new and their assignments are removed by exact approved rows; no time or capacity estimate is ever a reason.
- **What it writes (ten kinds, each a config switch and a word the approval line can drop):** add to Project, Iteration, assignee add and remove, trigger label, Pipeline, Status, `Approved`, blocked-by add and remove (the last two off by default). Never Priority, milestone, comments, labels beyond the trigger, issue bodies, new issues or ClickUp. Every write is read back; the wave fails if the watcher would skip a story it approved.
- **Where it stops for a person:** the approval (the exact line `approved ap-<run id>-plan-<plan code>`, which counts by chat, a coordinator relay that quotes it, or the dashboard once released); the review cap; an unresolved branch role; publication, which a person does with `/sc:pr-submit --monitor 3`.
- **Safety:** workers read issue text written by other people, so they have no shell and no GitHub login; they only fill their own stub files under a guard; only the one guarded function writes `Approved`.
- **Records:** a run folder outside every checkout; every wave records an input hash; `--resume` continues at the first unfinished or stale wave; hand edits to published files survive a rebuild through a hashed fence.
- **Build increments (nothing built):** I-1 plan to the approval brief, including the agent, the guard, its preflight and tests, and the watcher-readiness reads; writes nothing to GitHub. I-2 the board write in the fixed order with read-back and `ready-check`. I-3 handoffs, publication, refresh, moves and the link kinds.

## 5. Open questions, each with my recommendation

Full items (research, overview, recommendation) are section 17 of the design.

| Q | Question | Recommendation |
|---|---|---|
| 1 | Name, one command, where records live | `/sc:iteration-plan`; no `--wave`; run folders outside every checkout |
| 2 | Weights or rules | Rules and sort keys, no weight table |
| 3 | Capability and capacity; rule against estimates | Capability data yes, capacity field no; ask whether Clay's 28 Nov estimate requests were about the claim estimator only |
| 4 | Decisions step | Dropped; questions answered in the work, guarded by gates |
| 5 | Cross-issue wave | Mandatory |
| 6 | Worker kinds | One new agent `iterplan-worker`, five prompt kinds, fills its own output stub under the guard |
| 7 | What it writes | Ten kinds (above); never Priority or milestone |
| 8 | Branches | Roles from each repository's identity file; none in the skill; live default branch never counts |
| 9 | Publication and hand edits | A person publishes; fenced and hashed built text; tail after the fence survives rebuilds |
| 10 | The 13 source contradictions | All settled in design section 16 |
| 11 | Model pin | Record the models, do not stop (departs from your 25 Nov ruling, so needs your yes) |
| 12 | Size | One skill, scripts in the skill folder |
| 13 | Plugin copy | Not in the first build |
| 14 | Who opens the pull requests | A maintainer you name |
| 15 | Approval channels | Chat and a quoted coordinator relay today; dashboard when released |
| 16 | Blocked-by default | Off |
| 17 | Writing `Approved` and the conflict | Allowed under the rules of design 11.2 |
| 18 | Pipeline level rule | The rule above; you confirm the mapping |
| 19 | Watcher or manual launch | Per person, default watcher; per repository `watched`, default false; per story ruling |
| 20 | Where the team file lives | Pointer in the home default, file in a team repository |

## 6. Decisions that belong to you (design section 17, each with Yes and No lines there)

1. Model pin as a record instead of a stop (your 25 Nov ruling).
2. Blocked-by writing off for the first run.
3. Were your 28 Nov estimate requests about the estimator only.
4. Which maintainer builds and opens the pull requests.
5. Who adds the agent file `iterplan-worker` (new team members may not).
6. The name `/sc:iteration-plan`.
7. Plugin copy at registration.
8. An informational time projection, ever.
9. The Pipeline level rule (size and complexity, never hours; never Full Submit by rule).
10. Everyone's stories default to the watcher route (they get `Approved` and may start an agent without a person).
11. The team file in a team-controlled repository with a home pointer.

**What this means for you in practice, from the design:**
- **Your own stories get everything except `Approved`.** The writer account is the approver, which is also the launch account of your own watcher; the watcher accepts an approval from a launch account only through settings on your machine that the skill cannot read. Those stories are listed "start left to a person", so you set `Approved` yourself or list your account in the watcher's approvers file.
- **A story with an open blocker or an unfinished planned prerequisite gets every piece except `Approved`** until the blocker closes. With the link kinds off, the plan's order is kept only this way.
- **`watched` defaults to false** per repository, so nothing is prepared for a watcher you have not declared.
- Whether a POST to the issue-field-values endpoint sets the single-select `Approved` value on a real issue is **unverified** (design section 18); the first live test should be on one throwaway issue.

## 7. Not verified

The identity-file format; the writer token's Project scope; cross-repository blocked-by links; the dashboard approval path; hooks under bypassed permissions and `onFailure` in an agent's frontmatter; the agent id on every hook call; the real line counts of `SKILL.md` and each reference; the model pin of the new agent; the watcher's own host configuration (approvers list, excluded ids, store), which the planning session cannot read, so `ready-check` cannot reproduce those refusals. Nothing in this run was a live write.

## 8. Files

`design-spec.md`; `release-pieces.md` and `release-pieces-parts/`; `merged-requirements.md` (with a note that the design wins); `review-r2/` (reviews, fix logs, backups); `design-checks/` (`check_design_vs_requirements.py`, `added-by-design.json`); `STATUS.md`.
