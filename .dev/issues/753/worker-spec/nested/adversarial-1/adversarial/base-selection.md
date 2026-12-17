# Base Selection (issue 753, blind variants A, B, C)

## Quantitative Scoring

D = `/home/coder/workspaces/worktrees/IronClaude/issue-753/.dev/issues/753/worker-spec/nested/adversarial-1/adversarial`.

### Commands run

One batch script under a private `/tmp/ironclaude-batch.*` directory, run as `uv run python -I <script>`, removed after the run. It read `D/blind/variant-{A,B,C}.md` and computed:

- H2 count: lines starting with `## `.
- File:line citations: regex `[\w/.\-]+\.(py|md):\d+`.
- Number and threshold tokens: digits with units (s, calls, pages, rows, requests, ids, actors), K = n, named caps (PAGE_CAP, CALL_CAP, DEADLINE_TOTAL_S, PAGE_SIZE, MAX_CANDIDATES), and any 2-digit or longer number.
- Vague words: `appropriate|as needed|properly|suitable|reasonable|adequate|sufficient|where possible|if available|etc|as required|robust|efficient|relevant|minimal|clearly|good`.
- Internal references (FR-, NFR-, AC-, OQ-, Q, R-, E, F, T-, RC-) checked against defined headings, bullets and table rows; "section N" checked against numbered headings.
- Em dash check: `grep -c` for the character in each variant (0, 0, 0).

Raw output:

```
A H2 9  cites 93 nums 357 vague 1 refs 157 ok 157 bad 0  secrefs 17 ok 17
B H2 9  cites 77 nums 244 vague 0 refs 125 ok 114 bad 11 (all eight NFR-00n ids) secrefs 3 ok 3
C H2 10 cites 19 nums 76  vague 7 refs 10  ok 10  bad 0  secrefs 0
```

Manual correction for B: the 11 "bad" hits are a regex miss, because B defines `NFR-001` to `NFR-008` as bold bullets (`- **NFR-001 Cost.**`), which the definition pattern did not match. Read by hand, all 11 resolve, so B has 125 of 125 resolved. Manual correction for A: FR-005 and FR-018 say "the G1 read" and "the G1 path", but in A's own text G1 is goal G1 (section 1.2), not the watcher login step. Two dangling references are added, so A has 157 of 159 resolved (0.987). C has only 10 internal references (the minimum sample).

### Requirement coverage (RC), 11 items

| Item | A (citation) | B (citation) | C (citation) |
|---|---|---|---|
| R1 promotion, no hand edit | FR-012, AC-012.1 | FR-003 | FR-002 criterion 1 |
| R2 demotion within one cycle | FR-013, AC-013.1 | FR-004 | FR-002 criterion 2 |
| R3 failed or incomplete read means no approval | FR-002, NFR-004 | FR-005, section 6 F1 to F11 | FR-004, FR-007, section 4.3 table |
| R4 excluded ids override | FR-004, FR-003 row 2 | FR-006 | FR-003 |
| R5 one membership rule, three consumers | FR-003, FR-006 to FR-009 | FR-001 | FR-001 |
| Q1 launch account | Q1 (deny via role; static opt-in) | OQ-1 (deny; config key) | Q table row 1 (accept) |
| Q2 order against issue 900 | Q2 | OQ-2 | Q table row 2 |
| Q3 live read vs per cycle | Q3 | OQ-3 | Q table row 3 |
| Q4 which GitHub read | Q4, section 4.3 | OQ-4 | Q table row 4, section 4.1 |
| Q5 fixed logins and file | Q5 | OQ-5 | Q table row 5 |
| Q6 plan approval scope | Q6, FR-008 | OQ-6 | Q table row 6 |
| RC | 11/11 = 1.000 | 11/11 = 1.000 | 11/11 = 1.000 |

### Internal consistency (IC), contradictions named

Claims are counted as FR + NFR + open-question resolutions (A 19 + 6 + 6 = 31; B 12 + 8 + 6 = 26; C 7 + 8 + 6 = 21).

