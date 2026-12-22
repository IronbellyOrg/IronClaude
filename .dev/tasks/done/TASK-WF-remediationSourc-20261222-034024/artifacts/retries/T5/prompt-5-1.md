58bd9a42e1d2634dfbbaa2d3b813ffd20501498b
Review one task for spec compliance.

Task brief: Task 5: Update `docs/guides/reflect-cli-tools-guide.md` to describe the route-aware preview. In `docs/guides/reflect-cli-tools-guide.md` reword the `--dry-run` and `--print-command` bullets (currently lines 164-167), the example comment at line 241 ("Preview the composed claude argv + prompt without launching anything"), the sentence at lines 486-488 only if it states the old behaviour, and the cheat-sheet comment at lines 510-511 so that they say the preview shows the plan of the route that would run: for `--depth standard|deep`, which is every CLI run, the Tier-2 reviewer brief and the conditional scorer argv and stdin with symbolic reviewer paths; the Tier-1 `/sc:reflect --mode post` prompt appears only on the legacy route used when the process class is replaced in tests. Reword lines 135-136 ("Callers force Tier 2 with `--depth deep`"), which contradicts lines 87-91 because `standard` is already Tier 2. Keep the strings ``Default: `standard` `` and ``Default: `2` `` that `tests/cli/reflect/test_docs_cli_parity.py` requires and add no new bullet that starts with ``- `--``.
Acceptance criteria (ids T5.AC1 to T5.AC3):
T5.AC1: None of the guide lines named above still says that the preview prints "the composed `claude` argv + prompt" without naming the route, and lines 135-136 no longer imply that `standard` is not Tier 2.
T5.AC2: `uv run pytest tests/cli/reflect/test_docs_cli_parity.py -q -p no:cacheprovider` passes.
T5.AC3: Only `docs/guides/reflect-cli-tools-guide.md` is changed by this task.
Global constraints: (the plan's `## Constraints` section)
- Production edits are confined to `src/superclaude/cli/reflect/runner.py`; `src/superclaude/cli/reflect/ensemble.py`, `fallback.py`, `models.py`, `contract.py`, `commands.py` and `src/superclaude/cli/pipeline/process.py` are not edited.
- Outside the plan's own `./artifacts/` folder, the whole change touches only these five files: `src/superclaude/cli/reflect/runner.py`, `tests/cli/reflect/test_preview_matches_process.py`, `tests/cli/reflect/test_promote_plumbing.py`, `docs/guides/reflect-cli-tools-guide.md` and `docs/testing/release/G03-review-reflect.md`; every other file is read as evidence and not changed.
- The preview never constructs `ClaudeProcess`, never creates the output directory, never calls `_child_env()`, `create_review_snapshot`, a transport factory or `run_tier2_ensemble`, and reads no environment variable (FR-12).
- The routing rule stays exactly as before: the ensemble route is taken only when the depth is `standard` or `deep` and `ClaudeProcess` is the genuine production primitive `_ProductionClaudeProcess`; the global `ClaudeProcess` is read at call time.
- `ReflectRunner._build_prompt()` and `ReflectRunner._claude_argv_preview()` stay byte-identical; code in `runner.py` must not contain the substrings `subagent`, `Task(`, `import anthropic`, `from anthropic` or `Popen(`, must not import `subprocess`, and must keep containing `ClaudeProcess`, `_apply_remediation` and `/sc:implement ` (`tests/cli/reflect/test_no_nesting_guard.py`).
- The tests fake the process boundary only by replacing the name `subprocess` inside `superclaude.cli.pipeline.process` with a `types.SimpleNamespace`; they never patch `process_mod.subprocess.Popen` (that is the shared standard-library module that `src/superclaude/cli/reflect/config.py` also uses for git) and never replace the production `ClaudeProcess` in the regression.
- Out of scope, never fixed here: `--tmux --print-command` is forwarded to the tmux launcher before the runner and its inner command drops both no-launch flags (`src/superclaude/cli/reflect/commands.py:431-432` and `:514-558`); the missing-credential exit code (issue 564); the stub-transport scorer launch (issue 565). The historical release records `docs/testing/v5.0.0/user/D12-reflect.md`, `docs/testing/v6.4.0/user/D09-reflect.md` and `docs/testing/master-51f0c9a1/user/D09-reflect.md` are not edited.
- The independent review of the implemented diff is owned by the session that runs this plan: after `/sc:implement` finishes it runs `/sc:reflect --mode post` on the diff with `./artifacts/t1-unfixed-fail.log` and `./artifacts/t3-regression-pass.log` as runtime proof and saves the verdict in `./artifacts/hc5-review.md`; `pipeline_hardening_verdict` stays `blocked` until that file shows a verdict.
Start sha: 58bd9a42e1d2634dfbbaa2d3b813ffd20501498b
Diff against the start snapshot: `git diff 58bd9a42e1d2634dfbbaa2d3b813ffd20501498b -- docs/guides/reflect-cli-tools-guide.md` (the only tracked file changed by this task; repository root `/home/coder/workspaces/worktrees/IronClaude/issue-563`):
diff --git a/docs/guides/reflect-cli-tools-guide.md b/docs/guides/reflect-cli-tools-guide.md
index cfcedbaf8..cae872fdd 100644
--- a/docs/guides/reflect-cli-tools-guide.md
+++ b/docs/guides/reflect-cli-tools-guide.md
@@ -133,7 +133,7 @@ The exact option set and defaults below are read from
   reachability & oracle-admissibility gate (UC-2). **Default: `--reachability`.** Pass
   `--no-reachability` for a telemetry-only skip.
 - `--depth standard|deep` — reflect depth passthrough (POST never runs quick).
