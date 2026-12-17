# Bug templates versus the new template family: comparison, refactors and requirements audit

Kind: BUG. Written 2026-11-27 (UTC) for COORD-IronClaude by the bug agent. ROOT = /home/coder/workspaces/worktrees/IronClaude/Coordinator. Read-only except this file and temporary copies under /tmp.

How to read the tags: VERIFIED = I read the line or ran the command (named); INFERRED = reasoned from verified facts; UNVERIFIED = not checked. "Old" = `issue-bug-simple.md` and `issue-bug-complex.md` in ROOT/src/superclaude/skills/sc-issue-protocol/templates/. "New" = T0 (Full), T1 (Standard), T2 (Lite) in ROOT/.dev/reviews/issue-draft-contract-20261127/templates/.

Sections, in the order the brief asked (section 4 was written first, because the other sections lean on it):

1. Side-by-side comparison
2. Proposed refactors to the OLD templates
3. Proposed refactors to the NEW templates
4. Requirements audit
5. Risks and open questions

## 1. Side-by-side comparison

The two families do different jobs, which explains most rows below. **Old bug pair** (VERIFIED, `refs/create.md:61-63`): a defect report that arrives with its plan already written, so the person who picks it up "only executes". **New family** (VERIFIED, brief and `T1-standard.md:1`): hand over decision-bearing work to a blind human and a blind agent, with decisions, tags, re-check commands and scope limits. A bug issue needs both halves: it must be reproducible and executable (old strength), and it must not be built on wrong assumptions or exceed its scope (new strength).

Key: **S** = in `issue-bug-simple.md` and `issue-bug-complex.md`; **C** = complex only. Old-versus-new column: **old stronger**, **equal**, **old weaker**. Line numbers for old sections are in section 4, row 1.

| # | Old section (kind) | What it asks | Closest new element | Old vs new | Why |
|---|---|---|---|---|---|
| 1 | Bug Summary (S) | One or two sentences: what is broken and where. | T0 and T1 TL;DR (`T0:24`, `T1:5`); T2 TL;DR (`T2:3`). | old weaker | The TL;DR also says what the reader must do (bold) and what is built or not changing; the old summary stops at the symptom. The old one is stronger on one point: it must say where, which the TL;DR does not require. |
| 2 | Environment (OS, version) (S) | OS and version, branch or commit. | None as a slot. A fact row can carry it (`T1:30`, `T0:116-118`), with "volatile". | old stronger | Only the old template names the slot, so a bug reporter is prompted for it. The new family would only carry it if the author thought of it (my defect add-on in section 3 closes that). The new family is stronger on staleness: "volatile" plus a read date. |
| 3 | Current Behavior (S) | What happens now, as observed. | Fact register rows with tag and re-check command; T0 "Assumed versus True" table (`T0:38-40`); T0 timeline (`T0:126-130`). | old weaker | The new family says how sure a statement is (VERIFIED, INFERRED, UNVERIFIED) and how to re-check it; the old one has free text with no certainty marker. The old slot is stronger for a reporter because it is one obvious place. |
| 4 | Expected Behavior (S) | What should happen instead. | Goals G1 (`T1:23`) and Done-when (`T1:44-48`). | equal in intent, old stronger as a slot | G1 and Done-when say what the work must achieve and prove; they do not state the correct behaviour of the system. Done-when is stronger because it carries a command. |
| 5 | Steps to Reproduce (S) | Numbered steps, `Not known yet` allowed. | "Re-check first" commands (`T1:54-56`); fact-row Re-check column (`T1:28-30`). | old stronger on reproduction, new stronger on proof | The new rule asks for a READ-ONLY command and an expected output. A reproduction may change things (run a failing test, start a tool), so the new rule does not fit a bug reproduction as written. The "expected output" idea is worth taking. |
| 6 | Impact Assessment (Severity, Blast Radius) (S) | Severity with a reason, and who or what is affected. | T0 "Risk" row (`T0:30`); card Need/Affected/Cost of waiting (`T0:321-325`). Nothing in T1 or T2. | equal (T0), old stronger (T1, T2) | T0 states the worst case and why current tools would not show it. T1 and T2 dropped the case table (`S-mapping.md` row 5) and folded risk into the TL;DR. The old Severity line is what the Priority rule needs as its trigger (`S-findings.md` section 3). |
| 7 | Error Messages (S) | The exact error output in a code block. | None. A fact row could hold it. | old stronger | Verbatim error text is the most reusable part of a defect report. No new template has a place for it. |
| 8 | Codebase Context (from `/sc:analyze`) (S) | Files, symbols, behaviour, each with path:line. | T1 "Relevant files and links" (`T1:38-42`); T0 sections A to D (`T0:156-183`). | equal | The new family adds allowed files, "what must not be edited" and which tests pin a file, and warns "find a line by its text, not its number". The old one requires path:line on every item. T1 does not require a line. |
| 9 | Related Issues (S) | Related or duplicate issues as links. | T1 bullet with state and overlap (`T1:42`); T0 section E typed by relationship (`T0:185-203`). | old weaker | The new family records state (open, closed, merged) and how it overlaps. The old pair feeds this section from the duplicate lookup (`refs/create.md:20`) but asks only for links. |
| 10 | Frequency (C) | Always, intermittent, once. | None. | old stronger | No slot. Could be a fact row. Low value. |
| 11 | User Impact (C) | What users cannot do. | T0 Risk row (`T0:30`). None in T1 or T2. | equal (T0), old stronger (T1, T2) | Same as row 6. |
| 12 | Business Impact (C) | Cost, delay or risk to the project. | T0 Risk row, card "Cost of waiting". | equal | Both ask for a consequence; neither is consumed by anything (`S-findings.md` section 2: "analysis, no action"). |
| 13 | Cascading Effects (C) | Other components or workflows degraded. | T0 section E types (`T0:187-192`) and G "Broader implications" (`T0:211-213`). | old weaker | T0 names the type of overlap (same file, constrains, parent) and says what not to do because of it. |
| 14 | Logs and Stack Trace (C) | Relevant log lines or trace. | None. | equal to row 7 | It duplicates Error Messages in the old pair (`S-findings.md` section 2), so there is no real loss. |
| 15 | Attempted Solutions (C) | What was tried and what happened. | "What was tried": Tried and wrong, Rejected (`T1:32-36`); T0 section 5. | old weaker | The new section carries a tag, a reason it failed, and a separate "Rejected, with one checkable reason". The old one is free text. This is the one place where the new family took the old heading idea and improved it. |
| 16 | Proposed Solution (C) | The suggested fix. | "Proposed" bullet with size, Drawback, Rollback (`T1:36`); decision rows with options and a pick (`T1:9-11`); T0 cards with For and Against. | old weaker | The new family states the cost (drawback), the undo (rollback) and the alternatives with a pick marked as a suggestion. The old one is a free sentence. |
| 17 | For Development Team (Root Cause Analysis) (C) | The mechanism with path:line evidence. | T0 "Root causes" RC1.. with VERIFIED or INFERRED and a "Gotcha" (`T0:136-138`); T1 folds it into "Tried and wrong". | old weaker (T0), old stronger (T1) | T0 tags each cause and adds what else shows it. T1 has no root-cause slot. |
| 18 | Priority (S) | One of Urgent, High, Medium, Low, with the trigger it meets. | None in T0, T1 or T2. | old stronger | The new family has no urgency field at all. A backlog item cannot be ordered from the body. The rule set lives once in `refs/create.md:73-82`. |
| 19 | Fix approach (S) | Repo and base branch; commands in order; ordered steps with files. | T1 "Proposed" (one bullet, size) and "Relevant files" (repo, base branch, allowed files, diff limit) (`T1:36,40`); T0 guardrails (`T0:112`). | mixed | Old stronger: ordered steps and the SC command chain, so an executor needs no further planning. New stronger: allowed files, a diff-size limit, drawback, rollback, forbidden list and stop-and-ask triggers. The new family deliberately does not plan steps before the owner decides. |
| 20 | Test plan (S) | Tests to add or change; regression gate; how a reviewer verifies. | T1 Done-when checkboxes with commands (`T1:44-48`); T0 layered L1 to L6 and "paired negative test" (`T0:219-236`). | mixed | New stronger: pass or fail boxes with the exact command, and a negative test. Old stronger: it separates "tests to add" from "regression gate" from "how a reviewer verifies". |
| 21 | Header comment (all) | Fill rules: keep every heading, "Not known yet", exception for the plan sections. | T1 header (`T1:1`), T2 header (`T2:1`), T0 fill guide (`T0:3-11`). | equal | Same job. The new ones add REQUIRED or OPTIONAL per placeholder and "Nothing is posted without the owner's typed go". |
| 22 | Closing marker line (all) | `<!-- sc:issue:create template=<stem> -->` as the last non-empty line. | T1 (`T1:69`) and T2 (`T2:21`) have one. **T0 has none** (grep of T0, filed-918 body and cards comment for `sc:issue:`: no marker). | old stronger than T0, equal to T1 and T2 | See section 3, change E3 and E4. |

