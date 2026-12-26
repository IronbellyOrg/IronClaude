f54eb5dddd3ecd978ac1aa8ba5caa7aa592aeba5
Review one task for spec compliance.

Task brief: 
## Task 2: Write the snapshot, the index and one file per issue, and read the snapshot back

Depends on: Task 1

Extend `test_issues.py` first, then `issues.py` (both in `.dev/eval-workspaces/exp-finding-followups/`).

- `index_line(row)`: the issue number, the state and the title joined by one tab character; every run of white space in the title becomes one space, so an issue is always one line.
- `write_snapshot(rows, out_dir)`: raises `RuntimeError` and writes nothing when `out_dir` already exists; the message names the folder (a second snapshot, or a retry after a write that stopped half way, needs the folder removed by hand). Otherwise it creates `out_dir` with its missing parent folders and writes, in this order: `index.tsv` (one `index_line` per issue, in number order); one file `issue-<number>.md` per issue whose first three lines are `# <number>: <title>`, `state: <state>` and `url: <url>`, followed by an empty line and the body; and `snapshot.json` (the rows as one JSON list with sorted keys, ending with a newline). `snapshot.json` is written last, so its presence means the write finished. It returns the number of issues written.
- `load_snapshot(out_dir)`: the rows of `snapshot.json`.
- `OUT_DIR`: a constant, the folder `local/issues/` beside `issues.py`, built from the location of `issues.py`. `main(out_dir=OUT_DIR, run=subprocess.run)`: raises `RuntimeError` without calling `run` when `out_dir` already exists; otherwise it calls `fetch(run)`, then `write_snapshot(rows, out_dir)`, and prints one line `issues=<count>`. Running the file as a script calls `main()`. Because `fetch` runs before `write_snapshot`, a failed or cut read writes no file. The script takes no arguments.

Acceptance criteria:
- For three made-up issues, `write_snapshot` returns 3; `load_snapshot` returns the same three rows; `index.tsv` has exactly three lines; the folder holds exactly three `issue-*.md` files; the number of issues in `snapshot.json` equals the number of rows the made-up runner replied with.
- A title that holds a tab and a newline still gives one index line with exactly two tab characters.
- A second `write_snapshot` into the same folder raises `RuntimeError` whose message holds the folder's path, and leaves the first snapshot's bytes unchanged.
- `write_snapshot` with a made-up row that is a plain dictionary without `url` raises an error, and `out_dir` holds no `snapshot.json` afterwards.
- `main(out_dir, run)` with a runner whose return code is 1 raises `RuntimeError` and `out_dir` does not exist afterwards; with a good runner it writes the three kinds of file and prints `issues=3`. Every `out_dir` of the tests of this task is a folder two levels below the temporary directory, and neither level exists before the call. A second `main(out_dir, run)` raises `RuntimeError` and the runner was called once in total. `issues.OUT_DIR` equals the folder of `issues.py` joined with `local/issues`, and the default value of `main`'s `out_dir` is `issues.OUT_DIR`; the test does not call `main` without a folder.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-finding-followups/issues.py:1
- The new tests were run once before the code and failed (saved as `./artifacts/t2-red.log`); afterwards the test command and the lint command of the Constraints pass.

AC ids (in source order):
T2.AC1: For three made-up issues, `write_snapshot` returns 3; `load_snapshot` returns the same three rows; `index.tsv` has exactly three lines; the folder holds exactly three `issue-*.md` files; the number of issues in `snapshot.json` equals the number of rows the made-up runner replied with.
T2.AC2: A title that holds a tab and a newline still gives one index line with exactly two tab characters.
T2.AC3: A second `write_snapshot` into the same folder raises `RuntimeError` whose message holds the folder's path, and leaves the first snapshot's bytes unchanged.
T2.AC4: `write_snapshot` with a made-up row that is a plain dictionary without `url` raises an error, and `out_dir` holds no `snapshot.json` afterwards.
T2.AC5: `main(out_dir, run)` with a runner whose return code is 1 raises `RuntimeError` and `out_dir` does not exist afterwards; with a good runner it writes the three kinds of file and prints `issues=3`. Every `out_dir` of the tests of this task is a folder two levels below the temporary directory, and neither level exists before the call. A second `main(out_dir, run)` raises `RuntimeError` and the runner was called once in total. `issues.OUT_DIR` equals the folder of `issues.py` joined with `local/issues`, and the default value of `main`'s `out_dir` is `issues.OUT_DIR`; the test does not call `main` without a folder.
T2.AC6: Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-finding-followups/issues.py:1
T2.AC7: The new tests were run once before the code and failed (saved as `./artifacts/t2-red.log`); afterwards the test command and the lint command of the Constraints pass.

