# Adversarial Debate Transcript

## Metadata

- Depth: standard (Round 1, Round 2, Round 2.5 invariant probe)
- Rounds completed: 2 (Round 1, Round 2) plus the Round 2.5 invariant probe
- Convergence threshold: 0.80 (computed 0.76)
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (one per reviewer card: V1 sonnet class, V2 haiku class, V3 opus class; advocates are general-purpose agents run read-only)
- Taxonomy levels: L1 surface (S-001, S-002, S-003, C-015), L2 structural (most C-points), L3 state mechanics (C-002 ledger creation, C-005 not-built line writer, C-010 backlog rule, C-012 Approved guard, A-001)

## Round 1: Advocate Statements

### Variant 1 advocate (reviewer card 1, analyzer; sonnet class)

Position: its core catches hold on the code and design text (C-002, C-010, C-001, C-004). Its grading is too soft on C-003 and C-006, and it missed real defects that V2 (C-012, C-013) and V3 (C-005) found. V3's Blocking on C-004 and V2's on C-014 are not supported.

Steelman: V2's strength is acceptance-line consistency (Plan:279 versus Plan:276 and Design:883) and the wrong-module catch (`ALLOWED_STATUSES` at `predicates.py:435`; `launch.py` has `READY_STATUS` 81, `STAGE_OF_STATUS` 72, `PIPELINE_ARGS` 99). V3's strength is scope fidelity against "nothing else" and "do NOT build I-3" (Task 28 `--base` case; no writer for the "not built" line; orphaned Task 16 check).

Verified strengths: C-002 confirmed in `merge_cmd.py:65-70, 101-104` and `ledger_cmd.py:36, 74, 94, 112`; C-010 confirmed at Design:325 against Plan:276, 280; C-001 confirmed at Design:607, 621, 453, 166-167; C-004: the request says "the approver's move ruling stays", Plan:26 builds the kind, Design:883 puts the iteration row in an I-1 test, Plan:276 defers the addendum to I-3, and I-1 has no `apply`, so no move row is written.

Weaknesses of others: V3 reads half of one request sentence on `move`; V3's C-007 over-graded (the turn-end test passes vacuously with the command absent); V3 has 7 of 15 rows Blocking and misses C-010, C-011, C-012, C-013; V2's C-014 is over-literal (Plan:23 narrows the rule to the pull request base; the design's own sample fixture uses `develop` and `main`); V2 is thin, labels every row MEDIUM, and its counts do not add up.

Concessions: C-003 Medium understates it (Design:927 puts the case in I-3; Design:864 also lists it, so the design contradicts itself); C-006 missed that Task 28's list omits the key/count/name rule; missed C-005, C-012, C-013; C-011 partly right (Plan:201, 204 already name `E-ITER-REVIEW-CAP`; the gap is the wait text and the exit-5 path for `brief` and `ruling approve`); C-010 grade could be Medium (Plan:276 points to design 7.1 and 11.1).

| Point | Verdict | Conf. |
|---|---|---|
| C-001 | Blocking (Missing), all agree | 85% |
| C-002 | Blocking (Decision) | 80% |
| C-003 | V3 right, Blocking (Decision) | 60% |
| C-004 / X-001 | V1 right: I-1 scope, Note (Medium at most) | 70% |
| C-005 | V3 right, Blocking (Missing) | 65% |
| C-006 | V3 better (Medium to Blocking) | 60% |
| C-007 | Medium to Note | 65% |
| C-009 | V1's Note closer | 55% |
| C-010 | real omission; Blocking vs Medium 60% | 60% |
| C-012 | V2 right, Blocking (Decision) | 70% |
| C-013 | real; lean Medium | 55% |
| C-014 / X-002 | V3 right, not Blocking | 70% |
| C-017 | Medium to Note | 55% |

Shared assumptions: A-001 QUALIFY (C-001 holds as Missing whether or not verbs are wave-gated; not verified whether the driver gates verbs); A-004 QUALIFY (checked `predicates.py:435`, `launch.py` names, Design:612 against `merge_cmd.py`; other cited files not re-read).

### Variant 2 advocate (reviewer card 2, qa; haiku class)

Position: card 2 adds two strong findings the others missed (contradictory approval acceptance line; wrong module for the allowed-Status list). Its shared ordering finding holds. Its severity labels and coverage totals are unreliable and it misses several substantive findings.

Steelman: V1's strength is naming every operating rule a plan can omit (premature ledger creation; the backlog rule). V3's strength is that the first increment must stand alone without quietly building later increments (publication test; missing writer of the unbuilt-wave line; extra status reports; the move ruling conflict).

Verified strengths: C-012 (Plan:276, 279; Design:349, 883): Blocking (Decision); C-013 (Plan:287 against `predicates.py:435-442`; no occurrence in `launch.py`): Blocking (Decision) defensible; C-001 holds without assuming strict wave gating; C-014: Plan:123 names `issue-12-words` while the request says never hardcode a branch name into any test.

Weaknesses of others: both others miss C-012 and C-013; V1 understates C-003 (a removed or postponed named acceptance check is Blocking); V3's C-006 overstated (the rule exists in Task 16; V1's Note better); V1's move conclusion too categorical.

