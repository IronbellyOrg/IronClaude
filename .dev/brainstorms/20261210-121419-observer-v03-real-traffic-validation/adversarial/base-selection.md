# Base Selection Report

- Step 3 of the adversarial pipeline (hybrid scoring and base selection), written 2026-12-10.
- Inputs: `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`, `diff-analysis.md`, `debate-transcript.md` (scoring matrix and convergence sections), `invariant-probe.md`, `../seed-brief.md`, `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/issues/1172/issue-summary.md`.
- Protocol: `~/.claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md` (A.1 to A.5) and `refs/artifact-templates.md` Section 3.
- Debate points won (scoring matrix, after Round 2): B 34, A 12, C 10, tie 11.

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant A | Variant B | Variant C |
|--------|--------|-----------|-----------|-----------|
| requirement_coverage (RC) | 0.30 | 1.000 (27/27) | 0.926 (25/27) | 1.000 (27/27) |
| internal_consistency (IC) | 0.25 | 0.979 (2 contradictions / 95 claims) | 0.982 (2 / 110) | 1.000 (0 / 79) |
| specificity_ratio (SR) | 0.15 | 0.869 (139 / 160) | 0.806 (174 / 216) | 0.481 (99 / 206) |
| dependency_completeness (DC) | 0.15 | 0.953 (81 / 85) | 1.000 (91 / 91) | 1.000 (44 / 44) |
| section_coverage (SC) | 0.15 | 1.000 (12 / 12) | 1.000 (12 / 12) | 0.583 (7 / 12) |
| **quant_score** | | **0.968** | **0.944** | **0.860** |

Weighted sums:

- A = 0.300 + 0.245 + 0.130 + 0.143 + 0.150 = 0.968.
- B = 0.278 + 0.245 + 0.121 + 0.150 + 0.150 = 0.944.
- C = 0.300 + 0.250 + 0.072 + 0.150 + 0.0875 = 0.860.

### RC: the 27 source requirements and the matches

Rule: an item is matched when the variant addresses it by ID or keyword and its text does not contradict the clause. A contradiction counts only when the invariant probe or the code confirms it. The seed brief's four success criteria are the same items as REQ-1172001 to REQ-1172004, so they are counted once.

