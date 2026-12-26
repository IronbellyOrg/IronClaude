proof: succeeded

# Task 1 proof record (issue 1766, part 05)

This record describes one run of the proof: the script `./artifacts/t1-proof-run.sh`, run once by the executor on 2026-12-26 from 12:34:21 to 12:34:23 UTC (start and end lines of its log, `./artifacts/t1-proof-run.log`). Every result of the proof below is taken from that log. Statements that do not come from that log say where they come from: the note on the earlier run in step 5, the `git status` check run by hand after the script, the executor's look at one file in `/tmp`, and the section "Earlier run".

The run was started on the coordinator's answer of 12:34Z, 2026-12-26: "Issue 1766 part 05, Task 1 second proof run: answer A, run the script once as written". Its conditions: "run exactly this file, unchanged, once; if it exits 3 or any line shows a write outside the scratch folder and the package artifacts folder, stop and send me the log path, no second run without my word. Leave the scratch folder in place until the task review has passed." The script was run as `bash <absolute path of ./artifacts/t1-proof-run.sh>` with no redirect, and it ended with exit code 0.

## Setting

- Claude Code version (`claude --version`): `2.1.358 (Claude Code)`
- Scratch folder from `mktemp -d`: `/tmp/sc-proof.lI0RvrZy`, holding `home`, `config`, `work`, `tmp` and the stand-in server `standin.py`. The working folder of every command was `/tmp/sc-proof.lI0RvrZy/work`.
- Every start of the real program ran behind this prefix, which is left out below: `timeout 90 env -u XDG_CONFIG_HOME -u XDG_CACHE_HOME -u XDG_DATA_HOME -u XDG_STATE_HOME -u CLAUDE_CODE_TMPDIR HOME=/tmp/sc-proof.lI0RvrZy/home CLAUDE_CONFIG_DIR=/tmp/sc-proof.lI0RvrZy/config`. `TMPDIR` was `/tmp/sc-proof.lI0RvrZy/tmp` for the whole script.
- The only value used is the made-up one, `made-up-proof-value`. Nothing was installed and no signed-in session was used.
- `<python>` below is `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python3`.
- The stand-in server writes the value it sees for `SC_PROOF_VALUE`, or the word `unset`, to a file in the scratch folder named after its first argument, then answers the opening handshake on standard input so that the caller counts it as started.

## Commands and results, in the order they ran

1. `claude --version`: exit 0, `2.1.358 (Claude Code)`.
2. With `SC_PROOF_VALUE=made-up-proof-value` exported: `claude mcp add --scope user proof-a -e 'SC_PROOF_VALUE=${SC_PROOF_VALUE}' -- <python> /tmp/sc-proof.lI0RvrZy/standin.py proof-a`: exit 0, "Added stdio MCP server proof-a ... to user config", "File modified: /tmp/sc-proof.lI0RvrZy/config/.claude.json".
3. Stored entry of `proof-a` in `config/.claude.json`, read right after that add:
   `{"args": ["/tmp/sc-proof.lI0RvrZy/standin.py", "proof-a"], "command": "<python>", "env": {"SC_PROOF_VALUE": "${SC_PROOF_VALUE}"}, "type": "stdio"}`.
   The stored value is exactly the text `${SC_PROOF_VALUE}`.
4. With the variable exported: `claude mcp add --scope user proof-b -- <python> /tmp/sc-proof.lI0RvrZy/standin.py proof-b`: exit 0. Stored entry: the same command and arguments with `"env": {}` and `"type": "stdio"`.
5. Trust field set by hand, in the scratch config file only: `projects['/tmp/sc-proof.lI0RvrZy/work'].hasTrustDialogAccepted = true` in `/tmp/sc-proof.lI0RvrZy/config/.claude.json`. A real user gets this field by accepting the folder once when Claude Code asks. This run did not try the server list without the field. The earlier run did (see "Earlier run" below): before the field was set, its server list showed both servers as "Not checked (folder not trusted; run `claude` here)" and started neither.
6. Files `proof-a` and `proof-b` deleted; variable exported; `claude mcp list`: exit 0; `proof-a` and `proof-b` both shown as "Connected". `proof-a` wrote `made-up-proof-value`; `proof-b` wrote `made-up-proof-value`. Both servers were started, so the script did not take its stop branch.
7. Files `proof-a` and `proof-b` deleted; variable unset; `claude mcp list`: exit 0; both shown as "Connected"; the output held "[Warning] [proof-a] mcpServers.proof-a: Missing environment variables: SC_PROOF_VALUE". `proof-a` wrote the literal text `${SC_PROOF_VALUE}`; `proof-b` wrote `unset`, so `proof-b` was started with the variable unset.
8. Stored entries read again after both list calls: unchanged; `proof-a` still holds `"env": {"SC_PROOF_VALUE": "${SC_PROOF_VALUE}"}`.
9. `claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse`, first call: exit 0; standard output "Added SSE MCP server proof-sse with URL: http://localhost:9400/sse to user config" and "File modified: /tmp/sc-proof.lI0RvrZy/config/.claude.json"; error output empty.
   Stored entry: `"proof-sse": {"type": "sse", "url": "http://localhost:9400/sse"}` (two keys, `type` and `url`, at top level under `mcpServers`).
