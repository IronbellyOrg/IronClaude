<!-- /sc:issue bug template (complex). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it), INFERRED (reasoned from verified facts) or UNVERIFIED (not checked; never build on it); never write that something was decided unless the user's description says so. -->

## Bug Summary

<One or two sentences: what is broken and where. Write "Not known yet" when nothing is known.>

## Environment (OS, version)

- OS: <operating system and version, or "Not known yet">
- Version: <package or tool version of the repo this bug is in, branch or commit, and the date you read it, or "Not known yet">

## Current Behavior

<What happens now, as observed, with a tag. Write "Not known yet" when nothing is known.>

## Expected Behavior

<What should happen instead. Write "Not known yet" when nothing is known.>

## Acceptance Criteria

- [ ] <An observable condition that shows the bug is fixed, then the command that shows it in backticks when one exists, or "Not known yet">

## Steps to Reproduce

1. <First step, or "Not known yet">

Re-check: <the command that shows the bug and the output that proves it (say so if it changes anything), or "Not known yet">

## Impact Assessment (Severity, Blast Radius)

- Severity: <low | medium | high | critical, with a one-line reason, or "Not known yet">
- Blast Radius: <who or what is affected, or "Not known yet">

## Error Messages

```text
<Exact error output, or "Not known yet">
```

## Codebase Context (from `/sc:analyze`)

<Files, symbols and behaviour the codebase pass found, each with a path:line and a tag, or "Not known yet">

## Root Cause (from /sc:analyze)

<The mechanism that causes the bug, in one line with a path:line and a tag, or "Not known yet">

## Related Issues

<Only the Overlap, Blocked by and Blocks rulings of related-issues.md, as #number links, each with its state (OPEN or CLOSED) and the work it shares or the order it sets; a Related ruling or a context-only link is never listed. Write "None" when there is no such ruling>

## Frequency

<Always, intermittent (how often), or once. Write "Not known yet" when nothing is known.>

## User Impact

<What users cannot do or get wrong because of this bug, or "Not known yet">

## Business Impact

<Cost, delay or risk to the project, or "Not known yet">

## Cascading Effects

<Other components or workflows this bug breaks or degrades, or "Not known yet">

## Logs and Stack Trace

```text
<Relevant log lines or stack trace, or "Not known yet">
```

## Attempted Solutions

<What was already tried and what happened, each with a tag; for an idea ruled out, one checkable reason; or "Not known yet">

## Proposed Solution

<The suggested fix, or "Not known yet">

## Priority

<Exactly one of Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger of the rule it follows in the Priority rule set of the skill (refs/create.md). Never blank.>

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: <owner/repo>. Base branch: <branch>.

Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.

Commands, in order: /sc:troubleshoot "<symptom>" --scope <path> --fix, then /sc:implement <plan path printed by the planning step>, then /sc:pr-submit --monitor 3.

Steps, in order:

- Step 1: <what to do, and the files or components it touches (from /sc:analyze)>
- Step 2: <the next step, with the files or components it touches>

Drawback: <one sentence: what the change costs or leaves open>. Rollback: <how to undo it>.

## Test plan

- Tests to add or change: <first, a test that fails on today's code for the reason in Current Behavior, written before the fix; then any other test files and test names; a manual check only when no automated test fits>
- Regression gate: <the full test suite, lint and sync checks that must pass, each as a command>
- How a reviewer verifies:
  - [ ] <the command that proves the work is done, and what a pass looks like>
  - [ ] <tests, lint and sync pass, and `git diff --cached --name-only` lists only the allowed files>

<!-- sc:issue:create template=issue-bug-complex -->
