a81761600ee65395c50ad491ea0ad757e0fbc31f
Review one task for spec compliance.

Task brief: ## Task 9: Record the paper accounting run under the standing order

Depends on: Task 7

Write `./artifacts/paper-run.md` in this package: the paper acceptance run of section 8 of the source, revised for the standing order, over a finished fixture Run. The rows are: issue A closed now with one Dispatch and a merged pull request (released by the standing order, readback `released`), issue B kept by the person's own order (`terminal-retained`, `person-kept`; its case is "the person's own message orders the terminal kept" (M4)), issue C `left_open` with a hand-back instruction written (`terminal-retained`, `handback-open`), issue D closed now with two Dispatches (both released by the standing order, no `asked` state), issue E closed now with another row active on the same handle (`terminal-pending`, `waiting-on-person`, `shared-handle`), issue F closed now with no recorded Dispatch and a row found by the Task title (`terminal-retained`, `identity-uncertain`, never released), and a finished level `none` worker with no issue (counted on the second line with its Dispatch id, untouched). The file ends with the totals per row class (released, retained per code, waiting, unexplained, outside the rule) and the sentence that the run proves nothing about what Orca does with a release. Each row names the walkthrough case of Task 7 that pins its rule.

Acceptance criteria:
- `./artifacts/paper-run.md` has seven rows, the totals line and the Orca sentence, shows zero unexplained for the first set, and names a Task 7 walkthrough case for every row, and issue B names the case "the person's own message orders the terminal kept" (M4).
- The seven rows and the totals are copied into the pull request description by the executor.

AC ids in source order: T9.AC1, T9.AC2
Global constraints: ## Constraints

