# Template audit: #1277

- Title: [BUG] Observer loses the oldest coordinator questions when more than 100 arrive between two reads
- Author: ironbelly
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-bug-simple.md (rule R1: the title starts with [BUG]; the Complexity issue field is empty, so it is treated as unknown and the simple size applies)
- Template actually followed: /home/coder/.claude/ISSUE-BACKLOG.md (the lite rule-10 template: TL;DR, Priority and decision table, What was tried, Relevant files and links, Done when, Pick-up note, and the hidden marker `<!-- issue-template: lite -->`)
- Score: 47/100 (grade D)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 10 | The body is built on a different known template: the lite backlog template (rule 10), not the `/sc:issue` bug template that the `[BUG]` prefix requires. |
| D2 Required sections present | 30 | 4 | 2/14 (rounded from 4.29); present only as renamed: Acceptance Criteria (as `## Done when`) and Codebase Context (as `## Relevant files and links`). Missing: Bug Summary, Environment (OS, version), Current Behavior, Expected Behavior, Steps to Reproduce, Impact Assessment (Severity, Blast Radius), Error Messages, Root Cause (from /sc:analyze), Related Issues, Priority, Fix approach, Test plan. Priority exists only as a bold line (`**Priority.**`), not a heading, so it is not counted. The Related Issues content is a bullet inside Relevant files and links, not a heading. `## What was tried` holds observed results but does not cleanly map to one required heading, so it is not counted. |
| D3 Naming and order | 10 | 4 | Renamed: `## Done when` (template: Acceptance Criteria), `## Relevant files and links` (template: Codebase Context), 2 x 2 = 4 off. Out of order: Relevant files and links comes before Done when, but the template puts Codebase Context after Acceptance Criteria, 2 off. |
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>` text, `{{...}}`, copied REQUIRED word or empty section in the body. |
| D5 Required content rules | 15 | 12 | a ok (`**Priority.** Medium:` plus a one-line reason), b ok (`## Done when` has three checkboxes, each with an `Check:` command or procedure), c miss (no Fix approach and no Test plan, so no ordered steps, files or SC commands, and no test commands), d ok (names #1172, #726, #727, #781 and real paths under Relevant files and links), e ok (`[BUG]` title prefix present). |
| D6 No unexplained extras | 10 | 2 | Four blocks that the bug template does not have: the `**TL;DR.**` paragraph, the Decision table (D1), `## What was tried`, and `## Pick-up note`. 4 x 2 = 8 off. |

## Deviations
- The body is the lite backlog template (headings What was tried, Relevant files and links, Done when, Pick-up note) under a `[BUG]` title; R1 says the title wins, so this is a deviation.
- The closing marker is `<!-- issue-template: lite -->`; the expected `<!-- sc:issue:create template=issue-bug-simple -->` line is absent.
- No `## Bug Summary`, `## Environment (OS, version)`, `## Current Behavior`, `## Expected Behavior`, `## Steps to Reproduce`, `## Impact Assessment (Severity, Blast Radius)` or `## Error Messages` heading. Their content is partly in the TL;DR and What was tried (burst counts, read limits, the 30 lost questions), but not in the template's places.
- No `## Codebase Context`, `## Root Cause`, `## Related Issues`, `## Priority`, `## Fix approach` or `## Test plan` heading. Priority and related issues are given as a bold line and a bullet; fix steps and a test plan are absent (a design question is left to the reader).
- The Decision table (D1-a, D1-b, D1-c) has no place in the bug template.
- The issue type is null and the Complexity field is empty, so the size could not be read from the issue.

## Notes
- Re-file or rewrite the body on the bug-simple template: add the missing headings in the template's order, moving the burst results into Current Behavior and Steps to Reproduce, and the file:line facts into Codebase Context and Root Cause.
- Make `## Priority` a real heading, add a Fix approach (ordered steps, allowed files, SC commands) and a Test plan with commands, and set the Complexity field. If the issue is meant to stay a backlog item, drop the `[BUG]` prefix instead, which makes the lite template the right one.
