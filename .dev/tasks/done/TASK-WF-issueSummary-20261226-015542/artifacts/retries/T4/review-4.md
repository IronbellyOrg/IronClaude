abaa3f3ce58fb12b41eba561c2fe1af47129e2d2 tree=9ab4b025a7f8506c7de05a554b1400d421394e9a review=r4-2
F1.1 resolved
F1.2 resolved
F1.3 resolved
F2.1 resolved
F2.2 resolved
F2.3 resolved
F3.1 resolved
F3.2 resolved
F4.1 resolved
F5.1 resolved
F5.2 resolved
- **T4.AC1: met.** T4.AC1@ART/t4-read-b01.md:1. The read checker found 213 files expected, 213 answered and 0 incomplete.
- **T4.AC2: met.** ART/places-ledger.md:468, :515, :519, :521, :579, :586, :587. All required rows have an entry id, no row lacks a disposition, and all 179 places the helpers listed have a row.
- **T4.AC3: met.** DOC:461-498. There are 38 rows, and each Task 4 folder's ids equal its ledger ids.
- **T4.AC4: met.** DOC:1473-1481 matches `refs/state-machine.md` lines 52 and 83 of the pull request skill. DOC:806-807 matches lines 347 and 353 of that skill's `SKILL.md`. Older new entries were spot-checked, not all re-read.
- **T4.AC5: met.** DOC:913 and DOC:1473-1481. The file has 129 ids with no duplicate or gap, and no entry lacks a field.
- **T4.AC6: met.** T4.AC6@PLAN:108. A plain `git status --short` shows only untracked `.dev/` paths and `DOC`. The guard blocked the path-filtered form that names `.claude`, so I did not run that exact command.
F6.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:498 anchor=src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:124 anchor="one entry naming both files where a place is the same stop as an earlier entry" chk=n,y,n,y family=same-stop-both-files fix=add P-62 to the `sc-workflow-protocol` coverage row and name `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, line 124, in the "File and step" line of P-62 first=A4 origin=late: The workflow skill also holds the stop entered as P-62 (the plan check refuses a push). Line 124 says that when the plan check refuses, the worker does not push and ends with a `DECISION NEEDED:` line naming the open blocker ids. P-62's own source, `launch-prompt.md` line 54, sends the worker to that file's stop definition. Entry P-111 even says "that line also covers the refused check of entry P-62". The coverage row lists only P-111, so the sentence at line 457 of the list, "every entry with a stop written in a file of the folder", is false for this folder. The ledger row for line 124 can keep P-111 if each line gets only one id.
