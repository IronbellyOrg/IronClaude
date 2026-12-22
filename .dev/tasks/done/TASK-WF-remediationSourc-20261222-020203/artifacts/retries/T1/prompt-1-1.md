31864883e3516bd4ddb5f5b7db259764b0a81dc5
Review one task for spec compliance.

Task brief: ## Task 1: Exit with the blocked code for TransportEnvError and ModelPoolTooSmallError in the reflect run crash handler. Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-564/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-020203/TASK-WF-remediationSourc-20261222-020203.md lines 27-39 (read them; they are the task text). Task text: In `src/superclaude/cli/reflect/commands.py`, in the `run` command, the `except Exception as exc:` handler of the crash-durability wrap (the block after `result = ReflectRunner(config).run()`) builds the blocked `runner-error` sidecar, writes it inside a `try/except OSError`, and ends with a bare `raise`. After that sidecar `try/except OSError` and before the bare `raise`, add a branch that applies when `isinstance(exc, (TransportEnvError, ModelPoolTooSmallError))`: print one line to stderr with `click.echo(..., err=True)` in the existing style `reflect: blocked (runner-error): <exception text>` (the text of both classes lists environment variable names or pool counts only), write the `.reflect-exitcode` sentinel with `_write_exit_sentinel(config.output_dir, blocked.verdict.exit_code)` only when `not (config.dry_run or config.print_command)` (the same condition the normal path uses), and call `sys.exit(blocked.verdict.exit_code)`. Import the two classes lazily inside the handler next to the existing lazy imports (`TransportEnvError` from `superclaude.cli.swarm.transports.openai_compat`, `ModelPoolTooSmallError` from `superclaude.cli.swarm.commands`). Leave the bare `raise` in place for every other exception.
Acceptance criteria (ids T1.AC1 to T1.AC6, in this order):
T1.AC1: With the T2 proxy variables unset and `claude` on PATH (or a stub `claude` there, as the v6.4.0 test guide does), `superclaude reflect run <tasklist> --output <dir>` exits with code 2 (the value of `Verdict.BLOCKED.exit_code`), prints a first stderr line that starts with `reflect: blocked (runner-error)` and names the missing variables, and prints no Python traceback.
T1.AC2: `<dir>/wrapper-result.yaml` is still written before the exit with `verdict: blocked`, `reason: runner-error` and the variable names in `error_detail`, byte-for-byte as before the change.
T1.AC3: `<dir>/.reflect-exitcode` contains `2` after such a run, and is not written under `--dry-run` or `--print-command`.
T1.AC4: A `RuntimeError` raised by `ReflectRunner.run` (and any other exception that is neither expected class) still propagates: `uv run pytest tests/cli/reflect/test_cli_smoke.py::test_runner_crash_writes_blocked_runner_error_sidecar -q` passes unchanged.
T1.AC5: The new lines contain no literal `2` as an exit code (`grep -n "sys.exit(2)" src/superclaude/cli/reflect/commands.py` shows nothing new) and `_write_exit_sentinel` keeps its signature, so its only production caller, the `run` command, and `tests/cli/reflect/test_docs_cli_parity.py` (which imports `run`) need no change.
T1.AC6: Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/commands.py:365
Global constraints: ## Constraints (plan lines 17-23): The exit code comes from `Verdict.BLOCKED.exit_code` (`src/superclaude/cli/reflect/models.py`); no second hard-coded mapping and no change to the sidecar `reason` value `runner-error`. Only the two expected configuration classes are mapped: `TransportEnvError` and `ModelPoolTooSmallError`; catching `RuntimeError` in general is out of scope because it would hide real crashes. Output and tests name environment variables only and never a credential value; no test makes a model call or needs credentials. The change is limited to `src/superclaude/cli/reflect/commands.py`, `tests/cli/reflect/test_cli_smoke.py`, `docs/testing/v6.4.0/user/D09-reflect.md` and `docs/testing/v5.0.0/user/D12-reflect.md`. No option of the `run` command is added, removed or renamed, so `tests/cli/reflect/test_docs_cli_parity.py` keeps passing unchanged.
Start sha: 31864883e3516bd4ddb5f5b7db259764b0a81dc5
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/reflect/commands.py b/src/superclaude/cli/reflect/commands.py
@@ -466,6 +466,21 @@ def run(
             )
         except OSError:
             pass
+        # Expected configuration failures (missing T2 proxy env, model pool too
+        # small for the reviewer count) are blocked results, not crashes: exit
+        # with the BLOCKED code. Every other exception still propagates.
+        from superclaude.cli.swarm.commands import ModelPoolTooSmallError
+        from superclaude.cli.swarm.transports.openai_compat import TransportEnvError
+
+        if isinstance(exc, (TransportEnvError, ModelPoolTooSmallError)):
+            blocked_exit = blocked.verdict.exit_code
+            if not (config.dry_run or config.print_command):
+                _write_exit_sentinel(config.output_dir, blocked_exit)
+            click.echo(
+                f"reflect: {blocked.verdict.value} ({blocked.reason}): {exc}",
+                err=True,
+            )
+            sys.exit(blocked_exit)
         raise
     exit_code = result.verdict.exit_code
 
Codegraph context: index_state: fresh; checked_at: 2026-12-22T02:14:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-564; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-564. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: `_write_exit_sentinel` (signature unchanged; its only production caller is the `run` command in the same file); no other changed symbol has dependents outside the touched file.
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
