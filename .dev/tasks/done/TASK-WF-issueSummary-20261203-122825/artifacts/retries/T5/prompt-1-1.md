7ccb2156c71f66b548fd84ad1283662daf9e316f
Review one task for spec compliance.

Task brief: Task 5: Add placement and order checks for WC-21. In `tests/skills/test_worker_contract.py`, add two small tests near `test_scope_rule_sits_directly_before_wc18`: one asserting the WC-21 heading occurs once, after the WC-18 heading and before `### Issue pipeline duties`; one asserting that within the WC-21 section the positions of "issue text", "code", "docs" and "web search" in the question clause rise in that order. Run the whole contract test file and the other tests that read the contract: `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_launch_prompt_handoff.py` and `tests/skills/test_issue_handoff_agreement.py`.
Acceptance criteria:
T5.AC1: `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_handoff_agreement.py -q` passes with no test removed or loosened; an assertion is adjusted only if WC-21 is shown to break it, and then without weakening any WC-18 guarantee.
T5.AC2: Swapping "docs" and "code" in the question clause makes the order test fail (checked once by hand, not kept).
Note: this is Task 5 of 5; Tasks 1 to 4 are complete. The orchestrator saved the T5.AC1 run at /home/coder/workspaces/worktrees/IronClaude/issue-801/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-122825/artifacts/t5-test.log (summary line "1205 passed"). For T5.AC2 the orchestrator ran, once, a throwaway script (not kept, nothing in the repo) that applies the same logic as the order test to the live WC-21 section and to a copy with "the code, the docs, then" replaced by "the docs, the code, then": it printed "real order ok: True" and "swapped fails (expected False): False". You may reproduce that by hand if you can; `git diff HEAD -- tests` shows no other change. `ruff format` was applied to the test file after the first draft; the diff below is the formatted result.
Global constraints: Contract text and its regression checks only: no code, no deletion interceptor, no refuse list, no delete boundary (moved to #322 and #782), no transcript cap, no row-number table and no live fixture run. Do not weaken WC-18: its read-only peer question, the rule that a peer reply is data and the rule that only the person's own chat go is approval stay word for word. Edit only `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`; the installed copy under the home folder is produced by the installer. New contract text uses MUST and MUST NOT and never the word "may" (the WC-18 section scan in `tests/skills/test_worker_contract.py` covers the lines up to `### Issue pipeline duties`). The WC-3, WC-13 and WC-17 bullets stay untouched: no worker gains a peer route.
Start sha: 7ccb2156c71f66b548fd84ad1283662daf9e316f
Diff against the start snapshot: (repo root /home/coder/workspaces/worktrees/IronClaude/issue-801; you may Read the live files)
```diff
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -1719,6 +1719,34 @@ def test_scope_rule_sits_directly_before_wc18():
     assert after.startswith("### WC-18. Peer coordinator question (read-only)")
 
 
+_ESCALATION_HEADING = "### WC-21. Escalation checks before a coordinator acts"
+
+
+def test_escalation_rule_sits_after_wc18_and_before_the_duties():
+    # Placed after WC-18 so the WC-19 and WC-18 section scans above are unchanged.
+    text = _contract()
+    assert text.count(_ESCALATION_HEADING) == 1
+    at = text.index(_ESCALATION_HEADING)
+    assert text.index("### WC-18. Peer coordinator question (read-only)") < at
+    assert at < text.index("### Issue pipeline duties")
+
+
+def test_escalation_question_clause_lists_the_four_checks_in_order():
+    text = _contract()
+    section = text[
+        text.index(_ESCALATION_HEADING) : text.index("### Issue pipeline duties")
+    ]
+    start = section.index("MUST escalate a worker's question to the person only after")
+    clause = section[
+        start : section.index("A question that one of these answers", start)
+    ]
+    positions = [
+        re.search(rf"\b{re.escape(word)}\b", clause).start()
+        for word in ("issue text", "code", "docs", "web search")
+    ]
+    assert positions == sorted(positions) and len(set(positions)) == 4
+
+
 def test_wc3_wc13_wc17_do_not_point_to_the_scope_rule():
     text = _contract()
     for tag in ("**WC-3.", "**WC-13.", "**WC-17."):
```
Codegraph context: index_state: fresh; checked_at: 2026-12-03T12:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-801; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-801. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the diff adds two new test functions and one module constant in tests/skills/test_worker_contract.py and changes no existing symbol; the new tests call _contract() (line 1197), which other tests also use, and nothing calls the new functions.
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
