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
