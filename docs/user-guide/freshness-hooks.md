# Context Freshness Hooks

A set of six active shell hooks (the freshness hooks) distributed by `superclaude install` that
protect against the **stale-fact-reuse failure mode** — citing a file line
number, IP, hostname, or other source-tied fact from working memory after the
underlying file has been modified. Installation also deploys the global Bash
inspection batching policy used by main sessions, subagents, and tasklists.

The six are registered for these events: `SessionStart`, `UserPromptSubmit`,
`PreToolUse` (`Edit` and `Write`), `PostToolUse` (`Read`), `SubagentStart` and
`SubagentStop`. A seventh freshness script, `freshness-file-changed.sh`, is copied
but not registered (see the table). The same install also registers hooks that are
not freshness hooks; the whole list is under "What gets installed".

**Counts (version wording).** At `master` commit `51f0c9a1` (untagged; the version
metadata still reads 6.1.0) the shipped `hooks.json` registers **19 hook entries
across 8 events** (`SessionStart` 4, `UserPromptSubmit` 3, `SessionEnd` 1,
`PreToolUse` 5, `PostToolUse` 2, `SubagentStart` 2, `SubagentStop` 1, `Stop` 1), and
the installer copies **20 hook scripts** to `~/.claude/hooks/`, plus the older
`session-init.sh` (21 files in all). The `v6.1.0` tag and `v6.0.0` shipped 17 scripts and
18 entries across 7 events: the `Stop` event and three scripts
(`worker-stop-guard.sh`, `run-ledger-record.sh`, `estimate-agent-guard.sh`) came
after the `v6.1.0` tag.

## What gets installed

After `superclaude install --force`:

| Path | Purpose |
|---|---|
| `~/.claude/hooks/session-init.sh` | Pre-existing init script (path-fixed in this release). |
| `~/.claude/hooks/freshness-session-start.sh` | Emits a `<session-context>` envelope on startup or `--resume`. On resume, includes recent commits, git status, memory index, and `resumed_after=` field. |
| `~/.claude/hooks/freshness-user-prompt.sh` | Per-turn envelope: `turn=`, `Δ=`, `git=dirty=…`, `bg=`. Conditional rendering (NFR-8) — minimal envelope when nothing fires. |
| `~/.claude/hooks/freshness-pre-edit.sh` | **The gate.** Blocks `Edit` / `Write` calls against files not Read in the last 30 minutes. Exits `2` with a factual stderr message; the assistant retries by Reading then re-attempting. |
| `~/.claude/hooks/freshness-post-read.sh` | Async tracker. Appends every successful `Read` to `~/.claude/state/reads.jsonl`. |
| `~/.claude/hooks/freshness-subagent-start.sh` | Synchronous SubagentStart hook: increments the background-agent counter and injects `BASH_INSPECTION_POLICY.md` before the agent's first action, unless the subagent already gets it through `CLAUDE.md` (see step 5). Fails open if policy injection is unavailable. |
| `~/.claude/hooks/freshness-subagent-stop.sh` | Async background-agent counter decrement feeding `bg=N` in the per-turn envelope. |
| `~/.claude/BASH_INSPECTION_POLICY.md` | Global behavioral policy: five or more known, independent serial Bash inspections become one bounded `/tmp` batch call. Imported by `~/.claude/CLAUDE.md`; no hard Bash counter is installed. |
| `~/.claude/hooks/freshness-file-changed.sh` | **NOT registered in v1.** Script is copied to disk but the design's `FileChanged` registration was removed after live probing revealed Claude Code's matcher only accepts literal filenames, not regex. See "Known limitations" below. |

The same `hooks.json` also registers hooks that are not part of the freshness
set. Leave them in place when you remove freshness entries:

- `~/.claude/hooks/codegraph-session-start.sh` (SessionStart, matcher
  `startup`, new in 5.0.0): starts one background `codegraph init` for a
  checkout that has no code-graph index yet. Set
  `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` to turn off this hook only.
- `~/.claude/hooks/auggie-flag-clear.sh` (PostToolUse on Auggie tool calls).
- `~/.claude/hooks/block-bare-python.sh` (PreToolUse on Bash): blocks a Bash
  call that runs bare `python`, `python3`, `pip` or `pip3` as a command word
  (exit 2) and tells the agent to use `uv run python`, `uv pip` or `uvx`. It
  also fires for subagent Bash calls. It allows the command when it cannot judge
  it, and it needs `jq`: without `jq` it allows every command.
- `~/.claude/hooks/require-orca-worktree-agent.sh` (PreToolUse on Bash): blocks
  `orca worktree create` without `--agent` (exit 2) and names the form to use.
  It allows the command when it cannot judge it.
- `~/.claude/hooks/launch-level-guard.sh` (UserPromptSubmit and PreToolUse) and
  `~/.claude/hooks/launch-job-identity.sh` (PreToolUse on Bash): govern only a
  session that `/sc:issue --claim` launched; every other session is ordinary and
  is never blocked. `launch-level-pre-push.sh` is copied too but is not
  registered here: the claim installs it as a git `pre-push` hook.
