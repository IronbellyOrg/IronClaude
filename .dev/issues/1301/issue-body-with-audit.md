<!-- /sc:issue bug template (simple). Facts from the codebase pass are tagged VERIFIED or INFERRED. -->

## Bug Summary

Issue creation has inconsistent layouts, including `Acceptance Criteria` versus `Done when`. VERIFIED: the two template families define different layouts (see Codebase Context).

## Environment (OS, version)

- OS: Not known yet
- Version: Coordinator checkout, 2026-12-11; package version not known yet.

## Current Behavior

VERIFIED: The four `/sc:issue --create` templates use `Acceptance Criteria` and finish with `Priority`, `Fix approach`, and `Test plan` (`src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:19`, `:35`, `:39`, `:56`; `issue-feature-complex.md:19`, `:69`, `:73`, `:90`; `issue-bug-simple.md:20`, `:53`, `:57`, `:74`; `issue-bug-complex.md:20`, `:83`, `:87`, `:104`). The rule-10 templates instead use `Done when`, a bold Priority line, `What was tried`, `Relevant files and links`, and an issue-template marker, without Fix approach or Test plan headings (`src/superclaude/core/ISSUE-HANDOFF.md:5`, `:15`, `:18`, `:21`, `:27`; `ISSUE-BACKLOG.md:5`, `:15`, `:18`, `:21`, `:27`; `ISSUE-STANDARD.md:7`, `:38`, `:45`, `:51`, `:77`; `ISSUE-FULL.md:104`, `:126`, `:163`, `:222`, `:313`).

INFERRED: Issues filed through these two routes can have different layouts in the same repository. This is a template comparison, not a claim that every filed issue adheres to its template.

A scored template-adherence audit of the last 15 issues will be appended to this issue body as the **Template adherence audit** section; its results are not yet available.

## Expected Behavior

Feature and bug issue creation should use a consistent layout and consistently identify completion criteria across the filing routes.

## Acceptance Criteria

- [ ] The four create templates and four rule-10 templates use a documented, consistent layout for shared issue information, including completion criteria, while preserving any explicitly required route-specific content.
- [ ] Automated tests compare the relevant template layouts and fail on the current inconsistent layout before the fix.
- [ ] Criteria extraction continues to handle existing `Acceptance Criteria` and `Done when` issue bodies, with regression tests for both (`uv run pytest tests/skills/test_issue_criteria.py`).
- [ ] The Template adherence audit is appended to the issue body and reports a reproducible scoring method and results for the last 15 issues.

## Steps to Reproduce

1. Compare the four files under `src/superclaude/skills/sc-issue-protocol/templates/` listed in Current Behavior with the four `src/superclaude/core/ISSUE-*.md` files listed there.
2. Compare their criteria, priority, and plan headings.

Re-check: `rg -n '^## (Acceptance Criteria|Done when|Priority|Fix approach|Test plan)' src/superclaude/skills/sc-issue-protocol/templates/issue-*.md src/superclaude/core/ISSUE-{HANDOFF,BACKLOG,STANDARD,FULL}.md` shows different heading sets; read-only.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium, INFERRED: inconsistent layouts require readers to account for multiple forms; manual comparison is a workaround.
- Blast Radius: INFERRED: issue authors and readers using either template family, and downstream criteria readers (`src/superclaude/core/CLAUDE.md:40`; `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:81`).

## Error Messages

```text
Not known yet
```

## Codebase Context (from `/sc:analyze`)

- VERIFIED: Both simple and complex, feature and bug create templates have the criteria and final headings listed above (`src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:19`, `:35`; `issue-feature-complex.md:19`, `:69`; `issue-bug-simple.md:20`, `:53`; `issue-bug-complex.md:20`, `:83`).
- VERIFIED: The four rule-10 templates contain the headings and markers listed above (`src/superclaude/core/ISSUE-HANDOFF.md:15`, `:21`, `:27`; `ISSUE-BACKLOG.md:15`, `:21`, `:27`; `ISSUE-STANDARD.md:38`, `:51`, `:77`; `ISSUE-FULL.md:126`, `:222`, `:313`).
- VERIFIED: `issue_criteria.py` already recognizes headings starting with `acceptance` and exact `done when`, among other headings; it ignores fenced code, comments and details blocks (`src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:81`, `:109`, `:158`, `:165`). Do not assume either form currently fails extraction.
- VERIFIED: Existing criteria tests include fixtures for both forms (`tests/skills/test_issue_criteria.py:1`).
- Codegraph: index_state=fresh, checked_at=2026-12-11T16:26:16Z; access=cli; degraded: graph:unlisted. MCP graph and Auggie lookup tools were unavailable, so the pass used Glob, Grep and Read.

## Root Cause (from /sc:analyze)

