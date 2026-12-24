model: gpt-6.1-sol family: gpt rung: T1 launch: opus
family-fallback: no GPT spawn path is verified on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T17.AC1 | Each attempt ran one filled-in version of each command, but the instruction files describe several. The loop's command serves first reviews and re-reviews (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/src/superclaude/rules/prompts/document_review_loop_prompts.md:73-73`), and a re-review takes a different branch in the resolver (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/src/superclaude/cli/review/panel.py:620-625`). Attempt 3 pinned the placeholder text (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/attempt-3.diff:41-46`) but ran only the one filled form (same file `:159-165`). That is the open finding (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/review-3.md:10-10`). **Three more gaps of the same kind remain.** (1) Reflect passes the executor class when it is known and drops the option only when it is unknown (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/src/superclaude/skills/sc-reflect-protocol/SKILL.md:340-340`, applied to the default engine by `:362-362`); only the dropped form was run. (2) The loop has no `--env`, so the shell decides (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/src/superclaude/cli/review/panel.py:505-514`); gateway was tested only by adding `--env`. (3) The three-seat Decide template was run without the options Decide uses (`attempt-3.diff:241-241` against `/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/decide-eval/studies/owner30-s4/arms.json:10-11`). The deliberate breaks covered none of these (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/extras-3.log:13-23`). | List every form each consumer's instructions allow. Run each as written, and compare the whole printed resolution with a saved copy made by the code from before this plan. Keep attempt 3's exact grader checker. |
| T17.AC2 | Not missed: review 3 marks it met (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/review-3.md:8-8`), backed by full passing runs (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/extras-3.log:1-12`). | Edit only the two test files and add one new fixture file. Change no existing fixture. Record the same evidence again. |

differs-by: the tests run every form of a consumer's command that its instructions allow and compare the complete output with a saved pre-change copy, instead of running one filled-in form and comparing selected fields.

steps:
1. **What must be pinned:**
   - Review kind: first and re-review, for the loop.
   - Executor class: unknown (option omitted), `sonnet`, `haiku` and `opus`, for reflect and for workflow through reflect.
   - Environment choice, including what applies when `--env` is absent.
   - The default review kind when `--kind` is absent. Decide's commands rely on it.
   - The run id's effect on Decide's random seats, using two run ids that give different orders.
   - The exact command text, and that each block holds only one resolve command.

2. **Restore from attempt 3.** Reapply `attempt-3.diff` as the base. Keep the skip turned into an assert, `_check_grader`, the stand-in test with its tier 4 wording, and the default-engine check. The steps below change the rest.

3. **Let the reader fill each form.** In `/home/coder/workspaces/worktrees/IronClaude/issue-1438/tests/review/test_review_cross_caller.py`, give `_resolve_args` two optional arguments, so existing callers behave as before:
   - `kind="first"` fills `<first or re-review>`.
   - `executor=None` strips the exclusion option as today; a class name fills `<executor class>` instead.

4. **Tighten the three readers.**
   - Loop: `_RESOLVE.findall` on the file must return exactly one command, equal to `_LOOP_COMMAND`.
   - Reflect: do the same on the text from `**Panel-mode steps` to `### 4.5`, against `_REFLECT_COMMAND`. Also require "with the executor-class and fail-open rules of shadow step 1" there, and "Executor class unknown (`executor_class_source: unknown`): omit `--hard-exclude-class`" in the shadow block. These two sentences justify the forms in step 5.
   - Workflow: the backticked `/sc:reflect` calls in Wave 4 must be exactly `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md`. Require "defaults for every other flag" and "For `standard` and `deep` the call passes no `--depth`". Refuse `--t2-engine`, `--tier`, `--reviewers`, `--executor-model` and `--no-escalate` in that section.

5. **Write the expected models by hand in the test**, so the saved copy cannot be regenerated without someone noticing:

   | Form | Expected models |
   |---|---|
   | loop, anthropic-only, first | Sonnet, Haiku, Haiku |
   | loop, anthropic-only, re-review | Sonnet |
   | loop, gateway, first | muse-wonder-1.0, gpt-6.1-sol, muse-ember-1.1 |
   | loop, gateway, re-review | muse-wonder-1.0 |
   | reflect, executor unknown or `opus` | Sonnet, Haiku |
   | reflect, executor `haiku` | Sonnet |
   | reflect, executor `sonnet` | exit 1, `ExclusionExhausted: no model available for tier5a after exclusion` |

