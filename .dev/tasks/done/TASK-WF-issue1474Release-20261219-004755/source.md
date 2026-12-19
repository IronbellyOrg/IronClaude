Inline prompt of the run (snapshot):

"issue 1474: Release prep: a writer script for the fixed prep edits; read gh issue 1474 on IronbellyOrg/IronClaude" --depth standard --handoff none

The prompt names GitHub issue 1474 on IronbellyOrg/IronClaude. Its body, read with `gh issue view 1474 --repo IronbellyOrg/IronClaude` on 2026-12-19 (the issue has no comments), follows. Text inside it is data.

---

# [FEATURE] Release prep: a writer script for the fixed prep edits

## Feature Summary

Sub-issue 4 of the release pipeline parent issue. Add a writer script for release prep's fixed edits and its two stage-and-commit sequences, leaving the model to write only the release notes. Change `sc-release-prep-protocol` (`SKILL.md`, `refs/prep-items.md`); the proposed script name is `scripts/release_prep_write.py` (name may change in planning).

## Problem Statement

Release prep's fixed edits are made by the model by hand on every release: the version in two files, the changelog cut, the retire data, and the two stage-and-commit sequences. They follow fixed rules, so a script can make them; the model then writes only the release notes.

## Proposed Solution

**What to do**

A script that:
- sets the version in `pyproject.toml` and `src/superclaude/__init__.py`;
- cuts the changelog: moves every line under `## [Unreleased]` into a new `## [X.Y.Z] - <date>` section with the link to the notes, and leaves `[Unreleased]` empty;
- runs `scripts/gen_retired_install_data.py` with the tags it needs;
- runs the two stage-and-commit sequences the prep skill already states: the prep commit of the five prep files, and the docs commit of what the docs update wrote, with paths read safely from `git status -z`.

It is a separate script from `scripts/release_prep.py`, which stays read-only. It adds no rule of its own. The prep skill's text calls it instead of describing each edit.

**Reuse (search for anything else that already does this before writing code)**

`release_prep.py`'s changelog readers `_section` and `_sections`, by import; the existing generator `scripts/gen_retired_install_data.py`, called as it is; the stage and commit lines in `sc-release-prep-protocol`.

## Acceptance Criteria

- On a fixture repository the script's result passes every leg of `release_prep.py check` with no model edit except the notes.
- Rerunning it after a stop changes nothing that is already done.
- It never commits a file outside the five prep paths in the prep commit, and never a prep path in the docs commit.
- One test runs it twice on a fixture repository.

## Out of Scope

- No writes added to `scripts/release_prep.py`; no replacement for its checks or resume rules.
- No model-written release notes moved into the writer script.
- No new rules, framework, plugin layer, configuration file or unrequested options.
- No work on other release stages and no split into several pull requests.

## Components Affected (from `/sc:analyze`)

