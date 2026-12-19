f60ec3deb71fdeaeaa42860eca8370183fa95db8
Review one task for spec compliance.

Task brief: ## Task 2: Keep the matching branches in the live projection and use them in a rebuild (O-3)

Depends on: Task 1

`live.projection` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py` keeps the pull requests and their authors of each key but not its matching branch names, and `selection.load_inputs` (`scripts/lib/selection.py`) overlays the work-in-progress evidence of each key from `live/plan-facts.tsv` without a `branches` value, so an unassigned issue that gains a branch such as `stranger/wk1-fix` after the snapshot stays `in/ready` instead of `out/held-outside-team` (rule 7 reads the text before the first `/` of each branch through `selection.evidence_logins`). Add the column `branches` to `live.FACT_COLUMNS` after `pr_authors`, to the columns of `plan-facts.tsv` in `data/tsv-schemas.json` and to its `added` list (so a file made before it is still read, and a file with `pr_authors` and without `branches` is read (F1)), fill it in `live.projection` from `og.get("branches", "")`, and set `"branches": r["branches"]` in the overlaid `ongoing` row of each live row in `selection.load_inputs`. Update the docstring at the top of `live.py` that lists the projection columns. The callers of `live.projection` are `live.snapshot_projection` (reads `ongoing.tsv`, which has `branches`) and `live.read`.

Add tests to `tests/skills/iteration_plan/test_select.py`, next to `test_a_rebuild_reads_the_live_pull_request_authors_and_drops_an_issue_with_outside_work`: a live row with no assignee, `picked_up` yes, evidence `branch` and `branches` `stranger/wk1-fix` gives `out/held-outside-team`; the same row with a branch whose first part is the login of a person of the team does not hold the issue; and `live.projection` called with an `ongoing` row that has `branches` returns it in the row. Reproduce first on the old code and record the failures.

Acceptance criteria:
- `live.FACT_COLUMNS`, the columns of `plan-facts.tsv` and its `added` list hold `branches` after `pr_authors`; a file with `pr_authors` and without `branches` is read (F1); `live.projection` fills it; `selection.load_inputs` overlays it; the schema file stays valid JSON.
- The new tests fail on the code before the change and pass after it; the tests of `test_ongoing_live.py`, `test_select.py` and `test_tables.py` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1731

AC ids: T2.AC1, T2.AC2, T2.AC3
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the three tasks name. No new error code, hook, agent or template; `data/error-codes.json` stays as it is.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it. Tests live in `tests/skills/iteration_plan/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.
- Do not push and do not touch GitHub: the session does that after the tasks.
Start sha: f60ec3deb71fdeaeaa42860eca8370183fa95db8
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
index 7e5d26179..c8472b5be 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
@@ -439,12 +439,14 @@
         "blocker_read",
         "pull_requests",
         "pr_authors",
