# Digest G: other IronFlow sources and IronClaude handoff history

Status: COMPLETE (sections 1 to 7 filled).
Written 2026-12-10. Read-only research. Paths are cited per claim.
Short names used below:
- IF = /home/coder/workspaces/IronFlow
- RP = IF/.dev/coordinator/release-plan-20261208
- IC-int = origin/integration of IronClaude as last fetched in this worktree (head 8ba750f63, 2026-12-08 17:21 -0500)

## 1. Finalize task

Source: IF/.dev/tasks/to-do/TASK-ITERATION4-FINALIZE-20261207/TASK-ITERATION4-FINALIZE-20261207.md (27 lines, read in full).
Front matter: title "Finish the approved Iteration 4 setup after the interruption", status Done (line 3).

Authority statements (line 8, line 12, line 14):
- Authorised: "Clay's 6 December authorization to rebuild, assign, write the board, push and merge handoff files; renewed 7 December instruction to complete setup and supply messages with repository links."
- Procedure it resumes (line 9): ".dev/research/release-planning-20261127/PROTOCOL-RELEASE-PLANNING.md.reference, steps 12b-14". It says "This checklist resumes that procedure, not a replacement planning exercise."
- Canonical record (line 10): .dev/research/release-planning-20261127/PROCESS.md.
- Scope (line 14): "Only the approved Iteration 4 package, assignment/iteration writes and its publication in IronClaude. Do not start story implementation or alter anyone's other work. Preserve all research, prior reviews and snapshots."
- Not authorised: story implementation; other people's work; the coordinator/desk planning track ("a separate track with no build or installation authorized"); production release (line 22: "Production release remains Clay's separate action"); Ryan-only repository writes (not claimed done).

Checklist in order (all six boxes are [x]):

| # | Item (line) | Acceptance as written | Status and evidence as written |
|---|---|---|---|
| 1 | Finish interrupted review repairs, regenerate the package incl. feature files and story links (l.18) | Contradictory IronOrca migration gate removed; explicit route-required plan approval preserved; links and existing mechanical checks pass; current open/closed issue state checked | [x]. No evidence text on the line. |
| 2 | Fresh independent final review of the frozen generated package and write-plan (l.19) | Binary PASS, no unresolved blocking findings; earlier findings accounted for without falsely completing the interrupted historical report | [x]. No evidence text on the line. Recovery note l.27: "Review round 2 stopped after checks 1-5 and has no verdict. Do not treat it as PASS." |
| 3 | Apply approved assignees and the Iteration 4 field on writable repos and verify from live GitHub (l.20) | All eligible OPEN Iteration 4 issues match; obsolete assignees on moved stories removed; Ryan-only repos get no unauthorized writes; exact remaining-action list saved | [x]. Evidence elsewhere: PR 1221 body says 117 writable issues verified, 59 iteration updates (19 carryovers), 62 assignee additions, 8 board-item additions, 6 obsolete-assignee swaps, 12 IronOps/InfraDocs/Ironeye issues skipped (IF/.dev/research/release-planning-20261127/handoff-pr-body.md l.44). Remaining list is IC-int .dev/iterations/iteration-4/RYAN-BOARD-ACTIONS.md. |
| 4 | Publish only the handoff package on an IronClaude feature branch and open the PR through `/sc:pr-submit --monitor 3` (l.21) | No duplicate PR; independent review and checks consumed; scope is epic, feature, story files and indexes only | [x]. Evidence l.21: "original handoff PR1221 merged externally; bounded correction PR1222 has both attributed reviewers clean and six CI checks passed on c7b3d235bcda2c2912c53553cbc3ad4e7b46ccea. No unrelated source included." |
| 5 | Merge the green reviewed handoff PR under Clay's explicit authorisation and verify files on `integration` (l.22) | Recorded merge SHA and working links; never merge failing checks or another PR | [x]. Evidence l.22: PR1222 "merged at 1:03 PM Central on 7 December as f77a110b6478fbd479e7bb66063a5c23a1664ffe after both reviewers clean, six checks PASS and zero unresolved current threads". README, 3 epics, 3 feature indexes verified by live reads. Original four PR1221 findings replied and resolved. "master handoff read still404" at that time. |
| 6 | Update the canonical record; deliver the Ryan and William messages plus Clay's handoff links (l.23) | Messages name work in plain English, link epic, features, stories, say how to start, list Ryan-only board writes; no claim those writes were done | [x]. Evidence l.23: PROCESS.md and live tracker updated; "ready-to-send production-master messages, explicitly conditional on Clay's release"; Clay's links are epics/E2-clayphi.md and features/E2.md; "Counts recomputed129=45+60+24"; "Twelve restricted Iteration4 actions remain for Ryan; separate Iroborus104 (Stale branches) assignment removal also remains. No production release or restricted write is claimed." |

Notes:
- Items 1 and 2 carry no evidence text; their evidence is in the PR bodies and PROCESS.md (not read here, UNVERIFIED).
- The task cites a "recompute before delivery" rule for the 129 count (l.27). Count check on IC-int: stories.json has 129 records; `git ls-tree` shows 129 story files, 3 epics, 36 feature files (section 6).
- The tracker row for this work says the same, plus "Pinned local lint/format and 129-story/preflight regression PASS" (IF/.dev/coordinator/live/tracker.md l.67). That regression script is IF/.dev/research/release-planning-20261127/scripts/check-handoff-regressions.py (section 5).

## 2. release-plan-20261208

Folder: RP (74 files). It is NOT about planning iterations. It is the coordinator's work on how IronClaude is released and tested. It matters here only for what it says about branches.

### 2.1 What each brief asks

