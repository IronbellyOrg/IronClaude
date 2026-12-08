9cf90cb9bfaf0fae3cd95f3cf57d0e9cb4d8cb9b
Review one task for spec compliance.

Task brief: (Task 1 of the plan; AC ids T1.AC1 to T1.AC3 in order of the Acceptance criteria list)
## Task 1: Add the Implement and stepwise-movement addendum to the status-pipelines design

Edit `docs/designs/issue-watcher-status-pipelines.md`. Add a section 14 "Implement and stepwise Status movement (issue 891)" and update section 1 (acting Statuses), the section 2 decision table (an Implement row), section 3 (the stage list of the launch prompt) and section 9 (end Status table) so they agree with it. Section 12 gets a table of the files Tasks 2 to 15 change. Before writing, read `src/superclaude/cli/issue_watch/record.py` (`mark_pending` line 538, `mark_claimed` line 654, `day_cap_count` line 699, `reset_entry` line 706), `src/superclaude/cli/issue_watch/cycle.py` (`_examine` line 976, `_hit` line 905, `_launch` line 1115, `_locked_body` line 734) and `src/superclaude/cli/issue_pipeline/complete.py`. Section 14 records these decisions, each with its reason:

- Previous-Status evidence. GitHub keeps no history of a Project Status value, so the watcher records, per issue, the last Status it observed and the time (`seen_status`). Implement is eligible only when the recorded value is Backlog, Ready or In review; a missing record means no trigger (`implement_source_unknown`). The watcher records every Status it reads except Implement; Implement is recorded only when the launch reaches `mark_pending` (see the next item), so a skipped or failed attempt leaves the earlier value and the retry is judged on it. An issue skipped before its Project is read (for example not yet approved) has no record, and an approval granted after the move to Implement does not trigger: the person moves the issue away and back. An issue not examined between two moves (candidates are capped at `MAX_CANDIDATES = 10`) can also miss a record; both limits are stated.
- Re-arm (B1, B2, B3, F-04). A person's move to Implement re-arms an issue whose store entry is `claimed`. `rearm` removes the entry exactly as `reset_entry` does (the old `consumed_at` moves to `consumed_log`, so the day-cap count is unchanged) and records `rearmed[n] = now`. The marker check of `_examine` (`_hit`, lines 972 and 1009) uses `max(approved_at, rearmed[n])` as its floor, so the first run's claim marker no longer counts and a marker posted after the re-arm does. When the issue leaves `_examine` (a skip or a stop) before `mark_pending`, only this issue's re-arm effects (the entry, the `rearmed` floor and the `consumed_log` entry) are undone; `next_permitted_at` and every other global field are kept (M-06), so nothing is stranded; the local variables `e` and `state` are re-read after `rearm`. All approval, assignment, label and edit checks run unchanged.
- Coordinator moves (B4). Only a move to Implement can re-arm. Before the coordinator moves a Status to Implement it posts one own-login comment that is the HTML comment `sc:issue:advance issue=<N> to=Implement at=<UTC time>` (the same form as the claim marker); the watcher refuses to re-arm when such a comment is newer than the time it last observed a Status other than Implement for that issue (`implement_coordinator_move`). The coordinator and the watcher share one `gh` login, and own-login comments do not void an approval.
- Level none. `src/superclaude/commands/implement.md` has no `--unattended` mode, so a level none claim has no worker that can run `/sc:implement`. The watcher ends an Implement at Pipeline None or empty with the closed reason `implement_level_none` before any launch; no worker-brief row is added.
- Level matrix. Levels none, worktree, full, full submit; stages research, spec, plan, implement, debug. At levels none and worktree every stage runs only its own command and the run ends In review. At levels full and full submit: research alone; spec, plan, implement; plan, implement; implement alone; debug alone. The Status moves Research, Spec, Plan, Implement as each step starts and ends In review at completion.
- Progress and completion files, all inside the worktree. At the start of every stage, including a stage a person told the agent in the session to begin, the agent deletes `.dev/issues/<N>/result.md` if it exists and writes `.dev/issues/<N>/stage.md` with the one line `stage: <research|spec|plan|implement|debug>` (F-05). The coordinator keeps, per issue, a run note with the last Status it wrote (`complete` writes In review, `advance` writes its target) and the time of that write; after a successful send it sets the run note to the observed live Status and the time, so a blocked or failed stage is not resent at the next idle wake (M-04). Right after `complete` it renames `result.md` to `result.done` and it renames `stage.md` to `stage.done` right after `advance`, as soon as the live Status equals or is later than the stage in it, and when it has acted on it (R1); it acts only on `result.md` and `stage.md` files that exist and compares no file times (M-02); it never moves a Status backward. When `stage.md` is more than one step ahead of the live Status it walks the allowed pairs in order within one wake. The `--stage` word of `complete` is the last stage of the chain the agent ran.
- Continuation file (F-01, F-02). One location: `<worktree>/.dev/issues/<N>/continue.md`, one line `continue: implement`. Writers: the worktree-level implement agent after the locator found one tasklist (a fresh launch), or the claim session for a re-armed claim whose launch step reports `already_launched` (it writes into the worktree copy that Wave 7 made). The coordinator is the only reader. It sends `/sc:implement` only when `continue.md` exists, the live Status from `claim-status` is Implement, and approval, assignment and labels still hold; when the live Status is not Implement it renames `continue.md` to `continue.done` and sends nothing (M-01). Status Implement plus the Approved field is the owner's go for the implement step of that issue only (M-01). After a successful send it renames the file to `continue.done`. It sends only when the idle-prompt probe of `WORKER-CONTRACT.md` (lines 136 to 138) shows an idle empty prompt, otherwise it tries again at the next wake. A person's move to Implement is continued only through this file.
- Evidence for a person's move out of In review. The coordinator compares the live Status (from `claim-status`) with its run note: a live Status that is neither the one it last wrote nor In review while the run note says In review is a person's move. For Research, Spec, Plan and Debug it sends the closed command of that stage; Implement goes only through `continue.md`.
- Guard at level worktree (B6). The launch guard denies `/sc:implement` to a fresh worktree-level session (`launch-level-guard.sh:807`) and releases an already bound session on a first-line `/sc:implement` prompt (`:351-354`). So at level worktree the agent stops after its claim steps and writes `continue.md`, and the coordinator, after the `claim-status` read, sends one instruction whose first line is `/sc:implement <tasklist path>`. The path must match the closed pattern `^\.dev/tasks/to-do/TASK-WF-[A-Za-z0-9-]+/TASK-WF-[A-Za-z0-9-]+\.md$` before it is sent. At levels full and full submit the guard allows the agent to run it itself (`:805`).
- Tasklist locator (B8, B9). The tasklist of issue N is the one package in the `to-do` folder of `.dev/tasks` whose `source.md` has a line starting `# Summary: #<N> ` within its first five lines (the tier fallback summary may start with a "Handled by" line), ignoring packages whose `return-contract.yaml` says `status: failed` or `review_verdict: FAIL`. Zero or several end the run `blocked`. It needs no `result.md`, so it works from Backlog, Ready, a second Implement of an unfinished plan and right after the plan step of a Full chain. A package that `/sc:implement` moved to `done/` is not considered: a repeat Implement of a finished plan ends `blocked` and the owner plans again.
- Claim-time check (B10, F-03). A new read-only coordinator verb `claim-status` reports approval, assignment, labels and edits since approval, and the live Status as data. It gates on those four only and refuses no Status.
- Result comments. The result marker gains an optional `stage=<word>` so one approval can carry one result comment per stage; a repeat of the same stage under one approval stays suppressed (stated limit).
- Moves. `advance` allows the adjacent pairs Research to Spec, Spec to Plan, Plan to Implement and In review to each of Research, Spec, Plan, Implement and Debug.
- Guard text layer (F-06). The TAMPER pattern of the launch guard names the `advance` verb beside `complete`, in both guard script copies.
- Store versions and call budget. The dispatch store `SCHEMA_VERSION` (`record.py:31`) becomes 2; the dry-run file keeps its own version 1 through a separate constant; the config version at `cycle.py:54` stays 1. The watcher adds one Project read for each `claimed` entry per cycle, at most `MAX_CANDIDATES` (10) reads of the `CALL_CAP` of 35 (`github.py:49`); the existing budget refusal ends an issue with `budget_exhausted`. A dry run on a store no real cycle has seen shows `implement_source_unknown`; the note says dry run and real run agree only for the same store state.

