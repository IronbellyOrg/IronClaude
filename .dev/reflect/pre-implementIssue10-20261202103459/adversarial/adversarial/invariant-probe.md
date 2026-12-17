# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: one general-purpose agent, independent of the advocates. It read round-2.md, the tasklist and source.md; it reports that it could not open diff-analysis.md and did not read round-1.md.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | interaction_effects | Staging happens only at Task 7, so Task 6's rebase runs on a clean index | UNADDRESSED | MEDIUM | tasklist:114 rebase; fix at :130; a staged `.dev/tasks` makes `git rebase` refuse; untracked `.dev/issues/1011/` and `.dev/reflect/` do not |
| INV-002 | interaction_effects | `git diff --cached --name-only origin/integration` compares against the base HEAD was rebased onto | UNADDRESSED | MEDIUM | tasklist:114, :130; the live ref `origin/integration` can move after a later fetch, so "nothing else" fails; compare against HEAD |
| INV-003 | state_variables | Reconciling the hash and PR states in Task 7 is enough | UNADDRESSED | MEDIUM | tasklist:96, :99, :124; the range, the worktree list and the branch list in Tasks 2 to 4 stay stale if integration moved |
| INV-004 | collection_boundaries | The range command yields hashes or an empty list | UNADDRESSED | LOW | tasklist:35; a deleted remote branch makes git exit 128, which could be read as an empty range; prefix lengths may differ from RP-1 (:60) |
| INV-005 | collection_boundaries | The Coordinator worktree exists and the list has more than one entry | UNADDRESSED | LOW | tasklist:35, :40; no fallback if the Coordinator worktree is absent (source.md:7 gives a literal path) |
| INV-006 | count_divergence | The record fits "about 150 changed lines" with full inventories pasted | UNADDRESSED | MEDIUM | tasklist:78, :131; full `git branch -a` plus a 13-row table can exceed the budget; counts of PRs (9 plus 2) are consistent |
| INV-007 | guard_conditions | The pasted inventories can satisfy "no personal data" | UNADDRESSED | LOW | tasklist:78; worktree paths carry `/home/coder/...` and branch names carry the login prefix |
| INV-008 | sufficiency_challenge | The agreed fixes alone make Tasks 1 to 7 executable and their checks passable | UNADDRESSED | MEDIUM | walked tasklist:35, :39-42, :55, :60, :78, :83, :99, :114, :120, :126, :130-131; falsifiers INV-001, INV-002, INV-003; `make sync-dev` writes only to the gitignored `.claude/`, safe |
| INV-009 | state_variables | "the `.dev/tasks` package" means the whole of `.dev/tasks` | UNADDRESSED | LOW | tasklist:130; `git add .dev/tasks` stages every package; the check should say "paths under `.dev/tasks/`" |

## Summary

- **Total findings**: 9
- **ADDRESSED**: 0
- **UNADDRESSED**: 9
  - HIGH: 0
  - MEDIUM: 5 (INV-001, INV-002, INV-003, INV-006, INV-008)
  - LOW: 4 (INV-004, INV-005, INV-007, INV-009)

Gate result: count(HIGH + UNADDRESSED) is 0, so convergence is not blocked. Five MEDIUM items are logged as warnings and block nothing.
