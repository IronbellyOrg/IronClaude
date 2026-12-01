26d343b6aba5103f71d0fe04a8c20415669826bf

Review one task for spec compliance.

Task brief: ## Task 2: Pin the new WC-9 phrases in the contract test

Depends on: Task 1

In `tests/skills/test_worker_contract.py`, extend the `"WC-9"` entry of the `RULE_PHRASES` table (currently `("WC-9", ["No outward action from a worker; local commits only by grant"])`, near line 124). Keep the existing heading phrase first, because `_check_rule` requires the first phrase on the line that carries `WC-9`, and append every phrase listed in Task 1's acceptance criteria (nine in all) after it. The existing parametrized tests `test_contract_states_rule` and `test_rule_check_fails_when_rule_removed` already run every entry of that table, so the new phrases get both a positive check and a mutation-negative check without new test code.

Acceptance criteria:
- `RULE_PHRASES["WC-9"]` lists the heading phrase first and the nine phrases from Task 1's acceptance criteria after it, each written exactly as it appears in `src/superclaude/core/WORKER-CONTRACT.md`.
- `uv run pytest tests/skills/test_worker_contract.py -k "WC-9"` passes, including `test_rule_check_fails_when_rule_removed[WC-9]`.
- Removing any one new phrase from a copy of the contract makes `_check_rule(text, "WC-9")` raise `AssertionError`.

AC ids, in the order of the Acceptance criteria bullets: T2.AC1, T2.AC2, T2.AC3
Global constraints: 
- Change only the three files named in the tasks. `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` never mention `index.lock`, so leave them alone.
- `src/superclaude/core/WORKER-CONTRACT.md` has no copy under `plugins/` or `.claude/`; it is the only place to edit the rule. Do not touch `src/superclaude/skills/sc-git-protocol/` (its lock refusal stays as it is) and add no lock manager, helper retry or Orca patch.
- Keep every existing WC-9 git-write restriction and the WC-5 mapping of a blocked worker to a failed outcome unchanged.
- Do not lengthen the bound for long hooks and do not add environment changes to Orca calls.
Start sha: 26d343b6aba5103f71d0fe04a8c20415669826bf
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 1c0791902..2007b3166 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -121,7 +121,21 @@ RULE_PHRASES = {
         ],
     ),
     "WC-8": ("WC-8", ["No Orca fan-out from inside a command"]),
-    "WC-9": ("WC-9", ["No outward action from a worker; local commits only by grant"]),
+    "WC-9": (
+        "WC-9",
+        [
+            "No outward action from a worker; local commits only by grant",
+            "waits 1, then 2, then 3, then 4 seconds",
+            "about 10 seconds",
+            "actual path",
+            "age from its modification time",
+            "never deletes, moves or edits the lock",
+            "checks again after each wait",
+            "as soon as the lock is gone",
+            "not raised for long hooks",
+            "no environment change is added to Orca calls",
+        ],
+    ),
     "WC-10": (
         "WC-10",
         ["at the cadence its preamble sets", "split into waits of at most 4 minutes"],
--- new file: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-085242/artifacts/t2-mutation.log ---
phrases: 10 (heading phrase first: No outward action from a worker; local commits only by grant )
RAISES for removal of 'waits 1, then 2, then 3, then 4 seconds' -> WC-9: missing phrase 'waits 1, then 2, then 3, then 4 seconds'
RAISES for removal of 'about 10 seconds' -> WC-9: missing phrase 'about 10 seconds'
RAISES for removal of 'actual path' -> WC-9: missing phrase 'actual path'
RAISES for removal of 'age from its modification time' -> WC-9: missing phrase 'age from its modification time'
RAISES for removal of 'never deletes, moves or edits the lock' -> WC-9: missing phrase 'never deletes, moves or edits the lock'
RAISES for removal of 'checks again after each wait' -> WC-9: missing phrase 'checks again after each wait'
RAISES for removal of 'as soon as the lock is gone' -> WC-9: missing phrase 'as soon as the lock is gone'
RAISES for removal of 'not raised for long hooks' -> WC-9: missing phrase 'not raised for long hooks'
RAISES for removal of 'no environment change is added to Orca calls' -> WC-9: missing phrase 'no environment change is added to Orca calls'
mutations that did not raise: 0
rc=0
--- new file: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-085242/artifacts/t2-test.log ---
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.1.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-446
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.1.0
collected 827 items / 825 deselected / 2 selected

tests/skills/test_worker_contract.py ..                                  [100%]

====================== 2 passed, 825 deselected in 0.65s =======================
rc=0
--- new file: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-085242/artifacts/t2-full.log ---
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.1.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-446
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.1.0
collected 827 items

tests/skills/test_worker_contract.py ................................... [  4%]
........................................................................ [ 12%]
........................................................................ [ 21%]
........................................................................ [ 30%]
........................................................................ [ 39%]
........................................................................ [ 47%]
........................................................................ [ 56%]
........................................................................ [ 65%]
........................................................................ [ 73%]
........................................................................ [ 82%]
........................................................................ [ 91%]
........................................................................ [100%]

============================= 827 passed in 2.27s ==============================
rc=0

Codegraph context
index_state=fresh checked_at=2026-12-01T08:56:26Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-446 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-446
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents of the changed RULE_PHRASES["WC-9"] entry that are not in the diff: tests/skills/test_worker_contract.py:1061 (test_contract_states_rule, parametrized over every rule), :1245 (iterates every RULE_PHRASES entry), :1290-1293 (test_rule_check_fails_when_rule_removed, parametrized, strips every phrase of the rule); all in the same file, which the diff covers.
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
