#!/bin/sh
# T1: 3 headless collections per binary. T2: 3 spaced collections (90 s apart) with the shim.
D=/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/risk-tests
S="$D/scripts/run_headless.sh"
SHIM=/home/coder/.config/orca/linux-orca-cli-shim/orca
IDE=/home/coder/.local/bin/orca-ide
: > "$D/raw/t1-summary.jsonl"; : > "$D/raw/t2-summary.jsonl"
for n in 1 2 3; do
  sh "$S" "$SHIM" "t1-shim-$n" "$D/raw" >> "$D/raw/t1-summary.jsonl" 2>> "$D/raw/t1-stderr.log"
  sh "$S" "$IDE" "t1-ide-$n" "$D/raw" >> "$D/raw/t1-summary.jsonl" 2>> "$D/raw/t1-stderr.log"
done
for n in 1 2 3; do
  sh "$S" "$SHIM" "t2-$n" "$D/raw" >> "$D/raw/t2-summary.jsonl" 2>> "$D/raw/t2-stderr.log"
  [ "$n" -lt 3 ] && /bin/sleep 90
done
echo done > "$D/raw/t1-t2.done"
