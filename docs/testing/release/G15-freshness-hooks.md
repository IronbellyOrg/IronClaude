# Freshness hooks

covers: hook:freshness-session-start.sh, hook:freshness-user-prompt.sh, hook:freshness-pre-edit.sh, hook:freshness-post-read.sh, hook:freshness-file-changed.sh, hook:freshness-subagent-start.sh, hook:freshness-subagent-stop.sh, hook:auggie-flag-clear.sh

The freshness hooks block an `Edit` or `Write` of an existing file that the session has not Read (or Read more than 30 minutes ago), add a `<session-context>` block to every session start and prompt, count running subagents, and raise and clear the auggie-first flag. This file refreshes the 5.0.0 guide D09 (maintained copy `docs/testing/release/guides/D09-hooks-freshness-pragmatic.md`): a step either gives its own text or points at that copy with a `reuse:` line and a new `**Expected result:**` for this release. The pragmatic subagent hook of that guide belongs to group G17.

`H` is the hooks folder of the installed candidate (`~/.claude/hooks`: the Coder test template, or the stand-in install) and `SETTINGS` its `settings.json`: both are only read. Every hook is run from there with `env -i` and `HOME=/tmp/d09/home`, so all state and log files land in the throwaway folder `/tmp/d09`. Five of the eight hooks of this group (`freshness-session-start.sh`, `freshness-user-prompt.sh`, `freshness-post-read.sh`, `freshness-subagent-stop.sh`, `freshness-file-changed.sh`) have no behaviour test in `tests/` (checked on this tree) and get a full new Tier B run; `freshness-pre-edit.sh` has `tests/hooks/test_freshness_pre_edit_create_case.py`, `freshness-subagent-start.sh` has `tests/hooks/test_freshness_subagent_start_policy.py` and `auggie-flag-clear.sh` has `tests/hooks/test_auggie_first.py` and `tests/hooks/test_auggie_flag_clear_mcp_prefix.py` (covered by C1). The installer's copy and registration of every script is covered by C1 in `tests/cli/test_install_hooks.py`.

## Steps

### Tier A - free smoke on the installed candidate (read only)

#### Step 1: tools and registrations

**Do:**

reuse: docs/testing/release/guides/D09-hooks-freshness-pragmatic.md Steps 1 and 2 (Do blocks)

**Expected result:** the version line, a path each for `jq` and `node`, and the eight registration lines below in any order; `ls` shows `freshness-file-changed.sh` (installed, not registered).

`superclaude --version` prints `SuperClaude, version <version>` (never typed here). The registration listing holds these eight lines:

```text
SessionStart * ~/.claude/hooks/freshness-session-start.sh
UserPromptSubmit - ~/.claude/hooks/freshness-user-prompt.sh
PreToolUse Edit|Write ~/.claude/hooks/freshness-pre-edit.sh
PostToolUse Read ~/.claude/hooks/freshness-post-read.sh
PostToolUse mcp__auggie__.*|mcp__auggie-mcp__.*|mcp__airis-mcp-gateway__auggie_.*|mcp__litellm__augment_code-.* ~/.claude/hooks/auggie-flag-clear.sh
SubagentStart - ~/.claude/hooks/freshness-subagent-start.sh
SubagentStart - node "$HOME/.claude/hooks/pragmatic-subagent.js"
SubagentStop - ~/.claude/hooks/freshness-subagent-stop.sh
```

Changed since 5.0.0: the `auggie-flag-clear.sh` matcher now also holds `mcp__litellm__augment_code-.*` (the Augment proxy tools). No line names `freshness-file-changed.sh`. Other hooks you added are filtered out by the `grep`.

**Result:** (the runner fills this in)

### Tier B - hooks run with a fed event in a throwaway HOME

Run this tier in one shell and in the order given: the first entry builds the folder `/tmp/d09` and the helper functions that the later entries use. Remove `/tmp/d09` by that literal path when the tier is done.

#### hook: freshness-pre-edit.sh

**Do:**

