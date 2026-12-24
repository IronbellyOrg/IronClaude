dad577c70f8575b867b924ec86638edd2443d657
Review one task for spec compliance.

Task brief: ## Task 4: Describe rename lines and the result rules in the developer guide

Depends on: Task 3

In `docs/developer-guide/test-suite-and-ci.md`, rewrite the compare part of the `check` bullet (line 88). Say how to write `old-id -> new-id` with the optional tab and reason, that the two results are compared inside one lane or lane group, that the expected file never accepts a changed result while a ledger row still can, and that a new test that did not pass is refused whatever the expected file or the ledger says, unless a rename line pairs it with an old test with the same result. Remove the unqualified claim "a changed outcome is never accepted".

Covers: REQ-1691005

Acceptance criteria:
T4.AC1: Every sentence about compare in that bullet is true of the code after Task 3.
T4.AC2: The bullet shows the rename line format.
T4.AC3: No other section of the guide changes.
Global constraints: - Change only the compare phase of `scripts/ci_selection.py` (`load_expected`, `check_compare`, their docstrings and the compare help text), its tests in `tests/ci_support/test_selection_check.py`, and the compare sentence of `docs/developer-guide/test-suite-and-ci.md`. Another branch edits the same script at the same time.
- Do not edit `tests/ci_support/ledger.yaml`.
- A ledger row that accepts a changed result under an unchanged name keeps doing so.
- Keep the signatures of `load_expected` (returns entry to reason) and `check_compare`.
- A rename pair applies inside one compared entry (one lane or lane group). A test renamed across entries is not paired; if its new result is not `passed` the comparison fails.
- The new-test rule is per compared entry, as "only in the candidate" already is: a test that did not pass and moved to another lane is refused too. The ledger holds no `move` row today.
Start sha: dad577c70f8575b867b924ec86638edd2443d657
Diff against the start snapshot: diff --git a/docs/developer-guide/test-suite-and-ci.md b/docs/developer-guide/test-suite-and-ci.md
index 4283a81a7..5f5f71ec1 100644
--- a/docs/developer-guide/test-suite-and-ci.md
+++ b/docs/developer-guide/test-suite-and-ci.md
@@ -85,7 +85,13 @@ The planner `plan` ("Plan the shards") checks the plan and runs `partition`; it
 `scripts/ci_selection.py` uses only the standard library and PyYAML. Exit code 0 is ok, 1 is a failed check and 2 is an unreadable input; `--json` prints JSON for machines. Its subcommands:
 
 - `scripts/ci_selection.py inventory` lists the test files that should run (the files under `testpaths`, minus the exclusions).
