# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Advocates: V1 (sonnet, analyzer card), V2 (haiku, qa card), V3 (sonnet, refactorer card); no opus (owner rule)
- Judge: the orchestrating session; judge_identity: unknown and judge_class_collision: unknown (the installed adversarial return contract names no judge, so no value is invented)
- Focus: correctness, coverage, deviation-classification
- Note on condensing: the three Round 1 statements below keep the position summary, the complete per-point verdict table, the shared-assumption answers and the concessions verbatim in substance; the "verified facts" lists are condensed to the line references that matter. The full statements are in the subagent transcripts.

## Round 1: Advocate Statements

### V1 Advocate (sonnet, analyzer card)
**Position.** V1 gets the H2 hash recheck right and is the most careful about what it did not test. It over-graded the H3 `full-submit` refusal (C-002) and under-graded the Task 7/8 and Task 2/3 forward dependencies (C-003, C-005). It missed the Task 2 `already`/`blocked` contradiction (C-006), the missing coordinator lifecycle tests (C-008) and the missing closing gates (C-009).

**Steelman of V2 and V3.** V2: the plan's acceptance checks can pass while the required outcomes never get demonstrated; Task 2 contradicts itself; Tasks 2 and 7 call code later tasks create; no task exercises AC-12, AC-7 or the final gates. V3: it traces the state machine against Task 3's closed write rules and shows the H3/H5 same-state writes collide with them, separates the Task 15 text refusal from the Task 19 code backstop, and finds the intent-creation and `ApprovalError` mismatches.

