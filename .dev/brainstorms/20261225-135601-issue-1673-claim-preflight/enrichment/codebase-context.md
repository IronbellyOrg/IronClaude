# Codebase context for the claim pre-check experiment (issue 1673)

Source: Augment code search on `integration` (primary tier), plus direct reads in the checkout at 74166bceb.

## What the claim does today

- `src/superclaude/skills/sc-issue-protocol/refs/claim.md` Wave 1 (line 30): lists pull requests merged since the issue was created. It is information for the accuracy check, not a stop.
- Wave 2 (lines 40-47): four stops, in order: the item is a pull request; the issue is closed; it is assigned to someone else; it has an open "blocked by" issue. A blocker check that cannot run lets the claim go ahead with a warning line.
- Wave 2c (line 49): `scripts/precedent_lookup.py find` reads solved issues only. Never a stop.
- Wave 4 (line 68): the allowed-files finder is a model agent that runs after the Wave 3 assignment. The accuracy check (lines 70-75) writes `current` or `out_of_date` and never stops the claim.
- Step 4b (line 78): the estimate agent writes `<claim folder>/estimate/<run-id>/output.md`, also after assignment.

## Reusable read-only code (to learn from, not to import into the live path)

- `src/superclaude/cli/sweep/pr_source.py`: parses rows of open pull requests (current state only, no file lists).
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` `cmd_evidence` (near line 1280): finds pull requests that name an issue with a text search on the bare number, which can match for other reasons.
- `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py`: a read-only GitHub reader with timeline handling.

## Existing hash-freeze patterns

- `src/superclaude/cli/review/grader_eval/` (`freeze` module, `runner.py`): cases file, stored root hash, results file per study.
- `src/superclaude/cli/review/decide/eval/runner.py` (`_score_frozen`): scoring refuses when an audit finds a leak; the scorer runs only on the frozen study.
- `.dev/issues/1271/eval/run_arms.py`: an earlier experiment runner kept beside its issue folder, run with `uv run python`, writing `results.json` and a table.

## Limits that shape the design

- `pyproject.toml` `testpaths = ["tests"]`: `make test` does not collect tests under `.dev/eval-workspaces/`; they need the explicit `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q`.
- The Evidence guard (`superclaude evidence check`) refuses generated files over 1000 lines or 200000 bytes.
- Checked on pull request 1663 with `gh pr view --json`: creation time, merge time, branch name (`ironbelly/issue-1456`) and every commit's date are available; its closing-reference list is empty although it delivered issue 1456, so closing references alone are not a reliable "covers" signal in this repository (pull requests merge into `integration`, not the default branch of GitHub's closing rule).
- Saved claim data in the coordinator's checkout: 341 issue folders, 303 with `scout.md`, 138 with an estimate folder, 0 with `allowed-files.md`.
