# Round 1 advocate statement, variant B (analyzer)

## Position summary
B starts from a traced root cause (authority stored as a frozen id snapshot, checked by three code paths with different denial rules, B section 1) and derives each requirement from it. Every code claim sits in an evidence table (B section 4, E1 to E30) with file:line and a verified flag, and the unverified GitHub facts (E27 to E30) are named as such instead of assumed. B gives the one answer to the owner's rule that is simple to state and test: role is the only authority, excluded always wins, the launch account is denied unless opted in, a failed read denies. B has one real defect, the role vocabulary of its chosen endpoint, which I concede below.

## Steelman of A
A's strongest form is the most build-ready spec. Its 18 FRs each carry numbered fixtures (AC-001.1 to AC-013.2). Its FR-003 gives a seven-row precedence table that cannot be misread. It makes one snapshot per cycle through one builder (FR-010, FR-011), so cost is a fixed 2 calls whatever the actor count, which suits the shared call cap. It guards a filter of unknown meaning by checking per-row booleans (AC-001.2). Its source-scan test (AC-003.1) stops the three-spellings defect from coming back. It also finds that the plan route flags but never denies the host login. A gets right the respect for today's hand-written launch-account opt-in, and the stated staleness bound.

## Steelman of C
C's strongest form is the most careful about the GitHub contract. It states that the per-actor endpoint's legacy `permission` field maps maintain to write (C 4.1), so `role_name` is required, and it denies a null user, a mismatched numeric id and incompatible role pairs. It binds evidence to repository, host and actor id, decides pagination by terminal metadata and not page length, and refuses to widen plan scope silently (FR-006: installing code must not activate broader plan authority). It never overwrites hand files. It also corrects the seed brief on the process-lifetime cache claim. C is the best on evidence integrity.

## Strengths claimed
1. Root-cause framing. B section 1 names RC-1 to RC-4 with lines (generate.py:233-245, predicates.py:279-280 and 401-402, stage_predicates.py:131-139, cycle.py:746). Each FR answers one cause, so nothing is speculative.
2. Evidence table with verified flags. 26 of 30 rows are marked verified, 4 UNVERIFIED, and E26 is marked "partly". A and C mix cited and assumed facts in prose. I re-checked E7 and E8: predicates.py:280 has `excluded_ids`, and `implement_mover_check` (line 382) has none, with `newest.actor_id in approvers` at line 402. B's claim holds.
3. Only variant that satisfies the demotion rule (FR-004) with no exception. B OQ-5 says replace, because "a listed demoted person still approves" under a union. A's union keeps a demotion hole that the issue's rule forbids (diff analysis X-002).
4. The launch-account default matches R19 (setup.md:772, which names #753), with a concrete opt-in key, default false (OQ-1). The owner can flip it in one place (FR-008).
5. Reuse of the existing failure vocabulary (NFR-007: `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`). A adds new closed verdict words and a new audit skip reason, which widens the interface that tests and dashboards read.
6. A failure table F1 to F12 with a basis for each, and a seven-item unit test plan that maps to the FRs. The `check-config` transition report (OQ-6) shows the widening to the owner before use.
7. An honest cost cap K = 8 with a named denial past K, counted in `CallBudget` and kept clear of `RESERVED_CALLS` (NFR-001).

## Weaknesses identified in A and C
1. A keeps the static file and fixed logins as a live allow-list (A FR-003 row 3). A demoted hand-listed person keeps approving, and the generator stays in the authority path. The cost is a weaker rule, not less code.
2. A's list read depends on an unverified filter (A marks Q4 VERIFY). Two calls with `permission=maintain` and `permission=admin` hold only if each filter behaves as assumed. The five-page cap means a repository with over 500 holders makes the snapshot unreadable and denies everybody. One bad read denies every actor, a larger blast radius than a per-actor failure.
3. A's launch-account branch ends "allowed through the static list" (FR-005), so the one shared login can still approve by file. That is the risk R19 describes.
4. C accepts the launch account when it holds a role (diff analysis X-001), the riskiest default: the owner and AI helpers share the login, so an agent's approval cannot be told from the owner's. C discloses it, but it widens authority by default.
5. C's "up to 20 requests" and 20 s attempts (FR-007) can spend 20 of the 35 shared calls (github.py:51) and does not mention `RESERVED_CALLS` (github.py:54). C also has 7 dense FRs with multi-clause criteria, harder to test one by one.
6. C leaves the fixed-login and file question at "legacy only for migration and audit", with no stated live behaviour for the file after migration.

## Concessions
1. B OQ-4 and FR-002 say "role is maintain or admin" from the per-actor read, but that endpoint's `permission` field reports maintain as write (C 4.1, docs cited). B must read `role_name`. B marks the vocabulary UNVERIFIED and denies unknown values, which is safe, but as written it could lock out real maintainers. C's fix should be adopted.
2. B has no numbered per-criterion fixtures like A's; its "Acceptance:" lines are one sentence.
3. B binds only the numeric id (F8), not repository and host as C does.
4. B's per-actor cost scales with actor count; A's does not.
5. B lacks A's source-scan parity test and C's terminal-metadata pagination rule.

## Shared-assumption responses
- A-001 (token can read permissions): QUALIFY. All three need it and B lists it only under E28 UNVERIFIED. It must be a rollout gate: a scope failure denies and reports, and never triggers a credential change.
- A-002 (user-owned repo has a meaningful role set): QUALIFY. An owner has admin and no maintain role exists, so the rule reduces to admin there. State it and test it with one fixture.
- A-003 (one cycle of staleness is acceptable): ACCEPT. Each variant gives a bound; B says one cycle plus 240 s (NFR-003) and treats in-cycle demotion as residual risk like R15.
- A-004 (exclusion list is trustworthy and re-read): QUALIFY. B does not say it re-reads exclusions per boundary. Adopt C FR-003: re-read at each cycle or invocation and fail closed on an unreadable policy.

## Per-point winners
- S-001: B (evidence table, brevity), borrowing A's AC ids.
- S-002: A (numbered concrete fixtures).
- S-003: B (for, against, default).
- C-001: C (`role_name`, id equality, null user denial), on B's per-actor shape.
- C-002: none (A's fixed cost wins only if the list filter is verified; B and C scale per actor).
- C-003: B (replace, no live union).
- C-004: B (deny by default, config opt-in).
- C-005: B (transition report).
- C-006: B (reuse the vocabulary, add source to the audit line), keeping C's nonmember versus unreadable split.
- C-007: C (never overwrite hand files).
- C-008: B (one cycle plus 240 s, in-cycle race stated).
- X-001: B.
- X-002: B.
- X-003: C.
- X-004: A (fixed cost), if the list read is verified; otherwise none.