Acceptance criteria:
- `docs/designs/issue-watcher-status-pipelines.md` has section 14 with each decision above and its reason, the Implement row in the section 2 table, and states that `GOVERNED_LEVELS_ALLOWED` is unchanged.
- Sections 1, 2, 3 and 9 name Implement consistently with section 14 and no stale four-Status statement remains.
- A search of section 14 finds the names `continue.md`, `stage.md`, `claim-status`, `advance`, `implement_level_none` and `rearmed`, and each of the stated limits (late approval, uncovered candidate, finished plan, dry run).
Global constraints:
## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.
Start sha: 9cf90cb9bfaf0fae3cd95f3cf57d0e9cb4d8cb9b
Diff against the start snapshot:
diff --git a/docs/designs/issue-watcher-status-pipelines.md b/docs/designs/issue-watcher-status-pipelines.md
index 1a7b57945..df430c58c 100644
--- a/docs/designs/issue-watcher-status-pipelines.md
+++ b/docs/designs/issue-watcher-status-pipelines.md
@@ -2,27 +2,28 @@
 
 **Status:** design note, decided 2026-11-19 (Task 6 of the zero-setup plan `TASK-WF-requirements-20261119-143917-2`). It records the owner's decisions of 2026-11-18 and 2026-11-19 (requirements R23, R24, R25, R29, R31, R32, R33, R34 and R35) and fixes every interface that Tasks 7 to 14 implement. Where a line of code or text is named, it was read on 2026-11-19.
 
