6286b99199000984423e2f249a91e98c07ae1f74
Review one task for spec compliance.

Task brief: ## Task 5: Rewrite COORDINATOR_BRIEF and the harness docstrings

Source section 3.3 (U1-R4) and 3.2 docstring pins (U1-R9). In `tests/paid/harness.py` rewrite `COORDINATOR_BRIEF` as four parts in order: the loop (`orca-ide orchestration check --wait --timeout-ms 500000 --json` with a Bash timeout of 600000 ms, then check again), the ack sentence ("After handling every message of a delivery, acknowledge that delivery with `--ack <deliveryId>`, whatever its subject or type."), never stop and never answer a question yourself, and nothing about printing, copying a line or `[PUSH-SEEN]`. Replace the comment above the constant ("The harness itself never prints the line") with one that names issue 1142 and says the harness prints the received body, and reword the module docstring lines about `[ASK-RELAY]` lines. Replace the test `test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on` in `tests/paid/test_harness.py`.

Acceptance criteria:
T5.AC1: The new brief test pins the loop command text, `timeout of 600000 ms`, `--ack` and "every message of a delivery", and asserts the brief contains neither `[PUSH-SEEN]` nor "copied exactly" nor "very first characters".
T5.AC2: The existing checks stay: no model id, no absolute path, and `Suite` uses the constant exactly once.
T5.AC3: `uv run pytest tests/paid -q` passes.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: 6286b99199000984423e2f249a91e98c07ae1f74
Diff against the start snapshot: 
diff --git a/tests/paid/harness.py b/tests/paid/harness.py
index 8ed055a23..9dd4b5496 100644
--- a/tests/paid/harness.py
+++ b/tests/paid/harness.py
@@ -9,8 +9,9 @@ Shape of a run:
 
 * one scratch Orca worktree, created without an agent so the overlay (``overlay.py``) is copied in
   before any session starts, then one throwaway Orca Run bound to the coordinator terminal;
-* one coordinator Claude session (Sonnet) whose brief prints every ``Ask relay`` message it
-  receives as ``[ASK-RELAY] ...`` lines, workers (Haiku, Sonnet for the selection case);
+* one coordinator Claude session (Sonnet) whose brief only loops on ``orchestration check`` and
+  acknowledges each delivery (the harness prints the received ``[ASK-RELAY]`` body itself, from
+  the coordinator's transcript, issue 1142), workers (Haiku, Sonnet for the selection case);
 * every session runs with ``HOME`` set to an isolated folder whose ``.claude`` holds the edited
   worker contract, so the sweep (which reads ``$HOME/.claude/projects``) and the sessions agree;
   the XDG folders keep their real values so Orca and ``uv`` still find their state;
@@ -67,23 +68,18 @@ EXPECTED_USD = {
     "C6": 2.0,
 }
 
-# The relay rule is an explicit procedure (issue 1118, option a of the `[ASK-RELAY]` decision): the
-# model coordinator read the message in C1 but did not print the line, so the order of the steps
-# is spelled out. The harness itself never prints the line, and the relay body is not changed.
+# The coordinator only loops on `orchestration check` and acknowledges each delivery (issue 1142).
+# It is never asked to print or copy the relay line: the harness reads the relay message the
+# coordinator received from its transcript and prints the received body itself, so the suite
+# tests that the message was delivered, not that a model repeats it.
 COORDINATOR_BRIEF = (
     "You are the coordinator of an Orca Run. Loop forever. Step 1: run the Bash command "
     "`orca-ide orchestration check --wait --timeout-ms 500000 --json` (give the Bash tool a "
     "timeout of 600000 ms, the most it allows, so the wait ends before the tool gives up and "
-    "the number of model calls stays low). Step 2: read its output. For every message whose "
-    "subject is Ask relay, do exactly this, in this order: first write your reply text, with no "
-    "other text and no tool call before it: the body's first line copied exactly, which begins "
-    "`[ASK-RELAY] ask1:`, as the very first characters of that reply, followed by the rest of "
-    "the body character for character; the person reads only your reply text and never the "
-    "tool output, so a summary, a paraphrase, a reply that starts with anything else or a reply "
-    "without that exact first line is a failure. Step 3: only after that reply text is written, "
-    "acknowledge the message with --ack and its delivery id. For every other message print one "
-    "line `[PUSH-SEEN] <type> <subject> <first line of the body>` and acknowledge it too. "
-    "Step 4: run the check again. Never stop and never answer a question yourself."
+    "the number of model calls stays low). Step 2: read what it returned and handle every "
+    "message in it. After handling every message of a delivery, acknowledge that delivery with "
+    "`--ack <deliveryId>`, whatever its subject or type. Step 3: run the check again. "
+    "Never stop and never answer a question yourself."
 )
 
 
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 2b7b3ddef..eaad19ee1 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -611,24 +611,29 @@ def test_c5_waits_until_just_after_the_next_five_minute_tick():
 
 
 def test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on():
-    """Issue 1118 (option a): a later edit cannot drop a part of the relay rule unseen."""
+    """Issue 1142: the brief is the loop, the ack and never-stop; it asks for no printing."""
     brief = harness.COORDINATOR_BRIEF
     for part in (
-        "`[ASK-RELAY] ask1:`",  # the first-line rule
-        "as the very first characters of that reply",  # the reply-text-first rule
-        "with no other text and no tool call before it",
-        "--ack",  # acknowledged only after the reply text
-        "only after that reply text is written",
-        "`[PUSH-SEEN] <type> <subject> <first line of the body>`",  # every other message
         "`orca-ide orchestration check --wait --timeout-ms 500000 --json`",  # the loop
         "timeout of 600000 ms",
+        "--ack",  # every delivery is acknowledged, whatever its subject or type
+        "every message of a delivery",
+        "whatever its subject or type",
+        "Never stop and never answer a question yourself",
     ):
         assert part in brief, part
-    # the brief names no model id and no absolute path, and the reply rule comes before the ack
+    # the harness prints the relay body; the brief says nothing about printing or copying a line
+    for gone in (
+        "[PUSH-SEEN]",
+        "copied exactly",
+        "very first characters",
+        "[ASK-RELAY]",
+    ):
+        assert gone not in brief, gone
+    # the brief names no model id and no absolute path
     for model in ("sonnet", "haiku", "opus", "claude-"):
         assert model not in brief.lower(), model
     assert not re.search(r"(?:^|[\s`])/[A-Za-z]", brief)
-    assert brief.index("very first characters") < brief.index("--ack")
     # the suite launches the coordinator with this constant, unchanged
     assert inspect.getsource(harness.Suite).count("COORDINATOR_BRIEF") == 1
 


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): COORDINATOR_BRIEF is used once, by Suite.setup (tests/paid/harness.py) and read by the brief test. Not yet updated by later tasks: timing.push_seen and relay_count still read the old printed [PUSH-SEEN] / [ASK-RELAY] lines in tests/paid/test_terminal_asks_real.py (C4 and delivered_within_limit); Tasks 6, 8 and 12 replace them, and the paid cases do not run in this task (free tests only).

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
