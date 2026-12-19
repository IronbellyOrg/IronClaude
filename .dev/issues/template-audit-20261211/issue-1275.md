# Template audit: #1275

- Title: [BUG] Fix attribute typing in reflect ensemble shared-reference test
- Author: swill-ib
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-bug-simple.md (rule R1: title starts `[BUG]` and the body has `## Bug Summary`; the Complexity field is Simple, so the simple template)
- Template actually followed: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-bug-simple.md (the closing marker reads `template=issue-bug-simple`)
- Score: 100/100 (grade A)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 20 | Built on the expected bug-simple template; heading set, order and closing marker all match. |
| D2 Required sections present | 30 | 30 | 14/14; missing: none. All of Bug Summary, Environment (OS, version), Current Behavior, Expected Behavior, Acceptance Criteria, Steps to Reproduce, Impact Assessment (Severity, Blast Radius), Error Messages, Codebase Context, Root Cause, Related Issues, Priority, Fix approach, Test plan are present. |
| D3 Naming and order | 10 | 10 | No renamed headings and no headings out of order. |
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>` text, `{{...}}`, copied REQUIRED or empty sections. `OS: Not known yet` is allowed by the template. Priority, Fix approach and Test plan are filled and do not use "Not known yet". |
| D5 Required content rules | 15 | 15 | a ok (`## Priority`: "Medium:" plus a one-line reason), b ok (three checkbox items under `## Acceptance Criteria`, each a testable statement), c ok (Fix approach has ordered steps, the allowed file and the three SC commands; Test plan names pytest, lint and verify-sync commands), d ok (`## Related Issues` names #1162 and #1265 as real links), e ok (`[BUG]` title prefix present) |
| D6 No unexplained extras | 10 | 10 | No top-level sections beyond the template. The code block under Steps to Reproduce sits inside a template section. |

## Deviations
- `## Fix approach`: the template's `Steps, in order:` label and `- Step N:` bullets are replaced by a plain numbered list (`1.`, `2.`) with no label. Not a heading, so not scored.
- `## Related Issues`: #1162 is given with `State: Not known yet`, where the template asks for OPEN, CLOSED or MERGED. The template allows "Not known yet" for the section, so it is not deducted, but the state could have been looked up.
- `## Acceptance Criteria`: items 1 and 2 give no command in backticks (the template asks for one when it exists; the pytest command appears only in Test plan). Still checkable as written, so not deducted.
- `## Test plan`: the first item describes a failing static check as the regression witness rather than a failing test; reasonable here because the bug is a typing error.

## Notes
- Nothing needs fixing to reach the template. If tidying, restore the `Steps, in order:` bullet form in Fix approach and fill in the state of #1162.
