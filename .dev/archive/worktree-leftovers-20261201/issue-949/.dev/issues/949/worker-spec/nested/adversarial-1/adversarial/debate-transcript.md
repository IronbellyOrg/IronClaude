# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe)
- Convergence threshold: 0.75
- Focus areas: All
- Advocate count: 3 (anonymized as A, B, C; blind mode on)
- Source of each round: round1-A/B/C.md, round2-A/B/C.md in this folder

## Round 1: Advocate Statements

### Variant A Advocate

# Round 1: Advocate statement for Variant A (architect)

## Position summary

A gives every governed level one adoption path (the existing `none` path, level as a parameter), with a versioned handoff module and an idempotent `retire` verb, so a later level or check is a new field or row, not a new code path. It needs two fixes from C (timeout handling, approval recheck), not a redesign.

## Steelman of B

B is the smallest correct change: the claim stops after Wave 7 and the coordinator calls `cmd_launch` unchanged, so preflight, L2, nonce and `already_launched` stay as tested, and no third agent needs closing. Its root cause ("split by level, not by actor") is the best diagnosis, and its channel comparison the only real weighing of alternatives.
**Critique:** B keeps two start mechanisms (`worker-start` at `none`, `orca agent launch` otherwise), so the coordinator owns an agent it does not supervise; B's §10 admits "not Run-bound; no sweep supervision".

## Steelman of C

C is the most rigorous about failure. It alone sees that `cmd_launch` checks the launch entry (`orca_worktree.py:1757`) but writes it after launch (`:1863`), and that a timeout unlinks the pending record though "an agent may have started" (`:1832`-`1834`); I confirmed both in source. Its revision checks, `worker-list` reconciliation and approval recheck are correct.
**Critique:** these controls sit in eight paragraph-length FRs that cannot be tested one by one, state is split over two files ("Multiple files are not one transaction"), no module owns the schema, and the execution start command is never named.

## Strengths claimed

1. **One path.** A's §1 and FR-9 put "all levels on one adoption path". A reuses `worker-start` and the brief's existing nonce marker (`brief.py:74`-`80`).
2. **Clear points for extension.** `issue_pipeline/handoff.py` offers `read`/`validate`/`transition`. The schema is versioned (`sc-handoff/v1`), and FR-8 refuses an unknown version, an unknown state or a backward state move.
3. **Bounded cleanup.** `retire` closes "only handles recorded in `handoff.json`". It is idempotent (`already_retired`), and it must finish before `pending` runs, so "at most one live nonce-bound agent" exists at any time (§6, §7).
4. **Intent recorded before launch.** FR-3 writes `state: "requested"` before `orca agent launch`, and §8 makes any entry other than `failed` return `already_launched`. For the setup launch, this closes the check-then-write gap that C identifies.
5. **Testable regressions.** AC-4 requires byte-identical `brief.build(N, "plan")` output, and AC-6 requires an unchanged argv snapshot for `full --submit`.
6. **Honest risks.** R-4 (whether the `result` block works with `worker_done`) and R-5 (OB-H1 does not yet cover agents started by `worker-start`) appear in no other variant.

## Weaknesses identified in B and C

1. **B:** two start mechanisms; the coordinator-owned agent is not Run-bound (§2, §10).
2. **B:** cleanup is only a "may" (FR-9), though the issue asks for earlier agents to be closed.
3. **B:** FR-1 moves `full --submit` without saying who opens the PR.
4. **C:** `handoff.json` and `coordinator-handoff.json` duplicate state, and FR-4 admits the pair is not atomic.
5. **C:** "verify the primary coordinator is available" (FR-1) has no mechanism and is redundant with its own file queue.

## Concessions

1. A's §8 "re-running the claim is safe" is wrong after a timeout (`orca_worktree.py:1832`-`1834`) and contradicts FR-3's pre-launch write. Fix: keep `requested` on timeout and adopt C's "ambiguous startup blocks another attempt".
2. A does not recheck approval at the coordinator's wake (C-015).
3. R-1 automates a person's release step; C's `cleanup-blocked` escalation is safer until the owner decides.
4. A accepts the issue's premises unchecked; B's correction is better.

## Shared-assumption responses

- **A-001 QUALIFY:** this holds under WORKER-CONTRACT; the spec must still say how the primary coordinator is identified.
- **A-002 QUALIFY:** this holds only with an atomic replace; A already requires one, and C's fsync should be added.
- **A-003 QUALIFY:** `created`-only authorization works; the spec must state that the adoption store serializes concurrent callers.
- **A-004 REJECT:** the code shows the check-then-write gap; a start-intent entry written before the launch is required.
- **A-005 ACCEPT:** the watcher's argv stays unchanged; A's regression tests pin it.
- **A-006 ACCEPT:** byte-identical tests guard level `none`.
- **A-007 ACCEPT:** all three flag it; OB-H1 observation is required before rollout.
- **A-008 ACCEPT:** a closed `checks` list and closed fields carry no issue text.
- **A-009 QUALIFY:** a reused worktree must also be checked for a leftover pending record or agent.
- **A-010 REJECT:** approval can go stale between the claim and the wake; recheck it at `adopt-create`.
- **A-011 QUALIFY:** `retire` closes the claim terminal, which stops a resume; the spec should state this.

