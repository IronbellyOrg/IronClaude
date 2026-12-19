# Diff Analysis: Review Card Comparison (reflect pre-design, issue 790 plan)

## Metadata
- Generated: 2026-12-01
- Variants compared: 2 (V1 = reviewer 1, analyzer lens, haiku; V2 = reviewer 2, qa lens, opus)
- Total differences found: 58
- Categories: structural (11), content (28), contradictions (4), unique (15); plus 11 shared assumptions (A-001 to A-011)
- Paths: D = `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201064502/adversarial`; `TASK.md` = `.dev/tasks/to-do/TASK-WF-design-20261201-063935/TASK-WF-design-20261201-063935.md`; `source.md` = same folder; `LP` = `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`; `ORCA` = `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`.
- Levels: L1 surface, L2 structural, L3 state mechanics (priority L3 > L2 > L1). Counts: L1 = 8, L2 = 21, L3 = 25 (over S, C, X, A = 54 points). Honest L1 points exist.
- `verified` column: TRUE / FALSE / UNVERIFIED, with file:line read in this run. No claim was found FALSE.

## Structural Differences

| # | Area | V1 (reviewer 1) | V2 (reviewer 2) | level | Severity |
|---|------|-----------------|-----------------|-------|----------|
| S-001 | Verdict header and metadata | Bold FAIL line, then a metadata block (persona, grounding root, diff scope, "Total deviations: 4") | Bold FAIL line, a sentence naming the four failing checks, then a "Card checks" line (F1 CONFIRMED, F2 CONFIRMED, F3 REFUTED) | L1 | Low |
| S-002 | Findings table shape | 8 columns: id, Category (Drift), grade, claim, evidence, consequence, Severity (MEDIUM) | 5 columns: id, grade, claim, evidence, consequence; no Category, no Severity | L2 | Medium |
| S-003 | Where F3 sits | Own section "T1 finding F3: REFUTED", outside the table | Row in the main table, marked "not a defect" | L2 | Low |
| S-004 | Grade vocabulary | "Blocking (decision)" plus a separate MEDIUM severity on all four rows (calibrator flagged the mix) | Blocking (decision) / Medium / Note, one scale; N3 to N5 Medium, N6 and N7 Note | L2 | Medium |
| S-005 | "Checked, no defect" section | 6 bullets by area (coverage, edit locations, pinned tests, block count, round-file preservation, deferred work) | 3 prose paragraphs: coverage by label, a task-by-task order walk, pinned tests (part c) | L2 | Medium |
| S-006 | Remediation section | None; fixes are inside the consequence cells | "What would make it PASS": four wording fixes, plus what not to apply | L2 | Medium |
| S-007 | Adherence summary | Present: 11 units, 8 adherent, 3 Drift, 0 others | Absent | L2 | Low |
| S-008 | Path notation | Full repo-relative paths in every cell | Legend for `TASK.md`, `source.md`, `spec`, then short names | L1 | Low |
| S-009 | Confidence and calibration | self 0.97, calibrated 0.76 (grade labels mixed, fixes vague for F1, F2, F5) | self 0.86, calibrated 0.86 (N5 to N7 have no replacement wording) | L2 | Low |
| S-010 | Read-only disclosure | Closing paragraph: no tests, shell or git ran; runtime results and the execution guard unverified | "Not checked, because I run nothing": baseline files and `make lint` green today | L1 | Low |
| S-011 | Finding ids | F1, F2 (card), F4, F5 (own), numbering skips F3 inside the table | F1 to F3 tagged "(card)", own findings N1 to N7 | L1 | Low |

## Content Differences

