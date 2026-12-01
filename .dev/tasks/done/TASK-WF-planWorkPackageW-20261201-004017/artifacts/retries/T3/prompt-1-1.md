6474b62d34d85d066d73ff33297f2837151e5e91
Review one task for spec compliance.

Task brief: 
## Task 3: Add the `liveness-cap-row` group to RULE_PHRASES

Depends on: Task 2

In `tests/skills/test_worker_contract.py`, add one entry to the dict `RULE_PHRASES` (starts at line 25), directly after the `"liveness-sweep-and-states"` entry (lines 212 to 222). The key is `liveness-cap-row`, the identifier is the row start, and the phrases are copied from the S13 row of Task 1 and the sentence of Task 2:

```
    "liveness-cap-row": (
        "| S13 hook cap reached |",
        [
            "| S13 hook cap reached |",
            "the worker-stop hook spent its 2 blocks and the worker stopped again",
            "The row is a hint from a file, not an Orca fact",
            "once when the row is first seen and again only after 15 minutes or a semantic change",
            "Never L2, L3 or L4 on the row alone",
            "The row never makes a worker stalled (WC-10)",
            "A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall.",
        ],
    ),
```

The two existing parametrized tests pick the key up with no new test function: `test_contract_states_rule` (line 1012) checks that every phrase is in the contract and that the identifier shares a line with the first phrase (function `_check_rule`, line 856), and `test_rule_check_fails_when_rule_removed` (line 1241) removes each phrase from a copy and expects an `AssertionError`.

Acceptance criteria (ids added by the orchestrator):
T3.AC1: The key `liveness-cap-row` appears once in RULE_PHRASES.
T3.AC2: `uv run pytest tests/skills/test_worker_contract.py -k liveness-cap-row` selects exactly two tests (`test_contract_states_rule` and `test_rule_check_fails_when_rule_removed` for this key) and both pass.
T3.AC3: Every phrase is a literal substring of the contract text written by Tasks 1 and 2; the same run fails if either task is reverted.
T3.AC4: The entries of the other keys are untouched, and the full `tests/skills/test_worker_contract.py` run passes.

Global constraints: 
- Two files change: `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`. No other file is edited, staged, committed or pushed. The installed copy `~/.claude/WORKER-CONTRACT.md` is refreshed only by `superclaude install`, which this plan never runs.
- WC-7 (the rule bullet that begins `- **WC-7. Run at the top level`), the rule bullet that begins `- **Messages carry no` and `src/superclaude/hooks/scripts/launch-level-guard.sh` stay byte for byte unchanged. The existing pins for the two rules are the RULE_PHRASES keys `WC-7`, `wc7-skill-invocation` and `messages-carry-no-to` in `tests/skills/test_worker_contract.py`.
- The new texts only describe a coordinator reaction. They add no sender: the hook and the sweep send nothing, and no Orca verb is added to the contract.
- Source of the wording: `.dev/issues/950/worker-design/design-addendum-answer4.md` section 3.1 (the S13 row, copied as written) and section 3.2 (the sentence). The sentence differs from section 3.2 in one way, taken from the coordinator's brief: it says "one L1 probe" and repeats the 15-minute rule, so the sentence stands alone. The S13 row keeps the addendum's "or a semantic change" (a defined contract term, in the bullet that begins `- A semantic change is`).
- Two points go to the owner with the plan hash. First, the S13 trigger cell names the kind `retry_cap` (StopFailure retries ended), but no code writes that row yet (owner answer 3 is not designed). Dropping that clause means striking the parenthetical that begins `(or, kind` and ends `retries ended)` in Task 1, and the same words nowhere else. Second, the S13 text is inert until the sweep prints a `cap_reached` rule (addendum section 7, package W8); the addendum allows W9 to land with or before W8.
- Out of scope: the stale line in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that says liveness states run `S0` to `S11` (it was already stale when S12 was added); the sweep code, the hook, the installer, the issue 949 nonce work and the StopFailure hook.
- Run Python through `uv run`. The executor does not stage `.dev/tasks`; the coordinator does.

Start sha: 6474b62d34d85d066d73ff33297f2837151e5e91
Diff against the start snapshot: 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 22612b1ef..6a5d0e18e 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -220,6 +220,18 @@ RULE_PHRASES = {
             "| S11 unknown |",
         ],
     ),
+    "liveness-cap-row": (
+        "| S13 hook cap reached |",
+        [
+            "| S13 hook cap reached |",
+            "the worker-stop hook spent its 2 blocks and the worker stopped again",
+            "The row is a hint from a file, not an Orca fact",
+            "once when the row is first seen and again only after 15 minutes or a semantic change",
+            "Never L2, L3 or L4 on the row alone",
+            "The row never makes a worker stalled (WC-10)",
+            "A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall.",
+        ],
+    ),
     "liveness-api-error-cap": (
         "| L2 nudge |",
         ["1 per incident, 2 per lineage; a nudge with no turn start still counts"],

Codegraph context
index_state: fresh
checked_at: 2026-12-01T01:28:45Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-950
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (confirmed by Read earlier in the run): RULE_PHRASES is read by `_check_rule` (tests/skills/test_worker_contract.py:~866), `test_contract_states_rule`, `test_rule_check_fails_when_rule_removed`, `test_api_error_check_fails_when_authoritative_cap_removed`, `_check_repo_setup_gated`, `test_api_error_check_fails_when_individual_clause_removed`; one added key leaves them unaffected. The full module run (810 passed) and the revert check are in the plan package artifacts, which the reviewer may read: .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-004017/artifacts/t3-test.log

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
