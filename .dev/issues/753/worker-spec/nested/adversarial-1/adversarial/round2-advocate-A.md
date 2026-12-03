# Round 2 rebuttal, advocate A (architect)

## Responses to criticisms
1. Union keeps a demotion hole (B weakness 1, C weakness 1). Partial concession. The rule allows a person "hand-listed on purpose" to survive demotion, and that is what the union serves; but rows the generator copied before FR-014 are not on purpose, and A's FR-017 only reports them. Revised position: after upgrade, a static id that holds no current role grants nothing until the owner confirms it in B's `check-config` transition report; confirmed ids stay as deliberate exceptions. This closes the legacy hole (B, C) and keeps a second approver on a user-owned repository (A Q5).
2. The list filter is unverified (B weakness 2, C weakness 2). Partly settled now, see X-003. The docs give no meaning for `permission=maintain` beyond "Filter collaborators by the permissions they have on the repository", so exact versus at-least stays UNVERIFIED. A never trusted the filter: AC-001.2 re-checks every row, so either meaning gives the same set.
3. Five-page cap denies everyone on a big repository (B weakness 2). Concede the larger blast radius: one failed roster read denies every role approver, where a per-actor read fails one actor. Counter: the filtered reads return only maintain and admin holders, so 500 such holders is far past any repository this watcher serves, and the static path keeps working during the failure (A NFR-004). The cap is fail-closed, not fail-open.
4. One malformed row invalidates the snapshot (C weakness 3). Hold. A roster with a row we cannot parse is not proof that an actor is absent from it, and accepting the rest is exactly partial evidence, which C itself forbids elsewhere (C section 5). Narrowing to "deny only the malformed row" is wrong because the bad row may be the actor.
5. Launch account still approves through the static file (B weakness 3). Hold on substance, concede on form. All three advocates now agree the role path denies the launch account by default. A keeps today's hand-written opt-in and its `approver_is_launch_account` warning (A FR-005, AC-005.2); B adds a key with the same effect. Either is one row of FR-003; the owner picks.
6. New closed reason words widen the interface (B strength 5, C weakness 5). Concede. Read failures reuse B's NFR-007 vocabulary (`rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`); A's verdict words survive only as detail in the audit line and `approver_source`, not as new coarse refusal reasons.
7. Cost claim is conditional, 2 normal, 10 worst (C weakness 2). True and stated in A NFR-001. It is still independent of actor count, which B (K = 8) and C (20) are not, and both of those deny real approvers past an unmeasured cap.

## Updated assessment of B and C
- B: with its concession to read `role_name`, B's per-actor rule is correct. Its remaining defects are budget-driven denial past K = 8 and a lockout on a user-owned repository until the owner sets the opt-in key (B advocate's own answer to A-002 says the rule "reduces to admin there", and that admin is usually the excluded launch account). B's transition report is the best widening control and I adopt it (point 1 above).
- C: C withdrew its two weakest points, the launch-account default and the history-pagination reach, and conceded its activation gate must not add a second trust store. What remains is the strongest field contract (`role_name`, null user, id equality). Its host and repository binding costs nothing on A's shape: the list call already names the configured repo and returns numeric ids, so the snapshot key is repo plus host plus `read_at`.
- Convergence: the three positions now differ mainly on read shape (roster versus per actor) and cost model, not on policy.

## Evidence on X-003
Source: GitHub REST docs, "REST API endpoints for collaborators" (docs.github.com/en/rest/collaborators/collaborators), fetched 2026-12-03.
- Get repository permissions for a user: "The `permission` attribute provides the legacy base roles of `admin`, `write`, `read`, and `none`, where the `maintain` role is mapped to `write` and the `triage` role is mapped to `read`. The `role_name` attribute provides the name of the assigned role, including custom roles." Required response fields: `permission`, `role_name`, `user` (null or a collaborator object). CONFIRMED: B's rule cannot be decided from `permission`; C is right to use `role_name`.
- Same endpoint: "The calculated permissions are the highest role assigned to the collaborator after considering all sources of grants, including: repo, teams, organization, and enterprise."
- List repository collaborators: "The `permissions` hash returned in the response contains the base role permissions of the collaborator. The `role_name` is the highest role assigned to the collaborator after considering all sources of grants, including: repo, teams, organization, and enterprise." For organization repositories the list "includes outside collaborators, organization members that are direct collaborators, organization members with access through team memberships, ... and organization owners."
- List query parameters (fetched summary): `permission` accepts `pull`, `triage`, `moderate`, `push`, `maintain`, `admin`; `affiliation` accepts `outside`, `direct`, `all`, default `all`.
- List response schema (fetched summary): `permissions` keys `pull`, `triage`, `push`, `maintain`, `admin`; `maintain` and `triage` are OPTIONAL keys; `role_name` is REQUIRED.
- List caller access (fetched summary): write, maintain or admin on the repository, plus organization membership for organization repositories; classic and OAuth tokens need `read:org` and `repo`.
- UNVERIFIED: whether `permission=maintain` matches exactly or "maintain and above"; the caller access and fine-grained token permission for the per-user endpoint (the fetched text did not state it; the "200 if user has admin permissions" label describes the example only); whether the deployed token holds `read:org`.
- Settlement: both reads report the same effective role in `role_name`, so neither is more authoritative on content. A's booleans need a fix: `permissions.maintain` is optional, so A must decide on the list row's required `role_name` (exact `maintain` or `admin`, C's rule) and treat the booleans as a consistency check (disagreement makes the snapshot unreadable). The read shape is then chosen on cost and token access: the roster (A) where the token can list, the per-actor read (C fields) as the documented fallback if listing fails with `scope_missing`.

## Per-point winners with confidence
- S-001: A, with B's evidence table attached. 60
- S-002: A. 85
- S-003: A. 65
- C-001: A's roster shape, deciding on `role_name` per C, booleans as cross-check. 65
- C-002: A, one snapshot per cycle, fixed cost. 70
- C-003: B and C for legacy rows (no live union by default); A's confirmed deliberate exceptions through B's report. 60
- C-004: A or B (role path denies; opt-in mechanism is the owner's pick). 75
- C-005: B, transition report; C's acknowledgement only if it reuses an existing record. 65
- C-006: B, reuse failure vocabulary, keep C's nonmember versus unreadable split. 70
- C-007: C, never overwrite hand files, plus A's generator edits. 70
- C-008: none, all equivalent. 55
- X-001: A and B, deny by role by default. 85
- X-002: B and C by default, with confirmed exceptions (revised from A). 60
- X-003: A shape with C's `role_name` rule; C's per-actor read as fallback. 60
- X-004: A, fixed cost. 70

## New evidence
- The list response carries `role_name` as a required field, so C's exact-role rule fits A's roster read; no per-actor call is needed to get it.
- `permissions.maintain` is an optional key in the list schema, which A's FR-001 did not handle; this is a real defect in A, fixed above.
- The list filter has a `moderate` value not named by any variant; irrelevant to the rule but shows the filter vocabulary is wider than the base roles.
- Both endpoints fold in organization and enterprise grants, so an organization owner counts as admin under every variant (bears on A-002 for organization repositories only).
