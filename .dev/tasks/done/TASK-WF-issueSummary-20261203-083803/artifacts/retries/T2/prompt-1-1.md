c63dd4f69ea5714093ff49f6fe81eeeded173bbf
Review one task for spec compliance.

Task brief: Task T2 (Task 2): Make `outstanding_bash` match the sleep command at a command boundary instead of by substring

In `tests/paid/timing.py`, `outstanding_bash(path, needle)` (about line 205) returns the first Bash tool use whose command satisfies `needle in c` and has no tool result. Change the match so the needle must start the command or follow `&&` or `;` (blank space allowed) and must end at the end of the command, at blank space, or at `&&` or `;`. So `echo sleep 240` and `sleep 2400` do not match `sleep 240`, while `sleep 240 && echo done` and `cd x && sleep 240` do (the coordinator is a model told to run the command and may add a suffix or a prefix). Keep the signature, so the caller in `tests/paid/test_terminal_asks_real.py` (C5, about line 371) needs no change.

Extend `test_an_outstanding_bash_call_needs_its_tool_use_and_no_result` in `tests/paid/test_harness.py` (about line 380): no match for `echo sleep 240` and for `sleep 2400`; matches for `sleep 240` with surrounding blank space, `sleep 240 && echo done` and `cd x && sleep 240`; the existing tool-use, tool-result and typed-prompt cases keep their results.

Acceptance criteria:
T2.AC1: `uv run pytest tests/paid/test_harness.py -v` passes, including the new no-match asserts for `echo sleep 240` and `sleep 2400`, which fail on the old code, and the new match asserts for the suffix and prefix forms.
T2.AC2: `outstanding_bash` has exactly two callers, `tests/paid/test_terminal_asks_real.py` and `tests/paid/test_harness.py`, and both still import and call it with the same arguments.
Global constraints: ## Constraints

- Start from origin/integration (PR 1117 is merged, commit 806810a3a); this worktree already has it.
- The owner lifted the budget cap for this issue's paid runs, and live model runs that are part of this plan are approved. Any flip of a setting still needs its own card.
- Work only on the four findings, the `[ASK-RELAY]` line, the cap overrides the lifted budget needs and the paid rerun. The four findings are fixed and unit-tested without paid spend before any paid run.
- Decision on how the `[ASK-RELAY]` line is produced (the source says it must be taken before any paid rerun): the owner's approval of this plan, given by running its implement command, is that decision. It is option a (keep the model coordinator and harden its brief) plus option c (a missing line fails with the coordinator's reply attached). Having the harness print the line itself (option b) changes what case C1 proves and is not used without the owner's approval in chat. The relay body needs no change: its first line already is the `[ASK-RELAY]` line (`tests/asks/test_asks.py:288`).
- Paid cases C0 to C6 run under the suite's existing rules: `--paid-run` and `IRONCLAUDE_PAID_RUN=1`, no Opus model id, a skipped case is never a pass.
- Python is run with `uv run` only.
Start sha: c63dd4f69ea5714093ff49f6fe81eeeded173bbf
Diff against the start snapshot: diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 312309427..d6eee5b77 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -409,3 +409,15 @@ def test_an_outstanding_bash_call_needs_its_tool_use_and_no_result(tmp_path):
     assert (
         timing.outstanding_bash(typed_only, "sleep 240") is None
     )  # a prompt is not a tool use
+    # the needle must be the command (or one command of a `&&` / `;` chain), not a substring
+    for command in ("echo sleep 240", "sleep 2400", "printf 'sleep 240'"):
+        other = write_transcript(tmp_path / "d.jsonl", [tool_use("t1", command)])
+        assert timing.outstanding_bash(other, "sleep 240") is None, command
+    for command in (
+        "  sleep 240  ",
+        "sleep 240 && echo done",
+        "cd x && sleep 240",
+        "echo go; sleep 240; echo done",
+    ):
+        other = write_transcript(tmp_path / "e.jsonl", [tool_use("t1", command)])
+        assert timing.outstanding_bash(other, "sleep 240") == "t1", command
diff --git a/tests/paid/timing.py b/tests/paid/timing.py
index 49de2950e..9a4943ec6 100644
--- a/tests/paid/timing.py
+++ b/tests/paid/timing.py
@@ -202,8 +202,19 @@ def mailbox_arrival(path: Path, ask_id: str) -> datetime | None:
     return None
 
 
+def _runs_command(command: str, needle: str) -> bool:
+    """True when ``needle`` is the command itself or one command of a ``&&`` / ``;`` chain.
+
+    It must start the command or follow ``&&`` or ``;`` (blank space allowed) and end at the end of
+    the command, at blank space, or at ``&&`` or ``;``. So ``sleep 240 && echo done`` and
+    ``cd x && sleep 240`` match ``sleep 240``, while ``echo sleep 240`` and ``sleep 2400`` do not
+    (issue 1118, finding 2)."""
+    pattern = rf"(?:^|&&|;)\s*{re.escape(needle)}(?=\s|&&|;|$)"
+    return re.search(pattern, command.strip()) is not None
+
+
 def outstanding_bash(path: Path, needle: str) -> str | None:
-    """Id of the first Bash tool use whose command holds ``needle`` and has no tool result yet."""
+    """Id of the first Bash tool use that runs ``needle`` (``_runs_command``) and has no result yet."""
     done: set[str] = set()
     calls: list[tuple[str, str]] = []
     for rec in records(path):
@@ -220,4 +231,6 @@ def outstanding_bash(path: Path, needle: str) -> str | None:
                 command = (block.get("input") or {}).get("command")
                 if isinstance(command, str) and isinstance(block.get("id"), str):
                     calls.append((block["id"], command))
-    return next((i for i, c in calls if needle in c and i not in done), None)
+    return next(
+        (i for i, c in calls if _runs_command(c, needle) and i not in done), None
+    )

Codegraph context
index_state: fresh
checked_at: 2026-12-03T08:53:38Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1118
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1118
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor, `\boutstanding_bash\b` over the repo): the call in tests/paid/test_terminal_asks_real.py:372 (C5, outside the diff, unchanged, same arguments) and the function's own definition in tests/paid/timing.py; no other file names it.

Task-owned evidence file that the AC name (package folder /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-083803, cite as ./artifacts/<file>:<line>): ./artifacts/t2-harness.log (pytest of tests/paid/test_harness.py). Read it yourself; it is task output, not a verdict.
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
