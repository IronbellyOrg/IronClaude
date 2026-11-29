b4175d7f0463cbee00f5ab13aa7e3cfe3d57118e
Review one task for spec compliance.

Task brief: ## Task 1: Add the guard test to tests/unit/test_ccsession_tag.py and observe it fail with exactly 34 hits

Add `import ast` to the imports of `tests/unit/test_ccsession_tag.py` (alphabetically first, before `import fcntl`) and add the code below at the end of the file. The guard parses both `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py` as code, so it never matches its own text, and its failure message lists only `file:line` pairs.

```python
def _is_os_environ(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Attribute)
        and node.attr == "environ"
        and isinstance(node.value, ast.Name)
        and node.value.id == "os"
    )


def _whole_environment_copies(path: Path) -> list[str]:
    """file:line of each place that hands a script the tester's whole environment."""
    hits = []
    for node in ast.walk(ast.parse(path.read_text(), filename=str(path))):
        if isinstance(node, ast.Call):
            func = node.func
            is_copy = isinstance(func, ast.Attribute) and func.attr == "copy"
            if is_copy and _is_os_environ(func.value):
                hits.append(f"{path.name}:{node.lineno}")
            is_dict = isinstance(func, ast.Name) and func.id == "dict"
            if is_dict and node.args and _is_os_environ(node.args[0]):
                hits.append(f"{path.name}:{node.lineno}")
        if isinstance(node, ast.Dict):
            for key, value in zip(node.keys, node.values):
                if key is None and _is_os_environ(value):
                    hits.append(f"{path.name}:{value.lineno}")
        if isinstance(node, ast.comprehension):
            source = node.iter
            is_items = isinstance(source, ast.Call) and isinstance(
                source.func, ast.Attribute
            )
            if is_items and source.func.attr == "items":
                if _is_os_environ(source.func.value):
                    hits.append(f"{path.name}:{source.lineno}")
    return sorted(hits)


def test_ccsession_tests_never_copy_the_whole_environment():
    here = Path(__file__).resolve().parent
    files = [here / "test_ccsession_tag.py", here / "test_ccsession_tiers.py"]
    hits = [hit for path in files for hit in _whole_environment_copies(path)]
    assert not hits, f"{len(hits)} whole-environment copies: {hits}"
```

