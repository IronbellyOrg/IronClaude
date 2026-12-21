c39077aac241640169a8034180e2981725624002
Review one task for spec compliance.

Task brief: Task 1: Skip git-tracked names in `_trim_history`. Change `_trim_history` in src/superclaude/cli/sweep/commands.py so it never unlinks a file that git tracks. Read git's tracked list lazily, once, at the first file that would be deleted (after the `old` check and the regular-file check, before `os.unlink`): call `probes._git(output_dir, *probes.LS_FILES, timeout=10.0, binary=True)`, split the bytes on NUL into a set, and skip a name when `os.fsencode(name)` is in that set. The working directory is `output_dir`. When `probes._git` raises `probes.GitCallFailed`, stop deleting and return the lines already collected plus one line `[sweep publish] could not remove old report: <sanitize(exc)>`, the same shape as the existing lines. A tick with nothing old makes no git call. Mark the 10-second timeout with a short comment saying it is a literal with no shared constant. `module._trim` and its callers are not edited.
Acceptance criteria:
- T1.AC1: An old report-named regular file that git lists as tracked is never unlinked, whether it is reached by `sweep run` or by the engine tick.
- T1.AC2: An old untracked report-named regular file is still removed after `HISTORY_RETENTION_SECONDS` (3600 s), and the newest report pair is still kept when `keep_newest` is set.
- T1.AC3: When the tracked-list call raises `probes.GitCallFailed`, nothing further is deleted and the returned tuple holds exactly one added line starting with `[sweep publish] could not remove old report:`.
- T1.AC4: `git ls-files -z` is invoked with `output_dir` as its working directory and no argument other than the existing allow-listed pair; `probes.ALLOWED_GIT` is byte-for-byte unchanged and tests/sweep/test_probes_allowlist.py still passes.
- T1.AC5: The `_trim_history` signature, `module._trim` and the module-level patch points named in module.py:10-13 are unchanged; `uv run pytest tests/sweep/test_module_stages.py tests/sweep/test_cli_contract.py -v` passes without edits to those files.
Global constraints: Change only the files named in the tasks: `src/superclaude/cli/sweep/commands.py`, the sweep tests named in the plan, and `docs/developer-guide/sweep-engine.md`. Add no git argument: `probes.ALLOWED_GIT` (src/superclaude/cli/sweep/probes.py:99-111) and its pinned tests stay unchanged. Leave the four committed reports under `.dev/sweeps/` in place; do not move, delete or untrack them. Keep the `_trim_history` signature and the way `run` and the tick call it (src/superclaude/cli/sweep/module.py:139-144). A failed or incomplete git check must never permit a deletion.
Start sha: c39077aac241640169a8034180e2981725624002
Diff against the start snapshot: (from `git diff c39077aac241640169a8034180e2981725624002 -- src/superclaude/cli/sweep/commands.py`; the tree is in /home/coder/workspaces/worktrees/IronClaude/issue-1278)
@@ -485,9 +485,12 @@ def _trim_history(
-    ``latest.json`` still names that one (issue 1347).
+    ``latest.json`` still names that one (issue 1347). A report that git tracks is never
+    removed: the tracked list is read once, at the first file that would go, and if git cannot
+    give it nothing more is removed and one stderr line says so (issue 1278).
     """
     cutoff = now.timestamp() - retention
+    tracked: set[bytes] | None = None
@@ -525,9 +528,23 @@ def _trim_history(
         try:
             if not stat.S_ISREG(os.lstat(path).st_mode):
                 continue
+            if tracked is None:
+                # shortcut: the 10 s limit is a literal, probes keeps no shared constant for it;
+                # upgrade if the git calls ever get one.
+                listing = probes._git(
+                    output_dir, *probes.LS_FILES, timeout=10.0, binary=True
+                )
+                tracked = set(listing.split(b"\0"))
+            if os.fsencode(name) in tracked:
+                continue
             os.unlink(path)
         except FileNotFoundError:
             continue
+        except probes.GitCallFailed as exc:
+            return (
+                *failed,
+                f"[sweep publish] could not remove old report: {sanitize(exc)}",
+            )
         except OSError:
Codegraph context: index_state: fresh, checked_at: 2026-12-20T23:40:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1278, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1278. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: `module._trim` (module.py:139-144) reached from `output_step` (module.py:130) and `quiet_step` (module.py:228); three direct test callers in tests/sweep/test_quiet_publication.py (lines 196, 211, 221) call it without the git fake and are updated by Task 3, so they fail until then (expected, not a defect of this task).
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
