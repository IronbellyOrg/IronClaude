# [FEATURE] Every document or summary written for a human user gets a plain-language section that assumes no prior context

## Issue body

## [HUMAN]

**TL;DR.** The owner is regularly handed files, reports and approval requests that are written for engineers and assume the reader followed the whole session, so the owner cannot tell what is being asked or what follows from each answer. **The owner is asked to choose how far a new rule reaches (D1) and where it lives (D2).** Today only chat replies and the "Standard" and "Full" issue templates have a plain-language part; nothing covers the files agents write for the owner to confirm.

**Priority.** Medium: degraded behaviour with a workaround (the owner can ask for a rewrite, as happened on 2026-12-11), and it recurs on every owner decision.

**Decisions: 2 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Which documents must carry a plain-language part? | `D1-a`: every file or comment an agent writes for a person to read and confirm, approve or decide (hold files, review reports, summaries, closeout comments, issue bodies), not logs or machine output. `D1-b`: only files that ask the person for a decision. `D1-c`: leave it as it is. | `D1-a`, because the failure on 2026-12-11 involved a hold file that asked for confirmation and an issue summary; both are in the `D1-a` set and only one is in the `D1-b` set (Agent triage) | OPEN. N/A: no dependency |
| D2 | Where does the rule live? | `D2-a`: in the output style `src/superclaude/output-styles/pragmatic.md` (so every agent that gets that style follows it), plus a check in the templates that produce those files. `D2-b`: only in the templates. `D2-c`: a new standing document that skills and agents must read. | `D2-a`, because the style already holds the plain-English rules for chat, and the templates are where the files come from (Agent triage). Caveat: issue 1273 reports that helper agents do not receive that style, so this only works for them once 1273 is fixed (Inference) | OPEN. Moot unless D1 is `D1-a` or `D1-b` |

*Written 2026-12-11 by the agent working on issue 1081, at the owner's request.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-11 UTC), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Any file or comment written for a person to confirm, approve or decide has a section in plain, non-technical words that assumes the reader has no context, and includes the background, what each answer would do, and the risks, so the person can decide from that section alone.
- G2: The technical detail stays available beside it (a link or a lower section), for the agents and engineers who need it.
- N1: Do not change the rules for chat replies (they already exist) or for machine-read output (logs, JSON, ledgers).
- N2: Do not rewrite existing documents in this issue; apply the rule to new ones.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The output style requires plain English and "assume the user is coming in blind" for messages and decision requests in chat. | VERIFIED | `grep -n -E "coming in blind\|Plain English and writing\|self-sufficient" src/superclaude/output-styles/pragmatic.md` |
| F2 | The Standard and Full issue templates have a `[HUMAN]` section; the Lite templates (handoff, backlog) do not. | VERIFIED | `grep -c "\[HUMAN\]" src/superclaude/core/ISSUE-STANDARD.md src/superclaude/core/ISSUE-FULL.md src/superclaude/core/ISSUE-HANDOFF.md src/superclaude/core/ISSUE-BACKLOG.md` |
| F3 | Even a `[HUMAN]` section is not enough by itself: the TL;DR rule asks for plain English, but nothing requires background or implications for a reader with no context. | INFERRED | read the TL;DR line of `src/superclaude/core/ISSUE-STANDARD.md` |
| F4 | A hold file written for the owner of issue 1081 is 127 lines of internal codes (H1 to H8, G13.c2, "frozen lines", "pin 2", commit hashes). The owner said on 2026-12-11 that it is incomprehensible and asked for a rewrite. | VERIFIED | `wc -l .dev/tasks/done/TASK-WF-issueSummary-20261211-031839/artifacts/owner-hold.md` (in the issue 1081 worktree) |
| F5 | No template or rule was found that governs the hold file, the issue summary or the closeout comment as documents for a person. The reflect report has a template. | UNVERIFIED for the hold file's producer; VERIFIED for the report template | `git ls-files src/superclaude/skills/sc-reflect-protocol/refs/report-template.md` |
| F6 | Related: issue 758 (closed) made decision questions in chat "assume the user is coming in blind". Issue 1273 (open) reports that helper agents never receive the Pragmatic style. | VERIFIED | `gh issue view 758 --repo IronbellyOrg/IronClaude --json state,title` and `gh issue view 1273 --repo IronbellyOrg/IronClaude --json state,title` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The only attempt was the one-off rewrite of the issue 1081 hold file by hand on 2026-12-11, which fixed that file and none of the others.
- **Rejected.** A longer chat summary each time: it does not help when the owner has to read and approve a file.
- **Proposed.** Add one rule (where D2 says) that names the set of documents (D1), requires a plain-language section first and the technical detail after it, and lists what that section must contain: what this is, the background from nothing, what is being asked, what each answer would do, risks, and what was not checked. Add the same section to the templates that produce those documents. Drawback: longer documents. Rollback: revert the rule and template edits. Effort: N/A: not known: nobody has listed the templates that produce owner-facing files.
- **Steps (a proposal until the owner answers).**
  - Step 1: List every skill, command and template that writes a file or comment for the owner (search `src/superclaude` for hold, report, summary and closeout templates).
  - Step 2: Write the rule text (`src/superclaude/output-styles/pragmatic.md`, per D2).
  - Step 3: Add the plain-language section to each listed template and to the issue templates that lack one.
  - Step 4: Add a test that a rendered template contains the section.
  - Step 5: Run `make sync-dev` and `make verify-sync`; open the pull request through `/sc:pr-submit --monitor 3` after the owner's typed go.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/output-styles/pragmatic.md`, `src/superclaude/core/ISSUE-STANDARD.md`, `src/superclaude/core/ISSUE-FULL.md`, `src/superclaude/core/ISSUE-HANDOFF.md`, `src/superclaude/core/ISSUE-BACKLOG.md`, `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md`, other templates found in Step 1, and their tests; keep the diff under 400 changed lines.
