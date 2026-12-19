# Debate transcript (run inline by one agent; no second agent took part)

Rule followed: each side's best case is written first, then its critique.

## Round 1: steelman
- A's best case for B: B is the only variant that cannot break a chain, and its tests are needed by every other variant.
- A's best case for C: C attacks the two biggest measured wastes, duplicates and carriers that never use Skill (96.9 percent of listing-carrying subagents).
- B's best case for A: A is the only variant that saves anything immediately on the whole listing; one reversible key, no repo edit.
- B's best case for C: the subagent change reaches 1.13 of the 1.85 percent that subagents pay.
- C's best case for A: lowering the cap is what the docs say to do when listing cost is too high; names stay.
- C's best case for B: B makes C's later edits testable.

## Round 2: critique
- On B: it saves about 0. The cap binds in nearly every session (Claude median 30,025 of at most 30,099), so shorter text is refilled by other descriptions. Accepted as a base, not as the answer.
- On C (protocol pointer lines): the saving in the listing is about 0 for the same reason, and trigger text is lost for troubleshoot, recommend, reflect, task-builder. Rejected as written.
- On C (subagents): evidence is strong (215 of 6,884 ever call Skill) but 3,870 of the 6,884 are general-purpose, which no repo file controls; custom agents that do call Skill (debate-orchestrator 7, rf-task-researcher 5, quality-engineer 3, rf-qa 2) must keep it. Accepted for a named list only.
- On C (BMad name-only): BMad is already name-only in practice (the harness drops its descriptions); saving about 0.15 percent; bmad skills may chain through the Skill tool. Deferred to the owner.
- On A: the harness decides which descriptions survive; a 400-character cut chops trigger text at the end. Fix: do B's rewrite first so trigger text comes first. The fraction-to-characters mapping is unverified; test on one worktree first.

## Round 3: rejected idea, raised by the risk persona
`disable-model-invocation: true` or `user-invocable-only` on protocols or commands would remove the whole text. Docs: Claude then cannot invoke the skill on its own, and a hidden skill invoked by full name returns the `skillOverrides` error. Commands and workers call protocols and other commands through the Skill tool, so this breaks the ABSOLUTE RULE. All three personas agree: rejected.

## Scores (weights: risk 0.4, saving 0.3, reversibility 0.15, evidence 0.15; 1 to 5)
| variant | risk | saving | reversibility | evidence | weighted |
|---|---|---|---|---|---|
| A cap budget | 3 | 5 | 5 | 3 | 3.9 |
| B prove then trim | 5 | 1 | 4 | 5 | 3.65 |
| C duplicates and carriers | 2 | 3 | 3 | 4 | 2.75 |
