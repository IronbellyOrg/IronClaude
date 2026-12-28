66445ceae7d39e7dfef105a7182f0bf5c880ad90
Review one task for spec compliance.

Task brief: task T2; AC ids T2.AC1.. number the Acceptance criteria bullets in order
## Task 2: Keep record files safe, create folders only when recording, stamp UTC

Depends on: Task 1

In `src/superclaude/pm_agent/reflexion.py`. Statement C-0758: `_create_mistake_doc` builds the file name from the unchecked `test_name`, so a name with a path separator fails or writes outside the mistakes folder. Turn `test_name` into text with `str()` first, so a non-string name still records (F4). Replace every run of characters other than letters, digits, `.`, `_` and `-` with `-`, strip leading and trailing `.` and `-`, cut to 100 characters, use `unknown` when nothing is left, and append `~` (F1: no safe name holds it) and a short hash of the original name whenever the result differs from it, so two different names never overwrite each other's document. A name that is already safe keeps today's file name. Statement C-0871: `__init__` creates both folders, and so does any lookup through it. Create the memory folder in `record_error` and the mistakes folder in `_create_mistake_doc` instead. The `reflexion_pattern` fixture in `src/superclaude/pytest_plugin.py` keeps handing out an existing memory folder (`tests/integration/test_pytest_plugin.py` asserts it), so it creates that folder itself. Correct the comment at `tests/conftest.py:204-208`, which says the constructor creates the folder (F3). Statement C-0873: `timestamp` and the file-name date use local time without a zone; use UTC with its offset, and the same date in `tests/unit/test_reflexion_pollution_guard.py`. Say all three behaviours in `docs/user-guide/memory-system.md` and correct the other documents of Task 1 where they state the old behaviour. Add the regression tests to `tests/unit/test_reflexion.py`.

Covers: REQ-1776002

