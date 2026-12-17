# Template audit: #1269

- Title: [FEATURE] /sc:release skill: merge the tested staging commit, tag it and merge back (design done, build waits for pieces 1 and 2)
- Author: clayphi
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md (rule R1: title starts `[FEATURE]`; Complexity field is Medium, so the simple template)
- Template actually followed: none recognisable
- Score: 18/100 (grade F)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 0 | The body is a design summary for the owner (H1 "Summary for the owner: the release skill"). It is not built on the feature template or any other known template. |
| D2 Required sections present | 30 | 0 | 0/11; missing: Feature Summary, Problem Statement, User Story, Proposed Solution, Acceptance Criteria, Out of Scope, Components Affected, Related Issues/PRs, Priority, Fix approach, Test plan. "What it is" and "What it does, step by step" hold some summary and solution content, but I did not count them as renamed matches because they are not clearly the same content. |
| D3 Naming and order | 10 | 0 | None of the 8 body headings is a template heading (8 non-template headings at 2 points each is already past the 10 available). |
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>`, `{{...}}`, REQUIRED or empty section. This is full only because there are no template placeholders; the missing sections are scored in D2. |
| D5 Required content rules | 15 | 3 | a miss (no Priority line at all), b miss (no Acceptance Criteria, no checkboxes or testable commands), c miss (no Fix approach with ordered steps and files, no Test plan with commands), d miss (no Related Issues/PRs section; issue numbers 1268, 1276, 1267, 1270 and PRs 1229, 1248 appear only inline, and the last line gives a build order), e ok (`[FEATURE]` prefix present) |
| D6 No unexplained extras | 10 | 0 | Extra top-level blocks: H1 "Summary for the owner", "What it needs", "What was cut, and why", "Where this design disagrees with piece 2", "Handoff to post-release", "Not checked", the Q1 to Q11 assumptions table, and the trailing link block after the horizontal rule. That is well over the 5 needed to reach 0. |

## Deviations
- The body is a free-form owner summary, not the 11-heading feature template; no template heading appears anywhere.
- There is no `## Priority` line, so the Priority rule (exactly one of Urgent, High, Medium, Low plus a reason) cannot be met.
- There is no `## Acceptance Criteria`; the nearest content is the 8-step description under "What it does, step by step", which has no checkboxes or proving commands.
- There is no `## Fix approach` or `## Test plan`; the body names pieces and pull requests (page and test, skill and registration, PR C) but not ordered steps with allowed files and SC commands.
- The end-of-template marker `<!-- sc:issue:create template=issue-feature-simple -->` is absent (not scored for `/sc:issue` templates, noted for context).
- The body says "Not checked" as a section, which is useful content but is not a template section.

## Notes
- Rebuild the body on issue-feature-simple.md: keep the existing text as source, move the 8 steps into Proposed Solution, turn the "What it needs" and build-order lines into Related Issues/PRs, and add Priority, Acceptance Criteria, Fix approach and Test plan.
- The design details (cuts, assumed answers table, piece 2 mismatches) are better kept in the linked `.dev/designs/20261210-release/design.md` than in the issue body.
