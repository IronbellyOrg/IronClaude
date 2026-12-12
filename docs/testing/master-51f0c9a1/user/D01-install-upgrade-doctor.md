# E2E Test Guide: install, upgrade and doctor (`superclaude` 6.1.0 metadata, `master` anchor 51f0c9a1)

Anchor: 51f0c9a1 (untagged, version metadata 6.1.0)

- **Capability:** put IronClaude on a machine (`pipx` package, then `superclaude install` copies the framework into `~/.claude/`), move an existing 6.1.0 install to this commit, and check the result with `superclaude doctor`.
- **Audience:** end user / operator
- **Supersedes:** `docs/testing/v5.0.0/user/D01-install-upgrade-doctor.md` (the v5.0.0 guide; its counts, its 5.0.0 upgrade path and its Tier A/B/C layout no longer match).
- **Source of truth:** `src/superclaude/cli/main.py` (`install`, `update`, `install-skill`, `doctor`, `version`), `cli/doctor.py`, `cli/install_retired_files.py`, `cli/install_keep.py`, `cli/install_skill.py`, `cli/install_ccsession.py`, `skills/ccsession-tag/retention.py`, `update.sh`; the real end-to-end run of `docs/testing/master-51f0c9a1/c-e2e-run.sh`.
- **Est. time:** about 60 minutes (three `pipx` installs and three codegraph downloads).
- **Ledger id:** WD4

## How to read the evidence

