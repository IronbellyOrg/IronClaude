#!/usr/bin/env bash
# Scratch helper: poll every 30 s (up to MAXSEC), run the gate each time, stop when the round outcome is not "polling".
# usage: wait.sh MAXSEC TIMEOUT [PUSHED_SHA WATERMARK CODEX_WATERMARK]
cd /home/coder/workspaces/worktrees/IronClaude/issue-1102 || exit 9
OUT=$(cat /tmp/pr1243-out.txt)
MAXSEC=$1; TIMEOUT=$2; shift 2
START=$(cat "$OUT/wait-start.epoch")
BEGIN=$(date -u +%s)
while true; do
    NOW=$(date -u +%s)
    bash ~/.claude/skills/sc-pr-submit-protocol/scripts/poll-augment-review.sh --pr 1243 --repo IronbellyOrg/IronClaude > /tmp/pr1243-poll.json || { echo "POLL_SCRIPT_FAIL"; exit 2; }
    uv run python /tmp/pr1243-gate.py /tmp/pr1243-poll.json "$OUT" $(( NOW - START )) "$TIMEOUT" 300 "${@:-}" > /tmp/pr1243-gate.json 2>/tmp/pr1243-gate.err || { echo "GATE_FAIL"; cat /tmp/pr1243-gate.err; exit 3; }
    OUTCOME=$(jq -r .decision.outcome /tmp/pr1243-gate.json)
    echo "$(date -u +%T) elapsed=$(( NOW - START )) outcome=$OUTCOME aug=$(jq -r .aug_wait /tmp/pr1243-gate.json) cx=$(jq -r .cx_wait /tmp/pr1243-gate.json) act=$(jq -c .activity /tmp/pr1243-gate.json)"
    if [ "$OUTCOME" != "polling" ]; then cat /tmp/pr1243-gate.json; exit 0; fi
    [ $(( $(date -u +%s) - BEGIN )) -ge "$MAXSEC" ] && { echo "WAIT_SLICE_END"; exit 0; }
    sleep 30
done
