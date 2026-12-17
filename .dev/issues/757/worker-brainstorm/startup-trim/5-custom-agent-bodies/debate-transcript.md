# Debate (run inline by one agent; no sub-agents, no blind scoring by independent judges; this is weaker than a real adversarial run and is recorded as such)

## Steelman before critique
- P1 steelman: it is the only proposal that attacks the real mass (rf-qa-qualitative is 41K tokens median, 0.376 percent of the bill alone). A phase document needs only its own phase. Load-on-demand is how skills already work.
- P2 steelman: the cheapest, most reversible change; the memory block is harness text, not our gate text; evidence (0 writes in 12,757 transcripts for these types) shows the feature is dead for them.
- P3 steelman: the orchestrator section is addressed to someone else; the agent pays 5K tokens for rules it is told are "not your job". One authoritative copy is also better for drift.

## Critique
- P1: a skipped Read silently removes a whole phase checklist (worst case: a gate passes with fewer checks). Detection needs new machinery in every orchestrator. The "NO check may be marked N/A" rules rely on the text being in context. Violates the risk-first rule at the gate that matters most. Also rewrites many byte-pinned tests.
- P2: saves least on the biggest agents (4.8K of 41K tokens); does nothing for reflect-reviewer, calibrator, evidence-validator (they have no `memory:`).
- P3: the four-site redundancy was added on purpose (tests say "pin R-122"); a stub could drop the contract from the place a spawned orchestrator reads it. Whether any orchestrator reads the agent file is UNVERIFIED.

## Scores (1-5, weight in brackets; higher is better)
| Criterion | P1 | P2 | P3 |
|---|---|---|---|
| Gate-quality risk [0.40] (5 = none) | 1 | 5 | 3 |
| Reversibility [0.15] | 3 | 5 | 4 |
| Testability of "no regression" [0.15] | 2 | 5 | 3 |
| Saving [0.20] | 5 | 2 | 2 |
| Effort [0.10] | 1 | 5 | 3 |
| Weighted | 2.35 | 4.55 | 2.95 |

## Merge
P2 is the recommendation (Phase 1). P3 becomes an optional Phase 2 behind an owner decision and a verified "no reader of the agent-file copy" check. P1 is rejected for gate agents (it could be reconsidered for non-gate agents only). New items found during the debate and kept out of the body work because they are larger and belong to other parts: tools allowlists for 1,443 custom sessions that carry the Artifact tools (0.60 percent), removing `Skill` from leaf rf agents (0.35 percent), `omitClaudeMd` for read-only gate agents (0.53 percent, risky).
