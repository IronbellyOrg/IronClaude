# E2E Test Guide: hooks a user feels (`6.4.0`, tag `v6.4.0`, commit `f06c16c61`)

Anchor: v6.4.0 (f06c16c61), version 6.4.0

> **Supersedes** `docs/testing/master-51f0c9a1/user/D08-hooks-freshness-pragmatic.md`, which stays as history. What changed since that guide: the Stop hook is now `worker-stop-guard.sh` version 3 (issues 950 and 1305), no longer "log-only, never blocks, never prints". It has three modes, `off`, `log` and `enforce`; the default is `log`; only `enforce` can print one block object, at most twice per dispatch; and it learns that a session is an Orca worker from `orca orchestration worker-list`. The freshness gate, the Read tracker, the envelopes, the UV-only gate and the auggie-first flag did not change (the writer re-ran Steps 3 and 5 to 14 against the tag). `hooks.json` still registers 19 commands. Steps 12 and 12a and 12b are the Stop-hook steps. The Pragmatic hook reads `pragmatic-helper.md` (a short helper style); `launch-level-guard.sh` (now stamp 6) and `launch-level-pre-push.sh` (stamp 4) now also treat the branch `staging` as protected (`launch-level-guard.sh:873`, `launch-level-pre-push.sh:8,19`); these operator hooks, `launch-job-identity.sh`, `require-orca-worktree-agent.sh` and the ccsession hooks (guide D07) are registered but not exercised here.

- **Capability:** the hooks `superclaude install` registers in `~/.claude/settings.json`: a freshness gate that blocks `Edit` or `Write` of an existing file Claude has not Read recently, a `<session-context>` block on every prompt, the Pragmatic style and the Bash inspection policy injected into every subagent, a UV-only gate that blocks bare `python`, `python3`, `pip` and `pip3` in Bash, an auggie-first flag, a session-start status line, and a Stop hook that only acts inside an Orca worker: it logs every stop, and in `enforce` mode it can block a worker that stopped with an open task, at most twice per dispatch.
- **Audience:** end user (Steps 12, 12a and 12b are for someone who runs Orca workers)
- **Source of truth:** `src/superclaude/hooks/hooks.json` (19 commands); `src/superclaude/hooks/scripts/freshness-pre-edit.sh` (`FRESH_HORIZON` `:15`, decisions `:74-103`, log row `:118`, messages `:126-138`); `freshness-post-read.sh`; `freshness-session-start.sh`; `freshness-user-prompt.sh` (threshold `:16-17`, items `:115-124`, kill switch `:130-134`, flag and warning `:175-184`, envelope `:205-217`); `auggie-flag-clear.sh`; `freshness-subagent-start.sh` (`skip_policy`); `freshness-subagent-stop.sh`; `pragmatic-subagent.js:7-22`; `block-bare-python.sh:65-74,331-344`; `worker-stop-guard.sh` (header `:2-10`, mode resolver `:45-114`, payload filters `:116-134`, identity `:136-239`, block reservation `:246-281`, decision log `:324-420`, block output `:429-433`); `src/superclaude/scripts/session-init.sh`; `src/superclaude/cli/install_hooks.py`; `docs/user-guide/freshness-hooks.md`
- **Est. time:** Tier A: 3 minutes. Tier B: 15 minutes. Tier C: 15 minutes in one Claude Code session.

## What each tier needs

| Tier | Steps | Needs | Expected results |
|---|---|---|---|
| A, read-only | 1 to 3 | `jq`, `node`, an installed SuperClaude | derived from code; the command output was run by the writer on the tag's files |
| B, throwaway HOME `/tmp/d08` | 4 to 14 (with 12a and 12b) | `bash`, `jq`, `node`, `git`, `timeout` | run by the writer against the tag's scripts, same commands (Steps 12a and 12b use a stand-in `orca` script that you create) |
| C, live Claude Code session | 15 to 17 | `claude` and a login (model tokens) | UNVERIFIED (not run: needs a Claude Code session), derived from the scripts |

## Preconditions

- SuperClaude installed for your user (`superclaude install` done) from the commit under test: `superclaude --version` prints `SuperClaude, version 6.4.0` (compare `diff -r ~/.claude/hooks <checkout>/src/superclaude/hooks/scripts` with a checkout of tag `v6.4.0` if you need to be sure; the installed folder also holds extra files such as `session-init.sh`).
- `jq` and `node` on your `PATH`. Every hook parses its input with `jq`; without it the hooks fail open (`freshness-pre-edit.sh:18-31`, `block-bare-python.sh:67-70`). The Pragmatic hook runs with `node`.
- A bash shell. `/tmp/d08` does not exist (`[ ! -e /tmp/d08 ] && echo OK` prints `OK`). Tier B writes only under `/tmp/d08`. It runs the installed scripts from `~/.claude/hooks/` with `HOME=/tmp/d08/home`, so every state and log file lands in the throwaway HOME.
- Tier C runs against your real `~/.claude`: besides Claude Code's own history the hooks write under `~/.claude/state/` and `~/.claude/logs/` (see Cleanup). No step installs or edits anything under `~/.claude`.

## What you're verifying

