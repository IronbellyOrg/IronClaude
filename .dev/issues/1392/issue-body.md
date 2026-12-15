<!-- /sc:issue feature template (simple). Evidence labels: VERIFIED means read in the current checkout; INFERRED means reasoned from that evidence; assumptions are labelled explicitly. -->

## Feature Summary

Complete slice 2 of the branch identity work: use branch roles instead of typed branch names in installed instructions, make reflect read its default base from those roles, and add a small test that prevents typed names from returning. Fix the coordinator's review-rule sentence first. This work does not create staging or block its creation.

## Problem Statement

VERIFIED: reflect's default-base constant, `_DEFAULT_BASE_BRANCH`, is still `"integration"` in `src/superclaude/cli/reflect/config.py:44`. Its base-selection helper uses that branch for `git merge-base` when neither an explicit base nor a task-start commit is supplied (`config.py:81-109`). INFERRED: a repository whose development role names another branch can fail base selection, or use the wrong history if the old branch still exists.

VERIFIED: the coordinator's review rule still names two concrete branches instead of the development, staging and release roles (`src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md:5`). Installed examples and worker instructions also carry typed names. These instructions must remain correct when a project renames its branches.

## User Story

As a project maintainer, I want installed commands and worker instructions to use branch roles, so that renaming a branch does not change which work gets reviewed or which base reflect compares against.

## Proposed Solution

Deliver all four parts, keeping the existing safety rules intact:

1. Replace typed branch names in the named installed text with role words or a value read from the roles file. Cover the auggie-review and impact examples, the claim launch prompt, the worker brief, the pr-submit default-base row and the project instructions. The Branch structure line in `CLAUDE.md` may state today's values once. Do not change runtime pr-submit behavior as part of this wording work.
2. Replace reflect's fixed default with a call-time read of the development role through the existing branch-role reader. Preserve the existing fallback and explicit-base precedence. Update the test that pins the default.
3. First change the coordinator merge-gate sentence to name branch roles, including staging, rather than two concrete names. Keep the approval requirement and merge permissions unchanged.
4. Add `tests/identity/test_no_typed_names.py`, a regression test for typed names in installed text. Use only a path allowlist: no counts, baseline file, stale-row check or docs scan. Include a test proving a new typed name outside the allowlist is rejected.

## Acceptance Criteria

- [ ] The installed-text scan finds no typed branch names outside its path allowlist: `uv run pytest tests/identity/test_no_typed_names.py -v`.
- [ ] Reflect selects the configured development branch in a repository without the old branch, and preserves explicit-base and task-start precedence: `uv run pytest tests/cli/reflect/test_base_precedence.py tests/core/test_default_branch_agreement.py -v`.
- [ ] The review-rule sentence names roles rather than two branch names, with the existing approval and merge permissions preserved.
- [ ] The new scan test passes on the real tree and rejects a typed name added outside the allowlist. It uses no counts, baseline file, stale-row check or docs scan.
- [ ] Tests that pin the changed launch prompt and worker brief are updated only where the required wording changes make them fail.
- [ ] Every changed file with a copy under `plugins/superclaude/` is mirrored. `make sync-dev` and `make verify-sync` pass; generated `.claude/` copies are not staged.
- [ ] The work remains independent of the GitHub-file and safety-floor slices and does not block creating staging.

## Out of Scope

- Slice 3, the general document conversion. Documents are converted by whoever next edits each file; the explicitly named `CLAUDE.md` changes remain in this issue.
- Slice 4, creating and proving staging, tracked by issue 1268, the branch identity work.
- Changes to `issue_watch/defaults.py` or the prompt fixture `evals.json`.
- Changes to GitHub files, branch roles themselves, safety floors, merge permissions or review requirements.
- Repeating the review text, implementing the coordinator merge commands, or changing unrelated pr-submit behavior.
- GitHub writes and changes to other sessions. The runbook's "Rename a branch role" section is tracking context, not permission for a document sweep.