-  **Default: `standard`.** Callers force Tier 2 with `--depth deep`.
+  **Default: `standard`.** Both values take the Tier-2 ensemble route.
 - `--transport openai_compat|stub` — Tier-2 reviewer transport.
   **Default: `openai_compat`.** Use `stub` for deterministic, credit-free CI.
 - `--reviewers N` — Tier-2 reviewer slots. **Default: `3`.** Values 2-4 are
@@ -161,10 +161,15 @@ The exact option set and defaults below are read from
 - `--tmux` — run inside a detached tmux window so you can watch the run live.
 - `--resume` — skip the launch when the prior `reflect_post` is a `pass` on the
   current HEAD (clean-HEAD short-circuit).
-- `--dry-run` — derive + preflight + construct the command, but do **not** launch
-  the subprocess or edit the task file.
-- `--print-command` — print the composed `claude` argv + prompt and exit without
-  launching.
+- `--dry-run` — derive + preflight + print the plan of the route that would run
+  (same text as `--print-command`), but do **not** launch the subprocess or edit
+  the task file.
+- `--print-command` — print the plan of the route that would run and exit without
+  launching. For `--depth standard|deep` (every CLI run) that is the Tier-2
+  reviewer brief plus the conditional scorer: its `claude` argv and its
+  `/sc:adversarial` stdin, with symbolic reviewer paths. The Tier-1
+  `/sc:reflect --mode post` prompt is printed only on the legacy route, which
+  tests reach by replacing the process class.
 - `--output <dir>` — pinned output directory.
   **Default: `<task-dir>/reflect/post/<short-sha>/`** (the short SHA is `HEAD[:12]`,
   the 12-char prefix of the resolved HEAD). It must **not** resolve under
@@ -238,7 +243,7 @@ superclaude reflect run path/to/phase-3-tasklist.md \
 # Watch a run live in a detached tmux window
 superclaude reflect run path/to/TASK.md --tmux
 
-# Preview the composed claude argv + prompt without launching anything
+# Preview the route that would run (reviewer brief + conditional scorer argv and stdin) without launching anything
 superclaude reflect run path/to/TASK.md --depth deep --print-command
 
 # Cap the fix loop at a single apply→verify cycle
@@ -484,8 +489,8 @@ The engine is fail-closed by construction. The following invariants always hold.
   garbage `.reflect-exitcode` sentinel is treated as `blocked` (exit 2), never
   success.
 - **No-launch paths leave no artifacts.** `--dry-run` and `--print-command`
-  construct the command and exit without launching the subprocess, editing the
-  task file, or writing the exit sentinel.
+  print the preview and exit without launching the subprocess, editing the
+  task file, creating the output directory, or writing the exit sentinel.
 
 ---
 
@@ -507,7 +512,7 @@ superclaude reflect run <task.md> --fix --max-fix-iterations 1
 # Watch a run live in a detached tmux window
 superclaude reflect run <task.md> --tmux
 
-# Preview the composed claude argv + prompt without launching
+# Preview the route that would run (reviewer brief + conditional scorer) without launching
 superclaude reflect run <task.md> --print-command
 
 # Derive + preflight only, no launch, no file edit
Untracked files created by this task, to be read from disk (package folder `/home/coder/workspaces/worktrees/IronClaude/issue-563/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-034024`, the base for `./artifacts/` tokens): `./artifacts/t5-docs-parity.log` (the docs parity test run, 2 passed). `runner.py` and the test modules are from Tasks 1 to 4 and are not part of this task's diff.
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
