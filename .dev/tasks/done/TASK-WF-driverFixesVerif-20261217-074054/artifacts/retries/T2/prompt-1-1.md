3d45cecafb03cb67f1def6fcd14bf04ee460663d
Review one task for spec compliance.

Task brief: ## Task 2: Keep what an old projection file does not hold (B-1, second part)

Depends on: Task 1

A `live/plan-facts.tsv` made before `pr_authors` and `branches` were added is read with those cells empty and the empty cells are taken as facts. In `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py`, `load_inputs` (its loop over the rows of `live/plan-facts.tsv`) removes the snapshot's authors of a key when the row's `pr_authors` is empty (`authors.pop`) and replaces the key's `branches` with the cell. In `scripts/lib/live.py`, `drift` compares the empty old cells with the real values of a fresh read, since both columns are in `DRIFT_COLUMNS`, so the first `live` after the upgrade reports a false drift (`E-ITER-LIVE-DRIFT`, then `E-ITER-LIVE-STALE` for `--require-fresh`). Fix it so:

- `selection.load_inputs` computes `lacked = tables.lacked(run.p("live", "plan-facts.tsv"))` once before the loop. For a live row, when `pr_authors` is in `lacked` it leaves the snapshot's authors of the key as they are (no overlay, no `pop`); when `branches` is in `lacked` it keeps the `branches` that the snapshot's `ongoing` row of the key holds (empty when it has none) and not the empty cell. With a full header nothing changes.
- `live.drift` takes a new parameter `skip` (a collection of column names, default empty): a column in `skip` is not compared. `_live` in `scripts/iterplan.py` and `live_text` in `scripts/lib/closeout.py` pass `skip=live.lacked_columns(run)`, computed before `live.write` rewrites the file (only the read of that old file skips; the next `live` compares everything).
- `live.write` fills, for the rows it keeps from the previous projection (keys that left the plan), the columns in `lacked` with the value that `live.snapshot_projection` holds for the key, so that the rewrite with the full header does not turn missing values into empty facts. `lacked` is computed before the file is written.

Add tests to `tests/skills/iteration_plan/test_ongoing_live.py` (fixtures `world`, `build_live_box`, `run_live`, `facts_rows`; build the box inside the test with `build_live_box(world, tmp_path, monkeypatch, capsys)` after putting an outside pull request in the world, for example `world.pulls["sample-org/web"] = [{**pr(40, "Fix", "Closes #13"), "user": {"login": "someone-outside"}}]` and `world.branches["sample-org/web"] = []`): run `live` once (exit 0, `drift=0`), cut `live/plan-facts.tsv` back to the old header (all columns except `pr_authors` and `branches`), write a branch name into the `branches` cell of WEB-13 in `ongoing.tsv`, then check (i) `selection.load_inputs` still gives `authors["WEB-13"] == ["someone-outside"]` and keeps that branch name in the `ongoing` row of WEB-13, (ii) `live` exits 0 with `drift=0` and `live --require-fresh` exits 0, (iii) the file now has the full header and WEB-13 has `pr_authors` `someone-outside`. A second test puts the pull request on WEB-12 and takes WEB-12 out of `plan/selection.tsv` before the second `live`: the kept row of WEB-12 then holds the snapshot's author and not an empty cell. A paired control in `tests/skills/iteration_plan/test_select.py` or the same file: a file with the full header and an empty `pr_authors` cell still removes the snapshot's authors (the existing test `test_a_rebuild_reads_the_live_pull_request_authors_and_drops_an_issue_with_outside_work` and its siblings keep passing). Reproduce first on the old code and record the false drift and the lost authors.

