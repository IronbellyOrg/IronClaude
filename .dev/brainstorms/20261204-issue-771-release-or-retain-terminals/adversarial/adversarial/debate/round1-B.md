### Variant B Advocate

**Position**

Variant B is the smallest safe change: one new sub-bullet, one widened existing question, no new pending mark, and the Closure clause left alone. I defend that shape and concede where B's evidence is sloppy.

**Steelman of Variant A**

A's best point is that a separate yes keeps terminal settlement working when the person declines worktree cleanup, so retained rows do not pile up behind every "no". It also names the Dispatch ids in the question and gives a closed mark vocabulary with an extension seam (FR-13). All real.

**Steelman of Variant C**

C's best point is that a completed Task is not proof the work is done. I read classify.py lines 584 to 588: the reclaimable plus release pair returns "could not determine" with the reason "result read not observable". It is not permission. C also adds a freshness reread, consent tied to the exact target, and fail-closed paging. Sound ideas.

**Key strengths claimed**

- One question, one home. Line 451 already asks one question "naming both steps" with the yes tied to "that exact worktree". B adds a third step. Line 446 ("never removes anything without the person's own yes in chat") stays true with no new exception.
- One failure model. Line 451 says any archive result other than `VERIFIED` or `nothing to save` stops the run and removes nothing. B's FR-6 gives release the same rule.
- Trigger reuse. B arms on the same condition as Cleanup, so it inherits the cleanup-pending mark instead of adding state.
- Closure clause untouched, with a test that it is unchanged.
- Zero or several matching rows release nothing.

**Weaknesses identified in Variant A**

A adds a second question per pull request and four new marks. X-006 is real: FR-10 demands zero unaccounted rows while FR-3 leaves rows with no recorded Dispatch unsettled, and `no-closeout` is written at every wake, even for a worker whose pull request is still open. That records a false reason.

**Weaknesses identified in Variant C**

C's four Closure safeguards make release unreachable. Line 439 requires the handoff to be `handed-off`, but lines 425 to 435 (H7 to H10) show it moves through `start-reserved`, `coordinator-agent-started`, `cleaned-up` and `settled` once the coordinator starts the work agent. Line 439 also governs `orca terminal close`, a different action from release. C's verified retention needs a retain operation all three variants flag as unverified, so accounting could never close. Free-text reasons cannot be tested as a closed set.

**Concessions**

- X-005: B recommends the same yes, then says in Risks it can strand a terminal. The tension is real and disclosed. Switching to a separate yes changes FR-3 only.
- X-007 and C-012: B wrote "149 retained (131 plus 18)" citing README lines 17 and 19 to 20. Lines 18 to 22 give 131 plus 4 plus 18 plus 16 plus 6, which is 175. Line 17 is the open row. The 76 reclaimable figure (73 plus 3) is right.
- B said the sweep "already treats as releasable" the pair. classify.py says "could not determine". The pair is only a candidate; the closeout verdict supplies the result read.
- Line 318's "terminal ask" most likely means a final ask, not a terminal session. Line 446 carries the argument alone.
- FR-5 has no readback after release and no freshness reread.

**Shared assumptions (A-001 to A-004)**

- A-001: ACCEPT. Closeout already reads the Dispatch id from `handoff.execution` and the adoption row (line 441), even for a `settled` handoff. Settlement reads the same record.
- A-002: QUALIFY. The README counts (73 and 3 reclaimable) show Orca does mark rows, but release itself was never observed, so FR-5 needs a readback of `released`.
- A-003: REJECT. Hand-back reuses the same agent (line 449), but each retry is a new Task, so earlier attempts can hold reclaimable rows. B's exactly-one-match rule handles this, yet the assumption is unsafe.
- A-004: QUALIFY. B survives a restart only because it rides the cleanup-pending mark (line 451). FR-2 should say so.

**Positions on high-severity points**

- C-001 and X-001: B is superior on debt, since one answer means no new pending state. A is better if the owner wants a declined cleanup not to strand terminals. The owner decides. My ranking is B, A, C.
- C-002: B is superior. Release, archive, retire, with a failed release stopping the run, copies line 451's own stop rule. C's "cleanup waits" needs more branches.
- C-003 and X-003: B and A beat C. The run note already stores every mark (line 446). Requiring Orca readback of `retained` depends on an unverified operation.
- C-005 and X-002: B is superior, as shown above. C's freshness reread is worth adopting.
