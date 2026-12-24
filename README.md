# IronClaude

IronClaude is the current functional identity of this repository: a Claude Code–focused engineering framework for running structured workflows around planning, task execution, validation, auditing, and research.

Under the hood, much of the package and CLI surface still uses the historical `superclaude` name. In practice, this repository should be understood as **IronClaude evolving from the SuperClaude codebase**.

## What IronClaude does

IronClaude provides a working framework for:

- structured Claude Code commands, skills, and agents
- repeatable CLI pipelines for audit, reflect, swarm, eval, and related workflows
- pytest-based validation and evaluation patterns
- evidence-first development with confidence checks and self-checking patterns
- MCP-assisted codebase analysis, research, and orchestration

## Current naming reality

This repository currently has two layers of identity:

- **Project identity**: IronClaude
- **Implementation/package identity**: `superclaude`

That means you will still see names like these in the codebase:

- Python package: `superclaude`
- CLI command: `superclaude`
- source tree: `src/superclaude/`
- pytest plugin entry point: `superclaude.pytest_plugin`

The README reflects the product/function of the repo first, while preserving the current technical names contributors still need to use.

## Highlights

- **CLI-driven workflows** for reflect, swarm, eval, read-only Orca supervision (`sweep`, `observe`; see the [Observer guide](docs/user-guide/observer.md) and the [Orchestrator mode guide](docs/user-guide/orchestrator-mode.md)) and coordinator support (`asks`, `contract`, `estimate`, `engine`; see [CLI groups](docs/user-guide/cli-groups.md))
- **Claude Code asset distribution** through commands, agents, and skills
- **PM-agent patterns** for confidence, self-check, and reflexion
- **MCP-aware development** with codegraph (installed and registered by default) and optional integrations such as Auggie, Tavily, and Context7
- **Contributor workflow support** with source/dev-mirror sync between `src/superclaude/` and `.claude/`
- **Context freshness hooks**, six active shell hooks that inject a per-turn `<session-context>` envelope and block edits against files that have not been Read in the last 30 minutes (a seventh script, `freshness-file-changed.sh`, is installed but not registered). See [`docs/user-guide/freshness-hooks.md`](docs/user-guide/freshness-hooks.md). 5.0.0 also installs a codegraph SessionStart hook that indexes each checkout on its first session (`SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` turns it off).

## Repository purpose

This repository serves as:

- the source of truth for IronClaude’s current workflow framework
- the Python package implementation that still ships as `superclaude`
- the home of the `superclaude` CLI
- the implementation of the auto-loaded pytest plugin
- the source for distributable Claude Code commands, agents, and skills
- a workspace for generated docs, release/process artifacts, and evaluation work

## Installation

### Install the current package/CLI

The package still uses the historical name `superclaude`, but install it from this repository. The `superclaude` package on PyPI (`pipx install superclaude`) is the upstream SuperClaude Framework, not IronClaude.

```bash
pipx install git+https://github.com/IronbellyOrg/IronClaude
superclaude install
```

This installs the package, then framework assets (core files, commands, agents, skills, ccsession wiring, hooks, templates and user setup), followed by the codegraph phase (a pinned, checksum-verified codegraph registered as a user-level MCP server; a failure there exits 1), a bounded, non-fatal cleanup of old user-level MCP registrations that IronClaude wrote itself, and a non-fatal removal of the commands, skills and agents a release no longer ships (only unchanged copies of files IronClaude installed). See the [MCP installation guide](docs/user-guide/mcp-installation.md) for details. Installing from the repository URL needs read access to it.

### Upgrading

Back up any skill folder or hook script you edited in `~/.claude/` first: the installer overwrites those without a copy. For a changed command, rule, output-style, core, agent or template file it saves a `.bak.<UTC time>` copy next to the file before it overwrites it, and `settings.json` is backed up on every run (releases up to 6.1.0 save copies of commands, rules and output styles only; from 6.4.0 core, agent and template files are saved too). Then run:

```bash
pipx install --force git+https://github.com/IronbellyOrg/IronClaude@v6.5.0
superclaude install --force
```

Restart Claude sessions afterwards. A plain `superclaude install` keeps framework files that already exist, so use `--force` to refresh them. Do not upgrade with `superclaude update`: it never installs codegraph or retires old MCP registrations. 6.0.0 removed six `superclaude` command groups, twelve slash commands and five skills, and 6.1.0 removed nine more skills and `/sc:tdd`, 6.4.0 removes nine agents (no 6.2.0 or 6.3.0 was tagged), and 6.5.0 removes two more agents (`issue-judge-t1` and `issue-judge-t3`) and adds `/sc:iteration-plan` and `/sc:iteration-clickup`. The install removes the installed copies of removed commands, skills and agents and keeps (and explains) any copy you changed. See [Upgrading](docs/getting-started/upgrading.md) for the full steps, and the [6.5.0 release notes](docs/releases/v6.5.0.md), [6.4.1 release notes](docs/releases/v6.4.1.md), [6.4.0 release notes](docs/releases/v6.4.0.md), [6.1.0 release notes](docs/releases/v6.1.0.md) and [6.0.0 release notes](docs/releases/v6.0.0.md) for what changed.

