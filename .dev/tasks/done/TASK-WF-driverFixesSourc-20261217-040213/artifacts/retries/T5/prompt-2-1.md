0b772c1a8b0231aa76d9f4070a13757dd7c58e4a
Review one task for spec compliance.

Task brief: ## Task 5: Correct the two lines of the design page (M-17)

In `docs/designs/sc-iteration-plan.md`, the R17 row of the rule table (line 833) reads "| R17 never a worker | On the never-as-worker list (D3) | `test_worker_contract.py`; command test |": drop "; command test", because the command test has no check of the worker stop and `test_worker_contract.py` is what enforces the never-as-worker list. On line 844 (the line that lists what is copied from `sc-coordinator-protocol`), drop "with paired negatives" after "static tests", because this skill's protocol and command tests have none. Change nothing else on the page.

Acceptance criteria:
- `docs/designs/sc-iteration-plan.md` has the R17 row ending with the cell "`test_worker_contract.py`" and the coordinator line ending "...`DECISION NEEDED:` on waits; static tests. Not copied: its unbuilt waves and its Orca table."; a search of the page for "; command test" and for "paired negatives" finds nothing.
- `git diff` of the file shows exactly those two lines changed; `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py` passes.

AC ids: T5.AC1, T5.AC2
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Do not touch the worker guard hook, the worker agent, the templates, or any file outside the skill (`src/superclaude/skills/sc-iteration-plan-protocol/`), its tests under `tests/skills/`, the design page `docs/designs/sc-iteration-plan.md`, the command `src/superclaude/commands/iteration-plan.md` and the user guide `docs/user-guide/commands.md`.
- No new error code is added: D-3 uses the existing `E-ITER-RULING-INVALID`; `data/error-codes.json` and its test stay as they are.
- Every new test for D-1 to D-4 is run on the code before the fix and shown to fail (the task's report says which defects reproduced and which did not), then run after the fix.
- Tests live in `tests/skills/iteration_plan/` and are run with `uv run pytest`; the driver is imported as `iterplan` and the modules as `lib.*` (see the top of `tests/skills/iteration_plan/test_worker_preflight.py`).
- Closing checks of the source, run by the executor before the plan is finished (F1): `make sync-dev`, `make verify-sync`, `make lint-architecture`, `make lint`, `uv run ruff format --check` on every changed file, and, through `uv run pytest`, `tests/skills/iteration_plan/`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/test_worker_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/hooks/`, `tests/skills/test_release_testing_coverage.py`, `tests/skills/test_release_testing_step_files.py`, the data-file and error-code tests, and the whole suite as CI runs it (`uv run pytest -n 16 --ignore=tests/cli/test_verify_sync_hooks.py`). The known local failures that need this machine's real `claude` binary, `ruff` inside a throwaway environment or a `git add` of an ignored file are not caused by this work.
Start sha: 0b772c1a8b0231aa76d9f4070a13757dd7c58e4a
Diff against the start snapshot: diff --git a/docs/designs/sc-iteration-plan.md b/docs/designs/sc-iteration-plan.md
index d93383299..5ec40d3bb 100644
--- a/docs/designs/sc-iteration-plan.md
+++ b/docs/designs/sc-iteration-plan.md
@@ -830,7 +830,7 @@ R1 to R24 are the IronClaude skill rules collected in `ic-skill-rules-and-models
 | R14 input contract | Wave 0 config refusals | `test_config.py` |
 | R15 return contract | The nine-key block, printed last | `test_iteration_plan_return_contract.py` |
 | R16 `--unattended` contract | Not applicable: no `--unattended` mode | `tests/skills/test_worker_contract.py` |
-| R17 never a worker | On the never-as-worker list (D3) | `test_worker_contract.py`; command test |
+| R17 never a worker | On the never-as-worker list (D3) | `test_worker_contract.py` |
 | R18 `DECISION NEEDED:` | Each of the four waits ends with it | `tests/skills/test_turn_end_marker.py` (scans all skills) |
 | R19 stub-first | Class A templates | protocol test |
 | R20 codes both ways | 38 codes in two places: the `SKILL.md` table and `data/error-codes.json`, compared both ways by code | protocol test |
@@ -841,7 +841,7 @@ R1 to R24 are the IronClaude skill rules collected in `ic-skill-rules-and-models
 
 **What is copied from the model skills.**
 
-- `sc-coordinator-protocol`, the structure: thin command, Activation, then STOP rules; `SKILL.md` with a file table and a wave table (the coordinator's has Wave, Name, Ref, Commands, Template, Ends when; this skill's has Wave, Name, Ref); refs read only at their wave; stub-first templates; prefixed codes; a result block printed last; `DECISION NEEDED:` on waits; static tests with paired negatives. Not copied: its unbuilt waves and its Orca table.
+- `sc-coordinator-protocol`, the structure: thin command, Activation, then STOP rules; `SKILL.md` with a file table and a wave table (the coordinator's has Wave, Name, Ref, Commands, Template, Ends when; this skill's has Wave, Name, Ref); refs read only at their wave; stub-first templates; prefixed codes; a result block printed last; `DECISION NEEDED:` on waits; static tests. Not copied: its unbuilt waves and its Orca table.
 - `sc-closeout-protocol`, the split of work: scripts decide statuses from tables, the model judges only in bounded files (here the stubs an `iterplan-worker` fills), and scripts write only after a read. Also its closed status words, one output line per step and its Error handling table in `SKILL.md`.
 - `sc-issue-protocol`: Python scripts run as `uv run --no-project python "<skill base>/scripts/..."` (its `SKILL.md` line 102) and `Task` in `allowed-tools`. Its claim stops on an open blocked-by link, hence the story blocker check and DV2.
 

--- new untracked file .dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-040213/artifacts/T5-after.log (full contents) ---
# T5 after the edit
$ git diff --stat -- docs/designs/sc-iteration-plan.md
 1 file changed, 2 insertions(+), 2 deletions(-)
$ grep -c "; command test|paired negatives" docs/designs/sc-iteration-plan.md
2
$ uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py -q

============================== 45 passed in 1.28s ==============================
$ grep -n "; command test|paired negatives" docs/designs/sc-iteration-plan.md   (the two lines that are left)
143:tests/hooks/test_iterplan_worker_guard.py   the guard's paired negatives (section 14)
858:- `tests/skills/iteration_plan/test_worker_preflight.py`: the guard preflight of section 8, with the estimator's bra
# Both remaining hits are other claims that stay true (line 143 names the hook test's paired negatives; line 858 says the preflight tests use the estimator's branches as paired negatives). The task also says 'Change nothing else on the page', so they are left as they are. The two phrases are gone from the R17 row and from the coordinator line (git diff above).


Codegraph context
index_state: fresh
checked_at: 2026-12-17T04:04:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Dependents: none (a documentation page; no code symbol changed). The page also holds two other uses of the words "paired negatives" (lines 143 and 858), unrelated claims that the task tells the executor to leave alone.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T5.AC1 at=docs/designs/sc-iteration-plan.md:143 anchor="a search of the page for \"; command test\" and for \"paired negatives\" finds nothing" chk=y,n,n,n family=ac-text-conflict fix=Reword the AC so the "paired negatives" search covers only the coordinator line 844, or accept that lines 143 and 858 stay as they are, because "Change nothing else on the page" and AC2 forbid editing them covers="a search of the page for \"; command test\" and for \"paired negatives\" finds nothing" first=start origin=inherited: a search of the page still finds "paired negatives" at lines 143 and 858, both different true claims that the task says to leave alone, so the AC text conflicts with its own task and with AC2

Saved-probe re-check hit locations (may be empty): docs/designs/sc-iteration-plan.md:143
docs/designs/sc-iteration-plan.md:858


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
