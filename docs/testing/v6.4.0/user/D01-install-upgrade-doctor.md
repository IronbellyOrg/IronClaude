# E2E Test Guide: install, upgrade and doctor (`superclaude` 6.4.0, tag `v6.4.0`)

Anchor: tag `v6.4.0` (commit f06c16c616e3ad767b18319465cbd1cb9be7d78c, version 6.4.0)

- **Capability:** put IronClaude on a machine (`pipx` package, then `superclaude install` copies the framework into `~/.claude/`), move an existing 6.1.0 install to 6.4.0, and check the result with `superclaude doctor`.
- **Audience:** end user / operator
- **Supersedes:** `docs/testing/master-51f0c9a1/user/D01-install-upgrade-doctor.md` (the guide for the untagged commit 51f0c9a1; its counts, its `master` anchor and its version string no longer match). That guide stays where it is as history.
- **Source of truth:** `src/superclaude/cli/main.py` (`install`, `update`, `install-skill`, `doctor`, `version`), `cli/doctor.py`, `cli/install_retired_files.py`, `cli/install_keep.py`, `cli/install_skill.py`, `cli/install_ccsession.py`, `cli/install_user_setup.py`, `skills/ccsession-tag/retention.py`, `update.sh`, `Makefile` (`sync-dev`); the real end-to-end run saved in `docs/testing/v6.4.0/c-e2e-transcript.txt` (script `docs/testing/v6.4.0/c-e2e-run.sh`, result `RESULT: GREEN`).
- **Est. time:** about 60 minutes by hand (four `pipx` installs and three codegraph downloads). The scripted run of the same four scenarios took 6 minutes 17 seconds (T:3 to T:3469).
- **Ledger id:** WD1

## How to read the evidence

- **T:nnn** means line nnn of the saved install transcript `docs/testing/v6.4.0/c-e2e-transcript.txt` (run of 2026-12-15, one run, `RESULT: GREEN`, T:3477). Its four scenarios start at T:10 (new user), T:925 (upgrade from 6.1.0), T:1998 (upgrade from 5.0.0) and T:3146 (`./update.sh` from a clone). If a line number is off in your copy, search the transcript for the quoted text.
- **WD1 run** means a command the guide writer ran with a throwaway `HOME` (`env -i HOME=/tmp/pr-640/work/WD1/home ...`) against the working tree, which is byte-identical to the tag (`git diff --quiet v6.4.0 HEAD`). Only commands that write nothing outside the throwaway folder were run this way: `--version`, `version`, `--help`, `install --list` and `doctor` on an empty home, `engine --help`, `engine status`, the removed-group probes, `install-skill` into a throwaway target, and `install_output_styles` into a throwaway home.
- **derived** means read from the code and not run. **UNVERIFIED (not run: ...)** means nobody has seen it happen.
- Paths in expected output are shown as `<H>/home/...`, where `<H>` is the folder you set in Step 1.

## What is v6.1.0 behaviour and what is v6.4.0 behaviour

Both tags answer to a 6.x version string, so read the counts, not the number. The first column is the genuine 6.1.0 install the run laid down (T:926-1196), the second is the 6.4.0 install.

| What | `v6.1.0` | `v6.4.0` | Evidence |
|---|---|---|---|
| Core files installed | 12 | 15 (adds `ISSUE-FULL.md`, `ISSUE-STANDARD.md`, `ISSUE-TIERS.md`) | T:939, T:67-82 |
| Slash commands | 34 | 41 | T:957, T:88 |
| Agents | 48 | 45 | T:999, T:137 |
| Skills | 26 | 33 | T:1053, T:188 |
| Hook scripts | 18 | 21 | T:1087, T:229 |
| Output styles | 1 | 2 (`pragmatic.md` and `pragmatic-helper.md`) | T:1174, T:319; `install_user_setup.py:205-216` copies the whole `output-styles/` folder, which holds those two files |
| `settings.json` merge | `events=7 added=18` | `events=8 added=19` | T:1107, T:252 |
| Templates, rules | 53, 21 | 53, 21 | T:1114, T:1173; T:259, T:318 |
| `superclaude --help` command groups | 16 (derived: `git show v6.1.0:src/superclaude/cli/main.py` has 10 `add_command` lines and the six `@main.command` functions `install`, `mcp`, `update`, `install_skill`, `doctor`, `version`) | 20 (adds `asks`, `contract`, `engine`, `estimate`) | WD1 run; T:41-61 |
| Copy saved before `install --force` or `update` overwrites a changed file | commands, rules, output styles, plus `settings.json` | the same, and also core files, agents and templates | `git grep backup_if_differs v6.1.0 -- src/superclaude/cli` finds, besides its definition in `install_keep.py`, only `install_commands.py` and `install_user_setup.py`; at `v6.4.0` it also finds `install_core.py:82`, `install_agents.py:61` and `install_templates.py:81`; T:1236, T:1359, T:1529 |
| Retire step for commands, skills, agents | its list has no `rf-team-lead` (`git show v6.1.0:src/superclaude/cli/install_retired_data.py \| grep -c rf-team-lead` prints `0`); the fresh 6.1.0 install retired nothing | removes eight unchanged agents and keeps an edited one: `business-panel-experts`, `frontend-architect`, `learning-guide`, `rf-analyst`, `rf-assembler`, `rf-task-builder`, `rf-task-executor`, `rf-task-researcher`, `rf-team-lead` | T:1187-1188 (6.1.0), T:1578-1588 (6.4.0); `install_retired_data.py:40` |
| Conversation retention target | 90 days | 90 days (`MIN_DAYS = 90` at `retention.py:63` in both) | `git show v6.1.0:src/superclaude/skills/ccsession-tag/retention.py` line 63 |
| `doctor`, `install-skill`, `update.sh`, `install_retired_files.py` | same bytes | same bytes | `git diff --stat v6.1.0 v6.4.0 -- <these four files>` prints nothing |

The 5.0.0 starting point (45 commands, 45 agents, 38 skills, 13 hooks, 11 core files: T:2274-2280) is not a step of this guide; its measured result is in the edge cases.

## What needs what

| Needs | Steps |
|---|---|
| Network and read access to `https://github.com/IronbellyOrg/IronClaude` (the `pipx` install from a git address; the repository may be private) | 2, 15, 17 |
| Network for `pipx` to fetch the package's dependencies, to download the pinned codegraph 1.6.2 (SHA-256 verified; the install exits 1 if it fails) and to install Claude plugins, and a working `claude` command | 2, 6, 15, 17, 18, 25 (Steps 11, 12, 23 run the installer again and still call `claude`) |
| Network or a warm `uv` cache for `make sync-dev` inside `update.sh` (it runs `uv run python .../pragmatic_helper.py --check`; the run created a virtual environment and downloaded `pygments`, T:3431-3437) | 25 |
| A clone of this repository that contains tag `v6.4.0` | 25 (and Step 2 if you use the local-archive fallback) |
| `pipx`, `make`, `git`, `node`, `uv`, `jq`, `python3`, `claude` on your `PATH` | all |
| GitHub write, a paid model call, Orca | none. No step needs them. Orca is hidden on purpose (Step 1). |

