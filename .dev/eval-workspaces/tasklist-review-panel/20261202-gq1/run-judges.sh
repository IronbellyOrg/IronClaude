#!/usr/bin/env bash
# G-Q1 blind judges (issue 1007, frozen rule section 4: one opus judge per run, a sonnet second judge on a seeded 15%).
# Started by the coordinator, not by the session that ran the schedule. Judges see only the pool report and the answer key.
#   bash run-judges.sh smoke    one opus judge on one report (checks the call works), writes its score file
#   bash run-judges.sh first    claude-opus-5-5 on every pool report (2 at once); skips a report that already has a score
#   bash run-judges.sh second   claude-sonnet-5-5 on the seeded 15% sample (gq3.py pick); scores go to scores2/
#   then:  uv run python -I gq3.py tally     (D per arm, interval and the frozen-rule label; opens pool-key.json)
# Needs LITELLM_API_KEY and ANTHROPIC_BASE_URL like the run scripts. No tier file override. Real binary, pinned model variables.
set -u -o pipefail
MODE=${1:?smoke, first or second}
REPO=/home/coder/workspaces/worktrees/IronClaude/issue-1007
G=$REPO/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1
RES=$REPO/.dev/research/review-panel-unify/rp-10-gq1-results
BIN=/opt/nvm/versions/node/v24.22.2/bin/claude
J=$G/judge
LOG=$J/judge-log.tsv
PY() { (cd "$REPO" && uv run --frozen python -I "$G/gq3.py" "$@"); }
[ -n "${LITELLM_API_KEY:-}" ] && [ -n "${ANTHROPIC_BASE_URL:-}" ] || { echo "LITELLM_API_KEY and ANTHROPIC_BASE_URL must be set" >&2; exit 1; }
[ -x "$BIN" ] || { echo "$BIN missing" >&2; exit 1; }
[ -z "${SUPERCLAUDE_REVIEW_TIERS:-}" ] || { echo "SUPERCLAUDE_REVIEW_TIERS is set" >&2; exit 1; }
mkdir -p "$J/raw" "$J/cwd" "$J/home" "$RES/scores" "$RES/scores2"
[ -s "$J/key.json" ] || PY key || exit 1

judge_one() { # judge_one <id> <model> <outdir>
  local id=$1 model=$2 out=$3 tag raw
  tag=${model#claude-}; tag=${tag%%-5-5}
  raw=$J/raw/$id.$tag.json
  [ -s "$out/$id.json" ] && { printf '%s\t%s\tSKIPPED already scored\n' "$id" "$tag" >>"$LOG"; return 0; }
  PY prompt "$id" >"$J/raw/$id.prompt.txt" || return 1
  (cd "$J/cwd" && env -u SUPERCLAUDE_REVIEW_TIERS \
    ANTHROPIC_AUTH_TOKEN="$LITELLM_API_KEY" \
    ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-5-5 ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-5-5 ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-5-5 \
    HOME="$J/home" timeout 900 "$BIN" -p --model "$model" --output-format json --no-session-persistence \
    <"$J/raw/$id.prompt.txt" >"$raw" 2>"$J/raw/$id.$tag.err")
  local rc=$?
  if [ $rc -eq 0 ] && PY parse "$raw" >"$out/$id.json.tmp" 2>>"$J/raw/$id.$tag.err"; then
    mv "$out/$id.json.tmp" "$out/$id.json"
    printf '%s\t%s\tSCORED\n' "$id" "$tag" >>"$LOG"
  else
    rm -f "$out/$id.json.tmp"
    printf '%s\t%s\tFAILED rc=%s (see %s)\n' "$id" "$tag" "$rc" "$raw" >>"$LOG"
    return 1
  fi
}

case "$MODE" in
  smoke) id=$(ls "$G/pool/scoring" | head -1); id=${id%.md}; judge_one "$id" claude-opus-5-5 "$RES/scores"; echo "smoke on $id: $(tail -1 "$LOG")"; exit 0 ;;
  first) MODEL=claude-opus-5-5; OUT=$RES/scores; IDS=$(ls "$G/pool/scoring" | sed 's/\.md$//') ;;
  second) MODEL=claude-sonnet-5-5; OUT=$RES/scores2; IDS=$(PY pick) ;;
  *) echo "mode must be smoke, first or second" >&2; exit 2 ;;
esac
JF=$(mktemp /tmp/gq1-judge-jobs.XXXXXXXX)
for id in $IDS; do
  while :; do jobs -rp >"$JF"; [ "$(wc -l <"$JF")" -lt 2 ] && break; wait -n; done
  judge_one "$id" "$MODEL" "$OUT" &
done
wait
rm -f "$JF"
echo "judges done ($MODE): $(grep -c SCORED "$LOG") scored, $(grep -c FAILED "$LOG") failed; log $LOG"
