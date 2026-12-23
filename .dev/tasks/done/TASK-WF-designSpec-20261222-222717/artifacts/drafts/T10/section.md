## 6. Multi-Phase Architecture

### 6.1 Wave System

Many protocol skills run in stages, and some call a stage a wave. The stages are defined by each skill, in that skill's own text, and they run when that skill runs. There is no shared wave list and no shared numbering. Nothing from outside switches waves on: not the `complexity:` line of a command, not a file count and not an operation count. Claude Code does not read the `complexity:` line at all, because it is not a field in the frontmatter table of the [skills page](https://code.claude.com/docs/en/skills) (fetched 2026-12-22).

Skills cut a run into stages in different ways. These four are worth reading first:

| Skill folder | How it names its stages | Where to find them in its SKILL.md |
|---|---|---|
| `sc-brainstorm-protocol` | Waves 0, 1, 2A, 2B, 3 and 4 | the section `Wave Architecture` |
| `sc-workflow-protocol` | Waves 0 to 5, with a Wave 4R repair pass | the headings that start with `Wave` |
| `sc-troubleshoot-protocol` | Waves 0 to 6, with the half steps 1.5, 1.6, 1.7 and 4.5 | the section `Wave Structure` |
| `sc-adversarial-protocol` | a Prerequisites stage and five numbered Steps; pipeline mode adds phases | the sections `Prerequisites` and `5-Step Adversarial Protocol` |

A wave number means something only inside its own skill. Wave 2 of one skill has nothing to do with Wave 2 of another. A skill does not need waves at all: many skills are a plain ordered list of steps.

Two habits are shared by the wave skills above. Each wave says what must be ready before it starts and what it must produce before the next one starts. A skill with a `refs/` folder loads each ref when the wave that needs it starts, never all at the beginning (see section 5.6 for the refs pattern).

A skill may let one wave decide whether later waves run. In `/sc:troubleshoot`, Wave 2 is a confidence gate that decides whether the run stops after Tier 1 or goes on to the Tier 2 waves (Waves 3 and 4). That gate belongs to that skill alone, and it is not a switch the framework offers to other skills.

Resuming a run is also decided per skill. For example `/sc:adversarial` accepts `--pipeline-resume` in pipeline mode. Read the command's own flag table before you promise a resume.

When you write waves in a new skill, put the wave list near the top of SKILL.md, give every wave an entry condition and an exit condition, name the ref each wave loads, say which waves are conditional and what decides them, and use your own numbers.

### 6.2 Compliance Tiers

Compliance tiers belong to one command, `/sc:task`. A tier sets how strictly a task is checked before it counts as done. The four tiers are STRICT, STANDARD, LIGHT and EXEMPT. No other command or skill uses the `--compliance` flag.

The work is split over two files, and this guide copies neither of them. The command `src/superclaude/commands/task.md` (installed as `~/.claude/commands/sc/task.md`) classifies the task and prints the classification header as its first output. STANDARD and STRICT tasks then hand over to the skill. The skill `src/superclaude/skills/sc-task-protocol/SKILL.md` (installed as `~/.claude/skills/sc-task-protocol/SKILL.md`) holds the execution steps and the verification for the tasks it runs.

A person can force a tier with `--compliance` followed by `strict`, `standard`, `light` or `exempt`. The command asks for that override when it is not sure of its own classification.

Read the two files for the rules, steps and costs of each tier. If they seem to disagree, report the difference as an issue. Do not copy tier steps into this guide or into another document, because the copy drifts.

---

## 7. Integration Patterns

### 7.1 Command + Skill + Agent Composition

The composition pattern, with `/sc:adversarial` as the example. The command is the interface, the skill is the protocol, and the agents do the delegated work.

```text plain
User types:    /sc:adversarial --compare file1.md,file2.md --depth deep

Command:       ~/.claude/commands/sc/adversarial.md
  - Lists the flags and the three input forms
  - Frontmatter notes: personas [architect, analyzer, scribe],
    mcp-servers [litellm, context7]
  - Carries the Activation block: > Skill sc:adversarial-protocol

Skill:         ~/.claude/skills/sc-adversarial-protocol/SKILL.md
  - Prerequisites, then Step 1 (diff analysis) to Step 5 (merge execution)
  - Step 3 points at refs/scoring-protocol.md for the scoring algorithm

Agents:        ~/.claude/agents/
  debate-orchestrator  coordinates the pipeline
  advocate agents      argue for one variant each in Step 2 (created for the run)
  merge-executor       carries out the refactoring plan in Step 5

Output:        one artifact per step under <output>/adversarial/,
               plus a return-contract.yaml
```