## Per-point table

| ID | Superior | Reason |
|---|---|---|
| S-001 | A | Sequence and roles make the actors traceable |
| S-002 | B | Root cause grounds the design |
| S-003 | A | One-line FRs map to single tests |
| S-004 | A | Stubbed and snapshot ACs are executable |
| S-005 | A | Only variant with a roles table and sequence |
| S-006 | A | Named, actionable risks, not just unknowns |
| S-007 | A | Explicit forward-only states in one module |
| S-008 | B | Only variant that weighs alternatives |
| S-009 | A | Explicit non-goals prevent scope creep |
| S-010 | A | Relative paths survive in other checkouts |
| C-001 | A | Setup agent is bounded and retired by design |
| C-002 | A | One start path, `worker-start`, for every level |
| C-003 | A | Versioned single file; C duplicates state |
| C-004 | B | Best-argued channel choice |
| C-005 | A | Recorded-handle, idempotent `retire` |
| C-006 | C | Escalation beats automating a person's step |
| C-007 | C | Persisted execution nonce survives retries |
| C-008 | C | Revision checks plus fsync are stronger |
| C-009 | C | Blocks ambiguous restarts |
| C-010 | C | Lost-reply reconciliation is explicit |
| C-011 | B | File queue already covers coordinator absence |
| C-012 | A | Concrete level, row and nonce contract |
| C-013 | A | One role flag, smallest seam |
| C-014 | B | Corrects the issue's wrong premises |
| C-015 | C | Only variant that rechecks approval |
| C-016 | A | Continuation reaches the supervised worker unchanged |
| C-017 | C | Crash-injection tests cover real gaps |
| C-018 | A | New module isolates the schema |
| X-001 | A | Issue requests a restricted initial agent |
| X-002 | A | Submit path stays unchanged under the owner rules |
| X-003 | A | One supervised start path |
| X-004 | A | Required, recorded-only closure |
| X-005 | C | Timeout may leave a running agent |
| X-006 | C | Gap is real in the code |
| X-007 | C | Person-only release stays until the owner rules |
| X-008 | A | Needed for one adoption path |
| A-001 | A | Coordinator path matches the existing contract |
| A-002 | C | Covers torn writes |
| A-003 | C | Adds explicit serialization |
| A-004 | C | Identified the contradiction |
| A-005 | A | Watcher argv regression test |
| A-006 | A | Byte-identical test |
| A-007 | A | Names the `worker-start` coverage gap |
| A-008 | B | "No issue text enters the file" is strictest |
| A-009 | C | Persists canonical worktree identity |
| A-010 | C | Rechecks eligibility |
| A-011 | A | `retire` closes the claim terminal |

### Variant B Advocate

# Round 1 advocate statement: variant B (analyzer)

## Position summary
The second owner exists because Wave 8 is split by level, not by actor (B section 1.1). Removing the initial agent and moving the existing `cmd_launch` call to the coordinator fixes the cause with the fewest new parts. A and C add machinery that exists only to clean up an agent B never creates.

## Steelman of A
A's strongest case is a single adoption path for every level: the coordinator runs `adopt-create`, `retire`, `pending`, then `worker-start`. That gives a Run-bound supervised worker, a fresh nonce per agent, a versioned handoff (`sc-handoff/v1`), a one-live-agent invariant (`retire` before `pending`), and byte-identical regression tests (AC-4, AC-6). A also lists risks the others miss (R-4, R-5). Critique: A's fix for two owners is a third agent plus a new verb. It also needs `brief.build` to learn levels (FR-5), which B's section 2 shows has "no level slot". Its R-1 admits `retire` automates a step that is a person's action today (`claim.md:130`). Its "re-running the claim is safe" (section 8) conflicts with `cmd_launch`'s own timeout text, "an agent may have started" (B section 6).

## Steelman of C
C is the most rigorous about failure: an issue lock, expected-`revision` checks, fsync, SHA-256 inputs, a separate setup-launch identity, lost-reply reconciliation through `worker-list`, an approval recheck, and a crash-injection plan. It correctly spots that `pending` is not idempotent and that launch dedup checks before it writes. Critique: C keeps the initial agent, so most of this rigor guards a handoff between two agents that B shows is unnecessary. FR-3 and FR-4 specify a 20-field notification plus a second 17-field record for what is a ready flag. FR-5's five-state machine and the host-side cleanup path (FR-8) depend on a path C itself says does not exist, so the likely result is `cleanup-blocked`. C has no non-goals section and no rejected alternatives, and it bundles several rules into each FR, which makes them hard to test one at a time.

