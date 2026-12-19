Inline prompt given to /sc:workflow:

issue 1473: [FEATURE] Release prep checks: keep one copy, in scripts/release_prep.py; read gh issue 1473 on IronbellyOrg/IronClaude (body in /tmp/issue1473.json, no comments)

Issue text (read with `gh issue view 1473 --repo IronbellyOrg/IronClaude --json title,body,comments`; the issue has no comments; the page and the full spec, `WORKER-BRIEF.md`, add: the pull request body states lines added and removed, code and tests apart, and what was reused):

# [FEATURE] Release prep checks: keep one copy, in scripts/release_prep.py

## Feature Summary

Keep the release prep checks in one place, `scripts/release_prep.py` (the checkout's release preparation checker). Add a mode for checking a given commit, then make the promotion and release scripts call it instead of keeping their own checks. This is sub-issue 1 of the release pipeline parent issue.

## Problem Statement

The checks have three implementations: Python's nine checks, called legs, in `scripts/release_prep.py`; the version preparation check (`check_version_files`) in `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh` (the promotion script); and the preparation gate (`prep_gate`) and its helpers in `src/superclaude/skills/sc-release-protocol/scripts/release.sh` (the release script).

VERIFIED: the Python check has nine legs, and its merged pull request mode reads the merge commit (`scripts/release_prep.py`, `LEGS` and `cmd_check`). The release script documents a real difference: its word-character check uses ASCII letters and digits, while Python also recognizes Unicode letters (`release.sh`, comment above `notes_token_line`). Release testing checks the same commit in its initial prep step and again through promotion (`src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, Wave 1; `promote.sh`, `do_check`). INFERRED: these copies can disagree and repeat work.

## User Story

INFERRED: As a release maintainer, I want promotion and release to use the same prep checker, so that I get one answer for the commit being released.

## Proposed Solution

- Add one mode to `scripts/release_prep.py` that checks a given commit. `check X.Y.Z --at <commit>` is an example, not a settled interface; settle the name when planning.
- Read that commit's files with `git show`. Reuse the file-reader swap (`ctx["get"]`) used by the existing merged pull request mode (`--pr`), rather than reading the working tree.
- Run the checks that apply to one commit: version files agree, `[Unreleased]` is empty, the release section is well formed, the tag is absent (skip that check once the tag exists), retire data is current, and the release notes contain no template placeholder. Skip the checks for keeping base entries (`entries_kept`) and changed-file scope (`scope`), because they need a base.
- Make the promotion script's version check and the release script's prep checks before merging and tagging call the new mode and act on its final result line.
- Remove the promotion script's copied version checker (`check_version_files`). Remove the release script's copied prep gate (`prep_gate`), notes placeholder finder (`notes_token_line`), unreleased-entry counter (`unreleased_held`), retire-data tag readers and checker (`source_tag_names`, `source_tags_problem`), and newest remote tag reader (`newest_remote_tag`). Remove tests that only pin those shell copies.

Accepted changes in behaviour:

- The release gate deliberately did not run the retire-data generator, as its "design cut 14" comment explains. It will now run the Python checker, which runs the generator with `--check` and writes no files.
- Fetching stays inside the Python checker, which fetches with `--tags`, rather than the promotion script's current `--no-tags` fetch.
- The installed scripts depend on the checkout's `scripts/release_prep.py`, just as release testing's initial prep step already does.

Reuse to inspect before implementation: the Python checker's `--pr` mode and file-reader swap, its changelog readers (`_section`, `_sections`), its proposal facts reader and printer (`_facts`), and the existing tests in `tests/release_prep/test_check.py`. VERIFIED: `_facts` currently reads the working tree and prints proposal facts, rather than using the commit reader; leave version proposal work to sub-issue 3 (`scripts/release_prep.py`, `_facts` and `cmd_propose`).

## Acceptance Criteria

- No version, changelog, retire-data or notes check is coded in `promote.sh` or `release.sh`.
- The refusal words the scripts print today, `version_not_ready` (promotion cannot proceed) and the `PREP` stop (release preparation failed), still appear, now driven by the Python checker's result.
- `scripts/release_prep.py` stays read-only, and its existing rule test still passes: `uv run pytest tests/release_prep/test_script_rules.py -q`.
- One test of the new mode shows each applicable leg passing and failing on a fixture, meaning prepared test data: `uv run pytest tests/release_prep/test_check.py -q`.

## Out of Scope

Changes to version selection in `propose`, which belong to sub-issue 3.

Changes outside the prep check mode, its two callers, and the tests and test setup needed for those changes.

This issue waits for nothing. Sub-issue 3 also edits `scripts/release_prep.py`; keep this change to the check mode and rebase on `integration` before opening the pull request.

## Components Affected (from `/sc:analyze`)

- VERIFIED: `scripts/release_prep.py` already contains the checks, the commit reader, and the final result-line writer. Its retire-data check invokes `scripts/gen_retired_install_data.py` (the existing data generator) with `--check` and, for a commit, `--ref`. The generator returns before its file-writing branch in check mode. Reuse these paths, not a new checker.
- VERIFIED: `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh` calls its copied version checker from its shared promotion checks (`do_check`). `src/superclaude/skills/sc-release-protocol/scripts/release.sh` calls its copied prep gate from the before, merge and tag steps. These are the caller sites to change.
- VERIFIED: `tests/release_prep/test_check.py` has prepared data and per-leg failures, plus a test that extracts the promotion script's copied parser. `tests/release_prep/test_promote_line4.py` tests the shell version checker directly. `tests/release_prep/test_script_rules.py` contains the read-only rule tests. `tests/release_prep/conftest.py` provides the fake checkout and command runner.
- VERIFIED: `tests/skills/test_release_protocol.py` has shell/Python comparison tests for the copied release helpers. `tests/skills/test_release_testing_promote.py` has copied-check comparison and refusal-text tests. `tests/skills/test_release_testing_protocol.py` counts the old script's refusal call sites. Remove tests whose only purpose disappears with those copies; keep behaviour checks for the callers.
- INFERRED: the existing caller test setup needs adjustment for the shared checker. The promotion data helper currently supplies only three version files (`tests/skills/release_testing_fakes.py`, `version_files`); the release test's initial tree lacks the package version file and has an undated release heading (`tests/skills/test_release_protocol.py`, `_make_repositories`). They do not yet supply the complete prep input the Python checker expects.

## Priority

Medium.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration, as required by `CLAUDE.md`.

Allowed files: `scripts/release_prep.py`; `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh`; `src/superclaude/skills/sc-release-protocol/scripts/release.sh`; `tests/release_prep/test_check.py`; `tests/release_prep/test_script_rules.py`; `tests/release_prep/test_promote_line4.py`; `tests/release_prep/conftest.py`; `tests/skills/test_release_protocol.py`; `tests/skills/test_release_testing_promote.py`; `tests/skills/test_release_testing_protocol.py`; `tests/skills/release_testing_fakes.py`. Assumption: these existing files are sufficient, with fewer than 1,000 changed lines including removals, an estimate to check during planning. Stop and ask first if a change would leave the allowed files, needs a GitHub write outside the requested pull request submission, or breaks a test that pins existing wording beyond the copy-only tests explicitly being removed.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. Follow the user's simple-change route, with no brainstorm or design step.

Steps, in order:

- Step 1: In the workflow plan, settle the commit-mode name and identify reuse in the existing checker and callers. Begin the code change by removing the named shell checkers and the tests that only pin those copies in the existing test files.
- Step 2: Extend the check mode in `scripts/release_prep.py` using the existing commit reader and applicable legs. Exclude the two base-dependent legs and support the requested tag-absence skip. Keep version selection in `propose` outside this change.
- Step 3: Replace the removed check sites in both shell scripts with calls to the shared mode. Read its final result line and keep the existing promotion refusal word and release prep stop. Keep the fetch in the Python checker. Adjust only the existing test setup needed to run these callers against the shared checker.
- Step 4: Add the compact new-mode test in `tests/release_prep/test_check.py` and update the existing caller behaviour checks. Run the checks below, then rebase on `integration` before submitting the pull request, allowing for sub-issue 3's separate edit to the same Python file.

Drawback: both installed callers now depend on the checkout's Python helper, and the release gate can reject retire data that its old name-only shell check accepted. Rollback: revert the checker, caller and test changes together to restore the previous behaviour.

## Test plan

- Tests to add or change: in `tests/release_prep/test_check.py`, add one compact fixture-based test of the new mode using the existing prepared data and failure cases. Show each applicable leg passing and failing, that the given commit is read rather than the working tree, that the two base-dependent legs are not run, and the requested tag-absence skip. This test fails before implementation because the new mode does not exist.
- Caller checks: use one small behaviour test per caller in `tests/skills/test_release_testing_promote.py` and `tests/skills/test_release_protocol.py` to show the shared result allows progress or produces the existing refusal word. Adapt existing cases rather than adding an error-code matrix. Remove the copy-only parser and comparison tests in the affected files. Extend the existing read-only check scenario in `tests/release_prep/test_script_rules.py` to include the new mode.
- Assumption: the existing fake-checkout and shell test helpers can support these checks with local fixture changes; no new test module or recorded fixture is needed.
- Regression gate: `uv run pytest` for the full suite; `make lint` for code checks; `make sync-dev` followed by `make verify-sync` for the generated development copies.
- How a reviewer verifies: `uv run pytest tests/release_prep/ tests/skills/test_release_protocol.py tests/skills/test_release_testing_*.py -q` passes; `git diff` of the three named files shows the shell copies removed and their check sites using the Python result line; `uv run pytest`, `make lint` and `make verify-sync` pass after `make sync-dev`, and no generated `.claude/` copy is staged.

## Build small: do not over-engineer (Clay's order; binds the plan, the design and the pull request)

Clay, 18 Dec: "make sure as hell its told NOT to overengineer this thing. I am seeing other skills we recently created like ietration planning and clickup that have like 20k lines of tests, absured". And: "iteration plan and clickup are way over engineered. DO NOT follow those."

Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup` in any way. The models for shape and size are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.

1. Reuse, never rebuild. The release stages, their scripts, their checks and their resume rules stay and are called. Copy no stage logic.
2. Delete first. A pull request that removes a section also removes that section's tests.
3. Smallest script that does the job. No framework, plugin layer, configuration file or option nobody asked for.
4. One small test per behaviour, added to an existing test file where one fits. Tests cover script behaviour only. No test pins the wording of skill or command prose, no test per error code, no "broken copy" test for every check, no matrix of every edge case, and no recorded fixture unless a script cannot run without one.
5. Prose says what the session does. Rules and decisions live in the scripts.
6. Nothing beyond this issue. No design or plan may add a requirement, a module or a test that this issue does not ask for.
7. Report the size: the pull request states the lines added and removed, code and tests apart, and names what was reused.

Also: no new rules, and no new rules file, about how skills are designed. Plain English in every changed text; no em or en dashes. Every heading added to `CHANGELOG.md` under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.
