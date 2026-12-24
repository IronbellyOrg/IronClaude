c09168d24525fd7498af5e6412f577e431029bbe
Review one task for spec compliance.

Task brief: ## Task 2: Compare the two results of each rename pair

Depends on: Task 1

In `check_compare` (`scripts/ci_selection.py:1033`), a rename pair applies to a compared entry when the old id is only in its baseline and the new id is only in its candidate. An applied pair replaces the two one-sided differences and marks the expected entry as used. Equal results give one note naming both ids with the reason. Different results are one difference, `old-id -> new-id: <old result> became <new result>`, reported like a changed result under an unchanged name: the expected file never accepts it, and a ledger row that approves a loss and covers either id still does. A pair that does not apply stays an "unused expected entry" note, and the ids are compared as before.

Covers: REQ-1691002

Acceptance criteria:
T2.AC1: A pair with the same result (`passed` to `passed`, and `skipped` to `skipped`) gives no problem and one note that names both ids, and the command exits 0.
T2.AC2: A pair going from `passed` to `skipped` is a problem whose text names both ids and both results.
T2.AC3: A pair going from `skipped` to `passed` is a problem without a ledger row and accepted with one.
T2.AC4: A pair whose old id is still in the candidate, or whose new id is already in the baseline, is listed as unused and hides no difference.
T2.AC5: The existing compare tests pass unchanged, including `test_an_expected_file_does_not_cover_a_changed_outcome_or_an_unlisted_file`.
T2.AC6: Start state: none, reads no runtime id at start: scripts/ci_selection.py:1151
Global constraints: - Change only the compare phase of `scripts/ci_selection.py` (`load_expected`, `check_compare`, their docstrings and the compare help text), its tests in `tests/ci_support/test_selection_check.py`, and the compare sentence of `docs/developer-guide/test-suite-and-ci.md`. Another branch edits the same script at the same time.
- Do not edit `tests/ci_support/ledger.yaml`.
- A ledger row that accepts a changed result under an unchanged name keeps doing so.
- Keep the signatures of `load_expected` (returns entry to reason) and `check_compare`.
- A rename pair applies inside one compared entry (one lane or lane group). A test renamed across entries is not paired; if its new result is not `passed` the comparison fails.
- The new-test rule is per compared entry, as "only in the candidate" already is: a test that did not pass and moved to another lane is refused too. The ledger holds no `move` row today.
Start sha: c09168d24525fd7498af5e6412f577e431029bbe
Diff against the start snapshot: diff --git a/scripts/ci_selection.py b/scripts/ci_selection.py
index c06c69d22..92ecbbba4 100644
--- a/scripts/ci_selection.py
+++ b/scripts/ci_selection.py
@@ -1127,21 +1127,35 @@ def check_compare(
                 f"{label}: the baseline holds {len(not_run)} not-run id(s) ({_listed(not_run)}) and is rejected as a comparison input"
             )
             continue
+        gone, added = set(before) - set(after), set(after) - set(before)
+        # a rename line applies when its old id is only in the baseline and its new id only in the candidate
+        paired = {
+            entry: pair
+            for entry in expected
+            if (pair := _rename(entry)) and pair[0] in gone and pair[1] in added
+        }
+        unexplained = []
+        for entry, (old, new) in paired.items():
+            gone.discard(old)
+            added.discard(new)
+            used.add(entry)
+            if before[old] == after[new]:
+                notes.append(
+                    f"expected: {entry} ({expected[entry] or 'no reason given'})"
+                )
+            elif not any(
+                approves(row) and (row_covers(row, old) or row_covers(row, new))
+                for row in rows
+            ):
+                unexplained.append(f"{entry}: {before[old]} became {after[new]}")
         # (node id, text, one-sided): the id stays whole, because a parameter of an id can itself contain ": "
-        differences = [
-            (i, f"{i}: only in the baseline", True)
-            for i in sorted(set(before) - set(after))
-        ]
-        differences += [
-            (i, f"{i}: only in the candidate", True)
-            for i in sorted(set(after) - set(before))
-        ]
+        differences = [(i, f"{i}: only in the baseline", True) for i in sorted(gone)]
+        differences += [(i, f"{i}: only in the candidate", True) for i in sorted(added)]
         differences += [
             (i, f"{i}: {before[i]} became {after[i]}", False)
             for i in sorted(set(before) & set(after))
             if before[i] != after[i]
         ]
