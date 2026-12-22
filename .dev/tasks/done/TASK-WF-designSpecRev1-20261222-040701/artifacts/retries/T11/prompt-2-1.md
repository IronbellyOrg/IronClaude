39aba6cb075936e1284baa27f8c0672aad0c31dc
Review one task for spec compliance.

Task brief: ## Task 11: Reformat the seven files with ruff 0.17.7, sync the mirrors and run the full checks

Depends on: Task 3, Task 4, Task 5, Task 6, Task 7, Task 8, Task 9, Task 10

Run `scripts/ruff.sh format --force-exclude` on exactly these seven paths, as the last text-changing step so that the final bytes are formatted: `src/superclaude/examples/release-spec-template.md`, `src/superclaude/templates/documents/release-spec-template.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`, `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`, `repro/boundary_fork_repro.py` (layout only). Markdown stays in the formatter's scope. Then run `make sync-dev` to copy `src/` to the ignored mirrors. Baseline measured today at 0.17.7: the format check flags 6 files under `src/ tests/` and 7 under `.`; ruff 0.17.7 formats only the Python code blocks inside the Markdown files (quote style, wrapped long calls) and changes one template text: `{{SC_PLACEHOLDER:data_model_code}}` becomes `{{SC_PLACEHOLDER: data_model_code}}` at `src/superclaude/examples/release-spec-template.md` line 142 and `src/superclaude/templates/documents/release-spec-template.md` line 140. Of the twelve files the issue names, six no longer exist, so only the six present Markdown files and the one Python file are formatted. This task stages nothing. After the format pass, run the full checks of the criteria below: they are the proof for the whole plan, so they run here, once, on the final bytes.

Covers: REQ-618004, REQ-618005

Acceptance criteria:
- `scripts/ruff.sh format --check src/ tests/` exits 0 and `scripts/ruff.sh format --check .` exits 0 (the first flagged 6 files and the second 7 before this task); `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh check .` both report "All checks passed!".
- The changes this task made (the difference from the task-start snapshot that the executor records) touch only the seven listed paths; `grep -c '{{SC_PLACEHOLDER:' src/superclaude/examples/release-spec-template.md src/superclaude/templates/documents/release-spec-template.md` prints the same count per file as before the task, and no Python file under `src/`, `tests/` or `scripts/` parses `SC_PLACEHOLDER` (`grep -rn SC_PLACEHOLDER --include=*.py src tests scripts` prints nothing).
- `repro/boundary_fork_repro.py` changes layout only: `uv run python -c "import ast,subprocess,sys; old=subprocess.check_output(['git','show','HEAD:repro/boundary_fork_repro.py'],text=True); new=open('repro/boundary_fork_repro.py').read(); sys.exit(ast.dump(ast.parse(old)) != ast.dump(ast.parse(new)))"` exits 0, which means the syntax tree is identical to the one at `HEAD`.
- `uvx pre-commit run ruff-format --all-files` exits 0 and `git status --porcelain src/superclaude/cli/review/decide/eval/` prints nothing, so the hook agrees with the format pass and the frozen scorers were not touched.
- The two forms of the VG-4 gate, taken exactly as written in the item that begins with the bold marker `**VG-4**` of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, both pass and their two exit codes are written to `./artifacts/t11-vg4-forms.log`: first `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` at the repository root exits 0; second, in a temporary project (created with `mktemp -d` under `/tmp`, outside the worktree and outside `./artifacts/`, and deleted after the check; D-3) that has no `.ruff-version`, a `pyproject.toml` with `[project]` (name `vg4-probe`, version `0`, dependencies `ruff==0.17.7`) and `[tool.uv] package = false`, and formatted files `src/a.py` and `tests/b.py`, `uv run ruff format --check src/ tests/` exits 0.
- `make sync-dev` then `make verify-sync` exit 0, `git status --porcelain` shows no path under `.claude/` as staged, and `uv run pytest tests/unit/test_cli_install.py -v` passes (it lists the release-spec template by name).
- `make test` is started only after every other bullet of this task has passed, is run once, alone, in the background with no other command running until it exits, its stray byproducts are removed afterwards (D-5), and only its summary and failure lines are kept (no whole verbose log); it passes, or every remaining failure is shown to fail identically on a clean copy of `origin/integration` (made with `git archive origin/integration` into a fresh `mktemp -d` directory under `/tmp`, with `make sync-dev` run there, then only the failing tests run and compared by name and message; D-6) and is named with that proof, which is also how the decision record names it.

