# Description given to /sc:issue --create

Decide Skill

## Problem

On 2026-11-27 a coordinator session reviewed the ten "alignment decisions" of issue 409 (the terminal dashboard for orchestration) and gave the owner a first summary. The owner's verdict on it was that it was "absolutely f***ing useless" (the expletive is masked here). The summary listed conclusions with unexplained codes (Q17, Q9, "item 9"), showed one option per decision, bundled five decisions into one yes or no, and wrongly called two agent-accepted defaults owner decisions. A usable pack (five decision cards) appeared only after two corrective prompts from the owner. We need a repeatable pipeline, Decide, that produces a pack a person who has not seen the work can decide from alone, the first time.

The two files that define the target and the failure (local files in the Coordinator worktree):
- Target (exemplar): `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/03-EXEMPLAR-decision-pack.md`
- Failure (counterexample): `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/04-COUNTEREXAMPLE-original-summary.md`

## Context (condensed)

IronClaude lets AI coding sessions work on many GitHub issues across many git worktrees while one person stays on top of everything. The coordinator is a Claude session a person opens; it supervises workers and keeps a decision ledger. The review of issue 409's decisions used an evidence pack, five single-agent debates and an edit of the public issue. Authority vocabulary matters: an "owner answer, ruling or direction" is the owner speaking; an "agent-accepted default" (the decision record's word ACCEPTED) is a debated recommendation accepted for the agent, reversible and not an owner answer; "agent triage", "inference" and "unverified" are weaker. Only owner labels may be reported as decided. Background: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/01-CONTEXT-PREAMBLE.md`.

## Root causes (from the process evaluation)

1. No definition of done: nothing said "a person who has not seen this can decide from it alone".
2. No fixed output schema: the shape was chosen at the end under a chat length rule.
3. No authority vocabulary: agent defaults were reported as owner decisions.
4. Self-debate: one primed agent argued with itself; it was not adversarial.
5. No claim verification: about 4 of 40 agent claims were checked.
6. Edit before review: a public issue was edited before the owner saw the reasoning.
7. No sensitivity step: the "if X changes, which option wins" check came only because the owner asked.
Full evaluation: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/02-PROCESS-EVALUATION.md`.

## Proposal in short (the full spec is in the two comments below)

Decide is a skill plus a module of the review engine. The checks live in the engine as a `decide` module (`src/superclaude/cli/review/decide/`, proposed), reached as `superclaude review decide ...`. A skill, `sc-decide-protocol`, started by the command `/sc:decide`, runs the whole pipeline (the agent stages need a session) and calls those checks. The owner chose this on 2026-11-27 after a structured debate of "inside the engine" against "a skill that integrates the engine". It is not a thin skill and not yet the `sweep` pattern, because the engine's review commands cannot start agents today.

- **Definition of done.** A card is done only when a script gate passes (structure, labels, coverage) and an independent semantic gate passes: a blind reader agent with no tools restates the card from its bytes alone, and a separate grader marks nine questions PASS. Passing means a stranger can decide; it does not mean the owner accepted the recommendation.
- **Card schema.** One JSON source per decision, rendered by script into a durable pack and a chat view. Each card: the choice and why now, every option with benefit, cost and reversibility (always including "do nothing" and "ask the owner"), the pick with qualitative confidence and its basis, validation counts, effects on named issues, flip conditions, and answer lines. One decision at a time in chat. Length is a soft target that never removes required content. Packs can be READY, PARTIAL (some cards BLOCKED after two repairs; dependents blocked too) or EMPTY.
- **Authority labels.** Seven labels; only owner labels count as decided. Each record's own legend is read per record, checked by a verifier and shown on the first card. An OWNER label needs an owner-typed source the caller marked, an owner-listed comment id, or a record row connected to owner-origin evidence; a login alone never counts (the coordinator edits issues under the owner's account).
- **Stages.** Evidence (read-only collector, quotes re-fetched by script), classification (decided, locked in, moved, open, with a dependency edge list), debate (a named defender per feasible option, anonymized objections, one rebuttal, a separate judge), verification (every checkable claim, including uncited ones, re-read by an independent agent; the checks that would have caught the mislabelled Q9 and Q17), sensitivity (run before the final claim check, combined conditions), recording (plan only; a separately authorized writer with backup, live re-read, three-way merge, read-back; the race is disclosed because conditional GitHub writes are unverified).
- **Contract.** Callers depend only on three versioned file formats (`decide-request/1`, `decide-card/1`, `decide-result/1`) and Decide's own exit codes (0 READY, 10 PARTIAL, 11 EMPTY, 12 engine or schema mismatch, 1 failure, 2 usage). A version guard runs first; an older CLI is detected and reported. Other skills reuse Decide by loading the skill; agents need Bash to call the CLI; a tools-free agent cannot.
- **Models.** Agent files use aliases only (`sonnet`, `haiku`); never Opus. In this workspace those aliases map to Tier 1b and Tier 2. Every run records requested, launched and served model. Broad evals across Tier 1 to 4 models are handled by the model-id issues below.
- **Test plan.** Replay of the exemplar (converted, not literal) and of the counterexample (must fail with named findings), forged-authority mutations, field deletion, owner-answer re-entry, a 40-card partial pack, served-model collision, 0, 1 and 40 decision boundaries, version skew, exit-code collision, a measured 40-card dry run.
- **Cost (estimates, unmeasured).** About 30 agent calls for five open cards and about 233 for 40; a per-run call cap stops runaway runs.
- **Dependency on the engine work.** Issues 520 and 549 are open, unassigned, with 0 of 14 acceptance boxes ticked, so Decide's dependence is soft. The first slice lives inside `review/decide/` with no engine behaviour change. Five engine needs (profile-declared stage list, a `decide` lens, a shared hard-fail quote check, a per-card repair cap, dispatch per named model) are each either an engine edit proposed as a sub-item under 549 or a Decide-owned copy with a recorded deletion trigger.

## Open decisions for the owner

The full list, each with what each answer does, is section 15 of the spec. The ones that block the start: who reviews engine edits and by what date; whether Decide may file engine edits as sub-items under issue 549; whether to add `decide` to the engine's lens list now or only when needed; whether to list `decide run` as reserved in the first contract; approval of the exit codes; approval of a measured 40-card dry run; and approval of the file names and the `/sc:decide` command name.

## Verification status

Nothing here is built. Every file, flag and path is a proposal. Facts about the repository were checked against code on 2026-11-27 (18 of 25 first-pass claims verified, 6 were proposed paths that do not exist yet, 1 could not be verified); the unverified items are listed in section 15 of the spec.

## Related

- Issue 409: the dashboard whose decisions prompted this.
- Issues 520 (Centralized Review Panel) and 549 (Review-Panel Merged Efforts): the engine unification Decide's module depends on softly.
- Issue 915 (Allow agent calls to accept ccsession model IDs as well as standard CC model aliases) and issue 916 (Refactor all agents to use ccsession model IDs instead of CC aliases): the model configuration for evals.
- Local files (Coordinator worktree, not yet committed): full spec `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md`; engine-versus-skill recommendation `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/merged-recommendation.md`; dependency assessment `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/dependency-assessment-520-549.md`; follow-up notes for when 520 and 549 close `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/reassessment-notes-after-520-549.md`; model alias risk evaluation `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md`.
