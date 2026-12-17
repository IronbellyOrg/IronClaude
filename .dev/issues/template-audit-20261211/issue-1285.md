# Template audit: #1285

- Title: Ask-net precheck plan: fold in 4 medium review findings (contract test, exit-1 gates, 6 h window, first-scan closings)
- Author: ironbelly
- Expected template: /home/coder/.claude/ISSUE-BACKLOG.md (rule R2: the body ends with the hidden marker `<!-- issue-template: lite -->`, and it has `## Pick-up note` rather than `## Who it is for`, so it is the parked-work lite template)
- Template actually followed: /home/coder/.claude/ISSUE-BACKLOG.md
- Score: 97/100 (grade A)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 20 | Built on the lite backlog template: TL;DR line, Priority line, decision table, then the four headings in template order, then the marker. |
| D2 Required sections present | 30 | 30 | 6/6 (TL;DR, Priority, What was tried, Relevant files and links, Done when, Pick-up note); missing: none. The Decision table is OPTIONAL and is present and filled. |
| D3 Naming and order | 10 | 10 | No renamed headings and none out of order. |
| D4 Placeholders resolved | 15 | 15 | None left over. D1 row is filled with real options and "Agent-accepted default; owner has not answered". All cited `.dev/` paths exist in the Coordinator worktree (checked). |
| D5 Required content rules | 15 | 12 | a ok (`Medium:` plus a reason: plan paused, nothing broken by leaving them open; the reason does not name the template's Medium trigger directly, but it fits); b ok (one `Done when` checkbox with a `grep -n` proof command); c miss (F2, F10, F11, F12 carry VERIFIED or INFERRED tags, but the `## Pick-up note` claim "0 of 16 workers ... were linked" and the "paused (owner choice)" reason in the Priority line carry none); d ok (`## Relevant files and links` lists real paths and re-check commands); e ok (`<!-- issue-template: lite -->` present on the last line). |
| D6 No unexplained extras | 10 | 10 | No top-level sections beyond the template. |

## Deviations
- `## Pick-up note`: the claim about 0 of 16 workers being linked has no VERIFIED, INFERRED or UNVERIFIED tag.
- `**Priority.**` line: the reason is about the plan being paused, not the template's trigger wording for Medium (degraded behaviour with a workaround, or a planned feature). Not deducted, but near the line.
- Outside the rubric: the issue has no GitHub issue type, no labels and no Complexity value (the issue-field-values call returned an empty list). Lite rule-10 bodies do not require them.

## Notes
- To reach 100: add a VERIFIED, INFERRED or UNVERIFIED tag to the "0 of 16 workers" claim in `## Pick-up note` and to the pause reason in the Priority line.
