<!-- trimmed 2026-12-22 from 905 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-brainstormMerged-20261220-201052/artifacts/retries/T4/prompt-2-1.md -->
ce70b4dda58c8437712f44875cdfa5f70e99949f
Review one task for spec compliance.

Task brief: 
## Task 4: Add the sequential workspace controller in `workspace.py`

Depends on: Task 2, Task 3

Create `src/superclaude/cli/engine/workspace.py` and `tests/engine/test_workspace.py`. `run_workspace(workspace, *, only, specs, refs, state_home=None, now=utc_now, clock=time.monotonic, runner=run_tick, find=discover, log=...)` returns a result object that Task 5 prints. It calls the existing `run_tick` in `src/superclaude/cli/engine/worker.py` once per root and changes neither `run_tick` nor `src/superclaude/cli/engine/schedule.py`: each root keeps its own `tick.lock`, state folder `engine/<sha256(resolved root)>/` and reports in `<root>/.dev/sweeps`, and there is no outer lock.

Rules, from the source sections "Zero projects", "Sharing the 240 s budget" and "State and report scoping":
- Take the start time before discovery. The invocation's usable time is `TICK_BUDGET_S - TICK_OVERHEAD_S` (210 s, from `src/superclaude/cli/engine/registry.py:19-20`); a slow Orca call spends part of it.
- `NoWorkspace` gives status `no_workspace`; `ExcludeUnreadable` gives `exclude_unreadable` with the failed flag set (M2: nothing is scanned); an empty candidate list gives `no_project`. All three return before any `run_tick`, `tick_lock`, state folder, lock or report exists.
- Order candidates by the `last_complete_scan_at` of their `sweep` module record (read with `read_module_state(module_state_path(root_key(root), "sweep", state_home))`, which creates nothing), ascending; an absent record and a record whose `last_complete_scan_at` is `None` (only a `success` sets it) both go first, so `None` is never compared with text (M10); ties by path.
- For each project in that order, `term_after_s = min(100, remaining - 35)` (the sweep timeout, and 30 s overhead plus the 5 s kill grace). Start no project when that value is under 20 and report it and every later project as `deferred`. Pass `term_after_s` to `run_tick`; leave `kill_grace_s` at its default.
- A `skipped_overlap` result is reported and the next project starts at once. An exception from one project's `run_tick` (including `UntrustedCwd`) is recorded for that project as `controller_failed` with the exception class name only, the loop continues, and the result carries a failed flag for Task 5's exit code.
- Quiet log (source "Zero projects"): write one stderr line through `log` only when the sorted set of discovered roots differs from the remembered one, when the Orca state from `on_orca` changes between `ok` and `failed`, when a project's `run_tick` returns `ran` (M4: the controller learns that a scan started only then, because `plan_tick` decides inside `run_tick`), and at most once an hour while the set is non-empty. Remember the set, the Orca state and the last-logged time in one small file `engine/workspace-<sha256(resolved workspace)>.json` under `state_base`, written with the existing atomic writer under `private_umask` and only when it changes and the set is non-empty or the file already exists, so a workspace that has always been empty creates no file.

Acceptance criteria (ids Ti.ACk in source order):
T4.AC1: With zero projects and with a missing or symlinked workspace, a test shows `run_tick` is never called, the state home tree is unchanged byte for byte and stderr stays empty (source test A1).
T4.AC2: Ordering test: with records for two projects, none for a third and a record with `last_complete_scan_at` `None` for a fourth (M10), the third and fourth (by path) are scanned first, then the older of the two.
T4.AC3: Budget test with an injected clock and a fake runner (source test A4): the first project consumes 100 s, the second is still started with `term_after_s == 75`, and after the second has used its time the third is `deferred` and `run_tick` is not called for it; a start with under 20 s of cap never happens.
T4.AC4: Overlap test: with the real `tick_lock` held on one project's key, the controller reports `skipped_overlap` for it and still scans the next project; the key of a project reached through a symlinked child equals `root_key` of its resolved folder.
T4.AC5: Exclude test (A7, M3): with an exclude file naming one of two ready clones, a real `run_workspace` run calls `run_tick` only for the other.
T4.AC6: A project whose `run_tick` raises `UntrustedCwd` is reported `controller_failed` and the others still run; a real run through `fake_modules` in `tests/engine` leaves distinct state folders and distinct `.dev/sweeps` report folders per project and nothing keyed by the workspace except the `workspace-<hash>.json` file.
T4.AC7: Quiet-log tests: an unchanged set and Orca state write no line and no file change; adding a clone, a project result `ran` (M4), an Orca `failed` after `ok`, and the one-hour mark each write exactly one line.
T4.AC8: `workspace.py` imports nothing from `superclaude.cli.sweep` or `superclaude.cli.asks`; `tests/engine/test_import_boundaries.py` passes.
Global constraints: 
## Constraints

