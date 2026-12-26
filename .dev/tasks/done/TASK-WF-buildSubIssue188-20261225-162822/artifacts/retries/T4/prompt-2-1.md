2e1aaacfd8119f9979b992553e232b52c012c865
Review one task for spec compliance.

Task brief: 
## Task 4: Add the `save` command that writes `frozen/snapshots.json`

Depends on: Task 2, Task 3

Add the command `save` to `.dev/eval-workspaces/exp-subtract-first/run.py`. It reads `frozen/cases.json`, takes the 12 scored and 2 pilot cases (design section 6, point 2: a reserve is saved only when it replaces a case, through the option `--case <id>`, which saves that one case as well), calls `cases.save` for each with the folder `.dev/eval-workspaces/exp-subtract-first/private`, and writes `.dev/eval-workspaces/exp-subtract-first/frozen/snapshots.json` with `write_json_atomic`: per case id the roles `start`, `failed` and `accepted`, each with `tree`, `sha256` and `size`. It keeps an entry already in the file when each of its archives is on disk with the recorded `sha256`; this run's entries replace or add to those (finding M6). A case with a missing snapshot is named on its own output line, gets no new entry, and makes the exit code non-zero; the other cases are still saved. Two cases may share one archive file when they share a tree id. The last output line gives the number of cases saved, the number of archive files and their total size.

