847d9523b423f034dcf51915805969826cb540cb
Review one task for spec compliance.

Task brief: ## Task 7: Add the docs-commit state, the protect line, the resume rule and the moved-development rule

Depends on: Task 1

Section 5.2, script changes 1, 2, 3 and 6, and test cases 1 to 4, 8 and 9 of `tests/release_prep/test_docs_sync.py`. In `scripts/release_prep.py` add `DOCS_TITLE_PREFIX = "docs(release): sync the docs of "`, `PROTECTED_DIRS = ("src/", "tests/", ".github/", "plugins/", "scripts/", "docs/testing/release/", ".dev/")` and `_docs_ok(path)`. In `_tree_step` compute, once and before the `_dirty` call, the three HEAD reads of `_committed` (HEAD holds the version, the `## [X.Y.Z]` heading and the notes page) and the docs-commit state (`git log --first-parent --format=%s origin/<base>..HEAD` holds a subject equal to `DOCS_TITLE_PREFIX + version`), and use them for the `resume` argument of `_dirty` and for the `not_from_development` rule, keeping the refusal order the script has today. In `cmd_propose` the last line is `PREP_IN_PROGRESS version=... base=... state=synced` when the docs commit exists, otherwise `state=committed`; with `state=committed` print a line `protect: <comma list>` ABOVE the last line (the four `PREP_PATHS`, the notes page of the version, then `PROTECTED_DIRS`); the `next:` text of the `committed` line says the docs update comes next and the `synced` line's says the pull request comes next; a failed log read is `git_failed`. Change `_dirty` to `_dirty(status, version, resume=False)`: with `resume` true a path also passes when `_docs_ok(path)` holds, and `resume` is true only when HEAD holds the prep and no docs commit exists. Change the `not_from_development` refusal: when HEAD holds the prep it applies only if `git diff --name-only <merge-base of origin/<base> and HEAD> origin/<base> -- CHANGELOG.md` lists the file, with a `next:` sentence that says to merge development into the prep branch by hand (never a rebase), fix the changelog conflict and run prep again; when HEAD does not hold the prep it is unchanged. Create `tests/release_prep/test_docs_sync.py` using the fake world of `tests/release_prep/conftest.py` (read it, `test_propose.py` and `test_script_rules.py` first; the fake answers `merge-base` by `argv[-1] == "HEAD"` and `git log` with empty output, so the new tests stub `git log`, `git diff` and the branch-point read themselves) and update the `SHAPE` pattern and the scenarios in `tests/release_prep/test_script_rules.py` for `state=committed|synced` (only `SHAPE` and `SCENARIOS` exist there; there is no state table).

Acceptance criteria:
- `propose X.Y.Z` with HEAD holding the prep and no docs commit prints `state=committed` with a `protect:` line above the last line holding the four prep paths, the notes page and the seven folders; with a first-parent docs commit of this version it prints `state=synced` and no `protect:` line; a docs commit of another version, or one only on the development tip, does not count; a failed log read is the `git_failed` refusal; the `committed` and `synced` lines carry their two `next:` sentences.
- After the prep commit, a modified tracked `docs/user-guide/x.md` and an untracked `docs/testing/vX.Y.Z/post-release-report.md` are not `dirty` while no docs commit exists and are `dirty` once it exists; a modified file under `src/` is `dirty` in both cases (a regression guard); a modified prep path turns the state back to uncommitted as today.
- With the prep committed and development ahead by a commit that does not touch `CHANGELOG.md`, `propose` does not refuse `not_from_development`; when that commit touches `CHANGELOG.md` it refuses with the merge-by-hand sentence; with no prep commit it refuses as today (a regression guard); with the docs commit made and development changing `CHANGELOG.md` afterwards it refuses.
- `tests/release_prep/test_propose.py::test_state_committed_after_the_first_prep_commit` (the last line still begins `RELEASE_PREP PREP_IN_PROGRESS version=6.2.0 base=<DEV> state=committed next: `) and every other existing test of `tests/release_prep/` still pass; the script stays read-only (`tests/release_prep/test_script_rules.py` passes); every new case of new behavior fails on the unchanged script.

