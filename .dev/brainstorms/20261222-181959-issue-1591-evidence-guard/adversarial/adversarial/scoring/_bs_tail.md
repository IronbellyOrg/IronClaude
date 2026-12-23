
## Position-Bias Mitigation

Two independent passes evaluated the same 30 stable criterion ids for each variant: Pass 1 in input order (A, B, C) and Pass 2 in reverse order (C, B, A), by different evaluators who had read none of the debate. Both passes contained all 30 ids for every variant (checked by the validator).

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| STR-2 | variant-B | MET | NOT MET | No: re-evaluated | MET |
| CLR-2 | variant-C | NOT MET | MET | No: re-evaluated | MET |

All other 88 criterion-variant pairs agreed. Disagreements found: 2. Verdicts changed by re-evaluation: 2 (each pass was overruled on one of the two points).

Re-evaluation of STR-2 (variant-B): the criterion reads "Consistent hierarchy depth (no orphaned subsections)". Every H3 heading of variant-B has an H2 parent (`### Rejected alternatives` under `## 2. Chosen design`; `### Point 1` to `### Point 6` under `## 3. Functional requirements`), so there is no orphan; a single child under one section is not an orphaned subsection. Final MET (Pass 1's reading holds).

Re-evaluation of CLR-2 (variant-C): the criterion asks for specific actions rather than general principles. Variant-C leaves executable names to the plan, which Pass 1 counted against it, but its requirements are exact in the places that matter: fields, limits (200 lines, 64 KiB, three attempts, 120 seconds) and the archive layout. Unnamed executables are a stated plan decision, not a vague requirement. Final MET (Pass 2's reading holds).

This mitigates position bias; it does not establish factual correctness. One factual check did matter: both passes marked variant-B CORR-2 NOT MET because its FR-007 requires `scripts/worktree_cleanup.py` to import a package module while that script runs under `uv run --no-project`; the debate independently confirmed this (rounds/r1-A.md claim 7, rounds/r1-B.md concession).

## Margin and Tiebreaker Analysis

- Ranking by combined score (all three candidates are eligible; the edge case floor is met by each): variant-A first, variant-C second, variant-B third (scores in the validated block above).
- Margin between the top two (variant-A and variant-C): 0.0015 (0.15 percentage points), below the 0.05 tiebreaker trigger. Variant-B is 0.031 below variant-A.
- Tiebreaker level 1, debate performance (diff points won in the debate scoring matrix, counting a joint win for each named winner): variant-A 8 (S-003, C-012, X-004 alone; C-008, X-003, X-006 jointly with B; X-001, X-002 jointly with B), variant-B 7, variant-C 1 (C-009). The difference between variant-A and variant-C is 7 points, so level 1 decides and levels 2 and 3 are not needed.
- Tiebreaker applied: Yes (level 1). The qualitative layer alone favours variant-C (28 of 30 against 26 of 30); the quantitative layer favours variant-A through section coverage. The tiebreaker evidence is the debate, where variant-C conceded its outside-checkout spool, remote-receipt-before-commit, CI archive read-back and pre-push chaining.

## Selected Base: variant-A (opus:architect, file `variant-1-opus-architect.md`)

Selection rationale: highest combined score (by 0.0015) and the clear winner of the level 1 tiebreaker; it is the only variant with named extension points (one pure rule table, one kind registry), an S0 calibration slice, a safe slice order (archive never-drop before producers write to the spool), a no-network design that matches what the existing archive and worker rules allow, and the most complete rollback and test plan. Its checked weaknesses are fixed by the merge (below), not ignored: its commit-time guard sits at the wrong seam (a separate step instead of a refusal inside `vcs stage-plan`, which variant-A's own advocate conceded), its red test fails for a missing import rather than for the old wiring accepting a bulky file, and its policy module location cannot be imported by the `--no-project` git helper.

Strengths to preserve from the base: the rule table and kind registry as the single extension point; S0 calibration before any limit is enforced; S2 (archive never-drop) before producers; `--keep-first` for the workflow LC evidence shape; the spool survival test for revert and snapshots; the pre-PR range check in `/sc:pr-submit`; exit code 2 fails closed at every site.

Strengths to incorporate from non-base variants (details and evidence in `refactor-plan.md`):
- From variant-B: the guard as a new check over `commit_paths` inside `vcs stage-plan` (all three commit modes, with a per-mode byte source and a re-check over the candidate tree); the root-cause table C1 to C8 with each requirement naming the cause it cuts; `.md` summaries; exact-name kinds with a limit per kind; `--from` as a move; FINAL accepts a summary that holds the cited lines; a retryable `bulky-evidence` refusal.
- From variant-C: the typed `result` enum with `interrupted` and `not-run` and a `complete:` flag so an interrupted capture can never read as a pass; same identity with different bytes is a conflict; `unavailable` never means pass; a named coordinator owner for a pending or failed archive; a range budget over distinct introduced blobs; a behavioral red test; the wider producer table as an inspection inventory.
