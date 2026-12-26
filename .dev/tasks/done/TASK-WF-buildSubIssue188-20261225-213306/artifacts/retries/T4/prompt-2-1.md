e26b6d315bf4813dc5dc561ca89d282c6e4368e2
Review one task for spec compliance.

Task brief: 
## Task 4: Add the `counts` command to `run.py` and print the table

Depends on: Task 2, Task 3

Change `.dev/eval-workspaces/exp-subtract-first/run.py`: add `counts(root: Path = cases.ROOT, frozen: Path = HERE / "frozen") -> int` and the command `counts` in `main` (line 94), next to `prepare` and `save`, which stay as they are. Add the command's tests to `.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py` and extend `test_help_lists_the_commands` in `.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py` (line 327) to expect `counts` too.

Input. `counts` reads `<frozen>/snapshot-list.tsv`: tab-separated text whose first line is the header `package`, `task`, `start_tree`, `failed_tree`, `accepted_tree`, followed by one line per usable past case (42 today). `task` is a bare number; a snapshot that was never saved is the word `none`. It also reads `<frozen>/cases.json` and marks a row as drawn when `<package>/T<task>` is a key under `cases`. When either file is absent, or a line of the list does not have five fields, the command prints a clear message on the error stream, prints no table and returns 2.

The moment the counter answers for. A past case is replayed at its third attempt, which sees attempts 1 and 2 only (`cases.py` lines 214 and 215). So for each row:

- The task's review folder is `<root>/.dev/tasks/<where>/<package>/artifacts/retries/T<task>/`, where `<where>` is the first of `done`, `to-do` and `archive` under which the folder `<package>` exists. When none exists the row's counter figures are `unknown`.
- The fixes already sent at that moment are `review-1.md` (the fix sent after the first attempt) and every file in the folder named `repair-2-<digits>.md` (a repair sent during the second round), in that order. `review-1.md` is always passed to `counter.same_place`, whether it exists or not.
- The next fix, the one the third attempt receives, is `counter.next_fix(<folder>/review-2.md, [<folder>/review-1.md, <the repair-2 files>])` (second review, M2).
- Nothing else in the folder is read: not `review-3.md` or later, not `repair-3-<digits>.md` or later, and no file of another name. Those were written after the replayed moment or are not fixes. A second-round repair that passed cannot be counted twice here: a listed case has a third attempt (`cases.py` line 51), and a passed repair ends the task in attempt 2 (second review, M6).
- `trees` is the row's start, failed and accepted snapshot, each replaced by `None` when it is the word `none` or when `cases.kinds` does not report it as `tree`.

Added lines. Past cases are counted with one closed exclude list, kept as the constant `PAST` in `run.py`. These are the records the building run itself wrote, not work the task delivered:

