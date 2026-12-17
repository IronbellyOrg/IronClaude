# Feature templates: cross-refactor proposal

Written 2026-11-27 by the FEATURE agent. ROOT = /home/coder/workspaces/worktrees/IronClaude/Coordinator. Brief: ROOT/.dev/reviews/issue-draft-contract-20261127/templates/refactor/00-brief.md. Read-only except this file. Tags: VERIFIED (I read the line or ran the command, named in the claim), INFERRED (reasoned from verified facts), UNVERIFIED (not checked).

Sections, in the brief's order: 1 comparison, 2 refactors to the old feature templates, 3 refactors to the new templates, 4 requirements audit (written first, placed here as section 4), 5 risks and open questions.

## 1. Side-by-side comparison

Old pair: ROOT/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md (2,210 characters, 11 headings) and issue-feature-complex.md (3,183 characters, 19 headings; the 8 extra sections sit between Related Issues/PRs and Priority). New family: ROOT/.dev/reviews/issue-draft-contract-20261127/templates/T0-skeleton.md (T0, "Full", 26,152 characters), T1-standard.md (T1, 4,519) and T2-lite.md (T2, 1,077). Character counts VERIFIED with `wc -m`. In the table "old" means the feature pair; "stronger / equal / weaker" says how the old section compares with the closest new element.

| # | Old section (pair) | What it asks | Closest new element | Old is | Why |
|---|---|---|---|---|---|
| 1 | Feature Summary (both) | One or two sentences: what the feature adds | TL;DR (T0:24, T1:5, T2:3) | weaker | The new TL;DR also asks what **the reader must do** and what is built or not changing. The old one names no ask. (VERIFIED, both files read) |
| 2 | Problem Statement (both) | The problem and who has it | TL;DR "what is wrong or needed"; T0 Risk row (T0:30); T0 "What was tried" 3 to 4 | equal | The old section is the only place that asks **who has the problem**. The new family explains the problem in more depth (root causes, mechanism) but only for a defect: T0:132-138 is written for a bug. |
| 3 | User Story (both) | As a role, I want X, so that Y | none | old only | No new template has a role, capability or benefit line. T0's goals (T0:104-106) and TL;DR are the nearest. |
| 4 | Proposed Solution (both) | How the feature should work | "Proposed" (T1:36), PROPOSED bullet (T0:144), Drawbacks (T0:147), Rollback (T0:150), Rejected (T0:143) | weaker | The new bullet carries a size, a drawback and a rollback; the old section is one free-text line. |
| 5 | Acceptance Criteria (both) | A checkbox per observable condition | Done when (T1:46-48, T2:16, T0:215-236) | weaker | New criteria must carry a runnable command, and T0 layers them L1 to L6. The old one has no command. (This is also what the claim's `spec-route` rule needs: refs/claim.md:61 says a design route needs "a stated acceptance criterion".) |
| 6 | Out of Scope (both) | What the feature does not cover | Non-goals N1 (T1:24, T0:104-106), "Out of scope (file separately)" (T0:251-253), Forbidden list (T0:274-280, T1:58-63) | weaker | The new family adds a forbidden list for agents (files, commands, sessions). The old section is only about the feature's own scope. |
| 7 | Components Affected, from `/sc:analyze` (both) | Files, commands, skills or modules found by the codebase pass, each with a path | "Relevant files" A (T0:162-166), Allowed files and diff-size guardrail (T0:112, T1:40), Fact register (T0:114-118) | weaker, one point stronger | New: allowed files, size limit, pinning tests, re-check command per fact. Old: the one explicit tie to the codebase pass (`/sc:analyze`), which no new template names. |
| 8 | Related Issues/PRs (both) | Related or duplicate issues as #number links | T0 section E (T0:185-203: grouped by relationship type, state read on a date), T1 bullet (T1:42) | weaker | New: state (OPEN, CLOSED, MERGED) and how it overlaps. The old section has no state. Its input (scout.md possible duplicates) already carries state: refs/create.md:20 requests `number,title,state,url`. |
| 9 | Success Metrics (complex) | How success is measured after release | none | old only | Nothing in T0 to T2 measures success after release. |
| 10 | Architecture Impact (complex) | Components, interfaces or data flows that change | T0 G "Broader implications" (T0:211-213, optional); T0 A (files) | equal | T0 G is free text. For a feature nothing in the new family asks for data-flow or interface changes by name. |
| 11 | Dependencies (complex) | Work, tools or decisions needed first | Decision "Needs first" column (T0:46-48), T0 E "Constrains this work" (T0:189) | equal | The new family covers decision-to-decision dependencies well but has no field for tools or work a feature needs first. |
| 12 | Documentation Needs (complex) | Documents to add or update | none (a docs file would sit in "Allowed files") | old only | No new element asks for documentation. |
| 13 | Alternatives Considered (complex) | Other approaches and why not chosen | Options table with For and Against, Pick (T0:335-342), "Rejected" (T1:35, T0:143) | weaker | New options carry reasons for and against, reversibility and an explicit pick marked as a suggestion. |
| 14 | Impact Analysis: Blast Radius, Integration Impact (complex) | Who or what is affected; which commands, skills, agents or pipelines must change too | Card "Affected" and "Effects" (T0:324, T0:346); "tests that pin them" in T0 A (T0:166); T0 E (T0:185-203) | equal | T0 covers it spread over several places. T1 and T2 cover it nowhere: only "Allowed files". |
| 15 | Risks & Mitigation (complex) | Each risk with its mitigation | T0 Risk row (T0:30), Drawbacks (T0:147-148), Rollback (T0:150), Hazards (T0:282-284) | equal | Old pairs each risk with a mitigation. New lists drawbacks without mitigations but adds a rollback and hazards. |
| 16 | Effort Estimate (hours) and Complexity (complex) | A number of hours; simple, medium or complex with a reason | none (T0 asks only a size "in changed lines", T0:112) | old only | None of T0 to T2 has hours or a complexity. Caution: Complexity is also set as a GitHub issue field from `--depth` (refs/labels.md:28-36), so the body copy can disagree with the field. |
| 17 | Priority (both) | One of Urgent, High, Medium, Low plus the trigger it meets | none | old only | No new template has a priority. The rule set is defined once at refs/create.md:73-82. |
| 18 | Fix approach (both) | Repo, base branch, SC commands in order, ordered steps with the files they touch | "Proposed" (T1:36), PROPOSED (T0:144), L6 pull request step (T0:228) | weaker, in one point stronger | The old section is the only ordered, executable plan with commands. The new family's guardrails (allowed files, size, stop-and-ask, rollback) are absent from it. |
| 19 | Test plan (both) | Tests to add or change, regression gate, how a reviewer verifies | Layered Done when L1 to L5 (T0:219-228), check (4) new tests with a paired negative test (T0:236), T1:47 | weaker | New: a command per layer, a paired negative test, a hygiene check on the staged files. The old section names no command. |
| 20 | Header comment (both) | Fill rules: copy to `<D>/issue-body.md`, keep every heading, "Not known yet", the plan-section exception | T0 FILL GUIDE (T0:3-11), T1 header (T1:1), T2 header (T2:1) | weaker | New rules add REQUIRED or OPTIONAL per part, the tag rule, plain English, a posting rule. |
| 21 | Closing marker line (both) | `<!-- sc:issue:create template=<stem> -->` | T1:69 `template=issue-standard`, T2:21 `template=issue-lite`; **T0 has none** | equal | T0 ends with a provenance comment (T0:298) but no `sc:issue:create` marker. (VERIFIED by reading T0:296-300.) |

### New elements the old feature pair lacks

(Each VERIFIED by reading the new templates.)

1. A split into a person's block `[HUMAN]` and an agent's record `[AGENT]` with a precedence rule on conflict (T0:17, T1:19).
2. Decisions as first-class items: an index with reply codes, options with for and against, the agent's pick marked as a suggestion, a status, and "moot unless" dependencies (T0:42-50, T1:7-11, T2:5-7).
3. An authority label on each premise; only Owner answer, ruling and direction may be called decided (T0:55, T1:7).
4. Claims tagged VERIFIED, INFERRED or UNVERIFIED, each fact with an ID, a read-only re-check command and a stable or volatile kind (T0:114-118, T1:26-30).
5. Explicit goals and non-goals with IDs (G1, N1) and a preflight, plus stop-and-ask triggers (T0:104-110, T1:21-24, T1:58-63).
6. Scope guardrails: allowed files, a diff-size limit, a forbidden list (T0:112, T0:274-280, T1:40).
7. A "Not verified" list and a "Pick-up note" with a "You are coming in blind" opening (T0:255-288, T1:50-65).
8. Drawbacks and a rollback (T0:147-150, T1:36).
9. A checklist the owner applies to an agent's answer (T0:69-75).
10. Decoration for a reader coming in cold: TL;DR alert, status table, mermaid diagram, assumed-versus-true table, glossary (T0 only).
11. Layered, command-bearing Done when with a pull-request step through `/sc:pr-submit --monitor 3` (T0:219-228, T1:46-48).
12. The unknown-part phrase `N/A: <reason>` instead of "Not known yet" (T0:5, T1:1).

### What the new family lacks for a feature (the reverse list)

User story (row 3), who has the problem (row 2), success metrics (row 9), documentation needs (row 12), effort and complexity (row 16), priority (row 17), an ordered fix plan with the SC commands (row 18), the tie to the `/sc:analyze` codebase pass (row 7), and the hidden create marker in T0 (row 21). T0's headline sections are also written for a defect: the TL;DR asks "what went wrong" (T0:24), the diagram is "what happened and where it went wrong" (T0:35), and sections 3 and 4 of "What was tried" are "the verified mechanism" and "Root causes" (T0:132-138).

## 2. Proposed refactors to the OLD feature templates

### 2.1 Rule I followed, and the one thing I do not propose

I change **placeholder text and header-comment text only**. Every heading name, the heading order, the last three headings, the closing marker line, "Not known yet" in the intake sections, the Priority words and the absence of the word "clickup" stay exactly as they are (requirements R1, R2, R4, R5, R6, R7 in section 4). With that rule no test file, no agent file and no heading table changes (R1, R8, R9). I checked it by running the repo's own functions on both proposed files (`headings`, `plan_section_problems`, `last_nonempty_line`, the "clickup" ban): all four conditions held for both templates (VERIFIED; the command and its output are in section 5, item 1).

**Not proposed: a `## Decisions` or `## Pick-up note` heading in the old templates.** `/sc:issue --create` has one question channel, "one question for a supported contradiction", and posts directly with no preview (SKILL.md:76; refs/create.md:84-86). A decision index with reply codes would be a second, parallel question channel that nothing reads, and it would need the heading lists in `tests/skills/test_issue_protocol.py:72-96` and the design table at `docs/designs/sc-issue-command.md:285-286` rewritten for all four templates (R1, R19). The claim wave already writes the pick-up material the new family puts in the body (`issue-summary.md`, `next-steps.md`, the launch prompt: SKILL.md:88-92). The old templates keep their one authority label, "Assumption:" in `draft-notes.md` (refs/create.md:71), which maps to the new family's "Agent-accepted default".

### 2.2 The changes, one row each

"Adopts" names the element of T0, T1 or T2. "Also changes" lists every test, skill, agent or doc line that would have to change with it. Where it says "nothing" I searched for a pin (R8, R9) and found none.

| # | Template and section | Before | After | Adopts | Evidence | Also changes |
|---|---|---|---|---|---|---|
| C1 | both, header comment | Fill rules only (S:1) | Adds: tag each codebase-pass fact VERIFIED or INFERRED, never write that something was decided unless the user's description says so | Tags (T1:19, T0:3-11); authority rule "only Owner answer, ruling and direction may be called decided" (T1:7) | T1:19 and T0:55; the new family exists because agents state unchecked facts (brief, objective 3) | Nothing (R8). Optional: one sentence in `refs/create.md` near `:57` so the rule has a home; it is not needed for the tests. |
| C2 | both, Feature Summary | "One or two sentences: what the feature adds" | "One to three plain sentences: what the feature adds, who needs it, and what the reader is asked to do (in bold)" | TL;DR with the reader's ask (T1:5, T2:3) | Comparison row 1 | Nothing |
| C3 | both, Acceptance Criteria | An observable condition, or "Not known yet" | "An observable condition ..., then the command that shows it in backticks when one exists, or 'Not known yet'" | Done when with a proving command (T1:46, T2:16, T0:223-228) | Comparison row 5. It also supports the claim's spec-route rule (refs/claim.md:61), which needs a stated, checkable criterion | Nothing |
| C4 | both, Out of Scope | What the feature does not cover | Adds: one line each, plus any file, command or session an agent must not touch | Non-goals and Forbidden list (T1:24,58-63; T0:274-280) | Comparison row 6 | Nothing |
| C5 | both, Components Affected | Each with a path | Each with a path and a VERIFIED or INFERRED tag | Fact register tag (T1:26-30) | Comparison row 7. The worker already reads these files in the `/sc:analyze` pass (issue-worker-t*.md:24), so the tag costs one word per item | Nothing |
| C6 | both, Related Issues/PRs | #number links | #number links, each with state (OPEN, CLOSED, MERGED) and how it overlaps (same file, constrains this work, parent, context only) | T0 section E (T0:185-203), T1:42 | The input already has state: refs/create.md:20 searches with `--json number,title,state,url` | Nothing |
| C7 | both, Fix approach | Repo and base; commands; steps | Adds two paragraphs: **Allowed files** with a diff-size limit and one stop-and-ask sentence (before Commands), and **Drawback** plus **Rollback** (after the steps) | Guardrails (T0:112, T1:40), stop-and-ask (T0:110, T1:61), drawbacks and rollback (T0:147-150, T1:36) | The plan sections are the only ones a worker must fill (never "Not known yet"), so scope guardrails belong there and cannot be skipped | `refs/create.md:68` (the rule for Fix approach) gets the same additions, so template and rule stay one source. Do **not** touch `:65` (pinned verbatim: R3). |
| C8 | both, Test plan | Tests; regression gate; how a reviewer verifies | Adds: a paired negative test for new behaviour; each gate item as a command; the staged-files check `git diff --cached --name-only` | Done when L1 to L5 (T0:219-228), check (4) (T0:236), T1:47 | Comparison row 19 | `refs/create.md:69` gets the same additions |
| C9 | complex, Success Metrics | How success is measured | Each metric with the command or query that reads it | Re-check command (T0:114-118) | A metric nobody can read is not a metric | Nothing |
| C10 | complex, Dependencies | Other work, tools or decisions | Each with its state and the date read | T0 section E (T0:185-203); "volatile" kind (T0:118) | State changes within hours | Nothing |
| C11 | complex, Documentation Needs | Documents to add or update | Each with its path | Allowed files (T0:112) | Comparison row 12 | Nothing |
| C12 | complex, Alternatives Considered | Other approaches and why not | Each with one reason for and one against; says which is recommended and that the pick is a suggestion, not a decision | Options with For and Against and "Pick (agents')" (T0:335-342) | Comparison row 13 | Nothing |
| C13 | complex, Impact Analysis, Integration Impact | Commands, skills, agents or pipelines that must change | Adds "or tests" | "tests that pin them" (T0:166) | The tests are what break first (R1, R2) | Nothing |

Every row except C7 and C8 edits one placeholder line inside the template; none edits `refs/create.md`, `SKILL.md`, an agent or a test. After editing the template files run `make sync-dev` then `make verify-sync` (R20).

### 2.3 The smaller option (ponytail)

C1 to C13 grow the simple template by 1,064 characters (+48%) and the complex one by 1,314 (+41%). S-findings (the file that derived the old simple templates) warns that a tier must be fillable by the agent that fills it and that a placeholder is one line (S-findings rules 4 and 8, `ROOT/.dev/reviews/issue-draft-contract-20261127/templates/S-findings.md:147,151`). If that is too much for the quick-depth worker (T3 runs at `effort: low`, R9), keep only **C3 (a command per acceptance criterion), C7 (allowed files, drawback, rollback) and C8 (paired negative test)**: they are the three that change what an agent does, not only what it reports. I did not measure that subset's size.

### 2.4 The proposed text

The full text of each changed file follows. Files: ROOT/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md and issue-feature-complex.md.

Character counts (VERIFIED with `wc -m`): simple 2,210 before, 3,274 after (+1,064); complex 3,183 before, 4,497 after (+1,314).

Text for the two `refs/create.md` lines (C7 and C8), the only non-template change:

````markdown
- **Fix approach**: the ordered steps to do the work; for each step the files or components it touches (taken from the `/sc:analyze` pass); the SC commands or skills to run in order (for example `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`); the repo and the base branch; the allowed files with a diff-size limit and one stop-and-ask sentence; and one line each for the drawback and the rollback.
- **Test plan**: the tests to add or change (new behaviour with a paired negative test), the regression gate (the full suite, lint and sync checks, each as a command), and how a reviewer verifies the result (including the staged-files check).
````

#### issue-feature-simple.md (proposed)

````markdown
<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it) or INFERRED (reasoned from verified facts); never write that something was decided unless the user's description says so. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

