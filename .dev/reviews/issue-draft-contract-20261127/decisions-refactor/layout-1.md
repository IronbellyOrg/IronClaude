# Layout 1: compact decisions and questions section (agent layout-1, angle: most compact human-readable layout that holds every Decide field)

Written 2026-11-27 by agent layout-1 for COORD-IronClaude. Brief: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/decisions-refactor/00-brief.md`. Target body: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/FINAL-body.md`. Spec cited as "spec section N": `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md`. Where the spec and the exemplar `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/03-EXEMPLAR-decision-pack.md` differ, the spec wins and the difference is named.

Contents: 1 Section layout (paste-ready frame) | 2 Card template | 3 D1 to D4 rendered (paste-ready cards) | 4 Agent-side mirror | 5 Outside-section changes and open questions | 6 Self-check.

How to assemble: paste section 1's block (between `PASTE START 1` and `PASTE END 1`) in place of the table headed "4 decisions", then paste section 3's block (between `PASTE START 3` and `PASTE END 3`) directly under it.

## 1. Section layout

Design in four lines. (1) One index table, one row per decision, five columns, readable without opening anything. (2) One legend, written once for the section and collapsed. (3) One collapsed card per decision, same row order every time, so a reader learns the shape once. (4) The cards are the only copy of a decision's options, facts and answer lines; the agent side points to them (section 4). It adds no GitHub alert: the body's human block already holds two (IMPORTANT at the top, CAUTION at the bottom), which is the brief's maximum, so the "nothing is decided" warning is a bold line.

<!-- PASTE START 1 -->
### 🗳️ Decisions for you (4 open; answer one at a time in chat, no file needed)

**Nothing below is decided yet.** Every pick is the **agent's recommendation**, not yours. A decision counts as made only when it rests on an owner label (legend below). These cards were written by hand from this body (source: this body's facts and Pick-up note; revision r1, 2026-11-27), not produced by the Decide pipeline. On every card below these are `N/A`: digest, option defenders, claim counts, confidence and its basis (no source gives one), and the "ask the owner" option (you are the one asked). No blind-reader check has run (pack state: NOT GATED).

| # | Decision, in plain words | Status | Agent's pick (not yours) | Waits on you before |
|---|---|---|---|---|
| **D1** | What happens to issue 534's stopped claim? | OPEN, no owner answer | Leave it for now | any step that touches 534 |
| **D2** | Fix the rulebook only (Part A), or also change `status` (Part B)? | OPEN, no owner answer | A now, B later as its own pull request | any file change |
| **D3** | Where does Part B live? Asked only if D2 includes B | OPEN, depends on D2 | Its own pull request, linked to #816 and #819 | Part B work |
| **D4** | Which base branch does the pull request start from? | OPEN, no owner answer | `integration` | opening any pull request |
| P1 to P3 | Parked, not asked in this issue: clear the four stale `claimed` entries; remove the stale pre-push hook files; decide if the stale `first-run.txt` line needs its own issue | OPEN, out of scope here | N/A | nothing here |

<details>
<summary>🏷️ Legend: what the Status and the labels mean (click to open)</summary>

**Status (the class of a decision)**

| State | Meaning for you |
|---|---|
| **DECIDED** | You already answered this, in words that cover this exact question. It is restated, not asked again |
| **LOCKED** | Another decision you made already forces the result. Shown as the agent's reasoning, not as your answer |
| **MOVED** | Another issue now owns it, and that issue accepted it |
| **OPEN** | You have not answered. This is the only state that asks you for something |

**Authority label on each premise (who made it true)**

| Label | Meaning | Counts as decided? |
|---|---|---|
| Owner answer | Your direct answer to this question | Yes, inside its scope |
| Owner ruling | Your explicit resolution of a disputed rule | Yes, inside its scope |
| Owner direction | Your stated goal or priority | Yes for that goal only, not for how to build it |
| Agent default | A reversible choice an agent adopted; you can lift it | No |
| Agent triage | An agent narrowed, deferred, rejected or moved work | No |
| Inference | An agent's reasoning from checked facts | No |
| Unverified | Nobody has confirmed it, or its owner origin is not shown | No |

**Facts** carry no authority label. Each cites an id from the Fact register (F1 to F11) and its tag (VERIFIED, INFERRED, UNVERIFIED). **Confidence** is high, moderate or low with a basis; a bare percentage is never shown. `N/A` means no source in this body gives it, so nothing was invented.

</details>
<!-- PASTE END 1 -->

GitHub rendering notes (alert types NOTE, TIP, IMPORTANT, WARNING, CAUTION; an alert starts with `> [!TYPE]` alone on its line): none used here. Each `<details>` needs a blank line after `</summary>` or its tables will not render. Pipes inside table cells are avoided. The index is 5 columns and stays inside a phone-width table scroll.

## 2. Card template

Rule for every field: write the content, or write `N/A` plus at most one clause saying why (for example `N/A (no source gives one)`). A blank is never allowed (spec section 2). Size rule: when a field is `N/A` for every card of a hand-written pack for the same reason (digest, defenders, claim counts, confidence), state it once in the section header (section 1 does) and the card may then omit that row or cell (the rendered cards in section 3 omit the Source and gates row and the "ask the owner" row, and keep the Defender column and the confidence words for shape); a card produced by a Decide run carries every field. REQUIRED follows spec section 2 ("All are required"); OPTIONAL marks only what the exemplar has and the spec's card does not.

````markdown
<details>
<summary><b>D# </b> · {plain question} · {STATE} · agent's pick: {short}</summary>

