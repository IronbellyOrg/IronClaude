# D-gates-and-failures: quality gates and failures of two iteration-planning runs

Status: COMPLETE (sections 1 to 9 filled). Read-only research; no source file edited, no script run that writes or calls GitHub (I ran read-only grep/awk/cat/wc on logs and scripts only). Things I did not read in full are marked UNVERIFIED.
Runs: R1 = /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261124 ; R2 = /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127
Paths below are relative to /home/coder/workspaces/IronFlow/.dev/research/ unless absolute.

## 1. Gate inventory (run order)

Legend: R1 = run of 24 Nov (Iteration 3, IronClaude only, 134 issues). R2 = run of 27 Nov onward (Iteration 4, 11 repos, 145 to 208 issues, refreshed five times). "Script" = a check that exits non-zero. "Reviewer" = a fresh rf-qa agent with live `gh` reads (templates/QA-PROMPT-TEMPLATE.md). Evidence file = where the result sits.

Source for the step order: R1 SPEC-RELEASE-PLANNING-RUN.md section 5 (lines 96-142), section 7 (watchdog), section 8 (mechanical checks); R2 PROCESS.md; R1 PROCESS.md.

| # | Gate | When | Who | What it checks | Pass rule | On FAIL | Evidence |
|---|---|---|---|---|---|---|---|
| G1 | Snapshot and drift check | Step 1, and again at every refresh and before any write | Orchestrator script (`pull.sh`, `prepare.sh`) | Issue count and highest issue number against the stamped pull; parent/sub-issue links; default branch | Same count and highest number as at the stamp, else logged and handled | Discard pull, re-pull, stamp time (R1 PROCESS S1, S6). Rule: re-pull minutes before the GitHub write (S6a) | R1 PULL-TIME.txt, snapshots/; R1 PROCESS S1, S1a, S6 |
| G2 | Prepare check | Step 1 | Script | Input file per issue, each issue in exactly one batch, batch size at most 14, placeholder count = issues x 18 judgment fields, no unresolved token | All equal | Fix script and re-run (R1 S1 failures 2-4) | R1 SPEC 5 step 1; R1 PROCESS S1 |
| G3 | Worker stall watchdog | While any agent runs | Monitor loop started in the same message as the agent | Output-file placeholder count and heartbeat file change every 60 s | No change for 10 min is a stall | Ladder: one nudge; after 5 more min stop and replace on the same stub; second stall: smaller batches of 5 (R1 SPEC section 7, lines 158-163) | R1 logs/*.heartbeat; R1 PROCESS S2 failure 3, S4 |
| G4 | Return-text distrust | Every worker return | Orchestrator | Read the file from disk; a completion message is never a result | File complete and passes its checker | Treated as failure (R1 SPEC line 162) | R1 PROCESS S2 failure 4, S3 failure 3 |
| G5 | `check-cards.sh` | After card workers (step 2) and after every refresh | Script | No placeholder; enum values; one card per issue; every `#N` is a known issue or PR; stale/hold/close-candidate cite evidence; overlap entry types | 0 violations | Batch sent back once with failing lines; second failure logged and card redone by next worker (R1 SPEC line 110) | scripts/check-cards.sh; R2 logs/normalize.log |
| G6 | `check-overlap.sh report` | Step 3 | Script | Verdict and action enums; close-as-duplicate names survivor; number of `## Pair` headings = number of `Pair source` lines | 0 violations | `repair-overlap-headings.sh`; rerun (R1 S3 failure 1). `pairs` and `merge` refuse to overwrite an existing merged report (R2 28 Nov N2) | scripts/check-overlap.sh |
| G7 | `check-buckets.sh` | Step 4 | Script | Every open issue in exactly one bucket; row equals card; order rule priority/kind/size; every card dependency is a `needs` line; no cycle (tsort) | 0 violations | Fix rows or checker (R1 S4: 11 of 14 first violations were checker bugs) | scripts/check-buckets.sh |
| G8 | `check-decisions.sh` | After decisions agent (R1 only; skipped in R2 by owner rule 15) | Script | Every needs-decision issue on exactly one "unlocks" line; all 8 fields present per decision; no placeholder | 0 violations | Back to decisions agent | scripts/check-decisions.sh; R1 qa/QA-DECISIONS*.md |
| G9 | Independent QA rounds (per target) | After each target is built: selection, decisions, expanded proposal, work map, epic files (R1); work map, cross-link map, refresh, carry-over, final (R2) | Fresh rf-qa agent, did not produce the work, live reads | Per-target check list (templates/QA-CHECKS-*.txt), each recomputed from facts files and live GitHub | PASS = zero Blocking findings. Blocking = changes a named decision, missing required item, or safety boundary | Findings go back to author; at most 2 fix cycles = 3 reviews; open blocking then go to the owner, never passed (R1 SPEC line 130) | qa/ in both runs (section 2) |
| G10 | Mechanical recount after a mechanical fix | After a count-only fix | Orchestrator script | Counts recomputed by script, no new review | Counts equal | n/a (R1 S10 rule: "a mechanical correction gets a mechanical check") | R1 PROCESS S10 |
| G11 | Live closed-issue check (`live-check.sh`) | Before any list is shown (R1 S13 onward) | Script | State of every listed issue | Refuses on a closed issue | Remove from list | R1 PROCESS S13 (script not read by me: UNVERIFIED beyond PROCESS description) |
| G12 | `check-epic-files.sh` | After per-owner and per-story files are generated (R1 S23) | Script, with a 10-break negative test | Story set and order, start checks, decisions word for word, settle lines, routes, 8 workflow steps, issue links | 0 failures | Fix generator | scripts/check-epic-files.sh; R1 snapshots/neg-test-epic-files (cited in PROCESS S23) |
| G13 | Owner approval | Step 7 to 8 | Owner in chat | The recommendation / proposal | Owner approves, changes or rejects. "Nothing is written to GitHub before that" | No write | Section 5 |
| G14 | Apply with read-before and read-back | Step 8 | `apply-approved.sh` (R1), `apply-iter4.sh` (R2); dry run unless `--apply` | Current value read before each write; state OPEN required; read back after | Mismatches 0, failures 0 | Failed write retried once, logged, never stops others | apply-log.md; logs/apply-run-*.txt (section 6) |
| G15 | Blocked-by link write with read-back | After G14 (R1 S28) | Script | Link set equals `blocked-by.tsv` | missing = 0 | Re-run | R1 logs/blocked-by-apply-0203.txt |
| G16 | Cross-issue report check `check-xlink.sh` | R2 after 7 cross-issue analysts | Script | No placeholder; each issue and pair block once; link type and adjustment forms allowed; named keys exist | 0 violations (known old lines listed in PROCESS) | Fix report | scripts/check-xlink.sh; R2 PROCESS 4 Dec entry |
| G17 | Cross-issue synthesis | R2 27 Nov 1:03-1:12 PM | Fresh analyst | Contradictions across the seven reports | Returned FAIL, 8 blocking | Orchestrator applied dispositions (gates.tsv, person-overrides.tsv) | R2 qa/XLINK-SYNTHESIS.md |
| G18 | Producer self-check `check-workmap.py` | R2 before every review (introduced 28 Nov after xlink round 3) | Script (20 numbered checks) | Section 4 list | `ALL CHECKS PASS`, exit 0 | Fix before review: "a reviewer should find nothing a script can find" (script header) | scripts/check-workmap.py; logs/check-workmap-resume-7dec.txt |
| G19 | Ongoing-work check `ongoing-check.py` | R2 2 Dec, 6 Dec (and before final) | Script, read-only | Live state, closing PRs, open/merged PRs naming the issue, local worktree `issue-<n>` | Flag PICKED-UP for stories already started | Story moved out or marked started | R2 plan/ongoing-work-20261202-findings.md (cited in PROCESS) |
| G20 | Refresh protocol | R2 1 Dec, 4 Dec, 6 Dec; R1 25 Nov | Scripts plus carding workers plus review | New and closed issues carded, bucketed, cross-linked, reviewed | Review PASS | Rebuild | R2 qa/QA-REFRESH-*.md |
| G21 | Final handoff checks | R2 7 Dec | `check-workmap.py`, `check-handoff-regressions.py`, both write scripts in dry run, independent review | 129 stories, links, gates, preflight text | All PASS | Targeted fix and targeted recheck | R2 qa/QA-FINAL-7dec.md, qa/QA-HANDOFF-PREFLIGHT-7dec.md |
| G22 | PR gate for published files | R2 7 Dec | `/sc:pr-submit --monitor 3`, Codex/Augment, CI, pinned ruff | Review comments and CI | Merged by owner/person, not by the session | Follow-up PR 1222 | R2 PROCESS "Resumption status"; handoff-pr-body.md; handoff-fix-pr-body.md |
| G23 | Live-worker supervision | During build (R1 S29-S33; R2 28 Nov onward) | `agent-watchdog.sh`, `agent-supervisor.sh` | Terminal screens of story agents | WORKING / FINISHED states | NUDGED or IDLE/WAITING lines | Section 7 |

Gaps observed in the inventory (facts, no design):
- No gate ran between "worker finished" and "next step" for judgment content except G9. G5-G7 check structure and cross-references only.
- G11 and G19 were added after reviews found closed or started issues (R1 S13, R2 2 Dec). Before that, live state was only checked by the reviewer.
- R2 skipped the decisions step (R2 PROCESS R1 entry: "decisions step of the protocol (step 7) was skipped" because owner rule 15 says open questions never gate work).

## 2. QA rounds table

Class tags: LIVE = live-state drift or stale fact (GitHub changed after the snapshot, or a card was wrong); OWNER = owner-statement or person inconsistency (text names the wrong owner, contradicts an owner answer or owner rule); GATE = gate bypass or safety (an agent could act outside what the owner allowed); COUNT = count or derived-file mismatch; LANE = lane order or start-condition error; SRC = text fixed at the wrong source, or generator/normalizer loss; RULE = producer broke a planning rule; MISS = a required item is absent. Tags are my reading of each finding.

Files in `qa/` of each run. "Fix" is from the matching PROCESS.md entry.

### R1 (24-26 Nov), files in release-planning-20261124/qa/

| Target | Round | Verdict | Blocking | Blocking findings (one line each) | Fix | Class |
|---|---|---|---|---|---|---|
| Selection (set-now list) | 1 (QA-SELECTION-round1) | FAIL | 2 | F1 PR 762 described as open for #540 and #555; it was merged into master only (not default branch). F2 #550 depends on #549 (not in list) but section 5 said no outside dependency | `card-set.sh` corrections logged in cards/corrections.md; `plan/dependency-overrides.tsv`; `tiers.sh` change; `rec-build.sh` (PROCESS S8) | LIVE; RULE (parent-link exemption wrongly hid a content dependency) |
| Selection | 2 (QA-SELECTION-round2 = QA-SELECTION, same size) | FAIL | 1 | B1 RECOMMENDATION.md written 9:21 older than facts files regenerated 9:24; #553 moved to hold; counts in four sections stale | `rec-build.sh` rerun; mechanical recount, no round 3 (PROCESS S10) | COUNT (build order) |
| Decisions list | 1 (QA-DECISIONS-round1) | FAIL | 1 | F1 Decision 16 (#553) asked pin vs unpinned; owner had answered on 17 Nov and the suggested answer went back on it | `card-set.sh`: #553 to hold; decisions 47 to 46; 11 minor fixes (S9) | OWNER; LIVE |
| Decisions list | 2 (QA-DECISIONS) | PASS | 0 | All 12 round 1 findings fixed; 5 new minor notes (fixed after) | Notes fixed by decisions agent (S10) | - |
| Expanded proposal (min 50) | 1 (QA-EXPANDED-round1) | FAIL | 3 | F1 five issues counted although the suggested answer says "not now" (#423, #487/#489, #807, #812). F2 #612 large but in the "no large" group (49 was 48). F3 "12 days left" used as a reason, and section 6 said no time estimate used | `plan/min50/not-now.tsv`; `expand.sh` and `expand-report.sh` changes; Decisions 44, 18 reworded (S12) | OWNER; COUNT/RULE; RULE |
| Expanded (62 list) | 2 (QA-EXPANDED-round2-aborted) | none (stub, verdict placeholder) | n/a | Stopped: target replaced by owner feedback (S13) | n/a | not counted as a round |
| Expanded (themed 54) | (QA-EXPANDED-themed54-aborted) | none (stub) | n/a | Stub only. Cause not stated in that file. S13-S14 replaced the target twice (62 to 54 to 55); which stop made this file is UNVERIFIED | n/a | not counted |
| Expanded (55) | 1 (QA-EXPANDED-55-round1) | FAIL | 2 | B1 #534, #706 (and #409 behind) in on a partial suggested answer; each needs a second owner ruling. B2 Decision 1 answer brings left-out large #757 design into #770 | `not-now.tsv` additions; Decision 1 reworded (S15) | OWNER; RULE |
| Expanded (51) | 2 (QA-EXPANDED-51-round2) | FAIL | 2 | B1 same pattern: #790, #792, #755 in with an open owner question not shown. B2 #442 live observations already running under the coordinator (#841, #842) but Decision 18 asked for the go | Rule made explicit (plain question stays in, design ruling stays out); `person-overrides.tsv` (S16) | OWNER; LIVE |
| Expanded (51) | 3 (QA-EXPANDED-51-round3-PASS) | PASS | 0 | B1, B2 fixed; 1 medium and notes fixed | Notes fixed in `row-notes.tsv` (S17) | - |
| Work map (58) | aborted-before-lanes (QA-WORKMAP-aborted-before-lanes) | none (stub) | n/a | Stub only; cause not stated in file; S19-S20 rebuilt the map after owner rule 15 (UNVERIFIED link) | n/a | not counted |
| Work map | 1 (QA-WORKMAP-round1) | FAIL | 2 | B1 #837 shown ready; its text needs the owner go per repo, three repos only Ryan's login can change. B2 #540 and #555 shown as to-build; fix on integration 7 min before map built | `story-overrides.tsv`; 12 minors fixed (S19) | GATE; LIVE |
| Work map | 2-aborted (QA-WORKMAP-round2-aborted) | none (partial) | n/a | Replaced by a rebuilt map | n/a | not counted |
| Work map | 2 (QA-WORKMAP-round2) | FAIL | 3 | B1 #409 (Clay) and #706 (Ryan) shown as same owner; awk test `FILENAME==ARGV[1]` read one file twice and emptied "Between people". B2 #755 recommended answer closes live Orca Runs with unread inbox. B3 open rulings missing for #790, #792, #698, #552, #603 | `FNR==NR` fix; `questions.tsv` rulings; `templates/QA-CHECKS-WORKMAP.txt` updated (S21) | OWNER (script bug); GATE; MISS |
| Work map | 3 (QA-WORKMAP) | FAIL | 2 | B1 instruction 3 made five stories wait for Clay to settle an outside overlap, against owner rule 15. B2 #755 answer still allowed closing a Run with a worker reporting into it | Both fixed, diff of order and lanes against pre-fix snapshot; no 4th review; "decision on accepting the fixes goes to Clay" (S22) | RULE; GATE |
| Epic and story files | 1 (QA-EPICFILES-round1) | FAIL | 2 | B1 files not on `origin/integration` where every prompt looks for them. B2 #442 route dropped code and PR steps and told agent to post that a comment lifts the ship gate (code constant `GOVERNED_LEVELS_ALLOWED = False`) | Placement check as lead step 1; #442 back on normal workflow (S24) | MISS; GATE |
| Epic and story files | 2 (QA-EPICFILES-round2) | FAIL | 2 | B3 #834, #702, #597 "start now" while an open PR for the same issue exists. B4 #517 and #326 assigned to ironbelly so the claim of its owner stops | Open-PR check and assignee check in step 1; scope lines (S26) | LIVE; LIVE |
| Epic and story files | 3 (QA-EPICFILES) | FAIL | 1 | B5 attach-to-open-PR path only in the lead's step, not in the agent's steps 3-10 | Fixed in templates; no 4th review (S26) | SRC |

R1 totals: 14 reviews with a verdict on 5 targets (selection 2, decisions 2, expanded proposal 4, work map 3, epic files 3), plus 3 stub files from stopped reviews. Blocking findings: 23. The selection list was later superseded by the 51-issue proposal (S11).

### R2 (27 Nov - 7 Dec), files in release-planning-20261127/qa/

| Target | Round | Verdict | Blocking | Blocking findings | Fix | Class |
|---|---|---|---|---|---|---|
| Work map, 72 stories (first build) | 1 (QA-WORKMAP-round1, 27 Nov) | FAIL | 6 | B1 lanes chained Later stories in front of Iteration 4 stories (11 stories). B2 three stories "start now" while an Iteration 3 prerequisite open (#612, #609 on #611; #891 on #772). B3 #891 already in Iteration 3 on board (board read covered only IronClaude; milestone filter missed it). B4 two umbrella parents (#549, #609) selected against rule 3.9.8. B5 overview "can start now" counts included Later stories. B6 one shared-scope text per story, wrong for second partner | Lanes from Iteration 4 stories only; `ext-open.tsv`; `plan/excluded.tsv`; umbrella rule; overview counts (PROCESS R1 entry 11:55) | LANE; LIVE; LIVE; RULE; COUNT; SRC |
| Same | 2 (QA-WORKMAP-round2) | PASS | 0 | 13 minor; 1 fixed after | - | - |
| Cross-issue synthesis (not a QA round) | XLINK-SYNTHESIS | FAIL | 8 | (1) held reflect/eval wrapper work narrowed to "live execution only"; (2) two identity options used as one chosen; (3) #10505 host investigation given to William as package edit; (4) same-owner merges broke ccsession rule and William limits; (5) "decide at start" applied to permission decisions; (6) #553 pinned-plugin choice reopened; (7) llm-workflows 90002 treated as superseded; (8) merged PCI design said to satisfy two incompatible contracts | `plan/work-map/gates.tsv` (22 then 27 then 29 gates), `person-overrides.tsv`, `william-not.tsv` | OWNER; GATE (most of 8) |
| Work map with cross-links | 1 (QA-WORKMAP-xlink-round1) | FAIL | 4 | B1 #895 closed (PR 907) but "start now". B2 lane E1-L1 ran #786 after three stories needing it (person change moved it). B3 #734 "start now" before #877. B4 #10419 text still said install unpinned, which the #553 gate rejects | `plan/excluded.tsv`; `work-map.sh` stops with an error if a lane runs a prerequisite after its dependent; text fixed at source in XLINK-04/05 | LIVE; LANE; LANE; OWNER |
| Same | 2 (QA-WORKMAP-xlink-round2) | FAIL | 1 | B1 #857 text still said William fixes it after the story moved to Ryan (stale name in text) | Fixed at source; 13 more same-story recommendations rewritten; connected decisions split per entry | OWNER; SRC |
| Same | 3 (QA-WORKMAP-xlink-round3) | FAIL | 1 | B1 normalization of connected decisions lost 28 references (split on semicolons only; continuation starting with a number treated as new entry) | `scripts/connected-rows.awk`; mechanical check: 995 mentions, 0 missing. Review cap met; owner authorised a 4th review | SRC (normalizer loss) |
| Same | 4 (QA-WORKMAP-xlink-round4) | PASS | 0 | 13 minor, 4 follow-up candidates | Nothing changed after PASS | - |
| Work map 28 Nov build | 1 (QA-WORKMAP-round1-28nov) | FAIL | 1 | B1 #926 edits ccsession model files so it is Clay's under the owner rule; rule 0 only looked for the word "ccsession" in the title | `split4.sh` rule 0 reads card theme | OWNER (rule applied by one signal only) |
| Same | 2 (QA-WORKMAP-round2-28nov) | FAIL | 1 | B1 #10391 and #20013 moved to Ryan the same day still said "The owner (Clay) answers" | Rewritten at source (XLINK-05); scan of all owner-statement forms; check 15 added | OWNER |
| Same | 3 (QA-WORKMAP) | PASS | 0 | 5 minor, 5 notes. Cheap minors fixed after, checked only by `check-workmap.py` (18 of 18) and not independently re-reviewed | - | - |
| Refresh 1 Dec | 1 (QA-REFRESH-1dec) | FAIL | 3 | B1 #550 start now though held by #992 decision. B2 #950 claimed 30 Nov, in progress. B3 IronOps#20 `large` selected without the owner's say-so | `plan/excluded.tsv`; `expand.sh` now drops `large` at tier 1 and 2 | LIVE; LIVE; RULE |
| Same | 2 (QA-REFRESH-1dec-round2) | FAIL | 2 | B1 cross-issue step added a wrong hard dependency "#734 needs #1004" (body of #1004 forbids it). B2 eleven stories claimed on 1 Dec still counted as new | Dependency withdrawn; #1030 excluded; ten Orca stories kept on the 30 Nov ruling | RULE (bad generated dependency); LIVE |
| Same | 3 (QA-REFRESH-1dec-round3) | PASS | 0 | 3 medium (M2, M3 left for owner), 5 notes | M1 fixed | - |
| Carry-over and Leandro move 4 Dec | 1 (QA-CARRYOVER-4dec) | FAIL | 3 | F1 #958 to Ryan on a false reason. F3 #770 had no status note though PR 1204 merged 9 h earlier. F6 `epic-files4.py` dropped per-story Route and Scope lines so >= 8 agents would rebuild finished work | `route-overrides-4.tsv`, `scope-4.tsv`; generator self-check fails on carried-over story with no status note | OWNER; LIVE; SRC |
| Same | 2 (QA-CARRYOVER-4dec-round2) | FAIL | 2 | R2-1 #611 route names a branch with 0 new commits (files only uncommitted in worktree). R2-5 #753 and #706 still got the generic build chain | Routes fixed; self-check extended | LIVE; SRC |
| Same | 3 (QA-CARRYOVER-4dec-round3) | none (stub, "check 0" in heartbeat) | n/a | Round 3 started 12:50 CST and never filled in; outcome UNVERIFIED (qa-carryover-r3.heartbeat shows only "start, check 0") | n/a | - |
| Refresh 6 Dec | 1 (QA-REFRESH-6dec) | FAIL | 4 | B1 two umbrella parents (1171, 1152) selected; `parents.tsv` last built 28 Nov. B2 stories whose work merged after status note still carry old route. B3 #603 stays with William though all review-quality work is Clay's. B4 design study (#1150) given to William | `parents.tsv` rebuilt; wave Q limited for NEW issues; `ongoing-check.py` run live (27 of 129 picked up); 14 notes and 11 routes corrected | RULE (stale file); LIVE; OWNER; OWNER |
| Same | 2 (QA-REFRESH-6dec-round2) | none (verdict "TODO") | n/a | Interrupted, incomplete (QA-FINAL-7dec says it "remains unchanged and incomplete; it is not treated as a pass") | Replaced by the 7 Dec final review | - |
| Final handoff 7 Dec | QA-FINAL-7dec | PASS after targeted correction | 1 initial | Unpushed approved relay-harness plan not available in a new checkout; story shown as start-ready | Story and epic lane now wait for recovery of plan and ledger; no new worker or replacement plan | MISS (missing input) |
| Actual-blocker preflight | QA-HANDOFF-PREFLIGHT-7dec | PASS | 0 | Bounded to Codex finding 4830129004; source-verified only. Live GitHub blocker behavior and release not exercised | - | - |

R2 totals (excluding the synthesis): 17 reviews with a verdict, 29 blocking findings (28 in FAIL rounds, 1 initial finding in the final review); plus the synthesis (8 blocking). Two rounds left incomplete (carry-over round 3, refresh 6 Dec round 2). Blocking-finding counts are my own tally from the report headings and PROCESS entries.

## 3. Defect classes ranked

Basis: my tally of the 52 blocking findings in section 2 (23 in R1, 29 in R2), one class per finding. Plus the 8 blocking items of the R2 synthesis (mostly OWNER and GATE). Counts are mine, not from the reports. "Existing check" = a script that exists in R2 scripts/ today; "none" = I found no mechanical check.

| Rank | Class | Count (R1 + R2) | Typical case | Existing mechanical check | What is not covered |
|---|---|---|---|---|---|
| 1 | LIVE: live-state drift or stale fact | 5 + 9 = 14 | PR 762 merged into master only (R1 SEL F1); #895 closed but "start now" (R2 xlink r1 B1); #950 claimed 30 Nov (R2 1 Dec B2); #770 merged PR 1204 with no status note (R2 4 Dec F3) | `check-workmap.py` check 2 (every story open, no milestone, lists issues opened since the pull); `ongoing-check.py` (assignees, closing PRs, naming PRs, worktrees); `live-check.sh` (R1 S13: refuses a closed issue); apply scripts read state before write | Board Iteration of stories already moved (R2 #891, found by reviewer: check 2 tests milestone only). State of PRs named in a card or status note: done once by an unnamed script (R1 S8: 49 card-to-PR references); no standing check. Check 11 reads `open-issues-raw.json`, a snapshot, not live. Open PRs for a story: reviewer found them (R1 EF r2 B3); the fix was text in the lead's step 1, not a script |
| 2 | OWNER: owner-statement or person inconsistency | 5 + 7 = 12 | Decision asks what owner already answered (R1 DEC F1); "The owner (Clay)" in a Ryan story (R2 28 Nov r2); ccsession rule applied by title word only (R2 28 Nov r1); #958 to Ryan on a false reason (R2 4 Dec F1) | `check-workmap.py` checks 6, 10, 11, 15, 16, 17, 19, 20 | A suggested answer vs an earlier owner comment on GitHub: reviewer-only (templates/QA-CHECKS-DECISIONS.txt "Suggested answers"). Reason text for an owner move vs live issue body (4 Dec F1): reviewer only. Rule 0 for ccsession reads the card theme only after the miss |
| 3 | RULE: producer broke a planning rule | 5 + 4 = 9 | Time estimate used as a reason (R1 EXP F3); "wait for Clay" instruction (R1 WM r3 B1); umbrella parents selected (R2 WM r1 B4, 6 Dec B1); `large` selected (R2 1 Dec B3); wrong hard dependency from cross-issue step (R2 1 Dec r2 B1) | `expand.sh` drops `large` at tier 1 and 2 (after finding); umbrella exclusion in `expand.sh`; `check-buckets.sh` cycle check; `work-map.sh` errors if a lane runs a prerequisite after its dependent | Time or capacity estimate in text: reviewer check only (QA-CHECKS-EXPANDED "No time estimate"); `check-workmap.py` check 9 tests dashes only. "Nothing waits on the owner": reviewer only. `parents.tsv` age: none (R2 6 Dec B1: file last built 28 Nov) |
| 4 | SRC: text fixed at wrong source, generator or normalizer loss | 1 + 4 = 5 | Override added instead of fixing source (R2 lesson "fix at the source"); normalizer lost 28 references (xlink r3); generator dropped Route and Scope lines (4 Dec F6); attach path only in lead step (R1 EF r3) | `check-workmap.py` checks 7 (every referenced issue survives; 1414 mentions), 18 (no cut-off notes), 3 (markdown = json), 12 (apply-xlink repeat-safe); `epic-files4.py` self-check (fails on carried-over story with merged work and no route); `check-handoff-regressions.py` | The 4 Dec self-check is a phrase list; reviewer said it knows only fixed phrases (R2 R2-5). `check-epic-files.sh` still targets iteration-3 (4 Dec F8, R2-7 unfixed) |
| 5 | GATE: gate bypass or safety | 4 + 0 = 4 in QA rounds (plus synthesis items 1, 5, 6 and xlink r1 B4) | #837 shown ready though needs owner go per repo; #755 answer closes live Orca Runs; #442 route says a comment lifts the ship gate | `plan/work-map/gates.tsv` with `check-workmap.py` checks 8 (every gate shown) and 17 (no recommendation contradicts its gate) | Deciding whether a story needs a gate: human judgment (reviewer or synthesis found every one). R1 had no mechanical gate check |
| 6 | LANE: lane order or start-condition error | 0 + 3 = 3 | Lane ran Later stories first; #786 after its dependents after a person change; #734 start now before #877 | `check-workmap.py` checks 4 and 5; `work-map.sh` error on prerequisite-after-dependent (added after xlink r1) | Check 4 and 5 read every link as joining lanes, unlike `work-map.sh` until a one-line fix on 1 Dec (conditional links) |
| 7 | MISS: required item absent | 2 + 1 = 3 | Open rulings absent from stories (R1 WM r2 B3); files not on `integration` (R1 EF r1 B1); approved plan not available in a new checkout (R2 final) | `check-epic-files.sh` (R1 targets, iteration-3 path); `check-handoff-regressions.py` asserts required text in all 3 epics | Missing prerequisite input outside the generated files (the relay plan): reviewer only |
| 8 | COUNT: count or derived-file mismatch | 1 + 1 = 2 | RECOMMENDATION.md older than facts files (R1 SEL r2); overview counts include Later stories (R2 WM r1 B5) | `check-workmap.py` check 14 (overview counts); `rec-build.sh` rebuilds the whole recommendation from checked files (R1 S8); R1 rule: no review starts until the last facts-file change is made | A timestamp comparison "output newer than all inputs" does not exist as a script (R1 S10 rule is prose) |

Producer-side script and process defects found by the producer, not by reviewers (from the PROCESS entries; each was fixed in the script or template):
- Whitespace tab separator merged empty fields (R1 S1 failure 2); placeholder marker quoted in a template header (S1 failure 3); apostrophe in a comment inside a single-quoted awk program broke the script (R1 S5a; again R2 4 Dec).
- Checker bugs: checker rejected a PR number (S2 failure 1); false positives on free prose in overlap field (S2 failure 2); 11 of 14 first `check-buckets.sh` violations were checker errors (S4).
- Agents deleted `## Pair` headings of 27 and 10 blocks (R1 S3 failure 1).
- Wrong script run overwrote four chunk reports with empty stubs (R2 28 Nov (b)); glob `XLINK-0*` skipped reports 10 and 11 (R2 28 Nov (a)); a comment inside awk commented out `{print}` and every story note was lost (R2 4 Dec).
- Refresh scripts: `known.txt` stale (R2 1 Dec, 6 Dec); `refresh-cards.sh` `set -e` bug on empty batch (R2 6 Dec); a full `pull.sh` brought 46 uncarded issues and broke `work-map.sh` "story count mismatch" (R2 1 Dec, logs/refresh-1dec.log).
- Producer's own wrong statements later corrected in PROCESS (R2 28 Nov F8: said the fix was in `mapinputs.sh`, the sed hit a file without the text; R2 30 Nov: a sentence about #898 was wrong).

Recurring cause, as the producer wrote it: "work moves faster than the planning run" (R1 S6a); and "I should have run only `check-overlap.sh report`" (R2 28 Nov (b)).

## 4. Mechanical checks catalogue

All under /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/. Read in full by me except where noted. "Numbered" = the script's own numbering. Scripts that are not checks (builders) are not listed.

### check-workmap.py (323 lines, 20 numbered checks, run order in file: 1-11, 15, 16, 19, 20, 17, 18, 12, 13, 14)
Header: producer self-check run BEFORE any independent review; every check is one a review round found a defect with. Exit 1 on any fail. Read-only except it runs `apply-xlink.sh` twice. Flag `--no-live` skips live GitHub reads.
1. Story set = key-map minus `plan/excluded.tsv` = `SPLIT-ALL.tsv` (set equality, three-way).
2. Every story is OPEN on GitHub now and not in a milestone (carried-over-from-Iteration-3 stories keep rel-7.0.0). Also lists issues opened since `PULL-TIME.txt` and not planned.
3. Markdown map equals JSON map: story id, link, Starts line, lane, gate text.
4. Lanes: every in-set prerequisite is in the same lane and runs before its dependent (conditional links skipped).
5. Start conditions: "start now" only if first in lane and no open Iteration 4 prerequisite; stories in `start-waits.tsv` must say "after ..."; first-in-lane but not "start now" must be explained.
6. No text names a person other than the story owner as the actor of a verb (fixes, builds, decides, ...).
7. Every issue mentioned in a "Must take into account" list of the xlink reports has a row in its story (repository offsets handled); reports 1414 mentions on 7 Dec.
8. Every gate in `gates.tsv` is shown in JSON; no gate for a story outside the plan; no JSON gate missing from the file (32 gates on 7 Dec).
9. No em dash or en dash in WORK-MAP.md, work-map.json, OVERVIEW-BY-PERSON.md, ITERATION-4.html.
10. No story is Leandro's; William's stories only in repositories he can push to and not on `william-not.tsv`.
11. GitHub assignees (from `open-issues-raw.json`, a snapshot) agree with the planned owner, except entries in `assignee-exceptions.tsv`; IB-Lea assignees are listed, not failures.
12. `apply-xlink.sh` run again changes none of five files (SHA-256 before and after).
13. The ITERATION-4.html page script parses (`node --check`), fetches only files that exist, and JSON has all ten fields it reads.
14. Overview table counts per epic (features, stories, Iteration 4, lanes, start now) equal recomputed values.
15. Owner statements are true: "same owner (X)", "both are X's", "different owners (X and Y)", "The owner (X)" in a story of another owner, "#N (owner X)", "#N is X's".
16. ccsession work (title or card theme) is Clay's.
17. A recommendation carries no words contradicting its gate ("parked unless", "out of the first cut", "lifts the hold") or its "start now" placement.
18. No note ends in an ellipsis; every JSON story has repository, number and url.
19. Ironeye issues (keys 40000-49999) are Ryan's.
20. IronOps and InfraDocs issues (keys 30000-39999, 60000-69999) are Ryan's.

Known quirks recorded in PROCESS: check 12 fails the first run after a rebuild and passes the second (R2 6 Dec); check 2 failed after a refresh because issues closed elsewhere (R2 1 Dec); first version of check-workmap.py had two defects of its own (R2 PROCESS line 55). The 7 Dec resume log shows all 20 PASS and "ALL CHECKS PASS" (logs/check-workmap-resume-7dec.txt).

### check-handoff-regressions.py (50 lines, no numbering; asserts)
Header: "Regression checks for the actual generated Iteration 4 handoff instructions." Argument: output folder. Raises AssertionError on first failure; prints one PASS line.
a. For each story in stories.json: a hard prerequisite appears as `view <number> ` in its launch checks.
b. A partial prerequisite does NOT appear in the launch checks and DOES appear in the "Partial-scope prerequisites" line.
c. The lane predecessor gate is present unless the predecessor is a partial prerequisite.
d. Page does not contain "For a simple bug there is no plan" (missing-plan exception removed).
e. Page does not contain "if `next-steps.md` differs, follow `next-steps.md`" (owner route cannot be skipped).
f. Page contains "brainstorm and design remain mandatory" (route precedence) and "The planning step".
g. Number of story records = number of story files.
h. Every relative link in feature files resolves to a file.
i. Exactly 3 epic files, each containing six required preflight and delivery phrases (blocker preflight before worktree, `dependencies/blocked_by`, do-not-launch-or-bypass, unreadable blocker query is pending, no need to pull `integration`, after Clay merges the release).

### ongoing-check.py (71 lines, read-only)
Usage `<run dir> <merged-since date>`. For each story marked "In Iteration 4": issue state, assignees, closing PRs (`closedByPullRequestsReferences`), open PRs and PRs merged since the date whose title/body/branch name the issue, local worktree `issue-<n>` under `~/workspaces/worktrees/<repo>/`. Writes `plan/ongoing-work-<stamp>.tsv`, flag `PICKED-UP` if closed, has a closing PR, a naming PR, or a worktree. Final assertion: output rows = stories and 10 columns each. Retries `gh` 3 times.

### check-cards.sh (67 lines)
Per card file: expected issues from `manifest.tsv`; (1) every issue has a card, none twice; (2) card is in the batch manifest; (3) all 18 judgment fields present and not a placeholder or empty; (4) review-check, kind, still-relevant, size, architecture-change, priority-proposal, priority-change, iteration-fit each start with an allowed value; (5) fit stale/hold/close-candidate cites an issue, PR or path; (6) fit needs-dependency has an `#N` in hard-depends-on; (7) fit ready has no `#N` in hard-depends-on; (8) every `#N` in hard-depends-on, blocks, soft-related, overlap-candidates is a known number (issues and PRs share one space; `known.txt`); (9) each overlap entry starts `#N <type>` with an allowed type. Prints `file issue N: message`, exit 1 on any.

### check-buckets.sh (58 lines)
(1) BUCKETS.md and DEPENDENCIES.md exist, no placeholder; (2) every open issue with a card is in exactly one bucket; (3) each bucket row equals its card on priority, kind, size, architecture, fit; (4) ranks run 1..n; (5) order inside bucket follows priority, kind, size; (6) every hard card dependency on an open issue appears as `- #A needs #B` or is satisfied by a path through other lines; umbrella parents and self edges exempt (rule 3.9.8); (7) no cycle (`tsort`).

### check-overlap.sh (90 lines; modes pairs, merge, report)
`pairs` builds `overlap/pairs.tsv` from card-declared overlaps, three or more shared title words in a group, body links in both directions; writes stubs and prompts. `merge` joins four chunk reports. Both refuse once `OVERLAP-REPORT.md` exists unless `OVERLAP_FORCE=1`. `report` checks: (1) no placeholder or empty field; (2) verdict one of duplicate/overlaps/supersedes/superseded-by/related; (3) proposed action one of close-as-duplicate/merge-scope/link-only/no-action; (4) close-as-duplicate names a surviving `#N`; (5) count of `## Pair #` headings equals count of `Pair source` lines.

### check-decisions.sh (26 lines, R1 only in use)
(1) no placeholder; (2) decision headings = "unlocks" lines; (3) seven further field labels appear once per decision; (4) every needs-decision issue on exactly one "unlocks" line; (5) every issue on an "unlocks" line is needs-decision; (6) every tier-3 needs-dependency issue is on an "also frees" line; (7) every issue on an "also frees" line is a known open issue.

### check-epic-files.sh (88 lines, targets `plan/work-map/iteration-3` by default)
1 one file per owner (4 epics) and per story, set equals map; 2 each story once as a heading in its owner's epic in map order; kickoff names the right file; 3 no unfilled slot, no `<issue>` left, no long dash; 4 per story: start-check for each prerequisite, "now" when none; decision text word for word; owner asks exactly when decision names the issue owner; scope note present; settle line per in-iteration merge-scope partner with right owners; shared-file line exactly for stories in cross-notes; route override word for word or the chain row of its type and complexity; plan approval yes only for complex without override; steps 3 to 10 present (8); claim command with `--pipeline none`; every issue link points at its own number; 5 each lane sequence in its epic file equals `lanes.tsv`; 6 every cross-note naming an owner is in that owner's file. R2 note: it still targets Iteration 3 (QA-CARRYOVER-4dec F8, R2-7).

### check-xlink.sh (40 lines)
For each slice report: file exists; no placeholder; each issue block exactly once; `Link needed` type in needs/blocks/merge-scope/settle-together/conflicts/duplicate/related/none; each adjustment in one of the forms none, confirmed:, add-dependency #A needs #B hard|partial:, add-overlap #A #B merge-scope|link-only:, same-owner #A #B:; first issue of each adjustment is a known key; second issue of overlap or same-owner is a known key or an Iteration 3 number (below 1000); a dependency target is a known key or below 1000.

### Related, not read in full by me (UNVERIFIED beyond header or PROCESS)
`live-check.sh` (R1 closed-issue refusal), `tiers.sh`, `expand.sh`, `split4.sh`, `apply-xlink.sh`, `epic-files4.py`, `normalize-cards.sh`, `repair-overlap-headings.sh`, `card-set.sh`.

## 5. Owner-approval gates

### The rule
- R1 PROCESS S0c (24 Nov): "Final step is a recommendation for Clay to approve ... Nothing is written to GitHub before that."
- R1 SPEC step 7 (line 134): "Clay approves, changes or rejects. Nothing is written to GitHub before that." Step 8 (line 137): the approved set is saved as `APPROVED-LIST.tsv`; "Any change Clay made in chat is recorded in PROCESS.md first." R1 SPEC section 9 line 178 repeats it.
- R1 PROCESS S0d: "every GitHub write waits for Clay's approval and is read back."
- Every R1 presentation step ends "Nothing written to GitHub" (S10, S17) and every R2 apply script is dry run unless `--apply` is passed (apply-approved.sh line 2, apply-iter4.sh line 1-2).
- The guard is procedural plus the dry-run default. I found no script that checks an approval token before `--apply`: UNVERIFIED that none exists, I read the head of both apply scripts only.

### Where the owner approved
| Date and place | What was approved | Words recorded | What it unlocked | Where recorded |
|---|---|---|---|---|
| 24 Nov, before work | Plan of work: spec first, then follow it; reuse earlier inputs; milestone is rel-7.0.0; nothing written before approval; cross-compare agent agreed | "Order Clay set: write the spec first, log it here, then follow it end to end" (S0c) | Start of the run | R1 PROCESS S0c |
| 24 Nov 23:14 UTC (Central evening) | Rejects first answer: 21 issues is too few | "21 issues? Doesn't seem like enough" (S5a) | Re-cut as tiers; decision list as first output | R1 PROCESS S5a |
| 25 Nov about 9:20 AM | "accelerate into a final plan ready to present" and include a protocol document | (S9) paraphrased in PROCESS | Protocol document written | R1 PROCESS S9 |
| 25 Nov about 10:05 AM | Rejects 25-issue list: minimum 50, estimates "horrible" | S11 quotes "your time estimates are horrible: issues are run by agents, many in parallel" | New step 6a (`expand.sh`); rule 12 no time or capacity estimates | R1 PROCESS S11 |
| 25 Nov 10:28 to 10:35 | #487 must not be in; bucket by theme; no closed issue on any list | S13 | `expand.sh S`, theme split, `live-check.sh` | R1 PROCESS S13 |
| 25 Nov 11:02 AM | Asked for list by person, subject and complexity (not an approval) | S17 | Presented | R1 PROCESS S17 |
| 25 Nov 12:04 PM | Owner rule: "nothing waits on his answer"; open questions never gate work | S20 (rule 15) | Map rebuilt; 58 issues | R1 PROCESS S20 |
| 25 Nov 8:05 PM | "get it ready to push the iteration updates, then update Ryan and Leandro" (closest recorded words to approval of the 58 list) | S28 | `apply-approved.sh --apply`: Iteration 3 + milestone rel-7.0.0 on 58 issues; 16 blocked-by links; folder PR 853 | R1 PROCESS S28; APPROVED-LIST.tsv (58 rows); apply-log.md |
| 26 Nov | "no story stops for plan approval or for the owner unless something is ambiguous or two sources conflict" | S33 | Agents answer what has an obvious recommendation and record it | R1 PROCESS S33 |
| 27 Nov | Plan Iteration 4 following the protocol end to end; William as fourth developer | R2 PROCESS R1 entry | R2 run | R2 PROCESS |
| 27 Nov 2:20-2:53 PM | "a fourth review was authorized (the protocol's cap of three reviews was met)"; swill-ib is William (entry sits under Fri 27 Nov) | R2 PROCESS entry "2:20 to 2:53 PM Central: owner's decisions" | xlink review round 4 | R2 PROCESS |
| 28 Nov from 1:15 PM | Move nine of his Iteration 4 stories into Iteration 3, assign to himself | R2 PROCESS line 59 | Board Iteration set on nine, seven assigned to clayphi, each read back | R2 PROCESS entry "Sat 28 Nov, from 1:15 PM Central" |
| 30 Nov about 3:30 PM | Took #899; "directed that the evidence comments be posted without asking" | R2 PROCESS | Comments posted on #898 and #899 | R2 PROCESS |
| 30 Nov evening | "put those six on William in Iteration 3 ... assign them to William" | R2 PROCESS | `apply-william-30nov.sh --apply` | R2 apply-log.md lines 1-22 |
| 30 Nov 5:30-6:15 PM | Take the whole Orca catch-up cluster, park in Iteration 4 | R2 PROCESS | `apply-orca-cluster-30nov.sh --apply`: 14 issues | R2 apply-log-orca-cluster.md |
| 2 Dec 12:45 PM | "Yes approved iteration 4 modifications" | Quoted in R2 PROCESS (2 Dec 11:30 AM entry) | Rebuild; board write of Iteration 4 plan (apply-iter4.sh, header "Owner (Clay), 2 Dec 2026") | R2 PROCESS; apply-log.md line 24 |
| 2 Dec about 12:50 PM | Approved the Coder 546 recommendations (not the hour figure; hours are not a gate; Job A tested end to end locally before merge) | 546-approval-brief.md section 5 | 546 agent may start `/sc:implement`; revision list sent 12:48 PM | R2 546-approval-brief.md |
| 4 Dec | Include all open Iteration 3 issues; reallocate Leandro's work | R2 PROCESS 4 Dec entry | Plan rebuilt | R2 PROCESS |
| 6 Dec about 9:45 AM | "owner yes" to take Leandro off every issue | apply-log.md header "owner yes 6 Dec 2026 about 9:45 AM Central" | 19 removals (R2 apply-log.md lines 298-317) | apply-log.md |
| 7 Dec | "renewed completion, board/assignment writes, publication and merge" | R2 PROCESS "Resumption status" | Final apply (129), reassign (6), PR 1221 published; PR 1222 repair | R2 PROCESS; TASK-ITERATION4-FINALIZE-20261207 in IronFlow (not read by me) |

### Other gates owned by the owner in the story files
- `plan/work-map/gates.tsv` (R2): 22 gates at 27 Nov, 27 and 29 later, 32 on 7 Dec (check 8 count). A gate "always wins" over any recommendation text (R2 PROCESS xlink r1 fixes). Cover holds, permission decisions, removals, identity options.
- Plan approval in story files: complex stories without a route override need plan approval (check-epic-files.sh check 4: "Plan approval: yes only for complex without override"). R1 S29 added a plan-approval stop before implement. R1 S33 (Clay, 26 Nov) removed stops except ambiguity or conflicting sources.
- Owner-only actions listed, not done: `RYAN-BOARD-ACTIONS.md` (12 items); Iroborus#104 IB-Lea removal; merge of release promotion "is Clay's release promotion, not this session's merge" (R2 PROCESS header).
- Merges: the session merged PRs only on the owner's yes ("Merged by me on the owner's yes: #935, #936, #947" R2 30 Nov) and "merge when green with every comment handled" (R1 S33).

### How approvals were recorded
- Chat answer, then a PROCESS.md entry with date, time (US Central) and wording (both runs; R1 SPEC line 137).
- `APPROVED-LIST.tsv` (R1): 58 rows `issue, iteration, milestone, priority-or-dash`.
- `apply-log.md`: header line names the owner instruction and UTC time (R2: "Apply log, remove IB-Lea (Leandro) from open issues, owner yes 6 Dec 2026 about 9:45 AM Central"); each write one line; each read-back one line.
- Snapshots before each owner-directed change: `snapshots/before-*/` (R2: before-william-fix-30nov, before-orca-cluster-to-clay-30nov, before-lane-fixes-2dec, before-ongoing-2dec, before-refresh-6dec, ...).
- Weak points recorded: R1 has no PROCESS line with the exact words approving the 58-issue list (closest is S28). R2 2 Dec board write: "Not reviewed independently" (PROCESS). Several R2 changes after a PASS were checked only by `check-workmap.py` and "not independently reviewed" (28 Nov, 1 Dec, 2 Dec entries).

## 6. Board-write proofs

### How read-back is done
- Before write: `gh issue view <n> --json state`; only OPEN is written; a closed or unreadable issue is skipped with "nothing written" (apply-approved.sh lines 33-34; apply-iter4.sh `st=$(gh issue view ...)` then skip if not OPEN).
- Current Iteration and milestone read from `gh project item-list` (R1) or the live board; write only the fields that differ ("already 'Iteration 4'" lines are the no-op case).
- Write: board Iteration by GraphQL `updateProjectV2ItemFieldValue`; issue not on the board is added first (`addProjectV2ItemById`); milestone by `gh issue edit`; assignee added only, never removed by `apply-iter4.sh` (header lines 1-7). Each write retried once on failure, failure logged, other issues continue.
- Read-back: after all writes, each issue is read again from the live board and printed as `READBACK <repo>#<n> (OK, planned <login>): state=OPEN assignees=... iteration=...`. A difference prints `MISMATCH`.
- Footer: `readback done: mismatches=0 write failures=0 changes attempted=116` (R1) or `skipped: 12  failures: 0` (R2 7 Dec).
- Proof files: apply-log.md (append only, one header per run with UTC time and the instruction), logs/apply-run-*.txt, logs/blocked-by-apply-*.txt, logs/apply-iteration4-7dec.txt, logs/reassign-iteration4-7dec.txt.
- Dry run first: `apply-iter4.sh` and the reassign script run without `--apply` print "would set"; QA-FINAL-7dec records both dry runs (exit 0, 8 board additions, 59 iteration updates, 62 assignee additions, 12 skips, zero failures) before the live apply.

