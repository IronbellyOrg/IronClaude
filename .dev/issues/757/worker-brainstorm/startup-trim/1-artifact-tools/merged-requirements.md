---
adversarial_status: pass (self-assessed convergence 0.80, one agent, inline)
topic: Artifact tool definitions start-up cost
created: 2026-11-24
---

# Merged requirements

Base: P2 (subagent-only `disallowedTools`). Merged in: P1's documented switch and P3's launch-scoped variable as measured step-2 candidates.

## Requirements
1. R1. Add `disallowedTools: Artifact, ArtifactComments, ArtifactData` to every agent in `src/superclaude/agents/` that has no `tools:` line (20 files), plus the plugin mirror; sync and install by the repository's own commands.
2. R2. No change to any session that can publish today (main sessions, the built-in general-purpose subagent) in step 1.
3. R3. A new test pins R1 and the allowlist agents' absence of Artifact tools; existing agent tests still pass.
4. R4. Measure with the transcript method of the breakdown before and after; verify in a live subagent that the three definitions are gone and that a general-purpose subagent still has them.
5. R5. Before any global switch (C, D) or launch-scoped variable (E), prove in a disposable session that it removes all three definitions and reaches subagents.
6. R6. The owner decides step 2 (publishing needed or not, launcher ownership, tracked project key).

## Rejected
Override of built-in general-purpose by a custom file; reliance on tool search.

Full reasoning: `PROPOSAL.md`, `adversarial/02-debate-transcript.md`.
