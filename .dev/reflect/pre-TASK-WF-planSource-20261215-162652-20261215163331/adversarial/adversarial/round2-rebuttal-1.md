### Variant 1 Rebuttal (Round 2)

**1. Answers to variant-2's criticisms of variant-1**

- Variant-1 missed the `fresh-session` search conflict (C-005): conceded. Task 11 tells the implementer to "assert `--fresh-session` is absent" (plan:173); its acceptance requires a search of `src/` and `tests/` to find no `fresh-session` text (plan:180). The obvious test `assert "--fresh-session" not in argv` fails the search. Valid and blocking. Fixing it means rewording the check at plan:180, for example limiting it to `src/` or allowing the negative test.
- Variant-1's F4 "says it can fail, so it should be blocking": rejected, see C-004 below. The wording "can fail" invited that reading.
- Variant-1's F1 overcounted the tests that pin `--enabled`: conceded. test_allowlist_asks.py:119-121 feeds `"--enabled"` in as a bad workspace value. F1 still stands on test_asks.py:573 and test_sentinel_pins.py:155.
- Variant-1's F3 is inferred: conceded; see section 4.
- Variant-1 did not read Tasks 1 and 2: already disclosed at variant-1:80.
- Variant-1's claim about the T1 card's line numbers is false: conceded; see X-003.
- "All three blocking findings sit in Task 12": that is where the defects are; it is not a weakness of the review.

**2. The seven disputed points**

- C-004 (the defect itself): both-valid. X-001 (is it blocking): variant-1.
  - Read plan:68-110. The plain text does contradict itself. Task 4 has "the same answer function" write the record on a first-seen `keep` (plan:72, :77). Task 5 calls that same function "A pure function: it writes nothing" (plan:87) and asserts no write (plan:95).
  - A single implementer can still pass every check after Task 6 lands: Task 5's test (`test_coordinator_standing_decide_idle.py`, plan:92) only feeds inputs where no terminal is connected, and the first-seen write needs a connected terminal, so it never fires there. Task 6 offers "a small `waiting.py` it imports" (plan:101); putting the `waiting_since` and `last_alert` writes there keeps the idle test true when Task 9 re-runs `tests/cli/` (plan:150).
  - So this is an unstated design boundary, not a check nobody can pass. Same class as F5 and F6, which both cards treat as non-blocking. The difference from C-005: there the obvious implementation fails and the plan offers no way out; here the plan itself names the way out.
  - Grade: MAJOR, should be fixed before execution, not blocking.
- C-008 and X-002 (the `owned --help` check): variant-1, low value. Plan:149 promises "Task 10 extends it". Task 10's acceptance (plan:163-167) contains no `--help` check. The only later `--help` check is plan:220, and it covers `decide --help` only. The plan makes a promise it never keeps. Scoping the Task 9 check to four commands "until then" is fine; leaving the promise unbacked is a minor defect: Task 10's own test exercises `owned`.
- C-009 (the case-sensitive title follow-up): variant-1, low value. source.md:196 says the follow-up is "listed as a follow-up in the report". New evidence: no section of source.md is a report or a follow-up list (headings grepped). The other follow-ups aimed at the Coder side (source.md:75, the resume-by-id launch; source.md:76, the deploy order) are routed into Task 14 (plan:215). The plan has no report task; Task 14 is its only channel to the Coder coordinator, and this follow-up is missing from it. Real but minor.
- X-003 (do the T1 card's line numbers match the plan): variant-2. T1 card line 21 cites tasklist:144, :149 and :163-167, and line 32 cites :186-193. On disk plan:144 is "Depends on: Task 7", plan:149 is the `--help` check, plan:163 is the "Acceptance criteria:" heading with the bullets at 164-167, and plan:186-193 is Task 12's body and acceptance. All match. Variant-1's statement at variant-1:13 is false.
- X-006 (does variant-2's F3 cross the spec's boundary on editing the Coder repository): both-valid; "variant-1" withdrawn. Variant-2's F3 (variant-2:20, :28) says it is "a coverage-accounting defect, not evidence that all those behaviours are absent from the plan". The spans it names, source.md:193-199, are requirements on the interface document, which Task 14 must carry. A coverage-matrix row pointing them to Task 14 would not edit the Coder repo, so source.md:3 is not breached.

**3. New evidence**

- source.md has no "report" or follow-up section. Coder-facing follow-ups are listed at :75-76 and carried into Task 14.
- The T1 card's citations, checked one by one against plan lines 144, 149, 163-167 and 186-193.
- plan:220 checks only `decide --help`.
- test_allowlist_asks.py:123 requires the control policy to refuse `["automations","remove","--id","x","--json"]`. If Orca's real removal command takes `--id`, adding it to the control policy breaks that test whatever placeholder pattern is used. Task 12's list of tests to keep true (plan:186) does not mention it. This matters for F3 below.

**4. F3 and C-005**

- F3 (the migration command in the control policy): accepted as non-blocking, graded MAJOR. The paid harness removes the job with a positional id (`automations remove <id>`, harness.py:618). A control-policy entry with a strict id pattern, instead of `[^-].*` (policy.py:31), would not admit the harness's recorded argv `"<arg>"`; it also would not admit the `--id` form refused at test_allowlist_asks.py:123. Both instructions at plan:186 can then hold. The conflict depends on the command's real shape, which source.md:208 says is unverified. The plan should still name test_allowlist_asks.py:123 among the tests to keep true.
- C-005: valid and blocking, as conceded in section 1.

**Updated scorecard:** C-004 both-valid; X-001 variant-1; C-008 variant-1; X-002 variant-1; C-009 variant-1; X-003 variant-2; X-006 both-valid.

Not checked: whether `test_coordinator_standing_owned.py` calls `owned` through the top-level command line or the group alone, or whether `orca automations remove` actually takes `--id`. Nothing was run.
