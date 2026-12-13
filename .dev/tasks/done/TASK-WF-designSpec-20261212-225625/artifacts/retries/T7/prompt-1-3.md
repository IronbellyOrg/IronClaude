28a56cb0a309b978e204e8f4b958d9a83b7bdf40
Review one task for spec compliance.

Task brief: ## Task 7: Make the file pass the checks, run the existing tests and write the pull request notes

Depends on: Task 6

Run the mechanical checks of `./source.md` section 7 (checks 1 to 9) as one throwaway script in `/tmp` (not committed, not a new test; one Bash call per the repository's batching policy) against the map at the recorded stamp, fix every failure in the map, and write the script output to `./artifacts/map-checks.txt`. Run markdownlint with the repository config `.markdownlint.json` on the map before staging (the pre-commit hook rewrites files, so re-read the result after the run) and record the result in `./artifacts/map-checks.txt`. Run `uv run pytest tests/docs -q` and `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py -q`, `make lint` and `make verify-sync`; append the commands, the tested revision and the actual outcomes to `./artifacts/map-checks.txt`. A failure that already existed before the change is recorded as pre-existing and not repaired; do not edit a test or an unrelated file. Re-fetch `origin/integration` and, if it moved, rebase and rerun the citation checks, or record the stamp that was read. On the day the pull request opens, run check 14: read the state of every issue in a Filed proposal cell and of every issue cited as built with `gh issue view <n> --repo IronbellyOrg/IronClaude --json state`, read the merged state of its pull request with `gh pr view <n> --repo IronbellyOrg/IronClaude --json state,mergedAt`, and append the result to `./artifacts/map-checks.txt`.

Write `./artifacts/pr-body-notes.md` with the items the pull request body must carry: the story's Decided block word for word, the answers to questions 2 and 3 as recorded (both go in the pull request body, not on the issue), the crosswalk of the nine acceptance criteria of issue #777 with one pass condition each taken from `./source.md` section 6, the list of rows whose label the writer was unsure of, the size report (lines, rows, against the 350-line guidance and the 525-line limit), the recorded check results with their real outcomes, a sentence that the six HIGH invariant findings of the brainstorm were merged without advocate debate, and `Fixes #777`. The notes report only reviews and runs that actually happened.

Acceptance criteria:
- `./artifacts/map-checks.txt` shows checks 1 to 9 passing on the final map, check 14 read on the day the pull request opens (every issue in a Filed proposal cell OPEN, every issue cited as built with a merged pull request), markdownlint passing, and the real outcomes of the two pytest runs, `make lint` and `make verify-sync` (a pre-existing failure is named as such).
- `git diff --name-only origin/integration...HEAD`, `git diff --cached --name-only` and `git status --porcelain` list no tracked change other than `docs/designs/issue-watcher-chain-map.md` (and the plan package files under `.dev/tasks/`); `git diff origin/integration -- docs/designs/issue-watcher.md docs/designs/issue-watcher-setup.md docs/designs/issue-watcher-zero-setup-coder-handoff.md docs/designs/sc-issue-claim-pipeline-flag.md docs/designs/sc-issue-command.md docs/user-guide/commands.md src/superclaude/core/HOW-WE-WORK.md` prints nothing.
- The final map has at most 525 lines, or `./artifacts/pr-body-notes.md` names its three longest tables and says an overrun needs Clay's go before the pull request opens.
- `./artifacts/pr-body-notes.md` holds every item named above and no claim of a review or run that did not happen.

AC ids (in source order):
- T7.AC1: `./artifacts/map-checks.txt` shows checks 1 to 9 passing on the final map, check 14 read on the day the pull request opens (every issue in a Filed proposal cell OPEN, every issue cited as built with a merged pull request), markdownlint passing, and the real outcomes of the two pytest runs, `make lint` and `make verify-sync` (a pre-existing failure is named as such).
- T7.AC2: `git diff --name-only origin/integration...HEAD`, `git diff --cached --name-only` and `git status --porcelain` list no tracked change other than `docs/designs/issue-watcher-chain-map.md` (and the plan package files under `.dev/tasks/`); `git diff origin/integration -- docs/designs/issue-watcher.md docs/designs/issue-watcher-setup.md docs/designs/issue-watcher-zero-setup-coder-handoff.md docs/designs/sc-issue-claim-pipeline-flag.md docs/designs/sc-issue-command.md docs/user-guide/commands.md src/superclaude/core/HOW-WE-WORK.md` prints nothing.
- T7.AC3: The final map has at most 525 lines, or `./artifacts/pr-body-notes.md` names its three longest tables and says an overrun needs Clay's go before the pull request opens.
- T7.AC4: `./artifacts/pr-body-notes.md` holds every item named above and no claim of a review or run that did not happen.
Global constraints: ## Constraints

- Documentation only: change no code, test, gate or behaviour. The only repository file this plan adds outside the plan package is `docs/designs/issue-watcher-chain-map.md`. Do not edit `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher-zero-setup-coder-handoff.md`, `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md`, `docs/user-guide/commands.md` or `src/superclaude/core/HOW-WE-WORK.md` (all pinned by docs tests or owned by other issues).
- The map keeps the merged R38 design and the approval gates (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, row R38 and the section "Gates that stay manual"). It never describes removing a gate R38 keeps.
- Read every cited file with `git show <stamp>:<path>` at one recorded full SHA, never a branch name. The committed map contains no `/home/` path, no `.dev/issues/` path, no sync-mirror path, no story decision number and no link to any repository other than `IronbellyOrg/IronClaude`.
- Every `gh` call names `--repo IronbellyOrg/IronClaude`. Post nothing on any issue, close nothing, file no issue, pass no Orca link flag, and never touch the public upstream parent repository.
- The rule ids (ST-, LB-, IN-, PB-, PL-, EV-, PR-, OD-, G7-, CF-) quoted in `./source.md` refer to `.dev/brainstorms/20261211-173532-watcher-coordinator-chain-map/merged-requirements.md`. Read the section a task names there before applying a rule.
- Do not stage or commit anything under `.claude/` or `.dev/issues/`.
Start sha: 28a56cb0a309b978e204e8f4b958d9a83b7bdf40
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-chain-map.md b/docs/designs/issue-watcher-chain-map.md
--- a/docs/designs/issue-watcher-chain-map.md
+++ b/docs/designs/issue-watcher-chain-map.md
(compact rendering of `git diff -U0`: a changed table row is shown as its id and only its changed cells; every other changed line is shown whole)
@@ -188,1 +188,1 @@
~ row CLS-04
-   Today: Standing order O9 of 2026-12-04. `settle.sh terminal` is the terminal step; it reports the outcome in the `terminal` field of the result. Any other closeout result leaves the terminal as it is (case 2). Built by PR #1307 (merged 2026-12-11), whose own text says its two live checks need a real Orca Run, and by PR #1219 (merged 2026-12-05) on the coordinator side. No live release is recorded; the closeout design says the Orca release syntax and the live worker-list fields were not read. The `release-worker` verb is not this step: it releases a bound worker session from the launch-level guard after a plan approval.
+   Today: Standing order O9 of 2026-12-04. `settle.sh terminal` is the terminal step; it reports the outcome in the `terminal` field of the result. Any other closeout result leaves the terminal as it is (case 2). Built by PR #1307 (merged 2026-12-11) and by PR #1219 (merged 2026-12-05) on the coordinator side. At the stamp the closeout design said the Orca release syntax and the live worker-list fields were not read. After the stamp, on 2026-12-12, a live check on disposable workers (V-2) released a settled worker's terminal through `/sc:closeout` (`TERMINAL released ... state=released`) and read it back as gone from Orca's terminal list. On 2026-12-13 #1209 was closed and the archive of that test worktree then ran without a lock-file refusal; its retire waits for the seven-day idle rule. The `release-worker` verb is not this step: it releases a bound worker session from the launch-level guard after a plan approval.
-   Filed proposal: [#1209](https://github.com/IronbellyOrg/IronClaude/issues/1209) (open, 2026-12-13): the closeout side is merged (PR #1307); what remains is its two live checks; removes nothing until they are recorded, so the label does not change.
+   Filed proposal: none filed
-   Evidence: ruling: `src/superclaude/core/WORKER-CONTRACT.md:326` `O9`; code: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1386` `cmd_terminal`; design: `docs/designs/issue-closeout-coordinator-route.md:144` `Not verified`; code: `src/superclaude/cli/issue_pipeline/release.py:1` `launch-level guard`
+   Evidence: ruling: `src/superclaude/core/WORKER-CONTRACT.md:326` `O9`; code: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1386` `cmd_terminal`; design: `docs/designs/issue-closeout-coordinator-route.md:144` `Not verified`; code: `src/superclaude/cli/issue_pipeline/release.py:1` `launch-level guard`; live: [#1209 comment of 2026-12-12](https://github.com/IronbellyOrg/IronClaude/issues/1209#issuecomment-7661627738) (V-2 PASS, after the stamp); issue: [#1209 comment of 2026-12-13](https://github.com/IronbellyOrg/IronClaude/issues/1209#issuecomment-7665981076) (archive result after the close, after the stamp)
@@ -194,1 +194,1 @@
-Labels I am unsure of: CLS-05 (case 3 of O9 holds two triggers, the end of a hand-back round and the person's own order; the label follows the first, where the coordinator acts at a wake without asking) and CLS-04 (no live release is recorded, so `automatic` rests on code and the order alone).
+Labels I am unsure of: CLS-05 (case 3 of O9 holds two triggers, the end of a hand-back round and the person's own order; the label follows the first, where the coordinator acts at a wake without asking) and CLS-04 (the one live release was recorded after the stamp; the label does not change).
@@ -217,1 +217,1 @@
-| automatic | 31 | 8 |
+| automatic | 31 | 9 |
@@ -220,1 +220,1 @@
-| total | 54 | 11 |
+| total | 54 | 12 |
@@ -222,1 +222,1 @@
-A `live` token means a line of a recorded live run backs the row: the full-chain run of issue 770 (test issue 1230, 2026-12-08), or, for APR-03 only, the host fact about the `approver_roles` switch. The chain from filing to merge is not shown to run end to end. The row total of 54 is above the 25 to 40 range the spec uses as a smell test, because steps with two kinds of work were split; the length guidance is reported in the pull request.
+A `live` token means a line of a recorded live run backs the row: the full-chain run of issue 770 (test issue 1230, 2026-12-08), or, for APR-03 only, the host fact about the `approver_roles` switch, or, for CLS-04 only, the live check V-2 of #1209 recorded on 2026-12-12 after the stamp. The chain from filing to merge is not shown to run end to end. The row total of 54 is above the 25 to 40 range the spec uses as a smell test, because steps with two kinds of work were split; the length guidance is reported in the pull request.
@@ -333,1 +333,1 @@
-| [#771](https://github.com/IronbellyOrg/IronClaude/issues/771) closeout, unfinished work, cleanup, terminal release | 2026-12-05 | #1012 (2026-12-01), #1125 (2026-12-03), #1219 (2026-12-05); closeout side #1307 (2026-12-11, under #1209) | `src/superclaude/core/WORKER-CONTRACT.md:464` `Terminal settlement` | CLS-01 to CLS-08 |
+| [#771](https://github.com/IronbellyOrg/IronClaude/issues/771) closeout, unfinished work, cleanup, terminal release | 2026-12-05 | #1012 (2026-12-01), #1125 (2026-12-03), #1219 (2026-12-05); closeout side #1307 (2026-12-11, under #1209, closed 2026-12-13) | `src/superclaude/core/WORKER-CONTRACT.md:464` `Terminal settlement` | CLS-01 to CLS-08 |
@@ -358,1 +358,0 @@
-| [#1209](https://github.com/IronbellyOrg/IronClaude/issues/1209) | open, updated 2026-12-12 | `/sc:closeout` ends the finished worker's terminal; merged in PR #1307, its two live checks remain | CLS-04 |
@@ -360,1 +359,1 @@
-**State changes since the list of 2026-12-11.** #770 was closed on 2026-12-11. #1209 is new to the list: its closeout side merged on 2026-12-11 and it is open for its two live checks. #1078 stays open although its text change merged on 2026-12-08 and 2026-12-12. #1150 (open, updated 2026-12-07) is a study of mechanical checks; it holds no proposal for a row.
+**State changes since the list of 2026-12-11.** #770 was closed on 2026-12-11. #1209 was on the list while its live checks were pending: its closeout side merged on 2026-12-11, its live checks passed on 2026-12-12 and it was closed on 2026-12-13, so it has left the open list. #1078 stays open although its text change merged on 2026-12-08 and 2026-12-12. #1150 (open, updated 2026-12-07) is a study of mechanical checks; it holds no proposal for a row.
@@ -429,2 +428,2 @@
-- **No live run is recorded** for HND-05, MRG-01, MRG-07, CLS-04, CLS-05, CLS-08 and WRK-12, and one trial only for FIL-03 (a throw-away issue).
-- **The `live` rows.** The seven rows of the full-chain record map to row ids as follows: Cron tick to HND-01; Claim to CLM-01, CLM-07 and CLM-12; Listing to HND-02; Adoption to HND-03 (and the `steps-check` finding to CLM-06); Run worker to HND-04; Result to WRK-07; Complete to WRK-08. APR-03 carries `live` as a host fact only.
+- **No live run is recorded** for HND-05, MRG-01, MRG-07, CLS-05, CLS-08 and WRK-12, and one trial only for FIL-03 (a throw-away issue).
+- **The `live` rows.** The seven rows of the full-chain record map to row ids as follows: Cron tick to HND-01; Claim to CLM-01, CLM-07 and CLM-12; Listing to HND-02; Adoption to HND-03 (and the `steps-check` finding to CLM-06); Run worker to HND-04; Result to WRK-07; Complete to WRK-08. APR-03 carries `live` as a host fact only, and CLS-04 carries the check of #1209 recorded after the stamp.
@@ -435,0 +434,1 @@
+- **Facts after the stamp.** By the day this map was written `origin/integration` had moved on from `258b94143` to `b0d081c78`. Three cited files changed in between: `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/predicates.py` and `docs/designs/issue-watcher.md`. The change sets the launch account's role-approval default in `cycle.py`; this map does not state that default, and the `cycle.py` lines cited after line 135 sit one line off at the new HEAD. The live check of #1209 and its closing on 2026-12-13 (CLS-04, the register) are the later facts used. Everything else is read at the stamp.

new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-designSpec-20261212-225625/artifacts/map-checks.txt (full content, numbered)
1	map-checks for docs/designs/issue-watcher-chain-map.md
2	run at 2026-12-13T04:35:22Z
3	tested revision: HEAD b0d081c78677d3124299537cabb94aab6a4e4138 (origin/integration b0d081c78677d3124299537cabb94aab6a4e4138); citation stamp 258b94143431ae099a97ab6131aa32bd3b0b9f8f; the map file is the only file added to the index
4	
5	== cited files changed between the citation stamp and HEAD (expected: none)
6	27 cited paths compared; changed since the stamp: ['docs/designs/issue-watcher.md', 'src/superclaude/cli/issue_watch/cycle.py', 'src/superclaude/cli/issue_watch/predicates.py']
7	
8	== checks 1 to 9 (throwaway script, at the stamp)
9	stamp 258b94143431ae099a97ab6131aa32bd3b0b9f8f
10	file docs/designs/issue-watcher-chain-map.md: 441 lines, 54 rows, 212 path:line citations read at the stamp
11	check 1 (table shape): PASS
12	check 2 (banned strings): PASS
13	check 3 (wording): PASS
14	check 4 (Today cells): PASS
15	check 5 (links and citations): PASS
16	check 6 (named rows): PASS
17	check 7 (priority table): PASS
18	check 8 (headings and limits): PASS
19	check 9 (open decisions): PASS
20	checks 1-9 exit=0
21	
22	== check 10, scope
23	-- git diff --name-only origin/integration...HEAD:
24	-- git diff --cached --name-only:
25	docs/designs/issue-watcher-chain-map.md
26	-- git status --porcelain:
27	A  docs/designs/issue-watcher-chain-map.md
28	?? .dev/brainstorms/20261211-173532-watcher-coordinator-chain-map/
29	?? .dev/issues/777/
30	?? .dev/reflect/pre-designSpec-20261212225227/
31	?? .dev/tasks/archive/TASK-WF-designSpec-20261212-224813/
32	?? .dev/tasks/to-do/TASK-WF-designSpec-20261212-225625/
33	-- pinned files, bytes of git diff origin/integration (expected 0):
34	0
35	
36	== check 13, markdownlint 0.38.0 with .markdownlint.json (no --fix)
37	markdownlint exit=0
38	
39	== check 11, existing tests
40	-- uv run pytest tests/docs -q
41	tests/docs/test_watcher_docs_wording.py .......                          [ 92%]
42	tests/docs/test_watcher_runbook_unified.py ........                      [100%]
43	
44	======================== 102 passed, 1 skipped in 1.26s ========================
45	-- uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py -q
46	........................................................................ [ 96%]
47	.........................................................                [100%]
48	
49	============================= 1636 passed in 4.07s =============================
50	
51	== check 12, lint and sync
52	-- make lint
53	  Errors:   0
54	  Warnings: 5
55	  ✅ PASS — architecture policy compliant (5 warning(s))
56	Running linter...
57	uv run ruff check .
58	All checks passed!
59	make lint exit=0
60	-- make verify-sync
61	=== Installer Registration ===
62	  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
63	
64	=== Hooks Cross-Consistency ===
65	  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
66	
67	❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to src/.
68	make: *** [Makefile:178: verify-sync] Error 1
69	make verify-sync exit=2
70	
71	== check 14, proposal states on 2026-12-13
72	rows=54 proposal issues=[716, 722, 733, 734, 757, 775, 776, 900, 928, 957, 984, 985, 999, 1078] built-register PRs=[982, 1012, 1059, 1107, 1125, 1130, 1156, 1167, 1181, 1199, 1203, 1204, 1216, 1219, 1231, 1236, 1240, 1241, 1242, 1307]
73	PASS
74	check 14 (proposal cells and built register) exit=0
75	built issue #772: CLOSED
76	built issue #721: CLOSED
77	built issue #773: CLOSED
78	built issue #771: CLOSED
79	built issue #774: CLOSED
80	built issue #753: CLOSED
81	built issue #1209: CLOSED
82	
83	== line count
84	441 docs/designs/issue-watcher-chain-map.md
85	
86	== check 12, make verify-sync: pre-existing failure, not repaired (read 2026-12-13)
87	make verify-sync exit=2 on HEAD b0d081c78677d3124299537cabb94aab6a4e4138.
88	It lists 188 "MISSING in .claude/<folder>/" lines: .claude/agents/ 45, .claude/commands/ 38, .claude/hooks/ 20, .claude/skills/ 30, .claude/templates/ 53, .claude/output-styles/ 2 (counted on the earlier run at 82f6bf78b; the cause is the same at b0d081c78).
89	Cause: this worktree's gitignored .claude/ mirror was never filled by make sync-dev. The change adds one file under docs/designs/ and touches nothing under src/superclaude/ or .claude/, so it did not cause the drift. Not repaired (the task says not to touch unrelated files).
90	
91	== note on the cited files that changed after the stamp (read 2026-12-13)
92	origin/integration moved twice after the stamp: to 82f6bf78b, then to b0d081c78 (PR 1336, "launch account approves through its admin or maintain role by default", Refs #753). The branch was fast-forwarded to b0d081c78 (no commit of mine existed, so this equals a rebase).
93	Three of the 27 cited paths changed since the stamp: docs/designs/issue-watcher.md, src/superclaude/cli/issue_watch/cycle.py, src/superclaude/cli/issue_watch/predicates.py. Cited lines compared by content between the stamp and b0d081c78: cycle.py 36 and 131 and predicates.py 350 and 435 are the same; cycle.py 323, 1433, 1937, 2203 and 2208 sit one line off at the new HEAD (lines were added and removed in the diff). The map states its line numbers as read at the stamp and now says so in its "Facts after the stamp" bullet. The map does not state the launch-account default that changed.
94	Issue 1209 was closed on 2026-12-13T04:33:03Z (state reason COMPLETED); the map was changed: CLS-04 no longer carries a filed proposal, the open register lost the 1209 row, and the built register row of 771 says 1209 was closed on 2026-12-13.

new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-designSpec-20261212-225625/artifacts/pr-body-notes.md (numbered; lines 7 to 28 are the story's lines 23 to 44 of /home/coder/workspaces/iteration-4-handoff/.dev/iterations/iteration-4/stories/777.md, byte-identical, checked with diff, which printed nothing, and are not repeated here)
1	# Pull request notes for issue 777 (the watcher and coordinator chain map)
2	
3	Source for the pull request body. Written 2026-12-13 for `/sc:pr-submit`. Reports only reviews and runs that happened.
4	
5	## Decided block (story lines 23 to 44, word for word)
6	
7-28	[story lines 23-44, identical]
29	
30	## Questions 2 and 3 as recorded
31	
32	These are the story's answers, not confirmed on the issue. They go in the pull request body and nothing is posted on issue 777.
33	
34	- Question 2, where the map lives: option (a), a new file under `docs/designs/`. Reason: `docs/designs/issue-watcher.md` is pinned by `tests/docs/test_watcher_docs_wording.py` (added by PR 1156 for #774), and the setup runbook belongs to #823.
35	- Question 3, when to re-review: option (a), a re-review after the five named issues (#773, #776, #770, #775, #772) are built.
36	- Question 1, the owner of the map: recorded as answered on 2026-12-02 (Ryan).
37	
38	## Acceptance criteria crosswalk (issue 777, from the plan source section 6)
39	
40	| Criterion | What the plan must deliver | How it is checked |
41	|---|---|---|
42	| REQ-777001: one short map covering every listed piece, including pieces added since filing | The map file with the inventory above, a glossary (`## Pieces`) whose every name appears in the Step cell of at least one row, and the merged-PR query of IN-3a with its count | Check 1 and 5 of section 7 |
43	| REQ-777002: `Ready` and the stage-claim check | Rows CLM-05 and CLM-06 | Check 6 |
44	| REQ-777003: every step labelled with one of three labels | One token per row, no qualifier | Check 1 |
45	| REQ-777004: R38 and gates kept; today versus proposed; #733 limited | Header sentence, no proposal in a Today cell, no proposal that removes an R38 gate (it says "would need a new owner ruling against R38") | Check 3 and 4 |
46	| REQ-777005: each filed suggestion linked with what it removes and leaves | Proposal register and the Filed proposal cells in the PL-2 form | Check 5 |
47	| REQ-777006: #773 whole-chain review folded in | The frozen heading `## Whole-chain review asked of #773 and gap 7` with a fold-in of at most five lines | Check 8 |
48	| REQ-777007: support a choice of gaps, implement none | The proposed order table of D8, ending with a question to Clay | Check 7 |
49	| REQ-777008: gap 7 absence UNVERIFIED unless settled | D10 | Check 8 |
50	| REQ-777009: questions 2 and 3 presented, none assumed; question 1 recorded answered | D9; wording rules of OD-5 | Check 9 |
51	
52	All nine are met as written in the map file `docs/designs/issue-watcher-chain-map.md`. The pass condition of each is the middle column; the last column names the mechanical check that tests it (recorded in `map-checks.txt`).
53	
54	## Rows whose label the writer was unsure of
55	
56	- FIL-01: no tracked ruling names filing as a person's step; the label rests on the design of the create command. The other reading is `manual by gap`, but then no missing mechanism can be named.
57	- HND-06: an absence claim (`no filed issue`).
58	- WRK-05 and WRK-06: the actor is a person at level none and the launched agent at other levels; the label follows the person's case.
59	- WRK-11: rests on a stated design limit, not a separate recorded ruling.
60	- MRG-03: the order starts on the owner's approval and then the coordinator acts without a second yes.
61	- MRG-05: whether the coordinator merges at a wake without asking is not shown by any source read, so the label is `manual by design`.
62	- CLS-04: the one live release was recorded after the stamp (#1209 comment of 2026-12-12), and #1209 was closed on 2026-12-13, so the row carries no filed proposal; the label does not change.
63	- CLS-05: case 3 holds two triggers; the label follows the first, where the coordinator acts at a wake without asking.
64	
65	## Size report
66	
67	- The map has 441 lines and 54 rows. The guidance is 350 lines and the limit is 525, so the map is over the guidance and under the limit. No overrun, so no go from Clay is needed before the pull request opens.
68	- The row count is above the 25 to 40 smell test of the plan. The phase tables hold the rows: Phase 5 (12 rows, the longest by characters), Phase 3 (12 rows), Phase 7 (8 rows). By line count the glossary `## Pieces` is the longest table (37 lines).
69	
70	## Recorded check results (full output in `map-checks.txt`)
71	
72	Tested revision: HEAD `b0d081c78677d3124299537cabb94aab6a4e4138` (equals `origin/integration` when checked; the branch was fast-forwarded to it, with no commit of mine to rebase). Citations were read at stamp `258b94143431ae099a97ab6131aa32bd3b0b9f8f`. Three of the 27 cited paths changed after the stamp (`docs/designs/issue-watcher.md`, `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/predicates.py`); the map says so in its "Facts after the stamp" bullet, and `map-checks.txt` lists which cited lines moved.
73	
74	- Checks 1 to 9 (table shape, banned strings, wording, Today cells, links and citations, named rows, priority table, headings and limits, open decisions): all pass. 54 rows, 212 `path:line` citations read at the stamp.
75	- Scope: `git diff --name-only origin/integration...HEAD` is empty; the only staged file is the map; the seven pinned files show no diff against `origin/integration`.
76	- markdownlint 0.38.0 with `.markdownlint.json`, without `--fix`: exit 0. The pre-commit hook runs it with `--fix` and may rewrite the file on commit.
77	- `uv run pytest tests/docs -q`: 102 passed, 1 skipped. `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py -q`: 1636 passed.
78	- `make lint`: exit 0.
79	- `make verify-sync`: fails, exit 2. Pre-existing: 188 "MISSING in .claude/" lines for the gitignored mirror in this worktree, none from this change. Not repaired.
80	- Check 14, read 2026-12-13: every issue in a Filed proposal cell is OPEN (716, 722, 733, 734, 757, 775, 776, 900, 928, 957, 984, 985, 999, 1078); all 20 pull requests in the built register are MERGED; the built issues 772, 721, 773, 771, 774, 753 and 1209 are CLOSED. #1209 was closed on 2026-12-13 at 04:33 UTC, so the map no longer lists it as a proposal. If the pull request opens on a later day, rerun check 14.
81	
82	## Reviews that happened
83	
84	Each of the plan's Tasks 1 to 6 ends in a `complete verdict=compliant` line in `progress.md` of the plan package. This file claims no review of Task 7 or of the whole list.
85	
86	The six HIGH invariant findings of the brainstorm were merged without advocate debate.
87	
88	## Closing line
89	
90	`Fixes #777`. The map covers the nine criteria as written. Questions 2 and 3 are answered by the story, not confirmed on the issue.
91	
92	## Left out of the pull request
93	
94	The brainstorm folder `.dev/brainstorms/20261211-173532-watcher-coordinator-chain-map/` and the reflect folder `.dev/reflect/pre-designSpec-20261212225227/` stay untracked; `.dev/issues/777/` is never staged. The plan package is staged under `.dev/tasks/`.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/designs/issue-watcher-chain-map.md b/docs/designs/issue-watcher-chain-map.md
--- a/docs/designs/issue-watcher-chain-map.md
+++ b/docs/designs/issue-watcher-chain-map.md
(compact rendering of `git diff -U0`: a changed table row is shown as its id and only its changed cells; every other changed line is shown whole)
@@ -188,1 +188,1 @@
~ row CLS-04
-   Today: Standing order O9 of 2026-12-04. `settle.sh terminal` is the terminal step; it reports the outcome in the `terminal` field of the result. Any other closeout result leaves the terminal as it is (case 2). Built by PR #1307 (merged 2026-12-11) and by PR #1219 (merged 2026-12-05) on the coordinator side. At the stamp the closeout design said the Orca release syntax and the live worker-list fields were not read. After the stamp, on 2026-12-12, a live check on disposable workers (V-2) released a settled worker's terminal through `/sc:closeout` (`TERMINAL released ... state=released`) and read it back as gone from Orca's terminal list; archive and retire after the closeout were not run, because #1209 stays open. The `release-worker` verb is not this step: it releases a bound worker session from the launch-level guard after a plan approval.
+   Today: Standing order O9 of 2026-12-04. `settle.sh terminal` is the terminal step; it reports the outcome in the `terminal` field of the result. Any other closeout result leaves the terminal as it is (case 2). Built by PR #1307 (merged 2026-12-11) and by PR #1219 (merged 2026-12-05) on the coordinator side. At the stamp the closeout design said the Orca release syntax and the live worker-list fields were not read. After the stamp, on 2026-12-12, a live check on disposable workers (V-2) released a settled worker's terminal through `/sc:closeout` (`TERMINAL released ... state=released`) and read it back as gone from Orca's terminal list. On 2026-12-13 #1209 was closed and the archive of that test worktree then ran without a lock-file refusal; its retire waits for the seven-day idle rule. The `release-worker` verb is not this step: it releases a bound worker session from the launch-level guard after a plan approval.
-   Filed proposal: [#1209](https://github.com/IronbellyOrg/IronClaude/issues/1209) (open, 2026-12-13): the closeout side is merged (PR #1307) and its live check V-2 passed on 2026-12-12; what remains is the archive and retire after the closeout, which are refused while #1209 stays open; removes nothing more; leaves that step to be shown, and the label does not change.
+   Filed proposal: none filed
-   Evidence: ruling: `src/superclaude/core/WORKER-CONTRACT.md:326` `O9`; code: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1386` `cmd_terminal`; design: `docs/designs/issue-closeout-coordinator-route.md:144` `Not verified`; code: `src/superclaude/cli/issue_pipeline/release.py:1` `launch-level guard`; live: [#1209 comment of 2026-12-12](https://github.com/IronbellyOrg/IronClaude/issues/1209#issuecomment-7661627738) (V-2 PASS, after the stamp)
+   Evidence: ruling: `src/superclaude/core/WORKER-CONTRACT.md:326` `O9`; code: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1386` `cmd_terminal`; design: `docs/designs/issue-closeout-coordinator-route.md:144` `Not verified`; code: `src/superclaude/cli/issue_pipeline/release.py:1` `launch-level guard`; live: [#1209 comment of 2026-12-12](https://github.com/IronbellyOrg/IronClaude/issues/1209#issuecomment-7661627738) (V-2 PASS, after the stamp); issue: [#1209 comment of 2026-12-13](https://github.com/IronbellyOrg/IronClaude/issues/1209#issuecomment-7665981076) (archive result after the close, after the stamp)
@@ -333,1 +333,1 @@
-| [#771](https://github.com/IronbellyOrg/IronClaude/issues/771) closeout, unfinished work, cleanup, terminal release | 2026-12-05 | #1012 (2026-12-01), #1125 (2026-12-03), #1219 (2026-12-05); closeout side #1307 (2026-12-11, under #1209) | `src/superclaude/core/WORKER-CONTRACT.md:464` `Terminal settlement` | CLS-01 to CLS-08 |
+| [#771](https://github.com/IronbellyOrg/IronClaude/issues/771) closeout, unfinished work, cleanup, terminal release | 2026-12-05 | #1012 (2026-12-01), #1125 (2026-12-03), #1219 (2026-12-05); closeout side #1307 (2026-12-11, under #1209, closed 2026-12-13) | `src/superclaude/core/WORKER-CONTRACT.md:464` `Terminal settlement` | CLS-01 to CLS-08 |
@@ -358,1 +358,0 @@
-| [#1209](https://github.com/IronbellyOrg/IronClaude/issues/1209) | open, updated 2026-12-12 | `/sc:closeout` ends the finished worker's terminal; merged in PR #1307, live checks V-1 and V-2 passed on 2026-12-12, archive and retire after the closeout have not run | CLS-04 |
@@ -360,1 +359,1 @@
-**State changes since the list of 2026-12-11.** #770 was closed on 2026-12-11. #1209 is new to the list: its closeout side merged on 2026-12-11, its live checks passed on 2026-12-12, and it stays open until archive and retire have run after a closeout. #1078 stays open although its text change merged on 2026-12-08 and 2026-12-12. #1150 (open, updated 2026-12-07) is a study of mechanical checks; it holds no proposal for a row.
+**State changes since the list of 2026-12-11.** #770 was closed on 2026-12-11. #1209 was on the list while its live checks were pending: its closeout side merged on 2026-12-11, its live checks passed on 2026-12-12 and it was closed on 2026-12-13, so it has left the open list. #1078 stays open although its text change merged on 2026-12-08 and 2026-12-12. #1150 (open, updated 2026-12-07) is a study of mechanical checks; it holds no proposal for a row.
@@ -433,1 +432,1 @@
-- **The "short" figures are guidance.** The map is 442 lines and 54 rows against guidance of 350 lines and 25 to 40 rows; steps with two kinds of work were split, and the overrun is explained in the pull request, not by dropping rows.
+- **The "short" figures are guidance.** The map is 441 lines and 54 rows against guidance of 350 lines and 25 to 40 rows; steps with two kinds of work were split, and the overrun is explained in the pull request, not by dropping rows.
@@ -435,1 +434,1 @@
-- **Facts after the stamp.** By the day this map was written `origin/integration` had moved on from `258b94143`; no file the map cites changed in between, and the live check of #1209 (CLS-04, the register) is the one later fact used. Everything else is read at the stamp.
+- **Facts after the stamp.** By the day this map was written `origin/integration` had moved on from `258b94143` to `b0d081c78`. Three cited files changed in between: `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/predicates.py` and `docs/designs/issue-watcher.md`. The change sets the launch account's role-approval default in `cycle.py`; this map does not state that default, and the `cycle.py` lines cited after line 135 sit one line off at the new HEAD. The live check of #1209 and its closing on 2026-12-13 (CLS-04, the register) are the later facts used. Everything else is read at the stamp.

delta of the two artifact files (lines of their numbered renderings that differ between the tree of review 2 and now; '-' is the old line and '+' the new line; the whole current text is in the diff slot above):
-2	run at 2026-12-13T04:03:54Z
-3	tested revision: HEAD 82f6bf78bb2d03c98b0304ae32496042c4f2d18a (origin/integration 82f6bf78bb2d03c98b0304ae32496042c4f2d18a); citation stamp 258b94143431ae099a97ab6131aa32bd3b0b9f8f; the map file is the only file added to the index
+2	run at 2026-12-13T04:35:22Z
+3	tested revision: HEAD b0d081c78677d3124299537cabb94aab6a4e4138 (origin/integration b0d081c78677d3124299537cabb94aab6a4e4138); citation stamp 258b94143431ae099a97ab6131aa32bd3b0b9f8f; the map file is the only file added to the index
-6	27 cited paths compared; changed since the stamp: none
+6	27 cited paths compared; changed since the stamp: ['docs/designs/issue-watcher.md', 'src/superclaude/cli/issue_watch/cycle.py', 'src/superclaude/cli/issue_watch/predicates.py']
-10	file docs/designs/issue-watcher-chain-map.md: 442 lines, 54 rows, 212 path:line citations read at the stamp
+10	file docs/designs/issue-watcher-chain-map.md: 441 lines, 54 rows, 212 path:line citations read at the stamp
-44	======================== 102 passed, 1 skipped in 1.06s ========================
+44	======================== 102 passed, 1 skipped in 1.26s ========================
-49	============================= 1636 passed in 3.69s =============================
+49	============================= 1636 passed in 4.07s =============================
-72	rows=54 proposal issues=[716, 722, 733, 734, 757, 775, 776, 900, 928, 957, 984, 985, 999, 1078, 1209] built-register PRs=[982, 1012, 1059, 1107, 1125, 1130, 1156, 1167, 1181, 1199, 1203, 1204, 1216, 1219, 1231, 1236, 1240, 1241, 1242, 1307]
+72	rows=54 proposal issues=[716, 722, 733, 734, 757, 775, 776, 900, 928, 957, 984, 985, 999, 1078] built-register PRs=[982, 1012, 1059, 1107, 1125, 1130, 1156, 1167, 1181, 1199, 1203, 1204, 1216, 1219, 1231, 1236, 1240, 1241, 1242, 1307]
-81	
-82	== line count
-83	442 docs/designs/issue-watcher-chain-map.md
-84	
-85	== check 12, make verify-sync: pre-existing failure, not repaired (read 2026-12-13)
-86	make verify-sync exit=2 on HEAD 82f6bf78bb2d03c98b0304ae32496042c4f2d18a.
-87	It lists 188 "MISSING in .claude/<folder>/" lines: .claude/agents/ 45, .claude/commands/ 38, .claude/hooks/ 20, .claude/skills/ 30, .claude/templates/ 53, .claude/output-styles/ 2.
-88	Cause: this worktree's gitignored .claude/ mirror was never filled by make sync-dev. The change adds one file under docs/designs/ and touches nothing under src/superclaude/ or .claude/, so it did not cause the drift. Not repaired (the task says not to touch unrelated files).
+81	built issue #1209: CLOSED
+82	
+83	== line count
+84	441 docs/designs/issue-watcher-chain-map.md
+85	
+86	== check 12, make verify-sync: pre-existing failure, not repaired (read 2026-12-13)
+87	make verify-sync exit=2 on HEAD b0d081c78677d3124299537cabb94aab6a4e4138.
+88	It lists 188 "MISSING in .claude/<folder>/" lines: .claude/agents/ 45, .claude/commands/ 38, .claude/hooks/ 20, .claude/skills/ 30, .claude/templates/ 53, .claude/output-styles/ 2 (counted on the earlier run at 82f6bf78b; the cause is the same at b0d081c78).
+89	Cause: this worktree's gitignored .claude/ mirror was never filled by make sync-dev. The change adds one file under docs/designs/ and touches nothing under src/superclaude/ or .claude/, so it did not cause the drift. Not repaired (the task says not to touch unrelated files).
+90	
+91	== note on the cited files that changed after the stamp (read 2026-12-13)
+92	origin/integration moved twice after the stamp: to 82f6bf78b, then to b0d081c78 (PR 1336, "launch account approves through its admin or maintain role by default", Refs #753). The branch was fast-forwarded to b0d081c78 (no commit of mine existed, so this equals a rebase).
+93	Three of the 27 cited paths changed since the stamp: docs/designs/issue-watcher.md, src/superclaude/cli/issue_watch/cycle.py, src/superclaude/cli/issue_watch/predicates.py. Cited lines compared by content between the stamp and b0d081c78: cycle.py 36 and 131 and predicates.py 350 and 435 are the same; cycle.py 323, 1433, 1937, 2203 and 2208 sit one line off at the new HEAD (lines were added and removed in the diff). The map states its line numbers as read at the stamp and now says so in its "Facts after the stamp" bullet. The map does not state the launch-account default that changed.
+94	Issue 1209 was closed on 2026-12-13T04:33:03Z (state reason COMPLETED); the map was changed: CLS-04 no longer carries a filed proposal, the open register lost the 1209 row, and the built register row of 771 says 1209 was closed on 2026-12-13.
-62	- CLS-04: the one live release was recorded after the stamp (#1209 comment of 2026-12-12); the label does not change.
+62	- CLS-04: the one live release was recorded after the stamp (#1209 comment of 2026-12-12), and #1209 was closed on 2026-12-13, so the row carries no filed proposal; the label does not change.
-67	- The map has 442 lines and 54 rows. The guidance is 350 lines and the limit is 525, so the map is over the guidance and under the limit. No overrun, so no go from Clay is needed before the pull request opens.
+67	- The map has 441 lines and 54 rows. The guidance is 350 lines and the limit is 525, so the map is over the guidance and under the limit. No overrun, so no go from Clay is needed before the pull request opens.
-72	Tested revision: HEAD `82f6bf78bb2d03c98b0304ae32496042c4f2d18a` (equals `origin/integration` when checked). Citations were read at stamp `258b94143431ae099a97ab6131aa32bd3b0b9f8f`; none of the 27 cited paths changed between the stamp and HEAD.
+72	Tested revision: HEAD `b0d081c78677d3124299537cabb94aab6a4e4138` (equals `origin/integration` when checked; the branch was fast-forwarded to it, with no commit of mine to rebase). Citations were read at stamp `258b94143431ae099a97ab6131aa32bd3b0b9f8f`. Three of the 27 cited paths changed after the stamp (`docs/designs/issue-watcher.md`, `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/predicates.py`); the map says so in its "Facts after the stamp" bullet, and `map-checks.txt` lists which cited lines moved.
-80	- Check 14, read 2026-12-13: every issue in a Filed proposal cell is OPEN (716, 722, 733, 734, 757, 775, 776, 900, 928, 957, 984, 985, 999, 1078, 1209); all 20 pull requests in the built register are MERGED; the built issues 772, 721, 773, 771, 774 and 753 are CLOSED. If the pull request opens on a later day, rerun check 14.
+80	- Check 14, read 2026-12-13: every issue in a Filed proposal cell is OPEN (716, 722, 733, 734, 757, 775, 776, 900, 928, 957, 984, 985, 999, 1078); all 20 pull requests in the built register are MERGED; the built issues 772, 721, 773, 771, 774, 753 and 1209 are CLOSED. #1209 was closed on 2026-12-13 at 04:33 UTC, so the map no longer lists it as a proposal. If the pull request opens on a later day, rerun check 14.
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T7.AC4 at=.dev/tasks/to-do/TASK-WF-designSpec-20261212-225625/artifacts/pr-body-notes.md:84 anchor="no claim of a review or run that did not happen" chk=amiss=y,false=n,harm=n,constraint=n family=unverified-review-claim fix=Reword line 84 to say only what `progress.md` records (T1 to T6 each marked `verdict=compliant`). Drop the "passed on the first review with notes only", "three reviews" and "two reviews" counts unless a ledger or review file the orchestrator holds proves them. covers="no claim of a review or run that did not happen": Line 84 says Tasks 1 to 4 passed on the first review with notes only, Task 5 needed three reviews and Task 6 two, and points to `progress.md` for the verdicts. `progress.md:4-14` holds one `verdict=compliant` line per task and no review counts or "notes only" marks. I did not read the retries folders, so the counts may be true, but nothing I may read supports them. I am flagging it as unverifiable, not as shown false.
F2.1 ac=T7.AC1 at=docs/designs/issue-watcher-chain-map.md:188 anchor="every issue in a Filed proposal cell OPEN" chk=amiss=y,false=n,harm=n,constraint=n family=check14-stale fix=Rerun check 14 on the day the pull request opens. `#1209` was closed at 2026-12-13T04:33:03Z by `ironbelly`, with state reason COMPLETED, 30 seconds before my read. Move it out of the Filed proposal cell of CLS-04, the register at map line 358 and line 360, and update the check-14 lines in `map-checks.txt:71-80` and `pr-body-notes.md:80`. Reword "open" to "closed 2026-12-13" and say what that leaves for CLS-04. covers="every issue in a Filed proposal cell OPEN": The map says `#1209` is "open, 2026-12-13" in CLS-04 (line 188) and the register (lines 358, 360). The live state is now CLOSED. The close comment says the last item, archive and retire of the test worktree, runs after the close. Issues 716, 722, 733, 734, 757, 775, 776, 900, 928, 957, 984, 985, 999 and 1078 are still OPEN. The implementer's read at 04:03Z was correct when made. The failure comes from the state changing before the pull request opens, and the AC asks for the read on the day it opens.
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
