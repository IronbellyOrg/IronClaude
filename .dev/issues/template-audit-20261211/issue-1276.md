# Template audit: #1276

- Title: [FEATURE] pr-submit: add a --frozen-head option for pull requests whose head must not change
- Author: clayphi
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md (rule R1: title starts [FEATURE] and the body has `## Feature Summary`; Complexity field is Medium, so the simple template)
- Template actually followed: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md (closing marker reads `sc:issue:create template=issue-feature-simple`)
- Score: 97/100 (grade A)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 20 | Body is built on the feature-simple template: same 11 headings in the same order, closing marker names the template. |
| D2 Required sections present | 30 | 30 | 11/11; missing: none. Required: Feature Summary, Problem Statement, User Story, Proposed Solution, Acceptance Criteria, Out of Scope, Components Affected, Related Issues/PRs, Priority, Fix approach, Test plan. |
| D3 Naming and order | 10 | 10 | No renamed headings, none out of order. |
| D4 Placeholders resolved | 15 | 12 | One leftover: the template's opening instruction comment ("/sc:issue feature template (simple). Copy to <D>/issue-body.md...") is still the first line of the body. Hidden when rendered, but it is the template's instruction text. All 11 sections hold real content, with no `Not known yet` and no `<...>` or `{{...}}` text. |
| D5 Required content rules | 15 | 15 | a ok (`## Priority`: "Medium: a planned feature, the Medium trigger in the Priority rule set."), b ok (every `## Acceptance Criteria` checkbox carries a `uv run pytest` or `make` command), c ok (`## Fix approach` lists ordered commands, Steps 1 to 3, files and `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`; `## Test plan` names commands), d ok (`## Related Issues/PRs` links #1267 with state OPEN and the overlap), e ok ([FEATURE] title prefix present). |
| D6 No unexplained extras | 10 | 10 | No extra top-level sections. The table, Status, Rollback and Drawback lines sit inside the template's own sections. |

## Deviations
- First line of the body is the template's instruction comment, left in (D4 deduction).
- `## Fix approach`, "Commands, in order": the template says a medium feature runs /sc:brainstorm, then /sc:design, then /sc:workflow, then /sc:implement. The issue (Complexity Medium) starts at /sc:workflow and gives a reason: "Use the existing design rather than repeat brainstorm and design." Not scored, but a departure from the template's rule for this size.
- `## Fix approach` writes the commands as a numbered list, where the template has them inline after "Commands, in order:". Presentation only.
- `## Test plan`: "Tests to add or change" is a table of 10 test names, and "Regression gate" is a paragraph, not the template's bullets. Content is complete; the shape differs.
- `## Test plan`, third "How a reviewer verifies" item starts with "Assumption:" and is a checkbox about a later rehearsal in #1267, not a command that proves this work done. Not scored.

## Notes
- Delete the opening instruction comment, keep the closing `sc:issue:create` marker, to reach 100.
- Consider stating in `## Fix approach` that brainstorm and design were skipped on purpose, as the template expects them for Medium size (the reason is already given in one clause).
