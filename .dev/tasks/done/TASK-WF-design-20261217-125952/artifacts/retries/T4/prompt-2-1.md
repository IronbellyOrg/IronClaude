fcc80bf31bd95b134be612cd82a92e2b7f6c6019
Review one task for spec compliance.

Task brief: ## Task 4: Add the read-only `drift` subcommand

Depends on: Task 2

Section 4.3 and test group 7.1 (anchor file, case 6). In `resolve.py` add `cmd_drift` and register `drift` in `COMMANDS`. `drift --manifest <path> --head <ref>` reads the manifest at `<head>` (`git show`), finds the docs commit as the newest non-merge commit that added the manifest path at `<head>` (`git log --no-merges --diff-filter=A --format=%H -1 <head> -- <manifest path>`), and lists `git diff --name-status -M <docs commit> <head>`. It prints one summary line `RESOLVE drift DRIFT_OK manifest=<present|changed> anchor=<sha> docs_commit=<sha> head=<sha> changed=<n> renamed=<n> deleted=<n> code=<n> install=<n> workflows=<n> docs=<n> record=<n>`, then one line `RESOLVE drift PATH <A|M|D|R> <group> <path>` for every changed path (a rename prints both paths), never truncated; or `RESOLVE drift DRIFT_UNKNOWN manifest=<missing|invalid> reason=<manifest-missing|manifest-invalid|no-anchor|no-docs-commit|head-unreadable|unrelated-history>`. The `emit` helper prints key=value fields only, so the `PATH` lines are printed directly. `manifest=missing` when a later commit removed the file and `changed` when a later commit edited it (compare the blob at the docs commit with the blob at `<head>`). Groups are tested in the order record, workflows, install, docs, code as section 4.3 lists, so an executable under `docs/` lands in `install`. Update the module docstring (one line per call, except `drift`) and add a multi-line runner next to the one-line assert of `tests/skills/post_release_fixtures.py`. Add the cases to `tests/skills/test_post_release_anchor.py`.

Acceptance criteria:
- A repository fixture with a prep commit, a docs commit that adds the manifest, then a fix commit that edits one doc, one install script under `docs/` and one source file: the list holds exactly those three paths grouped `docs`, `install` and `code`, and does not hold the docs commit's own files.
- Zero changed paths prints `DRIFT_OK ... changed=0`; a missing, invalid or anchor-less manifest, a head with no commit that added the manifest, and an unrelated history each print `DRIFT_UNKNOWN` with the matching reason; renames and deletions are kept and a list of many paths prints every path.
- The command writes nothing: the working tree and the refs are identical before and after the call (asserted).
- The new cases fail on the unchanged script and pass after the change.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:649