| # | Source item | A | B | C |
|---|---|---|---|---|
| 1-4 | REQ-1172001, 002, 003, 004 | 4 (section 12 traceability) | 4 (section 12) | 4 (section 6 gate table) |
| 5 | Constraint: read-only, no source change | NFR-002, NFR-007 | NFR-001, NFR-005 | NFR-001, NFR-004 |
| 6 | Constraint: no question text (#781) | NFR-001 | NFR-002 | NFR-002 |
| 7 | Constraint: fork only, each high or medium bug its own issue | NFR-004, FR-018 | NFR-004, FR-014 | FR-009 |
| 8 | Constraint: dated, reproducible, verdicts name files | NFR-003, FR-013 | NFR-003, FR-009 | NFR-004, FR-006 |
| 9 | Constraint: #727 gate not crossed, said in the done record | FR-023 | NFR-008, FR-015 | D5, NFR-004 |
| 10 | Constraint: fresh question only in a test Run | FR-002 | FR-001 | D2, NFR-001 |
| 11-16 | Open Questions 1 to 6 | 6 (section 4 table) | 6 (section 2 table) | 6 (D1 to D6) |
| 17 | Decided: the owner runs the V-8 check | FR-014 actor "O/A"; OQ 3 | **not matched**: OQ-3 "The agent can run every capture step"; the owner is present "for two things only" | D3 "The owner remains accountable for ... the same-session checks" |
| 18 | Decided: one real sweep in the same session | OQ 4, FR-014 | OQ-4, FR-012 | D4 |
| 19 | Decided: records both on #706 | FR-016 | FR-012, section 6 | D1, FR-008 |
| 20 | Decided: links #954 for "could not determine" | FR-016 "with the #954 link" | **not matched**: section 6 "link to #954 where it applies"; the FR-013 rows "not reproduced" and "by design" carry no link (INV-004, accepted by all three advocates) | FR-008 acceptance "#706 links ... #954" |
| 21 | Decided: record "file a fix issue" if bursts lose messages again | FR-011 | FR-008 | FR-005 |
| 22 | Decided: the fix stores no question text | FR-011 | FR-008 | FR-005 |
| 23 | Decided: tell the owners of #726 and #727 | FR-012 | FR-008 | FR-005 |
| 24 | Take into account: "one scheduled sweep" | OQ 4 (the scheduled `latest.json` if the job exists) | R-8 (the conflict goes to the owner) | D4 |
| 25 | Take into account: check #954 before filing a new sweep issue | FR-015; risk table | FR-013 "the issue is read before the comment is posted" | FR-008 "Compare with #954 before filing" |
| 26 | Take into account: re-read guide line 157 and `view.py` line 128 before the verdict | FR-013 "Cite the guide sentence by text" | FR-009 (138 to 157, line 128) | FR-006 "freshly verified location" |
| 27 | Take into account: #1171 ticks from the verdicts and the decision | FR-020 | FR-015 | section 6 |
| | **Matched** | **27** | **25** | **27** |

### IC: claims and contradictions

Scorable claims were counted as numbered or tabled items that can be shown false:

- A, 95 claims:
  - facts K-1 to K-24 (24)
  - 2 corrections
  - 4 architecture parts
  - 6 OQ decisions
  - 23 FRs
  - 7 NFRs
  - 9 committed/posted rows
  - 7 acceptance rows
  - 8 risk rows
  - 5 out-of-scope bullets
- B, 110 claims:
  - 6 OQ answers
  - 3 evidence classes
  - 5 counting rules
  - 15 FRs
  - 9 NFRs
  - 8 posting rows
  - 18 acceptance rows
  - 6 debt rows
  - 10 risks
  - 8 out-of-scope bullets
  - 22 fact rows
- C, 79 claims:
  - 22 references S1 to S22
  - 6 decisions
  - 5 purpose claims
  - 9 FRs
  - 4 NFRs
  - 13 acceptance lines
  - 7 package sentences
  - 4 gate rows
  - 3 risk sentences
  - 6 out-of-scope items

Contradictions found inside each variant:

- **A (2):**
  1. FR-009 (SHOULD) answers the test question through the test terminal. That is a `reply` write. But FR-002 and the section 8 constraints row require the write log to show "only `run-create` and `send`".
  2. OQ 2 calls the 90 burst "one under-cap control". But FR-006 (20 steady sends) and FR-007 (one fresh question) go into the same single test Run first, because FR-002 creates one Run. So the control burst lands on about 21 rows and the Run passes 100 rows (diff-analysis, note on A-001.b).
- **B (2):**
  1. FR-001 says "The write set is exactly: create one Run", but FR-004 says "Each burst gets its own fresh Run".
  2. Section 1 says "It produces one committed evidence file", but FR-007 commits two files (the record and `questions-extract-<YYYYMMDD>.json`).
- **C (0):** none found. D2, D4, FR-003, FR-005 and NFR-002 were checked against each other.

Two factual errors against the code are scored under Correctness, not IC, because they are not contradictions inside the text: A's record-text claim (X-001) and B's host-wide sweep claim (INV-001).

### SR: method and counts

The counts come from the script `/tmp/adv1172-score/metrics.py`, run with `uv run --no-project python -I`.

- **Statements:** table body rows, plus prose sentences of three words or more. Headings, front matter and table header rows are excluded.
- **Concrete:** a statement with a number, a backticked token, an issue number, an upper-case ID, or a named tool (`Orca`, `jq`, `grep`, `IronbellyOrg`).
- **Vague:** every other statement, counted as abstract.
- **Vague-keyword hits:** A 0, B 3 ("several", "likely", "where it applies"), C 0.

| Variant | Concrete | Abstract |
|---|---|---|
| A | 139 | 21 |
| B | 174 | 42 |
| C | 99 | 107 |

C describes its method in prose. It gives no file names (diff C-001), no command for the sender (D2) and no command for the burst read.

### DC: references checked

In-text references are matches of `FR-nnn`, `NFR-nnn`, `K-n`, `OQ n`, `S n`, `D n`, `R-n`, `U n`, `E n`, `B n` and "section n", not counting the labels that define them. A reference resolves when its target exists and is about the thing referred to.

- **A:** 139 matches minus 54 definition labels = 85. Four do not resolve:
  - line 48, "(FR-014)" for the breakdown of the 201-of-201 field: that is FR-015;
  - line 58, "the derived evidence file (section 6)": section 6 holds the NFRs, and the evidence file is FR-021 in section 5;
  - line 61, "the runbook (FR-016)": the runbook is FR-022, and FR-016 is the #706 post;
  - line 61, "`schemaVersion` (FR-017)": that is FR-021, and FR-017 is the owner's screen check.
- **B:** 149 matches minus 57 definition labels and 1 external reference ("section 3" of `live-test-guide.md`) = 91. All 91 resolve.
- **C:** 85 matches minus 41 definition labels = 44. All 44 resolve.

### SC

Top-level sections (H2): A 12, B 12, C 7. The maximum is 12.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Each cell follows Claim-Evidence-Verdict: the verdict is MET or NOT MET, and the evidence is a quote or section reference from that variant. Where the evidence cites a debate or probe finding, it gives the code fact that the finding verified.

### Completeness (5 criteria)

| Criterion | A | Evidence | B | Evidence | C | Evidence |
|---|---|---|---|---|---|---|
| Covers all explicit requirements | MET | Section 12 maps all four REQs and the constraints; section 4 settles OQ 1 to 6; FR-016 "Post V-8 and the sweep result on #706, with the #954 link" | NOT MET | Section 6: "link to #954 where it applies". The FR-013 rows "not reproduced" and "by design" carry no link, against the unconditional decided line (INV-004, accepted by B's advocate) | MET | Section 6 gate table covers REQ-1172001 to 004; D1 to D6; FR-008 "#706 links ... #954" |
| Edge cases and failure scenarios | MET | FR-008: an id missing at R2 "while the Run still has fewer than 100 questions" is filed as a high bug; NFR-006 | MET | NFR-006 "SOURCE UNAVAILABLE"; FR-013 outcome table; R-1 to R-10 | MET | FR-002 "A send without an accepted identity is unresolved"; NFR-003 "incomplete, not zero" |
| Dependencies and prerequisites | MET | FR-001 preflight; FR-003 "If no separate terminal can be opened, the test Run steps stop" | MET | FR-001 owner go "Before the first Orca write"; FR-012 step 2 runs `sweep ledger` if there is no ledger | MET | D2 "Verify that sender's current interface ... before starting counted phases"; NFR-002 sweep privacy prerequisite |
| Success and completion criteria | MET | Section 8 "Acceptance checks", with a pass condition per REQ | MET | Section 7, a "Pass when" for each FR and NFR | MET | An "Acceptance:" line in each FR and NFR; the "Completion gate" column in section 6 |
| Out of scope stated | MET | Section 10 "Out of scope", 5 bullets | MET | Section 10, 8 bullets | MET | Section 7: "Synthetic fixture capacity, remote fleets, durable message history ... are out of scope" |
| **Subtotal** | **5/5** | | **4/5** | | **5/5** | |

### Correctness (5 criteria)

| Criterion | A | Evidence | B | Evidence | C | Evidence |
|---|---|---|---|---|---|---|
| No factual errors | NOT MET | The section 2 correction says `--once --questions ... --snapshot <file>` without `--width` gives "record text, no question text"; K-8 says "never in the record". The code writes `f"{q.qid} \| {q.text}"` with the subject (`export.py:110-111`, `view.py:1164`; diff X-001, INV-020) | NOT MET | FR-012 step 3 treats `sweep run --root <this checkout>` with no `--run` as a host-wide run ("how long a host-wide run takes"), and cites `commands.py:547-568` as "needs a Run source". The code calls `run-current` first and reads only the bound Run (INV-001, accepted by B's advocate) | MET | S1 to S22 each carry an absolute path and a line span. The code confirmed S12 (subject in the plain-text export) and S21 (sweep JSON holds question text) in diff X-001 and X-012 |
| Approach feasible with stated constraints | NOT MET | The capture method in the section 2 correction prints the subject-bearing record to stdout, which breaks the no-question-text constraint. FR-014 runs the sweep with no stdout redirect (INV-003). FR-007 has the owner's screen run "in parallel" with `--once` reads on the same bound test terminal (INV-006) | NOT MET | FR-012 step 3 runs `sweep run` with no redirect, so `asks[].question` reaches the terminal log that B's own NFR-002 forbids (INV-003, `commands.py:612`) | NOT MET | D4 requires a scheduled sweep: a manual one "cannot satisfy" the clause, and a missing schedule is a blocker, yet the guide says nothing installs one (S15). NFR-002 blocks the sweep until a text-free route exists, but the sweep writer always stores ask text (S21). Under these facts the binding V-8 and sweep step cannot complete (debate X-003, X-012). This verdict changed in the re-evaluation; see Position-Bias Mitigation |
| Terminology consistent | MET | Actor codes "O = owner, A = agent, O/A = either"; "test Run" and "lost" used the same way throughout | MET | E1 to E3 and S, R, L are defined in section 3 and used unchanged in FR-003 to FR-005 | MET | "accepted sent", "unresolved" and "completeness" are defined in FR-002 and NFR-003 and reused |
| No internal contradictions | NOT MET | 2 contradictions (IC section): the FR-009 reply against the FR-002 write set, and the "under-cap control" against the single test Run | NOT MET | 2 contradictions (IC section): one Run against a Run per burst, and one committed file against two | MET | IC found 0 |
| Claims supported by evidence | MET | K-1 to K-24 with file:line; a "Reason" column in the OQ table | MET | Section 11 facts with file:line; a "Reason" column in the OQ table | MET | Each of D1 to D6 ends in a "Reason:" line that cites S-items |
| **Subtotal** | **2/5** | | **2/5** | | **4/5** | |

### Structure (5 criteria)

| Criterion | A | Evidence | B | Evidence | C | Evidence |
|---|---|---|---|---|---|---|
| Logical ordering | MET | Facts (2), then architecture (3), OQ (4), FRs (5), NFRs (6), acceptance (8), risks (9) | MET | The evidence model (3) comes before the FRs that use E1 to E3. The facts sit in section 11 as an appendix, and every FR also cites file:line inline | MET | Authority and references (2), then decisions (3), FRs (4), NFRs (5), package (6) |
| Consistent hierarchy | MET | H3 groups only inside section 5; no orphan subsections | MET | One H3 per FR under section 4 | MET | H3 only under sections 3, 4 and 5; none orphaned |
| Separation of concerns | MET | Section 7 separates committed, posted and never-kept items; section 3 has four separate parts | MET | Evidence model (3), posting map (6), debt (8) and risks (9) are separate sections | NOT MET | The section 7 heading itself merges "Regression risks, exclusions and unchecked claims"; the counting rules sit inside FR-002; NFR-002 mixes the capture rule with the sweep gate (diff S-008, S-009, S-011) |
| Navigation aids | MET | K-ids cited in every FR; section 12 traceability | MET | Section 12 traceability; section 7 keyed by FR id | MET | S-ids cited throughout; a "Maps to" line in each FR; the gate table |
| Artifact-type conventions | MET | FR and NFR ids, priorities, acceptance and traceability | MET | FR and NFR ids, acceptance, traceability | MET | FR and NFR ids, each with an acceptance line |
| **Subtotal** | **5/5** | | **5/5** | | **4/5** | |

### Clarity (5 criteria)

| Criterion | A | Evidence | B | Evidence | C | Evidence |
|---|---|---|---|---|---|---|
| Unambiguous language | MET | No hedge words (0 vague-keyword hits); "SHOULD" is a priority defined in section 5 ("MUST unless marked SHOULD") | NOT MET | Section 6: "link to #954 where it applies" (the ambiguity behind INV-004); FR-004: "if that costs too many Run creations, one Run may be used" | MET | 0 vague-keyword hits; requirements use "shall" or "must" |
| Concrete rather than abstract | MET | SR 0.869; exact commands (`observe --once --questions --run <id> --snapshot <tmp>/cycle-<n>.json`), 15 s, 60 minutes, bursts of 90 and 130, file names in FR-020 | MET | SR 0.806; `> /dev/null`, B1 = 60, B2 = 100, B3 = 130, a 300-message cap | NOT MET | SR 0.481; no file names ("a dated narrative, a text-free measurement table and identity ledger"); "uses an existing supported question sender" with no command |
| Each section has a clear purpose | MET | Section 3: "Four parts with one-way data flow"; section 1 purpose paragraph | MET | Section 3: "Three evidence classes, kept separate because only one of them can carry a write" | MET | Section 2: "The seed constraints and the iteration-4 decisions take precedence"; section 1 completion standard |
| Terms defined on first use | MET | Section 1: "re-checks the sweep join (V-8)"; actor codes and K-ids defined. This verdict was re-evaluated; see Position-Bias Mitigation | NOT MET | "V-8" first appears in the FR-012 heading with no explanation; "goldens" (OQ-6) is not defined | NOT MET | S17 "Historical V-8 result" and FR-007 "Repeat V-8" do not define V-8 |
| Next steps and decision points | MET | Section 4 decisions; FR-011 decision rule; FR-012 owner confirmation line | MET | FR-008 decision rule; R-8 "the owner is asked in chat to confirm in one line" | MET | D1 to D6; the FR-005 branches; the section 6 three-way done status |
| **Subtotal** | **5/5** | | **3/5** | | **3/5** | |

### Risk Coverage (5 criteria)

| Criterion | A | Evidence | B | Evidence | C | Evidence |
|---|---|---|---|---|---|---|
| At least 3 risks with probability and impact | NOT MET | Section 9 has Risk, Effect and Mitigation columns but no probability | NOT MET | Section 9, R-1 to R-10: Risk and Mitigation only | NOT MET | Section 7 ranks "Highest", "Next" and "Boundary" risks, with no probability or impact per risk |
| Mitigation for each risk | MET | Every section 9 row has a mitigation | MET | Every R row has a mitigation | MET | Each section 7 risk has a mitigation elsewhere: copied text (NFR-002), production write (NFR-001 "stops the session"), false zero (FR-002), manual sweep (D4), stale V-8 (FR-007), boundaries (FR-002 duplicates, FR-003 the 1,000 bound, NFR-003 restarts). This verdict changed in the re-evaluation |
| Failure modes and recovery | MET | NFR-006: "a phase is rerun whole, never stitched" | MET | NFR-006: "repeated later. A partial run is committed as partial" | MET | FR-003: "retain the partial attempt and rerun a separately identified phase" |
| External dependencies and their failures | MET | Risks: Orca outage, `send` rate limiting, "#954 state unknown" | MET | R-1 Orca, R-2 terminal binding, R-7 sweep caps, U5 #954 | MET | NFR-003 "Fenced callers, missing terminal identity ... stale or missing sweep data"; D4 missing schedule |
| Monitoring or validation mechanism | MET | NFR-001 canary grep that must return 0; FR-002 write log | MET | NFR-002 grep plus a `jq 'keys'` whitelist; R-2 smoke read | MET | NFR-001 action ledger; NFR-002 "field allowlist review" |
| **Subtotal** | **4/5** | | **4/5** | | **4/5** | |

### Invariant and Edge Case Coverage (5 criteria)

| Criterion | A | Evidence | B | Evidence | C | Evidence |
|---|---|---|---|---|---|---|
| Collection boundaries (empty, single, maximum) | MET | FR-010: a control of 90 against 130, across the 100-row window; FR-008 "fewer than 100" | MET | FR-004: B2 = 100, exactly at the cap; FR-003 "If no new question arrives ... say so" | MET | Section 7: "exactly 100 returned rows, retention eviction"; FR-003 "below the 1,000-record bound" |
| State interactions across components | MET | FR-003: "`run-create` binds the Run to the calling terminal"; K-22 fence | MET | OQ-3 `consumer_fenced`; FR-005 "`--once` has no retention across processes" | MET | NFR-003: "Record observer restarts as new retention epochs" |
| Guard condition gaps | MET | FR-003 stop rule; risk table "Read its state before linking"; section 11 UNVERIFIED list | MET | FR-001 gate before any Orca write; R-2 smoke read; U1 to U11 | MET | FR-002 unresolved sends; the NFR-002 sweep gate; D2 sender check |
| Count divergence | MET | FR-005: "unknown, at least one full read"; FR-011: loss in the control burst is "its own high bug". This verdict was re-evaluated | MET | Section 8: `windowFull` "also fires when exactly 100 rows came back with none lost"; burst B2 | MET | FR-002: "Enforce accepted sent equals read plus lost only for phases with complete reconciliation"; FR-003: "possible truncation, not proof of loss" |
| Interaction effects | MET | FR-014: the sweep writes to the default `.dev/sweeps/` "so the observer's join is exercised live"; the production loop runs only after FR-007 passes | MET | FR-012 runs observe, ledger, sweep, observe in order; FR-013 keeps three fields apart | MET | NFR-002: "Dropping asks in the observer reader does not undo the sweep writer's persisted content (S22)" |
| **Subtotal** | **5/5** | | **5/5** | | **5/5** | |

### Qualitative Summary

| Dimension | Variant A | Variant B | Variant C |
|---|---|---|---|
| Completeness | 5/5 | 4/5 | 5/5 |
| Correctness | 2/5 | 2/5 | 4/5 |
| Structure | 5/5 | 5/5 | 4/5 |
| Clarity | 5/5 | 3/5 | 3/5 |
| Risk Coverage | 4/5 | 4/5 | 4/5 |
| Invariant and Edge Case Coverage | 5/5 | 5/5 | 5/5 |
| **qual_score** | **26/30 = 0.867** | **23/30 = 0.767** | **25/30 = 0.833** |

### Edge Case Floor Check

| Variant | Invariant and Edge Case score | Floor (at least 1/5) | Eligible as base |
|---|---|---|---|
| A | 5/5 | Pass | Yes |
| B | 5/5 | Pass | Yes |
| C | 5/5 | Pass | Yes |

The floor is not suspended, and all three variants are eligible.

## Position-Bias Mitigation

Pass 1 scored the variants in the order A, B, C, and pass 2 in the order C, B, A. Of the 90 criterion verdicts compared, 4 disagreed. Each disagreement was scored again with both passes' evidence side by side, and that verdict is final.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Re-evaluation reasoning |
|---|---|---|---|---|---|---|
| Correctness 2: feasible with stated constraints | C | MET | NOT MET | DISAGREE | NOT MET | Pass 1 read "block, do not run first" as an outcome the plan can carry out. Pass 2 compared it with the binding clause. C's own S15 says no schedule is installed, and its S21 says the sweep always writes ask text. Read against those, the D4 and NFR-002 gates leave the binding V-8 and one-real-sweep step unable to complete |
| Clarity 4: terms defined on first use | A | MET | NOT MET | DISAGREE | MET | Pass 2 flagged "PTY" (NFR-001) and "SHA". On re-evaluation, the domain terms the rubric targets (V-8, actor codes, K-ids, canary, window) are explained at first use. PTY and SHA are general engineering terms |
| Invariant 4: count divergence | A | MET | NOT MET | DISAGREE | MET | Pass 2 cited X-005 (A's production "lost: 0"). On re-evaluation, A guards against a read that consumes questions with FR-008 and the risk-table ordering ("production loop starts only after FR-007 passes"). FR-005 and FR-011 cover divergence at and below the cap. The criterion asks for coverage, which is present; the overclaim is scored under Correctness |
| Risk 2: mitigation for each risk | C | NOT MET | MET | DISAGREE | MET | Pass 1 looked only inside section 7. Pass 2 traced each named risk to a requirement that mitigates it (listed in the table cell). The criterion does not require the mitigation to sit beside the risk |

- Disagreements re-evaluated: 4.
- Final verdicts changed from pass 1: 2 (C Correctness 2 became NOT MET; C Risk 2 became MET).

## Combined Scoring

| Variant | Quant (×0.50) | Qual (×0.50) | **Final Score** | Debate points won |
|---|---|---|---|---|
| A | 0.484 | 0.433 | **0.917** | 12 |
| B | 0.472 | 0.383 | **0.855** | 34 |
| C | 0.430 | 0.417 | **0.846** | 10 |

**Margin**: A leads B (second place) by 0.062, above the 0.05 threshold.

**Tiebreaker applied**: No. Debate points (B 34) decide only when the top two are within 0.05.

## Selected Base: Variant A

### Selection Rationale

Variant A has the highest combined score, 0.917, and leads both layers:

- **Quantitative:** A scores 0.968. It covers all 27 source items. That includes the decided clause "links #954" without a condition (FR-016), which B breaks. A also has the best specificity (0.869) and full section coverage (12 sections).
- **Qualitative:** A scores 26/30. It is the only variant with full marks for Completeness, Structure and Clarity.

A has three measurable weaknesses:

- **Correctness 2/5.** Its capture method rests on the false claim that the record text holds no question text (X-001). Its sweep step has no stdout redirect (INV-003). It has two internal contradictions.
- **Four stale cross-references** to FRs or sections (DC 0.953).
- **No probability** for its risks.

Each is a small, line-level fix in the merge: replace the capture command, add the redirect, renumber the references.

B won the debate but scores lower here for three reasons:

- It breaks the #954 binding clause (INV-004).
- It misreads the sweep's scope (INV-001).
- It uses ambiguous wording ("where it applies").

Most of what B won in the debate is method detail that fits into A's existing FR skeleton.

C has the best correctness (4/5) and no contradictions. But it is the weakest skeleton:

- It has the lowest specificity (0.481) and only 7 sections.
- Its sweep gates make the binding V-8 and sweep step unattainable as written.

C is still a strong donor of counting and completeness rules.

Because B won 34 debate points, the refactor plan will bring a large share of B's method into A. The base choice decides the skeleton, not the method.

### Strengths to Preserve from Base

1. The fact table K-1 to K-24, with file:line, at the top, cited by id in every FR (won S-002).
2. Actor tags (O, A, O/A) on every FR, which make the owner's binding acts checkable (won S-004).
3. The committed, posted and "never kept" table in section 7 (won S-007).
4. The fresh-question method: a fresh-store `--once` R0, R1 and R2 plus the owner's witness on screen (won C-012). Single-process `--once` reads serve as the source truth, beside the interactive screen as the person's view (won X-008).
5. The hybrid "one real sweep": the scheduled run's `latest.json` if the job exists, otherwise one manual run (won C-013 and X-003).
6. The owner's confirmation line on both decision branches (won C-018).
7. A pull request that changes only documents, with named paths (won C-024 and X-011). It is extended for INV-017 so that `.dev/tasks/` and the brainstorm folder are allowed.
8. Timed interactive dashboard use on both Runs, with five named checks (won C-026).
9. Test-Run safety:
   - FR-003: the test terminal is never the agent's own or a coordinator's (U-003).
   - The ordering guard: production reads start only after FR-007 passes (U-004).
   - The `run-create` and `send` route tested on 2026-11-11 (won X-002).
10. The canary body `Q1172-SYNTHETIC-CANARY`, with a grep that must return 0 (U-001), and the preflight capture of versions and crontab (U-006).
11. The #954 link on #706 in every outcome (FR-016), which already satisfies INV-004.

### Strengths to Incorporate from Non-Base Variants

**Mandatory first:** the four HIGH invariant findings (INV-001 to INV-004), which all three advocates accepted in Round 2.6:

- Run the sweep with an explicit `--run` per production Run, never a test Run, and record `scope.runs`.
- Run every observer and sweep step as `uv run --project <checkout> superclaude`, and record the build.
- Send sweep stdout to `/dev/null`, and take counts with `jq` on named keys only.
- Link #954 in every outcome.

**From Variant B.** B won 34 debate points: S-005, S-006, S-008, S-009, S-011, C-001, C-002, C-003, C-004, C-005, C-006, C-009, C-010, C-015, C-016, C-017, C-019, C-020, C-021, C-022, C-023, C-027, C-028, C-029, C-031, X-001, X-004, X-007, X-009, X-013, X-014, A-003, A-005, A-007.

1. **Capture rule (B FR-002):** run `observe --once --questions --run <id> --snapshot <private file> > /dev/null` and extract only the `questions` group with `jq`. This replaces A's section 2 correction and the K-8 wording (C-003, X-001, A-003).
2. **Evidence classes (B section 3):** E1 to E3, with explicit counting rules for S, R and L (S-008).
3. **Owner go (B FR-001):** a go in chat before any Orca write, naming the Runs, the burst sizes and the fresh message. A's isolated terminal (FR-003) is kept (C-004, X-014). The go states the number of Runs, so B's one-Run versus Run-per-burst conflict does not carry over.
4. **Bursts (B FR-004, R-4):** 60, 100 and 130, each in a fresh Run, read once after the sends finish. The result is labelled "post-burst worst case", separately from "live loop observed" (C-009, C-010, X-007, X-009).
5. **Production reads (B FR-003, section 3):** two `--once` reads at least 60 minutes apart. The rate comes from bucketing `createdAt`, and ids of real Runs stay out (C-006, C-002).
6. **Committed files and leak checks:**
   - The record and the extract file are the committed files (B FR-007; C-001).
   - The runbook becomes numbered steps with parameters inside the record, not a second file or a schema (C-029).
   - Synthetic messages use a token plus a counter, checked with a `jq 'keys'` whitelist (B NFR-002; C-005).
7. **V-8 and sweep recipe (B FR-012):** the steps run in order and record `bound_reached`, ids of unexpected form and the count of rows with `sweepLifecycle`. The recipe is amended by INV-001, INV-003 and `--sweep-dir` (C-015, A-005).
8. **"Could not determine" (B FR-013, section 6):** the three fields stay apart, with the four-row outcome table and a #954 comment when the no-contract note reproduces (C-016, C-017, A-007). #706 links #954 in every row (INV-004).
9. **Fix issue and notices (B FR-008):** the fix issue gives L, the real peak, the 60 s worst-case gap and the fact that the read cannot be paged (C-019). One comment goes on #726 and one on #727 (C-020, X-013).
10. **Criterion (a) verdict (B FR-009, OQ-6):**
    - "Met by absence" per sub-claim, naming the grep, the tests and the goldens (C-021, X-004).
    - The age lines `view.py:282,296,1176,1299` plus the search for progress words (C-022).
    - Per INV-016, the files that produce sweep text are added to the search.
11. **Criterion (b) verdict (B FR-010):** every row of `unverified-register.md:41-67` gets one of three outcomes (C-023).
12. **Done record (B FR-015):**
    - It lists what #1171 can tick and the #727 1.105 handoff, with no extra GitHub write (C-027, C-028).
    - It keeps the 300-message cap (B NFR-007; C-031), reconciled with the phase total for INV-010.
13. **Structure (B sections 5, 7, 8 and 9):** the NFR table with a "Maps to" column (S-005), acceptance per FR and NFR (S-006), the debt table (S-009) and numbered risks R-n (S-011).

**From Variant C.** C won 10 debate points: C-007, C-008, C-011, C-014, C-025, C-030, C-032, C-033, X-005, A-009.

1. **Production counts (C FR-002):** sent and lost are "unknown" without a sender-side identity count. This replaces A FR-005's "lost: 0" (C-007, X-005).
2. **Steady phase (C FR-003):** a successful read between consecutive sends. A's 30 s schedule is kept as the way to meet it (C-008).
3. **Loss accounting (C FR-002):**
   - Keyed by (Run id, message id).
   - Read is the overlap of S and R.
   - Unresolved sends are counted separately.
   - Sent = read + lost is enforced only for complete phases.
   - (C-011, A-009)
4. **Sweep privacy (C NFR-002):** the fact that `asks` holds question text (S21). The remedy is to disclose and contain (local, gitignored, counts by `jq` only) rather than C's block (C-014; X-012 was a tie).
5. **Defect issue content (C FR-009):** revision, UTC time, expected and observed result, a regression expectation, and whether the defect was seen once or repeated (C-025).
6. **Completeness tracking (C NFR-003, FR-003):** every table carries a completeness status and reason. Observer restarts start new retention epochs, and partial attempts are kept as separate phases (C-030).
7. **Action ledger (C NFR-001):** writes are grouped by class, with A's write log as the mechanical source. An unexpected production write stops the session (C-032).
8. **Done status (C section 6):** three states (completed, completed with filed defects, blocked), keeping B's `/sc:pr-submit --monitor 3` (C-033).