AC ids (source order):
T11.AC1: `scripts/ruff.sh format --check src/ tests/` exits 0 and `scripts/ruff.sh format --check .` exits 0 (the first flagged 6 files and the second 7 before this task); `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh check .` both report "All checks passed!".
T11.AC2: The changes this task made (the difference from the task-start snapshot that the executor records) touch only the seven listed paths; `grep -c '{{SC_PLACEHOLDER:' src/superclaude/examples/release-spec-template.md src/superclaude/templates/documents/release-spec-template.md` prints the same count per file as before the task, and no Python file under `src/`, `tests/` or `scripts/` parses `SC_PLACEHOLDER` (`grep -rn SC_PLACEHOLDER --include=*.py src tests scripts` prints nothing).
T11.AC3: `repro/boundary_fork_repro.py` changes layout only: `uv run python -c "import ast,subprocess,sys; old=subprocess.check_output(['git','show','HEAD:repro/boundary_fork_repro.py'],text=True); new=open('repro/boundary_fork_repro.py').read(); sys.exit(ast.dump(ast.parse(old)) != ast.dump(ast.parse(new)))"` exits 0, which means the syntax tree is identical to the one at `HEAD`.
T11.AC4: `uvx pre-commit run ruff-format --all-files` exits 0 and `git status --porcelain src/superclaude/cli/review/decide/eval/` prints nothing, so the hook agrees with the format pass and the frozen scorers were not touched.
T11.AC5: The two forms of the VG-4 gate, taken exactly as written in the item that begins with the bold marker `**VG-4**` of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, both pass and their two exit codes are written to `./artifacts/t11-vg4-forms.log`: first `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` at the repository root exits 0; second, in a temporary project (created with `mktemp -d` under `/tmp`, outside the worktree and outside `./artifacts/`, and deleted after the check; D-3) that has no `.ruff-version`, a `pyproject.toml` with `[project]` (name `vg4-probe`, version `0`, dependencies `ruff==0.17.7`) and `[tool.uv] package = false`, and formatted files `src/a.py` and `tests/b.py`, `uv run ruff format --check src/ tests/` exits 0.
T11.AC6: `make sync-dev` then `make verify-sync` exit 0, `git status --porcelain` shows no path under `.claude/` as staged, and `uv run pytest tests/unit/test_cli_install.py -v` passes (it lists the release-spec template by name).
T11.AC7: `make test` is started only after every other bullet of this task has passed, is run once, alone, in the background with no other command running until it exits, its stray byproducts are removed afterwards (D-5), and only its summary and failure lines are kept (no whole verbose log); it passes, or every remaining failure is shown to fail identically on a clean copy of `origin/integration` (made with `git archive origin/integration` into a fresh `mktemp -d` directory under `/tmp`, with `make sync-dev` run there, then only the failing tests run and compared by name and message; D-6) and is named with that proof, which is also how the decision record names it.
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
Start sha: 39aba6cb075936e1284baa27f8c0672aad0c31dc
Diff against the start snapshot: 
diff --git a/repro/boundary_fork_repro.py b/repro/boundary_fork_repro.py
index f21659a24..35d823285 100644
--- a/repro/boundary_fork_repro.py
+++ b/repro/boundary_fork_repro.py
@@ -17,6 +17,7 @@ faulthandler is enabled so a SIGSEGV prints the faulting thread's Python stack,
 and a dump_traceback_later watchdog catches a fork deadlock (the other failure
 mode of the same bug). Either outcome confirms the pattern is unsafe.
 """
+
 from __future__ import annotations
 
 import faulthandler
@@ -53,8 +54,12 @@ def summarizer_thread():
     """Mimic SummaryWorker daemon: concurrent fork via subprocess.run (no preexec)."""
     while not stop.is_set():
         try:
-            subprocess.run([TRUE_BIN], stdout=subprocess.DEVNULL,
-                           stderr=subprocess.DEVNULL, check=False)
+            subprocess.run(
+                [TRUE_BIN],
+                stdout=subprocess.DEVNULL,
+                stderr=subprocess.DEVNULL,
+                check=False,
+            )
             progress["summarizer_forks"] += 1
         except Exception:
             pass
@@ -62,13 +67,14 @@ def summarizer_thread():
 
 def spawn_next_phase(i: int):
     """Mimic ClaudeProcess.start(): the main-thread fork carrying the unsafe flag."""
-    kwargs = dict(stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
-                  stderr=subprocess.DEVNULL)
+    kwargs = dict(
+        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
+    )
     if MODE == "unsafe":
         if hasattr(os, "setpgrp"):
-            kwargs["preexec_fn"] = os.setpgrp          # <-- process.py:190
+            kwargs["preexec_fn"] = os.setpgrp  # <-- process.py:190
     else:
-        kwargs["start_new_session"] = True             # <-- proposed fix
+        kwargs["start_new_session"] = True  # <-- proposed fix
     p = subprocess.Popen([TRUE_BIN], **kwargs)
     try:
         p.stdin.close()
@@ -78,8 +84,10 @@ def spawn_next_phase(i: int):
 
 
 def main() -> int:
-    print(f"[repro] MODE={MODE} ITERS={ITERS} pid={os.getpid()} true={TRUE_BIN}",
-          flush=True)
+    print(
+        f"[repro] MODE={MODE} ITERS={ITERS} pid={os.getpid()} true={TRUE_BIN}",
+        flush=True,
+    )
     # Rich Live auto-refresh background thread, exactly like tui.py
     try:
         from rich.console import Console
@@ -98,7 +106,9 @@ def main() -> int:
         live = Live(render(), console=console, refresh_per_second=2, screen=False)
         live.start()
     except Exception as exc:  # pragma: no cover
-        print(f"[repro] Rich Live unavailable ({exc}); continuing without it", flush=True)
+        print(
+            f"[repro] Rich Live unavailable ({exc}); continuing without it", flush=True
+        )
         live = None
 
     threads = [threading.Thread(target=monitor_thread, daemon=True)]
@@ -118,9 +128,12 @@ def main() -> int:
                 except Exception:
                     pass
             if i % 1000 == 0:
-                print(f"[repro] boundary spawn {i}/{ITERS} "
-                      f"(summarizer_forks={progress['summarizer_forks']}) "
-                      f"elapsed={time.time()-t0:.1f}s", flush=True)
+                print(
+                    f"[repro] boundary spawn {i}/{ITERS} "
+                    f"(summarizer_forks={progress['summarizer_forks']}) "
+                    f"elapsed={time.time() - t0:.1f}s",
+                    flush=True,
+                )
     finally:
         stop.set()
         if live is not None:
@@ -129,8 +142,11 @@ def main() -> int:
             except Exception:
                 pass
 
-    print(f"[repro] SURVIVED {ITERS} boundary spawns in {time.time()-t0:.1f}s "
-          f"with MODE={MODE} — no SIGSEGV/deadlock observed", flush=True)
+    print(
+        f"[repro] SURVIVED {ITERS} boundary spawns in {time.time() - t0:.1f}s "
+        f"with MODE={MODE} — no SIGSEGV/deadlock observed",
+        flush=True,
+    )
     return 0
 
 
diff --git a/src/superclaude/examples/release-spec-template.md b/src/superclaude/examples/release-spec-template.md
index 1a15076aa..c5890a4f4 100644
--- a/src/superclaude/examples/release-spec-template.md
+++ b/src/superclaude/examples/release-spec-template.md
@@ -139,7 +139,7 @@ quality_scores:
 > New or modified data structures. Include field definitions.
 
 ```python
-{{SC_PLACEHOLDER:data_model_code}}
+{{SC_PLACEHOLDER: data_model_code}}
 ```
 
 ### 4.6 Implementation Order
diff --git a/src/superclaude/templates/documents/release-spec-template.md b/src/superclaude/templates/documents/release-spec-template.md
index a0376c6f1..a37d8bedb 100644
--- a/src/superclaude/templates/documents/release-spec-template.md
+++ b/src/superclaude/templates/documents/release-spec-template.md
@@ -137,7 +137,7 @@ quality_scores:
 > New or modified data structures. Include field definitions.
 
 ```python
-{{SC_PLACEHOLDER:data_model_code}}
+{{SC_PLACEHOLDER: data_model_code}}
 ```
 
 ### 4.6 Implementation Order
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
index 243d800d5..40926b108 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
@@ -96,8 +96,15 @@ Codex part applies the same rules to the same snapshot and `expected_head`:
 
 ```python
 from superclaude.pr_submit import (
-    actionable_finding_comments, augment_marker_defect, classify, classify_codex,
-    codex_finding_comments, finding_from_comment, remap_severity, reviewer_activity, route,
+    actionable_finding_comments,
+    augment_marker_defect,
+    classify,
+    classify_codex,
+    codex_finding_comments,
+    finding_from_comment,
+    remap_severity,
+    reviewer_activity,
+    route,
 )
 
 expected_head = payload.get("head_sha") if pushed_sha is None else pushed_sha
@@ -109,11 +116,17 @@ if pushed_sha is not None and (
     review_state = "polling"
 else:
     review_state = classify(
-        payload, contract, watermark=watermark, current_head_sha=expected_head,
+        payload,
+        contract,
+        watermark=watermark,
+        current_head_sha=expected_head,
     )
     if review_state == "findings":
         selected = actionable_finding_comments(
-            payload, contract, watermark=watermark, current_head_sha=expected_head,
+            payload,
+            contract,
+            watermark=watermark,
+            current_head_sha=expected_head,
         )
         try:
             if not selected:
@@ -134,15 +147,23 @@ if pushed_sha is not None and (
     codex_state = "polling"
 else:
     codex_state = classify_codex(
-        payload, contract, watermark=codex_watermark, current_head_sha=expected_head,
+        payload,
+        contract,
+        watermark=codex_watermark,
+        current_head_sha=expected_head,
     )
     if codex_state == "findings":
         selected = codex_finding_comments(
-            payload, contract, watermark=codex_watermark, current_head_sha=expected_head,
+            payload,
+            contract,
+            watermark=codex_watermark,
+            current_head_sha=expected_head,
         )
         try:
             if not selected:
-                raise ValueError("Codex findings signal without actionable root details")
+                raise ValueError(
+                    "Codex findings signal without actionable root details"
+                )
             codex_findings = [finding_from_comment(raw) for raw in selected]
         except ValueError:
             codex_state = "polling"
diff --git a/src/superclaude/skills/sc-validate-tests-protocol/SKILL.md b/src/superclaude/skills/sc-validate-tests-protocol/SKILL.md
index 73ef9c1c8..1ea517c34 100644
--- a/src/superclaude/skills/sc-validate-tests-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-validate-tests-protocol/SKILL.md
@@ -251,11 +251,11 @@ def calculate_confidence(scores, context):
             base_confidence *= 0.85  # Ambiguous
 
     # Boost for compound phrases
-    if context.get('compound_phrase_matched'):
+    if context.get("compound_phrase_matched"):
         base_confidence = min(0.95, base_confidence + 0.15)
 
     # Reduce for vague input
-    if context.get('vague_input') or context.get('no_keywords'):
+    if context.get("vague_input") or context.get("no_keywords"):
         base_confidence *= 0.7
 
     return round(base_confidence, 2)
diff --git a/src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md b/src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md
index fdb1f10c4..769a863e3 100644
--- a/src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md
+++ b/src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md
@@ -22,8 +22,8 @@ const handler = await import(`./handlers/${process.env.HANDLER_TYPE}`);
 **Python**:
 
 ```python
-module = importlib.import_module(os.environ.get('PLUGIN_MODULE'))
-handler = __import__(os.getenv('HANDLER_CLASS'))
+module = importlib.import_module(os.environ.get("PLUGIN_MODULE"))
+handler = __import__(os.getenv("HANDLER_CLASS"))
 ```
 
 **Check**: Search for `process.env`, `os.environ`, `os.getenv` near import/require/load statements.
@@ -86,7 +86,7 @@ const migrations = fs.readdirSync('./migrations').filter(f => f.endsWith('.sql')
 **Python**:
 
 ```python
-for path in Path('handlers').glob('*.py'):
+for path in Path("handlers").glob("*.py"):
     importlib.import_module(f"handlers.{path.stem}")
 ```
 
diff --git a/src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md b/src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md
index 3783f1bda..9a9e41450 100644
--- a/src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md
+++ b/src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md
@@ -27,7 +27,9 @@ Count: **10 truly-new semantic groups** (the original §12.4 / §14.5.7 / §12.5
 ## citation_resolves
 
 ```python
-def citation_resolves(report_path: str, fixture_root: str = None) -> AssertionResult: ...
+def citation_resolves(
+    report_path: str, fixture_root: str = None
+) -> AssertionResult: ...
 ```
 
 **Semantics.** Parse `REPORT.md` for citations of the shape `path/to/file.py:LINE` or `path/to/file.md:LINE`. For each citation, re-Read the referenced file and verify the surrounding ±5 lines contain the snippet quoted in the report. When `fixture_root` is provided, remap the citation's path so synthetic-eval diffs (which live under `fixtures/<case>/`) resolve to the in-fixture file rather than the absolute repo path.
@@ -38,18 +40,23 @@ from pathlib import Path
 
 CITATION_RE = re.compile(r"`?([\w./\-]+\.(?:py|md|yaml|ts|js)):(\d+)`?")
 
+
 def check_citation_resolves(assertion: dict, base_dir: Path) -> tuple[bool, str]:
     report = (base_dir / assertion["report"]).read_text(encoding="utf-8")
     fixture_root = Path(assertion.get("fixture_root", base_dir))
     resolved, failed = 0, []
     for m in CITATION_RE.finditer(report):
         rel_path, line_no = m.group(1), int(m.group(2))
-        target = (fixture_root / rel_path) if not Path(rel_path).is_absolute() else Path(rel_path)
+        target = (
+            (fixture_root / rel_path)
+            if not Path(rel_path).is_absolute()
+            else Path(rel_path)
+        )
         if not target.exists():
             failed.append(f"{rel_path}:{line_no} (file missing)")
             continue
         lines = target.read_text(encoding="utf-8").splitlines()
-        window = "\n".join(lines[max(0, line_no - 6):line_no + 5])
+        window = "\n".join(lines[max(0, line_no - 6) : line_no + 5])
         # Optional snippet check: assertion may carry expected substring
         snippet = assertion.get("expected_snippets", {}).get(f"{rel_path}:{line_no}")
         if snippet and snippet not in window:
@@ -57,7 +64,10 @@ def check_citation_resolves(assertion: dict, base_dir: Path) -> tuple[bool, str]
         else:
             resolved += 1
     total = resolved + len(failed)
-    return (len(failed) == 0, f"{resolved}/{total} citations resolved; failures={failed}")
+    return (
+        len(failed) == 0,
+        f"{resolved}/{total} citations resolved; failures={failed}",
+    )
 ```
 
 ## regex_present
@@ -71,13 +81,17 @@ def regex_present(target: str, pattern: str) -> AssertionResult: ...
 ```python
 import re
 
+
 def check_regex_present(assertion: dict, base_dir: Path) -> tuple[bool, str]:
     target = base_dir / assertion["target"]
     text = target.read_text(encoding="utf-8") if target.exists() else ""
     pattern = re.compile(assertion["pattern"], re.MULTILINE | re.DOTALL)
     matches = pattern.findall(text)
     if matches:
-        return True, f"Pattern {assertion['pattern']!r} found {len(matches)} match(es) in {assertion['target']}"
+        return (
+            True,
+            f"Pattern {assertion['pattern']!r} found {len(matches)} match(es) in {assertion['target']}",
+        )
     return False, f"Pattern {assertion['pattern']!r} NOT found in {assertion['target']}"
 ```
 
@@ -92,14 +106,21 @@ def regex_absent(target: str, pattern: str) -> AssertionResult: ...
 ```python
 import re
 
+
 def check_regex_absent(assertion: dict, base_dir: Path) -> tuple[bool, str]:
     target = base_dir / assertion["target"]
     text = target.read_text(encoding="utf-8") if target.exists() else ""
     pattern = re.compile(assertion["pattern"], re.MULTILINE | re.DOTALL)
     m = pattern.search(text)
     if m is None:
-        return True, f"Pattern {assertion['pattern']!r} correctly absent from {assertion['target']}"
-    return False, f"Pattern {assertion['pattern']!r} unexpectedly present at offset {m.start()}: {m.group(0)[:80]!r}"
+        return (
+            True,
+            f"Pattern {assertion['pattern']!r} correctly absent from {assertion['target']}",
+        )
+    return (
+        False,
+        f"Pattern {assertion['pattern']!r} unexpectedly present at offset {m.start()}: {m.group(0)[:80]!r}",
+    )
 ```
 
 ## yaml_list_contains
@@ -114,6 +135,7 @@ def yaml_list_contains(target: str, field_path: str, value: str) -> AssertionRes
 import yaml
 from functools import reduce
 
+
 def check_yaml_list_contains(assertion: dict, base_dir: Path) -> tuple[bool, str]:
     target = base_dir / assertion["target"]
     if not target.exists():
@@ -125,11 +147,20 @@ def check_yaml_list_contains(assertion: dict, base_dir: Path) -> tuple[bool, str
     except (KeyError, IndexError, TypeError) as e:
         return False, f"field_path {assertion['field_path']!r} unresolvable: {e}"
     if not isinstance(node, list):
-        return False, f"field_path {assertion['field_path']!r} is not a list (got {type(node).__name__})"
+        return (
+            False,
+            f"field_path {assertion['field_path']!r} is not a list (got {type(node).__name__})",
+        )
     expected = assertion["value"]
     if expected in node:
-        return True, f"List at {assertion['field_path']} contains {expected!r}; members={node}"
-    return False, f"List at {assertion['field_path']} missing {expected!r}; members={node}"
+        return (
+            True,
+            f"List at {assertion['field_path']} contains {expected!r}; members={node}",
+        )
+    return (
+        False,
+        f"List at {assertion['field_path']} missing {expected!r}; members={node}",
+    )
 ```
 
 ## yaml_list_len_eq
@@ -158,7 +189,10 @@ def check_yaml_list_len_eq(assertion: dict, base_dir: Path) -> tuple[bool, str]:
     except KeyError:
         return False, f"count field {count_field!r} missing"
     except (TypeError, ValueError):
-        return False, f"count field {count_field!r} not an integer: {data.get(count_field)!r}"
+        return (
+            False,
+            f"count field {count_field!r} not an integer: {data.get(count_field)!r}",
+        )
     actual = len(items)
     if actual == expected:
         return True, f"len({list_field}) == {count_field} == {actual}"
@@ -184,7 +218,9 @@ A producer-level eval fixture (R6) drives Step 5.6 from real inputs; only if suc
 ## matrix_covers_items
 
 ```python
-def matrix_covers_items(matrix: str, source: str, threshold: float) -> AssertionResult: ...
+def matrix_covers_items(
+    matrix: str, source: str, threshold: float
+) -> AssertionResult: ...
 ```
 
 **Semantics.** Load coverage matrix YAML (a list of `{item_id, status}` rows) and the source fixture (which enumerates the requirements/items to be covered). Compute `coverage = len({row.item_id : status != "uncovered"}) / len(source_items)`. Pass when `coverage >= threshold`.
@@ -192,6 +228,7 @@ def matrix_covers_items(matrix: str, source: str, threshold: float) -> Assertion
 ```python
 import yaml
 
+
 def check_matrix_covers_items(assertion: dict, base_dir: Path) -> tuple[bool, str]:
     matrix_path = base_dir / assertion["matrix"]
     source_path = base_dir / assertion["source"]
@@ -199,13 +236,23 @@ def check_matrix_covers_items(assertion: dict, base_dir: Path) -> tuple[bool, st
     matrix = yaml.safe_load(matrix_path.read_text(encoding="utf-8")) or []
     source = yaml.safe_load(source_path.read_text(encoding="utf-8")) or {}
     source_items = {item["id"] for item in source.get("items", [])}
-    covered = {row["item_id"] for row in matrix if row.get("status") and row["status"] != "uncovered"}
+    covered = {
+        row["item_id"]
+        for row in matrix
+        if row.get("status") and row["status"] != "uncovered"
+    }
     if not source_items:
         return False, "Source fixture has no items to cover"
     ratio = len(covered & source_items) / len(source_items)
     if ratio >= threshold:
-        return True, f"Coverage {ratio:.2%} >= {threshold:.2%} ({len(covered & source_items)}/{len(source_items)} items)"
-    return False, f"Coverage {ratio:.2%} < {threshold:.2%}; missing={sorted(source_items - covered)}"
+        return (
+            True,
+            f"Coverage {ratio:.2%} >= {threshold:.2%} ({len(covered & source_items)}/{len(source_items)} items)",
+        )
+    return (
+        False,
+        f"Coverage {ratio:.2%} < {threshold:.2%}; missing={sorted(source_items - covered)}",
+    )
 ```
 
 ## checkpoint_logged
@@ -219,6 +266,7 @@ def checkpoint_logged(audit_log: str, checkpoint_name: str) -> AssertionResult:
 ```python
 import json
 
+
 def check_checkpoint_logged(assertion: dict, base_dir: Path) -> tuple[bool, str]:
     audit = base_dir / assertion["audit_log"]
     if not audit.exists():
@@ -242,7 +290,9 @@ def check_checkpoint_logged(assertion: dict, base_dir: Path) -> tuple[bool, str]
 ## deviation_class_matches
 
 ```python
-def deviation_class_matches(report: str, annotated_fixture: str, diff_hunk_id: str) -> AssertionResult: ...
+def deviation_class_matches(
+    report: str, annotated_fixture: str, diff_hunk_id: str
+) -> AssertionResult: ...
 ```
 
 **Semantics.** Load the annotated eval fixture (which tags each diff hunk with its true deviation class per §10) and the report's deviation register. For the given `diff_hunk_id`, confirm the report tags the same hunk with the same class (`authorized` / `necessary` / `drift` / `regression` — the canonical 4-category set per spec §10.1-§10.4).
@@ -250,12 +300,31 @@ def deviation_class_matches(report: str, annotated_fixture: str, diff_hunk_id: s
 ```python
 import yaml
 
+
 def check_deviation_class_matches(assertion: dict, base_dir: Path) -> tuple[bool, str]:
-    fixture = yaml.safe_load((base_dir / assertion["annotated_fixture"]).read_text(encoding="utf-8")) or {}
-    report = yaml.safe_load((base_dir / assertion["report"]).read_text(encoding="utf-8")) or {}
+    fixture = (
+        yaml.safe_load(
+            (base_dir / assertion["annotated_fixture"]).read_text(encoding="utf-8")
+        )
+        or {}
+    )
+    report = (
+        yaml.safe_load((base_dir / assertion["report"]).read_text(encoding="utf-8"))
+        or {}
+    )
     hunk_id = assertion["diff_hunk_id"]
-    expected = next((h["deviation_class"] for h in fixture.get("hunks", []) if h["id"] == hunk_id), None)
-    actual = next((e["deviation_class"] for e in report.get("deviation_register", []) if e.get("hunk_id") == hunk_id), None)
+    expected = next(
+        (h["deviation_class"] for h in fixture.get("hunks", []) if h["id"] == hunk_id),
+        None,
+    )
+    actual = next(
+        (
+            e["deviation_class"]
+            for e in report.get("deviation_register", [])
+            if e.get("hunk_id") == hunk_id
+        ),
+        None,
+    )
     if expected is None:
         return False, f"hunk {hunk_id!r} not present in annotated fixture"
     if expected == actual:
@@ -274,6 +343,7 @@ def path_exists(target: str) -> AssertionResult: ...
 ```python
 from pathlib import Path
 
+
 def check_path_exists(assertion: dict, base_dir: Path) -> tuple[bool, str]:
     target = Path(assertion["target"])
     target = target if target.is_absolute() else (base_dir / target)
@@ -295,6 +365,7 @@ def path_does_not_exist(target: str) -> AssertionResult: ...
 ```python
 from pathlib import Path
 
+
 def check_path_does_not_exist(assertion: dict, base_dir: Path) -> tuple[bool, str]:
     target = Path(assertion["target"])
     target = target if target.is_absolute() else (base_dir / target)
@@ -323,7 +394,10 @@ from pathlib import Path
 
 CANONICAL_FIELDS = {"id", "type", "fixture", "expected", "assertion"}
 
-def check_falsifier_skeleton_present(assertion: dict, base_dir: Path) -> tuple[bool, str]:
+
+def check_falsifier_skeleton_present(
+    assertion: dict, base_dir: Path
+) -> tuple[bool, str]:
     case = base_dir / assertion["case_yaml"]
     if not case.exists():
         return False, f"falsifier case YAML missing: {assertion['case_yaml']}"
@@ -333,7 +407,10 @@ def check_falsifier_skeleton_present(assertion: dict, base_dir: Path) -> tuple[b
         return False, f"falsifier case YAML unparsable: {e}"
     status = data.get("status")
     if status == "skeleton-pending-iteration-3-fixture":
-        return True, f"skeleton present (pending iteration-3 fixture); id={data.get('id')!r}"
+        return (
+            True,
+            f"skeleton present (pending iteration-3 fixture); id={data.get('id')!r}",
+        )
     if status == "active":
         missing = CANONICAL_FIELDS - set(data.keys())
         if missing:
@@ -343,7 +420,10 @@ def check_falsifier_skeleton_present(assertion: dict, base_dir: Path) -> tuple[b
         # against the case's executed run results. This function confirms only
         # the structural contract; the runtime check is layered by the eval runner.
         return True, f"active falsifier with canonical fields; id={data.get('id')!r}"
-    return False, f"unexpected status {status!r}; expected 'skeleton-pending-iteration-3-fixture' or 'active'"
+    return (
+        False,
+        f"unexpected status {status!r}; expected 'skeleton-pending-iteration-3-fixture' or 'active'",
+    )
 ```
 
 ## Wiring into `check_assertion`
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-format.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-format.log
new file mode 100644
index 000000000..32acf2c1c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-format.log
@@ -0,0 +1,44 @@
+== before: format check (files flagged) ==
+-- src/ tests/
+    |
+
+unformatted: File would be reformatted
+   --> src/superclaude/templates/documents/release-spec-template.md:140:18
+    |
+139 | ```python
+    - {{SC_PLACEHOLDER:data_model_code}}
+140 + {{SC_PLACEHOLDER: data_model_code}}
+141 | ```
+    |
+
+6 files would be reformatted, 2189 files already formatted
+-- .
+    |
+
+unformatted: File would be reformatted
+   --> src/superclaude/templates/documents/release-spec-template.md:140:18
+    |
+139 | ```python
+    - {{SC_PLACEHOLDER:data_model_code}}
+140 + {{SC_PLACEHOLDER: data_model_code}}
+141 | ```
+    |
+
+7 files would be reformatted, 2383 files already formatted
+== before: SC_PLACEHOLDER counts ==
+src/superclaude/examples/release-spec-template.md:57
+src/superclaude/templates/documents/release-spec-template.md:57
+== format the seven paths ==
+7 files reformatted
+format rc=0
+== after: SC_PLACEHOLDER counts ==
+src/superclaude/examples/release-spec-template.md:57
+src/superclaude/templates/documents/release-spec-template.md:57
+src/superclaude/examples/release-spec-template.md:142:{{SC_PLACEHOLDER: data_model_code}}
+src/superclaude/templates/documents/release-spec-template.md:140:{{SC_PLACEHOLDER: data_model_code}}
+== make sync-dev ==
+   Commands:  46 files
+   Hooks:     21 files
+   Templates: 52 files
+   Output styles: 2 files
+sync-dev rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-checks.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-checks.log
new file mode 100644
index 000000000..6fceb9db2
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-checks.log
@@ -0,0 +1,73 @@
+== format check ==
+2195 files already formatted
+format src/ tests/ rc=0
+2390 files already formatted
+format . rc=0
+== lint ==
+All checks passed!
+check src/ tests/ rc=0
+All checks passed!
+check . rc=0
+== paths changed by this task (tree against tree: task-start snapshot vs the current tree) ==
+task-start tree: 39aba6cb075936e1284baa27f8c0672aad0c31dc
+current tree:    e3a954aec91ed7205c0a5975ee72fcb3011c69a4
+.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/retries/T11/q0-head
+.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-checks.log
+.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-format.log
+.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-vg4-forms.log
+.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/progress.md
+repro/boundary_fork_repro.py
+src/superclaude/examples/release-spec-template.md
+src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md
+src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
+src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md
+src/superclaude/skills/sc-validate-tests-protocol/SKILL.md
+src/superclaude/templates/documents/release-spec-template.md
+-- product paths among them (everything else above is this task's own ledger, logs and prompt files under .dev/tasks):
+repro/boundary_fork_repro.py
+src/superclaude/examples/release-spec-template.md
+src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md
+src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
+src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md
+src/superclaude/skills/sc-validate-tests-protocol/SKILL.md
+src/superclaude/templates/documents/release-spec-template.md
+(the first version of this section compared the snapshot with the user index and listed every untracked file; it was replaced by this tree-against-tree list)
+== SC_PLACEHOLDER counts per file (before: 57 and 57) ==
+src/superclaude/examples/release-spec-template.md:57
+src/superclaude/templates/documents/release-spec-template.md:57
+-- python files naming SC_PLACEHOLDER (expect none)
+grep exit=1 (1 means none)
+== repro/boundary_fork_repro.py syntax tree vs HEAD ==
+ast compare rc=0
+== pre-commit hook over all files ==
+ruff format (.ruff-version)..............................................Passed
+pre-commit rc=0
+status of eval dir: []
+== VG-4 two forms ==
+2195 files already formatted
+form 1 (uvx ruff@$(cat .ruff-version) format --check src/ tests/) exit=0
+warning: `VIRTUAL_ENV=/home/coder/workspaces/worktrees/IronClaude/issue-618/.venv` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
+Using CPython 3.11.15
+Creating virtual environment at: .venv
+warning: No `requires-python` value found in the workspace. Defaulting to `>=3.11`.
+Downloading ruff (10.2MiB)
+ Downloaded ruff
+warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
+         If the cache and target directories are on different filesystems, hardlinking may not be supported.
+         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
+Installed 1 package in 23ms
+2 files already formatted
+form 2 (uv run ruff format --check src/ tests/ in a project with no .ruff-version) exit=0
+== sync and mirrors ==
+sync-dev rc=0
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+verify-sync rc=0
+staged paths under .claude/ (expect none):
+grep exit=1 (1 means none)
+== install test ==
+tests/unit/test_cli_install.py::test_skill_install_does_not_copy_bytecode_caches PASSED [100%]
+
+============================== 95 passed in 1.71s ==============================
+pytest rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-vg4-forms.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-vg4-forms.log
new file mode 100644
index 000000000..1c95bee82
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-vg4-forms.log
@@ -0,0 +1,14 @@
+2195 files already formatted
+form 1 (uvx ruff@$(cat .ruff-version) format --check src/ tests/) exit=0
+warning: `VIRTUAL_ENV=/home/coder/workspaces/worktrees/IronClaude/issue-618/.venv` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
+Using CPython 3.11.15
+Creating virtual environment at: .venv
+warning: No `requires-python` value found in the workspace. Defaulting to `>=3.11`.
+Downloading ruff (10.2MiB)
+ Downloaded ruff
+warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
+         If the cache and target directories are on different filesystems, hardlinking may not be supported.
+         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
+Installed 1 package in 23ms
+2 files already formatted
+form 2 (uv run ruff format --check src/ tests/ in a project with no .ruff-version) exit=0
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-make-test.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-make-test.log
new file mode 100644
index 000000000..b55486519
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-make-test.log
@@ -0,0 +1,3 @@
+make test exit code: 0
+==== 44597 passed, 91 skipped, 8 xfailed, 9 warnings in 3154.90s (0:52:34) =====
+note: this is the second full run on the same tree. The first run (before chmod 755 on two scripts whose on-disk mode had drifted to 700) ended 3 failed, 44594 passed; its log is ./artifacts/t11-make-test-run1.log. No byproducts of the run were left outside ignored paths (git status above shows only the task's own changes).

Codegraph context
index_state: fresh
checked_at: 2026-12-22T04:12:32Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-618
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-618
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task changed layout and code-block text of seven files (six Markdown files, one Python file). No symbol definition, signature or behaviour changed, so there is no dependent to list; the Python file's syntax tree equals HEAD's (T11.AC3 check). Two tracked files had on-disk mode 700 while git records 100755; the executor ran chmod 755 on them (environment fix, no content change, no git diff) before re-running their three mode tests.
The evidence logs are in the package artifacts folder: ./artifacts/t11-format.log, ./artifacts/t11-checks.log, ./artifacts/t11-vg4-forms.log, ./artifacts/t11-make-test.log.

Delta diff from the previous reviewed tree (empty on the first review): Delta since the A1 review (fix pass): the only product-state change is on-disk file mode, chmod 755 on src/superclaude/hooks/scripts/ask-format-check.sh and src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh (git already records 100755 for both, so there is no content or git diff). The evidence log .dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-make-test.log was replaced by the log of a second full run, and the first run's log was kept as artifacts/t11-make-test-run1.log. Current t11-make-test.log:
make test exit code: 0
==== 44597 passed, 91 skipped, 8 xfailed, 9 warnings in 3154.90s (0:52:34) =====
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T11.AC7 at=.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-make-test.log:1 anchor="it passes, or every remaining failure is shown to fail identically on a clean copy of `origin/integration`" chk=y,n,n,n family=ac7-full-suite-proof fix=re-run make test once on the corrected tree and keep only the summary line: the log of the one full run ended with exit code 2 and "3 failed, 44594 passed"; the three failures were file-mode drift, fixed by chmod 755 and re-run only as three tests, which is neither a pass nor a clean-copy comparison.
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