```bash
H="${H:-$HOME/.claude/hooks}"; SETTINGS="${SETTINGS:-$HOME/.claude/settings.json}"
[ ! -e /tmp/d09 ] || echo "STOP: remove /tmp/d09 first"
mkdir -p /tmp/d09/home /tmp/d09/proj
printf 'one\n' > /tmp/d09/proj/existing.txt
printf 'old\n' > /tmp/d09/proj/old.txt
printf 'other\n' > /tmp/d09/proj/other.txt
cd /tmp/d09/proj
P=/usr/local/bin:/usr/bin:/bin
# hk <script>: run an installed hook with the event on stdin, in the throwaway HOME and a clean environment
hk() { env -i HOME=/tmp/d09/home PATH="$P" AUGGIE_FIRST_THRESHOLD="${AUGGIE_FIRST_THRESHOLD:-}" AUGGIE_FIRST_DISABLE="${AUGGIE_FIRST_DISABLE:-0}" bash "$H/$1"; }
# reg <script>: how many hook commands in settings.json name the script
reg() { jq -r --arg s "$1" '[.. | objects | .command? | strings | select(contains($s))] | length' "$SETTINGS"; }
# gate <session> <tool> <path>: the PreToolUse event for an Edit or Write
gate() {
  printf '{"session_id":"%s","tool_name":"%s","cwd":"/tmp/d09/proj","tool_input":{"file_path":"%s"}}' "$1" "$2" "$3" | hk freshness-pre-edit.sh 2>&1; echo "exit=$?"
}
# readhook <session> <path>: the PostToolUse(Read) event of a successful Read
readhook() {
  printf '{"session_id":"%s","tool_name":"Read","tool_input":{"file_path":"%s"},"tool_response":{}}' "$1" "$2" | hk freshness-post-read.sh
}
# prompt <session> <permission_mode>: the UserPromptSubmit event; prints the envelope
prompt() {
  printf '{"session_id":"%s","cwd":"/tmp/d09/proj","permission_mode":"%s"}' "$1" "$2" | hk freshness-user-prompt.sh | jq -r '.hookSpecificOutput.additionalContext'
}
echo "registered=$(reg freshness-pre-edit.sh)"
# Edit of an existing file with no Read in this session:
printf '{"session_id":"d09","tool_name":"Edit","cwd":"/tmp/d09/proj","tool_input":{"file_path":"/tmp/d09/proj/existing.txt"}}' | hk freshness-pre-edit.sh 2>&1; echo "exit=$?"
```

reuse: docs/testing/release/guides/D09-hooks-freshness-pragmatic.md Steps 6 to 10 and 15 (Do blocks)

**Expected result:** `registered=1`, then `` FRESHNESS BLOCK: You have not Read `/tmp/d09/proj/existing.txt` in this session. Required action: Read the file (one tool call), then retry your Edit. `` and `exit=2`.

The block message is followed by a line starting `DO NOT pivot to mdformat / prettier / sed -i`. The gate never exits 1. The reused steps then give, in order (each ends with `exit=<n>` from `gate`):

- Step 6, `Write` of a path that does not exist: no message, `exit=0` (`create_allowed`).
- Step 7, after `readhook`: one reads row `{"session_id":"d09","path":"/tmp/d09/proj/existing.txt"}`, then no message and `exit=0` (`recent_read`).
- Step 8, a Read row 2000 seconds old: `` FRESHNESS BLOCK: You last Read `/tmp/d09/proj/old.txt` 2000s ago, beyond the 30-minute freshness horizon. `` (2000 or 2001) and `exit=2`.
- Step 9, the file changed after the Read: no message and `exit=0`; `ls` of the state folder shows `reads.jsonl` and `tool-call-counter`, no `changes.jsonl`.
- Step 10, a change row written by hand: `` FRESHNESS BLOCK: `/tmp/d09/proj/existing.txt` was modified after your last Read (mtime change detected). `` and `exit=2`.
- Step 15, the telemetry has six rows, in order: `block no_prior_read`, `allow create_allowed`, `allow recent_read`, `block read_too_old`, `allow recent_read`, `block external_change`. The Step 5 call of 5.0.0 is the call above.

**Result:** (the runner fills this in)

#### hook: freshness-post-read.sh

**Do:**

