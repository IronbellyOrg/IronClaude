77e0b84ac6f8c90dc6f2e00eaeb67d6568362998
Review one task for spec compliance.

Task brief: 
## Task 3: Rank the 5 best issues for a finding and check a quote against an issue

Depends on: Task 2

Extend `test_issues.py` first, then `issues.py` (both in `.dev/eval-workspaces/exp-finding-followups/`). These functions read only their arguments: no file, no git, no `gh`.

- Text of an issue: its title, a newline, its body.
- `words(text)`: the set of lower-case runs of at least 3 letters, digits or underscores.
- `shortlist(finding, issues)`: `finding` is a finding row of `schema.py`. The cited path is `finding["path"]`, or `finding["path_raw"]` when `path` is empty, without a leading `./`; the file name is the part after its last `/`. An issue names the path when the cited path is not empty and the issue text holds the cited path or the file name. The issues are sorted by three keys in this order: issues that name the path first; then more words shared between `words(finding["text"])` and `words(issue text)` first; then the lower issue number first. The first 5 are returned (fewer when there are fewer than 5 issues), each as a dictionary with `number`, `title`, `state` and `body`, where `body` is the first 500 characters of the issue body.
- `quote_ok(quote, issue)`: true only when the quote, with white space stripped from both ends, is not empty, is found word for word in the issue text, and has the minimum size: at least 20 characters that are not white space, or it equals one full line of the issue text (compared with white space stripped from both ends of the line).

Acceptance criteria:
- An issue whose body holds only the file name of the cited path, not the full path, and shares no other word ranks above an issue that shares five words with the finding and does not name the file.
- A finding with an empty `path` and an empty `path_raw` puts no issue into the names-the-path group, so its order is by shared words, then by number.
- With 8 made-up issues, two calls of `shortlist` for the same finding give the same 5 entries in the same order, also when the issue list is passed in reversed order; two issues with equal keys come out in number order.
- Each entry has exactly the keys `number`, `title`, `state` and `body`; an issue body of 700 characters gives a `body` of 500 characters.
- `quote_ok` refuses a quote that is not in the issue; refuses a quote of 19 characters that are not white space when it is less than a full line; accepts the same text extended to 20; accepts a quote of 8 characters that is one full line of the body; refuses an empty quote and a quote of spaces only.
- The new tests were run once before the code and failed (saved as `./artifacts/t3-red.log`); afterwards the test command and the lint command of the Constraints pass.

AC ids (in source order):
T3.AC1: An issue whose body holds only the file name of the cited path, not the full path, and shares no other word ranks above an issue that shares five words with the finding and does not name the file.
T3.AC2: A finding with an empty `path` and an empty `path_raw` puts no issue into the names-the-path group, so its order is by shared words, then by number.
T3.AC3: With 8 made-up issues, two calls of `shortlist` for the same finding give the same 5 entries in the same order, also when the issue list is passed in reversed order; two issues with equal keys come out in number order.
T3.AC4: Each entry has exactly the keys `number`, `title`, `state` and `body`; an issue body of 700 characters gives a `body` of 500 characters.
T3.AC5: `quote_ok` refuses a quote that is not in the issue; refuses a quote of 19 characters that are not white space when it is less than a full line; accepts the same text extended to 20; accepts a quote of 8 characters that is one full line of the body; refuses an empty quote and a quote of spaces only.
T3.AC6: The new tests were run once before the code and failed (saved as `./artifacts/t3-red.log`); afterwards the test command and the lint command of the Constraints pass.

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

Start sha: 77e0b84ac6f8c90dc6f2e00eaeb67d6568362998
Diff against the start snapshot: 
--- a/.dev/eval-workspaces/exp-finding-followups/issues.py
+++ b/.dev/eval-workspaces/exp-finding-followups/issues.py
@@ -5,6 +5,7 @@
 
 import json
 import pathlib
+import re
 import subprocess
 
 import schema
@@ -65,6 +66,38 @@
     return json.loads((pathlib.Path(out_dir) / "snapshot.json").read_text(encoding="utf-8"))
 
 
