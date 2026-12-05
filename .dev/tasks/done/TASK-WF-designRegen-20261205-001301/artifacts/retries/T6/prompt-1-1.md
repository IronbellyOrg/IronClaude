8793e2ef340dca9255230054a139f0615a5b1f5c
Review one task for spec compliance.

Task brief: ## Task 6: Extend the phrase and order tables for the settlement step

Depends on: Task 1, Task 2, Task 3

Edit `tests/skills/test_worker_contract.py`. Add `**Terminal settlement.**` then `**Terminal accounting.**` as the first two entries of `_PM_ORDER` (line 5239) so the order test proves they sit before the Cleanup phrases. Add new keys to `_PM_PHRASES` (line 5248), each phrase copied from the final contract text of Tasks 1 to 3 and each occurring in `_post_merge_block()` (the O9 bullet is outside that block, so its wording is pinned by Task 4, not here): `settlement_scope` (the three conditions and "without asking", "tells the owner afterwards", never ends a terminal by stop, abandon or terminal close, the adoption row and its `by-dispatch` pointer, never the wake loop over open handoffs, one issue can have several recorded Dispatches, `identity-uncertain` never released), `settlement_marks` (the three marks, the six code tokens, "`person-declined` and `person-kept` are set only when the person's own message orders" (N1), one settlement mark at a time across pull requests, `waiting-on-person` carrying `other-run` or `shared-handle`, `retainedReason` never required or written, a row Orca shows `retained` gets `terminal-retained` with `not-releasable` (M2)), `settlement_not_done` (the keep-on-any-other-result sentence, replacement by a later done closeout), `settlement_row` (complete read, `runId` bound Run, `reclaimable` with `release`, no other row on its terminal handle active or newer, no open S14 ask, zero or several rows release nothing, the pair never shows done, never binds to another Run), `settlement_standing_order` (the wording "standing order of 2026-12-04", no question, before and independent of the cleanup question), `settlement_release` (reads the list again, once per Dispatch, only `released` writes `terminal-released`, never retried in a loop, interruption rule, the person's order is itself the authority and reopens kept marks, an order after the worktree was deleted) and `settlement_accounting` (the six accounting phrases of Task 2, including "a "no" to cleanup never stops a release" (M5)). Existing parametrized tests `test_post_merge_phrase_deletion_is_detected` and `test_post_merge_finish_states_every_rule` read these tables, so no new test function is needed here.

Acceptance criteria:
- Every new phrase occurs in `_post_merge_block()` and deleting any one of them is detected by `test_post_merge_phrase_deletion_is_detected`.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, and `make lint` passes.

AC ids in source order: T6.AC1, T6.AC2
Global constraints: ## Constraints

- Owner decision of 2026-12-04 (section 0 of the source wins over every later section, and "Revision 1" at the end of the source adds the corrections of the failed first review): a standing order, no separate yes per terminal. Release happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending. Every other closeout result keeps the terminal. The coordinator tells the owner afterwards in one line per pull request.
- The owner's word was "closes". The plan reads it as Orca's release operation (reread, release once, readback), never the terminal close command. No task may add the close command, stop or abandon. If the owner meant the close command, this plan must be revised before it is run.
- Issue 1209 (the closeout command itself closes the terminal) owns the closeout side. This plan must not edit `src/superclaude/commands/closeout.md` or `src/superclaude/skills/sc-closeout-protocol/`. This plan owns only the coordinator side: the two new sub-bullets, the line 446 clauses, the Never entry, the O9 order, the tests and the design document.
- Only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and `docs/designs/issue-closeout-coordinator-route.md` are edited, plus evidence files under `./artifacts/`. Nothing under `.claude/` is touched; `core/` is not synced there.
- Each new contract sub-bullet is one line, indented two spaces, because `_post_merge_block()` in `tests/skills/test_worker_contract.py` ends the block at the next line that starts with `- **` at column 0. The block must not contain the text "terminal send", and `continue.md` must keep occurring exactly once.
- Installed Orca release syntax is not verified. The contract names the operation by role and tells the coordinator to read the installed help; no task writes an Orca command line into the contract or a test.
- Commands use UV: `uv run pytest ...`, `make lint`, `make verify-sync`.
Start sha: 8793e2ef340dca9255230054a139f0615a5b1f5c
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 73a5e64f3..3457282b3 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -5249,6 +5249,8 @@ def _post_merge_block() -> str:
 
 
 _PM_ORDER = (
+    "**Terminal settlement.**",
+    "**Terminal accounting.**",
     "the Lessons comment or no reusable lesson",
     "is not pinned in Orca",
     "`/sc:worktrees list` for that worktree",
@@ -5328,6 +5330,65 @@ _PM_PHRASES = {
         "never `prune`, never another flag",
         "A `left_open` result asks nothing about cleanup and sets no cleanup-pending mark",
     ],
+    "settlement_scope": [
+        "the owner's standing order of 2026-12-04",
+        "without asking, and tells the owner afterwards in one line per pull request",
+        "It happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending",
+        "The coordinator never ends a terminal by stop, abandon or terminal close",
+        "The Dispatch ids are those of the adoption row and its `by-dispatch` pointer, never the wake loop over open handoffs",
+        "one issue can have several recorded Dispatches",
+        "gets `terminal-retained` with `identity-uncertain` and is never released",
+    ],
+    "settlement_marks": [
+        "The marks are `terminal-pending`, `terminal-released` and `terminal-retained`",
+        "there is one settlement mark per Dispatch at a time across pull requests",
+        "`terminal-pending` has the states `waiting` and `waiting-on-person` only",
+        "a `waiting-on-person` mark carries the reason `other-run` or `shared-handle`",
+        "exactly one of the six codes `person-declined`, `person-kept`, `handback-open`, `not-releasable`, `release-failed`, `identity-uncertain`",
+        "`person-declined` and `person-kept` are set only when the person's own message orders",
+        "Orca's `retainedReason` is read and reported and never required or written",
+        "a row Orca shows `retained` gets `terminal-retained` with `not-releasable`",
+    ],
+    "settlement_not_done": [
+        "`unclear`, `no_verdict`, `reopened`",
+        "or any other result that is not done, the coordinator keeps the terminal and records `terminal-retained` with `handback-open`",
+        "a later done closeout for the same Dispatch replaces a `handback-open` mark with `terminal-pending` in state `waiting`",
+    ],
+    "settlement_row": [
+        "reads the bound Run's worker list once to the last page",
+        "a read is complete only when the rows collected equal the page total and nothing changed while reading",
+        "an incomplete read changes nothing and is never reported as all accounted",
+        "its `runId` is the bound Run",
+        "`terminalState` is `reclaimable`, `projection.nextAction.kind` is `release`",
+        "no other row on its terminal handle is active or newer",
+        "no S14 terminal ask is open for that terminal",
+        "zero rows, or more than one for a Dispatch, release nothing",
+        "The reclaimable-plus-release pair never shows the work is done",
+        "the coordinator never binds to another Run",
+    ],
+    "settlement_standing_order": [
+        "standing order of 2026-12-04",
+        "The release asks the person nothing",
+        "before and independent of the cleanup question",
+    ],
+    "settlement_release": [
+        "the coordinator reads the list again, runs the release operation once per Dispatch and reads the list again",
+        "only a row showing `released` writes `terminal-released`",
+        "is never retried in a loop and never holds the cleanup question",
+        "A row already `released` gets `terminal-released` with the note observed released",
+        "After an interruption the coordinator reads first and never releases a row twice",
+        "it is itself the authority to release",
+        "reopens `release-failed`, `person-declined`, `person-kept` and `not-releasable`",
+        "An order that arrives after the worktree was deleted releases only when the row is still found by Dispatch id and is releasable",
+    ],
+    "settlement_accounting": [
+        "tells the owner only when unexplained is not zero",
+        "touches none of them",
+        "zero unexplained is measured on the first set only",
+        "does not clear rows that already exist",
+        "deleting the worktree removes the workspace it uses",
+        'a "no" to cleanup never stops a release',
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
