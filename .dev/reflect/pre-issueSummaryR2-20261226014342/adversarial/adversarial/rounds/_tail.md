## Scoring Matrix

Taxonomy level per point: L1 surface, L2 structural, L3 state and guard mechanics.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L1 | Variant 1 | 92% | Both advocates: three grades plus a list of what was checked clean tell the reviser what matters; advocate 2 conceded in round 2. |
| C-001 | L2 | both/merge | 95% | Same finding in both cards; the reason given at plan:83 is false against create.md:3. Blocking (Decision). |
| C-002 | L2 | both/merge | 95% | Same finding; the sentence required by source:93 is absent. Blocking (Missing). |
| C-003 | L2 | both/merge | 95% | Same finding; the check required by source:99 is absent. Blocking (Missing). |
| C-004 | L3 | both/merge | 90% | Blocking (Missing). Merged fix agreed in round 2: one declared probe helper, read with the same lookup code as later. |
| C-005 | L3 | Variant 2 | 90% | Blocking (Decision). Advocate 1 conceded Variant 2's fix is better: an unresolved read counts as contaminated or unverifiable. |
| C-006 | L3 | both/merge | 92% | Blocking (Decision). Advocate 1 conceded its exemption was too wide; only the record and the final message become optional. |
| X-001 | L3 | Variant 1 | 90% | Medium. Advocate 2 conceded: a refused reply returns before any group file is built (build_shortlist.py:131-132); code 2 needs broken inputs or a broken call. A stop rule is still added. |
| X-002 | L3 | Variant 1 | 90% | Medium. Advocate 2 conceded: no verdict, count or acceptance check reads the path list. |
| X-003 | L3 | Variant 2 | 95% | Blocking (Decision). Advocate 1 conceded: 201 finished helper replies end without a line break while saved reply files end with one, so the normal case can flip the verdict. |
| X-004 | L2 | Variant 2 | 95% | Blocking (Decision). Advocate 1 conceded and ran the check: it passes with one wrong pattern. |
| U-001 | L3 | Variant 1 | 95% | Blocking (Decision). Advocate 2 conceded Variant 2 missed it; fix limited to marker words and lines that are neither a number nor None. |
| U-002 | L2 | Variant 1 | 85% | Medium on narrower ground: the limit is unstated; the predicted effect on counts is not supported (198 of 201 real replies add no line). The control-run blame rule is dropped. |
| U-003 | L3 | Variant 1 | 92% | Medium. Both advocates saw several records with one message id in real transcripts. |
| U-004 | L1 | Variant 1 | 88% | Medium. The general rule at plan:20 partly covers it. |
| U-005 | L2 | Variant 1 | 88% | Medium. Mixed None replies are marked per run but not named in the result. |
| U-006 | L1 | Variant 1 | 90% | Two Notes. |
| A-001 | L3 | QUALIFY (both) | 85% | Neither card nor the plan checks that the transcript is complete when read; guard: compare the extracted reply with the text the spawn returned. |
| A-002 | L3 | REJECT (advocate 1, advocate 2 in round 2) | 88% | The plan has no cleanup step, the new location is shared with real draft folders that hold tracked files, so the final check must name the test's own folders exactly. |

Diff points won: Variant 1: 9 (S-001, X-001, X-002, U-001, U-002, U-003, U-004, U-005, U-006). Variant 2: 3 (C-005, X-003, X-004). Merge of both: 5 (C-001, C-002, C-003, C-004, C-006).

## Convergence Assessment

- Points resolved: 19 of 19 (17 diff points and 2 shared assumptions)
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 3 points, L2 6 points, L3 10 points; every level covered, no forced round
- Invariant probe (Round 2.5): see invariant-probe.md
- Unresolved points: none. One small difference was closed in round 2: advocate 1 dropped its round 1 view that an existing reviewer subagent is enough for the pre-call check and both now ask for a declared probe call.
- Omissions: none; both advocates answered A-001 and A-002