- A (2): (1) NFR-004 says the static list keeps working when the role read fails, but FR-018 stops the whole watcher cycle on a rate-limited role read, so static approvers are also blocked in that case. (2) FR-016 is "Should", yet section 6.4 relies on `approver_source` as the visibility control for widening.
- B (2): (1) FR-002 to FR-004 acceptance cases decide on "role maintain, write, triage, read", while OQ-4 and E28 say the role vocabulary is UNVERIFIED and the per-actor `permission` field maps maintain to write. (2) FR-009 bounds reads by `PAGE_CAP` pages, but the recommended per-actor read returns one object and has no pages.
- C (2): (1) FR-006 keeps "the existing deployment policy" until acknowledged activation, while FR-002 says a demoted actor is denied even if the old file lists it, so two rules are live before activation. (2) Section 3 says to preserve established coarse refusal reasons, while section 6 proposes ten new closed membership reasons.

### Specificity (SR)

SR = (citations + number tokens) / (that sum + vague words).

### Scores

| Metric (weight) | A | B | C |
|---|---|---|---|
| RC (0.30) | 1.000 | 1.000 | 1.000 |
| IC (0.25) | 1 - 2/31 = 0.935 | 1 - 2/26 = 0.923 | 1 - 2/21 = 0.905 |
| SR (0.15) | 450/451 = 0.998 | 321/321 = 1.000 | 95/102 = 0.931 |
| DC (0.15) | 157/159 = 0.987 | 125/125 = 1.000 | 10/10 = 1.000 |
| SC (0.15) | 9/10 = 0.900 | 9/10 = 0.900 | 10/10 = 1.000 |
| **quant** | **0.9667** | **0.9658** | **0.9659** |

Quant does not separate the variants (spread 0.001). The qualitative layer decides.

## Qualitative Scoring

30 binary criteria, 5 per dimension. Each row: Claim (what the variant must show), Evidence (quote or section ref), P1 and P2 (pass 1 order A, B, C; pass 2 order C, B, A), Final (after the disagreement re-evaluation in the next major section). M = MET, N = NOT MET.

### Dimension 1: Completeness

| ID | Var | Claim | Evidence | P1 | P2 | Final |
|---|---|---|---|---|---|---|
| CP1 | A | All 5 issue rules have a requirement with acceptance | FR-012, FR-013, FR-002, FR-004, FR-003 each with AC ids | M | M | M |
| CP1 | B | same | FR-003, FR-004, FR-005, FR-006, FR-001 each with "Acceptance:" | M | M | M |
| CP1 | C | same | FR-001 to FR-003 with criteria; section 4.3 table for failures | M | M | M |
| CP2 | A | All 6 questions resolved with default and consequence | Section 5 Q1 to Q6, each "Consequence of the other choice" | M | M | M |
| CP2 | B | same | Section 5 OQ-1 to OQ-6, for, against, default | M | M | M |
| CP2 | C | same | Section 7 table, 6 rows with recommendation and status | M | M | M |
| CP3 | A | Test plan covers promotion, demotion, failed read, partial page, exclusion, parity | Section 7: T-PROMO, T-DEMO-1..3, T-FAIL-1..4, T-PART-1..3, T-EXCL, T-PAR | M | M | M |
| CP3 | B | same | Section 7 items 1 to 11 (membership table, promotion and demotion, fail closed, parity) | M | M | M |
| CP3 | C | same | Section 8 groups: Membership matrix, Cycle freshness, Incomplete evidence, No bypass | M | M | M |
| CP4 | A | Non-functional: cost, rate limit, staleness | NFR-001 (2 normal, 10 worst), NFR-002, NFR-003 (240 s) | M | M | M |
| CP4 | B | same | NFR-001 (K), NFR-002 (timeout_for), NFR-003 (one cycle plus 240 s) | M | M | M |
| CP4 | C | same | Section 3 bullets and FR-007 (20 requests, 20 s) | M | M | M |
| CP5 | A | Risks and out-of-scope sections | Sections 8 (R-1 to R-9) and 9 | M | M | M |
| CP5 | B | same | Sections 8 and 9 | M | M | M |
| CP5 | C | same | Sections 9 and 10 | M | M | M |