- `node "$HOME/.claude/hooks/pragmatic-subagent.js"` (SubagentStart).
- `~/.claude/skills/ccsession-tag/hooks/session-start.sh` and
  `session-name.sh` (SessionStart, UserPromptSubmit and SessionEnd). See the
  [ccsession guide](ccsession.md).
- `~/.claude/hooks/worker-stop-guard.sh` (`Stop`, timeout 5 seconds; on `master`
  after the `v6.1.0` tag). A log-only guard for Orca workers. It never blocks a stop
  and never sends an Orca message: it prints nothing and every exit status is 0.
  It does nothing unless the session has an Orca terminal handle
  (`ORCA_TERMINAL_HANDLE`). For such a session it asks Orca, read-only
  (`orca orchestration worker-list`), whether the terminal belongs to a worker with an
  open dispatch, and appends one JSON line (decision always `allow`) to
  `~/.claude/state/worker-stop/decisions.jsonl`. When Orca cannot answer, the
  session is logged as unknown and the stop is allowed. The log is a numbered series
  (`decisions.jsonl`, `decisions.jsonl.1`, and so on) and only the newest three files
  are kept. The mode is `log` by default; the file `~/.claude/state/worker-stop/mode`
  or the variable `SUPERCLAUDE_WORKER_STOP_GUARD` can set `off`, `log` or `enforce`
  (a file that says `off` wins; an invalid value means `log`). The script's own header
  says it never blocks in any mode, so `enforce` is recorded in the log and blocks
  nothing.

Three more scripts are copied to `~/.claude/hooks/` and are deliberately **not**
registered in `~/.claude/settings.json` by `superclaude install`:

- `run-ledger-record.sh` (on `master` after the `v6.1.0` tag): meant as a
  `PostToolUse` hook on `Bash`. After a Bash call that ran `orca orchestration
  run-create` or `worker-start`, it takes the Run id and calls
  `superclaude sweep ledger --add <id>`, so a new Orca Run reaches the Run ledger at
  once. It never blocks, always exits 0 and prints nothing. Registering it is a
  separate step; see the [Run ledger guide](run-ledger.md).
- `estimate-agent-guard.sh` (on `master` after the `v6.1.0` tag): the `PreToolUse`
  guard of the `issue-estimator` agent. It is declared in that agent's own
  frontmatter, so Claude Code runs it only while that agent runs. It keeps the
  agent to its two input files, the repository's code and one output file. Unlike
  the other hooks it fails closed (exit 2) when `jq` or another tool it needs is
  missing.
- `reject-workspace-writes.sh` and `sc-recommend-phase0.sh`: registered only in the
  IronClaude checkout's own project settings, so they sit unused in other projects.
  `launch-level-pre-push.sh` is in the same position (the claim installs it as a git
  hook, see above).

State files appear under `~/.claude/state/`:

```text
~/.claude/state/
├── reads.jsonl           # every successful Read
├── changes.jsonl         # FileChanged events for files we Read
├── turns/<session>.txt
├── last-prompt-ts/<session>.txt
├── bg-agents/<session>.txt
├── tool-call-counter/<session>.txt
└── worker-stop/           # on master after the v6.1.0 tag
    ├── decisions.jsonl    # one row per handled Stop (newest three files kept)
    └── mode               # optional: off, log or enforce
```

Telemetry appears at `~/.claude/logs/freshness-hook.jsonl` (one row per gate
decision; `decision` ∈ `allow`/`block`; `reason` ∈ `recent_read` / `no_prior_read` /
`read_too_old` / `external_change` / `create_allowed`).

## Behavioral changes you'll see

1. The first Edit against a file in a fresh session will be blocked with a
   message like:
   > `You have not Read \`/path/to/file.go\` in this session. Read it before editing.`
   The assistant Reads, then the next Edit attempt succeeds.

2. Resuming a session after >30 minutes inactivity will block any Edit until
   the file is re-Read:
   > `You last Read \`/path/to/file.go\` 4500s ago, beyond the 30-minute freshness horizon. Re-Read before editing.`

3. ~~If you (or another process) modifies a file between the assistant's Read and Edit, the Edit is blocked.~~ **Not active in v1** — see Known limitations.

4. Every user prompt is preceded (internally) by a `<session-context>` block
   with current turn number and conditional state. The assistant treats this
   as ground truth for the turn.

5. Main sessions load the Bash inspection policy through global `CLAUDE.md`.
   Subagents receive the same canonical text synchronously at SubagentStart,
   except when they already get it through `CLAUDE.md`, so no second copy is
   sent. The hook skips its copy only when all of these hold: the subagent is
   `general-purpose` or an installed agent whose frontmatter has no
   `omitClaudeMd` line or only the plain line `omitClaudeMd: false` (an
   indented, quoted or otherwise written key counts as doubt); it is not
   `Explore` or `Plan`;
   `~/.claude/CLAUDE.md` has the line `@BASH_INSPECTION_POLICY.md`; and no
   `.claude/agents/<name>.md` of the same name exists in the session's
   working directory or a parent of it (a project agent wins over the global
   one and the hook does not read it). Any doubt (missing or odd `agent_type`,
   malformed input, no frontmatter) still sends the full copy.
   The policy is advisory execution guidance, not a permission or security
   gate; adaptive diagnostics and mutations remain individual calls.

