5b416ead27b7c953cb32fd0a29c4defd0ba54c20
Review one task for spec compliance.

Task brief: 
## Task 3: Refuse the three kinds of bad close marker in the job schema

Change `_DELIMITERS_SCHEMA` in `src/superclaude/cli/swarm/schema.py` (lines 244 to 252; `close` is at line 250, today `{"type": "string", "minLength": 1}`). A close marker is refused when it has fewer than 2 characters (the empty string included), when it contains the zero-width space, or when it contains a line break (a line feed or a carriage return). The module validates with `Draft7Validator` (line 68), which supports `minLength` and `pattern`. Leave `open` as it is. Source: part B section D1, design decision item 6.

Write the rule once, so that Task 6 can apply the same test to a marker restored from a job record: either Task 6 validates the restored pair against `_DELIMITERS_SCHEMA`, or both use one small shared function. Do not write the three conditions twice.

Write the tests first, in `tests/swarm/test_schema.py` (the source leaves the file to the implementer): each of the three bad markers gives a schema failure whose path names `target.delimiters.close` (for the line break, test a marker ending in a line feed and one ending in a carriage return, F2); the default pair and a 2-character close marker are accepted. Add one test in `tests/swarm/test_preflight.py` that `run_preflight` raises `PreflightError` for a job with a 1-character close marker.

Acceptance criteria:
- `./artifacts/t3-fail.log` holds the run of the new tests before the change: the 1-character, zero-width-space and line-break markers are accepted today, so those tests fail; the empty-string case already passes (`minLength` 1), as do the default-pair and 2-character acceptance cases (F9), and the log says so.
- `./artifacts/t3-pass.log` holds the run of `uv run pytest tests/swarm/test_schema.py tests/swarm/test_schema_forward_compat.py tests/swarm/test_schema_injection_substring.py tests/swarm/test_preflight.py` after the change, with every test passing.
- A new run whose job declares one of the three bad close markers is refused in the first checks, before any model is called; the scaffold's default pair (`src/superclaude/cli/swarm/commands.py` lines 922 to 925) and every bundled lens still pass the schema.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/schema.py:244

AC ids (in source order):
T3.AC1: `./artifacts/t3-fail.log` holds the run of the new tests before the change: the 1-character, zero-width-space and line-break markers are accepted today, so those tests fail; the empty-string case already passes (`minLength` 1), as do the default-pair and 2-character acceptance cases (F9), and the log says so.
T3.AC2: `./artifacts/t3-pass.log` holds the run of `uv run pytest tests/swarm/test_schema.py tests/swarm/test_schema_forward_compat.py tests/swarm/test_schema_injection_substring.py tests/swarm/test_preflight.py` after the change, with every test passing.
T3.AC3: A new run whose job declares one of the three bad close markers is refused in the first checks, before any model is called; the scaffold's default pair (`src/superclaude/cli/swarm/commands.py` lines 922 to 925) and every bundled lens still pass the schema.
T3.AC4: Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/schema.py:244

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


Start sha: 5b416ead27b7c953cb32fd0a29c4defd0ba54c20
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/schema.py b/src/superclaude/cli/swarm/schema.py
index 0bd662200..afed600c8 100644
--- a/src/superclaude/cli/swarm/schema.py
+++ b/src/superclaude/cli/swarm/schema.py
@@ -247,7 +247,14 @@ _DELIMITERS_SCHEMA: dict[str, Any] = {
     "required": ["open", "close"],
     "properties": {
         "open": {"type": "string", "minLength": 1},
-        "close": {"type": "string", "minLength": 1},
+        # The run-path guard breaks a close marker by inserting a zero-width
+        # space inside it, so a marker under 2 characters, or one that holds
+        # that character or a line break, is refused.
+        "close": {
+            "type": "string",
+            "minLength": 2,
+            "not": {"pattern": "[\u200b\r\n]"},
+        },
     },
 }
 
diff --git a/tests/swarm/test_preflight.py b/tests/swarm/test_preflight.py
index 71ee5b0f9..9947d852b 100644
--- a/tests/swarm/test_preflight.py
+++ b/tests/swarm/test_preflight.py
@@ -342,6 +342,17 @@ def test_schema_missing_injection_substring_is_reported(
     assert any(f.rule == RULE_INJECTION_SUBSTRING for f in excinfo.value.failures)
 
 
+def test_one_char_close_marker_is_refused(lens_resolver_stub, target_loader) -> None:
+    spec = _minimal_valid_spec()
+    spec["target"]["delimiters"]["close"] = ">"
+    with pytest.raises(PreflightError) as excinfo:
+        run_preflight(spec, target_loader=target_loader)
+    assert any(
+        f.reason == "schema-invalid" and f.path == "target.delimiters.close"
+        for f in excinfo.value.failures
+    ), [(f.rule, f.reason, f.path) for f in excinfo.value.failures]
+
+
 def test_unknown_lens_raises_lens_unknown(target_loader) -> None:
     spec = _minimal_valid_spec()
     spec["lens"] = "no-such-lens"
diff --git a/tests/swarm/test_schema.py b/tests/swarm/test_schema.py
index 3b20c41ad..ed5b07403 100644
--- a/tests/swarm/test_schema.py
+++ b/tests/swarm/test_schema.py
@@ -315,6 +315,32 @@ def test_unknown_top_level_field_is_rejected() -> None:
     assert any(f.rule == RULE_SCHEMA for f in failures)
 
 
+# ---------------------------------------------------------------------------
+# target.delimiters.close: markers the run-path guard cannot break
+# ---------------------------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    "close",
+    ["", ">", "<<<END\u200bTARGET>>>", "<<<END TARGET>>>\n", "<<<END TARGET>>>\r"],
+    ids=["empty", "one-char", "zero-width-space", "line-feed", "carriage-return"],
+)
+def test_bad_close_marker_is_rejected(close: str) -> None:
+    spec = _minimal_valid_spec()
+    spec["target"]["delimiters"]["close"] = close
+    failures = [f for f in validate(spec) if f.rule == RULE_SCHEMA]
+    assert any(f.path == "target.delimiters.close" for f in failures), [
+        (f.rule, f.path) for f in validate(spec)
+    ]
+
+
+@pytest.mark.parametrize("close", ["<<<END TARGET>>>", ">>"])
+def test_good_close_marker_is_accepted(close: str) -> None:
+    spec = _minimal_valid_spec()
+    spec["target"]["delimiters"]["close"] = close
+    assert validate(spec) == []
+
+
 # ---------------------------------------------------------------------------
 # validate_or_raise / SchemaValidationError contract
 # ---------------------------------------------------------------------------

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t3-fail.log ---
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1765/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 55 items / 47 deselected / 8 selected