Subtotal: A 5, B 5, C 5.

### Dimension 2: Correctness

| ID | Var | Claim | Evidence | P1 | P2 | Final |
|---|---|---|---|---|---|---|
| CR1 | A | Role decision uses a GitHub field that can tell maintain from write | FR-001 decides on `permissions.admin` or `permissions.maintain`; round2-advocate-A.md line 47 concedes `maintain` is an optional key, so a real maintainer row can be missed; NFR-004 denies a missing boolean | N | N | N |
| CR1 | B | same | FR-002 acceptance "for write ... it does not" decides on the per-actor `permission` field, which maps maintain to write (round2-advocate-B.md item 1 concedes) | N | N | N |
| CR1 | C | same | Section 4.1: "Use `role_name` to distinguish the exact built-in roles", with the legacy mapping cross-check | M | M | M |
| CR2 | A | Exclusion applied in every consumer, including the mover check | FR-004, AC-004.2 (regression for `predicates.py:382-405`) | M | M | M |
| CR2 | B | same | FR-006 "closes the gap in RC-3 for the mover check" | M | M | M |
| CR2 | C | same | FR-003 "denied by all channels, including Implement re-arm" | M | M | M |
| CR3 | A | Launch account default matches the shared-login risk | FR-005, Q1: never approves through the role path | M | M | M |
| CR3 | B | same | FR-008, OQ-1: denied by default, key `approval_launch_account_allowed` | M | M | M |
| CR3 | C | same | Section 7 row 1 recommends accepting it by role (conceded as wrong default in round2-advocate-C.md item 2) | N | N | N |
| CR4 | A | A demoted person on the file or fixed list is dropped within one cycle | FR-003 row 3 allows `static` before the role check; Q5 keeps a union, so a listed demoted person still approves | N | N | N |
| CR4 | B | same | FR-004 "even when their id is in the fixed allow-list or the file" | M | M | M |
| CR4 | C | same | FR-002 criterion 2; Q5 "do not union legacy grants into live results" | M | M | M |
| CR5 | A | Cost bound is concrete and tied to the budget code | NFR-001: `spend_shared`, outside `CALL_CAP` 35 and `RESERVED_CALLS` 4 | M | M | M |
| CR5 | B | same | NFR-001 and FR-009: K = 8, "must not consume the per-issue allowance"; accounting "shared or named allowance" left open | M | N | M |
| CR5 | C | same | FR-007: 20 requests, but accounting path unspecified (round2-advocate-C.md item 6) | N | N | N |

Subtotal: A 3, B 4, C 3.

### Dimension 3: Structure

| ID | Var | Claim | Evidence | P1 | P2 | Final |
|---|---|---|---|---|---|---|
| ST1 | A | Numbered, unique requirement ids | FR-001 to FR-019, NFR-001 to NFR-006 | M | M | M |
| ST1 | B | same | FR-001 to FR-012, NFR-001 to NFR-008 | M | M | M |
| ST1 | C | same | FR-001 to FR-007 | M | M | M |
| ST2 | A | Each requirement carries its own acceptance criteria | AC-nnn.n under every FR | M | M | M |
| ST2 | B | same | One "Acceptance:" per FR | M | M | M |
| ST2 | C | same | "Acceptance criteria:" bullets under FR-001 to FR-007 | M | M | M |
| ST3 | A | Tests and evidence trace to requirements | Section 7 table cites AC ids; AC-006.1 and T-PAR tie to FRs | M | M | M |
| ST3 | B | same | Section 4 evidence table E1 to E30 with file:line; test items cite FR ids | M | M | M |
| ST3 | C | same | Section 8 groups are not keyed to FR ids; only "FR-001 through FR-007 passing" at the end | N | N | N |
| ST4 | A | Component and consumer wiring table | Section 4.2 table, section 4.1 diagram | M | M | M |
| ST4 | B | same | No component table; the membership function signature appears only in OQ-2 | N | N | N |
| ST4 | C | same | Provider boundary described in prose (section 3 "Separation"); no table | N | N | N |
| ST5 | A | Logical section order | Problem, FR, NFR, design, questions, security, tests, risks, scope | M | M | M |
| ST5 | B | same | Root cause, FR, NFR, evidence, questions, failure modes, tests, risks, scope | M | M | M |
| ST5 | C | same | Problem, FR, NFR, API, integrity, operations, questions, tests, risks, scope | M | M | M |

