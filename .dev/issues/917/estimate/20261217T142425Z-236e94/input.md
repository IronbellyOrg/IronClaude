# [FEATURE] Decide Skill

## Issue body

<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

**Blocked by #915 and #916** (owner direction 2026-11-27): the eval layer of the model teams part waits on them. The aliases-only production layer and the first slice do not. The alias rule page `docs/reference/model-aliases.md` is out of date; issue #922 updates it.

## Feature Summary

Build Decide, a skill plus a review-engine module that produces decision packs a person unfamiliar with the work can decide from alone, the first time. The full spec is posted as two comments on this issue, part 1 of 2 and part 2 of 2; its local copy is `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md`.

## Problem Statement

On 2026-11-27 a coordinator session reviewed the ten "alignment decisions" of issue 409 (the terminal dashboard for orchestration) and gave the owner a first summary. The owner's verdict on it was that it was "absolutely f***ing useless" (the expletive is masked here). The summary listed conclusions with unexplained codes (Q17, Q9, "item 9"), showed one option per decision, bundled five decisions into one yes or no, and wrongly called two agent-accepted defaults owner decisions. A usable pack (five decision cards) appeared only after two corrective prompts from the owner.

Target (exemplar): `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/03-EXEMPLAR-decision-pack.md`. Failure (counterexample): `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/04-COUNTEREXAMPLE-original-summary.md`.