Concessions: misses the ledger, not-built writer, backlog rule and status-reports scope; its blanket MEDIUM column contradicts its four Blocking grades; coverage totals do not add up; withdraws the coverage-matrix omission (C-015) as unverified (it could not read the matrix); the branch finding must stay narrow.

| Point | Verdict | Conf. |
|---|---|---|
| C-001 | all three: Blocking (Missing) | 97% |
| C-002 | V1 and V3: Blocking (Decision) | 99% |
| C-003 | V3: Blocking (Decision) | 98% |
| C-004 / X-001 | V3 stronger: Blocking (Decision); reconcile with the standing decision | 86% |
| C-005 | V3: Blocking (Missing) | 93% |
| C-006 | V1: Note | 98% |
| C-007 | V3: Blocking (Decision), narrowly | 94% |
| C-009 | V1: Note | 90% |
| C-010 | V1: Blocking (Missing) | 96% |
| C-012 | V2: Blocking (Decision) | 99% |
| C-013 | V2: Blocking (Decision) | 97% |
| C-014 / X-002 | V2's literal reading: Blocking (Decision) | 88% |
| C-017 | V3 right, Blocking (Decision) fits better than Medium | 94% |

Shared assumptions: A-001 QUALIFY (no basis for claiming every command is mechanically barred; finding survives as a missing supported producer-before-review sequence); A-004 QUALIFY (checked watcher constant location and ledger creation agree; not every older citation verified).

### Variant 3 advocate (reviewer card 3, refactorer; opus class)

Position: strongest on scope and sequencing; the only card that catches the I-3 items built into I-1 (the `--base` case, the `move` ruling) and the missing writer of the "not built" line. Graded one row too high (C-007) and missed C-010, C-012, C-013.

Steelman: V1 found the backlog rule (Design:325), traced ledger creation to the engine, and is right that Task 6 needs the plan hash from Task 4 (Plan:83, 89); on `move` its best argument is that the I-1 row builds plan-writes for all ten kinds and the planning cases of `test_never_overwrite.py` (Design:925, 883). V2 asked whether each acceptance line can pass, and found C-012 and C-013.

Verified strengths: C-003 (Plan:332 versus Plan:335 and Design:927); C-004 (source.md lists "move ruling" under "Do NOT build ... I-3"; Design:927 lists "the `move` ruling and its addendum" under I-3; Design:59 calls "the approver's move ruling stays" a working assumption, a design ruling and not a build order; Plan:85, 276, 279 build it); C-005 (a search finds "not built in this version" only at Plan:25, 64, 101, 308, 332, and no task writes it); C-002 (merge_cmd.py:43-49, 64-70, 103-104; ledger_cmd.py:36, 74, 94, 112); C-006 (Design:547 requires the key/count/name case; Plan:332 omits it; Plan:205 names Task 29); C-001 (Design:607, 166-167, 621); Design:612 matches `ledger.py:391-395`, Design:325 matches `predicates.py:435`.