| | |
|---|---|
| ❓ **Choose** | {choice: one sentence} |
| ⏱️ **Why now** | {what waits or breaks otherwise} |
| 💸 **Cost of waiting** | {what waiting costs} |
| 👥 **Affected** | {related work by plain name} |
| 🏷️ **Status** | {STATE}. {authority one-liner}. Also known as: {aliases} |
| 🔗 **Depends on** | {other cards, or N/A} |
| ⚠️ **Conflicts** | {unresolved conflicts between sources, or N/A} |
| 🧾 **Source and gates** | Source: {where}. Revision: {rN, date}. Digest: {or N/A}. Gates: {script gate, blind read} |

**📌 Facts** (id and tag)
- {fact} ({F-id}, {tag})

**🔒 Premises and who said them**

| Premise | Label | Who, when, where (scope) |
|---|---|---|

**🧭 Options**

| # | Option | For | Against | Undo and feasibility | Defender |
|---|---|---|---|---|---|

**✅ Agent's pick (not yours).** {option}. Beats each rival: {one clause per rival}. Confidence: {high, moderate, low, or N/A}. Basis: {name the strongest rival}. Uncertainty: {what is unknown}.

**🔎 Checked.** Claims: {total} total, {checked} checked. Unknowns: {each one named}. Searched: {sources}. Checked by the author personally: {what, or N/A}.

**🔀 Would flip**

| If this changes | Then this wins | Why | Visible when | Who can settle it |
|---|---|---|---|---|

**🌐 Effects.** {work by plain name: what changes, permission needed, or "none" with a reason}

**📣 Answer**
- **Question:** {one question}
- **Answer 1:** this {does X}.   (one line per option)
- **If you wait:** {consequence}. **If unanswered:** {default, labelled}. **Authorizes:** {exactly what, or "nothing beyond"}.
- **Sentence for you:** "{one sentence the owner can paste back}"

**Terms:** {each code or label first used in this card, in a few words; or "all in the body Glossary: ..."}

</details>
````

Field table (every Decide field; "where" is the row or heading in the template; spec section 2 key names in brackets).

| Field | Where | REQUIRED or OPTIONAL | When absent |
|---|---|---|---|
| Id, title [`id`, `title`] | summary line | REQUIRED | never absent |
| Question [`question`] | summary line | REQUIRED | never absent |
| Source and revision and digest [`source_location`, `revision`, `digest`] | Source and gates row | REQUIRED | digest `N/A (no renderer yet)` |
| Aliases [`aliases`] | Status row, "Also known as" | REQUIRED | `N/A` |
| Choice, why now, affected, cost of waiting [`choice`, `why_now`, `affected`, `cost_of_waiting`] | first four rows | REQUIRED | `N/A` plus reason; why now may not be N/A on an OPEN card |
| Class [`class`] | Status row and summary line | REQUIRED | never absent: DECIDED, LOCKED, MOVED or OPEN |
| Authority labels, premise ids [`authority_labels`, `premise_ids`] | Premises table | REQUIRED | `N/A (no premise)` only for a card with no constraint |
| Conflicts [`conflicts`] | Conflicts row | REQUIRED | `N/A` |
| Glossary [`glossary`] | Terms line | REQUIRED | `N/A (no new term)` |
| Dependencies [`dependencies`] | Depends on row | REQUIRED | `N/A` |
| Constraints and defaults [`constraints`, `defaults`] | Premises table; a default carries label Agent default | REQUIRED | `N/A` |
| Facts with evidence refs [`evidence_refs`] | Facts list | REQUIRED | `N/A` |
| Options: id, name, description, benefit, cost, reversibility, feasibility, defender [`options[]`] | Options table; id is `#`, name and description are `Option`, benefit is `For`, cost is `Against`, reversibility and feasibility share `Undo and feasibility` | REQUIRED, every card shows do nothing and ask the owner or says why one does not apply | each cell `N/A`; defender `N/A (Decide not run)` |
| Pick: option, beats each rival, confidence level, basis, uncertainty [`pick`] | Agent's pick paragraph | REQUIRED | confidence and basis `N/A (no source gives one)`; never a bare percentage |
| Validation: totals, checked, unknowns, searched sources [`claims_total`, `claims_checked`, `unknowns`, `searched_sources`] | Checked paragraph | REQUIRED | totals `N/A (claim check not run)` |
| Checked by the author personally (exemplar "Validation (done personally)") | Checked paragraph | OPTIONAL | `N/A` |
| Effects [`effects[]`] | Effects paragraph | REQUIRED | "none" with a reason |
| Flips [`flips[]`] | Would flip table | REQUIRED | `N/A (sensitivity not run)` |
| Response: question, answer lines, wait consequence, default if unanswered, authorizes [`answer_question`, `answer_lines[]`, `wait_consequence`, `default_if_unanswered`, `authorizes`] | Answer block | REQUIRED | never absent on OPEN; on DECIDED, LOCKED, MOVED: `N/A (not asked)` |
| Sentence for the owner (exemplar Decision 4) | Answer block, last line | OPTIONAL | `N/A` |
| Earlier versions and re-evaluation after an owner what-if (exemplar Decision 1) | not in the template; add a `🕘 Earlier versions` row under Source and gates | OPTIONAL | omit the row; the Source row says `r1` |

Authority label legend and the four states are in section 1 (the block pasted into the issue), so a card never repeats them.

## 3. D1 to D4 rendered in the layout

