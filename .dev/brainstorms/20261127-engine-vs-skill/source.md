# Source: build Decide inside the Review Panel engine, or build a skill that integrates the engine?

## The question
"Decide" is a pipeline that turns a set of open decisions into a decision pack that a person who has not seen the work can decide from alone. Its full spec is `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md` (sections 1 to 16). The owner's current direction (2026-11-27) is that Decide is a module of the review engine; the owner has now asked for the pros and cons of that against the alternative to be evaluated and debated. The decision must be argued from evidence, not from the direction.

Write a position paper (a spec-style document) that argues ONE of the two options below as strongly as honestly possible, steelmans the other, and covers every point under "Points every paper must cover".

## Option I: build Decide INSIDE the Review Panel engine
Decide is a module (a `decide` lens) of the shared review core in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/`. Its code (lens, stage profile, checks, card schema, authority and legend logic) lives in that package and is exposed through `superclaude review decide ...` subcommands. The human command `/sc:decide`, any skill, and the `decide-*` agents are thin callers of those subcommands. The engine itself changes to give modules what they need: a profile-declared stage list for the run manifest, a lens registry (the lens list is a closed code tuple today), a shared hard-fail quotation check, a per-card repair cap and a defined dispatch of each named model.

## Option S: build a SKILL that INTEGRATES the engine
Decide is a skill (`sc-decide-protocol`, command `/sc:decide`) with its own scripts and agent files in its own folder. It calls the engine's existing commands as services (`superclaude review panel resolve`, `manifest`, `verify-citations`, `ledger`) where they are stable, and keeps its own copies of any shape the engine lacks. The engine does not change. Other skills, agents and humans reuse Decide by invoking the skill or its script. It may be moved into the engine later.

## Assumptions for BOTH options (the owner's instruction)
Decide will be reused by other skills, by agents and by humans. So each paper must say how, concretely, a different skill, an agent (including a sub-agent started by an agent call) and a person at a terminal call Decide, what contract they rely on, and what breaks for them when Decide or the engine changes.

## Verified facts to use (full list: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/reuse-audit.md`, `.../model-alias-risk-evaluation.md`)
- The engine's unification is a target, not built: GitHub issues 520 (Centralized Review Panel) and 549 (Review-Panel Merged Efforts) are open and unassigned. The research report's section 7.1 target architecture says "one shared core, thin per-use-case modules" and lists spec review as a consumer; it states that no research file shows it implemented (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/tasks/to-do/TASK-RESEARCH-review-panel-unify-20261113-155942/RESEARCH-REPORT-review-panel-unification.md`, lines 2880 to 2975). The reflect shadow-mode Stage 2 exit gate failed on 2026-11-13 (13 of 20 runs).
- Of 14 Decide components audited, 2 are reusable by import today (model-slot resolution `panel resolve`, the alias-policy test), 5 can be mirrored or extracted (manifest, citation check, repair cap, claim schema, identity record), 1 reuses an agent with a new rubric, and 7 are new (lens registry, debate, recording writer, pack checker, authority labels and legend parser, card rendering, dependency graph).
- Engine facts: the manifest stage list is a fixed 9-name tuple; the lens list is a closed tuple (spec, reflect-pre, reflect-post); `verify-citations` needs a findings-v2 card layout and snapshot; the model resolver re-admits a used model when its pool is empty (defect D11, ignored for now by owner direction); telemetry has no writer; the tier file says for the gateway environment "dispatch mechanism per model not defined yet".
- Model facts: aliases `opus`, `sonnet`, `haiku` map to Tiers 1a, 1b, 2; the Agent-call `model` parameter takes only aliases; a named model id is not a pin (the proxy falls back within the tier); the owner wants evals across all Tier 1 to 4 models through ccsession ids, starting with 3 or 4 models.
- Conventions: slash commands live in `~/.claude/commands/sc/<name>.md` and skills in `~/.claude/skills/<name>/SKILL.md`; installed primitives must not hardcode `src/superclaude/` paths; a skill is installed by `superclaude install`; the engine is Python code under `src/superclaude/cli/` reached by the `superclaude` command.
- Dependency assessment of 520 and 549 (progress and outstanding work) is being written at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/dependency-assessment-520-549.md`; it may not exist yet. Do not rely on it; mark any statement about 520 or 549 progress as UNVERIFIED unless you checked it.

## Points every paper must cover
1. Architecture: where the code, data, agent files and command live; what the public interface is (CLI subcommands, skill invocation, files, JSON contracts).
2. Reuse by (a) other skills, (b) agents, (c) humans: the contract each relies on, versioning, and what happens when it changes.
3. Dependency on engine work (issues 520 and 549) and time to a first working Decide; what can start now.
4. Engine changes needed and who owns them; risk of coupling Decide to an unfinished engine; risk of divergence if Decide copies engine pieces.
5. Testing and the alias-policy test; how the exemplar replay and mutation tests run.
6. Model configuration and evals across tiers (the engine's dispatch gap; ccsession ids).
7. Maintainability and migration: if the other option is later preferred, what does the move cost.
8. Failure modes and a recommendation with confidence and what evidence would flip it.
Plain English, no em dashes, 1,500 to 2,500 words, numbers and file paths concrete; do not use Opus; mark unverified claims UNVERIFIED.
