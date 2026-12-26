#!/usr/bin/env bash
# Task 1 proof, second step: mark only the scratch working folder as trusted in the
# scratch config file, then run the server list call twice (variable set, unset).
set -u -o pipefail
umask 077
S=/tmp/sc-proof.3g7dHCyJ
PY=$(command -v python3)
mkdir -p "$S/work"
cd "$S/work" || exit 1
echo "working folder: $(pwd -P)"

"$PY" - "$S/config/.claude.json" "$(pwd -P)" <<'EOF'
import json, sys
path, folder = sys.argv[1], sys.argv[2]
data = json.load(open(path))
before = sorted(data.get("projects", {}).keys())
data.setdefault("projects", {}).setdefault(folder, {})["hasTrustDialogAccepted"] = True
json.dump(data, open(path, "w"), indent=2)
print("project keys before:", before)
print("set by hand: projects[%r].hasTrustDialogAccepted = true" % folder)
EOF

run() {
  local label="$1"; shift
  echo "=== $label"
  echo "cmd: $*"
  timeout 90 env HOME="$S/home" CLAUDE_CONFIG_DIR="$S/config" "$@" >"$S/out.txt" 2>"$S/err.txt"
  echo "exit: $?"
  echo "--- stdout"; head -c 4000 "$S/out.txt"; echo
  echo "--- stderr"; head -c 4000 "$S/err.txt"; echo
}
wrote() { for n in proof-a proof-b; do if [ -e "$S/$n" ]; then echo "$n wrote: $(cat "$S/$n")"; else echo "$n: no file (not started)"; fi; done; }

rm -f "$S/proof-a" "$S/proof-b"
export SC_PROOF_VALUE=made-up-proof-value
run "server list, variable exported" claude mcp list
wrote

rm -f "$S/proof-a" "$S/proof-b"
unset SC_PROOF_VALUE
run "server list, variable unset" env -u SC_PROOF_VALUE claude mcp list
wrote

echo "=== stored entry of proof-a after the runs"
"$PY" -c 'import json,sys; print(json.dumps(json.load(open(sys.argv[1]))["mcpServers"]["proof-a"], sort_keys=True))' "$S/config/.claude.json"

echo "=== real settings files searched for the three names"
for f in /home/coder/.claude.json /home/coder/.claude/settings.json /home/coder/.claude/settings.local.json /home/coder/.claude/.claude.json; do
  if [ -f "$f" ]; then
    n=$(grep -c -e 'proof-a' -e 'proof-b' -e 'proof-sse' "$f")
    echo "$f: lines that hold one of the names: $n"
  else
    echo "$f: no such file"
  fi
done
