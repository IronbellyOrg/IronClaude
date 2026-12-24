model: gpt-6.1-sol family: gpt rung: T1 launch: opus
family-fallback: no GPT spawn path is verified on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T17.AC1 | Each test compared a few chosen properties, so anything outside them could change unseen. The anthropic-only test checked only the template name of the returned grader (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/attempt-2.diff:129-134`, confirmed by `/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/review-2.md:8-8`). The reflect and workflow tests reused a reader that skips when the heading is missing (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/attempt-2.diff:18-22`, confirmed by `/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/review-2.md:9-9`). | Read each command through one strict reader that never skips. Compare the exact command text, the full reviewer rows and the exact grader result (models, or named refusal reasons) with written-out expected values. |
| T17.AC2 | Not missed: it was met (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/review-2.md:6-6`, `/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/extras-2.log:1-10`). | Edit only the two named test files, then repeat the full run and the unchanged-files check. |

differs-by: every consumer is compared with one complete expected record (exact command text, reviewer rows, exact grader or exact refusal) through a reader that can only pass or fail, instead of asserting selected properties through the inherited reader that can skip.

steps:
1. **Strict reader.** In `/home/coder/workspaces/worktrees/IronClaude/issue-1438/tests/review/test_review_cross_caller.py`, add a helper that returns the text between a start and an end marker. It asserts that the start marker occurs exactly once and that the end marker follows it. A second helper asserts that the text holds exactly one `_RESOLVE` match and that its raw text, placeholders included, equals the expected string. Use `assert`, never `pytest.skip`, `.index` or an unchecked `split`.

2. **Expected command texts** (compared with what is read from the file, never used in place of it):
   - Document review loop, whole prompt file: `--run-id <loop id> --kind <first or re-review>`
   - Reflect, from `**Panel-mode steps` to `### 4.5 `: `--template @wonsol --run-id <reflect run id> --kind first --env anthropic-only --hard-exclude-class <executor class> --strict-distinct`

   This catches three changes that leave the reviewers the same: a dropped `--hard-exclude-class` (which `_resolve_args` strips), an added `--env anthropic-only` in the loop, and a second command later in the block.

3. **Rewrite `_reflect_panel_engine`** on that reader and remove its skip. Also assert that reflect's `--t2-engine` flag line still says ``default `panel` ``. Correct the module docstring, which still says leg B is skipped. Keep `_resolve_args` for filling in values.

4. **Workflow reader.** Take the text between `## Wave 4 — Reflect` and `## Wave 4R`.
   - Assert that the backticked `/sc:reflect ...` calls in it are exactly `["/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md"]`.
   - Assert that "defaults for every other flag" is present, and that `--t2-engine` and `--tier` are absent.
   - Then return the reflect reader's result.

5. **Reviewer rows.** Compare `(reviewer_id, model, stand_in, launch)`, plus `template_id` = `wonsol`, `environment` and `review_kind`.
   - Anthropic-only, loop: `t5a-1` Sonnet, False, `sonnet`; `t5b-1` Haiku, True, `haiku`; `t5c-1` Haiku, True, `haiku`.
   - Anthropic-only, reflect and workflow: the first two of those rows.
   - Gateway, all three: `t5a-1` muse-wonder-1.0, `t5b-1` gpt-6.1-sol, `t5c-1` muse-ember-1.1, each False and None.

6. **Run each command exactly as written first**, once with `T3Model01` unset and once with it set.
   - The loop must give the anthropic-only rows, then the gateway rows.
   - Reflect and workflow must give the anthropic-only rows both times. Only after that, override `--env` to get their gateway rows.
   - For the loop, also run `--kind re-review` and expect only the `t5a-1` row in each environment.
   - For reflect, add `--hard-exclude-class haiku` and expect only the Sonnet row.

7. **Packaged graders.** For every distinct model in the resolved rows, run `panel grader` in that same environment and compare the exact result:

   | Environment | Judge | Expected |
   |---|---|---|
   | gateway | gpt-6.1-sol | `grader-a`, models exactly `["muse-wonder-1.0"]`, and that seat list is in the packaged evaluated file |
   | gateway | either Muse model | exit 1, `FamilyCollision`, `grader-a: the resolution ['claude-sonnet-5-6'] equals no evaluated passing arm`, `grader-b: no model left` |
   | anthropic-only | Sonnet | exit 1, `FamilyCollision`, `grader-a: no model left`, `grader-b: stand-in seat in tier5c` |
   | anthropic-only | Haiku | exit 1, `FamilyCollision`, `grader-a: the resolution ['claude-sonnet-5-6'] equals no evaluated passing arm`, `grader-b: no model left` |

   On success, also check `environment`, `judge_models`, and that the picked family differs from the judge's.

8. **Anthropic-only fixture test.** Reuse `_template` and `_evaluated_file` from `/home/coder/workspaces/worktrees/IronClaude/issue-1438/tests/review/test_review_panel.py`.
   - List Opus, Sonnet and Haiku as evaluated solo arms. The failed version listed only Opus, so a same-family pick had no evaluated arm to match.
   - Pass candidates in this order: one that would give the judge's own model (`tier1b` for Sonnet, `tier4` for Haiku), then `tier2`, `tier2b`, `tier3`, `tier5b`, `tier5c`, then `tier1a`.
   - Expect the `tier1a` template, models exactly `[Opus]`, `stand_in` False and that arm.
   - Expect the full rejected list in order. The own-model candidate says `no model left`. The five stand-in tiers say `stand-in seat in <tier>` for a Sonnet judge and `no model left` for a Haiku judge.

9. **Tier 4 differs from the task text.** The task lists it as a stand-in tier, but it contains Haiku itself (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/src/superclaude/cli/review/data/review-tiers.default.json:10-10`), so the resolver does not mark it as a stand-in. Do not assert a stand-in refusal there. For a Sonnet judge, assert that a lone `tier4` candidate returns Haiku with `stand_in` False, and report the difference in the handoff. The criterion itself does not name tiers, so this is not a dispute.

10. **Decide.** Assert that the `review-panel.decide-eval-*.json` files on disk are exactly the four expected names. With the existing `RUN_ID` and `--env gateway`, pin `template_id` and the ordered models:
    - `solo-t1b`: Sonnet
    - `solo-t3`: glm-5.4
    - `small2`: glm-5.4, qwen4-max
    - `small3`: gpt-6-luna, qwen4-max, glm-5.4

    For each model as judge, expect `grader-a` with exactly `["muse-wonder-1.0"]`.

11. **Reflect profile test.** In `/home/coder/workspaces/worktrees/IronClaude/issue-1438/tests/review/test_review_panel_reflect_profile.py`, add one test that imports the strict reflect reader and the expected values.
    - Inside the test, clear the four review variables, set `HOME` and the working directory to `tmp_path`, and only then load the tiers.
    - Check the as-written rows, the gateway rows (exactly three reviewers), `_REFLECT_MAX_REVIEWERS == 3`, and the step 7 results.
    - Leave the existing four-reviewer refusal tests in that file as they are.

12. **Permanent change-detection test.** Point the path constants at an edited temporary copy, assert that the edit really changed the text, and expect `AssertionError` from the reader. Cases:
    - reflect heading renamed
    - reflect command removed
    - reflect command duplicated
    - reflect template, `--env`, `--strict-distinct` or `--hard-exclude-class` changed
    - reflect default engine changed
    - `--env` added to the loop command
    - workflow call removed, or given `--t2-engine legacy`

13. **Break the grader temporarily, uncommitted.** Confirm that the new tests fail each time, then undo it:
    - return the judge's own model in anthropic-only only
    - the same in gateway only
    - disable both family checks
    - disable the stand-in check
    - disable the evaluated-arm check
    - return a different evaluated model, such as qwen4-max

14. **Final checks.**
    - Run the two files with `uv run pytest <both files> -v -rs` and require zero skips, because a skip inside step 12 would show as skipped, not failed.
    - Run `uv run pytest tests/review -v`, then `scripts/ruff.sh format --check` and the lint check.
    - Confirm that `git diff --stat` lists only the two test files.
    - I ran no tests. The expected rows and refusal texts come from reading the resolver and data files, so if one differs on the first run, find out why before changing the expected value.