## Strengths claimed
1. Root cause first. Section 1.1 cites `claim.md:104-105`, `launch.py:145-166` and `WORKER-CONTRACT.md:314` against `:316`, which shows the repo already has one claim-owned and one coordinator-owned path. A and C do not explain why two owners exist.
2. Premise correction (section 1.2): the watcher does not alert the coordinator, and the Pipeline value is not always `none`. C notes the first point only in passing, and A accepts the issue's premises without comment.
3. Smallest change. FR-4 says `cmd_launch` is "unchanged in behaviour" and "only the caller changes". The files list is two docs, with `orca_worktree.py` marked "no logic change expected".
4. Ownership follows the creator, which is the project rule. With no initial agent there is no terminal to close, no session record to release, and no second nonce.
5. Channel analysis: Orca message, file and store entry are each weighed (section 4). The finding that the claim agent has no coordinator address (`launch.py:121-166`) disqualifies messaging.
6. Failure handling reuses one guard (`already_launched`) and refuses blind retry: "Retry is a person's decision". W-ENFORCEMENT-ABSENT never produces a hand-started, ungoverned agent (FR-5).
7. Honesty about limits: section 10 names five things that cannot be verified statically, including whether the guard accepts a coordinator-run launch.

## Weaknesses identified in A and C
1. A's unlink-and-retry (section 8) can start a second agent after a timeout that actually started one (X-005).
2. A's `retire` closes terminals by handle that A's R-2 says is unknown for the claim agent.
3. A's `setup` agent scope rests on prompt text only (R-3). That is weaker than having no agent to constrain.
4. C's coordinator-availability precheck (FR-1) runs before the claim agent has any way to address the coordinator. The same facts that rule out messaging make the check unimplementable as written.
5. C's cleanup requires "prove the initial and claim sessions stopped", but no existing verb does this, and C concedes release needs a person.
6. C's deterministic IDs, locks and revisions add several new failure modes: lock holders that die, and fsync behaviour that varies by filesystem. None are tested against this repo.

## Concessions
- B moves `full --submit` to the coordinator (X-002). Nobody verified that this is safe, and A's and C's choice to leave it alone is the lower-risk reading of the issue.
- B has no write-integrity rules: no atomic replace, no hash, no revision. A torn `handoff.md` is possible (A-002), and B's "single guard" claim is exposed by C's check-then-write point.
- B has no approval recheck at launch (A-010), no versioned schema, and only one status value.
- A coordinator-run launch loses Run-binding, and B defers that to follow-up.
- A's roles table and 9-step sequence are clearer than B's prose.

## Shared-assumption responses
- A-001: QUALIFY. Holds only with a wake schedule; B names the wake but not coordinator identity.
- A-002: QUALIFY. A file notification needs atomic writes; C's rules should be adopted.
- A-003: QUALIFY. `adopt-create` is at-most-once only if the store serializes callers; unverified.
- A-004: QUALIFY. B has one launcher, so the claim-time race goes, but double coordinator wakes remain.
- A-005: ACCEPT. The watcher prompt is unchanged in B, and tests prove it.
- A-006: ACCEPT. B's FR-1 leaves `none` untouched and AC-4 pins it.
- A-007: ACCEPT. All three flag it; B lists it first under section 10.
- A-008: ACCEPT. B's handoff has four fixed lines and no issue text.
- A-009: QUALIFY. A reused worktree may hold a stale prompt; `cmd_launch` has a `stale_prompt` check, but it is untested here.
- A-010: QUALIFY. Approval can age between claim and wake; B needs a recheck at launch.
- A-011: QUALIFY. FR-8 says the claim agent never acts again, but nothing stops a resumed session.

## Per-point table
| Point | Superior | Reason |
|---|---|---|
| S-001 | B | Root cause leads the structure |
| S-002 | B | Diagnoses before prescribing |
| S-003 | A | One-line, separately testable FRs |
| S-004 | A | Stubs and snapshot tests are testable |
| S-005 | A | Roles table and sequence |
| S-006 | A | Risks cover more than B's list |
| S-007 | C | Named transitions, no reset on error |
| S-008 | B | Only variant weighing alternatives |
| S-009 | A | Explicit non-goals |
| S-010 | C | Absolute paths unambiguous |
| C-001 | B | No agent to create or clean |
| C-002 | B | Reuses existing launch |
| C-003 | A | Versioned schema, state field |
| C-004 | B | Three channels weighed |
| C-005 | B | Nothing to retire |
| C-006 | B | Avoids unavailable release path |
| C-007 | C | Persists nonce before startup |
| C-008 | C | Lock, revision, fsync |
| C-009 | C | Ambiguous startup blocks retry |
| C-010 | C | Reconciles lost reply |
| C-011 | C | Availability precheck |
| C-012 | B | No brief change needed |
| C-013 | B | `cmd_launch` unchanged |
| C-014 | B | Corrects issue premises |
| C-015 | C | Approval carry-over rule |
| C-016 | B | Names who writes `continue.md` |
| C-017 | B | Adds text-agreement test |
| C-018 | B | Smallest file list |
| X-001 | B | Third agent adds cost, not value |
| X-002 | A | Submit left unchanged, lower risk |
| X-003 | B | Brief path is larger change |
| X-004 | B | Closure optional, never blocks |
| X-005 | C | Timeout may mean started |
| X-006 | C | Finds check-then-write gap |
| X-007 | C | Release needs person |
| X-008 | B | Excludes unneeded work |
| A-001 | C | Adds availability check |
| A-002 | C | Atomic write rules |
| A-003 | C | Adds a lock |
| A-004 | C | Identifies the gap |
| A-005 | B | Tests prove prompt unchanged |
| A-006 | A | Byte-identical tests |
| A-007 | B | Lists guard acceptance unverified |
| A-008 | B | Fixed lines only |
| A-009 | B | Names stale-prompt check |
| A-010 | C | Rechecks approval |
| A-011 | B | FR-8 bars claim agent actions |