Nothing in this guide touches your real `~/.claude`, `~/.local` or `~/.codegraph`. Step 1 records a before picture of the real home and Step 28 compares it.

## Preconditions

- `pipx --version`, `make --version`, `git --version`, `jq --version` and `claude --version` each print a version in your normal shell.
- A terminal you keep open for the whole guide. Every step reuses the variables and the `sc` helper from Step 1. If you open a new terminal, repeat Step 1 but keep your old `T` folder (set `T=` to the old path instead of calling `mktemp`).
- Free space under `/tmp` for four `pipx` environments and three codegraph downloads (the size was not measured).

## What you're verifying

1. A brand-new user can install the package and the framework into an empty home, the install prints the counts above, `doctor` reports healthy, and a second install changes nothing except one new `settings.json.bak.<time>` copy.
2. The conversation-retention value is 90 days, a larger value is never lowered, and a managed-settings value wins.
3. The removed command groups answer "No such command" with exit status 2, and the new `engine` group is there.
4. A user on the 6.1.0 tag who upgrades to 6.4.0 gets a retire step that removes unchanged retired agents, keeps an edited one and prints the exact `rm` command, saves a copy of every changed file first, and gets a healthy `doctor`.
5. `./update.sh` from a clone installs that clone into the (throwaway) home and ends healthy.

---

## Steps

### Step 1: Set up a throwaway area, the `sc` helper and the real-home baseline

**Do:** (paste the whole block)

```bash
T=$(mktemp -d /tmp/d01-guide.XXXXXXXX) && [ -n "$T" ] && echo "T=$T"
TAG=v6.4.0
SRC="git+https://github.com/IronbellyOrg/IronClaude"

# Tools the installer may use, with a private copy of claude (its auto-updater replaces the shared binary).
mkdir -p "$T/shims"
cp "$(readlink -f "$(command -v claude)")" "$T/shims/claude" && chmod +x "$T/shims/claude"
for t in node uv git pipx make; do ln -s "$(command -v "$t")" "$T/shims/$t"; done
# Hide codegraph and Orca from the installer, so it downloads its own codegraph and never calls your Orca.
for s in codegraph orca orca-ide; do printf '#!/bin/sh\nexit 127\n' > "$T/shims/$s"; chmod +x "$T/shims/$s"; done

# sc <command...> runs ONE command with a clean environment and a throwaway home. Set H first.
sc() { env -i HOME="${H:?set H first}/home" PATH="$H/home/.local/bin:$T/shims:/usr/bin:/bin" LANG=C.UTF-8 TERM=dumb \
  PIPX_HOME="$H/home/.local/share/pipx" PIPX_BIN_DIR="$H/home/.local/bin" GIT_TERMINAL_PROMPT=0 "$@"; }

# What the installer left, saved copies (*.bak.*) not counted.
counts() { local C="$H/home/.claude" nb='\.bak\.'
  echo "commands/sc: $(ls "$C/commands/sc" 2>/dev/null | grep -vc "$nb")"
  echo "agents: $(ls "$C/agents" 2>/dev/null | grep -vc "$nb")"
  echo "skills: $(ls "$C/skills" 2>/dev/null | grep -vc "$nb")"
  echo "hooks: $(ls "$C/hooks" 2>/dev/null | grep -vc "$nb")   templates: $(ls "$C/templates" 2>/dev/null | grep -vc "$nb")   rules: $(ls "$C/rules" 2>/dev/null | grep -vc "$nb")   output-styles: $(ls "$C/output-styles" 2>/dev/null | grep -vc "$nb")"
  echo "core md files ($(ls "$C"/*.md 2>/dev/null | wc -l)): $(ls "$C"/*.md 2>/dev/null | xargs -n1 basename | tr '\n' ' ')"
  echo "saved copies (*.bak.*) under ~/.claude: $(find "$C" -name '*.bak.*' 2>/dev/null | wc -l)"; }

# Read-only picture of the real home areas that must not change.
real_state() { ls -l --time-style=+%s "$HOME/.claude/commands/sc" "$HOME/.claude/agents" "$HOME/.claude/skills" "$HOME/.local/bin" 2>/dev/null | sha256sum | cut -c1-16
  pipx list --short 2>/dev/null | tr '\n' ' '; echo; }
real_state | tee "$T/real-before.txt"

H="$T/new-user"; mkdir -p "$H/home"
sc claude --version
```

**Expected result:** `T=/tmp/d01-guide.<random>` is printed; `real_state` prints a 16-character hash and the list of your pipx packages (the e2e run printed an empty `pipx:` list on its host, T:7, which only reflects what was installed there); the last command prints a Claude Code version, for example `2.1.347 (Claude Code)` (T:2, T:13). On the e2e host a line `claude: ccsession-orca not found, starting claude without session naming` came first (T:12); that line is printed by the `claude` program found on that host (its origin was not checked further) and is not part of what these steps expect. The e2e run used the same restricted environment (`env -i`, a private copy of `claude`, codegraph and Orca hidden: `c-e2e-run.sh` lines 38-55).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 2: New user: install the package with `pipx` from the tag

**Do:**

```bash
H="$T/new-user"
sc pipx install "$SRC@$TAG"; echo "[exit=$?]"
```

If the address cannot be fetched (private repository, no credentials), use a local copy of the same tag instead and write down that you did:

```bash
mkdir -p "$T/tag-src" && git archive "$TAG" | tar -x -C "$T/tag-src"   # run inside your clone
sc pipx install "$T/tag-src"; echo "[exit=$?]"
```

**Expected result:** `installed package superclaude 6.4.0, installed using Python <your version>`, then `These apps are now available` with two apps, `ic` and `superclaude`, and `[exit=0]` (T:15-25; the Python version and the `✨` lines are host-specific). The `pipx` install from the git address worked in the e2e run (T:15, T:26 `install source used: git URL`); the local-archive route is the script's fallback and was not needed (`c-e2e-run.sh` lines 112-120; UNVERIFIED (not run: the run used the git address for every `pipx` step except the clone in Step 25)).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 3: `--version` and `version`

**Do:**

```bash
sc superclaude --version; echo "[exit=$?]"
sc superclaude version;   echo "[exit=$?]"
```

**Expected result:** `SuperClaude, version 6.4.0` (T:28) and `SuperClaude version 6.4.0` (WD1 run; `main.py:554`, the `version` command prints without the comma). Both exit 0. The two spellings differ; that is how the code is written.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 4: `--help` lists 20 command groups, and the `engine` group answers

**Do:**

```bash
sc superclaude --help; echo "[exit=$?]"
sc superclaude engine --help; echo "[exit=$?]"
mkdir -p "$T/engine-root"
sc superclaude engine status --root "$T/engine-root"; echo "[exit=$?]"
```

**Expected result:**

