71b86928880ce197c3a2bf64c6b0082a99468409
Review one task for spec compliance.

Task brief: ## Task 4: Write the glossary, the coverage table, the label counts and the since-filing pull request list

Depends on: Task 3

In `## Pieces` list each canonical piece once with a one-line definition and its source, using the 34-line union list of merged spec rule IN-3 (merged spec section 7) as the required set: watcher, claim tab, standing coordinator, worker, claim store, adoption rows, handoff record, claim approval, plan approval, per-issue grant, ship gate, board fields, `Ready`, stage-claim check, route floor, claim estimate, issue prepare, `pending-list`, approver rule, closeout, terminal release, sweep wake, `launch_unknown` claim, Ruling relay, shared login, daily cap, push, pull request and merge, the `/sc:implement` run, the plan review loop, the Full Submit push rule, the Implement Status, Status moves and the blocked-by check. Print the count N of the final list. Each name appears verbatim in the Step cell of at least one row; edit a Step cell of Task 2 or Task 3 if a name is missing or the row does not name it.

In `## Label counts and coverage` print the number of rows per label, the total, and per label how many rows carry `live`, and add the coverage table that maps each line of the union list to its row ids with no empty cell (merged spec rule IN-6). Record the since-filing query of rule IN-3a: list the merged pull requests after 2026-11-24 that touch `src/superclaude/cli/issue_watch/`, `src/superclaude/cli/issue_pipeline/`, `src/superclaude/core/WORKER-CONTRACT.md` or `docs/designs/` (use `gh pr list --repo IronbellyOrg/IronClaude --state merged --search "merged:>=2026-11-24" --json number,title,mergedAt,files --limit 200` and filter by path, and say if the result reached the limit), print the query and the count, and map each pull request to a row id or to a listed "not a step" line; the pull requests #1177, #1165, #1111 and #1027 each get a row or such a line.

Covers: REQ-777001

Acceptance criteria:
- `## Pieces` lists every piece of the union list once, prints the count N, and each glossary name appears verbatim in the Step cell of at least one row (a script check over the file reports zero missing names).
- The label counts in `## Label counts and coverage` equal the counts obtained by counting the Label cells of all tables, and the per-label `live` counts are printed.
- The coverage table has an id in every line of the union list, and the since-filing query, its count and its truncation note are printed, with every listed pull request mapped to a row id or a "not a step" line.

AC ids (in source order):
- T4.AC1: `## Pieces` lists every piece of the union list once, prints the count N, and each glossary name appears verbatim in the Step cell of at least one row (a script check over the file reports zero missing names).
- T4.AC2: The label counts in `## Label counts and coverage` equal the counts obtained by counting the Label cells of all tables, and the per-label `live` counts are printed.
- T4.AC3: The coverage table has an id in every line of the union list, and the since-filing query, its count and its truncation note are printed, with every listed pull request mapped to a row id or a "not a step" line.
Global constraints: ## Constraints

- Documentation only: change no code, test, gate or behaviour. The only repository file this plan adds outside the plan package is `docs/designs/issue-watcher-chain-map.md`. Do not edit `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher-zero-setup-coder-handoff.md`, `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md`, `docs/user-guide/commands.md` or `src/superclaude/core/HOW-WE-WORK.md` (all pinned by docs tests or owned by other issues).
- The map keeps the merged R38 design and the approval gates (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, row R38 and the section "Gates that stay manual"). It never describes removing a gate R38 keeps.
- Read every cited file with `git show <stamp>:<path>` at one recorded full SHA, never a branch name. The committed map contains no `/home/` path, no `.dev/issues/` path, no sync-mirror path, no story decision number and no link to any repository other than `IronbellyOrg/IronClaude`.
- Every `gh` call names `--repo IronbellyOrg/IronClaude`. Post nothing on any issue, close nothing, file no issue, pass no Orca link flag, and never touch the public upstream parent repository.
- The rule ids (ST-, LB-, IN-, PB-, PL-, EV-, PR-, OD-, G7-, CF-) quoted in `./source.md` refer to `.dev/brainstorms/20261211-173532-watcher-coordinator-chain-map/merged-requirements.md`. Read the section a task names there before applying a rule.
- Do not stage or commit anything under `.claude/` or `.dev/issues/`.
Start sha: 71b86928880ce197c3a2bf64c6b0082a99468409
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-chain-map.md b/docs/designs/issue-watcher-chain-map.md
index 51d1c225b..81e22e561 100644
--- a/docs/designs/issue-watcher-chain-map.md
+++ b/docs/designs/issue-watcher-chain-map.md
@@ -10,14 +10,52 @@
 - **Label `manual by gap`:** a person acts, no ruling says they should, and a mechanism that would do the step is missing, unscheduled or defective.
 - **Scope:** documentation only. The map changes no behaviour, gate, code or test, and it builds no filed proposal.
 - **Baseline kept:** R38 (A) to (D) in the [requirements file](../../.dev/releases/backlog/issue-watcher-zero-setup/requirements.md) and the approval gates stay as ruled; later dated standing orders in [WORKER-CONTRACT.md](../../src/superclaude/core/WORKER-CONTRACT.md) (O5 of 2026-12-02 on merging the owner's own pull requests, O9 of 2026-12-04 on ending a finished worker's terminal) narrow part (D), and both texts are shown where they differ.