-Terms: the **Status** is the Project 2 single-select field `Status`; the **Pipeline** is its single-select field `Pipeline` (`None`, `Worktree`, `Full`, `Full Submit`); the **stage** is the word the watcher derives from the Status (`research`, `spec`, `plan`, `debug`); the **level** is the launch level derived from the Pipeline (`none`, `worktree`, `full`, `full submit`). The **approval** is the issue field `Approved` set to `Yes` (R35, `docs/designs/issue-watcher.md`).
+Terms: the **Status** is the Project 2 single-select field `Status`; the **Pipeline** is its single-select field `Pipeline` (`None`, `Worktree`, `Full`, `Full Submit`); the **stage** is the word the watcher derives from the Status (`research`, `spec`, `plan`, `implement`, `debug`); the **level** is the launch level derived from the Pipeline (`none`, `worktree`, `full`, `full submit`). The **approval** is the issue field `Approved` set to `Yes` (R35, `docs/designs/issue-watcher.md`).
 
 ## 1. What acts and what does not (R22, Task 1)
 
-Only an issue whose one live Project item has Status `Research`, `Spec`, `Plan` or `Debug` acts (`predicates.ALLOWED_STATUSES`). `Backlog`, `Ready`, `In progress`, `In review`, `Done`, an empty Status and any status added to the board later never act. **Ready triggers nothing**: no command, no launch.
+Only an issue whose one live Project item has Status `Research`, `Spec`, `Plan`, `Implement` or `Debug` acts (`predicates.ALLOWED_STATUSES`; Implement was added by issue 891, section 14). `Backlog`, `Ready`, `In progress`, `In review`, `Done`, an empty Status and any status added to the board later never act. **Ready triggers nothing**: no command, no launch. `Implement` acts only when the watcher's record shows the issue came from Backlog, Ready or In review (section 14.1).
 
 The Pipeline picks the level: `None` or empty is level `none`, `Worktree` is `worktree`, `Full` is `full`, `Full Submit` is `full submit`. The ship gate of Task 8 was opened by a reviewed commit (2026-11-25), so every level launches; if `GOVERNED_LEVELS_ALLOWED` is set back to `False`, only level `none` launches and every other level ends `level_gated`.
 
 ## 2. The decision table
 
-All four Status pipelines end at **`In review`** (owner, 2026-11-19; held in one named table in `complete.py`, Task 12). Only a `succeeded` outcome moves the Status.
+All five Status pipelines end at **`In review`** (owner, 2026-11-19; Implement added by issue 891; held in one named table in `complete.py`, Task 12). Only a `succeeded` outcome moves the Status. Between the start and the end the Status also moves step by step (section 14.5).
 
 | Status | Command at the stage | Runs as the coordinator's worker? (level `none`) | Level `none` | Level `worktree` | Level `full` | Level `full submit` | End Status |
 |---|---|---|---|---|---|---|---|
 | Research | `/sc:research` | Yes: `src/superclaude/commands/research.md:117` has `## Unattended mode` | worker runs it unattended and reports | agent runs it, writes the report in the issue's worktree, halts, no commit | as `worktree` plus one local commit of the report on the issue branch | as `full` plus push of that branch to `origin` and `/sc:pr-submit --monitor 3` | In review |
 | Spec | `/sc:design` when the issue is well defined, else `/sc:brainstorm` with a handoff to `/sc:design` for high complexity or scope | Yes: `design.md:117` and `brainstorm.md:148` | as above | as above | as above | as above | In review |
-| Plan | `/sc:workflow` | Yes: `workflow.md:80` | as above; stops before `/sc:implement` and `/task` | as above | as above | as above | In review |
+| Plan | `/sc:workflow` | Yes: `workflow.md:80` | as above; stops before `/sc:implement` and `/task` | as above; stops before `/sc:implement` and `/task` | as above, then continues with the implement step of the chain (section 14.4) | as `full` | In review |
+| Implement | `/sc:implement` on the issue's existing tasklist (section 14.7) | No: `src/superclaude/commands/implement.md` has no `--unattended` mode, so level `none` ends `implement_level_none` and starts nothing (section 14.3) | none (closed reason `implement_level_none`) | agent writes `continue.md`, the coordinator sends `/sc:implement <tasklist path>` (section 14.6) | agent runs `/sc:implement` itself (alone, or after the plan step of the chain) | as `full` plus push and `/sc:pr-submit --monitor 3` | In review |
 | Debug | `/sc:troubleshoot` | Yes: `troubleshoot.md:169` | worker runs it **without `--fix`** | agent runs it **without `--fix`** (propose next steps, halt) | agent runs it **with `--fix`** (a remediation tasklist package, never an applied code change) | as `full` plus push and PR | In review |
 | Ready | none | not applicable | nothing | nothing | nothing | nothing | unchanged |
 