| File | Lines | What it asks | State |
|---|---|---|---|
| RP/BRIEF-release-and-post-release-testing.md | 86 | Inventory of all release and post-release test material; produce a test plan template, a release protocol, a branch model. Clay's clarifications: issue 429 (pre-sign-off test gate) is part of the release plan; agents run the release; "a request to copy" means a PR from `integration` into `master`. Section 4 option table is marked "superseded by BRIEF-branch-question.md". | Input document. |
| RP/BRIEF-branch-question.md | 66 | One `/sc:brainstorm`: how to test a release before it reaches workspaces. Options A to F (frozen candidate commit, `release/X.Y.Z` branch, Ryan's Coder-side integration branch in three readings, second Coder pin track, do nothing new, others). Seven required outputs. Read-only rules. Line 9: the first run "was stopped on 8 Dec because it ran in the wrong repo (IronFlow). Its notes ... are NOT to be used as evidence." | Run twice. |
| RP/BRIEF-release-skill.md | 83 | Create a `release` skill, agent-run, following `release-procedure.md`, embedding post-release. Line 1: "SUPERSEDED 10 Dec 2026 by the four briefs in `briefs/`". Section 1 records Clay's 8 Dec afternoon branch decision (three branches). | Superseded, kept as history. |
| RP/briefs/00-SHARED-CONTEXT.md | 65 | Rules for the four workers: smallest design, size ceilings (SKILL.md no longer than `sc-closeout-protocol`, 127 lines; command file about 100 lines), model skills, no branch names typed into skills, read-only, outputs under `.dev/brainstorms/20261210-<name>/` and `.dev/designs/20261210-<name>/`, no questions to Clay during the run. | Binding for all four. |
| RP/briefs/01-identity-file.md | 28 | One file per repo holding branch names (roles daily, staging, release, remote name); how each kind of file gets real names (scripts read at run time; skills read at run time or filled at install or role words; docs role words; GitHub-read files get a test); inventory (about 85 files name `integration`, about 74 name `master`); slices; tests. | Launched 9 Dec. |
| RP/briefs/02-release-testing.md | 25 | `/sc:release-testing`: promote a chosen commit from daily to staging, create parent issue and one sub-issue per test, test catalogue, scorecard and pass mark (issue 429), fix loop, Coder test template, Release Candidate Record. | Launched 9 Dec. |
| RP/briefs/03-release.md | 27 | `/sc:release`: refuse without a go record; release PR staging to release branch as a merge commit pinned to reviewed head; G1 to G9 sorting; tag; merge-back; never-do list; rollback; rehearsal. | Launched 9 Dec. |
| RP/briefs/04-post-release-update.md | 20 | Smallest edits to `/sc:post-release` for the new branches and the boundary with release-testing. "LAUNCH LATER". | Not launched (tracker l.48). |

### 2.2 workers.tsv

RP/workers.tsv has 3 lines, tab-separated, no header row. Columns (inferred, UNVERIFIED because no header): worktree name, piece name, worktree path under /home/coder/workspaces/worktrees/IronClaude/, terminal id (term_...), state. All three rows say `handed-to-terminal`: release-identity-file (identity-file), release-testing-skill (release-testing), release-skill (release). It is the coordinator's launch record. Tracker l.40 and l.43-47 says the same three were started about 6:03 PM Central on 9 Dec, each running `/sc:brainstorm` (standard depth, research none).

### 2.3 What the branch brainstorm concluded

Two different brainstorms exist. Do not mix them.

(a) The IronFlow run, RP/branch-brainstorm/. Stopped, wrong repo. It never produced `merged-requirements.md` or `return-contract.yaml`. Evidence:
- RP/branch-brainstorm/adversarial/base-selection.md ends with section "Selected Base" holding only `{{PLACEHOLDER}}` (l.152-154) and l.141 says the debate level "pending".
- RP/branch-brainstorm/adversarial/debate-transcript.md has the metadata block filled and six `{{PLACEHOLDER}}` sections (l.20-36); header says "Status: STUB".
- So the "final/merged file" you asked for does not exist in IF. The final-most files are the three round 2.6 resolutions (debate-r26-resolution-A/B/C.md, all "Status: COMPLETE").
- All three advocates (A architect, B analyzer, C backend; each a sonnet-class agent per file names) converged on "T3": test the release candidate BEFORE the `integration` to `master` merge (a new gate "G10", floor = G7 commands plus a defect-derived smoke list, run in a fresh workspace on the reviewed head, with a freeze notice on `integration`), with a post-merge fallback if the tree differs. Confidence stated 70 percent by each (resolution-A l.23, B l.23, C l.23). Each labels the model "designed, never run" (A l.55, B l.79, C l.75; A's wording: "It is designed, never run (INV-029)").
- Facts they corrected, relevant to branches (resolution-A section 3, resolution-B section 3):
  - "`master` moves only by promotion" is false: IronClaude PRs 855 and 660 went straight to `master`.
  - "The tag gates the pin" is false: the Coder monitor pins `master` HEAD and is dispatched within seconds of a promotion (Coder PR 600 opened 17:25 UTC on 8 Dec, 43 minutes after PR 1229 merged). Five of five promotions since 26 Nov had no tag.
  - "Workspaces change only on Update" is false for new workspaces: a push to Coder `main` promotes a candidate template (`coder-template-main.yml:43-51`).
  - Scoring: base-selection.md l.133-135 gives A 1.0000, C 0.9667, B 0.9477. Rubric barely discriminated (l.145).
- seed-brief.md (93 lines) lists 8 corrections to the brief, e.g. PR 1229 merged 2026-12-08T16:42:21Z, rulesets require 0 approvals not 1, merge-commit rule is procedure not enforcement (l.73-79).

(b) The IronClaude run, outside the scope list but it is the real result. Folder exists: /home/coder/workspaces/worktrees/IronClaude/release-branch-model-brainstorm/.dev/brainstorms/20261208-release-branch-model/ with `merged-requirements.md` (79,748 bytes), `return-contract.yaml`, `adversarial/`, `enrichment/`, `seed-brief.md` (seen by `ls`, NOT read here). 00-SHARED-CONTEXT.md l.58 tells workers to use its facts "NOT its recommendation".

(c) Clay's decision overrides both (BRIEF-release-skill.md l.18-28; 00-SHARED-CONTEXT.md l.7-14):
- Three long-lived branches: DAILY (today `integration`, never frozen), STAGING (new, holds one release candidate, testing happens there, fixes are PRs into staging then flow back), RELEASE (today `master`, staging merged in as a merge commit, tag on it).
- Replaces the 25 Nov owner decision on issue 826 (one release PR). Now two promotions.
- Branch names live in ONE identity file per repo; skills use role words, not typed names.
- Coder: a separate test template pinned to a staging commit; main template keeps following RELEASE; Coder repo has only `main`.
- No per-release branches, no candidate tags, only a short merge pause on daily during promotion.

### 2.4 How a planned iteration reaches production (what the sources show)

- The handoff files (docs only) go onto `integration` by a normal PR (PR 1221 and fix PR 1222 for Iteration 4; section 5).
- Owners then read them from a checkout. Iteration 3 README says "in an IronClaude checkout of `integration`" (IC-int .dev/iterations/iteration-3/README.md). Iteration 4 README (after commit 44335ccd9) says start "after Clay merges the release from `integration` to the production branch, currently `master`" and read from `master`.
- Each story's code PR goes to the story's own base branch. In IC-int .dev/iterations/iteration-4/stories.json the `base` field is `integration` for 85 IronClaude stories and `main` for the other 44 (Coder 20, IronOps 7, IronOrca 7, InfraDocs 3, IronFlow 2, Ironeye 2, Ironbrain 1, llm-workflows 1, orchestrator-sandbox 1).
- Code reaches workspaces only through: promotion `integration` to `master` (then, per Clay's new model, `staging` first), then a Coder bump PR that pins the new IronClaude commit, then template promotion (new workspaces) or owner Update (existing). Source: BRIEF-branch-question.md l.28 and resolution-A l.15.
- State seen now: local `origin/master` is 51f0c9a13 (PR 1248, 2026-12-08 13:13 -0500). On it `.dev/iterations/iteration-4` has 173 files, `iteration-3` has 85, `planning-protocol` has 2. So the Iteration 4 handoff did reach `master` through PR 1248, after the tracker's older note that master files were absent (tracker l.67, finalize task l.22). Last fetch date of my refs: UNVERIFIED beyond the commit dates above. `git branch -r` shows no `staging` branch.

### 2.5 Things that change how an iteration-planning skill should treat branches

These are facts and consequences, not a design.
1. Two branches per story, not one. The handoff delivery branch (where owners read the files) and the story base branch (where the code PR goes) are separate. Commit 44335ccd9 had to say so: "Story development bases remain separately specified; this delivery change does not authorize pushing to a base branch."
2. The base branch differs by repository (`integration` for IronClaude, `main` elsewhere). Commit 71d194301 fixed two epic files whose section 2 said "from `integration`" for stories in other repos; they now say "the story's base branch (section 7)".
3. Issue text can name the wrong base. Commit e0f1ba575: story 834's "Fix approach says base branch master, but the default branch is integration: branch from integration".
4. "Production" is a moving target. In Iteration 3 the handoff read point was `integration`; in Iteration 4 it became `master` and so depended on Clay promoting. With the new model the same words would mean the RELEASE role reached after two promotions and a test. A skill that hard-codes either name will be wrong again.
5. The iteration start can wait on a release. Iteration 4 runs 7 to 20 Dec (README l.3) but owners start only after the promotion (README "How each owner starts"). Six of seven promotions since 18 Nov had no tag (briefs/04-post-release-update.md l.11), so "after the release" cannot mean "after a tag".
6. Branch names are about to move into an identity file (briefs/01-identity-file.md). Generated handoff text today contains typed `integration`, `master` and `main`. A skill that generates such text must get the names from that file once it exists. Until then it must use role words or ask.
7. Every `gh` command in the handoff text names `--repo IronbellyOrg/<repo>`, matching the fork rule in the project CLAUDE.md (checked in epic text, e.g. step 5 "`gh pr diff <number> --repo IronbellyOrg/<repo>`").
8. INFERENCE (not stated in any source): 00-SHARED-CONTEXT.md l.11 plans "a short merge pause on DAILY while a commit is promoted into STAGING". A handoff PR into the daily branch would fall under that pause.

## 3. ClickUp push receipt, Iteration 3

File: IF/.dev/onboarding-doc-20260831/clickup/ironclaude-iteration-3-20261128-push-receipt.json (1,070 bytes, 33 lines, read in full; file time 2026-11-28 16:31).

Fields and values (no secrets in it):
| Field | Value |
|---|---|
| list_id | "901715162567" (12-digit string; the same list as every other receipt in that folder) |
| source | "IronClaude .dev/iterations/iteration-3/epics/E3-leandro.md and E4-swill-ib.md (integration)" |
| status | "to do" |
| due | "2026-12-06" (the end date of Iteration 3, IC-int iteration-3/README.md l.3) |
| created | array of 3 records |

The 3 created records:
| Type | clickup_id (shape) | parent | Name | assignees | issues |
|---|---|---|---|---|---|
| story | 11 chars, lower-case letters and digits, e.g. `1dfj1yrxh1d` | none | "IronClaude iteration 3: Leandro's epic E3 and William's epic E4" | [] (empty) | none |
| subtask | same shape, next id in sequence (`...h1e`) | the story id | "Leandro Machado: iteration 3 epic E3, unattended workers and trustworthy tests and CI (12 stories)" | ["Leandro Machado"] | 12 numbers: 733, 446, 699, 825, 465, 618, 702, 333, 313, 603, 376, 552 |
| subtask | next id (`...h1f`) | the story id | "William Surmak: iteration 3 epic E4, swarm fixes (2 stories)" | ["William Surmak"] | 540, 555 |

Each record also has `url` (https://app.clickup.com/t/<id>). Counts: 1 story, 2 subtasks, 14 GitHub issue numbers. Assignees are display names, not user ids.

What it covers and does not:
- Only epics E3 (Leandro, 12 stories) and E4 (William, 2 stories). The numbers match IC-int iteration-3/README.md rows (12 and 2). Epics E1 (Ryan, 23), E2 (Clay, 21), E2B (9), E4B (3) and E1B (3) are not in this receipt. Why: UNVERIFIED (no text says).
- It holds no description, priority, dependency, verification or timestamp fields. The receipt of 22 Oct for the How We Work review has `status: complete`, `started_at`, `local_id` and a `source_preview` path; this one has none of those.
- There is no preview file for Iteration 3 (siblings below).
- Leandro left the project on 4 Dec (IC-int iteration-4/README.md l.3), so the Leandro subtask is stale; nothing I read says it was updated.

Script or agent: no script is visible.
- Grep for `clickup` in IF/.dev/research/release-planning-20261124/scripts and release-planning-20261127/scripts returned no file.
- The only ClickUp API script found in IF is .claude/skills/agent-work-report/scripts/clickup.py, which reads comments and chat and sends a report notice. It does not create tasks (function list: call, sweep, comments_since, read_chat, read_channel and similar).
- The receipt names no tool. Most likely an agent created the tasks through a ClickUp tool in a session and wrote the receipt by hand. That is an inference. UNVERIFIED.
- The only mention of this file in the planning folder is a source-list row in IF/.dev/research/release-planning-20261127/briefs/iteration-planning-sources.md l.63: "Iteration 3 pushed into ClickUp".

Sibling files in the same folder (names and one line each, from names, sizes and top-level keys):
| File | What it is |
|---|---|
| ironclaude-how-we-work-review-20261022-preview.json (14,389 B) | Planned records for a team review of the How We Work guide (22 Oct). |
| ironclaude-how-we-work-review-20261022-push-receipt.json (1,866 B) | Result: `status: complete`, target list 901715162567, story ic-story-how-we-work-001 plus one subtask per reviewer (Leandro, William, Chris seen; my view of the file was cut at 900 characters). Has `local_id` and `started_at`. |
| ironclaude-v5-impact-validation-20261104-push-receipt.json (931 B) | 4 Nov: story for IronClaude v5.0.0 impact validation (issue 354) with subtasks for William and Leandro; also a link to a comment posted on issue 354. |
| ironflow-contributor-backlog-move-20261104-receipt.json (9,652 B) | 4 Nov: keys changes, kept_after, list_id, untouched_kept (a backlog move). |
| ironflow-contributor-stories-preview.json (36,595 B) and ...-push-receipt.json (11,342 B) | 20 Oct contributor stories: keys include started_at, completed_at, correction_completed_at, created, dependencies, errors, verification. |
| ironflow-contributor-updates-20261019-preview.json (17,513 B) and ...-push-receipt.json (2,017 B) | 19 to 20 Oct updates: keys include created, dependencies_added, not_changed, updated_descriptions, qa, verification. |

Pattern: the October pushes have a preview, then a receipt with timestamps and verification. The November Iteration 3 receipt is the thinnest. (Only the Iteration 3 receipt was read in full; the others by top-level keys and a cut of the first 900 characters.)

## 4. Coordinator tracker rows

Source: IF/.dev/coordinator/live/tracker.md (84 lines). Read lines 40 to 84 in full; lines 1 to 39 only through a case-insensitive grep for "iteration", which matched none there.

Iteration 3: no row and no log line about running it. The only match for "Iteration 3", "iteration-3" or "rel-7" in all 84 lines is one phrase in l.65 (the iteration-planning-skill row, below). This tracker started 3 Dec (log l.83), after Iteration 3 was published (26 Nov).

Iteration 4 and iteration planning (lines found by grep, then read):
- l.55 (Waiting on Clay): "The 4 Dec pause on Iteration 4 was superseded by Clay's 6 Dec authorization and 7 Dec renewal: finish assignments, board setup, handoff publication and merge, then deliver the owner messages. No further approval is pending for that scope."
- l.65 (Other open items): "Iteration-planning skill (IronClaude)". Clay 9 Dec about 5:50 PM Central asked to turn the Iteration 3 and 4 planning into a repeatable skill. Brief IF/.dev/research/release-planning-20261127/briefs/iteration-planning-skill.md. Agent launched in this worktree (branch clayphi/iteration-planning-skill from origin/integration). Steps: procedure review, `/sc:brainstorm`, `/sc:design`, independent review; result `.dev/brainstorms/20261209-iteration-planning-skill/result.md`. "Design only." Next: "Go over the design with Clay; build only on his go".
- l.67 (Other open items): "Iteration 4 setup (authorized 6 Dec, resumed 7 Dec)". 129 stories: Ryan 45, Clay 60, William 24. Final source QA and postfix verification PASS. 117 writable issues applied and read back; 12 restricted writes remain for Ryan. Original handoff PR1221 merged externally by ironbelly. Correction PR1222 head c7b3d235b..., merged 1:03 PM Central as f77a110b.... All four PR1221 threads replied and resolved. "Pinned local lint/format and 129-story/preflight regression PASS; no unrelated source reformatted." "Production master files not yet present at last read." Leandro removal: 19 open-issue removals; only Iroborus104 (Stale branches) still assigned to IB-Lea, read-only here. Next: "Clay owns the production release promotion ... No story implementation."
- l.74 (log, 4 Dec 1:50 PM): "Iteration 4 plan update built, all 20 mechanical checks pass; review rounds 1 and 2 failed and were fixed; round 3 reviewer stalled an hour without writing and was stopped, so the last fixes are not independently reviewed. Table ITERATION-4-BY-OWNER.md sent to Clay (he asked "yo wtf??" at the delay). Build agent: 592 tests, reviewing task 14."
- l.75 (log, 4 Dec 12:05 PM): plan update under way, "Build agent on task 5 of 20, 228 tests passing".
- Neighbouring but not iteration planning: l.40 to 52 (release brainstorms, workers, Clay's order of 8 Dec 11:36 AM) and l.69 (release protocol row, "PR 1229 (Ryan's, 175 PRs, open) not touched", stale: PR 1229 merged 8 Dec per seed-brief.md l.75).

What the tracker implies for a skill (facts only): the planning run had a "plan update" build with 20 mechanical checks (l.74), independent review rounds that failed twice (l.74), an authorization record per step (l.55, l.67), and a distinction between "publication through integration is complete" and "production release is Clay's action" (l.67).

## 5. IronClaude handoff history

Command run: `git log origin/integration --format='%h %ad %an %s' --date=short -- .dev/iterations` in this worktree. 21 commits (the task said "about 20"). Order below is oldest first. Each commit's message, file list and the non-generated diffs were read; PR numbers come from `gh api repos/IronbellyOrg/IronClaude/commits/<sha>/pulls` (GET).

Author column: "coder" is the workspace git identity (coder@coder.local) used by agents; "clayphi" is Clay's account (clay@ironbelly.com). All commit bodies end with "Co-Authored-By: Claude Code".

### 5.1 Commit table

| Hash | Date | Author | PR (merged by) | Subject | What it changed | Defect fixed or decision recorded |
|---|---|---|---|---|---|---|
| 44f4a71c6 | 2026-11-26 | coder | 853 (clayphi) | docs(iteration-3): add the iteration 3 work files for each owner and each story | Adds 67 files: README, WORK-MAP, ORDER-BY-OWNER, work-map.json, stories.json, 4 epic files, 58 story files. "58 stories, 4 owners." | First publication. Message: "Built and checked in the IronFlow planning run; three independent reviews, findings fixed." |
| d473701b9 | 2026-11-26 | coder | 853 | docs(iteration-3): stop before implement for plan approval; count claimed shared-file stories in both epics | Regenerates 63 files (4 epics, 58 stories, README). Epic step 5 now ends at the planning step and says "`/sc:implement` is step 7: never run it from `next-steps.md` before step 6 is done". Shared-file start check also counts a WORKER-CONTRACT.md story already claimed in either epic. | Route/plan-approval defect: a story that needs plan approval could reach `/sc:implement` before step 6. Found by the Codex review (message: "Both from the Codex review"). |
| e0f1ba575 | 2026-11-26 | coder | 853 | docs(iteration-3): #834 continues on pull request 852; shared-file line names both checks | 9 files. Story 834 now points to PR 852. | Stale external fact: "Pull request 849 was closed and replaced by 852". Also a wording gap in the shared-file line. From the Augment review. |
| f04995955 | 2026-11-26 | coder | 853 | docs(iteration-3): the claimed-story check reads when a claim comment was last edited | 13 files. The shared-file check filters claim comments by `updated_at` (REST) instead of `createdAt`. | Wrong generated command: "A re-claim edits the earlier claim comment instead of posting a new one". From the Augment review. |
| 9b2dd576e | 2026-11-26 | coder | 875 (clayphi) | docs(iteration-3): remove each story's worktree after closeout; the launch gate is open | 9 files. Adds step 13 (worktree cleanup via `/sc:worktrees retire issue-<N>`, then `--apply`) and renumbers "Next" to 14. Rewrites the "Not automatic yet" text. README regenerated 26 Nov 07:10. | Stale gate statement: README and epics said the launch gate was closed; it opened on 25 Nov (PR 851 set `GOVERNED_LEVELS_ALLOWED = True` after #442's observations passed). Also a missing cleanup step. Story 442 updated. |
| 5d44f9572 | 2026-11-26 | coder | 893 (clayphi) | docs(iterations): add the iteration planning protocol and its run record | Adds `planning-protocol/PROTOCOL-RELEASE-PLANNING.md` (427 lines) and `PROCESS.md` (317 lines). | Decision: the protocol and the run record live in IronClaude as well as IronFlow. No message body. |
| 7ebca7930 | 2026-11-26 | coder | 893 | docs(iterations): fix stale passages found in the review of PR 893 | 2 files, +10 -6. apply-approved.sh row says the live run happened (matches step 13); step 13a tags the merge commit and merges master back into integration, release procedure path no longer UNVERIFIED; step 6a "Current form" marks the 51-issue form historical, result is 58; failure rows 28 and 30 point to rule 15 and row 33; PROCESS.md gains entry S34 explaining the 59 vs 58 milestone count (issue 362). | Stale passages in the protocol itself, found by review of its own PR. |
| 6db752424 | 2026-11-28 | clayphi | 931 (clayphi) | docs(iteration-3): add Clay's addendum epic E2B and nine story files | 10 files. Epic E2B plus nine stories (#901, #354, #915, #922, #879, #761, #721, #877, #926). | Scope decision: "Nine issues of epic E2 moved from Iteration 4 into Iteration 3 on 28 Nov 2026". The epic "copies the workflow of E2-clay.md". Hand-built addendum (the planning scripts include addendum-files.py, section 6). |
| ee57a8701 | 2026-11-28 | clayphi | 931 | docs(iteration-3): add the owner instructions to the E2B stories and the README row | 7 files: README, E2B epic, stories 354, 721, 761, 877, 901. | Owner decisions recorded: #901 evaluated with the ccsession failover; #354 investigated first, not run; #761 deep review against all open issues; #721 estimate from our own completion records; #877 presented to Clay. "#761, #721 and #877 stop for plan approval." |
| faa67c723 | 2026-11-28 | coder | 931 | docs(iteration-3): point the #20013 shared-file check at IronOrca issue 13 | 2 files. | Wrong repository in a generated check: "Planning key 20013 is IronbellyOrg/IronOrca issue 13; the check ran it against IronClaude, where no such issue exists." Planning keys (20xxx) are not issue numbers. |
| 861f75336 | 2026-11-28 | coder | 931 | docs(iteration-3): E2B step 3 limits one-at-a-time to each shared-file group | 1 file (E2B epic). | Over-broad rule: the addendum has two shared-file groups, so "only one shared-file story at a time" was wrong. Now "within each group". |
| 7b46e8f88 | 2026-11-29 | coder | 941 (clayphi) | docs(models): refresh current alias and failover reference | Feature commit (74 files); touches `.dev/iterations` in one file: story 922. | Not a handoff fix. Implementer appended "Recommended answer applied, 2026-11-29" decisions to the story file (PR 935 for #915 is merged; golden-hash test-data repair). Shows story files are edited after publication by the story's own PR. |
| 2f14dcfea | 2026-11-30 | coder | 947 (clayphi) | feat(models): replace active GLM and Qwen tier models | Feature commit (99 files); one `.dev/iterations` file: story 926. | Same pattern: "Applied recommendation (2026-11-30, Clay's 29 Nov standing rule)" and window, single-check and Coder-coordination decisions appended to story 926. |
| e8a61670b | 2026-11-30 | coder | 962 (clayphi) | docs(iterations): add Iteration 3 addendum E4B for swill-ib (six issues moved in from Iteration 4) | 8 files: E4B epic, 6 stories, README row. | Scope decision: six issues moved in (IronClaude 867 and 878, Coder 544, IronOps 3 and 5, InfraDocs 26), "following the E2B addendum". |
| c8804509e | 2026-12-01 | coder | 1028 (clayphi) | docs(iterations): move IronOps and InfraDocs stories from William to Ryan (addendum E1B) | 9 files: new E1B epic (129 lines), E4B shrinks by 60 lines, 6 stories, README. | Permission defect: "Only the ironbelly account can push to IronOps and InfraDocs (private, forking off)". IronOps 3 and 5 and InfraDocs 26 leave E4B and become E1B (Ryan). |
| 71d194301 | 2026-12-01 | coder | 1028 | docs(iterations): E1B and E4B section 2 name the story's base branch, not integration | 2 epic files. Two lines "from `integration`" become "from the story's base branch (section 7)". | Base-branch defect: the addenda covered Coder and other repos whose base is `main`, but the text said `integration`. No body. |
| ccc5fffd7 | 2026-12-03 | coder | 1156 (ironbelly) | docs(issue-pipeline): refresh watcher and coordinator docs for the owner answers of issue 774 | 141 files (docs, tests, task packages). One `.dev/iterations` file: `epics/E1-ryan.md`, four decided-answer lines rewritten. | Not a handoff fix. Owner answers of issue 774 changed decided answers recorded in the Iteration 3 epic (e.g. approver rule "follows #753" became "the approvers file only (owner answer, 2026-12-03)"; the "restart a dead worker at most once an hour" line was rewritten, I saw only its removed side). A hand edit of a file whose header says "Do not edit by hand". |
| 1f3947dd3 | 2026-12-07 | coder | 1221 (opened by clayphi, merged by ironbelly at 2026-12-07T18:02Z) | docs(iteration-4): publish owner, feature and story handoffs | 173 files, +29,156: 129 stories, 36 feature files, 3 epics, README, WORK-MAP.md, work-map.json, stories.json, RYAN-BOARD-ACTIONS.md. | First Iteration 4 publication. Message: "planning documentation, not implementation". PR 1221 was merged before its four review comments were fixed (handoff-fix-pr-body.md l.4). |
| 9b647e653 | 2026-12-07 | coder | 1222 (clayphi, merge at 19:03Z) | docs(iteration-4): align partial gates and required planning routes | 169 files (129 stories, 36 features, 3 epics, README), +391 -357. | Three defects from the four review comments (two duplicates). (1) Partial-scope prerequisites were emitted as whole-story launch checks (Codex P2 and Augment on `stories/coder-554.md`). (2) Epic step 5 said follow generated `next-steps.md` when it differs from the story's Expected route, so mandatory brainstorm/design could be skipped (Augment, `stories/1049.md`). (3) Step 6 said "For a simple bug there is no plan" while the story's route required `/sc:workflow` (Augment, `stories/1049.md`). Fix: new "Partial-scope prerequisites (not whole-story launch checks)" line in 17 stories; "brainstorm and design remain mandatory for new work, whatever its size"; plan step required for every route that has one. |
| 44335ccd9 | 2026-12-07 | coder | 1222 | docs(iteration-4): read handoffs from the production release | 40 files (36 feature files, 3 epics, README). | Decision, Clay's direct 7 Dec revision: owners start after Clay merges the release from `integration` to the production branch, "currently `master`", and read from `master`; step 1 now checks `git ls-tree origin/master .dev/iterations/iteration-4/stories/`. "Story development bases remain separately specified." |
| c7b3d235b | 2026-12-07 | coder | 1222 | docs(iteration-4): check actual blockers before worker launch | 40 files (same set). | Preflight defect: a partial-scope permission could bypass the mandatory claim's refusal on open GitHub blockers. Epic step 1 now runs `gh api --paginate repos/IronbellyOrg/<repo>/issues/<issue>/dependencies/blocked_by` before creating a worktree or starting a worker and records the story as waiting for the issue owner to reconcile; step 4 says "A partial-scope permission never bypasses the mandatory claim's GitHub blocker refusal." No body. |

(Rows 7b46e8f88, 2f14dcfea and ccc5fffd7 are in the log only because they touched one file under `.dev/iterations`. They are listed because they show post-publication edits.)

Pull request 1222 total: 3 commits, 169 files, +391 -357, merged as a merge commit, not squashed (gh `commits` list shows the three hashes). PR 853 (Iteration 3) has at least 4 commits touching `.dev/iterations`: the publication and three review-fix commits (full commit list of the PR not read). PR 1221 kept 1 commit.

### 5.2 Defects found after publication, by class

A. Stale outside facts (generated text copied a state that changed before or after merge)
- PR 849 replaced by 852 (e0f1ba575). Launch gate open since 25 Nov (9b2dd576e). Planning key 20013 is IronOrca issue 13 (faa67c723). Owner answers of issue 774 changing decided answers (ccc5fffd7). Stale passages in the protocol (7ebca7930). Master files "not yet present" in tracker versus present on `master` now (section 2.4).

B. Gate and start-check logic wrong in the generated instructions
- Plan approval bypass (d473701b9). Shared-file check counts only open PRs, not claimed stories (d473701b9). `createdAt` versus `updated_at` (f04995955). One-at-a-time too broad (861f75336). Partial prerequisite turned into a hard launch check (9b647e653). Actual GitHub blockers not read before launch (c7b3d235b).

C. Route precedence and mandatory planning
- Generated `next-steps.md` could override the owner's route, skipping brainstorm and design; "simple bug has no plan" contradicted a route that required a plan (both 9b647e653, from PR 1221 review comments).

D. Branch and delivery wording
- Epics said "from `integration`" for stories whose base is another branch (71d194301). Handoff read point changed from `integration` to `master` (44335ccd9). A story's own text said base `master` while the default is `integration` (e0f1ba575, story 834).

E. Ownership and permission
- IronOps and InfraDocs writable only by the ironbelly account, so stories moved from William to Ryan (c8804509e). In Iteration 4, 12 board writes in IronOps, InfraDocs and Ironeye stayed undone and went to `RYAN-BOARD-ACTIONS.md` (PR 1221 body l.11 and l.44). One Iroborus104 assignment could not be removed (finalize task l.23).

F. Scope drift after publication (addenda and moves)
- E2B (nine issues from Iteration 4), E4B (six), E1B (three moved William to Ryan), and on 4 Dec Leandro's stories reassigned (iteration-4/README.md l.3). Each needed new epic files and README rows by hand or by `addendum-files.py` (UNVERIFIED which; the scripts folder holds that name).

G. Process escapes
- PR 1221 merged by `ironbelly` 2026-12-07T18:02Z before review fixes; fixed by PR 1222 the same day, 61 minutes later. Reviews by Codex and Augment found the defects (comments on PR 1221); the planning run's own three reviews had not (44f4a71c6 body, handoff-pr-body.md l.38 "independent final review PASS").
- Regeneration churns timestamps: d473701b9 touched 63 files for one rule change; most of the diff is the "Generated ..." line. Reviewers see 169 changed files for PR 1222 for three rule edits.
- Hand edits of generated files (ccc5fffd7 in `E1-ryan.md`; stories 922 and 926 appended by their own implementation PRs) conflict with the "Do not edit by hand: change the map's inputs and rebuild" header on epics.

H. Lint and format
- No commit in the log is a lint or ruff fix. On IC-int no source, test, script, Makefile or workflow checks `.dev/iterations`; the only hit under src, tests, scripts, docs, plugins, .github is a fixture table in tests/skills/test_issue_estimate_filter.py (l.188, l.197) that lists these paths as sample data. The tracker says "Pinned local lint/format ... PASS; no unrelated source reformatted" (tracker l.67). Whether PR 1222 needed a lint repair is UNVERIFIED (I did not read its CI).

### 5.3 The regression script (not in IronClaude)

IF/.dev/research/release-planning-20261127/scripts/check-handoff-regressions.py (50 lines, read head 40 lines and function map). Usage (from its code): argument 1 is the output folder holding `stories.json`, `stories/`, `features/`, `epics/`; it also reads `key-map.tsv` in the run folder. It asserts, per story:
- a hard prerequisite appears in the launch checks ("hard prerequisite lost");
- a partial prerequisite does not appear in the launch checks but does appear on the "Partial-scope prerequisites" line ("dependent scope gate lost");
- the lane predecessor is in the launch checks unless it is a partial prerequisite;
- the text "For a simple bug there is no plan" and "follow `next-steps.md`" (when it differs) are absent;
- "brainstorm and design remain mandatory" and "The planning step" are present;
- story count equals story files; every relative link in feature files resolves; exactly 3 epics.
Written in response to the PR 1221 findings (handoff-fix-pr-body.md l.28: "It failed on the old committed instructions, and the regenerated package passes").
Related generators and checks in the same folder: epic-files4.py (282 lines, builds epics, stories, features), addendum-files.py (250), check-workmap.py (323; "Self-check of the work map, run by the producer BEFORE any independent review (a reviewer should find nothing a script can find)", exit 1 on failure), by-owner-table.py, apply-iter4.sh, check-epic-files.sh. I read only the docstrings and function map of check-workmap.py, none of epic-files4.py.

## 6. Published handoff folders now

Source: `git ls-tree -r --name-only origin/integration .dev/iterations` (head 8ba750f63). Three folders exist; nothing else is under `.dev/iterations` (no script, no test, no checker).

### 6.1 Contents

| Folder | Files | Contents |
|---|---|---|
| `.dev/iterations/planning-protocol/` | 2 | `PROTOCOL-RELEASE-PLANNING.md` (427 lines; the procedure of the Iteration 3 run, steps marked "worked" or "changed"), `PROCESS.md` (321 lines; append-only run record: "A correction is a new entry, never a rewrite"). |
| `.dev/iterations/iteration-3/` | 85 | README.md, WORK-MAP.md (611 lines), ORDER-BY-OWNER.md (81), work-map.json, stories.json, 7 epic files (E1-ryan, E1B-ryan, E2-clay, E2B-clay, E3-leandro, E4-swill-ib, E4B-swill-ib), 73 story files (58 original plus 9 E2B, 3 E4B, 3 E1B). Story names: `<issue>.md`, and `coder-544.md`, `infradocs-26.md`, `ironops-3.md`, `ironops-5.md` for other repos. |
| `.dev/iterations/iteration-4/` | 173 | README.md, RYAN-BOARD-ACTIONS.md (27 lines), WORK-MAP.md (2,503 lines), work-map.json, stories.json (129 records), 3 epic files (E1-ironbelly 45 stories, E2-clayphi 60, E4-swill-ib 24), 36 feature files (E1 index plus F1 to F11; E2 index plus F1 to F13; E4 index plus F1 to F9), 129 story files. No ORDER-BY-OWNER.md here (the Iteration 4 table `ITERATION-4-BY-OWNER.md` was sent to Clay from IronFlow, tracker l.74). |

Shape of the data files (read with jq):
- iteration-4/stories.json: array of 129 records. Keys: base, conflict_scope, connected, cx, cx_shown, decision, epic, feature, feature_id, file, gate, goal, key, kind, lane, lane_len, lane_pos, lane_seq, login, next, note, num, order, owner, plan_approval, prev, priority, priority_gh, question, repo, settle, short, size, starts, story_id, title, type, unblocks, url, waits.
- iteration-4/work-map.json: object with keys built, concurrency_rules, epics, order_rules, question_rule, source.
- `base` per story: `integration` for 85 stories, `main` for 44 (section 2.4).

Layout of the human-facing files (from the README tables and the heads read):
- README: how each owner starts, one row per owner (epic, file, story count, lanes that start now), what is in the folder, "Not automatic yet" bullets (launching agents from the claim, worktree cleanup, carrying decisions into a launched agent, GitHub "blocked by" links).
- Epic file: section 1 kickoff prompt; then what the owner approves, epic goal, how to run it, lanes, between people, section 7 the story workflow (14 steps in Iteration 3 after commit 9b2dd576e; start check, claim, next steps, plan, implement, PR via `/sc:pr-submit --monitor 3`, closeout, worktree cleanup, next), then every story in order.
- Feature file (Iteration 4 only): header, links back to the epic and README, then links to its stories.
- Story file (read 289 and 1093): title; "You are the agent for this one story"; repository and base branch; epic and feature line; "This story" (issue, feature, priority, complexity, kind, size, lane, Start when, Plan approval, When it is done); "Decided for this work"; "Expected route"; "Your steps"; "When you finish, or stop".

### 6.2 Generated or hand edited

Evidence: the first six lines of every `.md` file on IC-int, plus commit diffs.

Generated, header says so:
- Iteration 3: 10 files have a "Generated ..." or "Built ..." line: README, WORK-MAP.md, ORDER-BY-OWNER.md ("Built from `work-map.json`"), and the 7 epics. Epic headers read "Generated ... by `scripts/epic-files.sh` from the reviewed work map (`work-map.json`). Do not edit by hand: change the map's inputs and rebuild." E2B says "Generated Sat 28 Nov 2026 by `scripts/addendum-files.py`"; E4B says "Generated Tue 1 Dec 2026 by `scripts/william-addendum-files.py`". I did not open E1B's header.
- Iteration 4: 41 files: README, WORK-MAP.md, 3 epics ("by `scripts/epic-files4.py` from the work map"), 36 feature files ("Generated ... from the same story records as the epic and story files").
- Both `stories.json` and `work-map.json` are data copies "of the same facts" (README tables).
- All generator scripts live in IronFlow (`.dev/research/release-planning-20261124/scripts/` and `.../20261127/scripts/`), not in IronClaude. README line 3 says so.

No generated marker, yet built in bulk:
- The 73 Iteration 3 story files and 129 Iteration 4 story files have no "Generated" line. Their shared passages changed together in commits d473701b9, 9b647e653 (129 stories each), so they are generator output. Which script writes them: UNVERIFIED (I did not read `epic-files4.py` or `addendum-files.py`).

Hand edited or hand written:
- `planning-protocol/*`: hand-written by an agent from the run, then corrected by review (7ebca7930).
- `iteration-4/RYAN-BOARD-ACTIONS.md`: no marker; probably written by hand or a one-off (UNVERIFIED).
- E2B stories 354, 721, 761, 877, 901: Clay's owner instructions added in ee57a8701 (commit author clayphi).
- Story 922 and story 926: decision notes appended by the implementing PRs (7b46e8f88, 2f14dcfea).
- Epic E1-ryan.md: four decided-answer lines rewritten in ccc5fffd7, against the "Do not edit by hand" header.
- Generated epic and story passages changed by regenerating, never by hand, in the two correction rounds (9b647e653, 44335ccd9, c7b3d235b). The PR 1222 body says "source generation repaired rather than isolated copies".

Consequence for any skill (fact): the copies on IronClaude and the generators in IronFlow can disagree. The IronClaude folder has no way to rebuild itself, and a hand edit on IronClaude is lost at the next rebuild unless it is copied back to the inputs.

## 7. Coverage

Read in full (count 19 files):
1. IF/.dev/tasks/to-do/TASK-ITERATION4-FINALIZE-20261207/TASK-ITERATION4-FINALIZE-20261207.md
2. RP/BRIEF-branch-question.md
3. RP/BRIEF-release-and-post-release-testing.md
4. RP/BRIEF-release-skill.md
5. RP/briefs/00-SHARED-CONTEXT.md
6. RP/briefs/01-identity-file.md
7. RP/briefs/02-release-testing.md
8. RP/briefs/03-release.md
9. RP/briefs/04-post-release-update.md
10. RP/workers.tsv
11. RP/branch-brainstorm/seed-brief.md
12. RP/branch-brainstorm/adversarial/base-selection.md
13. RP/branch-brainstorm/adversarial/debate-transcript.md
14. RP/branch-brainstorm/adversarial/debate-r26-resolution-A.md
15. RP/branch-brainstorm/adversarial/debate-r26-resolution-B.md
16. RP/branch-brainstorm/adversarial/debate-r26-resolution-C.md
17. IF/.dev/onboarding-doc-20260831/clickup/ironclaude-iteration-3-20261128-push-receipt.json
18. IC-int .dev/iterations/iteration-4/README.md
19. IC-int .dev/iterations/iteration-3/README.md
Also read in full: handoff-pr-body.md and handoff-fix-pr-body.md (IF/.dev/research/release-planning-20261127/, 48 and 36 lines; the task said another agent had read them, I read them anyway).

Read in part:
- IF/.dev/coordinator/live/tracker.md: lines 40 to 84 in full; lines 1 to 39 only by grep for "iteration" and "iteration 3".
- RP/branch-brainstorm/adversarial/diff-analysis.md: first 40 of 138 lines. enrichment/ic-side-facts.md: first 30 of 199 lines.
- The other 4 receipt files in the clickup folder: top-level keys and a 900-character cut of two of them; sizes and times from `ls`.
- check-handoff-regressions.py: first 40 of 50 lines and a function grep. check-workmap.py: docstring and first 25 lines. clickup.py (agent-work-report): function list only.
- 21 IronClaude commits: every full message and file-group list; diffs of README, epics and sample stories only, condensed to changed lines. The 129 and 58 story diffs were not read one by one.
- PR 1221 and 1222: metadata and the four review comments, first 420 characters each (gh GET).
- stories and headers: first 6 lines of every `.md` under iteration-3 and iteration-4 (for generated markers); stories 289 and 1093 headings; WORK-MAP, ORDER-BY-OWNER, RYAN-BOARD-ACTIONS, features E2 and E2-F1 heads (6 lines each).
- planning-protocol files: sizes and first 8 lines only (another digest covers them).

Not read (sampled by name or not at all):
- RP/branch-brainstorm: variant-1, variant-2, variant-3 (about 1,000 lines), debate-r1 advocate A, B, C, debate-r2 rebuttal A, B, C, invariant-probe.md, scoring-qual-pass1/2.md, scoring-quant.md, enrichment/coder-side-facts.md, enrichment/past-testing-facts.md, scoring/ scripts and run logs. File names and line counts only.
- RP/raw/ (27 files): listed by name; none opened. Names include issue-826, issue-571, issue-429, issue-354, issue-731, issue-868, pr-349, 640, 657, 662, 831, 844, 856, 866, 897, 1223, 1229, branch-protection doc, v5.0.0 and v6.0.0 post-release reports and manifests, v6.0.0 and v6.1.0 release notes.
- /home/coder/workspaces/worktrees/IronClaude/release-branch-model-brainstorm/.dev/brainstorms/20261208-release-branch-model/merged-requirements.md (79,748 bytes): exists, not read.
- IF/.dev/research/release-planning-20261127/PROCESS.md and PROTOCOL-RELEASE-PLANNING.md.reference: not read (one grep line from PROCESS.md l.83).
- epic-files4.py, addendum-files.py, william-addendum-files.py, by-owner-table.py, apply-iter4.sh: not read.
- Coder repo facts (monitor, bashrc.skel, coder-template-main.yml): taken from the brainstorm files above, not re-checked.

Unverified items in this digest, each marked in place: who created the Iteration 3 ClickUp tasks; why E1, E2, E2B, E4B, E1B are not in that receipt; which script writes the story files; whether PR 1222 needed a lint repair; sibling receipt contents beyond their keys; whether `RYAN-BOARD-ACTIONS.md` is generated.

Status: COMPLETE (all 7 sections filled). Facts for later design only; nothing here is a design.
