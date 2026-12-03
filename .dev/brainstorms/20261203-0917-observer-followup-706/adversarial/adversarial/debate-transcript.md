# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel statements, Round 2 sequential rebuttals) plus Round 2.5 invariant probe
- Convergence achieved: 100% of 16 debate points (see Convergence Assessment)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (V1 opus:architect, V2 sonnet:analyzer, V3 haiku:backend)
- Debate points: S-001..S-003, C-001..C-006, X-001..X-004, promoted shared assumptions A-003..A-005 (16)
- Orchestrator-verified facts used in Round 2 (code, 2026-12-03): `safety_net` is the ask relay's scan (`sweep/report.py:18-21,69,919-925`); `phase` is never set in `sweep/` (grep, no hit); `lifecycle`, `health`, `result` (`classify.py:935-937`) and `freshness` (`classify.py:969`) are set; Orca row ids are `orca:<dispatch>` (`classify.py:934`).
- Full per-round texts below are verbatim copies of the advocate files `round1-advocate-N.md` and `round2-advocate-N.md` in this folder.

## Round 1: Advocate Statements

### Variant 1 Advocate
#### Round 1 advocate statement: Variant 1 (opus, architect)

Code re-read for this round (2026-12-03): `sweep/report.py:18-21,76-85,809-927`, `sweep/models.py:226-252`, `sweep/classify.py:922-969`, `observe/adapter.py:25-59`, `observe/export.py:55` (grep). No `orca` command was run.

## Position summary
V1 is the smallest additive contract with the cleanest extension path: v1 keys stay, new facts go in one place, the observer stays read-only with stable ids as its only scaffolding, and every Orca claim carries VERIFIED/UNVERIFIED. Re-reading the code shows two V1 facts were wrong (the `safety_net` meaning and the `phase` source), so I concede those and propose merges for them.

## Steelman
**V2 (analyzer).** Its best point is the root cause: item 1 is not a format question but "may the observer read one file the sweep wrote" (V2 section 1). It gives the owner a four-letter answer (V2 section 7), a blocked-items table with a fallback for each (V2 section 5), and a rule that a failed read leaves every Orca fact untouched (FR-9). It is the most honest about what stays unknown. It is right to keep item 7 to facts only and to treat a missing watcher source as "unavailable", not as healthy.

**V3 (backend).** Its best point is that a file contract between two processes is a trust boundary: atomic publish (FR-27), no symlinks (FR-40), a size limit (FR-28), no mixed snapshots (FR-12), and question bodies kept out of exports (FR-36, FR-37). Per-field provenance (FR-7, FR-8) makes "every fact names its source" checkable. Its caution about guessing links is principled, and its step model (FR-19 to FR-23) is the only one that says step success never implies approval.

## Strengths claimed
1. **Evidence discipline.** E1-E12 each carry file:line or UNVERIFIED (V1 section 0). This meets the success criterion "every Orca claim marked" (`seed-brief.md:37`) more fully than V3's six-line list.
2. **Additive, house-style contract.** It follows the `asks` precedent (`report.py:882`, schema still `JSON_SCHEMA_VERSION` 1) and adds a key-and-type survival test (FR-4, V-4). That test is the guard that keeps v1 readers working, such as the ask relay that reads `project_key` (`report.py:903-907`).
3. **Extension scaffolding without dead code.** A future Orca verb is exactly one template beside `adapter.py:29-32`, and `FORBIDDEN_PREFIXES` (`adapter.py:34-50`) never shrinks (FR-12, V-8). Read-only keeps stable ids only (V1 section 4), so whatever #727 decides, no code is thrown away.
4. **The boundary change is its own question.** V1's follow-up question (U-001) separates "which format" from "may the observer read a local file". The owner can then accept one and refuse the other.
5. **No advice generator.** Item 7 (a) keeps item 2's summary factual. The sweep "recommends nothing", and a text generator in the view would create the product logic #727 must rule on first.

