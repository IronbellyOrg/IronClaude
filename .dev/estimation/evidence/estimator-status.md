# Status of the claim estimator (issue #721, phase 3)

Written on 1 December 2026 for phase 1 and updated on 3 December 2026 for the switch to phase 2 and for the adoption, phase 3. This document says what phase 3 of the claim estimator delivers, where each piece lives, the owner decisions that removed what blocked the switch and the adoption, the owner values Clay set, and what was not verified. It is prose. It holds no figure of its own: every figure is copied from a named evidence file, and the one section that quotes figures (the section "What the evidence shows about growth with complexity", which follows section 2) is checked by `tests/estimate/test_estimator_status.py` against `table-report.md`. Nothing here chooses a value that Clay owns.

## 1. What phase 3 delivers and where each piece lives

Phase 3, adoption, is live: a claim computes, records and reports an estimate, and the lookup script writes the headline line `Effort estimate:` as the class p50 (the median of active hours at the primary idle threshold) of the exact class when it reaches the floor, else of the coarser key (all issue types with the same structural word) when that reaches the floor, else as the breakdown `Total:`; when it falls back to the `Total:` after a class was looked up, the basis starts with `no adopted reference class: worker breakdown total`. The `Complexity:` line comes from the structural word and the simple versus medium band on the `Total:`, as in phase 2. A line the estimate cannot set keeps the value the accuracy worker wrote by the rubric of `refs/claim.md`, and the `spec-route:` line keeps the accuracy worker's route, except that the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex` (`refs/estimate.md`, Phases).