Acceptance criteria:
- A test runs the command's function on a throwaway repository with a small `cases.json` and finds three roles per case in `snapshots.json`, each `sha256` equal to the hash of the file on disk.
- A test saves a reserve with `--case`, then runs a plain `save`, and finds its entry still in `snapshots.json` (finding M6).
- A test with one case whose snapshot is missing finds its name in the output, no entry for it in `snapshots.json`, entries for the other cases, and a non-zero exit code.
- `uv run python .dev/eval-workspaces/exp-subtract-first/run.py --help` lists `prepare` and `save`.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-subtract-first/run.py:1
Global constraints: 
- The rules come from `.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` (the sub-issue), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the specification: sections 5.5 and 5.9, requirements FR-1 to FR-4) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` (the design: sections 3 to 5). Read the cited section before building a task.
- New files go only under `.dev/eval-workspaces/exp-subtract-first/`, plus the one listing file of Task 6. No file under `src/` changes. No installed command, skill, agent or hook changes. No new dependency: Python standard library plus imports from this repository's package.
- No model call anywhere in this plan.
- Reuse, do not rewrite: `seeded`, `sha256_file`, `atomic_write` and `write_json_atomic` from `src/superclaude/cli/review/decide/eval/runner_env.py` (lines 181, 155, 159 and 175), imported as `from superclaude.cli.review.decide.eval.runner_env import ...`.
- Tests run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`. Use `uv` for every Python command. Each test named in a task is written first and seen to fail before the code that makes it pass.
- Tests never touch this repository's own objects: every test that needs a repository builds a small throwaway one under pytest's `tmp_path` and passes its path in.
- An "archive" in this plan is one pack file (the version-control tool's own object container), named `<40-character tree id>.pack`. Reason, measured in this checkout: every snapshot tree holds one submodule link, which a tar file cannot carry, so a tar could never restore to the recorded tree id; a tar of one snapshot is also about 1.1 GiB against about 240 MiB for a pack.
- A worker session must not run, or hide inside a script, the pack-writing command against this repository: the session guard refused it when typed (specification section 4). The real `save` run on this repository is done by the coordinator (Task 7). Running `prepare` here is allowed: it only reads ledgers and asks for object types.
- Never invent a case or a snapshot: a missing one is named in the output and left out.
- The folder `.dev/eval-workspaces/exp-subtract-first/private/` is ignored by `.gitignore:171` (`private/`); nothing under it is ever staged.
- Keep the code small: the whole experiment folder has a budget of 1,300 lines across all eight parts (specification NFR-1). This part aims at no more than 300 lines of code and 250 lines of tests.
- No value of the two open owner decisions (the pass rule and the model seats) is written anywhere in this part.
Start sha: 2e1aaacfd8119f9979b992553e232b52c012c865
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-subtract-first/run.py b/.dev/eval-workspaces/exp-subtract-first/run.py
index 0da226ce3..2aef147e0 100644
--- a/.dev/eval-workspaces/exp-subtract-first/run.py
+++ b/.dev/eval-workspaces/exp-subtract-first/run.py
@@ -4,6 +4,7 @@ from __future__ import annotations
 
 import argparse
 import csv
+import json
 import sys
 from pathlib import Path
 
@@ -11,6 +12,7 @@ import cases
 
 from superclaude.cli.review.decide.eval.runner_env import (
     atomic_write,
+    sha256_file,
     write_json_atomic,
 )
 
@@ -60,12 +62,45 @@ def prepare(root: Path = cases.ROOT, frozen: Path = HERE / "frozen", snapshot_li
     return 0
 
 
+def save(root: Path = cases.ROOT, frozen: Path = HERE / "frozen", private: Path = HERE / "private",
+         extra: list[str] | None = None) -> int:
+    """Save the archives of the scored and pilot cases (and of `extra`) and write `frozen/snapshots.json`."""
+    data = json.loads((frozen / "cases.json").read_text())
+    target = frozen / "snapshots.json"
+
+    def on_disk(entry: dict) -> bool:
+        path = private / "archives" / f"{entry['tree']}.pack"
+        return path.exists() and sha256_file(path) == entry["sha256"]
+
+    old = json.loads(target.read_text()) if target.exists() else {}
+    done = {case_id: roles for case_id, roles in old.items() if all(on_disk(e) for e in roles.values())}
+    saved = failed = 0
+    for case_id in [*data["scored"], *data["pilot"], *(extra or [])]:
+        try:
+            if case_id not in data["cases"]:
+                raise ValueError(f"no case {case_id} in {frozen / 'cases.json'}")
+            done[case_id] = cases.save(data["cases"][case_id], private, root)
+            saved += 1
+        except ValueError as err:
+            failed += 1
+            print(f"not saved: {case_id}: {err}")
+    write_json_atomic(target, done)
+    sizes = {e["tree"]: e["size"] for roles in done.values() for e in roles.values()}
+    print(f"{saved} cases saved, {len(done)} cases in snapshots.json, {len(sizes)} archive files, "
+          f"{sum(sizes.values())} bytes in total")
+    return 1 if failed else 0
+
+
 def main(argv: list[str] | None = None) -> int:
     parser = argparse.ArgumentParser(description=__doc__)
     commands = parser.add_subparsers(dest="command", required=True)
     one = commands.add_parser("prepare", help="count the eligible cases, draw the order, write frozen/cases.json")
     one.add_argument("--snapshot-list", type=Path, help=f"list of protected snapshot ids (default: {LIST})")
+    two = commands.add_parser("save", help="save the snapshot archives, write frozen/snapshots.json")
+    two.add_argument("--case", action="append", help="also save this case id (a reserve that replaces a case)")
     args = parser.parse_args(argv)
+    if args.command == "save":
+        return save(extra=args.case)
     return prepare(snapshot_list=args.snapshot_list)
 
 
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
index 5526e4e55..c7ca126d2 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
@@ -215,6 +215,7 @@ def test_damaged_archive_is_refused(repo, tmp_path):
         cases.export(pack, tree_id, tmp_path / "out")
     with pytest.raises(ValueError, match=pack.name):
         cases.save(case_of(tree_id), tmp_path / "private", repo)
+    assert not pack.exists()
 
 
 def test_archive_lacking_one_file_is_refused(repo, tmp_path):
@@ -229,3 +230,56 @@ def test_archive_lacking_one_file_is_refused(repo, tmp_path):
     pack.write_bytes(packed)
     with pytest.raises(ValueError, match=lacking):
         cases.save(case_of(tree_id), tmp_path / "private", repo)
+    assert not pack.exists()
+
+
+def frozen_for(repo, tmp_path, **change):
+    """A small cases.json: one scored, one pilot and one reserve case, each with its own three trees."""
+    rows = past(repo, 3)
+    ids = [f"{r[0]}/T1" for r in rows]
+    listed = {i: dict(zip(("package", "task", *cases.ROLES), r)) for i, r in zip(ids, rows)}
+    listed[ids[0]].update(change)
+    data = {"scored": ids[:1], "pilot": ids[1:2], "reserve": ids[2:], "cases": listed}
+    write(tmp_path / "frozen/cases.json", json.dumps(data))
+    return ids, data, tmp_path / "frozen", tmp_path / "private"
+
+
+def test_save_command_writes_keeps_and_drops_entries(repo, tmp_path, capsys):
+    ids, data, frozen, private = frozen_for(repo, tmp_path)
+    assert run.save(repo, frozen, private, [ids[2]]) == 0  # the reserve is saved only when named
+    assert run.save(repo, frozen, private) == 0  # and a plain save keeps its entry
+    got = json.loads((frozen / "snapshots.json").read_text())
+    assert sorted(got) == ids
+    for case_id in ids:
+        for role in cases.ROLES:
+            entry = got[case_id][role]
+            pack = private / "archives" / f"{entry['tree']}.pack"
+            assert entry == {"tree": data["cases"][case_id][role], "size": pack.stat().st_size,
+                             "sha256": hashlib.sha256(pack.read_bytes()).hexdigest()}
+    assert "2 cases saved" in capsys.readouterr().out.splitlines()[-1]
+    (private / "archives" / f"{got[ids[2]]['start']['tree']}.pack").unlink()
+    assert run.save(repo, frozen, private) == 0  # an entry whose archive is lost is dropped
+    assert sorted(json.loads((frozen / "snapshots.json").read_text())) == ids[:2]
+
+
+def test_save_command_names_a_missing_snapshot(repo, tmp_path, capsys):
+    ids, _, frozen, private = frozen_for(repo, tmp_path, failed="0" * 39 + "1")
+    assert run.save(repo, frozen, private) != 0
+    assert any(line.startswith(f"not saved: {ids[0]}") for line in capsys.readouterr().out.splitlines())
+    assert list(json.loads((frozen / "snapshots.json").read_text())) == [ids[1]]
+
+
+def test_save_command_keeps_an_entry_whose_snapshot_left_the_repository(repo, tmp_path):
+    ids, data, frozen, private = frozen_for(repo, tmp_path)
+    assert run.save(repo, frozen, private) == 0
+    before = (frozen / "snapshots.json").read_text()
+    lost = data["cases"][ids[0]]["start"]
+    (repo / ".git/objects" / lost[:2] / lost[2:]).unlink()  # the archives stay on disk
+    assert run.save(repo, frozen, private) != 0
+    assert (frozen / "snapshots.json").read_text() == before
+
+
+def test_help_lists_the_commands(capsys):
+    with pytest.raises(SystemExit):
+        run.main(["--help"])
+    assert {"prepare", "save"} <= set(capsys.readouterr().out.split())
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/additions.md b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/additions.md
new file mode 100644
index 000000000..3380664b1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/additions.md
@@ -0,0 +1,15 @@
+# Additions to the build that the plan text does not name
+
+## In plain words
+
+Background: the plan for sub-issue 1886 was approved as written. During the build a few small things were added without changing the plan text. This file lists them so that a reader of the plan knows why the code holds them.
+What each answer does: No answer needed.
+Risks: items 1 and 2 are tests only. Items 3 and 5 change what a command writes or prints (`prepare` always writes the key `left_out`; `save` prints a `not saved:` line and exits non-zero for an unknown `--case` id). Item 4 changes how `census` asks for object types, not its result. No other risk is known.
+
+## The additions
+
+1. Task 4, test of a lost archive. The coordinator's approval of the plan (message msg_aecd160a28a1, 2026-12-25) said: "The medium follow-up of the final review (no test that save drops an old entry whose archive is lost): add that one test in the build if it fits in Task 4 without changing the plan text, and record it as an addition in the artifacts folder". It fits: the last three lines of `test_save_command_writes_keeps_and_drops_entries` in `.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py` delete one archive of the reserve case, run `save` again and find the reserve's entry gone from `snapshots.json`.
+2. Task 4, two extra checks in Task 3's tests. The Task 3 review noted (finding F1.1 in `./artifacts/retries/T3/notes.md`) that the tests did not check that a refused archive is removed. `test_damaged_archive_is_refused` and `test_archive_lacking_one_file_is_refused` now each end with `assert not pack.exists()`.
+3. Task 2, key `left_out`. The same approval said: "The missing key left_out in the key list: write it as an empty list when nothing is left out and say so in the pull request text." `prepare` always writes `left_out`, as an empty list when nothing is left out.
+4. Task 2, one call for all object types. `census` asks for the type of every snapshot id in one call (`kinds` in `cases.py`) instead of one call per id. The results are the same; the same function serves the archive proof of Task 3.
+5. Task 4, an unknown `--case` id. `save --case <id>` with an id that is not in `cases.json` prints a `not saved:` line for it and exits non-zero, like a missing snapshot.
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-green.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-green.log
new file mode 100644
index 000000000..fd431d525
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-green.log
@@ -0,0 +1,2 @@
+................                                                         [100%]
+16 passed in 3.27s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-help.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-help.log
new file mode 100644
index 000000000..cc04db9ca
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-help.log
@@ -0,0 +1,14 @@
+usage: run.py [-h] {prepare,save} ...
+
+Commands of the "remove first" experiment (issue 1670). No command here calls
+a model.
+
+positional arguments:
+  {prepare,save}
+    prepare       count the eligible cases, draw the order, write
+                  frozen/cases.json
+    save          save the snapshot archives, write frozen/snapshots.json
+
+options:
+  -h, --help      show this help message and exit
+exit=0
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-red-2.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-red-2.log
new file mode 100644
index 000000000..5616676df
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-red-2.log
@@ -0,0 +1,22 @@
+..............F.                                                         [100%]
+=================================== FAILURES ===================================
+_____ test_save_command_keeps_an_entry_whose_snapshot_left_the_repository ______
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:279: in test_save_command_keeps_an_entry_whose_snapshot_left_the_repository
+    assert (frozen / "snapshots.json").read_text() == before
+E   assert '{\n  "PKG-01...  }\n  }\n}\n' == '{\n  "PKG-00...  }\n  }\n}\n'
+E     
+E       {
+E     -   "PKG-00/T1": {
+E     ?         ^
+E     +   "PKG-01/T1": {
+E     ?         ^
+E           "accepted": {...
+E     
+E     ...Full output truncated, use '-vv' to show
+----------------------------- Captured stdout call -----------------------------
+2 cases saved, 2 cases in snapshots.json, 6 archive files, 504 bytes in total
+not saved: PKG-00/T1: case PKG-00/T1: the start snapshot ede7b04873d1f897e909e499ef8f6b5b19386a48 is not a tree in /tmp/pytest-of-coder/pytest-1371/test_save_command_keeps_an_ent0/repo (missing); nothing written for this case
+1 cases saved, 1 cases in snapshots.json, 3 archive files, 252 bytes in total
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_save_command_keeps_an_entry_whose_snapshot_left_the_repository
+1 failed, 15 passed in 3.70s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-red.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-red.log
new file mode 100644
index 000000000..fae1d9670
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-red.log
@@ -0,0 +1,24 @@
+............FFF                                                          [100%]
+=================================== FAILURES ===================================
+_______________ test_save_command_writes_keeps_and_drops_entries _______________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:249: in test_save_command_writes_keeps_and_drops_entries
+    assert run.save(repo, frozen, private, [ids[2]]) == 0  # the reserve is saved only when named
+           ^^^^^^^^
+E   AttributeError: module 'run' has no attribute 'save'
+__________________ test_save_command_names_a_missing_snapshot __________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:267: in test_save_command_names_a_missing_snapshot
+    assert run.save(repo, frozen, private) != 0
+           ^^^^^^^^
+E   AttributeError: module 'run' has no attribute 'save'
+_________________________ test_help_lists_the_commands _________________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:275: in test_help_lists_the_commands
+    assert {"prepare", "save"} <= set(capsys.readouterr().out.split())
+E   assert {'prepare', 'save'} <= {'"remove', '...'1670).', ...}
+E     
+E     Extra items in the left set:
+E     'save'
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_save_command_writes_keeps_and_drops_entries
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_save_command_names_a_missing_snapshot
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_help_lists_the_commands
+3 failed, 12 passed in 2.58s

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/eval-workspaces/exp-subtract-first/run.py b/.dev/eval-workspaces/exp-subtract-first/run.py
index 790dfe74a..2aef147e0 100644
--- a/.dev/eval-workspaces/exp-subtract-first/run.py
+++ b/.dev/eval-workspaces/exp-subtract-first/run.py
@@ -82,7 +82,6 @@ def save(root: Path = cases.ROOT, frozen: Path = HERE / "frozen", private: Path
             done[case_id] = cases.save(data["cases"][case_id], private, root)
             saved += 1
         except ValueError as err:
-            done.pop(case_id, None)
             failed += 1
             print(f"not saved: {case_id}: {err}")
     write_json_atomic(target, done)
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
index a210c2654..c7ca126d2 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
@@ -269,6 +269,16 @@ def test_save_command_names_a_missing_snapshot(repo, tmp_path, capsys):
     assert list(json.loads((frozen / "snapshots.json").read_text())) == [ids[1]]
 
 
+def test_save_command_keeps_an_entry_whose_snapshot_left_the_repository(repo, tmp_path):
+    ids, data, frozen, private = frozen_for(repo, tmp_path)
+    assert run.save(repo, frozen, private) == 0
+    before = (frozen / "snapshots.json").read_text()
+    lost = data["cases"][ids[0]]["start"]
+    (repo / ".git/objects" / lost[:2] / lost[2:]).unlink()  # the archives stay on disk
+    assert run.save(repo, frozen, private) != 0
+    assert (frozen / "snapshots.json").read_text() == before
+
+
 def test_help_lists_the_commands(capsys):
     with pytest.raises(SystemExit):
         run.main(["--help"])
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/additions.md b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/additions.md
index b582be494..3380664b1 100644
--- a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/additions.md
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/additions.md
@@ -4,7 +4,7 @@
 
 Background: the plan for sub-issue 1886 was approved as written. During the build a few small things were added without changing the plan text. This file lists them so that a reader of the plan knows why the code holds them.
 What each answer does: No answer needed.
-Risks: none known; each addition is a test or a check, and none changes what a command writes.
+Risks: items 1 and 2 are tests only. Items 3 and 5 change what a command writes or prints (`prepare` always writes the key `left_out`; `save` prints a `not saved:` line and exits non-zero for an unknown `--case` id). Item 4 changes how `census` asks for object types, not its result. No other risk is known.
 
 ## The additions
 
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-green.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-green.log
index 668090938..fd431d525 100644
--- a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-green.log
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-green.log
@@ -1,2 +1,2 @@
-...............                                                          [100%]
-15 passed in 3.18s
+................                                                         [100%]
+16 passed in 3.27s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-red-2.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-red-2.log
new file mode 100644
index 000000000..5616676df
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t4-red-2.log
@@ -0,0 +1,22 @@
+..............F.                                                         [100%]
+=================================== FAILURES ===================================
+_____ test_save_command_keeps_an_entry_whose_snapshot_left_the_repository ______
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:279: in test_save_command_keeps_an_entry_whose_snapshot_left_the_repository
+    assert (frozen / "snapshots.json").read_text() == before
+E   assert '{\n  "PKG-01...  }\n  }\n}\n' == '{\n  "PKG-00...  }\n  }\n}\n'
+E     
+E       {
+E     -   "PKG-00/T1": {
+E     ?         ^
+E     +   "PKG-01/T1": {
+E     ?         ^
+E           "accepted": {...
+E     
+E     ...Full output truncated, use '-vv' to show
+----------------------------- Captured stdout call -----------------------------
+2 cases saved, 2 cases in snapshots.json, 6 archive files, 504 bytes in total
+not saved: PKG-00/T1: case PKG-00/T1: the start snapshot ede7b04873d1f897e909e499ef8f6b5b19386a48 is not a tree in /tmp/pytest-of-coder/pytest-1371/test_save_command_keeps_an_ent0/repo (missing); nothing written for this case
+1 cases saved, 1 cases in snapshots.json, 3 archive files, 252 bytes in total
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_save_command_keeps_an_entry_whose_snapshot_left_the_repository
+1 failed, 15 passed in 3.70s
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-subtract-first/run.py:85 anchor="It keeps an entry already in the file when each of its archives is on disk with the recorded `sha256`" chk=amiss:n,false:n,harm:n,constraint:y family=kept-entry-dropped fix=delete the `done.pop(case_id, None)` line so a failed case only gets no new entry, and add a test that saves a case, makes its snapshot unreadable in the repository with the archives intact, runs `save` again and still finds the old entry covers="A case with a missing snapshot is named on its own output line, gets no new entry" first=A1 origin=new: When this run fails to save a case, line 85 also removes that case's old entry, although line 76 had just confirmed its archives are on disk with the recorded hashes. `cases.save` refuses a case whose tree is no longer in the repository before it looks at the archive (`.dev/eval-workspaces/exp-subtract-first/cases.py:139`). So a later `save` in a checkout where a snapshot has been pruned deletes valid entries of scored cases from `snapshots.json`. The task text says such an entry is kept and the failed case gets "no new entry". No test covers this path.
F1.2 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/additions.md:7 anchor=.dev/eval-workspaces/exp-subtract-first/run.py:56 chk=amiss:n,false:y,harm:n,constraint:n family=additions-note-wording fix=reword the Risks line to say which additions are tests and which change output (the `left_out` key written as an empty list, the `not saved:` line for an unknown `--case` id, the single type lookup) first=A1 origin=new: The Risks line says "each addition is a test or a check, and none changes what a command writes". Items 3, 4 and 5 of the same file are not tests or checks: item 3 makes `prepare` always write `left_out` (run.py:56), and item 5 adds an output line and a non-zero exit (run.py:81). This is a wording fault in a side note; no code or acceptance check rests on it.
Saved-probe re-check hit locations (may be empty): none: both saved probe searches return no hit in the current files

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
