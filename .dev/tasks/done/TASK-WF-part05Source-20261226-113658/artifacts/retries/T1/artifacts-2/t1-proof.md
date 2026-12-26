proof: succeeded

# Task 1 proof record (issue 1766, part 05)

Run on 2026-12-26 between 11:54 and 12:02 UTC by the executor, on the coordinator's answers of 11:49Z ("Your question on the proof: option A. You run the Task 1 proof and the Task 4 by-hand list call yourself.") and 12:01Z ("Option A. Mark only the scratch working folder as trusted inside the scratch config file and run the list call again twice (variable set, variable unset).").

## Setting

- Claude Code version (`claude --version`): `2.1.358 (Claude Code)`
- Scratch folder from `mktemp -d`: `/tmp/sc-proof.3g7dHCyJ`, holding `home`, `config`, `work` and the stand-in server `standin.py`.
- Every command that started the real program ran as `env HOME=/tmp/sc-proof.3g7dHCyJ/home CLAUDE_CONFIG_DIR=/tmp/sc-proof.3g7dHCyJ/config <command>`. That prefix is left out below.
- The only value used is the made-up one, `made-up-proof-value`. Nothing was installed and no signed-in session was used.
- `<python>` below is `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3`, the first `python3` on the search path.
- The stand-in server writes the value it sees for `SC_PROOF_VALUE`, or the word `unset`, to a file in the scratch folder named after its first argument, then answers the opening handshake on standard input so that the caller counts it as started.

## Commands and results, in the order they ran

1. `claude --version`: exit 0, `2.1.358 (Claude Code)`.
2. With `SC_PROOF_VALUE=made-up-proof-value` exported: `claude mcp add --scope user proof-a -e 'SC_PROOF_VALUE=${SC_PROOF_VALUE}' -- <python> /tmp/sc-proof.3g7dHCyJ/standin.py proof-a`: exit 0, "Added stdio MCP server proof-a ... to user config", "File modified: /tmp/sc-proof.3g7dHCyJ/config/.claude.json".
3. Stored entry of `proof-a` in `config/.claude.json`, read right after that add:
   `{"args": ["/tmp/sc-proof.3g7dHCyJ/standin.py", "proof-a"], "command": "<python>", "env": {"SC_PROOF_VALUE": "${SC_PROOF_VALUE}"}, "type": "stdio"}`.
   The stored value is exactly the text `${SC_PROOF_VALUE}`.
4. With the variable exported: `claude mcp add --scope user proof-b -- <python> /tmp/sc-proof.3g7dHCyJ/standin.py proof-b`: exit 0. Stored entry: the same command and arguments with `"env": {}` and `"type": "stdio"`.
5. First try of the server list, working folder not trusted, files `proof-a` and `proof-b` deleted before each run:
   - variable exported, `claude mcp list`: exit 0; both servers shown as "Not checked (folder not trusted; run `claude` here)"; neither file was written, so no server was started.
   - variable unset, `env -u SC_PROOF_VALUE claude mcp list`: exit 0; the same two "Not checked" lines; neither file was written; the output also held "[Warning] [proof-a] mcpServers.proof-a: Missing environment variables: SC_PROOF_VALUE".
6. `claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse`, first call: exit 0, standard output "Added SSE MCP server proof-sse with URL: http://localhost:9400/sse to user config", error output empty.
   Stored entry: `"proof-sse": {"type": "sse", "url": "http://localhost:9400/sse"}` (two keys, `type` and `url`, at top level under `mcpServers`).
