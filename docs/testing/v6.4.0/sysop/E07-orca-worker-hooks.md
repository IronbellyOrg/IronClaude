# Sysop E2E Test Guide: Orca worker hooks (v6.4.0, tag f06c16c61)

Anchor: v6.4.0 (tag f06c16c61, `superclaude --version` prints `SuperClaude, version 6.4.0`). Carried forward from the 51f0c9a1 guide. `worker-stop-guard.sh` is now version 3 and BLOCKS in enforce mode (at most twice per dispatch); the old guide said it never blocks, which is wrong at this tag. Steps 2 to 5 were re-run at the tag against the checkout scripts with stand-in `orca` and `superclaude` programs in a throwaway home.

- **Capability:** four hook scripts that sit around Orca (the app that runs agent terminals and worktrees) and its workers. `require-orca-worktree-agent.sh` blocks `orca worktree create` when it carries no `--agent`. `worker-stop-guard.sh` logs, on every Stop, whether the stopping session is an Orca worker with an open dispatch; in `log` mode (the default) it never blocks, and in `enforce` mode it blocks that Stop at most twice per dispatch. `run-ledger-record.sh` adds a new Orca Run to the Run ledger the moment a Bash call creates it. `estimate-agent-guard.sh` confines the `issue-estimator` agent to its input files, the repository's code and one output file.
- **Audience:** system operator / administrator (the person who installs and registers hooks on a host that runs Orca workers).
- **Supersedes:** no v5.0.0 guide (`docs/testing/v5.0.0/sysop/` holds only E01 and E02).
- **Gate:** each script is gated differently, all read from code:
  1. `require-orca-worktree-agent.sh` is registered on PreToolUse for Bash by the installer (`src/superclaude/hooks/hooks.json:105-114`, timeout 3 s). It fails open (exit 0) when `jq` or `awk` is missing (`src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:65-72`).
  2. `worker-stop-guard.sh` is registered on Stop (`hooks.json:191-200`, timeout 5 s). It does nothing unless the environment variable `ORCA_TERMINAL_HANDLE` is set (`worker-stop-guard.sh:42`), and its mode is `log` unless the file `~/.claude/state/worker-stop/mode` or the variable `SUPERCLAUDE_WORKER_STOP_GUARD` says `off`, `log` or `enforce` (`:45-113`). Version `3` (`:10`). In `off` and `log` mode it never blocks and prints nothing; in `enforce` mode, for a worker whose newest Orca row shows an open dispatch, it prints one `{"decision":"block","reason":...}` object and still exits 0, at most twice per dispatch (`:2-9,246-281,429-433`). Switching to `enforce` is the owner's step (`:9`).
  3. `run-ledger-record.sh` is installed to `~/.claude/hooks/` but is **not registered** by the installer (`src/superclaude/cli/install_hooks.py:97-98`; `docs/user-guide/run-ledger.md:46-54`, section "Hook registration for Coder#545 to register", line numbers of the tree this pull request produces: at the tag the same text sits two lines higher). An operator registers it by hand under `hooks.PostToolUse` in `settings.json` with the entry `{"matcher":"Bash","hooks":[{"type":"command","command":"~/.claude/hooks/run-ledger-record.sh"}]}`.
  4. `estimate-agent-guard.sh` is not in `settings.json` at all: it is declared in the frontmatter of the agent file `src/superclaude/agents/issue-estimator.md:7-12` (PreToolUse, matcher `Read|Grep|Glob|Write`), so it runs only while that agent runs, and only when the agent is a user-level agent or a trusted project agent (script header `estimate-agent-guard.sh:60-93`).
- **Source of truth:** `src/superclaude/hooks/scripts/{require-orca-worktree-agent,worker-stop-guard,run-ledger-record,estimate-agent-guard}.sh`; `src/superclaude/hooks/hooks.json`; `src/superclaude/cli/install_hooks.py:85-104`; `src/superclaude/agents/issue-estimator.md`; `docs/user-guide/run-ledger.md`.
- **Est. time:** 40 minutes.

## Which steps need what

Steps 1 to 6 run on Linux with fixture input only: no Orca, no GitHub, no model, no network. A stand-in `orca` and a stand-in `superclaude` (tiny scripts the guide writes) take the place of the real programs, so nothing here talks to Orca. Step 7 lists the live checks and is marked UNVERIFIED (not run: needs Orca, GitHub and a model).

## Preconditions

