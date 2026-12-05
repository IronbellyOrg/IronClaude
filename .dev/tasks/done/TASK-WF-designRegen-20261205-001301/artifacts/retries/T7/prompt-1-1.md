626d28adda38b3c2dc301b1ec7b16556e570f57a
Review one task for spec compliance.

Task brief: ## Task 7: Add mutations and walkthrough cases for the standing order

Depends on: Task 6

Edit `tests/skills/test_worker_contract.py`. Add rows to `_PM_MUTATIONS` (line 5413), each with an `old` text that occurs in the block and a replacement that must make the check fail: dropping each of the three conditions in turn (merged pull request, no hand-back pending, closeout verdict done), each as its own row with its own `old` text; a row whose `old` text is the keep-on-any-other-result sentence and whose replacement makes `unclear` and `partial` release; a row whose `old` text is the no-question wording and whose replacement makes the release ask a question; "only a row showing `released` writes `terminal-released`" replaced by "a success return writes `terminal-released`"; "never ends a terminal by stop, abandon or terminal close" replaced by "ends a terminal by stop when release fails"; "is never retried in a loop and never holds the cleanup question" replaced by "is retried at each wake and holds the cleanup question"; the one-mark-per-Dispatch sentence replaced by "marks are keyed by issue"; "the coordinator never binds to another Run" replaced by "the coordinator binds to that Run"; the no-other-row-on-the-handle phrase, the no-open-S14-ask phrase, the replacement-by-a-later-closeout phrase, the interruption phrase and the phrase "a row Orca shows `retained` gets `terminal-retained` with `not-releasable`" (M2) each deleted; "before and independent of the cleanup question" replaced by "after the cleanup question". Add cases to `_PM_WALKTHROUGH` (line 5475), each relying on phrases of Task 6: a done closeout with a merged pull request releases after a readback; `left_open` or a hand-back round keeps with `handback-open`; `partial` or `stopped` keeps with `not-releasable`; an unclear closeout keeps; a crash after the release never releases twice; a row in another Run after a restart waits; a shared terminal handle waits; an open S14 ask waits; several Dispatches are each handled; a row with no recorded Dispatch is reported and never released; a finished level `none` worker is counted and never touched; the person's own message orders the terminal kept: `terminal-retained` with `person-kept`, not released by the standing order (M4); the owner's order reopens a `release-failed` mark and releases once.

Acceptance criteria:
- `test_post_merge_mutations_fail` and `test_walkthrough_cases_are_covered_by_phrases` pass with the new rows, and each new mutation fails the check when applied (the existing mutation test already asserts this).
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, and `make lint` passes.

AC ids in source order: T7.AC1, T7.AC2
Global constraints: ## Constraints

- Owner decision of 2026-12-04 (section 0 of the source wins over every later section, and "Revision 1" at the end of the source adds the corrections of the failed first review): a standing order, no separate yes per terminal. Release happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending. Every other closeout result keeps the terminal. The coordinator tells the owner afterwards in one line per pull request.
- The owner's word was "closes". The plan reads it as Orca's release operation (reread, release once, readback), never the terminal close command. No task may add the close command, stop or abandon. If the owner meant the close command, this plan must be revised before it is run.
- Issue 1209 (the closeout command itself closes the terminal) owns the closeout side. This plan must not edit `src/superclaude/commands/closeout.md` or `src/superclaude/skills/sc-closeout-protocol/`. This plan owns only the coordinator side: the two new sub-bullets, the line 446 clauses, the Never entry, the O9 order, the tests and the design document.
- Only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and `docs/designs/issue-closeout-coordinator-route.md` are edited, plus evidence files under `./artifacts/`. Nothing under `.claude/` is touched; `core/` is not synced there.
- Each new contract sub-bullet is one line, indented two spaces, because `_post_merge_block()` in `tests/skills/test_worker_contract.py` ends the block at the next line that starts with `- **` at column 0. The block must not contain the text "terminal send", and `continue.md` must keep occurring exactly once.
- Installed Orca release syntax is not verified. The contract names the operation by role and tells the coordinator to read the installed help; no task writes an Orca command line into the contract or a test.
- Commands use UV: `uv run pytest ...`, `make lint`, `make verify-sync`.
Start sha: 626d28adda38b3c2dc301b1ec7b16556e570f57a
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 3457282b3..9e70205af 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -5531,6 +5531,54 @@ _PM_MUTATIONS = [
     ("sets a cleanup-pending mark in the run note and", ""),
     ("it tells the person what to do", ""),
     ("at least one check", "zero checks"),
+    # the standing order of 2026-12-04: each of the three conditions, the keep rule
+    # and the release steps must fail the check when they are weakened
+    ("the closeout issue item is `closed_now` or `already_closed`, ", ""),
+    (", the pull request is merged", ""),
+    (", and no hand-back is pending", ""),
+    (
+        "`partial`, `stopped`, `unclear`, `no_verdict`, `reopened`, an escalated item "
+        "or any other result that is not done, the coordinator keeps the terminal",
+        "`no_verdict` or `reopened`, the coordinator keeps the terminal, and on "
+        "`partial` or `unclear` it releases the terminal",
+    ),
+    ("The release asks the person nothing", "The release asks the person first"),
+    (
+        "only a row showing `released` writes `terminal-released`",
+        "a success return writes `terminal-released`",
+    ),
+    (
+        "The coordinator never ends a terminal by stop, abandon or terminal close",
+        "The coordinator ends a terminal by stop when release fails",
+    ),
+    (
+        "is never retried in a loop and never holds the cleanup question",
+        "is retried at each wake and holds the cleanup question",
+    ),
+    (
+        "there is one settlement mark per Dispatch at a time across pull requests",
+        "marks are keyed by issue",
+    ),
+    ("the coordinator never binds to another Run", "the coordinator binds to that Run"),
+    ("no other row on its terminal handle is active or newer", ""),
+    ("no S14 terminal ask is open for that terminal", ""),
+    (
+        "a later done closeout for the same Dispatch replaces a `handback-open` mark "
+        "with `terminal-pending` in state `waiting`",
+        "",
+    ),
+    (
+        "After an interruption the coordinator reads first and never releases a row twice",
+        "",
+    ),
+    (
+        "a row Orca shows `retained` gets `terminal-retained` with `not-releasable`",
+        "",
+    ),
+    (
+        "before and independent of the cleanup question",
+        "after the cleanup question",
+    ),
 ]
 
 
