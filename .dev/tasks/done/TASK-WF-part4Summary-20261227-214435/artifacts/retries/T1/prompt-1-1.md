79878dd9ddc5138b7e62fa0608ac9f31709b5e89
Review one task for spec compliance.

Task brief: ## Task 1: Replace state files atomically

Add `atomic_file.py` with `write_text(path, text)`: the bytes are written to a new file inside a private temporary folder beside the target, an existing regular target's mode is kept, a new file or a symlinked target gets the mode the umask allows (the link's target is never read for its mode, F4), and `Path.replace` puts it in place. Three exceptions (F5, N1): a read-only regular file is not replaced but raises `PermissionError`, as a plain write does today; a target that, after following links, is not a regular file is written in place and never replaced; a path under `/dev` or `/proc` is written in place, whatever it links to (N1). Use it for the in-place writers: the input file and active-run pointer in `estimate_filter.py`, the output of `merge_related_issues.py`, the outputs of `build_shortlist.py` and `fetch_candidates.py`, `write_out` in `issue_prepare.py` and `write_json` in `eval_allowed_files.py`, whose `SKILL_FILES` gains `scripts/atomic_file.py` (F2). Add the script's row to the files table of `SKILL.md` (R1:N1). Each of these scripts finds its sibling as `jev_trial.py` does, by putting its own folder on `sys.path`. `build_shortlist.py` looks every flagged number up before it deletes the old group files. On a write error, `estimate_filter.py` deletes `input.md` only when this run wrote it (R2:F5). The atomic writers that already have their own mode rules (`issue_criteria.py`, `precedent_lookup.py`, `issue_allowed_files.py`, `estimate_lookup.py`, `orca_worktree.py`, `jev_trial.py`) are not changed (C-0856).

Acceptance criteria:
- A failed replace leaves the old file whole and no temporary file; an existing file keeps its mode and a new one follows the umask; a symlink to a regular file at the target is replaced, not written through, and the new file follows the umask (F4).
- Tested (F5): a read-only regular file is left as it was and raises `PermissionError`; a target that, after following links, is not a regular file is written in place and not replaced; so is `/proc/self/fd/<n>` of an open temporary file (N1).
- A flagged number with no record leaves the old group files in place. A failed input write on a second run with the same run id leaves the old `input.md` (R2:F5). These tests fail without the change.
- Every writer this task changes has a test that records the helper call, or fails it, and so fails without the change: the estimate input and active-run pointer, the merge output, the shortlist and group files, the index files and `candidates.json`, `write_out` and `write_json` (F2).
- Each changed script still runs as a file and loads from a test by path: `uv run pytest tests/skills -q -k "shortlist or fetch_candidates or merge_related or estimate_filter or issue_prepare or allowed_files or jev"` passes.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py:520


AC ids in order:
T1.AC1: A failed replace leaves the old file whole and no temporary file; an existing file keeps its mode and a new one follows the umask; a symlink to a regular file at the target is replaced, not written through, and the new file follows the umask (F4).
T1.AC2: Tested (F5): a read-only regular file is left as it was and raises `PermissionError`; a target that, after following links, is not a regular file is written in place and not replaced; so is `/proc/self/fd/<n>` of an open temporary file (N1).
T1.AC3: A flagged number with no record leaves the old group files in place. A failed input write on a second run with the same run id leaves the old `input.md` (R2:F5). These tests fail without the change.
T1.AC4: Every writer this task changes has a test that records the helper call, or fails it, and so fails without the change: the estimate input and active-run pointer, the merge output, the shortlist and group files, the index files and `candidates.json`, `write_out` and `write_json` (F2).
T1.AC5: Each changed script still runs as a file and loads from a test by path: `uv run pytest tests/skills -q -k "shortlist or fetch_candidates or merge_related or estimate_filter or issue_prepare or allowed_files or jev"` passes.
T1.AC6: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py:520

Coordinator instruction given during the build; it overrides the task text where they differ: [coordinator] Part 4 approved; the exact line is in your orchestration messages. In the build: a link pointing to nothing is replaced. The task is still yours.
Global constraints: 

