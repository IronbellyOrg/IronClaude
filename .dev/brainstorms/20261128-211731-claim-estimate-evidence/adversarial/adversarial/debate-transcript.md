# Adversarial Debate Transcript

## Metadata

- Depth: deep
- Rounds completed: 3 (Round 1 parallel statements, Round 2 sequential rebuttals, Round 2.5 invariant probe, Round 3 targeted final arguments)
- Convergence achieved: 100% of 32 diff points by the majority rule (28 unanimous, 4 two-of-three); see Convergence Assessment
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (labelled A, B, C under `--blind`; the sections below keep the labels only)
- Transcript assembly note: the round sections below are the advocates' files copied unchanged, in order (`round1-advocate-A/B/C.md`, `round2-advocate-A/B/C.md`, `invariant-probe.md`, `round3-advocate-A/B/C.md`); the Scoring Matrix and Convergence Assessment at the end are the orchestrator's.
- Taxonomy coverage: L1 (S-003), L2 (most points) and L3 (C-006, C-012, C-014, X-004, X-007, A-001, A-003) were all debated; no forced round was needed.
- Omissions: none; every advocate answered all 7 shared assumptions (A-001..A-007) in Round 1.

---

## Round 1

# Round 1 advocate: Variant A (architect persona)

Citations re-checked at commit 44e877319: `refs/claim.md:31,56,72,82`, `tests/skills/test_issue_protocol.py:895-927`, story `721.md:45`, `SKILL.md` (return-state fields), and a grep of `src/**/*.py` for `Effort estimate` (no hits).

## Position summary

A is the best skeleton for the design step. Its five parts (P1 to P5) with one-way data flow give the merged spec clean seams. Its anchoring removal is structural and grep-tested, and its launch-rule edit plan is pinned to the real test order. The merged spec should take in B's measured evidence and acceptance rule and C's record contract and snapshot operations.

## Steelman of B

B's strongest case is that it is the only variant that measured anything. RC2 shows 23 of 24 claim complexities equal the scout's guess. RC3 shows 5 complex claims at 16 hours or less. RC4 shows no simple or medium claim above 12 hours, so the hours clause never decided a feature's level on its own. RC5 shows 28 of 51 estimates exceed claim-to-close wall clock. Those findings turn the seed's suspicions into evidence.

B also declines to pick the headline rule in advance. E-A and E-B are chosen by a pre-registered acceptance rule: margin M, bias, and launch agreement, and "if no arm passes, ... the launch rule stays" (U-012). B also sees that the worker job titles reveal the routing outcome, and that the tier-2 fallback note must be added after the worker returns.

Critique:

- **Replay checkout is not allowed.** B's replay "on a checkout of `origin/integration` at claim time" is a new checkout. CLAUDE.md lists only four allowed internal temporary checkouts, and this is not one of them. A's `git show <commit>:<path>` needs none.
- **No component model.** B does not separate the table, the definitions, the lookup and the launch rule. FR-12 (installed path) has no owner part, and nothing says how a new time source is added. A covers that with its FR-5 adapter test.
- **Pieces sit in the header.** `Effort pieces:` is nested under the hours line, inside the header block that readers scan by key. A puts the breakdown in its own section.
- **The floor is hard-coded.** "n < 10" is written into FR-6, not kept as one constant the owner sets.

## Steelman of C

C's strongest case is that it is the only variant that writes the dataset as an engineering contract (U-013). It has typed fields, `schema_version`, a canonical `record_key`, `quality_flags` and source hashes. Rebuilds are byte-identical, snapshots cannot be changed once published, and the pointer swap is atomic: it survives failed and concurrent refreshes (FR-3, FR-8). C never lets a missing transcript become zero or wall clock (FR-4). It adds two safety rules: a re-claim never escalates an agent already launched, and unknown evidence never grants implementation (U-014). Its fixture, where changing only the scout guess leaves the result unchanged, is the best anchoring test of the three.

Critique:

- **(a) The table can be unreachable.** `.dev/estimation/claim/` is relative to the project. A claim run from any other checkout finds no snapshot and gets `unavailable`.
- **(b) It changes bug routing without saying so.** `Effort estimate: unavailable hours` deliberately triggers the unreadable fallback. At `refs/claim.md:82` that fallback runs before the bug check ("a bug whose hours cannot be read also gets `worktree`"), so every bug with no data loses `full`. C itself calls a forced conservative route "a separate launch-policy change".
- **(c) The subsystem definition is a judgment call.** "A coherent capability with its own behavioral contract" brings the model's guess back (A-002), and no grep or fixture can test it.
- **(d) The breakdown loses its numbers.** Pieces marked `not separately measured` drop the auditable worker breakdown (the inside view) that the seed asks for.
- **(e) The requirements are too coarse.** Ten FRs each bundle several behaviours, which blurs the acceptance criteria of a plan.
- **(f) The decisions have no IDs.** They are one prose paragraph, so Clay cannot answer them one at a time.

## Strengths claimed

1. **Seams.** The §1 table gives each part (P1 to P5) a "Changes when" column. Each decision D-1 to D-11 lands in exactly one part.
2. **Extension point.** §2 says "each source is an adapter emitting the same interval record". FR-5 proves that a new source needs no change to the aggregation code.
3. **Structural isolation.** §4 moves the definitions to `refs/estimate.md` because the Wave 4 text at `refs/claim.md:56` ("when `scout.md` sizes the issue `complex`") reveals the routing outcome. FR-17 greps for "First guesses", "sizes the issue" and "complex claim".
4. **Stable launch rule.** §6 labels Wave 5 step 3 in place. The order assertion `next_steps < start < boundary` (`test_issue_protocol.py:898-901`) and the pins at 908-916 then pass without edits (FR-20). The cutoff is edited last, after #772, and every restated copy is named.
5. **Contract evidence.** No `*.py` file under `src/` reads `Effort estimate`. The header change can only reach the Wave 5 text and the test pins (U-005).
6. **Follows repository rules.** The back-test replays with `git show` (§7). FR-28 keeps edits in the source tree, requires the sync to pass, and allows no `src/` path in installed primitives.
7. **Coarser-key fallback.** §3 step 2 keeps a thin class useful without inventing quantiles.
8. **One table for other issues.** §8 gives one constraint per issue. Its #930 source, "the plan task count", is the interim source named in story `721.md:45`.

## Weaknesses identified in B and C

1. B: its replay checkout breaks the CLAUDE.md worktree rule.
2. B: it has no part boundaries and no rule for adding a new source.
3. B: it hard-codes the floor of 10 in its requirements.
4. C: its project-relative table cannot be read outside one checkout.
5. C: `unavailable hours` changes bug routing without saying so.
6. C: its subsystem definition is a judgment call that cannot be tested.
7. C: it treats the counts as stale enrichment (§Overview), although B shows they can be read today.
8. C: its decisions are prose without IDs.

## Concessions

1. A analysed no data. B's RC1 to RC5 should replace A's §1 list of causes as the evidence.
2. A §5 lets the estimator read "issue body and comments". #721's own comment carries `Complexity / size: Complex / L` (A-007), so the isolation leaks.
3. A missed the tier-2 fallback prompt (`refs/claim.md:56`). Its "Handled by issue-worker-t2 ... tier1b is not available" line tells the worker it was routed as complex. B's fix, adding that note after the worker returns, is needed.
4. A fixes the headline (class p50) before the back-test. B's pre-registered E-A or E-B choice is the more honest approach.
5. A has no record contract, no reproducible rebuilds and no safe publishing. C's design for all three is needed.
6. A excludes every issue with no merged pull request. With sparse closing links (B: 47 of 567), that could exclude most of the sample.
7. A lacks C's tests for duplicate aggregate lines and legacy summaries.

## Per-point verdicts

