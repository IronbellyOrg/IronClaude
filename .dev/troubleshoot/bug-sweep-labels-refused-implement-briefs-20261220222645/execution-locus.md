# Execution locus card

- PRINT-SITE: the sweep report row field `policy: frozen` (rows[].policy, src/superclaude/cli/sweep/report.py:652 and :1028) and the waiting evidence text "frozen plan: contract worker_status failed with STOP code ..." (src/superclaude/cli/sweep/classify.py:307-310). Source: .dev/issues/1363/issue-summary.md.
- RUN-SITE: src/superclaude/cli/sweep/classify.py:189-190 (`_freeze_codes`), :528-540 (`policy_of`), :304-311 (`_rule_waiting_signal`), :1105-1113 and :1140, all in one local Python process (the sweep command) @ local worktree.
- SAME-ENV: yes
- OBSERVE-VIA: same-shell
