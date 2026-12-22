| Status | Result |
|---|---|
| DONE | Scored the Tier-1 card on 5 dimensions after reading 22 of its cited ranges. |
| NEXT | None. |

**Calibrated confidence: 0.74.** The card reports 0.92, so the delta is -0.18. The card's evidence is accurate. It loses points because it has no stated recommendations and leaves out some verification results.

I scored the dimensions before looking at the self-reported number. I read the card and the files it cites. I also read the driving spec, the tasklist and `progress.md`, because Coverage needs them.

| Dimension | Score | Evidence |
|---|---|---|
| 1. Citation grounding | 0.95 | I read 22 cited ranges and all matched. Examples are `runner.py:77`, `:595-605`, `:520-591`, `:743-744`, `test_preview_matches_process.py:58/76/94/118-120/10-13` and `test_promote_plumbing.py:50-55/86-90/102-107`. The `commands.py:431-432` and `:514-558` ranges, the guide lines, the G03 lines and the log lines (`t1-unfixed-fail.log:196` "30 failed, 2 passed", `t3-regression-pass.log:14` "32 passed", `t6-make-test.log:44628` "44433 passed") also matched. A few ranges are loose: `runner.py:632-634` includes the `mkdir` line, and `test_promote_plumbing.py:11` is only the import. |
| 2. Coverage completeness | 0.75 | All six plan tasks have a row, plus ruff, pytest and the make-test result. Three things are missing. The card never mentions mypy. `artifacts/t4-mypy.log:9` shows "Found 4 errors in 2 files", and `progress.md` marks typecheck as `fail` for T1-T4. Plan task T4's acceptance check compares that log with the baseline, and the card doesn't say whether it was met. The plan's lint, docs-parity and release-steps logs aren't cited. The spec's acceptance items (no-credentials, options-line, 300 KB tasklist) are covered only by the single "32 tests" count. |
| 3. Deviation-classification clarity | 0.70 | Every task row says `none`, and every observation is labelled "non-blocking". That is clear but flat: there is no class scheme. The hypothesis says "no drift", yet Observations 4 and 5 are process deviations. Those are the five-file limit with no scratch-file exemption, and two saved reviewer prompts that differed from the template. The README at `superseded-prompts/README.md` confirms both prompts were replaced. |
| 4. Risk surface coverage | 0.75 | It names the `--tmux --print-command` gap, the issue 565 pin that will fail on purpose, and the stale guide sentence at `:193`. Not covered: the pre-existing mypy errors, whether the 44433-pass full run came after the final edits ("earlier" is not pinned), and the byte-identical legacy-output claim. For that claim I could only check the code path (`argv + "\n" + _build_prompt()`) against the plan. I had no `git diff` access. |
| 5. Recommendation actionability | 0.55 | There are no explicit recommendations. Observations 1, 2 and 4 name follow-ups but give no owner, issue or next step. Observation 4 says "known follow-up Medium (not repaired)" without saying where it is tracked. The Tier-2 escalation caveat is recorded, which helps, but nothing tells the reader what to do next. |

**Mean:** (0.95 + 0.75 + 0.70 + 0.75 + 0.55) / 5 = 3.70 / 5 = **0.74**

**Citations I could not verify:** none were contradicted. I could not check these:
- **Byte-identical legacy output:** I had no `git diff`, so I couldn't compare against base commit `58fbb420`.
- **Observation 6:** the `chmod 755` and `make sync-dev` changes touching no tracked file. There is no artifact for it in the card.
- **`runner.py:595-605`:** I did not search the whole module to confirm the plan's "exactly one use of the predicate" check.
- **`test_preview_matches_process.py:94`:** this is the `def fake_process` line. The `@pytest.fixture` decorator sits at line 93, which is only a cosmetic offset.

Card path: `/home/coder/workspaces/worktrees/IronClaude/issue-563/.dev/tasks/done/TASK-WF-remediationSourc-20261222-034024/artifacts/reflect/post-hc5/t1-card.md`

I did not write any files.
