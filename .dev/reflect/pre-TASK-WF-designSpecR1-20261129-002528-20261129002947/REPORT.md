# Reflect report: pre-execution review (UC-1) of the regenerated P0 plan for issue 721

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.87          # mean of the two blind-calibrated Tier 2 cards (0.86 and 0.88); the Tier 1 card calibrated at 0.72
citations_total: 60
citations_revalidated: 60
citations_dropped: 3
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
finding_counts: {blocking: 5, label_high: 3, medium: 6, note: 2}
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 60`: size of the re-Read sample (at most `citations_total`).
> - `citations_dropped: 3`: drops observed in the sample only. This is the field that gates promotion.
> - `citations_dropped_extrapolated: 3`: population estimate, recording only.
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## Summary

The regenerated plan is much closer than the first one but is still not ready to run as written. Five findings are Blocking and six are Medium. The review run is complete and its evidence was re-read (status above). The five Blocking findings are small repairs to acceptance lines, one constraint and one test; all nine Blocking findings of the first review are fixed in the new text.

- What was reviewed: the 14-task plan `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md` (phase P0, the evidence phase of the design for issue 721; it replaces `TASK-WF-designSpec-20261128-231131`) against its spec `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md` (the design plus section 12, the revision list from the first review).
- How: a Tier 1 grounded pass (calibrated 0.72), then two reviewers on different model classes (analyzer on haiku, qa on opus; the executor class sonnet was excluded), blind calibration of each card (0.86 and 0.88), a two-round debate between two advocates that ended in agreement on 22 of 23 debated points (the last one settled by the orchestrator), and an independent invariant probe that found 12 unaddressed risks, 3 of them HIGH.
- The coverage matrix is lexical and cannot judge a spec whose requirements are labelled `FR-n`: 0 labelled ids were parsed, 81 requirement-bearing spans were inferred and quote-checked, and 47 matched by word overlap (0.5802). 35 of the 81 belong to phases P1 to P3, which the plan defers on purpose (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:19`). Of the 46 P0 rows, 38 matched (0.8261); the other 8 are delivered in substance (see Coverage verdict).
- The debate did not formally converge: three HIGH invariant findings are open (see Debate outcome), so the merged result is marked partial by the adversarial step, although the diff-point agreement was 22 of 23. The three HIGH items refine fixes of findings already graded; they add no new Blocking finding.