Acceptance criteria (ids):
T1.AC1: `_is_os_environ`, `_whole_environment_copies` and `test_ccsession_tests_never_copy_the_whole_environment` exist in `tests/unit/test_ccsession_tag.py`, `uv run ruff check tests/unit/test_ccsession_tag.py` reports no new finding (no E702), and `uvx --offline ruff@0.15.20 format tests/unit/test_ccsession_tag.py` was run before the red run.
T1.AC2: Before any other task edits a site, `uv run pytest tests/unit/test_ccsession_tag.py -k never_copy_the_whole_environment -q --tb=line -p no:cacheprovider` FAILS, and the saved output `./artifacts/t1-red.log` shows the message "34 whole-environment copies" with 28 pairs from `test_ccsession_tag.py` and 6 from `test_ccsession_tiers.py`; those pairs are exactly the 34 sites of the source (the 28 tag-file lines are the pre-edit numbers plus 1 because of the added `import ast` line, and the 6 tiers lines are 438, 897, 1618, 2279, 2636 and 2768).
T1.AC3: The credential count of `./artifacts/t1-red.log` is 0.
Global constraints: - Edit under `src/` only, then `make sync-dev` and `make verify-sync`; never stage anything under the `.claude/` folder.
- Do not edit `src/superclaude/skills/ccsession-tag/models.py`, the shim port window logic (`_free_port`, `_free_port_clear_of`, `SHIM_PORT_ATTEMPTS`, `SHIM_PORT_STEP`, the `ccsession` port loop), `tests/unit/test_install_ccsession.py` or any other test file. Do not change `_real_launch` in `tests/unit/test_ccsession_tiers.py` (already fixed by pull request 934). Do not define a second function named `_launch_env` (one exists at `tests/unit/test_ccsession_tiers.py` line 398). Do not touch the other `|| exit 2` calls in `apply_tier_selection` of `ccsession`. The `user:password` echo of a crashed `urlsplit` in `models.py` and the sibling copies in `tests/unit/test_install_ccsession.py` are separate follow-ups that the owner decides on: not in this plan.
- Put every statement of new Python test code on its own line (no `a; b`): the repo's ruff selects E, F, I, N, W and TID. After editing a test file run `uvx --offline ruff@0.15.20 format <that file by name>` (ruff 0.15.20 is the version CI pins; `uv run ruff` resolves to 0.17.3 here; never `format src/ tests/`). Use `uv run` for all Python; never `python -m`, `pip install` or a bare `python` or `python3` command.
- Credential safety (a lesson of pull request 934): the environment of the person or runner holds real tokens. A saved log or any output must never contain an environment value. Run pytest with `-q --tb=line -p no:cacheprovider`, never save the full output of a failing run, and before saving or staging any log count (never print) its lines that contain a value of an environment variable whose name contains TOKEN, KEY, SECRET or PASSWORD (values of 12 characters or more) and require 0. The counting command is the block below. Every new test asserts on names or `file:line` pairs only.
- The widening rule: the new helper `_allowed_env` carries only PATH and the names the file's autouse fixture sets (K1). If a site's test goes red because it needs one more inherited variable, add only that variable, at that site, by name, and record the test name and the file and line of the code that reads the variable in `./artifacts/t-widening.md`. Never add `LANG`, `LC_*`, `TMPDIR`, `TERM`, `USER` or similar speculatively.
- The file `.dev/tasks/done/TASK-WF-remediationSourc-20261129-003342/artifacts/t6-repeat-ci-runs.md` is the 30-run record of the first pull request, left staged after that pull request merged. Leave it staged; it goes into this work's commit and the pull request body says so. The folders under `.dev/issues/`, `.dev/reflect/` and `.dev/troubleshoot/` stay unstaged. The 30 repeat CI runs of pull request 934 are not repeated here.

```bash
T=$(mktemp -d)
env | grep -E '^[A-Za-z0-9_]*(TOKEN|KEY|SECRET|PASSWORD)[A-Za-z0-9_]*=' | grep -vE '^(GIT_CONFIG_KEY_|STARSHIP_SESSION_KEY)' | sed -E 's/^[^=]*=//' | awk 'length >= 12' > "$T/values"
grep -cF -f "$T/values" <the log file>
```
Start sha: b4175d7f0463cbee00f5ab13aa7e3cfe3d57118e
Diff against the start snapshot: --- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -2,6 +2,7 @@
 
 from __future__ import annotations
 
+import ast
 import fcntl
 import gzip
 import http.server
@@ -7209,3 +7210,46 @@
     assert allowed.returncode == 0, allowed.stderr
     assert "Deleted 1 agent session " in allowed.stdout
     assert not sessions["agent old"].exists()
+
+
+def _is_os_environ(node: ast.AST) -> bool:
+    return (
+        isinstance(node, ast.Attribute)
+        and node.attr == "environ"
+        and isinstance(node.value, ast.Name)
+        and node.value.id == "os"
+    )
+
+
+def _whole_environment_copies(path: Path) -> list[str]:
+    """file:line of each place that hands a script the tester's whole environment."""
+    hits = []
+    for node in ast.walk(ast.parse(path.read_text(), filename=str(path))):
+        if isinstance(node, ast.Call):
+            func = node.func
+            is_copy = isinstance(func, ast.Attribute) and func.attr == "copy"
+            if is_copy and _is_os_environ(func.value):
+                hits.append(f"{path.name}:{node.lineno}")
+            is_dict = isinstance(func, ast.Name) and func.id == "dict"
+            if is_dict and node.args and _is_os_environ(node.args[0]):
+                hits.append(f"{path.name}:{node.lineno}")
+        if isinstance(node, ast.Dict):
+            for key, value in zip(node.keys, node.values):
+                if key is None and _is_os_environ(value):
+                    hits.append(f"{path.name}:{value.lineno}")
+        if isinstance(node, ast.comprehension):
+            source = node.iter
+            is_items = isinstance(source, ast.Call) and isinstance(
+                source.func, ast.Attribute
+            )
+            if is_items and source.func.attr == "items":
+                if _is_os_environ(source.func.value):
+                    hits.append(f"{path.name}:{source.lineno}")
+    return sorted(hits)
+
+
+def test_ccsession_tests_never_copy_the_whole_environment():
+    here = Path(__file__).resolve().parent
+    files = [here / "test_ccsession_tag.py", here / "test_ccsession_tiers.py"]
+    hits = [hit for path in files for hit in _whole_environment_copies(path)]
+    assert not hits, f"{len(hits)} whole-environment copies: {hits}"

