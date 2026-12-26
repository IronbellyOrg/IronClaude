review: 2 of 4

## In plain words

Background: This is the second review of the repaired work plan for issue 1853 (both safety checks miss the program name `orca-ide`). It covers the lines that changed and the two blocking problems from review 1, both in Task 1's tests.
What each answer does: No answer needed. The verdict is just before the last section.
Risks: Nothing was run, so test results and timings are worked out from reading the code.

## Step 1: evidence block

### BEFORE (baseline)

```text
< slug: TASK-WF-remediationSourc-20261225-141708
< Add a small helper that swaps the program word of a command from `orca` to another name (bare `orca-ide`, and the path form `/opt/Orca/resources/bin/orca-ide`), and use it to re-run the existing refuse lists under the second name instead of copying rows by hand. The lists to re-run are the parametrised commands of `test_every_other_orca_word_stays_blocked_for_a_bound_worker`, `test_a_bound_worker_cannot_address_another_worker_or_a_group` and `test_a_command_with_very_many_orca_words_is_blocked_inside_the_time_limit` in `tests/hooks/test_launch_level_guard_worker.py`, and the rows of `tests/hooks/test_launch_level_guard.py` whose command starts a call of `orca` and whose expected result is a refusal. A swapped row is asserted refused wherever its `orca` row is refused. The draft `.dev/issues/1853/task1-1816-tests.patch` may be read for its helpers `ORCA_NAMES`, `_orca_as` and `_second_name_rows`; it is an input to reuse in part, never to apply as a patch. Its test `test_a_send_whose_quoted_text_holds_the_first_names_send_words` expects the wrong result and is turned around as described below.
< - The swapped rows of the lists named above.
< Timing: one more row in the timing test of `tests/hooks/test_launch_level_guard_worker.py`, `"git push origin x; " + "orca-ide status " * 5000`, under the same limit as the existing rows.
```

### AFTER (candidate)

```text
> slug: TASK-WF-remediationSourc-20261225-145836
> Add a small helper that swaps the program word of a command from `orca` to another name (bare `orca-ide`, and the path form `/opt/Orca/resources/bin/orca-ide`), and use it to re-run the existing refuse lists under the second name instead of copying rows by hand. The lists to re-run are the parametrised commands of `test_every_other_orca_word_stays_blocked_for_a_bound_worker` and `test_a_bound_worker_cannot_address_another_worker_or_a_group` (M1: the timing rows are not swapped) in `tests/hooks/test_launch_level_guard_worker.py`, and the rows of `tests/hooks/test_launch_level_guard.py` whose command starts a call of `orca` and whose expected result is a refusal. A swapped row is asserted refused wherever its `orca` row is refused. The draft `.dev/issues/1853/task1-1816-tests.patch` may be read for its helpers `ORCA_NAMES`, `_orca_as` and `_second_name_rows`; it is an input to reuse in part, never to apply as a patch. Its test `test_a_send_whose_quoted_text_holds_the_first_names_send_words` expects the wrong result and is turned around as described below.
> - The swapped rows of the lists named above that exit 0 today (M1: one already refused passes before and after).
> Timing: one more row in the timing test of `tests/hooks/test_launch_level_guard_worker.py`, `"git push origin x; " + "orca-ide status " * 3000`, under the same limit as the existing rows. (M2: the row stays under the guard's 65,536-byte cutoff.)
```

## Prior blocking findings

**M1 (Task 1 had a "must fail first" check that could never be met): resolved.**
- The changed line 44 no longer swaps the timing rows to the second name.
- The changed line 50 counts a swapped row as "must fail today" only if it exits 0 today, meaning it is allowed today.
- The unchanged check on line 72 (those rows fail with exit code 0 where 2 was expected) can now be met for that group.

**M2 (the new speed test never reached the new code): resolved.**
- The new row is 19 + 16 x 3,000 = 48,019 bytes. The guard stops checking only above 65,536 bytes (`src/superclaude/hooks/scripts/launch-level-guard.sh:537`).
- The oversized swapped timing rows are gone because of the changed line 44.
- Once Task 4 adds `orca-ide` at line 600 of the guard, each word in the row goes through the word loop, so the new code is timed. The 3-second limit itself was not run.

## Effects of the changed lines

- **The new speed row is already refused today.** It starts with a `git push`, so it passes before and after the change. It is not listed under "must fail today", so it contradicts no check.
- **Dropping the timing rows from the swap loses no required coverage.** The requirements ask for one second-name speed row (`source.md:77`). The two lists still swapped include calls with an option before the command words.
- **The "four other" refused rows on line 138 are still right.** No row moved into that group.

## New finding

**F1 (Note, origin=changed): the plan now carries review labels that mean nothing to the person carrying it out.**
- Lines 44, 50 and 68 contain "(M1: ...)" and "(M2: ...)". The plan never says what M1 or M2 are.
- On line 44 the bracket also splits the sentence between the second list name and the file it lives in.
- This is wording only. It changes no test, check or product behaviour.
- Fix: drop the "M1:" and "M2:" prefixes and move the line 44 remark to its own sentence.

## Self-check

I searched the candidate for the four AFTER lines and the baseline for the four BEFORE lines. All were found in the right file, so the roles are not swapped. Line 44 is too long for the search tool to print whole, so I matched its changed list sentence in both files. I compared the rest by reading the candidate and the supplied diff.

## What I covered

- **Read:** the brief, the supplied diff, the whole candidate, the review 1 report, the requirements, the fix log and the launch guard script.
- **Test files:** the first 335 lines of `tests/hooks/test_launch_level_guard_worker.py`, and a search for `orca` in `tests/hooks/test_launch_level_guard.py`.
- **Not done:** nothing was run, the file fingerprints (sha256) were not recomputed, and the diff was taken as supplied.
- **Not rechecked, as the brief says:** the three medium findings and one note from review 1.

## Follow-up candidates

- F1 (Note): the review labels left in the plan text, lines 44, 50 and 68.

verdict: PASS
scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "(M1: the timing rows are not swapped)", "anchor2": "(M2: the row stays under the guard's 65,536-byte cutoff.)", "refs": ["Task 1"], "claim": "Note (origin=changed): the revised plan text carries the undefined review labels M1 and M2, which is a wording defect that changes no test, check or behaviour."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
```
