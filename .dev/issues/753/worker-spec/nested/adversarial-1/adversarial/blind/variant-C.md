# Issue 753 Requirements Specification

Status: Requirements proposal. Three owner decisions remain open. Recommended defaults are not approvals to deploy.

Perspective: Backend contracts, data integrity, idempotency and operations.

Source citation convention: Code citations use the requested source directories' distinguishing suffixes, `issue_watch` and `issue_pipeline`, followed by file and line. They describe the inspected checkout, not a proposed implementation. Statements introduced by MUST are proposed requirements. GitHub behavior not confirmed by the documentation reviewed below is marked UNVERIFIED.

## 1 Problem

Repository maintainers and administrators must be able to approve eligible work without an operator editing a local list. Removing that role must remove that authority by the next watcher evaluation cycle. Explicitly excluded accounts must never gain authority from their role.

The current generator requests a single collaborators page with `permission=maintain&per_page=100`, projects the response to IDs and does not request subsequent pages (`issue_watch/generate.py:117-126`). It combines those IDs with fixed-login IDs, removes the launch account, and refuses an empty result (`issue_watch/generate.py:233-247`). Creation is exclusive and refuses replacement; existing configuration returns without regeneration (`issue_watch/generate.py:185-189`, `issue_watch/generate.py:211-214`). Consequently, this generated file is not live role evidence.

Correction to the seed brief: the inspected object is explicitly scoped to one `run_cycle` call, and its `run` method loads the local approver set. The verified defect is not proof of a process-lifetime file cache. It is absence of current permission evidence in that membership set (`issue_watch/cycle.py:596-609`, `issue_watch/cycle.py:740-748`).

There are three membership consumers to align:

- Issue approval checks numeric set membership and explicit exclusions, alongside human identity and event ordering (`issue_watch/predicates.py:241-292`).
- Implement re-arm checks membership for the latest relevant human, nonautomated Status mover (`issue_watch/predicates.py:382-405`). That predicate has no separate exclusions parameter.
- Plan label and comment channels use the same local numeric-membership helper (`issue_pipeline/stage_predicates.py:131-139`, `issue_pipeline/stage_predicates.py:178-182`, `issue_pipeline/stage_predicates.py:203-210`). The stage input loader subtracts excluded IDs; the claim input loader passes them separately (`issue_pipeline/cli.py:520-525`, `issue_pipeline/cli.py:749-764`).

The change must replace independent authority assumptions without relaxing event validity, plan binding, revocation or existing launch safeguards.

## 2 Functional requirements

### FR-001: One authority rule

MUST expose one shared, pure membership decision consumed by issue approval, Implement re-arm, and both plan approval channels. The claim-status reader MUST use the same authority provider, not remain an indirect static-list bypass.

Recommended target rule: a valid human account is eligible only if its numeric ID is not excluded and a complete, current permission read establishes the exact built-in role `maintain` or `admin`. Assignment, login matching, global site-administrator status, label-writing ability and local file membership do not grant authority.

Acceptance criteria:

- A parameterized matrix gives the same membership result across every consumer for each actor and evidence outcome.
- Changing shared policy changes all consumers without editing private membership tests in each consumer.
- A writer, reader, triager, unknown role, missing ID, Boolean ID, deleted actor, bot or automated Status move cannot gain approval through this change.
- Nonmembership and unreadable evidence remain distinguishable in diagnostics, even when both deny approval.

### FR-002: Current role and cycle boundary

MUST resolve a candidate actor's repository permission on demand, at most once per actor per repository within an evaluation cycle. A cycle-local result MUST expire before the next cycle. A standalone pipeline command MUST start its own fresh evaluation context; it cannot reuse another command's positive result.

Acceptance criteria:

- An actor absent from the old file is accepted after promotion at the first subsequent eligible evaluation with successful reads, without regeneration or restart.
- A previously accepted actor is denied in the first evaluation cycle beginning after demotion, even if the old file still contains its ID.
- Multiple consumers in one cycle use the same evidence result for that actor.
- A promotion or demotion after an actor was checked may take effect in the next cycle. There is no promise of an atomic GitHub-wide snapshot.
- During a GitHub outage the actor is denied, not accepted using an earlier cycle's result.