Subtotal: A 5, B 4, C 3.

### Dimension 4: Clarity

| ID | Var | Claim | Evidence | P1 | P2 | Final |
|---|---|---|---|---|---|---|
| CL1 | A | Unverified facts flagged | "VERIFY" in section 5 Q4 and 4.3; R-1 | M | M | M |
| CL1 | B | same | E27 to E30 marked UNVERIFIED | M | M | M |
| CL1 | C | same | "UNVERIFIED" in sections 4.1, 4.2 and the release gate | M | M | M |
| CL2 | A | Each open question shows both branches with cost | Q1 to Q6 "Consequence of the other choice" | M | M | M |
| CL2 | B | same | OQ-1 to OQ-6 "For" and "Against" | M | M | M |
| CL2 | C | same | Table gives a consequence for the chosen branch only (rows 1, 3, 5); row 2 gives both | N | M | N |
| CL3 | A | Owner decisions clearly worded | "(DECISION-NEEDED)" on Q1 to Q3 | M | M | M |
| CL3 | B | same | "(DECISION-NEEDED)" on OQ-1 to OQ-3; section 8 last-but-one bullet | M | M | M |
| CL3 | C | same | **DECISION-NEEDED** in rows 1 to 3; top "Status" line | M | M | M |
| CL4 | A | Requirements are atomic and testable | FR split with AC lines; FR-001 is dense but its ACs are atomic | M | N | M |
| CL4 | B | same | One short paragraph and one acceptance each | M | M | M |
| CL4 | C | same | FR-001 to FR-007 are multi-clause; conceded as dense (round2-advocate-C.md item 1) | N | N | N |
| CL5 | A | Terms defined and used consistently | Closed verdict words, `ApproverSnapshot`, section 4.2 | M | M | M |
| CL5 | B | same | "Definitions" paragraph in section 2 | M | M | M |
| CL5 | C | same | "evaluation context", "authority provider", "context ID" used without a definition; only "complete evidence" is defined | M | N | N |

Subtotal: A 5, B 5, C 2.

### Dimension 5: Risk Coverage

| ID | Var | Claim | Evidence | P1 | P2 | Final |
|---|---|---|---|---|---|---|
| RK1 | A | Shared owner and AI login risk | R-5, Q1, 6.3 | M | M | M |
| RK1 | B | same | RC-4, section 8 "Shared login (R19, #722)" | M | M | M |
| RK1 | C | same | Section 9 "Shared launch login"; section 6 warning text | M | M | M |
| RK2 | A | Token and scope prerequisite named as a risk or gate | R-2, 6.5 (`read:org`, `scope_missing`), FU-9 | M | M | M |
| RK2 | B | same | No section names the token scope; F1 covers only a failed read in general | N | M | N |
| RK2 | C | same | Section 4.1 "rollout verification gate"; section 9 "Inherited access and deployment credentials" | M | M | M |
| RK3 | A | Authority-widening control | 6.4, FR-016, FR-017 | M | M | M |
| RK3 | B | same | OQ-6 transition report; section 8 "Authority widening" | M | M | M |
| RK3 | C | same | FR-006 acknowledged activation; section 9 "Legacy migration" | M | M | M |
| RK4 | A | Rate limit and outage behavior | FR-018, NFR-002, 6.1 | M | M | M |
| RK4 | B | same | F1, F3, section 8 "Outage means no approvals" | M | M | M |
| RK4 | C | same | Section 4.3 table; "Availability loss" risk | M | M | M |
| RK5 | A | Legacy file residue and issue 900 conflict | R-3, R-6, Q2 | M | M | M |
| RK5 | B | same | Section 8 "Conflict with issue 900"; transition report | M | M | M |
| RK5 | C | same | Section 9 "Storage overlap", "Legacy migration" | M | M | M |

