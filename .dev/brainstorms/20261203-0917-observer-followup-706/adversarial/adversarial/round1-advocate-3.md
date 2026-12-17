# Variant 3 backend advocate — round 1

## Position summary
V3 best specifies the boundary between an unreliable snapshot and a trustworthy display: explicit identities, field sources, whole-snapshot installation, repeatable refreshes and question-text exclusion. Keep that contract, shorten its presentation, and treat its numeric limits and unverified data sources as proposals rather than established facts.

Source references below use section titles and requirement IDs in these files:
- V1: `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/brainstorms/20261203-0917-observer-followup-706/adversarial/adversarial/variant-1-opus-architect.md`
- V2: `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/brainstorms/20261203-0917-observer-followup-706/adversarial/adversarial/variant-2-sonnet-analyzer.md`
- V3: `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/brainstorms/20261203-0917-observer-followup-706/adversarial/adversarial/variant-3-haiku-backend.md`

## Steelman
**V1:** Its strongest argument is that one classifier and a thin display minimize disagreement and maintenance. Its evidence register explicitly gates the publication path and identity mapping, and its compatibility tests check actual existing readers rather than assuming additive keys are harmless (V1 §§0, 1, 8; V-1–V-4). Reusing known last-scan facts, without claiming watcher health, is a useful distinction.

**V2:** Its strongest argument is that source permission, not JSON formatting, is the real architectural decision. It correctly protects Orca facts from sweep failures, keeps question collection on its existing channel, and lists unresolved sources with honest fallbacks instead of calling a new key a completed feature (V2 §§1, 2.1, 5; FR-7–FR-9). Facts-only presentation is a defensible smaller release with less wrong-advice risk.

## Strengths claimed
1. **An explicit API contract:** V3 FR-1–FR-8 distinguish absent, null and empty values, preserve existing meanings, and require source, time and coverage per field; otherwise “no links” can silently mean “not collected.”
2. **Integrity across refreshes:** V3 FR-9–FR-13 and FR-27–FR-32 prohibit ambiguous identity joins and mixed publications, retain visibly stale last-good data, and make reading identical bytes side-effect-free; V-4–V-7 test those failures.
3. **Independent step semantics:** V3 FR-19–FR-23 define identities, ordering and six states, and explicitly forbid treating success as approval or passing tests. A phase label alone cannot carry that contract.
4. **Privacy at the export boundary:** V3 FR-35–FR-38 and V-9 require an allow-listed projection and a marker-leak test, not merely hiding questions on screen; existing persisted producer artifacts are explicitly outside this cleanup (C-8).
5. **Preparation without speculative machinery:** V3 “read-only now, future interaction,” C-6 and C-7 preserve the future direction while prohibiting queues, disabled handlers and an idempotency-key store; current idempotency concerns refreshes, not a premature command API.

## Weaknesses identified in others
1. **V1 substitutes dimensions for step history:** FR-8 names phase/lifecycle but supplies neither ordered step records nor their state mapping; V2 §5 correctly admits that the step source is still undefined. V3's proposed step contract is stronger, although its source also remains blocked.
2. **V1 and V2 promote naming hints into associations:** V1 FR-3 and V2 FR-5 accept branch-derived issue links without defining how repository identity is established. A matching number is not proof of the intended issue; V3 FR-13 and FR-16–FR-17 require explicit, consistent associations.
3. **Failure handling is incomplete:** V1 FR-7/V-6 mainly cover age; V2 FR-9 covers unavailable data but not partial publication, duplicate identities or refresh rollback. V3 FR-27–FR-32 addresses each separately without overwriting Orca facts.
4. **The choice wording creates a false conflict:** V1 §4 and V2 §2.4 characterize option b as building action machinery now; V3 expressly forbids that. Conversely, V3's permanent-read-only interpretation of option a unfairly narrows their temporary read-only position. Replace both framings with one shared release boundary.

