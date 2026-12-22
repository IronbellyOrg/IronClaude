a1fd86550cfcaf67f18ce7180e6b2154396cd053
Review one task for spec compliance.

Task brief: ## Task 6: Make the two ruff-running test files call the launcher

Depends on: Task 2

Both files run ruff to check that the TID251 import ban for `anthropic` still fires. Once ruff leaves the dev extra, `sys.executable -m ruff` has no module (this checkout's venv prints `No module named ruff` today) and `uv run ruff` would fall back to whatever ruff is on PATH.

In `tests/cli/eval/test_ban_import_rule.py`, change the command list in `_run_ruff` (def at line 39, `subprocess.run` at lines 49 to 55) from `["uv", "run", "ruff", "check", "--no-cache", str(target)]` to `[str(REPO_ROOT / "scripts" / "ruff.sh"), "check", "--no-cache", str(target)]` (`REPO_ROOT` is defined at line 34), and update the text that names `uv run ruff` at lines 5, 8, 14, 19, 40 and 80 so it names the launcher instead. The helper keeps its signature `(target: Path)` and its return type; its three callers `test_clean_tree_passes_ruff_check` (line 79), `test_synthetic_import_anthropic_is_flagged_by_ruff` (line 99) and `test_ban_message_references_fr_g1` (line 137) stay unchanged.

In `tests/cli/eval/test_claude_process_adapter.py`, in `test_ruff_flags_synthetic_anthropic_import_under_cli_eval` (line 417) replace the first three list items `sys.executable, "-m", "ruff"` of the command at lines 435 to 448 with `str(REPO_ROOT / "scripts" / "ruff.sh")`, and do the same in `test_ruff_passes_on_real_adapter_module` (line 463, command at lines 466 to 475); `REPO_ROOT` is defined at line 59. Update the wording at lines 9 and 420 that names `uv run ruff` or `ruff check`. Remove the `sys` import only if nothing else in the file uses it.

Covers: REQ-618002

Acceptance criteria:
- `grep -nE '"-m"|sys\.executable, *"-m"' tests/cli/eval/test_claude_process_adapter.py` finds no ruff command, and `grep -n '"uv", "run", "ruff"' tests/cli/eval/test_ban_import_rule.py` prints nothing.
- `uv run pytest tests/cli/eval/test_ban_import_rule.py tests/cli/eval/test_claude_process_adapter.py -v` passes in this checkout, whose venv has no ruff; the two files now need `uvx` on PATH (`command -v uvx` prints `/usr/local/bin/uvx` here) and a cached or downloadable ruff 0.17.7.
- The synthetic `import anthropic` probes are still flagged with TID251 and the real adapter module `src/superclaude/cli/eval/claude_process.py` still passes the ban rule, so the import ban is still enforced.
- `scripts/ruff.sh format --check tests/cli/eval/test_ban_import_rule.py tests/cli/eval/test_claude_process_adapter.py` exits 0, so these two edited Python files are already formatted and the reformat task inherits no failure from them.

AC ids (source order):
T6.AC1: `grep -nE '"-m"|sys\.executable, *"-m"' tests/cli/eval/test_claude_process_adapter.py` finds no ruff command, and `grep -n '"uv", "run", "ruff"' tests/cli/eval/test_ban_import_rule.py` prints nothing.
T6.AC2: `uv run pytest tests/cli/eval/test_ban_import_rule.py tests/cli/eval/test_claude_process_adapter.py -v` passes in this checkout, whose venv has no ruff; the two files now need `uvx` on PATH (`command -v uvx` prints `/usr/local/bin/uvx` here) and a cached or downloadable ruff 0.17.7.
T6.AC3: The synthetic `import anthropic` probes are still flagged with TID251 and the real adapter module `src/superclaude/cli/eval/claude_process.py` still passes the ban rule, so the import ban is still enforced.
T6.AC4: `scripts/ruff.sh format --check tests/cli/eval/test_ban_import_rule.py tests/cli/eval/test_claude_process_adapter.py` exits 0, so these two edited Python files are already formatted and the reformat task inherits no failure from them.
Global constraints: ## Constraints

- Edit installed skill and template text under `src/superclaude/` only, then run `make sync-dev`; the copies under `.claude/` are generated, ignored by git, and must never be staged.
- Do not add an `exclude` for Markdown or for any other new path to `[tool.ruff.format]` in `pyproject.toml`; leave the `[tool.ruff]`, `[tool.ruff.format]` and `[tool.ruff.lint]` tables (lines 175 to 220) unchanged.
- Do not edit the private Coder repository; the matching Coder change is only described in the decision record of the last task.
- Do not add a guard test file for the version source, and do not add an environment variable or any second place that names a ruff version.
- The `/sc:pr-submit` skill text must not name `scripts/ruff.sh`: the skill is installed into other projects that have neither the script nor the version file.
- The ruff version is `0.17.7`, the version the Coder workspace has today (`ruff --version` prints `ruff 0.17.7`); every reformat in this plan is produced by that version through the launcher.
- Dated records that quote 0.15.20 (`docs/designs/issue-watcher.md` lines 97 and 841, `docs/testing/v6.0.0/post-release-report.md` line 141) and `scripts/dependency_baseline.txt` stay unchanged.
- `uv.lock` is not tracked (it is ignored by `.gitignore`), so it has no edit.
- Every acceptance check below must be able to pass at the point where its own task ends: a check that needs the result of a later task is placed in that later task. The full-suite run and the format-gate runs are therefore in the last file-changing task.
- No task commits anything, and no task stages anything except the one `git add scripts/ruff.sh` of Task 2's mode check (D-1). The step that publishes the work stages every changed path, `scripts/ruff.sh` and `.ruff-version` included, and never a path under `.claude/`.
Start sha: a1fd86550cfcaf67f18ce7180e6b2154396cd053
Diff against the start snapshot: 
diff --git a/tests/cli/eval/test_ban_import_rule.py b/tests/cli/eval/test_ban_import_rule.py
index d593bedd5..dd8208e95 100644
--- a/tests/cli/eval/test_ban_import_rule.py
+++ b/tests/cli/eval/test_ban_import_rule.py
@@ -2,21 +2,21 @@
 
 Pins the FR-G1 static contract: anywhere under ``src/superclaude/cli/eval/``,
 an ``import anthropic`` (or any of the explicitly-banned attribute paths)
-must fail ``uv run ruff check`` with TID251 (``flake8-tidy-imports``
+must fail ``scripts/ruff.sh check`` with TID251 (``flake8-tidy-imports``
 banned-api). Coverage:
 
-* **Clean tree exits 0.** ``uv run ruff check src/superclaude/cli/eval/``
+* **Clean tree exits 0.** ``scripts/ruff.sh check src/superclaude/cli/eval/``
   against the unmodified source tree must exit with status 0. Together
   with the synthetic-injection branch below, this pins that the ban
   rule is *configured* and *not silently no-op*.
 * **Synthetic ``import anthropic`` exits non-zero.** A throwaway file
   is written under ``src/superclaude/cli/eval/_probe_synth/`` with a
-  single ``import anthropic`` line; ``uv run ruff check`` must exit
+  single ``import anthropic`` line; ``scripts/ruff.sh check`` must exit
   non-zero and the output must mention ``TID251`` and ``anthropic``.
   The probe file is removed in a ``finally`` block so the tree returns
   to the clean state regardless of test outcome.
 
-The test deliberately uses subprocess invocations of ``uv run ruff``
+The test deliberately uses subprocess invocations of ``scripts/ruff.sh``
 instead of importing ruff in-process because (a) the linter behaviour we
 are pinning is the **CLI** invocation invoked by CI / pre-commit hooks
 and (b) ruff's Python API surface is not part of its public contract,
@@ -37,7 +37,7 @@ PROBE_DIR = EVAL_PKG / "_probe_synth_ban_import_rule"
 
 
 def _run_ruff(target: Path) -> subprocess.CompletedProcess[str]:
-    """Run ``uv run ruff check <target>`` capturing exit code and output.
+    """Run ``scripts/ruff.sh check <target>`` capturing exit code and output.
 
     Uses ``--no-cache`` so a previous run that cached a clean result
     cannot mask a freshly-injected ``import anthropic``. We deliberately
@@ -47,7 +47,7 @@ def _run_ruff(target: Path) -> subprocess.CompletedProcess[str]:
     """
 
     return subprocess.run(
-        ["uv", "run", "ruff", "check", "--no-cache", str(target)],
+        [str(REPO_ROOT / "scripts" / "ruff.sh"), "check", "--no-cache", str(target)],
         capture_output=True,
         text=True,
         cwd=str(REPO_ROOT),
@@ -77,7 +77,7 @@ def cleanup_probe_dir():
 
 
 def test_clean_tree_passes_ruff_check(cleanup_probe_dir):
-    """``uv run ruff check src/superclaude/cli/eval/`` exits 0 on master.
+    """``scripts/ruff.sh check src/superclaude/cli/eval/`` exits 0 on master.
 
     The cleanup fixture guarantees no stale probe file is present at
     the start of this test, so a failure here is a real lint regression
diff --git a/tests/cli/eval/test_claude_process_adapter.py b/tests/cli/eval/test_claude_process_adapter.py
index 5e800baad..c3cb31c26 100644
--- a/tests/cli/eval/test_claude_process_adapter.py
+++ b/tests/cli/eval/test_claude_process_adapter.py
@@ -6,7 +6,7 @@ These tests pin the T02.19 acceptance criteria as executable assertions:
    ``cwd`` pinned, :meth:`HomeIsolation.env` injected, and stdout /
    stderr written to separate files. Verified via a fake ``claude``
    shim on PATH so the test is host-portable.
-2. ``uv run ruff check src/superclaude/cli/eval/`` flags any
+2. ``scripts/ruff.sh check src/superclaude/cli/eval/`` flags any
    ``anthropic`` SDK import under that subtree. Verified by writing a
    throwaway probe module under ``cli/eval/`` and running ruff
    programmatically; the probe is removed before the test returns
@@ -42,7 +42,6 @@ import os
 import shutil
 import stat
 import subprocess
-import sys
 from dataclasses import dataclass
 from pathlib import Path
 
@@ -417,7 +416,7 @@ def test_no_anthropic_imports_anywhere_under_cli_eval() -> None:
 def test_ruff_flags_synthetic_anthropic_import_under_cli_eval(
     tmp_path: Path,
 ) -> None:
-    """AC: ``ruff check src/superclaude/cli/eval/`` flags ``import anthropic``.
+    """AC: ``scripts/ruff.sh check src/superclaude/cli/eval/`` flags ``import anthropic``.
 
     The test writes a throwaway probe module under ``cli/eval/``,
     invokes ruff via subprocess, and asserts the TID251 ban-api rule
@@ -434,9 +433,7 @@ def test_ruff_flags_synthetic_anthropic_import_under_cli_eval(
     try:
         result = subprocess.run(
             [
-                sys.executable,
-                "-m",
-                "ruff",
+                str(REPO_ROOT / "scripts" / "ruff.sh"),
                 "check",
                 "--no-cache",
                 str(probe),
@@ -465,9 +462,7 @@ def test_ruff_passes_on_real_adapter_module() -> None:
 
     result = subprocess.run(
         [
-            sys.executable,
-            "-m",
-            "ruff",
+            str(REPO_ROOT / "scripts" / "ruff.sh"),
             "check",
             "--no-cache",
             "--select=TID251",
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t6-checks.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t6-checks.log
new file mode 100644
index 000000000..54263e564
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t6-checks.log
@@ -0,0 +1,23 @@
+== old command forms (expect none) ==
+grep1 exit=1 (1 means none)
+grep2 exit=1 (1 means none)
+== uv run ruff text left in the two files (expect none) ==
+grep3 exit=1 (1 means none)
+== venv has no ruff ==
+ruff module in venv: False
+uvx: /usr/local/bin/uvx
+== pytest ==
+tests/cli/eval/test_ban_import_rule.py::test_clean_tree_passes_ruff_check PASSED [  6%]
+tests/cli/eval/test_ban_import_rule.py::test_synthetic_import_anthropic_is_flagged_by_ruff PASSED [ 12%]
+tests/cli/eval/test_claude_process_adapter.py::test_construction_rejects_identical_output_and_error_files PASSED [ 62%]
+tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval PASSED [ 87%]
+tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module PASSED [ 93%]
+============================== 16 passed in 2.08s ==============================
+pytest rc=0
+== format check of the two edited files ==
+2 files already formatted
+rc=0
+== lint of the two edited files ==
+All checks passed!
+rc=0
+== stray probe files (expect none) ==

Codegraph context
index_state: fresh
checked_at: 2026-12-22T04:12:32Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-618
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-618
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed behaviour is the command list inside `_run_ruff` (tests/cli/eval/test_ban_import_rule.py:39); its signature `(target: Path)` and return type are unchanged. codegraph_callers (row locates code, confirmed by Grep) lists three callers, all in the touched file: test_clean_tree_passes_ruff_check (line 79), test_synthetic_import_anthropic_is_flagged_by_ruff (line 99), test_ban_message_references_fr_g1 (line 137). Dependents outside the touched set: none found. In tests/cli/eval/test_claude_process_adapter.py two test functions changed their ruff command lists in place.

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
