#!/bin/bash
# usage: make_agents_rules.sh <agent> : ctl = installed original (CLAUDE.md on, no rules block); var = project copy with the Repo Rules block + omitClaudeMd: true.
set -eu
A=$1
ROOT=/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab
D=$ROOT/.claude/agents
sed "0,/^name: $A\$/s//name: ab-$A-ctl/" $HOME/.claude/agents/$A.md > $D/ab-$A-ctl.md
sed "0,/^name: $A\$/s//name: ab-$A-var/" $D/$A.md | awk 'BEGIN{c=0} /^---$/{c++; if(c==2){print "omitClaudeMd: true"}} {print}' > $D/ab-$A-var.md
echo "--- diff ctl vs var for $A"; diff $D/ab-$A-ctl.md $D/ab-$A-var.md | head -20