<One to three plain sentences: what the feature adds, who needs it, and what the reader is asked to do (in bold). Write "Not known yet" when nothing is known.>

## Problem Statement

<The problem this feature solves and who has it, or "Not known yet">

## User Story

As a <role>, I want <capability>, so that <benefit>. Write "Not known yet" when nothing is known.

## Proposed Solution

<How the feature should work, or "Not known yet">

## Acceptance Criteria

- [ ] <An observable condition that proves the feature works, then the command that shows it in backticks when one exists, or "Not known yet">

## Out of Scope

<What this feature deliberately does not cover, one line each, plus any file, command or session an agent must not touch, or "Not known yet">

## Components Affected (from `/sc:analyze`)

<Files, commands, skills or modules the codebase pass found, each with a path and a VERIFIED or INFERRED tag, or "Not known yet">

## Related Issues/PRs

<Related or possibly duplicate issues and pull requests as #number links, each with its state (OPEN, CLOSED or MERGED) and how it overlaps (same file, constrains this work, parent, or context only), or "Not known yet">

## Priority

<Exactly one of Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger of the rule it follows in the Priority rule set of the skill (refs/create.md). Never blank.>

## Fix approach

Repo: <owner/repo>. Base branch: <branch>.

Allowed files: <exact repo-relative paths the change may touch>. Keep the diff under <n> changed lines. Stop and ask the owner when a diff would leave the allowed files or a test that pins existing wording must change.

Commands, in order: <the SC commands or skills to run, for example /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.

Steps, in order:

- Step 1: <what to do, and the files or components it touches (from /sc:analyze)>
- Step 2: <the next step, with the files or components it touches>

Drawback: <one sentence: what the change costs or leaves open>. Rollback: <how to undo it>.

## Test plan

- Tests to add or change: <test files and test names, with a paired negative test that fails when the new behaviour breaks, or the manual check when no automated test fits>
- Regression gate: <the full test suite, lint and sync checks that must pass, each as a command>
- How a reviewer verifies: <the commands to run and what a pass looks like, including `git diff --cached --name-only` to show that only the allowed files changed>

<!-- sc:issue:create template=issue-feature-simple -->
````

#### issue-feature-complex.md (proposed)

````markdown
<!-- /sc:issue feature template (complex). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it) or INFERRED (reasoned from verified facts); never write that something was decided unless the user's description says so. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

<One to three plain sentences: what the feature adds, who needs it, and what the reader is asked to do (in bold). Write "Not known yet" when nothing is known.>

## Problem Statement

<The problem this feature solves and who has it, or "Not known yet">

## User Story

As a <role>, I want <capability>, so that <benefit>. Write "Not known yet" when nothing is known.

## Proposed Solution

<How the feature should work, or "Not known yet">

## Acceptance Criteria

- [ ] <An observable condition that proves the feature works, then the command that shows it in backticks when one exists, or "Not known yet">

## Out of Scope

<What this feature deliberately does not cover, one line each, plus any file, command or session an agent must not touch, or "Not known yet">

## Components Affected (from `/sc:analyze`)

<Files, commands, skills or modules the codebase pass found, each with a path and a VERIFIED or INFERRED tag, or "Not known yet">

## Related Issues/PRs

<Related or possibly duplicate issues and pull requests as #number links, each with its state (OPEN, CLOSED or MERGED) and how it overlaps (same file, constrains this work, parent, or context only), or "Not known yet">

## Success Metrics

<How success is measured after release, each metric with the command or query that reads it, or "Not known yet">

## Architecture Impact

<Components, interfaces or data flows that change, or "Not known yet">

## Dependencies

<Other work, tools or decisions this feature needs first, each with its state (OPEN, CLOSED or MERGED) and the date you read it, or "Not known yet">

