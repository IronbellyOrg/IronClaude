<!-- ISSUE-FULL fill guide (this comment is for you; delete it from your copy).

Use this template for an issue whose highest-scoring decision reaches the Full tier (see ~/.claude/ISSUE-TIERS.md). It has two parts. Part 1 is the issue body. Part 2 is the decision-cards comment, which you post as the FIRST comment on the issue. Copy this file to a temporary file, fill every {{placeholder}} in the copy, keep every heading, tag, table column and marker, and never edit the installed file.

Rules:
- Each placeholder says REQUIRED or OPTIONAL. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess and never delete a part. Priority, the plan and Acceptance Criteria are never N/A.
- Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes.
- Nothing is posted, pushed or merged without the owner's typed go in chat.
- Name repositories only as <owner/repo> placeholders, and name paths relative to the repository root.
- Keep "Acceptance Criteria" inside the first 20,000 characters of the body when the case is large: the closeout step reads only that much of an issue body. Put long evidence (the timeline, long file tables) after "Acceptance Criteria", or shorten it.
- Part 1 ends with a hidden marker line whose text is issue-template: full, and Part 2 ends with a hidden marker line whose text is issue-template: decision-cards. Keep each as the last non-empty line of its text.
- Delete this guide and the PART 2 note below before you post either part.
-->

<!-- PART 1 of 2: the issue body. It runs from the next line to the marker line that ends it. -->

## Priority

{{REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:}}
- Urgent: data loss, a security exposure, or a broken release or gate with no workaround.
- High: a documented command or gate fails, or other work is blocked.
- Medium: degraded behaviour with a workaround, or a planned feature.
- Low: cosmetic, wording or docs only.

<!-- [HUMAN] START. Summary for a person coming in cold. If it disagrees with the [AGENT] record below, the [AGENT] record wins, except: about a decision (options, labels, class, state) the card in the first comment wins; about the value of a fact (F1 to F{{last fact number}}) the fact register wins. -->

---

## 👤 [HUMAN]

> [!IMPORTANT]
> ⚡ **TL;DR.** {{REQUIRED. 3 to 4 sentences in plain English: what went wrong (bold the two or three key terms), who needs it, **what the reader is asked to do** (bold), what is built so far, and what is not changing.}}

| | |
|---|---|
| 🎫 **Case** | {{REQUIRED. Link to the issue or item this is about, with its title in quotes}} |
| 🚀 **Its session** | {{OPTIONAL. Launch date and time, how it ended, what the watcher saved. If no session exists: N/A: no session}} |
| 🔴 **Risk** | {{REQUIRED. The worst thing that can happen if the reader does nothing or guesses wrong, and why current tools would not show it}} |
| 🛠️ **Fix** | {{REQUIRED. One of: Designed, not built / Built, not merged / Merged / N/A: no fix proposed}} |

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

**Read order.** 🔴 REQUIRED: {{REQUIRED. list the sections an agent must read, in order: the Priority section at the top of this body, this quick reference, the "Acceptance Criteria" part that applies, the Pick-up note (Forbidden), the settled table in the `[HUMAN]` block, and the decision cards D1 to D{{N}} in the first comment, headed "🗳️ Decision cards D1 to D{{N}}"}}. 🟡 OPTIONAL, read only for evidence: {{OPTIONAL. which "What was tried" sections and "Relevant files" parts are evidence only}}. {{OPTIONAL. Which part is a follow-up and where it is collapsed; if none: N/A: no follow-up part}}.

**Tags.** **VERIFIED** (someone read the source line or ran the read-only command named next to it, {{date and time window, UTC}}), **INFERRED** (reasoned from verified facts), **UNVERIFIED** (not checked; never build on it). "Judge-checked" means the judge re-ran it after the drafting agents disagreed. Fact IDs F1 to F{{last fact number}} below are stable: cite them in your answer. Decision IDs D1 to D{{N}} are the {{N}} open decisions in the Pick-up note.

### Quick reference (REQUIRED)

**Metadata.** Component: {{component or command affected}}. Projects affected: {{list, or N/A: one project}}. Base branch: {{branch, or open (D<n>) when a card decides it}}. Effort in hours: {{OPTIONAL. hours of active work, or N/A: not known: <what was searched>}}. Written {{date}} by {{authors}}.

| | Goals | Non-goals (do not do here) |
|---|---|---|
| {{repeat for each row, 1 upward}} | G{{n}}: {{goal, one line}} | N{{n}}: {{non-goal, one line}} |

**Preflight.** Before anything else run the {{n}} commands in the Pick-up note under "Re-check these first". If any output differs from the fact register, say so in your first message and stop.

**Stop and ask the owner** when: you need any of D1 to D{{N}}; a step would write to GitHub, push, merge or run a forbidden command; a diff would leave the allowed files (guardrails G-a below); {{OPTIONAL. case-specific stop conditions, for example a pinned test must change}}; or a recheck contradicts the register.