**New elements the old bug pair lacks** (VERIFIED by reading T0 to T2):

1. The `[HUMAN]` and `[AGENT]` split, and the blind-reader "Pick-up note" (`T1:50-52`).
2. A TL;DR that names the action the reader must take.
3. Decisions as first-class rows: reply codes (`D1-a`), options, the agent's pick marked as a suggestion, an authority label, a status (`T1:7-11`).
4. Claim tags VERIFIED, INFERRED, UNVERIFIED and a "Not verified" list (`T1:19`, `T1:65`).
5. A fact register with an ID, a read-only re-check command and a "volatile" mark (`T1:26-30`).
6. Goals and non-goals (`T1:21-24`).
7. Scope guardrails: allowed files and a diff-size limit (`T1:40`), a Forbidden list and stop-and-ask triggers (`T1:58-63`).
8. Drawback and rollback (`T1:36`).
9. Done-when as checkboxes, each with a runnable command (`T1:44-48`).
10. `N/A: <reason>` for "this part does not apply", instead of a single "unknown" phrase.
11. T0 only: the mermaid flow, the assumed-versus-true table, the settled-premises table, the glossary, the label legend, the decision-cards comment, the layered definition of done and the fresh-reader test.

## 2. Proposed refactors to the OLD bug templates

**Rule I followed (from the audit in section 4):** change text INSIDE sections only. No `## ` heading is added, renamed, removed or reordered; "Not known yet" stays the unknown phrase; the three plan sections never contain that phrase; no `src/superclaude/` path, no "clickup", no `orca` command line. Under that rule no existing test needs an edit.

**What I verified.** I copied the skill folder, the three worker agents, `commands/issue.md` and the two issue test files into a temporary tree (`/tmp/bugref/tree`), put the proposed templates in, and ran pytest with the repo's own `.venv` (`uv run --project <ROOT> --no-sync pytest`, no change to ROOT). Result with the proposed templates: the 77 template-related tests selected by `-k` pass, same as with the originals (77 pass). Run on whole files, both the original and the proposed templates give 324 passed and 5 failed; the same 5 fail in both, because my partial copy lacks `ccsession-models.json` and a few other files (the error is `FileNotFoundError`; unrelated to templates). A mutation check (the words "Not known yet" put under `## Priority`) fails `test_issue_template_has_required_plan_sections[issue-bug-simple]` as designed. The pin logic of the new tests is therefore VERIFIED by a real pytest run on a temporary copy; the proposal is not applied to ROOT.

### 2.1 The changes

| # | Change (in both templates unless noted) | Before | After | New element adopted | Evidence it is worth it | What else would have to change |
|---|---|---|---|---|---|---|
| C1 | Header comment: one sentence asking for a certainty tag on the claims that matter | no tag | "Tag each claim in Current Behavior and Codebase Context (complex: also Attempted Solutions and Root Cause Analysis) VERIFIED (read or run by you), INFERRED or UNVERIFIED; never build on an UNVERIFIED claim." | Claim tags (`T1:19`) | Brief objective "Facts are checkable"; `template-research.md` A2 (keep the three tags, add an as-of time and a re-check command) and line 34 (arXiv 2512.21426: well-scoped, self-contained, unambiguous issues merge more). A consumer exists: the claim step's accuracy check starts from "assume the issue text is out of date" and checks each concrete claim (`issue-worker-t2.md:21`, `issue-worker-t1.md:21`); a tag tells it which claims someone already ran (INFERRED). | Nothing is pinned. To make workers follow it, add one sentence to line 24 of `issue-worker-t1.md`, `-t2.md` and `-t3.md` (see 2.3). |
| C2 | Version line: add the date it was read | `Version: <... or "Not known yet">` | `Version: <..., and the date you read it, or "Not known yet">` | "volatile" and a read date (`T1:19`, `T1:26`) | A version in a bug is the most perishable fact; a bug filed on one commit is read days later. | None. |
| C3 | Current Behavior: say "with a tag" | `<What happens now, as observed. ...>` | `<What happens now, as observed, with a tag. ...>` | Claim tags | Same as C1; ties the header rule to the section that holds the observation. | None. |
| C4 | Steps to Reproduce: one `Re-check:` line | numbered steps only | numbered steps, then `Re-check: <the command that shows the bug and the output that proves it, or "Not known yet">` | Re-check command with expected output (`T1:28-30`, `T1:54-56`) | `template-research.md` A2: an exact re-check command per fact (the k8s, Next.js and PyTorch bug templates pre-fill commands). Caution from the same note (line 34): arXiv 2512.21426 found a high "reproduction steps" score correlated with LOWER merge, so I add one line, not a section. Adapted: the new rule says READ-ONLY, but a reproduction may change state, so the placeholder does not say read-only (section 5, open question 2). | None. |
| C5 | Codebase Context: add a tag to each item | `each with a path:line` | `each with a path:line and a tag` | Claim tags | Old requirement (path:line) kept; the tag separates what the pass read (VERIFIED) from what it guessed. | None. |
| C6 | Related Issues: state and overlap | `#number links` | `#number links, each with its state and how it overlaps` | Related issues with state and overlap (`T1:42`) | The duplicate lookup already returns `number,title,state,url` (`refs/create.md:20`), so the state costs the worker nothing. "How it overlaps" prevents a duplicate from being read as a dependency. | None. |
| C7 | Fix approach: allowed files and diff size; rollback; stop-and-ask | repo, base branch, commands, steps | adds `Allowed files: <...>; keep the diff under <n> changed lines (an estimate).` after the repo line, and `Rollback: <how to undo the fix>. Stop and ask first if: <a change outside the allowed files, a GitHub write, or a re-check that contradicts this issue>.` after the steps | Scope guardrails, rollback and stop-and-ask (`T1:40`, `T1:36`, `T1:58-63`) | Brief objective "Scope is explicit"; `template-research.md` A5 (allowed path list, maximum diff size; Copilot agent-task template and Osmani) and line 33 (GitHub Docs: a good task gives directions on which files to change). Cost is one `git diff` check. | Update the definition of Fix approach at `refs/create.md:68` (see 2.3). Nothing pinned. The plan block grows from 846 to 1,243 characters and must stay identical in all four templates (see 2.4). |
| C8 | Test plan: a test that fails without the fix; the reviewer step as checkboxes | three plain bullets | the first bullet adds "including one that fails without the fix"; the third becomes two checkboxes, one with the proving command and what a pass looks like, one for tests, lint and sync | Done-when checkboxes with commands (`T1:44-48`); paired negative test (`T0:236`, item 4) | `template-research.md` A4 (acceptance criteria as checkboxes, each with a runnable command; spec-kit, Copilot agent-task, openfang) and line 33 (GitHub Docs: complete acceptance criteria). A test that fails without the fix is the cheapest guard against a fix that fixes nothing. | Update `refs/create.md:69`. Nothing pinned: the plan check only needs a non-empty body without "Not known yet" (`test_issue_protocol.py:744-775`), verified. |
| C9 | Complex only, Attempted Solutions: tag and reason | `What was already tried and what happened` | adds "each with a tag; for an idea ruled out, one checkable reason" | "Tried and wrong" and "Rejected" (`T1:34-35`) | `S-mapping.md` rows 30-31 and `template-research.md`: rejected ideas with a checkable reason stop the next agent re-trying them. | None. |
| C10 | Complex only, Proposed Solution: size, and options with reply codes | `The suggested fix` | `The suggested fix in one bullet and its size; when several fixes fit, one line per option with a reply code (D1-a, D1-b) and your pick marked as a suggestion, not a decision.` | Decision rows with reply codes and "the pick is a suggestion" (`T1:7-11`) | Brief objective "Decisions are first-class". OPTIONAL change: nothing in `/sc:issue --create` collects an answer (`refs/create.md:86`: the body is never shown for approval), so the codes only help the later session that picks the issue up. Drop C10 if the owner does not want decision codes in bug bodies; nothing else depends on it. | None. |
| C11 | Complex only, Root Cause Analysis: add a tag | `with path:line evidence` | `with path:line evidence and a tag` | Root causes tagged VERIFIED or INFERRED (`T0:136-138`) | A root cause is the claim most often wrong. | None. |

**Considered and not adopted, with the reason** (each reason is a requirement in section 4):

- The `[HUMAN]` and `[AGENT]` blocks, the TL;DR, the Pick-up note and the "Not verified" list: each needs a new `## ` heading or tag lines, which changes the pinned heading lists in four template stems (row 1) and the plan-sections-last rule (row 2). The claim step already produces the blind-reader material (`issue-summary.md` and `next-steps.md`, `SKILL.md:36-50`). Tags (C1) carry the "Not verified" idea without a list.
- The decision table and the cards comment: `--create` posts in one shot with no owner answer step (`refs/create.md:86`). C10 is the lightweight version.
- A fact register table: it would repeat Codebase Context and Steps to Reproduce.
- `N/A: <reason>` instead of "Not known yet": it touches at least 10 files (the four issue-body templates, `create.md`, the three workers, `SKILL.md`, the design doc) and one pinned constant (row 4). The two phrases mean different things (section 5, open question 1).
- Severity "worst case" wording: the Impact lines already serve as the Priority trigger.
- Glossary, diagram, alerts, emoji: decoration (`S-findings.md` rule 10); the old templates have none by design.

