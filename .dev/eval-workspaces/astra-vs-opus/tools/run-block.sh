#!/usr/bin/env bash
# usage: run-block.sh <1|2|3>
# Run one block of the schedule: the 9 runs of schedule/block-N.tsv in file order, at most 2 reviewers at once; each run is
# merged right after its reviewer finishes. Safe to run again (finished runs are skipped by the scripts it calls).
# Refuses to start without W/FROZEN.txt (PREREG.md frozen) unless AVO_ALLOW_UNFROZEN=1 (tests with the stub).
set -u -o pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/common.sh"
B=${1:?usage: run-block.sh <1|2|3>}
case "$B" in 1|2|3) ;; *) avo_die "the block must be 1, 2 or 3" ;; esac
if [ ! -f "$AVO_W/FROZEN.txt" ] && [ "${AVO_ALLOW_UNFROZEN:-}" != 1 ]; then
  avo_die "refusing to start: $AVO_W/FROZEN.txt is missing (freeze PREREG.md first; no scored call before the freeze)"
fi
SCHED=$AVO_W/schedule/block-$B.tsv
[ -f "$SCHED" ] || avo_die "no schedule file $SCHED"
avo_preflight
ensure_home; ensure_master          # built once here, before the job pool; the scripts below find the done markers

mapfile -t RIDS < <(tail -n +2 "$SCHED" | cut -f2)
run_one() {
  local rid=$1 rc
  "$AVO_TOOLS/run-reviewer.sh" "$rid"; rc=$?
  "$AVO_TOOLS/merge-run.sh" "$rid" || true
  echo "FINISHED $rid reviewer_rc=$rc"
}
for rid in "${RIDS[@]}"; do
  while [ "$(jobs -rp | wc -l)" -ge 2 ]; do wait -n || true; done
  run_one "$rid" &
done
wait

bad=0
for rid in "${RIDS[@]}"; do [ -e "$AVO_W/runs/$rid/VALID" ] || bad=$((bad + 1)); done
echo "block $B done: $((${#RIDS[@]} - bad)) of ${#RIDS[@]} runs VALID"
[ "$bad" -eq 0 ]
