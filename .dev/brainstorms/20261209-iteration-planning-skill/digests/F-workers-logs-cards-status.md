# Digest F: worker prompts, logs, cards, xlink, overlap, snapshots, status documents

Run 1 = /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261124/ (R1)
Run 2 = /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/ (R2)
Read-only digest. No design. Unverified items are marked UNVERIFIED.

## 1. Prompt kinds

Prompt files sit in `<run>/prompts/`. R1 has 30, R2 has 81. Agent type is NOT written inside the
prompt files. It is named in R2 `SPEC-RELEASE-PLANNING-RUN.md` lines 107-128 and 206-207
(worker = `rf-analyst`, gate = `rf-qa`, started "in one message", no model override, so they
inherit the session model; `PROCESS.md` line 25 says "tier 1b session model").
Prompts are filled from `templates/WORKER-PROMPT-TEMPLATE.md`, `OVERLAP-PROMPT-TEMPLATE.md`,
`MERGE-PROMPT-TEMPLATE.md`, `QA-PROMPT-TEMPLATE.md` (SPEC lines 107-128).

### 1.1 Kinds table

| kind | run | agent type | inputs it names | output file | special rules |
|---|---|---|---|---|---|
| card-batch-NN | R1 x11, R2 x30 | `rf-analyst` | SPEC section 3; `batches/batch-NN.md`; `inputs/<n>.md`; (R2 adds `key-map.tsv`) | `cards/batch-NN-cards.md` (pre-built stub with machine data) + `logs/card-batch-NN.heartbeat` | one card per issue; fill `{{RF_PLACEHOLDER:*}}` with Edit; fixed value vocab; check claims against `git show origin/master:<path>`; never write to GitHub; "Do not stop to ask" |
| overlap-1..3 | R1, R2 | `rf-analyst` (cross-compare) | SPEC 3.6; stub `overlap/OVERLAP-REPORT-N.md`; both inputs of each pair; cards | same stub, filled in place + `logs/overlap-N.heartbeat` | pair list fixed (R1: 28 pairs in chunk 1; R2: 24); "same area is not an overlap"; unsure = `related` + `UNVERIFIED:` |
| overlap-4 (scan) | R1, R2 | `rf-analyst` | SPEC 3.6 and rule 3.9.8; `overlap/pairs.tsv`; `manifest.tsv`; all cards; `parents.tsv` | `overlap/OVERLAP-REPORT-4.md` (header-only stub; append blocks) | finds pairs nobody listed; names two groups to cross-check by hand (770-777,781 vs 782-823); no new pair = one line saying what was scanned |
| merge | R1, R2 | `rf-analyst` | SPEC 3 + step 4; all cards; `overlap/OVERLAP-REPORT.md`; `manifest.tsv`; `parents.tsv` | `plan/BUCKETS.md`, `plan/DEPENDENCIES.md`, `logs/merge.heartbeat` | 10-20 buckets; each issue in exactly one bucket; "use only cards and overlap report"; runs `scripts/check-buckets.sh` before returning. R2 adds KEY rule and "bucket = category, not repository" |
| selection-A / -B | R1 only | `rf-analyst` (blind pair) | SPEC 3 + step 5 (rules 3.9.1-3.9.7); BUCKETS; DEPENDENCIES; cards; overlap report; `release-procedure.md` on master | `plan/SELECTION-A.md` / `-B.md` | blind to each other; two cut lines (small, large) with totals (XS=0.25, S=0.5, M=1.5, L=4, XL=8 working days); capacity is an assumption; version check |
| adversarial | R1 only | `debate-orchestrator` (prompt says "You are the debate-orchestrator") | plans A and B; SPEC 3; `SELECTION-TEMPLATE.md`; cards as fact source | `plan/adversarial/SELECTION-MERGED.md` + skill artifacts + `return-contract.yaml` | follows `/sc:adversarial` skill and refs; `--depth quick`; non-interactive; fact disputes settled by card, judgment disputes by debate; last section "Disagreements for Clay" |
| decisions | R1 only | `rf-analyst` | SPEC 3; `plan/TIERS.tsv`; cards; `cards/refresh-changes.md`; earlier draft in `SELECTION-MERGED.md` s.5 | `plan/DECISIONS.md`, `logs/decisions.heartbeat` | groups 58 needs-decision issues by the one owner question that unlocks them; "Suggested answer" per block; runs `scripts/check-decisions.sh` |
| recheck | R1 only | `rf-analyst` | SPEC 3; regenerated `inputs/<n>.md`; existing cards | card edits in place + `cards/refresh-changes.md` + `logs/recheck.heartbeat` | 7 issues; only comments newer than snapshot 1 (UTC time given); never edit Machine data or headings; times in US Central |
| xlink-NN | R2 x23 (01-11, 13-24) | `rf-analyst` | SPEC 3; `key-map.tsv`; cards; inputs; DEPENDENCIES; OVERLAP-REPORT; BUCKETS; `plan/SPLIT-ALL.tsv`; `overlap/xpairs.tsv` | `xlink/XLINK-NN.md` (stub with ISSUE and PAIR blocks) + heartbeat | see section 4 |
| qa-* (selection, selection-round1, decisions, expanded, epicfiles, workmap) | R1 x6 | `rf-qa` | SPEC 3 + step 6; `PROCESS.md` S6+; files under review; facts sources | `qa/QA-<NAME>.md` (stub, numbered checks) + heartbeat | "did not produce the work"; recompute every check; live read-only `gh`; verdict PASS or FAIL only; Blocking vs Minor grading in stub; later rounds append a "Round N" block with earlier findings to retest |
| qa-workmap | R2 | `rf-qa` | same | `qa/QA-WORKMAP.md` | 17 numbered checks (R1 had 8); checks 10-14 gate lists and retests of earlier rounds; prompt 17.8 KB vs 8.5 KB |
| qa-carryover-4dec (+round2, round3) | R2 | `rf-qa` | files changed by the 4 Dec update; snapshot `snapshots/iter3-carryover-4dec/` | `qa/QA-CARRYOVER-4dec[-roundN].md` | 9 checks; rounds 2 and 3 repeat the whole prompt and append a "Round N" paragraph naming earlier blocking findings (F1, F3, F6, R2-1, R2-5) |
| qa-refresh-6dec (+round2) | R2 | `rf-qa` | files changed on 6 Dec; snapshot `snapshots/before-refresh-6dec/` | `qa/QA-REFRESH-6dec[-round2].md` | 9 checks (round 2: 7); round 2 is "a fresh one"; runs dry-run scripts only, never `--apply`; "never name a bare issue number"; bans files named REPORT, SUMMARY, FINDINGS, ANALYSIS |
| build-848 | R1 | a Claude session in an Orca worktree (model UNVERIFIED) | issue 848 on GitHub | `.dev/issues/848/result.md` + PR | a build brief, not analysis. Runs `/sc:issue --claim 848 --pipeline none`, next-steps, `/sc:pr-submit --monitor 3`; each command through the Skill tool, never in a subagent; never merge |
| pr-iteration-3 (+ `-body`) | R1 | Claude session in worktree | branch `clayphi/iteration-3-work-files` | PR URL | opens PR with `/sc:pr-submit --monitor 3`; PR body kept in a separate file |
| pr-iteration3-addendum | R2 | worker session in a fresh Orca worktree | branch `clayphi/iteration-3-clay-addendum` (head `ee57a870`, 11 files) | `.dev/issues/addendum-pr/result.md` (3 lines) | verifies HEAD sha and `git diff --stat` count (exactly 11 files) first; fixes only real errors in those files; text copied from E2 is reported, not fixed |
| start-/restart-/fix-/lead-/issue-* | R2 | per-issue Claude agents in Orca worktrees; one lead session | see 1.4 | `.dev/issues/<n>/result.md` | hand-written dispatch briefs, see 1.4 |

### 1.2 Invariant skeleton (all analysis workers, R1 and R2)

Read from card-batch-01, overlap-1, overlap-4, merge, selection-A, decisions, recheck, xlink-01, qa-*:

1. Title line: `# Worker task: <kind> (<run name>)`.
2. `## Role and boundary`: "read-only analysis worker for Clay (GitHub `clayphi`)"; writes only its own output file and heartbeat; never comments, labels, assigns, closes, pushes or commits; never prints a key or token; "names nobody with an at-sign".
3. `## Read first`: numbered absolute paths: SPEC section, batch manifest or stub, per-item inputs, facts sources.
4. `## What you cover` or `## What you do`: the explicit item or pair list, in order.
5. `## Steps`: with exact output vocabularies (for example Kind = `gap-closer | bug-fix | enhancement | docs | test | chore | decision`).
6. Heartbeat line: "After each <unit> write the time and the <unit> to `logs/<name>.heartbeat` (overwrite the file)".
7. `## Output`: one stub file. "Fill it in place with Edit. Never rewrite the whole file. No placeholder may remain".
8. `## Rules`: plain English, short sentences, no em or en dashes; evidence for every claim; unproven = `UNVERIFIED:` plus the one check that would settle it; "Do not stop to ask".
9. `## Return`: "reply with only the path" (some return two paths).
10. Optional trailing `## Round N` block (QA, recheck): what changed and earlier findings to retest.

Pre-conditions: the output stub exists on disk with machine data filled; placeholder token is `{{RF_PLACEHOLDER:...}}`; a script checker is named when one exists (`check-buckets.sh`, `check-decisions.sh`).

### 1.3 Differences between R1 and R2 in the same kind

- R2 card prompt adds a **Keys** paragraph (offsets: Coder 10000, IronOrca 20000, IronOps 30000, Ironeye 40000, orchestrator-sandbox 50000, InfraDocs 60000, Ironbrain 70000, IronFlow 80000, llm-workflows 90000, GFxAI 95000) and a **Repository context** paragraph (read other repos with `gh api repos/<owner>/<repo>/contents/<path>` or `gh search code`, never clone, never deep-read GFxAI). Source: R2 `prompts/card-batch-01.md` lines 15-17.
- R2 card title: "open issues outside Iteration 3, all repositories except Iroborus". R1: "IronClaude open issues".
- R1 card-batch-11 has an extra paragraph for 5 issues opened after snapshot 1 (default branch now `integration`, rulesets, 723 closed as duplicate of 702, 827 and 829 disposable test issues). Other R1 card prompts differ only in title, manifest path and issue list (diff of 01 vs 02).
- Stale copy-forward in R2: `card-batch-21.md` and `card-batch-23.md` still say "145 in this planning set" and "Iteration 3 ... 59 issues"; R2 `overlap-4.md` still says "IronClaude issues" and names the 716/717 sub-issue groups; its diff to R1 is path lines only. Prompts were copied and path-substituted; counts were not always refreshed.
- R2 has NO selection, decisions, recheck, adversarial or build-848 prompts (those kinds exist only in R1 `prompts/`). R2 instead has xlink, carry-over, refresh and hand-written briefs.
- Batch pairs are identical except title, manifest path and issue list (R1 selection-A vs B differ only in plan name and paths; overlap-1 vs 2 only in report name).