-None of the five commands is on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:23`: `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:spawn`, `/sc:sweep`, `/sc:swarm-wizard`, and `/sc:pr-submit` while decision D3 holds). Each has an `## Unattended mode` section at the line shown, so no alternative is needed. `/sc:pr-submit` is never a worker command: at level `full submit` the launched agent runs it in its own top-level session, as D3 allows.
+None of the five commands is on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:23`: `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:spawn`, `/sc:sweep`, `/sc:swarm-wizard`, and `/sc:pr-submit` while decision D3 holds). Research, Spec, Plan and Debug each have an `## Unattended mode` section at the line shown, so no alternative is needed for them; Implement has none, which is why level `none` ends `implement_level_none` (section 14.3). `/sc:pr-submit` is never a worker command: at level `full submit` the launched agent runs it in its own top-level session, as D3 allows.
 
 **Debug at level `none`.** The coordinator's worker runs `/sc:troubleshoot` without `--fix`, because a level `none` worker stops before any code change; code-affecting remediation starts only at `full` and `full submit`. The worker brief is used only at level `none`; at the other levels the launched agent runs the command from its launch prompt, so the brief has no level slot.
 
@@ -39,10 +40,10 @@ The watcher sends one of these prompts to `orca agent launch --prompt`. The stag
 | full | `/sc:issue --claim <N> --pipeline full --stage research` |
 | full submit | `/sc:issue --claim <N> --pipeline full --submit --stage research` |
 
-Stages: `research`, `spec`, `plan`, `debug`. `--stage` is a new claim-only option of `/sc:issue` (Task 10); `--submit` stays valid only after `--pipeline full`. The launch-level guard has no prompt allow-list, so the pin is the pattern in `launch.py`, which replaces `PROMPT_PATTERN` (line 33):
+Stages: `research`, `spec`, `plan`, `implement`, `debug` (`implement` added by issue 891). `--stage` is a new claim-only option of `/sc:issue` (Task 10); `--submit` stays valid only after `--pipeline full`. The launch-level guard has no prompt allow-list, so the pin is the pattern in `launch.py`, which replaces `PROMPT_PATTERN` (line 33):
 
 ```
-^/sc:issue --claim [1-9][0-9]{0,8} --pipeline (?:none|worktree|full(?: --submit)?) --stage (?:research|spec|plan|debug)$
+^/sc:issue --claim [1-9][0-9]{0,8} --pipeline (?:none|worktree|full(?: --submit)?) --stage (?:research|spec|plan|implement|debug)$
 ```
 
 `build_claim_prompt` (line 84) takes the issue number, the stage and the level and raises `ValueError` for any input that does not match, so no other text reaches `--prompt`. `launch_argv` (line 95) and `retry_argv` (line 119) keep refusing a prompt that does not fullmatch the pattern. The prompt is built from the item that `_revalidate` rereads (Task 7), so a Status or Pipeline moved between examine and launch cannot launch the old command.
@@ -75,7 +76,7 @@ Only the coordinator writes to an issue, a label or a Project item, and only und
 - **How the coordinator learns a run finished.** At level `none`: the worker's `worker_done` contract. At the other levels: the result file `.dev/issues/<N>/result.md` in the issue's worktree, noticed by the `/sc:sweep` report the coordinator already reads at each wake (WC-16).
 - **Closed format of `result.md`.** Three lines, no free text: `outcome: succeeded|failed|blocked|partial`, `artifacts: <repo-relative paths, comma separated, may be empty>`, `pull_request: <number or none>`. The coordinator reads only these three keys; nothing else of the file is posted. The run id (the approval event id) is not in the file: the agent cannot know it and must not choose it, so the coordinator takes it from the issue's entry in `dispatch.json` (Task 10 amended this from four lines).
 - **The result comment.** One comment per run, carrying the per-run marker `<!-- sc:issue:result issue=<N> run=<approval_event_id> -->` and the outcome word, the artifact paths and the pull request number. The marker never contains the claim marker. The approval event id keys it, so a run started on a later approval has a different id; a marker already written by the coordinator's own login for the same run suppresses a second comment (idempotency).
-- **Only `succeeded` moves the Status**, with a compare-and-set: the Status moves only from `Research`, `Spec`, `Plan` or `Debug`; any other current Status (for example a person moved it to `Done`) posts the comment and returns `status_moved_by_person` without a move. A `failed`, `blocked` or `partial` outcome posts the comment only. The end Status comes from one table keyed by the allowed Status (all four `In review`), so an exception is a one-line change. The read then write is not atomic; the module says so.
+- **Only `succeeded` moves the Status**, with a compare-and-set: the Status moves only from `Research`, `Spec`, `Plan`, `Implement` or `Debug`; any other current Status (for example a person moved it to `Done`) posts the comment and returns `status_moved_by_person` without a move. A `failed`, `blocked` or `partial` outcome posts the comment only. The end Status comes from one table keyed by the allowed Status (all five `In review`), so an exception is a one-line change. The read then write is not atomic; the module says so.
 - **Effect on the approval.** The coordinator's own comment never voids an approval (comments by the watcher's own login are skipped, `predicates.py` `unchanged_since`). Its move to `In review` no longer voids the approval (R36 withdrew R31, 2026-11-20); `In review` still fails `project_check`, so a relaunch needs the owner to move the Status back to an allowed value. The same holds for the coordinator's mirror of the Status at line 298 of the duties.
 
 ## 10. The Full Submit push rule (decision 8)
