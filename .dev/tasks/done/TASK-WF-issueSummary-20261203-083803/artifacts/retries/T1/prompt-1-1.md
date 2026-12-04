e6c66d4faabbbf68e03edc6b4b3f54d798757b6f
Review one task for spec compliance.

Task brief: Task T1 (Task 1): Compare the first line of the marker with the first line of the Bash question in `is_copy`

In `src/superclaude/cli/sweep/asks.py`, `detect_asks` defines the inner function `is_copy` (about line 341) that treats a marker ask as a copy of a Bash ask when `q in ask.question or ask.question in q`. A marker ask's `question` is the whole body (line 136 builds it from the marker line plus the option lines after it, line 142 stores it), while the Bash `--question` is one line, so whole-question equality would turn a marker with option lines into a second `rec:` ask. Replace the substring test with equality of the two first lines: cut `ask.question` and the Bash question to their first line BEFORE the strip, whitespace collapse and case fold (the fold would turn the newlines into spaces). Keep `_strip_marker` (about line 234) as the only prefix handling and keep the same-exchange rule (no human reply between the two records).

Add tests in `tests/sweep/test_asks.py`, next to `test_a_marker_line_that_repeats_the_bash_question_is_the_same_ask` (about line 209): a marker "DECISION NEEDED: Use A or B?" and a Bash ask whose question is "Use A", in the same exchange, give two asks (the `tu:` ask and the `rec:` marker ask); a marker "DECISION NEEDED: use A or B?" followed by the option lines "- A: yes" and "- B: no" that copies a Bash ask "use A or B?" gives one ask, the `tu:` one; a decorated copy "Use A or B? (reply A/B)" against the Bash question "Use A or B?" gives two asks (stated as the intended behaviour). Keep `test_a_marker_copy_of_an_answered_bash_ask_does_not_come_back` and `test_a_later_independent_marker_with_the_same_words_is_still_an_ask` passing unchanged.

Acceptance criteria:
T1.AC1: `uv run pytest tests/sweep/test_asks.py -v` passes, including the three new tests; the "Use A" versus "Use A or B?" test fails on the old substring code.
T1.AC2: A marker that repeats the Bash question on its first line (differing only in case, surrounding space or the `DECISION NEEDED:` prefix, with or without option lines under it) is still one ask, the `tu:` one.
T1.AC3: `uv run pytest tests/sweep -v` passes, so the only production caller of `detect_asks` (`src/superclaude/cli/sweep/probes.py`, about line 898) and its tests (`tests/sweep/test_terminal_ask.py`, `tests/sweep/test_asks.py`) keep working.
T1.AC4: `uv run pytest tests/asks/test_asks.py tests/skills/test_api_error_recovery_run.py -v` passes, so the other tests touched by PR 1117 stay green.
Global constraints: ## Constraints

- Start from origin/integration (PR 1117 is merged, commit 806810a3a); this worktree already has it.
- The owner lifted the budget cap for this issue's paid runs, and live model runs that are part of this plan are approved. Any flip of a setting still needs its own card.
- Work only on the four findings, the `[ASK-RELAY]` line, the cap overrides the lifted budget needs and the paid rerun. The four findings are fixed and unit-tested without paid spend before any paid run.
- Decision on how the `[ASK-RELAY]` line is produced (the source says it must be taken before any paid rerun): the owner's approval of this plan, given by running its implement command, is that decision. It is option a (keep the model coordinator and harden its brief) plus option c (a missing line fails with the coordinator's reply attached). Having the harness print the line itself (option b) changes what case C1 proves and is not used without the owner's approval in chat. The relay body needs no change: its first line already is the `[ASK-RELAY]` line (`tests/asks/test_asks.py:288`).
- Paid cases C0 to C6 run under the suite's existing rules: `--paid-run` and `IRONCLAUDE_PAID_RUN=1`, no Opus model id, a skipped case is never a pass.
- Python is run with `uv run` only.
Start sha: e6c66d4faabbbf68e03edc6b4b3f54d798757b6f
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index 6087e3d67..891ac96c0 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -236,6 +236,17 @@ def _strip_marker(text: str) -> str:
     return text[len(MARKER) :].strip() if text.startswith(MARKER) else text
 
 
+def _first_line_key(text: str) -> str:
+    """Compare key of a question: its first line, whitespace collapsed and case folded.
+
+    A marker ask's question is the marker line plus the option lines under it, while a Bash
+    ``--question`` is one line, so the two are compared by their first line. The cut comes
+    before the collapse, which would turn the newlines into spaces (issue 1118)."""
+    text = text.strip()
+    first = text.splitlines()[0] if text else ""
+    return " ".join(first.split()).casefold()
+
+
 def _bash_questions(records: list[dict]) -> list[tuple[int, str]]:
     """``(record index, --question text)`` of every Bash ``orca orchestration ask`` call, answered
     or not."""