### 1.4 Hand-written dispatch prompts of R2 (work outside the scripted flow)

Written by the supervising session for per-issue agents, not from a template. Common tail: do not
merge; write `.dev/issues/<n>/result.md` with three lines `outcome`, `artifacts`, `pull_request`;
"stop only for a hard blocker" and write `.dev/issues/<n>/blocker.md`; never `rm -rf` an unguarded
variable (use `T=$(mktemp -d)` and `rm -rf -- "${T:?}"`); open the PR with `/sc:pr-submit --monitor 3`;
"work end to end, no stops to ask about phases".

| file | what it asked | why needed (as the prompt says) |
|---|---|---|
| `restart-721-20261130.md` | Restart 721 agent. Run `/sc:implement` on approved plan phase P0 (evidence), take two open fixes S-1, P-1, then write and run the estimator-phase plan in the same run. | Terminal closed over the weekend. Owner approved the plan (quoted, relayed by the supervising session 30 Nov ~11:30 AM Central) and wanted the estimator built too, not only evidence. Recorded as "directed addition: do not stop to ask". |
| `restart-761-20261130.md` | Restart 761 agent. Follow publish steps P1-P5 of `source.md`; put document at `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`; open PR; comment on issue; do not start gap-by-gap follow-up. | Draft parked at gate G2 ("no git add, commit, push, comment until Clay types go in this session"). The go was given outside the terminal, so the prompt quotes it and says: if the plan insists on a go typed in the session, print the summary and wait. |
| `restart-761-20261201b.md` | Resume `/sc:implement` on `TASK-WF-revisionRequest2-20261201-080804/` from Task 4 retry 3; new retry rule (one more attempt, then record findings as open questions and accept); run Tasks 5-11, stop at G2 and report the hash. | Workspace shut down on morning of 1 Dec (after 9:54 AM, restart ~11:50 AM Central). Ledger ended `T4: retry n=3 step=revert`. Shows resume-from-ledger. |
| `restart-901-20261130.md` | New branch `clayphi/issue-901-followup`; plan and implement two remaining criteria (halted worker detected within minutes; retry message and agent resumes), shown in a real or simulated coordinator run. | PR 933 merged but closeout comment of 29 Nov said NOT done: only static contract rule and tests. |
| `restart-915-20261130.md` | New branch `clayphi/issue-915-part2`; settle whether a ccsession ID can ride on an Agent call; small valid role evals of 3-4 models with the Decide module. | PR 935 merged, closeout said NOT done; earlier three-model pilot "invalid and unscored". |
| `start-877-promotion-20261201.md` | Second half of 877: promote kept spec-panel variants (Stoprule keep-and-commit, then Diffgate fold) as separate change sets and PRs; record retirement of Ledger, Ponytail, Armb; max 3 fix rounds, fix only High, P1 or security; rest in one follow-up issue. | PR 940 delivered findings; owner approved all five outcomes (commit `a15185b89`); closeout left two items open. Approval authorizes only manifest rows listed by path. |
| `start-898-20261201.md` | `/sc:workflow --depth quick` should pass depth to its `/sc:reflect` call. Scratch run first, record evidence; if quick already reaches reflect, record and stop with no change. | Runs in parallel with 899 and 923, so a "Coordination" section names files the agent must NOT edit. |
| `start-899-20261201.md` | Research, then build: should claim, reflect or both change so reflect can use an issue's acceptance criteria. Written decision, comment with path, then the build. | Cites measured counts (110 of 122 `parsed-sparse`, 114 in Tier 2). Carries owner direction of 30 Nov: one central depth and complexity system (923, 721, 930). |
| `start-915-routes-20261201.md` | Finish 915: prove and document every route by which agent calls reach gateway models (per-call alias, inherit, `CLAUDE_CODE_SUBAGENT_MODEL`, agent files); do NOT test context limits; do not build Decide module (issue 917). Orca terminals, never headless; logs under `.dev/research/915-agent-routes-20261201/`. | Closeout note of 1 Dec listed three remaining items. Rule: "Never mark a test invalid and move on: if a call cannot be observed, find out why and fix the setup." |
| `start-916-20261201.md` | Give agent files an explicit `model:` line (tier ids for 12 sonnet agents, `inherit` for the rest) under owner decisions D1-D13 on issue 915; prove live through the gateway. | Builds on 915's merged PRs (935, 960, 964). Later blocked by role limits (see 932). |
| `start-923-20261201.md` | Complexity engine: written scoring framework first (factors, scale, bands, labelled examples), then where it lives, comparison design, tier rule for issue 921. | Owner answers D1-a, D2-c, D3-c quoted. No live Jev or paid run. |
| `start-932-20261201.md` | Role tier limits must not apply to models named in agent files. Answer three open questions from live evidence (can the proxy tell an agent request from a person's; which repo; what Members see); tests in `tests/unit/test_ccsession_tiers.py`. If no field distinguishes the two requests, write `blocker.md` with choices and stop: "Do not invent a policy". | Issue 916 (PR 979) could not move 12 agents to `claude-gw-tier1b` because the Member role is refused tier 1b. Owner decision of 28 Nov. |
| `fix-closeout-plugin-sync-20261201.md` | Copy 6 differing closeout files from `src/superclaude/` to `plugins/superclaude/`, keep scripts executable, change nothing else; PR "fix(plugin): resync the closeout skill copy after pull request 1029". | `integration` red since PR 1029 (3:29 PM Central 1 Dec) changed `src/` not the plugin copy; test `test_closeout_plugin_mirror_is_a_byte_copy_of_src` failed on every open PR. Unplanned repair found during supervision. |
| `lead-e2b-kickoff.md` | Lead session for addendum epic E2B (nine issues moved from Iteration 4 to 3 on 28 Nov). Quotes the epic kickoff prompt, lists owner instructions per story, adds four "things the epic file cannot know" (older worktrees `gaps-761-new-j`, `gaps-761-research` to read read-only; #354 also assigned to two other people so the assignee check would stop; which stories stop for the owner; start each agent with `worktree create --agent claude` and the model tier the story file names). | Generated epic file cannot know local state; the lead prompt layers manual facts on top. |
| `issue-claim-skips-planning-description.md` | Body text for a GitHub issue (not an agent brief): `/sc:issue --claim` skips brainstorm and design for medium and complex issues because `--create` writes an unplanned "Fix approach". Ask: run brainstorm then design first, stop for owner review, add a regression test. Evidence: 9 of 27 medium or complex claims started directly at `/sc:workflow`. | Owner called it a showstopper. Found when issue 963's first build found 5 of 14 duplicate pairs (rebuild 14 of 14). |
| `issue-recommend-approved-plan-description.md` | Body text of a second issue: `/sc:recommend` treats any plan in an issue as approved. Acceptance: an agent-written Fix approach for a complex feature still routes via brainstorm and design; recorded owner approval goes straight to executor; tests for both. | Same failure as 963; claim side is issue 1083, this one is the recommend side. |

Pattern: hand-written briefs cover (a) restart after terminal or workspace loss, (b) unplanned repair
tasks, (c) issue agents launched by a supervising session, (d) filing issues for defects found in the
run. Each has the owner's quoted words, a "where it stands" paragraph, a "Coordination" paragraph naming
sibling worktrees not to touch, and the blocker and result file convention. One owner quote in
restart-721 contains profanity and is not reproduced here.

## 2. Logs

Note: `apply-run-0159.txt` and `blocked-by-apply-0203.txt` are in R1 `logs/` (29 files), not R2.
R2 `logs/` has 70 files: 30 card heartbeats, 4 overlap, 23 xlink, 3 qa-carryover, 1 qa-workmap,
1 merge heartbeat, plus the files below.

### 2.1 What each named log proves

| file | what it is | what it proves |
|---|---|---|
| R1 `apply-run-0159.txt` | 116 lines `#N: iteration 'none' -> 'Iteration 3' written` and `#N: milestone 'none' -> 'rel-7.0.0' written`, 58 issues x 2 fields | The approved Iteration 3 list was written to GitHub (project Iteration field and milestone). Last line: `readback done: mismatches=0 write failures=0 changes attempted=116`. So: write, then read back, then count mismatches and failures. |
| R1 `blocked-by-apply-0203.txt` | 17 lines `#A blocked by #B: written (<reason>)` | The GitHub "blocked by" links were written from `plan/DEPENDENCIES.md`. Reasons seen: `dependency`, `planned order (Decision 5: re-scope #590 once #766 lands (overlap report: merge-scope))`, `same lane: one scope shared, runs after it`. One line is `already set` (#612 blocked by #611). Footer `readback missing=0`. So 16 written, 1 already set, 0 missing. |
| R2 `apply-iteration4-7dec.txt` (373 lines) | Board write for Iteration 4: 129 stories. First line `stories in Iteration 4: 129`. | Counts by grep: 117 READBACK lines, all `(OK, planned <person>)`, no non-OK readback; 40 `iteration 'none' -> 'Iteration 4'`; 19 `'Iteration 3' -> 'Iteration 4'`; 58 `iteration already 'Iteration 4'`; 8 `added to the board`; 12 skipped. Footer `skipped: 12  failures: 0`. Skipped = `read-only, Ryan's` for IronOps (7), InfraDocs (3), Ironeye (2) (lines 43-52, 79-80): the script does not write to repositories where the actor has no write access. READBACK lines for 939, 971, 993, 994, 995 show `assignees=clayphi,swill-ib`: the apply script only ADDS an assignee. |
| R2 `reassign-iteration4-7dec.txt` | 6 lines + `failures: 0` | The follow-up fix for that: `927: swill-ib removed, clayphi added`; `939, 971, 993, 994, 995: clayphi removed, swill-ib added`; each ends `(read back OK)`. Apply is add-only; a separate script (`reassign-6dec.sh` per qa-refresh-6dec-round2 check 6) replaces assignees. |
| R2 `check-workmap-resume-7dec.txt` | Output of `scripts/check-workmap.py` | 19 PASS lines then `ALL CHECKS PASS`. Check names (order as printed 1-11, 15, 16, 19, 20, 17, 18, 12, 13, 14): story set = key-map minus excluded = split file (208 stories, 129 in Iteration 4); every story open and not in a milestone (2 issues opened since the pull, not planned: Coder 584, IronClaude 1220); markdown equals json; lanes; start conditions; no text makes someone other than the owner the actor; every referenced issue survives (1414 mentions); gates all shown (32); no em or en dashes; no story is Leandro's, William only in repos he can push to (38 stories); GitHub assignees keep their issues; owner statements true; ccsession work is Clay's; Ironeye work is Ryan's; IronOps and InfraDocs are Ryan's; no recommendation contradicts gate; no cut-off notes; apply-xlink idempotent; page script parses; overview counts. Why "resume" is in the file name: UNVERIFIED (probably a re-run after an interruption). |
| R2 `refresh-1dec.log` | Output of a refresh pipeline run (1 Dec, UNVERIFIED which script) | Counts per repository (IronClaude 134, Coder 22, IronOrca 8, IronOps 8, Ironeye 5, orchestrator-sandbox 4, InfraDocs 4, Ironbrain 2, IronFlow 2, llm-workflows 1, GFxAI 2; total 192 issues, 192 keys, 223 field rows); `split4` person counts (all issues: Ryan 52, Clay 56, Leandro 31, other 6; Iteration 4 set: Ryan 34, Clay 29, Leandro 8, other 5); `mapinputs` (9 prerequisites outside the set still open; 145 story-override rows, 76 in Iteration 4); `apply-xlink` (`dry_run=0; dependencies: 0; overlap pairs: 0; same-owner suggestions: 10`; 145 issue rows; 1208 connected-decision rows). It then FAILED: `work-map: story count mismatch`, check 1 reported `json-only [520, 857, 890, 898, 899, 916, 923]` vs `want-only [939 ... 40013]`, and a `KeyError: 857` traceback in `check-workmap.py` line 72. It proves the checker catches a stale work map after new issues are added, and that a refresh run was left in a failing state until the map was rebuilt. |
| R2 `normalize.log` | 6 lines `2026-11-27T15:59:09Z normalized cards/batch-NN-cards.md` (batches 04, 07-11) | A script rewrote six card files at the same second to a common format after the workers finished (the workers did not all write fields the same way). UNVERIFIED which fields it normalized (log shows no detail). |
| R2 `gateway-router-settings-before-20261203.json` | Saved copy of a gateway router configuration before a change | Shape only: LiteLLM-style router settings (`routing_strategy`, `num_retries`, `timeout`, `fallbacks`, `model_group_alias`, `enable_pre_call_checks`, cooldown and parallel-request limits, a Redis host and a password field, `default_fallbacks`, `stream_fallback_models`). A password-like value is present; it is not reproduced here. The supervision log (line 19858) says the only change was `model_group_alias {jev-1.14.0: typesafe/jev-latest}` and that this file is the "before-state". Proves: a rollback copy was taken before an owner-approved change to shared infrastructure. |

### 2.2 Apply and reassign results (counts, mismatches, failures)

- Iteration 3 apply (R1): 58 issues, 116 changes, mismatches 0, write failures 0 (`apply-run-0159.txt` line 117).
- "Blocked by" apply (R1): 17 links, 16 written, 1 already set, readback missing 0 (`blocked-by-apply-0203.txt`).
- R2 apply log for William's six into Iteration 3 (`apply-log.md` lines 1-22, 30 Nov 2026): 6 issues; 3 `assignment FAILED` (IronOps 5, IronOps 3, InfraDocs 26: the person has no write access there), so READBACK showed `assignees=` empty for those three while iteration was set.
- Iteration 4 apply (R2): 129 stories, 12 skipped read-only, 0 failures, 117 readbacks all OK; add-only assignment left 5 stories with two assignees (939, 971, 993, 994, 995) until the reassign run fixed them (6 changes incl. 927, 0 failures).
- First R2 run of the checker after a refresh failed (see `refresh-1dec.log`); the final run passed 19 of 19 checks.

### 2.3 Heartbeat convention

Every worker overwrites `logs/<name>.heartbeat` after each unit of work (prompt rule). Observed forms:
- ISO UTC, one line: `2026-11-27T15:59:54Z card done: 785 (all 14 cards filled)` (R2 card-batch-01); `2026-11-24T22:32:27Z card 821 done; check-cards fixed 820 fit` (R1 card-batch-04); `2026-11-24T23:11:35Z section 9 done; all sections filled, checks passed (0 placeholders, 0 dashes)` (R1 selection-A); `2026-11-27T18:49:57Z DONE all 20 issue blocks and 60 pair blocks filled, no placeholder left` (R2 xlink-02); `2026-11-24T23:47:20Z step 5 merge complete and validated; return contract written (status partial)` (R1 adversarial).
- QA heartbeats are appended, not overwritten, and use local time words: `Wed 25 Nov 10:37 CST check 1 done` (R1 qa-expanded, 3 rounds in one file, ends `report complete, verdict PASS` for round 3 after FAIL in rounds 1 and 2). R2 `qa-workmap.heartbeat` has 129 lines over 27-28 Nov.
- Size is tiny (25 to 93 bytes) except QA files (1 KB to 13 KB). One `qa-expanded.start` file holds an epoch number (`1795623261`).
- Use: an orchestrator watchdog (R2 PROCESS.md line 25: `/tmp/cards-watch.sh` "reports each batch done or stalled for 10 minutes"). What the script reads (mtime or last line) is UNVERIFIED; the script is in /tmp, not in the run folder.
- Heartbeats are not uniform: time zones and formats differ (`CST` vs `Central`, ISO UTC vs words). R1 `qa-workmap.heartbeat` has two overlapping time sequences (11:46 to 11:59, then 11:50 to 11:52), so more than one writer or round appended to the same file (cause UNVERIFIED).

### 2.4 supervision.log (R2, 722 KB, 20,727 lines)

Two kinds of line (verified by regex over the whole file):

1. Poll lines, 20,651: `HH:MM:SS <worker> <STATE> idle=<n>`. One block per minute (first block 00:27:07, second 00:28:10, last 01:57:55). A block lists every watched worker, in worktree-name order. `idle=<n>` counts consecutive polls in the same WAITING state (max seen: `idle=30`, `12:06:20 issue-916 WAITING idle=30`).
2. Annotation lines, 76: free text by the supervising session. Prefixes: `ACTION` (19), `SWEEP:` (5), `CLAY ANSWERS` / `CLAY:` (5), and dated notes (`30 Nov:`, `1 Dec:`, `2026-12-03 17:46 CST ACTION ...`) for the rest.

Counts by state (awk on column 3): WORKING 8,285; FINISHED 5,730; WAITING 4,374; IDLE 2,262.
Counts by worker (poll lines): issue-761 3,440; issue-721 2,506; issue-877 2,140; issue-915 1,583; issue-901 1,583; issue-1083 1,517; issue-963 1,195; issue-879 1,015; issue-354 1,015; e2b-lead 1,015; issue-553 856; issue-970 617; issue-916 504; issue-923 443; agent-watch-build 360; issue-899 256; pragmatic-open-asks 199; issue-898 169; issue-917 132; issue-932 56; issue-922 50.

What the annotations show (line numbers in `supervision.log`):
- Approvals relayed: `1369` "761 approved by Clay; 721 revision requested (complexity scaling + standard allowance...); 721 not approved"; `7722` "CLAY ANSWERS: pressed 1 on 761 prompt; merged PR 935".
- Supervising session merging PRs on the owner's yes (`9055` "959 merged by me on Clay's yes"; `9443` "960 merged by me on Clay's order").
- Safety interventions: `10129` "721: refused an unguarded rm -rf $S/* prompt; told to use ${S:?} on a mktemp dir"; `11028` "refused 899 rm ./*"; `15636` "approved 761 rm of its own literal /tmp/t11f... scratch dir (guarded by cd && chain)". These became the "never run rm -rf on an unguarded variable" line in every later brief.
- Round caps: `13323` "721 at round 13; told: only High/P1/security fixed in PR from now, others to one follow-up issue"; `13332` owner questioned 13 review rounds and 721 was put on HOLD; `13347` "no more rounds, one follow-up issue". Later briefs state "At most 3 fix rounds".
- Stall and crash handling: `18369` "workspace crashed and restarted ~19:00Z (all agent terminals lost, supervisor dead). Relaunched #1083 agent with resume-after-crash.md ...; supervisor re-armed"; `13776` "workspace shutdown recovered: restarted 761 agent (brief restart-761-20261201b), supervisor and cron 01fc1ac1 re-armed"; `19876` "#721 agent stalled in plan review ... nudged"; `20106` "stalled in T8 (subagent waiting 40 min) ... nudged".
- Defect found and filed as issue: `10237` closeout `settle.sh` pipefail plus `grep -q` bug; `10364` filed issue 970; `18002` filed issue 1083 (claim skips brainstorm and design); `18491` filed 1101.
- Gateway change under owner yes: `19854` added a gateway model, `19855` removed it again (401: key hidden inside existing entry), `19858` set `model_group_alias`; `19861` "#611 DONE ... verdict JEV_BEATS_TABLE (Jev 25/30, table 11/30)".
- Integration drift: `11926` "PRs 982 and 990 CONFLICTING (integration moved); told 721 and 899 to merge integration"; `19628` "PR 1107 went DIRTY after Ryan's #772 landed".

Supervision heartbeat equals "poll one line per worker per minute, plus a diary". It is the nearest thing to an event log of the build phase; the planning phase has no equivalent beyond `PROCESS.md`.

## 3. Cards

### 3.1 Counts (grep `^## Issue ` over `cards/batch-*-cards.md`)

- R1: 11 batch files, 133 cards (per batch: 14,14,13,10,14,14,13,14,14,8,5). 15 files in `cards/`: 11 batches + `archive-closed.md` (6 closed cards) + `corrections.md` (10 blocks) + `refresh-changes.md` (7 blocks) + `late-additions.md` (4 issues: 834, 837, 838, 839).
- R2: 30 batch files, 214 cards (per batch: 7,1,10,8,12,7,7,10,13,13,5,3,8,1,9,8,7,0,3,0,9,7,9,9,9,9,9,9,9,3). Batches 18 and 20 are empty shells (header only, "Issues in this batch:" blank; 492 bytes each): their issues had closed or been moved. 32 files in `cards/`: 30 batches + `archive-closed.md` (80 closed cards, 303 KB) + `corrections.md` (16 blocks). R2 has NO `refresh-changes.md` or `late-additions.md`: later additions were carded as new batches (12-20 on 28 Nov, 21-22 on 4 Dec, 23-30 on 6 Dec; dates from `qa-carryover-4dec.md` and `qa-refresh-6dec.md`).
- R2 `cards/` also holds a hidden `.claude/agent-memory/` directory (an agent wrote its memory there; contents not read).

### 3.2 Card layout (verified from R1 `batch-01-cards.md` and R2 `batch-09-cards.md`)

File header (4 lines): `# Cards for batch NN (<scope>)`; run line with spec and snapshot timestamp and source SHA of master; worker instruction ("replace every double-brace RF_PLACEHOLDER marker ... with Edit. Never rewrite the file. Machine data is already filled: do not edit it."); `Issues in this batch: <list>`.

Per card: `## Issue <key>: <title>`, then `### Machine data (filled by script, do not edit)`, then `### Judgment fields (worker fills each, one line unless noted)`.

Machine data (9 lines, script-filled): Link; Group (starting guess); Type / labels; Assignees; Created / updated; Current fields (Priority; Complexity; Effort); Board (Status; Size; Iteration; Milestone); Backlog review by ironbelly (yes/no, with sub-lines Its state, Its size, Its priority, Dependencies it lists); Comments on the issue (count).

The 18 judgment fields, in order (R1 `batch-01-cards.md` lines 25-42):
1. Review check (`confirmed | corrected | no-review | could-not-check` + one sentence)
2. Theme
3. Kind (`gap-closer | bug-fix | enhancement | docs | test | chore | decision`)
4. Still relevant (`yes | partly | stale | already-done` + evidence)
5. Size (`XS | S | M | L | XL`)
6. Architecture change (`none | moderate | large` + why)
7. Hard depends on
8. Blocks
9. Soft related
10. Overlap candidates (entry starts with type: `duplicate | overlaps | supersedes | superseded-by | related`)
11. Hold or blocker (named owner hold, parked state or missing decision, with source, or `none`)
12. Priority proposal (`Urgent | High | Medium | Low`)
13. Priority change (`same | raise | lower`)
14. Priority evidence
15. Iteration fit (`ready | needs-dependency | needs-decision | too-large | hold | stale | close-candidate`)
16. Fit reason
17. Evidence read
18. UNVERIFIED (item with the one check that would settle it, or `none`)

Differences seen R1 to R2: R2 keys are offset numbers (card for Coder issue 546 is `## Issue 10546`; its Link field shows `IronbellyOrg/Coder/issues/546`); R2 Review check often just `no-review`; separator after an enumerated value is `:` in R1 and sometimes ` | ` in R2 `batch-21-cards.md` (hence `normalize.log`); R2 `batch-21-cards.md` header still says "(IronClaude open issues)" and "Source SHA of IronClaude master: e20e8cce6" though the snapshot is 2026-12-01 (copy-forward in the stub generator).

### 3.3 Mechanics of the three side files (R1)

All three are append-only change records that sit beside the cards. The card text itself is edited in place for `corrections` and `refresh`; `late-additions` is a separate list of cards.

**corrections.md** (R1 10 blocks, R2 16 blocks). One block per field corrected after an independent check found text wrong or stale: `## Issue <n>, field "<Field>" (<time Central>)` then `- **Why:**`, `- **Old:**`, `- **New:**` (full old and new line). Real example, R1 issue 540: Why = "Independent QA (qa/QA-SELECTION.md, finding F1, live read of pull request 762 on Wed 25 Nov): the pull request was merged into master on Tue 24 Nov at 10:23 PM Central, before the second snapshot, not open." Old Fit reason said the fix was in open PR 762; New says merged to master (merge commit f8bda7848), default branch is now `integration` which lacks it, so a master-into-integration sync PR covers #540 and #555. Another R1 example: issue 553 Iteration fit `needs-decision` to `hold` (decision was already taken 17 Nov; what is open is an outside fact). R2 reasons seen: 9 x "check-cards format: overlap and dependency entries start with #N (6 Dec 2026)"; 3 x "cross-issue analysis (XLINK-NN.md): add-dependency ..." (556 needs 563 and 564, 734 needs 1004); 1 x "review of 1 Dec round 2, B1: the dependency on #1004 added by XLINK-14 is withdrawn" (so a QA finding reversed an xlink adjustment); 2 x checker format fixes (a `;` split inside one entry). So R2 corrections are mostly checker-format fixes and xlink writes into the cards.

**refresh-changes.md** (R1 only, 7 blocks: 517, 702, 727, 769, 779, 780, 816; header "Snapshot 1: Tue 24 Nov 16:18 Central. Snapshot 2: Wed 25 Nov 08:46 Central"). Written by the `recheck` worker for issues edited or commented between two snapshots. Block shape: `## Issue <n>: <title>`; `- **What changed since the first snapshot:**` (new comments, authors, body edits); `- **Card fields changed (old to new):**` (field by field, plus "unchanged" list); `- **Evidence:**` (author, time Central, quoted phrase, live `gh` read). Real example, issue 702: the owner decided open policy questions in chat; rulesets applied 25 Nov 08:09 Central; PR 831 merged 08:48; Still relevant `yes` to `partly`; Overlap `#723 overlaps` to `#723 duplicate`; Hold `missing decision` to `none`; Iteration fit `needs-decision` to `ready`. It also records a checker false alarm (`known.txt` predates issue 826) and why the worker did not touch it ("outside my write set"). Rule from the prompt: "Work already done or in progress in a worktree does not by itself change the fit."

**late-additions.md** (R1 only, 4 issues: 834, 837, 838, 839 opened after snapshot 2 and before the recommendation). Header: "Written by the orchestrator from the live issue (read Wed 25 Nov 10:35 AM Central), same 18 fields as the card template. Not reviewed by a card worker; the independent review of the proposal checks it." Block: `## Issue <n>: <title>`, `- **Machine data:**` as one line, then the 18 fields with the same names (some on one line). Real example 837: Kind gap-closer, Size S, Hard depends on none, Iteration fit `ready`, with the pick-up note "Do not apply anything without the owner's go for that repo" and an admin-rights hold. UNVERIFIED field names the Priority field not read. This is the pattern for "issue arrived after the workers finished".

**archive-closed.md** (R1 6 cards; R2 80 cards). Full cards of issues that closed after snapshot 1, moved out of the batch files so counts stay right "kept for the record". Header: "Cards of issues that were closed after the first snapshot (kept for the record)". The R2 file also holds the machine-data block unchanged (Group "Ungrouped (newer issues)").

### 3.4 Format guard

A script `scripts/check-cards.sh` validates card format (names in refresh-changes.md line 13; its false alarm came from `known.txt`). R1 `known.txt` is the list of valid issue numbers it checks "soft-related" references against; a stale list produced "issue 702: soft-related names #826 which is not an issue of this repository". Fix: delete `known.txt` and the script rebuilds it (refresh-changes.md line 13).

## 4. Cross-link (xlink)

### 4.1 Why it was added in R2 (not in R1)

Source: R2 `PROCESS.md` lines 43-49 (entry "R2. Cross-issue and decision-context analysis", Fri 27 Nov 1:35 PM Central).
- The owner asked whether a cross-issue analysis had ensured that related issues and dependencies are linked, and that a decision on one issue takes another issue's subject and decisions into account. The planner's own answer: "partly".
- Done before: an overlap check (55 listed pairs plus a scan = 74 pairs) and a dependency map (72 lines), both limited to pairs inside one starting group or named by a card. Step 7 of the protocol (decisions) was skipped. Not done: "a decision-level check of every issue against every other subject and repository".
- The R2 xlink worker prompt gives the same reason in its own words (`prompts/xlink-01.md` lines 6-7): earlier passes "did not ask, for every issue, 'what is decided here, and which other issue decides something that this one must honor?'" with the examples "one issue fixes the format of a report entry and another issue prints that entry; one issue chooses where a setting lives and another reads it".
- R1 has no `xlink/` directory and no xlink prompts (R1 dir listing: `xlink: 0`).

### 4.2 Method (PROCESS.md lines 45-49)

1. `scripts/xlink-pairs.sh` finds candidate pairs across all subjects and repositories from shared files, identifiers, title words and explicit references. First run: 231 pairs, 205 new, 123 across subjects. Output `overlap/xpairs.tsv` (columns a, b, score, known or new, buckets, shared tokens).
2. `scripts/prepare-xlink.sh` makes slices of whole subject groups (first run: 7 slices, 144 issues) and writes a stub file per slice with an ISSUE block per issue and a PAIR block per candidate pair.
3. One `rf-analyst` per slice fills the stub (prompt `xlink-NN.md`).
4. `scripts/check-xlink.sh` checks the format; the analysis file must have zero violations.
5. `scripts/apply-xlink.sh [--dry-run]` applies accepted adjustments (see 4.5). Safe to re-run.
6. A fresh `rf-analyst` "synthesis" (`qa/XLINK-SYNTHESIS.md`) read all seven reports and returned FAIL with 8 blocking contradictions (PROCESS.md line 49): held issues narrowed to "live execution only"; two different identity options used as if one was chosen; an issue needing a host investigation given to a light-work person as a package edit; four same-owner suggestions broke the ccsession rule; "decide at the start so nothing waits" applied to owner holds and permission decisions; a settled pinned-plugin choice reopened; an issue treated as already superseded; a merged design said to satisfy two incompatible contracts. Fix: owner gates in `plan/work-map/gates.tsv` (22 stories at the time), person changes in `plan/person-overrides.tsv`.
7. Rule the planner drew (PROCESS.md line 49): "a worker's recommendation to 'decide inside the work' must never reach an owner hold, a permission, a spend or a removal; add an authority check to the cross-issue step".
8. Rebuild markdown and JSON (144 stories, each with its own decision context, plus 1067 normalized connected-decision rows), review again (`qa/QA-WORKMAP-xlink-round1.md` FAIL 4 blocking; `round3.md` FAIL 1 blocking; round 2 result not read, UNVERIFIED). A separate 28 Nov loop of three reviews ended PASS (PROCESS.md line 61).

### 4.3 Slices

`xlink/slices.tsv` (271 rows; tab separated, three columns, no header): `<key> <slice number> <subject group number>`. Example rows: `716 1 1` (issue 716, slice 1, group 1); `915 8 11` (slice 8); `943 13 3`; `1078 19 1`. The slice number is the NN of `XLINK-NN.md`; the group number is the bucket from `plan/BUCKETS.md` (blocks print "group 1"). `xlink/slices-new.tsv` holds the 46 rows of slices 19 to 24 (the refresh of 6 Dec).

Slices by origin (from file heads and process text):
- 1-7: first pass, whole subject groups, snapshot 2026-11-27T15:45:35Z (XLINK-01 has 20 issues and 35 pair blocks; XLINK-02 20 and 60).
- 8-11: issues added at the refresh of 2026-11-28T14:16:50Z (XLINK-11 head; slice 11 holds only issue 930).
- 12: no issue blocks; written BY HAND on 30 Nov for the Orca catch-up and upstream-monitor cluster (8 pair blocks); "not listed in `xlink/slices.tsv`, because it has no issue blocks"; has no prompt file (so no `xlink-12.md` in `prompts/`; prompts are 01-11 and 13-24 = 23 files).
- 13-16: refresh of 1 Dec (snapshot 2026-12-01T21:42:41Z per card-batch-21 header; UNVERIFIED which slice maps to that exact refresh).
- 17-18: carried-over issues from Iteration 3, 4 Dec (qa-carryover-4dec.md: "XLINK-17, XLINK-18").
- 19-24: new issues at the refresh of 2026-12-06T16:25:02Z (XLINK-21 and XLINK-24 heads); 46 issues.
- Block counts per file (grep of `### Issue` and `### Pair`; the Issue count includes one extra match on the `## Issue blocks` heading, so subtract 1): XLINK-01 20 issues/35 pairs; 02 20/60; 03 24/49; 04 24/42; 05 21/34; 06 16/7; 07 20/4; 08 10/47; 09 5/45; 10 3/27; 11 1/12; 12 0/8; 13 11/44; 14 15/78; 15 8/36; 16 9/7; 17 9/74; 18 9/74; 19 8/39; 20 8/17; 21 8/79; 22 8/35; 23 8/9; 24 6/7. File sizes: 9 KB (12) to 110 KB (21).

### 4.4 Block shapes

File header: `# Cross-issue analysis, slice N` (+ scope in brackets), `Snapshot <ISO>. Issues in this slice: <keys>. Fill every placeholder in place; see the worker prompt for the formats.`, then `## Issue blocks` and `## Pair blocks`. A trailing `<!-- end -->` marker closes hand-written files (XLINK-12).

ISSUE block (`### Issue <key>: <title>`; XLINK-01 lines 7-13):
- `**Repository and subject group:**` e.g. `IronClaude#716, group 1`
- `**Decisions and open questions in this issue:**` numbered list of design choices, formats, names, places, rules
- `**Must take into account (other issues):**` list `#KEY: the decision or subject to honor`, separated by `;`
- `**Links to add or confirm:**` "Confirm (recorded): ..." and "Add: ..."
- `**Recommended handling:**` one sentence: what the story's owner decides at the start so nothing waits
- `**Adjustment proposed:**` exact forms (below), or `none`, or `confirmed: already recorded`

PAIR block (`### Pair #A and #B`; XLINK-01 "Pair blocks"):
- `**Candidate:**` machine data: `score 42, new, subject groups 1/1, shared: orca worktree ps; reference add; ...` (hand-written ones say "read by hand, 30 Nov")
- `**Link needed:**` one of `needs | blocks | merge-scope | settle-together | conflicts | duplicate | related | none` (prompt vocabulary; observed also `needs (partial)` and `related (a link-only record is enough)`)
- `**Direction and reason:**`
- `**Decision context to carry:**` "From #A to #B: ...  From #B to #A: ..." or `none`
- `**Adjustment proposed:**`
- `**Evidence:**` short quoted phrase plus the issue it comes from

### 4.5 Adjustment kinds and how results were applied

Adjustment forms (prompt `xlink-01.md` lines 29-31; script header `scripts/apply-xlink.sh` lines 2-9):
- `add-dependency #A needs #B hard|partial: reason` -> a line `- #A needs #B: [partial: ]reason (cross-issue analysis)` in `plan/DEPENDENCIES.md`; a hard one also goes into A's card (field Hard depends on), which is why `cards/corrections.md` has "cross-issue analysis (XLINK-04.md)" blocks.
- `add-overlap #A #B merge-scope|link-only: shared scope` -> a pair block in `overlap/OVERLAP-REPORT.md` and a row in `overlap/pairs.tsv`.
- `same-owner #A #B: reason` -> only listed in `plan/xlink-same-owner.tsv` ("a person decides; nothing is moved here"). 25 rows.
- decision context (ISSUE "must take into account" + "recommended handling"; PAIR "decision context to carry") -> `plan/work-map/questions.tsv` and `plan/work-map/connected.tsv`.
- Everything is logged in `plan/xlink-adjustments.tsv` (625 rows, columns: report file, block heading, outcome, adjustment text).
- Mechanics seen in the script: validates form with regexes (invalid = "skipped: invalid adjustment"); a dependency whose first issue is not in the set is "skipped: first issue not in the set" (8 rows); a repeat across reports is "repeated proposal" (150 rows); a pair already present is skipped; the script rejects a dependency that would create a cycle (PROCESS.md line 46: reverse #549-to-#550 edge rejected: "inventory-before-worktree-deletion is a completion check, not a whole-story start dependency", replaced by a link-only relation).
- Counts in the log as it stands after re-runs (idempotent, so first-application counts are lost in it): context only (issue outside this set) 227; pair already in the overlap report 188; repeated proposal 150; already recorded 27; listed for a person (same owner) 25; skipped 8. By kind in col 4: 542 add-overlap, 58 add-dependency, 25 same-owner.
- First application (PROCESS.md line 46): 11 proposed dependency edges, 113 new overlap links (114 with one later close-step link; 188 overlap records including the original 74); 10 dependency additions accepted.
- Later fix of the script (PROCESS.md line 57): `apply-xlink.sh` and `check-workmap.py` read only `xlink/XLINK-0*.md`, so XLINK-10 (8 adjustments such as "#921 needs #923, partial") was never applied; glob changed to `XLINK-[0-9]*.md` and 20 lines (14 distinct) added.
- A QA finding can reverse an xlink adjustment: `cards/corrections.md` "review of 1 Dec round 2, B1: the dependency on #1004 added by XLINK-14 is withdrawn".
- The QA gate (`qa-workmap` check 9) requires every ISSUE block reference to survive in markdown and JSON (round 3 B1: 28 references lost, for example the 18-gap mapping of #761 and #10533 and #10497 on #20004).

### 4.6 Sample real findings (XLINK-01, XLINK-12)

- XLINK-01 issue 786: "same-owner #786 #10531: both build the same rebind step (run-current, then run-use) after a restart, one in the skill and one in the Coder launch script, so Ryan should hold both". Added to `xlink-same-owner.tsv`.
- XLINK-01 issue 788: "same-owner #788 #20013: both edit the WC-6 paragraph of WORKER-CONTRACT.md".
- XLINK-12 pair #10546 and #20013: `needs (partial)`; "only Job A steps A3 and A4 use its findings (the stale test paths, nested worker depth kept at 2 ...)".
- Typical "Recommended handling" wording: "The owner of #787 decides at the start not to build a fourth runtime list ... the pull request records the choice so #794, #797 and #801 start from it." The pattern: a decision is made by the story owner in the PR, recorded there, so no story waits for Clay (R2 prompt rule: "Nothing waits on Clay").

## 5. Overlap

### 5.1 Files

R1 `overlap/` (9 files): `OVERLAP-REPORT-1.md` (28 pairs), `-2.md` (26), `-3.md` (26), `-4.md` (19, the scan agent), merged `OVERLAP-REPORT.md` (99 `## Pair` blocks, 126 KB), `pairs.tsv` (80 rows), `pairs-refresh.tsv` (3 rows added after snapshot 2: 702/723, 723/826, 814/816, all `card-declared`), and two `.orig` files (`OVERLAP-REPORT-2.md.orig`, `-3.md.orig`: copies from before an after-the-fact edit; the diff shows a pair block removed, #702/#723, which closed as duplicate; reason for the edit UNVERIFIED beyond that).
R2 `overlap/` (7 files): `OVERLAP-REPORT-1..3.md` (24, 24, 22 pairs), `OVERLAP-REPORT-4.md` (header only, 525 bytes, 0 blocks: the scan found nothing or was dropped, UNVERIFIED), merged `OVERLAP-REPORT.md` (220 blocks, 150 KB), `pairs.tsv` (220 rows), `xpairs.tsv` (555 rows, 60 KB, candidates for xlink).

### 5.2 Where pairs come from (the "Pair source" field)

- `card-declared`: a card's "Overlap candidates" names another issue. Written as `card-declared+card-declared` when both cards name each other.
- `shared-title-words`: issues in one starting group sharing title words.
- `body-link`: one issue's text links the other.
- `agent-added`: the overlap scan agent (or a chunk agent) found it.
- R2 only: `cross-issue analysis (XLINK-NN.md)`: pair added by `apply-xlink.sh`.
- Combinations joined with `+`, for example `body-link+card-declared`.
- One R1 value is free text: `card-declared (added at the refresh of Wed 25 Nov 8:50 AM Central, by the orchestrator from the cards of both issues)`.

Counts of "Pair source" in the merged report:
- R1 (99 blocks): card-declared 41; card-declared+card-declared 19; agent-added 18; shared-title-words 7; body-link+shared-title-words 4; body-link+card-declared 3; card-declared+card-declared+shared-title-words 2; body-link 2; card-declared+shared-title-words 1; body-link+card-declared+card-declared 1; the free-text one 1.
- R2 (220 blocks): about 170 are `cross-issue analysis (XLINK-NN.md)` (XLINK-21 21, XLINK-20 21, XLINK-08 15, XLINK-02 15, XLINK-22 14, XLINK-23 12, XLINK-15 12, XLINK-19 10, XLINK-06 9, XLINK-05 9, XLINK-18 7, XLINK-17 6, XLINK-07 6, XLINK-13 5, XLINK-12 5, XLINK-03 5, XLINK-04 4, XLINK-16 3, XLINK-09 3, XLINK-24 2, XLINK-10 2, XLINK-14 1, XLINK-01 1); card-declared+card-declared 12; card-declared 7; agent-added 6; shared-title-words 2; body-link 2; others 3. `pairs.tsv` R2 labels the xlink ones `cross-issue` (189 rows).

### 5.3 Report block shape (R1 `OVERLAP-REPORT-1.md`)

File header: title, run line (spec sections 3.6 and 5 step 3, snapshot time, master SHA), and: "Pairs below came from three sources ... The cross-compare agent reads both issue bodies of every pair and fills the verdict. A proposed close is only a proposal for the owner."

```
## Pair #A and #B
- **Pair source:** ...
- **Titles:** #A <title> | #B <title>
- **Verdict:** <one word>
- **Shared scope:** one line, or none
- **Survivor:** #N | both | n/a
- **Proposed action:** <one word>
- **Evidence:** quoted phrases from each issue (and any PR that settles it)
```
A is the smaller number. A closed issue shows "(title not in the stub: ..., CLOSED, read with a read-only gh issue view; no input file exists because it is closed)" (R1 pair #289/#687).

### 5.4 Vocabularies

- Verdict (5): `duplicate` (same problem, one issue would do), `overlaps` (part of the scope is the same), `supersedes` (A makes B unnecessary), `superseded-by` (B makes A unnecessary), `related` (no overlap; only same area). Source `prompts/overlap-1.md` step 2.
- Proposed action (4): `close-as-duplicate` (must name the survivor), `merge-scope`, `link-only`, `no-action`.
- Survivor: `#N`, `both`, `n/a`.
- Counts (merged reports): R1 verdicts overlaps 66, related 29, supersedes 2, superseded-by 1, duplicate 1; actions link-only 79, merge-scope 15, no-action 3, close-as-duplicate 2. R2 verdicts overlaps 211, related 8, duplicate 1; actions link-only 189, merge-scope 21, no-action 9, close-as-duplicate 1. (R2 has so many "overlaps" because each xlink pair was recorded as `add-overlap ... link-only` and the merged report was written by `apply-xlink.sh`.)
- Rule in the prompt: "A topic being the same area is not an overlap. Say `related` unless the scope itself is shared." Unsure: `related` with `UNVERIFIED:` plus the check.
- The scan agent has a hand-given cross-check list (R1/R2 `overlap-4.md`): issues 770-777 and 781 (filed by one person the same day) against sub-issues 782-823 (split out of 716 and 717 by another person's login).
- The merge-scope and close-as-duplicate pairs are the ones the work-map QA checks "on both stories and in the overview list" (qa-workmap check 3) and the "Settle with" line names the other owner.

## 6. Snapshots, inputs, batches

### 6.1 inputs/ (R1 139 files, R2 294)

One file per issue, `inputs/<key>.md` (R2 keys include offsets, for example `10546.md` for Coder issue 546). Written by a script from the raw GitHub pull. Shape (R2 `1000.md`, `10546.md`, R1 `339.md`):
- `# Issue <key>: <title>`
- bullets: Link; Type; Labels; Assignees; Author; Created and Updated (ISO); Milestone
- `## Body` (full issue body; R2 issues made by `/sc:issue --create` carry `[HUMAN]` and `[AGENT]` sections with VERIFIED, INFERRED and UNVERIFIED tags)
- the latest backlog review comment in full and other comments cut at 2000 characters (prompt `card-batch-01.md` line 9)
Purpose: the worker's only source for the issue text, so a worker never needs the network for it. Refreshed ("regenerated from the second snapshot", recheck prompt) when snapshots change. R2 has more input files than cards (294 vs 214 in batches), probably because inputs of closed or later-excluded issues are kept (UNVERIFIED).

### 6.2 batches/ (R1 11 files, R2 30)

`batches/batch-NN.md` is the manifest of a card worker. Shape: `# Batch NN manifest`; `Snapshot <ISO>. Master <sha>.`; a table `| Issue | Starting group | Title |`. R1 batch-01 holds 14 issues of group "Orchestrator and coordinator (the issue 655 family)"; R2 batch-23 holds 9 issues of group "Added at refresh (opened after the first snapshot)". The batch is a chunk of about 14 issues drawn from the starting groups (`groups.tsv`, R1 98 rows: `<issue> <group number> <group name>`). Later batches (R2 12-30) hold only issues added at a refresh, so the planner reuses the same card-batch prompt per refresh.

### 6.3 Other top-level shape files

- R1 `known.txt` (830 lines: integers 1 to 830) is the list of valid issue numbers used by the card checker (see 3.4). R2 also has a top-level `known.txt` (not read; a copy is in `snapshots/iter3-carryover-4dec/`).
- R1 `groups.tsv` (98 rows): issue, group number, group name. R1 `parents.tsv` (44 rows): sub-issue, parent (for example `590 534`, `489 488`); used by merge and overlap-scan prompts.
- R1 `PULL-TIME.txt`: one ISO time, `2026-11-25T14:46:03Z` (time of the last pull, so later QA can say "changed after the pull"). R2: `2026-12-06T16:25:02Z`.
- R1 `project-ids.json`: object with `iter` (array of 3 iterations, each with `id`, `title`, `startDate`) and `project` (project id string): the GitHub project and the Iteration field values needed for board writes. Values not reproduced.

### 6.4 snapshots/ (R1 118 files in 4 dirs plus loose files; R2 975 files in 21 dirs plus loose files)

Kinds (the rule: before any rebuild or owner ruling that rewrites plan files, copy the changed files):
1. Raw data pulls: R1 `open-issues-1618CT-24Nov.json`, `board-items-...json`, `field-values-...json`; R2 nine `open-issues-raw-<timestamp>.json` (27 Nov 15:44, 15:45, 15:46; 28 Nov 13:41, 14:17; 1 Dec 21:43; 6 Dec 16:25; one before the 2 Dec William move), `PULL-TIME-first.txt`, `key-map-first.tsv`, `fields-first.tsv`, `xpairs-first.tsv`, `first-xlink-adjustments.tsv`. Purpose: freeze the issue state a run's numbers rest on, and compare later pulls.
2. "before-<change>" directories holding the plan files (cards, overlap, plan, xlink, work-map) as they were before an owner ruling or rebuild, so any change can be diffed or rolled back. R2 list with file counts: before-corrections 6; before-iteration3-move 8; before-lane-fixes-2dec 8; before-leandro-removal-6dec 2 (`assignees.txt`, `assignees-other-repos.txt`: GitHub assignees before they were removed); before-ongoing-2dec 59; before-ops-to-ryan-1dec 61; before-orca-cluster-to-clay-30nov 81; before-refresh 36; before-refresh-1dec 61; before-refresh2 7; before-refresh2-1dec 148; before-refresh-6dec 312; before-william-fix-30nov 15; before-william-to-iteration3-30nov 12; before-xlink 16, before-xlink-930 7, before-xlink-new 6; iter3-carryover-4dec 99 (plan, `open-issues-raw.json`, live board read `board-live.jsonl`, live states `live-state.json`, XLINK copies); refresh-6dec 9; refresh-1dec-attempt 3 (a refresh attempt that was abandoned, plan restored from `before-refresh-1dec`; PROCESS.md line 70); qa-stopped 1 (`QA-WORKMAP-stopped-run.md`, output of a QA run that was stopped).
3. Manifests: `manifest-before-refresh*.tsv` (first, 1 Dec, current) so a refresh can compute "new since last".
4. Copies of the previous QA report (`QA-WORKMAP-previous.md`) so a round can see what the earlier round said.
5. R1 only: 12 `recommendation-before-rebuild-<hhmmss>.md` (successive rebuilds of `RECOMMENDATION.md` on 25 Nov between about 09:20 and 10:55), `PROTOCOL-before-row-sort.md`, `EPIC-FILE-TEMPLATE.before-r3fix.md`, `row-notes.before-round3.tsv`, `work-map.sh.before-round3`, `work-map-before-round3-fixes/` (12 files), `neg-test-epic-files/` (63 files: a negative test where the epic-file generator was run on a deliberately broken input to show the checker catches it; purpose inferred from the name, contents not read, UNVERIFIED).
6. Dates tie to PROCESS.md entries (lines 62-85): for example "Snapshot `snapshots/before-orca-cluster-to-clay-30nov/`. Cluster of 14, found from the plan's features and live searches" (line 68); "that attempt's pull is kept in `snapshots/refresh-1dec-attempt/` and the plan was restored from `snapshots/before-refresh-1dec/`" (line 70); "Snapshot `snapshots/before-lane-fixes-2dec/`" (line 76).
Sizes: R2 `before-refresh-6dec` is 17 MB (312 files); `iter3-carryover-4dec` 11 MB; `before-refresh2-1dec` 10 MB. The run folder grows by tens of megabytes per refresh.

### 6.5 comments/ (R2 only, 5 files)

Draft text of GitHub comments to post on issues, written to disk first so the text is reviewable: `comment-898-20261130.md` and `comment-899-20261130.md` (source findings from the planning review: `/sc:reflect` `ID_REGEX` only matches `R-n`, `REQ-n`, `SPEC-n`, `T-n`; `SKILL.md` line 284 sets `coverage_degraded: parsed-sparse` which forces Tier 2 unless `--tier 1` or `--depth quick` is pinned; a recorded case: the plan review for issue 915 ended in Tier 2, density 0.5306), and three owner answers on issue 923 (`comment-923-d1`, `d2`, `d3` of 30 Nov: D1-a framework only; D2-c where it lives decided after evaluation; D3-c scripts first, Jev only if it beats the baseline). PROCESS.md line 64 says the owner directed the evidence comments be posted without asking: posted on #898 (issuecomment-7292123538) and #899 (issuecomment-7292124031). Pattern: owner answers given "in chat to the supervising session" are written down on the issue so the issue agent can read them (the `start-923` brief quotes them).

## 7. Loose status documents of R2 (top level of the run folder)

Sizes: ORCA-UPSTREAM-CHECKLIST.md 163 KB; 546-approval-brief.md 29 KB; FINDINGS-354-20261129.md 25 KB; iteration-3-status-20261202.md and -20261203.md 23 KB each; ORCA-UPSTREAM-CLUSTER.md 16 KB; handoff-pr-body.md 3.3 KB; waiting-on-ryan-20261203.md 3 KB; handoff-fix-pr-body.md 2.8 KB; apply-log-orca-cluster.md 2.7 KB.

### 7.1 ORCA-UPSTREAM-CLUSTER.md (cluster page)

Decision recorded: owner ruling Mon 30 Nov 2026: all the Orca catch-up and upstream-monitor work is the owner's. Assigned to him on GitHub, set to Iteration 4 "for now"; the other person who could take it answered "Go ahead and grab them" in team chat.
Layout (9 numbered sections): 1 the 14 issues (table: issue, what it is, size and priority, where it stands on 30 Nov); 2 order of work and what runs in parallel (can start now / critical path / waits for port / held by something outside the issues); 3 what blocks what (table: Story, Needs, Kind hard or partial, What waits; marks lines "(new)" added in `xlink/XLINK-12.md`; also "Outside the issues": GitHub App only an org owner can create, a bump token failing at "Check the bump token", a credential for opening PRs in IronOrca); 4 files these issues share and who else edits them; 5 related issues referenced but not moved; 6 open decisions with a recommendation each (7 items, "Nothing here has been decided or filed by this plan"); 7 corrections found while reading (a body of Coder 546 said Agent sleep release not done though PR 547 had merged; corrected on GitHub 30 Nov 6:11 PM); 8 what was changed on 30 November (GitHub writes, plan files edited, snapshot to undo from); 9 not verified (4 items, including "no independent reviewer read this page").
Pattern: a "cluster page" for one coherent family of issues that cut across repositories and owners; written once the owner takes the family; same shape as the planning outputs but hand-written (xlink-12 has the hand-written pair blocks).

### 7.2 apply-log-orca-cluster.md (write log)

Header: `# Apply log, <what>, <ISO time>`. Per issue three lines: `<Repo>#<n>: added to the board`, `iteration 'none' -> 'Iteration 4' written`, `assigned to clayphi` (or `already assigned to clayphi`); then one `READBACK <Repo>#<n>: assignees=... iteration=...` line per issue. 14 issues (13 added to the board, IronClaude 553 already was), 14 READBACK lines, no failure line. Same convention as `apply-log.md` (44 KB; the William-six apply there had 3 `assignment FAILED` lines for repos where the person has no write access).

### 7.3 ORCA-UPSTREAM-CHECKLIST.md (living tracker, 742 lines, 72 `##` headings)

Head (80 lines read) and headings only. Started "Monday 30 Nov 2026, about 6:30 PM Central, when Clay took the whole cluster". Rules at top: every issue goes through `/sc:issue --claim <N> --pipeline worktree` (claim checks issue vs today's code, writes summary and next steps, posts two comments, makes the Orca worktree `issue-<N>` and starts one agent that plans and waits for a typed go); "No issue is closed, merged or pushed by me. Pull requests go through `/sc:pr-submit --monitor 3` and wait for Clay"; where the claim cannot start an issue (open "blocked by" link or a person outside must act) the issue waits in the checklist with the reason.
Section kinds in order: `Waiting on something outside the claim` (table), `Claims` (table: issue, worktree, agent starts with), `Work order: the Iteration 4 plan's lanes (source of truth)` (the page notes that its own earlier "waves" departed from the map and were replaced), then time-stamped `## Status (<date>, <time> Central)` entries, repeated, each a table `Issue | State`; "supersedes the table above" is used when a status replaces another; `Status ...: Clay's answers to the 4:15 PM update` records owner replies; `Status ...: orchestrator orders after Clay's "get it done"`; `Recheck`, `Recovery and restart (7 Dec, midday Central)`, `Runner repair result`; from 7 Dec on, one `##` heading per event (worker progress checks: "Flaky-test guard, Task N accepted", "Zellij 0.46.1 update (PR 571), review round N", "Owner answers, second round (8 December, 10:45 AM Central)", "Proof-workflow PR 586 published"). Last heading in the grep: `Owner answers, 2:21 PM Central (8 December)` at line 676; the last entries (lines 676-742, headings not shown by the grep above because they are bullets) name files dated 9 Dec (`queue-20261209.md`, `TASK-WF-designSpec-20261209-235656`) and the file ends with `<!-- end -->`; file mtime is 10 Dec 00:08, so it was still being appended today.
Real status samples: "Coder 546 approval: Approved by Clay 2 Dec about 12:35 PM Central with changes (no hour gate; Job A local end-to-end test before merge ...)"; "Workspace restart: 2 Dec about 1:00 PM Central: every issue agent died (no live terminals). Relaunched 3:45 PM Central, fresh sessions that resume from disk (script `/tmp/claims/relaunch.sh`...)"; "Deviation on record: on 1 Dec the 11 planning agents were launched together. Implementation follows the lane order."; a 2 Dec rule "every issue here goes through `/sc:brainstorm` then `/sc:design` before any plan or build" after several agents had skipped them and were "sent back through brainstorm, design, compare and revise". A late bullet (6:00 PM entry, date not shown in the lines read) records the owner saying that new problems kept appearing after brainstorm and design and that the coordinator should slow down, with the coordinator naming its own root causes (text not reproduced beyond this).
Pattern: the coordinator's long-running tracker for one cluster, one table per status, owner answers recorded next to the question, never rewritten, only appended, with "supersedes" markers.

### 7.4 waiting-on-ryan-20261203.md (blocked on a person)

Header: `# Waiting on Ryan: status as of 3 Dec 2026, about 9:40 AM Central`; note: "I checked the comments on GitHub; I did not check ClickUp or direct messages." Table columns: Item (linked) | What it is | What is needed from Ryan | Last word. 8 rows: a PR awaiting acknowledgement of the owner's answers to four questions; a gateway key not set (asked 27 Nov, no reply); a skill on hold at his request; a shared-login approval question (asked 24 Nov, he replied with a link to a findings file, "not a decision"); issue-watcher questions; a coder live-check; a spec with a plan upgrade of about $52 a month (asked 11 Nov); a spec feedback request (his last comment 29 Oct). Closing section `## Not confirmed`: "The GitHub app: I found no item with that name"; "Ryan assigns himself to issues: I found no such item". Internal inconsistency observed: the last bullet says the only ask for him to act on other repos is "issue 837 above" but the table has no row for 837.
Pattern: "blocked on a person" report: one row per item, the exact ask, the last word and who spoke last, plus an explicit list of what could not be matched.

### 7.5 546-approval-brief.md (approval brief)

Header: one-paragraph issue summary, date prepared (2 Dec 2026), the plan it is based on (path), the design and requirements paths with the short names used in citations ("plan", "spec"); "read only".
Sections: 1 What approving means (what the agent may then start: `/sc:implement` on a 38-task, 10-phase plan; which steps stop for a person; a table "What each part delivers" with phase, plain description, tasks, hours; "Runs by itself versus needs a person"; "What ships switched off"; repositories changed; "What it never does"); 2 Decisions for the owner (15 numbered decisions, each with What it is / Facts / Yes: / No: / My recommendation; "one 'approve as recommended' covers the lot"); 3 Settled without asking (table: Item, Settled as, Reason; plus owner actions and who can do them); 4 Things wrong in the plan to know before approving (8 numbered items, each with a one-line fix instruction to the agent when approved, "None of these blocks approval"); 5 Corrections after the owner's review (2 Dec about 12:50 PM: approved the recommendations but not the hour figure; table Item | Was | Checked fact | Now, 7 rows; the revision list "was sent to the 546 agent on 2 Dec at about 12:48 PM").
Real details: 163 story hours (not a gate after owner review); "UNVERIFIED where 154 came from"; runner pool changed from "ask Ryan" to GitHub-hosted runners after a public-repo check; "Re-opened as a decision" for the GitHub App's Workflows write permission.
Pattern: approval brief = what yes does, per-decision Yes/No/recommendation lines, what was settled without asking, defects found in the plan before approval, and a section recording the owner's review corrections after reading. It follows the output style's decision rules (questions with answer lines).

### 7.6 FINDINGS-354-20261129.md (investigation findings)

Output of an investigate-first story (`lead-e2b-kickoff.md`: "#354 ... Investigate first and report; do not run the runbook, delegate anything or close the issue"). Written by an issue agent in `.dev/issues/354/findings.md` and copied here.
Layout: header (date, issue, assignees, route "investigation only", evidence legend c<ID> = issue comment id); 1 Verdict ("Still needed, but only two small parts"; already done by / no longer applies / still needed); 2 Who made the issue and why (author is the shared login so the person is UNVERIFIED; PR 353; two facts in the issue text that no longer hold, including a breakdown file that "was never committed"); 3 timeline table (Date, What happened, Evidence); 4 the 18 changes R1 to R18 table (R, Change, Runbook row, Status in a fixed vocabulary DONE / PARTLY / DROPPED / MOOT / HELD / NOT RUN, Evidence); 5 the 35 known defects accounted for; 6 the five "Done when" conditions with state; 7 open questions with recorded answers ("Per your standing rule, none of these stopped the work"; Q2 and Q5 record conflicts between the owner's own dated comments and the story's Decided block, with a recommendation that differs from the story's); 8 a draft closing summary for the owner to post (nothing posted); 9 limits (what was not checked; "four comments no longer load from GitHub (404) ... read from a committed snapshot"; "No measurement, guide step, test or runbook command was run").
Pattern: "findings for the owner": verdict first, evidence legend, fixed status vocabulary, open questions answered by the standing rule "open questions never gate work; record the recommended answer", draft text ready to post, honest limits.

### 7.7 iteration-3-status-20261202.md and -20261203.md (status of carry-over)

The two files are byte-identical (`cmp` reports same, 23,259 bytes each, both mtime 3 Dec 15:12), so there is no diff. Both headers say "Checked 3 Dec 2026, about 9:15 AM Central" and the file names say 2 Dec and 3 Dec: the 20261202 name is wrong or a copy (UNVERIFIED which was copied from which).
Header: `# Iteration 3 (23 Nov to 7 Dec 2026): 78 issues, 24 open, 54 closed.` "How to read": PR = pull requests whose title or branch names the issue, or that GitHub links to; Ongoing work = a live agent terminal, an open PR, or a recent comment or PR change; "Issue edits by automation do not count."
Body: one section per assignee group (IB-Lea 8 open/0 closed; ironbelly 30 = 7 open/23 closed; clayphi 26 = 3 open/23 closed; unassigned 4; ironbelly + clayphi 4; swill-ib 5; clayphi + IB-Lea + swill-ib 1) with a table `Issue | What it is | Epic (parent) | State | PR | Ongoing work?`. "Ongoing work?" values: `**Yes:** open PR #953, updated 3 Dec. Board: In progress.`; `Recent: last activity 3 Dec. Board: Spec.`; `**No sign:** last activity 26 Nov.`; `Worktree on disk, no agent.`; closed rows say `closed 30 Nov`. Then `## Epics (parent issues)` (parent: children) and `## Notes` ("Only 13 of the 78 issues have a parent issue on GitHub"; "One-liners are the issue titles; the issue bodies were not read"; "Not checked: whether a recent comment came from a person or an automated watcher post").
Pattern: carry-over status = for the iteration that is ending, every issue with state, PR, and a liveness verdict (live terminal, open PR, recent change, or "No sign") so the owner can decide what carries to the next iteration. This is the input to the 4 Dec "carry over every open Iteration 3 issue into Iteration 4" step (`qa-carryover-4dec.md` item 1: "The producer read 24 such issues live").

### 7.8 handoff-pr-body.md and handoff-fix-pr-body.md

Both are filled copies of the repository's pull request template (headings Summary, Changes, Related Issues, Skill command or agent changes, Checklist with Git Workflow / Code Quality / Security / Documentation, Testing Methods, Screenshots, Notes) and end with the attribution line.
- `handoff-pr-body.md`: publishes the reviewed Iteration 4 handoff package for 7-20 December: 129 stories owned by Ryan 45, Clay 60, William 24; one epic handoff per owner, feature indexes, one self-contained file per story; `RYAN-BOARD-ACTIONS.md` names 12 restricted-repository items the publishing account could not update. Testing: "all 20 work-map checks pass; independent final review PASS ... 129 live selected issues are open; ... 146 relative README/feature links resolve". Notes: "117 writable issues verified, 59 iteration updates (including 19 carryovers), 62 assignee additions, eight board-item additions, six obsolete-assignee swaps. Twelve IronOps/InfraDocs/Ironeye issues were deliberately skipped" (these match `apply-iteration4-7dec.txt` and `reassign-iteration4-7dec.txt`: 19 carry-overs, 40+19 = 59 iteration writes, 8 board additions, 6 swaps, 12 skipped). Ledger path named: IronFlow `.dev/tasks/to-do/TASK-ITERATION4-FINALIZE-20261207/`.
- `handoff-fix-pr-body.md`: a repair PR for "three verified instruction conflicts found on the merged Iteration 4 handoff publication. The prior PR was merged ... before its review comments were fixed; no repair is pushed to that merged head." Changes: partial prerequisite checks only for their dependent scope; bind the story's explicit owner route so generated claim suggestions cannot omit brainstorm and design; remove the simple-bug no-plan exception; regenerate shared text without changing the 129 issues or owners; apply the owner's 7 Dec revision "read handoffs and start the owner session from production `master` after Clay's release promotion, not by pulling `integration`". Testing: planning-source checker `scripts/check-handoff-regressions.py` "failed on the old committed instructions, and the regenerated package passes" (negative witness). References "PR 1221" as the first publication and "four review comments".
Pattern: the handoff package is published to the IronClaude repo as documentation by PR; a first PR can be merged before review comments are handled (by the owner), and a follow-up repair PR is then needed; generator fixes are made at the source (the generator) with a regression checker that must fail on the old output.

## 8. Briefs (R2 `briefs/`, 4 files)

`briefs/` holds: `pragmatic-open-asks.md` (4.4 KB), `post-release-master-51f0c9a1.md` (3.4 KB), `iteration-planning-skill.md` (5.3 KB, the brief being executed now; not read), and `iteration-planning-sources.md` (7.2 KB, "Full source list for the iteration-planning skill review", added 9 Dec; only its first lines were read: it replaces the "What to review first" table and says to review every source). The task statement said 3 briefs; there are 4.

### 8.1 pragmatic-open-asks.md

Written 3 Dec 2026 by the owner's coordinator session; "Clay approved this change in chat". Asks an agent (IronClaude, branch `clayphi/pragmatic-open-asks` from `origin/integration`) to add an "open questions" rule to the shipped Pragmatic output style (`src/superclaude/output-styles/pragmatic.md`; never edit the installed copy).
Goal: every top-level session and the coordinator ends every reply with every question still waiting on the user, in full, and keeps that list on disk so it survives a crash or context summary.
Ten required behaviours: (1) every reply ends with the open-questions block after the DONE / NEXT table, including one-line replies and sweeps, not counted in length limits; (2) each question complete on its own (plain name first, number after; background; options; recommendation; one line per answer "Yes: ... / No: ..."); (3) never point elsewhere ("see my earlier message"); (4) on disk in `.dev/open-asks.md`, written when asked, read before every reply, removed only when answered or handed over; decide and state whether it is committed (recommendation: never committed); (5) only own work; (6) ask in plain chat, not a question tool; (7) fits the existing "ask exactly one new question" rule; (8) sweep exception: the sweep chat-summary reply must also carry the block; (9) subagents never keep the file, they return questions to the parent; (10) update the response templates (with a "None" form or state it is left out when empty).
Why: "The user reads only the current reply and never scrolls up. On 2 Dec 2026 eighteen questions asked once in a long reply were never seen; on 3 Dec he was asked twice about items named only by number."
How to work: follow the repo routing (more than 5 edits or one source file plus its test means `/sc:workflow` then `/sc:implement`); run tests that pin the style and `make verify-sync`; `/sc:pr-submit --monitor 3` into `integration`; fix High, P1 and security findings, answer and resolve the rest; never merge, never force-push; write `.dev/issues/pragmatic-open-asks/result.md`.
Relevance to the skill: this is a rule about how sessions keep open questions; it explains the "Open questions: recorded answers" sections and why the iteration-planning outputs must state every pending owner decision with answer lines. It was a side product of the planning supervision (supervision.log line 20169: "started agent in worktree pragmatic-open-asks ... added to supervisor watch").

### 8.2 post-release-master-51f0c9a1.md

Written 8 Dec 2026 by "the IronFlow main session, on Clay's explicit instruction"; unrelated to planning itself, but it is the same brief format. Asks an agent to run `/sc:post-release` untagged for IronClaude `master` anchor commit `51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998` and publish one PR into `integration`: user docs, technical docs, install and deploy path proven by a real end-to-end install (throwaway temp directory and temporary `HOME`; never the real `~/.claude`), user-facing and operator-facing human test guides.
Sections: Goal; "Decisions already made by Clay (do not ask again)" (pre-tag run confirmed; anchor commit; version label `master-51f0c9a1` with command `/sc:post-release master-51f0c9a1 --output docs/testing/master-51f0c9a1/`; previous tag `v6.1.0`, "no prior post-release manifest ... expect ground-up mode"); Where to work (worktree from `origin/integration`); Finish (commit with conventional message, stage only created or changed files plus `.dev/tasks`, never `.claude/`, push, `/sc:pr-submit --monitor 3 --base integration`, stay with PR, write `.dev/issues/post-release-master-51f0c9a1/result.md`); Never (merge, push to base branches, create or move tags, change workspace, Coder or settings files; fabricate coverage: "a documented gap or a failing install is a correct outcome").
Brief shape (both briefs): Goal, decisions already made, where to work, how to work or finish, never-list, result file path. Compare R2 `start-*.md` prompts in section 1.4: same skeleton plus a "Coordination" paragraph.

## 9. COVERAGE

### Read in full
- Prompts, R1 (14 of 30): `card-batch-01`, `overlap-1`, `overlap-4`, `merge`, `selection-A`, `decisions`, `recheck`, `adversarial`, `build-848`, `qa-workmap`, `qa-selection`, `pr-iteration-3`, `pr-iteration-3-body`; plus diffs for siblings (`selection-B`, `overlap-2`, `overlap-3`, `card-batch-02`).
- Prompts, R2 (all hand-written, 16 of 16): `start-877-promotion`, `start-898`, `start-899`, `start-915-routes`, `start-916`, `start-923`, `start-932`, `restart-721`, `restart-761-20261130`, `restart-761-20261201b`, `restart-901`, `restart-915`, `fix-closeout-plugin-sync`, `lead-e2b-kickoff`, `issue-claim-skips-planning-description`, `issue-recommend-approved-plan-description`. Also in full: R2 `card-batch-01`, `merge`, `xlink-01`, `qa-carryover-4dec`, `qa-refresh-6dec`, `pr-iteration3-addendum`.
- Logs (full): R1 `apply-run-0159.txt`, `blocked-by-apply-0203.txt`; R2 `reassign-iteration4-7dec.txt`, `check-workmap-resume-7dec.txt`, `refresh-1dec.log`, `normalize.log`, `gateway-router-settings-before-20261203.json` (read in full; its secret value is not reproduced).
- Cards: R1 `batch-01-cards.md` lines 1-75, `refresh-changes.md` first 39 lines (6 of 7 blocks), `corrections.md` first 45 lines (about 8 of 10 blocks), `late-additions.md` first 40 lines (2 of 4 issues in full); R2 `batch-09-cards.md` lines 1-50 (first card in full).
- xlink: `slices.tsv`, `slices-new.tsv`, `XLINK-12.md` (full), `XLINK-01.md` first 70 lines (6 issue blocks and 3 of 35 pair blocks).
- comments/ (5 of 5), briefs `pragmatic-open-asks.md` and `post-release-master-51f0c9a1.md`.
- Loose documents in full: `ORCA-UPSTREAM-CLUSTER.md`, `apply-log-orca-cluster.md`, `waiting-on-ryan-20261203.md`, `546-approval-brief.md`, `FINDINGS-354-20261129.md`, `iteration-3-status-20261203.md` (diffed against -20261202: byte-identical), `handoff-pr-body.md`, `handoff-fix-pr-body.md`.
- `PROCESS.md` R2 lines 43-52 (the xlink entry), because needed to explain why xlink was added.

### Sampled or partly read (read / total)
- Prompts R1: 14 read of 30 (card-batch-01 full; 02-11 only by diff or head of 11; qa-epicfiles, qa-expanded, qa-decisions, qa-selection-round1 heads of 12-14 lines each; overlap-2, -3 and selection-B by diff).
- Prompts R2: 22 read in full or by diff against R1 (16 hand-written + card-batch-01, merge, xlink-01, qa-carryover-4dec, qa-refresh-6dec, pr-iteration3-addendum) plus heads or tails of 7 more (`card-batch-07, 08, 21, 23`, `qa-carryover-4dec-round2/3`, `qa-refresh-6dec-round2`, `qa-workmap`, `overlap-1`, `overlap-4` by diff); about 29 of 81 opened in any form. Not opened: card-batch-02..06, 09..20, 22, 24..30 (only filenames and sizes; their text is assumed identical to 01 except issue list, based on diff of 01 vs 07 and 07 vs 08), xlink-02..24, `overlap-2/3`, `qa-carryover-4dec-round2/3` bodies beyond head and tail.
- Logs R2: `apply-iteration4-7dec.txt` read by head 30, tail 25 and grep counts (373 lines); `supervision.log` first 60 lines, last 40 lines, regex counts over all 20,727 lines, and all 76 annotation lines (read); heartbeats: 10 of 100 read (R1 card-batch-04, selection-A, qa-expanded, qa-expanded.start, adversarial, qa-workmap (head); R2 card-batch-01, xlink-02, xlink-23, qa-carryover-r2, merge, qa-workmap head and tail). Sizes of all 99 heartbeat files listed. Not read: the other 90 heartbeat files, `board-live-7dec.json` (4 MB; size only).
- Cards: 133 (R1) and 214 (R2) counted by grep; 2 card files opened (first card of each). `archive-closed.md` heads (R1, R2), `corrections.md` R2 (counts and reason histogram, first 14 lines), R2 `batch-21-cards.md` lines 1-32, R2 `batch-18-cards.md` (empty).
- xlink: 3 more heads (`XLINK-11`, `XLINK-21`, `XLINK-24`: 12 lines each); block counts over all 24 files; `plan/xlink-adjustments.tsv` (625 rows: counted by column), `plan/xlink-same-owner.tsv` (4 of 25 rows), `scripts/apply-xlink.sh` first 40 lines. Not read: XLINK-02 to 10, 13 to 20, 22, 23 (bodies), `overlap/xpairs.tsv` (4 rows of 555), `plan/xlink-adjustments.tsv` full.
- Overlap: `OVERLAP-REPORT-1.md` R1 (first 30 lines); merged reports counted by grep (R1 99 blocks, R2 220 blocks); `pairs.tsv` heads; R2 `OVERLAP-REPORT.md` head; `OVERLAP-REPORT-4.md` R2 in full (header only). No overlap report read in full.
- Batches: R1 `batch-01.md`, R2 `batch-23.md` (2 of 41). Inputs: R1 `339.md` head (16 lines), R2 `1000.md` head (28 lines), `10546.md` head and headings (3 of 433). Snapshots: `ls` and file counts for all dirs (975 and 118 files); contents of 6 dirs listed by file name; no snapshot file read in content.
- `ORCA-UPSTREAM-CHECKLIST.md`: 80 lines of head, all 72 `##` headings (grep), lines 94-114 and 127-136, and the last 12 lines (about 130 of 742 lines).
- Top-level R1: `known.txt` (3 of 830 lines), `groups.tsv` (4 of 98), `parents.tsv` (3 of 44), `PULL-TIME.txt` (full), `project-ids.json` (keys only via jq).
- Not read at all: `PROTOCOL-RELEASE-PLANNING.md`, `SPEC-RELEASE-PLANNING-RUN.md` beyond the grep lines cited (lines 107-128, 194, 206-207), `plan/xlink-adjustments.tsv` in full, `iteration-planning-skill.md` brief (skipped by instruction), scripts, templates, qa reports, `PROCESS.md` outside lines 43-52 and grep hits.

### UNVERIFIED items collected
- Model and tier of each hand-dispatched worktree agent (only the 12-agent `claude-gw` tiers are mentioned in the start-916 and start-932 briefs; `lead-e2b-kickoff` says "with the model tier the story file names").
- What `/tmp/cards-watch.sh` reads; what normalization `normalize.log` applied; why heartbeat `qa-workmap` (R1) has two overlapping sequences; why `OVERLAP-REPORT-2.md.orig` and `-3.md.orig` exist beyond the removal of pair #702/#723; the exact slice to refresh mapping for slices 13 to 16; whether the three posted 923 comments were posted (898 and 899 were, per PROCESS.md line 64); whether R2 overlap scan agent (report 4) found nothing or was dropped; round 2 result of the xlink review.
