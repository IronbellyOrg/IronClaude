# Round 1 tally (per-point tracking, blind labels)

Source: `round1-advocate-A.md`, `round1-advocate-B.md`, `round1-advocate-C.md`. A point is AGREED when at least 2 of 3 advocates name the same winner (TIE counts as a winner value). Convergence = agreed points / 21.

| Point | Level | Advocate A | Advocate B | Advocate C | Status |
|-------|-------|------------|------------|------------|--------|
| S-001 | L1 | TIE | TIE | TIE | AGREED: TIE (3/3) |
| S-002 | L1 | A | TIE | A | AGREED: A (2/3) |
| S-003 | L2 | A | TIE | C | UNRESOLVED |
| S-004 | L2 | A | B | C | UNRESOLVED |
| C-001 | L3 | A (only if amended to `failed` only) | TIE (A and B same set) | C | UNRESOLVED |
| C-002 | L3 | A | B | B | AGREED: B (2/3) |
| C-003 | L2 | A | B | C | UNRESOLVED |
| C-004 | L2 | B | B | C | AGREED: B (2/3) |
| C-005 | L2 | TIE | TIE | C | AGREED: TIE (2/3) |
| C-006 | L3 | A | TIE | C | UNRESOLVED |
| C-007 | L3 | C | A | C | AGREED: C (2/3) |
| C-008 | L2 | A | A | TIE | AGREED: A (2/3) |
| C-009 | L1 | A | TIE | B | UNRESOLVED |
| X-001 | L3 | C | A | C | AGREED: C (2/3) |
| X-002 | L3 | A | TIE | C | UNRESOLVED |
| X-003 | L3 | A | B | C | UNRESOLVED |
| X-004 | L2 | TIE | TIE | C | AGREED: TIE (2/3) |
| A-003 | L3 | C | TIE | C | AGREED: C (2/3) |
| A-004 | L2 | A | TIE | C | UNRESOLVED |
| A-005 | L3 | A | TIE | C | UNRESOLVED |
| A-006 | L3 | TIE | B | C | UNRESOLVED |

Agreed: 10 of 21 = 47.6 percent. Threshold: 75 percent. Not converged after Round 1.
Taxonomy coverage after Round 1: L1 covered (S-001, S-002 agreed), L2 covered (C-004, C-005, C-008, X-004), L3 covered (C-002, C-007, X-001, A-003).

## Movements already made in Round 1 (accept these as the new baseline unless you show evidence against them)

1. Advocate A concedes the `attempts_exhausted` tombstone must NOT be dropped (it routes to `_reclaim`, `cycle.py:1643-1644, 1473-1485`; only a person's `reset` removes it, design T-13). Amended A: drop only launch-free `failed` entries that are at least 24 hours old and absent from a complete discovery read.
2. Advocate B concedes the tombstone drop "relaxes a launch block", that its own wording "duplicate launch" is imprecise (the issue never launched, so it would be a first launch), that its 14 h estimate is padded and that `TrimReport` is more than needed; adopts A's "owner-visible change, flag it in the PR" wording if the tombstone drop stays.
3. Advocate C concedes its "no safe subset can exist" wording is too strong, that an elapsed `failed` entry below the attempt limit can already retry, and that status expands an output contract and costs full serialization memory; suggests borrowing B's validation-and-load check and honest design-doc update.
4. All three accept: `claimed`, `pending`, `launched`, `unknown` and `abandoned` entries with `pending_at` are never dropped; no schema bump; no compaction; no in-flight cap; no trim in dry-run; measure exact serialized bytes, strictly above 1,048,576.
5. Correction to the diff analysis A-005 (done): measurement happens on every saving commit; only removal needs a complete discovery read.

## Disputes still open (the Round 2 rebuttal must answer each with a rule you would accept in a merged spec)

- D1. Which entries may be removed: nothing (C); only stale launch-free `failed` entries (amended A); `failed` plus the tombstone with an owner-visible flag (B)? Is dropping a `failed` entry safe, given the attempt counter restarts (C: retry policy; A: design:545 says a past-backoff `failed` entry is treated like no entry)?
- D2. Age clause: require 24 hours or not? The seed says the proof must be "durable, not age". Is age only a guard, or a violation of the constraint?
- D3. Overflow signal: one audit warning (B), two (A), or a read-only `status` object (C)? How to bound audit volume (a warning on every saving cycle vs only when the over-limit size changes vs once per day)? Verify `audit.py` rotation and the `status` tail budget yourself (`audit.py:133-139`), since A and B left this unchecked.
- D4. Acceptance criterion honesty: the criterion is met only by a synthetic fixture because real stores hold mostly `claimed` entries. What exact sentence must the merged spec and the PR body carry (for example `Refs` not `Fixes`)? Should a follow-up issue for a durable completion record be named?
- D5. Test plan: which tests from each variant must the merged spec keep (C's byte-exact 1,048,575/576/577 fixtures; A's 24 hour boundary and day-cap boundary; B's validation-and-load check; C's lock test)? Is the failed-write test limited to a failure before the file replace (`FileStore.save` replaces, then `chmod`, then fsyncs the directory)?
