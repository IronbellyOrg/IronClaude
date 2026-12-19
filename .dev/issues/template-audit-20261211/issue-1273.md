# Template audit: #1273

- Title: [BUG] Helper agents never receive the Pragmatic style, and on GPT they often refuse to save the file their brief requires
- Author: clayphi
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-bug-simple.md (rule R1: title starts `[BUG]` and the body has `## Bug Summary`; Complexity field is Medium, so the simple template)
- Template actually followed: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-bug-simple.md (closing marker `<!-- sc:issue:create template=issue-bug-simple -->` confirms it)
- Score: 100/100 (grade A)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 20 | Body is built on the bug-simple template; same heading set, same order, same closing marker. |
| D2 Required sections present | 30 | 30 | 14/14; missing: none |
| D3 Naming and order | 10 | 10 | No renamed headings and none out of order (Bug Summary through Test plan match the template sequence). |
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>` text, no `{{...}}`, no copied REQUIRED, no empty section. `Not known yet` appears only under `## Environment (OS, version)`, where the template allows it. Priority, Fix approach and Test plan are all filled. |
| D5 Required content rules | 15 | 15 | a ok (`## Priority` reads "High: ..." with a one-line reason), b ok (six checkbox items under `## Acceptance Criteria`, each a testable statement; the install and sync items name `make sync-dev` and `make verify-sync`), c ok (`## Fix approach` gives ordered steps, allowed files and the three SC commands; `## Test plan` names `uv run pytest ...`, `make lint`, `make sync-dev`, `make verify-sync`), d ok (`## Related Issues` names #322 with state OPEN; #322 exists and is open), e ok (`[BUG]` title prefix present) |
| D6 No unexplained extras | 10 | 10 | No top-level section beyond the template's 14. |

## Deviations
- `## Fix approach` lists steps as a numbered list ("1." to "5.") where the template shows "- Step 1:" bullets; the content is the same, so no deduction.
- `## Related Issues` describes the #322 overlap in free words ("context supplied when helpers start") instead of one of the template's four overlap kinds (same file, constrains this work, parent, context only); it also cites an internal file `related-issues.md` as its source. Minor.
- `## Acceptance Criteria` items 1 to 3 give no proving command; the template says "when one exists", so this is allowed.
- `## Error Messages` has two code blocks (one quoted marker, one quoted instruction) where the template has one; the content is still exact error text, so no deduction.

## Notes
- Nothing needs fixing to reach the template.
- Optionally, restate the #322 overlap as "context only" and drop the internal file reference.
