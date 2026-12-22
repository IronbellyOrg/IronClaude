#!/usr/bin/env bash
set -u -o pipefail
WT=/home/coder/workspaces/worktrees/IronClaude/issue-1022
LOG="$WT/.dev/issues/1022/worker-debug/stress"
A='tests/skills/test_closeout_protocol.py::test_every_gh_call_names_the_origin_repository_and_the_files_carry_repo'
B='tests/skills/test_closeout_protocol.py::test_verdict_refuses_an_agent_or_model_name_or_a_dash'
# BEFORE: the code and test of the failing commit b163e9b9a (settle.sh still has the printf | grep -Fxq pipe).
bash /tmp/issue1022-stress/stress.sh before-b163 /tmp/issue1022-before 50 8 "$LOG" "$A" "$B"
# AFTER: this checkout (integration 917c93165, with PR 1018's here-string).
bash /tmp/issue1022-stress/stress.sh after-head "$WT" 50 8 "$LOG" "$A" "$B"
echo ALL_DONE
