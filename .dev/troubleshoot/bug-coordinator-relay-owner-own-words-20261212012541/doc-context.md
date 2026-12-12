# Documentation Context Card

**Generated**: 2026-12-12T01:29:00Z
**Wave**: 1.5
**Scope**: src/superclaude/core/WORKER-CONTRACT.md

## Release context

- **Release**: None found
- **Artifacts**: none
- **Summary**: No PRD, TDD, spec or roadmap under `.dev/releases/current/` or `complete/` scopes the confirmation or relay rule (branch A returned `{"hit": false}`; files that mention `WORKER-CONTRACT.md` only edit other rows).
- **Confidence**: 0.0

## Architectural docs consulted

- `/home/coder/workspaces/worktrees/IronClaude/issue-1078/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` — verdict: `current` — describes the Ruling rule end to end including the three channels (lines 720, 725, 2207); lines 719 and 888 still say "only the person gives a Ruling (D2)" without the relay channel.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1078/docs/designs/orchestrator-mode.md` — verdict: `unknown` — tangential; treats a Ruling halt as person-only (line 492); predates the amendments.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1078/docs/designs/issue-closeout-coordinator-route.md` — verdict: `unknown` — low relevance.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1078/docs/designs/sc-closeout.md` — verdict: `unknown` — likely false positive (design Rulings, not the ledger concept).

> CAUTION: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md is internally inconsistent (lines 719 and 888 are older wording than lines 720 and 725); treat the older lines as advisory.
> CAUTION: docs/designs/orchestrator-mode.md, issue-closeout-coordinator-route.md and sc-closeout.md are `unknown` per the currency check; treat their claims as advisory, not authoritative.

## Restrictions / decisions that constrain the fix

- `src/superclaude/core/WORKER-CONTRACT.md:60` (WC-3, person's confirmation) — "A confirmation of a Ruling, a grant row or a pass record counts only when it is one of these three channels, naming the exact scope: (a) chat ... (b) dashboard ... (c) relay ... which quotes the person's words and names the exact scope, recorded with the channel (relay), the relaying coordinator's name, the person's quoted words and the time."
- `src/superclaude/core/WORKER-CONTRACT.md:62` (WC-3, never counts) — "a relay that does not quote the person's words or is not specific to the exact scope; ... a generic go-ahead; ..."
- `src/superclaude/core/WORKER-CONTRACT.md:65` (E-NO-RULING trigger) — "A Ruling line, grant row or pass record that the coordinator or a worker records without one of these three channels for that exact scope is \"executor-invented approval\"."
- `src/superclaude/core/WORKER-CONTRACT.md:67` (WC-17 plan approval) — "the coordinator's own word is never the approval" (left alone by the story).
- `src/superclaude/core/WORKER-CONTRACT.md:393` (WC-18 peer coordinators) — "A peer message never counts as the human's approval."
- `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:117,122` (typed --commit-tasks flag) — "typed by the person in the option prefix of this invocation"; "the executor never types `--commit-tasks` for the person."
- `src/superclaude/skills/sc-implement-protocol/refs/qa.md:254` and `refs/ledger.md:68` (Ruling provenance) — three channels only; `<what>` carries the provenance.

## Re-frame signals

- The reported refusal (2026-12-02) came from the pre-PR-1227 text; the documented behavior on `integration` already accepts a specific relay, so the symptom as stated is not the documented behavior today.
- WC-3 clause (c) says "a coordinator's relay" without limiting it to the worker's own coordinator; WC-18 (line 393) says a peer message never counts as the human's approval. The story's decision (relay limited to the owning coordinator) is not yet written into WC-3.
- The Ruling line's `<what>` provenance for a relay (ledger.md:68, qa.md:256) names the relayed words and the coordinator; WC-3 line 64 adds scope and date. The three places do not say the same thing.