AC ids (in source order):
T7.AC1: `propose X.Y.Z` with HEAD holding the prep and no docs commit prints `state=committed` with a `protect:` line above the 
T7.AC2: After the prep commit, a modified tracked `docs/user-guide/x.md` and an untracked `docs/testing/vX.Y.Z/post-release-repo
T7.AC3: With the prep committed and development ahead by a commit that does not touch `CHANGELOG.md`, `propose` does not refuse 
T7.AC4: `tests/release_prep/test_propose.py::test_state_committed_after_the_first_prep_commit` (the last line still begins `RELE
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
Start sha: 847d9523b423f034dcf51915805969826cb540cb
Diff against the start snapshot: diff --git a/scripts/release_prep.py b/scripts/release_prep.py
index c7202f75b..d9495fe3b 100644
--- a/scripts/release_prep.py
+++ b/scripts/release_prep.py
@@ -14,9 +14,15 @@ Usage:
 
 Every call ends with one line, the only line a caller reads:
 ``RELEASE_PREP <WORD> [version=X.Y.Z] [base=<branch>] [pr=<n>] [commit=<40hex>]
-[state=committed] [token=<t>|leg=<l>] next: <text>``. Exit 0 for PROPOSED, PREP_IN_PROGRESS, PREP_PR_OPEN,
+[state=committed|synced] [token=<t>|leg=<l>] next: <text>``. Exit 0 for PROPOSED, PREP_IN_PROGRESS, PREP_PR_OPEN,
 PREP_PR_MERGED, CHECKED_OK and PREP_MERGED; exit 1 for REFUSED and CHECK_FAILED; exit 2 for a
 usage error.
+
+``state=committed`` means HEAD holds the prep and the docs commit (title ``docs(release): sync
+the docs of X.Y.Z``) does not exist yet; ``propose`` then prints a ``protect:`` line above its
+last line, the paths and folders the docs update must leave as they are. ``state=synced`` means
+the docs commit exists. Between the two, the leftovers of an interrupted docs update outside the
+protected folders are not dirty.
 """
 
 from __future__ import annotations
@@ -72,6 +78,19 @@ PREP_PATHS = (
     "CHANGELOG.md",
     "src/superclaude/cli/install_retired_data.py",
 )
+# The docs update of a release is committed apart, with this title (and the version after it).
+DOCS_TITLE_PREFIX = "docs(release): sync the docs of "
+# Folders the docs update must not change: product code, tests, CI, the plugin mirror, scripts, the
+# shared install runner and the release-test step files, and the work-files folder.
+PROTECTED_DIRS = (
+    "src/",
+    "tests/",
+    ".github/",
+    "plugins/",
+    "scripts/",
+    "docs/testing/release/",
+    ".dev/",
+)
 _PYPROJECT_VERSION = re.compile(r'^version\s*=\s*"([^"]+)"', re.M)
 _HEADING_VERSION = re.compile(r"^## \[([0-9]+\.[0-9]+\.[0-9]+)\]", re.M)
 _HEADING = re.compile(r"## \[([^\]]+)\]")
@@ -431,27 +450,32 @@ def _status_paths(status: str):
             yield line[:2] == "??", path
 
 
-def _dirty(status: str, version: str | None = None) -> str | None:
+def _docs_ok(path: str) -> bool:
+    """True when the docs update may change the path: it is in none of the protected folders."""
+    return not path.startswith(PROTECTED_DIRS)
+
+
+def _dirty(status: str, version: str | None = None, resume: bool = False) -> str | None:
     """The first path with changes other than prep work, or None. Allowed: the four fixed
     prep paths, the notes page of the requested version, any path under .dev/tasks/ in any
     state (task packages are always staged), and untracked files under .dev/ (the
-    work-files folder). Every other tracked change is dirty, and so is every untracked
-    file outside .dev/."""
+    work-files folder). With ``resume`` (HEAD holds the prep and the docs commit does not
+    exist yet, so a docs update was interrupted) a path outside the protected folders passes
+    too. Every other tracked change is dirty, and so is every untracked file outside .dev/."""
     for untracked, path in _status_paths(status):
         if path in PREP_PATHS or path == _notes_path(version):
             continue
         if path.startswith(".dev/tasks/") or (untracked and path.startswith(".dev/")):
             continue
+        if resume and _docs_ok(path):
+            continue
         return path
     return None
 
 
-def _committed(status: str, version: str) -> bool:
-    """True when HEAD already holds the prep (the version in pyproject.toml, in the
-    changelog and as the notes page) and no status line touches a prep path."""
-    prep = {*PREP_PATHS, _notes_path(version)}
-    if any(path in prep for _, path in _status_paths(status)):
-        return False
+def _head_holds_prep(version: str) -> bool:
+    """True when HEAD holds the prep: the version in pyproject.toml, its changelog heading
+    and its notes page."""
     pyproject = _PYPROJECT_VERSION.search(_show("HEAD", "pyproject.toml") or "")
     return bool(
         pyproject
@@ -461,6 +485,40 @@ def _committed(status: str, version: str) -> bool:
     )
 
 