--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupsSource-20261129-034427/artifacts/t1-red.log
(new file, full contents)
E   AssertionError: 34 whole-environment copies: ['test_ccsession_tag.py:1132', 'test_ccsession_tag.py:1193', 'test_ccsession_tag.py:1320', 'test_ccsession_tag.py:136', 'test_ccsession_tag.py:1397', 'test_ccsession_tag.py:1431', 'test_ccsession_tag.py:1467', 'test_ccsession_tag.py:1516', 'test_ccsession_tag.py:1549', 'test_ccsession_tag.py:1727', 'test_ccsession_tag.py:1843', 'test_ccsession_tag.py:1957', 'test_ccsession_tag.py:223', 'test_ccsession_tag.py:3213', 'test_ccsession_tag.py:3654', 'test_ccsession_tag.py:382', 'test_ccsession_tag.py:5081', 'test_ccsession_tag.py:5252', 'test_ccsession_tag.py:5277', 'test_ccsession_tag.py:538', 'test_ccsession_tag.py:578', 'test_ccsession_tag.py:609', 'test_ccsession_tag.py:691', 'test_ccsession_tag.py:747', 'test_ccsession_tag.py:832', 'test_ccsession_tag.py:924', 'test_ccsession_tag.py:956', 'test_ccsession_tag.py:982', 'test_ccsession_tiers.py:1618', 'test_ccsession_tiers.py:2279', 'test_ccsession_tiers.py:2636', 'test_ccsession_tiers.py:2768', 'test_ccsession_tiers.py:438', 'test_ccsession_tiers.py:897']
/home/coder/workspaces/worktrees/IronClaude/issue-879/tests/unit/test_ccsession_tag.py:7255: AssertionError: 34 whole-environment copies: ['test_ccsession_tag.py:1132', 'test_ccsession_tag.py:1193', 'test_ccsession_tag.py:1320', 'test_ccsession_tag.py:136', 'test_ccsession_tag.py:1397', 'test_ccsession_tag.py:1431', 'test_ccsession_tag.py:1467', 'test_ccsession_tag.py:1516', 'test_ccsession_tag.py:1549', 'test_ccsession_tag.py:1727', 'test_ccsession_tag.py:1843', 'test_ccsession_tag.py:1957', 'test_ccsession_tag.py:223', 'test_ccsession_tag.py:3213', 'test_ccsession_tag.py:3654', 'test_ccsession_tag.py:382', 'test_ccsession_tag.py:5081', 'test_ccsession_tag.py:5252', 'test_ccsession_tag.py:5277', 'test_ccsession_tag.py:538', 'test_ccsession_tag.py:578', 'test_ccsession_tag.py:609', 'test_ccsession_tag.py:691', 'test_ccsession_tag.py:747', 'test_ccsession_tag.py:832', 'test_ccsession_tag.py:924', 'test_ccsession_tag.py:956', 'test_ccsession_tag.py:982', 'test_ccsession_tiers.py:1618', 'test_ccsession_tiers.py:2279', 'test_ccsession_tiers.py:2636', 'test_ccsession_tiers.py:2768', 'test_ccsession_tiers.py:438', 'test_ccsession_tiers.py:897']
FAILED tests/unit/test_ccsession_tag.py::test_ccsession_tests_never_copy_the_whole_environment
====================== 1 failed, 495 deselected in 1.46s =======================


Codegraph context
index_state: fresh
checked_at: 2026-11-29T03:51:56Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-879
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-879
call codegraph only when index_state: fresh, never to widen scope
Q2b: no symbol whose definition, signature or behaviour changed has a dependent outside the touched set.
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
