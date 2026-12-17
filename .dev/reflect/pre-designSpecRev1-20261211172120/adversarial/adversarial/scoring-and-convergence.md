## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | Both | 60% | each layout communicates evidence; both advocates said so |
| S-002 | V2 | 70% | FAIL is directionally right; V1's "no blocking defect" was wrong (V1's advocate conceded) |
| S-003 | V1 | 60% | V1 followed the brief's repo-relative paths; V2 used absolute paths and had to be re-asked |
| S-004 | V1 | 65% | V1's labels, flags and block agree; V2's table and block disagree |
| C-001 | V1 | 80% | V1 found it; both advocates agree MEDIUM (the executor runs in source order, `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md:115`) |
| C-002 | V1 | 70% | found by V1 only; both agree NOTE |
| C-003 | V1 | 75% | found by V1 only; both agree MEDIUM |
| C-004 | V1 | 70% | found by V1 only; both agree NOTE |
| C-005 | V1 | 65% | found by V1 only; both agree NOTE |
| C-006 | V1 | 65% | found by V1 only; both agree NOTE |
| C-007 | V2 | 75% | found by V2 only; both agree MEDIUM after V2 conceded |
| C-008 | V2 | 95% | the new limit overlaps the key phrase; verified on the real test by both advocates and the orchestrator; V1's advocate conceded |
| C-009 | V2 | 90% | the STOP rule refuses the value-less flag; V1's advocate conceded after finding `SKILL.md:60` and `:77` |
| X-001 | V2 | 90% | one or more blocking defects exist; V1's "none" was wrong |
| X-002 | V1 | 60% | V2's table and block labels differ; a label difference only |
| X-003 | V2 | 95% | Task 12's whole-file acceptance cannot pass as written |
| A-001 | Both qualify | 85% | an acceptance check binds at its own task only if it names a command that can run there |
| A-002 | Both | 80% | the repair belongs in the plan and its design copy; V1 QUALIFY, V2 REJECT, same substance |
| A-003 | Both | 80% | holds for the files as re-read now; no drift found |

## Convergence Assessment

- Points resolved: 18 of 19 (S 4, C 9, X 3, A 3 promoted; A-002 counted as a wording difference)
- Alignment: 95%
- Threshold: 80%
- Invariant gate: no HIGH UNADDRESSED probe item (INV-001 is HIGH and ADDRESSED)
- Taxonomy coverage: L1 (S-001 to S-003), L2 (S-004, C-001, C-003, C-004, C-005), L3 (C-002, C-007, C-008, C-009, X-003); all three levels were debated
- Status: CONVERGED
- Unresolved points: none by grade; every grade was agreed by both advocates after Round 2
