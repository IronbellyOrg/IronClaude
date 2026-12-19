b94118398038781167fa7701b1c901c715493f1f
Review one task for spec compliance.

Task brief: ## Task 6: Remove the tests that pin the removed prose

Depends on: Task 5

Remove, and nothing more, the tests and entries that pin the text Task 5 deleted. Do not rewrite a removed test as a new wording test.

- `tests/skills/test_release_prep_protocol.py`: `test_check_runs_before_commit`, `test_the_check_runs_again_after_staging_and_before_the_commit` and `test_the_stage_line_names_the_five_paths_and_the_commit_line_the_fixed_title`.
- `tests/skills/test_release_prep_recovery.py`: `pinned_lines`, `pin_problems` and `test_the_stage_commit_and_pathspec_bullets_equal_the_pinned_strings`; in `test_the_scope_leg_decides_the_pathspec_commit` keep the script half (the scope detail line) and drop the skill and ref half; drop imports and the `WORKER_CONTRACT` constant when nothing uses them. Keep `test_the_page_tells_a_by_hand_reader_the_path_limited_commit` (the page is unchanged).
- `tests/skills/test_release_prep_runs_post_release.py`: `test_case_3_the_waves_run_prep_commit_sync_byte_diff_stage_docs_check_docs_commit_then_the_pull_request`, `test_the_docs_paths_are_data_never_shell_text` and `test_m3_the_stage_line_reads_the_same_listing_and_says_how_a_rename_is_staged`, plus any other test of this file that fails only because it reads a removed line.
- `tests/skills/test_worker_contract.py`: the five pin tuples whose first element is `_RELEASE_PREP_SKILL` (the stage line, the two commit lines, the docs stage line, the docs commit line), their comment, and `_RELEASE_PREP_REASON` and `_RELEASE_PREP_SKILL` when no pin uses them any more.
- `tests/docs/test_release_procedure.py`: `test_stage_and_commit_lines_equal_the_prep_skill`; the page's own command list stays because the page is unchanged.
- `tests/release_prep/test_parity.py`: `_stage_paths`, `test_the_skill_stage_line_and_the_script_name_the_same_five_paths`, `test_the_skill_stage_line_and_the_skill_test_name_the_same_five_paths` and `test_a_path_dropped_from_the_stage_line_makes_the_comparison_fail`; fix its module docstring line about the stage line and drop `SKILL_MD` when unused. Keep the test that compares the script's paths with `FIVE_PATHS`.

Acceptance criteria:
- T6.AC1: These commands pass in this order: `uv run pytest tests/release_prep/ -v`, then `uv run pytest tests/skills/test_release_prep_protocol.py tests/skills/test_release_prep_recovery.py tests/skills/test_release_prep_runs_post_release.py tests/skills/test_worker_contract.py tests/docs/test_release_procedure.py -v`, then `uv run pytest`, then `make lint`, then `make sync-dev`, then `make verify-sync`.
- T6.AC2: Every removed test is named in the pull request body with the reason (its line is gone), and the body states lines added and removed, code and tests apart; the net change of the tests is a deletion.
- T6.AC3: No `.claude/` file and no file outside the allowed list is staged; `.dev/tasks` of this package is staged.
Global constraints: ## Constraints