**Verified facts (condensed).** Plan 44, 48, 49, 89: `blocked` versus `already` contradiction for an identical retry. `brief.py:77-78` builds `[*head, *marker, *sections[row]]`, so `sections["launch"]` fails until Task 8. Plan 117: Task 7 states the red-test window itself (`test_the_brief_has_no_level_slot`, `test_brief.py:228-239`). Plan 205: Task 15 carries H1 to H10 "with their refusals"; source 145 puts the `full-submit` refusal at H3 before H6 `adopt-create` (source 148). `cli.py:41` catches only `ApprovalError`. `approval_record.py:240-253` is the existing-row refusal (V1's card cited 113-117, stale). Plan 58: same-state write only for `error_code`. Plan 21 versus Task 14 (191): scope clash. Source 278 names `uv run pytest`, `make lint`, `make verify-sync`; no task runs them. Source 280 carries AC-7, AC-10 to AC-12; no task covers AC-12.

**Per-point verdicts (V1).**

| id | grade | right | evidence |
|---|---|---|---|
| C-001 | Blocking-Missing | V1, V2 | Source 144 and AC-5 require the check; Task 15 says only "validate"; no AC or Task 18 assertion tests a mismatch (carried by reference, so "no task" slightly overstated) |
| C-002 | Medium | V3 | H3 text refusal is at plan 205; Task 19 is a backstop |
| C-003 | Blocking-Decision | V2, V3 | `brief.py:78` plus Task 7 AC 2 |
| C-004 | Medium | V1, V3 | Plan 117 admits the window |
| C-005 | Blocking-Decision | V2, V3 | Task 2 AC 4 (line 50) needs Task 3 |
| C-006 | Blocking-Decision | V2 | Lines 44, 48, 49 contradict |
| C-007 | Blocking-Decision (moderate) | V3 | Under-specified state machine; "any reading" overstated |
| C-008 | Blocking-Missing | V2 | AC-12 and AC-7 carried by source 280, no plan task |
| C-009 | Blocking-Missing | V2 | Source 278 names the gates, no task runs them |
| C-010 | Medium | V1, V3 | Line 21 versus 191 |
| C-011 | Note | none | Source section 5 (239) already covers the crash window |
| C-012 | Medium | V3 | No person's-settle path (source 114) |
| C-013 | Medium | V3 | Task 4 `mark` creates intent; copied H7 says the coordinator does |
| C-014 | Note | V3 | `cli.py:41` |
| C-015 | Note | V3 | wording |
| C-016 | Note | V3 | labelling |
| C-017 | Not-a-defect | none | unconfirmed |
| C-018 | Note | V3 (unverified) | matrix is not in the plan file |
| X-001 | Blocking-Decision | V2, V3 | as C-003 |
| X-002 | Blocking-Missing | V1, V2 | as C-001 |
| X-003 | Blocking-Decision (moderate) | V3 | as C-007 |
| X-004 | Medium | V3 | as C-002 |
| X-005 | Qualify | V2, V3 | Task 15 says "with their refusals" |
| X-006 | Note | none | form defect |
| X-007 | Blocking-Decision | V2, V3 | as C-005 |

**Shared assumptions (V1).** A-001 QUALIFY (holds for plan and source lines re-read; code cites in the cards were stale: `approval_record.py:113-117` is 240-253, `brief.py:213-215` is 78). A-002 QUALIFY (enough for wording, not for H2/H3 eligibility, AC-12 or the failed-handoff outcome). A-003 QUALIFY (holds if the executor runs per-task QA in dependency order; a phase-level check would drop C-003/C-005 to Medium).

**Concessions (V1).** On X-001 and X-007 V1's Medium was wrong under the stated rule. On X-004 its Blocking-Decision was too high. It missed C-006, C-008, C-009, C-012, C-013, over-graded C-011, and overstated "no task implements H2".

### V2 Advocate (haiku, qa card)
**Position.** V2's strongest contribution is separating instructions that carry a requirement from tests that demonstrate it. Its blocking findings on the contradictory create results, unusable task checkpoints, missing lifecycle tests and omitted final gates stand; calling all of them "Drift" needs qualification.

**Steelman of V1 and V3.** V1: a final implementation can be correct despite awkward task boundaries; a fail-closed recovery gap is not a safety failure. V3: it connects the record's allowed writes to the coordinator's actual sequence and recognises that H2/H3 survive as contract instructions; "cannot start under any reading" overstates the ambiguity.

**Verified facts (condensed).** Plan 44, 48-50 contradiction; plan 50, 56 forward dependency; plan 111, 115, 121, 123 Task 7/8; plan 58, 63 versus source 145, 147; plan 205 carries H1 to H10 with refusals; source 219, 227, 228 require a Dispatch-producing scenario and a two-coordinator race; plan 104 checks concurrent marks and plan 239-244 checks words and order; source 278 names the gates, plan 137 schedules a focused run only; plan 21 versus 191, 194.

**Per-point verdicts (V2).**

| id | grade | right | evidence |
|---|---|---|---|
| C-001 | Blocking-Missing | V2 | H2 carried by 205 but mismatch rejection evidence (source 144) unscheduled |
| C-002 | Not-a-defect | none | 205 imports the H3 refusal before H6; Task 19 is an additional guard |
| C-003 | Blocking-Decision | V2, V3 | 115 needs 123 |
| C-004 | Medium | V1, V3 | 117 defers the rewrite |
| C-005 | Blocking-Decision | V2, V3 | 50 requires a Task 3 operation |
| C-006 | Blocking-Decision | V2 | 44, 48-49 |
| C-007 | Blocking-Decision | V3 | writes needed by source 145, 147 have no legal route |
| C-008 | Blocking-Missing | V2 | source 213-229, 275 scenarios not replaced by 104 or 239 |
| C-009 | Blocking-Missing | V2 | source 278 gates absent |
| C-010 | Blocking-Safety | none | edits at 191, 194 exceed scope line 21 |
| C-011 | Medium | V1 | reservation prevents a second start |
| C-012 | Medium | V3 | inherited design gap |
| C-013 | Blocking-Decision | none | source 149 creates the intent before the mark; plan 71 makes the mark create it |
| C-014 | Not-a-defect | none | plan 85 requires exception mapping |
| C-015 | Note | V3 | |
| C-016 | Note | V3 | |
| C-017 | Not-a-defect | none | no lock acquisition found |
| C-018 | Medium | V2 | source 275 requires Section 4 coverage; row corrections unverified |
| X-001 | Blocking-Decision | V2, V3 | |
| X-002 | Blocking-Missing | V2 | missing rejection evidence is established; "wholly absent" is not |
| X-003 | Blocking-Decision | V3 | |
| X-004 | Not-a-defect | none | H3 refusal precedes adoption |
| X-005 | Not-a-defect | V2, V3 | 205 incorporates all ten steps |
| X-006 | Note | none | |
| X-007 | Blocking-Decision | V2, V3 | |

**Shared assumptions (V2).** A-001 QUALIFY (checked against current reads; not historical immutability). A-002 REJECT (text tests prove wording, not observable behaviour; source 275 requires behavioural scenarios). A-003 QUALIFY (ordering findings hold when each checkpoint is evaluated after its task and declared prerequisites).

**Concessions (V2).** It overgraded C-004 by bundling it with blocking failures; its sync finding should say "no complete final verification step" because plan 21 already has a sync instruction; it missed the progress-write and intent-creation conflicts; "Drift" labels are inaccurate (C-012 is inherited from the design); missing behavioural evidence does not prove the implementation will violate the behaviour.

### V3 Advocate (sonnet, refactorer card)
**Position.** The Task 7 check (Tasks 7/8), the Task 2 check (Tasks 2/3) and the `cleanup.claim` precondition are Blocking-Decision. Task 2's `already`/`blocked` contradiction is real (V2's catch), and the plan has no AC-12 check (Blocking-Missing, V2). The H2 recheck, the H3 refusal point and the Task 14 scope clash are Medium. V3 overstates the `approval_event_id` half of R3-F1 and misses C-006 and C-008.

