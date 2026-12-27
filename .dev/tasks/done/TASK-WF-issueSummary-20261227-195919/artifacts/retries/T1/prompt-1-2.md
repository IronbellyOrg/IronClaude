7b573ffb228005db730ee18ee95858b2a39882bc
Review one task for spec compliance.

Task brief: task T1; AC ids T1.AC1.. number the Acceptance criteria bullets in order
## Task 1: Return only solved records from get_solution

In `src/superclaude/pm_agent/reflexion.py`, change `ReflexionPattern._search_local_files` (statement C-0757). Today the first matching row is returned even when it has no `solution`, so an error that was only recorded is reported as known. Skip a matching row whose `solution` is missing or empty and keep reading, so a later solved row is found. In `tests/unit/test_reflexion.py`, the calls to `get_solution` pass a string where a dictionary is expected: pass the error as a dictionary and assert the returned solution text, not `solution is None or isinstance(solution, str)`. Update the sentences that describe the lookup as returning the first matching row, or that say an unsolved row is returned or stops the search (F2: also `docs/user-guide/memory-system.md:74` and `docs/reference/pm-agent-autonomous-reflection.md:214-215`), in `docs/user-guide/memory-system.md`, `docs/memory/README.md`, `docs/memory/pm_context.md`, `docs/mcp/mcp-integration-policy.md` and `docs/reference/pm-agent-autonomous-reflection.md`; record these files and the reason in `./artifacts/t1-docs.md`.

Covers: REQ-1776002

Acceptance criteria:
- After recording an error without a solution, `get_solution` for it returns None; after then recording the same error with a solution, it returns that solution. This test fails before the change and passes after it.
- No call in `tests/unit/test_reflexion.py` passes a string to `get_solution`, and each lookup test asserts the returned solution text.
- The five documents say the first matching row that has a solution is returned, and none says an unsolved row is returned or stops the search (F2).
- `uv run pytest tests/unit/test_reflexion.py -q` passes.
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

Start sha: 7b573ffb228005db730ee18ee95858b2a39882bc
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/t1-docs.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/t1-docs.md
new file mode 100644
index 0000000000..da2b891df1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/t1-docs.md
@@ -0,0 +1,7 @@
+# Task 1: documents changed outside the issue's allowed list
+
+- docs/user-guide/memory-system.md: said an unsolved row is returned and that the first matching row is returned; both are false after the lookup change.
+- docs/memory/README.md: said the first matching row is returned.
+- docs/memory/pm_context.md: said the first stored row at 0.7 overlap is returned.
+- docs/mcp/mcp-integration-policy.md: said the first stored row at 0.7 overlap is returned.
+- docs/reference/pm-agent-autonomous-reflection.md: said the first matching row is returned and that it may have no solution.
diff --git a/docs/mcp/mcp-integration-policy.md b/docs/mcp/mcp-integration-policy.md
index d402eccbc3..5654e5f358 100644
--- a/docs/mcp/mcp-integration-policy.md
+++ b/docs/mcp/mcp-integration-policy.md
@@ -57,14 +57,14 @@ PM Agent Role: None (the PM agent definition does not call it)
 
 Capabilities:
   - record_error(): append a caller-supplied error dictionary to solutions_learned.jsonl
-  - get_solution(): return the first stored row whose signature overlaps at 0.7 or higher
+  - get_solution(): return the first stored row with a solution whose signature overlaps at 0.7 or higher
   - get_statistics(): count rows and rows that have a solution
 
 Implementation:
   Location: src/superclaude/pm_agent/reflexion.py
   Storage: <memory_dir>/solutions_learned.jsonl (default docs/memory/); mistake notes in the sibling mistakes/ directory
   Directory: memory_dir argument > non-empty REFLEXION_OUTPUT_DIR > docs/memory/ under the current directory
-  Search: lowercase word-set overlap on error_type + error_message + test_name; 0.7 inclusive; first match in file order
+  Search: lowercase word-set overlap on error_type + error_message + test_name; 0.7 inclusive; first solved match in file order
 
 Note: Internal Python class, not an external MCP server. It does not redact secrets;
       callers must redact before recording.
