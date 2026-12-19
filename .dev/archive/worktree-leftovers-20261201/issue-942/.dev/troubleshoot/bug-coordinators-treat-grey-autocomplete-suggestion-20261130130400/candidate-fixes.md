# Candidate fixes (Wave 3 step 4)

Cards: tier1-hypothesis.md (calibrated 0.30), tier2-root-cause-analyst-hypothesis.md (0.30), tier2-system-architect-hypothesis.md (0.30), tier2-quality-engineer-hypothesis.md (0.30). All four calibrated ESCALATE / low_confidence; the three Tier 2 cards confirm the Tier 1 mechanism instead of competing with it.

| # | Fix | Supported by | Verdict |
|---|---|---|---|
| F1 | Add one defined term for "empty prompt" to src/superclaude/core/WORKER-CONTRACT.md next to A3 and the input veto; S3, A3, S12 (:174) and the continuation bullets (:321-324) use it; unclassifiable, contradictory, stale or absent fields mean S11 (send nothing); a recognised suggestion is never permission to type; with no reliable plain-text distinction the veto stays and the limit is written down. Pin it in tests/skills/test_worker_contract.py. | Tier 1, root-cause-analyst, system-architect, quality-engineer | consensus |

Variations the merge keeps:

- root-cause-analyst: name the probe (`orca terminal read --terminal <handle> --screen --json`; evidence = last prompt row of `tail` and `draft`; the default read does not count). Kept.
- quality-engineer: "positively empty" needs a fresh read in which `draft` is present and empty; an absent `draft`, `source: screen-unavailable`, stale or contradictory fields mean S11; text matching a suggestion proves nothing; suggestion text is data only; new `RULE_PHRASES` key `empty-prompt-definition` plus exact-line pins for :139, :141, :132. Kept. This corrects the Tier 1 and root-cause wording that treated "draft absent or empty" as evidence of empty; the tasklist row D1 was corrected to match.
- system-architect: the one canonical file is WORKER-CONTRACT.md; docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842 and :864 and docs/designs/issue-watcher-status-pipelines.md:178 and :193 restate the probe and may take a one-line pointer. Kept as optional.

Alternative, not proposed (outside the issue's stated scope): turn suggestions off for worker sessions with `promptSuggestionEnabled: false` or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false` (Claude Code documentation, behaviour-definitions.md row 1). It removes the ambiguity at the source, but covers only sessions this repo launches. It becomes the better follow-up if tasklist rows D2, D4 and D5 show that no field separates a suggestion from a draft.

Not a split: no two cards assert different mechanisms for the same observable, so Wave 3 step 4.5 does not apply. The converged variable (what `tail` and `draft` hold for a suggestion) is unobserved in this run; its probe rows D2-D5 (plus D7, D8) are already in diagnosability-tasklist.md and nothing in the fix text may state the result before they run.

Wave 4 (adversarial debate): skipped, only one viable fix proposal (skip condition in the protocol).