The command file is `src/superclaude/commands/adversarial.md`, the skill is `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`, and the two named agents are `src/superclaude/agents/debate-orchestrator.md` and `src/superclaude/agents/merge-executor.md`.

The command names two servers in its frontmatter: `mcp-servers: [litellm, context7]`. Context7 is therefore not the only entry. `litellm` is the proxy that carries the Augment search tools and the Context7 tools (see the MCP table in `src/superclaude/core/CLAUDE.md`). Section 7.2 explains what such a line does and does not do.

The same layering holds for the other commands that have a skill: the command carries an `## Activation` block, and the skill folder is usually `sc-<name>-protocol` (a few skills use another name). A command that can run as a worker also carries an `## Unattended mode` section (see [section 7.7](#77-orca-orchestration-commands-as-workers)).

### 7.2 MCP Server Integration

Commands and skills name the MCP servers they use in a `mcp-servers:` frontmatter line. `/sc:troubleshoot` and `/sc:reflect` both carry `mcp-servers: [litellm, auggie, codegraph, context7, tavily]`. That line is a note for the reader. Claude Code does not read it: the frontmatter table of the [skills page](https://code.claude.com/docs/en/skills) lists no such field, and the page says "Claude Code ignores a field it doesn't recognize without reporting an error" (fetched 2026-12-22). The same is true of the `personas:` line. A command file accepts the same fields as a skill, except `name` and `paths`.

A skill that needs an MCP tool lists the exact tool name in `allowed-tools`, for example `mcp__codegraph__codegraph_callers` in `src/superclaude/skills/sc-task-protocol/SKILL.md`. An agent lists tools in its `tools:` line, for example `src/superclaude/agents/reflect-reviewer.md`. In a skill, `allowed-tools` pre-approves the listed tools and does not block the others: "Claude can still call tools that aren't listed, under your permission settings" (skills page, fetched 2026-12-22).

Which servers are connected in a session depends on your Claude Code setup. The servers the framework expects are listed in the MCP table of the installed `~/.claude/CLAUDE.md` (source `src/superclaude/core/CLAUDE.md`). No installed core file routes MCP calls or holds a fallback table: the installed core files are the ones named in `KNOWN_CORE_FILES` of `src/superclaude/cli/install_core.py`. Each primitive says in its own text what it does when a server is missing.

The pattern the primitives follow:

- **Native floor.** `Grep`, `Glob` and `Read` are always available and stay in place as the floor for definition, caller and file lookups.
- **Steps above the floor.** A codegraph step goes before the floor step and never instead of it (rule 9 in section 5 of `~/.claude/CODEGRAPH.md`). Context loading names the Augment search proxy tool first and the direct Auggie tool as the "else". The MCP table of `~/.claude/CLAUDE.md` gives Context7 for library docs and Tavily for web search.
- **Per-command switches only.** Among the commands, only `/sc:troubleshoot` and `/sc:reflect` define `--no-mcp` (native tools only). The `--c7`, `--play` and `--tavily` hints in the MCP table of `~/.claude/CLAUDE.md` are advisory: "these are hints Claude may honour, not options every command accepts".

### 7.3 Codegraph in Commands, Skills and Agents

Codegraph is a local code graph of symbols, callers and files. Every primitive that uses it follows `~/.claude/CODEGRAPH.md` (source `src/superclaude/core/CODEGRAPH.md`). Read that file before you add a codegraph step. It is not loaded into every session, and primitives point to it with one line instead of copying its rules. Its rules, in short:

- **Readiness check once per run.** Before the first lookup, check the switch, the session's tool list, the CLI version against the pin and the index state (section 2 of CODEGRAPH.md). Guard every CLI `codegraph status` with `pgrep -f 'codegraph\.js (init|index)'`. The MCP `codegraph_status` takes the bounded wait of section 2 step 3 instead: up to 60 seconds while an index build runs, where the primitive's Bash allowlist permits `pgrep`.
- **Closed `graph:*` tokens.** When codegraph cannot be used, add exactly one token from the closed list in section 3 of CODEGRAPH.md to the primitive's existing `degraded` list and continue on the floor. Invent no new tokens. No token stops a run.
- **Read before cite or edit.** Re-Read a `file:line` range before quoting it or editing it. An empty graph result is not proof of absence: it never supports "no callers" or "no tests".
- **Exact tool names.** Allowlists name each tool exactly (`mcp__codegraph__codegraph_<tool>` or `Bash(codegraph callers *)`), never a wildcard, and no skill or agent runs a mutating verb.
- **Who indexes.** Among primitives, only the user-typed `/sc:graph init` runs `codegraph init` (the command file is `src/superclaude/commands/graph.md`). The session-start hook `src/superclaude/hooks/scripts/codegraph-session-start.sh` indexes new checkouts on its own.
- **Switch-off.** `SUPERCLAUDE_CODEGRAPH_PRIMITIVES=off` turns off codegraph use in primitives. `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` turns off only the session-start index hook.

### 7.4 Persona Integration

Personas are labels, not switches. A persona is a name such as `architect` or `analyzer` for a point of view. No framework file switches a persona on, and Claude Code has no persona feature: it ignores the `personas:` line like any other unknown frontmatter field (section 7.2). This repository uses persona names in three places:

- **The `personas:` frontmatter line of a command.** It lists the personas the command's author had in mind, for example `personas: [architect, analyzer, scribe]` in `src/superclaude/commands/adversarial.md`. A command may leave the list empty (`personas: []` in `src/superclaude/commands/graph.md`) or leave the line out. The names are not a closed list: they include role names such as `architect` and `qa`, and also agent names such as `python-expert`.
- **A debate agent spec of `/sc:adversarial`.** The form is `model[:persona[:"instruction"]]`, for example `--agents opus:architect,sonnet:security`.
- **The `--personas` flag of `/sc:brainstorm`.** It takes a comma-separated list. Without it, the skill picks personas from the domain of the topic: see the persona matrix in `src/superclaude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md`.

There are no `--persona-*` flags. No installed core file defines what a persona focuses on or which MCP server it prefers, so there is no table to look up. When you name a persona in a spec, say in the instruction part what you want from it.

### 7.5 Thinking Depth Flags (advisory)

`--think`, `--think-hard` and `--ultrathink` are hints you can write in a request. No installed core file defines them, so no installed file gives them a token budget or an MCP choice. The user guide says the same: `docs/user-guide/flags.md` states that no installed file defines these hint flags and that Claude knows them only if you explain them in your request. The only command file that names them is `src/superclaude/commands/business-panel.md`, which says it is compatible with them.

Claude Code controls thinking in its own ways, described on the [model configuration page](https://code.claude.com/docs/en/model-config) (fetched 2026-12-22). One is the effort level, set with `/effort` or the `--effort` flag. Another is the keyword `ultrathink` in a prompt, which "Claude Code recognizes ... and adds an in-context instruction". The page also says Claude Code "passes other phrases such as "think", "think hard", and "think more" through as ordinary prompt text and doesn't recognize them as keywords".

### 7.6 Dynamic Context Injection

A skill or command file can run a shell command when Claude Code loads it and put the output into the text Claude reads. The form is an exclamation mark followed by the command in backticks:

```markdown plain
## Repository Context

- Current branch: !`git branch --show-current`
- Last commit: !`git log --oneline -1`
```

Claude Code runs each command "before the skill content is sent to Claude. The command output replaces the placeholder, so Claude receives actual data, not the command itself" (skills page, fetched 2026-12-22). For a command that spans several lines, open a fence with three backticks and an exclamation mark. The `/sc:cleanup-audit` command (`src/superclaude/commands/cleanup-audit.md`) and its skill (`src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md`) both use the inline form in a `## Repository Context` section.

Rules to keep in mind, all from the skills page (fetched 2026-12-22):

- The inline form is recognized only when the exclamation mark starts a line or follows whitespace.
- Each command is checked against your permission rules and never prompts while the skill renders.
- A failed command aborts the whole skill invocation, so keep injected commands short, read-only and safe to fail.
- `PreToolUse` hooks do not fire for injected commands.
- Setting `"disableSkillShellExecution": true` in settings replaces each command with `[shell command execution disabled by policy]`.