INFERRED: Independently maintained template families prescribe different headings and plan structures (`src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:20`; `src/superclaude/core/ISSUE-HANDOFF.md:21`). The history behind that divergence is not known yet.

## Related Issues

Not known yet

## Priority

Medium: degraded behaviour with a workaround, because readers can manually interpret the differing issue layouts.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration (assumption based on repository workflow).

Allowed files: `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md`, `issue-feature-complex.md`, `issue-bug-simple.md`, `issue-bug-complex.md` in that directory; `src/superclaude/core/ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `ISSUE-STANDARD.md`, `ISSUE-FULL.md`; `tests/skills/test_issue_criteria.py` and a new `tests/skills/test_issue_template_consistency.py`. Assumption: keep the diff under 300 changed lines. Stop and ask first if the change leaves these files, requires a GitHub write, or breaks a test pinning existing wording.

Commands, in order: `/sc:troubleshoot "Inconsistent issue template layouts" --scope src/superclaude --fix`, then `/sc:implement` with the plan path printed by planning, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Add a failing comparison test for the eight template source files and regression coverage for existing criteria forms in `tests/skills/test_issue_criteria.py` and `tests/skills/test_issue_template_consistency.py`.
- Step 2: Align shared layout and instructions across the eight source templates, retaining needed route-specific information and compatibility with existing issues. Review the separately appended audit when available.

Drawback: aligning layouts may require updates to users' established issue-writing habits. Rollback: revert the template and test changes together.

## Test plan

- [ ] Add a comparison test in `tests/skills/test_issue_template_consistency.py` that fails on the present inconsistent shared layout and passes after alignment: `uv run pytest tests/skills/test_issue_template_consistency.py`.
- [ ] Preserve or add checks for both old criteria headings: `uv run pytest tests/skills/test_issue_criteria.py`.
- [ ] Run regression gates: `make test`, `make lint`, and `make verify-sync` (regenerate mirrors with `make sync-dev` first if needed).
- [ ] Reviewer verifies the focused tests pass with `uv run pytest tests/skills/test_issue_template_consistency.py tests/skills/test_issue_criteria.py` and checks allowed tracked files with `git diff --name-only` and `git diff --cached --name-only`.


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

<details><summary>#1298: Score: 59/100 (grade D)</summary>

- Title: [FEATURE] Every document or summary written for a human user gets a plain-language section that assumes no prior context
- Author: ironbelly
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md (rule R1: the title starts `[FEATURE]`; the Complexity issue field is empty, so the size is unknown and counts as simple)
- Template actually followed: /home/coder/.claude/ISSUE-STANDARD.md (the closing marker reads `<!-- issue-template: standard -->`)
- Score: 59/100 (grade D)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 10 | Built on the rule-10 Standard template (`## [HUMAN]`, `## [AGENT]`, `## Pick-up note`, standard marker) instead of the `/sc:issue` feature template the `[FEATURE]` title calls for. |
| D2 Required sections present | 30 | 22 | 8/11; missing: Problem Statement, User Story, Test plan. Counted as present under another name: Feature Summary (the TL;DR line), Proposed Solution (the Proposed bullet), Acceptance Criteria (Done when), Out of Scope (N1 and the Forbidden list), Components Affected (Relevant files and links), Related Issues/PRs (the bullet inside Relevant files and links), Fix approach (Steps and Proposed under What was tried). Priority is present as a bold label. Test plan is not counted: its content is only a few commands inside Done when, which already stands in for Acceptance Criteria. |
| D3 Naming and order | 10 | 0 | Seven renamed or relocated sections at 2 points each, floored at 0: TL;DR, Proposed, Done when, Goals and non-goals, Relevant files and links, the Related issues bullet, Steps under What was tried. Priority is a bold label, not a `## Priority` heading. |
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>` text, `{{...}}`, REQUIRED word or empty section. The one `N/A: not known: ...` (Effort, under Proposed) is allowed by the Standard template. |
| D5 Required content rules | 15 | 12 | a ok (`Medium: degraded behaviour with a workaround ...`), b ok (checkboxes with commands under Done when), c miss (Steps are ordered and Allowed files are named, but the only SC command is `/sc:pr-submit`; `/sc:workflow` and `/sc:implement` are missing, and there is no Test plan section), d ok (#758, #1273, #1081 named), e ok (the `[FEATURE]` title prefix is present). |
| D6 No unexplained extras | 10 | 0 | At least five blocks the feature template does not have, floored at 0: `## [HUMAN]` wrapper, `## [AGENT]` wrapper, Decisions table, Facts table, `## What was tried`, `## Pick-up note`. |

