# Error codes

The 37 codes of this skill, by wave. The same table is in `data/error-codes.json`, and a test compares the two in both directions. Exit codes: 0 done, 1 a check failed (fix the input and rerun), 2 usage or config error, 3 a GitHub read failed three times, 4 refused by a guard, 5 needs a person (a wait). "none" means the command stops and prints no result block.

| Code | Wave | When | Effect | Exit |
|---|---|---|---|---|
| `E-ITER-NOT-A-PERSON-SESSION` | before 0 | the command is started as a worker | the command stops; no result block | none |
| `E-ITER-RUN-NOT-FOUND` | before 0 | a run id names no run folder | usage stop | 2 |
| `E-ITER-CONFIG-MISSING` | 0 | the team file or a pointer target does not exist | stop | 2 |
| `E-ITER-CONFIG-INVALID` | 0 | the team file breaks a rule; the key path is named | stop | 2 |
| `E-ITER-GH-AUTH` | 0 | gh is not signed in or lacks a scope | stop | 4 |
| `E-ITER-WRITER` | 0, 11 | the gh login is not the configured writer | stop | 4 |
| `E-ITER-REPO-REFUSED` | 0, 11 | a repository is not one the config names, or at wave 11 the configured Project is not the one intake recorded | stop | 4 |
| `E-ITER-REPO-UNREADABLE` | 0 | a configured repository cannot be read | stop | 3 |
| `E-ITER-REPO-RENAMED` | 0, 10, 11 | a repository's node id no longer matches its name | stop | 4 |
| `E-ITER-PROJECT-FIELD` | 0 | a Project field or option the config names is missing | stop | 2 |
| `E-ITER-NO-ITERATION` | 0 | no Iteration can be picked | stop | 2 |
| `E-ITER-ROLE-UNRESOLVED` | 0 | a branch role has no identity file entry and no ruling | wait for the approver (branch-role ruling) | 5 |
| `E-ITER-NO-REVIEW-ENGINE` | 0 | superclaude review merge, ledger or fixcheck is not available | stop before any worker starts | 2 |
| `E-ITER-RUN-LOCKED` | any | another session holds the run lock | stop | 4 |
| `E-ITER-GH-READ` | any | a GitHub read failed three times | stop | 3 |
| `E-ITER-RULING-INVALID` | any | a ruling breaks its rule; 4 when the approver quote is missing | stop | 2 |
| `E-ITER-SNAPSHOT-COUNT` | 1 | the second live count does not match the snapshot | check failed | 1 |
| `E-ITER-OVERWRITE-REFUSED` | 1-4, 9, R | a run file was changed outside its one writer, or an installed file hash changed | stop | 4 |
| `E-ITER-WORKER-STALLED` | 2-4, 9, R | a replacement worker also failed, or the guard preflight refused | stop | 4 |
| `E-ITER-CYCLE` | 3, 7 | the dependency graph has a cycle | not a stop; fix the input and rerun | 1 |
| `E-ITER-THEME-TOO-LARGE` | 3 | a theme exceeds the size limit | not a stop; fix the input and rerun | 1 |
| `E-ITER-REVIEW-CAP` | 4, 9, R, 10-12 | the ledger holds 3 rounds with rows still blocking | wait for the approver | 5 |
| `E-ITER-NO-OWNER` | 6 | a story has no candidate | not a stop; fix the input and rerun | 1 |
| `E-ITER-ROUTE-MISSING` | 7, 8 | a handoff needs a route and has none | not a stop; fix the input and rerun | 1 |
| `E-ITER-HAND-EDIT` | 8 | a hand edit inside a fenced body | stop | 4 |
| `E-ITER-HAND-EDIT-UNVERIFIED` | 8 | a published copy could not be read to verify hand edits | stop | 3 |
| `E-ITER-LIVE-DRIFT` | 10, 11 | a live value differs from the plan | not a stop; `live` exits 1, and inside apply a changed value is a drift row (E-ITER-WRITE-DRIFT) | 1 |
| `E-ITER-LIVE-STALE` | 10, 11 | the live read or apply-plan.tsv is older than the last build or ruling, or at wave 11 the newest live read is not later than the approval | stop | 4 |
| `E-ITER-REVIEW-STALE` | 10 | the review hashes differ from the current plan hash | stop | 4 |
| `E-ITER-NOT-APPROVER` | 10 | the person recording the approval is not the approver | stop | 4 |
| `E-ITER-APPROVAL-REFUSED` | 10 | the approval line is not the exact line | stop | 4 |
| `E-ITER-APPROVAL-STALE` | 10-12 | the approval no longer matches the plan hash | stop | 4 |
| `E-ITER-NOT-APPROVED` | 11 | no approval row is recorded under the id given to `apply --approved` | stop | 4 |
| `E-ITER-KIND-NOT-APPROVED` | 11 | the plan holds a write kind this version does not run (a blocked-by kind) | stop | 4 |
| `E-ITER-WRITE-FAILED` | 11 | a write, a read-back or the count rule failed, or the guard refused `approved` | not a stop; outcome partial | 1 |
| `E-ITER-WRITE-DRIFT` | 11 | a value changed since planning, or the read-back shows another value | not a stop; outcome partial | 1 |
| `E-ITER-WATCH-NOT-READY` | 11 | ready-check lists a story this run approved that the watcher would skip | not a stop; outcome partial | 1 |

Every stop prints the result block of `refs/return-contract.md` last, except a wait (exit 5, one `DECISION NEEDED:` line) and the two cases marked "none" or "usage stop".