## Weaknesses identified in others
1. **V2 FR-4 contradicts V2 section 2.3.** Section 2.3 says the view shows facts "verbatim ... no new sentence", yet FR-4 adds a free `summary` string with no named writer or source.
2. **V2 FR-6 asks for a `steps` list with no producer.** V2 section 5 admits that "the step list and its source are not defined". It specifies a contract field that nothing fills.
3. **V2 drops `safety_net`.** The code says that key was added "so a lapsed monitor shows on the dashboard as well as in the report" (`report.py:18-21`). Leaving it out throws away a fact the sweep already exports for this exact screen.
4. **V3 FR-9 turns a known per-row state into a total outage.** The sweep already handles duplicate dispatch ids per row with a note (`classify.py:553-568`, `944-945`). Invalidating the whole snapshot would blank the dashboard just when something is wrong.
5. **V3 FR-13 bans branch-derived issue links, and FR-16 requires PR links, but neither names a source.** Item 3 ends up empty on both counts, while the house branch pattern `<login>/issue-<N>` is a deterministic fact.
6. **V3 FR-34 sets a 45-second stale limit, but nothing runs the sweep that often (A-003).** In practice every sweep fact would show as stale.
7. **V3 item 7 (b) adds a generator (FR-24).** The "Suggestion only" disclaimer (FR-25) does not remove the risk of wrong advice, and in the two-way future it pre-empts #727's choice of action labels.
8. **V3's read-only (b) has no content.** C-6 says "prepare" authorizes nothing, so (b) differs from (a) only in its label, and it invites scope creep.
9. **V3's size works against maintainability.** It has 40 FRs and 14 checks for a display feature (S-001), and every rule is a test that someone must keep up.

## Concessions
- **`safety_net` is not the sweep's scan.** `last_scan_at` is when the **ask relay** last finished a complete scan, and `limit_seconds` is the ask delivery limit (`report.py:18-21`, `919-925`). V1's label "last sweep scan" (FR-11) and its stale threshold (FR-7) are both wrong. Fixed in C-004 and X-004 below.
- **`phase` is never set.** No sweep code assigns it; it keeps the default "unknown" (`models.py:240`; there is no `phase=` in `classify.py:925-942`). V1 FR-8 would therefore render every step as unknown, so V1 has no real step source.
- **FR-1's `session_id` is misnamed.** For Orca rows `SessionRow.id` is the dispatch id (`classify.py:926`), and `row_id` already holds `orca:<dispatch>` (`classify.py:934`). The observer carries `dispatch_id` (`export.py:55`). The join should use the existing `row_id` and needs no new key, still subject to V1 V-2.
- **V1 is inconsistent about grouping.** Section 1 promises one namespace per row, but FR-1 to FR-3 add flat keys.
- **V1 has no integrity rules and no failed-read rule.** I adopt V3 U-007 (a subset) and V2 U-006.

## Shared assumptions
- **A-003: QUALIFY.** This is a real gap, but not an owner blocker. The spec must name who runs the sweep and how often (cron or the coordinator) and must show the age of `collected.end`. Without a runner, the facts show as stale rather than wrong.
- **A-004: QUALIFY.** The JSON already carries `scope.runs` and `scope.root` (`report.py:822-826`). The observer should compare those with its own Runs and mark a worker outside them as "unknown (outside sweep scope)".
- **A-005: REJECT.** Parity is unproven. The report prints the dimensions (`report.py:582`) and has sections that no one has mapped to JSON keys. A V-check must map each report section to a key, or "same facts" must be narrowed.

