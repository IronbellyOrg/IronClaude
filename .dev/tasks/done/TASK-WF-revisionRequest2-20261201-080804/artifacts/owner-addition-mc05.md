# Owner addition for the executor (finding MC-05), relayed 2026-11-30T22:40Z

Source: the supervising session's message of 2026-11-30 about 22:40Z (Clay delegated issue 761 to the supervising session). The plan itself is not edited (a placed plan is never edited in place, and the two fix rounds of the review are used); this file and the executor's brief for Task 5 carry the addition.

The instruction, as given: "when Task 5 handles #698's closing, also route it to gaps 1, 7, 8 and 12 and to search-scope row U-34, so slot S8 and row U-34 do not stay stale."

How it applies:

- Task 5 (`./artifacts/evidence-698.md`, register rows, feed records): besides gaps 2, 9, 10 and 17, the evidence on #698's closing (PR #938, merge `ec31480ab`, CLOSED completed 2026-11-29T14:05:24Z) must be routed, by one feed record each, to: gap 1 (draft lines 365, 381, 387, 406, 422), gap 7 (draft lines 932, 968), gap 8 (draft lines 1008, 1014, 1027, 1038, 1045, 1059, 1063, where slot S8 waits on "the approver rule (#698, #753)"), gap 12 (draft line 1362) and the search-scope row U-34 (draft line 2323, "none: the evidence verdict `partly` rests on #698's own 'Nothing is implemented yet.'"). Each record says whether the sentence is still true and, when it is not, what the corrected state is, with the post-baseline read at the pin. Gap 10 has no #698 line; Task 5 does not route it there. The row U-10 (draft line 2299) is not part of this addition.
- The tasks that read those records do the corrections as their own task text says: Task 13 for gaps 1 and 7, Task 11 for gap 8 (including slot S8), Task 12 for gap 12, Task 16 for the search-scope row U-34. Their executors read `./artifacts/evidence-698.md` and the Task 5 feed records as part of the feed records for their gaps.
- No other change of scope: the plan's Constraints, the "writes" lists, the section hashes and the stop at the new G2 print all stay as the plan says.