### Results by write
| Date | Run | What | Writes | Read-back | Mismatches | Skipped / failed and why | Evidence |
|---|---|---|---|---|---|---|---|
| 25 Nov 8:05 PM Central (log stamp 26 Nov 01:59 UTC) | R1 | Iteration 3 and milestone rel-7.0.0 on 58 issues | 116 (58 x 2) | all 58 | 0 | failures 0 | R1 logs/apply-run-0159.txt (117 lines, last line "readback done: mismatches=0 write failures=0 changes attempted=116"); apply-log.md |
| Same | R1 | Blocked-by links | 16 written, 1 already set (#612 on #611) = 17 | missing = 0 | 0 | none | R1 logs/blocked-by-apply-0203.txt (18 lines) |
| 30 Nov | R2 | William's six into Iteration 3 | Iteration on 6, board add on 3 repos (IronOps#5, #3, InfraDocs#26), assign swill-ib on 3 | 6 READBACK lines | assignee empty on 3 | Assignment FAILED on IronOps#3, #5 and InfraDocs#26: the writer account (clayphi) has read access only on those repositories | R2 apply-log.md lines 1-22 |
| 30 Nov | R2 | Orca cluster of 14 to Iteration 4 and clayphi | 13 board adds, 14 Iteration, 14 assignee | 14 READBACK lines (all assignees=clayphi, iteration=Iteration 4 in the lines I sampled) | 0 seen | none seen | R2 apply-log-orca-cluster.md (56 lines) |
| 2 Dec | R2 | Iteration 4 plan to the board (first write) | counted in log: 82 correct read-backs | "82 of 83 correct" (PROCESS); my count of the section: 82 OK, 1 MISMATCH | 1 | Ironeye#13: assignment of clayphi failed, `permissions.push` false for clayphi on Ironeye; board shows ironbelly. 7 skipped as read-only Ryan's (IronOps, InfraDocs). PROCESS says "Not reviewed independently" | R2 apply-log.md lines 24-297; PROCESS 2 Dec entry |
| 6 Dec | R2 | Remove IB-Lea (Leandro) from open issues | 19 removals OK ("removal OK; assignees now: []") | each line prints new assignee list | 0 | 1 FAILED: Iroborus#104, HTTP 404, the writer account has pull but not push or triage there; Ryan or Clay must remove it. Listed as not an Iteration 4 story | R2 apply-log.md lines 298-317; PROCESS 7 Dec resumption status |
| 7 Dec | R2 | Final Iteration 4 plan (129 stories) | 59 "iteration written" lines, 62 planned assignee additions, 8 board additions (counts from QA dry run and resumption status; 59 written lines confirmed by my grep) | 117 READBACK lines, 117 OK, 0 not OK | 0 | 12 skipped, failures 0: 7 IronOps, 3 InfraDocs, 2 Ironeye (read-only for the writer account, Ryan's); listed in `plan/work-map/iteration-4/RYAN-BOARD-ACTIONS.md`; writes NOT complete for those 12 | R2 logs/apply-iteration4-7dec.txt (373 lines; last line "skipped: 12  failures: 0"); apply-log.md lines 319-690 |
| 7 Dec | R2 | Reassign six moved stories (swap assignee) | 6 swaps | 6 "(read back OK)" | 0 | failures 0. #927 swill-ib to clayphi; #939, #971, #993, #994, #995 clayphi to swill-ib | R2 logs/reassign-iteration4-7dec.txt; apply-log.md line 691 |

### Notes
- 129 planned = 117 writable + 12 skipped (PROCESS "Resumption status"; my READBACK count 117 matches).
- Newly opened after the frozen planning snapshot and "neither was silently added at publication": Coder's boot-gate issue and IronClaude's image-generation request (PROCESS). check-workmap.py check 2 lists such issues as "opened since the pull, not planned" (resume log: Coder#584, IronClaude#1220).
- The 6 reassign swaps use a separate script (`reassign-6dec.sh`) because `apply-iter4.sh` only adds assignees (R2 PROCESS 6 Dec M3).
- A milestone count check: R1 S34: the milestone held 59 issues, the approved list 58; the extra is #362, milestoned by the owner on 24 Nov before the apply. Lesson recorded: compare the milestone against the approved list before quoting a count.
- Repeat-safety: running `apply-iter4.sh` again prints "iteration already ..." and "already assigned" instead of writing (visible in the log head).

## 7. Supervision / watchdog design

### Layer 1: planning workers (R1 and R2, card/overlap/merge/selection/QA agents)
Source: R1 SPEC section 7 (lines 158-163); R1 PROCESS S2, S3, S4, S5b; logs/*.heartbeat.
- Every agent gets a watchdog started in the same message: a background Monitor loop, 60 s cycle.
- Progress signal = placeholder count in the agent's output file (`{{RF_PLACEHOLDER:*}}` count falls as it fills). Second signal = heartbeat file `logs/<worker>.heartbeat`, one line after each card (example: `2026-11-27T15:59:54Z card done: 785 (all 14 cards filled)`; QA example: `Sat 28 Nov 09:59 Central: check 10 computed ...`).
- Stall = no change in 10 minutes. R1 ladder: one nudge naming file and last card; 5 more minutes then stop and replace on the same stub (continues from first unfilled card); second stall on the same batch: smaller batches of 5 (SPEC line 161). A progress line every 10 min (S2).
- Return text is never trusted: read the file, run the checker (SPEC line 162; S2 failure 4).
- Prompts carry "fill the first card/pair before reading further" (S2 failure 3, S3) and "never edit or delete a heading line" (S3).
- Observed: batch 02 silent 11 min, flagged at 660 s, nudged 22:31, finished 22:38; the worker said edits landed before the nudge, so effect of the nudge unknown (S3 correction 2). Merge agent silent 10 min while reading; the nudge crossed with its finish. Rule: allow a merge agent 15 min of silent reading; ask for a heartbeat after the reading stage (S4).
- False done: a scan agent's report had no placeholders from the start, so the watchdog reported it done at once (R2 PROCESS R1 entry: "ignore that line"). The orchestrator also read a stub return contract (`status: failed`) as final in R1 S5b because the skill writes it first.
- Stub-first design is what makes resume possible: output file with placeholders is the state.

### Layer 2: story agents building real work (R2, from 28 Nov)
Scripts: agent-watchdog.sh (36 lines, E2B lead and nine story worktrees; rule "nothing may sit idle for minutes", 29 Nov) and agent-supervisor.sh (115 lines, 3 Dec: "cover only my own work").
- Poll: every 60 s read each agent's Orca terminal screen (`orca-ide terminal list` for the worktree, `terminal read --screen`).
- States (supervisor): WORKING (footer "esc to interrupt", background agent, or "to manage" with no question on last lines); FINISHED (the worker's result file has `outcome: succeeded`); WAITING (permission prompt "Do you want to proceed", or idle with Yes:/No:, "My recommendation", "approve" on last lines; reported at once and every 10 min "so Clay's answer is chased"); IDLE (anything else idle).
- Action only after 3 idle polls: API error text, or the script's own unsent "continue" on the input line, gets Ctrl-U then "continue" and Enter (prints NUDGED). It never types over other text. Because a grey suggestion looks like typed text, it probes: types "x"; if the line is then exactly "x" it was a suggestion; sends Backspace; clears; sends continue. Otherwise it reports "IDLE ... NOT nudged" (4 Dec: a "keep going" suggestion blocked a resume).
- Idle for another reason: prints IDLE with the last 6-7 screen lines, repeated every 10 min (watchdog: 15 min).
- Old-lead sweep: an idle lead is sent a SWEEP order at most every 5 min (supervisor header; later disabled by `STALE_LEAD_CHECK=0` since 1 Dec when IronFlow coordinated).
- Files: `watch.json` (re-read each cycle, so adding a worker needs no script edit: review gap G2), `state.md` (rewritten every cycle: worker, state, idle polls, result-file outcome), `actions.log` (append-only record of every key sequence sent, with time and text: gap G3), `logs/supervision.log` (one line per worker per cycle). Paths in IronFlow `.dev/coordinator/live/`.
- Window: 55 minutes then "re-arm" message; the owner or session must re-arm.
- Sizes: logs/supervision.log is 20,727 lines; by state word counts in my grep: WORKING 8,285, FINISHED 5,730, WAITING 4,374, IDLE 2,262. NUDGED lines go to the monitor's stdout, not the log (0 in the log).

### Failures of supervision and what the disk record allowed
| Event | What happened | What the on-disk record allowed | Source |
|---|---|---|---|
| R1 workspace crash, 25 Nov 8:41 AM | All agent sessions gone (all had finished). Four follow-up questions sent through the question tool were lost | State on disk complete: cards (134), overlap reports (105 pairs), buckets, dependencies, TIERS, plans, adversarial artifacts, scripts, templates, prompts, PROCESS, SPEC. Nothing was on GitHub. Resumed with snapshot 2 and drift check | R1 PROCESS S5b, S6 |
| R1 adversarial watchdog | Read stub return contract as final | Orchestrator re-read after the skill finished | R1 PROCESS S5b |
| R1 E2 supervision, 26 Nov | Answers typed into agent terminals sometimes left unsent in the input box; five agents stopped on questions with the lead idle | Rule: read the terminal back and confirm the agent took the message | R1 PROCESS S31, S33 |
| R1 monitor run-log lost | Run-log lived in a throwaway worktree and was deleted with it (git-ignored folder) | Events reconstructed from PROCESS; rule: copy run-log out first | R1 PROCESS S18 |
| R2 weekend, 28-30 Nov | "The scheduled sweep and the lead's terminal were gone; 22 hours of nothing supervised". #761 waited about 4 hours for a typed go; closeouts of 29 Nov said #901 and #915 were not done but the session had reported #901 done | Agents restarted from their issue worktrees and result files | R2 PROCESS 30 Nov (supervision after the weekend) |
| R2 crash 2 Dec about 1:00 PM | The helper applying the rebuild was killed | Rebuild redone with the same scripts (split4, mapinputs, apply-xlink, work-map, overview), snapshots in `snapshots/before-ongoing-2dec/` | R2 PROCESS 2 Dec entry |
| R2 6 Dec crash or interruption (inferred) | QA-REFRESH-6dec-round2.md left with verdict "TODO"; QA-CARRYOVER-4dec-round3.md left as a stub (heartbeat "start, check 0") | QA-FINAL-7dec states the interrupted report "remains unchanged and incomplete; it is not treated as a pass" and runs a fresh independent review. Cause of the interruption not stated in files I read: UNVERIFIED | R2 qa/QA-FINAL-7dec.md; logs/qa-carryover-r3.heartbeat |
| 7 Dec resume | After interruption the session wrote a "Resumption status" block at the top of PROCESS.md and ran check-workmap.py again (all 20 PASS) | Execution checklist in IronFlow `.dev/tasks/to-do/TASK-ITERATION4-FINALIZE-20261207/` (cited; not read by me). Reviewer response "recovered from the reviewer's saved response because notification delivery lagged" (QA-HANDOFF-PREFLIGHT) | R2 PROCESS header; logs/check-workmap-resume-7dec.txt |

Design facts the record supports:
- Every step writes its result to disk before reporting, which is why the R1 crash lost nothing (R1 PROCESS S5b "keep that").
- Snapshot folders before each owner-directed change let a rebuild be redone (R2 snapshots/before-*).
- Heartbeat files plus placeholder counts are cheap and worked; terminal-screen reading is brittle (suggestion text, unsent input, "to manage" with old shells).
- Supervision covered only the session's own workers after 3 Dec (supervisor header).

## 8. Review-loop caps

### The rule
- R1 SPEC line 130: "Fix loop: blocking findings go back to the file's author, at most 2 fix cycles (3 reviews). Open blocking findings after that are shown to Clay, never passed."
- Same wording in R1 PROCESS S8 ("fix loop rule: at most 2 fix cycles, then escalate") and in R2 PROCESS ("the protocol's cap of three reviews", "two-fix-cycle limit").
- A fresh agent does each review (QA-PROMPT-TEMPLATE "You did not produce the work you review"), so reviewer is not the author.

### How it was applied, loop by loop
| Loop | Reviews and verdicts | Fix cycles | At the cap | Source |
|---|---|---|---|---|
| R1 selection list | r1 FAIL (2), r2 FAIL (1, count staleness) | 2 | After r2 the fix was a mechanical rebuild and "mechanical recount (not a fresh review, by the rule that a mechanical correction gets a mechanical check)". No round 3 | R1 PROCESS S8, S10 |
| R1 decisions list | r1 FAIL (1), r2 PASS | 1 | Not reached | S9, S10 |
| R1 expanded proposal | 55 r1 FAIL, 51 r2 FAIL, 51 r3 PASS | 2 | Round 2 text said "the last fix cycle allowed before escalating"; round 3 text said "the last allowed before escalating"; PASS | S15 to S17 |
| R1 work map | r1 FAIL (2), r2 FAIL (3), r3 FAIL (2) | 2, then fixes after r3 | "No fourth review (two-fix-cycle limit); the decision on accepting the fixes goes to Clay." Fixes were checked by grep and by diff of order and lanes against a pre-fix snapshot | S22 |
| R1 epic and story files | r1 FAIL (2), r2 FAIL (2), r3 FAIL (1) | 2, then fix after r3 | "Fixed without a fourth review (two-fix-cycle limit)" | S26 |
| R2 first work map | r1 FAIL (6), r2 PASS | 1 | Not reached | R2 PROCESS R1 entries 11:55, 12:15 |
| R2 cross-link work map | r1 FAIL (4), r2 FAIL (1), r3 FAIL (1), r4 PASS | 3 | Cap met at r3. Producer fixed r3 B1 with `connected-rows.awk` and a mechanical check (995 mentions, 0 missing), then ran new `check-workmap.py` (14 checks) first. The owner authorised a fourth review ("a fourth review was authorized (the protocol's cap of three reviews was met)"). Entry: "Total: four reviews, three fix cycles" | R2 PROCESS 27 Nov 1:57-2:53 PM |
| R2 28 Nov build | r1 FAIL (1), r2 FAIL (1), r3 PASS | 2 | PASS at third review. "Total for this loop: three reviews, two fix cycles (the protocol's cap)". Cheap minors fixed after the PASS and checked only by `check-workmap.py` 18 of 18 ("not independently reviewed") | R2 PROCESS 28 Nov |
| R2 1 Dec refresh | r1 FAIL (3), r2 FAIL (2), r3 PASS | 2 | Third review PASS with 3 medium. M1 fixed; M2 and M3 "Not fixed (the review cap is reached; for the owner)" | R2 PROCESS 1 Dec 4:43 PM |
| R2 4 Dec carry-over | r1 FAIL (3), r2 FAIL (2), r3 started and not completed (stub) | 2 | Round 3 "(the last of the cap) next". Report is a stub. Outcome UNVERIFIED. Final state reviewed by the 7 Dec review | R2 PROCESS 4 Dec; qa/QA-CARRYOVER-4dec-round3.md |
| R2 6 Dec refresh | r1 FAIL (4), r2 interrupted | 1 | Superseded by 7 Dec final review | qa/QA-REFRESH-6dec-round2.md |
| R2 7 Dec final | review found 1 blocking, targeted fix, targeted recheck PASS | 1 | A fresh independent reviewer "initially found one Blocking missing-input handoff, then verified the targeted start-condition correction and returned PASS" | qa/QA-FINAL-7dec.md |
| R2 7 Dec preflight | one bounded verification PASS | 0 | n/a | qa/QA-HANDOFF-PREFLIGHT-7dec.md |

### What happened when the cap was reached (all instances)
1. R1 selection: mechanical rebuild plus mechanical recount, no round 3.
2. R1 work map, R1 epic files: blocking findings fixed by the producer, checked by grep/diff, not reviewed again; the owner told the fixes need his acceptance. I found no recorded owner acceptance line for either: UNVERIFIED. (The owner later used the files: PR 853 merged 25 Nov 8:28 PM.)
3. R2 cross-link map: the owner explicitly authorised a fourth review. PASS.
4. R2 1 Dec: open mediums left for the owner. R2 4 Dec and 6 Dec: loops ended by interruption, replaced by a different final review.
5. Pattern seen in both runs: after the last review the producer made small unreviewed fixes (R2 28 Nov, 1 Dec, 2 Dec), guarded only by `check-workmap.py`. `check-workmap.py` was first used at the 27 Nov 2:20-2:53 PM entry (14 checks); its header says "a reviewer should find nothing a script can find".
6. The producer's own timing: one QA round took about 13 minutes in R1 (S8); xlink rounds took 15 to 40 minutes (R2 PROCESS times).

Note: the cap in R1 SPEC line 130 (2 fix cycles, 3 reviews, open blocking shown to the owner, never passed) was exceeded once in R2 (cross-link map, fourth review) and only with the owner's recorded authorisation. In R1 the cap was kept by not re-reviewing, which left fixed-but-unreviewed blocking findings (work map, epic files).

## 9. Regressions after publication

### Iteration 4 handoff: PR 1221 and PR 1222 (7 Dec)
Sources: R2 PROCESS.md "Resumption status" block; R2 handoff-pr-body.md; R2 handoff-fix-pr-body.md; R2 qa/QA-HANDOFF-PREFLIGHT-7dec.md; scripts/check-handoff-regressions.py. I did not read the pull requests on GitHub.

Timeline as recorded:
1. Original handoff PR 1221 (publish 129 stories, three owner epics, feature indexes, story files, RYAN-BOARD-ACTIONS.md) was "merged externally by ironbelly at 12:02 PM Central, merge aef5eb6821acec662e9d8b5c109981a05caecaed. This session did not merge it." The monitor run (`/sc:pr-submit --monitor 3`) had not finished: its checklist line "GitHub checks and automated reviews completed (monitor runs after opening)" was unchecked.
2. The merge happened before its review comments were fixed. Follow-up PR 1222 "repair scope gates and planning instructions", branch `docs/iteration4-instruction-fixes`, addresses "its four review comments (two duplicate one partial-gate defect)" (handoff-fix-pr-body.md). "No repair is pushed to that merged head."
3. Three verified instruction conflicts fixed in the generator, not in isolated copies:
   - Partial-scope launch gates: emit partial prerequisite checks only for their dependent scope, including when that issue is the preceding lane story; keep hard waits and ordinary lane ordering.
   - Route precedence: bind the story's explicit owner route and decisions, so generated claim suggestions cannot omit required brainstorm and design stages.
   - Mandatory planning: remove the simple-bug "no plan" exception where the required route supplies a workflow plan and implementation consumes that path.
4. Clay's direct 7 Dec revision applied in the same PR: read handoffs and start the owner session from production `master` after Clay's release promotion, not by pulling `integration`; per-story development base branches stay separate. "Production delivery is Clay's release promotion, not this session's merge." After the correction merged, contents read on `master` still returned 404, so "production links are not yet available"; "Nobody should start from an unreleased handoff."
5. A later review finding (Codex comment 4830129004, in QA-HANDOFF-PREFLIGHT-7dec) said actual GitHub blockers must be checked before worker or worktree launch. Repair pushed as commit c7b3d235bcda2c2912c53553cbc3ad4e7b46ccea. Independent postfix verification PASS (qa/QA-HANDOFF-PREFLIGHT-7dec.md): all three epics (E1-ironbelly.md:102, E2-clayphi.md:115, E4-swill-ib.md:83) query actual `blocked_by` before worktree creation or worker launch; any open blocker, even partial, waits for issue-owner reconciliation; launch, claim bypass and automatic link removal are forbidden; an unreadable blocker query stays pending; claim.md:44 refuses open blockers for every pipeline value. Scope: instruction consistency against source only; live blocker behavior, worker runtime and production release were not exercised.
6. Evidence kept as negative evidence: an earlier ruff 0.17.3 runtime failure is "negative evidence, not waived"; pinned ruff 0.15.20 full-tree lint and source-test format PASS. GitHub's post-push head read lagged; later reads confirmed the new head with no second push. The draft merge guard was released; "no gate disabled".
7. Not claimed: no story implemented or closed; 12 Ryan-only board actions remain; no claim that Clay's release occurred.

### What check-handoff-regressions.py guards
Header: "Regression checks for the actual generated Iteration 4 handoff instructions." It runs on the generated folder (stories.json, stories/, features/, epics/), not on templates. Nine assertions are listed in section 4 (a to i): hard prerequisite kept in launch check; partial prerequisite only in the partial-scope line; lane predecessor gate; no "no plan" exception text; no "owner route can be skipped" text; binding route-precedence phrase; plan instruction present; feature links resolve; three epics carry six required preflight and delivery phrases. PR body says it "failed on the old committed instructions, and the regenerated package passes" and negative witnesses "read the old committed files and demonstrate all three forbidden cases"; result PASS for 129 story contracts. When the script was written is UNVERIFIED; the PR body only says it was run against the old committed files (fail) and the regenerated package (pass), so no equivalent guard is recorded as running before PR 1221 was opened.

### Earlier post-publication problems in R1 and R2
| Date | What was published | Regression | Fix | Source |
|---|---|---|---|---|
| 25 Nov | Claim change (PR 850) and work files (PR 853) merged to `integration` | Workspaces install from `master`; "nobody had the change until release PR 854 reached master". Owner: "we cannot start if it's not on master" | Rule "merged" for installed things means on `master`; messages say pull master and install `@master`; release PR 854 merged 9:05 PM | R1 PROCESS S30 |
| 25 Nov | PR 853 work files | Codex and Augment found: missing plan-approval stop before implement; claimed shared-file stories not counted in both epics; #834 continuing on closed PR 849 (replaced by 852) | Fixed in the generator before merge | R1 PROCESS S29 |
| 26 Nov | Epic template | Running leads read the file once, so an edit on `master` does not reach them (step 13 worktree cleanup added by PR 875) | Message told leads to pull master and re-read section 7 | R1 PROCESS S31 |
| 26 Nov | Closeout after merges | Worktrees kept every finished story: `.superclaude` leftovers outside `.dev/` not saved by cleanup script | Clay filed issue 881 | R1 PROCESS S31 |
| 26 Nov | Status note S33 | "rel-7.0.0 has 11 of 59 closed" vs milestone set on 58 | Correction entry S34: #362 was in the milestone by the owner's hand on 24 Nov | R1 PROCESS S34 |
| 26 Nov | A wrong instruction by the producer | Told the #289 agent to fix a thread on PR 887 from a status read 20 min old; Ryan had already merged it | Rule: re-read a pull request's state just before acting | R1 PROCESS S33 |
| 28 Nov | A note in PROCESS | Said a fix was made in `mapinputs.sh`; sed edited a file that did not contain the text | Entry corrected in the later PROCESS entry; real fix in XLINK-09.md | R2 PROCESS 28 Nov |
| 30 Nov | Statement on #898 | Claimed `--depth quick` alone would not help; `SKILL.md:284` says explicit pins override | Correction recorded in PROCESS | R2 PROCESS 30 Nov |