```bash
echo "registered=$(reg freshness-post-read.sh)"
printf '{"session_id":"d09r","tool_name":"Read","tool_input":{"file_path":"/tmp/d09/proj/other.txt"},"tool_response":{"success":false}}' | hk freshness-post-read.sh; echo "failed read exit=$?"
echo "rows after a failed read: $(grep -c '"session_id":"d09r"' /tmp/d09/home/.claude/state/reads.jsonl)"
readhook d09r /tmp/d09/proj/other.txt; echo "read exit=$?"
jq -c 'select(.session_id=="d09r") | {session_id,path,tool_call_idx}' /tmp/d09/home/.claude/state/reads.jsonl
printf '{"session_id":"d09r","tool_name":"Read","tool_input":{}}' | hk freshness-post-read.sh; echo "no path exit=$?"
```

**Expected result:** `registered=1`, `failed read exit=0`, `rows after a failed read: 0`, `read exit=0`, then exactly one row `{"session_id":"d09r","path":"/tmp/d09/proj/other.txt","tool_call_idx":1}` and `no path exit=0`.

A Read that reports `success:false` (or an `error`, or `is_error:true`) is not recorded; an event with no path is ignored. The hook never exits non-zero. It is registered `async`, so no later step waits on it.

**Result:** (the runner fills this in)

#### hook: freshness-file-changed.sh

**Do:**

```bash
echo "registered=$(reg freshness-file-changed.sh)"
printf '{"file_path":"/tmp/d09/proj/other.txt","event":"change"}' | hk freshness-file-changed.sh; echo "read path exit=$?"
printf '{"file_path":"/tmp/d09/proj/never-read.txt","event":"change"}' | hk freshness-file-changed.sh; echo "unread path exit=$?"
jq -c '{path,change_type}' /tmp/d09/home/.claude/state/changes.jsonl
```

**Expected result:** `registered=0`, `read path exit=0`, `unread path exit=0`, then two rows: `{"path":"/tmp/d09/proj/existing.txt","change_type":null}` (the row Step 10 of the entry above wrote by hand) and `{"path":"/tmp/d09/proj/other.txt","change_type":"change"}`.

The script is installed but not registered (a `FileChanged` matcher takes only literal file names, so the 5.0.0 design never fired), which is why `registered=0` is the expected value and the `external_change` branch of the gate only sees rows written by hand or by this script. A path nobody Read in the last 24 hours writes no row. If a later release registers it, `registered` becomes 1 and this expectation must be updated with it.

**Result:** (the runner fills this in)

#### hook: freshness-session-start.sh

**Do:**

```bash
echo "registered=$(reg freshness-session-start.sh)"
printf '{"session_id":"d09s","source":"startup","cwd":"/tmp/d09/proj"}' | hk freshness-session-start.sh | jq -r '.hookSpecificOutput | .hookEventName, .additionalContext'
printf '{"session_id":"d09s","source":"resume","cwd":"/tmp/d09/proj"}' | hk freshness-session-start.sh | jq -r '.hookSpecificOutput.additionalContext'
cat /tmp/d09/home/.claude/state/turns/d09s.txt
```

**Expected result:** `registered=1`, `SessionStart`, then the startup block, then the resume block, then `0`.

```text
<session-context source="startup">
  ts=<now>
  cwd=/tmp/d09/proj
  project=proj
  date=<today>
</session-context>
<session-context source="resume">
  ts=<now>
  cwd=/tmp/d09/proj
</session-context>
```

`ts=` is the current time and `date=` today. The resume block has no `project=` or `date=` line, no `resumed_after=` (this session has sent no prompt yet) and no `git=` line (`/tmp/d09/proj` is not a git repository). The turn counter file holds `0`.

**Result:** (the runner fills this in)

#### hook: freshness-user-prompt.sh

**Do:**

```bash
echo "registered=$(reg freshness-user-prompt.sh)"
prompt d09u default
prompt d09u default
prompt d09u bypassPermissions
wc -c < /tmp/d09/home/.claude/state/changes.jsonl
printf '{"mcpServers":{"auggie":{"command":"auggie"}}}' > /tmp/d09/home/.claude.json
AUGGIE_FIRST_THRESHOLD=0 prompt d09a default
AUGGIE_FIRST_THRESHOLD=0 prompt d09a default
echo /tmp/d09/proj >> /tmp/d09/home/.claude/auggie-projects.txt
AUGGIE_FIRST_THRESHOLD=0 prompt d09b default
AUGGIE_FIRST_THRESHOLD=0 prompt d09b default
ls /tmp/d09/home/.claude/state/auggie-first-pending/
AUGGIE_FIRST_DISABLE=1 AUGGIE_FIRST_THRESHOLD=0 prompt d09c default
AUGGIE_FIRST_DISABLE=1 AUGGIE_FIRST_THRESHOLD=0 prompt d09c default
```

