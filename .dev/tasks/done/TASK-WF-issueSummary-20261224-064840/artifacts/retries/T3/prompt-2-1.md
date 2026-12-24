a9c9e751aceaa2728dfc0ee88aaa167143834f42
Review one task for spec compliance.

Task brief: ## Task 3: Refuse a candidate-only result other than passed

Depends on: Task 2

In `check_compare`, a test that is only in the candidate, or is the new id of an applied rename pair with a different result, and whose result is not `passed`, is a problem that neither the expected file (by id or by whole file) nor a ledger row can accept. The only accepted non-passing new test is the new id of an applied rename pair with the same result. Word the problem line so that it stays true when a ledger row exists (it must not say "no ledger row" for these). Update the `check_compare` docstring, the compare paragraph of `CHECK_EPILOG` (line 1248) and the `--expected` help (line 2040).

A file skipped as a whole records no test ids (F1). So an expected entry is also a problem when its file (for a rename line, the new id's file) is in `skipped_files` of any candidate `record.json`, whether or not a rename pair applies and whatever the ledger says. The problem line names the whole entry (F1).

Add tests in `tests/ci_support/test_selection_check.py` beside the expected-file tests.

Covers: REQ-1691001, REQ-1691003, REQ-1691004

Acceptance criteria:
T3.AC1: With the old and new ids listed as two plain lines, a test going from `passed` to `skipped` under a new name makes the command exit 1, and its output names both ids (the old one on its expected note, the new one on the failure line).
T3.AC2: With the same two ids paired by a rename line, the command exits 1 and the failure line names both.
T3.AC3: A new test that did not pass fails when its id is listed, when its whole file is listed, and when a ledger row that approves a loss covers it; a pair going from `passed` to `failed` also fails with a ledger row.
T3.AC4: A new test that passed and is listed as expected is still a note and not a problem.
T3.AC5: A passed test renamed into a file skipped as a whole makes the command exit 1 and name both ids, in one test with two plain lines and one with a rename line plus a ledger row that approves a loss (F1).
T3.AC6: `uv run pytest tests/ci_support/test_selection_check.py` passes.
T3.AC7: Start state: none, reads no runtime id at start: scripts/ci_selection.py:1151
Global constraints: - Change only the compare phase of `scripts/ci_selection.py` (`load_expected`, `check_compare`, their docstrings and the compare help text), its tests in `tests/ci_support/test_selection_check.py`, and the compare sentence of `docs/developer-guide/test-suite-and-ci.md`. Another branch edits the same script at the same time.
- Do not edit `tests/ci_support/ledger.yaml`.
- A ledger row that accepts a changed result under an unchanged name keeps doing so.
- Keep the signatures of `load_expected` (returns entry to reason) and `check_compare`.
- A rename pair applies inside one compared entry (one lane or lane group). A test renamed across entries is not paired; if its new result is not `passed` the comparison fails.
- The new-test rule is per compared entry, as "only in the candidate" already is: a test that did not pass and moved to another lane is refused too. The ledger holds no `move` row today.
Start sha: a9c9e751aceaa2728dfc0ee88aaa167143834f42
Diff against the start snapshot: diff --git a/scripts/ci_selection.py b/scripts/ci_selection.py
index 92ecbbba4..4d3d3f997 100644
--- a/scripts/ci_selection.py
+++ b/scripts/ci_selection.py
@@ -1067,13 +1067,21 @@ def check_compare(
     records of every lane artifact of the group, its baseline side is the folder ``ci-record-<group>`` when it
     exists and the merged lane artifacts otherwise. A lane without a group is compared as one entry. Every
     difference needs a non-keep ledger row, except a one-sided difference of an ``expected`` entry (a whole file
-    path or a full node id), which is returned as a note; a changed outcome is never expected."""
+    path or a full node id), which is returned as a note; a changed outcome is never expected.
+
+    An ``old-id -> new-id`` entry states a rename: when the old id is only in the baseline and the new id only
+    in the candidate of one entry, their outcomes are compared; an equal outcome is a note, a different one needs
+    a ledger row. Two things neither ``expected`` nor the ledger accepts: an id only in the candidate (or a
+    renamed one with a changed outcome) that did not pass, except the new id of a rename line whose result is
+    unchanged, and an ``expected`` entry whose file (of a rename, the new id's file) a candidate record lists
+    as skipped as a whole, which leaves its tests without ids."""
     from tests.ci_support import record as recorder
 
     expected = expected or {}
     problems: list[str] = []
     notes: list[str] = []
     used: set[str] = set()
+    skipped_files: set[str] = set()
     units: dict[str, list[dict]] = {}
     for lane in table["lanes"]:
         units.setdefault(lane.get("group") or lane["name"], []).append(lane)
@@ -1114,6 +1122,10 @@ def check_compare(
                 else f"{label}: record.json is missing in {where}"
             )
             continue
+        for _, folder in cand_folders:
+            skipped_files.update(
+                _load_json(folder / "record.json").get("skipped_files", [])
+            )
         before, doubled_before = _merge_group_outcomes(recorder, base_folders)
         after, doubled_after = _merge_group_outcomes(recorder, cand_folders)
         if doubled_before or doubled_after:
@@ -1134,7 +1146,7 @@ def check_compare(
             for entry in expected
             if (pair := _rename(entry)) and pair[0] in gone and pair[1] in added
         }
-        unexplained = []
+        unexplained, refused = [], []
         for entry, (old, new) in paired.items():
             gone.discard(old)
             added.discard(new)
@@ -1143,11 +1155,19 @@ def check_compare(
                 notes.append(
                     f"expected: {entry} ({expected[entry] or 'no reason given'})"
                 )
+                continue
+            change = f"{entry}: {before[old]} became {after[new]}"
+            if after[new] != "passed":
+                refused.append(change)
             elif not any(
                 approves(row) and (row_covers(row, old) or row_covers(row, new))
                 for row in rows
             ):
-                unexplained.append(f"{entry}: {before[old]} became {after[new]}")
+                unexplained.append(change)
+        # a new test that did not pass is accepted only through a rename with the same outcome
+        failing = sorted(i for i in added if after[i] != "passed")
+        refused += [f"{i}: only in the candidate, {after[i]}" for i in failing]
+        added.difference_update(failing)
         # (node id, text, one-sided): the id stays whole, because a parameter of an id can itself contain ": "
         differences = [(i, f"{i}: only in the baseline", True) for i in sorted(gone)]
         differences += [(i, f"{i}: only in the candidate", True) for i in sorted(added)]
@@ -1172,6 +1192,17 @@ def check_compare(
             problems.append(
                 f"{label}: differences with no ledger row: {_listed(unexplained)}"
             )
+        if refused:
+            problems.append(
+                f"{label}: tests that did not pass, which neither the expected file nor a ledger row can accept: {_listed(refused)}"
+            )
+    for entry in expected:
+        renamed = _rename(entry)
+        file = (renamed[1] if renamed else entry).split("::", 1)[0]
+        if file in skipped_files:
+            problems.append(
+                f"expected entry {entry}: {file} was skipped as a whole in the candidate, so its tests have no outcome"
+            )
     notes.extend(
         f"unused expected entry: {entry}" for entry in expected if entry not in used
     )
@@ -1285,7 +1316,9 @@ no ignore outside the exclusion source), summary (every per-push lane's record o
 exists; ids collected by two lanes and ledger destinations are accounted for), compare (a candidate's
 collected tests and outcomes against a baseline's, every difference needing a ledger row; the lanes of one
 group are compared as one entry, and --expected FILE lists the files or ids whose one-sided difference is
-accepted and printed as a note).
+accepted and printed as a note, and renames as old-id -> new-id, whose outcomes are compared; neither it nor the
+ledger accepts a candidate-only test that did not pass (except the new id of a rename line whose result is
+unchanged), and a listed file that was skipped as a whole fails).
 
 A deselected id is accounted for only by the lane's marker expression (never when `-k` or `--deselect`
 removed it, so a run that uses `-k` accounts for none by marker) or by a non-keep ledger row.
@@ -2078,9 +2111,10 @@ def build_parser() -> argparse.ArgumentParser:
     p_chk.add_argument(
         "--expected",
         default=None,
-        help="compare: file of expected differences, one whole test file path or full node id per line, "
-        "an optional reason after the first tab; a one-sided difference of an entry is printed as a note "
-        "and does not fail",
+        help="compare: file of expected differences, one whole test file path, full node id or "
+        "old-id -> new-id per line, an optional reason after the first tab; a one-sided difference of an entry "
+        "and a rename with an unchanged outcome are notes; a candidate-only id that did not pass (except the new "
+        "id of such a rename) and an entry whose file was skipped as a whole fail",
     )
     p_chk.add_argument(
         "--lanes", default=None, help="lane table (default tests/ci_support/lanes.yaml)"
diff --git a/tests/ci_support/test_selection_check.py b/tests/ci_support/test_selection_check.py
index 292b8b553..e781c85f5 100644
--- a/tests/ci_support/test_selection_check.py
+++ b/tests/ci_support/test_selection_check.py
@@ -1114,8 +1114,11 @@ def _b1_renamed(outcome):
     return {**{k: v for k, v in BEFORE.items() if k != OLD_B1}, NEW_B1: outcome}
 
 
-def _compare_command(cli, tmp_path, after_big, expected_text):
-    """``check --phase compare`` over made-up records of every real lane; returns the exit code."""
+def _compare_command(cli, tmp_path, after_big, expected_text, skipped=(), rows=None):
+    """``check --phase compare`` over made-up records of every real lane; returns the exit code.
+
+    ``skipped`` are the files the candidate's first shard lists as skipped as a whole; ``rows`` replaces the
+    real ledger."""
     for lane, outcomes in {
         "big": BEFORE,
         "swarm-imm": {},
@@ -1128,11 +1131,19 @@ def _compare_command(cli, tmp_path, after_big, expected_text):
     candidate.update({"swarm-imm": {}, "swarm-inv": {}, "lint-serial": SERIAL_BEFORE})
     for lane, outcomes in candidate.items():
         _outcome_folder(tmp_path, "cand", outcomes, lane=lane)
+    record = tmp_path / "cand" / "ci-record-shard-0" / "record.json"
+    body = json.loads(record.read_text(encoding="utf-8"))
+    body["skipped_files"] = list(skipped)
+    record.write_text(json.dumps(body), encoding="utf-8")
     expected = tmp_path / "expected.txt"
     expected.write_text(expected_text, encoding="utf-8")
     command = ["check", "--phase", "compare", "--expected", str(expected)]
     command += ["--baseline-records", str(tmp_path / "base")]
     command += ["--candidate-records", str(tmp_path / "cand")]
+    if rows is not None:
+        ledger = tmp_path / "ledger.yaml"
+        ledger.write_text(json.dumps(rows), encoding="utf-8")
+        command += ["--ledger", str(ledger)]
     return cli.main(command)
 
 
@@ -1164,6 +1175,7 @@ def test_a_rename_with_the_same_result_is_one_note_that_names_both_ids(
         ("skipped", "passed", [], False),
         ("skipped", "passed", [{"node_ids": [OLD_B1], "action": "reduce"}], True),
         ("skipped", "passed", [{"node_ids": [NEW_B1], "action": "reduce"}], True),
+        ("passed", "failed", [{"node_ids": [OLD_B1], "action": "reduce"}], False),
     ],
 )
 def test_a_rename_with_a_changed_result_needs_a_ledger_row(
@@ -1213,6 +1225,80 @@ def test_a_rename_line_that_does_not_apply_is_unused_and_hides_nothing(
     assert notes == [f"unused expected entry: {RENAME_B1}"]
 
 
+def test_a_passed_test_that_is_skipped_under_a_plainly_listed_new_name_fails(
+    cli, tmp_path, capsys
+):
+    listed = f"{OLD_B1}\n{NEW_B1}\n"
+    assert _compare_command(cli, tmp_path, _b1_renamed("skipped"), listed) == 1
+    out = capsys.readouterr().out
+    assert f"expected: {OLD_B1} (no reason given)" in out
+    assert f"{NEW_B1}: only in the candidate, skipped" in out
+
+
+def test_a_passed_test_that_is_skipped_under_a_paired_new_name_fails(
+    cli, tmp_path, capsys
+):
+    after = _b1_renamed("skipped")
+    assert _compare_command(cli, tmp_path, after, f"{RENAME_B1}\n") == 1
+    assert f"{RENAME_B1}: passed became skipped" in capsys.readouterr().out
+
+
+NEW_TEST = "tests/b/test_b.py::test_new"
+
+
+@pytest.mark.parametrize(
+    "expected, rows",
+    [
+        ({NEW_TEST: ""}, []),
+        ({"tests/b/test_b.py": ""}, []),
+        ({}, [{"node_ids": [NEW_TEST], "action": "drop"}]),
+    ],
+)
+def test_nothing_accepts_a_new_test_that_did_not_pass(
+    cli, table, tmp_path, expected, rows
+):
+    after = {**BEFORE, NEW_TEST: "skipped"}
+    problems, _ = _split_compare(
+        cli, table, tmp_path, _by_shard(after), rows=rows, expected=expected
+    )
+    assert len(problems) == 1
+    assert f"{NEW_TEST}: only in the candidate, skipped" in problems[0]
+    assert "no ledger row" not in problems[0]
+
+
+def test_a_listed_new_test_that_passed_is_a_note(cli, table, tmp_path):
+    after = {**BEFORE, NEW_TEST: "passed"}
+    problems, notes = _split_compare(
+        cli, table, tmp_path, _by_shard(after), expected={NEW_TEST: "added"}
+    )
+    assert problems == [] and notes == [f"expected: {NEW_TEST} (added)"]
+
+
+MOVED = "tests/b/test_moved.py"
+
+
+@pytest.mark.parametrize(
+    "listed, rows",
+    [
+        (f"{OLD_B1}\n{MOVED}::test_b1\n", None),
+        (f"{OLD_B1}\n{MOVED}\n", None),
+        (
+            f"{OLD_B1} -> {MOVED}::test_b1\n",
+            [{**DROP_A2, "node_ids": [OLD_B1]}],
+        ),
+    ],
+)
+def test_a_test_renamed_into_a_file_that_is_skipped_as_a_whole_fails(
+    cli, tmp_path, capsys, listed, rows
+):
+    after = {k: v for k, v in BEFORE.items() if k != OLD_B1}
+    code = _compare_command(cli, tmp_path, after, listed, skipped=[MOVED], rows=rows)
+    out = capsys.readouterr().out
+    assert code == 1
+    assert OLD_B1 in out and MOVED in out
+    assert f"{MOVED} was skipped as a whole" in out
+
+
 def test_the_expected_file_is_read_with_a_tab_before_the_reason(cli, tmp_path):
     path = tmp_path / "expected.txt"
     entry = "tests/a/test_a.py::test_x[a # b]"

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/scripts/ci_selection.py b/scripts/ci_selection.py
index 7ad7fd6a0..4d3d3f997 100644
--- a/scripts/ci_selection.py
+++ b/scripts/ci_selection.py
@@ -1072,8 +1072,9 @@ def check_compare(
     An ``old-id -> new-id`` entry states a rename: when the old id is only in the baseline and the new id only
     in the candidate of one entry, their outcomes are compared; an equal outcome is a note, a different one needs
     a ledger row. Two things neither ``expected`` nor the ledger accepts: an id only in the candidate (or a
-    renamed one with a changed outcome) that did not pass, and an ``expected`` entry whose file (of a rename,
-    the new id's file) a candidate record lists as skipped as a whole, which leaves its tests without ids."""
+    renamed one with a changed outcome) that did not pass, except the new id of a rename line whose result is
+    unchanged, and an ``expected`` entry whose file (of a rename, the new id's file) a candidate record lists
+    as skipped as a whole, which leaves its tests without ids."""
     from tests.ci_support import record as recorder
 
     expected = expected or {}
@@ -1316,7 +1317,8 @@ exists; ids collected by two lanes and ledger destinations are accounted for), c
 collected tests and outcomes against a baseline's, every difference needing a ledger row; the lanes of one
 group are compared as one entry, and --expected FILE lists the files or ids whose one-sided difference is
 accepted and printed as a note, and renames as old-id -> new-id, whose outcomes are compared; neither it nor the
-ledger accepts a candidate-only test that did not pass, and a listed file that was skipped as a whole fails).
+ledger accepts a candidate-only test that did not pass (except the new id of a rename line whose result is
+unchanged), and a listed file that was skipped as a whole fails).
 
 A deselected id is accounted for only by the lane's marker expression (never when `-k` or `--deselect`
 removed it, so a run that uses `-k` accounts for none by marker) or by a non-keep ledger row.
@@ -2111,8 +2113,8 @@ def build_parser() -> argparse.ArgumentParser:
         default=None,
         help="compare: file of expected differences, one whole test file path, full node id or "
         "old-id -> new-id per line, an optional reason after the first tab; a one-sided difference of an entry "
-        "and a rename with an unchanged outcome are notes; a candidate-only id that did not pass, and an entry "
-        "whose file was skipped as a whole, fail",
+        "and a rename with an unchanged outcome are notes; a candidate-only id that did not pass (except the new "
+        "id of such a rename) and an entry whose file was skipped as a whole fail",
     )
     p_chk.add_argument(
         "--lanes", default=None, help="lane table (default tests/ci_support/lanes.yaml)"

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=scripts/ci_selection.py:1318 anchor=scripts/ci_selection.py:1153 chk=n,y,n,n family=overbroad-refusal-claim fix=In the compare paragraph of CHECK_EPILOG, the check_compare docstring (scripts/ci_selection.py:1074-1075) and the --expected help (scripts/ci_selection.py:2114), add the exception "except the new id of a rename line whose result is unchanged". covers=The only accepted non-passing new test is the new id of an applied rename pair with the same result first=A1 origin=new: The command's help says neither the expected file nor the ledger accepts a test found only in the candidate that did not pass. That is false for a rename line whose result is unchanged (for example skipped to skipped), which the code accepts with a note (lines 1153-1157). The code behaves correctly; only the wording is too broad.

Saved-probe re-check hit locations (may be empty): scripts/ci_selection.py:1074-1076, 1167, 1197, 1319-1321, 2116-2117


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
