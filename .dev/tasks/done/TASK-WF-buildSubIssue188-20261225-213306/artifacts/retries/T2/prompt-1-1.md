e040c6a18ff18a7886e1717876a83bbae9402108
Review one task for spec compliance.

Task brief: 
## Task 2: Add `added_between` to `size.py` for two snapshot ids

Depends on: Task 1

The past cases are kept as snapshot ids (tree ids) in this repository, and restoring 42 cases to folders would cost about 1 GiB each. So the table of Task 4 needs the same count straight from two snapshot ids. This function is not in the design; it is an addition that the plan approval names. Add to `.dev/eval-workspaces/exp-subtract-first/size.py`:

`added_between(repo: Path, start: str, final: str, exclude: list[str]) -> dict` returns the same dict as `added_lines`, for the two tree ids `start` and `final` in the repository `repo`. It starts `git diff --no-renames --numstat -z <start> <final>` (and the `-U0` form for `chars`) through `cases.git` and hands the result to the helper of Task 1, so both functions share every counting rule. A snapshot id that `cases.kinds(repo, [start, final])` (`cases.py` line 35) does not report as `tree` raises `ValueError` naming the id. Nothing is restored, checked out or written.

A changed submodule link is one line in this comparison's output and is counted as that one line; its path appears in `files`.

Acceptance criteria:
- A test in `tests/test_size.py` builds a small throwaway repository under `tmp_path` with two trees and the same file changes as the folder test of Task 1, and shows that `added_between` returns the same `total`, `code`, `tests`, `chars` and `files` as `added_lines` returns for the two folders.
- A test shows that an `exclude` pattern leaves a file out of `added_between` in the same way as out of `added_lines`.
- A test shows that an id that is not a tree in the repository raises `ValueError` naming that id.
- A test shows that the call writes nothing, by the content comparison over the whole `tmp_path` that the Constraints describe; the throwaway repository and its `.git` folder lie inside `tmp_path`, so they are inside the compared area, and the test runs no git command of its own between the two readings.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the failing-first run is saved as `./artifacts/t2-red.log`, the passing run as `./artifacts/t2-green.log`.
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
Start sha: e040c6a18ff18a7886e1717876a83bbae9402108
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-subtract-first/size.py b/.dev/eval-workspaces/exp-subtract-first/size.py
index 7b7793101..4cdcaa8ac 100644
--- a/.dev/eval-workspaces/exp-subtract-first/size.py
+++ b/.dev/eval-workspaces/exp-subtract-first/size.py
@@ -8,8 +8,9 @@ from pathlib import Path
 import cases
 
 HUNK = re.compile(r"@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")
-# --no-ext-diff and --no-textconv: a person's own git settings cannot change the count
-DIFF = ("diff", "--no-renames", "--no-ext-diff", "--no-textconv")
+# the last three options: a person's own git settings (an outside diff program, a text filter, joined hunks)
+# cannot change the count
+DIFF = ("diff", "--no-renames", "--no-ext-diff", "--no-textconv", "--inter-hunk-context=0")
 
 
 def compare(repo: Path, *ends: str) -> tuple[list[tuple[int | None, str]], dict[str, list[str]]]:
@@ -81,3 +82,12 @@ def added_lines(start: Path, final: Path, exclude: list[str]) -> dict:
         return Path(path).relative_to(final).as_posix()
 
     return figures([(n, rel(p)) for n, p in pairs], {rel(p): lines for p, lines in text.items()}, exclude)
+
+
+def added_between(repo: Path, start: str, final: str, exclude: list[str]) -> dict:
+    """The same figures as `added_lines`, for two snapshot (tree) ids in `repo`. Nothing is restored."""
+    types = cases.kinds(repo, [start, final])
+    for tree_id in (start, final):
+        if types.get(tree_id) != "tree":
+            raise ValueError(f"snapshot {tree_id} is not a tree in {repo} ({types.get(tree_id, 'missing')})")
+    return figures(*compare(repo, start, final), exclude)
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_size.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_size.py
index dad099a38..30cfcb73b 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_size.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_size.py
@@ -1,6 +1,8 @@
 """Tests of size.py. Every folder and repository used here is a throwaway one under tmp_path."""
 
 import hashlib
+import shutil
+import subprocess
 from pathlib import Path
 
 import pytest
@@ -74,3 +76,60 @@ def test_added_lines_writes_nothing(two, tmp_path):
 def test_a_failed_comparison_is_an_error(tmp_path):
     with pytest.raises(ValueError, match="absent"):
         size.added_lines(tmp_path / "absent", put(tmp_path / "final", FINAL), [])
