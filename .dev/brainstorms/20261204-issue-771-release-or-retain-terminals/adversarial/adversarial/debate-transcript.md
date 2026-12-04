# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe)
- Convergence achieved: 100% on diff points, blocked by 5 HIGH invariants (see Convergence Assessment)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (blind: Variant A, Variant B, Variant C)
- Full statements on disk: `debate/round1-A.md`, `debate/round1-B.md`, `debate/round1-C.md`, `debate/round2-A.md`, `debate/round2-B.md`, `debate/round2-C.md`, `debate/emerging-consensus.md`

## Round 1: Advocate Statements

Digest of the three statements; the full text is in `debate/round1-A.md`, `round1-B.md` and `round1-C.md`. All three advocates steelmanned both opponents before critiquing, and all three answered ACCEPT, REJECT or QUALIFY for each of A-001 to A-004 (no omissions flagged).

### Variant A Advocate (architect persona)
- **Position**: one home for the duty, closed marks and reasons, and one seam for the owner's open choice.
- **Steelman**: B is the smallest edit and alone says the rule will not clear the backlog; C is the most careful about safety and brings the strongest evidence (`classify.py` lines 584-586 return "could not determine" for the reclaimable-plus-release pair).
- **Critique**: C's Closure rule makes release unreachable (line 439 needs `handed-off`; the handoff has moved to `coordinator-agent-started`, `cleaned-up`, `settled` per lines 434-435, and the clause belongs to H5's claim session at line 430); C's retention readback needs an unverified operation; B contradicts itself (X-005) and did not read the test file or `closeout.md`.
- **Concessions**: X-006 is real (`no-closeout` written for an in-flight worker); no freshness reread; should adopt B's zero-or-several rule.
- **Assumptions**: A-001 QUALIFY, A-002 QUALIFY, A-003 QUALIFY, A-004 REJECT (a pending mark is needed).

### Variant B Advocate (refactorer persona)
- **Position**: smallest safe change: one sub-bullet, one widened question, no new pending mark, Closure clause untouched.
- **Steelman**: A keeps settlement working when cleanup is declined; C's point that a completed Task is not proof of done (verified by reading `classify.py`).
- **Critique**: A adds a second question and four marks and has X-006; C's four safeguards make release unreachable, and line 439 governs `orca terminal close`, a different action.
- **Concessions**: X-005 (its own risk section), X-007 (149 should be 175), misreading of the classifier, no readback or reread.
- **Assumptions**: A-001 ACCEPT, A-002 QUALIFY, A-003 REJECT, A-004 QUALIFY. Ranking on consent: B, A, C, but "the owner decides".

### Variant C Advocate (qa persona)
- **Position**: strongest protection against releasing the wrong terminal or claiming success without evidence; adopt its target-specific consent, fresh checks, paging coverage and interruption tests.
- **Steelman**: A's maintainability and separate consent; B's smallest interaction and fail-closed zero-or-several rule.
- **Critique**: A's FR-9 suppresses a later yes after a question was asked; one read leaves stale-state risk; B has no readback and a pull-request-only settled mark.
- **Concessions**: X-002 holds (read lines 430, 434-435, 439); X-003 is a real dependency on an unverified operation; test ideas need concrete cases.
- **Assumptions**: A-001 QUALIFY, A-002 REJECT, A-003 REJECT, A-004 QUALIFY.

## Round 2: Rebuttals

Digest; full text in `debate/round2-A.md`, `round2-B.md`, `round2-C.md`. Order: A, then B (saw A), then C (saw A and B).

### Variant A Rebuttal
Conceded and fixed X-006 (FR-10 counts only rows whose issue reached `closed_now` or `already_closed`; outside-scope rows get a separate count; `no-closeout` dropped). Conceded FR-9: only final marks stop later action, an asked question stays waiting and a later exact yes releases. Adopted C's reread, paging and readback-before-`terminal-released`, and B's zero-or-several rule. Adopted a `terminal-pending` mark set with the cleanup-pending mark and cleared only by a final mark. Dispatch id read from the adoption row and the `by-dispatch` pointer (line 434). New evidence: line 449 shows a hand-back round reuses the same idle agent, so an early release would kill it. Still open: one widened question versus two; cleanup waiting; one question for all Dispatches or one each.

### Variant B Rebuttal
Changed its consent recommendation to a separate yes (X-005 resolved): the cleanup question is cleared when asked and when the worktree is gone (line 451), so a "no" strands the terminal. Conceded X-004 (a failed release must not stop archive and retire) and the reread, readback and per-Dispatch mark; conceded the 175 count and the classifier reading. Adopted A's `terminal-pending` mark, since riding the cleanup mark is not durable. Still open: one question for all matched Dispatches versus one each; whether an asked question should ever expire; whether to offer a later exemption path.

