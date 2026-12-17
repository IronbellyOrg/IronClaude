# SuperClaude Framework Developer Guide

A documentation suite for understanding and extending the SuperClaude Context-Oriented Configuration Framework.

## Documentation Overview

This Developer Guide provides documentation for understanding SuperClaude's context architecture and how to extend it:

### [Contributing Code Guide](contributing-code.md)

**Purpose**: Guidelines for contributing context files and framework improvements  
**Audience**: Contributors and framework maintainers  
**Key Topics**: Adding context files, naming conventions, documentation standards

### [Context Architecture Guide](technical-architecture.md)

**Purpose**: Understanding how context files work and are structured  
**Audience**: Anyone wanting to understand or extend SuperClaude  
**Key Topics**: Context file structure, import system, agent/command patterns

### [Verification & Troubleshooting Guide](testing-debugging.md)

**Purpose**: Verifying installation and troubleshooting context file issues  
**Audience**: Users and maintainers  
**Key Topics**: File verification, common issues, diagnostic commands

### [Documentation Index](documentation-index.md)

**Purpose**: Comprehensive navigation guide and topic-based organization  
**Audience**: All users seeking efficient information discovery  
**Key Features**: Skill level pathways, cross-references, quality validation, usage guidelines

## Quick Navigation

### For New Contributors