Weaknesses of others: V1 grades C-003 Medium though Plan:332 states the check unconditionally and Design:927 assigns it to I-3; V1 on `move` cites only Design:883 and ignores the request's do-not-build list and Design:927; V1 grades C-006 a Note but missed the absent case; V1 missed C-005, C-012, C-013; V2 labels every row MEDIUM; V2 missed C-002; V2 over-grades C-013 (the fix changes the file the test reads, not the acceptance check; Design:886 already names `predicates.py`) and C-014 (made-up pattern fixture, not a resolved base).

Concessions: missed C-010 (Blocking, Missing), C-012 (Blocking, Decision), C-013 (Medium); C-007 over-graded (Task 30 runs `make test`, so it is Medium); row 2's I-2 consequence is inference and is dropped as evidence; row 4's Blocking rests on the omission from Task 28; missed that Task 6 needs Task 4.

| Point | Verdict | Conf. |
|---|---|---|
| C-001 | all three: Blocking (Missing) | 90% |
| C-002 | V1 and V3: Blocking (Decision) | 85% |
| C-003 | V3: Blocking (Decision) | 70% |
| C-004 / X-001 | V3: Blocking (Decision), or ask the person | 65% |
| C-005 | V3: Blocking (Missing) | 75% |
| C-006 | V3's grade right because of the case missing from Task 28; the wrong number alone is a Note | 65% |
| C-007 | Medium, not Blocking | 70% |
| C-009 | Medium (false for I-1; conflicts with Plan:25) | 60% |
| C-010 | V1: Blocking (Missing) | 75% |
| C-012 | V2: Blocking (Decision) | 70% |
| C-013 | Medium, not Blocking | 65% |
| C-014 / X-002 | not Blocking; at most a Note | 60% |
| C-017 | Medium | 65% |

Shared assumptions: A-001 QUALIFY (Task 7 at Plan:97 does not stop a verb running before its wave; C-001 stays Blocking either way: running `plan-writes` first also needs `live` first, and running it after changes the plan hash and makes the review stale); A-004 QUALIFY (spot checks hold; the one mismatch, Plan:287 putting `ALLOWED_STATUSES` in `launch.py`, was introduced by the plan, not the design).

## Round 1 convergence check (orchestrator)

Per-point tally of the 13 debated points (winner by at least 2 of 3 advocates):

