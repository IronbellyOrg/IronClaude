## Advocate: Variant 1 (sonnet:analyzer)

Paths below are relative to the repository root. "The plan" is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md`. "The spec" is `source.md` in the same folder. I ran no tests; every claim below rests on a Read or a Grep of the named file.

### Position Summary

Variant 1 is right that the plan cannot pass as written: at least one check the plan itself names is certain to fail (its finding F1), and one instruction contradicts its own acceptance check (F2). Variant 1 graded one true finding too high (F3 should be MAJOR and not blocking), and I concede that. Variant 2's single finding is true, but it concerns the review's own matrix and it missed both blockers.

### Steelman: Variant 2

The strongest form of Variant 2's position is this: the review question is whether the plan covers the spec, and on that question the plan is clean. All 27 requirement ids sit on a `Covers:` line (plan lines 38, 55, 93, 121), and each of the thirteen earlier findings M1 to M13 (spec lines 105 to 123) has a task that names it (plan lines 57, 95, 123, 173). Variant 2 is right about all of that. Its one finding is also true: `artifacts/reflect-pre/artifacts/coverage-union.json` lines 146 to 152 give INF-015 ("The step must run both, always.") `"best_task": 1`, although plan line 61 in Task 2 holds that rule, and lines 209 to 215 give INF-022 `"best_task": 3`, although Task 3 only edits the typed-send rule. Its grade is a model use of the grading rule: it says the correction "changes neither the implementation nor an acceptance check", so MINOR and not blocking. It is also honest that no test was run.

The critique: coverage of the spec is not the same as a plan that can be built. Variant 2's narrative says it "Opened the affected skill, command, worker rules, guide, reference files, tests" and found "no blocking implementation omission". A test file the plan names as a required pass (plan line 145) holds an assertion the plan breaks. Variant 2 did not report it.

### Key Strengths Claimed

1. F1 is true and blocks. `tests/skills/test_coordinator_decide_step.py` line 111 reads `assert len(rows) == 3  # worker-start, the loader's skills get, and reply`. Plan line 68 adds three rows and plan line 81 requires "The allowed Orca commands table has six rows". Plan line 145 (Task 4) lists `tests/skills/test_coordinator_decide_step.py` among the files that must pass. No task edits that file: Task 2's own pass list (plan line 83) leaves it out, and Task 4's test edits (plan line 135) name only `tests/skills/test_coordinator_protocol.py`. Following the plan word for word, the check at plan line 145 fails.
2. F1 also found a second pin in the same file. Line 116 asserts `"Waves 0, 5 and 9 are built" in text` and line 119 asserts `"Decide step of Wave 5" in description`. Plan line 68 tells the builder to rewrite both places (`SKILL.md` lines 3 and 15) to "name the new step" and does not say to keep those words. This is a risk, not a certain failure; a careful builder may keep the words.
3. F2 is true. `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` line 34 holds two sentences: "The `round` field waits for issue 799 (hand-back rounds) and the Run id field waits for issue 786 (Run lifecycle). Do not add either one before those issues land." Plan line 72 says "change only the Run id half of the first sentence" and "Leave the `round` half and the rest of the section as they are." The kept second sentence still says "either one" and "those issues", so the text would say no Run id field is to be added and then say not to add it before issue 786 lands. Plan line 82 requires that the file "no longer says that the Run id field waits for issue 786". The instruction and the check pull in opposite directions.
4. F3 is true on the facts, and it found a file the first-pass card missed. `docs/user-guide/flags.md` line 323 reads "a skeleton: only Wave 0 (load the running Orca's orchestration guide) is built." A Grep for "only Wave 0" over `docs/user-guide/` hits `commands.md` line 48, `flags.md` line 323 and `orchestrator-mode.md` line 105. Plan line 179 says "Change no other paragraph and no other document" and plan line 186 requires `commands.md` to be the only changed file under `docs/`. The first-pass card (`t1-card.md`, T1-F1) named only `orchestrator-mode.md`.
5. F4 corrects a statement of the first-pass card. `t1-card.md` line 31 says the command file "holds both sentences" that the guide quotes. `docs/user-guide/commands.md` line 555 quotes "Wave 0 is built. The other wave bodies arrive with later items." but `src/superclaude/commands/coordinator.md` line 16 reads "Wave 0 is built: it reads the orchestration guide ...". The quoted string does not occur word for word today. Variant 1 graded it MINOR because plan line 176 gives the fallback "otherwise quote the sentence that is there".
6. Variant 1 calibrated its own doubt: 0.80 for F1 and F2, 0.65 for F3, 0.50 for F5 and F6. The lowest blocking score sits on the finding I concede below.

### Weaknesses in Variant 2

1. It missed a certain test failure in a file the plan names (strength 1 above). That makes its verdict "PASS with notes" wrong whatever is decided on F2 and F3.
2. Its count "Fully adherent requirement handling: 52" (narrative card, Adherence summary) treats a matrix match as proof the task can be completed. The matrix is built by word overlap (`t1-card.md` line 17, "word containment 0.6 or more"); Variant 2's own finding shows the matrix mislabels two rows, so the matrix is weak support for "fully adherent".
3. Its citations give `coverage-union.json` the role "plan" (Variant 2 findings line, first two citations). That file is a product of the review, not the plan. This is a labelling fault, but it means the finding is about the review's bookkeeping and not about the plan under review.
4. Its reviewer card records `identity_mismatch_suspected: true` (`reviewer-cards/reviewer-2-card.yaml` line 7). I give this no weight on the truth of its finding, which I verified; it bears only on how much the absence of other findings should count.