### 2.2 Sizes (`wc -m`, characters)

| File | Before | After | Change |
|---|---|---|---|
| `issue-bug-simple.md` | 2,402 | 3,129 | +727 (+30%) |
| `issue-bug-complex.md` | 3,180 | 4,177 | +997 (+31%) |
| Header comment, simple / complex | 456 / 457 | 603 / 646 | +147 / +189 |
| Plan block (Priority to Test plan), both | 846 | 1,243 | +397 |
| `##` headings, simple / complex | 12 / 20 | 12 / 20 | none |

`S-findings.md` section 8 set 2,210 to 2,402 for a simple template and about 3,180 for a complex one. These proposals put simple at about 1.3 times and complex at about 1.3 times that. The cheapest cuts if that is too much: C9, C10 and C11 (about 250 characters together in the complex file), then C6 and C2.

### 2.3 Prose that would change with it (none of it is pinned except where marked)

1. `src/superclaude/skills/sc-issue-protocol/refs/create.md:68` (Fix approach definition). Before: `- **Fix approach**: the ordered steps to do the work; for each step the files or components it touches (taken from the `/sc:analyze` pass); the SC commands or skills to run in order (for example `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`); and the repo and the base branch.` After: the same sentence, ending `...; the repo and the base branch; the allowed files and an estimated diff size; how to undo the change; and when to stop and ask first.`
2. `create.md:69` (Test plan definition). Before: `- **Test plan**: the tests to add or change, the regression gate (the full suite, lint and sync checks), and how a reviewer verifies the result.` After: `- **Test plan**: the tests to add or change (one of them fails without the fix), the regression gate (the full suite, lint and sync checks), and how a reviewer verifies the result, as checkboxes that each name the command.`
3. `issue-worker-t1.md:24`, `issue-worker-t2.md:24`, `issue-worker-t3.md:24`: insert after the pinned sentence (the one that ends `every other section keeps the "Not known yet" rule.`, which must stay verbatim and once per file, `test_issue_worker_agents.py:544`): `Tag each claim in the sections whose placeholder asks for a tag VERIFIED (you read it or ran it), INFERRED or UNVERIFIED; an INFERRED claim that is an assumption is also listed as "Assumption: <text>" under New material.`
4. `docs/designs/sc-issue-command.md:288`: add that the plan block also carries allowed files, rollback and stop-and-ask, and the test plan carries checkboxes (not pinned; no test reads the design doc).
5. Unchanged: `SKILL.md` (rows `45-48`), `commands/issue.md`, `refs/labels.md`, `draft-notes.md`, `create-review-comment.md`, every test file.

### 2.4 One optional new test (the smallest regression check for the change)

The plan block is identical in all four templates today (846 characters each, `S-findings.md` section 3) but nothing pins that. C7 and C8 grow it, so drift between bug-simple and bug-complex becomes easy. I ran this on the temporary tree: it passes on my two files and fails when one word in bug-complex's plan block is changed.

```python
def _plan_block(text: str) -> str:
    lines = text.splitlines()
    start = lines.index("## Priority")
    end = next(i for i, ln in enumerate(lines) if ln.startswith("<!-- sc:issue:create"))
    return "\n".join(lines[start:end]).strip()


def test_plan_block_is_identical_in_every_bug_template():
    blocks = {
        s: _plan_block(_text(TEMPLATES / f"{s}.md"))
        for s in ISSUE_TEMPLATES
        if s.startswith("issue-bug")
    }
    assert len(set(blocks.values())) == 1, sorted(blocks)
```

It belongs next to `test_issue_template_has_required_plan_sections` (`test_issue_protocol.py:784`). The FEATURE agent's proposal must produce the same plan block for the feature stems; drop the `startswith` filter once both agree. The shared plan block text is the part of the file below from `## Priority` down to the marker.

### 2.5 Full proposed text: `issue-bug-simple.md` (3,129 characters)

(The outer fence has four backticks because the template holds its own code block.)

````markdown
<!-- /sc:issue bug template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each claim in Current Behavior and Codebase Context VERIFIED (read or run by you), INFERRED or UNVERIFIED; never build on an UNVERIFIED claim. -->

## Bug Summary

<One or two sentences: what is broken and where. Write "Not known yet" when nothing is known.>

## Environment (OS, version)

- OS: <operating system and version, or "Not known yet">
- Version: <SuperClaude / package version, branch or commit, and the date you read it, or "Not known yet">

## Current Behavior

<What happens now, as observed, with a tag. Write "Not known yet" when nothing is known.>

## Expected Behavior

<What should happen instead. Write "Not known yet" when nothing is known.>

## Steps to Reproduce

1. <First step, or "Not known yet">

Re-check: <the command that shows the bug and the output that proves it, or "Not known yet">

## Impact Assessment (Severity, Blast Radius)

- Severity: <low | medium | high | critical, with a one-line reason, or "Not known yet">
- Blast Radius: <who or what is affected, or "Not known yet">

## Error Messages

```text
<Exact error output, or "Not known yet">
```

## Codebase Context (from `/sc:analyze`)

<Files, symbols and behaviour the codebase pass found, each with a path:line and a tag, or "Not known yet">

## Related Issues

<Related or possibly duplicate issues as #number links, each with its state and how it overlaps, or "Not known yet">

## Priority

<Exactly one of Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger of the rule it follows in the Priority rule set of the skill (refs/create.md). Never blank.>

## Fix approach

Repo: <owner/repo>. Base branch: <branch>.

Allowed files: <repo-relative paths the fix may change>; keep the diff under <n> changed lines (an estimate).

Commands, in order: <the SC commands or skills to run, for example /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.

Steps, in order:

- Step 1: <what to do, and the files or components it touches (from /sc:analyze)>
- Step 2: <the next step, with the files or components it touches>

Rollback: <how to undo the fix>. Stop and ask first if: <a change outside the allowed files, a GitHub write, or a re-check that contradicts this issue>.

## Test plan

- Tests to add or change: <test files and test names, including one that fails without the fix, or the manual check when no automated test fits>
- Regression gate: <the full test suite, lint and sync checks that must pass>
- How a reviewer verifies:
  - [ ] <the command that proves the bug is gone, and what a pass looks like>
  - [ ] <the tests, lint and sync checks pass: the commands>

<!-- sc:issue:create template=issue-bug-simple -->
````

### 2.6 Full proposed text: `issue-bug-complex.md` (4,177 characters)

````markdown
<!-- /sc:issue bug template (complex). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each claim in Current Behavior, Codebase Context, Attempted Solutions and Root Cause Analysis VERIFIED (read or run by you), INFERRED or UNVERIFIED; never build on an UNVERIFIED claim. -->

## Bug Summary

<One or two sentences: what is broken and where. Write "Not known yet" when nothing is known.>

## Environment (OS, version)

- OS: <operating system and version, or "Not known yet">
- Version: <SuperClaude / package version, branch or commit, and the date you read it, or "Not known yet">

## Current Behavior

<What happens now, as observed, with a tag. Write "Not known yet" when nothing is known.>

## Expected Behavior

<What should happen instead. Write "Not known yet" when nothing is known.>

## Steps to Reproduce

1. <First step, or "Not known yet">

Re-check: <the command that shows the bug and the output that proves it, or "Not known yet">

## Impact Assessment (Severity, Blast Radius)

- Severity: <low | medium | high | critical, with a one-line reason, or "Not known yet">
- Blast Radius: <who or what is affected, or "Not known yet">

## Error Messages

```text
<Exact error output, or "Not known yet">
```

## Codebase Context (from `/sc:analyze`)

<Files, symbols and behaviour the codebase pass found, each with a path:line and a tag, or "Not known yet">

## Related Issues

<Related or possibly duplicate issues as #number links, each with its state and how it overlaps, or "Not known yet">

## Frequency

<Always, intermittent (how often), or once. Write "Not known yet" when nothing is known.>

## User Impact

<What users cannot do or get wrong because of this bug, or "Not known yet">

## Business Impact

<Cost, delay or risk to the project, or "Not known yet">

## Cascading Effects

<Other components or workflows this bug breaks or degrades, or "Not known yet">

## Logs and Stack Trace

```text
<Relevant log lines or stack trace, or "Not known yet">
```

## Attempted Solutions

<What was already tried and what happened, each with a tag; for an idea ruled out, one checkable reason; or "Not known yet">

## Proposed Solution

<The suggested fix in one bullet and its size; when several fixes fit, one line per option with a reply code (D1-a, D1-b) and your pick marked as a suggestion, not a decision. Or "Not known yet">

## For Development Team (Root Cause Analysis)

