---
claim_class: doc_contract
evidence_class: doc_static
verdict_direction: AFFIRM
consistency_with_docs: aligned
---
# Hypothesis: Core guidance omits an explicit pre-delegation research-capability check
**Agent**: root-cause-analyst
**Tier**: 1
**Timestamp**: 2026-11-24T11:49:47Z
**Cause class**: Other (documentation sequencing gap)
**Consistency with docs**: aligned
runs-in=unknown
## Claim
The core CLAUDE document names research-tool roles but contains no explicit requirement to check a proposed delegate's relevant tool capabilities before delegating research. This is a text-level omission, not an established cause of the historical bypass. Runtime causality remains UNVERIFIED; the current captures do not establish a fix.
## Evidence
- /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/src/superclaude/core/CLAUDE.md:22-26 names "Official library/framework docs", "Web search, current information", and advisory flags; analyst read the complete document without finding an explicit pre-delegation research capability requirement.
- /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/src/superclaude/core/RULES.md:192-195 already states "MCP > Native > Basic", delegation >3 steps, and Context7 strengths.
- /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/src/superclaude/agents/deep-research.md:5-19 declares proxy/direct Tavily and Context7 tools; lines 41-43 already specify preferred research tools. Declaration is not effective exposure proof.
- /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/.dev/issues/597/worker-debug-2/tier1-observation.md records two current ordinary-question captures, Context7-first and Tavily-first, both zero spawned delegates; not delegated controls.
## Proposed Fix
Conditional only: one short pre-delegation rule in /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/src/superclaude/core/CLAUDE.md beside research roles. Check declared tools plus available effective-exposure evidence, retain unknown when not established, preserve tool preferences, permission boundaries and native fallbacks. No automatic block or invented availability.
Proposed test, not implemented/run: a text-contract assertion requiring the capability check and unknown-exposure handling, preserving tool roles/fallbacks. It proves wording coverage only, not runtime routing.
## Confidence
Self-reported confidence: 0.50 overall; textual omission grounded, historical causal relevance not established.
- Evidence grounding: 1.0; complete core document and supporting policy read.
- Runtime check: 0.0 self-assessment; no delegated failure reproduced, locus unknown (calibrator applies doc_contract cross-tab independently).
- Symptom coverage: 0.5; addresses candidate instruction gap, not historical mechanism.
- Reproducibility fit: 0.5; current captures exercise another path.
- Fix directness: 0.5; wording localized, effectiveness unmeasured.
- Domain coherence: 1.0; core instruction domain.
## Risks
Unavailable exposure evidence could unnecessarily block research; preserve unknown and fallbacks. A passing text assertion is not causal/runtime repair proof.
## If I'm wrong, it's probably because...
Historical behavior depended on effective instruction loading or delegate tool exposure rather than this wording omission.
## Falsification standard
A text-contract assertion finding an existing explicit pre-delegation research capability requirement in the unchanged complete core CLAUDE document would falsify the text omission; no such assertion was executed. No discriminating runtime falsifier established.
## Evidence classification
Claim doc_contract, evidence doc_static; no runtime primitive-behavior mechanism asserted, so behaviour-definition fetch not applicable. Source clauses are directly inspected definitions, not inferred SDK/API behavior.
## Alternatives considered
Missing MCP preference or missing research-agent declarations contradicted by source. Effective loading or tool-exposure differences unresolved, not excluded.
## Grounding gaps
Diagnosability insufficient; /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/.dev/issues/597/worker-debug-2/diagnosability-context.md records absent decision context. Observation-kind trace, producer-count0, citation-check skipped empty menu. Child Augment unavailable, native floor used. Related config tests inspected, not run; no delegated-path coverage established. Historical effective inputs, backend health and delegate selection remain UNVERIFIED. No backend identity inferred.