**Citation keys used in the tables below:** `P:N` and `plan:N` = line N of `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md`; `S:N` and `spec:N` = line N of `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md`; `R:N` and `merged-requirements.md:N` = line N of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`. A path written out in full is cited as written.

## Verdict (merged card)

FAIL. The plan cannot be accepted as written: five findings are Blocking.

| Grade | Count | Findings |
|---|---|---|
| Blocking (Decision) | 3 | C-005, C-006, X-001 |
| Blocking (Missing) | 2 | C-002, C-004 |
| Medium | 6 | C-001, C-003, C-007, C-010, C-011, C-012 |
| Note | 2 | C-008, C-014 |

Total: 13 findings (5 Blocking, 6 Medium, 2 Note). Ten further debated points are not defects or are descriptive only (see Debate outcome and Withdrawn or not required). The debate did not fully converge: 12 invariant probe findings are unaddressed, 3 of them HIGH (see Invariant probe and Debate outcome).

## Findings

Rows are ordered Blocking, Medium, Note. Counts: 5 Blocking (C-002, C-004, C-005, C-006, X-001), 6 Medium (C-001, C-003, C-007, C-010, C-011, C-012), 2 Note (C-008, C-014).

| # | Grade | Location (path:line) | What is wrong and the affected action | Evidence (path:line, quoted) | Fix |
|---|---|---|---|---|---|
| 1 (C-002) | Blocking (Missing) | P:65, P:52, P:75 | survey.py calls `gh api repos/...`, but no test checks `--method GET`, the repo name or `mutation` (repeats INV-008 and M-16 of the earlier report at S:268). The check must also cover repository naming for the acquisition module: P:75 checks write forms and GET only. Affects Task 3 acceptance | S:268 "must cover every module that calls `gh`"; P:52,75 test only visibility.py and acquire.py; P:52 "every `gh api repos/...` call in the module"; P:75 "a test greps `acquire.py`" | Add the grep test to Task 3. Extend it to visibility, survey and acquisition (repository naming, GET, no GraphQL `mutation`), allowing the two documented exceptions of P:22. The test must cover every `tools/*.py` by glob and check the argument lists at run time through the recorded-response harness: `gh search issues` and `gh repo list` are not `gh api repos/...` calls, and a split argument list or a shared helper passes a text search. [base V2 row 2; V1 row 2 merged; INV-009 added] |
| 2 (C-004) | Blocking (Missing) | P:37 | Task 1 saves no policy hash, so a policy edit before the builds of Tasks 6, 8 and 11 passes (repeats INV-005 of the earlier report at S:268, not the quantile item INV-005 of the probe below). Affects every build | S:268 "A manifest hash is no proof of order"; P:99; P:99 "refuses to run when `.dev/estimation/policy.json` is missing" | Save the policy SHA-256 in ./artifacts; the builder refuses on a mismatch. Add a re-freeze rule: a deliberate policy change gets a new hash, a new snapshot and a recorded reason. Without it the fix blocks any correction (one is already forced, see C-005) or invites a quiet re-save of the hash, which removes the proof. [base V2 row 4; INV-010 added] |
| 3 (C-005) | Blocking (Decision) | P:40, P:26 | The acceptance forces an illustration value for O-9 (margin M, confusion cap, minimum coverage), which no source gives. Task 13 says there is none, and P:26 says such values are reported at the illustration value or at several values. An owner value is fixed by an acceptance line. The same requirement is in Constraint P:26, which binds every task, so P:26 and P:40 must both be corrected. Affects the Task 1 check | P:26 "holds its illustration value"; P:40 "no owner value is null"; P:181 "no illustration chosen"; R:625 "No value is proposed where the sources proposed none" | Exempt O-9: `illustration: null` with a reason. Correct both P:26 and P:40; correcting P:40 alone leaves P:26 forcing an invented value that contradicts P:181 and R:625. [base V2 row 3; INV-011 added] |
| 4 (C-006) | Blocking (Decision) | P:109 | Deriving the repo needs a cwd component equal to `issue-<N>`. Of 53 issue transcript folders under `~/.claude/projects` on this host, 35 are plain `issue-<N>` and 18 are worded `issue-<N>-<words>` (11 of the 18 are issue 655; `worktrees/IronClaude/issue-834-clean` exists), so those sessions lose their repository (P:109 also attributes by branch) and active hours drop while the P:112 tests pass. Affects the figures of Tasks 8, 10, 12 and 14 | P:109 "a path component of `cwd` is `issue-<N>`"; CLAUDE.md "--name issue-<N>-<words>"; P:112 test list has no worded folder and no prefix collision | Accept `issue-<N>-*`; add a test. Keep the number boundary (`issue-72` must not match `issue-721`, as the branch rule `issue-<N>-` already does); the tests need a worded folder and a prefix collision. [base V2 row 5; INV-012 added] |
| 5 (X-001) | Blocking (Decision) | P:159, P:155, P:158 | Task 11's negative test contradicts its classifier. Adding an unmatched input path makes the classifier list it as `unmapped:`, which satisfies the coverage rule rather than failing it, so the planted-path test cannot fail (S:260 permits unmapped listings). The required acceptance check cannot fail as described without rejecting permitted output. Affects the Task 11 acceptance check and the dataset-wide path test | P:155 "lists unmatched paths as `unmapped:<top folder>`"; P:158 tests that listing; P:159 "a planted unmapped path makes it fail"; S:260 permits paths listed as unmapped | Plant a path that is dropped: missing from all three accounting outputs, or remove its unmapped accounting entry after classification. Require that corrupted result to fail. Also check that, per pull request, mapped plus ignored plus unmapped paths equal the acquired paths, and handle `files_truncated` (P:71 "gets the quality flag `files_truncated`"; P:161 "the share of paths that were mapped, ignored or unmapped"), so truncated pull requests do not pass with paths never acquired. [base V2 row 7 grade raised to Blocking; V1 row 1 merged; INV-013 added] |
| 6 (C-001) | Medium | P:37, P:192 | The baseline records no initial tracked-file contents. A pre-existing tracked edit outside allowed prefixes is attributed to this work by the final scope check. This is a false-failure risk, not an observed blocker in the supplied starting state | P:37 saves HEAD plus untracked and ignored lists; P:192 compares tracked changes against that HEAD | Record initial tracked differences and content hashes; distinguish unchanged pre-existing differences from subsequent edits. [V1 row 3 and G1 added] |
| 7 (C-003) | Medium | P:155 | Task 11 rebuild has no stated input. Task 8 `finalize` renamed `pending/` (raw, survey.json) to the first id. No task says where the rebuild reads raw, the survey count and the intervals, or forbids re-acquiring, which would change the population. This is an interface gap, not a blocker: the first snapshot survives and the scan runs once (P:109, P:155). Affects the Task 11 rebuild (P:160) and the Task 5 guard | P:48 "renames the `pending` folder"; P:95 "writes ... into the pending folder" | Rebuild from the first snapshot's raw, survey and interval file into a new pending folder, with no re-acquisition. [base V2 row 1; grade changed from Blocking (Decision)] |
| 8 (C-007) | Medium | P:71, P:84 | The source of "claimed issue" is unstated: the guard either compares the search with itself or fails on search lag. The survey and the acquisition read at different times, so an issue claimed and closed between them either makes the guard fail the live build of Task 6 although nothing is wrong or, if acquisition takes its issues from the survey, the guard can never disagree | P:84 "differs from the `claim_issues_closed`" | Scan all comments; fail only when fewer are found. Store the read time of the survey, or re-run the count at acquisition. [base V2 row 6; INV-003 added (HIGH)] |
| 9 (C-010) | Medium | P:196, P:192 | The allowed number sources leave out source-survey.md, but P:192 asks for source coverage; Task 9 counts come from snapshot 1 while the proposal uses the later snapshot | P:131; P:131 names the snapshot finalized in Task 8 and P:192 names the snapshot the proposal was built from | Add the file; name the snapshot identifier beside every reused figure. [base V2 row 10; V1 G4 wording merged] |
| 10 (C-011) | Medium | P:131 | The board, a source the owner named, is not surveyed | `.dev/iterations/iteration-3/stories/721.md:22` "and the board"; R:107 | Add a section. [base V2 row 11] |
| 11 (C-012) | Medium | P:95, P:192 | The registry hash is in no manifest field and not in the proposal's list | S:254 "content hashes" | List it. [base V2 row 12] |
| 12 (C-008) | Note | P:158 | Labels never reach the records (S:65), but the classifier needs the flag. Not blocking: S:260 says to read the flag from the raw labels and the plan follows it | P:84; S:260 "the security or data-migration flag is read from the issue labels acquired earlier"; P:155 "the flag is read from the issue labels `security` and `data-migration` acquired in Task 4" | Carry the flag in `quality_flags`. [base V2 row 8; grade changed from Medium] |
| 13 (C-014) | Note | `.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/coverage-matrix.json` | There is no row for S:268 (INV-005 to 009); the findings on `survey.py` repository checks (C-002) and the policy hash (C-004) repeat two of its items. This is a review artifact, not the plan | S:268 | Add the row. [base V2 row 14] |


## Invariant probe (Round 2.5)

Source: `invariant-probe.md` (fault-finder, independent of both advocates) [section added from the probe]. All 13 rows follow.

| ID | Category | Assumption (one sentence) | Status | Severity |
|---|---|---|---|---|
| INV-001 | state_variables | `finalize` renames "the `pending` folder", but the router has two pending roots and the interval file always sits in `local/pending/`, so which roots move, and where Tasks 8, 9 and 11 find their inputs, is undefined (P:48, P:95, P:109, P:23). | UNADDRESSED | MEDIUM |
| INV-002 | state_variables | Task 13 uses "the latest snapshot", but two hash-named snapshot folders exist and no stored field orders them (P:181, P:155, P:95, P:196). | UNADDRESSED | MEDIUM |
| INV-003 | guard_conditions | The population guard treats the Task 3 survey count and the Task 4 acquisition, taken hours later, as one moment, with no stored read time and no re-run (P:60, P:71, P:84, P:101). | UNADDRESSED | HIGH |
| INV-004 | guard_conditions | The scope rule says O-15 stays open yet fixes the population as every repository with a claim comment, and the class key has no repository part, so an "IronClaude only" decision would change every pooled figure (P:64, R:643, P:143). | UNADDRESSED | MEDIUM |
| INV-005 | count_divergence | The quantile rule is called "nearest-rank" but `floor((n-1)p)` is the "lower" rule, which differs at p75 for n of 2, 3, 6, 7, 10, 11, 14 and 15 and on (the thin classes; it never differs at p25 or p50), and P:35 fixes p25/p50/p75 while P:26 lists the range quantile as Clay's (O-6) (P:35, P:143, R:76, R:634). | UNADDRESSED | MEDIUM |
| INV-006 | collection_boundaries | The registry covers one repository but the population can span several, so records of another repository have no registry and P:159 and P:160 either fail on its paths or need an exemption the plan never gives (P:155, P:160, S:65, P:112). | UNADDRESSED | MEDIUM |
| INV-007 | interaction_effects | The plan assumes Task 8 can be re-run, but the identifier has no code-version input, `finalize` refuses an existing folder, and the executor's revert never deletes a path that is ignored and absent from both snapshots (retry.md:214), so P:125 cannot be met on a retry (P:51, P:95, P:23). | UNADDRESSED | MEDIUM |
| INV-008 | interaction_effects | The files the tools create on the side, and this review's own writes under `.dev/reflect/`, do not make the scope check fail (.gitignore:48, .gitignore:56, .gitignore:169, P:192). | ADDRESSED | LOW |
| INV-009 | sufficiency_challenge | The fix for C-002 works only if the test covers every `tools/*.py` by glob and checks the argument lists at run time, because text searches pass through a shared helper or a split argument list and `gh search issues` and `gh repo list` are not `gh api repos/...` calls (P:52, P:75, P:22). | UNADDRESSED | MEDIUM |
| INV-010 | sufficiency_challenge | The fix for C-004 stops every build after any later correction to `policy.json` unless a re-freeze rule (new hash, new snapshot, reason recorded) exists, and one correction is already forced by P:26 and P:40 against P:181 (P:37, P:99, P:181, R:637). | UNADDRESSED | HIGH |
| INV-011 | sufficiency_challenge | The fix for C-005 must also change Constraint P:26, which binds every task and forces an illustration value, or P:26 still contradicts P:181 and R:625 (P:26, P:40, R:625). | UNADDRESSED | HIGH |
| INV-012 | sufficiency_challenge | The fix for C-006 must keep the number boundary (`issue-72` must not match `issue-721`) and the P:112 tests have no worded folder and no prefix collision; on this host 18 of 53 issue transcript folders have extra words, 11 of them for issue 655 (P:109, P:112). | UNADDRESSED | MEDIUM |
| INV-013 | sufficiency_challenge | The fix for X-001 can fail only if the test checks that mapped plus ignored plus unmapped paths equal the acquired paths per pull request, and a pull request flagged `files_truncated` still passes FR-11 with paths never acquired (P:155, P:159, P:71, P:161). | UNADDRESSED | MEDIUM |

Counts: 13 rows; 12 unaddressed (3 HIGH: INV-003, INV-010, INV-011; 9 MEDIUM: INV-001, INV-002, INV-004, INV-005, INV-006, INV-007, INV-009, INV-012, INV-013), 1 addressed (INV-008, LOW). The three HIGH items refine the fixes of C-007 (INV-003), C-004 (INV-010) and C-005 (INV-011) and do not change the five Blocking grades.


## Debate outcome

Standard depth, two rounds. Agreement on the 23 debated points was 15 of 23 after round 1 and 22 of 23 after round 2 (convergence 0.9565); the one split (C-008, a defect against a Note) was settled by the orchestrator as a Note because the plan follows S:260. The invariant gate is BLOCKED_BY_INVARIANTS: three HIGH items are unaddressed (INV-003, INV-010, INV-011), so the adversarial status is `partial` and round 3 did not run (depth standard). Base variant: reviewer 2 card (0.8357 against 0.7371).

| Point | Topic | Agreed final grade | Notes |
|---|---|---|---|
| S-001 | size and grade mix of the cards | not a defect | |
| S-002 | closing statement | Note | variant 2 has no overall verdict (form) |
| C-001 | scope baseline holds no tracked-file baseline (P:37, P:192) | Medium | false-failure risk |
| C-002 | repository-name, GET and `mutation` checks miss `survey.py` and the other modules (P:52, P:65, P:75; S:268) | Blocking (Missing) | both cards |
| C-003 | Task 11 rebuild has no stated input after Task 8 renamed `pending` (P:48, P:95, P:155) | Medium | an interface gap; the first snapshot survives; variant 2's advocate moved from Blocking (Decision) |
| C-004 | no saved policy hash, so a policy edit before the builds passes (P:37, P:99; INV-005) | Blocking (Missing) | |
| C-005 | Task 1 acceptance forces an illustration value for the Task 13 fields (P:40, P:181; R:625) | Blocking (Decision) | |
| C-006 | repository derivation needs a cwd component equal to `issue-<N>`; most worktree folders are `issue-<N>-<words>` (P:109) | Blocking (Decision) | |
| C-007 | source of "claimed issue" in the Task 5 guard (P:71, P:84) | Medium | variant 1's advocate moved from not a defect |
| C-008 | labels never reach the records (P:155, P:158; S:65, S:260) | Note | split not a defect against Note; the plan follows S:260 |
| C-009 | Task 4 acceptance and the manifest of Task 6 (P:71, P:76, P:95) | not a defect | |
| C-010 | two snapshots; allowed number sources omit `source-survey.md` (P:131, P:192, P:196) | Medium | |
| C-011 | the board is not surveyed (P:131; story line 22) | Medium | |
| C-012 | the registry hash is in no manifest field and not in the proposal's hash list (P:95, P:192) | Medium | |
| C-013 | throwaway file in the live `src/` (P:198; S:252 asks for it) | not a defect | |
| C-014 | no matrix row for S:268 | Note | review artifact, not the plan |
| C-015 | walk of the coverage matrix | not a defect | |
| X-001 | the planted-unmapped-path test of Task 11 cannot fail (P:155, P:158, P:159) | Blocking (Decision) | both advocates |
| X-002 | "this package" naming in `scope_check.py` (P:192) | not a defect | P:6 holds the slug; the check runs before the archive move |
| X-003 | Task 11 is too large (P:155) | not a defect | |
| A-001 | section 12 binds the regenerated plan | ACCEPT | binding content, not inherited severity |
| A-002 | executor runs tasks in order, reviews each against its own acceptance block, archives after its final review | ACCEPT | |
| A-003 | the story file and the merged requirements are requirement sources | QUALIFY | cited requirements bind |


## Withdrawn or not required

- C-009 (base row 9): not a defect; Task 4 writes the query text and Task 6 completes the manifest.
- C-013 (base row 13): not a defect; S:252 asks for the throwaway file under `src/` and P:198 removes it afterwards.
- X-002 (G2), X-003 (G3), S-001 and S-002: not defects or form-only points; not carried.


## Confirmed T1 findings

Final results after the debate [replaces the base list]:

- G1: confirmed, Medium (C-001, row 6).
- G2: not a defect (P:6 holds the slug and the check runs before the archive move).
- G3: not a defect (Task 11 is one connected classifier-and-rebuild deliverable; no task-size limit exists).
- G4: confirmed, Medium (C-010, row 9).
- G5: not a defect (S:281).


## Coverage verdict

- INF-065: unmapped by word overlap (best Task 5, 0.5714); delivered in Task 11, but its rebuild has no stated input (C-003). It is delivered, but its negative check cannot fail as written, see X-001 (row 5). [base V2; one line added]
- INF-006, 030, 039, 042, 043, 044, 045, 048, 050: P1 to P3 matches by word overlap only, not delivered; deferred correctly at P:19.
- INF-009, 035, 053, 054, 055, 066, 070: delivered (P:21; P:71-120; P:192; P:192; P:60, 114; P:37, 192; P:84).


## Grounding Gaps

The evidence validator re-read all 60 distinct citations and dropped 3 (`artifacts/evidence-validation.md`). Each is restated below within what the evidence supports, and the restated text is what the sections above now say. This section is the record of the drops; there is no `grounding-gaps.yaml` (these are dropped citations, not unclassifiable findings), so `needs_human_decision` stays false.

### Gap G-01

- **Hunk ref:** Recommendation R-01, the File bullet "Task 4 acceptance at lines 75 and 52".
- **Evidence missing:** P:52 is the acceptance of Task 2 (the visibility gate), not of Task 4.
- **Why not classifiable:** a wrong task label on a true line number.
- **Next evidence needed:** none; restated as "Task 2 acceptance at line 52; Task 4 acceptance at line 75".

### Gap G-02

- **Hunk ref:** Finding C-010, the evidence cell "P:131 names the earlier snapshot and P:192 names the later one".
- **Evidence missing:** P:192 says only that the proposal names "the snapshot identifier it was built from"; it does not say "later".
- **Why not classifiable:** the claim was stronger than its quote.
- **Next evidence needed:** none; restated as "P:131 names the snapshot finalized in Task 8 and P:192 names the snapshot the proposal was built from".

### Gap G-03

- **Hunk ref:** INV-007, the citation retry.md:211 for "never deletes ignored `local/`".
- **Evidence missing:** retry.md:211 is exclusion rule 6 (`.dev/` paths not named in `files=`) and says nothing about ignored files.
- **Why not classifiable:** the claim rests on retry.md:214 alone.
- **Next evidence needed:** none; restated as "never deletes a path that is ignored and absent from both snapshots (retry.md:214)".

Other statements the validator corrected without dropping a citation (INF-065 coverage wording, "silently rejected", "ambiguous", the label "acceptance" on two body lines, the list of n for INV-005) are restated in the sections above and listed in `artifacts/evidence-validation.md`.

## Inferred requirements (Pass 2)

81 rows (56 of the first review, whose spec lines are unchanged, plus 25 for section 12 of the revised spec), each quote re-checked against its cited spec line by `artifacts/tools/coverage_match.py` (none dropped at emission). Match rule: case-folded content-word containment of at least 0.6 against one plan item.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Nothing under `src/` is built before Clay approves the evidence and this design (FR-66) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:14 | matched Constraints (0.7778), scope P0 |
| INF-002 | The dataset snapshot, per-class distributions with n, the thin-class list, the coverage report, a back-test design and a proposal for Clay | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:22 | matched Task 14 (0.7692), scope P0 |
| INF-003 | Clay's written approval of the snapshot and the proposal (FR-66) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:22 | matched Constraints (1.0), scope P0 |
| INF-004 | New lines in the summary that no rule reads: breakdown, class line, basis; the estimate agent, filter, lookup script, registry, definitions file, table; the CLI that rebuilds data | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:23 | unmapped (best Task 14 0.5238), scope P1 |
| INF-005 | One commit after #772 merges: new definitions become launch inputs, the guess leaves the accuracy worker, the cutoff decision, every restated copy, tests | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:24 | unmapped (best Task 14 0.3529), scope P2 |
| INF-006 | A class-based arm replaces the breakdown Total as headline only if the pre-registered acceptance rule passes | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:25 | matched Task 14 (0.6667), scope P3 |
| INF-007 | executing P1 starts only after the P0 approval is on record | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:27 | matched Constraints (0.6667), scope P0 |
| INF-008 | so everything a claim runs is a stdlib-only script in the skill folder | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:55 | unmapped (best Task 11 0.5714), scope P1 |
| INF-009 | the installed scripts are stdlib-only and the package supports Python 3.10 (`pyproject.toml:16`) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:59 | unmapped (best Constraints 0.4545), scope P0 |
| INF-010 | One line of `dataset.jsonl` per issue, keys in a fixed order, no key omitted, null for unknown (FR-1, FR-7) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:63 | matched Task 5 (0.6429), scope P0 |
| INF-011 | keys sorted by a fixed list, numbers printed with `repr` of a `Decimal`, no timestamps of the run in any file | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:67 | matched Task 6 (0.6364), scope P0 |
| INF-012 | Raw `gh` JSON is stored under `raw/` with a `.sha256` beside each file, and the query text under `manifest.json` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:67 | matched Task 4 (1.0), scope P0 |
| INF-013 | No issue number appears (FR-14). There is no stored `thin` field: thin is computed from the floor at lookup (FR-23). | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:87 | matched Constraints (0.6667), scope P0 |
| INF-014 | a restating path counts 0 only when the change also touches a listed source, else 1 (FR-28) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:98 | matched Task 11 (0.75), scope P0 |
| INF-015 | a repository without the file gets today's behaviour (FR-30) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:98 | unmapped (best Constraints 0.4286), scope P1 |
| INF-016 | A test reads this block and the table header and fails when `definitions_sha256` or `registry_sha256` differ (FR-67). | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:109 | unmapped (best Task 11 0.4167), scope P1 |
| INF-017 | The headline line is always `- Effort estimate: <number> hours` (FR-15) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:122 | unmapped (best Task 5 0.5556), scope P1 |
| INF-018 | `<id>` is the registry entry name assigned by the script, never by the worker (FR-29). | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:124 | unmapped (best Constraints 0.4), scope P1 |
| INF-019 | non-zero exit only for a bad invocation (every data problem is a result, not a crash, FR-25) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:128 | unmapped (best Task 3 0.3636), scope P1 |
| INF-020 | `apply` is the only writer of the new lines, so the line-ownership table of section 3.5 is enforced in one place and tested in one place (FR-26). | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:138 | unmapped (best Task 12 0.4), scope P1 |
| INF-021 | tools `Read, Grep, Glob, Write`, no `Bash` (FR-42) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:144 | unmapped (best Constraints 0.5), scope P1 |
| INF-022 | drop whole every comment that carries `<!-- sc:issue:claim -->` or `<!-- sc:issue:accuracy-check -->` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:152 | unmapped (best Task 3 0.5556), scope P1 |
| INF-023 | A `PreToolUse` command hook declared in the agent's own frontmatter | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:161 | unmapped (best Constraints 0.2857), scope P1 |
| INF-024 | The allowlist is built from the run identifier and the repository root: the run's own `input.md`, the definitions file, and the code roots outside `.dev/` and `.claude/`. No wildcard (FR-43). | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:163 | unmapped (best Task 14 0.4211), scope P1 |
| INF-025 | Nothing deletes another run's files (FR-43); the orchestrator publishes an output only when its run id matches the one it spawned. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:171 | unmapped (best Constraints 0.3077), scope P1 |
| INF-026 | After the accuracy job: step 4b, run filter, spawn the estimate agent (failure never stops the claim) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:177 | unmapped (best Constraints 0.4615), scope P1 |
| INF-027 | keep it between step 2 and the plan-boundary step; keep every pinned sentence | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:178 | unmapped (best Task 11 0.375), scope P1 |
| INF-028 | pins the Wave 5 step 3 sentences and their order; P1 must leave it unedited (FR-46) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:189 | unmapped (best Constraints 0.5833), scope P1 |
| INF-029 | every restated copy of the 16-hour rule, in the one switch commit | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:186 | unmapped (best Task 14 0.4286), scope P2 |
| INF-030 | `superclaude estimate collect` copies these into `.dev/estimation/shadow/<owner>-<repo>-<n>-<run-id>.json` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:193 | matched Constraints (0.75), scope P1 |
| INF-031 | The pre-registration file (`preregistration.json`) names: the sample rule, exclusions, thresholds, arms, measures, margin M, confusion cap, minimum evaluable coverage and primary T | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:195 | matched Task 13 (1.0), scope P0 |
| INF-032 | `backtest` refuses to run when it is missing or any acceptance field is empty (FR-54). | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:195 | unmapped (best Task 5 0.5556), scope P3 |
| INF-033 | Replay runs in a `git archive <claim commit>` export under a temporary directory with `--until=<claim time>` on any `git log` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:195 | unmapped (best Task 14 0.4167), scope P3 |
| INF-034 | Replay is the secondary evaluation; prospective records are primary (O-8). | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:195 | matched Task 13 (0.8571), scope P0 |
| INF-035 | dataset builder (adapters for issues, PRs, claim comments, transcripts), clock, active time at the thresholds, rejects ledger; run it on the IronbellyOrg repositories | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:201 | unmapped (best Constraints 0.4706), scope P0 |
| INF-036 | Distribution table with n, thin list, source coverage; the evidence report; the back-test design; the proposal | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:202 | matched Task 14 (0.75), scope P0 |
| INF-037 | Rebuild twice, byte-identical (FR-9); report names every UNVERIFIED source (FR-13) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:202 | matched Task 11 (0.6364), scope P0 |
| INF-038 | Clay's decision on the snapshot, the proposal and O-1..O-21 | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:203 | matched Task 14 (1.0), scope P0 |
| INF-039 | `estimate_lookup.py`, `estimate_filter.py`, `refs/estimate.md`, registry, empty table | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:204 | matched Task 11 (0.6667), scope P1 |
| INF-040 | `issue-estimator.md`, the guard hook, hook install entry | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:205 | unmapped (best Constraints 0.5714), scope P1 |
| INF-041 | Wave 4 step 4b, summary template, shadow records, `estimate collect` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:206 | unmapped (best Constraints 0.5), scope P1 |
| INF-042 | Promote the P0 tools into `src/superclaude/cli/estimate/` and register the group | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:207 | matched Constraints (0.6667), scope P1 |
| INF-043 | FR-47..FR-53; the before-and-after route table | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:208 | matched Task 12 (0.6), scope P2 |
| INF-044 | Back-test, adoption | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:209 | matched Constraints (0.6667), scope P3 |
| INF-045 | Every P1 and P2 step ends with `make sync-dev` and `make verify-sync` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:211 | matched Constraints (0.75), scope P1 |
| INF-046 | P0 tools stay under `.dev/estimation/tools/` and are promoted to `src/superclaude/cli/estimate/` in P1 | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:217 | matched Constraints (0.8182), scope P0 |
| INF-047 | JSON for registry, table and constants | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:218 | matched Task 11 (0.75), scope P0 |
| INF-048 | the claim records `isolation: instruction-only` on the shadow record and the run is excluded from the primary evaluation | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:219 | matched Task 13 (0.6), scope P1 |
| INF-049 | Phase and floor live in the constants block of `refs/estimate.md`, not in the table | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:220 | unmapped (best Constraints 0.5556), scope P1 |
| INF-050 | The Launch level rule stays prose in `refs/claim.md` with a label; #773 cites the label | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:221 | matched Task 11 (0.6364), scope P1 |
| INF-051 | `apply` is the only writer of the new summary lines | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:222 | unmapped (best Task 5 0.4), scope P1 |
| INF-052 | `spec-route:` is derived by the orchestrator after the switch | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:223 | unmapped (best Constraints 0.4), scope P2 |
| INF-053 | DD-3 (what happens without the guard) needs Clay's confirmation with O-11. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:229 | unmapped (best Constraints 0.3333), scope P0 |
| INF-054 | Where shadow records are kept: this design proposes `.dev/estimation/shadow/` in the repository and says whether it is tracked is Clay's call | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:230 | unmapped (best Task 11 0.4615), scope P0 |
| INF-055 | transcript retention and issue-to-session attribution (step 1); the Complexity issue field fill on closed issues (step 1) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:232 | unmapped (best Constraints 0.5833), scope P0 |
| INF-056 | whether a frontmatter hook runs under `bypassPermissions` (step 5) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:232 | unmapped (best Constraints 0.4286), scope P1 |
| INF-057 | Scope check blind to new files (M-01, Blocking Decision). | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:252 | matched Task 14 (0.625), scope P0 |
| INF-058 | Two builds of the table from the same snapshot and registry give byte-identical `table.json` and `table-report.md` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:253 | matched Task 11 (0.9091), scope P0 |
| INF-059 | The proposal carries a version line and ends by asking Clay to reply in the pull request and the story file naming the snapshot identifier and the proposal version | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:254 | matched Task 14 (1.0), scope P0 |
| INF-060 | First-commit times of the linked pull requests are acquired. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:255 | matched Task 4 (0.8571), scope P0 |
| INF-061 | The check that the manifest holds the policy SHA-256 belongs to the task that builds the manifest, not to the task that freezes the policy. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:256 | matched Task 6 (0.7), scope P0 |
| INF-062 | No acceptance line may fix the thin-evidence floor at 10 | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:257 | matched Constraints (0.8571), scope P0 |
| INF-063 | `manifest.json` holds the gap rule and every idle threshold, and each record's thresholds equal that list. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:258 | matched Task 8 (0.8182), scope P0 |
| INF-064 | must allow the two calls the plan needs: `gh repo list IronbellyOrg` and `gh api graphql` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:259 | matched Constraints (0.7), scope P0 |
| INF-065 | the dataset is rebuilt after the registry exists so that records carry `subsystems` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:260 | unmapped (best Task 5 0.5714), scope P0 |
| INF-066 | a remote ref moves after a fetch (the scope check must use the saved commit) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:264 | unmapped (best Task 14 0.5556), scope P0 |
| INF-067 | store the transcript interval file once, and hash it into the snapshot sources | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:265 | matched Task 7 (0.875), scope P0 |
| INF-068 | the identifier inputs include the policy, the raw sources, the transcript interval file and the registry hash | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:266 | matched Task 6 (0.8182), scope P0 |
| INF-069 | resolve the start after the intervals exist | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:267 | matched Task 5 (0.75), scope P0 |
| INF-070 | An empty or unexpectedly small population must fail the run, not pass vacuously (INV-011). | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:269 | unmapped (best Task 5 0.3), scope P0 |
| INF-071 | Subagent transcripts sit one level deeper | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:270 | matched Task 7 (0.8), scope P0 |
| INF-072 | compare the number of paths with the changed-file count of the pull request and flag a mismatch (INV-013) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:271 | matched Task 5 (0.75), scope P0 |
| INF-073 | Owner values written as nulls must keep their illustration value next to the marker | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:272 | matched Constraints (0.6667), scope P0 |
| INF-074 | Session attribution must derive the repository | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:273 | matched Task 7 (0.75), scope P0 |
| INF-075 | issue 721's own claim comment must be found and the result recorded (M-11) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:274 | matched Task 3 (0.7778), scope P0 |
| INF-076 | Task 9 depends on the task that builds the dataset (M-12). | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:275 | matched Task 6 (0.8333), scope P0 |
| INF-077 | write to a provisional folder under the routed root; the build task renames it to the identifier (M-13) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:276 | matched Task 2 (0.6), scope P0 |
| INF-078 | the table reports elapsed hours at both ends (M-15) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:277 | matched Task 10 (1.0), scope P0 |
| INF-079 | Every `gh api repos/...` call carries `--method GET`, and no GraphQL text contains `mutation`, checked by test (M-16). | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:278 | matched Constraints (0.8571), scope P0 |
| INF-080 | Stored raw files end with exactly one newline and have no trailing spaces | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:279 | matched Constraints (0.875), scope P0 |
| INF-081 | The departure from the `tests/estimate/` location is listed as a decision for Clay (M-18). | .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:280 | matched Task 14 (0.75), scope P0 |

## Review mechanics

- Tier decision (`artifacts/tier_decision.yaml`): Tier 2, first escalating rule 4 (the plan touches four domains: code, tests, docs, config); the parse-density guard (`coverage_degraded: parsed-sparse`) also forbade any Tier 1 stop; C 0.72 is below 0.85 (rule 6) and `S_dev_density` 0.4198 is above 0.20 (rule 5).
- Reviewers: reviewer 1 analyzer on haiku (3 findings), reviewer 2 qa on opus (14 findings). The session's own class (sonnet, the class that wrote the plan) was excluded from the reviewer pool.
- Calibration: Tier 1 card 0.72 (opus calibrator); reviewer cards 0.86 and 0.88 (sonnet calibrators; the calibrator class is disjoint from the reviewers but equals the executor class, so `calibrator_diversity: degraded`).
- Debate: standard depth, Mode A of the adversarial skill, two advocates (haiku, opus), two judges for the scoring passes (sonnet; 9 of 60 verdicts disagreed and were resolved in `base-selection.md`), one fault-finder (opus), one merge executor (sonnet). Round 3 did not run (depth standard).
- Input drift guard: `snapshot.py check` before synthesis printed `NO_DRIFT files=7`.
- Degraded components: `graph:unlisted` (codegraph not usable; the Glob, Grep and Read floor was used), `t2_model_class_diversity: degraded` (2 reviewers of 3 classes), `t2_vendor_diversity: single` (all aliases are one gateway), `calibrator_diversity: degraded`, `executor_class_source` taken from the session identity, not from a flag.

## Recommendations

Priority P0 = repair before `/sc:implement` runs the plan; P1 = repair in the same pass if cheap. Every P0 item is a small text edit to the plan or its source; none needs a new task.

### Recommendation R-01: Check every module that calls `gh`, at run time
- **File:** `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md` (Task 3 acceptance near line 65; Task 2 acceptance at line 52; Task 4 acceptance at line 75)
- **Change:** one test that covers every `tools/*.py` by glob and checks the argument lists of each `gh` call at run time through the recorded-response harness: the repository is named, `--method GET` is present, no GraphQL `mutation`; allow the two exceptions of line 22.
- **Verifier:** a planted `gh api -X POST` call in a throwaway tool module makes the test fail; remove the module afterwards.
- **Linked deviation(s):** C-002, INV-009
- **Priority:** P0

### Recommendation R-02: Save the policy hash and add a re-freeze rule
- **File:** same plan, Task 1 body (line 37) and the builder check at line 99
- **Change:** Task 1 saves the SHA-256 of `policy.json` into the package `artifacts/`; the builders of Tasks 6, 8 and 11 refuse on a mismatch; a deliberate policy change gets a new hash, a new snapshot and a recorded reason.
- **Verifier:** a test edits `policy.json` after Task 1 and the build refuses; a second test applies the re-freeze rule and the build runs.
- **Linked deviation(s):** C-004, INV-010
- **Priority:** P0

### Recommendation R-03: Stop forcing an illustration value for the Task 13 acceptance fields
- **File:** same plan, Constraints (line 26) and Task 1 acceptance (line 40)
- **Change:** exempt the acceptance margin, confusion cap and minimum evaluable coverage (owner decision O-9): store them as `illustration: null` with a reason, in both lines.
- **Verifier:** the Constraint and the Task 1 check no longer demand a value for O-9; Task 13 (line 181) and R:625 agree.
- **Linked deviation(s):** C-005, INV-011
- **Priority:** P0

### Recommendation R-04: Derive the repository from worded worktree folders too
- **File:** same plan, Task 7 body and tests (lines 109 and 112)
- **Change:** accept a path component `issue-<N>` or `issue-<N>-<words>` with the number boundary kept (`issue-72` must not match `issue-721`); add a worded folder and a prefix-collision test.
- **Verifier:** the two new tests pass; a fixture with `issue-834-clean` gives repository `IronbellyOrg/IronClaude`, not `ambiguous`.
- **Linked deviation(s):** C-006, INV-012
- **Priority:** P0

### Recommendation R-05: Make the planted-path test of Task 11 able to fail
- **File:** same plan, Task 11 body and acceptance (lines 155, 158, 159)
- **Change:** plant a path that is missing from all three accounting outputs (mapped, ignored, unmapped); add a per-pull-request check that mapped plus ignored plus unmapped equals the acquired paths; handle `files_truncated`.
- **Verifier:** the planted-path test fails on the corrupted output and passes on the real one.
- **Linked deviation(s):** X-001, INV-013
- **Priority:** P0

### Recommendation R-06: Apply the Medium fixes
- **File:** same plan, as listed in the Fix column of C-001, C-003, C-007, C-010, C-011 and C-012
- **Change:** a tracked-file baseline in Task 1 (C-001); the rebuild input after `finalize` (C-003); the source and read time of "claimed issue" (C-007, INV-003); the snapshot identifier beside every reused figure (C-010); a board section in Task 9 (C-011); the registry hash in the manifest and the proposal's list (C-012).
- **Verifier:** each Fix cell names its own check; re-run `/sc:reflect --mode pre` and expect no Medium finding left from this list.
- **Linked deviation(s):** C-001, C-003, C-007, C-010, C-011, C-012
- **Priority:** P1

### Recommendation R-07: Settle the open invariant questions
- **File:** same plan, Tasks 5, 6, 8, 10, 11 and 13
- **Change:** say which `pending` folders `finalize` moves and how Task 13 picks its snapshot (INV-001, INV-002); name the quantile rule correctly (INV-005); state the effect of owner decision O-15 on pooled figures (INV-004); say what a re-run of Task 8 does (INV-007); say what a record of another repository gets for `subsystems` (INV-006).
- **Verifier:** each question has one sentence in the plan and, where it changes a figure, one test.
- **Linked deviation(s):** INV-001, INV-002, INV-004, INV-005, INV-006, INV-007
- **Priority:** P1

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 60` = 0.00

## Notes

- 12.1: M-01 to M-09 each appear in the plan text; M-03 is partial (C-012) and M-09 has gaps (X-001, C-008). [base V2; row numbers replaced by finding ids]
- UNVERIFIED: whether `gh search issues` matches the HTML marker (C-007), and whether the worded-folder sessions fall inside the 30-day retention (C-006). codegraph was not used. [base V2]
- Open question (INV-001): which pending folders `finalize` moves (`dataset/pending/` and `local/pending/`), and whether the interval file moves with the snapshot. It is not graded as a finding; it bears on C-003. [added from the probe]


## Calibration (blind, confidence-calibrator, sonnet class) of the base card

Taken unchanged from the base card [base V2]. It scores the base card, not the merged card. In its notes "row 3" and "row 5" mean the base card rows that are C-005 (row 3 here) and C-006 (row 4 here).

calibrated_confidence: 0.88
dimensions: citation grounding 0.93, coverage completeness 0.88, deviation-classification clarity 0.88, risk surface coverage 0.85, recommendation actionability 0.88
citations_not_verified: none (two small drifts: row 3 said P:26 reports it to Clay, but P:26 says values are reported at the illustration value or at several values (corrected in this report); row 5 omits that P:109 also attributes by branch)
calibrator_model_class: sonnet (reviewer classes: haiku, opus)


## Overall verdict

Blocking 5 (C-002, C-004, C-005, C-006, X-001), Medium 6 (C-001, C-003, C-007, C-010, C-011, C-012), Note 2 (C-008, C-014). Invariant probe: 3 HIGH and 9 MEDIUM unaddressed. [V1 closing line merged]

FAIL, 5 Blocking (C-002, C-004, C-005, C-006, X-001).
