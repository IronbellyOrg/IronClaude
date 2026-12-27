---
name: task
description: "Unified task execution with intelligent workflow management, MCP compliance enforcement, and multi-agent delegation"
category: special
complexity: advanced
allowed-tools: Read, Glob, Grep, Edit, Write, Bash, TodoWrite, Task, Skill
mcp-servers: [litellm, context7, playwright, morphllm]
personas: [architect, analyzer, qa, refactorer, frontend, backend, security, devops, python-expert, quality-engineer]
version: "2.0.0"
---

# /sc:task - Unified Task Command

## Purpose

A unified command with **orthogonal dimensions** that merges orchestration capabilities with MCP compliance enforcement:

```text
/sc:task [operation] --strategy [systematic|agile|enterprise] --compliance [strict|standard|light|exempt]
```

| Dimension | Purpose | Options |
|-----------|---------|---------|
| **Strategy** | HOW to coordinate work | systematic, agile, enterprise, auto |
| **Compliance** | HOW strictly to enforce quality | strict, standard, light, exempt, auto |

**Philosophy**: "Better false positives than false negatives" - when uncertain, escalate to higher compliance tier.

## Triggers

| Trigger Type | Condition | Confidence |
|--------------|-----------|------------|
| **Complexity Score** | Task complexity >0.6 with code modifications | 90% |
| **Multi-file Scope** | Estimated affected files >2 | 85% |
| **Security Domain** | Paths contain `auth/`, `security/`, `crypto/` | 95% |
| **Refactoring Scope** | Keywords: refactor, remediate, multi-file | 90% |

## Usage

```bash
/sc:task [operation] [target] [flags]
```

Key flags: `--strategy`, `--compliance`, `--verify`, `--skip-compliance`, `--force-strict`, `--parallel`, `--delegate`, `--no-escalation`. See protocol skill for full flag reference.

| Flag | Default | Description |
|------|---------|-------------|
| `--no-escalation` | `false` | Bypass TFEP (Test Failure Escalation Protocol) triggers. When set, agents may fix test failures directly without structured diagnostic escalation analysis. **WARNING**: Using `--no-escalation` voids TFEP protection against ad-hoc fixes. |

## Classification (MANDATORY FIRST OUTPUT)

**CRITICAL RULES:**

1. **SKILL FIRST, THEN TEXT-ONLY CLASSIFICATION**: The skill call in Activation comes before any other output, for every tier. Classify in text only: invoke no other tool (Read, Grep, etc.) until the classification header is written.
2. **EXACT FORMAT**: Use the HTML comment block below EXACTLY. Do NOT use `**CLASSIFICATION: ...**` or any other format.
3. **VALID TIERS ONLY**: The ONLY valid TIER values are: `STRICT`, `STANDARD`, `LIGHT`, `EXEMPT`. Values like "ITERATIVE", "SIMPLE", "IMPLEMENT", "COMPLEX" are INVALID and MUST NOT be used.
4. **FIRST OUTPUT**: This header MUST be your first text output, before any other text. Only the skill call of rule 1 comes before it.

Emit this EXACT header format (replace bracketed values only):

```text
<!-- SC:TASK-UNIFIED:CLASSIFICATION -->
TIER: [STRICT|STANDARD|LIGHT|EXEMPT]
CONFIDENCE: [0.00-1.00]
KEYWORDS: [matched keywords or "none"]
OVERRIDE: [true|false]
RATIONALE: [one-line reason]
<!-- /SC:TASK-UNIFIED:CLASSIFICATION -->
```

**Tier rules** (check in priority order; first matching tier wins; check --compliance override first):

1. **STRICT** (Priority 1 — safety-critical):
   - Keywords: security, authentication, authorization, database, migration, refactor, breaking change, encrypt, token, session, oauth
   - Context boosters: >2 estimated files (+0.3), security paths like auth/, security/, crypto/ (+0.4)
   - Compound phrases: "fix security", "add authentication", "update database", "change api"
   - Note: "quick security" → still STRICT (security always wins); "minor auth change" → still STRICT

2. **EXEMPT** (Priority 2 — non-code operations):
   - Keywords: explain, search, commit, push, plan, discuss, brainstorm, what, how, why
   - Context boosters: is_read_only (+0.4), is_git_operation (+0.5), all doc files (+0.5)
   - Patterns: starts with "what/how/why/explain", docs-only paths (*.md, docs/)