-- **Not proven:** the chain from filing to merge has not been shown to run end to end; the one full-chain run recorded observed part of it.
+- **Not shown end to end:** the chain from filing to merge has not been shown to run end to end; the one full-chain run recorded observed part of it.
 - **Sources (read, none edited):** [issue-watcher.md](issue-watcher.md), [issue-watcher-status-pipelines.md](issue-watcher-status-pipelines.md), [issue-closeout-coordinator-route.md](issue-closeout-coordinator-route.md), [issue-watcher-live-test.md](issue-watcher-live-test.md), [issue-watcher-setup.md](issue-watcher-setup.md) and [WORKER-CONTRACT.md](../../src/superclaude/core/WORKER-CONTRACT.md).
 - **Review trigger:** open (question 3 of the Open decisions). Story answer: after #773, #776, #770, #775 and #772 are built, not confirmed on the issue.
 - **Location:** this file's place under `docs/designs/` is a working assumption pending question 2 of the Open decisions.
 
 ## Pieces
 
-To be filled by the glossary task of this plan.
+The glossary lists each canonical piece once, with a one-line definition and the source that defines it. The final list holds N = 35 pieces: the 34 lines of the required union list plus one piece this map adds (`issue filing`). Each name appears verbatim in the Step cell of at least one row.
+
+| # | Piece | What it is | Source |
+|---|---|---|---|
+| 1 | watcher | The cron job `issue-watch run-all` that sweeps the project repositories and claims an eligible issue. | `src/superclaude/cli/issue_watch/dispatch.py:350` `run_sweep` |
+| 2 | claim tab | The `/sc:issue --claim` session the watcher starts for one issue; it checks the issue and writes the handoff. | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:1` `Claim mode` |
+| 3 | standing coordinator | The one coordinator per project, `COORD-<RepoName>`, that adopts claims, starts workers and reads results. | `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64` `COORD-<RepoName>` |
+| 4 | worker | The agent the coordinator starts with `worker-start` (or the launched agent) to do the stage's work. | `src/superclaude/core/WORKER-CONTRACT.md:438` `Handoff duty` |
+| 5 | claim store | The watcher's state file `dispatch.json`, one entry per claim. | `src/superclaude/cli/issue_watch/cycle.py:2208` `dispatch.json` |
+| 6 | adoption rows | Rows written by `adopt-create` that reserve one (issue, stage) before a worker may start. | `src/superclaude/cli/issue_pipeline/cli.py:117` `adopt-create` |
+| 7 | handoff record | The JSON record `handoff-create` writes per attempt at levels worktree, full and full-submit. | `src/superclaude/cli/issue_pipeline/cli.py:194` `handoff-create` |
+| 8 | claim approval | The `Approved` field set to Yes by an account the approver rule accepts. | `src/superclaude/cli/issue_watch/predicates.py:350` `approval_of` |
+| 9 | plan approval | An approval bound to the plan hash, given as the reply to the worker's own ask (WC-17). | `src/superclaude/core/WORKER-CONTRACT.md:67` `WC-17` |
+| 10 | per-issue grant | The owner's own grant row for one issue, needed before the coordinator acts on it. | `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:105` `grant row` |
+| 11 | ship gate | One boolean that lets every governed launch level start; `True` at the stamp. | `src/superclaude/cli/issue_watch/launch.py:84` `GOVERNED_LEVELS_ALLOWED` |
+| 12 | board fields | The marks the watcher reads: Status, Pipeline, `Approved`, the trigger label and the assignee. | `docs/designs/issue-watcher-status-pipelines.md:11` `Pipeline` |
+| 13 | `Ready` Status | The acting Status with no stage word; it needs a Pipeline of Worktree, Full or Full Submit. | `src/superclaude/cli/issue_watch/launch.py:81` `READY_STATUS` |
+| 14 | stage-claim check | The `steps-check` verb that checks the step list of a `--stage` claim. | `src/superclaude/cli/issue_pipeline/cli.py:302` `steps-check` |
+| 15 | route floor | The offline check that brainstorm and design come before the build steps. | `src/superclaude/cli/issue_pipeline/cli.py:1109` `route-floor` |
+| 16 | claim estimate | The effort and complexity block the claim adds to the issue summary. | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:70` `Step 4b` |
+| 17 | issue prepare | `/sc:issue --prepare`: the four setup writes (assignee, trigger label, Status, Pipeline) after the person's yes. | `src/superclaude/skills/sc-issue-protocol/refs/prepare.md:1` `Prepare` |
+| 18 | `pending-list` | The read-only verb that lists unadopted claims and new result and stage files; it authorizes nothing. | `src/superclaude/cli/issue_pipeline/cli.py:1025` `pending-list` |
+| 19 | approver rule | Who may approve: the approvers list, plus maintain and admin holders when `approver_roles` is on. | `src/superclaude/cli/issue_watch/cycle.py:131` `approver_roles` |
+| 20 | closeout | `/sc:closeout`: settles the issue and the task after a merge, and the cleanup that follows. | `docs/designs/issue-closeout-coordinator-route.md:1` `Coordinator route after a merge` |
+| 21 | terminal release or retain | Ending a finished worker's terminal, or keeping it with a code (standing order O9). | `src/superclaude/core/WORKER-CONTRACT.md:326` `O9` |
+| 22 | sweep wake | The wake that starts the coordinator's wake order; no scheduled wake is built. | `src/superclaude/core/WORKER-CONTRACT.md:468` `Wake order` |
+| 23 | `launch_unknown` claim | A claim whose launch the cycle could not read, left in the state `launch_unknown`. | `src/superclaude/cli/issue_watch/cycle.py:1937` `launch_unknown` |
+| 24 | Ruling relay | A coordinator's relay of the person's own confirmation, with the quoted words, the exact scope and the date. | `src/superclaude/core/WORKER-CONTRACT.md:60` `A person's confirmation` |
+| 25 | shared login | The one GitHub login, `ironbelly`, under which the owner and the AI helpers act. | `src/superclaude/core/WORKER-CONTRACT.md:322` `author ironbelly` |
+| 26 | daily cap | The most claims the watcher makes in 24 hours (50). | `src/superclaude/cli/issue_watch/cycle.py:36` `DAY_CAP` |
+| 27 | push, pull request and merge | The steps from a worker's commit to a merged pull request, with who may do each. | `src/superclaude/core/WORKER-CONTRACT.md:310` `Before any push` |
+| 28 | `/sc:implement` run | The build step of a chain; it has no unattended mode, so no worker can be given it. | `docs/designs/issue-watcher-status-pipelines.md:22` `Implement` |
+| 29 | plan review loop | The stop-rule review of a plan; its command does not accept `--unattended`. | `src/superclaude/commands/spec-panel-stoprule.md:18` `does not accept` |
+| 30 | Full Submit push rule | At level full-submit the launched agent pushes only its own feature branch and opens the pull request. | `docs/designs/issue-watcher-status-pipelines.md:97` `Full Submit push rule` |
+| 31 | Implement Status | The acting Status that a watcher claim re-arms on only through an approver's move. | `docs/designs/issue-watcher-status-pipelines.md:204` `Only a move to Implement` |
+| 32 | Status moves | Changes of the Project Status by `advance`, by `complete` and by a person. | `src/superclaude/cli/issue_pipeline/cli.py:614` `advance` |
+| 33 | blocked-by check | The claim check that stops while an issue that blocks this one is open. | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:46` `Blocker check` |
+| 34 | `Ready` route | The claim of a `Ready` issue without a stage word, and the start move to In progress. | `docs/designs/issue-watcher-status-pipelines.md:249` `D3, leaving Ready` |
+| 35 | issue filing | `/sc:issue --create`: describing the work and filing the issue. | `src/superclaude/skills/sc-issue-protocol/refs/create.md:112` `gh issue create` |
 
 ## Phase 1: Filing and setup
 
@@ -107,7 +145,8 @@ The worker does the work of the stage. A person approves the plan, the coordinat
 | WRK-08 | The coordinator posts the result comment and moves the Status to In review with `complete`: **Status moves** | automatic | `complete` posts one result comment per run, keyed by the approval event id, and moves the Status to In review only on `succeeded`; a failed, blocked or partial outcome posts the comment only. It writes under the issue's grant row (APR-04). The read then write is not atomic, and the design says so. Live record, test issue 1230: `complete` printed `completed` and the Project Status read `In review` (Complete: Met). | PENDING-T5 | n/a | code: `src/superclaude/cli/issue_pipeline/cli.py:554` `complete`; design: `docs/designs/issue-watcher-status-pipelines.md:94` `not atomic`; live: `docs/designs/issue-watcher-live-test.md:163` `Complete` (Met) |
 | WRK-09 | The coordinator moves the Status one step along a stage chain with `advance`: **Status moves** | automatic | `advance` moves the Status only along `STAGE_MOVES` and writes only when the live Status equals `--from`; any other live Status returns `status_moved_by_person` and writes nothing. Before a move to Implement the coordinator posts a marker comment, and `advance` refuses to move when that post fails. | PENDING-T5 | n/a | code: `src/superclaude/cli/issue_pipeline/cli.py:614` `advance`; design: `docs/designs/issue-watcher-status-pipelines.md:199` `advance`; design: `docs/designs/issue-watcher-status-pipelines.md:204` `sc:issue:advance` |
 | WRK-10 | A person moves the Status out of In review to ask for another stage: **Status moves** | manual by design | A person's move out of In review does not start a new run. After reading `claim-status` the coordinator sends the live agent one closed instruction naming that stage's command, only when the idle-prompt probe shows an empty prompt. Only a person's move to Implement can re-arm a watcher claim. R38 keeps the Project Status as the gate. | PENDING-T5 | PENDING-T5 | ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:105` `Project Status`; design: `src/superclaude/core/WORKER-CONTRACT.md:470` `Continuation of a person's move`; design: `docs/designs/issue-watcher-status-pipelines.md:204` `Only a move to Implement` |