+def _text(issue):
+    return f"{issue['title']}\n{issue['body']}"
+
+
+def words(text):
+    return set(re.findall(r"\w{3,}", text.lower()))
+
+
+def shortlist(finding, issues):
+    """The same 5 issues on every call: path-naming issues first, then shared words, then number."""
+    path = (finding["path"] or finding["path_raw"]).removeprefix("./")
+    parts = [part for part in (path, path.rsplit("/", 1)[-1]) if part]
+    mine = words(finding["text"])
+
+    def key(issue):
+        text = _text(issue)
+        return (not any(part in text for part in parts), -len(mine & words(text)), issue["number"])
+
+    return [
+        {"number": issue["number"], "title": issue["title"], "state": issue["state"], "body": issue["body"][:500]}
+        for issue in sorted(issues, key=key)[:5]
+    ]
+
+
+def quote_ok(quote, issue):
+    """True for a word-for-word quote of at least 20 non-space characters or one full line."""
+    quote, text = quote.strip(), _text(issue)
+    if not quote or quote not in text:
+        return False
+    return len("".join(quote.split())) >= 20 or quote in (line.strip() for line in text.split("\n"))
+
+
 def main(out_dir=OUT_DIR, run=subprocess.run):
     """The one read: refuse before any call when the folder exists, then fetch and save."""
     _refuse_existing(pathlib.Path(out_dir))