**Steelman of V1 and V2.** V1: most careful about what is specified versus what only looks broken; H3's text refusal precedes H6; it calls the `sets` ordering ambiguous, which is right for `approval_event_id`. V2: the only card to find the `already`/`blocked` contradiction and the missing lifecycle checks; grades dependency-order failures Blocking, which fits the rule; its weakness is breadth (R2-F5 rests on make gates no design line names, per V3).

**Verified facts (condensed).** Plan 109-111, 115, 121, 123 and `brief.py:76-78`: Task 7 check raises KeyError. Plan 117 and `test_brief.py:232-237`: the signature test goes red and is rewritten in Task 9. Plan 42, 50, 58, 71: `settled` reachable only after Tasks 3 and 4. Plan 44, 48, 49, 89 contradiction. Plan 58 allows only `error_code` as a same-state write; source 113, 145, 147 need `approval_event_id` and `cleanup.*` before H7; the plan never says `sets` apply with the transition. Source 145 (H3) before 148 (H6). `approval_record.py:115-116` maps `LockHeld` to `lock-held`; `cli.py:41-46` catches only `ApprovalError`. Source 219, 280: AC-12 argv snapshot with no plan test. Plan 21 versus 191.

**Per-point verdicts (V3).**

| id | grade | right | evidence |
|---|---|---|---|
| C-001 | Medium | V3 | Task 15 carries H2 by reference; behaviour not absent |
| C-002 | Medium | V3 | backstop only |
| C-003 | Blocking-Decision | V2, V3 | KeyError at Task 7's checkpoint |
| C-004 | Medium | V1, V3 | acknowledged window |
| C-005 | Blocking-Decision | V2, V3 | |
| C-006 | Blocking-Decision | V2 | |
| C-007 | Blocking-Decision (the `cleanup.claim` half only) | V3 mostly | `approval_event_id` can ride the `start-reserved` call |
| C-008 | Blocking-Missing (AC-12; AC-7 coordinator side Medium) | V2 | |
| C-009 | Medium | V3 | no design or acceptance line names the make gates |
| C-010 | Medium | V1, V3 | Task 14's specific text is the obvious intent |
| C-011 | Note | V1 | fail-safe |
| C-012 | Medium | V3 | |
| C-013 | Medium | V3 | |
| C-014 | Note | V3 | |
| C-015 | Note | V3 | |
| C-016 | Note | V3 | |
| C-017 | Note | none | handoff verbs handle a held lock |
| C-018 | Note | V3 (unverified) | |
| X-001 | Blocking-Decision | V2, V3 | |
| X-002 | Medium | V3 | |
| X-003 | Blocking-Decision (`cleanup.claim` half) | V3, partial | |
| X-004 | Medium | V3 | |
| X-005 | Not-a-defect | V2, V3 | |
| X-006 | Not-a-defect | none | card quality, not a plan defect |
| X-007 | Blocking-Decision | V2, V3 | |

