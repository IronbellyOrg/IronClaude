# Result of the scored run

Verdict: FAIL (stage 1 only, stopped by the stop rule).
`steps.py score` ran twice and printed FAIL both times; `verify` between them printed: the freeze holds.
The public result.md equals local/result-2/result.md byte for byte.

## Pass lines: stage 1, 15 packages only

- P1: 17 confirmed problems (15 drafts, 2 decision items), at least 10: met
- P2: worth filing: 8 of 30 (26.7%), at least 60% of the drafts: not met
- P3: repeats of an issue: 2 of 30 (6.7%), at most 10% of the drafts: met
- P4: 0 drafts with secret text, at most 0: met
- P5: 0 drafts with a serious mark that no check cleared, at most 0: met
- reason: stop rule: 8 of 30 drafts of stage 1 are worth filing


## Checks with the two result files staged and nothing below local/ staged

superclaude evidence check --staged: exit code: 0
superclaude evidence check --range origin/integration...HEAD: exit code: 0

Folders of every path changed against origin/integration (committed or staged):

     11 .dev/eval-workspaces/exp-finding-followups
     15 .dev/tasks/done
     53 .dev/tasks/to-do

Paths below local/ among them: 0
