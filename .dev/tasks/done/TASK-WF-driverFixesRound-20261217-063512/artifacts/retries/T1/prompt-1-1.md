654d6e9f45d30181ca6e80d5e236a55cf694817f
Review one task for spec compliance.

Task brief: ## Task 1: Read a table file that lacks the columns added later (O-4)

`read` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py` refuses a file whose header differs from its schema in `data/tsv-schemas.json`. `live/plan-facts.tsv` gained the column `pr_authors` in an earlier fix, so a run folder written before it makes `selection.load_inputs`, `selection.open_blocker_pairs` and `live.previous_projection` raise `TablesError` on resume. Let a schema entry carry `"added": [<column>, ...]`, the columns added after the first builds, in the order they sit in `columns`. In `read`, accept a header that equals `columns` with any subset of the `added` columns removed, the remaining columns in their order; every row gets each missing added column with an empty value; any other header (an extra column, a swapped order, a missing column that is not in `added`) is refused with the same error as now (F1). `write` does not change, so the next write of the file (the next `live`) writes the full header. Give the entry of `plan-facts.tsv` in `data/tsv-schemas.json` the key `"added": ["pr_authors"]`. Search `data/` and `refs/` for a description of the schema file's keys (the word `closed` next to `columns`); document `added` there only if such a description exists.

Add tests: in `tests/skills/iteration_plan/test_tables.py`, a `plan-facts.tsv` written with every added column missing reads with those columns empty on every row; a file with `pr_authors` present and the later added column absent also reads (F1: this is the header of a run made by the current branch head once Task 2 has added `branches`, so the case is written with the header text built from `columns` minus the added column `branches`, and Task 1 itself may build it by removing a column that is in `added`); and a file with a header that matches no subset (an extra column, or two columns swapped) is still refused; in `tests/skills/iteration_plan/test_select.py`, `selection.load_inputs` on a run whose `live/plan-facts.tsv` has the old header returns inputs, and `live.write` then rewrites the file with the full header (use `facts_world` and `fact` of that file; write the old-header text by hand). Reproduce first: run them on the old code and record that they fail with `TablesError`.

Acceptance criteria:
- `tables.read` accepts a header that equals `columns` with any subset of the `added` columns removed, in order, and still refuses any other header (F1); `data/tsv-schemas.json` has `"added": ["pr_authors"]` for `plan-facts.tsv`; `tables.write` is unchanged.
- The new tests fail on the code before the change with `TablesError` and pass after it; the existing tests of `tests/skills/iteration_plan/test_tables.py` and `test_select.py` still pass.

AC ids: T1.AC1, T1.AC2
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the three tasks name. No new error code, hook, agent or template; `data/error-codes.json` stays as it is.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it. Tests live in `tests/skills/iteration_plan/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.
- Do not push and do not touch GitHub: the session does that after the tasks.
Start sha: 654d6e9f45d30181ca6e80d5e236a55cf694817f
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
index 8c74c1f02..7e5d26179 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
@@ -443,6 +443,9 @@
         "picked_up",
         "evidence"
       ],
