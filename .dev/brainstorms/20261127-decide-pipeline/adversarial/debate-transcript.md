# Adversarial debate transcript (index)

The full text of each round is in `debate/`; this file is the assembled index and the metadata the adversarial protocol requires.

## Metadata
- Depth: deep. Rounds completed: 3 (Round 1 parallel statements, Round 2 sequential rebuttals, Round 2.5 invariant probe, Round 3 final arguments on amendments).
- Advocates: 4 (V1 sonnet-alias scribe, V2 haiku-alias analyzer, V3 sonnet-alias architect, V4 haiku-alias qa). Note: "sonnet-alias" and "haiku-alias" mean Tier 1b and Tier 2 in this workspace (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/reference/model-aliases.md`); the served models were not recorded (UNVERIFIED).
- Convergence: Round 1 0.51 (37 of 73 voted points at 3-of-4 agreement); after Round 2 72 of 73 (0.99; 0.84 counting 13 structural rows that were not voted); after Round 3 all 9 amendments agreed (ACCEPT or QUALIFY, no REJECT): 81 of 82 = 0.99. Threshold 0.75.
- Taxonomy coverage: diff analysis tags L1 10, L2 35, L3 78; contradiction and content points were voted across all three levels.
- Invariant probe: 26 rows, 6 HIGH all UNADDRESSED at Round 2.5; closed by amendments 1 to 6 and accepted in Round 3 (convergence gate released). Verified present in the merged spec (section 10 rows 8 to 13).

## Files
- Round 1: `debate/round1-advocate-1.md` to `round1-advocate-4.md` (advocates 2 and 4 saved by the orchestrator from inline returns; their prose is condensed, tables verbatim).
- Round 2: `debate/round2-rebuttals.md`. Round 3: `debate/round3-amendments.md`, `debate/round3-responses.md`.
- Evidence: `debate/repo-claims-verification.md` (18 verified, 6 false, 1 unverifiable), `debate/reuse-audit.md`, `invariant-probe.md`.

## Scoring matrix (points a variant plurality-won across 55 votes, after Round 2)
Synthesis 35, V4 13, V2 7, V1 0, V3 0 (Round 1 plurality: synthesis 24, V4 15, V2 7, V3 7, V1 2).

## Convergence assessment
Status: CONVERGED. Unresolved points: A-010 (conditional GitHub writes) was split 2-2 in Round 2 and resolved in Round 3 as "disclose the race and read back". Residual items settled in the refactor plan: OWNER-label routes, "160 calls" as a baseline, scope of "other cards", independence wording.