Subtotal: A 5, B 4, C 5.

### Dimension 6: Invariant and Edge Case Coverage

Anchored on `D/invariant-probe.md` (INV ids) and the five standard checks.

| ID | Var | Claim | Evidence | P1 | P2 | Final |
|---|---|---|---|---|---|---|
| IE1 | A | Collection boundaries: page size, page cap, partial page, repeated id fail closed | FR-002, AC-002.1 to AC-002.3, T-PART-1..3 (INV-013, INV-015) | M | M | M |
| IE1 | B | same | F2 "Deny; never use a partial list", E18 | M | N | M |
| IE1 | C | same | Section 4.2 terminal-metadata rule, "page-cap exhaustion" | M | M | M |
| IE2 | A | State interaction: a stored plan approval row made by a later-demoted person (INV-002) | AC-013.2 says launched work is not recalled; no text on stored approval rows | N | N | N |
| IE2 | B | same | Not mentioned | N | N | N |
| IE2 | C | same | FR-005 "Demotion invalidates an otherwise usable old approval when reevaluated"; section 5 "Require current permission before the next approval-dependent transition" | M | M | M |
| IE3 | A | Guard-condition gap: empty static approver list (INV-010) | FR-014 relaxes `cycle.py:384-385` and the `no_approvers` skip; AC-014.1 | M | M | M |
| IE3 | B | same | FR-011 keeps the file validation rules unchanged; empty file stays refused | N | N | N |
| IE3 | C | same | FR-006 "An empty legacy list MUST NOT prevent role-based operation" | M | M | M |
| IE4 | A | Count divergence: operator counts and warnings change meaning (INV-011) | FR-017 redefines the warning, adds `approvers_file_ids_without_role`; AC-014.1 prints entries 0 | M | M | M |
| IE4 | B | same | FR-008 keeps the warning from the same function; no text on the "approvers_file entries" count | M | N | N |
| IE4 | C | same | Section 6 "Warnings that change meaning"; "unknown, not an all-clear" | M | M | M |
| IE5 | A | Interaction effect: new code activating broader plan authority on already-enabled configs (INV-019) | 6.4 and FR-019 only state and document the widening; nothing holds it back | N | N | N |
| IE5 | B | same | OQ-6 report before enabling, no hold on enabled configs | N | N | N |
| IE5 | C | same | FR-006 "installing code must not silently activate broader plan authority"; test row "unacknowledged activation refused" | M | N | M |

Subtotal: A 3, B 1, C 5. Edge-case floor (at least 1 of 5): A pass, B pass (1 of 5), C pass. No variant is ineligible.

### Qualitative totals (final)

| Dimension | A | B | C |
|---|---|---|---|
| Completeness | 5 | 5 | 5 |
| Correctness | 3 | 4 | 3 |
| Structure | 5 | 4 | 3 |
| Clarity | 5 | 5 | 2 |
| Risk Coverage | 5 | 4 | 5 |
| Invariant and Edge Case | 3 | 1 | 5 |
| **Met / 30** | **26** | **23** | **23** |
| **qual** | **0.8667** | **0.7667** | **0.7667** |

## Position-Bias Mitigation

Pass 1 was run in order A, B, C. Pass 2 was run in order C, B, A, with verdicts written down before comparing to pass 1.

| Result | A | B | C |
|---|---|---|---|
| Pass 1 met | 26 | 24 | 24 |
| Pass 2 met | 25 | 22 | 23 |
| Final met | 26 | 23 | 23 |