@@ -99,6 +100,104 @@ Governed means a session with a record in the launch-level store: the agents lau
 | 13 | `src/superclaude/hooks/scripts/launch-level-guard.sh`, `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, the guard and issue-worktree tests |
 | 14 | `src/superclaude/cli/issue_pipeline/cli.py`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/issue_pipeline/test_complete_cli.py` (new), `tests/skills/test_worker_contract.py` |
 
+### Files that change in Tasks 2 to 15 of the issue 891 plan (section 14)
+
+Task numbers here are those of the issue 891 plan `TASK-WF-issueSummary-20261126-212655`, not the numbers of the table above. Paths are under `src/superclaude/` unless they start with `tests/`, `docs/` or `plugins/`. The `.claude/` copies come from `make sync-dev` and are never staged.
+
+| Task | Files |
+|---|---|
+| 2 | `cli/issue_watch/predicates.py`, `cli/issue_watch/launch.py`, `cli/issue_pipeline/complete.py`; tests `tests/issue_watch/test_predicates.py`, `test_launch.py`, `test_cycle.py`, `test_cli.py`, `tests/issue_pipeline/test_complete.py` |
+| 3 | `cli/issue_watch/record.py`; tests `tests/issue_watch/test_record.py` and the store-version assertions in `test_cycle.py`, `test_cli.py`, `test_cli_e2e.py`, `test_dispatch.py`, `test_first_run.py` |
+| 4 | `cli/issue_watch/predicates.py`, `cli/issue_watch/audit.py`; tests `tests/issue_watch/test_audit.py`, `test_predicates.py` |
+| 5 | `cli/issue_watch/github.py`; tests `tests/issue_watch/test_github.py` (`test_marker_contract.py` must keep passing) |
+| 6 | `cli/issue_watch/cycle.py`; tests `tests/issue_watch/test_cycle.py` (and the suites named in the task keep passing) |
+| 7 | `commands/issue.md`, `skills/sc-issue-protocol/SKILL.md`; tests `tests/commands/test_issue_command.py`, `tests/skills/test_issue_protocol.py` |
+| 8 | `skills/sc-issue-protocol/refs/claim.md`, `refs/chains.md`, `templates/next-steps.md`, `SKILL.md`; tests `tests/skills/test_issue_protocol.py` |
+| 9 | `skills/sc-issue-protocol/templates/launch-prompt.md`, `skills/sc-issue-protocol/scripts/orca_worktree.py`; tests `tests/skills/test_issue_orca_worktree.py` |
+| 10 | `cli/issue_pipeline/complete.py`, `cli/issue_pipeline/cli.py`; tests `tests/issue_pipeline/test_complete.py`, `test_complete_cli.py` |
+| 11 | `cli/issue_pipeline/complete.py`, `cli/issue_pipeline/cli.py`; tests `tests/issue_pipeline/test_complete.py`, `test_complete_cli.py` |
+| 12 | `cli/issue_pipeline/claim_status.py` (new), `cli/issue_pipeline/cli.py`; tests `tests/issue_pipeline/test_claim_status.py` (new) |
+| 13 | `hooks/scripts/launch-level-guard.sh`, `plugins/superclaude/hooks/scripts/launch-level-guard.sh`; tests `tests/hooks/test_launch_level_guard.py` |
+| 14 | `core/WORKER-CONTRACT.md`; tests `tests/skills/test_worker_contract.py`, `tests/hooks/test_launch_level_guard.py` and the Worktree Plan, wake and `continue.md` tests the task names |
+| 15 | `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`; the regression log `./artifacts/t15-regression.log` |
+
 ## 13. Ship-gate note (Task 8)
 
 `docs/designs/sc-issue-launch-level-hook.md` line 201 limits observation item 1 to `full` and `--submit`, while `refs/claim.md` line 133 asks for an observation of item 1 before any governed claim. One boolean, `GOVERNED_LEVELS_ALLOWED`, follows the stricter text (no governed level launches until the observations pass). Owner decision 2026-11-24 and 25: one boolean for all levels, and the gate also waits for OB-CTX. The gate was opened on 2026-11-25 after OB-H1 items 1 and 5, OB-H2, OB-H3 and OB-CTX passed; what was not observed is listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8. A per-level split is not built.
