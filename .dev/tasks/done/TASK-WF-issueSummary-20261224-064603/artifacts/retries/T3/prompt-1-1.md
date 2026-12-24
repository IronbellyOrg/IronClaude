2daca54c775f254bd13983699b8544911a07bb38
Review one task for spec compliance.

Task brief: ## Task 3: Refuse practice-run rows everywhere they are read

Depends on: Task 2

In `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py`, a row written with `--shared-log` has `isolated: false` and must never count. A row without an `isolated` value is treated the same way. Change three places: `accepted` (so `plan_pairs` does not skip a pair for such a row and numbers the new attempt after it), `score_rows` (the pair is not scored and is counted in `invalid` as `practice`) and `build_gold` (refuses `gold-practice:<case>` when the latest gold row of a case is such a row). Do not filter the rows out in `effective_rows`, because attempt numbers come from it. Update the module docstring where it describes `--shared-log` and which pairs get a new attempt. In `tests/skills/test_allowed_files_eval.py`, give the `row()` helper `isolated=True` by default, move the tests that expect a shared-log row to count or to be skipped to isolated mode (`shared_log=False`), and add the new tests. Source: "Refuse rows with `isolated: false` when gold lists are built, rows are scored or a call is skipped as done".

Acceptance criteria:
- A test for each of the three places fails without the change: the gold build refuses with `gold-practice:<case>`, the score counts `practice` and scores nothing, and the next run plans the pair again with the next attempt number. F2: each is checked with `isolated: false` and with no `isolated` field.
- `uv run pytest tests/skills/test_allowed_files_eval.py` passes.
- Running `verify --stage inputs` of the changed script, read only, on the study work directory `.dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval` prints `refused:frozen-changed:` and exits 1 (expected); the command, output and exit code are saved to `./artifacts/t3-lock-check.log`, and `git status --short` shows no change under that study folder.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:1501

