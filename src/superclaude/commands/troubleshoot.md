---
name: troubleshoot
description: "Tiered debugging — fast Tier 1 triage with auggie + codegraph grounding and a native Grep/Read floor, auto-escalation to parallel hypothesis agents + adversarial fix debate, and an opt-in remediation chain (sc:workflow → sc:implement)"
category: analysis
complexity: advanced
mcp-servers: [litellm, auggie, codegraph, context7, tavily]
personas: [analyzer, performance, security, qa, refactorer, devops]
argument-hint: "[<issue description>] [--type bug|build|performance|deployment|security|test] [--depth quick|standard|deep] [--scope <path|symbol>] [--no-escalate] [--fix] [--models <tier:model,...>] [--output-dir <path>] [--no-doc-discovery] [--no-mcp] [--context <path>] [--caller <name>]"
---

# /sc:troubleshoot - Tiered Issue Diagnosis

## Triggers

Auto-activates whenever the user reports a broken build, runtime error, performance regression, deployment problem, or failing test — even without saying "troubleshoot". Phrases that activate it:

1. **Direct invocation**: `/sc:troubleshoot ...`
2. **Symptom keywords**: "why is X broken", "this used to work", "something's off with", "regression", "flaky"
3. **Pasted evidence**: a stack trace, an exception name (`NameError`, `TypeError`, `ImportError`), a failing-command transcript, a CI log fragment, a profiler readout
4. **Programmatic call**: Another `/sc:*` command invokes the `sc:troubleshoot-protocol` skill directly

The trigger is intentionally pushy because the most common reason users skip a debugging tool is they don't know it would help.

## Required Input

**MANDATORY**: At least one of the following:

- **Issue description** — free text, error message, stack trace, log excerpt
- **`--scope`** — file, directory, or symbol paired with at least a brief description

**STOP** if neither is present — without a symptom and a scope the command has nothing to triage.

**STOP** if `--depth deep` is requested but the issue description is under 10 words and no `--scope` was given. Too vague for a deep pass to add value; ask the user to add detail first.

## Usage

```bash
/sc:troubleshoot "NameError: name 'Path' is not defined in eval_run.py"     # type from the preflight (unset if it abstains); keyword list if it gives no result
/sc:troubleshoot "API p99 jumped 10x after the widget refactor" --type performance
/sc:troubleshoot "flaky CI test, passes locally" --type test --depth deep
/sc:troubleshoot --type security --scope src/auth/ "SAST flagged IDOR"
/sc:troubleshoot "build broken" --type build --fix                          # diagnose + offer Tier 3 remediation
/sc:troubleshoot "test failing" --no-escalate                                # cap at Tier 1; do not fan out
```

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `--type` | from the preflight | One of `bug`, `build`, `performance`, `deployment`, `security`, `test`. A user `--type` wins; a typed run takes the preflight's type, or leaves it unset when the preflight abstains; the keyword list is used when there is no usable preflight result. |
| `--depth` | `standard` | `quick` (Tier 1 only, ~1-3 min, ~3-6k Claude tokens), `standard` (auto-escalate by rubric), `deep` (force Tier 2 with adversarial debate). `quick` with `--fix` is a STOP. |
| `--scope` | (none) | File, directory, or symbol to narrow auggie/codegraph queries and Grep/Read lookups against. |
| `--no-escalate` | `false` | Cap at Tier 1 regardless of confidence. Useful for quick second-opinion passes. |
| `--fix` | `false` | After diagnosis, offer the Tier 3 remediation chain. `sc:workflow` (runs its own `/sc:reflect --mode pre`) → user runs `/sc:implement <tasklist>` → `/sc:reflect --mode post`. The route is the same at every depth. Code changes never auto-apply; the user runs the executor. |
| `--models` | (agent defaults) | Per-tier model override, e.g. `tier1:sonnet,hypothesis:opus`. |
| `--output-dir` | `.dev/troubleshoot/<slug>-<timestamp>/` | Where the published REPORT.md, hypothesis cards, fix proposals, adversarial artifacts, and audit log are kept. |
| `--no-doc-discovery` | `false` | Skip Wave 1.5 documentation grounding (release artifacts + architectural docs + semantic restrictions). Useful when the codebase has no formal docs or the user has already grounded the symptom externally; the resulting diagnosis is NOT weighted against documented behavior and the report records the skip in Grounding Gaps. |
| `--no-mcp` | `false` | Run in native-tools-only mode (skip auggie/codegraph/context7/tavily). Tier 1 quality degrades; surfaced in the report. |
| `--diagnosability-handoff` | `false` | Opt-in: package the diagnosability tasklist with `sc:workflow-protocol` (`--handoff none`); execution stays a user-run `/sc:implement`. |
| `--context` | (none) | Path to a caller-supplied context file (e.g. TFEP `context.yaml` consumer brief). Ingested in Wave 0; recorded in the audit-log header and echoed in the Wave 5 return. |
| `--caller` | (none) | Name of the invoking pipeline/command (e.g. `task-unified`). When set, Wave 5 emits a `return-contract.yaml` adapter and the audit header records `caller:`. |
| `--unattended` | `false` | Worker mode for a coordinator; applies only as a standalone argument token. Behaviour is in `## Unattended mode`; without it nothing changes. |
| `--report-dir` | (none) | With `--unattended`: the directory that holds the worker contract and REPORT.md, instead of `--output-dir`, never both. |