### FR-003: Exclusions override every grant

MUST check `approval_excluded_ids` before any positive membership result, including the launch account. Read validated policy, including exclusions, anew at each cycle or standalone invocation boundary. Do not reuse an older policy object across those boundaries.

Acceptance criteria:

- An excluded maintainer or administrator is denied by all channels, including Implement re-arm.
- Adding an exclusion becomes effective at the next boundary without editing the approver list.
- Malformed or unreadable policy prevents approval rather than dropping its exclusions.

### FR-004: Complete, identity-bound evidence

MUST bind a permission response to configured repository, API host and expected numeric actor ID. A login is a lookup key, never the authority key. Require a complete successful response with valid role and user identity.

Acceptance criteria:

- A response naming a different numeric ID is unusable, including a reused login.
- A missing or null user, truncated JSON, unexpected types, malformed role, timeout, failed subprocess or missing completion metadata yields no approval.
- A rename may be resolved by an existing trusted numeric-ID lookup if available. Otherwise deny and report unresolved identity, never guess a new login.
- Failed reads are not converted to an empty successful response.

### FR-005: Preserve approval semantics

MUST change membership, not what constitutes an approval action. Preserve issue trigger ordering and initialization time, latest applicable approval and removal rules, bot restrictions, plan reply identity, plan hash binding and comment edit checks. Current issue ordering checks are in `issue_watch/predicates.py:257-290`; plan channel ordering and edit checks are in `issue_pipeline/stage_predicates.py:153-183` and `issue_pipeline/stage_predicates.py:226-242`.

Acceptance criteria:

- Valid role evidence does not make an approval before the trigger or plan reply valid.
- Demotion invalidates an otherwise usable old approval when reevaluated.
- Promotion can make an existing, otherwise valid approval eligible at reevaluation. Role-at-event-time reconstruction is not required.
- Missing event pages or edit evidence cannot be rescued by a successful permission read.
- Failed actor evidence must not cause the issue-label channel to fall back to an older approval event. Independently valid plan channels retain their existing selection rules, but unreadable required history denies the whole evaluation.

### FR-006: Generator and migration consistency

MUST stop treating generated maintainer IDs as durable role grants. Existing local files may remain for migration and diagnosis, but MUST NOT override role denial or role-read failure. Fixed-login configuration MUST NOT remain a hidden exception to the target rule. An empty legacy list MUST NOT prevent role-based operation after migration.

Acceptance criteria:

- A fresh role-based setup works without a prepopulated maintainer list and stays disabled until the normal enablement procedure.
- Existing hand-maintained files are not overwritten or deleted by generation.
- Migration explicitly reports both newly eligible maintainers and administrators and legacy IDs that lose authority. If comparison reads fail, report the comparison as incomplete and do not activate migration on that basis.
- Plan-approval scope changes are documented and acknowledged during rollout; installing code must not silently activate broader plan authority. Until that activation, keep the existing deployment policy, not a mixed per-channel policy.

### FR-007: Bounded reads and safe failure

MUST bound permission work by request count and the existing evaluation deadline. Proposed default: at most 20 permission requests per repository cycle or standalone invocation, one per distinct candidate actor, with each attempt capped at 20 seconds and remaining shared deadline. These are proposed limits, not verified capacity measurements. All new reads count toward total API accounting.

Acceptance criteria:

- The twenty-first uncached actor receives an unavailable-evidence denial, not a guessed grant. Actors with complete independent results need not be invalidated by this local cap.
- Repeated references to an actor do not trigger repeated requests, including after its first request fails.
- A rate limit stops further permission requests for the affected credential until the permitted retry time. Unchecked actors remain denied.
- A short deadline does not begin an over-budget request; no busy retry loop or unlimited comment-author scanning occurs.

## 3 Non-functional requirements

