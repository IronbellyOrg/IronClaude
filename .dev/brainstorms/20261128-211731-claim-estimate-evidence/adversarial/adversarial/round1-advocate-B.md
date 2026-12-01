# Round 1 advocate: Variant B (analyzer persona)

Re-checked this round (read-only): 191 closed issues (109 completed, 81 not planned, 1 duplicate); `refs/claim.md:31,56,66,72,82`; `templates/issue-feature-complex.md:66`; `templates/scout-report.md:35-37`; "16 hours|over 16" = 16 occurrences in 7 non-test files plus 3 in `test_issue_protocol.py`; #721 comment of 2026-11-24 carries `Complexity / size: Complex / L`.

## Position summary

B is the only variant that measured the current process before prescribing a new one. Its five root causes are traced to file and line and tied to the FRs that remove them. Its back-test has a pre-fixed acceptance rule with a null outcome ("the launch rule stays"), so the spec cannot adopt a method the data does not support.

## Steelman of A

A has the best architecture. Five parts with one-way flow (P1-P5) let each part change alone. Its definitions live in a separate file because Wave 4 text at `refs/claim.md:56` reveals the routing outcome (U-003). The Launch level rule label sits inside step 3 so the order test still passes (U-004). It replays with `git show`, which respects the worktree rule (U-006). Its 28 FRs are each phrased as a test. A is right on structure, on replay, and on falling back to coarser class keys (U-007).

**Critique.** A measured nothing. It marks the Complexity field fill UNVERIFIED (§2) when one read-only query answers it (73 closed issues). Its clock start, "the earliest of, in precedence order" (§2), does not say which rule wins when the claim comment is not the earliest event. A commits to class p50 as the headline (§3 step 3, FR-11) before any back-test, and FR-26 never says what ships when the method fails. A never names the circular-class risk: past labels are biased upward (B RC3: of the 8 field/claim disagreements, 7 were rated higher at claim).

## Steelman of C

C is the strongest on operations and safety. It gives a full record schema with null in place of guessed values, rejects ledgers, byte-identical rebuilds and immutable snapshots (U-013). It prints `Effort estimate: unavailable hours`, which falls into today's unreadable-hours fallback to `worktree` (`refs/claim.md:82`) instead of inventing a number. It says a re-claim never escalates an agent that is already running (U-014). It forbids spreading a median across pieces. Its "prior hours / historical estimates" exclusion is the only one that reaches A-007.

**Critique.** C's subsystem, "a coherent capability" (§Complexity), is a judgement, so it keeps RC3 (an undefined term that overrides hours) and cannot be grep-tested. Pieces may read `not separately measured`, so the breakdown can carry no numbers. That defeats the seed's "auditable per-piece breakdown", which #899 must keep. A project-relative `.dev/estimation/` table is absent from every other project where the skill is installed, so every claim there is `unavailable`, which means `worktree`. The feature does nothing outside this checkout. C treats the issue counts as "not a refreshed inventory" when they were refreshable. FR-5 fixes median-as-total before any back-test.

## Strengths claimed

1. **Measured root causes (U-009..U-011).** RC2: the summary's complexity equals the scout's in 23 of 24 claims. B states this is consistent with anchoring, not proof. RC3: 5 of 24 complex claims have 16 hours or less, so the undefined subsystem branch decided them. RC5: medium estimates take only the values 6, 8 and 12, ten of them exactly 8.
2. **An upper-bound test that needs no assumptions (U-010).** 28 of 51 claims estimated more hours than passed between claim and close. That holds under any idle threshold and needs no transcripts (FR-4, back-test measure list).
3. **The 16-hour line has never decided a level alone (U-011, RC4).** No simple or medium claim exceeds 12 hours. Corollary: once complexity drops its hours clauses (D5), the line becomes live. That is why FR-18 requires the both-sides table before any edit.
4. **Anchoring leaks through routing, not only through the guess line.** Both worker job titles name the routing condition (`issue-worker-t1.md:21`). The T2 fallback line is added by the orchestrator after the worker returns (§Anchoring removal). FR-16 covers spawn prompts as well as definitions.
5. **Re-claim clock subtlety.** A re-claim edits the comment in place (`refs/claim.md:93`), so `createdAt` and the hours text can differ. B records `updatedAt` and flags the difference. No other variant saw this.
6. **A null-safe acceptance rule (U-012, FR-19, FR-21).** Margin M, bias closer to zero, launch agreement no lower. If no arm passes, the breakdown ships and the rule stays.
7. **Repo-fit details.** The registry maps the source, `.claude/` sync copy, plugin mirror and restating doc to one entry. FR-12 reads the table by installed path, per the CLAUDE.md rule on installed primitives. FR-22 changes all 7 rule files in one PR (verified: 16 occurrences).

## Weaknesses identified in A and C