## Concessions
- Forty requirements are too much for an owner-choice page; keep a short decision page and a grouped, testable contract section rather than deleting integrity guarantees (V3 FR-1–FR-40).
- V3 does not verify the PR-link source or the producer of named steps; FR-16 defines valid supplied links, not mandatory populated links. Preserve V2 §5's blocked-source table and V3 V-14's unknown fallback.
- The 8 MiB, 45-second and five-second values lack operational evidence; calibrate limits against publication cadence and fixtures instead of adopting them as facts (V3 FR-28, FR-34).
- Collection-end ordering alone is insufficient under producer restarts, clock correction or scope changes; V3 FR-31 needs a defined publication identity/reset policy, not a claimed exactly-once guarantee.
- Copyable verified worktree paths improve V3's identifier-only navigation; advice templates remain optional new product logic, and a disclaimer alone does not establish that advice is correct.

## Shared assumptions
- **A-003 — REJECT:** Fresh publication is not guaranteed by a read-only consumer; define producer ownership/cadence as an operational prerequisite, otherwise show stale or unavailable data and suppress suggestions (V3 FR-24, FR-32–FR-34).
- **A-004 — QUALIFY:** Join only within verified matching project/Run scope and expose coverage gaps; V3 FR-10–FR-12 protect identity but do not themselves establish matching collection boundaries.
- **A-005 — REJECT:** Additive keys permit extension, not proof of full report parity; require a report-to-field coverage inventory with explicit intentional omissions and blocked sources (V2 §5; V3 V-14).

## Per-point table
| Point | Preferred | Evidence |
|---|---|---|
| S-001 | MERGE — V2-sized decision page with V3's grouped integrity contract. | V2 §§2, 5 are concise; V3 FR-27–FR-38 and V-4–V-9 cover failures the short versions omit. |
| S-002 | V1 — use a per-claim evidence/status table, separating repository definitions from runtime proof. | V1 §0 explicitly marks publication path and identity mapping UNVERIFIED; V3 capability register makes the runtime distinction. |
| S-003 | MERGE — one named answer bundle, with independent source-permission and text/watcher choices. | V1 §1 asks permission separately; V3 Decision 7 explicitly requires one a/b and one c/d answer. |
| C-001 | MERGE — producer-owned deterministic summary in V3's detail object, with V1's restricted evidence inputs. | V1 FR-9 limits inputs; V3 FR-14–FR-15 add supplied text, observation time and coverage without speculative narrative. |
| C-002 | V3 — explicit ordered steps with stable IDs, closed states and independent acceptance facts. | V3 FR-19–FR-23 specify the contract; V2 §5 admits phase/lifecycle text is only a fallback. |
| C-003 | V3 — one optional detail namespace with field-level source/coverage information. | V3 FR-2–FR-8 let legacy rows render while distinguishing uncollected facts from empty results. |
| C-004 | MERGE — V3 last-good, skew and rollback handling; cadence-based freshness limit still to be justified. | V3 FR-31–FR-34 define operations; V1 FR-7 reuses a safety-net limit without establishing that it measures snapshot freshness. |
| C-005 | MERGE — V1/V2's verified-source gate plus V3's explicit repository/number/URL validation. | V1 §7 and V2 FR-5 keep PR links unknown; V3 FR-16–FR-18 validate supplied associations without fetching. |
| C-006 | MERGE — show verified session identifiers and a copyable path, never an invented opener. | V1 FR-10 and V2 FR-11 offer paths; V3 FR-10–FR-11 require unambiguous identity/path joins. |
| X-001 | V3 — optional evidence-backed suggestion templates, owner-gated, suppressed when unsupported/stale. | V3 Decision 7, FR-24–FR-25 and V-13 separate suggestions from execution; they specify proposed logic, not an existing sweep feed. |
| X-002 | V3 — explicit issue associations only; a branch hint is not an authoritative link. | V3 FR-13, FR-16–FR-17 require provenance and consistent repository identity unlike V1 FR-3/V2 FR-5. |
| X-003 | MERGE — read-only now, documented future separation, no new action code before #727. | V1 §4, V2 §2.4 and V3 C-6–C-7 converge operationally despite their incompatible option labels. |
| X-004 | MERGE — optionally show sourced “last sweep scan”; omit watcher state and never equate the two. | V1 FR-11 identifies actual scan fields; V3 FR-26 forbids inferring watcher health from report age or existence. |

No Orca commands or runtime capability tests were run. Publication cadence, matching scope and full report parity remain unverified release risks.