- Owner decision of 2026-12-04 (section 0 of the source wins over every later section, and "Revision 1" at the end of the source adds the corrections of the failed first review): a standing order, no separate yes per terminal. Release happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending. Every other closeout result keeps the terminal. The coordinator tells the owner afterwards in one line per pull request.
- The owner's word was "closes". The plan reads it as Orca's release operation (reread, release once, readback), never the terminal close command. No task may add the close command, stop or abandon. If the owner meant the close command, this plan must be revised before it is run.
- Issue 1209 (the closeout command itself closes the terminal) owns the closeout side. This plan must not edit `src/superclaude/commands/closeout.md` or `src/superclaude/skills/sc-closeout-protocol/`. This plan owns only the coordinator side: the two new sub-bullets, the line 446 clauses, the Never entry, the O9 order, the tests and the design document.
- Only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and `docs/designs/issue-closeout-coordinator-route.md` are edited, plus evidence files under `./artifacts/`. Nothing under `.claude/` is touched; `core/` is not synced there.
- Each new contract sub-bullet is one line, indented two spaces, because `_post_merge_block()` in `tests/skills/test_worker_contract.py` ends the block at the next line that starts with `- **` at column 0. The block must not contain the text "terminal send", and `continue.md` must keep occurring exactly once.
- Installed Orca release syntax is not verified. The contract names the operation by role and tells the coordinator to read the installed help; no task writes an Orca command line into the contract or a test.
- Commands use UV: `uv run pytest ...`, `make lint`, `make verify-sync`.
Start sha: a81761600ee65395c50ad491ea0ad757e0fbc31f
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/artifacts/paper-run.md b/.dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/artifacts/paper-run.md
new file mode 100644
index 000000000..367b8e2e3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/artifacts/paper-run.md
@@ -0,0 +1,25 @@
+# Paper accounting run under the standing order of 2026-12-04 (issue 771)
+
+This is a paper run over an invented, finished fixture Run. Every id below is made up for this table. Each row names the walkthrough case of `tests/skills/test_worker_contract.py` (`_PM_WALKTHROUGH`) that pins its rule in the contract text of the Terminal settlement and Terminal accounting sub-bullets.
+
+| Row | Issue and situation | Outcome under the rule | Walkthrough case that pins it |
+|---|---|---|---|
+| A | Issue A closed now, one Dispatch (d-A1), pull request merged, no hand-back pending | Released by the standing order; readback `released`; mark `terminal-released`; one line to the owner | a done closeout with a merged pull request releases after a readback |
+| B | Issue B closed now, merged, but the person's own message orders the terminal kept | `terminal-retained` with `person-kept`; not released by the standing order | the person's own message orders the terminal kept |
+| C | Issue C `left_open`, a hand-back instruction was written | `terminal-retained` with `handback-open`; nothing released | left_open or a hand-back round keeps with handback-open |
+| D | Issue D closed now, merged, two Dispatches (d-D1, d-D2) | Both released by the standing order, one release each; no `asked` state exists; two `terminal-released` marks | several Dispatches are each handled |
+| E | Issue E closed now, merged, another row is active on the same terminal handle | `terminal-pending` in state `waiting-on-person`, reason `shared-handle`; nothing released; returns to state `waiting` when the other row ends | a shared terminal handle waits |
+| F | Issue F closed now, merged, no recorded Dispatch; a row found by the Task title | Reported once; `terminal-retained` with `identity-uncertain`; never released | a row with no recorded Dispatch is reported and never released |
+| G | Finished level `none` worker with no issue (d-G1) | Counted on the second line with its Dispatch id; untouched | a finished level none worker is counted and never touched |
+
+Totals per row class (rows A to F are the first set, row G is the second line):
+
+- released: 3 Dispatches (issue A one, issue D two)
+- retained per code: `person-kept` 1, `handback-open` 1, `identity-uncertain` 1
+- waiting: 1 (`waiting-on-person`, `shared-handle`)
+- unexplained: 0 (measured on the first set only)
+- outside the rule: 1 (row G, second line, untouched)
+
+Zero unexplained for the first set means every reclaimable row of an issue that reached a done closeout holds a settlement mark. The owner is told only for the second line when a new Dispatch id enters it (here d-G1 on its first wake).
+
+This run proves nothing about what Orca does with a release: the installed release syntax and the live worker-list row fields were not read, and no release was run.


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:59Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: this task changes no code symbol (markdown, test tables or a design document); Q2b ran on the Grep/Read floor and lists none.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/artifacts/paper-run.md b/.dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/artifacts/paper-run.md
deleted file mode 100644
index 8392bd7f6..000000000
--- a/.dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/artifacts/paper-run.md
+++ /dev/null
@@ -1,25 +0,0 @@
-# Paper accounting run under the standing order of 2026-12-04 (issue 771)
-
-This is a paper run over an invented, finished fixture Run. Every id below is made up for this table. Each row names the walkthrough case of `tests/skills/test_worker_contract.py` (`_PM_WALKTHROUGH`) that pins its rule in the contract text of the Terminal settlement and Terminal accounting sub-bullets.
-
-| Row | Issue and situation | Outcome under the rule | Walkthrough case that pins it |
-|---|---|---|---|
-| A | Issue A closed now, one Dispatch (d-A1), pull request merged, no hand-back pending | Released by the standing order; readback `released`; mark `terminal-released`; one line to the owner | a done closeout with a merged pull request releases after a readback |
-| B | Issue B closed now, merged, but the person's own message orders the terminal kept | `terminal-retained` with `person-kept`; not released by the standing order | the person's own message orders the terminal kept |
-| C | Issue C `left_open`, a hand-back instruction was written | `terminal-retained` with `handback-open`; nothing released | left_open or a hand-back round keeps with handback-open |
-| D | Issue D closed now, merged, two Dispatches (d-D1, d-D2) | Both released by the standing order, one release each; no `asked` state exists; two `terminal-released` marks | several Dispatches are each handled |
-| E | Issue E closed now, merged, another row is active on the same terminal handle | `terminal-pending` in state `waiting`, reason `waiting-on-person` with `shared-handle`; nothing released; returns to `waiting` when the other row ends | a shared terminal handle waits |
-| F | Issue F closed now, merged, no recorded Dispatch; a row found by the Task title | Reported once; `terminal-retained` with `identity-uncertain`; never released | a row with no recorded Dispatch is reported and never released |
-| G | Finished level `none` worker with no issue (d-G1) | Counted on the second line with its Dispatch id; untouched | a finished level none worker is counted and never touched |
-
-Totals per row class (rows A to F are the first set, row G is the second line):
-
-- released: 3 Dispatches (issue A one, issue D two)
-- retained per code: `person-kept` 1, `handback-open` 1, `identity-uncertain` 1
-- waiting: 1 (`waiting-on-person`, `shared-handle`)
-- unexplained: 0 (measured on the first set only)
-- outside the rule: 1 (row G, second line, untouched)
-
-Zero unexplained for the first set means every reclaimable row of an issue that reached a done closeout holds a settlement mark. The owner is told only for the second line when a new Dispatch id enters it (here d-G1 on its first wake).
-
-This run proves nothing about what Orca does with a release: the installed release syntax and the live worker-list row fields were not read, and no release was run.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T9.AC1 at=artifacts/paper-run.md:11 anchor=src/superclaude/core/WORKER-CONTRACT.md:452 ("`terminal-pending` has the states `waiting` and `waiting-on-person` only; a `waiting-on-person` mark carries the reason `other-run` or `shared-handle`") chk=amiss:n,false:y,harm:n,constraint:n family=state-reason-mixup fix=in row E write "`terminal-pending` in state `waiting-on-person`, reason `shared-handle`" and drop "in state `waiting`, reason `waiting-on-person`" first=A1 origin=new: row E says the mark is in state `waiting` with reason `waiting-on-person`; the contract makes `waiting-on-person` the state and `shared-handle` the only reason.
Saved-probe re-check hit locations (may be empty): state-reason-mixup (probe-1-1):
11:| E | Issue E closed now, merged, another row is active on the same terminal handle | `terminal-pending` in state `waiting-on-person`, reason `shared-handle`; nothing released; returns to state `waiting` when the other row ends | a shared terminal handle wa
19:- waiting: 1 (`waiting-on-person`, `shared-handle`)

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
