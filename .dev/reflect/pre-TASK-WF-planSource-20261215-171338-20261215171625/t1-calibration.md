# T1 card blind calibration (confidence-calibrator, class opus; reviewers are sonnet and haiku, so calibrator_diversity: full)

C = 0.59 (arithmetic mean of 0.75, 0.55, 0.45, 0.60, 0.60)

| Dimension | Score |
|---|---|
| Citation grounding | 0.75 |
| Coverage completeness | 0.55 |
| Deviation-classification clarity | 0.45 |
| Risk surface coverage | 0.60 |
| Recommendation actionability | 0.60 |

Calibrator notes (saved by the orchestrator from the agent's returned text):

- Cited lines that held: source.md:3, :49, :177; tasklist:19, :128-131, :180, :186, :100, :69-75, :229, :234, :260; matrix numbers (5 parsed, 38 inferred, union 0.9535, unmapped INF-004 and INF-031, ratios 0.6 for INF-009 and INF-025, 16 tasks).
- Citations that failed: F1 "tasklist:186-ff" (Task 12 starts at :190, its disabled-job rule is at :194); F3 "tasklist:88" (heading only, the quoted text is at :92); F2's stated reason (neither the owner check nor the spec names `/usr/local/bin/coordinator-ensure` or the lock path; the real conflict is the "quote every argument" bullet at :257 versus `${HOME}/...` and `~/.claude/projects` defaults in the call line); F4 attributes "no worktree may be created" to the plan's rules (it comes from the repository CLAUDE.md).
- Missed by the card: the plan does not follow two settled findings of its own source. Source F2 says a missing `reuseSession` counts as not reused (source.md:347) but Task 12 says "unknown is not false" and returns `exists` (tasklist:194). Source F4 requires creating or verifying the new job before the old one is removed, or stopping with the old job intact (source.md:349) but Task 12 removes first and accepts the loss on a failed create (tasklist:196). Smaller: spec F3 scopes the `--fresh-session` check to include the contract text, Task 11 (tasklist:187) drops it; weak matches INF-005 and INF-016 are unrelated pairings and are not mentioned.
- Findings F1 to F5 carry no severity grade; F4's recommendation is self-contradictory; F5 has no recommendation.
- Not checked: the routing line's reference to section 5.3 rule 4; whether `orca automations create` has a disabled option.