10. The same command, second call: exit code 1; standard output empty; error output `MCP server proof-sse already exists in user config`. The stored entry was unchanged.

## Reading of the result

The success rule of the plan is met: the stored value of `proof-a` read right after its add is exactly `${SC_PROOF_VALUE}`, `proof-a` wrote `made-up-proof-value` in the run with the variable set, and `proof-b` was started in the run with the variable unset.

- A server started by Claude Code also inherits the caller's environment (`proof-b`, which has no environment pair, saw the value in the run with the variable set). In the two runs of `proof-a`, the server received the literal text `${SC_PROOF_VALUE}` with the variable unset and the value with it set. That fits Claude Code replacing the reference. The runs do not rule out that an inherited variable of the same name simply wins over the stored pair when it is set; the server gets the value in either case.
- With the variable unset Claude Code still starts the server, hands it the literal text `${SC_PROOF_VALUE}` as the value, and prints a "Missing environment variables" warning in the server list.
- Proven only for a server in the user's settings (`--scope user`), with the server list as the command that starts servers, on version 2.1.358. Not checked: `--scope local`, `--scope project`, and a normal signed-in session.

## Facts for Task 2

- Stored form of an SSE entry in the user's settings: `{"type": "sse", "url": "<address>"}`.
- A second add of an existing name: exit code 1, the text `MCP server <name> already exists in user config` on the error output, nothing on standard output.

## Where this run wrote

- The script and its log were created directly in `./artifacts/` (`t1-proof-run.sh` by the executor before the run, `t1-proof-run.log` by the script itself).
- Everything else the script wrote is in the scratch folder. The log lists every file there at the end of the run: `standin.py`, `proof-a`, `proof-b`, `out.txt`, `err.txt`, the four before-and-after lists (`git-before.txt`, `git-after.txt`, `tmp-before.txt`, `tmp-after.txt`), `config/.claude.json` with one backup file under `config/backups/`, and four log files of the real program under `home/.cache/claude-cli-nodejs/`.
- Real settings files, searched by the script for `proof-a`, `proof-b` and `proof-sse` after the last command: `/home/coder/.claude.json` 0 matching lines, `/home/coder/.claude/settings.json` 0 matching lines; `/home/coder/.claude/settings.local.json` and `/home/coder/.claude/.claude.json` do not exist.
- Repository: the script compared `git status --porcelain --untracked-files=all` before its first command and after its last: "same before and after". The comparison is by name, so it would not show a change inside a file that was already untracked. `git status --porcelain --untracked-files=no` inside the script printed no line. Run again by hand after the script, at 2026-12-26T12:36:56Z, `GIT_OPTIONAL_LOCKS=0 git status --porcelain --untracked-files=no` printed no line: no tracked file of the repository is changed.
- Top-level names in `/tmp`, compared before and after: one new name, `cmp1666.py`. The executor looked at it after the run: 501 bytes, created at 12:34:22 UTC, a short Python script that compares two files named `scoring-pass1.json` and `scoring-pass2.json`. The proof script holds no such text and no such file name, and it runs with `umask 077`, so its own files have mode 600 (`standin.py` has 600); `cmp1666.py` has mode 644. Two files of the same naming, `cmp1459.py` and `cmp1459b.py`, have been in `/tmp` since 06:19 UTC. The executor therefore takes it to be a file of another session on this machine. Which process wrote it was not found out.
- No wider search of the disk was made.

## Earlier run

An earlier run of the proof on the same day (11:54 to 12:02 UTC, scratch folder `/tmp/sc-proof.3g7dHCyJ`) gave the same results. It was replaced by this run because its two scripts were first written outside the scratch folder and `./artifacts/`, in `.dev/issues/1766/worker-spec/` (they are still there), and its two logs were first written directly under `/tmp`. No other result in this record comes from it.

The executor's review tooling is not part of the proof run. It writes a full copy of each review prompt under `/tmp` (`/tmp/sc-part05-prompt-T1-<attempt>-<round>.md`; three such files exist, and the review of this record adds one) and raw copies under `.dev/evidence/`, which git ignores; its helper scripts are in `.dev/issues/1766/worker-spec/`.