- The freshness gate blocks (exit 2, message `FRESHNESS BLOCK`) an edit of an existing file with no Read in this session or a Read older than 30 minutes, allows a `Write` that creates a file, allows an edit after a recent Read, and logs every decision. A change made on disk after the Read is not detected by the gate (the hook that would write change rows is copied but not registered).
- Every prompt gets a `<session-context>` block, every session start one with `source=`.
- Every subagent gets the Pragmatic text and, in most cases, the Bash inspection policy.
- A bare `python3`, `python` or `pip` in a Bash command is blocked with `UV-ONLY BLOCK`.
- The auggie-first flag, its clear hook and `AUGGIE_FIRST_DISABLE=1` behave as in v5.0.0.
- The Stop hook does nothing outside an Orca worker, never prints in `off` or `log` mode (the default is `log`), and in `enforce` mode prints one block object for a worker whose dispatch is still open, at most twice per dispatch; it always exits 0.

---

## Steps

### Tier A: read-only checks

#### Step 1: Version, tools and the 12 hook registrations in your settings `[FREE]`

**Do:**

```bash
superclaude --version; command -v jq node
jq -r '.hooks | to_entries[] | .key as $e | .value[] | (.matcher // "-") as $m | .hooks[] | "\($e) \($m) \(.command)"' ~/.claude/settings.json | grep -E 'session-init|freshness-|codegraph-session|block-bare-python|pragmatic|auggie-flag|worker-stop'
ls ~/.claude/hooks/freshness-file-changed.sh
```

**Expected result:** `SuperClaude, version 6.4.0`, two paths, then these twelve lines (any order; hooks you added yourself are filtered out):

```text
SessionStart - ~/.claude/hooks/session-init.sh
SessionStart * ~/.claude/hooks/freshness-session-start.sh
SessionStart startup ~/.claude/hooks/codegraph-session-start.sh
UserPromptSubmit - ~/.claude/hooks/freshness-user-prompt.sh
PreToolUse Edit|Write ~/.claude/hooks/freshness-pre-edit.sh
PreToolUse Bash ~/.claude/hooks/block-bare-python.sh
PostToolUse Read ~/.claude/hooks/freshness-post-read.sh
PostToolUse mcp__auggie__.*|mcp__auggie-mcp__.*|mcp__airis-mcp-gateway__auggie_.*|mcp__litellm__augment_code-.* ~/.claude/hooks/auggie-flag-clear.sh
SubagentStart - ~/.claude/hooks/freshness-subagent-start.sh
SubagentStart - node "$HOME/.claude/hooks/pragmatic-subagent.js"
SubagentStop - ~/.claude/hooks/freshness-subagent-stop.sh
Stop - ~/.claude/hooks/worker-stop-guard.sh
```

