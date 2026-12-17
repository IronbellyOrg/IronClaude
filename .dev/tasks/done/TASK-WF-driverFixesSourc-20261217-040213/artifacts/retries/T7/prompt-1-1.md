bdc38d3f3df481215ce219a57573a6b0c30b9e00
Review one task for spec compliance.

Task brief: ## Task 7: Put the config default parenthesis back (M-19)

The Will Not bullet "Name a person, repository, organization or branch in any file of the skill, or fix the name of another skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill`." appears in `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` (line 163) and in `src/superclaude/commands/iteration-plan.md` (line 74). The config loader gives each field a default when it is absent (`DEFAULT_PUBLISH_SKILL` and `DEFAULT_CLICKUP_SKILL` in `scripts/lib/config.py`), so add the parenthesis "(the config loader gives each field a default when it is absent)" after "`clickup_skill`" in both files, before the final full stop. Change nothing else in either file.

Acceptance criteria:
- Both files carry the parenthesis in that bullet and `git diff` of each shows that line only.
- After `make sync-dev`, `make verify-sync` passes, and `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py` passes.

AC ids: T7.AC1, T7.AC2
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Do not touch the worker guard hook, the worker agent, the templates, or any file outside the skill (`src/superclaude/skills/sc-iteration-plan-protocol/`), its tests under `tests/skills/`, the design page `docs/designs/sc-iteration-plan.md`, the command `src/superclaude/commands/iteration-plan.md` and the user guide `docs/user-guide/commands.md`.
- No new error code is added: D-3 uses the existing `E-ITER-RULING-INVALID`; `data/error-codes.json` and its test stay as they are.
- Every new test for D-1 to D-4 is run on the code before the fix and shown to fail (the task's report says which defects reproduced and which did not), then run after the fix.
- Tests live in `tests/skills/iteration_plan/` and are run with `uv run pytest`; the driver is imported as `iterplan` and the modules as `lib.*` (see the top of `tests/skills/iteration_plan/test_worker_preflight.py`).
- Closing checks of the source, run by the executor before the plan is finished (F1): `make sync-dev`, `make verify-sync`, `make lint-architecture`, `make lint`, `uv run ruff format --check` on every changed file, and, through `uv run pytest`, `tests/skills/iteration_plan/`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/test_worker_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/hooks/`, `tests/skills/test_release_testing_coverage.py`, `tests/skills/test_release_testing_step_files.py`, the data-file and error-code tests, and the whole suite as CI runs it (`uv run pytest -n 16 --ignore=tests/cli/test_verify_sync_hooks.py`). The known local failures that need this machine's real `claude` binary, `ruff` inside a throwaway environment or a `git add` of an ignored file are not caused by this work.
Start sha: bdc38d3f3df481215ce219a57573a6b0c30b9e00
Diff against the start snapshot: diff --git a/src/superclaude/commands/iteration-plan.md b/src/superclaude/commands/iteration-plan.md
index 1ec8d20cc..d59a78f37 100644
--- a/src/superclaude/commands/iteration-plan.md
+++ b/src/superclaude/commands/iteration-plan.md
@@ -71,7 +71,7 @@ A run folder with a record, the plan files, the review ledgers and `approval-bri
 - Edit a worker's stub, a script, a hook or the team file.
 - Approve a plan or answer a wait in the person's place, or set `Approved` other than through `apply --approved`.
 - Start a worker for a wave whose preflight refused.
-- Name a person, repository, organization or branch in any file of the skill, or fix the name of another skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill`.
+- Name a person, repository, organization or branch in any file of the skill, or fix the name of another skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill` (the config loader gives each field a default when it is absent).
 - Run as a worker, or work on another session's run without `--take-over` (two sessions that give no `--session` share one lock; `--status` alone needs no run lock).
 
 ## Activation
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
index 2274c2d2e..6fca56ad8 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
@@ -160,5 +160,5 @@ The same codes, with their wave, cause, effect and exit, are in `data/error-code
 - Edit a worker's stub, a script, a hook or the team file.
 - Approve a plan or answer a wait in the person's place, or set `Approved` other than through `apply --approved`.
 - Start a worker for a wave whose preflight refused.
-- Name a person, repository, organization or branch in any file of the skill, or fix the name of another skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill`.
+- Name a person, repository, organization or branch in any file of the skill, or fix the name of another skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill` (the config loader gives each field a default when it is absent).
 - Run as a worker, or work on another session's run without `--take-over` (two sessions that give no `--session` share one lock; `--status` alone needs no run lock).

--- new untracked file .dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-040213/artifacts/T7-after.log (full contents) ---
# T7 after the edit
$ git diff -U0 <task 7 start tree> -- SKILL.md and the command, changed lines only
-- Name a person, repository, organization or branch in any file of the skill, or fix the name of another skill or command: the publish and ClickUp skills come only from the config fields `publish_ski
+- Name a person, repository, organization or branch in any file of th ... (the config loader gives each field a default when it is absent).
-- Name a person, repository, organization or branch in any file of the skill, or fix the name of another skill or command: the publish and ClickUp skills come only from the config fields `publish_ski
+- Name a person, repository, organization or branch in any file of th ... (the config loader gives each field a default when it is absent).
$ make sync-dev
   Templates: 52 files
   Output styles: 2 files
$ make verify-sync
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.
$ uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py -q

============================== 19 passed in 0.60s ==============================


Codegraph context
index_state: fresh
checked_at: 2026-12-17T04:04:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Dependents: none (two documentation bullets; no code symbol changed). The two bullets must stay word for word equal (the Boundaries test of the protocol tests), and both carry the same change. The defaults named in the sentence are DEFAULT_PUBLISH_SKILL and DEFAULT_CLICKUP_SKILL in scripts/lib/config.py of the skill.
Note: the diff of SKILL.md against the task start shows only this task's bullet; the same file's stop-table rows were changed by an earlier task (T4) and are in that task's start tree.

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