tests/swarm/test_schema.py::test_bad_close_marker_is_rejected[empty] PASSED [ 12%]
tests/swarm/test_schema.py::test_bad_close_marker_is_rejected[one-char] FAILED [ 25%]
tests/swarm/test_schema.py::test_bad_close_marker_is_rejected[zero-width-space] FAILED [ 37%]
tests/swarm/test_schema.py::test_bad_close_marker_is_rejected[line-feed] FAILED [ 50%]
tests/swarm/test_schema.py::test_bad_close_marker_is_rejected[carriage-return] FAILED [ 62%]
tests/swarm/test_schema.py::test_good_close_marker_is_accepted[<<<END TARGET>>>] PASSED [ 75%]
tests/swarm/test_schema.py::test_good_close_marker_is_accepted[>>] PASSED [ 87%]
tests/swarm/test_preflight.py::test_one_char_close_marker_is_refused FAILED [100%]

=================================== FAILURES ===================================
_________________ test_bad_close_marker_is_rejected[one-char] __________________
tests/swarm/test_schema.py:332: in test_bad_close_marker_is_rejected
    assert any(f.path == "target.delimiters.close" for f in failures), [
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_bad_close_marker_is_rejected.<locals>.<genexpr> at 0x77e0139de4d0>)
_____________ test_bad_close_marker_is_rejected[zero-width-space] ______________
tests/swarm/test_schema.py:332: in test_bad_close_marker_is_rejected
    assert any(f.path == "target.delimiters.close" for f in failures), [
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_bad_close_marker_is_rejected.<locals>.<genexpr> at 0x77e013a1c860>)
_________________ test_bad_close_marker_is_rejected[line-feed] _________________
tests/swarm/test_schema.py:332: in test_bad_close_marker_is_rejected
    assert any(f.path == "target.delimiters.close" for f in failures), [
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_bad_close_marker_is_rejected.<locals>.<genexpr> at 0x77e0139decf0>)
______________ test_bad_close_marker_is_rejected[carriage-return] ______________
tests/swarm/test_schema.py:332: in test_bad_close_marker_is_rejected
    assert any(f.path == "target.delimiters.close" for f in failures), [
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_bad_close_marker_is_rejected.<locals>.<genexpr> at 0x77e0139dfac0>)
____________________ test_one_char_close_marker_is_refused _____________________
tests/swarm/test_preflight.py:348: in test_one_char_close_marker_is_refused
    with pytest.raises(PreflightError) as excinfo:
E   Failed: DID NOT RAISE PreflightError
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/swarm/test_schema.py::test_bad_close_marker_is_rejected[one-char]
FAILED tests/swarm/test_schema.py::test_bad_close_marker_is_rejected[zero-width-space]
FAILED tests/swarm/test_schema.py::test_bad_close_marker_is_rejected[line-feed]
FAILED tests/swarm/test_schema.py::test_bad_close_marker_is_rejected[carriage-return]
FAILED tests/swarm/test_preflight.py::test_one_char_close_marker_is_refused
============ 5 failed, 3 passed, 47 deselected, 1 warning in 1.10s =============
NOTE (before the schema change): the 1-character, zero-width-space, line-feed and carriage-return close markers are accepted today, so those four schema tests and the run_preflight test fail. The empty-string case already passes (minLength 1), as do the default-pair and 2-character acceptance cases.
NOTE 2: in this run test_one_char_close_marker_is_refused failed with DID NOT RAISE. Its final assertion was afterwards changed to read the failure path field instead of the message; the test still fails before the schema change for the same reason (no error is raised).

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t3-pass.log ---
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 92 items

tests/swarm/test_schema.py ...............................               [ 33%]
tests/swarm/test_schema_forward_compat.py ............                   [ 46%]
tests/swarm/test_schema_injection_substring.py ......................... [ 73%]
                                                                         [ 73%]
tests/swarm/test_preflight.py ........................                   [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================== 92 passed, 1 warning in 1.01s =========================

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:05:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor for files this run changed. _DELIMITERS_SCHEMA has one use in src: src/superclaude/cli/swarm/schema.py line 290 (the "delimiters" property of the target schema), not edited. No other dependent outside the diff.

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