1. Start with [Contributing Code Guide](contributing-code.md#development-setup) for environment setup
2. Review [Technical Architecture Guide](technical-architecture.md#context-file-architecture) for system understanding
3. Use [Testing & Debugging Guide](testing-debugging.md#installation-verification) for testing basics

### For System Architects

1. Begin with [Technical Architecture Guide](technical-architecture.md) for complete system design
2. Reference [Contributing Code Guide](contributing-code.md#architecture-overview) for component patterns
3. Review [Testing & Debugging Guide](testing-debugging.md#running-the-test-suite) for the test suite

### For Testing Engineers

1. Start with [Testing & Debugging Guide](testing-debugging.md) for comprehensive testing procedures
2. Reference [Contributing Code Guide](contributing-code.md#development-workflow) for development integration
3. Use [Technical Architecture Guide](technical-architecture.md#important-clarifications) for what runs code and what is only context

### Technical Notes

- [Codegraph Integration](codegraph-integration.md): pinned codegraph download, MCP registration, the auto-index hook and the MCP retire step
- [Session Memory](session-memory.md): the file-based `.superclaude/memory/` store behind `/sc:pm` and the PM agent
- [Review Severity Rule](review-severity-rule.md): blocking vs minor findings and the three-fix-cycle limit (four reviews)
- [Release Procedure](release-procedure.md): the checks before the merge, release notes, tag and GitHub release
- [Branch Roles and the Release Pipeline](release-pipeline.md): the three branch roles, the staging branch, and the chain `/sc:release-prep`, `/sc:release-testing`, `/sc:release` and `/sc:post-release` (the model behind the procedure above)
- [pr-submit Merge Guard and `--frozen-head`](pr-submit-merge-guard.md): how `/sc:pr-submit` holds a pull request as a draft until one final decision, and the frozen-head form
- [Test Suite Layout and CI](test-suite-and-ci.md): how `tests/` is laid out, which tests pin text byte for byte and what CI runs
- [The Plugin Mirror](plugin-mirror.md): what `plugins/superclaude/` holds, which files a test ties to the source, and what to do when a source primitive changes
- [The Pragmatic Output Style and Its Generated Helper](pragmatic-helper-style.md): why the style has a generated 9,600-character helper and the gates that keep it current
- [Orca run-use Test](orca-run-use-test.md): isolated manual test of switching a bound terminal between Runs, with the [result record](orca-run-use-test-result.md)
- [Branch Protection](branch-protection.md): the rulesets that make `master` and `integration` pull-request-only, with apply, check and break-glass commands; a fourth ruleset file, `protect-staging.json`, is applied by an admin when the staging branch is created
- [Branch Protection for Other Repos](branch-protection-multi-repo.md): the same rulesets on other repositories of an organization, one repository per run
- [Developer Guide: Commands, Skills and Agents](SuperClaude-Developer-Guide-Commands-Skills-Agents.md): how to write and register a command, skill or agent, and how commands run as Orca workers
- [Agent Dispositions](agent-dispositions.md): the keep, refactor or remove decision for each agent file, with the callers found by search
- [Orchestration CLI Internals](orchestration-cli-internals.md): how `superclaude contract`, `asks` and `estimate` work inside (added after tag `v6.1.0`; in tag `v6.4.0`)
- [Sweep Engine](sweep-engine.md): `superclaude engine`, the module contract, the sweep, ask-net and change-watcher modules, the state files and the cron line (added after tag `v6.1.0`; in tag `v6.4.0`)
- [Sweep Engine Runbook](sweep-engine-runbook.md): the host steps, the X-006 send check, the cutover order and the dated results of the 2026-12-14 and 2026-12-15 runs
- [Paid Real-Model Tests](paid-tests.md): the `tests/paid` suite, its two switches and its cost caps (added after tag `v6.1.0`; in tag `v6.4.0`)
- [Ask-Relay Lifecycle Matrix](lifecycle-matrix.md): how the ask-relay automation is checked from a fresh process, which of seven lifecycle rows each check covers, and its limits (added after tag `v6.1.0`; in tag `v6.4.0`)
- [Coordinator Standing Session: Interface for the Coder Script](coordinator-standing-interface.md): what `superclaude coordinator-standing` answers after a restart, its call line, output, reason codes and exit codes (interface version 1; added in 6.4.1)
- [Private Repository Protection: Decision Record](private-repo-protection-decision.md): the issue 839 decision on how private repositories get protection (revision 2: option C, accept no protection, chosen 2026-12-14; not yet posted or confirmed on the issue)
- [Git Standards and Repository Protocols](git-standards-protocols.md): imported from another project and not IronClaude's process; do not follow it (see the [Documentation Index](documentation-index.md))

## Key Framework Concepts

### Context Files and the CLI

SuperClaude has two parts. Most of it is `.md` instruction files (core files, commands, agents, skills) that Claude Code reads to change its behavior. The Python package also ships the `superclaude` CLI: `install`, `update`, `doctor` and `mcp` set up and check the installation, and commands such as `reflect`, `swarm` and `eval` run multi-step pipelines. Run `superclaude --help` for the full list.

`/sc:` commands are typed in a Claude Code conversation, not in a terminal. `superclaude <command>` is typed in a terminal.

### Agent Context Files

Specialized instruction sets that provide domain expertise when invoked with `@agent-[name]` or chosen by Claude Code from the agent's `description`.

### Command Context Files

Workflow instructions triggered by typing `/sc:[command]` in a Claude Code conversation. They guide Claude Code through structured development tasks; some of them call the `superclaude` CLI.

### MCP Integration

External tools (actual software) that can be configured to provide additional capabilities like documentation lookup or code analysis.

### Session Memory

`/sc:pm` and the PM agent keep session context in plain markdown files under `<project>/.superclaude/memory/`, so a later conversation can read the earlier decisions and notes.

## What SuperClaude Contains

- **Instructions**: Core files, commands, agents and skills are `.md` files Claude Code reads; nothing enforces them in code unless a workflow calls a CLI pipeline or a hook applies
- **Code**: The `superclaude` CLI, its pipelines and the hook scripts are Python and shell code
- **Tests**: The repository has a pytest suite (`make test`)
- **Persistent memory**: Session memory is stored in files, not in the conversation

## Getting Started

### Prerequisites

- Python 3.10+
- Claude Code installed
- Optional: Node.js 18+ for npm-based MCP servers

### Understanding the Framework

```bash
# Check installation
ls ~/.claude/
# You'll see core files and the commands/, agents/, skills/ and hooks/ folders

# View a command context
cat ~/.claude/commands/sc/implement.md
# You'll see instructions for Claude

# View an agent context
cat ~/.claude/agents/python-expert.md
# You'll see expertise definitions
```

### Extending SuperClaude

1. **Add Commands**: Create new `.md` files in `~/.claude/commands/sc/` (they appear as `/sc:<name>`)
2. **Add Agents**: Create new `.md` files in `~/.claude/agents/`

To ship a command or agent with the package, add it under `src/superclaude/` instead and follow the [Contributing Code Guide](contributing-code.md).

## Support and Resources

### Documentation Issues

- **Broken Links**: Report cross-reference issues in GitHub issues
- **Unclear Content**: Request clarification through GitHub discussions
- **Missing Information**: Suggest improvements through pull requests

### Development Support

- **Technical Questions**: Use GitHub discussions for architecture and implementation questions
- **Bug Reports**: Submit detailed issues with reproduction steps
- **Feature Requests**: Propose enhancements through GitHub issues

### Community Resources

- **[GitHub Repository](https://github.com/IronbellyOrg/IronClaude)**: Main development and collaboration hub

## Contributing to Documentation

We welcome contributions to improve documentation quality, accuracy, and completeness:

### Documentation Standards

- **Clarity**: Write for your target audience skill level
- **Consistency**: Follow established terminology and formatting
- **Completeness**: Provide working examples and complete procedures
- **Cross-References**: Link related concepts across documents

### Submission Process

1. Fork the repository and create a feature branch
2. Make documentation improvements following our standards
3. Test all code examples and verify cross-references
4. Submit pull request with clear description of changes

---

**SuperClaude Framework**: Building the future of AI-assisted development through intelligent orchestration and behavioral programming.

For the latest updates and community discussions, visit our [GitHub repository](https://github.com/IronbellyOrg/IronClaude).
