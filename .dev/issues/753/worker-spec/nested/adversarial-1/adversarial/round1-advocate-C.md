# Round 1 advocate C

## Position summary
Prefer C's identity-bound, current-role authority contract, cycle-local evidence and explicit migration gate. Borrow A's numbered acceptance fixtures and parity enforcement, B's existing failure vocabulary, and A's default launch-account denial pending the owner's decision. C is strongest on data integrity, not uniformly strongest on policy defaults or implementation size.

## Steelman of A
A gives implementers the clearest wiring plan: one immutable snapshot, one verdict and named acceptance fixtures across every consumer (FR-003, FR-006 through FR-011, T-PAR). Its roster approach has predictable bounded work independent of candidate count, avoids login lookup ambiguity, and preserves intentional non-role approvers. Its launch-account denial recognizes that repository permission does not prove a human operated a shared login (Q1). These are substantial operational and compatibility advantages.

## Steelman of B
B is the leanest corrective design: derive authority from current per-actor evidence, cache once per run, deny exclusions first and reuse existing failure reasons (FR-001 through FR-010, NFR-007). Its transition report exposes both gains and losses rather than merely announcing widening (OQ-6). The conservative eight-actor cap and default launch-account denial prioritize preserving the existing human gate over maximum throughput. Explicitly marking uncertain endpoint behavior is better than pretending it is verified (E27 through E30).

## Strengths claimed (numbered, with evidence)
1. C specifies the actual permission field needed: section 4.1 distinguishes `role_name` from legacy `permission`, which maps maintain to write. Requiring a matching non-Boolean numeric user ID, rejecting null users and checking contradictory role fields closes both wrong-account and wrong-role acceptance paths. B OQ-4 leaves the exact vocabulary unverified; A Q4 independently acknowledges this endpoint hazard.
2. C binds evidence to host, repository, actor and evaluation context, not just login or a reusable positive result (FR-004; sections 3 and 5). Its isolation tests cover identical actor IDs across repositories, hosts and credential changes (section 8). This is a concrete trust boundary, not additional policy machinery.
3. C makes failure scope precise: one actor's failed permission read denies that actor, while incomplete shared history invalidates every dependent decision (section 5, Partial failures and replay). A FR-002 deliberately invalidates its entire role snapshot after one malformed roster row. C contains failures without accepting partial evidence.
4. C treats authorization and action execution separately: repeated permission checks must not duplicate launches, consume an approval event on failure or erase running work after demotion (section 5). Those requirements protect existing reconciliation rather than proposing a replacement execution engine.
5. C FR-006 requires acknowledged plan-scope activation and refuses activation from an incomplete comparison. A Q6 documents widening but does not require acknowledgment; B OQ-6 reports changes but does not clearly gate activation. A report is not consent.
6. C's shared policy addresses a verified inconsistency: issue approval explicitly checks exclusions at /home/coder/workspaces/worktrees/IronClaude/issue-753/src/superclaude/cli/issue_watch/predicates.py:274-280, while the mover signature and membership branch have no separate exclusion input at /home/coder/workspaces/worktrees/IronClaude/issue-753/src/superclaude/cli/issue_watch/predicates.py:382-402. Plan membership is another set test at /home/coder/workspaces/worktrees/IronClaude/issue-753/src/superclaude/cli/issue_pipeline/stage_predicates.py:131-139. C FR-001 and FR-003 require consistent wiring, including claim-status.