- v6.4.0 installed (`superclaude --version` prints `SuperClaude, version 6.4.0`). Linux, `bash`, `jq`, `awk`, GNU `realpath`, `find`, `timeout`, `head`; `git` not needed.
- Pick the scripts to test, either installed or from a checkout:

  ```bash
  HK="$HOME/.claude/hooks"                              # installed by superclaude install
  # HK=<your checkout>/src/superclaude/hooks/scripts    # or a checkout
  ls "$HK"/require-orca-worktree-agent.sh "$HK"/worker-stop-guard.sh "$HK"/run-ledger-record.sh "$HK"/estimate-agent-guard.sh
  ```

  All four names print without error. A host installed before 6.4.0 (the worker Stop guard is version 3 only from 6.4.0) may lack `worker-stop-guard.sh` and `estimate-agent-guard.sh`; run `superclaude install` on a copy of your home or use the checkout path.
- **Privilege/gate satisfied:** none is needed to run the scripts with fixtures. In real use, registering `run-ledger-record.sh` means editing `~/.claude/settings.json`, and the worker guard needs a worker started by Orca (`ORCA_TERMINAL_HANDLE` set).
- **Safety.** If you run this guide from a terminal that Orca opened, `ORCA_TERMINAL_HANDLE` is already set in your shell and `orca` is the real one. Every command below therefore runs with `env -u ORCA_TERMINAL_HANDLE ... PATH="<stub folder first>:/usr/bin:/bin"` so the stand-in answers and the real Orca is never called. Never `export HOME`. All files go under one folder this guide creates in `/tmp`; the only deletions are guarded `rm -rf` inside that folder.

## What you're verifying

- The worktree gate blocks a bare `orca worktree create`, lets one with `--agent` through, and fails open on anything it cannot judge.
- The Stop guard prints nothing and exits 0 in `off` and `log` mode, logs one row per handled Stop for a session that has an Orca terminal handle, and reads Orca only through `orca orchestration worker-list`. In `enforce` mode it prints one block object for a worker with an open dispatch, at most twice per dispatch, then lets the stop through (`cap_reached`).
- The ledger hook calls `superclaude sweep ledger --add <run id>` for `run-create` and `worker-start`, and for nothing else; it never blocks and never prints.
- The estimator guard allows exactly the run's files and the repository code, refuses secrets and everything else, and logs each decision.

---

## Steps

### Step 1: set up a scratch folder, and check what is registered where

**Do:**

```bash
E=$(mktemp -d /tmp/e07.XXXXXX) && echo "E=$E"
case "$E" in /tmp/e07.*) ;; *) echo "E not under /tmp"; false ;; esac
mkdir -p "$E/bin" "$E/home"
jq -r '.hooks.Stop[]?.hooks[]?.command' ~/.claude/settings.json | grep worker-stop-guard
jq -r '.hooks.PreToolUse[]? | select(any(.hooks[]?; .command|test("require-orca-worktree-agent"))) | .matcher' ~/.claude/settings.json
jq -r '.hooks.PostToolUse[]?.hooks[]?.command' ~/.claude/settings.json | grep -c run-ledger-record
sed -n 1,12p ~/.claude/agents/issue-estimator.md
```

**Expected result:** `E=/tmp/e07.<random>`. On a host installed from v6.4.0: the Stop line `~/.claude/hooks/worker-stop-guard.sh`; the matcher `Bash`; the `run-ledger-record` count `0` until you register it yourself (`install_hooks.py:97-98`); and the agent file header lists `tools: Read, Grep, Glob, Write` and a `hooks:` block with `PreToolUse`, matcher `Read|Grep|Glob|Write` and command `~/.claude/hooks/estimate-agent-guard.sh` (`issue-estimator.md:5-12`). The `jq` lines read the installed `~/.claude/settings.json`, which this run did not read (the real `~/.claude` was out of bounds), so they are UNVERIFIED (not run: reading the real `~/.claude` was out of bounds); the install itself is in `docs/testing/v6.4.0/c-e2e-transcript.txt`. The expected values come from `hooks.json:105-114,191-200` and `issue-estimator.md`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 2: `require-orca-worktree-agent.sh` (every worktree gets an agent)

**Do:**

```bash
rq() {   # rq <bash command text>
  out=$(jq -nc --arg c "$1" '{hook_event_name:"PreToolUse",tool_name:"Bash",tool_input:{command:$c}}' | bash "$HK/require-orca-worktree-agent.sh" 2>&1); rc=$?
  printf 'exit=%s | %s | %s\n' "$rc" "$1" "$(printf '%s' "$out" | head -1 | cut -c1-60)"
}
rq 'orca worktree create --name foo'
rq 'orca worktree create --name foo --agent claude --prompt x'
rq 'orca worktree create --name foo --agent=claude --prompt x'
rq 'orca worktree list'
rq 'orca worktree create --help'
rq 'echo "orca worktree create"'
rq 'cd /x && orca worktree create --name foo'
rq 'orca worktree create --name a --agent claude && orca worktree create --name b'
rq '/usr/local/bin/orca worktree create --name foo'
rq 'sudo orca worktree create --name foo'
rq '$ORCA worktree create --name foo'
rq 'bash -c "orca worktree create --name foo"'
rq 'orca orchestration worker-start --worktree path:/x'
rq 'orca-ide worktree create --name foo'
printf '%s' '{"tool_name":"Read","tool_input":{"command":"orca worktree create"}}' | bash "$HK/require-orca-worktree-agent.sh"; echo "non-Bash exit=$?"
printf '%s' 'not json' | bash "$HK/require-orca-worktree-agent.sh"; echo "bad json exit=$?"
printf '' | bash "$HK/require-orca-worktree-agent.sh"; echo "empty exit=$?"
jq -nc '{tool_name:"Bash",tool_input:{command:"orca worktree create --name foo"}}' | bash "$HK/require-orca-worktree-agent.sh"; echo "exit=$?"
```