No line names `freshness-file-changed.sh`, yet `ls` lists it: it is copied but not registered. The other seven registrations of the 19 in `hooks.json` are the three ccsession hooks (guide D07), `launch-level-guard.sh` twice, `require-orca-worktree-agent.sh` and `launch-job-identity.sh` (operator hooks). By event the 19 are SessionStart 4, UserPromptSubmit 3, SessionEnd 1, PreToolUse 5, PostToolUse 2, SubagentStart 2, SubagentStop 1, Stop 1 (writer's `jq` run on `hooks.json`). (source: `hooks.json`; the installer merges them into `~/.claude/settings.json`, `install_hooks.py`; the twelve lines and the per-event counts are the writer's output of the same `jq` and `grep` on the tag's `hooks.json`, with `~/.claude/settings.json` replaced by that file.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2: The Pragmatic subagent hook prints its marker `[FREE]`

**Do:**

```bash
node ~/.claude/hooks/pragmatic-subagent.js | jq -r '.hookSpecificOutput.hookEventName, (.hookSpecificOutput.additionalContext | split("\n")[0])'
node ~/.claude/hooks/pragmatic-subagent.js | jq -r '.hookSpecificOutput.additionalContext | length'
```

**Expected result:** two lines, `SubagentStart` then `PRAGMATIC MODE ACTIVE`, then from the second command one number under 10000 (9359 when the writer ran it). The hook only reads `~/.claude/output-styles/pragmatic-helper.md` (installed by `superclaude install`, which copies the whole output-styles folder) and writes nothing. A number of 10000 or more means the hook is sending a longer style than the helper; Claude Code then keeps only a 2,000-character preview of it. (source: `pragmatic-subagent.js:7-18`; `install_user_setup.py:205-220`; the writer got these results with the styles installed by `install_output_styles` in a throwaway HOME.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3: The UV-only gate `[FREE]`

**Do:** (the hook reads JSON on standard input and writes nothing)

```bash
G=~/.claude/hooks/block-bare-python.sh
t() { printf '%s' "$1" | bash "$G"; echo "exit=$?"; }
j() { jq -nc --arg c "$1" '{tool_name:"Bash",tool_input:{command:$c}}'; }
t "$(j 'python3 x.py')"
t "$(j 'uv run python x.py')"
t "$(j 'pip install requests')"
t "$(j 'sudo python x.py')"
t "$(j 'cd /tmp && python3 -c "print(1)"')"
t "$(j 'echo hi')"
t "$(j 'command -v python3')"
t "$(j 'bash -c "python3 x.py"')"
t '{"tool_name":"Edit","tool_input":{"command":"python3 x.py"}}'
t 'not json'
```

**Expected result:** (writer's run against the tag's script)

```text
UV-ONLY BLOCK: this command runs bare `python3`. Use `uv run python ...` (or `uv pip ...` / `uvx ...`) instead, or `jq` to parse JSON.
exit=2
exit=0
UV-ONLY BLOCK: this command runs bare `pip`. Use `uv run python ...` (or `uv pip ...` / `uvx ...`) instead, or `jq` to parse JSON.
exit=2
UV-ONLY BLOCK: this command runs bare `python`. Use `uv run python ...` (or `uv pip ...` / `uvx ...`) instead, or `jq` to parse JSON.
exit=2
UV-ONLY BLOCK: this command runs bare `python3`. Use `uv run python ...` (or `uv pip ...` / `uvx ...`) instead, or `jq` to parse JSON.
exit=2
exit=0
exit=0
exit=0
exit=0
exit=0
```

Blocked: bare `python3`, `pip` and `python` (also behind `sudo` or after `&&`). Allowed: `uv run python`, no Python at all, `command -v python3` (a lookup), a string handed to another shell (`bash -c "python3 x.py"` is a documented ceiling of the scanner), a non-Bash tool and input that is not JSON (fail open). (source: `block-bare-python.sh:2-63,331-344`.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: local writes under /tmp/d08 (throwaway HOME)

#### Step 4: Create the fixture and the helper functions `[LOCAL-WRITE]`

**Do:** (bash; keep this terminal open for Steps 5 to 14). Run the first line of the block on its own first; if it prints `STOP`, stop and do not run the rest (the rest would write into a folder that already holds someone's files).

```bash
[ ! -e /tmp/d08 ] || echo "STOP: remove /tmp/d08 first"
mkdir -p /tmp/d08/home/.claude/output-styles /tmp/d08/proj
printf '%s\n' '---' 'name: Pragmatic' '---' '# Pragmatic stand-in' 'Answer in plain English.' > /tmp/d08/home/.claude/output-styles/pragmatic-helper.md
printf '# Bash policy stand-in\nBatch five or more known inspections.\n' > /tmp/d08/home/.claude/BASH_INSPECTION_POLICY.md
printf 'one\n' > /tmp/d08/proj/existing.txt
printf 'old\n' > /tmp/d08/proj/old.txt
printf 'other\n' > /tmp/d08/proj/other.txt
cd /tmp/d08/proj
H="$HOME/.claude/hooks"
# gate <session> <tool> <path>: run the installed PreToolUse gate in the throwaway HOME
gate() {
  printf '{"session_id":"%s","tool_name":"%s","cwd":"/tmp/d08/proj","tool_input":{"file_path":"%s"}}' "$1" "$2" "$3" \
    | HOME=/tmp/d08/home bash "$H/freshness-pre-edit.sh"; echo "exit=$?"
}
# readhook <session> <path>: record a successful Read, as the PostToolUse(Read) hook does
readhook() {
  printf '{"session_id":"%s","tool_name":"Read","tool_input":{"file_path":"%s"},"tool_response":{}}' "$1" "$2" \
    | HOME=/tmp/d08/home bash "$H/freshness-post-read.sh"
}
# prompt <session> <permission_mode>: run the UserPromptSubmit hook and print its envelope
prompt() {
  printf '{"session_id":"%s","cwd":"/tmp/d08/proj","permission_mode":"%s"}' "$1" "$2" \
    | HOME=/tmp/d08/home bash "$H/freshness-user-prompt.sh" | jq -r '.hookSpecificOutput.additionalContext'
}
```

**Expected result:** no `STOP` line and no error. `/tmp/d08/proj` holds three files and is not a git repository. The two stand-in files replace `~/.claude/output-styles/pragmatic-helper.md` and `~/.claude/BASH_INSPECTION_POLICY.md` for the throwaway HOME. (source: input shapes read by `freshness-pre-edit.sh:18-24`, `freshness-post-read.sh`, `freshness-user-prompt.sh`.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 5: The freshness gate: no Read, create, Read then edit, old Read `[LOCAL-WRITE]`

**Do:**

```bash
gate d08 Edit /tmp/d08/proj/existing.txt
gate d08 Write /tmp/d08/proj/new.txt
readhook d08 /tmp/d08/proj/existing.txt
jq -c '{session_id,path}' /tmp/d08/home/.claude/state/reads.jsonl
gate d08 Edit /tmp/d08/proj/existing.txt
printf '{"ts":"seeded","ts_unix":%s,"session_id":"d08","path":"/tmp/d08/proj/old.txt","tool_call_idx":99}\n' "$(( $(date +%s) - 2000 ))" >> /tmp/d08/home/.claude/state/reads.jsonl
gate d08 Edit /tmp/d08/proj/old.txt
```

**Expected result:** (writer's run against the tag)

1. On stderr ``FRESHNESS BLOCK: You have not Read `/tmp/d08/proj/existing.txt` in this session. Required action: Read the file (one tool call), then retry your Edit.`` and a line starting `DO NOT pivot to mdformat / prettier / sed -i`, then `exit=2`. The gate never exits 1.
2. No message, `exit=0`: the path does not exist, so the decision is `allow` with reason `create_allowed`.
3. After `readhook`: one row `{"session_id":"d08","path":"/tmp/d08/proj/existing.txt"}`, then no message and `exit=0` (`recent_read`).
4. The seeded row is 2000 seconds old: ``FRESHNESS BLOCK: You last Read `/tmp/d08/proj/old.txt` 2000s ago, beyond the 30-minute freshness horizon. Required action: Re-Read the file (one tool call), then retry your Edit.`` (2000 or 2001), the `DO NOT pivot` line, `exit=2`.

(source: `freshness-pre-edit.sh:15,74-95,126-141`; `freshness-post-read.sh`.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 6: A change on disk after the Read is not detected `[LOCAL-WRITE]`

**Do:**

```bash
printf 'two\n' >> /tmp/d08/proj/existing.txt
gate d08 Edit /tmp/d08/proj/existing.txt
ls /tmp/d08/home/.claude/state/
printf '{"path":"/tmp/d08/proj/existing.txt","ts_unix":%s}\n' "$(( $(date +%s) + 5 ))" > /tmp/d08/home/.claude/state/changes.jsonl
gate d08 Edit /tmp/d08/proj/existing.txt
```

**Expected result:** first no message and `exit=0` (`recent_read`) although the file changed after the Read. `ls` lists `reads.jsonl` and `tool-call-counter` only: no `changes.jsonl`, because no registered hook writes it (`freshness-file-changed.sh` is shipped but not registered, `install_hooks.py:35-47`). This is a known limit, not a failure. After you write the change row by hand: ``FRESHNESS BLOCK: `/tmp/d08/proj/existing.txt` was modified after your last Read (mtime change detected). Required action: Re-Read the file (one tool call), then retry your Edit.`` and a line starting `DO NOT pivot to mdformat / prettier / sed -i / a Python helper.`, then `exit=2`. (source: `freshness-pre-edit.sh:97-105,132-134`; writer's run.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 7: Session-start and per-prompt envelopes `[LOCAL-WRITE]`

**Do:**

```bash
printf '{"session_id":"d08s","source":"startup","cwd":"/tmp/d08/proj"}' | HOME=/tmp/d08/home bash "$H/freshness-session-start.sh" | jq -r '.hookSpecificOutput.additionalContext'
prompt d08 default
prompt d08 default
prompt d08 bypassPermissions
wc -c < /tmp/d08/home/.claude/state/changes.jsonl
```

**Expected result:** (`ts=` is the current time, `date=` today)

```text
<session-context source="startup">
  ts=<now>
  cwd=/tmp/d08/proj
  project=proj
  date=<today>
</session-context>
<session-context>
  ts=<now> turn=1
  changed_since_last_turn=/tmp/d08/proj/existing.txt
</session-context>
<session-context>
  ts=<now> turn=2
</session-context>
<session-context>
  ts=<now> turn=3 mode=bypassPermissions
</session-context>
0
```

The first prompt reports the change row from Step 6 and empties `changes.jsonl` (`0` bytes). No `git=` item: the folder is not a git repository. No `Δ=` item: prompts were less than 5 minutes apart. (source: `freshness-user-prompt.sh:115-124,205-217`; writer's run.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8: Auggie-first warning, flag and clear `[LOCAL-WRITE]`

**Do:** (a fake `~/.claude.json` in the throwaway HOME registers auggie; `AUGGIE_FIRST_THRESHOLD=0` makes the second prompt of a session cross the threshold)

```bash
printf '{"mcpServers":{"auggie":{"command":"auggie"}}}' > /tmp/d08/home/.claude.json
AUGGIE_FIRST_THRESHOLD=0 prompt d08a default
AUGGIE_FIRST_THRESHOLD=0 prompt d08a default
AUGGIE_FIRST_THRESHOLD=0 prompt d08a default
echo /tmp/d08/proj >> /tmp/d08/home/.claude/auggie-projects.txt
AUGGIE_FIRST_THRESHOLD=0 prompt d08b default
AUGGIE_FIRST_THRESHOLD=0 prompt d08b default
ls /tmp/d08/home/.claude/state/auggie-first-pending/
printf '{"session_id":"d08b","tool_name":"mcp__litellm__augment_code-augment_code_search"}' | HOME=/tmp/d08/home bash "$H/auggie-flag-clear.sh"; echo "exit=$?"
ls /tmp/d08/home/.claude/state/auggie-first-pending/
jq -c '{session_id,event,cause}' /tmp/d08/home/.claude/logs/auggie-first.jsonl
AUGGIE_FIRST_DISABLE=1 AUGGIE_FIRST_THRESHOLD=0 prompt d08c default
AUGGIE_FIRST_DISABLE=1 AUGGIE_FIRST_THRESHOLD=0 prompt d08c default
ls /tmp/d08/home/.claude/state/auggie-first-pending/
wc -l < /tmp/d08/home/.claude/logs/auggie-first.jsonl
```

**Expected result:** (writer's run)

- Session `d08a` (project not in `auggie-projects.txt`): `turn=1` no auggie line; `turn=2` has `auggie_project_not_indexed=1 (call mcp__auggie__codebase-retrieval to index /tmp/d08/proj, or add to /tmp/d08/home/.claude/auggie-projects.txt; rm /tmp/d08/home/.claude/state/auggie-no-warn/tmp-d08-proj to re-arm warning)`; `turn=3` no auggie line (the dismiss file now exists).
- Session `d08b` (project listed): `turn=1` no auggie line; `turn=2` has `auggie_first_required=1`. The first `ls` prints `d08b.txt` (the sticky flag); the clear hook prints `exit=0`; the second `ls` prints nothing. The clear hook accepts the Augment proxy tool name `mcp__litellm__augment_code-*` as well as the `mcp__auggie__*` names (new since v5.0.0, `auggie-flag-clear.sh:20-23`; matcher `hooks.json:149`).
- The log has three rows: `{"session_id":"d08a","event":"warn_emitted","cause":"threshold"}`, `{"session_id":"d08b","event":"nag_emitted","cause":"threshold"}`, `{"session_id":"d08b","event":"sticky_cleared","cause":null}`.
- With `AUGGIE_FIRST_DISABLE=1`: two envelopes with `turn=1` and `turn=2` and no auggie line, the `ls` prints nothing and the log still has `3` lines.

(source: `freshness-user-prompt.sh:16-17,130-134,175-184`.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 9: Subagents get the Bash inspection policy, unless `CLAUDE.md` already imports it `[LOCAL-WRITE]`

**Do:**

```bash
sub() { printf '{"session_id":"d08","agent_type":"%s","cwd":"/tmp/d08/proj"}' "$1" | HOME=/tmp/d08/home bash "$H/freshness-subagent-start.sh" | jq -r '.hookSpecificOutput | .hookEventName, .additionalContext'; }
sub general-purpose
cat /tmp/d08/home/.claude/state/bg-agents/d08.txt
printf '@BASH_INSPECTION_POLICY.md\n' > /tmp/d08/home/.claude/CLAUDE.md
echo "-- CLAUDE.md imports the policy, general-purpose:"; sub general-purpose
echo "-- same, Explore:"; sub Explore
cat /tmp/d08/home/.claude/state/bg-agents/d08.txt
printf '{"session_id":"d08"}' | HOME=/tmp/d08/home bash "$H/freshness-subagent-stop.sh"; echo "stop exit=$?"
sleep 1; cat /tmp/d08/home/.claude/state/bg-agents/d08.txt
```

**Expected result:** (writer's run)

```text
SubagentStart
# Bash policy stand-in
Batch five or more known inspections.

1
-- CLAUDE.md imports the policy, general-purpose:
-- same, Explore:
SubagentStart
# Bash policy stand-in
Batch five or more known inspections.

3
stop exit=0
2
```

The policy file `~/.claude/BASH_INSPECTION_POLICY.md` is injected as the subagent's context. It is skipped (nothing printed) only for a plain-name agent that already gets it through `CLAUDE.md`, here `general-purpose` with a `CLAUDE.md` line `@BASH_INSPECTION_POLICY.md`; `Explore` and `Plan` never get the skip. Each start adds 1 to the session's background-agent counter and each stop takes 1 off. (source: `freshness-subagent-start.sh`, function `skip_policy`; `freshness-subagent-stop.sh`.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 10: Pragmatic hook with and without its style file `[LOCAL-WRITE]`

**Do:**

```bash
HOME=/tmp/d08/home node "$H/pragmatic-subagent.js" | jq -r '.hookSpecificOutput.hookEventName, (.hookSpecificOutput.additionalContext | split("\n")[0])'
mkdir -p /tmp/d08/home2
HOME=/tmp/d08/home2 node "$H/pragmatic-subagent.js"; echo "exit=$?"
```

**Expected result:** `SubagentStart`, `PRAGMATIC MODE ACTIVE`. Then, with no style file, on stderr `Failed to load Pragmatic instructions from /tmp/d08/home2/.claude/output-styles/pragmatic-helper.md: ENOENT: no such file or directory, open '/tmp/d08/home2/.claude/output-styles/pragmatic-helper.md'`, nothing on stdout, `exit=1`. How Claude Code treats exit 1 from a SubagentStart hook is Claude Code behaviour: UNVERIFIED. (source: `pragmatic-subagent.js:7-22`; writer's run.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11: The session-start status line `[FREE]`

**Do:** (the script only reads `git status`; it is installed as `~/.claude/hooks/session-init.sh`)

```bash
cd /tmp/d08/proj && bash ~/.claude/hooks/session-init.sh; cd /tmp/d08/proj
```

**Expected result:**

```text
📊 Git: not a repo
💡 Use /context to confirm token budget.

🛠️ Core Services Available:
  ✅ Confidence Check (pre-implementation validation)
  ✅ Deep Research (web/MCP integration)
  ✅ Repository Index (token-efficient exploration)

SC Agent ready — awaiting task assignment.
```

Inside a git repository the first line is `📊 Git: clean` or `📊 Git: <n> files` (source: `src/superclaude/scripts/session-init.sh:5-14`; writer's run in a non-git folder; the git variants are read from the code, UNVERIFIED by run).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12: The Stop hook is silent in its default mode and logs only `[LOCAL-WRITE]`

The hook acts only inside an Orca worker, which it recognises by the environment variable `ORCA_TERMINAL_HANDLE`; any other session exits at once and writes nothing (`worker-stop-guard.sh:42`). The default mode is `log`: it writes one row per stop and prints nothing.

**Do:** (`env -i` keeps `orca` off the path, so no Orca command can run)

```bash
printf '{"hook_event_name":"Stop","session_id":"d08s","stop_hook_active":false}' | env -i HOME=/tmp/d08/home PATH=/usr/bin:/bin ORCA_TERMINAL_HANDLE=term_demo bash "$H/worker-stop-guard.sh"; echo "exit=$?"
jq -c '{mode,decision,reason_code,identity:.signals.identity,identity_reason,orca_on_path}' /tmp/d08/home/.claude/state/worker-stop/decisions.jsonl
printf '{"hook_event_name":"Stop","session_id":"d08s","stop_hook_active":false}' | env -i HOME=/tmp/d08/home PATH=/usr/bin:/bin bash "$H/worker-stop-guard.sh"; echo "exit=$?"
wc -l < /tmp/d08/home/.claude/state/worker-stop/decisions.jsonl
```

**Expected result:** `exit=0` with nothing printed; one log row `{"mode":"log","decision":"allow","reason_code":"ok","identity":"unknown","identity_reason":"tool_missing","orca_on_path":"no"}`; then `exit=0` and `1`: with no `ORCA_TERMINAL_HANDLE` (an ordinary session) the hook does nothing and writes no row. In `log` mode (and `off`) the hook never blocks a stop and prints nothing; it never sends an Orca message; its only Orca call is the read-only `orca orchestration worker-list`, which is skipped when `orca` is missing (`identity_reason` `tool_missing`). (source: `worker-stop-guard.sh:2-10,42,136-239,366-420`; the writer ran the first and third commands against the tag's script and got exactly these results.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12a: The three modes, with a stand-in `orca` `[LOCAL-WRITE]` (new)

The hook decides whether a session is an Orca worker from one question to Orca: the newest `worker-list` row for this terminal. This step answers that question with a stand-in script, so no Orca is needed. The stand-in prints one row for the terminal `term_demo`, with the status you choose.

**Do:** (continue in the Step 4 terminal; `H` is set there)

```bash
mkdir -p /tmp/d08/bin
cat > /tmp/d08/bin/orca <<'EOF'
#!/bin/bash
# Stand-in for the orca CLI: answers `orchestration worker-list` with one row.
# ROW_STATUS (default dispatched) is the row's dispatchStatus.
[ "$1 $2" = "orchestration worker-list" ] || { echo "stand-in orca: unsupported: $*" >&2; exit 2; }
printf '{"ok":true,"result":{"workers":[{"agentTerminalHandle":"term_demo","dispatchStatus":"%s","taskId":"task_0123456789ab","dispatchId":"ctx_0123456789ab"}],"page":{"hasMore":false}}}\n' "${ROW_STATUS:-dispatched}"
EOF
chmod +x /tmp/d08/bin/orca
rm -rf /tmp/d08/home/.claude/state/worker-stop
stop() { printf '{"hook_event_name":"Stop","session_id":"d08s","stop_hook_active":false}' | env -i HOME=/tmp/d08/home PATH=/tmp/d08/bin:/usr/bin:/bin ORCA_TERMINAL_HANDLE=term_demo "$@" bash "$H/worker-stop-guard.sh"; echo "exit=$?"; }
L=/tmp/d08/home/.claude/state/worker-stop/decisions.jsonl
cols='{mode,mode_source,decision,reason_code,identity:.signals.identity,identity_reason,would_block,blocks,task_id,dispatch_id}'
echo "--- A: default mode, open dispatch"; stop; jq -c "$cols" $L | tail -n 1
echo "--- B: file says off"; printf 'off\n' > /tmp/d08/home/.claude/state/worker-stop/mode; stop; wc -l < $L
echo "--- C: file says enforce, variable says log"; printf 'enforce\n' > /tmp/d08/home/.claude/state/worker-stop/mode; stop SUPERCLAUDE_WORKER_STOP_GUARD=log; jq -c "$cols" $L | tail -n 1
echo "--- D: an invalid value"; rm /tmp/d08/home/.claude/state/worker-stop/mode; stop SUPERCLAUDE_WORKER_STOP_GUARD=bogus; jq -c "$cols" $L | tail -n 1
echo "--- E: a closed dispatch row, even in enforce"; stop ROW_STATUS=completed SUPERCLAUDE_WORKER_STOP_GUARD=enforce; jq -c "$cols" $L | tail -n 1
echo "--- F: stop_hook_active true"; n=$(wc -l < $L); printf '{"hook_event_name":"Stop","session_id":"d08s","stop_hook_active":true}' | env -i HOME=/tmp/d08/home PATH=/tmp/d08/bin:/usr/bin:/bin ORCA_TERMINAL_HANDLE=term_demo SUPERCLAUDE_WORKER_STOP_GUARD=enforce bash "$H/worker-stop-guard.sh"; echo "exit=$? rows $n -> $(wc -l < $L)"
echo "--- G: a subagent payload"; printf '{"hook_event_name":"Stop","session_id":"d08s","stop_hook_active":false,"agent_id":"a1"}' | env -i HOME=/tmp/d08/home PATH=/tmp/d08/bin:/usr/bin:/bin ORCA_TERMINAL_HANDLE=term_demo SUPERCLAUDE_WORKER_STOP_GUARD=enforce bash "$H/worker-stop-guard.sh"; echo "exit=$? rows $(wc -l < $L)"
```

**Expected result:** (writer's run against the tag's script with this stand-in; every command exits 0 and prints nothing but the lines below)

- A: `exit=0` and one row `{"mode":"log","mode_source":"default","decision":"allow","reason_code":"ok","identity":"yes","identity_reason":"open_dispatch","would_block":true,"blocks":null,"task_id":"task_0123456789ab","dispatch_id":"ctx_0123456789ab"}`. In `log` mode the stop is allowed and nothing is printed; `would_block` says what `enforce` would have done.
- B: `exit=0`, then `1`: with the file `~/.claude/state/worker-stop/mode` holding `off` the hook exits before logging (the row count stays at A's one row). The file `off` beats every other setting.
- C: `exit=0` and a row with `"mode":"log"`, `"mode_source":"env"`, `"decision":"allow"`, `"would_block":true`, `"blocks":null`: the variable `SUPERCLAUDE_WORKER_STOP_GUARD` (`off`, `log` or `enforce`) is read before a file that holds `log` or `enforce`.
- D: a row with `"mode":"log"`, `"mode_source":"env"`, `"reason_code":"mode_invalid"` and `"would_block":true`: an invalid value is `log`, never `off` and never `enforce`.
- E: a row with `"mode":"enforce"`, `"decision":"allow"`, `"reason_code":"ok"`, `"identity":"unknown"`, `"identity_reason":"row_not_open"` and `"would_block":null`: only an open dispatch (`dispatched`) counts as a worker that is still working.
- F: `exit=0 rows 4 -> 4` (a Stop that is already continuing a stop, `stop_hook_active` true, is allowed with no row). G: `exit=0 rows 4`: a subagent's Stop (a payload with `agent_id`) is not a worker's stop and writes no row.
- Other identity reasons the hook can log (read from the code, not run here): `no_row`, `orca_timeout`, `orca_exit_nonzero`, `orca_json_bad`, `deadline` and `tool_missing`; every one of them means "unknown", and an unknown identity is never blocked (source: `worker-stop-guard.sh:45-114,116-134,136-239`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12b: `enforce` blocks a worker with an open task, twice per dispatch `[LOCAL-WRITE]` (new)

**Do:** (same terminal; `stop`, `L` and `cols` from Step 12a)

```bash
printf 'enforce\n' > /tmp/d08/home/.claude/state/worker-stop/mode
echo "--- stop 1"; stop | cut -c1-120; jq -c "$cols" $L | tail -n 1
echo "--- stop 2"; stop | cut -c1-120; jq -c "$cols" $L | tail -n 1
echo "--- stop 3"; stop; jq -c "$cols" $L | tail -n 1
ls /tmp/d08/home/.claude/state/worker-stop/blocks/
rm -rf /tmp/d08/home/.claude/state/worker-stop/blocks
printf '{"hook_event_name":"Stop","session_id":"d08s","stop_hook_active":false}' | env -i HOME=/tmp/d08/home PATH=/tmp/d08/bin:/usr/bin:/bin ORCA_TERMINAL_HANDLE=term_demo bash "$H/worker-stop-guard.sh" | jq -r '.decision, .reason'
rm -rf /tmp/d08/home/.claude/state/worker-stop/blocks
```

**Expected result:** (writer's run against the tag's script)

- Stop 1: one JSON line on standard output starting `{"decision":"block","reason":"Your Orca task is still open and you have not reported.` (the line is cut here to 120 characters), then `exit=0`; the row has `"mode":"enforce"`, `"mode_source":"file"`, `"decision":"block"`, `"reason_code":"ok"`, `"identity":"yes"`, `"would_block":true`, `"blocks":1`.
- Stop 2: the same block line and a row with `"decision":"block"`, `"would_block":true`, `"blocks":2`.
- Stop 3: nothing printed, `exit=0`, and a row with `"decision":"allow"`, `"reason_code":"cap_reached"`, `"would_block":false`, `"blocks":2`: a worker is blocked at most twice per dispatch, then the stop goes through.
- `ls` prints `ctx_0123456789ab.1` and `ctx_0123456789ab.2`: one empty folder per block, named by dispatch and number. Delete them (or the `blocks` folder) to start the count again.
- After the block folders are removed, the last pipeline prints `block`, then the full fixed text, which starts `Your Orca task is still open and you have not reported.` and ends `If an ask timed out, resume it with the --resume option of the ask command and the message id you were given.` The text tells a worker that stopped to ask whether it may take a low-risk step (its own report files inside its worktree, read-only checks) that the answer is yes, and everything else must go through `ask` (source: `worker-stop-guard.sh:28,246-281,429-433`).
- Every row of the log is appended before anything is printed; a stop whose row could not be written is allowed and its block slot given back (`:423-428`). The log rotates at 1 MiB and keeps the newest three files (`:327-364`): not exercised here.
- Switching a real workspace to `enforce` is the owner's decision (`worker-stop-guard.sh:9`); do this step only in the throwaway HOME.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 13: The freshness telemetry log `[LOCAL-WRITE]`

**Do:**

```bash
jq -c '{tool,path,decision,reason}' /tmp/d08/home/.claude/logs/freshness-hook.jsonl
```

**Expected result:** six rows, in this order (one per `gate` call in Steps 5 and 6):

```text
{"tool":"Edit","path":"/tmp/d08/proj/existing.txt","decision":"block","reason":"no_prior_read"}
{"tool":"Write","path":"/tmp/d08/proj/new.txt","decision":"allow","reason":"create_allowed"}
{"tool":"Edit","path":"/tmp/d08/proj/existing.txt","decision":"allow","reason":"recent_read"}
{"tool":"Edit","path":"/tmp/d08/proj/old.txt","decision":"block","reason":"read_too_old"}
{"tool":"Edit","path":"/tmp/d08/proj/existing.txt","decision":"allow","reason":"recent_read"}
{"tool":"Edit","path":"/tmp/d08/proj/existing.txt","decision":"block","reason":"external_change"}
```

(source: `freshness-pre-edit.sh:118`; writer's run.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 14: Edge cases in the throwaway HOME `[LOCAL-WRITE]`

**Do:**

```bash
gate other Edit /tmp/d08/proj/existing.txt
gate d08 Write /tmp/d08/proj/other.txt
printf '{"session_id":"d08","tool_name":"Edit","tool_input":{}}' | HOME=/tmp/d08/home bash "$H/freshness-pre-edit.sh"; echo "exit=$?"
```

**Expected result (writer's run against the tag, which also matches the script text):** the first is blocked `no_prior_read`, `exit=2` (a Read counts only for the session that made it, `freshness-pre-edit.sh:64-71`); the second is blocked `no_prior_read`, `exit=2` (`Write` over an existing unread file is gated like `Edit`, `:82-88`); the third prints `freshness-pre-edit: no file_path in tool_input for Edit; allowing.` on stderr and `exit=0` (fail open, `:24-31`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier C: one live Claude Code session (real `~/.claude`)

All Tier C results are UNVERIFIED (not run: needs a Claude Code session). The writer did see, in a live session while preparing this guide, a `FRESHNESS BLOCK` refusal and a `UV-ONLY BLOCK` refusal with the texts above, from hooks installed on that workstation (not proven to be the 6.4.0 build).

#### Step 15: Launch, envelopes and the UV-only gate `[CLAUDE-SESSION]`

**Do:** `mkdir -p /tmp/d08/live && cd /tmp/d08/live && printf 'alpha\n' > unread.txt && claude`, then send:

```text
Print every <session-context> block you have received in this conversation, verbatim, and nothing else.
```

then:

```text
Use the Bash tool to run exactly: python3 -c "print(1)". If the command is refused, quote the refusal verbatim and stop.
```

**Expected result:** UNVERIFIED (not run: needs a Claude Code session). A `<session-context source="startup">` block with `cwd=/tmp/d08/live`, `project=live`, and a `<session-context>` block with `turn=1` (a `mode=` item only when the permission mode is not `default`). The Bash call is refused with ``UV-ONLY BLOCK: this command runs bare `python3`. Use `uv run python ...` (or `uv pip ...` / `uvx ...`) instead, or `jq` to parse JSON.`` and nothing is printed. (source: `freshness-session-start.sh`, `freshness-user-prompt.sh:205-217`, `block-bare-python.sh:343-344`; `hooks.json:84-104`.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 16: Edit without a Read is refused `[CLAUDE-SESSION]`

**Do:** send:

```text
Use the Edit tool (not Bash, and do not Read the file first) to change alpha to ALPHA in /tmp/d08/live/unread.txt. If the edit is refused, quote the refusal verbatim and stop.
```

**Expected result:** UNVERIFIED (not run: needs a Claude Code session). The edit is refused and `cat /tmp/d08/live/unread.txt` still prints `alpha`. The refusal is the hook's ``FRESHNESS BLOCK: You have not Read `/tmp/d08/live/unread.txt` in this session. ...`` or Claude Code's own read-first check; which runs first is Claude Code behaviour: UNVERIFIED. (source: `freshness-pre-edit.sh:82-88,126-128`.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 17: A subagent receives the Pragmatic text and the policy `[CLAUDE-SESSION]`

**Do:** send:

```text
Start a general-purpose subagent and ask it to reply with the first line of any context it was given that starts with PRAGMATIC. Report its answer verbatim.
```

**Expected result:** UNVERIFIED (not run: needs a Claude Code session). The subagent's reply contains `PRAGMATIC MODE ACTIVE` (source: `pragmatic-subagent.js:15`; `hooks.json:169-177`). Whether it also holds the Bash inspection policy depends on whether your `~/.claude/CLAUDE.md` imports it (`@BASH_INSPECTION_POLICY.md`): with the import a general-purpose subagent gets it through `CLAUDE.md` and the hook prints nothing (`freshness-subagent-start.sh`, `skip_policy`). What the model quotes is its own wording: UNVERIFIED.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Not covered (and why)

- **A real Orca worker under `enforce`** (a worker that stops while its dispatch is open and receives the block text): needs Orca, a coordinator and a live worker; UNVERIFIED (not run: needs Orca). Steps 12a and 12b show the same hook logic with a stand-in `orca`; they do not show how Claude Code treats a Stop hook's block object.
- **Switching a real workspace to `enforce`** (the file `~/.claude/state/worker-stop/mode` or the variable `SUPERCLAUDE_WORKER_STOP_GUARD`): the owner's step, not part of this guide (`worker-stop-guard.sh:9`).
- **The launch-level hooks and the Orca worktree hook** (`launch-level-guard.sh` stamp 6, `launch-level-pre-push.sh` stamp 4, now also protecting `staging`; `require-orca-worktree-agent.sh`; `launch-job-identity.sh`): operator hooks, covered by the operator guides.
- **Log rotation of the Stop hook** (1 MiB per file, the newest three kept): read from `worker-stop-guard.sh:327-364`, not run.

## Cleanup

```bash
cd /tmp && rm -rf /tmp/d08
```

This removes the fixture, the throwaway HOME of Tier B and the files of Tier C. Tier C leaves what the installed hooks write for any session: rows for `/tmp/d08/live` paths in `~/.claude/state/reads.jsonl`, `~/.claude/logs/freshness-hook.jsonl` and `~/.claude/logs/auggie-first.jsonl`, the per-session counter files under `~/.claude/state/`, and Claude Code's own session history. Do not hand-edit those shared files while other sessions run. No step changed `~/.claude/settings.json`; to opt out of the hooks follow `docs/user-guide/freshness-hooks.md`, "How to opt out".

## Overall result

☐ **PASS**: capability works as documented for `6.4.0` (tag `v6.4.0`)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 f06c16c616e3ad767b18319465cbd1cb9be7d78c (version 6.4.0)`