Authority labels below were checked by this agent against `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/zero-setup-watcher-decisions.md` (R38 at line 17), `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/rebase-on-master-before-pr.md` and FINAL-body.md. None of D1 to D4 has an owner answer, so every card is OPEN. Confidence figures: no source in FINAL-body.md gives one for any decision, so every confidence cell is `N/A`. Option defenders are `N/A` because the Decide pipeline has not run.

<!-- PASTE START 3 -->
<details>
<summary><b>D1</b> · What happens to issue 534's stopped claim? · OPEN · agent's pick: leave it for now</summary>

| | |
|---|---|
| ❓ **Choose** | What, if anything, is done now about issue 534: leave it, have a person stop or redirect its session by hand and close or re-scope 534, or you reset the watcher's record yourself |
| ⏱️ **Why now** | The watcher saved 534's launch as `unknown` and will not relaunch it. Its launched session ran at level `Full Submit` (may push a branch and open a pull request) and its terminal is still connected, while the Project item now reads Status `Backlog` and Approved empty |
| 💸 **Cost of waiting** | 534 stays unworked and `status` shows nothing for it until about 2026-11-28T03:26Z, then only as `stale` with no level or stage. No deadline is stated in any source |
| 👥 **Affected** | Issue 534 ("Follow-ups from #339 Phase 1"); the live Orca terminal `term_87d1be5d-8274-47c9-9582-8dfb43d52023` (your current work); the watcher's entry for 534 |
| 🏷️ **Status** | OPEN. No owner answer. Also known as: C1 (Done when, Part C) |
| 🔗 **Depends on** | N/A |
| ⚠️ **Conflicts** | N/A |

**📌 Facts**
- 534's watcher entry is `unknown` with no operation id (F1, VERIFIED, volatile). The kept claim line is `--pipeline full --submit --stage spec` (F2, VERIFIED).
- Only `scout.md` exists in `.dev/issues/534`; 534 has 0 claim marker comments (F5, VERIFIED, volatile).
- Live Project Status is `Backlog` (F7, VERIFIED, volatile); who changed it at about 13:36 UTC, and why 534's claim stopped, are not verified.
- The terminal is connected (F9, VERIFIED, volatile). It shows unrelated work (issue 409): read by the drafting agents, not by the judge (UNVERIFIED).

**🔒 Premises and who said them**

| Premise | Label | Who, when, where (scope) |
|---|---|---|
| The watcher never relaunches an `unknown` launch by itself | Owner direction | Adopted with the watcher design of PR 707 by your rule R38, 2026-11-21 (memory `zero-setup-watcher-decisions.md`). The wording "FR-21" is seen only as quoted in #819 and #788: UNVERIFIED |
| A typed go from you is needed for every push and merge | Owner direction | R38, same memory file. Scope: push and merge. Issue writes: not shown in any owner source (Unverified) |
| `issue-watch reset` is owner only; it gives up the launch guarantee | Unverified | Contract text (FINAL-body.md, section F). No owner quote found |
| No agent types into, stops or closes the 534 terminal | Agent default | The coordinator's Forbidden list. You can lift it; option 2 needs it lifted |

**🧭 Options**

| # | Option | For | Against | Undo and feasibility | Defender |
|---|---|---|---|---|---|
| 1 | **Leave it for now** (do nothing) | Touches no live session; no second agent. The entry clears by itself if the claim ever posts its marker comment | 534 stays `unknown` and unworked; `status` is blind to it for 24 hours | Nothing to undo. Feasible now | N/A |
| 2 | **A person stops or redirects that session by hand, then closes or re-scopes 534** | Ends a session that could push | Acts on the terminal you are working in; closing or re-scoping is a GitHub write that needs your typed go | Undo: N/A. Feasible by a person only | N/A |
| 3 | **You run `issue-watch reset 534 --forfeit-guarantee` in your own terminal** | Lets the watcher launch 534 again | May start a **second** Full Submit agent while the first may live; needs Status set to an allowed value and Approved set again; the 703 hook warning may recur; gives up the launch guarantee | Undo: N/A. Feasible by you only | N/A |

**✅ Agent's pick (not yours).** Option 1 now. Beats 2: it touches your live terminal and needs a GitHub write. Beats 3: it risks a second Full Submit agent. Confidence: N/A (no source gives one). Basis: N/A. Uncertainty: why the claim stopped, who moved Status and Approved at about 13:36 UTC, and what the terminal shows now are not verified.

**🔎 Checked.** Claims: N/A total, N/A checked (claim check not run). Unknowns: the three listed above, plus whether the 534 launch hit the stale pre-push warning (no `launch-result.json` exists for 534). Searched: `dispatch.json`, `launch-prompts.json`, `audit.jsonl`, 534's comments, the Orca terminal list; not searched: `/home/coder/.aidev/logs/issue-watch.log`. Checked by the judge personally: the 0 marker comments, the terminal connection, the `status` counts.

**🔀 Would flip**

| If this changes | Then this wins | Why | Visible when | Who can settle it |
|---|---|---|---|---|
| The old session is confirmed dead | Option 3 becomes acceptable | The agent's rule: option 3 "only after the old session is confirmed dead" | Someone reads the terminal and confirms | You |
| You want 534 re-run later | Option 2 | The agent's rule: option 2 "if you want it re-run later" | You say so in chat | You |

**🌐 Effects.** #819 (retry of an unknown launch) and #788 (the same for worker starts) are untouched: option 1 pre-empts neither. Option 3 forfeits the launch guarantee for 534 only. No permission is granted by choosing.

