# Execution-locus card

PRINT-SITE: the exit code and stderr of each guard script, as printed by probe.py in this session's shell (tier1-observation.md)
RUN-SITE: src/superclaude/hooks/scripts/launch-level-guard.sh:600 and :645, src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145 @ local bash subprocess on this workspace host
SAME-ENV: yes (one machine and one process label is named; the scripts ran in the same shell that read their output)
OBSERVE-VIA: same-shell
re-run permitted: yes (read-only probe of repository scripts with a temporary HOME; nothing in the issue or the brief refuses it)