Acceptance criteria:
- Recording a solved error whose `test_name` holds `../` and `/` writes one document directly inside the mistakes folder; two different names that sanitize alike give two documents, and so do `a/b` and the safe name `a-b-<short hash of a/b>` (F1).
- Constructing `ReflexionPattern` with a new directory, then calling `get_solution` and `get_statistics`, creates no file or folder; `record_error` still works on it.
- A recorded `timestamp` parses as a timezone-aware UTC time.
- These tests fail before the change and pass after it.
- `uv run pytest tests/unit/test_reflexion.py tests/unit/test_reflexion_pollution_guard.py tests/integration/test_pytest_plugin.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/pytest_plugin.py:98
Global constraints: ## Constraints

- The work is split into numbered parts inside issue 1776, one pull request per part, no sub-issues and no follow-up issues. This plan is part 3 only. Parts 1 and 2 merged as pull requests 2035 and 2042.
- Part 3: statements C-0756, C-0757, C-0758, C-0871, C-0873 and the string arguments in `tests/unit/test_reflexion.py`. Part 4: `contracts/` and `tools/arch_lint.py` (C-0738, C-0739, C-0846, C-0847).
- Do not delete `src/superclaude/execution/reflection.py` or `self_correction.py` and do not change anything under `src/superclaude/execution/`; their removal waits for the owner.
- The pull request names issue 1776 with `Refs`, not `Fixes`.
- No plugin fixture and no public method is removed or renamed.
- Do not edit inside any four-backtick fence of `docs/developer-guide/technical-architecture.md`.
- Do not run `make test`; the hosted checks are the full gate. Run the commands named in each task.
- A file outside the source's allowed list may change only when the task records the file and the reason in one line.

Explicit task instructions from the coordinator, applying on top of the plan:
# Coordinator changes received after the plan was approved (2026-12-27)

The approved plan text is unchanged. These words from the coordinator apply on top of it.

> [coordinator] Veto on one item while you build part 3 (record it in the plan folder and PR body): keep HALLUCINATION_RED_FLAGS, it is public through the superclaude import and outside code could read it; record that part of C-0756 as kept with that reason, not as fixed. Do the other part of the same finding, which the plan omits: say in the docstrings that the checks read caller-supplied flags. Also fix the layout note at pytest_plugin.py:87-88, since the reflexion_pattern fixture will no longer pre-create the mistakes folder.

What this changes:

- Task 2 also corrects the layout note in `src/superclaude/pytest_plugin.py`.
- Task 3 keeps `SelfCheckProtocol.HALLUCINATION_RED_FLAGS`. It removes the two unused helpers only, and adds to the `ConfidenceChecker` and `SelfCheckProtocol` docstrings that the checks read what the caller supplies. The reference search after the change still finds the kept list.
- Task 4 records the list as "kept: public through the superclaude import and outside code could read it", not as fixed.

Start sha: 66445ceae7d39e7dfef105a7182f0bf5c880ad90
Diff against the start snapshot: 
diff --git a/docs/memory/token_efficiency_validation.md b/docs/memory/token_efficiency_validation.md
index 38c8c0e075..f11118bf82 100644
--- a/docs/memory/token_efficiency_validation.md
+++ b/docs/memory/token_efficiency_validation.md
@@ -103,7 +103,7 @@ All token counts and percentages in this section are estimates from 2025-10-17;
 
 ### Token Savings with Error Learning (superseded; historical estimates)
 
-The original text of this section described an always-available "ReflexionMemory" and an optional "mindbase" with token costs and savings. That description is superseded. What exists today: `ReflexionPattern` (`src/superclaude/pm_agent/reflexion.py`) is an explicit API that stores error records in `solutions_learned.jsonl` and returns the first stored row at 0.7 word-set overlap; nothing loads it automatically; MindBase is an unimplemented stub and any external deployment is optional and unverified.
+The original text of this section described an always-available "ReflexionMemory" and an optional "mindbase" with token costs and savings. That description is superseded. What exists today: `ReflexionPattern` (`src/superclaude/pm_agent/reflexion.py`) is an explicit API that stores error records in `solutions_learned.jsonl` and returns the first stored row with a solution at 0.7 word-set overlap; nothing loads it automatically; MindBase is an unimplemented stub and any external deployment is optional and unverified.
 
 The figures below are the historical estimates. They were never measured and are not current claims:
 
diff --git a/docs/reference/pm-agent-autonomous-reflection.md b/docs/reference/pm-agent-autonomous-reflection.md
index b2ada3baad..1dafde287d 100644
--- a/docs/reference/pm-agent-autonomous-reflection.md
+++ b/docs/reference/pm-agent-autonomous-reflection.md
@@ -227,8 +227,8 @@ Process:
 
 Storage:
   → <memory_dir>/solutions_learned.jsonl (default docs/memory/; one JSON object per line)
-  → <memory_dir>/../mistakes/<test_name>-YYYY-MM-DD.md (default docs/mistakes/; written only
-    when root_cause or solution is non-empty)
+  → <memory_dir>/../mistakes/<safe test_name>-YYYY-MM-DD.md (UTC date; default
+    docs/mistakes/; written only when root_cause or solution is non-empty)
   → no other backend (MindBase is not implemented)
 
 Record fields (synthetic samples: docs/memory/reflexion.jsonl.example):
diff --git a/docs/user-guide/memory-system.md b/docs/user-guide/memory-system.md
index f64797c612..745bb602dd 100644
--- a/docs/user-guide/memory-system.md
+++ b/docs/user-guide/memory-system.md
@@ -8,7 +8,7 @@ This guide describes what the code does today. Where something is not implemente
 
 - **Explicit API**: you (or code you write) call `get_solution()` and `record_error()`. Nothing in the framework calls `get_solution()`. The only automatic `record_error()` call is the opt-in pytest recorder described below.
 - **Local file only**: records live in a JSONL file on disk. There is no database and no external backend.
-- **No setup**: the constructor creates the memory directory and its sibling `mistakes/` directory if they are missing.
+- **No setup**: `record_error()` creates the memory directory, and the sibling `mistakes/` directory when it writes a mistake document. Constructing the class and looking things up create nothing.
 - **Exports**: `ReflexionPattern` is importable from `superclaude` and from `superclaude.pm_agent`.
 
 ## What is and is not automatic
@@ -37,7 +37,7 @@ M/solutions_learned.jsonl      # one JSON object per line, append-only
 M/../mistakes/                 # sibling directory, default docs/mistakes/
 ```
 
