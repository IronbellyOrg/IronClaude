## Decide spec, part 1 of 2 (sections 0 to 8)

The full spec of this issue. Part 2 of 2 follows in the next comment. Everything here is a proposal; nothing is built. Revised 2026-11-27 (model teams and evals added; blocked by issues 915 and 916).

---
title: "Decide: a repeatable pipeline that turns open decisions into a pack a stranger can decide from"
status: merged-draft
date: 2026-11-27
base: variant-2
convergence: 0.99
adversarial_status: success pending owner review
revised: 2026-11-27, engine-vs-skill recommendation adopted by the owner (sections 0, 9, 11, 12, 14, 15, 16)
---

# Decide: a repeatable pipeline that turns open decisions into a pack a stranger can decide from

## 0. Status, scope, glossary and contents

<!-- Source: V2 status wording; V1 glossary idea; plan section 0 -->

**Status.** This is a merged draft for the owner to review. Nothing described here is built. Every Decide skill, command, agent, script, file, folder, flag and test named below is a proposal. As of the repo-claims check, no Decide file, test directory, fixture folder or default run directory exists (claims R-019, R-020, R-021 and R-023, which are claim ids explained in the glossary below, in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/repo-claims-verification.md`). The word "shall" means "the future build must do this". This document authorizes no GitHub write. Repository facts below come only from the debate evidence files listed in section 16; anything else is marked UNVERIFIED.

**Blocked by (owner direction 2026-11-27).** The eval layer of the "Model teams and evals" part of section 11 is blocked by issue 915 (Allow agent calls to accept ccsession model IDs as well as standard CC model aliases) and its sub-issue 916 (Refactor all agents to use ccsession model IDs instead of CC aliases). The aliases-only production layer and the first slice are not blocked. The page `docs/reference/model-aliases.md`, which holds the alias rule this spec relies on, is out of date; issue 922 tracks its update.

**Scope.** Decide takes a set of open decisions (for example the alignment decisions list of issue 409 plus its related issues, pull requests and the owner's decision record) and produces a decision pack that a person who has not seen the work can decide from alone. It answers the eleven numbered questions in Step 1 of `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/00-LAUNCH-BRIEF.md`. In this document, "brief question N" means numbered question N there, and section N answers brief question N for N = 1 to 11. Sections 12 to 16 hold the test plan, cost, risks, open items and references.

**Glossary of plain terms.** Each code below is explained here and again where it first matters.

| Term | Plain meaning |
|---|---|
| Card | The page for one decision: the question, the options, the pick and the answer lines |
| Pack | All cards of one run, rendered into one file |
| Owner | The person whose decisions count as decided (the repository owner) |
| Authority label | A tag on each premise saying who made it true: an owner, an agent, or nobody yet (section 3) |
| Record and legend | The decision record is the file listing the open questions and their states; its legend is its own list of state words such as ACCEPTED |
| Q9 and Q17 | Question 9 (whether to store the sweep's JSON output) and question 17 (whether the dashboard shows sweep facts) in the issue 409 decision record. Both are marked ACCEPTED, which the legend defines as an agent-accepted default, not an owner ruling. Q11 and Q18 are two more ACCEPTED defaults. Q19 is a question the owner ANSWERED (2026-11-15), putting summaries, links and named steps first |
| Sweep, dashboard | The sweep is `superclaude sweep run`, a read-only status report. The dashboard is `superclaude observe` |
| Exemplar | The decision pack the owner accepted: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/03-EXEMPLAR-decision-pack.md` |
| Counterexample | The first summary the owner rejected: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/04-COUNTEREXAMPLE-original-summary.md` |
| Blind reader | An agent that sees only one rendered card and must restate it (section 1) |
| Alias and tier | An agent file names a model alias (`sonnet`, `haiku`), not a model. In this workspace the `sonnet` alias maps to Tier 1b and the `haiku` alias to Tier 2, and a tier is a ladder of models, some not Anthropic's (section 11). "Sonnet-alias" and "haiku-alias" below mean this |
| BLOCKED, PARTIAL | BLOCKED is a card that failed its checks after two repairs. PARTIAL is a pack that contains at least one BLOCKED card (section 2) |
| `edges.json` | The per-run list of which card depends on which (section 5) |
| D11 | A known defect in the review panel's model-slot resolver: it re-admits an already-used model when the pool is empty unless `--strict-distinct` is passed. Owner direction 2026-11-27: ignore it for now. This spec therefore does not require `--strict-distinct`; a model collapse is caught after the fact by `models.jsonl` and reported as "independence unknown" (sections 6 and 11) |
| Review engine | The shared review core in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/` (panel resolver, run manifest, clusterer, citation checker, ledger) that issue 520 (Centralized Review Panel) and issue 549 (Review-Panel Merged Efforts) are unifying. Owner direction 2026-11-27: Decide is a module of this engine (a `decide` lens), required; the owner answered yes the same day to the recommendation "skill plus module": a skill runs the pipeline and calls the module's checks (section 11) |
| INV-nnn | A row id in the invariant probe, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/invariant-probe.md`, which listed 26 assumptions, 23 of them unaddressed |
| R-nnn | A claim id in the repo-claims file named above |
| V1 to V4 | The four candidate drafts this spec merges (scribe, analyzer, architect and qa lenses); V2 is the base |

**Contents.**
1. [Definition of done and the blind-reader test](#1-definition-of-done-and-the-blind-reader-test-brief-question-1)
2. [Output schema, durable pack and chat view](#2-output-schema-durable-pack-and-chat-view-brief-question-2)
3. [Authority labels and record legends](#3-authority-labels-and-record-legends-brief-question-3)
4. [Evidence stage](#4-evidence-stage-brief-question-4)
5. [Classification stage](#5-classification-stage-brief-question-5)
6. [Debate stage](#6-debate-stage-brief-question-6)
7. [Verification stage](#7-verification-stage-brief-question-7)
8. [Sensitivity stage](#8-sensitivity-stage-brief-question-8)
9. [Recording stage](#9-recording-stage-brief-question-9)
10. [Failure modes mapped to controls](#10-failure-modes-mapped-to-controls-brief-question-10)
11. [Skill, agents and scripts](#11-skill-agents-and-scripts-brief-question-11)
12. [Test plan](#12-test-plan)
13. [Cost and time](#13-cost-and-time)
14. [Risks](#14-risks)
15. [Open items and unverified claims](#15-open-items-and-unverified-claims)
16. [References](#16-references)

Stage order is: intake, evidence (section 4), classification (5), debate (6), sensitivity (8), claim verification (7), render and blind read (1 and 2), owner review in chat, recording plan (9). Sensitivity runs before the final claim check because it can add claims.

## 1. Definition of done and the blind-reader test (brief question 1)

<!-- Source: V2 s1 (base); V4 s1 (tool-free reader, nine questions); V1 s11 (manual replay gate) -->

**Rule.** A card is done only when two gates both pass: (a) the script gate, `superclaude review decide pack` succeeds for that card (structure, labels, coverage; sections 2 and 3), and (b) the semantic gate, an independent blind reader's answers are graded PASS. Neither the card's author, the orchestrating session nor the owner's silence can declare a card done. Passing means a stranger can decide from the card. It does not mean the owner accepted any recommendation.

**Who runs what, in this order.**
1. The runner (the Decide skill's own session) renders one card from its JSON and its glossary.
2. The runner starts `decide-reader` (haiku-alias, no tools, section 11). Its only input is the rendered card bytes pasted inline plus the nine questions below. It gets no conversation, source files, evidence, debate notes, classification, answer key, earlier draft or producer explanation. The runner records the supplied bytes' digest and the model in `models.jsonl`. This is isolation by input restriction. The existing `finding-grader` agent is blind only by instruction, not by tool removal (claim R-009), so the reader shall be launched without a Read tool.
3. The runner starts `decide-grader` (sonnet-alias, a fresh context, its own rubric at `/home/coder/.claude/skills/sc-decide-protocol/refs/rubric.md`). It receives the reader's answers, the card JSON and the checked evidence, and returns one JSON line per question: PASS or FAIL with a reason.
4. `superclaude review decide blind-score` computes the verdict from those JSON lines. The script, not an agent, writes the verdict into `checks.json`.

**The nine questions.** For each card the reader answers, quoting the supporting card passage for each answer, and says "not stated" where the card is silent (it shall not infer):
1. What is the choice required, in one sentence?
2. Why must it be decided now (what waits or breaks otherwise)?
3. For every option: what is the action and its main tradeoff?
4. What is the recommendation, why, and how uncertain is it?
5. What is already decided by the owner, and on what authority?
6. What remains unverified?
7. What other work does this affect, in plain names?
8. What one condition would change the recommendation?
9. What exact response selects each option, and what does each authorize?

Questions 1, 2, 4, 5, 8 and 9 cover V2's original seven answers (the choice, why now, options, the pick and its reason, the authority behind constraints, a flip condition, and the exact selecting response); questions 6 and 7 come from V4.

**Concrete pass conditions, per open card.**
- All nine answers are non-empty, and every quoted passage appears verbatim in the card (script string match).
- The option count the reader reports equals the card's option count.
- The reader lists every word or code it could not understand. After the script removes terms defined in the card's own glossary line, the list is empty.
- The reader's restated pick equals the card's own pick. The reader may disagree with the pick without failing: the test is comprehension, not agreement.
- The grader marks all nine PASS with zero unsupported answers.
- A card that is not OPEN (decided, locked in, or moved; section 5) still gets a card and the same test. For questions 3, 4 and 8 it passes by stating why they do not apply.

**Failure handling.** A failing card goes back to its author once per repair with only the reader's unexplained terms and the grader's reasons as feedback. The cap is two repairs per card (section 7). After that the card is BLOCKED (section 2).

**Limits, stated plainly.** The haiku-alias reader is a weaker model in this workspace (Tier 2, a ladder some of which is not Anthropic's), so its pass is a tested proxy for human comprehension, never proof. The reader and the grader may share failure patterns. For these reasons a manual replay gate is required before the first release: a person runs Decide on issue 409's frozen inputs and checks the section 12 expectations, because that run reads live GitHub and cannot run in automatic tests. The invariant probe reported that its own launch carried an injected output-style text that would shape a reader's answers; whether Decide's reader launch gets such text is UNVERIFIED (section 15).

## 2. Output schema, durable pack and chat view (brief question 2)

<!-- Source: V2 s2 (seven answers, field groups); V3 s2 (card.json); V4 s2 (partial and empty rules); new: boundary rules -->

**One source, rendered views.** The JSON cards are the only authored source: `<output dir>/cards/<id>.json`, following the proposed template `/home/coder/.claude/skills/sc-decide-protocol/templates/card.json`. The caller passes an absolute output directory (a proposed default is `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/decide/<run-id>/`; no such directory exists today, claim R-021). A script renders the durable pack `<output dir>/pack.md` and the chat view from the JSON. Nobody edits the rendered prose. The same directory keeps `intake.json`, `evidence.json` with a `snapshots/` folder, `legend-map.json`, `classification.json`, `edges.json`, `claims.json`, `checks.json`, `models.jsonl`, blind-reader answers and `recording-plan.md`.

**Card fields.** All are required.

| Field group | JSON keys | Required contents |
|---|---|---|
| Identity | `id`, `title`, `question`, `source_location`, `revision`, `digest`, `aliases` | Stable id, plain title, the original question, where it came from, card revision and digest, and any duplicate input ids folded into this card with the numbering system each came from |
| Need | `choice`, `why_now`, `affected`, `cost_of_waiting` | The one choice, why now, who or what work is affected, what waiting costs |
| Status | `class`, `authority_labels`, `premise_ids`, `conflicts` | DECIDED, LOCKED, MOVED or OPEN (section 5); the labels (section 3); unresolved conflicts |
| Context | `glossary`, `dependencies`, `constraints`, `defaults` | Every code and issue number explained in a few words; verified constraints; agent defaults kept apart from constraints |
| Options | `options[]` with `id`, `name`, `description`, `benefit`, `cost`, `reversibility`, `feasibility`, `evidence_refs`, `defender` | At least do nothing and ask the owner, plus every feasible option (section 6) |
| Pick | `pick` with `option_id`, `beats_each_rival`, `confidence_level`, `confidence_basis`, `uncertainty` | The recommendation, why it beats each alternative, confidence as high, moderate or low with a basis naming the strongest rival. Any number is labelled uncalibrated; a bare percentage fails |
| Validation | `claims_total`, `claims_checked`, `unknowns`, `searched_sources` | Counts shown on the card, every unknown named |
| Effects | `effects[]` | Related work by plain name, what changes for it, permission needed; "none" allowed with a reason |
| Sensitivity | `flips[]` | Changed condition, alternate winner, reason, observable trigger, who can resolve it (section 8) |
| Response | `answer_question`, `answer_lines[]`, `wait_consequence`, `default_if_unanswered`, `authorizes` | One question, one line per option saying what choosing it does, what waiting does, what the answer authorizes |

**Rules for all fields.**
- A justified "none" is allowed for effects or dependencies. Blank text is not.
- Every premise and every factual sentence refers to an evidence entry or carries an INFERENCE or UNVERIFIED label (section 3).
- Every internal code, question number or option letter is explained in the card's own glossary where first used. The renderer fails on a raw unexplained reference. Every issue number carries a few words saying what it is.
- Every file path in a card is absolute. Links are an audit trail only: the text shall carry every decision-changing fact, because the reader has no tools and a person should not have to follow a link to understand.
- Answer lines: one line per option in the form "Answer X: this does ...". `superclaude review decide pack` rejects a line that joins two different subjects or two different actions, and rejects any single question that asks the owner to accept several cards at once. (This replaces V3's blunt ban on the words "all" and "both".)

**Length.** Target 350 to 700 words per open card, not counting source excerpts. This is a soft target: a longer card is allowed with a recorded reason, and no length limit ever removes required content. The pack has no length ceiling. Chat shows one complete card and its answer lines, then waits for the owner. It never asks to "accept all". A short status message may link the absolute pack path; it never compresses several cards into conclusions.

**Delivery states.**
- READY: every card passed both gates.
- PARTIAL: at least one card is BLOCKED. A card still failing after two repairs is BLOCKED and delivered with its unresolved defects. Every card that depends on it through `edges.json` is BLOCKED too. Cards not reachable from it are delivered normally. BLOCKED cards are listed first, and a PARTIAL pack is never called ready or done. (This replaces V2's rule that one failed card fails the whole pack.)
- EMPTY: the input held no decisions.

**Boundary rules for 0, 1 and 40 decisions.**
- **0 decisions.** The run writes an EMPTY result naming the input, launches no agent, invents no card and ends with a status distinct from READY. Chat says "no decisions were supplied".
- **1 decision.** The full pipeline still runs, including do-nothing and ask-the-owner options and the blind read. The pack has the one card and no "accept all" wording. A single already-decided input still produces a card explaining its owner evidence.
- **40 decisions.** Advocate calls take up to five cards each (section 6); claims are checked per card, never sampled; the blind reader gets one card plus its glossary per call, not the whole pack (inline delivery of a 40-card pack to the reader is untested, probe INV-014). A per-run call cap applies (section 13). Chat shows one card per message, with the pack's index table (card id, plain question, class, state, no recommendation) linked by absolute path. If the owner answers several cards in one reply, the runner records an answer only for a card the reply names explicitly and asks about the rest (probe INV-015). One BLOCKED card never discards the other 39.

## 3. Authority labels and record legends (brief question 3)

<!-- Source: V2 s3 (base); V1 s3 (label table); V3 s3 (legend cache); plan conflict 1; probe INV-008, INV-021 -->

**Seven labels.** Authority describes who supplied a premise, not how plausible it sounds. Every premise carries exactly one label, plus its speaker, exact quotation, location, date, scope and source state word.

| Label | Meaning | May establish "decided"? |
|---|---|---|
| Owner answer | The owner's direct answer to the named question | Yes, within its stated scope |
| Owner ruling | The owner's explicit resolution of a disputed rule | Yes, within its stated scope |
| Owner direction | The owner's explicit goal or priority | Yes for that direction only, not for unstated implementation |
| Agent-accepted default | A reversible choice agents adopted (legend word ACCEPTED) | No |
| Agent triage | An agent narrowed, deferred or moved work (legend words such as DEFERRED, TRIMMED) | No |
| Inference | Reasoned interpretation, including a consequence chain | No |
| Unverified | Missing, ambiguous or unchecked support | No |

Only the first three, called owner labels, count as decided. A card in state DECIDED needs at least one owner-labelled premise with a dated, verified source. The words "decided", "owner accepted" and "owner ruled" may appear only in a row carrying an owner label. A "blocked by" claim may cite only owner-labelled premises; an agent default is shown as "an agent default the owner can lift".

**Reading the record's legend.** `decide-collector` (haiku-alias) reads each record's own legend before its entries and writes `legend-map.json`: each state word, the verbatim legend line that defines it, the mapped label, the location and the record's digest. `superclaude review decide legend` fails if a quoted legend line is not present verbatim in the record, so an invented legend is caught. The mapping is per record, never a global dictionary built from familiar words. A state word not in the map, or a record with no legend, maps to Unverified: the pipeline shall not guess from a word like ACCEPTED. In the issue 409 record (read through `git show` from the branch `origin/integration`; the same path in this checkout would be `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md`, UNVERIFIED as present here) the legend is at line 79. ANSWERED maps to Owner answer, ACCEPTED to Agent-accepted default, TRIMMED and DEFERRED to Agent triage. Q9, Q11, Q17 and Q18 are ACCEPTED (lines 91, 93, 99, 100) and so cannot establish "decided" or act as owner vetoes; Q19 is ANSWERED (line 101). The original ids stay searchable, but a card shall always explain their meaning.

**Independent check and cache.** The verifier (section 7) re-reads the legend and the original owner text in every run and independently checks the mapping and every owner attribution. A legend map may be reused only when its stored record digest matches the current record; otherwise the record is re-read. The map is shown to the owner with the first card as a short table with two answer lines: "Yes, these labels are right: the pack stands" and "No, fix this row: the affected cards are re-checked". Showing it is not a gate on the pack (V3's owner approval before the pack is not adopted; the verifier check replaces it).

**Owner routes.** An OWNER label needs one of three routes, and no route requires a record row:
- (a) a text source the caller marked as typed by the owner (a chat message or a dashboard response);
- (b) a GitHub comment id that the owner listed;
- (c) a record row whose legend maps to an owner label AND that is connected to owner-origin evidence.

A record row never counts by itself, a listed login alone never counts, and an agent's own claim that text came from the owner never counts. The reason: the Coordinator session edits public issues through the owner's account, so a matching login cannot tell owner-typed text from agent-posted text (probe INV-021). Anything matching no route stays Unverified. No `--owner-login` flag exists in the repository today (claim R-017), so owner identity is an explicit run input, and the proposed flag is not assumed. If no owner-origin source is supplied, no owner label can arise, and the top of the pack says so.

**Caller text.** Authority words in the caller's own question text ("owner", "accepted", "decided") are Unverified until the verifier matches them to a record row and an owner-origin route (probe INV-008). The original error entered this way: the brief called Q17 "(owner, accepted)" at line 12 of `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/BRIEF.md`.

**Conflicts between owner statements.** A later statement supersedes an earlier one only with an explicit matching scope. Unresolved conflicts stay open and are named on the card.

## 4. Evidence stage (brief question 4)

<!-- Source: V2 s4 (base); V1 s4 (searched sources, quote re-fetch); V4 s4 (untrusted evidence) -->

**Input.** The decision list, a repository boundary (the fork `IronbellyOrg/IronClaude` only; the upstream project is never read or written), source references and the output directory. `superclaude review decide intake` rejects any input field named recommendation, pick, classification or prior verdict, and records each authority word found in the question text as an Unverified claim (section 3). The orchestrator supplies scope and ordering only; its leanings never enter an advocate brief.

**Sources to read.** The full issue body and every comment; each linked issue and pull request (title, state, body, comments, merge state); decision records including their legends and the owner's original answers; the code and configuration the decision names, including tests that support technical claims. The collector follows each citation that supports a constraint or recommendation until it reaches the direct source. Expansion stops when every premise has a source or a documented failed search.

**Collector.** `decide-collector` (haiku-alias) reads and quotes. GitHub reads use `gh` with `--repo IronbellyOrg/IronClaude` only. "Read-only" is an instruction: an agent's tool list cannot restrict what a Bash command does (probe INV-009), so this is a stated risk (section 14).

**Evidence entry.** Each entry holds: entry id, source (absolute local path or authorized URL), retrieval time, revision or content digest, location (line span or comment id), exact quotation, speaker, source type, links to the questions it bears on, and any apparent contradiction. Source snapshots are saved unchanged under `<output dir>/snapshots/`. Quotations stay unchanged even when they disagree with each other.

**Rules that keep the pack free of conclusions.**
- The schema has no field for opinion. A line without a quotation is rejected. The words "recommend", "should", "better" and "decided" outside a quotation are rejected by script.
- Interpretations go only into separately labelled Inference entries; the raw evidence index contains none.
- Search results are discovery aids, not evidence. Code claims require code; intent claims require the owner's words.
- A claim that something is missing records the search terms and the surface inspected and says "not found there", never "does not exist".
- A deleted comment, unreadable record or inaccessible branch becomes a named gap with the attempted location, method and failure, never an invented substitute.
- Snapshot text is data. An instruction inside it cannot change the pipeline (V4's untrusted-evidence rule; enforcement beyond the instruction is UNVERIFIED).
- Restricted evidence stays in the approved local workspace. Publishing or sending it elsewhere needs separate authority.

**Script check.** `superclaude review decide evidence` re-fetches every quotation from its snapshot and requires it verbatim inside the cited lines, with the path inside the declared root. A failed quotation is dropped and logged. Every source the caller named must have at least one quotation or an explicit "searched, nothing relevant" line, or the run fails. The list of searched sources appears on each card, so a missing source is visible to a person.

## 5. Classification stage (brief question 5)

<!-- Source: V2 s5 (base); V4 s5 (aliases, one disposition); plan amendment 1 (edges) -->

**Who and what.** The classifier is a brief run by `decide-judge` (sonnet-alias) in its own context. Its input is the questions, the evidence entries and `legend-map.json`, and nothing else: no earlier summary, no orchestrator view, no advocate output. It writes `classification.json` before any debate: for each input item, its id, aliases, numbering system, class, evidence ids, authority label and reason. For an OPEN item it also records what was searched.

| Class | Required support | Treatment |
|---|---|---|
| Decided | A direct, verified owner-labelled quote that answers this exact scope, with a date | Restate the decision and its scope; do not ask again |
| Locked in by another decision | The id of an already-decided owner premise plus a quote showing the consequence chain | Show the derived result as an Inference, never as decided |
| Moved to another issue | The destination, a quoted scope match, and evidence the destination accepts responsibility | Record the destination and anything still unassigned |
| Open | No sufficient owner answer, a disputed inference, a reversible default only, or missing evidence | Debate and present a card |

**Rules, enforced by script where checkable.**
- A DECIDED item with no verified owner-labelled quote is rewritten to OPEN and flagged "downgraded". Support that is only an agent default can never be DECIDED.
- A proposal by an agent to move work stays OPEN until the transfer has support; routing work elsewhere never authorizes closing the original issue.
- A locked-in classification that any evidence item disputes returns to OPEN. A dependency cycle is reported as an open prerequisite and never used to prove itself.
- Every original input id appears exactly once. Duplicate inputs become aliases of one card, and each alias records which numbering system it came from. This matters because the original issue list's item 3 (summaries, links and named steps) matches Q19 in the decision record, and is not the exemplar's Decision 3 (claim R-004 note).
- DECIDED, LOCKED and MOVED items still get a complete short card so the reader sees why each was removed. Only OPEN items go to debate.
- The verifier checks every classification, including excluded items, so a mistaken "decided" cannot remove a question from scrutiny (section 7).

**Dependency edge list.** The classify stage also writes `<output dir>/edges.json`: one row per dependency with the card id, the id of the card it depends on, and the premise that links them. Edges point from the dependent card to the card it depends on. `superclaude review decide deps` validates that every id exists and reports cycles. The list drives BLOCKED propagation (section 2) and owner-answer re-entry (section 8). Without it an owner answer would silently under-invalidate dependent cards (probe INV-001).

## 6. Debate stage (brief question 6)

<!-- Source: V2 s6 (base: named defender per feasible option); V4 s6 (anonymized objections); V3 s6 (role table) -->

**Inputs are neutral.** Every advocate receives the same brief: the question set and the checked evidence for its batch. It does not receive the classifier's conclusion, the orchestrator's view, any preferred pick, any default's status or another advocate's draft. `superclaude review decide pack` audits that no advocate input contains a recommendation or verdict field.

| Role | Agent file and alias | Sees | Does not see | Output |
|---|---|---|---|---|
| Change advocate | `decide-advocate`, sonnet-alias | Neutral brief | Other advocates, classification | Strongest workable change, cost, assumptions, a falsifiable objection |
| Minimal advocate | `decide-advocate`, sonnet-alias | Neutral brief | Same | Do nothing or the cheapest reversible step |
| Authority advocate | `decide-advocate`, sonnet-alias | Neutral brief | Same | Ask the owner; challenges assumed grants and binding defaults |
| Judge | `decide-judge`, sonnet-alias | Evidence, sealed advocate outputs, anonymized objections | The classifier's conclusion | Comparison table and draft cards |

Each advocate call covers at most five open cards. The three stances are three separate launches of the same agent file with different briefs; none sees the others.

**Option coverage.**
- The judge builds the union of all options proposed. Every feasible option shall have a named defender. The judge assigns any uncovered option to an advocate before comparison, which prevents the old dismissal "nobody defended parsing the report".
- "Do nothing" and "ask the owner" shall appear on every OPEN card, even when rejected, each with its strongest benefit and a specific reason it loses. The same holds for every rejected option.
- The script rejects a card missing a required position. A count of evidence-cited claims per option (V3 proposed three) is only a warning flag, because a count rewards padding.

**Rebuttal.** One written rebuttal round. Each advocate receives the strongest objections with role labels removed (anonymized) and answers in at most 150 words. A new unsupported claim in a rebuttal goes back to evidence collection (section 4). Then the debate stops.

**Judge.** The judge is separate from every advocate. It compares evidence and strongest arguments on four criteria fixed in the rubric before the run (cost, reversibility, strength of evidence, fit with owner-labelled premises), records unresolved disagreements, and writes draft cards. It cannot vote by agent count or invent consensus. It may combine options only by writing the combination as a new option with its own entry. A card whose defender runs match the judge's run fails the producer-identity check, so the old single primed agent debating itself cannot pass.

**Models and independence.** Agent files use aliases only (section 11); a role-to-model map for evals and parallel multi-model teams is described in section 11, "Model teams and evals". The opus alias is never used. The spec never calls a sonnet-alias or haiku-alias agent independent: a sonnet-alias agent under a Tier 1b main session may run on the main session's own model. The runner records requested alias, launched model and served model (or "unknown" with the reason) in `models.jsonl` and reports "independence unknown" on a served-model collision or an unknown. That is a warning, not a pass.

## 7. Verification stage (brief question 7)

<!-- Source: V2 s7 (base); V1 s7 and s4 (quote re-fetch); V4 s7 (digest invalidation); plan conflict 3 -->

**The verifier.** `decide-grader` (sonnet-alias) runs the verifier brief in a fresh context that did not collect, classify, advocate or author, with its own input contract and its own result file, never merged with the semantic-grader use in section 1. Its inputs are the draft cards, the evidence, the original sources and `claims.json`. It receives no conclusion from the orchestrator and not the judge's private reasoning. Its read-only `gh` and `git show` use is an instruction, not an enforced limit (section 14).

**Full claim inventory.**
1. `superclaude review decide claims` extracts from every card each file path, line number, issue or pull request number, question code, quotation, count (for example "407 of 407"), "owner said" claim and label claim into `claims.json`.
2. The verifier adds every other externally checkable assertion, including uncited ones.
3. It re-reads every file span, issue, comment and pull request, and checks that the source supports the meaning, not only that the quotation exists. A merged pull request proves merging, not working behavior.
4. It returns one row per claim: claim id, card id, source checked, method, checked revision, status (supported, contradicted or unverified), effect on the card, required correction.

**Coverage.** The script compares the verifier's inventory with every card reference and requires 100 percent disposition and zero unchecked claims: forty claims need forty results, not four spot checks. Each card shows its claim count, how many the script extracted and how many the verifier added, so a long card with zero additions is visible (probe INV-022).

**Consequences.** A contradicted claim is removed, or the pick is re-judged. An unverified claim is rewritten as UNVERIFIED by script and the card shows the downgrade. Unsupported premises lose authority. A load-bearing unknown blocks an unconditional recommendation: the card may recommend waiting and name the exact missing check, or become an ask-the-owner recommendation. Non-essential unknowns stay visibly qualified.

**Checks that would have caught the mislabelled Q9 and Q17.**
1. Label check (script): a premise citing a question code must match the legend map's state word for that row. Q17 is ACCEPTED, which maps to Agent-accepted default, so a card labelling it as an owner answer fails.
2. Caller-text check: "Q17 (owner, accepted)" in the brief is an authority claim and stays Unverified (section 3).
3. Speaker check (verifier): it opens the cited record row, reads the legend and the original answers itself rather than trusting the shared brief, and looks for owner-origin evidence. Q9 and Q17 have none.
4. Dependent-claim check: "blocked by Q17" is allowed only if Q17 is owner-labelled; otherwise the card must say "blocked by an agent default".
A script catches an illegal state-and-label pair; the semantic check catches a forged owner label attached to the same agent text.

**Existing tool not used as is.** The installed `/home/coder/.claude/agents/evidence-validator.md` passes command citations through without degrading status (claim R-010, its line 71), so it cannot be the claim checker.

**Repairs.** Per card: the initial read plus at most two repairs, counted by script in `checks.json`. Each owner-answer regeneration of a card adds one repair to that card's allowed count (owner decision 2, section 15); the count is not reset, only cards the answer names get the extra repair, and the per-run call cap still bounds the run. Any repair that edits a field containing a claim re-extracts and re-verifies that card's claims before the next blind read (probe INV-010). Correcting a label after the debate requires reconsidering every conclusion that depended on it. A card still failing after two repairs is BLOCKED (section 2).

**Invalidation and resume.** If a cited line, merge status or owner quotation changes after verification, the digest check invalidates the affected claims and cards. An interrupted run keeps its partial files marked incomplete; a resume may reuse only outputs whose input digests still match. A stopped, refused or timed-out agent is a failed stage, never an empty success.

## 8. Sensitivity stage (brief question 8)

<!-- Source: V2 s8 (base); V4 s8 (interacting conditions); plan conflict 4 (re-entry order, probe INV-016) -->

**What it does.** The sensitivity brief, run by `decide-judge` (sonnet-alias), runs before the final claim check, because it adds claims. For each open card it lists the premises behind the pick, then removes each agent default and each Inference, Unverified or Agent-triage premise, and changes each uncertain dependency. A premise with an owner label is not varied unless the owner asks. Where conditions interact, it tests them together as well as one at a time.

**What each card records.** One row per tested change: the premise as it stands, the changed condition, the alternate winner, the reason, the observable trigger or evidence needed, and who can resolve it. `superclaude review decide pack` requires at least one flip per card, and one row per non-owner premise. "No plausible change altered the winner" is accepted only with the full list of tested conditions. The verifier checks the factual premises inside each scenario; a hypothetical stays labelled hypothetical.

**Mandatory example (dashboard data source).** Scenarios: the owner lifts the dashboard restriction on sweep facts; the storage evaluation chooses a shared store early; no shared store arrives; and the first two together. The card shall compare a staged shared-store path with keeping separate readers under the combined case, and shall distinguish the rule about where narrative facts originate from the container that stores them. It need not reproduce the exemplar's choice; any difference is explained from verified evidence. In the exemplar this step turned the first recommendation (E at 75 percent) into staged D at about 70 percent (claim R-006).

**Re-entry after an owner answer.** An answer can relabel a premise, so each dependent card, found through `edges.json` by following edges from the answered card backwards to its dependents, re-enters at the earliest stage the answer affects, in this order: classification (if affected), legend and edges refresh, sensitivity, claim check, render, blind read, semantic grade, approval refresh. A regenerated card is not shown or recorded until the full gate passes again, and any pending recording edit for that card is voided. A cycle terminates; a prerequisite card is not invalidated by its dependent.

