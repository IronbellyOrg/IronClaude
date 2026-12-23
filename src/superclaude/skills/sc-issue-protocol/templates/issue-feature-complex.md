<!-- /sc:issue feature template (complex). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it), INFERRED (reasoned from verified facts) or UNVERIFIED (not checked; never build on it); never write that something was decided unless the user's description says so. -->

## Priority

<Exactly one of Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger of the rule it follows in the Priority rule set of the skill (refs/create.md). Never blank.>

## Feature Summary

<One to three plain sentences: what the feature adds, who needs it, and what the reader is asked to do. Write "Not known yet" when nothing is known.>

## Problem Statement

<The problem this feature solves and who has it, or "Not known yet">

## User Story

As a <role>, I want <capability>, so that <benefit>. Write "Not known yet" when nothing is known.

## Proposed Solution

<How the feature should work, or "Not known yet">

## Acceptance Criteria

- [ ] <An observable condition that proves the feature works, then the command that shows it in backticks when one exists, or "Not known yet">

## Out of Scope

<What this feature deliberately does not cover, one line each, plus any file, command or session an agent must not touch, or "Not known yet">

## Components Affected (from `/sc:analyze`)

<Files, commands, skills or modules the codebase pass found, each with a path and a tag, or "Not known yet">

## Related Issues/PRs

<Only the Overlap, Blocked by and Blocks rulings of related-issues.md, as #number links, each with its state (OPEN or CLOSED) and the work it shares or the order it sets; a Related ruling or a context-only link is never listed. Write "None" when there is no such ruling>

## Success Metrics

<How success is measured after release, each with the command or query that reads it, or "Not known yet">

## Architecture Impact

<Components, interfaces or data flows that change, or "Not known yet">

## Dependencies

<Other work, tools or decisions this feature needs first, each with its state and the date you read it, or "Not known yet">

## Documentation Needs

<User and developer documents to add or update, each with its path, or "Not known yet">

## Alternatives Considered

<Other approaches, each with one reason for and one against; say which you recommend and that the pick is a suggestion, not a decision, or "Not known yet">

## Impact Analysis (Blast Radius, Integration Impact)

- Blast Radius: <who or what the change can affect, or "Not known yet">
- Integration Impact: <commands, skills, agents, pipelines or tests that must change with it, or "Not known yet">

## Risks & Mitigation

<Each risk with its mitigation, or "Not known yet">

## Effort Estimate (hours) and Complexity

- Effort Estimate (hours): <a number of hours, or "Not known yet">
- Complexity: <simple | medium | complex, with a one-line reason, or "Not known yet">

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: <owner/repo>. Base branch: <branch>.

Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.

Commands, in order: <the SC commands or skills to run: for a medium or complex feature /sc:brainstorm, then /sc:design, then /sc:workflow, then /sc:implement; for a simple feature /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.

Steps, in order:

- Step 1: <what to do, and the files or components it touches (from /sc:analyze)>
- Step 2: <the next step, with the files or components it touches>

Drawback: <one sentence: what the change costs or leaves open>. Rollback: <how to undo it>.

## Test plan

- Tests to add or change: <test files and test names, including one that fails without the change, or the manual check when no automated test fits>
- Regression gate: <the full test suite, lint and sync checks that must pass, each as a command>
- How a reviewer verifies:
  - [ ] <the command that proves the work is done, and what a pass looks like>
  - [ ] <tests, lint and sync pass, and `git diff --cached --name-only` lists only the allowed files>

<!-- sc:issue:create template=issue-feature-complex -->