- `src/superclaude/output-styles/pragmatic.md`: the existing plain-English rules for chat; do not weaken them.
- Related issues and pull requests: #758 (closed, chat questions only), #1273 (open, helper agents do not receive the style), #1081 (open, the issue whose hold file showed the problem).

## Done when

- [ ] The rule exists and names its document set: `grep -n "plain-language" src/superclaude/output-styles/pragmatic.md`.
- [ ] A test fails without the change and passes with it: `uv run pytest tests/ -k plain_language -v`. If the owner picks `D2-b` or `D2-c`, the test targets the templates or the new document.
- [ ] Tests, lint and sync pass: `make test`, `make lint`, `make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: chat replies already have plain-English rules, and the Standard and Full issue templates have a `[HUMAN]` section, but the files agents write for the owner to confirm have no rule. Your first output is a recommendation to the owner (ironbelly) on D1 and D2, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `grep -c "\[HUMAN\]" src/superclaude/core/ISSUE-STANDARD.md src/superclaude/core/ISSUE-FULL.md src/superclaude/core/ISSUE-HANDOFF.md src/superclaude/core/ISSUE-BACKLOG.md`: the Standard and Full files have a count of 1 or more and the Lite files 0. A different output means the templates changed and F2 needs updating.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Never stage anything under `.claude/` or `.dev/issues/`; edit `src/superclaude/` and run `make sync-dev`.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Which skill or template produced the issue 1081 hold file; whether other owner-facing documents (closeout comments, accuracy checks, plan reports) have the same problem to the same degree.

## [/AGENT]

<!-- issue-template: standard -->

## Comments

### Comment 1

## Template adherence audit

Part of the audit of the last 15 issues in #1301 (issue template consistency). Scored on 2026-12-11 against one shared framework: the expected template is picked first, then six areas are scored out of 100. The framework and the full report are in #1301.

- Title: [FEATURE] Every document or summary written for a human user gets a plain-language section that assumes no prior context
- Author: ironbelly
[masked line]
- Template actually followed: /home/coder/.claude/ISSUE-STANDARD.md (the closing marker reads `<!-- issue-template: standard -->`)
- Score: 59/100 (grade D)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
| D1 Template match | 20 | 10 | Built on the rule-10 Standard template (`## [HUMAN]`, `## [AGENT]`, `## Pick-up note`, standard marker) instead of the `/sc:issue` feature template the `[FEATURE]` title calls for. |
| D2 Required sections present | 30 | 22 | 8/11; missing: Problem Statement, User Story, Test plan. Counted as present under another name: Feature Summary (the TL;DR line), Proposed Solution (the Proposed bullet), Acceptance Criteria (Done when), Out of Scope (N1 and the Forbidden list), Components Affected (Relevant files and links), Related Issues/PRs (the bullet inside Relevant files and links), Fix approach (Steps and Proposed under What was tried). Priority is present as a bold label. Test plan is not counted: its content is only a few commands inside Done when, which already stands in for Acceptance Criteria. |
[masked line]
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>` text, `{{...}}`, REQUIRED word or empty section. The one `N/A: not known: ...` (Effort, under Proposed) is allowed by the Standard template. |
| D5 Required content rules | 15 | 12 | a ok (`Medium: degraded behaviour with a workaround ...`), b ok (checkboxes with commands under Done when), c miss (Steps are ordered and Allowed files are named, but the only SC command is `/sc:pr-submit`; `/sc:workflow` and `/sc:implement` are missing, and there is no Test plan section), d ok (#758, #1273, #1081 named), e ok (the `[FEATURE]` title prefix is present). |
| D6 No unexplained extras | 10 | 0 | At least five blocks the feature template does not have, floored at 0: `## [HUMAN]` wrapper, `## [AGENT]` wrapper, Decisions table, Facts table, `## What was tried`, `## Pick-up note`. |

