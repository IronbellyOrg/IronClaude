---
topic: "Brief 5: how the release phases prep, test, release and post-release are packaged (shared context in 00-SHARED-CONTEXT.md)"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-11T21:55:00+00:00
---

# Seed Brief: release-packaging

Sources: `/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/05-release-packaging.md` and `00-SHARED-CONTEXT.md`.
Verified facts (F1 to F11, C1 to C4) are in `enrichment/design-facts.md`; the self-answered dialogue is `dialogue.md`.

## Problem Statement

A whole IronClaude release has four phases: PREP (choose version, bump, cut changelog, write notes, regenerate retire data, open the prep
PR; by hand today, no skill), TEST (`/sc:release-testing`, issue 1267), RELEASE (`/sc:release`, issue 1269) and POST-RELEASE
(`/sc:post-release`, issue 1270). The first three are designed as separate commands and cross-reference each other. Clay asks what the best
packaging is: (1) one skill with modes, (2) one pipeline command that nests the phases and resumes by rerun, (3) separate skills per phase
with a thin pipeline command or none. Others may be added (for example prep only as a documented section, or a mode of a neighbour).
The decision also says what changes in the four designs and issues 1267, 1269, 1270. Nothing is built yet (F7), so the cost of changing is
edits to closed designs, not code.

## Known Context

- Every phase boundary except the last needs an owner act (F5, F9, dialogue Q7): merge the prep PR, say "promote now", give go or no-go, give the
  typed go, hand-merge the release and merge-back PRs. Every stop resumes by running the same command again; GitHub is the only state (F2, F3).
- Release-testing is long (about 7 h agent + 7 h live, up to about 15 h, up to 49 test issues, helper agents) and runs in ONE orchestrating session (F2).
- Never-as-worker commands get no `--unattended`; the nested-propagation rule is written for `--unattended` only (F10).
- A new command plus skill costs about 8 kinds of registration (F11); sizes are capped (F8).
- The identity file and its role words exist (F6); no branch name may be typed in a skill.

## Constraints

- Smallest design that does the job; every phase, flag, file, script, agent must trace to a need; end with a "Deliberately left out" list.
- Follow IronClaude skill practice: model on `sc-closeout-protocol` (127 lines), `sc-issue-protocol`, `sc-pr-submit-protocol`, `sc-sweep-protocol`.
- SKILL.md at most 127 lines, command at most about 100, scripts only where a step must be deterministic.
- Role words only (development, staging, release). Read-only on GitHub; no commits, pushes or tags in any repo.
- Owner rules: `/sc:pr-submit --monitor 3` for every PR, `--frozen-head` where the head must not change, `record.sh check` between testing and
  release, no headless `claude -p`, agents never use `--admin` or approve.
- No question to Clay; open questions go to the summary with a recommendation and what each answer does.

## Success Criteria

- A chosen packaging, with the reasons each other candidate lost.
- The exact command lines of one whole release, in order.
- For each phase: which skill or mode runs it, what stops it, what resumes it, what it hands on.
- The smallest edit list for each of the four designs and for issues 1267, 1269, 1270 (listed, not made).
- What is reused from existing skills; every cut; every assumed answer (recommendation first, then what flipping does).

## Open Questions

- Does a phase-spanning command save the owner anything, given an owner act sits at every boundary but one?
- Is nesting release-testing inside another skill safe for context, for a restart and for the never-as-worker rule?
- Where does PREP live (new skill, page section only, mode of a neighbour), and how much of it must be a script?
- Should the version be proposed by the model from the changelog headings, with the owner confirming?
- Is a read-only "where is this release" view needed, or does each command's own `state` suffice?

## Enrichment Context

Full files: `enrichment/design-facts.md` (my reading of the closed designs) and `enrichment/codebase-context.md` (helper agent, read-only; spot-checked).
Quality tier: codebase = primary-equivalent (direct reads plus one helper; no search-index tool used), research = skipped (`--research none`).

- Closest precedents: `/sc:pr-submit` (one state machine, `--monitor 0..3` is a ceiling, resume by run log), `/sc:issue` (two modes plus a level
  ceiling, durable handoff file), `/sc:workflow` then `/sc:implement` (two commands, file-path handoff, re-run resumes from a ledger). Only workflow
  to implement uses one command per phase with a path handoff (codebase-context sections 1, 3).
- A Skill-tool call runs the callee in the caller's own context window (helper's reading of the tool; not stated in repo text, UNVERIFIED). Many
  protocols already call other protocols that way (workflow to reflect, brainstorm to adversarial, coordinator to pr-submit and closeout). No sentence
  forbids a never-as-worker command being called from inside another command; the nested-propagation rule is written for `--unattended` only
  (codebase-context section 2, WORKER-CONTRACT.md:22-25).
- Resume in this repo is always "re-run the same command" keyed to a file on disk or to GitHub; only implement (ledger) and pr-submit (run log) have
  real resume code (section 3). `/sc:coordinator`'s saved-state verbs are not built.
- Cost grows with each new command, not with each mode: one command needs about 1 command + 1 skill folder + 2 plugin copies (hand-kept; 23 of 40
  commands are mirrored) + 2 routing-guide copies + 3 test-list edits + 2 new test files + 3 doc edits (section 4).
- The current release page does not match four phases: the go/no-go gate G1 to G9 straddles the merge (G1, G3 to G8 before, G2 and G9 after), and
  the page's "post-release" is merge-back plus follow-through (section 5). The closed designs already moved that split (RL 14).
- `.github/branch-roles.conf` exists (development=integration, staging=staging, release=master); origin has no `staging` branch yet (section 5).