- Security: deny when evidence is missing or contradictory. Only read requests are added. Never infer repository authority from organization membership alone or request broader credentials automatically.
- Separation: network reads belong in a shared evidence provider. Predicates remain deterministic functions over supplied evidence, without network access or hidden clocks.
- Consistency: snapshot validated local policy once per evaluation context. Results cannot leak between repositories, hosts, credentials or cycles.
- Availability: fail-closed means temporary refusal during outages. Do not claim uninterrupted approval availability. Healthy behavior resumes on the next successful evaluation after backoff.
- Resource use: enforce FR-007 with an injected clock and request budget. Permission work must not extend the existing overall cycle deadline.
- Compatibility: preserve current machine-readable fields and established coarse refusal reasons where possible. New detailed reasons must be closed, documented values, not arbitrary API text. Migration cannot silently reinterpret persisted authority.
- Privacy: do not store access tokens, raw API bodies, full collaborator rosters or comment text in audit output. Numeric actor IDs, request identifiers and selected role evidence are sufficient.
- Testability: fake network responses and clocks must exercise all behavior without a real repository or paid external execution.

## 4 GitHub API contract

### 4.1 Authoritative read

Recommended read: `GET /repos/{owner}/{repo}/collaborators/{username}/permission` against the configured host and repository. Use an explicit GET through the existing injected command runner, validated path components, a structured response parser and captured HTTP metadata. Do not shell-interpolate actor input.

Verified documentation says this read reports the highest role across repository, team, organization and enterprise grants. Its legacy `permission` field maps `maintain` to `write`; therefore `permission == write` cannot establish maintainer authority. Use `role_name` to distinguish the exact built-in roles. Unknown or custom role names are denied, including apparently descriptive names. Custom-role equivalence is outside this change.

The response includes `permission`, `role_name` and `user`; `user` can be null in the documented schema. Null is not affirmative identity evidence. For the proposed contract, `maintain` must have the documented legacy mapping `write`, and `admin` must map to `admin`; incompatible combinations are malformed evidence. Require a positive non-Boolean numeric user ID equal to the expected actor ID and user type `User`.

Documentation source: https://docs.github.com/en/rest/collaborators/collaborators#get-repository-permissions-for-a-user

Actual response shapes for this deployment's credential, organization owners and team-inherited roles: UNVERIFIED by live execution. Documentation supports inherited grants; rollout still requires representative fixtures or a separately authorized read-only smoke test. Exact minimum token permission for the chosen endpoint and deployment token type: UNVERIFIED here and a rollout verification gate. A permission error must never trigger an automatic credential change.

### 4.2 Pagination and bounded completeness

The selected single-user permission read returns one object, so it needs no collaborator-roster pagination. Do not retain the generator's first-page list as an alternative authority source.

The collaborators-list endpoint supports page numbers, `per_page` up to 100 and permission filters. Its documented organization-repository population includes direct collaborators, team members, default-permission members and organization owners. It does not justify treating the existing `permission=maintain` request as a complete list of maintainers plus administrators. Whether that filter includes higher roles: UNVERIFIED. The proposed design does not depend on it.

For any paginated supporting evidence, including approval history, MUST follow validated same-host, same-resource next links or the API's cursor continuation until terminal completion. A page length of 100 is not proof of truncation or completeness; terminal metadata decides. Reject malformed or looping continuation links, wrong repositories, missing required pagination metadata and page-cap exhaustion. No partial page collection can count as a complete history. Existing history caps remain bounds, not permission to accept a prefix.

Documentation sources:

- https://docs.github.com/en/rest/collaborators/collaborators#list-repository-collaborators
- https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api

Consistency of a multipage listing under concurrent membership changes is UNVERIFIED. No atomic snapshot claim is permitted.

### 4.3 Errors, rate limits and complete evidence

| Outcome | Required interpretation |
|---|---|
| Complete 200, matching ID, exact permitted role | Eligible membership evidence for this context only |
| Complete 200, recognized lower role | Verified denial, not an outage |
| Complete 200, unknown role or malformed shape | Denial with unsupported-role or malformed-evidence diagnostic |
| 401 or ordinary 403 | No approval; authentication or authorization warning, no automatic scope escalation |
| 404 | No approval; do not assert demotion because absence and inaccessible resources cannot be safely distinguished here |
| Rate-limited 403 or 429 | No new authority from the failed read; stop affected requests and respect retry scheduling |
| Timeout, transport error, 5xx, truncated body or parse error | Unavailable evidence, no stale fallback |
| Unexpected redirect or 304 without a validated current representation | No approval; do not treat as an affirmative read |

