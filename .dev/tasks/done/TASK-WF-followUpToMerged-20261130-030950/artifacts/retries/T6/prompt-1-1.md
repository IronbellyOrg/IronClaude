9734d400997c074892b5eb49a212252f30a8c6dc
Review one task for spec compliance.

Task brief: ## Task 6: Write the actor rule and the second-precision rule into the design note and run the regression gate

Depends on: Task 1, Task 5

In `docs/designs/issue-watcher-status-pipelines.md`, in section 14.2 add the actor rule: before a re-arm the watcher reads the issue's `ProjectV2ItemStatusChangedEvent` items, takes the newest event of the configured project, and re-arms only when it is a move to Implement by a User on the approver allow-list that is not automated; otherwise the closed reason `implement_mover_unauthorized` (a skip with exit 0) and an unreadable read ends `events_unreadable`. State the limits in the same section: the rule covers the re-arm path only (a first claim at Implement and the Research, Spec, Plan and Debug Statuses are not checked for their mover), and the shared login means a coordinator move is told apart by the advance marker. Update the sentence in 14.6 that lists the watcher refusal reasons so it names `implement_mover_unauthorized` as the fifth. Add the second-precision rule to 14.2 or 14.6: the re-arm time is stored in whole seconds, so a claim marker stamped in the same second as the re-arm counts (`>=`), and an earlier run's marker cannot share that second.

Then run `make sync-dev` and write the output of these checks to `./artifacts/t6-regression.log`, each command preceded by a line `$ <command>` and followed by a line `rc=<exit code>`: `uv run pytest tests/issue_watch tests/issue_pipeline tests/skills/test_worker_contract.py tests/commands/test_issue_command.py -q`, `make lint` and `make verify-sync`. Any failure is recorded with its test name and not hidden.

Acceptance criteria:
- Section 14.2 states the actor rule with the new reason and its two limits, section 14.6 lists `implement_mover_unauthorized` among the watcher refusal reasons, and the same-second rule is written once; a search of the file finds `implement_mover_unauthorized`, `ProjectV2ItemStatusChangedEvent` and the words "whole seconds".
- `./artifacts/t6-regression.log` shows the focused suites, `make lint` and `make verify-sync` passing; a failure, if any, is recorded with its test name.
- `tests/hooks/test_launch_level_observations.py` still shows `GOVERNED_LEVELS_ALLOWED` as `True`, which shows the ship gate was not touched.

AC ids:
T6.AC1: Section 14.2 states the actor rule with the new reason and its two limits, section 14.6 lists `implement_mover_unauthorized` among the watcher refusal reasons, and the same-second rule is written once; a search of the file finds `implement_mover_unauthorized`, `ProjectV2ItemStatusChangedEvent` and the words "whole seconds".
T6.AC2: `./artifacts/t6-regression.log` shows the focused suites, `make lint` and `make verify-sync` passing; a failure, if any, is recorded with its test name.
T6.AC3: `tests/hooks/test_launch_level_observations.py` still shows `GOVERNED_LEVELS_ALLOWED` as `True`, which shows the ship gate was not touched.
Global constraints: ## Constraints

- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Scope of the actor rule is the re-arm path of `cycle._rearm` only: a first claim at Implement and the other four Statuses (Research, Spec, Plan, Debug) keep their current behaviour, and the design note states that limit.
- The approval, assignment, label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`), the ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py`, the advance-marker rule (`predicates.advance_marker_newer`, `implement_coordinator_move`), the `_launch` ordering, the day cap and the origin check are not changed.
- The watcher and the coordinator share one `gh` login, so the coordinator's own moves are told apart by the advance marker, never by the actor of the Status change.
- The new GraphQL read is read only: the query holds no mutation, takes the repository as the two variables `$owner` and `$name`, and `tests/issue_watch/test_security_invariants.py` still shows `complete.py` and `repo_init.py` as the only GitHub writers.
- Automated checks use fake `gh` and Orca runners (the `gh_world` fixture of `tests/issue_watch/conftest.py`); no live issue or Project is touched.
- Focused suites that must pass: `tests/issue_watch`, `tests/issue_pipeline`, `tests/skills/test_worker_contract.py` and `tests/commands/test_issue_command.py`; `make lint` and `make verify-sync` pass.
Start sha: 9734d400997c074892b5eb49a212252f30a8c6dc
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-status-pipelines.md b/docs/designs/issue-watcher-status-pipelines.md
index c14b075f7..a2aad1196 100644
--- a/docs/designs/issue-watcher-status-pipelines.md
+++ b/docs/designs/issue-watcher-status-pipelines.md
@@ -146,12 +146,21 @@ Stated limits:
 
 ### 14.2 Re-arm of a `claimed` entry (B1, B2, B3, F-04)
 
