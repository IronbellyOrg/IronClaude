---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-085214
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Retire the old top-level agents, commands and skills folders (issue 1787)

Source: ./source.md
Goal: The repository keeps no third copy of the agents, commands and skills: the root `agents/`, `commands/`, `skills/` folders and `.claude-plugin/` are gone, nothing reads or requires them, and each of the 89 audit statements has a recorded outcome.

## Constraints

- Question D1 is answered "retire" (the repository root is no longer meant to load as a Claude Code plugin): the coordinator's reply of 2026-12-27, from decision run 20261227T084256Z-1787-top-folders made on the owner's order. No file outside `.dev/` is changed until the plan is approved.
- Do not change anything under `plugins/superclaude/`. Do not change `src/superclaude/` except the two root-folder fallbacks in `src/superclaude/cli/install_skill.py`.
- File no follow-up issue (owner's standing order, 2026-12-27). Anything left open is written as a known note in the pull request text; no audit statement gets the outcome "moved to an issue".
- Dated records (`docs/releases/`, `docs/designs/spec-panel-review-loop.md`, `docs/testing/`, `tests/skills/fixtures/review_severity_sweep_edits.yaml` and its twin `.dev/review-severity-rule/sweep-edits.yaml`) stay as written.
- Use `uv run` for every Python command. A full suite run (`uv run pytest -q` or `make test`) needs a slot from the coordinator first: ask before starting it.

## Phase 1: Installer stops reading the root skills folder

## Task 1: Remove both root-skills fallbacks from the skill installer

Covers: REQ-1787002

Before the first edit of any task, get a full-suite slot, run `uv run pytest -q` and record each failing test by name in `./artifacts/baseline-tests.md` (F3).

In `src/superclaude/cli/install_skill.py` delete the source-checkout block in `_get_skill_source` (lines 144-148) and the one in `list_available_skills` (lines 185-187), so both read only the packaged `skills/` folder next to the package. Add one test to `tests/cli/test_install_skill_safety.py` that builds a fake checkout (a `src/superclaude/` layout plus a root `skills/<name>/SKILL.md`) in a temporary folder and points the module at it. In `scripts/gen_retired_install_data.py` remove `ROOT_SKILLS_DIR` (line 43), its comment and its use in `_shipped_skills` (line 112), which exist only to mirror that fallback. This script is outside the issue's allowed file list; record it as an exception with this reason. The new test's file, `tests/cli/test_install_skill_safety.py`, is also outside that list; record it as an exception too (F2).

Acceptance criteria:
- A skill that exists only in the root `skills/` folder of a source checkout is neither listed nor resolved; the new test fails before the change and passes after it.
- Every packaged skill is listed and installed as before: `uv run pytest tests/cli/test_install_skill_safety.py tests/cli/test_install_retired_files.py -q` passes.
- The callers of `list_available_skills` and `_get_skill_source` (the install-skill command in `src/superclaude/cli/main.py` and `src/superclaude/cli/install_skills.py`) need no change.
- Running `scripts/gen_retired_install_data.py` in its check mode, as `tests/cli/test_install_retired_files.py` does, reports no change to `src/superclaude/cli/install_retired_data.py`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/install_skill.py:180

## Phase 2: Tests stop requiring the root copies

## Task 2: Drop every test line that names a root copy

Covers: REQ-1787002

Edit only test files, keeping their coverage of the maintained copies:

- `tests/commands/test_help_text_fixes.py`: remove the root entries at lines 17, 41, 92 and 93.
- `tests/skills/test_issue_worker_agents.py`: remove `"agents"`, `"commands"`, `"skills"` from `_SURFACE_DIRS` (lines 798-800) and the two root labels expected at lines 967-968; adjust the test's name or docstring if it still says it covers the repository root.
- `tests/skills/test_review_severity_rule.py`: remove `"commands"`, `"agents"`, `"skills"` from `_SCAN_TREES` (line 28), the root arguments in the scan at line 174, and the `SWEEP_ALLOW` entry for `agents/sc-pm-agent.md` (lines 403-406).
- `tests/cli/test_install_retired_files.py`: remove the optional root `skills/` read (lines 89-91).

Acceptance criteria:
- No test reads or expects a file under the root `agents/`, `commands/` or `skills/` folders, apart from the retirement list in `tests/docs/test_retired_docs_absent.py`.
- `uv run pytest tests/commands/test_help_text_fixes.py tests/skills/test_issue_worker_agents.py tests/skills/test_review_severity_rule.py tests/cli/test_install_retired_files.py -q` passes.

## Phase 3: Remove the old copies

## Task 3: Delete the three root folders and the root plugin file, and pin their absence

Depends on: Task 2

Covers: REQ-1787003, REQ-1787004

Before deleting, search references for each of the 43 files under `agents/` (21), `commands/` (20) and `skills/` (2) and for `.claude-plugin/plugin.json` with `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, and write the result to `./artifacts/reference-search.md`: one row per file with the search text, the hit count, and each hit that means the root copy with what was done about it. For names shared with maintained copies (such as `SKILL.md`), search the root-relative path. Then remove the 43 files and `.claude-plugin/plugin.json` with `git rm`. Add `agents`, `commands`, `skills` and `.claude-plugin` to `_RETIRED` in `tests/docs/test_retired_docs_absent.py`, replacing the now redundant `commands/sc-git.md` entry only if its coverage stays the same.

Acceptance criteria:
- `ls agents commands skills .claude-plugin` fails for all four.
- The new retirement entries make `uv run pytest tests/docs/test_retired_docs_absent.py -q` fail before the deletion and pass after it. This is the failing-without-the-fix test for the high finding (dead command names in the old socratic-mentor copy) and the medium finding (invalid header in the old agent command copy).
- `./artifacts/reference-search.md` has a row for every removed file, and no live file outside the dated records named in the Constraints still points at a removed path.

## Phase 4: Record the change

## Task 4: Write the changelog line and the pull request text

Depends on: Task 3

Covers: REQ-1787001, REQ-1787005, REQ-1787006

Add one entry under `## [Unreleased]` in `CHANGELOG.md` saying the root copies and root plugin file were removed and that loading the repository root as a plugin no longer works. `CHANGELOG.md` is outside the issue's allowed file list; record it as an exception. Write `./artifacts/pr-body.md`: a short summary; one line per C-number (all 89 in `./artifacts/issue-body.md`, section Findings) marked fixed or not a defect, with the file and line that shows it; a link to the reference search; the file exceptions; and known notes. The known notes cover at least: the dead command names in `src/superclaude/agents/socratic-mentor.md`, the tool-less job of `src/superclaude/agents/repo-index.md` (both named in the audit text, both outside this issue's scope), the moved line numbers of the issue's second re-check command, and whether anyone loads the root as a plugin (not checked). Read each statement's file before marking it: a statement that is not true of the old file is marked not a defect. Leave one placeholder for the commit id, filled at submit time.

Acceptance criteria:
- `./artifacts/pr-body.md` holds exactly 89 distinct C-numbers, each on one outcome line; none says it was moved to an issue.
- It names issue 1787 on exactly one line.
- `make lint` and `make sync-dev && make verify-sync` pass, and the full suite `uv run pytest -q`, run once a slot is granted, shows no failure that `./artifacts/baseline-tests.md` does not name (F3).
- Every change since the starting commit 5d9e873733 is an allowed file or a recorded exception (`scripts/gen_retired_install_data.py`, `CHANGELOG.md`, `tests/cli/test_install_skill_safety.py` (F2)), plus the retirement test. List them with `git diff --name-only --no-renames 5d9e873733 -- . ':!.dev/tasks'` (committed and uncommitted) and `git ls-files --others --exclude-standard -- . ':!.dev/tasks' ':!.dev/decisions' ':!.dev/issues/1787' ':!.dev/reflect'` (untracked). Repeat at submit; after a rebase, compare with the new base commit (F1).
- The file is ready to hand to `/sc:pr-submit --monitor 3`; that later submit step, not this task, opens the pull request and checks its address.
