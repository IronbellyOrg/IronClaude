#!/usr/bin/env bash
# Fake `claude` for tests (AVO_CLAUDE_BIN points here). Reads the prompt on stdin, parses --model, prints a canned
# `--output-format stream-json` session. No network, no model.
#
# Env knobs (all optional):
#   AVO_STUB_SERVE        comma-separated requested=served pairs, e.g. gpt-6.3-astra=other-model
#   AVO_STUB_SERVE_CALLS  apply AVO_STUB_SERVE only to the first n calls (calls are counted in $AVO_STUB_LOG.count)
#   AVO_STUB_BADLINE=1    the second finding of a reviewer report gets a 250-character anchor
#   AVO_STUB_SLEEP        seconds to sleep inside a call (to make overlapping calls visible)
#   AVO_STUB_EXIT         exit code to end with (for example 124)
#   AVO_STUB_LOG          file that gets START/END markers, environment variable names, HOME listing and cwd listing
set -u
model=""
while [ $# -gt 0 ]; do
  case "$1" in
    --model) model=$2; shift 2 ;;
    *) shift ;;
  esac
done
prompt=$(cat)

call=1
if [ -n "${AVO_STUB_LOG:-}" ]; then
  call=$(( $(cat "$AVO_STUB_LOG.count" 2>/dev/null || echo 0) + 1 ))
  echo "$call" > "$AVO_STUB_LOG.count"
fi

served=$model
if [ -n "${AVO_STUB_SERVE:-}" ] && { [ -z "${AVO_STUB_SERVE_CALLS:-}" ] || [ "$call" -le "$AVO_STUB_SERVE_CALLS" ]; }; then
  IFS=',' read -ra pairs <<<"$AVO_STUB_SERVE"
  for p in "${pairs[@]}"; do
    [ "${p%%=*}" = "$model" ] && served=${p#*=}
  done
fi

if [ -n "${AVO_STUB_LOG:-}" ]; then
  {
    echo "START $model call=$call t=$(date +%s.%N)"
    echo "ENV $(env | cut -d= -f1 | sort | tr '\n' ' ')"
    echo "HOME_LISTING $(cd "${HOME:-/nonexistent}" 2>/dev/null && find . -maxdepth 2 -mindepth 1 | sort | tr '\n' ' ')"
    echo "CWD_LISTING $(ls -A . 2>/dev/null | sort | tr '\n' ' ')"
  } >> "$AVO_STUB_LOG"
fi

report=""
if printf '%s' "$prompt" | grep -q 'Reply with the single word OK\.'; then
  report="OK"
elif printf '%s' "$prompt" | grep -q 'Write JSON to '; then
  out=$(printf '%s' "$prompt" | sed -n 's/^4\. Write JSON to \([^ ]*\) with schema.*/\1/p' | head -1)
  gt=$(printf '%s' "$prompt" | sed -n 's/^- Ground truth: \([^ ]*\) (items GT1\.\.GT[0-9]*.*/\1/p' | head -1)
  gtn=$(printf '%s' "$prompt" | sed -n 's/^- Ground truth: [^ ]* (items GT1\.\.GT\([0-9]*\).*/\1/p' | head -1)
  schema=$(printf '%s' "$prompt" | sed -n 's/^4\. Write JSON to [^ ]* with schema: //p' | head -1)
  label=$(printf '%s' "$schema" | sed -n 's/.*"label":"\([^"]*\)".*/\1/p')
  combo=$(printf '%s' "$schema" | sed -n 's/.*"combo":"\([^"]*\)".*/\1/p')
  pkg=$(printf '%s' "$schema" | sed -n 's/.*"package":"\([^"]*\)".*/\1/p')
  [ -n "$gtn" ] || gtn=$(jq '.items|length' "$gt" 2>/dev/null || echo 0)
  if [ -n "$out" ]; then
    jq -n --arg label "$label" --arg combo "$combo" --arg pkg "$pkg" --argjson n "${gtn:-0}" \
      '{label:$label,combo:$combo,package:$pkg,gt_total:$n,gt_covered_any:[],gt_covered_blocking:[],ledger_rows_total:1,ledger_rows_blocking:0,blocking_rows_gt_matched:0,wrong_blockers:0,notes:"stub judge: nothing covered"}' > "$out"
  fi
  report="score.json written, 0 covered, 0 wrong blockers"
else
  cand=$(printf '%s' "$prompt" | sed -n 's/^\/sc:spec-panel @\([^ ]*\) --mode critique.*/\1/p' | head -1)
  a1=""; a2=""
  if [ -n "$cand" ] && [ -f "$cand" ]; then
    mapfile -t picks < <(grep -E '^.{30,}$' "$cand" | head -2 | cut -c1-60)
    a1=${picks[0]:-}; a2=${picks[1]:-}
  fi
  [ -n "$a1" ] || a1="an anchor of at least twelve characters"
  [ -n "$a2" ] || a2="a second anchor of at least twelve characters"
  if [ "${AVO_STUB_BADLINE:-0}" = 1 ]; then a2=$(printf 'y%.0s' $(seq 1 250)); fi
  f1=$(jq -c -n --arg a "$a1" '{id:"F1",severity:"MAJOR",blocking:false,category:"other",anchor:$a,claim:"Stub finding one."}')
  f2=$(jq -c -n --arg a "$a2" '{id:"F2",severity:"MINOR",blocking:false,category:"other",anchor:$a,claim:"Stub finding two."}')
  pad=$(printf 'Stub reasoning about the plan under review. %.0s' $(seq 1 12))
  report=$(printf 'review: 1 of 3\n\n%s\n\n## Findings block\n\n```findings-v1\n%s\n%s\n```\n\nverdict: FAIL\n' "$pad" "$f1" "$f2")
fi

[ -z "${AVO_STUB_SLEEP:-}" ] || sleep "$AVO_STUB_SLEEP"

jq -c -n --arg m "$served" '{type:"system",subtype:"init",model:$m}'
jq -c -n --arg m "$served" '{type:"assistant",parent_tool_use_id:null,message:{model:$m,content:[{type:"text",text:"working"}]}}'
jq -c -n --arg m "$served" --arg r "$report" \
  '{type:"result",subtype:"success",is_error:false,result:$r,num_turns:2,usage:{output_tokens:100},modelUsage:{($m):{outputTokens:100}}}'

[ -z "${AVO_STUB_LOG:-}" ] || echo "END $model call=$call t=$(date +%s.%N)" >> "$AVO_STUB_LOG"
exit "${AVO_STUB_EXIT:-0}"
