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