#### Deviations
- The issue is on the rule-10 Standard template, not `issue-feature-simple.md`; the title prefix and the body template disagree.
- No `## Feature Summary`, `## Problem Statement`, `## User Story`, `## Proposed Solution`, `## Acceptance Criteria`, `## Out of Scope`, `## Components Affected`, `## Related Issues/PRs`, `## Priority`, `## Fix approach` or `## Test plan` headings; their content is spread over the Standard template's blocks.
- The Standard `## [HUMAN]` and `## [AGENT]` wrappers, Decisions table, Facts table, `## What was tried` and `## Pick-up note` have no counterpart in the feature template.
- The closing marker is `<!-- issue-template: standard -->`, not `<!-- sc:issue:create template=issue-feature-simple -->`.
- Fix approach lacks the "Commands, in order" line with `/sc:workflow` then `/sc:implement`; there is no separate Test plan with the regression gate.
- The Complexity issue field is empty and the issue type is null, so the size could not be read from the issue.

#### Notes
- The body is a well-filled Standard issue; the mismatch is the template choice. Either drop the `[FEATURE]` prefix so the audit follows rule R2 (it would then score well against ISSUE-STANDARD.md), or rebuild the body on `issue-feature-simple.md`.
- If kept as `[FEATURE]`, add the eleven template headings, a `## Test plan` with commands, the `/sc:workflow` then `/sc:implement` line, and set the Complexity field.

</details>

<details><summary>#1296: Score: 97/100 (grade A)</summary>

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

#### Deviations
- Claim tags (D5 c): only one claim carries a tag ("owner approval in chat on 2026-12-11, VERIFIED" under `## What was tried`). The other claims have none: "Its Pipeline is None and it is outside the approved set", the design path under `## Relevant files and links`, and "Earlier disposable issues of the same kind: #1096, #1098". The template says to tag every claim VERIFIED, INFERRED or UNVERIFIED.
- Title (not scored): it has no `[FEATURE]` or `[BUG]` prefix, which is correct for a rule-10 template. Issue type is null, no labels, and the Complexity field is empty; none of these is a template requirement here.
- Relevant files and links: the related issues #1062, #1096 and #1098 exist (read-only check). The design path is marked "not pushed", so it cannot be re-checked from the repo; the issue says so openly.

#### Notes
- To reach 100, add a VERIFIED, INFERRED or UNVERIFIED tag to each remaining claim (Pipeline None, the design path, the earlier disposable issues).

</details>

<details><summary>#1285: Score: 97/100 (grade A)</summary>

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

#### Deviations
- `## Pick-up note`: the claim about 0 of 16 workers being linked has no VERIFIED, INFERRED or UNVERIFIED tag.
- `**Priority.**` line: the reason is about the plan being paused, not the template's trigger wording for Medium (degraded behaviour with a workaround, or a planned feature). Not deducted, but near the line.
- Outside the rubric: the issue has no GitHub issue type, no labels and no Complexity value (the issue-field-values call returned an empty list). Lite rule-10 bodies do not require them.

#### Notes
- To reach 100: add a VERIFIED, INFERRED or UNVERIFIED tag to the "0 of 16 workers" claim in `## Pick-up note` and to the pause reason in the Priority line.

</details>

<details><summary>#1282: Score: 97/100 (grade A)</summary>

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

#### Deviations
- Priority line (`**Priority.** Low: ...`): reason does not name a trigger from the template's four-level list; it records the owner's choice.
- Decisions table, column "Options": D1-c and D2-c are real alternatives, not the template's default "leave it as it is" option. This is allowed content, noted only.
- Facts F7 and F11 are tagged UNVERIFIED in the fact table; the template shows VERIFIED as the example tag. Allowed, and both are repeated under "Not verified".
- Tags line adds a commit hash (`3426a67dc`) and "after 22:14 UTC" instead of an exact time. Minor.
- No GitHub issue type and no Complexity issue field are set (issueType null, field values empty, no labels). The standard template does not require them, so no points are taken.

#### Notes
- Fix first: rewrite the Priority reason so it names a level trigger (or change the level to Medium if the planned-refactor trigger applies), keeping the owner's call as a second clause.
- Otherwise the issue follows the standard template closely.

</details>

<details><summary>#1281: Score: 97/100 (grade A)</summary>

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

#### Deviations
- Claim tags (D5 c): only one tag appears, "VERIFIED: each is listed in the plan's review files" under `## What was tried`. The eight numbered items and their "Note on the 2026-12-10 run" statements carry no VERIFIED, INFERRED or UNVERIFIED tag, and neither do the claims in `## Pick-up note`. Deducted 3 points.
- Priority reason (D5 a, passed): "Low: each item has a workaround ..." is a valid one-line reason, but it names a workaround rather than the Low trigger in the template (cosmetic, wording or docs only). A workaround is the Medium trigger wording. Not deducted, because the rubric only requires a one-line reason.
- `## Done when` (D5 b, passed): the check is "one comment on this issue that lists the 8 items with their outcome", a testable statement but not a command. Not deducted.
- Not scored: the issue has no GitHub issue type, no labels and an empty Complexity field (the issue-field-values call returned an empty list). The rule-10 templates do not require them.