Acceptance criteria:
- A run over an old-header `live/plan-facts.tsv` that holds an outside pull request: `selection.load_inputs` keeps the snapshot's authors and branches, `live` and `live --require-fresh` exit 0 with no drift, the file is rewritten with the full header, and a kept row holds the snapshot's values; with a full header every behaviour is as before (callers `assignment.load_inputs`, `writeplan.load_inputs`, `workmap.load_inputs` and `selection.writer_candidates` keep working).
- The new tests fail on the code before the change and pass after it, except the paired control, which passes before and after and is named as such in the task's report; the tests of `test_ongoing_live.py`, `test_select.py` and `test_tables.py` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1731

AC ids: T2.AC1, T2.AC2, T2.AC3
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the four tasks name. No new error code, hook, agent or template; `data/error-codes.json` stays as it is.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it, except a paired control: it is the one kind of new test that passes before and after the change, and the task's report names it as such. Tests live in `tests/skills/iteration_plan/` and `tests/skills/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.
- Do not push and do not touch GitHub: the session does that after the tasks.
Start sha: 3d45cecafb03cb67f1def6fcd14bf04ee460663d
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index bf45a04c1..ef25421a9 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -1776,6 +1776,9 @@ def _live(ctx: Ctx) -> Result:
         got["rows"],
         got["new_issues"],
         frozenset(selection.iteration_moves(rulings.read_effective(ctx.run), cfg)),
+        skip=live.lacked_columns(
+            ctx.run
+        ),  # read before `live.write` gives the file its full header
     )
     # `live.write` rewrites the projection from this read, so a second read would be clean: an earlier drift that no rebuild of the map
     # and no ruling has answered is carried into this read, before it is written
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
index 2faaf79a0..08c0ae96a 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
@@ -388,6 +388,7 @@ def live_text(run: state.Run, cfg: dict | None, facts: dict | None, stamp: str)
             got["rows"],
             got["new_issues"],
             frozenset(selection.iteration_moves(rulings.read_effective(run), cfg)),
