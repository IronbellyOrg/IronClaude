41bb88ee330a36a4ff645d143d0b3f8ab58ddc88
Review one task for spec compliance.

Task brief: 
## Task 4: Add the known-match check, and check scope, size and evidence

Depends on: Task 3

Extend `test_issues.py` first, then `issues.py` (both in `.dev/eval-workspaces/exp-finding-followups/`).

- `index_hits(finding, issues)`: the numbers of the issues whose title shares at least 2 words of 5 or more characters (by `words`) with `finding["text"]`; the number and the state of the index line do not count. This is this part's fixed reading of "found through the index" in the sub-issue: the source names the index search and does not define it for a script.
- `known_match(pairs, issues)`: `pairs` is a list of `(finding, issue number)`, each a made-up finding that paraphrases that issue without naming its path. A pair is found when the number equals the `number` of an entry of `shortlist(finding, issues)` or is in `index_hits(finding, issues)`. It returns a dictionary with `checked` (number of pairs), `missing` (the `id` of each finding not found, in input order) and `passed`, which is true only when `checked` is at least 5 and `missing` is empty. Part 7 calls it before the freeze.

Acceptance criteria:
- Five made-up findings with empty `path` and `path_raw`, each paraphrasing one of at least 12 made-up issues, give `passed` true, `checked` 5 and an empty `missing`.
- When the finding of one of the five pairs is replaced by a finding whose issue stays in the list but lies outside its shortlist of 5, and the issue's title shares with that finding exactly one word of 5 or more characters and at least 2 words of exactly 4 characters (the issue's state is `CLOSED` and its number has 5 digits, and the finding text holds the word `closed` and that number), `index_hits` does not return the issue, `passed` is false and `missing` holds that finding's `id`. A pair whose issue number is not in the list is also reported in `missing`.
- Four found pairs give `passed` false (fewer than 5).
- A pair whose issue is outside the shortlist of 5 (more than 5 issues share more words with it) and whose title shares 2 words of 5 or more characters with the finding is not in `missing` of `known_match` for that pair, and the test asserts that no shortlist entry has that number.
- A pair whose issue shares words with the finding only in its body, so that `index_hits` does not return it, is not in `missing` of `known_match` for that pair: the test also asserts that a shortlist entry has that number and that `index_hits` does not hold it.
- The new tests were run once before the code and failed (saved as `./artifacts/t4-red.log`); afterwards `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and `uv run ruff check .dev/eval-workspaces/exp-finding-followups/` pass, and that last test output is saved as `./artifacts/t4-green.log`.
- Scope check, after the tests and the lint pass: the two allowed places are staged by name with `git add .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/` (never `git add -A`, never `git add .`). The output of `git -c core.quotePath=false diff --cached --name-only` (the staged change against the branch head) is saved as the first part of `./artifacts/t4-scope.log`. The check passes only when the list holds `.dev/eval-workspaces/exp-finding-followups/issues.py` and `.dev/eval-workspaces/exp-finding-followups/test_issues.py`, every line starts with `.dev/eval-workspaces/exp-finding-followups/` or `.dev/tasks/`, the only lines under the experiment folder are those two files, and no line holds `/local/`.
- Size record, after the scope check: `./artifacts/t4-scope.log` also holds the output of `git diff --cached --numstat` and one line with the added plus removed lines of `issues.py` plus `test_issues.py`, the line count of this plan file, and the running total with part 1's 1,047. A running total above 2,000 is a blocker to report.
- Evidence check, after the size record: `uv run superclaude evidence check --staged` exits 0 and its output is saved as `./artifacts/t4-evidence.log`. Nothing is committed by this task.

AC ids (in source order):
T4.AC1: Five made-up findings with empty `path` and `path_raw`, each paraphrasing one of at least 12 made-up issues, give `passed` true, `checked` 5 and an empty `missing`.
T4.AC2: When the finding of one of the five pairs is replaced by a finding whose issue stays in the list but lies outside its shortlist of 5, and the issue's title shares with that finding exactly one word of 5 or more characters and at least 2 words of exactly 4 characters (the issue's state is `CLOSED` and its number has 5 digits, and the finding text holds the word `closed` and that number), `index_hits` does not return the issue, `passed` is false and `missing` holds that finding's `id`. A pair whose issue number is not in the list is also reported in `missing`.
T4.AC3: Four found pairs give `passed` false (fewer than 5).
T4.AC4: A pair whose issue is outside the shortlist of 5 (more than 5 issues share more words with it) and whose title shares 2 words of 5 or more characters with the finding is not in `missing` of `known_match` for that pair, and the test asserts that no shortlist entry has that number.
T4.AC5: A pair whose issue shares words with the finding only in its body, so that `index_hits` does not return it, is not in `missing` of `known_match` for that pair: the test also asserts that a shortlist entry has that number and that `index_hits` does not hold it.
T4.AC6: The new tests were run once before the code and failed (saved as `./artifacts/t4-red.log`); afterwards `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and `uv run ruff check .dev/eval-workspaces/exp-finding-followups/` pass, and that last test output is saved as `./artifacts/t4-green.log`.
T4.AC7: Scope check, after the tests and the lint pass: the two allowed places are staged by name with `git add .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/` (never `git add -A`, never `git add .`). The output of `git -c core.quotePath=false diff --cached --name-only` (the staged change against the branch head) is saved as the first part of `./artifacts/t4-scope.log`. The check passes only when the list holds `.dev/eval-workspaces/exp-finding-followups/issues.py` and `.dev/eval-workspaces/exp-finding-followups/test_issues.py`, every line starts with `.dev/eval-workspaces/exp-finding-followups/` or `.dev/tasks/`, the only lines under the experiment folder are those two files, and no line holds `/local/`.
T4.AC8: Size record, after the scope check: `./artifacts/t4-scope.log` also holds the output of `git diff --cached --numstat` and one line with the added plus removed lines of `issues.py` plus `test_issues.py`, the line count of this plan file, and the running total with part 1's 1,047. A running total above 2,000 is a blocker to report.
T4.AC9: Evidence check, after the size record: `uv run superclaude evidence check --staged` exits 0 and its output is saved as `./artifacts/t4-evidence.log`. Nothing is committed by this task.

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