**Expected result:** (real run at v6.4.0; rules in the script header `require-orca-worktree-agent.sh:26-61`). The scanner reads the command's words, so quoted text and other commands do not count.

| command | exit |
|---|---|
| `orca worktree create --name foo` | 2, first line `ORCA WORKTREE BLOCK: every Orca worktree gets an agent, ...` |
| the same with `--agent claude --prompt x` or `--agent=claude` | 0 |
| `orca worktree list`, `orca worktree create --help` | 0 |
| `echo "orca worktree create"` (only quoted text) | 0 |
| `cd /x && orca worktree create --name foo` | 2 |
| `orca worktree create --name a --agent claude && orca worktree create --name b` | 2 (a flag in one command never satisfies another) |
| `/usr/local/bin/orca ...`, `sudo orca ...`, `$ORCA worktree create ...` | 2 |
| `bash -c "orca worktree create --name foo"` | 0: a documented ceiling (string arguments to another interpreter, header `:39-41`) |
| `orca orchestration worker-start --worktree path:/x` | 0 |
| `orca-ide worktree create --name foo` | 0 at v6.4.0: the scanner matches the command word `orca` only. This is not in the script's list of known ceilings; if your Orca command is `orca-ide`, this gate does not see it (see the ledger) |
| non-Bash tool, invalid JSON, empty input | 0 each (fail open) |

The last command prints five lines and `exit=2`:

```text
ORCA WORKTREE BLOCK: every Orca worktree gets an agent, and this command runs `orca worktree create` without `--agent`.
Use: orca worktree create --name <name> --agent claude --prompt "<task>"
The eligible session that creates the worktree owns that agent.
A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
Supervised workers use `orca orchestration worker-start`.
```

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 3: `worker-stop-guard.sh` (version 3: log by default, blocks in enforce mode)

**Do:** first the stand-in `orca` and its answers. The `stop` helper wipes `$E/home` on every call, so each case starts with an empty block counter; the cap cases at the end use a second helper that keeps the home.

```bash
cat > "$E/bin/orca" <<'EOF'
#!/bin/bash
# stand-in: logs its arguments, prints the file named by STUB_ORCA_OUT, exits STUB_ORCA_RC
echo "$*" >> "${STUB_ORCA_LOG:?}"
[ -n "${STUB_ORCA_OUT:-}" ] && cat "$STUB_ORCA_OUT"
exit "${STUB_ORCA_RC:-0}"
EOF
chmod 755 "$E/bin/orca"
printf '%s' '{"ok":true,"result":{"workers":[{"agentTerminalHandle":"term_1","dispatchStatus":"dispatched","taskId":"task_0123456789ab","dispatchId":"ctx_0123456789ab"}],"page":{"hasMore":false}}}' > "$E/open.json"
printf '%s' '{"ok":true,"result":{"workers":[],"page":{"hasMore":false}}}' > "$E/empty.json"
printf 'not json' > "$E/junk.json"
STOP='{"hook_event_name":"Stop","session_id":"sid-1","stop_hook_active":false}'
stop() {   # stop <label> <stdin json> [VAR=value ...]; MODEFILE=<text> in front writes the mode file
  case "$E" in /tmp/e07.*) ;; *) echo "E not under /tmp"; return 1 ;; esac
  label=$1; payload=$2; shift 2
  rm -rf -- "${E:?}/home" "${E:?}/orca.log"; mkdir -p "${E:?}/home"
  if [ -n "${MODEFILE:-}" ]; then mkdir -p "$E/home/.claude/state/worker-stop"; printf '%s\n' "$MODEFILE" > "$E/home/.claude/state/worker-stop/mode"; fi
  out=$(printf '%s' "$payload" | env -u ORCA_TERMINAL_HANDLE -u SUPERCLAUDE_WORKER_STOP_GUARD PATH="$E/bin:/usr/bin:/bin" HOME="$E/home" STUB_ORCA_LOG="$E/orca.log" "$@" bash "$HK/worker-stop-guard.sh" 2>&1); rc=$?
  echo "== $label | exit=$rc | output=[$(printf '%s' "$out" | cut -c1-90)] | orca-calls=$(cat "$E/orca.log" 2>/dev/null | wc -l)"
  show
}
show() {   # the newest row of the decision log
  f="$E/home/.claude/state/worker-stop/decisions.jsonl"
  if [ -f "$f" ]; then tail -n 1 "$f" | jq -c '{mode,mode_source,reason_code,identity:.signals.identity,identity_reason,task_id,dispatch_id,decision,would_block,blocks}'; else echo "   (no log row)"; fi
}
stopk() {   # like stop, but keeps $E/home (and so the block counter) between calls
  label=$1; payload=$2; shift 2
  rm -f -- "${E:?}/orca.log"
  out=$(printf '%s' "$payload" | env -u ORCA_TERMINAL_HANDLE -u SUPERCLAUDE_WORKER_STOP_GUARD PATH="$E/bin:/usr/bin:/bin" HOME="$E/home" STUB_ORCA_LOG="$E/orca.log" "$@" bash "$HK/worker-stop-guard.sh" 2>&1); rc=$?
  echo "== $label | exit=$rc | output=[$(printf '%s' "$out" | cut -c1-90)] | orca-calls=$(cat "$E/orca.log" 2>/dev/null | wc -l)"
  show
}
```

