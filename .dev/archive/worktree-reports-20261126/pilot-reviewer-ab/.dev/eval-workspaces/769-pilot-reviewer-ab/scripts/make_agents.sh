#!/bin/bash
# usage: make_agents.sh <agent> <kind>   kind = omit (omitClaudeMd) | noskill (drop Skill tool)
# Writes .claude/agents/ab-<agent>-ctl.md (today's file, name changed only) and ab-<agent>-var.md (same body, one frontmatter change).
set -eu
A=$1; K=$2
ROOT=/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab
SRC=$HOME/.claude/agents/$A.md
D=$ROOT/.claude/agents; mkdir -p $D
sed "0,/^name: $A\$/s//name: ab-$A-ctl/" $SRC > $D/ab-$A-ctl.md
sed "0,/^name: $A\$/s//name: ab-$A-var/" $SRC > $D/ab-$A-var.md
case $K in
  omit) # add the key as the last frontmatter line
    awk 'BEGIN{c=0} /^---$/{c++; if(c==2){print "omitClaudeMd: true"}} {print}' $D/ab-$A-var.md > $D/.tmp && mv $D/.tmp $D/ab-$A-var.md ;;
  noskill) # remove the Skill entry from the tools list (inline or multi-line yaml list)
    awk 'BEGIN{c=0} /^---$/{c++} c==1 && /^[[:space:]]*-[[:space:]]*Skill[[:space:]]*$/ {next} c==1 && /^tools:/ {gsub(/, Skill,/,","); gsub(/, Skill$/,""); gsub(/ Skill, /," ")} {print}' $D/ab-$A-var.md > $D/.tmp && mv $D/.tmp $D/ab-$A-var.md ;;
esac
echo "--- diff ctl vs var for $A"; diff $D/ab-$A-ctl.md $D/ab-$A-var.md || true
echo "--- diff real vs ctl (must be only the name line)"; diff $SRC $D/ab-$A-ctl.md || true