Start sha: 41bb88ee330a36a4ff645d143d0b3f8ab58ddc88
Diff against the start snapshot: 
--- a/.dev/eval-workspaces/exp-finding-followups/issues.py
+++ b/.dev/eval-workspaces/exp-finding-followups/issues.py
@@ -98,6 +98,22 @@
     return len("".join(quote.split())) >= 20 or quote in (line.strip() for line in text.split("\n"))
 
 
+def index_hits(finding, issues):
+    """Numbers of the issues whose title shares at least 2 words of 5 or more characters with the finding."""
+    mine = {word for word in words(finding["text"]) if len(word) >= 5}
+    return [issue["number"] for issue in issues if len(mine & words(issue["title"])) >= 2]
+
+
+def known_match(pairs, issues):
+    """Do made-up findings that paraphrase an issue find it, by shortlist or index? Needs 5 pairs to pass."""
+    missing = [
+        finding["id"] for finding, number in pairs
+        if number not in [entry["number"] for entry in shortlist(finding, issues)]
+        and number not in index_hits(finding, issues)
+    ]
+    return {"checked": len(pairs), "missing": missing, "passed": len(pairs) >= 5 and not missing}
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
 101	def index_hits(finding, issues):
 102	    """Numbers of the issues whose title shares at least 2 words of 5 or more characters with the finding."""
 103	    mine = {word for word in words(finding["text"]) if len(word) >= 5}
 104	    return [issue["number"] for issue in issues if len(mine & words(issue["title"])) >= 2]
 105	
 106	
 107	def known_match(pairs, issues):
 108	    """Do made-up findings that paraphrase an issue find it, by shortlist or index? Needs 5 pairs to pass."""
 109	    missing = [
 110	        finding["id"] for finding, number in pairs
 111	        if number not in [entry["number"] for entry in shortlist(finding, issues)]
 112	        and number not in index_hits(finding, issues)
 113	    ]
 114	    return {"checked": len(pairs), "missing": missing, "passed": len(pairs) >= 5 and not missing}
 115	
 116	
 117	def main(out_dir=OUT_DIR, run=subprocess.run):
 118	    """The one read: refuse before any call when the folder exists, then fetch and save."""
 119	    _refuse_existing(pathlib.Path(out_dir))
 120	    print(f"issues={write_snapshot(fetch(run), out_dir)}")
 121	
 122	
 123	if __name__ == "__main__":
 124	    main()
