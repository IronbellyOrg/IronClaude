12d9eddb163844b7e49aa62b15e99ff285ad8e2d
Review one task for spec compliance.

Task brief: 
## Task 5: Ignore Orca's own helper processes by command line, not by name

Edit scripts/worktree_cleanup.py. Add ORCA_HELPER_DIR = "/opt/Orca/". Add a helper _is_outside_helper(command, cmdline) used by processes_inside (lines 1587 to 1608) and by the note text in scan_processes (lines 1575 to 1578) so the note and the rule cannot drift: true for the existing chrome-sandbox case, and also when cmdline was read, os.path.normpath of the first word starts with ORCA_HELPER_DIR, a later word starts with --type=, and neither the worktree path nor its real path appears in the command line. A missing command line still keeps the worktree. The helper covers orca-ide (observed: pid 625 /opt/Orca/orca-ide --type=zygote) and any later name. The three callers (_rule6 line 2209, remove_worktree line 4149 area, _one_worktree line 5146 area) share the one function and need no signature change.

Acceptance criteria:
- A parametrized test beside tests/worktree_cleanup/test_facts.py line 683 (_denied_entry) asserts processes_inside gives an empty list for /opt/Orca/orca-ide --type=zygote and --type=zygote --no-zygote-sandbox (any command name), and keeps the worktree for: no --type= argument, --type= together with a worktree path in the line, /opt/Orca/../tmp/evil --type=utility, /opt/Orca/x/../../tmp/evil --type=utility, /opt/OrcaX/o --type=z, /opt/orca/o --type=z, a bare /opt/Orca, opt/Orca/o, //opt/Orca/o, --type=zygote placed before the path, /opt/Orca/o --foo=--type=x and an unreadable command line; a process with a readable folder inside the worktree and an Orca command line still counts.
- A row in tests/worktree_cleanup/test_removal.py near line 431 covers the second scan at remove_worktree line 4325 area.
- The existing chrome-sandbox tests (test_facts.py line 700, test_rules.py line 709) pass unchanged.

AC ids (in source order):
T5.AC1: A parametrized test beside tests/worktree_cleanup/test_facts.py line 683 (_denied_entry) asserts processes_inside gives an empty list for /opt/Orca/orca-ide --type=zygote and --type=zygote --no-zygote-sandbox (any command name), and keeps the worktree for: no --type= argument, --type= together with a worktree path in the line, /opt/Orca/../tmp/evil --type=utility, /opt/Orca/x/../../tmp/evil --type=utility, /opt/OrcaX/o --type=z, /opt/orca/o --type=z, a bare /opt/Orca, opt/Orca/o, //opt/Orca/o, --type=zygote placed before the path, /opt/Orca/o --foo=--type=x and an unreadable command line; a process with a readable folder inside the worktree and an Orca command line still counts.
T5.AC2: A row in tests/worktree_cleanup/test_removal.py near line 431 covers the second scan at remove_worktree line 4325 area.
T5.AC3: The existing chrome-sandbox tests (test_facts.py line 700, test_rules.py line 709) pass unchanged.
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: 12d9eddb163844b7e49aa62b15e99ff285ad8e2d
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 83382da9f..752b7545a 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -1705,6 +1705,31 @@ class ProcScan:
 # An unreadable entry of one of these commands is ignored when its command line is read
 # and does not name the worktree; every other unreadable entry keeps the worktree.
 OUTSIDE_HELPER_COMMANDS = frozenset({"chrome-sandbox"})
+# Orca's own helper processes (for example /opt/Orca/orca-ide --type=zygote) are matched by
+# their command line, not by a command name that changes with each Orca build.
+ORCA_HELPER_DIR = "/opt/Orca/"
+
+
+def _is_outside_helper(
+    command: str, cmdline: str | None, worktree_paths: Sequence[str] = ()
+) -> bool:
+    """True when an unreadable entry is a helper that is not inside the worktree.
+
+    A command line that was not read never qualifies. A command line that names one of
+    ``worktree_paths`` never qualifies. Otherwise the entry qualifies when its command is
+    a listed helper, or its first word (normalised, so ``/opt/Orca/../x`` is out) lies under
+    ORCA_HELPER_DIR and a later word starts with ``--type=``.
+    """
+    if cmdline is None or any(p and p in cmdline for p in worktree_paths):
+        return False
+    if command in OUTSIDE_HELPER_COMMANDS:
+        return True
+    words = cmdline.split()
+    return (
+        bool(words)
+        and os.path.normpath(words[0]).startswith(ORCA_HELPER_DIR)
+        and any(w.startswith("--type=") for w in words[1:])
+    )
 
 
 def _read_comm_and_cmdline(entry: str) -> tuple[str, str | None]:
