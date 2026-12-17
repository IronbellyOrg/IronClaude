# Score pass 1: variants A, B, C (30-criterion binary rubric)

Order evaluated: A, B, C. Scored as written. Source files read only to spot-check facts.
Spot-checks run against live source (all passed unless noted):
- A: `commands.py:61` prints one JSON summary; `harness.py:453` "report its output, nothing else"; `WORKER-CONTRACT.md:126,131,141`; `captured-worker-show-1.json:169` title; `probes.py:2066-2069` reads `Path.home()`; `report.py:970-998` asks list; `harness.py:164` HOME.
- B: `store.py:75-82` `needs_relay`, `:185-199` `finish_relay`; `test_worker_contract.py:310-311`; `harness.py:362` `"[ASK-RELAY]" in screen`; `test_terminal_asks_real.py:356-362` 90 s sleep comment; `test_harness.py:315` `relay_count`.
- C: `sc-auggie-review-protocol/SKILL.md:341-350` (offer, sign-off, no marker); `sc-brainstorm-protocol/SKILL.md:130-135`; `sweep/asks.py:4-10` three shapes; `timing.py:185-202` loose match.

## Completeness

| Criterion | Variant A | Evidence A | Variant B | Evidence B | Variant C | Evidence C |
|---|---|---|---|---|---|---|
| C1 All five open questions + success criteria | MET | D1-D5 answer the five questions; C4 push made structural, R6 | NOT MET | D1-D5 answer all five, but R6 keeps the model-printed `[PUSH-SEEN]` for C4, so the "no dependence on model wording" criterion is not met | MET | D1-D5; R3 "Preserve C4's separate Dispatch push observation... from its received question message" |
| C2 Edge cases, failure scenarios | MET | R1 AC replayed batch, escaped body; U-2 "stop U3 and report" | MET | R1 AC id `#01` vs `#0`; "A row without a title is never skipped" | MET | R2 "negative duration, 600 seconds plus a fraction, missing time" |
| C3 Dependencies, prerequisites, order | MET | D5 "U3 lands after U1"; pre-U3 read of R10 evidence | MET | R9 "Gate first"; "U3 ... after the gate" | MET | D5 order 1-3; "title-source gate"; reruns after each unit |
| C4 Testable acceptance | MET | Every R1-R17 ends with an "AC:" line | MET | Every R1-R11 has "AC:", e.g. R3 `grep -n relay_count tests/` empty | MET | Each R has "Acceptance:" plus per-case table with free guards |
| C5 Out of scope | MET | Section 5 "Out of scope" lists option B, L5 leg, new probe | MET | Section 6 "Out of scope" lists relay.py, free-text detection | MET | Last section: "No arbitrary free-text ask detection... no new notification channel" |

## Correctness

| Criterion | Variant A | Evidence A | Variant B | Evidence B | Variant C | Evidence C |
|---|---|---|---|---|---|---|
| K1 No factual errors (>=2 cited claims checked per variant) | MET | Checked `commands.py:61`, `harness.py:453`, `:164`, `probes.py:2066`, fixture `:169`: all match | MET | Checked `store.py:75-82`, `:185-199`, `harness.py:362`, `test_worker_contract.py:310`: all match | MET | Checked auggie-review `:341-350`, brainstorm `:130-135`, `asks.py:4-10`, `timing.py:185`: all match |
| K2 Feasible approaches | MET | R14 shared constant; R16 reuses `single_run`; no new probe | MET | Reads existing `worker-show` title; no allow-list change | MET | D3 non-Dispatch title gate is conditional; blocks rather than invents a field |
| K3 Consistent terminology | MET | "relay message", "witness", "test_asks" used throughout | MET | "arrival", "witness", "case (a)/(b)/(c)" used consistently | MET | "received message", "synthetic", "[IC-PAID]" used consistently |
| K4 No internal contradictions | MET | Out of scope "any WC-20 or S14 text change in U1" matches R17 in U3 | MET | D3 "relay.py NOT changed" matches section 6 out of scope | MET | D2 busy-claim limits match C5 table row and R5 |
| K5 Claims supported | MET | D1 reasons cite `commands.py:61`, `harness.py:453`, `timing.py:306-350` | MET | D1 reasons cite `commands.py:61`, `WORKER-CONTRACT.md:151` | MET | D1 reason cites `R:125-169`, `H:419-426`, `H:451-454` |

## Structure

| Criterion | Variant A | Evidence A | Variant B | Evidence B | Variant C | Evidence C |
|---|---|---|---|---|---|---|
| S1 Logical ordering | MET | Decisions (1), requirements (2), split (3), risks (4) | MET | Decisions (1), requirements (2), dead code (3), split (4) | MET | Outcome, source key, decisions, requirements, cases, work |
| S2 Consistent hierarchy | MET | `##` sections, `###` D1-D5, `###` U1-U3 | MET | `##` sections, `###` D1-D5 | MET | `##` sections, `###` D1-D5, `###` R1-R8 |
| S3 Separation of concerns | MET | Risks (4), out of scope (5), unverified (6) are separate | MET | Risks (5), out of scope (6), not verified (7) are separate | MET | Decisions apart from requirements apart from case table |
| S4 Navigation aids (TOC, cross-references, index) | MET | Cross-refs "R11", "(see UNVERIFIED U-1)", "U-2" | MET | Cross-refs "R9", "V1", "section 3" | MET | "Source key" table indexes all file keys; "D3's gate" |
| S5 Numbered requirements with acceptance | MET | R1-R17, each with "AC:" | MET | R1-R11, each with "AC:" | MET | R1-R8, each with "Changes:" and "Acceptance:" |

