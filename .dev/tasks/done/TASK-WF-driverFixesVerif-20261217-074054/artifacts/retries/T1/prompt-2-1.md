bb06f8f80f76bf59e5326fb24520c27dbb0b3293
Review one task for spec compliance.

Task brief: ## Task 1: Name the added columns that a table file lacks (B-1, first part)

`src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py` reads a file whose header lacks columns of the schema's `added` list and fills the missing cells with an empty value, so a caller cannot tell "empty" from "the file did not have the column". Add `lacked(path, name=None)` in that module: it returns, in schema order, the columns of the schema's `added` list (from `data/tsv-schemas.json`, found as `read` finds it) that the header of the file lacks; it reads only the first line, and returns an empty list for a file that does not exist or has every column. In `scripts/lib/live.py`, add `lacked_columns(run)` returning `tables.lacked(run.p("live", "plan-facts.tsv"))` (next to `previous_projection`). Update the module docstring at the top of `tables.py`, which still says the header must equal the schema's columns, so that it names the `added` columns.

Add tests to `tests/skills/iteration_plan/test_tables.py`, next to the tests of the `added` list: `tables.lacked` returns `["pr_authors"]` for a `plan-facts.tsv` whose header lacks only that column, `["pr_authors", "branches"]` for one that lacks both, `["branches"]` for one that lacks only that one, an empty list for a file with the full header, and an empty list for a path that does not exist. Reproduce first on the old code and record that they fail.

Acceptance criteria:
- `tables.lacked` and `live.lacked_columns` exist and return the lacked `added` columns of a file as described (empty for a missing or a complete file); `tables.read` and `tables.write` are unchanged; the docstring of `tables.py` names the `added` columns.
- The new tests fail on the code before the change and pass after it; the existing tests of `tests/skills/iteration_plan/test_tables.py` still pass.

AC ids: T1.AC1, T1.AC2
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the four tasks name. No new error code, hook, agent or template; `data/error-codes.json` stays as it is.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it, except a paired control: it is the one kind of new test that passes before and after the change, and the task's report names it as such. Tests live in `tests/skills/iteration_plan/` and `tests/skills/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.
- Do not push and do not touch GitHub: the session does that after the tasks.
Start sha: bb06f8f80f76bf59e5326fb24520c27dbb0b3293
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
index 55ae1b85d..b0d508b92 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
@@ -413,6 +413,12 @@ def previous_projection(run: state.Run) -> list | None:
     return tables.read(p) if p.is_file() else None
 
 
+def lacked_columns(run: state.Run) -> list:
+    """The columns that the projection file of this run was made without (a run folder of an earlier build): their cells read empty,
+    but empty there means "not recorded", not "none"."""
+    return tables.lacked(run.p("live", "plan-facts.tsv"))
+
+
 def reads_in_order(run: state.Run) -> list:
     """The full-read files, oldest first: by stamp, and by the number after it when two reads share a second."""
 
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py
index e57ae0d53..8731643bd 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py
@@ -1,8 +1,9 @@
 """The only TSV reader and writer (design section 8 "Library modules", REQ 8.4).
 
 Every run-folder TSV has a header row and a schema in data/tsv-schemas.json. A file is read and written only through
-that schema: the header must equal the schema's columns, every row must have exactly those columns, and a closed column
-accepts only its listed values. No other code opens a TSV.
+that schema: the header must equal the schema's columns (a file made before a column of the schema's `added` list existed may lack
+that column, and `lacked` names it), every row must have exactly those columns, and a closed column accepts only its listed
+values. No other code opens a TSV.
 """
 
 from __future__ import annotations
@@ -91,6 +92,18 @@ def read(path: str | os.PathLike, name: str | None = None) -> list[dict]:
     return rows
 
 
+def lacked(path: str | os.PathLike, name: str | None = None) -> list[str]:
+    """The columns of the schema's `added` list that the header of this file lacks, in schema order (a file made before they existed).
+    `read` fills such a column with an empty value, so a caller that must tell "empty" from "the file did not have it" asks here.
+    Reads only the first line; a file that does not exist lacks nothing."""
+    p = Path(path)
+    if not p.is_file():
+        return []
+    with p.open(encoding="utf-8") as fh:
+        header = fh.readline().rstrip("\n").split("\t")
+    return [c for c in schema(name or p.name).get("added", []) if c not in header]
+
+
 def _text(sc: dict, rows: list[dict]) -> str:
     out = ["\t".join(sc["columns"])]
     for r in rows:
diff --git a/tests/skills/iteration_plan/test_tables.py b/tests/skills/iteration_plan/test_tables.py
index a5d80e8e7..0f8420009 100644
--- a/tests/skills/iteration_plan/test_tables.py
+++ b/tests/skills/iteration_plan/test_tables.py
@@ -115,6 +115,22 @@ def test_a_header_that_lacks_any_subset_of_the_added_columns_is_read_and_no_othe
             tables.read(p)
 
 
+def test_lacked_names_the_added_columns_that_the_header_of_a_file_lacks(tmp_path):
+    sc = tables.schema("plan-facts.tsv")
+    assert sc["added"] == ["pr_authors", "branches"]
+    p = tmp_path / "plan-facts.tsv"
+    for drop, want in (
+        ([], []),  # the full header
+        (["pr_authors"], ["pr_authors"]),
+        (["branches"], ["branches"]),
+        (["pr_authors", "branches"], ["pr_authors", "branches"]),
+    ):
+        header = [c for c in sc["columns"] if c not in drop]
+        p.write_text("\t".join(header) + "\n")
+        assert tables.lacked(p) == want, drop
+    assert tables.lacked(tmp_path / "missing" / "plan-facts.tsv") == []  # no file
+
+
 def test_wrong_column_count_unknown_column_missing_column_and_tabs(tmp_path):
     cols = tables.schema("keys.tsv")["columns"]
     p = tmp_path / "keys.tsv"

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py
index 60b9fc810..8731643bd 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py
@@ -99,7 +99,8 @@ def lacked(path: str | os.PathLike, name: str | None = None) -> list[str]:
     p = Path(path)
     if not p.is_file():
         return []
-    header = p.read_text(encoding="utf-8").split("\n", 1)[0].split("\t")
+    with p.open(encoding="utf-8") as fh:
+        header = fh.readline().rstrip("\n").split("\t")
     return [c for c in schema(name or p.name).get("added", []) if c not in header]
 
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T1.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py:102 anchor="Reads only the first line" chk=y,y,n,n family=lacked-first-line-only fix=read only the first line, for example with p.open(encoding="utf-8") as fh: header = fh.readline().rstrip("\n").split("\t") covers="it reads only the first line" first=start origin=new: lacked calls p.read_text(...), which loads the whole file, and then splits off line one; the task text and the docstring of lacked both say it reads only the first line.

Saved-probe re-check hit locations (may be empty): grep -n "read_text" tables.py after the fix: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py:67 (read, whole file on purpose), :125 (the writer compares the bytes). lacked uses readline at :103.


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
