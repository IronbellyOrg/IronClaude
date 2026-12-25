e5e2973c91b707e92957d5c556b57c117864b6d2
Review one task for spec compliance.

Task brief: 
## Task 2: Parse the lines of one notes file into findings, skipped lines and unparsed lines

Depends on: Task 1

Create `.dev/eval-workspaces/exp-finding-followups/test_notes.py` first, then `.dev/eval-workspaces/exp-finding-followups/notes.py`. This task adds only the pure text functions of `notes.py`; they take the text of one notes file and call no git.

`parse_notes(text, package, task, notes_path)` returns three lists: findings, skipped lines and unparsed lines. The text is split on the newline character; a line is non-empty when it holds at least one character that is not white space.

- Line 1 of a notes file is the start commit; it is never a finding and is not counted in any list. An empty text and a text of one line give three empty lists.
- A later non-empty line is a finding when, after an optional tag of the form `A<k> r<k>-<j>` (two words, for example `A1 r1-1`) and an optional finding id, the next word is `medium`, `minor`, `note` or `low`, with or without a trailing colon and compared without regard to letter case. A finding id is exactly one word that holds at least one digit, with or without a trailing colon (for example `F1.1`, `N1`, `F12:`). A bracket directly after the grade, as in `medium (follow-up):`, is allowed and belongs to the text.
- A word without a digit is never a finding id. The real lines that read `advisory note ...`, `impl-note note ...` or `caveat note ...` after the tag are therefore unparsed, because the word after the tag is neither a finding id nor a grade.
- A line that starts with `superseded ` is skipped and counted as `superseded`. A dispute line is skipped and counted as `dispute`: its first word has the form `A<n>` and its second word is `dispute`, as in `A2 dispute (advice-2-a.md): F1.2 minor the reviewer misread the criterion` (the form the implement protocol documents in `~/.claude/skills/sc-implement-protocol/refs/qa.md`; no notes file at the pool commit holds one). The dispute check runs before the finding check.
- Every other non-empty line after line 1 is unparsed and is returned with the notes path and its line number.
- A finding is a `schema.make_row("finding", ...)` row. `id` is `<package>/<task>:<line number>`. `grade` is the lower-case grade word. `text` is the rest of the line after the grade word.
- `path_raw` and `lines` come from the first word of `text` that, after leading `(` and backtick characters and trailing `,`, `.`, `;`, `:`, `)` and backtick characters are stripped, has the form `<path>:<number>`, optionally followed by `-<number>` and by any number of further `,<number>` or `,<number>-<number>` groups. The path must contain a `/` or a `.`. `path_raw` is the path; `lines` is the first number or the first range. For `scripts/release_prep.py:64,306` that is `scripts/release_prep.py` and `64`. Both are the empty string when there is no such word. `path`, `path_rule`, `landing_commit` and `owner` stay empty in this task.

Real line forms to use in the tests (from notes files at the pool commit):
`A1 r1-1 F1.1 note src/superclaude/cli/asks/decision_commands.py:892 ac=scope n,n,n,n unlike answer, decided does not require ...` and `A1 r1-1 F1.4 minor src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:1311 ac=scope n,n,n,n open design point ...`.

Acceptance criteria:
- The documented form above, `F1.1 note: some text`, `F1.1 medium (follow-up): some text` and `N1 note some text` each give one finding with the right grade, and `low` is accepted as a grade.
- `A1 r1-1 advisory note some text` is in the unparsed list and gives no finding.
- A line starting with `superseded ` is in the skipped list with the reason `superseded` and gives no finding.
- The line `A2 dispute (advice-2-a.md): F1.2 minor some reason` is in the skipped list with the reason `dispute` and gives no finding.
- The line `UNVERIFIED (as decided by the owner)` is in the unparsed list with its file and line number.
- An empty text and a text of one line each give three empty lists and no error.
- For a mixed file of at least eight lines that holds every line kind above and two empty lines, the number of findings plus skipped lines plus unparsed lines equals the number of non-empty lines after line 1, counted in the test itself from the raw text.
- `path_raw` is `src/superclaude/cli/asks/decision_commands.py` and `lines` is `892` for the first real form; a finding whose text holds `scripts/release_prep.py:64,306` gives `scripts/release_prep.py` and `64`; `(src/a.py:10-12).` gives `src/a.py` and `10-12`; a finding with no path gives two empty strings; `./artifacts/t21-gate-run1.log:301` keeps its leading `./` in `path_raw`.
- The finding id of a line 3 in task `T16` of package `TASK-WF-x-20261214-150147` is `TASK-WF-x-20261214-150147/T16:3`.
- The first test run, saved as `./artifacts/t2-red.log`, fails because `notes.py` does not exist; afterwards the test command and the lint command of the Constraints pass.