+        "branches",
         "carry",
         "picked_up",
         "evidence"
       ],
       "added": [
-        "pr_authors"
+        "pr_authors",
+        "branches"
       ],
       "closed": {
         "state": [
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
index 063fe1a63..55ae1b85d 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
@@ -1,7 +1,7 @@
 """Wave 10, `live` (REQ 7.5, design 8): the read-only live check.
 
 `live` makes one fresh read of GitHub in memory (the same read as `pull`, then `ongoing` and `carryover` on it), keeps the plan projection
-`live/plan-facts.tsv` (state, assignees, board value, milestone, open blockers, pull requests and their authors, carry, picked-up: no stamps), and writes the full
+`live/plan-facts.tsv` (state, assignees, board value, milestone, open blockers, pull requests, their authors and the branch names of the work, carry, picked-up: no stamps), and writes the full
 read `live/<stamp>.tsv` and `.json` (never a wave input). It rewrites the projection only when its bytes change. A difference from what the
 plan was built on is drift (`E-ITER-LIVE-DRIFT`). Every call it makes is a read: the gh wrapper refuses a write, and the tests scan the calls.
 """
@@ -26,6 +26,7 @@ FACT_COLUMNS = [
     "blocker_read",
     "pull_requests",
     "pr_authors",
+    "branches",
     "carry",
     "picked_up",
     "evidence",
@@ -98,6 +99,7 @@ def projection(
                 "blocker_read": "unknown" if k in unknown else "ok",
                 "pull_requests": og.get("pull_requests", ""),
                 "pr_authors": ",".join((authors or {}).get(k, [])),
+                "branches": og.get("branches", ""),
                 "carry": "yes" if k in carry else "no",
                 "picked_up": "yes" if og.get("picked_up") == "picked-up" else "no",
                 "evidence": og.get("evidence", ""),
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
index 6fb328a09..005df5de4 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
@@ -423,8 +423,8 @@ def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
             issues[r["key"]] = {**issues[r["key"]], "milestone": r["milestone"]}
         # rule 7 reads the work-in-progress evidence: an issue that was taken up since the snapshot must leave a rebuild too
         ongoing[r["key"]] = {
-            "branches": "",
             **ongoing.get(r["key"], {}),
+            "branches": r["branches"],
             "key": r["key"],
             "state": r["state"],
             "assignees": r["assignees"],
diff --git a/tests/skills/iteration_plan/test_select.py b/tests/skills/iteration_plan/test_select.py
index dee3948bb..5b33b8a16 100644
--- a/tests/skills/iteration_plan/test_select.py
+++ b/tests/skills/iteration_plan/test_select.py
@@ -793,6 +793,44 @@ def test_a_rebuild_reads_the_live_pull_request_authors_and_drops_an_issue_with_o
     assert facts_world(box, [inside])["WEB-1"][0] == "in"
 
 
+def test_a_rebuild_reads_the_live_branch_names_and_drops_an_issue_with_a_branch_of_someone_outside(
+    box,
+):
+    # no assignee and no pull request: the only evidence is a branch that the first snapshot did not hold, named for someone outside the team
+    taken = {
+        **fact("WEB-1", board_value=live.NO_ITERATION),
+        "branches": "stranger/wk1-fix",
+        "picked_up": "yes",
+        "evidence": "branch",
+    }
+    rows = facts_world(box, [taken])
+    assert rows["WEB-1"] == ("out", "held-outside-team")
+    assert rows["WEB-2"][0] == "in"  # no plan-facts row: the first snapshot stands
+    # the same branch named for a person of the team does not hold the issue
+    login = iterplan_config(box)["people"][0]["login"]
+    inside = {**taken, "branches": f"{login}/wk1-fix"}
+    assert facts_world(box, [inside])["WEB-1"][0] == "in"
+
+
+def test_the_projection_keeps_the_branch_names_of_an_ongoing_row():
+    og = {"WEB-1": {"branches": "stranger/wk1-fix,fix/web-1", "evidence": "branch"}}
+    rows = live.projection(["WEB-1", "WEB-2"], {}, {}, [], og, set())
+    assert [r["branches"] for r in rows] == ["stranger/wk1-fix,fix/web-1", ""]
+
+
+def test_a_file_that_has_the_column_pr_authors_and_not_branches_is_still_read(box):
+    facts_world(box)
+    cols = tables.schema("plan-facts.tsv")["columns"]
+    old = [c for c in cols if c != "branches"]  # the header of the build that added pr_authors
+    row = fact("WEB-1", board_value="Iteration 9")
+    box.p("live").mkdir(exist_ok=True)
+    box.p("live", "plan-facts.tsv").write_text(
+        "\t".join(old) + "\n" + "\t".join(row[c] for c in old) + "\n"
+    )
+    read = tables.read(box.p("live", "plan-facts.tsv"))
+    assert read[0]["board_value"] == "Iteration 9" and read[0]["branches"] == ""
+
+
 def test_a_rebuild_takes_the_hard_blockers_of_a_key_from_the_last_live_read(box):
     facts_world(box, [])
     tables.write(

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
