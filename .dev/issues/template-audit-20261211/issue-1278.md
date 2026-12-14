# Template audit: #1278

- Title: [BUG] sweep run deletes git-tracked reports under .dev/sweeps when it trims its history
- Author: ironbelly
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-bug-simple.md (rule R1: title starts `[BUG]`; the Complexity field is empty, so unknown, so simple)
- Template actually followed: /home/coder/.claude/ISSUE-BACKLOG.md (lite, rule-10 template; the hidden marker `<!-- issue-template: lite -->` and the `## Pick-up note` heading show the backlog form)
- Score: 47/100 (grade D)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 10 | Built on a different known template: the rule-10 lite backlog template instead of the `/sc:issue` bug template. |
| D2 Required sections present | 30 | 4 | 2/14 (30 x 2/14 = 4.3, rounded to 4). Present by renamed content: Acceptance Criteria (as `## Done when`), Codebase Context (as `## Relevant files and links`). Missing: Bug Summary, Environment (OS, version), Current Behavior, Expected Behavior, Steps to Reproduce, Impact Assessment, Error Messages, Root Cause, Related Issues, Fix approach, Test plan, and Priority as a heading (it is only the bold lead-in `**Priority.**`, not a heading, so not counted). Current and expected behaviour and the root cause sit inside `## What was tried`, not under their own headings. The related issues (#706, #939) are one line inside `## Relevant files and links`, not a section. |
| D3 Naming and order | 10 | 4 | Renamed: `## Done when` for Acceptance Criteria (-2); `## Relevant files and links` for Codebase Context (-2). Out of order: `## Relevant files and links` comes before `## Done when`, but the template puts Acceptance Criteria first (-2). |
| D4 Placeholders resolved | 15 | 15 | None found. Every placeholder is filled; the optional decision table is filled. |
| D5 Required content rules | 15 | 12 | a ok (`**Priority.** Medium: degraded behaviour with a workaround...`), b ok (two checkboxes; the first carries a testable outcome with a `git status --porcelain` check), c miss (no Fix approach with ordered steps, files and SC commands, and no Test plan with commands), d ok (names #706, #939, #1172; all three exist: #706 closed, #939 open, #1172 closed), e ok (`[BUG]` title prefix present). |
| D6 No unexplained extras | 10 | 2 | Four blocks not in the expected template: the `**TL;DR.**` paragraph, the Decision (OPTIONAL) table, `## What was tried`, `## Pick-up note` (-8). The hidden lite marker is a comment, not a section, so not counted. |

## Deviations
- Title says `[BUG]` but the body is a lite backlog body (`**TL;DR.**`, decision table, `## What was tried`, `## Pick-up note`, marker `<!-- issue-template: lite -->`); under R1 the title decides, so this is a template mismatch.
- The closing marker `<!-- sc:issue:create template=issue-bug-simple -->` is absent; the lite marker is there instead.
- No `## Fix approach` and no `## Test plan`, which the `/sc:issue` bug template says to fill at every depth and never answer with "Not known yet".
- No `## Bug Summary`, `## Environment (OS, version)`, `## Error Messages` or `## Root Cause (from /sc:analyze)`; the cause is stated in `## What was tried` (the `_trim_history` bullet) instead.
- Priority is a bold lead-in line, not a `## Priority` heading.
- `## Done when` and `## Relevant files and links` are renamed forms of Acceptance Criteria and Codebase Context, and appear in the wrong order.
- No GitHub issue type is set and the Complexity field is empty, so Step 1 had to default to simple (outside the six scored dimensions).

## Notes
- The content is strong (VERIFIED tags, re-check commands, a root cause with line numbers). The gap is shape, not substance.
- Fix first: rebuild the body on `issue-bug-simple.md` (add Bug Summary, Environment, Current and Expected Behavior, Steps to Reproduce, Impact, Error Messages, Root Cause, Fix approach, Test plan, and a `## Priority` heading). If the lite form is intended, drop the `[BUG]` prefix so rule R2 applies; the body would then score near complete against the backlog template.