+
+
+MORE = {**FINAL, "bin.dat": b"\0\1", "runs/r.jsonl": "r\n"}
+
+
+def git(repo, *args):
+    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()
+
+
+@pytest.fixture
+def trees(tmp_path):
+    """A throwaway repository and the ids of two trees that hold START and MORE."""
+    repo = tmp_path / "repo"
+    repo.mkdir()
+    git(repo, "init", "-q")
+    ids = []
+    for files in (START, MORE):
+        for old in [p for p in repo.iterdir() if p.name != ".git"]:
+            shutil.rmtree(old) if old.is_dir() else old.unlink()
+        put(repo, files)
+        git(repo, "add", "-A", "-f")
+        ids.append(git(repo, "write-tree"))
+    return repo, *ids
+
+
+def test_two_snapshots_count_like_two_folders(trees, tmp_path):
+    folders = put(tmp_path / "start", START), put(tmp_path / "final", MORE)
+    assert size.added_between(*trees, ["runs/*"]) == size.added_lines(*folders, ["runs/*"]) == SIX
+
+
+def test_an_exclude_pattern_works_the_same_for_snapshots(trees, tmp_path):
+    folders = put(tmp_path / "start", START), put(tmp_path / "final", MORE)
+    with_record = size.added_between(*trees, [])
+    assert with_record == size.added_lines(*folders, []) and "runs/r.jsonl" in with_record["files"]
+    assert "runs/r.jsonl" not in size.added_between(*trees, ["runs/**"])["files"]
+
+
+def test_an_id_that_is_not_a_tree_is_refused(trees):
+    repo, start, final = trees
+    for bad in (git(repo, "rev-parse", f"{final}:notes.md"), "0" * 39 + "1"):  # a file object, an absent id
+        with pytest.raises(ValueError, match=bad):
+            size.added_between(repo, start, bad, [])
+
+
+def test_added_between_writes_nothing(trees, tmp_path):
+    before = state(tmp_path)  # the repository and its .git folder are inside tmp_path
+    size.added_between(*trees, ["runs/*"])
+    assert state(tmp_path) == before
+
+
+def test_a_persons_git_settings_do_not_change_the_count(tmp_path, monkeypatch):
+    for key, value in (("COUNT", "1"), ("KEY_0", "diff.interHunkContext"), ("VALUE_0", "5")):
+        monkeypatch.setenv(f"GIT_CONFIG_{key}", value)  # this setting joins nearby hunks
+    start = put(tmp_path / "s", {"a.py": "1\n2\n3\n", "b.py": "x\n"})
+    final = put(tmp_path / "f", {"a.py": "0\n1\n2\n3\n4\n", "b.py": "x\ny\n"})
+    got = size.added_lines(start, final, [])
+    assert (got["total"], got["chars"]) == (3, 3)
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t2-green.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t2-green.log
new file mode 100644
index 000000000..812488aa1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t2-green.log
@@ -0,0 +1,2 @@
+...................................                                      [100%]
+35 passed in 2.72s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t2-red.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t2-red.log
new file mode 100644
index 000000000..a20a352a0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t2-red.log
@@ -0,0 +1,39 @@
+.......FFFFF                                                             [100%]
+=================================== FAILURES ===================================
+__________________ test_two_snapshots_count_like_two_folders ___________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_size.py:106: in test_two_snapshots_count_like_two_folders
+    assert size.added_between(*trees, ["runs/*"]) == size.added_lines(*folders, ["runs/*"]) == SIX
+           ^^^^^^^^^^^^^^^^^^
+E   AttributeError: module 'size' has no attribute 'added_between'
+_____________ test_an_exclude_pattern_works_the_same_for_snapshots _____________
+.dev/eval-workspaces/exp-subtract-first/tests/test_size.py:111: in test_an_exclude_pattern_works_the_same_for_snapshots
+    with_record = size.added_between(*trees, [])
+                  ^^^^^^^^^^^^^^^^^^
+E   AttributeError: module 'size' has no attribute 'added_between'
+___________________ test_an_id_that_is_not_a_tree_is_refused ___________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_size.py:120: in test_an_id_that_is_not_a_tree_is_refused
+    size.added_between(repo, start, bad, [])
+    ^^^^^^^^^^^^^^^^^^
+E   AttributeError: module 'size' has no attribute 'added_between'
+______________________ test_added_between_writes_nothing _______________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_size.py:125: in test_added_between_writes_nothing
+    size.added_between(*trees, ["runs/*"])
+    ^^^^^^^^^^^^^^^^^^
+E   AttributeError: module 'size' has no attribute 'added_between'
+_____________ test_a_persons_git_settings_do_not_change_the_count ______________
+.dev/eval-workspaces/exp-subtract-first/tests/test_size.py:134: in test_a_persons_git_settings_do_not_change_the_count
+    got = size.added_lines(start, final, [])
+          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-subtract-first/size.py:78: in added_lines
+    pairs, text = compare(Path("."), "--no-index", str(start), str(final))
+                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-subtract-first/size.py:50: in compare
+    raise ValueError(f"the comparison of {' and '.join(ends[-2:])} lists {len(records)} files "
+E   ValueError: the comparison of /tmp/pytest-of-coder/pytest-1873/test_a_persons_git_settings_do0/s and /tmp/pytest-of-coder/pytest-1873/test_a_persons_git_settings_do0/f lists 2 files but shows 1
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_size.py::test_two_snapshots_count_like_two_folders
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_size.py::test_an_exclude_pattern_works_the_same_for_snapshots
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_size.py::test_an_id_that_is_not_a_tree_is_refused
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_size.py::test_added_between_writes_nothing
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_size.py::test_a_persons_git_settings_do_not_change_the_count
+5 failed, 7 passed in 1.07s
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