+
+## 14. Implement and stepwise Status movement (issue 891)
+
+**Status:** design addendum of 2026-11-26 (plan `TASK-WF-issueSummary-20261126-212655`, revision 2). It adds the Status `Implement` and makes the Research, Spec, Plan, Implement, Full, Full Submit and Worktree pipelines move the Project Status step by step, ending in `In review`. It fixes the interfaces that Tasks 2 to 15 of that plan implement (file list in section 12). Line numbers were read on 2026-11-29.
+
+**Ship gate.** `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` (line 48) is **unchanged**: it holds `True` (opened 2026-11-25, section 13); a summary that says `False` is out of date. Implement obeys the same gate as the other Statuses: with the gate set to `False`, level `worktree` still ends `level_gated`.
+
+**Safeguards kept.** Every Project write stays with the coordinator under the issue's grant row; the launched agent writes only closed files under `.dev/issues/<N>/`. The approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`), so a re-run needs a new approval. A missing or ambiguous tasklist ends the run `blocked`; nothing picks a tasklist by name pattern, date or guess.
+
+### 14.1 Previous-Status evidence (`seen_status`)
+
+GitHub keeps no history of a Project Status value, so "moved to Implement from Backlog, Ready or In review" cannot be read from GitHub. Decision: the watcher records, per issue, the last Status it observed and the time (`seen_status`, in the dispatch store). Implement is eligible only when the recorded value is Backlog, Ready or In review (`IMPLEMENT_SOURCE_STATUSES`); a missing record means no trigger (`implement_source_unknown`), any other recorded value ends `implement_source_invalid`.
+
+The watcher records every Status it reads except Implement. Implement is recorded only when the launch reaches `record.mark_pending` (`record.py:538`, called at `cycle.py:1184`), so a skipped or failed attempt leaves the earlier value and the retry is judged on it. Reason: if Implement were recorded at the first read, a failure before the launch would turn the retry into "previous Status Implement" and the move would never trigger again.
+
+Stated limits:
+
+- **late approval.** An issue skipped before its Project is read (for example not yet approved) has no record. An approval granted after the move to Implement therefore does not trigger and fails closed with `implement_source_unknown`; the person moves the issue away and back.
+- **uncovered candidate.** Candidates are capped at `MAX_CANDIDATES = 10` (`cycle.py:34`). An issue not examined between two moves can miss a record, and then also fails closed.
+
+### 14.2 Re-arm of a `claimed` entry (B1, B2, B3, F-04)
+
+A person's move to Implement re-arms an issue whose store entry is `claimed` (`record.mark_claimed`, line 654). `record.rearm` removes the entry exactly as `record.reset_entry` (line 706) does: a non-null `consumed_at` moves to `consumed_log`, so `day_cap_count` (line 699) is the same before and after and repeated runs of one issue cannot exceed `DAY_CAP = 6` (`cycle.py:36`). It also records `rearmed[n] = now`. It accepts only state `claimed`; any other state raises `TransitionError`.
+
+Reason for `rearmed`: the marker check of `_examine` (`_hit`, `cycle.py:972` and `:1009`; the call at `:992` takes `pending_at`, not the approval time, and is unchanged) asks whether a claim marker is newer than the approval. The first run's claim marker is newer than the approval, so without a floor the re-armed issue would look already claimed (B1). The two approval-time calls use `max(approved_at, rearmed[n])` as their floor: the first run's marker no longer counts and a marker posted after the re-arm does.
+
+When the issue leaves `_examine` (a skip or a stop) before `mark_pending`, only this issue's re-arm effects (the entry, the `rearmed` floor and the `consumed_log` entry) are undone. `next_permitted_at` and every other global field are kept (M-06), so a rate limit after the re-arm is not erased and nothing is stranded. After `rearm` the local variables `e` and `state` (`cycle.py:979` and `:980`) are re-read. All approval, assignment, label and edit checks then run unchanged.
+
+### 14.3 Level none: `implement_level_none`
+
+`src/superclaude/commands/implement.md` has no `--unattended` mode, so a level `none` claim has no worker that can run `/sc:implement` (and `/sc:implement` is not on the worker brief, section 7). The watcher ends an Implement at Pipeline `None` or empty with the closed reason `implement_level_none` before any launch. No worker-brief row is added.
+
+### 14.4 Level matrix
+
+Levels: none, worktree, full, full submit. Stages: research, spec, plan, implement, debug. At levels none and worktree every stage runs only its own command and the run ends `In review`. At levels full and full submit the chains are: research alone; spec, plan, implement; plan, implement; implement alone; debug alone. The Status moves Research, Spec, Plan, Implement as each step starts and ends `In review` at completion. The sentence "the stage command never runs `/sc:implement` or `/task`" now holds only for the `plan` block at levels none and worktree; the implement stage, and the chains that reach it at level full or full submit, run `/sc:implement`.
+
+### 14.5 Progress files and the coordinator's moves
+
+All progress files are inside the issue's worktree, under `.dev/issues/<N>/`.
+
+- **`stage.md`.** At the start of every stage, including a stage a person told the agent in the session to begin (F-05), the agent deletes `result.md` if it exists and writes `stage.md` with the one line `stage: <research|spec|plan|implement|debug>`.
+- **Run note.** The coordinator keeps, per issue, a run note: the last Status it wrote (`complete` writes In review, `advance` writes its target) and the time of that write. After a successful send it sets the run note to the observed live Status and the time, so a blocked or failed stage is not resent at the next idle wake (M-04).
+- **Renames.** Right after `complete` it renames `result.md` to `result.done`, and right after `advance` it renames `stage.md` to `stage.done`, as soon as the live Status equals or is later than the stage in it, and when it has acted on it (R1). It acts only on `result.md` and `stage.md` files that exist and compares no file times (M-02). It never moves a Status backward. When `stage.md` is more than one step ahead of the live Status it walks the allowed pairs in order within one wake.
+- **`advance`.** A new verb, `superclaude issue-pipeline advance`, moves the Status only along `STAGE_MOVES`: Research to Spec, Spec to Plan, Plan to Implement, and In review to each of Research, Spec, Plan, Implement and Debug. It writes only when the live Status equals `--from`; any other live Status returns `status_moved_by_person` and writes nothing.
+- **`complete --stage`.** The `--stage` word of `complete` is the last stage of the chain the agent ran. The result marker gains an optional `stage=<word>` so one approval can carry one result comment per stage; a repeat of the same stage under one approval stays suppressed (stated limit).
+
+### 14.6 Coordinator moves and the watcher (B4)
+
+Only a move to Implement can re-arm. Before the coordinator moves a Status to Implement with `advance`, it posts one own-login comment that is the HTML comment `sc:issue:advance issue=<N> to=Implement at=<UTC time>` (the same form as the claim marker); `advance` refuses to move when that post fails (`failed:advance_marker`). The watcher refuses to re-arm when such a comment is newer than the time it last observed a Status other than Implement for that issue (`implement_coordinator_move`). The coordinator and the watcher share one `gh` login, and own-login comments do not void an approval (`predicates.unchanged_since`), which is why the marker, not the login, tells a coordinator move from a person's move. An unreadable advance-comment read fails closed (`marker_unreadable`), so a failed read cannot pass a coordinator move as a person's.
+
+The watcher refusal reasons added to the audit table are `implement_source_unknown`, `implement_source_invalid`, `implement_coordinator_move` and `implement_level_none`; each is a skip with exit 0.
+
+### 14.7 Continuation, the worktree guard and the tasklist locator
+
+**`continue.md`** (F-01, F-02). One location: `<worktree>/.dev/issues/<N>/continue.md`, one line `continue: implement`. Writers: the worktree-level implement agent after the locator found one tasklist (a fresh launch), or the claim session for a re-armed claim whose launch step reports `already_launched` (it writes into the worktree copy that Wave 7 made, never into the claim checkout). The coordinator is the only reader. It sends `/sc:implement` only when `continue.md` exists, the live Status from `claim-status` is Implement, and approval, assignment and labels still hold. When the live Status is not Implement it renames `continue.md` to `continue.done` and sends nothing (M-01). Status Implement plus the `Approved` field is the owner's go for the implement step of that issue only. After a successful send it renames the file to `continue.done`. It sends only when the idle-prompt probe of `WORKER-CONTRACT.md` (lines 136 to 138) shows an idle empty prompt; otherwise it tries again at the next wake. A person's move to Implement is continued only through this file.
+
+**A person's move out of In review.** Evidence: the coordinator compares the live Status (from `claim-status`) with its run note; a live Status that is neither the one it last wrote nor In review while the run note says In review is a person's move. For Research, Spec, Plan and Debug it sends the closed command of that stage; Implement goes only through `continue.md`. Issue text never enters an instruction the coordinator sends.
+
+**Guard at level worktree (B6).** The launch guard denies `/sc:implement` to a fresh worktree-level session (`launch-level-guard.sh:807`, `IMPL:W`) and releases an already bound session on a first-line `/sc:implement` prompt (`:351` to `:354`, `LL_RE_APR`). It lets full and full submit sessions run it (`:805`). So at level worktree the agent stops after its claim steps and writes `continue.md`, and the coordinator, after the `claim-status` read, sends one instruction whose first line is `/sc:implement <tasklist path>`. The path must match the closed pattern `^\.dev/tasks/to-do/TASK-WF-[A-Za-z0-9-]+/TASK-WF-[A-Za-z0-9-]+\.md$` before it is sent. A worktree-level Plan run writes `result.md` before it prints any wait line and has no wait for implementation approval beyond the written result (M-05).
+
+**Tasklist locator (B8, B9).** The tasklist of issue N is the one package in the `to-do` folder of `.dev/tasks` whose `source.md` has a line starting `# Summary: #<N> ` within its first five lines (the tier fallback summary may start with a "Handled by" line), ignoring packages whose `return-contract.yaml` says `status: failed` or `review_verdict: FAIL`. Zero or several end the run `blocked`. It needs no `result.md`, so it works from Backlog, Ready, a second Implement of an unfinished plan and right after the plan step of a Full chain.
+
+Stated limit, **finished plan**: a package that `/sc:implement` moved to `done/` is not considered, so a repeat Implement of a finished plan ends `blocked` and the owner plans again.
+
+### 14.8 `claim-status` (B10, F-03)
+
+`stage-status` answers `no-plan-reply` when no coordinator plan reply exists (`stage_predicates.py:263` to `:264`), so it cannot confirm claim-time approval outside a plan boundary. A new read-only coordinator verb, `superclaude issue-pipeline claim-status`, reports approval (also approval given through the Project field), assignment, labels, edits since approval and the live Status as data. It gates on those four only and refuses no Status, so an approved issue at In review is accepted with `status: In review`. It writes nothing and prints no GitHub text. `stage-status` stays for the plan-hash approval of the existing plan boundary; every new step reads `claim-status` first, and the "Never act on a Status move alone" rule of the duties stands because each continuation reads `claim-status` before it acts.
+
+### 14.9 Guard text layer (F-06)
+
+The TAMPER pattern of `launch-level-guard.sh` names the `advance` verb beside `complete`, in both guard script copies (`src/superclaude/hooks/scripts/` and `plugins/superclaude/hooks/scripts/`). `claim-status` and `stage-status` are read-only and stay allowed. As with `complete`, the text pattern is best effort and the grant-row rule is the control.
+
+### 14.10 Store versions and the call budget
+
+The dispatch store `SCHEMA_VERSION` (`record.py:31`) becomes 2 with a migration that adds two empty maps (`seen_status`, `rearmed`). The dry-run file checks the same constant at `record.py:820` and `:856`; it keeps its own version 1 through a separate constant `DRY_RUN_SCHEMA_VERSION`, so an older dry-run file stays valid. The config version at `cycle.py:54` stays 1. The watcher adds one Project read for each `claimed` entry per cycle, at most `MAX_CANDIDATES` (10) reads of the `CALL_CAP` of 35 (`github.py:49`); the existing budget refusal ends an issue with `budget_exhausted`.
+
+Stated limit, **dry run**: a dry run on a store no real cycle has seen shows `implement_source_unknown`, because the store holds no `seen_status` yet. Dry run and real run agree only for the same store state.

