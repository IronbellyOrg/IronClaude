# Debate transcript (depth standard)

Full statements: round1-advocate-v1.md, round1-advocate-v2.md (parallel), round2-advocate-v1.md, then round2-advocate-v2.md (sequential). Probe: invariant-probe.md.
Deviation: the launch guard blocked messaging the round 1 advocates, so round 2 ran with fresh local subagents (allowed by the guard) that read the round 1 files.

## Per-point matrix (V1 = card 1, V2 = card 2)
| Point | Final grade | Agreed | Deciding evidence |
|---|---|---|---|
| A1 idle date from newest Dispatch | Medium (was Blocking) | yes | live rows stay; row_gone still wakes |
| A2 dead blocked/frozen rows drop | Medium (was Blocking) | yes | source allows "leave out"; removable never says yes |
| A3 failed idle read | Medium (was Blocking) | yes | no saved idle set; failing open hides nothing |
| A4 idle read on foreign row | Blocking (Safety) | yes | probes.py:2169 |
| A5 Monitor | Blocking (Decision) | yes | local logs show persistent:false only |
| A6 = Q1 cut transcript | Blocking (Decision) | yes | source "never"; plan cannot accept it for itself |
| A7 Orca helper workers | Note (was Blocking) | yes | "helpers" = helper logs; workers may not dispatch |
| A8 stopped kept copy | Medium | yes | classify.py:498-502 |
| A9 resumed margin | Medium | yes | V2 asked Blocking, conceded |
| A10 function name | Note | yes | commands.py:558 |
| Q2 closing note | Medium | yes | source.md:80 |
| Q3 engine guide | Medium (was Note) | yes | sweep-engine.md:66 |
| New: rows return as transcript rows | Medium | yes | V2 ran it |
| New: two more docs state 45 minutes | Medium | yes | commands.md:919, sweep.md:16 |
| New: COORD- prefix | Note | yes | scope.py:128-130 |
| New: resumed helper agent | Medium | yes | resume results carry resumedAgentId only |
| A-001 log suffices | not as stated | no (REJECT vs QUALIFY) | |
| A-002 "stopped" otherwise harmless | QUALIFY | yes | |
| A-003 Tasks 5-9 correct | no defect found | no (QUALIFY vs ACCEPT) | |

Convergence: 17 of 19 = 0.89 (threshold 0.80). Taxonomy levels L1, L2, L3 all covered.
Invariant gate: the probe rated two unaddressed items HIGH (P1, P2). The orchestrator checked both and graded them Medium in the merged verdict (each is a one-line wording fix in the plan); they stay listed in the return contract.