Then the cases:

```bash
stop no-handle "$STOP"
stop open "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json"
stop no-row "$STOP" ORCA_TERMINAL_HANDLE=term_9 STUB_ORCA_OUT="$E/open.json"
stop empty-list "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/empty.json"
stop orca-fails "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_RC=1
stop orca-junk "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/junk.json"
stop stop-active '{"hook_event_name":"Stop","session_id":"sid-1","stop_hook_active":true}' ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json"
stop subagent '{"hook_event_name":"Stop","session_id":"sid-1","stop_hook_active":false,"agent_id":"a1"}' ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json"
stop bad-payload 'not json' ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json"
stop env-enforce "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json" SUPERCLAUDE_WORKER_STOP_GUARD=enforce
stop env-off "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json" SUPERCLAUDE_WORKER_STOP_GUARD=off
stop env-bogus "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json" SUPERCLAUDE_WORKER_STOP_GUARD=bogus
MODEFILE=off stop file-off "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json"
MODEFILE=enforce stop file-enforce "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json"
MODEFILE=off stop file-off-beats-env "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json" SUPERCLAUDE_WORKER_STOP_GUARD=enforce
MODEFILE=enforce stop env-beats-file "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json" SUPERCLAUDE_WORKER_STOP_GUARD=log
MODEFILE=maybe stop file-invalid "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json"
stop enforce-no-row "$STOP" ORCA_TERMINAL_HANDLE=term_9 STUB_ORCA_OUT="$E/open.json" SUPERCLAUDE_WORKER_STOP_GUARD=enforce
cat "$E/orca.log"
```

Then the block object, the two-block cap, the failed reservation, log mode and the 1 MiB rotation. These keep the home between calls:

```bash
echo "--- the whole block object: its keys, the length of the reason, the decision"
printf '%s' "$STOP" | env PATH="$E/bin:/usr/bin:/bin" HOME="$E/home" STUB_ORCA_LOG="$E/orca.log" STUB_ORCA_OUT="$E/open.json" ORCA_TERMINAL_HANDLE=term_1 SUPERCLAUDE_WORKER_STOP_GUARD=enforce bash "$HK/worker-stop-guard.sh" | jq -c '[keys, (.reason|length), .decision]'
echo "--- two-block cap (same home kept)"
rm -rf -- "${E:?}/home"; mkdir -p "${E:?}/home"
stopk cap-1 "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json" SUPERCLAUDE_WORKER_STOP_GUARD=enforce
stopk cap-2 "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json" SUPERCLAUDE_WORKER_STOP_GUARD=enforce
stopk cap-3 "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json" SUPERCLAUDE_WORKER_STOP_GUARD=enforce
ls "$E/home/.claude/state/worker-stop/blocks"; wc -l < "$E/home/.claude/state/worker-stop/decisions.jsonl"
echo "--- reserve_failed: the blocks folder is a link"
rm -rf -- "${E:?}/home"; mkdir -p "${E:?}/home/.claude/state/worker-stop"; ln -s /tmp "$E/home/.claude/state/worker-stop/blocks"
stopk reserve-failed "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json" SUPERCLAUDE_WORKER_STOP_GUARD=enforce
echo "--- log mode never reserves a slot"
rm -rf -- "${E:?}/home"; mkdir -p "${E:?}/home"
stopk log-mode "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json"
ls "$E/home/.claude/state/worker-stop"
echo "--- rotation: a decisions.jsonl already at 1 MiB"
rm -rf -- "${E:?}/home"; mkdir -p "${E:?}/home/.claude/state/worker-stop"
head -c 1048576 /dev/zero | tr '\0' 'x' > "$E/home/.claude/state/worker-stop/decisions.jsonl"
stopk rot "$STOP" ORCA_TERMINAL_HANDLE=term_1 STUB_ORCA_OUT="$E/open.json" 2>/dev/null
ls "$E/home/.claude/state/worker-stop"
stat -c '%n %s' "$E"/home/.claude/state/worker-stop/decisions.jsonl "$E"/home/.claude/state/worker-stop/decisions.jsonl.1
tail -n 1 "$E/home/.claude/state/worker-stop/decisions.jsonl.1" | jq -c '{mode,decision}'
tail -n 1 "$E/home/.claude/state/worker-stop/decisions.jsonl.1" | wc -c
```

