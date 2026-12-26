#!/usr/bin/env bash
# Task 1 proof (issue 1766, part 05). Every call of the real program carries HOME and
# CLAUDE_CONFIG_DIR pointing at one scratch folder from mktemp. Made-up values only.
set -u -o pipefail
umask 077
S=$(mktemp -d /tmp/sc-proof.XXXXXXXX)
mkdir "$S/home" "$S/config"
PY=$(command -v python3)
echo "scratch: $S"
echo "python: $PY"

cat > "$S/standin.py" <<'EOF'
import json, os, sys
name = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, name), "w") as fh:
    fh.write(os.environ.get("SC_PROOF_VALUE", "unset"))
# stay up and answer the opening handshake so that the caller counts this as started
for line in sys.stdin:
    try:
        msg = json.loads(line)
    except ValueError:
        continue
    if "id" not in msg:
        continue
    if msg.get("method") == "initialize":
        result = {"protocolVersion": msg.get("params", {}).get("protocolVersion", "2025-06-18"),
                  "capabilities": {}, "serverInfo": {"name": name, "version": "0"}}
    else:
        result = {}
    sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": msg["id"], "result": result}) + "\n")
    sys.stdout.flush()
EOF

run() { # label, then the command; prints exit code and the two outputs apart
  local label="$1"; shift
  echo "=== $label"
  echo "cmd: $*"
  timeout 90 env HOME="$S/home" CLAUDE_CONFIG_DIR="$S/config" "$@" >"$S/out.txt" 2>"$S/err.txt"
  echo "exit: $?"
  echo "--- stdout"; head -c 4000 "$S/out.txt"; echo
  echo "--- stderr"; head -c 4000 "$S/err.txt"; echo
}
show_entries() {
  echo "=== stored entries ($1)"
  "$PY" - "$S/config/.claude.json" <<'EOF'
import json, sys
try:
    data = json.load(open(sys.argv[1]))
except Exception as exc:
    print("cannot read:", type(exc).__name__)
else:
    print(json.dumps(data.get("mcpServers"), indent=1, sort_keys=True))
EOF
}
wrote() { for n in proof-a proof-b; do if [ -e "$S/$n" ]; then echo "$n wrote: $(cat "$S/$n")"; else echo "$n: no file (not started)"; fi; done; }

run "version" claude --version
export SC_PROOF_VALUE=made-up-proof-value
run "add proof-a (variable exported)" claude mcp add --scope user proof-a -e 'SC_PROOF_VALUE=${SC_PROOF_VALUE}' -- "$PY" "$S/standin.py" proof-a
show_entries "right after the add of proof-a"
run "add proof-b (variable exported)" claude mcp add --scope user proof-b -- "$PY" "$S/standin.py" proof-b
show_entries "after the add of proof-b"

rm -f "$S/proof-a" "$S/proof-b"
run "server list, variable exported" claude mcp list
wrote

rm -f "$S/proof-a" "$S/proof-b"
unset SC_PROOF_VALUE
run "server list, variable unset" env -u SC_PROOF_VALUE claude mcp list
wrote

run "add proof-sse, first call" claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse
show_entries "after the first add of proof-sse"
run "add proof-sse, second call" claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse
show_entries "after the second add of proof-sse"

echo "=== files in scratch"
find "$S" -maxdepth 2 -not -name '*.txt' | sort | head -60

echo "=== real settings files searched for the three names"
for f in /home/coder/.claude.json /home/coder/.claude/settings.json /home/coder/.claude/settings.local.json /home/coder/.claude/.claude.json; do
  if [ -f "$f" ]; then
    n=$(grep -c -e 'proof-a' -e 'proof-b' -e 'proof-sse' "$f")
    echo "$f: lines that hold one of the names: $n"
  else
    echo "$f: no such file"
  fi
done
