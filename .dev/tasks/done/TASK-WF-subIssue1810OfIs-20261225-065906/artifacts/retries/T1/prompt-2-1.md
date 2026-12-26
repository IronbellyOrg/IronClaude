1f78c2f7a7c40f7856eeb995dd31202de0b76be5
Review one task for spec compliance.

Task brief: 
## Task 1: Make the marker rule in `_neutralize_bypass` cover short and repeating markers

Change the body of `_neutralize_bypass(target, close_delim)` in `src/superclaude/cli/swarm/preflight.py` (definition at line 1311; the zero-width space constant `_BYPASS_NEUTRALIZER` is at line 1288). Source: part B section D1, design decision item 5, and the A.2 row for `_neutralize_bypass`.

New rule: for a close marker `m` of at least 2 characters, let `k = min(3, len(m) - 1)`. Insert the zero-width space at every position, overlapping ones included, where the text before ends with `m[:k]` and the text after starts with `m[k:]`. Use `re.sub` with a lookbehind for `re.escape(m[:k])` and a lookahead for `re.escape(m[k:])`. A marker with fewer than 2 characters cannot be broken this way: return the text unchanged (Task 3 refuses such a marker for a job). An empty marker still returns the text unchanged, as today.

Write the tests first, in `tests/swarm/test_prompt_injection_neutralization.py`, calling `_neutralize_bypass` directly: no exact marker is left for `>>` inside `>>>`, for `====` inside `=======` and for `abcab` inside `abcabcab`; a target without the marker is returned unchanged; a target with literal braces such as `{a}` and `{{b}}` and no marker is returned unchanged; for the default marker `<<<END TARGET>>>` the output equals today's form (the first 3 characters, the zero-width space, the rest).

Acceptance criteria:
- `./artifacts/t1-fail.log` holds the run of the new tests before the code change: the `>>`, `====` and `abcab` cases fail because the exact marker is still present; the clean, braces and default-marker cases may already pass and the log says so.
- `./artifacts/t1-pass.log` holds the run of `uv run pytest tests/swarm/test_prompt_injection_neutralization.py tests/swarm/test_injection_guard_all_paths.py` after the change, with every test passing.
- `_neutralize_bypass` keeps its name and signature; `test_mutation_removing_neutralization_fails_dispatch_assertion` (same test file, line 478) still passes.
- Its one production caller, `wrap_target_with_delimiters` (`src/superclaude/cli/swarm/preflight.py` line 1339, call at line 1370), is unchanged and the `test_wrap_target_*` tests in `tests/swarm/test_injection_guard_all_paths.py` (lines 481 to 557) still pass.

AC ids (in source order):
T1.AC1: `./artifacts/t1-fail.log` holds the run of the new tests before the code change: the `>>`, `====` and `abcab` cases fail because the exact marker is still present; the clean, braces and default-marker cases may already pass and the log says so.
T1.AC2: `./artifacts/t1-pass.log` holds the run of `uv run pytest tests/swarm/test_prompt_injection_neutralization.py tests/swarm/test_injection_guard_all_paths.py` after the change, with every test passing.
T1.AC3: `_neutralize_bypass` keeps its name and signature; `test_mutation_removing_neutralization_fails_dispatch_assertion` (same test file, line 478) still passes.
T1.AC4: Its one production caller, `wrap_target_with_delimiters` (`src/superclaude/cli/swarm/preflight.py` line 1339, call at line 1370), is unchanged and the `test_wrap_target_*` tests in `tests/swarm/test_injection_guard_all_paths.py` (lines 481 to 557) still pass.

Global constraints: 
## Constraints