**📣 Answer**
- **Question:** What should happen to issue 534 now?
- **Answer 1:** this changes nothing; the entry stays `unknown` and may clear by itself.
- **Answer 2:** this has a person stop or redirect that session by hand and close or re-scope 534; each GitHub write still needs your typed go for that exact action.
- **Answer 3:** this has you run `reset` in your own terminal; an agent never runs it.
- **If you wait:** nothing changes. **If unanswered:** option 1 in effect (agent default). **Authorizes:** nothing beyond what each answer says; no agent may touch the live session or GitHub.
- **Sentence for you:** "For issue 534 I choose: 1 leave it / 2 stop or redirect by hand and close or re-scope / 3 I will run reset myself."

**Terms:** `unknown` = the watcher could not confirm the session started. Operation id = the receipt Orca gives when a session starts; 534 has none. Claim marker comment = the comment `<!-- sc:issue:claim -->` the claim posts when it finishes. Level `Full Submit` and watcher: see the body Glossary.

</details>

<details>
<summary><b>D2</b> · Fix the rulebook only (Part A), or also change `status` (Part B)? · OPEN · agent's pick: A now, B later as its own pull request</summary>

| | |
|---|---|
| ❓ **Choose** | How much to build: only the rulebook fix (Part A), the rulebook fix and the `status` change (Part B), or nothing |
| ⏱️ **Why now** | "Done when" Step 0: no file may change before you answer, and an agent that edits first has overstepped |
| 💸 **Cost of waiting** | The coordinator's rulebook still names no reliable source for a claim's level and stage (RC1, RC2), so a stopped claim like 534's can be misread again. No deadline is stated |
| 👥 **Affected** | `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py` (Part A); `status_report` in `src/superclaude/cli/issue_watch/cycle.py` and three pinned tests in `tests/issue_watch/test_cli.py` (Part B); Coder, IronOrca and orchestrator-sandbox carry the same contract text |
| 🏷️ **Status** | OPEN. No owner answer. Also known as: C2 (Part C); Step 0 codes A, A+B, drop |
| 🔗 **Depends on** | N/A. D3 depends on this card |
| ⚠️ **Conflicts** | N/A |

**📌 Facts**
- `status` prints `retry: []` and `stale: []` for 534, so it hides a stuck launch like 534's (F6, VERIFIED, volatile; root cause RC3, VERIFIED).
- Part A is one bullet plus tests; proposed limit about 60 changed lines; rollback is reverting the single commit, and no state or GitHub data is touched.
- Part B changes Python and must update pinned tests on purpose: `test_status_json_has_exactly_the_design_fields`, `test_status_retry_lists_only_unknown_entries_with_an_id_and_a_cwd__ac9_fr015`, `test_status_retry_has_no_command_when_no_valid_prompt_is_kept__r23` (line numbers not re-read).

**🔒 Premises and who said them**

| Premise | Label | Who, when, where (scope) |
|---|---|---|
| The watcher's store keeps a closed set of fields (rule R23): do not add fields | Owner direction | Part of the PR 707 design adopted by R38, 2026-11-21. The id R23 is seen only in a `cycle.py` comment: UNVERIFIED as your wording |
| No front-matter block in `next-steps.md` (rejected idea) | Agent triage | The three drafting agents and the judge rejected it. You have not ruled. The Pick-up note lists it under "Already made"; that label is too strong |
| Part B must not duplicate #816 or #819 | Agent default | Part B acceptance item 4 in "Done when"; you can lift it |

**🧭 Options**

| # | Option | For | Against | Undo and feasibility | Defender |
|---|---|---|---|---|---|
| 1 | **A now, B later as its own pull request** | A is small and reversible (one file plus tests). B changes Python and pinned tests, so it gets its own review | Until B ships, `status` still shows nothing for a stuck launch. A leans on a best-effort side file (`launch-prompts.json`); when it is missing the coordinator asks you | A: revert one commit, nothing else to undo. B: N/A. Feasible | N/A |
| 2 | **A and B together** | One go covers both; fixes the blind spot at once | Mixes a one-file rulebook edit with a code change; B must update three pinned tests on purpose and overlaps #816, #819 and #821 | Undo: N/A. Feasible | N/A |
| 3 | **Neither (drop)** (do nothing) | Nothing is built | The bug stays: no named source for level and stage, and `status` stays blind | Nothing to undo. Feasible | N/A |

**✅ Agent's pick (not yours).** Option 1. Beats 2: it keeps the small reversible fix out of the riskier code change. Beats 3: it leaves the bug in place. Confidence: N/A (no source gives one). Basis: N/A. Uncertainty: whether a change to `status` is safe near `launch.retry_argv` is UNVERIFIED (nobody read it).

**🔎 Checked.** Claims: N/A total, N/A checked. Unknowns: the one above; the test line numbers were not re-read. Searched: the watcher code, the contract, the tests named in FINAL-body.md. Checked personally: N/A.

**🔀 Would flip**

| If this changes | Then this wins | Why | Visible when | Who can settle it |
|---|---|---|---|---|
| N/A | N/A | N/A (no source states one; sensitivity not run) | N/A | N/A |

**🌐 Effects.** #772 and #774 edit the same contract file: a merge conflict is possible, and whoever lands second rebases. Part B overlaps #816 (alert), #819 (retry) and #821 (store size bound). Choosing authorizes no pull request; that needs your typed go.

