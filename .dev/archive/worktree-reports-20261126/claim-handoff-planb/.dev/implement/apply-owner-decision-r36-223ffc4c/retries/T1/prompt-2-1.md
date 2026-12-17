040075718889f2230ee6fdc016a2f8e3db69bab0
Review one task for spec compliance.

Task brief: Apply owner decision R36 (withdraw R31, the void-on-change rule) exactly as the amendment .dev/releases/backlog/issue-watcher-zero-setup/amendment-r36-withdraw-r31.md says. Verify every item against the code before editing. Acceptance: the Remove, Keep, Reword and Retire items below are all done, the Keep items are unchanged, and the tests of tests/issue_watch, tests/issue_pipeline, tests/hooks, tests/skills and tests/docs pass.

## What to change (found by reading `predicates.py` and Grep on 2026-11-20; every item is for the executor to verify against the code before editing)

Remove:
- `value_changed_after` in `src/superclaude/cli/issue_watch/predicates.py` (line 302 on 2026-11-20) and its two calls, one in `_examine` and one in `_revalidate` in `src/superclaude/cli/issue_watch/cycle.py`.
- The tests that exist only for it (`tests/issue_watch/test_predicates.py`, `tests/issue_watch/test_cycle.py`: the value-time cases, the overlap case "Pipeline lowered with a value time after the approval ends `edited_after_approval`", and the empty-Pipeline case written for P4-2).
- `status_changed_at` and `pipeline_changed_at` (`predicates.py:128-129`) and their parsing in `github.py` `_project_item`, but only if no other task still reads them. The read of the `Approved` field events (Task 4a) is separate and stays.

Keep:
- `unchanged_since` (an issue body, comment or title edited after the approval voids it).
- In `_revalidate`: the approval reread, then `project_check`, then the examined-versus-reread comparison of Status and Pipeline (`revalidation_failed`). This still stops a change between examine and launch inside one cycle; it does not stop a change made before the next cycle.
- The Pipeline read itself (Task 3) and the closed ship gate (Task 8, `level_gated`).

Reword:
- `WORKER-CONTRACT.md:245` and `docs/designs/issue-watcher-status-pipelines.md:83` (the Full Submit push rule): the go is "the owner's Pipeline value plus an approval in the `Approved` field", without "an approval later than the last Project change".
- `docs/designs/issue-watcher-status-pipelines.md:79` (effect on the approval): the coordinator's move to In review no longer voids the approval; In review still fails `project_check`, so a relaunch needs the owner to move the Status back to an allowed value.
- Task 26 documentation (`docs/designs/issue-watcher.md`, `issue-watcher-setup.md`) and the Task 28 record in `requirements.md`: R31 is withdrawn, R36 decided.

Retire:
- Task 4's observation of the value times (`artifacts/t4-updatedat-observation.md`). It has no rule left to decide. Keep the file as history.

## Safety effect, stated plainly

With R31 gone, an issue approved at Pipeline None can have its Pipeline raised to Full Submit afterwards and the approval still counts. While `GOVERNED_LEVELS_ALLOWED` is `False` (Task 8) nothing above `none` launches, so this is held back by the gate alone. Before the gate is ever opened, the owner should decide whether the approval should be re-given after a Pipeline change. That is a different rule from R31 and is not decided here. Until then the owner should raise the Pipeline before setting `Approved`.

T1.AC1: the Remove, Keep, Reword and Retire items below are all done, the Keep items are unchanged, and the tests of tests/issue_watch, tests/issue_pipeline, tests/hooks, tests/skills and tests/docs pass.
Global constraints: (the source has no Constraints, Out of scope or Non-goals section)
Start sha: 040075718889f2230ee6fdc016a2f8e3db69bab0
Diff against the start snapshot: diff --git a/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md b/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md
index d5dc61121..ecf274101 100644
--- a/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md
+++ b/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md
@@ -20,7 +20,7 @@ The issue watcher starts by itself in every workspace and needs no setup by the
 
 ## Requirements
 
-Status values: open, decided, decided (Coder repo) (the Coder repository builds it), built. Where: IronClaude (this repo) or Coder (the separate template repo).
+Status values: open, decided, decided (Coder repo) (the Coder repository builds it), built, withdrawn. Where: IronClaude (this repo) or Coder (the separate template repo).
 
 | # | Requirement | Where | Source | Status |
 |---|---|---|---|---|
