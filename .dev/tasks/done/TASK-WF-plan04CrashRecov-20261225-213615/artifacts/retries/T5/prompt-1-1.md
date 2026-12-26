170c969aabaa288ac4783fc4d837144cfdaf071c
Review one task for spec compliance.

Task brief: 
## Task 5: Make the session log parser survive odd lines

Depends on: Task 4

Add to `tests/unit/test_crash_recovery_bootstrap.py` (the parser is run with the Python of the test run, on a log file under `tmp_path`):

- `test_parser_returns_no_turns_for_zero_or_less`: for a log with two good messages, `--turns 0` and `--turns -3` both give exit 0, `"turns": []` and `returned_turns` 0, while `turn_count` is 2.
- `test_parser_skips_lines_that_are_not_messages`: a log, written as bytes, with the lines `null`, `5`, `[]`, `{"type":"user","message":null}`, `{"type":"user","message":{"content":[{"type":"text","text":5}]}}` (F7), one good user message, and a last line that is cut inside a multi-byte character. Exit 0 and `turns` holds exactly the good message. Without the line 66 change below, the `text` of 5 still raises a Python error (F7).

Save the failing run on the unchanged parser to `./artifacts/t5-failing-run.log`. Then, in `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py`, function `main`:

- Line 32: open the log as UTF-8 with replacement for bad bytes.
- Line 38: keep an event only when the parsed line is an object.
- Line 52: a `message` that is not an object counts as an empty one.
- Line 66: keep a text part only when its `text` is a string.
- Line 95: return no turns when `--turns` is zero or less.

No exit code is added: a missing log keeps its JSON error and exit 2 (lines 27-29). The keys of the output do not change.

