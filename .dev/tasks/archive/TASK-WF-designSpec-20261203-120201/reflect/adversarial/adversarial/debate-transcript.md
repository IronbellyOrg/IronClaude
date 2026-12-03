# Adversarial Debate Transcript

## Metadata

- Depth: standard (Round 1 parallel, Round 2 sequential rebuttals, Round 2.5 invariant probe)
- Rounds completed: Round 1 (this file section); later sections are appended by the orchestrator as they finish
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocates: Variant 1 advocate (haiku class, read-only reviewer profile), Variant 2 advocate (opus class, read-only reviewer profile). The orchestrator and judge is a sonnet-class session, a different class from both debaters.
- Orchestrator notes: `SendMessage` is blocked in this session by the launch-level guard, so Round 2 rebuttals are fresh subagents that read this transcript, not continued sessions. Advocates replied in text; the orchestrator saved their replies here in condensed form (tables and positions kept, filler removed).

## Round 1: Advocate Statements

### Variant 1 Advocate (haiku class)

Position: variant 1's branch-extraction and null-field findings name behaviour that following the plan literally would break (plan line 103 and 121; `probes.py` 615 to 629; design 100 to 102, 123). Variant 2 adds real missing requirements, but its dependency and gate objections need narrower claims than automatic Blocking.

Steelman of variant 2: the plan copies component names without carrying every rule into tasks: clock-skew handling, full file-shape validation and verbatim policy and closure facts are missing (plan 145 to 150, 187; design 151, 182, 194). Advocate checked F1, F2, F5: the timestamp needs conversion from ISO text, `policy` and `safe_to_close.reason` already exist in the JSON (`report.py` 846 to 853), exports consume view rows (`export.py` 141 to 155, 205), so the join dependency concern is legitimate though not proof of an unavoidable ordering failure.

Concessions: R1-3 overstates the summary guarantee (the design allows a nullable summary; the strongest ground is dimensions and source tags, design 100 to 102). R1-4 shows missing V-15 verification, not an existing reader regression (design 132; plan 122).

### Variant 2 Advocate (opus class)

Position: variant 2 covers Tasks 10 to 17, where the design steps are missing in substance: age and skew (F1), policy and closure reason (F2), stale label on a good read (F3), shape validation (F4). Variant 1's findings R1-2 and R1-4 are true and should stand beside them; some of variant 2's own grades are overstated.

Steelman of variant 1: three of four findings come from code. R1-2 is right: `parse_status` keeps the whole header (`probes.py` 613 to 615) and `_parse_header` only derives ahead and upstream (632 to 649), so carrying `branch_header` as the branch would show `name...origin/name [ahead 1]` or `No commits yet on main`; Task 8's branch table (plan 120) feeds bare names and would pass while the shown branch is wrong. R1-4 is right: `tests/sweep/test_asks.py` tests transcript ask extraction (lines 88 to 436); the relay's only sweep test returns code 1 and checks argv (`tests/asks/test_asks.py` 498 to 509); nothing parses new output through `relay.run_sweep` (`relay.py` 37 to 59).

Concessions: F6 Q4 half should be Medium (the design builds the limit path before Q4 is answered, design 228 to 229; only the Q3 half is Blocking). F5 is Blocking only because Task 12's checks would pass with no lifecycle word exported; Medium is defensible. F9 is a Note (plan 238 names Tasks 5 and 11 in prose). F8 Medium at most. F13 close to a Note. F16 under-graded (`bad_rows` is an interface field, design 170). F1: the age is named in Task 13 (plan 187); only skew and the conversion are missing in substance. F2: the gap is in the design's own interface; the fix touches both files.

### Per-point positions after Round 1

| Point | Advocate 1: grade | Advocate 2: grade | Agreed |
|---|---|---|---|
| S-001 | Note, both needed | Note, both needed | yes |
| C-001 | Blocking | Blocking | yes |
| C-002 | Blocking | Blocking (skew, stale-on-good-read, note; age half Medium) | yes |
| C-003 | Blocking | Blocking | yes |
| C-004 | Blocking | Blocking | yes |
| C-005 | Medium | F5 Blocking but contestable, F8 Medium, F9 Note | no |
| C-006 | Blocking | Blocking | yes |
| C-007 | Blocking (dimensions and source tags only) | Blocking (60) | yes |
| C-008 | Blocking (missing verification) | Blocking | yes |
| C-009 | Medium | Medium | yes |
| C-010 | Blocking (Q7 omission verified; owner records not verified) | Medium (Q7 half weak: Constraints line 20 states read-only) | no |
| C-011 | Note | Medium | no |
| X-001 | Blocking | Blocking | yes |
| X-002 | Blocking | Medium | no |
| A-001 | QUALIFY | QUALIFY | yes |
| A-002 | REJECT | REJECT | yes |
| A-003 | REJECT | QUALIFY | no |

Agreed after Round 1: 12 of 17 points (70.6%), below the 80% threshold.

## Round 2: Rebuttals (sequential: variant 1 first, then variant 2)

Disputed points going in: C-005, C-010, C-011, X-002, A-003.

### Variant 1 advocate (fresh haiku-class instance)