**📣 Answer**
- **Question:** How much should be built for this issue?
- **Answer 1:** this lets an agent start Part A only; its first deliverable is the exact new bullet text, not a diff. B is not started.
- **Answer 2:** this lets an agent start Parts A and B; B's pull request is separate unless D3 says otherwise.
- **Answer 3:** this builds nothing and closes the need for D3.
- **If you wait:** nothing is built. **If unanswered:** nothing changes (agent default). **Authorizes:** an agent to draft; no push, no merge, no GitHub write.
- **Sentence for you:** "For this issue I choose: 1 Part A now and Part B later / 2 Parts A and B / 3 neither."

**Terms:** Part A = the one-bullet edit to the worker contract (the coordinator's rulebook). Part B = the `status` change that lists every `unknown` entry. RC1, RC2, RC3 = the three root causes in "What was tried", section 4. R23 = the rule that the store stays a closed schema. `status` = the watcher's read-only status command.

</details>

<details>
<summary><b>D3</b> · Where does Part B live? · OPEN, only if D2 includes B · agent's pick: its own pull request, linked to #816 and #819</summary>

| | |
|---|---|
| ❓ **Choose** | Whether Part B is its own pull request, or is folded into issue 816 (alert after bad cycles) or issue 819 (retry of an unknown launch) |
| ⏱️ **Why now** | Part B cannot start until its home is known. Asked only if you answered D2 with 1 or 2 |
| 💸 **Cost of waiting** | N/A (Part B is not started either way) |
| 👥 **Affected** | Issues #816 and #819; Part B's pull request |
| 🏷️ **Status** | OPEN. No owner answer. Also known as: N/A |
| 🔗 **Depends on** | D2 |
| ⚠️ **Conflicts** | N/A |

**📌 Facts**
- #816 would make `status` exit non-zero after three bad cycles; 534's state ends every cycle with exit 0, so it would not flag 534.
- #819 is the designed way to handle `unknown`; it needs an operation id, which 534 lacks. It is OPEN and not built; its rule "never relaunches" must stay true.
- Part B overlaps both; its acceptance asks the pull request to say which of the three it belongs to, or you say in chat to keep them separate.

**🔒 Premises and who said them**

| Premise | Label | Who, when, where (scope) |
|---|---|---|
| Do not pre-empt #819 | Agent triage | The drafting agents' call (FINAL-body.md, section E). Not an owner answer |
| #819 is a poor home for a case like 534 | Inference | FINAL-body.md Pick-up note D3 marks it INFERRED |

**🧭 Options**

| # | Option | For | Against | Undo and feasibility | Defender |
|---|---|---|---|---|---|
| 1 | **Its own pull request, linked to #816 and #819** | Covers entries without an operation id, which neither issue covers as written; keeps the test changes reviewable | Three pieces touch `status`; the pull request must say which one it belongs to | Undo: N/A. Feasible | N/A |
| 2 | **Fold into #816 (alert)** | Same `status` command area | Its alert would not fire for 534 (exit 0 every cycle); different goal | Undo: N/A. Feasible | N/A |
| 3 | **Fold into #819 (retry)** | The designed home for `unknown` | Needs an operation id that 534 lacks; must not pre-empt it | Undo: N/A. Feasible | N/A |
| · | Do nothing | N/A here: it is D2 answer 3 | N/A | N/A | N/A |

**✅ Agent's pick (not yours).** Option 1. Beats 2: 534 would still not be flagged. Beats 3: 534 has no operation id. Confidence: N/A (no source gives one). Basis: N/A. Uncertainty: whether Orca's retry can start a second session is UNVERIFIED.

**🔎 Checked.** Claims: N/A total, N/A checked. Unknowns: the one above. Searched: the issue states read 2026-11-27 (FINAL-body.md, section E). Checked personally: N/A.

**🔀 Would flip**

| If this changes | Then this wins | Why | Visible when | Who can settle it |
|---|---|---|---|---|
| #819 is widened to cover entries with no operation id (INFERENCE) | Option 3 becomes workable | Its stated blocker would be gone | #819's text or build changes | You, with #819's owner |

**🌐 Effects.** #816 and #819 stay as they are; the pull request links both. No permission is granted by choosing.

**📣 Answer**
- **Question:** Where should Part B be built?
- **Answer 1:** this puts Part B in its own pull request, linked to #816 and #819.
- **Answer 2:** this folds Part B into #816.
- **Answer 3:** this folds Part B into #819.
- **If you wait:** Part B does not start. **If unanswered:** option 1 (agent default). **Authorizes:** nothing beyond drafting.
- **Sentence for you:** "Part B lives in: 1 its own pull request / 2 issue 816 / 3 issue 819."

**Terms:** #816 = "Alert after three bad cycles" (OPEN). #819 = "One retry of an unknown launch outcome through Orca's operation id" (OPEN, not built). Operation id: see D1.

</details>

<details>
<summary><b>D4</b> · Which base branch does the pull request start from? · OPEN · agent's pick: <code>integration</code></summary>

| | |
|---|---|
| ❓ **Choose** | Which branch the pull request branches from and targets: `integration` or `master` |
| ⏱️ **Why now** | Part A's pull request (and Part B's) must name its base; "Done when" Part A item 7 refers to this decision |
| 💸 **Cost of waiting** | N/A (no pull request is opened before D2 and your typed go) |
| 👥 **Affected** | Every pull request from this issue; the rebase work before it |
| 🏷️ **Status** | OPEN. No owner answer. Also known as: N/A |
| 🔗 **Depends on** | N/A (applies to whatever D2 allows) |
| ⚠️ **Conflicts** | Two sources disagree: the repo `CLAUDE.md` (branch from `integration`) and your rule of 2026-11-17 (rebase onto `origin/master`). Drafts A and B also disagreed. Also, the CLAUDE.md loaded into this agent's session says in its pull-request section to rebase onto `origin/master` and shows `--base master` in its fallback command; FINAL-body.md does not mention this: re-read before relying |

