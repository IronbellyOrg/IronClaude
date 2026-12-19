# Draft notes

Leave a list empty (write "None") when there is nothing to report. Items under New material cause no question; supported items under Contradictions cause exactly one question to the user.

## New material

- Verified the four create templates' criteria and last three headings (`src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:19`, `:35`; `issue-feature-complex.md:19`, `:69`; `issue-bug-simple.md:20`, `:53`; `issue-bug-complex.md:20`, `:83`).
- Verified the four rule-10 templates' differing headings, priority formatting, and markers (`src/superclaude/core/ISSUE-HANDOFF.md:5`, `:15`, `:18`, `:21`, `:27`; `ISSUE-BACKLOG.md:5`, `:15`, `:18`, `:21`, `:27`; `ISSUE-STANDARD.md:7`, `:38`, `:45`, `:51`, `:77`; `ISSUE-FULL.md:104`, `:126`, `:163`, `:222`, `:313`).
- Verified criteria extraction recognizes both headings and excludes fenced code, comments and details (`src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:81`, `:109`, `:165`); existing tests include both forms (`tests/skills/test_issue_criteria.py:1`).
- Inference: template divergence can produce differing layouts and requires readers to interpret multiple forms; manual comparison is a workaround.
- Added a pending scored 15-issue template-adherence audit at the orchestrator's instruction; no audit results were supplied.
- Added checkable criteria, reproduction steps, severity, blast radius, proposed workflow, focused tests, regression gates, drawback and rollback based on the quick codebase pass.
- Assumption: the base branch is integration, consistent with the repository workflow (`CLAUDE.md`, Git Workflow).
- Assumption: a 300-line change limit and the listed source and test files are a reasonable initial scope; stop if broader changes are needed.
- Assumption: the intended remedy aligns shared template content while preserving route-specific information and existing criteria-heading compatibility.
- Analysis used Glob, Grep and Read; codegraph status was fresh but MCP lookup tools and Auggie were unavailable (checked 2026-12-11T16:26:16Z).

## Contradictions

- None
