Review one task for spec compliance.

Task brief: ## Task 7: Test the band rule against the document's table

Depends on: Task 6

Extend `tests/complexity_facts/test_complexity_facts.py`: unit tests for `band` at each threshold edge and for each override, and a test that parses the Labelled set table of `docs/reference/complexity-framework.md` (pipe-split rows under that heading) and asserts for every row that `band` of its seven scores equals the computed band shown, that the sum column equals the sum of the scores, that there are at least 30 rows, and that each of bug, feature, task, decision and question has at least 5 rows.

Acceptance criteria:
T7.AC1: `uv run pytest tests/complexity_facts -v` passes.
T7.AC2: Changing one score in the table makes the test fail (checked once by hand and stated in the task's reply, then reverted).
Global constraints: - Python only through UV (`uv run pytest`, `uv run python`, `uv run ruff`). No live Jev call and no paid model run.
- GitHub is read-only: `gh issue view`, `gh issue list`, `gh pr view` and `gh api` GET calls on IronbellyOrg/IronClaude are allowed on any issue whatever its state (the sibling issues 721, 898, 899, 930, 921, the evidence issues 923, 520, 549, 611, 346, and the labelled items). No comment, label, edit, close or any other write. Open issues are read, never scored or relabelled; the labelled set uses closed issues only.
- Do not edit the claim rubric (`src/superclaude/skills/sc-issue-protocol/refs/claim.md`), the Complexity field logic (`refs/labels.md`), any issue template, or any file of the sibling issues 721, 898, 899, 930 and 921.
- Do not stage `.claude/` mirrors; `.dev/tasks/` is always staged, and so is `.dev/issues/923/` (M-01). Review folders under `.dev/reflect/` stay on disk, are not staged and are not part of the change set.
- Delivery files: `scripts/complexity_facts.py`, `tests/complexity_facts/__init__.py`, `tests/complexity_facts/test_complexity_facts.py`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`. Evidence goes under `./artifacts/` of this package.
- The area rule is one rule, defined in Task 1 and stated in Task 5: product areas only. `src/superclaude/skills/<name>/...` is `skills/<name>`; `src/superclaude/cli/<name>/...` is `cli/<name>`; every other file under `src/superclaude/` (flat folders agents, commands, core, hooks, and the top-level files of skills and cli) is `<first folder under src/superclaude>`; `docs/...` is `docs`; `scripts/...` is `scripts`; any other first segment (for example `.github`) is its own area; paths under `tests/` are reported as `tests`, paths under `.dev/` and `plugins/` and files at the repository root as `meta`, and `tests` and `meta` never count as an area.
Start sha: fbb453ad122f7ea45c9e1c54abb113d92cb23759
Diff against the start snapshot: Changed file tests/complexity_facts/test_complexity_facts.py (diff against the start snapshot):
diff --git a/tests/complexity_facts/test_complexity_facts.py b/tests/complexity_facts/test_complexity_facts.py
index 2d8e1d2f2..9a88e4cf4 100644
--- a/tests/complexity_facts/test_complexity_facts.py
+++ b/tests/complexity_facts/test_complexity_facts.py
@@ -266,3 +266,76 @@ def test_main_records_a_failed_item_and_returns_one(monkeypatch, capsys):
     assert cf.main(["7"]) == 1
     out = json.loads(capsys.readouterr().out)
     assert out == [{"number": 7, "error": "gh issue view 7: not found"}]
+
+
+DOC = ROOT / "docs" / "reference" / "complexity-framework.md"
+
+
+def _scores(*values):
+    return dict(zip(cf.FACTORS, values))
+
+
+@pytest.mark.parametrize(
+    ("values", "expected"),
+    [
+        ((0, 0, 0, 0, 0, 0, 0), "Trivial"),
+        ((1, 1, 1, 0, 0, 0, 0), "Trivial"),  # sum 3, Consequence 0, Authority 0
+        ((1, 0, 0, 0, 0, 1, 1), "Trivial"),  # sum 3, Authority 1 is still allowed
+        ((1, 1, 0, 1, 0, 0, 0), "Simple"),  # sum 3 but Consequence 1
+        ((1, 0, 0, 0, 0, 2, 0), "Simple"),  # sum 3 but Authority 2
+        ((1, 1, 1, 1, 0, 0, 0), "Simple"),  # sum 4
+        ((1, 1, 1, 1, 1, 1, 0), "Simple"),  # sum 6, the Simple edge
+        ((1, 1, 1, 1, 1, 1, 1), "Medium"),  # sum 7
+        ((2, 2, 2, 2, 2, 2, 2), "Medium"),  # sum 14, the Medium edge
+        ((3, 2, 2, 2, 2, 2, 2), "Complex"),  # sum 15
+        ((3, 3, 3, 3, 3, 3, 3), "Complex"),  # sum 21
+    ],
+)
+def test_band_at_each_threshold_edge(values, expected):
+    assert cf.band(_scores(*values)) == expected
+
+
+def test_band_consequence_three_is_never_simple():
+    # sum 3 with Consequence 3: not Trivial (Consequence is not 0), Simple by sum, raised to Medium
+    assert cf.band(_scores(0, 0, 0, 3, 0, 0, 0)) == "Medium"
+    # sum 6 with Consequence 3: still raised
+    assert cf.band(_scores(1, 1, 0, 3, 1, 0, 0)) == "Medium"
+    # the override only raises Simple: a Medium or Complex sum keeps its band
+    assert cf.band(_scores(2, 2, 2, 3, 2, 2, 2)) == "Complex"
+    assert cf.band(_scores(1, 1, 1, 3, 1, 1, 1)) == "Medium"
+
+
+def test_band_refuses_a_missing_factor_and_a_score_out_of_range():
+    with pytest.raises(ValueError, match="Options"):
+        cf.band({f: 1 for f in cf.FACTORS if f != "Options"})
+    with pytest.raises(ValueError):
+        cf.band(_scores(1, 1, 1, 1, 1, 1, 4))
+
+
+def _labelled_rows():
+    """Rows of the Labelled set table of the framework document, split on the pipes."""
+    text = DOC.read_text(encoding="utf-8")
+    section = text.split("\n## Labelled set\n", 1)[1].split("\n## ", 1)[0]
+    rows = []
+    for line in section.splitlines():
+        cells = [c.strip() for c in line.strip().strip("|").split("|")]
+        if cells[0].isdigit():
+            rows.append(cells)
+    return rows
+
+
+def test_labelled_set_table_matches_band():
+    rows = _labelled_rows()
+    assert len(rows) >= 30
+    kinds = {}
+    for cells in rows:
+        # item, kind, outcome, 7 scores, sum, computed band, reference band, split, evidence
+        assert len(cells) == 15, cells[0]
+        scores = _scores(*(int(c) for c in cells[3:10]))
+        assert int(cells[10]) == sum(scores.values()), f"sum of item {cells[0]}"
+        assert cf.band(scores) == cells[11], f"computed band of item {cells[0]}"
+        assert cells[12] in ("Simple", "Medium", "Complex"), cells[0]
+        assert cells[13] in ("fit", "holdout"), cells[0]
+        kinds[cells[1]] = kinds.get(cells[1], 0) + 1
+    assert set(kinds) == {"bug", "feature", "task", "decision", "question"}
+    assert all(count >= 5 for count in kinds.values()), kinds

Evidence of the hand check (the main agent ran it once): with item 404's Options score in the Labelled set table of docs/reference/complexity-framework.md changed from 0 to 3, test_labelled_set_table_matches_band failed (1 failed, 49 passed); the file was then restored (sha256 unchanged) and 50 passed. 'uv run pytest tests/complexity_facts' passes with 50 tests; ruff check and ruff format are clean. The function band is in scripts/complexity_facts.py lines 93-116 and the table is in docs/reference/complexity-framework.md under '## Labelled set'. You may run read-only uv run pytest and read-only python snippets from stdin; do not change any file.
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