- One pull request for this part; no follow-up issues.
- Not a task (F7): after `/sc:implement` and the checks, commit the change, fill the `<commit>` slots, and open the pull request with `/sc:pr-submit --monitor 3` against `integration` with `--repo IronbellyOrg/IronClaude`.
- Do not weaken any guard or check. Do not edit an existing test to make a change pass, except to add cases, and to raise the frozen-file count in `test_allowed_files_eval.py` from 7 to 8 (F2).
- `issue_criteria.py`, `precedent_lookup.py` and `origin_repo.py` stay on the standard library only: they import no sibling script.
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Do not run the formatter on `eval_allowed_files.py`. Do not edit `refs/estimate.md`.
- Change no stop code, output key or command line of a script unless its task says so.
- Scripts named below are under `src/superclaude/skills/sc-issue-protocol/scripts/`.


Start sha: 79878dd9ddc5138b7e62fa0608ac9f31709b5e89
Diff against the start snapshot: 
(repository root /home/coder/workspaces/worktrees/IronClaude/issue-1777)
diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 44a9f1ddf5..42e0c766a5 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -33,6 +33,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the te
 | `refs/prepare.md` | claim Wave 3b and create step 6b, only with `--prepare`: the helper call, the output lines, the consent line, the return-contract values, the repeat and partial-failure rules and what is never written |
 | `refs/estimate.md` | claim Wave 4, the estimate job (phase 3, adoption): the definitions of subsystem, complexity and time basis, the summary-line channel rules, the Phases and Shadow records sections and the machine-read constants block |
 | `refs/allowed-files.md` | claim Wave 4: the finder's job text, the five categories, the reply table and the exception rule; also the prompt of the allowed-files eval |
+| `scripts/atomic_file.py` | no step of its own: the other scripts import it to replace a file in one step, so a crash leaves the old file whole |
 | `scripts/origin_repo.py` | Wave 0 of both modes: prints `owner/repo` from `origin`; with `--claim` also checks the claim argument against it |
 | `scripts/estimate_lookup.py` | claim Wave 4, the estimate job: `validate-breakdown --in <run output>` checks the estimate agent's pieces and totals them exactly (JSON `{valid, pieces, total, cause}`); later subcommands are added here |
 | `scripts/estimate_filter.py` | claim Wave 4, the estimate job, before the estimate agent is spawned: writes `<D>/estimate/<run-id>/input.md` (title, body and non-marked comments with the complexity, effort, size and hours lines masked, plus the merged pull requests and commits of `scout.md` without the first guesses) and the active-run pointer `.dev/estimate-active-run.json`; JSON `{status, input, output, kept_lines, masked_lines, dropped_comments, pointer, replaced_pointer}` |
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/atomic_file.py b/src/superclaude/skills/sc-issue-protocol/scripts/atomic_file.py
new file mode 100644
index 0000000000..993e279157
--- /dev/null
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/atomic_file.py
@@ -0,0 +1,44 @@
+"""Replace a file in one step, so a crash never leaves half of it (issue 1777).
+
+Standard library only; the scripts of this folder import it as a sibling.
+"""
+
+from __future__ import annotations
+
+import errno
+import os
+import stat
+import tempfile
+from pathlib import Path
+
+
+def write_text(path: str | Path, text: str) -> None:
+    """Write ``text`` (UTF-8) to ``path``.
+
+    A new file, or one put where a link was, gets the mode the umask allows; an
+    existing regular file keeps its mode, and a read-only one raises
+    ``PermissionError``. A device, a pipe or any path under ``/dev`` or ``/proc``
+    is written in place and never replaced.
+    """
+    target = Path(path)
+    data = text.encode("utf-8")
+    try:
+        info = target.stat()
+    except FileNotFoundError:
+        info = None
+    if Path(os.path.abspath(target)).parts[1:2] in (("dev",), ("proc",)) or (
+        info is not None and not stat.S_ISREG(info.st_mode)
+    ):
+        target.write_bytes(data)  # a folder raises here, as it always did
+        return
+    mode = None
+    if info is not None and not target.is_symlink():
+        mode = stat.S_IMODE(info.st_mode)
+        if not mode & 0o222:
+            raise PermissionError(errno.EACCES, "the file is read-only", str(target))
+    with tempfile.TemporaryDirectory(dir=target.parent, prefix=".atomic-") as folder:
+        temp = Path(folder) / "new"
+        temp.write_bytes(data)
+        if mode is not None:
+            temp.chmod(mode)
+        temp.replace(target)
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py b/src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py
index 4cddd66974..b03f87b1c2 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py
@@ -32,6 +32,10 @@ import re
 import sys
 from pathlib import Path
 
