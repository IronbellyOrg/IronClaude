414251567616763c6522706cc3b87d720d7130ab
family: revparse-stderr-merged
defect form: the error stream of a program is captured together with its answer (`2>&1`), and the whole captured text is then compared as the answer.
command: grep -n -e '2>&1' -e '!= true' -- src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
before:
91:    if ! message=$("${g[@]}" rev-parse --is-inside-work-tree 2>&1); then
103:    if [[ "$message" != true ]]; then
coupled sites: line 103 (the comparison with `true`) and lines 92-99 (the `case` on the failure message, which still needs git's error text); tests/unit/test_crash_recovery_bootstrap.py (no test for a successful check that also warns: one is added, `test_warning_from_git_does_not_hide_a_repository`). No other `2>&1` in the scan.
after:
93:      message=$("${g[@]}" rev-parse --is-inside-work-tree 2>&1 >/dev/null) || true
105:    if [[ "$answer" != true ]]; then
after note: the one remaining `2>&1` captures the error stream alone (`>/dev/null` drops the answer), only after the check failed, for the `case` on the message; the answer compared with `true` now comes from stdout alone (line 92).
