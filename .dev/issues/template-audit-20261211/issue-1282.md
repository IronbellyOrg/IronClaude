# Template audit: #1282

- Title: Create an alias for latest models in proxy and refactor ccsession aliases to point to that instead of hardcoded models
- Author: ironbelly
- Expected template: /home/coder/.claude/ISSUE-STANDARD.md (rule R2: the body ends with the hidden marker `<!-- issue-template: standard -->`; no `[FEATURE]` or `[BUG]` prefix and no `## Feature Summary` heading, so R1 does not apply)
- Template actually followed: /home/coder/.claude/ISSUE-STANDARD.md
- Score: 97/100 (grade A)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 20 | Built on the standard template: `## [HUMAN]` block with TL;DR, Priority, Decisions table, `## [AGENT]` block, closing marker. |
| D2 Required sections present | 30 | 30 | 17/17 (counted: [HUMAN], TL;DR, Priority, Decisions, [/HUMAN], [AGENT], Tags, Goals and non-goals, Facts, What was tried, Relevant files and links, Done when, Pick-up note, Re-check first, Forbidden, Not verified, [/AGENT]); missing: none |
| D3 Naming and order | 10 | 10 | No renamed headings and no out-of-order headings. |
| D4 Placeholders resolved | 15 | 15 | None left. The `Effort:` line in "What was tried" uses the allowed `N/A: not known: no estimate was run` form. `<slot>` in F6 is quoted program output, not a placeholder. |
| D5 Required content rules | 15 | 12 | a miss, b ok, c ok, d ok, e ok. For a: the Priority line is `Low:` plus one line, but the reason names the owner's choice, a workaround and "not scheduled", not a trigger of the Low level (the template's Low is cosmetic, wording or docs only; a planned refactor with a workaround reads as Medium). Deducted because unsure. b: every Done when item has a command. c: every fact and claim carries VERIFIED, INFERRED or UNVERIFIED. d: related issues #1260, #926, #915, #932, #924, #523 all exist (checked with gh issue view). e: marker is the last line. |
| D6 No unexplained extras | 10 | 10 | No top-level section or block beyond the template. Extra goal G2, extra Rejected bullets and extra Done when items sit inside template sections. |

## Deviations
- Priority line (`**Priority.** Low: ...`): reason does not name a trigger from the template's four-level list; it records the owner's choice.
- Decisions table, column "Options": D1-c and D2-c are real alternatives, not the template's default "leave it as it is" option. This is allowed content, noted only.
- Facts F7 and F11 are tagged UNVERIFIED in the fact table; the template shows VERIFIED as the example tag. Allowed, and both are repeated under "Not verified".
- Tags line adds a commit hash (`3426a67dc`) and "after 22:14 UTC" instead of an exact time. Minor.
- No GitHub issue type and no Complexity issue field are set (issueType null, field values empty, no labels). The standard template does not require them, so no points are taken.

## Notes
- Fix first: rewrite the Priority reason so it names a level trigger (or change the level to Medium if the planned-refactor trigger applies), keeping the owner's call as a second clause.
- Otherwise the issue follows the standard template closely.
