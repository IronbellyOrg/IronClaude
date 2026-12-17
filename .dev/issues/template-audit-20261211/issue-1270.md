# Template audit: #1270

- Title: [FEATURE] Update /sc:post-release for the three-branch release model
- Author: clayphi
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md (rule R1: title starts `[FEATURE]`; Complexity field is Medium, so the simple template)
- Template actually followed: none recognisable
- Score: 29/100 (grade F)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 0 | The body is a numbered plain-English design note (H1 `# Post-release update: the plan in plain English`, sections `## 1.` to `## 8.`). It has no `/sc:issue` heading and no hidden marker, so no known template. |
| D2 Required sections present | 30 | 3 | 1/11 present; only `## 1. What it is` is accepted as a renamed Feature Summary. Missing: Problem Statement, User Story, Proposed Solution, Acceptance Criteria, Out of Scope, Components Affected, Related Issues/PRs, Priority, Fix approach, Test plan. `## 4. What I cut` and `## 6. Where this design disagrees...` hold loosely similar content but do not match a template section, so they are not counted (when unsure, deduct). |
| D3 Naming and order | 10 | 8 | One renamed heading: `## 1. What it is` for Feature Summary (-2). No heading is out of order. Every other heading is simply not a template heading. |
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>` text, `{{...}}`, copied REQUIRED or empty section found. |
| D5 Required content rules | 15 | 3 | a miss (no Priority line anywhere), b miss (no acceptance items or checkboxes), c miss (no Fix approach steps or Test plan commands; `## 7. What it needs` names /sc:workflow, /sc:implement and /sc:pr-submit only in prose, with no files or ordered steps), d miss (issue numbers 1268, 1276, 1267, 1269 appear only in the last line, and PR 1258 in section 2, with no state or overlap), e ok (`[FEATURE]` prefix present). |
| D6 No unexplained extras | 10 | 0 | Extra top-level blocks: `## 2. What changes for someone running /sc:post-release, step by step`, `## 3. What is deleted and what stays`, `## 5. The answers I assumed`, `## 7. What it needs`, `## 8. What I could not check`, and the closing links block (design and brainstorm URLs). Six extras, -12, floored at 0. The opening glossary paragraph is also not in the template. |

## Deviations
- No template heading is used except a renamed summary (`## 1. What it is`); the body is a design summary, not the feature template.
- No `## Priority` section, so Urgent, High, Medium or Low is never stated.
- No `## Acceptance Criteria` checkboxes and no `## Test plan`; the only checks are the "four new tests" described in prose in `## 4` and `## 8`.
- No `## Fix approach` block (Status, Repo, Allowed files, Commands in order, Steps, Drawback, Rollback); the "one pull request of 16 files" is described in `## 1` without file paths.
- No `## Related Issues/PRs` section; related issues are listed as numbers in the final line without state or overlap.
- Template's closing marker `<!-- sc:issue:create template=issue-feature-simple -->` is absent (the check for it is not scored for `/sc:issue` templates, but it confirms the template was not used).
- Large amount of content outside the template (assumed answers, cuts, cross-piece disagreement tables).

## Notes
- Rebuild the body on issue-feature-simple.md: keep the existing text as the Proposed Solution, move the section 5 questions into the body or a comment, and add Priority, Acceptance Criteria, Fix approach (with allowed files and commands) and Test plan first, since those are the missing pieces an implementer needs.
- Add the Related Issues/PRs section with #1268, #1276, #1267, #1269 and PR #1258 as links with state and overlap, and put the design URLs there.