Acceptance criteria:
- `./artifacts/t5-failing-run.log` shows both tests failing on the unchanged parser: every turn returned for `--turns 0`, and a Python error for the odd lines.
- Both tests pass after the change, and `parse_session_log.py <log> --turns 0` prints `"turns": []`.
- A run without `--turns` on the two-message log still returns both messages. Output saved to `./artifacts/t5-test.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py:20

AC ids: the bullets under 'Acceptance criteria:' are T5.AC1, T5.AC2, ... in order.
Package root (so ./artifacts/ paths resolve): /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan04CrashRecov-20261225-213615

Global constraints: 
## Constraints

- Change only these files: `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`, `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py`, `src/superclaude/skills/sc-crash-recovery/SKILL.md`, `src/superclaude/skills/sc-crash-recovery/refs/investigators.md` and `tests/unit/test_crash_recovery_bootstrap.py`. No file is added to or removed from the skill (`tests/unit/test_cli_install.py` lists its files by name).
- Line numbers in this plan are those of the files before this plan's changes. The Source gives older numbers for `bootstrap_scan.sh` (from before sub-issue 1 was merged); the current ones are in `./artifacts/codegraph-grounding.md`.
- The JSON the scan prints keeps every key, the order of the keys and the type of every value (top level: `project`, `path`, `since_hours`, `session_log_dir`, `session_log_dir_exists`, `recent_sessions`, `has_dev`, `has_docs`, `has_memory`, `memory_count`, `git`, `sprints`, `tasks`, `recent_roadmap_states`, `recent_manifests`, `recent_execution_logs`, `recent_exit_codes`, `most_recent_mtimes`). White space inside the JSON may change. The reported `path` stays the value of `pwd` as today.
- The work of sub-issue 1 stays: the `--since` check (lines 12-25) runs before every use of the value, and every test already in `tests/unit/test_crash_recovery_bootstrap.py` keeps passing. Only the two pinned folder-name expectations (lines 196 and 248) and the expected tool list (lines 173-188) are changed, as the Source asks; no other existing test is removed or weakened.
- Every test runs the scripts with a temporary home folder under pytest's `tmp_path` and made-up data, through the existing helpers `_scan_env`, `_run_scan` and `_project` (the shared short environment of sub-issue 1). No test and no hand check runs the scan or the parser against the real home folder or real session logs.
- Nothing is installed on this machine: no `superclaude install`. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- The scan stays read-only: no temporary file, no write. It never passes `safe.directory` to git. Every `python3` call in the scan uses `-I`.
- The scan already needs GNU `find` and `date`; GNU `sort -z` and `sed -z` may be used. macOS support is out of scope.
- Out of scope, as in the Source: other git settings that can run programs (such as a clean filter), how Claude Code names the folder of a very long path or of a path with accented letters, and the two documents outside the skill that cite line numbers of the scan.
- Lines pinned by other tests are not edited: in `SKILL.md` the line that starts "- **No artifacts found anywhere**" (line 128) and the line that starts "The synthesis output should " (line 120); in `refs/investigators.md` the six git lines 111-116. The description line of `SKILL.md` (line 3) is not edited either.
- A test that needs a folder or file the current user cannot read is skipped when the tests run as root (root can read everything).
- While building, run only `tests/unit/test_crash_recovery_bootstrap.py` (named tests, then the whole file), plus the two skill test files named in Task 6. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

Start sha: 170c969aabaa288ac4783fc4d837144cfdaf071c
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py b/src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py
index d0361f367..26baba0c9 100755
--- a/src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py
+++ b/src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py
@@ -29,15 +29,19 @@ def main() -> int:
         return 2
 
     events = []
-    with args.path.open() as f:
+    # A log cut in the middle of a character still opens: bad bytes are replaced.
+    with args.path.open(encoding="utf-8", errors="replace") as f:
         for line in f:
             line = line.strip()
             if not line:
                 continue
             try:
-                events.append(json.loads(line))
+                event = json.loads(line)
             except json.JSONDecodeError:
                 continue
+            # A line that is valid JSON but not an object (null, 5, []) is not an event.
+            if isinstance(event, dict):
+                events.append(event)
 
     # Keep only real user/assistant message events. Drop file-history-snapshot,
     # meta-tagged caveats, sidechains, and tool-result echoes.
@@ -49,7 +53,9 @@ def main() -> int:
             continue
         if ev.get("type") == "file-history-snapshot":
             continue
-        msg = ev.get("message", {})
+        msg = ev.get("message")
+        if not isinstance(msg, dict):
+            msg = {}
         role = msg.get("role") or ev.get("type")
         if role not in ("user", "assistant"):
             continue
@@ -63,7 +69,8 @@ def main() -> int:
                     continue
                 btype = block.get("type")
                 if btype == "text":
-                    text_parts.append(block.get("text", ""))
+                    if isinstance(block.get("text"), str):
+                        text_parts.append(block["text"])
                 elif btype == "tool_use":
                     tool_calls.append(
                         {
@@ -92,7 +99,8 @@ def main() -> int:
             }
         )
 
-    last = turns[-args.turns :]
+    # turns[-0:] would be every turn, so zero or less is handled apart.
+    last = turns[-args.turns :] if args.turns > 0 else []
     out = {
         "session_file": str(args.path),
         "total_events": len(events),
diff --git a/tests/unit/test_crash_recovery_bootstrap.py b/tests/unit/test_crash_recovery_bootstrap.py
index 9c29e7e50..1a996f54d 100644
--- a/tests/unit/test_crash_recovery_bootstrap.py
+++ b/tests/unit/test_crash_recovery_bootstrap.py
@@ -691,3 +691,59 @@ def test_scan_loads_no_code_from_the_project(tmp_path):
     assert result.returncode == 0, result.stderr
     json.loads(result.stdout)
     assert list(tmp_path.rglob("MARK")) == []
+
+
+PARSER = BOOTSTRAP_SCAN.with_name("parse_session_log.py")
+
+
+def _run_parser(log, *args):
+    return subprocess.run(
+        [sys.executable, "-I", str(PARSER), str(log), *args],
+        capture_output=True,
+        text=True,
+        timeout=30,
+    )
+
+
+def _message(role, text):
+    return json.dumps({"type": role, "message": {"role": role, "content": text}})
+
+
+def test_parser_returns_no_turns_for_zero_or_less(tmp_path):
+    log = tmp_path / "session.jsonl"
+    log.write_text(
+        _message("user", "one") + "\n" + _message("assistant", "two") + "\n",
+        encoding="utf-8",
+    )
+    for turns in ("0", "-3"):
+        result = _run_parser(log, "--turns", turns)
+        assert result.returncode == 0, result.stderr
+        out = json.loads(result.stdout)
+        assert out["turns"] == []
+        assert out["returned_turns"] == 0
+        assert out["turn_count"] == 2
+    # Without --turns both messages still come back.
+    out = json.loads(_run_parser(log).stdout)
+    assert [turn["text"] for turn in out["turns"]] == ["one", "two"]
+
+
+def test_parser_skips_lines_that_are_not_messages(tmp_path):
+    log = tmp_path / "session.jsonl"
+    log.write_bytes(
+        b"\n".join(
+            [
+                b"null",
+                b"5",
+                b"[]",
+                b'{"type":"user","message":null}',
+                b'{"type":"user","message":{"content":[{"type":"text","text":5}]}}',
+                _message("user", "good").encode(),
+                # The last line is cut inside a two-byte character.
+                b'{"type":"user","message":{"content":"caf\xc3',
+            ]
+        )
+    )
+    result = _run_parser(log)
+    assert result.returncode == 0, result.stderr
+    out = json.loads(result.stdout)
+    assert [turn["text"] for turn in out["turns"]] == ["good"]

--- new untracked file .dev/tasks/to-do/TASK-WF-plan04CrashRecov-20261225-213615/artifacts/t5-failing-run.log (full contents) ---
FF                                                                       [100%]
=================================== FAILURES ===================================
________________ test_parser_returns_no_turns_for_zero_or_less _________________
tests/unit/test_crash_recovery_bootstrap.py:722: in test_parser_returns_no_turns_for_zero_or_less
    assert out["turns"] == []
E   AssertionError: assert [{'role': 'us...l_calls': []}] == []
E     
E     Left contains 2 more items, first extra item: {'role': 'user', 'ts': '', 'text': 'one', 'tool_calls': []}
E     Use -v to get more diff
________________ test_parser_skips_lines_that_are_not_messages _________________
tests/unit/test_crash_recovery_bootstrap.py:747: in test_parser_skips_lines_that_are_not_messages
    assert result.returncode == 0, result.stderr
E   AssertionError: Traceback (most recent call last):
E       File "/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py", line 128, in <module>
E         sys.exit(main())
E                  ^^^^^^
E       File "/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py", line 33, in main
E         for line in f:
E       File "<frozen codecs>", line 322, in decode
E     UnicodeDecodeError: 'utf-8' codec can't decode byte 0xc3 in position 0: unexpected end of data
E     
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1779/.venv/bin/python', '-I', '/home/coder/w...e 322, in decode\nUnicodeDecodeError: \'utf-8\' codec can\'t decode byte 0xc3 in position 0: unexpected end of data\n').returncode
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_parser_returns_no_turns_for_zero_or_less
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_parser_skips_lines_that_are_not_messages
2 failed, 49 deselected, 1 warning in 0.58s

--- new untracked file .dev/tasks/to-do/TASK-WF-plan04CrashRecov-20261225-213615/artifacts/t5-test.log (full contents) ---
...................................................                      [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
51 passed, 1 warning in 12.46s
=== parser tests, verbose ===
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1779/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1779
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 51 items / 49 deselected / 2 selected
tests/unit/test_crash_recovery_bootstrap.py::test_parser_returns_no_turns_for_zero_or_less PASSED [ 50%]
tests/unit/test_crash_recovery_bootstrap.py::test_parser_skips_lines_that_are_not_messages PASSED [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================= 2 passed, 49 deselected, 1 warning in 0.52s ==================
=== --turns 0 by hand ===
{
  "session_file": "session.jsonl",
  "total_events": 2,
  "turn_count": 2,
  "returned_turns": 0,
  "turns": []
}

--- context from the parent (not part of the diff) ---
Codegraph run state: index_state=fresh access=mcp checked_at=2026-12-25T21:43:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1779.
Q2b dependents: the diff changes `main` of parse_session_log.py, a script run as a program. Grep for `parse_session_log` finds, besides the test file: src/superclaude/skills/sc-crash-recovery/refs/investigators.md (the prompt that tells an agent to run it; text changed in Task 6) and tests/unit/test_cli_install.py (lists the file by name only). No Python file imports it.
The line `import sys` of the test file was added a moment before this task's start snapshot was taken, so it is already in the start tree and not in the diff; it is used only by the parser tests of this task.
./artifacts/t5-failing-run.log is the run of the two parser tests on the unchanged parser. ./artifacts/t5-test.log holds, after the change: the whole test file, then after "=== parser tests, verbose ===" the two parser tests, then after "=== --turns 0 by hand ===" the output of the parser with `--turns 0` on a two-message log in a temporary folder.
Line numbers you cite must be line numbers of the files on disk (read them in the checkout), not line numbers of this prompt.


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