**Guardrails for {{Part A, or the part that changes files}}.** (a) Allowed files: {{REQUIRED. exact repo-relative paths, or N/A: no file changes}}, plus {{OPTIONAL. files the repository's sync step regenerates under ignored paths; or N/A: none}}. (b) Keep the diff small: {{REQUIRED. what the change is, with a proposed size limit in changed lines}}; a larger diff needs the owner's word. (c) No secrets, tokens or personal data in the body, the diff or any comment.

**Fact register** (re-run the command; "volatile" facts change within hours). For a defect, give each of these as its own row: the symptom, the place it shows (a `path:line`), the cause when it is known, and the command that reproduces it.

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
- **STEPS (a proposal until the owner answers).** {{REQUIRED. The ordered steps to do the work, one per line as "Step 1: ...", each with the files or components it touches.}}
- **OPTIONAL: {{OPTIONAL. an extra change that is not part of the proposal. If none: N/A: none}}**

**Drawbacks of the proposed fix (INFERRED).**
{{REQUIRED. repeat for each drawback: a number, then one sentence. At least one; if truly none: N/A: none found, with what was checked}}

**Rollback.** {{REQUIRED. how to undo the change and what else needs undoing, or N/A: nothing is changed yet}}

### 6. Corrections to earlier notes ({{where the old versions still live: path}}; this body replaces them)

{{OPTIONAL. repeat for each correction: a number, then one sentence saying what the old note said and what is true. If this is the first write-up: N/A: no earlier notes}}

## Relevant files and links

🟡 OPTIONAL evidence. Sections A and B (files to change, and what pins them) matter for {{Part A, or the part that changes files}}; C and D are collapsed.

Repo `{{owner/repo of this repository}}`. Root of the coordinator's checkout: `{{absolute path}}` (branch `{{branch}}`, commit `{{short sha}}`, {{FRESH / STALE: how far it lags the base, and who counted}}). Line numbers below say which tree they come from. **Find a line by its text, not its number.**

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

## Acceptance Criteria

**Step 0 (a decision, no code).** The owner records in chat which applies (card D{{n}}): {{REQUIRED. the choices, each with its letter, for example (A) ..., (A+B) ..., (drop) ...}}. The picking agent's first deliverable is a short recommendation with the evidence from "What was tried" and {{what the recommendation must contain}}, not a diff. An agent that edits files before the owner answers has overstepped.

### Layered definition of done for {{Part A}} (🔴 REQUIRED)

Run in this order; each layer must pass before the next.

- [ ] **L1, focused test:** `{{command for the focused test}}`
- [ ] **L2, sync:** {{REQUIRED. the command that regenerates and verifies generated or mirrored files, and what a clean result is; or N/A: no generated files}}
- [ ] **L3, wider tests:** `{{command for the wider test run}}`
- [ ] **L4, lint:** {{REQUIRED. the lint or type-check command; or N/A: none configured}}
- [ ] **L5, hygiene:** `git diff --cached --name-only` lists only the allowed files ({{names}}); nothing under `.claude/` (except `.claude/settings.json`) or `~/.claude/`
- [ ] **L6, review:** the pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/{{owner/repo of the fork}}/pull/`

- [ ] {{OPTIONAL. **Success measure:** the command or query that shows the change worked after release, and what a pass looks like; or N/A: no measure}}
- [ ] {{OPTIONAL. **Documentation:** the user or developer documents to update, each with its path and the check that shows it is updated; or N/A: none}}

The numbered checks below say what {{the change}} must contain.

### {{Part A}}: {{what it is}} (required if the owner says {{choices}})

All of these must hold, each one checkable:

{{REQUIRED. repeat for each numbered check: one checkable requirement, with sub-bullets where a check has several parts. Include: (1) the content the change must have; (2) wording that must change and wording that must stay because a test patches it; (3) existing pins that must still pass; (4) new tests, with a paired negative test; (5) command results (tests, sync, hygiene, grep for hard-coded paths, mirrors); (6) a fresh-reader test with a blind agent and the exact answer expected; (7) how the pull request is opened (only through `/sc:pr-submit --monitor 3`, against the fork, after the owner's typed go, from the base branch decided in card D<n>, URL starts with the fork's pull-request path, and what its body must say)}}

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
- Any GitHub write (comment, label, Project field, issue edit, close) without the owner's typed go in chat for that exact action. No push, no merge. Pull requests only through `/sc:pr-submit --monitor 3` against `{{owner/repo of this repository}}`; always pass `--repo` to `gh`, never a bare `gh pr create`; no Orca `--issue` or `--pr` flags unless the repository's own rules allow them.
- Name only paths that exist in the repository this issue is about, written relative to its root; no absolute home paths, and no path from another repository's layout.
- {{OPTIONAL. repeat for each case-specific ban: commands that must not run, state files and directories that must not be edited, live sessions and terminals that must not be touched, designs that must not be added. If none: N/A: none}}
- Do not edit installed copies under `~/.claude/`. Do not stage ignored `.claude/` paths, and never `git add -f` there; edit the source copy the project's CLAUDE.md names, then run its sync command.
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

<!-- issue-template: full -->

<!-- PART 2 of 2: the decision-cards comment. Post it as the FIRST comment on the issue. The comment starts at the heading below; delete this note. -->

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

<!-- issue-template: decision-cards -->
