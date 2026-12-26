abaa3f3ce58fb12b41eba561c2fe1af47129e2d2 tree=57c8b657d7a66d1dee8e646205d8e60eb79487a0 review=r3-2
F1.1 resolved
F1.2 resolved
F1.3 resolved
F2.1 resolved
F2.2 resolved
F2.3 resolved
F3.1 resolved
F3.2 resolved
- **T4.AC1: met.** T4.AC1@.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/read-check.py:87 (run over the 19 folders without its merge option: 213 files expected, 213 answered, 0 incomplete)
- **T4.AC2: met.** .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:468, :515, :519, :521, :579, :586, :587 (the required rows; no ledger row lacks a disposition, and no place a helper listed lacks a row)
- **T4.AC3: met.** docs/designs/decide-call-sites.md:461-498 (38 folder rows)
- **T4.AC4: met.** docs/designs/decide-call-sites.md:1366 matches src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:53; docs/designs/decide-call-sites.md:1436 matches conflict-mechanical.md:109 and src/superclaude/commands/pr-submit.md:81
- **T4.AC5: met.** docs/designs/decide-call-sites.md:1433-1441 (125 entry ids, none repeated, each entry has all 7 field lines)
- **T4.AC6: met.** T4.AC6@docs/designs/decide-call-sites.md:1 (`git status --short` shows only untracked `.dev` paths and this file)
F4.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:1377 anchor=src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:361 chk=n,y,n,n family=entry-count-omits-message fix=change "three messages" to four, add the quote "Publish those commits yourself if you want them on the PR, otherwise drop them" (line 361), and add its row to t4-claims.md first=A3 origin=late: entry P-119 (what to do with a fix that was not pushed) says "three messages to the operator name two ways on", but lines 361 and 362 hold four. The missing one is the stop where the fix commit sits on top of other local commits that are not on the pull request. The latest repair did not introduce this.
F4.2 sev=note trigger=none ac=scope at=src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:455 anchor=src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:348 chk=n,n,n,n family=missed-stop fix=add ledger rows for lines 348 and 455, each with an entry or a reason for leaving it out first=A3 origin=late: two halts in the pull request skill leave a matter to a person and have no row or entry. Line 348 (the evidence check refuses) says "stop for the repository owner". Line 455 halts on a finding marked as needing a human decision. Neither line shows a question or two options, so I cannot say that either meets the list's definition of an asking place.
