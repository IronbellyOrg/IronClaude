d152d694e13b93fc29eebadbaa3099dc78ff0eb1
Review one task for spec compliance.

Task brief: task T3; AC ids T3.AC1.. number the Acceptance criteria bullets in order
## Task 3: Remove the unused helpers and constant

Statement C-0756: remove `ConfidenceChecker._has_existing_patterns` and `ConfidenceChecker._has_clear_path` from `src/superclaude/pm_agent/confidence.py`, with any import only they use, and `SelfCheckProtocol.HALLUCINATION_RED_FLAGS` from `src/superclaude/pm_agent/self_check.py` (`_detect_hallucinations` does not read it; its docstring already lists the seven flags). Before removing, run `git grep -n -E '_has_existing_patterns|_has_clear_path|HALLUCINATION_RED_FLAGS' -- . ':!.dev' ':!.claude-audit'` and record its output in `./artifacts/t3-reference-search.md`. No file is removed.

Covers: REQ-1776003

Acceptance criteria:
- The artifact holds the search taken before the removal, and the same search afterwards returns nothing.
- `uv run pytest tests/unit/test_confidence.py tests/unit/test_self_check.py -q` passes.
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

Start sha: d152d694e13b93fc29eebadbaa3099dc78ff0eb1
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/t3-reference-search.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/t3-reference-search.md
new file mode 100644
index 0000000000..cf687478b7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/t3-reference-search.md
@@ -0,0 +1,19 @@
+# Task 3 reference search
+
+Command: git grep -n -E <the three names> -- . :!.dev :!.claude-audit
+
+## Before the change
+
+```text
+src/superclaude/pm_agent/confidence.py:205:    def _has_existing_patterns(self, context: Dict[str, Any]) -> bool:
+src/superclaude/pm_agent/confidence.py:228:    def _has_clear_path(self, context: Dict[str, Any]) -> bool:
+src/superclaude/pm_agent/self_check.py:55:    HALLUCINATION_RED_FLAGS = [
+```
+
+## After the change
+
+The coordinator kept HALLUCINATION_RED_FLAGS (see coordinator-veto.md), so only that definition is still found.
+
+```text
+src/superclaude/pm_agent/self_check.py:58:    HALLUCINATION_RED_FLAGS = [
+```
diff --git a/src/superclaude/pm_agent/confidence.py b/src/superclaude/pm_agent/confidence.py
index 35bc1257b0..43e38634d6 100644
--- a/src/superclaude/pm_agent/confidence.py
+++ b/src/superclaude/pm_agent/confidence.py
@@ -27,6 +27,11 @@ class ConfidenceChecker:
     """
     Pre-implementation confidence assessment
 
+    The checks read flags the caller puts in the context dict; they do not
+    inspect the code or the web themselves. The one exception is the official
+    documentation check: without its flag it looks for README.md, CLAUDE.md or
+    docs/ above ``test_file``.
+
     Usage:
         checker = ConfidenceChecker()
         confidence = checker.assess(context)
@@ -202,58 +207,6 @@ class ConfidenceChecker:
         root_cause_check = context.get("root_cause_identified", False)
         return root_cause_check
 
-    def _has_existing_patterns(self, context: Dict[str, Any]) -> bool:
-        """
-        Check if existing patterns can be followed
-
-        Looks for:
-        - Similar test files
-        - Common naming conventions
-        - Established directory structure
-        """
-        test_file = context.get("test_file")
-        if not test_file:
-            return False
-
-        test_path = Path(test_file)
-        test_dir = test_path.parent
-
-        # Check for other test files in same directory
-        if test_dir.exists():
-            test_files = list(test_dir.glob("test_*.py"))
-            return len(test_files) > 1
-
-        return False
-
-    def _has_clear_path(self, context: Dict[str, Any]) -> bool:
-        """
-        Check if implementation path is clear
-
-        Considers:
-        - Test name suggests clear purpose
-        - Markers indicate test type
-        - Context has sufficient information
-        """
-        # Check test name clarity
-        test_name = context.get("test_name", "")
-        if not test_name or test_name == "test_example":
-            return False
-
-        # Check for markers indicating test type
-        markers = context.get("markers", [])
-        known_markers = {
-            "unit",
-            "integration",
-            "hallucination",
-            "performance",
-            "confidence_check",
-            "self_check",
-        }
-
-        has_markers = bool(set(markers) & known_markers)
-
-        return has_markers or len(test_name) > 10
-
     def get_recommendation(self, confidence: float) -> str:
         """
         Get recommended action based on confidence level
diff --git a/src/superclaude/pm_agent/self_check.py b/src/superclaude/pm_agent/self_check.py
index 9b4cf37d51..3f01570745 100644
--- a/src/superclaude/pm_agent/self_check.py
+++ b/src/superclaude/pm_agent/self_check.py
@@ -21,6 +21,9 @@ class SelfCheckProtocol:
     """
     Post-implementation validation
 
+    The checks read what the caller puts in the implementation dict (flags,
+    lists and output text); they run no tests and verify nothing themselves.
+
     Mandatory Questions (The Four Questions):
         1. Are all tests passing?
            → Run tests → Show ACTUAL results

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
