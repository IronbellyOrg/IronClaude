---
topic: "Make /sc:brainstorm consistently holistic (reuse, extend, awareness of existing systems and issues) and prove with evals that it pays @.dev/brainstorms/20261222-brainstorm-holistic-reuse/inputs/topic.md"
domain: architecture
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-12-22T17:58:00Z
---

# Seed Brief: brainstorm-holistic-reuse

Dialogue note: run was non-interactive. The Socratic questions of the architecture bank (Clarify 1-5, Validate 6-10, deep Probe 11-20) were answered from the session evidence in `inputs/EVIDENCE.md` and the owner's own messages quoted there (H1 to H19). No answer here is new information from a person.

## Problem Statement

A plan for a complexity-rating feature knew many consumers and issues but never compared "build a new standalone skill" with "extend the nearest existing system by a small change". It named none of the 17 Decide and evaluation-harness files the later proposal reuses, and it scoped out changing the Review Panel on a rejection whose reasons were never re-checked (`EVIDENCE.md` section 2). Every reuse idea that fixed it came from a person's question (H3, H4, H6, H13), not from a pipeline step. Today's `/sc:brainstorm` has the same gap (`EVIDENCE.md` section 5): the codebase scan is a quick background summary, runs only for code, architecture and incident topics, never searches issues or earlier specs, never requires an extend-existing design and never checks the result for reuse.

## Known Context

- Premise check: the original spec was a hand-built plan and tracker, not a recorded `/sc:brainstorm` output; whether any brainstorm run produced it is UNVERIFIED (`EVIDENCE.md` section 2 and 8).
- Awareness was strong (23 issue numbers cited); the gap is a missing reuse-or-extend decision and missing sibling-system discovery by behaviour.
- Reusable parts exist: reuse auditor agent, issue screening in `/sc:issue --create`, code graph tools, `.dev/eval-workspaces/sc-brainstorm/` (12 cases, grader, old-versus-new arms), the Decide evaluation harness (freeze, leak, harvest, score, stats), `/sc:cli-eval`, 106 past brainstorm runs as a corpus (`EVIDENCE.md` sections 6 and 7).
- CONTRADICTION (protocol text, found on the way, not a reuse change): the deep-depth token estimate differs by ten times between `~/.claude/skills/sc-brainstorm-protocol/SKILL.md:239-243` (350K per deep proposal, STOP above 650K) and `~/.claude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md` section Token-Budget-Estimation (35K per deep proposal, STOP above 350K) and `.dev/eval-workspaces/sc-brainstorm/SPEC.md` section 8 (deep should not exceed 250K total). Source rule: the spec is authoritative and the reference agrees with it, so this run uses the 35K figure (estimate for 3 proposals with personas architect, qa, refactorer: 3 x 35K x 1.1 = about 116K, under 250K). By the skill file's own numbers the run would stop. Not run-verified.
- Installed primitives must use installed paths, never `src/superclaude/...` (repository rule), so any new reference file the brainstorm skill reads must be named by its installed path.

## Constraints

- Requirements only: no code, no protocol edits, no commit.
- Additive return-contract changes only; keep `--dry-run`, `--unattended`, the flag set and "brainstorm writes requirements, not code".
- The changes must reuse existing parts and be the smallest set of file changes that does the job; small topics need a light path.
- Evals: labelled corpus of past specs, old-versus-new arms, scorers and cases frozen before any scored run (a changed scorer means a rerun), independent blind raters for labels.
- Evals must include token and time cost against the improvement; a cost increase beyond a frozen margin triggers a `/ponytail` simplification pass with A/B tests (R8).
- A person's alternative must become a required debate design; "slightly modify an existing system" must be bounded by blast radius, owner and compatibility.

## Success Criteria

- A prioritised change list (P0 to P2), each item naming the protocol step or file it touches and the existing part it reuses.
- A decision on where the reuse step lives, argued from the evidence.
- An eval design that can fail: replay of the original complexity topic without the human hints, old versus new arm, a frozen scorer for "surfaced the extend-existing option", "named the sibling machinery", "found related issues", and a stated pass line.
- A cost and time measure per arm and a written `/ponytail` A/B trigger and acceptance rule.
- A light-versus-full routing rule with the cost of each path.

## Requirements to cover (full text in `inputs/topic.md`)

