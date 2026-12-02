# Re-review 1 of plan TASK-WF-followupSource-20261201-120808 (regenerated plan)

Reviewer: reflect-reviewer (sonnet), read-only. Prior blockers B1 to B9: all resolved.

## Findings block

- F1 | Blocking (Missing) | tests/skills/test_worker_contract.py:3727-3751 (scan at 2279-2333) | `test_every_write_verb_hit_is_classified` pins by exact stripped text every `gh pr` and `gh api` line of `settle.sh` (the closeout script path is the constant at line 2349). Task 4's audit must fetch the pull request (the `PRJ=$(gh pr view ...)` call, `settle.sh:780`) before `find_issue` and `verdict_load` can run. The plan never says to keep that fetch byte-identical or to add a classification row. | Task 5's acceptance run of `tests/skills/test_worker_contract.py` fails when the audit adds a differently worded `gh pr` or `gh api` line, and the plan names neither the table nor the step.
- F2 | Medium | plan Task 6 acceptance | `git rev-list --count @{u}..HEAD` errors when the branch has no upstream; the `HEAD == baseline` check already proves no commit.
- F3 | Medium | settle.sh:771-774 and 259-281 | The plan does not say how `audit` handles `--match differs` (`why=merge_differs`) and the other `find_issue` outcomes (`not_an_issue`, `no_issue_named`, `several_issues`); its closed `why` set lists only three tokens.
- F4 | Medium | tests/skills/test_closeout_protocol.py:1230-1261 | `test_settle_script_source_scan` forbids the strings `gh issue reopen`, `gh issue edit` and `git add` anywhere in `settle.sh`, comments and usage text included, and requires `--repo` on every `gh issue` or `gh pr` text hit.
- F5 | Note | tests/commands/test_closeout_command.py:114-123 | The Will and Will Not bullets of `closeout.md` must equal those of `SKILL.md`.
- F6 | Note | settle.sh:283 | A lookup failure prints no `n=`.
- F7 | Note | tests/issue_pipeline/test_brief.py:257-258 | A governed brief must not contain the strings of a commit, a push or `/sc:pr-submit`.

## Counts

finding_counts: blocking 1, label_high 0, medium 3, note 3.
