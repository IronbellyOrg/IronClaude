#!/usr/bin/env bash
# usage: smoke.sh
# One tiny call per model (before anything scored); the served model must equal the requested one. Writes W/smoke.txt.
set -u -o pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/common.sh"
avo_py() { (cd "$AVO_REPO" && uv run python "$AVO_TOOLS/avo.py" "$@"); }
avo_preflight
ensure_home
OUT=$AVO_W/smoke.txt
: > "$OUT"
FAIL=0
for m in gpt-6.3-astra claude-opus-5-5 claude-sonnet-5-5; do
  J=$AVO_TMP/avo-smoke/$m; rm -rf "$J"; mkdir -p "$J"
  s=$(date +%s)
  avo_run "$J" 300 -p --model "$m" --output-format stream-json --verbose --no-session-persistence \
    --permission-mode bypassPermissions --disallowedTools Edit Write NotebookEdit \
    <<<"Reply with the single word OK." >"$J/stream.jsonl" 2>"$J/err.txt"
  rc=$?; wall=$(( $(date +%s) - s ))
  meta=$(avo_py check-attempt "$J/stream.jsonl" --model "$m" --exit "$rc" --wall "$wall" --role judge --out-md "$J/reply.md")
  served=$(jq -r '(.served_main + .served_usage) | unique | join(",")' <<<"$meta")
  if [ "$(jq -r .verdict <<<"$meta")" = VALID ] && [ -s "$J/reply.md" ]; then res=PASS; else res=FAIL; FAIL=1; fi
  line="$(date -u +%FT%TZ) requested=$m served=$served exit=$rc wall_s=$wall reply=$(tr -d '\n' < "$J/reply.md" | cut -c1-40) $res"
  echo "$line" | tee -a "$OUT"
done
[ "$FAIL" -eq 0 ]