## Clarity

| Criterion | Variant A | Evidence A | Variant B | Evidence B | Variant C | Evidence C |
|---|---|---|---|---|---|---|
| L1 Unambiguous language | MET | R14 gives exact regex; R15 exact JSON key `test_asks` | NOT MET | R9 "exact spot to be found from today's `origin/integration`" leaves the file open | MET | D3 "exact, case-sensitive prefix `[IC-PAID] `" |
| L2 Concrete (actions, files, tests) | MET | R11 "`tests/skills/test_turn_end_marker.py`" with phrase regex | MET | R7 deletes named helpers at `timing.py:46-78`; R11 names new test | MET | R2 "600 seconds boundary fixture"; per-case free-guard table |
| L3 Section purpose clear | MET | Section 3 "Work split, free tests and paid reruns" | MET | Section 3 "Dead code and text: deleted or kept" | MET | "Per-case acceptance and adversarial checks" |
| L4 Acronyms and domain terms defined | NOT MET | No evidence found. Searched sections 1-6: "AC", "WC-20", "S14", "L5" never defined | NOT MET | No evidence found. Searched sections 1-7: "AC", "WC-20", "S14" never defined | MET | "Source key" table defines every short key (H, T, P...); "Acceptance:" spelled out |
| L5 Actionable next steps, decision points | MET | "if the title does not start... stop U3 and report (U-2)" | MET | R9 "If the gate fails, U3 stops and goes back to design" | MET | "Landable work and paid reruns" items 1-6 |

## Risk Coverage

| Criterion | Variant A | Evidence A | Variant B | Evidence B | Variant C | Evidence C |
|---|---|---|---|---|---|---|
| R1 >=3 risks with probability and impact | NOT MET | No evidence found. Searched section 4: six risks, none rated for probability or impact | NOT MET | No evidence found. Searched section 5: five risks, none rated | NOT MET | No evidence found. Searched final risks section: no probability or impact ratings |
| R2 Mitigation for each risk | NOT MET | Last risk "rerun costs real money and C5 depends on the five-minute tick" has no mitigation | MET | Each risk pairs a response, e.g. title rewrite "fails safe... R9 gate catches it" | MET | Each item has an action, e.g. "Capture before coding"; "blocks title-unit completion" |
| R3 Failure modes and recovery | MET | "fails loud, never a false pass"; "falls back to the ledger" | MET | "fails with 'no arrival' and the ledger shows the message was sent" | MET | "Missing identity means unverified evidence, never a pass"; stopped case "is an open blocker" |
| R4 External dependencies and failure | MET | U-1 envelope shape, U-2 Orca title survival, PR 1151/1178 | MET | V2 Orca title; "Orca or Claude Code rewrites the title" | MET | "title persistence after session startup/renaming"; envelope schema drift |
| R5 Monitoring or validation mechanism | MET | R10 saves `worker-list`/`worker-show` evidence; R11 guard test | MET | R9 gate reads live `worker-show` title during U1 rerun | MET | "Preserve per-case timestamps, transport ids, received bodies, ledger receipts" |

## Invariant and Edge Case Coverage

| Criterion | Variant A | Evidence A | Variant B | Evidence B | Variant C | Evidence C |
|---|---|---|---|---|---|---|
| E1 Collection boundaries (empty, single, replay) | MET | R3 AC "same id replayed twice passes"; R1 "one message per message id" | MET | R4 AC two-message batch; R1 AC id `#0` vs `#01` | MET | R1 "Replay of the same transport message counts once"; R8 "No paid case may pass with an empty ask list" |
| E2 State interactions across component boundaries | MET | D3 Run-scoped token links harness title, sweep and `relay.single_run` | MET | D3 relay unchanged because C4's prefixed terminal must still be relayed | MET | R7 title exclusion must not turn a pending ledger row into `reply_observed` |
| E3 Guard-condition gaps | MET | R15 same title on a transcript-only row stays in `asks`; R1 no-line result yields nothing | MET | R9 AC "a row with no title is not skipped"; mid-string prefix not skipped | MET | R7 "missing/null/non-string titles, conflicting handles, ambiguous joins" |
| E4 Count divergence (off-by-one, inclusive/exclusive) | MET | R3 distinct message ids vs one ledger send; "at most DELIVERY_LIMIT_S" | MET | D2 inbox count overcounts replays, so "once" moves to the ledger | MET | R2 "0 <= seconds <= 600"; "count unique ask ids rather than messages" |
| E5 Feature-combination effects | MET | D3 plain prefix skip "would hide the suite's own C4 ask from itself" | MET | D5 U1 ships the prefix line, U3 reuses it, U2 independent | MET | R8 "must fail if the title filter accidentally removes C1/C2 fixtures" |

## Dimension subtotals

| Dimension | Variant A | Variant B | Variant C |
|---|---|---|---|
| Completeness | 5/5 | 4/5 | 5/5 |
| Correctness | 5/5 | 5/5 | 5/5 |
| Structure | 5/5 | 5/5 | 5/5 |
| Clarity | 4/5 | 3/5 | 5/5 |
| Risk Coverage | 3/5 | 4/5 | 4/5 |
| Invariant and Edge Case Coverage | 5/5 | 5/5 | 5/5 |
| **Total** | **27/30** | **26/30** | **29/30** |
