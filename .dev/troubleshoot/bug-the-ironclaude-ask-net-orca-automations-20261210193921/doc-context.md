# Documentation Context Card

**Generated**: 2026-12-10T19:48Z
**Wave**: 1.5
**Scope**: (none); components src/superclaude/cli/sweep/probes.py, src/superclaude/cli/sweep/report.py, src/superclaude/cli/asks/, src/superclaude/core/WORKER-CONTRACT.md

## Release context

- **Release**: None found (closest: issue packages .dev/issues/980, .dev/issues/1263, brainstorm 20261201-terminal-asks-without-dispatch)
- **Artifacts**: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1263/description.md, /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1263/issue-summary.md, /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261201-terminal-asks-without-dispatch/brainstorm.md
- **Summary**: No plan sets the window size or defines "coverage unknown". Issue 1263 observed coverage-unknown scans, keeps the precheck fail-open and puts the precheck cost out of its scope.
- **Confidence**: 0.35

## Architectural docs consulted

- `src/superclaude/core/WORKER-CONTRACT.md` — verdict: `current` — S14 covers every open worker terminal (:145); precheck exits 0 on unknown coverage (:157); only a later human user record settles an ask (:150); silent on the relay agent's own sessions and on asks with no Run.
- `docs/designs/orchestrator-mode.md` — verdict: `stale` — 256 KiB tail (:319, :402), byte limits proposed (:1016).
- `docs/user-guide/commands.md` — verdict: `current` — 256 KiB is a proposed value (:634).
- `.dev/brainstorms/20261204-issue-757-sweep-outside-session/design-spec.md` — verdict: `current` — ask_coverage JSON; "Ask coverage unknown (tail cut, no assistant record in it)" (:471).
- `.dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md` — verdict: `current` — issue 1142 case C3 requires scan == complete (:180).
- `docs/user-guide/observer.md`, `KNOWLEDGE.md` — verdict: `current` — nothing on these rules.

> CAUTION: docs/designs/orchestrator-mode.md is stale per the Section 2 currency check; treat its claims as advisory, not authoritative.

## Restrictions / decisions that constrain the fix

- `src/superclaude/core/WORKER-CONTRACT.md:157` (precheck exit rule) — "... exits 0 when there is an unrelayed ask, when ask coverage is unknown or when the scan failed, and exits 1 only when a complete scan found nothing."
- `src/superclaude/core/WORKER-CONTRACT.md:145` (S14 scope) — "It applies to every open worker terminal, with or without a Dispatch, including a session a person started."
- `src/superclaude/core/WORKER-CONTRACT.md:150` (answered) — "A marker ask stops being pending only when a later human user record ... appears"
- `src/superclaude/core/WORKER-CONTRACT.md:139` (cost) — "Costly probes (transcript tail, screen read) run only for workers a trigger fired for in this sweep."
- `src/superclaude/cli/sweep/probes.py:114` — tail size marked "proposed"; pinned by `tests/sweep/test_probes_allowlist.py:1983`.
- `src/superclaude/cli/sweep/probes.py:947` vs `src/superclaude/cli/sweep/models.py:242` — code says "no human reply", comment and 757 design say "no assistant record" (CONTRADICTION: both files cited; the code matches WORKER-CONTRACT.md:150).

## Re-frame signals

- The precheck exit rule is fixed by contract; the fix has to change which sessions or transcript reads produce "coverage unknown", not the exit rule.
- No document includes or excludes the relay job's own sessions; WORKER-CONTRACT.md:145 scopes S14 to worker terminals, so excluding the relay agent's own sessions does not violate a written rule but needs the contract to say so (owner's go).
- The 256 KiB window is a proposed value with an unmerged 4 MiB change on issue 1142's branch under owner hold; the M2 part (pending ask with no Run) is issue 1263's scope.