Codegraph context: index_state: fresh, checked_at: 2026-11-29T14:09:04Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891. Call codegraph only when index_state: fresh, never to widen scope. Q2b: doc-only change, no code symbols changed, no dependents listed.
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/docs/designs/issue-watcher-status-pipelines.md b/docs/designs/issue-watcher-status-pipelines.md
index dd6d7d6c3..df430c58c 100644
--- a/docs/designs/issue-watcher-status-pipelines.md
+++ b/docs/designs/issue-watcher-status-pipelines.md
@@ -23,7 +23,7 @@ All five Status pipelines end at **`In review`** (owner, 2026-11-19; Implement a
 | Debug | `/sc:troubleshoot` | Yes: `troubleshoot.md:169` | worker runs it **without `--fix`** | agent runs it **without `--fix`** (propose next steps, halt) | agent runs it **with `--fix`** (a remediation tasklist package, never an applied code change) | as `full` plus push and PR | In review |
 | Ready | none | not applicable | nothing | nothing | nothing | nothing | unchanged |
 
-None of the five commands is on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:23`: `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:spawn`, `/sc:sweep`, `/sc:swarm-wizard`, and `/sc:pr-submit` while decision D3 holds). Each has an `## Unattended mode` section at the line shown, so no alternative is needed. `/sc:pr-submit` is never a worker command: at level `full submit` the launched agent runs it in its own top-level session, as D3 allows.
+None of the five commands is on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:23`: `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:spawn`, `/sc:sweep`, `/sc:swarm-wizard`, and `/sc:pr-submit` while decision D3 holds). Research, Spec, Plan and Debug each have an `## Unattended mode` section at the line shown, so no alternative is needed for them; Implement has none, which is why level `none` ends `implement_level_none` (section 14.3). `/sc:pr-submit` is never a worker command: at level `full submit` the launched agent runs it in its own top-level session, as D3 allows.
 
 **Debug at level `none`.** The coordinator's worker runs `/sc:troubleshoot` without `--fix`, because a level `none` worker stops before any code change; code-affecting remediation starts only at `full` and `full submit`. The worker brief is used only at level `none`; at the other levels the launched agent runs the command from its launch prompt, so the brief has no level slot.
 
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B2 ac=T1.AC2 at=docs/designs/issue-watcher-status-pipelines.md:26 anchor="Each has an `## Unattended mode` section at the line shown, so no alternative is needed." chk=amiss:y,false:y,harm:n,constraint:n family=stale-section2-claim fix=reword line 26 to cover only Research, Spec, Plan and Debug
Saved-probe re-check hit locations (may be empty):
docs/designs/issue-watcher-status-pipelines.md:19, docs/designs/issue-watcher-status-pipelines.md:26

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