## Per-point table
| Point | Preferred | Evidence |
|---|---|---|
| S-001 | MERGE: V1/V2-sized core plus a V3 integrity subset (atomic publish, regular file only, size limit, failed read shows unavailable) | V3 FR-9 conflicts with `classify.py:944-945`; V2 FR-9 and V3 FR-27/28/40 are cheap and real |
| S-002 | V1 | E1-E12 VERIFIED/UNVERIFIED with file:line meets `seed-brief.md:37` |
| S-003 | MERGE: V1 lettered lines per decision plus V2's one-line package answer | `seed-brief.md:35` asks for a one-line answer; V2 section 7 gives one |
| C-001 | V1 | The summary is composed from `class`, `rule` and `evidence` (`report.py:841-844`); no writer exists for V2 FR-4 or V3 FR-15 text |
| C-002 | MERGE: V2's `steps` list shape (name, state, closed state set incl. unknown) filled only from a named source; until then show `lifecycle` text | `phase` is never set (`models.py:240`); `lifecycle` is set (`classify.py:935`) |
| C-003 | MERGE: one namespaced per-row object (V3's idea) holding V1's fields; provenance stays at the existing top-level `sources` | Extension without top-level sprawl; `sources[].coverage` already exists (`report.py:829-837`) |
| C-004 | V2 | Age from `collected.end` against a declared limit; V1's `limit_seconds` is the ask delivery limit (`report.py:18-21`), and V3's 45 s assumes a cadence no one runs |
| C-005 | V1 | PR link null until a source is verified; V3 FR-16 names no source |
| C-006 | V1 | The worktree path is a sweep fact a person can use (`report.py:860`); a session id alone is opaque |
| X-001 | V1 | The sweep "recommends nothing"; V3 FR-24 adds new advice logic ahead of #727 |
| X-002 | MERGE: issue number only from `<login>/issue-<N>` (V2 pattern), labelled "from branch name" (V3's provenance concern) | Deterministic house naming; V3's ban leaves item 3 empty |
| X-003 | V1 | V3 C-6 makes (b) contentless; V1's "stable ids only" is testable and costs nothing |
| X-004 | MERGE: show `safety_net` under its true name, "ask relay: last complete ask scan" plus lapsed, and list watcher state as unavailable (V2) | `report.py:18-21` added the key for the dashboard; calling it watcher or sweep state would be invented |

### Variant 2 Advocate
#### Round 1 advocate statement: Variant 2 (sonnet, analyzer)

Date: 2026-12-03. Code claims checked: `sweep/models.py:226-252`, `sweep/report.py:905-927`. No `orca` command run.

## Position summary
V2 is the best base because it names the real question (may the observer read one sweep file) and marks every unproven fact UNVERIFIED instead of building on it. I defend its facts-only item 7, its blocked-items table and its failure handling, and I concede its summary/steps contradictions (see Concessions).

## Steelman
V1 (architect): its strongest argument is that one classifier gives one set of facts. It makes the fewest new keys by reusing the nine #409 dimensions already on `SessionRow` (`models.py:237-248`), it asks the owner a separate question about the new file source (U-001), and it adds a guard test that `adapter.py` gains no template. It is right that deriving steps and summary from existing data avoids inventing a new vocabulary, and right that the stable ids are the only two-way scaffolding worth having.

V3 (backend): its strongest argument is that a file contract between two processes needs integrity rules. Atomic replacement, size limit, duplicate-key and symlink rejection, last-good retention and "never mix publications" are real failure modes of a file hand-off that V1 and V2 leave open. Its per-field provenance (Orca, transcript, contract, git, fixture) directly serves the rule "never present synthetic fields as Orca fields", and its question-text export test (V-9) closes a leak V1 and V2 only mention.

## Strengths claimed
1. Root-cause framing: items 2-4 need facts that exist only on the sweep side; the real decision is "one file source", not a format (V2 section 1). The code agrees: rows carry `row_id` but no path, link, summary or steps (`report.py:838-857`).
2. Evidence discipline: V2 marks the row-to-worker join, any open verb and the PR link source UNVERIFIED and adds checks to settle them (V-8 to V-10), so no requirement stands on a guess.
3. Honest blocked table (section 5) with a fallback per item. It is the only variant that tells the owner what still waits, which is a stated success criterion in the seed brief.
4. Failure isolation: FR-9 shows "sweep data unavailable" and leaves Orca facts untouched. Orca-derived facts never depend on the sweep file.
5. Item 7 facts-only plus "watcher state" listed as unavailable follows the existing `UNAVAILABLE_FACTS` pattern (`view.py:134`) and the sweep skill "recommends nothing"; no new product logic.
6. Smallest viable requirement set (13 FR) that is still testable line by line.

## Weaknesses identified in others
1. V1 FR-7 reuses `safety_net.limit_seconds` as the staleness limit, but that value is `ASK_DELIVERY_LIMIT_S` (`report.py:922`), an ask-delivery limit, not a freshness limit for an observer. Wrong meaning borrowed.
2. V1 FR-6 joins on `session_id` while its own E12 says the id relation is UNVERIFIED; the requirement is written before the fact is known. (`models.py:228,236` shows two separate fields, `id` and `row_id`.)
3. V1 FR-2 puts all nine dimensions in JSON, which reverses the OQ-11 comment (`models.py:238`) with no owner question for that reversal.
4. V3 FR-3 `recommendation_text` and X-001 option b need a text generator; there is no source (sweep "recommends nothing"). The disclaimer "Suggestion only" does not remove the wrong-advice risk and V3 itself says advice "may look like permission".
5. V3 has 40 FR and an 8 MiB limit, a 45 s threshold and a 5 s skew rule with no evidence for any number; this is precision without data, and V3 FR-16 demands PR links with no named source.
6. V3 FR-13 forbids branch-name guessing yet the repo naming rule (`<login>/issue-<N>`) is a stated convention; it rejects the only available issue-link source.
7. V3 (b) "prepare for two-way" is in practice the same as V1/V2 (a) once C-6 forbids code, so it adds a label that can be misread as scope.

## Concessions
- V2 FR-4 adds a `summary` string while section 2.3 says no new sentences are written; the diff analysis is right. The summary must be deterministic from existing fields.
- V2 FR-6 `steps` has no defined source (V2 section 5 admits it). V1's derivation from `phase`/`lifecycle` is the only grounded source in the code.
- V2 has no integrity rules (atomic write, size cap, symlink) and no provenance per field; V3's are worth adopting in reduced form.
- V2 does not ask the owner the "may the observer read one file" question as a separate yes/no; V1's does.
- V2's "limit set at design time" for staleness defers a decision.

## Shared assumptions
- A-003 (someone runs the sweep often enough): QUALIFY. Unproven; accept only with a visible age label and a "stale" state, and record who runs the sweep as an open owner fact.
- A-004 (sweep scope covers the observer's sessions): QUALIFY. The JSON has `scope` and `window` keys (context note), so a mismatch can be shown; unmatched rows must print "unknown", never be merged.
- A-005 (JSON v1 plus keys gives report parity): REJECT as stated. Nine dimensions, links, steps and summaries are absent from the JSON today; parity is a claim to test by comparing report sections to keys, not an assumption.

## Per-point table
| Point | Preferred | Evidence |
|---|---|---|
| S-001 | MERGE: V2 size plus V3's atomic publish, regular-file only, last-good retention | V3 FR-27/32/40 are real file-handoff failures; V3's other 30 FR add numbers without evidence |
| S-002 | MERGE: V1 fact table with V2 root-cause lead | V1 table carries file:line status per fact; V2 explains why it matters |
| S-003 | MERGE: V2 four-letter package plus V1's separate file-source question | U-001 isolates the real rule change (Orca-only to Orca plus file) |
| C-001 | MERGE: sweep emits one deterministic `summary` built from class/rule/evidence | V1 avoids new prose; V2 key avoids the observer duplicating logic |
| C-002 | V1 source, V2/V3 shape: steps derived from `phase`/`lifecycle` as an ordered list with a closed state set including unknown | Only `phase`/`lifecycle` exist (`models.py:239-240`); V2 section 5 admits its own source is undefined |
| C-003 | V1 shape (flat keys plus one `dimensions` object) with a per-field source tag from V3 | `asks` precedent was flat additive keys (`models.py:249-251`); `observer_detail` nesting is not needed for compatibility |
| C-004 | MERGE: limit declared at design time on `observed_at`, last-good shown with a stale label (V3), not `ASK_DELIVERY_LIMIT_S` | `report.py:922` shows that limit is about ask delivery |
| C-005 | V2 (V1 same): PR link null until a source is verified | No PR source in `report.py:815-927`; V3 FR-16 names none |
| C-006 | V2 (V1 same): show copyable worktree path | A path is a sweep fact (`worktrees[].path`, `report.py:858`); V3 identifiers alone give the person nothing to act on |
| X-001 | V2: facts only, no advice text | Sweep recommends nothing; no recommendation source exists |
| X-002 | MERGE: issue link only on exact `<login>/issue-<N>` match, tagged "derived from branch name", else null | Repo naming rule makes it deterministic; V3's concern is met by the tag and null fallback |
| X-003 | V2/V1: stay read-only, keep stable ids only | #727 gates writing; V3 C-6 already forbids any code, so "prepare" adds nothing but wording risk |
| X-004 | MERGE: show `safety_net.last_scan_at` labelled "last sweep scan"; drop the `lapsed` flag; list watcher state as unavailable | `last_scan_at` is a sweep fact (`report.py:920`); `lapsed` rests on the ask-delivery limit, not watcher health |

### Variant 3 Advocate
#### Variant 3 backend advocate — round 1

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

## Round 2: Rebuttals

### Variant 1 Advocate
#### Round 2 rebuttal: Variant 1 (opus, architect)

Re-read 2026-12-03: `sweep/models.py:226-252`, `sweep/report.py:14-21`, `sweep/classify.py:824-829,920-946`, grep of `(phase|approval|freshness|admission|evidence_packet|tests_review)=` in `cli/sweep/`. No `orca` command run.

## Criticisms answered
1. **FR-7 staleness on `safety_net.limit_seconds` (adv 2).** CONCEDE, already in round 1. That limit is the 600 s ask delivery limit (`report.py:18-21`).
2. **FR-6 joins on `session_id` though E12 is UNVERIFIED (adv 2).** CONCEDE the name; COUNTER the substance. Orca rows already carry `row_id=orca:<dispatch>` (`classify.py:934`) and the observer carries `dispatch_id`, so the join needs no new key. V-2 still gates it on a live check.
3. **FR-2 reverses OQ-11 without an owner question (adv 2).** PARTLY CONCEDE. V1 named the reversal as a cost (V1 section 1, "Reverses OQ-11"), but did not ask it as its own lettered line. NEW EVIDENCE narrows it further: only four of the nine dimensions have a producer, `lifecycle`, `health`, `result` (`classify.py:935-937`) and `freshness` (`classify.py:969`). `phase`, `approval`, `admission`, `evidence_packet` and `tests_review` are never set. Exporting all nine would ship five keys that always read "unknown". Revised FR-2: export only the four that have a producer, and ask the owner "may these four become JSON keys (reverses OQ-11)?" as a separate line.
4. **FR-8 offers dimensions, not steps (adv 3).** CONCEDE. With `phase` never set, V1 has no step source. Only `lifecycle` (unknown/running/settled, `classify.py:824-829`) is real. Item 4 stays BLOCKED for named steps; show `lifecycle` as one coarse state until a producer exists.
5. **Branch hint is not an association; repository identity undefined (adv 3).** PARTLY CONCEDE, with new evidence that makes it worse than adv 3 said. CLAUDE.md records that 25 worktrees made before 2026-11-26 still report the Orca project id `github:superclaude-org/superclaude_framework`. An issue URL built from Orca's project id would point at the forbidden upstream. COUNTER on the number: `<login>/issue-<N>` is the house rule, so the number is a deterministic fact. Merge: show "issue N (from branch name)"; build a URL only with the repository fixed to `IronbellyOrg/IronClaude` from the origin remote, never from Orca's project id.
6. **Failure handling covers only age (adv 3).** CONCEDE. Adopt V3 atomic publish, regular file only, a size limit, and V2's failed read shows "sweep data unavailable" with Orca facts untouched. Keep V1's objection to V3 FR-9: a duplicate dispatch id is already a per-row note (`classify.py:944-945`), not a reason to blank the screen.
7. **Option b is framed as building action machinery (adv 3).** CONCEDE the framing; V3 C-6 forbids code. The outcome is the same (read-only, no new action code), so the dispute is only the label. Use one shared wording: "read-only in this issue; #727 decides writing".

## Updated view of the others
- **V2** is still the best decision page (blocked table, failed-read rule). Its X-004 round 1 line, labelling `last_scan_at` "last sweep scan", is wrong: it is the ask relay's scan (`report.py:18-21`).
- **V3** has the right integrity block and the right repository-identity worry. Its X-001 suggestion text still has no producer; the sweep "recommends nothing". Its C-002 step contract is a sound shape with no source, so it cannot be the whole answer.

## Remaining HIGH-risk gaps
- **Upstream link leak** (item 5 above): nobody named that Orca's stored project id can be the upstream repo. Any link or repo label must come from the origin remote. HIGH: a wrong link sends a person to a repo the project may not touch.
- **Who runs the sweep (A-003)** is covered by all three, but still has no owner. Without it, every new fact shows stale.

| Point | Final position | Still contested? |
|---|---|---|
| S-001 | MERGE: V2-sized page plus V3 integrity subset (atomic publish, regular file, size limit, failed read = unavailable), no whole-snapshot invalidation | No (adv 3 wants more of V3) |
| S-002 | V1 | No |
| S-003 | MERGE: V2 package line plus V1 separate lines for "read one file" and "four dimensions as JSON keys" | No |
| C-001 | MERGE: sweep writes one deterministic `summary` from `class`, `rule`, `evidence`; no free text | No |
| C-002 | MERGE: V3 step shape, filled only from a named producer; until then show `lifecycle` only (`phase` is never set) | Yes (adv 2 relies on `phase`; adv 3 wants V3 now) |
| C-003 | MERGE: one namespaced per-row object, top-level `sources` kept, per-field source tag | Yes (adv 2 prefers flat keys) |
| C-004 | MERGE: age of `collected.end` against a limit set from the real sweep cadence; last-good shown as stale (V3) | No |
| C-005 | V1/V2: PR link null until a source is verified | No |
| C-006 | MERGE: copyable worktree path plus the dispatch id | No |
| X-001 | V1/V2: facts only, no advice text | Yes (adv 3) |
| X-002 | MERGE: issue number from `<login>/issue-<N>`, labelled "from branch name"; URL only with repo from origin remote, never Orca project id | Yes (adv 3) |
| X-003 | MERGE: read-only in this issue, stable ids only, #727 decides writing | No |
| X-004 | MERGE: show `safety_net` as "ask relay: last complete scan" plus lapsed; watcher state listed unavailable | Yes (adv 2 and 3 label it "last sweep scan") |

### Variant 2 Advocate
#### Round 2 rebuttal: Variant 2 (sonnet, analyzer)

Checked 2026-12-03: grep of `(phase|approval|admission|evidence_packet|tests_review|freshness|health|result|lifecycle)=` in `src/superclaude/cli/sweep/` hits only `classify.py:935-937` (lifecycle, health, result) and `classify.py:969` (freshness). Advocate 1's "four of nine" claim is true. No `orca` command run.

## Criticisms answered
1. **FR-4 `summary` contradicts "no new sentence" (adv 1, 3).** CONCEDE. The sweep may write one deterministic string built only from `class`, `rule` and `evidence`; no free text, no advice.
2. **FR-6 `steps` has no producer (adv 1, 3).** CONCEDE, and it is worse than I said in round 1. I proposed V1's `phase`/`lifecycle` as the source; `phase` is never set, so only `lifecycle` exists. Item 4 stays BLOCKED; show `lifecycle` as one coarse state. V3's step shape is the right target once a producer exists, but it cannot be adopted as if it were filled.
3. **No integrity rules, no provenance (adv 1, 3).** CONCEDE. Adopt the V3 subset: atomic publish, regular file only, size limit, last-good retained and labelled stale. COUNTER V3 FR-9: one duplicate id is a per-row note (`classify.py:944-945`), so it must not blank the screen. Keep my FR-9 (failed read = "sweep data unavailable", Orca facts untouched).
4. **Missing separate "read one file" question (adv 1).** CONCEDE. Ask it as its own line, plus a second line for exporting the four filled dimensions (reverses OQ-11).
5. **Staleness "set at design time" defers a decision (adv 3).** CONCEDE in part. Set it from the real sweep cadence (age of `collected.end`) and show the age. Never borrow `limit_seconds` (the 600 s ask limit) and never copy V3's unevidenced 45 s.
6. **X-004: I wanted nothing shown; adv 1 wants `safety_net` shown.** PARTLY CONCEDE. Showing `last_scan_at` is fine only under its true name, "ask relay: last complete scan". My round 1 label "last sweep scan" was wrong (`report.py:18-21`). Drop `lapsed`'s watcher meaning; list watcher state as unavailable.
7. **X-002: adv 3 wants no branch-derived link.** COUNTER with adv 1's new evidence. The number from `<login>/issue-<N>` is deterministic, so show "issue N (from branch name)". The URL repo comes only from the `origin` remote (`IronbellyOrg/IronClaude`), never Orca's project id, which is the upstream repo for 25 older worktrees (project CLAUDE.md). I missed this; it is the strongest correction to my text.
8. **X-001: adv 3 wants suggestion text.** HOLD. No producer exists and the sweep recommends nothing; a "Suggestion only" label does not make wrong advice safe.

## Updated view of the others
- **V1** is right on evidence table, summary source and the repo-from-origin rule; wrong on `safety_net` naming and `phase`, which it conceded.
- **V3** is right on integrity and privacy (question text out of exports); wrong on 40 FR, invented numbers and the ban on branch numbers.

## HIGH-risk gaps nobody covered
- **Whole-sweep join uses `row_id` (`orca:<dispatch>`) against the observer's `dispatch_id`**: all three agree it is UNVERIFIED, yet no check says what happens when it fails. Required: unmatched rows print "unknown" and are never merged (V-8 stays a release gate).
- **Item 4 and 7 deliver almost nothing now** (one real step source, no advice source). The owner page must say so up front, or the owner approves a feature that ships mostly "unknown".

| Point | Final position | Still contested? |
|---|---|---|
| S-001 | MERGE: V2 size plus V3 integrity subset, no whole-snapshot invalidation | Yes (adv 3 wants more V3) |
| S-002 | V1 | No |
| S-003 | MERGE: V2 package line plus V1 separate lines for "read one file" and "export four dimensions" | No |
| C-001 | MERGE: one deterministic `summary` from class, rule, evidence | Yes (adv 3 wants a detail-object text) |
| C-002 | MERGE: V3 step shape later; now only `lifecycle`, item 4 BLOCKED | Yes (adv 3 wants V3 now) |
| C-003 | MERGE: flat additive keys, per-field source tag; no nesting needed | Yes (adv 1 and 3 want a namespace) |
| C-004 | MERGE: age of `collected.end` against a cadence-based limit, last-good shown stale | No |
| C-005 | V2 (PR link null until a source is verified) | No |
| C-006 | MERGE: copyable worktree path plus dispatch id | No |
| X-001 | V2 (facts only) | Yes (adv 3) |
| X-002 | MERGE: number from branch, labelled; URL repo from origin only | Yes (adv 3) |
| X-003 | V2 (read-only, stable ids only; #727 decides writing) | No |
| X-004 | MERGE: show "ask relay: last complete scan", watcher state unavailable | No |

### Variant 3 Advocate
#### Variant 3 backend advocate — round 2 rebuttal

## Criticisms answered
1. **Too many requirements; invented limits (both advocates). CONCEDE.** Replace forty owner-facing requirements with a short decision page and grouped checks. Withdraw 8 MiB, 45 seconds and five seconds as defaults: choose bounded input and clock/freshness rules from fixtures and actual publishing cadence. Keep privacy, provenance and integrity, not arbitrary precision.
2. **One duplicate row blanks the dashboard (both). CONCEDE the failure scope.** Replace V3 FR-9 with quarantine of every row sharing the ambiguous identity; show unknown for those joins and retain unrelated rows and Orca facts. Duplicate JSON object keys are different: their interpretation is ambiguous, so reject that publication. Atomic installation means one coherent publication, not requiring every optional detail to be valid.
3. **PR links have no producer (both). CONCEDE the missing source; COUNTER the reading of FR-16.** It specifies the shape of a supplied link, not a populated PR link. Require null/unknown until a verified producer exists; then validate repository, number and URL consistently (FR-16–FR-18).
4. **Branch-name prohibition loses the only issue hint (both). PARTLY CONCEDE.** Accept an exact house-pattern number labelled “from branch name”; it is not a verified issue association or proof that the issue exists. Accept a derived navigation URL only with repository identity verified from origin, never Orca's stored project id. Advocate 1's upstream warning strengthens, rather than defeats, V3's repository-identity concern.
5. **Suggestions lack a source, can mislead and anticipate #727 (both). CONCEDE for this release.** FR-24 proposed new template logic, not an existing feed; absence of a producer alone does not make such logic impossible, but its cost and safety review are outside this smallest release. Withdraw recommendation text and its key; choose facts only. A disclaimer is insufficient.
6. **“Prepare for two-way” is contentless/scope creep (both). CONCEDE the misleading choice.** V3 C-6 already forbids the machinery they fear. Use one boundary: read-only here, stable identities already needed for display, #727 decides writes. Withdraw V3's unfair suggestion that their option a means permanently read-only.
7. **Named steps still lack a source (both round 2). CONCEDE.** Retain FR-19–FR-23 only as the later contract target; do not claim an implemented step list. The supplied code facts establish that phase is always unknown and lifecycle is populated. Show lifecycle as a coarse state, not invented steps; item 4 remains BLOCKED, and success never establishes approval.
8. **Identifier-only navigation is unusable; summary text need not be free prose (both). CONCEDE navigation; CLARIFY summary.** Add a verified copyable worktree path beside dispatch identity. FR-15 already permits deterministic summaries: producer-owned text from class/rule/evidence agrees with both revised positions; its namespace is the remaining difference.
9. **Evidence register and scan wording are weaker/wrong. CONCEDE.** Adopt V1's per-claim VERIFIED/UNVERIFIED table and V2's root-cause/blocked-source framing. Correct my round-1 “last sweep scan”: last_scan_at is the ask relay's completed scan, and limit_seconds is the 600-second ask-delivery limit. Show lapsed only as an ask-delivery warning, never snapshot freshness or watcher health.

## Updated assessment and remaining safeguards
- **V1** now has the strongest evidence discipline and correctly separates source permission from format. Its corrected join reuses row_id = orca:<dispatch>; no new session_id is needed. Its four-produced-dimensions proposal still needs the explicit OQ-11 owner question, not silent export of nine dimensions.
- **V2** remains the best owner page and failure fallback. Its corrected lifecycle-only answer is honest; flat versus namespaced additions remains a real disagreement, not a compatibility necessity. Neither variant's shorter checklist should lose V3 FR-36–FR-39: allow-listed exports, question-body exclusion, safe terminal display and marker-leak checks.
- **A-003/A-004/A-005 remain release qualifications:** identify publisher/path/cadence, verify project/Run coverage and join behavior, and inventory report-to-JSON parity. Unmatched or ambiguous joins show unknown; malformed reads leave Orca facts intact and retain only visibly stale, correctly scoped last-good data. Owner approval must explicitly acknowledge blocked steps/PR links and absent advice/watcher sources.
- **Additional HIGH-risk gap nobody explicitly covered:** checking “regular file, not symlink” before opening permits replacement between the check and read. Require validation of the actually opened file and bounded reads from that same handle; a path-only check does not fulfill FR-40. This is a contract gap, not a claim of a verified existing exploit.
- No Orca command or runtime capability test was run; the task-supplied code facts are accepted, not presented as new runtime evidence.

| Point | Final position | Still contested? |
|---|---|---|
| S-001 | MERGE: V2-sized page, grouped V3 integrity/privacy checks; quarantine ambiguous rows, reject ambiguous JSON | Yes: retain more safety checks than advocates 1/2's minimal subset |
| S-002 | V1 | No |
| S-003 | MERGE: V2 answer bundle plus independent file-source and four-dimension/OQ-11 questions | No |
| C-001 | MERGE: producer-owned deterministic class/rule/evidence summary, inside the detail namespace | Yes: placement only, not free prose |
| C-002 | MERGE: lifecycle only now, named steps BLOCKED; V3 step contract only after a verified producer | No: withdraw my round-1 immediate V3 preference |
| C-003 | V3 | Yes: advocate 2 prefers flat keys; retain field provenance and existing top-level sources |
| C-004 | MERGE: collection-end age against verified cadence, visibly stale last-good data, explicit clock/reset handling | No on freshness; clock/reset checks must remain |
| C-005 | MERGE: V1/V2 verified-producer gate and null fallback; V3 validation for supplied links | No |
| C-006 | MERGE: verified copyable worktree path plus dispatch identity, no invented opener | No |
| X-001 | V2 | No: withdraw suggestions for this release |
| X-002 | MERGE: labelled branch-derived number/navigation URL; repository from verified origin, not Orca; never call it a verified association | No if the derived-versus-verified distinction is explicit |
| X-003 | MERGE: read-only here, display identities only, no speculative action code; #727 gates writing | No |
| X-004 | MERGE: ask relay's last complete scan and correctly labelled delivery-lapsed flag; watcher unavailable | Only delivery-lapsed inclusion: advocate 2 omits it; no dispute about watcher meaning |

## Round 2.5: Invariant Probe
Full table in `invariant-probe.md` (fault-finder, sonnet). 19 findings: 3 ADDRESSED, 16 UNADDRESSED. UNADDRESSED HIGH: INV-001 (the sweep writes no JSON file; JSON goes to stdout, `sweep/commands.py:155-209,317-320`, verified by the orchestrator), INV-006 (strings read from the file need the observer sanitizer), INV-016 (the observer has no source for the `origin` repository, so a URL could fall back to Orca's project id). MEDIUM 11, LOW 2.

## Scoring Matrix
Winner = the final position that carries the point after round 2 (a MERGE names the parts kept). Confidence follows the agreement rules of the protocol.

| Diff Point | Winner | Confidence | Evidence Summary |
|---|---|---|---|
| S-001 | MERGE: V2-sized page plus V3 integrity subset | 85% | All three advocates; V3 conceded 40 requirements and invented limits |
| S-002 | V1 | 90% | E-table with file:line and VERIFIED or UNVERIFIED adopted by all three |
| S-003 | MERGE: V2 package line plus V1 separate questions | 90% | All three final tables |
| C-001 | MERGE: one deterministic string from class, rule, evidence | 80% | V2 conceded FR-4; V3 differs only in placement |
| C-002 | MERGE: lifecycle only now, steps BLOCKED, V3 shape later | 95% | `phase` never set (verified); V1, V2, V3 all conceded |
| C-003 | V3 and V1: one namespaced object with per-field source tag | 65% | 2 of 3; V2 prefers flat keys |
| C-004 | MERGE: age of `collected.end` against a cadence-based limit, last-good stale | 90% | `limit_seconds` is the 600 s ask limit (verified) |
| C-005 | V1 and V2: PR link null until a source is verified | 90% | No PR source in `report.py:815-927`; V3 conceded |
| C-006 | MERGE: copyable worktree path plus dispatch id | 95% | All three |
| X-001 | V2 and V1: facts only, no advice text | 95% | V3 withdrew its suggestion text |
| X-002 | MERGE: issue number labelled "from branch name"; URL repo from origin only | 85% | All three after V1's upstream-repository evidence |
| X-003 | V1 and V2: read-only in this issue, stable ids only | 90% | V3 conceded the label dispute |
| X-004 | MERGE: "ask relay: last complete scan" plus lapsed as ask-delivery warning; watcher unavailable | 70% | V2 would drop `lapsed` |
| A-003 | QUALIFY | 70% | V1 and V2 QUALIFY, V3 REJECT; all say the runner must be named |
| A-004 | QUALIFY | 90% | All three |
| A-005 | REJECT | 95% | All three: report-to-JSON parity is unproven |

## Convergence Assessment
- Points resolved: 16 of 16 (S 3, C 6, X 4, promoted A 3). Majority or unanimous on every point; points where one advocate still differs: C-003, X-004, A-003.
- Alignment: 100% of diff points; threshold 75%. After round 1 the per-point tables already showed a 2-of-3 lean on most points; round 2 corrected three facts (`safety_net`, `phase`, the repository source), moved V3 off its suggestion text, step list and read-only label, and produced the final positions above. Round 1 counts were not tallied point by point.
- Taxonomy coverage: L1 (S-002, S-003, C-006), L2 (S-001, C-001, C-003, C-005, X-001, X-002, X-003, A-005) and L3 (C-002, C-004, X-004, A-003, A-004) all covered; no forced round needed.
- Invariant gate: BLOCKED. 3 HIGH UNADDRESSED invariants (INV-001, INV-006, INV-016) block a convergence declaration at depth standard (no third round). Action taken: the three are carried into the refactoring plan as prerequisites and requirements (Changes 1, 7, 8) and listed in the return contract as `unaddressed_invariants`; status is partial, not success.
- Status: BLOCKED_BY_INVARIANTS (raw agreement 100%).
- Unresolved points: none by vote; C-003, X-004 and A-003 keep a dissent noted in the scoring matrix.
