fcb85372c88717cda16389afc1fbb5350bf912a3
Review one task for spec compliance.

Task brief: ## Task 2: Add the `anchor` subcommand and the anchor fields of `baseline`

Depends on: Task 1

Section 4.2 and test group 7.1 (anchor file, cases 1 to 3). In `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` add `cmd_anchor` and register `anchor` in `COMMANDS`; update the module docstring to list `anchor` and its output. `anchor <version> --commit <ref>` resolves `<ref>` with `git rev-parse --verify --quiet "<ref>^{commit}"`; reads the package version at that commit from `pyproject.toml`, `package.json` and `Cargo.toml` with `git show`; reads the default branch live as `_default_branch()` does, fetches it into `refs/remotes/origin/<branch>` with the explicit mapping `cmd_lineage` uses, and tests `git merge-base --is-ancestor refs/remotes/origin/<branch> <commit>`. It prints one line `RESOLVE anchor <WORD> ...` with the words `ANCHOR_OK`, `ANCHOR_BAD_REF`, `ANCHOR_WRONG_VERSION` (with `found=`) and `ANCHOR_VERSION_UNKNOWN`, and for `ANCHOR_OK` the keys `commit`, `version`, `lineage` (`passed`, `failed` or `unverified`, with `reason=` when unverified), `default_branch` and `source`. Extend `cmd_baseline` so a `FOUND` line also carries `anchor_commit=<sha>` and `anchor_check=OBJECT_OK|OBJECT_MISSING` (`git cat-file -e <sha>^{commit}`) when the chosen manifest has a 40-hex `anchor_commit`; a manifest without the key prints neither and the tag fallback of today is unchanged. Create `tests/skills/test_post_release_anchor.py` with real temporary git repositories in the style of `tests/skills/test_post_release_resolve.py`; read that file and `tests/skills/post_release_fixtures.py` first.

