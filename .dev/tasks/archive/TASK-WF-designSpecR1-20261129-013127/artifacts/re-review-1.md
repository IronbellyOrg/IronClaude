review: 2 of 3

Re-review of package TASK-WF-designSpecR1-20261129-012209 (the first surgical repair of TASK-WF-designSpecR1-20261129-002528). The first review of this loop was the reflect run 20261129002947 (`.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/REPORT.md`). The re-reviewer labelled its own card "review: 3 of 3" because it was told reviews 1 and 2 were the two earlier reflect runs; the first run belonged to the plan that was regenerated, so within this loop this is review 2 of 3. The text below is the re-reviewer's card, kept as it was returned.

Prior findings

| id | status | why |
|---|---|---|
| C-002 | resolved | L65 checks every tool at run time; L75 binds `acquire.py`. |
| C-004 | resolved | L43 adds a hash file with reasons; L99 refuses on mismatch and tests a re-freeze. |
| C-005 | resolved | L26 and L40 both exempt O-9; this matches L181. |
| C-006 | resolved | L109 accepts `issue-<N>-*` with the number boundary; L112 tests both. |
| X-001 | resolved | L159: a dropped path now breaks the per-pull-request count. |
| C-003 | resolved | L155 names the rebuild inputs. Its L49 wording causes N-1. |
| C-007 | resolved | L71 scans every comment; L84 fails only on fewer. It causes N-2 and N-3. |

New findings
- **N-1, Blocking (Decision), L49.** This is a regression from the C-003 repair. An implementer who follows L49 ("only Task 8 calls it") builds a Task 11 snapshot that stays in `pending/` with a null `snapshot_id`. That is wrong because L168 and L196 need it at its own identifier. Fix: Tasks 8 and 11 both call `finalize`.
- **N-2, Blocking (Decision), L62 against L59.** This comes from the C-007 repair. An implementer who follows L62 builds a committed `survey.json` that lists the issue numbers of non-public repositories. That is wrong because L59 and L23 keep that list under `local/` only. If L59 is followed instead, the L84 guard finds no list for those repositories and can never fail. Fix: L62 and L84 name both places.
- **N-3, Medium, L59 and L84.** The plan never says whether the list holds all claimed issues or only closed ones. If it holds all, it includes the open issue 721, so the live guard fails. The guard also compares counts, not issue numbers, so a newly found issue can hide a missed one.
- **N-4, Medium, L43 and L99.** The hash file sits in this package's `./artifacts/`, which moves to `done/` when the plan finishes, so a later rebuild refuses to run. Also, "the next build makes a new snapshot" can only be shown once Task 6 exists, and no test checks it.
- **N-5, Medium, L65.** The test has no failing control case, such as a planted `-X POST` call.

Verdict: FAIL. N-1 and N-2 are open Blocking findings.

counts: blocking=2 label_high=0 medium=3 note=0

## Findings block
```findings-v1
{"id":"N-1","severity":"CRITICAL","blocking":true,"category":"other","anchor":"only Task 8 calls it","claim":"only Task 8 calls finalize; Task 11 snapshot never gets its identifier (L196)"}
{"id":"N-2","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"claim_issue_numbers","claim":"L62 puts non-public claim_issue_numbers in committed survey.json; L59 says local only"}
{"id":"N-3","severity":"MAJOR","blocking":false,"category":"other","anchor":"claim_issue_numbers","claim":"list scope unstated; open issue 721 fails guard; counts not sets"}
{"id":"N-4","severity":"MAJOR","blocking":false,"category":"other","anchor":"policy-hash.txt","claim":"hash file moves with package; new-snapshot rule untested"}
{"id":"N-5","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"test_gh_calls.py","claim":"gh-call test has no failing control"}
{"prior":"C-002","status":"resolved"}
{"prior":"C-004","status":"resolved"}
{"prior":"C-005","status":"resolved"}
{"prior":"C-006","status":"resolved"}
{"prior":"X-001","status":"resolved"}
```