**Shared assumptions (V3).** A-001 ACCEPT (lines match as read). A-002 QUALIFY (Task 18 proves wording and order only). A-003 QUALIFY (holds when tasks run in order and are checked at their own checkpoints).

**Concessions (V3).** R3-F1's "fails under any reading" is too strong for `approval_event_id`; V3 missed C-006 and C-008; its INF matrix claims (C-018) are unverified; R3-F2 and R3-F3 are right but not unique.

## Round 1 tally (orchestrator)
Agreement counts a point as agreed when at least 2 of 3 advocates give the same grade class (Blocking / Medium / Note or Not-a-defect).

| Point | Result after Round 1 | Agreement |
|---|---|---|
| C-001 | Blocking-Missing (V1, V2); V3 Medium | majority |
| C-002 | Medium or lower (V1, V3 Medium; V2 Not-a-defect) | majority |
| C-003 | Blocking-Decision | unanimous |
| C-004 | Medium | unanimous |
| C-005 | Blocking-Decision | unanimous |
| C-006 | Blocking-Decision | unanimous |
| C-007 | Blocking-Decision (scope: the `cleanup.claim` precondition) | unanimous |
| C-008 | Blocking-Missing | unanimous |
| C-009 | Blocking-Missing (V1, V2); V3 Medium | majority, disputed fact: does source 278 name the gates |
| C-010 | Medium (V1, V3); V2 Blocking-Safety | majority |
| C-011 | Note (V1, V3); V2 Medium | majority |
| C-012 | Medium | unanimous |
| C-013 | Medium (V1, V3); V2 Blocking-Decision | majority |
| C-014 | Note or lower | majority |
| C-015, C-016 | Note | unanimous |
| C-017 | Not-a-defect or Note | majority |
| C-018 | Note (V1, V3); V2 Medium | majority |
| X-001 to X-007 | follow their C points | as above |
| A-001 | QUALIFY (V1, V2); V3 ACCEPT | majority |
| A-002 | QUALIFY (V1, V3); V2 REJECT | majority |
| A-003 | QUALIFY | unanimous |
| S-001 to S-003 | not addressed by any advocate | unresolved |

Round 1 convergence: 28 of 31 diff points agreed (C 18, X 7, A 3; the three structural points S-001 to S-003 are unresolved) = 0.903.
Taxonomy gate: L1 (C-015, C-016), L2 (C-003, C-005, C-008 and others) and L3 (C-001, C-006, C-007 and others) all have addressed points.
Open facts for Round 2: (a) does source.md line 278 name the make and pytest gates (C-009); (b) does plan line 205 carry the H2 hash recheck anywhere in acceptance terms (C-001); (c) is Task 14's scope clash Safety, Medium or a Note (C-010); (d) is the intent-creation conflict Decision or Medium (C-013).

## Round 2: Rebuttals

Orchestrator-verified facts given to every rebuttal (read from the files): F1 source.md:278 names the gates `uv run pytest`, `make lint`, `make verify-sync`; the plan runs a focused test only (plan:137) and names `make sync-dev` as a precondition (plan:21). F2 plan Task 4 (plan:69-75) makes `mark(..., start-reserved)` create the start-intent and return `blocked/intent-exists` when it exists, while source H7 (source.md:149) has the coordinator create it with `publish_no_replace` and then mark; plan:205 says only "`pending` once plus the start intent". F3 plan:21 limits edits to three trees; Task 14 acceptance (plan:194) edits `docs/user-guide/commands.md` and the architecture reference. F4 source H2 (source.md:144) requires "each `inputs` hash equals the file now on disk"; plan:205 lists H2 only as "validate".

