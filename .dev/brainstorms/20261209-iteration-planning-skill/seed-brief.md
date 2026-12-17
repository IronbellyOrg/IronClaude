---
topic: "Design one repeatable IronClaude iteration-planning skill (thin command plus protocol skill, under src/superclaude/) that plans an iteration end to end the way Iterations 3 and 4 were planned, for whatever team a single config file names"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: design
created: 2026-12-10T00:55:00-06:00
---

# Seed Brief: iteration-planning-skill

Dialogue mode: non-interactive. The Socratic questions were answered from the brief (`/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-planning-skill.md`), the full source list, the primary protocol (`PROTOCOL-RELEASE-PLANNING.md`, read in full) and `procedure-review.md` (this folder; 13 sections, 34 Iteration 4 changes the protocol lacks, digests A to H under `digests/`). Clay's rulings quoted below are from `digests/H-clay-decisions-transcripts.md` (R-numbers).

## Problem Statement

Iterations 3 and 4 were planned by an orchestrating session running a 13-section protocol by hand, with 84 hard-coded scripts, 16 hand-written override files and 16 hand-written dispatch prompts. Clay (R79): "turn this into a repeatable skill that we aren't doing ad-lib every time", "depends on the team", weighting epics, features, stories, dependencies, blockers, relationships, and "assigning based on ownership and capability". The protocol was written from Iteration 3 only; Iteration 4 added 34 changes it does not hold (several repositories with keys, four people with repository access, a light-load person, a leaving person, owner gates, cross-issue analysis, carry-over, ongoing-work check, topological lanes, producer self-check, multi-repository handoff files). Reviews failed 31 times with 52 blocking findings, mostly live-state drift and owner or person inconsistency, and Codex and Augment still found three defects in the published handoff.

## Known Context

- Q1 (what hurts): ad-lib repetition, 84 scripts with the run folder, organization, repository table (typed in nine places), people and branch names as literals, build order in PROCESS prose, no tests, hand rows with a script-shaped hole.
- Q2 (scope): one skill, thin command plus `sc-<name>-protocol`, in `src/superclaude/`; this run is design only, nothing built, installed, committed or written to GitHub.
- Q3 (who runs it): a person (Clay or a coordinator on recorded authorization); never a worker; no `--unattended`; waits end with a `DECISION NEEDED:` line (R16 to R18 of the IC skill rules, WORKER-CONTRACT never-as-worker list).
- Q4 (inputs): one config file (members, GitHub logins, roles, capacity and split, repository list with access, branch names by role, iteration and milestone naming, owned areas, themes); read live GitHub (issues, Project fields, organization issue fields, parents, board Iterations, blocked-by links, pull requests, worktrees).
- Q5 (outputs both runs produced): plan and decisions record, per-owner overviews, board writes (Project Iteration field, assignees, adding items) with read-back, published handoffs (epics, features, stories), owner messages.
- Q6 (gates): independent QA of cards and plan, owner approval before any board write or publication, regression checks on handoffs, live checks, 2 fix cycles.
- Q7 (models to copy): `sc-coordinator-protocol` (structure), `sc-closeout-protocol` (script decides, model judges, script writes after a read), `sc-issue-protocol` (Python scripts via `uv run --no-project python`), size ceilings from the release briefs (SKILL.md at most 127 lines, command about 100).
- Q8 (what Clay fixed): nothing waits on the owner; no time estimates (but R39 and R42 ask for evidence-based ones); whole themes to one person; no closed issue on any list; large changes left out; agents hold their own sequencing; never an issue number alone; Central time; no name, command, flags or weights given.

## Constraints

- Follow IronClaude skill rules R1 to R24 and model the newest IC skills; the design must state this.
- Config is one file; no literal branch name (`integration`, `master`, `main`), person, login, organization, repository, Project number or iteration title in skill text or scripts. Branch names must agree with the release identity-file work now in flight (`briefs/01-identity-file.md`).
- Fork rule: every `gh` call names `--repo`; nothing touches the upstream parent; no Orca link flags.
- No hard-coded `src/superclaude/` or `/home/coder/...` paths in installed primitives.
- Nothing is written to GitHub before owner approval; every write is read back; read-only repositories and closed issues are skipped and listed.
- Scripts for every mechanical step, templates for every output, resumable on-disk record; a script checker for every generated file; the skill ships with its own tests.
- No design decision may rest on a rule that run B itself ignored (model pin).

## Success Criteria

- A design spec naming the skill, its place, invocation, waves, scripts, templates, config schema, gates and outputs, and each open question as its own item with research, overview and recommendation.
- Every one of the 34 Iteration 4 gaps and the 13 source contradictions in `procedure-review.md` sections 9 and 13 is either designed in or recorded as a deliberate non-goal.
- The design is checkable: wave table with "Ends when", error codes, result block, test list.
- An independent fresh-context review of the design passes within 2 fix cycles.

## Open Questions

1. Name, command shape (one command with `--wave` or `--resume`, or several), and where run records live (IronClaude `.dev/iterations/runs/<id>/` versus elsewhere).
2. Weights: none exist. Tier rules and sort keys only, or a declared scoring table in config?
3. Capability and capacity: what config fields hold them, and does rule 12 (no time estimates) survive Clay's R39 and R42?
4. Which of the two Iteration 4 shapes of the cut survives: decisions step (run A) or open points answered in the work (run B).
5. Cross-issue (xlink) pass: mandatory wave or optional?
6. How much stays an agent job (cards, overlap, xlink, review) versus script; how many worker kinds.
7. Does the skill write GitHub blocked-by links, ClickUp, Priority changes, milestones, or only Iteration and assignees?
8. Branch and base-branch handling: roles in config, agreement with the identity file, per-story base branch.
9. Where generated handoffs are published and how hand edits survive a rebuild.
10. Which of the 13 contradictions in `procedure-review.md` section 13 the design settles how (umbrella rule, large changes, watchdog ladder, thresholds).
11. Model-tier pin: keep, drop, or make configurable.
12. Size: one skill under the 127-line ceiling with refs, or a skill plus a small CLI package.

## Enrichment Context

Full artifact: `enrichment/codebase-context.md` (codebase, quality_tier primary; research skipped, no external library in scope).

- IronClaude already has validated-config precedents to copy: `cli/issue_watch/defaults.py` (central JSON under `~/.config/superclaude`, 64 KB cap, closed keys, `ConfigError`), the per-repository config read in `sc-issue-protocol/scripts/issue_prepare.py`, `cli/reflect/config.py` (branch precedence chain), `sc-post-release-protocol` (default branch resolved live and its source recorded), `ccsession-tag/models.py` (`schema` field).
- No branch-role identity file exists on `origin/integration`; its design is in flight in IronFlow (`briefs/01-identity-file.md`).
- SKILL.md sizes: 117 to 127 lines for the newest skills; 242 for `sc-issue-protocol`; the two largest (2,026 and 2,990 lines) break the 500-line rule and are not models.
- A skill's design document lives at `docs/designs/<name>.md`; the feature commit also touches CHANGELOG, user guide, both HOW-WE-WORK copies, WORKER-CONTRACT never-list and three test files.
