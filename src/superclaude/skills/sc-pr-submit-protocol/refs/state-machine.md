# State Machine (FSM) — the single source for all `--monitor` ordinals

This ref defines the **one** finite state machine that the `sc:pr-submit` skill drives.
There are **not four implementations** — there is a single FSM, and the `--monitor {0,1,2,3}`
ordinal is a **capability ceiling** compared at **three gates plus one override**, never four
divergent code paths (spec §5).

> **Core purity (NFR-6 / AC-9, T-N50).** This file contains ZERO shell or version-control
> command tokens. State transitions are described abstractly — the side-effecting I/O (the review
> poll, the push, the reply/resolve) is performed by the skill's bash scripts and the SKILL.md VAL
> validator, never named here. The deterministic core (`fsm.py`) likewise consumes
> already-fetched, already-classified data.

The Python state enums drop the spec's prime (an apostrophe is an illegal Python identifier
char): spec `S4'_HALT_BEFORE_PUSH` is enum member `S4_HALT_BEFORE_PUSH`. **This ref retains the
primed spec name** `S4'_HALT_BEFORE_PUSH` in prose; only `models.py`/`fsm.py` identifiers use the
unprimed form.

## 5.1 States and terminals

Working states:

- `S0_IDLE` — the FSM at rest. At **L0 (`--monitor 0`)** the FSM **never leaves `S0_IDLE`**: the
  skill opens the PR and returns, byte-for-byte identical to today (**AC-1**, zero regression).
- `S2_CLASSIFY` (a.k.a. POLLING) — armed; polling for the review, then classifying findings. The
  round-budget gate (`round_counter >= max_rounds`) is evaluated here.