### Install from source for development

This repository uses **UV** for Python operations.

```bash
git clone https://github.com/IronbellyOrg/IronClaude
cd IronClaude
uv venv                    # make install runs `uv pip install -e`, which needs an environment
make install
uv run superclaude install # framework assets + codegraph + user-level MCP cleanup
make verify
```

From a source checkout, run the CLI as `uv run superclaude ...` (or activate `.venv` first).

## Quick start

Not sure which command to use? Read [How We Work](docs/user-guide/how-we-work.md), or run `/sc:recommend "<your goal>"` in Claude Code.

### In Claude Code

- `/sc:impact` lists the definitions of a symbol (or of the symbols a diff touches) and their production and test dependents from the code graph. See [codegraph](docs/user-guide/codegraph.md).
- `/sc:graph` shows whether the current checkout's code-graph index is ready; `/sc:graph init` builds it. See [codegraph](docs/user-guide/codegraph.md).
- `/sc:release-prep`, `/sc:release-testing` and `/sc:release` run a release in that order; release prep also runs the docs update before its pull request opens, and `/sc:post-release` stays only as the repair after a tag. They are for a person, never a worker. See the [release procedure](docs/developer-guide/release-procedure.md).
- Session memory lives in `<project>/.superclaude/memory/` as markdown files that `/sc:pm` and the PM agent read and write. See [Session management](docs/user-guide/session-management.md).

### Core CLI commands

```bash
superclaude --version
superclaude doctor
superclaude install
superclaude mcp --list
```

### Run the reflect gate

```bash
superclaude reflect run <tasklist.md> --fix
```

See `docs/guides/reflect-cli-tools-guide.md` for the reflect gate (validate → auto-fix → verify → promote).

### Run tests

```bash
make test
uv run pytest tests/pm_agent/ -v
uv run pytest -m confidence_check
```

## Core concepts

### 1. CLI and pipelines

The active CLI entry point is `superclaude`, implemented in `src/superclaude/cli/main.py`.

Key workflow areas include:

