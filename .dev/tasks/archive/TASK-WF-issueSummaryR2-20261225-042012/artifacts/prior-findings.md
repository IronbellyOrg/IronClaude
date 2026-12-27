```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.80
citations_total: 89
citations_revalidated: 89
citations_dropped: 1
citations_inferred: 1
citation_budget_policy: full
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the second review of the work plan for issue 1170 (standing order O1, the owner's rule that a plan which passed its review is built without asking, trusts a review result file that the worker itself can write). The first plan failed its review and was rebuilt once; this report reviews the rebuilt plan. Two reviewers on different models read it against the issue summary, a structured debate merged their cards, and every cited line was read again. Verdict: FAIL, with 3 blocking findings.
What each answer does: No answer needed for this report. The 3 blocking findings are repaired on a copy of the plan and the repaired plan is reviewed again. The three questions already sent to the owner (which review source the order trusts, how strong the limit on the worker must be, whether the unattended build's check is also covered) stay open; nothing that depends on them is built.
Risks: Finding M3 asks for a rule (a review result that dropped some of its evidence is not a pass) whose underlying risk is read from the review rules and was not proven by a run. The reviewers' model identity is the one asked for, not one observed, so their independence is assumed, not proven.

In this report PLAN is `.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-032704/TASK-WF-issueSummaryR2-20261225-032704.md`, SPEC is `.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-032704/source.md`, SKILL is `src/superclaude/skills/sc-reflect-protocol/SKILL.md` and CONTRACT is `src/superclaude/core/WORKER-CONTRACT.md`. `plan-check` is the command the plan builds; "result file" is the `return-contract.yaml` the review writes.

## Coverage

- Parsed requirements: 1 (REQ-1170001, SPEC:52), mapped to Tasks 2, 3 and 4 by their `Covers:` lines (PLAN:50, PLAN:98, PLAN:117). `coverage_pct` 1.0.
- With the 21 inferred requirements: 15 of 22 mapped by the text matcher. `coverage_pct_union` 0.6818. Unmapped by the matcher: INF-005, INF-007, INF-008, INF-011, INF-017, INF-020, INF-021; reviewer 2 read all seven against the plan and found each covered in substance.
- `coverage_degraded: parsed-sparse` (21 inferred rows against 1 parsed row), which forced the second review tier.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Make standing order O1 (the owner's rule that a plan which passed review is built without asking) take the review result only from a source the worker cannot write." | SPEC:31 | match (kept) |
| INF-002 | "The planned plan-check command should read only that source." | SPEC:31 | match (kept) |
| INF-003 | "A test should show that a result file written by the worker does not start `/sc:implement`." | SPEC:31 | match (kept) |
| INF-004 | "Replace the standing order's on-disk pass requirement with the trusted coordinator-run result and make the plan-check instructions use only that source." | SPEC:19 | match (kept) |
| INF-005 | "Run the review under coordinator control, accept only its direct result for the exact reviewed plan, and refuse approval on errors or changed plan content; do not build the rest of issue 716." | SPEC:20 | match (kept) |
| INF-006 | "Add a proposed new test file proving a worker-written passing result cannot permit implementation, while a genuine coordinator review can; cover failed or missing results and a changed plan." | SPEC:21 | match (kept) |
| INF-007 | "Update the existing contract checks to require the trusted review source instead of merely reading a passing file, and run the affected checks." | SPEC:22 | match (kept) |
| INF-008 | "The coordinator acts on the run it just made, not on a file it finds later, and compares the plan text again just before the build is sent." | SPEC:63 | match (kept) |
| INF-009 | "No new limit is placed on the worker, and the launch-level guard is not changed. The order's text states the limit: all sessions run under one user account, so this makes a forged pass harder, not impossible." | SPEC:64 | match (kept) |
| INF-010 | "`src/superclaude/core/WORKER-CONTRACT.md` line 545 also says the coordinator passes only its own review's report. The implement skill is left alone, and a follow-up issue text is drafted for the coordinator to file." | SPEC:65 | match (kept) |
| INF-011 | "An owner answer that differs from an assumption stops the run with a report before any product file is edited; the plan does not carry a second branch." | SPEC:67 | match (kept) |
| INF-012 | "Fix: tie the accepted result to the coordinator's own review run, name the review command that produces it and the format it has, add a test in which a passing result written by the worker outside its own worktree is refused, and write no limit into the order that no task builds and tests." | SPEC:71 | match (kept) |
| INF-013 | "Fix: a task writes that step into the coordinator's plan approval page, with a check." | SPEC:72 | match (kept) |
| INF-014 | "Fix: one rule that an answer outside the listed options, or answers that contradict each other, stops the run with a report." | SPEC:73 | match (kept) |
| INF-015 | "The follow-up issue text must carry them: the byte-identical copies under `plugins/superclaude/skills/sc-implement-protocol/` (`tests/skills/test_implement_unattended.py` lines 1004 to 1037), the closed reason list `GATE_REASONS` in `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` (lines 466 to 469) with the reason table of `refs/unattended.md` (lines 50 to 61) and the test file `tests/skills/test_implement_unattended_report.py`, and the rule that a matching report from a place other than the chosen source is refused, with a test." | SPEC:74 | match (kept) |
| INF-016 | "`src/superclaude/core/WORKER-CONTRACT.md` line 68 restates the order ("after a plan passed review on disk (standing order O1)") and was not edited (M7)." | SPEC:78 | match (kept) |
| INF-017 | "Decide what can be built before any product file is edited." | SPEC:79 | match (kept) |
| INF-018 | "`tests/skills/test_coordinator_protocol.py` line 531 pins the words "read that passing result itself" on the plan approval page and was not named (M9)." | SPEC:80 | match (kept) |
| INF-019 | "Quote only the owner's own words as the owner's." | SPEC:81 | match (kept) |
| INF-020 | "A task waits only for the answers it uses." | SPEC:82 | match (kept) |
| INF-021 | "`tests/skills/test_implement_unattended.py` line 811 is an entry in a list of old base lines; do not edit it (M13)." | SPEC:87 | match (kept) |

## Findings

Source: the merged card `.dev/reflect/pre-issueSummaryR2-20261225033136/adversarial/merged-card.md` (debate agreement 0.86, base card reviewer 1). Grades: Blocking, Medium, Note.

### M1. Blocking (Decision): the check relies on a field the review model often leaves empty, and the rerun has no limit

- `plan-check` compares the plan's fingerprint (sha256) with the result file's `input_sha256.tasklist` field (PLAN:67). The review model writes that field by hand; SKILL:230 calls it a legacy field, and real results leave it empty or shortened (`.dev/reflect/pre-issueSummary-20261211025644/return-contract.yaml:17` null; `.dev/reflect/pre-TASK-WF-ironclaudeAddend-20261208-005415-20261208005839/return-contract.yaml:23` null; `.dev/reflect/pre-design-20261204055304/return-contract.yaml:24` 16 characters). Such a genuine pass prints `plan-changed`, and the procedure then runs the review again with no limit (PLAN:119). The planned tests write their own well-formed files (PLAN:72-82), so they still pass. Built as written, the goal of PLAN:15 is not met for those reviews.
- Fix: the coordinator records the plan's fingerprint itself before each review run (again before every repaired round) and gives it to `plan-check`; the plan names where that value is kept and the word printed when it is missing or malformed; a full 64-character `input_sha256.tasklist` that differs from the plan still refuses, so a result for another plan or an older text cannot pass; `plan-changed` gets at most one rerun and then goes to the owner, or goes to the owner at once; the tests of PLAN:78 are rewritten to match.

### M2. Blocking (Decision): the full test run before the commit fails for the new command

- Every top-level command becomes a shipped name that must appear in the release test catalogue (`tests/skills/test_release_testing_coverage.py:147`, `:174-197`; the test that fails is at `:414-416`). Catalogue row G08 (`src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:12`) holds `cli:coordinator-standing` and no `cli:coordinator`, and the step file `docs/testing/release/G08-coordination.md` has no heading for it. Task 2 names none of these files (PLAN:52, PLAN:88), and the full suite must pass before the commit (PLAN:28).
- Fix: in Task 2, add `cli:coordinator` to the covers cell of row G08 and `src/*/cli/coordinator.py` to its paths cell, add one heading `#### cli: coordinator` to the step file, and run `tests/skills/test_release_testing_coverage.py` in Task 2's own test command.

### M3. Blocking (Safety): a review that asks for a person can still start the build

- `plan-check` reads only mode, status, the evidence check, the blocking count and the fingerprint, besides the two path fields (PLAN:65-68), and accepts `status: partial`. It ignores the result's flags that ask for a person: `needs_human_decision`, `user_decision_required`, `cannot_validate_without_user_input`, `input_drift_detected` and `blocked_by_low_confidence`. The review rules list them under "downstream automation must respect these" (SKILL:855-862; drift at SKILL:822), and the review writes `partial` together with `needs_human_decision: true` by rule when evidence is missing (SKILL:1155-1158). With zero blocking findings the command prints `pass` and the coordinator sends the build without asking (PLAN:119). The boundary: the order lets the coordinator skip the owner only for a passed review; a review that itself asks for a person is not one. Second part: the blocking count is computed after the evidence check (SKILL:853), which drops unfounded items (SKILL:644) and forces `partial` when it drops any (SKILL:1235), so a zero count on a partial result with dropped citations may hide a dropped blocking finding (not proven by a run).
- Fix: on a result that would otherwise pass, any of the five flags set to boolean true prints one new word that goes to the owner, tested after the blocking count so that a failed review still goes to the fix cycle, with one test per flag and a strict boolean check; a partial result with `citations_dropped` not 0 never prints `pass` unless the plan states why its count is still trustworthy (the route, owner or one rerun, is the plan's choice); the plan states and tests one rule for an absent flag (flags are absent in up to 10 of the 26 results of 20 to 25 December, all from worker-run reviews). Do not refuse every `partial`.

### M4. Medium: a broken review run is sent to the plan fix cycle

- A review that broke (`status: failed`, the evidence check did not run, or `mode` is not `pre`) prints the same `review-not-pass` as a plan with blocking findings (PLAN:66), and the procedure then starts repairing a plan that may have nothing wrong (PLAN:119).
- Fix: give a broken review its own word that goes to the owner as a missing review.

### M5. Medium: nothing says what happens to Medium findings on a pass

- Of the finding counts, `plan-check` reads only the blocking count (PLAN:66-68) and the procedure has no branch for a pass with Medium findings (PLAN:119). Standing order O8 gives a plan with Medium findings one Medium-only pass and one final review (CONTRACT:343), and O1 says the fix cycle fixes "blocking and Medium findings" (CONTRACT:336). The files do not say whether that binds the coordinator's own review run. No named check rests on it (SPEC:52), so it is Medium.
- Fix: one sentence in the procedure saying what the coordinator does with Medium findings on a pass, naming which of the two readings it follows; do not refuse every Medium finding.

### M6. Medium: three checks have no test

- No planned test covers a wrong `mode`, an unreadable plan, or a wrong `audit_log_path` alone (PLAN:72-82); a command that skips those checks would pass.
- Fix: one test case each.

### M7. Medium: the required help text goes past the plan's own wording limit

- Task 2 requires help text that describes a further gap (a run folder another process wrote into the coordinator's checkout, PLAN:70), while the plan's own rule limits such wording to what the issue says (PLAN:22). It is Medium and not blocking because the acceptance line asks only for the one-account limit (PLAN:85), so every named check can be met without the extra clause.
- Fix: cut the help sentence at "harder, not impossible".

### M8. Medium: the new sentence on contract line 545 has no test

- No task adds a test for the new sentence on contract line 545 (PLAN:140-148); the related pins check older wording (`tests/skills/test_worker_contract.py:8030-8044`).
- Fix: pin the new words in that test file.

### M9. Medium: the assumed checkout layout is not stated

- The plan does not state the checkout layout it assumes. PLAN:60 says a worker running the command on its own plan is "always refused"; that depends on the folder the caller runs from. CONTRACT:312 puts the coordinator in the feature worktree; a plan lying in that same tree is always refused with `review-not-own-run` (PLAN:58-60) and goes to the owner, which fails closed but makes the order useless there. Second half [INFERRED]: a review run from the coordinator's checkout checks the plan's file and line citations against the coordinator's branch, not the worker's; how the review resolves code paths for a plan outside its own tree was not verified.
- Fix: state the assumed layout (the coordinator's checkout is a different git tree from the one holding the plan), drop the "always refused" wording of PLAN:60, and say which branch's code the coordinator's review reads.

### M10. Medium: the source's fingerprint is not compared

- `plan-check` compares only the plan's fingerprint (PLAN:67); a review of the same plan against a different source would pass. The source asks only that the plan text be compared (SPEC:63), and the coordinator names the source itself in the same turn, so nothing named rests on it.
- Fix: either leave it and say so, or compare a source fingerprint the coordinator recorded itself; never read `input_sha256.spec`, which is in the same legacy block.

### M11. Medium: one acceptance item cannot be met as written

- The acceptance item at PLAN:110 asks for the failing output of the existing test run against a copy of the contract. The test reads the contract through a module attribute (`tests/skills/test_worker_contract.py:1845-1848`) and already deletes the limit from a copy itself, passing when the deletion is caught (`tests/skills/test_worker_contract.py:5640-5646`), so there is no failing output from a copy to save.
- Fix: drop the extra mutation run and rely on the existing test with the three new limits in its list.

### M12. Medium: a result without an audit log path takes the wrong route

- The same-folder rule for `report_path` and `audit_log_path` (PLAN:65) is tested before the pass criteria (PLAN:66), and real results leave `audit_log_path` null or absent (`.dev/reflect/pre-briefFixSource-20261208152948/return-contract.yaml:6` null). A failed review without the field then prints `review-not-own-run` and goes to the owner as a missing review (PLAN:119) instead of to the fix cycle. It fails closed.
- Fix: say what an absent or null `audit_log_path` prints, and order the checks so a result with blocking findings reaches the fix cycle.

### M13. Note: the name plan-check has another planned job

- The design record says `plan-check` is the same function as `plan_body.py check`, for a later step (`.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:282`); the plan gives the name a different job. PLAN:24 and PLAN:121 already say the chain use is not built.

### M14. Note: the command count comment is already off by one

- The command list comment says 21 while the list holds 22 (`tests/cli/test_cli_registration.py:31-58`); "rises by one" (PLAN:52) would give 22 for 23 commands.

### M15. Note: a user guide page is not updated

- `docs/user-guide/cli-groups.md:3` claims to list every command group and is not updated (PLAN:52); no test reads that page.

### M16. Note: the edited chain map row keeps an outdated sentence

- The chain map row the plan edits (`docs/designs/issue-watcher-chain-map.md:141`, PLAN:121) still says a failed review goes to the owner, against the order's automatic fix cycle.

### M17. Note: the date in the new clause is fixed in the plan

- PLAN:100 fixes the text `Changed 2026-12-25 (issue 1170):`, while the owner's answer may arrive on a later date; the clause quotes the owner's words with their own date separately.

### M18. Note: one source line has no coverage row

- Reviewer 2 checked all 22 coverage rows against the source and found the seven unmatched rows covered in substance. One correction: the working rule at SPEC:61 has no row in the coverage matrix; PLAN:19 carries it in substance.

## Review method notes

- Reviewers: analyzer on claude-sonnet-5-6, qa on claude-haiku-5-5 (one vendor; the third slot was skipped). Model identity is requested, not observed.
- Blind calibration: first card 0.80, reviewer 1 0.85, reviewer 2 0.76.
- Debate: two rounds, 6 of 7 compared points agreed. Open point: the fix rule of M3 (class and grade are agreed). The fault-finding pass raised two high items (INV-007, INV-016), both carried in M3.
- No tests were run; this is a read-only review of a plan. "The full test run fails" (M2) rests on reading the test code.
- Counts of past review result files quoted in the debate come from text searches of `.dev/reflect/`, not from opening each file; all are from worker-run reviews.
- Citation check: 89 citations read again, 1 dropped (M2 cited a second test, `tests/skills/test_release_testing_coverage.py:423-424`, that does not fail), 2 corrected (M3 now cites PLAN:65-68; M8 now cites `tests/skills/test_worker_contract.py:8030-8044`). All 18 findings and all 21 inferred requirements were kept. The dropped citation, the open debate point and the two carried high items are why the status is `partial`. The three result files cited in M1 are failed reviews: they show the field is left empty or short, not that a passing review was seen to do it.

## Inferred-claim audit

- `citations_inferred: 1` (the second half of M9, tagged [INFERRED])
- Inferred-fraction: `1 / 89`

## Recommendations

### Recommendation R-001: Repair the three blocking findings on a copy of the plan

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-032704/TASK-WF-issueSummaryR2-20261225-032704.md`
- **Change:** Apply the fix sentences of M1, M2 and M3 (this plan was already rebuilt once, so every later repair is line by line).
- **Verifier:** a re-review of the repaired plan marks M1, M2 and M3 resolved and finds no new blocking finding.
- **Linked deviation(s):** M1, M2, M3
- **Priority:** P0

### Recommendation R-002: Repair the Medium findings in one pass afterwards

- **File:** the repaired plan
- **Change:** Once no blocking finding is open, apply the fix sentences of M4 to M12 in one Medium-only pass, followed by one final review.
- **Verifier:** the final review reports no blocking finding.
- **Linked deviation(s):** M4, M5, M6, M7, M8, M9, M10, M11, M12
- **Priority:** P1