## Deviations
[masked line]
- No `## Feature Summary`, `## Problem Statement`, `## User Story`, `## Proposed Solution`, `## Acceptance Criteria`, `## Out of Scope`, `## Components Affected`, `## Related Issues/PRs`, `## Priority`, `## Fix approach` or `## Test plan` headings; their content is spread over the Standard template's blocks.
- The Standard `## [HUMAN]` and `## [AGENT]` wrappers, Decisions table, Facts table, `## What was tried` and `## Pick-up note` have no counterpart in the feature template.
[masked line]
- Fix approach lacks the "Commands, in order" line with `/sc:workflow` then `/sc:implement`; there is no separate Test plan with the regression gate.
- The Complexity issue field is empty and the issue type is null, so the size could not be read from the issue.

## Notes
[masked line]
- If kept as `[FEATURE]`, add the eleven template headings, a `## Test plan` with commands, the `/sc:workflow` then `/sc:implement` line, and set the Complexity field.

<!-- template-audit:v1 -->

### Comment 2

A hook would be ideal.. ANY message sent to the user containing 'decision' open questions, OQ hsould trigger this check.

have agent fan out and search through past 50 active session logs greater than 1MB and find every way that an agent prompts the use to answer a question or make a decision and ensure our hook covers that

### Comment 3

## Context from issue 917 (Decide): the ask template, categories and thresholds

Added 2026-12-17 by the coordinator (COORD-IronClaude) at the owner's request. The owner's words, verbatim (chat, 2026-12-17 18:33 UTC):

> 917 - Another consideration is how decisions and questions are presented to the user.  Analyze Ironclaude for any mechanisms or standardizing the format and presentation of these asks.
>  -- They should have minimal frontmatter to them and syntax
>  -- Each decision / Question should follow a template, should be categorized, and should meet minimal threshholds.  This last point should be covered by https://github.com/IronbellyOrg/IronClaude/issues/1298
>  --- 1298 - Update this issue with context and instructions relevant to our discussion and needs around the decide command.  The goal is that sweep will catch 100% of decisions and questions being asked, that they are very clearly called out, and that their format and presentation provides the decide pipeline everything it needs to make the best decision possible

