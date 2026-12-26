b8b7c05002b333eb0d00f8f354074e8049e26583
Review one task for spec compliance.

Task brief: 
## Task 1: Write `added_lines` in `size.py` for two folders

Create `.dev/eval-workspaces/exp-subtract-first/size.py` and `.dev/eval-workspaces/exp-subtract-first/tests/test_size.py`.

Before any code: the question "acceptance check 3 of sub-issue 1887 says no process is started, but the specification defines the added-line count by a git comparison; may `added_lines` start that one read-only comparison?" is put to the coordinator with the plan approval, and the answer is saved in `./artifacts/check3-answer.md`. If the answer is anything other than "the git comparison may stay", stop here and build nothing of this task.

`added_lines(start: Path, final: Path, exclude: list[str]) -> dict` (design section 4) compares the folder `start` with the folder `final` and returns a dict with exactly these keys: `total`, `code`, `tests`, `chars` (all whole numbers) and `files` (a sorted list of paths relative to `final`, with forward slashes).

Rules (specification section 5.6):

- The line figures are the first column of `git diff --no-index --no-renames --numstat -z <start> <final>`, summed over every file that exists in `final` and was created or changed. The command is started through `cases.git` (`cases.py` line 30). Its exit code 1 only means "the folders differ"; any other failure raises `ValueError` with the command's error text.
- A file with a `-` in the first column is binary: it is left out of every figure and of `files`.
- A path is left out when it matches one of the `exclude` patterns or lies under a `.git/` folder (a restored snapshot is a repository of its own). A pattern is matched against the whole relative path; `*` stands for any characters except `/`, and `**` for any characters (second review, M3). The experiment's own run records are left out this way: the caller names them in `exclude`.
- A delivered file under `.dev/` is counted like any other file. Test files are counted.
- A file that exists only in `start` (deleted in `final`) is not in `files` and adds nothing. A file with only removed lines is in `files` and adds zero.
- `tests` is the sum over files under a `tests/` folder; `code` is the sum over files that end in one of `cases.CODE` and are not under `tests/`; `total` is the sum over all counted files, so it can be larger than `code` plus `tests`.
- `chars` is the number of characters on the added lines of the counted files, line ends not counted. It is read from the same comparison with `-U0` instead of `--numstat`, hunk by hunk: the header `@@ -a,b +c,d @@` says how many removed and added lines follow, so a line of content that itself begins with `++` is not mistaken for a file header.

Keep the part that turns comparison output into the five figures in one helper that takes the list of `(added, path)` pairs, the added text per path and `exclude`, because Task 2 feeds it from a second source.