Acceptance criteria:
- `anchor` on an untagged commit whose `pyproject.toml` holds the version prints `ANCHOR_OK` with `lineage=passed` when the commit contains the remote default-branch tip, `lineage=failed` when its history lacks it, and `lineage=unverified` with a `reason=` when the fetch fails or the answer is the offline fallback; a ref that is not a commit prints `ANCHOR_BAD_REF`; a commit holding another version prints `ANCHOR_WRONG_VERSION found=<v>`; a commit with no package metadata prints `ANCHOR_VERSION_UNKNOWN`; the same checks pass for `package.json` and `Cargo.toml`.
- `baseline` prints `anchor_commit=` with `anchor_check=OBJECT_OK` for a manifest with a valid anchor whose object exists and `OBJECT_MISSING` when it does not, and prints neither key for a manifest without one (the 6.4.0 and 6.4.1 manifests under `docs/testing/` still produce today's line).
- The new cases fail on the unchanged script (`anchor` exits 2) and pass after the change; `tests/skills/test_post_release_resolve.py` still passes.
- The script still calls git with an argument list and no shell, prints one line per call for these two subcommands, and writes nothing except the one fetch `cmd_lineage` already does.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:649

AC ids (in source order):
T2.AC1: `anchor` on an untagged commit whose `pyproject.toml` holds the version prints `ANCHOR_OK` with `lineage=passed` when th
T2.AC2: `baseline` prints `anchor_commit=` with `anchor_check=OBJECT_OK` for a manifest with a valid anchor whose object exists 
T2.AC3: The new cases fail on the unchanged script (`anchor` exits 2) and pass after the change; `tests/skills/test_post_release
T2.AC4: The script still calls git with an argument list and no shell, prints one line per call for these two subcommands, and w
T2.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:649
Global constraints: - `./source.md` is the spec: sections 0 to 11 of the design plus a "Revision 1" section at its end that wins where it differs. A reference such as "section 5.2" means a section of that file. Line numbers in it are from `origin/integration` at acc38359b and are re-read in the live file before any edit relies on them.
- Edit only tracked repository files: skills, commands, refs, templates and scripts under `src/superclaude/`, `scripts/release_prep.py`, `docs/`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `README.md`, `CHANGELOG.md`, and tests under `tests/`. Never edit or stage a generated `.claude/` copy, except Task 1's one retry, restored with `make sync-dev` (finding N3): after editing `src/superclaude/` run `make sync-dev`, then `make verify-sync`. Never edit anything under the user's `~/.claude/` folder.
- Installed skill and command text never types a literal branch name (`integration`, `master`, `main`), never names a `src/superclaude/...` path (the prep skill's two pinned paths are the only exception), and prints no command for a person to run post-release. New or edited lines hold no em dash or en dash; untouched lines of the post-release command, skill, refs and templates keep theirs, and the staging guardrail line of the post-release skill is a worker-contract key (`tests/skills/test_worker_contract.py:3869-3871`) kept word for word.
- Every test of a new behavior is run first on the unchanged code and seen to fail (save the failing output under `./artifacts/t<N>-red.log`). A case that already passes on today's code (for example a usage error argparse already gives) is a regression guard: it is labelled as one and is not recorded as failing first. A new test reads only files tracked in the pull request, never `.dev/`. No test or text adds a size, line-count or file-count limit.
- Read each existing test file named in a task before editing it; a test that pins old wording changes deliberately with the new contract.
- Use UV for Python (`uv run pytest ...`). Do not use `rm`. Python helper scripts keep the read-only rules they have today (the same git read verbs).
- Text written for people names things by what they are and never by a bare issue or pull request number.
- Nothing in this build is a real release run, and nobody merges the pull request. The model run of `/sc:release-prep` on a scratch repository is an after-merge handoff: the build records it as a handoff in `.dev/issues/1374/progress.md` and does not run it. The final report and the pull request body list what is not proven: nested helper agents beyond the dry run, run time and permission prompts, install by tag name, and real install evidence (which only release testing's own rows give).
- End gates, run once after the last task and compared against a clean checkout of `origin/integration` made with `git worktree add` under a `mktemp -d` folder: `uv run pytest tests/release_prep tests/skills/test_release_prep_protocol.py tests/skills/test_post_release_base_branch.py tests/commands/test_release_prep_command.py tests/docs/test_release_procedure.py -v`, `uv run pytest tests/skills/test_release_testing_e2e_install.py -v` (report skips; never call it a real install proof), `make test`, `make lint`, `make sync-dev` then `make verify-sync`, `make verify-deps`, `make lint-architecture`, and `git diff --check`.
- One pull request into the development branch through `/sc:pr-submit --monitor 3`, never a hand-made `gh pr create`, never stacked on another pull request.
- Task 10 removed 17 Dec 9:45 AM Central by the coordinator: its scratch-clone setup failed review twice (R1, then F1 and F2); the two script changes it proved are covered by the unit tests of Tasks 7 and 8, and stage 6 runs the real /sc:release-prep on a scratch repository after the merge. Later tasks were renumbered down by one (the release-testing task is now Task 10).
Start sha: fcb85372c88717cda16389afc1fbb5350bf912a3
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t2-green.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t2-green.log
new file mode 100644
index 000000000..6550dbe93
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t2-green.log
@@ -0,0 +1,16 @@
+# green run, Task 2 (after format)
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.4.1
+collected 124 items
+
+tests/skills/test_post_release_anchor.py ...............                 [ 12%]
+tests/skills/test_post_release_resolve.py .............................. [ 36%]
+.........                                                                [ 43%]
+tests/skills/test_post_release_manifest.py ............................. [ 66%]
+.........................................                                [100%]
+
+============================= 124 passed in 15.97s =============================
diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t2-red.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t2-red.log
new file mode 100644
index 000000000..fdbbe09a9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t2-red.log
@@ -0,0 +1,114 @@
+# red run of tests/skills/test_post_release_anchor.py on the unchanged resolve.py (Task 2)
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.4.1
+collected 15 items
+
+tests/skills/test_post_release_anchor.py FFFFFFFFF.FFF..                 [100%]
+
+=================================== FAILURES ===================================
+__ test_anchor_on_an_untagged_commit_that_holds_the_default_branch_tip_passes __
+tests/skills/test_post_release_anchor.py:51: in test_anchor_on_an_untagged_commit_that_holds_the_default_branch_tip_passes
+    word, fields = _anchor(repos, "v2.0.0", commit)
+tests/skills/test_post_release_anchor.py:34: in _anchor
+    sub, word, fields, code = run_resolve(
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: one of: tag, lineage, baseline, stub, finish\n'
+_______ test_anchor_whose_history_lacks_the_default_branch_tip_is_failed _______
+tests/skills/test_post_release_anchor.py:66: in test_anchor_whose_history_lacks_the_default_branch_tip_is_failed
+    word, fields = _anchor(repos, "v2.0.0", commit)
+tests/skills/test_post_release_anchor.py:34: in _anchor
+    sub, word, fields, code = run_resolve(
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: one of: tag, lineage, baseline, stub, finish\n'
+________________ test_anchor_is_unverified_when_the_fetch_fails ________________
+tests/skills/test_post_release_anchor.py:75: in test_anchor_is_unverified_when_the_fetch_fails
+    word, fields = _anchor(repos, "v2.0.0", commit)
+tests/skills/test_post_release_anchor.py:34: in _anchor
+    sub, word, fields, code = run_resolve(
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: one of: tag, lineage, baseline, stub, finish\n'
+_________________ test_anchor_that_is_not_a_commit_is_bad_ref __________________
+tests/skills/test_post_release_anchor.py:84: in test_anchor_that_is_not_a_commit_is_bad_ref
+    word, fields = _anchor(repos, "v2.0.0", "no-such-ref")
+tests/skills/test_post_release_anchor.py:34: in _anchor
+    sub, word, fields, code = run_resolve(
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: one of: tag, lineage, baseline, stub, finish\n'
+_____________ test_anchor_holding_another_version_is_wrong_version _____________
+tests/skills/test_post_release_anchor.py:91: in test_anchor_holding_another_version_is_wrong_version
+    word, fields = _anchor(repos, "v2.0.0", commit)
+tests/skills/test_post_release_anchor.py:34: in _anchor
+    sub, word, fields, code = run_resolve(
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: one of: tag, lineage, baseline, stub, finish\n'
+___________ test_anchor_with_no_package_metadata_is_version_unknown ____________
+tests/skills/test_post_release_anchor.py:99: in test_anchor_with_no_package_metadata_is_version_unknown
+    word, fields = _anchor(repos, "v2.0.0", commit)
+tests/skills/test_post_release_anchor.py:34: in _anchor
+    sub, word, fields, code = run_resolve(
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: one of: tag, lineage, baseline, stub, finish\n'
+_ test_anchor_reads_the_version_of_each_packaging_manifest[package.json-{"name": "x", "version": "2.0.0"}] _
+tests/skills/test_post_release_anchor.py:115: in test_anchor_reads_the_version_of_each_packaging_manifest
+    word, fields = _anchor(repos, "v2.0.0", commit)
+tests/skills/test_post_release_anchor.py:34: in _anchor
+    sub, word, fields, code = run_resolve(
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: one of: tag, lineage, baseline, stub, finish\n'
+_ test_anchor_reads_the_version_of_each_packaging_manifest[Cargo.toml-[package]\nname = "x"\nversion = "2.0.0"\n] _
+tests/skills/test_post_release_anchor.py:115: in test_anchor_reads_the_version_of_each_packaging_manifest
+    word, fields = _anchor(repos, "v2.0.0", commit)
+tests/skills/test_post_release_anchor.py:34: in _anchor
+    sub, word, fields, code = run_resolve(
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: one of: tag, lineage, baseline, stub, finish\n'
+_ test_anchor_reads_the_version_of_each_packaging_manifest[pyproject.toml-[project]\nname = "x"\nversion = "2.0.0"\n] _
+tests/skills/test_post_release_anchor.py:115: in test_anchor_reads_the_version_of_each_packaging_manifest
+    word, fields = _anchor(repos, "v2.0.0", commit)
+tests/skills/test_post_release_anchor.py:34: in _anchor
+    sub, word, fields, code = run_resolve(
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: one of: tag, lineage, baseline, stub, finish\n'
+_______________ test_anchor_writes_nothing_but_the_tracking_ref ________________
+tests/skills/test_post_release_anchor.py:145: in test_anchor_writes_nothing_but_the_tracking_ref
+    _anchor(repos, "v2.0.0", commit)
+tests/skills/test_post_release_anchor.py:34: in _anchor
+    sub, word, fields, code = run_resolve(
+tests/skills/post_release_fixtures.py:119: in run_resolve
+    assert len(lines) == 1, (
+E   AssertionError: expected one result line, got '' / 'usage error: one of: tag, lineage, baseline, stub, finish\n'
+______ test_baseline_prints_the_stored_anchor_and_that_its_object_exists _______
+tests/skills/test_post_release_anchor.py:167: in test_baseline_prints_the_stored_anchor_and_that_its_object_exists
+    assert fields["anchor_commit"] == commit
+E   KeyError: 'anchor_commit'
+_________ test_baseline_says_when_the_stored_anchor_object_is_missing __________
+tests/skills/test_post_release_anchor.py:176: in test_baseline_says_when_the_stored_anchor_object_is_missing
+    assert fields["anchor_commit"] == SHA_A
+E   KeyError: 'anchor_commit'
+=========================== short test summary info ============================
+FAILED tests/skills/test_post_release_anchor.py::test_anchor_on_an_untagged_commit_that_holds_the_default_branch_tip_passes
+FAILED tests/skills/test_post_release_anchor.py::test_anchor_whose_history_lacks_the_default_branch_tip_is_failed
+FAILED tests/skills/test_post_release_anchor.py::test_anchor_is_unverified_when_the_fetch_fails
+FAILED tests/skills/test_post_release_anchor.py::test_anchor_that_is_not_a_commit_is_bad_ref
+FAILED tests/skills/test_post_release_anchor.py::test_anchor_holding_another_version_is_wrong_version
+FAILED tests/skills/test_post_release_anchor.py::test_anchor_with_no_package_metadata_is_version_unknown
+FAILED tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[package.json-{"name": "x", "version": "2.0.0"}]
+FAILED tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[Cargo.toml-[package]\nname = "x"\nversion = "2.0.0"\n]
+FAILED tests/skills/test_post_release_anchor.py::test_anchor_reads_the_version_of_each_packaging_manifest[pyproject.toml-[project]\nname = "x"\nversion = "2.0.0"\n]
+FAILED tests/skills/test_post_release_anchor.py::test_anchor_writes_nothing_but_the_tracking_ref
+FAILED tests/skills/test_post_release_anchor.py::test_baseline_prints_the_stored_anchor_and_that_its_object_exists
+FAILED tests/skills/test_post_release_anchor.py::test_baseline_says_when_the_stored_anchor_object_is_missing
+========================= 12 failed, 3 passed in 2.08s =========================
diff --git a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
index dc51caf27..251003ecc 100755
--- a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
+++ b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
@@ -8,8 +8,15 @@ re-derives by hand what this script decided.
   tag <version>        read-only: is the tag the published tag (local and origin, by commit)?
   lineage <version> [--refresh]
                        default branch (read live), fetch, and is the tag on that branch?
+  anchor <version> --commit <ref>
+                       is the commit a real commit, does it hold this version, and does it
+                       contain the default branch tip (ANCHOR_OK, ANCHOR_BAD_REF,
+                       ANCHOR_WRONG_VERSION, ANCHOR_VERSION_UNKNOWN); it fetches that one branch,
+                       see Writes below
   baseline <version> [--output <dir>] [--also <dir>]... [--default-branch <name>]
-                       the highest earlier release whose manifest is a usable baseline
+                       the highest earlier release whose manifest is a usable baseline; a FOUND
+                       line also carries `anchor_commit=` and `anchor_check=` when that manifest
+                       stores a 40-hex anchor commit
   stub <version> --dir <output-dir> --templates <skill base>/templates
                        the two output files, `incomplete`, before any scanning starts
   finish <version> --dir <output-dir> --lineage <passed|failed|unverified>
@@ -17,6 +24,8 @@ re-derives by hand what this script decided.
 
 Writes: `tag` and `baseline` write nothing. `lineage` writes only remote-tracking refs and, when
 the tag is not local yet, that one tag (fetched without force, so a tag is never moved or deleted).
+`anchor` writes what its one fetch of the default branch brings in, as the first fetch of `lineage`
+does: that branch's remote-tracking ref and any origin tag git follows automatically with it.
 `stub` and `finish` write only the two output files (and their `.new` pair) in `--dir`, each through
 a new randomly named temporary file, and refuse (`output-symlink`) a `--dir` reached through a
 symlink or an output file that is one; a finished manifest is never overwritten, and nothing is
@@ -274,6 +283,105 @@ def cmd_lineage(args):
     emit("lineage", result, **out)
 
 
+# --- anchor ------------------------------------------------------------------------------------
+
+_ANCHOR_USAGE = "anchor <version> --commit <ref>"
+_TOML_TABLES = ("project", "package", "tool.poetry")
+
+
+def _toml_version(text):
+    """The `version = "..."` of the first package table (project, package, tool.poetry), or None."""
+    table = None
+    for line in text.splitlines():
+        stripped = line.strip()
+        if stripped.startswith("["):
+            table = stripped.strip("[]").strip()
+        elif table in _TOML_TABLES:
+            match = re.match(r"""^version\s*=\s*["']([^"']+)["']""", stripped)
+            if match:
+                return match.group(1)
+    return None
+
+
+def _version_at(commit):
+    """The version the package metadata holds at `commit` (read with `git show`), or None."""
+    for name in ("pyproject.toml", "package.json", "Cargo.toml"):
+        code, text, _ = git("show", f"{commit}:{name}")
+        if code != 0:
+            continue
+        if name == "package.json":
+            try:
+                data = json.loads(text)
+            except ValueError:
+                continue
+            found = data.get("version") if isinstance(data, dict) else None
+            found = found if isinstance(found, str) and found.strip() else None
+        else:
+            found = _toml_version(text)
+        if found:
+            return found
+    return None
+
+
+def cmd_anchor(args):
+    version, opts = _parse(args, ("--commit",), _ANCHOR_USAGE)
+    ref = opts["--commit"]
+    # a value that starts with `-` would be read by git as an option, never as a ref
+    commit = None if ref.startswith("-") else _local_commit(ref)
+    if not commit:
+        emit("anchor", "ANCHOR_BAD_REF", ref=ref)
+        return
+    found = _version_at(commit)
+    wanted = version[1:] if version.startswith("v") else version
+    if found is not None and found != wanted:
+        emit("anchor", "ANCHOR_WRONG_VERSION", commit=commit, found=found)
+        return
+    branch, source = _default_branch()
+    fetch_ok, fetch_error = bool(branch), "-"
+    if branch:
+        code, _, err = git(
+            "fetch", "origin", f"+refs/heads/{branch}:refs/remotes/origin/{branch}"
+        )
+        if code != 0:
+            fetch_ok, fetch_error = False, _first_line(err)
+    reason = None
+    if not branch:
+        reason = "no-default-branch"
+    elif not fetch_ok:
+        reason = "fetch-failed"
+    elif source != "live":
+        reason = "fallback-default-branch"
+    code = 128
+    if branch:
+        # "the anchor contains the default branch tip": the last release is in its history
+        code, _, _ = git(
+            "merge-base", "--is-ancestor", f"refs/remotes/origin/{branch}", commit
+        )
+    if reason is None and code == 0:
+        lineage = "passed"
+    elif reason is None and code == 1:
+        lineage = "failed"
+    else:
+        lineage = "unverified"
+        reason = reason or "ancestry-check-failed"
+    out = {
+        "commit": commit,
+        "version": found or "-",
+        "lineage": lineage,
+        "default_branch": branch or "-",
+        "source": source,
+    }
+    if reason:
+        out["reason"] = reason
+    if fetch_error != "-":
+        out["fetch_error"] = fetch_error
+    emit(
+        "anchor",
+        "ANCHOR_OK" if found else "ANCHOR_VERSION_UNKNOWN",
+        **out,
+    )
+
+
 # --- baseline ----------------------------------------------------------------------------------
 
 MANIFEST_NAME = "post-release-manifest.json"
@@ -448,6 +556,17 @@ def cmd_baseline(args):
         if check == "TAG_DIFFERS"
         else {}
     )
+    # A manifest written by an anchored run stores the commit it scanned: say whether that object is
+    # still here (a hand rebase or a squash can orphan it). A manifest without a 40-hex one prints
+    # neither key and the diff base stays the tag.
+    stored = (_read_manifest(path) or {}).get("anchor_commit")
+    anchor = {}
+    if isinstance(stored, str) and re.fullmatch(r"[0-9a-f]{40}", stored):
+        present = git("cat-file", "-e", f"{stored}^{{commit}}")[0] == 0
+        anchor = {
+            "anchor_commit": stored,
+            "anchor_check": "OBJECT_OK" if present else "OBJECT_MISSING",
+        }
     emit(
         "baseline",
         "FOUND",
@@ -456,6 +575,7 @@ def cmd_baseline(args):
         ties=len(group),
         tag_check=check,
         **commits,
+        **anchor,
         **report,
     )
 
@@ -649,6 +769,7 @@ def cmd_finish(args):
 COMMANDS = {
     "tag": cmd_tag,
     "lineage": cmd_lineage,
+    "anchor": cmd_anchor,
     "baseline": cmd_baseline,
     "stub": cmd_stub,
     "finish": cmd_finish,
diff --git a/tests/skills/test_post_release_anchor.py b/tests/skills/test_post_release_anchor.py
new file mode 100644
index 000000000..666e4d6d0
--- /dev/null
+++ b/tests/skills/test_post_release_anchor.py
@@ -0,0 +1,198 @@
+"""The anchor, stub, finish and drift answers of scripts/resolve.py (issue 1374).
+
+Every case runs the script against real git repositories: a local bare `origin`, a seed clone that
+pushes to it and a `work` clone the script runs in (tests/skills/post_release_fixtures.py). No
+network is used. A case of new behaviour fails first on the unchanged script (`anchor` is not a
+subcommand: exit 2); a case that already holds is labelled a regression guard in its docstring.
+"""
+
+import json
+import subprocess
+import sys
+
+import pytest
+
+from tests.skills.post_release_fixtures import (
+    SCRIPT,
+    env,
+    git,
+    make_repos,
+    run_resolve,
+)
+
+SHA_A = "a" * 40
+
+
+def _manifest(repos, folder, **fields):
+    """Write a complete manifest under docs/testing/<folder>/ of the work clone."""
+    data = {"version": folder, "tag": folder, "status": "complete", "schema_version": 2}
+    data.update(fields)
+    target = repos.work / "docs" / "testing" / folder
+    target.mkdir(parents=True, exist_ok=True)
+    path = target / "post-release-manifest.json"
+    path.write_text(json.dumps(data), encoding="utf-8")
+    return path
+
+
+def _anchor(repos, version, ref):
+    sub, word, fields, code = run_resolve(
+        repos.work, "anchor", version, "--commit", ref
+    )
+    assert sub == "anchor" and code == 0
+    return word, fields
+
+
+def _pyproject(version):
+    return f'[project]\nname = "x"\nversion = "{version}"\n'
+
+
+# --- anchor: the commit, its version and its lineage (test group 7.1, anchor file, cases 1 and 2) --
+
+
+def test_anchor_on_an_untagged_commit_that_holds_the_default_branch_tip_passes(
+    tmp_path,
+):
+    repos = make_repos(tmp_path)
+    commit = repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
+    word, fields = _anchor(repos, "v2.0.0", commit)
+    assert word == "ANCHOR_OK"
+    assert fields["commit"] == commit
+    assert fields["version"] == "2.0.0"
+    assert fields["lineage"] == "passed"
+    assert fields["default_branch"] == "prod"
+    assert fields["source"] == "live"
+    assert "reason" not in fields
+
+
+def test_anchor_whose_history_lacks_the_default_branch_tip_is_failed(tmp_path):
+    repos = make_repos(tmp_path)
+    commit = repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
+    repos.commit(repos.seed, "newer.txt")
+    repos.push_seed()  # the default branch moved on: the anchor is cut from history that lacks it
+    word, fields = _anchor(repos, "v2.0.0", commit)
+    assert word == "ANCHOR_OK"
+    assert fields["lineage"] == "failed"
+
+
+def test_anchor_is_unverified_when_the_fetch_fails(tmp_path):
+    repos = make_repos(tmp_path)
+    commit = repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
+    repos.break_origin()
+    word, fields = _anchor(repos, "v2.0.0", commit)
+    assert word == "ANCHOR_OK"
+    assert fields["lineage"] == "unverified"
+    assert fields["reason"]
+    assert fields["source"] == "fallback"
+
+
+def test_anchor_that_is_not_a_commit_is_bad_ref(tmp_path):
+    repos = make_repos(tmp_path)
+    word, fields = _anchor(repos, "v2.0.0", "no-such-ref")
+    assert word == "ANCHOR_BAD_REF"
+
+
+def test_anchor_holding_another_version_is_wrong_version(tmp_path):
+    repos = make_repos(tmp_path)
+    commit = repos.commit(repos.work, "pyproject.toml", _pyproject("1.9.0"))
+    word, fields = _anchor(repos, "v2.0.0", commit)
+    assert word == "ANCHOR_WRONG_VERSION"
+    assert fields["found"] == "1.9.0"
+
+
+def test_anchor_with_no_package_metadata_is_version_unknown(tmp_path):
+    repos = make_repos(tmp_path)
+    commit = repos.commit(repos.work, "notes.txt", "nothing here\n")
+    word, fields = _anchor(repos, "v2.0.0", commit)
+    assert word == "ANCHOR_VERSION_UNKNOWN"
+    assert fields["commit"] == commit
+
+
+@pytest.mark.parametrize(
+    "name,text",
+    [
+        ("package.json", json.dumps({"name": "x", "version": "2.0.0"})),
+        ("Cargo.toml", '[package]\nname = "x"\nversion = "2.0.0"\n'),
+        ("pyproject.toml", _pyproject("2.0.0")),
+    ],
+)
+def test_anchor_reads_the_version_of_each_packaging_manifest(tmp_path, name, text):
+    repos = make_repos(tmp_path)
+    commit = repos.commit(repos.work, name, text)
+    word, fields = _anchor(repos, "v2.0.0", commit)
+    assert (word, fields["version"]) == ("ANCHOR_OK", "2.0.0")
+    wrong = repos.commit(repos.work, name, text.replace("2.0.0", "1.0.0"))
+    word, fields = _anchor(repos, "v2.0.0", wrong)
+    assert (word, fields["found"]) == ("ANCHOR_WRONG_VERSION", "1.0.0")
+
+
+def test_anchor_without_arguments_is_a_usage_error(tmp_path):
+    """Regression guard: an unknown subcommand already exits 2; this keeps `anchor` at 2 too."""
+    repos = make_repos(tmp_path)
+    result = subprocess.run(
+        [sys.executable, str(SCRIPT), "anchor"],
+        cwd=repos.work,
+        env=env(),
+        text=True,
+        capture_output=True,
+    )
+    assert result.returncode == 2
+
+
+def test_anchor_writes_nothing_but_the_tracking_ref(tmp_path):
+    repos = make_repos(tmp_path)
+    commit = repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
+    before_tags = git(repos.work, "tag", "--list")
+    before_status = git(repos.work, "status", "--porcelain")
+    _anchor(repos, "v2.0.0", commit)
+    assert git(repos.work, "tag", "--list") == before_tags
+    assert git(repos.work, "status", "--porcelain") == before_status
+    assert git(repos.work, "rev-parse", "HEAD") == commit
+
+
+# --- baseline: the stored anchor of the chosen manifest (case 3) -----------------------------------
+
+
+def _baseline(repos, version):
+    sub, word, fields, code = run_resolve(repos.work, "baseline", version)
+    assert sub == "baseline" and code == 0
+    return word, fields
+
+
+def test_baseline_prints_the_stored_anchor_and_that_its_object_exists(tmp_path):
+    repos = make_repos(tmp_path)
+    commit = git(repos.work, "rev-parse", "HEAD")
+    _manifest(repos, "v1.0.0", anchor_commit=commit)
+    word, fields = _baseline(repos, "v2.0.0")
+    assert word == "FOUND"
+    assert fields["tag"] == "v1.0.0"
+    assert fields["anchor_commit"] == commit
+    assert fields["anchor_check"] == "OBJECT_OK"
+
+
+def test_baseline_says_when_the_stored_anchor_object_is_missing(tmp_path):
+    repos = make_repos(tmp_path)
+    _manifest(repos, "v1.0.0", anchor_commit=SHA_A)
+    word, fields = _baseline(repos, "v2.0.0")
+    assert word == "FOUND"
+    assert fields["anchor_commit"] == SHA_A
+    assert fields["anchor_check"] == "OBJECT_MISSING"
+
+
+def test_baseline_of_a_manifest_without_an_anchor_prints_neither_key(tmp_path):
+    """Regression guard for the tag fallback: the 6.4.0 and 6.4.1 manifests hold no anchor."""
+    repos = make_repos(tmp_path)
+    _manifest(repos, "v1.0.0")
+    word, fields = _baseline(repos, "v2.0.0")
+    assert word == "FOUND"
+    assert fields["tag"] == "v1.0.0"
+    assert "anchor_commit" not in fields
+    assert "anchor_check" not in fields
+
+
+def test_baseline_ignores_a_stored_anchor_that_is_not_40_hex(tmp_path):
+    """Regression guard: holds on today's script too, and must keep holding with the new keys."""
+    repos = make_repos(tmp_path)
+    _manifest(repos, "v1.0.0", anchor_commit="not-a-commit")
+    word, fields = _baseline(repos, "v2.0.0")
+    assert word == "FOUND"
+    assert "anchor_commit" not in fields

Codegraph context
index_state: fresh
checked_at: 2026-12-17T15:44:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Q2b ran for the symbols this task changed; see the task note below if any.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
index e6ea540cc..251003ecc 100755
--- a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
+++ b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
@@ -24,7 +24,8 @@ re-derives by hand what this script decided.
 
 Writes: `tag` and `baseline` write nothing. `lineage` writes only remote-tracking refs and, when
 the tag is not local yet, that one tag (fetched without force, so a tag is never moved or deleted).
-`anchor` writes only the one remote-tracking ref of the default branch, like `lineage`.
+`anchor` writes what its one fetch of the default branch brings in, as the first fetch of `lineage`
+does: that branch's remote-tracking ref and any origin tag git follows automatically with it.
 `stub` and `finish` write only the two output files (and their `.new` pair) in `--dir`, each through
 a new randomly named temporary file, and refuse (`output-symlink`) a `--dir` reached through a
 symlink or an output file that is one; a finished manifest is never overwritten, and nothing is

Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:27 anchor=tests/skills/test_post_release_resolve.py:363 chk=n,y,n,n family=anchor-docstring-autofollow-tags fix=reword resolve.py:27 so it says the one fetch of anchor writes the remote-tracking ref of the default branch plus any origin tag that git's automatic tag-following brings in with it, as the first fetch of lineage does first=A1 origin=late: the new Writes line says anchor writes only the one remote-tracking ref, but a fetch with a refspec that has a destination also auto-follows tags into the history it fetched

Saved-probe re-check hit locations (may be empty): 8:  tag <version>        read-only: is the tag the published tag (local and origin, by commit)?
25:Writes: `tag` and `baseline` write nothing. `lineage` writes only remote-tracking refs and, when
552:    # checkout and is the published tag, so judge it as `tag` judges the release tag (read-only).
25:Writes: `tag` and `baseline` write nothing. `lineage` writes only remote-tracking refs and, when
28:does: that branch's remote-tracking ref and any origin tag git follows automatically with it.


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
