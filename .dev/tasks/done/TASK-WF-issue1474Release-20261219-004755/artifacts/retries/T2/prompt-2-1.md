9fa7d9300a990bf11231a08879c521b9c95d1413
Review one task for spec compliance.

Task brief: ## Task 2: Add the `commit` and `commit-docs` calls to the writer

Depends on: Task 1

In `scripts/release_prep_write.py` add two calls, both taking `X.Y.Z` and `--base REF` (the same `origin/<base>` value the skill passes to `release_prep.py check`). Git runs through `subprocess.run` with an argument list, never through a shell, and every path is its own argument after `--`. The five prep paths are `[*rp.PREP_PATHS, rp._notes_path(version)]`; the check is `rp.main(["check", version, "--base", base])` (add `"--docs"` for the docs call), which prints its `CHECK` lines and last line as it does today. A git error stops the call: print what git said and return 1; nothing is retried and no hook is skipped.

Call `commit` (the prep commit): run the check; on a nonzero result return 1 and leave the last line the check printed, so a failed leg reads `RELEASE_PREP CHECK_FAILED ... leg=<leg>`. When `git status --porcelain=v1 -z -- <five paths>` lists nothing, the prep is already committed: print that and return 0. Otherwise `git add -- <five paths>`, run the check again (so the scope leg reads what is staged), then `git commit -m "chore(release): prepare X.Y.Z" -- <five paths>`. The pathspec form is used every time, so task files staged under `.dev/tasks/` stay staged and out of the commit, and a prep that changed fewer than five paths works the same way.

Call `commit-docs` (the docs commit): when `rp._docs_commit(<base without the origin/ prefix>, version)` is true, print that the docs commit exists and return 0. Run `git diff --quiet HEAD -- <five paths>`; a nonzero exit means the docs update changed a file prep owns: print it and return 1 (nothing restored). Read the paths from `git status --porcelain=v1 -z --untracked-files=all` as bytes, decode each with `os.fsdecode`, split on NUL, and for an entry whose status letter is `R` or `C` also take the next entry (a rename is the new path then the old path, and both are passed); drop every path under `.dev/`. With no path left, print that the docs update wrote nothing and return 1. Then `git add -- <paths>`, run the check with `--docs` (a nonzero result returns 1 with nothing unstaged and no repair), and `git commit -m "docs(release): sync the docs of X.Y.Z" -- <paths>`.

Acceptance criteria:
- T2.AC1: `commit` never puts a path outside the five prep paths into the prep commit, and a staged task file is still staged after it; `commit-docs` never puts a prep path into the docs commit, and a staged task file is still staged after it.
- T2.AC2: The order is check, stage, check, commit in `commit`, and byte check, stage, check `--docs`, commit in `commit-docs`; no commit is made when a check fails.
- T2.AC3: A rerun of either call after it finished makes no second commit and changes no file.
- T2.AC4: A path with spaces or shell characters, and both sides of a rename, reach git as separate arguments; no `shell=True` and no string built from a path appears in the file.
- T2.AC5: Start state: none, reads no runtime id at start: scripts/release_prep.py:1194
Global constraints: ## Constraints