### Concessions

1. F3's blocking flag is not supported by the grading rule. The spec asked for `commands.md` lines 48 and 555 and the command file line (spec line 114, M7) and named neither of the two other guides. No test pins either sentence (my Grep over `tests/` for "only Wave 0" and "Wave 0 is built" found nothing). The same class of fault in the first review, M7, was "graded Medium" (spec line 111). Variant 1's reason ("the fix changes which files are edited and what the Task 6 check accepts") would make every real finding blocking. The only hook is the goal sentence at plan line 15, "the user guide says what is built", which can be read as `commands.md` alone. F3 should be MAJOR and not blocking.
2. F2 is the weaker of the two remaining blockers. No test pins the second sentence (`tests/skills/test_coordinator_return_contract.py` lines 89 to 92 check only the keys of the block). A reader who takes plan line 82 literally could say the words "waits for issue 786" are gone and the check passes. I still argue blocking, because the builder cannot satisfy both "leave the rest of the section as it is" (plan line 72) and "no longer says that the Run id field waits for issue 786" (plan line 82) without choosing one, and the fix changes what the builder writes.
3. Variant 1's citations hold only plan and spec lines. The repository evidence (the test line, the two guide lines, the reference file line) appears only in the claim text and the narrative card. Every one of them checked out when I read the files, but a validator that reads only the citation fields cannot confirm F1 to F3 from them.
4. F1's second part (lines 116 and 119) is a risk and not a certain failure; only the row count at line 111 is certain.
5. F2's claim text says the kept sentence "still says the Run id field waits for issue 786". Strictly it implies that; it does not say it.
6. F5 and F6 repeat the first-pass card's T1-F2 and T1-F3 and add nothing new.

### Shared assumptions (A-001, A-002, A-003: ACCEPT / REJECT / QUALIFY)

- A-001: QUALIFY. Both narrative cards do state a rule of that kind. Variant 1 says of F3 "the fix changes which files are edited and what the Task 6 check accepts"; Variant 2 says its correction "changes neither the implementation nor an acceptance check". They share the rule but Variant 1 applied its first half too widely on F3 (concession 1). The rule needs its second half ("a real weakness that nothing named rests on is not blocking") to decide C-004.
- A-002: QUALIFY. The assumption fails for some numbers and it does no harm. Task 2 inserts a section before `## Waves` (`SKILL.md` line 53 today), so the Task 4 line numbers 66, 68 and 84 (plan line 125) and the `SKILL.md:68` of plan line 147 will be stale, while lines 3, 15, 33 and 34 do not move. Each edit is also named by its content ("the wave 9 row", "the wave 7 row", "the 'Stub-first output files' paragraph"), so the builder can find the right place. The numbers of Task 3 are correct today: `src/superclaude/core/WORKER-CONTRACT.md` line 202 is the Input veto bullet, line 203 the relayed Ruling bullet, line 204 the duplicate ack bullet. This is a wording matter, not a missing guard.
- A-003: QUALIFY. The assumption is already false once (F1). I searched `tests/` for the phrases the plan rewrites ("go to Wave 1", "three stub-first", "three output templates", "Do not add either", "later child of issue 716", "become rows when they land", "templates/entry.md", "report-entry", "Waves 0, 5 and 9", "other wave bodies arrive"). The only hits are `test_coordinator_decide_step.py` line 116, `test_coordinator_protocol.py` line 23 (which Task 4 edits, plan line 135) and `tests/skills/test_closeout_protocol.py` line 3427, which scans only the closeout skill folders (lines 3433 to 3436) and is not affected. So I found no second unlisted test by text search. A test that counts rows or lines without quoting text would not show in such a search, and no test was run, so the assumption stays unproven.

### Position per diff point

| Point | Who is right | Final severity and blocking I argue | One-line evidence |
|---|---|---|---|
| S-001 | Variant 1 | not a finding | Three of its six findings are verified true against files; the count alone proves nothing. |
| S-002 | Neither | not a finding | Variant 1 keeps repository evidence out of the citation fields; Variant 2 labels the review's own matrix "plan". |
| C-001 | Variant 1 | the plan fails | F1 alone is a certain failure of a check named at plan line 145. |
| C-002 | Variant 1 | CRITICAL, blocking | `tests/skills/test_coordinator_decide_step.py` line 111 `assert len(rows) == 3`; plan line 81 requires six rows; no task edits the file. |
| C-003 | Variant 1 | MAJOR, blocking | `refs/return-contract.md` line 34 second sentence is kept by plan line 72 and conflicts with the check at plan line 82. |
| C-004 | Variant 1 on the facts, neither on the grade | MAJOR, not blocking | `flags.md` line 323 and `orchestrator-mode.md` line 105 stay wrong; spec line 114 named neither file and no test pins them. |
| C-005 | Variant 1 | MINOR, not blocking | `commands/coordinator.md` line 16 reads "Wave 0 is built: it reads"; the fallback of plan line 176 covers it. |
| C-006 | Variant 1 | MINOR, not blocking | Plan lines 62 and 63 overlap; always rebinding is safe and matches `WORKER-CONTRACT.md` line 106. |
| C-007 | Variant 1 | MINOR, not blocking | Plan line 99 names the source of the port but not how it is read; the safety part (print no other value) is present. |
| C-008 | Variant 2 | MINOR, not blocking | `coverage-union.json` lines 150 and 213 give `best_task` 1 and 3; the fault is in the review's matrix, not in the plan. |
| X-001 | Variant 1 | follows C-002 | Not every named check can pass: plan line 145 against test line 111. |
