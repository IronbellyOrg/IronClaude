1e2b6281b45f6116ad7fd41c55170f9443234b82
Review one task for spec compliance.

Task brief: Task 5: Read ask evidence from the transcript tail (depends on Task 1). Edit `src/superclaude/cli/sweep/models.py` and `src/superclaude/cli/sweep/probes.py`. Add to `TranscriptTail` (near line 167 of `models.py`) a defaulted field for the ask found in the tail (the ask id, the question text, the assistant record id, the record time and the kind: marker or pending selection), default none, so existing constructors in `tests/sweep/` keep working. In `probes._tail_from_bytes` (near line 873) read the last assistant record: an ask exists only when its last text line starts exactly `DECISION NEEDED:`, or when a tool use of an interactive selection has no tool result after it, and no later record answers that ask id (a matching answer, or the selection's own tool result); an unrelated user record does not settle it (M1). Typed input, the startup placeholder and grey suggestions are screen state and are never in the transcript, so they cannot match. Record the options of a pending selection as they appear in the record. Add no Orca verb and no screen read as a trigger.
Acceptance criteria:
- T5.AC1: `uv run pytest tests/sweep -q` passes, including `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` unchanged.
- T5.AC2: A tail whose last assistant text ends with a `DECISION NEEDED:` line yields an ask with that text and a stable id; a tail whose line merely contains the words yields none; a tail with a pending selection yields a selection ask with its options in the order shown.
- T5.AC3: A tail where an unrelated user record (a tool result of another tool use, or a typed nudge) follows an open ask still yields that ask, and only a matching answer or the selection's own tool result settles it (M1).
- T5.AC4: A tail over 256 KiB with the ask cut off by the first-line drop yields no ask and keeps `tail_complete` false.
Context for the reviewer (paths relative to /home/coder/workspaces/worktrees/IronClaude/issue-980): the parsing lives in the NEW untracked file `src/superclaude/cli/sweep/asks.py` (pure function `detect_asks`, called from `_tail_from_bytes`), following the decision record `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm-decision.md` sections 2 and 4 and `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm/enrichment/transcript-evidence.md` (record shape read from a real transcript). Task 5's field holds a tuple of asks (`asks`), default empty, plus `ask_coverage_unknown`. A marker ask is settled by a later human reply that is not a tool result, not an injected record and not a bare nudge; this is the decision record's rule for "a matching answer" of a marker line, which has no id to match. The 2 MiB backward read of the decision record (3, item 8) is not in this task; this task only reports `ask_coverage_unknown`. New tests: `tests/sweep/test_asks.py` (untracked, read it in full). Evidence log: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/t5-test.log` (807 passed for tests/sweep).
Global constraints: The plan's `## Constraints` section (verbatim):
- The four owner decisions of 2026-12-02 are fixed inputs and are not re-opened by any task: both channels with one id per ask; the marker line `DECISION NEEDED:` in the worker contract and the launch prompt, pinned by a test; asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; a safety net that does not depend on one session's memory.
- Edits to `src/superclaude/core/WORKER-CONTRACT.md` need the owner's go, given in chat or by dashboard response and recorded by the agent in that session (Task 1 collects it). No task asks the owner to write a file.
- Edit only the sources under `src/superclaude/` and `tests/`; never stage anything under `.claude/` (run `make sync-dev`, stage only the `src/` side). Installed primitives never name a `src/superclaude/...` path.
- The sweep stays read-only: no new Orca verb joins `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` and `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` stay green.
- Live model runs that are part of this plan are approved by the owner; the paid suite uses no Opus model, a hard cost cap of 25 USD and at most 600 calls including at most 2 retries. Flipping any default or setting stays out of scope.
- Non-goals: building the issue 950 Stop hook writer beyond what Task 1 selects, fixing `start_unknown` (issue 788), and building the dashboard itself (issues 409 and 716); this plan only makes the sweep output usable by the dashboard.
- Line numbers in this plan were read at HEAD 347d0049d; a task re-reads the file before editing it.
Owner ruling of 2026-12-02 ("980 Decision: Go with A", recorded in ./artifacts/brainstorm-decision.md section 9): the relay command with its ask ledger, the installer and the pilot case C0 are added as named parts of Tasks 11 and 13 (the plan file is hash-pinned); the delivery limit is 10 minutes on both channels, 15 when degraded.
Start sha: 1e2b6281b45f6116ad7fd41c55170f9443234b82
Diff against the start snapshot: Tracked diff (models.py, probes.py):
```diff
diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index 8f57c0035..b4ea2e5a0 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -163,6 +163,29 @@ class ContractRecord:
     mtime: datetime | None = None
 
 
+@dataclass(frozen=True)
+class AskEvidence:
+    """One open ask found in a transcript tail (issue 980, WORKER-CONTRACT.md WC-19, S14).
+
+    ``kind`` is ``marker`` (a ``DECISION NEEDED:`` line) or ``selection`` (an
+    ``AskUserQuestion`` tool use with no result yet). ``ask_id`` is built only from
+    transcript fields, so both channels and every scan give the same id. ``options`` holds
+    ``(label, description)`` pairs in the order the record shows them. ``moved_on`` is True
+    when a later assistant record exists, so the worker kept working without an answer.
+    """
+
+    ask_id: str
+    kind: str
+    question: str
+    options: tuple[tuple[str, str], ...] = ()
+    record_uuid: str | None = None
+    tool_use_id: str | None = None
+    record_ts: datetime | None = None
+    moved_on: bool = False
+    multi_select: bool = False
+    alias: str | None = None
+
+
 @dataclass(frozen=True)
 class TranscriptTail:
     path: Path
@@ -176,6 +199,11 @@ class TranscriptTail:
     tail_complete: bool
     mtime: datetime
     project_key: str
+    # Open asks found in the tail (issue 980); empty when none, and for every older caller.
+    asks: tuple[AskEvidence, ...] = ()
+    # True when the tail is cut and holds no assistant record, so an ask could be outside it:
+    # "ask coverage unknown", never "no ask".
+    ask_coverage_unknown: bool = False
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 3cde43030..07b6aaf64 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -24,6 +24,7 @@ from pathlib import Path
 
 import yaml
 
+from .asks import detect_asks
 from .models import (
     CONTRACT_FILE,
     END_OF_PATH,
@@ -874,6 +875,7 @@ def _tail_from_bytes(
     path: Path, data: bytes, complete: bool, mtime: datetime
 ) -> TranscriptTail:
     stamps: list[datetime] = []
+    parsed: list[object] = []
     session_id: str | None = None
     last_ts: datetime | None = None
     for line in data.decode("utf-8", "replace").splitlines():
@@ -882,6 +884,7 @@ def _tail_from_bytes(
         record = _json_or_none(line)
         if not isinstance(record, dict):
             continue  # a last line cut mid-object, or not an object
+        parsed.append(record)
         ts = parse_time(record.get("timestamp"))
         sid = record.get("sessionId")
         if ts is not None:
@@ -891,6 +894,12 @@ def _tail_from_bytes(
             last_ts = ts  # only a complete record sets the last time (a trailing
             # record without a timestamp must not blank it)
     readable = session_id is not None
+    # Open asks (issue 980): read from the records already parsed above, no extra read.
+    asks = detect_asks(parsed, path.stem, parse_time) if readable else ()
+    saw_assistant = any(
+        isinstance(r, dict) and r.get("type") == "assistant" and r.get("uuid")
+        for r in parsed
+    )
     return TranscriptTail(
         path=path,
         session_id=session_id,
@@ -900,6 +909,8 @@ def _tail_from_bytes(
         tail_complete=complete,
         mtime=mtime,
         project_key=path.parent.name,
+        asks=asks,
+        ask_coverage_unknown=readable and not complete and not saw_assistant,
     )
 
 
```
Untracked files in the touched set; read their full current contents: src/superclaude/cli/sweep/asks.py and tests/sweep/test_asks.py.
Codegraph context: index_state fresh, checked_at 2026-12-02T19:06:16Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-980; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents (Grep, rows are leads): TranscriptTail is constructed in probes.py (_tail_from_bytes, unreadable) and read by classify.py/report.py; both use keyword-free positional construction only inside probes.py, whose call still passes the 8 original positional arguments.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