+            skip=live.lacked_columns(run),
         )
     except (
         ghmod.GhError,
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
index b0d508b92..65c0e78ff 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
@@ -135,11 +135,16 @@ def snapshot_projection(run: state.Run, keys: list) -> list:
 
 
 def drift(
-    old: list, new: list, new_issues: list, ok_new: frozenset = frozenset()
+    old: list,
+    new: list,
+    new_issues: list,
+    ok_new: frozenset = frozenset(),
+    skip: tuple = (),
 ) -> list:
     """The differences between two projections, one line each, as the session would read them.
 
-    A key in `ok_new` (one a `move` ruling just added to the read) is not drift when the earlier read lacks it."""
+    A key in `ok_new` (one a `move` ruling just added to the read) is not drift when the earlier read lacks it. A column in `skip`
+    is not compared: the earlier file was made without it (`lacked_columns`), so its empty cells say nothing."""
     was = {r["key"]: r for r in old}
     out = []
     for r in new:
@@ -149,7 +154,7 @@ def drift(
                 out.append(f"{r['key']}: not in the earlier read")
             continue
         for c in DRIFT_COLUMNS[1:]:
-            if before[c] != r[c]:
+            if c not in skip and before[c] != r[c]:
                 out.append(
                     f"{r['key']}: {c} was {before[c] or 'empty'} and is {r[c] or 'empty'}"
                 )
@@ -398,7 +403,15 @@ def write(
     # A key that left the plan (selected out, moved) keeps its last row: a rebuild of the selection reads it, so the key must not come
     # back in from the first snapshot. Only keys this read covers are replaced.
     now_keys = {r["key"] for r in result["rows"]}
+    lacked = lacked_columns(
+        run
+    )  # before the write below gives the file its full header
     kept = [r for r in (previous_projection(run) or []) if r["key"] not in now_keys]
+    if (
+        lacked and kept
+    ):  # a kept row of an older file did not record these columns: the first snapshot's values stand for them
+        snap = {r["key"]: r for r in snapshot_projection(run, [r["key"] for r in kept])}
+        kept = [{**r, **{c: snap[r["key"]][c] for c in lacked}} for r in kept]
     merged = sorted(result["rows"] + kept, key=lambda r: keymod.parse_key(r["key"]))
     changed = tables.write(
         target, merged, "plan-facts.tsv"
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
index b0daa0f68..a23bb0c96 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
@@ -414,6 +414,9 @@ def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
     issues = {r["key"]: r for r in _read(run, "issues.tsv")}
     ongoing = {r["key"]: r for r in _read(run, "ongoing.tsv")}
     authors = pull_authors(run, ongoing)
+    # A projection file of an earlier build lacks columns that read as empty; for those the first snapshot's values stand, as they did
+    # before the columns existed (an empty cell there means "not recorded", not "none").
+    lacked = live.lacked_columns(run)
     for r in _read(run, "live", "plan-facts.tsv"):
         if r["board_value"] in (live.NOT_ON_BOARD, live.NO_ITERATION):
             board.pop(r["key"], None)
@@ -427,7 +430,9 @@ def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
         # rule 7 reads the work-in-progress evidence: an issue that was taken up since the snapshot must leave a rebuild too
         ongoing[r["key"]] = {
             **ongoing.get(r["key"], {}),
-            "branches": r["branches"],
+            "branches": ongoing.get(r["key"], {}).get("branches", "")
+            if "branches" in lacked
+            else r["branches"],
             "key": r["key"],
             "state": r["state"],
             "assignees": r["assignees"],
@@ -436,10 +441,11 @@ def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
             "evidence": r["evidence"],
         }
         live_authors = [a for a in r["pr_authors"].split(",") if a]
-        if live_authors:  # the live read names the authors of its own pull requests, which the first snapshot may not hold
-            authors[r["key"]] = live_authors
-        else:
-            authors.pop(r["key"], None)
+        if "pr_authors" not in lacked:
+            if live_authors:  # the live read names the authors of its own pull requests, which the first snapshot may not hold
+                authors[r["key"]] = live_authors
+            else:
+                authors.pop(r["key"], None)
     rows = [{**r, "state": state_of.get(r["key"], r["state"])} for r in rows]
     children: dict = {}
     for p in _read(run, "parents.tsv"):
diff --git a/tests/skills/iteration_plan/test_ongoing_live.py b/tests/skills/iteration_plan/test_ongoing_live.py
index a0e35cfba..d62fd1c15 100644
--- a/tests/skills/iteration_plan/test_ongoing_live.py
+++ b/tests/skills/iteration_plan/test_ongoing_live.py
@@ -4,7 +4,7 @@ Every branch string here is built from the fixture config's pattern (or the fixt
 
 import iterplan  # noqa: E402
 import pytest
-from lib import live, snapshot, state, tables  # noqa: E402
+from lib import live, selection, snapshot, state, tables  # noqa: E402
 
 from .snapworld import World, issue, item, make_run, pr  # noqa: E402
 from .test_select import card_text  # noqa: E402
@@ -256,6 +256,97 @@ def facts_rows(run):
     return {r["key"]: r for r in tables.read(run.p("live", "plan-facts.tsv"))}
 
 
+def outside_pull_request(world, number):
+    """A pull request of someone outside the team that closes issue `number` of the web repository."""
+    world.pulls["sample-org/web"] = [
+        {
+            **pr(40, "Fix", f"Closes #{number}"),
+            "user": {"login": "someone-outside"},
+        }
+    ]
+    world.branches["sample-org/web"] = []
+
+
+def cut_to_the_header_of_an_earlier_build(run):
+    """Write live/plan-facts.tsv as the build before the columns pr_authors and branches wrote it."""
+    p = run.p("live", "plan-facts.tsv")
+    cols = [c for c in live.FACT_COLUMNS if c not in ("pr_authors", "branches")]
+    rows = tables.read(p)
+    p.write_text(
+        "\n".join(["\t".join(cols)] + ["\t".join(r[c] for c in cols) for r in rows])
+        + "\n"
+    )
+    assert p.read_text().splitlines()[0].split("\t") == cols
+
+
+def test_an_old_projection_file_keeps_what_the_snapshot_knew_and_reports_no_false_drift(
+    world, tmp_path, monkeypatch, capsys
+):
+    outside_pull_request(world, 13)
+    box = build_live_box(world, tmp_path, monkeypatch, capsys)
+    assert run_live(box, capsys)[0] == 0
+    rows = tables.read(box.p("ongoing.tsv"))
+    for r in rows:
+        if r["key"] == "WEB-13":
+            r["branches"] = "stranger/wk13-fix"
+    tables.write(box.p("ongoing.tsv"), rows)
+    cut_to_the_header_of_an_earlier_build(box)
+    cfg = iterplan.Ctx(args=None, run=box, session="s1").config()
+    inp = selection.load_inputs(box, cfg, {})
+    # empty cells of a column the file never had are not "no authors" and "no branches"
+    assert inp.authors["WEB-13"] == ["someone-outside"]
+    assert inp.ongoing["WEB-13"]["branches"] == "stranger/wk13-fix"
+
+
+def test_the_first_live_read_over_an_old_projection_file_reports_no_false_drift(
+    world, tmp_path, monkeypatch, capsys
+):
+    outside_pull_request(world, 13)
+    box = build_live_box(world, tmp_path, monkeypatch, capsys)
+    assert run_live(box, capsys)[0] == 0
+    cut_to_the_header_of_an_earlier_build(box)
+    code, line = run_live(box, capsys)
+    assert code == 0 and "drift=0" in line, line  # no false E-ITER-LIVE-DRIFT
+    assert run_live(box, capsys, "--require-fresh")[0] == 0
+    assert (
+        box.p("live", "plan-facts.tsv").read_text().splitlines()[0].split("\t")
+        == live.FACT_COLUMNS
+    )  # the read gave the file its full header
+    assert facts_rows(box)["WEB-13"]["pr_authors"] == "someone-outside"
+
+
+def test_a_row_kept_from_an_old_projection_file_gets_the_snapshot_authors_and_not_an_empty_cell(
+    world, tmp_path, monkeypatch, capsys
+):
+    outside_pull_request(world, 12)
+    box = build_live_box(world, tmp_path, monkeypatch, capsys)
+    assert run_live(box, capsys)[0] == 0
+    cut_to_the_header_of_an_earlier_build(box)
+    # WEB-12 leaves the plan, so this read does not cover it and the projection keeps its last row
+    sel = [
+        r for r in tables.read(box.p("plan", "selection.tsv")) if r["key"] != "WEB-12"
+    ]
+    tables.write(box.p("plan", "selection.tsv"), sel)
+    code, line = run_live(box, capsys)
+    assert code == 0, line
+    assert sorted(facts_rows(box)) == ["WEB-12", "WEB-13"]
+    assert facts_rows(box)["WEB-12"]["pr_authors"] == "someone-outside"
+
+
+def test_a_projection_file_with_every_column_and_no_authors_still_clears_the_snapshot_authors(
+    world, tmp_path, monkeypatch, capsys
+):
+    outside_pull_request(world, 13)
+    box = build_live_box(world, tmp_path, monkeypatch, capsys)
+    assert run_live(box, capsys)[0] == 0
+    rows = tables.read(box.p("live", "plan-facts.tsv"))
+    for r in rows:
+        r["pr_authors"] = ""  # a live read that saw no authors
+    tables.write(box.p("live", "plan-facts.tsv"), rows)
+    cfg = iterplan.Ctx(args=None, run=box, session="s1").config()
+    assert "WEB-13" not in selection.load_inputs(box, cfg, {}).authors  # paired control
+
+
 def test_a_live_read_with_nothing_changed_exits_0_and_an_unchanged_re_read_rewrites_nothing(
     live_box, capsys
 ):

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
