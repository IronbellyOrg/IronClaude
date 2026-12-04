# Score pass 2 (reverse order C, B, A): issue 1142 requirement specs

Method: each variant scored as written against the seed brief (five open questions plus success criteria). Spot-checks against live source:
- A: `harness.py:164` HOME, `relay.py:118-122` `single_run`, `asks.py:31` MARKER, `report.py:970-998`, and its six seed-list lines (`coordinator.md:43`, `submodule.md:48`, `commit-step.md:98`, `report-template.md:171`, and others) all matched.
- B: `store.py:75-82`, `store.py:185-199`, `probes.py:74`, `probes.py:1456`, `probes.py:2066-2069` and `test_worker_contract.py:310-311` matched. B's regex claim "11 lines in 7 files" did not reproduce: the same pattern gives 13 lines in 9 files, and the skill hits B lists omit `launch-prompt.md:35` and `claim.md:201`.
- C: `timing.py:185-202`, `harness.py:526-533`, `commands.py:61`, brainstorm `SKILL.md:130-135` and auggie-review `SKILL.md:341-350` matched.

## Completeness

| Criterion | Variant A | Evidence A | Variant B | Evidence B | Variant C | Evidence C |
|---|---|---|---|---|---|---|
| C1 All brief requirements | MET | D1-D5 answer all five questions; R9 replaces the old pin | MET | D1-D5 answer all five; R9 replaces both pins; R8 states the claim | MET | D1-D5; R3 "Replace F's obsolete mailbox-only-fails fixture and brief pin" |
| C2 Edge cases, failures | MET | Risks: "Escaped JSON in tool results... fails loud, never a false pass" | MET | Risks: "If the model stops looping, the case fails with 'no arrival'" | MET | R1 "Reject matching substrings in prompts... failed checks and malformed envelopes" |
| C3 Dependencies, gates | MET | "Before U3 starts, read the C4 worker-show evidence"; U3 after U1 | MET | R9 "Gate first: show one live case"; section 4 order U1, U2, U3 | MET | D3 "release gate"; D5 order; "Capture ... before implementation" |
| C4 Testable acceptance | MET | Every R1-R17 carries an "AC:" line | MET | Every R1-R11 carries an "AC:" line | MET | Every R1-R8 carries an "Acceptance:" paragraph |
| C5 Out of scope | MET | "## 5. Out of scope" | MET | "## 6. Out of scope" | MET | "No arbitrary free-text ask detection... budget relaxation" bullet |

## Correctness

| Criterion | Variant A | Evidence A | Variant B | Evidence B | Variant C | Evidence C |
|---|---|---|---|---|---|---|
| K1 No factual errors | MET | Spot-checked citations and seed list lines all matched | NOT MET | "matches 11 lines in 7 files"; live regex gives 13 lines in 9 files; misses launch-prompt.md:35 | MET | Spot-checked T, H, RC, B, V citations all matched |
| K2 Feasible | MET | R14 prefix regex with Run id; no new probe, allow-list kept | MET | R9 uses `worker-show` title, "`relay.py` has no diff" | MET | D3 gate; "harness-only inclusion token" without new probe |
| K3 Consistent terms | MET | "mailbox", "relay message", "Dispatch row" used the same way throughout | MET | "relay line", "inbox arrival", `mailbox_arrival` name; same concept throughout | MET | "validated received body", "coordinator-side mailbox" throughout |
| K4 No contradictions | NOT MET | D1 "No product code changes" and D3 "no test-only switch in product code" vs R16 `relay.py`, R17 contract | MET | D2 "contract unchanged" matches R9 "relay.py has no diff" and section 6 | MET | D2 "No production carve-out" matches R3 "adds only the test limitation" |
| K5 Evidence or rationale | MET | Each decision has "Reasons:" with file:line | MET | D1 "Reasons:" list; D3 gives rationale per source | MET | Each D has "Reason:" line |

## Structure

| Criterion | Variant A | Evidence A | Variant B | Evidence B | Variant C | Evidence C |
|---|---|---|---|---|---|---|
| S1 Logical order | MET | Decisions, requirements, work split, risks, scope, unverified | MET | Decisions, requirements, dead-code table, work split, risks | MET | Source key, decisions, requirements, per-case table, work, risks |
| S2 Consistent hierarchy | MET | "### U1/U2/U3" groups requirements under "## 2" | MET | "### D1-D5" under section 1; R-items as bold entries | MET | "### D1-D5", "### R1-R8" under "##" headings |
| S3 Separation of concerns | MET | Requirements, work split and risks in separate sections | MET | Section 3 dead-code table apart from requirements | MET | "Per-case acceptance" separate from requirements |
| S4 Navigation aids | MET | "(see UNVERIFIED U-1)"; unit table lists files and tests | MET | "(see section 3)"; "the gate in R9"; V1-V5 labels | MET | "Source key" table; "Changes: T, F." on every R |
| S5 Spec conventions | MET | R1-R17 each with "AC:" | MET | R1-R11 each with "AC:" | MET | R1-R8 each with "Acceptance:" |

