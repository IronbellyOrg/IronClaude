602e2e30df1837fb4754aa2f1a4e30862ea3e351
Review one task for spec compliance.

Task brief: 
## Task 3: Read the notes files at a commit, find landing commits and resolve cited paths

Depends on: Task 2

Extend `.dev/eval-workspaces/exp-finding-followups/test_notes.py` first, then `.dev/eval-workspaces/exp-finding-followups/notes.py`. Every function takes the repository folder and the commit as arguments, so the tests can point them at a made-up repository built in a temporary directory with `git init`, `git commit` and merge commits (git called with argument lists and fixed author and committer dates through the environment of that call).

- `list_notes(repo, commit)`: the paths at that commit that match `.dev/tasks/done/<package>/artifacts/retries/<task>/notes.md`, sorted, from `git -c core.quotePath=false ls-tree -r --name-only`. The package and the task are taken from the path.
- `read_notes(repo, commit, path)`: the file text from `git show <commit>:<path>`.
- `landing_commit(repo, commit, path)`: the first-parent commit that added the file: the oldest commit of `git log --first-parent --diff-filter=A --format=%H <commit> -- <path>`. When a file was added inside a merged branch, the merge commit on the first-parent line is the answer. No such commit: the function returns the empty string and the caller drops the package from the pool and lists it.
- `commit_time(repo, commit)`: the committer time in whole seconds (`git show -s --format=%ct`).
- `landing_files(repo, landing)`: the files the landing commit changed on the first-parent line. When the commit has a parent: `git -c core.quotePath=false diff-tree --no-commit-id --name-only -r <landing>^1 <landing>` (two commits are named, so a merge commit is compared with its first parent only). When the commit has no parent (`git rev-list --parents -n 1 <landing>` prints one id): every file of that commit, from `git -c core.quotePath=false ls-tree -r --name-only <landing>`.
- `resolve_path(repo, commit, package, path_raw, landing)`: returns the resolved path and the name of the rule that matched. The rules, in order: (1) `package-relative`: `./x` is rewritten to `.dev/tasks/done/<package>/x`; (2) `todo-to-done`: a path starting with `.dev/tasks/to-do/` has that start replaced by `.dev/tasks/done/`; (3) `exact`: the path (after any rewrite) exists at the commit; (4) `unique-ending`: exactly one file at the commit ends with `/` plus the path; (5) `landing-touched`: several files end with it and exactly one of them is in `landing_files(repo, landing)`; (6) `unresolved`: the resolved path is the empty string. When a rewrite of rule 1 or 2 applied and the rewritten path exists, the rule name recorded is that of the rewrite; when the rewritten path does not exist, rules 4 to 6 are tried with the rewritten path. An empty `path_raw`, an absolute path and a path holding `..` give the empty path and the rule name `unresolved`.
- `load_findings(repo, commit)`: runs the parser of Task 2 on every notes file and fills `path`, `path_rule` and `landing_commit` of each finding. `path_rule` is always one of the six rule names; a finding with an empty `path_raw` has `path_rule` `unresolved`. `owner` stays empty; part 4 fills it.

Acceptance criteria:
- In the made-up repository, `list_notes` returns exactly the notes files and no other file of the same folders, and it reads the tree of the commit: a notes file added to the working folder but not committed is not returned.
- `landing_commit` returns the merge commit for a notes file that was added on a side branch and merged, and the adding commit for a file committed directly on the main line; a later commit that only edits the file does not change the answer.
- `landing_files` on a merge commit: the made-up repository has a side branch that adds a notes file and `x/util.py`; the main line then moves on with a commit that adds `y/util.py`; then the side branch is merged. `landing_files` of that merge commit holds `x/util.py` and does not hold `y/util.py`.
- Rule 5 on that same merge commit: `resolve_path` for `util.py` returns `x/util.py` with the rule name `landing-touched`.
- `landing_files` of the first commit of the made-up repository (a commit with no parent that adds a notes file) returns every file of that commit and raises no error, and `landing_commit` returns that commit for its notes file.
- One test per rule shows each of the six rule names with the expected resolved path; an empty path, an absolute path and a path with `..` each give the empty path and `unresolved`.
- `load_findings` returns findings whose `landing_commit` is a 40-character commit id and whose `path_rule` is one of the six names, never empty.
- No call in `notes.py` passes `shell=True`, and every git call is an argument list (a test reads the source text and asserts the string `shell=True` is absent).
- The new tests were run once before the code and failed (saved as `./artifacts/t3-red.log`); afterwards the test command and the lint command of the Constraints pass.

AC ids (in source order):
T3.AC1: In the made-up repository, `list_notes` returns exactly the notes files and no other file of the same folders, and it reads the tree of the commit: a notes file added to the working folder but not committed is not returned.
T3.AC2: `landing_commit` returns the merge commit for a notes file that was added on a side branch and merged, and the adding commit for a file committed directly on the main line; a later commit that only edits the file does not change the answer.
T3.AC3: `landing_files` on a merge commit: the made-up repository has a side branch that adds a notes file and `x/util.py`; the main line then moves on with a commit that adds `y/util.py`; then the side branch is merged. `landing_files` of that merge commit holds `x/util.py` and does not hold `y/util.py`.
T3.AC4: Rule 5 on that same merge commit: `resolve_path` for `util.py` returns `x/util.py` with the rule name `landing-touched`.
T3.AC5: `landing_files` of the first commit of the made-up repository (a commit with no parent that adds a notes file) returns every file of that commit and raises no error, and `landing_commit` returns that commit for its notes file.
T3.AC6: One test per rule shows each of the six rule names with the expected resolved path; an empty path, an absolute path and a path with `..` each give the empty path and `unresolved`.
T3.AC7: `load_findings` returns findings whose `landing_commit` is a 40-character commit id and whose `path_rule` is one of the six names, never empty.
T3.AC8: No call in `notes.py` passes `shell=True`, and every git call is an argument list (a test reads the source text and asserts the string `shell=True` is absent).
T3.AC9: The new tests were run once before the code and failed (saved as `./artifacts/t3-red.log`); afterwards the test command and the lint command of the Constraints pass.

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

Start sha: 602e2e30df1837fb4754aa2f1a4e30862ea3e351
Diff against the start snapshot: 
--- a/.dev/eval-workspaces/exp-finding-followups/test_notes.py
+++ b/.dev/eval-workspaces/exp-finding-followups/test_notes.py
@@ -1,6 +1,11 @@
 """Tests for the notes reader of the finding follow-ups experiment."""
 
