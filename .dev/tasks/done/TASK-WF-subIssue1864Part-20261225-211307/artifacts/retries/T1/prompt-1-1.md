45d3ec2835d297a250501d9ee38ddc6903ed6131
Review one task for spec compliance.

Task brief: 
## Task 1: Read the issue list through one `gh` argument list and stop on a cut or failed read

Create `.dev/eval-workspaces/exp-finding-followups/test_issues.py` first, then `.dev/eval-workspaces/exp-finding-followups/issues.py`.

- Constants: `GH_ARGS = ["gh", "issue", "list", "--repo", "IronbellyOrg/IronClaude", "--state", "all", "--limit", "5000", "--json", "number,title,state,body,url"]` and `LIMIT = 5000`.
- `fetch(run=subprocess.run)` calls `run(GH_ARGS, capture_output=True, text=True)` once and returns the issues as `schema.make_row("issue", ...)` rows sorted by issue number, built from the five fields only.
- It raises `RuntimeError` with a message that says why, and returns nothing, when: the return code is not 0; the output is not JSON; the JSON is not a list; an element is not an object or lacks one of the five fields; the list holds `LIMIT` rows or more (the list may be cut short). An empty list is a valid reply only when the return code is 0 and the output is the JSON text `[]`.
- A made-up runner in the tests is a function that returns an object with `returncode`, `stdout` and `stderr`.

Acceptance criteria:
- With a runner that returns three issues in mixed order, `fetch` returns three rows sorted by number, each with exactly the five issue fields, and the runner received `GH_ARGS` unchanged as its first argument.
- A runner with return code 1 makes `fetch` raise `RuntimeError`; so does output that is not JSON, JSON that is an object, and a row without `body`. In none of these cases does `fetch` return an empty list.
- A reply of exactly 5,000 rows makes `fetch` raise `RuntimeError`; a reply of 4,999 rows is returned in full.
- A test reads the source text of every `.py` file in `.dev/eval-workspaces/exp-finding-followups/` whose name does not start with `test_`: the quoted word `"gh"` appears exactly once in `issues.py` and not at all in the others, and `issues.py` holds neither the string `shell=True` nor any of the words `create`, `edit`, `comment`, `close` or `delete` as a whole quoted string (for example `"delete"`).
- The first test run, saved as `./artifacts/t1-red.log`, fails because `issues.py` does not exist; afterwards the test command and the lint command of the Constraints pass.

AC ids (in source order):
T1.AC1: With a runner that returns three issues in mixed order, `fetch` returns three rows sorted by number, each with exactly the five issue fields, and the runner received `GH_ARGS` unchanged as its first argument.
T1.AC2: A runner with return code 1 makes `fetch` raise `RuntimeError`; so does output that is not JSON, JSON that is an object, and a row without `body`. In none of these cases does `fetch` return an empty list.
T1.AC3: A reply of exactly 5,000 rows makes `fetch` raise `RuntimeError`; a reply of 4,999 rows is returned in full.
T1.AC4: A test reads the source text of every `.py` file in `.dev/eval-workspaces/exp-finding-followups/` whose name does not start with `test_`: the quoted word `"gh"` appears exactly once in `issues.py` and not at all in the others, and `issues.py` holds neither the string `shell=True` nor any of the words `create`, `edit`, `comment`, `close` or `delete` as a whole quoted string (for example `"delete"`).
T1.AC5: The first test run, saved as `./artifacts/t1-red.log`, fails because `issues.py` does not exist; afterwards the test command and the lint command of the Constraints pass.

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

Start sha: 45d3ec2835d297a250501d9ee38ddc6903ed6131
Diff against the start snapshot: 
=== new file (not in the base tree): .dev/eval-workspaces/exp-finding-followups/issues.py ===
   1	"""Issue snapshot, shortlist and quote check of the finding follow-ups experiment (issue 1674, part 2).
   2	
   3	The issue list is read once, read-only; everything else works on the saved rows.
   4	"""
   5	
   6	import json
   7	import subprocess
   8	
   9	import schema
  10	
  11	LIMIT = 5000
  12	GH_ARGS = [
  13	    "gh", "issue", "list", "--repo", "IronbellyOrg/IronClaude", "--state", "all",
  14	    "--limit", str(LIMIT), "--json", ",".join(schema.ISSUE_FIELDS),
  15	]
  16	
  17	
  18	def fetch(run=subprocess.run):
  19	    """Read the whole issue list once; a failed or possibly cut read raises and returns nothing."""
  20	    reply = run(GH_ARGS, capture_output=True, text=True)
  21	    if reply.returncode != 0:
  22	        raise RuntimeError(f"issue list read failed (exit {reply.returncode}): {reply.stderr.strip()}")
  23	    try:
  24	        data = json.loads(reply.stdout)
  25	    except ValueError as err:
  26	        raise RuntimeError(f"issue list is not JSON: {err}") from err
  27	    if not isinstance(data, list):
  28	        raise RuntimeError("issue list is not a JSON list")
  29	    if len(data) >= LIMIT:
  30	        raise RuntimeError(f"issue list holds {len(data)} rows: it may be cut short at {LIMIT}")
  31	    try:
  32	        rows = [schema.make_row("issue", **{field: item[field] for field in schema.ISSUE_FIELDS}) for item in data]
  33	    except (KeyError, TypeError) as err:
  34	        raise RuntimeError(f"issue row without the five fields: {err!r}") from err
  35	    return sorted(rows, key=lambda row: row["number"])
