3f9336d3841ca944656f6fb8efb2406171210cd1
Review one task for spec compliance.

Task brief: 
## Task 4: Check the line counts, build the pool, draw the packages, cap the findings and write `cases.json`

Depends on: Task 3

Extend `.dev/eval-workspaces/exp-finding-followups/test_notes.py` first, then `.dev/eval-workspaces/exp-finding-followups/notes.py`, then generate `.dev/eval-workspaces/exp-finding-followups/cases.json` from this repository.

- Constants in `notes.py`: `POOL_COMMIT = "74166bceb2780e625b227a91e27f94e844af838e"`, `SEED = "1674"`, `AGE_FLOOR_DAYS = 7`, `CAP = 20`, `STAGE_SIZE = 15`, `PILOT_SIZE = 3`.
- Line check over every notes file (sub-issue acceptance check 3): `line_check(repo, commit)` runs first, before the pool is built and before the cap. For every path `list_notes` returns, it compares the number of findings plus skipped lines plus unparsed lines that `parse_notes` gives with a count taken from the raw text of `read_notes` by `raw_line_count(text)`, a function that does not call `parse_notes`: split on the newline character, drop line 1, count the lines with at least one character that is not white space. It returns the number of files checked, the totals of findings, skipped lines and unparsed lines, the list of every unparsed line of every notes file (notes path and line number) and the list of mismatching paths. `build_cases` raises an error that names the first mismatching path when that list is not empty; nothing is written.
- Landing date of a package: the latest `commit_time` among the landing commits of its notes files. Age in days: the pool commit's `commit_time` minus that, divided by 86,400, rounded down.
- Pool: packages with at least one parsed finding, whose every notes file has a landing commit, and whose age is at least 7 days. A package with a younger age goes to the list of packages the floor removed, with its age. A package with a notes file that has no landing commit goes to a separate list.
- Order: sort the pool by the hexadecimal `sha256(("1674:" + package name).encode("utf-8"))`, ascending. Packages 1 to 15 get the role `stage1`, 16 to 30 `stage2`, 31 to 33 `pilot`. A pool of fewer than 33 packages makes the function raise an error that names the pool size; nothing is written.
- Cap: in a drawn package with more than 20 findings, sort them by the hexadecimal `sha256(("1674:" + notes path + ":" + str(line number)).encode("utf-8"))`, ascending, keep the first 20 and list the others as "not assessed".
- Age groups: the number of kept findings of the 33 drawn packages whose package age is 7 to 13 days, 14 to 20 days, and 21 days or more.
- `build_cases(repo, commit)` returns the data; `write_cases(repo, commit, out_path)` writes it as JSON with sorted keys, the top-level keys one per line and each package of the `packages` list on one line, ending with a newline. Top-level keys: `age_floor_days`, `age_groups` (keys `7-13`, `14-20`, `21+`), `cap`, `line_check` (keys `files`, `findings`, `skipped`, `unparsed`, `mismatches`, all numbers), `no_landing_commit`, `packages`, `pool_commit`, `pool_size`, `removed_by_floor`, `seed`, `unparsed_all` (every unparsed line of every notes file at the commit, as pairs of notes path and line number, sorted). Each package entry: `package`, `role`, `order`, `landing_commit` (the latest one), `age_days`, `kept` (finding ids), `not_assessed` (finding ids), `unparsed` (pairs of notes path and line number, for this package), `skipped` (counts for `superseded` and `dispute`).
- Reading of sub-issue line 24 ("the unparsed lines"): `cases.json` lists them twice, for all notes files under `unparsed_all` and per drawn package under `unparsed`, so neither reading loses a line.
- Running the file as a script (`uv run python .dev/eval-workspaces/exp-finding-followups/notes.py`) writes `cases.json` beside it for the pool commit, from the repository the file is in, and prints one line with the pool size, the number of packages the floor removed and the five `line_check` numbers. It takes no arguments.

Acceptance criteria:
- `raw_line_count` gives 0 for an empty text and for a one-line text, and does not count lines that hold only spaces or tabs; a test reads the source of `raw_line_count` and asserts the name `parse_notes` is absent from it.
- In a made-up repository with three notes files, `line_check` reports 3 files, 0 mismatches and totals that equal the numbers the test computes itself; when the test replaces `parse_notes` with a version that drops one finding, `build_cases` raises the error naming the notes path.
- In a made-up repository with dated commits: a package that landed 6 days before the pool commit is left out and appears in `removed_by_floor`; one that landed exactly 7 days before is in the pool; a package with one notes file that landed 10 days before and one that landed 6 days before is left out.
- 25 findings in one package are capped to the same 20 on every run, and the other 5 are in `not_assessed`; a package with exactly 20 findings has an empty `not_assessed`.
- Packages aged 7, 14 and 21 days put their kept findings into the three age groups, one group each.
- The order of the drawn packages equals the order of the sha256 values computed in the test itself; the three roles hold 15, 15 and 3 packages with no package in two roles; a pool of 32 packages raises the error.
- Two calls of `write_cases` on the same repository give byte-identical files (the test compares the bytes).
- On this repository: `./artifacts/t4-cases-run.log` shows the script run twice with the same sha256 of `cases.json` both times and the printed line of each run. The `line_check` numbers in that line show every notes file at the pool commit checked (`files` equals the number of paths `list_notes` returns; a read-only count on 2026-12-25 found 784) and `mismatches` 0. `cases.json` holds 30 packages with a stage role and 3 with the role `pilot`. For each of the 33 packages, the number of `kept` plus `not_assessed` ids equals its number of findings (checked by a small assertion in the log, not by a new test). The file is under 1,000 lines and 200,000 bytes.
- The pool size and the number of packages removed by the floor are recorded in `./artifacts/t4-cases-run.log` (the requirements expect a pool of about 63 packages; a pool under 33 is a blocker to report, not something to work around).
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-finding-followups/notes.py:1
- The new tests were run once before the code and failed (saved as `./artifacts/t4-red.log`); afterwards `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and `uv run ruff check .dev/eval-workspaces/exp-finding-followups/` pass.
- Scope check of the change, after the tests and the lint pass: the allowed paths are staged by name with `git add .dev/eval-workspaces/exp-finding-followups/ .dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md .dev/brainstorms/20261225-140602-finding-followups-experiment/design-spec.md .dev/tasks/` (never `git add -A`, never `git add .`). The output of `git -c core.quotePath=false diff --cached --merge-base origin/integration --name-only` is saved as the first part of `./artifacts/t4-scope.log`. The check passes only when that list holds both of those specification paths and every line is one of them or starts with `.dev/eval-workspaces/exp-finding-followups/` or `.dev/tasks/`. No line starts with `.dev/issues/`, `src/`, `tests/` or `.claude/`. Untracked folders that were not staged are neither read nor deleted. (M1)
- Size record, after the scope check: `./artifacts/t4-scope.log` also holds the output of `git diff --cached --merge-base origin/integration --numstat` and one line with the added plus removed lines of the `.py` files and the `.gitignore` under `.dev/eval-workspaces/exp-finding-followups/` plus the lines of this plan file. That sum is this part's share of the 2,000 changed-line limit of the whole experiment; a share above 2,000 is a blocker to report.
- Evidence check, after the size record: `uv run superclaude evidence check --staged` exits 0 and its output is saved as `./artifacts/t4-evidence.log`. Nothing is committed by this task.

AC ids (in source order):
T4.AC1: `raw_line_count` gives 0 for an empty text and for a one-line text, and does not count lines that hold only spaces or tabs; a test reads the source of `raw_line_count` and asserts the name `parse_notes` is absent from it.
T4.AC2: In a made-up repository with three notes files, `line_check` reports 3 files, 0 mismatches and totals that equal the numbers the test computes itself; when the test replaces `parse_notes` with a version that drops one finding, `build_cases` raises the error naming the notes path.
T4.AC3: In a made-up repository with dated commits: a package that landed 6 days before the pool commit is left out and appears in `removed_by_floor`; one that landed exactly 7 days before is in the pool; a package with one notes file that landed 10 days before and one that landed 6 days before is left out.
T4.AC4: 25 findings in one package are capped to the same 20 on every run, and the other 5 are in `not_assessed`; a package with exactly 20 findings has an empty `not_assessed`.
T4.AC5: Packages aged 7, 14 and 21 days put their kept findings into the three age groups, one group each.
T4.AC6: The order of the drawn packages equals the order of the sha256 values computed in the test itself; the three roles hold 15, 15 and 3 packages with no package in two roles; a pool of 32 packages raises the error.
T4.AC7: Two calls of `write_cases` on the same repository give byte-identical files (the test compares the bytes).
T4.AC8: On this repository: `./artifacts/t4-cases-run.log` shows the script run twice with the same sha256 of `cases.json` both times and the printed line of each run. The `line_check` numbers in that line show every notes file at the pool commit checked (`files` equals the number of paths `list_notes` returns; a read-only count on 2026-12-25 found 784) and `mismatches` 0. `cases.json` holds 30 packages with a stage role and 3 with the role `pilot`. For each of the 33 packages, the number of `kept` plus `not_assessed` ids equals its number of findings (checked by a small assertion in the log, not by a new test). The file is under 1,000 lines and 200,000 bytes.
T4.AC9: The pool size and the number of packages removed by the floor are recorded in `./artifacts/t4-cases-run.log` (the requirements expect a pool of about 63 packages; a pool under 33 is a blocker to report, not something to work around).
T4.AC10: Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-finding-followups/notes.py:1
T4.AC11: The new tests were run once before the code and failed (saved as `./artifacts/t4-red.log`); afterwards `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and `uv run ruff check .dev/eval-workspaces/exp-finding-followups/` pass.
T4.AC12: Scope check of the change, after the tests and the lint pass: the allowed paths are staged by name with `git add .dev/eval-workspaces/exp-finding-followups/ .dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md .dev/brainstorms/20261225-140602-finding-followups-experiment/design-spec.md .dev/tasks/` (never `git add -A`, never `git add .`). The output of `git -c core.quotePath=false diff --cached --merge-base origin/integration --name-only` is saved as the first part of `./artifacts/t4-scope.log`. The check passes only when that list holds both of those specification paths and every line is one of them or starts with `.dev/eval-workspaces/exp-finding-followups/` or `.dev/tasks/`. No line starts with `.dev/issues/`, `src/`, `tests/` or `.claude/`. Untracked folders that were not staged are neither read nor deleted. (M1)
T4.AC13: Size record, after the scope check: `./artifacts/t4-scope.log` also holds the output of `git diff --cached --merge-base origin/integration --numstat` and one line with the added plus removed lines of the `.py` files and the `.gitignore` under `.dev/eval-workspaces/exp-finding-followups/` plus the lines of this plan file. That sum is this part's share of the 2,000 changed-line limit of the whole experiment; a share above 2,000 is a blocker to report.
T4.AC14: Evidence check, after the size record: `uv run superclaude evidence check --staged` exits 0 and its output is saved as `./artifacts/t4-evidence.log`. Nothing is committed by this task.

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

Start sha: 3f9336d3841ca944656f6fb8efb2406171210cd1
Diff against the start snapshot: 
--- a/.dev/eval-workspaces/exp-finding-followups/test_notes.py
+++ b/.dev/eval-workspaces/exp-finding-followups/test_notes.py
@@ -1,7 +1,11 @@
 """Tests for the notes reader of the finding follow-ups experiment."""
 
+import hashlib
+import inspect
+import json
 import os
 import pathlib
+import re
 import subprocess
 
 import notes
@@ -280,3 +284,181 @@
     assert "os.system" not in source
     assert source.count("subprocess.run(") == 1
     assert 'subprocess.run(\n        ["git",' in source