## Components Affected (from `/sc:analyze`)

- VERIFIED: `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md:5`, the review-rule sentence to change first.
- VERIFIED: `src/superclaude/commands/auggie-review.md:37` and `src/superclaude/commands/impact.md:23`, installed examples naming a concrete comparison branch.
- VERIFIED: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:20` and `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:30`, worker safety instructions naming concrete branches. Preserve the prohibitions while expressing them through roles.
- VERIFIED: `src/superclaude/commands/pr-submit.md:53`, the default-base row. It already describes the live repository default without a typed branch name; preserve that behavior.
- VERIFIED: `CLAUDE.md:67`, the fallback pull-request example; `CLAUDE.md:128-135`, branch structure and workflow wording in the same allowed file.
- VERIFIED: `src/superclaude/cli/reflect/config.py:44,259,312`, the fixed default and where it reaches base selection. `src/superclaude/cli/branch_roles.py:32-58` is the existing reader to reuse, not a requested edit.
- VERIFIED: `tests/core/test_default_branch_agreement.py:17-29`, the literal-name agreement test; `tests/cli/reflect/test_base_precedence.py:51-71`, existing precedence coverage; `tests/skills/test_launch_prompt_handoff.py`, launch-prompt wording tests; `tests/issue_pipeline/test_brief.py`, worker-brief tests. Add `tests/identity/test_no_typed_names.py`.

Static pass only: tests, lint and sync were not run. Codegraph: index_state=fresh, checked_at=2026-12-15T09:21:40Z; degraded: graph:unlisted. Access was CLI only, so the pass used Glob, Grep and Read. Augment search tools were unavailable. Same-name plugin searches found no copies of the named texts; differently named copies remain unchecked. The design named in the description is not present in this checkout and was not read from the other branch.

## Related Issues/PRs

- #716 (OPEN), coordinator merge-gate readiness work. Same gate, but shared readiness checks do not replace typed branch names.
- #992 (OPEN), review-panel unification. Same reflect configuration area, not the role-based default change.
- #1388 (OPEN), follow-up from the branch identity review. It leaves reflect's default and coordinator wording to this separate branch-name replacement work.
- #769 (CLOSED), trimming project startup instructions. Shares `CLAUDE.md`, but preserves rules rather than converting branch names.
- #1385 (OPEN), stale release guidance. It excludes `CLAUDE.md` from its repair; this issue changes branch naming, not release recovery or publication.
- #1386 (OPEN), post-release branch-selection checks. It preserves the live default-branch source while repairing tag and baseline checks, not role defaults or installed wording.

These are context links only. The validated rulings identify no duplicate, overlap or dependency.

## Priority

Medium: planned feature, the Medium trigger; reflect's explicit-base and task-start inputs provide a workaround for the fixed default.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: the development role, currently `integration` in `.github/branch-roles.conf:6`; read it again at claim time rather than carrying this value into installed text.

Allowed files, for implementation:

- `CLAUDE.md`
- `src/superclaude/commands/auggie-review.md`
- `src/superclaude/commands/impact.md`
- `src/superclaude/commands/pr-submit.md` (default-base row only)
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`
- `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`
- `src/superclaude/cli/reflect/config.py`
- `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md` (review-rule sentence only)
- `tests/core/test_default_branch_agreement.py`
- `tests/cli/reflect/test_base_precedence.py`
- `tests/skills/test_launch_prompt_handoff.py`
- `tests/issue_pipeline/test_brief.py`
- New `tests/identity/test_no_typed_names.py`
- Existing `plugins/superclaude/` copies of those exact source texts, if found; no new plugin surface is requested.

Assumption: keep the implementation diff under 300 changed lines, excluding generated development copies and workflow-owned plan files. Workflow commands may create their required `.dev/tasks/` package, which follows the repository's staging rule. `make sync-dev` may refresh generated `.claude/` copies; never stage them. Stop and ask first if the change needs other source files, a GitHub write, a broader scan exception, or changes to wording tests beyond the replacements explicitly requested here.