- Root Cause Analysis: <the mechanism that causes the bug, with path:line evidence and a tag, or "Not known yet">

## Priority

<Exactly one of Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger of the rule it follows in the Priority rule set of the skill (refs/create.md). Never blank.>

## Fix approach

Repo: <owner/repo>. Base branch: <branch>.

Allowed files: <repo-relative paths the fix may change>; keep the diff under <n> changed lines (an estimate).

Commands, in order: <the SC commands or skills to run, for example /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.

Steps, in order:

- Step 1: <what to do, and the files or components it touches (from /sc:analyze)>
- Step 2: <the next step, with the files or components it touches>

Rollback: <how to undo the fix>. Stop and ask first if: <a change outside the allowed files, a GitHub write, or a re-check that contradicts this issue>.

## Test plan

- Tests to add or change: <test files and test names, including one that fails without the fix, or the manual check when no automated test fits>
- Regression gate: <the full test suite, lint and sync checks that must pass>
- How a reviewer verifies:
  - [ ] <the command that proves the bug is gone, and what a pass looks like>
  - [ ] <the tests, lint and sync checks pass: the commands>

<!-- sc:issue:create template=issue-bug-complex -->
````

The temporary copies are `/tmp/bugref/p2/issue-bug-simple.md` and `/tmp/bugref/p2/issue-bug-complex.md` (temporary; they vanish with /tmp, the text above is the record).

## 3. Proposed refactors to the NEW templates (T0, T1, T2)

Purpose of the pair (VERIFIED, section 1): a defect arrives reproducible, prioritised and with a plan, so an executor only executes. The question here is what the new family should learn from that. I went through every item the brief named and decided each one; the table is the answer. Result: one adopted (Priority), three adapted (fix plan, test plan, unknown-part rule), three deliberately not adopted (effort and complexity, labels in the body, the create-review step), plus three fixes I found on the way (T0 has no markers, T0 holds paths that fail the skill-folder tests, T0 has no defect slots).