- `--help`: a `Commands:` list of exactly these 20 names, in this order: `asks`, `contract`, `doctor`, `engine`, `estimate`, `eval`, `init-lite`, `install`, `install-skill`, `issue-pipeline`, `issue-watch`, `mcp`, `observe`, `recommend`, `reflect`, `review`, `swarm`, `sweep`, `update`, `version`. Exit 0. (T:41-62; WD1 run; `main.py:597-599` registers `engine`.) The tag `v6.1.0` lists 16, with no `asks`, `contract`, `engine`, `estimate` (derived from its `main.py`, UNVERIFIED (not run: needs a 6.1.0 install)). No `roadmap`, `sprint`, `prd`, `cleanup-audit`, `cli-portify` or `tasklist`.
- `engine --help`: `Run the periodic modules of the sweep engine and show their state.` with two commands, `status` (`Show each module's trigger, cadence, record and health (writes nothing).`) and `tick` (`Run every due module once (exit 0 also when a module's own attempt failed).`). Exit 0 (WD1 run).
- `engine status --root <empty folder>`: three lines and exit 0 (WD1 run; `engine/registry.py:12-16`, `engine/cli.py:86-139`):

```text
sweep: trigger=engine-tick cadence_s=300 UNHEALTHY (no state file)
asks: trigger=orca-automation cadence_s=300
coord_watch: trigger=engine-tick cadence_s=300 UNHEALTHY (no state file)
```

  `status` writes nothing. `engine tick` is not run here: it runs the sweep module, which reads a running Orca (UNVERIFIED (not run: needs Orca); the operator guide E13 covers it).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 5: Before the install: `install --list` and `doctor` on an empty home

**Do:**

```bash
sc superclaude install --list > "$T/list-before.txt"; echo "[exit=$?]"
grep -nE '^(Core|Commands|Agents|Skills|Templates):|User registration|codebase-memory|serena' "$T/list-before.txt"
sc superclaude doctor; echo "[exit=$?]"
```

**Expected result:**