AC ids:
T3.AC1: A test for each of the three places fails without the change: the gold build refuses with `gold-practice:<case>`, the score counts `practice` and scores nothing, and the next run plans the pair again with the next attempt number. F2: each is checked with `isolated: false` and with no `isolated` field.
T3.AC2: `uv run pytest tests/skills/test_allowed_files_eval.py` passes.
T3.AC3: Running `verify --stage inputs` of the changed script, read only, on the study work directory `.dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval` prints `refused:frozen-changed:` and exits 1 (expected); the command, output and exit code are saved to `./artifacts/t3-lock-check.log`, and `git status --short` shows no change under that study folder.
T3.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:1501
Global constraints: - Change code, text and tests only. Run no model eval, no `eval_allowed_files.py run` without `--dry-run`, and no other paid model call.
- The study folder `.dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407/` is read only: do not edit, re-lock or re-score anything in it. Its lock check failing after this change is expected.
- The three leftovers are in scope. Coordinator direction of 2026-12-24, word for word: "The three leftovers of issue 1616 are part of this work: do them without asking again. For the time limit of the list builder use 20 minutes (it took about 9 per issue in the test); on a timeout the claim goes on without the list and says so. The finished study of 1616 stays locked and unedited."
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`. Never edit or stage `.claude/`, never run `superclaude install` and never copy files into `~/.claude`.
- Do not change `src/superclaude/agents/issue-allowed-files.md` (its body is pinned by a hash) or `src/superclaude/skills/sc-issue-protocol/refs/allowed-files.md`.
Start sha: 2daca54c775f254bd13983699b8544911a07bb38
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064603/artifacts/t3-lock-check.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064603/artifacts/t3-lock-check.log
new file mode 100644
index 000000000..cee47936a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064603/artifacts/t3-lock-check.log
@@ -0,0 +1,5 @@
+argv: uv run python src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py verify --work-dir .dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval --stage inputs
+refused:frozen-changed:scripts/eval_allowed_files.py
+exit code: 1
+argv: git status --short -- .dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407
+(end of status output)
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
index 074d89e4f..0749fa4a2 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
@@ -50,7 +50,9 @@ Usage:
         ``replies/``. Status follows the gateway attribution rule (``attribute``). A
         pair is skipped when its highest-attempt row is ``served`` and, for role gold,
         its ``check`` is ``ok``; a candidate reply that the list checker refuses is an
-        accuracy result and is never retried. A gold row counts only when its isolated
+        accuracy result and is never retried. A ``--shared-log`` row (``isolated`` not
+        true) never counts: its pair is not skipped, not scored and not built into a
+        gold list. A gold row counts only when its isolated
         log shows the expected Opus model on every answer (a tier id can be answered by
         another model of its tier). ``--dry-run`` prints the proxy plan and each command
         and writes nothing. ``--probe`` makes one call for ``--model`` (``--expect`` is
@@ -281,6 +283,11 @@ def effective_rows(rows: list[dict], role: str) -> dict[tuple[str, str], dict]:
     return best
 
 
+def _practice(row: dict) -> bool:
+    """A row not made through its own proxy (``--shared-log``): it never counts."""
+    return row.get("isolated") is not True
+
+
 def _parse(text: str | None) -> list | None:
     if text is None:
         return None
@@ -309,8 +316,11 @@ def score_rows(
     for model in models:
         for case in case_ids:
             row = effective.get((model, case))
-            status = row["status"] if row else "missing"
-            if row is None or status != "served":
+            if row is None:
+                status = "missing"
+            else:
+                status = "practice" if _practice(row) else row["status"]
+            if status != "served":
                 invalid[model][status] = invalid[model].get(status, 0) + 1
                 continue
             # _parse has no checkout, so a refused reply (a missing path) would pass it
@@ -459,6 +469,8 @@ def build_gold(work_dir: Path) -> dict:
         row = latest.get(case)
         if row is None:
             raise EvalRefusal(f"gold-missing:{case}")
+        if _practice(row):
+            raise EvalRefusal(f"gold-practice:{case}")
         if row["status"] != "served":
             raise EvalRefusal(f"gold-not-served:{case}")
         if row["check"] != "ok":
@@ -1108,9 +1120,13 @@ def attributed_call(
 
 
 def accepted(row: dict | None, role: str) -> bool:
-    """A pair is skipped only for a served row (and, for gold, a checked reply)."""
+    """A pair is skipped only for a served row of its own proxy (and, for gold, a checked
+    reply)."""
     return bool(
-        row and row["status"] == "served" and (role != "gold" or row["check"] == "ok")
+        row
+        and not _practice(row)
+        and row["status"] == "served"
+        and (role != "gold" or row["check"] == "ok")
     )
 
 
diff --git a/tests/skills/test_allowed_files_eval.py b/tests/skills/test_allowed_files_eval.py
index d3b74adcb..86d96a78f 100644
--- a/tests/skills/test_allowed_files_eval.py
+++ b/tests/skills/test_allowed_files_eval.py
@@ -146,12 +146,22 @@ def row(model, case, attempt=1, status="served", check="ok", seconds=10.0, **ext
         "tokens_cached": 0,
         "tokens_out": 100_000,
         "client_cost": None,
+        "isolated": True,
         "reply": f"replies/{model}-{case}-{attempt}.md",
     }
     base.update(extra)
     return base
 
 
+def as_practice(made: dict, missing: bool) -> dict:
+    """The row as a ``--shared-log`` run leaves it, or one that lost the field."""
+    if missing:
+        del made["isolated"]
+    else:
+        made["isolated"] = False
+    return made
+
+
 def reader(texts):
     return lambda r: texts.get(r["reply"])
 
@@ -553,6 +563,35 @@ def test_build_gold_refuses_and_names_the_case(tmp_path, rows, code):
     assert not (work / "gold.json").exists()
 
 
+@pytest.mark.parametrize("missing", [False, True])
+def test_build_gold_refuses_a_practice_row(tmp_path, missing):
+    rows = [as_practice(gold_row("101"), missing), gold_row("102")]
+    texts = {r["reply"].removeprefix("replies/"): table(GOLD_ROWS) for r in rows}
+    work = gold_work(tmp_path, rows, texts)
+    with pytest.raises(ev.EvalRefusal) as caught:
+        ev.build_gold(work)
+    assert caught.value.code == "gold-practice:101"
+    assert not (work / "gold.json").exists()
+
+
+@pytest.mark.parametrize("missing", [False, True])
+def test_a_practice_row_is_counted_as_practice_and_never_scored(missing):
+    rows = [as_practice(row("m", "101"), missing)]
+    models, scores, invalid = ev.score_rows(
+        rows, gold_dict(["101"]), ["101"], reader(perfect(rows))
+    )
+    assert scores == {"m": {}} and invalid == {"m": {"practice": 1}}
+
+
+@pytest.mark.parametrize("missing", [False, True])
+def test_a_practice_row_does_not_stop_the_next_real_call(tmp_path, missing):
+    env = run_env(tmp_path, cases=("101",))
+    made = as_practice(row("m1", "101", 1), missing)
+    (env["work"] / "calls.jsonl").write_text(json.dumps(made) + "\n")
+    pairs = ev.plan_pairs(env["work"], "candidate", None, None)
+    assert [(m["picker_id"], c["number"], n) for m, c, n in pairs] == [("m1", 101, 2)]
+
+
 def test_build_gold_refuses_an_effective_reply_the_checker_cannot_parse(tmp_path):
     rows = [gold_row("101"), gold_row("102")]
     texts = {
@@ -827,59 +866,65 @@ def test_a_missing_log_or_a_window_without_a_matching_line_is_unknown(tmp_path):
 
 
 def test_a_nonzero_exit_or_unreadable_output_is_unserved_and_the_next_run_retries(
-    tmp_path,
+    tmp_path, monkeypatch
 ):
     env = run_env(tmp_path, cases=("101",))
-    rows, _ = go(env, fake=FakeModel(env["log"], served_for("m1", "n1"), rc=1))
+    log = FakeProxies(monkeypatch).holder
+    rows, _ = iso_go(env, fake=FakeModel(log, served_for("m1", "n1"), rc=1))
     assert (rows[0]["status"], rows[0]["check"], rows[0]["attempt"]) == (
         "unserved",
         "none",
         1,
     )
-    rows, _ = go(
-        env, fake=FakeModel(env["log"], served_for("m1", "n1"), stdout="not json")
+    # the fake proxy wants a new log per call; a real one refuses an old log too
+    rows, _ = iso_go(
+        env, fake=FakeModel(log, served_for("m1", "n1"), stdout="not json")
     )
     assert (rows[0]["status"], rows[0]["attempt"]) == ("unserved", 2)
-    rows, _ = go(env, fake=FakeModel(env["log"], served_for("m1", "n1")))
+    rows, _ = iso_go(env, fake=FakeModel(log, served_for("m1", "n1")))
     assert (rows[0]["status"], rows[0]["attempt"]) == ("served", 3)
-    rows, fake = go(env)
+    rows, fake = iso_go(env)
     assert rows == [] and fake.calls == []  # a served row is accepted
 
 
-def test_a_served_gold_reply_the_checker_refuses_gets_a_new_attempt(tmp_path):
+def test_a_served_gold_reply_the_checker_refuses_gets_a_new_attempt(
+    tmp_path, monkeypatch
+):
     env = run_env(tmp_path, cases=("101",))
+    log = FakeProxies(monkeypatch).holder
 
     def make(reply):
         lines = lambda argv: tier_lines("tier1a", "opus-native")  # noqa: E731
-        return FakeModel(env["log"], lines, reply=reply)
+        return FakeModel(log, lines, reply=reply)
 
-    rows, _ = go(env, role="gold", fake=make(BAD_REPLY))
+    rows, _ = iso_go(env, role="gold", fake=make(BAD_REPLY))
     assert (rows[0]["status"], rows[0]["check"]) == (
         "served",
         "refused:missing-path:plugins/gone.py",
     )
-    rows, _ = go(env, role="gold", fake=make(OK_REPLY))
+    rows, _ = iso_go(env, role="gold", fake=make(OK_REPLY))
     assert (rows[0]["attempt"], rows[0]["check"]) == (2, "ok")
-    rows, fake = go(env, role="gold")
+    rows, fake = iso_go(env, role="gold")
     assert rows == [] and fake.calls == []
 
 
-def test_a_served_candidate_reply_the_checker_refuses_is_never_retried(tmp_path):
+def test_a_served_candidate_reply_the_checker_refuses_is_never_retried(
+    tmp_path, monkeypatch
+):
     env = run_env(tmp_path, cases=("101",))
-    rows, _ = go(
-        env, fake=FakeModel(env["log"], served_for("m1", "n1"), reply=BAD_REPLY)
-    )
+    log = FakeProxies(monkeypatch).holder
+    rows, _ = iso_go(env, fake=FakeModel(log, served_for("m1", "n1"), reply=BAD_REPLY))
     assert rows[0]["check"].startswith("refused:missing-path")
-    again, fake = go(env)
+    again, fake = iso_go(env)
     assert again == [] and fake.calls == []
     prose = tmp_path / "second"
     prose.mkdir()
     env2 = run_env(prose, cases=("101",))
-    rows, _ = go(
-        env2, fake=FakeModel(env2["log"], served_for("m1", "n1"), reply="no table")
+    rows, _ = iso_go(
+        env2, fake=FakeModel(log, served_for("m1", "n1"), reply="no table")
     )
     assert rows[0]["check"] == "format-error"
-    again, fake = go(env2)
+    again, fake = iso_go(env2)
     assert again == [] and fake.calls == []
 
 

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
