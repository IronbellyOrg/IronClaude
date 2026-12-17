## Position summary

C is the strongest backend contract because it treats ownership transfer as a recoverable operation, not merely a change of launcher. Its strongest protections address uncertain startup, concurrent writers, approval freshness, and narrowly targeted cleanup; its presentation and implementation detail need tightening.

## Steelman of A

A makes coordinator ownership understandable and implementable: §3 names every actor, §4 gives an ordered sequence, and FR-5 preserves existing brief output. Its explicit `retire` operation and separate nonces offer a practical bridge to supervised execution. That clarity deserves incorporation into C.

## Steelman of B

B correctly asks whether another agent needs to exist. §2 shows setup and preflight already run without an agent; retaining the existing launcher minimizes changed enforcement behavior. Its notification comparison and explicit runtime unknowns are unusually useful. If the initial-agent requirement were negotiable, B would be the strongest simplification candidate.

## Strengths claimed

1. **Retries preserve identity.** C FR-6 says retries use saved intent rather than republish a nonce; FR-8 repairs a single matching Dispatch after a lost reply. A timeout is not proof that startup failed.
2. **Concurrency has a contract.** C FR-4 requires an issue lock and expected revision; stale writers receive `conflict` without mutation. Atomic replacement alone cannot prevent two actors making the same decision.
3. **Evidence survives transfer.** C FR-2 makes publication immutable and hashes inputs; FR-4 validates identity and worktree membership. FR-7 explicitly states, “Ownership transfer grants no additional approval.”
4. **Cleanup does not invent authority.** C FR-8 requires verified temporary identities and an authorized host-side release path; otherwise it records `cleanup-blocked`. It preserves execution bindings and evidence.
5. **Operational failures are testable.** C acceptance criteria inject crashes around startup, adoption marking, mirror writes, and cleanup, rather than testing only successful sequential calls.

## Weaknesses identified in A and B

1. **A overstates retry safety.** A §8 calls re-running after failed launch safe. C Grounding identifies the timeout ambiguity and post-launch recording gap; A must distinguish definite failure from uncertain success.
2. **A leaves inconsistent publication semantics.** FR-3 writes `requested` before launch, but §8 says a failed initial launch leaves no handoff. The compensating transition and crash behavior are unspecified.
3. **B mistakes sequential deduplication for concurrency protection.** B §6 calls `already_launched` “the single guard.” C Grounding identifies check-before/start-before-record ordering; simultaneous callers can both pass that check.
4. **B defers the ownership evidence.** B §2 explicitly leaves Run-binding as follow-up. Creator ownership alone does not supply the confirmed Dispatch required by C FR-5/FR-6 for recoverable supervision.
5. **B expands scope.** B FR-1 includes submit, whereas A §2 and C Scope preserve it. This changes another operational path without resolving its supervision implications.

## Concessions

C bundles too many obligations per requirement and introduces two records without naming the helper module or specifying its callable interface. Primary-coordinator identity, shared-lock placement, availability proof, and resumed-session fencing remain underspecified. Hashes prove consistency, not approval. Its extra initial agent costs more than B; its cleanup gate can delay useful work. Adopt A’s sequence and test labels, and B’s alternatives analysis. Source inspection was limited to launch, pending publication, and adoption logic; runtime behavior remains untested.

## Shared-assumption responses

- A-001 — QUALIFY: Primary identity and wake discovery need an authoritative lookup and split-brain prevention.
- A-002 — QUALIFY: Durability helps only when both paths remain readable and invalid records block startup.
- A-003 — QUALIFY: Existing adoption locking protects one store, not every launch side effect or separate checkout.
- A-004 — REJECT: Checking before launch and recording afterward cannot alone prevent concurrent starts.
- A-005 — QUALIFY: Unchanged watcher prompts still require current installed instructions and cross-checkout serialization.
- A-006 — ACCEPT: Preserve existing behavior and prove it with explicit regression tests.
- A-007 — QUALIFY: Observe actual governed-worker binding before rollout; static preflight is insufficient.
- A-008 — ACCEPT: Validate fields as data and never execute handoff content as instructions.
- A-009 — REJECT: Reuse is not cleanliness; reconcile existing sessions, bindings, and artifacts first.
- A-010 — REJECT: Delayed startup requires current eligibility, not merely historical approval.
- A-011 — QUALIFY: Ending a turn is insufficient; termination and protection against resumed actors need enforcement.

## Per-point table

| Point ID | Superior variant | One-line reason |
|---|---|---|
| S-001 | A | Clear navigation. |
| S-002 | B | Explains the ownership split. |
| S-003 | A | Requirements are independently testable. |
| S-004 | A | Labels support precise traceability. |
| S-005 | A | Actors and order are explicit. |
| S-006 | B | Runtime unknowns are isolated. |
| S-007 | C | Errors preserve committed state. |
| S-008 | B | Alternatives receive explicit comparison. |
| S-009 | A | Non-goals constrain scope. |
| S-010 | C | Absolute citations identify sources. |
| C-001 | C | Retains scoped initial role. |
| C-002 | C | Requires confirmed supervised ownership. |
| C-003 | C | Separates immutable evidence from progress. |
| C-004 | B | Explains channel tradeoffs. |
| C-005 | C | Requires verified termination. |
| C-006 | C | Respects release authority. |
| C-007 | C | Persists nonce identity across retries. |
| C-008 | C | Rejects concurrent stale writers. |
| C-009 | C | Separates role identities. |
| C-010 | C | Reconciles lost replies explicitly. |
| C-011 | C | Blocks substitute ownership. |
| C-012 | A | Defines concrete brief changes. |
| C-013 | C | Preserves execution identity separately. |
| C-014 | B | Corrects premises directly. |
| C-015 | C | Rechecks approval authority. |
| C-016 | B | Names continuation’s responsible actor. |
| C-017 | C | Exercises crashes and concurrency. |
| C-018 | B | Smallest change surface. |
| X-001 | C | Preserves requested setup role. |
| X-002 | A | Explicitly protects submit behavior. |
| X-003 | C | Requires recoverable Dispatch binding. |
| X-004 | C | Proves temporary sessions stopped. |
| X-005 | C | Uncertainty never permits blind retry. |
| X-006 | C | Identifies deduplication race. |
| X-007 | C | Refuses unauthorized release. |
| X-008 | A | Brief extension is concrete. |
| A-001 | C | Names primary identity requirement. |
| A-002 | C | Detects invalid publication. |
| A-003 | C | Preserves conservative reservation semantics. |
| A-004 | C | Recognizes check/write gap. |
| A-005 | C | Adds cross-checkout serialization. |
| A-006 | A | Stronger unchanged-output criterion. |
| A-007 | B | Explicit runtime verification gaps. |
| A-008 | C | Validates structured factual references. |
| A-009 | C | Reconciles legacy identities. |
| A-010 | C | Rechecks current eligibility. |
| A-011 | C | Requires stopped-session evidence. |