- reflect, swarm and eval runs
- read-only supervision of Orca workers (`superclaude sweep`, `superclaude observe`)
- coordinator support, new in 6.4.0: the groups `asks`, `contract`, `estimate` and `engine` (the sweep engine's periodic modules), and, new in 6.4.1, `coordinator-standing` (which coordinator session is the standing one after a restart), are described in [docs/user-guide/cli-groups.md](docs/user-guide/cli-groups.md)
- MCP installation and diagnostics

### 2. Pytest plugin

The package registers an auto-loaded pytest plugin via `pyproject.toml`.

It provides fixtures such as:

- `confidence_checker`
- `self_check_protocol`
- `reflexion_pattern`
- `token_budget`
- `pm_context`

It also exposes workflow-oriented markers including `confidence_check`, `self_check`, and `reflexion`.

### 3. PM-agent patterns

A major part of IronClaude’s operating model lives in `src/superclaude/pm_agent/`:

- **ConfidenceChecker** — assess confidence before implementation
- **SelfCheckProtocol** — validate implementation with evidence after changes
- **ReflexionPattern** — capture learning from errors and prevent repeats

### 4. Source of truth vs dev mirrors

For distributable framework assets, **`src/superclaude/` remains the source of truth**.

The `.claude/` directory contains development mirrors used directly by Claude Code during local iteration. When editing commands, agents, or skills, update `src/superclaude/` first and then sync to `.claude/`.

## Repository structure

```text
src/superclaude/         Canonical Python package and framework source
├── cli/                 CLI commands and pipeline entrypoints
├── pm_agent/            Confidence, self-check, reflexion patterns
├── execution/           Parallel execution and reflection helpers
├── commands/            Slash command definitions
├── agents/              Agent definition source files
├── skills/              Skill packages and support assets
├── core/                Framework rules and principles
└── pytest_plugin.py     Auto-loaded pytest integration

.claude/                 Dev mirrors used by Claude Code
plugins/                 Distribution/plugin artifacts
scripts/                 Build, analysis, and maintenance scripts
tests/                   Pytest suite and eval coverage
docs/                    User, developer, reference, and generated docs
```

## Development workflow

### Common commands

```bash
make install            # Install editable package + dev dependencies
make verify             # Verify package, plugin, and health checks
make test               # Run the full test suite
make lint               # Run ruff checks
make format             # Format code with ruff
make doctor             # Run health diagnostics
make sync-dev           # Sync src/superclaude/ -> .claude/
make verify-sync        # Check src/ and .claude/ are in sync
make build-plugin       # Build plugin artifacts into dist/ (broken: plugins/superclaude/manifest/ is missing)
make clean              # Remove build artifacts
```

### Working rules

- Use **UV** for Python commands
- Treat `src/superclaude/` as canonical until a code/package rename happens
- Run `make sync-dev` after editing distributable components
- Run `make verify-sync` before committing component changes
- Prefer evidence-backed changes validated by tests, docs, or real artifacts

## Documentation map

For deeper context, start with:

- [docs/user-guide/how-we-work.md](docs/user-guide/how-we-work.md) — which command or skill to use for each kind of work, in what order
- [docs/user-guide/cli-groups.md](docs/user-guide/cli-groups.md), every `superclaude` command group in this release and where it is documented
- [docs/getting-started/installation.md](docs/getting-started/installation.md), [upgrading.md](docs/getting-started/upgrading.md) and [quick-start.md](docs/getting-started/quick-start.md): install, upgrade (including what the installer saves, removes and fills in) and first steps
- [docs/user-guide/commands.md](docs/user-guide/commands.md) for the slash commands; [docs/user-guide/mcp-servers.md](docs/user-guide/mcp-servers.md) and [docs/user-guide/codegraph.md](docs/user-guide/codegraph.md) for MCP servers and the code graph
- `CHANGELOG.md` and [docs/releases/](docs/releases/): what changed in each release (6.4.0 is the first release after 6.1.0, and 6.4.1 follows it); the `[Unreleased]` section of the changelog covers changes after the latest tag
- `CLAUDE.md` — repository-specific workflow and contribution rules
- `KNOWLEDGE.md`, accumulated findings and troubleshooting context (entries about `superclaude roadmap` and `superclaude sprint` describe code removed in 6.0.0)
- `PROJECT_INDEX.md`, a high-level repository index, generated on 2026-10-14 for version 4.3.5, so an older snapshot that is not kept current
- `docs/developer-guide/` — contributor and architecture guidance
- [docs/reference/README.md](docs/reference/README.md): index of the reference material and troubleshooting pages
- [docs/guides/reflect-cli-tools-guide.md](docs/guides/reflect-cli-tools-guide.md) for the reflect gate; [docs/swarm/README.md](docs/swarm/README.md) for the swarm

## MCP integrations

IronClaude is built to work with MCP-assisted workflows.

`superclaude install` installs and registers codegraph as a user-level MCP server by default. The other servers are optional; add them with `superclaude mcp --servers <name>`:

- **codegraph** — code graph: symbols, callers, impact, file outlines (installed by `superclaude install`)
- **Context7** — official library documentation (runs through `npx`; Node.js 18+)
- **Playwright** — browser automation and end-to-end testing (runs through `npx`; Node.js 18+)
- **Tavily** — web search (needs `TAVILY_API_KEY`)
- **Auggie** — semantic codebase search (needs the global `auggie` npm package, Node.js 20+, and a one-time `auggie login`)
- **Morphllm** (`morphllm-fast-apply`) — fast code edits (needs `MORPH_API_KEY`)
- **AIRIS MCP Gateway** (`airis-mcp-gateway`): a gateway that `superclaude mcp --list` marks "Recommended" (it installs through Docker); install it with `superclaude mcp --servers airis-mcp-gateway`
- **LiteLLM** — opt-in only, for the operator's own network: an HTTP gateway at `http://ibcore:4000/mcp/` that needs `LITELLM_API_KEY`. Install it with `superclaude mcp --servers litellm`; choosing "all" in the menu leaves it out.

On a terminal, bare `superclaude mcp` opens an install menu (1. Install MCP servers, 2. Cancel); without a terminal it asks for `--servers`. To inspect without changing anything:

```bash
superclaude mcp --list      # list available servers (read-only)
superclaude mcp --dry-run   # preview the choices without prompts or changes
```

## Contributing

1. Create a feature or fix branch.
2. Make changes in `src/superclaude/` for distributable assets.
3. Sync development mirrors when needed.
4. Run verification and test commands.
5. Use conventional commits.

If you work on commands, agents, or skills, make sure the package source and `.claude/` mirrors stay aligned.

## Requirements

- Python `>=3.10`
- UV for development workflows
- Claude Code for command, skill, and agent consumption

## Platform support

The `superclaude eval` real-eval harness (the `eval doctor`, `eval list`,
`eval describe`, and `eval run` subcommands shipped under
`src/superclaude/cli/eval/`) is **Linux-only for v1**.

- **Supported:** Linux (any distribution that meets the Python and UV
  requirements above and on which Claude Code's TTY behaviour matches the
  reference platform the harness was built against).
- **macOS / Windows:** Non-goal for v1. `eval doctor` refuses non-Linux
  hosts with a friendly error message citing AC1 (R-109) and exits 2
  *before* running any capability gates; the rest of the `superclaude`
  CLI (reflect, swarm, eval, etc.) is unaffected.
- **CI:** Non-goal for v1 — the harness ships no GitHub Actions workflow
  and no `--ci` flag. v1 ships as a developer-machine tool; CI integration
  is deferred to v2 with a documented revisit trigger.

The Linux-only v1 commitment, the macOS follow-up plan (owner + target
date), and the CI deferral are recorded together in
`.dev/releases/complete/cliEval/decisions.md` (removed from the tree by the
repository cleanup #308; it is in the git history before commit `22eaa0c7c`)
under the AC1, DOC-OQ9, and AC2 closure sections (Phase-6 tasks T06.07,
T06.02, T06.05). The v2 platform follow-up roadmap entry under MIG-003
consolidates both axes.

## License

MIT