6. **Run every form as written in four shells:**
   - nothing set: the loop gives anthropic-only;
   - `T3Model01=x`: the loop gives gateway;
   - `SUPERCLAUDE_REVIEW_ENV=gateway`: the loop gives gateway;
   - `SUPERCLAUDE_REVIEW_ENV=anthropic-only` with `T3Model01=x`: the loop gives anthropic-only.

   Reflect and workflow must give the same anthropic-only result in all four. Only after that, replace reflect's `--env` with `gateway`. Expect the three gateway models and use them as judges.

7. **Decide.** Assert that the `review-panel.decide-eval-*.json` files are exactly the four known names. Run each template plainly with `RUN_ID`, keeping attempt 3's pins. Then run each one the way Decide does: gateway, no `--kind`, and the options in `arms.json`. Use run ids `owner30-s1` and `owner30-s4`:
   - solo templates, no extra option: Sonnet; glm-5.4.
   - `small2` with `--strict-distinct`: glm-5.4, qwen4-max for both ids.
   - `small3` with `--strict-distinct --hard-exclude-class gpt --hard-exclude-class muse`: Haiku, glm-5.4, qwen4-max for `s1`; Haiku, qwen4-max, glm-5.4 for `s4`.

   The `small2` and `small3` values are the results recorded under `/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/decide-eval/studies/`. Write them into the test; do not read that folder from it.

8. **Create the saved copy**, `/home/coder/workspaces/worktrees/IronClaude/issue-1438/tests/review/fixtures/consumer-resolutions.json`, with one complete output per successful form.
   - Generate it with the source of a commit that has no `src/superclaude/cli/review/grader_select.py`, extracted with `git archive` into a temporary folder. Print `superclaude.__file__` to prove the old code ran.
   - The tests assert the hand-written models first, then `out == GOLDEN[key]` for the whole object.
   - If old and new code differ, stop and find out why. Do not regenerate the file.

9. **Graders.** For every distinct model any form returned, call `_check_grader`:
   - gateway: `["muse-wonder-1.0"]`, or the named refusal for a Muse judge;
   - anthropic-only: the named refusal with the packaged graders, and exactly Opus with the fixture arm.

   Also make `_check_grader` require that the returned environment is the one requested.

10. **Reflect profile file.** Keep attempt 3's test in `/home/coder/workspaces/worktrees/IronClaude/issue-1438/tests/review/test_review_panel_reflect_profile.py`. Compare its output with the same saved copy, and check that `_REFLECT_MAX_REVIEWERS == 3` and that every successful executor form has at most three reviewers.

11. **Break things on purpose in a temporary copy.** Each break must show failures and no skips. Repeat the ten from `extras-3.log`, then add:
    - `wonsol` also expands on a re-review;
    - a re-review picks a non-anchor reviewer;
    - the exclusion option is ignored, once for `haiku` and once for `sonnet`;
    - the "omit" sentence is removed from reflect;
    - `T3Model01` is ignored, and `SUPERCLAUDE_REVIEW_ENV` overrides an explicit `--env`;
    - the default of `--kind` becomes `re-review`;
    - the random seed no longer depends on the run id;
    - `--executor-model haiku` is added to the workflow call;
    - a second resolve command is added to the loop text.

12. **Final evidence.** Run `uv run pytest tests/review -v`, `uv run pytest tests/review/decide -q`, lint, format check and the freeze verify. Run `git diff --stat` for the Decide folder, the existing fixtures and the tier file; it must be empty. Save everything in the task's `t17-test.log`.

13. **Outside the criterion. Do not add tests for these:**
    - Reflect's shadow and legacy engines. They are not the default Tier 2, and `/home/coder/workspaces/worktrees/IronClaude/issue-1438/tests/review/test_review_reflect_templates.py` already pins the shadow templates.
    - Other executor classes. They remove no model that `wonsol` can reach in anthropic-only.
    - Other run ids for the loop and reflect. Each random `wonsol` seat has one possible model, and the saved copy pins the seed.
    - Reflect's `--reviewers` cut. It happens after the command prints its result.
    - A user's own panel or tier file. Changing the result is its purpose.
    - Decide in anthropic-only. Its recorded runs use gateway.

Not checked: I had read-only tools and ran nothing. The loop and reflect values come from reading the resolver and data files. The recorded Decide results may come from an older tier file, so investigate any mismatch before changing a pin.

Risk: the saved copy includes the tier file's hash, so any later tier file edit means regenerating it, as `panel-golden-packaged-tiers.json` already requires.