- `.dev/tasks/*/*/progress.md` (the run's ledger);
- `.dev/tasks/*/*/artifacts/retries/**` (review, repair, prompt and attempt files, and the briefs that sit flat beside the task folders);
- `.dev/tasks/*/*/artifacts/diffs/**`, `.dev/tasks/*/*/artifacts/review-diffs/**` and `.dev/tasks/*/*/artifacts/superseded-prompts/**` (the diffs and prompts the run saved for its reviewers);
- `.dev/tasks/*/*/artifacts/codegraph.md` (the run's code lookup note);
- `.dev/decisions/**` (the decision ledger the run appends to).

The first `*` after `.dev/tasks/` is `done`, `to-do` or `archive` and the second is the package folder, so the ledger and the code lookup note are left out only directly inside a package (second review, M3).

Every other file is counted, including delivered files under `.dev/` such as files under `.dev/issues/` and the evidence files a task wrote into its package's `artifacts/` folder.

Output. One row per line of the list, in the list's order, with these columns:

- the case id `<package>/T<task>`, and `drawn` or `-`;
- "after the failed second attempt": lines added from the start snapshot to the failed snapshot, as `total` (`code`/`tests`) from `size.added_between(root, start, failed, PAST)`, or `missing` when one of the two snapshots is missing;
- "accepted version": the same from the start snapshot to the accepted snapshot, or `missing`;
- "same place": the highest count in the result of `counter.same_place`, `0` when the result is empty, or `unknown` when the result holds an `"unknown"`;
- "due": the number of places that `counter.due` returns and that the next fix names again, or `unknown` when the same-place result or the next fix is `"unknown"`;
- "past third": the number of places whose count is 3 or more, or `unknown`;
- "file only": the same-place figure and the due figure once more with `family=False`, written as `<highest>/<due>`, or `unknown`;
- "note": the reason for every `missing` or `unknown` in the row (for example `failed snapshot none`, `review-1.md missing`, `review-2.md missing`, `finding without family=`, `no review folder`), else empty.

After the rows the command prints one summary line: the number of rows; how many have a known same-place result and, of those, how many have a due figure of 1 or more; and the same two numbers for the file-only count. The limit sentence of the Constraints follows the summary line (second review, M5). The command writes no file and returns 0.

Then run the command once in this checkout and keep its output as evidence. The run only reads objects and files; it starts no model.

Acceptance criteria:
- A test in `tests/test_counter.py` builds a throwaway repository under `tmp_path` with a `frozen` folder (a list of two cases and a `cases.json` that holds the first one) and review files for the first case, and shows that `run.counts(repo, frozen)` returns 0 and that the first row holds the case id, the mark `drawn`, the expected added-line figures for both snapshots, the expected same-place count, the due figure, the past-third figure and the file-only figures; the second row holds the mark `-`.
- A test shows the exclude list at work: the accepted snapshot of the case adds lines to `.dev/tasks/to-do/<package>/progress.md`, to a file under `.dev/tasks/to-do/<package>/artifacts/retries/`, to the brief `.dev/tasks/to-do/<package>/artifacts/retries/T1_brief-3.md`, to a file two levels below `artifacts/retries/` there, and to the delivered files `.dev/issues/9/note.md` and `artifacts/evidence/progress.md` of the same package; only the lines of the two delivered files are in the printed total (second review, M3).
- A test shows that a row whose accepted snapshot is the word `none` prints `missing` for that figure and `unknown` for the counter figures, names the reason in the note column, and that the command still returns 0 and prints the other rows.
- A test shows a missing earlier review: the folder holds `review-2.md` but no `review-1.md`; the same-place figure is `unknown`, not a number, and the note names `review-1.md`. A second case of the same test has no `review-2.md`: the due figure is `unknown`.
- A test shows the repair shapes in the table. A failed repair (`review-1.md` and `repair-2-1.md` name one place, `review-2.md` holds the status line `open` for the repaired finding): same place 2, due 1. A repair that passed (finding M1: the same files, but `review-2.md` holds only the `resolved` status line for the repaired finding and no blocking finding line): same place 2, due 0.
- A test shows that files of other names and of later rounds change nothing: adding `prompt-1-1.md`, `review-3.md` and `repair-3-1.md`, each with a blocking finding line for the same place, leaves the row exactly as it was.
- A test shows that an absent `snapshot-list.tsv`, and likewise an absent `cases.json`, gives the return value 2, a message on the error stream and no table.
- A test shows that `run.counts` writes nothing, by the content comparison over the whole `tmp_path` that the Constraints describe; the throwaway repository with its `.git` folder is inside the compared area.
- `test_help_lists_the_commands` passes with `counts` in the expected set, and the existing tests of `prepare` and `save` in `tests/test_cases.py` still pass unchanged.
- `uv run python .dev/eval-workspaces/exp-subtract-first/run.py counts` is run in this checkout; its full output is saved as `./artifacts/t4-table.log` and shows one row for each of the 42 lines of `frozen/snapshot-list.tsv` plus the summary line and the limit sentence (second review, M5). A figure that prints `missing` or `unknown` is left as it is, not repaired.
- `./artifacts/t4-lines.log` holds the line counts (`wc -l`) of `cases.py`, `run.py`, `size.py`, `counter.py` and `conftest.py` (the code files) and of `tests/test_cases.py`, `tests/test_size.py` and `tests/test_counter.py` (the test files), with one total for code and one for the whole folder. The code total is compared with 1,300 in that file. If the code total is above 1,300, this task is not complete: stop and ask the coordinator how to cut, and commit nothing.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the failing-first run is saved as `./artifacts/t4-red.log`, the passing run as `./artifacts/t4-green.log`.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-subtract-first/run.py:94
Global constraints: 
## Constraints

- The rules come from `.dev/issues/1670/sub-issues/02-size-and-same-place-counters.md` (the sub-issue), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the specification: sections 5.6 and 5.8, requirement FR-12) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` (the design: section 4, and line 184 for the line limit). Read the cited section before building a task.
- New and changed files are only these, all under `.dev/eval-workspaces/exp-subtract-first/`: `size.py`, `counter.py`, `tests/test_size.py`, `tests/test_counter.py` (new) and `run.py`, `tests/test_cases.py` (changed). No file under `src/` changes. No installed command, skill, agent or hook changes. No new dependency: Python standard library plus imports from this folder.
- No model call anywhere in this plan.
- Reuse, do not rewrite: `git`, `kinds`, `ROOT` and `CODE` of `.dev/eval-workspaces/exp-subtract-first/cases.py` (lines 30, 35, 19 and 20). A test file is a file under a `tests/` folder; a code file ends in one of `cases.CODE` and is not under `tests/` (the rule `cases.census` already uses).
- Tests run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`. Use `uv` for every Python command. Each test named in a task is written first and seen to fail before the code that makes it pass.
- Tests never read this repository's own history or review files: they build small folders, a small throwaway repository and small review files under pytest's `tmp_path`.
- How a test shows that nothing was written: it builds a mapping from every file path under the whole `tmp_path` (the `.git` folder of a throwaway repository included) to the sha256 of the file's content, once before the call and once after, and compares the two mappings. Between the two readings the test runs nothing but the call under test.
- `counter.py` is pure (specification section 5.8, FR-12): it imports nothing that starts a process, writes no file and runs no command; it only reads the review files it is given.
- `size.py` writes no file. It starts one read-only program, the git comparison by which the specification defines the count (section 5.6: the first column of `git diff --no-renames --numstat`). The sub-issue's acceptance check 3 says "Neither function writes a file or starts a process"; for `added_lines` that sentence and the specification's definition cannot both hold word for word. This plan keeps the git comparison, and Task 1 does not start before the coordinator's answer on this point is recorded.
- The replay does not call the counter. Nothing in this plan chooses a case, gates a run or changes `frozen/cases.json`, `frozen/snapshots.json` or `frozen/snapshot-list.tsv`.
- Never invent a figure: a case whose snapshot or review is missing is printed with the word `unknown` or `missing`, never with a number.
- Line limit (design line 184): only code files count against the limit of 1,300 lines for all eight parts; test lines are reported beside them. The folder holds 329 lines of code (`cases.py` 215, `run.py` 108, `conftest.py` 6) and 330 lines of tests after part 1. This part is expected to add about 180 lines of code and about 250 lines of tests; that expectation is not a stop rule. The stop rule is in Task 4.
- No value of the two open owner decisions (the pass rule and the model seats) is written anywhere in this part.
- A limit of the counter, printed under the table of Task 4 as one sentence (second review, M5): earlier fixes are only those recorded in `review-1.md` and the second-round repair files, so an edit with no repair file is not counted, and the next fix is read from `review-2.md`, not from the third attempt's brief.
Start sha: e26b6d315bf4813dc5dc561ca89d282c6e4368e2
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-subtract-first/run.py b/.dev/eval-workspaces/exp-subtract-first/run.py
index 616904b41..1ec667b64 100644
--- a/.dev/eval-workspaces/exp-subtract-first/run.py
+++ b/.dev/eval-workspaces/exp-subtract-first/run.py
@@ -9,6 +9,8 @@ import sys
 from pathlib import Path
 
 import cases
+import counter
+import size
 
 from superclaude.cli.review.decide.eval.runner_env import (
     atomic_write,
@@ -20,6 +22,16 @@ ROLES = cases.ROLES
 HERE = Path(__file__).resolve().parent
 SEED = "exp-subtract-first"
 LIST = ".dev/issues/1670/worker-spec/snapshot-list.tsv"
+UNKNOWN = counter.UNKNOWN
+# records the building run of a past case wrote itself: not work the task delivered, so not counted as added lines
+PAST = (".dev/tasks/*/*/progress.md", ".dev/tasks/*/*/artifacts/retries/**", ".dev/tasks/*/*/artifacts/diffs/**",
+        ".dev/tasks/*/*/artifacts/review-diffs/**", ".dev/tasks/*/*/artifacts/superseded-prompts/**",
+        ".dev/tasks/*/*/artifacts/codegraph.md", ".dev/decisions/**")
+COLUMNS = ("case", "drawn", "after the failed second attempt", "accepted version", "same place", "due",
+           "past third", "file only", "note")
+LIMIT = ("Limit: earlier fixes are only those recorded in review-1.md and the second-round repair files, so an edit "
+         "with no repair file is not counted, and the next fix is read from review-2.md, not from the third "
+         "attempt's brief.")
 
 
 def prepare(root: Path = cases.ROOT, frozen: Path = HERE / "frozen", snapshot_list: Path | None = None) -> int:
@@ -96,6 +108,62 @@ def save(root: Path = cases.ROOT, frozen: Path = HERE / "frozen", private: Path
     return 1 if failed else 0
 
 
+def counts(root: Path = cases.ROOT, frozen: Path = HERE / "frozen") -> int:
+    """Print, for every listed past case, the lines it added and the earlier fixes to the same place."""
+    listed, drawn = frozen / "snapshot-list.tsv", frozen / "cases.json"
+    absent = [str(path) for path in (listed, drawn) if not path.is_file()]
+    rows = [] if absent else [line.split("\t") for line in listed.read_text().splitlines()[1:]]
+    if absent or any(len(row) != 5 for row in rows):
+        fault = f"{' and '.join(absent)} absent" if absent else f"a line of {listed} does not have five fields"
+        print(f"error: {fault}; no table printed", file=sys.stderr)
+        return 2
+    marked = json.loads(drawn.read_text())["cases"]
+    types = cases.kinds(root, [tree for row in rows for tree in row[2:]])
+
+    def added(start: str | None, final: str | None) -> str:
+        if not (start and final):
+            return "missing"
+        got = size.added_between(root, start, final, list(PAST))
+        return f"{got['total']} ({got['code']}/{got['tests']})"
+
+    out, dues = ["\t".join(COLUMNS)], {True: [], False: []}
+    for package, task, *ids in rows:
+        trees = [tree if types.get(tree) == "tree" else None for tree in ids]
+        why = [f"{role} snapshot {'none' if tree == 'none' else 'missing'}"
+               for role, tree, ok in zip(ROLES, ids, trees, strict=True) if not ok]
+        homes = [root / ".dev/tasks" / where / package for where in ("done", "to-do", "archive")]
+        home = next((path for path in homes if path.is_dir()), None)
+        folder = (home or homes[0]) / "artifacts/retries" / f"T{task}"
+        # the replayed third attempt saw only the first review and the repairs of the second round
+        repairs = sorted((p for p in folder.glob("repair-2-*.md") if p.stem[9:].isdigit()), key=lambda p: int(p.stem[9:]))
+        sent, second = [folder / "review-1.md", *repairs], folder / "review-2.md"
+        why += [f"{p.name} missing" for p in (sent[0], second) if not p.is_file()] if home else ["no review folder"]
+        cells = {}
+        for family in (True, False):
+            got, coming = counter.same_place(sent, trees, family), counter.next_fix(second, sent, family)
+            if UNKNOWN in got.values():
+                cells[family] = [UNKNOWN] * 3
+                continue
+            due = UNKNOWN if coming == UNKNOWN else len(set(counter.due(got)) & coming)
+            cells[family] = [max(got.values(), default=0), due, sum(n >= 3 for n in got.values())]
+            dues[family].append(due)
+        # each unknown gets its own reason: a cause named above does not hide a second one
+        if cells[True][0] == UNKNOWN and all(trees) and sent[0].is_file():
+            why.append("finding without family=" if cells[False][0] != UNKNOWN else "finding without a usable at=")
+        if second.is_file() and any(c[0] != UNKNOWN and c[1] == UNKNOWN for c in cells.values()):
+            why.append("the next fix cannot be read from review-2.md")
+        case_id, only = f"{package}/T{task}", cells[False]
+        out.append("\t".join(map(str, [
+            case_id, "drawn" if case_id in marked else "-", added(trees[0], trees[1]), added(trees[0], trees[2]),
+            *cells[True], UNKNOWN if only[0] == UNKNOWN else f"{only[0]}/{only[1]}", ", ".join(why)])))
+
+    def tally(known: list) -> str:
+        return f"known in {len(known)}, due in {sum(d != UNKNOWN and d >= 1 for d in known)} of them"
+
+    print("\n".join([*out, f"{len(rows)} rows; same place {tally(dues[True])}; file only: {tally(dues[False])}.", LIMIT]))
+    return 0
+
+
 def main(argv: list[str] | None = None) -> int:
     parser = argparse.ArgumentParser(description=__doc__)
     commands = parser.add_subparsers(dest="command", required=True)
@@ -103,7 +171,10 @@ def main(argv: list[str] | None = None) -> int:
     one.add_argument("--snapshot-list", type=Path, help=f"list of protected snapshot ids (default: {LIST})")
     two = commands.add_parser("save", help="save the snapshot archives, write frozen/snapshots.json")
     two.add_argument("--case", action="append", help="also save this case id (a reserve that replaces a case)")
+    commands.add_parser("counts", help="print added lines and earlier same-place fixes of the past cases; writes nothing")
     args = parser.parse_args(argv)
+    if args.command == "counts":
+        return counts()
     if args.command == "save":
         return save(extra=args.case)
     return prepare(snapshot_list=args.snapshot_list)
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
index c8b8eb3fd..cf4d8baec 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
@@ -354,4 +354,4 @@ def test_inputs_refuse_a_brief_without_a_clean_criteria_block(repo, brief):
 def test_help_lists_the_commands(capsys):
     with pytest.raises(SystemExit):
         run.main(["--help"])
-    assert {"prepare", "save"} <= set(capsys.readouterr().out.split())
+    assert {"prepare", "save", "counts"} <= set(capsys.readouterr().out.split())
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py
index 253446249..393ab5c13 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py
@@ -1,10 +1,14 @@
 """Tests of counter.py and of the `counts` command. Every review file and repository is a throwaway under tmp_path."""
 
 import hashlib
+import json
+import shutil
+import subprocess
 from pathlib import Path
 
 import counter
 import pytest
+import run
 
 A, B = ("a.py", "fam"), ("b.py", "fam")
 UNKNOWN = "unknown"
@@ -115,3 +119,127 @@ def test_the_counter_is_pure(three, tmp_path):
     counter.due(counter.same_place([*three, tmp_path / "absent.md"], [None]))
     counter.next_fix(three[0], three[1:])
     assert state(tmp_path) == before
+
+
+PKG = "TASK-WF-x-1"
+HOME = f".dev/tasks/to-do/{PKG}"
+BASE = {"pkg/a.py": "a\n", "tests/test_a.py": "t\n"}
+FAILED = {"pkg/a.py": "a\nb\n", "tests/test_a.py": "t\nu\nv\n", "notes.md": "n\n"}  # 4 added: 1 code, 2 tests
+RECORDS = {f"{HOME}/progress.md": "l\n", f"{HOME}/artifacts/retries/T1/attempt.md": "r\n",
+           f"{HOME}/artifacts/retries/T1_brief-3.md": "b\n", f"{HOME}/artifacts/retries/T1/deep/x.md": "x\n"}
+DELIVERED = {".dev/issues/9/note.md": "d\n", f"{HOME}/artifacts/evidence/progress.md": "e\nf\n"}
+ACCEPTED = {**BASE, **RECORDS, **DELIVERED}  # only the 3 lines of the two delivered files count
+FAILED_REPAIR = {"review-1.md": [find("F1.1")], "repair-2-1.md": [find("F2.1")], "review-2.md": ["F2.1 open"]}
+
+
+def git(repo, *args):
+    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()
+
+
+def tree(repo, files):
+    """Id of a snapshot in the throwaway repository that holds exactly `files`."""
+    for old in [p for p in repo.iterdir() if p.name != ".git"]:
+        shutil.rmtree(old) if old.is_dir() else old.unlink()
+    for name, body in files.items():
+        (repo / name).parent.mkdir(parents=True, exist_ok=True)
+        (repo / name).write_text(body)
+    git(repo, "add", "-A", "-f")
+    return git(repo, "write-tree")
+
+
+def listing(frozen, *rows):
+    head = ["package", "task", "start_tree", "failed_tree", "accepted_tree"]
+    (frozen / "snapshot-list.tsv").write_text("".join("\t".join(row) + "\n" for row in (head, *rows)))
+
+
+@pytest.fixture
+def world(tmp_path):
+    """A throwaway repository with three snapshots, a frozen folder that lists two cases (the first one drawn)
+    and the review folder of the first case: (repo, frozen, review folder, the three snapshot ids)."""
+    repo, frozen = tmp_path / "repo", tmp_path / "frozen"
+    repo.mkdir()
+    frozen.mkdir()
+    git(repo, "init", "-q")
+    ids = [tree(repo, files) for files in (BASE, FAILED, ACCEPTED)]
+    tree(repo, {})
+    listing(frozen, [PKG, "1", *ids], [PKG, "2", *ids])
+    (frozen / "cases.json").write_text(json.dumps({"cases": {f"{PKG}/T1": {}}}))
+    folder = repo / HOME / "artifacts/retries/T1"
+    for name, lines in FAILED_REPAIR.items():
+        review(folder, name, *lines)
+    return repo, frozen, folder, ids
+
+
+def table(capsys, repo, frozen):
+    assert run.counts(repo, frozen) == 0
+    return [line.split("\t") for line in capsys.readouterr().out.splitlines()]
+
+
+def test_counts_prints_one_row_per_listed_case(world, capsys):
+    repo, frozen, _, _ = world
+    rows = table(capsys, repo, frozen)
+    # the run's own records in the accepted snapshot (ledger, retries files, brief) are not in its total of 3
+    assert rows[1] == [f"{PKG}/T1", "drawn", "4 (1/2)", "3 (0/0)", "2", "1", "0", "2/1", ""]
+    assert rows[2][:4] == [f"{PKG}/T2", "-", "4 (1/2)", "3 (0/0)"] and rows[2][4] == UNKNOWN
+    assert len(rows) == 5 and rows[3][0].startswith("2 rows; same place known in 1, due in 1 of them; file only")
+    assert rows[4][0].startswith("Limit: ")
+
+
+def test_repair_shapes_and_files_of_other_names_or_later_rounds(world, capsys):
+    repo, frozen, folder, _ = world
+    failed_repair = table(capsys, repo, frozen)
+    for name in ("prompt-1-1.md", "review-3.md", "repair-3-1.md", "repair-2-x.md"):
+        review(folder, name, find("F9.1"))
+    assert table(capsys, repo, frozen) == failed_repair
+    review(folder, "review-2.md", "F2.1 resolved")  # the repair passed: two earlier fixes, none due
+    assert table(capsys, repo, frozen)[1][4:8] == ["2", "0", "0", "2/0"]
+
+
+def test_a_missing_snapshot_prints_words_and_the_other_rows(world, capsys):
+    repo, frozen, _, ids = world
+    listing(frozen, [PKG, "1", ids[0], ids[1], "none"], [PKG, "1", ids[0], "0" * 39 + "1", ids[2]], [PKG, "1", *ids])
+    rows = table(capsys, repo, frozen)
+    assert rows[1][2:8] == ["4 (1/2)", "missing", UNKNOWN, UNKNOWN, UNKNOWN, UNKNOWN]
+    assert rows[1][8] == "accepted snapshot none"
+    assert rows[2][2:5] == ["missing", "3 (0/0)", UNKNOWN] and rows[2][8] == "failed snapshot missing"
+    assert rows[3][4:8] == ["2", "1", "0", "2/1"]
+
+
+def test_a_missing_review_gives_unknown_and_a_note(world, capsys):
+    repo, frozen, folder, _ = world
+    (folder / "review-1.md").unlink()
+    review(folder.parent / "T2", "review-1.md", find("F1.1"))
+    rows = table(capsys, repo, frozen)
+    assert rows[1][4] == UNKNOWN and "review-1.md missing" in rows[1][8]
+    assert rows[2][4:9] == ["1", UNKNOWN, "0", "1/unknown", "review-2.md missing"]
+    review(folder, "review-1.md", find("F1.1", family=None))
+    assert table(capsys, repo, frozen)[1][4:9] == [UNKNOWN, UNKNOWN, UNKNOWN, "2/1", "finding without family="]
+    (folder / "review-2.md").unlink()  # two causes in one row: each unknown keeps its own reason
+    assert table(capsys, repo, frozen)[1][7:9] == ["2/unknown", "review-2.md missing, finding without family="]
+    review(folder, "review-2.md", "F7.7 open")  # an id found in no file, and a first review without a snapshot
+    listing(frozen, [PKG, "1", *world[3]], [PKG, "1", world[3][0], "none", world[3][2]])
+    rows = table(capsys, repo, frozen)
+    assert rows[1][8] == "finding without family=, the next fix cannot be read from review-2.md"
+    assert rows[2][8] == "failed snapshot none"  # every figure of this row is unknown for that one reason
+    listing(frozen, ["TASK-WF-absent-1", "1", "none", "none", "none"])
+    assert table(capsys, repo, frozen)[1][8].endswith("no review folder")
+
+
+def test_an_absent_or_broken_input_file_prints_no_table(world, capsys):
+    repo, frozen, _, _ = world
+    (frozen / "snapshot-list.tsv").write_text("package\ttask\tstart_tree\tfailed_tree\taccepted_tree\nonly\tfour\tfields\there\n")
+    for absent in (None, "snapshot-list.tsv", "cases.json"):
+        if absent:
+            (frozen / absent).rename(frozen / "kept")
+        assert run.counts(repo, frozen) == 2
+        said = capsys.readouterr()
+        assert said.out == "" and "error:" in said.err and (absent or "five fields") in said.err
+        if absent:
+            (frozen / "kept").rename(frozen / absent)
+
+
+def test_counts_writes_nothing(world, tmp_path, capsys):
+    repo, frozen, _, _ = world
+    before = state(tmp_path)  # the repository and its .git folder are inside tmp_path
+    run.counts(repo, frozen)
+    assert state(tmp_path) == before
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-green-2.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-green-2.log
new file mode 100644
index 000000000..2360f6f9d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-green-2.log
@@ -0,0 +1,2 @@
+..................................................                       [100%]
+50 passed in 3.75s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-green.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-green.log
new file mode 100644
index 000000000..b221ad4b7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-green.log
@@ -0,0 +1,2 @@
+..................................................                       [100%]
+50 passed in 3.30s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-lines.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-lines.log
new file mode 100644
index 000000000..082ae39c2
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-lines.log
@@ -0,0 +1,15 @@
+code files:
+  215 .dev/eval-workspaces/exp-subtract-first/cases.py
+  184 .dev/eval-workspaces/exp-subtract-first/run.py
+   93 .dev/eval-workspaces/exp-subtract-first/size.py
+   95 .dev/eval-workspaces/exp-subtract-first/counter.py
+    6 .dev/eval-workspaces/exp-subtract-first/conftest.py
+  593 total
+test files:
+  357 .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
+  135 .dev/eval-workspaces/exp-subtract-first/tests/test_size.py
+  245 .dev/eval-workspaces/exp-subtract-first/tests/test_counter.py
+  737 total
+code total: 593 lines; limit 1,300 (design line 184); 593 is below 1,300, so the stop rule of this task does not apply.
+whole folder total (code files plus test files; the folder holds no prompt or hidden-check file yet): 593 + 737 = 1330 lines.
+The whole-folder total is above 1,300: by the coordinator decision on point 6 of the plan approval (message msg_31b9b3551f7b) this number goes to the coordinator before any further part is built.
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-red-2.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-red-2.log
new file mode 100644
index 000000000..3809b1f48
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-red-2.log
@@ -0,0 +1,12 @@
+...................................F..............                       [100%]
+=================================== FAILURES ===================================
+________________ test_a_missing_review_gives_unknown_and_a_note ________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py:218: in test_a_missing_review_gives_unknown_and_a_note
+    assert table(capsys, repo, frozen)[1][7:9] == ["2/unknown", "review-2.md missing, finding without family="]
+E   AssertionError: assert ['2/unknown',...2.md missing'] == ['2/unknown',...hout family=']
+E     
+E     At index 1 diff: 'review-2.md missing' != 'review-2.md missing, finding without family='
+E     Use -v to get more diff
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_counter.py::test_a_missing_review_gives_unknown_and_a_note
+1 failed, 49 passed in 94.48s (0:01:34)
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-red.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-red.log
new file mode 100644
index 000000000..d15a7c8c3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-red.log
@@ -0,0 +1,14 @@
+__________________________ test_counts_writes_nothing __________________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py:237: in test_counts_writes_nothing
+    run.counts(repo, frozen)
+    ^^^^^^^^^^
+E   AttributeError: module 'run' has no attribute 'counts'
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_help_lists_the_commands
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_counter.py::test_counts_prints_one_row_per_listed_case
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_counter.py::test_repair_shapes_and_files_of_other_names_or_later_rounds
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_counter.py::test_a_missing_snapshot_prints_words_and_the_other_rows
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_counter.py::test_a_missing_review_gives_unknown_and_a_note
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_counter.py::test_an_absent_or_broken_input_file_prints_no_table
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_counter.py::test_counts_writes_nothing
+7 failed, 43 passed in 3.58s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-table.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-table.log
new file mode 100644
index 000000000..f1a0afe4d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-table.log
@@ -0,0 +1,45 @@
+case	drawn	after the failed second attempt	accepted version	same place	due	past third	file only	note
+TASK-WF-designSpec-20261217-230952/T22	-	168 (0/168)	172 (0/172)	1	0	0	1/0	
+TASK-WF-designSpec-20261217-230952/T4	-	4628 (490/0)	11005 (914/0)	1	0	0	2/1	
+TASK-WF-designSpec-20261222-030233/T4	-	96 (0/96)	91 (0/91)	1	0	0	1/0	
+TASK-WF-designSpec-20261222-222717/T3	-	88 (0/86)	130 (0/128)	1	0	0	1/0	
+TASK-WF-designSpec-20261223-003354/T16	drawn	789 (208/581)	807 (208/599)	1	0	0	1/0	
+TASK-WF-designSpec-20261223-003354/T28	-	357 (0/156)	499 (0/289)	1	0	0	1/0	
+TASK-WF-designSpec-20261223-003354/T5	drawn	948 (442/506)	1126 (485/641)	1	0	0	1/0	
+TASK-WF-designSpec-20261224-005112/T1	drawn	283 (36/144)	312 (36/173)	1	0	0	1/0	
+TASK-WF-designSpecR1-20261212-013003/T6	-	219 (0/208)	242 (0/231)	1	0	0	1/0	
+TASK-WF-designSpecR1-20261223-001711/T7	drawn	436 (106/246)	460 (106/270)	1	0	0	1/0	
+TASK-WF-designSpecR1-20261223-034832/T11	-	294 (0/206)	431 (1/288)	1	0	0	1/0	
+TASK-WF-designSpecR1-20261223-034832/T14	drawn	187 (76/93)	190 (76/93)	1	0	0	1/0	
+TASK-WF-designSpecR1-20261223-034832/T15	drawn	206 (33/145)	213 (34/148)	1	0	0	1/0	
+TASK-WF-designSpecR1-20261223-034832/T17	-	144 (1/107)	661 (118/480)	1	0	0	1/0	
+TASK-WF-designSpecR1-20261223-034832/T5	-	1566 (804/742)	2093 (912/1136)	2	1	0	2/1	
+TASK-WF-designSpecRev1-20261217-230307/T10	drawn	1362 (293/810)	1756 (293/879)	1	0	0	1/0	
+TASK-WF-designSpecRev1-20261217-230307/T20	drawn	1761 (416/877)	1788 (418/891)	1	0	0	1/0	
+TASK-WF-fixC4C5Brief-20261223-070222/T1	drawn	995 (122/147)	1104 (135/174)	2	0	0	2/1	
+TASK-WF-issue1438HashFre-20261222-201200/T16	-	153 (0/71)	175 (0/80)	1	0	0	1/0	
+TASK-WF-issue1438HashFre-20261222-201200/T17	-	198 (0/183)	missing	unknown	unknown	unknown	unknown	accepted snapshot none
+TASK-WF-issueSummary-20261224-032925/T1	drawn	367 (179/188)	387 (182/205)	1	0	0	1/0	
+TASK-WF-issueSummary-20261224-063005/T1	drawn	130 (57/63)	146 (63/73)	1	0	0	1/0	
+TASK-WF-issueSummary-20261224-064144/T5	-	72 (0/48)	351 (0/78)	1	0	0	1/0	
+TASK-WF-issueSummary-20261224-064840/T1	drawn	80 (30/47)	87 (26/58)	1	0	0	1/0	
+TASK-WF-issueSummary-20261224-064840/T4	-	39 (6/3)	missing	unknown	unknown	unknown	unknown	accepted snapshot none
+TASK-WF-issueSummary-20261224-200100/T2	drawn	200 (65/76)	268 (72/108)	1	0	0	1/0	
+TASK-WF-issueSummary-20261224-202441/T1	drawn	193 (78/79)	216 (90/87)	1	0	0	1/0	
+TASK-WF-issueSummary-20261224-202441/T2	drawn	125 (39/73)	138 (37/85)	1	0	0	1/0	
+TASK-WF-issueSummaryR1-20261224-202257/T2	drawn	391 (134/231)	393 (135/231)	1	0	0	1/0	
+TASK-WF-issueSummaryR1-20261224-202257/T4	drawn	437 (212/223)	560 (240/317)	1	0	0	1/0	
+TASK-WF-plan2Source-20261223-014047/T15	-	873 (438/393)	1225 (583/595)	1	0	0	1/0	
+TASK-WF-plan2Source-20261223-014047/T16	-	786 (423/287)	1092 (490/451)	1	0	0	1/0	
+TASK-WF-plan2Source-20261223-014047/T17	-	634 (367/230)	949 (424/418)	1	0	0	1/0	
+TASK-WF-plan2Source-20261223-014047/T18	-	1537 (810/580)	2127 (1037/862)	1	0	0	1/0	
+TASK-WF-plan2Source-20261223-014047/T6	-	1240 (679/561)	1348 (685/654)	1	0	0	1/0	
+TASK-WF-plan2Source-20261223-014047/T7	-	372 (0/325)	443 (0/396)	1	0	0	1/0	
+TASK-WF-plan2Source-20261223-014047/T8	drawn	1424 (775/466)	1463 (778/502)	1	0	0	1/0	
+TASK-WF-plan2Source-20261223-014047/T9	drawn	1566 (817/702)	1804 (898/852)	2	0	0	2/1	
+TASK-WF-planInputR2-20261223-041523/T10	drawn	674 (496/178)	919 (638/281)	1	0	0	1/0	
+TASK-WF-planInputR2-20261223-041523/T7	drawn	276 (171/105)	348 (190/158)	1	0	0	1/0	
+TASK-WF-planTheResearchI-20261217-062949/T8	-	1657 (442/0)	2240 (812/0)	1	0	0	1/0	
+TASK-WF-remediationSourc-20261222-215446/T3	drawn	1313 (467/484)	1538 (494/484)	1	0	0	1/0	
+42 rows; same place known in 40, due in 1 of them; file only: known in 40, due in 4 of them.
+Limit: earlier fixes are only those recorded in review-1.md and the second-round repair files, so an edit with no repair file is not counted, and the next fix is read from review-2.md, not from the third attempt's brief.
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/eval-workspaces/exp-subtract-first/run.py b/.dev/eval-workspaces/exp-subtract-first/run.py
index 229017c17..1ec667b64 100644
--- a/.dev/eval-workspaces/exp-subtract-first/run.py
+++ b/.dev/eval-workspaces/exp-subtract-first/run.py
@@ -147,9 +147,10 @@ def counts(root: Path = cases.ROOT, frozen: Path = HERE / "frozen") -> int:
             due = UNKNOWN if coming == UNKNOWN else len(set(counter.due(got)) & coming)
             cells[family] = [max(got.values(), default=0), due, sum(n >= 3 for n in got.values())]
             dues[family].append(due)
-        if not why and cells[True][0] == UNKNOWN:
+        # each unknown gets its own reason: a cause named above does not hide a second one
+        if cells[True][0] == UNKNOWN and all(trees) and sent[0].is_file():
             why.append("finding without family=" if cells[False][0] != UNKNOWN else "finding without a usable at=")
-        elif not why and UNKNOWN in (cells[True][1], cells[False][1]):
+        if second.is_file() and any(c[0] != UNKNOWN and c[1] == UNKNOWN for c in cells.values()):
             why.append("the next fix cannot be read from review-2.md")
         case_id, only = f"{package}/T{task}", cells[False]
         out.append("\t".join(map(str, [
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py
index 6f975b0d5..393ab5c13 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py
@@ -214,6 +214,13 @@ def test_a_missing_review_gives_unknown_and_a_note(world, capsys):
     assert rows[2][4:9] == ["1", UNKNOWN, "0", "1/unknown", "review-2.md missing"]
     review(folder, "review-1.md", find("F1.1", family=None))
     assert table(capsys, repo, frozen)[1][4:9] == [UNKNOWN, UNKNOWN, UNKNOWN, "2/1", "finding without family="]
+    (folder / "review-2.md").unlink()  # two causes in one row: each unknown keeps its own reason
+    assert table(capsys, repo, frozen)[1][7:9] == ["2/unknown", "review-2.md missing, finding without family="]
+    review(folder, "review-2.md", "F7.7 open")  # an id found in no file, and a first review without a snapshot
+    listing(frozen, [PKG, "1", *world[3]], [PKG, "1", world[3][0], "none", world[3][2]])
+    rows = table(capsys, repo, frozen)
+    assert rows[1][8] == "finding without family=, the next fix cannot be read from review-2.md"
+    assert rows[2][8] == "failed snapshot none"  # every figure of this row is unknown for that one reason
     listing(frozen, ["TASK-WF-absent-1", "1", "none", "none", "none"])
     assert table(capsys, repo, frozen)[1][8].endswith("no review folder")
 
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-green-2.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-green-2.log
new file mode 100644
index 000000000..2360f6f9d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-green-2.log
@@ -0,0 +1,2 @@
+..................................................                       [100%]
+50 passed in 3.75s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-lines.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-lines.log
index 33138ba6e..082ae39c2 100644
--- a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-lines.log
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-lines.log
@@ -1,15 +1,15 @@
 code files:
   215 .dev/eval-workspaces/exp-subtract-first/cases.py
-  183 .dev/eval-workspaces/exp-subtract-first/run.py
+  184 .dev/eval-workspaces/exp-subtract-first/run.py
    93 .dev/eval-workspaces/exp-subtract-first/size.py
    95 .dev/eval-workspaces/exp-subtract-first/counter.py
     6 .dev/eval-workspaces/exp-subtract-first/conftest.py
-  592 total
+  593 total
 test files:
   357 .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
   135 .dev/eval-workspaces/exp-subtract-first/tests/test_size.py
-  238 .dev/eval-workspaces/exp-subtract-first/tests/test_counter.py
-  730 total
-code total: 592 lines; limit 1,300 (design line 184); 592 is below 1,300, so the stop rule of this task does not apply.
-whole folder total (code files plus test files; the folder holds no prompt or hidden-check file yet): 592 + 730 = 1322 lines.
+  245 .dev/eval-workspaces/exp-subtract-first/tests/test_counter.py
+  737 total
+code total: 593 lines; limit 1,300 (design line 184); 593 is below 1,300, so the stop rule of this task does not apply.
+whole folder total (code files plus test files; the folder holds no prompt or hidden-check file yet): 593 + 737 = 1330 lines.
 The whole-folder total is above 1,300: by the coordinator decision on point 6 of the plan approval (message msg_31b9b3551f7b) this number goes to the coordinator before any further part is built.
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-red-2.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-red-2.log
new file mode 100644
index 000000000..3809b1f48
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t4-red-2.log
@@ -0,0 +1,12 @@
+...................................F..............                       [100%]
+=================================== FAILURES ===================================
+________________ test_a_missing_review_gives_unknown_and_a_note ________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py:218: in test_a_missing_review_gives_unknown_and_a_note
+    assert table(capsys, repo, frozen)[1][7:9] == ["2/unknown", "review-2.md missing, finding without family="]
+E   AssertionError: assert ['2/unknown',...2.md missing'] == ['2/unknown',...hout family=']
+E     
+E     At index 1 diff: 'review-2.md missing' != 'review-2.md missing, finding without family='
+E     Use -v to get more diff
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_counter.py::test_a_missing_review_gives_unknown_and_a_note
+1 failed, 49 passed in 94.48s (0:01:34)
Earlier blocking findings of this start (empty on the first review): 
F1.1 ac=scope at=.dev/eval-workspaces/exp-subtract-first/run.py:150 anchor="the reason for every `missing` or `unknown` in the row" chk=n,n,n,y family=note-reason-dropped fix=add the finding-field reason whenever the same-place figure is unknown although all three snapshots are trees and review-1.md and the repair files exist, and the next-fix reason whenever due is unknown although review-2.md exists, instead of only when the note is still empty; add one test row with no review-2.md and a review-1.md finding without family= that expects both reasons: the derived reasons ("finding without family=", "finding without a usable at=", "the next fix cannot be read from review-2.md") are appended only when `why` is empty (run.py:150 and :152). A row whose note already holds "review-2.md missing" (run.py:140) and whose review-1.md has a blocking finding without family= prints same place `unknown` with only "review-2.md missing" in the note, so that unknown has no reason and reads as caused by the missing second review. Found by reading the code, not by a run: the session guard blocked my throwaway-repository probe. No row of today's 42 is affected (the only two unknown rows have a snapshot reason, t4-table.log:21 and :26), and no test covers the combination (test_counter.py:214 and :216 test each reason alone).
Saved-probe re-check hit locations (may be empty): 
family note-reason-dropped, probe command: grep -n -E '\bwhy\b' .dev/eval-workspaces/exp-subtract-first/run.py
.dev/eval-workspaces/exp-subtract-first/run.py:132
.dev/eval-workspaces/exp-subtract-first/run.py:140
.dev/eval-workspaces/exp-subtract-first/run.py:150-154
.dev/eval-workspaces/exp-subtract-first/run.py:158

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