@@ -336,14 +347,17 @@ def detect_asks(
     # exchange means no person's reply between the two records; a later, independent decision
     # with the same wording is its own ask.
     index = {r["uuid"]: k for k, r in enumerate(records)}
-    bash = [(k, _strip_marker(q)) for k, q in _bash_questions(records)]
+    bash = [(k, _first_line_key(_strip_marker(q))) for k, q in _bash_questions(records)]
 
     def is_copy(ask: AskEvidence) -> bool:
         m = index.get(ask.record_uuid)
         if m is None:
             return False
+        key = _first_line_key(ask.question)
         for b, q in bash:
-            if not q or not (q in ask.question or ask.question in q):
+            # equal first lines only: a short Bash question must not hide a longer marker that
+            # merely contains it (issue 1118, "Use A" against "Use A or B?")
+            if not q or q != key:
                 continue
             low, high = sorted((m, b))
             if not any(_is_human_reply(r) for r in records[low + 1 : high]):
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index fcc739cdf..e9f0a1732 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -212,6 +212,48 @@ def test_a_marker_line_that_repeats_the_bash_question_is_the_same_ask(tmp_path):
     assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_X"]
 
 
+def _ask_command(question: str) -> str:
+    return f"orca-ide orchestration ask --question '{question}' --timeout-ms 1500000"
+
+
+def _kinds(tail: TranscriptTail) -> set[str]:
+    """The id kinds (`tu` for a Bash ask, `rec` for a marker ask) of the asks in a tail."""
+    return {a.ask_id.split(":")[2] for a in tail.asks}
+
+
+def test_a_short_bash_question_does_not_hide_a_longer_marker_that_contains_it(tmp_path):
+    """Issue 1118 finding 1: "Use A" is a substring of "Use A or B?" but not its copy."""
+    said = _text("assistant", "DECISION NEEDED: Use A or B?")
+    tail = _tail(tmp_path, [said, _bash("toolu_X", _ask_command("Use A"))])
+    assert len(tail.asks) == 2 and _kinds(tail) == {"tu", "rec"}
+
+
+def test_a_marker_with_option_lines_that_repeats_the_bash_question_is_one_ask(tmp_path):
+    """The marker's question is its whole body; the Bash question is one line."""
+    said = _text("assistant", "DECISION NEEDED: use A or B?\n- A: yes\n- B: no")
+    tail = _tail(tmp_path, [said, _bash("toolu_X", ORCA_ASK)])
+    assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_X"]
+    # a difference in case or in surrounding and inner blank space is still the same ask
+    loud = _text("assistant", "DECISION NEEDED:   USE a  OR b?  \n- A: yes")
+    tail = _tail(tmp_path, [loud, _bash("toolu_Y", _ask_command("use A or B?"))])
+    assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_Y"]
+
+
+def test_a_marker_whose_prefix_stands_alone_on_its_line_matches_the_bash_question(
+    tmp_path,
+):
+    said = _text("assistant", "DECISION NEEDED:\nuse A or B?\n- A: yes")
+    tail = _tail(tmp_path, [said, _bash("toolu_X", ORCA_ASK)])
+    assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_X"]
+
+
+def test_a_decorated_marker_copy_counts_as_a_separate_ask(tmp_path):
+    """Intended behaviour (issue 1118): only the first line decides, and it must be equal."""
+    said = _text("assistant", "DECISION NEEDED: Use A or B? (reply A/B)")
+    tail = _tail(tmp_path, [said, _bash("toolu_X", _ask_command("Use A or B?"))])
+    assert len(tail.asks) == 2 and _kinds(tail) == {"tu", "rec"}
+
+
 def test_other_bash_commands_and_resume_waits_are_not_asks(tmp_path):
     records = [
         _bash("toolu_1", "ls -la"),

Codegraph context
index_state: fresh
checked_at: 2026-12-03T08:53:38Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1118
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1118
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor, `\bdetect_asks\b` over the repo): the one production caller of `detect_asks` is src/superclaude/cli/sweep/probes.py:898 (import at probes.py:27); its tests are tests/sweep/test_terminal_ask.py and tests/sweep/test_asks.py.

Task-owned evidence files that the AC name (package folder /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-083803, cite as ./artifacts/<file>:<line>): ./artifacts/t1-asks.log (pytest of tests/sweep/test_asks.py), ./artifacts/t1-sweep.log (pytest of tests/sweep), ./artifacts/t1-other.log (pytest of tests/asks/test_asks.py and tests/skills/test_api_error_recovery_run.py). Read them yourself; they are task output, not a verdict.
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