## Known limitations (v1)

### No external-modification detection

The original design (`phase5.1-context-refresh-design.md` §3.5) called for a
`FileChanged` hook to detect when a file on disk is modified between Claude's
last Read and the next Edit — populating an `external_change` block reason in
the gate.

**Live probing during T05.01 revealed:**

- Claude Code's `FileChanged` matcher accepts only `|`-separated **literal
  filenames** in the working directory — not regex, not globs, not `*` as
  "match all". Our design used `matcher: ".*"` which silently watched a file
  literally named `.*` (which doesn't exist).
- `FileChanged` hooks have **no decision control** (cannot block anything);
  they exist for reactive side effects like reloading `.env`.
- Dynamic watch updates are possible via `hookSpecificOutput.watchPaths`, but
  the official examples only show this returned from `CwdChanged` and
  `FileChanged` events themselves.

**v1 decision:** strip the FileChanged registration. The gate still blocks
the two most common stale-fact paths — `no_prior_read` (Claude never opened
this file in the session) and `read_too_old` (last Read >30 min ago). The
external-edit-between-Read-and-Edit scenario is not caught in v1.

**v1.5 work item:** redesign the FileChanged piece — either pre-register
specific watched filenames per project, or test whether `watchPaths` output
is accepted from `PostToolUse(Read)` (which would let us watch every file
Claude has Read). Both approaches need a fresh probe to verify.

### ~~`Write` to nonexistent files is blocked~~ — resolved

**Resolved.** `freshness-pre-edit.sh` now allows `Write` against paths that do
not exist on disk via a new `create_allowed` branch (Proposal A from
`freshness-hook-fix-debate.md`). Telemetry emits `reason=create_allowed`. The
existing-file gate is unchanged — `Edit` or `Write` against an existing-but-unread
file still blocks with `no_prior_read`. Regression guard:
`tests/cli/test_install_hooks.py::test_real_hooks_json_gates_write_in_pre_tool_use`
pins the matcher so a future config change cannot silently drop `Write`.

## How to opt out

To disable selectively, remove the relevant entries from `~/.claude/settings.json`
under the `hooks` key. Each event (`SessionStart`, `UserPromptSubmit`, `PreToolUse`,
etc.) is independent.

To disable globally:

1. Backup: `cp ~/.claude/settings.json ~/.claude/settings.json.before-disable`
2. Edit `~/.claude/settings.json` and delete the 6 freshness entries (the six registered
   `freshness-*.sh` scripts; leave `session-init.sh`, the other IronClaude hooks listed
   above and unrelated user hooks intact).
3. Optionally delete the scripts: `rm ~/.claude/hooks/freshness-*.sh`.

To re-enable later: `superclaude install --force`.

## FAQ

**Q: Why am I seeing `bash: jq: command not found` errors after install?**

The hooks require `jq` on PATH. On systems that don't have it: `sudo apt install jq` / `brew install jq`. Without `jq`,
hooks fail-open per NFR-3 — your session keeps working but freshness
enforcement is disabled.

**Q: Will repo-local hooks (`.claude/settings.json` in a project) work?**

No — the freshness system is user-scope only (per NFR-12). Claude Code's
`--add-dir` flag does not load repo-local hooks; they're silently bypassed.
Install once to `~/.claude/settings.json` and the protection applies across
all your projects.

**Q: What about long-running sessions where the 30-minute horizon is too tight?**

The 30-minute (1800s) window is a v1 default per design DQ-3. After ≥1 week
of telemetry under your real usage, tune `FRESH_HORIZON` in
`~/.claude/hooks/freshness-pre-edit.sh` if your usage pattern justifies a
different window. The telemetry log
(`~/.claude/logs/freshness-hook.jsonl`) is designed for this.

**Q: How do I check the system is actually firing?**

```bash
tail -F ~/.claude/logs/freshness-hook.jsonl
```

Then issue an `Edit` against a file you haven't Read this session. You should
see a `decision=block, reason=no_prior_read` row.

**Q: My settings.json got corrupted — what now?**

`install_hooks.py` backs up `~/.claude/settings.json` to
`~/.claude/settings.json.bak.<ISO-8601>` before every write and refuses to
overwrite an already-malformed target. To restore:

```bash
ls -t ~/.claude/settings.json.bak.* | head -1 | xargs -I{} cp {} ~/.claude/settings.json
```

## Design references

- Source design: `phase5.1-context-refresh-design.md` (InfraDocs)
- Token-budget envelope analysis: `phase5.1-token-budget-check.md`
- Implementation tasklist: `.dev/releases/current/freshness-system/`
