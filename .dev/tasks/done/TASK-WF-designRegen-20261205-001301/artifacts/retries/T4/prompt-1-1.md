e63a530ea7815699ebb044d820ee081bf82e897b
Review one task for spec compliance.

Task brief: ## Task 4: Add the O9 row to the standing-orders test list

Depends on: Task 3

Edit `tests/skills/test_worker_contract.py`. The test pins the standing orders as exactly eight: `STANDING_ORDERS` (lines 4485 to 4568), the count assert with the message "eight order bullets" at line 4584, the zip with `strict=True` at lines 4583 to 4588, and the parametrized deletion tests at lines 4601 to 4618 (`test_deleting_one_key_phrase_fails_only_its_order` and `test_deleting_one_limit_fails_only_its_order`). Append a ninth row `("O9", "2026-12-04", <key phrase from the O9 bullet>, (<limit clauses from the O9 bullet, one of which is the O9 bullet's own words that name the line 446 consent clause of the Post-merge finish duty>,))` in the same shape as the other rows, with the key phrase and limits written by Task 3, and change the message "eight order bullets" to "nine order bullets". That limit is a paraphrase, because the clause's own text also occurs on line 446 (B1); it occurs only in the O9 bullet and is not a substring of the O9 key phrase.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, including `test_the_standing_orders_list_pins_each_order_with_its_date_and_key_phrase` and the O9 cases of `test_deleting_one_key_phrase_fails_only_its_order` and `test_deleting_one_limit_fails_only_its_order`.
- The count assert reads "nine order bullets" and the tuple has nine rows in the order O1 to O9.
- The O9 row's limits include the words of the O9 bullet that name the line 446 clause, and the O9 case of `test_deleting_one_limit_fails_only_its_order` for that limit passes (B1).
- `make lint` passes.

AC ids in source order: T4.AC1, T4.AC2, T4.AC3, T4.AC4
Global constraints: ## Constraints

- Owner decision of 2026-12-04 (section 0 of the source wins over every later section, and "Revision 1" at the end of the source adds the corrections of the failed first review): a standing order, no separate yes per terminal. Release happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending. Every other closeout result keeps the terminal. The coordinator tells the owner afterwards in one line per pull request.
- The owner's word was "closes". The plan reads it as Orca's release operation (reread, release once, readback), never the terminal close command. No task may add the close command, stop or abandon. If the owner meant the close command, this plan must be revised before it is run.
- Issue 1209 (the closeout command itself closes the terminal) owns the closeout side. This plan must not edit `src/superclaude/commands/closeout.md` or `src/superclaude/skills/sc-closeout-protocol/`. This plan owns only the coordinator side: the two new sub-bullets, the line 446 clauses, the Never entry, the O9 order, the tests and the design document.
- Only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and `docs/designs/issue-closeout-coordinator-route.md` are edited, plus evidence files under `./artifacts/`. Nothing under `.claude/` is touched; `core/` is not synced there.
- Each new contract sub-bullet is one line, indented two spaces, because `_post_merge_block()` in `tests/skills/test_worker_contract.py` ends the block at the next line that starts with `- **` at column 0. The block must not contain the text "terminal send", and `continue.md` must keep occurring exactly once.
- Installed Orca release syntax is not verified. The contract names the operation by role and tells the coordinator to read the installed help; no task writes an Orca command line into the contract or a test.
- Commands use UV: `uv run pytest ...`, `make lint`, `make verify-sync`.
Start sha: e63a530ea7815699ebb044d820ee081bf82e897b
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 9d429f5d4..73a5e64f3 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -4565,6 +4565,18 @@ STANDING_ORDERS = (
             "each `/sc:workflow` run still regenerates at most once",
         ),
     ),
+    (
+        "O9",
+        "2026-12-04",
+        "ends the finished worker's terminal by Orca's release operation",
+        (
+            "with a merged pull request and no hand-back pending",
+            "no separate yes for each terminal",
+            "it never uses the terminal close command",
+            "any other closeout result leaves the terminal as it is",
+            "the exception named in the opening sentence of the Post-merge finish duty",
+        ),
+    ),
 )
 
 # One row per pinned limit clause, for the one-deletion-per-clause tests.
@@ -4581,7 +4593,7 @@ def _standing_orders(text: str) -> str:
 def _check_standing_orders(text: str) -> None:
     section = _standing_orders(text)
     bullets = [ln for ln in section.splitlines() if ln.startswith("- ")]
-    assert len(bullets) == len(STANDING_ORDERS), "eight order bullets"
+    assert len(bullets) == len(STANDING_ORDERS), "nine order bullets"
     for bullet, (oid, date, phrase, limits) in zip(
         bullets, STANDING_ORDERS, strict=True
     ):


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