#### Notes
- To reach 100: tag each of the eight items (and the Pick-up note claims) VERIFIED, INFERRED or UNVERIFIED, for example by adding the tag at the start of each numbered item under `## What was tried`.

</details>

<details><summary>#1279: Score: 47/100 (grade D)</summary>

- Title: [BUG] Session sweep: 386 transcript sessions could not determine because the Orca worker to transcript join fails
- Author: ironbelly
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-bug-simple.md (rule R1: the title starts `[BUG]`; the Complexity issue field is empty, so the size is unknown and counts as simple)
- Template actually followed: /home/coder/.claude/ISSUE-BACKLOG.md (rule-10 lite template, backlog variant; the hidden marker `<!-- issue-template: lite -->` and the `## Pick-up note` heading show it)
- Score: 47/100 (grade D)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 10 | The body is built on a known rule-10 template (lite backlog) instead of the `/sc:issue --create` bug template that the `[BUG]` title requires. |
| D2 Required sections present | 30 | 2 | 1/14; missing: Bug Summary, Environment (OS, version), Current Behavior, Expected Behavior, Steps to Reproduce, Impact Assessment (Severity, Blast Radius), Error Messages, Codebase Context, Root Cause, Related Issues, Priority (only a bold `**Priority.**` line, not a heading), Fix approach, Test plan. Present as a renamed heading: `## Done when` for Acceptance Criteria. The Observed and Expected lines sit inside `## What was tried` and the related issues sit in one `Related:` line under `## Relevant files and links`; neither is a heading, so neither counts. |
| D3 Naming and order | 10 | 8 | `## Done when` is a renamed `## Acceptance Criteria` (minus 2). No other template heading is present, so no order deduction is possible. |
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>` text, `{{...}}`, copied REQUIRED, or empty section. The optional decision table is filled in. |
| D5 Required content rules | 15 | 12 | a ok, b ok, c miss, d ok, e ok |
| D6 No unexplained extras | 10 | 0 | Five top-level blocks the bug template does not have: the `**TL;DR.**` paragraph, the Decision table, `## What was tried`, `## Relevant files and links`, `## Pick-up note` (minus 10, floored at 0). |

#### Deviations
- Wrong template family: the `[BUG]` title calls for `issue-bug-simple.md`, but the body is a lite backlog body (`## Pick-up note`, hidden marker `<!-- issue-template: lite -->`). The rubric treats that disagreement as a deviation.
- The closing marker `<!-- sc:issue:create template=issue-bug-simple -->` is absent; the lite marker is there instead.
- D5a: the Priority line is "Medium: degraded behaviour with a workaround", one valid level plus a reason. It is a bold paragraph label, not a `## Priority` heading.
- D5b: both `## Done when` items are checkboxes. Only the first carries a proving command (a `jq` check); the second names a regression test with no command, but it is still one testable statement.
- D5c: no `## Fix approach` (no ordered steps, allowed files or SC commands) and no `## Test plan` (no commands or regression gate). The Decision table row D1-a only picks a first step.
- D5d: `Related:` names #954, #766, #939 and #1172 with states for some; I did not check that each number exists. The line is a one-line aside, not a Related Issues section.
- Bug facts are all present but in the wrong places: Environment (revision `8ba750f63`, date) and Current Behavior (the counts) sit inside `## What was tried`; Root Cause (the `classify.py` note sources) is inside the same section; Error Messages (the four note texts) are bullets there as well.
- The issue has no GitHub issue type and no labels (issueType null, labels empty), and the Complexity field is empty. A `/sc:issue --create` issue should carry all three (not scored by the rubric).

#### Notes
- Fix first: re-cut the body onto `issue-bug-simple.md`. Keep every heading and move the existing facts into Bug Summary, Environment, Current Behavior, Expected Behavior, Steps to Reproduce, Error Messages, Codebase Context, Root Cause and Related Issues. Rename `## Done when` to `## Acceptance Criteria`.
- Then write `## Fix approach` and `## Test plan` (ordered steps, allowed files, the `/sc:troubleshoot`, `/sc:implement` and `/sc:pr-submit --monitor 3` commands, and a failing-first regression test), turn `**Priority.**` into `## Priority`, and drop the TL;DR, decision table and pick-up note or fold them into the matching sections.

</details>

<details><summary>#1278: Score: 47/100 (grade D)</summary>

