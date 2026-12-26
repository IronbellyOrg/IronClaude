#!/usr/bin/env bash
# Task 1 proof (issue 1766, part 05), second run. Writes only to one mktemp folder and to this package's artifacts folder.
# Run as: bash <absolute path of this file>   (no redirect; the script opens its own log)
set -u -o pipefail; umask 077
ROOT=/home/coder/workspaces/worktrees/IronClaude/issue-1766
A="$ROOT/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts"
S=$(mktemp -d /tmp/sc-proof.XXXXXXXX) || exit 1
mkdir "$S/home" "$S/config" "$S/work" "$S/tmp" || exit 1
export HOME="$S/home" CLAUDE_CONFIG_DIR="$S/config"
export TMPDIR="$S/tmp"
export PYTHONDONTWRITEBYTECODE=1
exec >"$A/t1-proof-run.log" 2>&1
cd "$S/work" || exit 1
unset SC_PROOF_VALUE
PY=$(command -v python3)
WORK=$(pwd -P)
# every start of the real program goes through this prefix
P=(timeout 90 env -u XDG_CONFIG_HOME -u XDG_CACHE_HOME -u XDG_DATA_HOME -u XDG_STATE_HOME -u CLAUDE_CODE_TMPDIR "HOME=$S/home" "CLAUDE_CONFIG_DIR=$S/config")

echo "start: $(date -u +%FT%TZ)"
echo "scratch: $S"
echo "python: $PY"
echo "working folder: $WORK"
echo "prefix: ${P[*]}"

GIT_OPTIONAL_LOCKS=0 git -C "$ROOT" status --porcelain --untracked-files=all >"$S/git-before.txt"
ls -A /tmp | sort >"$S/tmp-before.txt"

cat >"$S/standin.py" <<'EOF'
import json, os, sys
name = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, name), "w") as fh:
    fh.write(os.environ.get("SC_PROOF_VALUE", "unset"))
# answer the opening handshake so that the caller counts this as started
for line in sys.stdin:
    try:
        msg = json.loads(line)
    except ValueError:
        continue
    if "id" not in msg:
        continue
    result = {}
    if msg.get("method") == "initialize":
        result = {"protocolVersion": msg.get("params", {}).get("protocolVersion", "2025-06-18"),
                  "capabilities": {}, "serverInfo": {"name": name, "version": "0"}}
    sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": msg["id"], "result": result}) + "\n")
    sys.stdout.flush()
EOF

run() {
  echo "=== $1"; shift
  echo "cmd: $*"
  "${P[@]}" "$@" >"$S/out.txt" 2>"$S/err.txt"; echo "exit: $?"
  echo "--- stdout"; head -c 4000 "$S/out.txt"; echo
  echo "--- stderr"; head -c 4000 "$S/err.txt"; echo
}
entries() {
  echo "=== stored entries ($1)"
  "$PY" -c 'import json,sys; print(json.dumps(json.load(open(sys.argv[1])).get("mcpServers"), indent=1, sort_keys=True))' "$S/config/.claude.json"
}
wrote() {
  local n
  for n in proof-a proof-b; do
    if [ -e "$S/$n" ]; then echo "$n wrote: $(cat "$S/$n")"; else echo "$n: no file (not started)"; fi
  done
}

run "version" claude --version

export SC_PROOF_VALUE=made-up-proof-value
run "add proof-a (variable exported)" claude mcp add --scope user proof-a -e 'SC_PROOF_VALUE=${SC_PROOF_VALUE}' -- "$PY" "$S/standin.py" proof-a
entries "right after the add of proof-a"
run "add proof-b (variable exported)" claude mcp add --scope user proof-b -- "$PY" "$S/standin.py" proof-b
entries "after the add of proof-b"

echo "=== trust field set by hand, scratch config file only"
"$PY" - "$S/config/.claude.json" "$WORK" <<'EOF'
import json, sys
path, folder = sys.argv[1:3]
with open(path) as fh:
    data = json.load(fh)
data.setdefault("projects", {}).setdefault(folder, {})["hasTrustDialogAccepted"] = True
with open(path, "w") as fh:
    json.dump(data, fh, indent=2)
print("projects[%r].hasTrustDialogAccepted = true" % folder)
EOF

rm -f "$S/proof-a" "$S/proof-b"
run "server list, variable exported" claude mcp list
wrote
if [ ! -e "$S/proof-a" ] && [ ! -e "$S/proof-b" ]; then
  echo "STOP: the list call started no server; no proof-sse command was run"
  echo "end: $(date -u +%FT%TZ)"
  exit 3
fi

rm -f "$S/proof-a" "$S/proof-b"
unset SC_PROOF_VALUE
run "server list, variable unset" claude mcp list
wrote
entries "after both list calls"

run "add proof-sse, first call" claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse
entries "after the first add of proof-sse"
run "add proof-sse, second call" claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse
entries "after the second add of proof-sse"

echo "=== real settings files searched for proof-a, proof-b, proof-sse"
for f in /home/coder/.claude.json /home/coder/.claude/settings.json /home/coder/.claude/settings.local.json /home/coder/.claude/.claude.json; do
  if [ -f "$f" ]; then echo "$f: matching lines: $(grep -c -e proof-a -e proof-b -e proof-sse "$f")"; else echo "$f: no such file"; fi
done

echo "=== before and after: git status with untracked files (names only)"
GIT_OPTIONAL_LOCKS=0 git -C "$ROOT" status --porcelain --untracked-files=all >"$S/git-after.txt"
if cmp -s "$S/git-before.txt" "$S/git-after.txt"; then echo "same before and after"; else diff "$S/git-before.txt" "$S/git-after.txt"; fi
echo "=== tracked files changed (git status without untracked files)"
GIT_OPTIONAL_LOCKS=0 git -C "$ROOT" status --porcelain --untracked-files=no
echo "(end of list)"
echo "=== before and after: top-level names in /tmp"
ls -A /tmp | sort >"$S/tmp-after.txt"
if cmp -s "$S/tmp-before.txt" "$S/tmp-after.txt"; then echo "same before and after"; else diff "$S/tmp-before.txt" "$S/tmp-after.txt"; fi
echo "=== every file in the scratch folder"
find "$S" -type f | sort
echo "end: $(date -u +%FT%TZ)"
