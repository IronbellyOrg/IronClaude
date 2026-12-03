# Adversarial Debate Transcript (issue 753)

## Metadata
- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe)
- Convergence achieved: 79% (15 of 19 diff points agreed without condition; see Convergence Assessment)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (labels A, B, C; blind mode, model names stripped)
- Taxonomy coverage: L1 (S-002, S-003), L2 (S-001, C-004 to C-007, X-001, X-004, A-002, A-003), L3 (C-001 to C-003, C-008, X-002, X-003, A-001, A-004): all three levels covered, no forced round needed.

## Round 1: Advocate Statements
Full statements are in these files (kept on disk, not repeated here):
- `round1-advocate-A.md` (64 lines)
- `round1-advocate-B.md` (57 lines)
- `round1-advocate-C.md` (55 lines)

All three statements steelman the opposing variants and answer every shared assumption A-001 to A-004 (no [OMISSION] flags). Key Round 1 positions: A won 12 of 15 points on its own tally; B and C each credited A for numbered fixtures and the parity guard; C conceded the launch-account point (X-001) to A; B and C pressed that A's union with the file leaves a demotion hole (X-002) and that A's list filter meaning is unverified (X-003).

## Round 2: Rebuttals
Sequential, A then B then C, each reading all earlier statements:
- `round2-advocate-A.md`: concedes the boolean defect (`permissions.maintain` is optional in the list schema, so the decision must use `role_name`), concedes new coarse reason words, adopts B's transition report; holds that a failed roster read is fail-closed not fail-open.
- `round2-advocate-B.md`: concedes that its text decided on the legacy `permission` field (which maps maintain to write), concedes the K = 8 cap is a guess, adopts C's identity binding and A's numbered fixtures and parity tests.
- `round2-advocate-C.md`: concedes the launch-account default, the dense requirement layout, the history-pagination reach and the 20-request guess; adopts A's component table and consumer matrix.

Documentation evidence (X-003), confirmed by two or three advocates on 2026-12-03 from the GitHub REST collaborators page: the permission endpoint's `permission` field maps maintain to write and triage to read; `role_name` names the assigned role including custom roles; both endpoints report the highest role across repository, team, organization and enterprise grants; the list needs write, maintain or admin on the repository, plus organization membership and `read:org` plus `repo` for classic and OAuth tokens. UNVERIFIED by all: whether `permission=maintain` filters exactly or "and above"; the optional or required status of schema keys (A and B read it from fetched summaries, C could not); the deployed token's scope; what a user-owned repository reports for its owner.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | A (with B's evidence table) | 70% | Component table and per-FR fixtures give a buildable wiring; all three agree |
| S-002 | A | 88% | Numbered fixtures; C and B concede |
| S-003 | A | 70% | Consequence-of-the-other-choice format; unanimous |
| C-001 | Hybrid: role_name rule and identity binding (C), roster read (A), per-actor fallback | 72% | role_name is required in the list schema per two fetches; decision on booleans alone is a defect |
| C-002 | A (once per cycle, fixed cost), conditional on a readable roster | 67% | Cost independent of actor count; caps of 8 and 20 are unmeasured |
| C-003 | B and C default, with A's owner-confirmed exceptions | 65% | Static ids grant nothing until confirmed in the transition report |
| C-004 | A and B (role path denies the launch account; opt-in form is the owner's) | 85% | Shared login of owner and AI helpers; C conceded |
| C-005 | B with C | 75% | Transition report plus acknowledged activation through an existing record |
| C-006 | B with C's split | 78% | Reuse failure vocabulary; keep nonmember versus unreadable in detail |
| C-007 | C | 72% | Never overwrite hand files; plus A's generator edits |
| C-008 | none (equivalent) | 55% | One cycle plus 240 s stated by all |
| X-001 | A and B | 90% | Unanimous after C's concession |
| X-002 | B and C default, A's confirmed exceptions | 65% | Closes the demotion hole for generated residue |
| X-003 | Hybrid as C-001 | 70% | Neither read is more authoritative on content (both carry role_name) |
| X-004 | A, conditional | 67% | Fixed roster cost versus actor-scaled caps |
| A-001 | QUALIFY (rollout gate) | 90% | Unanimous |
| A-002 | QUALIFY | 75% | A rejected, B and C qualify: user-owned repositories have no maintain role |
| A-003 | ACCEPT with wording | 85% | Unanimous in substance |
| A-004 | QUALIFY | 90% | Unanimous: exclusions re-read at each cycle or invocation boundary |

## Convergence Assessment
- Points resolved without condition: 15 of 19 (S-001, S-002, S-003, C-003, C-004, C-005, C-006, C-007, C-008, X-001, X-002, A-001, A-002, A-003, A-004)
- Points agreed only on a condition that is UNVERIFIED (read shape and cost: C-001, C-002, X-003, X-004): 4 of 19
- Alignment: 79% (15/19). The protocol's plain majority rule would give 100%; the stricter count is reported because the four conditional points depend on facts nobody verified.
- Threshold: 75%
- Status before the invariant gate: CONVERGED. Unresolved points carried to the contract: C-001, C-002, X-003, X-004 (read shape), plus the three owner decisions.