-The constructor creates both directories if they are missing. The file itself is created on the first `record_error()` call.
+The constructor creates nothing. The memory directory and the file are created on the first `record_error()` call, and the mistakes directory when the first mistake document is written.
 
 **Format**: [JSON Lines](https://jsonlines.org/), one JSON object per line.
 
@@ -45,9 +45,9 @@ The constructor creates both directories if they are missing. The file itself is
 
 `record_error(error_info)` takes a dictionary from the caller and:
 
-1. sets `timestamp` in that same dictionary to the current local time (ISO format), replacing any `timestamp` the caller supplied;
+1. sets `timestamp` in that same dictionary to the current UTC time (ISO format with a `+00:00` offset), replacing any `timestamp` the caller supplied;
 2. appends the dictionary to `solutions_learned.jsonl` as one JSON line;
-3. if the dictionary has a non-empty `root_cause` or `solution`, also writes a Markdown file `<test_name>-YYYY-MM-DD.md` (`unknown` when there is no `test_name`) into the mistakes directory. The file name is built directly from `test_name`, and a second record for the same test on the same day overwrites that Markdown file (the JSONL row is still appended).
+3. if the dictionary has a non-empty `root_cause` or `solution`, also writes a Markdown file `<test_name>-YYYY-MM-DD.md` (`unknown` when there is no `test_name`) into the mistakes directory, with the UTC date. In the file name, every run of characters other than ASCII letters, digits, `.`, `_` and `-` in `test_name` becomes `-`, leading and trailing `.` and `-` are removed, and the name is cut to 100 characters (`unknown` if nothing is left). When that changes the name, `~` and a short hash of the original are appended. A second record for the same test on the same day overwrites that Markdown file (the JSONL row is still appended).
 
 Fields the code reads: `error_type`, `error_message`, `test_name` (used for matching), and `solution`, `root_cause`, `prevention` (returned from a lookup). `traceback`, `why_missed` and `lesson` are used only when the mistake document is written (they are still stored in the JSONL row). Any other key is stored in the JSONL row and otherwise ignored. The recorder does not validate the dictionary.
 
diff --git a/src/superclaude/pm_agent/reflexion.py b/src/superclaude/pm_agent/reflexion.py
index 9e03e0ef0b..75aed12bbb 100644
--- a/src/superclaude/pm_agent/reflexion.py
+++ b/src/superclaude/pm_agent/reflexion.py
@@ -23,9 +23,11 @@ Process:
     4. Store for future reference (dual storage)
 """
 
+import hashlib
 import json
 import os
-from datetime import datetime
+import re
+from datetime import datetime, timezone
 from pathlib import Path
 from typing import Any, Dict, Optional
 
@@ -77,10 +79,6 @@ class ReflexionPattern:
         self.solutions_file = memory_dir / "solutions_learned.jsonl"
         self.mistakes_dir = memory_dir.parent / "mistakes"
 
-        # Ensure directories exist
-        self.memory_dir.mkdir(parents=True, exist_ok=True)
-        self.mistakes_dir.mkdir(parents=True, exist_ok=True)
-
     def get_solution(self, error_info: Dict[str, Any]) -> Optional[Dict[str, Any]]:
         """
         Get known solution for similar error
@@ -125,9 +123,10 @@ class ReflexionPattern:
                 - root_cause (optional): Root cause analysis
         """
         # Add timestamp
-        error_info["timestamp"] = datetime.now().isoformat()
+        error_info["timestamp"] = datetime.now(timezone.utc).isoformat()
 
         # Append to solutions log (JSONL format)
+        self.memory_dir.mkdir(parents=True, exist_ok=True)
         with self.solutions_file.open("a") as f:
             f.write(json.dumps(error_info) + "\n")
 
@@ -159,8 +158,6 @@ class ReflexionPattern:
             # Extract key words from error message
             message = error_info["error_message"]
             # Remove numbers (often varies between errors)
-            import re
-
             message = re.sub(r"\d+", "N", message)
             parts.append(message[:100])  # First 100 chars
 
@@ -207,9 +204,10 @@ class ReflexionPattern:
 
                     # Simple similarity check
                     # A row without a solution is only a sighting: keep reading
-                    if record.get("solution") and self._signatures_match(
+                    # (signatures first: a non-object line never matches)
+                    if self._signatures_match(
                         error_signature, stored_signature
-                    ):
+                    ) and record.get("solution"):
                         return {
                             "solution": record.get("solution"),
                             "root_cause": record.get("root_cause"),
@@ -265,9 +263,16 @@ class ReflexionPattern:
         """
         # Generate filename
         test_name = error_info.get("test_name", "unknown")
-        date = datetime.now().strftime("%Y-%m-%d")
-        filename = f"{test_name}-{date}.md"
-        filepath = self.mistakes_dir / filename
+        date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
+        # The name is caller text: keep it inside mistakes_dir. A changed name
+        # gets "~<hash>", which no unchanged name can hold, so none collide.
+        name = str(test_name)
+        stem = re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip(".-")[:100] or "unknown"
+        if stem != name:
+            digest = hashlib.sha256(name.encode("utf-8", "surrogatepass"))
+            stem += f"~{digest.hexdigest()[:8]}"
+        self.mistakes_dir.mkdir(parents=True, exist_ok=True)
+        filepath = self.mistakes_dir / f"{stem}-{date}.md"
 
         # Create mistake document
         content = f"""# Mistake Record: {test_name}
diff --git a/src/superclaude/pytest_plugin.py b/src/superclaude/pytest_plugin.py
index 5594f8d2f9..33c0818db4 100644
--- a/src/superclaude/pytest_plugin.py
+++ b/src/superclaude/pytest_plugin.py
@@ -86,11 +86,13 @@ def reflexion_pattern(tmp_path, monkeypatch):
 
     Layout mirrors production: ``memory_dir = tmp_path/docs/memory`` so
     ``mistakes_dir = memory_dir.parent / "mistakes" = tmp_path/docs/mistakes``.
+    Only ``memory_dir`` exists when the test starts; ``mistakes_dir`` is
+    created when the first mistake document is written.
 
     Usage:
         def test_example(reflexion_pattern):
             reflexion_pattern.record_error(...)
-            solution = reflexion_pattern.get_solution(error_signature)
+            solution = reflexion_pattern.get_solution(error_info)
     """
     memory_dir = tmp_path / "docs" / "memory"
     memory_dir.mkdir(parents=True, exist_ok=True)
diff --git a/tests/conftest.py b/tests/conftest.py
index 1e352ebb32..1a502b28f5 100644
--- a/tests/conftest.py
+++ b/tests/conftest.py
@@ -184,25 +184,24 @@ def _redirect_reflexion_writes(tmp_path, monkeypatch):
 
     Three pollution vectors covered:
       1. The ``reflexion_pattern`` fixture in
-         ``src/superclaude/pytest_plugin.py:71-93`` (belt-and-suspenders —
+         ``src/superclaude/pytest_plugin.py`` (belt-and-suspenders —
          that fixture also sets the env var, but this autouse catches any
          test that doesn't consume the fixture).
       2. The ``pytest_runtest_makereport`` hook in
-         ``src/superclaude/pytest_plugin.py:172-196`` which constructs a
+         ``src/superclaude/pytest_plugin.py`` which constructs a
          bare ``ReflexionPattern()`` for any failing
          ``@pytest.mark.reflexion`` test.
-      3. The 7 bare ``ReflexionPattern()`` constructions in
-         ``tests/unit/test_reflexion.py`` at L17, L25, L39, L52, L73, L118,
-         L165.
+      3. The bare ``ReflexionPattern()`` constructions in
+         ``tests/unit/test_reflexion.py``.
 
     Production-mirroring layout: ``memory_dir = tmp_path / "docs" / "memory"``,
     so ``mistakes_dir = memory_dir.parent / "mistakes" = tmp_path / "docs" /
     "mistakes"`` — sibling directories rooted in the per-test tmp_path,
     matching the production ``docs/memory/`` + ``docs/mistakes/`` layout
-    used by ``ReflexionPattern.__init__``.
+    used by ``ReflexionPattern``.
     """
-    # Do not pre-create the directory; ``ReflexionPattern.__init__`` calls
-    # ``mkdir(parents=True, exist_ok=True)`` on its own. Pre-creating here
+    # Do not pre-create the directory; ``ReflexionPattern`` creates it when it
+    # first records. Pre-creating here
     # would collide with sibling fixtures (e.g. ``temp_memory_dir``,
     # ``pm_context``) that call ``mkdir(parents=True)`` without
     # ``exist_ok=True`` on the same tmp_path-rooted directory.
diff --git a/tests/unit/test_reflexion.py b/tests/unit/test_reflexion.py
index b23b28e289..b709bbf905 100644
--- a/tests/unit/test_reflexion.py
+++ b/tests/unit/test_reflexion.py
@@ -4,6 +4,10 @@ Unit tests for ReflexionPattern
 Tests error learning and prevention functionality.
 """
 
+import hashlib
+import json
+from datetime import datetime, timedelta
+
 import pytest
 
 from superclaude.pm_agent.reflexion import ReflexionPattern
@@ -158,6 +162,62 @@ class TestReflexionPattern:
         assert found["solution"] == "Create config.json in project root"
 
 
+def _solved(test_name):
+    return {
+        "test_name": test_name,
+        "error_type": "ValueError",
+        "error_message": "bad value",
+        "solution": "fix it",
+    }
+
+
+def test_unsafe_test_names_stay_inside_mistakes_folder(tmp_path):
+    reflexion = ReflexionPattern(memory_dir=tmp_path / "docs" / "memory")
+    short = hashlib.sha256(b"a/b").hexdigest()[:8]
+    # names that clean up alike, and a safe name that looks like a cleaned one
+    names = ["a/b", "a\\b", f"a-b-{short}", "../../escape", "/abs/x", "x" * 300, 42]
+
+    for name in names:
+        reflexion.record_error(_solved(name))
+
+    written = list(tmp_path.rglob("*.md"))
+    assert len(written) == len(names)
+    assert {p.parent for p in written} == {reflexion.mistakes_dir}
+
+
+def test_nothing_is_created_until_an_error_is_recorded(tmp_path):
+    reflexion = ReflexionPattern(memory_dir=tmp_path / "docs" / "memory")
+
+    assert reflexion.get_solution(_solved("test_x")) is None
+    assert reflexion.get_statistics()["total_errors"] == 0
+    assert list(tmp_path.iterdir()) == []
+
+    reflexion.record_error(_solved("test_x"))
+    assert reflexion.solutions_file.exists()
+
+
+def test_timestamp_is_utc(tmp_path):
+    reflexion = ReflexionPattern(memory_dir=tmp_path / "docs" / "memory")
+    error = _solved("test_x")
+
+    reflexion.record_error(error)
+
+    stamp = datetime.fromisoformat(error["timestamp"])
+    assert stamp.utcoffset() == timedelta(0)
+
+
+def test_lookup_skips_a_line_that_is_not_an_object(tmp_path):
+    memory_dir = tmp_path / "docs" / "memory"
+    memory_dir.mkdir(parents=True)
+    (memory_dir / "solutions_learned.jsonl").write_text(
+        '[]\n"abc"\n' + json.dumps(_solved("test_x")) + "\n"
+    )
+
+    found = ReflexionPattern(memory_dir=memory_dir).get_solution(_solved("test_x"))
+
+    assert found["solution"] == "fix it"
+
+
 @pytest.mark.reflexion
 def test_reflexion_marker_integration(reflexion_pattern):
     """
diff --git a/tests/unit/test_reflexion_pollution_guard.py b/tests/unit/test_reflexion_pollution_guard.py
index 63c79c89a3..8edf8794a2 100644
--- a/tests/unit/test_reflexion_pollution_guard.py
+++ b/tests/unit/test_reflexion_pollution_guard.py
@@ -17,7 +17,7 @@ Coverage of pollution vectors (see ``src/superclaude/pm_agent/reflexion.py``
 and ``src/superclaude/pytest_plugin.py``):
   1. The ``reflexion_pattern`` fixture (function-scoped, env-var seeded).
   2. The ``pytest_runtest_makereport`` hook (bare construction).
-  3. The 7 bare ``ReflexionPattern()`` calls in
+  3. The bare ``ReflexionPattern()`` calls in
      ``tests/unit/test_reflexion.py``.
 
 The autouse fixture in ``tests/conftest.py`` redirects all three vectors
@@ -26,7 +26,7 @@ fixture (also in ``tests/conftest.py``) verifies that redirect held for
 the whole session.
 """
 
-from datetime import datetime
+from datetime import datetime, timezone
 from pathlib import Path
 
 import pytest
@@ -47,7 +47,7 @@ def test_no_dated_mistake_files_created_today():
     if not MISTAKES_DIR.exists():
         pytest.skip(f"{MISTAKES_DIR} does not exist — guard inert on fresh checkout")
 
-    today = datetime.now().strftime("%Y-%m-%d")
+    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
     today_files = list(MISTAKES_DIR.glob(f"test_*-{today}.md"))
     today_files += list(MISTAKES_DIR.glob(f"unknown-{today}.md"))
 

checkout root: /home/coder/workspaces/worktrees/IronClaude/issue-1776
Codegraph context
index_state: stale; do not call codegraph, use Grep and Read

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