7. The same command, second call: exit code 1; standard output empty; error output `MCP server proof-sse already exists in user config`. The stored entry was unchanged.
8. Trust field set by hand, in the scratch config file only: `projects["/tmp/sc-proof.3g7dHCyJ/work"].hasTrustDialogAccepted = true` in `/tmp/sc-proof.3g7dHCyJ/config/.claude.json` (the file had no project entry before). A real user gets this field by accepting the folder once when Claude Code asks. The two runs of step 9 were started with `/tmp/sc-proof.3g7dHCyJ/work` as the working folder.
9. Second try of the server list, files `proof-a` and `proof-b` deleted before each run:
   - variable exported, `claude mcp list`: exit 0; `proof-a` and `proof-b` shown as "Connected" (`proof-sse` as "Failed to connect", nothing listens on that address). `proof-a` wrote `made-up-proof-value`; `proof-b` wrote `made-up-proof-value`.
   - variable unset, `env -u SC_PROOF_VALUE claude mcp list`: exit 0; `proof-a` and `proof-b` shown as "Connected"; the output held "[Warning] [proof-a] mcpServers.proof-a: Missing environment variables: SC_PROOF_VALUE". `proof-a` wrote the literal text `${SC_PROOF_VALUE}`; `proof-b` wrote `unset`, so `proof-b` was started with the variable unset.
10. Stored entry of `proof-a` read again after the runs: unchanged, `"env": {"SC_PROOF_VALUE": "${SC_PROOF_VALUE}"}`.

## Reading of the result

The success rule of the plan is met: the stored value of `proof-a` read right after its add is exactly `${SC_PROOF_VALUE}`, `proof-a` wrote `made-up-proof-value` in the run with the variable set, and `proof-b` was started in the run with the variable unset.

- A server started by Claude Code also inherits the caller's environment (`proof-b`, which has no environment pair, saw the value in the run with the variable set). What shows the expansion is the pair of runs of `proof-a`: its stored pair is applied to the server (with the variable unset it received the literal text `${SC_PROOF_VALUE}`), and with the variable set that text was replaced by the value.
- With the variable unset Claude Code still starts the server, hands it the literal text `${SC_PROOF_VALUE}` as the value, and prints a "Missing environment variables" warning in the server list.
- Proven only for a server in the user's settings (`--scope user`), with the server list as the command that starts servers, on version 2.1.358. Not checked: `--scope local`, `--scope project`, and a normal signed-in session.

## Facts for Task 2

- Stored form of an SSE entry in the user's settings: `{"type": "sse", "url": "<address>"}`.
- A second add of an existing name: exit code 1, the text `MCP server <name> already exists in user config` on the error output, nothing on standard output.

## Disclosure

The coordinator's first answer said: "if the list call starts no server, stop the proof there, write proof: not run with the reason, and ask me". The first script ran steps 1 to 7 in one go, so the two approved `proof-sse` adds (steps 6 and 7) ran after the list call that started no server (step 5), instead of the run stopping before them. They changed only the scratch config file. The executor then stopped, told the coordinator, and ran steps 8 to 10 after the coordinator's second answer.

## Real home check

After step 7 and again after step 9, the files `/home/coder/.claude.json` and `/home/coder/.claude/settings.json` were searched for `proof-a`, `proof-b` and `proof-sse`: 0 lines in each, both times. `/home/coder/.claude/settings.local.json` and `/home/coder/.claude/.claude.json` do not exist. The session has no `CLAUDE_CONFIG_DIR` of its own. The real program wrote only inside the scratch folder. The executor's own files of this task are in three places: this package's `./artifacts/`, the scratch folder, and the two proof scripts, which were first written in the worker's report folder `.dev/issues/1766/worker-spec/` (never staged) and are copied into `./artifacts/`. The two run logs were first written as `/tmp/sc-proof-run.log` and `/tmp/sc-proof-run2.log`; they were then copied into `./artifacts/` and moved into the scratch folder, so nothing of this task is left elsewhere under `/tmp`.

## Where the raw output is

Scripts: `./artifacts/t1-proof-step1.sh` (steps 1 to 7) and `./artifacts/t1-proof-step2.sh` (steps 8 to 10). Their logs: `./artifacts/t1-proof-step1.log` and `./artifacts/t1-proof-step2.log`.