- Changes stay in this repository. The Coder startup template (`aidev-startup`, block `aidev02-engine-tick`) is a separate pull request in another repository and is not edited here; its test (A9 of the source) is out of scope, and Task 6 only writes the handoff text for it.
- `--root` keeps its exact behaviour, so the old cron line works on the new build. Project scope in `src/superclaude/cli/sweep/scope.py` is not widened to the workspace, and old `engine-root` state and reports are not deleted.
- New engine files (`discover.py`, `workspace.py`) must not import `superclaude.cli.sweep` or `superclaude.cli.asks`; `tests/engine/test_import_boundaries.py` enforces this for every file in `src/superclaude/cli/engine/`.
- Projects run one after another. Parallel scans are an unresolved decision of the source and are not built.
- Nothing writes `.dev/sweeps/` into a foreign repository's `.git/info/exclude`; the source marks that write as needing the owner's decision, so it is not built and reports in foreign repositories may show as untracked files.
- The per-project cap of the source (`term_after_s` of at most 100 s) also bounds the `asks` and `coord_watch` modules that run after the sweep in the same project tick (their timeouts are 45 s and 60 s). One worker deadline (at most 105 s) covers all three modules, so a project whose sweep always runs to the cap has those two cut every cycle, not only once (M12); stage one runs `--module sweep` only, so none is cut yet. This follows the source formula and is recorded here so a reviewer does not read it as a defect of the tasks.
- The Orca `repo list --json` reply shape (an `ok` envelope holding a `repos` list whose rows carry `kind` and a folder `path`) is taken from the source and was not observed from a live Orca, because a worker cannot call Orca. Task 3 treats any other shape as an Orca failure.
Start sha: ce70b4dda58c8437712f44875cdfa5f70e99949f
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/engine/workspace.py b/src/superclaude/cli/engine/workspace.py
new file mode 100644
index 000000000..02687e1ab
--- /dev/null
+++ b/src/superclaude/cli/engine/workspace.py
@@ -0,0 +1,228 @@
[trimmed: 114 lines copied from .dev/tasks/done/TASK-WF-brainstormMerged-20261220-201052/artifacts/retries/T4/prompt-1-1.md lines 46-159]
+    The memory file is written only when there are projects or the file exists, so a workspace that
+    has always been empty leaves nothing behind. An Orca state of ``missing`` is silent: it keeps the
+    remembered one. The first ``ok`` or ``failed`` after a run with no Orca is remembered without a
+    line, so the next change between the two is a change.
+    """
+    path = _memory_path(workspace, state_home)
+    prior = _remembered(path)
+    seen = [s for s in orca_states if s in ("ok", "failed")]
+    old_orca = (prior or {}).get("orca")
+    orca = seen[-1] if seen else old_orca
+    reasons = []
+    if roots != (prior or {}).get("roots", []):
+        reasons.append("set_changed")
+    if old_orca in ("ok", "failed") and orca in ("ok", "failed") and orca != old_orca:
+        reasons.append("orca_" + orca)
+    if roots and not reasons:
+        logged = parse_time((prior or {}).get("logged_at") or "")
+        if logged is None or (now - logged).total_seconds() >= LOG_EVERY_S:
+            reasons.append("hourly")
+    if not reasons and orca == old_orca:
+        return
+    if reasons:
+        log(
+            f"[engine workspace] projects={len(roots)} orca={orca or 'none'} "
+            f"reason={','.join(reasons)}"
+        )
+    if roots or prior is not None:
+        with private_umask():
+            write_atomic(
+                path,
+                {
+                    "schema_version": 1,
+                    "roots": roots,
+                    "orca": orca,
+                    "logged_at": iso_utc(now)
+                    if reasons
+                    else (prior or {}).get("logged_at"),
[trimmed: 102 lines copied from .dev/tasks/done/TASK-WF-brainstormMerged-20261220-201052/artifacts/retries/T4/prompt-1-1.md lines 193-294]
index 000000000..e935820cc
--- /dev/null
+++ b/tests/engine/test_workspace.py
@@ -0,0 +1,477 @@
[trimmed: 406 lines copied from .dev/tasks/done/TASK-WF-brainstormMerged-20261220-201052/artifacts/retries/T4/prompt-1-1.md lines 299-704]
+def test_the_first_ok_after_a_run_with_no_orca_is_remembered_without_a_line(ws):
+    a = make_checkout(ws, "a")
+    lines: list[str] = []
+
+    def go(orca):
+        lines.clear()
+        run(
+            ws,
+            Runner(),
+            find=Finder([a], orca=orca),
+            log=lines.append,
+            now=lambda: T0,
+        )
+
+    go("missing")  # the first run: one line for the new set, no Orca state remembered
+    assert len(lines) == 1
+    go("ok")  # remembered, but it is not a change between ok and failed
+    assert lines == []
+    go("failed")
+    assert len(lines) == 1 and "orca_failed" in lines[0]
+
+
[trimmed: 59 lines copied from .dev/tasks/done/TASK-WF-brainstormMerged-20261220-201052/artifacts/retries/T4/prompt-1-1.md lines 705-763]
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/engine/workspace.py b/src/superclaude/cli/engine/workspace.py
index b4191b69d..02687e1ab 100644
--- a/src/superclaude/cli/engine/workspace.py
+++ b/src/superclaude/cli/engine/workspace.py
@@ -112,30 +112,32 @@ def _note_discovery(
 ) -> None:
     """Log one line when the set of projects or the Orca state changed, or an hour passed; remember it.
 
