<!-- trimmed 2026-12-22 from 456 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-issue1474Release-20261219-004755/artifacts/retries/T6/prompt-2-1.md -->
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
[trimmed: 30 lines copied from .dev/tasks/done/TASK-WF-issue1474Release-20261219-004755/artifacts/retries/T6/prompt-1-1.md lines 32-61]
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
[trimmed: 332 lines copied from .dev/tasks/done/TASK-WF-issue1474Release-20261219-004755/artifacts/retries/T6/prompt-1-1.md lines 75-406]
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