-| WRK-11 | A person moves the issue away from Implement and back after a failed coordinator move: **Status moves** | manual by design | If `advance` fails after its marker comment (`failed:status_move`) the marker stays, and a person's own move to Implement before the watcher next observes the source Status is refused as `implement_coordinator_move`. The design says it fails closed and the person recovers by moving the issue away and back. R38 keeps the Project Status as the gate. | PENDING-T5 | PENDING-T5 | design: `docs/designs/issue-watcher-status-pipelines.md:206` `failed move after a posted marker`; ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:105` `Project Status` |
+| WRK-11 | A person moves the issue away from Implement and back after a failed coordinator move: **Implement Status** | manual by design | If `advance` fails after its marker comment (`failed:status_move`) the marker stays, and a person's own move to Implement before the watcher next observes the source Status is refused as `implement_coordinator_move`. The design says it fails closed and the person recovers by moving the issue away and back. R38 keeps the Project Status as the gate. | PENDING-T5 | PENDING-T5 | design: `docs/designs/issue-watcher-status-pipelines.md:206` `failed move after a posted marker`; ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:105` `Project Status` |
+| WRK-12 | The coordinator moves a `Ready` issue to In progress when the agent begins its work: **`Ready` route** | automatic | The `Ready` start move is the one added pair of `STAGE_MOVES`. The design says the coordinator makes it with `advance` when the agent writes `stage.md`; without the `In progress` option on the Project the move is refused as `status_option_missing` and no option is created. A `Ready` claim at Pipeline None or empty starts nothing (CLM-05). Whether the coordinator makes this move at a wake was not read in a wake duty: not verified. | PENDING-T5 | n/a | code: `src/superclaude/cli/issue_pipeline/complete.py:96` `In progress`; code: `src/superclaude/cli/issue_pipeline/cli.py:614` `advance`; design: `docs/designs/issue-watcher-status-pipelines.md:249` `D3, leaving Ready` |
 
 Labels I am unsure of: WRK-05 and WRK-06 (the actor is a person at level none and the launched agent at other levels; the label follows the person's case). WRK-11 rests on a stated design limit, not a separate recorded ruling.
 
@@ -124,7 +163,7 @@ The finished work becomes a pull request that is reviewed and fixed, and then so
 | ID | Step or piece | Label | Today (built): mechanism and source | Filed proposal: removes / leaves | #1150 check | Evidence |
 |---|---|---|---|---|---|---|
 | MRG-01 | At level full-submit the launched agent commits, pushes its own feature branch and opens the pull request; it does not merge: **Full Submit push rule** | automatic | R38 (D) names this as its one exception: the owner's Pipeline value plus an approval in the `Approved` field is the go for that issue only. The contract says the coordinator never pushes worker commits on that basis. This is the contract and design text; no live run of a Full Submit claim is recorded in the sources read. | PENDING-T5 | n/a | ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64` `R38` (D); design: `src/superclaude/core/WORKER-CONTRACT.md:310` `At Full Submit`; design: `docs/designs/issue-watcher-status-pipelines.md:97` `Full Submit push rule` |
-| MRG-02 | The coordinator tells a worker that finished `/sc:implement` to start `/sc:pr-submit --monitor 3` after the scope check (O2), and the monitor then handles the reviews: **push, pull request and merge** | automatic | Standing order O2 of 2026-12-01. With `--monitor 3` the skill is wired to open the pull request on the fork, wait for the Augment and Codex reviews, fix confirmed findings and failing checks, push the fixes and reply to and resolve the comments it fixed. | PENDING-T5 | n/a | design: `src/superclaude/core/WORKER-CONTRACT.md:319` `O2`; design: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:3` `auto-remediation`; design: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:36` `--monitor` |
+| MRG-02 | The coordinator tells a worker that finished `/sc:implement` to start `/sc:pr-submit --monitor 3` after the scope check (O2), and the monitor then handles the reviews: **push, pull request and merge** | automatic | Standing order O2 of 2026-12-01. With `--monitor 3` the skill is wired to open the pull request on the fork, wait for the Augment and Codex reviews, fix the findings it has verified and failing checks, push the fixes and reply to and resolve the comments it fixed. | PENDING-T5 | n/a | design: `src/superclaude/core/WORKER-CONTRACT.md:319` `O2`; design: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:3` `auto-remediation`; design: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:36` `--monitor` |
 | MRG-03 | When the owner approved a pull request and a worker's launch guard blocks the commit, push or pr-submit, the coordinator commits the staged files, pushes and opens the pull request (O3): **push, pull request and merge** | manual by design | Standing order O3 of 2026-12-03. It starts only after the owner's approval of the pull request; the push is normal, never a force push, and a merge only under O5. | PENDING-T5 | PENDING-T5 | ruling: `src/superclaude/core/WORKER-CONTRACT.md:320` `O3` |
 | MRG-04 | A person gives the typed go for any other push: **push, pull request and merge** | manual by design | Before any push that would publish worker commits the person has not seen, the coordinator shows them and pushes only on the person's go. R38 (D) of 2026-11-21 asks for a person's typed go for every push and merge, and a clear yes in chat counts as that go. The Full Submit go (MRG-01) belongs to the launched agent's own run and does not extend to a coordinator push. | PENDING-T5 | PENDING-T5 | ruling: `src/superclaude/core/WORKER-CONTRACT.md:310` `Before any push`; ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64` `R38` (D) |
 | MRG-05 | The coordinator merges and closes out the owner's own pull requests once CI is green and every Medium-or-higher finding is fixed (O5): **push, pull request and merge** | manual by design | Two dated texts, both in force at the stamp, and the map does not decide whether they agree. R38 (D), 2026-11-21: the coordinator never merges or closes on its own; R38 is the baseline and later dated orders narrow it. O5, 2026-12-02: on the owner's own pull requests only (author `ironbelly`) the coordinator may merge and close out after at most 2 extra fix rounds. The contract says an order governs an older sentence. Nothing in the wake order calls for the merge, so the label is `manual by design` by LB-12; the Post-merge finish duty also says it does not merge. | PENDING-T5 | PENDING-T5 | ruling: `src/superclaude/core/WORKER-CONTRACT.md:322` `O5`; ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64` `R38` (D); design: `src/superclaude/core/WORKER-CONTRACT.md:316` `where an order`; design: `src/superclaude/core/WORKER-CONTRACT.md:459` `Post-merge finish` |
@@ -146,7 +185,7 @@ After the merge the coordinator asks the person whether to close out. Closeout s
 | CLS-01 | At each wake the coordinator checks whether the saved pull request merged and, if it did, asks the person to run closeout: **closeout** | automatic | The coordinator starts the read-only script `branch-landed.sh` once per pull request number that has no merge-asked mark. `MERGED` is the only token that leads to the question "Pull request <PR> merged. Run `/sc:closeout <PR>`?"; `CLOSED` and `NONE` are told once; `OPEN` reports nothing. Built by PR #1012 (merged 2026-12-01). | PENDING-T5 | n/a | design: `src/superclaude/core/WORKER-CONTRACT.md:461` `Merge check`; design: `docs/designs/issue-closeout-coordinator-route.md:32` `D1. Who runs closeout` |
 | CLS-02 | A person says yes in chat to starting closeout: **closeout** | manual by design | Only the person's yes in chat starts `/sc:closeout <PR>`, under that issue's grant row; with no grant row the coordinator starts nothing and tells the person. The Post-merge finish duty removes nothing and writes nothing to GitHub without that yes. | PENDING-T5 | PENDING-T5 | ruling: `src/superclaude/core/WORKER-CONTRACT.md:461` `Only the person's yes`; ruling: `src/superclaude/core/WORKER-CONTRACT.md:459` `Post-merge finish` |
 | CLS-03 | After the yes the coordinator starts `/sc:closeout` with the issue number and the Dispatch id; it settles the issue and the task and writes the note: **closeout** | automatic | The skill is wired to settle the issue (a closing note for a `done` verdict, a not-done note otherwise), audit, collect the evidence and settle the task. A not-done result goes to the Not-done result duty. Built by PRs #1012 and #1025 (both merged 2026-12-01) and #1125 (merged 2026-12-03). Issue comments carry closeout results, for example the marker `sc:closeout pr=1240 verdict=done` on #753. | PENDING-T5 | n/a | code: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:824` `cmd_issue`; design: `src/superclaude/core/WORKER-CONTRACT.md:462` `Not-done result`; issue: [#753 comment of 2026-12-08](https://github.com/IronbellyOrg/IronClaude/issues/753#issuecomment-7525790312) |
-| CLS-04 | `/sc:closeout` itself ends the finished worker's terminal when it settled the issue as done with a merged pull request and no hand-back pending (O9, case 1): **terminal release or retain** | automatic | Standing order O9 of 2026-12-04. `settle.sh terminal` is the terminal step; it reports the outcome in the `terminal` field of the result. Any other closeout result leaves the terminal as it is (case 2). Built by PR #1219 (merged 2026-12-05). No live release is recorded; the closeout design says the Orca release syntax and the live worker-list fields were not read. The `release-worker` verb is not this step: it releases a bound worker session from the launch-level guard after a plan approval. | PENDING-T5 | n/a | ruling: `src/superclaude/core/WORKER-CONTRACT.md:326` `O9`; code: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1386` `cmd_terminal`; design: `docs/designs/issue-closeout-coordinator-route.md:144` `Not verified`; code: `src/superclaude/cli/issue_pipeline/release.py:1` `launch-level guard` |
+| CLS-04 | `/sc:closeout` itself ends the finished worker's terminal when it settled the issue as done with a merged pull request and no hand-back pending (O9, case 1): **terminal release or retain** | automatic | Standing order O9 of 2026-12-04. `settle.sh terminal` is the terminal step; it reports the outcome in the `terminal` field of the result. Any other closeout result leaves the terminal as it is (case 2). Built by PR #1307 (merged 2026-12-11), whose own text says its two live checks need a real Orca Run, and by PR #1219 (merged 2026-12-05) on the coordinator side. No live release is recorded; the closeout design says the Orca release syntax and the live worker-list fields were not read. The `release-worker` verb is not this step: it releases a bound worker session from the launch-level guard after a plan approval. | PENDING-T5 | n/a | ruling: `src/superclaude/core/WORKER-CONTRACT.md:326` `O9`; code: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1386` `cmd_terminal`; design: `docs/designs/issue-closeout-coordinator-route.md:144` `Not verified`; code: `src/superclaude/cli/issue_pipeline/release.py:1` `launch-level guard` |
 | CLS-05 | At a wake the coordinator releases a terminal that closeout kept, after any hand-back round has ended or on the person's own order (O9, case 3): **terminal release or retain** | automatic | The release happens only when the closeout issue item is `closed_now` or `already_closed`, the pull request is merged and no hand-back is pending. The coordinator reads the Run's worker list, releases once per Dispatch, reads back and tells the owner one line per pull request. A Dispatch showing `released` or `already_gone` is never released again; a kept terminal carries one of six retained codes; a failed release is reported once and not retried in a loop. No live release is recorded. | PENDING-T5 | n/a | ruling: `src/superclaude/core/WORKER-CONTRACT.md:326` `O9`; design: `src/superclaude/core/WORKER-CONTRACT.md:464` `Terminal settlement`; design: `docs/designs/issue-closeout-coordinator-route.md:140` `Marks and codes` |
 | CLS-06 | A person answers the cleanup question "Archive and then delete worktree <path>?" with a yes in chat for that exact worktree: **closeout** | manual by design | After a closeout whose issue item is `closed_now` or `already_closed` the coordinator checks that the Lessons comment exists (or no reusable lesson) and that the worktree is not pinned in Orca; it never unpins. It then asks once naming both steps. Any other answer, or none, keeps the worktree and starts neither command. | PENDING-T5 | PENDING-T5 | ruling: `src/superclaude/core/WORKER-CONTRACT.md:466` `Only the person's yes`; ruling: `src/superclaude/core/WORKER-CONTRACT.md:459` `Post-merge finish`; design: `docs/designs/issue-closeout-coordinator-route.md:64` `D4. Cleanup` |
 | CLS-07 | After the yes the coordinator starts `/sc:worktrees archive <worktree>` and then `/sc:worktrees retire <worktree> --apply`: **closeout** | automatic | The coordinator goes on only when archive printed a `VERIFIED` line or `nothing to save`; any other archive result stops the run and removes nothing. It uses exactly `retire <worktree> --apply`, never `prune`, and the script's own checks decide: a keep from the script wins over the yes. | PENDING-T5 | n/a | design: `src/superclaude/core/WORKER-CONTRACT.md:466` `Cleanup`; design: `docs/designs/issue-closeout-coordinator-route.md:64` `D4. Cleanup` |
@@ -165,13 +204,120 @@ Two pieces cut across every phase and have no step of their own. A row that fits
 | ID | Step or piece | Label | Today (built): mechanism and source | Filed proposal: removes / leaves | #1150 check | Evidence |
 |---|---|---|---|---|---|---|
 | X-01 | The owner and the AI helpers act on GitHub under one login, `ironbelly`: **shared login** | manual by design | The owner's answer recorded on #773 on 2026-12-02 keeps the login tied to #722, whose answer is "accepted for now". The standing order O5 uses the author login `ironbelly` to tell the owner's own pull requests, so the login alone does not show who acted. | PENDING-T5 | PENDING-T5 | ruling: [#773 comment of 2026-12-02](https://github.com/IronbellyOrg/IronClaude/issues/773#issuecomment-7361252738); design: `src/superclaude/core/WORKER-CONTRACT.md:322` `author ironbelly` |
-| X-02 | A person confirms a Ruling, a grant row or a pass record by chat, by dashboard response or through a coordinator's relay: **Ruling relay** | manual by design | WC-3 defines three channels. The relay must quote the person's words, name the exact scope and carry the date. PR #1227 (merged 2026-12-08) put the relay text in the contract, the implement protocol and the channel test, on the owner's words of 2026-12-08. #1078, which asked for it, is still open; its accuracy check of 2026-12-12 says what is left is proof that a worker records a Ruling from a relay, and no live run of that is recorded. | PENDING-T5 | PENDING-T5 | ruling: `src/superclaude/core/WORKER-CONTRACT.md:60` `A person's confirmation`; design: `src/superclaude/core/WORKER-CONTRACT.md:64` `Recording`; code: `tests/skills/test_confirmation_channels.py:45` `RELAY_QUOTES`; issue: [#1078 comment of 2026-12-12](https://github.com/IronbellyOrg/IronClaude/issues/1078#issuecomment-7641201580) |
+| X-02 | A person confirms a Ruling, a grant row or a pass record by chat, by dashboard response or through a coordinator's relay: **Ruling relay** | manual by design | WC-3 defines three channels. The relay must quote the person's words, name the exact scope and carry the date. PR #1227 (merged 2026-12-08) and PR #1318 (merged 2026-12-12) put the relay text in the contract, the implement protocol and the channel test, on the owner's words of 2026-12-08. #1078, which asked for it, was still open when read; its accuracy check of 2026-12-12 says what is left is proof that a worker records a Ruling from a relay, and no live run of that is recorded. | PENDING-T5 | PENDING-T5 | ruling: `src/superclaude/core/WORKER-CONTRACT.md:60` `A person's confirmation`; design: `src/superclaude/core/WORKER-CONTRACT.md:64` `Recording`; code: `tests/skills/test_confirmation_channels.py:45` `RELAY_QUOTES`; issue: [#1078 comment of 2026-12-12](https://github.com/IronbellyOrg/IronClaude/issues/1078#issuecomment-7641201580) |
 
 Labels I am unsure of: none.
 
 ## Label counts and coverage
 
-To be filled by the glossary task of this plan.
+Counted from the Label cell of every row in the seven phase tables and the cross-cutting table.
+
+| Label | Rows | Rows that carry `live` |
+|---|---|---|
+| automatic | 31 | 8 |
+| manual by design | 18 | 1 |
+| manual by gap | 5 | 2 |
+| total | 54 | 11 |
+
+A `live` token means a line of a recorded live run backs the row: the full-chain run of issue 770 (test issue 1230, 2026-12-08), or, for APR-03 only, the host fact about the `approver_roles` switch. The chain from filing to merge is not shown to run end to end. The row total of 54 is above the 25 to 40 range the spec uses as a smell test, because steps with two kinds of work were split; the length guidance is reported in the pull request.
+
+**Coverage of the required piece list.**
+
+Coverage of the required list: every piece maps to at least one row (rows where the piece is the bold piece of the Step cell; for a piece named only in running text, the rows that name it).
+
+| # | Piece | Rows |
+|---|---|---|
+| 1 | watcher | CLM-01 |
+| 2 | claim tab | CLM-09 |
+| 3 | standing coordinator | HND-01 |
+| 4 | worker | HND-04, WRK-01, WRK-07 |
+| 5 | claim store | CLM-12, HND-06 |
+| 6 | adoption rows | HND-03 |
+| 7 | handoff record | HND-05 |
+| 8 | claim approval | APR-01 |
+| 9 | plan approval | WRK-02, WRK-03 |
+| 10 | per-issue grant | APR-04 |
+| 11 | ship gate | CLM-03 |
+| 12 | board fields | FIL-03, CLM-04 |
+| 13 | `Ready` Status | CLM-05 |
+| 14 | stage-claim check | CLM-06 |
+| 15 | route floor | CLM-11 |
+| 16 | claim estimate | CLM-10 |
+| 17 | issue prepare | FIL-02 |
+| 18 | `pending-list` | HND-02 |
+| 19 | approver rule | APR-02, APR-03 |
+| 20 | closeout | CLS-01, CLS-02, CLS-03, CLS-06, CLS-07 |
+| 21 | terminal release or retain | CLS-04, CLS-05, CLS-08 |
+| 22 | sweep wake | HND-01 |
+| 23 | `launch_unknown` claim | CLM-07 |
+| 24 | Ruling relay | X-02 |
+| 25 | shared login | X-01 |
+| 26 | daily cap | CLM-02 |
+| 27 | push, pull request and merge | MRG-02, MRG-03, MRG-04, MRG-05, MRG-06, MRG-07 |
+| 28 | `/sc:implement` run | WRK-04, WRK-05 |
+| 29 | plan review loop | WRK-06 |
+| 30 | Full Submit push rule | MRG-01 |
+| 31 | Implement Status | WRK-11 |
+| 32 | Status moves | WRK-08, WRK-09, WRK-10 |
+| 33 | blocked-by check | CLM-08 |
+| 34 | `Ready` route | WRK-12 |
+| 35 | issue filing | FIL-01 |
+
+**Pull requests merged since filing (IN-3a).**
+
+Query (IN-3a), read on 2026-12-13 at the stamp. The merged pull requests after 2026-11-24 that touch `src/superclaude/cli/issue_watch/`, `src/superclaude/cli/issue_pipeline/`, `src/superclaude/core/WORKER-CONTRACT.md` or `docs/designs/`:
+
+- `gh pr list --repo IronbellyOrg/IronClaude --state merged --search "merged:>=2026-11-24" --json number,title,mergedAt,files --limit 500` returned 295 pull requests (the limit of 500 was not reached; 292 were merged at or before the stamp commit). Filtering its `files` field found only 67 that touch those paths, because `gh` lists at most 100 files per pull request, sorted with `.dev/` first, and 66 of the 295 reached that cap, which hid the watcher paths of pull requests such as #1167 and #1219. That filter is therefore not used.
+- `git log --first-parent --since=2026-11-24T00:00:00Z 258b94143 -- src/superclaude/cli/issue_watch/ src/superclaude/cli/issue_pipeline/ src/superclaude/core/WORKER-CONTRACT.md docs/designs/` lists 81 commits, each one pull request (the gh result lacks #1216, which the history shows). The count is 81, not truncated.
+- Pull requests that touch only other paths (for example #850, #1181, #1236 and #1240, which change skill files or evidence records) are outside this query; the registers name them where they matter.
+
+| Row ids | Pull requests |
+|---|---|
+| FIL-01 | #852, #967, #1032, #1044 |
+| FIL-02 | #1203 |
+| FIL-03 | #1203 |
+| APR-02 | #1027, #1167, #1212, #1255 |
+| APR-03 | #1231 |
+| CLM-01 | #1092 |
+| CLM-02 | #1015 |
+| CLM-03 | #851 |
+| CLM-05 | #1066 |
+| CLM-06 | #1130 |
+| CLM-07 | #1069 |
+| CLM-10 | #1216 |
+| CLM-11 | #1107, #1199 |
+| HND-02 | #1204 |
+| HND-03 | #1121 |
+| HND-04 | #966, #1029 |
+| HND-05 | #968, #1017 |
+| HND-01 to HND-04, WRK-07, WRK-08 (live record) | #1242 |
+| WRK-03 | #938 |
+| WRK-04 | #1165 |
+| WRK-06 | #1035, #1214 |
+| WRK-09 | #944, #1177 |
+| WRK-10 | #946 |
+| WRK-11 | #944 |
+| MRG-01 | #1125, #1149, #1161 |
+| MRG-02, MRG-03, MRG-05, MRG-06 (the standing orders O1 to O9) | #1165 |
+| MRG-04 | #912 |
+| CLS-01 | #978, #987, #1012, #1127 |
+| CLS-02, CLS-06 | #1012 |
+| CLS-03 | #988, #1018, #1025, #1046, #1133, #1292, #1294 |
+| CLS-04 | #1307 |
+| CLS-05, CLS-08 | #1219 |
+| CLS-07 | #1164, #1207 |
+| X-02 | #1227, #1318 |
+
+Not a step of one issue (each pull request appears once in the lines below or in the table above):
+
+- one-time host setup, not a step of one issue: #759.
+- guard, hook and risk records: #858, #952.
+- the coordinator's own supervision, ask routing and project-scope rules: #933, #965, #1019, #1065, #1100, #1111, #1119, #1131, #1134, #1274, #1300, #1317.
+- live-test, evidence and troubleshooting records: #977, #1061, #1097, #1116, #1217, #1303.
+- read-only reports of the watcher: #1031, #1191, #1314.
+- runbook, docs refresh and the coordinator command skeleton: #1124, #1156, #1195.
+
+The four pull requests the accuracy check named each have a row: #1177 is WRK-09, #1165 is MRG-02, MRG-03, MRG-05 and MRG-06 (and WRK-04), #1027 is APR-02, and #1111 is a coordinator ask-routing rule and sits in the not-a-step line above.
 
 ## Registers: built since filing and open proposals
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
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
