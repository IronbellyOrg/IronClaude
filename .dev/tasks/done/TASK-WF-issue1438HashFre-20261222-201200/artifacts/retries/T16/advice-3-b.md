model: gpt-6.1-sol family: gpt rung: T1 launch: opus
family-fallback: no GPT spawn path is verified on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T16.AC1 | Attempt 2 fixed one false sentence about where qwen4-max can be seated by writing another, true only for a single judge (`.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T16/review-2.md:9-9`). The finding holds. `--judge-model` is repeatable (`src/superclaude/cli/review/panel_cmd.py:178-182`), all judge families are excluded together (`src/superclaude/cli/review/grader_select.py:73-74`), and a fixed seat takes the first model left (`src/superclaude/cli/review/panel.py:544-557`). So GPT plus GLM judges get qwen4-max from tier2b, and adding Grok gets it from tier2 (`src/superclaude/cli/review/data/review-tiers.default.json:7-8`). The hand-written `tiers` values have the same fault (`.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T16/attempt-2.diff:12-16`): they omit tier1b for gpt-6.1-sol (reached with a Sonnet judge) and tier4 for muse-ember-1.1 (reached with a GPT judge), see `src/superclaude/cli/review/data/review-tiers.default.json:6-10`. | Stop describing which seats or judges reach a setup. Copy each arm's `tiers` from the frozen study file, where it means "first tier that lists the model" (`src/superclaude/cli/review/grader_eval/arms.py:74-79`). Drop the "Tier that seats it" column and the "reached only" sentence. List all five passing arms (`tests/review/grader_eval/studies/grader-eval-1438-2/scores.json:4430-4436`). |
| T16.AC2 | Not missed: marked met (`.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T16/review-2.md:6-6`). Its qwen4-max test covered only the single GLM judge (`.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T16/attempt-2.diff:98-104`), so it could not expose the false sentence. | Recreate the same two templates and tests. Widen the qwen4-max test to three judge sets. |
| T16.AC3 | Not missed: marked met (`.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T16/review-2.md:7-7`), with 2336 passed (`.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/retries/T16/extras-2.log:10-10`). | Rerun the same command after the change. Edit no pinned or golden file. |

differs-by: The tier of each setup is copied from the frozen study file `arms.json`, and the delivered files make no hand-worked claim about which seat or judge reaches a setup. Both earlier attempts worked that out by hand.

steps:
1. Recreate `src/superclaude/cli/review/data/review-panel.grader-a.json` (one fixed tier5a seat) and `src/superclaude/cli/review/data/review-panel.grader-b.json` (one fixed tier5c seat) as in `attempt-2.diff:25-35` and `attempt-2.diff:42-52`.
2. Create `src/superclaude/cli/review/data/review-grader-evaluated.json` with the same schema, study id and freeze root as `attempt-2.diff:8-10`. Copy `id`, `seats`, `mode` and `tiers` unchanged from `tests/review/grader_eval/arms.json`:
   - gpt-6.1-sol: `["tier1b"]` (lines 123-135)
   - qwen4-max: `["tier2"]` (lines 171-183)
   - muse-wonder-1.0: `["tier2"]` (lines 187-199)
   - muse-ember-1.1: `["tier4"]` (lines 251-263)
   - muse-wonder-1.0 twice: `["tier2", "tier2"]` (lines 319-333)
3. Add one top-level `note` key to that file: "tiers is the first tier that lists each seat's model, copied from the study's arms file. It is not the seat a template must use; a template matches an arm by its models and seat count." The loader checks only the schema and each arm's mode, so the extra key is safe (`src/superclaude/cli/review/grader_select.py:84-91`). Matching uses `seats` only (`src/superclaude/cli/review/grader_select.py:94-99`), so grader-a on tier5a still matches.
4. Write `./artifacts/fallback-decision.md` with these parts:
   - Branch: quote `tests/review/grader_eval/comparison.md:116-116`.
   - Numbers: the five-row table without the tier column, plus Opus 33 of 36 and the 32 needed. Name the real score file, `tests/review/grader_eval/studies/grader-eval-1438-2/scores.json`.
   - The best-passing order applied.
   - What is shipped: grader-a and grader-b. For the two-seat setup, say only that it uses about twice the tokens and has no more consistent items. Drop the "could never reach it" sentence.
   - gpt-6.1-sol: no template, because this branch ships smaller-model setups.
   - qwen4-max: it passed and is in the evaluated file. No template ships because a plain `panel resolve` of a one-seat template does not return it. Then add one general sentence: "When the models listed before it in a tier are excluded, that tier can return it." Name no tier or judge there.
   - Uncovered families: the frozen scores list none, because they count qwen4-max as shippable (`scores.json:4470-4472` and `scores.json:4500-4500`). With the shipped templates in the `gateway` environment, **muse** is uncovered and gets the family-collision refusal. The other eight are covered (`tests/review/grader_eval/comparison.md:120-120`).
5. Before saving the note, search it for "only", "never", "exactly", "no tier" and "none". Remove any such word that describes where a model can be seated or which judges reach it.
6. In `tests/review/test_review_panel.py`, restore the tests from `attempt-2.diff:61-129`. Replace the single GLM test with one parametrized test using the existing `_template` helper and the packaged evaluated file. Each case must return `["qwen4-max"]`:
   - glm-5.4 on tier3
   - gpt-6.1-sol and glm-5.4 on tier2b
   - gpt-6.1-sol, glm-5.4 and grok-4.7 on tier2
7. Run and save to `./artifacts/t16-test.log`:
   - `uv run superclaude review panel validate <file>` on both templates
   - `uv run superclaude review panel resolve --template @grader-a --env gateway --run-id r1`, and the same for `@grader-b`
   - `uv run superclaude review panel grader` for one covered judge and one Muse judge
   - `uv run pytest tests/review tests/skills/test_model_alias_policy.py -q`
   - `uv run superclaude review grader-eval verify`
   - `scripts/ruff.sh format --check tests/review/test_review_panel.py`
8. Confirm with `git status` that the tier file, `src/superclaude/cli/review/decide/` and all golden files are unchanged.

Repo-relative paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1438`. Bare `attempt-2.diff` is in the T16 retry folder, and bare `scores.json` is the study file named in step 4.

Not checked: I read the code and records but ran nothing, so the three judge cases in step 6 come from reading the resolver. Risk: the first review's suggested fix put qwen4-max under tier3, while the frozen study file says tier2. The `note` key is there so a reviewer does not read that as an error.
