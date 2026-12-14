66e992159d30eac849abcd4e27c8e458ec940c6d
Review one task for spec compliance.

Task brief: ## Task 10: Add `guess_terminal` to `_build_context` and pass `False` from the sweep module

Covers: REQ-1330001

Edit `src/superclaude/cli/sweep/commands.py`: change `_build_context(now, span, checkout, scope, runs)` (lines 515-521) to take a keyword-only `guess_terminal: bool = True`, and inside the existing inner `try` (line 537), before `probes.bind_run(budget)` (line 538), raise `probes.BindingError("no Orca identity")` when `guess_terminal` is false and `os.environ.get("ORCA_AGENT_SESSION_ID", "").strip()` is empty and `os.environ.get("ORCA_TERMINAL_HANDLE")` is empty. The existing `except probes.BindingError` branch (lines 540-553) then reads the Run ledger and keeps only in-scope Runs, as it does today when `bind_run` fails. `os` is already imported (line 21). Edit `src/superclaude/cli/sweep/module.py`: the call at line 173 (`commands._build_context(now, span, checkout, scope, runs)` inside `SweepModule.gather`, line 159) passes `guess_terminal=False`. Source: design spec sections 4.4, 4.5 and 5.3, DR-7.

Reason: with no Orca identity, `orchestration run-current` infers the terminal from the cwd (`terminal-identity.js:153-156` and `selectors.js:115-133` of the installed Orca CLI), and from `/` the worktree scope is lost; a lone active terminal of the application would be returned and its bound Run skips the scope filter (`commands.py:537-552`). The two identity tests mirror the CLI: the session id is stripped, the terminal handle is not. Dependents: `sweep run` (the `run` function near `commands.py:606`) keeps the default `True` and is unchanged; the sweep tests that pass explicit `runs` never reach the guard, which sits inside `if not runs:`.

Acceptance criteria:
- With `guess_terminal=False` and no Orca identity set, `_build_context` makes no Orca call to find the Run and takes the Run-ledger branch.
- `uv run pytest tests/sweep -q` passes with no existing assertion changed, so manual `sweep run` behaves as before.
- The production diff of this task is about 6 lines across the two files.

AC ids (Ti.ACk):
T10.AC1: With `guess_terminal=False` and no Orca identity set, `_build_context` makes no Orca call to find the Run and takes the Run-ledger branch.
T10.AC2: `uv run pytest tests/sweep -q` passes with no existing assertion changed, so manual `sweep run` behaves as before.
T10.AC3: The production diff of this task is about 6 lines across the two files.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: 66e992159d30eac849abcd4e27c8e458ec940c6d
Diff against the start snapshot: 
--- file src/superclaude/cli/sweep/commands.py ---
--- a/src/superclaude/cli/sweep/commands.py
+++ b/src/superclaude/cli/sweep/commands.py
@@ -518,6 +518,8 @@
     checkout: Path,
     scope,
     runs: tuple[str, ...],
+    *,
+    guess_terminal: bool = True,
 ) -> tuple[SweepContext, probes.Budget]:
     """The Run binding with its Run-ledger fallback, the ``Budget`` and the ``SweepContext``.
 
@@ -535,6 +537,15 @@
         if not runs:
             stage = "bind"
             try:
+                # The engine's worker runs in ``/``: with no Orca identity the Orca CLI would pick a
+                # terminal from the folder and skip the scope, so take the Run ledger instead. The two
+                # tests mirror the CLI: the session id is stripped, the terminal handle is not.
+                if not (
+                    guess_terminal
+                    or os.environ.get("ORCA_AGENT_SESSION_ID", "").strip()
+                    or os.environ.get("ORCA_TERMINAL_HANDLE")
+                ):
+                    raise probes.BindingError("no Orca identity")
                 runs = (probes.bind_run(budget),)
                 bound = (runs[0],)
             except probes.BindingError as exc:

--- file src/superclaude/cli/sweep/module.py ---
--- a/src/superclaude/cli/sweep/module.py
+++ b/src/superclaude/cli/sweep/module.py
@@ -170,7 +170,9 @@
         output_dir = commands._check_output(
             None, checkout, commands._input_folders(checkout)
         )
-        sweep_ctx, budget = commands._build_context(now, span, checkout, scope, runs)
+        sweep_ctx, budget = commands._build_context(
+            now, span, checkout, scope, runs, guess_terminal=False
+        )
         collected, sweep_ctx = collect_step(sweep_ctx, budget, checkout)
         return Gathered(collected, sweep_ctx, output_dir, checkout, now)
 

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of the changed symbol _build_context (a Grep of `_build_context(` over src and tests, the graph rows are leads): the `run` command at src/superclaude/cli/sweep/commands.py:633 (not in the diff; keeps the default guess_terminal=True) and SweepModule.gather in src/superclaude/cli/sweep/module.py (in the diff). No test calls _build_context directly. The guard tests are Task 11, a later task; this task is judged on the code. The whole tests/sweep run is ./artifacts/t10-run.log (1190 passed) under /home/coder/workspaces/worktrees/IronClaude/issue-1330/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/ (you may read it; cite it as ./artifacts/t10-run.log:<line>). The orchestrator counted 11 added non-comment, non-blank lines of `git diff` for this task across the two files (the acceptance criterion says about 6; the total plan budget of about 45 across five production files is at about 43).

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