3. **LIGHT** (Priority 3 — trivial changes):
   - Keywords: typo, comment, whitespace, lint, docstring, formatting, spacing, minor
   - Context boosters: single file (+0.1), <=50 lines estimated
   - Compound phrases: "quick fix", "minor change", "fix typo", "refactor comment"

4. **STANDARD** (Priority 4 — default development):
   - Keywords: implement, add, create, update, fix, build, modify, change
   - Default tier when no higher-priority tier matches

If confidence <0.70, prompt user: "Override with `--compliance [tier]`"

## Execution

After emitting the classification header as text, proceed based on tier:

- **EXEMPT**: Execute immediately — answer the question or perform the read-only operation. The loaded skill adds no protocol step, check or agent. A commit or push still needs the person's go, whatever the tier.
- **LIGHT**: Execute the change directly. The loaded skill adds no protocol step or agent for trivial changes. Do a quick scope check and a sanity check; no tests run and no checking agent starts unless the change touches `auth/`, `security/`, `crypto/`, `models/` or `migrations/`.
- **STANDARD / STRICT**: Follow the full protocol for tier-appropriate workflow:
  > Skill sc:task-protocol

## Classification Output Examples

**The ONLY valid tier values are: STRICT, STANDARD, LIGHT, EXEMPT. Do NOT invent other labels (e.g., "ITERATIVE", "IMPLEMENT", "SIMPLE" are INVALID).**

For `/sc:task "fix security vulnerability in auth module"`:

```text
<!-- SC:TASK-UNIFIED:CLASSIFICATION -->
TIER: STRICT
CONFIDENCE: 0.95
KEYWORDS: security, vulnerability, auth
OVERRIDE: false
RATIONALE: Security-critical change in authentication module
<!-- /SC:TASK-UNIFIED:CLASSIFICATION -->
```

For `/sc:task "explain how the routing middleware works"`:

```text
<!-- SC:TASK-UNIFIED:CLASSIFICATION -->
TIER: EXEMPT
CONFIDENCE: 0.92
KEYWORDS: explain, how
OVERRIDE: false
RATIONALE: Read-only explanation request, no code changes
<!-- /SC:TASK-UNIFIED:CLASSIFICATION -->
```

For `/sc:task "fix typo in error message"`:

```text
<!-- SC:TASK-UNIFIED:CLASSIFICATION -->
TIER: LIGHT
CONFIDENCE: 0.95
KEYWORDS: typo, fix
OVERRIDE: false
RATIONALE: Trivial single-string correction
<!-- /SC:TASK-UNIFIED:CLASSIFICATION -->
```

For `/sc:task "add pagination to user list endpoint"`:

```text
<!-- SC:TASK-UNIFIED:CLASSIFICATION -->
TIER: STANDARD
CONFIDENCE: 0.85
KEYWORDS: add, endpoint
OVERRIDE: false
RATIONALE: Typical feature addition, moderate scope
<!-- /SC:TASK-UNIFIED:CLASSIFICATION -->
```

## Activation

**MANDATORY**: Before any other output, for every tier, invoke:
> Skill sc:task-protocol

Do NOT proceed with protocol execution using only this command file. The full behavioral specification — classification rubric, tier logic, TFEP escalation protocol, sub-agent delegation, MCP compliance enforcement — is defined in the protocol skill at `~/.claude/skills/sc-task-protocol/SKILL.md`.

## Boundaries

**Will:**

- Classify tasks into appropriate compliance tiers with confidence scoring
- Enforce tier-appropriate verification requirements
- Spawn verification agents for STRICT tier tasks
- Support user overrides with documented justification
- Coordinate MCP servers based on tier requirements

**Will:**

- Enforce TFEP (Test Failure Escalation Protocol) when test failures meet escalation thresholds
- Block ad-hoc fixes when pre-existing tests fail during task execution

**Will Not:**

- Skip safety-critical verification for STRICT tasks
- Apply STRICT overhead to genuinely trivial changes
- Override user's explicit compliance choice
- Proceed with <70% confidence without user confirmation
- Execute unbounded batches (max 15 changes per batch)
- Use deprecated `/sc:task-mcp` (use `--compliance [tier]` instead)
- Allow ad-hoc code fixes in response to test failures without TFEP workflow (unless `--no-escalation` is set)
