# Status of the claim estimator (issue #721, phase 1)

Written on 1 December 2026. This document says what phase 1 of the claim estimator delivers, where each piece lives, what is blocked and what unblocks it, which owner values are still empty, and what was not verified. It is prose. It holds no figure of its own: every figure is copied from a named evidence file, and the one section that quotes figures (the section "What the evidence shows about growth with complexity", which follows section 2) is checked by `tests/estimate/test_estimator_status.py` against `table-report.md`. Nothing here chooses a value that Clay owns.

## 1. What phase 1 delivers and where each piece lives

Phase 1 works in shadow mode: a claim computes, records and reports an estimate, and the headline line `Effort estimate:` still carries today's number from the accuracy worker.

- The command group `superclaude estimate`: `src/superclaude/cli/estimate/cli.py`, registered in `src/superclaude/cli/main.py`. Its seven subcommands are `survey`, `acquire`, `build-dataset`, `rebuild`, `table`, `build-table` and `collect`.
- The promoted evidence modules behind the first six commands: `src/superclaude/cli/estimate/` (`visibility.py`, `adapters.py`, `survey.py`, `acquire.py`, `records.py`, `active_time.py`, `build_dataset.py`, `classify_paths.py`, `table.py`, `transcripts.py`, `rebuild.py`). The old tool files under `.dev/estimation/tools/` are thin stubs that point at them.
- `build-table`: `src/superclaude/cli/estimate/estimate_table.py`. It writes the reference table from a finished snapshot folder.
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

Both requirements are met in the structure, and they are shown working only on fixtures that set the owner values. Under the shipped constants every class is thin, because the floor is `null`, so the lookup gives no figure at all.

## What the evidence shows about growth with complexity

The evidence does not show projected time growing with complexity for every issue type, and the Bug figures show the opposite: in `.dev/estimation/dataset/4ee616f7a807/table-report.md`, grouped by the recorded complexity word, the Bug class complex has a median of elapsed hours at merge of 10.651 (table-report.md, n 3) against 15.928 for the Bug class medium (table-report.md, n 4), a ratio of 0.669 (table-report.md), and the row is thin at the floors 5, 10 and 15 (table-report.md); at the close end the same two medians are 14.755 and 15.929 with a ratio of 0.926 (table-report.md); grouped by the structural word, the Bug class complex has a median of 10.651 against 36.930 for not-complex, a ratio of 0.288 (table-report.md); the complex median sits above the medium median for the issue type Feature, with a ratio of 3.445 at merge (table-report.md), and for the group with no issue type, with a ratio of 1.567 at merge (table-report.md); both rows are thin at the floors 10 and 15 (table-report.md), and Bug does not follow that direction.

## 3. Blocked work, the reason and what unblocks it

- The switch commit (phase 2) is blocked by issue 772. Its design precondition is that issue 772 has merged, and issue 772 was open on 1 December 2026 (read-only read of `IronbellyOrg/IronClaude`, named in `estimator-plan-source.md`). It also needs Clay's approval of a before-and-after route table (FR-48). What unblocks it: issue 772 merging, then Clay approving the route table. The inputs for that table already exist: `registry-per-claim.md` (the recorded complexity word against the structural word for every completed public claim with a merged pull request) and the recorded-versus-structural flags in it. This build prepares those inputs and does not decide the approval. The `phase` key stays 1 until the switch commit sets it to 2.
- Adoption (phase 3) is blocked by missing prospective shadow records and by the pre-registration. No prospective shadow record exists yet, because the claim wiring has not run on a real claim. The pre-registration `.dev/estimation/preregistration.draft.json` is a draft whose acceptance fields (margin, confusion cap, minimum evaluable coverage, primary idle threshold) are `null` and owned by Clay. What unblocks it: enough prospective shadow records collected with `superclaude estimate collect`, then Clay filling the acceptance fields and marking the pre-registration final.
- The command `superclaude estimate backtest` is deferred, not built. `.dev/estimation/tools/backtest_baseline.py` imports eleven helpers of `.dev/estimation/tools/findings_figures.py` (`LINE_HOURS`, `check`, `counted`, `fig`, `floors_text`, `load_json`, `pct`, `render`, `side`, `status` and `table_lines`), and `findings_figures.py` stays under `.dev/estimation/tools/`. What unblocks it: promoting `findings_figures.py` into the package, or cutting those imports, in a later task.

## 4. The owner values that are still null

The constants block of `src/superclaude/skills/sc-issue-protocol/refs/estimate.md` is the one machine-read block. `phase` is 1, and `registry_path` and `table_path` are the two fixed paths. The other keys are owner values, each stored in that block and each `null` today (the owner value ids are in `proposal.md`):

- `floor`: `null`. The thin-evidence floor, id O-3.
- `primary_idle_s`: `null`. The primary idle threshold, id O-1.
- `clock_end`: `null`. Merge or close, id O-2.
- `band_simple_medium_h`: `null`. The simple versus medium band on the breakdown total, id O-5.
- `range_quantiles`: `null`. The quantiles of the range, id O-6.
- `allowance_form`: `null`. The form of the standard allowance, id A-5.
- `allowance`: `null`. The value of the standard allowance in that form, id A-5.

Owner values that are not keys of the constants block are stored elsewhere and are also not chosen: the acceptance margin, the confusion cap and the minimum evaluable coverage (id O-9) are `null` in `.dev/estimation/policy.json` and in the acceptance fields of `preregistration.draft.json`; the interruption bound (id A-4) is an illustration in `policy.json`, not a choice; the acquisition retry bound (id O-18) is an illustration in `policy.json`, not a choice.

When Clay sets a value in the constants block, this section must say the new value in the same line form; the test `tests/estimate/test_estimator_status.py` fails until it does.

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
