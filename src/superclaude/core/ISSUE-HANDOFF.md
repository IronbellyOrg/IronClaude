<!-- Lite issue body (a handoff or backlog task with one or a few small decisions). Copy to a temporary file, fill every placeholder (REQUIRED unless it says OPTIONAL) and keep every heading. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess. Priority, the plan and Acceptance Criteria are never N/A. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions: use Lite for simple, low-scope work (the factors and the tier table are in ~/.claude/ISSUE-TIERS.md). -->

## Priority
<REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:>
- Urgent: data loss, a security exposure, or a broken release or gate with no workaround.
- High: a documented command or gate fails, or other work is blocked.
- Medium: degraded behaviour with a workaround, or a planned feature.
- Low: cosmetic, wording or docs only.

**TL;DR.** <REQUIRED. One sentence: what is needed, who needs it, and **what the reader must do**.>

| Decision (OPTIONAL) | Options (reply code) | Agent's pick (authority) |
|---|---|---|
| D1: <question> | `D1-a` <option>; `D1-b` <option>; `D1-c` leave it | `D1-a` (<Owner answer or Agent-accepted default>) |

## What was tried
<what has been tried so far, and what happened; tag each claim VERIFIED, INFERRED or UNVERIFIED>

## Relevant files and links
<paths, links, branches, pull requests; for each fact you rely on, a read-only command that re-checks it>

## Acceptance Criteria
- [ ] <the condition that means this work is finished, and the command that proves it>

## Who it is for
<the person or agent this is handed to, what they must know before starting, and what not to do without the owner's typed go>

<!-- issue-template: lite -->