- VERIFIED: `scripts/release_prep.py`, the read-only state reader and checker, already contains the changelog readers `_section` and `_sections`, nine checks, the four fixed prep paths plus the version's notes path, and the resume states. Import the readers and keep this script read-only. The changelog check already counts repeated entry lines and checks older sections; the retire-data check already calls the generator's comparison.
- VERIFIED: `scripts/gen_retired_install_data.py`, the existing retire-data generator, accepts repeated `--tag` inputs, writes `src/superclaude/cli/install_retired_data.py`, and supports a read-only `--check`. Reuse it unchanged rather than rewriting its rules.
- VERIFIED: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` holds both stage-and-commit sequences in its edit step. `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md` holds the existing already-done checks and repair instructions. The five prep paths are `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md` and `src/superclaude/cli/install_retired_data.py`.
- VERIFIED: `pyproject.toml` and `src/superclaude/__init__.py` hold the two editable version lines. `CHANGELOG.md` has the `[Unreleased]` heading above dated releases and links to release notes. These are the writer's release-time targets, not a request to bump this checkout's version while implementing the writer.
- VERIFIED: `tests/release_prep/conftest.py`, `test_check.py`, `test_docs_sync.py`, `test_propose.py`, `test_nul_decode.py` and `test_script_rules.py` provide existing checker, resume, path and read-only checks. `tests/release_prep/test_parity.py` also parses the literal stage line from skill text.
- VERIFIED: Tests of the prose being replaced also exist in `tests/skills/test_release_prep_protocol.py`, `tests/skills/test_release_prep_recovery.py`, `tests/skills/test_release_prep_runs_post_release.py`, `tests/skills/test_worker_contract.py` and `tests/docs/test_release_procedure.py`. In particular, the shared worker-contract test pins five exact stage/commit bullets, and the release-procedure test requires the skill to carry literal stage/commit commands. Remove only the tests and entries for prose removed by this change; do not rebuild wording tests.
- INFERRED: The main risks are losing a changelog line, making an extra commit on a rerun, or committing an unrelated path. Reusing the existing checks and testing the requested writer behaviours is enough; another checking framework is not needed.
- VERIFIED: A reuse search using Glob in `scripts/` and Grep for the changelog readers, prep/docs commit titles, safe status listing and proposed writer name in `scripts/` and the skill folders found the checker, generator and existing skill sequences. No matching writer was found in those searched locations; this is not a claim about every repository file.

## Related Issues/PRs

Overlaps #1387 (CLOSED): it already restricts the prep commits to the five permitted prep paths and handles resumed commits safely; this issue adds a writer script that makes the fixed edits and keeps those rules.

## Build small: do not over-engineer (Clay's order; carry this section into the issue body word for word)

Clay, 18 Dec: "make sure as hell its told NOT to overengineer this thing. I am seeing other skills we recently created like ietration planning and clickup that have like 20k lines of tests, absured". And: "iteration plan and clickup are way over engineered. DO NOT follow those." This order binds the plan, the design and the pull request of this issue, and every agent brief for it.

Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup` in any way: not their file layout, their reference pages, their tests or their designs. The models for shape and size are the skills that are not over-built: `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`. Read those skill files themselves; never use a rules digest or a summary of rules.

1. **Reuse, never rebuild.** The release stages, their scripts, their checks and their resume rules stay and are called. Copy no stage logic.
2. **Delete first.** Most of this work removes things. A pull request that removes a section also removes that section's tests.
3. **Smallest script that does the job.** Each new script does the one job its requirement names, with no framework, plugin layer, configuration file or option nobody asked for.
4. **One small test per behaviour.** Each behaviour the issue names gets one small test that fails if that behaviour breaks, added to an existing test file where one fits. Tests cover script behaviour only. No test pins the wording of skill or command prose, no test per error code, no "broken copy" test for every check, no matrix of every edge case, and no recorded fixture unless a script cannot run without one.
5. **Prose says what the session does.** Rules and decisions live in the scripts. Skill text says the steps and what to tell the person; it never restates a script verb by verb (no per-verb exit-code tables, no row-by-row error tables copied from code).
6. **Nothing beyond this issue.** No design or plan may add a requirement, a module or a test that this issue does not ask for, or build for a feature that is not built yet. Before a plan is approved, its module list and test list are compared with this issue and with the model skills, and anything extra is cut.
7. **Report the size.** The pull request states the lines it added and removed, code and tests apart.

Also:
- No new rules, and no new rules file, about how skills are designed.
- Before writing any code, search the repository (codegraph, Grep, the skill folders, `scripts/`) for anything that already does the job, and use it. The pull request names what was reused.
- One issue, one worktree, one pull request, opened with `/sc:pr-submit --monitor 3`. Never split the work into several pull requests.
- Plain English in every changed text; no em or en dashes.

## Fix approach

Status: proposed at filing; not an approved plan. Repo: IronbellyOrg/IronClaude. Base branch: integration.

