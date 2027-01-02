# SuperClaude Context Architecture Guide

## Overview

This guide documents how SuperClaude's Context-Oriented Configuration Framework is structured and how Claude Code interprets these context files to modify its behavior.

**Important**: Most of SuperClaude is `.md` instruction files (core files, commands, agents, skills) that Claude Code reads to adopt specialized behaviors. Two parts do run code: the `superclaude` Python CLI (installer, `doctor`, and the `eval`, `swarm`, `reflect` and other pipelines) and the hook scripts Claude Code runs on session and tool events. See [What Runs Code](#what-runs-code).

## Table of Contents

1. [Context File Architecture](#context-file-architecture)
2. [The Import System](#the-import-system)
3. [Agent Context Structure](#agent-context-structure)
4. [Command Context Structure](#command-context-structure)
5. [Mode Context Structure](#mode-context-structure)
6. [MCP Server Configuration](#mcp-server-configuration)
7. [How Claude Code Reads Context](#how-claude-code-reads-context)
8. [Extending the Framework](#extending-the-framework)

## Context File Architecture

### Directory Structure

The lists below give counts rather than every file name. The counts are for tag `v6.4.0` (commit `f06c16c61`). The tag `v6.1.0` had 48 agent files, 34 commands, 26 skill folders and 17 hook scripts; `v6.4.0` has 45, 41, 33 and 20, counted with `git ls-tree` (agent and command files without `README.md`). Run `superclaude install --list` to see each installed core file, command, agent, skill and template by name for your own install.

```text
~/.claude/ (SuperClaude Framework Files Only)
├── CLAUDE.md                       # Always loaded; imports BASH_INSPECTION_POLICY.md
├── BASH_INSPECTION_POLICY.md       # Bash inspection rules, imported by CLAUDE.md
├── HOW-WE-WORK.md                  # Routing guide, read on demand, never imported
├── RULES.md                        # Behavioral rules, read by skills
├── PRINCIPLES.md                   # Engineering principles, read by skills
├── CODEGRAPH.md                    # Codegraph usage guide, read by skills and agents (5.0.0)
├── ISSUE-HANDOFF.md                # Lite issue template for work handed to someone else (5.0.0)
├── ISSUE-BACKLOG.md                # Lite issue template for parked work (5.0.0)
├── ISSUE-STANDARD.md               # Standard issue template: a table row per decision
├── ISSUE-FULL.md                   # Full issue template: a body plus one card per decision
├── ISSUE-TIERS.md                  # The tier rule that tells rule 10 which of the three templates to copy
├── RESEARCH_CONFIG.md              # Deep-research configuration
├── BUSINESS_SYMBOLS.md             # Business-panel symbols
├── BUSINESS_PANEL_EXAMPLES.md      # Business-panel examples
├── WORKER-CONTRACT.md              # Rules for running /sc: commands as Orca workers (read by commands and skills)
│                                   # (15 core files in all)
├── agents/                         # 45 agent files, e.g. backend-architect.md,
│                                   # pm-agent.md, rf-qa.md, technical-writer.md,
│                                   # issue-worker-t1.md (spawned by /sc:issue)
├── commands/
│   └── sc/                         # 41 slash commands (/sc:<name>), e.g. implement.md,
│                                   # workflow.md, impact.md (/sc:impact), graph.md (/sc:graph),
│                                   # release.md (/sc:release)
├── skills/                         # 33 skill folders (SKILL.md plus refs/, rules/,
│                                   # templates/, scripts/), e.g. sc-implement-protocol/,
│                                   # sc-graph-protocol/, sc-impact-protocol/, ccsession-tag/,
│                                   # sc-release-testing-protocol/
│   └── ccsession-tag/
│       ├── ccsession, ccsession-orca  # Launchers, linked from ~/.local/bin/
│       └── hooks/
│           ├── session-start.sh    # SessionStart (startup|resume)
│           └── session-name.sh     # UserPromptSubmit and SessionEnd: keeps session names in step
├── templates/                      # 18 templates installed now, not at the tag; the
│                                   # review folder and five layouts are not installed
├── rules/                          # Rule groups core/, contextual/, prompts/; listed in
│                                   # settings.json claudeMdExcludes, read on demand
├── output-styles/
│   ├── pragmatic.md                # Full style; main sessions load it through the outputStyle setting
│   └── pragmatic-helper.md         # Helper version (max 9,600 characters) generated from marked sections
│                                   # of pragmatic.md; sent to subagents by pragmatic-subagent.js
│                                   # (regenerate: `uv run python src/superclaude/cli/pragmatic_helper.py --write`)
├── hooks/                          # Hook scripts deposited by install_hooks
│   ├── session-init.sh             # SessionStart banner: git state and token-budget reminder
│   ├── freshness-session-start.sh  # SessionStart envelope (startup + resume branches)
│   ├── freshness-user-prompt.sh    # Per-turn <session-context> envelope injection
│   ├── freshness-pre-edit.sh       # PreToolUse gate: blocks Edit/Write against unread/stale files
│   ├── freshness-post-read.sh      # PostToolUse(Read) tracker
│   ├── freshness-subagent-start.sh # SubagentStart: background-agent counter increment, and injects the
│   │                               # Bash inspection policy unless the subagent already gets it via CLAUDE.md
│   ├── freshness-subagent-stop.sh  # Background-agent counter decrement
│   ├── codegraph-session-start.sh  # SessionStart (startup): one detached `codegraph init --yes`
│   │                               # in a git checkout with no .codegraph/codegraph.db (5.0.0)
│   ├── auggie-flag-clear.sh        # PostToolUse after an auggie MCP call
│   ├── block-bare-python.sh        # PreToolUse(Bash): blocks bare python, python3, pip, pip3 (exit 2); use uv
│   ├── require-orca-worktree-agent.sh # PreToolUse(Bash): blocks `orca worktree create` without --agent
│   ├── launch-level-guard.sh       # UserPromptSubmit + PreToolUse: governs only a session /sc:issue --claim launched
│   ├── launch-job-identity.sh      # PreToolUse(Bash): tells a governed job from an ordinary one (Linux)
│   ├── launch-level-pre-push.sh    # Copied, not in hooks.json: /sc:issue --claim installs it as a git pre-push hook
│   ├── worker-stop-guard.sh        # Stop: logs by default, blocks only in enforce (max 2 per dispatch), always exit 0 (issues 950, 1305)
│   ├── run-ledger-record.sh        # Copied, not in hooks.json: PostToolUse(Bash) appender; records a new Orca Run
│   │                               # in the Run ledger (`superclaude sweep ledger --add`), always exit 0
│   ├── estimate-agent-guard.sh     # Copied, not in hooks.json: PreToolUse(Read|Grep|Glob|Write) guard declared in the
│   │                               # frontmatter of the issue-estimator agent, so it runs only while that agent runs
│   │                               # (not when, in an interactive session with agent teams on, the agent is
│   │                               # started with a `name` from the main conversation; the claim never passes one)
│   ├── pragmatic-subagent.js       # SubagentStart: injects output-styles/pragmatic-helper.md (needs node)
│   ├── reject-workspace-writes.sh  # Copied; registered only by this repo's .claude/settings.json
│   └── sc-recommend-phase0.sh      # Copied; registered only by this repo's .claude/settings.json
├── state/                          # Per-session state populated by hooks
│   ├── reads.jsonl                 # Successful Read events (cross-session jsonl)
│   ├── turns/<sid>.txt             # Per-session turn counter
│   ├── last-prompt-ts/<sid>.txt    # Per-session last prompt timestamp
│   ├── bg-agents/<sid>.txt         # Per-session background-agent count
│   └── tool-call-counter/<sid>.txt # Per-session tool-call sequence
├── logs/                           # Hook telemetry
│   └── freshness-hook.jsonl        # PreToolUse decisions (one row per Edit attempt)
├── ccsession.env                   # ccsession settings, seeded once from ccsession.env.example
└── settings.json                   # Hook registrations merged by install_hooks

Note: Other directories (backups/, projects/, etc.) are Claude Code
operational directories, not part of SuperClaude framework content.
```

`pragmatic-helper.md` is generated, not edited by hand. `uv run python src/superclaude/cli/pragmatic_helper.py --write` regenerates it and `--check` tests it. `make sync-dev` runs the check and stops when the file is out of date; it also copies `src/superclaude/output-styles/` to `.claude/output-styles/`, and `make verify-sync` reports a stale helper as drift (`Makefile`, targets `sync-dev` and `verify-sync`).

`superclaude install` and `superclaude update` also remove, from `~/.claude/commands/sc/`, `~/.claude/skills/` and `~/.claude/agents/`, the commands, skills and agents an earlier release shipped and this one does not. They remove only files whose content matches the file at that release's tag (`src/superclaude/cli/install_retired_files.py`, with the generated list in `install_retired_data.py`); anything else is kept and reported with the command that removes it.

`superclaude install --force` and `superclaude update` overwrite core files, commands, agents and templates, and they overwrite the rules and output styles too. Before each overwrite, a file whose content differs from the shipped copy is first saved next to itself as `<name>.bak.<UTC stamp>` (for example `RULES.md.bak.20261208T101500Z`), which Claude Code does not load; if the save fails, that file is left alone (`src/superclaude/cli/install_keep.py`, `backup_if_differs`, used by `install_core.py`, `install_commands.py`, `install_agents.py`, `install_templates.py` and `install_user_setup.py`). Skill folders and hook scripts are overwritten without a copy.

`superclaude install` also writes outside `~/.claude/`. The `versions/`, `current` and `~/.local/bin/codegraph` entries appear only when the installer downloads the pinned codegraph itself, because none was found on `PATH` or in `~/.local/bin`:

```text
~/.codegraph/                       # codegraph, pinned version
├── versions/<tag>/bin/codegraph    # Downloaded binary
├── current                         # Link to the active version
├── .superclaude-receipt.json       # What the installer downloaded and linked
└── .superclaude-bin                # Path of the binary the installer registered
~/.local/bin/
├── codegraph                       # Link to ~/.codegraph/versions/<tag>/bin/codegraph
├── ccsession                       # Link to ~/.claude/skills/ccsession-tag/ccsession
└── ccsession-orca                  # Link to ~/.claude/skills/ccsession-tag/ccsession-orca
```

The hook registrations themselves come from `hooks.json` in the package and are merged into `~/.claude/settings.json`. The 5.0.0 release dropped the core files `ORCHESTRATOR.md`, `COMMANDS.md`, `PERSONAS.md`, `MODES.md`, `FLAGS.md` and `MCP.md`; their routing content now lives in `HOW-WE-WORK.md`. Copies left in an older `~/.claude/` are not loaded by anything.

### Context File Types

| File Type | Purpose | Activation | Example |
|-----------|---------|------------|---------|
| **Commands** | Define workflow patterns | `/sc:[command]` (context trigger) | User types `/sc:implement` → reads `implement.md` |
| **Agents** | Provide domain expertise | `@agent-[name]`, a command or skill delegating, or Claude's choice by `description` | `@agent-security-engineer` → reads `security-engineer.md` |
| **Modes** | Modify interaction style | Not installed or loaded automatically; a mode flag such as `--brainstorm` is a hint Claude may honour | No mode files ship |
| **Core** | Set fundamental rules | `CLAUDE.md` always loaded; the rest on demand | `CLAUDE.md` always loaded; `RULES.md`, `PRINCIPLES.md`, `HOW-WE-WORK.md` read on demand |

## The Import System

### How CLAUDE.md Works

The installed `CLAUDE.md` imports one file, `BASH_INSPECTION_POLICY.md`. Everything else (rules, principles, the routing guide `HOW-WE-WORK.md`) is read on demand by skills, commands, or people, so it costs no context until it is needed.

```markdown
# SuperClaude — Framework Context

@BASH_INSPECTION_POLICY.md
```

### Import Processing

1. Claude Code reads `CLAUDE.md`
2. Loads each `@<file>` line into context (there is one: `@BASH_INSPECTION_POLICY.md`)
3. Everything else (rules, principles, the routing guide, commands, agents, skills) is read on demand when a command, skill or person needs it

## Agent Context Structure

### Anatomy of an Agent File

Each agent `.md` file follows this structure:

```markdown
---
name: agent-name
description: Brief description
category: specialized|architecture|quality
model: inherit
---

# Agent Name

## Triggers
- When this agent is a good fit (guidance for whoever delegates to it;
  nothing matches these in code)

## Behavioral Mindset
Core philosophy and approach

## Focus Areas
- Domain expertise area 1
- Domain expertise area 2

## Key Actions
1. Specific behavior pattern
2. Problem-solving approach
```

### Agent Activation Logic

- **Manual**: User types `@agent-python-expert "task"`
- **Delegated**: A command or skill delegates to a named agent as one of its steps
- **Claude's choice**: Claude Code may delegate to an agent whose `description` fits the request. There is no keyword or file-type matching engine.

## Command Context Structure

### Anatomy of a Command File

```markdown
---
name: command-name
description: Command purpose
category: utility|orchestration|analysis
complexity: basic|standard|enhanced|advanced   # also in use: low, moderate, high, meta
mcp-servers: [context7]
personas: [architect, engineer]
---

# /sc:command-name

## Triggers
- When to use this command
- Context indicators

## Usage
/sc:command-name [target] [--options]

## Workflow Pattern
1. Step 1: Initial action
2. Step 2: Processing
3. Step 3: Validation

## Examples
Practical usage examples
```

### Command Processing

When user types `/sc:implement "feature"` in Claude Code conversation:

1. Claude reads `commands/sc/implement.md`
2. Adopts implementation workflow pattern
3. Delegates to agents only where the command or its skill says to
4. Follows defined workflow steps

## Mode Context Structure

### Behavioral Modes

Modes modify Claude's interaction style. No mode files ship with the package. A mode flag such as `--brainstorm` is a hint Claude may honour. The flag and keyword triggers listed inside a mode file are guidance, not automatic switches. A mode file looked like this:

```markdown
# MODE_[Name].md

## Activation Triggers
- Flag: --mode-name
- Keywords: [triggers]
- Complexity: threshold

## Behavioral Modifications
- Communication style changes
- Decision-making adjustments
- Output format modifications

## Interaction Patterns
- How to respond
- What to prioritize
```

## MCP Server Configuration

### Configuration Location

MCP servers are configured in `~/.claude.json` (NOT part of SuperClaude context):

```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp@latest"]
    }
  }
}
```

### MCP Integration

- **MCP Servers**: Actual software providing tools
- **SuperClaude**: Context that tells Claude when to use them
- **Activation**: Commands and skills name the servers they use; MCP flags such as `--c7` are advisory hints

## How Claude Code Reads Context

### Context Loading Sequence

```text
User Input (in Claude Code): "/sc:analyze src/ --focus security"
                    ↓
1. Parse Command: identify 'analyze' command
                    ↓
2. Load Context: read commands/sc/analyze.md
                    ↓
3. Check Flags: --focus security
                    ↓
4. Delegate if the command says so: e.g. load security-engineer.md
                    ↓
5. Apply Patterns: follow analysis workflow
                    ↓
6. Generate Output: using loaded contexts
```

### Context Priority

1. **Explicit Commands**: `/sc:` commands take precedence
2. **Manual Agents**: `@agent-<full-name>` routes directly to that agent
3. **Flags**: Modify behavior of commands/agents
4. **Delegation**: Agents a command or skill delegates to, or that Claude chooses by `description`
5. **Default Behavior**: Standard Claude Code

## Extending the Framework

### Adding New Commands

1. Create `~/.claude/commands/sc/new-command.md`
2. Define metadata, triggers, and workflow
3. No code changes needed - just context

### Adding New Agents

1. Create `~/.claude/agents/new-specialist.md`
2. Define expertise, triggers, and behaviors
3. Agent becomes available

### Adding New Modes

There is no way to add a mode that switches on by itself. No mode files ship, and `CLAUDE.md` imports only `BASH_INSPECTION_POLICY.md`, so a new `~/.claude/MODE_*.md` file is never loaded. To change interaction style, put the behavior in the command or skill that needs it.

### Best Practices

- **Keep Context Focused**: One concept per file
- **Clear Triggers**: Define when context activates
- **Workflow Patterns**: Provide step-by-step guidance
- **Examples**: Include practical usage examples
- **Metadata**: Use frontmatter for configuration

## Important Clarifications

### What Runs Code

- **The `superclaude` Python CLI**: `install`, `update`, `doctor` and `mcp` set up and check the installation. The `eval`, `swarm` and `reflect` commands are multi-step pipelines: most start Claude Code as a subprocess for each step and check its output in code; `swarm` fans one prompt out to several OpenAI-compatible model workers. Run `superclaude --help` for the full list. At tag `v6.4.0` it shows 20 top-level commands (19 at `master` commit `51f0c9a1`, 16 at v6.0.0): `asks`, `contract`, `doctor`, `engine`, `estimate`, `eval`, `init-lite`, `install`, `install-skill`, `issue-pipeline`, `issue-watch`, `mcp`, `observe`, `recommend`, `reflect`, `review`, `swarm`, `sweep`, `update` and `version`. Besides the installer set and the three pipelines above, these are: `sweep` (read-only report on Orca Runs, worktrees and sessions, plus `sweep ledger`), `observe` (read-only terminal observer for Orca workers), `issue-watch` and `issue-pipeline` (the GitHub issue watcher and the approval core of a plan-writing run), `review` (helpers for document review loops), `recommend` (lookup-cache helpers for `/sc:recommend`), `init-lite` (audit of project-local context files) and `install-skill`. `engine` (`tick` runs the due periodic modules once, `status` reads their records) is the runner behind the sweep and the change watcher; see [Sweep Engine](sweep-engine.md). `asks`, `contract`, `estimate` and `engine` are not in tag `v6.1.0` and ship in `v6.4.0`; see [Orchestration CLI internals](orchestration-cli-internals.md).
- **Hook scripts**: Claude Code runs the scripts in `~/.claude/hooks/` and `~/.claude/skills/ccsession-tag/hooks/` on the events registered in `settings.json`. They track reads, block edits to unread or stale files (`freshness-pre-edit.sh`), and start a background `codegraph init` on the first session in a new checkout (`codegraph-session-start.sh`; opt out with `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0`). At tag `v6.4.0` the package ships 20 hook scripts; `hooks.json` registers a `Stop` hook, `worker-stop-guard.sh` (script version 3). In its default `log` mode it prints nothing and its log row carries a `would_block` field; only in `enforce` (switched on by the owner or a named maintainer after a 24-hour log trial) does it block a worker with an open Orca dispatch, once per continuation and at most 2 times per dispatch (slot folders under `~/.claude/state/worker-stop/blocks/`). `stop_hook_active`, non-workers, settled or fenced workers and every error allow the stop, and a file `off` beats the variable `enforce`. The block message is one fixed text: it says "yes, carry on" for two low-risk step kinds only (the worker's own report, notes or result files inside its worktree, and read-only checks) and tells the worker to use `ask` for anything else; the hook judges no question, never answers a permission prompt and never approves a merge, and a wider risk check belongs to issue 1140. Limits: it cannot see a pending `ask`; it cannot tell a handoff-then-stop worker from an early stop, so the cap of 2 bounds that case; a headless `claude` child of a worker can inherit the terminal handle and spend the cap (partly inferred); it is assumed, not verified, that a Stop never reaches a still-open row of a fenced worker; and it is not verified whether Orca marks a dispatch `completed` at `worker_done` or at the acknowledgement.
- **MCP servers**: Separate software (codegraph, Context7, Tavily and others) that `superclaude mcp` and `superclaude install` register with Claude Code.

### What Is Only Context

- **Core files, commands, agents and skills**: `.md` instructions Claude Code reads. A `/sc:` command or skill describes a workflow; Claude follows it, nothing enforces it in code unless the workflow calls a CLI pipeline or a hook applies.
- **No detection engine**: Claude Code chooses agents by their `description`; there is no keyword or file-type matcher.
- **Flags**: Flags typed after a `/sc:` command (`--c7`, `--tavily`, `--brainstorm`) are hints Claude may honour, not options parsed by code. CLI options of `superclaude <command>` are parsed normally.

## Summary

SuperClaude is mostly a well-organized collection of context files that Claude Code reads to modify its behavior, plus a Python CLI and a set of hook scripts that do run. The context files carry the workflows and expertise; the CLI installs and checks them and runs the long multi-step pipelines; the hooks keep sessions honest about what has been read and keep the code graph indexed.

## Moved from CLAUDE.md

These parts were moved out of the repo-root `CLAUDE.md` by issue 769 (start-up token trim, stage 1). Each part is kept byte for byte, heading line included, inside a four-backtick fence; `tests/core/test_project_claude_md_absolute_rules.py` pins the sha256 of every part.

Because the parts are pinned, they are a snapshot and are not corrected here. Checked against tag `v6.4.0` (commit `f06c16c61`), these lines inside the fences are out of date: "Package Information" lists three dependencies, while `pyproject.toml` lists eight (it adds `pyyaml`, `jsonschema`, `jinja2`, `pexpect` and `httpx`); "Plugin System (Not Yet Available)" points to `docs/plugin-reorg.md`, which does not exist; and "Required Commands" and "Development Workflow" name `tests/pm_agent/`, which does not exist (use a real directory such as `tests/unit/`); and the fences still say `v6.1.0` and `Version: 6.1.0` (the headings "Slash Commands (v6.1.0)", "Current Installation Method (v6.1.0)" and "Claude Code Configuration (v6.1.0)", the "not part of 6.1.0" and "6.1.0 does not include it" plugin notes, the `**Version**` line and "Current v6.1.0 Architecture") while `pyproject.toml` says 6.4.0. Fixing any of them needs the issue 769 owner's yes, because the pin test must be refreshed in the same change.

Also out of date since issue 1776: `execution/` now holds only `parallel.py`.

### 📦 Core Architecture

````markdown
## 📦 Core Architecture

### Pytest Plugin (Auto-loaded)

Registered via `pyproject.toml` entry point, automatically available after installation.

**Fixtures**: `confidence_checker`, `self_check_protocol`, `reflexion_pattern`, `token_budget`, `pm_context`

**Auto-markers**:

- Tests in `/unit/` → `@pytest.mark.unit`
- Tests in `/integration/` → `@pytest.mark.integration`

**Custom markers**: `@pytest.mark.confidence_check`, `@pytest.mark.self_check`, `@pytest.mark.reflexion`

### PM Agent - Three Core Patterns

**1. ConfidenceChecker** (src/superclaude/pm_agent/confidence.py)

- Pre-execution confidence assessment: ≥90% required, 70-89% present alternatives, <70% ask questions
- Prevents wrong-direction work, ROI: 25-250x token savings

**2. SelfCheckProtocol** (src/superclaude/pm_agent/self_check.py)

- Post-implementation evidence-based validation
- No speculation - verify with tests/docs

**3. ReflexionPattern** (src/superclaude/pm_agent/reflexion.py)

- Error learning and prevention
- Cross-session pattern matching

### Parallel Execution

**Wave → Checkpoint → Wave pattern** (src/superclaude/execution/parallel.py):

- 3.5x faster than sequential execution
- Automatic dependency analysis
- Example: [Read files in parallel] → Analyze → [Edit files in parallel]

### Slash Commands (v6.1.0)

- Install via: `pipx install git+https://github.com/IronbellyOrg/IronClaude && superclaude install` (the PyPI `superclaude` package is the upstream project, not this fork)
- Commands installed to: `~/.claude/commands/sc/`
- Available: run `/sc:help` to list every installed command and skill

> **Note**: A TypeScript plugin system is planned for a later release; it is not part of 6.1.0.
````

### 🧪 Testing with PM Agent

The pinned example below is a snapshot. Its confidence skip rule is now: the keyword arguments of `@pytest.mark.confidence_check` are the check results (for example `duplicate_check_complete=True`), and the test is skipped below 70%. A bare marker states nothing to assess, so the test runs.

````markdown
## 🧪 Testing with PM Agent

### Example Test with Markers

```python
@pytest.mark.confidence_check
def test_feature(confidence_checker):
    """Pre-execution confidence check - skips if < 70%"""
    context = {"test_name": "test_feature", "has_official_docs": True}
    assert confidence_checker.assess(context) >= 0.7

@pytest.mark.self_check
def test_implementation(self_check_protocol):
    """Post-implementation validation with evidence"""
    implementation = {"code": "...", "tests": [...]}
    passed, issues = self_check_protocol.validate(implementation)
    assert passed, f"Validation failed: {issues}"

@pytest.mark.reflexion
def test_error_learning(reflexion_pattern):
    """If test fails, reflexion records for future prevention"""
    pass

@pytest.mark.complexity("medium")  # simple: 200, medium: 1000, complex: 2500
def test_with_budget(token_budget):
    """Token budget allocation"""
    assert token_budget.limit == 1000
```
````

### 💡 Core Development Principles

````markdown
## 💡 Core Development Principles

### 1. Evidence-Based Development

**Never guess** - verify with official docs (Context7 MCP, WebFetch, WebSearch) before implementation.

### 2. Confidence-First Implementation

Check confidence BEFORE starting: ≥90% proceed, 70-89% present alternatives, <70% ask questions.

### 3. Parallel-First Execution

Use **Wave → Checkpoint → Wave** pattern (3.5x faster). Example: `[Read files in parallel]` → Analyze → `[Edit files in parallel]`

### 4. Token Efficiency

- Simple (typo): 200 tokens
- Medium (bug fix): 1,000 tokens
- Complex (feature): 2,500 tokens
- Confidence check ROI: spend 100-200 to save 5,000-50,000
````

### 🔧 MCP Server Integration

````markdown
## 🔧 MCP Server Integration

**Recommended**: Use **airis-mcp-gateway** for unified MCP management.
**HIGHEST PRIORITY SERVER**
Auggie MCP should be used whenever broader codebase context and knowledge would be valuable.  It is free and costs little to no tokens

```bash
superclaude mcp  # Interactive install, gateway is default (requires Docker)
```

**Gateway Benefits** (advertised figures, also used in this repo's installer text; not measured here; UNVERIFIED): 60+ tools, 98% token reduction, single SSE endpoint, Web UI

**Servers the gateway can offer** depend on the backend configuration the installer downloads from the upstream gateway repository; that content and its availability are UNVERIFIED here:

- **Tavily**: Web search (Deep Research)
- **Context7**: Official documentation (prevent hallucination)

**Built-in install, successful fresh-template path: Mindbase and Airis Agent are disabled.** When the installer downloads the backend configuration (`mcp-config.json`) and parses it, it marks any `mindbase` and `airis-agent` entries `enabled: false`, because their containers are not in the distribution Compose file (`src/superclaude/cli/install_mcp.py`). Other paths differ: an already-existing `mcp-config.json` is reused unchanged, a failed download (non-zero exit) writes a minimal default config, any other exception writes an empty config, and an unparseable download is used as-is. Do not assume every installation matches, and whether the gateway honors the disabled flag at runtime is UNVERIFIED. The manual guides (`src/superclaude/mcp/MCP_Mindbase.md`, `src/superclaude/mcp/MCP_Airis-Agent.md`) describe a separate git clone plus `docker compose up` deployment; whether MindBase is available there is UNVERIFIED.

**Individual servers (not in the gateway; install with `superclaude mcp --servers <name>`)**:

- **Morphllm** (`morphllm-fast-apply`): Fast bulk edits (needs `MORPH_API_KEY`)
- **Auggie** (`auggie`): Codebase context retrieval (needs the global `auggie` npm binary and a one-time `auggie login`)

**Optional**: Playwright (browser automation)

**Usage**: TypeScript plugins and Python pytest plugin can call MCP servers. Always prefer MCP tools over speculation for documentation/research.
````

### 🚀 Development & Installation

````markdown
## 🚀 Development & Installation

### Current Installation Method (v6.1.0)

**Standard Installation**:

```bash
# Option 1: pipx (recommended; the PyPI "superclaude" package is upstream, so install from the fork)
pipx install git+https://github.com/IronbellyOrg/IronClaude
superclaude install        # Installs core files, commands, agents, skills, hooks, templates and user setup

# Option 2: From a clone
git clone https://github.com/IronbellyOrg/IronClaude.git
cd IronClaude
uv venv && make install && uv run superclaude install
```

**`superclaude install` installs these component types (plus ccsession, hooks, templates and user setup)**:

1. Core framework files (`.md`) → `~/.claude/`
2. Slash commands (`.md`) → `~/.claude/commands/sc/`
3. Agent definitions (`.md`) → `~/.claude/agents/`
4. Skills (directories with `SKILL.md`) → `~/.claude/skills/`

**Development Mode**:

```bash
# Install in editable mode
make install

# Run tests
make test

# Verify installation
make verify
```

### Plugin System (Not Yet Available)

The TypeScript plugin system (`.claude-plugin/`, marketplace) is planned for a later release; 6.1.0 does not include it.
See `docs/plugin-reorg.md` for details.
````

### 📊 Package Information

````markdown
## 📊 Package Information

**Package name**: `superclaude`
**Version**: 6.1.0 (see `version` in `pyproject.toml`)
**Python**: >=3.10
**Build system**: hatchling (PEP 517)

**Entry points**:

- CLI: `superclaude` command
- Pytest plugin: Auto-loaded as `superclaude`

**Dependencies**:

- pytest>=7.0.0
- click>=8.0.0
- rich>=13.0.0
````

### Required Commands

````markdown
### Required Commands

```bash
# All Python operations must use UV
uv run pytest                    # Run tests
uv run pytest tests/pm_agent/   # Run specific tests
uv pip install package           # Install dependencies
uv run python script.py          # Execute scripts
```
````

### Project Structure (before stage 2)

````markdown
## 📂 Project Structure

**Current v6.1.0 Architecture**: Python package with slash commands

```text
# Claude Code Configuration (v6.1.0)
.claude/
├── settings.json        # User settings
├── commands/sc/         # Dev copies of the slash commands, synced from src/ by `make sync-dev`
├── agents/              # Dev copies of the agents, synced from src/ by `make sync-dev`
└── skills/              # Dev copies of the skills, synced from src/ by `make sync-dev`

# Python Package
src/superclaude/         # Pytest plugin + CLI tools
├── core/                # Framework .md files installed to ~/.claude/ (CLAUDE.md, RULES, PRINCIPLES, etc.)
├── commands/            # Slash command definitions
├── pytest_plugin.py     # Auto-loaded pytest integration
├── pm_agent/            # confidence.py, self_check.py, reflexion.py
├── execution/           # parallel.py, reflection.py, self_correction.py
├── cli/                 # Python CLI: audit, eval, reflect, swarm, pipeline
├── agents/              # Agent definition source files (.md)
└── skills/              # Skill packages (SKILL.md + rules/ + templates/ + scripts/)

# Project Files
tests/                   # Python test suite
docs/                    # Documentation (docs/generated/ = CLI pipeline artifacts)
scripts/                 # Analysis tools (workflow metrics, A/B testing)
KNOWLEDGE.md             # Accumulated insights
```
````

### Development Workflow (before stage 2)

Removed: `make build-plugin` and `make sync-plugin-repo`, listed below, no longer exist; issue 1786 removed the plugin copy and its build.

````markdown
## 🔧 Development Workflow

### Essential Commands

```bash
# Setup
make install          # Install editable + dev dependencies (ruff included)
make verify           # Verify installation (package, plugin, health)

# Testing
make test             # Run full test suite
uv run pytest tests/pm_agent/ -v              # Run specific directory
uv run pytest tests/test_file.py -v           # Run specific file
uv run pytest -m confidence_check             # Run by marker
uv run pytest --cov=superclaude               # With coverage

# Code Quality
make lint             # Run ruff linter
make format           # Format code with ruff
make doctor           # Health check diagnostics

# Component Sync (skills + agents)
make sync-dev         # Copy src/superclaude/{skills,agents,commands,hooks,templates} → .claude/
make verify-sync      # Check src/ and .claude/ are in sync (CI-friendly)

# Pipelines
superclaude reflect run <tasklist.md> --fix   # Run the reflect gate

# MCP Servers
superclaude mcp                              # Interactive install (gateway default)
superclaude mcp --list                       # List available servers
superclaude mcp --servers airis-mcp-gateway  # Install AIRIS Gateway (recommended)
superclaude mcp --servers tavily --servers context7  # Install individual servers (one --servers per server)

# Plugin Packaging
make build-plugin            # Build plugin artefacts into dist/
make sync-plugin-repo        # Sync artefacts into ../SuperClaude_Plugin

# Maintenance
make clean            # Remove build artifacts
```
````

### Component Sync (before stage 2)

````markdown
## 🔄 Component Sync

**Source of truth**: `src/superclaude/` is the canonical location for all distributable components (skills, agents, commands, core files). The `superclaude install` CLI reads from here.

**Dev copies**: `.claude/skills/` and `.claude/agents/` in the repo root are convenience copies that Claude Code reads directly during development.

**Workflow when adding/editing components**:

1. Edit files in `src/superclaude/skills/` or `src/superclaude/agents/`
2. Run `make sync-dev` to copy changes to `.claude/`
3. Run `make verify-sync` to confirm sync (also run before committing)

**If you edited `.claude/` directly** (e.g., iterating on a skill with Claude Code):

1. Copy your changes to `src/superclaude/` manually
2. Run `make verify-sync` to confirm both sides match
````

### Plugin Override (before stage 2)

````markdown
## Plugin Override — Skill-Creator Workspace Destination

**Override:** The `skill-creator` plugin (and any plugin following the same convention) creates an eval/iteration workspace as a **sibling to the skill directory** — e.g. `.claude/skills/<skill-name>-workspace/`. **In this project that convention is overridden.**

**Destination rule:** When invoking `skill-creator` or any plugin that uses a sibling-workspace convention, the eval workspace **MUST** be written to `.dev/eval-workspaces/<skill-name>/` instead of `.claude/skills/<skill-name>-workspace/`. This applies regardless of any path the plugin itself suggests or attempts.

**Rationale (behavior, not file path):** `.claude/skills/<skill-name>/` is reserved for the distributable skill package (`SKILL.md` + `refs/`, `rules/`, `templates/`, `scripts/`). Anything generated by a skill's evaluation, debugging, or release workflow belongs under `.dev/`, never under `.claude/skills/`. This addendum cites the *sibling-workspace behavior* rather than a specific plugin file or line number so the override survives upstream skill-creator updates.

**Authoritative source:** See `.dev/README.md` for the canonical convention and the full "where things go" decision guide. Enforcement is layered: the PreToolUse hook in `.claude/settings.json` rejects writes to `.claude/skills/*-workspace/**` with a redirect to `.dev/eval-workspaces/<skill-name>/`, and `.gitignore` matches `.claude/skills/*-workspace/` so any misplaced workspace cannot be committed.
````
