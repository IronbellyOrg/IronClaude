51702b3056689decbe82cfdffdef5a89a5f12234
Review one task for spec compliance.

Task brief: T2 - Rewrite the missing-key table and add the allowed-omission cases. Depends on: Task 1 (done: `contract_problems` in src/superclaude/cli/sweep/classify.py now leaves `blocked_question` and `reason` out of the missing list when `worker_status` is `succeeded`).
In `tests/sweep/test_classify.py`, the table `test_contract_problems_table` (:978-1097) takes its missing-key rows from the generator `_missing_key_cases` (:967-975), which today builds, for each of the seven `WC4_KEYS`, a `checked("succeeded", keys_present=<all keys but that one>)` row that expects `missing keys <key>`. Rewrite that generator so that: a `succeeded` row is flagged only for the five keys other than `blocked_question` and `reason`; and for each of the status words `partial`, `failed` and `blocked`, each of `blocked_question` and `reason` missing is still flagged with `missing keys <key>` (a `blocked` row without `blocked_question` also carries the empty-question note, so check with the same substring match the table already uses). Add explicit rows with ids such as `ok-succeeded-without-reason`, `ok-succeeded-without-blocked-question` and `ok-succeeded-without-either`, each a `succeeded` record whose `keys_present` lacks the named key or keys and that expects no problem. Add two rows (R1:M2), ids `none-status-without-reason` and `running-status-without-reason`, with `worker_status` `None` and `running`, whose `keys_present` lacks only `reason`, each expecting `missing keys reason`. Keep the existing rows for empty conditional values, the three `blocked` empty-question rows (:1039-1056), the bad-status rows and the Orca outcome disagreement rows unchanged.
Acceptance criteria:
- T2.AC1: `uv run pytest tests/sweep/test_classify.py -q` passes, and the table contains the three allowed-omission rows named above plus a still-flagged row for each of the five always-required keys on `succeeded` and for `reason` and `blocked_question` on `partial`, `failed` and `blocked`, plus the two rows for status None and `running` that lack `reason` (R1:M2).
- T2.AC2: The test `test_an_invalid_contract_keeps_its_class_and_gains_the_note` (:1099) and the rows `blocked-empty`, `blocked-blank` and `blocked-absent` still pass unchanged.
- T2.AC3: `uv run pytest tests/skills/test_implement_unattended_report.py -q` passes: the check at :1648-1652 (a `partial` contract with its reason line removed must still report `missing keys reason`) keeps passing because `partial` stays strict.
- T2.AC4: `uv run ruff check` and `uv run ruff format --check` on `tests/sweep/test_classify.py` and `src/superclaude/cli/sweep/classify.py` report no new error (R-007).
- T2.AC5: Type check (R-007, R1:M1): before Task 1 starts, record the `uv run mypy` error count for each of those two files (the review saw 3 in classify.py and 65 in test_classify.py); after Task 2 neither count is higher and no error message is new.
Global constraints:
- Work on the current branch, on top of origin/integration at 58fbb4201; the line numbers in the tasks are from that checkout.
- The reader `_contract_from_text` in `src/superclaude/cli/sweep/probes.py` and the `WC4_KEYS` tuple in `src/superclaude/cli/sweep/models.py` stay unchanged: the reader already records a missing key as absent and an empty key as present.
- The sweep note only adds a note to a row; it never changes the row's class, rule or evidence (`classify` in `src/superclaude/cli/sweep/classify.py`, the block that appends the invalid-contract note), and this change must not alter that.
- Edit only the three files named in the tasks. Never stage anything under `.claude/`.
- Python runs through UV only (`uv run pytest ...`, `uv run ruff check ...`).
Start sha: 51702b3056689decbe82cfdffdef5a89a5f12234
Diff against the start snapshot:
```diff
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -964,15 +964,33 @@ def checked(status, question="q", **kw) -> ContractRecord:
     return contract(status, blocked_question=question, **kw)
 
 
+OPTIONAL_ON_SUCCESS = ("blocked_question", "reason")
+
+
+def _keys_without(*keys):
+    return tuple(sorted(set(WC4_KEYS) - set(keys)))
+
+
 def _missing_key_cases():
+    # WC-4: a succeeded contract may omit blocked_question and reason, so only the other five
+    # keys are flagged there; every other status word needs all seven.
     for key in WC4_KEYS:
-        present = tuple(sorted(set(WC4_KEYS) - {key}))
+        if key in OPTIONAL_ON_SUCCESS:
+            continue
         yield pytest.param(
-            checked("succeeded", keys_present=present),
+            checked("succeeded", keys_present=_keys_without(key)),
             None,
             f"missing keys {key}",
             id=f"missing-{key}",
         )
+    for status in ("partial", "failed", "blocked"):
+        for key in OPTIONAL_ON_SUCCESS:
+            yield pytest.param(
+                checked(status, keys_present=_keys_without(key)),
+                None,
+                f"missing keys {key}",
+                id=f"{status}-missing-{key}",
+            )
 
 
 @pytest.mark.parametrize(
@@ -994,6 +1012,34 @@ def _missing_key_cases():
             None,
             id="ok-empty-conditional-values",
         ),
+        # WC-4: a succeeded contract may leave reason and blocked_question out
+        pytest.param(
+            checked("succeeded", reason=None, keys_present=_keys_without("reason")),
+            orca(outcome="succeeded"),
+            None,
+            id="ok-succeeded-without-reason",
+        ),
+        pytest.param(
+            checked(
+                "succeeded",
+                question=None,
+                keys_present=_keys_without("blocked_question"),
+            ),
+            orca(outcome="succeeded"),
+            None,
+            id="ok-succeeded-without-blocked-question",
+        ),
+        pytest.param(
+            checked(
+                "succeeded",
+                question=None,
+                reason=None,
+                keys_present=_keys_without(*OPTIONAL_ON_SUCCESS),
+            ),
+            orca(outcome="succeeded"),
+            None,
+            id="ok-succeeded-without-either",
+        ),
         # WC-5 exception: an authorized commit was refused after a succeeded run
         pytest.param(
             checked("succeeded"),
@@ -1035,6 +1081,20 @@ def _missing_key_cases():
         pytest.param(
             checked("Succeeded"), None, "worker_status is not one of", id="status-case"
         ),
+        # flagged: the two optional keys are optional on succeeded only, so an absent or
+        # unknown status word still needs reason
+        pytest.param(
+            checked(None, keys_present=_keys_without("reason")),
+            None,
+            "missing keys reason",
+            id="none-status-without-reason",
+        ),
+        pytest.param(
+            checked("running", keys_present=_keys_without("reason")),
+            None,
+            "missing keys reason",
+            id="running-status-without-reason",
+        ),
         # flagged: blocked without a question (empty, whitespace, absent)
         pytest.param(
             checked("blocked", question=""),
```

Codegraph context
index_state: fresh
checked_at: 2026-12-22T02:31:35Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1155
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1155
call codegraph only when index_state: fresh, never to widen scope
Check logs the orchestrator saved (evidence files, cite as ./artifacts/<file>:<line>; package root /home/coder/workspaces/worktrees/IronClaude/issue-1155/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022551): artifacts/baseline-mypy.log (mypy run before Task 1 started, the last lines give the per-file counts), artifacts/after-mypy.log (mypy run after Task 2), artifacts/t2-extras.log (pytest, ruff check, ruff format --check and mypy summary after Task 2), artifacts/baseline-ruff.log (ruff before Task 1).
Dependents of the changed symbols not in the diff: `test_contract_problems_table` consumes `_missing_key_cases`; `contract_problems` in src/superclaude/cli/sweep/classify.py (changed by Task 1, already reviewed); tests/skills/test_implement_unattended_report.py `_sweep_check` (~:1612) calls `contract_problems` too.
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
