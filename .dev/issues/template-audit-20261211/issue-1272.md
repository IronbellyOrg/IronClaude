# Template audit: #1272

- Title: [FEATURE] Require a launch-context matrix in specs, designs, plans and PRs so unsourced runtime ids are caught early
- Author: ironbelly
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md (rule R1: title starts [FEATURE], body has "## Feature Summary", Complexity field is Medium so the simple template applies)
- Template actually followed: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md
- Score: 98/100 (grade A)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 20 | Built on the feature-simple template: all its headings, in its order, and the closing marker `<!-- sc:issue:create template=issue-feature-simple -->`. |
| D2 Required sections present | 30 | 30 | 11/11 present (Feature Summary, Problem Statement, User Story, Proposed Solution, Acceptance Criteria, Out of Scope, Components Affected (from `/sc:analyze`), Related Issues/PRs, Priority, Fix approach, Test plan); missing: none |
| D3 Naming and order | 10 | 10 | No renamed headings and none out of order. The extra section sits after Test plan and does not move any template heading. |
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>` text, `{{...}}`, copied REQUIRED or empty sections. "Not known yet" is not used, so it is not misused in Priority, Fix approach or Test plan. |
| D5 Required content rules | 15 | 15 | a ok ("Medium: planned feature, the Medium trigger in the Priority rule set; ..."), b ok (every Acceptance Criteria item is a checkbox, most with a proving command), c ok (Fix approach has Commands in order, five ordered steps and allowed files; Test plan names pytest, make lint and make verify-sync commands), d ok (#733 with state OPEN and the overlap), e ok ([FEATURE] prefix present) |
| D6 No unexplained extras | 10 | 8 | One extra top-level section: "## Evaluation requirement (set by the owner, 2026-12-10)". The template has no such section. It is explained in the body (owner-set), but the rubric deducts 2 for any section the template lacks. |

## Deviations
- Extra top-level section "## Evaluation requirement (set by the owner, 2026-12-10)" after "## Test plan", placed before the closing marker.
- An extra last Acceptance Criteria checkbox ("An eval report under `.dev/issues/1272/` ...") sits after a blank line and points to the extra section. It is inside a template section, so it is not scored separately.
- "## Components Affected" opens with a paragraph on codegraph state and tool availability before the tagged list. The template allows only the tagged list of paths. Not scored by the rubric.
- The leading HTML comment was replaced with a custom one (drafting note, tag legend). Not scored; the closing marker is intact.
- The extra section says "do three things" and then lists four items. Wording slip, not scored.

## Notes
- To reach 100: move the "Evaluation requirement" content into Acceptance Criteria, Fix approach or Test plan, or file it as a separate issue or comment.
- Otherwise the issue follows the template closely; no other fix is needed.
