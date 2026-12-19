issue 1470: Release prep: pick the version by rule, and label changelog headings; read gh issue 1470 on IronbellyOrg/IronClaude with all comments (the correction comments win; its description file is /home/coder/workspaces/IronFlow/.dev/specs/release-pipeline-issues/03-version-rule.md)

# Issue 1470 text (the description file, then the comment that corrects it)

Title: Release prep: pick the version by rule, and label changelog headings

Sub-issue 3 of the release pipeline parent issue. Skill changed: `sc-release-prep-protocol` (`SKILL.md`, `refs/prep-items.md`, `src/superclaude/commands/release-prep.md`); also `scripts/release_prep.py`, `src/superclaude/rules/core/changelog_maintenance.md`, `docs/developer-guide/release-procedure.md` (Step 1) and `CHANGELOG.md`.

## Problem

The version is typed by a person, and the written rule does not match practice: the changelog puts a "Breaking:" heading on most removals, yet 6.1.0 (removed `/sc:tdd` and nine skills) and 6.4.0 (removed nine agents) shipped as minor versions. Clay, 18 Dec: no typed version; "something should reach an X change if its of large enough size"; numbers must not roll over (6.9.0 is followed by 6.10.0).

## The rule (X.Y.Z)

`release_prep.py propose` with no version picks one version and prints why. It reads, at `origin/integration` against the newest release tag: (1) the shipped commands, skills and agents in `src/superclaude/` at the tag and at the tip; (2) the `###` headings under `## [Unreleased]`.

| Part | Given when |
|---|---|
| X | Something users type or set up stops working: a removed or renamed slash command (a file of `src/superclaude/commands/`), a removed skill users type (a skill folder whose name does not end in `-protocol`), a removed or renamed command-line group or flag, a removed MCP server, or a `Breaking:` heading. Or the release is large: 20 or more headings under `[Unreleased]` that do not start with `Fixed`. |
| Y | Anything added (command, skill, agent, command-line group, flag, hook); any `New:` or `Changed:` heading; any removal users do not type (an agent, a protocol skill), under `Removed:` |
| Z | Only `Fixed:` headings and no added or removed command, skill or agent |

Every `###` heading under `## [Unreleased]` starts with one of five labels: `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`. `changelog_maintenance.md` states them: its Semantic Versioning section takes the rule above, and its Mandatory Process and Step 6 sections (which still say `### Added` and `### Fixed`) take the five labels. No new rules file. Label the headings now under `[Unreleased]` in `CHANGELOG.md`. A run of `/sc:release-prep` with no version names the one picked version and its reasons (still read-only). A typed version still works and must be above the newest tag.

## Reuse (search for anything else that already does this before writing code)

The shipped-file lists come from `scripts/gen_retired_install_data.py` (`_shipped_files`, `_shipped_skills`, standard library), imported, not copied. Heading counts reuse `release_prep.py`'s `_section`. Versions compare as numbers with `release_prep.py`'s `_vt`.

## Acceptance criteria

- `propose` with no version prints one line: the version, the part raised (X, Y or Z) and the reasons (the removed or added names, and the count of non-`Fixed` headings against 20).
- `propose` and `check` name every unlabelled heading under `[Unreleased]`, and no version is picked while one exists.
- One test replays the counting on 5.0.0, 6.0.0, 6.1.0, 6.4.0, 6.4.1 and 6.5.0 (past headings have no labels: a heading counts unless it starts with `Fixed`), with the expected part and reason; where the rule differs from what shipped (6.1.0 X, 6.4.0 X, 6.4.1 Y), the test says so.
- One test shows 6.10.0 sorting above 6.9.0 in `release_prep.py`.
- The rule file and the release page give the same rule.

## Route and order

Simple change: no brainstorm, no design. Commands: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. Sub-issue 1 also edits `release_prep.py` (a new check mode): keep this change to `propose` and the label check, and rebase on `integration` before opening the pull request.

## Build small: do not over-engineer (Clay's order; binds the plan and the pull request)

Clay, 18 Dec: "make sure as hell its told NOT to overengineer this thing. I am seeing other skills we recently created like ietration planning and clickup that have like 20k lines of tests, absured". And: "iteration plan and clickup are way over engineered. DO NOT follow those."

Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup` in any way: not their file layout, their reference pages, their tests or their designs. The models for shape and size are the skills that are not over-built: `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`. Read those skill files themselves; never use a rules digest or a summary of rules.

1. Reuse, never rebuild. The release stages, their scripts, their checks and their resume rules stay and are called. Copy no stage logic.
2. Delete first. Most of this work removes things. A pull request that removes a section also removes that section's tests.
3. Smallest script that does the job. No framework, plugin layer, configuration file or option nobody asked for.
4. One small test per behaviour. Each behaviour the issue names gets one small test that fails if that behaviour breaks, added to an existing test file where one fits. Tests cover script behaviour only. No test pins the wording of skill or command prose, no test per error code, no "broken copy" test for every check, no matrix of every edge case, and no recorded fixture unless a script cannot run without one.
5. Prose says what the session does. Rules and decisions live in the scripts. Skill text says the steps and what to tell the person; it never restates a script verb by verb.
6. Nothing beyond this issue. No requirement, module or test that this issue does not ask for.
7. Report the size. The pull request states the lines it added and removed, code and tests apart.

Also: no new rules and no new rules file about how skills are designed. Search the repository for anything that already does the job and use it; the pull request names what was reused. One issue, one worktree, one pull request, opened with `/sc:pr-submit --monitor 3`. Plain English in every changed text; no em or en dashes.

# Comment: "Correction from spec review 2 (19 Dec), before any work starts"

This sub-issue now starts only after sub-issue 1 (one copy of the release prep checks) merges: both change `scripts/release_prep.py` and `tests/release_prep/test_check.py`. Build on the check mode sub-issue 1 adds; do not add a second one. Every heading this change adds to `CHANGELOG.md` uses the five labels.

# Worker brief rules that also bind this run

Heading added under `[Unreleased]` in `CHANGELOG.md` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`. Every removal the issue lists is approved; remove nothing it does not list. Plain English, no em or en dashes, in every changed text.

## Revision 1

- Replaces package: TASK-WF-issue1470Release-20261219-151707 (archived under .dev/tasks/archive/TASK-WF-issue1470Release-20261219-151707/)
- Review report: .dev/reflect/pre-issue1470Release-20261219152019/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