This adds to the owner's earlier comment here (2026-12-11): "A hook would be ideal.. ANY message sent to the user containing 'decision' open questions, OQ hsould trigger this check." and its fan-out over past session logs.

### What this issue now covers (scope added)

The plain-language section (D1, D2 above) stays. On top of it, this issue owns **the format of every ask**: every question or decision an agent puts to a person, in chat, in a worker session, in an Orca `ask`, or written into a file.

1. **One ask template, minimal syntax.** A single template with minimal frontmatter: a marker line the sweep can match, an ask id, the category, the question, the options with what each does, the agent's recommendation and its authority label, and the context a reader coming in blind needs (the plain-language rule of this issue). Reuse what exists rather than adding a fourth format: the `DECISION NEEDED:` line (rule WC-20 in `src/superclaude/core/WORKER-CONTRACT.md`), the `[HUMAN]` decision table with reply codes (`ISSUE-STANDARD.md`, `ISSUE-FULL.md`), and the decision-request rules of `src/superclaude/output-styles/pragmatic.md`. The coordinator's survey of the existing mechanisms is attached to the claim (`.dev/issues/917/ask-format-survey.md` in the Coordinator checkout).
2. **Categories.** A small fixed set the agent must pick from. Issue 917's Track C already sorts relayed asks into: fact, earlier owner answer, open decision, high stakes, never sent to Decide. Start from that list so Decide and the sweep use the same categories.
3. **Minimal thresholds.** An ask that does not meet them is refused or flagged before it reaches the person, for example: names its options and what each does; carries a recommendation; is self-contained (no unexplained internal codes); has the evidence or the file path the decision rests on. A hook (the owner's 2026-12-11 comment) is the preferred enforcement point.
4. **100 percent sweep capture.** The goal is that the sweep catches every question and decision asked. Today it detects a `DECISION NEEDED:` line, an unanswered `AskUserQuestion` and an unanswered `orca orchestration ask` (`src/superclaude/cli/sweep/asks.py`); questions written only into files (an `owner-questions.md`, a plan's decision section, a hold file) are not detected. The template must make every ask machine-detectable, wherever it is written, and the design must say how the past-session-log fan-out of 2026-12-11 is used to prove coverage.
5. **Built for Decide.** The format must give the Decide pipeline (issue 917, request format `decide-request/1` in the issue 917 worktree `.dev/issues/917/spec/contract.md`) everything it needs: the question and options verbatim, the category, the complexity (Decide picks quick, standard or deep from it), the evidence paths, and any earlier owner answer it may cover.
6. **Records go to the ledger of issue 989.** Each ask and its answer is recorded in the per-worktree decisions and answers file that issue 989 builds; this issue defines the fields an ask carries, 989 defines how they are stored, and neither duplicates the other.

### Related

- #917: Decide skill (consumer of the ask format).
- #989: outstanding-decision ledger (stores every ask and answer).
- #758 (closed), #1273, #1081: as listed above.

## Merged pull requests

- #1378 | feat(review): raise the review-loop cap to 3 fix cycles (4 reviews) | 2026-12-15T01:46:03Z | none
- #1313 | fix(hooks): send helpers a helper-sized Pragmatic style that keeps them saving required files | 2026-12-12T01:18:43Z | src/superclaude/output-styles/pragmatic-helper.md

## Commits

- c8007b17e | src/superclaude/output-styles/pragmatic.md
- 4838ec1a0 | src/superclaude/output-styles/pragmatic.md
- d23d1e14f | src/superclaude/output-styles/pragmatic-helper.md, src/superclaude/output-styles/pragmatic.md
