# Layout 2: decisions and questions section, faithful to the Decide skill's own card schema

Written 2026-11-27 by agent layout-2 (angle: fidelity to the Decide schema, so the skill can write it with no translation). Brief: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/decisions-refactor/00-brief.md`. Target body: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/FINAL-body.md`. "Spec sN" means section N of `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md`. "Exemplar" means `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/03-EXEMPLAR-decision-pack.md`. Where the two disagree, the spec wins and the note says so.

Design rule of this layout: the blocks of a card appear in the same order as the spec's field groups (spec s2: Identity, Need, Status, Context, Options, Pick, Validation, Effects, Sensitivity, Response), one labelled block per group. A renderer fills each block from one JSON group with no re-ordering.

Size is a hard constraint here: a GitHub issue body holds at most 65,536 characters and FINAL-body.md is already 47,747. Section 6.3 gives the measured result of pasting this layout: it fits, but with only about 400 characters to spare.

## 1. Section layout (paste-ready replacement for the human "4 decisions" table)

What to paste: replace lines 38 to 45 of FINAL-body.md (the heading "4 decisions" and its table) with the frame below, then put the four cards of section 3 where the line `{{CARDS D1 TO D4}}` stands. The frame and the cards are one authored copy: the cards are not repeated here, so they cannot drift. The "Check an agent's answer" list and the CAUTION box stay where they are. This section uses zero GitHub alerts, so the body keeps its two existing ones (the IMPORTANT TL;DR and the CAUTION box), which are neither nested nor adjacent.

```markdown
### 🗳️ Decisions for you (4 open; answer in chat, one at a time, no file needed)

Read the index, then open a card only for the decision in hand. **None is decided:** every card is `OPEN` until you answer in chat, and every "pick" is the AI agents' suggestion, not yours. Answer one card per message (a message naming several cards is recorded only for those named). Silence changes nothing.

| ID | The question, in plain English | Class | State | Needs first |
|---|---|---|---|---|
| **D1** | What happens to issue 534, whose launched session stopped early and is saved as `unknown`? | OPEN | Awaiting you | nothing |
| **D2** | Do we fix only the rulebook (A), or also change what `status` shows (B)? | OPEN | Awaiting you | nothing |
| **D3** | If B is wanted, where does it live: its own pull request, or inside issue 816 or 819? | OPEN | Awaiting you (moot unless D2 includes B) | D2 |
| **D4** | Which branch does the pull request start from: `integration` or `master`? | OPEN | Awaiting you | nothing |

🅿️ **Parked, not asked here** (owner-only; an agent may only recommend): **C3** clear the four stale `claimed` entries in the watcher's store; **C4** remove the stale pre-push hook files; **C5** decide whether the stale `first-run.txt` gate line needs its own issue.

<details>
<summary>🏷️ How to read a card: authority labels and classes (click to open)</summary>

Each card gives facts (they cite F1 to F11 in the fact register of the AI section, each with a command to re-run it) and premises (each carries one authority label saying who made it true). **Only the first three labels may be reported as "decided".**

- **Counts as decided (within its scope):** *Owner answer* (you answered that exact question), *Owner ruling* (you settled a disputed rule), *Owner direction* (you stated a goal; for that goal only).
- **Never counts as decided:** *Agent-accepted default* (a reversible default agents picked, not your answer), *Agent triage* (an agent narrowed, deferred or moved work), *Inference* (reasoned from facts, not stated by anyone), *Unverified* (nobody checked it; never build on it).

Class: all four cards are **Open** (they need your answer). Later a card may become **Decided** (you answered), **Locked in** (follows from a decision of yours; shown as an inference) or **Moved** (another issue owns it). `N/A` means the source holds nothing for that field; it is never a guess.

</details>

{{CARDS D1 TO D4}}
```

Why this frame: the index is what a person reads first (spec s2: the index shows card id, plain question, class and state, with no recommendation; so no pick appears in it, on purpose). One card per decision is the spec's own rule for many decisions. "Needs first" is the spec's `edges.json` (s5) in plain words.

## 2. Card template (every Decide field, REQUIRED or OPTIONAL, N/A rule, legends)

Rule for every field: write the value, or `N/A: <one phrase saying why the source holds nothing>`. A bare `N/A`, a blank or a guess is never allowed (spec s2: a justified "none" is allowed, blank text is not). Spec s2 says all card fields are required, so every spec field below is REQUIRED; OPTIONAL marks only the two things the exemplar has and the spec does not name. One card is one `<details>`; one decision per card.

### 2.1 Card skeleton (copy, fill, keep the block order)

```markdown
<details>
<summary><b>D#</b> · the question in plain words · <code>CLASS</code> · state</summary>

**🆔 Identity.** ID · asked as · source (place, date) · revision · digest · also known as
**❓ Need.** bullets: Choice / Why now / Affected / Cost of waiting
**🏷️ Status.** Class · Authority · Conflicts
**📚 Context.** Words used · Needs first · table: Premise | Authority label | Source
**🧭 Options.** table: Option and what it does | For | Against | Reversible · Feasible (fact ids inline); then one line: Ask the owner · Defenders
**⭐ Pick (the AI agents' suggestion, not yours).** Option · why it beats each rival · Confidence (basis, uncertainty)
**🔍 Validation.** Claims total and checked · Unknowns · Searched sources · (OPTIONAL) Re-run personally
**🔗 Effects.** bullets: related work: what changes for it; permission needed
**🔀 Would flip.** bullets: changed condition → alternate winner (why; observable trigger; who resolves)
**🗨️ Response.** Question · one bullet per answer: what it does · If you wait · Default · Authorizes

</details>
```

