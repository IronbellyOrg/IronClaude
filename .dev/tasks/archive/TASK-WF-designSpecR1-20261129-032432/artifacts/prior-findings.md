review: 4 of 4

Last check of TASK-WF-designSpecR1-20261129-030501 (third surgical repair; owner-approved extra review). Reviewer: reflect-reviewer, opus class, read-only. Baseline: TASK-WF-designSpecR1-20261129-013127 (archived). Prior: `re-review-2.md` of the archived package. The diff it read: `diff -w baseline candidate`, 5 changed hunks, also in `./plan.diff`. Kept as returned.

**Evidence (diff -w, 5 changed hunks, candidate line numbers)**
- L6: the slug changes from 013127 to 030501.
- L84: before, the non-public list was read "from `.dev/estimation/local/pending/survey-local.json`". After, it is read from "the input folder of the build", which is `pending/` for the first build and "`<dataset or local>/<first snapshot identifier>/` for the Task 11 rebuild".
- L155: before, Task 11 read the survey files "from the first snapshot's folders". After, it reads them "from the input folder of the build (Task 5), here the first snapshot's folders". Before, the rows covered "every completed claim in the dataset". After, they cover only claims "of a public repository". A non-public repository gets "counts only", and its rows go to `local/evidence/registry-per-claim-local.md`.
- L161-163: before, the line read "covers every completed claim". After, a new line says the rebuild guard "reads the list from the first snapshot's folder" (M-2), the table "holds counts only for a non-public repository", and a new fixture test checks both files.
- L183: before, "the exclusions with reasons from `rejects.jsonl`". After, "the exclusion counts per reason ... (counts only for non-public repositories)".

**Prior findings**

| id | status | why |
|---|---|---|
| M-1 | resolved | L155 and L162 keep per-claim rows of public repositories only in the committed file. Non-public rows go under `local/`, which is ignored (L35, L41). L163 is a test that can fail. L183 also removes per-record exclusions from the committed draft. |
| M-2 | resolved | L84 and L155 now name the same input folder for both builds. Finalize moves `survey.json` and `survey-local.json` into the identifier folders (L49, L59). L161 checks this at rebuild time, and that check can fail. |

Not regressed: the one gh-call test (L65, L75); the policy hash and its re-freeze rule (L43, L99, L100); the O-9 values stored as `illustration: null` (L26, L40); the `issue-<N>` and `issue-<N>-<words>` repository rule (L109, L112); the planted-path test (L159); `finalize` in both Task 8 and Task 11 (L49, L95, L120, L155); the non-public lists kept under `local/` (L59, L62, L84).

**New findings**
- **P-1, Medium, L49 against L155.** An implementer who follows L49 builds a router that "refuses to write a per-record file anywhere else" than the two pending folders. If Task 11 writes its rows through that router, the new `local/evidence/registry-per-claim-local.md` write raises an error. This is Medium, not Blocking, because L155 never says Task 11 must use the router. The same clash already existed in the baseline for the committed public `evidence/registry-per-claim.md`. Fix: L49 allows per-record writes anywhere under `local/` and in the named per-claim evidence file.
- **P-2, Note, L183.** "(counts only for non-public repositories)" suggests that public repositories may get more than counts, but the sentence already says counts per reason. Both readings are safe.

**Checked:** every committed output for per-record rows of a non-public repository (`registry-per-claim`, `baseline-arm0`, `table.json`, `table-report.md`, `proposal.md`, `source-survey.md`, `findings.md`, `preregistration.draft.json`, `rejects`): only distributions and counts remain. The new local file: Task 11 writes it and nothing needs to read it. Forward references: the L84 mention of Task 11 is rule text, not a Task 5 acceptance line; L161 is Task 11's own check. Restated rules (`input folder`, `survey.json`, `survey-local.json`, `local/pending`, `local/evidence`) agree at L59, L62, L84 and L155. Tests that cannot fail: none (L161, L163). The Task 14 scope check: every new path is under `.dev/estimation/`. Dependency chains: 11 to 10 to 8 to 6/7 to 5 to 4 to 3 to 2 to 1, and 13 to 11. The reviewer did not re-grade N-4, N-5, M-3 or M-4 (the repair did not change them) and could not check sha256 values (no way to run commands).

Verdict: PASS (with notes)

counts: blocking=0 label_high=0 medium=1 note=1

## Findings block
```findings-v1
{"id":"P-1","severity":"MEDIUM","blocking":false,"category":"contradiction","anchor":"it refuses to write a per-record file anywhere else","claim":"L49 router refuses per-record writes outside pending roots; L155 writes per-claim rows to local/evidence/ (and, older, to evidence/)"}
{"id":"P-2","severity":"NOTE","blocking":false,"category":"wording","anchor":"(counts only for non-public repositories)","claim":"L183 parenthetical implies public repos may get more than counts; sentence already says counts per reason"}
{"prior":"M-1","status":"resolved"}
{"prior":"M-2","status":"resolved"}
```