AC ids (in source order):
T4.AC1: A repository fixture with a prep commit, a docs commit that adds the manifest, then a fix commit that edits one doc, one
T4.AC2: Zero changed paths prints `DRIFT_OK ... changed=0`; a missing, invalid or anchor-less manifest, a head with no commit th
T4.AC3: The command writes nothing: the working tree and the refs are identical before and after the call (asserted).
T4.AC4: The new cases fail on the unchanged script and pass after the change.
T4.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:649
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
Start sha: fcc80bf31bd95b134be612cd82a92e2b7f6c6019
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t4-green.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t4-green.log
new file mode 100644
index 000000000..19a6be527
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t4-green.log
@@ -0,0 +1,45 @@
+# T4 green run
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.4.1
+collected 1908 items
+
+tests/skills/test_post_release_anchor.py ............................... [  1%]
+.......................                                                  [  2%]
+tests/skills/test_post_release_manifest.py ............................. [  4%]
+..............................................                           [  6%]
+tests/skills/test_post_release_resolve.py .............................. [  8%]
+.........                                                                [  8%]
+tests/skills/test_post_release_contract.py ............................. [ 10%]
+...........................................................              [ 13%]
+tests/skills/test_post_release_base_branch.py ........                   [ 13%]
+tests/commands/test_post_release_command.py ........                     [ 14%]
+tests/skills/test_worker_contract.py ................................... [ 16%]
+........................................................................ [ 19%]
+........................................................................ [ 23%]
+........................................................................ [ 27%]
+........................................................................ [ 31%]
+........................................................................ [ 34%]
+........................................................................ [ 38%]
+........................................................................ [ 42%]
+........................................................................ [ 46%]
+........................................................................ [ 50%]
+........................................................................ [ 53%]
+........................................................................ [ 57%]
+........................................................................ [ 61%]
+........................................................................ [ 65%]
+........................................................................ [ 68%]
+........................................................................ [ 72%]
+........................................................................ [ 76%]
+........................................................................ [ 80%]
+........................................................................ [ 84%]
+........................................................................ [ 87%]
+........................................................................ [ 91%]
+...................................................................      [ 95%]
+tests/unit/test_cli_install.py ......................................... [ 97%]
+.....................................................                    [100%]
+
+============================ 1908 passed in 30.88s =============================
diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t4-red.log b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t4-red.log
new file mode 100644
index 000000000..ce9fcd4f2
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t4-red.log
@@ -0,0 +1,177 @@
+# T4 red run: start code fcc80bf3, new tests only, no source edit
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.venv/bin/python
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.4.1
+collecting ... collected 52 items / 33 deselected / 19 selected
+
+tests/skills/test_post_release_anchor.py::test_drift_lists_what_reached_the_head_after_the_docs_commit_grouped FAILED [  5%]
+tests/skills/test_post_release_anchor.py::test_drift_with_nothing_after_the_docs_commit_is_ok_with_zero_paths FAILED [ 10%]
+tests/skills/test_post_release_anchor.py::test_drift_says_unknown_when_a_later_commit_removed_the_manifest FAILED [ 15%]
+tests/skills/test_post_release_anchor.py::test_drift_says_unknown_for_a_manifest_that_is_not_json FAILED [ 21%]
+tests/skills/test_post_release_anchor.py::test_drift_says_unknown_for_a_manifest_that_stores_no_anchor FAILED [ 26%]
+tests/skills/test_post_release_anchor.py::test_drift_says_unknown_when_no_commit_added_the_manifest FAILED [ 31%]
+tests/skills/test_post_release_anchor.py::test_drift_says_unknown_for_an_anchor_outside_the_history_of_the_head FAILED [ 36%]
+tests/skills/test_post_release_anchor.py::test_drift_says_unknown_for_a_head_that_is_not_a_commit FAILED [ 42%]
+tests/skills/test_post_release_anchor.py::test_drift_keeps_renames_and_deletions FAILED [ 47%]
+tests/skills/test_post_release_anchor.py::test_drift_prints_every_path_of_a_long_list FAILED [ 52%]
+tests/skills/test_post_release_anchor.py::test_drift_groups_in_the_order_that_never_hides_an_executable_under_docs FAILED [ 57%]
+tests/skills/test_post_release_anchor.py::test_drift_reports_a_manifest_that_a_later_commit_edited_as_changed FAILED [ 63%]
+tests/skills/test_post_release_anchor.py::test_drift_writes_nothing FAILED [ 68%]
+tests/skills/test_post_release_anchor.py::test_drift_with_a_wrong_argument_list_is_a_usage_error[args0] PASSED [ 73%]
+tests/skills/test_post_release_anchor.py::test_drift_with_a_wrong_argument_list_is_a_usage_error[args1] PASSED [ 78%]
+tests/skills/test_post_release_anchor.py::test_drift_with_a_wrong_argument_list_is_a_usage_error[args2] PASSED [ 84%]
+tests/skills/test_post_release_anchor.py::test_drift_with_a_wrong_argument_list_is_a_usage_error[args3] PASSED [ 89%]
+tests/skills/test_post_release_anchor.py::test_drift_with_a_wrong_argument_list_is_a_usage_error[args4] PASSED [ 94%]
+tests/skills/test_post_release_anchor.py::test_drift_with_a_wrong_argument_list_is_a_usage_error[args5] PASSED [100%]
+
+=================================== FAILURES ===================================
+_____ test_drift_lists_what_reached_the_head_after_the_docs_commit_grouped _____
+tests/skills/test_post_release_anchor.py:470: in test_drift_lists_what_reached_the_head_after_the_docs_commit_grouped
+    word, fields, paths = _drift(repos)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+_____ test_drift_with_nothing_after_the_docs_commit_is_ok_with_zero_paths ______
+tests/skills/test_post_release_anchor.py:490: in test_drift_with_nothing_after_the_docs_commit_is_ok_with_zero_paths
+    word, fields, paths = _drift(repos)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+_______ test_drift_says_unknown_when_a_later_commit_removed_the_manifest _______
+tests/skills/test_post_release_anchor.py:505: in test_drift_says_unknown_when_a_later_commit_removed_the_manifest
+    fields = _unknown(repos)
+tests/skills/test_post_release_anchor.py:496: in _unknown
+    word, fields, paths = _drift(repos, **kwargs)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+___________ test_drift_says_unknown_for_a_manifest_that_is_not_json ____________
+tests/skills/test_post_release_anchor.py:513: in test_drift_says_unknown_for_a_manifest_that_is_not_json
+    fields = _unknown(repos)
+tests/skills/test_post_release_anchor.py:496: in _unknown
+    word, fields, paths = _drift(repos, **kwargs)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+_________ test_drift_says_unknown_for_a_manifest_that_stores_no_anchor _________
+tests/skills/test_post_release_anchor.py:521: in test_drift_says_unknown_for_a_manifest_that_stores_no_anchor
+    assert _unknown(repos)["reason"] == "no-anchor"
+tests/skills/test_post_release_anchor.py:496: in _unknown
+    word, fields, paths = _drift(repos, **kwargs)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+__________ test_drift_says_unknown_when_no_commit_added_the_manifest ___________
+tests/skills/test_post_release_anchor.py:536: in test_drift_says_unknown_when_no_commit_added_the_manifest
+    assert _unknown(repos)["reason"] == "no-docs-commit"
+tests/skills/test_post_release_anchor.py:496: in _unknown
+    word, fields, paths = _drift(repos, **kwargs)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+____ test_drift_says_unknown_for_an_anchor_outside_the_history_of_the_head _____
+tests/skills/test_post_release_anchor.py:548: in test_drift_says_unknown_for_an_anchor_outside_the_history_of_the_head
+    assert _unknown(repos)["reason"] == "unrelated-history"
+tests/skills/test_post_release_anchor.py:496: in _unknown
+    word, fields, paths = _drift(repos, **kwargs)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+___________ test_drift_says_unknown_for_a_head_that_is_not_a_commit ____________
+tests/skills/test_post_release_anchor.py:553: in test_drift_says_unknown_for_a_head_that_is_not_a_commit
+    assert _unknown(repos, head="no-such-ref")["reason"] == "head-unreadable"
+tests/skills/test_post_release_anchor.py:496: in _unknown
+    word, fields, paths = _drift(repos, **kwargs)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+____________________ test_drift_keeps_renames_and_deletions ____________________
+tests/skills/test_post_release_anchor.py:561: in test_drift_keeps_renames_and_deletions
+    word, fields, paths = _drift(repos)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+_________________ test_drift_prints_every_path_of_a_long_list __________________
+tests/skills/test_post_release_anchor.py:573: in test_drift_prints_every_path_of_a_long_list
+    word, fields, paths = _drift(repos)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+___ test_drift_groups_in_the_order_that_never_hides_an_executable_under_docs ___
+tests/skills/test_post_release_anchor.py:596: in test_drift_groups_in_the_order_that_never_hides_an_executable_under_docs
+    word, fields, paths = _drift(repos)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+_____ test_drift_reports_a_manifest_that_a_later_commit_edited_as_changed ______
+tests/skills/test_post_release_anchor.py:605: in test_drift_reports_a_manifest_that_a_later_commit_edited_as_changed
+    word, fields, paths = _drift(repos)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+__________________________ test_drift_writes_nothing ___________________________
+tests/skills/test_post_release_anchor.py:616: in test_drift_writes_nothing
+    word, fields, paths = _drift(repos)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+=========================== short test summary info ============================
+FAILED tests/skills/test_post_release_anchor.py::test_drift_lists_what_reached_the_head_after_the_docs_commit_grouped - AssertionError: []
+assert 2 == 0
+FAILED tests/skills/test_post_release_anchor.py::test_drift_with_nothing_after_the_docs_commit_is_ok_with_zero_paths - AssertionError: []
+assert 2 == 0
+FAILED tests/skills/test_post_release_anchor.py::test_drift_says_unknown_when_a_later_commit_removed_the_manifest - AssertionError: []
+assert 2 == 0
+FAILED tests/skills/test_post_release_anchor.py::test_drift_says_unknown_for_a_manifest_that_is_not_json - AssertionError: []
+assert 2 == 0
+FAILED tests/skills/test_post_release_anchor.py::test_drift_says_unknown_for_a_manifest_that_stores_no_anchor - AssertionError: []
+assert 2 == 0
+FAILED tests/skills/test_post_release_anchor.py::test_drift_says_unknown_when_no_commit_added_the_manifest - AssertionError: []
+assert 2 == 0
+FAILED tests/skills/test_post_release_anchor.py::test_drift_says_unknown_for_an_anchor_outside_the_history_of_the_head - AssertionError: []
+assert 2 == 0
+FAILED tests/skills/test_post_release_anchor.py::test_drift_says_unknown_for_a_head_that_is_not_a_commit - AssertionError: []
+assert 2 == 0
+FAILED tests/skills/test_post_release_anchor.py::test_drift_keeps_renames_and_deletions - AssertionError: []
+assert 2 == 0
+FAILED tests/skills/test_post_release_anchor.py::test_drift_prints_every_path_of_a_long_list - AssertionError: []
+assert 2 == 0
+FAILED tests/skills/test_post_release_anchor.py::test_drift_groups_in_the_order_that_never_hides_an_executable_under_docs - AssertionError: []
+assert 2 == 0
+FAILED tests/skills/test_post_release_anchor.py::test_drift_reports_a_manifest_that_a_later_commit_edited_as_changed - AssertionError: []
+assert 2 == 0
+FAILED tests/skills/test_post_release_anchor.py::test_drift_writes_nothing - AssertionError: []
+assert 2 == 0
+================= 13 failed, 6 passed, 33 deselected in 3.31s ==================
+
+# T4 red run 2: two path tests added after the first run, run on the start code (resolve.py restored to start fcc80bf31bd95b134be612cd82a92e2b7f6c6019 for this run only)
+tests/skills/test_post_release_anchor.py:620: in test_drift_says_unknown_for_a_manifest_path_outside_the_repository
+    assert _unknown(repos, manifest=value)["reason"] == "manifest-missing"
+tests/skills/test_post_release_anchor.py:496: in _unknown
+    word, fields, paths = _drift(repos, **kwargs)
+tests/skills/test_post_release_anchor.py:456: in _drift
+    assert code == 0, lines
+E   AssertionError: []
+E   assert 2 == 0
+=========================== short test summary info ============================
+FAILED tests/skills/test_post_release_anchor.py::test_drift_takes_the_manifest_as_a_dot_slash_or_an_absolute_path - AssertionError: []
+assert 2 == 0
+FAILED tests/skills/test_post_release_anchor.py::test_drift_says_unknown_for_a_manifest_path_outside_the_repository - AssertionError: []
+assert 2 == 0
+======================= 2 failed, 52 deselected in 0.99s =======================
diff --git a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
index 42786d3de..cd5efdf63 100755
--- a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
+++ b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
@@ -2,8 +2,9 @@
 """Git and manifest helper of the sc-post-release-protocol skill (Python standard library only).
 
 Every call prints exactly one line, `RESOLVE <subcommand> <WORD> key=value ...`, and exits 0 for
-any decided outcome (2 for a usage error). The run reads the word and acts on it; it never
-re-derives by hand what this script decided.
+any decided outcome (2 for a usage error); the one exception is `drift`, which prints that summary
+line and then one `RESOLVE drift PATH <A|M|D|R> <group> <path>` line per changed path. The run
+reads the word and acts on it; it never re-derives by hand what this script decided.
 
   tag <version>        read-only: is the tag the published tag (local and origin, by commit)?
   lineage <version> [--refresh]
@@ -21,13 +22,18 @@ re-derives by hand what this script decided.
                        the two output files, `incomplete`, before any scanning starts; `--anchor`
                        makes an anchored (before-tag) run, `--since` records where the delta starts;
                        a tag-route stub beside a finished same-version manifest carries its anchor
+  drift --manifest <path> --head <ref>
+                       read-only: the paths that changed between the docs commit (the commit that
+                       added the manifest) and the head, grouped record, workflows, install, docs
+                       or code (DRIFT_OK with one PATH line each, or DRIFT_UNKNOWN with a reason)
   finish <version> --dir <output-dir> --lineage <passed|failed|unverified>
                        mark the pair `complete`; a rerun's `.new` pair replaces the old pair; a pair
                        that dropped or changed the stored anchor on the tag route, or an anchored
                        pair whose anchor is not 40 hex, is refused (manifest-anchor-dropped,
                        manifest-anchor-invalid)
 
-Writes: `tag` and `baseline` write nothing. `lineage` writes only remote-tracking refs and, when
+Writes: `tag`, `baseline` and `drift` write nothing (`drift` only reads, with `git rev-parse`,
+`show`, `log`, `diff` and `merge-base`). `lineage` writes only remote-tracking refs and, when
 the tag is not local yet, that one tag (fetched without force, so a tag is never moved or deleted).
 `anchor` writes what its one fetch of the default branch brings in, as the first fetch of `lineage`
 does: that branch's remote-tracking ref and any origin tag git follows automatically with it.
@@ -42,6 +48,7 @@ Git is always called with an argument list, never through a shell, and with prom
 import copy
 import json
 import os
+import posixpath
 import re
 import shlex
 import subprocess
@@ -833,6 +840,160 @@ def cmd_finish(args):
     )
 
 
+# --- drift -------------------------------------------------------------------------------------
+
+_DRIFT_USAGE = "drift --manifest <path> --head <ref>"
+_RECORD_FILES = ("post-release-report.md", "post-release-manifest.json", "audit.log")
+_INSTALL_NAMES = (
+    "Makefile",
+    "pyproject.toml",
+    "package.json",
+    "Cargo.toml",
+    "go.mod",
+    "setup.py",
+    "setup.cfg",
+)
+_INSTALL_PREFIXES = ("install", "setup", "Dockerfile", "docker-compose")
+_INSTALL_FOLDERS = (
+    "deploy/",
+    "migrations/",
+    "configs/",
+    "systemd/",
+    "charts/",
+    "helm/",
+    "db/",
+)
+
+
+def _drift_group(path, record_folder):
+    """record, workflows, install, docs, code: tested in this order, so a script under `docs/`
+    is `install` and is never hidden among the docs. A classification, not a limit."""
+    folder, _, name = path.rpartition("/")
+    if folder == record_folder and name.removesuffix(".new") in _RECORD_FILES:
+        return "record"
+    if path.startswith(".github/workflows/"):
+        return "workflows"
+    if (
+        name.endswith((".sh", ".sql"))
+        or name in _INSTALL_NAMES
+        or name.startswith(_INSTALL_PREFIXES)
+        or path.startswith(_INSTALL_FOLDERS)
+    ):
+        return "install"
+    if name.endswith(".md") or path.startswith("docs/"):
+        return "docs"
+    return "code"
+
+
+def _repo_relative(value, root):
+    """The path as a repo-relative POSIX path, or None when it points outside the repository."""
+    path = Path(value)
+    if path.is_absolute():
+        try:
+            path = path.resolve().relative_to(root)
+        except ValueError:
+            return None
+    text = posixpath.normpath(path.as_posix())
+    return None if text in (".", "..") or text.startswith("../") else text
+
+
+def _name_status(docs, head):
+    """[(kind, [paths])] of `git diff --name-status -M <docs> <head>`, or None when git fails."""
+    code, out, _ = git("diff", "--name-status", "-M", "-z", docs, head)
+    if code != 0:
+        return None
+    tokens, entries, i = out.split("\0"), [], 0
+    while i < len(tokens) and tokens[i]:
+        kind = tokens[i][0]
+        width = 2 if kind in "RC" else 1
+        entries.append(("M" if kind == "T" else kind, tokens[i + 1 : i + 1 + width]))
+        i += 1 + width
+    return entries
+
+
+def cmd_drift(args):
+    values, i = {}, 0
+    while i < len(args):
+        flag = args[i]
+        if (
+            flag not in ("--manifest", "--head")
+            or flag in values
+            or i + 1 >= len(args)
+            or not args[i + 1]
+            or args[i + 1].startswith("--")
+        ):
+            usage(_DRIFT_USAGE)
+        values[flag] = args[i + 1]
+        i += 2
+    if set(values) != {"--manifest", "--head"}:
+        usage(_DRIFT_USAGE)
+
+    def unknown(manifest, reason):
+        emit("drift", "DRIFT_UNKNOWN", manifest=manifest, reason=reason)
+
+    ref, manifest = values["--head"], _repo_relative(values["--manifest"], _repo_root())
+    head = None if ref.startswith("-") else _local_commit(ref)
+    if not head:
+        return unknown("missing", "head-unreadable")
+    code, text, _ = git("show", f"{head}:{manifest}") if manifest else (1, "", "")
+    if code != 0:
+        return unknown("missing", "manifest-missing")
+    try:
+        data = json.loads(text)
+    except ValueError:
+        data = None
+    if not isinstance(data, dict):
+        return unknown("invalid", "manifest-invalid")
+    anchor = data.get("anchor_commit")
+    if not (isinstance(anchor, str) and _SHA.fullmatch(anchor)):
+        return unknown("invalid", "no-anchor")
+    # The base is the docs commit, not the anchor: the sync's own edits are children of the anchor.
+    code, out, _ = git(
+        "log",
+        "--no-merges",
+        "--diff-filter=A",
+        "--format=%H",
+        "-1",
+        head,
+        "--",
+        manifest,
+    )
+    docs = out.strip() if code == 0 else ""
+    if not docs:
+        return unknown("missing", "no-docs-commit")
+    if git("merge-base", "--is-ancestor", anchor, head)[0] != 0:
+        return unknown("invalid", "unrelated-history")
+    entries = _name_status(docs, head)
+    if entries is None:
+        return unknown("missing", "head-unreadable")
+    before = git("show", f"{docs}:{manifest}")[1]
+    record_folder = posixpath.dirname(manifest)
+    rows = [
+        (kind, _drift_group(paths[-1], record_folder), paths) for kind, paths in entries
+    ]
+    counts = {g: sum(1 for _, group, _ in rows if group == g) for g in _GROUPS}
+    emit(
+        "drift",
+        "DRIFT_OK",
+        manifest="present" if before == text else "changed",
+        anchor=anchor,
+        docs_commit=docs,
+        head=head,
+        changed=len(rows),
+        renamed=sum(1 for kind, _, _ in rows if kind == "R"),
+        deleted=sum(1 for kind, _, _ in rows if kind == "D"),
+        **counts,
+    )
+    for (
+        kind,
+        group,
+        paths,
+    ) in rows:  # never truncated; a rename prints both of its paths
+        print(f"RESOLVE drift PATH {kind} {group} {' '.join(map(shlex.quote, paths))}")
+
+
+_GROUPS = ("code", "install", "workflows", "docs", "record")
+
 COMMANDS = {
     "tag": cmd_tag,
     "lineage": cmd_lineage,
@@ -840,6 +1001,7 @@ COMMANDS = {
     "baseline": cmd_baseline,
     "stub": cmd_stub,
     "finish": cmd_finish,
+    "drift": cmd_drift,
 }
 
 
diff --git a/tests/skills/post_release_fixtures.py b/tests/skills/post_release_fixtures.py
index 34850a52d..3e58918ac 100644
--- a/tests/skills/post_release_fixtures.py
+++ b/tests/skills/post_release_fixtures.py
@@ -125,6 +125,21 @@ def run_resolve(cwd: Path, *args: str) -> tuple[str, str, dict, int]:
     return parts[1], parts[2], fields, result.returncode
 
 
+def run_resolve_lines(cwd: Path, *args: str) -> tuple[list[str], int]:
+    """Run the resolver; returns (every non-empty output line, exit code).
+
+    For the one subcommand that prints a list, `drift`: `run_resolve` asserts one line per call.
+    """
+    result = subprocess.run(
+        [sys.executable, str(SCRIPT), *args],
+        cwd=cwd,
+        env=env(),
+        text=True,
+        capture_output=True,
+    )
+    return [ln for ln in result.stdout.splitlines() if ln.strip()], result.returncode
+
+
 def snapshot(repo: Path) -> tuple[str, str]:
     """Every ref and every tag name: what a read-only subcommand must leave alone."""
     return (
diff --git a/tests/skills/test_post_release_anchor.py b/tests/skills/test_post_release_anchor.py
index 20098090f..6b9230e71 100644
--- a/tests/skills/test_post_release_anchor.py
+++ b/tests/skills/test_post_release_anchor.py
@@ -7,6 +7,7 @@ subcommand: exit 2); a case that already holds is labelled a regression guard in
 """
 
 import json