### 2.2 Field table (the ten spec field groups against their place in the card)


| Field (spec s2 JSON key)                                       | Card block and place                                                                                     | Need     | When absent                                                                                                                                                                                                      |
| -------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                                                           | Identity, ID; summary line                                                                               | REQUIRED | Never absent: stable `D#`                                                                                                                                                                                        |
| `title`                                                        | Summary line                                                                                             | REQUIRED | Never absent                                                                                                                                                                                                     |
| `question`                                                     | Identity, asked as (the issue's or owner's own words)                                                    | REQUIRED | `N/A: raised by an agent`, and who                                                                                                                                                                               |
| `source_location`                                              | Identity, source                                                                                         | REQUIRED | `N/A: source not recorded` (the card then fails the unsourced-line rule, spec s4)                                                                                                                                |
| `revision`, `digest`                                           | Identity, r# and digest                                                                                  | REQUIRED | digest: `N/A: no card file yet` (true until the pipeline is built)                                                                                                                                               |
| `aliases`                                                      | Identity, also                                                                                           | REQUIRED | `none: no other numbering`                                                                                                                                                                                       |
| `choice`, `why_now`, `affected`, `cost_of_waiting`             | Need, four bullets                                                                                       | REQUIRED | `N/A: source names none`; `affected` may be `none: <reason>`                                                                                                                                                     |
| `class`                                                        | Status, Class; summary line; index                                                                       | REQUIRED | Never absent: Decided, Locked in, Moved or Open (spec s5)                                                                                                                                                        |
| `authority_labels`, `premise_ids`                              | Status, Authority; Context table, Authority label column                                                 | REQUIRED | `no owner label found (read: <sources>)`                                                                                                                                                                         |
| `conflicts`                                                    | Status, Conflicts                                                                                        | REQUIRED | `none`                                                                                                                                                                                                           |
| `glossary`                                                     | Context, Words used                                                                                      | REQUIRED | `none: no codes or terms used`                                                                                                                                                                                   |
| `dependencies`                                                 | Context, Needs first; index column                                                                       | REQUIRED | `nothing`                                                                                                                                                                                                        |
| `constraints`, `defaults`                                      | Context table; an agent default carries label Agent-accepted default and is never listed as a constraint | REQUIRED | `none: <reason>`                                                                                                                                                                                                 |
| `options[].id, name, description`                              | Options, first column (letter, then the name and what it does in one cell)                               | REQUIRED | Do nothing and ask the owner on every OPEN card (spec s6), even when rejected                                                                                                                                    |
| `options[].benefit`, `cost`                                    | Options, For and Against                                                                                 | REQUIRED | `N/A: source gives none` (never invented)                                                                                                                                                                        |
| `options[].reversibility`, `feasibility`                       | Options, Reversible · Feasible                                                                           | REQUIRED | `N/A` for each unknown half                                                                                                                                                                                      |
| `options[].evidence_refs`                                      | Fact ids inline in For and Against                                                                       | REQUIRED | `N/A: no evidence id`                                                                                                                                                                                            |
| `options[].defender`                                           | Options, the line under the table                                                                        | REQUIRED | `Defenders: N/A, no Decide debate was run`                                                                                                                                                                       |
| `pick.option_id`, `beats_each_rival`                           | Pick, option and why it beats each rival                                                                 | REQUIRED | `N/A: no recommendation was made`                                                                                                                                                                                |
| `confidence_level`, `confidence_basis`, `uncertainty`          | Pick, Confidence                                                                                         | REQUIRED | `N/A: no source gives one`. Otherwise high, moderate or low with the strongest rival named; a number is labelled uncalibrated; a bare percentage fails (spec s2). The exemplar's bare percentages are not copied |
| `claims_total`, `claims_checked`                               | Validation                                                                                               | REQUIRED | `N/A: no claim inventory was run`                                                                                                                                                                                |
| `unknowns`                                                     | Validation, Unknowns                                                                                     | REQUIRED | `none`, only if a verifier says so                                                                                                                                                                               |
| `searched_sources`                                             | Validation, Searched sources                                                                             | REQUIRED | `N/A: not recorded`                                                                                                                                                                                              |
| What the author re-ran personally (exemplar, no spec field)    | Validation, Re-run                                                                                       | OPTIONAL | Omit the sentence                                                                                                                                                                                                |
| `effects[]`                                                    | Effects bullets                                                                                          | REQUIRED | `none: <reason>`                                                                                                                                                                                                 |
| `flips[]`                                                      | Would flip bullets                                                                                       | REQUIRED | `N/A: no sensitivity step was run`, plus the one reason a flip would have to remove. The spec's `pack` check fails a card with no flip: open question Q1, section 5                                              |
| Re-evaluation under an owner what-if (exemplar, no spec field) | Second list under Would flip headed "Re-evaluation r2"; the revision goes up by one                      | OPTIONAL | Omit                                                                                                                                                                                                             |
| `answer_question`                                              | Response, Question (the exemplar's "sentence for the owner")                                             | REQUIRED | Never absent                                                                                                                                                                                                     |
| `answer_lines[]`                                               | Response, one bullet per option saying what choosing it does                                             | REQUIRED | Never absent                                                                                                                                                                                                     |
| `wait_consequence`, `default_if_unanswered`, `authorizes`      | Response, last line                                                                                      | REQUIRED | `nothing: only records your answer`                                                                                                                                                                              |


### 2.3 Legends

Authority labels (spec s3), shown once in the collapsed box of section 1: Owner answer, Owner ruling and Owner direction may be reported as decided (direction only for that goal); Agent-accepted default, Agent triage, Inference and Unverified may not. A card is `Decided` only with at least one owner-labelled premise that has a dated, verified source. The words "decided", "owner accepted" and "owner ruled" appear only in a row that carries an owner label. A "blocked by" claim cites only owner-labelled premises; an agent default reads "an agent default you can lift". Classes (spec s5): Decided, Locked in, Moved, Open, one line each in the same box. State words: `Awaiting your answer`, `Answered (date, message)`, `BLOCKED` (failed its checks after two repairs, spec s2), `Moot (needs D#)`.

### 2.4 Rules the cards obey (all from the spec)

- One decision, one question, one answer line per option; never "accept all" (spec s2).
- Every code, issue number and option letter is explained where it first appears in the card; links are an audit trail only, the text carries every decision-changing fact (spec s2).
- Every file path in a card is absolute; every factual sentence cites a fact id or carries Inference or Unverified (spec s2).
- No length compression of a decision: a card may pass the 350 to 700 word target with a reason, and no required field is dropped to save space (spec s2). The 65,536 character limit of a GitHub issue body collides with this rule: see weakness 1 in section 6.2 and open question Q9.
- The durable view is the card (collapsed here); the chat view prints one complete card open with its answer lines, then waits (spec s2).

## 3. D1 to D4 rendered (facts from FINAL-body.md only)

Paste this where the frame in section 1 says `{{CARDS D1 TO D4}}`. Facts come from FINAL-body.md; the only other checks are the ones named in an Authority row. No owner has answered any of D1 to D4, so every card is OPEN and none is shown as decided. Every confidence field is `N/A` because FINAL-body.md gives no confidence figure for any of them. Defenders are `N/A` because the options came from three drafting agents and one judge, not from a Decide debate. "RC1" to "RC3" are root causes 1 to 3 in "What was tried", section 4.

```markdown
<details>
<summary><b>D1</b> · What happens to issue 534? · <code>OPEN</code> · awaiting your answer</summary>

**🆔 Identity.** `D1` · asked as "What happens to issue 534?" · source: this body, [HUMAN] row 1 and Pick-up D1, 2026-11-27 · r1 · digest N/A (no card file) · also: Part C item C1.

**❓ Need.**
- **Choice:** whether anyone acts on 534's launched session, and how.
- **Why now:** the session started 2026-11-27 03:26 UTC and stopped early (only `scout.md` exists); the watcher saved it as `unknown` and will not relaunch it; `status` lists it only from about 2026-11-28 03:26 UTC, without level, stage or claim line (F6).
- **Affected:** issue 534; its Orca terminal (connected, shows unrelated work, yours); the watcher's entry for 534.
- **Cost of waiting:** nothing changes; the entry clears itself only if the session posts its claim marker (F4, F5).

**🏷️ Status.** `OPEN`. No owner label found (read: this body; requirements rows R23, R31, R35 to R38; the memory files in "Relevant files", D). Conflicts: none.

**📚 Context.** *Words used:* **`unknown`** = the watcher could not confirm the session started. **Claim** = the session's first job on an issue. **Full Submit** = the level where the agent may push a branch and open a pull request. **`reset`** = `issue-watch reset`, lets the watcher launch again. *Needs first:* nothing.

| Premise | Authority label | Source |
|---|---|---|
| 1. The watcher never relaunches an `unknown` launch by itself | Inference (from your 2026-11-21 ruling R38 adopting PR 707's design; the rule "FR-21" quoted in issues 819 and 788 was not read) | `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, row R38 |
| 2. Every push and merge needs a person's typed go | Owner ruling (R38 part D) | same row |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** Leave it: do nothing | Cannot start a second agent; clears itself if the claim posts its marker (F4, F5) | 534 makes no progress; nothing says whether the session is dead (F1) | Yes · Yes |
| **b.** A person stops or redirects the session by hand, and closes or re-scopes 534 | Prepares a clean re-run | Touches a terminal that is yours (F9) | N/A · Yes |
| **c.** You run `issue-watch reset 534 --forfeit-guarantee`; the watcher may launch 534 again | Gets 534 running | May start a **second** Full Submit agent while the first lives; needs Status moved to an allowed value and `Approved` set again; the issue 703 hook warning may recur (F7) | N/A · Yes, owner only |

**Ask the owner:** N/A (you are asked). **Defenders:** N/A (no Decide debate).

**⭐ Pick (the AI agents' suggestion, not yours).** **a** now; **b** if you want 534 re-run later; **c** only once the old session is confirmed dead. Beats c: cannot start a second agent. Beats b: leaves your terminal alone. Confidence: N/A (no source gives one).

**🔍 Validation.** Claims total N/A, checked N/A (no claim inventory was run; a second reader re-ran F1 to F11). Unknowns: why the claim stopped; who set Status `Backlog` and cleared `Approved` at about 13:36 UTC; what the terminal shows now. Searched sources: N/A.

**🔗 Effects.**
- Issues 819 and 821 (open): nothing changes (819 needs an operation id, a number Orca gives a launch, which 534 lacks; the store is never edited by hand). Permission: N/A.

**🔀 Would flip.**
- You want 534 re-run later → **b** (the Pick-up note's rider; trigger: you say so; resolves: you).
- The old session is confirmed dead → **c** becomes allowed, not the pick (rider; trigger: the terminal shows it ended; resolves: you).

**🗨️ Response.** *Question:* for issue 534, do you choose a (leave it), b (you handle the session by hand and close or re-scope 534), or c (you run `reset` yourself)?
- **a:** nothing changes; 534 stays `unknown`.
- **b:** you, a person, stop or redirect the session and close or re-scope 534; no agent touches the terminal.
- **c:** you run `reset` in your own terminal; the watcher may then launch a second agent; no agent does anything.

If you wait or do not answer: same as a, the card stays open. Authorizes: only recording your answer; under any answer no agent touches the 534 terminal, runs `reset` or relaunches 534.

</details>

<details>
<summary><b>D2</b> · Rulebook fix only, or also a <code>status</code> change? · <code>OPEN</code> · awaiting your answer</summary>

**🆔 Identity.** `D2` · asked as "Rulebook fix (A) only, or also a `status` change (B)?" · source: this body, [HUMAN] row 2, Pick-up D2 and "Done when" Step 0, 2026-11-27 · r1 · digest N/A (no card file) · also: Part C item C2.

**❓ Need.**
- **Choice:** (A) one edit to the supervising session's rulebook, (A+B) that edit plus a change to what `issue-watch status` shows, or (neither).
- **Why now:** "Done when" Step 0 says the owner records which applies before any agent edits a file.
- **Affected:** A: `src/superclaude/core/WORKER-CONTRACT.md` and its test file. B: the watcher's `status` code and its tests. Every project sharing the contract text.
- **Cost of waiting:** no agent may edit a file; the next launch that stops early could again get guessed values (RC1, RC2).

**🏷️ Status.** `OPEN`. No owner label found for this decision. Conflicts: none.

**📚 Context.** *Words used:* **A** = the rulebook edit (the worker contract's adoption bullet). **B** = the optional `status` change, a follow-up. **`status`** = `superclaude issue-watch status`. *Needs first:* nothing.

| Premise | Authority label | Source |
|---|---|---|
| Part A touches only two allowed files and about 60 changed lines (a larger diff needs your word) | Agent triage (a proposed limit) | Guardrails (a), (b) |
| A `status` change alters pinned test behaviour and must update those tests on purpose | Inference (test names from draft B; line numbers not re-read) | "Relevant files", section B |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** A now (one bullet and its tests); B later as its own pull request | Small; one file plus tests; revert one commit and nothing else needs undoing (RC1, RC2, Rollback) | Leans on a best-effort side file; names a watcher file layout; same file as issues 772 and 774 (merge conflict); leaves the blind spot (RC3) | Yes · Yes |
| **b.** A and B together | Fixes the blind spot (RC3) at once | B changes Python and pinned tests; bigger than the 60-line guardrail; overlaps issues 816 and 819 | N/A · Yes |
| **c.** Neither: do nothing | No change risk | The contract still names no source of level and stage, so the 534 mistake can repeat (Inference) | Yes · Yes |

**Ask the owner:** N/A (you are asked). **Defenders:** N/A (no Decide debate).

**⭐ Pick (the AI agents' suggestion, not yours).** **a.** Beats b: B changes Python and pinned tests, so it is better reviewed alone. Beats c: c leaves the 534 mistake possible. Confidence: N/A (no source gives one); uncertainty: whether a `status` change is safe near `launch.retry_argv` is unverified.

**🔍 Validation.** Claims total N/A, checked N/A. Unknowns: what `launch.retry_argv` does; the test line numbers (not re-read); which other tests mention `status_report`. Searched sources: N/A. Master changed the contract file by about 72 lines, so the pinning tests are re-read on the chosen base (D4).

**🔗 Effects.**
- Issues 772 and 774 (open; same contract file): possible merge conflict; whoever lands second rebases. Permission: N/A.
- Issues 816 (alert after three bad cycles) and 819 (retry of unknown launches): B overlaps them. Permission: N/A.

**🔀 Would flip.**
- You decide the blind spot (RC3) must be fixed now → **b** (only B fixes RC3; trigger: you say so; resolves: you).

**🗨️ Response.** *Question:* do you want the rulebook fix only (A), the fix plus the `status` change (A+B), or neither?
- **a (A only):** an agent may prepare the rulebook edit and tests locally; no push or pull request without your typed go; B is not started.
- **b (A+B):** same as a, and B is prepared as a linked follow-up; D3 then decides where it lives.
- **c (neither):** no file changes; the fix is dropped.

If you wait or do not answer: no file changes, the card stays open (Step 0). Authorizes: recording your answer and, for a or b, local edits only.

</details>

<details>
<summary><b>D3</b> · Where does the <code>status</code> change live? · <code>OPEN</code> · awaiting your answer (only if D2 includes B)</summary>

**🆔 Identity.** `D3` · asked as "Where does B live?" · source: this body, [HUMAN] row 3 and Pick-up D3, 2026-11-27 · r1 · digest N/A (no card file) · also: none, no other numbering.

**❓ Need.**
- **Choice:** if B is wanted, which pull request carries it.
- **Why now:** only after D2 says A+B; otherwise this card is moot.
- **Affected:** issues 816 and 819; the files in "Relevant files", section B.
- **Cost of waiting:** none; B is a follow-up.

**🏷️ Status.** `OPEN`. No owner label found. Conflicts: none.

**📚 Context.** *Words used:* **B** = the `status` change (see D2). **Operation id** = the number Orca gives a launch; 534 has none. *Needs first:* **D2**.

| Premise | Authority label | Source |
|---|---|---|
| B must not duplicate issue 816 or 819; the pull request says which it belongs to, or you say keep them separate | Agent triage | "Done when", Part B item 4 |
| Issue 819 is a poor home for a case like 534 because it needs an operation id 534 lacks | Inference (marked INFERRED in this body) | Pick-up note D3 |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** B in its own pull request, linked to issues 816 (alert after three bad cycles) and 819 (retry an unknown launch through its operation id) | Keeps a Python and pinned-test change apart from the rulebook edit | Overlaps two open issues, so the pull request must say which it belongs to | N/A · Yes |
| **b.** Fold B into issue 816 (the alert work) | Same area (what `status` reports) | 534's state ends each cycle with exit 0, so the alert would not flag it (RC3) | N/A · Yes |
| **c.** Fold B into issue 819 (the retry work) | Same topic (unknown launches) | Needs an operation id 534 lacks, so as written it does not cover 534; whether Orca's retry could start a second session is unverified | N/A · Yes |
| **d.** Do nothing: no B | Matches D2 answer a or c | The blind spot (RC3) stays | Yes · Yes |

**Ask the owner:** N/A (you are asked). **Defenders:** N/A (no Decide debate).

**⭐ Pick (the AI agents' suggestion, not yours).** **a**, linked to both issues. Beats c: it cannot cover 534 as written. Beats b: the alert would not flag 534 either. Confidence: N/A (no source gives one); uncertainty: that 819 is a poor home is an inference.

**🔍 Validation.** Claims total N/A, checked N/A. Unknowns: whether Orca's retry can start a second session (owner question Q2 in issue 819 is unanswered). Searched sources: N/A.

**🔗 Effects.**
- Issues 816 and 819 (open): overlap on `status` and exit codes; 819's rule that the watcher never relaunches must stay true. Permission: N/A.

**🔀 Would flip.** N/A: no sensitivity step was run. The one reason a flip would have to remove, as the source states it: issue 819 needs an operation id that 534 lacks.

**🗨️ Response.** *Question:* if B is wanted, do you choose its own pull request, a home inside issue 816, or a home inside issue 819?
- **a (own pull request):** B becomes its own pull request, linked to 816 and 819.
- **b (issue 816):** B is folded into the alert work.
- **c (issue 819):** B is folded into the retry work.
- **d (no B):** nothing is built; matches D2 answer a or c.

If you wait or do not answer: B has no home and is not started, the card stays open. Authorizes: recording your answer only.

</details>

<details>
<summary><b>D4</b> · Which base branch for the pull request? · <code>OPEN</code> · awaiting your answer</summary>

**🆔 Identity.** `D4` · asked as "Base branch for the pull request?" · source: this body, [HUMAN] row 4, Pick-up D4 and "Done when" Part A item 7, 2026-11-27 · r1 · digest N/A (no card file) · also: "open decision 4" in Part A.

**❓ Need.**
- **Choice:** which branch the fix branch starts from and the pull request targets.
- **Why now:** Part A item 7 opens the pull request only from "the base branch decided" here.
- **Affected:** the pull request base; the contract bullet's line (302 on master, 296 on integration, F11); merge risk with issues 772 and 774.
- **Cost of waiting:** none until work starts; until you answer, agents follow the repo's `CLAUDE.md`.

**🏷️ Status.** `OPEN`. No owner label found. Conflicts: the repo `CLAUDE.md` (`integration`) against your 2026-11-17 rule (`origin/master`), unresolved; your rule is narrower (premise 2), so not a proven conflict (Inference).

**📚 Context.** *Words used:* **`integration`** = the branch where feature work is tested before release. **`master`** = the production branch; 8 commits ahead of integration, none behind (F10, changes within hours). *Needs first:* nothing.

| Premise | Authority label | Source |
|---|---|---|
| 1. The repo `CLAUDE.md` says branch from `integration` and open pull requests against it | Unverified as an owner label (no author or date found). Seen at lines 73 and 294 on 2026-11-27; an earlier copy loaded at the start of some sessions said `master` | `/home/coder/workspaces/worktrees/IronClaude/Coordinator/CLAUDE.md` |
| 2. Before pushing stage 3 work of issue 552 (and later work of that kind), rebase onto the current `origin/master` | Owner direction (2026-11-17, scope: that work only); applying it to this fix is an Inference | `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/rebase-on-master-before-pr.md` |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** Branch from and target `integration` | What the repo `CLAUDE.md` says; the notes on issue 703 agree | Your 2026-11-17 rule points at `master` | N/A · Yes |
| **b.** Branch from and target `master` | Superset of integration by 8 commits, so it has the needed code (F10); matches your 2026-11-17 rule | Contradicts the repo `CLAUDE.md` text | N/A · Yes |
| **c.** Do nothing: no answer, so default a applies | Agents are never blocked | You did not choose | Yes · Yes |

**Ask the owner:** N/A (you are asked). **Defenders:** N/A (no Decide debate).

**⭐ Pick (the AI agents' suggestion, not yours).** **a** (`integration`), until you answer. Beats b: it follows the file agents are told to follow. Confidence: N/A (no source gives one); uncertainty: only the superset fact was verified, so either base has the needed code.

**🔍 Validation.** Claims total N/A, checked N/A. Unknowns: whether the bullet is at line 296 on integration (draft B). Searched sources: N/A. Re-run: F10 by the judge; `CLAUDE.md` lines 73 and 294 by this layout's author.

**🔗 Effects.**
- Part A item 7 (the pull request): opens against the chosen base, only after your typed go, through `/sc:pr-submit --monitor 3`. Permission: your typed go.

**🔀 Would flip.**
- You answer `master` → **b** (your answer is the owner label this card lacks; trigger: you say so; resolves: you).

**🗨️ Response.** *Question:* should the pull request start from `integration` or from `master`?
- **a (`integration`):** the branch starts from `integration` and the pull request targets it.
- **b (`master`):** the branch starts from `master` and the pull request targets it.

If you wait: the default is `integration`. Authorizes: the base choice only; no push or pull request without your typed go.

</details>
```

## 4. Agent-side mirror (Pick-up note and Part C)

Principle: decisions are authored once, as the cards. The agent side keeps no second copy of D1 to D4 (the Pick-up note's "Open" paragraph is the duplicate that could drift), and it keeps the settled premises with their authority labels so no agent reports an agent default as decided.

**Which side wins on conflict.** About a decision (its options, its authority labels, its class or state) the card in the [HUMAN] block wins. About the value of a fact (F1 to F11) the fact register in the [AGENT] record wins, because it is re-run by command. For everything else the existing rule stays: the [AGENT] record wins. Either side that finds a disagreement fixes the losing side and tells the owner. This overrides the sentence at the top of the body only for decisions (section 5).

**Exact replacements (agent side).**

R1. Quick reference, "Read order": the clause `the Pick-up note (Open decisions, Forbidden)` becomes `the Pick-up note (Settled premises, Forbidden) and the decision cards D1 to D4 in the [HUMAN] block`.

R2. Pick-up note, "Read this first": `on the four open decisions below` becomes `on the four open decisions (cards D1 to D4 in the [HUMAN] block)`.

R3. Pick-up note, "Decisions: made, open, forbidden": replace the whole `**Already made (do not reopen):** ...` paragraph with the block below. Reason: today that paragraph calls an agent triage and a contract sentence "already made". Each row now carries its label, and only owner-labelled rows are "decided".

```markdown
**Settled premises.** Owner ruling, Owner answer and Owner direction rows are decided (a direction only for its goal): do not reopen them. Every other row is a working assumption: use it, say so to the owner, never call it "decided".

| ID | Premise | Authority label | Source |
|---|---|---|---|
| S1 | PR 707's merged watcher design is the design; none of Clay's issue-655 design is adopted | Owner ruling, 2026-11-21 (R38) | requirements.md, row R38 (full path in card D1, premise 1) |
| S2 | A person's typed go is needed for every push and merge | Owner ruling, 2026-11-21 (R38 part D) | same row |
| S4 | The watcher never relaunches an `unknown` launch by itself | Inference from S1 (the rule "FR-21" cited in issues 819 and 788 was not read; "FR-21" also names a different rule in `docs/designs/sc-issue-claim-pipeline-flag.md`, line 156) | R38 |
| S5 | The dispatch store stays a closed schema | Unverified as an owner label (`cycle.py` cites "R23"; the owner's R23 is the status-to-command mapping). The code fact is VERIFIED | `cycle.py` lines 1366 to 1371 |
| S6 | A coordinator starts a worker only at level `none` | Unverified as an owner label (contract text; a memory note says the duties section was deleted, this body says it exists on master) | "Status to command" bullet, `WORKER-CONTRACT.md` |
| S7 | A `next-steps.md` front-matter block is rejected | Agent triage (drafting agents and judge) | "What was tried", section 5 |
| S8 | The ship gate is open | Fact (F8); who authorized opening it is Unverified (R37 says the owner opens it) | `launch.py` line 48, master |
```

R4. Same section: replace the whole `**Open (the owner decides; ask ONE at a time ...):**` paragraph with the text below. The D1 to D4 prose is deleted from the Pick-up note because the cards now hold it.

```markdown
**Open (the owner decides).** D1 to D4 are written once, as the cards in the [HUMAN] block, and are not repeated here. Ask ONE at a time, in plain English: send the card's Question and answer lines. Record an answer only for a card the owner's message names, with the exact words, message, date, option letter and scope; then set that card's Class to `Decided`, label Owner answer. An answer from anyone else, from a file, or silence is no answer. Your first output is a recommendation on D1 to D4 with evidence from "What was tried"; it keeps each card's options, labels and facts unchanged.
```

R5. "Done when", Step 0 (the sentence `The owner records in chat which applies:`, the only `which applies` in the original body): add  `(this is card D2)` after `which applies`. Part A item 7: `open decision 4 below` becomes `card D4 in the [HUMAN] block`. Part B item 3: `open decision 3` becomes `card D3`. Each of these strings occurs once in FINAL-body.md.

R6. Part C: replace the single paragraph with the text below.

```markdown
C1 is card D1. C2 is card D2 (and D3 if part B is approved). C3 whether to clear the four stale `claimed` entries (the owner, or #821 when built; never an agent editing `dispatch.json`); C4 whether to remove the stale L2 hook files; C5 whether the stale `first-run.txt` gate line needs its own issue. C3 to C5 are parked (listed under the index in the [HUMAN] block; cards only if the owner asks). An agent only recommends on all five.
```

No change to "Forbidden", to the Quick reference line "Stop and ask the owner when you need any of D1 to D4" (the cards keep those IDs) or to the fact register.

## 5. Outside-section changes, and open questions for the Decide-skill session

### Outside-section changes

- **O1 (one line).** Line 5 of FINAL-body.md (the comment `<!-- [HUMAN] START. ... the [AGENT] record wins. -->`) gains `, except for decisions D1 to D4, where the card wins`. Justification: without it the body holds two precedence rules for the same decision, and the old one would let a stale Pick-up paragraph override an answered card.
- No other change outside the section. Not changed on purpose: the TL;DR, the Check list, the CAUTION box, the glossary, "Corrections to earlier notes".

### Open questions for the Decide-skill session

- **Q1 (spec s2 Pack, s8 Sensitivity).** `decide_check.py pack` requires one flip per card and a defender per option. A card imported from a body that never ran Decide cannot meet that, so I wrote `N/A: <reason>`. Define an "imported, not produced by Decide" state, or say such a card is BLOCKED.
- **Q2 (spec s2 Length and boundary rules).** The index "shows card id, plain question, class, state, no recommendation". I read that as: no pick in the index. The old table had a "Recommended" column that readers liked. Say whether the index may carry the pick.
- **Q3 (spec s3, s4).** A fact verified by an agent has no authority label (the seven labels describe who supplied a premise). I cite facts by id (F1 to F11) and label only premises. Define the id form for facts that come from a body, not from `evidence.json`.
- **Q4 (spec s3).** No label fits a rule whose author is unknown (a line of a project instructions file, a contract sentence). I used Unverified. Add a "project rule" label or confirm Unverified.
- **Q5 (spec s3).** Owner direction counts "for that direction only, not for unstated implementation". R38 adopts a whole design; a single rule inside it (S4) is implementation. I labelled it Inference. Confirm.
- **Q6 (spec s6).** "Ask the owner" must be on every OPEN card. When the owner is the person being asked, I wrote `N/A: you are the one asked`. In D4 there is also no neutral "do nothing" (a pull request needs a base), so option c is "no answer, default a". Confirm both are allowed.
- **Q7 (spec s2 vs exemplar).** The exemplar records what the author checked personally. The spec has counts but no such field. I added an OPTIONAL "Re-run" line. Decide whether it is REQUIRED.
- **Q8 (spec s2).** `confidence_level` is required, but a source can give none. `N/A` is my rule. Confirm it does not fail `pack`.
- **Q9 (spec s2 Length).** A GitHub issue body holds at most 65,536 characters. The spec bans compressing a decision card. Define the overflow rule (index in the body and cards in a file, or in a comment). This layout fits only because the Pick-up note's duplicate D1 to D4 prose is deleted (section 4, R4); with 10 or more cards it would not.
- **Q10 (spec s2).** The spec names a durable file and a chat view but no GitHub issue view. I used collapsed `<details>` per card. Define a renderer profile for it.
- **Q11 (spec s9).** My R4 says the agent sets a card to `Decided` after the owner's answer in chat. The spec says Decide never edits GitHub and only writes a recording plan. State which session edits the body in this case.

## 6. Self-check

### 6.1 Every Decide rule or field against where this layout puts it


| Decide field or rule                                               | Where                                              | REQUIRED or OPTIONAL                  | N/A rule                                              |
| ------------------------------------------------------------------ | -------------------------------------------------- | ------------------------------------- | ----------------------------------------------------- |
| Ten card field groups (spec s2)                                    | Section 2.2, all rows; blocks in spec order        | REQUIRED (2 exemplar extras OPTIONAL) | `N/A: <reason>`, never bare                           |
| Index: id, question, class, state, edges (spec s2, s5)             | Section 1 table                                    | REQUIRED                              | `nothing` in "Needs first"                            |
| Durable view versus chat view (spec s2)                            | Section 2.4 last bullet                            | REQUIRED                              | none                                                  |
| One decision at a time, answer lines, no "accept all" (spec s2)    | Index intro; Response block                        | REQUIRED                              | none                                                  |
| Seven authority labels, only owner labels "decided" (spec s3)      | Section 1 legend box; Context premises table       | REQUIRED                              | `no owner label found (read: ...)`                    |
| Classification: decided, locked in, moved, open (spec s5)          | Section 1 legend; Status block; index Class column | REQUIRED                              | never absent                                          |
| Do-nothing and ask-the-owner options on every OPEN card (spec s6)  | Options table and the "Ask the owner" line         | REQUIRED                              | `N/A: you are the one asked` (open question Q6)       |
| Options with for and against (exemplar, spec s2)                   | Options table                                      | REQUIRED                              | `N/A: source gives none`                              |
| Pick with confidence level and basis; no bare percentage (spec s2) | Pick block                                         | REQUIRED                              | `N/A: no source gives one`                            |
| Validation counts, unknowns, searched sources (spec s2, s7)        | Validation block                                   | REQUIRED                              | `N/A: no claim inventory was run`                     |
| Author re-ran personally (exemplar)                                | Validation block                                   | OPTIONAL                              | omit                                                  |
| Implications for named issues (exemplar)                           | Effects block                                      | REQUIRED                              | `none: <reason>`                                      |
| Would-flip conditions (spec s8)                                    | Would flip block                                   | REQUIRED                              | `N/A: no sensitivity step was run` (open question Q1) |
| Re-evaluation table after an owner what-if (exemplar)              | Second list under Would flip                       | OPTIONAL                              | omit                                                  |
| Sentence for the owner (exemplar)                                  | Response, Question                                 | REQUIRED                              | never absent                                          |
| Wait consequence, default, what an answer authorizes (spec s2)     | Response, last line                                | REQUIRED                              | `nothing: only records your answer`                   |
| Every code glossed; absolute paths; facts cite ids (spec s2)       | "Words used"; Source column; F-ids                 | REQUIRED                              | none                                                  |
| BLOCKED and PARTIAL states (spec s2)                               | State words, section 2.3                           | REQUIRED when a card fails            | not applicable to D1 to D4 today                      |
| Recording only after the owner's answer (spec s9)                  | Section 4, R4; Authorizes line                     | REQUIRED                              | none                                                  |


### 6.2 Weaknesses of this layout

1. Size is the main risk. The four cards are about 15.5 K characters and the pasted body ends at 65,130 of the 65,536 allowed (6.3), so a fifth card, or a longer answer recorded on a card, would not fit (Q9). To get there I cut optional prose, extra would-flip rows, most "re-run personally" lines and an effects row or two; trimming further would drop required spec fields.
2. Spec fidelity costs noise. Because D1 to D4 never ran through Decide, many fields are `N/A` (confidence, defenders, claim counts, searched sources, most flips). They are honest but make the cards look emptier than a real pack, and they would fail the spec's own `pack` checks (Q1).
3. The index shows no pick, so the one-glance recommendation of the old table is gone from the top; a reader must open a card to see the agents' suggestion. This follows spec s2 literally and may be wrong (Q2).
4. Terms repeat across cards (`unknown`, A and B, issues 816 and 819, the contract file) because each card must be readable alone for the blind-reader test; that adds length and a small drift risk if one card is edited and another is not.
5. Collapsed `<details>` hide all four cards by default, so a person skimming the issue sees only the index; the chat view must carry the full card, and the two views can diverge.

### 6.3 Size note

Method: I applied sections 1, 3 and 4 (frame plus cards, R1 to R6 and the O1 line) to a copy of FINAL-body.md in memory with a script (`uv run python`, nothing written), asserting that every `old` string of R1, R2, R5 and O1 exists in FINAL-body.md exactly where I say it does. Result, counting characters: FINAL-body.md today 47,747; after the paste 65,130; limit 65,536; headroom 406. The nine `<details>` open and close tags balance (four already in the body, plus the legend box and the four cards). The GitHub alert count stays at 2 (IMPORTANT, CAUTION), neither nested nor adjacent, and no em dash or en dash appears in any pasted text. Not measured: how GitHub renders the collapsed cards (not previewed; tables inside `<details>` need the blank lines I left after each `<summary>` and each heading).

Size was bought mostly by deleting the Pick-up note's duplicate D1 to D4 prose (R4, about 2.4 K) and by merging the "What it does" column into the option cell. If the owner prefers a roomier layout, the fallback is to keep the index and the four-card summary lines in the body and put the full cards in one comment on the issue (Q9); this file does not assume it.