Commands, in order: `/sc:brainstorm`, then `/sc:design`, then `/sc:workflow`, then `/sc:implement`, using the preceding step's actual output path. These produce and execute the checked plan for this Medium feature; this issue body does not approve implementation or publication.

Steps, in order:

1. Fix the review-rule sentence in the coordinator merge-gate reference first, using all relevant roles and preserving the approval rule and existing merge permissions.
2. Convert the named examples, launch prompt, worker brief and project instructions. Check the already role-neutral pr-submit default-base row without changing its live-default behavior. Adjust only tests that pin the requested wording.
3. In reflect configuration, reuse the branch-role reader at call time, using the tasklist's repository root rather than assuming the tasklist sits at the root. Keep explicit base and task-start inputs ahead of default lookup. Update the default-agreement and precedence tests without modifying GitHub files or safety-floor hooks.
4. Add the small installed-text scan and its rejection test. Set its scan roots and path allowlist during design, keeping the explicitly excluded defaults and fixture unchanged. Mirror existing plugin copies, refresh development copies, then run the checks below. If unconverted text outside the allowed files prevents the scan passing, stop rather than adding a temporary baseline or broad exception.

Assumption: preserving the "existing fallback" includes preserving explicit-base and task-start precedence and the current unresolved-base error. The role reader itself raises errors for missing or invalid files, so design must establish and test the intended absent-file compatibility behavior before implementation; do not invent another fixed default or weaken validation.

Drawback: a path allowlist needs deliberate maintenance and does not convert the documents left out of this slice.

Rollback: revert only this issue's source, test and matching plugin changes, then regenerate development copies; do not rename branches or change remote settings.

## Test plan

- Tests to add or change:
  - [ ] `uv run pytest tests/cli/reflect/test_base_precedence.py -v`: add a case whose roles file names a different development branch and whose repository has no old branch. Assert the branch passed to merge-base, not just its returned commit. This case must fail before the fix. Preserve the explicit-base and task-start cases, including cases without a roles file, and test the compatibility behavior settled during design.
  - [ ] `uv run pytest tests/core/test_default_branch_agreement.py -v`: replace the literal-text agreement assertion with role-based behavior checks without requiring GitHub-file or hook edits.
  - [ ] `uv run pytest tests/identity/test_no_typed_names.py -v`: scan the installed-text tree, accept allowed paths and role wording, and reject a typed branch reference injected into a temporary scanned file outside the allowlist. Assumption: temporary files are sufficient to prove rejection without dirtying the checkout. Also check that excluded documents are not scanned. No count, baseline or stale-row checks.
  - [ ] `uv run pytest tests/skills/test_launch_prompt_handoff.py tests/issue_pipeline/test_brief.py -v`: update the affected expected sentences while preserving push, commit, merge and force-push restrictions.
- Regression gate:
  - [ ] `uv run pytest tests/identity/ tests/cli/reflect/ tests/core/test_default_branch_agreement.py tests/skills/test_launch_prompt_handoff.py tests/issue_pipeline/test_brief.py -v` passes.
  - [ ] `make test` passes the full suite.
  - [ ] `make lint` passes.
  - [ ] `make sync-dev` succeeds, then `make verify-sync` passes.
- How a reviewer verifies:
  - [ ] `uv run pytest tests/identity/test_no_typed_names.py tests/cli/reflect/test_base_precedence.py -v` proves the real tree passes, an injected typed reference fails the scan, and a renamed development branch is selected without the old branch.
  - [ ] `git diff --check` passes; `git diff --cached` shows role wording without weaker safety rules, the four requested parts, and matching changes in any existing plugin copies.
  - [ ] `git diff --cached --name-only` lists only the implementation allowlist and required workflow-owned `.dev/tasks/` files, with no generated `.claude/` files, excluded fixture/defaults, general docs or unrelated session changes.

<!-- sc:issue:create template=issue-feature-simple -->