**📌 Facts**
- `master` has 8 commits that `integration` lacks and none the other way, so either base has the needed code (F10, VERIFIED, volatile).
- Until you answer, the Pick-up note says to follow the repo `CLAUDE.md`.

**🔒 Premises and who said them**

| Premise | Label | Who, when, where (scope) |
|---|---|---|
| Branch from and open pull requests against `integration` | Unverified | Repo `CLAUDE.md`, Git Workflow section; the 703 notes say the same. No owner quote shown |
| Rebase onto `origin/master` before pushing for a pull request | Owner ruling | You, 2026-11-17 (memory `rebase-on-master-before-pr.md`). Scope: stage 3 work of issue 552 "and any later stage work". Whether this issue's pull request is covered: UNVERIFIED. It also speaks of rebasing, not of the target branch |

**🧭 Options**

| # | Option | For | Against | Undo and feasibility | Defender |
|---|---|---|---|---|---|
| 1 | **`integration`** | What the repo `CLAUDE.md` Git Workflow section says; the current default | Your 2026-11-17 rule points at `master` (scope unclear) | Undo: N/A. Feasible; either base has the code | N/A |
| 2 | **`master`** | Matches your 2026-11-17 rebase rule; a superset by 8 commits | Differs from the repo `CLAUDE.md` Git Workflow section | Undo: N/A. Feasible | N/A |
| · | Do nothing | Same as option 1 until you answer (default) | N/A | N/A | N/A |

**✅ Agent's pick (not yours).** Option 1, as the repo `CLAUDE.md` says. Beats 2: your 2026-11-17 rule is about rebasing stage work, and nothing shows it covers this pull request (INFERENCE). Confidence: N/A (no source gives one). Basis: N/A. Uncertainty: whether that rule covers this pull request.

**🔎 Checked.** Claims: N/A total, N/A checked. Unknowns: the scope question above. Searched: the repo `CLAUDE.md`, the memory file, `git rev-list --left-right --count origin/master...origin/integration` (judge saw `8 0`). Checked personally: the judge ran the count.

**🔀 Would flip**

| If this changes | Then this wins | Why | Visible when | Who can settle it |
|---|---|---|---|---|
| You confirm the 2026-11-17 rule covers every pull request (INFERENCE) | Option 2 | The owner's rule would then override the repo file | You say so in chat | You |

**🌐 Effects.** The base decides the pull request URL's branch and the rebase an agent does first. `/sc:pr-submit --monitor 3` is still the only way to open it, and still needs your typed go. No permission is granted by choosing.

**📣 Answer**
- **Question:** Which base branch should the pull request use?
- **Answer 1:** this uses `integration`.
- **Answer 2:** this uses `master`, rebased onto `origin/master` first.
- **If you wait:** no pull request is opened. **If unanswered:** `integration` (repo `CLAUDE.md`, agent default). **Authorizes:** the base branch only; no push or pull request.
- **Sentence for you:** "The pull request base is: 1 integration / 2 master."

**Terms:** `integration` and `master` = the repo's testing and production branches. Rebase = replay a branch's commits on top of a newer base.

</details>
<!-- PASTE END 3 -->

Not rendered as cards: P1 to P3 (index row only). Section 5 asks whether an out-of-scope owner item needs a card.

## 4. Agent-side mirror

**Rule: one copy.** The cards in the human block are the only place a decision's facts, options, labels and answer lines are written. The agent side keeps ids, order and the forbidden list, and points to the cards. Nothing is duplicated, so nothing can disagree.

**Which side wins on conflict.** For decision text (options, labels, answer lines, pick) the card wins, because it is the only copy. For facts, the agent record's Fact register wins after a fresh re-run of its command, and the card is then corrected and the owner told. The existing top-of-body rule ("the [AGENT] record wins") stays for everything else; its one exception is named in section 5.

**Exact replacements in the Pick-up note, "Decisions: made, open, forbidden" (least edit).**

1. Replace the paragraph starting `**Already made (do not reopen):**` with:

   > **Already made (do not reopen), with who said it.** Owner direction (R38, 2026-11-21, adopting PR 707): the watcher never relaunches an `unknown` launch by itself; the store stays a closed schema (R23); a person's typed go in chat precedes every push and merge. Contract rule, owner origin not shown (Unverified): a coordinator starts a worker only at level `none`. Fact, not a decision: the ship gate is open (F8). **Agent triage, not owner-decided (reopen if the owner asks):** the front-matter idea for `next-steps.md` is rejected; the "no new file format" guardrail.

   Why: the old text called an agent rejection "already made" and mixed a fact (the ship gate) with decisions. Spec section 3 allows "decided" only on an owner label.

2. Replace the whole `**Open (the owner decides; ask ONE at a time ...):**` paragraph and its four numbered items with:

   > **Open (the owner decides).** D1 to D4 are the cards in the human block, headed "Decisions for you". They are the only copy of the facts, options and answer lines: do not restate them here. Ask the owner ONE card at a time. Give the card's facts, options with for and against, your pick labelled as yours, and its "Answer" lines and "Sentence for you", in plain English with every term explained. Ask D3 only after D2 includes B. Never call a card decided until the owner has answered it in chat; then write the answer under that card as "Owner answer, date, exact words", and tell the owner what it authorizes.

3. Leave the **Forbidden** list unchanged. Add after it one line: `A Forbidden item that does not restate a repo CLAUDE.md or contract rule is an Agent default the owner can lift (the cards label it that way).`

