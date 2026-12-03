cf6a7800f7796e3f2148d70c317a5954b0eb8277
Review one task for spec compliance.

Task brief: Task T5 (Task 5). Section of the plan:

## Task 5: Harden the coordinator brief so its reply starts with the relay line

In `tests/paid/harness.py`, `COORDINATOR_BRIEF` (about lines 66-79) asks the model coordinator to start its reply with the body's first line, which begins `[ASK-RELAY] ask1:`. C1 failed because the message reached the mailbox but the model did not print that line, although the brief already says the reply must start with it (lines 71-72). Rewrite the brief's relay rule as an explicit procedure: the check output is read, the first line of the body of a message whose subject is Ask relay is copied exactly as the first characters of the very next reply text before any other text or tool call, and the rest of the body follows. Keep the loop, the 600000 ms Bash timeout, the `--ack` rule and the `[PUSH-SEEN]` rule for other messages. This is option a of the decision in the Constraints; the harness itself never prints the line, and the relay body is not changed (its first line already is the `[ASK-RELAY]` line).

Add a test in `tests/paid/test_harness.py` that pins the brief's required parts as literal substrings (the `[ASK-RELAY] ask1:` first-line rule, the reply-text-first rule, the `--ack` rule and the `[PUSH-SEEN]` rule), so a later edit cannot drop them without a failing test.

Acceptance criteria:
T5.AC1: `uv run pytest tests/paid/test_harness.py -v` passes with the new brief test.
T5.AC2: The brief still names no model id and no absolute path, and `Suite` still passes it unchanged to the coordinator launch.
Global constraints: ## Constraints

- Start from origin/integration (PR 1117 is merged, commit 806810a3a); this worktree already has it.
- The owner lifted the budget cap for this issue's paid runs, and live model runs that are part of this plan are approved. Any flip of a setting still needs its own card.
- Work only on the four findings, the `[ASK-RELAY]` line, the cap overrides the lifted budget needs and the paid rerun. The four findings are fixed and unit-tested without paid spend before any paid run.
- Decision on how the `[ASK-RELAY]` line is produced (the source says it must be taken before any paid rerun): the owner's approval of this plan, given by running its implement command, is that decision. It is option a (keep the model coordinator and harden its brief) plus option c (a missing line fails with the coordinator's reply attached). Having the harness print the line itself (option b) changes what case C1 proves and is not used without the owner's approval in chat. The relay body needs no change: its first line already is the `[ASK-RELAY]` line (`tests/asks/test_asks.py:288`).
- Paid cases C0 to C6 run under the suite's existing rules: `--paid-run` and `IRONCLAUDE_PAID_RUN=1`, no Opus model id, a skipped case is never a pass.
- Python is run with `uv run` only.
Start sha: cf6a7800f7796e3f2148d70c317a5954b0eb8277
Diff against the start snapshot: diff --git a/tests/paid/harness.py b/tests/paid/harness.py
index fe32ec5ff..c0e157b00 100644
--- a/tests/paid/harness.py
+++ b/tests/paid/harness.py
@@ -67,19 +67,23 @@ EXPECTED_USD = {
     "C6": 2.0,
 }
 
+# The relay rule is an explicit procedure (issue 1118, option a of the `[ASK-RELAY]` decision): the
+# model coordinator read the message in C1 but did not print the line, so the order of the steps
+# is spelled out. The harness itself never prints the line, and the relay body is not changed.
 COORDINATOR_BRIEF = (
-    "You are the coordinator of an Orca Run. Loop forever: run the Bash command "
+    "You are the coordinator of an Orca Run. Loop forever. Step 1: run the Bash command "
     "`orca-ide orchestration check --wait --timeout-ms 500000 --json` (give the Bash tool a "
     "timeout of 600000 ms, the most it allows, so the wait ends before the tool gives up and "
-    "the number of model calls stays low); for every message whose "
-    "subject is Ask relay, your very next reply text (not a tool call) MUST start with the "
-    "body's first line copied exactly, which begins `[ASK-RELAY] ask1:`, followed by the rest "
-    "of the body character for character; the person reads only your reply text and never the "
-    "tool output, so a summary, a paraphrase or a reply without that exact first line is a "
-    "failure; only after writing it acknowledge it with --ack and its delivery id; "
-    "for every other message print one line `[PUSH-SEEN] <type> <subject> <first line of the "
-    "body>` and acknowledge it too; then run the check again. Never stop and never answer a "
-    "question yourself."
+    "the number of model calls stays low). Step 2: read its output. For every message whose "
+    "subject is Ask relay, do exactly this, in this order: first write your reply text, with no "
+    "other text and no tool call before it: the body's first line copied exactly, which begins "
+    "`[ASK-RELAY] ask1:`, as the very first characters of that reply, followed by the rest of "
+    "the body character for character; the person reads only your reply text and never the "
+    "tool output, so a summary, a paraphrase, a reply that starts with anything else or a reply "
+    "without that exact first line is a failure. Step 3: only after that reply text is written, "
+    "acknowledge the message with --ack and its delivery id. For every other message print one "
+    "line `[PUSH-SEEN] <type> <subject> <first line of the body>` and acknowledge it too. "
+    "Step 4: run the check again. Never stop and never answer a question yourself."
 )
 
 
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 3e57d98eb..8b591bc44 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -2,8 +2,10 @@
 
 from __future__ import annotations
 
+import inspect
 import json
 import os
+import re
 import subprocess
 from datetime import datetime, timedelta, timezone
 from pathlib import Path
@@ -604,3 +606,26 @@ def test_the_busy_prompt_carries_the_sleep_and_the_bash_timeout():
     prompt = timing.busy_prompt()
     assert SLEEP in prompt and "600000 ms" in prompt
     assert timing.BUSY_TIMEOUT_MS == 600000  # the most the Bash tool allows
+
+
+def test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on():
+    """Issue 1118 (option a): a later edit cannot drop a part of the relay rule unseen."""
+    brief = harness.COORDINATOR_BRIEF
+    for part in (
+        "`[ASK-RELAY] ask1:`",  # the first-line rule
+        "as the very first characters of that reply",  # the reply-text-first rule
+        "with no other text and no tool call before it",
+        "--ack",  # acknowledged only after the reply text
+        "only after that reply text is written",
+        "`[PUSH-SEEN] <type> <subject> <first line of the body>`",  # every other message
+        "`orca-ide orchestration check --wait --timeout-ms 500000 --json`",  # the loop
+        "timeout of 600000 ms",
+    ):
+        assert part in brief, part
+    # the brief names no model id and no absolute path, and the reply rule comes before the ack
+    for model in ("sonnet", "haiku", "opus", "claude-"):
+        assert model not in brief.lower(), model
+    assert not re.search(r"(?:^|[\s`])/[A-Za-z]", brief)
+    assert brief.index("very first characters") < brief.index("--ack")
+    # the suite launches the coordinator with this constant, unchanged
+    assert inspect.getsource(harness.Suite).count("COORDINATOR_BRIEF") == 1

Codegraph context
index_state: fresh
checked_at: 2026-12-03T08:53:38Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1118
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1118
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor, `\bCOORDINATOR_BRIEF\b` over the repo): the constant is used once, in tests/paid/harness.py (the diff's file) where the suite launches the coordinator (`self._claude("coordinator", COORDINATOR_MODEL, COORDINATOR_BRIEF, ...)`); no other file names it.

Task-owned evidence file that the AC name (package folder /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-083803, cite as ./artifacts/<file>:<line>): ./artifacts/t5-harness.log (pytest of tests/paid/test_harness.py). Read it yourself; it is task output, not a verdict.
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
