3549b12f43de1adeda3b26593df48120c93d892d
Review one task for spec compliance.

Task brief: ## Task 8: Add `check --docs`, the `--pr` docs-commit scope reading and the script texts

Depends on: Task 7

Section 5.2, script changes 4, 5 and 7, and test cases 5 to 7 and 10 of `tests/release_prep/test_docs_sync.py`. In `scripts/release_prep.py` add the flag `--docs` to the `check` parser, refused with `--pr` and with no version (usage error, exit 2). In `cmd_check` with `--docs`: read the `entries_kept` base (`ctx["base_text"]`) at the branch point `git merge-base origin/<base> HEAD` instead of the passed `--base` (a failed `merge-base` read fails that leg with "the branch point could not be read", never a fallback to the moving tip), and make the scope leg (`_leg_scope`) accept staged paths that are task paths or pass `_docs_ok`, failing a staged prep path or notes page with "the docs commit must not change it" and a staged path in a protected folder with its name. In `--pr` mode read the pull request's commits with `git log --no-merges --format=%H%x09%s <merge>^1..<merge>^2`, take those whose subject is `DOCS_TITLE_PREFIX + version`, read each one's paths with `git diff --name-only --no-renames <sha>^ <sha>`, and let the scope leg pass a path that is a prep path, the notes page, a task path, or a path some docs commit changed and `_docs_ok` holds (whoever else changed it too); any other path fails as today, a docs-commit path inside a protected folder fails and says so, an unreadable commit list fails the leg, and the detail line counts the docs paths. Update the module docstring, the `_leg_scope` docstring and the `check` help. Add cases to `tests/release_prep/test_docs_sync.py` and keep `tests/release_prep/test_check.py::test_a_merge_that_touched_a_sixth_path_fails_the_scope_leg_on_pr` passing.

Acceptance criteria:
- `check X.Y.Z --base REF --docs` passes `entries_kept` when development gained a line under `[Unreleased]` after the prep commit (the base is the branch point) and still fails it when the branch lost or reworded a carried line; staged paths under `docs/` pass the scope leg; staged `src/`, `tests/`, `.github/`, `plugins/`, `scripts/`, `docs/testing/release/` and `.dev/` (not `.dev/tasks/`) paths fail and are named; a staged prep path fails; staged task files pass.
- `--docs` with `--pr`, with an unknown flag, or with no version exits 2: argparse already does this on the unchanged script, so these cases are labelled regression guards unless they assert the new refusal text.
- `check --pr N` with a docs commit among the pull request's commits passes its docs paths, passes a path changed by both the docs commit and a later review-fix commit, fails a path changed only by another commit, fails a docs-commit path in a protected folder, fails on an unreadable commit list, and with no docs commit behaves exactly as before (a regression guard).
- Every case of new behavior fails on the unchanged script and passes after the change; `uv run pytest tests/release_prep -v` passes; the script's read-only rule holds (`_allowed` accepts only the git read verbs already listed; a test asserts every write verb is still refused).
- Start state: none, reads no runtime id at start: scripts/release_prep.py:973