Verified rate-limit guidance: honor `Retry-After`; when `X-RateLimit-Remaining` is zero, wait until `X-RateLimit-Reset`; otherwise secondary-limit guidance is to wait at least one minute and increase the delay after repeated failures. If both headers constrain retry, choose no earlier than either. A plain 403 is not automatically a rate limit.

Implementation MUST schedule retries between evaluation contexts, not sleep past the cycle deadline. Use bounded backoff for repeated transient failures, and do not retry within the same actor evaluation. Missing or malformed headers require a conservative documented fallback. If an existing wait clamp would retry before a valid server-provided lower bound, do not shorten that bound for these reads.

Complete evidence means all of: successful transport and HTTP status; full parsed payload; expected repository request identity; matching actor identity; validated role; explicit evaluation context and check time; validated exclusion policy; and complete event, edit and plan evidence required by the selected channel. A valid membership result alone is never a complete approval.

Documentation sources:

- https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api
- https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api

## 5 Data integrity and idempotency

### Stored data

Persist only existing operational records plus any minimal additions required for audit: repository identity, actor ID, source event ID or plan key, membership outcome and reason, permission check time, evaluation ID and policy revision. Keep role snapshots in memory, not in an authoritative on-disk allow-list. A historical accepted decision is audit evidence, not a perpetual grant.

Local policy stores explicit denials and migration/activation state. Use the established trusted store rather than introducing a second editable authority file. When issue 900 changes that store, both the policy provider and migration must follow it. Runtime cannot merge conflicting old and new policy files permissively.

The generator currently protects creation with exclusive open and validates generated configuration before linking it into place (`issue_watch/generate.py:185-189`, `issue_watch/generate.py:267-276`). Migration MUST retain no-overwrite behavior. Existing trusted-file validation must not be weakened to accommodate dynamic roles.

### Refreshed data

At every context boundary, refresh validated policy and discard all previous role outcomes. Resolve relevant actors on demand and memoize successes and failures only inside that context. A durable cooldown may survive a process restart; it can delay a read but cannot grant authority. Denials added after policy was snapshotted take effect at the next boundary, with that bound stated explicitly.

A cache entry MUST carry host, repository, actor ID, context ID, check time, normalized role or unavailable state, and a closed reason. Never store a pending read as accepted. Never clear a known exclusion because a remote response omits it.

### Partial failures and replay

- Publish an actor result only after full validation. A successful response prefix or first history page is not publishable authority.
- If one actor's permission read fails, no approval may depend on that actor. Another actor's independent complete evidence may remain usable; a shared incomplete history invalidates every decision depending on it.
- Failure before authorization must not mark the affected issue approved, consume its approval event, re-arm it or launch work. Other existing maintenance updates are not necessarily rolled back.
- Do not erase existing claimed/running state merely because the approver was demoted. Require current permission before the next approval-dependent transition; cancellation of existing work is separate policy.
- Retry uses the same existing event identity and plan approval key. Do not append duplicate evidence or launch again solely because a permission check was repeated. Preserve existing launch reconciliation and state locking.
- A crash between read and commit leaves no reusable positive authority for the next process. Reevaluate membership; reconcile already recorded actions instead of performing them twice.
- A failure to save required operational state or audit material must be reported through the established failure path, not represented as successful authorization.

## 6 Operations

### Audit and logging

Add structured membership diagnostics to the existing decision stream. Existing cycle decisions already carry cycle ID, approver ID, approval event ID and approval time (`issue_watch/cycle.py:678-700`). Add or link repository, role check time, policy revision, source and detailed reason without logging credentials or raw API errors.

Proposed closed membership reasons: `role_allowed`, `role_denied`, `actor_excluded`, `actor_identity_mismatch`, `role_unknown`, `role_read_failed`, `role_evidence_incomplete`, `role_rate_limited`, `role_budget_exhausted` and `role_evidence_expired`. These names are new contract proposals. Define their mapping to existing command refusal and exit behavior before implementation. A verified lower role is routine denial; unreadable evidence is an operational warning.

