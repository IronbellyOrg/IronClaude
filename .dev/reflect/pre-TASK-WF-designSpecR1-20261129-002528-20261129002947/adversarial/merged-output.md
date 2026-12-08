# Merged review card (second review)

Base: reviewer 2 card (opus class, qa persona) `variant-2-original.md` [base V2]. Merged with reviewer 1 card (haiku class, analyzer persona) `variant-1-original.md`, the debate consensus `consensus-after-round2.md` and the invariant probe `invariant-probe.md`, following `refactor-plan.md`.

Citation keys (repository-relative paths): P = `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md`; S = `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md`; R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`.

Provenance tags in the last column: `[base V2]` means the row comes from the base card; `[V1 row N merged]` means wording from reviewer 1's row N was folded in; `[INV-nnn added]` means an invariant-probe item was added to the fix; `[grade changed]` means the consensus grade differs from the base card. The id in the first column (C-nnn, X-nnn) is the debate point id.

## Findings

Rows are ordered Blocking, Medium, Note. Counts: 5 Blocking (C-002, C-004, C-005, C-006, X-001), 6 Medium (C-001, C-003, C-007, C-010, C-011, C-012), 2 Note (C-008, C-014).

| # | Grade | Location (path:line) | What is wrong and the affected action | Evidence (path:line, quoted) | Fix |
|---|---|---|---|---|---|
| 1 (C-002) | Blocking (Missing) | P:65, P:52, P:75 | survey.py calls `gh api repos/...`, but no test checks `--method GET`, the repo name or `mutation` (repeats INV-008 and M-16 of the earlier report at S:268). The check must also cover repository naming for the acquisition module: P:75 checks write forms and GET only. Affects Task 3 acceptance | S:268 "must cover every module that calls `gh`"; P:52,75 test only visibility.py and acquire.py; P:52 "every `gh api repos/...` call in the module"; P:75 "a test greps `acquire.py`" | Add the grep test to Task 3. Extend it to visibility, survey and acquisition (repository naming, GET, no GraphQL `mutation`), allowing the two documented exceptions of P:22. The test must cover every `tools/*.py` by glob and check the argument lists at run time through the recorded-response harness: `gh search issues` and `gh repo list` are not `gh api repos/...` calls, and a split argument list or a shared helper passes a text search. [base V2 row 2; V1 row 2 merged; INV-009 added] |
| 2 (C-004) | Blocking (Missing) | P:37 | Task 1 saves no policy hash, so a policy edit before the builds of Tasks 6, 8 and 11 passes (repeats INV-005 of the earlier report at S:268, not the quantile item INV-005 of the probe below). Affects every build | S:268 "A manifest hash is no proof of order"; P:99; P:99 "refuses to run when `.dev/estimation/policy.json` is missing" | Save the policy SHA-256 in ./artifacts; the builder refuses on a mismatch. Add a re-freeze rule: a deliberate policy change gets a new hash, a new snapshot and a recorded reason. Without it the fix blocks any correction (one is already forced, see C-005) or invites a quiet re-save of the hash, which removes the proof. [base V2 row 4; INV-010 added] |
| 3 (C-005) | Blocking (Decision) | P:40, P:26 | The acceptance forces an illustration value for O-9 (margin M, confusion cap, minimum coverage), which no source gives. Task 13 says there is none, and P:26 reports it to Clay. An owner value is fixed by an acceptance line. The same requirement is in Constraint P:26, which binds every task, so P:26 and P:40 must both be corrected. Affects the Task 1 check | P:26 "holds its illustration value"; P:40 "no owner value is null"; P:181 "no illustration chosen"; R:625 "No value is proposed where the sources proposed none" | Exempt O-9: `illustration: null` with a reason. Correct both P:26 and P:40; correcting P:40 alone leaves P:26 forcing an invented value that contradicts P:181 and R:625. [base V2 row 3; INV-011 added] |
| 4 (C-006) | Blocking (Decision) | P:109 | Deriving the repo needs a cwd component equal to `issue-<N>`. Of 53 issue transcript folders under `~/.claude/projects` on this host, 35 are plain `issue-<N>` and 18 are worded `issue-<N>-<words>` (11 of the 18 are issue 655; `worktrees/IronClaude/issue-834-clean` exists), so those sessions become `ambiguous` and active hours drop while the P:112 tests pass. Affects the figures of Tasks 8, 10, 12 and 14 | P:109 "a path component of `cwd` is `issue-<N>`"; CLAUDE.md "--name issue-<N>-<words>"; P:112 test list has no worded folder and no prefix collision | Accept `issue-<N>-*`; add a test. Keep the number boundary (`issue-72` must not match `issue-721`, as the branch rule `issue-<N>-` already does); the tests need a worded folder and a prefix collision. [base V2 row 5; INV-012 added] |
| 5 (X-001) | Blocking (Decision) | P:159, P:155, P:158 | Task 11's negative test contradicts its classifier. Adding an unmatched input path makes the classifier list it as `unmapped:`, which satisfies the coverage rule rather than failing it, so the planted-path test cannot fail (S:260 permits unmapped listings). The required acceptance check cannot fail as described without rejecting permitted output. Affects the Task 11 acceptance check and the dataset-wide path test | P:155 "lists unmatched paths as `unmapped:<top folder>`"; P:158 tests that listing; P:159 "a planted unmapped path makes it fail"; S:260 permits paths listed as unmapped | Plant a path that is dropped: missing from all three accounting outputs, or remove its unmapped accounting entry after classification. Require that corrupted result to fail. Also check that, per pull request, mapped plus ignored plus unmapped paths equal the acquired paths, and handle `files_truncated` (P:71 "gets the quality flag `files_truncated`"; P:161 "the share of paths that were mapped, ignored or unmapped"), so truncated pull requests do not pass with paths never acquired. [base V2 row 7 grade raised to Blocking; V1 row 1 merged; INV-013 added] |
| 6 (C-001) | Medium | P:37, P:192 | The baseline records no initial tracked-file contents. A pre-existing tracked edit outside allowed prefixes is attributed to this work by the final scope check. This is a false-failure risk, not an observed blocker in the supplied starting state | P:37 saves HEAD plus untracked and ignored lists; P:192 compares tracked changes against that HEAD | Record initial tracked differences and content hashes; distinguish unchanged pre-existing differences from subsequent edits. [V1 row 3 and G1 added] |
| 7 (C-003) | Medium | P:155 | Task 11 rebuild has no stated input. Task 8 `finalize` renamed `pending/` (raw, survey.json) to the first id. No task says where the rebuild reads raw, the survey count and the intervals, or forbids re-acquiring, which would change the population. This is an interface gap, not a blocker: the first snapshot survives and the scan runs once (P:109, P:155). Affects the Task 11 rebuild (P:160) and the Task 5 guard | P:48 "renames the `pending` folder"; P:95 "writes ... into the pending folder" | Rebuild from the first snapshot's raw, survey and interval file into a new pending folder, with no re-acquisition. [base V2 row 1; grade changed from Blocking (Decision)] |
| 8 (C-007) | Medium | P:71, P:84 | The source of "claimed issue" is unstated: the guard either compares the search with itself or fails on search lag. The survey and the acquisition read at different times, so an issue claimed and closed between them is silently rejected, or normal activity fails the live build of Task 6 | P:84 "differs from the `claim_issues_closed`" | Scan all comments; fail only when fewer are found. Store the read time of the survey, or re-run the count at acquisition. [base V2 row 6; INV-003 added (HIGH)] |
| 9 (C-010) | Medium | P:196, P:192 | The allowed number sources leave out source-survey.md, but P:192 asks for source coverage; Task 9 counts come from snapshot 1 while the proposal uses the later snapshot | P:131; P:131 names the earlier snapshot and P:192 names the later one | Add the file; name the snapshot identifier beside every reused figure. [base V2 row 10; V1 G4 wording merged] |
| 10 (C-011) | Medium | P:131 | The board, a source the owner named, is not surveyed | `.dev/iterations/iteration-3/stories/721.md:22` "and the board"; R:107 | Add a section. [base V2 row 11] |
| 11 (C-012) | Medium | P:95, P:192 | The registry hash is in no manifest field and not in the proposal's list | S:254 "content hashes" | List it. [base V2 row 12] |
| 12 (C-008) | Note | P:158 | Labels never reach the records (S:65), but the classifier needs the flag. Not blocking: S:260 says to read the flag from the raw labels and the plan follows it | P:84; S:260 "the security or data-migration flag is read from the issue labels acquired earlier"; P:155 "the flag is read from the issue labels `security` and `data-migration` acquired in Task 4" | Carry the flag in `quality_flags`. [base V2 row 8; grade changed from Medium] |
| 13 (C-014) | Note | `.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/coverage-matrix.json` | There is no row for S:268 (INV-005 to 009); the findings on `survey.py` repository checks (C-002) and the policy hash (C-004) repeat two of its items. This is a review artifact, not the plan | S:268 | Add the row. [base V2 row 14] |

## Coverage verdict

- INF-065: matched, but cannot run as written (C-003). It is delivered, but its negative check cannot fail as written, see X-001 (row 5). [base V2; one line added]
- INF-006, 030, 039, 042, 043, 044, 045, 048, 050: P1 to P3 matches by word overlap only, not delivered; deferred correctly at P:19.
- INF-009, 035, 053, 054, 055, 066, 070: delivered (P:21; P:71-120; P:192; P:192; P:60, 114; P:37, 192; P:84).

## Confirmed T1 findings

Final results after the debate [replaces the base list]:

- G1: confirmed, Medium (C-001, row 6).
- G2: not a defect (P:6 holds the slug and the check runs before the archive move).
- G3: not a defect (Task 11 is one connected classifier-and-rebuild deliverable; no task-size limit exists).
- G4: confirmed, Medium (C-010, row 9).
- G5: not a defect (S:281).

## Invariant probe (Round 2.5)

Source: `invariant-probe.md` (fault-finder, independent of both advocates) [section added from the probe]. All 13 rows follow.

| ID | Category | Assumption (one sentence) | Status | Severity |
|---|---|---|---|---|
| INV-001 | state_variables | `finalize` renames "the `pending` folder", but the router has two pending roots and the interval file always sits in `local/pending/`, so which roots move, and where Tasks 8, 9 and 11 find their inputs, is undefined (P:48, P:95, P:109, P:23). | UNADDRESSED | MEDIUM |
| INV-002 | state_variables | Task 13 uses "the latest snapshot", but two hash-named snapshot folders exist and no stored field orders them (P:181, P:155, P:95, P:196). | UNADDRESSED | MEDIUM |
| INV-003 | guard_conditions | The population guard treats the Task 3 survey count and the Task 4 acquisition, taken hours later, as one moment, with no stored read time and no re-run (P:60, P:71, P:84, P:101). | UNADDRESSED | HIGH |
| INV-004 | guard_conditions | The scope rule says O-15 stays open yet fixes the population as every repository with a claim comment, and the class key has no repository part, so an "IronClaude only" decision would change every pooled figure (P:64, R:643, P:143). | UNADDRESSED | MEDIUM |
| INV-005 | count_divergence | The quantile rule is called "nearest-rank" but `floor((n-1)p)` is the "lower" rule, which differs at n of 2, 3, 6, 7 and 10 (the thin classes), and P:35 fixes p25/p50/p75 while P:26 lists the range quantile as Clay's (O-6) (P:35, P:143, R:76, R:634). | UNADDRESSED | MEDIUM |
| INV-006 | collection_boundaries | The registry covers one repository but the population can span several, so records of another repository have no registry and P:159 and P:160 either fail on its paths or need an exemption the plan never gives (P:155, P:160, S:65, P:112). | UNADDRESSED | MEDIUM |
| INV-007 | interaction_effects | The plan assumes Task 8 can be re-run, but the identifier has no code-version input, `finalize` refuses an existing folder, and the executor's revert never deletes ignored `local/`, so P:125 cannot be met on a retry (P:51, P:95, P:23, retry.md:211, retry.md:214). | UNADDRESSED | MEDIUM |
| INV-008 | interaction_effects | The files the tools create on the side, and this review's own writes under `.dev/reflect/`, do not make the scope check fail (.gitignore:48, .gitignore:56, .gitignore:169, P:192). | ADDRESSED | LOW |
| INV-009 | sufficiency_challenge | The fix for C-002 works only if the test covers every `tools/*.py` by glob and checks the argument lists at run time, because text searches pass through a shared helper or a split argument list and `gh search issues` and `gh repo list` are not `gh api repos/...` calls (P:52, P:75, P:22). | UNADDRESSED | MEDIUM |
| INV-010 | sufficiency_challenge | The fix for C-004 stops every build after any later correction to `policy.json` unless a re-freeze rule (new hash, new snapshot, reason recorded) exists, and one correction is already forced by P:26 and P:40 against P:181 (P:37, P:99, P:181, R:637). | UNADDRESSED | HIGH |
| INV-011 | sufficiency_challenge | The fix for C-005 must also change Constraint P:26, which binds every task and forces an illustration value, or P:26 still contradicts P:181 and R:625 (P:26, P:40, R:625). | UNADDRESSED | HIGH |
| INV-012 | sufficiency_challenge | The fix for C-006 must keep the number boundary (`issue-72` must not match `issue-721`) and the P:112 tests have no worded folder and no prefix collision; on this host 18 of 53 issue transcript folders have extra words, 11 of them for issue 655 (P:109, P:112). | UNADDRESSED | MEDIUM |
| INV-013 | sufficiency_challenge | The fix for X-001 can fail only if the test checks that mapped plus ignored plus unmapped paths equal the acquired paths per pull request, and a pull request flagged `files_truncated` still passes FR-11 with paths never acquired (P:155, P:159, P:71, P:161). | UNADDRESSED | MEDIUM |

Counts: 13 rows; 12 unaddressed (3 HIGH: INV-003, INV-010, INV-011; 9 MEDIUM: INV-001, INV-002, INV-004, INV-005, INV-006, INV-007, INV-009, INV-012, INV-013), 1 addressed (INV-008, LOW). The three HIGH items refine the fixes of C-007 (INV-003), C-004 (INV-010) and C-005 (INV-011) and do not change the five Blocking grades.

## Notes

- 12.1: M-01 to M-09 each appear in the plan text; M-03 is partial (C-012) and M-09 has gaps (X-001, C-008). [base V2; row numbers replaced by finding ids]
- UNVERIFIED: whether `gh search issues` matches the HTML marker (C-007), and whether the worded-folder sessions fall inside the 30-day retention (C-006). codegraph was not used. [base V2]
- Open question (INV-001): which pending folders `finalize` moves (`dataset/pending/` and `local/pending/`), and whether the interval file moves with the snapshot. It is not graded as a finding; it bears on C-003. [added from the probe]

## Dropped (not carried as findings)

- C-009 (base row 9): not a defect; Task 4 writes the query text and Task 6 completes the manifest.
- C-013 (base row 13): not a defect; S:252 asks for the throwaway file under `src/` and P:198 removes it afterwards.
- X-002 (G2), X-003 (G3), S-001 and S-002: not defects or form-only points; not carried.

## Calibration (blind, confidence-calibrator, sonnet class) of the base card

Taken unchanged from the base card [base V2]. It scores the base card, not the merged card. In its notes "row 3" and "row 5" mean the base card rows that are C-005 (row 3 here) and C-006 (row 4 here).

calibrated_confidence: 0.88
dimensions: citation grounding 0.93, coverage completeness 0.88, deviation-classification clarity 0.88, risk surface coverage 0.85, recommendation actionability 0.88
citations_not_verified: none (two small drifts: row 3 says P:26 "reports it to Clay" but P:26 says values are reported at the illustration value or several values; row 5 omits that P:109 also attributes by branch)
calibrator_model_class: sonnet (reviewer classes: haiku, opus)

## Overall verdict

Blocking 5 (C-002, C-004, C-005, C-006, X-001), Medium 6 (C-001, C-003, C-007, C-010, C-011, C-012), Note 2 (C-008, C-014). Invariant probe: 3 HIGH and 9 MEDIUM unaddressed. [V1 closing line merged]

FAIL, 5 Blocking (C-002, C-004, C-005, C-006, X-001).