=== full current contents with line numbers: .dev/eval-workspaces/exp-finding-followups/issues.py ===
   1	"""Issue snapshot, shortlist and quote check of the finding follow-ups experiment (issue 1674, part 2).
   2	
   3	The issue list is read once, read-only; everything else works on the saved rows.
   4	"""
   5	
   6	import json
   7	import pathlib
   8	import re
   9	import subprocess
  10	
  11	import schema
  12	
  13	OUT_DIR = pathlib.Path(__file__).resolve().parent / "local" / "issues"
  14	LIMIT = 5000
  15	GH_ARGS = [
  16	    "gh", "issue", "list", "--repo", "IronbellyOrg/IronClaude", "--state", "all",
  17	    "--limit", str(LIMIT), "--json", ",".join(schema.ISSUE_FIELDS),
  18	]
  19	
  20	
  21	def fetch(run=subprocess.run):
  22	    """Read the whole issue list once; a failed or possibly cut read raises and returns nothing."""
  23	    reply = run(GH_ARGS, capture_output=True, text=True)
  24	    if reply.returncode != 0:
  25	        raise RuntimeError(f"issue list read failed (exit {reply.returncode}): {reply.stderr.strip()}")
  26	    try:
  27	        data = json.loads(reply.stdout)
  28	    except ValueError as err:
  29	        raise RuntimeError(f"issue list is not JSON: {err}") from err
  30	    if not isinstance(data, list):
  31	        raise RuntimeError("issue list is not a JSON list")
  32	    if len(data) >= LIMIT:
  33	        raise RuntimeError(f"issue list holds {len(data)} rows: it may be cut short at {LIMIT}")
  34	    try:
  35	        rows = [schema.make_row("issue", **{field: item[field] for field in schema.ISSUE_FIELDS}) for item in data]
  36	    except (KeyError, TypeError) as err:
  37	        raise RuntimeError(f"issue row without the five fields: {err!r}") from err
  38	    return sorted(rows, key=lambda row: row["number"])
  39	
  40	
  41	def index_line(row):
  42	    """Number, state and title on one line; white space in the title becomes single spaces."""
  43	    return "\t".join([str(row["number"]), row["state"], " ".join(row["title"].split())])
  44	
  45	
  46	def _refuse_existing(out):
  47	    if out.exists() or out.is_symlink():
  48	        raise RuntimeError(f"{out} already exists: remove that folder by hand before a new snapshot")
  49	
  50	
  51	def write_snapshot(rows, out_dir):
  52	    """Write index, issue files and, last, snapshot.json; its presence means the write finished."""
  53	    out = pathlib.Path(out_dir)
  54	    _refuse_existing(out)
  55	    rows = sorted(rows, key=lambda row: row["number"])
  56	    out.mkdir(parents=True)
  57	    (out / "index.tsv").write_text("".join(index_line(row) + "\n" for row in rows), encoding="utf-8")
  58	    for row in rows:
  59	        head = f"# {row['number']}: {row['title']}\nstate: {row['state']}\nurl: {row['url']}\n\n"
  60	        (out / f"issue-{row['number']}.md").write_text(head + row["body"], encoding="utf-8")
  61	    (out / "snapshot.json").write_text(json.dumps(rows, sort_keys=True) + "\n", encoding="utf-8")
  62	    return len(rows)
  63	
  64	
  65	def load_snapshot(out_dir):
  66	    return json.loads((pathlib.Path(out_dir) / "snapshot.json").read_text(encoding="utf-8"))
  67	
  68	
  69	def _text(issue):
  70	    return f"{issue['title']}\n{issue['body']}"
  71	
  72	
  73	def words(text):
  74	    return set(re.findall(r"\w{3,}", text.lower()))
  75	
  76	
  77	def shortlist(finding, issues):
  78	    """The same 5 issues on every call: path-naming issues first, then shared words, then number."""
  79	    path = (finding["path"] or finding["path_raw"]).removeprefix("./")
  80	    parts = [part for part in (path, path.rsplit("/", 1)[-1]) if part]
  81	    mine = words(finding["text"])
  82	
  83	    def key(issue):
  84	        text = _text(issue)
  85	        return (not any(part in text for part in parts), -len(mine & words(text)), issue["number"])
  86	
  87	    return [
  88	        {"number": issue["number"], "title": issue["title"], "state": issue["state"], "body": issue["body"][:500]}
  89	        for issue in sorted(issues, key=key)[:5]
  90	    ]
  91	
  92	
  93	def quote_ok(quote, issue):
  94	    """True for a word-for-word quote of at least 20 non-space characters or one full line."""
  95	    quote, text = quote.strip(), _text(issue)
  96	    if not quote or quote not in text:
  97	        return False
  98	    return len("".join(quote.split())) >= 20 or quote in (line.strip() for line in text.split("\n"))
  99	
 100	
 101	def main(out_dir=OUT_DIR, run=subprocess.run):
 102	    """The one read: refuse before any call when the folder exists, then fetch and save."""
 103	    _refuse_existing(pathlib.Path(out_dir))
 104	    print(f"issues={write_snapshot(fetch(run), out_dir)}")
 105	
 106	
 107	if __name__ == "__main__":
 108	    main()
--- a/.dev/eval-workspaces/exp-finding-followups/test_issues.py
+++ b/.dev/eval-workspaces/exp-finding-followups/test_issues.py
@@ -7,6 +7,7 @@
 
 import issues
 import pytest
+import schema
 
 HERE = pathlib.Path(__file__).parent
 
@@ -128,3 +129,51 @@
 def test_the_default_folder_of_main_is_beside_issues_py():
     assert issues.OUT_DIR == pathlib.Path(issues.__file__).resolve().parent / "local" / "issues"
     assert inspect.signature(issues.main).parameters["out_dir"].default == issues.OUT_DIR