### Variant C Advocate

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

## Round 2: Rebuttals

### Variant A Rebuttal

# Round 2: rebuttal for Variant A (architect)

## 1. Answers to criticisms of A

- **"A third agent and a new verb to fix two owners" (B).** The steelman: B removes the cause instead of managing it. Partly conceded. The IR-4 preflight and L2 install already run in the claim process (`orca_worktree.py:1777`-`1806`), so the initial agent adds only checks taken from inside the agent's own environment, which the preflight admits it cannot see. That benefit is small. A keeps the initial agent only because the issue asks for it.
- **"`brief.build` has no level slot" (B).** This is correct: the docstring says the brief is "used only at launch level `none`" and its rows "stop before `/sc:implement`". But the governed worker path is already half built. `build` takes a `nonce` and emits the `[sc-launch:v1:<nonce>]` marker, and `cmd_pending` exists "for a coordinator-started worker (G2)" (`orca_worktree.py:1557`). FR-5 adds a level and one row to an existing binding. It does not create a new mechanism.
- **R-1 automates a person's step (B).** Conceded, as in round 1. `retire` should return `cleanup-blocked` until the owner rules.
- **`retire` relies on a claim handle that R-2 says is unknown (B).** Partly conceded. Section 6 already falls back to `W-CLAIM-TAB-LEFT` and never fails, so on that point A behaves like B's optional close. It closes the initial agent's terminal by its recorded handle.
- **Setup scope rests only on the prompt (B).** Conceded. The level `worktree` bounds it, but having no agent at all is stronger.
- **Retry is unsafe and publication semantics conflict (B, C).** Conceded. The fix uses A's own states: a definite failure moves `requested` to `failed`, which allows a re-run; a timeout leaves `requested` in place, which blocks a re-run until a person checks Orca. New point: the atomic-replace pattern (`:1546`-`1551`) overwrites the target, so the first `requested` write must use an exclusive create on the final name. Without it, two concurrent claims could both pass the check.

## 2. Updated view of B and C

**B:** The contract supports B more than I allowed in round 1. "Completion" already reads a launched agent's `result.md` through the sweep, so a coordinator-run `cmd_launch` fits the existing completion step. My "unsupervised" charge still stands, because Run binding is deferred, but it weighs less. The duty "Worktree, then worker" ("the worktree is never left without one or used by anyone else") counts against A's initial agent and in favour of starting one agent per worktree.

**C:** Its controls hold up against the code. The contract also says "nothing starts for a project while its coordinator is down", and A's initial agent starts whether or not the coordinator is up. C's availability check therefore fixes a defect in A, not a redundancy. C's split across two files and its bundled requirements remain weaknesses.

## 3. New evidence

1. `cmd_pending` and the brief's nonce marker already exist for governed workers that `worker-start` starts (supports X-003 and C-002).
2. `publish_pending` is not an exclusive create on the final name (affects C-008, X-006 and A-004).
3. The "Completion" and "Worktree, then worker" duties in `WORKER-CONTRACT.md` (supports B on C-001 and X-001; I lowered my confidence).
4. "Nothing starts while its coordinator is down" (C-011 changes to C).

## 4. Table

Changed from round 1: **S-007 A→C**, **C-011 B→C**. Lowered confidence: C-001, X-001, C-005, X-004.

| point ID | superior variant | confidence |
|---|---|---|
| S-001 | A | 65 |
| S-002 | B | 80 |
| S-003 | A | 80 |
| S-004 | A | 70 |
| S-005 | A | 85 |
| S-006 | A | 60 |
| S-007 | C | 65 |
| S-008 | B | 90 |
| S-009 | A | 75 |
| S-010 | A | 60 |
| C-001 | A | 55 |
| C-002 | A | 65 |
| C-003 | A | 65 |
| C-004 | B | 80 |
| C-005 | A | 55 |
| C-006 | C | 80 |
| C-007 | C | 75 |
| C-008 | C | 85 |
| C-009 | C | 85 |
| C-010 | C | 80 |
| C-011 | C | 65 |
| C-012 | A | 65 |
| C-013 | A | 55 |
| C-014 | B | 85 |
| C-015 | C | 90 |
| C-016 | A | 55 |
| C-017 | C | 75 |
| C-018 | A | 55 |
| X-001 | A | 55 |
| X-002 | A | 75 |
| X-003 | A | 65 |
| X-004 | A | 55 |
| X-005 | C | 90 |
| X-006 | C | 90 |
| X-007 | C | 85 |
| X-008 | A | 60 |
| A-001 | A | 60 |
| A-002 | C | 85 |
| A-003 | C | 75 |
| A-004 | C | 90 |
| A-005 | A | 70 |
| A-006 | A | 75 |
| A-007 | A | 60 |
| A-008 | B | 65 |
| A-009 | C | 75 |
| A-010 | C | 90 |
| A-011 | A | 60 |

### Variant B Rebuttal