1. A: the clock-start rule is ambiguous between "earliest" and "precedence order" (§2).
2. A: the method is fixed before evidence (FR-11), with no failure branch in FR-26.
3. A: no measurement. The count it marks UNVERIFIED (Complexity field) was checkable.
4. A and C: neither names circular classes built from biased historical labels.
5. C: the subsystem definition is judgement-based. It keeps RC3 and cannot be tested.
6. C: allowing non-numeric pieces removes the inside view the seed requires.
7. C: a `.dev/` table makes the feature a no-op outside this checkout, and it has no install-path rule.
8. C: ten coarse FRs bundle several behaviours each (FR-6, FR-10), so a partial failure is hard to pin.
9. C: the atomic pointer and concurrent refresh (§Back-test and operations) add machinery a git-versioned table does not need.

## Concessions

1. X-002: B's "checkout of `origin/integration` at claim time" is a raw checkout outside the four allowed temporary checkouts in CLAUDE.md. A's `git show <commit>:<path>` is correct.
2. A-007: B masks only body hours (D8). It misses comments and earlier `sc:issue:claim` comments, which carry the old `Effort estimate` and `Complexity` and which Wave 4 tells the worker to read (`refs/claim.md:56`). C's "prior hours" exclusion is better.
3. Leaving E-A versus E-B open leaves the headline undefined until the back-test runs. A's p50 default is more buildable as the hypothesis.
4. B's clock start ignores pre-claim work and the watcher and Orca sources (A, C).
5. B has no interactions table (A §8) and no behaviour for a missing table at claim time (C's `unavailable`).
6. B's FR-10 regex cannot express "unavailable".
7. On 24 days of history, leave-one-out may leak era effects; a date split (A D-7) deserves equal weight.

## Per-point verdicts

| Point | Verdict | Conf | Reason |
|---|---|---|---|
| S-001 | MERGE A parts + B RC-to-FR trace | 65 | Structure from A, causal traceability from B |
| S-002 | A | 60 | 28 FRs each phrased as a test |
| S-003 | MERGE A+B IDs | 65 | B adds D8, D12 and D13; C's prose has no IDs |
| S-004 | A | 80 | Only dedicated per-issue table |
| C-001 | MERGE A p50 default + B arms decide | 65 | Outside view as prior (F1), but adopted only via B's acceptance rule |
| C-002 | MERGE A+B drop hours (owner D5) | 75 | B data: hours never decided alone; A FR-16 test |
| C-003 | MERGE B mirrors + A unmapped/per-repo | 80 | Testable; C's capability test is judgement |
| C-004 | MERGE B primary + A/C sources flagged | 70 | Claim comment reachable for 87 issues; B's `updatedAt` |
| C-005 | MERGE B both ends + C separate populations | 70 | Sparse PR links (A-004) |
| C-006 | MERGE B min(g,T), both sums + C null-on-partial | 70 | Dual reporting plus honest coverage |
| C-007 | MERGE A/B installed + C manifest | 75 | Works where installed; reproducible |
| C-008 | MERGE B piece fields in A's section + C `unavailable` | 70 | Auditable, key-safe, fail-safe |
| C-009 | MERGE A grep + B fallback-note + C prior-hours | 75 | Covers job text, spawn prompt and comments |
| C-010 | MERGE A label + B both-sides + C re-claim | 75 | Each covers a distinct failure |
| C-011 | B (+A FR-24 refusal, A replay) | 80 | Only one with an acceptance rule and a null outcome |
| C-012 | MERGE A floor constant/fallback + B n print | 70 | Seed: 10-15 items is a floor |
| C-013 | B | 90 | Only variant with measured data |
| C-014 | MERGE B reproducibility + C immutability | 70 | Pointer machinery not needed |
| X-001 | MERGE B numeric pieces + C no-allocation rule | 75 | Inside view needs numbers; never split the median |
| X-002 | A | 85 | Worktree rule bars a replay checkout |
| X-003 | MERGE A/B | 75 | `.dev/` is absent in other projects |
| X-004 | A | 65 | No quantiles below the floor, with a coarser key instead |
| X-005 | B | 60 | Seed says only "must not parse hours"; the rest is #930's design |
| X-006 | MERGE A+B | 75 | Drop the clauses as an owner decision; C's hold is covered by B FR-8 |
| X-007 | MERGE A default, B gate | 65 | Headline ≠ sum unless the back-test picks E-A |
| A-001 | QUALIFY | — | Valid only in a process-stable window; add a date split |
| A-002 | QUALIFY | — | Predicted paths are a guess; score them against actual PR paths |
| A-003 | QUALIFY | — | B marks attribution UNVERIFIED; count coverage before relying on it |
| A-004 | REJECT | — | 47 of 567 PRs link an issue; `closedAt` fallback needed |
| A-005 | QUALIFY | — | Dead today (RC4), live after D5 decoupling |
| A-006 | REJECT | — | 4 and 16 were never set on active time; name the basis and re-test |
| A-007 | REJECT | — | #721 comment states `Complex / L`; prior claim comments carry hours |

## Unique contributions to carry

U-001 (modularity), U-002 (comparison), U-003 (isolation), U-004 (test-safe), U-005 (contract), U-006 (compliance), U-007 (thin-classes), U-008 (enforceable), U-009 (evidence), U-010 (bound), U-011 (dead-rule), U-012 (gate), U-013 (reproducibility; schema only, not the pointer), U-014 (safety).
