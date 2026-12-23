## Appendix A: SKILL.md Skeleton Template

Use this template as the starting point for a new skill. The skill lives in a folder named `sc-<name>-protocol`, and its `name` is `sc:<name>-protocol` ([section 5.1](#51-anatomy-and-naming-of-a-skill)). This is the file you create:

```text plain
src/superclaude/skills/sc-<name>-protocol/SKILL.md
```

```markdown skill
---
name: sc:<name>-protocol
description: "<What the skill does, and when Claude should use it>"
allowed-tools: <the tools the skill needs, separated by commas>
---

# <Skill Title>

## Purpose
<What this skill does and why it exists.>

## Input Contract

### Required Input (STOP if missing)
- <required-arg>: <description> (STOP if <condition>)

### Optional Input
- <optional-arg>: <description> (default: <value>)

## Protocol

<Under `--unattended`, say how each step that waits for a person resolves. The command's `## Unattended mode` section lists those resolutions.>

### Step 1: <Name>
<What happens, which ref to load from `~/.claude/skills/sc-<name>-protocol/refs/<file>.md`, and what the step produces.>

### Step 2: <Name>
<Repeat for each step.>

## Delegation Pattern

| Agent | Role | When it is started |
|-------|------|--------------------|
| <agent> | <role> | <always, or only when a condition holds> |

## Return Contract

| Field | Type | Description |
|-------|------|-------------|
| `status` | string | `success`, `partial`, `failed` |
| `report_path` | string | Where the main deliverable is |
| <field> | <type> | <description> |

## Error Handling

| Scenario | Behavior | Fallback |
|----------|----------|----------|
| <error> | <behavior> | <fallback> |

## Will Do
- <capability 1>
- <capability 2>

## Will Not Do
- <constraint 1>
- <constraint 2>
```

- **Name.** If a command backs the skill, the command's `> Skill sc:<name>-protocol` line must equal the skill's `name` exactly ([section 5.1](#51-anatomy-and-naming-of-a-skill)). The skill needs no command in front of it ([section 1.2](#12-command-skill-and-agent)).
- **Tools.** `allowed-tools` pre-approves the tools it lists. It does not block the others ([section 5.3](#53-pre-approving-and-blocking-tools)). List only the tools the skill needs.
- **Headings.** The headings above are a starting shape. Real skills use other headings for their input and return contracts, so the content matters more than the heading text ([section 5.5](#55-input-and-return-contracts), [section 5.6](#56-skill-authoring-checklist)).
- **Size.** Claude Code advises: "Keep `SKILL.md` under 500 lines. Move detailed reference material to separate files." (https://code.claude.com/docs/en/skills, fetched 2026-12-23). Put detail in files under `refs/` and say in `SKILL.md` when each one is loaded ([section 5.4](#54-size-and-the-refs-pattern)).
- **Paths.** A skill must not tell Claude to read another primitive through a `src/superclaude/` path. Use the installed path, as the Step 1 placeholder does ([section 1.5](#15-path-rules-for-primitives)).

## Appendix B: Command Template

A command has one of two shapes. Ask one question: does a skill hold the protocol? If it does, use B1 and write the skill from Appendix A. If it does not, use B2. A command with no skill behind it holds its whole behavior itself ([section 1.2](#12-command-skill-and-agent)).

### B1: A Command That Backs a Skill

A command that backs a skill holds the interface only, and it ends that interface with an `## Activation` section ([section 1.3](#13-the-activation-pattern)). This is the file you create:

```text plain
src/superclaude/commands/<name>.md
```

````markdown command
---
name: <command-name>
description: "<one-line description>"
category: utility
complexity: basic
mcp-servers: []
personas: []
---

# /sc:<name> - <Title>

## Triggers
- User invokes `/sc:<name>`
- <additional trigger conditions>

## Usage

```text
/sc:<name> [arguments] [options]
```

## Options

| Flag | Short | Default | Description |
|------|-------|---------|-------------|
| `--flag` | `-f` | `value` | <description> |
| `--unattended` | | off | <Optional row: only if this command accepts unattended mode> |
| `--report-dir` | | none | <Optional row: only if this command has no directory-valued `--output` or `--output-dir`, or the brief does not pass it> |

## Examples

```text
/sc:<name>                    # Basic usage
/sc:<name> --flag value       # With options
```

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:<name>-protocol

Do NOT proceed with protocol execution using only this command file. The full behavioral specification is in the protocol skill at `~/.claude/skills/sc-<name>-protocol/SKILL.md`.

## Unattended mode

<Optional section: delete it if this command does not accept --unattended.>

The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This section lists only what `/sc:<name>` resolves itself.

- **Switch.** It applies only when `--unattended` is a standalone argument token outside any quoted argument; otherwise nothing here applies and no worker contract is written.
- **Report directory.** <`--output <dir>`, `--output-dir <dir>` or `--report-dir <dir>`: exactly one, and the rule when none or both are passed>
- **Contract.** `<report-dir>/return-contract.yaml` is written on every outcome. `report_path` is <the main deliverable>.
- **Gates.** <each step that waits for a person, and how it resolves: a default, a flag, or blocked with the question>
- **Nested invocations.** <each nested /sc: command and its nested report directory, or none>
- **Outward actions.** It pushes, commits and stages nothing.

## Boundaries

**Will:**
- <capability>

**Will Not:**
- <constraint>
````

- **The Activation block.** It is the real block of `src/superclaude/commands/brainstorm.md` with the skill name changed. The line `> Skill sc:<name>-protocol` must name a skill that exists, spelled exactly as that skill's `name`. The `Do NOT proceed` sentence names the installed skill path, never a `src/superclaude/` path ([section 1.5](#15-path-rules-for-primitives)).
- **The frontmatter values.** `category` and `complexity` hold example values here. Copy them from a neighbouring command, because the repository has no closed list ([section 3.1](#31-anatomy-of-a-command-file)).
- **The unattended parts.** Keep the two flag rows and the `## Unattended mode` section only if the command accepts `--unattended`. They follow rules WC-2 and WC-4 of `~/.claude/WORKER-CONTRACT.md` ([section 7.7](#77-orca-orchestration-commands-as-workers)). A command on the never-as-worker list gets no `--unattended` mode, so it has no `## Unattended mode` section.

### B2: A Self-Contained Command

A command with no skill behind it holds its steps itself, and it has no `## Activation` section. The template shows the steps in a `## Behavioral Flow` section, as `src/superclaude/commands/design.md` does. This is the file you create:

```text plain
src/superclaude/commands/<name>.md
```

````markdown plain
---
name: <command-name>
description: "<one-line description>"
category: <category>
complexity: <complexity>
mcp-servers: []
personas: []
---

# /sc:<name> - <Title>

## Triggers
- User invokes `/sc:<name>`
- <additional trigger conditions>

## Usage

```text
/sc:<name> [arguments] [options]
```

## Behavioral Flow
1. <Step 1>
2. <Step 2>
3. <Step 3>

## Examples

```text
/sc:<name>                    # Basic usage
/sc:<name> --flag value       # With options
```

## Boundaries

**Will:**
- <capability>

**Will Not:**
- <constraint>
````

Read `src/superclaude/commands/design.md` as the real example. It has Triggers, Usage, Behavioral Flow, Examples, Unattended mode and Boundaries sections, it has no `## Activation` section, and it starts no skill. If the command accepts `--unattended`, add the `## Unattended mode` section and the two flag rows from B1. To list every command file that has no `## Activation` section, run this from the repository root:

```bash plain
grep -L '^## Activation' src/superclaude/commands/*.md
```

The list also holds `src/superclaude/commands/README.md`, which is not a command.

## Appendix C: Agent Template

Use this template for a new agent. This is the file you create:

```text plain
src/superclaude/agents/<name>.md
```

```markdown agent
---
name: <agent-name>
description: <when Claude or a skill should hand work to this agent, in one or two sentences>
category: <category>
tools: <the tools the agent needs, separated by commas>
model: inherit
---

# <Agent Title>

## Triggers
- <trigger condition 1>
- <trigger condition 2>

## Behavioral Mindset
<1-3 sentences describing the agent's role, philosophy, and constraints.>

## Tools
- **<Tool>**: <Why this tool is needed>

## Responsibilities
1. <responsibility 1>
2. <responsibility 2>

## Outputs
- <artifact 1>: <description>
- <artifact 2>: <description>

## Does NOT
- <negative constraint 1>
- <negative constraint 2>

## Boundaries

**Will:**
- <capability>

**Will Not:**
- <constraint>
```

- **The model line.** Every agent file states a `model:` line. Claude Code needs only `name` and `description`: "Only `name` and `description` are required." When `model` is omitted, "Claude Code picks the model in the subagent model order" (https://code.claude.com/docs/en/sub-agents, fetched 2026-12-23). This repository is stricter: `test_every_agent_has_an_explicit_model_outcome` in `tests/skills/test_model_alias_policy.py` fails for an agent file with no `model:` line. `inherit` is one of the values that test accepts, with `opus`, `sonnet` and `haiku`; some agents name a gateway model id instead (see `docs/reference/model-aliases.md`). Start with `inherit`, which Claude Code defines as "the main conversation's model, or the spawning subagent's model for a nested subagent".
- **No Model Preference section.** The template has no `## Model Preference` section. A few real agent files still carry one, such as `src/superclaude/agents/debate-orchestrator.md`, but a section of body text does not choose a model. The `model:` line does.
- **The tools line.** An agent with no `tools:` line inherits every tool that is available to subagents (https://code.claude.com/docs/en/sub-agents, fetched 2026-12-23). If the body says the agent never edits files or never runs shell commands, list only tools that make that true ([section 2.3](#23-create-a-minimal-agent)).
- **The body pin.** A new agent file also needs a row in the table `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py`. The row holds the sha256 hash of the text after the closing `---` of the frontmatter, so the `model:` line is outside it. [Section 2.3](#23-create-a-minimal-agent) and [section 2.4](#24-sync-and-test) show the steps.

## Appendix D: File Path Reference

Paths in the source column are relative to the repository root. `src/superclaude/` is the only place you edit. `superclaude install` makes the installed copy, and `make sync-dev` makes the project dev copy ([section 1.4](#14-where-the-files-live)). Inside an installed primitive, refer to another primitive by its installed path ([section 1.5](#15-path-rules-for-primitives)).

| Component | Source | Installed copy | Project dev copy |
|-----------|--------|----------------|------------------|
| Commands | `src/superclaude/commands/*.md` | `~/.claude/commands/sc/<name>.md` | `.claude/commands/sc/<name>.md` |
| Agents | `src/superclaude/agents/*.md` | `~/.claude/agents/<name>.md` | `.claude/agents/<name>.md` |
| Skills | `src/superclaude/skills/<folder>/` | `~/.claude/skills/<folder>/SKILL.md` | `.claude/skills/<folder>/SKILL.md` |
| Core files | `src/superclaude/core/*.md` | `~/.claude/<FILE>.md` | none |
| Worker contract | `src/superclaude/core/WORKER-CONTRACT.md` | `~/.claude/WORKER-CONTRACT.md` | none |
| Hook scripts | `src/superclaude/hooks/scripts/`, and `src/superclaude/scripts/session-init.sh` | `~/.claude/hooks/` | `.claude/hooks/` |
| Templates | `src/superclaude/templates/` | `~/.claude/templates/` | `.claude/templates/` |

- The `README.md` in the commands and agents folders is not a command or an agent, and `make sync-dev` does not copy it.
- `make sync-dev` copies every file of a skill folder that has a `SKILL.md`, except `__init__.py` and `__pycache__` files. The installer does not install every skill folder as a skill ([section 5.1](#51-anatomy-and-naming-of-a-skill)).
- The project `.claude/` folders are git-ignored output. Never stage them.

Tests and make targets that pin these rules:

| What | Where |
|------|-------|
| Worker contract rules | `tests/skills/test_worker_contract.py` (tests are not installed) |
| Agent frontmatter rules and body pins | `tests/agents/test_agent_frontmatter_policy.py` |
| The `model:` line of agents, skills and commands | `tests/skills/test_model_alias_policy.py` |
| The both-copies lookup rule, for the primitives it covers | `tests/skills/test_primitive_dual_surface_lookup.py` |
| Checks of this guide | `tests/docs/test_post_release_docs.py` |
| Copy the sources to the dev copy | `make sync-dev` |
| Check that source and dev copy agree | `make verify-sync` |

## Appendix E: Glossary

Each term is defined here in plain words. A term that another definition uses has its own row.

| Term | Definition |
|------|-----------|
| **Activation section** | The `## Activation` section at the end of the interface of a command that backs a skill. Its `> Skill sc:<name>-protocol` line tells Claude to load the skill ([section 1.3](#13-the-activation-pattern)) |
| **Agent** | A specialist role written as one Markdown file in the agents folder, with its own instructions and a `model:` line. A skill or a person starts it ([section 1.2](#12-command-skill-and-agent)) |
| **Agent spec** | The text `model[:persona[:"instruction"]]` that names one debate agent in the `--agents` flag of `/sc:adversarial` |
| **Body pin** | The sha256 hash of an agent file's text after its frontmatter, kept in `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py`. A test fails when a body changes and its pin does not |
| **Brief guard** | The check a worker session makes before it runs anything. It reads each `Command:` line of its brief (the instructions the coordinator gave it) and refuses to run when a line does not match the `## Unattended mode` state of the command file copies it can see, or when the command is on the never-as-worker list ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **CEV** | Claim-Evidence-Verdict: the format `/sc:adversarial` uses to score each criterion |
| **Command** | One Markdown file in the commands folder. It is the interface: the user types `/sc:<name>` ([section 1.2](#12-command-skill-and-agent)) |
| **Compliance tier** | One of STRICT, STANDARD, LIGHT or EXEMPT. It sets how strictly `/sc:task` checks a task before it counts as done ([section 6.2](#62-compliance-tiers)) |
| **Coordinator** | The session that plans the work in Orca, creates one Task per unit of work, starts one worker per Task and reads each worker's report ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Dev copy** | The project `.claude/` folders that `make sync-dev` fills from `src/superclaude/`. They are git-ignored output ([section 1.4](#14-where-the-files-live)) |
| **Frontmatter** | The block of YAML settings between two `---` lines at the top of a command, skill or agent file |
| **Installed copy** | The copy that `superclaude install` puts under `~/.claude/`. Commands, skills and agents run from it in every project ([section 1.4](#14-where-the-files-live)) |
| **Lifecycle messages** | The messages heartbeat, ask, check and `worker_done`. Only the worker's own top-level session sends them, never a subagent (rule WC-7, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **MCP** | Model Context Protocol, the open standard through which Claude Code connects to outside tools and data sources by way of MCP servers |
| **Nested propagation rule** | Under `--unattended`, a command that runs another `/sc:` command passes `--unattended` on to it, when that command accepts the flag, together with a report directory of its own under `nested/` ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Never-as-worker list** | The list in `WORKER-CONTRACT.md` of the commands that are never started as workers and get no `--unattended` mode ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Orca** | The tool that manages worktrees and terminals for agent sessions. A coordinator uses it to start workers, each in its own Orca terminal ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Persona** | A name such as `architect` for a point of view. Claude Code has no persona feature and ignores a `personas:` line ([section 7.4](#74-persona-integration)) |
| **Position-bias mitigation** | Scoring each variant twice, once in input order and once in reverse order, so that the order does not decide the result. `/sc:adversarial` does this |
| **refs/** | The folder inside a skill folder that holds reference files. `SKILL.md` says when to load each one ([section 5.4](#54-size-and-the-refs-pattern)) |
| **Report directory** | The one directory the brief passes for the worker contract: the command's own directory-valued `--output` or `--output-dir`, or `--report-dir`. Passing neither or both is refused before any work (WC-4, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Return contract** | The table of fields a skill gives back to whoever started it, such as `status` and `report_path` ([section 5.5](#55-input-and-return-contracts)) |
| **Skill** | A folder that holds a `SKILL.md` file: the steps, the rules and the return contract of a protocol ([section 5.1](#51-anatomy-and-naming-of-a-skill)) |
| **Steelman** | A debate rule of `/sc:adversarial`: an advocate states the strongest version of an opposing position before it criticizes that position |
| **Task** | One unit of work that a coordinator creates for one worker ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Unattended mode** | The behavior a command switches to when its caller passes `--unattended`, with no step that waits for a person (WC-2, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Wave** | The name some skills give to one stage of a run. Each skill numbers its own waves ([section 6.1](#61-wave-system)) |
| **WC-n** | The id of one numbered rule in `WORKER-CONTRACT.md`, for example WC-4 ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Worker** | A top-level Claude session that a coordinator starts to run one `/sc:` command in its own Orca terminal. It is not an Agent-tool subagent ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Worker contract** | Two things share this name: the rules file `WORKER-CONTRACT.md`, and the `return-contract.yaml` that a command writes in its report directory on every outcome under `--unattended` (WC-4, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **`worker_status`** | The outcome field of the worker contract: `succeeded`, `partial`, `failed` or `blocked`. It is kept apart from a skill's own `status` (WC-4, [section 7.7](#77-orca-orchestration-commands-as-workers)) |