Verdict pairs compared: 90. Agreements: 82. Disagreements: 8 (8.9 percent). Each was re-evaluated once with both pieces of evidence and the result is final.

| Criterion | Variant | P1 | P2 | Re-evaluation | Final |
|---|---|---|---|---|---|
| CR5 | B | M | N | NFR-001 says role reads must not use the per-issue allowance and caps them at K; whether they count as shared calls or a named allowance is open, but both sit outside the per-issue pool, so the bound is concrete | M |
| CL2 | C | N | M | Table rows 1, 3 and 5 state only the chosen branch's consequence; both branches are not shown | N |
| CL4 | A | M | N | FR-001 is one dense paragraph, but its four AC lines are atomic and testable | M |
| CL5 | C | M | N | "evaluation context", "authority provider" and "context ID" are used with no definition, unlike A's verdict type and B's Definitions paragraph | N |
| RK2 | B | N | M | F1 is a generic read failure; no text names the token scope or access prerequisite that makes every read fail | N |
| IE1 | B | M | N | F2 forbids using a partial list and E18 cites the page cap, so the boundary is covered even though the chosen read has no pages | M |
| IE4 | B | M | N | FR-008 covers the launch-account warning only; the file entry count shown to the operator is not addressed | N |
| IE5 | C | M | N | The requirement is stated (FR-006) and a test is named ("unacknowledged activation refused"), although the mechanism is not specified | M |

Net effect of mitigation: A kept 26 (1 pass-2 slip reversed), B moved from 24 (P1) to 23, C moved from 24 (P1) to 23. The ranking is the same in both pass orders (A first), so the order of reading did not change who leads.

## Combined Scoring

score = 0.5 quant + 0.5 qual.

| Variant | quant | qual | score |
|---|---|---|---|
| A | 0.9667 | 0.8667 | **0.9167** |
| B | 0.9658 | 0.7667 | 0.8662 |
| C | 0.9659 | 0.7667 | 0.8663 |

- Margin between the top two: A 0.9167 vs C 0.8663 = 0.0504. This is above 0.05, so the tiebreaker is not required.
- Tiebreaker (for the record only; not applied): (1) debate points, Scoring Matrix in `D/debate-transcript.md`: A wins S-001, S-002, S-003, C-002 and X-004 outright or conditionally and shares C-004, X-001; B and C win C-003 and X-002 by default, C wins C-007. A leads. (2) Correctness count: B 4, A 3, C 3. (3) Input order: A first. The first rule already favors A.
- Edge-case floor: A 3 of 5, B 1 of 5, C 5 of 5. All eligible.
- Sensitivity: the 0.0504 margin comes from the qualitative layer (26 vs 23). If one of A's NOT MET Correctness verdicts were flipped to MET for every variant equally, A would still lead.

## Selected Base

**Base: Variant A.**

### Rationale

- Highest combined score (0.9167) and highest qualitative count (26 of 30); it is the only variant with all of Structure, Clarity and Risk Coverage at 5 of 5.
- It is the only variant with a component and consumer table (section 4.2), numbered acceptance ids, a test table keyed to those ids (section 7), a parity table across all consumers, and a source-scan guard (AC-003.1). These are what a builder needs.
- It found two code gaps the others either missed or found later: the Implement re-arm mover check has no exclusion today (FR-004), and the plan route flags but does not deny the host login (Q1).
- Cost is fixed and independent of the number of actors (NFR-001, 2 normal and 10 worst calls, outside the per-issue budget), and that cost model won C-002 and X-004 in the debate, conditional on a readable roster.

### Strengths to preserve (do not lose in the merge)

- Section 4.2 component table, 4.1 diagram, and 4.5 extension seam for issue 900.
- FR-003 precedence table with closed verdict words, and the T-PAR and T-ONE tests.
- Per-question "consequence of the other choice" format (Q1 to Q6).
- NFR-001 cost arithmetic tied to `spend_shared`, `PAGE_CAP` and `CALL_CAP`.
- FR-014 empty static list handling and FR-017 operator report.