@@ -54,12 +54,12 @@ Status values: open, decided, decided (Coder repo) (the Coder repository builds
 | R28 | The automatic first-run check of R18 includes the lock test (a second run while the lock is held exits 75) and the restart test (state reloads and a second dry run changes nothing), not only config check, init-state and a dry run. The live-test record of the runbook stays an owner check. | IronClaude | Plan review 2026-11-19 (M-3); R18 | built |
 | R29 | The automatic approval record (R19) is the claim-time approval already kept in `dispatch.json` (approver id and event id), plus the adoption row (issue, stage; no plan hash). The plan-hash approval row (`approval_record.py:132-153`) is created only when the worker's `ask` carries the plan hash (`WORKER-CONTRACT.md:298`) and never from claim-time fields. A test must refuse a claim-time event as plan approval. | IronClaude | Plan review 2026-11-19 (M-5) | built |
 | R30 | Plan review corrections that are not new behaviour: Task 2 covers `docs/designs/issue-watcher.md:15` as well as lines 21, 692 and 884; the loop reports a missing label and only the per-repo first run creates labels (R11, R14); the Task 7 repo parameter includes `argv_events` (`github.py:218`) and `argv_comments` (`github.py:223`); the documentation task depends on the design, prompt and duties tasks and the final record task on all earlier tasks; new modules take an injectable base directory and a test shows nothing is written under the real home; the Coder handoff records R20 as open with its reproduction step (it is a Coder row and not verified here). | IronClaude | Plan review 2026-11-19 (M-4, M-7 to M-12) | built |
-| R31 | Pipeline provenance. Owner 2026-11-19 (recommendation approved): an approval is void when the issue's Project item changed after it was given, so a Pipeline or Status raised after approval cannot launch. Today the approval check compares label times only (`predicates.py:228-233`) and `unchanged_since` reads the body, comments and renames only (`predicates.py:249-258`), never Project fields. The owner sets Status and Pipeline first and applies the approval label last; any later change needs a new approval. The watcher reads the item's `updatedAt` with the Status and Pipeline; the first task that reads it checks with a read-only GraphQL call that the field exists, and if it does not, the fallback is a level-specific approval label (decision to take back to the owner). The refusal reuses the existing reason `edited_after_approval`. | IronClaude | Owner 2026-11-19; plan review (P-4) | built |
+| R31 | Pipeline provenance. Owner 2026-11-19 (recommendation approved): an approval is void when the issue's Project item changed after it was given, so a Pipeline or Status raised after approval cannot launch. Today the approval check compares label times only (`predicates.py:228-233`) and `unchanged_since` reads the body, comments and renames only (`predicates.py:249-258`), never Project fields. The owner sets Status and Pipeline first and applies the approval label last; any later change needs a new approval. The watcher reads the item's `updatedAt` with the Status and Pipeline; the first task that reads it checks with a read-only GraphQL call that the field exists, and if it does not, the fallback is a level-specific approval label (decision to take back to the owner). The refusal reuses the existing reason `edited_after_approval`. | IronClaude | Owner 2026-11-19; plan review (P-4) | withdrawn by R36 (code removed 2026-11-20) |
 | R32 | Plan review corrections (second review, 2026-11-19): the repo parameter task rewrites `tests/issue_watch/test_security_invariants.py` lines 911 to 919 (they assert the old literal repo and no `$owner`); a dispatcher child killed or timed out after it may have launched consumes the sweep's launch allowance unless its repo store shows no launch was pending (P-3); the prompt is pinned in `launch.py` (PROMPT_PATTERN line 33, f-string line 92) and the launch-level guard has no prompt allow-list, so only the coordinator-only classification of the new verb touches the guard (P-5); the result-comment marker counts only the watcher's own comments and a failed Status move is retried on a second call (P-7); the design note decides per Status and level whether the command runs, is limited or is refused (Debug `--fix` edits code, so it does not run at Worktree) and the end Status per pair (P-8); the Spec "well defined" judgment has an acceptance test of both branches, the recorded reason and the high-complexity handoff (P-9); the NG-2 test header and argv scan cover the new read modules (P-10); `run-all --dry-run` takes no lock and writes no file (P-11). | IronClaude | Plan review 2026-11-19 (P-2, P-3, P-5 to P-11) | built |
 | R33 | Third-review remediation, adopted as a whole from `.dev/remediation/watcher-plan-v3/remediation-proposal.md` (adversarial debate, convergence 0.889) with the owner's answers of 2026-11-19: (1) ship gate closed: one constant `GOVERNED_LEVELS_ALLOWED = False` in `launch.py`; only Pipeline None launches until a reviewed commit flips it and un-skips the launch-level observations (`tests/hooks/test_launch_level_observations.py:79-84`); skip reason `level_gated`; a test ties the constant to those observations; (2) R31 is read from the `createdAt`/`updatedAt` of the Status and Pipeline field values (not the item time), an unreadable or equal time voids the approval, and the owner runs a one-time observation on a test issue (Task 3a) that blocks the void-rule task; fallback is a level-specific approval label; (3) self-approval by the launch login: warn only, `approval_of` gets a default-empty `excluded_ids`, `check-config` and the first-run report print `approver_is_launch_account`; (4) `*.config/superclaude*` is added to the launch-level guard tamper tokens (source and plugin mirror) with a must-refuse test; (5) all four pipelines end at `In review`, held in one table; (6) the guard refuses every `gh issue` verb except view, list and status, and `gh label` and `gh project` writes, at every level including Full Submit, with `project item-list` and `project field-list` allowed, the new class added to the guard's class list, the coordinator-only pattern narrowed so `pytest tests/issue_pipeline/test_complete.py` still runs, and the guard version stamp raised to 2 in guard, plugin mirror, `orca_worktree.py` and its tests; the re-check order is approval reread, then `edited_after_approval`, then `revalidation_failed`; the Status move is compare-and-set from Research, Spec, Plan or Debug on the configured Project item; the result marker is per run, keyed on the approval event id; the seven `tests/issue_watch` files that pin `--pipeline none` move into the prompt task. | IronClaude | Owner 2026-11-19; remediation proposal Q-1 to Q-10 | built |
 | R34 | Plan review 2026-11-19 (fourth review of the zero-setup plan; reviewer cards and merged register P4-1 to P4-22 in `.dev/reflect/pre-TASK-WF-requirements-20261119-140750-20261119141121/`), blocking findings P4-1 to P4-5 only: (1) the coordinator's approval read must name its repo (P4-1): `issue-pipeline stage-status` takes `--repo` (strict `owner/name`; default the `repo` key of the chosen `--config`; a `--repo` that differs from that `repo` is refused), `reads.py` and the comments read pass it to every events, edits, comments and reread call, and `WORKER-CONTRACT.md` line 242 (every such action targets `IronbellyOrg/IronClaude`) is reworded; today `cli.py:279`, `reads.py:65-67,142,148` and `github.py:37` read IronClaude's issue for any repo; (2) an absent Pipeline value is the None pipeline and has no time (P4-2): the value-time rule compares the Status value time and, only when a Pipeline value exists, its time, so an issue with an empty Pipeline (the only level the closed gate lets launch) is not refused as edited after approval; (3) the refusal of a claim-time approval as plan approval (R29, P4-3) is enforced and tested in `stage_predicates.py` (`label-before-plan`, lines 161 to 170) through `stage-status`, because `approval_record.record_create` cannot tell the two events apart; (4) the guard's coordinator-only pattern for `issue-pipeline complete` is anchored on the verb word (`*issue-pipeline[[:space:]]complete[[:space:]]*` and the end-of-text form) so `plan-hash` for a path that contains the word completed stays allowed, the must-refuse case `p.complete.run()` is stated as a full statement that imports the module, and the accepted over-matches on `complete.py` are listed and tested (P4-4); (5) the worker brief is used only at level None, so its tests cover the None rows (Debug at None runs `/sc:troubleshoot` without `--fix`) and the Worktree, Full and Full Submit troubleshoot forms are tested against the launch prompt (P4-5). The medium and note findings P4-6 to P4-22 are not part of this row. | IronClaude | Plan review 2026-11-19 (P4-1 to P4-5) | built |
 | R35 | Approval is an issue field. Owner 2026-11-19: the approval is no longer the label `issue-watch:approved`; it is the organization issue field `Approved` (single select, option `Yes`) set by an allowed approver. The watcher reads the field's timeline events (`IssueFieldAddedEvent`, `IssueFieldChangedEvent`, `IssueFieldRemovedEvent`), converts them to approval events with the pseudo label `issue-field:Approved`, and the approval logic is otherwise unchanged. The trigger label `issue-watch:trigger` stays. | IronClaude | Owner 2026-11-19; plan `TASK-WF-requirements-20261119-143917-2` | built |
-| R36 | Owner 2026-11-20 ("Yes, withdraw"): R31 is withdrawn. An approval, which is the `Approved` issue field set to `Yes` (R35, built in the running plan `TASK-WF-requirements-20261119-143917-2`), still counts after a later Status or Pipeline change. The rule that voids an approval when the Status or Pipeline value changed after it is removed: the predicate `value_changed_after` and its calls in `_examine` and `_revalidate` (`predicates.py:302`, built by Task 5), its tests, and the Status and Pipeline value-time reads only it used (`status_changed_at` and `pipeline_changed_at`, `predicates.py:128-129`) once nothing else reads them. The existing edit rule (`unchanged_since`: body, comment or title edited after the approval) stays, and so does the examined-versus-reread comparison in `_revalidate`. The closed ship gate (R33, `level_gated`) is what holds Worktree, Full and Full Submit back, so a Pipeline raised after approval cannot launch above `none` until the owner opens the gate. The Full Submit push rule loses its words "an approval later than the last Project change" (`WORKER-CONTRACT.md:245`, `docs/designs/issue-watcher-status-pipelines.md:83`). How to apply it: `.dev/releases/backlog/issue-watcher-zero-setup/amendment-r36-withdraw-r31.md`. | IronClaude | Owner 2026-11-20 | decided (not built) |
+| R36 | Owner 2026-11-20 ("Yes, withdraw"): R31 is withdrawn. An approval, which is the `Approved` issue field set to `Yes` (R35, built in the running plan `TASK-WF-requirements-20261119-143917-2`), still counts after a later Status or Pipeline change. The rule that voids an approval when the Status or Pipeline value changed after it is removed: the predicate `value_changed_after` and its calls in `_examine` and `_revalidate` (`predicates.py:302`, built by Task 5), its tests, and the Status and Pipeline value-time reads only it used (`status_changed_at` and `pipeline_changed_at`, `predicates.py:128-129`) once nothing else reads them. The existing edit rule (`unchanged_since`: body, comment or title edited after the approval) stays, and so does the examined-versus-reread comparison in `_revalidate`. The closed ship gate (R33, `level_gated`) is what holds Worktree, Full and Full Submit back, so a Pipeline raised after approval cannot launch above `none` until the owner opens the gate. The Full Submit push rule loses its words "an approval later than the last Project change" (`WORKER-CONTRACT.md:245`, `docs/designs/issue-watcher-status-pipelines.md:83`). How to apply it: `.dev/releases/backlog/issue-watcher-zero-setup/amendment-r36-withdraw-r31.md`. | IronClaude | Owner 2026-11-20 | built |
 
 ## Built and tested
 
@@ -72,7 +72,7 @@ Status values: open, decided, decided (Coder repo) (the Coder repository builds
 | 2026-11-20 | Task 2: design and runbook text for the Status rule (R22, R30). | Docs only; `tests/docs` passes. |
 | 2026-11-20 | Task 3: Pipeline field and the Status and Pipeline value times are read (R23, R25). | `tests/issue_watch/test_github.py` (435). |
 | 2026-11-20 | Task 4: owner's observation of the value times, and the `Approved` field events read as approvals (R35). Observation file `artifacts/t4-updatedat-observation.md`. | `tests/issue_watch/test_github.py` (435), `test_predicates.py` (128). |
-| 2026-11-20 | Task 5: approval void when the Status or Pipeline value changed after it (R31). Withdrawn by R36; not yet removed. | `tests/issue_watch/test_predicates.py` (128), `test_cycle.py` (591). |
+| 2026-11-20 | Task 5: approval void when the Status or Pipeline value changed after it (R31). Withdrawn by R36 and removed on 2026-11-20 (see the R36 row below). | `tests/issue_watch/test_predicates.py` (128), `test_cycle.py` (591). |
 | 2026-11-20 | Task 6: design note `docs/designs/issue-watcher-status-pipelines.md` (R23, R24, R25, R33). | Docs only. |
 | 2026-11-20 | Task 7: per-status prompt built from the revalidated item (R23, R27). | `tests/issue_watch/test_launch.py` (232), `test_cycle.py` (591), `test_security_invariants.py` (91). |
 | 2026-11-20 | Task 8: closed ship gate `GOVERNED_LEVELS_ALLOWED = False`, reason `level_gated` (R33). | `tests/issue_watch/test_cycle.py`, `test_audit.py` (181), `tests/hooks/test_launch_level_observations.py` (19). |
@@ -95,6 +95,7 @@ Status values: open, decided, decided (Coder repo) (the Coder repository builds
 | 2026-11-20 | Task 25: `run-all` command with `--dry-run` (R5, R32). | `tests/issue_watch/test_cli.py` (137), `test_module_boundaries.py` (78). |
 | 2026-11-20 | Task 26: dispatcher, launch levels, ship gate and completion documented in `docs/designs/issue-watcher.md` (section 19) and `docs/designs/issue-watcher-setup.md` (section 17). | `tests/docs` passes. |
 | 2026-11-20 | Task 27: Coder handoff `docs/designs/issue-watcher-zero-setup-coder-handoff.md`. `gh auth status` under `env -i HOME PATH=/usr/bin:/bin` stayed logged in (R21 check). | Docs only. |
+| 2026-11-20 | R36 removal pass (`/sc:implement` on `amendment-r36-withdraw-r31.md`): `value_changed_after`, its two calls in `cycle.py`, the `status_changed_at` and `pipeline_changed_at` fields, the value-time reads in `github.py` and their tests are removed; the push rule, the relaunch wording and the design notes are reworded. | `tests/issue_watch`, `tests/issue_pipeline`, `tests/hooks`, `tests/skills`, `tests/docs` pass (count in the pass's ledger). |
 | 2026-11-20 | Task 28: this record. | `make verify-sync` clean. |
 
 ## Gates that stay manual (not part of "zero setup")
@@ -108,7 +109,7 @@ Status values: open, decided, decided (Coder repo) (the Coder repository builds
 1. R20 (open, Coder): how Orca uses an existing remote `Coordinator` branch, since `orca worktree create --branch` suffixes a taken name. Reproduction step is in the Coder handoff.
 2. R21 (open, Coder): cron must be installed and started by the template. The `gh` login under cron's environment was tested on 2026-11-20 and stayed logged in; the template build is the Coder repository's.
 3. The ship-gate flip: `GOVERNED_LEVELS_ALLOWED` is `False`, so only Pipeline None launches. A reviewed commit flips it and un-skips the launch-level observations. Not decided, not done.
-4. The Task 4 outcome: the value-time observation is recorded, and R36 (owner 2026-11-20) withdraws the rule it served (R31). The removal is the separate pass in `amendment-r36-withdraw-r31.md`; it is not done.
+4. The Task 4 outcome: closed. The value-time observation is kept as history; R36 (owner 2026-11-20) withdrew the rule it served (R31) and the code was removed the same day.
 5. The self-approval enforcement choice: Task 9 only warns (`approver_is_launch_account`). Whether to block it, or to use a separate launch login, is the owner's. Before the ship gate opens, also decide whether an approval is re-given after a Pipeline change (R36 safety note).
 
 Decided (owner, 2026-11-19, R33): all four pipelines end at `In review`; ship gate closed; self-approval warn-only; guard version 2; per-run result marker.
diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index beeea9703..a02f52d08 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -188,6 +188,7 @@ Two more conditions are checked on every cycle, so prepare them before step 3:
 
 - The issue must be on the Project of `project_id`, in one of the allowed statuses (Research, Spec, Plan or Debug; Backlog, Ready, In progress, In review and Done never act, and a new status is blocked until it is added), and not archived. Otherwise it is skipped as `project_mismatch` (or `project_unreadable` when the Project cannot be read).
 - Nothing may change after the approval. An edit to the issue body or title, or a comment by anyone other than the watcher's own login, made at or after the approval time makes the issue `edited_after_approval`. Finish all edits first, then approve.
+- A later change of the Status or the Pipeline does not void the approval (R36), so set the Pipeline you want before setting `Approved`. While the ship gate is closed, a Pipeline above None ends `level_gated`.
 
 ## 7. Shadow rollout
 
diff --git a/docs/designs/issue-watcher-status-pipelines.md b/docs/designs/issue-watcher-status-pipelines.md
deleted file mode 100644
index f582fe76a..000000000
--- a/docs/designs/issue-watcher-status-pipelines.md
+++ /dev/null
@@ -1,104 +0,0 @@
-# Issue watcher: per-status commands, launch levels and completion
-
-**Status:** design note, decided 2026-11-19 (Task 6 of the zero-setup plan `TASK-WF-requirements-20261119-143917-2`). It records the owner's decisions of 2026-11-18 and 2026-11-19 (requirements R23, R24, R25, R29, R31, R32, R33, R34 and R35) and fixes every interface that Tasks 7 to 14 implement. Where a line of code or text is named, it was read on 2026-11-19.
-
-Terms: the **Status** is the Project 2 single-select field `Status`; the **Pipeline** is its single-select field `Pipeline` (`None`, `Worktree`, `Full`, `Full Submit`); the **stage** is the word the watcher derives from the Status (`research`, `spec`, `plan`, `debug`); the **level** is the launch level derived from the Pipeline (`none`, `worktree`, `full`, `full submit`). The **approval** is the issue field `Approved` set to `Yes` (R35, `docs/designs/issue-watcher.md`).
-
-## 1. What acts and what does not (R22, Task 1)
-
-Only an issue whose one live Project item has Status `Research`, `Spec`, `Plan` or `Debug` acts (`predicates.ALLOWED_STATUSES`). `Backlog`, `Ready`, `In progress`, `In review`, `Done`, an empty Status and any status added to the board later never act. **Ready triggers nothing**: no command, no launch.
-
-The Pipeline picks the level: `None` or empty is level `none`, `Worktree` is `worktree`, `Full` is `full`, `Full Submit` is `full submit`. Until the ship gate of Task 8 is opened by a reviewed commit, only level `none` launches; every other level ends `level_gated`.
-
-## 2. The decision table
-
-All four Status pipelines end at **`In review`** (owner, 2026-11-19; held in one named table in `complete.py`, Task 12). Only a `succeeded` outcome moves the Status.
-
-| Status | Command at the stage | Runs as the coordinator's worker? (level `none`) | Level `none` | Level `worktree` | Level `full` | Level `full submit` | End Status |
-|---|---|---|---|---|---|---|---|
-| Research | `/sc:research` | Yes: `src/superclaude/commands/research.md:117` has `## Unattended mode` | worker runs it unattended and reports | agent runs it, writes the report in the issue's worktree, halts, no commit | as `worktree` plus one local commit of the report on the issue branch | as `full` plus push of that branch to `origin` and `/sc:pr-submit --monitor 3` | In review |
-| Spec | `/sc:design` when the issue is well defined, else `/sc:brainstorm` with a handoff to `/sc:design` for high complexity or scope | Yes: `design.md:117` and `brainstorm.md:148` | as above | as above | as above | as above | In review |
-| Plan | `/sc:workflow` | Yes: `workflow.md:80` | as above; stops before `/sc:implement` and `/task` | as above | as above | as above | In review |
-| Debug | `/sc:troubleshoot` | Yes: `troubleshoot.md:169` | worker runs it **without `--fix`** | agent runs it **without `--fix`** (propose next steps, halt) | agent runs it **with `--fix`** (a remediation tasklist package, never an applied code change) | as `full` plus push and PR | In review |
-| Ready | none | not applicable | nothing | nothing | nothing | nothing | unchanged |
-
-None of the five commands is on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:23`: `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:spawn`, `/sc:sweep`, `/sc:swarm-wizard`, and `/sc:pr-submit` while decision D3 holds). Each has an `## Unattended mode` section at the line shown, so no alternative is needed. `/sc:pr-submit` is never a worker command: at level `full submit` the launched agent runs it in its own top-level session, as D3 allows.
-
-**Debug at level `none`.** The coordinator's worker runs `/sc:troubleshoot` without `--fix`, because a level `none` worker stops before any code change; code-affecting remediation starts only at `full` and `full submit`. The worker brief is used only at level `none`; at the other levels the launched agent runs the command from its launch prompt, so the brief has no level slot.
-
-**What `--fix` does.** `src/superclaude/commands/troubleshoot.md:54`: `--fix` offers the Tier 3 remediation chain (`/sc:workflow` produces a tasklist package; the user runs `/sc:implement`); code changes never auto-apply. At `full` the agent therefore leaves a remediation package, not a code change.
-
-## 3. The launch prompt (decision 1)
-
-The watcher sends one of these prompts to `orca agent launch --prompt`. The stage is derived from the Status read by `_revalidate`; the level from the Pipeline.
-
-| Level | Prompt for stage `research` (the others replace the last word) |
-|---|---|
-| none | `/sc:issue --claim <N> --pipeline none --stage research` |
-| worktree | `/sc:issue --claim <N> --pipeline worktree --stage research` |
-| full | `/sc:issue --claim <N> --pipeline full --stage research` |
-| full submit | `/sc:issue --claim <N> --pipeline full --submit --stage research` |
-
-Stages: `research`, `spec`, `plan`, `debug`. `--stage` is a new claim-only option of `/sc:issue` (Task 10); `--submit` stays valid only after `--pipeline full`. The launch-level guard has no prompt allow-list, so the pin is the pattern in `launch.py`, which replaces `PROMPT_PATTERN` (line 33):
-
-```
-^/sc:issue --claim [1-9][0-9]{0,8} --pipeline (?:none|worktree|full(?: --submit)?) --stage (?:research|spec|plan|debug)$
-```
-
-`build_claim_prompt` (line 84) takes the issue number, the stage and the level and raises `ValueError` for any input that does not match, so no other text reaches `--prompt`. `launch_argv` (line 95) and `retry_argv` (line 119) keep refusing a prompt that does not fullmatch the pattern. The prompt is built from the item that `_revalidate` rereads (Task 7), so a Status or Pipeline moved between examine and launch cannot launch the old command.
-
-## 4. Which session runs the Status command (decision 3)
-
-- **Level `none`.** The watcher's claim session assigns the issue, posts its two marked comments and writes `.dev/issues/<N>/issue-summary.md` and `next-steps.md`; it creates no worktree and starts no agent. The coordinator then reads the claim's stage, creates the worktree and starts one worker from the worker brief, whose `Command:` line carries the stage's command (section 7).
-- **Levels `worktree`, `full`, `full submit`.** `/sc:issue --claim` creates the worktree and launches an agent in it. The stage command enters the agent's `launch-prompt.md` (written by the claim from `templates/next-steps.md`, Task 10): its first step is the stage command in the form of the table above, its last step is writing `.dev/issues/<N>/result.md`, and it states that only the coordinator writes to an issue, a label or a Project (section 8). The agent runs the command from that prompt.
-
-## 5. How the Status and Pipeline reach the coordinator (decision 4)
-
-A `--pipeline none` claim writes no worktree record. The watcher stores the stage and the level in the claim's `.dev/issues/<N>/next-steps.md` header lines (`stage: <word>` and `level: <word>`) next to the existing summary, and the coordinator reads them there, in the checkout that ran the claim, with the `claimed` entry of `dispatch.json` read-only. The coordinator never trusts a Status it remembers: it rereads the Project item through `stage-status` at each gate, which also reads the approval and the plan reply.
-
-## 6. "Well defined" for Spec (decision 5)
-
-The claim worker that writes `issue-summary.md` judges it, from the Complexity issue field and the summary text: `Simple` or `Medium` with a stated acceptance criterion is well defined (`/sc:design`); anything else, or `Complex`, is not (`/sc:brainstorm`, with a handoff to `/sc:design` for high complexity or scope). It records the verdict and the reason in one line of `issue-summary.md` (`spec-route: design|brainstorm — <reason>`). No code judges it and no issue text reaches the brief.
-
-## 7. The worker brief (levels `none` only)
-
-`src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `brief.py` carry one row per allowed Status instead of one row per complexity. The brief's `Command:` line is the command of the Status (the table), built from a closed template; the issue number is a validated integer and the Status a closed set, so no issue text reaches the brief. The brief states that after the coordinator mirrors the Status or moves it to `In review`, the Project values have changed, so any relaunch needs a fresh approval (section 9). `brief.py` keeps the closed-set checks and refuses a bad Status, issue number or nonce with a closed reason. The Debug row at `none` has no `--fix`.
-
-## 8. The approval record (decision 6, R19, R29, R35)
-
-"Automatic approval record" of R19 means the **claim-time approval already kept in `dispatch.json`** (`approver_id`, `approval_event_id`, `approved_at`, now taken from the `Approved` field event) plus the **adoption row** (`adopt-create`). It is not the plan-hash approval row. The plan-hash row (`approval_record.py`, `record_create`) is created only from a worker's `ask` that carries the plan hash (WC-17, R29). A claim-time event is refused as plan approval in `src/superclaude/cli/issue_pipeline/stage_predicates.py` (rule `label-before-plan`, lines 161 to 170, through `stage-status`), because `approval_record.record_create` cannot tell the two events apart and is not changed. The coordinator calls `record-create` only with evidence that `stage-status` reports as accepted. Task 11 tests this where it is enforced, in `tests/issue_pipeline/test_stage_predicates.py` and `test_stage_status.py`.
-
-## 9. The completion update (R24, decision 7)
-
-Only the coordinator writes to an issue, a label or a Project item, and only under that issue's grant row (`WORKER-CONTRACT.md` lines 241 to 243 and 300). An agent launched at any level and every worker reports through its result file and never runs `issue-pipeline complete`.
-
-- **How the coordinator learns a run finished.** At level `none`: the worker's `worker_done` contract. At the other levels: the result file `.dev/issues/<N>/result.md` in the issue's worktree, noticed by the `/sc:sweep` report the coordinator already reads at each wake (WC-16).
-- **Closed format of `result.md`.** Three lines, no free text: `outcome: succeeded|failed|blocked|partial`, `artifacts: <repo-relative paths, comma separated, may be empty>`, `pull_request: <number or none>`. The coordinator reads only these three keys; nothing else of the file is posted. The run id (the approval event id) is not in the file: the agent cannot know it and must not choose it, so the coordinator takes it from the issue's entry in `dispatch.json` (Task 10 amended this from four lines).
-- **The result comment.** One comment per run, carrying the per-run marker `<!-- sc:issue:result issue=<N> run=<approval_event_id> -->` and the outcome word, the artifact paths and the pull request number. The marker never contains the claim marker. The approval event id keys it because each relaunch needs a fresh approval, so a second run has a different id; a marker already written by the coordinator's own login for the same run suppresses a second comment (idempotency).
-- **Only `succeeded` moves the Status**, with a compare-and-set: the Status moves only from `Research`, `Spec`, `Plan` or `Debug`; any other current Status (for example a person moved it to `Done`) posts the comment and returns `status_moved_by_person` without a move. A `failed`, `blocked` or `partial` outcome posts the comment only. The end Status comes from one table keyed by the allowed Status (all four `In review`), so an exception is a one-line change. The read then write is not atomic; the module says so.
-- **Effect on the approval.** The coordinator's own comment never voids an approval (comments by the watcher's own login are skipped, `predicates.py` `unchanged_since`). Its move to `In review` changes the Status value time, so it voids the approval by design (R31): a retry or relaunch needs a fresh `Approved` set after the last Project change, and `In review` fails `project_check`, so the owner moves the Status back first. The same holds for the coordinator's mirror of the Status at line 298 of the duties.
-
-## 10. The Full Submit push rule (decision 8)
-
-`WORKER-CONTRACT.md` line 245 gets this sentence in place of the current one: "At Full Submit the launched agent pushes only its own feature branch to origin and opens the pull request through /sc:pr-submit; the owner's Pipeline value plus an approval later than the last Project change is the go for that issue only. The coordinator never pushes worker commits on that basis; for every other push the rule above stands." Task 11 applies it and tests that no coordinator push grant is tied to the Pipeline.
-
-## 11. Which sessions the guard governs (decision 10)
-
-Governed means a session with a record in the launch-level store: the agents launched at `worktree`, `full` and `full submit`, and bound workers. Not governed: the watcher-launched `--pipeline none` claim session and the coordinator. The claim session's two marked comments are allowed by design; it reads untrusted issue text under the launch login. The counted marker login is the **workspace's single `gh` login**, shared by the watcher, the coordinator and launched agents; the guard (Task 13) is a text check on `gh` commands and cannot tell them apart by login, so the complete control is a token without issues or projects write for launched agents (a Coder row, Task 27).
-
-## 12. Files that change in Tasks 7 to 14 (by path)
-
-| Task | Files |
-|---|---|
-| 7 | `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/predicates.py`, and the seven test files `tests/issue_watch/test_cli.py`, `test_cli_e2e.py`, `test_crash_injection.py`, `test_cycle.py`, `test_launch.py`, `test_no_text.py`, `test_security_invariants.py` |
-| 8 | `src/superclaude/cli/issue_watch/launch.py`, `cycle.py`, `audit.py`, `tests/hooks/test_launch_level_observations.py`, `tests/issue_watch/test_cycle.py`, `test_audit.py` |
-| 9 | `src/superclaude/cli/issue_watch/predicates.py`, `cycle.py`, `cli.py`, tests under `tests/issue_watch/` |
-| 10 | `src/superclaude/commands/issue.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `refs/claim.md`, `templates/next-steps.md`, `tests/commands/test_issue_command.py`, `tests/skills/test_issue_protocol.py`, and the docs that quote the old prompt |
-| 11 | `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `brief.py`, `tests/skills/test_worker_contract.py`, `tests/issue_pipeline/test_brief.py`, `test_stage_predicates.py`, `test_stage_status.py` |
-| 12 | `src/superclaude/cli/issue_pipeline/complete.py` (new), `tests/issue_pipeline/test_complete.py` (new), `tests/issue_watch/test_security_invariants.py` |
-| 13 | `src/superclaude/hooks/scripts/launch-level-guard.sh`, `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, the guard and issue-worktree tests |
-| 14 | `src/superclaude/cli/issue_pipeline/cli.py`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/issue_pipeline/test_complete_cli.py` (new), `tests/skills/test_worker_contract.py` |
-
-## 13. Ship-gate note (Task 8)
-
-`docs/designs/sc-issue-launch-level-hook.md` line 201 limits observation item 1 to `full` and `--submit`, while `refs/claim.md` line 133 asks for an observation of item 1 before any governed claim. One boolean, `GOVERNED_LEVELS_ALLOWED`, follows the stricter text (no governed level launches until the observations pass). A per-level split stays an owner option.
diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index 99803d576..5db043156 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -963,7 +963,7 @@ The approval is the organization issue field `Approved` set to `Yes`, not a labe
 
 ### 19.5 Approval-void rule and the Task 4 observation
 
-As built (R31), an approval is void when the Status or the Pipeline value changed after it; the refusal word is the existing `edited_after_approval`. Task 4's observation of the field value times is in the plan's artifacts (`t4-updatedat-observation.md`). Owner decision R36 of 2026-11-20 withdraws R31: the amendment `.dev/releases/backlog/issue-watcher-zero-setup/amendment-r36-withdraw-r31.md` removes `value_changed_after` and its tests in a separate pass after this plan finishes. Until that pass runs, the code still voids the approval; after it, only the existing edit rule (`unchanged_since`) and the closed ship gate hold back a Pipeline raised after approval.
+Task 5 built a rule (R31) that voided an approval when the Status or the Pipeline value changed after it. Owner decision R36 of 2026-11-20 withdrew it, and the pass of `.dev/releases/backlog/issue-watcher-zero-setup/amendment-r36-withdraw-r31.md` removed it: `value_changed_after`, its two calls, its tests and the value-time reads are gone. An approval still counts after a later Status or Pipeline change. Only the edit rule (`unchanged_since`: body, comment or title edited after the approval) and the closed ship gate (`level_gated`) hold back a Pipeline raised after approval, so raise the Pipeline before setting `Approved`. The re-read before the launch still compares the examined Status and Pipeline with the re-read ones (`revalidation_failed`). Task 4's observation of the value times (`t4-updatedat-observation.md` in the plan's artifacts) is kept as history; it decides nothing now.
 
 ### 19.6 The `Coordinator` worktree, completion update and ship gate
 
@@ -994,7 +994,7 @@ Each line says how to undo it; none is needed unless the finding's change misbeh
 
 - Q-1 (writes by Full Submit agents): revert the guard and its mirror to stamp 1; Full Submit agents can then write to issues again.
 - Q-2 (ship gate): nothing to roll back; flipping the constant is the opening step, and reverting that commit closes the gate again.
-- Q-3 (the value-time rule): R36 withdraws it; see 19.5. The fallback the proposal names is a level-specific approval label.
+- Q-3 (the value-time rule): R36 withdrew it and the code is removed (19.5); nothing to roll back. Before the ship gate opens, decide whether an approval must be re-given after a Pipeline change; the fallback the proposal names is a level-specific approval label.
 - Q-4 (reread order): restore the earlier order in `_revalidate`; two reasons may then be reported for one reread.
 - Q-5 (Status move on the wrong item): remove the compare-and-set in `complete.py`; the move then trusts the first item.
 - Q-6 (per-run marker): revert to the shared marker; a second run's comment would then be suppressed.
diff --git a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
index c5a113606..3e6663f6b 100644
--- a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
+++ b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
@@ -14,7 +14,7 @@ Local commit: not authorized
 Report directory: .dev/issues/{N}/worker-{STAGE}
 Worktree: path:<existing worktree>
 Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.
-Relaunch: the coordinator's mirror of the Status, or its move to In review, changes the Project values, so a relaunch needs a fresh Approved set to Yes after the last Project change.
+Relaunch: In review fails the project check, so after the coordinator's move to In review a relaunch needs the owner to move the Status back to an allowed value.
 [marker]
 Launch marker: [sc-launch:v1:{NONCE}]
 [research]
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index ad7457975..fc068bee2 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -1022,13 +1022,6 @@ class _Cycle:
         items = self._val(
             github.project_items(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
         )
-        why = predicates.value_changed_after(
-            items,  # type: ignore[arg-type]
-            cfg.project_id,
-            approval.approved_at,  # type: ignore[arg-type]
-        )
-        if why is not None:
-            raise _Skip(why)
         why = predicates.project_check(items, cfg.project_id)  # type: ignore[arg-type]
         if why is not None:
             raise _Skip(why)
@@ -1100,13 +1093,6 @@ class _Cycle:
                 d.runner, self.budget, c.n, self._tf, reserved=True, repo=cfg.repo
             )
         )
-        why = predicates.value_changed_after(
-            items,  # type: ignore[arg-type]
-            cfg.project_id,
-            again.approved_at,  # type: ignore[arg-type]
-        )
-        if why is not None:
-            raise _Skip(why)
         if predicates.project_check(items, cfg.project_id) is not None:  # type: ignore[arg-type]
             raise _Skip("revalidation_failed")
         item = predicates.live_item(items, cfg.project_id)  # type: ignore[arg-type]
diff --git a/src/superclaude/cli/issue_watch/github.py b/src/superclaude/cli/issue_watch/github.py
index c14d1e620..295b4cb32 100644
--- a/src/superclaude/cli/issue_watch/github.py
+++ b/src/superclaude/cli/issue_watch/github.py
@@ -104,10 +104,10 @@ PROJECT_ITEMS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $
           isArchived
           project { id }
           status: fieldValueByName(name: "Status") {
-            ... on ProjectV2ItemFieldSingleSelectValue { name createdAt updatedAt }
+            ... on ProjectV2ItemFieldSingleSelectValue { name }
           }
           pipeline: fieldValueByName(name: "Pipeline") {
-            ... on ProjectV2ItemFieldSingleSelectValue { name createdAt updatedAt }
+            ... on ProjectV2ItemFieldSingleSelectValue { name }
           }
         }
         pageInfo { hasNextPage endCursor }
@@ -115,9 +115,9 @@ PROJECT_ITEMS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $
     }
   }
 }"""
-"""G6: the issue's Project items with their Status and Pipeline values and times.
+"""G6: the issue's Project items with their Status and Pipeline values.
 
-The item-level ``updatedAt`` is not read: a label or a comment may move it (R33).
+No value time is read: R36 withdrew the rule (R31) that used it.
 """
 
 APPROVAL_EVENTS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
@@ -858,15 +858,11 @@ def _project_item(node: object) -> ProjectItem:
     d = _obj(node)
     archived = d.get("isArchived")
     _check(type(archived) is bool)
-    status_name, status_at = _single_select(d.get("status"))
-    pipeline_name, pipeline_at = _single_select(d.get("pipeline"))
     return ProjectItem(
         is_archived=bool(archived),
         project_id=_text(_obj(d.get("project")).get("id")),
-        status_name=status_name,
-        pipeline_name=pipeline_name,
-        status_changed_at=status_at,
-        pipeline_changed_at=pipeline_at,
+        status_name=_single_select(d.get("status")),
+        pipeline_name=_single_select(d.get("pipeline")),
     )
 
 
@@ -919,17 +915,11 @@ def _field_event(node: object) -> LabelEvent | None:
     )
 
 
-def _single_select(value: object) -> tuple[str | None, datetime | None]:
-    """Name and change time of one single-select value (R31).
-
-    An absent value (null) has no name and no time. A present value must carry
-    parseable ``createdAt`` and ``updatedAt``; the change time is the later one.
-    """
+def _single_select(value: object) -> str | None:
+    """Name of one single-select value; an absent value (null) has no name."""
     if value is None:
-        return None, None
-    d = _obj(value)
-    changed = max(_time(d.get("createdAt")), _time(d.get("updatedAt")))
-    return _opt_text(d.get("name")), changed
+        return None
+    return _opt_text(_obj(value).get("name"))
 
 
 # --- typed reads: public API --------------------------------------------------
diff --git a/src/superclaude/cli/issue_watch/predicates.py b/src/superclaude/cli/issue_watch/predicates.py
index 908978a5d..8b92bfe4c 100644
--- a/src/superclaude/cli/issue_watch/predicates.py
+++ b/src/superclaude/cli/issue_watch/predicates.py
@@ -125,8 +125,6 @@ class ProjectItem:
     project_id: str
     status_name: str | None
     pipeline_name: str | None = None
-    status_changed_at: datetime | None = None
-    pipeline_changed_at: datetime | None = None
 
 
 @dataclass(frozen=True)
@@ -299,37 +297,6 @@ def unchanged_since(
     return None
 
 
-def value_changed_after(
-    items: Iterable[ProjectItem], project_id: str, approved_at: datetime
-) -> str | None:
-    """Return ``edited_after_approval`` when the Status or Pipeline changed since approval.
-
-    Looks at the one live item of ``project_id`` (any other shape is left to
-    ``project_check``). The later of the value times that exist counts: the
-    Status time, and the Pipeline time only when the Pipeline has a value, so an
-    empty Pipeline (the ``None`` pipeline) has no time to compare and a Pipeline
-    cleared after the approval raises no authority. An equal time counts as
-    changed, as in ``unchanged_since``; a Status name with no Status time refuses
-    (R31, R34).
-    """
-    live = [i for i in items if not i.is_archived and i.project_id == project_id]
-    if len(live) != 1:
-        return None
-    item = live[0]
-    times: list[datetime] = []
-    if item.status_name is not None:
-        if item.status_changed_at is None:
-            return "edited_after_approval"
-        times.append(item.status_changed_at)
-    if item.pipeline_name is not None:
-        if item.pipeline_changed_at is None:
-            return "edited_after_approval"
-        times.append(item.pipeline_changed_at)
-    if times and max(times) >= approved_at:
-        return "edited_after_approval"
-    return None
-
-
 ALLOWED_STATUSES: tuple[str, ...] = ("Research", "Spec", "Plan", "Debug")
 
 
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 07066a99d..51e71af55 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -242,7 +242,7 @@ A WC-3 re-invocation keeps every token of the `Command:` line and only adds the
 - Every such action targets the repo the issue belongs to (`IronbellyOrg/IronClaude` for this repository): never the SuperClaude upstream, and never through Orca's issue or PR linking while Orca records the project as the upstream.
 - Progress posts (issue comments, project fields) are such actions, made from contracts the coordinator has read; workers report progress only through heartbeats and `worker_done` (WC-5, WC-10).
 - PRs go only through `/sc:pr-submit --monitor 3`, run in an ordinary top-level session as decision D3 states, never as a worker.
-- Before any push that would publish worker commits the person has not seen, the coordinator shows them to the person and pushes only on the person's go; no earlier pre-authorization waives this. At Full Submit the launched agent pushes only its own feature branch to origin and opens the pull request through /sc:pr-submit; the owner's Pipeline value plus an approval later than the last Project change is the go for that issue only. The coordinator never pushes worker commits on that basis; for every other push the rule above stands. A commit grant covers one Task and ends at that Task's `worker_done`.
+- Before any push that would publish worker commits the person has not seen, the coordinator shows them to the person and pushes only on the person's go; no earlier pre-authorization waives this. At Full Submit the launched agent pushes only its own feature branch to origin and opens the pull request through /sc:pr-submit; the owner's Pipeline value plus an approval in the `Approved` field is the go for that issue only. The coordinator never pushes worker commits on that basis; for every other push the rule above stands. A commit grant covers one Task and ends at that Task's `worker_done`.
 - The coordinator commits or merges in a worktree only when no worker runs there and no `/sc:implement` Task there is frozen (below). It compares `git status --porcelain` with the settled contracts and reports unlisted paths, stages explicit paths plus `.dev/tasks` at every commit and again at the end of the run, which satisfies the repo's always-staged rule for worker sessions, commits with `git commit --only -- <paths>`, treats "nothing to commit" as success, and stops and reports on any hook rewrite, hook failure or conflict, never `--no-verify`.
 - The plan or brief records who owns each PR.
 
@@ -293,7 +293,7 @@ The coordinator keeps watching its Run until every Task it created is settled an
 These duties apply only to an issue that the issue watcher claimed with `/sc:issue --claim <N> --pipeline <level> --stage <stage>` (any level) and that this coordinator now owns. One person-opened coordinator owns every watcher-claimed issue on the host; nothing starts while it is down. The CLI verbs named here are the `superclaude issue-pipeline` group.
 
 - **Adopt from sources that exist after a `--pipeline none` claim.** Such a claim creates no worktree and writes no worktree record, so the coordinator reads only the watcher store's `claimed` entry in `dispatch.json` (read-only) and `.dev/issues/<N>/issue-summary.md` and `next-steps.md` in the checkout that ran the claim. The claim's stage and level are the `Stage:` and `Level:` lines of `next-steps.md`. The coordinator never trusts a Status it remembers: it rereads the Project item through `stage-status --repo <the issue's repo>` at each gate.
-- **Status to command (level `none` only).** The coordinator starts a worker only for a `none` claim, and the brief it passes to `worker-start --spec` is built by `superclaude.cli.issue_pipeline.brief` with one row per Status: Research runs `/sc:research`; Spec runs `/sc:design` when `issue-summary.md` has `spec-route: design` and `/sc:brainstorm` (with `--handoff design`) when it has `spec-route: brainstorm`; Plan runs `/sc:workflow` and stops before `/sc:implement` and `/task`; Debug runs `/sc:troubleshoot` without `--fix`. Ready, Backlog, In progress, In review and Done start nothing. Claims at the other levels (`worktree`, `full`, `full submit`) launch their own agent, which runs the stage command from its launch prompt; the coordinator starts no worker for them and no brief has a level slot. After the coordinator mirrors the Status or moves it to In review, the Project values have changed, so any relaunch needs a fresh `Approved` field set to Yes after the last Project change.
+- **Status to command (level `none` only).** The coordinator starts a worker only for a `none` claim, and the brief it passes to `worker-start --spec` is built by `superclaude.cli.issue_pipeline.brief` with one row per Status: Research runs `/sc:research`; Spec runs `/sc:design` when `issue-summary.md` has `spec-route: design` and `/sc:brainstorm` (with `--handoff design`) when it has `spec-route: brainstorm`; Plan runs `/sc:workflow` and stops before `/sc:implement` and `/task`; Debug runs `/sc:troubleshoot` without `--fix`. Ready, Backlog, In progress, In review and Done start nothing. Claims at the other levels (`worktree`, `full`, `full submit`) launch their own agent, which runs the stage command from its launch prompt; the coordinator starts no worker for them and no brief has a level slot. After the coordinator mirrors the Status or moves it to In review, the Project values have changed, so a relaunch needs the owner to move the Status back to an allowed value, because In review fails the project check.
 - **Reserve before starting.** Create the adoption row (`adopt-create`) before `worker-start`; only a `created` result may start a worker. Mark the row `started` with the Dispatch id (`adopt-mark`) when `worker-start` returns ready, and `uncertain` when it does not. Never start again for an `uncertain` row: settle it by reading `worker-list`.
 - **Worktree, then worker.** Run the existing worktree step of the installed `sc-issue-protocol` skill (the script orca_worktree.py, subcommand worktree, with `--repo <R> --number <N> --base origin/<B> --source <the claim's issue folder>`), which creates or reuses the worktree with no agent, then run `worker-start --worktree path:<exact path it printed> --agent claude --spec <the worker brief for the issue>` straight after it.
 - **Plan approval.** The worker asks once with the plan path, file list and plan hash. Post the plan reply with the hash and file list and mention the assignee, then read GitHub through `stage-status --repo <the issue's repo>` at each gate or wake. The automatic approval record is the claim-time approval kept in `dispatch.json` plus the adoption row; it is never the plan-hash row, and `stage-status` refuses a claim-time approval dated before the plan reply (`label-before-plan`). Create the plan-hash approval row (`record-create`) only when the worker's `ask` carries the plan hash and `stage-status` reports the approval as accepted. On approval write the row, then `reply` with `approved <record-id> plan-sha256=<hash>`, then mirror the label and Status; mark the row `instructed` and then, from the worker's ack, `acked` (`record-mark`).
diff --git a/tests/issue_pipeline/test_brief.py b/tests/issue_pipeline/test_brief.py
index 0de6af774..e84ddf0f0 100644
--- a/tests/issue_pipeline/test_brief.py
+++ b/tests/issue_pipeline/test_brief.py
@@ -26,7 +26,7 @@ Local commit: not authorized
 Report directory: .dev/issues/452/worker-{stage}
 Worktree: path:<existing worktree>
 Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.
-Relaunch: the coordinator's mirror of the Status, or its move to In review, changes the Project values, so a relaunch needs a fresh Approved set to Yes after the last Project change.
+Relaunch: In review fails the project check, so after the coordinator's move to In review a relaunch needs the owner to move the Status back to an allowed value.
 """
 S = '"issue 452 @.dev/issues/452/issue-summary.md"'
 D = ".dev/issues/452"
@@ -234,11 +234,11 @@ def test_the_brief_has_no_level_slot() -> None:
     assert "--pipeline" not in brief.build(452, "plan")
 
 
-def test_the_brief_says_a_relaunch_needs_a_fresh_approval() -> None:
+def test_the_brief_says_a_relaunch_needs_the_status_moved_back() -> None:
     lines = brief.build(452, "plan").splitlines()
     relaunch = [line for line in lines if line.startswith("Relaunch:")]
     assert len(relaunch) == 1
-    assert "In review" in relaunch[0] and "fresh Approved set to Yes" in relaunch[0]
+    assert "In review" in relaunch[0] and "move the Status back" in relaunch[0]
     assert lines.index(relaunch[0]) < next(
         i for i, line in enumerate(lines) if line.startswith("Command:")
     )
diff --git a/tests/issue_watch/conftest.py b/tests/issue_watch/conftest.py
index 2ea53d8c9..868fef43b 100644
--- a/tests/issue_watch/conftest.py
+++ b/tests/issue_watch/conftest.py
@@ -330,14 +330,6 @@ def _stamp(value: object) -> object:
     return format_utc(value) if isinstance(value, datetime) else value
 
 
-def _value_times(at: object) -> dict:
-    """``createdAt`` and ``updatedAt`` of a Project field value set to ``at`` (R31).
-
-    ``None`` keeps the fixture's own times.
-    """
-    return {} if at is None else {"createdAt": _stamp(at), "updatedAt": _stamp(at)}
-
-
 def _stamped(item: dict) -> dict:
     return {key: _stamp(value) for key, value in item.items()}
 
@@ -946,14 +938,12 @@ class GhWorld:
                 else {
                     **template["status"],
                     "name": spec.get("status", "Research"),
-                    **_value_times(spec.get("status_at")),
                 },
                 "pipeline": None
                 if spec.get("pipeline") is None
                 else {
                     **template["pipeline"],
                     "name": spec["pipeline"],
-                    **_value_times(spec.get("pipeline_at")),
                 },
             }
             for spec in ([{}] if specs is None else specs)
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index d636d13d7..6efb47782 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -2776,67 +2776,6 @@ def test_an_unreadable_issue_skips_and_the_next_one_is_still_examined__fr007_fr0
     )
 
 
-def test_a_pipeline_raised_after_the_approval_is_edited_after_approval__r31(
-    tmp_path, tmp_state, gh_world
-):
-    """R31: Pipeline None to Full Submit after the approval voids it; no launch."""
-    world = gh_world()
-    world.issue(
-        9,
-        items=[
-            {
-                "pipeline": "Full Submit",
-                "pipeline_at": T_APPROVED + timedelta(minutes=1),
-            }
-        ],
-    )
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "edited_after_approval")]
-    assert deps.launcher.calls == []
-    assert not _probed(world)
-
-
-def test_a_pipeline_raised_between_examine_and_launch_is_edited_after_approval__r31(
-    tmp_path, tmp_state, gh_world
-):
-    world = gh_world()
-    world.issue(9)
-    raised = [
-        {"pipeline": "Full Submit", "pipeline_at": T_APPROVED + timedelta(minutes=1)}
-    ]
-    _on_nth(world, "items", 9, 2, lambda: world.update(9, items=raised))
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "edited_after_approval")]
-    assert deps.launcher.calls == []
-    assert tmp_state.load().entries == {}
-
-
-def test_a_status_changed_after_the_approval_is_edited_after_approval__r31(
-    tmp_path, tmp_state, gh_world
-):
-    world = gh_world()
-    world.issue(
-        9, items=[{"status": "Debug", "status_at": T_APPROVED + timedelta(seconds=1)}]
-    )
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "edited_after_approval")]
-    assert deps.launcher.calls == []
-
-
-def test_an_empty_pipeline_with_a_status_before_the_approval_launches_none__r34(
-    tmp_path, tmp_state, gh_world
-):
-    world = gh_world()
-    world.issue(
-        9, items=[{"status": "Plan", "status_at": T_APPROVED - timedelta(hours=1)}]
-    )
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
-    assert [c[2] for c in deps.launcher.calls] == [
-        "/sc:issue --claim 9 --pipeline none --stage plan"
-    ]
-
-
 @pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Debug"])
 def test_the_prompt_sent_names_the_stage_of_the_issues_status__r23(
     tmp_path, tmp_state, gh_world, status
@@ -2922,7 +2861,7 @@ def test_a_launch_keeps_its_prompt_for_the_status_retry_command__r23(
 def test_a_status_or_pipeline_moved_between_examine_and_launch_fails__r27(
     tmp_path, tmp_state, gh_world, examined, reread, monkeypatch
 ):
-    """Every value time stays before the approval, so only the comparison refuses."""
+    """The examined Status and Pipeline must equal the re-read ones."""
     monkeypatch.setattr(cycle.launch, "GOVERNED_LEVELS_ALLOWED", True)  # gate open
     world = gh_world()
     world.issue(9, items=examined)
@@ -2933,22 +2872,6 @@ def test_a_status_or_pipeline_moved_between_examine_and_launch_fails__r27(
     assert tmp_state.load().entries == {}
 
 
-def test_a_pipeline_lowered_with_a_time_after_the_approval_is_edited__r27_r31(
-    tmp_path, tmp_state, gh_world, monkeypatch
-):
-    """The overlap case: the value-time rule wins over the comparison."""
-    monkeypatch.setattr(cycle.launch, "GOVERNED_LEVELS_ALLOWED", True)  # gate open
-    world = gh_world()
-    world.issue(9, items=[{"pipeline": "Full Submit"}])
-    lowered = [
-        {"pipeline": "Worktree", "pipeline_at": T_APPROVED + timedelta(minutes=1)}
-    ]
-    _on_nth(world, "items", 9, 2, lambda: world.update(9, items=lowered))
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "edited_after_approval")]
-    assert deps.launcher.calls == []
-
-
 def test_a_launch_account_approval_launches_by_default__r33(
     tmp_path, tmp_state, gh_world
 ):
diff --git a/tests/issue_watch/test_github.py b/tests/issue_watch/test_github.py
index 3b9839cf9..5dc22759d 100644
--- a/tests/issue_watch/test_github.py
+++ b/tests/issue_watch/test_github.py
@@ -71,10 +71,10 @@ PROJECT_ITEMS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $
           isArchived
           project { id }
           status: fieldValueByName(name: "Status") {
-            ... on ProjectV2ItemFieldSingleSelectValue { name createdAt updatedAt }
+            ... on ProjectV2ItemFieldSingleSelectValue { name }
           }
           pipeline: fieldValueByName(name: "Pipeline") {
-            ... on ProjectV2ItemFieldSingleSelectValue { name createdAt updatedAt }
+            ... on ProjectV2ItemFieldSingleSelectValue { name }
           }
         }
         pageInfo { hasNextPage endCursor }
@@ -378,7 +378,7 @@ def test_graphql_constants_equal_the_literal_drafts__df14() -> None:
                 "project { id }",
                 'status: fieldValueByName(name: "Status")',
                 'pipeline: fieldValueByName(name: "Pipeline")',
-                "ProjectV2ItemFieldSingleSelectValue { name createdAt updatedAt }",
+                "ProjectV2ItemFieldSingleSelectValue { name }",
                 "pageInfo { hasNextPage endCursor }",
             ],
         ),
@@ -685,8 +685,6 @@ def test_every_assumed_shape_fixture_is_read_by_a_test__df32() -> None:
 
 STAMP = "2026-11-07T10:00:00Z"
 STAMPED = datetime(2026, 11, 7, 10, 0, 0, tzinfo=timezone.utc)
-LATER = "2026-11-08T10:00:00Z"
-LATER_AT = datetime(2026, 11, 8, 10, 0, 0, tzinfo=timezone.utc)
 
 
 def timeout() -> float:
@@ -1137,7 +1135,7 @@ def test_project_items_has_next_page_then_false_reads_both_pages__fr007(
     got = github.project_items(runner, github.CallBudget(), 42, timeout)
     assert (got.reason, got.kind) == (None, "ok")
     assert got.value == (
-        ProjectItem(False, "PVT_1", "Research", None, STAMPED, None),
+        ProjectItem(False, "PVT_1", "Research", None),
         ProjectItem(True, "PVT_1", None),
     )
     assert [c[0] for c in runner.calls] == [
@@ -1575,22 +1573,19 @@ def test_project_items_reads_the_graphql_project_fixture__fr007(fake_runner) ->
             "PVT_test_project_0001",
             "Research",
             "Worktree",
-            datetime(2026, 1, 2, tzinfo=timezone.utc),
-            datetime(2026, 1, 3, tzinfo=timezone.utc),
         ),
     )
     assert re.fullmatch(r"PVT_[A-Za-z0-9_-]{1,64}", got.value[0].project_id)
 
 
-def test_project_item_with_a_pipeline_value_keeps_name_and_later_time__r31(
+def test_project_item_with_a_pipeline_value_keeps_its_name(
     fake_runner,
 ) -> None:
-    pipeline = {"name": "Full Submit", "createdAt": STAMP, "updatedAt": LATER}
-    replies = [project_page([item_node(pipeline=pipeline)])]
+    replies = [project_page([item_node(pipeline={"name": "Full Submit"})])]
     runner = fake_runner(cursor_script(github.argv_project_items, replies))
     got = github.project_items(runner, github.CallBudget(), 42, timeout)
     (only,) = got.value
-    assert (only.pipeline_name, only.pipeline_changed_at) == ("Full Submit", LATER_AT)
+    assert only.pipeline_name == "Full Submit"
 
 
 def test_project_item_with_a_null_pipeline_is_none_not_an_error__r34(
@@ -1601,7 +1596,7 @@ def test_project_item_with_a_null_pipeline_is_none_not_an_error__r34(
     got = github.project_items(runner, github.CallBudget(), 42, timeout)
     assert got.reason is None
     (only,) = got.value
-    assert (only.pipeline_name, only.pipeline_changed_at) == (None, None)
+    assert only.pipeline_name is None
 
 
 # --- G8: the Approved issue field events (R35) ---------------------------------
@@ -1714,25 +1709,6 @@ def test_reread_projection_shows_an_approved_yes_field_as_the_pseudo_label__r35(
     assert '.single_select_option.name == "Yes"' in github.REREAD_JQ
 
 
-@pytest.mark.parametrize(
-    "over",
-    [
-        {"status": {"name": "Research", "updatedAt": STAMP}},
-        {"status": {"name": "Research", "createdAt": STAMP}},
-        {"status": {"name": "Research", "createdAt": "x", "updatedAt": STAMP}},
-        {"pipeline": {"name": "Full", "createdAt": STAMP}},
-        {"pipeline": {"name": "Full", "createdAt": STAMP, "updatedAt": 5}},
-    ],
-)
-def test_project_item_value_without_a_parseable_time_is_unreadable__r31(
-    fake_runner, over: dict
-) -> None:
-    replies = [project_page([item_node(**over)])]
-    runner = fake_runner(cursor_script(github.argv_project_items, replies))
-    got = github.project_items(runner, github.CallBudget(), 42, timeout)
-    assert (got.value, got.reason) == (None, "project_unreadable")
-
-
 # --- A-3: fixtures for the replies that had none ---------------------------------
 
 
diff --git a/tests/issue_watch/test_predicates.py b/tests/issue_watch/test_predicates.py
index 4b1a6846c..ff8fd7dfd 100644
--- a/tests/issue_watch/test_predicates.py
+++ b/tests/issue_watch/test_predicates.py
@@ -29,7 +29,6 @@ from superclaude.cli.issue_watch.predicates import (
     unchanged_since,
     valid_issue_number,
     valid_operation_id,
-    value_changed_after,
 )
 
 T0 = datetime(2026, 11, 1, 12, 0, 0, tzinfo=timezone.utc)
@@ -507,86 +506,6 @@ def test_fr007_project_mismatch_rows(items) -> None:
     assert project_check(items, PROJECT_ID) == "project_mismatch"
 
 
-# --- value_changed_after (R31, R34) ---------------------------------------------
-
-APPROVED_AT = at(1000)
-
-
-def timed(
-    *,
-    status_at: datetime | None = at(100),
-    pipeline: str | None = None,
-    pipeline_at: datetime | None = None,
-    status: str | None = "Research",
-) -> list[ProjectItem]:
-    return [
-        ProjectItem(
-            is_archived=False,
-            project_id=PROJECT_ID,
-            status_name=status,
-            pipeline_name=pipeline,
-            status_changed_at=status_at,
-            pipeline_changed_at=pipeline_at,
-        )
-    ]
-
-
-@pytest.mark.parametrize(
-    ("items", "expected"),
-    [
-        pytest.param(timed(), None, id="status-before-approval-passes"),
-        pytest.param(timed(status_at=at(1000 - 3600)), None, id="an-hour-older-passes"),
-        pytest.param(
-            timed(status_at=APPROVED_AT),
-            "edited_after_approval",
-            id="status-at-the-same-instant",
-        ),
-        pytest.param(
-            timed(status_at=at(1001)),
-            "edited_after_approval",
-            id="status-after-approval",
-        ),
-        pytest.param(
-            timed(status_at=None),
-            "edited_after_approval",
-            id="status-name-without-a-time",
-        ),
-        pytest.param(
-            timed(pipeline="Worktree", pipeline_at=at(200)),
-            None,
-            id="both-before-passes",
-        ),
-        pytest.param(
-            timed(pipeline="Full Submit", pipeline_at=at(1500)),
-            "edited_after_approval",
-            id="pipeline-changed-after-approval",
-        ),
-        pytest.param(
-            timed(pipeline="Full", pipeline_at=None),
-            "edited_after_approval",
-            id="pipeline-name-without-a-time",
-        ),
-        pytest.param(
-            timed(pipeline=None, pipeline_at=None), None, id="empty-pipeline-passes"
-        ),
-    ],
-)
-def test_r31_value_times_after_the_approval_void_it(items, expected) -> None:
-    assert value_changed_after(items, PROJECT_ID, APPROVED_AT) == expected
-
-
-def test_r34_a_pipeline_cleared_after_the_approval_launches_at_none() -> None:
-    """A cleared Pipeline has no value and no time; the Status time before approval stands."""
-    items = timed(status_at=at(100), pipeline=None, pipeline_at=None)
-    assert value_changed_after(items, PROJECT_ID, APPROVED_AT) is None
-
-
-def test_r31_other_item_shapes_are_left_to_project_check() -> None:
-    assert value_changed_after([], PROJECT_ID, APPROVED_AT) is None
-    two = timed(status_at=at(5000)) + timed(status_at=at(5000))
-    assert value_changed_after(two, PROJECT_ID, APPROVED_AT) is None
-
-
 def test_fr007_archived_item_does_not_count_toward_the_one() -> None:
     """FR-007: an archived duplicate is ignored, so one live item still passes."""
     assert project_check([item(archived=True), item()], PROJECT_ID) is None
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index b26181447..1de7c3cca 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -3406,7 +3406,7 @@ def test_the_push_rule_names_full_submit_and_grants_the_coordinator_nothing_on_t
     assert (
         "At Full Submit the launched agent pushes only its own feature branch to origin "
         "and opens the pull request through /sc:pr-submit; the owner's Pipeline value "
-        "plus an approval later than the last Project change is the go for that issue "
+        "plus an approval in the `Approved` field is the go for that issue "
         "only. The coordinator never pushes worker commits on that basis; for every "
         "other push the rule above stands."
     ) in section
@@ -3445,7 +3445,7 @@ def test_the_duties_name_the_status_to_command_table_and_the_brief_at_level_none
     ):
         assert command in duties, command
     assert "level `none` only" in duties and "no brief has a level slot" in duties
-    assert "needs a fresh `Approved` field set to Yes" in duties
+    assert "needs the owner to move the Status back to an allowed value" in duties
 
 
 def test_the_duties_read_the_status_through_stage_status_with_the_issues_repo():
diff --git a/docs/designs/issue-watcher-status-pipelines.md b/docs/designs/issue-watcher-status-pipelines.md
new file mode 100644
index 000000000..53c7bd9d6
--- /dev/null
+++ b/docs/designs/issue-watcher-status-pipelines.md
@@ -0,0 +1,104 @@
+# Issue watcher: per-status commands, launch levels and completion
+
+**Status:** design note, decided 2026-11-19 (Task 6 of the zero-setup plan `TASK-WF-requirements-20261119-143917-2`). It records the owner's decisions of 2026-11-18 and 2026-11-19 (requirements R23, R24, R25, R29, R31, R32, R33, R34 and R35) and fixes every interface that Tasks 7 to 14 implement. Where a line of code or text is named, it was read on 2026-11-19.
+
+Terms: the **Status** is the Project 2 single-select field `Status`; the **Pipeline** is its single-select field `Pipeline` (`None`, `Worktree`, `Full`, `Full Submit`); the **stage** is the word the watcher derives from the Status (`research`, `spec`, `plan`, `debug`); the **level** is the launch level derived from the Pipeline (`none`, `worktree`, `full`, `full submit`). The **approval** is the issue field `Approved` set to `Yes` (R35, `docs/designs/issue-watcher.md`).
+
+## 1. What acts and what does not (R22, Task 1)
+
+Only an issue whose one live Project item has Status `Research`, `Spec`, `Plan` or `Debug` acts (`predicates.ALLOWED_STATUSES`). `Backlog`, `Ready`, `In progress`, `In review`, `Done`, an empty Status and any status added to the board later never act. **Ready triggers nothing**: no command, no launch.
+
+The Pipeline picks the level: `None` or empty is level `none`, `Worktree` is `worktree`, `Full` is `full`, `Full Submit` is `full submit`. Until the ship gate of Task 8 is opened by a reviewed commit, only level `none` launches; every other level ends `level_gated`.
+
+## 2. The decision table
+
+All four Status pipelines end at **`In review`** (owner, 2026-11-19; held in one named table in `complete.py`, Task 12). Only a `succeeded` outcome moves the Status.
+
+| Status | Command at the stage | Runs as the coordinator's worker? (level `none`) | Level `none` | Level `worktree` | Level `full` | Level `full submit` | End Status |
+|---|---|---|---|---|---|---|---|
+| Research | `/sc:research` | Yes: `src/superclaude/commands/research.md:117` has `## Unattended mode` | worker runs it unattended and reports | agent runs it, writes the report in the issue's worktree, halts, no commit | as `worktree` plus one local commit of the report on the issue branch | as `full` plus push of that branch to `origin` and `/sc:pr-submit --monitor 3` | In review |
+| Spec | `/sc:design` when the issue is well defined, else `/sc:brainstorm` with a handoff to `/sc:design` for high complexity or scope | Yes: `design.md:117` and `brainstorm.md:148` | as above | as above | as above | as above | In review |
+| Plan | `/sc:workflow` | Yes: `workflow.md:80` | as above; stops before `/sc:implement` and `/task` | as above | as above | as above | In review |
+| Debug | `/sc:troubleshoot` | Yes: `troubleshoot.md:169` | worker runs it **without `--fix`** | agent runs it **without `--fix`** (propose next steps, halt) | agent runs it **with `--fix`** (a remediation tasklist package, never an applied code change) | as `full` plus push and PR | In review |
+| Ready | none | not applicable | nothing | nothing | nothing | nothing | unchanged |
+
+None of the five commands is on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:23`: `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:spawn`, `/sc:sweep`, `/sc:swarm-wizard`, and `/sc:pr-submit` while decision D3 holds). Each has an `## Unattended mode` section at the line shown, so no alternative is needed. `/sc:pr-submit` is never a worker command: at level `full submit` the launched agent runs it in its own top-level session, as D3 allows.
+
+**Debug at level `none`.** The coordinator's worker runs `/sc:troubleshoot` without `--fix`, because a level `none` worker stops before any code change; code-affecting remediation starts only at `full` and `full submit`. The worker brief is used only at level `none`; at the other levels the launched agent runs the command from its launch prompt, so the brief has no level slot.
+
+**What `--fix` does.** `src/superclaude/commands/troubleshoot.md:54`: `--fix` offers the Tier 3 remediation chain (`/sc:workflow` produces a tasklist package; the user runs `/sc:implement`); code changes never auto-apply. At `full` the agent therefore leaves a remediation package, not a code change.
+
+## 3. The launch prompt (decision 1)
+
+The watcher sends one of these prompts to `orca agent launch --prompt`. The stage is derived from the Status read by `_revalidate`; the level from the Pipeline.
+
+| Level | Prompt for stage `research` (the others replace the last word) |
+|---|---|
+| none | `/sc:issue --claim <N> --pipeline none --stage research` |
+| worktree | `/sc:issue --claim <N> --pipeline worktree --stage research` |
+| full | `/sc:issue --claim <N> --pipeline full --stage research` |
+| full submit | `/sc:issue --claim <N> --pipeline full --submit --stage research` |
+
+Stages: `research`, `spec`, `plan`, `debug`. `--stage` is a new claim-only option of `/sc:issue` (Task 10); `--submit` stays valid only after `--pipeline full`. The launch-level guard has no prompt allow-list, so the pin is the pattern in `launch.py`, which replaces `PROMPT_PATTERN` (line 33):
+
+```
+^/sc:issue --claim [1-9][0-9]{0,8} --pipeline (?:none|worktree|full(?: --submit)?) --stage (?:research|spec|plan|debug)$
+```
+
+`build_claim_prompt` (line 84) takes the issue number, the stage and the level and raises `ValueError` for any input that does not match, so no other text reaches `--prompt`. `launch_argv` (line 95) and `retry_argv` (line 119) keep refusing a prompt that does not fullmatch the pattern. The prompt is built from the item that `_revalidate` rereads (Task 7), so a Status or Pipeline moved between examine and launch cannot launch the old command.
+
+## 4. Which session runs the Status command (decision 3)
+
+- **Level `none`.** The watcher's claim session assigns the issue, posts its two marked comments and writes `.dev/issues/<N>/issue-summary.md` and `next-steps.md`; it creates no worktree and starts no agent. The coordinator then reads the claim's stage, creates the worktree and starts one worker from the worker brief, whose `Command:` line carries the stage's command (section 7).
+- **Levels `worktree`, `full`, `full submit`.** `/sc:issue --claim` creates the worktree and launches an agent in it. The stage command enters the agent's `launch-prompt.md` (written by the claim from `templates/next-steps.md`, Task 10): its first step is the stage command in the form of the table above, its last step is writing `.dev/issues/<N>/result.md`, and it states that only the coordinator writes to an issue, a label or a Project (section 8). The agent runs the command from that prompt.
+
+## 5. How the Status and Pipeline reach the coordinator (decision 4)
+
+A `--pipeline none` claim writes no worktree record. The watcher stores the stage and the level in the claim's `.dev/issues/<N>/next-steps.md` header lines (`stage: <word>` and `level: <word>`) next to the existing summary, and the coordinator reads them there, in the checkout that ran the claim, with the `claimed` entry of `dispatch.json` read-only. The coordinator never trusts a Status it remembers: it rereads the Project item through `stage-status` at each gate, which also reads the approval and the plan reply.
+
+## 6. "Well defined" for Spec (decision 5)
+
+The claim worker that writes `issue-summary.md` judges it, from the Complexity issue field and the summary text: `Simple` or `Medium` with a stated acceptance criterion is well defined (`/sc:design`); anything else, or `Complex`, is not (`/sc:brainstorm`, with a handoff to `/sc:design` for high complexity or scope). It records the verdict and the reason in one line of `issue-summary.md` (`spec-route: design|brainstorm — <reason>`). No code judges it and no issue text reaches the brief.
+
+## 7. The worker brief (levels `none` only)
+
+`src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `brief.py` carry one row per allowed Status instead of one row per complexity. The brief's `Command:` line is the command of the Status (the table), built from a closed template; the issue number is a validated integer and the Status a closed set, so no issue text reaches the brief. The brief states that `In review` fails the project check, so after the coordinator's move to `In review` a relaunch needs the owner to move the Status back to an allowed value (section 9). `brief.py` keeps the closed-set checks and refuses a bad Status, issue number or nonce with a closed reason. The Debug row at `none` has no `--fix`.
+
+## 8. The approval record (decision 6, R19, R29, R35)
+
+"Automatic approval record" of R19 means the **claim-time approval already kept in `dispatch.json`** (`approver_id`, `approval_event_id`, `approved_at`, now taken from the `Approved` field event) plus the **adoption row** (`adopt-create`). It is not the plan-hash approval row. The plan-hash row (`approval_record.py`, `record_create`) is created only from a worker's `ask` that carries the plan hash (WC-17, R29). A claim-time event is refused as plan approval in `src/superclaude/cli/issue_pipeline/stage_predicates.py` (rule `label-before-plan`, lines 161 to 170, through `stage-status`), because `approval_record.record_create` cannot tell the two events apart and is not changed. The coordinator calls `record-create` only with evidence that `stage-status` reports as accepted. Task 11 tests this where it is enforced, in `tests/issue_pipeline/test_stage_predicates.py` and `test_stage_status.py`.
+
+## 9. The completion update (R24, decision 7)
+
+Only the coordinator writes to an issue, a label or a Project item, and only under that issue's grant row (`WORKER-CONTRACT.md` lines 241 to 243 and 300). An agent launched at any level and every worker reports through its result file and never runs `issue-pipeline complete`.
+
+- **How the coordinator learns a run finished.** At level `none`: the worker's `worker_done` contract. At the other levels: the result file `.dev/issues/<N>/result.md` in the issue's worktree, noticed by the `/sc:sweep` report the coordinator already reads at each wake (WC-16).
+- **Closed format of `result.md`.** Three lines, no free text: `outcome: succeeded|failed|blocked|partial`, `artifacts: <repo-relative paths, comma separated, may be empty>`, `pull_request: <number or none>`. The coordinator reads only these three keys; nothing else of the file is posted. The run id (the approval event id) is not in the file: the agent cannot know it and must not choose it, so the coordinator takes it from the issue's entry in `dispatch.json` (Task 10 amended this from four lines).
+- **The result comment.** One comment per run, carrying the per-run marker `<!-- sc:issue:result issue=<N> run=<approval_event_id> -->` and the outcome word, the artifact paths and the pull request number. The marker never contains the claim marker. The approval event id keys it, so a run started on a later approval has a different id; a marker already written by the coordinator's own login for the same run suppresses a second comment (idempotency).
+- **Only `succeeded` moves the Status**, with a compare-and-set: the Status moves only from `Research`, `Spec`, `Plan` or `Debug`; any other current Status (for example a person moved it to `Done`) posts the comment and returns `status_moved_by_person` without a move. A `failed`, `blocked` or `partial` outcome posts the comment only. The end Status comes from one table keyed by the allowed Status (all four `In review`), so an exception is a one-line change. The read then write is not atomic; the module says so.
+- **Effect on the approval.** The coordinator's own comment never voids an approval (comments by the watcher's own login are skipped, `predicates.py` `unchanged_since`). Its move to `In review` no longer voids the approval (R36 withdrew R31, 2026-11-20); `In review` still fails `project_check`, so a relaunch needs the owner to move the Status back to an allowed value. The same holds for the coordinator's mirror of the Status at line 298 of the duties.
+
+## 10. The Full Submit push rule (decision 8)
+
+`WORKER-CONTRACT.md` line 245 gets this sentence in place of the current one: "At Full Submit the launched agent pushes only its own feature branch to origin and opens the pull request through /sc:pr-submit; the owner's Pipeline value plus an approval in the `Approved` field is the go for that issue only. The coordinator never pushes worker commits on that basis; for every other push the rule above stands." Task 11 applies it and tests that no coordinator push grant is tied to the Pipeline.
+
+## 11. Which sessions the guard governs (decision 10)
+
+Governed means a session with a record in the launch-level store: the agents launched at `worktree`, `full` and `full submit`, and bound workers. Not governed: the watcher-launched `--pipeline none` claim session and the coordinator. The claim session's two marked comments are allowed by design; it reads untrusted issue text under the launch login. The counted marker login is the **workspace's single `gh` login**, shared by the watcher, the coordinator and launched agents; the guard (Task 13) is a text check on `gh` commands and cannot tell them apart by login, so the complete control is a token without issues or projects write for launched agents (a Coder row, Task 27).
+
+## 12. Files that change in Tasks 7 to 14 (by path)
+
+| Task | Files |
+|---|---|
+| 7 | `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/predicates.py`, and the seven test files `tests/issue_watch/test_cli.py`, `test_cli_e2e.py`, `test_crash_injection.py`, `test_cycle.py`, `test_launch.py`, `test_no_text.py`, `test_security_invariants.py` |
+| 8 | `src/superclaude/cli/issue_watch/launch.py`, `cycle.py`, `audit.py`, `tests/hooks/test_launch_level_observations.py`, `tests/issue_watch/test_cycle.py`, `test_audit.py` |
+| 9 | `src/superclaude/cli/issue_watch/predicates.py`, `cycle.py`, `cli.py`, tests under `tests/issue_watch/` |
+| 10 | `src/superclaude/commands/issue.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `refs/claim.md`, `templates/next-steps.md`, `tests/commands/test_issue_command.py`, `tests/skills/test_issue_protocol.py`, and the docs that quote the old prompt |
+| 11 | `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `brief.py`, `tests/skills/test_worker_contract.py`, `tests/issue_pipeline/test_brief.py`, `test_stage_predicates.py`, `test_stage_status.py` |
+| 12 | `src/superclaude/cli/issue_pipeline/complete.py` (new), `tests/issue_pipeline/test_complete.py` (new), `tests/issue_watch/test_security_invariants.py` |
+| 13 | `src/superclaude/hooks/scripts/launch-level-guard.sh`, `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, the guard and issue-worktree tests |
+| 14 | `src/superclaude/cli/issue_pipeline/cli.py`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/issue_pipeline/test_complete_cli.py` (new), `tests/skills/test_worker_contract.py` |
+
+## 13. Ship-gate note (Task 8)
+
+`docs/designs/sc-issue-launch-level-hook.md` line 201 limits observation item 1 to `full` and `--submit`, while `refs/claim.md` line 133 asks for an observation of item 1 before any governed claim. One boolean, `GOVERNED_LEVELS_ALLOWED`, follows the stricter text (no governed level launches until the observations pass). A per-level split stays an owner option.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 040075718889f2230ee6fdc016a2f8e3db69bab0
T1 review 1 (R36 withdraw of R31)

Earlier blocking findings: none (first review).

AC marks
- T1.AC1 Remove: met except one leftover reference, see F1.1. Evidence: grep of src, tests, docs, plugins finds no `value_changed_after` call or def (only prose at docs/designs/issue-watcher.md:966); no `status_changed_at`, `pipeline_changed_at`, `_value_times`, `status_at`, `pipeline_at` anywhere; `_single_select` now returns the name only (src/superclaude/cli/issue_watch/github.py:918); the query asks for `name` only (github.py:104-110); `ProjectItem` has only `status_name` and `pipeline_name` (predicates.py:121-129); `_examine` goes unchanged_since (cycle.py:1014) then project_check (cycle.py:1025) with no value check; `_revalidate` has none (cycle.py:1055-1105). Value-time tests are gone from test_predicates.py, test_cycle.py, test_github.py and conftest.py.
- T1.AC1 Keep: met. `unchanged_since` is untouched (git diff HEAD of predicates.py shows no hunk inside it, only the earlier tasks' additions); `_revalidate` order is approval reread (cycle.py:1062-1090), then project_check (cycle.py:1096), then the examined-versus-reread comparison of Status and Pipeline (cycle.py:1100-1104); the Pipeline read stays (github.py:107-109, 864-865); the gate is closed (launch.py:48 `GOVERNED_LEVELS_ALLOWED = False`, cycle.py:1031-1036 `level_gated`).
- T1.AC1 Reword: met for WORKER-CONTRACT.md:245 (grep "later than the last Project change" finds nothing; text reads "an approval in the `Approved` field"), the push rule at docs/designs/issue-watcher-status-pipelines.md:83, the In review effect at status-pipelines.md:79, the duties line at WORKER-CONTRACT.md:296, worker-brief.txt:17, issue-watcher.md:966 and :997, issue-watcher-setup.md:191, and requirements.md R36 row "built", the R31 row "withdrawn", the Task 28 record row and open item 4. Not fully met because of F1.1.
- T1.AC1 Retire: met. `t4-updatedat-observation.md` is kept unchanged as history and issue-watcher.md:966 says it decides nothing now.
- T1.AC1 tests: met on the evidence given. /tmp/r36-full.txt ends "10656 passed, 15 skipped"; it holds no FAILED or ERROR line (grep count 0). I did not rerun the suites.

Findings
F1.1 ac=T1.AC1 at=docs/designs/issue-watcher-status-pipelines.md:65 anchor="so any relaunch needs a fresh approval (section 9)" chk=n,y,n,n family=leftover-r31-wording fix=reword the sentence to match worker-brief.txt:17 and section 9 line 79: after the move to In review a relaunch needs the owner to move the Status back to an allowed value: The section 7 sentence still says the Project values changed so a relaunch needs a fresh approval. That is the R31 mechanism. It contradicts the reworded brief (src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:17) and line 79 of the same file. The amendment's "no leftover reference" check applies.
F1.2 ac=scope at=docs/designs/issue-watcher-status-pipelines.md:77 anchor="because each relaunch needs a fresh approval, so a second run has a different id" chk=n,n,n,n family=leftover-r31-wording fix=optional: say a new run has a new approval event id only because a claim marker after the old approval blocks a second launch on it, or name the real reason; I did not verify the claim-marker reason, so this is advisory only: Same R31-era phrasing, now without its stated cause. No block.

Notes (not findings)
- The design note docs/designs/issue-watcher-status-pipelines.md and the amendment file are untracked (`??`) in this worktree, so the diff in the prompt shows the note as delete plus add; the live content has the rewording.
- The assumed-shape fixture tests/issue_watch/fixtures/_assumed_shape/graphql_project_items.json still carries createdAt and updatedAt on the Status and Pipeline values. Harmless extra reply fields; not a leftover read.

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
