# Invariant Probe (Round 2.5, inline fault-finder, fallback_mode true)

Run inline by the orchestrator against the Round 2 consensus; not an advocate for either card.

| ID | Category | Assumption | Status | Severity | Evidence |
|---|---|---|---|---|---|
| INV-001 | guard_conditions | plan:75 `git diff --stat origin/integration -- src tests` detects any code change made during execution | ADDRESSED (folded into M4, Blocking) | HIGH | `git diff` against a commit lists tracked files only; a new untracked file under src/ or tests/ prints nothing, so the check passes the very violation plan:19 forbids; and it prints unrelated lines once origin/integration moves |
| INV-002 | state_variables | Row 4's "16 live processes" (plan:44) and Task 3's prescribed report (plan:56) stay true at write time | ADDRESSED (M5, Medium) | MEDIUM | plan:23 re-read rule; fact (e) 25 to 32 processes in an hour |
| INV-003 | interaction_effects | Fixing M2 (no raw argv in output) keeps Task 3's per-process token counts possible | ADDRESSED (fix text of M2 requires a filtered read that emits per-pid token counts only) | LOW | plan:23, plan:59 |
| INV-004 | guard_conditions | Fixing M1 only by deleting the plan:48 check leaves row 1 unchecked | ADDRESSED (fix text replaces the check with "acceptance reference reads `none recorded` and the closing paragraph says row 1 gives no worker pass") | MEDIUM | plan:44, plan:48; setup.md:660 |
| INV-005 | sufficiency_challenge | Fixing the four Blocking rows alone makes the plan pass | ADDRESSED (merged verdict requires a re-review of the revised plan; M2's no-secret claim must be re-verified at write time, fact (c) is a 21:27 snapshot only) | MEDIUM | fact (c); setup.md:645 (CC_CLAUDE_FLAGS reaches argv) |
| INV-006 | collection_boundaries | Zero `claude` processes at write time triggers the planning-figure fallback of plan:23 | ADDRESSED (zero is a successful read; the fallback applies only when the read fails) | LOW | plan:23 |
| INV-007 | state_variables | `enabled` is false on this host | UNADDRESSED (unread; carried as Medium M8) | MEDIUM | plan:30; setup.md:660, 739 |

HIGH and UNADDRESSED: none. unaddressed_invariants = [].
