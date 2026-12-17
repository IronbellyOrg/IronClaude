#!/bin/bash
# usage: job.sh <agent> <arm> <tag> : run, collect, judge one run. Skips work already done.
A=$1; ARM=$2; TAG=$3
W=/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab
cd /home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab
[ -s $W/raw/$A/$TAG.wall ] || bash $W/scripts/run_one.sh $A $ARM $TAG
[ -s $W/runs/$A/$TAG.json ] || uv run python $W/scripts/collect.py $A $TAG
[ -s $W/runs/$A/$TAG.judge.json ] || uv run python $W/scripts/judge.py $A $TAG