- `install --list` exits 0. The count lines read `Core: 15 available, 0 installed`, `Commands: 41 available, 0 installed`, `Agents: 45 available, 0 installed`, `Skills: 33 available, 0 installed`, `Templates: 53 available, 0 installed`, then a `codegraph MCP (pinned v1.6.2; user scope):` block with `Executable: missing`, `Owner: none`, `User registration: absent` and `Ready for Serena retirement: no (codegraph is not registered)`, then `Retired MCP registrations (user scope):` with `codebase-memory-mcp    absent` and `serena                 absent`. (WD1 run, empty throwaway home and no codegraph on `PATH`. With the stub that Step 1 puts on `PATH` the `Executable:` and `Owner:` lines may differ: UNVERIFIED. The grep above prints only the lines that do not depend on it.)
- `doctor` prints seven check lines, six `✅` and one `❌ ccsession installed`, ends with `⚠️  1/7 checks failed` and exits 1. The `codegraph MCP registration` line carries the detail `no codegraph registration; run `superclaude install``, which plain `doctor` prints even without `--verbose` (it is a warning line, `main.py:529-532`). The `❌` line carries the suffix ` (warning: ~/.local/bin not on PATH)` only when the throwaway `.local/bin` is not on `PATH`: a run with `PATH=/usr/bin:/bin` printed it, a run with `<home>/.local/bin` first on `PATH` (as `sc` does) printed `❌ ccsession installed` with no suffix (WD1 runs; `doctor.py:121-129`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 6: New user: `superclaude install`

**Do:**

```bash
sc superclaude install 2>&1 | tee "$T/s1-install.txt"; echo "[exit=${PIPESTATUS[0]}]"
```

**Expected result:** exit 0 and, in this order (T:64-335):

| Phase | Line |
|---|---|
| core | `✅ Installed 15 core framework files:` (T:67) |
| commands | `✅ Installed 41 commands:` (T:88) |
| agents | `✅ Installed 45 agents:` (T:137) |
| skills | `✅ Installed 33 skills:` (T:188) |
| ccsession | `ccsession wired at <H>/home/.local/bin/ccsession` (T:225) |
| hooks | `✅ Copied 21 hook script(s) to <H>/home/.claude/hooks:` (T:229) and `📋 settings.json merge: events=8 added=19` (T:252) |
| data | `📦 Seeded 1 data file(s):` with `auggie-projects.txt` (T:254) |
| templates | `✅ Installed 53 templates:` (T:259) |
| user setup | `✅ Rules: 21 installed, 0 kept, in <H>/home/.claude/rules (never auto-loaded)`, `✅ Output styles: 2 installed, 0 kept, ...`, `✅ Settings defaults: added 27 (outputStyle, model, effortLevel, ...)` and `💾 Backup: <H>/home/.claude/settings.json.bak.<UTC time>` (T:318-321) |
| codegraph | `installed codegraph 1.6.2 (SHA-256 verified) at <H>/home/.codegraph/versions/v1.6.2` and `Registration: exact user stdio entry verified (...)` (T:327-328) |
| retire MCP | `No retired MCP registrations present.` (T:331) |
| retire files | `No retired commands, skills or agents present.` (T:334) |

Host-dependent lines: `Orca skills: Orca CLI not found; skipped` (T:322; Orca is hidden by Step 1), `Plugins: installed frontend-design@..., notion@..., dropbox@..., google-cloud-storage@..., understand-anything@..., ponytail@..., typesafe@...` (T:323; needs the network and `claude`), and `⚠️  Playwright browser: no Chromium (install failed: npx not found); ...` (T:324; there is no `npx` on the restricted `PATH`). That warning did not change the exit status (T:335).

A failure of the codegraph phase (no network, no `claude`) makes the whole command exit 1 after everything above it was installed (`main.py:241-255`, `285-296`; derived, UNVERIFIED (not run: needs a failing network)).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 7: `install --list` after the install

**Do:**

```bash
sc superclaude install --list > "$T/list-after.txt"; echo "[exit=$?]"
grep -nE '^(Core|Commands|Agents|Skills|Templates):|Executable|Owner|User registration|Ready for|codebase-memory|serena' "$T/list-after.txt"
grep -c 'not installed' "$T/list-after.txt"
```

**Expected result:** exit 0; `Core: 15 available, 15 installed`, `Commands: 41 available, 41 installed`, `Agents: 45 available, 45 installed`, `Skills: 33 available, 33 installed`, `Templates: 53 available, 53 installed` (T:354, 399, 448, 485, 542). The codegraph block reads `Executable: <H>/home/.codegraph/versions/v1.6.2/bin/codegraph (1.6.2)`, `Owner: owned (receipt) ...`, `User registration: matches`, `Ready for Serena retirement: yes`, and the two retired registrations read `absent` (T:545-552). The count of `not installed` lines is `0` (counted on T:337-553).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 8: `doctor --verbose` is healthy

**Do:**

```bash
sc superclaude doctor --verbose; echo "[exit=$?]"
```

**Expected result:** exit 0 and seven `✅` lines, each with its detail (T:554-573): `pytest plugin loaded` (`SuperClaude pytest plugin is active`), `Agents installed` (`45 agent(s) installed`), `Skills installed` (`33 skill(s) installed: ccsession-tag, confidence-check, ...`), `Configuration` (`SuperClaude 6.4.0 installed correctly`), `ccsession installed` (`ccsession skill, launcher, env and hook present`), `codegraph MCP registration` (`Ready for Serena retirement: yes`), `Retired MCP registrations` (`No legacy registration to retire`), then `✅ SuperClaude is healthy`. Sources: `doctor.py:321`, `373`, `399`, `130`. Plain `doctor` (without `--verbose`) hides the details but still exits by the same rule: 1 if any check is `❌`, otherwise 0 (`main.py:539-548`). It passes even when codegraph is missing, and only prints the `no codegraph registration` line, so use `--verbose` to see it.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 9: The codegraph registration and binary

**Do:**

```bash
jq '.mcpServers.codegraph' "$H/home/.claude.json"
sc codegraph --version; echo "[exit=$?]"
```

**Expected result:** a JSON object with `"type": "stdio"`, `"command": "<H>/home/.codegraph/versions/v1.6.2/bin/codegraph"`, `"args": ["serve", "--mcp"]`, an `env` with `CODEGRAPH_TELEMETRY` `"0"`, `CODEGRAPH_NO_UPDATE_CHECK` `"1"` and `CODEGRAPH_MCP_TOOLS` `"node,search,callers,callees,impact,files,status"`, and `"alwaysLoad": true` (T:576-589). `codegraph --version` prints `1.6.2` and exits 0 (T:591-593; the throwaway `.local/bin/codegraph` link comes before the hidden stub on `PATH`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 10: What was installed

**Do:**

```bash
counts
ls "$H/home/.claude/output-styles"
```

**Expected result:** (T:594-600)

```text
commands/sc: 41
agents: 45
skills: 33
hooks: 21   templates: 3   rules: 3   output-styles: 2
core md files (15): BASH_INSPECTION_POLICY.md BUSINESS_PANEL_EXAMPLES.md BUSINESS_SYMBOLS.md CLAUDE.md CODEGRAPH.md HOW-WE-WORK.md ISSUE-BACKLOG.md ISSUE-FULL.md ISSUE-HANDOFF.md ISSUE-STANDARD.md ISSUE-TIERS.md PRINCIPLES.md RESEARCH_CONFIG.md RULES.md WORKER-CONTRACT.md
saved copies (*.bak.*) under ~/.claude: 1
```

`templates: 3` and `rules: 3` count top-level entries of those folders, not files (53 templates and 21 rules sit in them). The one saved copy is `settings.json.bak.<time>` from Step 6.

The `ls` prints the two output styles, `pragmatic-helper.md` and `pragmatic.md` (the transcript shows only the count 2, T:319 and T:598; the names are from a WD1 run of the installer's own function `install_output_styles` into a throwaway home, which printed `✅ Output styles: 2 installed, 0 kept, ...` and created `pragmatic-helper.md` (9486 bytes) and `pragmatic.md` (36122 bytes); `install_user_setup.py:205-216`). `pragmatic-helper.md` is the file the `pragmatic-subagent.js` hook reads at subagent start (`pragmatic-subagent.js:7`); the hook itself is covered by guide D08.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 11: A second `install` changes nothing except a saved copy of `settings.json`

**Do:**

```bash
find "$H/home/.claude" -name '*.bak.*' | sort > "$T/bak-before.txt"
sc superclaude install 2>&1 | tee "$T/s1-install2.txt" | grep -E 'Skipped|Rules:|Output styles:|Settings defaults|Plugins:|merge:|Backup:|Preserved|Retiring|No retired|using codegraph'
echo "[exit=${PIPESTATUS[0]}]"
find "$H/home/.claude" -name '*.bak.*' | sort > "$T/bak-after.txt"
echo "--- new saved copies:"; comm -13 "$T/bak-before.txt" "$T/bak-after.txt" | sed "s#$H/home#~#"
```

**Expected result:** exit 0. The filtered output contains `Skipped 15 existing files (use --force to overwrite)`, `Skipped 41 existing commands (use --force to reinstall)`, `Skipped 45 existing agents`, `Skipped 33 existing skills`, `Skipped 21 existing script(s)`, `settings.json merge: events=8 added=0 skipped-existing=19`, `Backup: <H>/home/.claude/settings.json.bak.<new time>`, `Preserved 1 existing data file(s)` with `auggie-projects.txt (user-edited; not overwritten)`, `Skipped 53 existing templates`, `Rules: 0 installed, 21 kept`, `Output styles: 0 installed, 2 kept`, `Settings defaults: already present`, `Plugins: already installed`, `using codegraph 1.6.2 at <H>/home/.codegraph/versions/v1.6.2/bin/codegraph`, and the two `No retired ...` lines (T:607, 629, 679, 731, 773, 796-797, 799-800, 805, 864-868, 872, 876-879). The only new saved copy is one `~/.claude/settings.json.bak.<time>` (T:881-882). `settings.json` is backed up on every run, even when nothing is merged.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 12: Conversation retention (`cleanupPeriodDays`) is 90, a managed value wins

Claude Code deletes a saved conversation older than `cleanupPeriodDays` days (30 by default). `superclaude install` raises the value in the user's `settings.json` to 90 when it is missing or lower, never lowers a larger one, and writes nothing when the machine's managed settings already set it (managed settings win). Source: `retention.py:58-65`, `180-238`; `install_ccsession.py:100-125`.

**Do:**

```bash
# (a) What the install of Step 6 left, and what your machine's managed settings say (Linux paths; macOS: /Library/Application Support/ClaudeCode).
echo "user file: $(jq -c '.cleanupPeriodDays' "$H/home/.claude/settings.json")"
echo "managed:   $(cat /etc/claude-code/managed-settings.json /etc/claude-code/managed-settings.d/*.json 2>/dev/null | jq -c '.cleanupPeriodDays' 2>/dev/null | tr '\n' ' ')"

# (b) Install again with an EMPTY managed-settings folder (the documented override for tests).
mkdir -p "$H/home/no-managed"
sc env CCSESSION_MANAGED_SETTINGS_DIR="$H/home/no-managed" superclaude install >/dev/null 2>&1; echo "[exit=$?]"
echo "user file now: $(jq -c '.cleanupPeriodDays' "$H/home/.claude/settings.json")"

# (c) The installed helper script, on three settings files. Run this block in your own shell, not through a Claude Code Bash call (the project's UV-only hook refuses a bare `python3` there; D08 Step 3).
RET="$H/home/.claude/skills/ccsession-tag/retention.py"
jq '.cleanupPeriodDays=500' "$H/home/.claude/settings.json" > "$H/home/s.json" && cp "$H/home/s.json" "$H/home/.claude/settings.json"
sc env CCSESSION_MANAGED_SETTINGS_DIR="$H/home/no-managed" python3 "$RET" ensure "$H/home/.claude/settings.json"; echo "[exit=$?] value: $(jq -c '.cleanupPeriodDays' "$H/home/.claude/settings.json")"
jq '.cleanupPeriodDays=7' "$H/home/.claude/settings.json" > "$H/home/s.json" && cp "$H/home/s.json" "$H/home/.claude/settings.json"
sc env CCSESSION_MANAGED_SETTINGS_DIR="$H/home/no-managed" python3 "$RET" ensure "$H/home/.claude/settings.json"; echo "[exit=$?] value: $(jq -c '.cleanupPeriodDays' "$H/home/.claude/settings.json")"
printf '{ not json' > "$H/home/bad.json"
sc env CCSESSION_MANAGED_SETTINGS_DIR="$H/home/no-managed" python3 "$RET" ensure "$H/home/bad.json"; echo "[exit=$?] file: $(cat "$H/home/bad.json")"
```

**Expected result:**

- (a) If your machine has no managed `cleanupPeriodDays`, `user file: 90` and `managed:` empty. If it has one of 90 or more, `user file: null` (the installer wrote nothing) and `managed:` shows it. On the e2e host the managed value was 90 and the user file read `null` (T:883-885).
- (b) exit 0, then `user file now: 90` (T:886-889).
- (c) first run: `cleanupPeriodDays is already 500 in ~/.claude/settings.json (at least 90); no change.`, exit 0, value `500` (T:891-894). Second: `Set cleanupPeriodDays to 90 in ~/.claude/settings.json (was 7). Claude Code now keeps saved sessions for 90 days.`, exit 0, value `90` (T:895-898). Third: `WARNING: ~/bad.json is not valid JSON; cleanupPeriodDays left unset. Add "cleanupPeriodDays": 90 yourself.`, exit 3, and the file still reads `{ not json` (T:899-902). The `~` stands for the throwaway home.
- A managed value below 90 makes `ensure` exit 3 and the installer append a `ccsession installed; warning: ...` note (derived from `retention.py:197-201` and `install_ccsession.py:122-125, 148-160`, UNVERIFIED (not run: needs a managed file below 90, which only an administrator can write)).
- 6.1.0 versus 6.4.0: both use 90 (`MIN_DAYS = 90` at `retention.py:63` in both). The tag `v6.0.0` used 365 (`git show v6.0.0:src/superclaude/skills/ccsession-tag/retention.py`, line 57).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 13: Removed command groups answer exit 2

**Do:**

```bash
for g in roadmap sprint ic prd cleanup-audit cli-portify tasklist; do sc superclaude "$g" --help; echo "[$g exit=$?]"; done 2>&1
```

**Expected result:** for each group, `Usage: superclaude [OPTIONS] COMMAND [ARGS]...`, `Try 'superclaude --help' for help.`, a blank line and `Error: No such command '<name>'.`, then `[<name> exit=2]`. Seen in the e2e run for `roadmap`, `sprint` and `ic` (T:904-921) and in a WD1 run for all seven. For `tasklist` the error line carries a hint: `Error: No such command 'tasklist'. Did you mean 'asks'?` (WD1 run; the hint comes from the command-name matcher and may change if group names change). `ic` is also the name of a separate program that `pipx` put on the `PATH` (Step 2); `superclaude ic` is not a group.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 14: `install-skill`

`superclaude install-skill <name>` copies one skill folder into a target folder (default `~/.claude/skills`). It writes only to the target you give (`main.py:464-500`, `install_skill.py:12-55`). Every expected result below was seen in a WD1 run with a throwaway target.

**Do:**

```bash
sc superclaude install-skill nonesuch --target "$T/skill-target"; echo "[exit=$?]"; ls "$T/skill-target" 2>&1
sc superclaude install-skill confidence-check --target "$T/skill-target"; echo "[exit=$?]"
sc superclaude install-skill confidence-check --target "$T/skill-target"; echo "[exit=$?]"
sc superclaude install-skill confidence-check --target "$T/skill-target" --force; echo "[exit=$?]"
```

**Expected result:**

1. standard output `📦 Installing skill 'nonesuch' to <T>/skill-target...`, standard error `❌ Skill 'nonesuch' not found`, exit 1, and `ls` says `No such file or directory` (the code returns before it creates the target).
2. `✅ Skill 'confidence-check' installed successfully to <T>/skill-target/confidence-check`, exit 0. The folder holds `SKILL.md`, `__init__.py` and `confidence.ts`.
3. `❌ Skill 'confidence-check' already installed (use --force to reinstall)`, exit 1.
4. with `--force`: the same success line as 2 (the old copy is deleted and copied again), exit 0.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 15: Upgrade scenario: install the 6.1.0 tag into a second throwaway home

**Do:**

```bash
H="$T/upgrade-610"; mkdir -p "$H/home"
sc pipx install "$SRC@v6.1.0"; echo "[exit=$?]"
sc superclaude --version
sc superclaude install 2>&1 | tee "$T/s2-seed.txt" | tail -8; echo "[exit=${PIPESTATUS[0]}]"
counts
```

**Expected result:** `pipx` installs `superclaude 6.1.0`; `--version` prints `SuperClaude, version 6.1.0`. The install exits 0 and ends with `No retired MCP registrations present.` and `No retired commands, skills or agents present.` (T:1184-1188). `counts` prints (T:1190-1196):

```text
commands/sc: 34
agents: 48
skills: 26
hooks: 18   templates: 3   rules: 3   output-styles: 1
core md files (12): BASH_INSPECTION_POLICY.md BUSINESS_PANEL_EXAMPLES.md BUSINESS_SYMBOLS.md CLAUDE.md CODEGRAPH.md HOW-WE-WORK.md ISSUE-BACKLOG.md ISSUE-HANDOFF.md PRINCIPLES.md RESEARCH_CONFIG.md RULES.md WORKER-CONTRACT.md
saved copies (*.bak.*) under ~/.claude: 1
```

These are the 6.1.0 tag counts. The e2e run laid the tag down with the tag's own installer run from a source copy and `install --force` (T:926-1189); this guide uses `pipx` and a plain install, which runs the same installer code on an empty home (UNVERIFIED (not run: the `pipx` route to the tag was not exercised; if your counts differ, stop and report it)).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 16: Make the home look like a real user's: edit four files

**Do:**

```bash
HC="$H/home/.claude"
printf '\n<!-- my own edit -->\n' >> "$HC/agents/rf-team-lead.md"       # an agent this release retires, edited
printf '\n<!-- my own edit -->\n' >> "$HC/commands/sc/analyze.md"       # a kept command, edited
printf '\n<!-- my own edit -->\n' >> "$HC/output-styles/pragmatic.md"   # an output style, edited
printf '\n<!-- my own edit -->\n' >> "$HC/CLAUDE.md"                    # a core file, edited
cp -p "$HC/CLAUDE.md" "$T/CLAUDE.md.edited"
ls "$HC/agents" | grep -cE '^(business-panel-experts|frontend-architect|learning-guide|rf-analyst|rf-assembler|rf-task-builder|rf-task-executor|rf-task-researcher|rf-team-lead)\.md$'
```

**Expected result:** the last line prints `9`: all nine agents that 6.4.0 retires are present in a 6.1.0 install (T:1198 "9 of 9"). These are the same four edits the e2e run made (`c-e2e-run.sh` lines 211-214).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 17: Upgrade the package to the tag

**Do:**

```bash
sc pipx install --force "$SRC@$TAG"; echo "[exit=$?]"
sc superclaude --version
```

**Expected result:** `installed package superclaude 6.4.0` and the `ic` / `superclaude` apps, exit 0; then `SuperClaude, version 6.4.0` (T:1200-1214). This is Step 2 of `docs/getting-started/upgrading.md` with the tag as the source. The files in `~/.claude` are still the 6.1.0 ones: run `counts` to see it is still `34 / 48 / 26`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 18: Upgrade the installed files with `install --force` (the retire step)

**Do:**

```bash
sc superclaude install --force 2>&1 | tee "$T/s2-upgrade.txt" | grep -E 'Installed|Copied|Saved|Rules:|Output styles:|merge:|Settings defaults|Backup|Removed|Kept|Retiring|No retired'
echo "[exit=${PIPESTATUS[0]}]"
```

The whole output is saved in `$T/s2-upgrade.txt` (the filter hides the long file lists).

**Expected result:** exit 0 (T:1589) and these lines (T:1216-1588):

- `✅ Installed 15 core framework files:` then `💾 Saved 5 changed core file(s) before overwriting:` naming `CLAUDE.md.bak.<time>`, `HOW-WE-WORK.md.bak.<time>`, `ISSUE-BACKLOG.md.bak.<time>`, `ISSUE-HANDOFF.md.bak.<time>` and `WORKER-CONTRACT.md.bak.<time>` (T:1219, 1236-1241). This save is 6.4.0 behaviour; the 6.1.0 installer overwrites core files with no copy.
- `✅ Installed 41 commands:` then `💾 Saved 14 changed command(s) before overwriting:` (T:1247, 1290; the list includes `analyze.md.bak.<time>`).
- `✅ Installed 45 agents:` then `💾 Saved 37 changed agent(s) before overwriting:` (T:1312, 1359), `✅ Installed 33 skills:` (T:1402), `✅ Copied 21 hook script(s)` (T:1443), `📋 settings.json merge: events=8 added=1 replaced=18` and `💾 Backup: ...settings.json.bak.<time>` (T:1466-1467), `✅ Installed 53 templates:` then `💾 Saved 26 changed template(s) before overwriting:` (T:1474, 1529), `✅ Rules: 21 installed, 0 kept` with `💾 Saved 6 changed rule file(s)` (`rules/core/changelog_maintenance.md.bak.<time>` and five files under `rules/prompts/`) (T:1561-1562), `✅ Output styles: 2 installed, 0 kept` with `💾 Saved 1 changed output style(s)` (`output-styles/pragmatic.md.bak.<time>`) (T:1563-1564), and `✅ Settings defaults: added 3 (skillListingBudgetFraction, enableArtifact, enabledPlugins.typesafe@ironclaude); turned playwright@claude-plugins-official off (now off by default; ...)` (T:1565).
- The retire step (T:1578-1588):

```text
📦 Retiring commands, skills and agents this release no longer ships...
   Removed agent business-panel-experts (this release no longer ships it; unchanged since it was installed)
   Removed agent frontend-architect (...)
   Removed agent learning-guide (...)
   Removed agent rf-analyst (...)
   Removed agent rf-assembler (...)
   Removed agent rf-task-builder (...)
   Removed agent rf-task-executor (...)
   Removed agent rf-task-researcher (...)
   Kept agent rf-team-lead: its content differs from every copy IronClaude shipped (you edited it, or it came from another source). This release no longer ships it, so it is dead weight. Remove it yourself with `rm <H>/home/.claude/agents/rf-team-lead.md`
   Restart running Claude Code sessions so the removed commands and skills disappear.
```

The filter above does not show the last line; it is in `$T/s2-upgrade.txt`. No command or skill was retired on this path: the retire step lists only agents (T:1579-1587). Skill folders and hook scripts get no saved copy (`install_keep.py` docstring).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 19: The saved copies

**Do:**

```bash
counts
echo "commands=$(find "$HC/commands" -name '*.bak.*' | wc -l) rules=$(find "$HC/rules" -name '*.bak.*' | wc -l) output-styles=$(find "$HC/output-styles" -name '*.bak.*' | wc -l) settings.json=$(find "$HC" -maxdepth 1 -name 'settings.json.bak.*' | wc -l) core-files=$(find "$HC" -maxdepth 1 -name '*.md.bak.*' | wc -l) agents=$(find "$HC/agents" -name '*.bak.*' | wc -l) templates=$(find "$HC/templates" -name '*.bak.*' | wc -l) skills=$(find "$HC/skills" -name '*.bak.*' | wc -l)"
grep -l 'my own edit' "$HC"/CLAUDE.md.bak.* "$HC"/commands/sc/analyze.md.bak.* "$HC"/output-styles/pragmatic.md.bak.*
cmp -s "$HC/CLAUDE.md" "$T/CLAUDE.md.edited" && echo "CLAUDE.md still your edit" || echo "CLAUDE.md was overwritten"
```

**Expected result:**

```text
commands/sc: 41
agents: 46
skills: 33
hooks: 21   templates: 3   rules: 3   output-styles: 2
core md files (15): ... (the same 15 names as Step 10)
saved copies (*.bak.*) under ~/.claude: 91
commands=14 rules=6 output-styles=1 settings.json=2 core-files=5 agents=37 templates=26 skills=0
```

(T:1590-1596 and T:1689 for everything except `templates`; the template count is T:1529 and the total 91 = 14+6+1+2+5+37+26. The e2e script's own "by kind" line leaves out templates, so the guide's line adds them.) `agents: 46` is the 45 shipped agents plus the kept `rf-team-lead`. The `grep -l` lists three files (`CLAUDE.md.bak.<time>`, `analyze.md.bak.<time>`, `pragmatic.md.bak.<time>`): your edits survive in the saved copies (derived: they are byte copies, `install_keep.py:backup_if_differs`, and the three names appear in the saved lists at T:1237, T:1292, T:1564). `CLAUDE.md was overwritten` is printed, and exactly one `CLAUDE.md.bak.<time>` exists (T:1996). Skill folders have no saved copies: `skills=0` (T:1689). Many of the 91 copies are older shipped versions, not your edits: a file from 6.1.0 and a file you edited look the same to the installer, so both are saved (`docs/getting-started/upgrading.md`, "Saved copies of changed files").

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 20: `install --list` after the upgrade, with the kept copy still in place

**Do:**

```bash
sc superclaude install --list | grep -E '^(Core|Commands|Agents|Skills|Templates):|User registration|Ready for|codebase-memory|serena'
```

**Expected result:** `Core: 15 available, 15 installed`, `Commands: 41 available, 41 installed`, `Agents: 45 available, 46 installed` (the kept `rf-team-lead.md` counts as installed), `Skills: 33 available, 33 installed`, `Templates: 53 available, 53 installed` (the 26 saved template copies are not counted: T:1708, 1753, 1802, 1839, 1896), `User registration: matches`, `Ready for Serena retirement: yes`, and both retired registrations `absent` (T:1901-1906).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 21: `doctor` while the edited retired agent is still kept

**Do:**

```bash
sc superclaude doctor --verbose; echo "[exit=$?]"
```

**Expected result:** exit **0** and `✅ SuperClaude is healthy` (T:1908-1927). The `Agents installed` line reads `46 agent(s) installed` (T:1913-1914). `doctor` does not look at retired files, so a kept retired agent does not make it fail. The same `doctor` code is in 6.1.0 and 6.4.0 (`git diff --stat v6.1.0 v6.4.0 -- src/superclaude/cli/doctor.py` is empty). A kept retired command whose skill was removed is different: see the first edge case below.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 22: Run the `rm` command the installer printed, then `doctor` again

**Do:** copy the command exactly as printed in Step 18 (`grep -n 'rm ' "$T/s2-upgrade.txt"` shows it). Check that the path starts with `<H>/home/.claude/` (your throwaway folder), then run it. It is this one line:

```bash
rm -- "${H:?}/home/.claude/agents/rf-team-lead.md"
sc superclaude doctor --verbose; echo "[exit=$?]"
ls "$HC/agents" | grep -cE '^(business-panel-experts|frontend-architect|learning-guide|rf-analyst|rf-assembler|rf-task-builder|rf-task-executor|rf-task-researcher|rf-team-lead)\.md$'
```

**Expected result:** `rm` exits 0 (T:1930-1931). `doctor` exits 0, `Agents installed` reads `45 agent(s) installed`, and it ends `✅ SuperClaude is healthy` (T:1932-1951). The last count is `0`: none of the nine retired agents remain (T:1995 "0 of 9").

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 23: A second forced install and `update` change nothing but `settings.json` copies

**Do:**

```bash
find "$HC" -name '*.bak.*' | sort > "$T/s2-bak-before.txt"
sc superclaude install --force 2>&1 | grep -E 'Retiring|Removed|Kept|No retired|Saved'; echo "[exit=${PIPESTATUS[0]}]"
find "$HC" -name '*.bak.*' | sort > "$T/s2-bak-after.txt"
echo "before=$(wc -l < "$T/s2-bak-before.txt") after=$(wc -l < "$T/s2-bak-after.txt"); new:"; comm -13 "$T/s2-bak-before.txt" "$T/s2-bak-after.txt" | sed "s#$H/home#~#"
sc superclaude update 2>&1 | grep -E 'Retiring|Removed|Kept|No retired|Saved|notice'; echo "[exit=${PIPESTATUS[0]}]"
```

**Expected result:** the forced install prints `No retired MCP registrations present.` and `No retired commands, skills or agents present.`, no `Saved` line (every file now equals the shipped one), exit 0, and `before=91 after=92; new:` with one line `~/.claude/settings.json.bak.<time>` (T:1952-1958). `update` prints `Retiring commands, skills and agents this release no longer ships...` and `No retired commands, skills or agents present.`, exit 0 (T:1959-1960; `update` skips the codegraph step and the MCP retire step by design, `main.py:356-447`). After `update` the saved copies total 93 (derived: the e2e run's later counts are 21 deleted at T:1963-1966 and 72 left at T:1994, and 72 + 21 = 93; the one copy beyond the 92 is the `settings.json` backup `update` writes).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 24: Clean up the saved copies, then `doctor` again

Nothing deletes saved copies for you. These are the commands from `docs/getting-started/upgrading.md` ("Saved copies of changed files"), pointed at the throwaway home. They delete only files whose name contains `.bak.` under `<H>/home/.claude`.

**Do:**

```bash
case "$H" in "$T"/*) ;; *) echo "STOP: H is not under T"; false;; esac && {
find "$HC/commands/sc" "$HC/rules" "$HC/output-styles" "$HC/agents" "$HC/templates" -name '*.bak.*' | wc -l
find "$HC" -maxdepth 1 -name '*.md.bak.*' | wc -l
find "$HC/commands/sc" "$HC/rules" "$HC/output-styles" "$HC/agents" "$HC/templates" -name '*.bak.*' -delete
find "$HC" -maxdepth 1 -name '*.md.bak.*' -delete
find "$HC" -name '*.bak.*' | sed "s#$H/home#~#"
}
sc superclaude doctor --verbose; echo "[exit=$?]"
counts
```

**Expected result:** the first count is `84` (14 commands + 6 rules + 1 output style + 37 agents + 26 templates) and the second is `5`; after the deletes only `~/.claude/settings.json.bak.<time>` files remain (4 of them: 1 from the Step 15 seed install, 1 from Step 18, 1 from Step 23's install, 1 from its `update`). The e2e run itself deleted only the commands, rules and output-styles copies (21, T:1963-1966), then ran `doctor`, which stayed healthy (T:1968-1987), and left 72 saved copies (T:1994 = 37 agents + 26 templates + 5 core + 4 `settings.json`). So the figures 84 / 5 / 4 are not read from a run of this exact command; they add up with the measured ones (84 + 5 + 4 = 93 = 72 + 21) and are marked UNVERIFIED (not run: the e2e clean-up covered three of the five folders). `doctor` exits 0 and `✅ SuperClaude is healthy`. `counts` shows `commands/sc: 41`, `agents: 45`, `skills: 33`, `hooks: 21`, 15 core files (T:1988-1993) and, derived, `saved copies (*.bak.*) under ~/.claude: 4`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 25: `./update.sh` from a clone

`update.sh` runs `pipx install --force ./`, `superclaude install --force`, `make sync-dev` and `superclaude doctor`, and stops at the first failure (`set -euo pipefail`; `update.sh:1-9`, the script is identical at `v6.1.0` and `v6.4.0`). `make sync-dev` writes a `.claude/` folder inside the clone, so run it on a copy, never in your working clone. Since 6.4.0 `make sync-dev` also runs `uv run python src/superclaude/cli/pragmatic_helper.py --check` and fails with `src/superclaude/output-styles/pragmatic-helper.md is out of date` if the helper style does not match its source (`Makefile:159-162`).

**Do:** (run this from inside your IronClaude clone; `git archive` only reads it)

```bash
H="$T/clone-update"; mkdir -p "$H/home" "$H/clone"
git archive "$TAG" | tar -x -C "$H/clone"
sc claude --version
sc bash -c "cd '$H/clone' && ./update.sh" 2>&1 | tee "$T/s4-update.txt" | grep -E 'installing superclaude|installed package|Installed|Syncing|Sync complete|Skills:|Agents:|Commands:|Hooks:|Templates:|Output styles:|✅|❌|checks failed|Removed|Kept'
echo "[exit=${PIPESTATUS[0]}]"
sc superclaude --version
counts
ls "$H/clone/.claude"
```

**Expected result:** exit 0 (T:3456). The output shows `installing superclaude from spec '<H>/clone'` and `installed package superclaude 6.4.0` (T:3154-3156), the install lines of Step 6 (`Installed 15 core framework files`, `41 commands`, `45 agents`, `33 skills`, `53 templates`, `Output styles: 2 installed`; T:3162-3414), then `🔄 Syncing src/superclaude/ → .claude/ for local development...` (T:3430), a line `Installed 27 packages in 47ms` from `uv` (it matches the `Installed` filter; the package count and time are host-specific, T:3437), then `✅ Sync complete.` with (T:3438-3444):

```text
   Skills:   33 directories
   Agents:    45 files
   Commands:  41 files
   Hooks:     20 files
   Templates: 52 files
   Output styles: 2 files
```

`Hooks: 20 files` is one less than the installer's 21 because `make sync-dev` counts `*.sh` files only and `pragmatic-subagent.js` is not one (`Makefile:168-173`; `src/superclaude/hooks/scripts` holds 19 `.sh` files and the `.js` file, and `session-init.sh` is copied in from `src/superclaude/scripts`). `Templates: 52 files` is one less than the installer's 53 because the count is `find ... -name '*.md'` and one template, `modularization-template-review/synthetic-dnsp-finding.contract`, is not a Markdown file (`find src/superclaude/templates -type f ! -name '*.md'` prints only that file). Then `doctor` with seven `✅` names and `✅ SuperClaude is healthy` (T:3445-3455; this `doctor` is not verbose). `--version` prints `SuperClaude, version 6.4.0` (T:3458). `counts` is the Step 10 result: `41 / 45 / 33`, `hooks: 21`, `output-styles: 2`, 15 core files, `saved copies ... 1` (T:3461-3466). `ls` shows at least `agents commands hooks output-styles skills templates` (the run listed `agents cache commands hooks output-styles settings.json skills templates`, T:3467).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 26: Without `pipx`, `update.sh` stops at its first command (derived)

**Do:**

```bash
rm -f -- "${T:?}/shims/pipx"; H="$T/clone-update"
sc bash -c "cd '$H/clone' && ./update.sh"; echo "[exit=$?]"
```

**Expected result:** (skip this step if `command -v pipx` printed `/usr/bin/pipx` or `/bin/pipx`: the restricted `PATH` would still find it) a `pipx: command not found` message and exit 127, because `pipx install --force ./` is the first command and `set -e` stops there (`update.sh:1-9`; `docs/getting-started/upgrading.md` says the same). UNVERIFIED (not run: no run of the e2e script removed `pipx`). This deletes only the link `pipx` inside `<T>/shims`, which this guide created. Put it back afterwards with `ln -s "$(command -v pipx)" "$T/shims/pipx"` if you want to run more steps.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 27: The 6.1.0 versus 6.4.0 differences you saw

**Do:** write down, from the steps above, the version-versus-version facts you observed: Step 15 counts (`34 / 48 / 26 / 18 hooks / 12 core / 1 output style`), Step 10 counts (`41 / 45 / 33 / 21 hooks / 15 core / 2 output styles`), the `Saved 5 changed core file(s)`, `Saved 37 changed agent(s)` and `Saved 26 changed template(s)` lines in Step 18 (no such lines are printed by the 6.1.0 installer), and the `Removed agent ...` lines in Step 18.

**Expected result:** all of them match the table at the top of this guide. If the Step 15 counts match the Step 10 counts, you installed 6.4.0 twice and the upgrade test does not mean anything.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 28: Your real home did not change

**Do:**

```bash
real_state > "$T/real-after.txt"; diff "$T/real-before.txt" "$T/real-after.txt" && echo REAL_HOME_UNCHANGED
```

**Expected result:** `REAL_HOME_UNCHANGED`. The e2e run printed `REAL_HOME_UNCHANGED` too (T:3469-3474; its check compared per-file sizes and times, a finer test than this one). On a machine where other Claude sessions run, the first line (a hash of directory listings with timestamps) can change for reasons that are not this guide, for example a skill updated by another session. If it differs, run `ls -l --time-style=+%s ~/.claude/commands/sc ~/.claude/agents ~/.claude/skills ~/.local/bin` and read the file names before you decide. If `pipx list --short` changed, the guide leaked into your real `pipx`: report it.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

---

## Edge cases

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| Upgrade from 5.0.0 with an edited retired command `/sc:roadmap` (this is not a step of this guide) | the installer keeps `/sc:roadmap` and prints `Kept /sc:roadmap: ... Remove it yourself with `rm <path>``; `doctor` then exits **1** with `❌ Skills installed` and `Missing command-required skill(s): sc:roadmap-protocol` and `⚠️  1/7 checks failed`; after the printed `rm` commands, `doctor` exits 0. A kept retired agent (Step 21) does not do this; a kept command that names a removed skill does | T:2688, 3056-3075, 3077-3101; `doctor.py:331-367` | ☐ |
| A retired skill folder with an extra file of yours (5.0.0 path, not a step) | `Kept skill sc-tasklist-protocol: 1 path(s) in it were added or changed after IronClaude installed it (my-notes.txt). ... Remove it yourself with `rm -r <path>`` (a skill folder needs `rm -r`) | T:2710; `install_retired_files.py:219` | ☐ |
| The whole 5.0.0 path, measured (not a step) | 5.0.0 seed: commands 45, agents 45, skills 38, hooks 13, core 11 (T:2274-2280). After `install --force` of 6.4.0: commands 42 and skills 34 (the kept `roadmap.md` and `sc-tasklist-protocol`), agents 45, hooks 21, 15 core files (T:2719-2724); 110 saved copies (commands 30, rules 6, output styles 1, `settings.json` 2, core 8, agents 35, templates 28; skills 0: T:2837, 2319, 2629); the retire step removes 34 items (12 commands, 9 agents, 13 skills) and keeps the two edited ones (T:2680-2717); `doctor` exit 1 while they are kept (T:3075) and exit 0 after the two `rm` lines, 111 copies after a second forced install, 37 deleted by the documented clean-up, 75 left (T:3101, 3107, 3113-3116, 3144) | transcript lines as cited | ☐ |
| `install` with no network or no working `claude` | everything before codegraph is installed, the retire steps still run, the command exits 1 | `main.py:241-296` (derived) | ☐ (UNVERIFIED: not run) |
| `install --force` when a changed file cannot be copied aside (folder not writable) | that file is left untouched, listed as failed, the command exits 1 | `install_keep.py` and the installers' `failed` lists (derived) | ☐ (UNVERIFIED: not run) |
| `install` exits 1 with `Claude CLI is unavailable` | the `claude` binary was replaced while the installer ran (its auto-updater does this); run the install again. The private copy from Step 1 prevents it | `c-e2e-run.sh:38-39` comment, `install_mcp.py`; the run's `wait_claude` guard (T:63) exists for it | ☐ (UNVERIFIED) |
| `install --list` while `.bak.` template copies exist | the copies are not counted: `Templates: 53 available, 53 installed` with 26 saved template copies present | T:1529, 1896 | ☐ |

## Cleanup

The guide deletes only inside the folder it created. Check the path, then remove it:

```bash
echo "$T"        # must be /tmp/d01-guide.<random>
case "$T" in /tmp/d01-guide.*) rm -rf -- "$T";; *) echo "STOP: T is not the guide folder";; esac
unset -f sc counts real_state; unset T H HC TAG SRC RET
```

Nothing else was written outside `$T`: the throwaway homes, the `pipx` installs and the codegraph downloads all live under it.

## Overall result

☐ **PASS**: install, upgrade from 6.1.0 and `doctor` work as documented for `v6.4.0` (version 6.4.0)
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** v6.4.0 (f06c16c616e3ad767b18319465cbd1cb9be7d78c)
