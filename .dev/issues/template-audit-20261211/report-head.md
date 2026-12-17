## Template adherence audit

Run on 2026-12-11 over the 15 most recent issues before this one (#1269 to #1298). One reviewer per issue applied the same framework (below), and each issue got its own score comment. The per-issue details are at the end of this section.

### Results

| Issue | Author | Expected template | Template actually followed | Score | Grade |
|---|---|---|---|---|---|
| #1298 | ironbelly | issue-feature-simple | ISSUE-STANDARD | 59 | D |
| #1296 | ironbelly | ISSUE-BACKLOG | ISSUE-BACKLOG | 97 | A |
| #1285 | ironbelly | ISSUE-BACKLOG | ISSUE-BACKLOG | 97 | A |
| #1282 | ironbelly | ISSUE-STANDARD | ISSUE-STANDARD | 97 | A |
| #1281 | ironbelly | ISSUE-BACKLOG | ISSUE-BACKLOG | 97 | A |
| #1279 | ironbelly | issue-bug-simple | ISSUE-BACKLOG | 47 | D |
| #1278 | ironbelly | issue-bug-simple | ISSUE-BACKLOG | 47 | D |
| #1277 | ironbelly | issue-bug-simple | ISSUE-BACKLOG | 47 | D |
| #1276 | clayphi | issue-feature-simple | issue-feature-simple | 97 | A |
| #1275 | swill-ib | issue-bug-simple | issue-bug-simple | 100 | A |
| #1273 | clayphi | issue-bug-simple | issue-bug-simple | 100 | A |
| #1272 | ironbelly | issue-feature-simple | issue-feature-simple | 98 | A |
| #1271 | ironbelly | issue-feature-simple | issue-feature-simple | 95 | A |
| #1270 | clayphi | issue-feature-simple | none recognisable | 29 | F |
| #1269 | clayphi | issue-feature-simple | none recognisable | 18 | F |

Average 75.0 out of 100. Grades: 9 A, 0 B, 0 C, 4 D, 2 F.

### What the audit shows

- **Within one template family, adherence is high.** The 9 issues that used one family from title to body all score 95 to 100: five on the `/sc:issue --create` templates (#1271, #1272, #1273, #1275, #1276) and four on the rule-10 templates (#1281, #1282, #1285, #1296).
- **The low scores come from mixing the two families.** #1277, #1278 and #1279 carry the `[BUG]` title prefix of `/sc:issue --create` but a lite rule-10 body (`## Done when`, `## What was tried`, `<!-- issue-template: lite -->`). #1298 carries `[FEATURE]` with a standard rule-10 body. Each loses most of its section score, because the bug and feature templates expect `## Acceptance Criteria`, `## Priority`, `## Fix approach` and `## Test plan`, and the rule-10 templates have `## Done when` and a bold `**Priority.**` line instead.
- **Two issues follow no template.** #1269 and #1270 use the `[FEATURE]` prefix over a free-form design summary (no Priority, no acceptance criteria, no Fix approach or Test plan).
- **This is the inconsistency this issue reports.** The same concept has two names (`Acceptance Criteria` versus `Done when`, a `## Priority` heading versus a `**Priority.**` line), and nothing tells a writer, or a tool, which family a `[BUG]` or `[FEATURE]` issue must use. Any fix should make one family the rule for titled bug and feature issues, or give both families the same names for the shared sections.

### The scoring framework (v1)

Step 1 picks the expected template: R1, a `[FEATURE]` or `[BUG]` title or `/sc:issue` headings, expects the matching `/sc:issue --create` template (simple for Complexity Simple, Medium or unknown, complex for Complex); R2, a hidden `<!-- issue-template: lite | standard | full -->` marker, expects that rule-10 template; R3, neither, uses the tier rule of `ISSUE-TIERS.md`. A title prefix wins over a conflicting body, and the conflict is a deviation.

Step 2 scores six areas out of 100:

| Area | Points | How it is scored |
|---|---|---|
| D1 Template match | 20 | 20 for the expected template, 10 for a different known template, 0 for none |
| D2 Required sections present | 30 | 30 x present required headings / required headings; a renamed heading counts here and loses points in D3 |
| D3 Naming and order | 10 | minus 2 per renamed heading and per heading out of order |
| D4 Placeholders resolved | 15 | minus 3 per leftover placeholder or empty section |
| D5 Required content rules | 15 | 3 each: a Priority line in the allowed form; checkable acceptance or done-when items; Fix approach and Test plan with commands (`/sc:issue`) or evidence tags (rule 10); real related links; the template's marker or title prefix |
| D6 No unexplained extras | 10 | minus 2 per top-level section the template does not have |

Step 3 grades the total: A 90 to 100, B 75 to 89, C 60 to 74, D 40 to 59, F below 40.

### Per-issue details
