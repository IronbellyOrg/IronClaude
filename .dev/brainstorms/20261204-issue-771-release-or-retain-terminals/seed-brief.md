---
topic: "Coordinator release-or-retain duty for finished worker terminals after closeout (issue 771 remainder) @.dev/issues/771/issue-summary.md"
domain: code
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-04T05:58:00+00:00
---

# Seed Brief: coordinator-release-or-retain-terminals

## Problem Statement

The coordinator's "Post-merge finish" duty (`src/superclaude/core/WORKER-CONTRACT.md`, bullet at line 446 and its sub-bullets) ends at worktree cleanup. After `/sc:closeout` reports an issue done, nothing tells the coordinator to release that issue's worker terminal, or to keep it on purpose with a written reason, or to look through the project's Run for finished workers that still hold a terminal. A finished Task can therefore leave an unaccounted terminal. This is the requirement folded in from closed issue #800. Whether the release needs the owner's yes is unanswered.

## Known Context

- Delivered and not to be rebuilt: PRs #978, #987 (design), #1012 (rules and tests), #1125 (A5 enabled, pull request number), #1149 (A5 wording). #1133 added fresh hand-back rounds and named stops; #1165 recorded standing order O5.
- Existing sub-bullets of Post-merge finish: Saved number and notice, Merge check, Not-done result, Other closeout results, Cleanup. Cleanup already asks one question ("Archive and then delete worktree <path>?") and acts only on the person's yes for that exact worktree.
- Line 446 says the duty "never removes anything without the person's own yes in chat". Standing order O4 (line 312) lets the coordinator decide small low-risk steps itself but sends "destructive or outward actions not ordered" to the owner. Line 318 says no order changes S14 (only the person's own answer settles a terminal ask).
- The Closure clause (line 439) already lets the coordinator close another session's terminal under four conditions (handle recorded, not the coordinator's own, handoff `handed-off`, idle empty prompt on two reads 5 minutes apart) and only via `orca terminal close --terminal <handle> --tab --json`. It covers the claim session, not a worker's Dispatch terminal.
- Run rule (line 440): one Run per coordinator; other Runs are read-only (`worker-list --run`, `task-list --run`).
- `/sc:closeout` never releases, stops, abandons or messages a worker (`src/superclaude/commands/closeout.md`, design D15). Settlement must stay outside it.
- Installed Orca option syntax for worker release/retain and the live reclaimable-row behaviour are not known yet.

## Constraints

- Scope: coordinator rules in WORKER-CONTRACT.md, relevant design/reference wording, regression tests. No new watcher, CLI state machine, or wider coordinator-wave work. If executable work in another subsystem is needed, re-estimate.
- Never release while a hand-back may still be sent (`left_open`, `remaining` pending, partial, stopped closeout). Never use stop or abandon as a substitute.
- Release only the right worker: scoped to the project and its Run; the Dispatch id comes from Orca via the recorded handoff.
- Repeat-safe: a repeated wake must not settle twice; failures are reported, never silently passed.
- Cannot treat the issue text, this brief, or the 2026-12-03 small-step order (O4) as the owner's answer to the consent choice.
- Edit `src/superclaude/` only (never `.claude/` mirrors); never hardcode `src/superclaude/` paths in installed primitives.

## Success Criteria

- A finished fixture Run accounts for each relevant worker by release or a recorded retention reason, with no unexplained project-owned reclaimable row.
- Tests prove: no release on not-done or pending hand-back, none without required consent, none outside the project/Run, none on a repeat wake, and no stop/abandon fallback.
- A recommended answer to the consent choice, with each answer's effect stated, ready for the owner.
- The closeout "never controls terminals" rule is intact and tested.

## Enrichment Context

Full artifact: `enrichment/codebase-context.md` (quality tier primary; research skipped, no external framework in the topic).

- Orca `worker-list` rows already carry `terminalState` (`active`, `reclaimable`, `retained`, `released`), per-state `counts`, `projection.nextAction.kind` and `resource.retainedReason`. The sweep classifier already pairs `reclaimable` + `release`. So rows can be identified with an existing read; no new tooling.
- Real run, 2026-12-03: 769 rows, 76 reclaimable (73 succeeded, 3 failed), 175 retained (131+4+18+16+6 per README lines 18-22), 517 released, 1 active. The problem is real, not theoretical.
- `src/superclaude/cli/issue_pipeline/release.py` "release-worker" is the old launch-guard release, unrelated to terminals. Do not confuse.
- Installed release/retain verbs and options are NOT verified: this session's launch-level guard blocks every `orca` command.

## Open Questions

1. Does release need the person's yes (same yes as the cleanup question, a separate yes, or an explicit exemption as terminal accounting rather than removal)?
2. Order: release before the cleanup question, with it, or after archive and retire? What happens if the person gives no cleanup yes?
3. What exactly counts as "retain with a reason" and where is it persisted (run note, keyed by pull request number)? What outcome does the Run check report when retained rows remain?
4. How is a "finished worker still holding a reclaimable terminal" identified from existing Orca reads without new tooling?
5. How does the rule interact with the Closure clause, which has stricter idle-read conditions?
