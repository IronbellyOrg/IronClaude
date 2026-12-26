# Contributing Context Files to SuperClaude Framework 🛠️

Welcome to SuperClaude Framework development! This guide provides everything you need to contribute context files and behavioral instructions that enhance Claude Code through structured prompts and MCP server integration.

**Project Purpose**: SuperClaude provides Claude Code with structured context files and behavioral instructions. We're building the next generation of AI-assisted development through intelligent prompt engineering.

> **New team members: file an issue; do not open a pull request that changes a skill, command or agent yet.** The rule, the searches to run first, and what a future change will need are in [HOW-WE-WORK, section 4](../../src/superclaude/core/HOW-WE-WORK.md#4-rules-everyone-follows). The rest of this page is maintainer reference.

## Table of Contents

1. [Development Setup](#development-setup) - Prerequisites and environment
2. [Architecture Overview](#architecture-overview) - System components and design
3. [Context File Guidelines](#context-file-guidelines) - Standards and practices
4. [Development Workflow](#development-workflow) - Git workflow and submissions
5. [Contributing to Components](#contributing-to-components) - Agents and commands
6. [File Validation](#file-validation) - Quality assurance
7. [Getting Help](#getting-help) - Support and resources

## Development Setup

### Prerequisites

**Required:**

- Python 3.10+ and uv
- Git for version control
- Claude Code installed and working
- Node.js 18+ (for npm-based MCP servers; Auggie needs 20+)

**Environment Setup:**

```bash
# Clone the IronClaude repository (same as the Development Installation method)
git clone https://github.com/IronbellyOrg/IronClaude
cd IronClaude

# Create the virtual environment and install in development mode
# (see the Development Installation method in docs/getting-started/installation.md)
uv venv
make install

# Test the CLI
uv run superclaude --help

# Copy commands, agents, skills, hooks and core files into ~/.claude/
uv run superclaude install
```

**Validation Check:**

```bash
# Verify Python version
python3 --version  # Should be 3.10+

# Check Node.js for MCP configuration
node --version     # Should be 18+ (20+ if you install Auggie)

# Test Claude Code integration
ls ~/.claude/      # Should show Claude Code directory
```

## Architecture Overview

### Framework Structure

SuperClaude is a **Context-Oriented Configuration Framework** - not executing software, but instruction files that Claude Code reads to modify its behavior.

```text
IronClaude/
├── src/superclaude/       # Framework components (the source of truth)
│   ├── core/             # CLAUDE.md, HOW-WE-WORK.md, RULES.md, PRINCIPLES.md
│   ├── agents/           # Specialist agent definitions
│   ├── commands/         # /sc: command files (behavioral instructions)
│   ├── skills/           # Skill packages (SKILL.md + refs, rules, templates, scripts)
│   ├── modes/            # Mode files (MODE_*.md); not installed by superclaude install
│   ├── mcp/              # MCP server docs (MCP_*.md) and configs/
│   ├── hooks/            # Hook scripts and hooks.json
│   ├── rules/            # Rule groups core/, contextual/, prompts/
│   ├── templates/        # Document and workflow templates
│   ├── output-styles/    # pragmatic.md and the generated pragmatic-helper.md
│   ├── pr_submit/        # The pure decision core of /sc:pr-submit (merge guard, state machine)
│   └── cli/              # superclaude CLI, including the install_*.py installers
├── docs/                 # Documentation (what you're reading)
└── tests/                # pytest suite (`make test`); one folder per subsystem
```

**Key Concepts:**

- **Context Files**: .md instruction files that guide Claude Code behavior
- **Agents**: Domain specialists (e.g., security-engineer.md, python-expert.md)
- **Commands**: Workflow patterns (e.g., implement.md, analyze.md)
- **MCP Integration**: Configuration for Model Context Protocol servers

### How It Works

```text
User Input → Claude Code → Reads SuperClaude Context → Modified Behavior → Enhanced Output
```

1. User types `/sc:implement "auth system"` **in Claude Code conversation** (not terminal)
2. Claude Code reads `~/.claude/commands/sc/implement.md` (installed from `src/superclaude/commands/implement.md`)
3. Claude may delegate to a specialist agent such as security-engineer (the command itself names none)
4. Context7 MCP provides authentication patterns
5. Claude generates complete, secure implementation

## Context File Guidelines

> Maintainer reference. New team members file an issue first; see [HOW-WE-WORK, section 4](../../src/superclaude/core/HOW-WE-WORK.md#4-rules-everyone-follows).

### File Organization

**Context Files (`.md`):**

- Write clear, actionable instructions for Claude Code
- Use frontmatter metadata for configuration
- Follow existing patterns and naming conventions
- Test instructions produce expected behaviors

**Installation Scripts (`.py`):**

- Follow PEP 8 style guidelines
- Include docstrings for functions and classes
- Add type hints where beneficial
- Focus on file copying and configuration

**Example Agent Structure:**

```markdown
---
name: new-specialist
description: Brief description of expertise
category: specialized|architecture|quality
model: inherit
---

# Agent Name

## Triggers
- Keywords that activate this agent
- File types that trigger activation

## Behavioral Mindset
Core philosophy and approach

## Focus Areas
- Domain expertise area 1
- Domain expertise area 2

## Key Actions
1. Specific behavior pattern
2. Problem-solving approach
```

### Context File Standards

**Structure Requirements:**

- Clear, actionable instructions for Claude Code
- Specific triggers and activation patterns
- Examples demonstrating usage
- Boundaries defining scope

**Quality Standards:**

- Instructions are testable in Claude Code conversations
- Examples produce expected behavioral changes
- Clear activation triggers and context patterns
- Professional language and formatting

## Development Workflow

> Maintainer reference. New team members file an issue first; see [HOW-WE-WORK, section 4](../../src/superclaude/core/HOW-WE-WORK.md#4-rules-everyone-follows).

### Git Workflow

1. **Fork and Clone:**

   ```bash
   # Work on a branch of the IronClaude repository:
   git clone https://github.com/IronbellyOrg/IronClaude
   cd IronClaude
   ```

2. **Create Feature Branch:**

   Name the branch as [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md), section "Worktrees and branches", says.

   ```bash
   git checkout -b <login>/issue-<N>-<words>
   # Edit the source of truth under src/superclaude/ (never the .claude/ dev copies)
   # Copy skills, agents, commands, hooks, templates and output styles into .claude/ for local testing
   # (it stops when src/superclaude/output-styles/pragmatic-helper.md is out of date; regenerate it with
   # `uv run python src/superclaude/cli/pragmatic_helper.py --write`)
   make sync-dev
   # Confirm src/superclaude/ and .claude/ match (exits 1 on drift)
   make verify-sync
   # Stage the paths you changed by name
   git add src/superclaude/agents/your-agent.md tests/your-area/
   git commit -m "feat: descriptive commit message"
   ```

   Stage only the paths you changed. Never stage `.claude/` contents: they are gitignored copies made by `make sync-dev`, and only `.claude/settings.json` is tracked. If `git add` asks for `-f` on a `.claude/` path, stop and make the change under `src/superclaude/` instead.

3. **Submit Pull Request:**

   Follow workflow 3.11 in [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md): push only after approval, then open the PR with `/sc:pr-submit --monitor 3`. Fallback when `/sc:pr-submit` cannot run: `gh pr create --repo IronbellyOrg/IronClaude`.

   ```bash
   git push origin <login>/issue-<N>-<words>
   ```

   Then, in Claude Code:

   ```text
   /sc:pr-submit --monitor 3 --head <login>/issue-<N>-<words> --title "..." --body "..."
   ```

   A pull request into the release, staging or development branch (`master`, `staging`, `integration`; the roles are named in `.github/branch-roles.conf`, and the staging branch was not on origin at tag `v6.4.0`) needs one approving review before it can merge. You cannot approve your own pull request, so ask a second person with write access; a push after the approval voids it, so push your fixes before you ask. A change to `.github/issue-watch-approvers/` or `.github/CODEOWNERS` needs the code owner's review. See [Branch Protection](branch-protection.md).

### Pull Request Template

> The template GitHub shows on new pull requests is [.github/PULL_REQUEST_TEMPLATE.md](../../.github/PULL_REQUEST_TEMPLATE.md); the example below is an illustration only.

```markdown
# Pull Request

## Scope in one line

Show the new pull request template sections in the contributing guide example.

## Look at first

docs/developer-guide/contributing-code.md, section Pull Request Template: the example block.

## Changed areas

| Area | Files or directories | What changed |
|---|---|---|
| docs | docs/developer-guide/contributing-code.md | Example block rewritten for the new template |

## Verification

| Check | Result | Label | Evidence or reason |
|---|---|---|---|
| The example's headings equal the template's first seven | ran | VERIFIED | diff of the two heading lists printed nothing |
| uv run pytest tests/core -q | not applicable | VERIFIED | Docs-only change; no test reads this file |

## How this meets the acceptance criteria

| Criterion | Met | Where shown, or why not |
|---|---|---|
| The guide example shows the new sections | yes | contributing-code.md, section Pull Request Template |

## Related Issues

Closes #N

## Changes

- Rewrote the example block to follow the new template.
```

The example stops at Changes; the skill, command or agent section, the checklist, Screenshots and Notes follow as in the template.

### Code Review Process

**Manual Review:**

- Context file clarity and effectiveness
- Agent/command logic and triggers
- Documentation accuracy and completeness
- Integration with existing components
- Claude Code behavioral testing results

## Contributing to Components

> Maintainer reference. New team members file an issue first; see [HOW-WE-WORK, section 4](../../src/superclaude/core/HOW-WE-WORK.md#4-rules-everyone-follows).

### Adding New Agents

**Agent Development Process:**

1. Identify domain expertise gap
2. Create agent file in `src/superclaude/agents/`
3. Define triggers, behaviors, and boundaries
4. Test with various Claude Code scenarios
5. Document usage patterns and examples

Every agent file must state a `model:` line (`inherit` is the usual choice); `tests/skills/test_model_alias_policy.py` fails an agent without one. The three Artifact tools stay out of reach of an agent in one of two ways: a `tools:` list that does not name them, or a `disallowedTools: Artifact, ArtifactComments, ArtifactData` line. The second form belongs to the 17 named agents only, and `tests/agents/test_agent_frontmatter_policy.py` fails when any other agent adds it, so a new agent uses a `tools:` list as in the template below.

**Agent Template:**

```markdown
---
name: agent-name
description: Domain expertise description
category: specialized
tools: Read, Write, Edit, Bash
model: inherit
---

# Agent Name

## Triggers
- Specific keywords: domain, expertise, area
- File patterns: *.domain, specific frameworks
- Complexity indicators: architectural decisions

## Behavioral Mindset
- Focus on domain best practices
- Systematic approach to problem-solving
- Quality and security considerations

## Focus Areas
- Core domain expertise
- Related technical areas
- Integration patterns

## Key Actions
1. Analyze requirements within domain context
2. Apply domain-specific best practices
3. Coordinate with related specialists
4. Validate solutions meet domain standards
```

### Adding New Commands

**Command Structure:**

````markdown
---
name: command-name
description: Command purpose
category: workflow|utility|analysis
complexity: basic|standard|advanced   # existing commands also use enhanced, low, moderate, high and meta; no test in tests/ checks the value
mcp-servers: [context7]
personas: [architect, engineer]
---

# /sc:command-name

## Triggers
- When to use this command
- Context indicators

## Usage
Type in Claude Code conversation:

```text
/sc:command-name [target] [--options]
```

**Note**: This is a context trigger pattern, not a terminal command.

## Workflow Pattern
1. Initial analysis
2. Processing steps
3. Validation and output

## Examples
Practical usage examples
````

## File Validation

### Context File Validation

**Manual Validation Process:**

1. Install development version in Claude Code
2. Test agent/command activation triggers in Claude Code conversations
3. Verify behavioral modifications occur as expected
4. Validate context file structure and formatting
5. Test edge cases and error conditions

**Validation Checklist:**

- [ ] Context files use valid markdown syntax
- [ ] Triggers activate correctly in Claude Code
- [ ] Behavior matches documentation
- [ ] No conflicts with existing components
- [ ] Examples produce expected results in Claude Code conversations
- [ ] No hardcoded `src/superclaude/...` path tells an agent to read another primitive; use `~/.claude/...` and also accept the project `.claude/` copy (see "Path rules for primitives" in the Commands/Skills/Agents developer guide)

### File Structure Validation

```bash
# Check file structure
find ~/.claude -name "*.md" | head -10

# Verify context file format
head ~/.claude/agents/python-expert.md

# List the @ imports in the installed CLAUDE.md (expect @BASH_INSPECTION_POLICY.md)
grep '^@' ~/.claude/CLAUDE.md
```

## Getting Help

### Development Support

**Documentation:**

- [Technical Architecture](technical-architecture.md) - System design details
- [Verification Guide](testing-debugging.md) - File validation procedures

**Community Channels:**

- GitHub Issues: Bug reports and feature requests
- GitHub Discussions: Development questions and ideas
- Pull Request Reviews: Context file feedback and collaboration

**Code Review Guidelines:**

- Provide constructive, specific feedback
- Test changes locally when possible
- Focus on maintainability and clarity
- Respect contributor efforts and learning

### Issue Reporting

> Maintainer reference. New team members file an issue first; see [HOW-WE-WORK, section 4](../../src/superclaude/core/HOW-WE-WORK.md#4-rules-everyone-follows).

**Bug Reports:**

1. Describe expected vs actual behavior in Claude Code
2. Provide steps to reproduce with context triggers
3. Include environment details and file versions
4. Share relevant context file configurations

**Feature Requests:**

1. Explain the behavioral enhancement being proposed
2. Describe how users would benefit
3. Consider integration with existing context patterns
4. Provide usage examples

## Contributing Guidelines Summary

### Do's

✅ **Follow existing patterns and conventions**
✅ **Test context files thoroughly with Claude Code**
✅ **Write clear, actionable behavioral instructions**
✅ **Provide working examples**
✅ **Focus on user experience improvements**
✅ **Coordinate with related components**

### Don'ts

❌ **Don't break existing functionality**
❌ **Don't add untested context modifications**
❌ **Don't ignore style guidelines**
❌ **Don't create overly complex behavioral patterns**
❌ **Don't duplicate existing functionality**

### Quality Standards

**Context Files:**

- Clear activation triggers
- Specific behavioral instructions
- Practical examples
- Defined scope boundaries

**Documentation:**

- Accurate and up-to-date
- Working context examples
- Clear navigation structure
- Accessibility considerations

## License and Attribution

**MIT License**: SuperClaude Framework is licensed under the MIT License, providing maximum freedom for use, modification, and distribution.

By contributing to SuperClaude Framework, you agree that your contributions will be licensed under the same MIT License. You retain copyright to your contributions while granting the project perpetual rights to use, modify, and distribute your context files.

## Acknowledgments

SuperClaude Framework exists because of the collaborative effort of developers, users, and contributors who believe in advancing AI-assisted development. Every bug report, feature suggestion, documentation improvement, and context file contribution makes the framework better for everyone.

Your expertise and perspective make SuperClaude Framework better. Whether you're improving context files, adding features, or helping other users, every contribution advances the goal of more effective AI-assisted development.

---

**Welcome to the SuperClaude Framework contributor community!** Your contributions help build the future of AI-assisted development through intelligent context and behavioral programming.
