# Template audit: #1271

- Title: [FEATURE] Add a free lifecycle-matrix test that runs each shipped recurring job's real command in a fresh process
- Author: ironbelly
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md (rule R1: title starts with [FEATURE] and the body has the Feature Summary heading; Complexity field is Medium, so the simple template)
- Template actually followed: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md (the closing marker names template=issue-feature-simple)
- Score: 95/100 (grade A)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 20 | Built on the expected template: all headings, the opening comment and the closing `sc:issue:create template=issue-feature-simple` marker are present. |
| D2 Required sections present | 30 | 30 | 11/11 required headings present (Feature Summary, Problem Statement, User Story, Proposed Solution, Acceptance Criteria, Out of Scope, Components Affected, Related Issues/PRs, Priority, Fix approach, Test plan); missing: none |
| D3 Naming and order | 10 | 10 | No renamed headings and no headings out of the template's order. |
| D4 Placeholders resolved | 15 | 15 | No leftover angle-bracket text, no empty sections. `Not known yet` appears only under Related Issues/PRs, where the template allows it. |
| D5 Required content rules | 15 | 12 | a ok, b ok, c ok, d miss, e ok |
| D6 No unexplained extras | 10 | 8 | One extra top-level section: `## Evaluation requirement (set by the owner, 2026-12-10)` after Test plan. |

## Deviations
- Extra section `## Evaluation requirement (set by the owner, 2026-12-10)` sits between Test plan and the closing marker. The template has no such section. The last Acceptance Criteria checkbox (eval report under `.dev/issues/1271/`) also points at it, after a blank line that splits the list.
- D5(a): Priority reads `Medium:` with a one-line reason. Pass.
- D5(b): the Acceptance Criteria checkboxes are testable, and most carry a command (for example `uv run pytest tests/lifecycle/test_launch_paths.py`). Pass.
- D5(c): Fix approach has ordered steps, allowed files and the SC command chain (brainstorm, design, workflow, implement); Test plan names commands. Pass.
- D5(d): `## Related Issues/PRs` says `Not known yet` and then says no related issues were found. The body relies on issue 1263 (the expected-failure reference) and cites PR #1111, PR #977 and commit 49014b66e in the Evaluation section, but none appears as a #number link with state and overlap, as the template asks. Deducted because it is unclear whether this counts as "none".
- Section bodies are far longer than the template's one-to-three-sentence guidance (for example Proposed Solution and Components Affected); not scored, noted only.

## Notes
- Move the Evaluation requirement into Fix approach or Test plan, or drop it from the body and keep it in a comment, to remove the extra section.
- List 1263, 1111 and 977 under Related Issues/PRs as #number links with state and how they overlap.
