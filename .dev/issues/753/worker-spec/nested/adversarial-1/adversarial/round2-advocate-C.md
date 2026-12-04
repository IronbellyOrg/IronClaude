# Responses to criticisms
1. Dense requirements and missing component table: concede. Seven headings hide independently testable duties. Adopt A's numbered acceptance fixtures and component/responsibility table, plus B's evidence-status table. C's separate API and integrity sections are useful, but do not replace traceable wiring.
2. X-001, shared-login self-approval: concede fully, as in Round 1. Withdraw C's accept-by-role default. A role proves account permission, not human intent; default denial must cover the runtime login as well as any configured launch identity. An explicit owner opt-in and effective-authority warning remain necessary.
3. New persisted machinery: partly concede. C section 5 already says use the established trusted store, not a second authority file, but policy revision and activation state still add work. Keep acknowledgment in the existing enablement procedure and authoritative record; reuse existing retry scheduling, not new durable cooldown machinery. Integrity and replay requirements preserve existing reconciliation, not a replacement engine.
4. History pagination scope: concede implementation overreach. Keep the requirement for complete supporting evidence; change history readers only if a separately evidenced defect requires it. The permission-object read itself is not paginated.
5. Twenty requests and deadline: concede the capacity guess. C already caps attempts by remaining shared deadline, so 400 seconds is not permitted, but late actors can still be denied. Neither 20 nor B's 8 is justified by workload evidence; protect reserved rereads and test deadline exhaustion.
6. B's claim that C necessarily spends 20 of 35 shared calls is inaccurate. Fresh inspection of CallBudget confirms shared calls are counted separately from the capped per-issue pool. C still failed to specify which accounting path applies; make that explicit, with a separate bounded permission allowance, never an unlimited shared-call loophole.
7. Rename and lookup cost: concede the availability disadvantage. Existing event logins avoid a separate lookup call, but a stale login can deny after a rename; numeric equality prevents accepting a reused login. A's numeric roster avoids this lookup failure, while C's repository/host/context binding fits either read shape.
8. File behavior after migration: C FR-006 explicitly says files cannot override role denial or failure, and question 5 says never union legacy grants into live results. Retain untouched legacy files for audit/validation only, with empty legacy material permitted. Clarify this directly in the final wiring contract.
9. Outage and personal-repository lockout: honest costs of role-only authority plus launch denial. Do not silently restore generated grants. Show the missing human approver before enablement; an owner-approved launch opt-in or deliberate static exception is a separate policy choice, not evidence the old rows were intentional.
10. Parity and extension seam: adopt A's consumer matrix and source-scan guard, with the scan treated as a heuristic. C's provider boundary already isolates authority sourcing, but A's explicit component wiring is clearer. Adopt B's established coarse failure vocabulary; keep C's nonmember versus unreadable distinction in structured detail.

# Updated assessment of A and B
- A materially improves by quarantining unconfirmed legacy grants, adopting the transition report and existing failure vocabulary, and replacing boolean-only authorization with exact role_name. Its roster is attractive for many actors, but two calls is the one-page case, not the worst case; pages and whole-roster failure remain costs. Its claim that 500 holders exceeds every deployment is UNVERIFIED.
- A's all-or-nothing roster failure is conservative and coherent, not uniquely required for affirmative membership. Independently complete per-actor evidence does not require proving roster absence. Both approaches must deny when their own required evidence is incomplete.
- B's role_name and identity-binding concessions repair its main contract gaps. It remains the leanest starting point and strongest on failure-vocabulary reuse and transition reporting; its actor cap remains unmeasured. Neither a report alone nor an unchanged file proves acknowledged activation.
- I accept confirmed static exceptions only as an explicit owner-selected policy, recorded through the existing trusted store. Confirmation must distinguish intentional exceptions from generated residue; a report alone cannot give indistinguishable old rows durable provenance. Role-only authority remains my simpler default.

# Check of the X-003 evidence
Source fetched directly on 2026-12-03: https://docs.github.com/en/rest/collaborators/collaborators
- CONFIRM A and B: the per-user permission field maps maintain to write and triage to read; role_name names the assigned role, including custom roles. Both endpoints describe highest-role aggregation across repository, team, organization and enterprise grants, without distinguishing grant origin.
- CONFIRM A and B: listing includes organization owners and inherited access; listing requires write/maintain/admin, organization membership for organization repositories, and read:org plus repo for classic/OAuth tokens.
- CONFIRM, resolving their uncertainty: Metadata repository permission (read) appears explicitly under each endpoint's own fine-grained-token heading. This documents the token permission, not actual deployment access or every caller restriction.
- CONFIRM A and CONTRADICT B's misattribution concern: under Parameters for List repository collaborators, permission explicitly accepts pull, triage, moderate, push, maintain, admin. The same values also appear under Add; they are not exclusive to that section.
- UNVERIFIED: exact versus at-least filtering; optional maintain/triage schema keys; required-schema status of role_name/user and nullable user. The fetched page shows examples, not those schema declarations. Rejecting missing/null identity remains a sound proposed parser contract, not a newly confirmed schema fact.
- UNVERIFIED: deployed-token access, personal-owner admin response, propagation timing and atomic multipage consistency. Both reads expose role_name; neither has uniquely authoritative role content. A's original booleans also admit custom-role equivalents, unlike C's exact-role policy.

# Per-point winners with confidence
- S-001: A, component wiring plus B's evidence table. 74
- S-002: A, numbered test fixtures. 91
- S-003: A, explicit consequences of alternative choices. 78
- C-001: C, exact-role and identity contract; usable with either read shape. 90
- C-002: A conditionally, actor-independent bounded roster work where listing is verified. 67
- C-003: B/C, no legacy authority by default; deliberate exceptions need owner selection. 84
- C-004: A/B, deny launch role by default; opt-in form remains open. 93
- C-005: C with B, acknowledgment through existing enablement plus gains/losses report. 82
- C-006: B, existing coarse reasons with C's diagnostic distinction. 89
- C-007: C, preserve hand files without preserving hidden authority. 88
- C-008: tie, C states the non-atomic residual most candidly. 86
- X-001: A/B, role permission cannot establish human intent on a shared login. 94
- X-002: B/C, default replacement closes generated-file demotion bypass. 86
- X-003: C for parser contract; tie on documented effective-role authority. 91
- X-004: A conditionally, two one-page reads and bounded pagination versus actor-scaled work. 68

# Positions on Q1-Q3
- Q1, launch account: deny by role by default across every consumer. Only explicit owner opt-in changes that, with exclusions still overriding and the shared-login warning retained. Confidence 94.
- Q2, ordering against issue 900: land 753 first if 900 has not landed; reuse whichever trusted store exists at implementation start and expose one provider boundary. Do not create a parallel store. Confidence 87. For the separate static-file question called Q2 by B's rebuttal, replace authority by default; accept deliberate exceptions only after an explicit owner policy choice.
- Q3, freshness and cost: one fresh context per cycle or standalone invocation, no cross-cycle positive cache, and disclose one cron period plus the running deadline as residual lag after the service reports a role change. Prefer A's bounded roster where access/completeness are verified, using C's role contract; otherwise select the per-actor provider with a measured allowance, not arbitrary 8/20 caps. Confidence 70; deployed access and capacity remain UNVERIFIED.
