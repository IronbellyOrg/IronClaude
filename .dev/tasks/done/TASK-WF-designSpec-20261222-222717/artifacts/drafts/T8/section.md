## 4. Agents Deep Dive

### 4.1 Anatomy of an Agent File

An agent is one Markdown file: YAML frontmatter between two `---` lines, then a body. Claude Code uses the body as the agent's system prompt. The agent gets that prompt plus basic details such as the working directory, not the Claude Code system prompt, and it does not see your conversation history. Whatever it needs must be in its body or in the prompt that starts it. What Claude Code does with an agent file is described on the [Claude Code sub-agents page](https://code.claude.com/docs/en/sub-agents).

The repository keeps the source files in `src/superclaude/agents/` (the plugin copy is in `plugins/superclaude/agents/`). `superclaude install` puts them in `~/.claude/agents/<name>.md`, and `make sync-dev` puts the project copy in `.claude/agents/<name>.md`. Claude Code watches both folders, so a new or edited agent file is used for the next delegation without a restart.

The frontmatter keys below are the ones real agent files use. The Authority column says who decides what a key means: the sub-agents page for Claude Code behaviour, or a test in this repository for a repository rule. A key with no Claude Code meaning on that page has none here either.

| Key | Authority | Values seen in real files | What it does |
|-----|-----------|---------------------------|--------------|
| `name` | Claude Code | The file name without `.md`. | The unique identifier. The page says the file name does not have to match, but every real agent here matches it. |
| `description` | Claude Code | One sentence, often naming the command or skill that starts the agent. | Claude uses it to decide when to delegate a task to this agent. It is required, like `name`. |
| `category` | Repository convention only | `analysis`, `communication`, `discovery`, `engineering`, `meta`, `quality`, `specialized`, `utility`. Some agents have no category. | Nothing at run time: the sub-agents page does not list it. It only groups agents for a reader. |
| `tools` | Claude Code | A comma list (`Read, Grep, Glob`), a bracket list, or a YAML list. | The tools the agent may use. If the key is left out, the agent inherits every tool available to sub-agents. |
| `disallowedTools` | Claude Code, pinned by a repository test | `Artifact, ArtifactComments, ArtifactData`, on agents that have no `tools` list. | Tools removed from the inherited or listed set. |
| `model` | Claude Code, pinned by a repository test | `inherit`, `opus`, `sonnet`, or a gateway picker ID such as one of the `claude-gw-tier...` names. | The model the agent runs on (see below). |
| `maxTurns` | Claude Code | `10`, `25`, `40`, `50` and `60`. | The most agentic turns the agent takes before it stops. When it hits the limit, Claude Code returns its output marked as partial. |
| `permissionMode` | Claude Code | `plan` and `bypassPermissions`. No other value is used. | The permission mode the agent runs in. If the key is left out, the agent uses the permission mode of the conversation. A plugin copy of an agent ignores this key. |
| `omitClaudeMd` | Claude Code, pinned by a repository test | `true`, on `audit-comparator`, `audit-validator` and `evidence-validator` only. | Starts the agent without the user, project and local CLAUDE.md files. Use it only for agents that take everything from the prompt that starts them. |

Real files also use `effort` and `hooks` on a few agents. Both are documented on the sub-agents page, and the page decides what they do. Do not add a key to an agent file because another agent has it. Add it only when the page describes it and you need what it does.

The `model` key has two authorities, and they differ a little. Claude Code accepts the aliases `sonnet`, `opus`, `haiku` and `fable`, a full model ID, or `inherit`. The test `tests/skills/test_model_alias_policy.py` accepts, for an agent file, `opus`, `sonnet`, `haiku`, `inherit`, a known ccsession tier picker ID, or the picker ID of any gateway model that is not an image model. It does not accept `fable`, so an agent file that says `fable` fails the test although Claude Code would run it. A few agents (the issue workers and the issue judge and estimator, and the two `opus` exceptions) must carry the exact value the test lists for them. Each plugin copy under `plugins/superclaude/agents/` must carry the same `model:` line as its source. The background is in [model-aliases](../reference/model-aliases.md).