- The command group `superclaude estimate`: `src/superclaude/cli/estimate/cli.py`, registered in `src/superclaude/cli/main.py`. Its seven subcommands are `survey`, `acquire`, `build-dataset`, `rebuild`, `table`, `build-table` and `collect`.
- The promoted evidence modules behind the first six commands: `src/superclaude/cli/estimate/` (`visibility.py`, `adapters.py`, `survey.py`, `acquire.py`, `records.py`, `active_time.py`, `build_dataset.py`, `classify_paths.py`, `table.py`, `transcripts.py`, `rebuild.py`). The old tool files under `.dev/estimation/tools/` are thin stubs that point at them.
- `build-table`: `src/superclaude/cli/estimate/estimate_table.py`. It writes the reference table from a finished snapshot folder; its option `--adopted-arm <label>` records the adopted arm in the table header (`adopted_arm`), which stays `null` without the option.
- `collect`: `src/superclaude/cli/estimate/collect.py`. It copies shadow records into `.dev/estimation/shadow/` and never overwrites one.
- The definitions file and the constants block: `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`.
- The reference table: `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json`.
- The lookup script `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, with the subcommands `validate-breakdown`, `classify` and `apply`. `apply` also writes the shadow record `result.json`.
- The filter script `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py`. It has one mode, and it writes the input file of the agent and the active-run pointer `.dev/estimate-active-run.json` (ignored by git).
- The agent: `src/superclaude/agents/issue-estimator.md`, with its tier pinned in `refs/tiers.md` of the same skill.
- The guard hook: `src/superclaude/hooks/scripts/estimate-agent-guard.sh`, registered for install in `src/superclaude/cli/install_hooks.py`. It appends one line per decision to `guard.log` in the run folder.
- The claim wiring, Step 4b: `refs/claim.md` of the skill (the estimate job in Wave 4), with the marked block in `templates/issue-summary.md`.
- The Wave 5 label "Launch level rule" (step 3 of Wave 5): `refs/claim.md`. It is a label only; the rule itself is unchanged.
- Shadow records: `result.json` in each run folder `<claim folder>/estimate/<run-id>/`, copied by `collect` into `.dev/estimation/shadow/`. `guard.log` in the same run folder is how the claim learns whether the guard ran.
- The tests: `tests/estimate/` (package tests, including this document's test), `tests/cli/test_estimate_registered.py`, `tests/skills/test_issue_estimate_constants.py`, `test_issue_estimate_lookup.py`, `test_issue_estimate_apply.py`, `test_issue_estimate_record.py`, `test_issue_estimate_filter.py`, `test_issue_estimate_agent.py`, `test_issue_estimate_claim_wiring.py`, `tests/hooks/test_estimate_agent_guard.py`, and the edited `tests/skills/test_issue_protocol.py`, `tests/skills/test_model_alias_policy.py` and `tests/cli/test_install_hooks.py`. The old evidence tests stay under `.dev/estimation/tools/`.

## 2. Clay's two requirements and where each is met

Requirement R2-1: projected time varies with complexity. It is met in the table and the lookup. The table (`data/estimate-table.json`) is kept per class (issue type plus the structural complexity word), and the lookup output carries `working_time` and `step_ratio` with both n, at the exact level and at the pooled level.

Requirement R2-2: the projection allows for human reply wait, interruptions and downtime. It is met in the three overhead components, which stay apart everywhere and are never added into working time, in the output field `projected_hours`, and in the owner values `allowance_form` and `allowance` of the constants block of `refs/estimate.md`. Clay changes them by editing that block, with no code change.

Both requirements are met in the structure, and the shipped constants now set every owner value. With the floor of 3, a class shows a median and a range when its own row, or the pooled row of all issue types for its word, has at least 3 records with working time; every other class is thin and shows no median. The allowance is `total_share` with the value 0, so a projection adds nothing to working time.

## What the evidence shows about growth with complexity

The evidence does not show projected time growing with complexity for every issue type, and the Bug figures show the opposite: in `.dev/estimation/dataset/941292874988/table-report.md`, grouped by the recorded complexity word, the Bug class complex has a median of elapsed hours at merge of 10.651 (table-report.md, n 3) against 15.928 for the Bug class medium (table-report.md, n 4), a ratio of 0.669 (table-report.md), and the row is thin at the floors 5, 10 and 15 (table-report.md); at the close end the same two medians are 14.755 and 15.929 with a ratio of 0.926 (table-report.md); grouped by the structural word, the Bug class complex has a median of 10.651 against 36.930 for not-complex, a ratio of 0.288 (table-report.md); the complex median sits above the medium median for the issue type Feature, with a ratio of 3.445 at merge (table-report.md), and for the group with no issue type, with a ratio of 1.567 at merge (table-report.md); both rows are thin at the floors 10 and 15 (table-report.md), and Bug does not follow that direction.

## 3. The switch, the adoption and the back-test

- The switch (phase 2) is built. Its design precondition, issue 772, merged on 3 December 2026 as pull request 1130. Clay's approval of the switch is given by his decisions of 3 December 2026, which set the owner values of section 4 and asked for the switch; the before-and-after route table of launch levels and chains (FR-48) is in the description of the pull request that carries the switch, for Clay to approve by merging it. The inputs of that table are `registry-per-claim.md` (the recorded complexity word against the structural word for every completed public claim with a merged pull request) and the recorded-versus-structural flags in it. The switch commit set the `phase` key to 2.
- Adoption (phase 3) is live as of the adoption commit, which set the `phase` key to 3 and rebuilt the reference table with `superclaude estimate build-table --adopted-arm class-median`, so the `adopted_arm` of the table header is `class-median`. That label is a choice of the adoption commit, because the design does not name the arm. There is no back-test, and the table header records no back-test: Clay decided on 3 December 2026 that there is no earlier estimator to beat, so the acceptance margin, the confusion cap and the minimum evaluable coverage (id O-9) are not applicable (section 4) and no back-test gate applies. Adoption does not wait for prospective shadow records either. None exists yet, because the claim wiring has not run on a real claim; `superclaude estimate collect` copies them into `.dev/estimation/shadow/` once claims write them.
- The command `superclaude estimate backtest` is not built, and no backtest is built. Clay decided on 3 December 2026 that there is no earlier estimator to beat, so O-9 is not applicable and nothing needs a back-test. `.dev/estimation/tools/backtest_baseline.py` and the helpers it imports from `.dev/estimation/tools/findings_figures.py` stay under `.dev/estimation/tools/` as evidence tools.

## 4. The owner values

The constants block of `src/superclaude/skills/sc-issue-protocol/refs/estimate.md` is the one machine-read block. `phase` is 3, set by the adoption commit (the switch commit set it to 2), and `registry_path` and `table_path` are the two fixed paths. The other keys are owner values, each stored in that block, and Clay set every one of them on 3 December 2026 (the owner value ids are in `proposal.md`):

- `floor`: `3`. The thin-evidence floor, id O-3.
- `primary_idle_s`: `900`. The primary idle threshold, id O-1: each gap adds at most 900 seconds (the gap rule min(gap, T)).
- `clock_end`: `"merge"`. Merge or close, id O-2.
- `band_simple_medium_h`: `4`. The simple versus medium band on the breakdown total, id O-5. The rebuilt data did not move the line of the rubric in `refs/claim.md` (`band-simple-medium.md`).
- `range_quantiles`: `["p25", "p75"]`. The quantiles of the range, id O-6: the range beside a class median is the middle half of the past issues of that class.
- `allowance_form`: `"total_share"`. The form of the standard allowance, id A-5.
- `allowance`: `0`. The value of the standard allowance in that form, id A-5. No allowance is added, because the gap rule already counts each wait for a human up to the idle threshold.

Owner values that are not keys of the constants block are stored elsewhere: the acceptance margin, the confusion cap and the minimum evaluable coverage (id O-9) are not applicable: no earlier estimator, owner decision 3 Dec 2026. `.dev/estimation/policy.json` records that decision in its three entries `acceptance_margin`, `confusion_cap` and `minimum_evaluable_coverage`: each has `"illustration": null` and the key `"status": "not applicable: no earlier estimator, owner decision 3 Dec 2026"`, and none has a `value` key. The three acceptance fields of `preregistration.draft.json` keep `"value": null`. No backtest is built. The interruption bound (id A-4) is an illustration in `policy.json`, not a choice; the acquisition retry bound (id O-18) is an illustration in `policy.json`, not a choice.

When Clay changes a value in the constants block, this section must say the new value in the same line form; the test `tests/estimate/test_estimator_status.py` fails until it does.

## 5. What was not verified, and known limits

- The guard hook was not verified under a real spawn. `artifacts/t14-spawn.md` records that the agent spawned and wrote a valid output file, but the guard did not run on this host: the hook script is not installed at the user's `~/.claude/hooks/`, and the agent definition may have been loaded before its `hooks:` entry existed. No denial was seen. The unit tests prove the script's decisions only. When the run folder has no `guard.log`, the claim records `isolation: instruction-only`. Whether a frontmatter hook runs under `bypassPermissions` is UNVERIFIED (`artifacts/t14-docs.md`), and plugin subagents ignore hooks, so a plugin install is always `instruction-only`.
- The filter masks a closed list of patterns. Free prose that is not on the list passes through, and that residual risk is accepted (O-21). The gaps recorded in the notes of Task 12 are listed below.
- Two tests of `tests/cli/eval/test_claude_process_adapter.py` fail because the virtual environment has no `ruff` module (`No module named ruff`). They fail the same way without this work and are not caused by it.
- The raw pages under `.dev/estimation/dataset/4af79006e845/raw` are large and are kept out of git by `.dev/estimation/.gitignore`. The committed `raw-manifest.json` beside them lists every file with its size and SHA-256.
- The first real claim has not yet been run through Step 4b. The wiring is tested on fixtures and by a scripted end-to-end test run (`artifacts/t15-e2e.log`), not on a live claim.
- When `primary_idle_s` is `null`, the n shown in the basis line is the class record count, not a count of records with working time.

Minor findings recorded in the notes files (`artifacts/retries/T*/notes.md`), one line each:

- Task 6: removing the `Definition:` marker from one paragraph keeps all tests green (a hardening note).
- Task 6: the allowance wording says one amount per component, yet the form `total_share` is one share for the three together.
- Task 6: `refs/estimate.md` calls itself the one place that defines complexity, while `refs/claim.md` still holds the hour-band rubric until the switch (wording).
- Task 9: zero predicted paths with a security or data-migration flag gives `complex` with the hint `no predicted paths`; it follows the package classifier and is documented and tested.
- Task 10: `owner_values` accepts any whole floor of 1 or more, so with a floor of 1 a class with one record shows a median; the floor is the owner's value.
- Task 11: `write_record` replaces `result.json` when the same run folder is applied again with different inputs; the same inputs give the same bytes.
- Task 12: `ruff format --check` flagged the filter and its test; fixed in the fix pass.
- Task 12: the hours qualifier is a closed list of four words (man, person, working, staff), so forms such as developer hours or work hours pass through unmasked.
- Task 12: key-style value lines not in the closed list (for example `effort-estimate: 12`, `story_points: 5`, `ETA: 3 days`) pass through unmasked.
- Task 15: the failure-rule trigger list of Step 4b does not name a failed `gh issue view` of step a (the filter then reports failed and the rule fires).
- Task 15: `--agent-run-id` and `--modes` followed literally with no argument make `apply` exit 2; quoted empty strings work.
- Task 17: a record copied while its issue is open is frozen without `merged_paths`.
- Task 17: the orca list limit of 1000 would cut a longer worktree list without a report line; far above the current count.