## Documentation Needs

<User and developer documents to add or update, each with its path, or "Not known yet">

## Alternatives Considered

<Other approaches, each with one reason for and one reason against; say which one you recommend and that the pick is a suggestion, not a decision. Or "Not known yet">

## Impact Analysis (Blast Radius, Integration Impact)

- Blast Radius: <who or what the change can affect, or "Not known yet">
- Integration Impact: <commands, skills, agents, pipelines or tests that must change with it, or "Not known yet">

## Risks & Mitigation

<Each risk with its mitigation, or "Not known yet">

## Effort Estimate (hours) and Complexity

- Effort Estimate (hours): <a number of hours, or "Not known yet">
- Complexity: <simple | medium | complex, with a one-line reason, or "Not known yet">

## Priority

<Exactly one of Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger of the rule it follows in the Priority rule set of the skill (refs/create.md). Never blank.>

## Fix approach

Repo: <owner/repo>. Base branch: <branch>.

Allowed files: <exact repo-relative paths the change may touch>. Keep the diff under <n> changed lines. Stop and ask the owner when a diff would leave the allowed files or a test that pins existing wording must change.

Commands, in order: <the SC commands or skills to run, for example /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.

Steps, in order:

- Step 1: <what to do, and the files or components it touches (from /sc:analyze)>
- Step 2: <the next step, with the files or components it touches>

Drawback: <one sentence: what the change costs or leaves open>. Rollback: <how to undo it>.

## Test plan

- Tests to add or change: <test files and test names, with a paired negative test that fails when the new behaviour breaks, or the manual check when no automated test fits>
- Regression gate: <the full test suite, lint and sync checks that must pass, each as a command>
- How a reviewer verifies: <the commands to run and what a pass looks like, including `git diff --cached --name-only` to show that only the allowed files changed>

<!-- sc:issue:create template=issue-feature-complex -->
````

## 3. Proposed refactors to the NEW templates (T0, T1, T2)

### 3.1 What the old feature pair does that the new family should learn

Source of each point: the comparison in section 1 (rows named) and the requirements audit in section 4 (R-numbers).

| # | Change | Where | Adopts from the old pair | Why it matters for a feature | Also changes |
|---|---|---|---|---|---|
| N1 | A **Priority** line: Urgent, High, Medium or Low plus a one-line reason naming the trigger, pointing at the one rule set (`refs/create.md:75-80`) instead of copying it | T0 Metadata; T1 after the TL;DR; T2 after the TL;DR | `## Priority` and its rule set (comparison row 17; R6) | A backlog with no priority cannot be ordered. A pointer keeps one source. | Nothing in tests. T1 and T2 become core files (installer list `install_core.py:23-24`) that point at an installed skill path; the line names both the installed and the project copy (dual-surface rule, project CLAUDE.md) |
| N2 | An ordered **Plan**: steps with the files each touches, then the SC commands in order, labelled "a proposal until the owner answers" | T0 "What was tried" section 5 (after PROPOSED); T1 "What was tried" (after Proposed) | `## Fix approach` (row 18) | The new family has no executable plan, only a one-line proposal and a Done-when list. | Resolves a conflict explicitly: the old family says "the plan is written, whoever picks it up only executes" (refs/create.md:63); the new says "change no file until the owner answers" (T0:259, T1:52). The label "a proposal until the owner answers" keeps the second rule true. |
| N3 | **Size in hours** with the Simple, Medium, Complex bands (up to 4 hours in one area; over 4 up to 16; over 16 or more than one subsystem) | T0 Metadata ("Effort and complexity"); T1 "Proposed" bullet | `## Effort Estimate (hours) and Complexity` (row 16) and the rubric of refs/claim.md:66 and design D5 (`docs/designs/sc-issue-command.md:451`) | A feature's cost drives whether it is picked up now. T1 and T2 carry nothing but "its size" in T1:36. | Complexity is also a GitHub issue field set from `--depth` (R7). For an issue filed by rule 10 (no `/sc:issue`) no field is set, so the body line is the only record. |
| N4 | **Who needs it**: one TL;DR clause in T1 and T2; one table row in T0 ("As a role, I want ..., so that ...") | T0 opening table; T1 and T2 TL;DR | `## User Story`, `## Problem Statement` (rows 2, 3) | A feature without a stated user cannot be judged. T0's TL;DR and diagram are worded for a defect (T0:24, T0:35); I added "or for a feature what is needed and who needs it". | Nothing |
| N5 | **Success measure** and **documentation** checks | T0 Metadata and Part A check list items (8) and (9) | `## Success Metrics`, `## Documentation Needs` (rows 9, 12) | The only post-release or documentation requirement in the family would otherwise be missing for features. Not added to T1 or T2: too long for them. | Nothing |
| N6 | The **create marker** `<!-- sc:issue:create template=issue-full -->` at the end of the T0 body, and a **cards-comment marker** `<!-- sc:issue:decision-cards -->` at the end of the T0 comment | T0 end of PART 1 and end of PART 2 | The closing marker (row 21; R4) and the marker convention of every posted comment: `/sc:issue` "posts or edits by marker" (SKILL.md:90) so a re-run edits in place instead of adding a duplicate (design D18, `docs/designs/sc-issue-command.md:464`) | T1 and T2 already have a marker, T0 does not (T1:69, T2:21). Without a marker on the cards comment, an automatic edit cannot find it. | Nothing reads the new cards marker today (R4: only tests read `sc:issue:create`). If T0 is stored under `skills/sc-issue-protocol/templates/` it needs a SKILL.md row (R11) and an entry in `POSTED_MARKERS` (`tests/skills/test_issue_protocol.py:103-108`); the cards marker would also need one if the comment is a template file. |
| N7 | A **"never N/A"** list and the bridge from "Not known yet" to `N/A: <reason>` | T0 FILL GUIDE item 9; T1 and T2 header comments | The old rule: the plan sections are never "Not known yet" (R2, R5) | Without it a filler can write `N/A: no priority` or `N/A: no steps` and the issue arrives with no plan. The bridge sentence says what the old phrase becomes: `N/A: not known: <what was searched>`, so a reason is always recorded. | See section 5, item 2 |
| N8 | **Paired negative test** in T1's second Done-when checkbox | T1 Done when | `## Test plan` (row 19), T0 check (4) (T0:236) | T1 is the tier for code work; its Done when had only "tests pass" (T1:47). | Nothing |
| N9 | T1 Related issues: types spelled out (same file, constrains this work, parent, context only) | T1 Relevant files | The typed Related Issues of the old pair after change C6, and T0 section E (T0:185-203) | T1:42 already asks state and overlap; the types make the answer comparable. | Nothing |

**Considered and not adopted.** A full user-story sentence in T2 (too long for Lite); Success Metrics, Documentation and Architecture Impact headings in T1 (T0 section G and the allowed-files line cover them); mode label, issue type and Complexity field (these are set by the orchestrator from flags and depth, refs/labels.md:9-36, not by the body; T0 keeps its "Suggested label" in Metadata, T0:102); a "create-review" comment for the new family (the old one reports a disagreement between the user's `--mode` and `--type` and a worker's choice, `templates/create-review-comment.md:3-9`; the new family has no such flags, and the cards comment is the closest analog, covered by N6).

### 3.2 Sizes and what each file change touches

Character counts VERIFIED with `wc -m` on the proposed files in /tmp/feat-refactor:

| File | Before | After | Change |
|---|---|---|---|
| T0-skeleton.md | 26,152 | 27,744 | +1,592 |
| T1-standard.md | 4,519 | 5,528 | +1,009 |
| T2-lite.md | 1,077 | 1,339 | +262 |