## Weaknesses identified in A and B (numbered, with evidence)
1. A retains legacy authority precisely where demotion needs to revoke it. FR-003 allows static IDs before checking role readability, and R-3 admits previously generated maintainer IDs keep approving after demotion. Stopping future copying does not distinguish historical generated rows from deliberate exceptions. An optional pruning report is not a complete migration.
2. A's strongest cost claim is conditional: NFR-001 says two normal calls but ten worst-case calls; Q4 still leaves filter semantics and deployment access to verification. Its roster route also couples unrelated actors to a single malformed row (FR-002). B and C avoid roster completeness as an authorization prerequisite.
3. B's proposed permission endpoint has a missing parser contract. OQ-4 requires maintain/admin but leaves vocabulary unverified; E28 does not settle field selection or null identity. C section 4.1 supplies those obligations. This is incompleteness, not evidence B would intentionally trust `permission=write`.
4. B's eight-actor cap is not measured capacity (OQ-3); eligible actors past it are denied. C's twenty-request proposal has the same evidentiary weakness. Neither should be sold as the correct production number without deadline and workload evidence.
5. A FR-015 introduces new coarse refusal reasons; B NFR-007 better preserves existing output contracts. C also needs an explicit final mapping for its proposed detailed reasons before implementation (section 6).

## Concessions
C Q1's default acceptance of a privileged launch account is its most serious weakness. A warning cannot establish human intent on a shared login; prefer A's deny-by-role default until the owner explicitly accepts that risk, without importing A's general static-grant union.
C section 4.2 reaches into history-pagination mechanics beyond the membership defect. Keep the completeness requirement, but require evidence of an actual gap before changing unrelated history readers.
C's seven dense requirements are harder to trace than A's acceptance IDs. Its migration gate still needs a concrete state transition and authoritative acknowledgment record; the proposal must not invent a second trust store.
C rejects custom roles even when equivalent to maintain, sacrificing availability for an exact built-in-role contract (section 9). The owner must knowingly accept that limit.
No live credential, inherited-role or throughput checks were performed for this statement. These remain rollout gates, not inferred successes.

## Shared-assumption responses
A-001: QUALIFY. Token access is unverified for the deployed credential; C section 4.1 requires verification before activation. Read failure must deny, never request broader privileges automatically.
A-002: QUALIFY. A personal repository need not expose maintain at all. Verify owner/admin evidence and available human approvers; do not invent a maintain equivalent or silently restore static authority.
A-003: ACCEPT. Cycle-local staleness matches the next-cycle rule, conditional on successful fresh reads; disclose in-cycle demotion races and upstream propagation separately (C FR-002).
A-004: QUALIFY. Exclusions are trustworthy only after fresh validated policy loading at every boundary. C FR-003 denies on unreadable policy; a cached or malformed exclusion list is not acceptable evidence.

## Per-point winners
S-001: winner C. Its separate API, integrity and operations contracts expose failure boundaries most directly.
S-002: winner A. Numbered concrete fixtures make requirement coverage easier to prove.
S-003: winner A. Defaults, costs and consequences make owner choices explicit.
C-001: winner C. Explicit `role_name`, null-user handling and numeric identity binding close the endpoint contract.
C-002: winner none. Cycle-local lazy caching is sound, but neither actor cap has capacity evidence; A trades that problem for roster size and failure coupling.
C-003: winner C. Legacy grants must not silently survive demotion; intentional exceptions require a separate explicit decision.
C-004: winner A. Default denial through the role path best preserves the human gate while the owner decides.
C-005: winner C. Acknowledged activation is stronger than documentation or a transition report alone.
C-006: winner B. Reuse established refusal vocabulary and add structured diagnostic detail without breaking coarse contracts.
C-007: winner C. Preserve hand files without preserving their hidden authority; support empty legacy material after migration.
C-008: winner C. Explicit next-cycle residual risk avoids implying an atomic permission snapshot.
X-001: winner A. Shared-login role evidence is insufficient to infer a human approval by default.
X-002: winner C. Replacing legacy authority closes the generated-file demotion bypass; explicitly authorized exceptions remain a policy question.
X-003: winner C. The single-user endpoint with exact role and identity validation has the clearest authoritative-read contract.
X-004: winner none. Fixed roster cost and bounded actor cost serve different workloads; choose from measured candidate and roster sizes, within the same deadline.