+def _committed(status: str, version: str) -> bool:
+    """True when HEAD already holds the prep and no status line touches a prep path."""
+    prep = {*PREP_PATHS, _notes_path(version)}
+    if any(path in prep for _, path in _status_paths(status)):
+        return False
+    return _head_holds_prep(version)
+
+
+def _docs_commit(base: str, version: str) -> bool | None:
+    """True when a first-parent commit between the development ref and HEAD has the title of
+    the docs commit of this version; None when the read failed. Only the commits not on the
+    development tip count, so a docs commit of a dropped candidate can not make it true."""
+    code, out = _run(
+        ["git", "log", "--first-parent", "--format=%s", f"origin/{base}..HEAD"]
+    )
+    if code != 0:
+        return None
+    return DOCS_TITLE_PREFIX + version in (line.strip() for line in out.splitlines())
+
+
+def _changelog_moved(dev: str) -> bool | None:
+    """True when the development ref changed CHANGELOG.md since the branch point of HEAD (a
+    new line would then sit under [Unreleased] after the merge); None when a read failed."""
+    code, point = _run(["git", "merge-base", dev, "HEAD"])
+    if code != 0 or not point.strip():
+        return None
+    code, out = _run(
+        ["git", "diff", "--name-only", point.strip(), dev, "--", "CHANGELOG.md"]
+    )
+    if code != 0:
+        return None
+    return "CHANGELOG.md" in out.split()
+
+
 def _tree_step(ctx: dict, version: str | None) -> tuple[int | None, str | None]:
     """The refusals about the working tree, in design order. Returns (exit code, version
     already in the tree); a code ends the call."""
@@ -500,7 +558,14 @@ def _tree_step(ctx: dict, version: str | None) -> tuple[int | None, str | None]:
     code, status = _run(["git", "status", "--porcelain"])
     if code != 0:
         return _git_failed("git status", version, base), None
-    other = _dirty(status, version)
+    # Read once, before the dirty rule: whether HEAD holds the prep of the typed version and
+    # whether its docs commit exists. A resume (prep held, no docs commit yet) lets the
+    # leftovers of an interrupted docs update pass.
+    holds = version is not None and _head_holds_prep(version)
+    docs = _docs_commit(base, version) if holds else False
+    if docs is None:
+        return _git_failed("git log", version, base), None
+    other = _dirty(status, version, resume=holds and not docs)
     if other:
         return refuse(
             "dirty",
@@ -511,11 +576,25 @@ def _tree_step(ctx: dict, version: str | None) -> tuple[int | None, str | None]:
     if from_dev is None:
         return _git_failed("the ancestry read", version, base), None
     if not from_dev:
-        return refuse(
-            "not_from_development",
-            f"HEAD does not contain {dev}; make the prep branch from the development tip",
-            **fields,
-        ), None
+        if not holds:
+            return refuse(
+                "not_from_development",
+                f"HEAD does not contain {dev}; make the prep branch from the development tip",
+                **fields,
+            ), None
+        # HEAD holds the prep: development moving on is harmless unless it changed the
+        # changelog, because a new line would then sit under [Unreleased] after the merge.
+        moved = _changelog_moved(dev)
+        if moved is None:
+            return _git_failed("the branch point read", version, base), None
+        if moved:
+            return refuse(
+                "not_from_development",
+                f"{dev} changed CHANGELOG.md after this branch was made; merge {dev} into "
+                "the prep branch by hand (never a rebase), fix the changelog conflict so "
+                "the new lines stay under [Unreleased], then run prep again",
+                **fields,
+            ), None
     pyproject, changelog = _read("pyproject.toml"), _read("CHANGELOG.md")
     current = _PYPROJECT_VERSION.search(pyproject or "")
     in_tree = None
@@ -536,6 +615,11 @@ def _tree_step(ctx: dict, version: str | None) -> tuple[int | None, str | None]:
             **fields,
         ), None
     ctx["committed"] = in_tree is not None and _committed(status, in_tree)
+    if ctx["committed"] and version is None:
+        docs = _docs_commit(base, in_tree)  # a proposal run reads it only now
+        if docs is None:
+            return _git_failed("git log", version, base), None
+    ctx["synced"] = bool(ctx["committed"] and docs)
     return None, in_tree
 
 
