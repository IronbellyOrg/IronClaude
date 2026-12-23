## 5. Skills Deep Dive

### 5.1 Anatomy and Naming of a Skill

A skill is a folder that holds a `SKILL.md` file. The file is the protocol: the steps, the rules and the return contract. A command (see [section 3](#3-commands-deep-dive)) hands work over to a skill, and [section 1.2](#12-command-skill-and-agent) shows how command, skill and agent fit together. Only some skills have the extra subfolders below, and which ones a skill needs is up to its author.

```text plain
src/superclaude/skills/sc-<name>-protocol/
  SKILL.md        the protocol
  refs/           detail the protocol loads when a step needs it
  rules/          rule files (only some skills have them)
  scripts/        helper scripts the skill runs
  templates/      output templates
```

Most skills follow one naming form. The folder is `sc-<name>-protocol`, the frontmatter `name` is `sc:<name>-protocol`, and the command `<name>` activates the skill with the line `> Skill sc:<name>-protocol`. A real pair: the folder `sc-cleanup-audit-protocol` has `name: sc:cleanup-audit-protocol`, and `src/superclaude/commands/cleanup-audit.md` ends its Activation section with `> Skill sc:cleanup-audit-protocol`. The name in that line must equal the skill's `name` exactly. Write every new skill in this form.

Six skills do not follow it. They are listed here so you do not copy them by accident.

| Folder | Frontmatter `name` | What differs |
|--------|--------------------|--------------|
| `ccsession-tag` | `ccsession-tag` | Retired. Its frontmatter sets `user-invocable: false` and `disable-model-invocation: true`, so nobody can start it. |
| `confidence-check` | `Confidence Check` | A stand-alone check that Claude picks from its description. The name has capital letters and a space. |
| `sc-bare-review` | `sc-bare-review` | Delegate-only, with no slash command. The name has no colon and no `-protocol` ending. |
| `sc-crash-recovery` | `sc-crash-recovery` | A stand-alone skill that Claude picks from its description. No colon, no `-protocol` ending. |
| `sc-recommend` | `sc-recommend` | No colon and no `-protocol` ending. Its command `recommend` activates it with `> Skill sc-recommend`, which matches the `name`. |
| `sc-spec-panel-stoprule-protocol` | `sc-spec-panel-stoprule-protocol` | The folder has the protocol form but the `name` uses a hyphen where the form uses a colon. The command's Activation line reads `> Skill sc:spec-panel-stoprule-protocol`, which is not this `name`. |

The installer decides by the folder name. It removes only the `sc-` prefix, never a `-protocol` ending, so a skill whose folder ends in `-protocol` is always installed. A skill named `sc-<name>` is not installed when the command `<name>.md` exists and does not activate it by name (`src/superclaude/cli/install_skills.py`). The installed copy lives in `~/.claude/skills/<name>/`.

### 5.2 SKILL.md Frontmatter

Claude Code reads the frontmatter only when the opening `---` is the first line of the file. If the YAML between the two `---` lines does not parse, the skill still loads with no fields set. Claude Code also "ignores a field it doesn't recognize without reporting an error" (https://code.claude.com/docs/en/skills, fetched 2026-12-22), so a misspelled key fails silently. Write each key exactly as the table shows it, hyphens included.

The skill with the fullest frontmatter in this repository is `sc-cleanup-audit-protocol`. Its first lines are the real form to copy from. The block shows only the frontmatter, not the whole file.

```yaml plain
---
name: sc:cleanup-audit-protocol
description: "Multi-pass read-only repository audit producing evidence-backed cleanup recommendations"
category: utility
complexity: high
mcp-servers: [litellm, codegraph, context7]
personas: [analyzer, architect, devops, qa, refactorer]
allowed-tools: Read, Grep, Glob, Bash(git *), Bash(wc *), Bash(find *), Bash(du *), TodoWrite, Task, Write, mcp__codegraph__codegraph_status, mcp__codegraph__codegraph_callers, mcp__codegraph__codegraph_files
argument-hint: "[target-path] [--pass surface|structural|cross-cutting|all] [--batch-size N] [--focus infrastructure|frontend|backend|all]"
---
```

A smaller skill needs far less. Claude Code makes every key optional and recommends `description`. The minimal skill in [section 2.2](#22-create-a-minimal-skill) has `name`, `description` and `allowed-tools` only. The keys fall into two groups, and the Authority column says who defines each one.

**Keys that Claude Code defines.** These are the ones the skills here use. Claude Code has more keys than these (for example `disallowed-tools`, `when_to_use`, `context`, `hooks` and `paths`); the skills page lists them all.

| Key | What Claude Code does with it | Used here by | Authority |
|-----|-------------------------------|--------------|-----------|
| `name` | The command name shown in the `/` menu. It defaults to the directory name. | Every skill | Claude Code skills page |
| `description` | What the skill does and when to use it. Claude uses it to decide when to apply the skill. | Every skill | Claude Code skills page |
| `allowed-tools` | Tools Claude can use without asking permission once the skill is invoked (see section 5.3). | Every skill except `ccsession-tag` and `confidence-check` | Claude Code skills page |
| `argument-hint` | A hint shown during autocomplete for the expected arguments. | Skills that back a command with flags, such as `sc-cleanup-audit-protocol` | Claude Code skills page |
| `disable-model-invocation` | When `true`, Claude does not load the skill on its own. | `ccsession-tag` | Claude Code skills page |
| `user-invocable` | When `false`, only Claude can invoke the skill and the `/` menu hides it. | `ccsession-tag` | Claude Code skills page |
| `model` | The model for the turn when you run the skill with `/name`. | `sc-bare-review` (`model: sonnet`) | Claude Code skills page |
| `metadata` | A free-form map for your own tooling. Claude Code does not act on its contents. | `sc-crash-recovery` (`type: workflow`) | Claude Code skills page |

**Keys that only this repository uses.** None of these is in the Claude Code table, so Claude Code ignores them. They are notes for the people who write and read the skill. This guide does not name any program that reads them; search the code before you rely on one doing so.

| Key | What it records | Example | Authority |
|-----|-----------------|---------|-----------|
| `category` | A functional group | `category: utility` in `sc-cleanup-audit-protocol` | This repository's own convention |
| `complexity` | A size label | `complexity: high` in `sc-cleanup-audit-protocol` | This repository's own convention |
| `mcp-servers` | The MCP servers the skill expects to use | `[litellm, codegraph, context7]` in `sc-cleanup-audit-protocol` | This repository's own convention |
| `personas` | The personas involved | `[analyzer, architect, devops, qa, refactorer]` in `sc-cleanup-audit-protocol` | This repository's own convention |
| `version` | A version label of the skill | `version: 1.0.0` in `sc-reflect-protocol` | This repository's own convention |

Many skills put the same notes in an HTML comment under the frontmatter instead. `src/superclaude/skills/sc-sweep-protocol/SKILL.md` has one that opens with `Extended metadata (for documentation, not parsed)` and lists `category`, `complexity` and `mcp-servers`. Both forms are only notes.

### 5.3 Pre-approving and Blocking Tools

`allowed-tools` pre-approves tools. It does not restrict them. The Claude Code skills page (https://code.claude.com/docs/en/skills, fetched 2026-12-22) says the field lists "Tools Claude can temporarily use without asking permission once this skill is invoked", and that "Claude can still call tools that aren't listed, under your permission settings." A tool missing from `allowed-tools` is not blocked. It goes through your normal permission settings, as it would without the skill.

The grant has limits that the page states. In the main conversation it clears when you send a message after the turn that invoked the skill ends. In auto mode the classifier can still block a Bash command that the list names. An organization that sets `allowManagedPermissionRulesOnly` makes Claude Code ignore `allowed-tools` in project and personal skills.

To block a tool while a skill is active, use `disallowed-tools`. The page describes it as "Tools whose calls Claude Code denies while this skill is active." Without `context: fork` the block holds for the rest of the turn in which the skill was invoked. To block tools for every skill and prompt, add deny rules to your permission settings instead. No skill in this repository sets `disallowed-tools` in its frontmatter, so a skill here that must never write relies on its own instructions and on your permission settings.

Entries in the list take three forms.

| Form | What it names | Real example |
|------|---------------|--------------|
| A tool name | One Claude Code tool | `Read, Grep, Glob` |
| A Bash pattern | Bash commands that match the pattern | `Bash(git *)` and `Bash(wc *)` in `sc-cleanup-audit-protocol` |
| An MCP tool name | One tool of an MCP server, by its full name | `mcp__codegraph__codegraph_callers` in `src/superclaude/skills/sc-task-protocol/SKILL.md` |

Two habits follow from this. List only the tools the skill needs, because everything listed runs without a prompt. And do not call a short list a safety limit: a skill that must not modify files says so in its instructions and in your permission settings, since leaving `Edit` out of `allowed-tools` only means `Edit` is not pre-approved. `ccsession-tag` and `confidence-check` have no `allowed-tools` line at all, so they pre-approve nothing.

The page warns that Claude Code applies a project skill's `allowed-tools` even in a `-p` run in a folder you have never trusted, so read the list of any skill that a repository ships before you run Claude Code there.

### 5.4 Size and the refs/ Pattern

Size matters because of how a skill is loaded. The page says that when a skill is invoked, "the rendered `SKILL.md` content enters the conversation as a single message and stays there across later turns." Every line of `SKILL.md` therefore costs context for the rest of the conversation. The description is loaded earlier, so Claude knows the skill exists, and the page caps the combined `description` and `when_to_use` text at 1,536 characters in the skill listing.

Claude Code gives this advice: "Keep `SKILL.md` under 500 lines. Move detailed reference material to separate files." (https://code.claude.com/docs/en/skills, fetched 2026-12-22). It is advice. Aim for it in new work.

Some skills here are much longer. `sc-adversarial-protocol`, `sc-reflect-protocol` and `sc-troubleshoot-protocol` are the long ones. Treat them as exceptions, not as models. To see current sizes, run this from the repository root.

```bash plain
wc -l src/superclaude/skills/*/SKILL.md | sort -n
```

The refs/ pattern is how a skill stays short. The main file holds what to do and when. A `refs/` file holds one body of detail, such as a scoring method, a ledger format or a retry procedure. The main file names each ref and says when to load it, so the ref is read only when a step needs it. The page gives the same advice: "Reference supporting files from `SKILL.md` so Claude knows what each file contains and when to load it". Two real examples show the shape. `sc-auggie-review-protocol` states "Refs are loaded **per-wave**, never pre-loaded." (its `SKILL.md`, in the wave section). `sc-implement-protocol` says it in two lines near the top of its `SKILL.md` (shortened here).

```markdown plain
Load `refs/ledger.md` for ledger I/O and resume. Also load `refs/retry.md` when A2 (the Q5 fix pass) still fails review, or when resume finds a `retry` or `halt` record in the ledger.
Also load `refs/commit-step.md` when `--commit-tasks` is present or a `commits.md` exists in the ledger directory; otherwise never.
```

A ref is read from the installed copy, so inside a skill name it as `~/.claude/skills/<skill-name>/refs/<file>.md`, and accept the project copy under `.claude/skills/` too (see [section 1.5](#15-path-rules-for-primitives)). `confidence-check` is the plainest skill: one `SKILL.md` and a small script, with no `refs/` folder.

### 5.5 Input and Return Contracts

A skill that a command hands work to says what it needs and what it gives back. There is no fixed heading for either. Real skills use `## Required Input (STOP if missing)`, `## Input Contract`, `## Return Contract` and `## Output Contract`, so search for the words rather than one heading. The shape is the same in each. This skeleton shows it; it is not a copy of any one skill.

```markdown plain
## Required Input (STOP if missing)

- `<flag or argument>`: what it is, and what happens when it is missing

**STOP** if: <conditions that end the run before any work>
**WARN (proceed)** if: <conditions that only get a notice>

## Return Contract

| Field | Type | Description |
|-------|------|-------------|
| `status` | string | `success`, `partial`, `failed` |
| `report_path` | string | Where the main deliverable is |
```

`sc-auggie-review-protocol` is a real instance. Its `## Required Input (STOP if missing)` has a table of target modes, a STOP list and a WARN list, and its `## Output Contract` is a field table that starts with `status` and `report_path`. The status values differ between skills: `sc-brainstorm-protocol` writes its contract to `return-contract.yaml` and adds `dry-run`. Read the skill you integrate with instead of assuming the set.

Under `--unattended` a second contract applies, the worker contract. It is rule WC-4 in the section "Command-side rules" of `~/.claude/WORKER-CONTRACT.md` (the repository copy is `src/superclaude/core/WORKER-CONTRACT.md`). The command writes `<report-dir>/return-contract.yaml` on every outcome. Its status key is `worker_status`, with the values `succeeded`, `partial`, `failed` and `blocked`. The key is not `status`, because existing skill contracts already use `status` with other values. A command whose own contract is already `return-contract.yaml` in that directory keeps its fields and adds the worker fields beside them. Where its own contract lives elsewhere, the worker contract lists that file in `artifacts`. A skill's own `success` maps to `succeeded`. The skill follows the `## Unattended mode` section of its command, and states its own unattended outcome beside the step it changes: `sc-task-protocol` says that under `--unattended` every FULL STOP resolves as blocked, with the question in `blocked_question`. [Section 7.7](#77-orca-orchestration-commands-as-workers) explains the worker rules.

### 5.6 Skill-Authoring Checklist

Use this list when you create or change a skill.

- [ ] The folder is `sc-<name>-protocol` and the frontmatter `name` is `sc:<name>-protocol`. If the skill backs a command, the command's `> Skill sc:<name>-protocol` line equals that `name` exactly.
- [ ] The frontmatter starts on line 1 and parses, and the keys are spelled as in section 5.2.
- [ ] `description` says what the skill does and when to use it, because Claude uses it to decide when to apply the skill.
- [ ] `allowed-tools` lists only the tools the skill needs, as a pre-approval (section 5.3). If a tool must be blocked, use `disallowed-tools` or a permission rule.
- [ ] A skill that starts subagents lists the tool that does so (`Task`, or `Agent` in some skills) and names the agent it delegates to.
- [ ] The skill says what it does and what it will not do. The minimal skill in [section 2.2](#22-create-a-minimal-skill) uses `## Purpose`, `## Will Do` and `## Will Not Do`; many skills here use other headings, so the content matters more than the headings.
- [ ] `SKILL.md` holds the protocol and aims for Claude Code's advice of 500 lines (section 5.4). Detail goes to `refs/`, and `SKILL.md` says when each ref is loaded.
- [ ] The input contract has STOP and WARN conditions, and the return contract lists its fields (section 5.5).
- [ ] No hardcoded `src/superclaude/...` path tells an agent to read or verify another primitive. Use the installed `~/.claude/...` path and accept the project `.claude/` copy too ([section 1.5](#15-path-rules-for-primitives)).
- [ ] The command in front of the skill, if there is one, holds the interface only. A skill may also exist with no command ([section 1.2](#12-command-skill-and-agent)).
- [ ] A routing row exists in `src/superclaude/core/HOW-WE-WORK.md` when people should find the work through the routing guide.
- [ ] Worker eligibility is decided: the command either runs as a worker or is on the list of commands that never run as workers ([section 7.7](#77-orca-orchestration-commands-as-workers)).
- [ ] Every step that waits for a person has an unattended resolution: a default, a caller flag, or a blocked outcome, listed in the command's `## Unattended mode` section (WC-2).
- [ ] The worker contract is written on every outcome, and the skill's own contract file follows the WC-4 two-case rule (section 5.5).
- [ ] The skill never calls `worker-start`, `dispatch` or `task-create` (WC-8).
- [ ] Outward actions are off under `--unattended`, and so are the skill's own commit step and its `.dev/tasks` staging step (WC-9).
- [ ] No single blocking Bash wait is longer than 4 minutes (WC-10, section "Command-side rules" of `~/.claude/WORKER-CONTRACT.md`).
- [ ] Default write paths carry a timestamp or the caller's slug, and no single-owner shared file is written under `--unattended` (WC-11).
- [ ] A nested `/sc:` call under `--unattended` follows the nested propagation rule of the worker contract: it passes `--unattended` and its own report directory under `<report-dir>/nested/`.

