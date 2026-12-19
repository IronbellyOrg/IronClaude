Status: complete

# Procedure review: how Iterations 3 and 4 were planned

Written 10 Dec 2026 (US Central) for the iteration-planning skill design. Read-only review: nothing was built, committed or written to GitHub. Sources are in IronFlow (`.dev/research/release-planning-20261124/` = run A, Iteration 3; `.dev/research/release-planning-20261127/` = run B, Iteration 4) and IronClaude `origin/integration`. Eight digests under `digests/` (A to H) hold the detail behind every table here; this file is the reading of them, with every claim traceable to a digest line, a PROCESS.md line or a protocol line.

Short names: P = `PROTOCOL-RELEASE-PLANNING.md` (427 lines, 13 sections; byte-identical in IronFlow run A, run B `.reference` and IronClaude `.dev/iterations/planning-protocol/`, checked with `cmp`). PA = run A `PROCESS.md` (322 lines). PB = run B `PROCESS.md` (86 very long lines). SA, SB = the two `SPEC-RELEASE-PLANNING-RUN.md` files.

## 1. What this review found, in ten lines

1. The protocol (P) is the right base: 13 sections, 15 rules, steps 0 to 14, a refresh procedure, 45 failure rows. It was written from Iteration 3 only and never updated; Iteration 4 followed a copy of it and then extended or bypassed it in every section (section 3).
2. Iteration 4 added 34 changes P does not have (section 9): several repositories with keys, four people with repository access, a light-load person, a leaving person, owner gates, a cross-issue pass, carry-over and moves, an ongoing-work check, topological lanes, a producer self-check, multi-repository handoff files, board writes across repositories.
3. Scripts: 84 across both runs, no driver, no committed tests, 45 of 47 bash scripts hard-code the run folder, the repository table is typed in nine places, build order lives in PROCESS prose, and one-off apply scripts hold people and issue numbers as literals (digest B).
4. Hand work with a script-shaped hole: 16 TSV files of overrides, gates, routes and notes written by the session on owner instructions; every row has a dated reason; detection is scripted, the row is not (section 5).
5. No weights exist anywhere. Factors were applied as tier rules, sort keys and override rules; Clay never gave numbers (section 6).
6. Capability and capacity have no data file. They were handled as rulings: who can push where, who is light, who is leaving, what is design-shaping (section 6.3).
7. Review: 31 reviews, 52 blocking findings in two runs; live-state drift and owner or person inconsistency are 26 of them; most were found by reviewers, then turned into checks (section 7).
8. Even after that, Codex and Augment found three defects in the published Iteration 4 handoff; the fix was in the generator plus a regression script (section 11).
9. Clay's rules that shape the skill: nothing waits on the owner, no time estimates, whole themes to one person, nothing closed on any list, agents hold their own sequencing, never an issue number alone, Central time. Several of his rulings are written in neither PROCESS file (section 10).
10. The design has to settle thirteen contradictions between the sources (section 13) and align with the release identity-file work already in flight (section 12 item 9).

## 2. Coverage: what was read in full and what was sampled

The source list (`briefs/iteration-planning-sources.md`) asked for every planning, decision, process, protocol, spec, script, template, prompt, QA and log file in full and a sample of the big data folders. That was not fully met. What was read, by whom, and what was not:

**Read in full by this session (the author of this file)**

