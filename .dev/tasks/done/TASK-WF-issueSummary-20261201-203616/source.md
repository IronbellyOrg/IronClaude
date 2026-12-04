# Summary: #921 Issue template update

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/921
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 20 hours
- spec-route: brainstorm - Complex always takes the brainstorm route and then hands off to `/sc:design`; the owner already answered D1 to D5, so the brainstorm only has to settle the open wording choices listed under "Decided for this work".

Effort basis (worker estimate, hours per piece): Lite, Standard and Full core files with their tests 6; the four `/sc:issue` templates, the plan-block wording in `refs/create.md` and the five bug gaps with their test edits 5; rule 10, the tier text and the lockstep edits to `SKILL.md`, `commands/issue.md` and `RULE_10_LINE` 3; installer set, docs, changelog 1.5; sync, blind-fill check, review fixes and the pull request 4.5. Complex because it is over 16 hours and spans two subsystems (the installed core files and the `/sc:issue` skill) with pinned tests in both.

## What the issue asks for

Replace the two bare four-heading stubs that rule 10 sends agents to with a family of three decision-bearing issue templates (Lite, Standard, Full) so a person or an agent files a handoff or backlog issue the same way every time, and make rule 10 pick the tier by how complex the work is, not by counting decisions. At the same time, apply the owner-approved rewrite of the four `/sc:issue --create` templates (bug and feature, simple and complex) and fold in five bug-template gaps the owner listed on 30 November. The tier rule is now written in `docs/reference/complexity-framework.md` (issue 923); nothing reads it yet, and wiring it in is this issue's work.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/ISSUE-BACKLOG.md`, `src/superclaude/core/ISSUE-HANDOFF.md` | The two stubs. Both become the Lite body; the handoff file keeps its last heading "Who it is for". |
| `src/superclaude/core/` (new files) | Standard and Full are new core files (D1-a). The shipped tier text (section 4) must live here too, because installed copies cannot read `docs/`. |
| `src/superclaude/cli/install_core.py:15-30` | `KNOWN_CORE_FILES` must list every new core file; the installer already copies every `*.md` in that folder. |
| `src/superclaude/core/CLAUDE.md:43` | Rule 10, one line, pinned by tests. Changes to name the tiers. |
| `tests/cli/test_issue_body_templates.py` | Pins the four headings of each stub (`:38-46`) and rule 10's wording (`:57-75`); new tests for Standard, Full, markers and the tier names go here. |
| `tests/cli/test_how_we_work_install.py:44-45` | Pins the shipped set equal to `KNOWN_CORE_FILES`. |
| `src/superclaude/skills/sc-issue-protocol/templates/issue-{bug,feature}-{simple,complex}.md` | The four templates to rewrite (final text in comments 6 to 9 of the issue) plus the five bug gaps. |
| `src/superclaude/skills/sc-issue-protocol/refs/create.md:85-86` | Fix approach and Test plan wording (the thread says lines 68 and 69; they moved). `:82` is a pinned sentence: do not touch it. |
| `src/superclaude/skills/sc-issue-protocol/SKILL.md:20`, `src/superclaude/commands/issue.md:21`, `tests/commands/test_issue_command.py:15-20` | All say "rule 10 itself is unchanged"; change together with rule 10. |
| `tests/skills/test_issue_protocol.py:48-104,746-845` | Heading lists and plan-block checks for the four templates; update with any heading change. |
| `tests/skills/test_issue_worker_agents.py:34-40` and `src/superclaude/agents/issue-worker-t{1,2,3}.md:24` | Pin the plan-sections sentence byte for byte. No edit. |
| `docs/designs/sc-issue-command.md:281-288` | Section table of the four templates and the note on the plan block. |
| `docs/developer-guide/technical-architecture.md:34-35`, `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md`, `CHANGELOG.md` | File list, "four headings" claims, one changelog entry. |
| `docs/reference/complexity-framework.md:356-369` | Source of the tier rule (PR #986, #1021). Heading still says "NOT posted"; optional one-line fix. |
| `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:81-88,166` | Already reads "Expected Behavior", "Done when" and any "Acceptance..." heading, so a new bug "Acceptance Criteria" heading needs no script change. |
| `src/superclaude/skills/sc-issue-protocol/refs/chains.md:14-16` | The claim's bug chains start with `/sc:troubleshoot`; the bug templates' Fix approach should too. |
| `plugins/superclaude/`, `.claude/` | No plugin mirror exists for core or `sc-issue-protocol` (a test forbids one). `make sync-dev` refreshes the git-ignored `.claude/skills/sc-issue-protocol/`; never stage it. |

## Analysis

- [analysis/analyze-sc-issue-protocol.md](analysis/analyze-sc-issue-protocol.md): the full list of files and pins the change touches, the hazards (one-line rule 10, repo-only tier doc, closeout's 20,000-character reader, marker strings) and a suggested commit order. The accuracy check found the issue out of date, so this ran at deep depth.
- [accuracy-check.md](accuracy-check.md): 29 claims checked against `origin/integration` 033a82527.

## Decided for this work

Everything below is written so it can be followed without re-reading the thread. A line marked **Recommendation** fills a choice the thread left open; nothing here waits for an owner answer.

### 1. The five owner answers (issue body, 2026-11-27)

| ID | Decided | What to do |
|---|---|---|
| D1-a | Lite replaces `ISSUE-BACKLOG.md` in place; the handoff stub gets the same Lite body under its own last heading ("Who it is for"); Standard and Full are new files. | Keep the four-heading pin passing for both stubs. Full and Standard are not pinned today; add tests (section 6). |
| D2 | The tier follows complexity and scope, not the number of decisions; ten very simple decisions need no template, one very complex decision needs Full. The factors live in issue 923. | Write rule 10 and the shipped tier text from the tier rule in section 4. The old "until the factors exist, ask the owner" fallback is retired because the factors exist (`docs/reference/complexity-framework.md`). |
| D3-b | Neutral markers, no `/sc:issue` namespace: `<!-- issue-template: lite -->`, `<!-- issue-template: standard -->`, `<!-- issue-template: full -->`, and `<!-- issue-template: decision-cards -->` on the Full cards comment. Each is the last non-empty line of its file or comment. | Never write `<!-- sc:issue:... -->` in any new file: the watcher matches `<!-- sc:issue:claim -->` exactly (`src/superclaude/cli/issue_watch/predicates.py:14`). Bare mentions of the marker names inside a "never write" sentence are fine. |
| D4 | Repo names are placeholders (`<owner/repo>`), the upstream repo is never named, because the templates are used in other repos too. | Add a test that no new core file contains the upstream repo name or the literal fork name. |
| D5-a | Full's decision cards live in the first comment, headed exactly as written in comment 2 of the issue ("Decision cards D1 to D{{N}}" with its ballot-box emoji); the body links them by that heading. | Ship the cards skeleton as part 2 of the Full file. |

### 2. Which drafted templates are final

- **New family:** the v2 texts in comments 1 to 4 of the issue (Full part 1, Full part 2, Standard, Lite) are the base. Lite is 1,151 characters, Standard 4,687, Full about 24,800 (body 20,361 plus cards 4,407, not counting the fill guide). The judge's list in comment 10, section 7, is agreed and must be applied on top, because its text was never produced: a Priority line (one line for each of Urgent, High, Medium, Low) in T0 metadata and after the TL;DR in T1 and T2; the bridge phrase `N/A: not known: <what was searched>` plus the sentence "Priority, the plan and Done when are never N/A"; "who needs it" in the TL;DR; optional hours with no Complexity word; an ordered Steps item labelled "a proposal until the owner answers"; "a test that fails without the change" in Standard's Done when; for Full only, a defect-facts sentence in the fact register, optional success-measure and documentation checks, the body and cards markers, a portable repo-ban line (no `src/superclaude/` path, no home paths), and no Type or Suggested label in the Full metadata (those are GitHub fields). **Recommendation:** write the four Priority levels into the file itself and do not point at `~/.claude/skills/sc-issue-protocol/refs/create.md`, because a core file must work when the skill is not installed (comment 10, section 8, item 3).
- **The four `/sc:issue` templates:** the code blocks of comments 6 (bug simple, 3,493 characters), 7 (bug complex, 4,343), 8 (feature simple, 3,330) and 9 (feature complex, 4,510) are the final texts, checked against the repo's heading and plan-section functions by the judge. No heading, marker or "Not known yet" intake rule changes except as section 3 says. Keep the plan block (Priority to Test plan) byte-identical in all four; add a test that compares them.

### 3. Bug-template gaps folded in (owner comment of 30 Nov)

All five go in, on top of the final texts of comments 6 and 7. Wording is the **Recommendation** unless the owner's words are quoted.

1. Fix approach for a bug starts with `/sc:troubleshoot`. Replace the "Commands, in order" example in both bug templates with: `/sc:troubleshoot "<symptom>" --scope <path>`, then `/sc:implement`, then `/sc:pr-submit --monitor 3` (use only flags that exist in `src/superclaude/commands/troubleshoot.md`).
2. Test plan for a bug requires a failing test that reproduces the bug, written first. In "Tests to add or change" say the first item is a test that fails on today's code for the reason in Current Behavior, and the manual check is allowed only when no automated test fits.
3. The simple bug template gets a Root Cause section. Move the root-cause heading into the part both bug templates share (name it `## Root Cause (from /sc:analyze)`, one line with `path:line` and a tag, or "Not known yet") and drop the complex-only "For Development Team (Root Cause Analysis)" so complex still only adds a block. Update `_BUG_SIMPLE_BODY` and `BUG_COMPLEX` in `tests/skills/test_issue_protocol.py:48-73` and the table at `docs/designs/sc-issue-command.md:283-284`.
4. Both bug templates get `## Acceptance Criteria` with one `- [ ]` placeholder, placed after Expected Behavior. The claim step already extracts such a section (`scripts/issue_criteria.py:166`). Not proposed by the owner and therefore not done: a rule linking Severity and Priority.
5. The Environment version line stops assuming IronClaude: "Version: <package or tool version of the repo this bug is in, branch or commit, and the date you read it, or "Not known yet">" in both bug templates.

### 4. The tier rule (owner comment of 1 Dec, from `docs/reference/complexity-framework.md`)

Score each decision on its own with the seven factors (Size, Breadth, Unknowns, Consequence, Coupling, Authority, Options; 0 to 3 each; the anchors are in the framework file). The issue's tier is the highest tier any one decision reaches; the number of decisions never raises it. Read the rows from the top; the first whose condition holds wins.

| Tier | Condition on the highest-scoring decision | Meaning |
|---|---|---|
| None | Sum 3 or less, and Consequence 0, and Authority 1 or less | No template; a sentence in the issue is enough |
| Lite | Sum 6 or less, and Consequence 1 or less, and Authority 1 or less | One short block: question, pick, reason |
| Standard | Sum 14 or less, and Consequence 2 or less, and Authority 2 or less, and not (Options 3 and Unknowns 2 or more) | A table row per decision with the pick and the reason |
| Full | Anything else: sum 15 or more, or Consequence 3, or Authority 3, or Options 3 with Unknowns 2 or more | Each decision gets its own card |

The cutoffs are provisional (fitted on 24 labelled issues; the framework says Lite is rarely reached from the text), so a computed tier is a first estimate, and an agent may go one tier up when unsure. **Recommendation:** ship this table and the factor names inside a core file; rule 10 stays one line, names Lite, Standard and Full, and says "no template for tier None". Do not write a scoring script: the framework has no tier function and building one is issue 923's evaluator decision, not this issue's.

### 5. Priority, Fix approach and Test plan rules (comment 10, section 6, as corrected by the accuracy check)

- Priority: exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason naming the trigger from the Priority rule set (`refs/create.md`, table after line 90). The rule set itself does not change.
- Fix approach (`refs/create.md:85`): append "; the allowed files with an estimated diff size and one stop-and-ask sentence; and one line each for the drawback and the rollback". Fix approach in the templates carries: repo and base branch; allowed files with a diff estimate and a stop-and-ask sentence; the commands in order; ordered steps; drawback and rollback.
- Test plan (`refs/create.md:86`): "the tests to add or change (one of them fails without the change), the regression gate (each as a command), and how a reviewer verifies the result, as checkboxes that each name the command".
- Leave `refs/create.md:82` (the pinned plan-sections sentence), `SKILL.md`'s template table rows and the three worker agent files untouched.
- Unknown values: the `/sc:issue` templates keep "Not known yet"; the new family keeps `N/A: <reason>`. **Recommendation** for the judge's open question 2: keep both phrases in this change; unifying them costs about ten files and one pinned constant and is a separate issue.

### 6. The judge's other open questions, answered

1. Growth of the old templates by 37 to 51 percent: **Recommendation:** apply the full final texts. If a quick-depth worker cannot fill them in the blind-fill check, fall back to the judge's cut (keep only the plan block's three changes and the five bug gaps, drop the intake wording).
2. Two unknown phrases: keep both (section 5).
3. Should rule 10 filings wait for the owner's typed go? **Recommendation:** no wait in rule 10 itself; the Standard and Full files already say "nothing is posted, pushed or merged without the owner's typed go in chat", and Lite's header repeats it. This claim is the request to do the repo work, so local edits need no further go.
4. Closeout reads only the first 20,000 characters of a body (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:931,972`): **Recommendation:** in the Full fill guide, tell the filler to keep "Done when" inside the first 20,000 characters when the case is large.

### 7. Boundaries

- Do not edit `~/.claude/`, do not stage anything under `.claude/` (git-ignored; `make sync-dev` regenerates it), and add no plugin copy of any issue file.
- No GitHub write by the implementing agent except the pull request, opened only through `/sc:pr-submit --monitor 3`; no push or merge without a person.
- Out of scope: wiring the complexity score into any consumer or script (issue 923 and its consumers 721, 898, 899, 930), unifying the two unknown phrases, and editing the worker agents.

### 8. Done when (replaces the issue's list)

- [ ] Re-check first: `uv run pytest tests/cli/test_issue_body_templates.py tests/cli/test_how_we_work_install.py tests/commands/test_issue_command.py tests/skills/test_issue_protocol.py tests/skills/test_issue_worker_agents.py -q` passes before any edit.
- [x] Sub-issue 923 produced the factors and the tier rule (PR #986, #1021).
- [ ] The two stubs hold the Lite body; Standard and Full exist as core files; `KNOWN_CORE_FILES` lists them; each new file ends with its neutral marker and contains no `<!-- sc:issue:` text, no "clickup" and no repo name.
- [ ] Rule 10 names the three tiers and "none"; `SKILL.md:20`, `src/superclaude/commands/issue.md:21` and `RULE_10_LINE` say the same new thing.
- [ ] The four `/sc:issue` templates match comments 6 to 9 plus the five bug gaps, the plan block is byte-identical across them, and `refs/create.md:85-86` carries the new wording with `:82` unchanged.
- [ ] The same five test files pass again with the pins changed on purpose, plus new tests for the Standard and Full files, the markers, the tier names and the bug-template rules.
- [ ] `make sync-dev` then `make verify-sync` are clean and `git diff --cached --name-only` lists only the files named in the cheatsheet.
- [ ] A blind agent fills Lite and Standard from a sample case without help and keeps every heading; a quick-depth `/sc:issue --create` draft of a bug and of a feature keeps the plan block filled.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.
