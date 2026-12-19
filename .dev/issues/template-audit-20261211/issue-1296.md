# Template audit: #1296

- Title: [TEST for 1062 live run, do not work]
- Author: ironbelly
- Expected template: /home/coder/.claude/ISSUE-BACKLOG.md (rule R2: body ends with the hidden marker `<!-- issue-template: lite -->`; the work is parked and the last section is `## Pick-up note`, so backlog and not handoff)
- Template actually followed: /home/coder/.claude/ISSUE-BACKLOG.md
- Score: 97/100 (grade A)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 20 | Body is built on the backlog lite template: TL;DR line, Priority line, then the four headings and the marker, in template order. |
| D2 Required sections present | 30 | 30 | 6/6 (TL;DR and Priority lead-ins plus `## What was tried`, `## Relevant files and links`, `## Done when`, `## Pick-up note`); missing: none. The optional Decision table is correctly left out. |
| D3 Naming and order | 10 | 10 | No renamed headings and none out of order. |
| D4 Placeholders resolved | 15 | 15 | No leftover placeholders. `## What was tried` uses "N/A: nothing to try..." which the lite template allows for a part with nothing to say. |
| D5 Required content rules | 15 | 12 | a ok, b ok, c miss, d ok, e ok. Detail on c below. |
| D6 No unexplained extras | 10 | 10 | No sections beyond the template. |

## Deviations
- Claim tags (D5 c): only one claim carries a tag ("owner approval in chat on 2026-12-11, VERIFIED" under `## What was tried`). The other claims have none: "Its Pipeline is None and it is outside the approved set", the design path under `## Relevant files and links`, and "Earlier disposable issues of the same kind: #1096, #1098". The template says to tag every claim VERIFIED, INFERRED or UNVERIFIED.
- Title (not scored): it has no `[FEATURE]` or `[BUG]` prefix, which is correct for a rule-10 template. Issue type is null, no labels, and the Complexity field is empty; none of these is a template requirement here.
- Relevant files and links: the related issues #1062, #1096 and #1098 exist (read-only check). The design path is marked "not pushed", so it cannot be re-checked from the repo; the issue says so openly.

## Notes
- To reach 100, add a VERIFIED, INFERRED or UNVERIFIED tag to each remaining claim (Pipeline None, the design path, the earlier disposable issues).
