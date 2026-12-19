# Candidate fixes (Wave 3 step 4), run 2

Cards and calibrated confidence (independent calibrators; every card saved with its sibling calibration file in this folder):

| Card | Lens | Declared class | Calibrated | Verdict | Structural flags |
|---|---|---|---|---|---|
| tier1-hypothesis.md | root-cause-analyst (Tier 1) | mixed / runtime_trace | 0.58 | ESCALATE low_confidence | none |
| tier2-root-cause-analyst-hypothesis.md | root-cause-analyst | mixed / runtime_trace | 0.50 | ESCALATE low_confidence | C7 `uncited` (cap 0.5) |
| tier2-system-architect-hypothesis.md | system-architect | doc_contract / source_static plus log_evidence | 0.67 | ESCALATE low_confidence | none |
| tier2-quality-engineer-hypothesis.md | quality-engineer | mixed / runtime_trace | 0.67 (0.58 if the runtime check is read strictly) | ESCALATE low_confidence | C4 `no_prereg_falsifier` (Fix directness already 0.5) |

All four cards share one capture set (the coordinator's 7 raw reads), so their agreement is a single observation counted four times, not four independent confirmations (the root-cause-analyst and architect calibrations say so). The calibrated range is 0.50 to 0.67. No card reaches 0.85.

## Clusters

| # | Fix | Supported by | Verdict |
|---|---|---|---|
| F1 | Define "empty prompt" once in src/superclaude/core/WORKER-CONTRACT.md and leave the six gate lines unchanged; state the limit that the read cannot tell a suggestion from a draft, so with text after `❯` a coordinator sends nothing and reports through L5; pin the definition and the unchanged veto lines in tests/skills/test_worker_contract.py | all four cards | consensus |

Merged refinements (each traced to a card; the merge is the orchestrator's, not a new claim):

- Definition content: quality-engineer wording (fresh `--screen` read for this decision; `source: screen` and `status: running`; the input box is every row between the two rule lines above the footer and holds only a lone `❯`; no spinner line, no `esc to interrupt`, no dialog text; any text after `❯`, including a placeholder, counts as not empty; an absent `draft` proves nothing; never type, clear, tab or accept to find out; missing, clipped, stale or unreadable box row is S11).
- Gate lines stay verbatim (architect and quality-engineer): :124, :132, :139, :141, :174, :321, :323, :324, plus :173 and :200, because test_worker_contract.py pins :241 (S12 sentence), :3916 (wake-order) and :4007 (:323 phrase).
- Anchor correction (orchestrator, from the architect calibration's pathology note): both cards place the paragraph "right after the S-state table", but the table (:119-133) already holds the first two gates (P1 at :124, P2 at :132). The merged anchor is immediately before the table header at :119, after the "Starting values" bullet at :117, so the definition precedes every gate that uses it. UNVERIFIED by editing: the placement has not been tried against the test at :3916.
- Name the new rule without the `api-error-` prefix (quality-engineer; `_check_rule` at test_worker_contract.py:856 routes that prefix into the API-error subsection).
- No placeholder or suggestion carve-out (quality-engineer; a `Try "` prefix test would let a coordinator type over a person's draft).
- One definition only; the two docs that restate the gate (SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842, :864 and issue-watcher-status-pipelines.md:178, :193) stay accurate and may take an optional pointer (follow-up, outside this scope).
- Delivery (architect, citations verified by the orchestrator: install_core.py:28 and :59; no plugins/superclaude or .claude copy of this file found by Glob): `superclaude install` copies core files to ~/.claude; `make sync-dev` is not involved for this file.

Observation the fix does NOT deliver: coordinators still do not prompt a worker whose box shows a suggestion. Quality-engineer, architect and root-cause-analyst all say so. The stronger remedy for restoring prompting is turning suggestions off for worker sessions (`promptSuggestionEnabled: false` or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false`, behaviour-definitions.md row 1). Architect and root-cause-analyst Grep found no site in this repository that builds worker launch settings (orca_worktree.py:1826-1829 passes none); Orca's `worker-start` and the ccsession-orca wrapper are outside what was read. It is outside the issue's stated scope, so it is an owner decision, not part of F1.

## Not a split

No two cards assert different mechanisms for the same observable, so Wave 3 step 4.5 does not apply. The variable the cards converge on (what `tail` and `draft` hold for a suggestion and a draft) is now observed for one Claude Code and Orca version pair (tier1-observation.md), so this is not the run-1 case of a consensus on an unobserved variable. Residual unobserved items: the incident's own screen text and versions, D6 (a suggestion then typed text in one session), a true permission dialog, wrapped boxes, `screen-unavailable` reads.

Validator rule A5 note for the reader: the system-architect card declares evidence_class `source_static` plus consumed `log_evidence`. Its one dynamic sentence (the read cannot tell the two apart) cites the captures, and the other three cards carry it as `runtime_trace`, so the dynamic claim has runtime evidence behind it in this run.

## Wave 4 (adversarial debate)

Skipped: one viable fix proposal (skip condition in the protocol). `adversarial_invoked: false`.