- C-005: accepts F5 (Task 12 before Task 13 supplies joined row facts, plan lines 169 to 187, `export.py:205`) as Blocking (Decision); F8 Medium (numeric order already puts render checks after Tasks 14 and 15); F9 Note (plan line 238 names its prerequisites). FINAL: Blocking (F5), Medium (F8), Note (F9).
- C-010: plan line 20 keeps the read-only boundary, and "owner answers unrecorded" is unverified, not disproved; but design line 229 requires Q7 before WP-3 wording starts and choosing read-only is not an owner answer. FINAL: Blocking (Missing), Q7 only.
- C-011: lines 26, 137, 157 already forbid a live stale label pending Q4; design 183 and 227 to 229 separate building the limit path from using it; correcting the repeated gates would restate an existing restriction. FINAL: Note.
- X-002: gates are not uniformly defective; the Q7 start gate remains absent. FINAL: Blocking (Missing), narrowly (Q7).
- A-003: QUALIFY (prose and numbering matter, but neither repairs Task 12 preceding its producer).
- Changed mind on: C-005 (F5 to Blocking), A-003 (to QUALIFY), C-010 and X-002 (narrowed to Q7).

### Variant 2 advocate (fresh opus-class instance, saw variant 1's rebuttal)

- C-010: concedes the Q7 gate is Blocking (Missing): design line 29 lists Q7 with default "Read-only here; stable ids only", line 229 requires it before WP-3 wording; plan lines 185 and 198 gate Tasks 13 and 14 only on the data-source answer; his Round 1 defence (Constraints line 20) was the plan deciding Q7 for the owner. The unrecorded owner answers stay Medium: plan line 24 flags the conflict, line 28 gates Task 15 whatever the answer, line 116 sits under Task 8's data-source gate, and "2) B" matches the design's own default for Q5 (design line 27). FINAL: Blocking (Missing) for the Q7 gate; Medium for the owner-record half.
- C-011: variant 1 is right; the design sets no built-in number and the label appears only behind `--sweep-max-age`; the only flaw is the wording of plan line 26 ("never labels a fact stale"). FINAL: Note.
- X-002: variant 1's narrowing is right; over-gating points are Medium at most and block nothing. FINAL: Blocking (Missing), narrowed to the Q7 gate.
- Changed mind on: C-010 (Q7 Medium to Blocking), C-011 (Medium to Note), X-002 (Medium to Blocking, narrowed). Not read in full: design section 2.4 ("stable ids only" taken from the table at design line 29).

### Per-point positions after Round 2

| Point | Final position | Winner | Confidence |
|---|---|---|---|
| S-001 | Note | both needed | 90% |
| C-001 | Blocking (Q3 gate) | both needed | 97% |
| C-002 | Blocking (skew, stale-on-good-read, note; age half Medium) | Variant 2 | 90% |
| C-003 | Blocking | Variant 2 | 88% |
| C-004 | Blocking | Variant 2 | 85% |
| C-005 | F5 Blocking, F8 Medium, F9 Note | Variant 2 (advocate 1 accepted F5) | 80% |
| C-006 | Blocking | Variant 1 | 92% |
| C-007 | Blocking, narrowed to worktree-dependent facts | Variant 1 | 75% |
| C-008 | Blocking (missing verification) | Variant 1 | 85% |
| C-009 | Medium | Variant 2 | 87% |
| C-010 | Q7 gate Blocking; owner-record half Medium | split (Variant 1 for Q7) | 78% |
| C-011 | Note | Variant 1 | 80% |
| X-001 | Blocking (label dispute is a Note) | both | 92% |
| X-002 | Blocking narrowed to the Q7 gate | Variant 1 | 78% |
| A-001 | QUALIFY | | |
| A-002 | REJECT | | |
| A-003 | QUALIFY | | |

## Round 2.5: Invariant Probe

An independent sonnet-class fault-finder probed the consensus with the six categories. Eleven findings (full table in `invariant-probe.md`): 2 HIGH UNADDRESSED (INV-001 Q3 = No leaves the lifecycle word without a producer; INV-002 making Task 16 depend on Task 15 would block it behind a task whose planned outcome is a stop report), 6 MEDIUM UNADDRESSED, 2 LOW, 1 ADDRESSED.

## Scoring Matrix

See the per-point table after Round 2 above. Points won: Variant 2 = 5 (C-002, C-003, C-004, C-005, C-009); Variant 1 = 4 (C-006, C-007, C-008, C-011); both or split = 5 (S-001, C-001, C-010, X-001, X-002 counted for Variant 1's narrowing but not as a won point); three assumption answers.

## Convergence Assessment

- Points resolved: 17 of 17 (S-001, C-001 to C-011, X-001, X-002, A-001 to A-003) after Round 2 (Round 1: 12 of 17, 70.6%)
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 (S-001), L2 (C-005, C-009, C-011 and others), L3 (C-002, C-004, C-006): all three levels covered, no forced round
- Invariant probe gate: BLOCKED_BY_INVARIANTS. 2 HIGH UNADDRESSED items (INV-001, INV-002). Standard depth has no Round 3, so they were not debated; they were checked by the orchestrator against the plan and design text and carried into the merged findings.
- Status: points converged (1.00) but convergence is blocked by the invariant gate; the run status is partial.
- Unresolved points: none by vote; unaddressed invariants: INV-001, INV-002 (incorporated, not debated)
