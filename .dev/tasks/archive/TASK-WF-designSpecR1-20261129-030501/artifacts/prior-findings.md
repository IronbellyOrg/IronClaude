review: 3 of 3

Final re-review of TASK-WF-designSpecR1-20261129-013127 (second surgical repair). Reviewer: reflect-reviewer, opus class, read-only. Baseline: TASK-WF-designSpecR1-20261129-012209 (archived). Prior: re-review 1 (`./re-review-1.md`). The diff it read: `diff -w baseline candidate`, 13 changed hunks, also in `./plan.diff`. Kept as returned, with the file paths of the other plans left out.

**Evidence (diff -w; line numbers are from the revised plan)**
- L6: slug changes from 012209 to 013127.
- L43: "./artifacts/policy-hash.txt" becomes ".dev/estimation/policy-hash.txt (tracked in git, ... not in this package)".
- L49: "(only Task 8 calls it)" becomes "(Tasks 8 and 11 call it)".
- L59: survey.json now holds counts for every repository. The list and read time are written there for public repositories only. For non-public ones they go to "local/pending/survey-local.json". The list holds "the closed claimed issues only".
- L62: the list and `read_time` are "for public repositories only".
- L84: the check "fewer claimed closed issues than the list" becomes a check by issue number. The list is read from survey.json or "local/pending/survey-local.json", and a missing list stops the run with a named error.
- L87: adds tests for a missed listed issue hidden by an extra unlisted one, for survey-local.json, and for a missing list.
- L95: "Task 8 finalizes the snapshot" becomes "Tasks 8 and 11 finalize snapshots".
- L99: the hash path becomes ".dev/estimation/policy-hash.txt". L100 adds a test that two different last lines give different identifiers.
- L155: Task 11 reads both survey files, then "computes the new identifier, calls `finalize`".
- L160: adds "sits in a folder named by its own identifier".
- L192: adds "(the Task 11 snapshot, N-1)".

**Prior findings**

| id | status | why |
|---|---|---|
| N-1 | resolved | L49, L95 and L155 make Task 11 call finalize; L160 checks its folder; L192 names it. |
| N-2 | resolved | L59, L62 and L84 agree: lists of non-public repositories go only to survey-local.json under local/. |
| N-3 | resolved | L59 keeps closed issues only; L84 compares by number; L87 tests the hiding case. |
| N-4 | open (Medium) | The path is fixed (L43, L99) and a test exists (L100). But L43 still puts "the next build makes a new snapshot" in Task 1's acceptance, and only Task 6 can show that. |
| N-5 | open (Medium) | L65 is unchanged; the test still has no failing control case. |
| C-002, C-004, C-005, C-006, X-001 | not regressed | L65 and L75; L43 and L99 name the same path; L26 and L40; L109 and L112; L159. |

**New findings**
- **M-1, Blocking (Safety), L155 and L161.** This text is older: it is unchanged from BASELINE L155 and L161, and reviews 1 and 2 missed it. An implementer who follows L161 ("covers every completed claim") builds a committed `evidence/registry-per-claim.md` with one row per claim from every in-scope repository, non-public ones included. That is wrong because L23 lets committed files hold only counts and distributions for non-public repositories, and the pull request goes to a repository that gh lists as PUBLIC. This is the same kind of exposure as N-2. Fix: write rows for public repositories only; put non-public rows under `local/` and keep counts in the committed file.
- **M-2, Medium, L84 against L155.** L84 fixes the guard's path to `local/pending/survey-local.json`. During the Task 11 rebuild that file is in the first snapshot's local folder (L155). An implementer who keeps L84's path gets a false "missing list" stop for any non-public in-scope repository. Fix: L84 should read the list from the folder the build reads.
- **M-3, Note, L155 against L160.** Task 11's text never writes `snapshot_id` into the manifest (Task 8 does, at L120), and L52 does not say what `finalize` does when `local/pending/` is absent. L160 states the required result, so the task can still pass.
- **M-4, Note, L62.** No task reads `read_time`. This dates from the earlier C-007 repair.

**Checked:** all 13 changed hunks; every use of finalize, claim_issue_numbers, read_time, survey.json, survey-local.json, policy-hash.txt and local/; the dependency chains (11 to 10 to 8 to 6 and down to 2 covers `finalize`, 5 to 4 to 3 covers survey-local.json, 6 down to 1 covers the hash file); and the Task 14 scope check (every new path is under `.dev/estimation/`). No acceptance line was found that depends on a later task, other than the one in N-4.

Verdict: FAIL. M-1 is an open Blocking finding.

counts: blocking=1 label_high=0 medium=1 note=2

Orchestrator check after the review (not part of the reviewer's card): a read-only `gh repo list IronbellyOrg` shows 40 of the first 40 listed repositories PRIVATE, and `IronbellyOrg/IronClaude`, where the pull request goes, is PUBLIC (CLAUDE.md and the gh view of the first session), so M-1 is live whenever a non-public repository holds claims (transcript folders exist for <non-public repository> issue 5 and <non-public repository> issues 533 and 536; UNVERIFIED whether they hold claim comments).

## Findings block
```findings-v1
{"id":"M-1","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"The per-claim table covers every completed claim","claim":"committed registry-per-claim.md holds per-claim rows of non-public repos, against L23; older text"}
{"id":"M-2","severity":"MAJOR","blocking":false,"category":"contradiction","anchor":"survey-local.json","claim":"L84 pending path vs L155 first-snapshot folder; Task 11 guard may stop falsely"}
{"id":"M-3","severity":"MINOR","blocking":false,"category":"other","anchor":"calls `finalize` so that the rebuilt dataset","claim":"Task 11 omits writing snapshot_id; finalize with absent local/pending unstated"}
{"id":"M-4","severity":"MINOR","blocking":false,"category":"other","anchor":"read_time","claim":"read_time has no reader"}
{"prior":"N-1","status":"resolved"}
{"prior":"N-2","status":"resolved"}
{"prior":"C-002","status":"resolved"}
{"prior":"C-004","status":"resolved"}
{"prior":"C-005","status":"resolved"}
{"prior":"C-006","status":"resolved"}
{"prior":"X-001","status":"resolved"}
```