--- a/.dev/eval-workspaces/exp-finding-followups/test_issues.py
+++ b/.dev/eval-workspaces/exp-finding-followups/test_issues.py
@@ -177,3 +177,43 @@
     assert issues.quote_ok("  tiny row\n", target) and issues.quote_ok("padded line", target)
     assert issues.quote_ok("a title", target) and not issues.quote_ok("tiny", target)
     assert not issues.quote_ok("", target) and not issues.quote_ok("   ", target)
+
+
+CROWD = "crowd alpha bravo charlie"
+POOL = (
+    [issue(100 + n, f"topic{n} widget{n} failure") for n in range(1, 6)]
+    + [issue(200 + n, f"filler number {n}") for n in range(1, 8)]
+    + [issue(300 + n, "note", CROWD) for n in range(1, 7)]
+    + [issue(12345, "lamp desk bulb glowing", "", "CLOSED"), issue(400, "amber ivory thing"),
+       issue(500, "misc", "zebra quartz mango")]
+)
+GOOD = [(finding(f"topic{n} widget{n} breaks", fid=f"g{n}"), 100 + n) for n in range(1, 6)]
+
+
+def test_known_match_passes_for_five_paraphrased_findings():
+    assert all(not found["path"] and not found["path_raw"] for found, _ in GOOD)
+    assert issues.known_match(GOOD, POOL) == {"checked": 5, "missing": [], "passed": True}
+
+
+def test_known_match_reports_an_issue_that_is_present_but_not_reached():
+    lost = finding(f"lamp desk glowing closed 12345 {CROWD}", fid="lost")
+    assert 12345 in numbers(POOL) and 12345 not in numbers(issues.shortlist(lost, POOL))
+    assert 12345 not in issues.index_hits(lost, POOL)
+    result = issues.known_match(GOOD[:4] + [(lost, 12345)], POOL)
+    assert result == {"checked": 5, "missing": ["lost"], "passed": False}
+    absent = issues.known_match(GOOD[:4] + [(GOOD[4][0], 99999)], POOL)
+    assert absent == {"checked": 5, "missing": ["g5"], "passed": False}
+
+
+def test_four_found_pairs_do_not_pass():
+    assert issues.known_match(GOOD[:4], POOL) == {"checked": 4, "missing": [], "passed": False}
+
+
+def test_a_pair_is_found_through_the_index_alone_or_the_shortlist_alone():
+    by_index = finding(f"amber ivory {CROWD}", fid="idx")
+    assert 400 not in numbers(issues.shortlist(by_index, POOL))
+    assert issues.index_hits(by_index, POOL) == [400]
+    by_body = finding("zebra quartz mango", fid="body")
+    assert 500 in numbers(issues.shortlist(by_body, POOL)) and 500 not in issues.index_hits(by_body, POOL)
+    result = issues.known_match(GOOD[:3] + [(by_index, 400), (by_body, 500)], POOL)
+    assert result == {"checked": 5, "missing": [], "passed": True}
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
 180	
 181	
 182	CROWD = "crowd alpha bravo charlie"
 183	POOL = (
 184	    [issue(100 + n, f"topic{n} widget{n} failure") for n in range(1, 6)]
 185	    + [issue(200 + n, f"filler number {n}") for n in range(1, 8)]
 186	    + [issue(300 + n, "note", CROWD) for n in range(1, 7)]
 187	    + [issue(12345, "lamp desk bulb glowing", "", "CLOSED"), issue(400, "amber ivory thing"),
 188	       issue(500, "misc", "zebra quartz mango")]
 189	)
 190	GOOD = [(finding(f"topic{n} widget{n} breaks", fid=f"g{n}"), 100 + n) for n in range(1, 6)]
 191	
 192	
 193	def test_known_match_passes_for_five_paraphrased_findings():
 194	    assert all(not found["path"] and not found["path_raw"] for found, _ in GOOD)
 195	    assert issues.known_match(GOOD, POOL) == {"checked": 5, "missing": [], "passed": True}
 196	
 197	
 198	def test_known_match_reports_an_issue_that_is_present_but_not_reached():
 199	    lost = finding(f"lamp desk glowing closed 12345 {CROWD}", fid="lost")
 200	    assert 12345 in numbers(POOL) and 12345 not in numbers(issues.shortlist(lost, POOL))
 201	    assert 12345 not in issues.index_hits(lost, POOL)
 202	    result = issues.known_match(GOOD[:4] + [(lost, 12345)], POOL)
 203	    assert result == {"checked": 5, "missing": ["lost"], "passed": False}
 204	    absent = issues.known_match(GOOD[:4] + [(GOOD[4][0], 99999)], POOL)
 205	    assert absent == {"checked": 5, "missing": ["g5"], "passed": False}
 206	
 207	
 208	def test_four_found_pairs_do_not_pass():
 209	    assert issues.known_match(GOOD[:4], POOL) == {"checked": 4, "missing": [], "passed": False}
 210	
 211	
 212	def test_a_pair_is_found_through_the_index_alone_or_the_shortlist_alone():
 213	    by_index = finding(f"amber ivory {CROWD}", fid="idx")
 214	    assert 400 not in numbers(issues.shortlist(by_index, POOL))
 215	    assert issues.index_hits(by_index, POOL) == [400]
 216	    by_body = finding("zebra quartz mango", fid="body")
 217	    assert 500 in numbers(issues.shortlist(by_body, POOL)) and 500 not in issues.index_hits(by_body, POOL)
 218	    result = issues.known_match(GOOD[:3] + [(by_index, 400), (by_body, 500)], POOL)
 219	    assert result == {"checked": 5, "missing": [], "passed": True}
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t4-red.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q   (new tests, before the code)
   2	...................FFFF................................................. [ 87%]
   3	..........                                                               [100%]
   4	=================================== FAILURES ===================================
   5	____________ test_known_match_passes_for_five_paraphrased_findings _____________
   6	.dev/eval-workspaces/exp-finding-followups/test_issues.py:195: in test_known_match_passes_for_five_paraphrased_findings
   7	    assert issues.known_match(GOOD, POOL) == {"checked": 5, "missing": [], "passed": True}
   8	           ^^^^^^^^^^^^^^^^^^
   9	E   AttributeError: module 'issues' has no attribute 'known_match'
  10	______ test_known_match_reports_an_issue_that_is_present_but_not_reached _______
  11	.dev/eval-workspaces/exp-finding-followups/test_issues.py:201: in test_known_match_reports_an_issue_that_is_present_but_not_reached
  12	    assert 12345 not in issues.index_hits(lost, POOL)
  13	                        ^^^^^^^^^^^^^^^^^
  14	E   AttributeError: module 'issues' has no attribute 'index_hits'
  15	______________________ test_four_found_pairs_do_not_pass _______________________
  16	.dev/eval-workspaces/exp-finding-followups/test_issues.py:209: in test_four_found_pairs_do_not_pass
  17	    assert issues.known_match(GOOD[:4], POOL) == {"checked": 4, "missing": [], "passed": False}
  18	           ^^^^^^^^^^^^^^^^^^
  19	E   AttributeError: module 'issues' has no attribute 'known_match'
  20	_____ test_a_pair_is_found_through_the_index_alone_or_the_shortlist_alone ______
  21	.dev/eval-workspaces/exp-finding-followups/test_issues.py:215: in test_a_pair_is_found_through_the_index_alone_or_the_shortlist_alone
  22	    assert issues.index_hits(by_index, POOL) == [400]
  23	           ^^^^^^^^^^^^^^^^^
  24	E   AttributeError: module 'issues' has no attribute 'index_hits'
  25	=========================== short test summary info ============================
  26	FAILED .dev/eval-workspaces/exp-finding-followups/test_issues.py::test_known_match_passes_for_five_paraphrased_findings
  27	FAILED .dev/eval-workspaces/exp-finding-followups/test_issues.py::test_known_match_reports_an_issue_that_is_present_but_not_reached
  28	FAILED .dev/eval-workspaces/exp-finding-followups/test_issues.py::test_four_found_pairs_do_not_pass
  29	FAILED .dev/eval-workspaces/exp-finding-followups/test_issues.py::test_a_pair_is_found_through_the_index_alone_or_the_shortlist_alone
  30	4 failed, 78 passed in 9.91s
  31	rc=1
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t4-green.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
   2	........................................................................ [ 87%]
   3	..........                                                               [100%]
   4	82 passed in 14.61s
   5	rc=0
   6	$ uv run ruff check .dev/eval-workspaces/exp-finding-followups/
   7	All checks passed!
   8	rc=0
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t4-scope.log ===
   1	$ git -c core.quotePath=false diff --cached --name-only
   2	.dev/eval-workspaces/exp-finding-followups/issues.py
   3	.dev/eval-workspaces/exp-finding-followups/test_issues.py
   4	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-190900/TASK-WF-subIssue1864Part-20261225-190900.md
   5	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-190900/artifacts/archive-undo.txt
   6	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-190900/artifacts/codegraph-grounding.md
   7	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-190900/return-contract.yaml
   8	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-190900/source.md
   9	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/TASK-WF-subIssue1864Part-20261225-210849.md
  10	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/artifacts/archive-undo.txt
  11	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/artifacts/old-plan.md
  12	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/artifacts/plan.diff
  13	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/artifacts/prior-findings.md
  14	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/artifacts/revision-log.md
  15	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/return-contract.yaml
  16	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/source.md
  17	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/TASK-WF-subIssue1864Part-20261225-211307.md
  18	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/codegraph.md
  19	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/old-plan.md
  20	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/plan.diff
  21	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/prior-findings.md
  22	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T1/prompt-1-1.md
  23	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T1/q0-head
  24	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T2/prompt-1-1.md
  25	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T2/q0-head
  26	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T3/notes.md
  27	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T3/prompt-1-1.md
  28	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T3/q0-head
  29	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T4/q0-head
  30	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/revision-log.md
  31	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t1-green.log
  32	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t1-red.log
  33	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t2-green.log
  34	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t2-red.log
  35	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t3-green.log
  36	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t3-red.log
  37	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t4-green.log
  38	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t4-red.log
  39	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/progress.md
  40	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/return-contract.yaml
  41	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/source.md
  42	
  43	scope check:
  44	lines outside the two allowed places: 0
  45	under the experiment folder: .dev/eval-workspaces/exp-finding-followups/issues.py
  46	under the experiment folder: .dev/eval-workspaces/exp-finding-followups/test_issues.py
  47	lines that hold /local/: 0
  48	
  49	$ git diff --cached --numstat
  50	124	0	.dev/eval-workspaces/exp-finding-followups/issues.py
  51	219	0	.dev/eval-workspaces/exp-finding-followups/test_issues.py
  52	109	0	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-190900/TASK-WF-subIssue1864Part-20261225-190900.md
  53	1	0	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-190900/artifacts/archive-undo.txt
  54	34	0	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-190900/artifacts/codegraph-grounding.md
  55	8	0	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-190900/return-contract.yaml
  56	1	0	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-190900/source.md
  57	110	0	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/TASK-WF-subIssue1864Part-20261225-210849.md
  58	1	0	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/artifacts/archive-undo.txt
  59	109	0	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/artifacts/old-plan.md
  60	31	0	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/artifacts/plan.diff
  61	168	0	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/artifacts/prior-findings.md
  62	16	0	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/artifacts/revision-log.md
  63	7	0	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/return-contract.yaml
  64	7	0	.dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/source.md
  65	111	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/TASK-WF-subIssue1864Part-20261225-211307.md
  66	9	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/codegraph.md
  67	110	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/old-plan.md
  68	71	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/plan.diff
  69	59	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/prior-findings.md
  70	200	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T1/prompt-1-1.md
  71	1	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T1/q0-head
  72	465	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T2/prompt-1-1.md
  73	1	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T2/q0-head
  74	2	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T3/notes.md
  75	535	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T3/prompt-1-1.md
  76	1	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T3/q0-head
  77	1	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/retries/T4/q0-head
  78	27	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/revision-log.md
  79	7	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t1-green.log
  80	18	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t1-red.log
  81	8	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t2-green.log
  82	43	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t2-red.log
  83	8	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t3-green.log
  84	53	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t3-red.log
  85	8	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t4-green.log
  86	31	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t4-red.log
  87	9	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/progress.md
  88	25	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/return-contract.yaml
  89	14	0	.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/source.md
  90	
  91	size record: issues.py 124 added + 0 removed, test_issues.py 219 added + 0 removed = 343 changed lines of code and tests (the plan aimed at no more than 260); this plan file has 111 lines; running total with part 1 as the plan words it: 1047 + 343 + 111 = 1501; running total by the coordinator decision of 2026-12-25 (count from 1156, which adds the 109 changed lines of the fix commit 1c3b231cd): 1156 + 343 + 111 = 1610. Both totals are under 2000: no blocker. Left for parts 3 to 8: 390 lines by the stricter count.
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t4-evidence.log ===
   1	$ uv run superclaude evidence check --staged
   2	rc=0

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