-        unexplained = []
         for nodeid, text, one_sided in differences:
             entry = next(
                 (e for e in (nodeid, nodeid.split("::", 1)[0]) if e in expected), None
diff --git a/tests/ci_support/test_selection_check.py b/tests/ci_support/test_selection_check.py
index fd66cd429..292b8b553 100644
--- a/tests/ci_support/test_selection_check.py
+++ b/tests/ci_support/test_selection_check.py
@@ -1104,6 +1104,115 @@ def test_the_compare_command_prints_the_expected_notes_and_exits_zero(
     assert "check compare: ok" in out
 
 
+OLD_B1 = "tests/b/test_b.py::test_b1"
+NEW_B1 = "tests/b/test_b.py::test_b1_renamed"
+RENAME_B1 = f"{OLD_B1} -> {NEW_B1}"
+
+
+def _b1_renamed(outcome):
+    """``BEFORE`` with ``test_b1`` under its new name, with ``outcome``."""
+    return {**{k: v for k, v in BEFORE.items() if k != OLD_B1}, NEW_B1: outcome}
+
+
+def _compare_command(cli, tmp_path, after_big, expected_text):
+    """``check --phase compare`` over made-up records of every real lane; returns the exit code."""
+    for lane, outcomes in {
+        "big": BEFORE,
+        "swarm-imm": {},
+        "swarm-inv": {},
+        "lint-serial": SERIAL_BEFORE,
+    }.items():
+        _outcome_folder(tmp_path, "base", outcomes, lane=lane)
+    candidate = {f"shard-{i}": {} for i in range(cli.lanes.load_lanes()["shards"])}
+    candidate["shard-0"] = after_big
+    candidate.update({"swarm-imm": {}, "swarm-inv": {}, "lint-serial": SERIAL_BEFORE})
+    for lane, outcomes in candidate.items():
+        _outcome_folder(tmp_path, "cand", outcomes, lane=lane)
+    expected = tmp_path / "expected.txt"
+    expected.write_text(expected_text, encoding="utf-8")
+    command = ["check", "--phase", "compare", "--expected", str(expected)]
+    command += ["--baseline-records", str(tmp_path / "base")]
+    command += ["--candidate-records", str(tmp_path / "cand")]
+    return cli.main(command)
+
+
+def test_the_command_accepts_a_rename_that_keeps_its_result(cli, tmp_path, capsys):
+    after = _b1_renamed("passed")
+    assert _compare_command(cli, tmp_path, after, f"{RENAME_B1}\tclearer name\n") == 0
+    assert f"expected: {RENAME_B1} (clearer name)" in capsys.readouterr().out
+
+
+@pytest.mark.parametrize("outcome", ["passed", "skipped"])
+def test_a_rename_with_the_same_result_is_one_note_that_names_both_ids(
+    cli, table, tmp_path, outcome
+):
+    problems, notes = _split_compare(
+        cli,
+        table,
+        tmp_path,
+        _by_shard(_b1_renamed(outcome)),
+        expected={RENAME_B1: "renamed"},
+        before={**BEFORE, OLD_B1: outcome},
+    )
+    assert problems == [] and notes == [f"expected: {RENAME_B1} (renamed)"]
+
+
+@pytest.mark.parametrize(
+    "old, new, rows, accepted",
+    [
+        ("passed", "skipped", [], False),
+        ("skipped", "passed", [], False),
+        ("skipped", "passed", [{"node_ids": [OLD_B1], "action": "reduce"}], True),
+        ("skipped", "passed", [{"node_ids": [NEW_B1], "action": "reduce"}], True),
+    ],
+)
+def test_a_rename_with_a_changed_result_needs_a_ledger_row(
+    cli, table, tmp_path, old, new, rows, accepted
+):
+    problems, _ = _split_compare(
+        cli,
+        table,
+        tmp_path,
+        _by_shard(_b1_renamed(new)),
+        rows=rows,
+        expected={RENAME_B1: ""},
+        before={**BEFORE, OLD_B1: old},
+    )
+    if accepted:
+        assert problems == []
+    else:
+        assert len(problems) == 1
+        assert f"{RENAME_B1}: {old} became {new}" in problems[0]
+
+
+@pytest.mark.parametrize(
+    "before, after, difference",
+    [
+        # the old id is still collected
+        (BEFORE, {**BEFORE, NEW_B1: "passed"}, f"{NEW_B1}: only in the candidate"),
+        # the new id was there before
+        (
+            {**BEFORE, NEW_B1: "passed"},
+            _b1_renamed("passed"),
+            f"{OLD_B1}: only in the baseline",
+        ),
+    ],
+)
+def test_a_rename_line_that_does_not_apply_is_unused_and_hides_nothing(
+    cli, table, tmp_path, before, after, difference
+):
+    problems, notes = _split_compare(
+        cli,
+        table,
+        tmp_path,
+        _by_shard(after),
+        expected={RENAME_B1: ""},
+        before=before,
+    )
+    assert len(problems) == 1 and difference in problems[0]
+    assert notes == [f"unused expected entry: {RENAME_B1}"]
+
+
 def test_the_expected_file_is_read_with_a_tab_before_the_reason(cli, tmp_path):
     path = tmp_path / "expected.txt"
     entry = "tests/a/test_a.py::test_x[a # b]"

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