+import os
+import pathlib
+import subprocess
+
 import notes
+import pytest
 import schema
 
 PKG = "TASK-WF-x-20261214-150147"
@@ -127,3 +132,151 @@
 def test_finding_id():
     findings, _, _ = parse("A1 r1-1 F1.1 note one", "A1 r1-1 F1.2 note two")
     assert findings[1]["id"] == "TASK-WF-x-20261214-150147/T16:3"
+
+
+# --- Task 3: git facts, on a made-up repository ---------------------------
+
+DAY = 86400
+T0 = 1_700_000_000
+RULES = {"package-relative", "todo-to-done", "exact", "unique-ending", "landing-touched", "unresolved"}
+
+
+def git(repo, *args, when=T0):
+    """Run git in the made-up repository with fixed names and dates."""
+    env = dict(
+        os.environ,
+        GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid",
+        GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.invalid",
+        GIT_AUTHOR_DATE=f"{when} +0000", GIT_COMMITTER_DATE=f"{when} +0000",
+        GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull,
+    )
+    done = subprocess.run(
+        ["git", "-C", str(repo), *args], check=True, capture_output=True, text=True, env=env
+    )
+    return done.stdout.strip()
+
+
+def save(repo, files, when=T0):
+    """Write the files and record them as one commit; return its id."""
+    for path, text in files.items():
+        full = repo / path
+        full.parent.mkdir(parents=True, exist_ok=True)
+        full.write_text(text, encoding="utf-8")
+    git(repo, "add", "-A")
+    git(repo, "commit", "-q", "-m", "c", when=when)
+    return git(repo, "rev-parse", "HEAD")
+
+
+def npath(package, task="T1"):
+    return f".dev/tasks/done/{package}/artifacts/retries/{task}/notes.md"
+
+
+def ntext(*lines):
+    return "\n".join((START,) + lines) + "\n"
+
+
+@pytest.fixture
+def repo(tmp_path):
+    git(tmp_path, "init", "-q", "-b", "main")
+    return tmp_path
+
+
+ROOT_FILES = {
+    npath("pA"): ntext("A1 r1-1 F1.1 note src/exact.py:3 ac=scope n,n,n,n one", "F1.2 minor no path here"),
+    ".dev/tasks/done/pA/artifacts/retries/T1/review-1.md": "not a notes file\n",
+    ".dev/tasks/done/pA/artifacts/other/notes.md": "not in a retries folder\n",
+    ".dev/tasks/done/pA/artifacts/t1.log": "log\n",
+    ".dev/tasks/done/pA/moved.md": "moved\n",
+    "src/exact.py": "x = 1\n",
+    "lib/only/unique.py": "x = 1\n",
+    "m/dup.py": "x = 1\n",
+    "n/dup.py": "x = 1\n",
+}
+
+
+@pytest.fixture
+def merged(repo):
+    """Root commit, a side branch merged after the main line moved on, then an edit."""
+    ids = {"root": save(repo, ROOT_FILES)}
+    git(repo, "checkout", "-q", "-b", "side")
+    ids["side"] = save(repo, {npath("pB", "T2"): ntext("F1.1 note util.py:1 a helper"), "x/util.py": "x = 1\n"})
+    git(repo, "checkout", "-q", "main")
+    ids["direct"] = save(repo, {npath("pC"): ntext("N1 low ./artifacts/t1.log:1 gone"), "y/util.py": "y = 1\n"})
+    git(repo, "merge", "-q", "--no-ff", "-m", "m", "side")
+    ids["merge"] = git(repo, "rev-parse", "HEAD")
+    ids["head"] = save(repo, {npath("pB", "T2"): ntext("F1.1 note util.py:1 a helper", "F1.2 note later")})
+    return repo, ids
+
+
+def test_list_notes_reads_the_tree_of_the_commit(merged):
+    repo, ids = merged
+    (repo / npath("pD")).parent.mkdir(parents=True)
+    (repo / npath("pD")).write_text(ntext("F1.1 note not recorded"), encoding="utf-8")
+    assert notes.list_notes(repo, ids["head"]) == [npath("pA"), npath("pB", "T2"), npath("pC")]
+    assert notes.list_notes(repo, ids["root"]) == [npath("pA")]
+    assert notes.package_and_task(npath("pB", "T2")) == ("pB", "T2")
+    assert notes.read_notes(repo, ids["merge"], npath("pB", "T2")) == ntext("F1.1 note util.py:1 a helper")
+
+
+def test_landing_commit(merged):
+    repo, ids = merged
+    assert notes.landing_commit(repo, ids["head"], npath("pB", "T2")) == ids["merge"]
+    assert notes.landing_commit(repo, ids["head"], npath("pC")) == ids["direct"]
+    assert notes.landing_commit(repo, ids["head"], npath("pA")) == ids["root"]
+    assert notes.landing_commit(repo, ids["head"], npath("pZ")) == ""
+    assert notes.commit_time(repo, ids["head"]) == T0
+
+
+def test_landing_files_of_a_merge_and_of_the_first_commit(merged):
+    repo, ids = merged
+    files = notes.landing_files(repo, ids["merge"])
+    assert "x/util.py" in files
+    assert npath("pB", "T2") in files
+    assert "y/util.py" not in files
+    assert sorted(notes.landing_files(repo, ids["root"])) == sorted(ROOT_FILES)
+
+
+@pytest.mark.parametrize(
+    ("path_raw", "landing", "expected"),
+    [
+        ("./artifacts/t1.log", "root", (".dev/tasks/done/pA/artifacts/t1.log", "package-relative")),
+        (".dev/tasks/to-do/pA/moved.md", "root", (".dev/tasks/done/pA/moved.md", "todo-to-done")),
+        ("src/exact.py", "root", ("src/exact.py", "exact")),
+        ("only/unique.py", "root", ("lib/only/unique.py", "unique-ending")),
+        ("util.py", "merge", ("x/util.py", "landing-touched")),
+        ("dup.py", "root", ("", "unresolved")),
+        ("util.py", "root", ("", "unresolved")),
+        ("missing/nothing.py", "root", ("", "unresolved")),
+        ("./artifacts/none.log", "root", ("", "unresolved")),
+        ("./only/unique.py", "root", ("", "unresolved")),
+        ("", "root", ("", "unresolved")),
+        ("/src/exact.py", "root", ("", "unresolved")),
+        ("src/../src/exact.py", "root", ("", "unresolved")),
+    ],
+)
+def test_resolve_path_rules(merged, path_raw, landing, expected):
+    repo, ids = merged
+    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
+
+
+def test_load_findings_fills_path_rule_and_landing(merged):
+    repo, ids = merged
+    rows = notes.load_findings(repo, ids["head"])
+    assert [row["id"] for row in rows] == ["pA/T1:2", "pA/T1:3", "pB/T2:2", "pB/T2:3", "pC/T1:2"]
+    assert all(len(row["landing_commit"]) == 40 for row in rows)
+    assert all(row["path_rule"] in RULES for row in rows)
+    assert all(row["owner"] == "" for row in rows)
+    by_id = {row["id"]: row for row in rows}
+    assert (by_id["pA/T1:2"]["path"], by_id["pA/T1:2"]["path_rule"]) == ("src/exact.py", "exact")
+    assert (by_id["pA/T1:3"]["path"], by_id["pA/T1:3"]["path_rule"]) == ("", "unresolved")
+    assert (by_id["pB/T2:2"]["path"], by_id["pB/T2:2"]["path_rule"]) == ("x/util.py", "landing-touched")
+    assert by_id["pB/T2:2"]["landing_commit"] == ids["merge"]
+    assert (by_id["pC/T1:2"]["path"], by_id["pC/T1:2"]["path_rule"]) == ("", "unresolved")
+
+
+def test_git_is_never_called_through_a_shell():
+    source = pathlib.Path(notes.__file__).read_text(encoding="utf-8")
+    assert "shell=True" not in source
+    assert "os.system" not in source
+    assert source.count("subprocess.run(") == 1
+    assert 'subprocess.run(\n        ["git",' in source
=== full current contents with line numbers: .dev/eval-workspaces/exp-finding-followups/test_notes.py ===
   1	"""Tests for the notes reader of the finding follow-ups experiment."""
   2	
   3	import os
   4	import pathlib
   5	import subprocess
   6	
   7	import notes
   8	import pytest
   9	import schema
  10	
  11	PKG = "TASK-WF-x-20261214-150147"
  12	NPATH = f".dev/tasks/done/{PKG}/artifacts/retries/T16/notes.md"
  13	START = "0123456789abcdef0123456789abcdef01234567"
  14	
  15	REAL_NOTE = (
  16	    "A1 r1-1 F1.1 note src/superclaude/cli/asks/decision_commands.py:892 "
  17	    "ac=scope n,n,n,n unlike answer, decided does not require ..."
  18	)
  19	REAL_MINOR = (
  20	    "A1 r1-1 F1.4 minor src/superclaude/skills/sc-iteration-clickup-protocol/"
  21	    "scripts/iterclick.py:1311 ac=scope n,n,n,n open design point ..."
  22	)
  23	
  24	
  25	def parse(*lines):
  26	    """Parse a notes text made of the start-commit line plus the given lines."""
  27	    return notes.parse_notes("\n".join((START,) + lines) + "\n", PKG, "T16", NPATH)
  28	
  29	
  30	def one(line):
  31	    findings, skipped, unparsed = parse(line)
  32	    assert (len(findings), skipped, unparsed) == (1, [], [])
  33	    return findings[0]
  34	
  35	
  36	# --- Task 2: the lines of one notes file ---------------------------------
  37	
  38	
  39	def test_documented_form_is_a_finding():
  40	    row = one(REAL_NOTE)
  41	    assert tuple(row) == schema.FINDING_FIELDS
  42	    assert row["grade"] == "note"
  43	    assert row["package"] == PKG
  44	    assert row["task"] == "T16"
  45	    assert row["line"] == 2
  46	    assert row["text"].startswith("src/superclaude/cli/asks/decision_commands.py:892 ac=scope")
  47	    assert row["path_raw"] == "src/superclaude/cli/asks/decision_commands.py"
  48	    assert row["lines"] == "892"
  49	    assert (row["path"], row["path_rule"], row["landing_commit"], row["owner"]) == ("", "", "", "")
  50	    assert one(REAL_MINOR)["grade"] == "minor"
  51	
  52	
  53	def test_other_finding_forms():
  54	    row = one("F1.1 note: some text")
  55	    assert (row["grade"], row["text"]) == ("note", "some text")
  56	    row = one("F1.1 medium (follow-up): some text")
  57	    assert (row["grade"], row["text"]) == ("medium", "(follow-up): some text")
  58	    row = one("N1 note some text")
  59	    assert (row["grade"], row["text"]) == ("note", "some text")
  60	    assert one("A1 r1-1 F12: low some text")["grade"] == "low"
  61	    assert one("F1.1 Medium (follow-up candidate, x): some text")["grade"] == "medium"
  62	    assert one("Note: the plan cites a moved line")["grade"] == "note"
  63	
  64	
  65	def test_word_without_digit_is_not_a_finding_id():
  66	    for word in ("advisory", "impl-note", "caveat"):
  67	        findings, skipped, unparsed = parse(f"A1 r1-1 {word} note some text")
  68	        assert (findings, skipped, unparsed) == ([], [], [(NPATH, 2)])
  69	
  70	
  71	def test_superseded_line_is_skipped():
  72	    findings, skipped, unparsed = parse("superseded A1 r1-1 F1.1 note some text")
  73	    assert (findings, skipped, unparsed) == ([], [(NPATH, 2, "superseded")], [])
  74	
  75	
  76	def test_dispute_line_is_skipped():
  77	    findings, skipped, unparsed = parse("A2 dispute (advice-2-a.md): F1.2 minor some reason")
  78	    assert (findings, skipped, unparsed) == ([], [(NPATH, 2, "dispute")], [])
  79	
  80	
  81	def test_other_line_is_unparsed_with_file_and_line():
  82	    findings, skipped, unparsed = parse(REAL_NOTE, "UNVERIFIED (as decided by the owner)")
  83	    assert len(findings) == 1
  84	    assert skipped == []
  85	    assert unparsed == [(NPATH, 3)]
  86	
  87	
  88	def test_empty_and_one_line_texts():
  89	    for text in ("", START, START + "\n"):
  90	        assert notes.parse_notes(text, PKG, "T16", NPATH) == ([], [], [])
  91	
  92	
  93	def test_counts_add_up_for_a_mixed_file():
  94	    lines = [
  95	        START,
  96	        REAL_NOTE,
  97	        "",
  98	        "F1.1 note: some text",
  99	        "superseded A1 r1-1 F1.1 note some text",
 100	        "A2 dispute (advice-2-a.md): F1.2 minor some reason",
 101	        "",
 102	        "   \t",
 103	        "A1 r1-1 advisory note some text",
 104	        "UNVERIFIED (as decided by the owner)",
 105	        "N1 low some text",
 106	    ]
 107	    text = "\n".join(lines) + "\n"
 108	    expected = sum(1 for line in text.split("\n")[1:] if line.strip())
 109	    findings, skipped, unparsed = notes.parse_notes(text, PKG, "T16", NPATH)
 110	    assert expected == 7
 111	    assert len(findings) + len(skipped) + len(unparsed) == expected
 112	    assert [row["line"] for row in findings] == [2, 4, 11]
 113	    assert skipped == [(NPATH, 5, "superseded"), (NPATH, 6, "dispute")]
 114	    assert unparsed == [(NPATH, 9), (NPATH, 10)]
 115	
 116	
 117	def test_cited_path_and_lines():
 118	    def cite(text):
 119	        row = one(f"F1.1 note {text}")
 120	        return row["path_raw"], row["lines"]
 121	
 122	    assert cite("see scripts/release_prep.py:64,306 for both") == ("scripts/release_prep.py", "64")
 123	    assert cite("(src/a.py:10-12).") == ("src/a.py", "10-12")
 124	    assert cite("`src/a.py:7`, then more") == ("src/a.py", "7")
 125	    assert cite("src/a.py:3-5,9-11: two ranges") == ("src/a.py", "3-5")
 126	    assert cite("no path in this text at all") == ("", "")
 127	    assert cite("the ratio 3:4 is not a path") == ("", "")
 128	    assert cite("./artifacts/t21-gate-run1.log:301 shows it") == ("./artifacts/t21-gate-run1.log", "301")
 129	    assert cite("first a/b.py:1 and then c/d.py:2") == ("a/b.py", "1")
 130	
 131	
 132	def test_finding_id():
 133	    findings, _, _ = parse("A1 r1-1 F1.1 note one", "A1 r1-1 F1.2 note two")
 134	    assert findings[1]["id"] == "TASK-WF-x-20261214-150147/T16:3"
 135	
 136	
 137	# --- Task 3: git facts, on a made-up repository ---------------------------
 138	
 139	DAY = 86400
 140	T0 = 1_700_000_000
 141	RULES = {"package-relative", "todo-to-done", "exact", "unique-ending", "landing-touched", "unresolved"}
 142	
 143	
 144	def git(repo, *args, when=T0):
 145	    """Run git in the made-up repository with fixed names and dates."""
 146	    env = dict(
 147	        os.environ,
 148	        GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid",
 149	        GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.invalid",
 150	        GIT_AUTHOR_DATE=f"{when} +0000", GIT_COMMITTER_DATE=f"{when} +0000",
 151	        GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull,
 152	    )
 153	    done = subprocess.run(
 154	        ["git", "-C", str(repo), *args], check=True, capture_output=True, text=True, env=env
 155	    )
 156	    return done.stdout.strip()
 157	
 158	
 159	def save(repo, files, when=T0):
 160	    """Write the files and record them as one commit; return its id."""
 161	    for path, text in files.items():
 162	        full = repo / path
 163	        full.parent.mkdir(parents=True, exist_ok=True)
 164	        full.write_text(text, encoding="utf-8")
 165	    git(repo, "add", "-A")
 166	    git(repo, "commit", "-q", "-m", "c", when=when)
 167	    return git(repo, "rev-parse", "HEAD")
 168	
 169	
 170	def npath(package, task="T1"):
 171	    return f".dev/tasks/done/{package}/artifacts/retries/{task}/notes.md"
 172	
 173	
 174	def ntext(*lines):
 175	    return "\n".join((START,) + lines) + "\n"
 176	
 177	
 178	@pytest.fixture
 179	def repo(tmp_path):
 180	    git(tmp_path, "init", "-q", "-b", "main")
 181	    return tmp_path
 182	
 183	
 184	ROOT_FILES = {
 185	    npath("pA"): ntext("A1 r1-1 F1.1 note src/exact.py:3 ac=scope n,n,n,n one", "F1.2 minor no path here"),
 186	    ".dev/tasks/done/pA/artifacts/retries/T1/review-1.md": "not a notes file\n",
 187	    ".dev/tasks/done/pA/artifacts/other/notes.md": "not in a retries folder\n",
 188	    ".dev/tasks/done/pA/artifacts/t1.log": "log\n",
 189	    ".dev/tasks/done/pA/moved.md": "moved\n",
 190	    "src/exact.py": "x = 1\n",
 191	    "lib/only/unique.py": "x = 1\n",
 192	    "m/dup.py": "x = 1\n",
 193	    "n/dup.py": "x = 1\n",
 194	}
 195	
 196	
 197	@pytest.fixture
 198	def merged(repo):
 199	    """Root commit, a side branch merged after the main line moved on, then an edit."""
 200	    ids = {"root": save(repo, ROOT_FILES)}
 201	    git(repo, "checkout", "-q", "-b", "side")
 202	    ids["side"] = save(repo, {npath("pB", "T2"): ntext("F1.1 note util.py:1 a helper"), "x/util.py": "x = 1\n"})
 203	    git(repo, "checkout", "-q", "main")
 204	    ids["direct"] = save(repo, {npath("pC"): ntext("N1 low ./artifacts/t1.log:1 gone"), "y/util.py": "y = 1\n"})
 205	    git(repo, "merge", "-q", "--no-ff", "-m", "m", "side")
 206	    ids["merge"] = git(repo, "rev-parse", "HEAD")
 207	    ids["head"] = save(repo, {npath("pB", "T2"): ntext("F1.1 note util.py:1 a helper", "F1.2 note later")})
 208	    return repo, ids
 209	
 210	
 211	def test_list_notes_reads_the_tree_of_the_commit(merged):
 212	    repo, ids = merged
 213	    (repo / npath("pD")).parent.mkdir(parents=True)
 214	    (repo / npath("pD")).write_text(ntext("F1.1 note not recorded"), encoding="utf-8")
 215	    assert notes.list_notes(repo, ids["head"]) == [npath("pA"), npath("pB", "T2"), npath("pC")]
 216	    assert notes.list_notes(repo, ids["root"]) == [npath("pA")]
 217	    assert notes.package_and_task(npath("pB", "T2")) == ("pB", "T2")
 218	    assert notes.read_notes(repo, ids["merge"], npath("pB", "T2")) == ntext("F1.1 note util.py:1 a helper")
 219	
 220	
 221	def test_landing_commit(merged):
 222	    repo, ids = merged
 223	    assert notes.landing_commit(repo, ids["head"], npath("pB", "T2")) == ids["merge"]
 224	    assert notes.landing_commit(repo, ids["head"], npath("pC")) == ids["direct"]
 225	    assert notes.landing_commit(repo, ids["head"], npath("pA")) == ids["root"]
 226	    assert notes.landing_commit(repo, ids["head"], npath("pZ")) == ""
 227	    assert notes.commit_time(repo, ids["head"]) == T0
 228	
 229	
 230	def test_landing_files_of_a_merge_and_of_the_first_commit(merged):
 231	    repo, ids = merged
 232	    files = notes.landing_files(repo, ids["merge"])
 233	    assert "x/util.py" in files
 234	    assert npath("pB", "T2") in files
 235	    assert "y/util.py" not in files
 236	    assert sorted(notes.landing_files(repo, ids["root"])) == sorted(ROOT_FILES)
 237	
 238	
 239	@pytest.mark.parametrize(
 240	    ("path_raw", "landing", "expected"),
 241	    [
 242	        ("./artifacts/t1.log", "root", (".dev/tasks/done/pA/artifacts/t1.log", "package-relative")),
 243	        (".dev/tasks/to-do/pA/moved.md", "root", (".dev/tasks/done/pA/moved.md", "todo-to-done")),
 244	        ("src/exact.py", "root", ("src/exact.py", "exact")),
 245	        ("only/unique.py", "root", ("lib/only/unique.py", "unique-ending")),
 246	        ("util.py", "merge", ("x/util.py", "landing-touched")),
 247	        ("dup.py", "root", ("", "unresolved")),
 248	        ("util.py", "root", ("", "unresolved")),
 249	        ("missing/nothing.py", "root", ("", "unresolved")),
 250	        ("./artifacts/none.log", "root", ("", "unresolved")),
 251	        ("./only/unique.py", "root", ("", "unresolved")),
 252	        ("", "root", ("", "unresolved")),
 253	        ("/src/exact.py", "root", ("", "unresolved")),
 254	        ("src/../src/exact.py", "root", ("", "unresolved")),
 255	    ],
 256	)
 257	def test_resolve_path_rules(merged, path_raw, landing, expected):
 258	    repo, ids = merged
 259	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
 260	
 261	
 262	def test_load_findings_fills_path_rule_and_landing(merged):
 263	    repo, ids = merged
 264	    rows = notes.load_findings(repo, ids["head"])
 265	    assert [row["id"] for row in rows] == ["pA/T1:2", "pA/T1:3", "pB/T2:2", "pB/T2:3", "pC/T1:2"]
 266	    assert all(len(row["landing_commit"]) == 40 for row in rows)
 267	    assert all(row["path_rule"] in RULES for row in rows)
 268	    assert all(row["owner"] == "" for row in rows)
 269	    by_id = {row["id"]: row for row in rows}
 270	    assert (by_id["pA/T1:2"]["path"], by_id["pA/T1:2"]["path_rule"]) == ("src/exact.py", "exact")
 271	    assert (by_id["pA/T1:3"]["path"], by_id["pA/T1:3"]["path_rule"]) == ("", "unresolved")
 272	    assert (by_id["pB/T2:2"]["path"], by_id["pB/T2:2"]["path_rule"]) == ("x/util.py", "landing-touched")
 273	    assert by_id["pB/T2:2"]["landing_commit"] == ids["merge"]
 274	    assert (by_id["pC/T1:2"]["path"], by_id["pC/T1:2"]["path_rule"]) == ("", "unresolved")
 275	
 276	
 277	def test_git_is_never_called_through_a_shell():
 278	    source = pathlib.Path(notes.__file__).read_text(encoding="utf-8")
 279	    assert "shell=True" not in source
 280	    assert "os.system" not in source
 281	    assert source.count("subprocess.run(") == 1
 282	    assert 'subprocess.run(\n        ["git",' in source