- Title: [BUG] sweep run deletes git-tracked reports under .dev/sweeps when it trims its history
- Author: ironbelly
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-bug-simple.md (rule R1: title starts `[BUG]`; the Complexity field is empty, so unknown, so simple)
- Template actually followed: /home/coder/.claude/ISSUE-BACKLOG.md (lite, rule-10 template; the hidden marker `<!-- issue-template: lite -->` and the `## Pick-up note` heading show the backlog form)
- Score: 47/100 (grade D)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 10 | Built on a different known template: the rule-10 lite backlog template instead of the `/sc:issue` bug template. |
| D2 Required sections present | 30 | 4 | 2/14 (30 x 2/14 = 4.3, rounded to 4). Present by renamed content: Acceptance Criteria (as `## Done when`), Codebase Context (as `## Relevant files and links`). Missing: Bug Summary, Environment (OS, version), Current Behavior, Expected Behavior, Steps to Reproduce, Impact Assessment, Error Messages, Root Cause, Related Issues, Fix approach, Test plan, and Priority as a heading (it is only the bold lead-in `**Priority.**`, not a heading, so not counted). Current and expected behaviour and the root cause sit inside `## What was tried`, not under their own headings. The related issues (#706, #939) are one line inside `## Relevant files and links`, not a section. |
| D3 Naming and order | 10 | 4 | Renamed: `## Done when` for Acceptance Criteria (-2); `## Relevant files and links` for Codebase Context (-2). Out of order: `## Relevant files and links` comes before `## Done when`, but the template puts Acceptance Criteria first (-2). |
| D4 Placeholders resolved | 15 | 15 | None found. Every placeholder is filled; the optional decision table is filled. |
| D5 Required content rules | 15 | 12 | a ok (`**Priority.** Medium: degraded behaviour with a workaround...`), b ok (two checkboxes; the first carries a testable outcome with a `git status --porcelain` check), c miss (no Fix approach with ordered steps, files and SC commands, and no Test plan with commands), d ok (names #706, #939, #1172; all three exist: #706 closed, #939 open, #1172 closed), e ok (`[BUG]` title prefix present). |
| D6 No unexplained extras | 10 | 2 | Four blocks not in the expected template: the `**TL;DR.**` paragraph, the Decision (OPTIONAL) table, `## What was tried`, `## Pick-up note` (-8). The hidden lite marker is a comment, not a section, so not counted. |

#### Deviations
- Title says `[BUG]` but the body is a lite backlog body (`**TL;DR.**`, decision table, `## What was tried`, `## Pick-up note`, marker `<!-- issue-template: lite -->`); under R1 the title decides, so this is a template mismatch.
- The closing marker `<!-- sc:issue:create template=issue-bug-simple -->` is absent; the lite marker is there instead.
- No `## Fix approach` and no `## Test plan`, which the `/sc:issue` bug template says to fill at every depth and never answer with "Not known yet".
- No `## Bug Summary`, `## Environment (OS, version)`, `## Error Messages` or `## Root Cause (from /sc:analyze)`; the cause is stated in `## What was tried` (the `_trim_history` bullet) instead.
- Priority is a bold lead-in line, not a `## Priority` heading.
- `## Done when` and `## Relevant files and links` are renamed forms of Acceptance Criteria and Codebase Context, and appear in the wrong order.
- No GitHub issue type is set and the Complexity field is empty, so Step 1 had to default to simple (outside the six scored dimensions).

#### Notes
- The content is strong (VERIFIED tags, re-check commands, a root cause with line numbers). The gap is shape, not substance.
- Fix first: rebuild the body on `issue-bug-simple.md` (add Bug Summary, Environment, Current and Expected Behavior, Steps to Reproduce, Impact, Error Messages, Root Cause, Fix approach, Test plan, and a `## Priority` heading). If the lite form is intended, drop the `[BUG]` prefix so rule R2 applies; the body would then score near complete against the backlog template.

</details>

<details><summary>#1277: Score: 47/100 (grade D)</summary>

- Title: [BUG] Observer loses the oldest coordinator questions when more than 100 arrive between two reads
- Author: ironbelly
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-bug-simple.md (rule R1: the title starts with [BUG]; the Complexity issue field is empty, so it is treated as unknown and the simple size applies)
- Template actually followed: /home/coder/.claude/ISSUE-BACKLOG.md (the lite rule-10 template: TL;DR, Priority and decision table, What was tried, Relevant files and links, Done when, Pick-up note, and the hidden marker `<!-- issue-template: lite -->`)
- Score: 47/100 (grade D)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 10 | The body is built on a different known template: the lite backlog template (rule 10), not the `/sc:issue` bug template that the `[BUG]` prefix requires. |
| D2 Required sections present | 30 | 4 | 2/14 (rounded from 4.29); present only as renamed: Acceptance Criteria (as `## Done when`) and Codebase Context (as `## Relevant files and links`). Missing: Bug Summary, Environment (OS, version), Current Behavior, Expected Behavior, Steps to Reproduce, Impact Assessment (Severity, Blast Radius), Error Messages, Root Cause (from /sc:analyze), Related Issues, Priority, Fix approach, Test plan. Priority exists only as a bold line (`**Priority.**`), not a heading, so it is not counted. The Related Issues content is a bullet inside Relevant files and links, not a heading. `## What was tried` holds observed results but does not cleanly map to one required heading, so it is not counted. |
| D3 Naming and order | 10 | 4 | Renamed: `## Done when` (template: Acceptance Criteria), `## Relevant files and links` (template: Codebase Context), 2 x 2 = 4 off. Out of order: Relevant files and links comes before Done when, but the template puts Codebase Context after Acceptance Criteria, 2 off. |
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>` text, `{{...}}`, copied REQUIRED word or empty section in the body. |
| D5 Required content rules | 15 | 12 | a ok (`**Priority.** Medium:` plus a one-line reason), b ok (`## Done when` has three checkboxes, each with an `Check:` command or procedure), c miss (no Fix approach and no Test plan, so no ordered steps, files or SC commands, and no test commands), d ok (names #1172, #726, #727, #781 and real paths under Relevant files and links), e ok (`[BUG]` title prefix present). |
| D6 No unexplained extras | 10 | 2 | Four blocks that the bug template does not have: the `**TL;DR.**` paragraph, the Decision table (D1), `## What was tried`, and `## Pick-up note`. 4 x 2 = 8 off. |

#### Deviations
- The body is the lite backlog template (headings What was tried, Relevant files and links, Done when, Pick-up note) under a `[BUG]` title; R1 says the title wins, so this is a deviation.
- The closing marker is `<!-- issue-template: lite -->`; the expected `<!-- sc:issue:create template=issue-bug-simple -->` line is absent.
- No `## Bug Summary`, `## Environment (OS, version)`, `## Current Behavior`, `## Expected Behavior`, `## Steps to Reproduce`, `## Impact Assessment (Severity, Blast Radius)` or `## Error Messages` heading. Their content is partly in the TL;DR and What was tried (burst counts, read limits, the 30 lost questions), but not in the template's places.
- No `## Codebase Context`, `## Root Cause`, `## Related Issues`, `## Priority`, `## Fix approach` or `## Test plan` heading. Priority and related issues are given as a bold line and a bullet; fix steps and a test plan are absent (a design question is left to the reader).
- The Decision table (D1-a, D1-b, D1-c) has no place in the bug template.
- The issue type is null and the Complexity field is empty, so the size could not be read from the issue.

#### Notes
- Re-file or rewrite the body on the bug-simple template: add the missing headings in the template's order, moving the burst results into Current Behavior and Steps to Reproduce, and the file:line facts into Codebase Context and Root Cause.
- Make `## Priority` a real heading, add a Fix approach (ordered steps, allowed files, SC commands) and a Test plan with commands, and set the Complexity field. If the issue is meant to stay a backlog item, drop the `[BUG]` prefix instead, which makes the lite template the right one.

</details>

<details><summary>#1276: Score: 97/100 (grade A)</summary>

- Title: [FEATURE] pr-submit: add a --frozen-head option for pull requests whose head must not change
- Author: clayphi
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md (rule R1: title starts [FEATURE] and the body has `## Feature Summary`; Complexity field is Medium, so the simple template)
- Template actually followed: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md (closing marker reads `sc:issue:create template=issue-feature-simple`)
- Score: 97/100 (grade A)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 20 | Body is built on the feature-simple template: same 11 headings in the same order, closing marker names the template. |
| D2 Required sections present | 30 | 30 | 11/11; missing: none. Required: Feature Summary, Problem Statement, User Story, Proposed Solution, Acceptance Criteria, Out of Scope, Components Affected, Related Issues/PRs, Priority, Fix approach, Test plan. |
| D3 Naming and order | 10 | 10 | No renamed headings, none out of order. |
| D4 Placeholders resolved | 15 | 12 | One leftover: the template's opening instruction comment ("/sc:issue feature template (simple). Copy to <D>/issue-body.md...") is still the first line of the body. Hidden when rendered, but it is the template's instruction text. All 11 sections hold real content, with no `Not known yet` and no `<...>` or `{{...}}` text. |
| D5 Required content rules | 15 | 15 | a ok (`## Priority`: "Medium: a planned feature, the Medium trigger in the Priority rule set."), b ok (every `## Acceptance Criteria` checkbox carries a `uv run pytest` or `make` command), c ok (`## Fix approach` lists ordered commands, Steps 1 to 3, files and `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`; `## Test plan` names commands), d ok (`## Related Issues/PRs` links #1267 with state OPEN and the overlap), e ok ([FEATURE] title prefix present). |
| D6 No unexplained extras | 10 | 10 | No extra top-level sections. The table, Status, Rollback and Drawback lines sit inside the template's own sections. |

#### Deviations
- First line of the body is the template's instruction comment, left in (D4 deduction).
- `## Fix approach`, "Commands, in order": the template says a medium feature runs /sc:brainstorm, then /sc:design, then /sc:workflow, then /sc:implement. The issue (Complexity Medium) starts at /sc:workflow and gives a reason: "Use the existing design rather than repeat brainstorm and design." Not scored, but a departure from the template's rule for this size.
- `## Fix approach` writes the commands as a numbered list, where the template has them inline after "Commands, in order:". Presentation only.
- `## Test plan`: "Tests to add or change" is a table of 10 test names, and "Regression gate" is a paragraph, not the template's bullets. Content is complete; the shape differs.
- `## Test plan`, third "How a reviewer verifies" item starts with "Assumption:" and is a checkbox about a later rehearsal in #1267, not a command that proves this work done. Not scored.

#### Notes
- Delete the opening instruction comment, keep the closing `sc:issue:create` marker, to reach 100.
- Consider stating in `## Fix approach` that brainstorm and design were skipped on purpose, as the template expects them for Medium size (the reason is already given in one clause).

</details>

<details><summary>#1275: Score: 100/100 (grade A)</summary>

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

#### Deviations
- `## Fix approach`: the template's `Steps, in order:` label and `- Step N:` bullets are replaced by a plain numbered list (`1.`, `2.`) with no label. Not a heading, so not scored.
- `## Related Issues`: #1162 is given with `State: Not known yet`, where the template asks for OPEN, CLOSED or MERGED. The template allows "Not known yet" for the section, so it is not deducted, but the state could have been looked up.
- `## Acceptance Criteria`: items 1 and 2 give no command in backticks (the template asks for one when it exists; the pytest command appears only in Test plan). Still checkable as written, so not deducted.
- `## Test plan`: the first item describes a failing static check as the regression witness rather than a failing test; reasonable here because the bug is a typing error.

#### Notes
- Nothing needs fixing to reach the template. If tidying, restore the `Steps, in order:` bullet form in Fix approach and fill in the state of #1162.

</details>

<details><summary>#1273: Score: 100/100 (grade A)</summary>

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

#### Deviations
- `## Fix approach` lists steps as a numbered list ("1." to "5.") where the template shows "- Step 1:" bullets; the content is the same, so no deduction.
- `## Related Issues` describes the #322 overlap in free words ("context supplied when helpers start") instead of one of the template's four overlap kinds (same file, constrains this work, parent, context only); it also cites an internal file `related-issues.md` as its source. Minor.
- `## Acceptance Criteria` items 1 to 3 give no proving command; the template says "when one exists", so this is allowed.
- `## Error Messages` has two code blocks (one quoted marker, one quoted instruction) where the template has one; the content is still exact error text, so no deduction.

#### Notes
- Nothing needs fixing to reach the template.
- Optionally, restate the #322 overlap as "context only" and drop the internal file reference.

</details>

<details><summary>#1272: Score: 98/100 (grade A)</summary>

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

#### Deviations
- Extra top-level section "## Evaluation requirement (set by the owner, 2026-12-10)" after "## Test plan", placed before the closing marker.
- An extra last Acceptance Criteria checkbox ("An eval report under `.dev/issues/1272/` ...") sits after a blank line and points to the extra section. It is inside a template section, so it is not scored separately.
- "## Components Affected" opens with a paragraph on codegraph state and tool availability before the tagged list. The template allows only the tagged list of paths. Not scored by the rubric.
- The leading HTML comment was replaced with a custom one (drafting note, tag legend). Not scored; the closing marker is intact.
- The extra section says "do three things" and then lists four items. Wording slip, not scored.

#### Notes
- To reach 100: move the "Evaluation requirement" content into Acceptance Criteria, Fix approach or Test plan, or file it as a separate issue or comment.
- Otherwise the issue follows the template closely; no other fix is needed.

</details>

<details><summary>#1271: Score: 95/100 (grade A)</summary>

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

#### Deviations
- Extra section `## Evaluation requirement (set by the owner, 2026-12-10)` sits between Test plan and the closing marker. The template has no such section. The last Acceptance Criteria checkbox (eval report under `.dev/issues/1271/`) also points at it, after a blank line that splits the list.
- D5(a): Priority reads `Medium:` with a one-line reason. Pass.
- D5(b): the Acceptance Criteria checkboxes are testable, and most carry a command (for example `uv run pytest tests/lifecycle/test_launch_paths.py`). Pass.
- D5(c): Fix approach has ordered steps, allowed files and the SC command chain (brainstorm, design, workflow, implement); Test plan names commands. Pass.
- D5(d): `## Related Issues/PRs` says `Not known yet` and then says no related issues were found. The body relies on issue 1263 (the expected-failure reference) and cites PR #1111, PR #977 and commit 49014b66e in the Evaluation section, but none appears as a #number link with state and overlap, as the template asks. Deducted because it is unclear whether this counts as "none".
- Section bodies are far longer than the template's one-to-three-sentence guidance (for example Proposed Solution and Components Affected); not scored, noted only.

#### Notes
- Move the Evaluation requirement into Fix approach or Test plan, or drop it from the body and keep it in a comment, to remove the extra section.
- List 1263, 1111 and 977 under Related Issues/PRs as #number links with state and how they overlap.

</details>

<details><summary>#1270: Score: 29/100 (grade F)</summary>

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

#### Deviations
- No template heading is used except a renamed summary (`## 1. What it is`); the body is a design summary, not the feature template.
- No `## Priority` section, so Urgent, High, Medium or Low is never stated.
- No `## Acceptance Criteria` checkboxes and no `## Test plan`; the only checks are the "four new tests" described in prose in `## 4` and `## 8`.
- No `## Fix approach` block (Status, Repo, Allowed files, Commands in order, Steps, Drawback, Rollback); the "one pull request of 16 files" is described in `## 1` without file paths.
- No `## Related Issues/PRs` section; related issues are listed as numbers in the final line without state or overlap.
- Template's closing marker `<!-- sc:issue:create template=issue-feature-simple -->` is absent (the check for it is not scored for `/sc:issue` templates, but it confirms the template was not used).
- Large amount of content outside the template (assumed answers, cuts, cross-piece disagreement tables).

#### Notes
- Rebuild the body on issue-feature-simple.md: keep the existing text as the Proposed Solution, move the section 5 questions into the body or a comment, and add Priority, Acceptance Criteria, Fix approach (with allowed files and commands) and Test plan first, since those are the missing pieces an implementer needs.
- Add the Related Issues/PRs section with #1268, #1276, #1267, #1269 and PR #1258 as links with state and overlap, and put the design URLs there.

</details>

<details><summary>#1269: Score: 18/100 (grade F)</summary>

- Title: [FEATURE] /sc:release skill: merge the tested staging commit, tag it and merge back (design done, build waits for pieces 1 and 2)
- Author: clayphi
- Expected template: /home/coder/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md (rule R1: title starts `[FEATURE]`; Complexity field is Medium, so the simple template)
- Template actually followed: none recognisable
- Score: 18/100 (grade F)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 0 | The body is a design summary for the owner (H1 "Summary for the owner: the release skill"). It is not built on the feature template or any other known template. |
| D2 Required sections present | 30 | 0 | 0/11; missing: Feature Summary, Problem Statement, User Story, Proposed Solution, Acceptance Criteria, Out of Scope, Components Affected, Related Issues/PRs, Priority, Fix approach, Test plan. "What it is" and "What it does, step by step" hold some summary and solution content, but I did not count them as renamed matches because they are not clearly the same content. |
| D3 Naming and order | 10 | 0 | None of the 8 body headings is a template heading (8 non-template headings at 2 points each is already past the 10 available). |
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>`, `{{...}}`, REQUIRED or empty section. This is full only because there are no template placeholders; the missing sections are scored in D2. |
| D5 Required content rules | 15 | 3 | a miss (no Priority line at all), b miss (no Acceptance Criteria, no checkboxes or testable commands), c miss (no Fix approach with ordered steps and files, no Test plan with commands), d miss (no Related Issues/PRs section; issue numbers 1268, 1276, 1267, 1270 and PRs 1229, 1248 appear only inline, and the last line gives a build order), e ok (`[FEATURE]` prefix present) |
| D6 No unexplained extras | 10 | 0 | Extra top-level blocks: H1 "Summary for the owner", "What it needs", "What was cut, and why", "Where this design disagrees with piece 2", "Handoff to post-release", "Not checked", the Q1 to Q11 assumptions table, and the trailing link block after the horizontal rule. That is well over the 5 needed to reach 0. |

#### Deviations
- The body is a free-form owner summary, not the 11-heading feature template; no template heading appears anywhere.
- There is no `## Priority` line, so the Priority rule (exactly one of Urgent, High, Medium, Low plus a reason) cannot be met.
- There is no `## Acceptance Criteria`; the nearest content is the 8-step description under "What it does, step by step", which has no checkboxes or proving commands.
- There is no `## Fix approach` or `## Test plan`; the body names pieces and pull requests (page and test, skill and registration, PR C) but not ordered steps with allowed files and SC commands.
- The end-of-template marker `<!-- sc:issue:create template=issue-feature-simple -->` is absent (not scored for `/sc:issue` templates, noted for context).
- The body says "Not checked" as a section, which is useful content but is not a template section.

#### Notes
- Rebuild the body on issue-feature-simple.md: keep the existing text as source, move the 8 steps into Proposed Solution, turn the "What it needs" and build-order lines into Related Issues/PRs, and add Priority, Acceptance Criteria, Fix approach and Test plan.
- The design details (cuts, assumed answers table, piece 2 mismatches) are better kept in the linked `.dev/designs/20261210-release/design.md` than in the issue body.

</details>

<!-- sc:issue:create template=issue-bug-simple -->
