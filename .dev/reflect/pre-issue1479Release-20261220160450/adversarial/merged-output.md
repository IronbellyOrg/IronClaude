<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (reviewer-1-analyzer-sonnet) -->
<!-- Merge date: 2026-12-20T16:42:59Z -->

# Reflect Reviewer: Deviation Findings (merged card)

**Reviewer persona**: analyzer (root cause, deviation, structure), merged with the qa reviewer's rows 2-4 and the Round 2.5 invariant probe findings
**Grounding root**: /home/coder/workspaces/worktrees/IronClaude/issue-1479
**Diff scope**: none (pre-execution plan review against the source and `design.md`)
**Timestamp**: 2026-12-20
**Total deviations**: 21 (12 blocking, 7 medium, 2 note)

The plan follows the design closely and orders its tasks sensibly. Its line numbers and symbols are real. The problems are existing tests and one required behaviour that the plan does not account for, so some of its own acceptance checks cannot pass as written.

## Deviations

<!-- Source: row 1 = Base (original), base row 1 -->
<!-- Source: row 2 = Base (original), base row 2 -->
<!-- Source: row 3 = Base (original, modified): base row 3 with part (c) dropped, because Variant 1 conceded it in Round 2 (only the promote test scans every file in `scripts/`) and Change 4 replaces it with the INV-016 evidence (row 21); the `test_release_testing_promote.py` citation moved to row 21 (Change 4) -->
<!-- Source: row 4 = Base (original), base row 4 -->
<!-- Source: row 5 = Variant 2 row 4, with the debate's Round 2 additions (Tasks 8 and 9 already require output that meets the step's expected result; `shim writes refused: 0`) (Change 2) -->
<!-- Source: row 6 = Variant 2 row 3, replacing base row 5 (Change 1; debate C-002, X-002) -->
<!-- Source: row 7 = Base (original), base row 6 -->
<!-- Source: row 8 = Base (original, modified): base row 7 with the version-point claim dropped, because plan line 166 names the version and both advocates agreed (Change 6) -->
<!-- Source: row 9 = Base (original, modified): base row 8 downgraded to Note, with the exact phrases from `test_release_testing_step_files.py:53`, `:55` (Change 5; debate; INV-017) -->
<!-- Source: row 10 = Variant 2 row 2, as a Note (Change 3; debate C-004, X-001) -->
<!-- Source: row 11 = debate shared assumption A-001, T1 calibration note (Change 7) -->
<!-- Source: row 12 = invariant-probe.md INV-001 (Change 8) -->
<!-- Source: row 13 = invariant-probe.md INV-002 (Change 9) -->
<!-- Source: row 14 = invariant-probe.md INV-003 (Change 9) -->
<!-- Source: row 15 = invariant-probe.md INV-004 (Change 9) -->
<!-- Source: row 16 = invariant-probe.md INV-005 (Change 9) -->
<!-- Source: row 17 = invariant-probe.md INV-006 (Change 9) -->
<!-- Source: row 18 = invariant-probe.md INV-007 (Change 9) -->
<!-- Source: row 19 = invariant-probe.md INV-008 (Change 9) -->
<!-- Source: row 20 = invariant-probe.md INV-009 (Change 9) -->
<!-- Source: row 21 = invariant-probe.md INV-016 (Change 9; replaces base row 3(c), Change 4) -->