@@ -609,12 +693,30 @@ def cmd_propose(args: argparse.Namespace) -> int:
     if code is not None:
         return code
     if in_tree is not None:
+        state, text = (
+            None,
+            f"run check {in_tree} --base origin/{base} when the page's items are done",
+        )
+        if ctx["committed"]:
+            state = "synced" if ctx["synced"] else "committed"
+            text = (
+                "the pull request comes next"
+                if ctx["synced"]
+                else "the docs update comes next"
+            )
+        if state == "committed":
+            # The paths the docs update must leave as they are: the five prep paths, then the
+            # folders of product code, tests, CI, mirror, scripts, release-test steps and work files.
+            print(
+                "protect: "
+                + ",".join((*PREP_PATHS, _notes_path(in_tree), *PROTECTED_DIRS))
+            )
         return emit(
             "PREP_IN_PROGRESS",
-            f"run check {in_tree} --base origin/{base} when the page's items are done",
+            text,
             version=in_tree,
             base=base,
-            state="committed" if ctx["committed"] else None,
+            state=state,
         )
     if version is not None:
         return emit(
diff --git a/tests/release_prep/test_docs_sync.py b/tests/release_prep/test_docs_sync.py
new file mode 100644
index 000000000..f0d98f9d5
--- /dev/null
+++ b/tests/release_prep/test_docs_sync.py
@@ -0,0 +1,246 @@
+"""The docs-update state of scripts/release_prep.py (issue 1374).
+
+`propose` says whether the docs commit of release prep exists (`state=synced`) or not
+(`state=committed`), prints the `protect:` line above its last line, accepts the leftovers of an
+interrupted docs update when HEAD already holds the prep, and does not refuse a prep branch for
+being behind a development tip that changed nothing it owns.
+
+The fake world of conftest.py answers every git read with an empty success. The three reads this
+file adds (the first-parent log, the branch point and the changelog diff of development) are
+answered by the fixture below. A case that already holds on the script before the change is a
+regression guard and says so in its docstring.
+"""
+
+import re
+
+import pytest
+
+from tests.release_prep.conftest import DEV, rp
+from tests.release_prep.test_propose import _committed
+from tests.release_prep.test_script_rules import SHAPE
+
+SUBJECT = "docs(release): sync the docs of 6.2.0"
+PROTECT_LINE = (
+    "protect: pyproject.toml,src/superclaude/__init__.py,CHANGELOG.md,"
+    "src/superclaude/cli/install_retired_data.py,docs/releases/v6.2.0.md,"
+    "src/,tests/,.github/,plugins/,scripts/,docs/testing/release/,.dev/"
+)
+LOG_READ = ["git", "log", "--first-parent", "--format=%s", f"origin/{DEV}..HEAD"]
+BRANCH_POINT = ["git", "merge-base", f"origin/{DEV}", "HEAD"]
+
+
+@pytest.fixture
+def docs_world(world, monkeypatch):
+    """The fake world plus the reads the docs-update rules add.
+
+    world.log: the subjects `git log --first-parent` prints between origin/<development> and HEAD.
+    world.log_fails / world.branch_point_fails: that read fails.
+    world.dev_changed: what the changelog diff of development since the branch point lists.
+    """
+    world.log, world.dev_changed = [], []
+    world.log_fails = world.branch_point_fails = False
+    inner = world.run
+
+    def run(argv):
+        if argv[:2] == ["git", "log"]:
+            world.calls.append(list(argv))
+            if world.log_fails:
+                return 1, ""
+            return 0, "".join(f"{subject}\n" for subject in world.log)
+        if argv[:2] == ["git", "merge-base"] and "--is-ancestor" not in argv:
+            world.calls.append(list(argv))
+            return (1, "") if world.branch_point_fails else (0, "b" * 40 + "\n")
+        if (
+            argv[:2] == ["git", "diff"]
+            and "--cached" not in argv
+            and "CHANGELOG.md" in argv
+        ):
+            world.calls.append(list(argv))
+            return 0, "".join(f"{path}\n" for path in world.dev_changed)
+        return inner(argv)
+
+    monkeypatch.setattr(rp, "_run", run)
+    return world
+
+
+def _protect_lines(out):
+    return [ln for ln in out.splitlines() if ln.startswith("protect:")]
+
+
+# --- the state and the protect line (cases 1 to 3) ---------------------------------------------
+
+
+def test_a_prep_without_a_docs_commit_prints_the_protect_line_above_its_last_line(
+    docs_world, call
+):
+    _committed(docs_world)
+    code, last, out = call("propose", "6.2.0")
+    lines = out.strip().splitlines()
+    assert code == 0 and " state=committed " in last
+    assert lines[-2] == PROTECT_LINE
+    assert "docs update comes next" in last.split(" next: ", 1)[1]
+
+
+def test_a_first_parent_docs_commit_of_this_version_makes_the_state_synced(
+    docs_world, call
+):
+    _committed(docs_world)
+    docs_world.log = [SUBJECT, "chore(release): prepare 6.2.0"]
+    code, last, out = call("propose", "6.2.0")
+    assert code == 0 and SHAPE.match(last), last
+    assert " state=synced " in last and _protect_lines(out) == []
+    assert "pull request comes next" in last.split(" next: ", 1)[1]
+
+
+def test_the_log_read_is_the_first_parent_commits_between_development_and_head(
+    docs_world, call
+):
+    _committed(docs_world)
+    call("propose", "6.2.0")
+    assert LOG_READ in docs_world.calls
+
+
+def test_a_docs_commit_of_another_version_does_not_count(docs_world, call):
+    """Regression guard: holds before the change too, because the state was always committed."""
+    _committed(docs_world)
+    docs_world.log = ["docs(release): sync the docs of 6.3.0"]
+    last = call("propose", "6.2.0")[1]
+    assert " state=committed " in last
+
+
+def test_a_failed_log_read_is_the_git_failed_refusal_not_a_clean_state(
+    docs_world, call
+):
+    _committed(docs_world)
+    docs_world.log_fails = True
+    code, last, _ = call("propose", "6.2.0")
+    assert code == 1 and " token=git_failed " in last
+
+
+def test_the_synced_line_is_in_the_fixed_shape_and_ends_the_output(docs_world, call):
+    _committed(docs_world)
+    docs_world.log = [SUBJECT]
+    code, last, out = call("propose", "6.2.0")
+    assert " state=synced " in last
+    assert SHAPE.match(last) and out.strip().splitlines()[-1] == last
+
+
+# --- the dirty rule for a resume (case 4) ------------------------------------------------------
+
+DOCS_LEFTOVERS = (
+    " M docs/user-guide/x.md\n?? docs/testing/v6.2.0/post-release-report.md\n"
+)
+
+
+def test_leftovers_of_an_interrupted_docs_update_are_not_dirty_while_no_docs_commit_exists(
+    docs_world, call
+):
+    _committed(docs_world)
+    docs_world.status = DOCS_LEFTOVERS
+    code, last, _ = call("propose", "6.2.0")
+    assert code == 0 and " state=committed " in last
+
+
+def test_the_same_leftovers_are_dirty_once_the_docs_commit_exists(docs_world, call):
+    """Regression guard: a docs path was always dirty after the prep commit."""
+    _committed(docs_world)
+    docs_world.log = [SUBJECT]
+    docs_world.status = DOCS_LEFTOVERS
+    code, last, _ = call("propose", "6.2.0")
+    assert code == 1 and " token=dirty " in last and "docs/user-guide/x.md" in last
+
+
+@pytest.mark.parametrize("docs_commit", [False, True], ids=["before", "after"])
+def test_a_changed_product_file_is_dirty_in_both_states(docs_world, call, docs_commit):
+    """Regression guard: a path in a protected folder was always dirty."""
+    _committed(docs_world)
+    docs_world.log = [SUBJECT] if docs_commit else []
+    docs_world.status = " M src/superclaude/cli/x.py\n"
+    code, last, _ = call("propose", "6.2.0")
+    assert code == 1 and " token=dirty " in last and "src/superclaude/cli/x.py" in last
+
+
+@pytest.mark.parametrize("path", ["tests/x.py", ".github/x.yml", "scripts/x.py"])
+def test_every_protected_folder_stays_dirty_while_no_docs_commit_exists(
+    docs_world, call, path
+):
+    """Regression guard: a path in a protected folder was always dirty."""
+    _committed(docs_world)
+    docs_world.status = f" M {path}\n"
+    code, last, _ = call("propose", "6.2.0")
+    assert code == 1 and " token=dirty " in last and path in last
+
+
+def test_a_changed_prep_path_turns_the_state_back_to_uncommitted(docs_world, call):
+    """The docs leftovers pass (a resume) and the changed prep path still turns the state off."""
+    _committed(docs_world)
+    docs_world.status = " M CHANGELOG.md\n" + DOCS_LEFTOVERS
+    code, last, _ = call("propose", "6.2.0")
+    assert code == 0 and "PREP_IN_PROGRESS" in last and "state=" not in last
+
+
+def test_a_resume_needs_a_version_so_a_proposal_run_keeps_the_old_rule(
+    docs_world, call
+):
+    """Regression guard: with no version typed, a docs path stays dirty as it always was."""
+    _committed(docs_world)
+    docs_world.status = DOCS_LEFTOVERS
+    last = call("propose")[1]
+    assert " token=dirty " in last
+
+
+# --- development moved while the docs update ran (cases 8 and 9) -----------------------------------
+
+
+def test_a_development_tip_that_did_not_touch_the_changelog_does_not_block_a_rerun(
+    docs_world, call
+):
+    _committed(docs_world)
+    docs_world.has_dev_tip = False  # development gained a commit that HEAD lacks
+    docs_world.dev_changed = []
+    code, last, _ = call("propose", "6.2.0")
+    assert code == 0 and " state=committed " in last
+    assert BRANCH_POINT in docs_world.calls
+
+
+def test_a_development_tip_that_changed_the_changelog_is_refused_with_the_merge_by_hand_text(
+    docs_world, call
+):
+    _committed(docs_world)
+    docs_world.has_dev_tip = False
+    docs_world.dev_changed = ["CHANGELOG.md"]
+    code, last, _ = call("propose", "6.2.0")
+    text = last.split(" next: ", 1)[1]
+    assert code == 1 and " token=not_from_development " in last
+    assert "merge" in text and "by hand" in text and "never a rebase" in text
+    assert re.search(r"changelog", text, re.I)
+
+
+def test_without_a_prep_commit_a_development_tip_behind_head_is_refused_as_before(
+    docs_world, call
+):
+    """Regression guard: the refusal is unchanged when HEAD does not hold the prep."""
+    docs_world.has_dev_tip = False
+    code, last, _ = call("propose", "6.2.0")
+    assert code == 1 and " token=not_from_development " in last
+    assert "make the prep branch from the development tip" in last
+
+
+def test_after_the_docs_commit_a_later_changelog_change_of_development_is_refused(
+    docs_world, call
+):
+    """Regression guard: the late refusal that the last step of the docs update prints."""
+    _committed(docs_world)
+    docs_world.log = [SUBJECT]
+    docs_world.has_dev_tip = False
+    docs_world.dev_changed = ["CHANGELOG.md"]
+    code, last, _ = call("propose", "6.2.0")
+    assert code == 1 and " token=not_from_development " in last
+
+
+def test_a_failed_branch_point_read_is_the_git_failed_refusal(docs_world, call):
+    _committed(docs_world)
+    docs_world.has_dev_tip = False
+    docs_world.branch_point_fails = True
+    code, last, _ = call("propose", "6.2.0")
+    assert code == 1 and " token=git_failed " in last
diff --git a/tests/release_prep/test_script_rules.py b/tests/release_prep/test_script_rules.py
index 1f450879a..1bd797c9d 100644
--- a/tests/release_prep/test_script_rules.py
+++ b/tests/release_prep/test_script_rules.py
@@ -24,7 +24,7 @@ WORDS = {
 SHAPE = re.compile(
     r"^RELEASE_PREP (?P<word>[A-Z_]+)"
     r"(?: version=[0-9]+\.[0-9]+\.[0-9]+)?(?: base=\S+)?(?: pr=[0-9]+)?(?: commit=[0-9a-f]{40})?"
-    r"(?: state=committed)?(?: (?:token|leg)=[a-z_]+)? next: \S.*$"
+    r"(?: state=(?:committed|synced))?(?: (?:token|leg)=[a-z_]+)? next: \S.*$"
 )
 
 
@@ -100,6 +100,7 @@ def test_the_last_line_has_the_fixed_shape_and_the_exit_code_of_its_word(
 def test_the_shape_accepts_the_state_field_and_rejects_an_unknown_field():
     head = "RELEASE_PREP PREP_IN_PROGRESS version=6.2.0 base=dev"
     assert SHAPE.match(f"{head} state=committed next: go")
+    assert SHAPE.match(f"{head} state=synced next: go")
     assert not SHAPE.match(f"{head} state=other next: go")
     assert not SHAPE.match(f"{head} extra=1 next: go")
     assert not SHAPE.match(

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