@@ -5592,6 +5640,59 @@ _PM_WALKTHROUGH = {
         "It then runs exactly `/sc:worktrees retire <worktree> --apply`",
     ],
     "a yes for one worktree never covers another": ["for that exact worktree"],
+    "a done closeout with a merged pull request releases after a readback": [
+        "the pull request is merged",
+        "the coordinator reads the list again, runs the release operation once per Dispatch and reads the list again",
+        "only a row showing `released` writes `terminal-released`",
+    ],
+    "left_open or a hand-back round keeps with handback-open": [
+        "or any other result that is not done, the coordinator keeps the terminal and records `terminal-retained` with `handback-open`",
+        "(a hand-back instruction, a stop line or `left_open`)",
+    ],
+    "partial or stopped keeps with not-releasable": [
+        "`partial`, `stopped`, `unclear`",
+        "or `not-releasable` (the rest)",
+    ],
+    "an unclear closeout keeps the terminal": [
+        "`unclear`, `no_verdict`, `reopened`",
+        "the coordinator keeps the terminal",
+    ],
+    "a crash after the release never releases twice": [
+        "After an interruption the coordinator reads first and never releases a row twice",
+    ],
+    "a row in another Run after a restart waits": [
+        "its `runId` is the bound Run",
+        "the coordinator never binds to another Run",
+        "a `waiting-on-person` mark carries the reason `other-run` or `shared-handle`",
+    ],
+    "a shared terminal handle waits": [
+        "no other row on its terminal handle is active or newer",
+        "`shared-handle`",
+    ],
+    "an open S14 ask waits": [
+        "no S14 terminal ask is open for that terminal",
+        "(an open ask keeps the mark `waiting`)",
+    ],
+    "several Dispatches are each handled": [
+        "one issue can have several recorded Dispatches",
+        "runs the release operation once per Dispatch",
+    ],
+    "a row with no recorded Dispatch is reported and never released": [
+        "gets `terminal-retained` with `identity-uncertain` and is never released",
+    ],
+    "a finished level none worker is counted and never touched": [
+        "finished level `none` workers",
+        "touches none of them",
+    ],
+    "the person's own message orders the terminal kept: `terminal-retained` with `person-kept`, not released by the standing order": [
+        "`person-declined` and `person-kept` are set only when the person's own message orders",
+        "the owner's standing order of 2026-12-04",
+    ],
+    "the owner's order reopens a release-failed mark and releases once": [
+        "reopens `release-failed`, `person-declined`, `person-kept` and `not-releasable`",
+        "it is itself the authority to release",
+        "the reread, release and readback run once for the named Dispatch",
+    ],
 }
 
 


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:59Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: this task changes no code symbol (markdown, test tables or a design document); Q2b ran on the Grep/Read floor and lists none.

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
