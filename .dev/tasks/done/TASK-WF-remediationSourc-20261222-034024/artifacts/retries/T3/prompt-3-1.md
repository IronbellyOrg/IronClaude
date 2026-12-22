e0d5e5e0905a8b45ef59253965535de809012dfa
Review one task for spec compliance.

Task brief: Task 3: Add `ReflectRunner._preview_text()` and print it from `run()` instead of the Tier-1 prompt. In `src/superclaude/cli/reflect/runner.py` add `ReflectRunner._preview_text(self) -> str` exactly as the sections "Design details the plan must carry" and "Files" of `./source.md` describe. On the legacy route (`not self._uses_ensemble_route()`) it returns `self._claude_argv_preview() + "\n" + self._build_prompt()`. On the ensemble route it returns, built only from `build_worker_prompt(config)`, `build_adversarial_prompt(symbolic_paths, config.output_dir / ADVERSARIAL_SUBRUN_DIR)`, `self._claude_argv_preview()` and the config: the line `Tier 2 ensemble route (preview only: nothing is launched and no output directory is created)`; the line `depth=<...> transport=<...> reviewers=<...> fallback=<off | on (ladder <a> -> <b>)> isolate_reviewers=<on | off>`; the line `Set but carried by no reviewer or scorer prompt on this route: ...` only when a frontmatter spec, an executor model, `--no-reachability` or `--fix` is set (worded so that `--spec` and `--executor-model` are not presented as `run` options and without any claim about what `--fix` does later); the section `[1/2] REVIEWERS - sent through the transport (not through claude); the same brief goes to every reviewer slot and to every fallback reviewer` with the brief between the markers `--- reviewer brief ---` and `--- end reviewer brief ---`; and the section `[2/2] SCORER (conditional: runs only when at least 2 reviewers succeed; with reviewers=1 that needs fallback reviewers to succeed after a primary failure)` with the lines `argv: ...` and `stdin: ...` and a note that reviewer paths are symbolic. `symbolic_paths` is `f"{config.output_dir / SWARM_SUBRUN_DIR}/{REFLECT_REVIEW_LENS}-{i:02d}-<model>.final.md"` for `i in range(max(config.reviewers, 2))`. Extend the existing `from .ensemble import run_tier2_ensemble` import with `ADVERSARIAL_SUBRUN_DIR`, `SWARM_SUBRUN_DIR`, `REFLECT_REVIEW_LENS`, `build_worker_prompt` and `build_adversarial_prompt` (all already defined in `src/superclaude/cli/reflect/ensemble.py`). In `run()` delete the eager `prompt = self._build_prompt()` and replace the two prints at the print gate with `print(self._preview_text())`; the gate stays after `preflight(config)` and before `_child_env()`. No label or comment in the new code may contain the substrings listed in the Constraints.
Acceptance criteria (ids T3.AC1 to T3.AC5):
T3.AC1: `uv run pytest tests/cli/reflect/test_preview_matches_process.py -q -p no:cacheprovider` passes in full (all parametrized preview-arm and real-arm cases, the legacy-route test, the no-credentials test, the unreadable and large tasklist tests and the options-line test), and its output is saved to `./artifacts/t3-regression-pass.log`, whose first line is the command; this is the positive witness paired with `./artifacts/t1-unfixed-fail.log`.
T3.AC2: On the ensemble route the preview output contains neither `/sc:reflect` nor `--no-promote`, shows the argv only inside the scorer section, and equals the real process input: the scorer argv equals the `argv:` line, the scorer stdin equals the `stdin:` line except for the two reviewer path lists (compared by parent directory, basename pattern and index sequence), and the reviewer prompt equals the text between the two brief markers.
T3.AC3: `uv run pytest tests/cli/reflect -q -p no:cacheprovider` fails at most in the tests that Task 4 edits (`test_default_promote_is_on_regression_guard` is expected to fail until then) and nowhere else; `test_no_nesting_guard.py`, `test_cli_smoke.py`, `test_ensemble_unit.py`, `test_ensemble_stub_integration.py` and the fallback tests pass.
T3.AC4: `src/superclaude/cli/reflect/runner.py` does not import `subprocess`, still contains `ClaudeProcess`, `_apply_remediation` and `/sc:implement `, and the preview path creates no output directory (the preview-arm test asserts the directory does not exist).
T3.AC5: Start state: none, launch path unchanged: src/superclaude/cli/reflect/runner.py:542
Global constraints: (the plan's `## Constraints` section)
- Production edits are confined to `src/superclaude/cli/reflect/runner.py`; `src/superclaude/cli/reflect/ensemble.py`, `fallback.py`, `models.py`, `contract.py`, `commands.py` and `src/superclaude/cli/pipeline/process.py` are not edited.
- Outside the plan's own `./artifacts/` folder, the whole change touches only these five files: `src/superclaude/cli/reflect/runner.py`, `tests/cli/reflect/test_preview_matches_process.py`, `tests/cli/reflect/test_promote_plumbing.py`, `docs/guides/reflect-cli-tools-guide.md` and `docs/testing/release/G03-review-reflect.md`; every other file is read as evidence and not changed.
- The preview never constructs `ClaudeProcess`, never creates the output directory, never calls `_child_env()`, `create_review_snapshot`, a transport factory or `run_tier2_ensemble`, and reads no environment variable (FR-12).
- The routing rule stays exactly as before: the ensemble route is taken only when the depth is `standard` or `deep` and `ClaudeProcess` is the genuine production primitive `_ProductionClaudeProcess`; the global `ClaudeProcess` is read at call time.
- `ReflectRunner._build_prompt()` and `ReflectRunner._claude_argv_preview()` stay byte-identical; code in `runner.py` must not contain the substrings `subagent`, `Task(`, `import anthropic`, `from anthropic` or `Popen(`, must not import `subprocess`, and must keep containing `ClaudeProcess`, `_apply_remediation` and `/sc:implement ` (`tests/cli/reflect/test_no_nesting_guard.py`).
- The tests fake the process boundary only by replacing the name `subprocess` inside `superclaude.cli.pipeline.process` with a `types.SimpleNamespace`; they never patch `process_mod.subprocess.Popen` (that is the shared standard-library module that `src/superclaude/cli/reflect/config.py` also uses for git) and never replace the production `ClaudeProcess` in the regression.
- Out of scope, never fixed here: `--tmux --print-command` is forwarded to the tmux launcher before the runner and its inner command drops both no-launch flags (`src/superclaude/cli/reflect/commands.py:431-432` and `:514-558`); the missing-credential exit code (issue 564); the stub-transport scorer launch (issue 565). The historical release records `docs/testing/v5.0.0/user/D12-reflect.md`, `docs/testing/v6.4.0/user/D09-reflect.md` and `docs/testing/master-51f0c9a1/user/D09-reflect.md` are not edited.
- The independent review of the implemented diff is owned by the session that runs this plan: after `/sc:implement` finishes it runs `/sc:reflect --mode post` on the diff with `./artifacts/t1-unfixed-fail.log` and `./artifacts/t3-regression-pass.log` as runtime proof and saves the verdict in `./artifacts/hc5-review.md`; `pipeline_hardening_verdict` stays `blocked` until that file shows a verdict.
Start sha: e0d5e5e0905a8b45ef59253965535de809012dfa
Diff against the start snapshot: `git diff e0d5e5e0905a8b45ef59253965535de809012dfa -- src/superclaude/cli/reflect/runner.py` (the only tracked file changed by this task; repository root `/home/coder/workspaces/worktrees/IronClaude/issue-563`).
diff --git a/src/superclaude/cli/reflect/runner.py b/src/superclaude/cli/reflect/runner.py
index 4b04eda8a..62381f582 100644
--- a/src/superclaude/cli/reflect/runner.py
+++ b/src/superclaude/cli/reflect/runner.py
@@ -33,7 +33,14 @@ from superclaude.cli.pipeline.process import ClaudeProcess as _ProductionClaudeP
 
 from .config import create_review_snapshot, teardown_review_snapshot
 from .contract import classify_fix, derive_verdict, parse_contract
-from .ensemble import run_tier2_ensemble
+from .ensemble import (
+    ADVERSARIAL_SUBRUN_DIR,
+    REFLECT_REVIEW_LENS,
+    SWARM_SUBRUN_DIR,
+    build_adversarial_prompt,
+    build_worker_prompt,
+    run_tier2_ensemble,
+)
 from .models import ReflectConfig, ReflectResult, Verdict
 
 # The three model-class aliases reflect resolves at Wave 0 for Tier-2 topology.
@@ -510,6 +517,79 @@ class ReflectRunner:
             argv += f" --model {config.model}"
         return argv
 
+    def _preview_text(self) -> str:
+        """Render what ``--print-command`` / ``--dry-run`` print for the route that runs.
+
+        Launch-free (FR-12): it builds text only. It never constructs a process,
+        creates the output directory, reads the environment or builds a transport.
+        On the legacy route the text is the argv line plus the ``/sc:reflect`` prompt.
+        On the ensemble route it is the reviewer brief (sent through the transport)
+        and the conditional scorer (``claude`` argv plus ``/sc:adversarial`` stdin);
+        the reviewer paths in the scorer stdin are symbolic because the real files
+        do not exist yet.
+        """
+        config = self.config
+        argv = self._claude_argv_preview()
+        if not self._uses_ensemble_route():
+            return argv + "\n" + self._build_prompt()
+
+        if config.tier2_fallback_enabled:
+            fallback = f"on (ladder {' -> '.join(config.tier2_fallback_ladder)})"
+        else:
+            fallback = "off"
+        isolate = "on" if config.isolate_reviewers else "off"
+        # Settings that reach neither a reviewer brief nor the scorer stdin here.
+        unused = []
+        if config.spec_path is not None:
+            unused.append("spec_path")
+        if config.executor_model:
+            unused.append("executor_model")
+        if not config.reachability:
+            unused.append("--no-reachability")
+        if config.fix:
+            unused.append("--fix")
+
+        swarm_dir = config.output_dir / SWARM_SUBRUN_DIR
+        symbolic_paths = [
+            f"{swarm_dir}/{REFLECT_REVIEW_LENS}-{i:02d}-<model>.final.md"
+            for i in range(max(config.reviewers, 2))
+        ]
+        scorer_stdin = build_adversarial_prompt(
+            symbolic_paths, config.output_dir / ADVERSARIAL_SUBRUN_DIR
+        )
+
+        lines = [
+            "Tier 2 ensemble route (preview only: nothing is launched and no "
+            "output directory is created)",
+            f"depth={config.depth} transport={config.transport} "
+            f"reviewers={config.reviewers} fallback={fallback} "
+            f"isolate_reviewers={isolate}",
+        ]
+        if unused:
+            lines.append(
+                "Set but carried by no reviewer or scorer prompt on this route: "
+                + ", ".join(unused)
+            )
+        lines += [
+            "",
+            "[1/2] REVIEWERS - sent through the transport (not through claude); "
+            "the same brief goes to every reviewer slot and to every fallback "
+            "reviewer",
+            "--- reviewer brief ---",
+            build_worker_prompt(config),
+            "--- end reviewer brief ---",
+            "",
+            "[2/2] SCORER (conditional: runs only when at least 2 reviewers "
+            "succeed; with reviewers=1 that needs fallback reviewers to succeed "
+            "after a primary failure)",
+            f"argv: {argv}",
+            f"stdin: {scorer_stdin}",
+            "note: the reviewer paths above are symbolic (an upper bound); the "
+            f"real files are {swarm_dir}/{REFLECT_REVIEW_LENS}-00-<model>.final.md "
+            f"and, for fallback reviewers, under {swarm_dir}/fallback-<slot>/",
+        ]
+        return "\n".join(lines)
+
     # -- orchestration ----------------------------------------------------
 
     def _uses_ensemble_route(self) -> bool:
@@ -657,14 +737,11 @@ class ReflectRunner:
         # (1) Preflight (no ClaudeProcess construction -- FR-12 safe).
         blocker = preflight(config)
 
-        # (2) Build the slash prompt.
-        prompt = self._build_prompt()
-
-        # (3) Dry-run / print-command: print and return WITHOUT launching.
-        #     ClaudeProcess is never constructed in this path (FR-12).
+        # (2) Dry-run / print-command: print the plan of the route that would run
+        #     and return WITHOUT launching. ClaudeProcess is never constructed in
+        #     this path (FR-12).
         if config.print_command or config.dry_run:
-            print(self._claude_argv_preview())
-            print(prompt)
+            print(self._preview_text())
             return ReflectResult(
                 verdict=Verdict.PASS,

Untracked files created by this task, to be read from disk (package folder `/home/coder/workspaces/worktrees/IronClaude/issue-563/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-034024`, the base for `./artifacts/` tokens): `./artifacts/t3-regression-pass.log` (the module run, 32 passed) and `./artifacts/t3-reflect-suite.log` (the whole reflect suite: 1 failed, 420 passed; the one failure is `test_promote_plumbing.py::test_default_promote_is_on_regression_guard`, which Task 4 edits). The new test module `tests/cli/reflect/test_preview_matches_process.py` is from Task 1 (already complete), not part of this task's diff.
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
