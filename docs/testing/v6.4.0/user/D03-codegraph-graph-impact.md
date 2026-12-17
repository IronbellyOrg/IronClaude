# E2E Test Guide: `Code graph: session-start hook, /sc:graph and /sc:impact` (`superclaude` 6.4.0, tag `v6.4.0`)

Anchor: tag `v6.4.0` (commit f06c16c616e3ad767b18319465cbd1cb9be7d78c, version 6.4.0)

- **Capability:** each new git checkout gets a code-graph index (a searchable map of the code's functions and who calls them) from a session-start hook; `/sc:graph` reports whether the index is ready and, only when you type `/sc:graph init`, builds it; `/sc:impact` lists what depends on named symbols or on a diff and never stops, falling back to Grep when the graph is not usable. Two switches: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` (the hook only) and `SUPERCLAUDE_CODEGRAPH_PRIMITIVES=off` (codegraph use inside commands, skills and agents only).
- **Audience:** end user
- **Supersedes:** `docs/testing/master-51f0c9a1/user/D03-codegraph-graph-impact.md` (the guide for the untagged commit 51f0c9a1, which stays as history). What changed: the version and count lines only. Between 51f0c9a1 and `v6.4.0` the hook script, `hooks.json`, `core/CODEGRAPH.md`, both commands, both skills and `install_codegraph.py` have no diff; `install_hooks.py` changed two comment lines (`git diff 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998 v6.4.0 -- <those files>`). The pinned codegraph is still 1.6.2 (`install_codegraph.py:26`). Tier A step 3 and all of Tier B were run again at the tag for this guide (see "How to read the evidence"); the Claude-session steps (Tier C) were not.
- **Source of truth:** `src/superclaude/hooks/scripts/codegraph-session-start.sh:11-32` and `src/superclaude/hooks/hooks.json:23-32`; `src/superclaude/commands/graph.md` with `src/superclaude/skills/sc-graph-protocol/SKILL.md`; `src/superclaude/commands/impact.md` with `src/superclaude/skills/sc-impact-protocol/SKILL.md`; `src/superclaude/core/CODEGRAPH.md`
- **Est. time:** Tier A 3 minutes. Tier B 5 minutes. Tier C 25 minutes in interactive Claude Code sessions.
- **What needs what:** Tier A and B need only `git`, `sh` and the `codegraph` program (version 1.6.2) on `PATH`; no GitHub, no model call, no Orca, no Coder workspace. Tier C needs the `claude` CLI and a Claude Code login (each step uses model tokens). The Tier C expected results are derived from the command and skill text; they were not run in a Claude session for this guide, so a different wording from Claude is not a failure: judge on the files written and the fixed strings.

## How to read the evidence

- **WD1 run** means the writer ran the step at the tag with a throwaway `HOME`, in the folder `/tmp/pr-640/work/WD1/ic-d03` instead of `/tmp/ic-d03`, with codegraph 1.6.2 and `git` (the tree is byte-identical to the tag: `git diff --quiet v6.4.0 HEAD`). `HOOK` pointed at the tree's `src/superclaude/hooks/scripts/codegraph-session-start.sh`; the installer copies that same file into `~/.claude/hooks/` (a run of `install_hooks()` into a throwaway home produced a copy that `cmp` found identical).
- **T:nnn** is a line of `docs/testing/v6.4.0/c-e2e-transcript.txt` (the real install run, `RESULT: GREEN`).
- **UNVERIFIED (not run: needs a Claude Code session)** marks every Tier C result: it is derived from the command and skill text. Nobody has seen those sessions run for this guide.

## Preconditions

- `superclaude` 6.4.0 installed (`superclaude install` done, tag `v6.4.0`). `superclaude --version` prints `SuperClaude, version 6.4.0`; `superclaude install --list` showing `Commands: 41 available` matches this build (T:399).
- `codegraph` 1.6.2 on your `PATH` (`codegraph --version` prints `1.6.2`). `superclaude install` puts it in `~/.local/bin`; the installer only warns when that folder is not on `PATH`. `/sc:graph init` may only call bare `codegraph` (`commands/graph.md` frontmatter `allowed-tools: ... Bash(codegraph init --yes *)`). Whether `/sc:graph init` works when `codegraph` is not on `PATH`: UNVERIFIED. Fix `PATH` before Tier C.
- `git` on `PATH`; the `claude` CLI and a login for Tier C.
- `/tmp/ic-d03` does not exist (`[ ! -e /tmp/ic-d03 ] && echo OK` prints `OK`). Every file this guide creates is under `/tmp/ic-d03`, and the Tier B commands use `HOME=/tmp/ic-d03/home`, so they cannot change your real home. The Tier C sessions run as you and still write to your real `~/.claude` (Claude Code saves session history; the hooks that `superclaude install` registers write state and log files there). Tier C sets `XDG_STATE_HOME` so the codegraph hook log stays under `/tmp/ic-d03`.
- Memory: indexing a large checkout can use up to about 1 GB; the four-file fixture here indexes in well under a second (WD1 run: `10 nodes, 13 edges in 215ms`; the milliseconds differ per machine).

## What you're verifying

- The `startup` SessionStart hook starts one background `codegraph init --yes` in a git checkout with no `.codegraph/codegraph.db`, prints nothing, skips a checkout that already has a database, and does nothing when `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0`.
- `/sc:graph` prints an 8-line readiness report and one next action; `/sc:graph init` builds the index once and refuses a second build; a bad argument stops with `status: blocked`.
- `/sc:impact` writes `impact.md` and `return-contract.yaml`, labels each row `def-line`, `call-site-verified` or `unresolved`, supports `--diff` and `--tests`, blocks a symbol combined with `--diff`, and with `SUPERCLAUDE_CODEGRAPH_PRIMITIVES=off` still finishes with `status: partial` using Grep.

---

## Steps

### Tier A: read-only checks of your installed setup `[FREE]`

#### Step 1: Versions and the bare `codegraph`

**Do:**

```bash
superclaude --version; codegraph --version; command -v codegraph
```

**Expected result:** `SuperClaude, version 6.4.0`, then `1.6.2`, then a path to `codegraph`. An empty last line means `codegraph` is not on `PATH`: fix that before Tier B.
Source: pin `Pinned codegraph version: 1.6.2` at `src/superclaude/core/CODEGRAPH.md:34` and `src/superclaude/cli/install_codegraph.py:26`. Observed in the WD1 run: `codegraph --version` printed `1.6.2`, and `superclaude --version` printed `SuperClaude, version 6.4.0` (also T:28).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2: codegraph MCP registration

**Do:**

```bash
claude mcp get codegraph
```

**Expected result:** `Scope: User config (available in all your projects)`, `Type: stdio`, `Args: serve --mcp`, and the environment lines `CODEGRAPH_TELEMETRY=0`, `CODEGRAPH_NO_UPDATE_CHECK=1`, `CODEGRAPH_MCP_TOOLS=node,search,callers,callees,impact,files,status`. The wording around them comes from Claude Code. If the server is not registered, `superclaude install` did not finish its codegraph phase: record it.
Source: `src/superclaude/cli/install_mcp.py:862-876` (the exact entry); tool list `src/superclaude/cli/install_codegraph.py:35`. The values were seen in the real install run: the throwaway `~/.claude.json` held `"type": "stdio"`, `"args": ["serve", "--mcp"]`, `"alwaysLoad": true` and the three `env` values (T:576-589). The output wording of `claude mcp get` was not run for this guide, because it reads your real Claude config (UNVERIFIED (not run: reads the real Claude config); the values come from the code and the transcript).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3: Commands, guide and hook are installed

**Do:**

```bash
ls ~/.claude/commands/sc/graph.md ~/.claude/commands/sc/impact.md ~/.claude/CODEGRAPH.md ~/.claude/hooks/codegraph-session-start.sh
grep -c 'codegraph-session-start.sh' ~/.claude/settings.json
```

**Expected result:** the four paths are listed with no `No such file` error, and the count is `1` or more. The hook is registered under `SessionStart` with matcher `startup` and a 5-second timeout.
Source: `src/superclaude/hooks/hooks.json:23-32`; the script name is in the installer's hook list `src/superclaude/cli/install_hooks.py:81`; the installer merges registrations into `~/.claude/settings.json` (`install_hooks.py:1-15`). The real install run copied `codegraph-session-start.sh` (T:241) and listed `/graph` and `/impact` (T:104, 106) and `CODEGRAPH.md` (T:72) among what it installed, and merged `events=8 added=19` into `settings.json` (T:252). For the count and the registration, `install_hooks()` was run in a throwaway home in the WD1 run: it printed `✅ Copied 21 hook script(s) ...` and `settings.json merge: events=8 added=19`, `grep -c codegraph-session-start.sh settings.json` gave `1`, and the `SessionStart` entry was `{"matcher":"startup","hooks":[{"type":"command","command":"~/.claude/hooks/codegraph-session-start.sh","timeout":5}]}`. The `ls` and `grep` on your real `~/.claude` were not run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: the hook and the `codegraph` program, in a throwaway HOME `[LOCAL-WRITE]`

#### Step 4: Create the fixture repository

**Do:** (bash; keep this terminal open, because `W` and `HOOK` exist only in it). Run the first line of the block on its own first; if it prints `remove ... first`, stop and do not run the rest (the rest would write into a folder that already holds someone's files).

```bash
[ ! -e /tmp/ic-d03 ] || { echo "remove /tmp/ic-d03 first"; false; }
umask 077
W=/tmp/ic-d03; mkdir -p "$W/home" "$W/state" "$W/out" "$W/repo/pkg" "$W/repo/tests"
export DO_NOT_TRACK=1 CODEGRAPH_NO_UPDATE_CHECK=1
cd "$W/repo" && {
git init -q .
printf '.dev/\n' > .gitignore
touch pkg/__init__.py
cat > pkg/config.py <<'EOF'
def parse_config(text):
    return dict(line.split("=", 1) for line in text.splitlines() if "=" in line)


def load_settings(path):
    with open(path) as fh:
        return parse_config(fh.read())
EOF
cat > pkg/cli.py <<'EOF'
from pkg.config import load_settings


def main(path):
    settings = load_settings(path)
    print(settings)
EOF
cat > tests/test_config.py <<'EOF'
from pkg.config import parse_config


def test_parse_config():
    assert parse_config("a=1") == {"a": "1"}
EOF
git add -A && git -c user.name=d03 -c user.email=d03@example.invalid commit -qm fixture
git log --oneline | wc -l
HOOK=~/.claude/hooks/codegraph-session-start.sh; ls "$HOOK"
}
```

**Expected result:** `1` (one commit), then the hook path. `parse_config` is at line 1 of `pkg/config.py` (the function spans lines 1 and 2), its caller `load_settings` is defined at line 5 and calls it at line 7, the caller's caller `main` is `pkg/cli.py:4`, and the test `test_parse_config` is `tests/test_config.py:4`. `DO_NOT_TRACK=1` keeps `codegraph` from sending usage data from this test (WD1 run: `codegraph telemetry status` printed `Telemetry: disabled (DO_NOT_TRACK environment variable)`; the fixture commit count printed `1`). `.dev/` is ignored so `/sc:impact` output written into the repo is not indexed.
Source: the fixture itself; ignored files are not indexed (`src/superclaude/core/CODEGRAPH.md:7`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 5: The fixture starts without an index

**Do:**

```bash
cd /tmp/ic-d03/repo
pgrep -f 'codegraph\.js (init|index)' || HOME=/tmp/ic-d03/home codegraph status
```

**Expected result:** `pgrep` prints nothing (no init is running), then:

```text
CodeGraph Status

ℹ Project: /tmp/ic-d03/repo
⚠ Not initialized
ℹ Run "codegraph init" to initialize
```

Never run `codegraph status` while `pgrep` prints a line: it can empty an index that is being built.
Source: observed in the WD1 run with codegraph 1.6.2 (the `pgrep` printed nothing); the "Not initialized" text is what `/sc:graph` classifies as `not_initialized` (`src/superclaude/skills/sc-graph-protocol/SKILL.md:42`; `src/superclaude/core/CODEGRAPH.md:17`). Judge PASS on "Not initialized".

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 6: Hook switched off with `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0`

**Do:**

```bash
out=$(HOME=/tmp/ic-d03/home SUPERCLAUDE_CODEGRAPH_AUTOINIT=0 CLAUDE_PROJECT_DIR=/tmp/ic-d03/repo XDG_STATE_HOME=/tmp/ic-d03/state sh "$HOOK"); echo "exit=$? stdout=[$out]"
ls -A /tmp/ic-d03/repo; ls -A /tmp/ic-d03/state
```

**Expected result:** `exit=0 stdout=[]`; the repo holds only `.git`, `.gitignore`, `pkg` and `tests` (no `.codegraph`); `/tmp/ic-d03/state` is empty.
Source: `src/superclaude/hooks/scripts/codegraph-session-start.sh:11`. Observed in the WD1 run: `exit=0 stdout=[]`, the repo listed `.git`, `.gitignore`, `pkg`, `tests`, and the state folder was empty.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 7: Hook builds the index of a new clone

**Do:**

```bash
git clone -q /tmp/ic-d03/repo /tmp/ic-d03/hooked
out=$(env -u SUPERCLAUDE_CODEGRAPH_AUTOINIT HOME=/tmp/ic-d03/home CLAUDE_PROJECT_DIR=/tmp/ic-d03/hooked XDG_STATE_HOME=/tmp/ic-d03/state sh "$HOOK"); echo "exit=$? stdout=[$out]"
for i in $(seq 1 30); do [ -e /tmp/ic-d03/hooked/.codegraph/codegraph.db ] && ! pgrep -f 'codegraph\.js (init|index)' >/dev/null && break; sleep 1; done
ls -A /tmp/ic-d03/hooked/.codegraph; cat /tmp/ic-d03/state/superclaude/codegraph-init.log
cd /tmp/ic-d03/hooked && HOME=/tmp/ic-d03/home codegraph status | tail -n 2
```

**Expected result:** `exit=0 stdout=[]` (the hook returns at once and prints nothing). `.codegraph/` holds `.gitignore` and `codegraph.db` (WD1 run). The log holds:

```text
┌  Initializing CodeGraph
│
◆  Initialized in /tmp/ic-d03/hooked
│
Scanning files...
Parsing code...
Resolving refs...
Linking dynamic dispatch...
│
◆  Indexed 4 files
│
●  10 nodes, 13 edges in 215ms
│
└  Done
```

(the timing differs per machine), and the last status line is `✓ Index is up to date`. Judge PASS on `.codegraph/codegraph.db` existing and a log that ends `Done` without an error line. The status block also lists `Files: 4`, `Nodes: 10`, `Edges: 13`.
Source: hook steps `src/superclaude/hooks/scripts/codegraph-session-start.sh:12-31` (binary lookup: pointer file `$HOME/.codegraph/.superclaude-bin`, else `codegraph` on `PATH`; git top level; skip rules; one detached `nohup codegraph init --yes <top>` logged to `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/codegraph-init.log`). Observed in the WD1 run with codegraph 1.6.2 (the log and status lines above; `codegraph status` also printed `Backend:   node:sqlite — built-in (full WAL)` and `DB Size:   0.17 MB`, which depend on the machine).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8: Hook skips a checkout that already has a database

**Do:**

```bash
before=$(wc -c < /tmp/ic-d03/state/superclaude/codegraph-init.log)
HOME=/tmp/ic-d03/home CLAUDE_PROJECT_DIR=/tmp/ic-d03/hooked XDG_STATE_HOME=/tmp/ic-d03/state sh "$HOOK"
sleep 2; after=$(wc -c < /tmp/ic-d03/state/superclaude/codegraph-init.log); echo "before=$before after=$after"
```

**Expected result:** `before` and `after` are equal: no second init starts, because `.codegraph/codegraph.db` exists (in any state). The byte count depends on the length of your folder path (the log records it).
Source: `src/superclaude/hooks/scripts/codegraph-session-start.sh:24-25`. Observed in the WD1 run: `before=248 after=248`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 9: Hook does nothing outside a git checkout

**Do:**

```bash
mkdir -p /tmp/ic-d03/plain
out=$(HOME=/tmp/ic-d03/home CLAUDE_PROJECT_DIR=/tmp/ic-d03/plain XDG_STATE_HOME=/tmp/ic-d03/state sh "$HOOK"); echo "exit=$? stdout=[$out]"; ls -A /tmp/ic-d03/plain
```

**Expected result:** `exit=0 stdout=[]` and `/tmp/ic-d03/plain` stays empty (the `git rev-parse` fails, so the hook exits before any init).
Source: `src/superclaude/hooks/scripts/codegraph-session-start.sh:21`. Observed in the WD1 run: `exit=0 stdout=[]` and the folder stayed empty.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 10: What the lookups return for the fixture

**Do:**

```bash
cd /tmp/ic-d03/hooked
HOME=/tmp/ic-d03/home codegraph callers parse_config --file pkg/config.py --json --limit 20 | grep -E '"(name|filePath|startLine)"' | head -30
HOME=/tmp/ic-d03/home codegraph affected pkg/config.py --json --quiet
HOME=/tmp/ic-d03/home codegraph node --file pkg/config.py --symbols-only
```

**Expected result:** the callers output names `test_parse_config` (`tests/test_config.py`, startLine 4) and `load_settings` (`pkg/config.py`, startLine 5) and also file-level rows for `tests/test_config.py`. `codegraph affected` prints `"changedFiles": ["pkg/config.py"]` and `"affectedTests": ["tests/test_config.py"]`. `codegraph node --file pkg/config.py --symbols-only` lists `parse_config` (function) at `:1` and `load_settings` at `:5`. These are the raw answers `/sc:impact` uses in Tier C.
Source: the CLI forms are those in `src/superclaude/core/CODEGRAPH.md:41-52` and `src/superclaude/skills/sc-impact-protocol/SKILL.md` step 5'. Observed in the WD1 run with codegraph 1.6.2: the callers output held `test_parse_config` (`tests/test_config.py`, 4), `load_settings` (`pkg/config.py`, 5) and the file row `test_config.py`; `codegraph affected` printed `"changedFiles": ["pkg/config.py"]`, `"affectedTests": ["tests/test_config.py"]` and `"totalDependentsTraversed": 2`; `codegraph node --file pkg/config.py --symbols-only` printed `**pkg/config.py** — 2 symbols, used by 2 files: pkg/cli.py, tests/test_config.py` and two symbol lines (the names are wrapped in backticks in codegraph's own output): `parse_config (function) (text) — :1` and `load_settings (function) (path) — :5`. `codegraph impact parse_config --file pkg/config.py --depth 2 --json` listed `test_parse_config`, `load_settings`, `main` (`pkg/cli.py`, 4) and two file rows.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier C: interactive Claude Code sessions `[CLAUDE-SESSION]`

Run these in a second terminal. Type each `/sc:` line at the Claude Code prompt exactly as shown. `<UTC>` stands for the check time, `YYYY-MM-DDTHH:MM:SSZ`. On macOS `/tmp` is a link and reports show `/private/tmp/...`, because the skills use `realpath` (`src/superclaude/skills/sc-graph-protocol/SKILL.md:39`). The main fixture `/tmp/ic-d03/repo` has no index yet (Step 5 showed it; only the clone `hooked` was indexed), which is what Steps 11 to 13 need.

#### Step 11: `/sc:graph` in a checkout that is not initialized

**Do:**

```bash
cd /tmp/ic-d03/repo && SUPERCLAUDE_CODEGRAPH_AUTOINIT=0 XDG_STATE_HOME=/tmp/ic-d03/state DO_NOT_TRACK=1 claude
```

```text
/sc:graph
```

**Expected result:** Claude loads the `sc:graph-protocol` skill and prints a report of 8 lines in this order: `codegraph 1.6.2 (pin 1.6.2: match)`; `index: not_initialized (none), checked <UTC>`; `access: mcp; MCP lookup tools listed: yes` (or `no` / `access: cli` if your codegraph MCP server lists fewer tools); a `counts:` line (no counts exist yet; the exact wording for missing counts is UNVERIFIED); `pending: unknown` or a number; `telemetry: <on|off|unknown> — opt out: export CODEGRAPH_TELEMETRY=0 (or DO_NOT_TRACK=1) in your shell profile`; `switch off codegraph in primitives: SUPERCLAUDE_CODEGRAPH_PRIMITIVES=off`; `next: type /sc:graph init to index this worktree (the session-start hook normally does this; about 4.5 s and 34 MB per 500 files)`. From a shell, `ls -A /tmp/ic-d03/repo` still shows no `.codegraph`: the hook was switched off for this session. UNVERIFIED (not run: needs a Claude Code session; derived from the protocol text).
Source: `src/superclaude/skills/sc-graph-protocol/SKILL.md:149-158` (the 8 report lines), `:59` (the `not_initialized` next line), `:42` (classification); `src/superclaude/commands/graph.md:21`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12: `/sc:graph init` builds the index

**Do:** (same session)

```text
/sc:graph init --output-dir /tmp/ic-d03/out/init1
```

**Expected result:** the skill's preflight allows `form: default`; Claude then runs exactly one `codegraph init --yes /tmp/ic-d03/repo` (10-minute limit) and re-checks. The report reads `index: fresh (own), checked <UTC>` and `next: index ready`. From a shell, `ls /tmp/ic-d03/repo/.codegraph/codegraph.db` exists, and `/tmp/ic-d03/out/init1/return-contract.yaml` contains `command: graph`, `subcommand: init`, `status: success`, `index_state: fresh`, `worktree_relation: own`, `pin_match: true`, `next_action: none` and `init: {requested: true, form: default, ran: true, exit_code: 0, refused_reason: null}`. If the status is `partial`, record the `index_state` it shows. UNVERIFIED (not run: needs a Claude Code session; derived from the skill text).
Source: `src/superclaude/commands/graph.md:48-57` (Init steps); preflight `SKILL.md:68-84`; contract fields and status rules `SKILL.md:87-117`; the example contract at `SKILL.md:119-145`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 13: A second `/sc:graph init` is refused

**Do:** (same session)

```text
/sc:graph init --output-dir /tmp/ic-d03/out/init2
```

**Expected result:** no `codegraph init` call runs. The preflight refuses because this worktree already has its own fresh index, and `/tmp/ic-d03/out/init2/return-contract.yaml` shows `subcommand: init`, `status: blocked` and, in the `init` block, `ran: false` and `refused_reason: already_initialized`. UNVERIFIED (not run: needs a Claude Code session; derived from the skill text).
Source: `src/superclaude/skills/sc-graph-protocol/SKILL.md:77` (the refusal row) and `:117` (`init` is `blocked` on a refusal).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 14: Invalid and refused arguments

**Do:** (same session)

```text
/sc:graph bogus
/sc:graph status --worktree-local
/sc:graph status --output-dir /tmp/ic-d03/repo/.git/x
/sc:graph init --unattended --report-dir /tmp/ic-d03/out/un1
```

**Expected result:** four stops, no `codegraph` call:
1. ``Unknown subcommand `bogus`; use `status` or `init` `` and `status: blocked`.
2. ``--worktree-local` applies only to `init`` and `status: blocked`.
3. `status: blocked` and nothing is written inside `.git/`.
4. A refusal: `status: blocked`, reason "init runs only when the user types it", and (worker mode) `/tmp/ic-d03/out/un1/return-contract.yaml` with `worker_status: failed`, `subcommand: init`, `init.requested: true`, `init.form: null`.

UNVERIFIED (not run: needs a Claude Code session; derived from the skill text).
Source: `src/superclaude/skills/sc-graph-protocol/SKILL.md:25,26,27,29`; `src/superclaude/commands/graph.md:33-37,66`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 15: `/sc:impact` with a symbol

**Do:** (same session)

```text
/sc:impact parse_config
```

**Expected result:** Claude loads `sc:impact-protocol` and prints the `## Summary` table of the report. Two files are written in `/tmp/ic-d03/repo/.dev/impact/parse-config-<YYYYMMDDTHHMMSSZ>/`: `impact.md` and `return-contract.yaml`. The contract shows `command: impact`, `status: success` (or `partial` when `degraded` holds a token other than `graph:unresolved`), `input: {mode: symbols, symbols: [parse_config], ...}`, `readiness` with `access` and `index_state: fresh`, a `symbols` entry for `parse_config` in `pkg/config.py` with `start_line: 1`, and `dependents` rows that should include:
- `caller: load_settings`, `file: pkg/config.py`, `def_line: 5`, `partition: prod`, `hop: 1`, `resolution: call-site-verified`, `call_site_line: 7`
- `caller: test_parse_config`, `file: tests/test_config.py`, `def_line: 4`, `partition: test`, `hop: 1`, `resolution: def-line` (only production rows get call-site confirmation)
- `caller: main`, `file: pkg/cli.py`, `def_line: 4`, `hop: 2`, `source: impact`, `resolution: def-line`

`impact.md` starts with YAML front matter, then these headings in order: `## Summary`, `## How to read this`, `## Readiness`, `## Input`, `## Definitions`, `## Production dependents`, `## Test dependents`, `## Limits`, `## Degraded and fallbacks` (the `## Unclassified dependents`, `## Tests (advisory)` and `## Unmapped files` sections appear only when they have content). Extra rows of kind file, such as `test_config.py`, may also appear.
The raw codegraph rows behind these (callers `test_parse_config` and `load_settings`; `main` in the impact list) were observed in the WD1 run (Step 10 and `codegraph impact parse_config --file pkg/config.py --depth 2 --json`). The contract file itself is derived from the skill text, not run (UNVERIFIED: needs a Claude session).
Source: default output dir and slug `src/superclaude/skills/sc-impact-protocol/SKILL.md:29`; steps `:41-51`; status merge `:106-111`; `impact.md` layout `:150-165`; outputs `src/superclaude/commands/impact.md:50-53`; the "12 fixed sections" wording of `impact.md:52` counts the three conditional sections too.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 16: `/sc:impact --diff`

**Do:** first, in your first terminal:

```bash
cd /tmp/ic-d03/repo && sed -i.bak 's/if "=" in line)/if "=" in line and not line.startswith("#"))/' pkg/config.py && rm pkg/config.py.bak
git diff --stat; git rev-parse HEAD
```

Then in the session:

```text
/sc:impact --diff --output-dir /tmp/ic-d03/out/diff1
```

**Expected result:** `git diff --stat` shows `pkg/config.py | 2 +-`. `/tmp/ic-d03/out/diff1/return-contract.yaml` shows `input.mode: diff`, `diff_base` equal to the SHA that `git rev-parse HEAD` printed, `changed_files: [pkg/config.py]`, a `symbols` entry `name: parse_config` with `mapped_by: hunk` (the change is on line 2, inside the function's lines 1 to 2), and the same dependents as Step 15. Status is `success`, or `partial` with `graph:stale` if the index had not yet caught up with your edit (it catches up only while a codegraph MCP server watches the worktree). UNVERIFIED (not run: needs a Claude Code session; derived from the skill text).
Source: diff mode D1-D4 `src/superclaude/skills/sc-impact-protocol/SKILL.md:43`; default base `HEAD` `src/superclaude/commands/impact.md:33`; stale handling `SKILL.md:178`; `src/superclaude/core/CODEGRAPH.md:83`. Observed in the WD1 run (on the indexed clone `hooked`, with the same `sed`): `git diff --stat` printed `pkg/config.py | 2 +-`, `git diff -U0 HEAD` printed `@@ -2 +2 @@ def parse_config(text):`, and `codegraph status` listed `Pending Changes:` with `Modified:  1 files` and `ℹ Run "codegraph sync" to update the index`. The `/sc:impact --diff` contract itself was not run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 17: `/sc:impact --tests`

**Do:**

```text
/sc:impact parse_config --tests --output-dir /tmp/ic-d03/out/tests1
```

**Expected result:** the contract has `input.tests: true`, `tests: [{path: tests/test_config.py, source: both}]` and `selection_source: advisory` (`codegraph affected` returns `tests/test_config.py`, and the name rule `**/test_config.*` finds the same file). If `affected` contributed nothing, the row is `source: heuristic` and `selection_source: heuristic_only`. `impact.md` has a `## Tests (advisory)` section ending with `Adds tests to a selection; never removes any.` UNVERIFIED (not run: needs a Claude Code session; derived from the skill text); the `codegraph affected` answer itself was observed in the WD1 run (Step 10).
Source: `src/superclaude/skills/sc-impact-protocol/SKILL.md:49,162`; `src/superclaude/commands/impact.md:36`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 18: A symbol and `--diff` together are blocked

**Do:**

```text
/sc:impact parse_config --diff --output-dir /tmp/ic-d03/out/blocked1
```

**Expected result:** the run stops at flag validation with `status: blocked`; no codegraph lookup runs. The contract is still written because the output directory resolves: `/tmp/ic-d03/out/blocked1/return-contract.yaml` shows `status: blocked`. Afterwards type `/exit` and restore the fixture: `cd /tmp/ic-d03/repo && git checkout -- pkg/config.py`. UNVERIFIED (not run: needs a Claude Code session; derived from the skill text).
Source: "Either symbols or `--diff`, never both" `src/superclaude/commands/impact.md:32`; STOP table `src/superclaude/skills/sc-impact-protocol/SKILL.md:23`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 19: The hook indexes a new clone at session start

**Do:**

```bash
git clone -q /tmp/ic-d03/repo /tmp/ic-d03/clone2
cd /tmp/ic-d03/clone2 && env -u SUPERCLAUDE_CODEGRAPH_AUTOINIT XDG_STATE_HOME=/tmp/ic-d03/state DO_NOT_TRACK=1 claude
```

Wait about 10 seconds, then in your first terminal run `ls /tmp/ic-d03/clone2/.codegraph/` and `grep -c 'Initialized in /tmp/ic-d03/clone2' /tmp/ic-d03/state/superclaude/codegraph-init.log`. Then in the session:

```text
/sc:graph
```

**Expected result:** `.codegraph/` holds `codegraph.db` (and `.gitignore`); the `grep -c` count is `1`. The report shows `index: fresh (own)` and `next: index ready`. If the init is still running you see `index: stale` and `next: an init or index is running (usually the session-start hook); wait and run /sc:graph status`; run `/sc:graph` again after a few seconds. `/exit` afterwards. UNVERIFIED (not run: needs a Claude Code session; derived from the skill text).
Source: registration `src/superclaude/hooks/hooks.json:23-32`; hook `codegraph-session-start.sh:21-31`; running-init branch `src/superclaude/skills/sc-graph-protocol/SKILL.md:41,62`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 20: `SUPERCLAUDE_CODEGRAPH_PRIMITIVES=off` degrades but never stops

**Do:**

```bash
cd /tmp/ic-d03/repo && SUPERCLAUDE_CODEGRAPH_PRIMITIVES=off XDG_STATE_HOME=/tmp/ic-d03/state DO_NOT_TRACK=1 claude
```

```text
/sc:graph
/sc:impact parse_config --output-dir /tmp/ic-d03/out/off1
```

**Expected result:** `/sc:graph` reports `index: disabled (unknown), checked <UTC>`, `access: none; ...` and `next: codegraph use in primitives is switched off by SUPERCLAUDE_CODEGRAPH_PRIMITIVES=off; unset it to use the graph`. `/sc:impact` still finishes and writes both files; `/tmp/ic-d03/out/off1/return-contract.yaml` shows `status: partial`, `graph:disabled` in `degraded`, `readiness` with `index_state: disabled` and `access: none`, and `dependents` rows with `source: grep`, `resolution: unresolved` and `caller: null`. It never says the symbol has no dependents. `/exit` afterwards. UNVERIFIED (not run: needs a Claude Code session; derived from the skill text).
Source: switch `src/superclaude/core/CODEGRAPH.md:11`; `src/superclaude/skills/sc-graph-protocol/SKILL.md:38,56`; Grep fallback `src/superclaude/skills/sc-impact-protocol/SKILL.md:50`; failure table `:175`; never stops `src/superclaude/commands/impact.md:13`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Edge cases (optional)

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[CLAUDE-SESSION]` `/sc:impact Config.parse_config` | `status: blocked`: pass the bare name; codegraph has no `Class/method` addressing | `sc-impact-protocol/SKILL.md:23` | ☐ |
| `[CLAUDE-SESSION]` `/sc:impact parse_config --depth 4` | `status: blocked` (depth must be 1 to 3) | `sc-impact-protocol/SKILL.md:25` | ☐ |
| `[CLAUDE-SESSION]` `/sc:impact --diff nosuchref` | `status: blocked` (the base ref does not resolve) | `sc-impact-protocol/SKILL.md:24` | ☐ |
| `[CLAUDE-SESSION]` `/sc:impact parse_config --test-depth 2` (no `--tests`) | `status: blocked` | `sc-impact-protocol/SKILL.md:28` | ☐ |
| `[CLAUDE-SESSION]` `/sc:impact parse_config --caller sc-implement-protocol --output-dir /tmp/ic-d03/out/caller1` | chat output is three lines: status, degraded tokens, contract path | `commands/impact.md:39`; `sc-impact-protocol/SKILL.md:34` | ☐ |
| `[CLAUDE-SESSION]` `/sc:impact parse_config --unattended` (no directory) | refused before any work, printed in chat only: exactly one of `--output-dir` or `--report-dir` is required | `commands/impact.md:60` | ☐ |
| `[CLAUDE-SESSION]` In a new clone started with `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` (no index): `/sc:graph init --worktree-local` | refused, `refused_reason: worktree_local_not_nested`; no init runs | `sc-graph-protocol/SKILL.md:81` | ☐ |
| `[LOCAL-WRITE]` In `/tmp/ic-d03/hooked`, append a line to `pkg/cli.py`, then `pgrep -f 'codegraph\.js (init\|index)' \|\| HOME=/tmp/ic-d03/home codegraph status` with no Claude session open | `Pending Changes:` and `Modified:  1 files`: a stale index is detectable without an MCP server (WD1 run, once with an edit of `pkg/config.py` and once with a line appended to `pkg/cli.py`: both printed `Pending Changes:` and `Modified:  1 files`) | `src/superclaude/core/CODEGRAPH.md:19,37` | ☐ |
| `[CLAUDE-SESSION]` A new clone started with `SUPERCLAUDE_CODEGRAPH_PRIMITIVES=off` only (hook switch unset) | `.codegraph/codegraph.db` still appears: the primitives switch does not affect the hook | `src/superclaude/core/CODEGRAPH.md:26` | ☐ |

## Cleanup

```bash
cd /tmp && case /tmp/ic-d03 in /tmp/ic-d03) rm -rf -- /tmp/ic-d03 ;; esac
```

This removes the fixture, its clones and their `.codegraph/` indexes, the hook log and every `/sc:graph` and `/sc:impact` output. Tier B changed nothing in your home. The Tier C sessions stay in Claude Code's own session history, like any session, and the freshness hooks' state files under `~/.claude/state/` stay.

## Overall result

☐ **PASS**: capability works as documented for `v6.4.0` (version 6.4.0)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 (f06c16c616e3ad767b18319465cbd1cb9be7d78c)`
