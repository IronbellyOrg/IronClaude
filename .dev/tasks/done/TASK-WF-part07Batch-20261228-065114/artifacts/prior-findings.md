The plan covers the source and deliverable 7 (the first batch of ten scored cases) well, but one acceptance check cannot pass as written. All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/`. P is the plan folder and F is the experiment folder, as in your request.

## Blocking

**F1. The "copy the ruling with no change" check cannot pass** (`P/TASK-WF-part07Batch-20261228-064856.md:62`). This affects task 3, writing the ten case records.
- The reader's reply line has `id`, `verdict`, `reason`, `made_by` and `date`, and no `reader` field (`F/review_packet.py:30`).
- A case record's ruling requires `reader` (`F/ftd/formats.py:174`), and the checker refuses an empty one (`F/ftd/casecheck.py:119-120`).
- An unchanged copy therefore fails when the record is written. Adding `reader` breaks the "no change" rule. The pilot records add `"reader":"named second reader"` and drop `id` and `reason` (`F/cases/case-list.jsonl:2`).
- **Smallest fix:** "`made_by`, `date` and `verdict` are copied unchanged from the reader's line; `reader` is `named second reader`, as in the pilot records."

## Medium

**F2. A replaced planted case would leave two defect lines** (plan:44, plan:59). "Append" keeps the rejected candidate's line under the same case id. The packet program silently takes the last one (`F/review_packet.py:36`). **Fix:** "a replacement overwrites that id's line".

**F3. The batch test compares too little with the draw** (plan:30). It leaves out `changed_lines`, and it does not check that the defect's security flag sits on the slots the draw marks (c03, c07). Swapping the flag to another planted case would still pass. **Fix:** compare `changed_lines`, and `defect.safety` with the drawn `safety`.

**F4. The split fallback has no passing test** (plan:20, plan:30). The new test demands ten cases, so a first pull request with c01 to c05 would fail it. **Fix:** say the test checks c01 to c05 in the first pull request and is widened in the second.

**F5. `make test` is never shown** (plan:63). The part text asks for it to pass and be shown (`.dev/issues/1671/sub-issues/07-case-batch-1.md:25`). **Fix:** quote the hosted check result in the pull request text.

**F6. The pull request reference rule is missing** (plan:64). The source requires "Refs IronbellyOrg/IronClaude#1671 (part 07)" with no closing word (`P/source.md:19`). **Fix:** add it to that criterion.

## Notes

- **F7.** Task 1 asks for the size limit "with its record line" (plan:33), but that line does not exist until task 3. Check the line count in task 1 (files plus one) and leave the byte limit to the checker in task 3.
- **F8.** Say that planting keeps the number of added lines. The reused compile check writes the changed lines onto the original file by line number (`F/tests/test_pilot_cases.py:57-59`).
- The source says "ten defects lines ... (planted only)" (`P/source.md:15`). Only five cases are planted, and the plan's five is right.

## What holds

- **Existing tests:** the one that would break, the pilot packet's defect count (`F/tests/test_pilot_cases.py:125`), is handled. The pilot suite will fail between tasks 1 and 3 (case folders without records), but no check in that window needs it to pass.
- **Who rules:** the plan gives the planter no way to write a ruling. The packet leaves out the wrong result and the `index` lines.
- **Size and scope:** ten cases at the 130-line maximum plus about 150 other lines stays under 1,500. I found nothing built that no requirement asks for.

I ran no commands. I did not check that the source snapshots or old plans exist, how long the real cases will be, or what `diff_text` returns beyond its name and call site. I read only parts of `SPEC.md`, and did not open `F/check_cases.py` or `F/ftd/freeze.py` in full.

Verdict: FAIL

## Findings block

```findings-v1
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","anchor":"Each record's `ruling` copies the reader's line with no change","refs":["F/review_packet.py:30","F/ftd/formats.py:174","F/ftd/casecheck.py:119","F/cases/case-list.jsonl:2"],"claim":"The reader's line has no reader field, which a case record's ruling requires, so an unchanged copy cannot be written or pass the checker."}
{"id":"F2","severity":"MINOR","blocking":false,"category":"other","anchor":"Append one line per planted case to `F/review/defects.jsonl`","refs":["F/review_packet.py:36"],"claim":"Replacing a rejected planted case by appending leaves a stale defect line under the same case id."}
{"id":"F3","severity":"MINOR","blocking":false,"category":"missing-requirement","anchor":"equal a fresh `draw.assign` from the seed, candidates and rejections","refs":["P/source.md:15","F/ftd/draw.py:42"],"claim":"The batch test does not compare changed_lines or the placement of the security flag with the draw."}
{"id":"F4","severity":"MINOR","blocking":false,"category":"unpassable-check","anchor":"at 1,500, tell the coordinator and split into c01 to c05 and c06 to c10.","refs":["P/source.md:19"],"claim":"After a split, the ten-case test would fail in the first pull request."}
{"id":"F5","severity":"MINOR","blocking":false,"category":"missing-requirement","anchor":"`make test` is left to the hosted checks.","refs":[".dev/issues/1671/sub-issues/07-case-batch-1.md:25"],"claim":"No step shows the required make test result."}
{"id":"F6","severity":"MINOR","blocking":false,"category":"missing-requirement","anchor":"the pull request text lists the trimming removals' file, the rejections and both line counts.","refs":["P/source.md:19"],"claim":"The plan omits the required Refs line and the ban on a closing word."}
{"id":"F7","severity":"MINOR","blocking":false,"category":"unpassable-check","anchor":"and with its record line is within 130 lines and 24 KB.","refs":["F/ftd/casecheck.py:66"],"claim":"The record line does not exist at task 1, so its byte size cannot be checked there."}
{"id":"F8","severity":"MINOR","blocking":false,"category":"other","anchor":"change added lines so that there is one defect that a syntax check would not show","refs":["F/tests/test_pilot_cases.py:57"],"claim":"The plan does not require planting to keep the number of added lines, which the reused compile check assumes."}
```
