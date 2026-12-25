60c14036f37424ddd2a0fca4621baed9b1518153
Review one task for spec compliance.

Task brief: ## Task 3: Add a test of the placeholder-first sequence across the guard and the read-before-overwrite check

Depends on: Task 2

Covers: REQ-1796003

(R2:M4) Partly covers, at script level; while the real run is not observed, the pull request body uses `Refs`, not `Fixes`.

In `tests/hooks/test_estimate_agent_guard.py`, add one test that replays what an estimator does when it writes a placeholder first, running the three source scripts with one fake `HOME` and one `session_id`: the guard `src/superclaude/hooks/scripts/estimate-agent-guard.sh`, the read-before-overwrite check `src/superclaude/hooks/scripts/freshness-pre-edit.sh` (state under `$HOME/.claude/state`, lines 8-12; an existing file with no recorded read is blocked, lines 77-88) and the read recorder `src/superclaude/hooks/scripts/freshness-post-read.sh`. Sequence: the first Write of `box.output` is allowed by the guard and by the check (the file does not exist), and the test then writes a one-line placeholder to the file; a second Write is allowed by the guard but blocked by the check with "You have not Read"; the Read of `box.output` is allowed by the guard, and the recorder is run with the same path and session; the second Write is now allowed by both, and the test writes the finished pieces (lines in the estimator grammar, with a `- Total:` line) to the file and asserts that `output.md` holds them. `tests/hooks/test_freshness_pre_edit_create_case.py` (lines 24-35) shows how the check is run with a fake `HOME`.

Acceptance criteria:
- The new test passes with `uv run pytest tests/hooks/test_estimate_agent_guard.py -q` and shows that a run whose estimator writes a stub first ends with estimate pieces in `output.md` when the source guard and the source read-before-overwrite scripts decide each call.
- With the Task 2 change reverted in a scratch copy of the guard (or by the red log of Task 1), the sequence stops at the Read step with `outside-allowlist`; this is stated in the test's comment, and no second copy of the script is committed.
- `make sync-dev` followed by `make verify-sync` reports no drift, and nothing under `.claude/` is staged.
- The real claim run on a machine is not run in this task; `./artifacts/t3-note.md` states that it needs a reinstall of the installed guard by the coordinator and has not been observed, and the completion report says so too (R2:M2). (R2:M3) The note also says that a later run counts only if `guard.log` shows `Read allow` for `output.md` followed by finished pieces, and how the coordinator is to make the estimator start with a placeholder.
T3.AC1 to T3.AC4 = the four acceptance bullets in order.
Global constraints: ## Constraints