-A person's move to Implement re-arms an issue whose store entry is `claimed` (`record.mark_claimed`, line 654). `record.rearm` removes the entry exactly as `record.reset_entry` (line 706) does: a non-null `consumed_at` moves to `consumed_log`, so `day_cap_count` (line 699) is the same before and after and repeated runs of one issue cannot exceed `DAY_CAP = 6` (`cycle.py:36`). It also records `rearmed[n] = now`. It accepts only state `claimed`; any other state raises `TransitionError`.
+A person's move to Implement re-arms an issue whose store entry is `claimed` (`record.mark_claimed`, line 654), when that person is an approver (the actor rule below). `record.rearm` removes the entry exactly as `record.reset_entry` (line 706) does: a non-null `consumed_at` moves to `consumed_log`, so `day_cap_count` (line 699) is the same before and after and repeated runs of one issue cannot exceed `DAY_CAP = 6` (`cycle.py:36`). It also records `rearmed[n] = now`. It accepts only state `claimed`; any other state raises `TransitionError`.
 
 Reason for `rearmed`: the marker check of `_examine` (`_hit`, `cycle.py:972` and `:1009`; the call at `:992` takes `pending_at`, not the approval time, and is unchanged) asks whether a claim marker is newer than the approval. The first run's claim marker is newer than the approval, so without a floor the re-armed issue would look already claimed (B1). The two approval-time calls use `max(approved_at, rearmed[n])` as their floor: the first run's marker no longer counts and a marker posted after the re-arm does.
 
 When the issue leaves `_examine` (a skip or a stop) before `mark_pending`, only this issue's re-arm effects (the entry, the `rearmed` floor and the `consumed_log` entry) are undone. `next_permitted_at` and every other global field are kept (M-06), so a rate limit after the re-arm is not erased and nothing is stranded. After `rearm` the local variables `e` and `state` (`cycle.py:979` and `:980`) are re-read. All approval, assignment, label and edit checks then run unchanged.
 
+**Actor rule (issue 891 follow-up).** A Project editor who is not an allow-listed approver must not be able to re-arm an already approved issue by moving it to Implement. Before `record.rearm` the watcher therefore reads the issue's `ProjectV2ItemStatusChangedEvent` timeline items (`github.status_events`, one more GraphQL read for each re-armed candidate), keeps only the events of the configured Project (`project_id`), takes the newest by time (a later position in the reply wins a tie) and re-arms only when that event is a move to Implement that was not automated and was made by a `User` whose database id is on the approver allow-list (`predicates.implement_mover_check`). Any other case ends the issue with the closed reason `implement_mover_unauthorized` (a skip, exit 0): no event for the Project, a newest event that is not a move to Implement, a bot or a deleted actor (no database id), an automated move, a non-approver. Nothing is re-armed and the store is not changed. An unreadable or malformed read ends `events_unreadable`. The check runs after the advance-marker check of section 14.6, and a coordinator move is never read this way: the watcher and the coordinator share one `gh` login, so the coordinator's own moves are told apart by the advance marker, not by the actor.
+
+Stated limits of the actor rule:
+
+- **re-arm only.** The rule covers the re-arm path only. A first claim at Implement and the Statuses Research, Spec, Plan and Debug are not checked for who moved them.
+- **newest event only.** The rule judges the newest Status change of the Project at the time of the check, so a later move by someone else replaces an approver's earlier move; the refused person's move has to be undone by an approver moving the issue away and back.
+
+**Second precision of the re-arm floor.** The re-arm time is stored in whole seconds and GitHub stamps comments in whole seconds, so `_hit` counts a claim marker stamped in the same second as the re-arm (`marker_time >= rearmed[n]`, not `>`). An earlier run's marker cannot share that second, because a `claimed` entry needs an earlier cycle to have seen that marker before the re-arm could happen. The `approved_at` comparison of `predicates.marker_in_window` stays strict.
+
 ### 14.3 Level none: `implement_level_none`
 
 `src/superclaude/commands/implement.md` has no `--unattended` mode, so a level `none` claim has no worker that can run `/sc:implement` (and `/sc:implement` is not on the worker brief, section 7). The watcher ends an Implement at Pipeline `None` or empty with the closed reason `implement_level_none` before any launch. No worker-brief row is added.
@@ -177,7 +186,7 @@ Only a move to Implement can re-arm. Before the coordinator moves a Status to Im
 
 Stated limit, **failed move after a posted marker**: the marker has to come before the mutation (the reverse order would let the watcher launch on the coordinator's own move), and a comment cannot be voided inside the closed write forms (one comment post and one Project mutation). If the move then fails (`failed:status_move`), the marker stays. A person who moves the issue to Implement before the watcher next observes the source Status is refused as `implement_coordinator_move`. It fails closed and the person recovers by moving the issue away and back, so the next observation is newer than the marker.
 
-The watcher refusal reasons added to the audit table are `implement_source_unknown`, `implement_source_invalid`, `implement_coordinator_move` and `implement_level_none`; each is a skip with exit 0.
+The watcher refusal reasons added to the audit table are `implement_source_unknown`, `implement_source_invalid`, `implement_coordinator_move`, `implement_level_none` and, as the fifth, `implement_mover_unauthorized` (section 14.2: the newest Status change was not an approver's move); each is a skip with exit 0.
 
 ### 14.7 Continuation, the worktree guard and the tasklist locator
 

--- new file .dev/tasks/to-do/TASK-WF-followUpToMerged-20261130-030950/artifacts/t6-regression.log ---
$ uv run pytest tests/issue_watch tests/issue_pipeline tests/skills/test_worker_contract.py tests/commands/test_issue_command.py -q -p no:cacheprovider
........................................................................ [ 97%]
.....................................................                    [ 98%]
tests/commands/test_issue_command.py ................................... [ 99%]
................                                                         [100%]

============================ 4662 passed in 24.75s =============================
rc=0

$ make lint
  Errors:   0
  Warnings: 4
  ✅ PASS — architecture policy compliant (4 warning(s))
Running linter...
uv run ruff check .
All checks passed!
rc=0

$ make verify-sync
  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js

=== Hooks Cross-Consistency ===
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.
rc=0

$ uv run pytest tests/hooks/test_launch_level_observations.py -q -p no:cacheprovider
plugins: anyio-4.16.0, superclaude-6.1.0
collected 21 items

tests/hooks/test_launch_level_observations.py ..............sssssss      [100%]

======================== 14 passed, 7 skipped in 0.59s =========================
rc=0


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
