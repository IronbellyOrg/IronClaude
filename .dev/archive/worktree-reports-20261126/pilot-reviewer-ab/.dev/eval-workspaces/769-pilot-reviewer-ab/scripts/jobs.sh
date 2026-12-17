#!/bin/bash
# usage: jobs.sh <parallel> <agent> [<agent> ...] : the 13 runs per agent (ctl-1..5, var-1..5, ctlx-1..3), interleaved by rep so each pair runs in the same minutes.
P=$1; shift
W=/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab
for i in 1 2 3 4 5; do for a in "$@"; do echo "$a ctl ctl-$i"; echo "$a var var-$i"; [ $i -le 3 ] && echo "$a ctl ctlx-$i"; done; done | xargs -P $P -L1 bash $W/scripts/job.sh
