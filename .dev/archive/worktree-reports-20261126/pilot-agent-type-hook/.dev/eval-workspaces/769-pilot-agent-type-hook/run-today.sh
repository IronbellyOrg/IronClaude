#!/usr/bin/env bash
# Runs the REAL script (read-only) per recorded payload under a throwaway HOME. Records output size + sha.
S="$1"; R="$2"
i=0
while IFS= read -r line; do
  i=$((i+1)); t=$(printf '%s' "$line" | jq -r .agent_type)
  H=$(mktemp -d /tmp/pilot-home.XXXXXX); mkdir -p "$H/.claude"
  cp "$R/src/superclaude/core/BASH_INSPECTION_POLICY.md" "$H/.claude/"
  printf '%s\n' "$line" | HOME="$H" bash "$R/src/superclaude/hooks/scripts/freshness-subagent-start.sh" > "$S/baseline/today-$t.out"
  echo "type=$t exit=$? stdout_bytes=$(wc -c < "$S/baseline/today-$t.out") sha=$(sha256sum < "$S/baseline/today-$t.out" | cut -c1-12) counter=$(cat $H/.claude/state/bg-agents/*.txt)"
  rm -rf "$H"
done < "$S/raw/subagent-start-payloads.jsonl"
echo "policy_json_additionalContext_bytes=$(jq -r .hookSpecificOutput.additionalContext $S/baseline/today-Explore.out | wc -c) policy_file_bytes=$(wc -c < $R/src/superclaude/core/BASH_INSPECTION_POLICY.md)"
