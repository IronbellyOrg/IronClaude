0f17381167304a9c99b2cc8beebb77ac19691a01
Review one task for spec compliance.

Task brief: Task 2: Add `_TIER2_DEPTHS` and `ReflectRunner._uses_ensemble_route()` and use it in `_audit_once`. In `src/superclaude/cli/reflect/runner.py` add the module-level constant `_TIER2_DEPTHS = frozenset({"standard", "deep"})` and the method `ReflectRunner._uses_ensemble_route(self) -> bool` returning `self.config.depth in _TIER2_DEPTHS and ClaudeProcess is _ProductionClaudeProcess`, reading the global `ClaudeProcess` at call time (never bound at import or in `__init__`). In `_audit_once` (currently `runner.py:511`) write `expected_tier = 2 if config.depth in _TIER2_DEPTHS else 1` (the value `derive_verdict` still needs, `runner.py:574`) and replace the inline test `if expected_tier == 2 and ClaudeProcess is _ProductionClaudeProcess:` (currently `runner.py:538`) with `if self._uses_ensemble_route():`. Do not change the body of either branch, `_build_prompt()` or `_claude_argv_preview()`. The existing direct callers of `_audit_once()` are `ReflectRunner.run` at `runner.py:746` and the tests `test_i11_production_audit_once_routes_tier2_to_ensemble` and `test_i11b_tier1_audit_once_does_not_call_ensemble` in `tests/cli/reflect/test_ensemble_stub_integration.py`.
Acceptance criteria (ids T2.AC1 to T2.AC4):
T2.AC1: `src/superclaude/cli/reflect/runner.py` contains `_TIER2_DEPTHS`, `_uses_ensemble_route` and exactly one use of the predicate `ClaudeProcess is _ProductionClaudeProcess` (inside `_uses_ensemble_route`); `_audit_once` calls `self._uses_ensemble_route()` and still computes `expected_tier` for `derive_verdict`.
T2.AC2: `uv run pytest tests/cli/reflect -q -p no:cacheprovider --deselect tests/cli/reflect/test_preview_matches_process.py` passes, including `test_ensemble_stub_integration.py::test_i11_production_audit_once_routes_tier2_to_ensemble`, `test_ensemble_stub_integration.py::test_i11b_tier1_audit_once_does_not_call_ensemble`, `test_no_nesting_guard.py` and `test_cli_smoke.py`, so the launch behaviour of every route is unchanged.
T2.AC3: The route-predicate truth-table test of the new module (depth `standard`, `deep` and `quick` against the production class and a patched class) passes.
T2.AC4: Start state: none, launch path unchanged: src/superclaude/cli/reflect/runner.py:542
Global constraints: (the plan's `## Constraints` section)
- Production edits are confined to `src/superclaude/cli/reflect/runner.py`; `src/superclaude/cli/reflect/ensemble.py`, `fallback.py`, `models.py`, `contract.py`, `commands.py` and `src/superclaude/cli/pipeline/process.py` are not edited.
- Outside the plan's own `./artifacts/` folder, the whole change touches only these five files: `src/superclaude/cli/reflect/runner.py`, `tests/cli/reflect/test_preview_matches_process.py`, `tests/cli/reflect/test_promote_plumbing.py`, `docs/guides/reflect-cli-tools-guide.md` and `docs/testing/release/G03-review-reflect.md`; every other file is read as evidence and not changed.
- The preview never constructs `ClaudeProcess`, never creates the output directory, never calls `_child_env()`, `create_review_snapshot`, a transport factory or `run_tier2_ensemble`, and reads no environment variable (FR-12).
- The routing rule stays exactly as before: the ensemble route is taken only when the depth is `standard` or `deep` and `ClaudeProcess` is the genuine production primitive `_ProductionClaudeProcess`; the global `ClaudeProcess` is read at call time.
- `ReflectRunner._build_prompt()` and `ReflectRunner._claude_argv_preview()` stay byte-identical; code in `runner.py` must not contain the substrings `subagent`, `Task(`, `import anthropic`, `from anthropic` or `Popen(`, must not import `subprocess`, and must keep containing `ClaudeProcess`, `_apply_remediation` and `/sc:implement ` (`tests/cli/reflect/test_no_nesting_guard.py`).
- The tests fake the process boundary only by replacing the name `subprocess` inside `superclaude.cli.pipeline.process` with a `types.SimpleNamespace`; they never patch `process_mod.subprocess.Popen` (that is the shared standard-library module that `src/superclaude/cli/reflect/config.py` also uses for git) and never replace the production `ClaudeProcess` in the regression.
- Out of scope, never fixed here: `--tmux --print-command` is forwarded to the tmux launcher before the runner and its inner command drops both no-launch flags (`src/superclaude/cli/reflect/commands.py:431-432` and `:514-558`); the missing-credential exit code (issue 564); the stub-transport scorer launch (issue 565). The historical release records `docs/testing/v5.0.0/user/D12-reflect.md`, `docs/testing/v6.4.0/user/D09-reflect.md` and `docs/testing/master-51f0c9a1/user/D09-reflect.md` are not edited.
- The independent review of the implemented diff is owned by the session that runs this plan: after `/sc:implement` finishes it runs `/sc:reflect --mode post` on the diff with `./artifacts/t1-unfixed-fail.log` and `./artifacts/t3-regression-pass.log` as runtime proof and saves the verdict in `./artifacts/hc5-review.md`; `pipeline_hardening_verdict` stays `blocked` until that file shows a verdict.
Start sha: 0f17381167304a9c99b2cc8beebb77ac19691a01
Diff against the start snapshot: `git diff 0f17381167304a9c99b2cc8beebb77ac19691a01 -- src/superclaude/cli/reflect/runner.py` (the only tracked file changed by this task; repository root `/home/coder/workspaces/worktrees/IronClaude/issue-563`):
diff --git a/src/superclaude/cli/reflect/runner.py b/src/superclaude/cli/reflect/runner.py
index e78bc3e34..4b04eda8a 100644
--- a/src/superclaude/cli/reflect/runner.py
+++ b/src/superclaude/cli/reflect/runner.py
@@ -65,6 +65,10 @@ _FENCED_CODE_RE = re.compile(
     r"^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[ \t]*$", re.MULTILINE | re.DOTALL
 )
 
+# Depths whose audit runs as the Tier-2 reviewer ensemble. ``resolve_config`` floors
+# ``quick`` to ``standard``, so every CLI run falls in this set.
+_TIER2_DEPTHS = frozenset({"standard", "deep"})
+
 
 class _IndentDumper(yaml.SafeDumper):
     """SafeDumper that indents block sequences under their key (yamllint-conformant).
@@ -508,6 +512,18 @@ class ReflectRunner:
 
     # -- orchestration ----------------------------------------------------
 
+    def _uses_ensemble_route(self) -> bool:
+        """True when the audit takes the Tier-2 ensemble route (spec section 9).
+
+        The route needs a Tier-2 depth AND the genuine production ``ClaudeProcess``;
+        a test double that replaced the global keeps the Tier-1 launch path. The
+        global is read here, at call time, so a patched ``runner.ClaudeProcess`` is
+        seen. The launch and the dry-run preview both ask this one question.
+        """
+        return self.config.depth in _TIER2_DEPTHS and (
+            ClaudeProcess is _ProductionClaudeProcess
+        )
+
     def _audit_once(self) -> ReflectResult:
         """Launch one reflect audit, parse the pinned contract, derive verdict.
 
@@ -533,9 +549,9 @@ class ReflectRunner:
         expected_tier = 2 if config.depth in {"standard", "deep"} else 1
         config.output_dir.mkdir(parents=True, exist_ok=True)
-        if expected_tier == 2 and ClaudeProcess is _ProductionClaudeProcess:
+        if self._uses_ensemble_route():
             # FR-RH2.2: the ensemble builds the reflect-review lens brief per
             # worker from `config`; the `/sc:reflect` slash command is a
             # Claude-Code artifact, not a proxy-worker prompt, so it is NOT passed.
Untracked files created by this task, to be read from disk (package folder `/home/coder/workspaces/worktrees/IronClaude/issue-563/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-034024`, the base for `./artifacts/` tokens): `./artifacts/t2-reflect-suite.log`, `./artifacts/t2-truth-table.log` and `./artifacts/t2-named-tests.log`. The new test module `tests/cli/reflect/test_preview_matches_process.py` is from Task 1 (already complete), not part of this task's diff.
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