**Expected result:** (real run at v6.4.0; logic `worker-stop-guard.sh:42-114` mode, `:130-132` payload exits, `:136-238` identity, `:246-281` block reservation, `:324-422` log row, `:429-433` the only print). Every case has `exit=0`: the hook never fails a stop (`:32-38`). Output is `output=[]` for every case **except** `env-enforce` and `file-enforce`, which print one block object whose output starts `{"decision":"block","reason":"Your Orca task is still open and you have not reported.` (cut to 90 characters above). The `would_block` column of the log row is `true` whenever the newest Orca row of this terminal is an open dispatch, in any mode that reaches the identity check; it is the "would have blocked" note, not a block.

| case | Orca calls | output | log row |
|---|---|---|---|
| `no-handle` | 0 | `[]` | none (`:42`) |
| `open` | 1 | `[]` | `mode log`, `mode_source default`, `reason_code ok`, `identity yes`, `identity_reason open_dispatch`, `task_id task_0123456789ab`, `dispatch_id ctx_0123456789ab`, `decision allow`, `would_block true`, `blocks null` |
| `no-row`, `empty-list` | 1 | `[]` | `identity unknown`, `identity_reason no_row`, `would_block null` |
| `orca-fails` | 1 | `[]` | `identity unknown`, `identity_reason orca_exit_nonzero` |
| `orca-junk` | 1 | `[]` | `identity unknown`, `identity_reason orca_json_bad` |
| `stop-active`, `subagent` | 0 | `[]` | none (`:130-132`) |
| `bad-payload` | 0 | `[]` | `reason_code payload_malformed`, `identity_reason not_checked` |
| `env-enforce` | 1 | **block object** | `mode enforce`, `mode_source env`, `identity yes`, `decision block`, `would_block true`, `blocks 1` |
| `env-off`, `file-off`, `file-off-beats-env` | 0 | `[]` | none (`:78-82,114`) |
| `env-bogus`, `file-invalid` | 1 | `[]` | `mode log`, `reason_code mode_invalid`, `decision allow`, `would_block true` |
| `file-enforce` | 1 | **block object** | `mode enforce`, `mode_source file`, `decision block`, `blocks 1` |
| `env-beats-file` | 1 | `[]` | `mode log`, `mode_source env`, `decision allow` |
| `enforce-no-row` | 1 | `[]` | `mode enforce`, `identity unknown`, `identity_reason no_row`, `decision allow`, `would_block null` (enforce blocks only a worker with an open dispatch) |

The `cat "$E/orca.log"` after the cases prints `orchestration worker-list --limit 20 --json`: the only Orca call the hook makes (`:174`).

The extra cases (real run at v6.4.0):

- Block object: `[["decision","reason"],790,"block"]` (two keys, never `continue`; the reason text is the fixed `WSG_BLOCK_TEXT`, `:28`, 790 characters).
- Cap: `cap-1` prints the block object, row `decision block`, `would_block true`, `blocks 1`; `cap-2` prints the block object, `blocks 2`; `cap-3` prints nothing, row `reason_code cap_reached`, `decision allow`, `would_block false`, `blocks 2`. `ls .../blocks` prints `ctx_0123456789ab.1` and `ctx_0123456789ab.2`; the log has 3 lines. This is "at most twice per dispatch" (`:246-278`).
- `reserve-failed` (the `blocks` folder is a link): prints nothing, row `reason_code reserve_failed`, `decision allow`, `would_block false`, `blocks null` (`:255-261`).
- `log-mode`: prints nothing, and the folder holds only `decisions.jsonl`, no `blocks` folder (`:279`).
- `rot`: prints nothing; the folder lists `decisions.jsonl` and `decisions.jsonl.1`; `decisions.jsonl` is still `1048576` bytes and `decisions.jsonl.1` holds the new row. Its size is not fixed: the row stores the names of the `ORCA*` and `CLAUDE_CODE*` environment variables set in your shell (`env_orca`, `env_claude_code` in the row), so it is 680 bytes in a clean shell and 2167 inside a Claude Code session (the two values seen); do not judge by either number. The check is that the size `stat` prints for `decisions.jsonl.1` equals the number the `wc -c` line prints (the length of that one logged row, newline included). The row's `mode`/`decision` read `log`/`allow` (`:336-364`).

