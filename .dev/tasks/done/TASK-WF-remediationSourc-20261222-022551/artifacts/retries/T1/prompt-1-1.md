38a1a34bad82ebd2d598ec3ce142d9750723a8e1
Review one task for spec compliance.

Task brief: T1 - Allow reason and blocked_question to be absent on a succeeded contract.
In `src/superclaude/cli/sweep/classify.py`, function `contract_problems` (def at :139, key check at :154-156, status read at :157), make the missing-key check depend on the status. Add one module constant next to `_STATUS_OUTCOME` (:128) that names the two keys, `blocked_question` and `reason`. Move the line `status = contract.worker_status` above the key check. Build the `missing` list from `WC4_KEYS` so that a key is left out of it when the status equals `succeeded` and the key is one of the two constant keys; for every other status, including an unknown or absent status word, all seven keys stay required. Keep the early return for an unknown status word, the `blocked` empty-question note and the Orca outcome comparison exactly as they are. Update the docstring (:142-150) with one sentence saying `blocked_question` and `reason` may be absent on a `succeeded` contract only (WC-4). Do not change `src/superclaude/cli/sweep/probes.py` or `src/superclaude/cli/sweep/models.py`.
Acceptance criteria:
- T1.AC1: `contract_problems` returns `()` for a record with `worker_status` `succeeded` and `keys_present` holding the five other keys (`artifacts`, `command`, `report_path`, `worker_contract_version`, `worker_status`) and neither `blocked_question` nor `reason`; it also returns `()` when only one of the two is absent.
- T1.AC2: `contract_problems` still returns a problem containing `missing keys` for a `succeeded` record that lacks any one of the five other keys, and for a `partial`, `failed` or `blocked` record that lacks `reason` or `blocked_question`.
- T1.AC3: A `blocked` record with an empty, blank or absent `blocked_question` still gets the note `worker_status blocked with an empty blocked_question`; an unknown status word still gets `worker_status is not one of ...`; the disagreement with a settled Orca outcome is still reported.
- T1.AC4: `classify` at :507 (the only production caller, call site at :521) is unchanged, and `contract_problems` still returns `()` when `keys_present` is None.
- T1.AC5: Start state: none, launch path unchanged: src/superclaude/cli/sweep/classify.py:139
Global constraints:
- Work on the current branch, on top of origin/integration at 58fbb4201; the line numbers in the tasks are from that checkout.
- The reader `_contract_from_text` in `src/superclaude/cli/sweep/probes.py` and the `WC4_KEYS` tuple in `src/superclaude/cli/sweep/models.py` stay unchanged: the reader already records a missing key as absent and an empty key as present.
- The sweep note only adds a note to a row; it never changes the row's class, rule or evidence (`classify` in `src/superclaude/cli/sweep/classify.py`, the block that appends the invalid-contract note), and this change must not alter that.
- Edit only the three files named in the tasks. Never stage anything under `.claude/`.
- Python runs through UV only (`uv run pytest ...`, `uv run ruff check ...`).
Start sha: 38a1a34bad82ebd2d598ec3ce142d9750723a8e1
Diff against the start snapshot:
```diff
diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -131,6 +131,8 @@ _STATUS_OUTCOME = {
     "failed": "failed",
     "blocked": "failed",
 }
+# WC-4: a succeeded contract may leave these two keys out; every other status writes all seven.
+_OPTIONAL_ON_SUCCESS = ("blocked_question", "reason")
 # WC-5: after an authorized commit is refused or fails, the worker reports Orca ``failed``
 # with ``worker_status: succeeded`` and starts its done message with this sentence.
 _COMMIT_NOT_MADE = "worker_status: succeeded; commit not made"
@@ -143,7 +145,9 @@ def contract_problems(
 
     The reasons name only fixed words (a WC-4 key, a worker_status word, an Orca outcome),
     never text copied from the contract file. A key counts as present even when its value is
-    empty. ``keys_present`` None means the record was not built by the contract reader (the
+    empty. ``blocked_question`` and ``reason`` may be absent on a ``succeeded`` contract only
+    (WC-4); every other status, and an unknown or absent status word, needs all seven keys.
+    ``keys_present`` None means the record was not built by the contract reader (the
     reader always sets it), so there is nothing to validate and the result is ``()``.
     Outcome evidence that is unavailable (no Orca row, no settled outcome, no done message)
     never raises a flag.
@@ -151,10 +155,15 @@ def contract_problems(
     if contract.keys_present is None:
         return ()
     problems: list[str] = []
-    missing = [k for k in WC4_KEYS if k not in contract.keys_present]
+    status = contract.worker_status
+    missing = [
+        k
+        for k in WC4_KEYS
+        if k not in contract.keys_present
+        and not (status == "succeeded" and k in _OPTIONAL_ON_SUCCESS)
+    ]
     if missing:
         problems.append("missing keys " + ", ".join(missing))
-    status = contract.worker_status
     if status not in _STATUS_OUTCOME:
         problems.append("worker_status is not one of " + ", ".join(_STATUS_OUTCOME))
         return tuple(problems)
```

Codegraph context
index_state: fresh
checked_at: 2026-12-22T02:31:35Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1155
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1155
call codegraph only when index_state: fresh, never to widen scope
Dependents of `contract_problems` not in the diff (leads, confirm by Read): `classify` in src/superclaude/cli/sweep/classify.py (call site ~:521 inside the same file, unchanged); tests/sweep/test_classify.py `test_contract_problems_table` (~:1090; Task 2 of the same plan updates its missing-key generator, so its old `succeeded` rows lacking `reason` or `blocked_question` are expected to fail until Task 2); tests/skills/test_implement_unattended_report.py `_sweep_check` (~:1612; a `partial` contract with `reason` removed must still report `missing keys reason`).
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