- Build small (Clay's order, issue 1474): do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`. The shape and size models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`. Reuse first, delete first, smallest script, one small test per behaviour, script behaviour only, no test that pins skill or command wording, no test per error code, no matrix.
- Module list: one new file, `scripts/release_prep_write.py`. Test list: three new tests (the fixture goes into the existing `tests/release_prep/conftest.py`). Nothing else is new. No state file, no option nobody asked for, no new rules file.
- `scripts/release_prep.py` and `scripts/gen_retired_install_data.py` stay unchanged. The writer imports the first by name and runs the second as it is.
- Allowed files: the writer, `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, existing files under `tests/release_prep/`, only the prose pins of the removed text in `tests/skills/test_release_prep_protocol.py`, `tests/skills/test_release_prep_recovery.py`, `tests/skills/test_release_prep_runs_post_release.py`, `tests/skills/test_worker_contract.py` and `tests/docs/test_release_procedure.py`, and one `CHANGELOG.md` entry under `[Unreleased]`. Stop and ask before leaving this list. `docs/developer-guide/release-procedure.md` and `docs/developer-guide/release-pipeline.md` are not in it and stay as they are.
- Plain English in every changed text; no em or en dashes. The `CHANGELOG.md` heading starts with one of the five labels.
- Edit skill files under `src/superclaude/`, then run `make sync-dev`; never stage `.claude/` files.
- The pull request states the lines added and removed (code and tests apart) and names what was reused: `_section`, `_tags`, `_docs_commit`, `_notes_path`, `PREP_PATHS`, `DOCS_TITLE_PREFIX` and `main` of `scripts/release_prep.py`, and `scripts/gen_retired_install_data.py`.
Start sha: 9fa7d9300a990bf11231a08879c521b9c95d1413
Diff against the start snapshot: diff --git a/scripts/release_prep_write.py b/scripts/release_prep_write.py
index a2caa97c1..49c60c491 100644
--- a/scripts/release_prep_write.py
+++ b/scripts/release_prep_write.py
@@ -2,10 +2,16 @@
 """Writer for /sc:release-prep: the fixed edits of a release prep and its two commits.
 
 Calls, each safe to rerun (what is already done stays as it is):
-  edit X.Y.Z    set the version in two files, cut the changelog, regenerate the retire data
-
-scripts/release_prep.py stays read-only and owns every rule and every check; this script
-imports it by name and only writes. The release notes are written by the session, not here.
+  edit X.Y.Z                    set the version in two files, cut the changelog, regenerate
+                                the retire data
+  commit X.Y.Z --base REF       check, stage the five prep paths, check, make the prep commit
+  commit-docs X.Y.Z --base REF  check the five paths are untouched, stage what the docs update
+                                wrote, check --docs, make the docs commit
+
+REF is the ref release_prep.py check takes (origin/<development branch>). scripts/release_prep.py
+stays read-only and owns every rule and every check; this script imports it by name and only
+writes. The release notes are written by the session, not here. A failed check leaves the
+last line release_prep.py printed; git runs with an argument list, never through a shell.
 Python 3.10, standard library only.
 """
 
@@ -13,6 +19,7 @@ from __future__ import annotations
 
 import argparse
 import datetime
+import os
 import re
 import subprocess
 import sys
@@ -104,16 +111,107 @@ def edit(version: str) -> int:
     return 0
 
 
+class _GitError(Exception):
+    pass
+
+
+def _git(
+    *args: str, ok: tuple[int, ...] = (0,), show: bool = False
+) -> subprocess.CompletedProcess:
+    """Run git with an argument list; an exit outside `ok` stops the call with what git said.
+    `show` lets git print its own output (a commit's hook messages) instead of capturing it."""
+    done = subprocess.run(["git", *args], capture_output=not show)
+    if done.returncode not in ok:
+        said = (done.stderr or b"").decode(errors="replace").strip()
+        raise _GitError(f"git {args[0]} failed (exit {done.returncode}) {said}".strip())
+    return done
+
+
+def _prep_paths(version: str) -> list[str]:
+    return [*rp.PREP_PATHS, rp._notes_path(version)]
+
+
+def commit(version: str, base: str) -> int:
+    paths = _prep_paths(version)
+    if rp.main(["check", version, "--base", base]):
+        return 1
+    if not _git("status", "--porcelain=v1", "-z", "--", *paths).stdout:
+        print("release_prep_write: the prep is already committed")
+        return 0
+    _git("add", "--", *paths)
+    if rp.main(["check", version, "--base", base]):  # the scope leg now reads the index
+        return 1
+    # The pathspec form leaves staged task files under .dev/tasks/ staged and out of the commit.
+    _git("commit", "-m", rp.TITLE_PREFIX + version, "--", *paths, show=True)
+    print("release_prep_write: prep commit made")
+    return 0
+
+
+def _docs_paths() -> tuple[list[str], list[str]]:
+    """The paths to commit and the paths to stage, read from `git status -z`, minus .dev/.
+    A rename lists the new path, then the old one; the old one is already staged as removed,
+    so only the commit takes it."""
+    listing = _git("status", "--porcelain=v1", "-z", "--untracked-files=all")
+    entries = listing.stdout.split(b"\0")
+    commit, stage, i = [], [], 0
+    while i < len(entries):
+        entry = os.fsdecode(entries[i])
+        i += 1
+        if not entry:
+            continue
+        commit.append(entry[3:])
+        stage.append(entry[3:])
+        if entry[0] in "RC" or entry[1] in "RC":
+            commit.append(os.fsdecode(entries[i]))
+            i += 1
+    return (
+        [path for path in commit if not path.startswith(".dev/")],
+        [path for path in stage if not path.startswith(".dev/")],
+    )
+
+
+def commit_docs(version: str, base: str) -> int:
+    done = rp._docs_commit(base.removeprefix("origin/"), version)
+    if done is None:
+        return _fail("git log failed, so the state of the docs commit is unknown")
+    if done:
+        print("release_prep_write: the docs commit already exists")
+        return 0
+    if _git(
+        "diff", "--quiet", "HEAD", "--", *_prep_paths(version), ok=(0, 1)
+    ).returncode:
+        return _fail("the docs update changed a file prep owns; nothing was restored")
+    commit_paths, stage_paths = _docs_paths()
+    if not commit_paths:
+        return _fail("the docs update wrote nothing to commit")
+    _git("add", "--", *stage_paths)
+    if rp.main(["check", version, "--base", base, "--docs"]):
+        return 1
+    _git("commit", "-m", rp.DOCS_TITLE_PREFIX + version, "--", *commit_paths, show=True)
+    print("release_prep_write: docs commit made")
+    return 0
+
+
 def main(argv: list[str] | None = None) -> int:
     parser = argparse.ArgumentParser(
         prog="release_prep_write.py", description=__doc__.split("\n\n")[0]
     )
     sub = parser.add_subparsers(dest="call", required=True)
     sub.add_parser("edit").add_argument("version")
+    for name in ("commit", "commit-docs"):
+        call = sub.add_parser(name)
+        call.add_argument("version")
+        call.add_argument("--base", required=True)
     args = parser.parse_args(argv)
     if not rp._VERSION.fullmatch(args.version):
         parser.error(f"{args.version!r} is not N.N.N (no leading v)")
-    return edit(args.version)
+    if args.call == "edit":
+        return edit(args.version)
+    run = commit if args.call == "commit" else commit_docs
+    try:
+        return run(args.version, args.base)
+    except _GitError as error:  # nothing is retried and no hook is skipped
+        return _fail(str(error))
 
 
 if __name__ == "__main__":


Codegraph context: index_state: fresh; checked_at: 2026-12-19T00:55:34Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1474; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1474
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none: the calls are not imported by anything; scripts/release_prep.py and scripts/gen_retired_install_data.py are unchanged

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/scripts/release_prep_write.py b/scripts/release_prep_write.py
index b1121d7c0..49c60c491 100644
--- a/scripts/release_prep_write.py
+++ b/scripts/release_prep_write.py
@@ -111,8 +111,20 @@ def edit(version: str) -> int:
     return 0
 
 
-def _git(*args: str, capture: bool = False) -> subprocess.CompletedProcess:
-    return subprocess.run(["git", *args], capture_output=capture)
+class _GitError(Exception):
+    pass
+
+
+def _git(
+    *args: str, ok: tuple[int, ...] = (0,), show: bool = False
+) -> subprocess.CompletedProcess:
+    """Run git with an argument list; an exit outside `ok` stops the call with what git said.
+    `show` lets git print its own output (a commit's hook messages) instead of capturing it."""
+    done = subprocess.run(["git", *args], capture_output=not show)
+    if done.returncode not in ok:
+        said = (done.stderr or b"").decode(errors="replace").strip()
+        raise _GitError(f"git {args[0]} failed (exit {done.returncode}) {said}".strip())
+    return done
 
 
 def _prep_paths(version: str) -> list[str]:
@@ -123,36 +135,39 @@ def commit(version: str, base: str) -> int:
     paths = _prep_paths(version)
     if rp.main(["check", version, "--base", base]):
         return 1
-    if not _git("status", "--porcelain=v1", "-z", "--", *paths, capture=True).stdout:
+    if not _git("status", "--porcelain=v1", "-z", "--", *paths).stdout:
         print("release_prep_write: the prep is already committed")
         return 0
-    if _git("add", "--", *paths).returncode:
-        return _fail("git add failed")
+    _git("add", "--", *paths)
     if rp.main(["check", version, "--base", base]):  # the scope leg now reads the index
         return 1
     # The pathspec form leaves staged task files under .dev/tasks/ staged and out of the commit.
-    if _git("commit", "-m", rp.TITLE_PREFIX + version, "--", *paths).returncode:
-        return _fail("git commit failed; nothing is retried and no hook is skipped")
+    _git("commit", "-m", rp.TITLE_PREFIX + version, "--", *paths, show=True)
     print("release_prep_write: prep commit made")
     return 0
 
 
-def _docs_paths() -> list[str]:
-    """Paths of `git status -z` (a rename gives the new path, then the old one), minus .dev/."""
-    entries = _git(
-        "status", "--porcelain=v1", "-z", "--untracked-files=all", capture=True
-    ).stdout.split(b"\0")
-    paths, i = [], 0
+def _docs_paths() -> tuple[list[str], list[str]]:
+    """The paths to commit and the paths to stage, read from `git status -z`, minus .dev/.
+    A rename lists the new path, then the old one; the old one is already staged as removed,
+    so only the commit takes it."""
+    listing = _git("status", "--porcelain=v1", "-z", "--untracked-files=all")
+    entries = listing.stdout.split(b"\0")
+    commit, stage, i = [], [], 0
     while i < len(entries):
         entry = os.fsdecode(entries[i])
         i += 1
         if not entry:
             continue
-        paths.append(entry[3:])
+        commit.append(entry[3:])
+        stage.append(entry[3:])
         if entry[0] in "RC" or entry[1] in "RC":
-            paths.append(os.fsdecode(entries[i]))
+            commit.append(os.fsdecode(entries[i]))
             i += 1
-    return [path for path in paths if not path.startswith(".dev/")]
+    return (
+        [path for path in commit if not path.startswith(".dev/")],
+        [path for path in stage if not path.startswith(".dev/")],
+    )
 
 
 def commit_docs(version: str, base: str) -> int:
@@ -162,17 +177,17 @@ def commit_docs(version: str, base: str) -> int:
     if done:
         print("release_prep_write: the docs commit already exists")
         return 0
-    if _git("diff", "--quiet", "HEAD", "--", *_prep_paths(version)).returncode:
+    if _git(
+        "diff", "--quiet", "HEAD", "--", *_prep_paths(version), ok=(0, 1)
+    ).returncode:
         return _fail("the docs update changed a file prep owns; nothing was restored")
-    paths = _docs_paths()
-    if not paths:
+    commit_paths, stage_paths = _docs_paths()
+    if not commit_paths:
         return _fail("the docs update wrote nothing to commit")
-    if _git("add", "--", *paths).returncode:
-        return _fail("git add failed")
+    _git("add", "--", *stage_paths)
     if rp.main(["check", version, "--base", base, "--docs"]):
         return 1
-    if _git("commit", "-m", rp.DOCS_TITLE_PREFIX + version, "--", *paths).returncode:
-        return _fail("git commit failed; nothing is retried and no hook is skipped")
+    _git("commit", "-m", rp.DOCS_TITLE_PREFIX + version, "--", *commit_paths, show=True)
     print("release_prep_write: docs commit made")
     return 0
 
@@ -192,7 +207,11 @@ def main(argv: list[str] | None = None) -> int:
         parser.error(f"{args.version!r} is not N.N.N (no leading v)")
     if args.call == "edit":
         return edit(args.version)
-    return (commit if args.call == "commit" else commit_docs)(args.version, args.base)
+    run = commit if args.call == "commit" else commit_docs
+    try:
+        return run(args.version, args.base)
+    except _GitError as error:  # nothing is retried and no hook is skipped
+        return _fail(str(error))
 
 
 if __name__ == "__main__":

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=scripts/release_prep_write.py:126 anchor="A git error stops the call: print what git said and return 1" chk=n,n,n,y family=git-error-unchecked fix=check `.returncode` of each captured git call (the status at :126, the status in `_docs_paths` at :142-144, and the `git diff --quiet` at :165, where only 1 means changed and other codes are errors), print the decoded `stderr`, and return 1 covers="A git error stops the call: print what git said and return 1" first=A1 origin=new: `capture=True` hides git's stderr and the return code is never read. A failed `git status` at :126 gives empty stdout, so `commit` prints "already committed" and returns 0. A failed `git status` in `_docs_paths` gives an empty list, which reads as "wrote nothing". A `git diff` error is reported as "changed a file prep owns".

Saved-probe re-check hit locations (may be empty): 98:    if subprocess.run(command).returncode:
124:    if done.returncode not in ok:
126:        raise _GitError(f"git {args[0]} failed (exit {done.returncode}) {said}".strip())
138:    if not _git("status", "--porcelain=v1", "-z", "--", *paths).stdout:
155:    entries = listing.stdout.split(b"\0")
182:    ).returncode:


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
