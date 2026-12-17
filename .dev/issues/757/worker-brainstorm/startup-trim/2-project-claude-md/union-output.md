# Raw output of union_savings.py

Sessions used: 11,733 (main 2,134, subagent 9,599); total bill units 11,116 million.

## Standalone (each lever alone on the baseline)

| Lever | Sessions reached | Tokens per reached session p10 / median / p90 | Fleet mean tokens per session | Share of whole bill |
|---|---|---|---|---|
| S2.2 memory block off, 6 rf agents | 971 | 2,843 / 4,802 / 4,813 | 364 | 0.15% |
| S2.3a Artifact trio off, 20 agent files | 634 | 16,195 / 16,219 / 16,255 | 852 | 0.24% |
| S2.3b Skill + listing off, zero-call agents | 291 | 4,239 / 11,715 / 11,720 | 255 | 0.07% |
| S2.4 hook skips its policy copy (rank 4 opt 2) | 9,378 | 1,049 / 1,772 / 1,776 | 1,336 | 0.35% |
| Rank 2 stages 1+2 (project CLAUDE.md) | 8,450 | 2,158 / 3,510 / 3,652 | 2,360 | 0.78% |
| Rank 3 cap pilot (IronClaude checkouts only) | 6,287 | 1,430 / 4,414 / 4,423 | 2,018 | 0.74% |
| Rank 4 opt 3 (codegraph paragraph) | 11,663 | 153 / 258 / 259 | 234 | 0.08% |
| G1 Artifact switch, user level | 6,011 | 10,690 / 16,219 / 16,255 | 7,912 | 3.15% |
| G2 omitClaudeMd tier 1 | 805 | 9,773 / 16,757 / 17,778 | 1,034 | 0.17% |
| G2 omitClaudeMd tier 2 | 1,469 | 9,624 / 15,978 / 17,777 | 1,785 | 0.36% |
| G3 rf allowlist narrowing | 1,029 | 6,169 / 13,618 / 13,623 | 991 | 0.42% |
| Cap pilot, all projects (sensitivity) | 9,009 | 2,222 / 4,414 / 4,423 | 2,844 | 1.07% |
| **Sum of standalone (overcounts)** | | | **21,985** | **7.57%** |

## SAFE SET, sequential (no double counting)

| Lever | Sessions reached | Tokens per reached session p10 / median / p90 | Fleet mean tokens per session | Share of whole bill |
|---|---|---|---|---|
| S2.2 memory block off, 6 rf agents | 971 | 2,843 / 4,802 / 4,813 | 364 | 0.15% |
| S2.3a Artifact trio off, 20 agent files | 634 | 16,195 / 16,219 / 16,255 | 852 | 0.24% |
| S2.3b Skill + listing off, zero-call agents | 291 | 4,239 / 11,715 / 11,720 | 255 | 0.07% |
| S2.4 hook skips its policy copy (rank 4 opt 2) | 9,378 | 1,049 / 1,772 / 1,776 | 1,336 | 0.35% |
| Rank 2 stages 1+2 (project CLAUDE.md) | 8,450 | 2,158 / 3,510 / 3,652 | 2,360 | 0.78% |
| Rank 3 cap pilot (IronClaude checkouts only) | 6,030 | 1,430 / 4,414 / 4,423 | 1,933 | 0.72% |
| Rank 4 opt 3 (codegraph paragraph) | 11,663 | 153 / 258 / 259 | 234 | 0.08% |
| **Union (sum of the sequential increments)** | | | **7,335** | **2.38%** |

## GATED SET, sequential on top of the SAFE SET (hook copy kept for omitClaudeMd agents)

| Lever | Sessions reached | Tokens per reached session p10 / median / p90 | Fleet mean tokens per session | Share of whole bill |
|---|---|---|---|---|
| S2.2 memory block off, 6 rf agents | 971 | 2,843 / 4,802 / 4,813 | 364 | 0.15% |
| S2.3a Artifact trio off, 20 agent files | 634 | 16,195 / 16,219 / 16,255 | 852 | 0.24% |
| S2.3b Skill + listing off, zero-call agents | 291 | 4,239 / 11,715 / 11,720 | 255 | 0.07% |
| S2.4 hook skips its policy copy (rank 4 opt 2) | 7,131 | 1,049 / 1,772 / 1,776 | 1,013 | 0.28% |
| Rank 2 stages 1+2 (project CLAUDE.md) | 8,450 | 2,158 / 3,510 / 3,652 | 2,360 | 0.78% |
| Rank 3 cap pilot (IronClaude checkouts only) | 6,030 | 1,430 / 4,414 / 4,423 | 1,933 | 0.72% |
| Rank 4 opt 3 (codegraph paragraph) | 11,663 | 153 / 258 / 259 | 234 | 0.08% |
| G1 Artifact switch, user level | 5,377 | 9,774 / 16,219 / 16,255 | 7,060 | 2.91% |
| G2 omitClaudeMd tier 1 | 805 | 8,597 / 12,996 / 13,880 | 826 | 0.14% |
| G2 omitClaudeMd tier 2 | 1,469 | 7,693 / 12,500 / 13,867 | 1,432 | 0.29% |
| G3 rf allowlist narrowing | 1,029 | 4,738 / 9,207 / 13,620 | 796 | 0.34% |
| **Union (sum of the sequential increments)** | | | **17,126** | **5.99%** |

GATED increment over SAFE: 3.61% of whole bill; SAFE 2.38%; GRAND 5.99%

## Reach and share by session kind (SAFE union and GRAND union)

- SAFE main: 2,134 sessions, mean 3,146 tokens per session, 0.58% of whole bill
- SAFE subagent: 9,599 sessions, mean 8,266 tokens per session, 1.80% of whole bill
- GRAND main: 2,134 sessions, mean 8,943 tokens per session, 2.11% of whole bill
- GRAND subagent: 9,599 sessions, mean 18,945 tokens per session, 3.88% of whole bill