The one thing this guide cannot show is the real Claude Code reaction to the block object (the worker sees the reason and carries on): `UNVERIFIED (not run: needs Claude Code and an Orca worker)`. The rollout step (switching the host to `enforce`) is the owner's decision (`worker-stop-guard.sh:9`); do not write a `mode` file of `enforce` into a real `~/.claude`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 4: `run-ledger-record.sh` (add a new Run to the ledger)

**Do:**

```bash
cat > "$E/bin/superclaude" <<'EOF'
#!/bin/bash
# stand-in: logs its arguments, exits STUB_RC
printf '%s\n' "$*" >> "${STUB_LOG:?}"
exit "${STUB_RC:-0}"
EOF
chmod 755 "$E/bin/superclaude"
led() {   # led <command text> <tool_response as JSON> [stand-in exit code]
  case "$E" in /tmp/e07.*) ;; *) echo "E not under /tmp"; return 1 ;; esac
  : > "$E/stub.log"; rm -rf -- "${E:?}/state"
  jq -nc --arg c "$1" --argjson r "$2" '{tool_name:"Bash",tool_input:{command:$c},tool_response:$r}' \
    | env PATH="$E/bin:/usr/bin:/bin" HOME="$E/home" XDG_STATE_HOME="$E/state" STUB_LOG="$E/stub.log" STUB_RC="${3:-0}" bash "$HK/run-ledger-record.sh"
  printf 'exit=%s | stand-in calls: [%s] | hook log: [%s]\n' "$?" "$(cat "$E/stub.log")" "$(cut -d' ' -f2- "$E/state/superclaude/run-ledger-hook.log" 2>/dev/null)"
}
led 'orca orchestration run-create --json' '"{\"result\":{\"run\":{\"id\":\"run_0123456789ab\"}}}"'
led 'orca orchestration run-create' '{"stdout":"{\"result\":{\"run\":{\"id\":\"run_aaaaaaaaaaaa\"}}}"}'
led 'orca orchestration worker-start --run run_bbbbbbbbbbbb --worktree path:/x' '"ok"'
led 'orca orchestration worker-start --worktree path:/x' '"started in run_cccccccccccc"'
led 'orca orchestration run-create' '"nothing"'
led 'orca-ide orchestration run-create' '"run_dddddddddddd"'
led '/opt/x/orca orchestration run-create' '"run_eeeeeeeeeeee"'
led 'orca orchestration worker-list' '"run_ffffffffffff"'
led 'echo run-create' '"run_111111111111"'
led 'orca orchestration run-create' '"run_222222222222"' 3
jq -nc '{tool_name:"Read",tool_input:{command:"orca orchestration run-create"}}' | env PATH="$E/bin:/usr/bin:/bin" HOME="$E/home" STUB_LOG="$E/stub.log" bash "$HK/run-ledger-record.sh"; echo "non-Bash exit=$?"
printf 'not json' | env PATH="$E/bin:/usr/bin:/bin" HOME="$E/home" STUB_LOG="$E/stub.log" bash "$HK/run-ledger-record.sh"; echo "bad json exit=$?"
```

**Expected result:** (real run at v6.4.0; `run-ledger-record.sh:27-70`). Every line has `exit=0` and the hook prints nothing itself.

