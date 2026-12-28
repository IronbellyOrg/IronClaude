7908f4d01741d1ec4a573a86e24eb8a92ed119c5
Review one task for spec compliance.

Task brief: ## Task 2: Fix the time limit, the private index and the moved submodule

Depends on: Task 1

In `src/superclaude/skills/sc-git-protocol/scripts/`. C-0791: in `GitRunner.run` of `vcs_plan.py`, give the calls that read the whole tree (`add` and `read-tree` and `write-tree` in a private index, `status`, `ls-tree` and `ls-files`) a 120 second limit and keep 10 seconds for every other call. The 120 seconds apply only when the caller passed no limit; a limit the caller passed applies to every call. A call that timed out says `timeout` in the `LookupFailed` text instead of only exit 124, at every place that builds that text for such a call (`_read` of `vcs.py`; `_read`, the private-index tree builder and `_snapshot` of `vcs_plan.py`). C-0792: `private_index` raises `LookupFailed` when the folder it made resolves inside the work tree, and removes that folder. C-0794: in `_status_fields` of `vcs_submodules.py`, a rename or copy record (`2`) of a submodule is skipped together with its original path; read its submodule field first (9 fields come before the path) and record it under the new path, then skip the original path; correct the comment that gives 9 fields for a `1` record (it has 8). C-0855: keep the pattern parity test; state once, in `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` outside its fenced grammar, below line 127 (a test pins that line) and without the words `halt` or `Ruling` (another test lists every line that holds them), how the three ledger readers differ in strictness (`_parse_ledger` of `archive_workspace.py`, `read_ledger` of `unattended_report.py`, and the ledger reader of `vcs_plan.py`; read each before writing), and point to that paragraph with one comment line in `vcs_plan.py` and in `unattended_report.py`, named by its installed path `~/.claude/skills/sc-implement-protocol/refs/ledger.md`. The pointer in `archive_workspace.py` is a `known note`, for the reason of Task 1.