- **T:nnn** means line nnn of the saved install transcript `docs/testing/master-51f0c9a1/c-e2e-transcript.txt` (run 3 of the end-to-end script; runs 2 and 3 have the same line numbers up to line 3380, and the guide's observations were first read in run 2). Where a line differs between the runs, the text says so. If a line number is off in your copy, search the transcript for the quoted text.
- **WD4 run** means a command the guide writer ran with a throwaway `HOME` against the anchor code (`/tmp/pr-anchor-venv/bin/superclaude`). Only read-only commands were run this way: `--version`, `version`, `install --list`, `doctor`, `doctor --verbose` and `--help`.
- **derived** means read from the code and not run. **UNVERIFIED (not run: ...)** means nobody has seen it happen.
- Paths in expected output are shown as `<H>/home/...`, where `<H>` is the folder you set in Step 1.

## What is tag behaviour and what is master behaviour

The code at this commit still says `6.1.0`, but the commit is 1005 commits past the tag `v6.1.0`. Both print `SuperClaude, version 6.1.0`, so the version number cannot tell them apart. The counts can.

| What | `v6.1.0` tag | `master` at 51f0c9a1 | Evidence |
|---|---|---|---|
| Core files installed | 12 | 15 (adds `ISSUE-FULL.md`, `ISSUE-STANDARD.md`, `ISSUE-TIERS.md`) | T:1175, T:67-82 |
| Slash commands | 34 | 38 | T:1171, T:88 |
| Agents | 48 | 45 | T:1172, T:134 |
| Skills | 26 | 30 | T:1173, T:185 |
| Hook scripts | 18 | 21 | T:1067, T:223 |
| `superclaude --help` command groups | 16 (derived: `git diff v6.1.0 51f0c9a1 -- src/superclaude/cli/main.py` adds `asks`, `contract` and `estimate`) | 19 | T:42-60 |
| Copy saved before `install --force` or `update` overwrites a changed file | commands, rules, output styles, plus `settings.json` | the same, and also core files, agents and templates | `CHANGELOG.md` [Unreleased] "Installers: core files, agents and templates are saved before ..." (issue 676); T:1217, T:1336, T:1503; at the tag, `install_core.py` imports only `same_content` from `install_keep`, at the anchor it imports `backup_if_differs` (`git grep install_keep v6.1.0`) |
| Retire step for commands, skills, agents | exists (prints "Retiring commands, skills and agents..."), but its list does not include these nine agents | removes eight unchanged agents and keeps an edited one: `business-panel-experts`, `frontend-architect`, `learning-guide`, `rf-analyst`, `rf-assembler`, `rf-task-builder`, `rf-task-executor`, `rf-task-researcher`, `rf-team-lead` | T:1167-1168 (tag installer output), T:1546-1554; `install_retired_data.py` has no `rf-team-lead` at `v6.1.0` and one at the anchor |
| Conversation retention target | 90 days | 90 days (unchanged: `MIN_DAYS = 90` at `retention.py:63` in both) | `git show v6.1.0:src/superclaude/skills/ccsession-tag/retention.py` |
| `doctor`, `install-skill`, `update.sh`, `install_retired_files.py` | same bytes as master | same | `git diff --stat v6.1.0 51f0c9a1` is empty for these files |

## What needs what

| Needs | Steps |
|---|---|
| Network and read access to `https://github.com/IronbellyOrg/IronClaude` (the `pipx` install from a git address; the repository may be private) | 2, 15, 17 |
| Network for `pipx` to fetch the package's dependencies, to download the pinned codegraph 1.6.2 (SHA-256 verified; the install exits 1 if it fails) and to install Claude plugins, and a working `claude` command | 2, 6, 15, 17, 18, 25 (Steps 11, 12, 23 run the installer again and still call `claude`) |
| A clone of this repository that contains commit 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998 | 25 (and Step 2 if you use the local-archive fallback) |
| `pipx`, `make`, `git`, `node`, `uv`, `jq`, `python3`, `claude` on your `PATH` | all |
| GitHub write, a paid model call, Orca | none. No step needs them. Orca is hidden on purpose (Step 1). |

Nothing in this guide touches your real `~/.claude`, `~/.local` or `~/.codegraph`. Step 1 records a before picture of the real home and Step 28 compares it.

## Preconditions

- `pipx --version`, `make --version`, `git --version`, `jq --version` and `claude --version` each print a version in your normal shell.
- A terminal you keep open for the whole guide. Every step reuses the variables and the `sc` helper from Step 1. If you open a new terminal, repeat Step 1 but keep your old `T` folder (set `T=` to the old path instead of calling `mktemp`).
- Free space under `/tmp` for three `pipx` environments and three codegraph downloads (the size was not measured).

## What you're verifying

1. A brand-new user can install the package and the framework into an empty home, the install prints the counts above, `doctor` reports healthy, and a second install changes nothing except one new `settings.json.bak.<time>` copy.
2. The conversation-retention value is 90 days, a larger value is never lowered, and a managed-settings value wins.
3. The removed command groups answer "No such command" with exit status 2.
4. A user on the 6.1.0 tag who upgrades to this commit gets a retire step that removes unchanged retired agents, keeps an edited one and prints the exact `rm` command, saves a copy of every changed file first, and gets a healthy `doctor`.
5. `./update.sh` from a clone installs that clone into the (throwaway) home and ends healthy.

---

## Steps

### Step 1: Set up a throwaway area, the `sc` helper and the real-home baseline

**Do:** (paste the whole block)

```bash
T=$(mktemp -d /tmp/d01-guide.XXXXXXXX) && [ -n "$T" ] && echo "T=$T"
A=51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998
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

**Expected result:** `T=/tmp/d01-guide.<random>` is printed; `real_state` prints a 16-character hash and the list of your pipx packages (the e2e run printed `pipx: superclaude 6.1.0` on its host, T:7, which only reflects what was installed there); the last command prints a Claude Code version, for example `2.1.337 (Claude Code)` (T:2, T:12). The e2e run used the same restricted environment (`env -i`, a private copy of `claude`, codegraph and Orca hidden: `c-e2e-run.sh` lines 36-58).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 2: New user: install the package with `pipx` from the anchor commit

**Do:**

```bash
H="$T/new-user"
sc pipx install "$SRC@$A"; echo "[exit=$?]"
```

If the address cannot be fetched (private repository, no credentials), use a local copy of the same commit instead and write down that you did:

```bash
mkdir -p "$T/anchor-src" && git archive "$A" | tar -x -C "$T/anchor-src"   # run inside your clone
sc pipx install "$T/anchor-src"; echo "[exit=$?]"
```

**Expected result:** `installed package superclaude 6.1.0, installed using Python <your version>`, then `These apps are now globally available` with two apps, `ic` and `superclaude`, and `[exit=0]` (T:14-26; the Python version and the `✨` lines are host-specific). The `pipx` install from the git address worked in the e2e run (T:14); the local-archive route is the script's fallback and was not needed in run 2 (UNVERIFIED (not run: run 2 used the git address for every `pipx` step)).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 3: `--version` and `version`

**Do:**

```bash
sc superclaude --version; echo "[exit=$?]"
sc superclaude version;   echo "[exit=$?]"
```

**Expected result:** `SuperClaude, version 6.1.0` (T:29) and `SuperClaude version 6.1.0` (WD4 run; `main.py:554`, the `version` command prints without the comma). Both exit 0. The two spellings differ; that is how the code is written.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 4: `--help` lists 19 command groups

**Do:**

```bash
sc superclaude --help; echo "[exit=$?]"
```

**Expected result:** a `Commands:` list of exactly these 19 names, in this order: `asks`, `contract`, `doctor`, `estimate`, `eval`, `init-lite`, `install`, `install-skill`, `issue-pipeline`, `issue-watch`, `mcp`, `observe`, `recommend`, `reflect`, `review`, `swarm`, `sweep`, `update`, `version`. Exit 0. (T:42-62.) The tag `v6.1.0` lists 16 (no `asks`, `contract`, `estimate`; derived from the `main.py` diff, UNVERIFIED (not run: needs a tag install)). No `roadmap`, `sprint`, `prd`, `cleanup-audit`, `cli-portify` or `tasklist`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 5: Before the install: `install --list` and `doctor` on an empty home

**Do:**

```bash
sc superclaude install --list > "$T/list-before.txt"; echo "[exit=$?]"
grep -nE '^(Core|Commands|Agents|Skills|Templates):|User registration|codebase-memory|serena' "$T/list-before.txt"
sc superclaude doctor; echo "[exit=$?]"
```

**Expected result:**

- `install --list` exits 0. The count lines read `Core: 15 available, 0 installed`, `Commands: 38 available, 0 installed`, `Agents: 45 available, 0 installed`, `Skills: 30 available, 0 installed`, `Templates: 53 available, 0 installed`, then a `codegraph MCP (pinned v1.6.2; user scope):` block with `User registration: absent`, then `Retired MCP registrations (user scope):` with `codebase-memory-mcp    absent` and `serena                 absent`. (WD4 run, against the anchor with a throwaway home; the other lines of the codegraph block name the codegraph found on your `PATH` and are not checked here. With codegraph hidden by Step 1 they may differ: UNVERIFIED.)
- `doctor` prints seven check lines, six `✅` and one `❌ ccsession installed`, ends with `⚠️  1/7 checks failed` and exits 1. The `❌` line carries the suffix ` (warning: ~/.local/bin not on PATH)` only when the throwaway `.local/bin` is not on `PATH`; with `sc` it is, so expect no suffix (derived from `doctor.py:121-129`; the WD4 run did not use `sc`). The `codegraph MCP registration` line has the detail `no codegraph registration; run `superclaude install``.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 6: New user: `superclaude install`

**Do:**

```bash
sc superclaude install 2>&1 | tee "$T/s1-install.txt"; echo "[exit=${PIPESTATUS[0]}]"
```

**Expected result:** exit 0 and, in this order (T:64-329):

| Phase | Line |
|---|---|
| core | `✅ Installed 15 core framework files:` (T:67) |
| commands | `✅ Installed 38 commands:` (T:88) |
| agents | `✅ Installed 45 agents:` (T:134) |
| skills | `✅ Installed 30 skills:` (T:185) |
| ccsession | `ccsession wired at <H>/home/.local/bin/ccsession` (T:219) |
| hooks | `✅ Copied 21 hook script(s) to <H>/home/.claude/hooks:` (T:223) and `📋 settings.json merge: events=8 added=19` (T:246) |
| data | `📦 Seeded 1 data file(s):` with `auggie-projects.txt` (T:248) |
| templates | `✅ Installed 53 templates:` (T:253) |
| user setup | `✅ Rules: 21 installed, 0 kept, in <H>/home/.claude/rules (never auto-loaded)`, `✅ Output styles: 1 installed, 0 kept, ...`, `✅ Settings defaults: added 27 (outputStyle, model, effortLevel, ...)` and `💾 Backup: <H>/home/.claude/settings.json.bak.<UTC time>` (T:312-315) |
| codegraph | `installed codegraph 1.6.2 (SHA-256 verified) at <H>/home/.codegraph/versions/v1.6.2` and `Registration: exact user stdio entry verified (...)` (T:321-322) |
| retire MCP | `No retired MCP registrations present.` (T:325) |
| retire files | `No retired commands, skills or agents present.` (T:328) |

Host-dependent lines: `Orca skills: Orca CLI not found; skipped` (T:316; Orca is hidden by Step 1), `Plugins: installed frontend-design@..., notion@..., dropbox@..., google-cloud-storage@..., understand-anything@..., ponytail@..., typesafe@...` (T:317; needs the network and `claude`), and `⚠️  Playwright browser: no Chromium (install failed: npx not found); ...` (T:318; there is no `npx` on the restricted `PATH`). In run 2 that warning did not change the exit status (T:329).

A failure of the codegraph phase (no network, no `claude`) makes the whole command exit 1 after everything above it was installed (`main.py:241-255`, `285-296`; derived, UNVERIFIED (not run: needs a failing network)).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 7: `install --list` after the install

**Do:**

```bash
sc superclaude install --list > "$T/list-after.txt"; echo "[exit=$?]"
grep -nE '^(Core|Commands|Agents|Skills|Templates):|Executable|Owner|User registration|Ready for|codebase-memory|serena' "$T/list-after.txt"
grep -c 'not installed' "$T/list-after.txt"
```

**Expected result:** exit 0; `Core: 15 available, 15 installed`, `Commands: 38 available, 38 installed`, `Agents: 45 available, 45 installed`, `Skills: 30 available, 30 installed`, `Templates: 53 available, 53 installed` (T:348, 390, 439, 473, 530). The codegraph block reads `Executable: <H>/home/.codegraph/versions/v1.6.2/bin/codegraph (1.6.2)`, `Owner: owned (receipt) ...`, `User registration: matches`, `Ready for Serena retirement: yes`, and the two retired registrations read `absent` (T:532-540). The count of `not installed` lines is `0`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 8: `doctor --verbose` is healthy

**Do:**

```bash
sc superclaude doctor --verbose; echo "[exit=$?]"
```

**Expected result:** exit 0 and seven `✅` lines, each with its detail (T:542-561): `pytest plugin loaded` (`SuperClaude pytest plugin is active`), `Agents installed` (`45 agent(s) installed`), `Skills installed` (`30 skill(s) installed: ccsession-tag, confidence-check, ...`), `Configuration` (`SuperClaude 6.1.0 installed correctly`), `ccsession installed` (`ccsession skill, launcher, env and hook present`), `codegraph MCP registration` (`Ready for Serena retirement: yes`), `Retired MCP registrations` (`No legacy registration to retire`), then `✅ SuperClaude is healthy`. Plain `doctor` (without `--verbose`) hides the details but still exits by the same rule: 1 if any check is `❌`, otherwise 0 (`main.py:539-548`). It passes even when codegraph is missing, and only prints the `no codegraph registration` line, so use `--verbose` to see it.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 9: The codegraph registration and binary

**Do:**

```bash
jq '.mcpServers.codegraph' "$H/home/.claude.json"
sc codegraph --version; echo "[exit=$?]"
```

**Expected result:** a JSON object with `"type": "stdio"`, `"command": "<H>/home/.codegraph/versions/v1.6.2/bin/codegraph"`, `"args": ["serve", "--mcp"]`, an `env` with `CODEGRAPH_TELEMETRY` `"0"`, `CODEGRAPH_NO_UPDATE_CHECK` `"1"` and `CODEGRAPH_MCP_TOOLS` `"node,search,callers,callees,impact,files,status"`, and `"alwaysLoad": true` (T:562-578). `codegraph --version` prints `1.6.2` and exits 0 (T:579-581; the throwaway `.local/bin/codegraph` link comes before the hidden stub on `PATH`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 10: What was installed

**Do:**

```bash
counts
```

**Expected result:** (T:583-588)

```text
commands/sc: 38
agents: 45
skills: 30
hooks: 21   templates: 3   rules: 3   output-styles: 1
core md files (15): BASH_INSPECTION_POLICY.md BUSINESS_PANEL_EXAMPLES.md BUSINESS_SYMBOLS.md CLAUDE.md CODEGRAPH.md HOW-WE-WORK.md ISSUE-BACKLOG.md ISSUE-FULL.md ISSUE-HANDOFF.md ISSUE-STANDARD.md ISSUE-TIERS.md PRINCIPLES.md RESEARCH_CONFIG.md RULES.md WORKER-CONTRACT.md
saved copies (*.bak.*) under ~/.claude: 1
```

`templates: 3` and `rules: 3` count top-level entries of those folders, not files (53 templates and 21 rules sit in them). The one saved copy is `settings.json.bak.<time>` from Step 6.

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

**Expected result:** exit 0. The filtered output contains `Skipped 15 existing files (use --force to overwrite)`, `Skipped 38 existing commands (use --force to reinstall)`, `Skipped 45 existing agents`, `Skipped 30 existing skills`, `Skipped 21 existing script(s)`, `settings.json merge: events=8 added=0 skipped-existing=19`, `Backup: <H>/home/.claude/settings.json.bak.<new time>`, `Preserved 1 existing data file(s)` with `auggie-projects.txt (user-edited; not overwritten)`, `Skipped 53 existing templates`, `Rules: 0 installed, 21 kept`, `Output styles: 0 installed, 1 kept`, `Settings defaults: already present`, `Plugins: already installed`, `using codegraph 1.6.2 at <H>/home/.codegraph/versions/v1.6.2/bin/codegraph`, and the two `No retired ...` lines (T:595, 617, 664, 716, 755, 778-782, 787, 846-861). The only new saved copy is one `~/.claude/settings.json.bak.<time>` (T:863-864). `settings.json` is backed up on every run, even when nothing is merged.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 12: Conversation retention (`cleanupPeriodDays`) is 90, a managed value wins

Claude Code deletes a saved conversation older than `cleanupPeriodDays` days (30 by default). `superclaude install` raises the value in the user's `settings.json` to 90 when it is missing or lower, never lowers a larger one, and writes nothing when the machine's managed settings already set it (managed settings win). Source: `retention.py:58-65`, `180-238`; `install_ccsession.py:105-125`.

**Do:**

```bash
# (a) What the install of Step 6 left, and what your machine's managed settings say (Linux paths; macOS: /Library/Application Support/ClaudeCode).
echo "user file: $(jq -c '.cleanupPeriodDays' "$H/home/.claude/settings.json")"
echo "managed:   $(cat /etc/claude-code/managed-settings.json /etc/claude-code/managed-settings.d/*.json 2>/dev/null | jq -c '.cleanupPeriodDays' 2>/dev/null | tr '\n' ' ')"

# (b) Install again with an EMPTY managed-settings folder (the documented override for tests).
mkdir -p "$H/home/no-managed"
sc env CCSESSION_MANAGED_SETTINGS_DIR="$H/home/no-managed" superclaude install >/dev/null 2>&1; echo "[exit=$?]"
echo "user file now: $(jq -c '.cleanupPeriodDays' "$H/home/.claude/settings.json")"

# (c) The installed helper script, on three settings files.
RET="$H/home/.claude/skills/ccsession-tag/retention.py"
jq '.cleanupPeriodDays=500' "$H/home/.claude/settings.json" > "$H/home/s.json" && cp "$H/home/s.json" "$H/home/.claude/settings.json"
sc env CCSESSION_MANAGED_SETTINGS_DIR="$H/home/no-managed" python3 "$RET" ensure "$H/home/.claude/settings.json"; echo "[exit=$?] value: $(jq -c '.cleanupPeriodDays' "$H/home/.claude/settings.json")"
jq '.cleanupPeriodDays=7' "$H/home/.claude/settings.json" > "$H/home/s.json" && cp "$H/home/s.json" "$H/home/.claude/settings.json"
sc env CCSESSION_MANAGED_SETTINGS_DIR="$H/home/no-managed" python3 "$RET" ensure "$H/home/.claude/settings.json"; echo "[exit=$?] value: $(jq -c '.cleanupPeriodDays' "$H/home/.claude/settings.json")"
printf '{ not json' > "$H/home/bad.json"
sc env CCSESSION_MANAGED_SETTINGS_DIR="$H/home/no-managed" python3 "$RET" ensure "$H/home/bad.json"; echo "[exit=$?] file: $(cat "$H/home/bad.json")"
```

**Expected result:**

- (a) If your machine has no managed `cleanupPeriodDays`, `user file: 90` and `managed:` empty. If it has one of 90 or more, `user file: null` (the installer wrote nothing) and `managed:` shows it. On the e2e host the managed value was 90 and the user file read `null` (T:865-867).
- (b) exit 0, then `user file now: 90` (T:868-871; the label the script printed in runs 1 and 2 said "365", which was stale text in the script and is fixed in the saved run 3; the value read back is 90).
- (c) first run: `cleanupPeriodDays is already 500 in ~/.claude/settings.json (at least 90); no change.`, exit 0, value `500` (T:873-876). Second: `Set cleanupPeriodDays to 90 in ~/.claude/settings.json (was 7). Claude Code now keeps saved sessions for 90 days.`, exit 0, value `90` (T:877-880). Third: `WARNING: ~/bad.json is not valid JSON; cleanupPeriodDays left unset. Add "cleanupPeriodDays": 90 yourself.`, exit 3, and the file still reads `{ not json` (T:881-884). The `~` stands for the throwaway home.
- A managed value below 90 makes `ensure` exit 3 and the installer append a `ccsession installed; warning: ...` note (derived from `retention.py:197-201` and `install_ccsession.py:124-150`, UNVERIFIED (not run: needs a managed file below 90, which only an administrator can write)).
- 6.1.0 tag versus master: both use 90 (`MIN_DAYS = 90` at `retention.py:63` in both). The tag `v6.0.0` used 365 (`git show v6.0.0:src/superclaude/skills/ccsession-tag/retention.py`, line 57).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 13: Removed command groups answer exit 2

**Do:**

```bash
for g in roadmap sprint ic prd cleanup-audit cli-portify tasklist; do sc superclaude "$g" --help; echo "[$g exit=$?]"; done 2>&1
```

**Expected result:** for each group, `Error: No such command '<name>'.` after `Usage: superclaude [OPTIONS] COMMAND [ARGS]...` and `Try 'superclaude --help' for help.`, and `[<name> exit=2]`. Seen in run 2 for `roadmap`, `sprint` and `ic` (T:886-903). `prd`, `cleanup-audit`, `cli-portify` and `tasklist` are derived: `main.py` registers no group of those names (UNVERIFIED (not run in the e2e run)). `ic` is also the name of a separate program that `pipx` put on the `PATH` (Step 2); `superclaude ic` is not a group.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 14: `install-skill` (derived from code; not run by the guide writer)

`superclaude install-skill <name>` copies one skill folder into a target folder (default `~/.claude/skills`). The writer of this guide was not allowed to run it, so every expected result below is read from `main.py:464-500` and `install_skill.py:12-55` and is UNVERIFIED (not run: install-skill was barred while writing this guide). It writes only to the target you give.

**Do:**

```bash
sc superclaude install-skill nonesuch --target "$T/skill-target"; echo "[exit=$?]"; ls "$T/skill-target" 2>&1
sc superclaude install-skill confidence-check --target "$T/skill-target"; echo "[exit=$?]"
sc superclaude install-skill confidence-check --target "$T/skill-target"; echo "[exit=$?]"
sc superclaude install-skill confidence-check --target "$T/skill-target" --force; echo "[exit=$?]"
```

**Expected result:**

1. standard output `📦 Installing skill 'nonesuch' to <T>/skill-target...`, standard error `❌ Skill 'nonesuch' not found`, exit 1, and `ls` says the folder does not exist (the code returns before it creates the target).
2. `✅ Skill 'confidence-check' installed successfully to <T>/skill-target/confidence-check`, exit 0.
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

**Expected result:** `pipx` installs `superclaude 6.1.0`; `--version` prints `SuperClaude, version 6.1.0` (T:1193-1194 shows the same version string after the upgrade, so the version cannot tell tag from master). The install exits 0 and ends with `No retired MCP registrations present.` and `No retired commands, skills or agents present.` (T:1164-1168). `counts` prints (T:1171-1176):

```text
commands/sc: 34
agents: 48
skills: 26
hooks: 18   templates: 3   rules: 3   output-styles: 1
core md files (12): BASH_INSPECTION_POLICY.md BUSINESS_PANEL_EXAMPLES.md BUSINESS_SYMBOLS.md CLAUDE.md CODEGRAPH.md HOW-WE-WORK.md ISSUE-BACKLOG.md ISSUE-HANDOFF.md PRINCIPLES.md RESEARCH_CONFIG.md RULES.md WORKER-CONTRACT.md
saved copies (*.bak.*) under ~/.claude: 1
```

These are the 6.1.0 tag counts. The e2e run laid the tag down with the tag's own installer run from a source copy and `install --force` (T:911-1169); this guide uses `pipx` and a plain install, which runs the same installer code on an empty home (UNVERIFIED (not run: the `pipx` route to the tag was not exercised in run 2; if your counts differ, stop and report it)).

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

**Expected result:** the last line prints `9`: all nine agents that this commit retires are present in a 6.1.0 install (T:1177-1178 "9 of 9"). These are the same four edits the e2e run made (`c-e2e-run.sh` lines 207-210).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 17: Upgrade the package to the anchor commit

**Do:**

```bash
sc pipx install --force "$SRC@$A"; echo "[exit=$?]"
sc superclaude --version
```

**Expected result:** `installed package superclaude 6.1.0` and the `ic` / `superclaude` apps, exit 0; then `SuperClaude, version 6.1.0` again (T:1180-1195). This is Step 2 of `docs/getting-started/upgrading.md` with the commit as the source. The files in `~/.claude` are still the 6.1.0 ones: run `counts` to see it is still `34 / 48 / 26`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 18: Upgrade the installed files with `install --force` (the retire step)

**Do:**

```bash
sc superclaude install --force 2>&1 | tee "$T/s2-upgrade.txt" | grep -E 'Installed|Copied|Saved|Rules:|Output styles:|merge:|Settings defaults|Backup|Removed|Kept|Retiring|No retired'
echo "[exit=${PIPESTATUS[0]}]"
```

The whole output is saved in `$T/s2-upgrade.txt` (the filter hides the long file lists).

**Expected result:** exit 0 (T:1556) and these lines (T:1198-1555):

- `✅ Installed 15 core framework files:` then `💾 Saved 5 changed core file(s) before overwriting:` naming `CLAUDE.md.bak.<time>`, `HOW-WE-WORK.md.bak.<time>`, `ISSUE-BACKLOG.md.bak.<time>`, `ISSUE-HANDOFF.md.bak.<time>` and `WORKER-CONTRACT.md.bak.<time>` (T:1200-1222). This save is master behaviour; the tag overwrites core files with no copy.
- `✅ Installed 38 commands:` then `💾 Saved 13 changed command(s) before overwriting:` (T:1228, 1268; the list includes `analyze.md.bak.<time>`).
- `💾 Saved 37 changed agent(s) before overwriting:` (T:1336), `✅ Copied 21 hook script(s)` (T:1417), `📋 settings.json merge: events=8 added=1 replaced=18` and `💾 Backup: ...settings.json.bak.<time>` (T:1440-1441), `💾 Saved 19 changed template(s) before overwriting:` (T:1503), `✅ Rules: 21 installed, 0 kept` with `💾 Saved 1 changed rule file(s)` (`rules/prompts/document_review_loop_prompts.md.bak.<time>`) (T:1528-1529), `💾 Saved 1 changed output style(s)` (`output-styles/pragmatic.md.bak.<time>`) (T:1530-1531), and `✅ Settings defaults: added 3 (skillListingBudgetFraction, enableArtifact, enabledPlugins.typesafe@ironclaude); turned playwright@claude-plugins-official off (now off by default; ...)` (T:1532).
- The retire step (T:1545-1555):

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

The filter above does not show the last line; it is in `$T/s2-upgrade.txt`. No command or skill was retired on this path: the retire step lists only agents (T:1546-1554). Skill folders and hook scripts get no saved copy (`install_keep.py` docstring).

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
commands/sc: 38
agents: 46
skills: 30
hooks: 21   templates: 3   rules: 3   output-styles: 1
core md files (15): ... (the same 15 names as Step 10)
saved copies (*.bak.*) under ~/.claude: 78
commands=13 rules=1 output-styles=1 settings.json=2 core-files=5 agents=37 templates=19 skills=0
```

(T:1557-1563, 1643 for everything except `templates`, which is T:1503 and the total 78: 13+1+1+2+5+37+19.) `agents: 46` is the 45 shipped agents plus the kept `rf-team-lead`. The `grep -l` lists three files (`CLAUDE.md.bak.<time>`, `analyze.md.bak.<time>`, `pragmatic.md.bak.<time>`): your edits survive in the saved copies (derived: they are byte copies, `install_keep.py:backup_if_differs`, and the three names appear in the saved lists at T:1218, T:1269-1270, T:1620). `CLAUDE.md was overwritten` is printed (T:1944: overwritten, and one `CLAUDE.md.bak.<time>` exists). Skill folders have no saved copies: `skills=0` (T:1643). Many of the 78 copies are older shipped versions, not your edits: a file from 6.1.0 and a file you edited look the same to the installer, so both are saved (`docs/getting-started/upgrading.md`, "Saved copies of changed files").

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 20: `install --list` after the upgrade, with the kept copy still in place

**Do:**

```bash
sc superclaude install --list | grep -E '^(Core|Commands|Agents|Skills|Templates):|User registration|Ready for|codebase-memory|serena'
```

**Expected result:** `Core: 15 available, 15 installed`, `Commands: 38 available, 38 installed`, `Agents: 45 available, 46 installed` (the kept `rf-team-lead.md` counts as installed), `Skills: 30 available, 30 installed`, `Templates: 53 available, 53 installed` (the 19 saved template copies are not counted: T:1662, 1704, 1753, 1787, 1844), `User registration: matches`, `Ready for Serena retirement: yes`, and both retired registrations `absent` (T:1846-1854).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 21: `doctor` while the edited retired agent is still kept

**Do:**

```bash
sc superclaude doctor --verbose; echo "[exit=$?]"
```

**Expected result:** exit **0** and `✅ SuperClaude is healthy` (T:1856-1875). The `Agents installed` line reads `46 agent(s) installed`. `doctor` does not look at retired files, so a kept retired agent does not make it fail. The same `doctor` code is in the tag and at the anchor (`git diff v6.1.0 51f0c9a1 -- src/superclaude/cli/doctor.py` is empty). A kept retired command whose skill was removed is different: see the first edge case below.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 22: Run the `rm` command the installer printed, then `doctor` again

**Do:** copy the command exactly as printed in Step 18 (`grep -n 'rm ' "$T/s2-upgrade.txt"` shows it). Check that the path starts with `<H>/home/.claude/` (your throwaway folder), then run it. It is this one line:

```bash
rm "$H/home/.claude/agents/rf-team-lead.md"
sc superclaude doctor --verbose; echo "[exit=$?]"
ls "$HC/agents" | grep -cE '^(business-panel-experts|frontend-architect|learning-guide|rf-analyst|rf-assembler|rf-task-builder|rf-task-executor|rf-task-researcher|rf-team-lead)\.md$'
```

**Expected result:** `rm` exits 0 (T:1878-1879). `doctor` exits 0, `Agents installed` reads `45 agent(s) installed`, and it ends `✅ SuperClaude is healthy` (T:1880-1899). The last count is `0`: none of the nine retired agents remain (T:1943 "0 of 9").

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

**Expected result:** the forced install prints `No retired MCP registrations present.` and `No retired commands, skills or agents present.`, no `Saved` line (every file now equals the shipped one), exit 0, and `before=78 after=79; new:` with one line `~/.claude/settings.json.bak.<time>` (T:1900-1906). `update` prints `Retiring commands, skills and agents this release no longer ships...` and `No retired commands, skills or agents present.`, exit 0 (T:1907-1908; `update` skips the codegraph step and the MCP retire step by design, `main.py:356-447`; after it the saved copies total 80, derived as the 65 left at T:1942 plus the 15 the e2e run then deleted).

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

**Expected result:** the first count is `71` (13 commands + 1 rule + 1 output style + 37 agents + 19 templates) and the second is `5`; after the deletes only `~/.claude/settings.json.bak.<time>` files remain (4 of them: 2 from Steps 15 and 18, 1 from Step 23's install, 1 from its `update`). These numbers are derived from T:1268, 1336, 1503, 1529, 1531, 1643 and 1905-1942; the e2e run itself deleted only the commands, rules and output-styles copies (15, T:1910-1915) and then ran `doctor`, which stayed healthy (T:1916-1935), so the 71 / 5 / 4 figures are UNVERIFIED (not run: the e2e clean-up covered three of the five folders). `doctor` exits 0 and `✅ SuperClaude is healthy`. `counts` shows `commands/sc: 38`, `agents: 45`, `skills: 30`, `hooks: 21`, 15 core files (T:1936-1941) and, derived, `saved copies (*.bak.*) under ~/.claude: 4`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 25: `./update.sh` from a clone

`update.sh` runs `pipx install --force ./`, `superclaude install --force`, `make sync-dev` and `superclaude doctor`, and stops at the first failure (`set -euo pipefail`; the script is identical at the tag and at the anchor). `make sync-dev` writes a `.claude/` folder inside the clone, so run it on a copy, never in your working clone.

**Do:** (run this from inside your IronClaude clone; `git archive` only reads it)

```bash
H="$T/clone-update"; mkdir -p "$H/home" "$H/clone"
git archive "$A" | tar -x -C "$H/clone"
sc claude --version
sc bash -c "cd '$H/clone' && ./update.sh" 2>&1 | tee "$T/s4-update.txt" | grep -E 'installing superclaude|installed package|Installed|Syncing|Sync complete|Skills:|Agents:|Commands:|Hooks:|Templates:|✅|❌|checks failed|Removed|Kept'
echo "[exit=${PIPESTATUS[0]}]"
sc superclaude --version
counts
ls "$H/clone/.claude"
```

**Expected result:** exit 0 (T:3367). The output shows `installing superclaude from spec '<H>/clone'` and `installed package superclaude 6.1.0` (T:3079-3081), the install lines of Step 6 (`Installed 15 core framework files`, `38 commands`, `45 agents`, `30 skills`, `53 templates`), then `🔄 Syncing src/superclaude/ → .claude/ for local development...`, `✅ Sync complete.` with `Skills:    30 directories`, `Agents:    45 files`, `Commands:  38 files`, `Hooks:     20 files`, `Templates: 52 files` (T:3349-3355; the hook and template numbers are one less than the installer's 21 and 53 in the same run and why was not checked), then `doctor` with seven `✅` names and `✅ SuperClaude is healthy` (T:3356-3366; this `doctor` is not verbose). `--version` prints `SuperClaude, version 6.1.0`. `counts` is the Step 10 result: `38 / 45 / 30`, `hooks: 21`, 15 core files, `saved copies ... 1` (T:3371-3377). `ls` shows at least `agents commands hooks skills templates` (run 2 listed `agents cache commands hooks settings.json skills templates`, T:3378).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 26: Without `pipx`, `update.sh` stops at its first command (derived)

**Do:**

```bash
rm -f "$T/shims/pipx"; H="$T/clone-update"
sc bash -c "cd '$H/clone' && ./update.sh"; echo "[exit=$?]"
```

**Expected result:** (skip this step if `command -v pipx` printed `/usr/bin/pipx` or `/bin/pipx`: the restricted `PATH` would still find it) a `pipx: command not found` message and exit 127, because `pipx install --force ./` is the first command and `set -e` stops there (`update.sh:1-9`; `docs/getting-started/upgrading.md` says the same). UNVERIFIED (not run: no run of the e2e script removed `pipx`). This deletes only the link `pipx` inside `<T>/shims`, which this guide created. Put it back afterwards with `ln -s "$(command -v pipx)" "$T/shims/pipx"` if you want to run more steps.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 27: The 6.1.0 versus master differences you saw

**Do:** write down, from the steps above, the tag-versus-master facts you observed: Step 15 counts (`34 / 48 / 26 / 18 hooks / 12 core`), Step 10 counts (`38 / 45 / 30 / 21 hooks / 15 core`), the `Saved 5 changed core file(s)`, `Saved 37 changed agent(s)` and `Saved 19 changed template(s)` lines in Step 18 (no such lines are printed by the tag's installer), and the `Removed agent ...` lines in Step 18.

**Expected result:** all four match the table at the top of this guide. If the Step 15 counts match the Step 10 counts, you installed the anchor twice and the upgrade test does not mean anything.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 28: Your real home did not change

**Do:**

```bash
real_state > "$T/real-after.txt"; diff "$T/real-before.txt" "$T/real-after.txt" && echo REAL_HOME_UNCHANGED
```

**Expected result:** `REAL_HOME_UNCHANGED`. On a machine where other Claude sessions run, the first line (a hash of directory listings with timestamps) can change for reasons that are not this guide, for example a skill updated by another session. If it differs, run `ls -l --time-style=+%s ~/.claude/commands/sc ~/.claude/agents ~/.claude/skills ~/.local/bin` and read the file names before you decide. In the final run (3) the real home changed in one place, `~/.claude/skills/ccsession-tag/MODEL-TIERS.md`, a file that Clay edited by hand while the script ran (confirmed by Clay; in run 3 it was back to the bytes of the v6.0.0 and v6.1.0 copy), so the saved transcript ends `RESULT: RED` although every install step ended as designed (T:3385-3393; report gap row 29). In run 2 the one change was `~/.codegraph/telemetry-queue.jsonl`, which the codegraph servers of other sessions rewrite all day. Neither is a place the script writes. If `pipx list --short` changed, the guide leaked into your real `pipx`: report it.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

---

## Edge cases

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| Upgrade from 5.0.0 with an edited retired command `/sc:roadmap` (this is not a step of this guide) | the installer keeps `/sc:roadmap` and prints `Kept /sc:roadmap: ... Remove it yourself with `rm <path>``; `doctor` then exits **1** with `❌ Skills installed` and `Missing command-required skill(s): sc:roadmap-protocol` and `⚠️  1/7 checks failed`; after the printed `rm` commands, `doctor` exits 0. A kept retired agent (Step 21) does not do this; a kept command that names a removed skill does | T:2623, 2985-2997, 3004-3023; `doctor.py:331-367` | ☐ |
| A retired skill folder with an extra file of yours (5.0.0 path, not a step) | `Kept skill sc-tasklist-protocol: 1 path(s) in it were added or changed after IronClaude installed it (my-notes.txt). ... Remove it yourself with `rm -r <path>`` (a skill folder needs `rm -r`) | T:2645; `install_retired_files.py:140-151` | ☐ |
| `install` with no network or no working `claude` | everything before codegraph is installed, the retire steps still run, the command exits 1 | `main.py:241-296` (derived) | ☐ (UNVERIFIED: not run) |
| `install --force` when a changed file cannot be copied aside (folder not writable) | that file is left untouched, listed as failed, the command exits 1 | `CHANGELOG.md` [Unreleased] issue 676 (derived) | ☐ (UNVERIFIED: not run) |
| `install` exits 1 with `Claude CLI is unavailable` | the `claude` binary was replaced while the installer ran (its auto-updater does this); run the install again. The private copy from Step 1 prevents it | `c-e2e-run.sh:36-37` comment, `install_mcp.py:944`; seen by the orchestrator in an earlier run, not in run 2 | ☐ (UNVERIFIED) |
| `install --list` while `.bak.` template copies exist | the copies are not counted: `Templates: 53 available, 53 installed` with 19 saved template copies present | T:1503, 1844 | ☐ |

## Cleanup

The guide deletes only inside the folder it created. Check the path, then remove it:

```bash
echo "$T"        # must be /tmp/d01-guide.<random>
case "$T" in /tmp/d01-guide.*) rm -rf -- "$T";; *) echo "STOP: T is not the guide folder";; esac
unset -f sc counts real_state; unset T H HC A SRC RET
```

Nothing else was written outside `$T`: the throwaway homes, the `pipx` installs and the codegraph downloads all live under it.

## Overall result

☐ **PASS**: install, upgrade from 6.1.0 and `doctor` work as documented for the `master` anchor 51f0c9a1 (version metadata 6.1.0)
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** 51f0c9a1 (untagged, version metadata 6.1.0)
