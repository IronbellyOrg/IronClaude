# Round 1 Advocate Statement: Variant A (architect persona)

## Position summary
A builds the rule around one seam: an immutable `ApproverSnapshot`, one builder, one pure `verdict` (A 4.1, 4.2), with a closed precedence table (FR-003) and parity tests that pin every consumer to it (T-PAR, T-ONE). It reads roles with a fixed cost of 2 list calls per cycle (NFR-001), keeps the static list as an explicit union so a user-owned repository still has a second approver (Q5), and keeps the shared launch login off the role path (FR-005). Every owner-facing choice is stated with the consequence of the other branch, and a flipped owner answer changes one table row (AC-005.3).

## Steelman of B
B is the leanest correct model: one pure `is_approver(actor, evidence, config)`, authority derived only from the current role (OQ-5), so FR-004 (demotion wins even over the file) holds with no exceptions. Its evidence table (E1 to E30) marks every claim verified or UNVERIFIED, which is the most auditable form in the set. The `check-config` transition report (OQ-6) is the most concrete way to make widening and narrowing visible before use. NFR-007 (reuse `Read.reason` and `kind`) avoids vocabulary sprawl. The launch account is denied by default with one opt-in key (OQ-1), which matches A's security stance.

## Steelman of C
C is the most rigorous on the API contract. It reads the per-actor permission endpoint, correctly notes that the legacy `permission` field maps maintain to `write`, and so decides only on `role_name` (C 4.1). It binds each response to host, repository and numeric actor id (FR-004), so a reused login cannot carry another person's role. Its error table (C 4.3) and data-integrity section (C 5: no reusable positive authority after a crash, no duplicate launch on retry) cover failure classes the others skip. Its isolation tests (same id in two repositories, two hosts) and its refusal to union legacy grants give the cleanest single source of truth.

## Strengths claimed
1. One home for the rule, enforced mechanically. FR-003 defines one function; AC-003.1 and T-ONE scan the source for stray `in approvers` or `- config.approval_excluded_ids`; T-PAR runs one actor table through `approval_of`, `implement_mover_check`, both plan channels and `claim_status`. B and C state parity as a goal; A also guards against the defect recurring with the next consumer (A 1.1 item 4).
2. Extension seam for issue 900 named and placed. `build_snapshot` is the only place that knows where ids come from (A 4.5); issue 900 swaps the `static_ids` loader, and R-6 confines the merge conflict to one function. B names the seam in a signature (OQ-2); C defers to "whichever store boundary is present".
3. Fixed, actor-independent cost. 2 calls per cycle, worst case 10, counted with `spend_shared` outside the per-issue `CALL_CAP` (NFR-001; github.py:51-55, 593-600). B (K = 8) and C (20 requests) scale with distinct actors and deny past the cap, so a busy cycle can deny a real maintainer for budget reasons.
4. Correct under either reading of the list filter. Two filtered reads plus per-row `permissions.admin` / `permissions.maintain` booleans (FR-001, AC-001.2, A 4.3) are right whether `permission=maintain` is exact or "and above". The list returns numeric ids directly, so no login-to-id binding step exists (A 6.5).
5. Finds a real gap the others only partly frame: the plan route flags the host login but never denies it. Verified: stage_predicates.py:29-31 ("the actor equals the host login ... carried as a flag"), and `_is_allowed_actor` is a bare set test (stage_predicates.py:131-139). A's Q1 consequence analysis shows why accepting the launch account by role (C) collapses plan approval to self-approval.
6. Mover-check exclusion gap fixed by construction and pinned by a regression test. Verified: `implement_mover_check` has no exclusion argument (predicates.py:382-405) and the cycle passes the raw set (cycle.py:1086-1090). A's FR-004 and T-EXCL-2 close it inside the shared function.
7. Availability without failing open. Static approvers do not depend on GitHub (NFR-004), so a role-read outage or a token lacking `read:org` (R-2) still lets the hand-listed owner approve; B and C stall all approvals during an outage.
8. Works on user-owned repositories. `approvers_file` is a required config key (cycle.py:65-67, 280-282); on a personal repository no maintain role exists and the owner is the excluded launch account, so the static list is the only way to name a second approver (Q5).
9. No new persisted trust state (NFR-006, FR-011 AC-011.2), keeping issue 900's protected surface from growing.