Summaries MUST report unique actors checked, cache hits, unavailable results, requests spent, budget exhaustion and earliest next permitted read. Distinguish successful checks with zero eligible actors from failed checks. Operators must not need to inspect raw JSON to tell these apart.

### Warnings that change meaning

`approver_is_launch_account` must describe effective authority, not just appearance in a file. A launch account can become role-eligible while absent from the legacy list. Retain a clear warning whenever that account can approve under active policy, whether role-derived or migrated. An explicit exclusion suppresses eligibility, not the integrity checks. When a local-only check has not queried GitHub, report role eligibility as unknown rather than issuing an all-clear.

The warning must explain that a shared login cannot distinguish a person from an automated process using that login. Repository role evidence authenticates an account's permission, not who operated it. Preserve existing coordinator-move safeguards.

Migration warnings must identify the policy version and state whether plan approval now includes all maintainers and administrators. A renamed reason or changed warning trigger needs operator documentation and tests, not just a wording edit.

### Rollout and recovery

Resolve the three owner decisions before activation. Deploy shared policy wiring together across all consumers. Verify token access and inherited-role behavior before enabling. Compare old and proposed authority without GitHub writes. On failure, retain the disabled or prior explicitly selected deployment policy and show the reason. Do not make automatic rollback restore stale local role grants after activation; emergency response is to disable approval-dependent actions until repaired.

## 7 Resolution of the six open questions

| Question | Recommendation | Status and consequence |
|---|---|---|
| 1. Launch account | Accept it when it is a current maintainer or administrator, unless explicitly excluded. Keep the effective-authority warning and coordinator-move safeguards. | **DECISION-NEEDED**. Recommended default follows the always-accept rule. Shared-login self-approval remains a disclosed risk; the owner can set an overriding denial. |
| 2. Ordering against issue 900 | Land this policy/provider change first if the protected-store work is not already merged. Keep the existing store boundary and make the later protected-store change adapt that boundary. If the store change lands first, use its store rather than resurrecting the old one. | **DECISION-NEEDED**. Recommended default is not to block live-role correctness on a storage relocation. Choose the actual order at implementation start; no new parallel store. |
| 3. Per-approval read versus cycle refresh | Refresh the evaluation context every cycle; resolve only relevant actors on demand and memoize each actor once for that cycle. Standalone commands start fresh contexts. | **DECISION-NEEDED**. Recommended default balances one-cycle freshness and bounded calls. A role change after a read may take effect next cycle. Outages deny new approvals. |
| 4. Permission evidence and inherited access | Use the single-user repository-permission endpoint, compare returned numeric ID, and accept exact built-in `role_name` values. Do not use a filtered first-page roster as proof. | Technical recommendation. Documentation confirms highest-role aggregation across grants. Deployment-specific owner/team responses and token requirements remain UNVERIFIED until rollout checks. |
| 5. Fixed logins and local file | Replace their authority with the current-role rule. Keep old material only for explicit migration and audit; do not union legacy grants into live results. | Technical recommendation. A demoted former maintainer must not survive through a fixed-login or file exception. Explain legacy non-role grants losing access before activation. |
| 6. Plan-approval scope | Use the same eligible set for plan approval, issue approval and Implement re-arm, including exclusions. Make that scope change explicit in migration and require acknowledged activation. | Technical recommendation, not silent widening. If narrower plan authority is required instead, revise this specification before activation rather than inventing a hidden second membership rule. |

## 8 Test plan