# Round 2: rebuttal for Variant B (analyzer)

## 1. Answers to criticisms of B

**"Two start mechanisms; the coordinator-owned agent is not Run-bound" (A, C).** Steelman: one supervised path, `worker-start`, gives sweep supervision and a fresh nonce per agent. Partly conceded. Run-binding is a real gap and B only defers it (section 2, section 10). But B does not add a mechanism. `WORKER-CONTRACT.md:314` and `:316` already hold both paths, split by level. B changes who owns the worktree and leaves how the agent starts alone. A's own round 2 grants that completion already reads a launched agent's `result.md`, so the supervision loss is smaller than A's round 1 claimed.

**"FR-1 moves `full --submit` without saying who opens the PR" (A, C).** Answered with source. In `orca_worktree.py`, `--submit` is only a flag on `prompt` and `launch` (lines 1923, 1934), is legal only with level `full` (line 1950), and only adds a `submit` block to the rendered prompt (line 796). The launched agent opens the PR, whoever calls `launch`. Moving the caller changes nothing about the PR. Leaving `full --submit` on the claim path would keep two owners at a governed level, which is the bug. I now count X-002 for B, with limited confidence, because the owner never said whether submit counts as `full`.

**"`already_launched` is not a single guard" (C).** Conceded. A confirmed the same lines I had: the check precedes the write (the check near `:1757`, `record_launch` at `:1863`), so "the single guard" is overstated. B's narrower reply is that the race needs two simultaneous callers. B has one launcher, the coordinator, serialized by the `adopt-create` row. A and C both flagged that serialization as unverified (A-003), so I do not claim it. The wording should say "guard plus a serialized adoption row".

**"No approval recheck" (A, C).** Conceded (C-015). One line in FR-3 fixes it: the coordinator rechecks claim eligibility before `launch`.

**"Cleanup is only a 'may'" (A).** Partly conceded. B has no initial agent, so nothing needs a session release. The claim terminal stays open when the handle is unknown. That is hygiene, not a correctness gap, but the issue does ask for earlier agents to be closed, and B does not require it.

**"No write-integrity rules" (C).** Conceded (A-002). `handoff.md` has four fixed lines and the truth sits in `worktree.json`, but a torn file is not detected. Adopt an atomic replace. The hashes, lock and revision in C are more than a ready flag needs.

**"No roles table or sequence" (A).** Conceded (S-001, S-005).

## 2. Updated view of A and C

