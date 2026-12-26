# Codegraph grounding: TASK-WF-plan03GuardTextG-20261226-102423

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index; some files pending sync, none of them named by this plan except `tests/skills/test_issue_orca_worktree.py`)
- checked_at: 2026-12-26T10:25Z
- worktree_root: the checkout this package lives in
- access: mcp
- graph:shell-not-indexed: the guard is a bash script; the index holds Python, YAML and a few other languages, so every guard line below was located with Grep and Read. The test file `tests/skills/test_issue_orca_worktree.py` was pending sync, so it was read with Grep and Read too.

## Resolved symbols

Read on merged code at commit 71565a9fd.

- `src/superclaude/hooks/scripts/launch-level-guard.sh` (977 lines)
  - line 10: `# launch-level-guard-version: 7`
  - lines 587 to 593: the loop over the words of each segment that adds TAMPER and ESCAPE classes (`for seg in "${segs[@]}"`, `ws=($seg)`, `w=${ws[i]}`, `b=${w##*/}`)
  - lines 686 to 688: `LL_GH`, set from the lower-case text G when a `gh` word is anywhere; read by rule H2 at line 692 and by the gate at line 732
  - lines 740 to 757: `LL_CP`, the index of the word in command position of the segment
  - line 741: `LL_SGH=0 LL_H5=`; lines 758 to 765: rule H5 collects its classes in `LL_H5`
  - lines 767 to 769: `if [ "$b" = gh ]; then` sets `LL_SGH=1` for a `gh` word at any position
  - line 861: `[ "$LL_SGH" = 1 ] || LL_CLASSES+=$LL_H5` (H5 counts only where the segment holds no gh word)
  - lines 921 to 939: the tamper tokens looked for in `LL_TT`
- `plugins/superclaude/hooks/scripts/launch-level-guard.sh`: byte copy, line 10 the same
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`: `GUARD_VERSION_LINE = "# launch-level-guard-version: 7"`; read at lines 1169 and 1170
- `src/superclaude/hooks/hooks.json:67` and `:150`: the two registrations of the guard
- `tests/hooks/test_launch_level_guard.py`: version pins at lines 291 and 4954 to 4958 (test `test_the_guard_and_its_mirror_carry_stamp_six_and_agree`); table `GH_NAMED` with the rows `test_gh_anywhere_rules` (line 3172, holds `flock /tmp/l gh mm 5`) and `test_direct_github_api_blocked` (line 3180); `GH_ACCEPTANCE` at line 3204; the constants `MERGE`, `GHWRITE`, `NONE4` at lines 1776 to 1781; the count check of `sed` and `tr` calls at line 2216
- `tests/hooks/test_launch_level_guard_l2_tokens.py`: `TAMPER`, `ALLOWED`, `_check`, the list `TAMPER_BASH` and `test_tamper_bash`
- `tests/skills/test_issue_orca_worktree.py`: version text at line 1491, the `IR4_CASES` rows at lines 2310 to 2345 (six rows for stale versions 0, 1, 3, 4, 5, 6), and lines 2499 to 2502
- `docs/designs/sc-issue-launch-level-hook.md`: line 174 (rules H1 to H5), line 176 (Tamper), lines 443 to 463 (section 16, rows R1 to R17)
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:230`: the row "Launch-level guard version"

## Dependents

- `LL_SGH` is read only at line 861. `LL_GH` is read at lines 692 and 732 and is NOT the flag this plan narrows: narrowing it would make rule H2 (a gh word and the word `api`) fire less.
- `GUARD_VERSION_LINE` is read by the claim preflight in `orca_worktree.py` (lines 1169, 1170): a machine whose installed guard carries another version line refuses governed launches until a person reinstalls.
- Documents outside the files the source names that state "version 7" for this guard: `docs/developer-guide/branch-protection.md:133`, `docs/developer-guide/release-pipeline.md:56`, `docs/user-guide/freshness-hooks.md:62`. The part 01 change edited all three. They are not in this plan; the question goes to the coordinator.

## Pre-check

Checked with Grep and Read on 2026-12-26 (no new readiness check):

- All eight delivery files the plan names exist. Every guard line, test name and constant the tasks name was read at the place recorded under "Resolved symbols".
- Tasks 7, files 8, missing files 0, unresolved names 0.
- Dependents no task names: the three documents listed under "Dependents" that state version 7 (`docs/developer-guide/branch-protection.md:133`, `docs/developer-guide/release-pipeline.md:56`, `docs/user-guide/freshness-hooks.md:62`). They are outside the source's file list; the coordinator is asked.
- The technical reference names "launch guard version 7" in six more places (lines 363, 1036, 1496, 1512, 1979, 2030), each as the version that brought the `orca-ide` change; those sentences stay true after this plan and are not changed.
- The list `IR4_CASES` has no row for a stale version 2; Task 3 adds only the row for version 7.