| # | Topic | V1 approach | V2 approach | verified | level | Severity |
|---|-------|-------------|-------------|----------|-------|----------|
| C-001 | F1: Task 1 says T3 and T7 fail | CONFIRMED; cites TASK.md:39, source.md:178/182, LP:69-74, ORCA:883 | CONFIRMED; same, plus LP:13-77 has no "Name issue"; traces the flaw to spec step B2 (source.md:208) | TRUE: TASK.md:39 demands T3, T7 fail; LP has no "Name issue" (LP:13-77) and the result block is three lines (LP:69-75); source.md:178, 182, 208 | L3 | High |
| C-002 | F1 grade | Blocking (decision) + MEDIUM | Blocking (decision) | n/a | L2 | Low |
| C-003 | F1 fix | "Stop or change the tests" (no wording) | Say T3 and T7 pass at baseline | n/a | L3 | Medium |
| C-004 | F2: T17 still fails at Task 3 | CONFIRMED; Task 5 not required before Task 3 by Depends-on (TASK.md:81-86) | CONFIRMED; cites test_worker_contract.py:3639-3648 as the two tests that should be the only failures | TRUE: TASK.md:67 says only two failures remain; T17 is added in Task 1 (:34) and satisfied in Task 5 (:83); SKILL.md:92 lacks the sentence; test_worker_contract.py:3639-3648 are the two classification tests | L3 | High |
| C-005 | F2 fix | Change order or the expected-failure list | Add T17 to the expected failures | n/a | L3 | Low |
| C-006 | F3 REFUTED | Task 10 needs all six files green; spec baseline all green (TASK.md:40, :145; source.md:207) | Same, plus the spec stop-and-report rule (source.md:216); warns the card's fix would drop check B1 | TRUE: TASK.md:40 and :145, source.md:207 and :216 | L3 | Low |
| C-007 | F4: rendered step 1 versus template line | Task 3 compares rendered step 1 with the committed template line; `<R>` is substituted, so not byte-equal | Not raised; order walk says "step 1 is unchanged" | TRUE (literal reading): TASK.md:65 compares "rendered" step 1 with "the line at launch-prompt.md line 39 as committed"; LP:39 holds `<R>`; ORCA:889 replaces `<R>` | L3 | High |
| C-008 | Anchor "Run `/sc:pr-submit`" (V1 F5, V2 N2) | Closing backtick right after the name; absent from the real sentence; Task 8 cannot pass | Same; backticks were markdown formatting in the spec table; traces to spec:152, :245 | TRUE: TASK.md:95 has the anchor with closing backtick; LP:42 and spec:152 read `/sc:pr-submit --monitor 3 ...` inside one code span; spec:245; Task 8 needs T1 (TASK.md:119) | L1 | High |
| C-009 | N1 mechanism: unknown option exits 2 | Not raised | `--round`, `--prior-pr` unknown before Task 9; argparse exits 2 for any unknown option, so exit-2 CLI cases of T10 pass early | TRUE: ORCA:2007-2016 has no `--round`; plain `argparse.ArgumentParser` (ORCA:1994), `main` calls `parse_args` (:2034-2036); `--round` is no prefix of an existing option | L3 | Medium |
| C-010 | N1 conclusion: "Task 6 cannot pass" | Not raised | Task 6 and Task 9 acceptance checks unsatisfiable | UNVERIFIED (overstated): T10 is one test (TASK.md:95) whose direct calls raise TypeError before Task 8, so the test as a whole still fails at Task 6; only the exit-2 CLI cases pass early, and Task 9's "refusal prints failed" part does need the flags (TASK.md:130) | L3 | Medium |
| C-011 | N3: docstring precondition | Not raised | Task 8 says only "Update the docstring"; spec requires the re-approval sentence; no check tests it | TRUE: TASK.md:116; spec:211, :300; AC at TASK.md:118-121 does not test it | L3 | Medium |
| C-012 | N4: header comment | Not raised | Task 7 header-comment update has no acceptance check | TRUE: TASK.md:105 versus AC :107-110; source.md:105; LP:1-11 lists only old blocks | L1 | Low |
| C-013 | N5: matrix rows wrong | Not raised | Rows D2, D3, E6, T8, T13, T15, B7 point at wrong tasks; 0.75 not reliable | TRUE: `artifacts/coverage-matrix.md` rows 6, 7, 20, 34, 39, 41, 51 map D2 to Task 1 (contract edit is Task 2), D3 to Task 11 (skill sentence is Task 5), E6 to Task 1, T8 to Task 7, T13 to Task 1, T15 to Task 3, B7 to Task 1; coverage-summary 0.75 | L2 | Medium |
| C-014 | N5: no-cap constant untested | Not raised | "No upper bound, no cap constant" stated in Task 8 but nothing tests it | TRUE: TASK.md:116 states it; AC :118-121 has no such check | L3 | Medium |
| C-015 | N6: git status path filter | Not raised | `git status --short -- src tests` cannot show `.claude/` mirrors; low risk | TRUE: TASK.md:144; Makefile:109-157 writes only under `.claude/` and not settings.json | L3 | Low |
| C-016 | N7: constraint wording | Not raised | "Edit only files under src/superclaude/ and tests/" versus writes to `./artifacts/` | TRUE: TASK.md:21 versus :36, :140, :151 | L1 | Low |
| C-017 | Coverage verdict | "No missing design deliverable" | Every labelled item lands in a task, with N5 caveats | TRUE for labelled items (source.md:13-20, :151-164 map to Tasks 2 to 10) | L2 | Low |
| C-018 | Per-task state walk | Not done; edit locations opened | Walks tasks 1 to 9: which tests fail or pass after each task | TRUE for the two claims checked (T6 contract line in an unindented `text` fence, WORKER-CONTRACT.md:341-350; T18 passes) | L3 | High |
| C-019 | Pinned tests | Secrets and round text avoid forbidden tokens; keys updated | Only two pins break, both updated; no plugin mirror of `launch-prompt.md` | TRUE: Glob finds only `src/` and `.venv` site-packages copies of launch-prompt.md | L2 | Medium |
| C-020 | Block list 13 to 14 | 13 to 14, position right; rename conditional | Same, inside order walk | TRUE: test_issue_protocol.py:295-309 has 13 names, :312 old name | L2 | Low |
| C-021 | Round-file keep logic | A distinct `--out` fits the keep check | Not raised | TRUE: ORCA:893-905, `Path(args.out).is_file()` at :903 | L3 | Low |
| C-022 | Deferred work | Plan does not implement loop, cap, gate field | Deferred items named in Task 11 | TRUE: TASK.md:151 | L2 | Low |
| C-023 | Which four checks fail | F1, F2, F4, F5 | F1, F2, N1, N2 | Overlap F1, F2, F5=N2; F4 TRUE, N1 mechanism TRUE | L2 | Medium |
| C-024 | Grading scheme | Deviation taxonomy "Drift" on every row | None; Blocking, Medium, Note | n/a | L2 | Low |
| C-025 | Calibrated confidence | 0.97 self versus 0.76 calibrated | 0.86 versus 0.86 | n/a | L2 | Low |
| C-026 | Stall under stop-and-report | Executor "must either stop or change tests" | Under stop-and-report the run stalls at Task 8 | TRUE: source.md:216 is the stop rule; TASK.md:119 | L3 | Medium |
| C-027 | Fix specificity | Consequence cells only; vague (calibrator) | Concrete one-line wording for F1, F2, N1, N2 | n/a | L1 | Medium |
| C-028 | Stated limits | Runtime results and sync guard unverified | Baseline files and `make lint` unverified | n/a | L2 | Low |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | verified | level | Impact |
|---|-------------------|-------------|-------------|----------|-------|--------|
| X-001 | Is Task 3 sound apart from F2? | F4: "Task 3 fails its byte-equality check despite preserving step 1 correctly" | "After Task 3 ... step 1 is unchanged so `test_pr425` stays green" and lists only F1, F2, N1, N2 as failing checks | V1 TRUE (TASK.md:65, LP:39, ORCA:889). V2's tests-stay-green claim also true; its omission of the AC defect is the miss | L3 | High |
| X-002 | Is the parser side usable as planned? | "I opened the cited ... parser ... Their cited definitions and ranges are usable" | N1: Task 6 and Task 9 checks for T10 pass or fail for the wrong reason | Both partly TRUE: ranges usable (ORCA:2007-2016); N1 mechanism TRUE (C-009); N1 conclusion overstated (C-010) | L3 | Medium |
| X-003 | Is the coverage figure trustworthy? | "No missing design deliverable" | N5: matrix rows wrong, 0.75 "not reliable" | V2 TRUE (C-013); the two differ in scope (V1 deliverables, V2 matrix) | L2 | Low |
| X-004 | Does the plan fix execution order? | F2: "The dependency list does not require Task 5 before Task 3 either" (order is open) | "only added in Task 5, which runs after Task 4" (order is numeric) | TRUE: Task 5 says "Depends on: Task 1" only (TASK.md:81); F2 holds only under numeric order | L3 | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V1 | F4 rendered-versus-template step 1 defect (TRUE) | High |
| U-002 | V1 | Keep-logic check: a distinct round `--out` fits `cmd_prompt` unchanged (ORCA:903) | Low |
| U-003 | V1 | Adherence summary (11 units, 8 adherent, 3 Drift) | Low |
| U-004 | V1 | Explicit check that no deferred work leaks into the plan | Low |
| U-005 | V2 | N1 argparse exit 2 makes CLI cases of T10 pass early (mechanism TRUE, conclusion overstated) | Medium |
| U-006 | V2 | N3 docstring precondition untested | Medium |
| U-007 | V2 | N4 header comment untested | Low |
| U-008 | V2 | N5 matrix rows wrong and untested "no cap" rule | Medium |
| U-009 | V2 | N6 `git status` filter cannot see `.claude/` | Low |
| U-010 | V2 | N7 constraint wording versus artifacts folder | Low |
| U-011 | V2 | Task-by-task state walk after each task | High |
| U-012 | V2 | Pinned-test pass (part c) incl. no plugin mirror (TRUE) | Medium |
| U-013 | V2 | "What would make it PASS": four wording fixes | High |
| U-014 | V2 | Warns that the card's F3 fix would weaken spec check B1 | Medium |
| U-015 | V2 | Traces F1 to spec B2 (source.md:208) | Medium |

