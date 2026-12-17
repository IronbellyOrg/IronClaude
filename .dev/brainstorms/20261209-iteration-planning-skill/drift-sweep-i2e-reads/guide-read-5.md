sha256 of the file the reader was given: c02e87392698408e583eeaae436554d0aae3e3d76bfd4337f8309dc8fd38971c
reader prompt: ./artifacts/reader-prompts/guide-read-5.md

| Status | Result |
|---|---|
| DONE | Read the guide's iteration-plan section (lines 463-509) against the code. Sent the full report to team-lead. |
| NEXT | None. |

I found no wrong statements and two omissions. Neither would make a reader act wrongly.

- **Omission 1 (review wait):** The guide says only `apply --approved` waits on an unresolved Missing, Safety, Data-loss or unreadable review row. `brief` and `ruling approve` also wait on such a row, with `E-ITER-REVIEW-CAP` (exit 5), before their own review-state check. They are at `iterplan.py:2144` and `iterplan.py:2294`, and the wait is raised at `review.py:399-411`. So the guide's `E-ITER-REVIEW-STALE` parenthetical holds only when no such row stands.
- **Omission 2 (task merges):** "One task per person and feature" skips the `task-merge` ruling. That ruling folds a small task into a host task (`workmap.py:338-352`).

Two wording notes:
- The guide lumps the refresh in with waves 8 and 12 as recording "wave <n> not built in this version". Only waves 8 and 12 write that line.
- "Read and fill one stub file" is only partly checkable. The agent's tools are Read, Grep, Glob and Edit. Workers can be given several stubs, though every prepare verb gives one.

Every other sentence matched the code, and the report lists them. That includes the run-folder naming, the `--iteration` default, `--take-over`, `--amend-config`, `--status`, the approval-line grammar and the `apply --approved` refusals.

I did not open the guard hook script or the agent file. I also skipped `gh.py`, `rulings.py`, `keys.py`, `tables.py` and `render.py`, because no sentence in the section depends on them. The report also lists the command-level sentences with no driver code, marked not checkable.