**A:** Its concessions (unlink-and-retry, no approval recheck, `retire` automating a person's step, setup scope resting only on the prompt) removed most of what I attacked. What remains is a third agent, a new verb and a brief change. A's design is the right base if the owner insists on an initial agent. Its roles table and sequence are the clearest artifacts in the set.

**C:** Its controls fit the code (lost-reply reconciliation, ambiguous startup blocking retry, persisted nonce). A also showed that the contract's "nothing starts while its coordinator is down" makes C's availability check a defect fix against an initial agent that starts regardless. That check is unnecessary in B, because no agent starts until the coordinator wakes. C's cost is bundled FRs, two files and a `cleanup-blocked` path that is likely to be the usual result. If the owner wants the initial agent, C plus A's sequence is the strongest.

## 3. New evidence

1. `--submit` is a prompt flag tied to level `full` (`orca_worktree.py:796, 1923, 1934, 1950`), so submit ownership follows the launched agent, not the caller.
2. The contract's "nothing starts while the coordinator is down" is met by B's design with no extra check. That moves C-011 to B.
3. The launched/failed save comment at `:1744` shows `launch` already records its own outcome. B's "coordinator records the result" needs no new store.

## 4. Table

Changed from round 1: **S-001 B→A, C-011 C→B, C-017 B→C, X-002 A→B, A-009 B→C, A-011 B→C**. Lowered confidence: C-001, C-005, C-006, X-001, X-004.

| point ID | superior variant | confidence |
|---|---|---|
| S-001 | A | 60 |
| S-002 | B | 85 |
| S-003 | A | 75 |
| S-004 | A | 65 |
| S-005 | A | 85 |
| S-006 | A | 60 |
| S-007 | C | 70 |
| S-008 | B | 95 |
| S-009 | A | 75 |
| S-010 | C | 55 |
| C-001 | B | 55 |
| C-002 | B | 55 |
| C-003 | A | 55 |
| C-004 | B | 80 |
| C-005 | B | 60 |
| C-006 | B | 55 |
| C-007 | C | 75 |
| C-008 | C | 80 |
| C-009 | C | 80 |
| C-010 | C | 75 |
| C-011 | B | 60 |
| C-012 | B | 55 |
| C-013 | B | 60 |
| C-014 | B | 90 |
| C-015 | C | 90 |
| C-016 | B | 55 |
| C-017 | C | 60 |
| C-018 | B | 75 |
| X-001 | B | 60 |
| X-002 | B | 55 |
| X-003 | B | 55 |
| X-004 | B | 55 |
| X-005 | C | 90 |
| X-006 | C | 85 |
| X-007 | C | 80 |
| X-008 | B | 55 |
| A-001 | C | 60 |
| A-002 | C | 80 |
| A-003 | C | 70 |
| A-004 | C | 90 |
| A-005 | B | 55 |
| A-006 | A | 65 |
| A-007 | B | 60 |
| A-008 | B | 65 |
| A-009 | C | 60 |
| A-010 | C | 90 |
| A-011 | C | 55 |

### Variant C Rebuttal

# Round 2: C rebuttal (backend)

## Answers to criticisms of C

**Steelman first:** A offers the clearest implementable sequence; B eliminates an agent whose useful work is mostly already performed. Neither simplicity nor clear presentation should be dismissed as cosmetic.

- **Bundled requirements, missing module/interface/start command, no non-goals or alternatives:** conceded. C names a validated helper but not its owner or callable interface. Its worker-start reference in FR-8 does not replace an explicit startup instruction. A wins those implementation seams; B wins alternatives analysis. Split C's paragraphs into independently testable obligations.
- **Two files duplicate state and cannot commit together:** partly conceded. FR-2 makes setup evidence immutable; FR-3 owns mutable progress. They serve different purposes, not two equal authorities. Nevertheless, FR-4's acknowledgement of non-atomicity is not a complete recovery algorithm. Specify publication ordering and recovery for each interrupted write; prefer A's smaller schema until that exists.
- **Too many fields for a ready flag:** session identities, approval identity and saved launch intent support recovery, not readiness alone. Hashes detect changed inputs, not approval. Concede that every copied field needs justification; B's fixed-data notification is stronger against accidental instruction handling.
- **Availability check is unimplementable or redundant:** concede the missing authoritative coordinator lookup and availability proof. Missing messaging coordinates do not prove that lookup impossible. A's second-round contract evidence establishes the requirement; durable queuing does not authorize starting setup while the coordinator is down. B satisfies this more cheaply by not starting setup, but C still needs the check if setup remains.
- **Initial agent is unnecessary:** B's strongest criticism stands: C has not demonstrated enough additional value to justify it independently. C retains the requested role, not a proven architectural necessity. Removing it requires an explicit scope decision, not a claim that cleanup alone supplies value.
- **Cleanup needs an unavailable host path and likely blocks:** conceded as a delivery blocker, not evidence that unsafe release is acceptable. C explicitly escalates instead of inventing authority. The claim-terminal handle and resumed-session fencing are also unresolved; proving termination once does not prevent later resume. No runtime evidence establishes how often cleanup would block.
- **Locks, revisions and fsync introduce failures and are untested:** conceded. Specify shared-lock location, process-death recovery and filesystem support. Still, immutable publication cannot serialize mutable launch decisions; B's admitted duplicate-wake race survives without serialization. C's crash tests are proposed checks, not results.

## Updated assessment

**A:** Its timeout, approval and release concessions substantially narrow our disagreement. Its proposed exclusive-create correction also recognizes that atomic replacement alone is insufficient. Those are repairs, not properties already guaranteed by A. Prefer A's sequence, named schema owner and concrete startup seam, supplemented by C's reconciliation rules.

**B:** Completion support makes its missing Run binding less damaging than I argued, though completion observation is not supervised Dispatch recovery. Its submit defense defeats my narrower claim that changing the caller necessarily changes who opens the PR. I now prefer B on X-002, cautiously: equivalent prompt rendering does not settle authorization or scope. B remains the smallest candidate if setup is waived, but its admitted integrity, approval and concurrency gaps still need fixes.

## New evidence

- `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/core/WORKER-CONTRACT.md:311-319` confirms coordinator downtime blocks starts, specifies worker-start adoption, and already accepts launched-agent completion files. This supports C's availability requirement and B's completion defense simultaneously.
- `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:770-802,1910-1952` confirms submit selects an additional prompt block and requires full level; it is not a separate caller-owned submission operation.

Changed from round 1: **S-006 B→A; C-002 C→A; C-003 C→A; C-013 C→A; X-002 A→B; X-003 C→A; A-008 C→B.** A's explicit risks and concrete interfaces deserve more weight. Runtime enforcement, cleanup and lock recovery remain unchecked.

| point ID | superior variant | confidence 50-100 |
|---|---|---|
| S-001 | A | 90 |
| S-002 | B | 90 |
| S-003 | A | 90 |
| S-004 | A | 85 |
| S-005 | A | 95 |
| S-006 | A | 75 |
| S-007 | C | 80 |
| S-008 | B | 95 |
| S-009 | A | 90 |
| S-010 | C | 65 |
| C-001 | C | 55 |
| C-002 | A | 75 |
| C-003 | A | 65 |
| C-004 | B | 90 |
| C-005 | C | 60 |
| C-006 | C | 85 |
| C-007 | C | 90 |
| C-008 | C | 80 |
| C-009 | C | 90 |
| C-010 | C | 85 |
| C-011 | C | 60 |
| C-012 | A | 85 |
| C-013 | A | 65 |
| C-014 | B | 95 |
| C-015 | C | 95 |
| C-016 | B | 65 |
| C-017 | C | 85 |
| C-018 | B | 85 |
| X-001 | C | 55 |
| X-002 | B | 55 |
| X-003 | A | 75 |
| X-004 | C | 60 |
| X-005 | C | 95 |
| X-006 | C | 95 |
| X-007 | C | 90 |
| X-008 | A | 85 |
| A-001 | C | 55 |
| A-002 | C | 85 |
| A-003 | C | 75 |
| A-004 | C | 95 |
| A-005 | C | 65 |
| A-006 | A | 90 |
| A-007 | B | 70 |
| A-008 | B | 80 |
| A-009 | C | 85 |
| A-010 | C | 95 |
| A-011 | C | 55 |


## Round 2.5: Invariant Probe (summary)

Full table: invariant-probe.md. 13 findings; 11 UNADDRESSED (HIGH 6: INV-001, INV-002, INV-003, INV-004, INV-006, INV-013; MEDIUM 5: INV-007 to INV-011).

## Scoring Matrix

Basis: total diff points = 10 S + 18 C + 8 X + 11 A = 47 (U- points are not scored). Final position is each advocate's round-2 table. For A- points the ACCEPT/REJECT/QUALIFY responses decide; the round-2 files restate no responses, so the round-1 responses stand. Confidence: unanimous starts at 90 (95 if the advocates' mean round-2 confidence is 85 or more), majority at the two majority advocates' mean confidence clamped to 60-89, unresolved at 50. Add 10 when a losing variant's advocate conceded in text, including a stated position change. Unanimous results cap at 99 because no point has all three explicit concessions. Majority results cap at 89.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|---|---|---|---|---|
| S-001 | L1 | A | 99 | All three name A in round 2 (C and B moved to A); B conceded. Sequence and roles make the actors traceable. |
| S-002 | L2 | B | 95 | Unanimous B. The root-cause opening grounds the design before it prescribes. |
| S-003 | L2 | A | 99 | Unanimous A; C conceded its bundled FRs. One-line FRs map to single tests. |
| S-004 | L1 | A | 90 | Unanimous A. Stubbed and snapshot ACs are executable. |
| S-005 | L2 | A | 99 | Unanimous A; B conceded. Only A has a roles table and sequence. |
| S-006 | L2 | A | 90 | Unanimous A in round 2 (C moved from B). A's named risks R-1 to R-5 are actionable. |
| S-007 | L3 | C | 99 | Unanimous C; A moved to C in round 2. Named transitions that keep the last committed state on error. |
| S-008 | L2 | B | 99 | Unanimous B; C conceded. B is the only variant that weighs alternatives. |
| S-009 | L1 | A | 99 | Unanimous A; C conceded. Explicit non-goals constrain scope. |
| S-010 | L1 | C | 60 | B and C pick C; A dissents (relative paths). Absolute paths identify sources without ambiguity. |
| C-001 | L2 | Unresolved | 50 | A (keep a bounded setup agent), B (no agent needed) and C (keep it) all differ in round 2, at confidence 55 each. |
| C-002 | L2 | A | 80 | A and C pick A; B dissents. C conceded that A gives the concrete start command. |
| C-003 | L2 | A | 99 | Unanimous A in round 2; C conceded its two-file split. One versioned handoff file beats duplicated state. |
| C-004 | L2 | B | 90 | Unanimous B. B alone weighs the three channels. |
| C-005 | L3 | Unresolved | 50 | A (recorded-handle retire), B (nothing to retire) and C (prove stopped) all differ. |
| C-006 | L3 | C | 89 | A and C pick C; B dissents; A conceded that R-1 automates a person's step. Escalation beats automating release. |
| C-007 | L3 | C | 90 | Unanimous C. Persisting the execution nonce survives retries. |
| C-008 | L3 | C | 99 | Unanimous C; B conceded it has no write-integrity rules. Revision checks plus fsync are stronger. |
| C-009 | L3 | C | 99 | Unanimous C; A conceded that re-running the claim is unsafe after a timeout. Ambiguous startup blocks another attempt. |
| C-010 | L3 | C | 90 | Unanimous C. Lost-reply reconciliation through `worker-list` is explicit. |
| C-011 | L3 | C | 62 | A and C pick C; B dissents in round 2. The contract says nothing starts while the coordinator is down. |
| C-012 | L2 | A | 75 | A and C pick A; B dissents. A gives a concrete level, row and nonce contract for `brief.build`. |
| C-013 | L2 | A | 70 | A and C pick A (C moved to A and conceded); B dissents. A's single `--role` flag is the smallest seam. |
| C-014 | L2 | B | 99 | Unanimous B; A conceded. B corrects the issue's wrong premises. |
| C-015 | L3 | C | 99 | Unanimous C; A and B conceded. Only C rechecks approval on ownership transfer. |
| C-016 | L2 | B | 60 | B and C pick B; A dissents. B names who writes `continue.md`. |
| C-017 | L2 | C | 99 | Unanimous C in round 2; B moved to C. Crash-injection and concurrency tests cover real gaps. |
| C-018 | L1 | B | 80 | B and C pick B; A dissents. B has the smallest file list. |
| X-001 | L2 | Unresolved | 50 | A (initial agent exists), B (not needed) and C (retain it) all differ at confidence 55 to 60. |
| X-002 | L3 | B | 60 | B and C pick B (C moved from A); A holds A. Submit is a prompt flag tied to level `full`, so a caller change does not change who opens the PR. |
| X-003 | L2 | A | 80 | A and C pick A (C moved and conceded); B dissents but partly conceded the Run-binding gap. One supervised `worker-start` path. |
| X-004 | L3 | Unresolved | 50 | A (required recorded-only closure), B (optional) and C (prove stopped) all differ. |
| X-005 | L3 | C | 99 | Unanimous C; A conceded. A timeout may mean the agent started, so no blind retry. |
| X-006 | L3 | C | 99 | Unanimous C; B conceded. The launch check precedes the entry write. |
| X-007 | L3 | C | 99 | Unanimous C; A conceded. Release of the dead session stays a person's step. |
| X-008 | L2 | A | 72 | A and C pick A; B dissents. One adoption path needs a level-aware brief. |
| A-001 | L3 | QUALIFY | 90 | All three QUALIFY. Coordinator identity and wake discovery must be specified. |
| A-002 | L3 | QUALIFY | 90 | All three QUALIFY. Atomic replace plus fsync and invalid-record blocking are needed. |
| A-003 | L3 | QUALIFY | 90 | All three QUALIFY. The adoption store must serialize concurrent callers. |
| A-004 | L3 | REJECT | 80 | A and C REJECT, B QUALIFY; B conceded the check-then-write gap. A start-intent entry must be written before launch. |
| A-005 | L2 | ACCEPT | 70 | A and B ACCEPT, C QUALIFY. The watcher argv stays unchanged and tests pin it. |
| A-006 | L2 | ACCEPT | 90 | All three ACCEPT. Level `none` is protected by byte-identical regression tests. |
| A-007 | L3 | ACCEPT | 70 | A and B ACCEPT, C QUALIFY (observe real binding before rollout). All three flag the OB-H1 gap. |
| A-008 | L2 | ACCEPT | 90 | All three ACCEPT. Handoff fields are data, never executable text. |
| A-009 | L3 | QUALIFY | 70 | A and B QUALIFY, C REJECT. A reused worktree must be checked for leftover records or agents. |
| A-010 | L3 | REJECT | 80 | A and C REJECT, B QUALIFY; B conceded the approval recheck. Eligibility must be rechecked at launch. |
| A-011 | L3 | QUALIFY | 90 | All three QUALIFY. Ending a turn does not stop a resumed session. |

