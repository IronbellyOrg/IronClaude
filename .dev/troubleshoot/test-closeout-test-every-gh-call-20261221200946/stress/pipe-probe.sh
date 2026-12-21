#!/usr/bin/env bash
# Probe: does `printf '%s\n' "$table" | grep -Fxq -- first-line` ever fail under pipefail
# when grep matches the FIRST line (so grep exits early)? Compare with the here-string form.
# usage: pipe-probe.sh <lines-in-table> <iterations> <parallel-workers>
set -u -o pipefail
LINES=$1; ITER=$2; PAR=$3
TAB=$'\t'
table=""
for i in $(seq 1 "$LINES"); do table+="F${TAB}34${TAB}file-$i.txt"$'\n'; done
table=${table%$'\n'}
want="F${TAB}34${TAB}file-1.txt"
export table want ITER
worker() {
  set -o pipefail
  pipe_fail=0; here_fail=0
  for ((n = 0; n < ITER; n++)); do
    printf '%s\n' "$table" | grep -Fxq -- "$want" || pipe_fail=$((pipe_fail + 1))
    grep -Fxq -- "$want" <<<"$table" || here_fail=$((here_fail + 1))
  done
  echo "$pipe_fail $here_fail"
}
export -f worker
for _ in $(seq 1 "$PAR"); do worker & done | awk '{p+=$1; h+=$2} END {print "pipe_failures=" p " here_string_failures=" h}'
wait
echo "table_lines=$LINES table_bytes=${#table} iterations_per_worker=$ITER workers=$PAR"
