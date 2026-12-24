# Pre-execution reflection: TASK-WF-designSpec-20261224-004032

## In plain words

Background: an independent check of the implementation plan for issue 1715 (pull request 1) against its design, before any code is written.
What each answer does: No answer needed.
Risks: one blocking gap is open (the operator would not see why a repository was refused). The review used one reviewer, not two.

## Verdict

- Mode: pre. Tier reached: 1. Calibrated confidence: 0.75. Verdict: one blocking finding, to be repaired before approval.
- WARN: the rules call for a second reviewer class (confidence below 0.85, three domains), but only one class was eligible: sonnet is the plan author's class, and haiku maps to a gateway tier whose pool holds glm-5.4, which the brief forbids picking automatically. Executor exclusion degraded: true.
- Citations: 27 total, 27 re-read, 0 dropped. Inferred: 1 (F6, GitHub redirect behaviour after a transfer, not verified).
- Calibration scores: citation grounding 0.90, coverage 0.72, classification clarity 0.62, risk coverage 0.70, actionability 0.82.

## Coverage

Requirements R1 to R7 and R11 to R13 each have a plan task. Partial: AC34 (F1), AC36 (F3, F4). R8 to R10 are out of scope on purpose. The fourth issue criterion is covered for its first half only, as the plan's Constraints say.

## Deviations table

The full table with evidence is in `reviewer-cards/reviewer-1-card.md`; all eight rows survived the citation re-read.

| Id | Grade | Label | Finding |
|---|---|---|---|
| F1 | Blocking (Missing): affected action: the `run-all` line for a refused repository | MEDIUM | The clear refusal reason is never printed (`src/superclaude/cli/issue_watch/cli.py:561-562`; `dispatch.py:66` has no reader) |
| F2 | Medium: | MEDIUM | The template handoff still says to allow only `IronbellyOrg` (`docs/designs/issue-watcher-zero-setup-coder-handoff.md:33,41`) |
| F3 | Medium: | LOW | Narrowing checks the origin, not the config's `repo` (`dispatch.py:377,416,454-458`) |
| F4 | Medium: | MEDIUM | The `allowed_owners` check's letter case is unstated (`defaults.py:113`, `repos.py:119`) |
| F5 | Medium: | MEDIUM | Upgrade checks miss a defaults file that stops all projects (`cli.py:630-634`) |
| F6 | Medium: | LOW | A transferred repository is not detected (`repos.py:135-140`) [INFERRED] |
| F7 | Note: | LOW | Task 1's list of tests is incomplete |
| F8 | Note: | LOW | Task 8 names no test command |

finding_counts: blocking=1 label_high=0 medium=5 note=2