## Convergence Assessment

- Points resolved: 43 of 47 (agreed = unanimous or majority; unresolved = no majority).
- Round 1 alignment: 40 / 47 = 0.851. Unresolved in round 1: C-001, C-002, C-005, C-013, X-001, X-003, X-004 (7).
- Round 2 alignment: 43 / 47 = 0.915. Round 2 resolved C-002, C-013 and X-003 (C moved to A on each).
- Threshold: 0.75.
- Status: CONVERGED (diff-point score only).
- Unresolved point IDs (4): C-001, C-005, X-001, X-004.
- All four turn on one disputed question: whether an initial agent exists and how earlier sessions are closed.

## Taxonomy Coverage

A point counts as addressed when at least two advocates gave a round-2 position. All three advocates gave a round-2 position on every point, so every point is addressed.

| Level | Points | Addressed | Agreed | Unresolved |
|---|---|---|---|---|
| L1 | 5 | 5 | 5 | 0 |
| L2 | 20 | 20 | 18 | 2 (C-001, X-001) |
| L3 | 22 | 22 | 20 | 2 (C-005, X-004) |
| Total | 47 | 47 | 43 | 4 |

L1 points: S-001, S-004, S-009, S-010, C-018.

Gate: PASS. Each of L1, L2 and L3 has at least one addressed point.

