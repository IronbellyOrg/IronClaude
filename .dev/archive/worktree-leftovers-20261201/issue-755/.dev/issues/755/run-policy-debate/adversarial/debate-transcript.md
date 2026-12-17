# Adversarial Debate Transcript (index)

The full statements are in the round files in this folder; this file records the metadata, scoring matrix and convergence.

## Metadata
- Depth: standard (Round 1, Round 2, Round 2.5 invariant probe; no Round 3)
- Rounds completed: 2 plus the probe
- Advocates: V1 sonnet:architect (one Run per project), V2 sonnet:analyzer (many Runs under rules)
- Convergence achieved: 15 of 18 points = 83% (threshold 80%)
- Focus areas: all
- Round files: `round-1-advocate-1.md`, `round-1-advocate-2.md`, `round-2-advocate-1.md`, `round-2-advocate-2.md`, `invariant-probe.md`

## Round 1 (summary of positions)
- V1: one Run removes the unbound-inbox failure; every reader (sweep, observer, closeout) is single-Run today.
- V2: separate Runs cap the blast radius of a stuck batch and give per-objective history; many Runs are observable by the sweep today.

## Round 2 (what moved)
- V1 conceded: the stuck-batch wording was too narrow (notes-write failure, unknown-type sender); the claim must narrow to the unbound-inbox class; rollover conflicted with its own rule; adopted V2's stray-Run detector and preconditions.
- V2 conceded: its central mitigation needs an untested second binding; the cap number was undefined; the "done mark" is not shown to exist; the unknown-type blocking claim was inference and was retracted. V2 now treats V1 as the default and itself as a gated extension.

## Scoring matrix (after Round 2)

| Point | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | Tie | 50% | Same sections |
| S-002 | Split (V1 55%, V2 52%) | unresolved | V2 wrote its second-Run conditions; V1 can add them |
| C-001 | V1 | 68-75% | All code works with one Run; V2 gated on untested binding and code changes |
| C-002 | V1 | 70-75% | Failure follows from the bound-Run limit |
| C-003 | Tie | 50% | Notes-write fault follows the coordinator across Runs |
| C-004 | V1 | 85-88% | `settle.sh:1128-1143` has no `--run` |
| C-005 | Split (V1 55%, tie) | unresolved | Neither has a close path |
| C-006 | V1 | 78-85% | Cost grows per Run |
| C-007 | V2 | 55% | V2's text has the stray-Run detector |
| X-001 | V1 | 70-72% | Needs a second binding that is UNVERIFIED |
| X-002 | Split (V1 58%, tie) | unresolved | Ids separate work; one-read post-mortem is a convenience |
| X-003 | Tie | 50% | Replay holds the batch; coordinator faults follow the coordinator |
| A-001 to A-006 | Agreed | both: QUALIFY (A-001, A-003, A-004, A-005, A-006), ACCEPT (A-002) | See round files |

## Convergence assessment
- Points resolved: 15 of 18; unresolved: S-002, C-005, X-002.
- Status: BLOCKED_BY_INVARIANTS. The score passes the threshold, but 6 HIGH-severity UNADDRESSED invariants remain (INV-001, INV-003, INV-007, INV-008, INV-022, INV-030). They are carried into the refactoring plan and the return contract.
