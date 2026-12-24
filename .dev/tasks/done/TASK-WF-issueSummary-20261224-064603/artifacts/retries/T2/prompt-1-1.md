e784ba67011933cb47af119caca7efa2fc3f8699
Review one task for spec compliance.

Task brief: ## Task 2: Give a refused answer no points

In `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py`, change `score_rows`. It re-reads each served reply with `_parse`, which has no checkout folder, so a reply that `check_reply` refused (for example `refused:missing-path:<path>`) can get full marks. When the row's `check` is not `ok`, score it as `score_call(gold, None)`; the pair stays among the valid (answered) cases. Say in the `score_call` docstring that `format_error` is also true for a reply the claim check refused. Add a test to `tests/skills/test_allowed_files_eval.py`. Source: "Give a refused answer no points, and keep it in the count of answered calls".

Acceptance criteria:
- A served row with `check` `refused:missing-path:x` and a reply that lists every gold file gives `found` 0 and every gold file missed, while `cases_valid` counts it and `invalid_count` does not.
- A served row with `check` `ok` scores as before; `summarize` and `cmd_score`, the callers of `score_rows`, need no change.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:1501

AC ids:
T2.AC1: A served row with `check` `refused:missing-path:x` and a reply that lists every gold file gives `found` 0 and every gold file missed, while `cases_valid` counts it and `invalid_count` does not.
T2.AC2: A served row with `check` `ok` scores as before; `summarize` and `cmd_score`, the callers of `score_rows`, need no change.
T2.AC3: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:1501
Global constraints: - Change code, text and tests only. Run no model eval, no `eval_allowed_files.py run` without `--dry-run`, and no other paid model call.
- The study folder `.dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407/` is read only: do not edit, re-lock or re-score anything in it. Its lock check failing after this change is expected.
- The three leftovers are in scope. Coordinator direction of 2026-12-24, word for word: "The three leftovers of issue 1616 are part of this work: do them without asking again. For the time limit of the list builder use 20 minutes (it took about 9 per issue in the test); on a timeout the claim goes on without the list and says so. The finished study of 1616 stays locked and unedited."
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`. Never edit or stage `.claude/`, never run `superclaude install` and never copy files into `~/.claude`.
- Do not change `src/superclaude/agents/issue-allowed-files.md` (its body is pinned by a hash) or `src/superclaude/skills/sc-issue-protocol/refs/allowed-files.md`.
Start sha: e784ba67011933cb47af119caca7efa2fc3f8699
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
index d0629a574..074d89e4f 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
@@ -207,7 +207,8 @@ def score_call(gold_entries: list, reply_entries: list | None) -> dict:
     ``missed`` holds the gold files the reply lacks, by the gold category; ``added`` holds
     the reply files the gold list lacks, by the category the model gave; ``recategorised``
     counts files both lists hold under different categories. ``reply_entries`` None is a
-    reply that did not parse: every gold file is missed and ``format_error`` is true.
+    reply that did not parse or that the claim check refused: every gold file is missed and
+    ``format_error`` is true.
     """
     gold = dict(_path_category(e) for e in gold_entries)
     result: dict = {
@@ -297,6 +298,7 @@ def score_rows(
     Returns the model ids in order of first appearance, the score of each valid
     (served) pair and, per model, how many pairs are INVALID by status. A pair whose
     highest attempt is not ``served``, or that has no row, is INVALID and never scored.
+    A served reply whose ``check`` is not ``ok`` counts as answered and finds nothing.
     """
     effective = effective_rows(rows, "candidate")
     models = list(
@@ -311,7 +313,8 @@ def score_rows(
             if row is None or status != "served":
                 invalid[model][status] = invalid[model].get(status, 0) + 1
                 continue
-            entries = _parse(read_reply(row))
+            # _parse has no checkout, so a refused reply (a missing path) would pass it
+            entries = _parse(read_reply(row)) if row["check"] == "ok" else None
             scores[model][case] = {
                 "row": row,
                 "score": score_call(gold[case], entries),
diff --git a/tests/skills/test_allowed_files_eval.py b/tests/skills/test_allowed_files_eval.py
index 1599e5482..d3b74adcb 100644
--- a/tests/skills/test_allowed_files_eval.py
+++ b/tests/skills/test_allowed_files_eval.py
@@ -215,6 +215,16 @@ def test_an_unparseable_reply_is_a_format_error_with_every_file_missed():
     assert sum(m["missed"].values()) == 3
 
 
+def test_a_reply_the_claim_check_refused_is_answered_and_finds_nothing():
+    rows = [row("m", "101", check="refused:missing-path:x")]
+    summary = ev.summarize(
+        rows, gold_dict(["101"]), {"m": PRICE}, ["101"], reader(perfect(rows))
+    )
+    m = summary["models"][0]
+    assert m["cases_valid"] == 1 and m["invalid_count"] == 0
+    assert m["found"] == 0 and sum(m["missed"].values()) == m["gold_total"] == 3
+
+
 def test_a_row_with_unknown_tokens_gives_the_model_an_unknown_total_cost():
     rows = [row("m", "101", tokens_in=None)]
     summary = ev.summarize(

Codegraph context
index_state: stale
checked_at: 2026-12-24T19:09:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1694
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1694
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: no dependent outside the touched files needs a change.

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
