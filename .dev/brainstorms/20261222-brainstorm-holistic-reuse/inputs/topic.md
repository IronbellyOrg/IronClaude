## In plain words

Background: `/sc:brainstorm` (and the planning that follows it) should make agents look at what the project already has before they design something new, and should lean toward changing an existing system a little over building a new standalone one when that is the better answer. A session on 22 December 2026 showed what happens without that habit and what it looks like with it. This file is the brief for a brainstorm on how to change the brainstorm pipeline.

What each answer does: No answer needed. This file asks the brainstorm to produce prioritised requirements, not code.

Risks: The evidence for the gap is real but narrow (one case, plus the current protocol text). The brainstorm must not turn one case into a rule without an eval that proves the change helps and pays for itself.

Read first: `.dev/brainstorms/20261222-brainstorm-holistic-reuse/inputs/EVIDENCE.md` (the measured gap, the steering timeline in the person's own words, the current protocol's behaviour, the reusable parts, the candidate eval corpus).

---

# Topic: make `/sc:brainstorm` consistently holistic, and prove it pays

## The problem in one paragraph

A plan for a "complexity rating" feature knew about many consumers and issues, but it never compared "build a new standalone skill" with "extend the nearest existing system by a small change". It named none of the 17 Decide and evaluation-harness files that the later, better proposal reuses, and it scoped out "changing the Review Panel" because an earlier evaluation said the panel could not host the feature (four of five reasons never re-checked). Every one of the reuse ideas that fixed this (review engine as the host, Decide machinery, panel/spec-panel/reflect as models for several reviewers) came from a person typing a question, not from a pipeline step. The current `/sc:brainstorm` has the same gap: its codebase scan is a quick background summary, runs only for code, architecture or incident topics, never searches issues or earlier specs, never requires an "extend an existing system" design, and never checks the result for reuse.

## Requirements the brainstorm must answer (R1 to R10)

- **R1. Find siblings by behaviour.** Before designing, find existing code, commands, agents, hooks and systems that do a similar job, searching by what they do and not by the feature's name. The result is written into the seed brief and is not optional.
- **R2. Know the neighbourhood of issues.** Search open, closed and in-progress issues, pull requests, earlier specs and earlier brainstorm runs on the same area. Record duplicates, overlaps and blockers, using the screening that `/sc:issue --create` already has where it fits.
- **R3. Decide reuse, extend or build.** For each new component a design proposes, record a comparison of reuse as it is, extend an existing system by a small change, and build new. The extend option states the size of the change, who owns that system, what depends on it (blast radius) and whether old callers keep working. The debate must include at least one extend-an-existing-system design whenever the scan found a candidate. Agents should be encouraged to propose slight modifications of existing systems to fit the proposed spec.
- **R4. Re-check inherited rejections.** A past finding such as "system X cannot host this" is re-verified against today's code or marked UNVERIFIED in the output. It is never used silently to scope an option out.
- **R5. Take human steering in.** When a person names an alternative or points at an existing system, it becomes a required design in the debate and is traceable in the output.
- **R6. Verify the result.** After the merged requirements exist, an independent reuse check confirms that the reuse and integration claims are true and that nothing relevant that exists was ignored. The finding goes into the return contract.
- **R7. Evals that prove it (the person's words).** "The brainstorm should include evals that must prove, based on past specs(including the revised complexity engine proposal) that either included or lacked wholistic consideration, the updates result in the brainstorm pipeline consistently evaluating wholistic strategies and applying those work a positive roi, encouraging brainstorm agents to slightly modify the existing systems to accomodate or the proposed spec." The brainstorm must design these evals: a labelled corpus of past specs and brainstorm runs, old-pipeline versus new-pipeline arms, scoring that is frozen before any scored run, a replay of the original complexity topic without the human hints, measures of how consistently the new pipeline surfaces extend-existing options, and a definition of "positive return" that compares benefit with cost.
- **R8. Cost and time in the evals (the person's words).** "Those evals should include the token/time cost of the changes against their changes and improvements with /ponytail being invoked if the cost increases to perform a/b tests to try to simplify and achieve the same results". The brainstorm must specify what is measured (tokens, wall time, steps and agent runs per brainstorm, per arm), the rule that triggers a `/ponytail` simplification pass when cost rises beyond a frozen margin, how the A/B tests of simplified variants are run, and the rule for accepting a simpler variant (same result within the frozen noise margin, lower cost).
- **R9. Practise what it asks.** The proposed changes must themselves reuse existing parts (see section "Existing parts" in the evidence file) and be the smallest set of file changes that does the job. Small topics must not pay the full cost: define a light path and the rule for routing between light and full.
- **R10. Stay compatible.** Keep the stable return-contract fields (additive changes only), the `--dry-run` and `--unattended` behaviour, the flag set, and the rule that brainstorm writes requirements and not code.

## Questions the brainstorm must settle

1. Where does the reuse step live: an extension of the codebase scan in the first enrichment wave, a new wave, a requirement added to the seed brief and the adversarial brief, a shared rule for every command that generates specs (brainstorm, workflow, design, spec-panel), or a mix? Argue each from the evidence.
2. What is the smallest change that turns "awareness" into a recorded reuse-or-extend decision?
3. How is "slightly modify an existing system" bounded so it does not become licence to rewrite owners' systems? Name the limits (blast radius, owner, compatibility, size).
4. Which existing part does each step reuse (reuse auditor agent, issue screening, code graph tools, the Decide evaluation harness, the brainstorm eval workspace)?
5. How are the evals built from existing eval parts, who labels the corpus (independent raters, labels frozen before scoring), and what are the first three cases?
6. What do the cost measures and the `/ponytail` A/B loop look like in practice, with the trigger and acceptance rules written as numbers or as rules that can be frozen before scoring?
7. Anything in the current protocol that is wrong and found on the way (for example the deep-depth budget arithmetic in evidence section 5) is listed separately and not mixed into the reuse changes.

## Constraints

- Requirements only. No code, no edits to the protocol, no commit.
- Use the evidence file for facts about the session and the current protocol; label anything not verified as UNVERIFIED.
- Treat the BMad v7 analysis (running separately) as out of scope here; it will be added to the filed issue afterwards.
- Owner rules that apply to the evals: scorers, arms and cases are frozen before any scored run and a changed scorer means a rerun; independent blind raters set reference labels.

## Desired output

`merged-requirements.md` with: the prioritised list of changes (P0, P1, P2) each with the file or step it touches and the existing part it reuses; the decision on where the reuse step lives; the eval design (corpus, arms, scorers, replay test, ROI definition, cost measures, `/ponytail` loop); the light-versus-full routing rule; the risks; and what evidence would change the recommendation.
