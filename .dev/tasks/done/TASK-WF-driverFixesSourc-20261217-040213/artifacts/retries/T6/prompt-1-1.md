cac3731ca2487ef749f8864a81045659ec465431
Review one task for spec compliance.

Task brief: ## Task 6: Correct the `--resume` cell in the command and the user guide (M-18)

The `--resume` row of the options table says "a stopped or closed run is not continued or taken over": `src/superclaude/commands/iteration-plan.md` line 34 (cell text: "continues that run at its first unfinished or stale wave; a stopped or closed run is not continued or taken over") and `docs/user-guide/commands.md` line 589 (cell text: "Continues that run at its first unfinished or stale wave, never with `--config`; a stopped or closed run is not continued or taken over."). "Stopped" is wrong: only a run stopped for good by a changed installed file or team file (the stop mark that `check_install` writes in `scripts/lib/state.py`) or closed with `status --final` is not continued; a verb that stops for any other cause leaves the run resumable. In both cells replace "a stopped or closed run is not continued or taken over" with "a run stopped for good by a changed installed file or team file, or closed with `status --final`, is not continued or taken over", leaving the rest of each cell as it is.

Acceptance criteria:
- Both cells carry the new wording and no file of the repository still holds "a stopped or closed run" (search `src/`, `docs/` and `tests/`).
- `uv run pytest tests/commands/test_iteration_plan_command.py` passes (every flag is still named once in the options table) and the user guide tests under `tests/docs/` pass.

AC ids: T6.AC1, T6.AC2
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Do not touch the worker guard hook, the worker agent, the templates, or any file outside the skill (`src/superclaude/skills/sc-iteration-plan-protocol/`), its tests under `tests/skills/`, the design page `docs/designs/sc-iteration-plan.md`, the command `src/superclaude/commands/iteration-plan.md` and the user guide `docs/user-guide/commands.md`.
- No new error code is added: D-3 uses the existing `E-ITER-RULING-INVALID`; `data/error-codes.json` and its test stay as they are.
- Every new test for D-1 to D-4 is run on the code before the fix and shown to fail (the task's report says which defects reproduced and which did not), then run after the fix.
- Tests live in `tests/skills/iteration_plan/` and are run with `uv run pytest`; the driver is imported as `iterplan` and the modules as `lib.*` (see the top of `tests/skills/iteration_plan/test_worker_preflight.py`).
- Closing checks of the source, run by the executor before the plan is finished (F1): `make sync-dev`, `make verify-sync`, `make lint-architecture`, `make lint`, `uv run ruff format --check` on every changed file, and, through `uv run pytest`, `tests/skills/iteration_plan/`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/test_worker_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/hooks/`, `tests/skills/test_release_testing_coverage.py`, `tests/skills/test_release_testing_step_files.py`, the data-file and error-code tests, and the whole suite as CI runs it (`uv run pytest -n 16 --ignore=tests/cli/test_verify_sync_hooks.py`). The known local failures that need this machine's real `claude` binary, `ruff` inside a throwaway environment or a `git add` of an ignored file are not caused by this work.
Start sha: cac3731ca2487ef749f8864a81045659ec465431
Diff against the start snapshot: diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index a1c7023e2..e357ae942 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -586,7 +586,7 @@ Any other flag, `--refresh` or `--status` without a run id, `--resume` with `--c
 |------|-------|---------|--------------|
 | `--config` | a path | the install default team file | Names the team file, in the start form only. |
 | `--iteration` | a title in quotes | the first iteration that starts after today | Names the target iteration by its exact title, in the start form only. |
-| `--resume` | a run id | none | Continues that run at its first unfinished or stale wave, never with `--config`; a stopped or closed run is not continued or taken over. |
+| `--resume` | a run id | none | Continues that run at its first unfinished or stale wave, never with `--config`; a run stopped for good by a changed installed file or team file, or closed with `status --final`, is not continued or taken over. |
 | `--take-over` | nothing | off | Moves the run lock of an unfinished run to this session and abandons every worker still started, putting its stub back to what the driver wrote, with `--resume`. |
 | `--amend-config` | nothing | off | Takes in an edited team file, with `--resume` (without it, a team file edit found at the start or end of a worker wave stops the run for good); a change to a key the run cannot take in is refused. |
 | `--refresh` | nothing | off | Is not built in this version, and goes with `--resume`. |
diff --git a/src/superclaude/commands/iteration-plan.md b/src/superclaude/commands/iteration-plan.md
index 7b46bf3e0..1ec8d20cc 100644
--- a/src/superclaude/commands/iteration-plan.md
+++ b/src/superclaude/commands/iteration-plan.md
@@ -31,7 +31,7 @@ Explicit only: a person types `/sc:iteration-plan`, or a coordinator session sta
 |---|---|---|---|
 | `--config` | a path | the install default team file | names the team file |
 | `--iteration` | a title in quotes | the first iteration that starts after today | names the target iteration by its exact title |
-| `--resume` | a run id | none | continues that run at its first unfinished or stale wave; a stopped or closed run is not continued or taken over |
+| `--resume` | a run id | none | continues that run at its first unfinished or stale wave; a run stopped for good by a changed installed file or team file, or closed with `status --final`, is not continued or taken over |
 | `--take-over` | nothing | off | moves the run lock of an unfinished run to this session and abandons every worker still started, putting its stub back to what the driver wrote |
 | `--amend-config` | nothing | off | takes in an edited team file (without it, a team file edit found at the start or end of a worker wave stops the run for good); a change to a key the run cannot take in is refused |
 | `--refresh` | nothing | off | not built in this version |

--- new untracked file .dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-040213/artifacts/T6-after.log (full contents) ---
# T6 after the edit
$ grep -rn "a stopped or closed run" src docs tests plugins (nothing is left)
0
$ grep -n "stopped for good by a changed installed file" the two files
src/superclaude/commands/iteration-plan.md:34:| `--resume` | a run id | none | continues that run at its first
docs/user-guide/commands.md:589:| `--resume` | a run id | none | Continues that run at its first unfinished or
$ uv run pytest tests/commands/test_iteration_plan_command.py tests/docs -q
tests/docs/test_watcher_runbook_unified.py ........                      [100%]

======================== 168 passed, 1 skipped in 1.62s ========================


Codegraph context
index_state: fresh
checked_at: 2026-12-17T04:04:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Dependents: none (two documentation cells; no code symbol changed). The sentence about the stop mark that check_install writes is in scripts/lib/state.py of the skill (read by the implementer before the edit).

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
