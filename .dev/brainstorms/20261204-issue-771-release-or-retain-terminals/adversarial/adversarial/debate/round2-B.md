### Variant B Rebuttal

**Answers to the criticisms**

1. **X-005, shared yes.** I change the recommendation. Line 451 says "Asking clears the cleanup-pending mark" and "any other answer, or none, keeps the worktree and runs neither." Under B, a "no" keeps the terminal and leaves no mark that would ask again. That is the stranding B's own Risks section names, and a defence does not remove it. B moves to a separate yes. What changes: FR-3 stops bundling release into the cleanup question; FR-2 gets its own trigger and mark; FR-5 stops making archive depend on release. The one-question saving is gone, because the cleanup question can be held by the Lessons or pin checks while release has no reason to wait.

2. **X-004, coupling.** Conceded. A failed or declined release must not stop archive and retire. B's stop-on-failure rule was copied from line 451's archive rule, but that rule guards a destructive chain. Release and retire are separate targets. A failed release is marked `release-failed`, told once, and not retried.

3. **Reread, readback, per-attempt marks.** Conceded in full. I adopt C's reread just before release and A's rule that `terminal-released` is written only after a readback shows `released`. The settled mark is keyed by pull request and Dispatch, not pull request alone.

4. **X-007 and classify.py.** Conceded. Retained is 131 + 4 + 18 + 16 + 6 = 175 (README lines 18 to 22). I re-read classify.py lines 584 to 586: the reclaimable plus release pair returns "could not determine", reason "result read not observable". It is a candidate only.

5. **A-004, restart durability.** I checked line 451. The cleanup-pending mark is set at closeout and survives the Lessons and pin holds, so a hold does not lose the trigger. But the mark is cleared in two places: when the question is asked, and when "the worktree no longer exists." The first strands a declined terminal. The second drops the trigger while the terminal may still exist. So riding that mark is not durable enough. B adopts A's separate `terminal-pending` mark, set at the same closeout result, cleared only by a final mark.

**Updated positions**

- **C-001 and X-001:** separate yes naming Run, Dispatch and handle (A and C). Converged.
- **C-002 and X-004:** release question first, answers independent. If the person keeps a terminal, the cleanup question says so (A).
- **C-003 and X-003:** run-note marks with a closed reason set; Orca's `retainedReason` read and reported, never required. Converged with A.
- **C-004:** zero or several matching rows release nothing (B), plus C's reread and full paging. Dispatch id comes from the adoption row and `by-dispatch` pointer, since the wake loop skips `settled` handoffs (line 425).
- **C-005 and X-002:** converged. Closure clause stays unchanged and does not govern Dispatch release.

**New evidence**

- Line 449 says hand-back reuses the same worktree and idle agent. So a `remaining` result must keep its terminal, which fits B's `not-done` reason and A's `handback-open`.
- The README shows 9 handles owning several rows (line 26), so the one-match rule has to key on Dispatch id, not handle.

**Still in genuine disagreement**

- One question listing every matched Dispatch of a pull request, with one mark each (B), against one question per Dispatch (C). A's single question per pull request sits between us.
- Whether `terminal-asked` with silence should ever expire. B says no; C wants a tested continuation only.
- Whether the owner should be offered a later exemption path. B says only through A's FR-13 seam, with no extra machinery now.

Debate has converged on everything else.