+sys.path.insert(0, str(Path(__file__).resolve().parent))
+
+import atomic_file  # noqa: E402
+
 GROUP_SIZE = 6
 WRAP = 1000
 _INDEX_LINE = re.compile(r"#(\d+) \[")
@@ -138,17 +142,17 @@ def build(out_dir: Path) -> tuple[list[str], dict]:
     counts = {"parts": len(indexes), "flagged": len(flagged), "groups": 0}
     if problems:
         return problems, counts
+    ordered = [by_number[n] for n in sorted(flagged)]  # before anything is deleted
     for old in [*out_dir.glob("group-*.json"), *out_dir.glob("group-*.md")]:
         old.unlink()
-    ordered = [by_number[n] for n in sorted(flagged)]
     shortlist = [
         {"number": r["number"], "id": r["id"], "state": r["state"]} for r in ordered
     ]
-    (out_dir / "shortlist.json").write_text(json.dumps(shortlist), encoding="utf-8")
+    atomic_file.write_text(out_dir / "shortlist.json", json.dumps(shortlist))
     groups = [ordered[i : i + GROUP_SIZE] for i in range(0, len(ordered), GROUP_SIZE)]
     for g, group in enumerate(groups, start=1):
-        (out_dir / f"group-{g}.json").write_text(json.dumps(group), encoding="utf-8")
-        (out_dir / f"group-{g}.md").write_text(group_text(g, group), encoding="utf-8")
+        atomic_file.write_text(out_dir / f"group-{g}.json", json.dumps(group))
+        atomic_file.write_text(out_dir / f"group-{g}.md", group_text(g, group))
     counts["groups"] = len(groups)
     return problems, counts
 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py
index c8a90ca267..de28a291c2 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py
@@ -111,6 +111,10 @@ import re
 import sys
 from pathlib import Path
 
+sys.path.insert(0, str(Path(__file__).resolve().parent))
+
+import atomic_file  # noqa: E402
+
 MASK_TEXT = "[masked line]"
 CLAIM_MARKER = "<!-- sc:issue:claim -->"
 ACCURACY_MARKER = "<!-- sc:issue:accuracy-check -->"
@@ -515,15 +519,18 @@ def execute(args: argparse.Namespace) -> dict:
         "definitions": str(definitions),
         "root": str(root),
     }
+    wrote_input = False
     try:
         run_folder.mkdir(parents=True, exist_ok=True)
-        input_path.write_bytes(text.encode("utf-8"))
+        atomic_file.write_text(input_path, text)
+        wrote_input = True
         pointer.parent.mkdir(parents=True, exist_ok=True)