-    The memory file is written only with a line, and only when there are projects or the file exists,
-    so a workspace that has always been empty leaves nothing behind. An Orca state of ``missing`` is
-    silent: it keeps the remembered one.
+    The memory file is written only when there are projects or the file exists, so a workspace that
+    has always been empty leaves nothing behind. An Orca state of ``missing`` is silent: it keeps the
+    remembered one. The first ``ok`` or ``failed`` after a run with no Orca is remembered without a
+    line, so the next change between the two is a change.
     """
     path = _memory_path(workspace, state_home)
     prior = _remembered(path)
     seen = [s for s in orca_states if s in ("ok", "failed")]
-    orca = seen[-1] if seen else (prior or {}).get("orca")
+    old_orca = (prior or {}).get("orca")
+    orca = seen[-1] if seen else old_orca
     reasons = []
     if roots != (prior or {}).get("roots", []):
         reasons.append("set_changed")
-    old_orca = (prior or {}).get("orca")
     if old_orca in ("ok", "failed") and orca in ("ok", "failed") and orca != old_orca:
         reasons.append("orca_" + orca)
     if roots and not reasons:
         logged = parse_time((prior or {}).get("logged_at") or "")
         if logged is None or (now - logged).total_seconds() >= LOG_EVERY_S:
             reasons.append("hourly")
-    if not reasons:
+    if not reasons and orca == old_orca:
         return
-    log(
-        f"[engine workspace] projects={len(roots)} orca={orca or 'none'} "
-        f"reason={','.join(reasons)}"
-    )
+    if reasons:
+        log(
+            f"[engine workspace] projects={len(roots)} orca={orca or 'none'} "
+            f"reason={','.join(reasons)}"
+        )
     if roots or prior is not None:
         with private_umask():
             write_atomic(
@@ -144,7 +146,9 @@ def _note_discovery(
                     "schema_version": 1,
                     "roots": roots,
                     "orca": orca,
-                    "logged_at": iso_utc(now),
+                    "logged_at": iso_utc(now)
+                    if reasons
+                    else (prior or {}).get("logged_at"),
                 },
             )
 
diff --git a/tests/engine/test_workspace.py b/tests/engine/test_workspace.py
index e0d963512..e935820cc 100644
--- a/tests/engine/test_workspace.py
+++ b/tests/engine/test_workspace.py
@@ -404,6 +404,28 @@ def test_orca_failing_after_ok_writes_one_line_and_missing_is_silent(ws):
     assert lines == []
 
 
+def test_the_first_ok_after_a_run_with_no_orca_is_remembered_without_a_line(ws):
+    a = make_checkout(ws, "a")
+    lines: list[str] = []
+
+    def go(orca):
+        lines.clear()
+        run(
+            ws,
+            Runner(),
+            find=Finder([a], orca=orca),
+            log=lines.append,
+            now=lambda: T0,
+        )
+
+    go("missing")  # the first run: one line for the new set, no Orca state remembered
+    assert len(lines) == 1
+    go("ok")  # remembered, but it is not a change between ok and failed
+    assert lines == []
+    go("failed")
+    assert len(lines) == 1 and "orca_failed" in lines[0]
+
+
 def test_a_line_comes_once_an_hour_while_there_are_projects(ws):
     a = make_checkout(ws, "a")
     lines: list[str] = []
Earlier blocking findings of this start (empty on the first review): F1.1 (blocking, B4, T4.AC7, family quiet-log-orca-memory) at=src/superclaude/cli/engine/workspace.py:126-133: the Orca state is stored only when some other reason fires, so ok then failed is missed after a first run with Orca missing. The fix remembers the latest seen ok or failed state when it differs from the stored one, even without another reason, and writes the file in that case.
Saved-probe re-check hit locations (may be empty): Probe probe-1-1 (family quiet-log-orca-memory), command: grep -n -E 'old_o.ca|o.ca_states|"o.ca"' src/superclaude/cli/engine/workspace.py
hits now: workspace.py:108, 122, 123, 124, 128, 134, 148, 180, 182, 188
coupled sites to re-check: the early return at workspace.py:134, the write condition near workspace.py:140 and the docstring of _note_discovery (workspace.py:113-119)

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
