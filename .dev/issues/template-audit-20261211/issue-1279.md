# Template audit: #1279

- Title: [BUG] Session sweep: 386 transcript sessions could not determine because the Orca worker to transcript join fails
- Author: ironbelly
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-bug-simple.md (rule R1: the title starts `[BUG]`; the Complexity issue field is empty, so the size is unknown and counts as simple)
- Template actually followed: /home/coder/.claude/ISSUE-BACKLOG.md (rule-10 lite template, backlog variant; the hidden marker `<!-- issue-template: lite -->` and the `## Pick-up note` heading show it)
- Score: 47/100 (grade D)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 10 | The body is built on a known rule-10 template (lite backlog) instead of the `/sc:issue --create` bug template that the `[BUG]` title requires. |
| D2 Required sections present | 30 | 2 | 1/14; missing: Bug Summary, Environment (OS, version), Current Behavior, Expected Behavior, Steps to Reproduce, Impact Assessment (Severity, Blast Radius), Error Messages, Codebase Context, Root Cause, Related Issues, Priority (only a bold `**Priority.**` line, not a heading), Fix approach, Test plan. Present as a renamed heading: `## Done when` for Acceptance Criteria. The Observed and Expected lines sit inside `## What was tried` and the related issues sit in one `Related:` line under `## Relevant files and links`; neither is a heading, so neither counts. |
| D3 Naming and order | 10 | 8 | `## Done when` is a renamed `## Acceptance Criteria` (minus 2). No other template heading is present, so no order deduction is possible. |
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>` text, `{{...}}`, copied REQUIRED, or empty section. The optional decision table is filled in. |
| D5 Required content rules | 15 | 12 | a ok, b ok, c miss, d ok, e ok |
| D6 No unexplained extras | 10 | 0 | Five top-level blocks the bug template does not have: the `**TL;DR.**` paragraph, the Decision table, `## What was tried`, `## Relevant files and links`, `## Pick-up note` (minus 10, floored at 0). |

## Deviations
- Wrong template family: the `[BUG]` title calls for `issue-bug-simple.md`, but the body is a lite backlog body (`## Pick-up note`, hidden marker `<!-- issue-template: lite -->`). The rubric treats that disagreement as a deviation.
- The closing marker `<!-- sc:issue:create template=issue-bug-simple -->` is absent; the lite marker is there instead.
- D5a: the Priority line is "Medium: degraded behaviour with a workaround", one valid level plus a reason. It is a bold paragraph label, not a `## Priority` heading.
- D5b: both `## Done when` items are checkboxes. Only the first carries a proving command (a `jq` check); the second names a regression test with no command, but it is still one testable statement.
- D5c: no `## Fix approach` (no ordered steps, allowed files or SC commands) and no `## Test plan` (no commands or regression gate). The Decision table row D1-a only picks a first step.
- D5d: `Related:` names #954, #766, #939 and #1172 with states for some; I did not check that each number exists. The line is a one-line aside, not a Related Issues section.
- Bug facts are all present but in the wrong places: Environment (revision `8ba750f63`, date) and Current Behavior (the counts) sit inside `## What was tried`; Root Cause (the `classify.py` note sources) is inside the same section; Error Messages (the four note texts) are bullets there as well.
- The issue has no GitHub issue type and no labels (issueType null, labels empty), and the Complexity field is empty. A `/sc:issue --create` issue should carry all three (not scored by the rubric).

## Notes
- Fix first: re-cut the body onto `issue-bug-simple.md`. Keep every heading and move the existing facts into Bug Summary, Environment, Current Behavior, Expected Behavior, Steps to Reproduce, Error Messages, Codebase Context, Root Cause and Related Issues. Rename `## Done when` to `## Acceptance Criteria`.
- Then write `## Fix approach` and `## Test plan` (ordered steps, allowed files, the `/sc:troubleshoot`, `/sc:implement` and `/sc:pr-submit --monitor 3` commands, and a failing-first regression test), turn `**Priority.**` into `## Priority`, and drop the TL;DR, decision table and pick-up note or fold them into the matching sections.
