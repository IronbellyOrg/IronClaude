<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess and never delete a part. Priority, the plan and Acceptance Criteria are never N/A. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (the factors and the tier table are in ~/.claude/ISSUE-TIERS.md). Never write the literal markers sc:issue:claim or sc:issue:accuracy-check in a comment. -->

## Priority

<REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:>
- Urgent: data loss, a security exposure, or a broken release or gate with no workaround.
- High: a documented command or gate fails, or other work is blocked.
- Medium: degraded behaviour with a workaround, or a planned feature.
- Low: cosmetic, wording or docs only.

## [HUMAN]

**TL;DR.** <REQUIRED. Three sentences in plain English: what is wrong or needed and who needs it, **what the reader is asked to do** (bold it), and what is built so far or what is not changing.>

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
- **Proposed.** <REQUIRED. The change in one bullet and its size. Add "Drawback:" (one sentence) and "Rollback:" (how to undo it, or "N/A: nothing changed yet"). Add "Effort:" in hours of active work if you know it (OPTIONAL; "N/A: not known: <what was searched>").>
- **Steps (a proposal until the owner answers).** <REQUIRED. The ordered steps to do the work, one per line as "Step 1: ...", each with the files or components it touches.>

## Relevant files and links

- Repo: <owner/repo>. Base branch: <branch>. Allowed files: <REQUIRED. Exact repo-relative paths, or "N/A: no file changes">; keep the diff under <n> changed lines.
- <path or link>: <OPTIONAL, repeat. What it is for here, and what must not be edited.>
- Related issues and pull requests: <#number with its state and how it overlaps, or "N/A: none">.

## Acceptance Criteria

- [ ] <REQUIRED. A checkable condition with the command that proves it: `<command>`.>
- [ ] <REQUIRED. Name a test that fails without the change and passes with it: `<command>`, or "N/A: no automated test fits, and the manual check is: <what to run and what a pass looks like>".>
- [ ] <Tests, lint and sync pass: `<command>`. Only the allowed files changed: `git diff --cached --name-only`.>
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

<!-- issue-template: standard -->