+import shlex
 import subprocess
 import sys
 
@@ -19,6 +20,8 @@ from tests.skills.post_release_fixtures import (
     git,
     make_repos,
     run_resolve,
+    run_resolve_lines,
+    snapshot,
 )
 
 SHA_A = "a" * 40
@@ -412,3 +415,236 @@ def test_an_anchor_route_manifest_with_tag_equal_to_the_version_finishes(tmp_pat
         repos.work, "baseline", "v2.1.0", "--output", "out"
     )
     assert word == "FOUND" and fields["anchor_commit"] == SHA_A
+
+
+# --- drift: what reached the head after the docs commit (case 6) -----------------------------------
+
+DRIFT_MANIFEST = "docs/testing/v2.0.0/post-release-manifest.json"
+
+
+def _commit_all(repos, message):
+    git(repos.work, "add", "-A")
+    git(repos.work, "commit", "-q", "-m", message)
+    return git(repos.work, "rev-parse", "HEAD")
+
+
+def _write(repos, rel, text="x\n"):
+    path = repos.work / rel
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(text, encoding="utf-8")
+
+
+def _drift_repo(tmp_path):
+    """prep commit (the anchor), then a docs commit that adds the manifest and the docs it wrote."""
+    repos = make_repos(tmp_path)
+    prep = repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
+    _write(repos, "docs/guide.md", "guide\n")
+    _write(repos, "docs/install.sh", "#!/bin/sh\n")
+    _write(repos, "src/app.py", "x = 1\n")
+    _write(repos, "docs/old.md", "old\n")
+    manifest = {"version": "v2.0.0", "tag": "v2.0.0", "anchor_commit": prep}
+    _write(repos, DRIFT_MANIFEST, json.dumps(manifest))
+    _write(repos, "docs/testing/v2.0.0/post-release-report.md", "Status: complete\n")
+    docs = _commit_all(repos, "docs(release): sync the docs of 2.0.0")
+    return repos, prep, docs
+
+
+def _drift(repos, head="HEAD", manifest=DRIFT_MANIFEST):
+    lines, code = run_resolve_lines(
+        repos.work, "drift", "--manifest", manifest, "--head", head
+    )
+    assert code == 0, lines
+    summary = shlex.split(lines[0])
+    assert summary[:2] == ["RESOLVE", "drift"], lines[0]
+    fields = dict(p.split("=", 1) for p in summary[3:] if "=" in p)
+    paths = [shlex.split(ln)[3:] for ln in lines[1:]]
+    return summary[2], fields, paths
+
+
+def test_drift_lists_what_reached_the_head_after_the_docs_commit_grouped(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    _write(repos, "docs/guide.md", "guide, fixed\n")
+    _write(repos, "docs/install.sh", "#!/bin/sh\necho fixed\n")
+    _write(repos, "src/app.py", "x = 2\n")
+    head = _commit_all(repos, "fix: three files")
+    word, fields, paths = _drift(repos)
+    assert word == "DRIFT_OK" and fields["manifest"] == "present"
+    assert (fields["anchor"], fields["docs_commit"], fields["head"]) == (
+        prep,
+        docs,
+        head,
+    )
+    assert sorted(paths) == [
+        ["M", "code", "src/app.py"],
+        ["M", "docs", "docs/guide.md"],
+        ["M", "install", "docs/install.sh"],
+    ]
+    counts = {k: int(fields[k]) for k in ("changed", "code", "install", "docs")}
+    assert counts == {"changed": 3, "code": 1, "install": 1, "docs": 1}
+    # the docs commit's own files are not in the list
+    assert not [p for p in paths if p[-1].startswith("docs/testing/v2.0.0/")]
+
+
+def test_drift_with_nothing_after_the_docs_commit_is_ok_with_zero_paths(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    word, fields, paths = _drift(repos)
+    assert word == "DRIFT_OK" and fields["changed"] == "0" and paths == []
+    assert fields["docs_commit"] == docs
+
+
+def _unknown(repos, **kwargs):
+    word, fields, paths = _drift(repos, **kwargs)
+    assert word == "DRIFT_UNKNOWN" and paths == []
+    return fields
+
+
+def test_drift_says_unknown_when_a_later_commit_removed_the_manifest(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    git(repos.work, "rm", "-q", DRIFT_MANIFEST)
+    git(repos.work, "commit", "-q", "-m", "fix: drop it")
+    fields = _unknown(repos)
+    assert fields["manifest"] == "missing" and fields["reason"] == "manifest-missing"
+
+
+def test_drift_says_unknown_for_a_manifest_that_is_not_json(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    _write(repos, DRIFT_MANIFEST, "{ broken")
+    _commit_all(repos, "fix: break it")
+    fields = _unknown(repos)
+    assert fields["manifest"] == "invalid" and fields["reason"] == "manifest-invalid"
+
+
+def test_drift_says_unknown_for_a_manifest_that_stores_no_anchor(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    _write(repos, DRIFT_MANIFEST, json.dumps({"version": "v2.0.0", "tag": "v2.0.0"}))
+    _commit_all(repos, "fix: old style manifest")
+    assert _unknown(repos)["reason"] == "no-anchor"
+
+
+def test_drift_says_unknown_when_no_commit_added_the_manifest(tmp_path):
+    repos = make_repos(tmp_path)
+    prep = repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
+    git(repos.work, "checkout", "-q", "-b", "side")
+    repos.commit(repos.work, "side.txt")
+    git(repos.work, "checkout", "-q", "-")
+    # the manifest only arrives inside a merge commit, which the search skips
+    git(repos.work, "merge", "-q", "--no-ff", "--no-commit", "side")
+    manifest = {"version": "v2.0.0", "tag": "v2.0.0", "anchor_commit": prep}
+    _write(repos, DRIFT_MANIFEST, json.dumps(manifest))
+    git(repos.work, "add", "-A")
+    git(repos.work, "commit", "-q", "-m", "merge with the manifest")
+    assert _unknown(repos)["reason"] == "no-docs-commit"
+
+
+def test_drift_says_unknown_for_an_anchor_outside_the_history_of_the_head(tmp_path):
+    repos = make_repos(tmp_path)
+    repos.commit(repos.work, "pyproject.toml", _pyproject("2.0.0"))
+    git(repos.work, "checkout", "-q", "-b", "side")
+    elsewhere = repos.commit(repos.work, "side.txt")
+    git(repos.work, "checkout", "-q", "-")
+    manifest = {"version": "v2.0.0", "tag": "v2.0.0", "anchor_commit": elsewhere}
+    _write(repos, DRIFT_MANIFEST, json.dumps(manifest))
+    _commit_all(repos, "docs commit with a foreign anchor")
+    assert _unknown(repos)["reason"] == "unrelated-history"
+
+
+def test_drift_says_unknown_for_a_head_that_is_not_a_commit(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    assert _unknown(repos, head="no-such-ref")["reason"] == "head-unreadable"
+
+
+def test_drift_keeps_renames_and_deletions(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    git(repos.work, "mv", "docs/guide.md", "docs/handbook.md")
+    git(repos.work, "rm", "-q", "docs/old.md")
+    _commit_all(repos, "fix: move and drop")
+    word, fields, paths = _drift(repos)
+    assert word == "DRIFT_OK"
+    assert ["R", "docs", "docs/guide.md", "docs/handbook.md"] in paths
+    assert ["D", "docs", "docs/old.md"] in paths
+    assert (fields["changed"], fields["renamed"], fields["deleted"]) == ("2", "1", "1")
+
+
+def test_drift_prints_every_path_of_a_long_list(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    for i in range(75):
+        _write(repos, f"src/mod{i}.py", f"v = {i}\n")
+    _commit_all(repos, "fix: many files")
+    word, fields, paths = _drift(repos)
+    assert fields["changed"] == "75" and len(paths) == 75
+    assert fields["code"] == "75"
+
+
+def test_drift_groups_in_the_order_that_never_hides_an_executable_under_docs(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    expected = {
+        "docs/run.sh": "install",
+        "install.py": "install",
+        "Makefile": "install",
+        "deploy/up.yaml": "install",
+        "migrations/001.sql": "install",
+        ".github/workflows/ci.yml": "workflows",
+        "docs/testing/v2.0.0/post-release-report.md": "record",
+        "docs/testing/v2.0.0/audit.log": "record",
+        "README.md": "docs",
+        "docs/page.txt": "docs",
+        "src/lib.py": "code",
+    }
+    for rel in expected:
+        _write(repos, rel, "changed\n")
+    _commit_all(repos, "fix: one of each kind")
+    word, fields, paths = _drift(repos)
+    assert {p[-1]: p[1] for p in paths} == expected
+
+
+def test_drift_reports_a_manifest_that_a_later_commit_edited_as_changed(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    manifest = {"version": "v2.0.0", "tag": "v2.0.0", "anchor_commit": prep, "x": 1}
+    _write(repos, DRIFT_MANIFEST, json.dumps(manifest))
+    _commit_all(repos, "fix: edit the manifest")
+    word, fields, paths = _drift(repos)
+    assert word == "DRIFT_OK" and fields["manifest"] == "changed"
+    assert ["M", "record", DRIFT_MANIFEST] in paths
+
+
+def test_drift_takes_the_manifest_as_a_dot_slash_or_an_absolute_path(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    for value in ("./" + DRIFT_MANIFEST, str(repos.work / DRIFT_MANIFEST)):
+        word, fields, paths = _drift(repos, manifest=value)
+        assert word == "DRIFT_OK" and fields["docs_commit"] == docs
+
+
+def test_drift_says_unknown_for_a_manifest_path_outside_the_repository(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    for value in ("../outside.json", str(tmp_path / "outside.json")):
+        assert _unknown(repos, manifest=value)["reason"] == "manifest-missing"
+
+
+def test_drift_writes_nothing(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    _write(repos, "src/app.py", "x = 3\n")
+    _commit_all(repos, "fix: one file")
+    _write(repos, "untracked.txt", "left alone\n")
+    before = (snapshot(repos.work), git(repos.work, "status", "--porcelain"))
+    word, fields, paths = _drift(repos)
+    assert word == "DRIFT_OK" and len(paths) == 1
+    assert (snapshot(repos.work), git(repos.work, "status", "--porcelain")) == before
+    assert (repos.work / "untracked.txt").read_text() == "left alone\n"
+
+
+@pytest.mark.parametrize(
+    "args",
+    [
+        ("drift",),
+        ("drift", "--manifest", DRIFT_MANIFEST),
+        ("drift", "--head", "HEAD"),
+        ("drift", "--manifest", DRIFT_MANIFEST, "--head", "HEAD", "--anchor", SHA_A),
+        ("drift", "--manifest", DRIFT_MANIFEST, "--manifest", DRIFT_MANIFEST),
+        ("drift", "--manifest", DRIFT_MANIFEST, "--head", "HEAD", "stray"),
+    ],
+)
+def test_drift_with_a_wrong_argument_list_is_a_usage_error(tmp_path, args):
+    """Regression guard: an unknown subcommand already exits 2, and `drift` must keep it."""
+    repos = make_repos(tmp_path)
+    lines, code = run_resolve_lines(repos.work, *args)
+    assert code == 2 and lines == []

Codegraph context
index_state: fresh
checked_at: 2026-12-17T15:44:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Q2b ran for the symbols this task changed; see the task note below if any.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
index 33c7f3f54..cd5efdf63 100755
--- a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
+++ b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
@@ -32,8 +32,8 @@ reads the word and acts on it; it never re-derives by hand what this script deci
                        pair whose anchor is not 40 hex, is refused (manifest-anchor-dropped,
                        manifest-anchor-invalid)
 
-Writes: `tag`, `baseline` and `drift` write nothing (`drift` only reads with `git show`, `log`,
-`diff` and `merge-base`). `lineage` writes only remote-tracking refs and, when
+Writes: `tag`, `baseline` and `drift` write nothing (`drift` only reads, with `git rev-parse`,
+`show`, `log`, `diff` and `merge-base`). `lineage` writes only remote-tracking refs and, when
 the tag is not local yet, that one tag (fetched without force, so a tag is never moved or deleted).
 `anchor` writes what its one fetch of the default branch brings in, as the first fetch of `lineage`
 does: that branch's remote-tracking ref and any origin tag git follows automatically with it.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:35 anchor=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:433 chk=n,y,n,n family=docstring-git-verbs fix=add rev-parse to the list of git commands drift reads with in the Writes paragraph first=A1 origin=new: the module docstring says drift only reads with git show, log, diff and merge-base but cmd_drift also runs git rev-parse

Saved-probe re-check hit locations (may be empty): 35:Writes: `tag`, `baseline` and `drift` write nothing (`drift` only reads, with `git rev-parse`,
36:`show`, `log`, `diff` and `merge-base`). `lineage` writes only remote-tracking refs and, when
97:    code, out, _ = git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
268:            "merge-base", "--is-ancestor", tag_commit, f"refs/remotes/origin/{branch}"
320:    """The version the package metadata holds at `commit` (read with `git show`), or None."""
371:            "merge-base", "--is-ancestor", f"refs/remotes/origin/{branch}", commit
433:    code, out, _ = git("rev-parse", "--show-toplevel")
964:    if git("merge-base", "--is-ancestor", anchor, head)[0] != 0:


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