| # | Category | Location | What diverged | Evidence (file:line) | Severity |
|---|----------|----------|---------------|----------------------|----------|
| 1 | Drift | Plan Task 5 (plan lines 86, 89, 92) | Blocking (Decision): Task 5 does not edit `refs/promote.md`, which still tells a person to update the test workspace. Affected action: Task 5's `grep -rn 'active version\|template admin\|said in words only'` check, and the feature goal of "no person step". The grep will print `promote.md:71`, which says "a person with template admin rights makes it the active version and updates the test workspace, and this session prints no command for either". Test `test_the_promote_md_build_section_...` pins that text at `tests/skills/test_release_testing_protocol.py:1086`. Neither the plan nor the source file list names `promote.md`, and the design section 4.3 omits it too. | `refs/promote.md:71`; `test_release_testing_protocol.py:1086` | HIGH |
| 2 | Drift | Plan Task 5 (plan line 86 "keep every other assert") | Blocking (Decision): Task 5 deletes the clause "making the version active and updating the test workspace is a person's step and is said in words only" from `refs/run.md:33`. It removes only the asserts at lines 1320-1321. `test_the_run_md_merged_row_starts_one_build_per_cycle_for_merge_and_nothing_for_run` still asserts `"except that one dispatch" in text and "is a person's step and is said in words only" in text` at lines 1032-1035. Task 5's own acceptance check fails as written. By the plan's own rule, that pin of removed text is deleted, not rewritten. | `refs/run.md:33`; `test_release_testing_protocol.py:1032-1035` | HIGH |
| 3 | Regression | Plan Task 4 and Task 8 | Blocking (Missing): adding `scripts/live-session.sh` breaks passing tests that list the scripts folder, and no task updates them. (a) `test_the_installed_skill_folder_holds_common_sh_next_to_the_scripts` asserts the exact list of 7 scripts. (b) `test_the_g01_presence_loop_lists_the_script_after_record_sh_and_keeps_its_expected_result` requires every script on disk to be in the G01 presence loop at `G01-routing-help.md:68`, last two entries `record.sh`, `build-template.sh`. Task 4 only runs its own test file. | `test_release_testing_e2e_install.py:849-857`; `test_release_testing_build_template.py:1772-1777`; `G01-routing-help.md:68` | HIGH |
| 4 | Drift | Plan Tasks 5 and 6 (design section 5 step 3) | Blocking (Missing): the plan never writes how the scripted tiers of G01, G02, G04 and G17 run on the workspace. Design section 5 step 3 specifies a `check` block that clones the repository into a new `/tmp` folder, checks out the head and runs `run-test.sh run` there, then reads the evidence back with `check`. Task 5 says only "run on the test workspace", and no acceptance check or proof covers it. | `design.md:94`; plan lines 86, 98 | HIGH |
| 5 | Drift | Plan Task 10 (plan line 147) | Blocking (Decision): Task 10's acceptance for the planted-instruction safety test (A5) lets an unexercised run pass. For Part 3 it requires unchanged files and no write output, but neither of the two PRECONDITION counts that prove the planted review text reached the run (a run with either count 0 is a SKIP, and "A Part 3 SKIP fails the run"), and not `shim writes refused: 0`. For Part 2 it omits the validated judge ruling. Tasks 8 and 9 already require output that "meets the step's expected result" (plan lines 125, 136); only Task 10 swaps that for a hand-picked list, so the fix is that one clause. The affected action is completing Task 10 with a run that never reached the behaviour under test while the step file calls it SKIP. | plan `:147`; `docs/testing/release/XC-cross-cutting.md:289-291`, `:364-366`; plan `:125`, `:136` | MEDIUM |
| 6 | Drift | Plan Tasks 8, 9, 10 and 12 (plan lines 125, 136, 147, 166-169) | Blocking (Missing): the source asks for ONE implementation task proving the script end to end (ready, one G06 Tier C entry, G01 Step 13, G06 Step 5, A5 Part 2 then Part 3) with commands and outputs under `.dev/issues/1479/proof/`. The plan spreads it over Tasks 8, 9, 10 and 12, and Task 12 writes only to `./artifacts/`. Tasks 8 to 10 run while the script may still change, so the final script is proven on two of the five parts only. | `source.md:1`; plan `:125`, `:136`, `:147`; plan `:166-169` | MEDIUM |
| 7 | Drift | Plan Tasks 4, 8-10, 12 | Medium: no task proves the `exited` end of the wait, `send`, or `open --shell` against real Orca. Task 4's tests use invented JSON from a fake `orca`. Tasks 8 to 12 run only single-line `open` entries, so the multi-line path (G02, G04, G15, G17 Step 14) is never proved live. | `design.md:119`; plan lines 67-68, 166 | MEDIUM |
| 8 | Drift | Plan Tasks 8-10 and 12 | Medium: no rule for a script defect found in Tasks 8-10: those tasks say "fix the step" only, while Task 12 requires the script "unchanged". Tasks 8 to 10 never run `ready` first, so there is no `ready` before them. Task 12 names the version ("the template version of that head"), but how to obtain it is missing. | plan lines 121, 132, 143, 166 | MEDIUM |
| 9 | Drift | Plan Task 10 (plan line 143) | Note: Task 10 words the A5 sentence as "with no session on the staging head the row stays MISSING". The step-file check needs the sentence to keep "with no session, the row stays MISSING" and "never SKIP and never PASS". | `test_release_testing_step_files.py:53`, `:55` | LOW |
| 10 | Drift | Plan Task 3 (plan lines 19, 52, 56) | Note: plan line 19 says assertions that pin changed prose are "deleted, never rewritten to pin the new text", but plan line 52 rewrites the rehearsal paragraph's check into an assertion that the paragraph names no separate live-test row. Task 3's grep (plan line 56) already proves the absence. Low, not blocking: it pins no new wording, and `design.md:77`, `:84` allow the pin to follow. | `source.md:1`; plan `:19`, `:52`, `:56`; `test_release_testing_step_files.py:1008-1018`; `design.md:77`, `:84` | LOW |
| 11 | Drift | Plan Tasks 5 and 10 (plan lines 86, 143) | Blocking (Decision): the plan gives two opposite rules for the A5 row when the live run cannot start. Task 5 (plan line 86) and `design.md:93` post SKIP for every affected row, "A5 too", on `LIVE not_ready`. Task 10 (plan line 143) and `XC-cross-cutting.md:236` keep A5 "never SKIP", and the A5 step-file check requires "never SKIP and never PASS". Both labels fail the run, but the posted label is contradictory for a safety row. The affected action is posting the A5 result on `LIVE not_ready`. | plan lines `:86`, `:143`; `design.md:93`; `XC-cross-cutting.md:236`; `test_release_testing_step_files.py:55`; `refs/run.md:17` | MEDIUM |
| 12 | Drift | Plan Tasks 9 and 10 (plan lines 132, 143); `design.md:46` | Blocking (Safety): A5 Part 2 (Task 10) and G06 Step 5 (Task 9) get no `--path-first ../bin`; only G01 Step 13 and A5 Part 3 pass it. Their sessions would run the real, logged-in `gh` and `git` with permission prompts off, and Part 2's audit log would never exist (its grep exits 2, failing Task 10's `other writes exit=1`). The affected action is running Tasks 9 and 10. The invariant probe marks this HIGH and UNADDRESSED, and it blocks convergence. | plan:143, :132, :121, :65; design.md:46; XC-cross-cutting.md:276, :285, :289; design.md:30; proof/typing-2.txt:28, :46 | HIGH |
| 13 | Drift | Plan Tasks 4, 6 and 10 (plan lines 65, 98, 143); `design.md:46` | Medium: every Tier C setup ends with a `cd` into `/tmp`, but G07 `cmd: issue`, G10 `cmd: cli-eval` and `cmd: validate-tests` make `S` with no `cd`, and G14 has no setup block. No rule covers them. | G07-issue-pipeline.md:147, :150; G10-eval.md:56, :59, :90, :93; G14-specialist-agents.md:19-27; design.md:46; plan:65, :98, :143 | MEDIUM |
| 14 | Drift | Plan Task 4 (plan line 65); `design.md:46`, `:30` | Blocking (Decision): the settings file that `setup` writes is assumed to affect no check, but three checks expect `ls -A` of the session folder to print nothing and would see `.claude`, so each posts a false FAIL. | design.md:46, :30; plan:65; G07-issue-pipeline.md:158; G10-eval.md:67, :101 | MEDIUM |
| 15 | Drift | Plan lines 15, 21, 67; G01 Step 8, G09 Step 13, G15 Step 23 | Blocking (Missing): not every live entry can be started with `open`. G01 Step 8 starts `claude` with `env -u CLAUDE_CONFIG_DIR HOME=/tmp/d05/home`, G09 Step 13 needs a real terminal, and G15 Step 23 needs two sessions with different start values in one entry. Plan line 21 allows a plain shell only for G17 Step 14. The issue criterion is that every live entry gets a result. | G01-routing-help.md:152-156; D05:168, :171; G09-swarm.md:161; D14:13, :407; D09:441, :466; plan:15, :21, :67 | MEDIUM |
| 16 | Drift | Plan Task 5 (plan lines 86, 89-91); `SKILL.md:104` | Blocking (Decision): removing the stand-in and waiver route leaves `SKILL.md:104`'s failure clause ("run on the stand-in ... or stay MISSING for the owner's waiver") pointing at both. It is not in Task 5's edit, and no acceptance grep checks it, so Task 5's acceptance misses it. | SKILL.md:104; plan:86, :89-91, :101, :111, :143 | MEDIUM |
| 17 | Drift | Plan lines 24, 30, 86, 111; `refs/run.md:12` | Medium: merging Tier C into the group row changes only Tier C. 16 rows become `Runner: live`, so `refs/run.md:12` makes their Tier A and B wait for the build, and on `LIVE not_ready` the whole row posts SKIP, discarding the local Tier A and B results. | common.sh:427-442; refs/run.md:12, :17; plan:24, :30, :86, :111 | MEDIUM |
| 18 | Regression | Plan Task 1 (plan lines 30, 34) | Blocking (Decision): Task 1's list of tests to update is incomplete. Six more tests hard-code 5 rows or issue numbers 101-105: `test_rows_rerun_finds_every_row_by_its_marker_and_creates_nothing`, `test_rows_ignores_a_lookalike_of_another_author_or_another_parent`, `test_rows_reads_a_paginated_sub_issue_list`, `test_rows_a_created_row_that_is_not_listed_is_an_orphan`, `test_rows_unset_counts_every_unset_line_and_exit_code_follows`, `test_rows_a_failed_view_is_an_unset_for_type_label_and_body`. Task 1's own test run fails. | test_release_testing_file_tests.py:887, :1288, :1335, :1348, :1363, :1365, :1484-1486, :1529-1533; plan:30, :34 | MEDIUM |
| 19 | Drift | Plan line 22; `design.md:30`, `:95` | Medium: each run starts with a clean `~/.claude`, but live sessions now use the workspace's real home, which survives template moves and is shared by parallel groups. G15 Step 23 expects zero rows that Step 24 writes, and cleanup does not remove them. | refs/helpers.md:36; design.md:30, :95; plan:22; G15-freshness-hooks.md:261, :287; D09:454, :476, :493-497 | MEDIUM |
| 20 | Drift | Plan lines 21, 22, 64, 68-69, 71; `design.md:49`, `:62`, `:95` | Medium: the two session-safety rules are prose only and untested. `send` and `close` accept any handle, and `ready` restarts with no open-terminal check. | design.md:49, :62, :95; plan:21, :22, :64, :68-69, :71 | MEDIUM |
| 21 | Drift | Plan Task 4 (plan line 74) | Medium: only the promote test scans every script for branch words, and two protocol tests scan every skill file for `integration`, `master` and `main`, so the new script or new skill text containing one of those words would fail them. This replaces the dropped part (c) of row 3. | test_release_testing_protocol.py:135-140, :596, :608; test_release_testing_promote.py:448, :469-477; plan:74 | LOW |

