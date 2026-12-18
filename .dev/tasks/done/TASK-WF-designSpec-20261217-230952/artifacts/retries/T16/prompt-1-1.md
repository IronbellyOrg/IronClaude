97e363c0c7e3244767910c182d7b348932d4c74f
Review one task for spec compliance.

Task brief: ## Task 16: Add the new fields to `AskEvidence` and route the sweep through the shared module

Depends on: Task 15, Task 5

In `src/superclaude/cli/sweep/models.py` (`AskEvidence`, line 213) add the defaulted fields `source_path: str | None = None`, `quality: tuple[str, ...] = ()`, `repairs: str | None = None` and `fields: dict | None = field(default=None, compare=False, hash=False)`, and update the docstring (lines 216-217) to list `marker`, `selection`, `dispatch` and `file`. In `src/superclaude/cli/sweep/asks.py` replace the definition `MARKER = "DECISION NEEDED:"` (line 31) with `from .ask_format import MARKER` so `tests/skills/test_turn_end_marker.py:22` still imports it from `asks`, make `_marker_lines` (line 88) use `ask_format.marker_lines` (keep the name `_marker_lines` as an alias), and update the module docstring (lines 4-10) to list the four shapes. No behaviour changes in this task.

Acceptance criteria:
- The golden test of Task 15 and all of `tests/sweep/` pass unchanged.
- Dependents checked: `tests/sweep/test_classify.py:285` (`marker_ask`) and `tests/sweep/test_report.py:568` (`an_ask`) construct `AskEvidence` without the new fields and still pass; `tests/skills/test_turn_end_marker.py` passes.
- `uv run python -c "import superclaude.cli.sweep.asks"` and `uv run python -c "import superclaude.cli.asks"` both succeed (no circular import).

AC ids (source order):
T16.AC1: The golden test of Task 15 and all of `tests/sweep/` pass unchanged.
T16.AC2: Dependents checked: `tests/sweep/test_classify.py:285` (`marker_ask`) and `tests/sweep/test_report.py:568` (`an_ask`) construct `AskEvidence` without the new fields and still pass; `tests/skills/test_turn_end_marker.py` passes.
T16.AC3: `uv run python -c "import superclaude.cli.sweep.asks"` and `uv run python -c "import superclaude.cli.asks"` both succeed (no circular import).
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: 97e363c0c7e3244767910c182d7b348932d4c74f
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index 891ac96c0..7a22ed704 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -1,13 +1,14 @@
 """Open asks in the parsed tail of a worker transcript (issue 980).
 
 A pure function over records the sweep already holds: no file, no Orca call, no screen read.
-An ask exists only in three shapes (WORKER-CONTRACT.md WC-20 and S14):
+An ask exists only in four shapes (WORKER-CONTRACT.md WC-20 and S14):
 
 * ``marker``: a line that starts exactly ``DECISION NEEDED:`` in a text block of the last
   assistant record that has text;
 * ``selection``: an ``AskUserQuestion`` tool use with no tool result after it;
 * ``dispatch``: a Bash ``orca orchestration ask --question ...`` tool use with no answering
-  tool result; a marker line that repeats its question is the same ask (issue 980, ruling B).
+  tool result; a marker line that repeats its question is the same ask (issue 980, ruling B);
+* ``file``: an ask block written into a file by a ``Write`` or ``Edit`` record (issue 1298).
 
 Typed input, the startup placeholder and grey suggestions are screen state and never reach a
 transcript, so they cannot match. Records of type ``api-request-blob`` carry copies of tool
@@ -26,10 +27,10 @@ import re
 from collections.abc import Callable
 from datetime import datetime
 
+from . import ask_format
+from .ask_format import MARKER
 from .models import AskEvidence
 
-MARKER = "DECISION NEEDED:"
-_FENCE = re.compile(r"^\s{0,3}(```|~~~)")
 _ALIAS = re.compile(r"\[ask_id=([^\]\s]+)\]")
 # Injected user records (hooks, system reminders, interrupts) are not a person's reply.
 _INJECTED_PREFIXES = (
@@ -85,27 +86,8 @@ def _is_human_reply(record: dict) -> bool:
     return text.lower().rstrip(".!") not in _NUDGES
 
 
-def _marker_lines(text_blocks: list[str]) -> list[tuple[int, int, str]]:
-    """``(block index, line index, rest of line)`` for each marker line outside a code fence."""
-    lines = [
-        (i, j, ln)
-        for i, t in enumerate(text_blocks)
-        for j, ln in enumerate(t.splitlines())
-    ]
-    fences = sum(1 for _, _, ln in lines if _FENCE.match(ln))
-    honour_fences = (
-        fences % 2 == 0
-    )  # an unbalanced fence is "unknown": relay, never hide
-    found: list[tuple[int, int, str]] = []
-    in_fence = False
-    for i, j, ln in lines:
-        if honour_fences and _FENCE.match(ln):
-            in_fence = not in_fence
-            continue
-        if in_fence or not ln.startswith(MARKER):
-            continue
-        found.append((i, j, ln[len(MARKER) :].strip()))
-    return found
+# The body moved unchanged to ``ask_format.marker_lines`` (issue 1298); the old name stays an alias.
+_marker_lines = ask_format.marker_lines
 
 
 def _marker_asks(
diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index 24705571b..fcd583631 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -11,7 +11,7 @@ from __future__ import annotations
 
 import os
 import re
-from dataclasses import dataclass
+from dataclasses import dataclass, field
 from datetime import datetime, timedelta
 from pathlib import Path
 
@@ -213,11 +213,15 @@ class ContractRecord:
 class AskEvidence:
     """One open ask found in a transcript tail (issue 980, WORKER-CONTRACT.md WC-20, S14).
 
