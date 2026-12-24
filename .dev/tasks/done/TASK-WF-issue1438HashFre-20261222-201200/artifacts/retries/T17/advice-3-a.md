model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T17.AC1 | **Grader check too weak (F2.1).** In the `anthropic-only` test a successful grader is judged only by its template name (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/attempt-2.diff:129-131`). A grader returning the judge's own model therefore passed (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/review-2.md:8-8`). The gateway and Decide checks compare families but never pin the model (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/attempt-2.diff:83-85`, same file `:155-157`). **Skip instead of fail (F2.2).** The reflect and workflow readers reuse an older helper that skips when the Panel-mode heading is missing (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/attempt-2.diff:18-22`; `/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/review-2.md:9-9`). That heading now ships, so the skip has no purpose (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/src/superclaude/skills/sc-reflect-protocol/SKILL.md:351-351`). **Neither was caught.** The deliberate-break runs changed only `--env` and the template (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/extras-2.log:11-15`). | Send every grader call in both files through one helper that requires either the exact expected models or the named refusal. Turn the skip into an assert. Prove both with deliberate breaks. |
| T17.AC2 | Not missed: review 2 marks it met (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/review-2.md:6-6`). The evidence is a full passing run and no listed change to the Decide modules or pinned fixtures (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/extras-2.log:1-10`). | Edit only the two test files, then rerun and record the same evidence, because the revert removes it. |

differs-by: every consumer check fails unless it finds an exact pinned value (the instruction text, the reviewer models and the grader models), through shared helpers with no skip path. Earlier attempts accepted a missing block as a skip, and a template name or "some other family" as proof.

steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/issue-1438/tests/review/test_review_cross_caller.py`, replace the `pytest.skip` in `_reflect_panel_engine` with `assert marker in text, "<clear message>"`. Correct the file's opening docstring, which still says leg B is skipped until issue 1007.

2. In the same file, add two readers:
   - `_reflect_default()` asserts that reflect's `` - `--t2-engine `` line says ``default `panel` ``, then returns `_reflect_panel_engine()`.
   - `_workflow_call()` takes the Wave 4 section the way the existing leg E test does. It asserts that `/sc:reflect --mode pre --spec` is present and `--t2-engine` is absent, then returns `_reflect_default()`.

3. Add `_grader(judge, env, *extra)`, which runs the command, and one checker, `_check_grader(judge, env, expected, *extra)`:
   - When `expected` is `None`, require exit code 1 and `FamilyCollision` in the output.
   - Otherwise require exit code 0 and this check, then return the data:
   ```python
   picked = [r["model"] for r in data["resolution"]["reviewers"]]
   assert picked == data["arm"]["seats"] == expected
   assert classes[judge] not in {classes[m] for m in picked}
   ```
   No test may judge a grader result outside this helper.

4. Add the consumer resolution test for the document review loop, reflect default Tier 2 and workflow plan review.
   - First compare the command exactly as written with its `anthropic-only` pin: Sonnet, Haiku, Haiku for the document loop, and Sonnet, Haiku for the other two.
   - Only then override `--env` and compare both environments. The gateway pin is `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.1`.
   - For each gateway reviewer as judge, call `_check_grader` with `None` for a Muse judge (uncovered family) and `["muse-wonder-1.0"]` for the GPT judge (covered family).

5. Add the `anthropic-only` grader test for the same three consumers. Take the judges from the reviewers the as-written command returned, after checking them against the pin.
   - The packaged graders must give the named refusal (`expected=None`).
   - Then pass fixture candidates for tiers 2, 2b, 3, 4, 5b and 5c, followed by a tier 1a candidate, with an evaluated file that holds only the Opus arm. Require `["claude-opus-5-6"]`.
   - Check the rejection reason of each candidate in order. For the Sonnet judge, tiers 2, 2b, 3, 5b and 5c must say `stand-in seat in <tier> for environment anthropic-only`. For the Haiku judge, every one must say `no model left`.
   - For the Sonnet judge, tier 4 must say `equals no evaluated passing arm`. Haiku is a regular tier 4 model, so it is never marked as a stand-in there (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/src/superclaude/cli/review/data/review-tiers.default.json:10-10`, `/home/coder/workspaces/worktrees/IronClaude/issue-1438/src/superclaude/cli/review/panel.py:540-551`). Add a one-line comment saying so.

6. Add the Decide test with the four pinned gateway lists from `/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T17/attempt-2.diff:137-142`. Use the same run id, because it seeds the random seats. For each resolved model as judge, call `_check_grader(judge, "gateway", ["muse-wonder-1.0"])`.

7. In `/home/coder/workspaces/worktrees/IronClaude/issue-1438/tests/review/test_review_panel_reflect_profile.py`, import only `_reflect_default` and `_check_grader` from the cross-caller file. Do not import its automatic fixture, which would then apply to every test here. Add one test that:
   - clears `SUPERCLAUDE_REVIEW_ENV`, `T3Model01`, `SUPERCLAUDE_REVIEW_PANEL` and `SUPERCLAUDE_REVIEW_TIERS`;
   - reads reflect's command through `_reflect_default()` and requires exactly Sonnet, Haiku;
   - requires `_REFLECT_MAX_REVIEWERS == 3` and no more than 3 reviewers;
   - for each reviewer as judge, requires `["muse-wonder-1.0"]` in gateway and the refusal in `anthropic-only`.

8. Break things on purpose, using temporary copies or a throwaway patch outside the repository. Every affected new test must report failed, never skipped:
   - rename the Panel-mode heading;
   - change `--env` in reflect's command, then its template;
   - remove the workflow's reflect call, then add `--t2-engine legacy` to it;
   - change the document loop's command;
   - change one Decide template;
   - patch `grader_select.select_grader` to put the judge's own model in the resolution while keeping the template name and arm, once for `anthropic-only` only and once for `gateway` only.

9. Run `uv run pytest tests/review -v`, `uv run pytest tests/review/decide -q`, `ruff check` and `ruff format --check` on the two files, the grader study's freeze verify, and `git diff --stat`. Confirm that no new test is skipped and that nothing changed under the Decide folder, the pinned fixtures or the tier file. Record these results and the step 8 results in `/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t17-test.log`.

Not checked: I had read-only tools, so I ran no tests; the expected values come from reading the code and data files.
Remaining risk: the existing `_resolve_args` strips `--hard-exclude-class <executor class>`, so these tests would not notice if reflect's command dropped that option.