- **T2 as ISSUE-BACKLOG.md:** `S-mapping.md:95` says no test edit is needed for the current Lite. My proposed T2 keeps the four headings, adds no line that starts with `#`, and no "execution key" or "clickup" (VERIFIED: ran a copy of the pin logic from `tests/cli/test_issue_body_templates.py:39-54` on it; I did not run pytest). Pins the T2 text must keep: the four `## ` headings (R18).
- **T1:** `S-mapping.md:102` records that T1 as written fails two pinned checks if it replaces ISSUE-BACKLOG.md; my T1 changes do not change that result and are not about it. T1 is a new file, so R11 (a SKILL.md row if it lives in the skill's `templates/`) or the installer list applies; both are the five open decisions of issue 921, not mine.
- **T0:** a new file. No test exists for it. Its markers (N6) are the only elements a future test would pin.

### 3.3 The proposed text

Edits to T0 are exact find-and-replace hunks applied by a script to a copy in /tmp (each find string occurs exactly once; the script asserts it), so the full file below is the current T0-skeleton.md with those hunks and nothing else. Marked hunks, in file order: FILL GUIDE item 9 (N7); TL;DR wording (N4); "Who needs it" row (N4); Metadata gains Priority, Effort and complexity, Success measure (N1, N3, N5); PLAN bullet (N2); check list items (8) and (9) (N5); body marker (N6); cards-comment marker (N6).

#### T0-skeleton.md (proposed, full)

````markdown
# T0 skeleton: issue body and decision-cards comment

**FILL GUIDE (read first; delete this guide and every guidance sentence before posting)**
1. Copy PART 1 into the issue body and PART 2 into the first comment. Replace every `{{...}}` token with the case content. Keep every heading, table column, tag, alert and hidden comment marker exactly as written.
2. Each section and token is marked REQUIRED or OPTIONAL inside its `{{...}}`. When a block has nothing to say, keep the block and write `N/A: <reason>`. Never guess, never delete the block.
3. `{{repeat for each ...}}` means copy that row, card or item once per case item. Keep IDs (F1, D1, S1, C1) stable and in order.
4. Size limits: a GitHub issue body is at most 65,536 characters, and so is each comment. The filed example was 49,835 (body) and 14,006 (comment).
5. The body links the cards comment by its heading, so the comment must start with exactly `## 🗳️ Decision cards D1 to D{{N}}`.
6. Nothing is posted to GitHub without the owner's typed go in chat.
7. Plain English, no em dashes, every code or label explained where it first appears. Only Owner answer, Owner ruling and Owner direction may be called "decided".
8. Every fact gets an ID, a recheck command and a Kind (stable or volatile); every claim is tagged VERIFIED, INFERRED or UNVERIFIED.
9. The fixed phrase for an unknown part is `N/A: <reason>`. Where the older `/sc:issue` templates write "Not known yet", write `N/A: not known: <what was searched>`. Never write N/A in Priority, in the PROPOSED and PLAN bullets or in the Done-when checks: they are always filled, and a gap there is a labelled assumption.

---

# PART 1: ISSUE BODY SKELETON

<!-- [HUMAN] START. Summary for a person coming in cold. If it disagrees with the [AGENT] record below, the [AGENT] record wins, except: about a decision (options, labels, class, state) the card in the first comment wins; about the value of a fact (F1 to F{{last fact number}}) the fact register wins. -->

---

## 👤 [HUMAN]

> [!IMPORTANT]
> ⚡ **TL;DR.** {{REQUIRED. 3 to 4 sentences in plain English: what went wrong, or for a feature what is needed and who needs it (bold the two or three key terms), **what the reader is asked to do** (bold), what is built so far, and what is not changing.}}

| | |
|---|---|
| 🎫 **Case** | {{REQUIRED. Link to the issue or item this is about, with its title in quotes}} |
| 🚀 **Its session** | {{OPTIONAL. Launch date and time, how it ended, what the watcher saved. If no session exists: N/A: no session}} |
| 🔴 **Risk** | {{REQUIRED. The worst thing that can happen if the reader does nothing or guesses wrong, and why current tools would not show it}} |
| 🛠️ **Fix** | {{REQUIRED. One of: Designed, not built / Built, not merged / Merged / N/A: no fix proposed}} |
| 👥 **Who needs it** | {{OPTIONAL. For a feature: As a <role>, I want <capability>, so that <benefit>. Otherwise: N/A: not a feature}} |

```mermaid
flowchart LR
    {{REQUIRED. 4 to 8 nodes, left to right: what happened and where it went wrong. One emoji per node (👤 person, 🤖 agent, ⚠️ warning, ❌ failure, ✅ true source, 📄 file). Use a dotted arrow (-. "label" .->) for where the true values live. If no flow applies, keep one node: A["N/A: no flow to show"]}}
```

| | ❌ Assumed | ✅ True |
|---|---|---|
| {{repeat for each wrong-versus-true pair: **bold name of the thing**}} | {{what was wrongly assumed}} | {{what is true, with the reason in a few words}} |

### 🗳️ Decisions: 🟡 {{n}} open, ✅ {{n}} answered (answer in chat; no file needed)

**None is decided.** Every card stays `OPEN` until you answer in chat, and every "pick" is the AI agents' suggestion, not yours. 📎 The {{N}} cards are in the **first comment on this issue**, headed "🗳️ Decision cards D1 to D{{N}}"; agents must read it before answering. Answer one card per message by its code (for example `D{{k}}-a`); a message naming several cards is recorded only for those named. Silence changes nothing. Suggested order: {{REQUIRED if more than one card. One sentence on which card first and which cards depend on which. Single card: N/A: one card}}. When a card is answered, update the heading counts, this index and the settled table.

| ID | The question, in plain English | Status | Needs first | Reply with |
|---|---|---|---|---|
| **D{{n}}** | {{repeat for each card: the question in one plain sentence}} | {{🟡 OPEN, awaiting you (add "moot unless <condition>" when it depends on another card)}} | {{card ID, or "nothing"}} | {{one code per option, for example `D1-a` `D1-b` `D1-c`}} |

🅿️ **Parked, not asked here** (owner-only; an agent may only recommend): {{OPTIONAL. repeat for each parked item: **C<n>** <what the owner would decide>. If none: N/A: nothing parked}}

<details>
<summary>🏷️ Labels and classes: what they mean</summary>

Each premise carries one authority label. **Only these may be reported as "decided":** *Owner answer* (you answered that exact question), *Owner ruling* (you settled a disputed rule), *Owner direction* (you stated a goal; for that goal only). **Never:** *Agent-accepted default* (a reversible default agents picked), *Agent triage* (an agent narrowed, deferred or moved work), *Inference* (reasoned from facts), *Unverified* (nobody checked; never build on it). Class: **Open** needs your answer; **Decided** you answered; **Locked in** follows from a decision of yours; **Moved** another issue owns it. `N/A: reason` means the source holds nothing for that field; it is never a guess.

</details>

<details>
<summary>✅ Already settled: {{n}} decided by you, {{n}} locked (provisional), {{n}} not yet your decision, {{n}} fact. Open to see who decided what.</summary>

| ID | What is settled | Class | Label | Your words found? | What was checked |
|---|---|---|---|---|---|
| S{{n}} | {{repeat for each premise, S1 upward: one plain sentence}} | {{✅ DECIDED / 🔗 LOCKED by S<n> (provisional) / 🟡 OPEN / 🟡 OPEN (default you can lift) / N/A: a fact}} | {{Owner ruling / Owner answer / Owner direction / Agent-accepted default / Agent triage / Inference / Unverified / N/A}} | {{Yes: <date>, <full path>, <row or line>; or Not found; or Partly: <what is covered>}} | {{what was actually read or run, and what was not}} |

</details>


### ✅ Check an agent's answer

- [ ] {{REQUIRED. repeat for each check: a yes-or-no test the owner can apply to an agent's reply (3 to 6 items)}}
- [ ] Edits nothing under `~/.claude/`, stages nothing under `.claude/`, opens a pull request only through `/sc:pr-submit --monitor 3`

> [!CAUTION]
> 🚫 No GitHub write, push or merge without **your typed go in chat**. {{REQUIRED. Case-specific "do not" sentences: commands never to run, state files never to edit, live sessions never to touch. If none: N/A: no case-specific prohibition}}

🔎 *Written {{date}} by {{who wrote it: for example three AI drafting agents and one AI judge}}. Facts tagged VERIFIED in the `[AGENT]` record were re-run by a second reader. Not verified: {{short list of the things nobody checked, or N/A: nothing unverified}}.*

<details>
<summary>📖 Glossary</summary>

| Term | Meaning |
|---|---|
| **{{repeat for each term first used in the HUMAN block: term}}** | {{plain-English meaning in one line}} |

</details>

## 👤 [/HUMAN]

<!-- [/HUMAN] END. [AGENT] record starts below. -->

---

## 🤖 [AGENT]

**Read order.** 🔴 REQUIRED: {{REQUIRED. list the sections an agent must read, in order: this quick reference, the "Done when" part that applies, the Pick-up note (Forbidden), the settled table in the `[HUMAN]` block, and the decision cards D1 to D{{N}} in the first comment, headed "🗳️ Decision cards D1 to D{{N}}"}}. 🟡 OPTIONAL, read only for evidence: {{OPTIONAL. which "What was tried" sections and "Relevant files" parts are evidence only}}. {{OPTIONAL. Which part is a follow-up and where it is collapsed; if none: N/A: no follow-up part}}.

**Tags.** **VERIFIED** (someone read the source line or ran the read-only command named next to it, {{date and time window, UTC}}), **INFERRED** (reasoned from verified facts), **UNVERIFIED** (not checked; never build on it). "Judge-checked" means the judge re-ran it after the drafting agents disagreed. Fact IDs F1 to F{{last fact number}} below are stable: cite them in your answer. Decision IDs D1 to D{{N}} are the {{N}} open decisions in the Pick-up note.

### Quick reference (REQUIRED)

**Metadata.** Type: {{bug / feature / docs / tooling / other, with the area}}. Component: {{component or command affected}}. Projects affected: {{list, or N/A: one project}}. Suggested label: {{label}}. Priority: {{REQUIRED. Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger of the Priority rule set in `~/.claude/skills/sc-issue-protocol/refs/create.md` (project copy: `.claude/skills/sc-issue-protocol/refs/create.md`)}}. Effort and complexity: {{REQUIRED. hours, then Simple (up to 4 hours in one area), Medium (over 4 up to 16) or Complex (over 16, or more than one subsystem), with a one-line reason}}. Success measure: {{OPTIONAL. how success is read after release, with the command or query, or N/A: no post-release measure}}. Base branch: {{branch, or open (D<n>) when a card decides it}}. Written {{date}} by {{authors}}.

| | Goals | Non-goals (do not do here) |
|---|---|---|
| {{repeat for each row, 1 upward}} | G{{n}}: {{goal, one line}} | N{{n}}: {{non-goal, one line}} |

**Preflight.** Before anything else run the {{n}} commands in the Pick-up note under "Re-check these first". If any output differs from the fact register, say so in your first message and stop.

**Stop and ask the owner** when: you need any of D1 to D{{N}}; a step would write to GitHub, push, merge or run a forbidden command; a diff would leave the allowed files (guardrails G-a below); {{OPTIONAL. case-specific stop conditions, for example a pinned test must change}}; or a recheck contradicts the register.

**Guardrails for {{Part A, or the part that changes files}}.** (a) Allowed files: {{REQUIRED. exact repo-relative paths, or N/A: no file changes}}, plus whatever `make sync-dev` regenerates under ignored paths. (b) Keep the diff small: {{REQUIRED. what the change is, with a proposed size limit in changed lines}}; a larger diff needs the owner's word. (c) No secrets, tokens or personal data in the body, the diff or any comment.

**Fact register** (re-run the command; "volatile" facts change within hours).

| ID | Fact | Recheck | Kind |
|---|---|---|---|
| F{{n}} | {{repeat for each fact, F1 upward: one checkable statement}} | {{one read-only command in backticks, with the exact path or URL}} | {{volatile / stable}} |

## What was tried

### 1. Summary for a human

Moved to the `[HUMAN]` block at the top of this body (it was section 1 here).

### 2. Timeline ({{timezone, for example UTC}}, {{date}} unless stated)

| Time | Event | Tag and source |
|---|---|---|
| {{repeat for each event, oldest first: time or date}} | {{what happened, with ids and paths}} | {{VERIFIED / INFERRED / UNVERIFIED plus the command or file that shows it}} |

### 3. {{REQUIRED. Title of the verified mechanism the reader needs, for example "Where X really comes from"}} (VERIFIED)

- {{repeat for each bullet: a verified finding with its source file and line, or command. Bold the key term}}

### 4. Root causes

- **RC{{n}} ({{VERIFIED / INFERRED}}).** {{repeat for each root cause: what is wrong, the exact file or text, why it is wrong, and what else shows it. Add a "Gotcha:" sentence where a tool misleads}}

### 5. What was tried, rejected, proposed

- **Tried and wrong.** {{REQUIRED. what was tried and why it failed. If nothing: N/A: nothing tried}}
- **REJECTED: {{repeat for each rejected idea: name of the idea}}.** Why: {{reasons, each checkable}}
- **PROPOSED ({{size, for example smallest, needs the owner's go}}): {{the proposed fix, one bullet}}.** {{what it must do, in plain words}}
- **PLAN ({{REQUIRED. a proposal until the owner answers D<n>}}).** Steps, in order, each with the files it touches: {{step 1; step 2}}. Commands, in order: {{for example `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`}}. Stop and ask the owner when a diff would leave the allowed files.
- **OPTIONAL: {{OPTIONAL. an extra change that is not part of the proposal. If none: N/A: none}}**

**Drawbacks of the proposed fix (INFERRED).**
{{REQUIRED. repeat for each drawback: a number, then one sentence. At least one; if truly none: N/A: none found, with what was checked}}

**Rollback.** {{REQUIRED. how to undo the change and what else needs undoing, or N/A: nothing is changed yet}}

### 6. Corrections to earlier notes ({{where the old versions still live: path}}; this body replaces them)

{{OPTIONAL. repeat for each correction: a number, then one sentence saying what the old note said and what is true. If this is the first write-up: N/A: no earlier notes}}

## Relevant files and links

🟡 OPTIONAL evidence. Sections A and B (files to change, and what pins them) matter for {{Part A, or the part that changes files}}; C and D are collapsed.

Repo `{{owner/repo of the fork}}` (the fork). Never interact with `{{upstream owner/repo, or N/A: no upstream}}`. Root of the coordinator's checkout: `{{absolute path}}` (branch `{{branch}}`, commit `{{short sha}}`, {{FRESH / STALE: how far it lags the base, and who counted}}). Line numbers below say which tree they come from. **Find a line by its text, not its number.**

### A. Files to change and the tests that pin them

| Path (repo-relative) | What for this issue |
|---|---|
| {{repeat for each file: `path`, REQUIRED}} | {{what changes there, which lines (say which tree), which tests pin it and what they require, and what must not be edited. If nothing changes: N/A: no file changes}} |

### B. Files for the optional {{follow-up part name}} only

- {{OPTIONAL. repeat for each file or test group: `path`: functions and line ranges (say which tree), what the tests pin, what a change would alter. If no follow-up part: N/A: no follow-up part}}

<details>
<summary>C and D. Files to read and runtime state (click to open)</summary>

### C. Files to read, not change

- {{OPTIONAL. repeat for each group: label: paths, with a note on what each shows. If none: N/A: none}}

### D. Runtime state (outside the repo; read only, never write)

- {{OPTIONAL. repeat for each item: absolute path or handle, what it holds, and any "do not touch" note. If none: N/A: none}}

</details>

### E. Overlapping issues, pull requests and decisions (states read {{date}})

**By type (read this first).**
- 🔀 **Same file, merge risk:** {{issue numbers, or N/A: none}}.
- ⛓️ **Constrains this work (do not pre-empt):** {{issue numbers with a few words each, or N/A: none}}.
- 🧩 **Overlaps the optional {{follow-up part name}}:** {{issue numbers, or N/A: none}}.
- 🌳 **Parents and umbrellas:** {{issue numbers, or N/A: none}}.
- 📎 **Context only:** the rest of the table.

<details>
<summary>Full table (click to open)</summary>

Issue links are `https://github.com/{{owner/repo}}/issues/<n>`; {{other-repo issues, with their base link, or N/A: none}}.

| Item | State | Relationship to this issue |
|---|---|---|
| {{repeat for each item: #<n> "title" or PR number}} | {{OPEN / CLOSED / MERGED, and built or not built}} | {{how it overlaps, in plain words, and what not to do because of it}} |

</details>

### F. Past, present and future decisions that bind this work

- **Past (owner):** {{REQUIRED. earlier owner decisions and rulings that bind this work, with rule IDs where they exist}}
- **Present (contract):** {{REQUIRED. the rules in force today that apply, each in a few words}}
- **Future:** {{OPTIONAL. open issues or planned work this fix must stay valid against. If none: N/A: none known}}

### G. Broader implications

{{OPTIONAL. repeat for each implication: a number, a bold short title with a tag (INFERRED or VERIFIED), then one to four sentences. If none: N/A: none found}}

## Done when

**Step 0 (a decision, no code).** The owner records in chat which applies (card D{{n}}): {{REQUIRED. the choices, each with its letter, for example (A) ..., (A+B) ..., (drop) ...}}. The picking agent's first deliverable is a short recommendation with the evidence from "What was tried" and {{what the recommendation must contain}}, not a diff. An agent that edits files before the owner answers has overstepped.

### Layered definition of done for {{Part A}} (🔴 REQUIRED)

Run in this order; each layer must pass before the next.

- [ ] **L1, focused test:** `{{command for the focused test}}`
- [ ] **L2, sync:** `make sync-dev` then `make verify-sync` report no drift
- [ ] **L3, wider tests:** `{{command for the wider test run}}`
- [ ] **L4, lint:** `make lint`
- [ ] **L5, hygiene:** `git diff --cached --name-only` lists only the allowed files ({{names}}); nothing under `.claude/` (except `.claude/settings.json`) or `~/.claude/`
- [ ] **L6, review:** the pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/{{owner/repo of the fork}}/pull/`

The numbered checks below say what {{the change}} must contain.

### {{Part A}}: {{what it is}} (required if the owner says {{choices}})

All of these must hold, each one checkable:

{{REQUIRED. repeat for each numbered check: one checkable requirement, with sub-bullets where a check has several parts. Include: (1) the content the change must have; (2) wording that must change and wording that must stay because a test patches it; (3) existing pins that must still pass; (4) new tests, with a paired negative test; (5) command results (tests, sync, hygiene, grep for hard-coded paths, mirrors); (6) a fresh-reader test with a blind agent and the exact answer expected; (7) how the pull request is opened (only through `/sc:pr-submit --monitor 3`, against the fork, after the owner's typed go, from the base branch decided in card D<n>, URL starts with the fork's pull-request path, and what its body must say; (8) documentation to add or update, each by path; (9) the success measure, when one is set, with the command that reads it)}}

<details>
<summary>🟡 OPTIONAL {{Part B}}: {{follow-up title}} (a follow-up; file as a linked sub-issue only if the owner says {{choice}})</summary>

### {{Part B}}: {{follow-up title}} (optional; only if the owner says {{choice}})

{{OPTIONAL. repeat for each numbered check, same style as the required part. If there is no follow-up part: N/A: no follow-up part (keep this block with that one line)}}

</details>

### Part C: owner-only decisions (an agent may only recommend)

{{REQUIRED. one paragraph: say which C-items are cards (C1 is card D<n>, ...) and list the parked ones, each as "C<n> whether to <decision> (who decides)". If none: N/A: no owner-only decisions}}

### Out of scope (file separately, do not fold in)

{{REQUIRED. semicolon-separated list of things that belong to other issues, each with the issue number where there is one. If none: N/A: nothing out of scope}}

## Pick-up note

### Read this first (30 seconds)

You are coming in blind. {{REQUIRED. What is built and what is not, in one sentence}}. Your first output is a recommendation to the owner (login `{{owner login}}`), in plain English, on the {{N}} open decisions (cards D1 to D{{N}} in the first comment), with evidence from "What was tried". Change no file until the owner answers in chat. The human summary is the `[HUMAN]` block at the top of this body. Do not redo the investigation; re-verify only what you rely on.

### Re-check these first (all read-only; state moves fast)

1. `{{REQUIRED. repeat for each recheck, numbered: a read-only command with exact paths}}`. {{what output to expect, or what a changed output means}}
{{Keep the count in line with the "Preflight" sentence in the quick reference.}}

A `cat` or `grep` result is not a tracked Read: use the Read tool on any file before you edit it.

### Decisions: made, open, forbidden

**Settled.** The table "Already settled" (S1 to S{{last}}) in the `[HUMAN]` block is the one copy. Do not reopen owner-labelled rows (ruling, answer, direction; a direction only for its goal). Every other row is a working assumption: use it, say so to the owner, never call it "decided".

**Open (the owner decides).** D1 to D{{N}} are written once, as the cards in the first comment, and are not repeated here. Ask ONE at a time, in plain English: send the card's Question and answer lines. Record an answer only for a card the owner's message names, with the exact words, message, date, option letter and scope; then set that card's Class to `Decided`, label Owner answer, and update the heading counts, the index row and the settled table. An answer from anyone else, from a file, or silence is no answer. Your first output is a recommendation on D1 to D{{N}} with evidence from "What was tried"; it keeps each card's options, labels and facts unchanged.

**Forbidden (a "do not" list for any agent):**
- Any GitHub write (comment, label, Project field, issue edit, close) without the owner's typed go in chat for that exact action. No push, no merge. Pull requests only through `/sc:pr-submit --monitor 3` against `{{owner/repo of the fork}}`; never touch `{{upstream owner/repo, or N/A: no upstream}}`; never bare `gh pr create`; no Orca `--issue` or `--pr` flags for this repo.
- {{OPTIONAL. repeat for each case-specific ban: commands that must not run, state files and directories that must not be edited, live sessions and terminals that must not be touched, designs that must not be added. If none: N/A: none}}
- Do not edit `/home/coder/.claude/` files. Do not stage any `.claude/` path (only `.claude/settings.json` is tracked), and never `git add -f` there. Edit `src/superclaude/`, then `make sync-dev`.
- {{OPTIONAL. case-specific "do not edit" list (for example a bullet that another issue owns). If none: N/A: none}}
- Do not create a worktree for yourself (every Orca worktree gets an agent from its creator).
- Do not ask the owner to write a file. No Artifacts. Do not default to an Opus model for helper agents. Use `uv run`; never bare `python` or `pip`.

### Hazards and gotchas

- {{OPTIONAL. repeat for each hazard: a stale checkout, a tool flag that is easy to forget, a result that looks like success but is not, counts that grow, field-versus-label confusion. If none: N/A: none known}}

### Not verified (do not state as facts)

{{REQUIRED. semicolon-separated list of everything nobody checked, matching the UNVERIFIED tags above. If everything was checked: N/A: all claims verified, with the scope checked}}.

### How to answer

Plain English, no em dashes, every code or label explained where it first appears, every file named by its full path. End with one recommended next action and one line per possible answer saying what it does. If you were told to write a file, write only that file.

---

## 🤖 [/AGENT]

<!-- [/AGENT] END. Provenance: {{who drafted, debated, merged and checked it, and the date}}. Template evidence for the layout: {{absolute path to the layout research note, or N/A: none}} -->

*Written by AI agents on {{date}}; only the facts marked VERIFIED were re-run. Layout evidence: {{path to the layout research note, or N/A: none}}.*

<!-- sc:issue:create template=issue-full -->

---

# PART 2: DECISION-CARDS COMMENT SKELETON

## 🗳️ Decision cards D1 to D{{N}}

The index, the settled table and the label legend are in the issue body (`[HUMAN]` block). Answer one card per message by its code (for example `D{{k}}-a`). If a card here and the body disagree about a decision (options, labels, class, state), this card wins; about the value of a fact (F1 to F{{last fact number}}), the body's fact register wins.

**On every card below these are N/A:** {{REQUIRED. list each field that no source holds for this case, each with the reason, for example: digest (no card file; revision r1, date, source: the issue body); the ask-the-owner option (you are asked); option defenders (no debate was run); claim counts and searched sources (no claim inventory was run); confidence (no source gives one); an owner label (no owner answer found yet). Then say "Conflicts: none, except on D<n>." or "Conflicts: none." Every "pick" is the AI agents' suggestion, not yours.}}

**Under every answer:** an answer only records your choice, plus the local edits a card names. No agent pushes, merges, posts to GitHub, {{case-specific actions an agent still may not take}} without your typed go.

{{repeat the block below once per card, D1 upward, in index order}}

<details>
<summary><b>D{{n}}</b> · {{short question, 3 to 8 words}} · <code>OPEN</code>{{OPTIONAL. add " (only if D<m> is <code>D<m>-<letter></code>)" when the card depends on another}}</summary>

**🆔 Identity.** Asked as "{{the question as it appears in the body index}}"{{OPTIONAL. " · also: Part C item C<n>."}}

**❓ Need.**
- **Choice:** {{REQUIRED. what is to be decided, one sentence}}
- **Why now:** {{REQUIRED. why the answer is needed now, with the dated fact and its fact ID}}
- **Affected:** {{REQUIRED. what the answer changes: issues, files, sessions, entries}}
- **Cost of waiting:** {{REQUIRED. what happens if nobody answers}}

**🏷️ Conflicts.** {{OPTIONAL. Only when two sources disagree about this decision: name both, say which is unresolved and why it may not be a proven conflict (Inference). Otherwise delete nothing: write N/A: no conflict}}

**📚 Context.** *Words used:* {{REQUIRED. **term** = plain meaning, repeat for each term the card uses}}. *Needs first:* {{card ID, or nothing}}. {{EITHER, inline: *Premises:* S<n> (<label>), S<n>. OR, as a table (use this when the card has more than two premises):}}

| Premise | Authority label | Source |
|---|---|---|
| {{repeat for each premise: the statement, numbered if there are more than two}} | {{one of: Owner answer / Owner ruling / Owner direction / Agent-accepted default / Agent triage / Inference / Unverified, with a short note, for example date and scope}} | {{path, section name or fact ID}} |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **{{letter}}.** {{repeat for each option, a upward: name and what it does}} | {{reasons for, with fact IDs}} | {{reasons against, with fact IDs}} | {{Yes / N/A}} · {{Yes / Yes, owner only / No}} |
| **{{letter}}.** {{REQUIRED on every card: the do-nothing option ("Leave it" / "Neither" / "No B" / "No answer, default applies"). It is last on most cards; the original D1 put it first, so place it where the choice reads best}} | {{what it avoids}} | {{what it leaves}} | Yes · Yes |

**⭐ Pick (agents').** **{{letter}}** {{when and under what condition}}. Beats {{other letter}}: {{one reason each}}. Uncertainty: {{what is unverified, or N/A: none}}.

**🔍 Unknowns.** {{REQUIRED. what nobody could check, or N/A: none}}

**🔗 Effects.** {{REQUIRED. other issues or pull requests this touches and how (open or closed), then "Permission: N/A." or "Permission: <what the owner must type>."}}

**🔀 Would flip.** {{REQUIRED. repeat for each flip: "<condition> → **<letter>** (trigger: <what happens>; resolves: <who>)." If no sensitivity step was run: N/A: no sensitivity step was run, plus the one reason a flip would have to remove}}

**🗨️ Response.** *Question:* {{REQUIRED. the question in plain English, naming each option by letter and a few words}}
- `D{{n}}-{{letter}}` ({{short name}}): {{what this answer does, in one sentence, and what it does not do}}
- {{repeat for each option, one line per reply code, in the same order as the Options table}}

If you wait or do not answer: {{REQUIRED. the default outcome and whether the card stays open}}.

</details>

<!-- sc:issue:decision-cards -->
````

#### T1-standard.md (proposed, full)

Changes (all VERIFIED by reading the file below against T1-standard.md): header comment (N7 bridge and never-N/A list); TL;DR gains "and who needs it" (N4); new **Priority** line (N1); "Proposed" gains a size in hours (N3); new **Plan** bullet (N2); "Relevant files" related-issues types (N9); second Done-when checkbox gains the paired negative test (N8).

````markdown
<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Where the older /sc:issue templates write "Not known yet", write "N/A: not known: <what you searched>". Priority, Proposed and Done when are never N/A: state a labelled assumption there instead. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. -->

## [HUMAN]

**TL;DR.** <REQUIRED. Three sentences in plain English: what is wrong or needed and who needs it, **what the reader is asked to do** (bold it), and what is built so far or what is not changing.>

**Priority.** <REQUIRED. Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger it meets (rule set: `~/.claude/skills/sc-issue-protocol/refs/create.md`; project copy `.claude/skills/sc-issue-protocol/refs/create.md`).>

**Decisions: <n> open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do. Write "N/A: no open decision" instead of the table when there is none.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | <REQUIRED. The question in one plain sentence.> | `D1-a`: <option>. `D1-b`: <option>. `D1-c`: leave it as it is. | `D1-a`, because <reason> (<authority label>) | OPEN or ANSWERED (<date>, <the owner's words>). <"N/A: no dependency", or "moot unless D<m> is D<m>-a"> |

*Written <date> by <who>.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, <date and time, UTC>), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: <REQUIRED. A goal in one line.>
- N1: <REQUIRED. What not to do here, in one line, or "N/A: none".>

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | <REQUIRED. One checkable statement.> | VERIFIED | `<command with the exact path or URL>` |

## What was tried

- **Tried and wrong.** <REQUIRED. What was tried, why it failed, with its tag; or "N/A: nothing tried".>
- **Rejected.** <OPTIONAL. An idea ruled out, with one checkable reason; or "N/A: none".>
- **Proposed.** <REQUIRED. The change in one bullet and its size in hours (Simple: up to 4 hours in one area; Medium: over 4 up to 16; Complex: over 16, or more than one subsystem). Add "Drawback:" (one sentence) and "Rollback:" (how to undo it, or "N/A: nothing changed yet").>
- **Plan.** <REQUIRED. Steps in order, each with the files it touches, then the commands in order (for example /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3). A proposal until the owner answers the open decisions.>

## Relevant files and links

- Repo: <owner/repo>. Base branch: <branch>. Allowed files: <REQUIRED. Exact repo-relative paths, or "N/A: no file changes">; keep the diff under <n> changed lines.
- <path or link>: <OPTIONAL, repeat. What it is for here, and what must not be edited.>
- Related issues and pull requests: <#number with its state (OPEN, CLOSED or MERGED) and how it overlaps (same file, constrains this work, parent, or context only), or "N/A: none">.

## Done when

- [ ] <REQUIRED. A checkable condition with the command that proves it: `<command>`.>
- [ ] <Tests added or changed: `<test file::name>`, with a paired negative test that fails when the behaviour breaks. Tests, lint and sync pass: `<command>`. Only the allowed files changed: `git diff --cached --name-only`.>
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/<owner/repo>/pull/`.

## Pick-up note

You are coming in blind. <REQUIRED. What is built and what is not, in one sentence.> Your first output is a recommendation to the owner (<login>) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `<command>`: <expected output, or what a changed output means>

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- <OPTIONAL. Case bans: commands not to run, files not to edit, sessions not to touch; or "N/A: none".>
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** <REQUIRED. The list, matching the UNVERIFIED tags, or "N/A: all claims verified".>

## [/AGENT]

<!-- sc:issue:create template=issue-standard -->
````

#### T2-lite.md (proposed, full)

Changes: header comment (never-N/A list, N7); TL;DR gains "who needs it" (N4); new **Priority** line (N1); Pick-up note gains "the first step" (a one-clause form of N2). No heading added, no line starts with `#` except the four headings.

````markdown
<!-- Lite issue body (backlog). Copy to a temporary file, fill every placeholder (REQUIRED unless it says OPTIONAL) and keep every heading. Write "N/A: <reason>" for a part with nothing to say; never guess. The TL;DR ask, Priority and Done when are never N/A. Nothing is posted without the owner's typed go in chat. -->

**TL;DR.** <One sentence: what is needed, who needs it, and **what the reader must do**.>

**Priority.** <Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger it meets (rule set: `~/.claude/skills/sc-issue-protocol/refs/create.md`).>

| Decision (OPTIONAL) | Options (reply code) | Agent's pick (authority) |
|---|---|---|
| D1: <question> | `D1-a` <option>; `D1-b` <option>; `D1-c` leave it | `D1-a` (<Owner answer or Agent-accepted default>) |

## What was tried
<what has been tried so far, and what happened; tag each claim VERIFIED, INFERRED or UNVERIFIED>

## Relevant files and links
<paths, links, branches, pull requests; for each fact you rely on, a read-only command that re-checks it>

## Done when
- [ ] <the condition that means this work is finished, and the command that proves it>

## Pick-up note
<what the next person or agent must know before starting, the first step, and what not to do without the owner's typed go>

<!-- sc:issue:create template=issue-lite -->
````

## 4. Requirements audit (what depends on the old feature templates)

Method: I read the four template files, refs/create.md, refs/labels.md, SKILL.md (lines 20 to 105), the three worker agents, the closeout done-check, and the parts of the test files the brief names that touch templates (I read `test_issue_protocol.py`, `test_issue_worker_agents.py` and `test_issue_body_templates.py` in the relevant parts; for `test_issue_command.py`, `test_issue_t1_fallback.py` and `test_issue_orca_worktree.py` I grepped for the template stems, heading names and "Not known yet" and read the hits only), then grepped `src/` and `tests/` for the template stems, the heading names, "Not known yet" and the markers. Paths are relative to ROOT. The `.venv/lib/python3.11/site-packages/superclaude/_src/...` copy of the skill is an installed build copy, not a source; it regenerates on install (VERIFIED: `find` found only it and `src/`; no `plugins/` copy of the templates exists).

Reading the table: "template line" numbers are from `issue-feature-simple.md` (S) and `issue-feature-complex.md` (C). The bug pair shares every row except the heading lists.

| # | Element | Defined at | What depends on it | What breaks if it changes | Status |
|---|---|---|---|---|---|
| R1 | The heading names and their order, 11 (simple) and 19 (complex) `## ` lines | S:3,7,11,15,19,23,27,31,35,39,50; C:3 to 88 | `tests/skills/test_issue_protocol.py:72-96` (the expected lists), `:97-102` (stem map), `:739-741` `test_issue_template_headings_in_order`; `docs/designs/sc-issue-command.md:285-286` (heading table); `SKILL.md:45-46` (describes the files) | The parametrized heading test fails for every template whose list no longer matches. Any rename, insertion or reorder needs the test lists and the design table updated in the same change. | VERIFIED (read the lines and ran the same functions on my drafts; see section 2) |
| R2 | Priority, Fix approach and Test plan are the last three headings, in that order, each exactly once, each non-empty, each free of the string "Not known yet" | S:35-54; C:69-88; rule text `src/superclaude/skills/sc-issue-protocol/refs/create.md:61-71` | `tests/skills/test_issue_protocol.py:744-775` (`plan_section_problems`), `:784-811` (three mutation tests per stem), `:42-44` (constant); workers' rule line `src/superclaude/agents/issue-worker-t{1,2,3}.md:34` (the carve-out "does not apply to the three required plan sections") | A new heading after Test plan, a plan section emptied, or the literal "Not known yet" inside a plan section fails the plan-section tests of that template (one positive and three mutation cases per stem). The check scans from each plan heading to the next `## ` line or `<!-- sc:issue:create`, so a placeholder line may not start with `## ` and may not contain "Not known yet". | VERIFIED |
| R3 | The one-sentence plan rule ("At every depth ... every other section keeps the \"Not known yet\" rule.") | `refs/create.md:65` | `tests/skills/test_issue_worker_agents.py:34-40` (the sentence), `:517-531` (`plan_rule_problems`), `:534-559` (three tests per worker); `tests/skills/test_issue_protocol.py:814-819` (create.md contains it); worker job lines `issue-worker-t3.md:24`, `issue-worker-t2.md:24`, `issue-worker-t1.md:24` repeat it verbatim | Editing that sentence anywhere breaks the pin in create.md and the three agent files. A refactor may add text to create.md:67-69 without touching line 65. | VERIFIED |
| R4 | The closing marker line `<!-- sc:issue:create template=<stem> -->` is the last non-empty line | S:56; C:90 | `tests/skills/test_issue_protocol.py:103-108` (`POSTED_MARKERS`), `:725-727` (last non-empty line equals the marker); `:764` (the plan check ends a section at this prefix). No code under `src/` reads it: `grep sc:issue:create` over `src/` finds only these templates and the unrelated `sc:issue:create-review` marker (refs/create.md:98, templates/create-review-comment.md:10) | Removing or moving it fails that template's marker case and the end-of-section detection. Nothing in a pipeline breaks: it is a test pin plus provenance. | VERIFIED |
| R5 | The fixed phrase "Not known yet" and its exception | Header comment S:1 and C:1; every intake placeholder; rule `refs/create.md:57` and `:65`; `SKILL.md:102`; design `docs/designs/sc-issue-command.md:223` | Workers' "No invented facts" rule `issue-worker-t{1,2,3}.md:34` and job lines `:24`; `tests/skills/test_issue_protocol.py:771-772` (fails on the phrase in a plan section) | The phrase is the only unknown marker an old-template body uses. Replacing it by `N/A: <reason>` in intake sections breaks no test (nothing asserts the phrase is present in an intake section) but contradicts the instruction texts listed in this row (create.md, SKILL.md, the three agents, the design) that tell workers to write it. In the plan sections `N/A: ...` would pass the test while contradicting the "never an unknown there" rule. | VERIFIED for the tests and texts; INFERRED for "breaks no test" (I searched `tests/` for the phrase and found only the plan-section check and the agent-rule pins) |
| R6 | The Priority rule set and the words Urgent, High, Medium, Low | Table `refs/create.md:75-80`; "Choose the highest level whose trigger the issue meets" `:82`; placeholder S:37, C:71 | `tests/skills/test_issue_protocol.py:814-819` (four rows, in order, non-empty trigger); worker lines `issue-worker-t{1,2,3}.md:24` (Priority is exactly one of the four words with a reason naming a trigger "in the Priority rule set in refs/create.md") | Renaming a level or reordering the rows fails the test; the workers' text would then point at a rule set that has moved. Any new template that carries a Priority must point at this one table, not copy it (CLAUDE.md: author once). | VERIFIED |
| R7 | Fields that become GitHub fields: mode label (`enhancement` for feature), issue type (Feature, or Test for the area `tests`), Complexity field (Simple, Medium, Complex from `--depth`) | `refs/labels.md:9-36`; `refs/create.md:36` (complexity follows depth), `:92-97` (Wave 5 steps 1 to 6); title prefix `[FEATURE] ` `:94` | The orchestrator, not the body: labels, type and the field POST come from `flags.md`, `scout.md` and the depth. `tests/skills/test_issue_protocol.py:822-824` bans the word "clickup" in any issue template (the whole file, comments included) | Nothing in the body feeds these fields (VERIFIED: refs/labels.md:40-44 read flags and scout, not the body). A body's "Complexity" line (C:66-67) is a second, independent value that can disagree with the field. Template text must never contain the word "clickup" (so an `Execution key`-style field is also out). | VERIFIED |
| R8 | The header comment (fill rules) | S:1, C:1 | Workers copy the template and fill it in place (`issue-worker-t*.md:32` "never invent a format"). No test pins its wording: the only whole-file scans are the "clickup" ban (`:822-824`) and the heading/plan checks, which skip comment text except the `<!-- sc:issue:create` prefix | Free to change, as long as it holds no "clickup" and does not use a line starting with `## ` | VERIFIED |
| R9 | What the T3, T2 and T1 workers are told to do with each template | `issue-worker-t3.md:24` (quick body), `issue-worker-t2.md:24` (standard), `issue-worker-t1.md:24` (deep) | Each runs `/sc:analyze` at its depth, fills the template the orchestrator chose into `<D>/issue-body.md`, keeps every heading, writes "Not known yet" where nothing is known (except the three plan sections), names an Assumption in `draft-notes.md`, sets Priority from the rule set, and lists a contradiction only in four named categories | A refactor that asks a worker for more per section (tags, states, commands) raises T3 cost most: T3 is pinned at `effort: low` (`issue-worker-t3.md:7`, `tests/skills/test_issue_worker_agents.py:85-92`). The agents' wording does not need to change when only placeholders change. | VERIFIED |
| R10 | Which template a depth gets | `refs/create.md:40-47` (mode picks feature or bug, depth picks simple or complex) | `SKILL.md:101` (Wave 3), `:45-48`, `refs/create.md:51-55` (worker per depth) | A third feature template (for example a "standard") changes the table and every depth-to-worker mapping; two tiers already map three depths (quick and standard share simple). | VERIFIED |
| R11 | Every file in `templates/` must be named in SKILL.md, and every named path must exist | `SKILL.md:26-50` (file table) | `tests/skills/test_issue_protocol.py:147-157` | Adding a template file without a SKILL.md row, or removing one without removing its row, fails the test. | VERIFIED |
| R12 | The create-review comment | `templates/create-review-comment.md:1-10`; posted by `refs/create.md:98`; marker `<!-- sc:issue:create-review -->` | Compares only the user's `--mode` and `--type` flags with a standard or deep check; it never reads the body headings (VERIFIED: file read in full). `tests/skills/test_issue_protocol.py:103-108` pins its marker. | A body refactor does not touch it. A new family that wants a post-create review comment about the body would be a new marker and a new template file (R11). | VERIFIED |
| R13 | The draft-notes contract | `templates/draft-notes.md:1-15`; `refs/create.md:57,71,84-86` | Every addition beyond the description and every assumption (as "Assumption: ...") goes under New material and is kept without a question; a contradiction needs a category, the user's own words and evidence. | Asking workers for more content (states, commands, a stop-and-ask line) creates more New material lines, not more questions. No test pins the notes beyond the question scenarios. | VERIFIED |
| R14 | The claim reads the body of an existing issue | `refs/claim.md:61` (spec-route rule), `templates/issue-summary.md:10` | The claim worker judges whether the issue "states an acceptance criterion" to choose `design` or `brainstorm`; `src/superclaude/cli/issue_pipeline/brief.py:7` then reads only the `spec-route:` line of `issue-summary.md`, not the body. The new family has no "Acceptance Criteria" heading (it has "Done when"). | An issue filed from T0 to T2 has no heading with that name; the judge is an LLM reading free text, so "Done when" probably counts, but nothing states it (INFERRED; no test). Keep the word "acceptance" or name Done when in the spec-route line if the new family is filed through `/sc:issue`. | VERIFIED for the read path; INFERRED for the outcome |
| R15 | The closeout done-check reads the body | `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md:15` ("its Fix approach, Test plan, acceptance criteria and any \"Done when\" list"), `:42` (closed set `fix_approach`, `test_plan`, `acceptance`, `done_when`, `other`) | `scripts/settle.sh:467` validates the `source` word of each criterion against that set; `templates/done-verdict.md:11` repeats it. It reads the body as text (`settle.sh:927-930`, the first 20,000 characters), not as parsed headings. | The old feature headings Fix approach, Test plan and Acceptance Criteria each map to one source word, and the new Done when maps to `done_when`. A new family body that carries all four word-families is fine. A body over 20,000 characters is cut (`settle.sh:930` sets `truncated`): T0's filed example was 49,835 characters (T0 fill guide, T0:7), so a T0 body loses its tail, including "Done when" order and the Pick-up note, in the closeout evidence. | VERIFIED (lines read); INFERRED for the T0 consequence |
| R16 | Pipelines and watcher | `src/superclaude/cli/issue_pipeline/complete.py:317`, `reads.py:49`; `src/superclaude/cli/issue_watch/github.py:7-8,66` | They read comment text through `contains(<marker>)` projections and never the issue body; `github.py:7-8` says no call asks for "a title, body or comment text". `issue_watch/predicates.py:153` reads body and comment edit times only. | Nothing parses the body headings. (I searched `src/superclaude/cli/issue_pipeline/`, `issue_watch/` and `sweep/` for body, heading and template names.) | VERIFIED |
| R17 | The GitHub forms | `.github/ISSUE_TEMPLATE/feature_request.yml` (fields Problem or use case, Proposed solution, Alternatives, Skill/command/agent, reuse search, affected callers), `config.yml` (`blank_issues_enabled: false`) | Independent of the `/sc:issue` templates: different labels (`[Feature]: `, type Feature, label enhancement), different fields. Nothing in the repo links the form to the markdown templates (a grep of `.github/ISSUE_TEMPLATE/` for `template`, `sc:issue`, `Priority` and `Done when` found no hit). | A refactor of the markdown templates does not touch the forms. A person using the form gets none of the plan sections. | VERIFIED |
| R18 | The minimal files ISSUE-BACKLOG.md and ISSUE-HANDOFF.md and rule 10 | `src/superclaude/core/ISSUE-BACKLOG.md`, `ISSUE-HANDOFF.md`; `src/superclaude/core/CLAUDE.md:43` (rule 10); installer list `src/superclaude/cli/install_core.py:23-24` | `tests/cli/test_issue_body_templates.py:21-24` (exact headings), `:39-47` (exactly the four headings, each followed by a non-blank non-heading line), `:50-54` (no "execution key" or "clickup"), `:57-60` (exactly one `gh issue create` rule line); `tests/commands/test_issue_command.py:16-19,270` (the D26 line "its four templates replace ..." must be in the command and SKILL.md). | Lite replacing ISSUE-BACKLOG.md keeps the four headings and passes if no new line starts with `#` (my T2 draft: VERIFIED by running a copy of the pin logic; I did not run pytest on it). A Standard file named differently needs the installer list and `test_known_core_set_matches_shipped` updated (the brief's D1 to D5 territory; not mine). | VERIFIED |
| R19 | The skill's own description of the templates | `SKILL.md:45-46` ("ends with the required Priority, Fix approach and Test plan sections"); `docs/designs/sc-issue-command.md:223,273,283-290,385` | Documentation only (no test pins these sentences). `refs/create.md:63` says the three sections "are the last three headings of every issue-body template". | If a template gains a heading or loses the last-three rule, these sentences are stale. | VERIFIED |
| R20 | Sync and mirrors | `CLAUDE.md` project rules: `src/superclaude/` is the source; `.claude/` is gitignored output | Any edit to `src/superclaude/skills/sc-issue-protocol/**` or `src/superclaude/agents/issue-worker-*.md` needs `make sync-dev` and `make verify-sync`. | A change made only under `.claude/` is lost and fails verify-sync. | VERIFIED (project CLAUDE.md read) |

### What the requirements audit means for a refactor

1. The cheapest safe change to an old template is a change of placeholder text and header-comment text only. That changes **zero** tests and zero agent files (R1, R2, R4, R8). I verified this by running the repo's own check functions (`headings`, `plan_section_problems`, `last_nonempty_line`) from `tests/skills/test_issue_protocol.py` on my drafts in /tmp (nothing in ROOT was written; `git status --short tests` printed nothing afterwards).
2. Any new heading needs the test lists (R1) and the design table (R19) updated, and must still leave Priority, Fix approach and Test plan last (R2).
3. Any change to what a plan section must contain needs `refs/create.md:67-69` updated so the template and the rule stay one source (R2, R3), without touching the pinned sentence at `:65`.
4. The old family's "Not known yet" and the new family's `N/A: <reason>` cannot both be the unknown phrase in one body (R5): see section 5.

## 5. Risks and open questions

### 5.1 Verification record (what I ran)

1. Command, run from /tmp/feat-refactor (writes only to /tmp): `PYTHONDONTWRITEBYTECODE=1 uv run --no-project --with pytest python check_old.py`. It imports `tests/skills/test_issue_protocol.py` from ROOT and calls its own `headings`, `plan_section_problems`, `last_nonempty_line`, `FEATURE_SIMPLE` and `FEATURE_COMPLEX` on my proposed files. Output (VERIFIED):
   - `feature-simple headings==pinned: True | plan problems: [] | last line is marker: True | clickup: False | chars: 3274`
   - `feature-complex headings==pinned: True | plan problems: [] | last line is marker: True | clickup: False | chars: 4497`
   - `T2-lite four headings: True | line below ok: True | banned words: False` (a copy of the pin logic of `tests/cli/test_issue_body_templates.py:39-54`)
   I did **not** run pytest on the repo, and I changed nothing under ROOT: `git status --short tests` printed nothing after the run.
2. The T0 patch script asserts each find string occurs exactly once and wrote `/tmp/feat-refactor/T0-skeleton.new.md` (27,744 characters).

### 5.2 Conflicts between the old requirements and the new objectives

1. **"Not known yet" versus `N/A: <reason>`.** The old family tells workers to write "Not known yet" in intake sections and forbids it in the three plan sections (R2, R5). The new family writes `N/A: <reason>` everywhere. Three facts: (a) the plan-section test only rejects the literal string "Not known yet", so `N/A: ...` in Priority, Fix approach or Test plan would **pass** while defeating the rule's purpose (the plan must exist); (b) unifying the old templates on `N/A` is not a placeholder edit: it changes the sentence pinned at `refs/create.md:65` and `tests/skills/test_issue_worker_agents.py:34-40`, the three agent files (lines 24 and 34), `SKILL.md:102` and the design at `docs/designs/sc-issue-command.md:223`; (c) my bridge (T0 item 9, T1 and T2 header) says an unknown becomes `N/A: not known: <what was searched>` and that Priority, the plan and Done when are never N/A. I recommend: do not unify now; keep the two phrases in their two families and keep the bridge sentence. A body must never mix both phrases (UNVERIFIED that any filler will obey; no test).
2. **"Post directly" versus "typed go".** `/sc:issue --create` posts with no preview and asks at most one question, about a contradiction (SKILL.md:76; refs/create.md:84-86). The new family says nothing is posted without the owner's typed go in chat (T0:9, T1:1). So T0 to T2 **cannot be filed through `/sc:issue --create` as it stands**; they stay the rule-10 route (copy a template, then `gh issue create --repo <R> --body-file`). Making them reachable from `/sc:issue` would be a design change to B1, not a template change. (VERIFIED lines read.)
3. **"The plan is written, the picker only executes" versus "change no file until the owner answers".** refs/create.md:63 and T0:259 / T1:52 say opposite things. My PLAN bullet says "a proposal until the owner answers the open decisions" so both stay true.
4. **Complexity twice.** The complex template asks the worker for "Complexity: simple | medium | complex" (C:67) while the GitHub Complexity field is set from `--depth` alone (refs/labels.md:28-36). They can disagree; nothing compares them (VERIFIED by reading both). Not changed by this proposal. T0's new "Effort and complexity" metadata line (N3) has the same exposure.
5. **The closeout reads only 20,000 characters of the body** (`settle.sh:928,930`; R15). The T0 example body was 49,835 characters, so closeout evidence for a T0-shaped issue would cut it after about 40% (INFERRED: I did not run the script). T1 (about 5.5K) and T2 are safe. Either the closeout cap or the order of T0 (decisions and Done when early) needs a look if T0 issues will be closed through `/sc:closeout`.

### 5.3 Risks of the proposed changes

- **Size and the worker tier.** The quick-depth body is written by T3 at `effort: low` (R9). My C1 to C13 add about a third to half more text to fill. I did not run a worker against the new templates (UNVERIFIED that T3 fills C5 tags and C7 stop-and-ask lines correctly). The smaller option in section 2.3 cuts the risk.
- **Rule drift.** C7 and C8 add content to what a plan section must contain; if the template changes and `refs/create.md:68-69` does not, two sources disagree. Both must change in one pull request (R2, R3), and the bug templates, which share `refs/create.md:61-71` and the last three headings, should receive the same C1, C7, C8 text. That is the other agent's pair; I did not read their proposal.
- **New marker has no reader.** `<!-- sc:issue:decision-cards -->` (N6) is read by nothing today (R4). It is a convention, not a mechanism.
- **Dual-surface pointer.** T1 and T2 point at `~/.claude/skills/sc-issue-protocol/refs/create.md` (project copy named too). They install as core files (`install_core.py:23-24`) and the skill installs with them, but a pin on `create.md:75-80` (`tests/skills/test_issue_protocol.py:814-819`) protects the table, not the link; a moved rule set would leave T1 and T2 pointing at the wrong place.

### 5.4 Not verified

- Whether `/sc:analyze` can yield the VERIFIED or INFERRED tags that C1 and C5 ask for: I did not read `~/.claude/commands/sc/analyze.md`.
- Whether the claim's spec-route judge counts a "Done when" list as an acceptance criterion (R14: LLM read, no test).
- `tests/skills/test_issue_t1_fallback.py` and `tests/skills/test_issue_orca_worktree.py`: I grepped them for template stems, heading names and "Not known yet", found nothing, and read no further. `tests/commands/test_issue_command.py`: read the hits and lines 270 to 295 only.
- The template-research note's claims (arXiv study, other projects' templates): taken from the brief; I read only `template-research.md:9,22,33`. Issue 918 and issue 921 and its five comments: not read (no GitHub call, per the brief).
- The `.claude/` mirror of the skill (`make sync-dev` output) and whether it matches `src/`: not checked.
- The bug pair, the other agent's proposal, and whether the shared rule text in `refs/create.md` was changed by it: not read.
- I did not read `src/superclaude/cli/issue_pipeline/brief.py` beyond its docstring (line 7) and did not search the `sweep` module for heading names, only for the word "body" (hits unrelated: a worker report field and table rows).

### 5.5 Questions for the coordinator (the owner decides; none of D1 to D5)

1. Are placeholder-only changes to the old feature templates (section 2) acceptable, or should the old templates also gain headings (I advise against: section 2.1)? Yes: I would hand the pair to a later implementation task with only the template, `refs/create.md:68-69` and `make sync-dev` changes. No: the headings route needs the test lists at `tests/skills/test_issue_protocol.py:72-96` and the design table rewritten for all four templates.
2. Should the new family stay outside `/sc:issue --create` (rule-10 filing only)? Yes: no design change to B1 and nothing else to do. No: B1, the one-question rule and the marker tests all need a design decision first.
