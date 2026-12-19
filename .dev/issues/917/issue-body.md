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

<!-- sc:issue:create template=issue-feature-simple -->