- `S2b_VERIFY` — verify-before-remediate content gate (FR-3.5, C3a); see §5.2.
- `S3_DIAGNOSE` — diagnosis via `> Skill sc:troubleshoot-protocol` (verified findings only).
- `S3_FIXING` — the skill applies the diagnosed edits in the working tree (L2+).
- `S7_VALIDATING` — runs the §10 validation gates (VG-1..VG-6, or the repository's declared checks) on the working-tree edits.
- `S4_PUSHING` — the authorized push side-effect (L3, gated by the §5.3 conjunction).
- `S4'_HALT_BEFORE_PUSH` (Python `S4_HALT_BEFORE_PUSH`) — L2 ceiling: validate, then HALT,
  leaving changes in the working tree with no commit / no push / no reply.
- `S6_REPLYING` — reply on the finding thread citing the fix + SHA + passing validation (or, when no check command applied, the sentence that no tests ran).
- `RESOLVING` — resolve the thread (after the reply).
- `S5_AWAITING_REREVIEW` — waiting for the re-review attributed to our pushed SHA.
- `S5a_RETRIGGER_REVIEW` (Python `S5A_RETRIGGER_REVIEW`) — V1.1 (FR-8): post one re-trigger comment
  per present reviewer (a push does NOT auto-trigger an Augment or a Codex re-review) BEFORE awaiting
  the re-review. Non-terminal.
- `S5b_AUGGIE_FALLBACK` (Python `S5B_AUGGIE_FALLBACK`) — V1.1 (FR-9/FR-10): the single-shot oversized-PR
  `/sc:auggie-review` fallback engaged on an Augment "abnormally large" decline. Non-terminal.
- `S5c_SILENCE_REREQUEST` (Python `S5C_SILENCE_REREQUEST`) — consider the one permitted INV-S1
  attempt after the silence window. Non-terminal. Does not tick `round_counter`. The state is
  not itself a POST; the SKILL may POST only via INV-S1 write-ahead.
- `PROPOSED` — L1 ceiling: present "fix these? y/n", apply NO edits.
- `REPORT_ONLY` — a finding routed here is reported, not remediated; consumes NO round.

Terminals (the FSM never transitions out of these):

- `TERMINAL_CLEAN` — clean re-review (or no Medium+ findings); done.
- `HALT_MAX_ROUNDS` (terminal `terminal_max_rounds`) — round cap reached with residual findings. At L3 the one final Medium fix (`SKILL.md` Wave 7) runs before this terminal is entered; no re-review follows it.
- `HALT_HUMAN` (terminal `terminal_halted`) — a `needs_human_decision` finding short-circuited.
- `VALIDATION_FAIL` — validation failed beyond the retry budget.
- `TERMINAL_TIMEOUT` — partial reviewer activity, but no classified review from any reviewer within
  `--timeout`.
- `TERMINAL_AUGMENT_NO_RESPONSE` — no configured reviewer (Augment, Codex) responded: zero
  Augment-attributed activity after the silence window (and the optional L3 poke) while Codex is
  absent too. The name is kept for compatibility. Wave 8 still waits; do not claim `TERMINAL_CLEAN`
  for the review.
- `TERMINAL_FAILED` — misrouted PR, corrupt run-log, or other unrecoverable failure.

**Reviewers.** Two reviewers (Augment, Codex) may review the PR. Their per-reviewer results are
merged into one round outcome (`clean` / `findings` / `declined` / no-response / timeout) **before**
the FSM sees an outcome, so this machine has no new state or edge for Codex: the FSM consumes the
merged outcome exactly as it consumed Augment's. A reviewer with no activity is recorded absent and
ignored. In `S5_AWAITING_REREVIEW` the wait covers only the reviewers re-triggered in this cycle, and
the INV-001 edge fires once when at least one of them reaches `clean` or `findings` on the pushed SHA
(an Augment `declined` routes to S5b instead, even when Codex is done).

## 5.2 The ordinal as a capability ceiling (transition table, NOT nested ifs)

The ordinal is compared at exactly **three gates** (expressed as one-line ordinal comparisons —
§5.4, never nested ifs):

| Gate | Predicate | L0 | L1 | L2 | L3 |
|------|-----------|----|----|----|----|
| **G-arm** | `ordinal >= 1` to leave `S0_IDLE` and enter polling (`S2_CLASSIFY`) | ✗ | ✓ | ✓ | ✓ |
| **G-edit** | `ordinal >= 2` to enter `S3_FIXING`; else route to `PROPOSED` (offer y/n, no edits) | — | ✗ → `PROPOSED` | ✓ | ✓ |
| **G-push** | `ordinal >= 3` **AND the §5.3 conjunction** to enter `S4_PUSHING`; else route to `S4'_HALT_BEFORE_PUSH` | — | — | ✗ → `S4'_HALT_BEFORE_PUSH` | conditional on §5.3 |

Plus **one override** that ignores the ordinal entirely and is evaluated **pre-gate**:

> `needs_human_decision ⇒ HALT_HUMAN` — even at L3 (FR-4.4). This is the ONLY predicate allowed
> to short-circuit the capability ceiling.

**G-verify is a CONTENT gate, not an ordinal gate.** The `S2b_VERIFY` filter (FR-3.5) runs at
*every* armed ordinal (L1–L3) on the `S2_CLASSIFY → S3_DIAGNOSE` edge. It guards entry to
`S3_DIAGNOSE` on `verification_status == "verified"` and routes `unverified` findings to
`REPORT_ONLY` **without consuming a round**. It is independent of the capability ceiling — even L1
(diagnose/propose-only) verifies before proposing — so it never appears in the ordinal gate table.
INV-001's increment edge is unchanged: the round counter ticks only at
`S5_AWAITING_REREVIEW → S2_CLASSIFY`, and the round-budget gate is still evaluated at
`S2_CLASSIFY`; verification merely filters which findings (if any) open the fix cycle.

**Frozen head (`--frozen-head`, issue 1276).** The flag adds no new state, gate or override and
leaves the gate table above unchanged. Before the three gates are compared, the requested ordinal
is capped at 1 (0 stays 0) and the conflict tier is forced to 0, so the table is read at L1: the run
arms, verifies and diagnoses, and makes no edit, commit, push, reply, resolve, re-trigger or draft
change. The plan gate is skipped. At the L1 ceiling the frozen report replaces the "fix these? y/n"
offer of `PROPOSED`: it says the head is frozen and that the fixes belong in a separate pull request.
The freeze adds no state or event type: it rides on the `run_started` field `frozen_head`, which
`rebuild_state` reads, so a resumed run stays frozen.

### 5.2a L2 ceiling behavior — `S3_FIXING → S7_VALIDATING → S4'_HALT_BEFORE_PUSH`

At **L2** (`G-edit` passes, `G-push` does not) the skill **applies the diagnosed edits ITSELF** in
the working tree at `S3_FIXING` — troubleshoot diagnoses, but it does NOT auto-apply, so
`sc:pr-submit` owns the edit application (FR-4.2). It then runs the §10 validation gates at
`S7_VALIDATING`, and — regardless of whether validation passes — **HALTs at**
`S4'_HALT_BEFORE_PUSH`, leaving the changes in the working tree with **NO commit, NO push, NO
reply** (T-410 files modified; T-411 push never; T-412 commit never; T-413 reply never). The L2
ceiling never reaches `S4_PUSHING`/`S6_REPLYING`/`RESOLVING`. The edge is:
`S3_DIAGNOSE → S3_FIXING → S7_VALIDATING → S4'_HALT_BEFORE_PUSH` (the `G-push` ordinal check
`ordinal >= 3` fails at L2, so the push branch is never taken). This edge is described abstractly
here (the actual edit/validation I/O is the SKILL's job; this ref stays core-pure).

### 5.2b V1.1 re-trigger + decline-fallback topology (S5a / S5b — FR-8/FR-9/FR-10)

V1.1 adds two non-terminal states and their edges. **INV-001's increment edge
`S5_AWAITING_REREVIEW → S2_CLASSIFY` (on `review_observed ∧ sha_attributed_to_our_push`) is
UNCHANGED** — the re-trigger does not move the increment; V1.1 only RELOCATES *when* the attributed
re-review is observed (after S5a posts the re-trigger), not the edge it ticks on.

New edges:

- **`RESOLVING → S5a_RETRIGGER_REVIEW`** (re-trigger emission, INV-R1): after reply+resolve, and only
  when `applied_edits > 0`, post one re-trigger comment per present reviewer. The re-trigger does NOT
  tick `round_counter`.
- **`S5a_RETRIGGER_REVIEW → S5_AWAITING_REREVIEW`**: the comments are posted; await the attributed
  re-review of the re-triggered reviewers.
- **`S5_AWAITING_REREVIEW → S5b_AUGGIE_FALLBACK`** and **`S2_CLASSIFY → S5b_AUGGIE_FALLBACK`** (decline):
  an Augment "abnormally large" decline observed at the S5 re-trigger poll OR the initial S2 poll routes
  to the fallback. The `needs_human_decision ⇒ HALT_HUMAN` pre-gate override still short-circuits ahead
  of this routing.
- **`S5b_AUGGIE_FALLBACK → S2_CLASSIFY`** (fallback re-enter under the clamp): the fallback
  `/sc:auggie-review` produced findings → re-enter classification ONCE under `effective_max_rounds=1`
  (INV-R3), invoking `/sc:auggie-review` at most once (INV-R2 strict-once) with NO loop-back.
- **`S5b_AUGGIE_FALLBACK → TERMINAL_CLEAN | HALT_MAX_ROUNDS`** (`fallback_skip` terminal selector): the
  single-shot fallback terminates — `TERMINAL_CLEAN` when the residual is clean, `HALT_MAX_ROUNDS` when
  residual findings remain (OQ-2 reuse of the existing terminals). The fallback advances only
  `fallback_round_counter` (cap 1); `round_counter` is FROZEN at fallback entry — the two counters are
  independent (INV-R3).

This FSM remains the COMPLETE single-source enumeration of reachable states (so the C6 row-by-row
assertions still hold over the expanded state set). NOTE: addendum §6.5 omits `state-machine.md` from
its build-target list, but the FSM single-source-of-truth invariant REQUIRES S5a/S5b be defined here —
this MOD is a deliberate, flagged addendum-coverage gap (recorded in the task's Phase 6 Findings).

### 5.2c CI phase — SKILL-owned `source`, no new FSM edges

After the (merged) review classify would be `clean`, reaches `REPORT_ONLY`, **exhausts**
`max_rounds` (`HALT_MAX_ROUNDS`), **or** ends in `TERMINAL_AUGMENT_NO_RESPONSE`,
the SKILL sets `source=ci`, resets the wait clock, and polls CI. A spent round
budget and a silence terminal permit **waiting only**: CI findings are
`REPORT_ONLY`, never an additional fix or fix push. The single exception is the
one Tier 1 sync push (5.2d), which is not a fix. (The final Medium fix of review findings
happens before this phase.) `TERMINAL_TIMEOUT` and other
halt states do not arm CI. Never send `transition(clean)` after silence. On Augment `clean` / `REPORT_ONLY`, the SKILL continues at `S2_CLASSIFY`
**without** sending Augment `clean` to `transition()`. Once the FSM reaches
`HALT_MAX_ROUNDS`, it stays terminal: the SKILL polls CI separately and reports
its outcome alongside the preserved Augment halt; it never transitions out
of the terminal state. Human-gate checks after Augment's round-cap halt are
reported alongside that preserved terminal status; on non-halted paths they
route to `HALT_HUMAN`. No Finding.
Unparseable logs are `REPORT_ONLY` with no Finding. A CI-phase push skips S5a /
S6 / RESOLVING (the push itself re-runs checks). `transition()` is unchanged:
`clean` still means `TERMINAL_CLEAN`, `pushed` still means `S6_REPLYING`. Only
a non-halted CI-clean path sends `clean` to `transition()`. L0 never enters this phase.

### 5.2d Conflict cycles (issue #305): Tier 1 is SKILL-owned, Tier 2 adds one edge

- **Tier 1 (push kind `sync`)** runs at Wave 8 entry, before the CI wait, with no FSM edge,
  exactly like the CI phase (5.2c): no round, no re-trigger, no reply, no resolve. It counts in
  `sync_push_count`, never in `push_count`, and a run has at most `SYNC_CAP = 1` conflict cycle
  (both tiers together). After `HALT_MAX_ROUNDS` or `TERMINAL_AUGMENT_NO_RESPONSE` that terminal
  stays and the sync outcome is reported alongside it. At L2 the resolution is left validated and
  uncommitted; the caller sets `S4'_HALT_BEFORE_PUSH` only when Wave 8 was entered from `clean` or
  `REPORT_ONLY`. The same sync can also run once from the Wave 8 late trigger (`SKILL.md`), still
  with no FSM edge, no round and no re-trigger: the cap counts a conflict cycle whether or not it
  landed, so the late sync runs only when no conflict cycle started earlier and the run has
  `--conflict-max-tier` of at least 1, at every monitor level; only monitor 3 pushes, and monitors
  1 and 2 act only after `clean` or `report_only`.
- **Tier 2 (push kind `merge`)** adds exactly one edge: `(S2_CLASSIFY, conflicting)` goes to
  `HALT_MAX_ROUNDS` when the round gate fires (the same gate as `findings`), else to `S3_FIXING`
  (L2+) or `PROPOSED` (L1) by G-edit. The cycle then follows the existing edges
  `S3_FIXING → S7_VALIDATING → S4_PUSHING → S6_REPLYING → RESOLVING` (zero threads)
  `→ S5a_RETRIGGER_REVIEW → S5_AWAITING_REREVIEW → S2_CLASSIFY`, and ticks `round_counter` once
  on the INV-001 edge. The S5a re-trigger fires when `applied_edits > 0` or the push kind is `merge`.
- A conflict push is authorized by the sibling conjunction `evaluate_sync_decision` (ordinal,
  validated, tier allowed, under cap), never by the 5.3 conjunction, whose predicate (5) means
  grounded finding edits. Its parent check is `merge_parent_ok`: exactly two parents, the stored
  pre-push SHA first and the recorded base tip second.
- **Tier 3 never enters the FSM.** At L3 it halts before arming (`terminal_halted`, reason
  `conflict_tier3`); a Tier 3 found by a later hook takes the human-gate route to `HALT_HUMAN`, or is
  reported alongside a preserved terminal.

### 5.2e Merge guard overlay (issue #375)

The merge guard's phases (`ENGAGE_PENDING`, `HELD`, `RELEASE_PENDING`, `RELEASED` and `DISABLED`) are folded values of the run log's `draft_guard` state, read by `fold_draft_guard`. They are not `MonitorState` members: the guard adds no state and no transition, and a guard decision never changes the FSM state. The post-ready window after the final ready call is SKILL-owned like the CI phase and adds no state or transition. The procedure is `refs/merge-guard.md`.

## 5.3 G-push — the 5-predicate runtime conjunction (INV-016, verbatim)

> **INV-016.** A push is authorized at the `S4_PUSHING` transition if and only if ALL of the
> following runtime predicates hold, evaluated as a conjunction immediately before the push:
> (1) `monitor_ordinal >= 3`; (2) `validation_status == "validated"` (targeted tests + lint +
> format all green this cycle); (3) `needs_human_decision == false` for every finding in the cycle;
> (4) `round_counter < max_rounds`, or the push is the one final Medium fix; (5) the cycle produced at least one grounded, applied edit
> (`applied_edits > 0` — never push an empty or ungroundable-only cycle). If any predicate is false
> the FSM routes to `HALT_*` (HALT_HUMAN for (3), HALT_MAX_ROUNDS for (4), TERMINAL_CLEAN/report for
> (5), report-only for (1)–(2)) and NO push occurs. Every push, authorized or blocked, writes a
> **write-ahead `push_decision` audit record** to the run-log naming which predicates held; this
> record is mandatory at L3 and is the audit primitive (not a per-push interactive prompt). There is
> no interactive confirmation before a push (Wave 6 has no confirm step): the `push_decision`
> record + the `--monitor 3` arming (typed or the default) is the recorded authorization. Use `--monitor 2` to stop before any push.
> One exception: the SKILL's pre-push head guard (the PR head must still equal the stored pre-push
> SHA on the bound branch, and the commit to push must have exactly one parent, that same SHA, so a
> fast-forward carries only the cycle's fix commit) runs BEFORE this conjunction. A guard failure is
> not a push decision: it appends `terminal_halted` with reason `pr_head_mismatch` or
> `push_range_mismatch` and HALTs, and no `push_decision` record is written. The parent check applies
> only when the cycle applied edits: a zero-edit cycle has no fix commit, so predicate (5) blocks its
> push and the `push_decision` record is still written. The open check that follows the head guard
> (the Wave 6 open check of the SKILL, and step 10(d) of the conflict publication reference before a
> sync push) is not a push decision either: a failure appends `terminal_halted` with reason
> `pr_not_open` and writes no `push_decision` record.

Reading predicate (2): "targeted tests + lint + format all green" describes the Python default.
Otherwise `validated` means that no selected command failed or lacks a result, and it can mean that
no command ran (the VAL section of the SKILL records that case as `no_applicable_command: true`).
On its own, `validated` never means tests passed.

Predicate (5) closes the "announce-resolved with nothing actually changed" hole. The
`push_decision` write-ahead record is the real safety layer (verified by **T-ZERO-EDIT-NO-PUSH**:
`applied_edits == 0` ⇒ `push_count == 0`, `push_decision.authorized == False`,
`push_decision.predicate_5_applied_edits == 0`).

## 5.4 Why a machine and not nested ifs

A nested-if implementation of four levels has 2³ = 8 reachable gate combinations; the bug surface
is every forgotten combination. The FSM has finite states × **3 one-line gate checks**, expressible
as a transition table that the C6 tests assert row-by-row (AC-2..AC-6 become table-row assertions).
The increment edge (INV-001), the push conjunction (INV-016), and the override are each a single
named predicate — not a branch nested inside another branch.

<!--mc:threads:begin-->
<!--mc:rev {"ts":"2026-09-25T00:04:48.921Z","contentHash":"15e56b08","sections":[{"heading":"State Machine (FSM) — the single source for all `--monitor` ordinals","hash":"4d05d91b"},{"heading":"5.1 States and terminals","hash":"cd659ee9"},{"heading":"5.2 The ordinal as a capability ceiling (transition table, NOT nested ifs)","hash":"07413d32"},{"heading":"5.2a L2 ceiling behavior — `S3_FIXING → S7_VALIDATING → S4'_HALT_BEFORE_PUSH`","hash":"6542493f"},{"heading":"5.2b V1.1 re-trigger + decline-fallback topology (S5a / S5b — FR-8/FR-9/FR-10)","hash":"a5cd45c3"},{"heading":"5.2c CI phase — SKILL-owned `source`, no new FSM edges","hash":"fc93be4f"},{"heading":"5.3 G-push — the 5-predicate runtime conjunction (INV-016, verbatim)","hash":"92ba8752"},{"heading":"5.4 Why a machine and not nested ifs","hash":"002b81fc"}]}-->
<!--mc:threads:end-->