**Expected result:** `registered=1`, then the envelopes below, `0` (the change rows were consumed) and, for session `d09b`, the file name `d09b.txt`.

```text
<session-context>
  ts=<now> turn=1
  changed_since_last_turn=/tmp/d09/proj/existing.txt,/tmp/d09/proj/other.txt
</session-context>
<session-context>
  ts=<now> turn=2
</session-context>
<session-context>
  ts=<now> turn=3 mode=bypassPermissions
</session-context>
```

Auggie part, with the fake `~/.claude.json` that registers auggie and `AUGGIE_FIRST_THRESHOLD=0`:

- `d09a` (project not in `auggie-projects.txt`): `turn=1` has no auggie line; `turn=2` has the one-time line `auggie_project_not_indexed=1 (call mcp__auggie__codebase-retrieval to index /tmp/d09/proj, or add to /tmp/d09/home/.claude/auggie-projects.txt; rm /tmp/d09/home/.claude/state/auggie-no-warn/tmp-d09-proj to re-arm warning)`.
- `d09b` (project listed): `turn=1` has no auggie line; `turn=2` has `auggie_first_required=1`, and the sticky file `d09b.txt` is left in `auggie-first-pending`.
- `d09c` with `AUGGIE_FIRST_DISABLE=1`: `turn=1` and `turn=2` and no auggie line, although the threshold is crossed.

No elapsed-time item appears (it shows only when two prompts are 5 minutes or more apart) and no `git=` item (not a git repository). The sticky file is cleared by the entry of `auggie-flag-clear.sh` below.

**Result:** (the runner fills this in)

#### hook: freshness-subagent-start.sh

**Do:**

```bash
echo "registered=$(reg freshness-subagent-start.sh)"
printf '{"session_id":"d09g","agent_type":"general-purpose"}' | hk freshness-subagent-start.sh; echo "exit=$?"
printf '{"session_id":"d09g","agent_type":"general-purpose"}' | hk freshness-subagent-start.sh; echo "exit=$?"
cat /tmp/d09/home/.claude/state/bg-agents/d09g.txt
prompt d09g default
printf 'policy line\n' > /tmp/d09/home/.claude/BASH_INSPECTION_POLICY.md
printf '{"session_id":"d09h","agent_type":"Explore"}' | hk freshness-subagent-start.sh | jq -c '.hookSpecificOutput'
```

**Expected result:** `registered=1`, no output and `exit=0` for each of the first two events, `2`, then an envelope whose second line is `ts=<now> turn=1 bg=2`.

The last command prints `{"hookEventName":"SubagentStart","additionalContext":"policy line\n"}`: an `Explore` subagent does not get the policy through the installed `CLAUDE.md`, so the hook hands it the policy file (the copy is skipped only for agents that read it already; see the policy test, covered by C1).

**Result:** (the runner fills this in)

#### hook: freshness-subagent-stop.sh

**Do:**

```bash
echo "registered=$(reg freshness-subagent-stop.sh)"
for i in 1 2 3; do
  printf '{"session_id":"d09g"}' | hk freshness-subagent-stop.sh; echo "exit=$? count=$(cat /tmp/d09/home/.claude/state/bg-agents/d09g.txt)"
done
```

**Expected result:** `registered=1`, then `exit=0 count=1`, `exit=0 count=0`, `exit=0 count=0`.

The counter drops by one per stop and never goes below 0. It is registered `async`.

**Result:** (the runner fills this in)

#### hook: auggie-flag-clear.sh

**Do:**