-        pointer.write_bytes(
-            (json.dumps(record, indent=2, sort_keys=True) + "\n").encode("utf-8")
+        atomic_file.write_text(
+            pointer, json.dumps(record, indent=2, sort_keys=True) + "\n"
         )
     except OSError as error:
-        input_path.unlink(missing_ok=True)
+        if wrote_input:  # an earlier run's input stays when this one wrote nothing
+            input_path.unlink(missing_ok=True)
         return _failed(f"cannot write {error.filename}: {error.strerror or error}")
     return {
         "status": "ok",
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
index 6136490d52..f73f40eaa7 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
@@ -93,6 +93,7 @@ SKILL_DIR = SCRIPT_DIR.parent
 if str(SCRIPT_DIR) not in sys.path:
     sys.path.insert(0, str(SCRIPT_DIR))
 
+import atomic_file  # noqa: E402
 from issue_allowed_files import CATEGORIES, ListError, parse_list  # noqa: E402
 
 INPUT_FILES = ("cases.json", "models.json", "prices.json", "rule.json")
@@ -100,6 +101,7 @@ SKILL_FILES = (
     "refs/allowed-files.md",
     "scripts/issue_allowed_files.py",
     "scripts/eval_allowed_files.py",
+    "scripts/atomic_file.py",
 )
 COPY_PIN = ("copy", "byte-copy-pin")
 STAGES = ("inputs", "gold")
@@ -129,8 +131,8 @@ def sha256_file(path: Path) -> str:
 
 def write_json(path: Path, data: object) -> None:
     path.parent.mkdir(parents=True, exist_ok=True)
-    path.write_text(
-        json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
+    atomic_file.write_text(
+        path, json.dumps(data, indent=2, ensure_ascii=False) + "\n"
     )
 
 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py b/src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py
index 30a6376982..65caf02f74 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py
@@ -40,6 +40,10 @@ import subprocess
 import sys
 from pathlib import Path
 
+sys.path.insert(0, str(Path(__file__).resolve().parent))
+
+import atomic_file  # noqa: E402
+
 PART_SIZE = 100
 SUMMARY_CHARS = 500
 MAX_NAMES = 8
@@ -157,7 +161,7 @@ def write_parts(records: list[dict], out_dir: Path) -> int:
     parts = [ordered[i : i + PART_SIZE] for i in range(0, len(ordered), PART_SIZE)]
     for k, part in enumerate(parts, start=1):
         text = "\n".join(index_line(r) for r in part) + "\n"
-        (out_dir / f"index-{k}.txt").write_text(text, encoding="utf-8")
+        atomic_file.write_text(out_dir / f"index-{k}.txt", text)
     return len(parts)
 
 
@@ -185,7 +189,7 @@ def main(argv: list[str] | None = None) -> int:
         return 1
     records, skipped = result
     try:
-        (out_dir / "candidates.json").write_text(json.dumps(records), encoding="utf-8")
+        atomic_file.write_text(out_dir / "candidates.json", json.dumps(records))
         parts = write_parts(records, out_dir)
     except OSError as err:
         _fail(f"cannot write the output files: {err.strerror or err}")
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
index 54ab8bbaf2..8c0ecfd249 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
@@ -71,6 +71,10 @@ from datetime import date, datetime, timedelta, timezone
 from pathlib import Path
 from typing import NamedTuple
 
+sys.path.insert(0, str(Path(__file__).resolve().parent))
+
+import atomic_file  # noqa: E402
+
 STATUS_WORDS = {
     "backlog": "Backlog",
     "research": "Research",
@@ -1496,8 +1500,8 @@ def read_status(ctx: Context) -> str:
 def write_out(path: str, report: Report, repo: str, issue: int) -> None:
     target = Path(path)
     target.parent.mkdir(parents=True, exist_ok=True)
-    target.write_text(
-        json.dumps(report.as_json(repo, issue), indent=2) + "\n", encoding="utf-8"
+    atomic_file.write_text(
+        target, json.dumps(report.as_json(repo, issue), indent=2) + "\n"
     )
 
 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py b/src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py
index 6ab20d5b0e..77776c2287 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py
@@ -48,6 +48,10 @@ import re
 import sys
 from pathlib import Path
 
+sys.path.insert(0, str(Path(__file__).resolve().parent))
+
+import atomic_file  # noqa: E402
+
 HEADER = (
     "| Issue | Kind | Why | Evidence in the new description "
     "| Evidence in the existing issue |"
@@ -204,7 +208,7 @@ def main(argv: list[str] | None = None) -> int:
         for line in problems:
             print(line)
         return 1
-    Path(args.out).write_text(text, encoding="utf-8")
+    atomic_file.write_text(args.out, text)
     print(f"related issues: {len(shortlist)} rulings merged")
     return 0
 
diff --git a/tests/skills/test_allowed_files_eval.py b/tests/skills/test_allowed_files_eval.py
index b01db0112a..c114d54783 100644
--- a/tests/skills/test_allowed_files_eval.py
+++ b/tests/skills/test_allowed_files_eval.py
@@ -281,7 +281,7 @@ def test_freeze_then_verify_passes_and_lists_every_hashed_input(tmp_path):
     work, skill = make_work(tmp_path)
     manifest = ev.freeze(work, "inputs", skill)
     assert sorted(manifest["inputs"]["files"]) == sorted(FROZEN_INPUTS)
-    assert ev.verify(work, "inputs", skill) == 7
+    assert ev.verify(work, "inputs", skill) == 8
     ev.freeze(work, "gold", skill)
     assert ev.verify(work, "gold", skill) == 1
     assert sorted(json.loads((work / "manifest.json").read_text())) == [
diff --git a/tests/skills/test_issue_atomic_file.py b/tests/skills/test_issue_atomic_file.py
new file mode 100644
index 0000000000..d3e69cb097
--- /dev/null
+++ b/tests/skills/test_issue_atomic_file.py
@@ -0,0 +1,205 @@
+"""``atomic_file.write_text`` and the writers that use it (issue 1777, part 4)."""
+
+from __future__ import annotations
+
+import importlib.util
+import json
+import os
+import sys
+from pathlib import Path
+
+import pytest
+
+SCRIPTS = (
+    Path(__file__).resolve().parents[2]
+    / "src/superclaude/skills/sc-issue-protocol/scripts"
+)
+sys.path.insert(0, str(SCRIPTS))
+
+import atomic_file  # noqa: E402
+
+
+def load(name: str):
+    spec = importlib.util.spec_from_file_location(
+        f"_atomic_{name}", SCRIPTS / f"{name}.py"
+    )
+    module = importlib.util.module_from_spec(spec)
+    sys.modules[spec.name] = module  # dataclasses look their module up
+    spec.loader.exec_module(module)
+    return module
+
+
+@pytest.fixture
+def umask_022():
+    previous = os.umask(0o022)
+    yield
+    os.umask(previous)
+
+
+@pytest.fixture
+def written(monkeypatch):
+    """The paths handed to the helper, which still writes them."""
+    paths: list[Path] = []
+    real = atomic_file.write_text
+
+    def record(path, text):
+        paths.append(Path(path))
+        real(path, text)
+
+    monkeypatch.setattr(atomic_file, "write_text", record)
+    return paths
+
+
+def mode(path: Path) -> int:
+    return path.stat().st_mode & 0o777
+
+
+# --- the helper -------------------------------------------------------------------
+
+
+def test_new_and_existing_files(tmp_path, umask_022):
+    target = tmp_path / "out"
+    atomic_file.write_text(target, "one\n")
+    assert (target.read_text(), mode(target)) == ("one\n", 0o644)
+    target.chmod(0o640)
+    atomic_file.write_text(target, "two\n")
+    assert (target.read_text(), mode(target)) == ("two\n", 0o640)
+    assert list(tmp_path.iterdir()) == [target]
+
+
+def test_a_failed_replace_keeps_the_old_file_and_leaves_nothing(tmp_path, monkeypatch):
+    target = tmp_path / "out"
+    target.write_text("old")
+
+    def fail(self, other):
+        raise OSError("no replace")
+
+    monkeypatch.setattr(Path, "replace", fail)
+    with pytest.raises(OSError, match="no replace"):
+        atomic_file.write_text(target, "new")
+    assert target.read_text() == "old"
+    assert list(tmp_path.iterdir()) == [target]
+
+
+def test_a_link_to_a_file_is_replaced_and_its_mode_is_not_copied(tmp_path, umask_022):
+    other = tmp_path / "other"
+    other.write_text("untouched")
+    other.chmod(0o600)
+    link = tmp_path / "link"
+    link.symlink_to(other)
+    atomic_file.write_text(link, "new")
+    assert not link.is_symlink() and link.read_text() == "new"
+    assert mode(link) == 0o644
+    assert other.read_text() == "untouched"
+
+
+def test_a_link_pointing_to_nothing_is_replaced(tmp_path, umask_022):
+    link = tmp_path / "link"
+    link.symlink_to(tmp_path / "missing")
+    atomic_file.write_text(link, "new")
+    assert not link.is_symlink() and link.read_text() == "new"
+    assert mode(link) == 0o644
+    assert not (tmp_path / "missing").exists()
+
+
+def test_a_read_only_file_is_left_as_it_was(tmp_path):
+    target = tmp_path / "out"
+    target.write_text("old")
+    target.chmod(0o444)
+    with pytest.raises(PermissionError):
+        atomic_file.write_text(target, "new")
+    assert (target.read_text(), mode(target)) == ("old", 0o444)
+
+
+def test_a_pipe_is_written_in_place(tmp_path):
+    pipe = tmp_path / "pipe"
+    os.mkfifo(pipe)
+    reader = os.open(pipe, os.O_RDONLY | os.O_NONBLOCK)
+    try:
+        atomic_file.write_text(pipe, "through")
+        assert os.read(reader, 100) == b"through"
+    finally:
+        os.close(reader)
+    assert pipe.is_fifo()
+
+
+@pytest.mark.skipif(not Path("/proc/self/fd").is_dir(), reason="Linux only")
+def test_a_path_under_proc_is_written_in_place(tmp_path):
+    target = tmp_path / "open"
+    with target.open("w+b") as stream:
+        atomic_file.write_text(f"/proc/self/fd/{stream.fileno()}", "seen")
+        assert stream.read() == b"seen"
+    assert list(tmp_path.iterdir()) == [target]
+
+
+# --- every writer uses it ---------------------------------------------------------
+
+
+def test_the_estimate_input_and_pointer(tmp_path, written):
+    module = load("estimate_filter")
+    (tmp_path / "issue.json").write_text(json.dumps({"title": "t", "body": "b"}))
+    (tmp_path / "scout.md").write_text("# scout\n")
+    argv = ["--issue", str(tmp_path / "issue.json"), "--run", "r1"]
+    argv += ["--scout", str(tmp_path / "scout.md"), "--root", str(tmp_path)]
+    argv += ["--claim-folder", str(tmp_path / "claim")]
+    assert module.main(argv) == 0
+    assert [p.name for p in written] == ["input.md", Path(module.POINTER_NAME).name]
+
+    input_path = tmp_path / "claim/estimate/r1/input.md"
+    old = input_path.read_bytes()
+    (tmp_path / "issue.json").write_text(json.dumps({"title": "changed", "body": "b"}))
+    written.clear()
+
+    def fail(path, text):
+        raise OSError(28, "no space", str(path))
+
+    module.atomic_file.write_text = fail  # undone by the ``written`` fixture
+    module.main(argv)
+    assert input_path.read_bytes() == old
+
+
+def test_the_merge_output(tmp_path, written):
+    module = load("merge_related_issues")
+    (tmp_path / "shortlist.json").write_text("[]")
+    out = tmp_path / "related-issues.md"
+    argv = ["--shortlist", str(tmp_path / "shortlist.json"), "--out", str(out)]
+    assert module.main(argv) == 0
+    assert written == [out]
+
+
+def test_the_shortlist_and_group_files(tmp_path, written):
+    module = load("build_shortlist")
+    record = {"number": 1, "id": "I_1", "state": "OPEN"}
+    record.update(title="t", url="u", body="b")
+    (tmp_path / "candidates.json").write_text(json.dumps([record]))
+    (tmp_path / "index-1.txt").write_text("#1 [OPEN] t :: b\n")
+    (tmp_path / "screen-1.md").write_text("#1\n")
+    problems, _ = module.build(tmp_path)
+    assert problems == []
+    assert [p.name for p in written] == ["shortlist.json", "group-1.json", "group-1.md"]
+
+    (tmp_path / "candidates.json").write_text("[]")
+    with pytest.raises(KeyError):
+        module.build(tmp_path)
+    assert (tmp_path / "group-1.json").is_file()
+
+
+def test_the_index_files_and_candidates(tmp_path, written, monkeypatch):
+    module = load("fetch_candidates")
+    record = {"number": 1, "state": "OPEN", "title": "t", "body": "b"}
+    monkeypatch.setattr(module, "read_issues", lambda repo: ([record], 0))
+    assert module.main(["--repo", "Acme/widgets", "--out", str(tmp_path)]) == 0
+    assert [p.name for p in written] == ["candidates.json", "index-1.txt"]
+
+
+def test_the_prepare_json_out(tmp_path, written):
+    module = load("issue_prepare")
+    module.write_out(str(tmp_path / "out.json"), module.Report(), "Acme/widgets", 1)
+    assert written == [tmp_path / "out.json"]
+
+
+def test_the_eval_json_writer(tmp_path, written):
+    module = load("eval_allowed_files")
+    module.write_json(tmp_path / "gold.json", {"a": 1})
+    assert written == [tmp_path / "gold.json"]
+    assert "scripts/atomic_file.py" in module.SKILL_FILES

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