diff --git a/docs/memory/README.md b/docs/memory/README.md
index d4a91c55fd..b0f07093a6 100644
--- a/docs/memory/README.md
+++ b/docs/memory/README.md
@@ -4,7 +4,7 @@ This directory holds memory and learning data used by the SuperClaude Framework'
 
 ## Overview
 
-1. **ReflexionPattern** - explicit error-learning API (`src/superclaude/pm_agent/reflexion.py`). Stores error records in `solutions_learned.jsonl` and returns the first stored row that resembles a new error. It is not loaded at session start and the PM Agent does not call it for you. See the [user guide](../user-guide/memory-system.md) for the exact contract.
+1. **ReflexionPattern** - explicit error-learning API (`src/superclaude/pm_agent/reflexion.py`). Stores error records in `solutions_learned.jsonl` and returns the first stored row with a solution that resembles a new error. It is not loaded at session start and the PM Agent does not call it for you. See the [user guide](../user-guide/memory-system.md) for the exact contract.
 2. **Workflow Metrics** - documented design for performance tracking; no tracked code writes the file (see below)
 3. **Pattern Learning** - legacy pattern records; no tracked code adds to them (see below)
 
@@ -18,7 +18,7 @@ This directory holds memory and learning data used by the SuperClaude Framework'
 
 The location depends on how `ReflexionPattern` is constructed: the `memory_dir` argument, else a non-empty `REFLEXION_OUTPUT_DIR`, else `docs/memory/` under the current working directory. Detailed mistake write-ups go to the sibling `mistakes/` directory (default `docs/mistakes/`).
 
-The lookup compares lowercase, whitespace-separated word sets built from `error_type`, `error_message` (each run of digits replaced by `N`, then cut to the first 100 characters) and `test_name`. A stored row matches when shared words divided by all distinct words is 0.7 or higher (exactly 0.7 matches). Rows are read in file order and the first matching row is returned. There is no ranking and no newest-first order, and no other field, such as `status`, affects matching.
+The lookup compares lowercase, whitespace-separated word sets built from `error_type`, `error_message` (each run of digits replaced by `N`, then cut to the first 100 characters) and `test_name`. A stored row matches when shared words divided by all distinct words is 0.7 or higher (exactly 0.7 matches). Rows are read in file order and the first matching row that has a non-empty `solution` is returned; rows without one are skipped. There is no ranking and no newest-first order, and no other field, such as `status`, affects matching.
 
 Storage is this local file only. `get_solution()` first calls a MindBase hook, but that hook is a stub that always returns `None`; no MindBase backend is implemented.
 
@@ -195,7 +195,7 @@ No file-size figure has been measured. Earlier text quoted 0.5-1 KB per metrics
 
 ### Search Performance
 
-No size or search-time figure has been measured for `solutions_learned.jsonl`. The lookup reads the file from the top on every call and stops at the first matching row, so a lookup that finds no match reads every line.
+No size or search-time figure has been measured for `solutions_learned.jsonl`. The lookup reads the file from the top on every call and stops at the first matching row that has a solution, so a lookup that finds no such row reads every line.
 
 ## Troubleshooting
 
@@ -211,11 +211,11 @@ Fix the ownership or permissions by hand, after making a backup, and only on the
 
 ### Corrupted JSON
 
-There is no repair command. The lookup skips a line that is not valid JSON. A line that is valid JSON but not an object makes `get_statistics()` raise and can make `get_solution()` raise. A row with an `error_type`, `error_message` or `test_name` key whose value is not a string makes `get_solution()` raise when the lookup reaches it, unless an earlier row matched first. To fix any of these, back up the file, read it, and correct or remove the line by hand.
+There is no repair command. The lookup skips a line that is not valid JSON. A line that is valid JSON but not an object makes `get_statistics()` raise and can make `get_solution()` raise. A row with an `error_type`, `error_message` or `test_name` key whose value is not a string makes `get_solution()` raise when the lookup reaches it, unless an earlier solved row matched first. To fix any of these, back up the file, read it, and correct or remove the line by hand.
 
 ### Duplicate Entries
 