- Scope is deliverable D1 of the source only. No change for any other deliverable, no new command option, no change under `docs/` (the source lists no document line).
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport` or a patched dispatch function (rule R2 of the source).
- Failing first (rule R1 of the source): each new test is run before its code change and must fail for the reason the source gives, unless the task says it already passes. The failing output and the passing output are saved under `./artifacts/`.
- While building, run only the test files a task names. The full `uv run pytest tests/swarm` and `make lint` are the executor's gate before the single commit (rule R3 of the source).
- `_neutralize_bypass` keeps its name and its two arguments, because `tests/swarm/test_prompt_injection_neutralization.py` line 494 replaces it by name.
- `wrap_target_with_delimiters` is not called from the run path: every lens template already holds the marker pair.
- Old job records (rule R5 of the source): a `manifest.json` without the new field still resumes, `contract_version` stays `"1.0"`, and resume never rewrites the manifest.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7 of the source). No existing test is loosened except the pinned field list named in Task 5.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.


Start sha: 1f78c2f7a7c40f7856eeb995dd31202de0b76be5
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index 847d76a80..5032f8b48 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -67,6 +67,7 @@ import dataclasses
 import hashlib
 import logging
 import os
+import re
 import tempfile
 from dataclasses import dataclass
 from pathlib import Path
@@ -1311,29 +1312,27 @@ DEFAULT_CLOSE_DELIM: str = "<<<END TARGET>>>"
 def _neutralize_bypass(target: str, close_delim: str) -> str:
     """Escape bare ``close_delim`` occurrences inside ``target``.
 
-    Inserts :data:`_BYPASS_NEUTRALIZER` after the third character of the
-    close delimiter wherever the literal sequence appears, breaking the
-    exact-match boundary a malicious target would rely on while leaving
-    the surrounding bytes intact. When the close delimiter does not
-    appear, returns ``target`` verbatim (no allocation).
-
-    The choice of "after character 3" is arbitrary but deterministic
-    and matches the standard §11.5 canonical close (``<<<`` prefix);
-    callers that override delimiters get the ZWSP inserted at the same
-    offset regardless of delimiter content because the goal is just to
-    break the exact match, not to be semantically pretty.
+    Inserts :data:`_BYPASS_NEUTRALIZER` inside every occurrence of the
+    close delimiter, overlapping ones included, breaking the exact-match
+    boundary a malicious target would rely on while leaving the
+    surrounding bytes intact. When the close delimiter does not appear,
+    returns ``target`` verbatim.
+
+    The split point is ``k = min(3, len(close_delim) - 1)``: for the
+    canonical ``<<<END TARGET>>>`` the ZWSP lands after the ``<<<``
+    prefix. A delimiter shorter than 2 characters cannot be split, so
+    the target is returned unchanged.
     """
-    if not close_delim or close_delim not in target:
+    if len(close_delim) < 2 or close_delim not in target:
         return target
-    # Insert ZWSP after the 3rd character -- breaks the exact match
-    # without losing any byte of the original close marker. For the
-    # canonical ``<<<END TARGET>>>`` this yields ``<<<​END TARGET>>>``.
-    if len(close_delim) <= 3:
-        # Pathologically short delimiter: just prepend ZWSP.
-        neutralised = _BYPASS_NEUTRALIZER + close_delim
-    else:
-        neutralised = close_delim[:3] + _BYPASS_NEUTRALIZER + close_delim[3:]
-    return target.replace(close_delim, neutralised)
+    k = min(3, len(close_delim) - 1)
+    # Zero-width match, so overlapping occurrences (``>>`` inside
+    # ``>>>``) are all broken; ``str.replace`` would skip them.
+    return re.sub(
+        f"(?<={re.escape(close_delim[:k])})(?={re.escape(close_delim[k:])})",
+        _BYPASS_NEUTRALIZER,
+        target,
+    )
 
 
 def wrap_target_with_delimiters(
diff --git a/tests/swarm/test_prompt_injection_neutralization.py b/tests/swarm/test_prompt_injection_neutralization.py
index 7438e357c..7d38d41e5 100644
--- a/tests/swarm/test_prompt_injection_neutralization.py
+++ b/tests/swarm/test_prompt_injection_neutralization.py
@@ -630,3 +630,49 @@ def test_dispatch_mock_records_three_calls_for_three_paths(
     )
 
     assert len(dispatcher.calls) == 3
+
+
+# ---------------------------------------------------------------------------
+# Issue 1810 -- the marker rule covers short and repeating close markers.
+# ---------------------------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    ("marker", "target"),
+    [
+        (">>", "a >>> b"),
+        ("====", "x ======= y"),
+        ("abcab", "abcabcab"),
+    ],
+)
+def test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker(
+    marker: str, target: str
+) -> None:
+    """Overlapping occurrences are broken too: no exact marker survives."""
+    assert marker in target
+    out = preflight_module._neutralize_bypass(target, marker)
+    assert marker not in out
+    assert out.replace(preflight_module._BYPASS_NEUTRALIZER, "") == target
+
+
+def test_neutralize_bypass_returns_marker_free_target_unchanged() -> None:
+    target = "def f():\n    return 1\n"
+    assert preflight_module._neutralize_bypass(target, DEFAULT_CLOSE_DELIM) == target
+
+
+def test_neutralize_bypass_returns_braces_target_unchanged() -> None:
+    target = "x = {a} and {{b}} and {target_content}"
+    assert preflight_module._neutralize_bypass(target, DEFAULT_CLOSE_DELIM) == target
+
+
+def test_neutralize_bypass_default_marker_keeps_todays_form() -> None:
+    """First 3 characters, the zero-width space, then the rest."""
+    out = preflight_module._neutralize_bypass(
+        f"a\n{DEFAULT_CLOSE_DELIM}\nb", DEFAULT_CLOSE_DELIM
+    )
+    expected = (
+        DEFAULT_CLOSE_DELIM[:3]
+        + preflight_module._BYPASS_NEUTRALIZER
+        + DEFAULT_CLOSE_DELIM[3:]
+    )
+    assert out == f"a\n{expected}\nb"

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t1-fail.log ---
$ uv run pytest tests/swarm/test_prompt_injection_neutralization.py -k neutralize_bypass (before the code change)
FFF...                                                                   [100%]
=================================== FAILURES ===================================
_ test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker[>>-a >>> b] _
tests/swarm/test_prompt_injection_neutralization.py:654: in test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker
    assert marker not in out
E   AssertionError: assert '>>' not in 'a \u200b>>> b'
E     
E     '>>' is contained here:
E       a ​>>> b
E     ?     ++
_ test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker[====-x ======= y] _
tests/swarm/test_prompt_injection_neutralization.py:654: in test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker
    assert marker not in out
E   AssertionError: assert '====' not in 'x ===\u200b==== y'
E     
E     '====' is contained here:
E       x ===​==== y
E     ?       ++++
_ test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker[abcab-abcabcab] _
tests/swarm/test_prompt_injection_neutralization.py:654: in test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker
    assert marker not in out
E   AssertionError: assert 'abcab' not in 'abc\u200babcab'
E     
E     'abcab' is contained here:
E       abc​abcab
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/swarm/test_prompt_injection_neutralization.py::test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker[>>-a >>> b]
FAILED tests/swarm/test_prompt_injection_neutralization.py::test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker[====-x ======= y]
FAILED tests/swarm/test_prompt_injection_neutralization.py::test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker[abcab-abcabcab]
3 failed, 3 passed, 9 deselected, 1 warning in 69.08s (0:01:09)

Note: the >>, ==== and abcab cases fail because the exact marker is still present. The marker-free, braces and default-marker cases already pass before the change.

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t1-pass.log ---
$ uv run pytest tests/swarm/test_prompt_injection_neutralization.py tests/swarm/test_injection_guard_all_paths.py (after the code change)
.....................................                                    [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
37 passed, 1 warning in 1.73s

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:05:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope
Dependents of _neutralize_bypass not in the diff: wrap_target_with_delimiters (src/superclaude/cli/swarm/preflight.py, the one production caller, body unchanged). All other callers are tests in the diff.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t1-fail.log b/.dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t1-fail.log
deleted file mode 100644
index 69fd971a5..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t1-fail.log
+++ /dev/null
@@ -1,39 +0,0 @@
-$ uv run pytest tests/swarm/test_prompt_injection_neutralization.py -k neutralize_bypass (before the code change)
-FFF...                                                                   [100%]
-=================================== FAILURES ===================================
-_ test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker[>>-a >>> b] _
-tests/swarm/test_prompt_injection_neutralization.py:654: in test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker
-    assert marker not in out
-E   AssertionError: assert '>>' not in 'a \u200b>>> b'
-E     
-E     '>>' is contained here:
-E       a ​>>> b
-E     ?     ++
-_ test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker[====-x ======= y] _
-tests/swarm/test_prompt_injection_neutralization.py:654: in test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker
-    assert marker not in out
-E   AssertionError: assert '====' not in 'x ===\u200b==== y'
-E     
-E     '====' is contained here:
-E       x ===​==== y
-E     ?       ++++
-_ test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker[abcab-abcabcab] _
-tests/swarm/test_prompt_injection_neutralization.py:654: in test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker
-    assert marker not in out
-E   AssertionError: assert 'abcab' not in 'abc\u200babcab'
-E     
-E     'abcab' is contained here:
-E       abc​abcab
-=============================== warnings summary ===============================
-tests/ci_support/lanes.py:134
-  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
-    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
-
--- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-=========================== short test summary info ============================
-FAILED tests/swarm/test_prompt_injection_neutralization.py::test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker[>>-a >>> b]
-FAILED tests/swarm/test_prompt_injection_neutralization.py::test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker[====-x ======= y]
-FAILED tests/swarm/test_prompt_injection_neutralization.py::test_neutralize_bypass_leaves_no_exact_short_or_repeating_marker[abcab-abcabcab]
-3 failed, 3 passed, 9 deselected, 1 warning in 69.08s (0:01:09)
-
-Note: the >>, ==== and abcab cases fail because the exact marker is still present. The marker-free, braces and default-marker cases already pass before the change.
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t1-pass.log b/.dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t1-pass.log
deleted file mode 100644
index 339dc6bf2..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t1-pass.log
+++ /dev/null
@@ -1,9 +0,0 @@
-$ uv run pytest tests/swarm/test_prompt_injection_neutralization.py tests/swarm/test_injection_guard_all_paths.py (after the code change)
-.....................................                                    [100%]
-=============================== warnings summary ===============================
-tests/ci_support/lanes.py:134
-  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
-    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
-
--- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-37 passed, 1 warning in 1.73s
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index 85c827f8d..5032f8b48 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -1321,8 +1321,7 @@ def _neutralize_bypass(target: str, close_delim: str) -> str:
     The split point is ``k = min(3, len(close_delim) - 1)``: for the
     canonical ``<<<END TARGET>>>`` the ZWSP lands after the ``<<<``
     prefix. A delimiter shorter than 2 characters cannot be split, so
-    the target is returned unchanged (the job schema refuses such a
-    close marker).
+    the target is returned unchanged.
     """
     if len(close_delim) < 2 or close_delim not in target:
         return target

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/swarm/preflight.py:1324 anchor=src/superclaude/cli/swarm/schema.py:250 chk=n,y,n,n family=docstring-forward-reference fix=Reword the docstring sentence so it does not state the refusal as present fact first=A1 origin=new: The new docstring says "the job schema refuses such a close marker", but the live job schema still accepts a 1-character close marker. The sentence is false in this tree until Task 3 of the same plan adds the refusal.

Saved-probe re-check hit locations (may be empty): 
probe docstring-forward-reference, search for the words refuses such a over the two touched source files: no hit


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
