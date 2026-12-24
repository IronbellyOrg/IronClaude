pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 16: Ship the grader templates the evaluation supports

Acceptance criteria:
T16.AC1: `./artifacts/fallback-decision.md` states which branch applies, quotes the numbers and lists the uncovered judge families; the template files and `review-grader-evaluated.json` match that branch.
T16.AC2: Every created template passes `uv run superclaude review panel validate <file>`, `panel resolve` on it equals its evaluated arm, and for every judge model in the `classes` map `superclaude review panel grader` returns a grader whose resolution equals an evaluated passing arm of a different family, or fails closed with the family-collision refusal; a test in `tests/review/test_review_panel.py` covers a covered family, an uncovered family and the zero, one, two and three qualifying-family counts.
T16.AC3: `uv run pytest tests/review tests/skills/test_model_alias_policy.py -q` passes without editing any pinned fixture or golden file.

Steps:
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

differs-by: The note and the evaluated file no longer list by hand which seats can reach a setup; the note gives the general seat rule with tested examples, and the `tiers` values are copied from the frozen arms file.