## Weaknesses identified in B and C
1. B's role test is not decidable as written. OQ-4 accepts "role is maintain or admin" from the per-actor endpoint without naming `role_name`; the `permission` field there maps maintain to `write` (C 4.1, diff X-003). A literal build either denies every maintainer or widens to every writer.
2. B plus a user-owned repository is a lockout. B removes static authority (OQ-5) and denies the launch account by default (OQ-1); on a personal repository the owner is the only admin, so nobody can approve until the owner sets the opt-in key.
3. B's K = 8 cap denies a qualifying actor past the eighth distinct actor with no fallback (OQ-3); cost, not authority, decides the outcome.
4. C's default accepts the launch account by role (C 7, Q1). Because the plan route only flags the host login (stage_predicates.py:29-31), an agent on the shared login can approve its own plan. C discloses this but makes it the default.
5. C adds new persisted machinery: "migration/activation state" and "policy revision" in local policy (C 5), an acknowledged-activation gate (FR-006), and durable cooldowns. That is new trust state beside the store issue 900 is protecting.
6. C widens scope beyond the issue: terminal-metadata pagination for approval history (C 4.2) changes existing history reads that this issue does not own.
7. C's budget can exceed the cycle: 20 requests at up to 20 s each is 400 s against a 240 s deadline (cycle.py:41); it relies on the deadline floor to stop, so late actors are denied by timing.
8. Both B and C need a login lookup per actor and an id comparison per response; a rename turns into a denial (C FR-004), whereas A's id-keyed list has no rename case.

## Concessions
1. Legacy files keep demoted maintainers. Files generated before FR-014 still hold copied maintainers who keep approving through the static path (A R-3); A only reports them (FR-017, a Should). B and C close this outright.
2. Custom roles built on maintain count through the booleans (A 4.3, R-8). C's exact `role_name` rule is stricter and arguably safer.
3. The list endpoint requires the caller to be an organization member and, for classic tokens, `read:org` (A 6.5); per-actor reads may have a narrower requirement. Unverified either way.
4. A rate-limited role read stops the whole cycle (FR-018), coupling role reads to unrelated work. A softer "unreadable, continue" path would be less disruptive.
5. AC-003.1 is a text scan, which is brittle against renames; it is a guard, not proof.
6. B's transition report is a better widening control than A's per-decision `approver_source`; A should adopt it.
7. C's identity binding to configured host and repository and its isolation tests should be folded into A's snapshot (`read_at` plus repository key).
8. At 418 lines A is the heaviest document.

## Shared-assumption responses
- A-001 (token can read roles): QUALIFY. Unverified for this deployment; must be a rollout gate. A fails closed on `scope_missing` and keeps the static list working with a per-cycle warning (FR-002, R-2), which limits the blast radius if it is false.
- A-002 (user-owned repository has a meaningful maintain or admin set): REJECT. A personal repository has no maintain role and its only admin is the owner, usually the excluded launch account; this is why a static list must remain (A Q5).
- A-003 (one cycle of staleness meets "within one watcher cycle"): QUALIFY. Acceptable if worded as "the first cycle that starts after GitHub reports the change", with the bound one cron period plus 240 s stated in the runbook (A NFR-003).
- A-004 (exclusion list trustworthy and read each cycle): QUALIFY. The config is reloaded per `_Cycle` (cycle.py:746, new object per `run_cycle`), so it is current per cycle; its trust depends on file validation and issue 900. Adopt C's explicit "re-read at each boundary" wording.

## Per-point winners
- S-001: A. Component table and per-FR AC ids make the build checkable, at the cost of length.
- S-002: A. Each AC is a concrete fixture that maps one-to-one to a test.
- S-003: A. Consequence of the other choice is what the owner needs to decide.
- C-001: A. Id-keyed list with boolean checks is correct under either filter meaning and needs no login binding; C's `role_name` is the fallback if the list proves unreadable for this token.
- C-002: A. Fixed 2 calls per cycle, independent of actor count, outside the per-issue budget.
- C-003: A. Union with exclusions winning matches "unless hand-listed on purpose" and keeps user-owned repositories working; add B's transition report for legacy rows.
- C-004: A. Static opt-in reuses today's mechanism and warning; B's key is equivalent but adds config surface; C's default is unsafe on a shared login.
- C-005: B. The `check-config` transition report shows gains and losses before use.
- C-006: A. Concrete reason names wired to the audit table and runbook, with C's split of nonmembership from unreadable already built in.
- C-007: A. Concrete generator and validator edits (empty list valid), plus C's explicit no-overwrite clause.
- C-008: none. All three give the same practical bound; C states it most candidly.
- X-001: A. Never by role; explicit static opt-in only.
- X-002: A. Hand-listed on purpose survives; everything else follows the role.
- X-003: A. B is undecidable as written; C is correct but costs per actor and needs login binding.
- X-004: A. Fixed cost beats actor-scaled caps that deny for budget reasons.