- The guard may be widened by exactly one thing: the Read tool on the resolved output path of the active run pointer (`R_OUTPUT`). Any other new read, any change for Grep or Glob, and any change to what the guard lets the agent write is out of scope: stop and ask.
- The new exception is not added to the function `in_allowlist`, because `check_tree_for_secrets` uses that function to judge link targets of a Grep, and that would widen Grep.
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh` and `src/superclaude/hooks/scripts/freshness-post-read.sh` are not changed.
- The running guard is the installed copy under `~/.claude/hooks/`. It is never edited and `superclaude install` is never run. The fix is proven by tests that run the source scripts. A real claim on a machine changes only after that machine is reinstalled, so the source criterion about a real claim run that starts with a placeholder is shown here by a test of the same sequence against the source scripts, and the real claim run is left to the coordinator after a reinstall.
- Nothing under `.claude/` is staged. `make sync-dev` may refresh the local gitignored copies.
- Run only the named test files while building.
- (R2:M5) After adding test code, run `make lint` and `uv run ruff format --check` on the changed test files.
Start sha: 60c14036f37424ddd2a0fca4621baed9b1518153
Diff against the start snapshot: diff --git a/tests/hooks/test_estimate_agent_guard.py b/tests/hooks/test_estimate_agent_guard.py
index a4fd1e5a9..2fbedc697 100644
--- a/tests/hooks/test_estimate_agent_guard.py
+++ b/tests/hooks/test_estimate_agent_guard.py
@@ -297,6 +297,70 @@ def test_read_of_the_run_output_opens_nothing_else(box):
     )
 
 
+READ_OUTPUT_EXCEPTION = """\
+if [ "$TOOL" = "Read" ] && [ "$RESOLVED" = "$R_OUTPUT" ]; then
+    allow
+fi
+"""
+
+
+def test_a_placeholder_written_first_can_be_replaced_by_the_finished_pieces(
+    box, tmp_path
+):
+    # issue 1796, replayed against the three source scripts with one fake HOME and one
+    # session: the guard, the read-before-overwrite check and the read recorder. Without
+    # the guard's Read exception for output.md the sequence stops at the Read step with
+    # `outside-allowlist` (shown at the end with a scratch copy of the guard, never
+    # committed), and the placeholder can never be replaced.
+    scripts = HOOK.parent
+    home = box.base / "home"
+    env = {**os.environ, "HOME": str(home)}
+
+    def hook(script, tool):
+        payload = {
+            "session_id": "estimate-1796",
+            "tool_name": tool,
+            "tool_input": {"file_path": str(box.output)},
+            "cwd": str(box.repo),
+        }
+        return subprocess.run(
+            [BASH, str(script)],
+            input=json.dumps(payload).encode(),
+            capture_output=True,
+            env=env,
+            timeout=10,
+        )
+
+    check = scripts / "freshness-pre-edit.sh"
+    # 1. first Write: the file does not exist, so both hooks allow it
+    _allowed(hook(HOOK, "Write"))
+    assert hook(check, "Write").returncode == 0
+    box.output.write_text("placeholder\n")
+    # 2. second Write: the guard allows it, the check refuses an unread existing file
+    _allowed(hook(HOOK, "Write"))
+    blocked = hook(check, "Write")
+    assert blocked.returncode == 2
+    assert b"You have not Read" in blocked.stderr
+    # 3. the Read of output.md is allowed by the guard and recorded
+    _allowed(hook(HOOK, "Read"))
+    assert hook(scripts / "freshness-post-read.sh", "Read").returncode == 0
+    # 4. the second Write now passes both, and the finished pieces replace the stub
+    _allowed(hook(HOOK, "Write"))
+    assert hook(check, "Write").returncode == 0
+    pieces = (
+        "- p1 | code | 1.5 hours | src/mod.py | Change the module\n- Total: 1.5 hours\n"
+    )
+    box.output.write_text(pieces)
+    assert box.output.read_text() == pieces
+
+    # the same Read against the guard without the exception is refused
+    source = HOOK.read_text()
+    assert source.count(READ_OUTPUT_EXCEPTION) == 1
+    scratch = tmp_path / "guard-without-the-exception.sh"
+    scratch.write_text(source.replace(READ_OUTPUT_EXCEPTION, ""))
+    _refused(hook(scratch, "Read"), "outside-allowlist")
+
+
 @pytest.mark.parametrize("tool", ["Bash", "Edit", "WebFetch", "mcp__x__y"])
 def test_other_tools_are_allowed(box, tool):
     _allowed(box.run_hook(tool, {"file_path": "/etc/passwd", "command": "ls"}))
New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/artifacts/t3-green.log (line-numbered):
     1	$ uv run pytest tests/hooks/test_estimate_agent_guard.py -q
     2	    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
     3	
     4	-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
     5	189 passed, 1 warning in 36.26s
     6	$ scripts/ruff.sh format --check tests/hooks/test_estimate_agent_guard.py
     7	1 file already formatted
     8	rc=0
     9	$ scripts/ruff.sh check tests/hooks/test_estimate_agent_guard.py
    10	All checks passed!
    11	rc=0
New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/artifacts/t3-sync.log (line-numbered):
     1	$ make sync-dev   (ran before this log; it copied the source files to the local development copies)
     2	$ make verify-sync
     3	=== Hooks Cross-Consistency ===
     4	  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
     5	
     6	✅ All components in sync.
     7	rc=0
     8	$ git diff --cached --name-only, paths not under .dev/tasks (expected: none)
     9	end of list
New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/artifacts/t3-note.md (line-numbered):
     1	# Task 3 note: the real claim run has not been observed
     2	
     3	## In plain words
     4	
     5	Background: issue 1796 asks, as its third acceptance criterion, that a real claim run whose estimator starts with a placeholder ends with estimate pieces. This work proves that sequence only with a test against the source scripts.
     6	What each answer does: No answer needed.
     7	Risks: until the installed guard on a machine is replaced, a real claim on that machine behaves as before the fix.
     8	
     9	## What was shown here
    10	
    11	- `tests/hooks/test_estimate_agent_guard.py::test_a_placeholder_written_first_can_be_replaced_by_the_finished_pieces` replays the sequence against the three source scripts (the guard, the read-before-overwrite check and the read recorder): placeholder written, second Write blocked, Read allowed and recorded, second Write allowed, finished pieces in `output.md`.
    12	- The same test shows that without the guard's Read exception the sequence stops at the Read step with `outside-allowlist`.
    13	
    14	## What was not done
    15	
    16	- The real claim run on a machine was not run in this task and has not been observed.
    17	- It needs a reinstall of the installed guard (the copy under the user's home folder), which only the coordinator may do. This work never edits the installed copy and never runs the installer.
    18	
    19	## What a later real run must show to count
    20	
    21	- `guard.log` in the run folder holds a line `Read allow` for the run's `output.md`, followed in the folder by an `output.md` with finished pieces (piece lines and one `- Total:` line).
    22	- A run in which the estimator writes `output.md` once, complete, never reads the file, so it does not exercise the fix and does not count as this proof.
    23	
    24	## How the coordinator makes the estimator start with a placeholder
    25	
    26	- After the script that prepares the run folder has finished and before the estimator is started, the coordinator writes a one-line placeholder into the run's `output.md` by hand.
    27	- The estimator's first Write is then a replacement of an existing file: the read-before-overwrite check refuses it until the estimator has read the file, and the guard must allow that read.
    28	- Asking the estimator to write a placeholder itself does not work once Task 4 is merged, because its instructions then forbid a placeholder.
Codegraph context
index_state: fresh
checked_at: 2026-12-25T14:20:36Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1796
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1796
call codegraph only when index_state: fresh, never to widen scope
Q2b: the diff adds one constant and one test function and changes no existing symbol; no dependents outside the diff. The guard script src/superclaude/hooks/scripts/estimate-agent-guard.sh was changed by Task 2 and is not changed by this task.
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
