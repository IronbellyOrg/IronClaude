# Round 2 rebuttal, advocate B (analyzer)

## Responses to criticisms
1. Role vocabulary (A, C, my own Round 1 concession). Concede in full. B OQ-4 and FR-002 must decide on `role_name` equal to `maintain` or `admin`, never on `permission`, and deny any other value (custom roles denied, as C accepts). B's per-actor `permission` field maps maintain to write, so the literal text is a defect. The fix is one clause, not a redesign.
2. Cost scales with actors, K = 8 is unmeasured (A, C). Concede. K = 8 is a guess; a real maintainer past the eighth distinct actor is denied for budget, not authority. Mitigation: the cap counts only distinct actors that reach an approval decision in one cycle, and a denial past K carries a named reason. That is weaker than A's fixed cost when listing works, so I concede C-002 and X-004 to A, conditional on a readable roster.
3. User-owned repository lockout (A). Partly hold. A personal repository has no maintain role, so the rule reduces to admin there. The owner is the launch account and is denied by default, so nobody approves until the owner sets `approval_launch_account_allowed`. That is a one-line documented opt-in, and A has the same lockout unless the owner hand-lists. I concede B needs a user-owned fixture and a runbook line.
4. B binds only the numeric id, not host and repository (C). Concede. Adopt C FR-004 (configured repo, host, numeric id equality, null `user` denied). It costs nothing in B's shape.
5. No numbered fixtures (A). Concede; adopt A's AC ids.
6. No source-scan parity test (A U-001, U-002). Concede; A's T-ONE and T-PAR beat anything in B. The Implement mover exclusion gap is real (re-verified in Round 1 at predicates.py:382-405).
7. A's compromise on X-002 (static ids survive only if confirmed in my transition report). Accept if the default is deny: a static id with no current role grants nothing until the owner confirms it, and a confirmed id stays in the existing approvers file, not new state. Without that, the union keeps the demotion hole.
8. Roster is all-or-nothing (my Round 1 point). Partly withdrawn: filtered reads return few rows and failure is fail-closed. I still hold that one malformed row voiding every actor has a larger blast radius than one failed per-actor read, but it is no longer decisive.

## Updated assessment of A and C
- A moved well: failure reasons now reuse the existing vocabulary, it adopts the transition report, and it concedes the boolean defect and the legacy-row hole. Remaining gap: confirmed hand-listed ids remain live authority, and the launch-account opt-in form is still open. The roster read is the better cost shape, and its fallback to the per-actor read on `scope_missing` is sound.
- C withdrew the launch-account default and the history-pagination reach. What stays is the best field contract and the cleanest legacy rule. C still lacks numbered fixtures, its activation gate must reuse an existing record, and its 20-request cap has the same evidence gap as my K = 8.
- Convergence: all three agree on deny-launch-account-by-role, `role_name` decision, id binding, reuse of failure vocabulary, and a transition report. Open: read shape, and whether confirmed static exceptions exist.

## Check of the X-003 evidence
Fetched https://docs.github.com/en/rest/collaborators/collaborators with WebFetch and Tavily extract on 2026-12-03.
- CONFIRMED (exact in Tavily text): "The `permission` attribute provides the legacy base roles of `admin`, `write`, `read`, and `none`, where the `maintain` role is mapped to `write` and the `triage` role is mapped to `read`. The `role_name` attribute provides the name of the assigned role, including custom roles."
- CONFIRMED: both endpoints describe the calculated role as "the highest role assigned ... after considering all sources of grants, including: repo, teams, organization, and enterprise". Both add "There is presently not a way to differentiate between an organization level grant and a repository level grant". A did not quote that second sentence; it means an org-level maintain grant counts.
- CONFIRMED: the list caller needs write, maintain or admin on the repository, plus organization membership for organization repositories; classic and OAuth tokens need `read:org` and `repo`.
- PARTLY CONFIRMED: fine-grained tokens need "Metadata" repository permission (read) for the list endpoint. A "Fine-grained access tokens for Get repository permissions for a user" heading exists and a Metadata (read) block follows, but I could not tie the block to its heading with certainty. A said this was not stated; treat the per-user token requirement as UNVERIFIED in detail.
- CONTRADICTED or misattributed: in the Tavily text the value list `pull, triage, moderate, push, maintain, admin` sits under "Add a repository collaborator" as the permission to grant (organization repositories only). A attributes it to the list filter. The WebFetch summary also reported those values for the list filter, so I cannot confirm the list-filter values: UNVERIFIED.
- UNVERIFIED: whether `permission=maintain` filters exactly or "and above"; which `permissions` keys are optional and that `role_name` is required (WebFetch summary agreed on two optional flags and mandatory `role_name` but hid the key names); whether the deployed token holds `read:org`; whether the owner of a user-owned repository reports `role_name` `admin`.

## Per-point winners with confidence
- S-001: A, with B's evidence table attached. 60
- S-002: A. 85
- S-003: A slightly, for stated consequences. 55
- C-001: C on the field rule (`role_name`, id binding); A's list read for cost. 70
- C-002: A on cost if listing works. 65
- C-003: B and C by default; A's confirmed exceptions as the compromise. 60
- C-004: B or A (role path denies; opt-in form is the owner's). 80
- C-005: B, transition report. 65
- C-006: B, with C's nonmember versus unreadable split. 70
- C-007: C. 70
- C-008: none, equivalent. 55
- X-001: B and A. 85
- X-002: B and C by default, exceptions only after confirmation. 65
- X-003: C for the rule and binding; A's roster with the per-user read as fallback for the shape. 75
- X-004: A, fixed cost, conditional on a readable roster. 65

## Positions on Q1-Q3
- Q1 (launch account): deny by role by default; opt in by one hand-set config key with the existing warning. The owner and AI helpers share one login, so a role proves nothing about who acted. Confidence 85.
- Q2 (static file and fixed logins): the file stops granting authority by default. Ids already in it grant nothing until the owner confirms them in the transition report; confirmed ids stay. This serves user-owned repositories without keeping the demotion hole. Confidence 65. If the owner wants the simplest rule, replace outright.
- Q3 (freshness and cost): refresh once per cycle, deny on any read failure, state the bound as one cycle plus 240 s. Prefer A's roster read with C's `role_name` rule and id binding; use the per-actor read only as the documented fallback, with a cap set from measured workload, not 8 or 20. Confidence 65 until the list filter and token scope are verified on the deployed token.
