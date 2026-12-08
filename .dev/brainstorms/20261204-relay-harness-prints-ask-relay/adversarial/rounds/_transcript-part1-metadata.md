# Adversarial Debate Transcript

## Metadata
- Depth: deep
- Rounds completed: 3 (Round 1 statements, Round 2 rebuttals, Round 2.5 invariant probe, Round 3 final arguments)
- Convergence achieved: 96% (23 of 24 diff points; one dissent, C-005)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (Variants A, B, C; blind mode, so no model names appear in the debate)
- Taxonomy coverage: L1 surface 4 points (S-002, S-004, C-011, A-002), L2 structural 15 points, L3 state-mechanics 5 points (C-002, C-008, X-003, A-001, A-004). All three levels covered; no forced round needed.
- Why a third round ran: after Round 2 the diff-point agreement was already above the threshold, but the Round 2.5 invariant probe found 4 HIGH UNADDRESSED invariants (INV-004, INV-006, INV-009, INV-015), and the two advocates in Round 3 raised INV-001 to HIGH as well. The invariant gate blocks convergence while a HIGH item is open, so Round 3 was held to resolve them (status BLOCKED_BY_INVARIANTS at the end of Round 2.5, then CONVERGED at the end of Round 3).
- Orchestrator-verified facts used in the debate (read from earlier paid-run evidence before Round 1, see `diff-analysis.md` F-1 to F-4) and two more checked before Round 3 (keepalive lines before the check envelope; the live C4 ask sits on a `transcript:` row).

Per-round files (kept on disk, quoted in full below):
- `rounds/round-1-advocate-A.md`, `round-1-advocate-B.md`, `round-1-advocate-C.md`
- `rounds/round-2-rebuttal-A.md`, `round-2-rebuttal-B.md`, `round-2-rebuttal-C.md`
- `invariant-probe.md` (Round 2.5)
- `rounds/round-3-final-A.md`, `round-3-final-B.md`, `round-3-final-C.md`
