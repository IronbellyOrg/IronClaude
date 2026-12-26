cedafa1add3001ad58500d7eeb9cdcc6b1344a95
Review one task for spec compliance.

Task brief: 
## Task 2: Treat a linked project folder as an unread folder, and say so

Depends on: Task 1

In `src/superclaude/skills/ccsession-tag/session_keep.py`:

- `transcripts` (line 404): a non-hidden entry of the projects folder that is a link sets `found.complete = False`, records the entry's name, and is skipped as before. The hidden check stays first, so a hidden link changes nothing. A non-folder entry that is not a link is skipped as before.
- `copies_of` (line 441): a non-hidden linked entry sets `found.complete = False` and is skipped. Its one caller, `prune_one` (line 766), then keeps the session through its existing `not now_copies.complete` branch.
- `has_conversation` (line 466): a non-hidden linked entry returns true. Its three call sites in `apply_plan` (lines 860, 884, 903) then keep the stale name, marker or tab record.
- Links are not followed in any of the three.
- Give `Transcripts` (line 397) a per-instance list of the linked folder names, and `Pruned` (line 524) a field `linked_folders` that `plan` fills from the inventory next to line 631, where `scan_incomplete` is set.
- `print_prune` (lines 1002-1006): the message becomes "Some saved conversations could not be read (an unreadable or linked project folder), so nothing was called old or gone: no session, name, marker or tab record is removed." When `linked_folders` is not empty, one more line follows that names them, for example "Linked project folders: <name>, <name>".

In `src/superclaude/skills/ccsession-tag/README.md`, add one sentence to the `--prune` bullet (lines 320-326): while the projects folder holds a linked project folder, `--prune` removes nothing and names the folder, because a conversation behind the link cannot be told from one that is gone.

Acceptance criteria:
- `uv run pytest tests/unit/test_session_keep.py -q` passes the three linked-folder tests of Task 1 and `test_a_hidden_project_link_changes_nothing`; the only failures left are the size test and the two hook tests. Save the run to `./artifacts/t2-test.log`.
- The two existing tests that check "could not be read" (lines 1019 and 1066 of the test file before Task 1) pass unchanged.
- The `--prune` bullet of the README holds the new sentence, and nothing else in the README changed.
- Start state: none, launch path unchanged: src/superclaude/skills/ccsession-tag/session_keep.py:1188

AC ids: the bullets under 'Acceptance criteria:' are T2.AC1, T2.AC2, ... in order.
Package root (so ./artifacts/ paths resolve): /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan02NameCleanu-20261225-131042

Global constraints: 
## Constraints