Acceptance criteria:
- T2.AC1: New tests in `tests/vcs/` fail on the old code for: a temporary folder inside the work tree on the verify path after a commit call that exited 0 (the result is `outside-unverified` and nothing is left in the work tree), a moved submodule with changes inside, the 120 second limit of the snapshot call, and `timeout` in the failure text.
- T2.AC2: `tests/vcs/test_helper_readonly.py` passes unchanged (10 seconds for `rev-parse`, and a caller's 3 seconds kept for `read-tree`).
- T2.AC3: `tests/vcs/test_eligibility.py` and `tests/test_progress.py` pass, so the ledger patterns and the fenced grammar are unchanged.
- T2.AC4: `uv run pytest tests/skills tests/release_prep tests/vcs tests/test_progress.py -q` passes.
- T2.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:997
- T2.AC6: `./artifacts/outcomes-part4.md` has a line for C-0791, C-0792, C-0794 and C-0855.
Global constraints: - One pull request against `integration` on `IronbellyOrg/IronClaude`; its body says `Refs IronbellyOrg/IronClaude#1782`.
- Do not weaken any guard or check: the allow-list of `vcs_rules.py`, the private-index rule, the 10 second limit of the other calls, the ledger patterns and every refusal stay as strict as they are.
- Each task records one line per statement it handles in `./artifacts/outcomes-part4.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). No follow-up issues are filed. These lines go into the pull request body, where each `fixed` line also names its commit id. A security statement left open is marked `SECURITY OPEN`.
- Read the real code first. Find lines by their text, not their number.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint`, `uv run ruff format --check src/ tests/` and `make sync-dev && make verify-sync`.
Start sha: 7908f4d01741d1ec4a573a86e24eb8a92ed119c5
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-gitHelpersP4-20261227-215312/artifacts/outcomes-part4.md b/.dev/tasks/to-do/TASK-WF-gitHelpersP4-20261227-215312/artifacts/outcomes-part4.md
index b8ee3a0928..f39976cc63 100644
--- a/.dev/tasks/to-do/TASK-WF-gitHelpersP4-20261227-215312/artifacts/outcomes-part4.md
+++ b/.dev/tasks/to-do/TASK-WF-gitHelpersP4-20261227-215312/artifacts/outcomes-part4.md
@@ -2,3 +2,7 @@
 
 - C-0853: fixed for `sc-git-protocol/scripts/vcs.py` (any unexpected exception exits 69 and names its type; tests in `tests/vcs/test_contract.py`). Known note: the split's bad-encoding fix for `archive_workspace.py` is dropped, because a test holds that file unchanged; a ledger or plan that is not UTF-8 still ends in a traceback and nothing is moved. `parse_session_log.py` is unchanged: a path it cannot open (a folder, no permission) still ends in a traceback. The `models.py` part was fixed by pull request 1928.
 - C-0793: fixed. `vcs_plan.py` takes the `q0-head` text as the parent only when it is a 40-character commit id; test in `tests/vcs/test_resolution.py`.
+- C-0791: fixed. In `vcs_plan.py` the calls that read the whole tree get 120 seconds when the caller sets no limit, and a timed out call says so; tests in `tests/vcs/test_helper_readonly.py`.
+- C-0792: fixed. `private_index` in `vcs_plan.py` refuses a temporary folder inside the work tree and removes it; test in `tests/vcs/test_hook_refusal.py`.
+- C-0794: fixed. `vcs_submodules.py` reads a renamed submodule's state before skipping the old path; test in `tests/vcs/test_submodules.py`.
+- C-0855: fixed for the description: `sc-implement-protocol/refs/ledger.md` states how the three ledger readers differ, pointed to from `vcs_plan.py` and `unattended_report.py`; the pattern parity test in `tests/vcs/test_eligibility.py` stays. Known note: `archive_workspace.py` has no pointer, because a test holds it unchanged, and the patterns stay written more than once.
diff --git a/src/superclaude/skills/sc-git-protocol/scripts/vcs.py b/src/superclaude/skills/sc-git-protocol/scripts/vcs.py
index daebf8efb4..ece8d5e0c8 100644
--- a/src/superclaude/skills/sc-git-protocol/scripts/vcs.py
+++ b/src/superclaude/skills/sc-git-protocol/scripts/vcs.py
@@ -122,6 +122,7 @@ from vcs_plan import (
     GitRunner,
     LookupFailed,
     check_message,
+    exit_text,
     plan_ledger,
     plan_stage,
     reconcile,
@@ -207,7 +208,7 @@ def _ask(
     """Run one read; any exit code outside ``ok`` (a timeout included) is a failed lookup."""
     rc, out = git.run(argv)
     if rc not in ok:
-        raise LookupFailed(f"git {argv[0]} exited {rc}")
+        raise LookupFailed(f"git {argv[0]} {exit_text(git, rc)}")
     return rc, out
 
 
diff --git a/src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py b/src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py
index 42d7b4c3af..cc83ce837e 100644
--- a/src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py
+++ b/src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py
@@ -36,7 +36,8 @@ The ledger reader (DD-8, design section 4.4) is pure: ``parse_ledger(text)`` tur
 text of an implement ledger into a ``LedgerView``. It copies, unchanged, the nine line
 regexes of ``archive_workspace.py`` (``_HEADER``, ``_PLAN``, ``_START``, ``_VERDICT``,
 ``_RULING``, ``_RETRY``, ``_HALT``, ``_FINAL``, ``_ARCH``); a parity test loads both files
-and compares the pattern strings. The design's DD-8 lists seven; ``_HEADER`` and
+and compares the pattern strings (how strict each ledger reader is:
+``~/.claude/skills/sc-implement-protocol/refs/ledger.md``). The design's DD-8 lists seven; ``_HEADER`` and
 ``_ARCH`` are the recorded override, because a fresh ledger holds only its header line
 and a managed ledger can end in ``ARCHIVE: failed``, and both are valid last lines
 (``refs/ledger.md``, Resume and the managed-package extension). Only the last line is
@@ -899,20 +900,33 @@ def derive_state(
     return "uncertain", "stop-uncertain"
 
 
+_TREE_VERBS = ("add", "ls-files", "ls-tree", "read-tree", "status", "write-tree")
+
+
+def exit_text(git: "GitRunner", rc: int) -> str:
+    """How a failed call ended, for a ``LookupFailed`` text."""
+    if rc == TIMEOUT_RC and git.last_stderr == "timeout":
+        return "ended in a timeout"
+    return f"exited {rc}"
+
+
 class GitRunner:
     """Runs allow-listed git commands for the helper; see the module docstring."""
 
     def __init__(
         self,
         top: Union[str, "os.PathLike[str]"],
-        timeout: float = 10,
+        timeout: Optional[float] = None,
         *,
         person_invoked: bool = False,
         record: bool = False,
         dry_run: bool = False,
     ) -> None:
         self.top = os.fspath(top)
-        self.timeout = timeout
+        # A limit the caller passed holds for every call; without one, the calls that
+        # read the whole tree get longer than the rest.
+        self.timeout = 10 if timeout is None else timeout
+        self.tree_timeout = 120 if timeout is None else timeout
         self.person_invoked = person_invoked
         self.record = record or dry_run
         self.dry_run = dry_run
@@ -925,8 +939,11 @@ class GitRunner:
         """Yield the path of a temporary index file the runner owns; remove it after."""
         folder = tempfile.mkdtemp(prefix="vcs-index-")
         path = os.path.join(folder, "index")
-        self._indexes.add(path)
         try:
+            # An index inside the work tree would be read by the snapshot itself.
+            if _under(os.path.realpath(folder), os.path.realpath(self.top)):
+                raise LookupFailed("the temporary folder is inside the work tree")
+            self._indexes.add(path)
             yield path
         finally:
             self._indexes.discard(path)
@@ -999,7 +1016,7 @@ class GitRunner:
                 cwd=self.top,
                 env=self._environment(index_file),
                 capture_output=True,
-                timeout=self.timeout,
+                timeout=self.tree_timeout if words[0] in _TREE_VERBS else self.timeout,
                 **kwargs,
             )
         except subprocess.TimeoutExpired:
@@ -1081,7 +1098,7 @@ def _read(
     """Run one read; any exit code outside ``ok`` (a timeout included) is a failed lookup."""
     rc, out = git.run(argv, input=input, binary=binary)
     if rc not in ok:
-        raise LookupFailed(f"git {argv[0]} exited {rc}")
+        raise LookupFailed(f"git {argv[0]} {exit_text(git, rc)}")
     return rc, out
 
 
@@ -1653,7 +1670,7 @@ def _tree_with(git: GitRunner, base: Optional[str], paths: Sequence[str]) -> str
         argv = ["read-tree", base] if base else ["read-tree", "--empty"]
         rc, _ = git.run(argv, index_file=index)
         if rc != 0:
-            raise LookupFailed(f"git read-tree exited {rc}")
+            raise LookupFailed(f"git read-tree {exit_text(git, rc)}")
         if present:
             names = "".join(f":(literal){p}\0" for p in present)
             rc, _ = git.run(
@@ -1662,10 +1679,10 @@ def _tree_with(git: GitRunner, base: Optional[str], paths: Sequence[str]) -> str
                 input=names,
             )
             if rc != 0:
-                raise LookupFailed(f"the private-index add exited {rc}")
+                raise LookupFailed(f"the private-index add {exit_text(git, rc)}")
         rc, out = git.run(["write-tree"], index_file=index)
     if rc != 0:
-        raise LookupFailed(f"git write-tree exited {rc}")
+        raise LookupFailed(f"git write-tree {exit_text(git, rc)}")
     return out.strip()
 
 
@@ -2111,10 +2128,12 @@ def _snapshot(git: GitRunner, base: str) -> str:
         for argv in (["read-tree", base], ["add", "-A"]):
             rc, _ = git.run(argv, index_file=index)
             if rc != 0:
-                raise LookupFailed(f"git {argv[0]} exited {rc} in the private index")
+                raise LookupFailed(
+                    f"git {argv[0]} {exit_text(git, rc)} in the private index"
+                )
         rc, out = git.run(["write-tree"], index_file=index)
     if rc != 0:
-        raise LookupFailed(f"git write-tree exited {rc}")
+        raise LookupFailed(f"git write-tree {exit_text(git, rc)}")
     return out.strip()
 
 
diff --git a/src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py b/src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py
index f7358c8c9c..1d4a39d77d 100644
--- a/src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py
+++ b/src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py
@@ -184,10 +184,10 @@ def _status_fields(git: GitRunner) -> Optional[Dict[str, Tuple[bool, bool, bool]
         kind = record[:1]
         if kind == "2":  # a rename or copy: the next record is the original path
             next(records, None)
-            continue
-        # "1": 9 fields before the path; "u": 10 fields before the path.
-        fields = record.split(" ", 10 if kind == "u" else 8)
-        if kind not in ("1", "u") or len(fields) < (11 if kind == "u" else 9):
+        # Fields before the path: 8 for "1", 9 for "2", 10 for "u".
+        before = {"1": 8, "2": 9, "u": 10}.get(kind)
+        fields = record.split(" ", before) if before else []
+        if not before or len(fields) <= before:
             continue
         sub = fields[2]
         if sub.startswith("S") and len(sub) == 4:
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/ledger.md b/src/superclaude/skills/sc-implement-protocol/refs/ledger.md
index 5556fff8a7..baf78268c4 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/ledger.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/ledger.md
@@ -140,6 +140,8 @@ The completion rules in this section are **legacy-ledger** rules; managed packag
 
 Trust ledger + git history after compaction. Do not ask the user to paste prior chat.
 
+**Three readers, three levels of strictness.** `_parse_ledger` of `archive_workspace.py` reads every line: each must match one of its patterns, the header stands on line 1 only, and a ledger with no final newline or no line is refused. `read_ledger` of `unattended_report.py` loads those same patterns, applies the same rules and also refuses text that is not UTF-8. `parse_ledger` of `vcs_plan.py` (`/sc:git`) is looser: only the last line must match, other lines that match nothing are passed over, the header's place is not checked, a missing final newline is accepted and an empty ledger gives an empty view. A ledger that `/sc:git` reads can therefore still be refused at archive time.
+
 ### Per-task resume table
 
 Definitions, over the task's records after its latest `start`: "Last record" = the last task record, ignoring ineligible Rulings. "Latest verdict" = the last `complete` or `blocked` line. A `T<id>: Ruling:` line is eligible only under the Ruling eligibility rule in `refs/retry.md`. Before any row except Row 1 runs for a task with a tree `start`, every `r<k>-<j>` ref of the task is re-pinned from its recorded tree (review header or repair `applied tree=` line, `refs/qa.md`), so Rows V, S, H, B and X re-pin as well.
diff --git a/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
index 35f765acc0..67b3d6a8a5 100644
--- a/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
+++ b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
@@ -521,6 +521,7 @@ def ledger_patterns():
     )
 
 
+# How strict each ledger reader is: ~/.claude/skills/sc-implement-protocol/refs/ledger.md
 def read_ledger(path):
     """[(kind, match)] for every line. Legacy and managed ledgers share one grammar,
     so one line-by-line loop serves both. Raises LedgerCorrupt; never repairs."""
diff --git a/tests/vcs/test_helper_readonly.py b/tests/vcs/test_helper_readonly.py
index c0728c3cd0..2e5850dc5e 100644
--- a/tests/vcs/test_helper_readonly.py
+++ b/tests/vcs/test_helper_readonly.py
@@ -52,6 +52,29 @@ def spy(plan, monkeypatch):
     return calls
 
 
+def test_calls_that_read_the_whole_tree_get_the_longer_limit(plan, repo, spy):
+    runner = plan.GitRunner(repo.work)
+    with runner.private_index() as idx:
+        runner.run(["read-tree", "HEAD"], index_file=idx)
+        runner.run(["add", "-A"], index_file=idx)
+    runner.run(["status", "--porcelain=v1"])
+    runner.run(["ls-tree", "-r", "-z", "HEAD"])
+    runner.run(["rev-parse", "HEAD"])
+    assert [kw["timeout"] for _, kw in spy] == [120, 120, 120, 120, 10]
+
+
+def test_a_call_that_timed_out_says_so(plan, repo, monkeypatch):
+    def slow(cmd, **kw):
+        raise subprocess.TimeoutExpired(cmd, kw["timeout"])
+
+    runner = plan.GitRunner(repo.work)
+    monkeypatch.setattr(plan.subprocess, "run", slow)
+    with pytest.raises(plan.LookupFailed, match="timeout"):
+        plan._read(runner, ["ls-files", "--stage", "-z"])
+    with pytest.raises(plan.LookupFailed, match="timeout"):
+        plan._snapshot(runner, "HEAD")
+
+
 def test_every_argv_carries_the_prefix(plan, repo):
     runner = plan.GitRunner(repo.work, record=True)
     runner.run(["rev-parse", "--show-toplevel"])
diff --git a/tests/vcs/test_hook_refusal.py b/tests/vcs/test_hook_refusal.py
index b7655b6373..5b1297d584 100644
--- a/tests/vcs/test_hook_refusal.py
+++ b/tests/vcs/test_hook_refusal.py
@@ -17,6 +17,7 @@ import json
 import os
 import subprocess
 import sys
+import tempfile
 from pathlib import Path
 
 import pytest
@@ -426,6 +427,20 @@ def test_a_comparison_that_cannot_complete_is_outside_unverified(flow, repo):
     assert res["outside_changed"] is None and res["outside_paths"] == []
 
 
+def test_a_temporary_folder_inside_the_work_tree_is_outside_unverified(
+    flow, repo, monkeypatch
+):
+    f = flow().ready()
+    assert f.commit().returncode == 0
+    inside = repo.work / "tmp"
+    inside.mkdir()
+    monkeypatch.setattr(tempfile, "tempdir", str(inside))
+    res = f.verify(0)
+    assert res["status"] == "committed"
+    assert res["outside"] == "outside-unverified"
+    assert list(inside.iterdir()) == []
+
+
 def test_a_missing_worktree_pin_is_outside_unverified_for_a_class_too(flow, repo):
     f = flow().ready(pin_worktree=False)
     assert f.commit("exit1").returncode == 1
diff --git a/tests/vcs/test_submodules.py b/tests/vcs/test_submodules.py
index 9b27956e27..6a807486b9 100644
--- a/tests/vcs/test_submodules.py
+++ b/tests/vcs/test_submodules.py
@@ -201,6 +201,15 @@ def test_a_runner_that_is_not_person_invoked_is_refused(mods, submodule_repo):
         sm.collect_submodules(plan.GitRunner(submodule_repo.work))
 
 
+def test_a_moved_module_with_changes_inside_is_reported_dirty(mods, submodule_repo):
+    sm, plan, _ = mods
+    submodule_repo.git("mv", SUB, "libs/moved")
+    (submodule_repo.work / "libs/moved/lib.txt").write_text("mine\n", encoding="utf-8")
+    runner = plan.GitRunner(submodule_repo.work, person_invoked=True)
+    (row,) = sm.collect_submodules(runner)["rows"]
+    assert (row["path"], row["tracked_dirty"]) == ("libs/moved", True)
+
+
 def test_every_git_call_goes_through_the_runner(mods, submodule_repo):
     sm, plan, _ = mods
     runner = plan.GitRunner(submodule_repo.work, person_invoked=True, record=True)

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