--- a/.dev/eval-workspaces/exp-finding-followups/notes.py
+++ b/.dev/eval-workspaces/exp-finding-followups/notes.py
@@ -4,7 +4,9 @@
 into finding rows (schema.make_row).
 """
 
+import functools
 import re
+import subprocess
 
 import schema
 
@@ -12,6 +14,7 @@
 _TAG_A = re.compile(r"A\d+")
 _TAG_R = re.compile(r"r\d+-\d+")
 _CITE = re.compile(r"(?P<path>[^\s:]+):(?P<first>\d+(?:-\d+)?)(?:,\d+(?:-\d+)?)*")
+_NOTES = re.compile(r"\.dev/tasks/done/([^/]+)/artifacts/retries/([^/]+)/notes\.md")
 
 
 def _grade(word):
@@ -64,3 +67,92 @@
             line=number, grade=grade, text=body, path_raw=path_raw, lines=lines,
         ))
     return findings, skipped, unparsed
+
+
+def _git(repo, *args):
+    """Run git with an argument list (never through a shell) and return what it printed."""
+    done = subprocess.run(
+        ["git", "-C", str(repo), "-c", "core.quotePath=false", *args],
+        check=True, capture_output=True,
+    )
+    return done.stdout.decode("utf-8")
+
+
+@functools.lru_cache(maxsize=None)
+def _tree(repo, commit):
+    """Every file path in the tree of the commit (the working folder is never read)."""
+    return tuple(_git(repo, "ls-tree", "-r", "--name-only", commit).splitlines())
+
+
+def package_and_task(notes_path):
+    """Return the package and the task that a notes path names."""
+    match = _NOTES.fullmatch(notes_path)
+    return match[1], match[2]
+
+
+def list_notes(repo, commit):
+    """The notes files of finished task packages at the commit, sorted."""
+    return sorted(path for path in _tree(repo, commit) if _NOTES.fullmatch(path))
+
+
+def read_notes(repo, commit, path):
+    """The text of one file at the commit."""
+    return _git(repo, "show", f"{commit}:{path}")
+
+
+def landing_commit(repo, commit, path):
+    """The first-parent commit that added the file (a merge commit for a merged branch), or ""."""
+    added = _git(
+        repo, "log", "--first-parent", "--diff-filter=A", "--format=%H", commit, "--", path
+    ).split()
+    return added[-1] if added else ""
+
+
+def commit_time(repo, commit):
+    """The committer time of the commit in whole seconds."""
+    return int(_git(repo, "show", "-s", "--format=%ct", commit))
+
+
+@functools.lru_cache(maxsize=None)
+def landing_files(repo, landing):
+    """The files the landing commit changed against its first parent (all its files if it has none)."""
+    if len(_git(repo, "rev-list", "--parents", "-n", "1", landing).split()) == 1:
+        return _tree(repo, landing)
+    changed = _git(repo, "diff-tree", "--no-commit-id", "--name-only", "-r", f"{landing}^1", landing)
+    return tuple(changed.splitlines())
+
+
+def resolve_path(repo, commit, package, path_raw, landing):
+    """Return (path at the commit, rule name) for a path cited in a finding."""
+    if not path_raw or path_raw.startswith("/") or ".." in path_raw:
+        return "", "unresolved"
+    path, rule = path_raw, "exact"
+    if path.startswith("./"):
+        path, rule = f".dev/tasks/done/{package}/{path[2:]}", "package-relative"
+    elif path.startswith(".dev/tasks/to-do/"):
+        path, rule = ".dev/tasks/done/" + path[len(".dev/tasks/to-do/"):], "todo-to-done"
+    files = _tree(repo, commit)
+    if path in files:
+        return path, rule
+    endings = [name for name in files if name.endswith("/" + path)]
+    if len(endings) == 1:
+        return endings[0], "unique-ending"
+    if len(endings) > 1 and landing:
+        touched = [name for name in endings if name in landing_files(repo, landing)]
+        if len(touched) == 1:
+            return touched[0], "landing-touched"
+    return "", "unresolved"
+
+
+def load_findings(repo, commit):
+    """Every finding of every notes file at the commit, with path, path rule and landing commit."""
+    rows = []
+    for notes_path in list_notes(repo, commit):
+        package, task = package_and_task(notes_path)
+        landing = landing_commit(repo, commit, notes_path)
+        findings, _, _ = parse_notes(read_notes(repo, commit, notes_path), package, task, notes_path)
+        for row in findings:
+            row["path"], row["path_rule"] = resolve_path(repo, commit, package, row["path_raw"], landing)
+            row["landing_commit"] = landing
+        rows.extend(findings)
+    return rows
=== full current contents with line numbers: .dev/eval-workspaces/exp-finding-followups/notes.py ===
   1	"""Notes reader of the finding follow-ups experiment (issue 1674, part 1 of 8).
   2	
   3	Reads the review notes files of finished task packages and turns their lines
   4	into finding rows (schema.make_row).
   5	"""
   6	
   7	import functools
   8	import re
   9	import subprocess
  10	
  11	import schema
  12	
  13	GRADES = ("medium", "minor", "note", "low")
  14	_TAG_A = re.compile(r"A\d+")
  15	_TAG_R = re.compile(r"r\d+-\d+")
  16	_CITE = re.compile(r"(?P<path>[^\s:]+):(?P<first>\d+(?:-\d+)?)(?:,\d+(?:-\d+)?)*")
  17	_NOTES = re.compile(r"\.dev/tasks/done/([^/]+)/artifacts/retries/([^/]+)/notes\.md")
  18	
  19	
  20	def _grade(word):
  21	    """Return the lower-case grade if the word is a grade (a trailing colon is allowed)."""
  22	    bare = word[:-1] if word.endswith(":") else word
  23	    return bare.lower() if bare.lower() in GRADES else ""
  24	
  25	
  26	def _cite(text):
  27	    """Return (path, first line or range) of the first word of the form path:number."""
  28	    for word in text.split():
  29	        match = _CITE.fullmatch(word.lstrip("(`").rstrip(",.;:)`"))
  30	        if match and ("/" in match["path"] or "." in match["path"]):
  31	            return match["path"], match["first"]
  32	    return "", ""
  33	
  34	
  35	def parse_notes(text, package, task, notes_path):
  36	    """Split the text of one notes file into findings, skipped lines and unparsed lines.
  37	
  38	    Line 1 (the start commit) is never counted. Skipped lines are
  39	    (notes path, line number, reason); unparsed lines are (notes path, line number).
  40	    """
  41	    findings, skipped, unparsed = [], [], []
  42	    for number, line in enumerate(text.split("\n"), 1):
  43	        words = line.split()
  44	        if number == 1 or not words:
  45	            continue
  46	        if line.startswith("superseded "):
  47	            skipped.append((notes_path, number, "superseded"))
  48	            continue
  49	        if len(words) > 1 and _TAG_A.fullmatch(words[0]) and words[1] == "dispute":
  50	            skipped.append((notes_path, number, "dispute"))
  51	            continue
  52	        at = 0
  53	        if len(words) > 1 and _TAG_A.fullmatch(words[0]) and _TAG_R.fullmatch(words[1]):
  54	            at = 2
  55	        # A finding id is one word with a digit; a word without one is never an id.
  56	        if at < len(words) and not _grade(words[at]) and any(c.isdigit() for c in words[at]):
  57	            at += 1
  58	        grade = _grade(words[at]) if at < len(words) else ""
  59	        if not grade:
  60	            unparsed.append((notes_path, number))
  61	            continue
  62	        rest = line.split(None, at + 1)
  63	        body = rest[at + 1].strip() if len(rest) > at + 1 else ""
  64	        path_raw, lines = _cite(body)
  65	        findings.append(schema.make_row(
  66	            "finding", id=f"{package}/{task}:{number}", package=package, task=task,
  67	            line=number, grade=grade, text=body, path_raw=path_raw, lines=lines,
  68	        ))
  69	    return findings, skipped, unparsed
  70	
  71	
  72	def _git(repo, *args):
  73	    """Run git with an argument list (never through a shell) and return what it printed."""
  74	    done = subprocess.run(
  75	        ["git", "-C", str(repo), "-c", "core.quotePath=false", *args],
  76	        check=True, capture_output=True,
  77	    )
  78	    return done.stdout.decode("utf-8")
  79	
  80	
  81	@functools.lru_cache(maxsize=None)
  82	def _tree(repo, commit):
  83	    """Every file path in the tree of the commit (the working folder is never read)."""
  84	    return tuple(_git(repo, "ls-tree", "-r", "--name-only", commit).splitlines())
  85	
  86	
  87	def package_and_task(notes_path):
  88	    """Return the package and the task that a notes path names."""
  89	    match = _NOTES.fullmatch(notes_path)
  90	    return match[1], match[2]
  91	
  92	
  93	def list_notes(repo, commit):
  94	    """The notes files of finished task packages at the commit, sorted."""
  95	    return sorted(path for path in _tree(repo, commit) if _NOTES.fullmatch(path))
  96	
  97	
  98	def read_notes(repo, commit, path):
  99	    """The text of one file at the commit."""
 100	    return _git(repo, "show", f"{commit}:{path}")
 101	
 102	
 103	def landing_commit(repo, commit, path):
 104	    """The first-parent commit that added the file (a merge commit for a merged branch), or ""."""
 105	    added = _git(
 106	        repo, "log", "--first-parent", "--diff-filter=A", "--format=%H", commit, "--", path
 107	    ).split()
 108	    return added[-1] if added else ""
 109	
 110	
 111	def commit_time(repo, commit):
 112	    """The committer time of the commit in whole seconds."""
 113	    return int(_git(repo, "show", "-s", "--format=%ct", commit))
 114	
 115	
 116	@functools.lru_cache(maxsize=None)
 117	def landing_files(repo, landing):
 118	    """The files the landing commit changed against its first parent (all its files if it has none)."""
 119	    if len(_git(repo, "rev-list", "--parents", "-n", "1", landing).split()) == 1:
 120	        return _tree(repo, landing)
 121	    changed = _git(repo, "diff-tree", "--no-commit-id", "--name-only", "-r", f"{landing}^1", landing)
 122	    return tuple(changed.splitlines())
 123	
 124	
 125	def resolve_path(repo, commit, package, path_raw, landing):
 126	    """Return (path at the commit, rule name) for a path cited in a finding."""
 127	    if not path_raw or path_raw.startswith("/") or ".." in path_raw:
 128	        return "", "unresolved"
 129	    path, rule = path_raw, "exact"
 130	    if path.startswith("./"):
 131	        path, rule = f".dev/tasks/done/{package}/{path[2:]}", "package-relative"
 132	    elif path.startswith(".dev/tasks/to-do/"):
 133	        path, rule = ".dev/tasks/done/" + path[len(".dev/tasks/to-do/"):], "todo-to-done"
 134	    files = _tree(repo, commit)
 135	    if path in files:
 136	        return path, rule
 137	    endings = [name for name in files if name.endswith("/" + path)]
 138	    if len(endings) == 1:
 139	        return endings[0], "unique-ending"
 140	    if len(endings) > 1 and landing:
 141	        touched = [name for name in endings if name in landing_files(repo, landing)]
 142	        if len(touched) == 1:
 143	            return touched[0], "landing-touched"
 144	    return "", "unresolved"
 145	
 146	
 147	def load_findings(repo, commit):
 148	    """Every finding of every notes file at the commit, with path, path rule and landing commit."""
 149	    rows = []
 150	    for notes_path in list_notes(repo, commit):
 151	        package, task = package_and_task(notes_path)
 152	        landing = landing_commit(repo, commit, notes_path)
 153	        findings, _, _ = parse_notes(read_notes(repo, commit, notes_path), package, task, notes_path)
 154	        for row in findings:
 155	            row["path"], row["path_rule"] = resolve_path(repo, commit, package, row["path_raw"], landing)
 156	            row["landing_commit"] = landing
 157	        rows.extend(findings)
 158	    return rows
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t3-red.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q   (new Task 3 tests, before the Task 3 code)
   2	..........FFFFFFFFFFFFFFFFFF................                             [100%]
   3	=================================== FAILURES ===================================
   4	_________________ test_list_notes_reads_the_tree_of_the_commit _________________
   5	.dev/eval-workspaces/exp-finding-followups/test_notes.py:215: in test_list_notes_reads_the_tree_of_the_commit
   6	    assert notes.list_notes(repo, ids["head"]) == [npath("pA"), npath("pB", "T2"), npath("pC")]
   7	           ^^^^^^^^^^^^^^^^
   8	E   AttributeError: module 'notes' has no attribute 'list_notes'
   9	_____________________________ test_landing_commit ______________________________
  10	.dev/eval-workspaces/exp-finding-followups/test_notes.py:223: in test_landing_commit
  11	    assert notes.landing_commit(repo, ids["head"], npath("pB", "T2")) == ids["merge"]
  12	           ^^^^^^^^^^^^^^^^^^^^
  13	E   AttributeError: module 'notes' has no attribute 'landing_commit'
  14	____________ test_landing_files_of_a_merge_and_of_the_first_commit _____________
  15	.dev/eval-workspaces/exp-finding-followups/test_notes.py:232: in test_landing_files_of_a_merge_and_of_the_first_commit
  16	    files = notes.landing_files(repo, ids["merge"])
  17	            ^^^^^^^^^^^^^^^^^^^
  18	E   AttributeError: module 'notes' has no attribute 'landing_files'
  19	__________ test_resolve_path_rules[./artifacts/t1.log-root-expected0] __________
  20	.dev/eval-workspaces/exp-finding-followups/test_notes.py:259: in test_resolve_path_rules
  21	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
  22	           ^^^^^^^^^^^^^^^^^^
  23	E   AttributeError: module 'notes' has no attribute 'resolve_path'
  24	_____ test_resolve_path_rules[.dev/tasks/to-do/pA/moved.md-root-expected1] _____
  25	.dev/eval-workspaces/exp-finding-followups/test_notes.py:259: in test_resolve_path_rules
  26	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
  27	           ^^^^^^^^^^^^^^^^^^
  28	E   AttributeError: module 'notes' has no attribute 'resolve_path'
  29	_____________ test_resolve_path_rules[src/exact.py-root-expected2] _____________
  30	.dev/eval-workspaces/exp-finding-followups/test_notes.py:259: in test_resolve_path_rules
  31	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
  32	           ^^^^^^^^^^^^^^^^^^
  33	E   AttributeError: module 'notes' has no attribute 'resolve_path'
  34	____________ test_resolve_path_rules[only/unique.py-root-expected3] ____________
  35	.dev/eval-workspaces/exp-finding-followups/test_notes.py:259: in test_resolve_path_rules
  36	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
  37	           ^^^^^^^^^^^^^^^^^^
  38	E   AttributeError: module 'notes' has no attribute 'resolve_path'
  39	_______________ test_resolve_path_rules[util.py-merge-expected4] _______________
  40	.dev/eval-workspaces/exp-finding-followups/test_notes.py:259: in test_resolve_path_rules
  41	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
  42	           ^^^^^^^^^^^^^^^^^^
  43	E   AttributeError: module 'notes' has no attribute 'resolve_path'
  44	________________ test_resolve_path_rules[dup.py-root-expected5] ________________
  45	.dev/eval-workspaces/exp-finding-followups/test_notes.py:259: in test_resolve_path_rules
  46	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
  47	           ^^^^^^^^^^^^^^^^^^
  48	E   AttributeError: module 'notes' has no attribute 'resolve_path'
  49	_______________ test_resolve_path_rules[util.py-root-expected6] ________________
  50	.dev/eval-workspaces/exp-finding-followups/test_notes.py:259: in test_resolve_path_rules
  51	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
  52	           ^^^^^^^^^^^^^^^^^^
  53	E   AttributeError: module 'notes' has no attribute 'resolve_path'
  54	__________ test_resolve_path_rules[missing/nothing.py-root-expected7] __________
  55	.dev/eval-workspaces/exp-finding-followups/test_notes.py:259: in test_resolve_path_rules
  56	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
  57	           ^^^^^^^^^^^^^^^^^^
  58	E   AttributeError: module 'notes' has no attribute 'resolve_path'
  59	_________ test_resolve_path_rules[./artifacts/none.log-root-expected8] _________
  60	.dev/eval-workspaces/exp-finding-followups/test_notes.py:259: in test_resolve_path_rules
  61	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
  62	           ^^^^^^^^^^^^^^^^^^
  63	E   AttributeError: module 'notes' has no attribute 'resolve_path'
  64	___________ test_resolve_path_rules[./only/unique.py-root-expected9] ___________
  65	.dev/eval-workspaces/exp-finding-followups/test_notes.py:259: in test_resolve_path_rules
  66	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
  67	           ^^^^^^^^^^^^^^^^^^
  68	E   AttributeError: module 'notes' has no attribute 'resolve_path'
  69	__________________ test_resolve_path_rules[-root-expected10] ___________________
  70	.dev/eval-workspaces/exp-finding-followups/test_notes.py:259: in test_resolve_path_rules
  71	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
  72	           ^^^^^^^^^^^^^^^^^^
  73	E   AttributeError: module 'notes' has no attribute 'resolve_path'
  74	____________ test_resolve_path_rules[/src/exact.py-root-expected11] ____________
  75	.dev/eval-workspaces/exp-finding-followups/test_notes.py:259: in test_resolve_path_rules
  76	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
  77	           ^^^^^^^^^^^^^^^^^^
  78	E   AttributeError: module 'notes' has no attribute 'resolve_path'
  79	_________ test_resolve_path_rules[src/../src/exact.py-root-expected12] _________
  80	.dev/eval-workspaces/exp-finding-followups/test_notes.py:259: in test_resolve_path_rules
  81	    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected
  82	           ^^^^^^^^^^^^^^^^^^
  83	E   AttributeError: module 'notes' has no attribute 'resolve_path'
  84	________________ test_load_findings_fills_path_rule_and_landing ________________
  85	.dev/eval-workspaces/exp-finding-followups/test_notes.py:264: in test_load_findings_fills_path_rule_and_landing
  86	    rows = notes.load_findings(repo, ids["head"])
  87	           ^^^^^^^^^^^^^^^^^^^
  88	E   AttributeError: module 'notes' has no attribute 'load_findings'
  89	___________________ test_git_is_never_called_through_a_shell ___________________
  90	.dev/eval-workspaces/exp-finding-followups/test_notes.py:281: in test_git_is_never_called_through_a_shell
  91	    assert source.count("subprocess.run(") == 1
  92	E   assert 0 == 1
  93	E    +  where 0 = <built-in method count of str object at 0x6407936a8730>('subprocess.run(')
  94	E    +    where <built-in method count of str object at 0x6407936a8730> = '"""Notes reader of the finding follow-ups experiment (issue 1674, part 1 of 8).\n\nReads the review notes files of fi...=number, grade=grade, text=body, path_raw=path_raw, lines=lines,\n        ))\n    return findings, skipped, unparsed\n'.count
  95	=========================== short test summary info ============================
  96	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_list_notes_reads_the_tree_of_the_commit
  97	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_landing_commit
  98	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_landing_files_of_a_merge_and_of_the_first_commit
  99	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_resolve_path_rules[./artifacts/t1.log-root-expected0]
 100	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_resolve_path_rules[.dev/tasks/to-do/pA/moved.md-root-expected1]
 101	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_resolve_path_rules[src/exact.py-root-expected2]
 102	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_resolve_path_rules[only/unique.py-root-expected3]
 103	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_resolve_path_rules[util.py-merge-expected4]
 104	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_resolve_path_rules[dup.py-root-expected5]
 105	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_resolve_path_rules[util.py-root-expected6]
 106	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_resolve_path_rules[missing/nothing.py-root-expected7]
 107	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_resolve_path_rules[./artifacts/none.log-root-expected8]
 108	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_resolve_path_rules[./only/unique.py-root-expected9]
 109	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_resolve_path_rules[-root-expected10]
 110	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_resolve_path_rules[/src/exact.py-root-expected11]
 111	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_resolve_path_rules[src/../src/exact.py-root-expected12]
 112	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_load_findings_fills_path_rule_and_landing
 113	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_git_is_never_called_through_a_shell
 114	18 failed, 26 passed in 2.79s
 115	rc=1
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t3-green.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
   2	............................................                             [100%]
   3	44 passed in 2.42s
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