AC ids (in source order):
T8.AC1: `check X.Y.Z --base REF --docs` passes `entries_kept` when development gained a line under `[Unreleased]` after the prep
T8.AC2: `--docs` with `--pr`, with an unknown flag, or with no version exits 2: argparse already does this on the unchanged scri
T8.AC3: `check --pr N` with a docs commit among the pull request's commits passes its docs paths, passes a path changed by both 
T8.AC4: Every case of new behavior fails on the unchanged script and passes after the change; `uv run pytest tests/release_prep 
T8.AC5: Start state: none, reads no runtime id at start: scripts/release_prep.py:973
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
Start sha: 3549b12f43de1adeda3b26593df48120c93d892d
Diff against the start snapshot: diff --git a/scripts/release_prep.py b/scripts/release_prep.py
index d9495fe3b..dfa95195c 100644
--- a/scripts/release_prep.py
+++ b/scripts/release_prep.py
@@ -10,19 +10,27 @@ standard library only (Python 3.10 has no TOML reader), so version lines are rea
 
 Usage:
   uv run --no-project python scripts/release_prep.py propose [X.Y.Z] [--pr N]
-  uv run --no-project python scripts/release_prep.py check X.Y.Z [--base REF | --pr N]
+  uv run --no-project python scripts/release_prep.py check X.Y.Z [--base REF [--docs] | --pr N]
 
 Every call ends with one line, the only line a caller reads:
 ``RELEASE_PREP <WORD> [version=X.Y.Z] [base=<branch>] [pr=<n>] [commit=<40hex>]
-[state=committed|synced] [token=<t>|leg=<l>] next: <text>``. Exit 0 for PROPOSED, PREP_IN_PROGRESS, PREP_PR_OPEN,
-PREP_PR_MERGED, CHECKED_OK and PREP_MERGED; exit 1 for REFUSED and CHECK_FAILED; exit 2 for a
-usage error.
+[state=committed|synced] [token=<t>|leg=<l>] next: <text>``. Exit 0 for PROPOSED,
+PREP_IN_PROGRESS, PREP_PR_OPEN, PREP_PR_MERGED, CHECKED_OK and PREP_MERGED; exit 1 for REFUSED
+and CHECK_FAILED; exit 2 for a usage error.
 
 ``state=committed`` means HEAD holds the prep and the docs commit (title ``docs(release): sync
 the docs of X.Y.Z``) does not exist yet; ``propose`` then prints a ``protect:`` line above its
 last line, the paths and folders the docs update must leave as they are. ``state=synced`` means
-the docs commit exists. Between the two, the leftovers of an interrupted docs update outside the
-protected folders are not dirty.
+the docs commit exists. With a version typed, the leftovers of an interrupted docs update
+outside the protected folders are not dirty until the docs commit exists.
+
+``check --docs`` is the check before the docs commit (it cannot be used with ``--pr``). It reads
+the carried changelog lines at the branch point of HEAD, never at the moving development tip,
+and its scope leg accepts staged task files and staged paths outside the protected folders; a
+staged prep path or a staged path in a protected folder fails. After the merge, ``check --pr``
+also accepts the paths that a docs commit of the pull request changed (the pull request's own
+commits are read between the two parents of the merge commit), unless they are in a protected
+folder.
 """
 
 from __future__ import annotations
@@ -804,6 +812,8 @@ def _leg_section_ok(ctx: dict) -> tuple[bool, str]:
 
 
 def _leg_entries_kept(ctx: dict) -> tuple[bool, str]:
+    if ctx["point_failed"]:
+        return False, "the branch point could not be read"
     before = _section(ctx["base_text"], "Unreleased")
     if before is None:
         return False, f"[Unreleased] could not be read at {ctx['label']}"
@@ -906,18 +916,63 @@ def _leg_notes(ctx: dict) -> tuple[bool, str]:
 
 def _leg_scope(ctx: dict) -> tuple[bool, str]:
     """Every path in the index (or changed by the merge commit) is a prep path, the notes
-    page of this version, or a task file (task packages are always staged)."""
+    page of this version, or a task file (task packages are always staged).
+
+    With ``--docs`` the index holds the docs commit, not the prep: a task file or a path
+    outside the protected folders passes; a prep path fails (the docs commit must not change
+    it) and so does a path in a protected folder. After the merge (``--pr``) a path that a
+    docs commit of the pull request changed also passes, whoever else changed it too, unless
+    it is in a protected folder; a path no docs commit changed fails as before."""
     paths, where = ctx["paths"], ctx["where"]
     if paths is None:
         return False, f"the paths {where} could not be read, so the scope is not shown"
+    changed = ctx["docs_paths"]
+    if changed is None:
+        return (
+            False,
+            "the commits of the pull request could not be read, so the scope is not shown",
+        )
     notes = _notes_path(ctx["version"])
     tasks = [path for path in paths if path.startswith(".dev/tasks/")]
+    docs = []
     for path in paths:
-        if path not in PREP_PATHS and path != notes and path not in tasks:
+        if path in tasks:
+            continue
+        prep = path in PREP_PATHS or path == notes
+        if ctx["docs"]:
+            if prep:
+                return (
+                    False,
+                    f"{path} is {where} but the docs commit must not change it",
+                )
+            if not _docs_ok(path):
+                return (
+                    False,
+                    f"{path} is {where} in a protected folder; the docs update must not "
+                    "change it",
+                )
+            docs.append(path)
+        elif prep:
+            continue
+        elif path in changed and _docs_ok(path):
+            docs.append(path)
+        elif path in changed:
+            return (
+                False,
+                f"{path} is {where} and a docs commit changed it, but it is in a protected "
+                "folder",
+            )
+        else:
             return False, f"{path} is {where} but is not a prep path"
-    detail = f"{len(paths) - len(tasks)} prep path(s) {where}"
+    if ctx["docs"]:
+        detail = f"{len(docs)} docs path(s) {where}"
+    else:
+        detail = f"{len(paths) - len(tasks) - len(docs)} prep path(s) {where}"
+        if docs:
+            detail += f"; {len(docs)} docs path(s) {where}"
     if tasks and ctx["pr"] is None:
-        detail += f"; {len(tasks)} task path(s) are staged and must stay out of the prep commit"
+        commit = "docs" if ctx["docs"] else "prep"
+        detail += f"; {len(tasks)} task path(s) are staged and must stay out of the {commit} commit"
     elif tasks:
         detail += f"; {len(tasks)} task path(s) also {where}"
     return True, detail
@@ -936,6 +991,29 @@ LEGS = [
 ]
 
 
+def _docs_paths(commit: str, version: str) -> set[str] | None:
+    """The paths the docs commits of a merged pull request changed (the empty set when it has
+    none); None when a read failed. The pull request's own commits are the ones the merge
+    brought in: the second parent, minus the first parent's history."""
+    code, listed = _run(
+        ["git", "log", "--no-merges", "--format=%H%x09%s", f"{commit}^1..{commit}^2"]
+    )
+    if code != 0:
+        return None
+    found: set[str] = set()
+    for line in listed.splitlines():
+        sha, _, subject = line.partition("\t")
+        if subject.strip() != DOCS_TITLE_PREFIX + version:
+            continue
+        code, names = _run(
+            ["git", "diff", "--name-only", "--no-renames", f"{sha}^", sha]
+        )
+        if code != 0:
+            return None
+        found.update(names.splitlines())
+    return found
+
+
 def _merge_commit(ctx: dict, number: int) -> tuple[int | None, str | None]:
     """The merge commit of a merged prep PR, or a refusal code."""
     row = _gh_json(
@@ -995,6 +1073,9 @@ def cmd_check(args: argparse.Namespace) -> int:
         tags=_tags(),
         commit=None,
         ref=args.base or f"origin/{ctx['base']}",
+        docs=args.docs,
+        docs_paths=set(),
+        point_failed=False,
     )
     ctx["label"] = ctx["ref"]
     ctx["get"] = _read
@@ -1009,7 +1090,17 @@ def cmd_check(args: argparse.Namespace) -> int:
         ctx["label"] = (
             "the first parent of the merge commit"  # the sha is shown on a pass only
         )
-    ctx["base_text"] = _show(ctx["ref"], "CHANGELOG.md")
+        ctx["docs_paths"] = _docs_paths(ctx["commit"], version)
+    if args.docs:
+        # The docs update runs after the prep commit, while development may move on: the
+        # carried lines are read at the branch point, never at the moving tip.
+        code, point = _run(["git", "merge-base", f"origin/{ctx['base']}", "HEAD"])
+        ctx["point_failed"] = code != 0 or not point.strip()
+        ctx["label"] = "the branch point"
+        ctx["ref"] = point.strip()
+    ctx["base_text"] = (
+        None if ctx["point_failed"] else _show(ctx["ref"], "CHANGELOG.md")
+    )
     # The scope leg: the index before the commit, the paths the merge changed after it.
     if args.pr is not None:
         diff = ["git", "diff", "--name-only", "--no-renames", ctx["ref"], ctx["commit"]]
@@ -1093,7 +1184,17 @@ def main(argv: list[str] | None = None) -> int:
     where.add_argument(
         "--pr", type=int, help="the merged prep PR; legs read its merge commit"
     )
+    check.add_argument(
+        "--docs",
+        action="store_true",
+        help="the check before the docs commit: carried lines are read at the branch point, "
+        "and the staged paths must be docs paths or task files",
+    )
     args = parser.parse_args(argv)
+    if args.cmd == "check" and args.docs and args.pr is not None:
+        parser.error(
+            "--docs reads the index before the docs commit, so it cannot be used with --pr"
+        )
     return cmd_propose(args) if args.cmd == "propose" else cmd_check(args)
 
 
diff --git a/tests/release_prep/test_docs_sync.py b/tests/release_prep/test_docs_sync.py
index f0d98f9d5..a5964bce3 100644
--- a/tests/release_prep/test_docs_sync.py
+++ b/tests/release_prep/test_docs_sync.py
@@ -15,7 +15,8 @@ import re
 
 import pytest
 
-from tests.release_prep.conftest import DEV, rp
+from tests.release_prep.conftest import DEV, SHA, rp
+from tests.release_prep.test_check import BASE, FIVE, _legs_in, prep
 from tests.release_prep.test_propose import _committed
 from tests.release_prep.test_script_rules import SHAPE
 
@@ -36,12 +37,29 @@ def docs_world(world, monkeypatch):
     world.log: the subjects `git log --first-parent` prints between origin/<development> and HEAD.
     world.log_fails / world.branch_point_fails: that read fails.
     world.dev_changed: what the changelog diff of development since the branch point lists.
+    world.pr_commits: (sha, subject) pairs `git log --no-merges <merge>^1..<merge>^2` prints.
+    world.commit_paths: sha -> the paths `git diff --name-only <sha>^ <sha>` prints.
+    world.pr_log_fails / world.commit_diff_fails: that read fails.
     """
     world.log, world.dev_changed = [], []
     world.log_fails = world.branch_point_fails = False
+    world.pr_commits, world.commit_paths = [], {}
+    world.pr_log_fails = world.commit_diff_fails = False
     inner = world.run
 
     def run(argv):
+        if argv[:2] == ["git", "log"] and "--no-merges" in argv:
+            world.calls.append(list(argv))
+            if world.pr_log_fails:
+                return 1, ""
+            return 0, "".join(
+                f"{sha}\t{subject}\n" for sha, subject in world.pr_commits
+            )
+        if argv[:2] == ["git", "diff"] and argv[-1] in world.commit_paths:
+            world.calls.append(list(argv))
+            if world.commit_diff_fails:
+                return 1, ""
+            return 0, "".join(f"{path}\n" for path in world.commit_paths[argv[-1]])
         if argv[:2] == ["git", "log"]:
             world.calls.append(list(argv))
             if world.log_fails:
@@ -244,3 +262,280 @@ def test_a_failed_branch_point_read_is_the_git_failed_refusal(docs_world, call):
     docs_world.branch_point_fails = True
     code, last, _ = call("propose", "6.2.0")
     assert code == 1 and " token=git_failed " in last
+
+
+# --- check --docs: the scope of the staged docs paths (case 5) --------------------------------
+
+POINT = "b" * 40
+CHECK_DOCS = ("check", "6.2.0", "--base", f"origin/{DEV}", "--docs")
+
+
+def _docs_check(docs_world, call, staged):
+    prep(docs_world)
+    docs_world.at_ref[POINT] = {"CHANGELOG.md": BASE}
+    docs_world.staged = staged
+    return call(*CHECK_DOCS)
+
+
+def test_staged_docs_paths_pass_the_scope_leg_with_the_docs_count(docs_world, call):
+    code, last, out = _docs_check(
+        docs_world, call, ["docs/user-guide/x.md", "README.md"]
+    )
+    scope = next(line for line in out.splitlines() if line.startswith("CHECK scope"))
+    assert code == 0 and last.startswith("RELEASE_PREP CHECKED_OK")
+    assert scope.startswith("CHECK scope pass") and "2 docs path(s)" in scope
+
+
+@pytest.mark.parametrize(
+    "path",
+    [
+        "src/superclaude/cli/x.py",
+        "tests/x.py",
+        ".github/workflows/x.yml",
+        "plugins/superclaude/x.md",
+        "scripts/x.py",
+        "docs/testing/release/x.md",
+        ".dev/issues/1/x.md",
+    ],
+)
+def test_a_staged_path_in_a_protected_folder_fails_the_scope_leg_and_is_named(
+    docs_world, call, path
+):
+    code, last, out = _docs_check(docs_world, call, ["docs/user-guide/x.md", path])
+    assert code == 1 and " leg=scope " in last
+    assert path in out and "protected folder" in out
+
+
+@pytest.mark.parametrize("path", [*FIVE])
+def test_a_staged_prep_path_fails_the_docs_check_with_the_must_not_change_text(
+    docs_world, call, path
+):
+    code, last, out = _docs_check(docs_world, call, [path])
+    assert code == 1 and " leg=scope " in last
+    assert f"{path} is staged but the docs commit must not change it" in out
+
+
+def test_staged_task_files_pass_the_docs_check_and_stay_out_of_the_docs_commit(
+    docs_world, call
+):
+    code, _, out = _docs_check(
+        docs_world, call, [".dev/tasks/to-do/x/x.md", "docs/user-guide/x.md"]
+    )
+    scope = next(line for line in out.splitlines() if line.startswith("CHECK scope"))
+    assert code == 0 and "1 task path(s)" in scope and "docs commit" in scope
+
+
+def test_a_task_folder_lookalike_is_a_protected_path_in_the_docs_check(
+    docs_world, call
+):
+    assert _docs_check(docs_world, call, [".dev/tasksx/y.md"])[0] == 1
+
+
+def test_the_docs_flag_with_pr_is_refused_with_the_new_text_and_exit_2(world, capsys):
+    with pytest.raises(SystemExit) as stop:
+        rp.main(["check", "6.2.0", "--docs", "--pr", "7"])
+    err = capsys.readouterr().err
+    assert stop.value.code == 2
+    assert "--docs" in err and "cannot be used with --pr" in err
+
+
+def test_the_docs_flag_with_no_version_exits_2(world):
+    """Regression guard: argparse already requires the version, so this held before."""
+    with pytest.raises(SystemExit) as stop:
+        rp.main(["check", "--docs"])
+    assert stop.value.code == 2
+
+
+def test_an_unknown_flag_exits_2(world):
+    """Regression guard: argparse already refuses an unknown flag."""
+    with pytest.raises(SystemExit) as stop:
+        rp.main(["check", "6.2.0", "--nope"])
+    assert stop.value.code == 2
+
+
+# --- check --docs: the base of entries_kept is the branch point (case 7) ------------------------
+
+GAINED = BASE.replace("- kept entry\n", "- kept entry\n- gained later\n")
+
+
+def test_development_gaining_a_line_after_the_prep_commit_passes_entries_kept_with_docs(
+    docs_world, call
+):
+    prep(docs_world, base=GAINED)  # the moving tip holds a line the prep commit lacks
+    docs_world.at_ref[POINT] = {"CHANGELOG.md": BASE}
+    code, last, out = call(*CHECK_DOCS)
+    assert code == 0 and _legs_in(out)["entries_kept"] == "pass"
+    assert ["git", "merge-base", f"origin/{DEV}", "HEAD"] in docs_world.calls
+
+
+def test_the_same_check_without_docs_still_reads_the_moving_tip(docs_world, call):
+    """Regression guard: without the flag the base is the passed ref, as it always was."""
+    prep(docs_world, base=GAINED)
+    code, last, out = call("check", "6.2.0", "--base", f"origin/{DEV}")
+    assert code == 1 and " leg=entries_kept " in last
+
+
+def test_a_branch_that_lost_a_carried_line_still_fails_entries_kept_with_docs(
+    docs_world, call
+):
+    prep(docs_world)
+    lost = BASE.replace("- kept entry\n", "- kept entry\n- lost entry\n")
+    docs_world.at_ref[POINT] = {"CHANGELOG.md": lost}
+    code, last, out = call(*CHECK_DOCS)
+    assert code == 1 and " leg=entries_kept " in last and "lost entry" in out
+
+
+def test_a_failed_branch_point_read_fails_entries_kept_and_never_falls_back_to_the_tip(
+    docs_world, call
+):
+    prep(docs_world, base=BASE)  # the tip would pass: a fallback would hide the failure
+    docs_world.branch_point_fails = True
+    code, last, out = call(*CHECK_DOCS)
+    assert code == 1 and " leg=entries_kept " in last
+    assert "the branch point could not be read" in out
+    assert not [
+        c
+        for c in docs_world.calls
+        if c[:2] == ["git", "show"] and c[2].startswith(f"origin/{DEV}:")
+    ]
+
+
+# --- check --pr: the paths a docs commit changed (case 6) ----------------------------------------
+
+DOCS_SUBJECT = "docs(release): sync the docs of 6.2.0"
+DOCS_SHA, FIX_SHA = "d" * 40, "e" * 40
+
+
+def _merged(docs_world, call, merge_paths, commits, commit_paths):
+    prep(docs_world)
+    docs_world.merge_paths = [*FIVE, *merge_paths]
+    docs_world.pr_commits = commits
+    docs_world.commit_paths = commit_paths
+    return call("check", "6.2.0", "--pr", "7")
+
+
+def test_the_paths_of_a_docs_commit_pass_the_scope_leg_after_the_merge(
+    docs_world, call
+):
+    code, last, out = _merged(
+        docs_world,
+        call,
+        ["docs/user-guide/x.md", "README.md"],
+        [(DOCS_SHA, DOCS_SUBJECT)],
+        {DOCS_SHA: ["docs/user-guide/x.md", "README.md"]},
+    )
+    scope = next(line for line in out.splitlines() if line.startswith("CHECK scope"))
+    assert code == 0 and "PREP_MERGED" in last
+    assert "2 docs path(s)" in scope and "5 prep path(s)" in scope
+
+
+def test_the_pull_request_commits_are_read_between_the_two_parents_of_the_merge(
+    docs_world, call
+):
+    _merged(docs_world, call, [], [], {})
+    assert [
+        "git",
+        "log",
+        "--no-merges",
+        "--format=%H%x09%s",
+        f"{SHA}^1..{SHA}^2",
+    ] in docs_world.calls
+
+
+def test_each_docs_commit_is_read_with_diff_name_only_no_renames(docs_world, call):
+    _merged(
+        docs_world,
+        call,
+        ["docs/x.md"],
+        [(DOCS_SHA, DOCS_SUBJECT)],
+        {DOCS_SHA: ["docs/x.md"]},
+    )
+    assert [
+        "git",
+        "diff",
+        "--name-only",
+        "--no-renames",
+        f"{DOCS_SHA}^",
+        DOCS_SHA,
+    ] in docs_world.calls
+
+
+def test_a_path_changed_by_the_docs_commit_and_a_later_review_fix_passes(
+    docs_world, call
+):
+    code, last, _ = _merged(
+        docs_world,
+        call,
+        ["docs/user-guide/x.md"],
+        [(FIX_SHA, "fix: review comment"), (DOCS_SHA, DOCS_SUBJECT)],
+        {DOCS_SHA: ["docs/user-guide/x.md"], FIX_SHA: ["docs/user-guide/x.md"]},
+    )
+    assert code == 0 and "PREP_MERGED" in last
+
+
+def test_a_path_changed_only_by_another_commit_fails_the_scope_leg(docs_world, call):
+    code, last, out = _merged(
+        docs_world,
+        call,
+        ["docs/user-guide/x.md", "README.md"],
+        [(DOCS_SHA, DOCS_SUBJECT), (FIX_SHA, "fix: other")],
+        {DOCS_SHA: ["docs/user-guide/x.md"], FIX_SHA: ["README.md"]},
+    )
+    assert code == 1 and " leg=scope " in last
+    assert "README.md is changed by the merge but is not a prep path" in out
+
+
+def test_a_docs_commit_of_another_version_does_not_widen_the_scope(docs_world, call):
+    """Regression guard: the path fails on the unchanged script too (no docs commit counts)."""
+    code, last, out = _merged(
+        docs_world,
+        call,
+        ["docs/user-guide/x.md"],
+        [(DOCS_SHA, "docs(release): sync the docs of 6.3.0")],
+        {DOCS_SHA: ["docs/user-guide/x.md"]},
+    )
+    assert code == 1 and " leg=scope " in last and "docs/user-guide/x.md" in out
+
+
+def test_a_docs_commit_path_in_a_protected_folder_fails_and_says_so(docs_world, call):
+    code, last, out = _merged(
+        docs_world,
+        call,
+        ["src/superclaude/cli/x.py"],
+        [(DOCS_SHA, DOCS_SUBJECT)],
+        {DOCS_SHA: ["src/superclaude/cli/x.py"]},
+    )
+    assert code == 1 and " leg=scope " in last
+    assert "src/superclaude/cli/x.py" in out and "protected folder" in out
+
+
+def test_an_unreadable_commit_list_fails_the_scope_leg(docs_world, call):
+    docs_world.pr_log_fails = True
+    code, last, out = _merged(docs_world, call, [], [], {})
+    assert code == 1 and " leg=scope " in last
+    assert "the commits of the pull request could not be read" in out
+
+
+def test_an_unreadable_docs_commit_diff_fails_the_scope_leg(docs_world, call):
+    docs_world.commit_diff_fails = True
+    code, last, out = _merged(
+        docs_world,
+        call,
+        ["docs/x.md"],
+        [(DOCS_SHA, DOCS_SUBJECT)],
+        {DOCS_SHA: ["docs/x.md"]},
+    )
+    assert code == 1 and " leg=scope " in last
+    assert "the commits of the pull request could not be read" in out
+
+
+def test_with_no_docs_commit_a_sixth_path_fails_as_before(docs_world, call):
+    """Regression guard: with no docs commit among the commits the scope leg is unchanged."""
+    code, last, out = _merged(
+        docs_world,
+        call,
+        ["README.md"],
+        [(FIX_SHA, "fix: other")],
+        {FIX_SHA: ["README.md"]},
+    )
+    assert code == 1 and " leg=scope " in last and "README.md" in out

Codegraph context
index_state: fresh
checked_at: 2026-12-17T15:44:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Q2b ran for the symbols this task changed; see the task note below if any.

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