-    ``kind`` is ``marker`` (a ``DECISION NEEDED:`` line) or ``selection`` (an
-    ``AskUserQuestion`` tool use with no result yet). ``ask_id`` is built only from
+    ``kind`` is ``marker`` (a ``DECISION NEEDED:`` line), ``selection`` (an
+    ``AskUserQuestion`` tool use with no result yet), ``dispatch`` (a Bash ``ask`` call) or
+    ``file`` (an ask block written into a file). ``ask_id`` is built only from
     transcript fields, so both channels and every scan give the same id. ``options`` holds
     ``(label, description)`` pairs in the order the record shows them. ``moved_on`` is True
     when a later assistant record exists, so the worker kept working without an answer.
+    ``source_path``, ``quality``, ``repairs`` and ``fields`` are the issue 1298 additions: the
+    file a file ask was written to, the ids of the checks it failed, the id of the earlier ask
+    it repairs, and its parsed fields (left out of equality and hashing).
     """
 
     ask_id: str
@@ -230,6 +234,10 @@ class AskEvidence:
     moved_on: bool = False
     multi_select: bool = False
     alias: str | None = None
+    source_path: str | None = None
+    quality: tuple[str, ...] = ()
+    repairs: str | None = None
+    fields: dict | None = field(default=None, compare=False, hash=False)
 
 
 @dataclass(frozen=True)


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task adds four defaulted fields to `AskEvidence` (src/superclaude/cli/sweep/models.py), changes the docstring, and in src/superclaude/cli/sweep/asks.py replaces the definition of `MARKER` with `from .ask_format import MARKER`, replaces the body of `_marker_lines` with the alias `_marker_lines = ask_format.marker_lines` (the old `_FENCE` constant moved with the body) and updates the module docstring to four shapes. Dependents checked: `MARKER` is imported from asks by tests/skills/test_turn_end_marker.py:22 (passes) and tests/cli/test_ask_format.py (passes); `_marker_lines` is used inside asks.py only; `AskEvidence` is constructed without the new fields in tests/sweep/test_classify.py and tests/sweep/test_report.py (they pass), and `probes.py` still receives a tuple of `AskEvidence` from `detect_asks`. `uv run python -c "import superclaude.cli.sweep.asks"` and `uv run python -c "import superclaude.cli.asks"` both succeed. `uv run ruff check` passes on both files; `uv run pytest tests/sweep tests/skills/test_turn_end_marker.py tests/cli/test_ask_format.py tests/asks tests/engine -q` gives 2019 passed, including the golden test of Task 15, unchanged.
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