Every agent file states a `model:` line. The test `test_every_agent_has_an_explicit_model_outcome` fails for an agent file without one, so a forgotten line and a deliberate `inherit` can be told apart. `inherit` means the model of the conversation that starts the agent (or of the agent that starts it, for a nested agent). The Agent call's own `model` parameter takes an alias only, and it wins over the frontmatter. A skill that needs a pinned tier therefore starts the agent by `subagent_type` and does not pass `model`.

Three more rules are pinned by `tests/agents/test_agent_frontmatter_policy.py`. A change to any of them needs the issue 769 owner's yes.

- The agents that have no `tools:` list carry `disallowedTools: Artifact, ArtifactComments, ArtifactData`, in `src/superclaude/agents/` and in `plugins/superclaude/agents/` (which has no copy of `debate-orchestrator` or `merge-executor`). No other agent may carry all three. The test names them, for example `python-expert`, `pm-agent` and `technical-writer`.
- `omitClaudeMd: true` belongs only on the three agents in the table above, and each of the three keeps its `## Repo Rules (IronClaude)` block in the body.
- No agent carries `memory: project`, and `rf-qa` and `rf-qa-qualitative` do not list the `Skill` tool.

A new agent needs a body pin. The same test file holds a table named `_BODY_SHA256` with one row per agent file: the sha256 of the body, which is the text after the closing `---` of the frontmatter. The frontmatter is outside the hash. A new agent file with no row fails `test_every_agent_file_has_a_body_pin_and_every_pin_a_file`, and editing the body of an existing agent fails `test_agent_body_is_unchanged`. Sections 2.3 and 2.4 of this guide show the sequence for a new agent.

The body has no fixed layout. No test in `tests/agents/` checks body headings. The headings that recur most in real agents are `## Triggers`, `## Behavioral Mindset`, `## Boundaries`, `## Outputs` and `## Focus Areas`. A minority of agents also have a `## Model Preference` section. It is plain text for the reader and does not select a model: the `model:` line is what Claude Code and the test read.

The example below is a whole agent file. It is read-only, so it lists three tools and runs in plan mode, and it states its model.

```markdown agent
---
name: changelog-checker
description: Read-only checker that compares a changelog entry with the change it describes. Use after a change is written and before it is submitted.
tools: Read, Grep, Glob
model: inherit
maxTurns: 20
permissionMode: plan
---

# Changelog Checker

## Triggers

- A change is written and its changelog entry needs a check before submit

## Behavioral Mindset

Compare what the entry says with what the files show. Report each difference with the file and line that proves it. Never edit a file.

## Outputs

- A list of differences, each with the entry sentence and the file and line

## Boundaries

**Will**: read files and report differences.

**Will not**: edit files, run commands or judge whether the change is good.
```

### 4.2 Agent Patterns