@@ -1760,7 +1785,7 @@ def scan_processes(
                 continue
             command, cmdline = _read_comm_and_cmdline(entry)
             unreadable.append((pid, command, cmdline))
-            if command in OUTSIDE_HELPER_COMMANDS and cmdline is not None:
+            if _is_outside_helper(command, cmdline):
                 notes.append(
                     f"pid {pid}: unreadable {command} entry, ignored unless its command line names the worktree"
                 )
@@ -1775,8 +1800,8 @@ def scan_processes(
 def processes_inside(scan: ProcScan, worktree_path: str) -> list[tuple[int, str]]:
     """(pid, command) of every process that may be inside the worktree.
 
-    An unreadable entry counts unless it is a named outside helper whose command line was
-    read and does not name the worktree.
+    An unreadable entry counts unless it is an outside helper (see _is_outside_helper) whose
+    command line was read and does not name the worktree.
     """
     top = os.path.realpath(worktree_path)
     found = [
@@ -1785,12 +1810,7 @@ def processes_inside(scan: ProcScan, worktree_path: str) -> list[tuple[int, str]
         if cwd == top or cwd.startswith(top + os.sep)
     ]
     for pid, command, cmdline in scan.unreadable:
-        if (
-            command in OUTSIDE_HELPER_COMMANDS
-            and cmdline is not None
-            and top not in cmdline
-            and worktree_path not in cmdline
-        ):
+        if _is_outside_helper(command, cmdline, (top, worktree_path)):
             continue
         found.append((pid, command))
     return found
diff --git a/tests/worktree_cleanup/test_facts.py b/tests/worktree_cleanup/test_facts.py
index cb9429df3..034686b6f 100644
--- a/tests/worktree_cleanup/test_facts.py
+++ b/tests/worktree_cleanup/test_facts.py
@@ -721,6 +721,61 @@ def test_unreadable_outside_helper_is_ignored_only_when_cmdline_clears_the_workt
     assert wc.processes_inside(scan, str(wt)) == [(501, "chrome-sandbox")]
 
 
+@pytest.mark.parametrize(
+    ("comm", "cmdline"),
+    [
+        ("orca-ide", "/opt/Orca/orca-ide --type=zygote"),
+        ("orca-ide", "/opt/Orca/orca-ide --type=zygote --no-zygote-sandbox"),
+        ("any-new-name", "/opt/Orca/some-helper --type=utility"),
+    ],
+)
+def test_an_unreadable_orca_helper_is_ignored_by_its_command_line(
+    wc, tmp_path, comm, cmdline
+):
+    wt, scan = _denied_entry(wc, tmp_path, "orca", comm, cmdline)
+    assert scan.ok and scan.unreadable == ((501, comm, cmdline),)
+    assert wc.processes_inside(scan, str(wt)) == []
+
+
+@pytest.mark.parametrize(
+    ("cmdline", "why"),
+    [
+        ("/opt/Orca/orca-ide --foo", "no --type= argument"),
+        ("/opt/Orca/orca-ide --type=zygote {wt}/x", "the worktree path is in the line"),
+        ("/opt/Orca/../tmp/evil --type=utility", "dot-dot out of the Orca folder"),
+        ("/opt/Orca/x/../../tmp/evil --type=utility", "deeper dot-dot out"),
+        ("/opt/OrcaX/o --type=z", "a sibling folder with the same prefix"),
+        ("/opt/orca/o --type=z", "wrong case"),
+        ("/opt/Orca", "the folder itself, not a file under it"),
+        ("opt/Orca/o --type=z", "relative path"),
+        ("//opt/Orca/o --type=z", "double leading slash"),
+        ("--type=zygote /opt/Orca/o", "--type= before the path"),
+        ("/opt/Orca/o --foo=--type=x", "--type= only inside another argument"),
+        (None, "the command line cannot be read"),
+    ],
+)
+def test_an_unreadable_entry_that_is_not_a_clean_orca_helper_keeps_the_worktree(
+    wc, tmp_path, cmdline, why
+):
+    wt = tmp_path / "wt"
+    wt.mkdir(exist_ok=True)
+    line = None if cmdline is None else cmdline.replace("{wt}", str(wt))
+    wt, scan = _denied_entry(wc, tmp_path, "orca-kept", "orca-ide", line)
+    assert wc.processes_inside(scan, str(wt)) == [(501, "orca-ide")], why
+
+
+def test_a_readable_process_inside_still_counts_with_an_orca_command_line(
+    wc, tmp_path
+):
+    wt = tmp_path / "wt"
+    wt.mkdir()
+    proc = fake_proc(tmp_path / "orca-readable", {601: wt})
+    (proc / "601" / "comm").write_text("orca-ide\n", encoding="utf-8")
+    (proc / "601" / "cmdline").write_bytes(b"/opt/Orca/orca-ide\0--type=zygote")
+    scan = wc.scan_processes(str(proc))
+    assert wc.processes_inside(scan, str(wt)) == [(601, "orca-ide")]
+
+
 def test_scan_fails_for_any_other_error(wc, tmp_path):
     wt = tmp_path / "wt"
     wt.mkdir()
diff --git a/tests/worktree_cleanup/test_removal.py b/tests/worktree_cleanup/test_removal.py
index 929987760..d19d51e82 100644
--- a/tests/worktree_cleanup/test_removal.py
+++ b/tests/worktree_cleanup/test_removal.py
@@ -428,13 +428,22 @@ def test_a_process_still_inside_after_the_close_keeps_the_worktree(wc, setup_orc
     assert not any(c.argv[0] == "xargs" for c in setup_orca.runner.commands)
 
 
-@pytest.mark.parametrize("comm", ["chrome-sandbox", "bash"])
+@pytest.mark.parametrize(
+    ("comm", "cmdline"),
+    [
+        ("chrome-sandbox", b"chrome-sandbox\0--x"),
+        ("bash", b"chrome-sandbox\0--x"),
+        ("orca-ide", b"/opt/Orca/orca-ide\0--type=zygote"),
+        ("orca-ide", b"/opt/Orca/orca-ide\0--foo"),
+    ],
+    ids=["chrome-sandbox", "bash", "orca-ide-helper", "orca-ide-without-type"],
+)
 def test_the_second_scan_ignores_an_outside_helper_and_keeps_any_other_unreadable_entry(
-    wc, setup_orca, monkeypatch, comm
+    wc, setup_orca, monkeypatch, comm, cmdline
 ):
     proc = make_fake_proc(setup_orca.tmp / "denied-proc", {51: setup_orca.case.path})
     (proc / "51" / "comm").write_text(comm + "\n", encoding="utf-8")
-    (proc / "51" / "cmdline").write_bytes(b"chrome-sandbox\0--x")
+    (proc / "51" / "cmdline").write_bytes(cmdline)
     real_scan = wc.scan_processes
 
     def denied(path):
@@ -447,7 +456,7 @@ def test_the_second_scan_ignores_an_outside_helper_and_keeps_any_other_unreadabl
     )
     done = setup_orca.remove(proc_root=str(proc))
     still_inside = "a process is still inside after its Orca terminals were closed"
-    if comm == "bash":
+    if comm == "bash" or cmdline.endswith(b"--foo"):
         assert (done.status, done.reason) == ("kept", still_inside)
     else:
         assert done.reason != still_inside and "process scan failed" not in done.reason

Codegraph context
index_state: fresh
checked_at: 2026-12-21T21:34:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1342
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1342
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the dependents of changed symbols were not listed beyond the diff.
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