=== new file (not in the base tree): .dev/eval-workspaces/exp-finding-followups/test_issues.py ===
   1	"""Tests for the issue snapshot, shortlist and quote check: made-up issues, no network."""
   2	
   3	import json
   4	import pathlib
   5	import types
   6	
   7	import issues
   8	import pytest
   9	
  10	HERE = pathlib.Path(__file__).parent
  11	
  12	
  13	def issue(number, title="a title", body="a body", state="OPEN"):
  14	    return {"number": number, "title": title, "state": state, "body": body,
  15	            "url": f"https://example.invalid/{number}"}
  16	
  17	
  18	def runner(rows=(), returncode=0, stdout=None):
  19	    """A made-up runner: records its calls and replies like a finished process."""
  20	    def run(args, **kwargs):
  21	        run.calls.append((args, kwargs))
  22	        out = json.dumps(list(rows)) if stdout is None else stdout
  23	        return types.SimpleNamespace(returncode=returncode, stdout=out, stderr="made-up failure")
  24	    run.calls = []
  25	    return run
  26	
  27	
  28	def test_fetch_returns_sorted_rows_with_the_five_fields():
  29	    run = runner([dict(issue(n), labels=["x"]) for n in (7, 2, 5)])
  30	    rows = issues.fetch(run)
  31	    assert [row["number"] for row in rows] == [2, 5, 7]
  32	    assert all(list(row) == ["number", "title", "state", "body", "url"] for row in rows)
  33	    assert len(run.calls) == 1
  34	    assert run.calls[0][0] == issues.GH_ARGS == [
  35	        "gh", "issue", "list", "--repo", "IronbellyOrg/IronClaude", "--state", "all",
  36	        "--limit", "5000", "--json", "number,title,state,body,url"]
  37	
  38	
  39	@pytest.mark.parametrize("reply", [
  40	    {"returncode": 1},
  41	    {"returncode": 1, "stdout": "[]"},
  42	    {"stdout": "not json"},
  43	    {"stdout": "{}"},
  44	    {"stdout": "[1]"},
  45	    {"rows": [{key: value for key, value in issue(1).items() if key != "body"}]},
  46	])
  47	def test_fetch_raises_on_a_failed_or_malformed_read(reply):
  48	    with pytest.raises(RuntimeError):
  49	        issues.fetch(runner(**reply))
  50	
  51	
  52	def test_fetch_accepts_an_empty_list_and_refuses_a_full_page():
  53	    assert issues.fetch(runner(stdout="[]")) == []
  54	    assert len(issues.fetch(runner([issue(n) for n in range(1, 5000)]))) == 4999
  55	    with pytest.raises(RuntimeError):
  56	        issues.fetch(runner([issue(n) for n in range(1, 5001)]))
  57	
  58	
  59	def test_the_code_holds_one_read_only_gh_argument_list():
  60	    for path in HERE.glob("*.py"):
  61	        if path.name.startswith("test_"):
  62	            continue
  63	        source = path.read_text(encoding="utf-8")
  64	        assert source.count('"gh"') + source.count("'gh'") == (path.name == "issues.py"), path.name
  65	    source = (HERE / "issues.py").read_text(encoding="utf-8")
  66	    assert "shell=True" not in source
  67	    for word in ("create", "edit", "comment", "close", "delete"):
  68	        assert f'"{word}"' not in source and f"'{word}'" not in source
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t1-red.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q   (before issues.py exists)
   2	
   3	==================================== ERRORS ====================================
   4	__ ERROR collecting .dev/eval-workspaces/exp-finding-followups/test_issues.py __
   5	ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/eval-workspaces/exp-finding-followups/test_issues.py'.
   6	Hint: make sure your test modules/packages have valid Python names.
   7	Traceback:
   8	/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
   9	    return _bootstrap._gcd_import(name[level:], package, level)
  10	           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  11	.dev/eval-workspaces/exp-finding-followups/test_issues.py:7: in <module>
  12	    import issues
  13	E   ModuleNotFoundError: No module named 'issues'
  14	=========================== short test summary info ============================
  15	ERROR .dev/eval-workspaces/exp-finding-followups/test_issues.py
  16	!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
  17	1 error in 0.13s
  18	rc=2
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-211307/artifacts/t1-green.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
   2	....................................................................     [100%]
   3	68 passed in 7.71s
   4	rc=0
   5	$ uv run ruff check .dev/eval-workspaces/exp-finding-followups/
   6	All checks passed!
   7	rc=0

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
