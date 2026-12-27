# SuperClaude Framework developer-guide Index

## Document Navigation Guide

This index provides comprehensive access to all SuperClaude Framework development documentation, organized by topic and skill level for efficient information discovery.

### Quick Navigation

**For New Contributors**: Start with [Contributing Guide → Setup](contributing-code.md#development-setup)

**For System Understanding**: Begin with [Technical Architecture Guide → Context Architecture](technical-architecture.md#context-file-architecture)

**For Verification**: Start with [Verification Guide → Installation Check](testing-debugging.md#installation-verification)

---

## Primary Documentation

### 📋 [Contributing Context Files Guide](contributing-code.md)

**Purpose**: Complete context file development and contribution guidelines  
**Target Audience**: Framework contributors and context file developers

**Key Sections**:

- [Development Setup](contributing-code.md#development-setup) - Environment configuration and prerequisites
- [Context File Guidelines](contributing-code.md#context-file-guidelines) - Standards and structure
- [Development Workflow](contributing-code.md#development-workflow) - Git workflow and submission process
- [Contributing to Components](contributing-code.md#contributing-to-components) - Agent and command development
- [File Validation](contributing-code.md#file-validation) - Context file verification methods

### 🚢 [Release Procedure](release-procedure.md)

**Purpose**: How a maintainer cuts an IronClaude release: version bump, release notes, the record and the checks before the merge, tag, GitHub release and the docs update that release prep runs before its pull request\
**Target Audience**: Maintainers cutting a release; go here for every release or tagging question

### 🗜️ [Archive Format for Packed `.dev` Data](dev-archive-format.md)

**Purpose**: The measured answer to "can one file be read from a `.zip` without unpacking the rest" (yes), the format the `.dev` archive workflow will produce (`.zip`), what agent tools can and cannot do with an archive, and the commands to repeat the measurement (issue 1442)  
**Target Audience**: Maintainers working on `.dev` storage and anyone who needs to read a packed task package

### 🗃️ [Using `superclaude dev-archive`](dev-archive.md)

**Purpose**: How to pack old `.dev` folders into weekly archives, find and restore a packed item, delete old log files after a summary of each was written, and get a deleted file back from history; the skip and keep rules with their reason texts, the size rules and two limits (issue 1442)  
**Target Audience**: Maintainers who run the `.dev` archive workflow and anyone who needs a file that was packed or deleted

### 🔒 [Branch Protection](branch-protection.md)

**Purpose**: The three rulesets that make `master` and `integration` pull-request-only (with one approving review, and code-owner review for the approvers lists) and protect `v*` release tags: what they do, how to apply and check them, how to break glass (a fourth, `protect-staging`, is applied when the staging branch is created)  
**Target Audience**: Repository admins and maintainers

**See also**: [Branch Protection for Other Repos](branch-protection-multi-repo.md) - the same rulesets on other repos of an organization, one repo per run

**Decision record**: [Private Repository Protection: Decision Record](private-repo-protection-decision.md) - the decision on protecting the private repositories of the organization (issue 839; revision 2 records the owner's choice of option C, accept no protection, on 2026-12-14, still to be posted and confirmed on the issue)

### 🌿 [Git Standards and Repository Protocols](git-standards-protocols.md) (imported, not IronClaude's process)

**Status**: This file was copied from another project and is not IronClaude's process. Its branches, environments and links belong to that project. It is kept until it is rewritten for IronClaude or deleted. Do not follow it.

For IronClaude, the branch model has three roles named in `.github/branch-roles.conf`: development (`integration`), staging (`staging`, the release candidate) and release (`master`). Work lands on branches named as the section "Worktrees and branches" of [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md) says, cut from the development branch. The staging branch is created by the owner run sheet in [Branch Protection](branch-protection.md#set-up-the-staging-branch); it was not on origin at tag `v6.4.0` (`git ls-remote --heads origin staging` printed nothing when this page was re-read), and v6.4.0 itself was cut from `integration` to `master`. Every pull request goes to the fork `IronbellyOrg/IronClaude`, and releases follow the [Release Procedure](release-procedure.md).

### 🏗️ [Context Architecture Guide](technical-architecture.md)

**Purpose**: Understanding how context files work and are structured  
**Target Audience**: Anyone wanting to understand or extend SuperClaude

**Key Sections**:

- [Context File Architecture](technical-architecture.md#context-file-architecture) - Directory structure and file types
- [The Import System](technical-architecture.md#the-import-system) - How Claude Code loads context
- [Agent Context Structure](technical-architecture.md#agent-context-structure) - Domain specialist contexts
- [Command Context Structure](technical-architecture.md#command-context-structure) - Workflow patterns
- [How Claude Code Reads Context](technical-architecture.md#how-claude-code-reads-context) - Processing sequence
- [Extending the Framework](technical-architecture.md#extending-the-framework) - Adding new components

### 🧪 [cliEval Pipeline — Operator User Guide](../user-guide/eval-pipeline.md)

**Purpose**: Task-oriented walkthrough of the `superclaude eval` CLI surface (`eval doctor`, `eval list`, `eval describe`, `eval run`)
**Target Audience**: Operators running the cliEval harness; CI authors wiring eval into pipelines
**Length**: ~400 lines; source of truth for flag tables, exit codes, output layout, and the AC12 scratch-root allowlist policy

**Key Sections**:

- [Quick start](../user-guide/eval-pipeline.md#quick-start) — minimal command sequence for a new machine
- [The four subcommands](../user-guide/eval-pipeline.md#the-four-subcommands) — full flag reference for `doctor` / `list` / `describe` / `run`
- [Exit codes](../user-guide/eval-pipeline.md#exit-codes) — canonical 0/1/2/3 contract and the typed-exception mapping
- [Output layout](../user-guide/eval-pipeline.md#output-layout) — FR-G4 reproducible layout under `--output-dir`
- [Scratch-root allowlist (AC12 / OPS-002)](../user-guide/eval-pipeline.md#scratch-root-allowlist-ac12--ops-002) — H4 bare-prefix rule + H5 write-before-validate ordering
- [Coverage gate (FR-G5)](../user-guide/eval-pipeline.md#coverage-gate-fr-g5) — hook-matcher coverage enforcement
- [Common workflows + troubleshooting](../user-guide/eval-pipeline.md#common-workflows) — CI invocation, debugging, NFR-PERF4 disk budget

**Deep technical references:** [`docs/eval/`](../eval/) — `scratch-roots.md`, `runtime.md`, `retention.md`, `retry.md`, `validation-commands.md`.

### 🧪 [Verification & Troubleshooting Guide](testing-debugging.md)

**Purpose**: Verifying installation and troubleshooting context file issues  
**Target Audience**: Users and maintainers

**Key Sections**:

- [Installation Verification](testing-debugging.md#installation-verification) - Check context file installation
- [Context File Verification](testing-debugging.md#context-file-verification) - File structure validation
- [MCP Server Verification](testing-debugging.md#mcp-server-verification) - External tool configuration
- [Common Issues](testing-debugging.md#common-issues) - Troubleshooting activation problems
- [Troubleshooting Commands](testing-debugging.md#troubleshooting-commands) - Diagnostic procedures

### 📘 [Developer Guide: Commands, Skills and Agents](SuperClaude-Developer-Guide-Commands-Skills-Agents.md)

**Purpose**: The long guide to writing, registering, testing and syncing commands, skills and agents, including how commands run as Orca workers  
**Target Audience**: Developers creating, extending or maintaining framework components

**Key Sections**:

- [Commands Deep Dive](SuperClaude-Developer-Guide-Commands-Skills-Agents.md#3-commands-deep-dive) - Anatomy of a command file and how to register one
- [Agents Deep Dive](SuperClaude-Developer-Guide-Commands-Skills-Agents.md#4-agents-deep-dive) - Agent files, frontmatter and the policy a test pins
- [Skills Deep Dive](SuperClaude-Developer-Guide-Commands-Skills-Agents.md#5-skills-deep-dive) - Skill folders, refs and return contracts
- [Orca Orchestration: Commands as Workers](SuperClaude-Developer-Guide-Commands-Skills-Agents.md#77-orca-orchestration-commands-as-workers) - Worker rules, the never-as-worker list and the sweep package
- [Development Workflow](SuperClaude-Developer-Guide-Commands-Skills-Agents.md#8-development-workflow) - Source of truth, sync and testing a new component

### 📐 Design and Procedure Notes

**Purpose**: How the subsystems work, with every claim tied to the code. The codegraph, session-memory and review-severity notes were written for 5.0.0 and re-read at later tags; the release procedure, the Orca run-use test, the agent dispositions, the orchestration CLI note, the paid-test note, the sweep engine guide and its runbook, and the lifecycle matrix were added later

**Target Audience**: Maintainers who change the installer, hooks, commands, skills, agents or tests

- [codegraph Integration](codegraph-integration.md) - How install sets up and registers codegraph and retires the old Serena and codebase-memory-mcp registrations
- [File-Based Session Memory](session-memory.md) - The markdown memory store under `<project>/.superclaude/memory/` and which commands and agents read and write it (6.0.0 removed the fallback to the old Serena folder)
- [Review Severity and the 3-Fix-Cycle Cap](review-severity-rule.md) - How review findings are graded and why review loops stop after 3 fix cycles (4 reviews); the `/sc:workflow` plan review follows the same 3-cycle cap since 6.4.1 (it had its own 2-cycle blocker repair in 6.4.0)
- [Release Procedure](release-procedure.md) - The steps and the checks before the merge for cutting a release
- [Branch Roles and the Release Pipeline](release-pipeline.md) - The three branch roles, the staging branch, and the chain `/sc:release-prep`, `/sc:release-testing` and `/sc:release` (added in 6.4.0)
- [pr-submit Merge Guard and `--frozen-head`](pr-submit-merge-guard.md) - How `/sc:pr-submit` holds a pull request as a draft until one final decision, and the frozen-head form (added in 6.4.0)
- [Test Suite Layout and CI](test-suite-and-ci.md) - How `tests/` is laid out, which tests pin text byte for byte and what CI runs (added in 6.4.0)
- [The Plugin Mirror](plugin-mirror.md) - What `plugins/superclaude/` holds, which files a test ties to the source, and what to do when a source primitive changes (added in 6.4.0)
- [The Pragmatic Output Style and Its Generated Helper](pragmatic-helper-style.md) - Why the style has a generated 9,600-character helper and the gates that keep it current (added in 6.4.0)
- [Orca run-use Test](orca-run-use-test.md) - Isolated manual test of switching a bound terminal between Runs, with the [result record](orca-run-use-test-result.md)
- [Agent Dispositions](agent-dispositions.md) - The keep, refactor or remove decision for each agent file, with the callers found by search
- [Orchestration CLI Internals](orchestration-cli-internals.md) - How `superclaude contract`, `asks` and `estimate` work inside (added after tag `v6.1.0`; in tag `v6.4.0`)
- [Sweep Engine](sweep-engine.md) - `superclaude engine`, the module contract, the sweep, ask-net and change-watcher modules, the state files and the cron line (added after tag `v6.1.0`; in tag `v6.4.0`)
- [Sweep Engine Runbook](sweep-engine-runbook.md) - The host steps (X-006 send check, cron cutover, rollback, state recovery) and the dated results of the 2026-12-14 and 2026-12-15 runs
- [Paid Real-Model Tests](paid-tests.md) - The `tests/paid` suite: its two switches and its cost caps (added after tag `v6.1.0`; in tag `v6.4.0`)
- [Ask-Relay Lifecycle Matrix](lifecycle-matrix.md) - How the ask-relay automation is checked from a fresh process, which of seven lifecycle rows each check covers, and its limits (added after tag `v6.1.0`; in tag `v6.4.0`)
- [Coordinator Standing Session: Interface for the Coder Script](coordinator-standing-interface.md) - What `superclaude coordinator-standing` answers after a restart, its call line, output, reason codes and exit codes (interface version 1; added in 6.4.1)

**Related user guides**: [Using codegraph](../user-guide/codegraph.md) and [Upgrading IronClaude](../getting-started/upgrading.md).

---

## Topic-Based Index

### 🚀 Getting Started

**Complete Beginners**:

1. [Contributing Guide → Setup](contributing-code.md#development-setup) - Environment setup
2. [Architecture Guide → Overview](technical-architecture.md#overview) - Understanding context files
3. [Verification Guide → Installation Check](testing-debugging.md#installation-verification) - Basic verification

**Environment Setup**:

- [Development Setup](contributing-code.md#development-setup) - Prerequisites and configuration
- [Installation Verification](testing-debugging.md#installation-verification) - File installation check
- [Upgrading IronClaude](../getting-started/upgrading.md) - Moving an existing 5.0.0, 6.0.0 or 6.1.0 install to the current code

### 🏗️ Architecture & Design

**Context File Architecture**:

- [Context File Architecture](technical-architecture.md#context-file-architecture) - Complete system design
- [The Import System](technical-architecture.md#the-import-system) - How Claude Code loads context
- [Agent Context Structure](technical-architecture.md#agent-context-structure) - Domain specialist patterns
- [Command Context Structure](technical-architecture.md#command-context-structure) - Workflow definitions

**Component Development**:

- [Contributing to Components](contributing-code.md#contributing-to-components) - Agent and command development
- [Adding New Agents](contributing-code.md#adding-new-agents) - Domain specialist creation
- [Adding New Commands](contributing-code.md#adding-new-commands) - Workflow pattern development
- [Extending the Framework](technical-architecture.md#extending-the-framework) - Framework expansion
- [Developer Guide: Development Workflow](SuperClaude-Developer-Guide-Commands-Skills-Agents.md#8-development-workflow) - Creating, syncing and testing a component
- [Agent Dispositions](agent-dispositions.md) - Which agent files are kept, refactored or removed

### 🧪 Verification & Quality

**File Verification**:

- [Context File Verification](testing-debugging.md#context-file-verification) - File structure validation
- [File Validation](contributing-code.md#file-validation) - Context file verification methods

**Troubleshooting**:

- [Common Issues](testing-debugging.md#common-issues) - Activation and configuration problems
- [Troubleshooting Commands](testing-debugging.md#troubleshooting-commands) - Diagnostic procedures

**Test suite**:

- [Paid Real-Model Tests](paid-tests.md) - The one part of the suite that costs money, and how it stays off by default
- [Ask-Relay Lifecycle Matrix](lifecycle-matrix.md) - The free check of the ask-relay automation: what it covers, what it does not, and how it was measured
- [Test Suite Layout and CI](test-suite-and-ci.md) - The 37 test folders, the tests that pin text byte for byte, and what CI runs

### 🔧 Development Workflows

**Context File Development**:

- [Development Workflow](contributing-code.md#development-workflow) - Git workflow
- [Context File Guidelines](contributing-code.md#context-file-guidelines) - Standards and practices
- [Pull Request Process](contributing-code.md#pull-request-template) - Submission process

**Component Development**:

- [Agent Development](contributing-code.md#adding-new-agents) - Domain specialist creation
- [Command Development](contributing-code.md#adding-new-commands) - Workflow pattern creation

**Release**:

- [Release Procedure](release-procedure.md) - Version bump, release notes, the checks before the merge, tag and GitHub release
- [Branch Protection](branch-protection.md) - Rulesets for `master`, `integration` and `v*` tags; apply, check, break glass
- [Branch Protection for Other Repos](branch-protection-multi-repo.md) - Apply the rulesets to other repos, one repo per run
- [Private Repository Protection: Decision Record](private-repo-protection-decision.md) - Decision record for protecting private repositories (issue 839): option C chosen on 2026-12-14, not yet posted or confirmed on the issue
### 🛠️ MCP Integration

**MCP Configuration**:

- [MCP Server Configuration](technical-architecture.md#mcp-server-configuration) - External tool setup
- [MCP Server Verification](testing-debugging.md#mcp-server-verification) - Configuration validation

**codegraph**:

- [Using codegraph](../user-guide/codegraph.md) - What codegraph does, per-checkout indexes, `/sc:graph` and `/sc:impact`
- [codegraph Integration](codegraph-integration.md) - Install, registration and the MCP retire step

### 🚨 Support & Troubleshooting

**Common Issues**:

- [Commands Not Working](testing-debugging.md#issue-commands-not-working) - Context trigger problems
- [Agents Not Activating](testing-debugging.md#issue-agents-not-activating) - Activation issues
- [Context Not Loading](testing-debugging.md#issue-context-not-loading) - Loading problems

**Support Resources**:

- [Getting Help](contributing-code.md#getting-help) - Support channels
- [Issue Reporting](contributing-code.md#issue-reporting) - Bug reports and features

---

## Skill Level Pathways

### 🟢 Beginner Path (Understanding SuperClaude)

**Week 1: Foundation**

1. [Architecture Overview](technical-architecture.md#overview) - What SuperClaude is
2. [Installation Verification](testing-debugging.md#installation-verification) - Check your setup
3. [Context File Architecture](technical-architecture.md#context-file-architecture) - Directory structure

**Week 2: Basic Usage**

1. [How Claude Code Reads Context](technical-architecture.md#how-claude-code-reads-context) - Processing sequence
2. [Common Issues](testing-debugging.md#common-issues) - Troubleshooting basics
3. [Context File Guidelines](contributing-code.md#context-file-guidelines) - File standards

### 🟡 Intermediate Path (Contributing Context Files)

**Month 1: Context Development**

1. [Development Setup](contributing-code.md#development-setup) - Environment preparation
2. [Agent Context Structure](technical-architecture.md#agent-context-structure) - Domain specialists
3. [Command Context Structure](technical-architecture.md#command-context-structure) - Workflow patterns

**Month 2: Component Creation**

1. [Adding New Agents](contributing-code.md#adding-new-agents) - Domain specialist development
2. [Adding New Commands](contributing-code.md#adding-new-commands) - Workflow creation
3. [File Validation](contributing-code.md#file-validation) - Context verification

### 🔴 Advanced Path (Framework Extension)

**Advanced Understanding**

1. [The Import System](technical-architecture.md#the-import-system) - Context loading mechanics
2. [Extending the Framework](technical-architecture.md#extending-the-framework) - Framework expansion
3. [MCP Server Configuration](technical-architecture.md#mcp-server-configuration) - External tool integration

---

## Reference Materials

### 📚 Key Concepts

**Framework Fundamentals**:

- Context-Oriented Configuration Framework
- Agent Domain Specialists  
- Command Workflow Patterns
- MCP Integration Patterns

### 🔗 Cross-References

**Development → Architecture**:

- [Context File Guidelines](contributing-code.md#context-file-guidelines) → [Context File Architecture](technical-architecture.md#context-file-architecture)
- [Adding Components](contributing-code.md#contributing-to-components) → [Agent/Command Structure](technical-architecture.md#agent-context-structure)

**Development → Verification**:

- [Development Workflow](contributing-code.md#development-workflow) → [File Verification](testing-debugging.md#context-file-verification)
- [File Validation](contributing-code.md#file-validation) → [Installation Verification](testing-debugging.md#installation-verification)

**Architecture → Verification**:

- [How Claude Code Reads Context](technical-architecture.md#how-claude-code-reads-context) → [Troubleshooting](testing-debugging.md#common-issues)
- [MCP Configuration](technical-architecture.md#mcp-server-configuration) → [MCP Verification](testing-debugging.md#mcp-server-verification)

---

## Quality Standards

### ✅ Documentation Accuracy

- **Technical Precision**: All examples reflect SuperClaude reality (context files, not software)
- **Command Accuracy**: Commands shown match the `superclaude` CLI `--help` output and the installed slash commands
- **No Fiction**: Removed all references to non-existent testing frameworks and performance systems

### ✅ Content Focus

- **Context Files**: Documentation centers on .md instruction files and Claude Code behavior
- **File Verification**: Practical approaches to validating context file installation and structure
- **Real Workflows**: Actual development processes for context file contribution

### ✅ User Experience

- **Clear Progression**: Skill-based learning paths from understanding to contribution
- **Practical Examples**: Working context file examples and Claude Code integration
- **Support Integration**: Clear guidance to help resources for real issues

---

## Usage Guidelines

### For Contributors

1. **Start with**: [Development Setup](contributing-code.md#development-setup)
2. **Context Development**: Follow [Context File Guidelines](contributing-code.md#context-file-guidelines)
3. **Validation**: Use [File Validation](contributing-code.md#file-validation)
4. **Support**: Reference [Getting Help](contributing-code.md#getting-help)

### For Architects

1. **System Understanding**: [Context File Architecture](technical-architecture.md#context-file-architecture)
2. **Component Patterns**: [Agent and Command Structure](technical-architecture.md#agent-context-structure)
3. **Extension**: [Extending the Framework](technical-architecture.md#extending-the-framework)
4. **Integration**: [MCP Configuration](technical-architecture.md#mcp-server-configuration)

### For Verification

1. **Installation Check**: [Installation Verification](testing-debugging.md#installation-verification)
2. **File Validation**: [Context File Verification](testing-debugging.md#context-file-verification)
3. **Troubleshooting**: [Common Issues](testing-debugging.md#common-issues)
4. **Diagnostics**: [Troubleshooting Commands](testing-debugging.md#troubleshooting-commands)

This comprehensive index reflects the reality of SuperClaude as a context-oriented configuration framework, focusing on practical context file development and Claude Code integration.