| Brief's item | What the old pair does (path:line) | Decision | Where in the new family |
|---|---|---|---|
| A Priority rule | Exactly one of Urgent, High, Medium, Low plus the trigger it meets; the rule set is defined once (`refs/create.md:73-82`); required, never blank (`:65`) | **Adopt** | T0 Metadata, a `**Priority.**` line in T1 and a `**Priority.**` line in T2, each pointing at the same rule set. The new family has no urgency field, so a backlog (T2's purpose) cannot be ordered from the body. The rule stays defined once; the new templates point at it, as the old ones do (`S-findings.md` rule 8). |
| A fix plan | Ordered steps, files per step, command chain, repo and base branch (`create.md:68`) | **Adapt** | A `Steps:` item under "Proposed" in T1 and T0, OPTIONAL, written only "once the decisions are answered" (`N/A: steps wait for D<m>` otherwise). The new family deliberately forbids acting before the owner answers (`T1:52`), so steps cannot be mandatory as they are in the old pair. |
| A test plan | Tests to add or change, regression gate, reviewer steps (`create.md:69`) | **Adapt** | T1's second Done-when box gains "with one test that fails without the change". T0 already says "new tests, with a paired negative test" (`T0:236`, item 4), so T0 needs no change. |
| Effort and complexity | Not in the bug pair. Complexity is a GitHub field set from the depth (`refs/labels.md:28-36`); the feature-complex body has an Effort Estimate section (`S-findings.md` section 2) | **Do not adopt** | The new family chooses its tier by number of decisions, not by effort. Complexity belongs in the GitHub field, set by the filer, never repeated in the body (two sources of truth). T0 Metadata is changed to say so (E5). |
| Labels (and issue type) | `bug` or `enhancement` label, type Bug, set from `--mode` (`labels.md:9-26`), never from the body (`create.md:36`) | **Do not adopt in the body; fix T0** | T0 Metadata carries "Type" and "Suggested label" (`T0:102`). That duplicates GitHub fields and can disagree with them. E5 removes both and says the filer sets them. T1 and T2 have none (`S-mapping.md` row 21). |
| The create-review step | A marked pushback comment, posted only at standard or deep depth when the filer's flags and a worker's choice differ (`create.md:98`; template `create-review-comment.md:1-10`). It compares `--mode` and `--type`; it never looks at the body. | **Do not adopt now** | Its nearest new-family idea is "the agent's pick is a suggestion". A tier-fit check (does the body carry more decisions than its tier allows?) would be a separate, marked comment, not template text. Not needed until the new family is routed through `/sc:issue` (section 5, open question 4). |
| The unknown-part rule | "Not known yet" for unknown intake; plan sections must state an assumption instead (`create.md:57,65`) | **Adapt (one added sentence)** | The old phrase means "applies, but nobody knows". `N/A: <reason>` means "does not apply". The new family has only the second, so "unknown" has no wording and invites a guess, which the new family forbids. I add `N/A: not known yet` (T0 fill guide item 2, T1 header comment). It keeps one pattern (`N/A:`), and a script can search for the three words. |
| (found on the way) Closing marker | `<!-- sc:issue:create template=<stem> -->` as the last line; comments carry markers so a script can find and edit them (`SKILL.md:90`, "Post or edit (by marker)"; `cli/issue_pipeline/complete.py:312-318` (`_marker_present`) and `cli/issue_watch/github.py:66` match comments by marker) | **Fix T0** | T0 has no body marker and its cards comment has none (E3, E4). The cards comment is the one that must be edited after every answer (`T0:44`: "update the heading counts, this index and the settled table"), so it needs a marker most. T1 and T2 already end with one. |
| (found on the way) Paths that fail the skill-folder tests | `test_issue_protocol.py:972-983` rejects `src/superclaude/` in any file of the skill folder | **Fix T0** | T0 line 277 holds `src/superclaude/` and `/home/coder/...`. E6 makes it portable. Verified by my pin-logic script: the original T0 fails three checks (no body marker, a `src/superclaude/` path, no cards marker); the proposed T0 passes all. |
| (bug-specific) Defect facts | Environment, error text, reproduction are named slots in the old pair (section 1, rows 2, 5, 7) | **Add to T0 only, as one sentence** | T0 fact register: "For a defect, add rows for the version and environment (with the date read), the exact error text and the command that reproduces it." T1 and T2 are at the top of their size bands, so I did not add it there; the filer of a bug can include the same sentence in the instruction that calls the template (rule 14 of `S-findings.md`). |

### 3.1 Sizes and the bands chosen earlier

| File | Before | After | Change | Band from `S-findings.md` section 8 |
|---|---|---|---|---|
| T0 | 26,152 | 27,084 | +932 | none set |
| T1 | 4,519 | 4,891 | +372 | 3,400 to 4,600: **over by 291 (6%)** |
| T2 | 1,077 | 1,204 | +127 | 800 to 1,200: **over by 4** |

T1 is over its band. If the band holds, cut in this order: the Steps clause (about 120 characters), then "or `N/A: not known yet` when it has something nobody knows" (about 50), then the Priority pointer path (about 60), and keep the Priority word list. T2's 4 characters are the pointer path; shorten the placeholder to `<Urgent, High, Medium or Low, then the trigger it meets (rules: refs/create.md).>` if the band is strict. Whether to accept the overrun is the owner's call.

### 3.2 What I checked

- Every replacement matched exactly once in the original text (script `/tmp/bugref/apply_new.py` stops otherwise).
- T2 as `ISSUE-BACKLOG.md`: the pin logic of `tests/cli/test_issue_body_templates.py:38-54` (exactly four `#` lines, the line under each not blank and not a heading, no "execution key" or "clickup") passes before and after. VERIFIED by a hand-run replica (`/tmp/bugref/check_new.py`), not by pytest, because that test installs from the real package.
- T1 and T2 as skill-folder templates: last non-empty line equals the marker, no "clickup", no `{owner}/{repo}`, no `src/superclaude/`, no `orca` command line, no old `summary.md` names. Pass, same method.
- T0: the original fails three of those checks; the proposed one passes (above).
- Not checked: any live use of the templates, a GitHub render, and whether the owner wants any of this.

### 3.3 T0: exact change as a unified diff

T0 is 27,084 characters after the change, and 26,152 of them are unchanged text, so I give the exact `diff -u` instead of pasting the file again (this is a deliberate departure from "full proposed text"; the diff reproduces the full text with `patch`). The eight edits are: E1 (fill guide item 2, unknown phrase), E2 (fill guide item 9, markers), E3 (body marker), E4 (cards comment marker), E5 (Metadata: Priority in, Type and label out), E6 (portable repo ban), E7 (Steps under PROPOSED), E9 (defect sentence in the fact register). (There is no E8: I dropped it because T0 item 4 already asks for a paired negative test.)

````diff
--- orig/T0-skeleton.md
+++ new/T0-skeleton.md
@@ -2,13 +2,14 @@
 
 **FILL GUIDE (read first; delete this guide and every guidance sentence before posting)**
 1. Copy PART 1 into the issue body and PART 2 into the first comment. Replace every `{{...}}` token with the case content. Keep every heading, table column, tag, alert and hidden comment marker exactly as written.
-2. Each section and token is marked REQUIRED or OPTIONAL inside its `{{...}}`. When a block has nothing to say, keep the block and write `N/A: <reason>`. Never guess, never delete the block.
+2. Each section and token is marked REQUIRED or OPTIONAL inside its `{{...}}`. When a block has nothing to say, keep the block and write `N/A: <reason>`. Never guess, never delete the block. When a fact exists but nobody knows it yet, write `N/A: not known yet` (the old `/sc:issue` templates write "Not known yet"; same idea).
 3. `{{repeat for each ...}}` means copy that row, card or item once per case item. Keep IDs (F1, D1, S1, C1) stable and in order.
 4. Size limits: a GitHub issue body is at most 65,536 characters, and so is each comment. The filed example was 49,835 (body) and 14,006 (comment).
 5. The body links the cards comment by its heading, so the comment must start with exactly `## 🗳️ Decision cards D1 to D{{N}}`.
 6. Nothing is posted to GitHub without the owner's typed go in chat.
 7. Plain English, no em dashes, every code or label explained where it first appears. Only Owner answer, Owner ruling and Owner direction may be called "decided".
 8. Every fact gets an ID, a recheck command and a Kind (stable or volatile); every claim is tagged VERIFIED, INFERRED or UNVERIFIED.
+9. The body ends with `<!-- sc:issue:create template=issue-full -->` as its last non-empty line, and the cards comment ends with `<!-- sc:issue:decision-cards -->`, so a script can find and edit each by its marker (as `/sc:issue` does for its other comments).
 
 ---
 
@@ -99,7 +100,7 @@
 
 ### Quick reference (REQUIRED)
 
-**Metadata.** Type: {{bug / feature / docs / tooling / other, with the area}}. Component: {{component or command affected}}. Projects affected: {{list, or N/A: one project}}. Suggested label: {{label}}. Base branch: {{branch, or open (D<n>) when a card decides it}}. Written {{date}} by {{authors}}.
+**Metadata.** Priority: {{REQUIRED. Urgent, High, Medium or Low, then a colon and the trigger it meets in the Priority rule set of `~/.claude/skills/sc-issue-protocol/refs/create.md`}}. Component: {{component or command affected}}. Projects affected: {{list, or N/A: one project}}. The issue type, label and Complexity are GitHub fields set by whoever files the issue; do not write them here. Base branch: {{branch, or open (D<n>) when a card decides it}}. Written {{date}} by {{authors}}.
 
 | | Goals | Non-goals (do not do here) |
 |---|---|---|
@@ -111,7 +112,7 @@
 
 **Guardrails for {{Part A, or the part that changes files}}.** (a) Allowed files: {{REQUIRED. exact repo-relative paths, or N/A: no file changes}}, plus whatever `make sync-dev` regenerates under ignored paths. (b) Keep the diff small: {{REQUIRED. what the change is, with a proposed size limit in changed lines}}; a larger diff needs the owner's word. (c) No secrets, tokens or personal data in the body, the diff or any comment.
 
-**Fact register** (re-run the command; "volatile" facts change within hours).
+**Fact register** (re-run the command; "volatile" facts change within hours). For a defect, add rows for the version and environment (with the date read), the exact error text and the command that reproduces it.
 
 | ID | Fact | Recheck | Kind |
 |---|---|---|---|
@@ -141,7 +142,7 @@
 
 - **Tried and wrong.** {{REQUIRED. what was tried and why it failed. If nothing: N/A: nothing tried}}
 - **REJECTED: {{repeat for each rejected idea: name of the idea}}.** Why: {{reasons, each checkable}}
-- **PROPOSED ({{size, for example smallest, needs the owner's go}}): {{the proposed fix, one bullet}}.** {{what it must do, in plain words}}
+- **PROPOSED ({{size, for example smallest, needs the owner's go}}): {{the proposed fix, one bullet}}.** {{what it must do, in plain words}} Steps, once the decisions are answered: {{OPTIONAL. 1. ... 2. ..., each with the files it touches; or N/A: steps wait for D<n>}}
 - **OPTIONAL: {{OPTIONAL. an extra change that is not part of the proposal. If none: N/A: none}}**
 
 **Drawbacks of the proposed fix (INFERRED).**
@@ -274,7 +275,7 @@
 **Forbidden (a "do not" list for any agent):**
 - Any GitHub write (comment, label, Project field, issue edit, close) without the owner's typed go in chat for that exact action. No push, no merge. Pull requests only through `/sc:pr-submit --monitor 3` against `{{owner/repo of the fork}}`; never touch `{{upstream owner/repo, or N/A: no upstream}}`; never bare `gh pr create`; no Orca `--issue` or `--pr` flags for this repo.
 - {{OPTIONAL. repeat for each case-specific ban: commands that must not run, state files and directories that must not be edited, live sessions and terminals that must not be touched, designs that must not be added. If none: N/A: none}}
-- Do not edit `/home/coder/.claude/` files. Do not stage any `.claude/` path (only `.claude/settings.json` is tracked), and never `git add -f` there. Edit `src/superclaude/`, then `make sync-dev`.
+- Do not edit installed copies under `~/.claude/`. Do not stage ignored `.claude/` paths, and never `git add -f` there; edit the source copy the project's CLAUDE.md names, then run its sync command.
 - {{OPTIONAL. case-specific "do not edit" list (for example a bullet that another issue owns). If none: N/A: none}}
 - Do not create a worktree for yourself (every Orca worktree gets an agent from its creator).
 - Do not ask the owner to write a file. No Artifacts. Do not default to an Opus model for helper agents. Use `uv run`; never bare `python` or `pip`.
@@ -299,6 +300,8 @@
 
 *Written by AI agents on {{date}}; only the facts marked VERIFIED were re-run. Layout evidence: {{path to the layout research note, or N/A: none}}.*
 
+<!-- sc:issue:create template=issue-full -->
+
 ---
 
 # PART 2: DECISION-CARDS COMMENT SKELETON
@@ -354,3 +357,5 @@
 If you wait or do not answer: {{REQUIRED. the default outcome and whether the card stays open}}.
 
 </details>
+
+<!-- sc:issue:decision-cards -->
````

To rebuild the proposed T0: save the hunk text above as a patch file and run `patch T0-skeleton.md < that.patch`; or rerun `/tmp/bugref/apply_new.py` while /tmp still exists.

### 3.4 T1 (Standard): full proposed text (4,891 characters)

````markdown
<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say, or "N/A: not known yet" when it has something nobody knows; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. -->

## [HUMAN]

**TL;DR.** <REQUIRED. Three sentences in plain English: what is wrong or needed, **what the reader is asked to do** (bold it), and what is built so far or what is not changing.>

**Decisions: <n> open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do. Write "N/A: no open decision" instead of the table when there is none.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | <REQUIRED. The question in one plain sentence.> | `D1-a`: <option>. `D1-b`: <option>. `D1-c`: leave it as it is. | `D1-a`, because <reason> (<authority label>) | OPEN or ANSWERED (<date>, <the owner's words>). <"N/A: no dependency", or "moot unless D<m> is D<m>-a"> |

*Written <date> by <who>.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, <date and time, UTC>), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Priority.** <REQUIRED. Urgent, High, Medium or Low, then a colon and the trigger it meets in the rule set of `~/.claude/skills/sc-issue-protocol/refs/create.md`.>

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
- **Proposed.** <REQUIRED. The change in one bullet and its size. Add "Drawback:" (one sentence) and "Rollback:" (how to undo it, or "N/A: nothing changed yet"), then "Steps:" (once the decisions are answered, each with its files, or "N/A: steps wait for D<m>").>

## Relevant files and links

- Repo: <owner/repo>. Base branch: <branch>. Allowed files: <REQUIRED. Exact repo-relative paths, or "N/A: no file changes">; keep the diff under <n> changed lines.
- <path or link>: <OPTIONAL, repeat. What it is for here, and what must not be edited.>
- Related issues and pull requests: <#number with its state and how it overlaps, or "N/A: none">.

## Done when

- [ ] <REQUIRED. A checkable condition with the command that proves it: `<command>`.>
- [ ] <Tests, lint and sync pass: `<command>`, with one test that fails without the change. Only the allowed files changed: `git diff --cached --name-only`.>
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

### 3.5 T2 (Lite): full proposed text (1,204 characters)

````markdown
<!-- Lite issue body (backlog). Copy to a temporary file, fill every placeholder (REQUIRED unless it says OPTIONAL) and keep every heading. Write "N/A: <reason>" for a part with nothing to say; never guess. Nothing is posted without the owner's typed go in chat. -->

**TL;DR.** <One sentence: what is needed and **what the reader must do**.>

**Priority.** <Urgent, High, Medium or Low, then the trigger it meets (`~/.claude/skills/sc-issue-protocol/refs/create.md`).>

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
<what the next person or agent must know before starting, and what not to do without the owner's typed go>

<!-- sc:issue:create template=issue-lite -->
````

### 3.6 Do the old bug templates stay? My view

Yes, they stay, and I agree with the recommendation on issue 921 as the brief states it (Lite replaces `ISSUE-BACKLOG.md`; Standard and Full are new files; `/sc:issue`'s bug and feature templates are not replaced). Reasons, each from section 4: the bug pair is a one-shot, ownerless form whose posting step shows nothing for approval (`create.md:86`), so the new family's owner-answer machinery has nothing to attach to; its headings, marker and plan sections are pinned (rows 1 to 3); and its "Not known yet" rule is written into six prose files and a test constant (rows 4 and 5). What the bug pair should take from the new family is section 2's eleven small in-section changes. What the new family should take from the bug pair is section 3's table.

## 4. Requirements audit

How this was checked (all VERIFIED unless a row says INFERRED): I read the two old templates, `refs/create.md`, `refs/labels.md`, `refs/tiers.md`, the three worker agents, `SKILL.md` (template table and create steps), `commands/issue.md`, the design doc, `tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_worker_agents.py`, `tests/commands/test_issue_command.py` and `tests/cli/test_issue_body_templates.py`. I grepped `src/superclaude/**/*.py` for the heading names, "Priority", "Not known yet", "issue-body" and "sc:issue:create" (no run-time reader found; the only hits were unrelated "## Summary" lines in `cli/audit/`, and "Priority" in install comments and a swarm docstring), and grepped `tests/` for the template stems (only `test_issue_protocol.py`, `test_issue_worker_agents.py`, `test_issue_create_question_scenarios.py` (scenario prose only), `test_issue_command.py` and `test_brief.py` (reads `issue-summary.md`, not a body template)). Line numbers are from the live files read on 2026-11-27.

Short answer: **nothing in code parses an issue body.** Every body requirement is held by tests that read the template files as text, and by prose in `refs/create.md`, the three worker agents, `SKILL.md`, `commands/issue.md` and the design doc. So a change breaks either a test (loudly) or a prose rule (silently, as a worker told to do one thing while the template says another).

| # | Element | Defined (path:line) | What depends on it (path:line) | What breaks if it changes | Tag |
|---|---|---|---|---|---|
| 1 | Heading names and their order. Simple has 12 `## ` headings, complex 20 (a heading here is a line that starts with `## `). | `issue-bug-simple.md:3,7,12,16,20,24,29,35,39,43,47,58`; `issue-bug-complex.md`: the same nine intake headings, then `43,47,51,55,59,65,69,73` (the eight extras), then `77,81,92` | `tests/skills/test_issue_protocol.py:46-57` (BUG_SIMPLE), `58-71` (BUG_COMPLEX), `97-102` (ISSUE_TEMPLATES), `739-741` (`headings(text) == expected`; `headings()` is `123-124`, it keeps every line starting `## `). Prose copy, not tested: `docs/designs/sc-issue-command.md:283-284`. No test reads the design doc (grep of `tests/` for `sc-issue-command`: no match). | Rename, add, drop or reorder any `## ` line and `test_issue_template_headings_in_order[issue-bug-*]` fails. A stray `## ` line inside the body (for example inside a code block) also counts. The design doc table goes stale without a test failing. | VERIFIED |
| 2 | The last three headings `## Priority`, `## Fix approach`, `## Test plan`: each once, in that order, last, non-empty, and never containing the words "Not known yet" in their body. | `issue-bug-simple.md:43-62`; `issue-bug-complex.md:77-96` | `test_issue_protocol.py:44` (PLAN_SECTIONS), `744-775` (`plan_section_problems`: a section body runs from the line after its heading to the next `## ` line or the next line starting `<!-- sc:issue:create`), `784-811` (three mutation tests). Prose: `refs/create.md:61-71`; `SKILL.md:45-48` ("ends with the required Priority, Fix approach and Test plan sections"); agents `issue-worker-t{1,2,3}.md:24` and `:34`; design doc `:223`, `:288` (issue 651). | The check reads the TEMPLATE text, so the placeholder text under these three headings must not contain "Not known yet", even as an instruction ("never write Not known yet" would fail it). Adding any `## ` heading after `## Test plan` fails the "last three headings" check. Adding text inside the sections is fine. | VERIFIED |
| 3 | Closing marker line `<!-- sc:issue:create template=<stem> -->`, the last non-empty line. | `issue-bug-simple.md:64`; `issue-bug-complex.md:98` | `test_issue_protocol.py:103-108` (POSTED_MARKERS, one per stem), `725-727` (`last_nonempty_line(text) == marker`, helper at `119-120`); it also ends the Test plan body (`:764`). Run-time reader: none found in `src/superclaude/**/*.py`. The issue watcher's marker is a different one (`<!-- sc:issue:claim -->`, `cli/issue_watch/github.py:66`) and it is matched on comments, not on the body. | A different stem, a trailing line after it, or a missing line fails the test. A new template needs its own stem entry in the test dict. Nothing at run time uses the marker. | VERIFIED (test), INFERRED (no run-time reader, from the empty grep) |
| 4 | The fixed phrase "Not known yet" for unknown intake, and its exception (the three plan sections state a labelled assumption instead). | Header comment `issue-bug-*.md:1`; placeholders, for example `issue-bug-simple.md:5,9,10,14,18,22,26,27,32,37,41`; rule text `refs/create.md:57` and `:65`; agents `issue-worker-t1.md:24,34`, `-t2.md:24,34`, `-t3.md:24,34`; `SKILL.md:102`; design doc `:223`. Sibling templates use the same phrase: `accuracy-check-comment.md:12,18`, `issue-summary.md:14`, `scout-report.md:7`. | `tests/skills/test_issue_worker_agents.py:34-40` (PLAN_SECTIONS_RULE, which contains the words `every other section keeps the "Not known yet" rule`), `41` (the carve-out phrase "does not apply to the three required plan sections"), `517-531` (`plan_rule_problems` on every worker file), `540-559` (mutation tests); `test_issue_protocol.py:814-819` (the same sentence must be in `refs/create.md`); `771-772` (plan sections must not say it). | Replacing the phrase (for example by `N/A: <reason>`) in the old family means editing in one change: all four issue-body templates, `create.md:57,65`, the three agent files (two lines each), `SKILL.md:102`, the design doc `:223`, and the test constant `test_issue_worker_agents.py:34-40` (which also pins `create.md`). The three sibling templates would then disagree with the issue bodies. Leaving it and adding `N/A` beside it gives workers two phrases for one idea. | VERIFIED |
| 5 | The plan-section rule sentence, verbatim, exactly once per file. | `refs/create.md:65`; each worker file, line `:24` | `test_issue_worker_agents.py:524-531`, `544-548` (`text.count(PLAN_SECTIONS_RULE) == 1` in each worker), `555-559` (carve-out phrase exactly once); `test_issue_protocol.py:816` (in `create.md`). | Any rewording of that one sentence needs the constant and four files (create.md and three workers) to change together. A second copy of the sentence in a worker file fails `count == 1`. | VERIFIED |
| 6 | Priority rule set: levels Urgent, High, Medium, Low, each with a trigger; "choose the highest level whose trigger the issue meets". | `refs/create.md:73-82` (table rows `77-80`); templates `issue-bug-*.md:43-45` point at it | `test_issue_protocol.py:814-819` (regex `^\| (Urgent\|High\|Medium\|Low) \| (.+) \|$`, levels in that order, each trigger non-empty); worker texts `issue-worker-t{1,2,3}.md:24` (one of the four words plus a reason that "names a trigger of the Priority rule set"). In code: no reader of the Priority word (grep of `src/superclaude/**/*.py`: only `cli/install_*.py` comments and `cli/swarm/recipes/custom.py:83`). | Rename a level, change the row format or reorder and the test fails. The rule lives once in `create.md`; a copy in a template drifts. No GitHub Project field is set from it. | VERIFIED |
| 7 | Fields that become GitHub fields: mode label, issue type, Complexity. | Not in the old bug template at all. `refs/labels.md:9-14` (label `bug`), `16-26` (type Bug for every bug), `28-36` (Complexity: quick=Simple, standard=Medium, deep=Complex); `refs/create.md:36,38,92-97`; `flags.md` from `flags-decision.md`. The title prefix `[BUG] ` is `create.md:94` (design default D21). | They come from the `--mode`, `--type` and `--depth` flags, never from the body (`create.md:36`, `labels.md:18,30`). `SKILL.md:100` and the design doc `:211` say the same. | A body line named Complexity or Priority would be a second source of truth beside the GitHub field. The old feature-complex template already has "Effort Estimate (hours) and Complexity" (S-findings section 2); the bug pair has none. Changing the bug body cannot break the field writes. | VERIFIED |
| 8 | Header comment (one line): "Copy to `<D>/issue-body.md` ... Keep every heading ... Write 'Not known yet' ... exception ...". | `issue-bug-*.md:1` (456 and 457 characters per `S-findings.md` section 5) | No test pins its wording (grep of `tests/` for `Copy to <D>` and `Keep every heading`: no match). Workers are told by their own files to start from the template and "fill it in place; never invent a format" (`issue-worker-t2.md:32`, same line in t1 and t3). The orchestrator posts the whole file: `gh issue create ... --body-file <D>/issue-body.md` (`create.md:94`). | Nothing fails if the wording changes. The comment is invisible in the rendered issue but stays in the stored body (INFERRED: no step deletes it; `create.md:57` and the agents say nothing about removing it). The "Keep every heading" and "Not known yet" instructions exist in two places (header comment and worker files); change both or neither. | VERIFIED (no pin), INFERRED (posted with the body) |
| 9 | Placeholder style: angle brackets, one line, ending with the empty form; short lists as `Label: <...>`; two example rows. | `issue-bug-simple.md:5-62` | No test checks for leftover `<...>` in a filled `issue-body.md`; nothing at run time rejects a body that still holds a placeholder. | A new placeholder style (for example `REQUIRED`/`OPTIONAL` tokens or `{{...}}`) has no checker either; a leftover would be posted. | INFERRED (from the absence of a check in the files read) |
| 10 | Template inventory: every `templates/*.md` is named in `SKILL.md`, and every named path exists. | `SKILL.md:36-50` (the files table; rows `45-48` are the four issue-body templates) | `test_issue_protocol.py:147-157` (`on_disk - named == []`). Also `test_issue_worker_agents.py:498-503` scans every `templates/*.md` for the old `summary.md` references. | Adding a template file without a `SKILL.md` row fails; so does a row for a missing file. A template that contains `` `summary.md` ``, `<D>/summary.md` or `templates/summary.md` fails the second scan. | VERIFIED |
| 11 | Template selection: mode picks feature or bug, depth picks simple (quick, standard) or complex (deep). | `refs/create.md:40-47` (Wave 3), `49-55` (Wave 4 worker per depth); `SKILL.md:101`; `commands/issue.md:41` ("Picks the feature or bug template"); design doc `:213`, `:281-286` | Not pinned by a test (the stems appear in `tests/` only at `test_issue_protocol.py:98-99`). Worker per depth: `create.md:51-55`, `tiers.md:13-15`. | A third bug template (for example a Standard one) needs a row in `create.md` Wave 3, `SKILL.md:36-50` and `:101`, the design doc, `commands/issue.md:41`, and a new stem in `test_issue_protocol.py:97-108`. | VERIFIED (read), INFERRED (no test on the Wave 3 table) |
| 12 | The sentence "its four templates replace the `ISSUE-HANDOFF.md` / `ISSUE-BACKLOG.md` instruction of rule 10". | `commands/issue.md:21` (and `:17` says "one of four templates"); `SKILL.md:18,20`; design doc `:18,59,288,472` (default D26) | `tests/commands/test_issue_command.py:16-20` (RULE_10_LINE) and its use at `:270` (the line must appear in both the command file and `SKILL.md`). | Adding or removing an issue-body template changes "four". The test constant, `issue.md:17,21`, `SKILL.md:18,20` and the design doc must change together. | VERIFIED |
| 13 | No "clickup" text in any issue-body template; no `{owner}/{repo}` placeholder; no `src/superclaude/` path anywhere in the skill package. | n/a (negative rules) | `test_issue_protocol.py:822-824` (lower-cased template text has no "clickup"); `953-958` (no literal `{owner}/{repo}` in any skill file); `972-983` (no `src/superclaude/` in any file under the skill folder, templates included). Repo rule: CLAUDE.md "Never Hardcode `src/superclaude/` Paths in Installed Primitives". | A new template that holds `src/superclaude/` (T0 line 277 does) fails if it is placed in the skill's `templates/` folder. | VERIFIED |
| 14 | No `orca` command line with a link or agent flag in any markdown file of the skill (templates included). | n/a | `test_issue_protocol.py:516-529` (regex `\borca (?:status\|worktree\|agent\|terminal\|repo)\b`, lower-case `orca`; flags `--issue`, `--pr`, `--model` and others refused). | A template line such as `orca worktree create --issue 1` fails. T0 writes "Orca" with a capital O, which the regex does not match; the safe form is to avoid command lines in templates. | VERIFIED |
| 15 | What the three worker agents are told to do with a template. | `issue-worker-t3.md:24` (quick body), `issue-worker-t2.md:24` (standard body), `issue-worker-t1.md:24` (deep body); shared rules `:32` (copy the named template, fill in place, never invent a format), `:34` (No invented facts, with the plan-section carve-out) | `test_issue_worker_agents.py:127` (the files must name `~/.claude/skills/sc-issue-protocol/templates/`), `517-559` (plan rule), `359-363` and `496-503` (no worker file name or template text may use the old `summary.md` names). | Each worker: run `/sc:analyze` at its depth, fill the chosen template into `<D>/issue-body.md` keeping every heading, write "Not known yet" where unknown, fill Priority, Fix approach and Test plan from the pass with an assumption instead of "Not known yet", write `draft-notes.md`. A template that asks for something no worker file mentions (tags, re-check commands, options) is not enforced by any worker. | VERIFIED |
| 16 | `draft-notes.md` and the contradiction rule. | `templates/draft-notes.md:3-15`; `refs/create.md:57` (New material versus Contradictions), `84-86` (the question rule); `SKILL.md:102` | `tests/skills/test_issue_create_question_scenarios.py` (question counts per scenario; its mentions of "Fix approach" and "Test plan" at `:263,268,450` are scenario text, not template pins); `tests/commands/test_issue_command.py:273-300` (command and skill agree on the question). | Assumptions are listed as `Assumption: <text>` under New material. If a new template tags claims INFERRED or UNVERIFIED inside the body, the same fact is recorded twice (body tag and draft note). Not a failure; a duplication to design around. | VERIFIED |
| 17 | The create-review comment. | `templates/create-review-comment.md:1-10` (flag table for `--mode` and `--type`, marker `<!-- sc:issue:create-review -->`); `refs/create.md:98` (Wave 5 step 7: only at standard or deep, only when all flags were given and the worker disagrees) | `test_issue_protocol.py:106` (marker pin), `725-727`. | It compares the user's flags with the worker's choice. It does NOT look at the body, the headings or the plan sections. So it neither needs nor checks any body element. | VERIFIED |
| 18 | Who else reads an issue body: pipelines, watcher, GitHub forms, claim. | `cli/issue_pipeline/reads.py:7-9` ("the body never leaves jq"), `cli/issue_watch/github.py:7-8` ("No argv asks for a title, body or comment text: the only body access is `contains(<marker>)`"), `:66`; `cli/issue_watch/predicates.py:153` (edit times only); claim reads the body as text: `issue-worker-t3.md:22` (`--json ... body ...`), accuracy check `issue-worker-t2.md:21`, `issue-worker-t1.md:21`. `.github/ISSUE_TEMPLATE/bug_report.yml:1-56` (form fields OS, version, Details; sets `type: Bug` and `labels: bug`). | The claim accuracy check checks "each concrete claim in the issue body and comments (paths, symbols, behaviours, flags) against today's code". Nothing parses a heading. The GitHub form is a separate path for human reporters and is not tied to the skill templates. | A body in the new layout is read by claim exactly like an old one. A new element the coordinator or watcher should read (for example D1 reply codes) needs a new `jq` projection; that is new work, not a break. | VERIFIED |
| 19 | The minimal core templates and rule 10. | `src/superclaude/core/ISSUE-BACKLOG.md:1-8`, `ISSUE-HANDOFF.md`; rule `src/superclaude/core/CLAUDE.md:43` | `tests/cli/test_issue_body_templates.py:20-25` (headings pinned), `38-46` (exactly those headings, the line under each not blank), `49-54` (no "execution key" or "clickup"), `57-75` (exactly one `gh issue create` line, rule 10, naming both files). Listed in `KNOWN_CORE_FILES` (`cli/install_core.py:15,192`; tests `test_how_we_work_install.py:45`, `test_install_keep.py:28,521`). | Not bug-specific. It matters here only because T2 is meant to replace the Backlog file (see sections 3 and 5). | VERIFIED |
| 20 | The exact text of the create Wave 5 line of `SKILL.md` (posting: `gh issue create ... --body-file <D>/issue-body.md`, the `[BUG] ` and `[FEATURE] ` title prefixes, type, Complexity, pushback comment). | `SKILL.md:103` | `tests/skills/test_worker_contract.py:3113-3119` (the whole line is pinned as a string, mapped to the "never-worker" list: `/sc:issue` runs its GitHub writes only in the coordinator or person session). | Any edit to `SKILL.md:103`, even a comma, fails that test. A change that routes the new templates through `/sc:issue --create` would have to touch this line (for example to name another template) and the test string with it. My section 2 proposals do not touch `SKILL.md`. | VERIFIED |

Summary of what is safe and what is not, for any change to the bug pair:

- Safe with no test or prose edit: changing text INSIDE a section (placeholders, the header comment), as long as the three plan sections never contain "Not known yet", no `src/superclaude/` or `{owner}/{repo}` or "clickup" appears, and no `orca ...` command line is added.
- Needs a test edit: any change to the set or order of `## ` headings (row 1), the marker (row 3), the count of templates (rows 10, 11, 12), or the text of `SKILL.md:103` (row 20).
- Needs a multi-file prose edit plus a test-constant edit: any change to the "Not known yet" rule or the plan-section rule sentence (rows 4 and 5).
- Needs nothing: GitHub field writes (row 7), the create-review comment (row 17), pipelines and the watcher (row 18).

## 5. Risks and open questions

None of the open questions is mine to answer; each says what each answer would do.

### 5.1 Conflicts between the old requirements and the new objectives

1. **"Not known yet" versus `N/A: <reason>`.** The old phrase says "this applies, but nobody knows yet". The new one says "this does not apply, and here is why". They are not the same idea, and the old pair has no phrase for "does not apply" (it would write "Not known yet", which is false). The new family has no phrase for "unknown", so a filer is pushed to guess, which it forbids. My proposal keeps each family's own phrase and adds `N/A: not known yet` to the new family (section 3). Unifying on one phrase would touch at least 10 files and a pinned constant (section 4, row 4). Open question: keep two families with two phrases (my proposal), or unify later?
2. **Read-only re-check versus a bug reproduction.** The new family requires every re-check command to be read-only (brief; `T1:28`, `T1:54`). A reproduction usually runs something (a failing test, a command that errors) and may leave caches or files. My `Re-check:` line in the old templates therefore does not say read-only. Open question: should the old pair's re-check say "read-only unless the reproduction needs otherwise, and say so"?
3. **The new family forbids posting without the owner's typed go in chat; `/sc:issue --create` posts directly.** The new headers say "Nothing is posted, pushed or merged without the owner's typed go in chat" (`T1:1`, `T2:1`, `T0:9`). The create flow posts after the worker drafts and never shows the body for approval (`refs/create.md:86`, `:94`; design rule B1). So the new family cannot be routed through `/sc:issue --create` as written. It can be filed by an agent following rule 10 of the core `CLAUDE.md` (copy, fill, `gh issue create`), but then the agent must get the typed go first, which rule 10 does not say today. Open question: does the owner want that extra gate on rule 10 filings? Yes: an agent filing a backlog or handoff issue waits for the typed go. No: rule 10 filings stay as they are and the new headers drop the sentence.
4. **How the template is chosen.** The old pair is chosen by `--depth` (how much analysis; `create.md:40-47`). The new family is chosen by the number of decisions (`S-mapping.md` last line). A future `/sc:issue --create` that offers both needs one rule for the pair of variables. I did not design it.
5. **Tags versus `Assumption:` notes.** The old create flow records every assumption in `draft-notes.md` as `Assumption: <text>` (`create.md:71`). My C1 tags INFERRED claims inside the body as well. The same assumption can appear twice (once tagged, once noted). I wrote the worker sentence so that only an INFERRED claim that IS an assumption is also listed (section 2.3, item 3). Not a failure, a duplication.
6. **T0 mapping to issue 918.** `T0-mapping.md` maps T0 one to one to the filed issue 918. Edits E5 (Metadata), E3 and E4 (markers) change that map. I did not open `T0-mapping.md` and do not know how many rows change. UNVERIFIED.

### 5.2 Risks of the proposals

- **Invented numbers.** `Allowed files: ...; keep the diff under <n> changed lines (an estimate)` asks a cheap quick-depth worker (`issue-worker-t3`) for a number it cannot know. I added "(an estimate)" so it is labelled, as `create.md:65` requires for assumptions. A worker may still write a large `<n>` or none. Risk: low value, not harm.
- **Longer templates cost more tokens at every depth.** Simple +30%, complex +31%, T1 +8%, T2 +12% (section 2.2, 3.1). The cheapest cuts are listed there.
- **Workers are not told to follow the new placeholders.** Only the template text changes unless the three worker files get the sentence in 2.3. Without it, a worker still copies the template (`issue-worker-t2.md:32`) but nothing says to honour the tags. I did not run a worker; whether a tier 2b model fills the new placeholders well is UNVERIFIED.
- **The plan block must stay identical across all four templates** (convention in `S-findings.md` section 3, unpinned). My proposal changes the bug pair only. The FEATURE agent's proposal must produce the same text, or the four files diverge. The guard test in 2.4 helps once both agree.
- **T2 and T1 point at a skill file.** The Priority line names `~/.claude/skills/sc-issue-protocol/refs/create.md`. If T2 replaces the core file `ISSUE-BACKLOG.md`, a core file now depends on a skill being installed. `superclaude install` installs both (CLAUDE.md: core files, commands, agents, skills), but I did not verify a plugin-only install, and `tests/cli/test_issue_body_templates.py:93-97` says no `sc-issue*` plugin mirror exists. If the skill is missing the path points at nothing. UNVERIFIED for partial installs. Alternative: put the four trigger rows in the template (about 400 more characters), which T2 cannot afford.
- **T1 is over its size band by 291 characters and T2 by 4** (section 3.1). The owner decides whether the band or the content wins.
- **arXiv caution.** `template-research.md:34` reports a high "reproduction steps" score correlated with lower merge, and that reliance on external context lowers merge. C4 adds one reproduction line to a template that already asks for steps. The correlation may be an artefact of bugs versus features; I could not check it. UNVERIFIED.

### 5.3 What I could not verify

- Pytest results are from a partial temporary copy. The 77 template-related tests pass on both the original and the proposed bug templates; the full two test files give 324 passed and 5 failed on both (missing files in my copy). The whole suite and CI were not run, and the proposal was not applied to ROOT.
- The T0, T1 and T2 pin checks (section 3.2) are a hand-run replica of the tests' logic, not pytest, because `tests/cli/test_issue_body_templates.py` installs from the real package.
- I did not read `refs/claim.md`, `refs/chains.md`, `templates/launch-prompt.md`, `next-steps.md`, `recommend-record.md` in full. A grep of `refs/`, `launch-prompt.md` and `next-steps.md` for the heading names, "Priority", "Fix approach", "Test plan", "Not known yet" and "issue-body" found no use of any body heading outside `create.md` and `SKILL.md` (VERIFIED); a use under other words would not show.
- I did not check `docs/` outside `docs/designs/sc-issue-command.md`, `CHANGELOG.md`, any plugin mirror, or other repositories that may copy these templates.
- I did not run `/sc:issue` and made no GitHub call, per the brief.
- Whether the owner wants any of the changes, and the five open decisions D1 to D5 on issue 921, were not examined or answered.

### 5.4 Open questions for the lead (one line per answer)

1. Size of the old pair: accept +30% (simple 3,129, complex 4,177)? Yes: apply C1 to C11. No: apply C7 and C8 only (they carry most of the value; together they add about 400 characters, all in the plan block) and drop the rest.
2. Decision codes in the complex bug body (C10): Yes: keep. No: drop C10; nothing else depends on it.
3. Priority in the new family (T0, T1, T2): Yes: add the line with the pointer, accept T1 +about 190 and T2 +about 125 characters. No: leave the new family without urgency; backlog items stay unordered.
4. `N/A: not known yet` in the new family: Yes: add the sentence (T0 item 2, T1 header). No: keep `N/A: <reason>` only and let "reason" say "not known yet" by habit.
5. T0 markers and the portable repo ban (E3, E4, E6): these are fixes, not taste: without E6 T0 fails `test_issue_protocol.py:972-983` the moment it is placed in the skill folder; without E3 and E4 nothing can find or edit the cards comment by marker. Recommend: apply.

## Summary of what I would change

- **Old bug templates:** eleven small in-section changes (section 2): tags, version date, a re-check line, related-issue state, allowed files with a diff-size estimate, rollback and stop-and-ask, a test that fails without the fix, reviewer checkboxes; complex only: tags on attempted solutions and root cause, and optional decision codes in the proposed solution. No heading, marker or the "Not known yet" rule changes, so no test needs an edit. Plan block 846 to 1,243 characters.
- **New templates:** add a Priority line (T0, T1, T2), an optional Steps item, a "test that fails without the change" clause, `N/A: not known yet`, a defect sentence (T0 only), markers for the T0 body and the cards comment, and make T0's repo ban portable so it can live in the skill folder.
- **Three most important requirements:** (1) the three plan headings are last, non-empty, and their template text never contains "Not known yet" (`test_issue_protocol.py:744-775`); (2) the heading list and order and the closing marker of each template are pinned (`:46-71`, `:103-108`, `:725-727`), and the "Not known yet" rule sentence is pinned verbatim in `create.md` and each worker (`test_issue_worker_agents.py:34-40`, `:544`); (3) nothing in code parses a body, so everything else is prose a worker reads.
- **Not verified:** a live run, the full test suite, partial or plugin installs, T0's one-to-one map to issue 918, and the owner's wishes.
