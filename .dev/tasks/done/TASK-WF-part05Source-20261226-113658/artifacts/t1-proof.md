proof: succeeded

# Task 1 proof record (issue 1766, part 05)

The proof was run by the script `./artifacts/t1-proof-run.sh`, whose output is the log `./artifacts/t1-proof-run.log`. The log gives the start as 2026-12-26T12:56:03Z and the end as 2026-12-26T12:56:06Z.

The run was started on the coordinator's answer of 12:55Z, 2026-12-26: "Go: export HOME and CLAUDE_CONFIG_DIR right after the scratch folder is made so they hold for every command, change nothing else in the script, and run it once in a new scratch folder under the same conditions as before (made-up value, nothing installed, script and log in the package artifacts folder, stop on exit 3 or on any write outside the scratch folder)." The executor ran it once as `bash <absolute path of ./artifacts/t1-proof-run.sh>` with no redirect; the shell reported exit code 0 (seen by the executor, not written in the log).

## Setting

- Claude Code version (log, `claude --version`): `2.1.358 (Claude Code)`
- Scratch folder from `mktemp -d` (log): `/tmp/sc-proof.vFG1kf96`. The script makes the folders `home`, `config`, `work` and `tmp` in it (script line 8). The working folder was `/tmp/sc-proof.vFG1kf96/work` (log).
- Every start of the real program ran behind this prefix (log), which is left out below: `timeout 90 env -u XDG_CONFIG_HOME -u XDG_CACHE_HOME -u XDG_DATA_HOME -u XDG_STATE_HOME -u CLAUDE_CODE_TMPDIR HOME=/tmp/sc-proof.vFG1kf96/home CLAUDE_CONFIG_DIR=/tmp/sc-proof.vFG1kf96/config`.
- Right after it makes those folders the script exports `HOME` as the `home` folder and `CLAUDE_CONFIG_DIR` as the `config` folder of the scratch folder (script line 9; read from the script, the log does not print it). Every command of the script after line 9 runs with both set. The two commands before it, `mktemp -d` (line 7) and `mkdir` (line 8), make the folders that the two variables point at.
- The script sets `TMPDIR` to the `tmp` folder of the scratch folder (script line 10; the log does not print it).
- The only value the script uses for the variable is the made-up one, `made-up-proof-value`. The script holds no install command.
- `<python>` below is `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3` (log).
- The stand-in server (written by the script into the scratch folder as `standin.py`) writes the value it sees for `SC_PROOF_VALUE`, or the word `unset`, to a file in the scratch folder named after its first argument, then answers the opening handshake on standard input so that the caller counts it as started.

## Commands and results, in the order they ran (from the log)

1. `claude --version`: exit 0, `2.1.358 (Claude Code)`.
2. With `SC_PROOF_VALUE=made-up-proof-value` exported: `claude mcp add --scope user proof-a -e 'SC_PROOF_VALUE=${SC_PROOF_VALUE}' -- <python> /tmp/sc-proof.vFG1kf96/standin.py proof-a`: exit 0, "Added stdio MCP server proof-a ... to user config", "File modified: /tmp/sc-proof.vFG1kf96/config/.claude.json".
3. Stored entry of `proof-a` in `config/.claude.json`, read right after that add:
   `{"args": ["/tmp/sc-proof.vFG1kf96/standin.py", "proof-a"], "command": "<python>", "env": {"SC_PROOF_VALUE": "${SC_PROOF_VALUE}"}, "type": "stdio"}`.
   The stored value is exactly the text `${SC_PROOF_VALUE}`.
4. With the variable exported: `claude mcp add --scope user proof-b -- <python> /tmp/sc-proof.vFG1kf96/standin.py proof-b`: exit 0. Stored entry: the same command and arguments with `"env": {}` and `"type": "stdio"`.
5. Trust field set by hand, in the scratch config file only: `projects['/tmp/sc-proof.vFG1kf96/work'].hasTrustDialogAccepted = true`.
6. Files `proof-a` and `proof-b` deleted; variable exported; `claude mcp list`: exit 0; `proof-a` and `proof-b` both shown as "Connected". `proof-a` wrote `made-up-proof-value`; `proof-b` wrote `made-up-proof-value`.
7. Files `proof-a` and `proof-b` deleted; variable unset; `claude mcp list`: exit 0; both shown as "Connected"; the output held "[Warning] [proof-a] mcpServers.proof-a: Missing environment variables: SC_PROOF_VALUE". `proof-a` wrote the literal text `${SC_PROOF_VALUE}`; `proof-b` wrote `unset`, so `proof-b` was started with the variable unset.
8. Stored entries read again after both list calls: `proof-a` still holds `"env": {"SC_PROOF_VALUE": "${SC_PROOF_VALUE}"}`.
9. `claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse`, first call: exit 0; standard output "Added SSE MCP server proof-sse with URL: http://localhost:9400/sse to user config" and "File modified: /tmp/sc-proof.vFG1kf96/config/.claude.json"; error output empty.
   Stored entry: `"proof-sse": {"type": "sse", "url": "http://localhost:9400/sse"}` (two keys, `type` and `url`, at top level under `mcpServers`).