| Source | Size read |
|---|---|
| The brief and the source list | 2 files, all lines |
| `PROTOCOL-RELEASE-PLANNING.md` (the primary source) | all 427 lines, in four reads; copies compared with `cmp` (identical) |
| Run A `PROCESS.md` | all 322 lines |
| Run B `PROCESS.md` | all 86 lines (they are very long; the top block of 11 lines is the 7 Dec resumption status) |
| IronClaude skill rules and model skills (`ic-skill-rules-and-models.md`, R1 to R24) | all 129 lines |
| IronClaude `sc-coordinator-protocol/SKILL.md`, `commands/coordinator.md`, `sc-closeout-protocol/SKILL.md`, `commands/brainstorm.md` | all lines; first 60 lines of `sc-issue-protocol/SKILL.md`; the file list of the closeout feature commit `8b2ce556c` |
| Digest H (Clay's rulings from transcripts) | all 280 lines |
| Digest B (scripts) | all 544 lines |
| Digest G (other sources and handoff history) | lines 1 to 300 (sections 1 to 6; section 7 is its coverage list) |
| Digest E (plan folders) | lines 61 to 478 (sections 2 to 11) |
| Digest A (protocol and spec) | lines 145 to 371 (sections 4 to 11; sections 1 to 3 repeat the protocol, which was read in full) |
| Digest D (gates and failures) | lines 1 to 130 (gate inventory, all QA rounds, defect classes) |
| Digest F (workers, logs, cards, status) | lines 1 to 100 and 365 to 467 (prompt kinds, hand-written dispatch prompts, loose status documents, briefs, its coverage list) |
| Digest C (templates and outputs) | lines 98 to 292 (output documents, published handoff structure, TSV formats, gaps) |

Not read by this session in digest form: A 1 to 144, C 1 to 97 (template inventory, prompt pattern, QA check lists), D 130 to end (mechanical-check catalogue, owner approvals, board-write proofs, supervision, caps, regressions), E 1 to 60 (folder map), F 100 to 365 (logs, cards, xlink, overlap, snapshots), G 300 to end. Their facts appear here only where a PROCESS line or another digest confirms them.

**Read by the eight digest agents, as each reports its own coverage** (counts are the agents' own; digest C reports no coverage list, so its counts are UNVERIFIED)

| Digest | Read in full | Sampled | Not read |
|---|---|---|---|
| A protocol and spec | P (both copies), SA, SB, the IronClaude maintained copy diffed | PROCESS files by grep only | none of its list |
| B scripts | 29 run A scripts and 55 run B scripts, with `diff` between same-named files; no script was run | `/tmp/newcheck.sh` and `/tmp/cards-watch.sh` are gone | none (but see its 6 open questions) |
| C templates and outputs | UNVERIFIED (not reported) | sample prompts, the published handoff folders through `git show` | ORCA checklist body |
| D gates and failures | QA verdict and finding sections of the 19 run A and 20 run B QA reports (exact count UNVERIFIED), the check scripts, apply logs | `supervision.log` (722 KB): head, tail and counts only | the finalize task and PR threads were not read by D |
| E plan folders | 76 of 403 plan files (45 in run A, 31 in run B) | 64 files (36 + 28), plus 13 `protocol-parts` files diffed against P | 250 files, mostly generated: 67 in run A, 183 in run B (128 story files, 35 feature files, `WORK-MAP.md` 1.1 MB, JSON) |
| F prompts, logs, cards, xlink | all 16 hand-written run B dispatch prompts; 14 of 30 run A prompts; about 29 of 81 run B prompts opened in any form (the card-batch siblings differ only by issue list, checked by diff on 3 pairs); 5 of 5 comments; 8 loose status documents | 1 of 26 xlink reports in full, 3 more by head; 2 card files of 46; no overlap report in full; no snapshot file read in content (1093 files only counted); 4 of 433 inputs; 130 of 742 lines of the ORCA checklist | about 22 xlink bodies, 90 heartbeat files, `board-live-7dec.json` |
| G other sources and history | 19 files (finalize task, 8 release-plan briefs and workers.tsv, ClickUp receipt, tracker lines 40 to 84, 21 handoff commits with diffs) | sibling ClickUp receipts by key names only | tracker lines 1 to 39 (searched, no match) |
| H transcripts | all 333 Clay-typed candidates in the main coordinator session (743 MB), 40 queued messages, 50 in the earlier coordinator session; keyword subsets in 5 more | 14 transcript files in all | about 26 files skipped as unrelated or old (Oct to Nov content); image blocks unreadable |

**What the gaps mean.** The unread items are repeated or generated instances (card-batch and xlink siblings, story files, JSON copies of the same map, raw snapshots); their shape and purpose are covered. The risk sits in three places: a rule that exists only in an unread xlink report, a QA finding whose evidence line was not read, and a transcript ruling phrased without the keywords H searched. Section 13 lists the specific doubts.

## 3. The protocol as the base, section by section, with what Iteration 4 did to each

P was written from Iteration 3 only (P line 7: "Nothing here is a claim about a second run") and never changed afterwards. Run B copied it as `.reference` and followed it as a base (PB line 13), so every Iteration 4 rule, rework and script change sits only in PB and the run B files. "Held" means run B did it as P says; "changed" means run B did it differently; "missing" means P has nothing on it. Detail per Iteration 4 change is in section 9.

| P section | What it holds | Iteration 4 verdict |
|---|---|---|
| 1 What it produces and never does | Output: the proposal Clay approves plus `RECOMMENDATION.md`; after approval a script writes Iteration, milestone, Priority and reads back. Never: write to GitHub before approval, decide for the owner, trust a "done" message | **Changed.** Run B had no `RECOMMENDATION.md`, no proposal file; its approval artefacts were the per-owner overview tables and the work map. GitHub writes in run B went beyond Iteration, milestone, Priority: board add, assignee add and remove, comments, a filed issue, on Clay's direct instruction (PB 62, 64, 67, 76, 83) |
| 2 Parameters | Repository, Project, iteration, milestone, people and shares, minimum issues, owned areas, Priority field, time zone, batch size 14, worker and reviewer agents, theme owners, model tier 1a | **Changed and extended.** Eleven repositories with key offsets; William (about 10 percent, XS and S); Leandro left; per-person repository access; dates read from the board; the model pin was broken (PB 23 ran on tier 1b and recorded a deviation) |
| 3 Roles, agents, skills | orchestrator, card worker, overlap agents, merge agent, 2 blind planners, debate orchestrator, decisions agent, re-check worker, 2 reviewers | **Held in part.** Blind planners, adversarial merge and decisions agent were not used. New roles: cross-issue (xlink) workers, a synthesis reviewer, a lead session per epic, a helper session, a supervisor script |
| 4 Rules in every step | 15 rules (files on disk, stub first, templated prompts, numbers from scripts, checker per file, independent live-read reviewer, read-only until approval, evidence, plain English, world moves, log as you go, no time estimates, no closed issue, leave out too-complicated, open questions never gate work) | **Held, with six additions** that PB marks "Rule for the protocol" (lines 35, 39, 49, 51, 53, 54) and that never reached P: every tier is accounted for; board read covers every Iteration; a worker's "decide inside the work" never reaches an owner hold, permission, spend or removal; lanes from a topological order checked by script; after a person change search every text for the old name and fix at the source; test a normaliser against a count of every reference in its input |
| 5 The procedure, steps 0 to 14 | 0 intake, 1 snapshot, 2 prepare, 3 cards, 4 overlap, 5 buckets and dependencies, 6 tiers, 6a expand, 7 decisions, 8 split, 9 recommendation, 10 review loop, 11 version check, 12 present, 12a work map, 12b work files, 13 apply, 13a release, 13b running, 14 close | **Changed.** Steps 7, 9 and 11 were skipped or replaced; 4 was widened by the cross-issue pass; 6a, 8, 12a, 12b and 13 were rewritten for several repositories and four people; four steps are new (ongoing-work check, carry-over and moves, producer self-check, handoff regression check). Table in section 4 |
| 6 Refresh procedure | 8 sub-steps, one pass | **Held, then stretched.** Run B refreshed five times (28 Nov, 1 Dec, 4 Dec, 6 Dec, 7 Dec); sub-steps 4 and 5 were first skipped and then done only after a reviewer found the gap (PB 71, 74); a full re-pull was unsafe once carry-over issues existed, so `refresh-snapshot-6dec.sh` replaced it (PB 84) |
| 7 Artifacts, scripts, templates | 23 scripts, 17 templates (counts do not match its own lists: digest A section 11 item 2) | **Missing for run B.** Run B has 55 scripts, 29 templates, 81 prompts; none of the 30 new scripts or the `-4` templates is described in P |
| 8 Mechanical checks | 12 checks and "what no check covers" | **Held, then much extended.** `check-workmap.py` grew from 14 to 20 numbered checks; `check-xlink.sh`, `check-handoff-regressions.py`, `ongoing-check.py` are new; `check-epic-files.sh` was left pointing at Iteration 3 (PB 82 R2-7) |
| 9 Watchdog and failure handling | Monitor loop, 10 and 15 minute ladder, completion = checker passes and file quiet 90 s | **Held for workers; changed for supervision.** Run B added `agent-watchdog.sh` (29 Nov) and `agent-supervisor.sh` (4 Dec) for story agents; a weekend with nothing supervised cost 22 hours (PB 65) |
| 10 What went wrong, 45 rows | failure table to row 45 (S33) | **Ends at 26 Nov.** Run B's failures (many more, recorded in PB 27 to 85 and tallied in digest D section 3) have no rows |
| 11 Timings | one table for run A | **Not repeated.** Run B spans 27 Nov to 7 Dec with five refreshes; no timing table exists |
| 12 Turning this into a skill | keep list (10), change or drop list, parameters, six open questions, "Not built" | **Open questions never answered in the record**: where the skill lives, whether it writes Priority, milestone name rule, whether it posts decision questions, theme owners confirmed. The "change or drop" list was followed in part: no blind planners, tiers instead of capacity, theme split; the "make scripts take parameters" item was not done (45 of 47 run B bash scripts hard-code the run folder; digest B section 3a) |
| 13 References | issue 731, BMAD record, issue 571, release procedure, issue 826, issue 702 | **Stale on one point.** P says the release path is a single integration to master pull request (owner rule, issue 826). On 8 Dec Clay replaced it with three long-lived branches (daily, staging, release) and one identity file per repository (digest G section 2.3) |

## 4. Every step both runs took, in order

Step numbers are P's. "S" = a script did it, "A" = an agent (`rf-analyst` worker or `rf-qa` reviewer) did it from a templated prompt, "H" = the orchestrating session did it by hand, "O" = the owner decided. Dates are US Central. Run A is 24 to 26 Nov, run B 27 Nov to 7 Dec.

| # | Step | Iteration 3 (run A) | Iteration 4 (run B) | Who | Gate or check |
|---|---|---|---|---|---|
| 0 | Intake and state of the repository | Asked for repo, Project, iteration, milestone, people, shares. Read org issue fields, Project iterations, milestones, default branch, version. Two misses: Priority field "had no options"; default branch change found only at refresh (PA S0a, S6) | Owner instruction of 27 Nov: all remaining issues in all repositories except Iroborus, same three developers plus William. Read next iteration dates from the board; William's login unknown (PB R1) | H | Facts logged in PROCESS |
| 1 | Snapshot and prior inputs | Three `gh` pulls by hand, stamped; pulled twice because 42 issues appeared in an hour (PA S1, S1a); parent links; prior work found (82 Backlog review comments) | `pull.sh` (new): 11 repositories, one KEY per issue (offset + number), `key-map.tsv`; parents read for IronClaude only | H then S | Time stamp, count, highest number |
| 2 | Prepare inputs | `prepare.sh`: per-issue inputs, batches of at most 14, card stubs, worker prompts | same script, other repositories get their own starting group | S | Stub count (inputs = manifest, placeholders = issues x 18) |
| 3 | Cards (18 fields) | 10 `rf-analyst` workers in 17 minutes, 134 cards; reviews of existing comments: 36 of 98 corrected | 11 workers in 12 minutes, 145 cards; `normalize-cards.sh` fixed bare keys | A, S | `check-cards.sh`, 0 violations |
| 4 | Duplicates and overlap | `check-overlap.sh pairs` (84 pairs), 3 chunk agents + 1 scan agent, 105 pairs | 55 pairs, 3 chunk + 1 scan, 74 pairs | S, A | `check-overlap.sh report`; heading repair script |
| 4b | Cross-issue (xlink) analysis | not done | After Clay asked on 27 Nov 12:32 PM: `xlink-pairs.sh` (231 pairs), 7 slices of whole buckets, 7 workers; later slices for new issues (24 reports in all), `apply-xlink.sh`; a synthesis reviewer found 8 blocking contradictions | S, A | `check-xlink.sh`; synthesis review; `gates.tsv` |
| 5 | Buckets and dependencies | one merge agent: 17 buckets, 66 dependency lines | one merge agent: 20 buckets (one per theme across repositories) | A, S | `check-buckets.sh` (cycles, rows equal cards) |
| 5b | Two blind selection plans and `/sc:adversarial` merge | done (35 minutes), then superseded the next day | dropped | A | none |
| 6 | Tiers | `tiers.sh` | same script (known gap: line 20 puts every ready story in tier 1) | S | none of its own |
| 6a | Expand to the owner's minimum | `expand.sh S`: base, A, F, Q waves; proposal 51, then 58 issues | `expand.sh S` with an empty decision list: tier 2 added as wave D; wave Q limited to XS, S, M for new issues; `large` dropped at tiers 1 and 2; umbrella parents out; 77, then 129 stories after refreshes and carry-over | S | `live-check.sh` refuses a closed issue (run A) |
| 7 | Owner decisions | decisions agent: 46 blocks with suggested answers, two review rounds | skipped by rule 15; open questions live in `questions.tsv` (189 rows) answered inside the work | A (run A) | `check-decisions.sh` (run A) |
| 8 | Split among people | `split.sh`: theme mode, ccsession to Clay, assigned keeps person | `split4.sh`: rules 0 (ccsession, IronOps and InfraDocs and Ironeye to Ryan, outsiders), O (person overrides), 1 (assigned), T (theme owner), W (light work for William); `WILLIAM_SHARE` | S, H | `check-workmap.py` checks 10, 16, 19, 20 |
| 9 | Build the recommendation | `rec-fragments.sh`, `rec-build.sh`, `RECOMMENDATION.md` (13 sections) | none | S | independent review |
| 10 | Independent review and fix loop | 14 reviews on 5 targets, 23 blocking findings | 17 reviews on work map, refreshes, carry-over, final; 29 blocking findings plus 8 in the xlink synthesis | A | PASS or FAIL; 2 fix cycles; run B reached 4 reviews with Clay's authorisation (PB 55) |
| 11 | Version and branch check | by hand: default branch, versions, tag, rule that MAJOR means breaking | not done | H | none |
| 12 | Present to the owner | chat message: counts, split, decisions, one question | chat plus tables: `OVERVIEW-BY-PERSON.md`, `ITERATION-4-BY-OWNER.md` (epic, feature (category), story), an HTML viewer, status documents | H, S | owner answers recorded in PROCESS |
| 12a | Work map (epic, feature, story, lanes, order) | `work-map.sh` with hand-written TSV inputs (epics, feature order, order hints, story overrides, cross notes, questions); 58 stories, 3 review rounds | `mapinputs.sh` generates most inputs; `work-map.sh` rewritten (lanes from selected set only, topological order, start conditions from live prerequisites); 4 reviews in the first loop and more after | S, H, A | `check-workmap.py` (new, 14 to 20 checks) |
| 12b | One work file per owner and per story | `epic-files.sh` + `check-epic-files.sh` (ten-break negative test); 4 epics, 58 stories | `epic-files4.py`: 3 epics, 36 feature files (new layer), 129 stories across repositories with a base branch each; self-check inside the generator | S | `check-epic-files.sh` (stale), `check-handoff-regressions.py` (new) |
| 12c | Producer self-check before any review | not present | `check-workmap.py`: "a reviewer should find nothing a script can find" | S | exit code |
| 12d | Ongoing-work check | none (manual "read what the owner has running") | `ongoing-check.py` on 2 Dec and 6 Dec: live state, closing and naming pull requests, worktree `issue-<n>`; 36 and 27 stories flagged PICKED-UP; routes, scope lines and status notes written for half-done work | S, H | owner approved the changes (PB 77) |
| 12e | Carry-over and moves between iterations | not applicable | 28 Nov nine issues moved from Iteration 4 into Iteration 3 for Clay, 30 Nov six for William, 30 Nov Orca cluster (14) to Clay, 4 Dec all 24 open Iteration 3 issues carried into Iteration 4; addendum work files for the moves | H, S | live board read of every Iteration, not only the milestone |
| 13 | Last re-pull and apply | `apply-approved.sh`: Iteration, milestone, optional Priority; dry run then `--apply`; 116 writes, 0 mismatches; 16 blocked-by links by a command that is not recorded | `apply-iter4.sh` (add to board, Iteration, assignee add; skips IronOps, InfraDocs, Ironeye), `reassign-6dec.sh`, three one-off apply scripts; 7 Dec: 129 planned, 117 read back OK, 12 skipped, 8 items added; 19 IB-Lea removals | S | dry run first; read before write; read back |
| 13' | Publish handoffs | PR 853, then addenda PRs (931, 962, 1028); messages for Ryan and Leandro in `messages/*.md` | PR 1221 (merged by Ryan before its 4 review comments were fixed), repair PR 1222; messages in chat | H, A | `/sc:pr-submit --monitor 3`, Codex and Augment reviews |
| 13a | Release and hand-off | `integration` to `master` by release PR 854 (25 Nov), install from master | Clay's release promotion; owners read from `master`; 7 Dec links on `master` still 404; by 10 Dec the files are on `master` (digest C section 5) | O | none |
| 13b | Running the iteration | one lead per epic, helper session merges ready PRs, agents per lane | supervised by `agent-supervisor.sh`; hand-written restart and start prompts (16 in the record) | H, S | supervision log |
| 14 | Close the record | PA final entries and the protocol | PB top "resumption status" block | H | none |
| R | Refresh | once (25 Nov 8:46 AM) | 28 Nov, 1 Dec, 4 Dec, 6 Dec | S, A, H | review loop per refresh (3 rounds on 1 Dec) |

## 5. Scripted, by hand, or ad lib

Source: digest B sections 1, 5, 6 (scripts), digest F section 1.4 (hand-written prompts), digest C section 8 (no template), digest E section 2 (override files).

**5.1 Scripted and checked.** Pull (run B), prepare, card stubs and checks, overlap pair lists, bucket and dependency checks, tiers, expansion, split, work-map build, overview tables, handoff file build, live check, ongoing check, producer self-check, apply with dry run and read-back, refresh archive. Roughly 84 scripts in two copies (29 in run A, 55 in run B); none has a committed test file; negative tests exist only as PA claims and one saved folder (`snapshots/neg-test-epic-files/`). There is no driver script: the build order lives only in PROCESS entries (PB 57: `split4.sh`, `mapinputs.sh`, `apply-xlink.sh`, `work-map.sh`, `overview.sh`, then `check-workmap.py`; PB 84 lists `apply-xlink.sh` before `mapinputs.sh`, which the source contradicts).

**5.2 Done by hand, with a script-shaped hole** (the facts are already in data the run holds):

| What | Who wrote it | Why it is a hole |
|---|---|---|
| `excluded.tsv` (85 rows), `in-set-additions.tsv` (30), `person-overrides.tsv` (63), `theme-owner.tsv`, `william-not.tsv`, `umbrella-exempt.tsv`, `dependency-overrides.tsv`, `assignee-exceptions.tsv`, `bucket-additions.tsv` (149) | the session on an owner instruction or a review finding; every row carries a dated reason | detection is scripted (`check-workmap.py` check 2, `ongoing-check.py`); turning a finding into a row is manual |
| `epics.tsv` goals, `gates.tsv` (32), `start-waits.tsv` (9), `progress-notes.tsv` (39), `route-overrides-4.tsv` (25), `scope-4.tsv` (3), `cross-notes.tsv` (31, typed inside `mapinputs.sh` and rewritten every run) | session or worker | judgment text; `epic-files4.py` detects that a route or scope is needed and stops, but cannot write it |
| `parents.tsv`, `project-ids.json`, `issue-types.tsv`, `prev-inset-6dec.txt`, `key-map-excluded.tsv` | unknown (no writer script found) | digest B section 1m: origin UNVERIFIED |
| GitHub blocked-by links (16 written 25 Nov) and IB-Lea removal from 19 issues | an unrecorded command | no script in either `scripts/` folder; only the read side is documented |
| Board read of open Iteration 3 items (carry-over), William's repository access read | live `gh` calls by the session | no script |
| `/tmp/newcheck.sh`, `/tmp/cards-watch.sh` | ad hoc | gone; `refresh-snapshot-6dec.sh` cannot run without its input |

**5.3 Ad lib (no template, no script):**

- Owner messages: run A `messages/ryan.md` and `leandro.md` (hand, one pattern); run B messages were chat only.
- Status and chase documents: `iteration-3-status-*.md` (two files, byte-identical), `waiting-on-ryan-20261203.md`, `546-approval-brief.md` (15 numbered decisions with Yes, No, recommendation), `FINDINGS-354-20261129.md`, `ORCA-UPSTREAM-CLUSTER.md` and its 742-line checklist, `ITERATION-4.html` (a hand-written viewer that only works from a web server rooted at the run folder).
- Sixteen hand-written agent dispatch prompts (`start-*`, `restart-*`, `fix-*`, `lead-*`, `issue-*`): restart after a lost terminal or workspace, unplanned repair, per-issue agents, filing issue bodies. They share a skeleton (owner's quoted words, where it stands, coordination paragraph, result file, blocker file) that no template holds.
- The QA prompts of run B refreshes (carry-over 4 Dec, three rounds; refresh 6 Dec, two rounds; the work map) were hand-edited copies of the QA template with a "What changed" section and inline checks (digest C section 8, item 9).
- Handoff PR bodies and the board-action list for the one person who could write to restricted repositories.
- ClickUp: Iteration 3 was pushed to ClickUp once (3 records, receipt `ironclaude-iteration-3-20261128-push-receipt.json`) with no visible script; Clay's 28 Nov request for new Leandro and William tasks is not in PB (digest H R35).
- The protocol itself was hand-assembled from 13 part files by `protocol-fill.sh`, and PROCESS entries were hand-written append-only.

**5.4 Duplicated facts.** The eleven-repository offset table is typed in nine places (digest B section 3b); the 14-step story workflow is copied into every epic file and again into every story file (129 story files average 12.9 KB, 1.67 MB in all); `In Iteration 4` is a data flag parsed by eight scripts.

## 6. Every factor that was weighed

Source: digest E section 3 and digest A section 4, checked against P rules 12 to 15 and PB. Clay's brief asks for priority, size or complexity, dependencies, blockers and relationships, parent links, carry-over, claimed or in progress, ownership, capability, capacity, a lighter load for newer people. Every one of these was weighed, but **none had a numeric weight**. Digest H (section 3.2) found no weight or scoring formula in anything Clay typed: the weights are tier rules and sort keys written by the planning session. The one numeric table (XS 0.25, S 0.5, M 1.5, L 4, XL 8 working days) was Clay's target of rejection (rule 12) and survived only in the specs, the selection templates and a load comparison in PB 61.

**6.1 Selection: is the issue in this iteration at all**

| Factor | Where it comes from | How it decided | Applied by |
|---|---|---|---|
| Iteration fit on the card (ready, needs-dependency, needs-decision, hold, too-large, close-candidate, stale) | card field written by a worker | becomes a tier: 1 ready; 2 needs-dependency with every dependency in tier 1 or 2; 3 needs-decision; 4 hold, too-large, close-candidate, stale | `tiers.sh` |
| Open owner question | card, decisions agent (run A) | never excludes an issue (rule 15). Wave A = decision with a suggested answer, answered by the recommendation; wave Q = small (XS, S, M) with no suggestion, the story owner decides at the start. Exception that run B added: an owner hold, permission, spend or removal is a gate and is never decided inside the work | `expand.sh`, `gates.tsv` |
| "Not now" answers | read by a person from each suggested answer | a suggested answer that says do not build now, or whose option needs a left-out issue, keeps the issue out | `not-now.tsv` (hand), run A |
| Architecture change (none, moderate, large) | card | large = left out, with everything that waits on it; never offered to reach a count (rule 14). Run B: also dropped at tiers 1 and 2 | `expand.sh` |
| Size | card | orders work and gates wave Q (XS to M); it is not a capacity limit | `expand.sh`, sort keys |
| Owner minimum count | owner (50) | reached only by adding waiting-on-a-decision issues, never by lowering the bar or adding large changes | `expand.sh` (run A) |
| Hard dependency closure | card, merge agent, xlink | a candidate stays in only if every issue it depends on is in (greatest fixpoint); behind a left-out issue = left out | `expand.sh` |
| Parent and sub-issue links | GraphQL `parent{number}` | a parent with open sub-issues is an umbrella and is not selected; P 2c says an umbrella is in only if all real sub-issues are in (SA 3.9.8 says never selected); run B followed SA. A parent that is real work is exempt | `expand.sh`, `umbrella-exempt.tsv`; `parents.tsv` went stale (28 Nov to 6 Dec) and let two parents in |
| Carry-over from the previous iteration | live board read of every open Iteration 3 item | all 24 open Iteration 3 issues joined Iteration 4 on 4 Dec (Clay: with or without a pull request); each needs a status note, and a route when code is merged | `in-set-additions.tsv`, `progress-notes.tsv`, `epic-files4.py` self-check |
| Moved into the previous iteration on request | Clay | leave the set; get addendum work files | `excluded.tsv`, `addendum-files.py` |
| Claimed, assigned, work in progress | assignees, closing and naming pull requests, worktree `issue-<n>`, Orca terminals | "not planned again"; the story says continue the claim or the open pull request | `ongoing-check.py`, `excluded.tsv`, `scope-4.tsv` |
| Closed, in a release milestone, already on the board in another iteration | live reads | out of the plan; board read must cover every Iteration (issue 891 had the Iteration field and no milestone) | `live-check.sh`, `check-workmap.py` check 2, `excluded.tsv` |
| Duplicates and overlaps | overlap agents; xlink workers | link, merge scope, or propose a close (a proposal only) | overlap report, `apply-xlink.sh` |
| Milestone and version rule | release procedure | MAJOR means breaking changes; the name is the owner's choice | hand (run A step 11 only) |
| Priority (Urgent, High, Medium, Low) | organization issue field | orders inside a bucket and a story's sort key; proposed changes are shown, not written | merge agent, `bucket-rows.sh` |

**6.2 Order: what happens first**

Sort key of a story inside a feature (work-map.sh in run B): same-person prerequisite or merge-scope partner first, then Iteration 4 before Later, then Priority, then number of issues it unblocks, then Complexity (Simple, Medium, Complex), then Size, then number. Hard dependencies build lanes (a lane = stories that share a prerequisite or one scope; lanes run in parallel, stories inside one run in sequence). Partial dependencies join a lane and show "after #N, partial: only <part> waits"; `conditional` links are skipped for ordering. A start condition that is a state of the world (for example "after the watcher has run live for seven days") sits in `start-waits.tsv`. Order never depends on an open question (rule 15) or on a time estimate (rule 12).

**6.3 Assignment: who does it**

| Factor | Rule | Source |
|---|---|---|
| Owner-owned area | ccsession work goes to Clay, found by title and (from 28 Nov) by card theme; all reflect and review-quality work to Clay (6 Dec); the Orca catch-up cluster to Clay (30 Nov) | Clay's rulings R9, R41, R48, R66 (digest H) |
| Repository access | only `ironbelly` can push to IronOps and InfraDocs, so those are Ryan's; Ironeye is Ryan's only because Clay's account is read-only there; William can push to IronClaude, IronOrca and IronFlow (read on Coder, Ironeye and others, none on GFxAI) | PB 69, 78, 79; `split4.sh` |
| Already assigned on GitHub | stays with that person (the work may be claimed) | `split4.sh` rule 1 |
| Theme (bucket) owner | a whole theme goes to one person; no balancing across themes | Clay R11; `theme-owner.tsv` |
| Light load for the newest person | William: XS or S, tier 1, no architecture change, no dependency, not in a shared-scope pair, not security, permission, ruleset or worker-contract work, not Ironeye, not design-shaping, only IronClaude and IronFlow after 6 Dec; share about 10 percent; `WILLIAM_SHARE=0` plus hand picks held him to four stories on purpose ("a small fourth person is not padded to a quota"). Clay's 4 and 6 Dec rulings then gave him most of Leandro's work, in bundles of similar work | PB 32, 36, 49, 60, 66, 69, 78, 79, 83 |
| Leaving person | Leandro: an `IB-Lea` assignee is ignored; his work goes mostly to William, some to Ryan or Clay, only where the person can push; removal from 19 open issues | PB 79, 83; `split4.sh` |
| Same owner for the same subject | xlink workers propose one owner when two issues build one step; applied as person overrides | `xlink-same-owner.tsv` (25 rows) |
| Work already run by someone | stays with them | run A `person-overrides.tsv` (#442) |
| Balance | counts, and a rough weighted load (XS 0.25, S 0.5, M 1.5, L 4) reported as "Ryan 49, Clay 39.5, Leandro 33.25" in PB 61 although rule 12 bans day estimates | PB 61 |
| Capability (who can do which kind of work) | **no data file exists**. Capability was expressed as case-by-case rulings: "needs host investigation, not a package edit" (10505 to Clay), "needs an organization owner" (rulesets, to Ryan), "not design-shaping" (William). Clay's request to review how each person works (R59 in digest H) produced no planning rule | digest E section 2.1; digest H section 3.3 |
| Capacity | never estimated in days or issues per person. Clay's own rates ("10 to 11 issues per person is 2 days", "agents run many in parallel") were used as statements, not parameters. His later request (28 Nov, issue 721) that time projections come from evidence in the team's own repositories and add human response time conflicts with rule 12 and is unresolved | digest H R6, R10, R39, R42 |

## 7. Where the runs went wrong or needed rework

Sources: P section 10 (45 failure rows to 26 Nov), PA and PB entries, digest D sections 2 and 3 (every QA round), digest G section 5 (post-publication fixes). Counts are digest D's own tally of blocking findings: run A 14 reviews with a verdict, 23 blocking findings, 5 targets; run B 17 reviews, 29 blocking findings, plus 8 blocking contradictions in the xlink synthesis; two run B review rounds never finished (carry-over round 3, refresh 6 Dec round 2). All six run A rounds on the work map (3) and the work files (3) ended FAIL and were closed by the 2-fix-cycle cap, not by a PASS; run B's first work-map loop needed four reviews with Clay's authorisation for the fourth.

**7.1 Defect classes, ranked by recurrence in review** (digest D section 3)

| Rank | Class | Count (A + B) | Typical case | Mechanical check that exists | Not covered by a script |
|---|---|---|---|---|---|
| 1 | Live-state drift: a fact changed after the snapshot | 5 + 9 | PR 762 merged into `master` only, so #540 and #555 were still open (A); #895 closed but "start now" (B); #950 claimed on 30 Nov; #770's PR 1204 merged with no status note | `live-check.sh`, `check-workmap.py` check 2, `ongoing-check.py`, read-before-write in the apply scripts | state of pull requests named in a card (done once by hand: 49 references); open pull requests for a story (found by a reviewer) |
| 2 | Owner or person inconsistency | 5 + 7 | a decision asked what Clay had already answered (#553); "The owner (Clay)" left in a story that moved to Ryan; ccsession rule applied by title word only (#926); #958 moved to Ryan on a false reason | `check-workmap.py` checks 6, 10, 11, 15, 16, 17, 19, 20 | a suggested answer against an earlier owner comment; a reason text against the live issue body |
| 3 | Producer broke a planning rule | 5 + 4 | a time estimate used as a reason; "wait for Clay" in an agent instruction; umbrella parents selected; a `large` issue selected; a wrong hard dependency from the xlink step | `expand.sh` rules added after each finding, `check-buckets.sh` cycles | time estimates in text; "nothing waits on the owner"; `parents.tsv` age |
| 4 | Text fixed at the wrong source, or a generator or normaliser lost data | 1 + 4 | override added instead of fixing the source; connected-decision normaliser lost 28 references; generator dropped Route and Scope lines for carried-over stories | `check-workmap.py` checks 3, 7, 12, 18; generator self-check; `check-handoff-regressions.py` | the self-check is a phrase list; `check-epic-files.sh` still targets Iteration 3 |
| 5 | Gate or safety bypass | 4 + 0 (plus 4 of the 8 synthesis items) | #837 shown ready though it needs Clay's go per repository; a recommended answer that would close live Orca Runs; a route that said a comment lifts the ship gate | `gates.tsv` with `check-workmap.py` checks 8 and 17 | deciding that a story needs a gate: only reviewers found them |
| 6 | Lane or start-condition error | 0 + 3 | lanes chained Later stories ahead of Iteration 4 stories; a person change put a prerequisite after its dependent | `work-map.sh` error, `check-workmap.py` checks 4 and 5 | none left |
| 7 | Required item missing | 2 + 1 | open rulings absent from stories; files not on `integration`; the approved relay plan not in a new checkout | `check-handoff-regressions.py` | missing input outside the generated files |
| 8 | Count or derived file out of date | 1 + 1 | `RECOMMENDATION.md` older than the facts it was built from | `check-workmap.py` check 14; "no review starts until the last change" is prose only | file-age comparison |

**7.2 Producer-side script and process defects** (found by the producer, not a reviewer; digest B section 4e)

- Quoting and shell: whitespace separator merged empty fields; a placeholder marker quoted in a template header; an apostrophe in a comment inside a single-quoted awk program broke `tiers.sh` (run A) and `mapinputs.sh` (run B, where a comment also commented out `{print}` and lost every story note); `FILENAME==ARGV[1]` read one file twice and hid a two-owner pair (#409 and #706); `comm` broke on keys of different width.
- Checkers wrong more often than the work: 11 of the first 14 `check-buckets.sh` violations were checker bugs; `check-cards.sh` rejected a real pull request number and free prose; globs `XLINK-0*` skipped reports 10 and later.
- Re-running the wrong mode destroyed work: `check-overlap.sh pairs` overwrote four chunk reports; a full `pull.sh` brought 46 uncarded issues and would have dropped the 24 carried-over ones; `refresh-cards.sh` aborted on an empty batch.
- Build order lives in prose: `mapinputs.sh` empties `questions.tsv` that `apply-xlink.sh` fills; `deps-sync.sh` added lines after the Notes heading and every `apply-xlink.sh` run then appended after Notes.
- Shared `/tmp` files with fixed names (`/tmp/cardfacts.tsv`, `/tmp/cur-open.txt`): two runs at once would collide.
- Agents: two overlap agents deleted pair headings; a merge agent and a card worker were silent 10 to 11 minutes while reading (nudges crossed with finished work); a stub return contract was read as the final result; a review started reading a file that was rebuilt under it.

**7.3 Rework driven by the owner** (P rows 11, 21 to 27, 31, 33 and PB):

1. 24 Nov: 21 issues "doesn't seem like enough"; then "at least 50", "your time estimates are horrible" (capacity-shaped planning rejected twice).
2. 25 Nov: #487 and the large changes must not be offered; split whole themes, not issue by issue; no closed issue on any list; ccsession to Clay.
3. 25 Nov 12:04 PM: "nothing waits on me": 23 stories gated on answers, seven issues kept out for an open question, ordering by "how soon they can start" all had to be redone.
4. 25 Nov: agents must not assemble their work from four documents or from issue comments: one file per owner and per story, GitHub blocked-by links, and the claim changed to read them (PR 850) before the iteration was pushed. Scope the planning session added unasked (the watcher, a second claim change) was cut.
5. 25 Nov 8:08 PM: "we cannot start if it is not on master": the claim change and work files were merged to `integration` only.
6. 27 Nov: cross-issue analysis asked for after the first work map review; 8 contradictions found.
7. 28 Nov to 6 Dec: nine moves between iterations or people, each with its own apply script, addendum files and QA.

**7.4 Process and environment failures**

- A workspace crash (24 to 25 Nov, about 15 hours) lost every session but no file; a second crash on 2 Dec at 1:00 PM killed the helper that was applying a rebuild; a weekend with no supervisor lost 22 hours (PB 65); issue agents died with each workspace restart and were relaunched from disk with hand-written prompts.
- The planning run's own final review of the Iteration 4 package passed (`QA-FINAL-7dec`), and Codex and Augment still found three instruction conflicts on the publication pull request 1221 (section 11).
- The planning session acted on stale reads: an agent told to fix a thread on a pull request that Ryan had already merged; a duplicate issue filed two minutes after Clay's own; a stop of Clay's task without looking at what he had running.

## 8. What changed between Iteration 3 and Iteration 4

Sources: digest E section 10, digest A section 9, digest B section 4, digest C section 5, PB.

| Area | Iteration 3 (run A, 24 to 26 Nov) | Iteration 4 (run B, 27 Nov to 7 Dec) |
|---|---|---|
| Scope | one repository (IronClaude), 134 open issues, 133 after the first refresh | 11 repositories (Iroborus excluded), 145 issues at the start, 214 rows after four refreshes, 129 stories at the end |
| Issue identity | issue number | KEY = number for IronClaude, offset + number for other repositories (Coder 10000 ... GFxAI 95000), `key-map.tsv`; five-digit numbers in text are keys |
| People | Ryan 3/8, Clay 3/8, Leandro 1/4; William an outsider holding two issues | Ryan, Clay, William (fourth, light load); Leandro removed on 4 and 6 Dec; final 129 stories: Ryan 45, Clay 60, William 24 |
| How the set was cut | capacity cut lines and two blind plans, then replaced by tiers and "at least 50, nothing too complicated" | tiers and waves from the start, no capacity, no blind plans, no decisions step |
| Decisions | 46 decision blocks, 26 with a suggested answer | `DECISIONS.md` empty; 189 open points per story in `questions.tsv`; owner gates (32 rows) for holds |
| Cross-issue analysis | overlap pass only (105 pairs) | overlap (74, then 214 pairs) plus 24 xlink reports, 625 adjustment rows, 1,605 "take into account" rows; synthesis review |
| Dependencies | one list of hard edges (a few `conditional`, one `partial`) | hard, `partial`, `conditional`, "umbrella edge", "completion constraint"; edges to issues outside the set listed separately; `start-waits.tsv` for states of the world |
| Hierarchy outputs | epic (per person) and story files; features exist only inside the map | epic, feature index files (36) and story files; 129 stories each with repository, base branch and start checks |
| Handoff files | 58 stories in 4 epic files; addenda E2B, E4B, E1B later (15 more stories); `ORDER-BY-OWNER.md` | 129 stories in 3 epic files, 36 feature files; `RYAN-BOARD-ACTIONS.md`; no order table in the folder |
| Handoff read point | an IronClaude checkout of `integration` | `master` after Clay's release promotion (7 Dec revision); each story keeps its own base branch (`integration` for 85, `main` for 44) |
| Owner artefacts | `RECOMMENDATION.md` (13 sections), `EXPANDED-PROPOSAL.md`, `APPROVED-LIST.tsv`, owner messages as files | `OVERVIEW-BY-PERSON.md`, `ITERATION-4-BY-OWNER.md`, an HTML viewer, status and approval briefs, chat messages |
| Board writes | Iteration and milestone for 58 issues, 116 writes, 16 blocked-by links | add to board, Iteration, assignee add and remove across repositories; no milestone; 12 writes left to the only account that can make them |
| Ongoing-work awareness | `live-check.sh` and notes per story | `ongoing-check.py` three times; progress notes, routes, scope lines |
| Carry-over | not applicable | 24 open Iteration 3 issues carried over on 4 Dec; nine issues moved from Iteration 4 into Iteration 3 for Clay (28 Nov) and six for William (30 Nov); the 14-issue Orca cluster given to Clay and parked in Iteration 4 (30 Nov); each by a one-off script |
| Refreshes | one | four, plus the 7 Dec resume; the refresh itself needed a script change |
| QA | per target, 14 reviews | per refresh and per rebuild, 17 reviews; producer self-check before each; fourth review allowed once |
| Scripts | 29, all bash and jq (a hook blocked bare Python) | 55, seven of them Python run with `uv run --no-project python`; one-off apply scripts per owner decision |
| Model | tier 1a pinned (from 25 Nov 10:32 AM); earlier work redone on it | session on tier 1b; recorded as a deviation |
| Spec | `SPEC` with 9 steps | same body plus a 7-line addendum; its step numbers do not match the protocol's |
| Protocol | written during and after run A | copied unchanged; never updated |
| Time span | about 2 h 15 min of step time plus a 15 hour crash | 10 days with five rebuilds; no timing table |

## 9. Iteration 4 changes the protocol is missing (each one)

P has no text for any row below (digest A section 11 item 1 searched P for `topolog`, `padded`, `authority`, `key-map`, `xlink`, `gates.tsv`, `start-waits`, `excluded.tsv`, `person-overrides`, `pull.sh` and `William` and found none). Each row is a change, rule or correction that lives only in PB, a run B script, a Clay ruling or an IronClaude commit. "Design must" is the need the row puts on the skill; it is not yet a design.

| # | Iteration 4 change or rule | Evidence | Design must |
|---|---|---|---|
| M1 | Several repositories in one plan: one KEY per issue (offset + number), `key-map.tsv`, repository shown in every story, `gh --repo` per issue, per-repository default branch read live, `known.txt` includes keys | PB 17 to 20; `pull.sh`; digest B 3b | take the repository list and key scheme from config, never from a typed table (the offset table is typed in nine places today) |
| M2 | More than three people; people differ by login, repository access and capability; the writer account may be read-only on some repositories, so some board writes belong to another person | PB 22, 67, 69, 77, 78; `RYAN-BOARD-ACTIONS.md` | config holds, per person, login, role, push access per repository, can-be-assigned flag; the apply step skips and lists what the writer cannot write |
| M3 | Light-load person: filter rule, share, hold at a hand-picked count, "a small fourth person is not padded to a quota", no design-shaping work, no security or permission work, no work another person owns, changes over four rulings | PB 32, 36, 38, 49, 60, 66, 78, 79, 83 | a per-person `load: light` profile with explicit eligibility filters and a stated maximum, not a hard-coded name |
| M4 | A person leaves: ignore their GitHub assignee, reallocate by theme bundle, only to people who can push, remove assignments by script, list what cannot be removed | PB 11, 79, 83 | a `status: leaving` or `left` field in config and a reallocation pass with its own check |
| M5 | The decisions step was skipped by rule 15; open questions live in `questions.tsv` and are answered in the work | PB 31, 44 | decide whether the decisions agent stays; keep `questions.tsv` and the recommended-answer rule |
| M6 | Cross-issue analysis: candidate pairs from files, identifiers, title words and references; slices of whole buckets; ISSUE and PAIR blocks; adjustments in three exact forms (`add-dependency`, `add-overlap`, `same-owner`); applied to plan files only; synthesis review | PB 44 to 49; `xlink-*.sh`, `check-xlink.sh`, `apply-xlink.sh` | make it a numbered wave with its own checker and apply step; the synthesis review is a gate |
| M7 | Owner gates: a story with an owner hold, permission, spend or removal carries a gate that wins over any recommendation; a worker's "decide inside the work" must never reach one; 22, then 27, 29, 32 gates | PB 49, 51, 56; `gates.tsv`, `check-workmap.py` checks 8 and 17 | an authority check in the cross-issue and questions waves; gates are first-class data |
| M8 | Selection must account for every tier (in + out = all); tier 2 as wave D; wave Q limited to XS, S, M for new issues; `large` dropped at tiers 1 and 2; umbrella parents never selected, `parents.tsv` rebuilt live | PB 35, 72, 85 | the selection script emits one row per issue with a closed reason vocabulary and a count check |
| M9 | Dependency kinds hard, partial, conditional; completion constraint; start state of the world (`start-waits.tsv`); prerequisites outside the set (`ext-open.tsv`, "Iteration 3 #N") | PB 38, 55, 76 | one dependency grammar in a ref; checker models all kinds |
| M10 | Carry-over: read the board for every Iteration, not only the milestone; every open issue of the ending iteration joins the next unless the owner says otherwise; each needs a status note and, if code merged, a route or scope line; the refresh must not drop them | PB 39, 79, 81, 84 | a carry-over wave at the start of an iteration after the first |
| M11 | Moving issues between iterations or people mid-run: snapshot first, board write, plan files (`excluded.tsv`), addendum handoff files, a message; the one-off scripts | PB 62, 67, 68 | a `move` operation with the same write, read-back and handoff steps as the main flow |
| M12 | Ongoing-work check: live state, closing and naming pull requests, worktree `issue-<n>`, Orca terminals; claimed with an agent running means "not planned again"; stories get a Route and Scope line for half-done work; a self-check stops a build that lacks them | PB 77, 85; `ongoing-check.py`, `epic-files4.py` | a gate before approval; its facts feed the story file |
| M13 | Lanes only from the selected set; built from a topological order and checked mechanically; any person change triggers a rebuild and a search of every text for the old person's name; fix the text at its source, not by override | PB 38, 51, 53 | the build order is code, not prose; a person-change regression check |
| M14 | Producer self-check before any review: `check-workmap.py`, 20 numbered checks, "a reviewer should find nothing a script can find"; grew from defects the reviews found | PB 55, 59 to 69 | a checker per output; each reviewer finding becomes a check |
| M15 | Handoff files for several repositories: epic per owner, feature index (a new layer), story files with repository and base branch, README, restricted-writes list for one account; generator `epic-files4.py` with a self-check | PB 79, 81 to 85; digest C section 5 | templates for each, with the base branch and the access note as fields |
| M16 | After publication three defects were found by Codex and Augment: partial prerequisites emitted as whole-story launch checks; generated `next-steps.md` could override the owner's route and skip brainstorm and design; "simple bug has no plan" contradicting a required plan step; then an actual-blocker preflight; `check-handoff-regressions.py` | digest G 5.1 (commits 9b647e653, c7b3d235b) | the regression script is a gate before publication; negative witnesses are kept |
| M17 | Owner rule of 2 Dec: no issue skips brainstorm and design, whatever its size | PB 78; `epic-files4.py` routes | story routes read from the claim skill, with this rule as a test |
| M18 | Board writes across repositories: add item by node id, Iteration by option id, assignee add (check the login is in the response), assignee remove, skip read-only repositories, skip closed issues, read back; the single-repository `apply-approved.sh` could not do this; read-back mismatches did not change the exit code in three scripts | digest B section 2 | one apply script with a plan file, a dry run default, a read-back that fails the run, and a restricted-write report |
| M19 | Review loop: the cap (2 fix cycles) was reached on 27 Nov and Clay authorised a fourth review; several late changes were "not independently reviewed"; refresh reviews are separate loops | PB 54, 55, 62, 68, 69, 76 to 78 | state what happens at the cap and which changes are exempt from a review (none by default) |
| M20 | Model pin was broken (tier 1b) and recorded as a deviation; P says stop at step 0 | PB 23 | decide whether the skill pins a tier; the design cannot copy a rule that run B itself ignored |
| M21 | "Merged" is not "delivered": production `master` after Clay's release; the first publication PR was merged by Ryan before its review comments were fixed | PB 9, 10; digest G 2.4 | the published read point is a config value, and the handoff text says it |
| M22 | Refresh steps 4 (re-check changed issues) and 5 (read every pull request a card names) were skipped, then found by reviewers; `known.txt` must be rebuilt; a full re-pull is unsafe after carry-over | PB 71, 74, 84 | the refresh is one script with these steps built in |
| M23 | Supervision of long-running story agents: watchdog, supervisor, restart prompts from disk, "put something in place that forces you and the lead to stay on top of things" | PB 65; digest F 1.4; Clay R40 | decide whether supervision is in the skill or in the coordinator; at least state the boundary |
| M24 | Status and chase documents: iteration status table (state, PR, ongoing work), "waiting on a person", approval brief (what yes does, decisions with Yes and No lines, settled without asking, defects in the plan), findings, cluster page | digest F section 7 | templates for the three that recur |
| M25 | Clay's formatting rules: Central time only; never an issue number alone (one line on what it is); questions say what, why, recommendation, one line per answer; owner tables by owner with epic, feature (category), story; markdown text he can paste; answers in the message, not buried | digest H R2, R15, R17, R52, R57, R64 | an output-style section in the skill for every owner-facing file |
| M26 | Evidence-based time projections (issue 721) conflict with rule 12 ("no time estimates") | digest H R39, R42 | resolve explicitly; recommendation in design |
| M27 | Messages for owners: ready to paste, with links, start steps, what needs the person; run B delivered them in chat only | PB 10; digest C section 7 | a template |
| M28 | ClickUp: Iteration 3 was pushed once with no script; Clay's 28 Nov request to close and recreate Leandro and William's tasks is unrecorded | digest G 3; digest H R35 | an optional wave behind a config flag, or an explicit non-goal |
| M29 | Published files edited by hand after generation (`E1-ryan.md` decided answers, appended decisions in stories 922 and 926) while their header says "do not edit by hand" | digest G 5.1 and 6.2 | the generator must be able to rebuild without losing hand edits, or the files must say where to edit |
| M30 | Branch model change (8 Dec): daily, staging, release and one identity file per repository; generated handoff text still types `integration`, `master` and `main` | digest G section 2.3 and 2.5 | role words in the skill and one config source that agrees with the identity file |
| M31 | Spec addendum stayed unmerged with the body (step numbers disagree; "step 12a" cited from a spec that has none); umbrella rule differs between P (2c) and SA (3.9.8) | digest A section 11 items 4 and 15 | the design is one document; contradictions listed in section 13 are settled in it |
| M32 | Milestone count rule (PA S34): compare the milestone with the approved list before quoting a count; only partly folded into P by commit `7ebca7930` | PA 319 to 321; digest G 5.1 | a count check in the apply read-back |
| M33 | The generated story and epic files are large (129 stories, 1.67 MB; the 14-step workflow copied into every file) | digest C section 8 item 15 | decide what is a ref the agent reads once and what is repeated |
| M34 | Several checkers and scripts were never given tests and still hold Iteration 3 targets (`check-epic-files.sh`, `prepare-qa.sh`, `expand-report.sh`, `rec-build.sh` call `split.sh`) | digest B section 4f | the skill ships with its own tests; no Iteration-N literal in a script |

## 10. Clay's decisions as written in the transcripts

Source: digest H (82 rulings, R1 to R82, each with transcript file and line). Of the 82, PROCESS.md records 46 fully, 17 in part, 12 not at all, 7 are about other skills. The ones that bind the design:

**What Clay asked for the skill, in his words.**

- 24 Nov (R3): so "we can create a new skill for issue prioritization or release planning where we crawl through all the open issues and plan a release by doing this same kind of work and adding things to the current iteration in github and setting its milestone". 24 Nov (R4): "be granular so that we can turn it into a release planning skill".
- 25 Nov: the skill "must run on a tier 1a model" (R13); every shortcoming he points out goes into the protocol (R12); parallel workers get templated prompts and templated outputs passed back as files, plus a cross-compare agent (R5).
- 9 Dec (R79): "This is essentially sprint planning, but iteration planning. So it will depend on the team, but we need to turn this into a repeatable skill that we aren't doing ad-lib every time ... weighting a ton of factors, epics, features, stories, issues, dependencies, blockers, relationships, etc and also assigning based on ownership and capability". R81, R73, R76: new skills use brainstorm then design, follow the top IronClaude skills and written skill rules, and are not over-engineered.
- He gave no name, no command, no flags, no config file for this skill, no weights (digest H section 5). The only config statement is for release work (R78: one identity file so `integration`, `main`, `master`, `staging` change in one place).

**Rulings that are skill rules** (each already in P unless marked): Central time only (R2); easy first, large last, dependent issues together, rank by gap, enhancement, bug (R3); duplicates and overlap checked (R4); backlog reviews are inputs, never facts (R5); size by count, never by days (R6, R9, R10); whole themes to one person, leave out what is too complicated (R11); no closed issue on any list (R12); open questions never gate work (R16) and no stop for approval unless there is ambiguity or conflict (R28); every question says what, why, recommendation (R15); never an issue number alone (R52, R68; in P only for questions); the order of work in epic, feature, story with priority, dependencies, conflicts, concurrency (R14, R17); the agent must already hold sequencing, not work it out from four documents (R18); claim reads blocked-by links (R19); work is not started until it is on master (R23); Ironeye, IronOps, InfraDocs only for people who can push (R44, R49, R55); William's picks are not someone else's work, not design-heavy, not large (R43, R67); Leandro unassigned from everything (R66, R68); check ongoing work before the plan is final (R53); PR monitor level 3 always, never 0 (R58, not in either PROCESS); everyone works from `integration`, not `master` (R75).

**Rulings not recorded in either PROCESS.md** (digest H section 4): assigning Iteration 3 issues to each epic owner (R36, R37, 28 Nov); ClickUp tasks for Leandro and William (R35); time projections vary with complexity and add human response time, interruptions and downtime (R42); monitor level 3 always (R58); a review of how each person works and who uses skills (R59, R60); the table layout with category in brackets and markdown he can share (R64); that the worker for this skill got a too-short file list and not the protocol (R79 to R82).

**Gaps the designer must settle** (nothing in the transcripts answers them): how capability is scored; whether the skill writes ClickUp; which of rule 12 (no time estimates) and R39 and R42 (evidence-based estimates) governs; whether the iteration dates come from the board or from Clay; a per-person access table (stated case by case, never as one rule); whether weights are wanted at all; who confirms theme owners (P line 407 says unconfirmed).

## 11. What the published handoffs needed fixed after publication

Source: digest G section 5 (`git log origin/integration -- .dev/iterations`, 21 commits, each message and diff read). The generators and checkers live in IronFlow; IronClaude holds only generated output, so a hand edit there is lost at the next rebuild unless copied back to the inputs. Nothing under `.dev/iterations` is checked by any IronClaude test or script.

| Class | What went wrong after the files were published | Commit and fix |
|---|---|---|
| Stale outside facts | pull request 849 had been replaced by 852; the launch gate had opened on 25 Nov but README and epics said closed; planning key 20013 is IronOrca issue 13 but the generated check ran it against IronClaude; the protocol itself had stale passages | `e0f1ba575`, `9b2dd576e`, `faa67c723`, `7ebca7930` |
| Gate and start-check logic wrong | a plan-approval story could reach `/sc:implement` before step 6; the shared-file check counted only open pull requests and read claim comments by creation time, not edit time; one-at-a-time was too broad when two shared-file groups existed; partial prerequisites became whole-story launch checks; actual GitHub blockers were not read before launch | `d473701b9`, `f04995955`, `861f75336`, `9b647e653`, `c7b3d235b` |
| Route precedence and mandatory planning | generated `next-steps.md` could override the owner's route and skip brainstorm and design; "for a simple bug there is no plan" contradicted a required plan | `9b647e653` |
| Branch and delivery wording | epics said "from `integration`" for stories whose base is `main`; a story's text named `master` as base while the default is `integration`; the read point changed from `integration` to `master` after Clay's release | `71d194301`, `e0f1ba575`, `44335ccd9` |
| Ownership and permission | IronOps and InfraDocs are writable only by `ironbelly`, so William's stories moved to Ryan; 12 board writes left to Ryan; one Iroborus assignment cannot be removed | `c8804509e`; `RYAN-BOARD-ACTIONS.md` |
| Scope drift after publication | addenda E2B (9), E4B (6), E1B (3) after Iteration 3 was published; Leandro's stories reassigned on 4 Dec | `6db752424`, `e8a61670b`, `c8804509e` |
| Process escape | PR 1221 was merged by `ironbelly` at 12:02 PM with four review comments still open; PR 1222 repaired it about an hour later (merged 1:03 PM); the planning run's own reviews had not found the defects | PR 1221, 1222 |
| Churn | regenerating one rule touched 63 files (PR 853) and 169 files (PR 1222) because every file carries a "Generated ..." timestamp | `d473701b9`, `9b647e653` |
| Hand edits of generated files | `E1-ryan.md` decided answers rewritten after Ryan's answers to issue 774; stories 922 and 926 had decisions appended by their own implementing pull requests | `ccc5fffd7`, `7b46e8f88`, `2f14dcfea` |

The fix PR body states the lesson: "source generation repaired rather than isolated copies" and "`scripts/check-handoff-regressions.py` failed on the old committed instructions, and the regenerated package passes" (a negative witness). The regression script asserts, per story: a hard prerequisite is in the launch checks; a partial one is only on the "Partial-scope prerequisites" line; the lane predecessor is in the launch checks unless partial; the phrases "no plan" and "follow `next-steps.md`" are absent; "brainstorm and design remain mandatory" and "The planning step" are present; story count equals story files; every feature link resolves; exactly 3 epics.

## 12. Facts about IronClaude that bind the design

Checked on 10 Dec against this worktree: its HEAD equals `origin/integration` (`8ba750f63`, 8 Dec), the commit the skill-rules file was written from, so rules R1 to R24 are current.

1. **Shape.** A thin command (frontmatter, Triggers, Usage, Outputs, Boundaries, then `## Activation` naming `Skill sc:<name>-protocol` and both the installed and project paths, STOP rules after Activation) in front of a `sc-<name>-protocol` skill: `SKILL.md` as a router only (file table, numbered wave table with Ref, Commands, Template, "Ends when"), HOW in `refs/` read one per wave, stub-first templates (`Status: incomplete` on the first line), an error table with prefixed codes, a fixed result block printed last also after a stop, Will Do and Will Not Do equal word for word to the command's Boundaries, `allowed-tools: Read, Write, Edit, Bash` (add Task and Skill only where needed, as `sc-issue-protocol` does), a static test file of its own with paired negative tests (R1 to R22 in `ic-skill-rules-and-models.md`). Release brief `briefs/00-SHARED-CONTEXT.md` sets size ceilings for the sibling skills: `SKILL.md` no longer than `sc-closeout-protocol` (127 lines), the command about 100.
2. **Never a worker.** Planning is person-facing: like `/sc:closeout`, `/sc:coordinator`, `/sc:issue`, `/sc:sweep`, `/sc:worktrees` it belongs on the never-as-worker list in `WORKER-CONTRACT.md` (line 24 and `HOW-WE-WORK.md` lines 297 to 305), takes no `--unattended`, and ends every wait on the person with a line starting `DECISION NEEDED:` (WC-20). It may start analysis agents (the `sc-issue-protocol` does, with tier-pinned worker agents).
3. **Model skills.** Primary: `sc-coordinator-protocol` (structure; its bodies are mostly unbuilt) and `sc-closeout-protocol` (script decides, model judges, script writes after a read; closed vocabularies; one result block; a `check` step that refuses an item with no final status). Scripts in `sc-issue-protocol` are Python run as `uv run --no-project python "<skill base>/scripts/<name>.py"`; `sc-closeout-protocol` has shell scripts. Installed copies are run, a checkout's own copy never is (coordinator Wave 0).
4. **Where it lives.** `src/superclaude/skills/sc-<name>-protocol/` and `src/superclaude/commands/<name>.md`; `make sync-dev` copies to `.claude/`, which is never staged. `plugins/superclaude/` mirrors only 8 of the 31 skills; where it is mirrored a test pins byte equality (`test_closeout_plugin_mirror_is_a_byte_copy_of_src`). Whether a new skill needs the mirror is UNVERIFIED.
5. **What adding a command touched in IronClaude** (closeout commit `8b2ce556c`, 27 files): `CHANGELOG.md`, `NOTICE` (for adopted code), `docs/designs/<name>.md`, the developer guide, `docs/user-guide/commands.md`, `src/superclaude/core/HOW-WE-WORK.md` and its copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `WORKER-CONTRACT.md` (never-list), the command, the skill, `tests/commands/test_<name>_command.py`, `tests/skills/test_<name>_protocol.py`, `tests/core/test_how_we_work_routing_table.py`, `tests/recommend/test_routing_refresh.py`, `tests/skills/test_worker_contract.py`.
6. **Repository rules that bind a skill that touches GitHub.** The fork rule: every `gh` call names `--repo IronbellyOrg/<repo>`, nothing is pushed to, fetched from or opened against `SuperClaude-Org/SuperClaude_Framework`, and no Orca link flag is passed; `sc-issue-protocol` and `sc-closeout-protocol` resolve the repository from `origin` only. A multi-repository planner therefore needs an explicit repository list in its config and a refusal for any repository that is not under the configured organization or that is a fork's parent.
7. **No hard-coded paths in installed primitives** (CLAUDE.md rule on `src/superclaude/` paths and the dual-surface lookup). A skill installed into other projects cannot name `/home/coder/...` or `.dev/research/release-planning-<date>/`. The published handoff folder `.dev/iterations/` and the protocol copy `.dev/iterations/planning-protocol/` are in IronClaude, but both runs' scripts and run records stayed in IronFlow.
8. **Python.** A workspace hook blocks bare `python`; `uv run` is the rule in CLAUDE.md. Only one run B script documents `-I`.
9. **Work in flight that touches the same ground.** The release brief set (`.dev/coordinator/release-plan-20261208/briefs/`): `01-identity-file` (one file per repository holding branch names by role: daily, staging, release, remote name, so skills use role words), `02-release-testing`, `03-release`, `04-post-release-update`; three were launched on 9 Dec. The planning skill's branch config and handoff wording must agree with whatever the identity file decides; two config sources for branch names would repeat the problem the brief set is solving.
10. **Neighbouring skills the planner hands off to rather than duplicates:** `/sc:issue --claim` (now reads GitHub blocked-by links, `E-BLOCKED`, PR 850), `/sc:closeout`, `/sc:worktrees`, `/sc:pr-submit --monitor 3`, `/sc:workflow`, `/sc:reflect`, `/sc:coordinator`, `/sc:recommend`, `/sc:sweep`. Issue 731's signed consensus (and P section 12) says no release-planner agent is built and no second issue filer: this is a skill with scripts and templates.

## 13. Contradictions and unverified items

**Contradictions between sources** (each stays open until the design settles it; the review does not pick a side silently):

1. Umbrella rule: P step 6a and "change or drop 2c" say an umbrella is in only if all real sub-issues are in; SA 3.9.8 says the parent is never selected; run B enforced SA 3.9.8 twice (PB 37, 85).
2. Overlap threshold: three shared title words (P) against two (SA).
3. Watchdog ladder: 15 minutes then nudge, replace after 10 more (P) against a 60 second check, 10 minute stall, replace after 5 more (SA lines 160 to 161).
4. Large architecture changes: "never selected without Clay's explicit say-so" (SA 3.2) against "left out, never offered" (P rule 14).
5. Rule 12 bans time and capacity estimates; PB 61 reports a day-weighted load; Clay asked for evidence-based estimates (R39, R42).
6. P says no skill reads blocked-by links (line 159) and, later in the same file, that the claim enforces them (line 384); the claim does since PR 850.
7. Rule 15 against owner holds: P has no gate concept, run B needed 32 gates; the P rows 28 and 30 mark parts "superseded by rule 15".
8. The decisions step: P defines step 7; run B skipped it (PB 31) and admitted the decision-level check was not done (PB 44).
9. PB 84 lists `apply-xlink.sh` before `mapinputs.sh`; PB 57, 60, 64, 66 to 69 list the opposite and the source supports the second (`mapinputs.sh` empties `questions.tsv`).
10. P's counts (23 scripts and 17 templates) do not match its own lists (29 and 17 plus 2); P's contents list has 13 sections but the failure table's "Entry" column cites PA ids.
11. `iteration-3-status-20261202.md` and `-20261203.md` are byte-identical; both say "checked 3 Dec".
12. PB 5 says Clay "renewed" authority on 7 Dec; the only typed 7 Dec message found is "resume and complete" (digest H section 4 D).
13. The brief says published handoffs are "epics, features, stories"; P describes epics and stories only; features were files inside the map in run A and became a published layer in run B.

**Facts the review could not verify**

- How `project-ids.json`, `parents.tsv`, `issue-types.tsv`, `blocked-by.tsv` writes and the IB-Lea removals were produced; the text of the Python-blocking hook; how card and overlap workers were launched (scripts build prompts only); which `FILENAME==ARGV[k]` in run A's `work-map.sh` was the buggy one.
- Whether a new skill needs a `plugins/superclaude/` mirror; whether `.dev/iterations/` should hold run records (nothing in IronClaude checks it).
- Round results never written: run B carry-over round 3, refresh 6 Dec round 2; the first run A `QA-WORKMAP-aborted-before-lanes` stub.
- Whether any owner changed a run A suggested answer; the 14 skipped transcript files; images in transcripts.
- Which xlink reports carry owner decisions found nowhere else (22 of 26 bodies were not read).
- Whether the 7 Dec ClickUp state, the Iteration 3 ClickUp tasks for Leandro and William and the Iteration 4 ones were ever created.
- Time to repeat a run: P line 370 says UNVERIFIED; run B has no timings.