-- `scripts/ci_selection.py check --phase plan|job|summary|compare` is the completeness check. `plan` needs every test file in exactly one lane, `job` compares one lane's record with its planned files, its marker expression and the ledger, `summary` needs a current record of every lane of the run, and `compare` lists every difference between a candidate and a baseline, comparing the lanes of one group as one entry (the baseline's folder `ci-record-<group>`, the one-lane record of the unchanged workflow, against the merged shard records); `--expected FILE` names the files or ids (one per line, an optional reason after a tab) whose one-sided difference is accepted and printed as a note, and a changed outcome is never accepted. `--baseline` (job and summary) records the run and does not evaluate it.
+- `scripts/ci_selection.py check --phase plan|job|summary|compare` is the completeness check. `plan` needs every test file in exactly one lane, `job` compares one lane's record with its planned files, its marker expression and the ledger, `summary` needs a current record of every lane of the run, and `compare` checks a candidate's collected tests and their results against a baseline's. `--baseline` (job and summary) records the run and does not evaluate it. `compare` works on one unit at a time: the lanes of one group together are one unit, and a lane without a group is a unit of its own. The candidate side of a group is the merged records of its lanes. The baseline side of a group is the folder `ci-record-<group>` (the one-lane record of the unchanged workflow) when it holds a `record.json`, and the merged records of the same lanes otherwise. A test that is on only one side of a unit, or whose result changed, fails the check unless the `--expected FILE` or a ledger row accepts it, by these rules:
+  - A ledger row counts only when its action is `drop`, `merge`, `move` or `reduce` and it names the test's id or its whole file (for a rename line that applies, the old or the new one). A `keep` row accepts no difference.
+  - The expected file has one entry per line: a whole test file path, a full node id, or a rename written `old-id -> new-id` with two full node ids (for example `tests/a/test_a.py::test_old -> tests/a/test_a.py::test_new`), each optionally followed by a tab and a reason. Blank lines and lines that start with `#` are skipped. A test on only one side of a unit is accepted and printed as a note when its id or its whole file is listed, unless a rule below refuses it.
+  - A rename line applies in a unit when the old id is only in the baseline side and the new id only in the candidate side of that unit. The two results are then compared. The same result is accepted and printed as a note, unless the last rule refuses it. A changed result needs a ledger row when the new result is `passed`, and is refused whatever the ledger says when it is not. A rename line that applies in no unit accepts nothing and is printed as unused. Two rename lines with the same old id, or the same new id, are an input error, even when the lines are identical.
+  - The expected file never accepts a changed result of a test that has the same id on both sides of a unit, or of a rename line that applies. A ledger row still can, except for a rename whose new result is not `passed`. An old and a new id listed on two separate lines are not paired, so their results are not compared with each other.
+  - A test that is only in the candidate side of a unit and whose result is not `passed` is refused whatever the expected file or the ledger says, unless a rename line that applies pairs it with an old test with the same result. So a skipped test that moves into a unit whose baseline does not hold its id is refused. A move between two lanes of one group is not a difference by itself.
+  - The check fails when a candidate record lists the file of an expected entry (for a rename, the new id's file) as skipped as a whole, whatever the ledger says and whether or not a rename line applies, because that record holds no test ids for the file. A new file that is skipped as a whole and is not the file of such an entry is not reported.
 - `scripts/ci_selection.py ledger --validate` checks the ledger, and `ledger --markdown` prints it as a table for a pull request.
 - `scripts/ci_selection.py partition [--shards K] [--index i]` assigns whole files to shards from the timing record, through the one function `shard_bins`. With no option it reads `shards` from `tests/ci_support/lanes.yaml`; an explicit `--shards` still overrides it and never goes through the table. The planner and the shard jobs call it with no option.
 - `scripts/ci_selection.py timings --from DIR` regenerates the timing record `tests/ci_support/timings.json` from the `timing-*.json` files of a run; it is the one regeneration command, and the record stays frozen from the first matched baseline run to the last final run.
diff --git a/scripts/ci_selection.py b/scripts/ci_selection.py
index 4d3d3f997..d2faa3cbd 100644
--- a/scripts/ci_selection.py
+++ b/scripts/ci_selection.py
@@ -994,12 +994,16 @@ def load_expected(path: str | Path) -> dict[str, str]:
             f"cannot read the expected-differences file {path}: {exc}"
         ) from exc
     entries: dict[str, str] = {}
+    # collected per line: ``entries`` holds a repeated rename line only once
+    renames: list[tuple[str, str]] = []
     for line in text.splitlines():
         if not line.strip() or line.startswith("#"):
             continue
         entry, _, reason = line.partition("\t")
-        entries[entry.strip()] = reason.strip()
-    renames = [pair for pair in map(_rename, entries) if pair]
+        entry = entry.strip()
+        entries[entry] = reason.strip()
+        if pair := _rename(entry):
+            renames.append(pair)
     for side, ids in zip(("old", "new"), zip(*renames)):
         twice = sorted({i for i in ids if ids.count(i) > 1})
         if twice:
diff --git a/tests/ci_support/test_selection_check.py b/tests/ci_support/test_selection_check.py
index e781c85f5..a4cbea4bf 100644
--- a/tests/ci_support/test_selection_check.py
+++ b/tests/ci_support/test_selection_check.py
@@ -1356,7 +1356,9 @@ def test_an_id_that_spells_out_a_rename_line_is_read_as_one(cli):
 
 
 @pytest.mark.parametrize("shared", ["", "[a[b]"])