10. The same command, second call: exit code 1; standard output empty; error output `MCP server proof-sse already exists in user config`. The stored entries printed after it are the same as after the first call.

## Reading of the result

The success rule of the plan is met: the stored value of `proof-a` read right after its add is exactly `${SC_PROOF_VALUE}`, `proof-a` wrote `made-up-proof-value` in the run with the variable set, and `proof-b` was started in the run with the variable unset.

- A server started by Claude Code also inherits the caller's environment (`proof-b`, which has no environment pair, saw the value in the run with the variable set). In the two runs of `proof-a`, the server received the literal text `${SC_PROOF_VALUE}` with the variable unset and the value with it set. That fits Claude Code replacing the reference. The runs do not rule out that an inherited variable of the same name simply wins over the stored pair when it is set; the server gets the value in either case.
- With the variable unset Claude Code still starts the server, hands it the literal text `${SC_PROOF_VALUE}` as the value, and prints a "Missing environment variables" warning in the server list.
- Proven only for a server in the user's settings (`--scope user`), with the server list as the command that starts servers, on version 2.1.358. Not checked: `--scope local`, `--scope project`, and a normal signed-in session.

## Facts for Task 2 (from steps 9 and 10)

- Stored form of an SSE entry in the user's settings: `{"type": "sse", "url": "<address>"}`.
- A second add of an existing name: exit code 1, the text `MCP server <name> already exists in user config` on the error output, nothing on standard output.

## Where the run wrote

- The script and its log are in `./artifacts/`. The script opens the log itself (script line 12).
- The log ends with a list of every file in the scratch folder: `standin.py`, `proof-a`, `proof-b`, `out.txt`, `err.txt`, `git-before.txt`, `git-after.txt`, `tmp-before.txt`, `tmp-after.txt`, `config/.claude.json`, one backup file under `config/backups/`, and four log files of the real program under `home/.cache/claude-cli-nodejs/`.
- Real settings files, searched by the script for `proof-a`, `proof-b` and `proof-sse` after the last command (log): `/home/coder/.claude.json` 0 matching lines, `/home/coder/.claude/settings.json` 0 matching lines; `/home/coder/.claude/settings.local.json` and `/home/coder/.claude/.claude.json`: no such file.
- Repository (log): the script compared `git status --porcelain --untracked-files=all` taken before its first command and after its last: "same before and after". The comparison is by name, so it would not show a change inside a file that was already untracked. `git status --porcelain --untracked-files=no` inside the script printed no line.
- By hand, after the script, at 2026-12-26T12:59:41Z (not in the log), with `HOME=/tmp/sc-proof.vFG1kf96/home` and `CLAUDE_CONFIG_DIR=/tmp/sc-proof.vFG1kf96/config` set on the command: `GIT_OPTIONAL_LOCKS=0 git status --porcelain --untracked-files=no` printed no line, exit code 0. The same command had been run by hand at 2026-12-26T12:56:31Z in the executor's own shell, with the normal `HOME`, and also printed no line (not in the log).
- Top-level names in `/tmp`, compared before and after (log): "same before and after".
- No wider search of the disk was made.

## Earlier runs

This section is the executor's account and is not taken from the log of this run. Two earlier runs of the proof on the same day were replaced. The run before this one (scratch folder `/tmp/sc-proof.lI0RvrZy`, 12:34:21Z to 12:34:23Z) used this script without line 9, so only the starts of the real program had the scratch `HOME` and `CLAUDE_CONFIG_DIR`; its log is kept as `./artifacts/retries/T1/artifacts-4/t1-proof-run.log`. The first run (scratch folder `/tmp/sc-proof.3g7dHCyJ`) was replaced because its two scripts were first written outside the scratch folder and `./artifacts/`, in `.dev/issues/1766/worker-spec/` (they are still there), and its two logs were first written directly under `/tmp`. One fact is known only from that first run: before the trust field of step 5 was set, its server list showed both servers as "Not checked (folder not trusted; run `claude` here)" and started neither. This run did not repeat that try.