```bash
echo "registered=$(reg auggie-flag-clear.sh)"
printf '{"session_id":"d09b","tool_name":"Read"}' | hk auggie-flag-clear.sh; echo "other tool exit=$?"
ls /tmp/d09/home/.claude/state/auggie-first-pending/
printf '{"session_id":"d09b","tool_name":"mcp__litellm__augment_code-augment_code_search"}' | hk auggie-flag-clear.sh; echo "clear exit=$?"
ls /tmp/d09/home/.claude/state/auggie-first-pending/
jq -c '{session_id,event,tool}' /tmp/d09/home/.claude/logs/auggie-first.jsonl | tail -1
```

**Expected result:** `registered=1`, `other tool exit=0`, `d09b.txt` (a tool that is not an auggie tool keeps the flag), `clear exit=0`, an empty listing, and the last log row `{"session_id":"d09b","event":"sticky_cleared","tool":"mcp__litellm__augment_code-augment_code_search"}`.

The matcher covers the direct auggie tools and the Augment proxy tools. With `AUGGIE_FIRST_DISABLE=1` the hook exits 0 and changes nothing. Clean up with `rm -rf /tmp/d09` (that literal path) when the tier is done.

**Result:** (the runner fills this in)

### Tier C - live interactive session of the installed candidate

The two entries below are carried from the 5.0.0 guide. They run in a live session started in `/tmp/d09/live` (the guide builds it) and read the real `~/.claude` of that session, so run them only in the Coder test template or a stand-in, never headless. Remove `/tmp/d09` after Step 23 as the guide's Cleanup says.

#### Step 16: envelopes, the gate and the telemetry in a live session

**Do:**

reuse: docs/testing/release/guides/D09-hooks-freshness-pragmatic.md Steps 16 to 22 (Do blocks)

**Expected result:** the session shows a `<session-context source="startup">` block with `cwd=/tmp/d09/live` and a `turn=1` block, an edit of an unread file is refused, a new file can be written, the file just written still counts as unread, a Read then an Edit passes, and the telemetry and turn counter match.

- Step 16: the printed blocks hold `source="startup"`, `cwd=/tmp/d09/live`, `project=live`, `date=<today>` and `turn=1`; a `mode=<mode>` item appears only outside the default permission mode; no `git=` item.
- Steps 17 and 19: `/tmp/d09/live/unread.txt` and `created.txt` stay unchanged (`alpha`, `gamma`). The refusal is the hook's `` FRESHNESS BLOCK: You have not Read `<path>` in this session. `` or Claude Code's own read-first check; Step 19 reaches the hook because only the Read tool feeds the Read log.
- Step 18: `created.txt` holds `gamma` and its log row is `allow` / `create_allowed`.
- Step 20: `later.txt` holds `BETA`. Step 21: the gate does not block an edit after a change on disk (no `external_change` row), because nothing registered writes `changes.jsonl`; Claude Code's own check may still refuse it.
- Step 22: the telemetry rows `Write created.txt allow create_allowed`, `Edit created.txt block no_prior_read` and `Edit later.txt allow recent_read` appear in that order, the `grep -c` count is at least 1, and the turn counter equals the number of prompts sent (6 for Steps 16 to 21).

**Result:** (the runner fills this in)

#### Step 23: the auggie-first switch in a live session

**Do:**

reuse: docs/testing/release/guides/D09-hooks-freshness-pragmatic.md Steps 23 and 24 (Do blocks) and its Cleanup section

**Expected result:** with `AUGGIE_FIRST_DISABLE=1` the `turn=2` block has no `auggie_` line and no dismiss file is created; without it the same session shows `auggie_project_not_indexed=1 (...)`; or SKIP with the reason when `jq -e '.mcpServers // {} | has("auggie")' ~/.claude.json` does not print `true`.

Read the `grep -c` count of `auggie-first.jsonl` for `/tmp/d09/live` with `check` before the session starts. Step 23 expects `ls ~/.claude/state/auggie-no-warn/tmp-d09-live` to say `No such file or directory` and that count not to grow during the step (the workspace's real home keeps the rows of Step 24 from an earlier run). Step 24 expects the dismiss file to exist afterwards and one more log row `{"event":"warn_emitted","cause":"threshold"}` for `/tmp/d09/live` than before it. After both steps run the guide's Cleanup block.

**Result:** (the runner fills this in)