- Build small (Clay's order, issue 1474): do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`. The shape and size models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`. Reuse first, delete first, smallest script, one small test per behaviour, script behaviour only, no test that pins skill or command wording, no test per error code, no matrix.
- Module list: one new file, `scripts/release_prep_write.py`. Test list: three new tests (the fixture goes into the existing `tests/release_prep/conftest.py`). Nothing else is new. No state file, no option nobody asked for, no new rules file.
- `scripts/release_prep.py` and `scripts/gen_retired_install_data.py` stay unchanged. The writer imports the first by name and runs the second as it is.
- Allowed files: the writer, `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, existing files under `tests/release_prep/`, only the prose pins of the removed text in `tests/skills/test_release_prep_protocol.py`, `tests/skills/test_release_prep_recovery.py`, `tests/skills/test_release_prep_runs_post_release.py`, `tests/skills/test_worker_contract.py` and `tests/docs/test_release_procedure.py`, and one `CHANGELOG.md` entry under `[Unreleased]`. Stop and ask before leaving this list. `docs/developer-guide/release-procedure.md` and `docs/developer-guide/release-pipeline.md` are not in it and stay as they are.
- Plain English in every changed text; no em or en dashes. The `CHANGELOG.md` heading starts with one of the five labels.
- Edit skill files under `src/superclaude/`, then run `make sync-dev`; never stage `.claude/` files.
- The pull request states the lines added and removed (code and tests apart) and names what was reused: `_section`, `_tags`, `_docs_commit`, `_notes_path`, `PREP_PATHS`, `DOCS_TITLE_PREFIX` and `main` of `scripts/release_prep.py`, and `scripts/gen_retired_install_data.py`.
Start sha: b94118398038781167fa7701b1c901c715493f1f
Diff against the start snapshot: diff --git a/tests/docs/test_release_procedure.py b/tests/docs/test_release_procedure.py
index 5f44297fa..4c5e2c80c 100644
--- a/tests/docs/test_release_procedure.py
+++ b/tests/docs/test_release_procedure.py
@@ -11,7 +11,6 @@ import pytest
 
 _REPO = Path(__file__).resolve().parents[2]
 _PAGE = _REPO / "docs" / "developer-guide" / "release-procedure.md"
-_PREP_SKILL = _REPO / "src/superclaude/skills/sc-release-prep-protocol/SKILL.md"
 _TEXT = _PAGE.read_text(encoding="utf-8")
 
 _FORK = "--repo IronbellyOrg/IronClaude"
@@ -274,17 +273,6 @@ def test_prep_stops_here_and_is_not_run_again_after_the_merge():
     assert "/sc:release-testing --commit <sha>" not in step2
 
 
-def test_stage_and_commit_lines_equal_the_prep_skill():
-    # The merged prep skill owns the stage line and the commit line; the page copies both.
-    skill = _PREP_SKILL.read_text(encoding="utf-8")
-    add = re.search(r"`(git add [^`]+)`", skill)
-    commit = re.search(r"`(git commit -m [^`]+)`", skill)
-    assert add and commit, "the prep skill no longer carries its stage and commit lines"
-    lines = _fenced_lines(_section("Step 2"))
-    assert add.group(1) in lines
-    assert commit.group(1) in lines
-
-
 def test_the_by_hand_record_line_has_the_form_of_the_contract():
     # Text only: this file never runs record.sh. The form is `check --staging <role value> --repo
     # <R> --head <40-hex>`; if the real script's usage line differs, this row and the page change
diff --git a/tests/release_prep/test_parity.py b/tests/release_prep/test_parity.py
index 84047445c..f6b796ce9 100644
--- a/tests/release_prep/test_parity.py
+++ b/tests/release_prep/test_parity.py
@@ -6,7 +6,7 @@ weaken the release backstop with no test failing:
 * the release tag list and the newest tag (release.sh ``newest_remote_tag``),
 * the template tokens of a notes page (release.sh ``notes_token_line``),
 * the ``SOURCE_TAGS`` read (inline in the ``before`` subcommand of release.sh),
-* the five prep paths (the skill's stage line, the script, FIVE_PATHS of the skill test),
+* the five prep paths (the script and FIVE_PATHS of the skill test; the writer imports them),
 * the branch-role name rules (src/superclaude/cli/branch_roles.py).
 
 release.sh is read here and never edited; the shell copies run for real in bash on the same
@@ -25,7 +25,6 @@ from tests.skills.test_release_prep_protocol import FIVE_PATHS
 
 BASH = shutil.which("bash") or "/bin/bash"
 RELEASE_SH = ROOT / "src/superclaude/skills/sc-release-protocol/scripts/release.sh"
-SKILL_MD = ROOT / "src/superclaude/skills/sc-release-prep-protocol/SKILL.md"
 TEMPLATE = ROOT / "src/superclaude/templates/workflow/changelog_template.md"
 SCRIPT_TEXT = SCRIPT.read_text(encoding="utf-8")
 
@@ -258,38 +257,14 @@ def test_the_source_tags_patterns_equal_those_of_release_sh():
 # --- the five prep paths ------------------------------------------------------------------------
 
 
-def _stage_paths(skill_text: str) -> set[str]:
-    """The paths the skill's stage line names (the line with the typed add command)."""
-    line = next(ln for ln in skill_text.splitlines() if "`git add " in ln)
-    found = re.search(r"`git add ([^`]+)`", line)
-    assert found, line
-    return set(found.group(1).split())
-
-
 SCRIPT_PATHS = {*rp.PREP_PATHS, rp._notes_path("X.Y.Z")}
 
 
-def test_the_skill_stage_line_and_the_script_name_the_same_five_paths():
-    assert _stage_paths(SKILL_MD.read_text(encoding="utf-8")) == SCRIPT_PATHS
-
-
-def test_the_skill_stage_line_and_the_skill_test_name_the_same_five_paths():
-    assert _stage_paths(SKILL_MD.read_text(encoding="utf-8")) == set(FIVE_PATHS)
-
-
 def test_the_script_and_the_skill_test_name_the_same_five_paths():
     assert SCRIPT_PATHS == set(FIVE_PATHS)
     assert len(FIVE_PATHS) == 5
 
 
-@pytest.mark.parametrize("dropped", sorted(FIVE_PATHS))
-def test_a_path_dropped_from_the_stage_line_makes_the_comparison_fail(dropped):
-    text = SKILL_MD.read_text(encoding="utf-8").replace(f" {dropped}", "")
-    assert dropped not in _stage_paths(text)
-    assert _stage_paths(text) != SCRIPT_PATHS
-    assert _stage_paths(text) != set(FIVE_PATHS)
-
-
 # --- the branch-role names -------------------------------------------------------------------------
 
 # (name, a plain branch name): the table both the script and branch_roles.py must agree on.
diff --git a/tests/skills/test_release_prep_protocol.py b/tests/skills/test_release_prep_protocol.py
index 8de69efc6..8e74bab62 100644
--- a/tests/skills/test_release_prep_protocol.py
+++ b/tests/skills/test_release_prep_protocol.py
@@ -73,29 +73,6 @@ def test_the_stop_codes_of_the_error_table_equal_those_in_the_text():
     assert elsewhere == in_table  # the text uses every code of the table and no other
 
 
-def test_check_runs_before_commit():
-    lines = TEXT.splitlines()
-    check = next(i for i, ln in enumerate(lines) if "release_prep.py check" in ln)
-    stage = next(i for i, ln in enumerate(lines) if "`git add " in ln)
-    commit = next(i for i, ln in enumerate(lines) if "`git commit " in ln)
-    assert check < stage < commit
-
-
-def test_the_check_runs_again_after_staging_and_before_the_commit():
-    # the first check runs before anything is staged, so only a second check can catch a stray staged path
-    lines = TEXT.splitlines()
-    stage = next(i for i, ln in enumerate(lines) if "`git add " in ln)
-    commit = next(i for i, ln in enumerate(lines) if "`git commit " in ln)
-    between = lines[stage + 1 : commit]
-    assert any("release_prep.py check" in ln and "staged" in ln for ln in between)
-
-
-def test_the_stage_line_names_the_five_paths_and_the_commit_line_the_fixed_title():
-    stage = next(ln for ln in TEXT.splitlines() if "`git add " in ln)
-    assert all(path in stage for path in FIVE_PATHS)
-    assert 'git commit -m "chore(release): prepare X.Y.Z"' in TEXT
-
-
 def test_the_text_names_the_stop_sentence():
     assert "Prep ends when its one pull request is open, green and clean" in section(
         "Waves"
diff --git a/tests/skills/test_release_prep_recovery.py b/tests/skills/test_release_prep_recovery.py
index 63d872143..21a7a2afc 100644
--- a/tests/skills/test_release_prep_recovery.py
+++ b/tests/skills/test_release_prep_recovery.py
@@ -5,7 +5,6 @@ the fake world of tests/release_prep, so a text that promises what the script do
 or a page that loses an item the skill names, fails here.
 """
 
-import ast
 import re
 from pathlib import Path
 
@@ -21,7 +20,6 @@ SKILL = SKILL_DIR / "SKILL.md"
 REF = SKILL_DIR / "refs" / "prep-items.md"
 COMMAND = ROOT / "src" / "superclaude" / "commands" / "release-prep.md"
 PAGE = ROOT / "docs" / "developer-guide" / "release-procedure.md"
-WORKER_CONTRACT = ROOT / "tests" / "skills" / "test_worker_contract.py"
 
 CODE = re.compile(r"E-[A-Z]+(?:-[A-Z]+)*")
 
@@ -132,84 +130,6 @@ def test_the_stopped_line_of_the_skill_matches_the_script_shape_for_every_code()
         assert f"STOP `{code}`" in section(skill, "Error handling"), code
 
 
-# -- the typed lines and the pins of the worker contract (N-11) ------------------------------
-
-
-def pinned_lines() -> list[tuple[str, str]]:
-    """(verb, line) of every pin of the release-prep skill in test_worker_contract.py."""
-    tree = ast.parse(read(WORKER_CONTRACT))
-    return [
-        (ast.literal_eval(node.elts[1]), ast.literal_eval(node.elts[2]))
-        for node in ast.walk(tree)
-        if isinstance(node, ast.Tuple)
-        and len(node.elts) == 3
-        and isinstance(node.elts[0], ast.Name)
-        and node.elts[0].id == "_RELEASE_PREP_SKILL"
-    ]
-
-
-def pin_problems(skill_text: str, pins: list[tuple[str, str]]) -> list[str]:
-    """What differs between the typed bullets of the skill and the pinned strings."""
-    if [verb for verb, _ in pins] != [
-        "git add",
-        "git commit",
-        "git commit",
-        "git add",
-        "git commit",
-    ]:
-        return [
-            "the pins are not stage, commit, pathspec commit, docs stage, docs commit: "
-            f"{pins}"
-        ]
-    stage, commit, pathspec, docs_stage, docs_commit = (line for _, line in pins)
-    lines = [ln.strip() for ln in skill_text.splitlines()]
-    problems = [
-        f"{name} bullet is not in the skill"
-        for name, bullet in (
-            ("stage", stage),
-            ("commit", commit),
-            ("pathspec commit", pathspec),
-            ("docs stage", docs_stage),
-            ("docs commit", docs_commit),
-        )
-        if bullet not in lines
-    ]
-    first_add = next((ln for ln in lines if "git add " in ln), None)
-    first_commit = next((ln for ln in lines if "git commit -m" in ln), None)
-    if first_add != stage:
-        problems.append(
-            "the first git add line of the skill is not the pinned stage bullet"
-        )
-    if first_commit != commit:
-        problems.append(
-            "the first git commit line of the skill is not the pinned commit bullet"
-        )
-    if not problems and not (
-        lines.index(stage)
-        < lines.index(commit)
-        < lines.index(pathspec)
-        < lines.index(docs_stage)
-        < lines.index(docs_commit)
-    ):
-        problems.append(
-            "the stage, commit, pathspec, docs stage and docs commit bullets are out of order"
-        )
-    return problems
-
-
-def test_the_stage_commit_and_pathspec_bullets_equal_the_pinned_strings():
-    pins, skill = pinned_lines(), read(SKILL)
-    assert pin_problems(skill, pins) == []
-    # the guard must see a changed bullet: change each one in a copy of the skill
-    for _, bullet in pins:
-        changed = skill.replace(bullet[2:], bullet[2:] + " --no-verify")
-        assert changed != skill
-        assert pin_problems(changed, pins), bullet
-    # and it must see a changed pin
-    moved = [(verb, line.replace("X.Y.Z", "A.B.C")) for verb, line in pins]
-    assert pin_problems(skill, moved)
-
-
 # -- the error table and the command (N-06, R-03) --------------------------------------------
 
 SCENARIOS = {
@@ -339,7 +259,9 @@ def test_the_skill_routes_a_committed_prep_to_the_docs_update_and_a_synced_one_t
     assert "Not a stop" in synced and "Wave 3" in synced
 
 
-def test_the_scope_leg_decides_the_pathspec_commit(run):
+def test_the_scope_leg_passes_staged_task_files_and_says_they_stay_out_of_the_commit(
+    run,
+):
     world = run.world
     prep(world)
     world.staged = [".dev/tasks/to-do/x/x.md", *FIVE]
@@ -347,18 +269,6 @@ def test_the_scope_leg_decides_the_pathspec_commit(run):
     scope = next(ln for ln in out.splitlines() if ln.startswith("CHECK scope"))
     assert scope.startswith("CHECK scope pass")
     assert "task path(s) are staged and must stay out of the prep commit" in scope
-    skill = read(SKILL)
-    pathspec = pinned_lines()[2][1]
-    assert (
-        "when `git diff --cached --name-only` lists a path outside those five"
-        in pathspec
-    )
-    assert pathspec[2:] in skill
-    table = section(skill, "Error handling")
-    assert re.search(
-        r"^\| The scope leg says task paths are staged \| .*pathspec line", table, re.M
-    )
-    assert "pathspec" in section(read(REF), "Part 2: the nine legs of the check")
 
 
 # -- text-only fixes of the skill and the ref (N-03, N-05, N-09, R-07) ------------------------
diff --git a/tests/skills/test_release_prep_runs_post_release.py b/tests/skills/test_release_prep_runs_post_release.py
index 1fcfdac5a..b9cfa00d4 100644
--- a/tests/skills/test_release_prep_runs_post_release.py
+++ b/tests/skills/test_release_prep_runs_post_release.py
@@ -88,22 +88,6 @@ def test_case_2_the_waves_name_the_two_parameters_and_never_the_callee_or_its_in
     assert not forbidden.search(waves), forbidden.search(waves)
 
 
-def test_case_3_the_waves_run_prep_commit_sync_byte_diff_stage_docs_check_docs_commit_then_the_pull_request():
-    lines = _section(_prep_skill(), "Waves").splitlines()
-
-    def at(needle: str, start: int = 0) -> int:
-        return next(i for i, ln in enumerate(lines) if i >= start and needle in ln)
-
-    prep_commit = at('`git commit -m "chore(release): prepare X.Y.Z"`')
-    sync = at("run `DOCS_SYNC` with `DOCS_SYNC_ARGS`", prep_commit)
-    byte_diff = at("`git diff --quiet HEAD -- <the five paths>`", sync)
-    stage = at("`git add -- <paths>`", byte_diff)
-    check = at("check X.Y.Z --base origin/<base> --docs", stage)
-    docs_commit = at('`git commit -m "docs(release): sync the docs of X.Y.Z"', check)
-    pull_request = at("/sc:pr-submit --monitor 3", docs_commit)
-    assert prep_commit < sync < byte_diff < stage < check < docs_commit < pull_request
-
-
 STOP_SENTENCES = {
     "E-SYNC": "the docs update did not finish; read its report at `<report_path>` (or: no report was written), fix what it names, then run `/sc:release-prep X.Y.Z` again: the rerun starts the docs update again over the files it left",
     "E-PROTECT": "the docs update changed what prep protects: `<path or leg>`; its report is at `<report_path>` (or: no report was written); discard that change (restore a changed file from the prep commit, remove a new file), then run `/sc:release-prep X.Y.Z` again",
@@ -262,21 +246,6 @@ def test_case_6_no_installed_text_prints_a_post_release_command_for_a_person():
         assert not re.search(r"next:\s*`?/sc:post-release", text), path.name
 
 
-def test_the_docs_paths_are_data_never_shell_text():
-    """Security review finding on the pull request: a path with shell characters must not run."""
-    waves = _flat(_section(_prep_skill(), "Waves"))
-    rule = (
-        "Paths are data, never shell text: read them in the NUL-separated form "
-        "(`git status --porcelain=v1 -z --untracked-files=all`) and pass each path to the "
-        "stage and the commit as its own single-quoted argument, never by pasting the "
-        "listing into a command line"
-    )
-    assert rule in waves
-    assert "a listing that cannot be quoted safely is STOP `E-PROTECT`" in waves
-    # the rule comes before the stage line
-    assert waves.index(rule) < waves.index("`git add -- <paths>`")
-
-
 # --- the nine minor findings of the final check (stage5-final-check.md) -----------------------------
 
 
@@ -292,19 +261,6 @@ def test_m2_the_overview_never_offers_a_commit_on_the_anchor_route():
     assert "no commit, pull request or command is offered to the person" in line
 
 
-def test_m3_the_stage_line_reads_the_same_listing_and_says_how_a_rename_is_staged():
-    waves = _flat(_section(_prep_skill(), "Waves"))
-    assert (
-        "where `<paths>` are the paths of that `-z` listing, except those under `.dev/`"
-        in waves
-    )
-    assert "git status --porcelain --untracked-files=all` lists" not in waves
-    assert (
-        "A rename is listed as the new path and then the old path: pass both, so the "
-        "stage and the commit take the new file and the removal of the old one"
-    ) in waves
-
-
 def test_m4_the_prep_command_description_names_the_docs_update_and_the_second_commit():
     head = PREP_COMMAND.read_text(encoding="utf-8").split("---", 2)[1]
     (desc,) = [ln for ln in head.splitlines() if ln.startswith("description:")]
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 38f6d9a41..2449cf704 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -3314,11 +3314,6 @@ _CLOSEOUT_REASON = (
     "/sc:closeout is on the never-as-worker list; its pull request and issue reads "
     "and writes run only in the coordinator or person session"
 )
-_RELEASE_PREP_SKILL = "src/superclaude/skills/sc-release-prep-protocol/SKILL.md"
-_RELEASE_PREP_REASON = (
-    "/sc:release-prep is on the never-as-worker list; its stage and commit lines run only "
-    "in a person's own session, after the check, and it never pushes or merges"
-)
 _POST_RELEASE_REASON = (
     "/sc:post-release is on the never-as-worker list; its temporary checkout of the tag and its "
     "other git writes run only in a person's own session, where a person confirms each outward step"
@@ -5104,35 +5099,6 @@ WRITE_VERB_CLASSIFICATION = {
         "gh api",
         'refuse gh_failed "gh api repos/$R/issues/$1/comments failed: $(clip "$(head -n 1 "$WORK/gh.err")")"',
     ): ("read-only", _RT_MESSAGE),
-    # /sc:release-prep (issue 1321): the stage line and the commit line of the skill, run
-    # only in a person's own session after the early check (the skill pushes and merges nothing).
-    (
-        _RELEASE_PREP_SKILL,
-        "git add",
-        "- Only after the check passes, stage with `git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`",
-    ): ("never-worker", _RELEASE_PREP_REASON),
-    (
-        _RELEASE_PREP_SKILL,
-        "git commit",
-        '- and commit with `git commit -m "chore(release): prepare X.Y.Z"`',
-    ): ("never-worker", _RELEASE_PREP_REASON),
-    (
-        _RELEASE_PREP_SKILL,
-        "git commit",
-        '- or, when `git diff --cached --name-only` lists a path outside those five (task files under `.dev/tasks/` stay staged), commit with `git commit -m "chore(release): prepare X.Y.Z" -- pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`',
-    ): ("never-worker", _RELEASE_PREP_REASON),
-    # The docs stage line and the docs commit line (issue 1374): the second commit of prep, made
-    # only in a person's own session after the docs update and its --docs check.
-    (
-        _RELEASE_PREP_SKILL,
-        "git add",
-        "- Stage what the docs update wrote with `git add -- <paths>`, where `<paths>` are the paths of that `-z` listing, except those under `.dev/`",
-    ): ("never-worker", _RELEASE_PREP_REASON),
-    (
-        _RELEASE_PREP_SKILL,
-        "git commit",
-        '- and commit with `git commit -m "docs(release): sync the docs of X.Y.Z" -- <paths>`',
-    ): ("never-worker", _RELEASE_PREP_REASON),
     # /sc:release (issue 1269): the skill's typed lines, and the script's reads and its two
     # writer functions (the one pinned merge, the tag push, the temporary checkout).
     (


Codegraph context: index_state: fresh; checked_at: 2026-12-19T00:55:34Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1474; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1474
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: same as the first review: no dependents of the removed tests and constants; focused gates 386 and 1697 passed

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/release_prep/test_parity.py b/tests/release_prep/test_parity.py
index 5b44bea9a..f6b796ce9 100644
--- a/tests/release_prep/test_parity.py
+++ b/tests/release_prep/test_parity.py
@@ -25,7 +25,6 @@ from tests.skills.test_release_prep_protocol import FIVE_PATHS
 
 BASH = shutil.which("bash") or "/bin/bash"
 RELEASE_SH = ROOT / "src/superclaude/skills/sc-release-protocol/scripts/release.sh"
-SKILL_MD = ROOT / "src/superclaude/skills/sc-release-prep-protocol/SKILL.md"
 TEMPLATE = ROOT / "src/superclaude/templates/workflow/changelog_template.md"
 SCRIPT_TEXT = SCRIPT.read_text(encoding="utf-8")
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/release_prep/test_parity.py:28 anchor="drop `SKILL_MD` when unused" chk=n,n,n,y family=unused-constant-left fix=delete line 28 (SKILL_MD = ROOT / "src/superclaude/skills/sc-release-prep-protocol/SKILL.md"); a grep of tests/, scripts/ and src/ finds no other use in this file covers="drop `SKILL_MD` when unused" first=A1 origin=new: SKILL_MD is still defined in test_parity.py but nothing in the file reads it. Ruff does not flag an unused module constant, so lint passes anyway.
F1.2 sev=blocking trigger=B1 ac=T6.AC3 at=.dev/tasks/to-do/TASK-WF-issue1474Release-20261219-004755/progress.md:1 anchor=".dev/tasks of this package is staged" chk=y,n,n,n family=package-not-fully-staged fix=run git add .dev/tasks so progress.md, artifacts/codegraph.md and artifacts/retries/ are staged (staging only, no commit) first=A1 origin=new: git status shows these three package entries as ?? (untracked), while the other package files are staged A.

Saved-probe re-check hit locations (may be empty): package staged: git status shows none untracked under .dev/tasks (git add .dev/tasks run)
(no match)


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
