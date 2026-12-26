# Codegraph grounding: TASK-WF-plan03GuardTextG-20261226-111512

## Run state

- index_state: fresh, as recorded by this run's one readiness check (checked_at 2026-12-26T10:25Z, in the grounding note of the replaced package `TASK-WF-plan03GuardTextG-20261226-102423`). This package is the regeneration of that plan in the same run; no second readiness check was made.
- worktree_root: the checkout this package lives in
- access: mcp
- graph:shell-not-indexed: the guard is a bash script and the index holds no shell language, so every guard line below was located with Grep and Read.

## Resolved symbols

Read on merged code at commit 71565a9fd.

- `src/superclaude/hooks/scripts/launch-level-guard.sh` (977 lines)
  - line 10: `# launch-level-guard-version: 7`; line 14: `set -u -o pipefail`
  - line 546 (the one `sed` call: quotes and backslashes deleted), line 551 (command parts cut), line 552 (characters such as `>` and `<` become spaces)
  - lines 587 to 595: the loop over the words of each segment that adds the TAMPER class for a word ending `.claude` (line 593)
  - line 600: the program names `orca | orca-ide`
  - lines 740 to 757: `LL_CP`, the index of the word in command position; line 745 skips a word that starts with `-`
  - line 741: `LL_SGH=0 LL_H5=`; lines 758 to 765: rule H5 collects its classes in `LL_H5`
  - lines 767 to 769: `if [ "$b" = gh ]; then` and the line `LL_SGH=1 LL_GG= LL_GA= LL_HV=0`
  - line 854: the list of allowed git subcommands (no `clone`); line 858: `*) LL_CLASSES+='UNKNOWN '`
  - line 861: `[ "$LL_SGH" = 1 ] || LL_CLASSES+=$LL_H5`
  - line 965: an unknown command is refused at all four levels
- `plugins/superclaude/hooks/scripts/launch-level-guard.sh`: byte copy
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`: `GUARD_VERSION_LINE`; read at lines 1169 and 1170
- `src/superclaude/hooks/hooks.json:67` and `:150`: the two registrations of the guard
- `tests/hooks/test_launch_level_guard.py`: `_run` at line 134 (fixed default script path), `_bind` at line 150 (writes the launch record of the session), `LEVEL_FILES` at line 805, the constants `MERGE`, `GHWRITE`, `NONE4` at lines 1776 to 1781, `_bash` at line 1882, the version pins at lines 291 and 4954 to 4958, the table `GH_NAMED` (row list `test_gh_anywhere_rules` at line 3172)
- `tests/hooks/test_launch_level_guard_l2_tokens.py`: `UNKNOWN` at line 28, `_check` at line 34, the list `TAMPER_BASH` at line 51 and `test_tamper_bash` at line 73
- `tests/skills/test_issue_orca_worktree.py`: version text near line 1491, the `IR4_CASES` rows, the assertion near line 2502
- `docs/designs/sc-issue-launch-level-hook.md`: line 36 (the paragraph "Current L1 freshness requirement", says version 5), line 174 (rules H1 to H5), line 176 (Tamper), section 16
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:230`: the row "Launch-level guard version"

## Dependents

- `LL_SGH` appears only at lines 741, 769 and 861. `LL_GH` is a different flag (rule H2) and is not changed.
- `GUARD_VERSION_LINE` is read by the claim preflight: a machine whose installed guard carries another version line refuses governed launches until a person reinstalls.
- Tests that read the design document: `tests/hooks/test_launch_level_guard.py:76`, `tests/hooks/test_launch_level_guard_l2_tokens.py:157`, `tests/hooks/test_launch_level_guard_registration.py:22`. Test that reads the technical reference: `tests/skills/test_confirmation_channels.py:427`.
- Documents outside the file list that state version 7 for this guard: `docs/developer-guide/branch-protection.md:133`, `docs/developer-guide/release-pipeline.md:56`, `docs/user-guide/freshness-hooks.md:62`. The plan changes them only on the coordinator's word.

## Pre-check

Checked with Grep and Read on 2026-12-26 (no new readiness check):

- All eight delivery files the plan names exist, and so do the six guard test files and `tests/skills/test_confirmation_channels.py` of the guard test set. Every guard line, test name and constant the tasks name was read at the place recorded above.
- Tasks 7, files 8, missing files 0, unresolved names 0.
- Dependents no task names: none. The three guides are named in Constraints and Task 7.
- Facts the plan takes from runs of the unchanged guard (source, section "Regeneration 1") were observed with `.dev/eval-runs/issue-1775/plan03/probe.py`, `probe2.py` and `probe3.py` (outside git).
