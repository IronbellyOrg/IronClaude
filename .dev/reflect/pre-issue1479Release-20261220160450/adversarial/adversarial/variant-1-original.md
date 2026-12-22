persona: analyzer
model_class: sonnet
model: claude-gw-tier1b[1m]
card: |
  # Reflect Reviewer: Deviation Findings

  **Reviewer persona**: analyzer (root cause, deviation, structure)
  **Grounding root**: /home/coder/workspaces/worktrees/IronClaude/issue-1479
  **Diff scope**: none (pre-execution plan review against the source and `design.md`)
  **Timestamp**: 2026-12-20
  **Total deviations**: 8 (4 blocking, 4 medium or note)

  The plan follows the design closely and orders its tasks sensibly. Its line numbers and symbols are real. The problems are existing tests and one required behaviour that the plan does not account for, so some of its own acceptance checks cannot pass as written.

  ## Deviations

  | # | Category | Location | What diverged | Evidence (file:line) | Severity |
  |---|----------|----------|---------------|----------------------|----------|
  | 1 | Drift | Plan Task 5 (plan lines 86, 89, 92) | Blocking (Decision): Task 5 does not edit `refs/promote.md`, which still tells a person to update the test workspace. Affected action: Task 5's `grep -rn 'active version\|template admin\|said in words only'` check, and the feature goal of "no person step". The grep will print `promote.md:71`, which says "a person with template admin rights makes it the active version and updates the test workspace, and this session prints no command for either". Test `test_the_promote_md_build_section_...` pins that text at `tests/skills/test_release_testing_protocol.py:1086`. Neither the plan nor the source file list names `promote.md`, and the design section 4.3 omits it too. | `refs/promote.md:71`; `test_release_testing_protocol.py:1086` | HIGH |
  | 2 | Drift | Plan Task 5 (plan line 86 "keep every other assert") | Blocking (Decision): Task 5 deletes the clause "making the version active and updating the test workspace is a person's step and is said in words only" from `refs/run.md:33`. It removes only the asserts at lines 1320-1321. `test_the_run_md_merged_row_starts_one_build_per_cycle_for_merge_and_nothing_for_run` still asserts `"except that one dispatch" in text and "is a person's step and is said in words only" in text` at lines 1032-1035. Task 5's own acceptance check fails as written. By the plan's own rule, that pin of removed text is deleted, not rewritten. | `refs/run.md:33`; `test_release_testing_protocol.py:1032-1035` | HIGH |
  | 3 | Regression | Plan Task 4 and Task 8 | Blocking (Missing): adding `scripts/live-session.sh` breaks passing tests that list the scripts folder, and no task updates them. (a) `test_the_installed_skill_folder_holds_common_sh_next_to_the_scripts` asserts the exact list of 7 scripts. (b) `test_the_g01_presence_loop_lists_the_script_after_record_sh_and_keeps_its_expected_result` requires every script on disk to be in the G01 presence loop at `G01-routing-help.md:68`, last two entries `record.sh`, `build-template.sh`. (c) The promote and record tests scan every file in `scripts/`; their word list includes a bare `main`, so a `main()` function in the new script would fail them. Task 4 only runs its own test file. | `test_release_testing_e2e_install.py:849-857`; `test_release_testing_build_template.py:1772-1777`; `G01-routing-help.md:68`; `test_release_testing_promote.py:448,469-477` | HIGH |
  | 4 | Drift | Plan Tasks 5 and 6 (design section 5 step 3) | Blocking (Missing): the plan never writes how the scripted tiers of G01, G02, G04 and G17 run on the workspace. Design section 5 step 3 specifies a `check` block that clones the repository into a new `/tmp` folder, checks out the head and runs `run-test.sh run` there, then reads the evidence back with `check`. Task 5 says only "run on the test workspace", and no acceptance check or proof covers it. | `design.md:94`; plan lines 86, 98 | HIGH |
  | 5 | Drift | Plan Task 12 (plan lines 166-169) vs source.md | Blocking (Decision): the source requires the proof to be recorded "under .dev/issues/1479/proof/". Task 12 holds the `ready` run and the G06 Tier C entry only in `./artifacts/t12-proof.md` and says it "changes no file outside `./artifacts/`". | `source.md:1`; plan line 166 | MEDIUM |
  | 6 | Drift | Plan Tasks 4, 8-10, 12 | Medium: no task proves the `exited` end of the wait, `send`, or `open --shell` against real Orca. Task 4's tests use invented JSON from a fake `orca`. Tasks 8 to 12 run only single-line `open` entries, so the multi-line path (G02, G04, G15, G17 Step 14) is never proved live. | `design.md:119`; plan lines 67-68, 166 | MEDIUM |
  | 7 | Drift | Plan Tasks 8-10 and 12 | Medium: no rule for what to do when a live run in Tasks 8 to 10 exposes a defect in `live-session.sh`; those tasks say "fix the step" only, while Task 12 requires the script "unchanged". Tasks 8 to 10 never run `ready` first. Task 12 does not say where `--version` comes from. | plan lines 121, 132, 143, 166 | MEDIUM |
  | 8 | Drift | Plan Task 10 (plan line 143) | Note: Task 10 words the A5 sentence as "with no session on the staging head the row stays MISSING". `a5_problems` needs the exact phrase "with no session, the row stays MISSING" and "parts 2 and 3 need an interactive session". | `test_release_testing_step_files.py:53,61` | LOW |

  ## Adherence summary

  - Spec units audited: 12 tasks plus the source's end-to-end proof requirement. Fully adherent: 5 (Tasks 1, 2, 3, 7, 11).
  - Authorized expansion: 0 | Necessary deviation: 0 | Drift: 7 | Regression: 1. Blocking: rows 1-5. Medium: rows 6, 7. Note: row 8.

  ## Notes

  - `tests/skills/test_release_testing_templates.py` and `tests/commands/test_release_testing_command.py` were not fully read.
  - Whether G17 Step 14 and the `README.md` pins survive Task 7's wording changes is unverified.

  ## Correctness gaps (advisory, non-gating)

  | # | Correctness gap | Location | Sibling disagreement | Evidence (file:line) |
  |---|-----------------|----------|----------------------|----------------------|
  | 1 | `record.sh` group capture still accepts `G..C` ids | `record.sh:672` | dead `C?` after the change; harmless | `record.sh:672`, `test_release_testing_record.py:685` |

  self_confidence: 0.82
calibration:
  calibrator_model_class: opus
  citation_grounding: 0.88
  coverage_completeness: 0.76
  deviation_classification_clarity: 0.66
  risk_surface_coverage: 0.80
  recommendation_actionability: 0.74
  C: 0.77
  rows: {"1": holds, "2": holds, "3": holds, "4": holds, "5": holds, "6": holds, "7": partly, "8": holds}
  notes: "Row 7: plan line 166 names the version as 'the template version of that head'; only how to obtain it is missing. Row 5 text says Blocking, severity column MEDIUM. Row 1 omission is shared by design 4.3. Missed: the source asks for ONE proof task."