+
+
+def finding(text, path="", path_raw="", fid="f1"):
+    return schema.make_row("finding", id=fid, text=text, path=path, path_raw=path_raw)
+
+
+def numbers(entries):
+    return [entry["number"] for entry in entries]
+
+
+def test_an_issue_that_names_only_the_file_ranks_first():
+    found = finding("retry budget overflow halts ladder early", path="./src/pkg/ladder_rules.py")
+    pool = [
+        issue(1, "retry budget overflow", "halts ladder sometimes"),
+        issue(2, "unrelated", "look at ladder_rules.py please"),
+    ]
+    assert "src/pkg/ladder_rules.py" not in pool[1]["body"]
+    assert len(issues.words(found["text"]) & issues.words("retry budget overflow\nhalts ladder sometimes")) == 5
+    assert numbers(issues.shortlist(found, pool)) == [2, 1]
+    raw = finding("retry budget overflow halts ladder early", path_raw="src/pkg/ladder_rules.py")
+    assert numbers(issues.shortlist(raw, pool)) == [2, 1]
+
+
+def test_without_a_path_the_order_is_shared_words_then_number():
+    found = finding("alpha bravo charlie")
+    pool = [issue(4, "alpha"), issue(3, "alpha bravo"), issue(2, "alpha"), issue(1, "nothing shared")]
+    assert numbers(issues.shortlist(found, pool)) == [3, 2, 4, 1]
+
+
+def test_the_shortlist_is_the_same_five_on_every_call():
+    found = finding("alpha bravo charlie delta")
+    pool = [issue(n, "alpha bravo" if n % 2 else "alpha", "x" * 700) for n in range(1, 9)]
+    first = issues.shortlist(found, pool)
+    assert first == issues.shortlist(found, pool) == issues.shortlist(found, pool[::-1])
+    assert numbers(first) == [1, 3, 5, 7, 2]
+    assert all(list(entry) == ["number", "title", "state", "body"] for entry in first)
+    assert all(len(entry["body"]) == 500 for entry in first)
+    assert numbers(issues.shortlist(found, pool[:3])) == [1, 3, 2]
+
+
+def test_quote_ok_needs_the_exact_words_and_the_minimum_size():
+    target = issue(1, "a title", "abcdefghij klmnopqrst uvwxyz\ntiny row\n  padded line  \nlast")
+    assert not issues.quote_ok("these words are nowhere in the issue", target)
+    assert not issues.quote_ok("abcdefghij klmnopqrs", target)
+    assert issues.quote_ok("abcdefghij klmnopqrst", target)
+    assert issues.quote_ok("  tiny row\n", target) and issues.quote_ok("padded line", target)
+    assert issues.quote_ok("a title", target) and not issues.quote_ok("tiny", target)
+    assert not issues.quote_ok("", target) and not issues.quote_ok("   ", target)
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
  10	import schema
  11	
  12	HERE = pathlib.Path(__file__).parent
  13	
  14	
  15	def issue(number, title="a title", body="a body", state="OPEN"):
  16	    return {"number": number, "title": title, "state": state, "body": body,
  17	            "url": f"https://example.invalid/{number}"}
  18	
  19	
  20	def runner(rows=(), returncode=0, stdout=None):
  21	    """A made-up runner: records its calls and replies like a finished process."""
  22	    def run(args, **kwargs):
  23	        run.calls.append((args, kwargs))
  24	        out = json.dumps(list(rows)) if stdout is None else stdout
  25	        return types.SimpleNamespace(returncode=returncode, stdout=out, stderr="made-up failure")
  26	    run.calls = []
  27	    return run
  28	
  29	
  30	def test_fetch_returns_sorted_rows_with_the_five_fields():
  31	    run = runner([dict(issue(n), labels=["x"]) for n in (7, 2, 5)])
  32	    rows = issues.fetch(run)
  33	    assert [row["number"] for row in rows] == [2, 5, 7]
  34	    assert all(list(row) == ["number", "title", "state", "body", "url"] for row in rows)
  35	    assert len(run.calls) == 1
  36	    assert run.calls[0][0] == issues.GH_ARGS == [
  37	        "gh", "issue", "list", "--repo", "IronbellyOrg/IronClaude", "--state", "all",
  38	        "--limit", "5000", "--json", "number,title,state,body,url"]
  39	
  40	
  41	@pytest.mark.parametrize("reply", [
  42	    {"returncode": 1},
  43	    {"returncode": 1, "stdout": "[]"},
  44	    {"stdout": "not json"},
  45	    {"stdout": "{}"},
  46	    {"stdout": "[1]"},
  47	    {"rows": [{key: value for key, value in issue(1).items() if key != "body"}]},
  48	])
  49	def test_fetch_raises_on_a_failed_or_malformed_read(reply):
  50	    with pytest.raises(RuntimeError):
  51	        issues.fetch(runner(**reply))
  52	
  53	
  54	def test_fetch_accepts_an_empty_list_and_refuses_a_full_page():
  55	    assert issues.fetch(runner(stdout="[]")) == []
  56	    assert len(issues.fetch(runner([issue(n) for n in range(1, 5000)]))) == 4999
  57	    with pytest.raises(RuntimeError):
  58	        issues.fetch(runner([issue(n) for n in range(1, 5001)]))
  59	
  60	
  61	def test_the_code_holds_one_read_only_gh_argument_list():
  62	    for path in HERE.glob("*.py"):
  63	        if path.name.startswith("test_"):
  64	            continue
  65	        source = path.read_text(encoding="utf-8")
  66	        assert source.count('"gh"') + source.count("'gh'") == (path.name == "issues.py"), path.name
  67	    source = (HERE / "issues.py").read_text(encoding="utf-8")
  68	    assert "shell=True" not in source
  69	    for word in ("create", "edit", "comment", "close", "delete"):
  70	        assert f'"{word}"' not in source and f"'{word}'" not in source
  71	
  72	
  73	THREE = [issue(3, "third"), issue(1, "first", body="line one\nline two"), issue(2, "second", state="CLOSED")]
  74	
  75	
  76	def test_write_snapshot_writes_the_three_kinds_of_file(tmp_path):
  77	    out = tmp_path / "a" / "b"
  78	    rows = issues.fetch(runner(THREE))
  79	    assert issues.write_snapshot(rows, out) == 3
  80	    assert issues.load_snapshot(out) == rows
  81	    text = (out / "snapshot.json").read_text(encoding="utf-8")
  82	    assert text == json.dumps(rows, sort_keys=True) + "\n" and len(json.loads(text)) == len(THREE)
  83	    assert (out / "index.tsv").read_text(encoding="utf-8").splitlines() == [
  84	        "1\tOPEN\tfirst", "2\tCLOSED\tsecond", "3\tOPEN\tthird"]
  85	    assert sorted(path.name for path in out.glob("issue-*.md")) == ["issue-1.md", "issue-2.md", "issue-3.md"]
  86	    assert sorted(path.name for path in out.iterdir() if not path.name.startswith("issue-")) == [
  87	        "index.tsv", "snapshot.json"]
  88	    assert (out / "issue-1.md").read_text(encoding="utf-8") == (
  89	        "# 1: first\nstate: OPEN\nurl: https://example.invalid/1\n\nline one\nline two")
  90	
  91	
  92	def test_index_line_is_one_line_with_two_tabs():
  93	    line = issues.index_line(issue(9, "a\tb\nc   d"))
  94	    assert line == "9\tOPEN\ta b c d" and line.count("\t") == 2
  95	
  96	
  97	def test_a_second_write_snapshot_is_refused_and_changes_nothing(tmp_path):
  98	    out = tmp_path / "a" / "b"
  99	    issues.write_snapshot(issues.fetch(runner(THREE)), out)
 100	    before = (out / "snapshot.json").read_bytes()
 101	    with pytest.raises(RuntimeError) as caught:
 102	        issues.write_snapshot(issues.fetch(runner([issue(4)])), out)
 103	    assert str(out) in str(caught.value)
 104	    assert (out / "snapshot.json").read_bytes() == before and not (out / "issue-4.md").exists()
 105	
 106	
 107	def test_a_write_that_stops_half_way_leaves_no_snapshot(tmp_path):
 108	    out = tmp_path / "a" / "b"
 109	    row = {key: value for key, value in issue(1).items() if key != "url"}
 110	    with pytest.raises(KeyError):
 111	        issues.write_snapshot([row], out)
 112	    assert not (out / "snapshot.json").exists()
 113	
 114	
 115	def test_main_writes_once_and_refuses_before_a_second_read(tmp_path, capsys):
 116	    bad = tmp_path / "x" / "y"
 117	    with pytest.raises(RuntimeError):
 118	        issues.main(bad, runner(THREE, returncode=1))
 119	    assert not bad.exists()
 120	    out, run = tmp_path / "a" / "b", runner(THREE)
 121	    issues.main(out, run)
 122	    assert capsys.readouterr().out == "issues=3\n"
 123	    assert (out / "snapshot.json").exists() and (out / "index.tsv").exists() and (out / "issue-2.md").exists()
 124	    with pytest.raises(RuntimeError) as caught:
 125	        issues.main(out, run)
 126	    assert str(out) in str(caught.value) and len(run.calls) == 1
 127	
 128	
 129	def test_the_default_folder_of_main_is_beside_issues_py():
 130	    assert issues.OUT_DIR == pathlib.Path(issues.__file__).resolve().parent / "local" / "issues"
 131	    assert inspect.signature(issues.main).parameters["out_dir"].default == issues.OUT_DIR
 132	
 133	
 134	def finding(text, path="", path_raw="", fid="f1"):
 135	    return schema.make_row("finding", id=fid, text=text, path=path, path_raw=path_raw)
 136	
 137	
 138	def numbers(entries):
 139	    return [entry["number"] for entry in entries]
 140	
 141	
 142	def test_an_issue_that_names_only_the_file_ranks_first():
 143	    found = finding("retry budget overflow halts ladder early", path="./src/pkg/ladder_rules.py")
 144	    pool = [
 145	        issue(1, "retry budget overflow", "halts ladder sometimes"),
 146	        issue(2, "unrelated", "look at ladder_rules.py please"),
 147	    ]
 148	    assert "src/pkg/ladder_rules.py" not in pool[1]["body"]
 149	    assert len(issues.words(found["text"]) & issues.words("retry budget overflow\nhalts ladder sometimes")) == 5
 150	    assert numbers(issues.shortlist(found, pool)) == [2, 1]
 151	    raw = finding("retry budget overflow halts ladder early", path_raw="src/pkg/ladder_rules.py")
 152	    assert numbers(issues.shortlist(raw, pool)) == [2, 1]
 153	
 154	
 155	def test_without_a_path_the_order_is_shared_words_then_number():
 156	    found = finding("alpha bravo charlie")
 157	    pool = [issue(4, "alpha"), issue(3, "alpha bravo"), issue(2, "alpha"), issue(1, "nothing shared")]
 158	    assert numbers(issues.shortlist(found, pool)) == [3, 2, 4, 1]
 159	
 160	
 161	def test_the_shortlist_is_the_same_five_on_every_call():
 162	    found = finding("alpha bravo charlie delta")
 163	    pool = [issue(n, "alpha bravo" if n % 2 else "alpha", "x" * 700) for n in range(1, 9)]
 164	    first = issues.shortlist(found, pool)
 165	    assert first == issues.shortlist(found, pool) == issues.shortlist(found, pool[::-1])
 166	    assert numbers(first) == [1, 3, 5, 7, 2]
 167	    assert all(list(entry) == ["number", "title", "state", "body"] for entry in first)
 168	    assert all(len(entry["body"]) == 500 for entry in first)
 169	    assert numbers(issues.shortlist(found, pool[:3])) == [1, 3, 2]
 170	
 171	
 172	def test_quote_ok_needs_the_exact_words_and_the_minimum_size():
 173	    target = issue(1, "a title", "abcdefghij klmnopqrst uvwxyz\ntiny row\n  padded line  \nlast")
 174	    assert not issues.quote_ok("these words are nowhere in the issue", target)
 175	    assert not issues.quote_ok("abcdefghij klmnopqrs", target)
 176	    assert issues.quote_ok("abcdefghij klmnopqrst", target)
 177	    assert issues.quote_ok("  tiny row\n", target) and issues.quote_ok("padded line", target)
 178	    assert issues.quote_ok("a title", target) and not issues.quote_ok("tiny", target)
 179	    assert not issues.quote_ok("", target) and not issues.quote_ok("   ", target)
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t3-red.log ===
   1	$ uv run pytest test_issues.py -q   (the final Task 3 tests against issues.py as it was at the start of Task 3, run on copies in a temporary folder; a first failing run in the experiment folder lacked the schema import in the test file and was replaced by this one)
   2	...............FFFF                                                      [100%]
   3	=================================== FAILURES ===================================
   4	______________ test_an_issue_that_names_only_the_file_ranks_first ______________
   5	
   6	    def test_an_issue_that_names_only_the_file_ranks_first():
   7	        found = finding("retry budget overflow halts ladder early", path="./src/pkg/ladder_rules.py")
   8	        pool = [
   9	            issue(1, "retry budget overflow", "halts ladder sometimes"),
  10	            issue(2, "unrelated", "look at ladder_rules.py please"),
  11	        ]
  12	        assert "src/pkg/ladder_rules.py" not in pool[1]["body"]
  13	>       assert len(issues.words(found["text"]) & issues.words("retry budget overflow\nhalts ladder sometimes")) == 5
  14	                   ^^^^^^^^^^^^
  15	E       AttributeError: module 'issues' has no attribute 'words'
  16	
  17	/tmp/ic1674-p2/red3/test_issues.py:149: AttributeError
  18	__________ test_without_a_path_the_order_is_shared_words_then_number ___________
  19	
  20	    def test_without_a_path_the_order_is_shared_words_then_number():
  21	        found = finding("alpha bravo charlie")
  22	        pool = [issue(4, "alpha"), issue(3, "alpha bravo"), issue(2, "alpha"), issue(1, "nothing shared")]
  23	>       assert numbers(issues.shortlist(found, pool)) == [3, 2, 4, 1]
  24	                       ^^^^^^^^^^^^^^^^
  25	E       AttributeError: module 'issues' has no attribute 'shortlist'
  26	
  27	/tmp/ic1674-p2/red3/test_issues.py:158: AttributeError
  28	______________ test_the_shortlist_is_the_same_five_on_every_call _______________
  29	
  30	    def test_the_shortlist_is_the_same_five_on_every_call():
  31	        found = finding("alpha bravo charlie delta")
  32	        pool = [issue(n, "alpha bravo" if n % 2 else "alpha", "x" * 700) for n in range(1, 9)]
  33	>       first = issues.shortlist(found, pool)
  34	                ^^^^^^^^^^^^^^^^
  35	E       AttributeError: module 'issues' has no attribute 'shortlist'
  36	
  37	/tmp/ic1674-p2/red3/test_issues.py:164: AttributeError
  38	___________ test_quote_ok_needs_the_exact_words_and_the_minimum_size ___________
  39	
  40	    def test_quote_ok_needs_the_exact_words_and_the_minimum_size():
  41	        target = issue(1, "a title", "abcdefghij klmnopqrst uvwxyz\ntiny row\n  padded line  \nlast")
  42	>       assert not issues.quote_ok("these words are nowhere in the issue", target)
  43	                   ^^^^^^^^^^^^^^^
  44	E       AttributeError: module 'issues' has no attribute 'quote_ok'
  45	
  46	/tmp/ic1674-p2/red3/test_issues.py:174: AttributeError
  47	=========================== short test summary info ============================
  48	FAILED ../../../../../../tmp/ic1674-p2/red3/test_issues.py::test_an_issue_that_names_only_the_file_ranks_first
  49	FAILED ../../../../../../tmp/ic1674-p2/red3/test_issues.py::test_without_a_path_the_order_is_shared_words_then_number
  50	FAILED ../../../../../../tmp/ic1674-p2/red3/test_issues.py::test_the_shortlist_is_the_same_five_on_every_call
  51	FAILED ../../../../../../tmp/ic1674-p2/red3/test_issues.py::test_quote_ok_needs_the_exact_words_and_the_minimum_size
  52	4 failed, 15 passed in 0.18s
  53	rc=1
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t3-green.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
   2	........................................................................ [ 92%]
   3	......                                                                   [100%]
   4	78 passed in 7.90s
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
