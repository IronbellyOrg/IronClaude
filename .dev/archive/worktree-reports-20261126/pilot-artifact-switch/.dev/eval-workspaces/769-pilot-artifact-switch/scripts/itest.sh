#!/bin/bash
# usage: itest.sh <label> <prompt> [extra claude args...]  -- runs an interactive sonnet session in tmux, exits it, prints the session id
L=$1; PR=$2; shift 2
cd /home/coder/workspaces/worktrees/IronClaude/pilot-artifact-switch/.dev/eval-workspaces/769-pilot-artifact-switch
tmux kill-session -t "$L" 2>/dev/null
tmux new-session -d -s "$L" -x 200 -y 50 "claude --model sonnet $* '$PR'"
for i in $(seq 1 40); do sleep 3; tmux capture-pane -t "$L" -p > raw/$L.screen.txt
  if grep -q -i 'trust this folder' raw/$L.screen.txt; then tmux send-keys -t "$L" Enter; fi
  if grep -q -E 'DONE_MARK' raw/$L.screen.txt && [ $i -gt 3 ]; then break; fi
done
sleep 2; tmux capture-pane -t "$L" -p -S -200 > raw/$L.screen.txt
tmux send-keys -t "$L" '/exit' Enter; sleep 3; tmux kill-session -t "$L" 2>/dev/null
