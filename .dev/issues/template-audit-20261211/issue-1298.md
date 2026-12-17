# Template audit: #1298

- Title: [FEATURE] Every document or summary written for a human user gets a plain-language section that assumes no prior context
- Author: ironbelly
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md (rule R1: the title starts `[FEATURE]`; the Complexity issue field is empty, so the size is unknown and counts as simple)
- Template actually followed: /home/coder/.claude/ISSUE-STANDARD.md (the closing marker reads `<!-- issue-template: standard -->`)
- Score: 59/100 (grade D)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 10 | Built on the rule-10 Standard template (`## [HUMAN]`, `## [AGENT]`, `## Pick-up note`, standard marker) instead of the `/sc:issue` feature template the `[FEATURE]` title calls for. |
| D2 Required sections present | 30 | 22 | 8/11; missing: Problem Statement, User Story, Test plan. Counted as present under another name: Feature Summary (the TL;DR line), Proposed Solution (the Proposed bullet), Acceptance Criteria (Done when), Out of Scope (N1 and the Forbidden list), Components Affected (Relevant files and links), Related Issues/PRs (the bullet inside Relevant files and links), Fix approach (Steps and Proposed under What was tried). Priority is present as a bold label. Test plan is not counted: its content is only a few commands inside Done when, which already stands in for Acceptance Criteria. |
| D3 Naming and order | 10 | 0 | Seven renamed or relocated sections at 2 points each, floored at 0: TL;DR, Proposed, Done when, Goals and non-goals, Relevant files and links, the Related issues bullet, Steps under What was tried. Priority is a bold label, not a `## Priority` heading. |
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>` text, `{{...}}`, REQUIRED word or empty section. The one `N/A: not known: ...` (Effort, under Proposed) is allowed by the Standard template. |
| D5 Required content rules | 15 | 12 | a ok (`Medium: degraded behaviour with a workaround ...`), b ok (checkboxes with commands under Done when), c miss (Steps are ordered and Allowed files are named, but the only SC command is `/sc:pr-submit`; `/sc:workflow` and `/sc:implement` are missing, and there is no Test plan section), d ok (#758, #1273, #1081 named), e ok (the `[FEATURE]` title prefix is present). |
| D6 No unexplained extras | 10 | 0 | At least five blocks the feature template does not have, floored at 0: `## [HUMAN]` wrapper, `## [AGENT]` wrapper, Decisions table, Facts table, `## What was tried`, `## Pick-up note`. |

## Deviations
- The issue is on the rule-10 Standard template, not `issue-feature-simple.md`; the title prefix and the body template disagree.
- No `## Feature Summary`, `## Problem Statement`, `## User Story`, `## Proposed Solution`, `## Acceptance Criteria`, `## Out of Scope`, `## Components Affected`, `## Related Issues/PRs`, `## Priority`, `## Fix approach` or `## Test plan` headings; their content is spread over the Standard template's blocks.
- The Standard `## [HUMAN]` and `## [AGENT]` wrappers, Decisions table, Facts table, `## What was tried` and `## Pick-up note` have no counterpart in the feature template.
- The closing marker is `<!-- issue-template: standard -->`, not `<!-- sc:issue:create template=issue-feature-simple -->`.
- Fix approach lacks the "Commands, in order" line with `/sc:workflow` then `/sc:implement`; there is no separate Test plan with the regression gate.
- The Complexity issue field is empty and the issue type is null, so the size could not be read from the issue.

## Notes
- The body is a well-filled Standard issue; the mismatch is the template choice. Either drop the `[FEATURE]` prefix so the audit follows rule R2 (it would then score well against ISSUE-STANDARD.md), or rebuild the body on `issue-feature-simple.md`.
- If kept as `[FEATURE]`, add the eleven template headings, a `## Test plan` with commands, the `/sc:workflow` then `/sc:implement` line, and set the Complexity field.