Global constraints: 
## Constraints

- Build only what `.dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md` (GitHub issue 1864) lists. That file is not part of the change. Nothing of parts 3 to 8: no answering packet, no proof check, no draft, no collector, no reader packet, no scorer, no freeze, no export, no `run.py`.
- The two new files are `.dev/eval-workspaces/exp-finding-followups/issues.py` and `.dev/eval-workspaces/exp-finding-followups/test_issues.py`. `schema.py`, `notes.py`, their tests, `cases.json` and `.gitignore` in that folder are not edited. No file under `src/`, `tests/`, `.claude/` or any installed command, skill, agent or hook changes.
- The change holds files in two places only: `.dev/eval-workspaces/exp-finding-followups/` and `.dev/tasks/`. Folders that are untracked today (`.dev/decisions/`, `.dev/reflect/`, `.dev/issues/`, the other files of the brainstorm folder) are left alone: never staged, never deleted, never moved.
- Python standard library only. `gh` is called through an injected runner whose default is `subprocess.run`, with an argument list, never through a shell string. The code holds exactly one `gh` argument list, the read-only one below, and no GitHub write.
- The real read of the issue list is NOT run in this part: the experiment takes it once, before the freeze, in part 7 (merged requirements section 2.4, "one read-only snapshot before the freeze"). Every test passes a made-up runner, so no test touches the network, GitHub or a model.
- Tests are written before the code they test, use made-up issues, and write only into a pytest temporary directory, never into `local/`.
- Issue rows are built with `schema.make_row("issue", ...)` of part 1 (fields `number, title, state, body, url`).
- The test command is `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and the lint command is `uv run ruff check .dev/eval-workspaces/exp-finding-followups/`. `make test` and `make lint` do not cover this folder.
- Size: code, tests, prompts and plan of the whole experiment stay under 2,000 changed lines (merged requirements NFR-1). Part 1 recorded 1,047 (899 lines of code and tests plus its 148-line plan file). This part aims at no more than 260 lines for `issues.py` plus `test_issues.py`; Task 4 records the real number.
- `.dev/tasks/` is always staged. No task of this plan commits or pushes; the commit and `uv run superclaude evidence check --range origin/integration...HEAD` belong to the submit step after this plan.

Start sha: f54eb5dddd3ecd978ac1aa8ba5caa7aa592aeba5
Diff against the start snapshot: 
--- a/.dev/eval-workspaces/exp-finding-followups/issues.py
+++ b/.dev/eval-workspaces/exp-finding-followups/issues.py
@@ -4,10 +4,12 @@
 """
 
 import json
+import pathlib
 import subprocess
 
 import schema
 
+OUT_DIR = pathlib.Path(__file__).resolve().parent / "local" / "issues"
 LIMIT = 5000
 GH_ARGS = [
     "gh", "issue", "list", "--repo", "IronbellyOrg/IronClaude", "--state", "all",
@@ -33,3 +35,41 @@
     except (KeyError, TypeError) as err:
         raise RuntimeError(f"issue row without the five fields: {err!r}") from err
     return sorted(rows, key=lambda row: row["number"])
+
+
+def index_line(row):
+    """Number, state and title on one line; white space in the title becomes single spaces."""
+    return "\t".join([str(row["number"]), row["state"], " ".join(row["title"].split())])
+
+
+def _refuse_existing(out):
+    if out.exists() or out.is_symlink():
+        raise RuntimeError(f"{out} already exists: remove that folder by hand before a new snapshot")
+
+
+def write_snapshot(rows, out_dir):
+    """Write index, issue files and, last, snapshot.json; its presence means the write finished."""
+    out = pathlib.Path(out_dir)
+    _refuse_existing(out)
+    rows = sorted(rows, key=lambda row: row["number"])
+    out.mkdir(parents=True)
+    (out / "index.tsv").write_text("".join(index_line(row) + "\n" for row in rows), encoding="utf-8")
+    for row in rows:
+        head = f"# {row['number']}: {row['title']}\nstate: {row['state']}\nurl: {row['url']}\n\n"
+        (out / f"issue-{row['number']}.md").write_text(head + row["body"], encoding="utf-8")
+    (out / "snapshot.json").write_text(json.dumps(rows, sort_keys=True) + "\n", encoding="utf-8")
+    return len(rows)
+
+
+def load_snapshot(out_dir):
+    return json.loads((pathlib.Path(out_dir) / "snapshot.json").read_text(encoding="utf-8"))
+
+
+def main(out_dir=OUT_DIR, run=subprocess.run):
+    """The one read: refuse before any call when the folder exists, then fetch and save."""
+    _refuse_existing(pathlib.Path(out_dir))
+    print(f"issues={write_snapshot(fetch(run), out_dir)}")
+
+
+if __name__ == "__main__":
+    main()
=== full current contents with line numbers: .dev/eval-workspaces/exp-finding-followups/issues.py ===
   1	"""Issue snapshot, shortlist and quote check of the finding follow-ups experiment (issue 1674, part 2).
   2	
   3	The issue list is read once, read-only; everything else works on the saved rows.
   4	"""
   5	
   6	import json
   7	import pathlib
   8	import subprocess
   9	
  10	import schema
  11	
  12	OUT_DIR = pathlib.Path(__file__).resolve().parent / "local" / "issues"
  13	LIMIT = 5000
  14	GH_ARGS = [
  15	    "gh", "issue", "list", "--repo", "IronbellyOrg/IronClaude", "--state", "all",
  16	    "--limit", str(LIMIT), "--json", ",".join(schema.ISSUE_FIELDS),
  17	]
  18	
  19	
  20	def fetch(run=subprocess.run):
  21	    """Read the whole issue list once; a failed or possibly cut read raises and returns nothing."""
  22	    reply = run(GH_ARGS, capture_output=True, text=True)
  23	    if reply.returncode != 0:
  24	        raise RuntimeError(f"issue list read failed (exit {reply.returncode}): {reply.stderr.strip()}")
  25	    try:
  26	        data = json.loads(reply.stdout)
  27	    except ValueError as err:
  28	        raise RuntimeError(f"issue list is not JSON: {err}") from err
  29	    if not isinstance(data, list):
  30	        raise RuntimeError("issue list is not a JSON list")
  31	    if len(data) >= LIMIT:
  32	        raise RuntimeError(f"issue list holds {len(data)} rows: it may be cut short at {LIMIT}")
  33	    try:
  34	        rows = [schema.make_row("issue", **{field: item[field] for field in schema.ISSUE_FIELDS}) for item in data]
  35	    except (KeyError, TypeError) as err:
  36	        raise RuntimeError(f"issue row without the five fields: {err!r}") from err
  37	    return sorted(rows, key=lambda row: row["number"])
  38	
  39	
  40	def index_line(row):
  41	    """Number, state and title on one line; white space in the title becomes single spaces."""
  42	    return "\t".join([str(row["number"]), row["state"], " ".join(row["title"].split())])
  43	
  44	
  45	def _refuse_existing(out):
  46	    if out.exists() or out.is_symlink():
  47	        raise RuntimeError(f"{out} already exists: remove that folder by hand before a new snapshot")
  48	
  49	
  50	def write_snapshot(rows, out_dir):
  51	    """Write index, issue files and, last, snapshot.json; its presence means the write finished."""
  52	    out = pathlib.Path(out_dir)
  53	    _refuse_existing(out)
  54	    rows = sorted(rows, key=lambda row: row["number"])
  55	    out.mkdir(parents=True)
  56	    (out / "index.tsv").write_text("".join(index_line(row) + "\n" for row in rows), encoding="utf-8")
  57	    for row in rows:
  58	        head = f"# {row['number']}: {row['title']}\nstate: {row['state']}\nurl: {row['url']}\n\n"
  59	        (out / f"issue-{row['number']}.md").write_text(head + row["body"], encoding="utf-8")
  60	    (out / "snapshot.json").write_text(json.dumps(rows, sort_keys=True) + "\n", encoding="utf-8")
  61	    return len(rows)
  62	
  63	
  64	def load_snapshot(out_dir):
  65	    return json.loads((pathlib.Path(out_dir) / "snapshot.json").read_text(encoding="utf-8"))
  66	
  67	
  68	def main(out_dir=OUT_DIR, run=subprocess.run):
  69	    """The one read: refuse before any call when the folder exists, then fetch and save."""
  70	    _refuse_existing(pathlib.Path(out_dir))
  71	    print(f"issues={write_snapshot(fetch(run), out_dir)}")
  72	
  73	
  74	if __name__ == "__main__":
  75	    main()
--- a/.dev/eval-workspaces/exp-finding-followups/test_issues.py
+++ b/.dev/eval-workspaces/exp-finding-followups/test_issues.py
@@ -1,5 +1,6 @@
 """Tests for the issue snapshot, shortlist and quote check: made-up issues, no network."""
 
+import inspect
 import json
 import pathlib
 import types
@@ -66,3 +67,64 @@
     assert "shell=True" not in source
     for word in ("create", "edit", "comment", "close", "delete"):
         assert f'"{word}"' not in source and f"'{word}'" not in source
+
+
+THREE = [issue(3, "third"), issue(1, "first", body="line one\nline two"), issue(2, "second", state="CLOSED")]
+
+
+def test_write_snapshot_writes_the_three_kinds_of_file(tmp_path):
+    out = tmp_path / "a" / "b"
+    rows = issues.fetch(runner(THREE))
+    assert issues.write_snapshot(rows, out) == 3
+    assert issues.load_snapshot(out) == rows
+    text = (out / "snapshot.json").read_text(encoding="utf-8")
+    assert text == json.dumps(rows, sort_keys=True) + "\n" and len(json.loads(text)) == len(THREE)
+    assert (out / "index.tsv").read_text(encoding="utf-8").splitlines() == [
+        "1\tOPEN\tfirst", "2\tCLOSED\tsecond", "3\tOPEN\tthird"]
+    assert sorted(path.name for path in out.glob("issue-*.md")) == ["issue-1.md", "issue-2.md", "issue-3.md"]
+    assert sorted(path.name for path in out.iterdir() if not path.name.startswith("issue-")) == [
+        "index.tsv", "snapshot.json"]
+    assert (out / "issue-1.md").read_text(encoding="utf-8") == (
+        "# 1: first\nstate: OPEN\nurl: https://example.invalid/1\n\nline one\nline two")
+
+
+def test_index_line_is_one_line_with_two_tabs():
+    line = issues.index_line(issue(9, "a\tb\nc   d"))
+    assert line == "9\tOPEN\ta b c d" and line.count("\t") == 2
+
+
+def test_a_second_write_snapshot_is_refused_and_changes_nothing(tmp_path):
+    out = tmp_path / "a" / "b"
+    issues.write_snapshot(issues.fetch(runner(THREE)), out)
+    before = (out / "snapshot.json").read_bytes()
+    with pytest.raises(RuntimeError) as caught:
+        issues.write_snapshot(issues.fetch(runner([issue(4)])), out)
+    assert str(out) in str(caught.value)
+    assert (out / "snapshot.json").read_bytes() == before and not (out / "issue-4.md").exists()
+
+
+def test_a_write_that_stops_half_way_leaves_no_snapshot(tmp_path):
+    out = tmp_path / "a" / "b"
+    row = {key: value for key, value in issue(1).items() if key != "url"}
+    with pytest.raises(KeyError):
+        issues.write_snapshot([row], out)
+    assert not (out / "snapshot.json").exists()
+
+
+def test_main_writes_once_and_refuses_before_a_second_read(tmp_path, capsys):
+    bad = tmp_path / "x" / "y"
+    with pytest.raises(RuntimeError):
+        issues.main(bad, runner(THREE, returncode=1))
+    assert not bad.exists()
+    out, run = tmp_path / "a" / "b", runner(THREE)
+    issues.main(out, run)
+    assert capsys.readouterr().out == "issues=3\n"
+    assert (out / "snapshot.json").exists() and (out / "index.tsv").exists() and (out / "issue-2.md").exists()
+    with pytest.raises(RuntimeError) as caught:
+        issues.main(out, run)
+    assert str(out) in str(caught.value) and len(run.calls) == 1
+
+
+def test_the_default_folder_of_main_is_beside_issues_py():
+    assert issues.OUT_DIR == pathlib.Path(issues.__file__).resolve().parent / "local" / "issues"
+    assert inspect.signature(issues.main).parameters["out_dir"].default == issues.OUT_DIR
=== full current contents with line numbers: .dev/eval-workspaces/exp-finding-followups/test_issues.py ===
   1	"""Tests for the issue snapshot, shortlist and quote check: made-up issues, no network."""
   2	
   3	import inspect
   4	import json
   5	import pathlib
   6	import types
   7	
   8	import issues
   9	import pytest
  10	
  11	HERE = pathlib.Path(__file__).parent
  12	
  13	
  14	def issue(number, title="a title", body="a body", state="OPEN"):
  15	    return {"number": number, "title": title, "state": state, "body": body,
  16	            "url": f"https://example.invalid/{number}"}
  17	
  18	
  19	def runner(rows=(), returncode=0, stdout=None):
  20	    """A made-up runner: records its calls and replies like a finished process."""
  21	    def run(args, **kwargs):
  22	        run.calls.append((args, kwargs))
  23	        out = json.dumps(list(rows)) if stdout is None else stdout
  24	        return types.SimpleNamespace(returncode=returncode, stdout=out, stderr="made-up failure")
  25	    run.calls = []
  26	    return run
  27	
  28	
  29	def test_fetch_returns_sorted_rows_with_the_five_fields():
  30	    run = runner([dict(issue(n), labels=["x"]) for n in (7, 2, 5)])
  31	    rows = issues.fetch(run)
  32	    assert [row["number"] for row in rows] == [2, 5, 7]
  33	    assert all(list(row) == ["number", "title", "state", "body", "url"] for row in rows)
  34	    assert len(run.calls) == 1
  35	    assert run.calls[0][0] == issues.GH_ARGS == [
  36	        "gh", "issue", "list", "--repo", "IronbellyOrg/IronClaude", "--state", "all",
  37	        "--limit", "5000", "--json", "number,title,state,body,url"]
  38	
  39	
  40	@pytest.mark.parametrize("reply", [
  41	    {"returncode": 1},
  42	    {"returncode": 1, "stdout": "[]"},
  43	    {"stdout": "not json"},
  44	    {"stdout": "{}"},
  45	    {"stdout": "[1]"},
  46	    {"rows": [{key: value for key, value in issue(1).items() if key != "body"}]},
  47	])
  48	def test_fetch_raises_on_a_failed_or_malformed_read(reply):
  49	    with pytest.raises(RuntimeError):
  50	        issues.fetch(runner(**reply))
  51	
  52	
  53	def test_fetch_accepts_an_empty_list_and_refuses_a_full_page():
  54	    assert issues.fetch(runner(stdout="[]")) == []
  55	    assert len(issues.fetch(runner([issue(n) for n in range(1, 5000)]))) == 4999
  56	    with pytest.raises(RuntimeError):
  57	        issues.fetch(runner([issue(n) for n in range(1, 5001)]))
  58	
  59	
  60	def test_the_code_holds_one_read_only_gh_argument_list():
  61	    for path in HERE.glob("*.py"):
  62	        if path.name.startswith("test_"):
  63	            continue
  64	        source = path.read_text(encoding="utf-8")
  65	        assert source.count('"gh"') + source.count("'gh'") == (path.name == "issues.py"), path.name
  66	    source = (HERE / "issues.py").read_text(encoding="utf-8")
  67	    assert "shell=True" not in source
  68	    for word in ("create", "edit", "comment", "close", "delete"):
  69	        assert f'"{word}"' not in source and f"'{word}'" not in source
  70	
  71	
  72	THREE = [issue(3, "third"), issue(1, "first", body="line one\nline two"), issue(2, "second", state="CLOSED")]
  73	
  74	
  75	def test_write_snapshot_writes_the_three_kinds_of_file(tmp_path):
  76	    out = tmp_path / "a" / "b"
  77	    rows = issues.fetch(runner(THREE))
  78	    assert issues.write_snapshot(rows, out) == 3
  79	    assert issues.load_snapshot(out) == rows
  80	    text = (out / "snapshot.json").read_text(encoding="utf-8")
  81	    assert text == json.dumps(rows, sort_keys=True) + "\n" and len(json.loads(text)) == len(THREE)
  82	    assert (out / "index.tsv").read_text(encoding="utf-8").splitlines() == [
  83	        "1\tOPEN\tfirst", "2\tCLOSED\tsecond", "3\tOPEN\tthird"]
  84	    assert sorted(path.name for path in out.glob("issue-*.md")) == ["issue-1.md", "issue-2.md", "issue-3.md"]
  85	    assert sorted(path.name for path in out.iterdir() if not path.name.startswith("issue-")) == [
  86	        "index.tsv", "snapshot.json"]
  87	    assert (out / "issue-1.md").read_text(encoding="utf-8") == (
  88	        "# 1: first\nstate: OPEN\nurl: https://example.invalid/1\n\nline one\nline two")
  89	
  90	
  91	def test_index_line_is_one_line_with_two_tabs():
  92	    line = issues.index_line(issue(9, "a\tb\nc   d"))
  93	    assert line == "9\tOPEN\ta b c d" and line.count("\t") == 2
  94	
  95	
  96	def test_a_second_write_snapshot_is_refused_and_changes_nothing(tmp_path):
  97	    out = tmp_path / "a" / "b"
  98	    issues.write_snapshot(issues.fetch(runner(THREE)), out)
  99	    before = (out / "snapshot.json").read_bytes()
 100	    with pytest.raises(RuntimeError) as caught:
 101	        issues.write_snapshot(issues.fetch(runner([issue(4)])), out)
 102	    assert str(out) in str(caught.value)
 103	    assert (out / "snapshot.json").read_bytes() == before and not (out / "issue-4.md").exists()
 104	
 105	
 106	def test_a_write_that_stops_half_way_leaves_no_snapshot(tmp_path):
 107	    out = tmp_path / "a" / "b"
 108	    row = {key: value for key, value in issue(1).items() if key != "url"}
 109	    with pytest.raises(KeyError):
 110	        issues.write_snapshot([row], out)
 111	    assert not (out / "snapshot.json").exists()
 112	
 113	
 114	def test_main_writes_once_and_refuses_before_a_second_read(tmp_path, capsys):
 115	    bad = tmp_path / "x" / "y"
 116	    with pytest.raises(RuntimeError):
 117	        issues.main(bad, runner(THREE, returncode=1))
 118	    assert not bad.exists()
 119	    out, run = tmp_path / "a" / "b", runner(THREE)
 120	    issues.main(out, run)
 121	    assert capsys.readouterr().out == "issues=3\n"
 122	    assert (out / "snapshot.json").exists() and (out / "index.tsv").exists() and (out / "issue-2.md").exists()
 123	    with pytest.raises(RuntimeError) as caught:
 124	        issues.main(out, run)
 125	    assert str(out) in str(caught.value) and len(run.calls) == 1
 126	
 127	
 128	def test_the_default_folder_of_main_is_beside_issues_py():
 129	    assert issues.OUT_DIR == pathlib.Path(issues.__file__).resolve().parent / "local" / "issues"
 130	    assert inspect.signature(issues.main).parameters["out_dir"].default == issues.OUT_DIR
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t2-red.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q   (new tests, before the code)
   2	.........FFFFFF......................................................... [ 97%]
   3	..                                                                       [100%]
   4	=================================== FAILURES ===================================
   5	______________ test_write_snapshot_writes_the_three_kinds_of_file ______________
   6	.dev/eval-workspaces/exp-finding-followups/test_issues.py:78: in test_write_snapshot_writes_the_three_kinds_of_file
   7	    assert issues.write_snapshot(rows, out) == 3
   8	           ^^^^^^^^^^^^^^^^^^^^^
   9	E   AttributeError: module 'issues' has no attribute 'write_snapshot'
  10	__________________ test_index_line_is_one_line_with_two_tabs ___________________
  11	.dev/eval-workspaces/exp-finding-followups/test_issues.py:92: in test_index_line_is_one_line_with_two_tabs
  12	    line = issues.index_line(issue(9, "a\tb\nc   d"))
  13	           ^^^^^^^^^^^^^^^^^
  14	E   AttributeError: module 'issues' has no attribute 'index_line'
  15	_________ test_a_second_write_snapshot_is_refused_and_changes_nothing __________
  16	.dev/eval-workspaces/exp-finding-followups/test_issues.py:98: in test_a_second_write_snapshot_is_refused_and_changes_nothing
  17	    issues.write_snapshot(issues.fetch(runner(THREE)), out)
  18	    ^^^^^^^^^^^^^^^^^^^^^
  19	E   AttributeError: module 'issues' has no attribute 'write_snapshot'
  20	_____________ test_a_write_that_stops_half_way_leaves_no_snapshot ______________
  21	.dev/eval-workspaces/exp-finding-followups/test_issues.py:110: in test_a_write_that_stops_half_way_leaves_no_snapshot
  22	    issues.write_snapshot([row], out)
  23	    ^^^^^^^^^^^^^^^^^^^^^
  24	E   AttributeError: module 'issues' has no attribute 'write_snapshot'
  25	____________ test_main_writes_once_and_refuses_before_a_second_read ____________
  26	.dev/eval-workspaces/exp-finding-followups/test_issues.py:117: in test_main_writes_once_and_refuses_before_a_second_read
  27	    issues.main(bad, runner(THREE, returncode=1))
  28	    ^^^^^^^^^^^
  29	E   AttributeError: module 'issues' has no attribute 'main'
  30	_____________ test_the_default_folder_of_main_is_beside_issues_py ______________
  31	.dev/eval-workspaces/exp-finding-followups/test_issues.py:129: in test_the_default_folder_of_main_is_beside_issues_py
  32	    assert issues.OUT_DIR == pathlib.Path(issues.__file__).resolve().parent / "local" / "issues"
  33	           ^^^^^^^^^^^^^^
  34	E   AttributeError: module 'issues' has no attribute 'OUT_DIR'
  35	=========================== short test summary info ============================
  36	FAILED .dev/eval-workspaces/exp-finding-followups/test_issues.py::test_write_snapshot_writes_the_three_kinds_of_file
  37	FAILED .dev/eval-workspaces/exp-finding-followups/test_issues.py::test_index_line_is_one_line_with_two_tabs
  38	FAILED .dev/eval-workspaces/exp-finding-followups/test_issues.py::test_a_second_write_snapshot_is_refused_and_changes_nothing
  39	FAILED .dev/eval-workspaces/exp-finding-followups/test_issues.py::test_a_write_that_stops_half_way_leaves_no_snapshot
  40	FAILED .dev/eval-workspaces/exp-finding-followups/test_issues.py::test_main_writes_once_and_refuses_before_a_second_read
  41	FAILED .dev/eval-workspaces/exp-finding-followups/test_issues.py::test_the_default_folder_of_main_is_beside_issues_py
  42	6 failed, 68 passed in 9.24s
  43	rc=1
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t2-green.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
   2	........................................................................ [ 97%]
   3	..                                                                       [100%]
   4	74 passed in 7.61s
   5	rc=0
   6	$ uv run ruff check .dev/eval-workspaces/exp-finding-followups/
   7	All checks passed!
   8	rc=0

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
