#!/usr/bin/env bash
# usage: stress.sh <label> <tree-dir> <runs> <parallel> <log-dir> [pytest node ids...]
# Runs the named pytest nodes <runs> times, <parallel> at a time, each in a fresh pytest process.
# One result file per iteration; prints a summary line at the end.
set -u -o pipefail
LABEL=$1; TREE=$2; RUNS=$3; PAR=$4; LOGDIR=$5; shift 5
WT=/home/coder/workspaces/worktrees/IronClaude/issue-1022
mkdir -p "$LOGDIR/$LABEL"
export TREE WT LABEL LOGDIR
export NODES="$*"
one() {
  i=$1
  out="$LOGDIR/$LABEL/run-$(printf '%02d' "$i").log"
  cd "$TREE" || exit 1
  # shellcheck disable=SC2086
  uv run --no-sync --project "$WT" pytest -q -p no:cacheprovider --tb=short $NODES >"$out" 2>&1
  rc=$?
  echo "run-$(printf '%02d' "$i") rc=$rc $(tail -1 "$out")" >>"$LOGDIR/$LABEL/results.txt"
}
export -f one
: >"$LOGDIR/$LABEL/results.txt"
echo "START $LABEL $(date -u +%Y-%m-%dT%H:%M:%SZ) runs=$RUNS parallel=$PAR tree=$TREE nodes=$NODES" >>"$LOGDIR/$LABEL/results.txt"
seq 1 "$RUNS" | xargs -P "$PAR" -I{} bash -c 'one {}'
pass=$(grep -c ' rc=0 ' "$LOGDIR/$LABEL/results.txt")
fail=$(grep -c ' rc=[1-9]' "$LOGDIR/$LABEL/results.txt")
echo "END $LABEL $(date -u +%Y-%m-%dT%H:%M:%SZ) passed_runs=$pass failed_runs=$fail of $RUNS" >>"$LOGDIR/$LABEL/results.txt"
tail -1 "$LOGDIR/$LABEL/results.txt"