## Points Won

S, C and X points (36), final matrix:

| Variant | S | C | X | Total |
|---|---|---|---|---|
| A | 6 | 4 | 2 | 12 |
| B | 2 | 4 | 1 | 7 |
| C | 2 | 8 | 3 | 13 |
| Unresolved | 0 | 2 | 2 | 4 |

A- shared-assumption points (11), by response: ACCEPT 4 (A-005, A-006, A-007, A-008), REJECT 2 (A-004, A-010), QUALIFY 5 (A-001, A-002, A-003, A-009, A-011). All 11 agreed; none unresolved.

Overall unresolved: 4 of 47.

## Convergence Gate (final)

- Diff-point score: round 2 = 0.915 (43 of 47) against threshold 0.75: passes.
- Taxonomy coverage gate: see Taxonomy Coverage above.
- Invariant probe gate: 6 HIGH-severity UNADDRESSED invariants (INV-001, INV-002, INV-003, INV-004, INV-006, INV-013).
- Final status: BLOCKED_BY_INVARIANTS (not CONVERGED). Depth standard has no Round 3, so the items are not debated further; they are carried into the merged output as mandatory open requirements and listed in unaddressed_invariants of the return contract.

## Addendum: coordinator gaps

After Round 2.5 the owner approved four more gaps (no Orca Task for worktree and full claims, one Run bound per coordinator, worktrees that span Runs, the handoff missing from the contract). They were probed once by the fault-finder (gap-probe.md) and are not part of the advocates' rounds. Gate result unchanged: BLOCKED_BY_INVARIANTS, now with 11 HIGH UNADDRESSED items.