## Type preflight

A typed `/sc:troubleshoot` sends the description to TypeSafe, the company behind Jev (a small decision model), through the company gateway, to pick the type. A hook does this before the command starts, using `JEV_API_URL` and `JEV_API_KEY`. `--type`, `--no-mcp` and `--unattended` prevent it. An agent's Skill-tool run of this command sends nothing and uses the keyword list.

The same check can be run by hand: `superclaude preflight troubleshoot "<description>"`. It prints one line of JSON and, like the hook, sends the description.

## Behavioral Summary

The full multi-wave protocol lives in the skill. The command file performs only:

1. **Parse arguments** → resolve `--type` (a user `--type` wins; a typed run takes the preflight's type, or leaves it unset when the preflight abstains; the keyword list is used when there is no usable preflight result), `--scope`, `--depth`, `--context`, `--caller`, etc.
2. **Validate environment** → at least one of MCPs is available (or `--no-mcp` is set); output dir is writable.
3. **Hand off to the skill** via the Activation section below.
4. **On skill return**, surface: REPORT path, final status, tier reached, confidence, the supported fix or explicit inconclusive result (never promote an unobserved cause or conditional proposal), the Tier 3 remediation offer only when the skill permits it with `--fix` and success, the Pipeline Hardening Closure verdict + actual evidence-card paths when applicable, and any authorization blocker even before applicability was assessed (without invented cards), (if `caller=task-unified`) the emitted `return-contract.yaml` path, and any grounding artifacts the skill lists in its Output Contract — at minimum the execution-locus card (where the code ran vs where the symptom appeared), the discriminator rows in the diagnosability tasklist when produced (with whether they were executed or handed off), and the verdict source used. Preserve blocked/failed state and the skill's conditional next steps; do not substitute automatic rerun, fix or bypass advice.

**Three tiers under the hood**:

| Tier | When | What it does | Cost |
|------|------|--------------|------|
| Tier 1 | Always (unless STOP) | Single grounded hypothesis from `root-cause-analyst` + `confidence-calibrator`, with auggie + codegraph grounding (Grep/Read floor) | ~3-6k Claude tokens, 1-3 min |
| Tier 2 | Auto-escalate on `confidence < 0.85`, multi-domain, intermittent, security < 0.95, or `--depth deep` | 2-4 specialist agents fan out in parallel; each produces a hypothesis card; competing fixes debated via `sc:adversarial-protocol`; `self-review` sanity-checks the merge | +15-60k tokens, +4-15 min |
| Tier 3 | Opt-in via `--fix` AND user accepts | `--fix`: `sc:workflow` produces a tasklist package `.dev/tasks/to-do/<id>/<id>.md`; user runs `/sc:implement`; `/sc:reflect --mode post` gates the commit, which also needs every open proof item verified. | not yet measured |

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:troubleshoot-protocol

Do NOT proceed with protocol execution using only this command file. The full behavioral specification — wave structure, escalation rubric, agent selection, file:line validation, hallucination contract, remediation chain — is in the protocol skill.

## MCP Integration

- **Auggie** (primary, free retrieval): Tier 1, Wave 1.5 (documentation grounding fan-out across release artifacts + architectural docs + semantic restrictions), and Tier 2 codebase grounding via `mcp__litellm__augment_code-augment_code_search` (else `mcp__auggie__codebase-retrieval`). Offloads heavy retrieval to a free / low-cost tier, keeping the Claude token budget tight.
- **codegraph**: Tier 1 + Tier 2 symbol, caller and impact lookup (`codegraph_search`, `codegraph_node`, `codegraph_callers`, `codegraph_impact`); guide `~/.claude/CODEGRAPH.md`. Tier 1 writes the caller rows to `tier1-callers.md`; graph rows are leads, Read before citing.
- **Native floor**: below codegraph, Tier 1 + Tier 2 symbol-level navigation with `Grep` for the definition (`def name`, `class name`, `function name`) then `Read` of the range, and `Grep` with a word-boundary pattern then `Read` of the call sites for references. Critical when the issue names a specific function or class.
- **Context7**: Tier 2 when the symptom mentions a framework or library by name or the stack trace ends in third-party code; also the skill's conditional Tier 1 behaviour-definition fetch and, for the Wave 1 fix-layer check, at most two platform documentation queries, never a web search and not general Tier 1 web research. Platform documentation already in the repository counts as searched; with neither, or under `--no-mcp` with none in the repository, platform features are recorded `not-assessed`.
- **Tavily**: Tier 2 only, rate-limited to ≤ 2 queries per invocation. Used for `<exact error string> github issue` and `<library> <version> <symptom>` lookups.
- **Native reasoning**: Tier 2 synthesis when reconciling competing hypotheses.
## Tool Coordination

- **`mcp__litellm__augment_code-augment_code_search`** (else `mcp__auggie__codebase-retrieval`): in-repo grounding (Tier 1 + Tier 2)
- **`mcp__codegraph__codegraph_status` / `_search` / `_node` / `_callers` / `_impact`**: one readiness check, then symbol, caller and impact lookups (Tier 1 + Tier 2)
- **`mcp__litellm__context7-resolve-library-id` / `query-docs`** (else `mcp__context7__resolve-library-id` / `query-docs`): external library docs (Tier 2, the skill's conditional Tier 1 behaviour-definition fetch, and at most two Tier 1 queries by the fix-layer check)
- **`mcp__litellm__Tavily-tavily_search`** (else `mcp__tavily__tavily_search`): targeted web search (Tier 2, rate-limited)
- **`Task`**: spawn `root-cause-analyst`, Tier 2 specialist agents, `confidence-calibrator`, `evidence-validator`, `self-review`
- **`Skill`**: invoke `sc:adversarial-protocol` (Wave 4), `sc:workflow-protocol` (Wave 6), `/sc:reflect` (Wave 6)
- **`Read` / `Grep` / `Glob`**: native floor for symbol, definition and caller lookups and the fallback when MCPs are unavailable; file:line validation
- **`Bash`**: cheap reproducer commands (Tier 1), diagnostic commands (Tier 2; the project's linter or type-checker runs here under the skill's Bash diagnostics safety envelope), and read-only probes at RUN-SITE through the OBSERVE-VIA execution gate as designed by the skill; existing capability, authorization and execution-transport restrictions still apply
- **`Write`**: hypothesis cards, REPORT.md.draft (published as the final report by a `mv` step), audit log, calibration reports, validation reports

## Examples

### Quick Tier 1 diagnosis (most common)

```text
/sc:troubleshoot "NameError: name 'Path' is not defined at eval_run.py:142"
# - Takes --type from the preflight, or leaves it unset when the preflight abstains; uses the keyword list only with no usable result (here: bug)
# - Spawns root-cause-analyst with auggie + codegraph grounding (Grep/Read floor)
# - confidence-calibrator re-grades the hypothesis card
# - If confidence ≥ 0.85 and single-domain → STOP at Tier 1
# - REPORT.md with the chosen fix published to --output-dir
```

### Tier 2 auto-escalation on intermittent symptom

```text
/sc:troubleshoot "flaky CI test, passes locally, fails ~1/5 runs since session-pool refactor"
# - Tier 1 produces a hypothesis but the "intermittent" keyword forces escalation
# - 3 specialist agents (quality-engineer, root-cause-analyst, refactoring-expert) fan out in parallel
# - confidence-calibrator scores each card independently
# - sc:adversarial-protocol debates competing fix proposals
# - evidence-validator drops any unfounded file:line citations before REPORT.md ships
```

### Default remediation offer (plan route)

```text
/sc:troubleshoot "NameError: name 'Path' is not defined at eval_run.py:142" --fix
# - Diagnosis as usual; after a success REPORT.md the Tier 3 offer names the plan route
# - User accepts → sc:workflow builds the tasklist package and runs its own /sc:reflect --mode pre on it
# - User runs /sc:implement <tasklist> themselves (never auto-executed); /sc:reflect --mode post gates commit, with every open proof item verified
```

### Force deep pass + remediation offer

```text
/sc:troubleshoot "scratch-root allowlist accepts /etc/foo" --type security --depth deep --fix
# - --depth deep forces Tier 2 regardless of Tier 1 confidence
# - --type security raises the escalation threshold (security_caution rule)
# - --fix offers the plan route: sc:workflow builds the tasklist package; /sc:reflect --mode pre runs inside it
# - User accepts → package built; the user runs /sc:implement <tasklist> themselves (never auto-executed); /sc:reflect --mode post gates commit, with every open proof item verified
```

### Suppress escalation (quick second opinion)

```text
/sc:troubleshoot "off-by-one in pagination" --no-escalate
# - Caps at Tier 1; never fans out to Tier 2 even if rubric would have escalated
# - Useful when the user is confident the bug is small and wants a fast read
```

### Native-tools-only mode

```text
/sc:troubleshoot "something's wrong with the worker" --no-mcp
# - Skip auggie/codegraph/context7/tavily; use Read/Grep/Glob/Bash only
# - Tier 1 quality degrades; flagged in REPORT.md's Grounding Gaps
# - Useful when MCPs are unavailable or the user wants pure local execution
```

## Unattended mode

The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This section lists only what `/sc:troubleshoot` resolves itself.

- **Switch.** It applies only when `--unattended` is a standalone argument token outside any quoted argument (the issue description is a quoted argument); otherwise nothing here applies and no worker contract is written.
- **Report directory.** Exactly one of `--output-dir <dir>` or `--report-dir <dir>`; both, or neither, is refused before any work and the refusal is printed in chat only. `--report-dir` follows the path rules of `--output-dir` and is the skill's `<output-dir>`. A directory inside `.git/` or `.codegraph/`, one under the distributable skill, agent or command folders of a `.claude/` folder, or one that cannot be created or written, counts as no report directory known (refusal printed in chat only).
- **Contract.** `<report-dir>/return-contract.yaml` is written on every outcome. `report_path` is `REPORT.md` in the report directory. `artifacts` lists the other files the run wrote (hypothesis cards, fix proposals, `audit.log`) and the nested contracts; paths git ignores are left out (WC-4). The skill's Output Contract `status` values `success`, `partial` and `failed` map to `succeeded`, `partial` and `failed`, and `blocked` to `blocked`. When called with `--caller task-unified`, the TFEP fields stay as today and the worker fields are added beside them.
- **Person-mode flags.** None is refused.
- **Gates.** Under `--unattended` the short input STOP resolves as blocked (a `--depth deep` run with an issue description under 10 words and no `--scope`), with the ask-for-detail question in `blocked_question`; the `--fix` offer resolves as blocked after REPORT.md is published, with the yes/no question in `blocked_question`, so no remediation route runs; a proposed new control resolves as blocked after the report is published, with the approval question in `blocked_question`, so nothing is created, no route runs and no approval is recorded. When the new-control gate and the `--fix` offer would both block, only the new-control question is carried and no offer is made. Tier 2 fan-out is unchanged.
- **Nested invocations.** The Tier 2 fix debate `sc:adversarial-protocol --compare` call receives `--unattended --output <report-dir>/nested/adversarial-<n>/` in place of `<output-dir>/adversarial/`, and the opt-in `--diagnosability-handoff` packaging call to `sc:workflow-protocol` receives `--unattended --report-dir <report-dir>/nested/workflow-<n>/ --handoff none`, each `<n>` counting from 1 per nested command and never reused; both contracts are listed in `artifacts`, also when the call failed. The handoff reads the plan path from that nested worker contract's `report_path` instead of `.dev/tasks/to-do/<id>/return-contract.yaml`. A nested contract is read by the nested-result rule of `~/.claude/WORKER-CONTRACT.md`.
- **Outward actions.** It pushes, commits and stages nothing.

## Boundaries

**Will:**

- Always run Tier 1 first (respect the "quick first option" contract)
- Auto-escalate to Tier 2 only when the rubric in `refs/escalation-rubric.md` says so, or when `--depth deep` is set
- Fan out 2-4 specialist agents in parallel in Tier 2 (capped at 4 by signal mix)
- Use auggie + codegraph every tier for in-repo grounding, with Grep/Read as the native floor; use context7 + tavily in Tier 2 when the symptom suggests external knowledge, with the skill's two Tier 1 exceptions for context7: the conditional behaviour-definition fetch and the fix-layer check's platform documentation queries
- Run Wave 1.5 documentation grounding (release artifacts + architectural docs + semantic restrictions) before any fix is proposed, unless `--no-doc-discovery` is set
- Invoke `sc:adversarial-protocol` only when Tier 2 produces ≥2 competing strong fixes (cap is the Tier-2 agent cap of 4, not a debate min/max of 3) (skip on consensus — that wastes the debate)
- Run `evidence-validator` in Wave 5 to drop any unfounded `file:line` citations before REPORT.md ships
- Run `confidence-calibrator` after every hypothesis card to defeat self-grading anchoring bias
- Offer the Tier 3 remediation chain only when `--fix` is set AND REPORT.md status is `success` AND the result status is not `blocked`
- Auto-trigger the Pipeline Hardening Closure mode (Wave 4.5) on boundary topology when the diagnosed issue is a pipeline escape — no new CLI flag; the skill computes the verdict + evidence paths and the command only advertises/surfaces them (thin command, NFR-5)

**Will Not:**

- Apply code changes without `--fix` AND explicit user confirmation
- Recommend a code change for a symptom whose observed behavior matches the documented behavior (the documented contract is the source of truth — fix the docs or open a stakeholder discussion, never silently regress the contract)
- Skip Tier 1 and jump straight to Tier 2 (even with `--depth deep`, Tier 1 still runs first and its output feeds Tier 2)
- Spawn Tier 2 hypothesis agents on consensus single-domain Tier 1 results
- Spawn more than 4 hypothesis agents in Tier 2 (token waste; signal already saturated)
- Trust agent-reported confidence without independent re-grading via `confidence-calibrator`
- Ship a REPORT.md whose `file:line` citations have not passed through `evidence-validator` (or its inline fallback)
- Auto-execute the Tier 3 plan — that is always a separate user-initiated `/sc:implement` invocation
- Auto-commit after Tier 3 — `/sc:reflect --mode post` is the final gate the user runs before committing, and every open proof item verified is also required

## CRITICAL BOUNDARIES

**DIAGNOSE FIRST — FIXES REQUIRE `--fix` FLAG AND EXPLICIT USER CONFIRMATION**

This command is diagnosis-first by default.

- **Default behavior (no `--fix` flag)**: Run Tiers 1-2, publish REPORT.md, STOP. The user reviews and either re-runs with `--fix` or applies the fix manually.
- **With `--fix` flag**: After REPORT.md, offer the Tier 3 remediation chain. Build the tasklist package via `sc:workflow`. **Stop and surface the literal `/sc:implement <tasklist>` command — the user runs it, never the skill.**
- **After `/sc:implement` completes**: The user runs `/sc:reflect --mode post` as the pre-commit gate; the change is safe to commit only when every open proof item is also verified.

No silent code changes. No auto-execution. No auto-commit.

## Related Commands

- **`/sc:adversarial`** — Invoked in Wave 4 of Tier 2 when ≥2 competing strong fixes need to be debated (cap is the Tier-2 agent cap of 4, not a debate min/max of 3). Complementary; use directly when you need multi-model debate on artifacts that aren't fix proposals.
- **`/sc:analyze`** — Complementary; use for read-only quality/security/architecture analysis when you don't have a specific symptom yet.
- **`/sc:reflect`** — Pre + post gates in Tier 3. The pre gate is `sc:workflow`'s built-in `--mode pre` (not re-run), the post gate is `--mode post`.
- **`/sc:workflow`** → **`/sc:implement`** — Default Tier 3 route with `--fix`: workflow builds the tasklist package, the user runs implement.
- **`/sc:brainstorm`** — Complementary; use upstream of `/sc:troubleshoot` when the symptom is genuinely ambiguous and the user wants to scope it first.
- **`/sc:auggie-review`** — Complementary; use for whole-PR review vs this command's symptom-driven diagnosis.