## Shared Assumptions

| # | Assumption (both cards) | Class | level | Evidence | Promote |
|---|-------------------------|-------|-------|----------|---------|
| A-001 | Tasks run in numeric order, so a later task's text is absent earlier (F2, order walk) | UNSTATED (plan lists only Depends-on; Task 5 depends on Task 1 only, TASK.md:81; see X-004) | L3 | TASK.md:47-83 | Yes: add "run in numeric order" or fix F2 by moving Task 5 |
| A-002 | A per-task check reads acceptance bullets literally (F4, F5/N2, F1) | UNSTATED | L3 | TASK.md:39, :65, :95 | Yes |
| A-003 | Task 1 baseline must be all green | STATED (source.md:207, TASK.md:40) | L3 | both F3 rows | No |
| A-004 | The baseline is in fact green today; neither card ran tests | UNSTATED | L3 | both closing disclaimers | Yes: Task 1 stop rule if red |
| A-005 | The spec's T-test table (source.md:174-193) is the authority for expected tests | STATED (TASK.md:19-20, :34) | L2 | | No |
| A-006 | Line numbers in later tasks still hold after earlier edits (Task 2 adds a line to `common`, shifting LP:39-42) | UNSTATED | L3 | TASK.md:49, :61, :65 | Yes |
| A-007 | An executor stops on an unsatisfiable check rather than bending tests | CONTRADICTED (V2 assumes stop, V1 allows "change the tests"; rule only in source.md:216, not in TASK.md constraints) | L3 | C-026 | Yes: copy the stop rule into the Constraints |
| A-008 | Findings by reading only (no test run) are reliable | STATED (both disclaim) | L2 | | No |
| A-009 | Every acceptance bullet must hold at the end of its own task, not only at plan end | UNSTATED | L3 | TASK.md:67 ("only failures left") | Yes |
| A-010 | `tests/skills/` holds no failure outside the five baseline files (Task 3 AC says "only failures left in tests/skills/") | UNSTATED | L3 | TASK.md:36 versus :67 | Yes |
| A-011 | Spec fenced text and spec table anchors agree (spec:152 versus :245) | UNSTATED | L2 | C-008 | Yes |

## Summary
- Total structural differences: 11
- Total content differences: 28
- Total contradictions: 4
- Total unique contributions: 15
- Shared assumptions: 11 (7 UNSTATED promoted, 1 CONTRADICTED, 3 STATED)
- Points per level (S, C, X, A = 54): L1 = 8, L2 = 21, L3 = 25
- Highest-severity items: C-001 (F1), C-004 (F2), C-007/X-001 (F4, missed by V2), C-008 (anchor, found by both), C-018 (V2 order walk), U-013 (V2 fixes)
- Verified FALSE: none. UNVERIFIED: C-010 (N1 conclusion "Task 6 cannot pass" is overstated, see row)
