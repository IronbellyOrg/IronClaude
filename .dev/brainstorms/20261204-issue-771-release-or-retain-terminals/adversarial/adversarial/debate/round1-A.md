### Variant A Advocate

**Position**

Variant A puts the whole duty in one sub-bullet of Post-merge finish, with closed marks and reasons and one seam for the owner's open choice. A later maintainer can extend it without rereading the contract.

**Steelman of Variant B**

B makes the smallest edit: it widens one existing question and adds no ask. It alone says the rule stops new strays but does not clear the backlog. Its "zero or several matching rows release nothing" rule is the right fail-closed default.

**Steelman of Variant C**

C is the most careful about safety. It binds consent to the exact Run, Dispatch and terminal. It rereads state just before acting, and it fails closed when paging is incomplete. It also brings the strongest evidence in the set: `classify.py` lines 584 to 586 return "could not determine" for the reclaimable-plus-release pair, so that pair alone proves nothing.

**Key strengths claimed**

- One home (FR-1), between "Other closeout results" (line 450) and "Cleanup" (line 451), so every later sentence refers to it by name.
- A closed mark set (`terminal-asked`, `terminal-released`, `terminal-retained`) and six closed reasons. Tests can check that no other reason appears (U-001).
- FR-13: a later owner exemption changes two sentences and nothing else.
- Settlement is gated on the closeout verdict and keyed on `dispatchId`, not on the handle. That matters because nine handles own more than one row (README line 26).
- The tests reuse the existing `_post_merge_block` helper and its phrase-and-order pattern, and they add a fixture test that the unaccounted count is zero (U-003).

**Weaknesses identified in Variant B**

B contradicts itself (X-005): it recommends the shared yes, then its Risks section says that choice strands a terminal when the person keeps the worktree. B also admits it never read the test file or `closeout.md`, so its test names are guesses.

**Weaknesses identified in Variant C**

C's Q5 makes release unreachable. Line 439 requires the handoff to be `handed-off`. But the work agent's handoff has already moved on to `coordinator-agent-started`, `cleaned-up` and `settled` (lines 434 and 435), and the clause is H5's tool for the claim session (line 430). C's Q3 also requires Orca to read back `retained` with a reason. No verified retain operation exists, so accounting can never pass. C also keeps cleanup waiting while settlement is unresolved, so one declined release can hold a worktree forever.

**Concessions**

- X-006 is real. FR-10 marks a worker `no-closeout` while its pull request is still open, so "unaccounted must be zero" conflicts with A's own exclusions. FR-10 should count only rows whose issue reached closeout, and count a row with a recorded reason as accounted.
- A has no freshness reread just before release. It should adopt C's U-006.
- A should adopt B's rule that zero or several matching rows release nothing.
- A's tests check wording, not live Orca behaviour.

**Shared assumptions (A-001 to A-004)**

- A-001 QUALIFY: Line 425 skips `settled` handoffs. But the Dispatch id is also kept in the adoption row and the `by-dispatch` pointer (line 434), and closeout needs it anyway (line 441). Settlement should read the id from those two places, not from the handoff walk.
- A-002 QUALIFY: Live behaviour is unobserved, and the classifier calls the pair undecided (`classify.py` lines 584 to 586). A therefore treats the pair as necessary but not sufficient, and adds the closeout verdict and a readback that must show `released`.
- A-003 QUALIFY: Every retry is a new Task (line 328), so one issue can have several Dispatches. A's question already names "the Dispatch ids it covers", and FR-10 brings earlier attempts to the surface. The spec should state that it covers every recorded Dispatch.
- A-004 REJECT: Nothing survives a restart unless a mark is written at the moment closeout reports done. A should set a `terminal-pending` mark then, the same way Cleanup sets a cleanup-pending mark (line 451).

**Positions on high-severity points**

- C-001 and X-001: a separate yes, as in A and C, is better. It keeps terminal settlement working when the person declines cleanup. B's own Risks section concedes this. A should take C's exact-target wording.
- C-002: A is better. With the release question first and the answers independent, one stall cannot block the other.
- C-003 and X-003: A is better. Run-note marks with closed reasons can be verified today. C's Orca-side check depends on an unverified operation and would leave every Run unresolved. A still reads Orca's `retainedReason` and reports it.
- C-005 and X-002: A and B are right. The Closure clause governs claim sessions, and its `handed-off` precondition cannot hold for a work agent's terminal (lines 434 to 439). Orca's `reclaimable` state, the closeout verdict and the Dispatch match replace the idle reads.
