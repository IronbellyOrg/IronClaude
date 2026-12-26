argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1766 diff --no-renames --patch-with-stat b08226fb8750ebcb7cd5ad15f20531e9d8264920 a9e27997ffba296c7c9bfd6012f03e0733974262 -- ':(literal).dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof.md' ':(literal).dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-run.sh' ':(literal).dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-run.log'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=435 of=435 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/attempt-4-20261226T124726Z-d8758f97.log sha256=d8758f9728f339236e5ff97aeced900dae1eace1d319568dae674de5443dcc0c bytes=23698 lines=435 redactions=0
@@ raw 1-435 sha256=d8758f9728f339236e5ff97aeced900dae1eace1d319568dae674de5443dcc0c
 .../artifacts/t1-proof-run.log                     | 228 +++++++++++++++++++++
 .../artifacts/t1-proof-run.sh                      | 124 +++++++++++
 .../artifacts/t1-proof.md                          |  60 ++++++
 3 files changed, 412 insertions(+)

diff --git a/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-run.log b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-run.log
new file mode 100644
index 000000000..a30c2c30e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-run.log
@@ -0,0 +1,228 @@
+start: 2026-12-26T12:34:21Z
+scratch: /tmp/sc-proof.lI0RvrZy
+python: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3
+working folder: /tmp/sc-proof.lI0RvrZy/work
+prefix: timeout 90 env -u XDG_CONFIG_HOME -u XDG_CACHE_HOME -u XDG_DATA_HOME -u XDG_STATE_HOME -u CLAUDE_CODE_TMPDIR HOME=/tmp/sc-proof.lI0RvrZy/home CLAUDE_CONFIG_DIR=/tmp/sc-proof.lI0RvrZy/config
+=== version
+cmd: claude --version
+exit: 0
+--- stdout
+2.1.358 (Claude Code)
+
+--- stderr
+
+=== add proof-a (variable exported)
+cmd: claude mcp add --scope user proof-a -e SC_PROOF_VALUE=${SC_PROOF_VALUE} -- /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.lI0RvrZy/standin.py proof-a
+exit: 0
+--- stdout
+Added stdio MCP server proof-a with command: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.lI0RvrZy/standin.py proof-a to user config
+File modified: /tmp/sc-proof.lI0RvrZy/config/.claude.json
+
+--- stderr
+
+=== stored entries (right after the add of proof-a)
+{
+ "proof-a": {
+  "args": [
+   "/tmp/sc-proof.lI0RvrZy/standin.py",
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
+cmd: claude mcp add --scope user proof-b -- /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.lI0RvrZy/standin.py proof-b
+exit: 0
+--- stdout
+Added stdio MCP server proof-b with command: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.lI0RvrZy/standin.py proof-b to user config
+File modified: /tmp/sc-proof.lI0RvrZy/config/.claude.json
+
+--- stderr
+
+=== stored entries (after the add of proof-b)
+{
+ "proof-a": {
+  "args": [
+   "/tmp/sc-proof.lI0RvrZy/standin.py",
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
+   "/tmp/sc-proof.lI0RvrZy/standin.py",
+   "proof-b"
+  ],
+  "command": "/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3",
+  "env": {},
+  "type": "stdio"
+ }
+}
+=== trust field set by hand, scratch config file only
+projects['/tmp/sc-proof.lI0RvrZy/work'].hasTrustDialogAccepted = true
+=== server list, variable exported
+cmd: claude mcp list
+exit: 0
+--- stdout
+Checking MCP server health…
+
+proof-a: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.lI0RvrZy/standin.py proof-a - ✔ Connected
+proof-b: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.lI0RvrZy/standin.py proof-b - ✔ Connected
+
+--- stderr
+
+proof-a wrote: made-up-proof-value
+proof-b wrote: made-up-proof-value
+=== server list, variable unset
+cmd: claude mcp list
+exit: 0
+--- stdout
+Checking MCP server health…
+
+proof-a: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.lI0RvrZy/standin.py proof-a - ✔ Connected
+proof-b: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3 /tmp/sc-proof.lI0RvrZy/standin.py proof-b - ✔ Connected
+
+MCP config diagnostics ⚠
+
+For help configuring MCP servers, see: ]8;id=c415zw;https://code.claude.com/docs/en/mcphttps://code.claude.com/docs/en/mcp]8;;
+
+[Has warnings] User config (available in all your projects)
+Location: /tmp/sc-proof.lI0RvrZy/config/.claude.json
+ └ [Warning] [proof-a] mcpServers.proof-a: Missing environment variables: SC_PROOF_VALUE
+
+
+--- stderr
+
+proof-a wrote: ${SC_PROOF_VALUE}
+proof-b wrote: unset
+=== stored entries (after both list calls)
+{
+ "proof-a": {
+  "args": [
+   "/tmp/sc-proof.lI0RvrZy/standin.py",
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
+   "/tmp/sc-proof.lI0RvrZy/standin.py",
+   "proof-b"
+  ],
+  "command": "/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3",
+  "env": {},
+  "type": "stdio"
+ }
+}
+=== add proof-sse, first call
+cmd: claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse
+exit: 0
+--- stdout
+Added SSE MCP server proof-sse with URL: http://localhost:9400/sse to user config
+File modified: /tmp/sc-proof.lI0RvrZy/config/.claude.json
+
+--- stderr
+
+=== stored entries (after the first add of proof-sse)
+{
+ "proof-a": {
+  "args": [
+   "/tmp/sc-proof.lI0RvrZy/standin.py",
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
+   "/tmp/sc-proof.lI0RvrZy/standin.py",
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
+   "/tmp/sc-proof.lI0RvrZy/standin.py",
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
+   "/tmp/sc-proof.lI0RvrZy/standin.py",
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
+=== real settings files searched for proof-a, proof-b, proof-sse
+/home/coder/.claude.json: matching lines: 0
+/home/coder/.claude/settings.json: matching lines: 0
+/home/coder/.claude/settings.local.json: no such file
+/home/coder/.claude/.claude.json: no such file
+=== before and after: git status with untracked files (names only)
+same before and after
+=== tracked files changed (git status without untracked files)
+(end of list)
+=== before and after: top-level names in /tmp
+128a129
+> cmp1666.py
+=== every file in the scratch folder
+/tmp/sc-proof.lI0RvrZy/config/.claude.json
+/tmp/sc-proof.lI0RvrZy/config/backups/.claude.json.backup.1798288462174
+/tmp/sc-proof.lI0RvrZy/err.txt
+/tmp/sc-proof.lI0RvrZy/git-after.txt
+/tmp/sc-proof.lI0RvrZy/git-before.txt
+/tmp/sc-proof.lI0RvrZy/home/.cache/claude-cli-nodejs/-tmp-sc-proof-lI0RvrZy-work/mcp-logs-proof-a/2026-12-26T12-34-22-717Z.jsonl
+/tmp/sc-proof.lI0RvrZy/home/.cache/claude-cli-nodejs/-tmp-sc-proof-lI0RvrZy-work/mcp-logs-proof-a/2026-12-26T12-34-23-025Z.jsonl
+/tmp/sc-proof.lI0RvrZy/home/.cache/claude-cli-nodejs/-tmp-sc-proof-lI0RvrZy-work/mcp-logs-proof-b/2026-12-26T12-34-22-717Z.jsonl
+/tmp/sc-proof.lI0RvrZy/home/.cache/claude-cli-nodejs/-tmp-sc-proof-lI0RvrZy-work/mcp-logs-proof-b/2026-12-26T12-34-23-025Z.jsonl
+/tmp/sc-proof.lI0RvrZy/out.txt
+/tmp/sc-proof.lI0RvrZy/proof-a
+/tmp/sc-proof.lI0RvrZy/proof-b
+/tmp/sc-proof.lI0RvrZy/standin.py
+/tmp/sc-proof.lI0RvrZy/tmp-after.txt
+/tmp/sc-proof.lI0RvrZy/tmp-before.txt
+end: 2026-12-26T12:34:23Z
diff --git a/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-run.sh b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-run.sh
new file mode 100644
index 000000000..b293f5aee
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-run.sh
@@ -0,0 +1,124 @@
+#!/usr/bin/env bash
+# Task 1 proof (issue 1766, part 05), second run. Writes only to one mktemp folder and to this package's artifacts folder.
+# Run as: bash <absolute path of this file>   (no redirect; the script opens its own log)
+set -u -o pipefail; umask 077
+ROOT=/home/coder/workspaces/worktrees/IronClaude/issue-1766
+A="$ROOT/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts"
+S=$(mktemp -d /tmp/sc-proof.XXXXXXXX) || exit 1
+mkdir "$S/home" "$S/config" "$S/work" "$S/tmp" || exit 1
+export TMPDIR="$S/tmp"
+export PYTHONDONTWRITEBYTECODE=1
+exec >"$A/t1-proof-run.log" 2>&1
+cd "$S/work" || exit 1
+unset SC_PROOF_VALUE
+PY=$(command -v python3)
+WORK=$(pwd -P)
+# every start of the real program goes through this prefix
+P=(timeout 90 env -u XDG_CONFIG_HOME -u XDG_CACHE_HOME -u XDG_DATA_HOME -u XDG_STATE_HOME -u CLAUDE_CODE_TMPDIR "HOME=$S/home" "CLAUDE_CONFIG_DIR=$S/config")
+
+echo "start: $(date -u +%FT%TZ)"
+echo "scratch: $S"
+echo "python: $PY"
+echo "working folder: $WORK"
+echo "prefix: ${P[*]}"
+
+GIT_OPTIONAL_LOCKS=0 git -C "$ROOT" status --porcelain --untracked-files=all >"$S/git-before.txt"
+ls -A /tmp | sort >"$S/tmp-before.txt"
+
+cat >"$S/standin.py" <<'EOF'
+import json, os, sys
+name = sys.argv[1]
+here = os.path.dirname(os.path.abspath(__file__))
+with open(os.path.join(here, name), "w") as fh:
+    fh.write(os.environ.get("SC_PROOF_VALUE", "unset"))
+# answer the opening handshake so that the caller counts this as started
+for line in sys.stdin:
+    try:
+        msg = json.loads(line)
+    except ValueError:
+        continue
+    if "id" not in msg:
+        continue
+    result = {}
+    if msg.get("method") == "initialize":
+        result = {"protocolVersion": msg.get("params", {}).get("protocolVersion", "2025-06-18"),
+                  "capabilities": {}, "serverInfo": {"name": name, "version": "0"}}
+    sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": msg["id"], "result": result}) + "\n")
+    sys.stdout.flush()
+EOF
+
+run() {
+  echo "=== $1"; shift
+  echo "cmd: $*"
+  "${P[@]}" "$@" >"$S/out.txt" 2>"$S/err.txt"; echo "exit: $?"
+  echo "--- stdout"; head -c 4000 "$S/out.txt"; echo
+  echo "--- stderr"; head -c 4000 "$S/err.txt"; echo
+}
+entries() {
+  echo "=== stored entries ($1)"
+  "$PY" -c 'import json,sys; print(json.dumps(json.load(open(sys.argv[1])).get("mcpServers"), indent=1, sort_keys=True))' "$S/config/.claude.json"
+}
+wrote() {
+  local n
+  for n in proof-a proof-b; do
+    if [ -e "$S/$n" ]; then echo "$n wrote: $(cat "$S/$n")"; else echo "$n: no file (not started)"; fi
+  done
+}
+
+run "version" claude --version
+
+export SC_PROOF_VALUE=made-up-proof-value
+run "add proof-a (variable exported)" claude mcp add --scope user proof-a -e 'SC_PROOF_VALUE=${SC_PROOF_VALUE}' -- "$PY" "$S/standin.py" proof-a
+entries "right after the add of proof-a"
+run "add proof-b (variable exported)" claude mcp add --scope user proof-b -- "$PY" "$S/standin.py" proof-b
+entries "after the add of proof-b"
+
+echo "=== trust field set by hand, scratch config file only"
+"$PY" - "$S/config/.claude.json" "$WORK" <<'EOF'
+import json, sys
+path, folder = sys.argv[1:3]
+with open(path) as fh:
+    data = json.load(fh)
+data.setdefault("projects", {}).setdefault(folder, {})["hasTrustDialogAccepted"] = True
+with open(path, "w") as fh:
+    json.dump(data, fh, indent=2)
+print("projects[%r].hasTrustDialogAccepted = true" % folder)
+EOF
+
+rm -f "$S/proof-a" "$S/proof-b"
+run "server list, variable exported" claude mcp list
+wrote
+if [ ! -e "$S/proof-a" ] && [ ! -e "$S/proof-b" ]; then
+  echo "STOP: the list call started no server; no proof-sse command was run"
+  echo "end: $(date -u +%FT%TZ)"
+  exit 3
+fi
+
+rm -f "$S/proof-a" "$S/proof-b"
+unset SC_PROOF_VALUE
+run "server list, variable unset" claude mcp list
+wrote
+entries "after both list calls"
+
+run "add proof-sse, first call" claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse
+entries "after the first add of proof-sse"
+run "add proof-sse, second call" claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse
+entries "after the second add of proof-sse"
+
+echo "=== real settings files searched for proof-a, proof-b, proof-sse"
+for f in /home/coder/.claude.json /home/coder/.claude/settings.json /home/coder/.claude/settings.local.json /home/coder/.claude/.claude.json; do
+  if [ -f "$f" ]; then echo "$f: matching lines: $(grep -c -e proof-a -e proof-b -e proof-sse "$f")"; else echo "$f: no such file"; fi
+done
+
+echo "=== before and after: git status with untracked files (names only)"
+GIT_OPTIONAL_LOCKS=0 git -C "$ROOT" status --porcelain --untracked-files=all >"$S/git-after.txt"
+if cmp -s "$S/git-before.txt" "$S/git-after.txt"; then echo "same before and after"; else diff "$S/git-before.txt" "$S/git-after.txt"; fi
+echo "=== tracked files changed (git status without untracked files)"
+GIT_OPTIONAL_LOCKS=0 git -C "$ROOT" status --porcelain --untracked-files=no
+echo "(end of list)"
+echo "=== before and after: top-level names in /tmp"
+ls -A /tmp | sort >"$S/tmp-after.txt"
+if cmp -s "$S/tmp-before.txt" "$S/tmp-after.txt"; then echo "same before and after"; else diff "$S/tmp-before.txt" "$S/tmp-after.txt"; fi
+echo "=== every file in the scratch folder"
+find "$S" -type f | sort
+echo "end: $(date -u +%FT%TZ)"
diff --git a/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof.md b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof.md
new file mode 100644
index 000000000..71e34dbe9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof.md
@@ -0,0 +1,60 @@
+proof: succeeded
+
+# Task 1 proof record (issue 1766, part 05)
+
+This record describes one run of the proof: the script `./artifacts/t1-proof-run.sh`, run once by the executor on 2026-12-26 from 12:34:21 to 12:34:23 UTC (start and end lines of its log, `./artifacts/t1-proof-run.log`). Every result of the proof below is taken from that log. Statements that do not come from that log say where they come from: the note on the earlier run in step 5, the `git status` check run by hand after the script, the executor's look at one file in `/tmp`, and the section "Earlier run".
+
+The run was started on the coordinator's answer of 12:34Z, 2026-12-26: "Issue 1766 part 05, Task 1 second proof run: answer A, run the script once as written". Its conditions: "run exactly this file, unchanged, once; if it exits 3 or any line shows a write outside the scratch folder and the package artifacts folder, stop and send me the log path, no second run without my word. Leave the scratch folder in place until the task review has passed." The script was run as `bash <absolute path of ./artifacts/t1-proof-run.sh>` with no redirect, and it ended with exit code 0.
+
+## Setting
+
+- Claude Code version (`claude --version`): `2.1.358 (Claude Code)`
+- Scratch folder from `mktemp -d`: `/tmp/sc-proof.lI0RvrZy`, holding `home`, `config`, `work`, `tmp` and the stand-in server `standin.py`. The working folder of every command was `/tmp/sc-proof.lI0RvrZy/work`.
+- Every start of the real program ran behind this prefix, which is left out below: `timeout 90 env -u XDG_CONFIG_HOME -u XDG_CACHE_HOME -u XDG_DATA_HOME -u XDG_STATE_HOME -u CLAUDE_CODE_TMPDIR HOME=/tmp/sc-proof.lI0RvrZy/home CLAUDE_CONFIG_DIR=/tmp/sc-proof.lI0RvrZy/config`. `TMPDIR` was `/tmp/sc-proof.lI0RvrZy/tmp` for the whole script.
+- The only value used is the made-up one, `made-up-proof-value`. Nothing was installed and no signed-in session was used.
+- `<python>` below is `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3`.
+- The stand-in server writes the value it sees for `SC_PROOF_VALUE`, or the word `unset`, to a file in the scratch folder named after its first argument, then answers the opening handshake on standard input so that the caller counts it as started.
+
+## Commands and results, in the order they ran
+
+1. `claude --version`: exit 0, `2.1.358 (Claude Code)`.
+2. With `SC_PROOF_VALUE=made-up-proof-value` exported: `claude mcp add --scope user proof-a -e 'SC_PROOF_VALUE=${SC_PROOF_VALUE}' -- <python> /tmp/sc-proof.lI0RvrZy/standin.py proof-a`: exit 0, "Added stdio MCP server proof-a ... to user config", "File modified: /tmp/sc-proof.lI0RvrZy/config/.claude.json".
+3. Stored entry of `proof-a` in `config/.claude.json`, read right after that add:
+   `{"args": ["/tmp/sc-proof.lI0RvrZy/standin.py", "proof-a"], "command": "<python>", "env": {"SC_PROOF_VALUE": "${SC_PROOF_VALUE}"}, "type": "stdio"}`.
+   The stored value is exactly the text `${SC_PROOF_VALUE}`.
+4. With the variable exported: `claude mcp add --scope user proof-b -- <python> /tmp/sc-proof.lI0RvrZy/standin.py proof-b`: exit 0. Stored entry: the same command and arguments with `"env": {}` and `"type": "stdio"`.
+5. Trust field set by hand, in the scratch config file only: `projects['/tmp/sc-proof.lI0RvrZy/work'].hasTrustDialogAccepted = true` in `/tmp/sc-proof.lI0RvrZy/config/.claude.json`. A real user gets this field by accepting the folder once when Claude Code asks. This run did not try the server list without the field. The earlier run did (see "Earlier run" below): before the field was set, its server list showed both servers as "Not checked (folder not trusted; run `claude` here)" and started neither.
+6. Files `proof-a` and `proof-b` deleted; variable exported; `claude mcp list`: exit 0; `proof-a` and `proof-b` both shown as "Connected". `proof-a` wrote `made-up-proof-value`; `proof-b` wrote `made-up-proof-value`. Both servers were started, so the script did not take its stop branch.
+7. Files `proof-a` and `proof-b` deleted; variable unset; `claude mcp list`: exit 0; both shown as "Connected"; the output held "[Warning] [proof-a] mcpServers.proof-a: Missing environment variables: SC_PROOF_VALUE". `proof-a` wrote the literal text `${SC_PROOF_VALUE}`; `proof-b` wrote `unset`, so `proof-b` was started with the variable unset.
+8. Stored entries read again after both list calls: unchanged; `proof-a` still holds `"env": {"SC_PROOF_VALUE": "${SC_PROOF_VALUE}"}`.
+9. `claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse`, first call: exit 0; standard output "Added SSE MCP server proof-sse with URL: http://localhost:9400/sse to user config" and "File modified: /tmp/sc-proof.lI0RvrZy/config/.claude.json"; error output empty.
+   Stored entry: `"proof-sse": {"type": "sse", "url": "http://localhost:9400/sse"}` (two keys, `type` and `url`, at top level under `mcpServers`).
+10. The same command, second call: exit code 1; standard output empty; error output `MCP server proof-sse already exists in user config`. The stored entry was unchanged.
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
+## Where this run wrote
+
+- The script and its log were created directly in `./artifacts/` (`t1-proof-run.sh` by the executor before the run, `t1-proof-run.log` by the script itself).
+- Everything else the script wrote is in the scratch folder. The log lists every file there at the end of the run: `standin.py`, `proof-a`, `proof-b`, `out.txt`, `err.txt`, the four before-and-after lists (`git-before.txt`, `git-after.txt`, `tmp-before.txt`, `tmp-after.txt`), `config/.claude.json` with one backup file under `config/backups/`, and four log files of the real program under `home/.cache/claude-cli-nodejs/`.
+- Real settings files, searched by the script for `proof-a`, `proof-b` and `proof-sse` after the last command: `/home/coder/.claude.json` 0 matching lines, `/home/coder/.claude/settings.json` 0 matching lines; `/home/coder/.claude/settings.local.json` and `/home/coder/.claude/.claude.json` do not exist.
+- Repository: the script compared `git status --porcelain --untracked-files=all` before its first command and after its last: "same before and after". The comparison is by name, so it would not show a change inside a file that was already untracked. `git status --porcelain --untracked-files=no` inside the script printed no line. Run again by hand after the script, at 2026-12-26T12:36:56Z, `GIT_OPTIONAL_LOCKS=0 git status --porcelain --untracked-files=no` printed no line: no tracked file of the repository is changed.
+- Top-level names in `/tmp`, compared before and after: one new name, `cmp1666.py`. The executor looked at it after the run: 501 bytes, created at 12:34:22 UTC, a short Python script that compares two files named `scoring-pass1.json` and `scoring-pass2.json`. The proof script holds no such text and no such file name, and it runs with `umask 077`, so its own files have mode 600 (`standin.py` has 600); `cmp1666.py` has mode 644. Two files of the same naming, `cmp1459.py` and `cmp1459b.py`, have been in `/tmp` since 06:19 UTC. The executor therefore takes it to be a file of another session on this machine. Which process wrote it was not found out.
+- No wider search of the disk was made.
+
+## Earlier run
+
+An earlier run of the proof on the same day (11:54 to 12:02 UTC, scratch folder `/tmp/sc-proof.3g7dHCyJ`) gave the same results. It was replaced by this run because its two scripts were first written outside the scratch folder and `./artifacts/`, in `.dev/issues/1766/worker-spec/` (they are still there), and its two logs were first written directly under `/tmp`. No other result in this record comes from it.
+
+The executor's review tooling is not part of the proof run. It writes a full copy of each review prompt under `/tmp` (`/tmp/sc-part05-prompt-T1-<attempt>-<round>.md`; three such files exist, and the review of this record adds one) and raw copies under `.dev/evidence/`, which git ignores; its helper scripts are in `.dev/issues/1766/worker-spec/`.