### V1 rebuttal (sonnet)
**Concessions.** C-002: over-graded; plan:205 puts eligibility and the `full-submit` refusal before `adopt-create`, Task 19 is a second guard. C-009: dropped from Blocking-Missing to Medium (a closing gate run is usually performed by the executor's own QA; no named decision rests on it). C-011: Medium to Note (source section 5, line 239, covers the crash window). A-002: REJECT is too strong, QUALIFY is right.
**Held position.** C-001 stays Blocking-Missing: plan:205 reduces H2 to "validate" and Task 15's acceptance (plan:208-211) tests no mismatch refusal; the behaviour is not absent in substance, but its required outcome is unchecked.
**Other.** C-010 Medium (documentation edits, obvious intent, no safety boundary). C-013 Medium (Task 15 is silent on who creates the file, so the plan is ambiguous, not contradictory). C-018 Note (matrix rows not in the plan file, unverified). No new defect; one Note: Task 14's "or is unchanged because it describes level none" lets an executor skip a line without proof.

| point id | final grade | evidence line |
|---|---|---|
| C-001 | Blocking-Missing | source:144 requires the hash match; plan:205 says "validate"; plan:208-211 test no mismatch |
| C-002 | Not-a-defect | plan:205 refusal precedes `adopt-create`; Task 19 is a backstop |
| C-009 | Medium | source:278 names the gates; plan:137 focused only; nothing named rests on it |
| C-010 | Medium | plan:21 versus plan:191, 194 |
| C-011 | Note | source:239 covers the crash window |
| C-013 | Medium | plan:69-75 versus source:149; plan:205 silent on the creator |
| C-018 | Note | unverified |
| A-002 | QUALIFY | text tests prove wording, not behaviour |

### V2 rebuttal (haiku)
**Concessions.** C-010 lowered from Blocking-Safety to Medium (plan:21 conflicts with plan:191, 194, but Task 14 itself authorises the documentation work; conflicting scope guidance, not an unauthorised action). C-011 Medium to Note (source:239 specifies reservation-based recovery, no second start). C-018 Medium to Note (no independently verified matrix error). A-002 REJECT replaced by qualification.
**Held positions.** C-013 stays Blocking-Decision: plan:205 imports all ten source steps "in order with their refusals"; source:149 has the coordinator create the intent before marking; plan:71 has `mark` create the same intent and return `blocked/intent-exists` when it exists; faithfully combining them blocks the first legitimate H7 mark and prevents H8; the plan must replace the source's separate creation step explicitly. C-009 stays Blocking-Missing: source:278 names all three closing gates, plan:137 runs a focused test only, and a missing explicitly named step satisfies Missing without a further decision dependency; V1's "executor QA usually does it" is not evidence that the gates are scheduled. C-001 stays Blocking-Missing for the missing mismatch-rejection check, not for absent H2 instructions. C-002 Not-a-defect. New defects: none.

| point id | final grade | evidence line |
|---|---|---|
| C-001 | Blocking-Missing | source:144 requires mismatch rejection; plan:208-211 and 239-244 schedule no such check |
| C-002 | Not-a-defect | plan:205 imports H3's refusal; source:145 precedes source:148 |
| C-009 | Blocking-Missing | source:278 names closing gates; plan:137 focused tests only |
| C-010 | Medium | plan:21 excludes trees that plan:191, 194 instruct editing |
| C-011 | Note | source:239 specifies reservation-based recovery |
| C-013 | Blocking-Decision | source:149 creates before marking; plan:71 blocks an existing intent; plan:205 imports the sequence |
| C-018 | Note | no verified matrix error establishes a plan defect |
| A-002 | Note (qualify) | plan:239 tests words and order; source:275 requires behavioural scenarios |

### V3 rebuttal (sonnet)
**Concessions.** C-009: conceded; F1 refutes the Round 1 premise; `make lint` and `verify-sync` appear nowhere in the plan, the only pytest run is the focused one at plan:137, so a step the design names is absent: Blocking-Missing ("the Missing test does not need a dependent decision"). C-002: Medium to Not-a-defect (plan:205 imports the H3 refusal, source:145 precedes 148, Task 19 is a backstop). C-007: stays Blocking-Decision, scope narrowed to the `cleanup.claim` half (plan:58 allows only `error_code` as a same-state write, plan:63 needs `cleanup.claim` before `start-reserved`, H5 runs while `handed-off`, source:149 lists only nonce and intent id for the mark; `approval_event_id` can ride the `start-reserved` call, so that half is not blocking).
**Held positions.** C-001 stays Medium: plan:205 carries H1 to H10 "with their refusals" and source:144 puts hash equality in H2, so the behaviour is carried by reference; the real gap is verification (plan:85 records hashes at create; plan:208-211 pin only verb names; Task 18 pins wording and order), an unchecked outcome, not a missing deliverable. C-013 stays Medium: plan:71 decides who creates the intent, plan:205 is silent ("`pending` once plus the start intent"), plan:85 lists no verb that creates an intent alone, so a literal follow of Task 15 gives pending, then mark, and the first start succeeds; it fails only if the executor copies source:149 into the contract text, and the fix is one clause in Task 15.
**Possible new defect (inherited, untraced, Medium until traced).** In H7, `pending` runs before the intent check (source:149, plan:205, plan:71), so the "intent exists, do not call `pending` again" refusal can fire only after a second `pending` has published a new nonce (INV-003). The orchestrator notes H6 `adopt-create` (source:148) already refuses a re-entry with `uncertain-launch` before H7, so the window is protected; recorded as a Note.

| point id | final grade | evidence line |
|---|---|---|
| C-001 | Medium | source:144 carried by plan:205; no mismatch test at plan:208-211 |
| C-002 | Not-a-defect | plan:205 imports the H3 refusal; source:145 precedes 148 |
| C-007 | Blocking-Decision | plan:58, plan:63, source:147 |
| C-009 | Blocking-Missing | source:278 names the gates; plan:137 focused only |
| C-010 | Medium | plan:21 against plan:191, 194 |
| C-013 | Medium | plan:71 decides the creator; plan:205 silent |
| C-018 | Note | unverified |
| A-002 | QUALIFY (Note) | plan:239 tests wording and order; source:275 |

## Round 2 tally (orchestrator)

| Point | Final positions (V1, V2, V3) | Result | Agreement |
|---|---|---|---|
| C-001 | Blocking-Missing, Blocking-Missing, Medium | Blocking-Missing | majority 2 of 3 |
| C-002 | Not-a-defect x3 | Not-a-defect | unanimous |
| C-003, C-005, C-006, C-007, C-008 | Blocking x3 (grades as Round 1) | Blocking | unanimous |
| C-004, C-012, C-015, C-016 | Medium / Note as Round 1 | Medium (C-004, C-012); Note (C-015, C-016) | unanimous |
| C-009 | Medium, Blocking-Missing, Blocking-Missing | Blocking-Missing | majority 2 of 3 |
| C-010 | Medium x3 | Medium | unanimous |
| C-011 | Note x3 | Note | unanimous |
| C-013 | Medium, Blocking-Decision, Medium | Medium | majority 2 of 3 |
| C-014 | Note, Not-a-defect, Note | Note | majority |
| C-017 | Not-a-defect, Not-a-defect, Note | Not-a-defect | majority |
| C-018 | Note x3 | Note | unanimous |
| X-001 to X-007 | follow their C points (X-005 Not-a-defect; X-006 Note) | as C points | as C points |
| A-001 | QUALIFY, QUALIFY, ACCEPT | QUALIFY | majority |
| A-002 | QUALIFY, QUALIFY (Note), QUALIFY (Note) | QUALIFY | unanimous |
| A-003 | QUALIFY x3 | QUALIFY | unanimous |
| S-001 to S-003 | not addressed by any advocate; judge adjudicates as form-only | Note | judge |

Convergence after Round 2: 28 of 31 diff points agreed by at least 2 of 3 advocates (C 18, X 7, A 3) = 0.903; the three structural points are adjudicated by the judge as Notes and not counted as agreed. Threshold 0.80: met.
Taxonomy gate: L1, L2, L3 all covered. Invariant probe gate: pending (Round 2.5).