"Worker" has two meanings in this guide. A pattern such as Constrained Worker below is an Agent-tool subagent inside one session. An Orca worker is a whole top-level session that a coordinator starts to run one command ([section 7.7](#77-orca-orchestration-commands-as-workers)).

Agents here follow four recurring patterns. They describe how real agents differ in tools and scope. They are not a Claude Code feature, and no test requires an agent to fit one.

#### Pattern 1: Constrained Worker

An agent with a narrow scope and an explicit tool list. It receives specific instructions and produces one kind of result.

- **Examples**: `finding-grader` has only the `Read` tool, a turn limit and plan mode, and grades one batch it finds in its prompt. `iterplan-worker` has `Read`, `Grep`, `Glob` and `Edit`, and fills only the stub file its prompt names.
- **Characteristics**: a short `tools:` list, a turn limit, one responsibility, and a body that says what the agent must not do.

#### Pattern 2: Specialist Investigator

An agent focused on deep analysis within one domain. It produces reports, findings or recommendations.

- **Examples**: `reflect-reviewer` is a read-only audit agent with a tool allowlist and plan mode. `deep-research-agent` carries search and fetch tools and gathers evidence from outside the repository.
- **Characteristics**: read and search tools, a multi-step method in the body, evidence-based output and stated quality standards.

#### Pattern 3: Process Orchestrator

An agent that coordinates other agents without doing the work itself. It manages sequencing, scoring and handoffs.

- **Example**: `debate-orchestrator` coordinates the adversarial debate without taking part in it. It has no `tools:` list, so it inherits the tools, and its body lists the Task tool (today called the Agent tool) for delegation.
- **Characteristics**: delegation to other agents, strict neutrality, a focus on process integrity, and return contracts.
- **Key constraint**: its body says "Never participate in debates or advocate for any variant".
- **Orca boundary**: an orchestrating agent coordinates subagents inside its own session only; it never calls `worker-start`, `dispatch` or `task-create`, because the command it runs under never does (WC-8).

#### Pattern 4: Meta-Layer Agent

An agent that works across sessions and keeps knowledge, learning and documentation.

- **Example**: `pm-agent` documents implementations, analyzes mistakes and keeps a knowledge base.
- **Characteristics**: it keeps plain Markdown memory files under `.superclaude/memory/` of the project. An explicit `/sc:pm` run restores that context, and nothing starts the agent or loads its memory when a session starts.

When an Orca coordinator runs the command as a worker, these rules hold for every agent under it ([section 7.7](#77-orca-orchestration-commands-as-workers)):

- Only the top-level worker session sends lifecycle messages (heartbeat, ask, check, `worker_done`), never a subagent (WC-7).
- No agent calls `worker-start`, `dispatch` or `task-create`, because the command it runs under never does (WC-8).
- Under `--unattended` nothing asks the person, so an agent resolves a gate the way its command's `## Unattended mode` section says (WC-2); only the worker session may put a blocked question to the coordinator, and only as the brief's policy for a blocked gate says (WC-3).

### 4.3 Agent Spec Format (Dynamic Instantiation)

Some commands take a `--agents` flag that lists agents to create for one run. Commands that take it include `/sc:adversarial` and `/sc:release-split`. This is a SuperClaude format, read by the skill behind the command. It is not an agent file, and it is not the `--agents` flag of Claude Code, which takes JSON and defines agents for one session.

Each spec has this form:

```text plain
<model>[:persona[:"instruction"]]
```

The `<model>` in an agent spec is an alias (for example `opus`, `sonnet` or `haiku`), not a full model ID or a picker ID. This matches the Agent call, whose `model` parameter takes an alias only. A persona that no SuperClaude persona matches gives a warning, and an instruction must be in double quotes or the run stops. `/sc:adversarial` takes at least two specs and at most ten.

**Examples**:

| Spec | Meaning |
|------|---------|
| `opus` | Opus model, no persona or custom instruction |
| `opus:architect` | Opus with the architect persona |
| `opus:architect:"focus on scalability"` | Opus with the architect persona and a custom instruction |
| `sonnet:security` | Sonnet with the security persona |

In `/sc:adversarial` the specs choose the advocate agents that write the variants, and the skill starts them in parallel. The rules are in `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`.

### 4.4 Agent Activation Methods

Agents start in these ways:

| Method | Syntax | When |
|--------|--------|------|
| **Natural language** | Name the agent in your prompt, for example "Use the test-runner agent to fix failing tests" | You ask for an agent by name and Claude decides whether to delegate |
| **Manual reference** | `@agent-<name>` | You tell Claude to run that agent for one task |
| **Skill or command delegation** | An Agent-tool call with `subagent_type: <name>` | The protocol of a skill starts the agent |
| **Claude's choice** | The agent's `description` | Claude delegates a task to an agent whose description fits it |
| **Whole session** | `claude --agent <name>` | The main thread itself takes on the agent's tool limits and model |

When two agents share a name, Claude Code uses the one from the higher-priority place. A project `.claude/agents/` copy wins over a `~/.claude/agents/` copy, so a dev copy made by `make sync-dev` is used before the installed one.

A skill that starts an agent must put everything the agent needs into the prompt, because the agent does not see the conversation. Skills here start their agents by `subagent_type`, for example `issue-worker-t<N>` in the issue skill and `iterplan-worker` in the iteration-plan skill. Several older lines in the repository call the Agent tool the Task tool; it is the same tool under its earlier name.

To make Claude delegate on its own more often, write a clear `description`. The sub-agents page says to include phrases such as "use proactively" for that.

---