- Unanimous: C-001, C-002, C-003 (V1 advocate concedes), C-005, C-010, C-012
- Majority (2 of 3): C-004 / X-001 (V3 wins: advocates 2 and 3; advocate 1 dissents), C-006 (V3's grade: advocates 1 and 3; advocate 2 dissents), C-007 (Medium: advocates 1 and 3; advocate 2 dissents), C-009 (Note: advocates 1 and 2; advocate 3 says Medium), C-013 (Medium: advocates 1 and 3; advocate 2 dissents), C-014 / X-002 (not Blocking: advocates 1 and 3; advocate 2 dissents), C-017 (Medium: advocates 1 and 3; advocate 2 dissents)
- Split: none
- A-001, A-004: all three QUALIFY (unanimous)

Taxonomy coverage: L2 and L3 points were debated; L1 (S-001, S-002, S-003, C-015) was not addressed by any advocate. Convergence is blocked by the taxonomy gate until L1 is covered, so Round 2 carries a forced-level instruction for L1.

## Round 2: Rebuttals

Run sequentially in input order; each advocate read the Round 1 transcripts and the earlier rebuttals. The surface-level points S-001, S-002, S-003 and C-015 were added to every Round 2 prompt after the Round 1 taxonomy gate found L1 uncovered (forced round).

### Variant 1 rebuttal (sonnet class)

Replies: concedes C-003 (Plan:332 asks for a `--base` case that Design:927 puts in I-3; Design:864 also lists it, so the design contradicts itself), C-006 (Task 28's list at Plan:332 and Design:864 omit the key/count/name rule; only Design:547 has it), C-005, C-012 and C-013 (all three re-checked and confirmed), and partly C-011 (Plan:201, 204, 332 already cover the error code, the cap refusal and the four waits ending in `DECISION NEEDED:`). Rejects V2's Blocking grades on C-007 and C-014.

Settled points:
- X-001 / C-004: withdraws "no I-1 task could write a move row" (Task 6 accepts the kind; Task 23 reads rulings). The `move` kind (Plan:85) and the `moved` selection reason (Plan:223) are clearly I-1. The Iteration-row clauses in Plan:276 and Plan:279 are contested (request and Design:927 say I-3; Design:883 says I-1). Verdict: a scope question that needs a person's ruling; Blocking (Decision) for those two clauses only, about 60%.
- C-006: V3's grade stands (the rule is present only as an acceptance line in Task 16, which names the wrong task).
- C-007: `test_turn_end_marker.py` scans whatever files exist (tests/skills/test_turn_end_marker.py:25, 128-149) and passes with the command absent; the fault is only the wording "with the new skill and command present" (Plan:337).
- C-009: trivially true in I-1 because Plan:25 and Plan:101 say unbuilt-wave verbs are not registered.
- C-013: `ALLOWED_STATUSES` is at `predicates.py:435`; `launch.py` has only `READY_STATUS`, `STAGE_OF_STATUS`, `PIPELINE_ARGS` (lines 72, 81, 99); Plan:287 puts all four in `launch.py`; Design:886 and Plan:33 name `predicates.py`.
- X-002 / C-014: the request's own clause ties the rule to the pull request base; `issue-12-words` is match-test data for a configured pattern.
- C-017: design ambiguity (Design:927 lists "--status reports" under I-3, Design:925 lists "wave 13 with the status verb" under I-1); the plan follows Design:110 and 459.

Forced L1: S-001 review-record defect only (read the grade, not the label); S-002 neither; S-003 review-record defect (counts unauditable, no plan grade changes); C-015 review-record defect that does not matter (the matrix is auto-inferred; INF-002 is unmapped although Tasks 10 and 11 cover it).

Final grades proposed: C-003 Blocking (Decision); C-004 Blocking (Decision) for the Iteration-row clauses only; C-005 Blocking (Missing); C-006 Blocking (Missing) (Medium if Plan:205 is counted as stating it); C-007 Note; C-009 Note; C-011 Medium; C-013 Medium; C-014 Note; C-017 Note.

Not checked: the cards themselves (S-001 to S-003 rest on the diff analysis); the design-sample branch names; whether the driver gates verbs by wave.

### Variant 2 rebuttal (haiku class)

Concedes: the blanket MEDIUM column and the unreconciled counts (review-record defects); that its original card omitted the ledger creation, the not-built line writer, the backlog rule and the status-report scope; C-007 (the scanner at tests/skills/test_turn_end_marker.py:128-149 scans existing files and does not need the command; Plan:337 is premature wording and Plan:353 later runs the full suite); C-013 down to Medium (Plan:287 is a wrong pointer; the check's pass condition is unchanged); C-015 stays withdrawn.

Retains: C-012 Blocking (Decision) (Plan:276 excludes all four watcher pieces for an already-approved issue; Plan:279 requires a re-read row for every listed piece including `Approved`; Design:883 preserves the exception); C-014 Blocking (Decision), narrowly (source.md:1 says "Never hardcode a branch name into any skill or test"; the clause after the colon does not exempt match-test data; it concedes the fixture is synthetic and not a production base).

On X-001: Design:883 holds the move-row assertion inside a test covering planning and writing; Design:925 assigns only its planning cases to I-1; Design:927 assigns the move ruling to I-3; so line 883 does not settle ownership, and the operative clauses at Plan:276 and 279 need a scope ruling.

Forced L1: S-001 review-record defect; S-002 neither; S-003 review-record defect; C-015 review-record defect (withdrawn).

Final grades proposed: C-003 Blocking (Decision); C-004 Blocking (Decision); C-005 Blocking (Missing); C-006 Note (Plan:205 already requires the rejection check; the wrong task number is a label error); C-007 Note; C-009 Note; C-010 Medium (Plan:276 incorporates section 7.1 by reference, but the cause list and Plan:280 tests do not make the case explicit; withdraws "absent in substance"); C-011 Medium; C-012 Blocking (Decision); C-013 Medium; C-014 Blocking (Decision); C-017 Blocking (Decision) (Plan:308 and 312 require per-call reports that Design:927 reserves for I-3).

Not verified: the coverage matrix (its read failed in the advocate's run).

### Variant 3 rebuttal (opus class)

Concedes: C-007 is a Note (the scanner at tests/skills/test_turn_end_marker.py checks whatever files exist; only the wording "with the new skill and command present", Plan:337, is premature); C-009 is a Note (unbuilt verbs are not registered and exit 2, Plan:25, Plan:101, so the refusal clause is empty); C-013 Medium (Plan:287 wrong pointer; Design:886 correct); C-014 / X-002 Note (made-up match data for a configured pattern, Plan:119, Plan:123; suggests building the string from the fixture config's pattern); its Round 1 over-grading (7 of 15 rows Blocking); misses of C-010, C-012, C-013.

Settles:
- X-001 / C-004: source.md:1 lists "the approver's move ruling stays" (a design decision) and separately lists "move ruling" under "Do NOT build ... I-3" (a build order); Design:927 puts "the `move` ruling and its addendum" in I-3; Design:662 defines the effect as an iteration row plus an addendum; Plan:276 splits the two with no basis in the design. What stays in I-1: the `move` kind as a recorded ruling (Plan:26, Plan:85) and the `moved` selection reason (Plan:223). What goes: the move-row clause in Plan:276 and the move clause in Plan:279. Verdict Blocking (Decision) for those two clauses only; a person's ruling can keep the row in I-1.
- C-006: Design:547 requires the key/count/name refusal; Plan:332's list does not contain it; `check_no_literals` (Plan:23) covers people, logins, organizations, repositories, Project numbers, iteration titles and branch names, not issue keys or counts; a search of tests/skills finds no reusable function; Task 16 runs before Task 28 exists. Blocking (Missing); the wrong task number alone would be a Note.
- C-010: Plan:276 says "Implement design sections 7.1 and 11.1" but gives a closed list of no-`approved` causes without the planned-`backlog` case (Design:325); Plan:280 tests only the Status-from-empty-or-Backlog rule while Design:884 requires one case per rule and per closed reason. Blocking (Decision); rejects V2's move to Medium.
- C-017: Design:925 puts "wave 13 ... with the status verb" in I-1; Design:927 puts "--status reports" in I-3; but Design:459 binds the verb to `--status` and Design:110 says `--status <run-id>` writes one report from live reads, so the design contradicts itself; no named decision rests on it. Medium (record the choice, or drop the per-call file and the "new status file per call" case at Plan:312).

Forced L1: S-001 review-record defect; S-002 neither; S-003 review-record defect; C-015 review-record defect (withdrawn; "Read all" is a reading instruction).

Final grades: C-003 Blocking (Decision); C-004 Blocking (Decision) for two clauses; C-005 Blocking (Missing) (Plan:25 has `ends_8()`, `ends_11()` and `ends_12()` read the line; Plan:308 and 311 write only the different line `wave <n> is not built`); C-006 Blocking (Missing); C-007 Note; C-009 Note; C-010 Blocking (Decision); C-011 Medium; C-012 Blocking (Decision); C-013 Medium; C-014 Note; C-017 Medium.

Defects to repair before /sc:implement (advocate 3's list):
- Tasks 16, 17, 23 (C-001): state the order `live` and `plan-writes` before `prepare qa --target plan`; Task 16 depends on Task 23 or uses a fixture apply plan; a later `plan-writes` run marks the review stale.
- Task 16 (C-002): drop "creates the ledger at round 1"; the first `superclaude review merge` (Task 17) creates it with the cap of 3.
- Task 28 (C-003): remove the `--base <resolved pr_role branch>` publish-step case.
- Task 23 (C-004): delete the move-ruling `iteration` row (Plan:276) and its test clause (Plan:279); keep Plan:26 and Plan:85; a recorded `move` ruling is ignored or reported as not built.
- Task 26 or Task 7 (C-005): write `wave <n> not built in this version` into record.md for waves 8, 11 and 12 and test it.
- Tasks 28 and 16 (C-006): add the key/count/name paired negative to Task 28's protocol test; change "Task 29" to "Task 28" at Plan:205.
- Task 23 (C-010): add "planned Status is backlog" to the no-`approved`-row list with its own case.
- Task 23 (C-012): replace the `Approved` re-read-row clause at Plan:279 with "an already-approved issue gets none of the four watcher pieces" (Design:883).

Not re-read: Plan:64 and the engine files (merge_cmd.py, ledger_cmd.py); C-001, C-002, C-005 rest on Round 1 citations that all three advocates confirmed.

## Round 2.5: Invariant probe

See invariant-probe.md: 17 findings, 6 HIGH UNADDRESSED (INV-001, INV-002, INV-003, INV-007, INV-014, INV-015); all six were folded into merged findings B-1, B-5, B-9 and B-10.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| C-001 | all variants | 95% | Wave 9 review candidate holds apply-plan.tsv, a wave 10 output (Design:607, 621, 453). Blocking (Missing). |
| C-002 | V1 and V3 | 90% | review merge creates the ledger (merge_cmd.py:101-108); no creating command exists (ledger_cmd.py). Blocking (Decision). |
| C-003 | V3 | 90% | Plan:332 against Design:927; V1 conceded. Blocking (Decision). |
| C-004 / X-001 | V3 | 70% | Request lists move ruling under I-3; Design:927 puts ruling and addendum in I-3; Design:883 is one list covering planning and writing. Blocking (Decision), for the two clauses; a person may rule otherwise. V1 dissented in Round 1 and moved to Blocking (Decision) for the clauses in Round 2. |
| C-005 | V3 | 90% | No task writes the line (Plan:25, 64, 308, 332). Blocking (Missing). |
| C-006 | V3 | 75% | Rule present only as a Task 16 acceptance line naming the wrong task; absent from Task 28 (Design:547). Blocking (Missing). V2 dissented (Note). |
| C-007 | V1, V3 (V2 conceded) | 90% | The scanner passes without the command file. Note. |
| C-009 | V1, V2, V3 | 85% | Empty clause in I-1. Note. |
| C-010 | V1, V3 | 70% | Design:325 against Plan:276, 280. Blocking (Missing). V2 moved to Medium in Round 2. |
| C-012 | V2 | 85% | Plan:279 against Plan:276 and Design:883. Blocking (Decision). |
| C-013 | all variants | 85% | Wrong pointer; check unchanged. Medium. |
| C-014 / X-002 | V1, V3 | 70% | Match-test data for a configured pattern. Note. V2 dissented (Blocking, narrowly). |
| C-017 | V3 | 55% | Design contradicts itself (Design:110, 459 against 927). Medium. V1 said Note, V2 Blocking. |
| S-001, S-002, S-003, C-015 | all variants | 90% | Review-record defects or neither; no plan grade changes. |
| A-001, A-004 | all variants | 100% | QUALIFY. |

## Convergence Assessment

- Points resolved: 22 of 29 (S-001, S-002, S-003; C-001 to C-007, C-009 to C-015, C-017; X-001, X-002; A-001, A-004)
- Alignment: 0.76 (over the 15 debated C-points plus the S, X and A points; unanimous on 9 of the 13 originally debated points, 2-of-3 majority on 4)
- Threshold: 0.80
- Status: BLOCKED_BY_INVARIANTS (6 HIGH UNADDRESSED invariants) and below threshold; no Round 3 at depth standard
- Unresolved points: C-008, C-016, C-018, C-019, C-020, C-021, C-022 (each raised by one reviewer; no advocate addressed them; graded by their source card)