+
+
+# --- Task 4: line check, pool, draw, cap and the cases file ----------------
+
+
+def sha(text):
+    return hashlib.sha256(text.encode("utf-8")).hexdigest()
+
+
+def findings_text(count):
+    return ntext(*(f"A1 r1-1 F1.{i} note src/a.py:{i} ac=scope n,n,n,n text {i}" for i in range(1, count + 1)))
+
+
+def drawn_files():
+    """Notes files of the made-up pool, as {seconds before the pool commit: {path: text}}."""
+    by_age = {8 * DAY: {npath(f"q{i:02d}"): findings_text(1) for i in range(29)}}
+    by_age[7 * DAY] = {npath("c25"): findings_text(25)}
+    by_age[13 * DAY] = {npath("c20"): findings_text(20)}
+    by_age[14 * DAY] = {npath("a14"): ntext("F1.1 note one", "UNVERIFIED (as decided)", "N1 minor two")}
+    by_age[21 * DAY] = {
+        npath("a21"): ntext("F1.1 note one", "superseded F1.2 note old", "F1.3 low two", "F1.4 medium three")
+    }
+    by_age[10 * DAY] = {npath("pmix", "T1"): findings_text(1)}
+    by_age[6 * DAY] = {npath("pmix", "T2"): findings_text(1), npath("pnone6"): ntext("no finding in this file")}
+    by_age[7 * DAY - 1] = {npath("p6"): findings_text(1)}
+    return by_age
+
+
+@pytest.fixture(scope="module")
+def drawn(tmp_path_factory):
+    """A pool of exactly 33 packages, plus three packages the rules leave out."""
+    repo = tmp_path_factory.mktemp("drawn")
+    git(repo, "init", "-q", "-b", "main")
+    for before, files in sorted(drawn_files().items(), reverse=True):
+        save(repo, files, when=T0 - before)
+    return repo, save(repo, {"README.md": "pool\n"}, when=T0)
+
+
+POOL = sorted([f"q{i:02d}" for i in range(29)] + ["c25", "c20", "a14", "a21"])
+
+
+def test_raw_line_count():
+    assert notes.raw_line_count("") == 0
+    assert notes.raw_line_count(START) == 0
+    assert notes.raw_line_count(START + "\n") == 0
+    assert notes.raw_line_count(START + "\none\n \n\t\t\n\ntwo\n") == 2
+    assert "parse_notes" not in inspect.getsource(notes.raw_line_count)
+
+
+def test_line_check_on_three_notes_files(merged):
+    repo, ids = merged
+    paths = notes.list_notes(repo, ids["head"])
+    raw = sum(
+        1
+        for path in paths
+        for line in notes.read_notes(repo, ids["head"], path).split("\n")[1:]
+        if line.strip()
+    )
+    check = notes.line_check(repo, ids["head"])
+    assert (len(paths), raw) == (3, 5)
+    assert check == {
+        "files": 3, "findings": 5, "skipped": 0, "unparsed": 0, "unparsed_all": [], "mismatches": [],
+    }
+
+
+def test_build_cases_stops_on_a_line_count_mismatch(merged, monkeypatch, tmp_path):
+    repo, ids = merged
+    real = notes.parse_notes
+
+    def drops_one(text, package, task, notes_path):
+        findings, skipped, unparsed = real(text, package, task, notes_path)
+        return findings[1:], skipped, unparsed
+
+    monkeypatch.setattr(notes, "parse_notes", drops_one)
+    assert notes.line_check(repo, ids["head"])["mismatches"] == [npath("pA"), npath("pB", "T2"), npath("pC")]
+    out = tmp_path / "cases.json"
+    with pytest.raises(ValueError, match=re.escape(npath("pA"))):
+        notes.build_cases(repo, ids["head"])
+    with pytest.raises(ValueError, match=re.escape(npath("pA"))):
+        notes.write_cases(repo, ids["head"], out)
+    assert not out.exists()
+
+
+def test_pool_and_age_floor(drawn):
+    repo, commit = drawn
+    pool, removed, no_landing = notes.build_pool(repo, commit)
+    assert sorted(pool) == POOL
+    assert pool["c25"]["age_days"] == 7
+    assert removed == [["p6", 6], ["pmix", 6]]
+    assert no_landing == []
+    assert "pnone6" not in pool
+    data = notes.build_cases(repo, commit)
+    assert data["removed_by_floor"] == [["p6", 6], ["pmix", 6]]
+    assert data["no_landing_commit"] == []
+    assert data["pool_size"] == 33
+
+
+def test_package_without_landing_commit_is_listed_apart(drawn, monkeypatch):
+    repo, commit = drawn
+    real = notes.landing_commit
+    monkeypatch.setattr(
+        notes, "landing_commit", lambda r, c, path: "" if "/pmix/" in path or "/q00/" in path else real(r, c, path)
+    )
+    pool, removed, no_landing = notes.build_pool(repo, commit)
+    assert no_landing == ["pmix", "q00"]
+    assert removed == [["p6", 6]]
+    assert "pmix" not in pool
+    assert "q00" not in pool
+
+
+def test_cap_keeps_the_same_twenty(drawn):
+    repo, commit = drawn
+    by_name = {entry["package"]: entry for entry in notes.build_cases(repo, commit)["packages"]}
+    order = sorted(range(2, 27), key=lambda line: sha(f"1674:{npath('c25')}:{line}"))
+    assert by_name["c25"]["kept"] == [f"c25/T1:{line}" for line in sorted(order[:20])]
+    assert by_name["c25"]["not_assessed"] == [f"c25/T1:{line}" for line in sorted(order[20:])]
+    assert len(by_name["c20"]["kept"]) == 20
+    assert by_name["c20"]["not_assessed"] == []
+    again = {entry["package"]: entry for entry in notes.build_cases(repo, commit)["packages"]}
+    assert again["c25"] == by_name["c25"]
+
+
+def test_age_groups_order_roles_and_entries(drawn):
+    repo, commit = drawn
+    data = notes.build_cases(repo, commit)
+    assert data["age_groups"] == {"7-13": 29 + 20 + 20, "14-20": 2, "21+": 3}
+    packages = data["packages"]
+    assert [entry["package"] for entry in packages] == sorted(POOL, key=lambda name: sha("1674:" + name))
+    assert [entry["order"] for entry in packages] == list(range(1, 34))
+    assert [entry["role"] for entry in packages] == ["stage1"] * 15 + ["stage2"] * 15 + ["pilot"] * 3
+    assert len({entry["package"] for entry in packages}) == 33
+    by_name = {entry["package"]: entry for entry in packages}
+    assert by_name["a14"] == {
+        "package": "a14", "role": by_name["a14"]["role"], "order": by_name["a14"]["order"],
+        "landing_commit": notes.landing_commit(repo, commit, npath("a14")), "age_days": 14,
+        "kept": ["a14/T1:2", "a14/T1:4"], "not_assessed": [], "unparsed": [[npath("a14"), 3]],
+        "skipped": {"superseded": 0, "dispute": 0},
+    }
+    assert by_name["a21"]["skipped"] == {"superseded": 1, "dispute": 0}
+    assert by_name["a21"]["age_days"] == 21
+    assert data["unparsed_all"] == [[npath("a14"), 3], [npath("pnone6"), 2]]
+    assert data["line_check"] == {"files": 37, "findings": 82, "skipped": 1, "unparsed": 2, "mismatches": 0}
+    assert (data["pool_commit"], data["seed"], data["cap"], data["age_floor_days"]) == (commit, "1674", 20, 7)
+    assert sorted(data) == [
+        "age_floor_days", "age_groups", "cap", "line_check", "no_landing_commit", "packages", "pool_commit",
+        "pool_size", "removed_by_floor", "seed", "unparsed_all",
+    ]
+
+
+def test_constants():
+    assert notes.POOL_COMMIT == "74166bceb2780e625b227a91e27f94e844af838e"
+    assert (notes.SEED, notes.AGE_FLOOR_DAYS, notes.CAP, notes.STAGE_SIZE, notes.PILOT_SIZE) == ("1674", 7, 20, 15, 3)
+
+
+def test_pool_of_thirty_two_is_refused(drawn, monkeypatch, tmp_path):
+    repo, commit = drawn
+    monkeypatch.setattr(notes, "AGE_FLOOR_DAYS", 8)
+    out = tmp_path / "cases.json"
+    with pytest.raises(ValueError, match="32"):
+        notes.write_cases(repo, commit, out)
+    assert not out.exists()
+
+
+def test_write_cases_is_byte_identical_and_one_package_per_line(drawn, tmp_path):
+    repo, commit = drawn
+    first, second = tmp_path / "one.json", tmp_path / "two.json"
+    notes.write_cases(repo, commit, first)
+    notes.write_cases(repo, commit, second)
+    assert first.read_bytes() == second.read_bytes()
+    text = first.read_text(encoding="utf-8")
+    assert json.loads(text) == notes.build_cases(repo, commit)
+    lines = text.split("\n")
+    assert (lines[0], lines[-2], lines[-1]) == ("{", "}", "")
+    assert sum(1 for line in lines if line.startswith('{"age_days"')) == 33
+    assert len(lines) == 11 + 33 + 1 + 3
+    assert [line.split(":")[0] for line in lines if line.startswith('"')] == [
+        f'"{key}"' for key in sorted(json.loads(text))
+    ]
(the full current file is in the checkout at .dev/eval-workspaces/exp-finding-followups/test_notes.py)
--- a/.dev/eval-workspaces/exp-finding-followups/notes.py
+++ b/.dev/eval-workspaces/exp-finding-followups/notes.py
@@ -5,10 +5,20 @@
 """
 
 import functools
+import hashlib
+import json
+import pathlib
 import re
 import subprocess
 
 import schema
+
+POOL_COMMIT = "74166bceb2780e625b227a91e27f94e844af838e"
+SEED = "1674"
+AGE_FLOOR_DAYS = 7
+CAP = 20
+STAGE_SIZE = 15
+PILOT_SIZE = 3
 
 GRADES = ("medium", "minor", "note", "low")
 _TAG_A = re.compile(r"A\d+")
@@ -156,3 +166,125 @@
             row["landing_commit"] = landing
         rows.extend(findings)
     return rows
+
+
+def raw_line_count(text):
+    """Count the non-empty lines after line 1 straight from the text, without the parser."""
+    return sum(1 for line in text.split("\n")[1:] if line.strip())
+
+
+def line_check(repo, commit):
+    """Compare, for every notes file at the commit, the parser's line count with the raw count."""
+    check = {"files": 0, "findings": 0, "skipped": 0, "unparsed": 0, "unparsed_all": [], "mismatches": []}
+    for notes_path in list_notes(repo, commit):
+        text = read_notes(repo, commit, notes_path)
+        findings, skipped, unparsed = parse_notes(text, *package_and_task(notes_path), notes_path)
+        check["files"] += 1
+        check["findings"] += len(findings)
+        check["skipped"] += len(skipped)
+        check["unparsed"] += len(unparsed)
+        check["unparsed_all"] += [list(pair) for pair in unparsed]
+        if len(findings) + len(skipped) + len(unparsed) != raw_line_count(text):
+            check["mismatches"].append(notes_path)
+    return check
+
+
+def _sha(text):
+    return hashlib.sha256(text.encode("utf-8")).hexdigest()
+
+
+def build_pool(repo, commit):
+    """Return (pool, packages the age floor removed, packages with a notes file that has no landing commit).
+
+    Only a package with at least one parsed finding is in any of the three.
+    """
+    packages = {}
+    for notes_path in list_notes(repo, commit):
+        package, task = package_and_task(notes_path)
+        findings, skipped, unparsed = parse_notes(read_notes(repo, commit, notes_path), package, task, notes_path)
+        entry = packages.setdefault(
+            package, {"findings": [], "landings": [], "unparsed": [], "skipped": {"superseded": 0, "dispute": 0}}
+        )
+        entry["findings"] += [(row["id"], notes_path, row["line"]) for row in findings]
+        entry["landings"].append(landing_commit(repo, commit, notes_path))
+        entry["unparsed"] += [list(pair) for pair in unparsed]
+        for _, _, reason in skipped:
+            entry["skipped"][reason] += 1
+    pool, removed, no_landing = {}, [], []
+    pool_time = commit_time(repo, commit)
+    for package in sorted(packages):
+        entry = packages[package]
+        if not entry["findings"]:
+            continue
+        if "" in entry["landings"]:
+            no_landing.append(package)
+            continue
+        landed, landing = max((commit_time(repo, each), each) for each in set(entry["landings"]))
+        age = (pool_time - landed) // 86400
+        if age < AGE_FLOOR_DAYS:
+            removed.append([package, age])
+            continue
+        pool[package] = {
+            "age_days": age, "landing_commit": landing, "findings": entry["findings"],
+            "unparsed": entry["unparsed"], "skipped": entry["skipped"],
+        }
+    return pool, removed, no_landing
+
+
+def build_cases(repo, commit):
+    """Check the line counts, build the pool, draw 33 packages and cap their findings."""
+    check = line_check(repo, commit)
+    if check["mismatches"]:
+        raise ValueError(f"line count mismatch in {check['mismatches'][0]}")
+    pool, removed, no_landing = build_pool(repo, commit)
+    roles = ["stage1"] * STAGE_SIZE + ["stage2"] * STAGE_SIZE + ["pilot"] * PILOT_SIZE
+    if len(pool) < len(roles):
+        raise ValueError(f"the pool holds {len(pool)} packages, {len(roles)} are needed")
+    age_groups = {"7-13": 0, "14-20": 0, "21+": 0}
+    entries = []
+    drawn = sorted(pool, key=lambda name: _sha(f"{SEED}:{name}"))[: len(roles)]
+    for order, (package, role) in enumerate(zip(drawn, roles), 1):
+        entry = pool[package]
+        ranked = sorted(entry["findings"], key=lambda item: _sha(f"{SEED}:{item[1]}:{item[2]}"))
+        keep = {item[0] for item in ranked[:CAP]}
+        kept = [item[0] for item in entry["findings"] if item[0] in keep]
+        age = entry["age_days"]
+        age_groups["7-13" if age < 14 else "14-20" if age < 21 else "21+"] += len(kept)
+        entries.append({
+            "package": package, "role": role, "order": order, "landing_commit": entry["landing_commit"],
+            "age_days": age, "kept": kept,
+            "not_assessed": [item[0] for item in entry["findings"] if item[0] not in keep],
+            "unparsed": entry["unparsed"], "skipped": entry["skipped"],
+        })
+    return {
+        "age_floor_days": AGE_FLOOR_DAYS, "age_groups": age_groups, "cap": CAP,
+        "line_check": {
+            "files": check["files"], "findings": check["findings"], "skipped": check["skipped"],
+            "unparsed": check["unparsed"], "mismatches": len(check["mismatches"]),
+        },
+        "no_landing_commit": no_landing, "packages": entries, "pool_commit": commit, "pool_size": len(pool),
+        "removed_by_floor": removed, "seed": SEED, "unparsed_all": sorted(check["unparsed_all"]),
+    }
+
+
+def write_cases(repo, commit, out_path):
+    """Write the cases as JSON: sorted keys, one top-level key per line, one package per line."""
+    data = build_cases(repo, commit)
+    dump = functools.partial(json.dumps, sort_keys=True, ensure_ascii=False)
+    lines = []
+    for key in sorted(data):
+        if key == "packages":
+            lines.append('"packages": [\n' + ",\n".join(dump(entry) for entry in data[key]) + "\n]")
+        else:
+            lines.append(f"{dump(key)}: {dump(data[key])}")
+    pathlib.Path(out_path).write_text("{\n" + ",\n".join(lines) + "\n}\n", encoding="utf-8")
+    return data
+
+
+if __name__ == "__main__":
+    _here = pathlib.Path(__file__).resolve().parent
+    _data = write_cases(_git(_here, "rev-parse", "--show-toplevel").strip(), POOL_COMMIT, _here / "cases.json")
+    print(
+        f"pool_size={_data['pool_size']} removed_by_floor={len(_data['removed_by_floor'])} "
+        + " ".join(f"{key}={value}" for key, value in _data["line_check"].items())
+    )
(the full current file is in the checkout at .dev/eval-workspaces/exp-finding-followups/notes.py)
=== new file (not in the base tree): .dev/eval-workspaces/exp-finding-followups/cases.json ===
   1	{
   2	"age_floor_days": 7,
   3	"age_groups": {"14-20": 18, "21+": 8, "7-13": 323},
   4	"cap": 20,
   5	"line_check": {"files": 784, "findings": 1607, "mismatches": 0, "skipped": 198, "unparsed": 30},
   6	"no_landing_commit": [],
   7	"packages": [
   8	{"age_days": 22, "kept": ["TASK-WF-revisionRequest2-20261201-080804/T2:8", "TASK-WF-revisionRequest2-20261201-080804/T2:9", "TASK-WF-revisionRequest2-20261201-080804/T3:2", "TASK-WF-revisionRequest2-20261201-080804/T3:3", "TASK-WF-revisionRequest2-20261201-080804/T8:2", "TASK-WF-revisionRequest2-20261201-080804/T8:3", "TASK-WF-revisionRequest2-20261201-080804/T8:4", "TASK-WF-revisionRequest2-20261201-080804/T8:5"], "landing_commit": "f7ef047c9d03dc6406925432a0584792c60f4e37", "not_assessed": [], "order": 1, "package": "TASK-WF-revisionRequest2-20261201-080804", "role": "stage1", "skipped": {"dispute": 0, "superseded": 6}, "unparsed": []},
   9	{"age_days": 12, "kept": ["TASK-WF-designSpec-20261211-122459/T1:2", "TASK-WF-designSpec-20261211-122459/T1:3", "TASK-WF-designSpec-20261211-122459/T13:2", "TASK-WF-designSpec-20261211-122459/T13:3", "TASK-WF-designSpec-20261211-122459/T15:2", "TASK-WF-designSpec-20261211-122459/T15:3", "TASK-WF-designSpec-20261211-122459/T16:2", "TASK-WF-designSpec-20261211-122459/T16:3", "TASK-WF-designSpec-20261211-122459/T17:2", "TASK-WF-designSpec-20261211-122459/T18:2", "TASK-WF-designSpec-20261211-122459/T19:2", "TASK-WF-designSpec-20261211-122459/T19:3", "TASK-WF-designSpec-20261211-122459/T2:2", "TASK-WF-designSpec-20261211-122459/T2:3", "TASK-WF-designSpec-20261211-122459/T3:2", "TASK-WF-designSpec-20261211-122459/T3:3", "TASK-WF-designSpec-20261211-122459/T4:2", "TASK-WF-designSpec-20261211-122459/T8:2"], "landing_commit": "258b94143431ae099a97ab6131aa32bd3b0b9f8f", "not_assessed": [], "order": 2, "package": "TASK-WF-designSpec-20261211-122459", "role": "stage1", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": [[".dev/tasks/done/TASK-WF-designSpec-20261211-122459/artifacts/retries/T4/notes.md", 3]]},
  10	{"age_days": 7, "kept": ["TASK-WF-driverFixesRound-20261217-053826/T2:2"], "landing_commit": "dfec2ce74a57dfeda84565b0fa8a191d31b5e508", "not_assessed": [], "order": 3, "package": "TASK-WF-driverFixesRound-20261217-053826", "role": "stage1", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  11	{"age_days": 7, "kept": ["TASK-WF-buildIncrementI1-20261212-053710/T12:2", "TASK-WF-buildIncrementI1-20261212-053710/T12:3", "TASK-WF-buildIncrementI1-20261212-053710/T12:6", "TASK-WF-buildIncrementI1-20261212-053710/T13:2", "TASK-WF-buildIncrementI1-20261212-053710/T13:8", "TASK-WF-buildIncrementI1-20261212-053710/T14:2", "TASK-WF-buildIncrementI1-20261212-053710/T14:4", "TASK-WF-buildIncrementI1-20261212-053710/T16:4", "TASK-WF-buildIncrementI1-20261212-053710/T16:5", "TASK-WF-buildIncrementI1-20261212-053710/T18:7", "TASK-WF-buildIncrementI1-20261212-053710/T19:2", "TASK-WF-buildIncrementI1-20261212-053710/T2:5", "TASK-WF-buildIncrementI1-20261212-053710/T2:6", "TASK-WF-buildIncrementI1-20261212-053710/T21:4", "TASK-WF-buildIncrementI1-20261212-053710/T24:2", "TASK-WF-buildIncrementI1-20261212-053710/T27:4", "TASK-WF-buildIncrementI1-20261212-053710/T5:5", "TASK-WF-buildIncrementI1-20261212-053710/T5:8", "TASK-WF-buildIncrementI1-20261212-053710/T6:4", "TASK-WF-buildIncrementI1-20261212-053710/T8:4"], "landing_commit": "dfec2ce74a57dfeda84565b0fa8a191d31b5e508", "not_assessed": ["TASK-WF-buildIncrementI1-20261212-053710/T1:2", "TASK-WF-buildIncrementI1-20261212-053710/T1:3", "TASK-WF-buildIncrementI1-20261212-053710/T10:2", "TASK-WF-buildIncrementI1-20261212-053710/T10:3", "TASK-WF-buildIncrementI1-20261212-053710/T10:4", "TASK-WF-buildIncrementI1-20261212-053710/T11:2", "TASK-WF-buildIncrementI1-20261212-053710/T11:3", "TASK-WF-buildIncrementI1-20261212-053710/T11:4", "TASK-WF-buildIncrementI1-20261212-053710/T12:4", "TASK-WF-buildIncrementI1-20261212-053710/T12:5", "TASK-WF-buildIncrementI1-20261212-053710/T12:7", "TASK-WF-buildIncrementI1-20261212-053710/T12:8", "TASK-WF-buildIncrementI1-20261212-053710/T13:3", "TASK-WF-buildIncrementI1-20261212-053710/T13:4", "TASK-WF-buildIncrementI1-20261212-053710/T13:5", "TASK-WF-buildIncrementI1-20261212-053710/T13:6", "TASK-WF-buildIncrementI1-20261212-053710/T13:7", "TASK-WF-buildIncrementI1-20261212-053710/T13:9", "TASK-WF-buildIncrementI1-20261212-053710/T14:3", "TASK-WF-buildIncrementI1-20261212-053710/T14:5", "TASK-WF-buildIncrementI1-20261212-053710/T14:6", "TASK-WF-buildIncrementI1-20261212-053710/T14:7", "TASK-WF-buildIncrementI1-20261212-053710/T15:2", "TASK-WF-buildIncrementI1-20261212-053710/T15:3", "TASK-WF-buildIncrementI1-20261212-053710/T16:2", "TASK-WF-buildIncrementI1-20261212-053710/T16:3", "TASK-WF-buildIncrementI1-20261212-053710/T16:6", "TASK-WF-buildIncrementI1-20261212-053710/T16:7", "TASK-WF-buildIncrementI1-20261212-053710/T16:8", "TASK-WF-buildIncrementI1-20261212-053710/T16:9", "TASK-WF-buildIncrementI1-20261212-053710/T16:10", "TASK-WF-buildIncrementI1-20261212-053710/T16:11", "TASK-WF-buildIncrementI1-20261212-053710/T17:2", "TASK-WF-buildIncrementI1-20261212-053710/T17:3", "TASK-WF-buildIncrementI1-20261212-053710/T17:4", "TASK-WF-buildIncrementI1-20261212-053710/T17:5", "TASK-WF-buildIncrementI1-20261212-053710/T17:6", "TASK-WF-buildIncrementI1-20261212-053710/T17:7", "TASK-WF-buildIncrementI1-20261212-053710/T18:2", "TASK-WF-buildIncrementI1-20261212-053710/T18:3", "TASK-WF-buildIncrementI1-20261212-053710/T18:4", "TASK-WF-buildIncrementI1-20261212-053710/T18:5", "TASK-WF-buildIncrementI1-20261212-053710/T18:6", "TASK-WF-buildIncrementI1-20261212-053710/T18:8", "TASK-WF-buildIncrementI1-20261212-053710/T18:9", "TASK-WF-buildIncrementI1-20261212-053710/T18:10", "TASK-WF-buildIncrementI1-20261212-053710/T18:11", "TASK-WF-buildIncrementI1-20261212-053710/T19:3", "TASK-WF-buildIncrementI1-20261212-053710/T19:4", "TASK-WF-buildIncrementI1-20261212-053710/T19:5", "TASK-WF-buildIncrementI1-20261212-053710/T19:6", "TASK-WF-buildIncrementI1-20261212-053710/T19:7", "TASK-WF-buildIncrementI1-20261212-053710/T19:8", "TASK-WF-buildIncrementI1-20261212-053710/T19:9", "TASK-WF-buildIncrementI1-20261212-053710/T19:10", "TASK-WF-buildIncrementI1-20261212-053710/T19:11", "TASK-WF-buildIncrementI1-20261212-053710/T19:12", "TASK-WF-buildIncrementI1-20261212-053710/T19:13", "TASK-WF-buildIncrementI1-20261212-053710/T2:2", "TASK-WF-buildIncrementI1-20261212-053710/T2:3", "TASK-WF-buildIncrementI1-20261212-053710/T2:4", "TASK-WF-buildIncrementI1-20261212-053710/T2:7", "TASK-WF-buildIncrementI1-20261212-053710/T20:2", "TASK-WF-buildIncrementI1-20261212-053710/T20:3", "TASK-WF-buildIncrementI1-20261212-053710/T20:4", "TASK-WF-buildIncrementI1-20261212-053710/T20:5", "TASK-WF-buildIncrementI1-20261212-053710/T20:6", "TASK-WF-buildIncrementI1-20261212-053710/T21:2", "TASK-WF-buildIncrementI1-20261212-053710/T21:3", "TASK-WF-buildIncrementI1-20261212-053710/T21:6", "TASK-WF-buildIncrementI1-20261212-053710/T23:2", "TASK-WF-buildIncrementI1-20261212-053710/T24:3", "TASK-WF-buildIncrementI1-20261212-053710/T24:4", "TASK-WF-buildIncrementI1-20261212-053710/T25:2", "TASK-WF-buildIncrementI1-20261212-053710/T25:3", "TASK-WF-buildIncrementI1-20261212-053710/T25:4", "TASK-WF-buildIncrementI1-20261212-053710/T25:5", "TASK-WF-buildIncrementI1-20261212-053710/T26:2", "TASK-WF-buildIncrementI1-20261212-053710/T26:3", "TASK-WF-buildIncrementI1-20261212-053710/T26:4", "TASK-WF-buildIncrementI1-20261212-053710/T26:5", "TASK-WF-buildIncrementI1-20261212-053710/T26:6", "TASK-WF-buildIncrementI1-20261212-053710/T26:7", "TASK-WF-buildIncrementI1-20261212-053710/T27:2", "TASK-WF-buildIncrementI1-20261212-053710/T27:3", "TASK-WF-buildIncrementI1-20261212-053710/T27:5", "TASK-WF-buildIncrementI1-20261212-053710/T28:2", "TASK-WF-buildIncrementI1-20261212-053710/T28:3", "TASK-WF-buildIncrementI1-20261212-053710/T3:2", "TASK-WF-buildIncrementI1-20261212-053710/T3:3", "TASK-WF-buildIncrementI1-20261212-053710/T3:4", "TASK-WF-buildIncrementI1-20261212-053710/T3:5", "TASK-WF-buildIncrementI1-20261212-053710/T3:6", "TASK-WF-buildIncrementI1-20261212-053710/T3:7", "TASK-WF-buildIncrementI1-20261212-053710/T3:8", "TASK-WF-buildIncrementI1-20261212-053710/T4:2", "TASK-WF-buildIncrementI1-20261212-053710/T4:3", "TASK-WF-buildIncrementI1-20261212-053710/T4:4", "TASK-WF-buildIncrementI1-20261212-053710/T4:5", "TASK-WF-buildIncrementI1-20261212-053710/T4:6", "TASK-WF-buildIncrementI1-20261212-053710/T4:7", "TASK-WF-buildIncrementI1-20261212-053710/T4:8", "TASK-WF-buildIncrementI1-20261212-053710/T4:9", "TASK-WF-buildIncrementI1-20261212-053710/T5:2", "TASK-WF-buildIncrementI1-20261212-053710/T5:3", "TASK-WF-buildIncrementI1-20261212-053710/T5:4", "TASK-WF-buildIncrementI1-20261212-053710/T5:6", "TASK-WF-buildIncrementI1-20261212-053710/T5:7", "TASK-WF-buildIncrementI1-20261212-053710/T5:9", "TASK-WF-buildIncrementI1-20261212-053710/T6:2", "TASK-WF-buildIncrementI1-20261212-053710/T6:3", "TASK-WF-buildIncrementI1-20261212-053710/T6:5", "TASK-WF-buildIncrementI1-20261212-053710/T6:6", "TASK-WF-buildIncrementI1-20261212-053710/T7:2", "TASK-WF-buildIncrementI1-20261212-053710/T7:3", "TASK-WF-buildIncrementI1-20261212-053710/T7:4", "TASK-WF-buildIncrementI1-20261212-053710/T7:5", "TASK-WF-buildIncrementI1-20261212-053710/T7:6", "TASK-WF-buildIncrementI1-20261212-053710/T7:7", "TASK-WF-buildIncrementI1-20261212-053710/T8:2", "TASK-WF-buildIncrementI1-20261212-053710/T8:3", "TASK-WF-buildIncrementI1-20261212-053710/T8:5", "TASK-WF-buildIncrementI1-20261212-053710/T8:6", "TASK-WF-buildIncrementI1-20261212-053710/T8:7", "TASK-WF-buildIncrementI1-20261212-053710/T8:8", "TASK-WF-buildIncrementI1-20261212-053710/T8:9", "TASK-WF-buildIncrementI1-20261212-053710/T8:10", "TASK-WF-buildIncrementI1-20261212-053710/T8:11", "TASK-WF-buildIncrementI1-20261212-053710/T8:12", "TASK-WF-buildIncrementI1-20261212-053710/T9:2", "TASK-WF-buildIncrementI1-20261212-053710/T9:3", "TASK-WF-buildIncrementI1-20261212-053710/T9:4", "TASK-WF-buildIncrementI1-20261212-053710/T9:5", "TASK-WF-buildIncrementI1-20261212-053710/T9:6", "TASK-WF-buildIncrementI1-20261212-053710/T9:7", "TASK-WF-buildIncrementI1-20261212-053710/T9:8"], "order": 4, "package": "TASK-WF-buildIncrementI1-20261212-053710", "role": "stage1", "skipped": {"dispute": 0, "superseded": 7}, "unparsed": [[".dev/tasks/done/TASK-WF-buildIncrementI1-20261212-053710/artifacts/retries/T21/notes.md", 5]]},
  12	{"age_days": 7, "kept": ["TASK-WF-planIncrementC1B-20261215-024600/T1:2", "TASK-WF-planIncrementC1B-20261215-024600/T6:2"], "landing_commit": "3f03b331fc15312f5cc6b933f2a78584afc71d3e", "not_assessed": [], "order": 5, "package": "TASK-WF-planIncrementC1B-20261215-024600", "role": "stage1", "skipped": {"dispute": 0, "superseded": 3}, "unparsed": []},
  13	{"age_days": 7, "kept": ["TASK-WF-driverFixesRound-20261217-063512/T1:2", "TASK-WF-driverFixesRound-20261217-063512/T1:3", "TASK-WF-driverFixesRound-20261217-063512/T2:2"], "landing_commit": "dfec2ce74a57dfeda84565b0fa8a191d31b5e508", "not_assessed": [], "order": 6, "package": "TASK-WF-driverFixesRound-20261217-063512", "role": "stage1", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  14	{"age_days": 10, "kept": ["TASK-WF-implUnattendedR1-20261214-172718/T1:2", "TASK-WF-implUnattendedR1-20261214-172718/T1:3", "TASK-WF-implUnattendedR1-20261214-172718/T1:4", "TASK-WF-implUnattendedR1-20261214-172718/T1:5", "TASK-WF-implUnattendedR1-20261214-172718/T10:2", "TASK-WF-implUnattendedR1-20261214-172718/T11:2", "TASK-WF-implUnattendedR1-20261214-172718/T11:3", "TASK-WF-implUnattendedR1-20261214-172718/T11:4", "TASK-WF-implUnattendedR1-20261214-172718/T12:2", "TASK-WF-implUnattendedR1-20261214-172718/T2:2", "TASK-WF-implUnattendedR1-20261214-172718/T3:2", "TASK-WF-implUnattendedR1-20261214-172718/T3:3", "TASK-WF-implUnattendedR1-20261214-172718/T3:4", "TASK-WF-implUnattendedR1-20261214-172718/T4:2", "TASK-WF-implUnattendedR1-20261214-172718/T5:2", "TASK-WF-implUnattendedR1-20261214-172718/T8:2"], "landing_commit": "92a5a3022438c6876bcab0153e6f88c894a5d144", "not_assessed": [], "order": 7, "package": "TASK-WF-implUnattendedR1-20261214-172718", "role": "stage1", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  15	{"age_days": 7, "kept": ["TASK-WF-buildIncrementC1-20261214-150147/T11:2", "TASK-WF-buildIncrementC1-20261214-150147/T12:3", "TASK-WF-buildIncrementC1-20261214-150147/T14:6", "TASK-WF-buildIncrementC1-20261214-150147/T15:5", "TASK-WF-buildIncrementC1-20261214-150147/T16:2", "TASK-WF-buildIncrementC1-20261214-150147/T16:3", "TASK-WF-buildIncrementC1-20261214-150147/T17:2", "TASK-WF-buildIncrementC1-20261214-150147/T19:4", "TASK-WF-buildIncrementC1-20261214-150147/T19:5", "TASK-WF-buildIncrementC1-20261214-150147/T20:5", "TASK-WF-buildIncrementC1-20261214-150147/T21:2", "TASK-WF-buildIncrementC1-20261214-150147/T21:4", "TASK-WF-buildIncrementC1-20261214-150147/T22:2", "TASK-WF-buildIncrementC1-20261214-150147/T23:2", "TASK-WF-buildIncrementC1-20261214-150147/T23:3", "TASK-WF-buildIncrementC1-20261214-150147/T24:4", "TASK-WF-buildIncrementC1-20261214-150147/T25:2", "TASK-WF-buildIncrementC1-20261214-150147/T26:16", "TASK-WF-buildIncrementC1-20261214-150147/T6:3", "TASK-WF-buildIncrementC1-20261214-150147/T7:3"], "landing_commit": "3f03b331fc15312f5cc6b933f2a78584afc71d3e", "not_assessed": ["TASK-WF-buildIncrementC1-20261214-150147/T10:2", "TASK-WF-buildIncrementC1-20261214-150147/T10:3", "TASK-WF-buildIncrementC1-20261214-150147/T10:4", "TASK-WF-buildIncrementC1-20261214-150147/T10:5", "TASK-WF-buildIncrementC1-20261214-150147/T12:2", "TASK-WF-buildIncrementC1-20261214-150147/T12:4", "TASK-WF-buildIncrementC1-20261214-150147/T13:2", "TASK-WF-buildIncrementC1-20261214-150147/T13:3", "TASK-WF-buildIncrementC1-20261214-150147/T13:4", "TASK-WF-buildIncrementC1-20261214-150147/T14:2", "TASK-WF-buildIncrementC1-20261214-150147/T14:3", "TASK-WF-buildIncrementC1-20261214-150147/T14:4", "TASK-WF-buildIncrementC1-20261214-150147/T14:5", "TASK-WF-buildIncrementC1-20261214-150147/T15:2", "TASK-WF-buildIncrementC1-20261214-150147/T15:3", "TASK-WF-buildIncrementC1-20261214-150147/T15:4", "TASK-WF-buildIncrementC1-20261214-150147/T16:4", "TASK-WF-buildIncrementC1-20261214-150147/T16:5", "TASK-WF-buildIncrementC1-20261214-150147/T17:3", "TASK-WF-buildIncrementC1-20261214-150147/T17:4", "TASK-WF-buildIncrementC1-20261214-150147/T18:2", "TASK-WF-buildIncrementC1-20261214-150147/T18:3", "TASK-WF-buildIncrementC1-20261214-150147/T18:4", "TASK-WF-buildIncrementC1-20261214-150147/T18:5", "TASK-WF-buildIncrementC1-20261214-150147/T19:2", "TASK-WF-buildIncrementC1-20261214-150147/T19:3", "TASK-WF-buildIncrementC1-20261214-150147/T19:6", "TASK-WF-buildIncrementC1-20261214-150147/T2:2", "TASK-WF-buildIncrementC1-20261214-150147/T20:2", "TASK-WF-buildIncrementC1-20261214-150147/T20:3", "TASK-WF-buildIncrementC1-20261214-150147/T20:4", "TASK-WF-buildIncrementC1-20261214-150147/T20:6", "TASK-WF-buildIncrementC1-20261214-150147/T20:7", "TASK-WF-buildIncrementC1-20261214-150147/T21:3", "TASK-WF-buildIncrementC1-20261214-150147/T22:3", "TASK-WF-buildIncrementC1-20261214-150147/T22:4", "TASK-WF-buildIncrementC1-20261214-150147/T23:4", "TASK-WF-buildIncrementC1-20261214-150147/T23:6", "TASK-WF-buildIncrementC1-20261214-150147/T23:7", "TASK-WF-buildIncrementC1-20261214-150147/T24:2", "TASK-WF-buildIncrementC1-20261214-150147/T24:3", "TASK-WF-buildIncrementC1-20261214-150147/T24:5", "TASK-WF-buildIncrementC1-20261214-150147/T25:3", "TASK-WF-buildIncrementC1-20261214-150147/T25:4", "TASK-WF-buildIncrementC1-20261214-150147/T26:14", "TASK-WF-buildIncrementC1-20261214-150147/T26:15", "TASK-WF-buildIncrementC1-20261214-150147/T26:17", "TASK-WF-buildIncrementC1-20261214-150147/T26:18", "TASK-WF-buildIncrementC1-20261214-150147/T28:2", "TASK-WF-buildIncrementC1-20261214-150147/T29:2", "TASK-WF-buildIncrementC1-20261214-150147/T29:3", "TASK-WF-buildIncrementC1-20261214-150147/T29:4", "TASK-WF-buildIncrementC1-20261214-150147/T29:5", "TASK-WF-buildIncrementC1-20261214-150147/T29:6", "TASK-WF-buildIncrementC1-20261214-150147/T3:2", "TASK-WF-buildIncrementC1-20261214-150147/T31:2", "TASK-WF-buildIncrementC1-20261214-150147/T31:3", "TASK-WF-buildIncrementC1-20261214-150147/T31:4", "TASK-WF-buildIncrementC1-20261214-150147/T4:2", "TASK-WF-buildIncrementC1-20261214-150147/T4:3", "TASK-WF-buildIncrementC1-20261214-150147/T6:2", "TASK-WF-buildIncrementC1-20261214-150147/T6:4", "TASK-WF-buildIncrementC1-20261214-150147/T6:5", "TASK-WF-buildIncrementC1-20261214-150147/T7:2", "TASK-WF-buildIncrementC1-20261214-150147/T7:4", "TASK-WF-buildIncrementC1-20261214-150147/T8:2", "TASK-WF-buildIncrementC1-20261214-150147/T8:3", "TASK-WF-buildIncrementC1-20261214-150147/T8:4", "TASK-WF-buildIncrementC1-20261214-150147/T8:5", "TASK-WF-buildIncrementC1-20261214-150147/T9:2", "TASK-WF-buildIncrementC1-20261214-150147/T9:3", "TASK-WF-buildIncrementC1-20261214-150147/T9:4", "TASK-WF-buildIncrementC1-20261214-150147/T9:5"], "order": 8, "package": "TASK-WF-buildIncrementC1-20261214-150147", "role": "stage1", "skipped": {"dispute": 0, "superseded": 18}, "unparsed": [[".dev/tasks/done/TASK-WF-buildIncrementC1-20261214-150147/artifacts/retries/T12/notes.md", 5]]},
  16	{"age_days": 7, "kept": ["TASK-WF-remediationSourc-20261218-002809/T1:2", "TASK-WF-remediationSourc-20261218-002809/T1:3", "TASK-WF-remediationSourc-20261218-002809/T1:4", "TASK-WF-remediationSourc-20261218-002809/T2:2", "TASK-WF-remediationSourc-20261218-002809/T2:3", "TASK-WF-remediationSourc-20261218-002809/T5:2", "TASK-WF-remediationSourc-20261218-002809/T7:2", "TASK-WF-remediationSourc-20261218-002809/T7:3"], "landing_commit": "5fc9b24218ec0c8827d757f3dda8bd2273054eb0", "not_assessed": [], "order": 9, "package": "TASK-WF-remediationSourc-20261218-002809", "role": "stage1", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  17	{"age_days": 9, "kept": ["TASK-WF-revision5EngineM-20261216-020553/T10:2", "TASK-WF-revision5EngineM-20261216-020553/T10:3", "TASK-WF-revision5EngineM-20261216-020553/T11:2", "TASK-WF-revision5EngineM-20261216-020553/T12:2", "TASK-WF-revision5EngineM-20261216-020553/T12:3", "TASK-WF-revision5EngineM-20261216-020553/T2:2"], "landing_commit": "dc167d4cae50190f690d1e72e05407e23b9034df", "not_assessed": [], "order": 10, "package": "TASK-WF-revision5EngineM-20261216-020553", "role": "stage1", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  18	{"age_days": 7, "kept": ["TASK-WF-incrementC1Cv2-20261215-055028/T11:2", "TASK-WF-incrementC1Cv2-20261215-055028/T5:2"], "landing_commit": "3f03b331fc15312f5cc6b933f2a78584afc71d3e", "not_assessed": [], "order": 11, "package": "TASK-WF-incrementC1Cv2-20261215-055028", "role": "stage1", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  19	{"age_days": 9, "kept": ["TASK-WF-review-20261215-052458/T11:2", "TASK-WF-review-20261215-052458/T13:2", "TASK-WF-review-20261215-052458/T13:3", "TASK-WF-review-20261215-052458/T14:2", "TASK-WF-review-20261215-052458/T16:2", "TASK-WF-review-20261215-052458/T18:2", "TASK-WF-review-20261215-052458/T18:3", "TASK-WF-review-20261215-052458/T22:2", "TASK-WF-review-20261215-052458/T22:3", "TASK-WF-review-20261215-052458/T22:4", "TASK-WF-review-20261215-052458/T3:2", "TASK-WF-review-20261215-052458/T3:3", "TASK-WF-review-20261215-052458/T9:2"], "landing_commit": "c233ae3ab42cb988c92ac86797e9b917c3041612", "not_assessed": [], "order": 12, "package": "TASK-WF-review-20261215-052458", "role": "stage1", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  20	{"age_days": 13, "kept": ["TASK-WF-implementIssue12-20261211-192428/T2:2", "TASK-WF-implementIssue12-20261211-192428/T2:3", "TASK-WF-implementIssue12-20261211-192428/T4:2", "TASK-WF-implementIssue12-20261211-192428/T4:3"], "landing_commit": "cdcf8f2f117819fb53c1f666b494a1080cb4fc25", "not_assessed": [], "order": 13, "package": "TASK-WF-implementIssue12-20261211-192428", "role": "stage1", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  21	{"age_days": 7, "kept": ["TASK-WF-design-20261217-125952/T1:2", "TASK-WF-design-20261217-125952/T1:3", "TASK-WF-design-20261217-125952/T1:4", "TASK-WF-design-20261217-125952/T10:4", "TASK-WF-design-20261217-125952/T10:5", "TASK-WF-design-20261217-125952/T12:3", "TASK-WF-design-20261217-125952/T2:2", "TASK-WF-design-20261217-125952/T2:3", "TASK-WF-design-20261217-125952/T2:4", "TASK-WF-design-20261217-125952/T2:5", "TASK-WF-design-20261217-125952/T3:3", "TASK-WF-design-20261217-125952/T4:3", "TASK-WF-design-20261217-125952/T4:5", "TASK-WF-design-20261217-125952/T6:5", "TASK-WF-design-20261217-125952/T6:7", "TASK-WF-design-20261217-125952/T7:2", "TASK-WF-design-20261217-125952/T7:4", "TASK-WF-design-20261217-125952/T7:5", "TASK-WF-design-20261217-125952/T9:2", "TASK-WF-design-20261217-125952/T9:3"], "landing_commit": "882693d053dc38c97cf6ced7de11fa5e7f6b1f14", "not_assessed": ["TASK-WF-design-20261217-125952/T10:2", "TASK-WF-design-20261217-125952/T10:3", "TASK-WF-design-20261217-125952/T12:2", "TASK-WF-design-20261217-125952/T12:4", "TASK-WF-design-20261217-125952/T12:5", "TASK-WF-design-20261217-125952/T12:6", "TASK-WF-design-20261217-125952/T13:2", "TASK-WF-design-20261217-125952/T14:2", "TASK-WF-design-20261217-125952/T2:6", "TASK-WF-design-20261217-125952/T3:2", "TASK-WF-design-20261217-125952/T3:4", "TASK-WF-design-20261217-125952/T4:2", "TASK-WF-design-20261217-125952/T4:4", "TASK-WF-design-20261217-125952/T5:2", "TASK-WF-design-20261217-125952/T6:2", "TASK-WF-design-20261217-125952/T6:3", "TASK-WF-design-20261217-125952/T6:4", "TASK-WF-design-20261217-125952/T6:6", "TASK-WF-design-20261217-125952/T7:3", "TASK-WF-design-20261217-125952/T8:2", "TASK-WF-design-20261217-125952/T8:3", "TASK-WF-design-20261217-125952/T8:4"], "order": 14, "package": "TASK-WF-design-20261217-125952", "role": "stage1", "skipped": {"dispute": 0, "superseded": 7}, "unparsed": [[".dev/tasks/done/TASK-WF-design-20261217-125952/artifacts/retries/T7/notes.md", 6], [".dev/tasks/done/TASK-WF-design-20261217-125952/artifacts/retries/T9/notes.md", 4]]},
  22	{"age_days": 7, "kept": ["TASK-WF-buildIncrementC0-20261212-055204/T2:2", "TASK-WF-buildIncrementC0-20261212-055204/T2:3", "TASK-WF-buildIncrementC0-20261212-055204/T2:4", "TASK-WF-buildIncrementC0-20261212-055204/T2:5", "TASK-WF-buildIncrementC0-20261212-055204/T2:6", "TASK-WF-buildIncrementC0-20261212-055204/T2:7", "TASK-WF-buildIncrementC0-20261212-055204/T2:8", "TASK-WF-buildIncrementC0-20261212-055204/T2:9", "TASK-WF-buildIncrementC0-20261212-055204/T3:2", "TASK-WF-buildIncrementC0-20261212-055204/T4:2", "TASK-WF-buildIncrementC0-20261212-055204/T4:3", "TASK-WF-buildIncrementC0-20261212-055204/T5:2", "TASK-WF-buildIncrementC0-20261212-055204/T6:2", "TASK-WF-buildIncrementC0-20261212-055204/T6:3", "TASK-WF-buildIncrementC0-20261212-055204/T6:4", "TASK-WF-buildIncrementC0-20261212-055204/T6:5", "TASK-WF-buildIncrementC0-20261212-055204/T6:6", "TASK-WF-buildIncrementC0-20261212-055204/T9:2", "TASK-WF-buildIncrementC0-20261212-055204/T9:3"], "landing_commit": "3f03b331fc15312f5cc6b933f2a78584afc71d3e", "not_assessed": [], "order": 15, "package": "TASK-WF-buildIncrementC0-20261212-055204", "role": "stage1", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  23	{"age_days": 7, "kept": ["TASK-WF-workflowSource-20261217-061712/T2:2", "TASK-WF-workflowSource-20261217-061712/T3:2", "TASK-WF-workflowSource-20261217-061712/T5:2", "TASK-WF-workflowSource-20261217-061712/T6:2", "TASK-WF-workflowSource-20261217-061712/T6:3", "TASK-WF-workflowSource-20261217-061712/T6:4"], "landing_commit": "2b0e3a292dd00a5cfce4265639ba5ec3c2526b85", "not_assessed": [], "order": 16, "package": "TASK-WF-workflowSource-20261217-061712", "role": "stage2", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  24	{"age_days": 10, "kept": ["TASK-WF-fixEveryFindingO-20261215-055052/T11:2", "TASK-WF-fixEveryFindingO-20261215-055052/T4:2"], "landing_commit": "62d594287018fef304e2e79e8b1b71a821d688a3", "not_assessed": [], "order": 17, "package": "TASK-WF-fixEveryFindingO-20261215-055052", "role": "stage2", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  25	{"age_days": 14, "kept": ["TASK-WF-designSpecRegen-20261210-193051/T10:2", "TASK-WF-designSpecRegen-20261210-193051/T11:2", "TASK-WF-designSpecRegen-20261210-193051/T11:3", "TASK-WF-designSpecRegen-20261210-193051/T2:2", "TASK-WF-designSpecRegen-20261210-193051/T4:2", "TASK-WF-designSpecRegen-20261210-193051/T4:3", "TASK-WF-designSpecRegen-20261210-193051/T5:2", "TASK-WF-designSpecRegen-20261210-193051/T5:3", "TASK-WF-designSpecRegen-20261210-193051/T6:2", "TASK-WF-designSpecRegen-20261210-193051/T7:2", "TASK-WF-designSpecRegen-20261210-193051/T8:2", "TASK-WF-designSpecRegen-20261210-193051/T9:2", "TASK-WF-designSpecRegen-20261210-193051/T9:3"], "landing_commit": "894acd43189cc6d78b5a1110894b784e2db93afb", "not_assessed": [], "order": 18, "package": "TASK-WF-designSpecRegen-20261210-193051", "role": "stage2", "skipped": {"dispute": 0, "superseded": 1}, "unparsed": []},
  26	{"age_days": 13, "kept": ["TASK-WF-designSpecRev1-20261211-180859/T10:2", "TASK-WF-designSpecRev1-20261211-180859/T14:2", "TASK-WF-designSpecRev1-20261211-180859/T8:2"], "landing_commit": "16810e76fb7e8ebcd2c5d63058922aa72a56ccd7", "not_assessed": [], "order": 19, "package": "TASK-WF-designSpecRev1-20261211-180859", "role": "stage2", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  27	{"age_days": 14, "kept": ["TASK-WF-issueSummary-20261211-031414/T2:2", "TASK-WF-issueSummary-20261211-031414/T7:2"], "landing_commit": "ec742fd500b99ddee7f118d6ea621947e63ce7d4", "not_assessed": [], "order": 20, "package": "TASK-WF-issueSummary-20261211-031414", "role": "stage2", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  28	{"age_days": 10, "kept": ["TASK-WF-unattendedStopru-20261214-130552/T2:2", "TASK-WF-unattendedStopru-20261214-130552/T4:2", "TASK-WF-unattendedStopru-20261214-130552/T4:3", "TASK-WF-unattendedStopru-20261214-130552/T6:2", "TASK-WF-unattendedStopru-20261214-130552/T6:3", "TASK-WF-unattendedStopru-20261214-130552/T8:2", "TASK-WF-unattendedStopru-20261214-130552/T8:3", "TASK-WF-unattendedStopru-20261214-130552/T8:4"], "landing_commit": "0f127a5c1ac5237f073bd548ba8bad5740f9342c", "not_assessed": [], "order": 21, "package": "TASK-WF-unattendedStopru-20261214-130552", "role": "stage2", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  29	{"age_days": 13, "kept": ["TASK-WF-designSpec-20261211-194345/T10:2", "TASK-WF-designSpec-20261211-194345/T10:3", "TASK-WF-designSpec-20261211-194345/T10:4", "TASK-WF-designSpec-20261211-194345/T12:2", "TASK-WF-designSpec-20261211-194345/T12:3", "TASK-WF-designSpec-20261211-194345/T12:4", "TASK-WF-designSpec-20261211-194345/T13:2", "TASK-WF-designSpec-20261211-194345/T13:3", "TASK-WF-designSpec-20261211-194345/T2:2", "TASK-WF-designSpec-20261211-194345/T2:3", "TASK-WF-designSpec-20261211-194345/T3:2", "TASK-WF-designSpec-20261211-194345/T7:2", "TASK-WF-designSpec-20261211-194345/T9:2", "TASK-WF-designSpec-20261211-194345/T9:3", "TASK-WF-designSpec-20261211-194345/T9:4", "TASK-WF-designSpec-20261211-194345/T9:5"], "landing_commit": "35c5e16469a2e9592c6a50384e6af83ae5d11c83", "not_assessed": [], "order": 22, "package": "TASK-WF-designSpec-20261211-194345", "role": "stage2", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  30	{"age_days": 13, "kept": ["TASK-WF-designSpec-20261211-181213/T10:2", "TASK-WF-designSpec-20261211-181213/T13:2", "TASK-WF-designSpec-20261211-181213/T13:4", "TASK-WF-designSpec-20261211-181213/T14:4", "TASK-WF-designSpec-20261211-181213/T14:5", "TASK-WF-designSpec-20261211-181213/T15:2", "TASK-WF-designSpec-20261211-181213/T2:3", "TASK-WF-designSpec-20261211-181213/T2:4", "TASK-WF-designSpec-20261211-181213/T4:2", "TASK-WF-designSpec-20261211-181213/T4:4", "TASK-WF-designSpec-20261211-181213/T5:2", "TASK-WF-designSpec-20261211-181213/T5:3", "TASK-WF-designSpec-20261211-181213/T6:2", "TASK-WF-designSpec-20261211-181213/T6:3", "TASK-WF-designSpec-20261211-181213/T7:2", "TASK-WF-designSpec-20261211-181213/T7:3", "TASK-WF-designSpec-20261211-181213/T8:2", "TASK-WF-designSpec-20261211-181213/T8:3", "TASK-WF-designSpec-20261211-181213/T8:4", "TASK-WF-designSpec-20261211-181213/T9:2"], "landing_commit": "156deebc7413c1074b817a06b80f2f79ddc6bde2", "not_assessed": ["TASK-WF-designSpec-20261211-181213/T13:3", "TASK-WF-designSpec-20261211-181213/T13:5", "TASK-WF-designSpec-20261211-181213/T13:6", "TASK-WF-designSpec-20261211-181213/T14:2", "TASK-WF-designSpec-20261211-181213/T14:3", "TASK-WF-designSpec-20261211-181213/T2:2", "TASK-WF-designSpec-20261211-181213/T4:3"], "order": 23, "package": "TASK-WF-designSpec-20261211-181213", "role": "stage2", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  31	{"age_days": 14, "kept": ["TASK-WF-issueSummary-20261211-031839/T5:2", "TASK-WF-issueSummary-20261211-031839/T7:2", "TASK-WF-issueSummary-20261211-031839/T9:2"], "landing_commit": "87654c58c309e9e69d73bce586398ccb608c1bb4", "not_assessed": [], "order": 24, "package": "TASK-WF-issueSummary-20261211-031839", "role": "stage2", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  32	{"age_days": 7, "kept": ["TASK-WF-c1EPlanSourceR2-20261215-205838/T10:2", "TASK-WF-c1EPlanSourceR2-20261215-205838/T10:3", "TASK-WF-c1EPlanSourceR2-20261215-205838/T10:5", "TASK-WF-c1EPlanSourceR2-20261215-205838/T10:6", "TASK-WF-c1EPlanSourceR2-20261215-205838/T2:2", "TASK-WF-c1EPlanSourceR2-20261215-205838/T2:3", "TASK-WF-c1EPlanSourceR2-20261215-205838/T3:2", "TASK-WF-c1EPlanSourceR2-20261215-205838/T3:3", "TASK-WF-c1EPlanSourceR2-20261215-205838/T4:2", "TASK-WF-c1EPlanSourceR2-20261215-205838/T4:3", "TASK-WF-c1EPlanSourceR2-20261215-205838/T5:2", "TASK-WF-c1EPlanSourceR2-20261215-205838/T5:3", "TASK-WF-c1EPlanSourceR2-20261215-205838/T5:4", "TASK-WF-c1EPlanSourceR2-20261215-205838/T7:3", "TASK-WF-c1EPlanSourceR2-20261215-205838/T7:4", "TASK-WF-c1EPlanSourceR2-20261215-205838/T7:5", "TASK-WF-c1EPlanSourceR2-20261215-205838/T7:6", "TASK-WF-c1EPlanSourceR2-20261215-205838/T8:2", "TASK-WF-c1EPlanSourceR2-20261215-205838/T9:2", "TASK-WF-c1EPlanSourceR2-20261215-205838/T9:3"], "landing_commit": "3f03b331fc15312f5cc6b933f2a78584afc71d3e", "not_assessed": ["TASK-WF-c1EPlanSourceR2-20261215-205838/T10:4", "TASK-WF-c1EPlanSourceR2-20261215-205838/T7:2", "TASK-WF-c1EPlanSourceR2-20261215-205838/T8:3", "TASK-WF-c1EPlanSourceR2-20261215-205838/T9:4"], "order": 25, "package": "TASK-WF-c1EPlanSourceR2-20261215-205838", "role": "stage2", "skipped": {"dispute": 0, "superseded": 6}, "unparsed": [[".dev/tasks/done/TASK-WF-c1EPlanSourceR2-20261215-205838/artifacts/retries/T6/notes.md", 2], [".dev/tasks/done/TASK-WF-c1EPlanSourceR2-20261215-205838/artifacts/retries/T6/notes.md", 3], [".dev/tasks/done/TASK-WF-c1EPlanSourceR2-20261215-205838/artifacts/retries/T8/notes.md", 4], [".dev/tasks/done/TASK-WF-c1EPlanSourceR2-20261215-205838/artifacts/retries/T8/notes.md", 5], [".dev/tasks/done/TASK-WF-c1EPlanSourceR2-20261215-205838/artifacts/retries/T8/notes.md", 6], [".dev/tasks/done/TASK-WF-c1EPlanSourceR2-20261215-205838/artifacts/retries/T8/notes.md", 7]]},
  33	{"age_days": 10, "kept": ["TASK-WF-review-20261215-062601/T1:2", "TASK-WF-review-20261215-062601/T11:2", "TASK-WF-review-20261215-062601/T14:2", "TASK-WF-review-20261215-062601/T14:3", "TASK-WF-review-20261215-062601/T3:2", "TASK-WF-review-20261215-062601/T3:3", "TASK-WF-review-20261215-062601/T4:2", "TASK-WF-review-20261215-062601/T4:3", "TASK-WF-review-20261215-062601/T5:2", "TASK-WF-review-20261215-062601/T5:3", "TASK-WF-review-20261215-062601/T5:5", "TASK-WF-review-20261215-062601/T6:2", "TASK-WF-review-20261215-062601/T6:3", "TASK-WF-review-20261215-062601/T6:4", "TASK-WF-review-20261215-062601/T7:2", "TASK-WF-review-20261215-062601/T8:2", "TASK-WF-review-20261215-062601/T8:3", "TASK-WF-review-20261215-062601/T8:4", "TASK-WF-review-20261215-062601/T9:2", "TASK-WF-review-20261215-062601/T9:3"], "landing_commit": "34932858498c53d15e9a8506c5961118b16d789f", "not_assessed": ["TASK-WF-review-20261215-062601/T13:2", "TASK-WF-review-20261215-062601/T2:2", "TASK-WF-review-20261215-062601/T2:3", "TASK-WF-review-20261215-062601/T4:4", "TASK-WF-review-20261215-062601/T5:6"], "order": 26, "package": "TASK-WF-review-20261215-062601", "role": "stage2", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": [[".dev/tasks/done/TASK-WF-review-20261215-062601/artifacts/retries/T5/notes.md", 4]]},
  34	{"age_days": 13, "kept": ["TASK-WF-designSpec-20261211-130756/T2:2", "TASK-WF-designSpec-20261211-130756/T2:3", "TASK-WF-designSpec-20261211-130756/T2:4", "TASK-WF-designSpec-20261211-130756/T3:2", "TASK-WF-designSpec-20261211-130756/T3:3", "TASK-WF-designSpec-20261211-130756/T4:2", "TASK-WF-designSpec-20261211-130756/T4:3", "TASK-WF-designSpec-20261211-130756/T4:4", "TASK-WF-designSpec-20261211-130756/T5:2", "TASK-WF-designSpec-20261211-130756/T5:3", "TASK-WF-designSpec-20261211-130756/T5:4", "TASK-WF-designSpec-20261211-130756/T5:5", "TASK-WF-designSpec-20261211-130756/T5:6", "TASK-WF-designSpec-20261211-130756/T5:7", "TASK-WF-designSpec-20261211-130756/T6:2", "TASK-WF-designSpec-20261211-130756/T6:3", "TASK-WF-designSpec-20261211-130756/T7:2", "TASK-WF-designSpec-20261211-130756/T8:2", "TASK-WF-designSpec-20261211-130756/T9:2", "TASK-WF-designSpec-20261211-130756/T9:3"], "landing_commit": "07f37905523d67c1dca9212bb6c52235d95a6d46", "not_assessed": [], "order": 27, "package": "TASK-WF-designSpec-20261211-130756", "role": "stage2", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  35	{"age_days": 9, "kept": ["TASK-WF-planSource-20261215-190732/T1:2", "TASK-WF-planSource-20261215-190732/T1:3", "TASK-WF-planSource-20261215-190732/T10:2", "TASK-WF-planSource-20261215-190732/T10:3", "TASK-WF-planSource-20261215-190732/T11:2", "TASK-WF-planSource-20261215-190732/T11:3", "TASK-WF-planSource-20261215-190732/T12:2", "TASK-WF-planSource-20261215-190732/T14:2", "TASK-WF-planSource-20261215-190732/T15:2", "TASK-WF-planSource-20261215-190732/T15:3", "TASK-WF-planSource-20261215-190732/T17:2", "TASK-WF-planSource-20261215-190732/T2:2", "TASK-WF-planSource-20261215-190732/T2:3", "TASK-WF-planSource-20261215-190732/T3:2", "TASK-WF-planSource-20261215-190732/T4:2", "TASK-WF-planSource-20261215-190732/T5:2", "TASK-WF-planSource-20261215-190732/T7:2"], "landing_commit": "dc167d4cae50190f690d1e72e05407e23b9034df", "not_assessed": [], "order": 28, "package": "TASK-WF-planSource-20261215-190732", "role": "stage2", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": [[".dev/tasks/done/TASK-WF-planSource-20261215-190732/artifacts/retries/T4/notes.md", 3], [".dev/tasks/done/TASK-WF-planSource-20261215-190732/artifacts/retries/T7/notes.md", 3]]},
  36	{"age_days": 7, "kept": ["TASK-WF-c1DPlanSource-20261215-175025/T1:2", "TASK-WF-c1DPlanSource-20261215-175025/T1:3", "TASK-WF-c1DPlanSource-20261215-175025/T1:4", "TASK-WF-c1DPlanSource-20261215-175025/T4:2", "TASK-WF-c1DPlanSource-20261215-175025/T7:2", "TASK-WF-c1DPlanSource-20261215-175025/T7:3", "TASK-WF-c1DPlanSource-20261215-175025/T9:2", "TASK-WF-c1DPlanSource-20261215-175025/T9:3", "TASK-WF-c1DPlanSource-20261215-175025/T9:4"], "landing_commit": "3f03b331fc15312f5cc6b933f2a78584afc71d3e", "not_assessed": [], "order": 29, "package": "TASK-WF-c1DPlanSource-20261215-175025", "role": "stage2", "skipped": {"dispute": 0, "superseded": 4}, "unparsed": []},
  37	{"age_days": 8, "kept": ["TASK-WF-issueBody-20261216-215139/T3:2", "TASK-WF-issueBody-20261216-215139/T3:3", "TASK-WF-issueBody-20261216-215139/T5:3", "TASK-WF-issueBody-20261216-215139/T6:2", "TASK-WF-issueBody-20261216-215139/T6:4", "TASK-WF-issueBody-20261216-215139/T7:2", "TASK-WF-issueBody-20261216-215139/T7:3"], "landing_commit": "acc38359bd2cfb771bddab09a445ef3c9061fb70", "not_assessed": [], "order": 30, "package": "TASK-WF-issueBody-20261216-215139", "role": "stage2", "skipped": {"dispute": 0, "superseded": 4}, "unparsed": [[".dev/tasks/done/TASK-WF-issueBody-20261216-215139/artifacts/retries/T8/notes.md", 3]]},
  38	{"age_days": 7, "kept": ["TASK-WF-fixRound2Source-20261216-235309/T1:2", "TASK-WF-fixRound2Source-20261216-235309/T8:3"], "landing_commit": "dfec2ce74a57dfeda84565b0fa8a191d31b5e508", "not_assessed": [], "order": 31, "package": "TASK-WF-fixRound2Source-20261216-235309", "role": "pilot", "skipped": {"dispute": 0, "superseded": 2}, "unparsed": []},
  39	{"age_days": 13, "kept": ["TASK-WF-designSpec-20261212-030419/T3:2"], "landing_commit": "5d639ea686b84dd3f30f9653e8fc3109cb336b62", "not_assessed": [], "order": 32, "package": "TASK-WF-designSpec-20261212-030419", "role": "pilot", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []},
  40	{"age_days": 7, "kept": ["TASK-WF-buildI2BRequest-20261215-031052/T1:2", "TASK-WF-buildI2BRequest-20261215-031052/T12:2", "TASK-WF-buildI2BRequest-20261215-031052/T13:2", "TASK-WF-buildI2BRequest-20261215-031052/T13:3", "TASK-WF-buildI2BRequest-20261215-031052/T14:2", "TASK-WF-buildI2BRequest-20261215-031052/T18:2", "TASK-WF-buildI2BRequest-20261215-031052/T18:3", "TASK-WF-buildI2BRequest-20261215-031052/T2:2", "TASK-WF-buildI2BRequest-20261215-031052/T5:2", "TASK-WF-buildI2BRequest-20261215-031052/T5:3", "TASK-WF-buildI2BRequest-20261215-031052/T6:2", "TASK-WF-buildI2BRequest-20261215-031052/T6:3", "TASK-WF-buildI2BRequest-20261215-031052/T6:4", "TASK-WF-buildI2BRequest-20261215-031052/T7:2", "TASK-WF-buildI2BRequest-20261215-031052/T7:3", "TASK-WF-buildI2BRequest-20261215-031052/T7:4", "TASK-WF-buildI2BRequest-20261215-031052/T8:2", "TASK-WF-buildI2BRequest-20261215-031052/T8:3", "TASK-WF-buildI2BRequest-20261215-031052/T8:4", "TASK-WF-buildI2BRequest-20261215-031052/T9:2"], "landing_commit": "dfec2ce74a57dfeda84565b0fa8a191d31b5e508", "not_assessed": [], "order": 33, "package": "TASK-WF-buildI2BRequest-20261215-031052", "role": "pilot", "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []}
  41	],
  42	"pool_commit": "74166bceb2780e625b227a91e27f94e844af838e",
  43	"pool_size": 63,
  44	"removed_by_floor": [["TASK-WF-adoptRoundFix-20261222-230137", 2], ["TASK-WF-applyTheCoordina-20261224-055216", 1], ["TASK-WF-brainstormMerged-20261220-201052", 4], ["TASK-WF-cutoverEvidence-20261223-035344", 1], ["TASK-WF-designPlanFixes-20261218-140128", 6], ["TASK-WF-designSpec-20261221-215442", 3], ["TASK-WF-designSpec-20261222-030233", 2], ["TASK-WF-designSpec-20261222-031255", 2], ["TASK-WF-designSpec-20261222-061650", 2], ["TASK-WF-designSpec-20261222-070855", 2], ["TASK-WF-designSpec-20261222-072126", 3], ["TASK-WF-designSpec-20261222-080833", 2], ["TASK-WF-designSpec-20261222-083206", 3], ["TASK-WF-designSpec-20261222-090414", 3], ["TASK-WF-designSpec-20261222-091641", 2], ["TASK-WF-designSpec-20261222-222717", 1], ["TASK-WF-designSpec-20261222-224230", 2], ["TASK-WF-designSpec-20261224-005112", 1], ["TASK-WF-designSpec-20261224-012752", 1], ["TASK-WF-designSpec-20261224-022910", 1], ["TASK-WF-designSpecR1-20261223-001711", 1], ["TASK-WF-designSpecR1-20261223-034832", 1], ["TASK-WF-designSpecR2-20261222-160730", 2], ["TASK-WF-designSpecRegen1-20261222-053854", 3], ["TASK-WF-designSpecRegen1-20261222-104108", 2], ["TASK-WF-designSpecRev1-20261217-230307", 6], ["TASK-WF-designSpecRev1-20261221-230634", 3], ["TASK-WF-fixC4C5Brief-20261223-070222", 1], ["TASK-WF-inboxListing-20261223-151155", 1], ["TASK-WF-issue1332RunTheE-20261222-190926", 2], ["TASK-WF-issue1420Stage2R-20261222-200827", 2], ["TASK-WF-issue1420Stage3R-20261223-042138", 1], ["TASK-WF-issue1438HashFre-20261222-201200", 1], ["TASK-WF-issue1443Stage2T-20261222-184720", 2], ["TASK-WF-issue1469Release-20261219-151829", 5], ["TASK-WF-issue1470Release-20261219-152721", 5], ["TASK-WF-issue1471Release-20261219-152655", 5], ["TASK-WF-issue1474Release-20261219-004755", 5], ["TASK-WF-issue1475Release-20261219-005001", 5], ["TASK-WF-issue1478Release-20261219-004623", 5], ["TASK-WF-issue1549ScPrSub-20261219-220027", 5], ["TASK-WF-issue1550Release-20261220-180459", 3], ["TASK-WF-issue1599WithThe-20261222-184246", 2], ["TASK-WF-issue1616MoveThe-20261222-190407", 1], ["TASK-WF-issue1623TheCoor-20261222-180357", 2], ["TASK-WF-issue489UpdateEv-20261222-195744", 2], ["TASK-WF-issue821Stage2Bo-20261222-194155", 2], ["TASK-WF-issueSummary-20261222-052628", 2], ["TASK-WF-issueSummary-20261224-032925", 1], ["TASK-WF-issueSummary-20261224-053114", 1], ["TASK-WF-issueSummary-20261224-063005", 0], ["TASK-WF-issueSummary-20261224-064144", 0], ["TASK-WF-issueSummary-20261224-064603", 0], ["TASK-WF-issueSummary-20261224-064840", 0], ["TASK-WF-issueSummary-20261224-192405", 0], ["TASK-WF-issueSummary-20261224-193011", 0], ["TASK-WF-issueSummary-20261224-200100", 0], ["TASK-WF-issueSummary-20261224-202441", 0], ["TASK-WF-issueSummary-20261225-031141", 0], ["TASK-WF-issueSummary-20261225-041255", 0], ["TASK-WF-issueSummary-20261225-042539", 0], ["TASK-WF-issueSummary-20261225-045533", 0], ["TASK-WF-issueSummary-20261225-050641", 0], ["TASK-WF-issueSummaryR1-20261224-202257", 0], ["TASK-WF-issueSummaryR2-20261224-193834", 0], ["TASK-WF-liveFix2Source-20261223-063236", 1], ["TASK-WF-plan02WriteGuard-20261225-070922", 0], ["TASK-WF-plan1BSourceR1-20261218-182032", 3], ["TASK-WF-planInputR2-20261223-041523", 1], ["TASK-WF-regenSource-20261225-060608", 0], ["TASK-WF-regenerateSource-20261225-043646", 0], ["TASK-WF-remediationSourc-20261218-205846", 5], ["TASK-WF-remediationSourc-20261220-234713", 3], ["TASK-WF-remediationSourc-20261221-003117", 4], ["TASK-WF-remediationSourc-20261221-010438", 3], ["TASK-WF-remediationSourc-20261221-212935", 3], ["TASK-WF-remediationSourc-20261222-020203", 3], ["TASK-WF-remediationSourc-20261222-031036", 3], ["TASK-WF-remediationSourc-20261222-034024", 2], ["TASK-WF-remediationSourc-20261222-181606", 2], ["TASK-WF-remediationSourc-20261222-182642", 2], ["TASK-WF-remediationSourc-20261222-222014", 2], ["TASK-WF-subIssue1810OfIs-20261225-065906", 0], ["TASK-WF-subIssue1811OfIs-20261225-101352", 0], ["TASK-WF-workflowSource2-20261220-181924", 3]],
  45	"seed": "1674",
  46	"unparsed_all": [[".dev/tasks/done/TASK-WF-buildI2CRequest-20261215-062230/artifacts/retries/T14/notes.md", 3], [".dev/tasks/done/TASK-WF-buildI2CRequest-20261215-062230/artifacts/retries/T14/notes.md", 4], [".dev/tasks/done/TASK-WF-buildI2CRequest-20261215-062230/artifacts/retries/T14/notes.md", 5], [".dev/tasks/done/TASK-WF-buildI2CRequest-20261215-062230/artifacts/retries/T7/notes.md", 2], [".dev/tasks/done/TASK-WF-buildIncrementC1-20261214-150147/artifacts/retries/T12/notes.md", 5], [".dev/tasks/done/TASK-WF-buildIncrementI1-20261212-053710/artifacts/retries/T21/notes.md", 5], [".dev/tasks/done/TASK-WF-c1EPlanSourceR2-20261215-205838/artifacts/retries/T6/notes.md", 2], [".dev/tasks/done/TASK-WF-c1EPlanSourceR2-20261215-205838/artifacts/retries/T6/notes.md", 3], [".dev/tasks/done/TASK-WF-c1EPlanSourceR2-20261215-205838/artifacts/retries/T8/notes.md", 4], [".dev/tasks/done/TASK-WF-c1EPlanSourceR2-20261215-205838/artifacts/retries/T8/notes.md", 5], [".dev/tasks/done/TASK-WF-c1EPlanSourceR2-20261215-205838/artifacts/retries/T8/notes.md", 6], [".dev/tasks/done/TASK-WF-c1EPlanSourceR2-20261215-205838/artifacts/retries/T8/notes.md", 7], [".dev/tasks/done/TASK-WF-design-20261212-060012/artifacts/retries/T15/notes.md", 2], [".dev/tasks/done/TASK-WF-design-20261212-060012/artifacts/retries/T15/notes.md", 3], [".dev/tasks/done/TASK-WF-design-20261212-060012/artifacts/retries/T15/notes.md", 4], [".dev/tasks/done/TASK-WF-design-20261217-125952/artifacts/retries/T7/notes.md", 6], [".dev/tasks/done/TASK-WF-design-20261217-125952/artifacts/retries/T9/notes.md", 4], [".dev/tasks/done/TASK-WF-designSpec-20261211-122459/artifacts/retries/T4/notes.md", 3], [".dev/tasks/done/TASK-WF-designSpecR1-20261212-013003/artifacts/retries/T6/notes.md", 3], [".dev/tasks/done/TASK-WF-designSpecR2-20261222-160730/artifacts/retries/T21/notes.md", 2], [".dev/tasks/done/TASK-WF-issue1599WithThe-20261222-184246/artifacts/retries/T7/notes.md", 3], [".dev/tasks/done/TASK-WF-issueBody-20261216-215139/artifacts/retries/T8/notes.md", 3], [".dev/tasks/done/TASK-WF-issueSummaryRev1-20261211-040011/artifacts/retries/T11/notes.md", 3], [".dev/tasks/done/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T11/notes.md", 8], [".dev/tasks/done/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T12/notes.md", 10], [".dev/tasks/done/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T13/notes.md", 8], [".dev/tasks/done/TASK-WF-planSource-20261215-190732/artifacts/retries/T4/notes.md", 3], [".dev/tasks/done/TASK-WF-planSource-20261215-190732/artifacts/retries/T7/notes.md", 3], [".dev/tasks/done/TASK-WF-remediationSourc-20261221-010438/artifacts/retries/T5/notes.md", 2], [".dev/tasks/done/TASK-WF-review-20261215-062601/artifacts/retries/T5/notes.md", 4]]
  47	}
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-red.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q   (new Task 4 tests, before the Task 4 code)
   2	............................FFFFFFFFFF................                   [100%]
   3	=================================== FAILURES ===================================
   4	_____________________________ test_raw_line_count ______________________________
   5	.dev/eval-workspaces/exp-finding-followups/test_notes.py:329: in test_raw_line_count
   6	    assert notes.raw_line_count("") == 0
   7	           ^^^^^^^^^^^^^^^^^^^^
   8	E   AttributeError: module 'notes' has no attribute 'raw_line_count'
   9	_____________________ test_line_check_on_three_notes_files _____________________
  10	.dev/eval-workspaces/exp-finding-followups/test_notes.py:345: in test_line_check_on_three_notes_files
  11	    check = notes.line_check(repo, ids["head"])
  12	            ^^^^^^^^^^^^^^^^
  13	E   AttributeError: module 'notes' has no attribute 'line_check'
  14	_______________ test_build_cases_stops_on_a_line_count_mismatch ________________
  15	.dev/eval-workspaces/exp-finding-followups/test_notes.py:361: in test_build_cases_stops_on_a_line_count_mismatch
  16	    assert notes.line_check(repo, ids["head"])["mismatches"] == [npath("pA"), npath("pB", "T2"), npath("pC")]
  17	           ^^^^^^^^^^^^^^^^
  18	E   AttributeError: module 'notes' has no attribute 'line_check'
  19	___________________________ test_pool_and_age_floor ____________________________
  20	.dev/eval-workspaces/exp-finding-followups/test_notes.py:372: in test_pool_and_age_floor
  21	    pool, removed, no_landing = notes.build_pool(repo, commit)
  22	                                ^^^^^^^^^^^^^^^^
  23	E   AttributeError: module 'notes' has no attribute 'build_pool'
  24	_____________ test_package_without_landing_commit_is_listed_apart ______________
  25	.dev/eval-workspaces/exp-finding-followups/test_notes.py:390: in test_package_without_landing_commit_is_listed_apart
  26	    pool, removed, no_landing = notes.build_pool(repo, commit)
  27	                                ^^^^^^^^^^^^^^^^
  28	E   AttributeError: module 'notes' has no attribute 'build_pool'
  29	________________________ test_cap_keeps_the_same_twenty ________________________
  30	.dev/eval-workspaces/exp-finding-followups/test_notes.py:399: in test_cap_keeps_the_same_twenty
  31	    by_name = {entry["package"]: entry for entry in notes.build_cases(repo, commit)["packages"]}
  32	                                                    ^^^^^^^^^^^^^^^^^
  33	E   AttributeError: module 'notes' has no attribute 'build_cases'
  34	___________________ test_age_groups_order_roles_and_entries ____________________
  35	.dev/eval-workspaces/exp-finding-followups/test_notes.py:411: in test_age_groups_order_roles_and_entries
  36	    data = notes.build_cases(repo, commit)
  37	           ^^^^^^^^^^^^^^^^^
  38	E   AttributeError: module 'notes' has no attribute 'build_cases'
  39	________________________________ test_constants ________________________________
  40	.dev/eval-workspaces/exp-finding-followups/test_notes.py:437: in test_constants
  41	    assert notes.POOL_COMMIT == "74166bceb2780e625b227a91e27f94e844af838e"
  42	           ^^^^^^^^^^^^^^^^^
  43	E   AttributeError: module 'notes' has no attribute 'POOL_COMMIT'
  44	______________________ test_pool_of_thirty_two_is_refused ______________________
  45	.dev/eval-workspaces/exp-finding-followups/test_notes.py:443: in test_pool_of_thirty_two_is_refused
  46	    monkeypatch.setattr(notes, "AGE_FLOOR_DAYS", 8)
  47	E   AttributeError: <module 'notes' from '/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/eval-workspaces/exp-finding-followups/notes.py'> has no attribute 'AGE_FLOOR_DAYS'
  48	_________ test_write_cases_is_byte_identical_and_one_package_per_line __________
  49	.dev/eval-workspaces/exp-finding-followups/test_notes.py:453: in test_write_cases_is_byte_identical_and_one_package_per_line
  50	    notes.write_cases(repo, commit, first)
  51	    ^^^^^^^^^^^^^^^^^
  52	E   AttributeError: module 'notes' has no attribute 'write_cases'
  53	=========================== short test summary info ============================
  54	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_raw_line_count
  55	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_line_check_on_three_notes_files
  56	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_build_cases_stops_on_a_line_count_mismatch
  57	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_pool_and_age_floor
  58	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_package_without_landing_commit_is_listed_apart
  59	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_cap_keeps_the_same_twenty
  60	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_age_groups_order_roles_and_entries
  61	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_constants
  62	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_pool_of_thirty_two_is_refused
  63	FAILED .dev/eval-workspaces/exp-finding-followups/test_notes.py::test_write_cases_is_byte_identical_and_one_package_per_line
  64	10 failed, 44 passed in 3.06s
  65	rc=1
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-green.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
   2	......................................................                   [100%]
   3	54 passed in 7.42s
   4	rc=0
   5	$ uv run ruff check .dev/eval-workspaces/exp-finding-followups/
   6	All checks passed!
   7	rc=0
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-check.py ===
   1	"""Read-only assertions on the generated cases.json (Task 4, on-repository check).
   2	
   3	Usage: t4-check.py <experiment folder> <repository folder>
   4	"""
   5	import collections
   6	import json
   7	import pathlib
   8	import sys
   9	
  10	sys.dont_write_bytecode = True
  11	sys.path.insert(0, sys.argv[1])
  12	import notes  # noqa: E402
  13	
  14	repo = sys.argv[2]
  15	raw = (pathlib.Path(sys.argv[1]) / "cases.json").read_bytes()
  16	data = json.loads(raw)
  17	paths = notes.list_notes(repo, notes.POOL_COMMIT)
  18	check = data["line_check"]
  19	assert data["pool_commit"] == notes.POOL_COMMIT
  20	assert check["files"] == len(paths) == 784, (check["files"], len(paths))
  21	assert check["mismatches"] == 0
  22	print(f"line_check files={check['files']} list_notes paths={len(paths)} expected=784 mismatches={check['mismatches']}: ok")
  23	
  24	roles = collections.Counter(entry["role"] for entry in data["packages"])
  25	assert roles == {"stage1": 15, "stage2": 15, "pilot": 3}, roles
  26	assert len({entry["package"] for entry in data["packages"]}) == 33
  27	print(f"roles stage1={roles['stage1']} stage2={roles['stage2']} pilot={roles['pilot']} (30 with a stage role, 3 pilot): ok")
  28	
  29	counts = collections.Counter()
  30	for path in paths:
  31	    package, task = notes.package_and_task(path)
  32	    counts[package] += len(notes.parse_notes(notes.read_notes(repo, notes.POOL_COMMIT, path), package, task, path)[0])
  33	kept = not_assessed = 0
  34	for entry in data["packages"]:
  35	    assert len(entry["kept"]) + len(entry["not_assessed"]) == counts[entry["package"]], entry["package"]
  36	    assert len(entry["kept"]) <= 20 and entry["age_days"] >= 7
  37	    assert not set(entry["kept"]) & set(entry["not_assessed"])
  38	    kept += len(entry["kept"])
  39	    not_assessed += len(entry["not_assessed"])
  40	print(f"kept plus not_assessed equals the number of findings for each of the 33 packages (kept={kept} not_assessed={not_assessed}): ok")
  41	assert sum(data["age_groups"].values()) == kept
  42	print(f"age_groups {data['age_groups']} sum={kept}: ok")
  43	
  44	lines = raw.count(b"\n")
  45	assert lines < 1000 and len(raw) < 200000, (lines, len(raw))
  46	print(f"cases.json lines={lines} bytes={len(raw)} (limits 1000 lines, 200000 bytes): ok")
  47	with_finding = sum(1 for count in counts.values() if count)
  48	print(
  49	    f"pool_size={data['pool_size']} removed_by_floor={len(data['removed_by_floor'])} "
  50	    f"no_landing_commit={len(data['no_landing_commit'])} packages_with_a_finding={with_finding} "
  51	    f"packages_with_notes={len(counts)}"
  52	)
  53	assert data["pool_size"] + len(data["removed_by_floor"]) + len(data["no_landing_commit"]) == with_finding
  54	print("pool plus removed plus no-landing equals the packages with a finding (a package with no finding is in no list): ok")
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-cases-run.log ===
   1	$ uv run python .dev/eval-workspaces/exp-finding-followups/notes.py   (run 1)
   2	pool_size=63 removed_by_floor=85 files=784 findings=1607 skipped=198 unparsed=30 mismatches=0
   3	rc=0
   4	$ sha256sum .dev/eval-workspaces/exp-finding-followups/cases.json
   5	47d1a1dd4129dd9059cf417abae0550865550a7a233b3aa95b1b6971099d772f  .dev/eval-workspaces/exp-finding-followups/cases.json
   6	$ uv run python .dev/eval-workspaces/exp-finding-followups/notes.py   (run 2)
   7	pool_size=63 removed_by_floor=85 files=784 findings=1607 skipped=198 unparsed=30 mismatches=0
   8	rc=0
   9	$ sha256sum .dev/eval-workspaces/exp-finding-followups/cases.json
  10	47d1a1dd4129dd9059cf417abae0550865550a7a233b3aa95b1b6971099d772f  .dev/eval-workspaces/exp-finding-followups/cases.json
  11	$ uv run python ./artifacts/t4-check.py .dev/eval-workspaces/exp-finding-followups <repository>
  12	line_check files=784 list_notes paths=784 expected=784 mismatches=0: ok
  13	roles stage1=15 stage2=15 pilot=3 (30 with a stage role, 3 pilot): ok
  14	kept plus not_assessed equals the number of findings for each of the 33 packages (kept=349 not_assessed=247): ok
  15	age_groups {'14-20': 18, '21+': 8, '7-13': 323} sum=349: ok
  16	cases.json lines=47 bytes=44648 (limits 1000 lines, 200000 bytes): ok
  17	pool_size=63 removed_by_floor=85 no_landing_commit=0 packages_with_a_finding=148 packages_with_notes=149
  18	pool plus removed plus no-landing equals the packages with a finding (a package with no finding is in no list): ok
  19	rc=0
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-scope.log ===
   1	$ git -c core.quotePath=false diff --cached --merge-base origin/integration --name-only
   2	.dev/brainstorms/20261225-140602-finding-followups-experiment/design-spec.md
   3	.dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md
   4	.dev/eval-workspaces/exp-finding-followups/.gitignore
   5	.dev/eval-workspaces/exp-finding-followups/cases.json
   6	.dev/eval-workspaces/exp-finding-followups/notes.py
   7	.dev/eval-workspaces/exp-finding-followups/schema.py
   8	.dev/eval-workspaces/exp-finding-followups/test_notes.py
   9	.dev/eval-workspaces/exp-finding-followups/test_schema.py
  10	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-145023/TASK-WF-subIssue1863Part-20261225-145023.md
  11	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-145023/artifacts/archive-undo.txt
  12	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-145023/artifacts/codegraph-grounding.md
  13	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-145023/return-contract.yaml
  14	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-145023/source.md
  15	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-153000/TASK-WF-subIssue1863Part-20261225-153000.md
  16	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-153000/artifacts/archive-undo.txt
  17	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-153000/artifacts/codegraph-grounding.md
  18	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-153000/return-contract.yaml
  19	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-153000/source.md
  20	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/TASK-WF-subIssue1863Part-20261225-160535.md
  21	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/codegraph.md
  22	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/old-plan.md
  23	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/plan.diff
  24	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/prior-findings.md
  25	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T1/prompt-1-1.md
  26	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T1/q0-head
  27	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T2/prompt-1-1.md
  28	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T2/q0-head
  29	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T3/notes.md
  30	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T3/prompt-1-1.md
  31	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T3/q0-head
  32	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T4/q0-head
  33	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/revision-log.md
  34	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t1-green.log
  35	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t1-red.log
  36	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t2-green.log
  37	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t2-red.log
  38	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t3-green.log
  39	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t3-red.log
  40	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-cases-run.log
  41	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-check.py
  42	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-green.log
  43	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-red.log
  44	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/progress.md
  45	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/return-contract.yaml
  46	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/source.md
  47	rc=0
  48	
  49	# scope check
  50	lines=45 merged-requirements=1 design-spec=1 under-experiment-or-tasks=43 out-of-scope=0
  51	scope check: PASS
  52	
  53	$ git diff --cached --merge-base origin/integration --numstat
  54	164	0	.dev/brainstorms/20261225-140602-finding-followups-experiment/design-spec.md
  55	463	0	.dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md
  56	1	0	.dev/eval-workspaces/exp-finding-followups/.gitignore
  57	47	0	.dev/eval-workspaces/exp-finding-followups/cases.json
  58	290	0	.dev/eval-workspaces/exp-finding-followups/notes.py
  59	55	0	.dev/eval-workspaces/exp-finding-followups/schema.py
  60	464	0	.dev/eval-workspaces/exp-finding-followups/test_notes.py
  61	89	0	.dev/eval-workspaces/exp-finding-followups/test_schema.py
  62	131	0	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-145023/TASK-WF-subIssue1863Part-20261225-145023.md
  63	1	0	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-145023/artifacts/archive-undo.txt
  64	36	0	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-145023/artifacts/codegraph-grounding.md
  65	8	0	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-145023/return-contract.yaml
  66	1	0	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-145023/source.md
  67	148	0	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-153000/TASK-WF-subIssue1863Part-20261225-153000.md
  68	1	0	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-153000/artifacts/archive-undo.txt
  69	36	0	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-153000/artifacts/codegraph-grounding.md
  70	10	0	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-153000/return-contract.yaml
  71	24	0	.dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-153000/source.md
  72	148	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/TASK-WF-subIssue1863Part-20261225-160535.md
  73	9	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/codegraph.md
  74	148	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/old-plan.md
  75	31	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/plan.diff
  76	155	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/prior-findings.md
  77	251	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T1/prompt-1-1.md
  78	1	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T1/q0-head
  79	312	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T2/prompt-1-1.md
  80	1	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T2/q0-head
  81	5	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T3/notes.md
  82	926	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T3/prompt-1-1.md
  83	1	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T3/q0-head
  84	1	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/retries/T4/q0-head
  85	15	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/revision-log.md
  86	7	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t1-green.log
  87	18	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t1-red.log
  88	7	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t2-green.log
  89	18	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t2-red.log
  90	7	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t3-green.log
  91	115	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t3-red.log
  92	19	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-cases-run.log
  93	54	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-check.py
  94	7	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-green.log
  95	65	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-red.log
  96	9	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/progress.md
  97	21	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/return-contract.yaml
  98	30	0	.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/source.md
  99	rc=0
 100	
 101	# size record
 102	code and test lines (.py and .gitignore under the experiment folder) added+removed=899, plan file lines=148, share of the 2000 changed-line limit=1047
 103	size record: within the limit
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t4-evidence.log ===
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
