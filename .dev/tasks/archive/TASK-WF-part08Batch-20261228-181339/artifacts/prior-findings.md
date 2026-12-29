Plan check of part 08 by two read-only reviewers on different model classes, merged by the session that wrote the plan. No debate step and no separate evidence validator ran, so this is weaker than a full tiered reflection.

The plan names files and functions that exist and covers the draw, trimming, planting and reader steps. Two acceptance checks are too weak.

## Blocking

**F1. Blocking (Missing):** the packet check can pass a planted case that lost its defect (plan line 51). Item 5 of the source asks that every planted case be found in the packet and every case file be compared with its recorded hash; no step records those hashes or requires each planted slot to have a planted line. Both reviewers found it.

**F2. Blocking (Decision):** the last task accepts a failing sync check and leaves the full test run to the hosted checks without requiring that they pass (plan line 64; SPEC.md NFR-03).

## Medium

**F3. Medium:** no acceptance check shows that only the experiment folder and `.dev/tasks/` changed (plan line 65).

## Notes

**F4. Note:** the pull request text does not quote the hosted test result.

## Findings block

```findings-v1
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"missing-requirement","anchor":"A saved check, run on the written packet, finds in it every planted line","refs":["source.md:15"],"claim":"A planted case that lost its defect can reach the reader, because no hashes are recorded and no step requires each planted slot to have a planted line."}
{"id":"F2","severity":"CRITICAL","blocking":true,"category":"unpassable-check","anchor":"`make verify-sync` is run and saved with its known local-only failures; `make test` is left to the hosted checks.","refs":[".dev/eval-workspaces/exp-find-then-disprove/SPEC.md:220"],"claim":"The task can finish without any passing test or sync evidence that the specification asks for."}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"`./artifacts/t3-counts.md` holds added, deleted and total counted lines","refs":["source.md:23"],"claim":"Nothing checks that only the experiment folder and .dev/tasks changed."}
{"id":"F4","severity":"MINOR","blocking":false,"category":"missing-requirement","anchor":"the pull request text lists the trimming removals' file","refs":[".dev/eval-workspaces/exp-find-then-disprove/SPEC.md:220"],"claim":"The pull request text does not quote the hosted test result."}
```