### Known defects in A that the merge must fix

- FR-001 decides on `permissions` booleans. Per the debate and the invariant probe, the decision must use the required `role_name` field (exact `maintain` or `admin`), with booleans only as a consistency check where present, and an absent optional key must mean "no information", not "disagree" (INV-006).
- FR-003 row 3 and Q5 union the static list with the role set, which leaves a demotion hole for generated residue. Static ids that hold no current role should grant nothing until the owner confirms them (debate points C-003, X-002).
- FR-018 stops the whole cycle on a rate-limited role read, which conflicts with NFR-004 (static list keeps working). Pick one.
- References to "the G1 read" and "the G1 path" collide with goal G1.
- The scope_missing fallback must not rely on a classification that cannot fire (INV-005).

### Strengths to incorporate from the non-base variants

1. From C, FR-004 and section 4.1: identity-bound evidence. Bind the response to configured repository, API host and numeric actor id; deny null `user`, a different id, or a reused login. Use `role_name` and the legacy `permission` mapping cross-check. Replaces the boolean rule in A FR-001 and section 4.3.
2. From C, FR-006: legacy files are never overwritten or deleted by the generator, and an empty legacy list must not prevent role-based operation. Add to A FR-014.
3. From C, FR-006 and section 6 "Rollout": plan-authority widening needs acknowledged activation; installing code must not silently activate it; failed comparison reads mean migration is not activated. Add to A FR-008 and FR-019, reusing an existing record rather than new state (debate point C-005, INV-019).
4. From C, FR-005 and section 5 "Partial failures": a demotion invalidates an old approval on reevaluation, failure before authorization consumes no approval event, and current permission is required before the next approval-dependent transition. Add to A FR-013 to close INV-002.
5. From C, section 6 "Warnings that change meaning": the launch-account warning describes effective authority, and "unknown" is never an all-clear. Merge into A FR-017.
6. From C, section 4.3 error table: 401, plain 403, 404, 304 and redirect interpretations and the rate-limit header guidance. Add to A FR-002 and FR-018.
7. From B, OQ-6 and OQ-5: the `check-config` transition report listing ids that lose and ids that gain authority, with static ids confirmed by the owner as the only surviving exceptions. Add to A FR-017 and Q5 (debate points C-003, C-005).
8. From B, section 4: the evidence table with file:line and a verified flag. Add as an appendix to A section 1 (unique contribution U-003).
9. From B, NFR-007 and FR-012: reuse the existing failure vocabulary (`rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`) and record the decision source on each audit line; new coarse reason words become detail fields only. Replace A FR-015 new skip reason (debate point C-006).
10. From B, OQ-1: the optional `approval_launch_account_allowed` key (default false) as the explicit launch-account opt-in form, offered beside A's hand-listing form for the owner to choose. Add to A Q1 and FR-005.
11. From B, F8 and F12: renamed or reused login denial, and the standalone verb's own short deadline. Add to A FR-002 and FR-011.
12. From B, section 6 failure-mode table (F1 to F12) as a compact fail-closed matrix. Add to A section 6.1.
13. From C, section 8 "Isolation" and "Integrity and replay" groups: same actor id in two repositories or hosts, credential change, crash between read and commit, duplicate event replay. Add to A section 7 as T-ISO and T-REPLAY rows.
14. From C, section 4.3 and FR-007: a per-actor read as the documented fallback when the roster cannot be listed, with its cap set from measurement and not the guesses 8 or 20. Add to A section 4.3 as a fallback, noting INV-005 on how the failure is detected.
15. From the invariant probe, items A, B and C all left unaddressed: stored plan approval rows (INV-002), the "reply" channel and `record-create` (INV-014), standalone verb versus cycle disagreement (INV-018, INV-007), and operator visibility of an unreadable roster (INV-020). These are not strengths of any variant; they are added as open requirements for the merge step.
