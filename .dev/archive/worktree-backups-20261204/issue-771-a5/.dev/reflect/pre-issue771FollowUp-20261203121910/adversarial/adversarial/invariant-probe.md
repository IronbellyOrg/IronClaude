# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | Blocking `git add -f` means the guard blocks staging ignored files; the ignore rules themselves are not tamper-protected, so an agent can edit `.gitignore` or `.git/info/exclude` and then run plain `git add .env` | UNADDRESSED | HIGH | launch-level-guard.sh:783-785, :792-794, :799-801 (tamper lists omit .gitignore, .git/info/exclude, core.excludesFile); :750-758; :727 |
| INV-002 | sufficiency_challenge | Other ways to stage an ignored file are already denied by the UNKNOWN class; `git apply --index`, `git checkout <commit> -- path`, `git read-tree`, `git restore --staged --source` are allowed no-ops while `update-index`, `checkout-index` are UNKNOWN | UNADDRESSED | HIGH | launch-level-guard.sh:727, :731 |
| INV-003 | guard_conditions | The forced-add check can sit in the G3 `add` row and also cover non-command-position forms (needs the :604-607 style whole-text scan) | ADDRESSED | MEDIUM | launch-level-guard.sh:715, :601-607, :625-630 |
| INV-004 | guard_conditions | Comparing LL_BR to the push destination is exact; the branch rule does not forbid a leading `refs/` or `heads/`, so a recorded `heads/foo` would never match | ADDRESSED (regex side), rule gap | MEDIUM | launch-level-guard.sh:739-745 |
| INV-005 | guard_conditions | Binding the destination name binds the namespace (a branch); a tag source can create `refs/tags/<recorded>` | UNADDRESSED | LOW | launch-level-guard.sh:739-743 |
| INV-006 | collection_boundaries | The record read bound has no off-by-one: longest valid record is 12+7+200+1 = 220 characters, so the read must be 221 | UNADDRESSED | MEDIUM | launch-level-guard.sh:266, :306; plan line 55(a) |
| INV-007 | count_divergence | The guard and the identity hook accept the same set of two-line records (missing final newline, NUL, CRLF) | UNADDRESSED | MEDIUM | launch-job-identity.sh:74, :183; launch-level-guard.sh:266-271 |
| INV-008 | collection_boundaries | The identity hook's read limit can be tightened to the record length; LIMIT = 65536 is shared by job-state reads, so only the exact-form check at :183 changes | UNADDRESSED | MEDIUM | launch-job-identity.sh:71, :142, :182, :227, :462 |
| INV-009 | interaction_effects | Older guard or identity hook degrade safely on the two-line record; the older identity hook raises "invalid level" (availability break, not a downgrade) | ADDRESSED | MEDIUM | launch-level-guard.sh:266-272, :306-311; launch-job-identity.sh:183 |
| INV-010 | interaction_effects | The L2 pre-push hook backs up the new binding; it never reads the session record | UNADDRESSED | MEDIUM | launch-level-pre-push.sh:37-39, :164-171; plan line 24 |
| INV-011 | state_variables | PUSHBR and FORCEADD take the right place in the class loop and cannot replace PROTECTED or PUSHFORM messages | ADDRESSED | LOW | launch-level-guard.sh:809, :813, :818-819, :828 |
| INV-012 | state_variables | The recorded branch is validated at write and read time; `..` and `refs/`/`heads/` prefixes must be added to both parsers and the identity case list | ADDRESSED | LOW | launch-level-guard.sh:742-743; plan lines 22, 46, 61 |

## Summary

- **Total findings**: 12
- **ADDRESSED**: 5 (INV-003, INV-004 regex side, INV-009, INV-011, INV-012)
- **UNADDRESSED**: 7
  - HIGH: 2 (INV-001, INV-002)
  - MEDIUM: 4 (INV-006, INV-007, INV-008, INV-010)
  - LOW: 1 (INV-005)

Gate: 2 HIGH UNADDRESSED items block convergence. Disposition: INV-001 and INV-002 are ways to stage ignored files other than `git add -f`; the source (source.md:12) puts "an allowlist of staged paths beyond denying `git add -f`/`--force`" out of scope, so they are accepted as named residual limits (to be stated in the design doc and reported to the owner), not plan defects. They stay listed in `unaddressed_invariants`.
