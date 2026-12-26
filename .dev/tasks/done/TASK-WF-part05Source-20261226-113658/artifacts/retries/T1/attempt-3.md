argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1766 diff --no-renames --patch-with-stat b08226fb8750ebcb7cd5ad15f20531e9d8264920 991453172759bb8ce765f61513b1735e4489c1c7 -- ':(literal).dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof.md' ':(literal).dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step1.sh' ':(literal).dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step2.sh' ':(literal).dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step1.log' ':(literal).dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step2.log'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=488 of=488 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/attempt-3-20261226T122853Z-aecb52e1.log sha256=aecb52e1b28674adac77d4a6d46a38c3cff4d0170c6ad96d929d5c247a41d2db bytes=25258 lines=488 redactions=0
@@ raw 1-488 sha256=aecb52e1b28674adac77d4a6d46a38c3cff4d0170c6ad96d929d5c247a41d2db
 .../artifacts/t1-proof-step1.log                   | 183 +++++++++++++++++++++
 .../artifacts/t1-proof-step1.sh                    |  90 ++++++++++
 .../artifacts/t1-proof-step2.log                   |  47 ++++++
 .../artifacts/t1-proof-step2.sh                    |  55 +++++++
 .../artifacts/t1-proof.md                          |  76 +++++++++
 5 files changed, 451 insertions(+)

