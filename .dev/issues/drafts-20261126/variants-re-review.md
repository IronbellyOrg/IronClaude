## What was tried

Five variants of the spec-panel command exist only on one machine, under `~/.claude/commands/sc/`, and have no copy in this repository: `spec-panel-armb.md`, `spec-panel-diffgate.md`, `spec-panel-ledger.md`, `spec-panel-ponytail.md` and `spec-panel-stoprule.md`. On 2026-11-26 the owner decided: copy them to an archive folder, and open this issue to re-review them later against the review panel results and to explore iterating on them for better results. The copy was made and its sha256 hashes match the originals. Nothing else was done.

## Relevant files and links

- Archive copy (outside any git checkout, on the same machine): `/home/coder/workspaces/worktree-archives/IronClaude/spec-panel-variants-20261126/` (five files, 35 to 40 KB each).
- The repository's own command: `src/superclaude/commands/spec-panel.md`.
- Results to review them against: the tasklist review panel evaluation and its Recipe Ledger hold-out result (pull request 873, `.dev/eval-workspaces/tasklist-review-panel/`), the review panel unification research (issue 549, `.dev/tasks/to-do/TASK-RESEARCH-review-panel-run2-20261114-075454/RESEARCH-REPORT-review-panel-unification-run2.md`, rows Q-38 and axis 6.10) and the blocker program decision OD10 (`.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/02-brainstorm/merged-requirements.md`, risk RK16).
- The research says the variants stay private and only their contracts are ported; no research can settle keep or archive, so the owner decided.

## Done when

Each of the five variants has been re-read against the evaluation results, and for each one a written decision exists: align it with the repository command, retire it, or iterate on it with a stated test of whether the iteration beats today's `spec-panel`. Any variant kept is committed to the repository so it no longer lives only on one machine.

## Pick-up note

Work from the archive copy, not from `~/.claude`, so the original files stay untouched. Do not change `~/.claude` without the owner's say. Start with `spec-panel-ledger.md` and `spec-panel-stoprule.md`, because the Recipe Ledger result and the stoprule review loop are the two threads the research already ties to these variants.