- Change only these files: `src/superclaude/skills/ccsession-tag/session_keep.py`, `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`, `src/superclaude/skills/ccsession-tag/README.md`, `tests/unit/test_session_keep.py` and (R1:F1) line 1569 of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`. `tests/unit/test_install_ccsession.py` is shared with other work and is not touched.
- Out of scope: following linked folders; detecting a real folder that is empty because its disk is not mounted; the `classify` command and the `lists` function of the same file, which also skip linked lists.
- Every test uses a temporary home folder (under pytest's `tmp_path`) and made-up data. No test and no hand check runs the cleanup, the launcher or the hook against the real home folder or the real saved session names.
- The hook tests give the hook, and the shell that reads its output file, a fixed environment of `PATH`, `HOME` (the temporary home) and `CLAUDE_ENV_FILE` (a temporary file) only, never the inherited one.
- Nothing is installed on this machine: no `superclaude install`, and nothing under `~/.claude/` is edited. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- Links are never followed. For every folder tree in the tests, the set of files deleted after the change is the same as before or smaller: no existing test in `tests/unit/test_session_keep.py` is changed or removed.
- The words "could not be read" stay in the incomplete-inventory message. The word "freed" is not used for the size.
- While building, run only `tests/unit/test_session_keep.py`, plus the `prune` tests of `tests/unit/test_ccsession_tag.py` where a task says so. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

Start sha: cedafa1add3001ad58500d7eeb9cdcc6b1344a95
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/ccsession-tag/README.md b/src/superclaude/skills/ccsession-tag/README.md
index df4b24cac..db2c86cb3 100644
--- a/src/superclaude/skills/ccsession-tag/README.md
+++ b/src/superclaude/skills/ccsession-tag/README.md
@@ -324,6 +324,9 @@ What that changes:
   marker and Orca tab record, and the names whose conversation is already gone.
   A session saved in any list without an `agent` marker is never touched, and
   neither is the running session (`CLAUDE_SESSION_ID`).
+  While the projects folder holds a linked project folder, `--prune` removes
+  nothing and names the folder, because a conversation behind the link cannot
+  be told from one that is gone.
 
 **Nothing is deleted unless you run `ccsession --prune --apply`.** `--prune` on its
 own is a dry run: it lists each session it would delete (name, last change, age,
diff --git a/src/superclaude/skills/ccsession-tag/session_keep.py b/src/superclaude/skills/ccsession-tag/session_keep.py
index 5a7692f97..8cdf478d5 100644
--- a/src/superclaude/skills/ccsession-tag/session_keep.py
+++ b/src/superclaude/skills/ccsession-tag/session_keep.py
@@ -396,10 +396,16 @@ class Copy(NamedTuple):
 
 class Transcripts(dict):
     """Copies by session id. `complete` is False when any folder or file could not be
-    read: then a session missing from it may only be unreadable, never "gone"."""
+    read: then a session missing from it may only be unreadable, never "gone". A
+    linked project folder is never followed, so it counts as not read; `linked`
+    holds the names of those folders."""
 
     complete: bool = True
 
+    def __init__(self) -> None:
+        super().__init__()
+        self.linked: list[str] = []
+
 
 def transcripts(projects_dir: Path) -> Transcripts:
     """Every <projects-dir>/<folder>/<session id>.jsonl, by session id."""
@@ -411,11 +417,13 @@ def transcripts(projects_dir: Path) -> Transcripts:
         return found
     for folder in folders:
         try:
-            if (
-                folder.name.startswith(".")
-                or folder.is_symlink()
-                or not folder.is_dir()
-            ):
+            if folder.name.startswith("."):
+                continue
+            if folder.is_symlink():
+                found.complete = False
+                found.linked.append(folder.name)
+                continue
+            if not folder.is_dir():
                 continue
             entries = list(os.scandir(folder.path))
         except OSError:
@@ -448,7 +456,10 @@ def copies_of(projects_dir: Path, session: str) -> Transcripts:
         return found
     for folder in folders:
         try:
-            if folder.name.startswith(".") or folder.is_symlink():
+            if folder.name.startswith("."):
+                continue
+            if folder.is_symlink():
+                found.complete = False  # not followed: a copy may be behind it
                 continue
             target = os.path.join(folder.path, session + ".jsonl")
             info = os.lstat(target)
@@ -465,11 +476,14 @@ def copies_of(projects_dir: Path, session: str) -> Transcripts:
 
 def has_conversation(projects_dir: Path, session: str) -> bool:
     """True when any <projects-dir>/<folder>/<session>.jsonl exists now. Anything
-    that cannot be read counts as "yes": only a clear absence deletes a record."""
+    that cannot be read, a linked project folder included (it is not followed),
+    counts as "yes": only a clear absence deletes a record."""
     try:
         for folder in os.scandir(projects_dir):
-            if folder.name.startswith(".") or folder.is_symlink():
+            if folder.name.startswith("."):
                 continue
+            if folder.is_symlink():
+                return True
             if os.path.lexists(os.path.join(folder.path, session + ".jsonl")):
                 return True
     except OSError:
@@ -532,6 +546,7 @@ class Pruned:
     claude_deletes_first: bool = False  # limit is at or below days: nothing to do
     store_empty: bool = False  # no conversation anywhere: stale names stay
     scan_incomplete: bool = False  # a folder or file could not be read: nothing goes
+    linked_folders: list[str] = field(default_factory=list)  # linked project folders
     stale_names: list[NameFile] = field(default_factory=list)
     stale_markers: list[Path] = field(default_factory=list)
     stale_tabs: list[Path] = field(default_factory=list)
@@ -629,6 +644,7 @@ def plan(
     tabs = tab_records(orca_dir)
     all_names = by_session(projects_dir)
     result.scan_incomplete = not copies.complete or not all_names.complete
+    result.linked_folders = list(copies.linked)
     cutoff = now - days * DAY
 
     if not result.claude_deletes_first and not result.scan_incomplete:
@@ -1001,9 +1017,12 @@ def print_prune(result: Pruned, apply: bool, asking: bool = False) -> None:
         print("kept: %s" % line)
     if result.scan_incomplete:
         print(
-            "Some saved conversations could not be read, so nothing was called old "
-            "or gone: no session, name, marker or tab record is removed."
+            "Some saved conversations could not be read (an unreadable or linked "
+            "project folder), so nothing was called old or gone: no session, name, "
+            "marker or tab record is removed."
         )
+        if result.linked_folders:
+            print("Linked project folders: %s" % ", ".join(result.linked_folders))
     if result.store_empty:
         print("No saved conversation found anywhere: stale names are not removed.")
     stale = len(result.stale_names) + len(result.stale_markers) + len(result.stale_tabs)

--- new untracked file .dev/tasks/to-do/TASK-WF-plan02NameCleanu-20261225-131042/artifacts/t2-test.log (full contents) ---
........................................................................ [ 58%]
.................................................FFF                     [100%]
=================================== FAILURES ===================================
____________ test_the_size_after_apply_counts_only_deleted_sessions ____________
tests/unit/test_session_keep.py:1412: in test_the_size_after_apply_counts_only_deleted_sessions
    assert result.deleted_size == first.size
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: 'Pruned' object has no attribute 'deleted_size'
_____________________ test_the_hook_exports_the_session_id _____________________
tests/unit/test_session_keep.py:1475: in test_the_hook_exports_the_session_id
    assert hook_session_id(tmp_path, sid(7)) == sid(7)
E   AssertionError: assert '' == '00000007-000...-000000000000'
E     
E     - 00000007-0000-0000-0000-000000000000
_____________________ test_the_hook_quotes_the_session_id ______________________
tests/unit/test_session_keep.py:1480: in test_the_hook_quotes_the_session_id
    assert hook_session_id(tmp_path, risky) == risky
E   AssertionError: assert '' == 'x$(touch MARK)'
E     
E     - x$(touch MARK)
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/unit/test_session_keep.py::test_the_size_after_apply_counts_only_deleted_sessions
FAILED tests/unit/test_session_keep.py::test_the_hook_exports_the_session_id
FAILED tests/unit/test_session_keep.py::test_the_hook_quotes_the_session_id
3 failed, 121 passed, 1 warning in 56.68s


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
