<div align="center">

# 📦 SuperClaude Installation Guide

### **Transform Claude Code with commands, agents, skills, and MCP integrations**

<p align="center">
  <img src="https://img.shields.io/badge/version-6.5.0-blue?style=for-the-badge" alt="Version">
  <img src="https://img.shields.io/badge/Python-3.10+-green?style=for-the-badge" alt="Python">
  <img src="https://img.shields.io/badge/Platform-Linux%20|%20macOS%20|%20Windows-orange?style=for-the-badge" alt="Platform">
</p>

<p align="center">
  <a href="#-quick-installation">Quick Install</a> •
  <a href="#-requirements">Requirements</a> •
  <a href="#-installation-methods">Methods</a> •
  <a href="#-verification">Verify</a> •
  <a href="#-troubleshooting">Troubleshoot</a>
</p>

</div>

---

## ⚡ **Quick Installation**

<div align="center">

### **Choose Your Preferred Method**

| Method | Command | Platform | Best For |
|:------:|---------|:--------:|----------|
| **🐍 pipx** | `pipx install git+https://github.com/IronbellyOrg/IronClaude && superclaude install` | Linux/macOS | **✅ Recommended** - Isolated environment |
| **📦 pip** | `pip install git+https://github.com/IronbellyOrg/IronClaude && superclaude install` | Linux/macOS | Traditional Python setups |
| **🔧 Dev** | `git clone ... && uv venv && make install && uv run superclaude install` | Linux/macOS | Contributors & developers |

</div>

