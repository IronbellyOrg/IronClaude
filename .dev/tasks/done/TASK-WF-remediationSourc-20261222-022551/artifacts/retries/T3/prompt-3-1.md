f3a69d80003439d8c76ea75f229135352bf183d8
Review one task for spec compliance.

Task brief: T3 - State in WC-4 that the two keys may be omitted on success.
In `src/superclaude/core/WORKER-CONTRACT.md`, rule WC-4 ("One report file, known before dispatch, written on every outcome"), the bullet at :34 lists the worker fields and says `blocked_question` "when blocked" and `reason` "when failed". Do not edit that bullet: `tests/skills/test_worker_contract.py` (:186) pins a fragment of it. Add one new sibling bullet right after it, at the same indent, that per R1:M3, says: a `partial`, `failed` or `blocked` contract writes all seven keys, with `blocked_question` and `reason` null or empty when they do not apply (a `blocked` contract must carry a non-empty `blocked_question`); only a `succeeded` contract may leave `blocked_question` and `reason` out. The new text names no `src/superclaude/` path (this file is installed outside a checkout) and does not mention staging.
Acceptance criteria:
- T3.AC1: `src/superclaude/core/WORKER-CONTRACT.md` holds the new bullet directly after the bullet at :34, and the bullet at :34 is byte-for-byte unchanged.
- T3.AC2: `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_confirmation_channels.py -q` passes.
- T3.AC3: `make verify-sync` is clean, and `git status --short` shows no path under `.claude/`.
- T3.AC4: The only three files changed by this plan are `src/superclaude/cli/sweep/classify.py`, `tests/sweep/test_classify.py` and `src/superclaude/core/WORKER-CONTRACT.md`.
- T3.AC5: Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:34
Global constraints:
- Work on the current branch, on top of origin/integration at 58fbb4201; the line numbers in the tasks are from that checkout.
- The reader `_contract_from_text` in `src/superclaude/cli/sweep/probes.py` and the `WC4_KEYS` tuple in `src/superclaude/cli/sweep/models.py` stay unchanged: the reader already records a missing key as absent and an empty key as present.
- The sweep note only adds a note to a row; it never changes the row's class, rule or evidence (`classify` in `src/superclaude/cli/sweep/classify.py`, the block that appends the invalid-contract note), and this change must not alter that.
- Edit only the three files named in the tasks. Never stage anything under `.claude/`.
- Python runs through UV only (`uv run pytest ...`, `uv run ruff check ...`).
Start sha: f3a69d80003439d8c76ea75f229135352bf183d8
Diff against the start snapshot:
```diff
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -32,6 +32,7 @@
 (line 33, unchanged: the WC-4 heading bullet)
   (line 34, unchanged: the bullet "The worker fields are top-level keys: `worker_contract_version` ...")
+  - Which keys a contract carries depends on its status. A `partial`, `failed` or `blocked` contract writes all seven keys, with `blocked_question` and `reason` null or empty when they do not apply (a `blocked` contract must carry a non-empty `blocked_question`); only a `succeeded` contract may leave `blocked_question` and `reason` out, and the sweep flags any other missing key as an invalid contract.
   (old line 35, now line 36, unchanged: the bullet "`artifacts` leaves out paths git ignores ...")
```
(The context lines above are abbreviated; read the live file for them. The saved raw diff of this task has no other hunk: exactly one line was added.)

Codegraph context
index_state: fresh
checked_at: 2026-12-22T02:31:35Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1155
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1155
call codegraph only when index_state: fresh, never to widen scope
Check logs the orchestrator saved (evidence files, cite as ./artifacts/<file>:<line>; package root /home/coder/workspaces/worktrees/IronClaude/issue-1155/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022551): artifacts/t3-checks.log (the pytest run, `make verify-sync` before and after `make sync-dev`, and `git status --short` output). `make verify-sync` first failed with every skill, agent and command of the local `.claude/` mirror reported MISSING, because the mirror had never been synced in this fresh worktree (an environment state, not caused by this diff); `make sync-dev` was run as the environment fix and `make verify-sync` then passed. The mirror is gitignored.
Dependents of the changed text not in the diff: `tests/skills/test_worker_contract.py` (:186 pins a fragment of the bullet at :34), `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_confirmation_channels.py`.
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