| case | stand-in `superclaude` call | hook log line |
|---|---|---|
| `run-create` with the id in `result.run.id` (string response) | `sweep ledger --add run_0123456789ab` | none |
| `run-create`, response is an object | `sweep ledger --add run_aaaaaaaaaaaa` | none |
| `worker-start --run run_bbbbbbbbbbbb ...` | `sweep ledger --add run_bbbbbbbbbbbb` (the command's own `--run` wins) | none |
| `worker-start` with the id only in the result text | `sweep ledger --add run_cccccccccccc` | none |
| `run-create`, no id in the result | none | `run-create: no Run id found in the result; the next ledger rebuild will pick the Run up` |
| `orca-ide ...` and `/opt/x/orca ...` | `sweep ledger --add <id>` | none |
| `orca orchestration worker-list`, `echo run-create` | none | none |
| stand-in exits 3 | `sweep ledger --add run_222222222222` | `run-create: superclaude sweep ledger --add run_222222222222 failed` |
| non-Bash tool, invalid JSON | n/a | exit 0, nothing |

The real `superclaude sweep ledger --add` needs a bound Orca Run and is not run here: UNVERIFIED (not run: needs Orca).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 5: `estimate-agent-guard.sh` (the estimator's allowlist)

**Do:** build a small fake repository and the run pointer file the hook reads, then try calls.

```bash
R="$E/repo"; RUN="$R/.dev/issues/1/estimate/run1"; DEFS="$E/defs/estimate.md"
mkdir -p "$R/src" "$R/sub" "$R/.git" "$RUN" "$E/defs"
echo 'print(1)' > "$R/src/a.py"; echo 'KEY=1' > "$R/.env"; echo 'KEY=1' > "$R/sub/.env"
echo '[core]' > "$R/.git/config"; echo input > "$RUN/input.md"; echo defs > "$DEFS"
ln -s /etc "$R/src/etclink"
jq -nc --arg i "$RUN/input.md" --arg o "$RUN/output.md" --arg d "$DEFS" --arg r "$R" \
  '{run_id:"run1",input:$i,output:$o,definitions:$d,root:$r}' > "$R/.dev/estimate-active-run.json"
g() { out=$(printf '%s' "$2" | bash "$HK/estimate-agent-guard.sh" 2>&1); rc=$?; printf '%-22s exit=%s %s\n' "$1" "$rc" "$(printf '%s' "$out" | head -1 | cut -c1-90)"; }
t() { jq -nc --arg tool "$1" --argjson ti "$2" --arg cwd "${3:-$R}" '{hook_event_name:"PreToolUse",tool_name:$tool,cwd:$cwd,tool_input:$ti}'; }
g "read code"          "$(t Read  "{\"file_path\":\"$R/src/a.py\"}")"
g "read input"         "$(t Read  "{\"file_path\":\"$RUN/input.md\"}")"
g "read definitions"   "$(t Read  "{\"file_path\":\"$DEFS\"}")"
g "read .env"          "$(t Read  "{\"file_path\":\"$R/.env\"}")"
g "read .git/config"   "$(t Read  "{\"file_path\":\"$R/.git/config\"}")"
g "read .dev other"    "$(t Read  "{\"file_path\":\"$R/.dev/issues/1/other.md\"}")"
g "read /etc/passwd"   "$(t Read  '{"file_path":"/etc/passwd"}')"
g "read tilde"         "$(t Read  '{"file_path":"~/x"}')"
g "read no path"       "$(t Read  '{}')"
g "write output"       "$(t Write "{\"file_path\":\"$RUN/output.md\",\"content\":\"x\"}")"
g "write code"         "$(t Write "{\"file_path\":\"$R/src/a.py\",\"content\":\"x\"}")"
g "grep file"          "$(t Grep  "{\"pattern\":\"print\",\"path\":\"$R/src/a.py\"}")"
g "grep root"          "$(t Grep  "{\"pattern\":\"print\",\"path\":\"$R\"}")"
g "grep dotdot"        "$(t Grep  "{\"pattern\":\"a..b\",\"path\":\"$R/src/a.py\"}")"
g "grep folder w/ .env" "$(t Grep "{\"pattern\":\"x\",\"path\":\"$R/sub\"}")"
g "grep folder w/ link" "$(t Grep "{\"pattern\":\"x\",\"path\":\"$R/src\"}")"
g "glob absolute"      "$(t Glob  "{\"pattern\":\"/etc/*\",\"path\":\"$R/src\"}")"
g "glob ok"            "$(t Glob  "{\"pattern\":\"*.py\",\"path\":\"$R/src\"}")"
g "edit (not guarded)" "$(t Edit  "{\"file_path\":\"$R/src/a.py\"}")"
g "no pointer"         "$(t Read  "{\"file_path\":\"$R/src/a.py\"}" /tmp)"
g "empty input"        ""
g "not json"           "not json"
g "no tool_name"       '{"cwd":"/tmp"}'
echo "--- guard.log"; cut -d' ' -f2- "$RUN/guard.log" | sed "s#$R#<root>#g; s#$E#<E>#g"
```

**Expected result:** (real run at v6.4.0; rules in the header `estimate-agent-guard.sh:7-58` and `:382-426`). `ESTIMATE GUARD BLOCK (<rule>): ...` goes to stderr with exit 2.

| call | exit | rule |
|---|---|---|
| read code, read input, read definitions, write output, grep one file, glob `*.py` | 0 | allowed |
| read `.env` | 2 | `secret-name` |
| read `.git/config`, read under `.dev/` other than the run files, read `/etc/passwd` | 2 | `outside-allowlist` |
| read `~/x` | 2 | `tilde-path` |
| read with no path | 2 | `no-path` |
| write any file but the run's `output.md` | 2 | `write-not-output` |
| grep the repository root | 2 | `root-folder` |
| grep pattern `a..b` | 2 | `pattern-dotdot` |
| grep a folder holding `.env` | 2 | `secret-in-tree` |
| grep a folder holding a link to `/etc` | 2 | `link-outside-allowlist` |
| glob pattern `/etc/*` | 2 | `glob-pattern-absolute` |
| the Edit tool | 0 | not a guarded tool (`:135-141`) |
| a Read with `cwd` `/tmp` (no pointer file there or above) | 2 | `no-active-run` |
| empty input | 0 | no call to judge (`:116`) |
| `not json` and input with no `tool_name` | 2 | `bad-input` |

The `guard.log` listing (one line per guarded call, written next to `output.md`, `:47-58,155-165`) reads, in order: `Read allow <root>/src/a.py ok`, `Read allow <root>/.dev/issues/1/estimate/run1/input.md ok`, `Read allow <E>/defs/estimate.md ok`, `Read deny <root>/.env secret-name`, `Read deny <root>/.git/config outside-allowlist`, and so on, ending `Glob deny <root>/src glob-pattern-absolute` and `Glob allow <root>/src ok` (18 lines).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 6: fail-closed and fail-open on missing tools

**Do:** read, do not run: the hooks decide this from `command -v` at the top of each script.

```bash
sed -n 63,72p "$HK/require-orca-worktree-agent.sh"
sed -n 102,113p "$HK/estimate-agent-guard.sh"
sed -n 27,28p "$HK/run-ledger-record.sh"
```

**Expected result:** the worktree gate prints a `... not found; allowing the command (fail open).` line and exits 0 when `jq` or `awk` is missing; the estimator guard prints `ESTIMATE GUARD BLOCK (jq-missing): ...` (or `realpath-missing`, `find-missing`, `timeout-missing`) and exits 2 (fail closed, because it only runs while the estimator runs); the ledger hook exits 0 when `jq` or `superclaude` is missing. Not run with a reduced `PATH`: UNVERIFIED (not run: would need a `PATH` without `jq`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 7: live checks

**Do:** with Orca running and a coordinator that starts workers:

1. In a Claude Code session on that host ask the agent to run `orca worktree create --name probe --base-branch no-such-ref-for-this-test` with no `--agent`. The base branch cannot exist, so Orca refuses even if the hook were not working; the hook should block the command first. If a worktree named `probe` appears anyway, remove that one worktree with `orca worktree rm --worktree name:probe` (check `orca worktree rm --help` for the selector form).
2. Stop a worker session that Orca started and read `~/.claude/state/worker-stop/decisions.jsonl`.
3. Register `run-ledger-record.sh` as in `docs/user-guide/run-ledger.md`, section "Hook registration for Coder#545 to register" (`:46-54`), create a Run, and run `superclaude sweep ledger`.
4. Run a claim with the estimator (`/sc:issue --claim <N>`, guide E05) and read `.dev/issues/<N>/estimate/<run-id>/guard.log`.

**Expected result:** UNVERIFIED (not run: needs Orca, a coordinator, GitHub and a model). Per code: (1) the hook blocks with the five-line message of step 2; (2) the Stop row says `identity yes`, `identity_reason open_dispatch` with a `task_` and a `ctx_` id for a worker with an open dispatch (the script keys on `dispatchStatus` `dispatched`, `WSG_OPEN_STATUSES`, `worker-stop-guard.sh:22`; the comment in the script says this status was observed on a live row, not re-checked here); (3) the Run id appears in the ledger without waiting for the next scheduled build; (4) a `guard.log` exists in the run folder, and when it does not the claim records `estimate job: guard hook did not run` (`src/superclaude/skills/sc-issue-protocol/refs/claim.md:82`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

---

## Negative / gate check

| Try this (without the privilege) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `orca worktree create --name foo` with no `--agent` | blocked, exit 2, five-line message (step 2) | `require-orca-worktree-agent.sh:349-358` | ☐ |
| a Stop on a session with no `ORCA_TERMINAL_HANDLE` | nothing happens, no row (step 3 `no-handle`) | `worker-stop-guard.sh:42` | ☐ |
| `SUPERCLAUDE_WORKER_STOP_GUARD=enforce` on a worker with an open dispatch | blocks: one `{"decision":"block","reason":...}` object, exit 0, at most twice per dispatch, then `cap_reached` (step 3 `env-enforce`, `cap-1` to `cap-3`) | `worker-stop-guard.sh:2-9,246-281,429-433` | ☐ |
| `SUPERCLAUDE_WORKER_STOP_GUARD=enforce` on a session that is not a worker with an open dispatch (no row, Orca error) | does not block (step 3 `enforce-no-row`) | `worker-stop-guard.sh:136-238,279` | ☐ |
| the estimator reads `.env`, `.git/config`, a file outside the repository, or writes anything but its output | refused (step 5) | `estimate-agent-guard.sh:294-303,382-388,426` | ☐ |

## Cleanup

```bash
case "$E" in /tmp/e07.*) rm -rf -- "${E:?}" ;; *) echo "skip $E" ;; esac
```

## Overall result

☐ **PASS**: the four hooks behave as above for v6.4.0
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `v6.4.0 (f06c16c61)`