Context: IronClaude lets AI coding sessions work on many GitHub issues across many git worktrees while one person stays on top of everything. A person opens the coordinator Claude session, which supervises workers and keeps a decision ledger. The issue 409 review used an evidence pack, five single-agent debates and an edit of the public issue. An owner answer, ruling or direction is the owner speaking; an agent-accepted default (the record's ACCEPTED) is a debated recommendation accepted for the agent, reversible and not an owner answer. Agent triage, inference and unverified are weaker. Only owner labels may be reported as decided. Background: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/01-CONTEXT-PREAMBLE.md`.

Root causes from the process evaluation:
1. No definition of done: nothing said a person who has not seen this can decide from it alone.
2. No fixed output schema: the shape was chosen at the end under a chat length rule.
3. No authority vocabulary: agent defaults were reported as owner decisions.
4. Self-debate: one primed agent argued with itself; it was not adversarial.
5. No claim verification: about 4 of 40 agent claims were checked.
6. Edit before review: a public issue was edited before the owner saw the reasoning.
7. No sensitivity step: the "if X changes, which option wins" check came only because the owner asked.

Full evaluation: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/02-PROCESS-EVALUATION.md`.

## User Story

As an owner, I want independently checked decision cards with clear choices, evidence and authority, so that I can decide without having seen the work beforehand.

## Proposed Solution

Decide is a skill plus a module of the review engine. Checks live in the proposed `src/superclaude/cli/review/decide/` module, reached as `superclaude review decide ...`. The proposed `sc-decide-protocol` skill, started by `/sc:decide`, runs the whole pipeline in a session for agent stages and calls those checks. The owner chose this on 2026-11-27 after a structured debate of "inside the engine" against "a skill that integrates the engine". It is not a thin skill and not yet the `sweep` pattern, because the engine's review commands cannot start agents today.

- **Definition of done.** A card is done only when a script gate passes (structure, labels, coverage) and an independent semantic gate passes: a blind reader agent with no tools restates the card from its bytes alone, and a separate grader marks nine questions PASS. Passing means a stranger can decide; it does not mean the owner accepted the recommendation.
- **Card schema.** One JSON source per decision, rendered by script into a durable pack and a chat view. Each card: the choice and why now, every option with benefit, cost and reversibility (always including "do nothing" and "ask the owner"), the pick with qualitative confidence and its basis, validation counts, effects on named issues, flip conditions, and answer lines. One decision at a time in chat. Length is a soft target that never removes required content. Packs can be READY, PARTIAL (some cards BLOCKED after two repairs; dependents blocked too) or EMPTY.
- **Authority labels.** Seven labels; only owner labels count as decided. Each record's own legend is read per record, checked by a verifier and shown on the first card. An OWNER label needs an owner-typed source the caller marked, an owner-listed comment id, or a record row connected to owner-origin evidence; a login alone never counts (the coordinator edits issues under the owner's account).
- **Stages.** Evidence (read-only collector, quotes re-fetched by script), classification (decided, locked in, moved, open, with a dependency edge list), debate (a named defender per feasible option, anonymized objections, one rebuttal, a separate judge), verification (every checkable claim, including uncited ones, re-read by an independent agent; the checks that would have caught the mislabelled Q9 and Q17), sensitivity (run before the final claim check, combined conditions), recording (plan only; a separately authorized writer with backup, live re-read, three-way merge, read-back; the race is disclosed because conditional GitHub writes are unverified).
- **Contract.** Callers depend only on three versioned file formats (`decide-request/1`, `decide-card/1`, `decide-result/1`) and Decide's own exit codes (0 READY, 20 PARTIAL, 21 EMPTY, 22 engine or schema mismatch, 1 failure, 2 usage; chosen in the 20s because 10, 11 and 12 are already used by the ledger, reflect and the ledger script). A version guard runs first; an older CLI is detected and reported. Other skills reuse Decide by loading the skill; agents need Bash to call the CLI; a tools-free agent cannot.
- **Models.** Agent files use aliases only (`sonnet`, `haiku`); never Opus. In this workspace those aliases map to Tier 1b and Tier 2. Every run records requested, launched and served model.
- **Model teams and evals (added 2026-11-27).** Two layers. Production: the five agent files stay alias-only. Eval: a role map (proposed `src/superclaude/cli/review/data/decide-roles.json`) names a model per role per named configuration (by name, resolved through the existing tier file `review-tiers.default.json`; no new native model id string in a new file, per the owner's D8 answer "native ids only in eval code"), resolved by the engine at dispatch, never written in an agent file; multi-seat roles take their models from the engine's `panel resolve`. Stages with independent calls (evidence per source group, debate stances, verification partitions, blind reads, grading) may run in parallel, capped by `max_parallel` and the call cap. Launch routes: an Agent call with an alias (works today, production), generated per-run agent files (untested) and one `claude -p --model <id>` process per call (the smallest supported route for evals; a test on 2026-11-27 showed the Agent call refuses a named id). A proposed `decide eval` subcommand scores configurations on fixed public test inputs by deterministic measures (script gate, nine-question grade from one fixed grader, repairs, calls, seconds, tokens, INVALID flag), varying one role at a time (stage one: the judge). Stage one, per the owner on 2026-11-27: Sonnet 5.5 (baseline), Opus 5.5 (explicit owner direction for this eval only), Muse Wonder 1.0, GPT-6.1 Sol, Muse Ember 1.0, GPT-6.1 Terra, and `glm-5.4` and `qwen4-max` (the owner states both exist and are called directly by id; they are not yet in the repository's model data or the ccsession list, so their exact id spellings and serving are confirmed by the smoke call), plus three two-judge panels (Luna + Ember, Terra + Ember, Haiku + Luna): 11 configurations, about 343 calls for one repeat of each (estimate, unmeasured). Models the user's `/model` list hides are used anyway (owner direction): preflight asks whether a model is served, not whether it is listed. A run is INVALID when the served model differs from the requested one. Details: section 11 of the spec, "Model teams and evals".
- **Test plan.** Replay of the exemplar (converted, not literal) and of the counterexample (must fail with named findings), forged-authority mutations, field deletion, owner-answer re-entry, a 40-card partial pack, served-model collision, 0, 1 and 40 decision boundaries, version skew, exit-code collision, a measured 40-card dry run.
- **Cost (estimates, unmeasured).** About 30 agent calls for five open cards and about 233 for 40; a per-run call cap stops runaway runs.
- **Dependency on the engine work.** Issues 520 and 549 are open, unassigned, with 0 of 14 acceptance boxes ticked, so Decide's dependence is soft. The first slice lives inside `review/decide/` with no engine behaviour change. Five engine needs (profile-declared stage list, a `decide` lens, a shared hard-fail quote check, a per-card repair cap, dispatch per named model) are each either an engine edit proposed as a sub-item under 549 or a Decide-owned copy with a recorded deletion trigger.

**Open decisions for the owner.** Section 15 of the spec has the full list and what each answer does. No owner decision is waiting, only run-time checks: the exact ids of `glm-5.4` and `qwen4-max` (confirmed by the smoke call) and the measured 40-card dry run that replaces the starting call caps. Already answered by the owner on 2026-11-27: the per-run call cap starts at 45 (five cards) and 350 (40 cards); the first slice starts inside the engine; the owner reviews engine edits; engine edits may be filed under issue 549 and the two small ones (the `decide` lens, the shared quote check) go first; `decide run` is listed as reserved; the exit codes; `max_parallel` 3; the role-map and `decide eval` names; the module, skill, command (`/sc:decide`) and five agent file names; an owner-answer regeneration adds one repair to a card's allowed count instead of resetting it; the partial reversal of the 2026-11-05 alias rule (decision D1 of the issue 915 brainstorm); the access override above; the stage-one model list and the three judge panels.

**Verification status.** Nothing here is built. Every file, flag and path is a proposal. Facts about the repository were checked against code on 2026-11-27 (18 of 25 first-pass claims verified, 6 were proposed paths that do not exist yet, 1 could not be verified); unverified items are listed in section 15 of the spec.

## Acceptance Criteria

- [ ] Each completed card passes both the script gate and the independent blind-reader and nine-question grader gate; passing is not represented as owner approval.
- [ ] JSON cards and both renders contain the full schema and required options; chat presents one decision at a time, and READY, PARTIAL, BLOCKED and EMPTY states follow the proposal.
- [ ] Seven authority labels, per-record legends, verifier checks and owner-origin evidence requirements prevent agent defaults or a login alone from being reported as owner decisions.
- [ ] Evidence, classification and dependencies, independent adversarial debate, complete claim verification, prior sensitivity analysis and separately authorized recording follow the stated stages.
- [ ] Versioned request, card and result contracts, first-run version guard and exit codes work as proposed, subject to owner approval.
- [ ] Model aliases, requested/launched/served recording and run call cap follow the proposal.
- [ ] The listed replay, mutation, boundary, partial pack, collision, version-skew and dry-run tests cover the specified outcomes, with the dry run subject to owner approval.

## Out of Scope

Building anything now; editing issue #409; engine edits beyond the first slice.

## Components Affected (from `/sc:analyze`)

All proposed, not built: `src/superclaude/cli/review/decide/`; skill `sc-decide-protocol`; command `/sc:decide`; five agent files `decide-collector.md`, `decide-advocate.md`, `decide-judge.md`, `decide-grader.md`, and `decide-reader.md`. The existing `src/superclaude/cli/review/` contains review command and checking modules. Quick codebase pass used Glob and Grep; codegraph and Auggie MCP tools were unavailable in this session.

## Related Issues/PRs

- #409: dashboard whose decisions prompted this.
- #520 (Centralized Review Panel) and #549 (Review-Panel Merged Efforts): engine unification on which Decide depends softly.
- #915 (Allow agent calls to accept ccsession model IDs as well as standard CC model aliases) and #916 (Refactor all agents to use ccsession model IDs instead of CC aliases): model configuration for evals.
- Local files in the Coordinator worktree, not yet committed: full spec `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md`; engine-versus-skill recommendation `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/merged-recommendation.md`; dependency assessment `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/dependency-assessment-520-549.md`; follow-up notes for when 520 and 549 close `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/reassessment-notes-after-520-549.md`; model alias risk evaluation `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md`.

## Priority

Medium: planned feature; the stated owner decisions must be resolved before starting.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration (assumption for implementation; confirm at execution).

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3` (assumption: a planned implementation and PR are wanted after the blocking owner decisions).

Steps, in order:

- Step 1: Resolve the blocking owner decisions and agree the first-slice contract; keep the proposed `src/superclaude/cli/review/decide/` isolated from changes to existing engine behavior.
- Step 2: Implement the agreed checks and versioned contracts in the proposed module, and wire the proposed skill, command and five agents to the stages and independent gates.
- Step 3: Add tests, run the gates and seek separate authorization before any recording or approved measured dry run.

## Test plan

- Tests to add or change: add tests for the first-slice module and contracts, plus exemplar and counterexample replay, forged-authority and missing-field mutations, owner-answer re-entry, partial and boundary packs, served-model and exit-code collisions, and version skew. Run the measured 40-card dry run only after approval.
- Regression gate: `uv run pytest`, `make lint`, and `make verify-sync` must pass. Assumption: these repository-wide gates apply to the implementation.
- How a reviewer verifies: run those gates and the new targeted tests; confirm the counterexample fails with named findings, both done gates are required, the declared result and exit codes match, and the approved dry run is measured. Assumption: exact new test paths are chosen with the implementation.

[masked line]

## Comments

### Comment 1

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

### Comment 2

## Decide spec, part 2 of 2 (sections 9 to 16)

Continues part 1 of 2 above. Everything here is a proposal; nothing is built. Revised 2026-11-27 (model teams and evals added; blocked by issues 915 and 916).

## 9. Recording stage (brief question 9)

<!-- Source: V2 s9 (base); V4 s9; plan conflict 9 -->

**Plan only.** Decide shall produce `<output dir>/recording-plan.md` and shall never edit GitHub automatically. Passing the quality gates grants no publication. The owner first sees the card's complete reasoning and answers one card in chat. Silence means no answer and keeps the card open. The runner records the exact words, the message reference, the card revision, the affected option, the scope and the authorized action. An ambiguous answer prompts a clarifying question and updates no authority. A recommendation stays a recommendation. Each edit in the plan names the owner answer that authorizes it; `superclaude review decide record-plan` (a module subcommand, run through the CLI and never by hand) rejects any edit with no answer reference, and any edit for a card the owner has not answered. A changed card revision voids approval for any materially changed action.

**The writer.** A separately authorized recording action, never part of the pipeline run, shows the proposed public change and its target first. Then it:
1. saves the current body and its digest;
2. re-reads the live body immediately before writing;
3. computes a three-way merge of the saved base, the live text and the proposed patch, changing only the approved section;
4. on a changed digest, recomputes the patch; on overlapping edits, stops for review;
5. writes, then re-reads and checks both the approved change and that unrelated content is unchanged, and saves the published body.

Whether GitHub supports a conditional (compare-and-swap) write for an issue body is UNVERIFIED (claim R-022). The writer therefore discloses the remaining race between the live re-read and the write, and relies on the read-back. Repeating the same accepted answer creates no duplicate record. Inferences stay labelled as inferences ("inference, not an owner decision"); a locked-in inference is never turned into an owner answer. Branch deletion or any other destructive step needs its own explicit approval, never acceptance of an advisory card. Nothing in the pipeline blocks a session from calling `gh issue edit` directly, so plan-only recording is a procedure, not a mechanical lock (probe INV-026).

## 10. Failure modes mapped to controls (brief question 10)

<!-- Source: V2 s10 (table); V4 s10 (table); plan: six invariant-probe HIGH rows -->

The first seven rows are root causes 1 to 7 from section 6 of `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/02-PROCESS-EVALUATION.md`. The last six are the high-severity gaps from the invariant probe. "Enforcer" says whether a script, an agent or a procedure carries the control.

| # | Root cause | Control | Enforcer | Failing assertion |
|---|---|---|---|---|
| 1 | No definition of done | Blind reader, grader and script verdict (section 1) | Script plus two agents | A card with one unquoted or unsupported answer is not PASS, and the pack is not READY |
| 2 | No fixed output schema | JSON cards, deterministic rendering (section 2) | Script `pack` | A missing or empty field fails with the card id and field name |
| 3 | No authority vocabulary | Seven labels, per-record legend map, owner routes (section 3) | Script `legend` and `pack`; verifier | A premise on an ACCEPTED row labelled as an owner answer fails; DECIDED without an owner-labelled quote is downgraded to OPEN |
| 4 | Self-debate by one primed agent | Neutral briefs, three isolated stances, separate judge, producer-identity check (section 6) | Skill procedure; script `pack` | An advocate input holding a recommendation field, or a defender run equal to the judge run, fails the run |
| 5 | No claim verification | Script extraction plus verifier inventory, 100 percent disposition (section 7) | Script `claims`; verifier | One unchecked claim among forty fails coverage |
| 6 | Edit before review | Plan-only recording, revision-bound owner answer (section 9) | Procedure; script `record-plan` | An edit with no owner answer reference fails; no answer means zero GitHub writes |
| 7 | No sensitivity step | Flip table per non-owner premise (section 8) | Judge brief; script `pack` | A card with no flip and no tested-conditions list fails |
| 8 | Dependencies unknown, so answers under-invalidate (INV-001) | `edges.json` and reverse reachability (sections 5, 8) | Script `deps` | An answered card's dependents not re-run through the full gate fail the run |
| 9 | Authority words in caller text (INV-008) | Treated as Unverified until matched (section 3) | Script `intake`; verifier | "Q17 (owner, accepted)" in the input without a matched row leaves Q17 Unverified |
| 10 | Repair loop reopens the 4-of-40 failure (INV-010) | Two repairs per card; re-verify claims after any claim edit (section 7) | Script counts `checks.json` | A claim-field edit followed by a blind read without re-verification fails |
| 11 | One failed card withholds 39 good ones (INV-013) | BLOCKED plus dependents; PARTIAL pack (section 2) | Script `pack` | A pack with a BLOCKED card labelled READY fails |
| 12 | Answer changes premises but cards stay stale (INV-016) | Fixed re-entry order and full re-gate (section 8) | Skill procedure; script `pack` | A regenerated card shown before the full gate passes fails |
| 13 | Owner identity faked by a login (INV-021) | Three owner routes; login alone never counts (section 3) | Script `pack`; verifier | An OWNER label with only a login match fails |

Controls address propagation, not just wording: correcting a label after the debate means reconsidering every conclusion that used it.

## 11. Skill, agents and scripts (brief question 11)

<!-- Source: V3 s11 (layout); plan amendments 7 and 8; reuse audit -->

**Split.** The skill owns stage order, source boundaries, neutral briefs, permissions, repair limits and the one-card chat interaction. Agents own interpretation and argument. The module's checks own everything checkable and never judge truth or intent.

**Skill plus module (owner answered yes in chat on 2026-11-27 to the recommendation in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/merged-recommendation.md`).** The checks live in the review engine as a `decide` module under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/decide/` (proposed), reached as `superclaude review decide ...`. The skill runs the whole pipeline, because the agent stages need a session, and calls the module. It is not a thin skill and not yet the `sweep` pattern (where the command does all the work and a thin skill only starts it), because the engine's review commands cannot start agents today. The first slice starts inside the engine, in that folder.

**Proposed layout** (all proposals; maintainers edit the matching files under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/` and run `make sync-dev`; no installed primitive names a `src/superclaude` path; the module row below is package code reached by the `superclaude` command):

| File | Purpose |
|---|---|
| `/home/coder/.claude/commands/sc/decide.md` | The `/sc:decide` command; invokes the skill first, blocking |
| `/home/coder/.claude/skills/sc-decide-protocol/SKILL.md` | The skill: stage order, briefs, one-card chat rules |
| `/home/coder/.claude/skills/sc-decide-protocol/refs/stages.md` | Stage table, data not code: one row per stage with inputs, outputs, gate id, agent alias |
| `/home/coder/.claude/skills/sc-decide-protocol/refs/rubric.md` | The frozen grader rubric for the blind-read grade and the verifier brief |
| `/home/coder/.claude/skills/sc-decide-protocol/templates/card.json` | The card template (section 2) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/decide/` (proposed module folder, reached as `superclaude review decide ...`) | The checks, the card schema, the contract files and the deterministic subcommands (below). Registered by adding `decide_cmd` to the module list in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/__init__.py` lines 19 to 38 (verified: the loader skips a missing module) |

**Module subcommands** of `superclaude review decide` (proposals): `contract` (prints the schema strings, the module version and the minimum CLI version), `intake` (rejects recommendation fields, flags authority words), `legend` (quoted legend line verbatim, unknown state to Unverified), `evidence` (quotation re-fetch, searched-sources rule), `deps` (edge validation, cycles), `claims` (extraction, 100 percent disposition, per-card counts), `pack` (schema, labels, coverage, answer-line check, repair count, delivery state), `render`, `blind-score` (the verdict of section 1), `answer` (an owner answer re-enters a card at the earliest affected stage, only for a card the answer names in `edges.json`) and `record-plan` (section 9). `run` is listed as "reserved, not available until piloted" (one advocate in the debate would omit it; owner decision 11, section 15). Per run, the runner also writes `edges.json` and `models.jsonl`; the review core's telemetry has no writer today, so Decide writes `models.jsonl` itself.

**Contract.** Callers may depend only on three file formats: `decide-request/1`, `decide-card/1` and `decide-result/1` (the result carries the state, the absolute path of the pack, `blocked_ids[]` and the engine schema strings it saw). Script paths, imports and agent file names are private. Adding an optional field keeps `/1`; renaming, removing or changing the meaning of a field bumps the number. Result states: READY, PARTIAL, EMPTY and AWAITING_OWNER (a delivery state in the result file, not an exit code). Exit codes are Decide's own: 0 READY, 20 PARTIAL, 21 EMPTY, 22 engine or schema mismatch, 1 failure, 2 usage. They sit in the 20s on purpose: a search of `src/superclaude`, the installed skill scripts and the hooks on 2026-11-27 found 10 and 11 used for REVISE and ESCALATE by the engine's ledger command (and for halted and degraded by `reflect`, and CONTINUE and ESCALATE by the ledger script), 12 used for PENDING by the ledger script, 3 and 4 used by the skill script `stoprule`, `sweep`, the eval interrupt and the issue origin check, and 5, 6, 7, 75, 128+ and 130 used elsewhere; 20 to 29 were unused. Codes 1 and 2 keep their generic meanings (failure, usage).

**Version guard.** Before any other call the skill runs `superclaude review decide contract` and compares every schema string, the module version, a minimum CLI version, and the sha256 digests of the rubric, the stage table, the card template, the legend parser and the `decide-*` agent files; any difference stops the run with a named error. An older CLI has no `decide` command, so click exits 2 ("No such command"), the same code as a usage error; the skill therefore probes `decide contract` itself and says "installed CLI too old: run the install step". The result file records the digests, and a resume refuses a run whose digests differ from the files now on disk.

**Reuse.** Other skills reuse Decide by loading `sc-decide-protocol` (the stage order lives there); the CLI alone gives only the deterministic checks. No other reuse claim stands until `run` is piloted. An agent needs Bash in its `tools:` list to call the CLI, and a sub-agent does not inherit the parent's loaded skills. A tools-free agent such as `decide-reader` can run neither the CLI nor a skill script, so its parent runs the check and passes the result in.

**Long runs.** Any stage over 120 seconds runs in the background and writes a state file the skill polls. The contract states a per-stage timeout and the per-run call cap. The thresholds stay provisional until a 40-card dry run is measured before the first release (run time is UNVERIFIED).

**Model teams and evals (added 2026-11-27 at the owner's request).** Decide shall let any stage whose calls do not depend on each other run those calls in parallel on different models, and shall let a team of models be changed and scored without editing an agent file. Nothing here is built. The production layer works with aliases today. The eval layer needs issues 915 and 916 (see "Blocked by" in section 0).

1. **Two layers.** *Production layer:* the five `decide-*` agent files stay alias-only (`sonnet`, `haiku`, never `opus`), so the alias-policy test passes unchanged. *Eval layer:* a role map names the model for each role, and the engine resolves it at dispatch. A model id is never written into an agent file. This is the two-layer design of `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md`, section 4.
2. **Role map (proposed).** A data file `src/superclaude/cli/review/data/decide-roles.json`, schema `decide-roles/1`. It lives under `cli/review/data/` because the alias-policy test allows tier text there. Owner answer D8 of the issue 915 brainstorm (chat, 2026-11-27, via session `Coordinator-read-home-coder-workspaces-1127-170909-23b9`) is "no": undated native ids such as `claude-sonnet-5-5` appear only as the `--model` argument inside eval code, never in files. So the role map holds no new native or named model id string. For each role (collector, advocate, judge, reader, grader) a named configuration gives a model by name (an alias, a tier id, or a model name that the engine resolves through the existing tier file `src/superclaude/cli/review/data/review-tiers.default.json`, which already holds the model ids), an effort setting and a launch route. The id passed to `--model` is produced by Route C eval code at run time. A run takes `--config <name>`; with no name it uses `baseline`, which holds aliases only. Models not yet in the tier file (`glm-5.4`, `qwen4-max`) are passed from eval code or the run request, not written into a file, until the tier file lists them.
3. **Who picks the team.** Roles with several seats (the three advocate stances, a panel of graders) take their models from a panel file read by the engine's `panel resolve`: slots with a tier, a count, a strategy (fixed, random, round robin) and "distinct across slots". The engine only picks and records models; it does not launch them (its gateway `launch` map is empty, "dispatch mechanism per model not defined yet"). Defect D11 is ignored by owner direction, so a collision is detected afterwards by `models.jsonl`, not prevented.
4. **Parallel fan-out (proposed).** These stages may run their independent calls at the same time: evidence collection (one call per source group), debate round 1 (three stances per card group, already separate launches), verification (claims split into partitions), blind reading (one call per card, section 2) and grading. These stay in order: classification (needs all evidence), the rebuttal (needs round 1), sensitivity and recording. The request file carries `max_parallel` per stage (provisional default 3, decision 14); every parallel call counts against the per-run call cap. The stage order of sections 4 to 9 does not change.
5. **Launch routes.** Route A: an Agent call with an alias (production, works today, at most three models live in one session: `opus`, `sonnet`, `haiku`, which map to Tier 1a, 1b and 2 in this workspace). Route B: per-run generated agent files, written outside `src`, with a model id in the frontmatter. Route C: one `claude -p --model <id>` process per call. Tested on 2026-11-27 in the issue 915 brainstorm (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/merged-requirements.md`): an Agent-tool call with a named id (`claude-gw-glm-5.3`) was refused by the tool's own input check (allowed values `sonnet`, `opus`, `haiku`, `fable`), so Route A cannot carry a named id on the tested build. Route C, one `claude -p --model <id>` process per call through `src/superclaude/cli/pipeline/process.py`, is the smallest supported route; Route B is untested. Until issues 915 and 916 are done, production runs on Route A with aliases and evals run on Route C.
6. **Recording.** Each call writes one row to `models.jsonl`: run id, configuration name, role, stage, card ids, requested model, launched model, served model (or "unknown" with the reason), route, effort, seconds, tokens when known, outcome and any failover or park. A named id is not a pin: the gateway proxy can serve another model of the same tier, and logs `RESPONSE backend served model=<id>`. The proxy log slice for the run is stored with it. A run is INVALID for a model comparison when the served model differs from the requested one.
7. **Eval harness (proposed).** A deterministic subcommand `superclaude review decide eval` takes one or more configuration names, a fixed test set and a repeat count, runs or replays the pipeline for each, and writes `eval-results.jsonl` and `eval-report.md`. The test set uses only the public frozen issue 409 inputs: the converted exemplar replay, the counterexample, one real five-card pack and the mutation cases of section 12. Configurations are ranked by deterministic measures, not by a model's opinion: the script gate result, the nine-question reader grade (one fixed baseline grader for the whole eval, so the yardstick does not move), repairs needed, calls, seconds, tokens and the INVALID flag. Tool-call failures are scored apart from comprehension failures, because a model can fail on tool use. Any model judge used for tie-breaks comes from a different vendor than the model it scores.
8. **Staging (updated by the owner, chat, 2026-11-27).** Stage one varies one role, the judge, against a frozen baseline; every other role stays on Claude Sonnet 5.5. Single-judge configurations (model data names in brackets): Claude Sonnet 5.5 (`claude-sonnet-5-5`, the baseline), Claude Opus 5.5 (`claude-opus-5-5`; added by explicit owner direction for this eval, never a default or a fallback), Muse Wonder 1.0 (`muse-wonder-1.0`), GPT-6.1 Sol (`gpt-6.1-sol`), Muse Ember 1.0 (`muse-ember-1.0`), GPT-6.1 Terra (`gpt-6.1-terra`), `glm-5.4` and `qwen4-max` as the owner wrote them. Owner statement (chat, 2026-11-27): both exist, the repository's model data is out of date, Claude Code must be restarted before they show, they must be called directly by id, and they are not in the ccsession list yet. The repository holds only `glm-5.3` (and `glm-5.2`) and `Qwen3.8-max` in `ccsession-models.json`, `MODEL-TIERS.md` and this workspace's `T*Model` slots, so the exact id spellings (including capital letters, as in `Qwen3.8-max`) and the serving of both are confirmed only by the smoke call; until then they are marked "owner-stated, not in repository data". That is 8 single-judge configurations, plus three judge panels (item 10), 11 configurations in all. Run one repeat of all 11 first, then two more repeats of the best few. A full grid is not run (13 models in 5 roles is 371,293 configurations, about 11.1 million calls at 30 calls per run, unmeasured).
9. **Cost of the eval layer (estimate, unmeasured).** One baseline run is about 30 agent calls for five open cards (section 13). Round one, 11 configurations once: about 11 x 30 = 330 calls, plus 3 for the second judge of the panels, plus 10 smoke calls (one per distinct model: the eight single-judge models, `gpt-6-luna` and `claude-haiku-5-5`), about 343. All 33 attempts (three repeats of 11) would be about 990 + 9 + 10 = 1,009 calls, above the 30-run plan guard of the issue 915 brainstorm, so more than 30 runs needs the owner's flag.
10. **Judge panels (evaluated 2026-11-27 at the owner's request).** Three panels of two judges: P1 `gpt-6-luna` + `muse-ember-1.0`, P2 `gpt-6.1-terra` + `muse-ember-1.0`, P3 `claude-haiku-5-5` + `gpt-6-luna`. *Feasible in the first slice:* the role map holds a `judge_panel` entry with two seats (the engine's panel file already supports several slots, a tier per slot and "distinct across slots", and D11 is ignored, so a collision is caught afterwards from `models.jsonl`); the two judges run in parallel on the same sealed inputs, each as its own Route C call; a script step compares their per-card picks and writes agreement to `checks.json`. *Combining rule:* no voting by agent count (section 6). Agree: the card shows both models and "two judges agree". Disagree: the card shows both picks side by side with the confidence set to Low and "judges split"; there is no third judge in stage one. *Cost:* one extra judge call per batch (the comparison judge is 1 call at N = 5 and 8 at N = 40, section 13), more if the classifier and sensitivity briefs also use the panel, which the table must be rechecked for. *Value:* it measures how often two cheap cross-vendor judges agree, and whether a panel matches the single-judge configurations, which tests the risk row on correlated misses; P3 and P1 are cross-vendor pairs, P2 pairs a mid-tier GPT with a Muse model. *Cautions:* Luna scored 38.1 and Claude Haiku 5.5 is unscored in `MODEL-TIERS.md`, so weak judges may fail on tool use rather than comprehension (scored apart, item 7); Ember is on this workspace's `T4Model04` slot but not in the bundled model data or `MODEL-TIERS.md`, so its serving is UNVERIFIED; Terra moves to GLM-5.3 after repeated 429s, so a Terra row is INVALID when the served model differs; the alias `haiku` is Tier 2 here, so P3 must name `claude-haiku-5-5`. Verdict: worth running as three stage-one configurations; a panel is not used in production until it matches or beats the best single judge.
11. **Access (owner direction, chat, 2026-11-27).** ccsession and the workspace configuration hide some models from some users in the `/model` list. Decide's skills and agents shall override that limit: preflight asks "is the model served?" with one smoke call, never "is it on the user's list?". The accepted risk, in the owner's words, is that users edit agents, accepted if it gives better output through skills, agents and pipelines. Code check: the gateway proxy lists only the owner's allowed tiers in the picker, but a request for a model that is in no allowed tier takes `self._proxy(body=body)` (forwarded as sent, no failover) in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` lines 706 to 711, so the proxy does not block it. Whether the company gateway behind it accepts the request for that user is UNVERIFIED and is what the smoke call shows.

**Agent files** at `/home/coder/.claude/agents/`, aliases only (a tier id appears only in the three existing issue-worker pins, enforced by `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_model_alias_policy.py`):

| Agent file | Alias | Tools | Job |
|---|---|---|---|
| `decide-collector.md` | haiku-alias | Read, Grep, read-only Bash | Evidence and legend reading (section 4) |
| `decide-advocate.md` | sonnet-alias | Read | One stance per launch (section 6) |
| `decide-judge.md` | sonnet-alias | Read | Judge; also the classifier and sensitivity briefs |
| `decide-grader.md` | sonnet-alias | Read | Blind-read grade and, in a fresh context with a separate input contract, the verifier brief |
| `decide-reader.md` | haiku-alias | None | The blind reader (section 1) |

Five agent files plus briefs, not ten: V3's ten-agent list is not adopted.

**Model policy** (verified in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/reference/model-aliases.md` and this workspace, per the owner's instruction on 2026-11-27): in a tier workspace the `sonnet` alias is Tier 1b, `haiku` is Tier 2 (a ladder of models, some not Anthropic's), and real Claude Haiku is Tier 4 slot 2. The opus alias is never used. Which tiers the owner may use is UNVERIFIED. Pinning Tier 3 or 4 would need the alias-policy test's allow-list extended and an `E-TIER-UNAVAILABLE` stop (a proposed stop code meaning the requested tier cannot be used). Every run records requested alias, launched model and served model or "unknown" (section 6). Risk: "haiku-alias" means Tier 2 here, not real Claude Haiku (section 14).

**Decide is a skill plus a module of the review engine** (owner direction 2026-11-27: required; owner answered yes in chat the same day to the recommendation that the first slice starts inside the engine, in `review/decide/`). The reuse audit is at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/reuse-audit.md` and the engine code is under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/`. The engine's unification (GitHub issues 520 and 549, open and unassigned as of 2026-11-27 with 0 of 14 acceptance boxes ticked) is a target, not built, and its shadow-mode exit gate failed on 2026-11-13. The dependence on it is soft (assessment of 2026-11-27, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/dependency-assessment-520-549.md`): the first slice changes no engine behaviour, and each of the five engine needs below is either an engine edit filed as a sub-item under issue 549 or a Decide-owned copy with a recorded deletion trigger. The earlier phrase "at most two engine edits" is not used. When 520 and 549 close, re-assess this section using `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/reassessment-notes-after-520-549.md`. No GitHub issue exists yet for the Decide module (checked 2026-11-27).

| Component | What the Decide module does inside the engine |
|---|---|
| Model-slot resolution | Uses the engine's own resolver (`panel resolve`, which picks a model for each reviewer slot). Defect D11 is ignored for now by owner direction, so `--strict-distinct` is not required; `models.jsonl` still reports a collision as "independence unknown" |
| Alias policy | The alias-policy test stays a build gate; whether the module may name tier ids or model ids is an open decision (sections 11 and 15) |
| Run manifest (need 1) | Stage list: planned in the research (step M1-12), not started; per-card digests are not planned. Decide-owned copy inside `review/decide/`, deleted when the M1-12 edit merges. The 9-name stage tuple in `manifest.py` is pinned by `test_review_manifest.py`, so any engine edit must be additive |
| Quotation and citation check (need 3) | Engine edit, proposed sub-item 1 under issue 549, made when needed: lift `verify_cmd._check` (the engine's missing-file, line-range and quote-found check) with a `hard_fail` parameter, keeping its snapshot, path-boundary and cited-line checks; until then a Decide-owned copy. Quotation matching never replaces semantic verification |
| Repair cap (need 4) | Decide-owned: a per-card count. The engine plans only per-loop caps, so no engine edit exists to delete it; it stays in Decide until the owner files one under 549 |
| Claim schema and lens (need 2) | The engine's lens list is a closed tuple today (spec, reflect-pre, reflect-post) and a data registry is only planned (step M1-04). Open choice (owner decision 10, section 15): add `decide` to the tuple now (engine edit, proposed sub-item 2, replaced when M1-04 merges) or only when a Decide card goes through the engine's own validation. Whether any test pins the tuple is UNVERIFIED |
| Dispatch (need 5) | Decide-owned: left undefined on purpose in the engine plan (owner item O-2). The engine's tier file says "dispatch mechanism per model not defined yet" (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/data/review-tiers.default.json`, note under environments); Decide picks its own launch route first (see Model policy above and section 6) |
| Blind grader | `decide-grader` with its own rubric; never replaces the rubric of the existing shared `finding-grader` agent, a blind grader that replies in JSON lines |
| Built inside the module (nothing comparable exists in the engine) | Authority labels and legend parser, recording writer, pack checker, card rendering, debate, dependency graph |

**Lookup precedence.** Agents are read from the project `.claude/agents/` first and then the installed copy; skills from the installed copy first (claim R-015, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/CLAUDE.md` line 96). The installed `sc-review-ledger` skill exists (claim R-012), but Decide does not depend on it; this is not a silent substitute, because Decide keeps its own downgrade ledger in `checks.json`.

## 12. Test plan

<!-- Source: V4 s11 (plan, mutations); V2 s11 (tests); V3 s12 (fixtures); round 3 amendments -->

Proposed fixtures: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/decide/fixtures/` (exemplar, counterexample, frozen issue 409 inputs, mutations). Proposed runner: `uv run pytest /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_decide_protocol.py`. Neither exists (claims R-019, R-020). Live-agent steps run on release, not in automatic CI. Each assertion below names what must pass or fail.

1. **Exemplar replay (converted, not literal).** The exemplar is not a uniform fixture: Decision 1 appears twice, as first written and as re-evaluated (claim R-001 qualification). Convert it once to cards, making the repeated decision one card with a revision history, and Q9, Q11, Q17 and Q18 Agent-accepted default. Pass: `pack` succeeds; the reader recovers the alternatives, implications, authority correction and combined what-if from the rendered pack alone; all nine blind answers PASS per card. Manual replay on live issue 409 inputs: Q9 and Q17 flagged as agent defaults and never listed as blockers under DECIDED.
2. **Counterexample unchanged.** Fail with named findings: no options per decision, no choice and timing, unexplained Q17, Q9 and "item 9", bare "75%", Q17 and Q9 treated as owner rulings, five decisions in one accept question, no flip, no implications. A pass decided by word count alone is forbidden.
3. **Field deletion.** Remove each required field in turn, or set it to an empty string: validation fails naming card and field. Remove the do-nothing option: coverage fails.
4. **Forged-authority mutation.** (a) Change an Agent-accepted default row to an owner answer: the script fails. (b) Keep the agent default's source but forge an owner label on the text: the verifier fails. (c) An agent-posted comment under the owner's login without a listed comment id: no owner label. Q9 and Q17 are rejected as owner-decided in all three.
5. **Reader and render mutations.** Insert an unexplained reference: rendering fails. Replace its glossary entry with misleading text: the blind read fails. Hide missing context behind an existing link: the tool-free reader still fails. Delete a supporting quote: `evidence` fails. Remove one claim row among forty: `claims` fails coverage.
6. **Owner-answer re-entry.** Answer one card that others depend on: each dependent re-enters in the section 8 order; a stale approval is voided; a cycle terminates; no regenerated card is shown before the full gate passes.
7. **40-card partial pack.** Make one card exhaust two repairs: that card and its dependents are BLOCKED and listed first, unaffected cards are delivered, the pack is labelled PARTIAL, and the per-run call cap stops further launches.
8. **Served-model collision.** Make `models.jsonl` show two roles served by one model, or one served-model entry "unknown": the run reports "independence unknown" and does not report a pass for independence.
9. **Boundaries.** 0 decisions yields EMPTY with no agent launched; 1 decision yields a full card with do-nothing and ask-the-owner; 40 decisions follow section 2.
10. **Recording and resume.** Concurrent edit outside the approved section survives; overlapping edit stops; a repeated answer makes no duplicate; no owner response means zero writes; interrupted debate cannot yield PASS. Unit tests cover `blind-score` on canned reader output and rejection of an invented legend line.
11. **Contract and version guard.** `decide contract` prints the schema strings, module version and minimum CLI version; a mismatch exits 22 with a named error. An older CLI (no `decide` command, click exit 2 "No such command") makes the skill report "installed CLI too old", not a usage error. Changing the rubric file, the stage table or a `decide-*` agent file after a run makes resume refuse it (digests differ).
12. **Exit-code collision.** A test asserts 20 means PARTIAL, 21 means EMPTY and 22 means mismatch for Decide, and that no Decide code equals any code another tool in `superclaude` uses for a different meaning (3, 4, 5, 6, 7, 10, 11, 12, 75; the list is kept in the test and rechecked when a new tool adds a code).
13. **Owner answer through the CLI.** `answer` re-enters only the cards the answer names in `edges.json`; the result state is AWAITING_OWNER while waiting; `record-plan` rejects an edit for an unanswered card. A card that used its two repairs and is then regenerated by an owner answer gets exactly one more repair, not a fresh two, and a card the answer does not name gets none.
14. **40-card dry run and background poll.** Measured before the first release; a stage over 120 seconds writes a state file the skill polls; the per-stage timeout and the call cap stop further launches.
15. **Engine-edit guard.** For any engine edit filed under issue 549, a test that the default manifest output, the pinned stage tuple and the 13 recorded manifests are unchanged; before any lens edit, check whether a test pins the `LENSES` tuple (UNVERIFIED today).
16. **Tools-free reader.** The parent runs the checks and passes the results in; the reader never calls the CLI or a script.

## 13. Cost and time

<!-- Source: V2 s11 and V4 s11 (budgets); probe INV-025; amendment 9 -->

All figures are planning estimates. None is measured. The four candidate drafts disagreed (57 calls versus about 90 for similar inputs), so no draft's figure is trusted. Each run records its actual agent count and elapsed time.

**Unbatched baseline (not an upper bound).** At least four sonnet-alias calls per open card: the judge, the sensitivity brief, the claim verifier and the semantic grader. For 40 open cards that is 4 x 40 = 160 or more calls, before collectors, option work, rebuttals, blind reads and repairs.

**Batched plan.** Advocates take up to five cards per call, claim checks run per card. For N open cards, with B = N / 5 batches rounded up:

| Duty | Alias | Calls | N = 5 | N = 40 |
|---|---|---|---|---|
| Evidence collectors (one per card) | haiku | N | 5 | 40 |
| Legend reading (once per record) | haiku | 1 | 1 | 1 |
| Classification brief | sonnet | B | 1 | 8 |
| Advocates (3 stances) | sonnet | 3 x B | 3 | 24 |
| Rebuttals | sonnet | 3 x B | 3 | 24 |
| Judge | sonnet | B | 1 | 8 |
| Sensitivity brief | sonnet | B | 1 | 8 |
| Claim verifier (per card) | sonnet | N | 5 | 40 |
| Semantic grader (per card) | sonnet | N | 5 | 40 |
| Blind reader (per card) | haiku | N | 5 | 40 |
| Total | | | 30 (19 sonnet, 11 haiku) | 233 (152 sonnet, 81 haiku) |

**Repair allowance.** Each repair adds one rewrite, one claim re-check, one blind read and one grade (4 calls). Worst case, 2 repairs on every card adds 8 x N calls: 40 for N = 5, 320 for N = 40. This is a bound on the plan, not an expectation.

**Per-run cap.** The run takes a call cap as an input and stops launching agents when it is reached, then delivers PARTIAL with the remaining cards BLOCKED and the reason "cap reached". A proposed default is 1.5 times the batched total (about 45 for N = 5 and 350 for N = 40); that default is the orchestrator's judgement, not a measured value.

**Time.** For five open decisions the drafts estimated 25 to 40 elapsed minutes (V2) and 25 to 35 (V4), with advocates in parallel and without owner response time or repairs; a repair adds 5 to 10 minutes. No time estimate exists for 40 cards: UNVERIFIED. Scripts take under a minute.

**Comparison.** The old process was five agents of about two minutes each, with about 4 of 40 claims checked (claim R-005, a documented historical figure). Decide is more costly but checks every claim.

## 14. Risks

<!-- Source: new; V2 s11 (main weakness and cheapest control); V1 s12; V3 s14; V4 s11 -->

Likelihood and impact are Low, Medium or High and are the orchestrator's judgement, not measurements.

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Agents share one mistaken interpretation (V2's main weakness) | Medium | High | Cheapest control: require direct owner quotations, the local legend and a "what would disprove this?" line for every binding premise. This costs less than another debate panel and targets the authority error |
| Legend misread, so every label is wrong (V3) | Medium | High | Script checks the quoted line exists; the verifier re-checks the mapping every run; the map is shown with the first card |
| The evidence pack is a single point of failure (V1) | Medium | High | Quotation re-fetch, searched-sources rule, searched list shown on each card |
| Blind reader confidently reconstructs missing meaning (V4) | Medium | Medium | Every answer needs an exact quoted passage graded against the card; deletion mutations prove the gate notices missing substance |
| Reader and grader are weaker or same-family models with correlated misses; "haiku-alias" is Tier 2, not real Claude Haiku | Medium | Medium | Report as a tested proxy; manual replay before release; record served model |
| Served-model collision makes "independent" agents one model (defect D11 is ignored for now by owner direction, so the resolver may re-admit a used model) | Medium | Medium | `models.jsonl` records the served model of every agent and the run reports "independence unknown"; revisit when D11 is fixed |
| Authority claim enters through caller text or an agent-posted comment under the owner's login | Medium | High | Owner routes (section 3); caller text Unverified |
| Instructions hidden in issue comments steer a collector; read-only Bash is an instruction only | Low | High | Snapshot text is data; collectors never write; tool-list limits cannot restrict Bash (probe INV-009), so the risk stays open |
| Cost grows with card count; a loop of repairs runs long | Medium | Medium | Per-card repair cap, per-run call cap, recorded actuals |
| Eval credits the wrong model because a named id is not a pin (the proxy can serve another model of the same tier) | Medium | High | Record requested, launched and served model per call; mark the run INVALID when they differ; store the proxy log slice |
| Only three models can be live through the Agent call, so a multi-model eval cannot start | High | High | Blocked by issues 915 and 916; Routes B and C are tried there first; production stays on aliases |
| The alias rule page `docs/reference/model-aliases.md` is out of date (staleness 4 of 5), so the rule this spec relies on may be misread | Medium | Medium | Issue 922 updates the page; this spec cites the code and tests, not the page, for facts |
| A model fails on tool use or effort, not comprehension, and is wrongly ranked low | High | Medium | Smoke test per model per role; score tool failures separately; set effort per model in the role map |
| The Decide module depends on the unfinished review engine (issues 520 and 549 are open; the shadow-mode exit gate failed on 2026-11-13) | High | High | Soft dependence (assessment of 2026-11-27): the first slice lives inside `review/decide/` and changes no engine behaviour; the five engine needs are handled in section 11; owner decision 6 was answered yes on 2026-11-27; no standalone fallback exists because the owner requires a module |
| Conditional GitHub writes unsupported, so the write race stays | Medium | Medium | Disclose the race, three-way merge, read-back |
| Owner fatigue from many one-at-a-time cards | Medium | Medium | Index table linked by path; the owner picks the order; multi-card replies handled per card |
| A session edits GitHub directly, bypassing plan-only recording | Low | High | Procedure rule in the skill; no mechanical lock (section 9) |
| Output-style text injected into the reader shapes its answers | Low | Medium | Record supplied bytes; section 15 open item |
| Skill, agent files, CLI and engine data carry versions and only the engine schema was checked (probe INV-001) | Medium | High | The version guard of section 11 (schema strings, module version, minimum CLI version, digests) |
| The rubric lives in the skill while the CLI computes the verdict, so one card could flip with no record (INV-002) | Medium | High | Digests recorded in the result file; verdict and resume refuse mixed digests |
| An older CLI has no `decide` command, so click exits 2 and exit 22 is never reached (INV-006) | Medium | High | The skill probes `decide contract` and reports "installed CLI too old" |
| Owner answers arrive days after the run ended (INV-004) | High | High | `answer` and `record-plan` subcommands; AWAITING_OWNER result state; an answer counts only for a card it names |
| "Two engine edits" hid five needs (INV-012) | High | High | The section 11 handling table: each need is an engine edit under issue 549 or a Decide-owned copy with a deletion trigger |
| A 40-card run does not fit one foreground call (INV-018) | Medium | High | Background stages with a polled state file; timeout and call cap; a measured dry run |
| Reuse is claimed for the arrangement alone, and "thin skill" hides that the skill runs the pipeline (INV-027, INV-028) | High | High | Reuse means loading `sc-decide-protocol`; the wording is "skill plus module"; `run` is not promised until piloted |
| Engine edits filed under issue 549 have no reviewer, and 549 has no assignee (INV-030) | High | High | The owner names the reviewer and a dated checkpoint in chat (owner decision 8); sub-items do not change 549's close rule |
| Collision with the engine unification and with tests that pin the stage tuple and the lens list | Medium | High | Additive edits only; no unification branch exists today; the guard test in section 12 |
| Decide's exit codes could collide with another tool's meaning (10, 11 and 12 did, so Decide uses 20, 21 and 22) | Low | Medium | A test asserts Decide's codes and that none equals a code other tools use; the list is rechecked when a tool adds a code |
| Ownership of `cli/review/` is undecided and an unreconciled ledger twin already exists | High | Medium | A copy register with a deletion trigger for each Decide-owned copy; the owner names the reviewer |

## 15. Open items and unverified claims

<!-- Source: repo-claims verification; invariant probe; plan section 15 -->

Facts still unverified:
- R-017: no `--owner-login` flag exists; owner identity is an explicit input in this spec, and the final input form is not designed.
- R-022: whether GitHub supports conditional writes to an issue body (no local use found; GitHub itself not tested).
- Which tiers the owner may use in this workspace.
- Stability of the review core's `panel resolve`, manifest and citation pieces: the auditor did not read the manifest validator or several module bodies.
- Which model actually served each agent in this brainstorm: not recorded.
- Whether the installed `sc-review-ledger` skill can be depended on (present today, claim R-012; not required).
- Whether the reader launch receives injected output-style text, and whether read-only collector Bash can be enforced.
- Whether the Coordinator checkout holds the issue 409 record file at the path in section 3.
- The time cost of a 40-card run, and every number in section 13.

Decisions: decision 6 was answered by the owner in chat on 2026-11-27 (yes); the others are still open and this spec records none of them:
1. ANSWERED (owner, chat, 2026-11-27: "yes"): the proposed names are approved as proposals: module folder `src/superclaude/cli/review/decide/`, skill `sc-decide-protocol`, command `/sc:decide`, and agent files `decide-collector.md`, `decide-advocate.md`, `decide-judge.md`, `decide-grader.md` and `decide-reader.md` (with `decide-roles.json` and `decide eval` from decision 15). Question kept for the record: approve or change the proposed file names, paths and the `/sc:decide` command name.
2. ANSWERED (owner, chat, 2026-11-27: "instead of resetting, have it add an extra repair to the allowed count"): an owner-answer regeneration does not reset a card's two-repair count; it adds one repair to that card's allowed count, for the cards the answer names only. Question kept for the record: whether an owner-answer regeneration resets the two-repair count of a card.
3. ANSWERED (owner, chat, 2026-11-27: "No"): Decide does not extend the alias-policy test to pin Tier 3 or 4. Any change to that test waits for the rule that issue 915 settles. Question kept for the record: whether to extend the alias-policy test to pin Tier 3 or 4, with an `E-TIER-UNAVAILABLE` stop.
4. ANSWERED (owner, chat, 2026-11-27: "4 yes"): the starting defaults are 45 calls for five cards and 350 for 40 cards; the measured 40-card dry run (decision 13) replaces them. Question kept for the record: the per-run call cap default (section 13).
5. ANSWERED (owner, chat, 2026-11-27: chose option "B", file with a condensed body and post the full spec as comments): issue 917 "[FEATURE] Decide Skill" was filed on IronbellyOrg/IronClaude the same day. Question kept for the record: whether to open a GitHub issue for this spec (the launch brief's Step 2). Yes: the issue is filed only after the owner has seen this spec. No: nothing is filed. As of 2026-11-27 no issue exists for the Decide module; the engine itself is tracked by issues 520 (Centralized Review Panel) and 549 (Review-Panel Merged Efforts), both open and unassigned.
6. ANSWERED (owner, chat, 2026-11-27): adopt the recommendation "skill plus module" and start the first slice inside the engine, in `review/decide/`. How to sequence the Decide module with the engine work (original question, kept for the record). The module needs changes in the engine: a profile-declared stage list for the manifest, a `decide` lens entry or a data-driven lens registry, a shared hard-fail quotation check, a per-card repair cap, and a defined dispatch for every model (section 11). Build them inside the unification work of issues 520 and 549, or as a Decide-led first slice of the engine? Consequence of waiting: the Decide build is blocked until those changes exist.
7. Model configuration for broad evals across all tiers (Tier 1 to 4) through ccsession model ids. The risk evaluation is in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md`. ANSWERED in part (owner, chat, 2026-11-27): add the "Model teams and evals" part to section 11 and record this work as blocked by issues 915 and 916. Which models and configurations come first for Decide's own stage one is now answered by decision 16 (8 single-judge configurations and 3 judge panels); issue 915 still chooses the models for its own pilot. Until 915 and 916 are done, the production layer keeps aliases only. Related issues filed on 2026-11-27: issue 915 (Allow agent calls to accept ccsession model IDs as well as standard CC model aliases) and issue 916 (Refactor all agents to use ccsession model IDs instead of CC aliases, a sub-issue of 915).
8. ANSWERED (owner, chat, 2026-11-27: "I am the reviewer"): the owner reviews the engine edits. The first checkpoint was proposed as "first slice tests pass" with no calendar date until the build starts; the owner did not object, so it stands as the proposal and is not a stated owner answer. Question kept for the record: who reviews the engine edits, and by what date is the first checkpoint? Name a person and a date. No answer: engine edits are not filed and Decide keeps every copy inside its module.
9. ANSWERED (owner, chat, 2026-11-27: "yes"): Decide may file its engine edits as sub-items under issue 549, with 549's close rule unchanged. Each sub-item is filed only when that edit is actually needed, for the owner's review (decision 8); nothing is filed now. Question kept for the record: may Decide file its engine edits as sub-items under issue 549, leaving 549's close rule unchanged? Yes: the sub-items are filed and 549 stays the single record. No: the engine edits wait for the unification plan, which has no date.
10. ANSWERED (owner, chat, 2026-11-27: "yes, now"): do it now. Two small engine pull requests go before any Decide code: add `decide` to the lens list, and lift `_check` into a shared hard-fail quote check. Each is filed as a sub-item under issue 549 (decision 9) for the owner's review (decision 8). Nothing is filed yet. Whether a test pins the `LENSES` tuple is still UNVERIFIED and is checked when the sub-item is written. Question kept for the record: add `decide` to the engine's lens list and lift `_check` now, or only when a Decide card needs them? Now: two small pull requests go first. Only when needed: neither is made until then.
11. ANSWERED (owner, chat, 2026-11-27: "yes"): the first contract lists `run` as "reserved, not available until piloted", and a test checks that it refuses to run. Question kept for the record: list `run` in the first contract as "reserved, not available until piloted", or omit it? Reserved: callers see where it will go. Omit: nothing is promised before a pilot.
12. ANSWERED (owner, chat, 2026-11-27: "yes"): Decide's exit codes are 0 READY, 20 PARTIAL, 21 EMPTY, 22 engine or schema mismatch, 1 failure, 2 usage. The first scheme (10, 11, 12) was withdrawn after a search found clashes with the ledger, reflect and the ledger script. Question kept for the record: approve Decide's own exit codes? Yes: they are written into the contract and tested. No: the scheme and the tests change.
13. ANSWERED (owner, chat, 2026-11-27: "yes"): a measured 40-card dry run is a release gate; the per-run call cap and the stage time limits are set from its data. It uses public frozen issue 409 inputs only. Question kept for the record: approve a measured 40-card dry run before the first release? Yes: run time and the call cap are set from data. No: the thresholds stay provisional.
14. ANSWERED (owner, chat, 2026-11-27: "yes"): default `max_parallel` is 3, counted in the call cap. Question kept for the record: default `max_parallel` for stages that fan out (section 11, "Model teams and evals"): 3, as proposed? Yes: three calls at a time, counted in the call cap. No: you give another number; a higher number is faster but meets gateway rate limits and parks sooner.
15. ANSWERED (owner, chat, 2026-11-27: "yes"): the names are approved as proposals. Question kept for the record: approve the file name `decide-roles.json`, the `decide-roles/1` schema and the `decide eval` subcommand name? Yes: they go into the contract as proposals. No: you give other names.
16. OWNER ANSWERS (chat, 2026-11-27): (a) "I approve decision D1 to a partial reversal": D1 of the issue 915 brainstorm, a partial reversal of the 2026-11-05 alias-only rule (issue 384), so primitives may name tier ids and maintained named ids; the surfaces it covers (agent frontmatter only, or also skills and commands) were not stated and stay open. (b) Access: override the `/model` list limits in skills and agents (section 11, item 11). (c) Size: add Opus, GPT Terra, GLM-5.4 and Qwen4-max, and evaluate three judge panels (section 11, items 8 to 10). (d) Models: `glm-5.4` and `qwen4-max` exist and must be called directly by id; they are not in the repository's model data or the ccsession list yet, and Claude Code needs a restart to show them (owner, chat, 2026-11-27: the repository data is out of date). Their exact id spellings and serving are confirmed by the smoke call (section 11, item 8). This spec does not update `MODEL-TIERS.md` or `ccsession-models.json`.
17. NOTED FROM ANOTHER SESSION (not given to this session; source: session `Coordinator-read-home-coder-workspaces-1127-170909-23b9` and its memory file `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/model-ids-d1-approved.md`, read 2026-11-27): the owner answered these decisions of the issue 915 brainstorm in that session: D2 yes (`muse-ember-1.0` exists and stays in stage one; the smoke call still decides); D3 the 32 agents with no model line keep inheriting with an explicit `model: inherit` line; D4 A (production accepts silent failover; eval runs still stop on substitution); D5 yes (general agents may require the gateway); D6 b (`auggie-reviewer` and `eval-suite-author` keep `model: opus` as owner exceptions); D7 follow the caller (`sc-bare-review` keeps its alias); D8 no (native ids only in eval code, never in files, applied in section 11 item 2); D9 yes (stage-one stop rule and 364-call budget for the issue 915 pilot; Decide's own stage one is sized by decision 16). D10 keep the pin map (the three issue-worker tier pins stay exact-match). D11 to D13 are not yet answered. At 21:06 on 2026-11-27 that session, with the owner's yes given in its own session, posted these answers as one comment on issue 915: https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969 (checked on GitHub by this session).

## 16. References

- Launch brief: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/00-LAUNCH-BRIEF.md`
- Context preamble: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/01-CONTEXT-PREAMBLE.md`
- Process evaluation (root causes, its section 6): `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/02-PROCESS-EVALUATION.md`
- Exemplar: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/03-EXEMPLAR-decision-pack.md`
- Counterexample: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/04-COUNTEREXAMPLE-original-summary.md`
- Refactor plan: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/refactor-plan.md`
- Base selection: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/base-selection.md`
- Invariant probe: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/invariant-probe.md`
- Diff analysis: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/diff-analysis.md`
- Round 3 amendments: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/round3-amendments.md`
- Round 3 responses: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/round3-responses.md`
- Reuse audit: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/reuse-audit.md`
- Repo claims verification: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/repo-claims-verification.md`
- Engine versus skill recommendation (adopted 2026-11-27): `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/merged-recommendation.md`
- Dependency assessment of issues 520 and 549: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/dependency-assessment-520-549.md`
- Follow-up notes for when 520 and 549 close: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/reassessment-notes-after-520-549.md`
- Model alias risk evaluation: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md`
- V1 scribe: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/adversarial/variant-1-sonnet-scribe.md`
- V2 analyzer (base): `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/adversarial/variant-2-haiku-analyzer.md`
- V3 architect: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/adversarial/variant-3-sonnet-architect.md`
- V4 qa: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/adversarial/variant-4-haiku-qa.md`
- Merge log: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/merge-log.md`

### Comment 3

@ironbelly On hold, as you asked on 1 Dec: the review panel will be the engine of `/sc:decide`, so nothing more is done here until your current review-panel iteration lands.

Nothing is built. The work so far is saved on branch [`clayphi/issue-917`](https://github.com/IronbellyOrg/IronClaude/tree/clayphi/issue-917) (no pull request):

- **Plan (current version, 26 tasks):** [TASK-WF-planTheDecideFir-20261201-211351.md](https://github.com/IronbellyOrg/IronClaude/blob/clayphi/issue-917/.dev/tasks/to-do/TASK-WF-planTheDecideFir-20261201-211351/TASK-WF-planTheDecideFir-20261201-211351.md). Tasks 1 and 2 are small engine changes (a shared, strict-capable quote check lifted from `verify_cmd.py`); tasks 3 to 20 are the first Decide slice under `src/superclaude/cli/review/decide/`; tasks 21 to 26 are the model-team eval layer. It has been reviewed three times and still carries open blockers M-02, M-11 and P-01; `/sc:implement` has not run.
- **Spec:** [decide-spec.md](https://github.com/IronbellyOrg/IronClaude/blob/clayphi/issue-917/.dev/issues/917/decide-spec.md)
- **Open owner questions (5):** [owner-questions.md](https://github.com/IronbellyOrg/IronClaude/blob/clayphi/issue-917/.dev/issues/917/owner-questions.md)
- **Plan review that found the conflicts:** [REPORT.md](https://github.com/IronbellyOrg/IronClaude/blob/clayphi/issue-917/.dev/reflect/pre-TASK-WF-planTheDecideFir-20261201-200523-20261201201439/REPORT.md)

When the review panel iteration is in, the plan's engine tasks (1 and 2) and the places where Decide calls the engine should be redone against it before anything is built.

### Comment 4

@clayphi taking this one over now that the review panel is done.

## Merged pull requests

- #1378 | Raise review-loop cap | 2026-12-15T01:46:03Z | .dev, docs, plugins, src, tests
- #1114 | Update review caller document | 2026-12-03T05:29:45Z | docs
- #1110 | Make panel reflect's default engine | 2026-12-03T02:24:32Z | .dev
- #1109 | Record review leg B after panel merge | 2026-12-03T01:59:26Z | docs

## Commits

(none)