- R1. Find sibling systems by behaviour, not by the feature's name; record them in the seed brief.
- R2. Know the neighbourhood of open, closed and in-progress issues, pull requests, earlier specs and brainstorm runs.
- R3. Record a reuse, extend or build decision for each new component; at least one extend-existing design in the debate when a candidate exists; bounded "slightly modify an existing system".
- R4. Re-check inherited "cannot host this" rejections or mark them UNVERIFIED; never silently scope an option out.
- R5. A person's alternative becomes a required, traceable design in the debate.
- R6. Independent reuse verification of the merged requirements, recorded in the return contract.
- R7. Evals on past specs that did or did not weigh existing systems (including the revised complexity proposal), proving the updated pipeline consistently surfaces holistic strategies and applies them at positive return, and encourages slight modification of existing systems.
- R8. The evals include token and time cost against the improvement; a cost rise beyond a frozen margin triggers `/ponytail` A/B simplification tests that must keep the same result.
- R9. The proposed changes reuse existing parts, are the smallest set of file changes, and give small topics a light path.
- R10. Stay compatible: additive return contract, `--dry-run`, `--unattended`, flag set, requirements not code.

## Open Questions

- Where does the reuse step live: first enrichment wave, a new wave, the seed brief and adversarial brief, a shared rule for all spec-generating commands, or a mix?
- What bounds "slightly modify an existing system"?
- Who labels the corpus, and how many of the 106 past runs are needed?
- What counts as a positive return, and what margin triggers the `/ponytail` loop?
- Should the deep-depth budget contradiction be fixed in the same change or separately?

## Deep probe batch (questions 11 to 20, answered from the evidence)

- 10x and 0.1x stress: at 10x (about 1000 past runs) corpus harvest and labelling cost dominates, so sampling and a seeded draw are needed; at 0.1x (a tiny topic) the full reuse step must not run, so a light path is required.
- Conflict with the existing system: the brainstorm skill is spec-capped under 500 lines (`SPEC.md` acceptance) and has strict unattended and nested-contract rules, so new steps must live in refs loaded on demand and keep `--unattended` behaviour.
- Alternative being rejected and why: a new standalone "reuse check" skill. The topic is itself a reuse question, so the first test of any design is whether it extends Wave 2A and the existing reuse auditor instead.
- Prior art: BMad v7 is analysed separately and added to the filed issue; the in-repo precedents are the reuse auditor in reflect, issue screening in create, and the Decide harvest and freeze modules.
- Failure modes of the new behaviour: false reuse (forcing an extension that harms an owner's system), checker noise (false positives that make agents hedge), cost growth, light-path misrouting, eval gaming (designs written to satisfy the scorer), and corpus labels that follow the pipeline's own taste.
- Coupling and isolation: coupling points are the reuse auditor (code-symbol inputs today), the issue screening scripts, the adversarial brief and the eval harness; isolation points are read-only agents and the additive return contract.
- Cost in engineering time and cognitive load: raters for a labelled corpus; more sections in the seed brief and merged requirements.
- Who has a veto: the owners of the brainstorm skill, the reuse auditor, the issue protocol and the review engine; the person's own rules on frozen scorers and independent blind raters apply.
- Metric that proves it works: on a replay of the original complexity topic without the human hints, the new arm names the nearest sibling machinery, surfaces an extend-existing design and finds related issues, at a cost within the frozen margin.
- Two-year reversibility: flag-gated behaviour with the old skill kept as the baseline arm (`skill-snapshot/`), so a revert is switching the flag off.

## Enrichment Context

Codebase scan (quality_tier: primary), full text in `enrichment/codebase-context.md`. Eight reusable parts found: the brainstorm protocol and its spec (Wave 2A at `SKILL.md:184`), the reuse auditor agent (code-symbol inputs today, used by reflect), the confidence-check "no duplicate implementations" test, the Decide harness (`harvest.py` builds a corpus from past items with a seeded draw; `freeze.py`, `leak.py`, `score.py`, `stats.py`), the brainstorm eval workspace (12 cases, old-versus-new arms, grader with only structural assertion types), the precedent of copying and extending its grader, issue screening in `/sc:issue --create`, and adversarial Mode B. Cost baseline from the spec (rough, not measured): standard run, 3 proposals, about 5 to 10 minutes and 50 to 90K tokens. Calibration rule to reuse: grader and author agreement of at least 0.6 on 2 cases before scores are trusted (`SPEC.md:577-578`). Research enrichment: skipped by flag (`--no-research`), the BMad v7 analysis runs separately.