| Test group | Required cases and expected evidence |
|---|---|
| Membership matrix | Maintain/admin accepted; read/write/triage/none and custom/unknown roles denied; explicit exclusion overrides all. Run identical cases through all consumers, including both plan channels and claim-status. |
| Cycle freshness | Promote and demote between two cycles of the same long-running runner. No file edit or restart. Second cycle rereads actor roles and policy. Change after a check is bounded to next cycle. |
| No bypass | Demoted actor remains in generated file and fixed-login settings but cannot approve. Newly promoted actor absent from both can approve. Excluded Implement mover cannot re-arm. |
| API schema and identity | Null user; missing role; Boolean or zero ID; mismatched ID; renamed/reused login; bot; contradictory legacy permission and role; complete valid response. Assert no permissive fallback. |
| Incomplete evidence | Truncated response, malformed JSON, failed final page, malformed next link, pagination loop, page-cap exhaustion, exactly 100 records with and without next link, missing required continuation metadata. Assert no approval from incomplete histories. |
| Failure behavior | Timeout, spawn error, nonzero process exit, 401, plain 403, 404, 5xx, rate-limited 403/429 and unexpected 304. Old accepted state is not reused as current authority. |
| Rate handling | Valid and malformed retry/reset headers, both headers present, server wait beyond local clamp, missing headers, repeated failure, restart during cooldown. Assert no request before permitted time. |
| Budgets | One actor across multiple consumers produces one permission request. Twenty distinct actors exhaust the proposed allowance; the next is denied with an operational reason. Deadline floor prevents another request. Failed actor reads are memoized within the context. |
| Existing semantics | Trigger ordering, approval removal, same-second ambiguity, plan reply edits, plan hash mismatch, approving-comment edits, automated Status changes and coordinator markers keep their current outcomes. |
| Integrity and replay | Permission success then commit failure; process restart after authorization; duplicate event replay; already claimed action; partial unrelated actor failure. No duplicate launch or evidence row and no destructive state reset. |
| Migration and operations | Existing files untouched; empty legacy list supported after migration; no mixed channel policy; unacknowledged activation refused; effective launch-account warning appears even when absent from file; unknown role state is not an all-clear. |
| Isolation | Same actor ID in two repositories with different roles; two API hosts; credential change; two concurrent contexts. No authority crosses context keys. |

Use deterministic fixtures and an injected clock. Unit tests cover the pure decision and API parser; integration tests cover provider wiring, budgets, policy refresh, migration and replay. Any live smoke test is read-only and separately authorized. This specification task does not run implementation tests or live permission checks.

Release acceptance requires FR-001 through FR-007 passing, all three owner decisions recorded, plan-scope activation acknowledged, and the deployment-specific UNVERIFIED contract items either verified or explicitly left disabled.

## 9 Risks

- Shared launch login: accepting its role does not establish a human operator. Warning and explicit exclusion are the available controls in this scope.
- Availability loss: GitHub outage, missing token access or rate limiting pauses approval-dependent actions. This is required fail-closed behavior, not a reason to trust yesterday's grant.
- Permission race: demotion after a successful cycle-local read can remain visible until the next cycle. Eliminating this interval would require a different approved freshness model.
- Legacy migration: replacing static grants can remove intentional non-role approvers, while unifying plan authority can add maintainers who previously lacked it. Both changes must be explicit, not hidden compatibility assumptions.
- Custom repository roles: denying unknown role names may exclude a person with equivalent privileges. Automatic equivalence would widen this specification and requires separate policy.
- API cost: a large number of candidate authors can exhaust the budget and defer eligible work. Observe real denied-by-budget counts before changing the proposed bound.
- Storage overlap: issue 900 can move the policy boundary. Two permissively merged stores would defeat exclusions; there must be one active source.
- Inherited access and deployment credentials: documentation does not prove this installation's visibility. An unverified credential or fixture is a rollout blocker, not positive evidence.
- Historical approvals: current permission, not permission at event time, is the chosen rule. Promotion may activate an older otherwise valid approval; demotion does not undo work already launched.

## 10 Out of scope

- Code implementation, production enablement, GitHub writes, permission changes or credential provisioning during this specification task.
- A second allow-list, arbitrary custom-role mappings, per-channel authority exceptions or automatic role escalation.
- Rebuilding the protected store for issue 900, except following whichever active store boundary is present.
- Reconstructing historical roles, cancelling already running work on demotion, or changing approval event and plan-hash semantics.
- Webhooks, background roster synchronization, a persistent positive-role cache, new dashboards or a general permissions service.
- Removing existing file security, state locking, launch reconciliation, origin checks or coordinator-move protections.