| Point | Verdict | Conf | Reason |
|---|---|---|---|
| S-001 | MERGE: A's P1-P5 skeleton, B's RC1-RC5 as evidence | 75 | seams plus findings |
| S-002 | A | 75 | 28 grouped requirements, each one testable |
| S-003 | MERGE: union of A's and B's ID lists | 80 | B adds D2, D3, D9, D12, D13; A adds D-3, D-6, D-10, D-11 |
| S-004 | A | 85 | one row per issue, one constraint each |
| C-001 | MERGE: B's pre-registered E-A or E-B; A's coarser-key fallback and `Estimate check:` | 70 | evidence picks the rule |
| C-002 | MERGE: structural definition (A, B), gated by the owner (C, A's D-1) | 75 | breaks the hours-to-class loop |
| C-003 | MERGE: A's per-repository map and `unmapped:` listing; B's mirror and sync-copy rule | 80 | deterministic, fixture-testable |
| C-004 | MERGE: A's start precedence; B's `updatedAt` and first-commit fallback | 70 | covers watcher, Orca and re-claims |
| C-005 | MERGE: B's report-both-ends; C's separate populations and "ambiguous gives no end" | 65 | links are sparse (A-004) |
| C-006 | MERGE: min(g, T) (A, B); B's summed and union; C's null coverage and excluded waits | 75 | the three are compatible |
| C-007 | MERGE: B's installed path; C's manifest and immutable snapshots | 75 | reachable from every checkout |
| C-008 | MERGE: A's own section and `Estimate basis:`; B's piece subsystem and kind | 70 | key readers untouched, pieces richer |
| C-009 | MERGE: A's routing file and grep; B's title and fallback fix; C's invariance fixture | 80 | layered isolation |
| C-010 | MERGE: A's label, edit-last order and time basis; B's both-sides table; C's stored level | 80 | the three parts complement each other |
| C-011 | MERGE: B's arms, measures and margin M; A's `git show` and refuse-to-run guard | 80 | rigour that follows the repository rules |
| C-012 | A | 65 | named floor, coarser keys, no invented quantiles |
| C-013 | B | 90 | the only variant with measured findings |
| C-014 | MERGE: C's publishing rules; B's stored query, raw JSON and hash; A's adapters | 75 | reproducible and extensible |
| X-001 | MERGE: numeric pieces (A, B), labelled as estimates, not measurements (C) | 70 | keeps the breakdown auditable |
| X-002 | MERGE: A's `git show`; B's claim-time issue text from edit history | 80 | no checkout, no hindsight in the body |
| X-003 | B | 75 | installed path; never `src/`, never project-relative |
| X-004 | A | 70 | a thin class prints no quantiles (B agrees) |
| X-005 | MERGE: A's plan task count (story `721.md:45`); C's explicit state fields (in `SKILL.md`) | 60 | all three agree: never the hours line |
| X-006 | MERGE: drop the hours clauses, gated on D-1 approval | 75 | the owner approves the change |
| X-007 | MERGE: A's flagged gap under the class rule; B's equal sum under E-A only | 65 | follows from C-001 |

| A-NNN | Response | Reason |
|---|---|---|
| A-001 | QUALIFY | key or exclude classes by process window; snapshot date kept in the basis line |
| A-002 | QUALIFY | facts are predictions; the back-test compares predicted and actual subsystem counts |
| A-003 | QUALIFY | attribution through worktree and branch is a coverage field; null when it cannot be attributed (C) |
| A-004 | QUALIFY | also link through the `issue-<N>` branch-name convention; report the exclusion rate |
| A-005 | QUALIFY | dead under today's rubric (B RC4); it comes back only if D-1 removes the hour bands |
| A-006 | REJECT | a change of time basis needs rebased thresholds (A FR-22 names the basis) |
| A-007 | REJECT | #721's comment shows the leak; mask size statements in comments too |

## Unique contributions to carry

U-001 seams; U-002 comparison; U-003 isolation; U-004 stability; U-005 evidence; U-006 compliance; U-007 coverage; U-008 testability; U-009 evidence; U-010 bound; U-011 evidence; U-012 acceptance; U-013 reproducibility; U-014 safety.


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


# Round 1 advocate C

## Position summary

Use C as the data-integrity and operational backbone: unknown effort stays unknown, reference snapshots are immutable, and refreshed estimates cannot escalate an existing launch. Merge A's component boundaries with B's diagnostic evidence and comparative evaluation, without reintroducing unsupported hours (C, Data contract; FR-4, FR-8, FR-10).

## Steelman of A

A makes the strongest maintainability argument: five components separate acquisition, definitions, lookup and launch policy; adapters prevent new sources from changing aggregation (A §1–2, FR-5). Its separate definitions file addresses routing leakage structurally, and its stable Wave 5 label respects ordering and downstream ownership (A §4–5, FR-19). Its 28 requirements and dependency table are easier to audit than C's compact list (A §8–9).

## Steelman of B

B makes the strongest empirical argument: reported 23/24 scout-label agreement, clustered estimates and a redundant hours branch expose mechanisms rather than merely proposing architecture (B RC2–RC5). It correctly calls agreement “consistent with anchoring, not proof,” records re-claim timestamp mismatch, and compares inside-view, hybrid and median-only arms using error, bias and launch agreement (B RC2; Clock start; Back-test design). Its acceptance rule supplies a useful rejection path: no passing arm means no launch-rule change (B FR-21).

## Strengths claimed

1. **A real data boundary.** C specifies canonical keys, nullable finite values, schemas, provenance hashes, stable ordering, conflict handling and rejection counts. Repeated captured inputs produce identical bytes; arrival order cannot decide conflicts (C, Data contract; FR-2–FR-4). A §2 lacks these validation semantics; B FR-5 covers reproducibility without C's publication safeguards.
2. **Missingness cannot masquerade as effort.** Incomplete session coverage yields “null authoritative active hours”; elapsed time or zero cannot substitute (C, Back-test and operations; FR-4). This respects active-time requirements without pretending the seed's unconfirmed sources are complete (seed, Constraints; Known Context).
3. **Safe repeated operations.** C requires atomic publication, preservation of the previous snapshot after failure, and conflict checking before pointer changes (C, Back-test and operations; FR-8). Its no-restart/no-escalation rule preserves the live protocol's stored-level precedence (C FR-10; source `refs/claim.md`, Final output item 3).
4. **No fabricated decomposition.** “Never allocate a median arbitrarily across pieces” prevents a reference-class statistic becoming fictitious phase measurements (C, Script-readable contract). FR-5 makes the supported headline checkable against the pinned median.
5. **Boundary-based subsystems.** C counts behavioral contracts or persistent-state boundaries, not directory names (C, Complexity definition). That is stronger than assuming directory layout always captures architecture (A §4; B Subsystem).

## Weaknesses identified in A and B

1. **Sparse-data fallbacks recreate the original failure.** Without a sufficiently populated class, A's headline becomes the worker's breakdown total (A §3 step 3; FR-11). B E-A/E-B likewise permit unmeasured piece hours to govern routing (B Estimate method; FR-9–FR-10). C's unavailable state is safer than relabeling a guess “thin evidence” (C, Script-readable contract).
2. **B's wall-clock diagnostic is conditional.** RC5's 28/51 argument needs single-agent, post-claim, unchanged-estimate assumptions; B's Clock start and Risks acknowledge edited re-claims and parallel agents. Carry that diagnostic with flags, not as unconditional proof. C's planning-inclusive start and null partial coverage avoid treating timestamps as effort (C, Back-test and operations).
3. **Registries do not prove subsystem boundaries.** A's `unmapped:<folder>` fallback and B's “one folder always maps to one entry” can undercount multiple contracts in one directory (A §4; B Subsystem). Maps should support C's boundary definition, not replace it.
4. **Installed tables need population control.** A P2 and B FR-12 improve portability, but shipping a table does not establish suitability elsewhere. C forbids silent pooling and pins approved populations (C, Estimate method); A's Risks recognize cross-repository misapplication.
5. **B's probability candidate is premature.** B Launch rule permits it at n ≥ 10 without local calibration evidence for that boundary. C's non-goals exclude probability decisions; seed Enrichment describes comparable samples as a rough-range floor, not precise probabilities.

## Concessions (own weaknesses)

- C's ten FRs bundle independent checks; adopt A's grouped granularity and numbered decisions (C Requirements; A §9–10).
- C's fixed schema omits separate create/claim labels and claim-comment `updatedAt`; adopt B FR-1 and its re-claim warning.
- C's `unavailable hours` exercises the unreadable fallback but departs from the seed's numeric-line expectation. It needs an approved unavailable-value contract and compatibility fixtures, not a claim of unchanged syntax (C Script-readable contract; seed Constraints; source Wave 5 step 3).
- Thin-median routing eligibility remains unresolved; preserving the hours-coupled rubric pending approval also blocks a clean estimator (C Estimate method; Complexity definition; owner decisions).
- Project-local snapshots need an access/distribution plan across worktrees; A P2 and B FR-12 address installation more directly. C's capability definition needs executable examples (C Data contract; Complexity definition).

## Per-point verdicts

The 32-row denominator includes seven shared assumptions; their explicit responses follow separately. Confidence means confidence in the merge choice, not forecast accuracy.

| Point | Verdict | Confidence | Evidence reason |
|---|---|---:|---|
| S-001 | MERGE A+C | 96 | A §1 components organize C's Data contract. |
| S-002 | A | 97 | A §9 separates checks C FR-2–FR-10 bundle. |
| S-003 | A | 98 | A D-1–D-11 give decisions stable handles. |
| S-004 | MERGE A+C | 95 | A §8 inventory plus C Consumer obligations. |
| C-001 | C | 93 | C FR-5 median; no guess fallback like A FR-11. |
| C-002 | MERGE A+C | 92 | A §4 breaks circularity; C requires approval first. |
| C-003 | MERGE C+B | 88 | C boundaries define meaning; B FR-13 supplies map fixtures. |
| C-004 | MERGE C+B | 94 | C includes planning; B Clock start detects edited re-claims. |
| C-005 | C | 95 | C separates close-only populations and ambiguous linkage. |
| C-006 | MERGE C+B | 95 | C nulls incomplete coverage; B reports union and agent-hours. |
| C-007 | MERGE C+B | 86 | C approval/pinning; B FR-12 installed-path portability. |
| C-008 | MERGE C+A | 90 | C statuses/null pieces; A §3 separate breakdown section. |
| C-009 | MERGE C+A | 96 | C FR-5 behavioral isolation plus A FR-17 structural checks. |
| C-010 | MERGE C+A | 97 | C stored-level safety; A FR-19–FR-22 label/order/basis. |
| C-011 | MERGE B+C | 96 | B acceptance comparisons; C FR-9 forbids threshold-free success. |
| C-012 | C | 88 | C distinguishes descriptive thin data from no observations. |
| C-013 | B | 94 | B RC2–RC5 offer concrete, qualified diagnostic findings. |
| C-014 | C | 99 | C FR-8 preserves approved data on failure/conflict. |
| X-001 | C | 98 | C forbids invented numeric phase allocations. |
| X-002 | MERGE A+C | 96 | A §7 historical-file reads; C prohibits hindsight inputs. |
| X-003 | MERGE C+B | 86 | C project approval; B FR-12 avoids checkout-only lookup. |
| X-004 | C | 88 | C permits labeled descriptive medians, not certainty claims. |
| X-005 | MERGE A+C | 82 | A §8 task count for progress; C explicit state for permission. |
| X-006 | MERGE A+C | 93 | A removes circularity after C's approval gate. |
| X-007 | C | 97 | C total is reference statistic, pieces independent measurements. |
| A-001 | MERGE B+C | 93 | B process-age risk plus C population freeze need comparability checks. |
| A-002 | MERGE A+C | 90 | A facts block needs C provenance/flags for uncertain scope. |
| A-003 | C | 98 | C marks linkage unverified and active coverage nullable. |
| A-004 | C | 97 | C supports no-PR completion; ambiguity gives no authoritative end. |
| A-005 | MERGE B+C | 94 | B RC4 diagnoses redundancy; C defers policy change. |
| A-006 | MERGE A+C | 97 | A FR-22 names basis; C requires approved clock policies. |
| A-007 | C | 96 | C facts-only input excludes prior estimates; cover comments too. |

### Shared-assumption responses

- **A-001 — QUALIFY:** Require process comparability before pooling; B Risks identifies changed history, C Estimate method forbids incompatible-policy pooling.
- **A-002 — QUALIFY:** Scope is uncertain input, not observed truth; retain provenance and uncertainty using C's sources/quality flags.
- **A-003 — REJECT:** Attribution is not assured; C operations mark linkage unverified and partial authoritative hours null.
- **A-004 — REJECT:** C admits completed close without a PR and withholds an end for ambiguous links.
- **A-005 — QUALIFY:** Test independent effect first; B RC4 says historical hours added no feature-routing distinction.
- **A-006 — REJECT:** A §6 warns changing time basis changes the rule even when 16 remains unchanged.
- **A-007 — REJECT:** Diff A-007 identifies an anchoring comment; C's facts-only boundary must cover every input channel.

## Unique contributions to carry

- U-001 — separation
- U-002 — diagnostic
- U-003 — isolation
- U-004 — ordering
- U-006 — replay
- U-008 — enforcement
- U-009 — diagnosis
- U-010 — conditional
- U-011 — redundancy
- U-012 — rejection
- U-013 — integrity
- U-014 — idempotency



---

## Round 2

# Round 2 rebuttal: Variant A advocate

Every file:line below was re-read at commit 44e877319. On GitHub (read-only): #721's body and comments, and GraphQL `userContentEdits` on #721 (history is readable: the body has 0 edits, one comment has 2).

## 1. Criticisms of A

| # | From | Criticism | Response |
|---|---|---|---|
| 1 | B | A measured nothing and marked the Complexity field fill UNVERIFIED, although one query answers it | **Concede.** B's counts (73 closed issues carry the field, 46 of them completed) and RC1-RC5 replace A's §1-2 evidence. |
| 2 | B | The clock start, "earliest of, in precedence order", is ambiguous | **Concede.** Fix: the start is the earliest timestamp among the listed events. The order only breaks ties and names `start_kind`. A start before the claim comment is kept and flagged `pre-claim`. |
| 3 | B | A fixes the p50 headline before the back-test and has no branch for failure | **Concede.** Fixed in D1: p50 is one arm, adopted only through B's acceptance rule. When no arm passes, the launch rule stays (B FR-21). |
| 4 | B | Classes keyed on past labels inherit their upward bias | **Concede.** Fix: no class key uses a recorded label. Past records are keyed by the same lookup over their merged-PR paths; a new claim by its predicted paths; the back-test reports predicted against actual subsystem counts (A-002). |
| 5 | C | Falling back to the breakdown total when the class is thin passes a guess off as "thin evidence" | **Partly concede.** The label was wrong; the basis now reads `no adopted reference class: worker breakdown total`. **Counter:** the alternative, C's `unavailable`, is unreadable, and `refs/claim.md:82` sends that to `worktree` "first, so a bug whose hours cannot be read also gets `worktree`" (pinned at test line 907). The breakdown total is today's number, itemised, so no route changes. With coarser keys the fallback fires only when the repository has no table. |
| 6 | C | One registry entry can hide several contracts that share a folder | **Concede** the gap. Fixed in D5: each entry names its capability and boundary, and longer path prefixes split a folder into several entries. |
| 7 | C | Shipping a table does not show that it fits another repository | **Covered, now tightened.** A FR-9 already prints `no reference class for <repo>`. The table header now lists `repositories_covered`, and the lookup refuses any other origin repository. |
| 8 | C (X-001) | Numeric pieces are "invented allocations" | **Counter.** A's pieces are the worker's own estimates, written before any class figure exists (A §3 step 1). They are never shares of the median. D2 makes this structural. |

## 2. Updated view of B and C

**B.** Changed my mind on circular classes (now a rule) and on the undefined headline (D1 now gives an interim one). Unchanged: B has no part boundaries, and its probability form should be a reported arm only, since A and C list a calibrated-probability model as a non-goal.

**C.** Changed my mind on folders with several contracts, the population guard, and descriptive data for thin classes (D4). Unchanged:

- `unavailable` still sends bugs to `worktree`, which C itself calls "a separate launch-policy change".
- `not separately measured` pieces allow a summary with no numeric piece, which fails #721's acceptance criterion ("requires a per-piece hours breakdown", issue body).
- The pointer is not needed (D6).
- A capability judged on each claim cannot be grep-tested; C concedes it "needs executable examples".

## 3. Final positions (paste-ready rules)

**D1 Headline.** `Effort estimate` is always a number. Until the class-p50 arm passes the pre-registered acceptance rule, it is the breakdown `Total:`, and `Estimate basis:` shows the class line for information. After p50 passes, it is the p50 at the primary T of the most specific class key with n at or above the floor (type plus complexity, then complexity alone). When no key reaches the floor or the repository has no table, it is the breakdown total, with basis `no adopted reference class: worker breakdown total`.
*I expect C to disagree* (median always, else `unavailable`). B should accept: this is E-A until E-B passes.

**D2 Breakdown.** Every piece carries a number: the worker's own estimate, written before any class figure exists, because the orchestrator runs the lookup only after the estimate job returns; the class statistic is never divided among pieces. The heading says `worker estimate, not measured`. `Total:` is the sum of the pieces, never scaled to the headline; a total outside the class range adds `Estimate check:`.
*I expect C to disagree* (it allows `not separately measured`).

**D3 Non-numeric value.** Not allowed. `refs/claim.md:82` sends an unreadable value to `worktree` before the bug check, so `unavailable` would take every no-data bug off `full`. A conservative route for no-data claims needs its own explicit clause in the Launch level rule, approved by Clay (A D-6), with its own case for bugs.
*I expect C to disagree.*

**D4 Thin class.** A thin class prints `thin evidence (class <key>, n=<n>, observed <min>-<max> h)`. It shows no median and no quantiles, and it is never the headline. The lookup tries coarser keys before declaring a class thin.
*I expect C to disagree* (it allows a descriptive median).

**D5 Subsystem.** A subsystem is one entry in the repository's subsystem registry. Each entry has a name, a one-line capability, the contract or persistent state it owns, and its path prefixes. A source path, its tests, its sync copy, its plugin mirror and any doc that restates it all map to the source's entry. A change's count is the number of distinct entries matched by longest prefix among its paths. An unmatched path counts as `unmapped:<top folder>` and is listed. The capability is judged once, when the entry is added in a reviewed PR, never per claim. Tests: every entry has a non-empty capability and boundary; one folder counts 1; a source, its test and its mirror count 1; two entries in one folder count 2; an unmatched path is listed.

*I expect mild disagreement from C* (it judges the capability on each claim).

**D6 Table.** The class table is a file in the skill folder, read at `<skill base>/data/`, the same way the skill already runs `<skill base>/scripts/` (`SKILL.md:22`). The installer copies the whole skill folder (`install_skill.py:52`) and replaces an existing copy only with `--force` (`install_skills.py:102`). So the table changes only through a reviewed PR and a reinstall: git is the atomic publish, and the installed version is the pointer. Its header carries C's manifest fields (`schema_version`, source commit, dataset hash, snapshot date, `repositories_covered`, policies). It holds class totals only, with no issue numbers, and is rebuilt byte for byte from committed inputs. The per-record dataset stays in a project path (proposed `.dev/estimation/`) and is never read at claim time.

*I expect C to disagree* (it wants a project-relative snapshot with an atomic `current.json` pointer).

**D7 Anchoring channels.** Wave 4 splits: the accuracy job reads everything, as today; a separate estimate job, at one fixed tier whatever the scout guessed, reads only `estimate-input.md` (written by a deterministic filter) and `refs/estimate.md`. Tests: its input list holds none of the channels below, plus A FR-17's grep test and C's invariance fixture on the lookup.

| Channel | Evidence | Rule |
|---|---|---|
| Scout `First guesses` | `scout-report.md:35-38` | moved to a routing file only the orchestrator reads |
| Worker job titles and t1 description | `t1.md:21`, `t2.md:21`, `t1.md:3` ("complex claims") | routing clause deleted; the estimate job has its own neutral text |
| Wave 4 routing text, reached through the rubric link | `claim.md:56`; `issue-summary.md:8` | definitions move to `refs/estimate.md` |
| T2 fallback note | `claim.md:56`; `issue-summary.md:3` | the orchestrator adds the note after the worker returns; the template comment is deleted |
| Effort and complexity lines in the issue body | `issue-feature-complex.md:64-67` | masked by the filter |
| Complexity issue field | `create.md:36` | never fetched for the estimate job |
| Comments | fetched `claim.md:27`, read `claim.md:58` | comments with the claim marker (they carry `Effort estimate` and `Complexity`, `claim-comment.md:10-11`) or the accuracy-check marker are dropped whole. All others, such as #721's review comment `Complexity / size: Complex / L` (2026-11-24), go through the filter, which masks lines naming complexity, effort, size, hours or a T-shirt size |
| Earlier run files in `<D>` on a re-claim | Wave 0 reuses `<D>` | left off the input list |
| Analysis reports from the accuracy pass | `claim.md:60` | sent through the same filter |
| Spawn prompt | `claim.md:56` | carries the job, repo, number and the two paths only |

*I expect B to disagree in part* (its D8 leaves masking the body hours optional).

**D8 Back-test.** The primary split is rolling origin: each tested issue's table is built only from issues that ended before its claim time, so it sees neither itself nor the future. Leave-one-out is a sensitivity row only. Code is read with `git show <last origin/integration commit before the claim>:<path>`, with no checkout. The body and comments as of claim time come from GraphQL `userContentEdits` and each comment's `createdAt` (whether each edit holds the full text is UNVERIFIED). Scout facts keep only pull requests merged before the claim, then the D7 filter runs. An issue whose text cannot be rebuilt is reported separately and is not replayed.

*I expect B to disagree* (it makes leave-one-out primary, though it conceded era effects).

## 4. Changed verdicts

| Point | Old | New | Reason |
|---|---|---|---|
| C-001 | MERGE: B's E-A or E-B, chosen by the back-test; A's fallback and `Estimate check:` | MERGE: E-A is the interim headline; p50 only after it passes B's rule; the fallback is labelled honestly | B concession 3; C weakness 1 |
| C-003 | MERGE: A's map plus B's mirror rule | adds C's capability and boundary for each entry, matched by longest prefix | C weakness 3 |
| C-004 | MERGE: A's precedence plus B's `updatedAt` | the earliest event wins; the order only breaks ties | B weakness 1 |
| C-009 | MERGE: A's routing file, B's fallback fix, C's fixture | adds a separate fixed-tier estimate job and a comment filter | `claim.md:58`; #721's comment |
| C-011 | MERGE: B's rule, A's `git show` and refusal guard | adds rolling origin as primary, leave-one-out as sensitivity | A-001; B concession 7 |
| C-012, X-004 | A | MERGE: A's no point statistic plus C's n and observed min-max | C's descriptive point |
| C-014 | MERGE: C's publishing rules, B's hash, A's adapters | keeps C's schema, immutability and byte-for-byte rebuild; drops the atomic pointer | the installer makes the package version the pointer |


# Round 2 rebuttal: Variant B advocate

Re-checked read-only on 2026-11-28 at commit 44e877319: `refs/claim.md:27,56,58,60,82`; `SKILL.md:22`; `cli/install_skill.py:52`; `cli/install_skills.py:102`; #721 body line 27; story `721.md:12`. Also re-checked with `gh --repo IronbellyOrg/IronClaude`: 191 closed issues (109 completed, 81 not planned), 567 merged pull requests, the repository's label list, and GraphQL edit history on #721.

## 0. Data claims re-checked

| Claim | Holds? | Recount |
|---|---|---|
| Scout and summary agree in 23 of 24 claims | Holds, but weaker than stated | Only #512 differs. But 14 of the 24 are throwaway live checks (#452 and the 13 issues that each create one `ob-442/T*.txt` file), which any method calls simple. On the 10 real claims it is 9 of 10. |
| 28 of 51 estimates exceed the time from claim to close | Holds (complex 14 of 24, medium 10 of 18, simple 4 of 9) | Parallel agents break the bound only for summed agent-hours, never for the union of active time. Of the 46 issues with a linked merged pull request, only #517 merged before its claim, and #517 is not among the 28. One claim comment in 51 was edited; using the first claim's `createdAt` makes the window longer, so the bias runs the safe way. With the last linked merge as the end: 28 of 46. Two of the 28 are scratch probes (#452, #365), so 26 of 49 without them. 15 of 51 exceed twice the window. What remains assumed: no unrecorded work before the claim, and the hours meant elapsed agent time, not human-equivalent time (A-006). |
| 47 of 567 merged pull requests link an issue | The count holds; the denominator is wrong | Of the 51 claimed, completed issues: 25 have a closing reference, 40 a branch named `issue-<N>`, and 24 a closing keyword in the body. 46 have at least one of the three. Only #452 and #407 have no linked pull request at all. |
| Medium estimates are only 6, 8 or 12 (ten at 8); no simple or medium estimate is above 12; 5 complex estimates are 16 hours or less | Hold | #390, #512, #571, #638, #826 |

Edit history: on #721's edited comment, each `userContentEdits.diff` holds that version's full text (193 and 192 characters), and the oldest version's `editedAt` equals the comment's `createdAt`. This was checked on one comment only.

## 1. Criticisms of B

| # | From | Criticism | Response |
|---|---|---|---|
| 1 | A | The replay checkout breaks the worktree rule | Conceded in Round 1. Use `git show <commit>:<path>`. |
| 2 | A | B has no part boundaries | **Concede.** Adopt A's P1-P5. B's FR-12 belongs to P2, and FR-13 and FR-14 to P3. |
| 3 | A | The pieces sit inside the header | **Concede.** Give them their own section, keeping B's subsystem id and kind for each piece (D2). |
| 4 | A | The floor of 10 is hard-coded | **Concede.** One named constant in `refs/estimate.md`, set by Clay. |
| 5 | A (Round 2) | The probability form | **Concede.** It is a reported back-test arm only, never a launch input. |
| 6 | C | E-A lets unmeasured piece hours decide the route | **Partly concede:** under E-A the route still rests on a guess until an arm passes. **Counter:** today's route already uses one unmeasured number (`claim.md:82`). E-A uses the same quantity, itemised and kept from the scout's guess, so no route changes. C's `unavailable` sends every bug without data to `worktree` (D3). |
| 7 | C | The wall-clock check is conditional | **Counter with data.** The recount in §0 tested the parallel-agent, pre-claim and re-claim assumptions, and none of them explains the 28. The time-basis assumption remains, which is why FR-11 names the basis. |
| 8 | C | "One folder always maps to one entry" can undercount | **Concede.** Longest-prefix entries can split a folder, and each entry names its capability and boundary (D5). |
| 9 | C | A shipped table needs population control | **Concede.** The table header lists `repositories_covered`, and the lookup refuses any other origin. |
| 10 | B (self) | D8 left masking the body hours optional | **Withdrawn.** The body hours are always masked (D7). |

## 2. Updated assessment

**A.** A's Round 2 now agrees with B on the headline (E-A in the meantime) and adds what B lacked: parts, a separate estimate job at one fixed tier, and rolling origin. A's installer facts are correct (`install_skill.py:52` copies the whole folder). We still differ on three points. (a) The arm adopted must be the full rule that ships: p50, then coarser keys, then the breakdown total. Arm C, "class p50 alone", has no fallback and cannot ship. (b) Each piece needs a subsystem id, so that the back-test can score predicted against actual subsystems (A-002). (c) `install_skills.py:102` skips a skill that is already installed unless `--force` is given, so an out-of-date table goes unnoticed unless the basis line shows its date.

**C.** C's strengths stand: the record schema, null in place of zero, immutable rebuilds, and the rule that a re-claim never escalates an agent. I changed my mind on giving each registry entry a capability and on population control. C is still wrong on four points:

- `unavailable` changes routing (D3).
- `not separately measured` pieces fail #721's acceptance criterion ("requires a per-piece hours breakdown", body line 27).
- The table lives at a project-relative path.
- The pointer is unnecessary.

C called the issue counts "not a refreshed inventory"; they are now refreshed, and 191, 109 and 81 all hold.

## 3. Final positions (paste-ready)

**D1 Headline.** `Effort estimate` is always a number. Until a class-based arm passes the pre-registered acceptance rule, it is the breakdown `Total:` (E-A). After an arm passes, it is the p50 at the primary T of the most specific class key with n at or above the floor (type plus complexity, then complexity alone). When no key reaches the floor, it is the breakdown total, with basis `no adopted reference class: worker breakdown total`. The back-test adopts exactly this whole rule as one arm, for all classes or none.
*Versus A:* the same rule. A's "after p50 passes" must mean this whole rule, not arm C.

**D2 Breakdown.** Every piece carries a number: the worker's own estimate. The estimate job writes it before the orchestrator runs the lookup, and the job's input list contains no table path. Each line has the form `- <subsystem id> | <kind> | <h> hours | <text>`, under `## Effort breakdown (worker estimate, not measured)`. `Total:` is the sum of the pieces and is never scaled. A total outside the class range adds `Estimate check:`. Test: changing only the table leaves every piece unchanged.
*Versus A:* B adds the subsystem id and kind on each piece.

**D3 Non-numeric value.** Not allowed. `claim.md:82` checks readability first, "so a bug whose hours cannot be read also gets `worktree`". `unavailable` would also take simple and medium features of 16 hours or less off `full`. The breakdown total always exists, so no claim ever needs an unreadable value. A conservative route for claims without data needs its own Launch level rule clause, approved by Clay. *Agree with A.*

**D4 Thin class.** No median. After the coarser keys are tried, a thin class prints `thin evidence (class <key>, n=<n>, observed <min>-<max> h)`, and a thin class is never the headline. *Agree with A.*

**D5 Subsystem.** Take A's Round 2 D5 as written, and add one rule. Past records are counted from their merged pull request paths, and a new claim from its predicted paths, with the same lookup. The back-test reports the unmapped share and compares predicted with actual counts. *Agree.*

**D6 Table.** Take A's D6 as written:

- The table lives at `<skill base>/data/`; `SKILL.md:22` resolves that for both the installed copy and the dev copy.
- Git is the publish step, and the header carries a manifest.
- The table holds class totals only.
- The per-record dataset lives under `.dev/estimation/` and is never read at claim time.

Add: `Estimate basis:` always prints the snapshot date and the source commit, because `install_skills.py:102` keeps an old copy unless `--force` is given. No pointer file.

**D7 Anchoring channels.** Take A's closed input list and channel table, and add these rules:

- **Iteration story files.** `stories/721.md:12` reads `complexity: Complex; size: L`. A story file is never on the input list, and any excerpt from one passes through the filter.
- **Analysis depth.** `claim.md:60` runs `--depth deep` "when complex", so a report's depth can reveal the route. The filter masks depth markers, or the accuracy job always uses one fixed depth (Clay decides which).
- **Body hours.** The `Effort Estimate (hours)` line in the issue body is always masked.
- **Labels.** The repository has no size labels today, so labels need no rule.

**D8 Back-test.** Rolling origin is the primary split (A), and leave-one-out is a sensitivity row. Add a guard: the pre-registration names a minimum number of tested issues whose class reaches the floor. Below that number the class arm is `not evaluable` and the launch rule stays (B FR-21). The reason: active time here starts on 2026-11-16, and only 29 of the 51 claims came after that date. The other inputs to the replay:

- The claim-time issue text comes from GraphQL edit history plus each comment's `createdAt`.
- Code is read with `git show` at the last `origin/integration` commit before the claim; `integration` is the default branch.
- Scout facts keep only pull requests merged before the claim.
- The clock end comes from a closing reference, an `issue-<N>` branch or a closing keyword, and the record flags which one.

*Versus A:* B adds the guard.

## 4. Changed verdicts

| Point | Old | New | Reason |
|---|---|---|---|
| A-004 | REJECT | QUALIFY | 46 of 51 link a merged pull request through three channels; the 5 others fall back to `closedAt`, flagged |
| C-005 | MERGE: B reports both ends, C keeps separate populations (links sparse) | MERGE: merge end primary through three channels, `closedAt` beside it, close-only issues as their own population | recount in §0 |
| C-001 | MERGE: A's p50 default, B's arms decide | E-A in the meantime; the whole class rule only through the acceptance rule | D1 |
| C-008 | MERGE: includes C's `unavailable` | drops `unavailable`; subsystem id and kind in A's section | `claim.md:82` |
| C-003 | MERGE: B's mirrors, A's unmapped listing | adds C's capability and boundary for each entry, matched by longest prefix | C weakness 3 |
| C-009 | MERGE: A's grep, B's fallback note, C's prior-hours exclusion | adds the fixed-tier estimate job, the story-file and depth channels, and body hours always masked | D7 |
| C-011, X-002 | B (plus A) | rolling origin primary, leave-one-out as sensitivity, plus the guard | A-001 |
| C-012, X-004 | A | A plus observed min-max | A Round 2 |
| C-013 | B (90) | B (80) | 14 of the 24 agreeing claims are trivial |
| C-007 | MERGE: A/B installed path, C's manifest | adds the date and commit to the basis line | `install_skills.py:102` |


# Round 2 rebuttal: Variant C advocate

Citations: A/B/C mean `blind/variant-*.md`; R1/R2 mean the corresponding advocate files. Skill paths are relative to `src/superclaude/skills/sc-issue-protocol/`; installer paths are relative to `src/superclaude/cli/`.

## Steelman and responses to criticisms

**A's strongest case** is compatibility: an honest, separately labelled worker estimate preserves numeric consumers while reference evidence is evaluated. Its revised registry makes capability boundaries reviewable rather than claim-time improvisation (A-R2 D1–D5). **B's strongest case** is testing the complete shipping rule, including fallbacks, rather than approving a median-only experiment and deploying something else (B-R2 §2, D1).

I respond to every criticism of C, grouping repetitions across rounds:

- **Unreachable project table** (A-R1 a; B-R1 §Critique; both R2 D6): concede. Acquisition records can stay project-local; claim lookup must use the resolved skill folder, with repository/population checks. D6 replaces C's runtime project pointer.
- **Unreadable hours change bug routing** (A-R1 b; both R2 D3): concede the effect and withdraw the proposal. Independently checked `refs/claim.md:82`: unreadability precedes bug handling; `tests/skills/test_issue_protocol.py:905–907` explicitly pins that order. C acknowledged the fallback, but failed to separate its deliberate conservative policy from compatibility.
- **Capability is untestable judgment** (A-R1 c; B-R1 §Critique; both R2 D5): partly concede. C never required fresh boundary invention on every claim, but supplied no executable mapping. Adopt reviewed boundary descriptions plus deterministic path lookup, not folders alone.
- **Numberless pieces fail the requirement** (A-R1 d; B-R1 §Critique; both R2 D2): concede. I incorrectly required measurements for a forecast breakdown; the owner's requirement is per-piece hours (`stories/721.md`, Decided block). Independent worker estimates are legitimate if labelled, not disguised as measured allocations.
- **Coarse FRs and unnumbered decisions** (A-R1 e/f; B-R1 weaknesses 8): concede; split C's bundled checks into A-style atomic requirements and numbered decisions (A §9–10).
- **Unrefreshed counts/no analysis** (A-R1 weakness 7; B-R1 §Critique; B-R2 §2): concede the missed investigation. Use B's refreshed evidence with its R2 qualifications, not my stale disclaimer; those online counts remain B's measurements, not independently recounted here.
- **Median chosen before evaluation** (B-R1 §Critique): concede; D1 requires acceptance of the complete rule. Historical labels also cannot define training classes uncritically: recompute structural keys under one frozen registry/policy (B Risks; A-R2 response 4).
- **Pointer overengineering** (B-R1 weakness 9; both R2 D6): concede the runtime pointer is unnecessary for a git-versioned table. Counter the claim that reinstall is atomic: `install_skill.py:46–55` deletes the old folder before copying and can fail afterward. D6 keeps validation without inventing an installer redesign.

## Updated assessment

A now supplies a workable numeric contract, a reviewed capability registry, population guards and chronological replay; these answer my main R1 objections (A-R2 D1–D8). B improves the evidence by separating trivial probes, correcting the linkage denominator, and retaining the unrecorded-pre-claim/time-basis assumptions; my blanket wall-clock objection narrows accordingly (B-R2 §0). Neither empirical upper bounds nor historical label agreement alone establish active effort or anchoring causation (B RC2; B-R2 §0).

## Final paste-ready rules

### D1 — Headline

Until the complete reference-class rule passes the pre-registered acceptance gate, print the independent breakdown total as `Effort estimate`, explicitly labelled worker estimate; afterward print the approved primary-clock p50 for the most specific approved class reaching the floor. Try approved coarser keys; if all are thin or no admissible table/data exists, print the breakdown total with `no adopted reference class: worker breakdown total`, never claim it is measured evidence.

**Versus A/B:** agree with B's whole-rule gate; A's “p50 passes” must include fallbacks, not merely the median-only arm (B-R2 D1).

### D2 — Pieces

Every applicable piece carries finite nonnegative estimated hours, subsystem id, kind and scope rationale under `Effort breakdown (worker estimate, not measured)`; their arithmetic sum is `Total`. Produce these before class lookup, deny the worker table access, never allocate or scale the class statistic across pieces, and test that table-only changes leave pieces unchanged.

**Versus A/B:** agree with B-R2 D2, including identifiers; withdraw C's measurement-only restriction (C Script-readable contract).

### D3 — Unavailable

Do not emit a nonnumeric aggregate: reserve `unavailable` for evidence metadata and use D1's numeric fallback; malformed/missing aggregate inputs still follow the existing unreadable-input rule. Any proposal to route unavailable evidence differently requires explicit launch-policy approval and bug/feature fixtures.

**Versus A/B:** agree. With no explicit override, unreadable bugs and features both get `worktree`; readable bugs get `full`, and readable features follow complexity/hours (`refs/claim.md:82`; test above).

### D4 — Thin classes

After approved coarsening, print the class key, n, observed minimum–maximum and evidence gaps, but no median or quantiles below the frozen sample floor; this descriptive line never supplies the headline.

**Versus A/B:** agree; withdraw C's thin median because it would expose the very point statistic barred from routing (A/B-R2 D4; C Estimate method).

### D5 — Subsystems

A subsystem is a reviewed registry entry naming one capability and its contract/state boundary, with longest-prefix path mappings; source, supporting tests, docs, sync copies and mirrors share its id. Count distinct matched ids, allow multiple boundary entries within one folder, list/count unmatched paths as `unmapped:<top folder>`, and test those cases plus predicted-versus-completed-path counts.

**Versus A/B:** agree with their revised definitions; capability semantics belong in registry review, not ad hoc claim judgment (A-R2 D5; B-R2 D5).

### D6 — Publishing

Read the approved aggregate-only table from `<skill base>/data/`, never a project dataset path; publish reviewed git-versioned, hash-identifiable immutable snapshots, retaining raw records/rejects locally and naming schema, population, policies, date and source commit. Validate and pin the entire table once per claim, treat missing/invalid/unsupported tables as unavailable evidence under D1, and never rebuild during claiming or replace approved evidence with a failed generation.

**Versus A/B:** accept no runtime pointer, but reject “git is the atomic publish” as an installed-filesystem guarantee: delete-then-copy is observable (`install_skill.py:46–55`). Pinning validated content avoids mixed reads without expanding this issue into installer repair.

### D7 — Anchoring

The fixed-tier estimator receives only a validated facts projection and neutral definitions; all prose-bearing channels pass the same size/complexity/prior-hours scrub, and unapproved channels are inaccessible. Route-only information remains orchestrator-only; lookup receives structured scope, registry and approved table, while original estimates remain evaluator-only.

Channel rules (A-R2 D7; B-R2 D7; C Anchoring removal):

- **Issue title/body/comments, edit history, linked discussions:** scrub prior estimates; drop earlier claim/accuracy summaries whole.
- **Issue fields, labels, project metadata, iteration stories/plans:** exclude size/complexity metadata; sanitize necessary requirements excerpts.
- **Scout guesses, worker titles/descriptions, tier/fallback notes, dispatch prompts:** exclude routing explanations; add fallback notes only afterward.
- **Accuracy/analysis reports:** project facts only; remove depth markers and route-derived commentary (`refs/claim.md:56–60`).
- **Code/docs/comments, PR/commit titles/bodies, search/tool results:** supply verified scope excerpts, not unfiltered estimate-bearing prose.
- **Earlier run files, parent conversation, memory and other generated artifacts:** no inherited context or unrestricted retrieval; reconstruct the approved input afresh.

**Versus A:** extend its closed list to retrieval/context channels. **Versus B:** reject “labels need no rule”; today's absence of size labels cannot guarantee tomorrow's isolation (B-R2 D7). Test invariance across every channel, not just scout lines (C FR-5).

### D8 — Replay

Use rolling-origin evaluation: each training observation must have completed before the tested claim, with leave-one-out only a sensitivity analysis; pre-register minimum evaluable coverage and declare insufficient coverage `not evaluable`. Read historical code without checkout, reconstruct issue/comment versions at claim time from verified edit history and creation times, filter through D7, and exclude unreconstructible inputs from primary replay with explicit counts.

**Versus A/B:** agree with B's coverage guard; one successful edit-history example does not establish every historical version's availability (B-R2 §0, D8).

## Changed R1 verdicts

| Point | Old | New | Reason |
|---|---|---|---|
| C-001 | C median | D1 whole-rule gate/fallback | Avoid preselecting winner |
| C-008, X-001 | C nullable pieces | D2 numeric forecasts | Forecast is not measurement |
| C-007, X-003 | Installed/project combination | D6 installed-only lookup | Portability |
| C-012, X-004 | C thin median | D4 no point statistic | Avoid headline leakage |
| C-014 | C pointer safeguards | D6 git snapshot/validation | No runtime refresh needed |
| X-007 | Reference total only | Headline may equal piece total | D1 fallback |
| C-009 | Structural isolation plus fixture | D7 all-channel isolation | Context/retrieval also leak |

## C requirements still essential

- **Canonical keys, nullable authoritative hours, rejection accounting and reproducible bytes:** prevent incomplete evidence becoming zero or silently disappearing (C Data contract, FR-2–4).
- **Partial coverage cannot become authoritative active effort:** neither elapsed time nor a completion heartbeat fills missing sessions (C Back-test and operations).
- **Legacy/duplicate-aggregate validation and no re-claim escalation/restart:** preserve parser and permission safety independently of estimate quality (C FR-6, FR-10; test `test_issue_protocol.py:923–925`).

These were C's distinct requirements in the original variants; later adoption does not make them dispensable. No source changed and no tests ran; installer failure behavior was inspected, not exercised.



---

## Round 2.5: Invariant Probe (fault-finder, not an advocate)

# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | The subsystem registry version used to key the table's past records is the same version the claim-time lookup uses to key the new claim | UNADDRESSED | HIGH | A-R2 D6 header lists schema_version, source commit, dataset hash, snapshot date, repositories_covered and policies, but no registry hash; C-R2 "Median chosen before evaluation" freezes one registry only for training; the registry changes through its own reviewed PR (A-R2 D5) while the table changes only on reinstall (install_skills.py:102-104). After p50 adoption a renamed or split entry silently moves a claim to another class key and another p50, with no mismatch check |
| INV-002 | state_variables | The estimate job and the lookup read the same skill version (definitions, floor and table together) | UNADDRESSED | MEDIUM | Workers read refs from "the installed copy first" (issue-worker-t1.md:21, issue-worker-t2.md:21), while the orchestrator's lookup reads `<skill base>`, which SKILL.md:22 defines as whichever copy holds the loaded SKILL.md (installed or project .claude); in a dev checkout the estimate job can read an old refs/estimate.md while the lookup reads a new data/ table, so floor, class keys and definitions disagree within one claim |
| INV-003 | state_variables | Once a class arm passes the acceptance rule, the adopted state stays valid across later table rebuilds | UNADDRESSED | MEDIUM | A-R2 D1 and B-R2 D1 switch the headline "after an arm passes" but name no stored adoption flag or where it lives (refs/estimate.md or the table header); D6 rebuilds the table through a reviewed PR with no rule that a rebuilt table must pass the acceptance rule again, so a rebuild can change every class p50 (and routes via claim.md:82) without re-acceptance |
| INV-004 | state_variables | estimate-input.md always reflects this run's filtered issue text, including on a re-claim | UNADDRESSED | MEDIUM | `<D>` is reused on a re-claim (claim.md:19, claim.md:43 "re-claim is allowed and idempotent"); A-R2 D7 keeps earlier run files off the input list, but estimate-input.md is itself on the list and is an earlier-run file whenever the filter fails or exits early; no rule deletes or versions it before the filter runs, and Wave 4 retries only a "missing or empty file" (claim.md:64), so a stale non-empty file passes |
| INV-005 | state_variables | The recorded claim estimate pairs with the level the agent was actually launched at | UNADDRESSED | LOW | A re-claim edits the claim comment in place (claim.md:93) with the new Effort estimate, while the final output keeps the stored level ("the stored level wins", claim.md:147); B FR-1 records updatedAt and C FR-10 preserves the level, but the back-test's launch-agreement measure (variant B Back-test, Measures) would pair a re-claim estimate with a level derived from the first claim's estimate |
| INV-006 | guard_conditions | Every repository the skill runs in has a subsystem registry | UNADDRESSED | HIGH | A-R2 D5: "An unmatched path counts as `unmapped:<top folder>`" and counts toward the total; variant A D-3 left the no-map fallback open and no Round 2 rule closes it; the skill is installed globally and runs in other projects (CLAUDE.md installed-primitives rule), so a change to src/x.py plus tests/test_x.py counts unmapped:src and unmapped:tests = 2 = "more than one subsystem" (claim.md:72) = complex, and a feature gets worktree (claim.md:82) |
| INV-007 | guard_conditions | Every piece of the breakdown is a readable number, so Total and the headline always exist | UNADDRESSED | MEDIUM | D3 in all three Round 2 files bans a non-numeric aggregate, but no rule validates pieces or recomputes Total before Wave 5; a piece written "8-12 hours" or "TBD" leaves Total uncomputable, the Effort estimate line becomes unreadable, and claim.md:82 sends the claim to worktree first, so a bug loses full: the same effect as C's `unavailable` that all three advocates rejected; Wave 4 retries only a missing or empty file (claim.md:64) |
| INV-008 | guard_conditions | The breakdown has at least one positive piece | UNADDRESSED | MEDIUM | C-R2 D2 allows "finite nonnegative" pieces; an empty piece list sums to 0; `- Effort estimate: 0 hours` matches A FR-8's regex `^- Effort estimate: [0-9]+(\.[0-9]+)? hours$`; claim.md:82 then gives full to a simple or medium feature of 16 hours or less. No minimum piece count or positive-total check is stated |
| INV-009 | guard_conditions | The thin-evidence floor is set, and only one source decides whether a class is thin | UNADDRESSED | LOW | B-R2 concession 4: "One named constant in refs/estimate.md, set by Clay"; A FR-24 refuses the back-test without thresholds, but nothing says what the claim-time lookup does while the floor is unset; variant C's distribution entries carry a precomputed `thin` field that can disagree with the floor in refs/estimate.md once either changes |
| INV-010 | guard_conditions | The comment and body filter removes prior estimates without removing requirements | UNADDRESSED | MEDIUM | A-R2 D7 masks every line "naming complexity, effort, size, hours or a T-shirt size"; an issue whose subject is hours or complexity (#721 itself, the 16-hour line, a `--size` flag, a timeout in hours) loses its requirement lines, while "about two days", "story points: 5" or a bare "L" pass a word filter; only C's invariance fixture on the scout guess is specified, with no precision or recall test of the filter |
| INV-011 | guard_conditions | The origin repository compares reliably with the table's repositories_covered | UNADDRESSED | LOW | A-R2 response 7: "the lookup refuses any other origin repository"; origin_repo.py prints owner/repo as written in the remote URL and compares case-insensitively only when checking the claim argument (origin_repo.py:135); Orca records the project in lower case (CLAUDE.md Orca note, `github:ironbellyorg/ironclaude`); no case-folding or rename rule is given for the refusal |
| INV-012 | guard_conditions | The claim-time issue text can be rebuilt, and an incomplete rebuild is detected | UNADDRESSED | MEDIUM | B-R2 §0 verified full-text diffs on one comment only; C-R2 D8 excludes "unreconstructible" inputs but gives no test for incompleteness; GraphQL connections return at most 100 nodes per page, so more than 100 comments or edits need pagination the consensus never mentions; GitHub lets authors delete edit-history revisions, which makes the oldest remaining version look like the original; title edits are not in userContentEdits |
| INV-013 | guard_conditions | The headline is never a non-numeric value, so a claim without data keeps today's bug routing | ADDRESSED | HIGH | A-R2 D3, B-R2 D3 and C-R2 D3 all ban a non-numeric Effort estimate and fall back to the breakdown total; claim.md:82 checks readability before the bug rule, pinned by test_issue_protocol.py:905-907 |
| INV-014 | count_divergence | Simple, medium and complex stay three distinct classes once hour bands are removed | UNADDRESSED | HIGH | The rubric separates simple and medium only by hours ("up to 4 hours" versus "over 4 and up to 16 hours", claim.md:70-71); the structural definition is subsystem count plus security and data-migration flags (A-R2 D5, variant A §4, variant B D5), which yields only complex versus not complex; consumers still need three words: chains.md Feature medium and Bug medium rows, tiers.md:58 (medium to tier1b), create.md depth map (standard = Medium), the Complexity field options, and the type-plus-complexity class key |
| INV-015 | count_divergence | A Total that is mathematically 16 compares as 16 against the 16-hour line | UNADDRESSED | MEDIUM | claim.md:82 splits at "16 hours or less" versus "over 16"; A-R2 D2 makes Total the sum of the pieces but names no rounding rule and no owner of the addition (worker arithmetic or script); in binary floating point 4.4 + 5.7 + 5.3 + 0.6 sums to 16.000000000000004 (checked with uv run python), which matches A FR-8's regex and reads as over 16, flipping full to worktree; A FR-10 "pieces add up" sets no tolerance |
| INV-016 | count_divergence | The boundary at exactly 16 hours is inclusive on the full side and consistent across the restated copies | ADDRESSED | MEDIUM | claim.md:82 "16 hours or less" and "over 16 hours"; test_issue_protocol.py:908-915 pin both sentences; variant A FR-20 keeps 895-927 unedited until the cutoff step and FR-21 changes every restated copy in one commit; variant C tests below, at and above 16 |
| INV-017 | count_divergence | A class key with n exactly at the floor is evaluated in the back-test as the same key that ships | UNADDRESSED | MEDIUM | A-R2 D1 uses "n at or above the floor"; under the leave-one-out sensitivity row a class at exactly the floor has n-1 for its own members, so the specific key is thin in the back-test but used in the shipped table; under rolling origin early tested issues see fewer records, so a key that reaches the floor only in the final table is never evaluated; B-R2 D8's guard counts tested issues whose class reaches the floor, not whether the tested key equals the shipped key |
| INV-018 | count_divergence | Predicted subsystem counts (new claims) and actual counts (past records) are drawn from the same path universe | UNADDRESSED | HIGH | B-R2 D5 keys past records by merged-PR paths and new claims by predicted paths; merged work carries `.dev/tasks/` packages (CLAUDE.md: `.dev/tasks/` is always staged; git log on origin/integration shows commit 303bea45e adding `.dev/tasks/done/TASK-WF-design-20261126-184601/...`), which A-R2 D5 counts as unmapped:.dev, plus test files and mirrors the estimator rarely predicts; training records therefore sit at higher counts than the claims looked up against them |
| INV-019 | count_divergence | A small change in class n does not change many routes at once | UNADDRESSED | MEDIUM | A-R2 D1 falls back from type plus complexity to complexity alone; one added record that lifts a key from floor-1 to floor switches every claim of that type to a different p50; after adoption the headline is a per-class constant, so the 16-hour comparison (claim.md:82) becomes a per-class switch that one record can flip; no hysteresis or re-acceptance rule exists |
| INV-020 | collection_boundaries | A thin class printing observed min-max shows no point statistic and no single issue's hours | UNADDRESSED | MEDIUM | A-R2 D4 and B-R2 D4 print `observed <min>-<max> h` and "no median"; at n=1 min equals max, which is the single record's hours, and at n=2 the midpoint of min and max is the median; A-R2 D6 says the table holds "class totals only, with no issue numbers", yet a rare key such as bug plus complex with n=1 exposes one identifiable issue's active hours |
| INV-021 | collection_boundaries | A class key with n=0 at every coarser level has a defined output | UNADDRESSED | LOW | The thin format `thin evidence (class <key>, n=<n>, observed <min>-<max> h)` (A-R2 D4) has no min or max at n=0; A FR-9's `no reference class for <repo>` covers only an uncovered repository; C-R2 D3 keeps `unavailable` only "for evidence metadata" without a format; a new structural class in a covered repository hits this case |
| INV-022 | collection_boundaries | A missing table, or a table with no rows, still yields a numeric headline | ADDRESSED | MEDIUM | A-R2 D1: "When no key reaches the floor or the repository has no table, it is the breakdown total, with basis `no adopted reference class: worker breakdown total`"; B-R2 D1 and C-R2 D1 state the same fallback; A FR-9 adds `no reference class for <repo>` |
| INV-023 | collection_boundaries | Every claim predicts at least one changed path, so a subsystem count of zero never occurs | UNADDRESSED | MEDIUM | A-R2 D5 defines the count as distinct entries among the change's paths; a research issue, a question, or an issue whose accuracy verdict is out_of_date because the work already landed (claim.md:59) predicts no paths and gets count 0, which no complexity rule maps (claim.md:70-72 has no zero case and the consensus adds none) |
| INV-024 | collection_boundaries | Several earlier claim and accuracy comments on one issue never reach the estimator | ADDRESSED | MEDIUM | A-R2 D7 drops whole every comment with the claim or accuracy-check marker, whoever wrote it; C-R2 D7 drops earlier claim and accuracy summaries whole; claim.md:30 still picks the latest marked comment by the current login for editing |
| INV-025 | collection_boundaries | The replayed scout sees the same pre-claim pull requests the live claim saw | UNADDRESSED | MEDIUM | claim.md:28 lists pull requests merged since createdAt with `--limit 200`; A-R2 D8 and B-R2 D8 then keep "only pull requests merged before the claim", a post-filter; for an issue created long before its claim the live run saw the 200 newest pre-claim merges, while a later replay sees the 200 newest overall, and every post-claim merge displaces one pre-claim PR (65 merge commits reached origin/integration between 2026-11-04 and 2026-11-28 alone); the search must bound the merge date at the claim time instead |
| INV-026 | interaction_effects | Dropping hour bands and stating an active-time basis leave launch routes unchanged until the edit-last 16-hour step | UNADDRESSED | HIGH | Variant A §6 step 2 changes the definitions with "cutoff still 16", and variant A §6 itself says "keeping 16 while changing the basis changes the rule"; B FR-11 states hours mean active working time; B RC5 shows 28 of 51 estimates exceed claim-to-close wall clock, so active-time estimates fall; B RC4 shows the 16-hour clause becomes the only hours gate once complexity drops its hour bands (claim.md:72, claim.md:82); together these move features from worktree to full before #772 says what Full means |
| INV-027 | interaction_effects | Splitting Wave 4 leaves one consistent owner for the Complexity, Effort estimate and spec-route lines | UNADDRESSED | MEDIUM | claim.md:61 has the accuracy worker write type, complexity, effort and the spec-route line (design only for Simple or Medium); A-R2 D7 splits Wave 4 into an accuracy job and an estimate job but names no owner for these lines; if the accuracy worker, which reads the scout guess (claim.md:56-58), still writes them and the orchestrator later writes the lookup's word, spec-route can contradict the final complexity, or the summary carries two Complexity lines, which C FR-6 treats as invalid |
| INV-028 | interaction_effects | An estimate job limited to estimate-input.md and refs/estimate.md can still produce the predicted paths and per-piece subsystem ids the rest of the consensus needs | UNADDRESSED | HIGH | A-R2 D5 and B-R2 D5 key a new claim "by its predicted paths", and B-R2 D2 requires a subsystem id on every piece, both of which require reading code; A-R2 D7 limits the job to two files; either the deterministic filter predicts paths, which it cannot do because that is a scope judgment, or the estimator reads code with Read, Grep and Glob (issue-worker-t1.md:5), which also reaches `<D>/scout.md`, story files and earlier summaries |
| INV-029 | interaction_effects | A fixed-tier estimate job gives one model's estimates, the one the back-test validated | UNADDRESSED | MEDIUM | tiers.md:36: Coder Member users get HTTP 400 for tier1b and fall back to issue-worker-t2; the consensus names no tier for the estimate job and no fallback rule for it; if it is fixed at T1, Member users' estimates come from tier2 while the back-test validated tier1b output; under E-A the route (claim.md:82) then depends on the user's role, through a model the acceptance rule never saw |
| INV-030 | interaction_effects | The subsystem registry can ship beside the table in the skill folder | UNADDRESSED | MEDIUM | test_issue_protocol.py:972-983 fails when any file under the skill folder contains `src/superclaude/`, and the CLAUDE.md installed-primitives rule forbids it; an IronClaude registry entry for this very skill needs that prefix; so the registry must live in the repository, which brings back the project-relative reachability that A-R1 critique (a) and B-R1 used against C, and leaves every other repository on unmapped counts (INV-006) |
| INV-031 | interaction_effects | A structural complexity word leaves the next-step tier and chain right for large single-subsystem work | UNADDRESSED | MEDIUM | tiers.md:58 maps simple work to `/model claude-gw-tier2`; the chains.md Feature simple row is `/sc:workflow <S> --depth quick --handoff none` then `/sc:implement`; spec-route is design for Simple (claim.md:61); with hour bands gone, a 40-hour change inside one registry entry is simple, so it is planned at quick depth on tier2, even though the launch rule may still send it to worktree on hours |
| INV-032 | interaction_effects | #773's setup command can apply the same launch rule as the claim (one rule, not two) | UNADDRESSED | MEDIUM | stories/721.md:32: #773's setup command writes the Pipeline field and its default must come from this claim launch rule; under A-R2 D1 and D7 the rule's hours input exists only after the Wave 4 estimate job and the lookup; a setup command run outside a claim has no breakdown, so it gets either the unreadable fallback (claim.md:82, worktree) or a second estimate path, which is two rules |
| INV-033 | interaction_effects | #918's Stage and Level lines keep their position in next-steps.md | ADDRESSED | LOW | Variant A FR-23: nothing inserted above the `Stage:`/`Level:` placeholder (templates/next-steps.md:6); variant A FR-13: next steps print the headline only (templates/next-steps.md:14); stories/721.md:42 |
| INV-034 | interaction_effects | #930 never depends on the hours line | ADDRESSED | LOW | Variant A §8 row #930 (plan task count); variant C consumer obligations; stories/721.md:45; a grep of the skill's scripts/ for `Effort estimate` and `Complexity:` returns no match, so no script parses the line |
| INV-035 | interaction_effects | #899 and #898 template changes keep the per-piece breakdown, and #721 keeps theirs | ADDRESSED | LOW | stories/721.md:37 requires each change to keep the other's fields; variant A §8 #898/#899 row sequences the builds; A-R2 D2 and B-R2 D2 put the breakdown in its own section under one heading |
| INV-036 | sufficiency_challenge | (a) A separate fixed-tier estimate job plus the input filter removes anchoring | UNADDRESSED | HIGH | Downstream gates that falsify it: (1) worker tools are Read, Grep, Glob, Write, Bash (issue-worker-t1.md:5, issue-worker-t2.md:5) and the Rules endorse `gh issue view <N> --repo <R> --json body,comments` (issue-worker-t1.md:28), which bypasses the filter; (2) the routing file and scout.md with First guesses (claim.md:31, scout-report.md:35-38) sit in `<D>` (claim.md:3), the folder the job writes to; (3) stories/721.md:12 reads "complexity: Complex; size: L" and is reachable by Grep; (4) report depth and length follow the routed tier (claim.md:60, issue-worker-t1.md:21 deep, issue-worker-t2.md:21 no depth), and masking markers leaves the length; (5) SubagentStart hooks inject context into every subagent, observed on this probe's own spawn. No tool allowlist, path sandbox or hook is specified |
| INV-037 | sufficiency_challenge | (b) E-A as the interim headline changes no launch route | UNADDRESSED | HIGH | The rule reads Type, Complexity and Effort estimate (claim.md:82). (1) Complexity changes meaning: B RC3's five complex claims at 16 hours or less (#390, #512, #571, #638, #826) become simple or medium with one entry and no flag, moving features from worktree to full; (2) the hours come from a new job with filtered input at a fixed tier and are a sum of pieces, not today's single number, so the value differs; (3) the active-time wording lowers estimates (B RC5, INV-026); (4) a malformed piece makes hours unreadable and sends bugs to worktree (INV-007). The advocates' "no route changes" (A-R2 response 5, B-R2 response 6) compares E-A only with `unavailable` |
| INV-038 | sufficiency_challenge | (c) Dropping hour bands plus a structural subsystem count prevents a repeat of the one-folder-rated-complex failure | UNADDRESSED | HIGH | Downstream conditions that falsify it: (1) a repository with no registry counts unmapped:src plus unmapped:tests as 2 (A-R2 D5, INV-006); (2) D5's own test "two entries in one folder count 2" rates a one-folder change complex whenever review splits the folder by capability; (3) `.dev/tasks/` paths in merged PRs add unmapped:.dev to past records (INV-018), so classes trained on them push one-folder work up; (4) docs that restate many sources (core/HOW-WE-WORK.md, docs/user-guide/commands.md) cannot be mapped by longest prefix to one source's entry; (5) the security or data-migration flag alone still makes one-folder work complex |
| INV-039 | sufficiency_challenge | (d) Rolling-origin replay with GraphQL edit history avoids leakage | UNADDRESSED | HIGH | Downstream channels that falsify it: (1) the replay worker's Read, Grep and Glob act on the current checkout (issue-worker-t1.md:5), which holds the merged fix and `.dev/issues/<N>/issue-summary.md` with the original estimate, and `git show` is an instruction, not a sandbox; (2) Wave 1 runs `git log --since=<createdAt> --name-only origin/<B>` with no `--until` (claim.md:29), so the fixing commit's paths enter scout facts, while the consensus filters only PRs; (3) the registry and refs/estimate.md are written today with knowledge of later paths and are not versioned per origin; (4) title edits are not in userContentEdits (INV-012); (5) the 200-limit post-filter (INV-025) |
| INV-040 | sufficiency_challenge | (e) A git-versioned table in the skill folder is always the table the claim reads | UNADDRESSED | MEDIUM | Downstream conditions that falsify it: (1) install_skills.py:102-104 skips an installed skill without `--force`; (2) install_skill.py:47-52 deletes the old folder before copytree, and a failed copy leaves no skill at all; (3) SKILL.md:22 names two live copies (installed and project .claude), and workers read the installed copy first (issue-worker-t1.md:21) while the lookup uses `<skill base>` (INV-002); (4) `make sync-dev` copies files but never deletes, so a removed or renamed table stays in .claude/skills until `make verify-sync` flags it; (5) each Orca worktree has its own .claude copy or none (claim.md:144). B-R2 D6 prints date and commit, which detects a stale table but does not prevent reading it |

## Summary

- **Total findings**: 40
- **ADDRESSED**: 7
- **UNADDRESSED**: 33
  - HIGH: 10
  - MEDIUM: 19
  - LOW: 4

## Resolution Log (Round 3, appended by the orchestrator; the table above is unchanged)

Source: `round3-advocate-A.md` (resolutions), `round3-advocate-B.md` (review), `round3-advocate-C.md` (review). A HIGH item counts as resolved when at least two of three advocates support the same typed resolution.

| ID | Round 3 resolution | Type | Support |
|----|--------------------|------|---------|
| INV-001 | Table header carries registry hash; lookup hashes the registry it reads; mismatch means no class; a test fails when the registry hash and the shipped table differ | ADOPT | A, B, C |
| INV-006 | No registry (or an invalid one) means no structural count; the claim behaves as today; basis says `no subsystem registry` | ADOPT | A, B, C |
| INV-014 | Complex is structural; simple versus medium by the breakdown Total band (A recommends 4 hours); class key is type plus complex or not-complex; Clay decides the band with the 16-hour line, and the switch table shows word, chain row, tier line and Level | ADOPT + OWNER-DECISION | A, B, C |
| INV-018 | One versioned path normalizer with an `ignore` list on both sides; full PR file pagination; confusion table and cap on prospective records | ADOPT | A, B, C |
| INV-026 | New lines are shadow-only (no launch input) until one switch commit after #772; shadow failures never stop a claim; Clay approves the before-and-after route table | ADOPT | A, B, C |
| INV-028 | Separate estimate agent, no Bash, deterministic subsystem ids from the registry, run-specific input and output paths, Write limited to the current output | ADOPT | A, B (amended), C (amended) |
| INV-036 | Per-agent PreToolUse hook with an allowlist, exercised in a real spawn; residual anchoring through source prose and injected session context is an accepted risk | ADOPT + ACCEPTED-RISK | B, C (A offered an owner decision between instruction plus audit and a hook) |
| INV-037 | The breakdown Total is shadow-only; adopting it as headline is itself a reviewed routing change | ADOPT | A, B, C |
| INV-038 | Registry changes print every completed claim's count, word, Level and chain row; `restates` only with an established source relationship; capability splits and flags may still make one-folder work complex (accepted risk) | ADOPT + ACCEPTED-RISK | A, B, C |
| INV-039 | Prospective shadow records are the primary evaluation (owner decision); replay is secondary, bounded by `--until`, a merge-date-bounded search, title and edit history, an export-rooted allowlist, and sanitized commit facts; registry and definitions written today are an accepted risk | ADOPT + OWNER-DECISION + ACCEPTED-RISK | A, B, C |

Gate result: count(HIGH + UNADDRESSED) after Round 3 is 0 as far as the debate goes. Items typed OWNER-DECISION (INV-014 band, INV-036 enforcement if Clay prefers instruction plus audit, INV-039 primary evaluation) are carried to Clay, not decided here. Five new items raised in Round 3 by advocate C (NEW-001 Write guard, NEW-002 shared-file deletion, NEW-003 unconditional `restates`, NEW-004 export plus scouting, NEW-005 one-decimal validator) were not rebutted; their rules are carried into the merged spec as requirements.


---

## Round 3: Targeted Final Arguments

# Round 3: Variant A advocate, resolutions of the Round 2.5 invariant probe

Checked read-only at 44e877319: `refs/claim.md`, `SKILL.md`, `refs/tiers.md`, `refs/chains.md`, `refs/create.md:36`, `templates/` (scout-report, issue-summary, claim-comment, next-steps), `agents/issue-worker-t1.md` and `-t2.md`, `cli/install_skill.py:35-55`, `cli/install_skills.py:40-104`, `test_issue_protocol.py:895-983`, `stories/721.md`. One added fact: `git ls-files .dev` lists 16750 tracked files under `.dev/tasks/`, 1932 under `.dev/issues/` and 2803 under `.dev/brainstorms/`. So `.dev/` paths appear in merged work, and past claim summaries, Complexity lines included, can be found with Grep in every checkout.

## 1. HIGH findings

### INV-001: registry version against table keys. CONFIRMED
The A-R2 D6 header has no registry field. The registry changes through its own PR, but the table changes only on a rebuild followed by a `--force` reinstall (`install_skills.py:102-104`).
**ADOPT:** The table header records the `registry_sha256` of the registry its records were keyed with. The lookup hashes the registry it reads. On a mismatch it uses no class, and the basis reads `registry changed since table <date>`. In IronClaude, a registry change and the table rebuild land in the same PR; in other covered repositories, the basis line shows the mismatch until the table is rebuilt.
*Amends D6 and D1.*

### INV-006: a repository with no registry. CONFIRMED
D5 counts unmatched paths, so `src/x.py` plus `tests/test_x.py` count 2 and the change is rated complex (`claim.md:72`). The skill is installed globally (`install_skills.py:76`).
**ADOPT:** When the repository has no registry at the fixed path, no structural count is computed. The claim behaves exactly as today (worker rubric, today's Complexity and Effort lines), and the basis reads `no subsystem registry for <repo>`. Unmapped paths are counted only inside a registered repository, where a coverage test requires every path changed by the dataset's merged PRs to be mapped, ignored (INV-018) or listed.
*Amends D5.*

### INV-014: three complexity words from a structural count. CONFIRMED
`claim.md:70-71` separates simple from medium by hours alone. A subsystem count plus the two flags gives only complex or not complex. The consumers need three words: `chains.md:11-16`, `tiers.md:58`, the spec-route line (`claim.md:61`), `create.md:36` and the Complexity field. My FR-16 ("hours never change the word") cannot hold for three words.
**OWNER-DECISION.** The options:
- (a) Complex is structural: two or more entries, or the security or data-migration flag. Otherwise the word is simple when the breakdown Total is 4 hours or less, and medium above that. The class key for the lookup is type plus `complex|not-complex` only, so the p50 never depends on the worker's hours.
- (b) A structural size fact, the predicted file count, split at a cut that the back-test fits.
- (c) Two words, with every consumer remapped.

I recommend (a). Simple and medium never pick different launch levels (`claim.md:82` treats them alike); they pick only the next-step tier and chain. So the hours band there carries low stakes, and no consumer changes. FR-16 narrows to "hours never change complex versus not complex".
*Amends D5 and the D1 class key.*

### INV-018: predicted and actual paths come from different sets. CONFIRMED
Merged work carries `.dev/` paths (the counts above), and the estimator rarely predicts them.
**ADOPT:** The registry carries an `ignore` list (at least `.dev/` and generated mirrors). One normalising function applies it to predicted paths and merged paths alike. The back-test reports a predicted-versus-actual confusion table on the `complex|not-complex` key. The pre-registration names a maximum disagreement share, set by Clay; above it, the class arm fails.
*Amends D5 and D8.*

### INV-026: new definitions and the active-time basis change routes before the edit-last step. CONFIRMED
Variant A §6 step 2 changes the definitions with "cutoff still 16", although variant A §6 itself says that changing the basis changes the rule. That was my error.
**ADOPT (shadow until the switch):** Until the switch commit, `claim.md:82` and the pinned sentences (`test_issue_protocol.py:895-927`) read Type, Complexity and Effort estimate written exactly as today, by the accuracy worker under today's rubric, with today's inputs. The estimate job's breakdown, the structural class and the lookup result are written only under `## Effort breakdown (worker estimate, not measured, not used for routing)` and in an `Estimate basis:` line, which no rule reads. The switch is one commit, made after #772 (`stories/721.md:23`). It changes the definitions, the launch inputs, the removal of the guess from the accuracy worker, the cutoff, every restated copy and the tests together. Clay approves a before-and-after route table computed over the shadow records.
*Amends D1, D3 (scope) and variant A FR-20/FR-21, which now hold literally.*

### INV-028: an estimate job limited to two files cannot predict paths. CONFIRMED
**ADOPT:** The estimate job gets a new agent file, pinned to the same tier as `issue-worker-t2`, with the tools Read, Grep, Glob and Write and no Bash, so it can run no `gh` and no `git log`. Its inputs are `estimate-input.md` and `refs/estimate.md`, both passed as absolute `<skill base>` paths, plus the code tree outside `.dev/` and `.claude/`. It writes the predicted paths for each piece. The lookup script, not the worker, assigns subsystem ids from the registry, so B-R2 D2's per-piece id is kept but computed rather than judged.
*Amends D7 and D2.*

### INV-036: the job and the filter remove anchoring. PARTLY
Channels (1) Bash and `gh` (`t1.md:5`, `:28`), (2) the files in `<D>`, (3) story files and (4) report depth are CONFIRMED. INV-028's rule closes them: no Bash, no `.dev/` (which also holds 1932 tracked issue files with other claims' Complexity lines), and no analysis report on the input list. Channel (5), the SubagentStart hook, is REFUTED as an anchor. Its text is the same on every spawn (on this spawn it injected generic policy text), so it can shift all claims alike but cannot carry one issue's guess.
**OWNER-DECISION (enforcement):** The ban on `.dev/` and `.claude/` paths for Read, Grep and Glob is only an instruction unless a PreToolUse hook scoped to this one agent refuses those paths. Whether Claude Code supports such a scoped hook is UNVERIFIED. The options:
- (a) The instruction plus detection: an audit of the job's tool calls in the session transcript (whether transcripts are kept long enough is UNVERIFIED, variant A §2). The rest is an accepted risk.
- (b) Build the hook.

I recommend (a) while the new lines are shadow-only, and (b) before the switch commit if the audit finds a `.dev/` read.
*Amends D7.*

### INV-037: E-A as the interim headline changes no launch route. CONFIRMED
My A-R2 response 5 compared E-A only with `unavailable`. I withdraw "no route changes".
**ADOPT:** INV-026's shadow rule resolves it. The E-A Total is not a launch input before the switch. At the switch, E-A becomes the headline until an arm passes, and that change is part of the one reviewed route change.
*Amends D1.*

### INV-038: dropping the hour bands and counting structure prevents the one-folder failure. PARTLY
Point (1) is closed by INV-006 and point (3) by INV-018. Point (2) is REFUTED as a defect: a split folder counting 2 is a reviewed registry decision, not a claim-time guess. Point (4) is CONFIRMED: a doc that restates many sources (`core/HOW-WE-WORK.md`) cannot be mapped to one entry by longest prefix. Point (5): the flags are today's rule (`claim.md:72`) and are kept by design.
**ADOPT:** A registry entry may be marked `restates`. A `restates` path adds 0 to the count when the change matches any other entry, and counts 1 when it does not. A regression fixture checks that the one-folder change that opened #721 counts 1 under the shipped registry. The flags are an ACCEPTED-RISK: the back-test reports the flag rate for each class.
*Amends D5.*

### INV-039: rolling-origin replay with edit history avoids leakage. CONFIRMED
**ADOPT for any replay:**
- (1) Run each replay with its working folder in a `git archive <claim commit>` export in a temporary directory. An export is not a worktree; Clay confirms that the CLAUDE.md worktree rule does not cover it. The `.dev/` ban still applies inside the export.
- (2) The replay scout adds `--until=<claim time>` to `git log`.
- (4) The title as of the claim comes from the timeline's rename events. If GraphQL does not expose them (UNVERIFIED), the item is unreconstructible.
- (5) The PR search is bounded `merged:<createdAt>..<claim time>`.
- (3) The registry and `refs/estimate.md` are written today, which is an ACCEPTED-RISK. It is detected by reporting separately the issues whose matched registry entries were added after their claim.

**OWNER-DECISION (primary evaluation):** (a) prospective shadow records, which cannot leak because each is written at claim time, but which accumulate slowly; or (b) the rolling-origin replay of D8. I recommend (a) as the primary evaluation and (b) as a sensitivity row. B-R2 D8's guard on the number of evaluable issues applies to (a).
*Amends D8.*

## 2. MEDIUM and LOW findings

| INV | Sev | Disposition | Rule |
|---|---|---|---|
| 002 | M | ADOPT | The orchestrator passes absolute `<skill base>` paths to the estimate job (no "installed copy first", `t1.md:21`). The table header carries the hash of the definitions file, and a mismatch means no class is used. |
| 003 | M | ADOPT | Adoption is a header field (`adopted_arm`, date, back-test hash). A rebuilt table starts unadopted and is adopted again only after it passes again. |
| 004 | M | ADOPT | The filter deletes `<D>/estimate-input.md` first and stamps the run's start time in it. The orchestrator checks the stamp before it spawns the job. |
| 005 | L | ADOPT | The `launch` entry in `worktree.json` stores the estimate and basis behind its level. The back-test pairs those two, not the re-claim's values. |
| 007 | M | ADOPT | The lookup script parses the pieces. A missing, empty or non-numeric piece counts as no output: retry once, then STOP `E-WORKER-NO-OUTPUT` (`claim.md:64`). |
| 008 | M | ADOPT | The breakdown has at least one piece, and every piece is above 0 (same validator). |
| 009 | L | ADOPT | With the floor unset, every class is thin. `thin` is never stored in the table; the lookup computes it from the floor in `refs/estimate.md`. |
| 010 | M | ADOPT + ACCEPTED-RISK | Mask only a closed list of patterns, pinned by fixtures: the requirement lines of #721's body survive, and `Complexity / size: Complex / L` is masked. Free prose such as "about two days" is an accepted residual, measured by the invariance fixture. |
| 011 | L | ADOPT | Compare `repositories_covered` case-insensitively, as `origin_repo.py:135` already does. A renamed repository is refused, and the basis says so. |
| 012 | M | ADOPT | Paginate every connection. An edit history whose oldest `editedAt` differs from the item's `createdAt` marks the item unreconstructible. |
| 015 | M | ADOPT | Pieces have at most one decimal place, and the script adds them with exact decimal arithmetic. |
| 017 | M | ADOPT | Score each tested issue under the key the shipped rule picks from that issue's own training set. A shipped key that was never evaluated ships as thin. |
| 019 | M | ADOPT | Every table-rebuild PR prints the class keys and p50 values that changed, and the rebuild needs re-acceptance (INV-003). No hysteresis, because it would need an invented band. |
| 020 | M | ADOPT | At n of 2 or less, print n only and no range: at n=1 the range is that one record, and at n=2 its midpoint is the median that D4 bans. |
| 021 | L | ADOPT | When n=0 at every key, the basis reads `no records for class <key>`, and D1's fallback gives the headline. |
| 023 | M | ADOPT | Zero predicted paths gives `not-complex`, with the basis `no predicted paths`. |
| 025 | M | ADOPT | The replay PR search is bounded at the claim time (INV-039 (5)). |
| 027 | M | ADOPT | In shadow: the accuracy worker owns Type, Complexity, Effort estimate and spec-route, as today; the estimate job owns the breakdown; the orchestrator writes `Estimate basis:`. After the switch: the script writes Complexity and Effort estimate, the orchestrator derives spec-route from them, and the accuracy worker reports only whether an acceptance criterion is stated. |
| 029 | M | ADOPT | The estimate job is pinned to the tier that Member users are served (`tiers.md:36`), so it needs no fallback and one model's output is back-tested. |
| 030 | M | ADOPT (CONFIRMED) | The registry lives in the repository at one fixed path named in `refs/estimate.md` (proposed `.dev/estimation/subsystems.yaml`). The skill folder holds no paths (`test_issue_protocol.py:972-983`). |
| 031 | M | ADOPT | INV-014 (a) resolves it: single-entry work over 4 hours is medium, which gets the tier1b line and the standard chain. |
| 032 | M | ADOPT | The Launch level rule takes the summary path as its input, and #773 calls it with an existing summary. No summary means the unreadable branch, which gives `worktree`. That is one rule, not two. |
| 040 | M | ADOPT + ACCEPTED-RISK | The basis prints the table's date and commit (B-R2 D6), and the lookup validates the schema and hash and treats an invalid table as no table. Delete-then-copy (`install_skill.py:47-52`) and files left behind by sync-dev are accepted, detected by the basis line and `make verify-sync`. |

## 3. Amended D1-D8 (deltas only)

1. **D1:** The headline has three phases. Until the switch commit it is today's accuracy-worker number. From the switch until an arm passes, it is the breakdown Total, which the script adds up. After an arm passes, it is the p50. The class key is type plus `complex|not-complex`. A mismatch in the registry hash or the definitions hash means no class is used.
2. **D2:** Each piece carries its predicted paths. The script assigns the subsystem ids and adds the hours exactly. There is at least one piece and every piece is above 0; an invalid breakdown counts as no output.
3. **D3:** Unchanged. Shadow lines are never launch inputs.
4. **D4:** n of 2 or less prints n only. n=0 has its own basis. `thin` is computed at lookup.
5. **D5:** The registry lives in the repository. With no registry, the claim behaves as today. One `ignore` list applies on both sides, and `restates` entries are allowed. Zero paths means not complex. Complex is structural; simple versus medium is an owner decision (I recommend the Total band at 4 hours).
6. **D6:** The header adds `registry_sha256`, the definitions hash and `adopted_arm`. A rebuild must pass the acceptance rule again.
7. **D7:** The estimate job is a new agent file with no Bash, reading the code tree outside `.dev/` and `.claude/`, with no analysis reports. How the path ban is enforced is an owner decision.
8. **D8:** Prospective shadow records are the recommended primary evaluation. Replay becomes a sensitivity row, run in a `git archive` export with `--until`, a bounded merge search, and title history. Add the confusion-table cap and evaluation under the shipped key.


# Round 3: Variant B advocate, review of A's resolutions of the invariant probe

Checked read-only at 44e877319: `refs/claim.md:61,64,70-72,82`, `refs/chains.md:11-16`, `refs/tiers.md:14-15,58`, `refs/create.md:36`, `SKILL.md:22`, `agents/issue-worker-t1.md:5,21,28`, `issue-worker-t2.md:5`, `install_skill.py:46-52`, `install_skills.py:102-104`, `test_issue_protocol.py:895-983`, `.gitignore:239-250`, `.dev/issues/721/accuracy-check.md:11`. New data from read-only `gh --repo IronbellyOrg/IronClaude` is in §4; each verdict below cites it as [D1]-[D6].

## 1. HIGH findings

**INV-001: AMEND.** Steelman: a hash mismatch fails closed to the breakdown Total, which is the pre-adoption baseline. But "a registry change and the table rebuild land in the same PR" is a promise, and the installed table changes only on `--force` (`install_skills.py:102-104`).
**ADOPT:** A pytest hashes the IronClaude registry and fails when the hash differs from the shipped table's `registry_sha256`, so no registry change merges without its rebuilt and re-accepted table (INV-003). At claim time a mismatch gives the breakdown Total, and the basis names the table date.

**INV-006: ACCEPT.** [D3]: with no registry and no ignore list, all 46 linked completed claims count 2 or more top folders. With `.dev/` and `.claude/` excluded, 41 of 46 still do. Any count without a registry rates nearly every claim complex, so "behave exactly as today" is the only safe fallback.

**INV-014: AMEND.** Steelman of (a): it keeps three words, takes the worker's hours out of the class key and changes no consumer. A's "low stakes" is wrong, though. Simple against medium picks `chains.md:11` (quick workflow, tier2 line) or `chains.md:12` (brainstorm, design, standard workflow, tier1b line), and `tiers.md:58`. [D2]: across all 87 claims, simple runs 0.1-4 h and medium 6-16 h, so a 4-hour band reproduces past labels exactly. It does so only because the rubric wrote them (`claim.md:70-71`), which proves nothing. At the switch the active-time basis lowers estimates (INV-026, A-006), which moves medium work to the quick chain.
**ADOPT:** take (a). The switch's before-and-after table (INV-026) lists, for each claim, the complexity word, the chain row and the `/model` line beside the Level. **OWNER-DECISION:** whether the band stays at 4 hours on the active-time basis. Clay decides it in the same approval as the 16-hour line.

**INV-018: AMEND.** [D4]: 41 of 46 linked claims' merged PRs carry `.dev/` paths, which make up 6826 of 7603 paths, so the ignore list is mandatory. But A's confusion table needs predicted paths for past records, and under A's own INV-039 (a) those exist only in prospective records.
**ADOPT:** The confusion table and its cap are computed on prospective shadow records (paths predicted at claim, actual paths at merge), and each such record counts toward B-R2 D8's evaluable minimum. A replay table is a sensitivity row. A test fails when any path of a dataset PR is neither mapped nor ignored nor listed as unmapped.

**INV-026: ACCEPT.** Shadow-until-switch makes FR-20/FR-21 literal, and `test_issue_protocol.py:895-927` stays untouched until the one switch commit. The route table also carries the INV-014 columns.

**INV-028: AMEND.** Steelman: with no Bash, the job cannot use `gh` or `git log` (`t1.md:5,28`). Two gaps remain:
- The Write tool refuses to overwrite a file it has not Read. On a re-claim the job's earlier output sits in `<D>` (`claim.md:43`), so the job either reads its own earlier breakdown (an anchor) or fails.
- `estimate-input.md` lives in `<D>` under `.dev/`, which A bans wholesale.

**ADOPT:** Before the spawn, the orchestrator deletes the job's output file in `<D>`, together with INV-004's delete of `estimate-input.md`. The job's allowlist names exactly `.dev/issues/*/estimate-input.md`, `<skill base>/refs/estimate.md` and the code directories.

**INV-036: AMEND (owner decision becomes ADOPT).** New evidence: the Claude Code subagent docs (code.claude.com/docs/en/sub-agents, section "Hooks in subagent frontmatter", read 2026-11-28) say that hooks defined in a subagent's file "only run while that specific subagent is active". The page also shows a `PreToolUse` validator example. A's UNVERIFIED is therefore resolved, and option (b) costs one hook script. A deny list also fails. Grep and Glob default to the working directory, and `.dev/` is not ignored by git (`.gitignore:239-250` ignores only three subfolders). So a Grep with no path reaches 1932 tracked `.dev/issues` files, 24 of them `issue-summary.md`, and 79 iteration files, including `stories/721.md:12` ("complexity: Complex").
**ADOPT:** The estimate agent's frontmatter carries a `PreToolUse` hook (script under `~/.claude/hooks/`). It refuses any Read, Grep or Glob whose path, or default working directory, falls outside the INV-028 allowlist. Unit tests feed it sample tool inputs.
Channel (5): it is not issue-specific, but its text is not "the same on every spawn" either: this spawn received session-mode text that a user switches per session. **ACCEPTED-RISK:** each shadow record stores the mode names, and the back-test splits by mode when more than one appears.

**INV-037: ACCEPT.** Under shadow, E-A is no launch input before the switch.

**INV-038: AMEND.** Steelman: `restates` closes point (4). Two gaps remain:
- The fixture names no case. The issue body says only "a small change confined to one template folder", and the accuracy check marks the case "not re-checkable" (`.dev/issues/721/accuracy-check.md:11`).
- [D5]: the count depends on how finely the registry is cut more than on the work. Under a strict proxy, 13 of 24 non-complex claims count 2 or more. Under a lenient proxy, 6 of 24 non-complex claims count 2 or more and 6 of 22 complex claims count 1 or less. Holding today's hours fixed, the lenient proxy moves the features #290 and #848 from full to worktree and #390 from worktree to full.

**ADOPT:** A PR that adds or changes the registry prints, for every completed claim in the dataset, its entry count, its word, and the Level and chain row it would get. Clay approves the registry with that table. The fixture lists the completed complex claims whose paths map to one entry; the lenient proxy gives #315, #361, #390, #450, #606 and #838. Clay names the original case if he knows it.

**INV-039: AMEND.** I back A's (a): prospective records are the primary evaluation (**OWNER-DECISION**). Two of A's UNVERIFIED points are resolved. GraphQL accepts `RENAMED_TITLE_EVENT` with `previousTitle` and `currentTitle` (queried on #721: 0 renames). `includesCreatedEdit` exists: it is true on #721's edited comment, and false on its body, which has never been edited (`lastEditedAt` null). A replay job's tools act on the parent session's folder, so a `git archive` export isolates nothing unless the hook allowlist is rooted at it.
**ADOPT:** A replay roots the INV-036 allowlist at the export. An item is reconstructible when `lastEditedAt` is null, or when `includesCreatedEdit` is true and every `userContentEdits` page was read. Any other item is unreconstructible.

## 2. MEDIUM and LOW dispositions I disagree with

| INV | A's disposition | Mine |
|---|---|---|
| 004 | delete `estimate-input.md` | **AMEND:** also delete the job's output file (INV-028) |
| 007 | retry, then STOP `E-WORKER-NO-OUTPUT` | **AMEND:** in shadow an invalid breakdown never STOPs a claim that is already assigned (Wave 3). The basis reads `estimate job: invalid breakdown`. The STOP applies only after the switch, because otherwise a shadow-only job changes claim outcomes, against INV-026 |
| 012 | "oldest `editedAt` differs from `createdAt`" means unreconstructible | **AMEND:** an item with no edits has no oldest edit; use the INV-039 rule. Pagination also covers PR files: 17 of 58 linked PRs return 100 or more files, and `gh pr view --json files` stops at 100 [D6] |

I accept all other MEDIUM and LOW dispositions.

## 3. A's amended D1-D8

- **D1** ACCEPT, plus the INV-001 test.
- **D2** AMEND: delete the output file before the spawn; under shadow, no STOP on an invalid breakdown.
- **D3** ACCEPT.
- **D4** ACCEPT.
- **D5** AMEND: the registry approval table and the named fixture (INV-038), and the INV-014 columns.
- **D6** AMEND: the hash test.
- **D7** AMEND: the frontmatter hook with an allowlist is ADOPT, not an owner decision.
- **D8** AMEND: prospective records are primary, the confusion table is computed on them, and the edit and title rules of INV-039 apply.

## 4. New evidence (read-only `gh`, 2026-11-28)

- **[D1]** There are 51 completed claimed issues: 24 complex, 19 medium and 8 simple, counted from each issue's first claim comment. Variant B's count of 18 medium and 9 simple matches reading the later text for #517, which was re-claimed from medium to simple. 46 of the 51 link a merged PR; #365, #407, #452, #571 and #647 do not.
- **[D2]** Hours by word across all 87 claims: simple 26 claims (0.1-4), medium 24 (6-16), complex 35 (3-56).
- **[D3]** No registry: every one of the 46 counts 2 or more top folders. Without `.dev/` and `.claude/`, 41 of 46 still do.
- **[D4]** `.dev/` paths appear in 41 of 46 claims, and make up 6826 of 7603 merged paths.
- **[D5]** Two proxies, not the registry, with tests ignored and `docs/` and `core/` treated as `restates`. The strict proxy has one entry per skill or command, agent, module and root file. The lenient proxy also folds the issue workers and the workflow reviser into their skills, treats root `.md` files as `restates` and counts `scripts/` as one entry.

  | Proxy | Simple (n=5) entries 1/2 | Medium (n=19) entries 0/1/2/3/4+ | Complex (n=22) entries 1/2/3/4+ |
  |---|---|---|---|
  | Strict | 3/2 | 3/5/5/0/6 | 3/5/2/12 |
  | Lenient | 3/2 | 3/12/1/1/2 | 6/6/2/8 |
- **[D6]** Full file lists needed REST pagination (`pulls/<n>/files`; the largest PR has 2831 files). My first pass through `gh pr view` hid every source path of 17 PRs behind `.dev/` paths.

What this changes: INV-006 must behave as today. INV-018 needs the ignore list and file pagination. The registry's granularity is itself a routing decision (INV-038). The 4-hour band only restates how past claims were labelled (INV-014).


# Round 3 — Variant C final arguments

Citations: A3/B3 denote the sibling `round3-advocate-A.md` and `round3-advocate-B.md`; INV identifiers refer to `invariant-probe.md`. Proposals below are requirements, not claims of implemented safeguards. B's empirical counts are not independently recounted here.

## 1. HIGH findings — supported resolutions

### INV-001 — B's amendment, strengthened
**ADOPT:** Require B's registry/table hash test and A's runtime mismatch fallback, but bind adoption to the exact table content, registry, definitions and evaluation-policy hashes. Read and validate those inputs once per claim; mismatch means no reference-class headline, with the cause recorded. This makes B's check enforceable without confusing hash consistency with evaluation approval (INV-001, INV-002, INV-003).

### INV-006 — A, accepted by B
**ADOPT:** A missing registry means no structural count and today's rubric remains authoritative, with `no subsystem registry` in the basis. Treat an invalid registry as unavailable too, rather than counting every path as unmapped; otherwise the same failure returns through malformed configuration (INV-006). This deliberately preserves the legacy limitation outside registered repositories, not a promise to solve it everywhere (INV-038).

### INV-014 — B's amendment
**OWNER-DECISION:** Retain structural complex/not-complex keys and split the latter using the independent breakdown Total, never the reference median; approve the simple/medium band together with the launch cutoff and time basis. The switch comparison must show complexity, default chain, recommended chain when available, tier and Level. B is right that equal launch levels do not make planning consequences harmless; A's low-stakes argument overlooks those consumers (INV-014, INV-031, INV-026).

### INV-018 — B's amendment
**ADOPT:** Use one versioned path normalizer and ignore policy for both sides, with complete PR-file retrieval and explicit unmapped-path accounting. Compute predicted-versus-actual disagreement and the owner-approved cap on prospective records; replay is sensitivity evidence, not an invented historical prediction. This resolves B's objection that A's historical confusion table lacks contemporaneous predictions (INV-018; B3:15-16).

### INV-026 — A plus B's failure amendment
**ADOPT:** Preserve today's routing inputs and their producer until the single approved switch; shadow results must not influence recommendations, tier selection, Level or spec-route. All new shadow-path failures, including filtering, validation and unavailable workers, record an unsuccessful observation without stopping the existing claim. B's amendment is necessary because an extra STOP changes behavior despite unchanged hours (INV-026; B3:46).

### INV-028 — own amendment to B
**ADOPT:** Keep A's separate estimator without Bash and deterministic subsystem assignment, but create fresh run-specific input/output paths rather than deleting shared filenames. Pass the exact current input, definitions and permitted code roots; do not authorize every issue's input through a wildcard. B correctly identifies the unread-output and `.dev/` contradictions, but its shared-file deletion and cross-issue allowlist introduce avoidable integrity hazards (INV-028; B3:21-24).

### INV-036 — B's enforcement, strengthened
**ADOPT:** Require an exercised per-estimator tool guard, not merely an instruction: canonicalize paths, constrain default searches and escaping patterns, prevent symlink traversal outside approved roots, and restrict Write to the current output. Verify allowed reads and denied escapes in an actual spawn before treating isolation as established. **ACCEPTED-RISK:** allowed source prose and injected session context can still anchor estimates; record modes and test sensitivity, without claiming total removal (INV-036, INV-010; B3:26-28).

### INV-037 — A, accepted by B
**ADOPT:** The breakdown Total is shadow-only until the switch; adopting it as headline is itself a reviewed routing change. Preserve explicit overrides and stored launch levels throughout; neither a new estimate nor a re-claim grants new execution authority (INV-037, INV-005; `tests/skills/test_issue_protocol.py:916,923-925`).

### INV-038 — B's amendment, with narrower restatement handling
**ADOPT:** Review registry changes with the complete dataset's count, word, Level and chain comparison; use identified reproducible cases rather than asserting the original unnamed case is verified. Suppress a restating path only when its source relationship is established, not whenever any unrelated entry changes. **ACCEPTED-RISK:** reviewed capability splits and security/migration flags may still make one-folder work complex, so the guarantee is not folder-count equivalence (INV-038; B3:33-36).

### INV-039 — B, with operational correction
**OWNER-DECISION:** Prefer prospective primary evaluation, keeping replay secondary and minimum evaluable coverage mandatory. **ADOPT:** Replay requires historical title/body/comment reconstruction, complete pagination, bounded pre-claim history and an export-rooted allowlist; materialize sanitized commit facts outside the estimator rather than asking an archive export to run repository-dependent scouting. **ACCEPTED-RISK:** today's registry/definitions and residual anchoring limit replay interpretation; prospective collection prevents hindsight from future fixes, not every bias (INV-039, INV-012, INV-025, INV-036).

## 2. MEDIUM/LOW dispositions rejected

- **INV-004 — ADOPT, own:** replace A/B's shared deletion with unique run paths and a matching run identifier; publish only validated output from that run (A3:77; B3:45).
- **INV-007 — ADOPT, B:** reject A's shadow STOP; record invalid observations and continue today's claim. Retain validation/retry and the separately approved post-switch failure policy (A3:79; B3:46).
- **INV-012 — ADOPT, B:** reject the oldest-edit timestamp heuristic; require reconstructible original content and complete edit, comment, title-event and PR-file pagination, otherwise exclude with a reason (A3:84; B3:47; INV-039).
- **INV-015 — ADOPT, own:** retain exact decimal addition but reject an unrequested one-decimal restriction. Accept finite positive decimal pieces and compare the exact sum without intermediate rounding; precision is not a validity defect (A3:85; INV-015).
- **INV-023 — ADOPT, own:** distinguish verified no-change scope from failed scope discovery. Unknown paths cannot silently become not-complex and thereby help authorize implementation (A3:90; INV-023, INV-013).
- **INV-040 — ADOPT, own:** retain snapshot pinning and content-bound approval; displaying a date detects neither a mixed read nor approval for changed bytes. Installer repair stays out of scope and interruption remains an explicit risk, not an atomic-publication claim (A3:97; INV-040).

## 3. New invariant problems introduced by resolutions

- **NEW-001 | HIGH |** B's read-only guard leaves Write unrestricted: source files remain writable unless the exact output path is also enforced; require that restriction (B3:27; INV-028).
- **NEW-002 | HIGH |** Shared deletion can remove another concurrent claim's input/output; run-specific immutable inputs and isolated outputs avoid that collision (A3:77; B3:24).
- **NEW-003 | MEDIUM |** Unconditional `restates` suppression can hide an independent documentation contract whenever unrelated source changes; require the actual source relationship (INV-038).
- **NEW-004 | HIGH |** Export isolation plus repository-dependent scouting is incomplete: provide bounded historical commit facts explicitly, or fail the replay instead of resolving git context elsewhere (INV-039).
- **NEW-005 | MEDIUM |** A's one-decimal validator rejects otherwise valid positive estimates despite exact arithmetic already solving boundary drift; remove that precision gate (A3:85; INV-015).

No implementation or tests were run; these are specification dispositions. Remaining release decisions are the time bands, evaluation coverage/caps and explicit residual-risk acceptance (INV-014, INV-018, INV-036, INV-039).



# Scoring Matrix

Winner is the approach adopted for the merged spec after Round 3. Confidence follows the calibration rules (no 100%; unanimous with strong evidence 90-95; contested 70-89). "Round" says where the position settled.

| Diff point | Winner | Confidence | Evidence summary |
|---|---|---|---|
| S-001 | MERGE: A's five-part model, B's root-cause trace, C's record contract | 90% | All three advocates, Round 1 and Round 2 |
| S-002 | A (grouped atomic requirements) | 95% | Unanimous Round 1; C conceded its ten bundled requirements |
| S-003 | A (numbered decisions; union of A's and B's IDs) | 95% | C conceded; B added D8, D12, D13 |
| S-004 | A (per-issue table), plus C's consumer obligations | 90% | Round 1 verdicts of A, B, and C |
| C-001 | MERGE: three-phase headline (today's number until the switch, breakdown Total from the switch until an arm passes, class p50 after) | 88% | Round 2 D1 identical in all three; Round 3 INV-026, INV-037 |
| C-002 | MERGE: structural complex versus not-complex; simple versus medium by Total band is an owner decision | 80% | Round 3 INV-014 (A, B, C agree it is an owner decision) |
| C-003 | MERGE: reviewed registry (name, capability, boundary, path prefixes, `ignore`, `restates`), longest prefix; no registry means today's behaviour | 88% | Round 2 D5 unanimous; Round 3 INV-006, INV-018, INV-038 |
| C-004 | MERGE: earliest event wins, order only breaks ties; B's `updatedAt` and first-commit fallback; planning counts | 85% | Round 2 changed verdicts of A and B; C's planning point |
| C-005 | B (merge end via three link channels, `closedAt` beside, close-only as its own population) | 85% | B's recount, Round 2 section 0; A and C adopted |
| C-006 | MERGE: min(gap, T) at 5, 15 and 30 minutes, union plus summed agent-hours, null on partial coverage | 88% | All three, Round 1 |
| C-007 | MERGE: table in `<skill base>/data/` with manifest, hashes, date and commit; per-record dataset and registry in the repository | 90% | Round 2 D6; Round 3 INV-001, INV-030 |
| C-008 | MERGE: A's separate section, numeric worker-estimate pieces, script-assigned subsystem ids; `unavailable` rejected | 92% | Round 2 D2, D3 unanimous |
| C-009 | MERGE: separate estimate job without Bash, per-job tool guard, filtered facts file, channel table from all three | 85% | Round 2 D7; Round 3 INV-028, INV-036 (enforcement tested in a real spawn) |
| C-010 | MERGE: shadow-only until one switch commit after #772, stable label, before-and-after route table, stored level never changed | 92% | Round 3 INV-026 (A, B, C accept) |
| C-011 | MERGE: pre-registered acceptance rule with margin M and refusal guard; prospective records primary, rolling-origin replay secondary | 85% | Round 2 D8; Round 3 INV-039 (owner decision on primary) |
| C-012 | A (n only at n of 2 or less, observed min-max above, never a median) | 88% | Round 2 D4 unanimous; INV-020 |
| C-013 | B (measured findings, with the 14 trivial claims noted) | 85% | Unanimous; B lowered its own confidence |
| C-014 | MERGE: C's schema, immutability and rejects ledger, B's stored query and hash, A's adapters; no runtime pointer | 78% | C still holds that install is not atomic; accepted risk |
| X-001 | Numeric pieces labelled worker estimate, not measured | 95% | C withdrew its position in Round 2 |
| X-002 | A (no worktree checkout; `git show` or an export) | 88% | B conceded; INV-039 added an export plus `--until` |
| X-003 | Skill-folder table read by installed path | 95% | C withdrew the project path |
| X-004 | A (no median for a thin class) | 92% | C withdrew its thin median |
| X-005 | MERGE: never parse the hours line; interim plan task count from the story, explicit state fields for permission | 78% | Not re-debated after Round 1 |
| X-006 | MERGE: structural complexity, gated on owner approval | 88% | Round 3 INV-014 |
| X-007 | MERGE: headline equals the breakdown Total only in the phase after the switch; otherwise not scaled to the class | 85% | Round 2 D1 |
| A-001 | QUALIFY (valid only inside a process-stable window; report by date) | 90% | Unanimous |
| A-002 | QUALIFY (predicted paths are a guess; score against actual) | 90% | Unanimous; INV-018 |
| A-003 | QUALIFY (attribution is a coverage field; null when absent) | 75% | A, B qualify; C rejects |
| A-004 | QUALIFY (46 of 51 link a merged PR through three channels; the rest fall back to `closedAt`) | 75% | B's Round 2 recount; C rejects |
| A-005 | QUALIFY (dead today, live once hour bands go) | 90% | Unanimous |
| A-006 | REJECT (a change of time basis needs rebased thresholds) | 90% | Unanimous |
| A-007 | REJECT (comments and fields carry size statements; filter them) | 92% | Unanimous; INV-010 |

# Convergence Assessment

- Points resolved: 32 of 32 (28 unanimous; majority-only: C-014, X-005, A-003, A-004)
- Alignment: 100% by the agreed-points formula; 87.5% unanimous
- Threshold: 75%
- Taxonomy gate: all three levels covered
- Invariant gate: Round 2.5 found 40 invariants (33 UNADDRESSED: 10 HIGH, 19 MEDIUM, 4 LOW). The gate blocked convergence at that point. Round 3 resolved every HIGH item (see the resolution log in `invariant-probe.md`): 8 ADOPT outright, 2 ADOPT plus OWNER-DECISION (INV-014, INV-039), and parts accepted as risk (INV-036, INV-038, INV-039). Five new items (NEW-001..NEW-005) raised by advocate C in Round 3 were not rebutted and are carried into the merged spec as requirements.
- Status: CONVERGED, with owner decisions outstanding. The Round 2 consensus was materially changed by the probe (the estimate job, shadow-until-switch, the registry location, and the evaluation method), so the figure above does not describe the Round 2 design.
- Unresolved points: none by vote; owner decisions are listed in the merged spec.
