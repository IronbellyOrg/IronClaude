# Socratic dialogue (self-answered; no question went to Clay)

Run: `/sc:brainstorm` standard depth, domain `architecture`, strategy `systematic`, not interactive. Shared-context rule 8 forbids
questions to Clay, so each question below is answered from the briefs and the closed designs. Where the answer is a guess it says so.
Facts are in `enrichment/design-facts.md` (F-numbers).

## Batch 1: clarify

1. What hurts today? Four phases, three designs written as separate commands (F2, F3, F4), and the first phase has no owner at all (F1). Clay
   asks whether one wrapper would be better than four commands. Nothing is broken yet: none of the commands is built (F7).
2. Scope of change? Packaging only: how many commands and skills, what each is called, who calls whom. Not the content of any phase.
3. What constrains it most? Smallest design, no over-engineering (shared context 3.1), size ceilings (F8), the owner must act at every phase
   boundary (F5, F9), and every stop resumes by running the same command again (brief 5, "Facts to weigh").
4. Who maintains it? One owner (Clay) who is also the only approver (F9). So a design the owner must hold in their head wins over a clever one.
5. Migration tolerance? Nothing built, so the cheap time to repackage is now; but three designs are closed and cross-reference each other (C1 to C3),
   so every rename or merge is an edit to each of them.

## Batch 2: validate

6. Existing patterns? Modes inside one command exist where the modes share one core (`/sc:issue --claim|--create`, `/sc:cli-eval create|run`);
   separate commands with a file-path or `next:` handoff exist where phases differ in lifetime and risk (`/sc:workflow` then `/sc:implement`);
   a flag ordinal exists for how far one run goes (`/sc:pr-submit --monitor 0..3`). The enrichment file confirms or corrects this.
7. Does a phase end by itself and start the next? No. Prep ends at a hand merge by the owner; testing starts only when the owner says "promote now"
   (RT 2); testing ends at the owner's go or no-go; release needs a typed go and two hand merges; post-release is the one phase that could start
   without a new decision (RL 2 wave 6: "The skill does not run post-release"). So every boundary but the last is an owner act.
8. Operational impact of nesting? One session would hold prep, a 7 to 15 hour test run with helper agents, and the release. A machine restart killed
   all workers on 9 Dec (brief 5). A rerun re-derives state from GitHub in every design (RT 2, RL 7), so resume works either way; what nesting adds
   is context size and a router that knows four phases' states.
9. Rollback? Each phase is its own rollback unit (RT D3.6 drop a candidate; RL 13 abort by phase). A wrapper adds no rollback; a mode flag adds a
   wrong-mode risk (typing the permanent-tag mode when the test mode was meant).
10. What would a reviewer say is the riskiest part? Rewriting two closed designs and three open issues to get a packaging that saves the owner
    about three typed commands per release.

## Answers that stay open (carried to the seed brief)
- Where does prep live: new skill, a section of the page, or a mode of a neighbour? (Guess: depends on how much of prep must be deterministic.)
- Is a read-only "where is this release" view wanted? (Guess: no; each command's own `state` already answers.)
