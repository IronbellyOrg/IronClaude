
## Round 2.5: Invariant Probe

See `invariant-probe.md` (19 findings: 0 HIGH unaddressed, 7 MEDIUM unaddressed, 3 LOW unaddressed). The probe confirms the two blocking findings and both non-blocking grades of the consensus, and adds fix-text refinements: INV-001 and INV-002 (order of staging and a second stat-dirtying for the Task 4 control), INV-004 (prefer the module-level import; a None default must be mapped before the call record is built), INV-016 (the memory caveat also covers retained parsed state). It confirms that Tasks 3 and 4 pin batching (INV-015) and that the plan's size arithmetic holds (INV-009).

## Scoring Matrix

Positions are taken from the advocates' Round 2 per-point lines (Round 1 in brackets where it changed). "neither" means both advocates said neither card was better on that point; the grade column is the grade both proposed for the merged card.

| Diff Point | Level | V1 advocate | V2 advocate | Agreed | Winner | Merged grade | Confidence | Evidence Summary |
|------------|-------|-------------|-------------|--------|--------|--------------|------------|-----------------|
| S-001 | L1 | neither | neither | yes | neither | n.a. | 90% | Layout only. |
| S-002 | L1 | V1 | V1 | yes | Variant 1 | n.a. | 95% | V1 has the plain-words opening; V2 conceded. |
| S-003 | L2 | V2 [R1: V1] | V2 | yes | Variant 2 | n.a. | 80% | V2's per-INF table follows t1-card.md:36; keep V1's line-cited positives too; V1 moved in R2. |
| C-001 | L3 | V1 BLOCKING | V1 BLOCKING | yes | Variant 1 | BLOCKING (narrowed) | 95% | Plan 89-91: no on-disk `zz-last.dat`; control at test_git_config_hole.py:92-96 needs a re-read file; V2 conceded; "helper cannot add the path" withdrawn. |
| C-002 | L3 | V2 MAJOR nb [R1 card: blocking] | V2 MAJOR nb | yes | Variant 2 (grade); Variant 1 (mechanism) | MAJOR, blocking false | 90% | Old code passes the stand-in (probes.py:1389-1399); Task 3 and Task 4 pin batching (INV-015); V1 conceded the grade. |
| C-003 | L3 | V2 BLOCKING | V2 BLOCKING | yes | Variant 2 | BLOCKING | 98% | conftest.py:78-79 import inside method; default evaluated at definition; V1 conceded fully. |
| C-004 | L3 | neither MAJOR nb | neither MAJOR nb [R1: V2 BLOCKING] | yes | neither (V2 mechanism, V1 grade) | MAJOR, blocking false | 90% | probes.py:438-448 caps accepted output, not peak; plan 23 keeps the method recorded at probes.py:366-368; spec allows "or equivalent"/"reliable alternative" (source.md:1, :24); V2 withdrew BLOCKING. |
| C-005 | L2 | neither MINOR | neither MINOR [R1: V2 BLOCKING] | yes | neither (V1 grade) | MINOR | 90% | source.md:27 is inside the estimate block (:21-22); verify-sync covers none of the edited files (Makefile:123, 190+); V2 withdrew BLOCKING. |
| C-006 | L1 | V1 MINOR | V1 MINOR | yes | Variant 1 | MINOR | 95% | ls-files reply 10,080,000 bytes fails first (probes.py:1389, INV-009). |
| C-007 | L2 | neither DROP [R1: V1 MINOR] | neither DROP | yes | neither (V2 position) | DROP | 90% | New helper is not bound to `git()`; file already calls subprocess directly (test_git_config_hole.py:84); V1 conceded. |
| C-008 | L2 | V2 MINOR [R1: V1] | V2 MINOR | yes | Variant 2 | MINOR | 85% | Matrix (t1-card.md:23-32) has no row for source.md:43-51; no missing behaviour shown; V2 conceded MAJOR overstates. |
| C-009 | L1 | neither MINOR | V2 MINOR | no (grade agreed) | unresolved | MINOR (wording, audit-only) | 55% | Only in V2's audit, not its findings block; no failing check. |
| X-001 | L3 | V1 MAJOR nb | neither MAJOR nb | no (grade agreed) | unresolved | MAJOR, blocking false (as C-004) | 60% | V1's "design holds up" must be narrowed (GitFake default, memory caveat); V2's blocking grade withdrawn. |
| X-002 | L2 | V2 | V2 | yes | Variant 2 | MAJOR, blocking false | 95% | Same as C-002. |
| X-003 | L3 | V2 | V2 | yes | Variant 2 | BLOCKING | 98% | Same as C-003. |
| A-001 | L2 | QUALIFY | ACCEPT with qualification | yes | neither | n.a. | 90% | A literal-text defect blocks when a plan acceptance check fails as written; a false explanatory sentence with every check passing does not. |
| A-002 | L3 | QUALIFY, note | QUALIFY, note | yes | neither | note only (MINOR at most) | 90% | Unmeasured; plan line 90 assertions would show a timeout; neither card raised it. |

Points won: Variant 1: 3 (S-002, C-001, C-006). Variant 2: 6 (S-003, C-002, C-003, C-008, X-002, X-003). Neither: 6. Unresolved: 2 (C-009, X-001; grades agreed, winner not).

## Convergence Assessment
- Points resolved: 15 of 17
- Alignment: 88.2%
- Threshold: 80%
- Taxonomy coverage: L1 4 points, L2 6 points, L3 7 points; all levels covered, no forced round
- Invariant gate: 0 HIGH-severity UNADDRESSED items; 7 MEDIUM warnings (INV-001, INV-002, INV-003, INV-004, INV-006, INV-012, INV-016)
- Status: CONVERGED
- Unresolved points: C-009, X-001 (both on which card was better; the merged grade is agreed for both)