## Clarity

| Criterion | Variant A | Evidence A | Variant B | Evidence B | Variant C | Evidence C |
|---|---|---|---|---|---|---|
| L1 Unambiguous | MET | "Decision:" statements; fallback conditions defined (R3) | MET | Firm "is deleted", "is NOT changed"; fallbacks defined | MET | "Use...", "Do not...", exact prefix `[IC-PAID] ` |
| L2 Concrete | MET | R14 regex; R11 phrase set; named test file | MET | R4 `mailbox_text` signature; the D4 regex | MET | R2 `0 <= seconds <= 600`; named fixtures |
| L3 Section purpose | MET | "## 3. Work split, free tests and paid reruns" | MET | "## 3. Dead code and text: deleted or kept" | MET | "## Landable work and paid reruns" |
| L4 Terms defined | MET | "Dispatch row (`row_id` starting `orca:`)"; "system leg of S14" defined | NOT MET | No evidence found: WC-20, Dispatch, Run used undefined (D1-D3, section 6) | NOT MET | No evidence found: S14, WC-20, Dispatch undefined (D2, D3, R4) |
| L5 Next steps, decisions | MET | "If the title does not start... stop U3 and report (U-2)" | MET | R9 "If the gate fails, U3 stops and goes back to design" | MET | "Landable work" steps 1-6; D3 gate |

## Risk Coverage

| Criterion | Variant A | Evidence A | Variant B | Evidence B | Variant C | Evidence C |
|---|---|---|---|---|---|---|
| R1 3+ risks with probability and impact | NOT MET | No evidence found: section 4 Risks lists risks, gives no probability | NOT MET | No evidence found: section 5 Risks gives impact, no probability | NOT MET | No evidence found: "Risks, exclusions and unverified claims" gives no probability |
| R2 Mitigation for each risk | NOT MET | Last risk "The rerun costs real money and C5 depends on... tick" has no mitigation | MET | Five risks, each with a handler (R9 gate; "read fresh"; fixture-written R1) | MET | Each UNVERIFIED item has a gate; "Keep its margin-based claim" |
| R3 Failure modes, recovery | MET | R3 "falls back to the ledger"; "stop U3 and report" | MET | "If the gate fails, U3 stops"; "fails with 'no arrival'" | MET | "title unit is blocked"; "A stopped/skipped case is an open blocker" |
| R4 External dependencies | MET | U-2 "text given to `terminal create --title` survives"; PR 1151 and PR 1178 | MET | "If Orca or Claude Code rewrites the title, U3 skips nothing" | MET | UNVERIFIED title persistence; "report schema mismatch separately" |
| R5 Monitoring, validation | MET | R10 saves worker-list and worker-show evidence | MET | R9 gate: read live `worker-show` title; guard test per file | MET | "Preserve per-case timestamps, transport ids"; R5 stub test |

## Invariant and Edge Case Coverage

| Criterion | Variant A | Evidence A | Variant B | Evidence B | Variant C | Evidence C |
|---|---|---|---|---|---|---|
| E1 Collection boundaries | MET | R1 AC "a replayed batch (same message twice)... one message" | MET | R1 AC `ask1:s:rec:u#0` vs `#01`; two-message batch (R4) | MET | R1 "Replay of the same transport message counts once"; "empty ask list" |
| E2 Cross-boundary state | MET | R15 "Run id equals the title's Run id" links title and relay Run | MET | R2 ties ledger `receipt` and inbox arrival; isolated HOME vs sweep | MET | R4 "ledger-only success and a body-only success both fail" |
| E3 Guard-condition gaps | MET | R14 "`paid-test:` typed alone does not" match | MET | "A row without a `worker-show`... is never skipped" | MET | R7 "missing/null/non-string titles"; C0 summary keys on failure |
| E4 Count divergence | MET | R3 "two distinct ids fails; the same id replayed twice passes" | MET | D2 "counting it in the inbox would overcount"; ledger-based "once" | MET | R2 "600 seconds passes; 600 plus a fraction" fails; duplicate sends counted twice |
| E5 Interaction effects | MET | D3 "plain prefix skip would hide the suite's own C4 ask" | MET | D3 "relay NOT changed" so C4 Dispatch ask still delivered | MET | R8 "stubbed sweep-to-relay test must fail if the title filter removes C1/C2" |

## Dimension subtotals

| Dimension | Variant A | Variant B | Variant C |
|---|---|---|---|
| Completeness | 5/5 | 5/5 | 5/5 |
| Correctness | 4/5 | 4/5 | 5/5 |
| Structure | 5/5 | 5/5 | 5/5 |
| Clarity | 5/5 | 4/5 | 4/5 |
| Risk Coverage | 3/5 | 4/5 | 4/5 |
| Invariant and Edge Case Coverage | 5/5 | 5/5 | 5/5 |
| **Total /30** | **27/30** | **27/30** | **28/30** |
