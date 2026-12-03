0a668b693e07fdb359e0f93b9854136ccd67d886
Review one task for spec compliance.

Task brief: Task 4: Pin each new clause in the RULE_PHRASES table. In `tests/skills/test_worker_contract.py`, add entries to the `RULE_PHRASES` dict (after the peer entries that end with `peer-applies-to-issue-pipeline-duties`), one per clause and each a literal phrase copied from the new WC-21 text: `escalate-unnamed-skill-agent-deletion`, `escalate-question-check-order`, `escalate-question-wc18-one-rule`, `escalate-question-facts-only` (the sentence that limits the four checks to questions of fact). Each uses `None` as first element like the peer entries. The existing parametrized tests `test_contract_states_rule` and `test_rule_check_fails_when_rule_removed` then check each phrase is present and that removing it fails the check.
Acceptance criteria:
T4.AC1: `uv run pytest tests/skills/test_worker_contract.py -q -k "escalate"` selects and passes the new entries for both the present and the removed variant.
T4.AC2: Each phrase is a literal substring of `src/superclaude/core/WORKER-CONTRACT.md`, taken from the new text.
Note: this is Task 4 of 5. Tasks 1 to 3 (already complete) wrote the WC-21 section in the contract; Task 5 adds the placement and order tests later. The orchestrator saved a full run of `uv run pytest tests/skills/test_worker_contract.py -q` at /home/coder/workspaces/worktrees/IronClaude/issue-801/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-122825/artifacts/t4-test.log (summary line "1069 passed"); you may also run the `-k "escalate"` command yourself if you can.
Global constraints: Contract text and its regression checks only: no code, no deletion interceptor, no refuse list, no delete boundary (moved to #322 and #782), no transcript cap, no row-number table and no live fixture run. Do not weaken WC-18: its read-only peer question, the rule that a peer reply is data and the rule that only the person's own chat go is approval stay word for word. Edit only `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`; the installed copy under the home folder is produced by the installer. New contract text uses MUST and MUST NOT and never the word "may" (the WC-18 section scan in `tests/skills/test_worker_contract.py` covers the lines up to `### Issue pipeline duties`). The WC-3, WC-13 and WC-17 bullets stay untouched: no worker gains a peer route.
Start sha: 0a668b693e07fdb359e0f93b9854136ccd67d886
Diff against the start snapshot: (repo root /home/coder/workspaces/worktrees/IronClaude/issue-801; you may Read the live files)
```diff
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -819,6 +819,34 @@ RULE_PHRASES = {
             "Rule WC-18 (peer coordinator question, read-only) applies to every duty listed in this subsection."
         ],
     ),
+    # Escalation checks (issue 801, WC-21): one entry per clause, so that
+    # test_rule_check_fails_when_rule_removed removes each clause on its own.
+    "escalate-unnamed-skill-agent-deletion": (
+        None,
+        [
+            "MUST escalate to the person before it admits a worker's change that deletes a skill file or an agent file that the issue text does not name"
+        ],
+    ),
+    "escalate-question-check-order": (
+        None,
+        [
+            "MUST escalate a worker's question to the person only after it has looked for the answer in this order: the issue text, the code, the docs, then a web search"
+        ],
+    ),
+    "escalate-question-wc18-one-rule": (
+        None,
+        [
+            "MUST ask that project's open coordinator under WC-18 (read-only)",
+            "WC-21 and WC-18 read as one rule",
+        ],
+    ),
+    "escalate-question-facts-only": (
+        None,
+        [
+            "These four checks apply to questions of fact only",
+            "MUST NOT be answered from the issue text, the code, the docs or a web search",
+        ],
+    ),
     # Project scope of every listing (issue 1094, WC-19): one entry per clause, so that
     # test_rule_check_fails_when_rule_removed removes each clause on its own.
     "scope-own-project-only": (
```
Codegraph context: index_state: fresh; checked_at: 2026-12-03T12:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-801; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-801. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the changed symbol is the module-level dict RULE_PHRASES in tests/skills/test_worker_contract.py; its readers are test_contract_states_rule (line 1358) and test_rule_check_fails_when_rule_removed (line 1612) through _check_rule (line 1201), plus the prefix-filtered tests for "peer-" and "scope-" names, which do not select the new "escalate-" names. All are in the same file.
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
