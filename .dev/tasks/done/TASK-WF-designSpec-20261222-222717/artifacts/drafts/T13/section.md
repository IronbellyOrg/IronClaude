## 9. Best Practices

Every tip in this section rests on a real file, a test or the Claude Code documentation, named beside the tip or in the section it points to. Where a tip and a file disagree, the file wins. Tips that no file or test backed were left out.

### 9.1 Command Design

**Do**:

- Open the command with `## Triggers` or `## Required Input`, as most real commands do. `src/superclaude/commands/brainstorm.md` has both. A few commands open another way, so read a neighbour of the same kind first ([section 3.2](#32-command-archetypes)).
- Add a `## Boundaries` section that says what the command will and will not do. `src/superclaude/commands/brainstorm.md` has one.
- Add an `## Examples` section with invocations a reader can copy. `src/superclaude/commands/brainstorm.md` has one.
- Copy the frontmatter values for `category`, `complexity`, `mcp-servers` and `personas` from a neighbouring command of the same kind. The repository keeps no closed list of values ([section 3.1](#31-anatomy-of-a-command-file)).
- Start from the closest archetype ([section 3.2](#32-command-archetypes)).
- When a skill holds the protocol, give the command an `## Activation` section that loads the skill, and let the skill carry the steps. `src/superclaude/commands/brainstorm.md` does this.
- Register the new command in the routing guide `src/superclaude/core/HOW-WE-WORK.md`, as step 4 of `src/superclaude/commands/README.md` says, and follow the steps of [section 3.6](#36-registering-a-new-command).
- After you edit a command, run `make sync-dev` and then `make verify-sync` (step 2 of `src/superclaude/commands/README.md`).
- Decide worker eligibility up front ([section 7.7](#77-orca-orchestration-commands-as-workers)).
- When the command accepts `--unattended`, list each gate's resolution, the report file and the report directory flag in `## Unattended mode`, and point to `~/.claude/WORKER-CONTRACT.md` (WC-2, [section 7.7](#77-orca-orchestration-commands-as-workers)). The test `test_unattended_sections_match_the_listed_commands` in `tests/skills/test_worker_contract.py` checks which commands carry that section.

**Do not**:

- Make one command do several jobs. `src/superclaude/core/PRINCIPLES.md` says "Each component has one reason to change".
- Write a path under `src/superclaude/` into a command to point at another primitive. Installed commands run in other projects where that folder does not exist, so use the installed path and accept the project `.claude/` copy ([section 1.5](#15-path-rules-for-primitives)). Step 6 of `src/superclaude/commands/README.md` and `tests/skills/test_primitive_dual_surface_lookup.py` guard this.
- Call Orca from a command: commands contain no Orca calls (the contract's opening), and WC-8 bars `worker-start`, `dispatch` and `task-create` ([section 7.7](#77-orca-orchestration-commands-as-workers)).
- Copy shared contract rules into the command; point to `~/.claude/WORKER-CONTRACT.md` instead ([section 7.7](#77-orca-orchestration-commands-as-workers)).
- Leave an outward default on under `--unattended` (WC-9, [section 7.7](#77-orca-orchestration-commands-as-workers)).

### 9.2 Agent Design

**Do**:

- Give each agent one kind of task. The [sub-agents page](https://code.claude.com/docs/en/sub-agents) says "Subagents are specialized AI assistants that handle specific types of tasks." (fetched 2026-12-23). `src/superclaude/agents/finding-grader.md` only grades one batch of claims.
- Write the `description` so Claude knows when to use the agent, and keep it short. The page says "Claude uses each subagent's description to decide when to delegate tasks." and "Those descriptions take up context, so keep them short." (fetched 2026-12-23). The `description` of `src/superclaude/agents/finding-grader.md` names the skill step that starts it and what it receives.
- List only the tools the agent needs in `tools:`. The page says a subagent "Inherits every tool available to subagents if omitted." (fetched 2026-12-23). An agent file with no `tools:` line must carry `disallowedTools: Artifact, ArtifactComments, ArtifactData`, and `tests/agents/test_agent_frontmatter_policy.py` checks it. A list that includes `Bash` still lets the agent change files through the shell, and the page's own example says so.
- State a `model:` line in every agent file. `test_every_agent_has_an_explicit_model_outcome` in `tests/skills/test_model_alias_policy.py` fails for a file without one ([section 4.1](#41-anatomy-of-an-agent-file)).
- Say in the body what the agent must not do and what it returns. The body is the agent's system prompt and the agent does not see your conversation ([section 4.1](#41-anatomy-of-an-agent-file)). The body of `src/superclaude/agents/finding-grader.md` says "Do not read any file" and has a `## Reply format` section.
- When you add an agent, add its body pin to the `_BODY_SHA256` table of `tests/agents/test_agent_frontmatter_policy.py` ([section 4.1](#41-anatomy-of-an-agent-file)).

**Do not**:

- Let one agent both coordinate and do the work. `src/superclaude/agents/debate-orchestrator.md` coordinates the adversarial pipeline and says "Never participate in debates or advocate for any variant" ([section 4.2](#42-agent-patterns)).
- Leave the only statement of when to use the agent in its body. Claude chooses by `description`, and the page says the body "only loads when that subagent runs" (fetched 2026-12-23).
- Treat body headings such as `## Boundaries`, `## Outputs` or `## Tools` as required. No test in `tests/agents/` requires them, and many real agents do not have them ([section 4.1](#41-anatomy-of-an-agent-file)).

### 9.3 Skill Design

**Do**:

- Keep the protocol in `SKILL.md` and the interface in the command when a command stands in front of the skill. The Activation section of `src/superclaude/commands/brainstorm.md` says the full behavioral specification is in the protocol skill. A skill does not need a command ([section 1.2](#12-command-skill-and-agent)).
- Aim for Claude Code's advice: "Keep `SKILL.md` under 500 lines." ([skills page](https://code.claude.com/docs/en/skills), fetched 2026-12-23). It is advice, not a rule ([section 5.4](#54-size-and-the-refs-pattern)).
- Move detail to `refs/` files and say in `SKILL.md` when each one is loaded. `src/superclaude/skills/sc-implement-protocol/SKILL.md` names its refs near the top and says when each one is loaded.
- Put the key use case first in `description`. The skills page says the combined `description` and `when_to_use` text is truncated in the skill listing (fetched 2026-12-23).
- Pre-approve only the tools the skill needs. `allowed-tools` pre-approves, it does not restrict, and a Bash pattern such as `Bash(git *)` names only the matching commands. To block a tool, use `disallowed-tools` or a permission rule ([section 5.3](#53-pre-approving-and-blocking-tools)).
- Define input contracts with STOP and WARN conditions. `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` has `## Required Input (STOP if missing)`.
- Define a return contract so another skill can use the result. The same file has `## Output Contract` ([section 5.5](#55-input-and-return-contracts)).
- Load refs per wave, never all at the start. `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` says "Refs are loaded **per-wave**, never pre-loaded."
- Test a skill on realistic prompts. The skills page says "To know a skill is working, measure separately whether Claude invokes it on the prompts it should, and whether the output matches what you expect when it does." (fetched 2026-12-23).
- Write the worker contract on every outcome (WC-4, [section 7.7](#77-orca-orchestration-commands-as-workers)).
- Follow the WC-4 two-case rule for the skill's own contract file, as this guide's convention ([section 7.7](#77-orca-orchestration-commands-as-workers)).
- Split long blocking Bash waits (WC-10, [section 7.7](#77-orca-orchestration-commands-as-workers)).

**Do not**:

- Pre-load all refs at skill invocation. It gives up the saving that `refs/` exists for.
- Count a short `allowed-tools` list as a limit on what the skill can do. Tools that are not listed still run under the user's permission settings ([section 5.3](#53-pre-approving-and-blocking-tools)).
- Call `AskUserQuestion` or end on a question under `--unattended` (WC-2, [section 7.7](#77-orca-orchestration-commands-as-workers)).
- Write a fixed shared output path or a single-owner shared file under `--unattended` (WC-11, [section 7.7](#77-orca-orchestration-commands-as-workers)).

### 9.4 Error Handling

A skill that can stop, or lose part of its work, says what happens in each case. No test requires every skill to have such a section and no heading is fixed. `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` uses a table with the columns Scenario, Behavior and Fallback, and `src/superclaude/skills/sc-adversarial-protocol/SKILL.md` uses a yaml block under the heading `## Error Handling Matrix (FR-006)`. Copy the form of the skill closest to yours.

The block shows three rows of the table in `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, not the whole file.

```markdown plain
## Error Handling

| Scenario | Behavior | Fallback |
|----------|----------|----------|
| `auggie` missing | STOP at Wave 0 with install hint | None |
| Auggie chunk fails after retry | Continue with remaining chunks; status `partial`; note in audit and report header | Findings from successful chunks still produced |
| `gh pr review` post fails | Save the body to `<output-dir>/REVIEW.md`, surface the path to the user, status `partial` | None |
```

Read the rows as three habits. A STOP names the wave where it happens and gives a hint. A partial outcome sets status `partial` and says so in the report. The Fallback column says what is still produced. Under `--unattended` the worker contract is also written on every outcome (WC-4, [section 7.7](#77-orca-orchestration-commands-as-workers)).

### 9.5 Anti-Patterns

| Anti-Pattern | Problem | Solution |
|-------------|---------|----------|
| A `SKILL.md` that holds every detail | The skills page says the rendered `SKILL.md` "stays there across later turns", so every line costs context (fetched 2026-12-23) | Keep the protocol in `SKILL.md` and move detail to `refs/` ([section 5.4](#54-size-and-the-refs-pattern)) |
| An `allowed-tools` list treated as a limit | It only pre-approves. Tools that are not listed still run under the user's permission settings | List only the tools the skill needs. To block a tool, use `disallowed-tools` or a permission rule ([section 5.3](#53-pre-approving-and-blocking-tools)) |
| An agent that orchestrates AND executes | `src/superclaude/agents/debate-orchestrator.md` coordinates and never takes part in the debates it coordinates | Separate an orchestrator from the workers ([section 4.2](#42-agent-patterns)) |
| A command without a Boundaries section | A reader cannot tell where the command stops | Add the Will and Will Not lists, as `src/superclaude/commands/brainstorm.md` does |
| Pre-loading all refs | The refs are read although no step needs them | Load refs per wave, on demand |
| A `src/superclaude/` path that points at another primitive, inside an installed file | The path does not exist in other projects | Use the installed path and accept the project `.claude/` copy ([section 1.5](#15-path-rules-for-primitives)) |
| A command listed in no routing table | `/sc:recommend` takes the steps and mandatory flags of a workflow from a routing row. A command listed in neither table can only be found by live enumeration | Add the command to a job row, or to the "Other commands" table, in `src/superclaude/core/HOW-WE-WORK.md` ([section 3.6](#36-registering-a-new-command)) |
| A step that waits for a human under `--unattended` | WC-2 forbids the question, so the step has no allowed outcome and the worker cannot finish it | Resolve each gate by a documented default, a caller flag or blocked (WC-2, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| An Orca call inside a command or skill | Commands contain no Orca calls, and fan-out that needs Orca records is split into separate Tasks by the coordinator | Leave fan-out to the coordinator; WC-8 bars `worker-start`, `dispatch` and `task-create` ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| A worker contract written only on success | A worker with no contract is reported as failed (WC-5) | Write it on every outcome (WC-4, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| Reusing `status` for the worker outcome | It clashes with the values existing contracts already give `status` | Use `worker_status` under the WC-4 two-case rule ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| One long blocking Bash wait | The worker session cannot heartbeat during it | Split it into waits within the WC-10 limit ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| A fixed shared output path | Two workers in one worktree overwrite each other's files | Use a timestamp or the slug the coordinator passes, plus the Task's own report directory (WC-11, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| Copying the contract into a command | The copies drift from the contract | Point to `~/.claude/WORKER-CONTRACT.md` ([section 7.7](#77-orca-orchestration-commands-as-workers)) |

---