**Part C replacement** (the paragraph under `### Part C: owner-only decisions`):

> C1 = D1 (what happens to issue 534); C2 = D2, and D3 if B is wanted (whether to approve part B and where it lives); C3 to C5 are rows P1 to P3 of the human index, parked and not asked in this issue: C3 clear the four stale `claimed` entries (the owner, or #821 when built; never an agent editing `dispatch.json`); C4 remove the stale L2 hook files; C5 whether the stale `first-run.txt` gate line needs its own issue. D4 is also owner-only. An agent may only recommend.

Part C as written omitted D3 and D4, so it listed five items while the human table listed four others: the lists did not match. The replacement fixes that with one pointer sentence.

**Step 0 in "Done when"** needs no edit: its three answers (A, A+B, drop) are D2's answers 1, 2 and 3, and the D2 card names them in "Also known as".

## 5. Outside-section changes and open questions for the Decide-skill session

### Outside-section changes (each one line, each justified)

1. FINAL-body.md line 5 (the HTML comment opening the human block): change "If it disagrees with the [AGENT] record below, the [AGENT] record wins" to add "except the decision cards, which have one copy only". Justified: without it the old rule would let an agent record override a card that has no agent-side copy.
2. FINAL-body.md "Read order" (line 83): add "the decision cards in the human block" to the REQUIRED list, and in "Tags" (line 85) change "the four open decisions in the Pick-up note" to "the four decision cards in the human block". Justified: the agent must read where the decisions now live.
3. **Size (measured with `wc -m`, 2026-11-27; this finding is what justifies an outside change).** FINAL-body.md is 47,747 characters. GitHub's limit for an issue body is 65,536 characters (a documented figure I did not re-check today). Section 1's block is 3,153 characters and section 3's block is 19,303. Taken out: the old table (741) and the old "Already made" to "Forbidden" paragraphs (2,517); put in: section 4's two replacement paragraphs (about 1,500). Result: about 68,400 characters, about 2,900 over. Least edit that closes it: move the collapsed "Full table" of overlapping issues (E, 3,751 characters) to a first comment on the issue and leave a one-line link in the body (a GitHub write, so it needs the owner's typed go). That leaves about 800 characters of margin, which is thin: one more decision card would not fit. Alternative inside this section: drop the options "Defender" column and the "Terms" lines (about 1,000 characters), which still leaves it over.

### Open questions for the Decide-skill session (spec = `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md`)

1. **Owner-origin routes versus R38.** Spec section 3 gives three routes for an owner label (typed text the caller marks, a listed comment id, a record row tied to owner-origin evidence). Your rule R38 is recorded only in a memory file and `requirements.md`, which is none of the three, so a strict reading makes it Unverified. I labelled it Owner direction from the memory file. Define how an owner statement kept in memory or a requirements file earns a label.
2. **No label for a verified fact or for a rule in a project file.** Section 3 has seven labels for premises; section 2 says every factual sentence cites evidence. The contract text, the repo `CLAUDE.md` and "the ship gate is open" fit neither. I used "Fact (register id, tag)" and labelled contract and CLAUDE.md rules Unverified (owner origin not shown). Say whether a project rule needs its own label.
3. **N/A is not a legal value in the spec.** Section 2 says every card field is required and the confidence is high, moderate or low with a basis; sources here give none for D1 to D4, and section 1's blind-reader pass requires non-empty answers. Say whether `N/A (reason)` passes, or whether such a card is BLOCKED. This layout assumes it passes.
4. **"Do nothing" and "ask the owner" when the owner is the one asked** (section 6). I show do nothing wherever it is a real option, and `N/A (you are the one asked)` for ask the owner. Confirm.
5. **Defender and sensitivity for hand-written cards** (sections 6 and 8): `N/A (Decide not run)` and `N/A (sensitivity not run)`. Confirm the renderer may mark a card NOT GATED rather than reject it, since this issue needs cards before the pipeline exists.
6. **Exemplar fields the spec card lacks.** "Sentence for the owner", "validated personally" and the re-evaluation after an owner what-if appear in the exemplar (decisions 1 and 4), but not as keys in section 2; section 12 item 1 mentions a revision history without a field. I added them as OPTIONAL rows. Prefer the spec: decide whether they become keys.
7. **GitHub body limit versus the pack** (section 2: no length ceiling, 350 to 700 words per open card). Twenty full cards cannot fit in an issue body of 65,536 characters. Define the body view (index plus cards of OPEN decisions only?) and a public link; section 2 also demands absolute local paths, which a GitHub reader cannot open.
8. **Legend once per section or once per card.** Section 2 wants each code explained in the card's own glossary. I put the status and label legend once in the section and a short Terms line per card. Say whether a section legend satisfies the renderer.
9. **Parked items.** Section 5 requires every input id to appear once with a class; MOVED needs a destination that accepted it. P1 to P3 (C3 to C5) have none, so they are OPEN, but asking them now would break the scope of this issue. Say whether an out-of-scope OPEN item gets a full card or an index row.
10. **Order of asking.** Section 2 says one card per chat message; D3 depends on D2. The spec has `edges.json` but no rule for the order in which dependent cards are asked. Add "ask the prerequisite first; skip a card whose precondition the answer removes".
11. **Volatile facts.** F1, F5, F7, F9 and F10 change within hours; section 7 invalidates by digest only. Cards need a "re-run before answering" mark or an age on each volatile fact.
12. **Discrepancy found while checking D4** (not a spec question): FINAL-body.md says the repo `CLAUDE.md` says `integration`; the CLAUDE.md loaded in this session says that in its Git Workflow section, but its pull-request section says to rebase onto `origin/master` and shows `--base master` in its fallback. Fix FINAL-body.md's D4 text after re-reading the file.

## 6. Self-check

### Field by field

| Decide field (spec section 2 key, or exemplar) | Where in this layout | REQUIRED or OPTIONAL | N/A rule |
|---|---|---|---|
| `id`, `title`, `question` | Card summary line; index row | REQUIRED | never N/A |
| `source_location`, `revision`, `digest` | Section header sentence in section 1 (shared by hand-written cards); the template's Source and gates row for Decide-made cards | REQUIRED | digest `N/A (no renderer yet)` |
| `aliases` | Status row, "Also known as" | REQUIRED | `N/A` |
| `choice` | Choose row | REQUIRED | never N/A |
| `why_now` | Why now row | REQUIRED | never N/A on OPEN |
| `affected` | Affected row | REQUIRED | `N/A` plus reason |
| `cost_of_waiting` | Cost of waiting row | REQUIRED | `N/A` plus reason |
| `class` | Index Status column; card Status row; summary line | REQUIRED | never N/A |
| `authority_labels`, `premise_ids` | Premises table (Label column) | REQUIRED | `N/A (no premise)` |
| `conflicts` | Conflicts row | REQUIRED | `N/A` |
| `glossary` | Terms line | REQUIRED | `N/A (no new term)` |
| `dependencies` | Depends on row | REQUIRED | `N/A` |
| `constraints`, `defaults` | Premises table (default = label Agent default) | REQUIRED | `N/A` |
| `options[]`: `id`, `name`, `description` | Options table: `#`, `Option` | REQUIRED | never N/A |
| `options[]`: `benefit`, `cost` | Options table: `For`, `Against` | REQUIRED | `N/A` |
| `options[]`: `reversibility`, `feasibility` | Options table: `Undo and feasibility` | REQUIRED | `N/A` |
| `options[]`: `evidence_refs` | Facts list ids, and the Options cell text | REQUIRED | `N/A` |
| `options[]`: `defender` | Options table: `Defender` | REQUIRED | `N/A (Decide not run)` |
| do nothing and ask the owner positions (spec section 6) | Options table rows; "ask the owner" is stated once in the section header | REQUIRED | `N/A (you are the one asked)` |
| `pick`: `option_id`, `beats_each_rival` | Agent's pick paragraph; index "Agent's pick" | REQUIRED | never N/A |
| `pick`: `confidence_level`, `confidence_basis` | Agent's pick paragraph | REQUIRED | `N/A (no source gives one)` |
| `pick`: `uncertainty` | Agent's pick paragraph | REQUIRED | `N/A` |
| `claims_total`, `claims_checked` | Checked paragraph | REQUIRED | `N/A (claim check not run)` |
| `unknowns`, `searched_sources` | Checked paragraph | REQUIRED | `N/A` |
| validated by, what the author checked personally (exemplar) | Checked paragraph, last sentence | OPTIONAL | `N/A` |
| `effects[]` | Effects paragraph | REQUIRED | "none" with a reason |
| `flips[]` | Would flip table | REQUIRED | `N/A` row with reason |
| `answer_question`, `answer_lines[]` | Answer block | REQUIRED | never N/A on OPEN |
| `wait_consequence`, `default_if_unanswered`, `authorizes` | Answer block, "If you wait" line | REQUIRED | `N/A` plus reason |
| sentence for the owner (exemplar) | Answer block, last line | OPTIONAL | `N/A` |
| re-evaluation / earlier versions (exemplar) | `🕘 Earlier versions` row, added only when present | OPTIONAL | omit |
| authority label per premise, with speaker, quote, location, date, scope (spec section 3) | Premises table: Label and "Who, when, where (scope)"; the verbatim quote is N/A here and belongs in the durable pack | REQUIRED | quote `N/A (in the pack file)` |
| class meanings and label meanings | Legend, once per section | REQUIRED | never N/A |
| delivery state, pack index (spec section 2) | Index table; "pack state: NOT GATED" line | REQUIRED | `N/A` |
| one decision at a time, no "accept all" (spec section 2) | Intro line and Answer block; no bundled question exists | REQUIRED | never N/A |
| durable file versus chat view (spec section 2) | This section is the rendered view; the durable pack is `N/A (no Decide run)` | REQUIRED | `N/A` |

### Five weaknesses of this layout

1. **Size.** Four cards are about 4,800 characters each; with the frame (3,153) the section is 22,456 characters in a body that already holds 47,747 of a 65,536 limit (section 5, outside change 3: still about 2,900 over without moving the overlap table). Twenty cards will not fit in a body at all (open question 7). Collapsing does not reduce stored size.
2. **Wide tables.** The Options table has six columns; on a phone GitHub scrolls it sideways, and a long "Against" cell makes that worse. The index has five columns and fits better.
3. **Many `N/A` cells.** Hand-written cards leave defender, flips, confidence and claim counts empty, so they look thinner than the exemplar. That is honest, but a hurried reader may read `N/A` as "nothing to worry about".
4. **Collapsed cards hide content.** A decision the reader must act on sits behind a click, and GitHub search and notification previews do not show collapsed text. The index mitigates it by carrying status and pick.
5. **Premises are summarized, not quoted.** The Premises table has no verbatim quote or date column, so the owner cannot check a label against the original words without leaving the issue; the spec's full premise record is deferred to a pack file that does not exist yet.