AC ids (in source order):
T2.AC1: The documented form above, `F1.1 note: some text`, `F1.1 medium (follow-up): some text` and `N1 note some text` each give one finding with the right grade, and `low` is accepted as a grade.
T2.AC2: `A1 r1-1 advisory note some text` is in the unparsed list and gives no finding.
T2.AC3: A line starting with `superseded ` is in the skipped list with the reason `superseded` and gives no finding.
T2.AC4: The line `A2 dispute (advice-2-a.md): F1.2 minor some reason` is in the skipped list with the reason `dispute` and gives no finding.
T2.AC5: The line `UNVERIFIED (as decided by the owner)` is in the unparsed list with its file and line number.
T2.AC6: An empty text and a text of one line each give three empty lists and no error.
T2.AC7: For a mixed file of at least eight lines that holds every line kind above and two empty lines, the number of findings plus skipped lines plus unparsed lines equals the number of non-empty lines after line 1, counted in the test itself from the raw text.
T2.AC8: `path_raw` is `src/superclaude/cli/asks/decision_commands.py` and `lines` is `892` for the first real form; a finding whose text holds `scripts/release_prep.py:64,306` gives `scripts/release_prep.py` and `64`; `(src/a.py:10-12).` gives `src/a.py` and `10-12`; a finding with no path gives two empty strings; `./artifacts/t21-gate-run1.log:301` keeps its leading `./` in `path_raw`.
T2.AC9: The finding id of a line 3 in task `T16` of package `TASK-WF-x-20261214-150147` is `TASK-WF-x-20261214-150147/T16:3`.
T2.AC10: The first test run, saved as `./artifacts/t2-red.log`, fails because `notes.py` does not exist; afterwards the test command and the lint command of the Constraints pass.

Global constraints: 
## Constraints

