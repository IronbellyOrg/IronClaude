# Issue 1420: results

## Speed of commit 668d9cc01 (three hosted runs: 51391136833, 51392331337, 51393196690)

| Number | Runs | Median | Goal | Against the old workflow (median of six runs) | Verdict of the report |
|---|---|---|---|---|---|
| Slowest test group | 175, 162, 190 s | 175 s | 223.2 s | 6.38 times faster | PASS |
| Total wait until every required result is in | 294, 214, 243 s | 243 s | 233.1 s | 4.80 times faster | BORDERLINE (goal missed) |

The owner accepted the speed in chat on 2026-12-23: "regarding the cicd test times. this is a sufficient speed up, if adding more runners will make a difference then we can easily spin up four or six more runners or increase the number of CPU cores assigned to each of the existing runness". All 21 jobs of each timed run ran on GitHub's own machines (checked by the coordinator), so more of our own runners would change nothing unless the jobs move to them.

## Trials, one pair each on its own batch

One pair of runs is indicative only. S-03 to S-07 are only measured; none of them lands. S-02 (split into test groups) was merged in pull request 1653 and has no pair of its own.

All runs of the nine pairs were green, and no test changed its result in any of them. "Before" is commit 668d9cc01 and "after" is the same commit with the trial change, except for S-08: its "before" is that commit with the change taken out.

The hosted machines differ a lot: a test the change does not touch typically took from 0.52 to 1.53 times as long in the "after" run as in the "before" run. So the column "What the change itself saved" counts, where it can, the time the affected tests took on the "before" machine, and not the difference between the two runs. Test seconds are added up over all four test processes.

| Strategy | Runs (before, after) | Test step, before and after | What the change itself saved | Tests compared by result | Risk | Verdict |
|---|---|---|---|---|---|---|
| S-01 idle test processes take over waiting tests (batch of 2234) | 51408088292, 51408112194 | 183 s, 203 s | Nothing: the four processes already finished within 1 s of each other before the change | 2234 compared, all passed both times | A test that depends on running in file order can fail | **Reject** as a trial. The shard jobs already use this setting, and this pair does not test them. No yes needed |
| S-02 split into test groups | none | not measured alone | Part of the merged speed change (table above) | none | Already merged | **Keep** (merged in pull request 1653) |
| S-03 10 timed runs instead of 100 in the large-command speed cases | 51409081992, 51409107077 | 56 s, 15 s | About 140 of 182 test seconds | 4 compared, all passed both times | A rare slow run has fewer chances to be seen | **Keep** as the one idea worth asking about if more speed is wanted. Needs the owner's yes. Not landed |
| S-04 stable test names, then 1162 fewer generated cases | 51409501297, 51409527120 | 57 s, 50 s | 42 of 172 test seconds (the 1114 removed cases that the "before" run had) | 3291 compared (2508 under their new names), all passed both times. 1114 ran only before, all on the removal list. See the note below for the rest | 1162 cases are lost. A fault that shows only for one entry at one level would be missed | **Reject**: small saving for the cases lost. Needs the owner's yes |
| S-05 swarm batch without the cases the two swarm lanes run | 51409945285, 51409970980 | 30 s, 25 s | 4.7 of 65 test seconds. The rest of the difference is the machine | 3147 compared, same results. 191 ran only before, exactly the list | Those 191 tests would no longer run in parallel anywhere | **Reject**: too small. Needs the owner's yes |
| S-06 release testing record batch without its 62 slowest cases | 51410288204, 51410319006 | 59 s, 32 s | 86 of 221 test seconds | 371 compared, all passed both times. 62 ran only before, exactly the list | A fault only those cases catch is found after the merge. The later lane they would move to is not part of the change | **Reject**: real saving, but it delays 62 tests. Needs the owner's yes for each |
| S-07 merge two pairs of duplicate tests | 51410772224, 51410800462 | 35 s, 35 s | Nothing measurable | 105 compared (two old names became one), all passed both times | One failure can hide the other input's result | **Reject**: no saving. Needs the owner's yes |
| S-08 test repository built once per process instead of for each test (merged in pull request 1710, so measured in reverse) | 51414359140 without it, 51414389650 with it | 153 s without, 184 s with (slower machine) | Roughly 23 to 36 of 540 test seconds, estimated as in the note below. Setup of the two smaller files fell from 28 s to 13 s even on the slower machine | 906 compared, same results both times (904 passed, 1 skipped, 1 expected failure) | Tests in one process now start from the same commits | **Keep** (already merged). No yes needed |
| S-09 resolve the review panel at first use, not at import | 51411178739, 51411204300 | 33 s, 19 s | Nothing shown. The same 20 tests each ran about twice as fast, so the second machine was faster. Two local runs of the file on each side: 24.1 and 20.9 s before, 21.1 and 20.8 s after | 20 compared, all passed both times | Low | **Reject**: no saving shown. No yes needed |
| S-10 wait for a signal instead of sleeping 1 s | 51411568646, 51411594246 | 57 s, 52 s | 0.6 s over the three tests that waited | 240 compared, all passed both times | The signal can come before the reply reaches the client | **Reject**: no useful saving. No yes needed |

**Note on S-04.** The batch list `tests/ci_support/trials/S-04.txt` is 64 cases behind the test file, so the "before" run did not run 64 `test_tamper_escape_bash_oracle` cases. All 64 passed in each of the three timed runs of the same commit. The change keeps 16 of them (they ran and passed in the "after" run) and removes 48.

**Note on S-08.** The second machine was slower: the running part of the tests, which the change does not touch, took 1.26 to 1.53 times as long in each file (by median or by total). The estimate divides each file's setup time with the change by that file's number. The hook test file's setup rose from 130 s to 158 s raw, which is less than its running part rose.

**Trials that need no owner yes (S-01, S-09, S-10): none of them clearly helps.** Nothing from the trials is landed: the owner said the speed is sufficient.

## The S-04 patch that ran, and the two scripts

The `artifacts/trials/S-04.patch` in the repository is the older form and does not apply to commit 668d9cc01. The form that ran is 4089 lines, over the 1,000-line limit for files under `.dev`, so it is not stored. `artifacts/trials/S-04-refresh.diff` (76 lines) rebuilds it exactly. From the task package folder:

```bash
cp artifacts/trials/S-04.patch /tmp/S-04.patch
patch -s /tmp/S-04.patch artifacts/trials/S-04-refresh.diff
sha256sum /tmp/S-04.patch   # 121984fcfd65433c7bdd92ee83591819e3322c2bc022b14bbf583a6a516ac1a6
```

`run-trials.sh` does this itself. Both scripts in `artifacts/stage5/` were changed after the runs, so that their paths come from their own place and no longer name one worktree. The changed scripts were not run against the hosted runners again.