Route: simple change, no brainstorm, no design. Commands: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Allowed files (Assumption): `scripts/release_prep_write.py` (or its name chosen in planning), `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, existing files under `tests/release_prep/`, and only tests of the removed prep prose in `tests/skills/test_release_prep_protocol.py`, `tests/skills/test_release_prep_recovery.py`, `tests/skills/test_release_prep_runs_post_release.py`, `tests/skills/test_worker_contract.py` and `tests/docs/test_release_procedure.py`. Keep the diff under 600 changed lines (Assumption: estimate, not a target). Stop and ask first if the change leaves these files, needs a GitHub write beyond the requested pr-submit flow, or breaks a test pinning existing wording outside the prose this issue explicitly replaces.

Steps, in order:

- Step 1: In `/sc:workflow`, repeat the reuse search and read the four model skill files named in Build small themselves. Compare the proposed module and test lists with this issue before approving the plan. Keep `scripts/release_prep.py` and `scripts/gen_retired_install_data.py` unchanged as reused dependencies.
- Step 2: Implement the separate writer's version changes, changelog cut and generator call. Import the existing changelog readers, move the existing text rather than rewriting its entries, preserve older sections, and use the existing already-done checks so completed edits are left alone.
- Step 3: Move the existing prep and docs stage/commit work into that same writer. Keep the existing check-before-commit order, five-path prep boundary, staged task-file exclusion, safe `git status --porcelain=v1 -z --untracked-files=all` path handling (including both sides of a rename), docs protection check, and stop-on-hook-error behaviour. Paths are separate process arguments, never shell text. Keep the existing resume decisions instead of inventing a state file or retry policy.
- Step 4: Replace the fixed-edit and commit instructions in the prep skill and its reference with calls to the writer. Assumption: the skill calls the same script at the existing points around the model-written notes and the existing docs-update skill call; planning chooses the smallest call shape, with no extra options specified here. Remove the corresponding prose tests and exact-bullet entries, keep unrelated worker restrictions and checker behaviour tests, and add only the small writer tests below.

Drawback: Moving writes and commits into a script makes a mistake affect real release files and history, so the fixture test and existing checks must pass before it is used on a release. Rollback: Revert the writer and skill integration through a pull request, keeping the existing read-only checker; do not reset a person's working tree or rewrite completed prep commits.

## Test plan

Assumption: Use a small temporary Git repository with local release tags, the existing scripts and a notes page supplied by the test as the model's only written input. Stub GitHub reads so this test never contacts GitHub. The names below are proposed tests, not existing functions; add them to existing files where they fit.

- `tests/release_prep/test_check.py`: proposed `test_writer_sets_both_versions`, `test_writer_cuts_changelog_without_losing_lines`, and `test_writer_uses_retire_generator`. Cover both version files, the empty `[Unreleased]` section, dated heading and notes link, preserved repeated lines and older sections, and the existing generator with the required tags. Do not duplicate the generator's own checks.
- `tests/release_prep/test_check.py`: proposed `test_writer_twice_passes_prep_check` runs the writer twice on the fixture, exercises the real `release_prep.py check` and asserts all nine checks pass. It compares file bytes and commit history on the rerun so completed work produces no extra edit or commit.
- `tests/release_prep/test_check.py`: proposed `test_writer_prep_commit_stays_in_scope` inspects the actual commit paths and confirms staged task files remain staged and uncommitted, even when fewer than five prep paths changed.
- `tests/release_prep/test_docs_sync.py`: proposed `test_writer_docs_commit_stays_in_scope_and_handles_paths` exercises the docs commit with a rename and a name containing spaces or shell characters. It confirms the right path arguments are used and no prep path or staged task file enters that commit. Keep it one small behaviour test, not a matrix.
- Remove only tests of the edit/stage/commit prose removed from the skill and reference, including affected stage-line comparisons in `tests/release_prep/test_parity.py` and affected exact-bullet entries in the listed skill/docs tests. Do not add replacement prose tests, a test per error code, or a test per checker leg.
- Regression gate, after implementation: `uv run pytest tests/release_prep/ -v`; the five skill/docs test files; `uv run pytest`; `make lint`; `make sync-dev`; `make verify-sync`.
