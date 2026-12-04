### Variant A Rebuttal

**Answers to the criticisms**

1. **Second question and four marks (B).** Partly conceded. The second question stays. Line 451 says "Asking clears the cleanup-pending mark" and "any other answer, or none, keeps the worktree and runs neither." Under B, a "no" to cleanup keeps the terminal and clears the only mark that would ask again, so the terminal is stranded with nothing pending (B's own X-005). On state I concede: `terminal-asked` becomes a waiting state (see 3), leaving one pending mark and two final marks.

2. **X-006 (B, and my own concession).** Conceded and fixed. FR-10 counts only rows in the bound Run whose issue reached a `closed_now` or `already_closed` closeout. A worker whose pull request is still open is in flight, not unaccounted, so `no-closeout` leaves the reason set, which drops to five. Rows with no recorded Dispatch (unsupervised, README line 19) and other-run rows go in a separate "outside scope" count, reported once. The zero-unaccounted target applies only to the in-scope count.

3. **FR-9 suppression (C).** Conceded. Only `terminal-released` and `terminal-retained` stop later action. While `terminal-asked` is set, nothing is asked again, and a later yes in chat for that exact pull request and Dispatch continues to release. Silence keeps the question waiting, never a final mark.

4. **One read, no reread (C).** Conceded. I adopt C's U-006. Just before each release, the coordinator reads the worker list again. If the row no longer matches, or a remaining-sent hand-back has appeared, it releases nothing. An incomplete page read or a failed read cannot produce "all accounted". As a hard rule, `terminal-released` is written only after a readback shows `released`.

5. **A-004 restart gap (all).** Adopted. A `terminal-pending` mark, keyed by pull request and Dispatch, is set at the same moment and on the same trigger as the cleanup-pending mark (line 451). Only a final mark clears it, so it is not cleared by asking.

**Updated positions**

- **C-001 and X-001:** a separate yes naming the Run id, Dispatch id and handle, as in C. A and C converge.
- **C-002 and X-004:** the release question comes before the cleanup question, and the two answers stay independent. I reject "cleanup waits" in general. One concession: when the person keeps a terminal, the cleanup question says so, because retiring that worktree affects it.
- **C-003 and X-003:** run-note marks with closed reasons. Orca's `retainedReason` is read and reported, never required. I adopt C's reconsideration condition as optional text after a `person-kept` reason. Converged in substance: C agreed in round 1 not to require the unverified mutation.
- **C-004:** I adopt B's rule that zero or several matching rows release nothing, and C's reread and full paging. The Dispatch id comes from the adoption row and the `by-dispatch` pointer written at H9 (line 434), not from the wake loop, because that loop skips `settled` handoffs (line 425).
- **C-005 and X-002:** converged. The Closure clause stays unchanged and does not govern Dispatch release.

**New evidence**

- Line 449: a hand-back round reuses the same worktree and its idle agent, so releasing that terminal after a `remaining` result would kill the agent the hand-back needs. This confirms FR-2's exclusion.

**Still in genuine disagreement**

- One widened question (B) against two questions (A and C). This is the owner's call. A's FR-13 seam keeps either answer to a two-sentence change.
- Whether cleanup waits while settlement is unresolved (C) or runs independently (A).
- Whether one question covers every recorded Dispatch of an issue (A, A-003) or each Dispatch is asked separately (C).
