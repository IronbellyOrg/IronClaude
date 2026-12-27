review: 1 of 4

# Plan review: TASK-WF-issue1666Part10T-20261227-141600

Verdict: FAIL (3 blocking, 8 medium, 3 note). "Plan" is that package's plan file. "Walk" is `.dev/tasks/done/TASK-WF-recorderWalk-20261227-103651`.

## Findings

- B1 Blocking (Decision): the plan says the issue's 1% recorder line is "measured from the verdict's numbers" without saying how (plan Task 1; `.dev/issues/1666/issue-body.md:48`). Summed over all models and kinds the first package is short about 0.04% and meets it; per model and kind it misses badly (walk `artifacts/verdict.md:15-26`). Fix: show both, per package total and the worst model and token kind, each with how many of the 12 are within 1%; say that cached tokens dominate the total; test both figures.
- B2 Blocking (Decision): "elapsed and working seconds" per package is undefined. `record.rows` returns task rows, round rows inside tasks, review rows that count replies again and rows outside tasks, with no package value (`expcost/record.py:293-307`). Fix: sum `wall_s` and `work_s` over rows of kind `task`; say this is task time only while token counts cover the whole session; test with a round and a review present.
- B3 Blocking (Missing): the result omits the four packages and three sessions left out on purpose (walk `artifacts/walk.md:100-112`); the source asks for every failed or left-out run with its reason. Fix: list all seven from `left_out_packages` and `left_out_ids` of `walk.json`, with the reason from the walk plan (`TASK-WF-recorderWalk-20261227-103651.md:75`: all work of issue 1666, and the three exploration sessions), note that `recorderWalk` was never a candidate, and cover this in the made-up study test.
- M1 Medium: the plan does not say package token figures are summed over models. A summed shortfall can be under 3% while one model fails. Fix: say how they are summed and rounded and that the verdict is per model.
- M2 Medium: the two owner answers in walk `artifacts/pass-rules.md:115,239` are plain text, not quote blocks, so the guard skips them. Fix: include both, marked "not run".
- M3 Medium: known limits are not required. Fix: add the recorder rule's limits (ruleCheck `artifacts/pass-rule.md:27-33`), that 11 of 12 packages are issue summaries (`walk.md:7`) and that 38 of 41 "recent" rejections were never checked (`walk.md:32`).
- M4 Medium: a two-value mark does not fit every line. `issue-body.md:41` and `:43` are partly measured; `:52` was applied; `:41` and `:52` are quoted twice. Fix: allow "partly" and "applied".
- M5 Medium: `git diff --name-only origin/integration` omits untracked files. Fix: stage first or also save `git status --porcelain`.
- M6 Medium: `.dev/issues/1666/` is untracked yet the freeze names files there. Fix: list them with sha256 under "kept out of git" and say whether any log over 1000 lines was left out.
- M7 Medium: "No private file is in git" has no saved check. Fix: repeat the check of walk `artifacts/t4-private-check.md`.
- M8 Medium: the new module gets no style check. Fix: add `ruff check` on the experiment folder.
- N1 Note: show the `incomplete` flag of `record.rows` beside the seconds.
- N2 Note: the verdict file has no saved hash; put its sha256 in the result.
- N3 Note: ruleCheck `artifacts/freeze.md:11` holds an old hash in prose; read hashes from the table only.
