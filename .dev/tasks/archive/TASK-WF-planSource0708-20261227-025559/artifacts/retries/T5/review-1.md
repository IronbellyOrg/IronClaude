1d399481ff44f4da7aabfb817c1a7d2be800b71f 72e295baa8dc5ef51f62b96dc5931546022c9aa6
# Task 5 spec compliance review, attempt 1

## Earlier blocking findings

None (first review).

## Acceptance criteria

Paths are below `.dev/eval-workspaces/exp-finding-followups/` unless a full repository path is given.

- T5.AC1 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:341, .dev/eval-workspaces/exp-finding-followups/test_steps.py:371
- T5.AC2 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:341, .dev/eval-workspaces/exp-finding-followups/test_steps.py:379
- T5.AC3 met: .dev/eval-workspaces/exp-finding-followups/steps.py:259 (behaviour; see F1.3 on the strength of the test)
- T5.AC4 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:432, .dev/eval-workspaces/exp-finding-followups/score.py:326
- T5.AC5 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:454
- T5.AC6 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:458, .dev/eval-workspaces/exp-finding-followups/test_steps.py:371
- T5.AC7 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:467, .dev/eval-workspaces/exp-finding-followups/score.py:142
- T5.AC8 met: .dev/eval-workspaces/exp-finding-followups/steps.py:232, .dev/eval-workspaces/exp-finding-followups/test_steps.py:478
- T5.AC9 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:347
- T5.AC10 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:513, .dev/eval-workspaces/exp-finding-followups/steps.py:221
- T5.AC11 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:523, .dev/eval-workspaces/exp-finding-followups/test_steps.py:545
- T5.AC12 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:553
- T5.AC13 met: .dev/eval-workspaces/exp-finding-followups/collect.py:82
- T5.AC14 unmet [F1.2]: .dev/eval-workspaces/exp-finding-followups/steps.py:272, .dev/tasks/to-do/TASK-WF-planSource0708-20261227-025559/artifacts/owner-changes.md:13

Checked by me: `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` gives 375 passed. `wc -l` of the counted files gives a total of 2,100 (under the 2,200 of owner-changes.md), with `steps.py` at 272.

## Findings









F1.1 sev=blocking trigger=B4 first=A1 origin=new ac=scope at=.dev/eval-workspaces/exp-finding-followups/steps.py:229 anchor="The freeze guard and the part-file rule of Task 4 apply to every function here except `freeze` and `verify`." chk=n,n,n,y family=freeze-guard fix=Call `_guard()` as the first line of `decide` and add a test with a `freeze.json` that no longer holds, where `decide` stops and names the difference.: `decide` is the only new step that reads rows without calling `_guard()`. After a frozen file, a tracked file, the export or a helper definition has changed, it still prints "stage 2 may start" and exits 0, so the stop-or-go decision for stage 2 is taken on a freeze that no longer holds.
F1.2 sev=blocking trigger=B1 first=A1 origin=new ac=T5.AC14 at=.dev/eval-workspaces/exp-finding-followups/steps.py:272 anchor="`steps.py` has at most 160 lines and the counted total is at most 2,000" chk=y,n,n,n family=line-limit fix=Get the coordinator's or owner's recorded waiver of the 160-line aim for `steps.py`; do not squeeze the code to meet it. covers="`steps.py` has at most 160 lines": `steps.py` has 272 lines. The total limit was raised to 2,200 (decide result q10) and the count of 2,100 is inside it, but no record raises or drops the 160-line aim. The size note `artifacts/size-stop.md` did show the aim and 163 lines before Task 5 was built; the q10 question and result do not name it.
F1.3 ac=T5.AC3 at=.dev/eval-workspaces/exp-finding-followups/test_steps.py:428 anchor=.dev/eval-workspaces/exp-finding-followups/test_steps.py:419 chk=n,n,n,n family=weak-test fix=Before patching the scan, change a rating row so that the next `result.md` would differ from the saved one.: The test cannot catch `result.md` being replaced before `result.json` is flagged, because `result.md` is the same text in every run (line 419 asserts that). The code itself asks the scan about both texts first (steps.py:259-261), so its behaviour is correct.
F1.4 ac=scope at=.dev/eval-workspaces/exp-finding-followups/steps.py:143 anchor=.dev/eval-workspaces/exp-finding-followups/steps.py:145 chk=n,n,n,n family=collect-rerun fix=Before appending, drop saved rating or check rows with the same item id, reader and kind, or add a comment naming the limit.: Medium. A `collect` interrupted after the ratings file is written and before the usage row is written appends the same rating or check rows again on the rerun. The scorer keys ratings by item and reader, so the counts do not change, but `ratings.csv` holds duplicate rows.
F1.5 ac=scope at=.dev/eval-workspaces/exp-finding-followups/steps.py:137 anchor=.dev/eval-workspaces/exp-finding-followups/test_steps.py:379 chk=n,n,n,n family=missing-test fix=Add a test that collects a failed check call and asserts one check row with an empty answer.: Medium. No Task 5 test in `test_steps.py` covers a failed check call still writing its check row (B4); only the failed reader call is tested. The code path reads correctly.
F1.6 ac=scope at=.dev/eval-workspaces/exp-finding-followups/steps.py:193 anchor=.dev/eval-workspaces/exp-finding-followups/steps.py:181 chk=n,n,n,n family=hand-order fix=Stop `reader_packets` when the answer rows file of its own stage does not exist.: Medium. `reader_packets` run before `check_answers` of its stage saves an empty sections file and then prints "skipped" for good; getting out needs a hand deletion or a `void`, which also moves away the collected replies.
F1.7 ac=scope at=.dev/eval-workspaces/exp-finding-followups/steps.py:132 anchor=.dev/eval-workspaces/exp-finding-followups/readers.py:103 chk=n,n,n,n family=duplicated-rule fix=Move the split of item numbers into packets into one function of `readers.py` that both places use.: Medium. `collect` repeats the packet split of `readers.packets` to work out the wanted item numbers. The two agree today; a later change to one would make valid reader replies fail with `failed:items`.