-@pytest.mark.parametrize("second", [("test_a1", "test_a3"), ("test_a3", "test_a2")])
+@pytest.mark.parametrize(
+    "second", [("test_a1", "test_a3"), ("test_a3", "test_a2"), ("test_a1", "test_a2")]
+)
 def test_two_rename_lines_that_reuse_an_id_are_unreadable_input(
     cli, tmp_path, second, shared
 ):

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/developer-guide/test-suite-and-ci.md b/docs/developer-guide/test-suite-and-ci.md
index a78e05d09..5f5f71ec1 100644
--- a/docs/developer-guide/test-suite-and-ci.md
+++ b/docs/developer-guide/test-suite-and-ci.md
@@ -85,12 +85,13 @@ The planner `plan` ("Plan the shards") checks the plan and runs `partition`; it
 `scripts/ci_selection.py` uses only the standard library and PyYAML. Exit code 0 is ok, 1 is a failed check and 2 is an unreadable input; `--json` prints JSON for machines. Its subcommands:
 
 - `scripts/ci_selection.py inventory` lists the test files that should run (the files under `testpaths`, minus the exclusions).
-- `scripts/ci_selection.py check --phase plan|job|summary|compare` is the completeness check. `plan` needs every test file in exactly one lane, `job` compares one lane's record with its planned files, its marker expression and the ledger, `summary` needs a current record of every lane of the run, and `compare` checks a candidate's collected tests and their results against a baseline's, comparing the lanes of one group as one entry (the baseline's folder `ci-record-<group>`, the one-lane record of the unchanged workflow, against the merged shard records). `--baseline` (job and summary) records the run and does not evaluate it. In `compare`, a difference needs a ledger row unless the `--expected FILE` covers it, and some differences no file or row can accept:
-  - The file has one entry per line: a whole test file path, a full node id, or a rename written `old-id -> new-id` with two full node ids (for example `tests/a/test_a.py::test_old -> tests/a/test_a.py::test_new`), each optionally followed by a tab and a reason. A listed file or id found on one side only is accepted and printed as a note, apart from the refusals below.
-  - A rename line applies when, inside one lane or lane group, the old id is only in the baseline and the new id only in the candidate. Their two results are then compared: the same result is a note, a changed one needs a ledger row. A rename line that does not apply is printed as unused. Two rename lines with the same old id, or the same new id, are an input error.
-  - The expected file never accepts a changed result. A ledger row still can, for a test that kept its name, or for a rename whose new result is `passed`.
-  - A test found only in the candidate that did not pass is refused whatever the expected file or the ledger says, unless a rename line pairs it with an old test with the same result. So a skipped test that moves to another lane or lane group is refused too.
-  - An entry whose file (for a rename, the new id's file) the candidate skipped as a whole fails, because its tests have no result. A file skipped as a whole has no test ids, so a new one that the expected file does not list is not seen.
+- `scripts/ci_selection.py check --phase plan|job|summary|compare` is the completeness check. `plan` needs every test file in exactly one lane, `job` compares one lane's record with its planned files, its marker expression and the ledger, `summary` needs a current record of every lane of the run, and `compare` checks a candidate's collected tests and their results against a baseline's. `--baseline` (job and summary) records the run and does not evaluate it. `compare` works on one unit at a time: the lanes of one group together are one unit, and a lane without a group is a unit of its own. The candidate side of a group is the merged records of its lanes. The baseline side of a group is the folder `ci-record-<group>` (the one-lane record of the unchanged workflow) when it holds a `record.json`, and the merged records of the same lanes otherwise. A test that is on only one side of a unit, or whose result changed, fails the check unless the `--expected FILE` or a ledger row accepts it, by these rules:
+  - A ledger row counts only when its action is `drop`, `merge`, `move` or `reduce` and it names the test's id or its whole file (for a rename line that applies, the old or the new one). A `keep` row accepts no difference.
+  - The expected file has one entry per line: a whole test file path, a full node id, or a rename written `old-id -> new-id` with two full node ids (for example `tests/a/test_a.py::test_old -> tests/a/test_a.py::test_new`), each optionally followed by a tab and a reason. Blank lines and lines that start with `#` are skipped. A test on only one side of a unit is accepted and printed as a note when its id or its whole file is listed, unless a rule below refuses it.
+  - A rename line applies in a unit when the old id is only in the baseline side and the new id only in the candidate side of that unit. The two results are then compared. The same result is accepted and printed as a note, unless the last rule refuses it. A changed result needs a ledger row when the new result is `passed`, and is refused whatever the ledger says when it is not. A rename line that applies in no unit accepts nothing and is printed as unused. Two rename lines with the same old id, or the same new id, are an input error, even when the lines are identical.
+  - The expected file never accepts a changed result of a test that has the same id on both sides of a unit, or of a rename line that applies. A ledger row still can, except for a rename whose new result is not `passed`. An old and a new id listed on two separate lines are not paired, so their results are not compared with each other.
+  - A test that is only in the candidate side of a unit and whose result is not `passed` is refused whatever the expected file or the ledger says, unless a rename line that applies pairs it with an old test with the same result. So a skipped test that moves into a unit whose baseline does not hold its id is refused. A move between two lanes of one group is not a difference by itself.
+  - The check fails when a candidate record lists the file of an expected entry (for a rename, the new id's file) as skipped as a whole, whatever the ledger says and whether or not a rename line applies, because that record holds no test ids for the file. A new file that is skipped as a whole and is not the file of such an entry is not reported.
 - `scripts/ci_selection.py ledger --validate` checks the ledger, and `ledger --markdown` prints it as a table for a pull request.
 - `scripts/ci_selection.py partition [--shards K] [--index i]` assigns whole files to shards from the timing record, through the one function `shard_bins`. With no option it reads `shards` from `tests/ci_support/lanes.yaml`; an explicit `--shards` still overrides it and never goes through the table. The planner and the shard jobs call it with no option.
 - `scripts/ci_selection.py timings --from DIR` regenerates the timing record `tests/ci_support/timings.json` from the `timing-*.json` files of a run; it is the one regeneration command, and the record stays frozen from the first matched baseline run to the last final run.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T4.AC1 at=docs/developer-guide/test-suite-and-ci.md:90 anchor="Every sentence about compare in that bullet is true of the code after Task 3." anchor=scripts/ci_selection.py:1001 chk=y,y,n,n family=duplicate-rename-claim fix=Replace the last sentence with "Rename lines that share an old id or a new id but name different renames are an input error; the same rename written twice is read once, and the last reason is kept." covers="Every sentence about compare in that bullet is true of the code after Task 3." first=A1 origin=new: The guide says two rename lines with the same old id or new id are an input error. That is false when both lines name the same rename, with the same or different reasons. The expected file is read into a lookup keyed by the rename, so the second line silently replaces the first (`scripts/ci_selection.py:996-1001`), and the duplicate check only sees one (`scripts/ci_selection.py:1002-1008`).
F2.1 sev=blocking trigger=B1 ac=T4.AC1 at=docs/developer-guide/test-suite-and-ci.md:92 anchor="Every sentence about compare in that bullet is true of the code after Task 3." anchor=scripts/ci_selection.py:1090 chk=y,y,n,n family=shard-move-claim fix=Replace the last sentence of that line with "So a skipped test that moves to a different compared entry (a lane outside any group, or another lane group) is refused too; a move between the lanes of one group is not refused for moving." covers="Every sentence about compare in that bullet is true of the code after Task 3." first=A1 origin=late: The guide says a skipped test that moves to "another lane or lane group" is refused. That is false for a move between two lanes of the same group. The code merges all lanes of a group before comparing (`scripts/ci_selection.py:1090-1101`, `1133-1146`), so the test is not seen as new. This applies to the 13 shard lanes, which all belong to the group `big` (`tests/ci_support/lanes.yaml:19`, `26-32`). The wording follows the plan's own constraint ("moved to another lane is refused too"), and line 88 does say a group is compared as one entry, but the sentence as written is still wrong for shard lanes.

Saved-probe re-check hit locations (may be empty): docs/developer-guide/test-suite-and-ci.md:88, 91, 93; scripts/ci_selection.py:988, 996-1012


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