- Build only what `.dev/issues/1674/sub-issues/01-notes-reader-and-draw.md` (GitHub issue 1863) lists. That file is not part of the change. Nothing of parts 2 to 8: no issue lookup, no answering packets, no drafts, no collector, no reader packets, no scorer, no freeze, no `run.py`.
- All new code is in `.dev/eval-workspaces/exp-finding-followups/`. No file under `src/`, `tests/`, `.claude/` or any installed command, skill, agent or hook changes.
- The change holds files in three places only: `.dev/eval-workspaces/exp-finding-followups/`, `.dev/brainstorms/20261225-140602-finding-followups-experiment/` and `.dev/tasks/`. `.dev/issues/` is not one of them. Folders that are untracked today (`.dev/decisions/`, `.dev/reflect/`, `.dev/issues/`) are left alone: never staged, never deleted, never moved.
- Python standard library only. Git is called through `subprocess.run` with an argument list, never through a shell string. Every git call that prints paths passes `-c core.quotePath=false`. No network, no GitHub call, no model call.
- The pool commit is the constant `74166bceb2780e625b227a91e27f94e844af838e`. The notes files are read from the git tree of that commit (`git ls-tree`, `git show`), never from the working folder.
- Tests are written before the code they test and build a small made-up git repository in a pytest temporary directory; they never depend on this repository's history.
- The test command is `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and the lint command is `uv run ruff check .dev/eval-workspaces/exp-finding-followups/`. `make test` and `make lint` do not cover this folder (`pyproject.toml` sets `testpaths = ["tests"]` and excludes `.dev/` from the linter unless the folder is named).
- The specification files `.dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md` and `.dev/brainstorms/20261225-140602-finding-followups-experiment/design-spec.md` are part of the same change as written; no task edits them. No other file of that folder is part of the change: they stay untracked and untouched. This narrows the staging command of source line 10 to what acceptance check 6 of the sub-issue (GitHub issue 1863) names. (M1)
- No generated file in the change exceeds 1,000 lines or 200,000 bytes. Code, tests, prompts and plan of the whole experiment (all 8 parts) together stay under 2,000 changed lines (merged requirements NFR-1); Task 4 records this part's share.
- `.dev/tasks/` is always staged. No task of this plan commits or pushes. The commit, and `uv run superclaude evidence check --range origin/integration...HEAD` before the push, belong to the submit step that follows this plan; that step stages the same paths again and repeats the scope check of Task 4 before it commits.

Start sha: e5e2973c91b707e92957d5c556b57c117864b6d2
Diff against the start snapshot: 
=== new file (not in the base tree): .dev/eval-workspaces/exp-finding-followups/test_notes.py ===
   1	"""Tests for the notes reader of the finding follow-ups experiment."""
   2	
   3	import notes
   4	import schema
   5	
   6	PKG = "TASK-WF-x-20261214-150147"
   7	NPATH = f".dev/tasks/done/{PKG}/artifacts/retries/T16/notes.md"
   8	START = "0123456789abcdef0123456789abcdef01234567"
   9	
  10	REAL_NOTE = (
  11	    "A1 r1-1 F1.1 note src/superclaude/cli/asks/decision_commands.py:892 "
  12	    "ac=scope n,n,n,n unlike answer, decided does not require ..."
  13	)
  14	REAL_MINOR = (
  15	    "A1 r1-1 F1.4 minor src/superclaude/skills/sc-iteration-clickup-protocol/"
  16	    "scripts/iterclick.py:1311 ac=scope n,n,n,n open design point ..."
  17	)
  18	
  19	
  20	def parse(*lines):
  21	    """Parse a notes text made of the start-commit line plus the given lines."""
  22	    return notes.parse_notes("\n".join((START,) + lines) + "\n", PKG, "T16", NPATH)
  23	
  24	
  25	def one(line):
  26	    findings, skipped, unparsed = parse(line)
  27	    assert (len(findings), skipped, unparsed) == (1, [], [])
  28	    return findings[0]
  29	
  30	
  31	# --- Task 2: the lines of one notes file ---------------------------------
  32	
  33	
  34	def test_documented_form_is_a_finding():
  35	    row = one(REAL_NOTE)
  36	    assert tuple(row) == schema.FINDING_FIELDS
  37	    assert row["grade"] == "note"
  38	    assert row["package"] == PKG
  39	    assert row["task"] == "T16"
  40	    assert row["line"] == 2
  41	    assert row["text"].startswith("src/superclaude/cli/asks/decision_commands.py:892 ac=scope")
  42	    assert row["path_raw"] == "src/superclaude/cli/asks/decision_commands.py"
  43	    assert row["lines"] == "892"
  44	    assert (row["path"], row["path_rule"], row["landing_commit"], row["owner"]) == ("", "", "", "")
  45	    assert one(REAL_MINOR)["grade"] == "minor"
  46	
  47	
  48	def test_other_finding_forms():
  49	    row = one("F1.1 note: some text")
  50	    assert (row["grade"], row["text"]) == ("note", "some text")
  51	    row = one("F1.1 medium (follow-up): some text")
  52	    assert (row["grade"], row["text"]) == ("medium", "(follow-up): some text")
  53	    row = one("N1 note some text")
  54	    assert (row["grade"], row["text"]) == ("note", "some text")
  55	    assert one("A1 r1-1 F12: low some text")["grade"] == "low"
  56	    assert one("F1.1 Medium (follow-up candidate, x): some text")["grade"] == "medium"
  57	    assert one("Note: the plan cites a moved line")["grade"] == "note"
  58	
  59	
  60	def test_word_without_digit_is_not_a_finding_id():
  61	    for word in ("advisory", "impl-note", "caveat"):
  62	        findings, skipped, unparsed = parse(f"A1 r1-1 {word} note some text")
  63	        assert (findings, skipped, unparsed) == ([], [], [(NPATH, 2)])
  64	
  65	
  66	def test_superseded_line_is_skipped():
  67	    findings, skipped, unparsed = parse("superseded A1 r1-1 F1.1 note some text")
  68	    assert (findings, skipped, unparsed) == ([], [(NPATH, 2, "superseded")], [])
  69	
  70	
  71	def test_dispute_line_is_skipped():
  72	    findings, skipped, unparsed = parse("A2 dispute (advice-2-a.md): F1.2 minor some reason")
  73	    assert (findings, skipped, unparsed) == ([], [(NPATH, 2, "dispute")], [])
  74	
  75	
  76	def test_other_line_is_unparsed_with_file_and_line():
  77	    findings, skipped, unparsed = parse(REAL_NOTE, "UNVERIFIED (as decided by the owner)")
  78	    assert len(findings) == 1
  79	    assert skipped == []
  80	    assert unparsed == [(NPATH, 3)]
  81	
  82	
  83	def test_empty_and_one_line_texts():
  84	    for text in ("", START, START + "\n"):
  85	        assert notes.parse_notes(text, PKG, "T16", NPATH) == ([], [], [])
  86	
  87	
  88	def test_counts_add_up_for_a_mixed_file():
  89	    lines = [
  90	        START,
  91	        REAL_NOTE,
  92	        "",
  93	        "F1.1 note: some text",
  94	        "superseded A1 r1-1 F1.1 note some text",
  95	        "A2 dispute (advice-2-a.md): F1.2 minor some reason",
  96	        "",
  97	        "   \t",
  98	        "A1 r1-1 advisory note some text",
  99	        "UNVERIFIED (as decided by the owner)",
 100	        "N1 low some text",
 101	    ]
 102	    text = "\n".join(lines) + "\n"
 103	    expected = sum(1 for line in text.split("\n")[1:] if line.strip())
 104	    findings, skipped, unparsed = notes.parse_notes(text, PKG, "T16", NPATH)
 105	    assert expected == 7
 106	    assert len(findings) + len(skipped) + len(unparsed) == expected
 107	    assert [row["line"] for row in findings] == [2, 4, 11]
 108	    assert skipped == [(NPATH, 5, "superseded"), (NPATH, 6, "dispute")]
 109	    assert unparsed == [(NPATH, 9), (NPATH, 10)]
 110	
 111	
 112	def test_cited_path_and_lines():
 113	    def cite(text):
 114	        row = one(f"F1.1 note {text}")
 115	        return row["path_raw"], row["lines"]
 116	
 117	    assert cite("see scripts/release_prep.py:64,306 for both") == ("scripts/release_prep.py", "64")
 118	    assert cite("(src/a.py:10-12).") == ("src/a.py", "10-12")
 119	    assert cite("`src/a.py:7`, then more") == ("src/a.py", "7")
 120	    assert cite("src/a.py:3-5,9-11: two ranges") == ("src/a.py", "3-5")
 121	    assert cite("no path in this text at all") == ("", "")
 122	    assert cite("the ratio 3:4 is not a path") == ("", "")
 123	    assert cite("./artifacts/t21-gate-run1.log:301 shows it") == ("./artifacts/t21-gate-run1.log", "301")
 124	    assert cite("first a/b.py:1 and then c/d.py:2") == ("a/b.py", "1")
 125	
 126	
 127	def test_finding_id():
 128	    findings, _, _ = parse("A1 r1-1 F1.1 note one", "A1 r1-1 F1.2 note two")
 129	    assert findings[1]["id"] == "TASK-WF-x-20261214-150147/T16:3"
=== new file (not in the base tree): .dev/eval-workspaces/exp-finding-followups/notes.py ===
   1	"""Notes reader of the finding follow-ups experiment (issue 1674, part 1 of 8).
   2	
   3	Reads the review notes files of finished task packages and turns their lines
   4	into finding rows (schema.make_row).
   5	"""
   6	
   7	import re
   8	
   9	import schema
  10	
  11	GRADES = ("medium", "minor", "note", "low")
  12	_TAG_A = re.compile(r"A\d+")
  13	_TAG_R = re.compile(r"r\d+-\d+")
  14	_CITE = re.compile(r"(?P<path>[^\s:]+):(?P<first>\d+(?:-\d+)?)(?:,\d+(?:-\d+)?)*")
  15	
  16	
  17	def _grade(word):
  18	    """Return the lower-case grade if the word is a grade (a trailing colon is allowed)."""
  19	    bare = word[:-1] if word.endswith(":") else word
  20	    return bare.lower() if bare.lower() in GRADES else ""
  21	
  22	
  23	def _cite(text):
  24	    """Return (path, first line or range) of the first word of the form path:number."""
  25	    for word in text.split():
  26	        match = _CITE.fullmatch(word.lstrip("(`").rstrip(",.;:)`"))
  27	        if match and ("/" in match["path"] or "." in match["path"]):
  28	            return match["path"], match["first"]
  29	    return "", ""
  30	
  31	
  32	def parse_notes(text, package, task, notes_path):
  33	    """Split the text of one notes file into findings, skipped lines and unparsed lines.
  34	
  35	    Line 1 (the start commit) is never counted. Skipped lines are
  36	    (notes path, line number, reason); unparsed lines are (notes path, line number).
  37	    """
  38	    findings, skipped, unparsed = [], [], []
  39	    for number, line in enumerate(text.split("\n"), 1):
  40	        words = line.split()
  41	        if number == 1 or not words:
  42	            continue
  43	        if line.startswith("superseded "):
  44	            skipped.append((notes_path, number, "superseded"))
  45	            continue
  46	        if len(words) > 1 and _TAG_A.fullmatch(words[0]) and words[1] == "dispute":
  47	            skipped.append((notes_path, number, "dispute"))
  48	            continue
  49	        at = 0
  50	        if len(words) > 1 and _TAG_A.fullmatch(words[0]) and _TAG_R.fullmatch(words[1]):
  51	            at = 2
  52	        # A finding id is one word with a digit; a word without one is never an id.
  53	        if at < len(words) and not _grade(words[at]) and any(c.isdigit() for c in words[at]):
  54	            at += 1
  55	        grade = _grade(words[at]) if at < len(words) else ""
  56	        if not grade:
  57	            unparsed.append((notes_path, number))
  58	            continue
  59	        rest = line.split(None, at + 1)
  60	        body = rest[at + 1].strip() if len(rest) > at + 1 else ""
  61	        path_raw, lines = _cite(body)
  62	        findings.append(schema.make_row(
  63	            "finding", id=f"{package}/{task}:{number}", package=package, task=task,
  64	            line=number, grade=grade, text=body, path_raw=path_raw, lines=lines,
  65	        ))
  66	    return findings, skipped, unparsed
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t2-red.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q   (before notes.py exists)
   2	
   3	==================================== ERRORS ====================================
   4	__ ERROR collecting .dev/eval-workspaces/exp-finding-followups/test_notes.py ___
   5	ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/eval-workspaces/exp-finding-followups/test_notes.py'.
   6	Hint: make sure your test modules/packages have valid Python names.
   7	Traceback:
   8	/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
   9	    return _bootstrap._gcd_import(name[level:], package, level)
  10	           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  11	.dev/eval-workspaces/exp-finding-followups/test_notes.py:3: in <module>
  12	    import notes
  13	E   ModuleNotFoundError: No module named 'notes'
  14	=========================== short test summary info ============================
  15	ERROR .dev/eval-workspaces/exp-finding-followups/test_notes.py
  16	!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
  17	1 error in 0.18s
  18	rc=2
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t2-green.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
   2	..........................                                               [100%]
   3	26 passed in 0.06s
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