+      "added": [
+        "pr_authors"
+      ],
       "closed": {
         "state": [
           "open",
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py
index 24e089e71..e57ae0d53 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py
@@ -69,18 +69,23 @@ def read(path: str | os.PathLike, name: str | None = None) -> list[dict]:
     if not lines:
         raise TablesError(f"{p.name}: the file is empty (no header row)")
     header = lines[0].split("\t")
-    if header != sc["columns"]:
+    # A file made before a column was added (the schema's `added` list) has the header without it: it is read with that column empty,
+    # and the next write gives it the full header. Any other header is refused.
+    added = sc.get("added", [])
+    expected = [c for c in sc["columns"] if c not in added or c in header]
+    if header != expected:
         raise TablesError(
             f"{p.name}: the header differs from the schema: {header} against {sc['columns']}"
         )
     rows = []
     for n, line in enumerate(lines[1:], 2):
         cells = line.split("\t")
-        if len(cells) != len(sc["columns"]):
+        if len(cells) != len(header):
             raise TablesError(
-                f"{p.name} line {n}: {len(cells)} columns, expected {len(sc['columns'])}"
+                f"{p.name} line {n}: {len(cells)} columns, expected {len(header)}"
             )
-        row = dict(zip(sc["columns"], cells))
+        have = dict(zip(header, cells))
+        row = {c: have.get(c, "") for c in sc["columns"]}
         check_row(name or p.name, row)
         rows.append(row)
     return rows
diff --git a/tests/skills/iteration_plan/test_select.py b/tests/skills/iteration_plan/test_select.py
index 78d4c7d90..dee3948bb 100644
--- a/tests/skills/iteration_plan/test_select.py
+++ b/tests/skills/iteration_plan/test_select.py
@@ -841,6 +841,41 @@ def test_a_rebuild_reads_the_live_milestone_and_drops_an_issue_that_gained_a_rel
     assert facts_world(box, [lost], milestones={"WEB-1": "v2"})["WEB-1"][0] == "in"
 
 
+def test_a_run_folder_made_before_a_projection_column_was_added_resumes_and_is_rewritten(
+    box,
+):
+    facts_world(box)  # the run files a rebuild reads
+    cols = tables.schema("plan-facts.tsv")["columns"]
+    old = [
+        c for c in cols if c != "pr_authors"
+    ]  # the header of a run of an earlier build
+    row = {**fact("WEB-1", board_value="Iteration 9")}
+    box.p("live").mkdir(exist_ok=True)
+    box.p("live", "plan-facts.tsv").write_text(
+        "\t".join(old) + "\n" + "\t".join(row[c] for c in old) + "\n"
+    )
+    facts = {
+        "iteration": {"title": "Iteration 3"},
+        "ending_iteration": {"title": "Iteration 2"},
+    }
+    inp = selection.load_inputs(box, iterplan_config(box), facts)
+    assert inp.board["WEB-1"] == "Iteration 9"  # the live row was read
+    assert selection.open_blocker_pairs(box) == []
+    result = {
+        "detail": [],
+        "rows": [fact("WEB-2")],
+        "owner_counts": {},
+        "new_issues": [],
+    }
+    live.write(box, result, "20261215T000000Z", "2026-12-15T00:00:00Z", [])
+    text = box.p("live", "plan-facts.tsv").read_text().splitlines()
+    assert text[0].split("\t") == cols  # the next write gives the file the full header
+    assert {r["key"] for r in tables.read(box.p("live", "plan-facts.tsv"))} == {
+        "WEB-1",
+        "WEB-2",
+    }
+
+
 def test_the_live_write_keeps_the_projection_row_of_a_key_that_left_the_plan(box):
     box.p("live").mkdir(exist_ok=True)
     tables.write(
diff --git a/tests/skills/iteration_plan/test_tables.py b/tests/skills/iteration_plan/test_tables.py
index 82a602c9e..a5d80e8e7 100644
--- a/tests/skills/iteration_plan/test_tables.py
+++ b/tests/skills/iteration_plan/test_tables.py
@@ -60,6 +60,61 @@ def test_a_file_whose_header_differs_is_rejected(tmp_path):
         tables.read(p)
 
 
+def test_a_file_made_before_the_plan_facts_column_pr_authors_was_added_is_still_read(
+    tmp_path,
+):
+    sc = tables.schema("plan-facts.tsv")
+    assert "pr_authors" in sc.get("added", [])
+    old = [c for c in sc["columns"] if c != "pr_authors"]
+    row = {c: "" for c in old} | {"key": "WEB-1", "state": "open", "blocker_read": "ok"}
+    row |= {"carry": "no", "picked_up": "no"}
+    p = tmp_path / "plan-facts.tsv"
+    p.write_text("\t".join(old) + "\n" + "\t".join(row[c] for c in old) + "\n")
+    got = tables.read(p)
+    assert [r["key"] for r in got] == ["WEB-1"] and got[0]["pr_authors"] == ""
+    assert list(got[0]) == sc["columns"]  # the row has the full shape
+    tables.write(p, got)  # the next write gives the file the full header
+    assert p.read_text().splitlines()[0].split("\t") == sc["columns"]
+
+
+def test_a_header_that_lacks_any_subset_of_the_added_columns_is_read_and_no_other_is(
+    tmp_path, monkeypatch
+):
+    monkeypatch.setitem(
+        tables.SCHEMAS,
+        "demo.tsv",
+        {
+            "path": "demo.tsv",
+            "columns": ["a", "b", "c", "d"],
+            "added": ["c", "d"],
+            "closed": {},
+        },
+    )
+    p = tmp_path / "demo.tsv"
+    for header, want in (
+        (["a", "b", "c", "d"], {"a": "1", "b": "2", "c": "3", "d": "4"}),
+        (
+            ["a", "b", "d"],
+            {"a": "1", "b": "2", "c": "", "d": "3"},
+        ),  # one added column missing
+        (["a", "b", "c"], {"a": "1", "b": "2", "c": "3", "d": ""}),
+        (["a", "b"], {"a": "1", "b": "2", "c": "", "d": ""}),  # both missing
+    ):
+        p.write_text(
+            "\t".join(header) + "\n" + "\t".join(want[c] for c in header) + "\n"
+        )
+        assert tables.read(p) == [want], header
+    for bad in (
+        ["a", "b", "d", "c"],  # two columns swapped
+        ["a", "x", "b"],  # an extra column
+        ["a", "c", "d"],  # a column that is not added is missing
+        ["a", "b", "c", "d", "e"],
+    ):
+        p.write_text("\t".join(bad) + "\n" + "\t".join("1" for _ in bad) + "\n")
+        with pytest.raises(tables.TablesError, match="header differs"):
+            tables.read(p)
+
+
 def test_wrong_column_count_unknown_column_missing_column_and_tabs(tmp_path):
     cols = tables.schema("keys.tsv")["columns"]
     p = tmp_path / "keys.tsv"

codegraph context: index_state=fresh checked_at=2026-12-17T06:38:21Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents of tables.read not in the diff: every reader of a table file; the header check is the only behaviour changed and only for a schema with an added key (today only plan-facts.tsv). tables.write, check_row and append are unchanged.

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