-There is no deduplication command. After a backup, read the file and decide by hand which rows to keep. The lookup returns the first matching row in file order, so an earlier duplicate answers before a later one.
+There is no deduplication command. After a backup, read the file and decide by hand which rows to keep. The lookup returns the first matching row that has a solution, in file order, so an earlier solved duplicate answers before a later one.
 
 ## Related Documentation
 
diff --git a/docs/memory/pm_context.md b/docs/memory/pm_context.md
index 1584080695..9df85a7422 100644
--- a/docs/memory/pm_context.md
+++ b/docs/memory/pm_context.md
@@ -66,7 +66,7 @@ Ultra-Heavy (20K+ tokens):      "redesign", "migration" → Layer 5 (full + rese
 
 Superseded. The original entries here described an automatic "ReflexionMemory" and an optional "mindbase" with per-layer token costs and savings. What exists today:
 
-- **ReflexionPattern**: an explicit Python API (`src/superclaude/pm_agent/reflexion.py`) that stores error records in `solutions_learned.jsonl` and returns the first stored row at 0.7 word-set overlap. Nothing loads it automatically.
+- **ReflexionPattern**: an explicit Python API (`src/superclaude/pm_agent/reflexion.py`) that stores error records in `solutions_learned.jsonl` and returns the first stored row with a solution at 0.7 word-set overlap. Nothing loads it automatically.
 - **mindbase**: optional external service you install yourself; the Python hook for it is an unimplemented stub, and its availability is unverified.
 - **Historical estimates (unmeasured, not current claims)**: ReflexionMemory Layer 1 650 tokens and Layer 3 3.5-4K; mindbase Layer 1 500 and Layer 3 3-3.5K; savings of 20-35% and an additional 10-15%.
 
diff --git a/docs/reference/pm-agent-autonomous-reflection.md b/docs/reference/pm-agent-autonomous-reflection.md
index c9f8aa2e76..b2ada3baad 100644
--- a/docs/reference/pm-agent-autonomous-reflection.md
+++ b/docs/reference/pm-agent-autonomous-reflection.md
@@ -44,7 +44,7 @@ PM Agentの自律的振り返りとトークン最適化システム。**間違
 
 1. 不確実な時は**素直に質問してきます** (Low Confidence <70%)
 2. 完了報告時に**必ずテスト結果を提示**します
-3. 記録済みの似たエラーは `get_solution()` で検索できます (最初に一致した記録を返すだけで、自動適用や即時解決の保証はありません)
+3. 記録済みの似たエラーは `get_solution()` で検索できます (解決策が記録された、最初に一致した記録を返すだけで、自動適用や即時解決の保証はありません)
 
 ### For Developers
 
@@ -206,13 +206,12 @@ Process:
        * Builds a signature from error_type, error_message (digits become N, first
          100 characters) and test_name
        * Reads solutions_learned.jsonl from the top, in file order
-       * Returns the first stored row whose word-set overlap is 0.7 or higher
-         ({solution, root_cause, prevention, timestamp}), or None
+       * Returns the first stored row with a solution whose word-set overlap is
+         0.7 or higher ({solution, root_cause, prevention, timestamp}), or None
        * MindBase semantic search is NOT implemented (the hook is a stub returning None)
 
   2. IF a row is returned:
-     → Read it and decide whether it applies. Nothing applies it for you, and a returned
-       row may have no solution (its fields come back as None).
+     → Read it and decide whether it applies. Nothing applies it for you.
 
   3. ELSE (None):
      → Root cause investigation (WebSearch, docs, patterns)
@@ -340,7 +339,7 @@ Self-Check Protocol (This System):
 
 Reflexion Pattern (This System):
   → Executed only when called explicitly (plus the opt-in pytest recorder)
-  → Lookup: local solutions_learned.jsonl, first match at 0.7 word-set overlap (no MindBase)
+  → Lookup: local solutions_learned.jsonl, first match with a solution at 0.7 word-set overlap (no MindBase)
   → Effect on error recurrence: unmeasured
 
 Workflow Metrics (documented design; nothing in this repository writes the file):
diff --git a/docs/user-guide/memory-system.md b/docs/user-guide/memory-system.md
index 5de36ee974..f64797c612 100644
--- a/docs/user-guide/memory-system.md
+++ b/docs/user-guide/memory-system.md
@@ -1,6 +1,6 @@
 # Memory System Guide
 
-SuperClaude includes an error-learning helper called **ReflexionPattern** (`src/superclaude/pm_agent/reflexion.py`). It stores error records in a local JSONL file and looks up an earlier record that resembles a new error.
+SuperClaude includes an error-learning helper called **ReflexionPattern** (`src/superclaude/pm_agent/reflexion.py`). It stores error records in a local JSONL file and looks up an earlier solved record that resembles a new error.
 
 This guide describes what the code does today. Where something is not implemented or not measured, it says so.
 
@@ -66,12 +66,12 @@ Fields the code reads: `error_type`, `error_message`, `test_name` (used for matc
 1. Build a signature from the keys that are present, joined with ` | `: `error_type`, then `error_message`, then `test_name`. In the message, every run of digits becomes `N` and only the first 100 characters are kept.
 2. Read `solutions_learned.jsonl` from the top, in file order. Lines that are not valid JSON are skipped. Each stored row gets a signature built the same way.
 3. Two signatures match when their word sets overlap enough. Words are the lowercase, whitespace-separated tokens of the signature (the ` | ` separator counts as one token). The test is `shared words / all distinct words >= 0.7`. Exactly 0.7 counts as a match.
-4. The **first matching row** is returned as `{"solution", "root_cause", "prevention", "timestamp"}`. Missing fields come back as `None`.
+4. The **first matching row that has a non-empty `solution`** is returned as `{"solution", "root_cause", "prevention", "timestamp"}`. Missing fields other than `solution` come back as `None`.
 
 What this means in practice:
 
-- There is no ranking, no "best match", and no newest-first ordering. A row earlier in the file wins over a later one.
-- A matching row with no `solution` is still returned (with `solution` set to `None`).
+- There is no ranking, no "best match", and no newest-first ordering. Among solved rows, one earlier in the file wins over a later one.
+- A matching row with no `solution` is skipped: an error that was only recorded is not a known solution.
 - No other field, such as `status` or a "deprecated" marker, affects whether a row matches.
 - A row with none of `error_type`, `error_message` or `test_name` has an empty signature and never matches.
 - If the error you look up has none of `error_type`, `error_message` or `test_name`, nothing matches.
@@ -170,11 +170,11 @@ cp docs/memory/solutions_learned.jsonl "$HOME/solutions_learned.jsonl.bak"
 
 Keep the backup outside the repository so it is not committed by accident.
 
-Do not delete, deduplicate, truncate or rotate this file with a script. It may hold rows you want to keep, including rows written for other purposes. Remove or fix a line by editing it by hand after you have read it. The lookup skips a line that is not valid JSON. A line that is valid JSON but not an object makes `get_statistics()` raise and can make `get_solution()` raise. A row with an `error_type`, `error_message` or `test_name` key whose value is not a string makes `get_solution()` raise when the lookup reaches it, unless an earlier row matched first.
+Do not delete, deduplicate, truncate or rotate this file with a script. It may hold rows you want to keep, including rows written for other purposes. Remove or fix a line by editing it by hand after you have read it. The lookup skips a line that is not valid JSON. A line that is valid JSON but not an object makes `get_statistics()` raise and can make `get_solution()` raise. A row with an `error_type`, `error_message` or `test_name` key whose value is not a string makes `get_solution()` raise when the lookup reaches it, unless an earlier solved row matched first.
 
 ## Performance
 
-No token-savings, latency, file-size or error-recurrence figures have been measured for this system. Earlier versions of this guide quoted percentages and timings that no measurement in this repository supports; they have been removed. The lookup reads the file from the top on every call and stops at the first matching row, so a lookup with no match reads every line; how long that takes has not been measured.
+No token-savings, latency, file-size or error-recurrence figures have been measured for this system. Earlier versions of this guide quoted percentages and timings that no measurement in this repository supports; they have been removed. The lookup reads the file from the top on every call and stops at the first matching row that has a solution, so a lookup with no such row reads every line; how long that takes has not been measured.
 
 ## Troubleshooting
 
@@ -186,7 +186,8 @@ Normal until the first `record_error()` call.
 
 1. Check the signature: the row needs `error_type`, `error_message` or `test_name`.
 2. Compare the word overlap by hand (see the worked example). It must reach 0.7.
-3. Remember that the first matching row is returned, so an earlier row may be answering instead.
+3. Check that the row has a non-empty `solution`; rows without one are skipped.
+4. Remember that the first matching row that has a solution is returned, so an earlier one may be answering instead.
 
 ### Records appear in an unexpected directory
 
diff --git a/src/superclaude/pm_agent/reflexion.py b/src/superclaude/pm_agent/reflexion.py
index d46be1bc9a..9e03e0ef0b 100644
--- a/src/superclaude/pm_agent/reflexion.py
+++ b/src/superclaude/pm_agent/reflexion.py
@@ -206,7 +206,10 @@ class ReflexionPattern:
                     stored_signature = self._create_error_signature(record)
 
                     # Simple similarity check
-                    if self._signatures_match(error_signature, stored_signature):
+                    # A row without a solution is only a sighting: keep reading
+                    if record.get("solution") and self._signatures_match(
+                        error_signature, stored_signature
+                    ):
                         return {
                             "solution": record.get("solution"),
                             "root_cause": record.get("root_cause"),
diff --git a/tests/unit/test_reflexion.py b/tests/unit/test_reflexion.py
index 8bd8d3a5ca..b23b28e289 100644
--- a/tests/unit/test_reflexion.py
+++ b/tests/unit/test_reflexion.py
@@ -60,13 +60,29 @@ class TestReflexionPattern:
 
         reflexion.record_error(error_info)
 
-        # Try to get solution for similar error
-        error_signature = "ImportError: No module named 'pytest'"
-        solution = reflexion.get_solution(error_signature)
+        # Try to get solution for the same error
+        found = reflexion.get_solution(
+            {
+                "error_type": "ImportError",
+                "error_message": "No module named 'pytest'",
+            }
+        )
+
+        assert found["solution"] == "Install pytest: pip install pytest"
+
+    def test_unsolved_error_is_not_a_known_solution(self):
+        """An error recorded without a solution is not reported as known"""
+        reflexion = ReflexionPattern()
+        error = {"error_type": "KeyError", "error_message": "missing key port"}
+
+        reflexion.record_error(dict(error))
+        assert reflexion.get_solution(error) is None
 
-        # Note: Actual implementation might return None if not implemented yet
-        # This test documents expected behavior
-        assert solution is None or isinstance(solution, str)
+        reflexion.record_error({**error, "solution": ""})
+        assert reflexion.get_solution(error) is None
+
+        reflexion.record_error({**error, "solution": "Add port to the config"})
+        assert reflexion.get_solution(error)["solution"] == "Add port to the config"
 
     def test_error_pattern_matching(self):
         """Test error pattern matching functionality"""
@@ -89,11 +105,15 @@ class TestReflexionPattern:
         for error in errors:
             reflexion.record_error(error)
 
-        # Test pattern matching (implementation-dependent)
-        error_signature = "TypeError"
-        solution = reflexion.get_solution(error_signature)
-
-        assert solution is None or isinstance(solution, str)
+        # Each lookup returns the solution of the matching record
+        for error in errors:
+            found = reflexion.get_solution(
+                {
+                    "error_type": error["error_type"],
+                    "error_message": error["error_message"],
+                }
+            )
+            assert found["solution"] == error["solution"]
 
     def test_reflexion_memory_persistence(self, temp_memory_dir):
         """Test that reflexion can work with memory directory"""
@@ -127,12 +147,15 @@ class TestReflexionPattern:
 
         reflexion.record_error(error_info)
 
-        # Session 2: Retrieve solution
-        error_signature = "FileNotFoundError: config.json"
-        solution = reflexion.get_solution(error_signature)
+        # Session 2: a new instance retrieves the solution
+        found = ReflexionPattern().get_solution(
+            {
+                "error_type": "FileNotFoundError",
+                "error_message": "config.json not found",
+            }
+        )
 
-        # Implementation may or may not persist across instances
-        assert solution is None or isinstance(solution, str)
+        assert found["solution"] == "Create config.json in project root"
 
 
 @pytest.mark.reflexion

checkout root: /home/coder/workspaces/worktrees/IronClaude/issue-1776
Codegraph context
index_state: stale; do not call codegraph, use Grep and Read

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/memory/README.md b/docs/memory/README.md
index fa3f240f69..b0f07093a6 100644
--- a/docs/memory/README.md
+++ b/docs/memory/README.md
@@ -4,7 +4,7 @@ This directory holds memory and learning data used by the SuperClaude Framework'
 
 ## Overview
 
-1. **ReflexionPattern** - explicit error-learning API (`src/superclaude/pm_agent/reflexion.py`). Stores error records in `solutions_learned.jsonl` and returns the first stored row that resembles a new error. It is not loaded at session start and the PM Agent does not call it for you. See the [user guide](../user-guide/memory-system.md) for the exact contract.
+1. **ReflexionPattern** - explicit error-learning API (`src/superclaude/pm_agent/reflexion.py`). Stores error records in `solutions_learned.jsonl` and returns the first stored row with a solution that resembles a new error. It is not loaded at session start and the PM Agent does not call it for you. See the [user guide](../user-guide/memory-system.md) for the exact contract.
 2. **Workflow Metrics** - documented design for performance tracking; no tracked code writes the file (see below)
 3. **Pattern Learning** - legacy pattern records; no tracked code adds to them (see below)
 
diff --git a/docs/reference/pm-agent-autonomous-reflection.md b/docs/reference/pm-agent-autonomous-reflection.md
index 8f5b1c4e67..b2ada3baad 100644
--- a/docs/reference/pm-agent-autonomous-reflection.md
+++ b/docs/reference/pm-agent-autonomous-reflection.md
@@ -339,7 +339,7 @@ Self-Check Protocol (This System):
 
 Reflexion Pattern (This System):
   → Executed only when called explicitly (plus the opt-in pytest recorder)
-  → Lookup: local solutions_learned.jsonl, first match at 0.7 word-set overlap (no MindBase)
+  → Lookup: local solutions_learned.jsonl, first match with a solution at 0.7 word-set overlap (no MindBase)
   → Effect on error recurrence: unmeasured
 
 Workflow Metrics (documented design; nothing in this repository writes the file):
diff --git a/docs/user-guide/memory-system.md b/docs/user-guide/memory-system.md
index 1930345c2c..f64797c612 100644
--- a/docs/user-guide/memory-system.md
+++ b/docs/user-guide/memory-system.md
@@ -1,6 +1,6 @@
 # Memory System Guide
 
-SuperClaude includes an error-learning helper called **ReflexionPattern** (`src/superclaude/pm_agent/reflexion.py`). It stores error records in a local JSONL file and looks up an earlier record that resembles a new error.
+SuperClaude includes an error-learning helper called **ReflexionPattern** (`src/superclaude/pm_agent/reflexion.py`). It stores error records in a local JSONL file and looks up an earlier solved record that resembles a new error.
 
 This guide describes what the code does today. Where something is not implemented or not measured, it says so.
 
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T1.AC3 at=docs/memory/README.md:7 overview sentence still gives the old lookup behaviour
F1.2 ac=T1.AC3 at=docs/reference/pm-agent-autonomous-reflection.md:342 summary still says first match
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
