<!-- /sc:issue bug template (simple). Facts from the codebase pass are tagged VERIFIED or INFERRED. -->

## Bug Summary

Issue creation has inconsistent layouts, including `Acceptance Criteria` versus `Done when`. VERIFIED: the two template families define different layouts (see Codebase Context).

## Environment (OS, version)

- OS: Not known yet
- Version: Coordinator checkout, 2026-12-11; package version not known yet.

## Current Behavior

VERIFIED: The four `/sc:issue --create` templates use `Acceptance Criteria` and finish with `Priority`, `Fix approach`, and `Test plan` (`src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:19`, `:35`, `:39`, `:56`; `issue-feature-complex.md:19`, `:69`, `:73`, `:90`; `issue-bug-simple.md:20`, `:53`, `:57`, `:74`; `issue-bug-complex.md:20`, `:83`, `:87`, `:104`). The rule-10 templates instead use `Done when`, a bold Priority line, `What was tried`, `Relevant files and links`, and an issue-template marker, without Fix approach or Test plan headings (`src/superclaude/core/ISSUE-HANDOFF.md:5`, `:15`, `:18`, `:21`, `:27`; `ISSUE-BACKLOG.md:5`, `:15`, `:18`, `:21`, `:27`; `ISSUE-STANDARD.md:7`, `:38`, `:45`, `:51`, `:77`; `ISSUE-FULL.md:104`, `:126`, `:163`, `:222`, `:313`).

INFERRED: Issues filed through these two routes can have different layouts in the same repository. This is a template comparison, not a claim that every filed issue adheres to its template.

A scored template-adherence audit of the last 15 issues will be appended to this issue body as the **Template adherence audit** section; its results are not yet available.

## Expected Behavior

Feature and bug issue creation should use a consistent layout and consistently identify completion criteria across the filing routes.

## Acceptance Criteria

- [ ] The four create templates and four rule-10 templates use a documented, consistent layout for shared issue information, including completion criteria, while preserving any explicitly required route-specific content.
- [ ] Automated tests compare the relevant template layouts and fail on the current inconsistent layout before the fix.
- [ ] Criteria extraction continues to handle existing `Acceptance Criteria` and `Done when` issue bodies, with regression tests for both (`uv run pytest tests/skills/test_issue_criteria.py`).
- [ ] The Template adherence audit is appended to the issue body and reports a reproducible scoring method and results for the last 15 issues.

## Steps to Reproduce

1. Compare the four files under `src/superclaude/skills/sc-issue-protocol/templates/` listed in Current Behavior with the four `src/superclaude/core/ISSUE-*.md` files listed there.
2. Compare their criteria, priority, and plan headings.

Re-check: `rg -n '^## (Acceptance Criteria|Done when|Priority|Fix approach|Test plan)' src/superclaude/skills/sc-issue-protocol/templates/issue-*.md src/superclaude/core/ISSUE-{HANDOFF,BACKLOG,STANDARD,FULL}.md` shows different heading sets; read-only.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium, INFERRED: inconsistent layouts require readers to account for multiple forms; manual comparison is a workaround.
- Blast Radius: INFERRED: issue authors and readers using either template family, and downstream criteria readers (`src/superclaude/core/CLAUDE.md:40`; `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:81`).

## Error Messages

```text
Not known yet
```

## Codebase Context (from `/sc:analyze`)

- VERIFIED: Both simple and complex, feature and bug create templates have the criteria and final headings listed above (`src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:19`, `:35`; `issue-feature-complex.md:19`, `:69`; `issue-bug-simple.md:20`, `:53`; `issue-bug-complex.md:20`, `:83`).
- VERIFIED: The four rule-10 templates contain the headings and markers listed above (`src/superclaude/core/ISSUE-HANDOFF.md:15`, `:21`, `:27`; `ISSUE-BACKLOG.md:15`, `:21`, `:27`; `ISSUE-STANDARD.md:38`, `:51`, `:77`; `ISSUE-FULL.md:126`, `:222`, `:313`).
- VERIFIED: `issue_criteria.py` already recognizes headings starting with `acceptance` and exact `done when`, among other headings; it ignores fenced code, comments and details blocks (`src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:81`, `:109`, `:158`, `:165`). Do not assume either form currently fails extraction.
- VERIFIED: Existing criteria tests include fixtures for both forms (`tests/skills/test_issue_criteria.py:1`).
- Codegraph: index_state=fresh, checked_at=2026-12-11T16:26:16Z; access=cli; degraded: graph:unlisted. MCP graph and Auggie lookup tools were unavailable, so the pass used Glob, Grep and Read.

## Root Cause (from /sc:analyze)

INFERRED: Independently maintained template families prescribe different headings and plan structures (`src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:20`; `src/superclaude/core/ISSUE-HANDOFF.md:21`). The history behind that divergence is not known yet.

## Related Issues

Not known yet

## Priority

Medium: degraded behaviour with a workaround, because readers can manually interpret the differing issue layouts.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration (assumption based on repository workflow).

Allowed files: `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md`, `issue-feature-complex.md`, `issue-bug-simple.md`, `issue-bug-complex.md` in that directory; `src/superclaude/core/ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `ISSUE-STANDARD.md`, `ISSUE-FULL.md`; `tests/skills/test_issue_criteria.py` and a new `tests/skills/test_issue_template_consistency.py`. Assumption: keep the diff under 300 changed lines. Stop and ask first if the change leaves these files, requires a GitHub write, or breaks a test pinning existing wording.

Commands, in order: `/sc:troubleshoot "Inconsistent issue template layouts" --scope src/superclaude --fix`, then `/sc:implement` with the plan path printed by planning, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Add a failing comparison test for the eight template source files and regression coverage for existing criteria forms in `tests/skills/test_issue_criteria.py` and `tests/skills/test_issue_template_consistency.py`.
- Step 2: Align shared layout and instructions across the eight source templates, retaining needed route-specific information and compatibility with existing issues. Review the separately appended audit when available.

Drawback: aligning layouts may require updates to users' established issue-writing habits. Rollback: revert the template and test changes together.

## Test plan

- [ ] Add a comparison test in `tests/skills/test_issue_template_consistency.py` that fails on the present inconsistent shared layout and passes after alignment: `uv run pytest tests/skills/test_issue_template_consistency.py`.
- [ ] Preserve or add checks for both old criteria headings: `uv run pytest tests/skills/test_issue_criteria.py`.
- [ ] Run regression gates: `make test`, `make lint`, and `make verify-sync` (regenerate mirrors with `make sync-dev` first if needed).
- [ ] Reviewer verifies the focused tests pass with `uv run pytest tests/skills/test_issue_template_consistency.py tests/skills/test_issue_criteria.py` and checks allowed tracked files with `git diff --name-only` and `git diff --cached --name-only`.

<!-- sc:issue:create template=issue-bug-simple -->