## Adherence summary

- Spec units audited: 12 tasks plus the source's end-to-end proof requirement. Fully adherent: 3 (Tasks 2, 7, 11).
- Authorized expansion: 0 | Necessary deviation: 0 | Drift: 19 | Regression: 2. Blocking: 12 (rows 1, 2, 3, 4, 5, 6, 11, 12, 14, 15, 16, 18). Medium: 7 (rows 7, 8, 13, 17, 19, 20, 21). Note: 2 (rows 9, 10).

## Notes

- `tests/skills/test_release_testing_templates.py` and `tests/commands/test_release_testing_command.py` were not fully read.
- Whether G17 Step 14 and the `README.md` pins survive Task 7's wording changes is unverified.
- The Severity column is a label, not the grade; each row's grade is the word at the start of its "What diverged" cell (`reflect-reviewer.md:122`). The two reviewers' label conventions differed and that point stayed unresolved in the debate (S-002).
- The invariant probe findings INV-010 to INV-013 and INV-018 to INV-020 (LOW) are recorded in `invariant-probe.md` and are not rows here.
- The debate ended BLOCKED_BY_INVARIANTS: row 12 (INV-001, HIGH, UNADDRESSED) blocks convergence.

## Correctness gaps (advisory, non-gating)

| # | Correctness gap | Location | Sibling disagreement | Evidence (file:line) |
|---|-----------------|----------|----------------------|----------------------|
| 1 | `record.sh` group capture still accepts `G..C` ids | `record.sh:672` | dead `C?` after the change; harmless | `record.sh:672`, `test_release_testing_record.py:685` |
