model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T16.AC1 | The decision note described by hand which tier seats can return qwen4-max, and it considered one judge only (`.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T16/review-2.md:9-9`). The command accepts several judges (`src/superclaude/cli/review/panel_cmd.py:178-183`) and excludes all their families together (`src/superclaude/cli/review/grader_select.py:125-125`). A fixed seat then takes the first model left (`src/superclaude/cli/review/panel.py:544-557`). So GPT plus GLM judges make tier2b return qwen4-max, and adding Grok makes tier2 return it (`src/superclaude/cli/review/data/review-tiers.default.json:7-9`). Adding "with one judge model" to the two flagged sentences is not enough. The `tiers` values had the same flaw: qwen4-max was listed by a judge-dependent seat (`.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T16/attempt-2.diff:12-16`). They also omit tier1b for gpt-6.1-sol with a Sonnet judge and tier4 for muse-ember-1.1 with a GPT judge (`src/superclaude/cli/review/data/review-tiers.default.json:6-10`). | Write no closed list of seats. The note states the general seat rule once, and its table column covers only a plain `panel resolve` with nothing excluded. Keep all five passing setups in the evaluated file, and copy each `tiers` value from the frozen `tests/review/grader_eval/arms.json`. |
| T16.AC2 | Not missed in attempt 2: the reviewer marked it met (`.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T16/review-2.md:6-6`). The gap is that the qwen4-max test tried only a GLM judge on tier3 (`.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T16/attempt-2.diff:98-104`), so it could not expose the false sentence. | Recreate both templates and the other new tests unchanged. Replace that one test with three cases: tier3, tier2b and tier2. |
| T16.AC3 | Not missed in attempt 2: the reviewer marked it met (`.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T16/review-2.md:7-7`), and the logged run shows 2336 passed (`.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T16/extras-2.log:10-10`). | Run the same suite again after the rebuild. Edit no pinned fixture, golden file or tier file. |

differs-by: The note and the evaluated file no longer list by hand which seats can reach a setup; the note gives the general seat rule with tested examples, and the `tiers` values are copied from the frozen arms file.

steps:
1. Recreate `/home/coder/workspaces/worktrees/IronClaude/issue-1438/src/superclaude/cli/review/data/review-panel.grader-a.json` (one fixed tier5a seat) and `review-panel.grader-b.json` in the same folder (one fixed tier5c seat), exactly as in `attempt-2.diff` lines 24-35 and 41-52.
2. Recreate `review-grader-evaluated.json` in that folder with the same schema, study id, freeze root and five setups, qwen4-max included. For each setup, copy `id`, `seats`, `mode` and `tiers` from `/home/coder/workspaces/worktrees/IronClaude/issue-1438/tests/review/grader_eval/arms.json`:
   - gpt-6.1-sol: `["tier1b"]`
   - qwen4-max: `["tier2"]`
   - muse-wonder-1.0: `["tier2"]`
   - muse-ember-1.1: `["tier4"]`
   - muse-wonder-1.0 twice: `["tier2", "tier2"]`

   These values mean "the first tier that lists the model" (`src/superclaude/cli/review/grader_eval/arms.py:74-79`). The selection code compares only the seats (`src/superclaude/cli/review/grader_select.py:94-99`), so selection does not change.
3. Rewrite `/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md`. Keep the quoted pass branch, the numbers, the best-passing order and the reasons for what ships. Rename the last table column to "Tiers whose single fixed seat returns it from a plain `panel resolve` (gateway, packaged tier file, nothing excluded)":
   - gpt-6.1-sol: tier2, tier5b
   - qwen4-max: none
   - muse-wonder-1.0: tier5a
   - muse-ember-1.1: tier5c
   - muse-wonder-1.0 twice: tier5a with count 2
4. Replace the qwen4-max sentence in the note with this text: "A fixed seat returns the first model in its tier's list whose family is not a judge's family. The families of all judges given are excluded together, so a tier can return a different setup when judges are given. Examples for qwen4-max: tier3 with a GLM judge; tier2b with GPT and GLM judges; tier2 with GPT, GLM and Grok judges." Add one line saying that `tiers` in the evaluated file is the first tier that lists the model, copied from the frozen arms file, not the seat a shipped template uses.
5. In the uncovered-families section, keep the statement limited to the shipped templates: **muse** is uncovered, and any judge set that includes a Muse model gets the family-collision refusal. The other eight families are covered. Keep the explanation of why the frozen scores list none.
6. Restore the new tests from `attempt-2.diff` lines 61-129 in `/home/coder/workspaces/worktrees/IronClaude/issue-1438/tests/review/test_review_panel.py`, except the test at lines 98-104. Replace that one with a parametrized test that uses the existing `_template` helper, repeats `--judge-model` for each judge, and expects `["qwen4-max"]` from the packaged evaluated file:
   - tier3: `glm-5.4`
   - tier2b: `gpt-6.1-terra`, `glm-5.4`
   - tier2: `gpt-6.1-sol`, `glm-5.4`, `grok-4.7`
7. Before review, search the note for "only", "never", "exactly", "no tier" and "cannot". Delete or narrow any sentence about seats or judges that does not hold for several judges. Confirm that the five evaluated entries match `arms.json` on the four copied fields.
8. Run `panel validate` and `panel resolve --env gateway` on both templates, then `uv run pytest tests/review tests/skills/test_model_alias_policy.py -q`, and save the output to `./artifacts/t16-test.log`. Run the lint and format checks and `uv run superclaude review grader-eval verify`, and confirm that the tier file, fixtures and golden files are unchanged. I had read-only tools, so none of these commands has been run on this proposal; the three qwen4-max cases come from reading the code and the tier lists.