diff --git a/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step1.log b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step1.log
new file mode 100644
index 000000000..bf8cce533
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step1.log
@@ -0,0 +1,183 @@
+scratch: /tmp/sc-proof.3g7dHCyJ
+python: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3
+=== version
+cmd: claude --version
+exit: 0
+--- stdout
+2.1.358 (Claude Code)
+
+--- stderr
+
+=== add proof-a (variable exported)
+cmd: claude mcp add --scope user proof-a -e SC_PROOF_VALUE=${SC_PROOF_VALUE} -- /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.3g7dHCyJ/standin.py proof-a
+exit: 0
+--- stdout
+Added stdio MCP server proof-a with command: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.3g7dHCyJ/standin.py proof-a to user config
+File modified: /tmp/sc-proof.3g7dHCyJ/config/.claude.json
+
+--- stderr
+
+=== stored entries (right after the add of proof-a)
+{
+ "proof-a": {
+  "args": [
+   "/tmp/sc-proof.3g7dHCyJ/standin.py",
+   "proof-a"
+  ],
+  "command": "/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3",
+  "env": {
+   "SC_PROOF_VALUE": "${SC_PROOF_VALUE}"
+  },
+  "type": "stdio"
+ }
+}
+=== add proof-b (variable exported)
+cmd: claude mcp add --scope user proof-b -- /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.3g7dHCyJ/standin.py proof-b
+exit: 0
+--- stdout
+Added stdio MCP server proof-b with command: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.3g7dHCyJ/standin.py proof-b to user config
+File modified: /tmp/sc-proof.3g7dHCyJ/config/.claude.json
+
+--- stderr
+
+=== stored entries (after the add of proof-b)
+{
+ "proof-a": {
+  "args": [
+   "/tmp/sc-proof.3g7dHCyJ/standin.py",
+   "proof-a"
+  ],
+  "command": "/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3",
+  "env": {
+   "SC_PROOF_VALUE": "${SC_PROOF_VALUE}"
+  },
+  "type": "stdio"
+ },
+ "proof-b": {
+  "args": [
+   "/tmp/sc-proof.3g7dHCyJ/standin.py",
+   "proof-b"
+  ],
+  "command": "/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3",
+  "env": {},
+  "type": "stdio"
+ }
+}
+=== server list, variable exported
+cmd: claude mcp list
+exit: 0
+--- stdout
+Checking MCP server health…
+
+proof-a: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.3g7dHCyJ/standin.py proof-a - - Not checked (folder not trusted; run `claude` here)
+proof-b: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.3g7dHCyJ/standin.py proof-b - - Not checked (folder not trusted; run `claude` here)
+
+--- stderr
+
+proof-a: no file (not started)
+proof-b: no file (not started)
+=== server list, variable unset
+cmd: env -u SC_PROOF_VALUE claude mcp list
+exit: 0
+--- stdout
+Checking MCP server health…
+
+proof-a: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.3g7dHCyJ/standin.py proof-a - - Not checked (folder not trusted; run `claude` here)
+proof-b: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.3g7dHCyJ/standin.py proof-b - - Not checked (folder not trusted; run `claude` here)
+
+MCP config diagnostics ⚠
+
+For help configuring MCP servers, see: ]8;id=c415zw;https://code.claude.com/docs/en/mcphttps://code.claude.com/docs/en/mcp]8;;
+
+[Has warnings] User config (available in all your projects)
+Location: /tmp/sc-proof.3g7dHCyJ/config/.claude.json
+ └ [Warning] [proof-a] mcpServers.proof-a: Missing environment variables: SC_PROOF_VALUE
+
+
+--- stderr
+
+proof-a: no file (not started)
+proof-b: no file (not started)
+=== add proof-sse, first call
+cmd: claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse
+exit: 0
+--- stdout
+Added SSE MCP server proof-sse with URL: http://localhost:9400/sse to user config
+File modified: /tmp/sc-proof.3g7dHCyJ/config/.claude.json
+
+--- stderr
+
+=== stored entries (after the first add of proof-sse)
+{
+ "proof-a": {
+  "args": [
+   "/tmp/sc-proof.3g7dHCyJ/standin.py",
+   "proof-a"
+  ],
+  "command": "/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3",
+  "env": {
+   "SC_PROOF_VALUE": "${SC_PROOF_VALUE}"
+  },
+  "type": "stdio"
+ },
+ "proof-b": {
+  "args": [
+   "/tmp/sc-proof.3g7dHCyJ/standin.py",
+   "proof-b"
+  ],
+  "command": "/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3",
+  "env": {},
+  "type": "stdio"
+ },
+ "proof-sse": {
+  "type": "sse",
+  "url": "http://localhost:9400/sse"
+ }
+}
+=== add proof-sse, second call
+cmd: claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse
+exit: 1
+--- stdout
+
+--- stderr
+MCP server proof-sse already exists in user config
+
+=== stored entries (after the second add of proof-sse)
+{
+ "proof-a": {
+  "args": [
+   "/tmp/sc-proof.3g7dHCyJ/standin.py",
+   "proof-a"
+  ],
+  "command": "/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3",
+  "env": {
+   "SC_PROOF_VALUE": "${SC_PROOF_VALUE}"
+  },
+  "type": "stdio"
+ },
+ "proof-b": {
+  "args": [
+   "/tmp/sc-proof.3g7dHCyJ/standin.py",
+   "proof-b"
+  ],
+  "command": "/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3",
+  "env": {},
+  "type": "stdio"
+ },
+ "proof-sse": {
+  "type": "sse",
+  "url": "http://localhost:9400/sse"
+ }
+}
+=== files in scratch
+/tmp/sc-proof.3g7dHCyJ
+/tmp/sc-proof.3g7dHCyJ/config
+/tmp/sc-proof.3g7dHCyJ/config/.claude.json
+/tmp/sc-proof.3g7dHCyJ/config/backups
+/tmp/sc-proof.3g7dHCyJ/home
+/tmp/sc-proof.3g7dHCyJ/standin.py
+=== real settings files searched for the three names
+/home/coder/.claude.json: lines that hold one of the names: 0
+/home/coder/.claude/settings.json: lines that hold one of the names: 0
+/home/coder/.claude/settings.local.json: no such file
+/home/coder/.claude/.claude.json: no such file
diff --git a/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step1.sh b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step1.sh
new file mode 100644
index 000000000..75869d411
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step1.sh
@@ -0,0 +1,90 @@
+#!/usr/bin/env bash
+# Task 1 proof (issue 1766, part 05). Every call of the real program carries HOME and
+# CLAUDE_CONFIG_DIR pointing at one scratch folder from mktemp. Made-up values only.
+set -u -o pipefail
+umask 077
+S=$(mktemp -d /tmp/sc-proof.XXXXXXXX)
+mkdir "$S/home" "$S/config"
+PY=$(command -v python3)
+echo "scratch: $S"
+echo "python: $PY"
+
+cat > "$S/standin.py" <<'EOF'
+import json, os, sys
+name = sys.argv[1]
+here = os.path.dirname(os.path.abspath(__file__))
+with open(os.path.join(here, name), "w") as fh:
+    fh.write(os.environ.get("SC_PROOF_VALUE", "unset"))
+# stay up and answer the opening handshake so that the caller counts this as started
+for line in sys.stdin:
+    try:
+        msg = json.loads(line)
+    except ValueError:
+        continue
+    if "id" not in msg:
+        continue
+    if msg.get("method") == "initialize":
+        result = {"protocolVersion": msg.get("params", {}).get("protocolVersion", "2025-06-18"),
+                  "capabilities": {}, "serverInfo": {"name": name, "version": "0"}}
+    else:
+        result = {}
+    sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": msg["id"], "result": result}) + "\n")
+    sys.stdout.flush()
+EOF
+
+run() { # label, then the command; prints exit code and the two outputs apart
+  local label="$1"; shift
+  echo "=== $label"
+  echo "cmd: $*"
+  timeout 90 env HOME="$S/home" CLAUDE_CONFIG_DIR="$S/config" "$@" >"$S/out.txt" 2>"$S/err.txt"
+  echo "exit: $?"
+  echo "--- stdout"; head -c 4000 "$S/out.txt"; echo
+  echo "--- stderr"; head -c 4000 "$S/err.txt"; echo
+}
+show_entries() {
+  echo "=== stored entries ($1)"
+  "$PY" - "$S/config/.claude.json" <<'EOF'
+import json, sys
+try:
+    data = json.load(open(sys.argv[1]))
+except Exception as exc:
+    print("cannot read:", type(exc).__name__)
+else:
+    print(json.dumps(data.get("mcpServers"), indent=1, sort_keys=True))
+EOF
+}
+wrote() { for n in proof-a proof-b; do if [ -e "$S/$n" ]; then echo "$n wrote: $(cat "$S/$n")"; else echo "$n: no file (not started)"; fi; done; }
+
+run "version" claude --version
+export SC_PROOF_VALUE=made-up-proof-value
+run "add proof-a (variable exported)" claude mcp add --scope user proof-a -e 'SC_PROOF_VALUE=${SC_PROOF_VALUE}' -- "$PY" "$S/standin.py" proof-a
+show_entries "right after the add of proof-a"
+run "add proof-b (variable exported)" claude mcp add --scope user proof-b -- "$PY" "$S/standin.py" proof-b
+show_entries "after the add of proof-b"
+
+rm -f "$S/proof-a" "$S/proof-b"
+run "server list, variable exported" claude mcp list
+wrote
+
+rm -f "$S/proof-a" "$S/proof-b"
+unset SC_PROOF_VALUE
+run "server list, variable unset" env -u SC_PROOF_VALUE claude mcp list
+wrote
+
+run "add proof-sse, first call" claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse
+show_entries "after the first add of proof-sse"
+run "add proof-sse, second call" claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse
+show_entries "after the second add of proof-sse"
+
+echo "=== files in scratch"
+find "$S" -maxdepth 2 -not -name '*.txt' | sort | head -60
+
+echo "=== real settings files searched for the three names"
+for f in /home/coder/.claude.json /home/coder/.claude/settings.json /home/coder/.claude/settings.local.json /home/coder/.claude/.claude.json; do
+  if [ -f "$f" ]; then
+    n=$(grep -c -e 'proof-a' -e 'proof-b' -e 'proof-sse' "$f")
+    echo "$f: lines that hold one of the names: $n"
+  else
+    echo "$f: no such file"
+  fi
+done
diff --git a/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step2.log b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step2.log
new file mode 100644
index 000000000..9dede78fb
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step2.log
@@ -0,0 +1,47 @@
+working folder: /tmp/sc-proof.3g7dHCyJ/work
+project keys before: []
+set by hand: projects['/tmp/sc-proof.3g7dHCyJ/work'].hasTrustDialogAccepted = true
+=== server list, variable exported
+cmd: claude mcp list
+exit: 0
+--- stdout
+Checking MCP server health…
+
+proof-a: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.3g7dHCyJ/standin.py proof-a - ✔ Connected
+proof-b: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.3g7dHCyJ/standin.py proof-b - ✔ Connected
+proof-sse: http://localhost:9400/sse (SSE) - ✘ Failed to connect — SSE error: ECONNREFUSED: Unable to connect. Is the computer able to access the url?
+
+--- stderr
+
+proof-a wrote: made-up-proof-value
+proof-b wrote: made-up-proof-value
+=== server list, variable unset
+cmd: env -u SC_PROOF_VALUE claude mcp list
+exit: 0
+--- stdout
+Checking MCP server health…
+
+proof-a: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.3g7dHCyJ/standin.py proof-a - ✔ Connected
+proof-b: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.3g7dHCyJ/standin.py proof-b - ✔ Connected
+proof-sse: http://localhost:9400/sse (SSE) - ✘ Failed to connect — SSE error: ECONNREFUSED: Unable to connect. Is the computer able to access the url?
+
+MCP config diagnostics ⚠
+
+For help configuring MCP servers, see: ]8;id=c415zw;https://code.claude.com/docs/en/mcphttps://code.claude.com/docs/en/mcp]8;;
+
+[Has warnings] User config (available in all your projects)
+Location: /tmp/sc-proof.3g7dHCyJ/config/.claude.json
+ └ [Warning] [proof-a] mcpServers.proof-a: Missing environment variables: SC_PROOF_VALUE
+
+
+--- stderr
+
+proof-a wrote: ${SC_PROOF_VALUE}
+proof-b wrote: unset
+=== stored entry of proof-a after the runs
+{"args": ["/tmp/sc-proof.3g7dHCyJ/standin.py", "proof-a"], "command": "/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3", "env": {"SC_PROOF_VALUE": "${SC_PROOF_VALUE}"}, "type": "stdio"}
+=== real settings files searched for the three names
+/home/coder/.claude.json: lines that hold one of the names: 0
+/home/coder/.claude/settings.json: lines that hold one of the names: 0
+/home/coder/.claude/settings.local.json: no such file
+/home/coder/.claude/.claude.json: no such file
diff --git a/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step2.sh b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step2.sh
new file mode 100644
index 000000000..945d32252
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-step2.sh
@@ -0,0 +1,55 @@
+#!/usr/bin/env bash
+# Task 1 proof, second step: mark only the scratch working folder as trusted in the
+# scratch config file, then run the server list call twice (variable set, unset).
+set -u -o pipefail
+umask 077
+S=/tmp/sc-proof.3g7dHCyJ
+PY=$(command -v python3)
+mkdir -p "$S/work"
+cd "$S/work" || exit 1
+echo "working folder: $(pwd -P)"
+
+"$PY" - "$S/config/.claude.json" "$(pwd -P)" <<'EOF'
+import json, sys
+path, folder = sys.argv[1], sys.argv[2]
+data = json.load(open(path))
+before = sorted(data.get("projects", {}).keys())
+data.setdefault("projects", {}).setdefault(folder, {})["hasTrustDialogAccepted"] = True
+json.dump(data, open(path, "w"), indent=2)
+print("project keys before:", before)
+print("set by hand: projects[%r].hasTrustDialogAccepted = true" % folder)
+EOF
+
+run() {
+  local label="$1"; shift
+  echo "=== $label"
+  echo "cmd: $*"
+  timeout 90 env HOME="$S/home" CLAUDE_CONFIG_DIR="$S/config" "$@" >"$S/out.txt" 2>"$S/err.txt"
+  echo "exit: $?"
+  echo "--- stdout"; head -c 4000 "$S/out.txt"; echo
+  echo "--- stderr"; head -c 4000 "$S/err.txt"; echo
+}
+wrote() { for n in proof-a proof-b; do if [ -e "$S/$n" ]; then echo "$n wrote: $(cat "$S/$n")"; else echo "$n: no file (not started)"; fi; done; }
+
+rm -f "$S/proof-a" "$S/proof-b"
+export SC_PROOF_VALUE=made-up-proof-value
+run "server list, variable exported" claude mcp list
+wrote
+
+rm -f "$S/proof-a" "$S/proof-b"
+unset SC_PROOF_VALUE
+run "server list, variable unset" env -u SC_PROOF_VALUE claude mcp list
+wrote
+
+echo "=== stored entry of proof-a after the runs"
+"$PY" -c 'import json,sys; print(json.dumps(json.load(open(sys.argv[1]))["mcpServers"]["proof-a"], sort_keys=True))' "$S/config/.claude.json"
+
+echo "=== real settings files searched for the three names"
+for f in /home/coder/.claude.json /home/coder/.claude/settings.json /home/coder/.claude/settings.local.json /home/coder/.claude/.claude.json; do
+  if [ -f "$f" ]; then
+    n=$(grep -c -e 'proof-a' -e 'proof-b' -e 'proof-sse' "$f")
+    echo "$f: lines that hold one of the names: $n"
+  else
+    echo "$f: no such file"
+  fi
+done
diff --git a/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof.md b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof.md
new file mode 100644
index 000000000..cffc96977
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof.md
@@ -0,0 +1,76 @@
+proof: succeeded
+
+# Task 1 proof record (issue 1766, part 05)
+
+Run on 2026-12-26 between 11:54 and 12:02 UTC by the executor, on the coordinator's answers of 11:49Z ("Your question on the proof: option A. You run the Task 1 proof and the Task 4 by-hand list call yourself.") and 12:01Z ("Option A. Mark only the scratch working folder as trusted inside the scratch config file and run the list call again twice (variable set, variable unset).").
+
+## Setting
+
+- Claude Code version (`claude --version`): `2.1.358 (Claude Code)`
+- Scratch folder from `mktemp -d`: `/tmp/sc-proof.3g7dHCyJ`, holding `home`, `config`, `work` and the stand-in server `standin.py`.
+- Every command that started the real program ran as `env HOME=/tmp/sc-proof.3g7dHCyJ/home CLAUDE_CONFIG_DIR=/tmp/sc-proof.3g7dHCyJ/config <command>`. That prefix is left out below.
+- The only value used is the made-up one, `made-up-proof-value`. Nothing was installed and no signed-in session was used.
+- `<python>` below is `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3`, the first `python3` on the search path.
+- The stand-in server writes the value it sees for `SC_PROOF_VALUE`, or the word `unset`, to a file in the scratch folder named after its first argument, then answers the opening handshake on standard input so that the caller counts it as started.
+
+## Commands and results, in the order they ran
+
+1. `claude --version`: exit 0, `2.1.358 (Claude Code)`.
+2. With `SC_PROOF_VALUE=made-up-proof-value` exported: `claude mcp add --scope user proof-a -e 'SC_PROOF_VALUE=${SC_PROOF_VALUE}' -- <python> /tmp/sc-proof.3g7dHCyJ/standin.py proof-a`: exit 0, "Added stdio MCP server proof-a ... to user config", "File modified: /tmp/sc-proof.3g7dHCyJ/config/.claude.json".
+3. Stored entry of `proof-a` in `config/.claude.json`, read right after that add:
+   `{"args": ["/tmp/sc-proof.3g7dHCyJ/standin.py", "proof-a"], "command": "<python>", "env": {"SC_PROOF_VALUE": "${SC_PROOF_VALUE}"}, "type": "stdio"}`.
+   The stored value is exactly the text `${SC_PROOF_VALUE}`.
+4. With the variable exported: `claude mcp add --scope user proof-b -- <python> /tmp/sc-proof.3g7dHCyJ/standin.py proof-b`: exit 0. Stored entry: the same command and arguments with `"env": {}` and `"type": "stdio"`.
+5. First try of the server list, working folder not trusted, files `proof-a` and `proof-b` deleted before each run:
+   - variable exported, `claude mcp list`: exit 0; both servers shown as "Not checked (folder not trusted; run `claude` here)"; neither file was written, so no server was started.
+   - variable unset, `env -u SC_PROOF_VALUE claude mcp list`: exit 0; the same two "Not checked" lines; neither file was written; the output also held "[Warning] [proof-a] mcpServers.proof-a: Missing environment variables: SC_PROOF_VALUE".
+6. `claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse`, first call: exit 0, standard output "Added SSE MCP server proof-sse with URL: http://localhost:9400/sse to user config", error output empty.
+   Stored entry: `"proof-sse": {"type": "sse", "url": "http://localhost:9400/sse"}` (two keys, `type` and `url`, at top level under `mcpServers`).
+7. The same command, second call: exit code 1; standard output empty; error output `MCP server proof-sse already exists in user config`. The stored entry was unchanged.
+8. Trust field set by hand, in the scratch config file only: `projects["/tmp/sc-proof.3g7dHCyJ/work"].hasTrustDialogAccepted = true` in `/tmp/sc-proof.3g7dHCyJ/config/.claude.json` (the file had no project entry before). A real user gets this field by accepting the folder once when Claude Code asks. The two runs of step 9 were started with `/tmp/sc-proof.3g7dHCyJ/work` as the working folder.
+9. Second try of the server list, files `proof-a` and `proof-b` deleted before each run:
+   - variable exported, `claude mcp list`: exit 0; `proof-a` and `proof-b` shown as "Connected" (`proof-sse` as "Failed to connect", nothing listens on that address). `proof-a` wrote `made-up-proof-value`; `proof-b` wrote `made-up-proof-value`.
+   - variable unset, `env -u SC_PROOF_VALUE claude mcp list`: exit 0; `proof-a` and `proof-b` shown as "Connected"; the output held "[Warning] [proof-a] mcpServers.proof-a: Missing environment variables: SC_PROOF_VALUE". `proof-a` wrote the literal text `${SC_PROOF_VALUE}`; `proof-b` wrote `unset`, so `proof-b` was started with the variable unset.
+10. Stored entry of `proof-a` read again after the runs: unchanged, `"env": {"SC_PROOF_VALUE": "${SC_PROOF_VALUE}"}`.
+
+## Reading of the result
+
+The success rule of the plan is met: the stored value of `proof-a` read right after its add is exactly `${SC_PROOF_VALUE}`, `proof-a` wrote `made-up-proof-value` in the run with the variable set, and `proof-b` was started in the run with the variable unset.
+
+- A server started by Claude Code also inherits the caller's environment (`proof-b`, which has no environment pair, saw the value in the run with the variable set). In the two runs of `proof-a`, the server received the literal text `${SC_PROOF_VALUE}` with the variable unset and the value with it set. That fits Claude Code replacing the reference. The runs do not rule out that an inherited variable of the same name simply wins over the stored pair when it is set; the server gets the value in either case.
+- With the variable unset Claude Code still starts the server, hands it the literal text `${SC_PROOF_VALUE}` as the value, and prints a "Missing environment variables" warning in the server list.
+- Proven only for a server in the user's settings (`--scope user`), with the server list as the command that starts servers, on version 2.1.358. Not checked: `--scope local`, `--scope project`, and a normal signed-in session.
+
+## Facts for Task 2
+
+- Stored form of an SSE entry in the user's settings: `{"type": "sse", "url": "<address>"}`.
+- A second add of an existing name: exit code 1, the text `MCP server <name> already exists in user config` on the error output, nothing on standard output.
+
+## Disclosure
+
+The coordinator's first answer said: "if the list call starts no server, stop the proof there, write proof: not run with the reason, and ask me". The first script ran steps 1 to 7 in one go, so the two approved `proof-sse` adds (steps 6 and 7) ran after the list call that started no server (step 5), instead of the run stopping before them. They changed only the scratch config file. The executor then stopped, told the coordinator, and ran steps 8 to 10 after the coordinator's second answer.
+
+## Real home check
+
+After step 7 and again after step 10, `/home/coder/.claude.json` and `/home/coder/.claude/settings.json` were searched for `proof-a`, `proof-b` and `proof-sse`: 0 lines in each, both times. `/home/coder/.claude/settings.local.json` and `/home/coder/.claude/.claude.json` did not exist. Every call of the real program ran with `HOME` and `CLAUDE_CONFIG_DIR` inside the scratch folder, and the file its output named as modified was `/tmp/sc-proof.3g7dHCyJ/config/.claude.json`. No wider search of the disk was made.
+
+`git status --porcelain --untracked-files=no`, run at 2026-12-26T12:20:10Z, printed no line: no tracked file of the repository is changed. `git status --porcelain -- .dev/issues/1766` printed `?? .dev/issues/1766/`: that folder is untracked and holds the two proof scripts.
+
+## Where the files are (read from disk at 2026-12-26T12:20:10Z)
+
+Files of the proof:
+- The stand-in server, the settings, the two server output files, the last captured output of the program (`out.txt`, `err.txt`) and the two run logs are in the scratch folder `/tmp/sc-proof.3g7dHCyJ`.
+- The two scripts were first written outside the scratch folder and `./artifacts/`, as `.dev/issues/1766/worker-spec/part05-proof.sh` and `.dev/issues/1766/worker-spec/part05-proof2.sh`. They are still there. Exact copies are in `./artifacts/`.
+- The two run logs were first written outside both places, as `/tmp/sc-proof-run.log` and `/tmp/sc-proof-run2.log`. They were copied into `./artifacts/` and moved into the scratch folder; neither log is at its first path now.
+
+Files of the review of this task, not written by the proof:
+- The executor's script `.dev/issues/1766/worker-spec/part05_review_prompt.py` writes a full copy of each review prompt to `/tmp/sc-part05-prompt-T1-<attempt>-<round>.md`. These files of the executor remain under `/tmp`: `/tmp/sc-part05-prompt-T1-1-1.md` and `/tmp/sc-part05-prompt-T1-2-1.md`. Each later review of this task, including the review of this record, adds one more file with that name pattern.
+- Copies of the two adviser answers of the retry step, `adv-a.txt` and `adv-b.txt`, were put into the scratch folder by the executor.
+- Raw copies of saved review files are in `.dev/evidence/TASK-WF-part05Source-20261226-113658/`, which git ignores. Later reviews may add files there.
+- The executor's other helper scripts for this run are in `.dev/issues/1766/worker-spec/`.
+
+This list holds the files the executor knows of. It is not the result of a search of the disk.
+
+## Where the raw output is
+
+Scripts: `./artifacts/t1-proof-step1.sh` (steps 1 to 7) and `./artifacts/t1-proof-step2.sh` (steps 8 to 10). Their logs: `./artifacts/t1-proof-step1.log` and `./artifacts/t1-proof-step2.log`.