**Platforms.** `superclaude install` always installs codegraph (see
[codegraph](#codegraph)). Its automatic install supports Linux and macOS on x64
or arm64 only. On any other platform, including Windows, `superclaude install`
exits 1 unless a `codegraph` that prints `1.6.2` for `codegraph --version` is
already on `PATH` or in `~/.local/bin`. Most installed hooks are bash scripts.

> **IronClaude vs. the PyPI package.** IronClaude is a fork that still ships under the
> Python package name `superclaude`. The `superclaude` package on PyPI
> (`pipx install superclaude`) is the upstream SuperClaude Framework, not IronClaude: it
> does not include `HOW-WE-WORK.md` or this fork's commands. Install IronClaude from the
> repository (`https://github.com/IronbellyOrg/IronClaude`) as shown below. Installing
> from the repository URL needs read access to it.

### Global policy activation

`superclaude install` deploys IronClaude's core instructions, Bash inspection
batching policy, skills, agents, and hooks under `~/.claude/`. The policy is
therefore active in every project that loads normal user configuration—not only
inside the IronClaude repository.

Existing installations upgrade with:

```bash
pipx install --force git+https://github.com/IronbellyOrg/IronClaude
superclaude install --force
```

See [Upgrading](upgrading.md) for the full steps. Do not use `superclaude update`
for this: it refreshes the files but never installs codegraph or retires old MCP
registrations.

Both commands (and `./update.sh`, which runs `superclaude install --force`) also
remove the commands, skills and agents the release no longer ships, but only
copies IronClaude can prove it wrote (byte-identical to the file a release
shipped at the `v5.0.0`, `v6.0.0` or `v6.1.0` tag). Anything you edited or added is
kept, and the installer prints the reason and the command that removes it. A copy
installed from an untagged build between `v6.1.0` and `v6.4.0` stays when its bytes differ
from the tagged file, and you delete it by hand. Details: [Upgrading](upgrading.md#commands-skills-and-agents-a-release-no-longer-ships).

The refresh preserves unrelated user hook registrations, refreshes
framework-owned hooks by command identity, and makes SubagentStart policy
injection synchronous. Start a new Claude Code session after installing or
upgrading; an already-running session does not reload its initial instructions.
No hard Bash counter is installed—the policy is advisory and keeps mutations or
adaptive diagnostics as separate calls.

---

## 📋 **Requirements**

<div align="center">

<table>
<tr>
<td align="center" width="50%">

### ✅ **Required**

| Component | Version | Check Command |
|-----------|---------|---------------|
| **Python** | 3.10+ | `python3 --version` |
| **Git** | Any | `git --version` |
| **pipx** (recommended) or **pip** | Latest | `pipx --version` |
| **Claude Code CLI** (`claude` on `PATH`) | Latest | `claude --version` |
| **Network access to GitHub** | - | Needed to install from the repository and to download codegraph |
| **Disk Space** | 50MB | `df -h` |

`superclaude install` exits 1 when `claude --version` fails: the codegraph
phase does not start without it.

</td>
<td align="center" width="50%">

### 💡 **Optional**

| Component | Purpose | Check Command |
|-----------|---------|---------------|
| **Node.js** | MCP servers that run through `npx` (18 or newer; Auggie needs 20 or newer) | `node --version` |
| **RAM** | Performance | 1GB recommended |

</td>
</tr>
</table>

</div>

<details>
<summary><b>🔍 Quick System Check</b></summary>

```bash
# Run this to check all requirements at once
python3 --version && echo "✅ Python OK" || echo "❌ Python missing"
git --version && echo "✅ Git OK" || echo "❌ Git missing"
pipx --version && echo "✅ pipx OK" || echo "⚠️ pipx missing (pip works too)"
claude --version && echo "✅ Claude Code OK" || echo "❌ Claude Code missing"
node --version 2>/dev/null && echo "✅ Node.js OK (optional)" || echo "⚠️ Node.js missing (optional)"
```

</details>

---

## 🚀 **Installation Methods**

<div align="center">

### **Detailed Installation Instructions**

</div>

### **Method 1: pipx (Recommended)**

<table>
<tr>
<td width="60%">

```bash
# Install pipx if not present. On systems that block pip installs
# (PEP 668 "externally-managed-environment"), use uv or the distro package
# instead of `python3 -m pip install --user pipx`:
uv tool install pipx          # or: sudo apt install pipx / brew install pipx
pipx ensurepath

# Install IronClaude from the fork (the PyPI "superclaude" package is upstream)
pipx install git+https://github.com/IronbellyOrg/IronClaude

# Run the installer
superclaude install
```

</td>
<td width="40%">

**✅ Advantages:**

- Isolated environment
- No dependency conflicts
- Clean uninstall
- Automatic PATH setup

**📍 Best for:**

- Linux/macOS users
- Clean system installs
- Multiple Python projects

</td>
</tr>
</table>

### **Method 2: pip (Traditional)**

<table>
<tr>
<td width="60%">

```bash
# Standard installation (from the fork, not PyPI).
# On PEP 668 systems ("externally-managed-environment") these pip commands
# fail outside a virtual environment: use Method 1 (pipx) instead, installing
# pipx with `uv tool install pipx` or the distro pipx package.
pip install git+https://github.com/IronbellyOrg/IronClaude

# Or user installation
pip install --user git+https://github.com/IronbellyOrg/IronClaude

# Run the installer
superclaude install
```

</td>
<td width="40%">

**✅ Advantages:**

- Familiar to Python users
- Direct installation

**📍 Best for:**

- Virtual environments
- Quick setup

**⚠️ Platforms:** Linux and macOS (x64 or arm64); see the platform note under Quick Installation.

</td>
</tr>
</table>

### **Method 3: Development Installation**

<table>
<tr>
<td width="60%">

```bash
# Clone repository
git clone https://github.com/IronbellyOrg/IronClaude
cd IronClaude

# Install uv if not present
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create the virtual environment that `make install` installs into
# (`make install` runs `uv pip install -e ".[dev]"`, which needs an environment)
uv venv

# Install in development mode (editable package + dev dependencies)
make install

# Copy commands, agents, skills, hooks and core files into ~/.claude/
uv run superclaude install

# Verify installation
make verify
```

From a source checkout, `superclaude` lives in `.venv`. Prefix it with `uv run`
(for example `uv run superclaude doctor`) or activate the environment with
`source .venv/bin/activate`.

</td>
<td width="40%">

**✅ Advantages:**

- Latest features
- Contribute to project
- Full source access
- Fast installation (uv)

**📍 Best for:**

- Contributors
- Custom modifications
- Testing new features

</td>
</tr>
</table>

---

## 🎛️ **Installation Options**

<div align="center">

### **Customize Your Installation**

| Option | Command | Description |
|--------|---------|-------------|
| `--target <dir>` | `superclaude install --target <dir>` | Where to install commands (default: `~/.claude/commands/sc`); the retire step cleans this folder. With `--list`, only the command count reads this folder; the other four counts read `~/.claude` |
| `--force` | `superclaude install --force` | Overwrite existing files |
| `--list` | `superclaude install --list` | List available and installed components |

</div>

---

## ✅ **Verification**

<div align="center">

### **Confirm Successful Installation**

</div>

### **Step 1: Check Installation**

```bash
# Verify the installed version (prints: SuperClaude, version 6.5.0)
superclaude --version

# List what is installed (read-only)
superclaude install --list

# Run the health check with details
superclaude doctor --verbose
```

Check that:

- `superclaude install --list` shows a `codegraph MCP` block whose
  `User registration:` line reads `matches` and whose last line reads
  `Ready for Serena retirement: yes`.
- `superclaude doctor --verbose` ends with `✅ SuperClaude is healthy` and prints
  no `no codegraph registration` line.

Use `--verbose`: plain `superclaude doctor` passes even when codegraph is not
registered, and only the verbose output shows that line.

### **Step 2: Test in Claude Code**

```bash
# Open Claude Code and try these commands:
/sc:brainstorm "test project"     # Should trigger discovery questions
/sc:analyze README.md              # Should provide structured analysis
@agent-security-engineer "review code"  # Should activate security specialist
```

### **Step 3: What's Installed**

<div align="center">

| Contents | Location |
|----------|----------|
| Core files, including the routing guide `HOW-WE-WORK.md` | `~/.claude/` |
| Slash commands | `~/.claude/commands/sc/` |
| Agents | `~/.claude/agents/` |
| Skills | `~/.claude/skills/` |
| Hooks | `~/.claude/hooks/` |
| Document and workflow templates | `~/.claude/templates/` |
| Rules (read on demand, excluded from auto-loading) | `~/.claude/rules/` |
| Output styles | `~/.claude/output-styles/` |
| Hook registrations and settings defaults (only keys you have not set), merged into your settings; a backup `settings.json.bak.<timestamp>` is written first | `~/.claude/settings.json` |
| IronClaude plugin catalog (pinned third-party plugins such as Ponytail; rewritten on every run) | `~/.claude/ironclaude-marketplace/` |
| ccsession launchers (links into the `ccsession-tag` skill) | `~/.local/bin/ccsession`, `~/.local/bin/ccsession-orca` |
| ccsession settings file (created from the example only when missing) | `~/.claude/ccsession.env` |
| codegraph 1.6.2 (downloaded, SHA-256 verified) | `~/.codegraph/`, link `~/.local/bin/codegraph` |
| codegraph user-scope MCP registration | the `codegraph` entry under `mcpServers` in `~/.claude.json` |

</div>

**How much is installed.** The counts below come from real installs on a clean home folder: the `v6.1.0` and `v6.4.0` columns from the run of 15 December 2026 (the record is `docs/testing/v6.4.0/c-e2e-transcript.txt`) and the `v6.4.1` column from the run of 16 December 2026 (the record is `docs/testing/v6.4.1/c-e2e-transcript.txt`). They differ between the tags: `superclaude --version` prints `SuperClaude, version 6.1.0`, `SuperClaude, version 6.4.0` and `SuperClaude, version 6.4.1` respectively.

| Installed by `superclaude install` | tag `v6.1.0` | tag `v6.4.0` | tag `v6.4.1` |
|---|---|---|---|
| Core files in `~/.claude/` | 12 | 15 | 15 |
| Slash commands | 34 | 41 | 42 |
| Agents | 48 | 45 | 45 |
| Skills | 26 | 33 | 33 |
| Hook scripts copied | 18 | 21 | 21 |
| Template files | 53 | 53 | 53 |
| Rules | 21 | 21 | 21 |
| Output styles | 1 | 2 | 2 |

6.5.0 adds two slash commands (`/sc:iteration-plan` and `/sc:iteration-clickup`) and two skills (`sc-iteration-plan-protocol` and `sc-iteration-clickup-protocol`), adds one agent (`iterplan-worker`) and removes two (`issue-judge-t1` and `issue-judge-t3`). From the files in the source at the release-prep commit that gives 44 slash commands, 44 agents and 35 skills for 6.5.0. No install was run on a `v6.5.0` build before the tag, so there is no 6.5.0 column in the table: the counts of core files, hook scripts, templates, rules and output styles for 6.5.0 are UNVERIFIED until release testing's install rows run on that commit. 6.4.1 adds one slash command, `/sc:handoff`, and nothing else to this list. 6.4.0 adds the core files `ISSUE-TIERS.md`, `ISSUE-STANDARD.md` and `ISSUE-FULL.md`, the seven commands `/sc:closeout`, `/sc:coordinator`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:spec-panel-stoprule` and `/sc:worktrees`, seven skills and the output style file `pragmatic-helper.md`. It drops nine agents (see [Upgrading](upgrading.md#commands-skills-and-agents-a-release-no-longer-ships)) and adds six.

**Conversation retention.** Claude Code deletes a saved conversation whose file
is older than `cleanupPeriodDays` days (30 by default) and exempts no named
session. `superclaude install` raises `cleanupPeriodDays` to 90 in
`~/.claude/settings.json` when the key is absent or lower, so a machine with no
value goes from 30 to 90 days (releases before 6.1.0 used 365). A larger value
you set (365, for example) is never lowered, a settings file that is not valid
JSON is left untouched, and the file is copied to `settings.json.bak.<UTC time>`
first. A value set by managed settings (on Linux,
`/etc/claude-code/managed-settings.d/*.json`) wins over your file: the installer
then writes nothing and prints one warning line that names the managed file.
While the value in force is below 90, `ccsession --list` and `ccsession --here`
print one warning line on standard error. How long sessions an agent saved are
kept is ccsession's own pruning (`ccsession --prune`), not this setting.

**Startup size settings.** `superclaude install` adds `skillListingBudgetFraction`
(`0.006`, which caps the skill listing at 0.6% of the context window instead of
the default 1%) and `enableArtifact` (`false`, which turns off Claude Code's
Artifact tool) to `~/.claude/settings.json` only when the key is absent, never
changes a value you already set, and if you want the old behaviour for either one
you set your own value for that key.

`superclaude install` also installs the default Claude Code plugins listed in
its settings defaults (including `frontend-design` and `ponytail`) with
`claude plugin install <plugin> --scope user`, skipping any that are off in
`enabledPlugins`. This step downloads over the network within a shared 30-second
budget (with the Orca skills step); a plugin that fails or runs out of time is
reported by name, and the step never makes `superclaude install` fail. Rerun
`superclaude install` to retry. When the Orca CLI is installed, the same step
asks it to install its own skills (`computer-use`, `orca-cli`, `orchestration`).

**skill-creator.** `skill-creator@claude-plugins-official` is Anthropic's plugin
for building and testing skills. To opt out, set
`"skill-creator@claude-plugins-official": false` under `enabledPlugins` in
`~/.claude/settings.json`. No skill or command under `src/superclaude/` or
`plugins/` in the IronClaude repository is named `skill-creator` (checked on
2026-12-24; other people's plugins were not checked). The plugin puts its
evaluation folders beside the skill it tests, as `<skill-name>-workspace/`. Only
the IronClaude repository has a guard, and it refuses Claude Code's file writes
only into `.claude/skills/<skill-name>-workspace/`, pointing them to
`.dev/eval-workspaces/`; in other projects the folders stay beside the skill.

**Playwright (off by default).** The `playwright@claude-plugins-official`
plugin is off by default, because its browser server takes about 120 MB in
every session. The defaults set it to `false`, and on a machine where earlier
defaults had turned it on, `superclaude install` turns it off once and records
that in `~/.claude/.superclaude-playwright-off`. If you turn it on again
afterwards, it stays on. To turn it on for one project, run this from that
project's folder, then start a new session there:

```bash
claude plugin install playwright@claude-plugins-official --scope local
```

`--scope local` writes `"playwright@claude-plugins-official": true` to the
project's `.claude/settings.local.json`, which applies only to you and only in
that project, and wins over the `false` in your user settings. Keep that file
out of version control. The command downloads the plugin when it is missing and
works when the plugin is already downloaded. `--scope project` would instead
write the committed `.claude/settings.json` and turn the plugin on for everyone
who clones the repository, and a project-scope plugin's server also waits for
each person's trust and server approval, so use it only when the whole team
wants the plugin. To turn it off again for that project, run
`claude plugin uninstall playwright@claude-plugins-official --scope local`.

On Linux without Google Chrome (`/opt/google/chrome/chrome`), the plugin's
server cannot start a browser. So `superclaude install` sets
`PLAYWRIGHT_MCP_BROWSER=chromium` and `PLAYWRIGHT_MCP_EXECUTABLE_PATH` (the
newest complete Chromium in Playwright's browser folder) under `env` in
`~/.claude/settings.json`, even while the plugin is off, so turning it on works
at once. When no Chromium is installed it first runs
`npx -y playwright@1.66.1 install chromium --no-shell` within the same 30-second
budget. A browser you set yourself in settings `env` is kept. macOS and other
systems are left alone.

**Understand-Anything is no longer installed by default.** IronClaude no longer
switches this plugin on or installs it. Its pinned entry,
`understand-anything@ironclaude` (Understand-Anything v2.10.6 from
`Lum1104/Understand-Anything` at commit
`526d0b2a29bb4d63855e4f11e1bb2d9f6d219370`), stays in IronClaude's catalog, the
same `ironclaude` marketplace as Ponytail (below), so you can switch it on by
hand: set `"understand-anything@ironclaude": true` under `enabledPlugins` in
`~/.claude/settings.json` and run `superclaude install`. The plugin is then
installed at the pinned commit, and a copy installed at another commit is updated
to it. An entry your settings already hold, `true` or `false`, is left as it is.
At that commit the plugin, once it is on, registers three hooks. Two of them act only in a project whose own
`.understand-anything/config.json` (or `.ua/config.json`) has `autoUpdate` set to
`true`: they then tell Claude to refresh that project's knowledge graph without
asking. The third asks GitHub, normally once a day, whether a newer release
exists; it sends no project data, keeps the answer in
`~/.understand-anything/update-check.json`, and does nothing when
`UA_NO_UPDATE_CHECK`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` or `CI` is set
to a true value. Its notice about a newer release is written for the unpinned
copy: the pinned copy moves only when an IronClaude release moves the pin.

**Removing a copy of Understand-Anything.** Versions of IronClaude before this
one installed the unpinned `understand-anything@understand-anything` from the
`Lum1104/Understand-Anything` marketplace. The installer leaves that copy as it
is, because it cannot tell whether it or you added it, and it no longer adds the
pinned `understand-anything@ironclaude` beside it. While both copies are on and
the pinned copy is installed at its pinned commit, every run that finds the
`claude` program prints a line that names the command below. To remove the
unpinned copy, run:

```bash
claude plugin marketplace remove understand-anything
```

This removes the `understand-anything` marketplace, uninstalls
`understand-anything@understand-anything`, removes its `enabledPlugins` entry and
deletes the options and data Claude Code saved for it, where it can. It does not
touch what the plugin wrote elsewhere: the update-check file
`~/.understand-anything/update-check.json`, and any `.understand-anything` folder
in your projects. Later installs do not add the old copy back. If both copies are
switched on and you want to keep the pinned one, run the command only after the
installer has printed that line, so that the pinned copy is in place first;
otherwise you can run it at any time.

To remove the pinned copy, run:

```bash
claude plugin uninstall understand-anything@ironclaude
```

Then set `"understand-anything@ironclaude"` under `enabledPlugins` in
`~/.claude/settings.json` to `false`, or delete the key, so that the next install
does not put the plugin back.

**TypeSafe.** `typesafe@ironclaude` is the TypeSafe Jev agent skill v0.6.2 from
`typesafe-ai/skills`, pinned to commit `302eea662c54bca6730873fe245bec1d69ebc23d`
and installed through the same `ironclaude` marketplace as Ponytail (below). It
is skill text only: no hooks and no code, and the installer ships no API key.
The skill asks you before any live request to the TypeSafe API, and that request
would use your own `TYPESAFE_API_KEY`. To opt out, set
`"typesafe@ironclaude": false` under `enabledPlugins` in `~/.claude/settings.json`.

`superclaude` has its own, separate route to TypeSafe that does not ask first: when
`JEV_API_URL` and `JEV_API_KEY` are set, a typed `/sc:troubleshoot` can send its
description through the company gateway, using a hook the installer registers,
unless a flag or a check stops it. See
[`superclaude preflight`](../user-guide/cli-groups.md#superclaude-preflight) for what
is sent and how to turn it off.

**Ponytail.** `ponytail@ironclaude` is Ponytail v5.4.0 from
`DietrichGebert/ponytail`, pinned to commit
`4b36f09c2754e7663f93afe1ee8b79b684e59356`. It adds the `ponytail-*` skills and
the `/ponytail` command. It stays installed and enabled, but a new session
starts with Ponytail off: the installer sets `PONYTAIL_DEFAULT_MODE` to `off`
under `env` in `~/.claude/settings.json` unless you already set it. You turn
Ponytail on by hand with `/ponytail lite`, as described below. The behaviour
below is that of v5.4.0.

Ponytail's hooks run with your permissions, so IronClaude installs it only at
the pinned commit, through its own marketplace named `ironclaude`. Every
`superclaude install` and `superclaude update` writes the catalog
`~/.claude/ironclaude-marketplace/.claude-plugin/marketplace.json` from the
`ironclaudeMarketplace` entry of the package's settings defaults, adds it with
`claude plugin marketplace add`, and installs the plugin, which Claude Code checks
out at the catalog's `sha`. Do not edit the catalog: the next run rewrites it.
An upstream change reaches you only when an IronClaude release moves the pin;
the next run then rewrites the catalog, runs `claude plugin marketplace update
ironclaude` and updates the installed plugin to the new commit. If a marketplace
named `ironclaude` is already registered from any other source, the installer
uses none of its plugins and leaves it alone; the warning names the
`claude plugin marketplace add ~/.claude/ironclaude-marketplace` command that
points the name at IronClaude's catalog. When a marketplace add or update fails,
the plugins from that marketplace are skipped in that run and reported by name.

To move the pin (maintainers): review the upstream changes, then set `ref` to the
new tag and `sha` to its full 40-character commit (`git ls-remote
https://github.com/DietrichGebert/ponytail refs/tags/<tag>`) under
`ironclaudeMarketplace` in `src/superclaude/cli/user_settings_defaults.json`,
set `PONYTAIL_SHA` in `tests/cli/test_install_user_setup.py` to the same commit,
and recheck the behaviour described below against the new version.

To run a newer Ponytail than the pin, install it yourself: set
`"ponytail@ironclaude": false` under `enabledPlugins`, then run `claude plugin
marketplace add DietrichGebert/ponytail` and `claude plugin install
ponytail@ponytail --scope user`. That copy is not pinned and follows upstream.

**Moving from the unpinned `ponytail@ponytail`.** IronClaude master from #358
(commit `9b9497e6`) until this fix installed the unpinned `ponytail@ponytail`
from the `DietrichGebert/ponytail` marketplace, at whatever commit upstream had
then. On such a workspace, or one where you installed `ponytail@ponytail`
yourself, the next `superclaude install` or `superclaude update` adds the pinned
`ponytail@ironclaude` beside it, so both are enabled (unless you had opted out,
see below). The installer leaves
`ponytail@ponytail` alone: the entries it wrote look exactly like the ones
`claude plugin marketplace add DietrichGebert/ponytail` writes, so it cannot
tell whether it or you added them. To keep only the pinned copy, run:

```bash
claude plugin marketplace remove ponytail
```

This removes the `ponytail` marketplace, uninstalls `ponytail@ponytail`, removes
its `enabledPlugins` entry and deletes its saved options and data; set Ponytail's
options (such as `ledger`) again on `ponytail@ironclaude` if you had changed
them. Later installs do not add `ponytail@ponytail` back. To keep upstream
Ponytail instead, set `"ponytail@ironclaude": false`.

With the default `off`, a startup, resume or clear session start writes no mode
flag and sends Claude no Ponytail rules, no codebase map and no statusline note,
and a subagent start sends no rules either. After you turn Ponytail on, a
compact in the same project directory sends the rules again, because it re-runs
the session-start hook at the level you set by hand. When the mode is `lite`,
whether you turned it on or your settings default it, every session start:

- injects Ponytail's rules at the lite level ("Build what was asked. Name the
  smaller option in one line and let the user pick."). The rules include the
  rest of Ponytail's guidance too, for example ending each reply with one or two
  lines on what was skipped and any risk;
- appends a short map of the codebase (set `PONYTAIL_MAP=0` to turn the map off);
- records the mode in `~/.claude/.ponytail-active`.

While the mode is on, every subagent gets the same rules. `PONYTAIL_SUBAGENT_MATCHER`, a
case-insensitive regular expression on the agent type, limits which subagents
get them; it is best-effort and injects anyway when the expression is invalid.

If the mode is on and your user settings have no `statusLine`, the first session on the workspace
gets a one-time note asking Claude to offer to set up Ponytail's statusline
badge. Ponytail copies `ponytail-statusline.sh` into `~/.claude` and writes
`~/.claude/.ponytail-statusline-nudged`, so the note is not repeated. The first
session can be an unattended Orca worker or a headless `claude -p` run: a worker
sees the note in its context and may mention the offer in its reply; the note
itself changes no settings. The installer never sets `statusLine`; to skip the note, set your own `statusLine`
or create that file before the first session.

Ponytail's band module runs in every mode: it draws a band above the prompt,
runs `git grep` over the repo at session start, watches every Edit and Write,
and after every turn writes a ledger row to
`$XDG_CONFIG_HOME/ponytail/band/<project>.csv` (or
`~/.config/ponytail/band/<project>.csv` when `XDG_CONFIG_HOME` is unset). The
ledger stays local unless you set Ponytail's webhook option. `/ponytail band off`
hides the band; the `git grep`, the Edit/Write watch and the ledger keep
running. The ledger is on by default: set Ponytail's `ledger` option to `false`
to stop it (in `/config` it is the row titled "Task board"; the value is saved
under `pluginConfigs` in your settings).

To turn Ponytail on for the rest of the session, type `/ponytail lite`,
`/ponytail full` or `/ponytail ultra`; `/ponytail off`, and a message that is
exactly "stop ponytail" or "normal mode", turn it off again. The level is stored
per project directory, so each worktree has its own, and any new session,
`/clear` or resume in that directory sets it back to the default. Bare
`/ponytail` reports the level when Ponytail is on, and switches it on at the
default level when it is off (`full` when the default is `off`). To change the
default, set `PONYTAIL_DEFAULT_MODE` under `env` in `~/.claude/settings.json` to
`off`, `lite`, `full` or `ultra`. The variable overrides Ponytail's own
`/ponytail default <mode>`, which prints "PONYTAIL DEFAULT SET" but has no
effect while the variable is set.

The default and the plugin are two separate switches. `PONYTAIL_DEFAULT_MODE`
only sets the level a new session starts in: with `off` the plugin stays
installed and enabled, so its `ponytail-*` skills and the `/ponytail` command
keep working, and IronClaude's change to this default does not touch the band
and ledger described above. Setting `"ponytail@ironclaude": false` (next
paragraph) turns off the whole plugin instead.

**Existing workspaces.** The installer adds `PONYTAIL_DEFAULT_MODE` only when it
is missing, so a workspace that already has `lite` (written by an earlier
IronClaude release, or set by you) keeps `lite`, and so does any other value you
set; later installs do not change it. To move such a workspace to the new
default, first copy `~/.claude/settings.json` to a backup, then set
`PONYTAIL_DEFAULT_MODE` to `off` under `env`. Nothing does this for you.

To opt out, set `"ponytail@ironclaude": false` under `enabledPlugins` in
`~/.claude/settings.json`. Do not delete the key: the next install adds it back
as `true`. Do not only run `claude plugin uninstall` either: the next
`superclaude install` reinstalls Ponytail whenever `enabledPlugins` does not hold
`false` for it. A project `.claude/settings.json` that enables it wins over your
user value; to opt out of such a project, set `"ponytail@ironclaude": false` in
that project's `.claude/settings.local.json`.

If you opted out before the pin with `"ponytail@ponytail": false` (the earlier
instructions), that choice carries over: when `ponytail@ironclaude` is missing
from your user settings, the installer adds it as `false`, not `true`, and leaves
`ponytail@ponytail` as it is. A value you already set for `ponytail@ironclaude`
always wins.

The installer installs Ponytail only into `$HOME/.claude` (see the note below).
A session started with `CLAUDE_CONFIG_DIR` set reads its plugins from that
profile, so it does not load Ponytail unless you install it there yourself.
When Ponytail does run, it writes its own state files (for example
`.ponytail-active`) under `CLAUDE_CONFIG_DIR` if that variable is set, else under
`~/.claude`. Its hooks need `node` on your PATH; IronClaude's own SubagentStart hook already
needs it. Existing workspaces get Ponytail only after the IronClaude package
itself is upgraded: upgrade the package the way you installed it (for a
checkout, `git pull` before `./update.sh`, because `update.sh` reinstalls from
the local checkout), then run `superclaude update` or `superclaude install`.

On a workspace where Orca's skill install uses the shared 30 s network budget on
every run, the installer may not reach the Ponytail install. Such a workspace
gets Ponytail on a later run that leaves budget, or through Claude Code's own
background install of enabled plugins (UNVERIFIED). Every marketplace is added
before any plugin is installed, so the extra Ponytail download can also push
the other default plugins past the budget on a fresh workspace; they are
reported by name and installed on a later run.

> **`CLAUDE_CONFIG_DIR`.** The installer always writes its files under
> `$HOME/.claude/`, and it runs its `claude plugin` commands against
> `$HOME/.claude/` too, so a Claude Code profile kept in `CLAUDE_CONFIG_DIR`
> does not get the default plugins. MCP registrations are the exception: if
> you set `CLAUDE_CONFIG_DIR`, the installer reads `.claude.json` from it, and
> the `claude mcp` commands that register codegraph act on that profile. An
> empty `CLAUDE_CONFIG_DIR` makes that lookup fail, so the codegraph phase stops
> and `superclaude install` exits 1.

## Settings the installer fills in

`superclaude install` and `superclaude update` merge the defaults below into `~/.claude/settings.json`. A key is added only when it is absent: a value you already set is never changed. Inside `env`, `enabledPlugins`, `extraKnownMarketplaces` and `modelSettings`, each name is checked on its own. A run that changes the file first copies it to `settings.json.bak.<UTC time>`. On a clean home folder the installer adds 27 entries (the 10 top-level keys, 3 `env` names, 5 `modelSettings` models, 8 plugins and 1 marketplace below). The source of this list is `src/superclaude/cli/user_settings_defaults.json`. This page does not explain what each Claude Code setting does; Claude Code's own documentation does.

| Key | Value the installer adds | Notes |
|---|---|---|
| `outputStyle` | `Pragmatic` | The output style the installer copies to `~/.claude/output-styles/`. It also copies `pragmatic-helper.md`, the short version that subagents get. |
| `model` | `opus[1m]` | |
| `effortLevel` | `high` | |
| `alwaysThinkingEnabled` | `true` | |
| `verbose` | `false` | |
| `teammateMode` | `auto` | |
| `agentPushNotifEnabled` | `true` | |
| `skipDangerousModePermissionPrompt` | `true` | Switches off the safety question for the mode that skips permission prompts. Set it to `false` to get the question back, unless another settings file sets it to `true`. Deleting it does not work: the next run adds it again. |
| `skillListingBudgetFraction` | `0.006` | See "Startup size settings" above |
| `enableArtifact` | `false` | See "Startup size settings" above |
| `env.CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` | `1` | |
| `env.CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION` | `5000` | |
| `env.PONYTAIL_DEFAULT_MODE` | `off` | See the Ponytail paragraph above |
| `modelSettings.gpt-6.3-astra`, `.gpt-6-astra`, `.gpt-6.1-sol`, `.gpt-6-sol`, `.gpt-5.6-sol` | `{"effortLevel": "xhigh"}` for each model | |
| `enabledPlugins.frontend-design@claude-plugins-official` | `true` | |
| `enabledPlugins.playwright@claude-plugins-official` | `false` | Off by default; see the Playwright paragraph above |
| `enabledPlugins.notion@claude-plugins-official` | `true` | |
| `enabledPlugins.dropbox@claude-plugins-official` | `true` | |
| `enabledPlugins.google-cloud-storage@claude-plugins-official` | `true` | |
| `enabledPlugins.skill-creator@claude-plugins-official` | `true` | See the skill-creator paragraph above |
| `enabledPlugins.ponytail@ironclaude` | `true` | Pinned; see the Ponytail paragraph above |
| `enabledPlugins.typesafe@ironclaude` | `true` | Pinned; see the TypeSafe paragraph above |
| `extraKnownMarketplaces.claude-plugins-official` | GitHub repository `anthropics/claude-plugins-official` | |

Two things work differently. The `ironclaude` marketplace (the pins for Ponytail and TypeSafe, and the pin for Understand-Anything, which is not switched on by default) is not copied into your settings: the installer writes it to `~/.claude/ironclaude-marketplace/` and registers it with `claude plugin marketplace add`. And on a machine whose settings already had the Playwright plugin turned on, the installer turns it off once and records that in `~/.claude/.superclaude-playwright-off`; it does not touch it again.

To keep your own value for any key above, set it in `~/.claude/settings.json`: the installer never changes a key that is present, but it adds a key you deleted back on the next run. `skillListingBudgetFraction` and `enableArtifact` are new in 6.4.0, as is `typesafe@ironclaude`; on a home folder that held a genuine `v6.1.0` install, the 6.4.0 install added exactly those three entries and turned Playwright off (`docs/testing/v6.4.0/c-e2e-transcript.txt`, line 1565).

---

## codegraph

codegraph is a code-graph MCP server (symbols, callers, impact, file outlines).
Installing it is a required phase of every `superclaude install`, with or
without `--force`:

- It reuses a `codegraph` that prints `1.6.2` (on `PATH` or in `~/.local/bin`);
  otherwise it downloads the pinned v1.6.2 release for your platform from
  GitHub, checks its SHA-256 and extracts it under `~/.codegraph/`.
- It registers codegraph as a user-scope MCP server in `~/.claude.json`.
- It needs the `claude` CLI and, for the download, network access. If the
  phase fails, everything else is still installed, the failed stage is
  printed and `superclaude install` exits 1. Fix the cause and run it again.
- A cleanup step then runs. It removes old `serena` user registrations that only
  IronClaude wrote and, once codegraph is ready, other uncustomised Serena
  launchers (any name except `serena-local`). It also removes a
  `codebase-memory-mcp` registration of a known shape, even one you added by hand
  ([the rule](../user-guide/mcp-installation.md#what-superclaude-install-does-with-mcp)).
  It prints `<name>: kept: <reason>` for a `serena` or `codebase-memory-mcp`
  entry it keeps; see [Upgrading](upgrading.md#what-stays-on-purpose) for the
  removal commands.

Restart Claude Code afterwards: MCP servers load at session start. For the
failure table, indexing, removal and the Serena cleanup, see the
[MCP Installation Guide](../user-guide/mcp-installation.md).

---

## 🛠️ **Management**

<div align="center">

<table>
<tr>
<th>📦 Update</th>
<th>🗑️ Uninstall</th>
</tr>
<tr>
<td>

```bash
# Update to latest (pipx). --force reinstalls from the repository:
# `pipx upgrade` skips the reinstall while the version number is unchanged
pipx install --force git+https://github.com/IronbellyOrg/IronClaude
superclaude install --force

# Update to latest (pip). --force-reinstall for the same reason
pip install --force-reinstall git+https://github.com/IronbellyOrg/IronClaude
superclaude install --force
```

</td>
<td>

```bash
# Uninstall package (pipx)
pipx uninstall superclaude

# Uninstall package (pip)
pip uninstall superclaude
```

</td>
</tr>
</table>

</div>

There is no `superclaude uninstall` command. Uninstalling the package removes only the Python package and the `superclaude` command. Everything `superclaude install` copied into your home folder stays where it is:

- core files such as `~/.claude/CLAUDE.md`, `~/.claude/RULES.md` and `~/.claude/HOW-WE-WORK.md`
- `~/.claude/commands/sc/`, `~/.claude/agents/`, `~/.claude/skills/`, `~/.claude/hooks/` and `~/.claude/templates/`
- `~/.claude/rules/` and `~/.claude/output-styles/`
- the `~/.local/bin/ccsession` and `~/.local/bin/ccsession-orca` links and `~/.claude/ccsession.env`
- the hook entries and settings defaults merged into `~/.claude/settings.json` (a backup named `settings.json.bak.<timestamp>` is written before the hook merge)
- codegraph: its user-scope registration and the files `superclaude install --list` prints as owned (under `~/.codegraph/`, plus the `~/.local/bin/codegraph` link)

Remove those by hand if you want them gone. Run `superclaude install --list` before uninstalling to see which core files, commands, agents, skills and templates are installed, and which codegraph paths are owned. To remove codegraph, run:

```bash
claude mcp remove codegraph --scope user
```

then delete the owned paths `superclaude install --list` printed; see [Removing codegraph](../user-guide/mcp-installation.md#removing-codegraph).

A plain `superclaude install` keeps framework files you already have and names each kept command, rule, output-style, core, agent and template file that differs from this version (it still runs the codegraph phase and the cleanup steps); run `superclaude install --force` to refresh them, for example to get the new `~/.claude/CLAUDE.md` and the latest `~/.claude/HOW-WE-WORK.md`. Unlike `superclaude update`, it also installs codegraph and retires old MCP registrations.

> **Warning:** `superclaude install --force` overwrites every file it ships, the same files `superclaude update` overwrites. When a command, rule, output-style, core, agent or template file differs from the shipped one, the installer first saves a copy next to it as `<name>.bak.<UTC time>`. Skill folders (replaced whole) and hook scripts get no copy (see [Saved copies](upgrading.md#saved-copies-of-changed-files)). The `v6.1.0` tag saves copies of commands, rules and output styles only; the saving of core, agent and template files is new in 6.4.0. Copy any file you changed or added inside a skill folder, and any hook script you changed, to a place outside `~/.claude/skills/` before you run either command (for example `cp ~/.claude/skills/<skill-name>/<file> ~/<file>.mine`), then re-apply your changes after the upgrade. After refreshing the files it also runs the codegraph phase and the cleanup steps; if the codegraph phase fails, the command exits 1 even though the files were already refreshed. Fix the cause and run it again.

---

## 🔧 **Troubleshooting**

<details>
<summary><b>❌ PEP 668 Error (Python Package Management)</b></summary>

This error occurs on systems with externally managed Python environments.

**Solutions (in order of preference):**

```bash
# Option 1: Use pipx (Recommended)
pipx install git+https://github.com/IronbellyOrg/IronClaude

# Option 2: User installation
pip install --user git+https://github.com/IronbellyOrg/IronClaude

# Option 3: Virtual environment
python3 -m venv superclaude-env
source superclaude-env/bin/activate  # Linux/macOS
# or
superclaude-env\Scripts\activate  # Windows
pip install git+https://github.com/IronbellyOrg/IronClaude

# Option 4: Force (use with caution)
pip install --break-system-packages git+https://github.com/IronbellyOrg/IronClaude
```

</details>

<details>
<summary><b>❌ Command Not Found</b></summary>

If the `superclaude` command is not found after installation:

```bash
# Check if package is installed
python3 -m pip show superclaude

# Run the installer
superclaude install

# Add to PATH (if using --user)
export PATH="$HOME/.local/bin:$PATH"
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc  # Linux
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc   # macOS
```

</details>

<details>
<summary><b>❌ Claude Code Not Found</b></summary>

If Claude Code is not installed or not in PATH:

1. Download from [https://claude.ai/code](https://claude.ai/code)
2. Install following platform instructions
3. Verify with: `claude --version`
4. Restart terminal after installation

</details>

<details>
<summary><b>❌ Permission Denied</b></summary>

For permission errors during installation:

```bash
# Use user installation
pip install --user git+https://github.com/IronbellyOrg/IronClaude

# Or use sudo (not recommended)
sudo pip install git+https://github.com/IronbellyOrg/IronClaude

# Better: use pipx
pipx install git+https://github.com/IronbellyOrg/IronClaude
```

</details>

<details>
<summary><b>❌ Missing Python or pip</b></summary>

**Linux (Ubuntu/Debian):**

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

**macOS:**

```bash
# Install Homebrew first if needed
brew install python3
```

**Windows:**

- Download from [python.org](https://python.org)
- Check "Add Python to PATH" during installation
- Restart terminal after installation

</details>

---

## 📚 **Next Steps**

<div align="center">

### **Your Learning Journey**

<table>
<tr>
<th>🌱 Start Here</th>
<th>🌿 Expand Skills</th>
<th>🌲 Master Framework</th>
</tr>
<tr>
<td valign="top">

**First Week:**

- [Quick Start Guide](quick-start.md)
- [Commands Reference](../user-guide/commands.md)
- Try `/sc:brainstorm`

</td>
<td valign="top">

**Week 2-3:**

- [Behavioral Modes](../user-guide/modes.md)
- [Agents Guide](../user-guide/agents.md)
- [How We Work](../user-guide/how-we-work.md)

</td>
<td valign="top">

**Advanced:**

- [MCP Servers](../user-guide/mcp-servers.md)
- [Context Freshness Hooks](../user-guide/freshness-hooks.md) (v4.3+)
- [Technical Architecture](../developer-guide/technical-architecture.md)
- [Contributing Code](../developer-guide/contributing-code.md)

</td>
</tr>
</table>

</div>

---

<div align="center">

### **🎉 Installation Complete!**

You now have access to:

<p align="center">
  <b>Commands</b> • <b>AI Agents</b> • <b>Skills</b> • <b>MCP Integrations</b>
</p>

**Ready to start?** Try `/sc:brainstorm` in Claude Code for your first SuperClaude experience!

<p align="center">
  <a href="quick-start.md">
    <img src="https://img.shields.io/badge/📖_Continue_to-Quick_Start_Guide-blue?style=for-the-badge" alt="Quick Start">
  </a>
</p>

</div>
