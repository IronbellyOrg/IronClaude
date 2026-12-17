#!/bin/bash
# usage: run_one.sh <agent> <arm ctl|var> <tag>   -> raw/<agent>/<tag>.json (+ .err, .wall). Sonnet only.
set -u
A=$1; ARM=$2; TAG=$3
W=/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab
. $W/scripts/env.sh
mkdir -p $W/raw/$A
P=$(cat $W/fixtures/$A/prompt.txt)
M="Call the Agent tool exactly once with subagent_type ab-$A-$ARM and with the prompt that lies between the lines <<<PROMPT and PROMPT>>>, copied verbatim (do not shorten, rephrase or add to it). Do no other work. When the agent returns, reply with the single word DONE.
<<<PROMPT
$P
PROMPT>>>"
cd /home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab
SLASH="--disable-slash-commands"; [ "${AB_SKILLS:-0}" = 1 ] && SLASH=""
S=$(date +%s)
$CLAUDE_BIN -p --model sonnet --permission-mode bypassPermissions --strict-mcp-config $SLASH --output-format json "$M" > $W/raw/$A/$TAG.json 2> $W/raw/$A/$TAG.err
echo $(( $(date +%s) - S )) > $W/raw/$A/$TAG.wall
