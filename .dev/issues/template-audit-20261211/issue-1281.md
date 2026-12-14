# Template audit: #1281

- Title: [BACKLOG] Follow-ups from the #1172 validation plan reviews: 8 non-blocking plan weaknesses
- Author: ironbelly
- Expected template: /home/coder/.claude/ISSUE-BACKLOG.md (rule R2: the body ends with the hidden marker `<!-- issue-template: lite -->`, and it has `## Pick-up note` instead of `## Who it is for`, so this is parked work and the backlog variant applies; the `[BACKLOG]` title prefix is not an R1 prefix)
- Template actually followed: /home/coder/.claude/ISSUE-BACKLOG.md
- Score: 97/100 (grade A)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 20 | Body follows the lite backlog layout: TL;DR line, Priority line, Decision table, then the four headings, then the marker. |
| D2 Required sections present | 30 | 30 | 4/4 required headings (What was tried, Relevant files and links, Done when, Pick-up note); the TL;DR and Priority lines are also present; missing: none |
| D3 Naming and order | 10 | 10 | No renamed headings, no headings out of order. |
| D4 Placeholders resolved | 15 | 15 | No leftover placeholders, no empty section. The optional Decision table is filled in (D1-a, D1-b, D1-c with an agent-accepted default). |
| D5 Required content rules | 15 | 12 | a ok, b ok, c miss, d ok, e ok |
| D6 No unexplained extras | 10 | 10 | No extra top-level sections or blocks. |

## Deviations
- Claim tags (D5 c): only one tag appears, "VERIFIED: each is listed in the plan's review files" under `## What was tried`. The eight numbered items and their "Note on the 2026-12-10 run" statements carry no VERIFIED, INFERRED or UNVERIFIED tag, and neither do the claims in `## Pick-up note`. Deducted 3 points.
- Priority reason (D5 a, passed): "Low: each item has a workaround ..." is a valid one-line reason, but it names a workaround rather than the Low trigger in the template (cosmetic, wording or docs only). A workaround is the Medium trigger wording. Not deducted, because the rubric only requires a one-line reason.
- `## Done when` (D5 b, passed): the check is "one comment on this issue that lists the 8 items with their outcome", a testable statement but not a command. Not deducted.
- Not scored: the issue has no GitHub issue type, no labels and an empty Complexity field (the issue-field-values call returned an empty list). The rule-10 templates do not require them.

## Notes
- To reach 100: tag each of the eight items (and the Pick-up note claims) VERIFIED, INFERRED or UNVERIFIED, for example by adding the tag at the start of each numbered item under `## What was tried`.