### Variant C Rebuttal
Conceded X-002: the Closure clause stays unchanged; replaced it with concrete checks (eligible closeout, no outstanding hand-back, exactly one matching Dispatch, not the coordinator's own terminal, complete paging, fresh reread, exact-target consent, readback of `released`). Adopted A's run-note baseline for retention with a closed reason set (`person-declined`, `person-kept`, `handback-open`, `release-failed`, `not-releasable`, `identity-uncertain`) and "locally retained" versus "Orca-confirmed retained" wording. Withdrew the general block on cleanup; kept a stricter explicit workspace-loss acknowledgement. New evidence: line 451 clears the pending mark when the worktree is gone, so terminal recovery must not depend on it; adds a restart-with-missing-worktree test case. Still open: one question per Dispatch; stricter workspace-loss acknowledgement.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | Variant A (short numbered FRs) | 60% | Not argued; A and B share the shape and C's longer FRs were not defended |
| S-002 | Variant A | 85% | Named tests tied to `_post_merge_block`; C conceded S-002 in Round 2 |
| S-003 | Variant A (before Cleanup) | 80% | C adopted it; B's after-Cleanup placement depended on the widened question B dropped |
| S-004 | Variant A | 70% | Lines cited and checked; B admitted unread files |
| C-001 | Variant A and C (separate yes) | 92% | B changed its recommendation in Round 2; stranding argument from line 451 |
| C-002 | Variant A (release first, independent) | 90% | C withdrew the cleanup block; B conceded X-004 |
| C-003 | Variant A (run-note closed reasons) | 92% | C adopted A's baseline; Orca `retainedReason` read, never required |
| C-004 | Merge: A base, B's zero-or-several rule, C's reread and paging | 85% | All three adopted the combination |
| C-005 | Variant A and B (Closure unchanged) | 95% | C conceded after reading lines 430, 434-435, 439 |
| C-006 | Variant A with C's readback | 82% | Report once, no retry loop, no stop or abandon, does not hold cleanup |
| C-007 | Variant A (corrected scope) with C's paging rule | 78% | In-scope rows only; outside-scope count separate |
| C-008 | Variant A and B | 75% | Never entry for release; C silent |
| C-009 | Variant A | 80% | Test that `closeout.md` line 76 is unchanged |
| C-010 | Variant A (`handback-open`) | 80% | Line 449: hand-back reuses the idle agent; C adopted the code |
| C-011 | Variant A and C | 85% | Nine shared handles (README line 26); match on Dispatch id |
| C-012 | Variant B (backlog statement), counts from A | 80% | Correct totals: 76 reclaimable, 175 retained |
| X-001 | Variant A and C | 92% | All three now at separate yes; owner still decides |
| X-002 | Variant A and B | 98% | All three agree after the source check |
| X-003 | Variant A | 88% | C adopted A's baseline and its "locally retained" wording |
| X-004 | Variant A | 90% | B conceded, C withdrew |
| X-005 | Resolved (B changed) | 95% | B's own Risks section was right |
| X-006 | Resolved (A fixed) | 95% | A conceded and narrowed the count |
| X-007 | Resolved (B corrected) | 98% | 131+4+18+16+6 = 175 |
| A-001 | Variant A | 80% | Read Dispatch id from adoption row and `by-dispatch` pointer |
| A-002 | Variant A | 85% | Necessary signal, not sufficient; readback required |
| A-003 | Variant A and B (one question, every Dispatch) | 65% | C prefers one question per Dispatch; substance agreed |
| A-004 | Variant A (`terminal-pending` mark) | 95% | All three adopted it |

## Convergence Assessment

- Points resolved: 27 of 27 (19 unanimous, 8 by a 2-of-3 majority: S-001, S-002, S-003, S-004, C-007, C-008, C-012, A-003)
- Alignment: 100% (agreed points over the debate denominator S + C + X + A = 27); strict unanimity alone is 19 of 27 = 70%
- Threshold: 75%
- Taxonomy coverage: L1, L2 and L3 all covered, so the taxonomy gate passes
- Invariant probe (Round 2.5, `invariant-probe.md`): 16 findings, 4 ADDRESSED, 12 UNADDRESSED (HIGH 5, MEDIUM 7, LOW 0)
- Status: **BLOCKED_BY_INVARIANTS**. Agreement is above the threshold, but the gate requires zero HIGH-severity UNADDRESSED invariants.

```text
CONVERGENCE BLOCKED: 5 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-001, INV-004, INV-005, INV-014, INV-016
These invariant violations must be resolved before convergence can be declared.
```

WARNING: 7 MEDIUM-severity UNADDRESSED invariants (INV-002, INV-007, INV-008, INV-009, INV-010, INV-011, INV-013) do not block convergence and are recorded for the merge.

- What the five HIGH items are, in plain words: INV-001 the bound Run can differ from the target row's Run after a restart; INV-004 an `uncertain` worker start leaves a closed-out issue's row with no recorded Dispatch; INV-005 a shared terminal handle can let an old row's release close a live worker; INV-014 a hand-back stop or `left_open` closeout leaves a finished, reclaimable terminal that no rule ever settles; INV-016 the "zero unexplained" claim is met only by narrowing scope, and finished level-`none` workers never reach closeout.
- Handling: depth is standard, which caps the debate at two rounds, so no third round runs. The five items are resolved as explicit new requirements in the refactor plan and the merged output, marked "from the invariant probe, not debated", and stay listed in the return contract's `unaddressed_invariants` with status `partial`.
- Unresolved points: one question listing every Dispatch versus one per Dispatch (A-003 sub-point); whether cleanup needs an explicit workspace-loss acknowledgement when a terminal is kept (C) or only disclosure (A, B).