Acceptance criteria:
- `./artifacts/check3-answer.md` exists before `size.py` does and holds the coordinator's answer word for word, with the date and the id of the coordinator's message; the answer allows the git comparison.
- `tests/test_size.py` builds two small folders under `tmp_path` and shows: a new file is counted; a delivered file under `.dev/` is counted; a binary file is not counted and not listed; a file matched by an `exclude` pattern (a run record) is not counted and not listed; a file with only removed lines is listed and adds zero; a file deleted in `final` is not listed.
- A test shows that two identical folders give `total`, `code`, `tests` and `chars` of 0 and an empty `files` list.
- A test shows `code`, `tests` and `total` apart: one added line in `pkg/a.py`, two in `tests/test_a.py` and three in `notes.md` give `code` 1, `tests` 2 and `total` 6.
- A test shows that `chars` equals the summed length of the added lines, including for an added line whose text is `++ b/x`, and that the number of added lines read from the `-U0` output equals `total`.
- A test shows that a folder holding a `.git/` folder with changed files adds nothing for those files.
- A test shows that `added_lines` writes nothing, by the content comparison over the whole `tmp_path` that the Constraints describe.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes, and the failing-first run of these tests is saved as `./artifacts/t1-red.log`, the passing run as `./artifacts/t1-green.log`.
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
Start sha: b8b7c05002b333eb0d00f8f354074e8049e26583
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-subtract-first/size.py b/.dev/eval-workspaces/exp-subtract-first/size.py
new file mode 100644
index 000000000..7b7793101
--- /dev/null
+++ b/.dev/eval-workspaces/exp-subtract-first/size.py
@@ -0,0 +1,83 @@
+"""How many lines a version added (issue 1670, specification section 5.6). Writes no file."""
+
+from __future__ import annotations
+
+import re
+from pathlib import Path
+
+import cases
+
+HUNK = re.compile(r"@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")
+# --no-ext-diff and --no-textconv: a person's own git settings cannot change the count
+DIFF = ("diff", "--no-renames", "--no-ext-diff", "--no-textconv")
+
+
+def compare(repo: Path, *ends: str) -> tuple[list[tuple[int | None, str]], dict[str, list[str]]]:
+    """The read-only git comparison of `ends`: (added, path) of every created or changed file, where added
+    is None for a binary file, and the added lines of each path. A deleted file is not in either."""
+    outs = []
+    for form in (("--numstat", "-z"), ("-U0",)):
+        done = cases.git(repo, *DIFF, *form, *ends)
+        if done.returncode not in (0, 1):  # 1 only says that the two differ
+            raise ValueError(f"the comparison of {' and '.join(ends[-2:])} failed: {done.stderr.decode().strip()}")
+        outs.append(done.stdout)
+    fields = outs[0].split(b"\0")
+    records, i = [], 0
+    while fields[i]:
+        added, _, path = fields[i].split(b"\t", 2)
+        if not path:  # --no-index names both sides; the one that is not there is /dev/null
+            path = fields[i + 1] if fields[i + 2] == b"/dev/null" else fields[i + 2]
+            i += 2
+        i += 1
+        records.append((None if added == b"-" else int(added), path.decode(errors="replace")))
+    sections: list[dict] = []
+    lines = iter(outs[1].decode(errors="replace").split("\n"))
+    for line in lines:
+        hunk = HUNK.match(line)
+        if line.startswith("diff --git "):
+            sections.append({"deleted": False, "added": []})
+        elif line.startswith("deleted file mode"):
+            sections[-1]["deleted"] = True
+        elif hunk:  # the header says how many lines follow, so a content line such as "++ b/x" is no header
+            left = sum(int(n) if n is not None else 1 for n in hunk.groups())
+            while left:
+                body = next(lines)
+                if not body.startswith("\\"):  # "\ No newline at end of file"
+                    left -= 1
+                    if body.startswith("+"):
+                        sections[-1]["added"].append(body[1:])
+    if len(sections) != len(records):
+        raise ValueError(f"the comparison of {' and '.join(ends[-2:])} lists {len(records)} files "
+                         f"but shows {len(sections)}")
+    kept = [(rec, sec) for rec, sec in zip(records, sections) if not sec["deleted"]]
+    return [rec for rec, _ in kept], {rec[1]: sec["added"] for rec, sec in kept}
+
+
+def match(path: str, pattern: str) -> bool:
+    """Whole-path match: `*` stands for any characters except `/`, `**` for any characters."""
+    parts = re.split(r"(\*\*|\*)", pattern)
+    return re.fullmatch("".join({"**": ".*", "*": "[^/]*"}.get(p) or re.escape(p) for p in parts), path) is not None
+
+
+def figures(pairs: list[tuple[int | None, str]], text: dict[str, list[str]], exclude: list[str]) -> dict:
+    """The five figures from (added, path) pairs and the added lines per path; every counting rule is here."""
+    keep = {p: n for n, p in pairs
+            if n is not None and ".git" not in p.split("/")[:-1] and not any(match(p, x) for x in exclude)}
+    tests = {p for p in keep if "tests" in p.split("/")[:-1]}
+    code = {p for p in keep if p.endswith(cases.CODE)} - tests
+    return {"total": sum(keep.values()), "code": sum(keep[p] for p in code), "tests": sum(keep[p] for p in tests),
+            "chars": sum(len(line) for p in keep for line in text.get(p, [])), "files": sorted(keep)}
+
+
+def added_lines(start: Path, final: Path, exclude: list[str]) -> dict:
+    """Lines added from the folder `start` to the folder `final`: total, code, tests, chars, files."""
+    start, final = start.resolve(), final.resolve()
+    for folder in (start, final):  # git answers an absent folder with exit code 1, the same as "they differ"
+        if not folder.is_dir():
+            raise ValueError(f"{folder} is not a folder; nothing was compared")
+    pairs, text = compare(Path("."), "--no-index", str(start), str(final))
+
+    def rel(path: str) -> str:
+        return Path(path).relative_to(final).as_posix()
+
+    return figures([(n, rel(p)) for n, p in pairs], {rel(p): lines for p, lines in text.items()}, exclude)
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_size.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_size.py
new file mode 100644
index 000000000..dad099a38
--- /dev/null
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_size.py
@@ -0,0 +1,76 @@
+"""Tests of size.py. Every folder and repository used here is a throwaway one under tmp_path."""
+
+import hashlib
+from pathlib import Path
+
+import pytest
+import size
+
+START = {"pkg/a.py": "a\n", "gone.txt": "x\n", "less.md": "1\n2\n", "tests/test_a.py": "t\n", "keep.txt": "k\n"}
+FINAL = {"pkg/a.py": "a\nb\n", "less.md": "1\n", "tests/test_a.py": "t\nu\nv\n", "keep.txt": "k\n",
+         "notes.md": "n1\nn2\n++ b/x\n"}
+SIX = {"total": 6, "code": 1, "tests": 2, "chars": 13, "files": ["less.md", "notes.md", "pkg/a.py", "tests/test_a.py"]}
+
+
+def put(root, files):
+    for name, body in files.items():
+        path = root / name
+        path.parent.mkdir(parents=True, exist_ok=True)
+        path.write_bytes(body if isinstance(body, bytes) else body.encode())
+    return root
+
+
+def state(root):
+    """sha256 of every file under `root`: equal before and after a call means the call wrote nothing."""
+    return {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.rglob("*")) if p.is_file()}
+
+
+@pytest.fixture
+def two(tmp_path):
+    return put(tmp_path / "start", START), put(tmp_path / "final", FINAL)
+
+
+def test_code_tests_and_total_are_counted_apart(two):
+    assert size.added_lines(*two, []) == SIX  # 1 in pkg/a.py, 2 in tests/test_a.py, 3 in notes.md
+
+
+def test_what_is_counted_and_what_is_left_out(two):
+    start, final = two
+    put(final, {".dev/issues/9/note.md": "d\n", "bin.dat": b"\0\1", "runs/r.jsonl": "r\n"})
+    got = size.added_lines(start, final, ["runs/*"])
+    assert got["files"] == [".dev/issues/9/note.md", *SIX["files"]]  # new file and delivered .dev file: counted;
+    assert (got["total"], got["chars"]) == (7, 14)  # binary, run record and deleted file: not counted, not listed
+    assert "less.md" in got["files"]  # only removed lines: listed, adds zero
+    assert "runs/r.jsonl" in size.added_lines(start, final, ["*.jsonl"])["files"]  # `*` does not cross a slash
+    assert "runs/r.jsonl" not in size.added_lines(start, final, ["**.jsonl"])["files"]  # `**` does
+
+
+def test_identical_folders_add_nothing(tmp_path):
+    one, other = put(tmp_path / "one", START), put(tmp_path / "other", START)
+    assert size.added_lines(one, other, []) == {"total": 0, "code": 0, "tests": 0, "chars": 0, "files": []}
+
+
+def test_chars_are_read_hunk_by_hunk(two):
+    start, final = two
+    pairs, text = size.compare(Path("."), "--no-index", str(start), str(final))
+    assert text[str(final / "notes.md")] == ["n1", "n2", "++ b/x"]  # a line that looks like a file header
+    assert sum(len(lines) for lines in text.values()) == sum(n for n, _ in pairs) == SIX["total"]
+    assert sum(len(x) for lines in text.values() for x in lines) == SIX["chars"]
+
+
+def test_files_under_a_git_folder_add_nothing(two):
+    start, final = two
+    put(start, {".git/config": "old\n"})
+    put(final, {".git/config": "new\nmore\n", "sub/.git/info": "x\n"})
+    assert size.added_lines(start, final, []) == SIX
+
+
+def test_added_lines_writes_nothing(two, tmp_path):
+    before = state(tmp_path)
+    size.added_lines(*two, ["runs/*"])
+    assert state(tmp_path) == before
+
+
+def test_a_failed_comparison_is_an_error(tmp_path):
+    with pytest.raises(ValueError, match="absent"):
+        size.added_lines(tmp_path / "absent", put(tmp_path / "final", FINAL), [])
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t1-green.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t1-green.log
new file mode 100644
index 000000000..45ca0ea2b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t1-green.log
@@ -0,0 +1,2 @@
+..............................                                           [100%]
+30 passed in 2.46s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t1-red.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t1-red.log
new file mode 100644
index 000000000..fcde7d719
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-213306/artifacts/t1-red.log
@@ -0,0 +1,16 @@
+
+==================================== ERRORS ====================================
+_ ERROR collecting .dev/eval-workspaces/exp-subtract-first/tests/test_size.py __
+ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/tests/test_size.py'.
+Hint: make sure your test modules/packages have valid Python names.
+Traceback:
+/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
+    return _bootstrap._gcd_import(name[level:], package, level)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-subtract-first/tests/test_size.py:7: in <module>
+    import size
+E   ModuleNotFoundError: No module named 'size'
+=========================== short test summary info ============================
+ERROR .dev/eval-workspaces/exp-subtract-first/tests/test_size.py
+!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
+1 error in 0.13s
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
