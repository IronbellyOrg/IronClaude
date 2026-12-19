# Plan compared with issue 1475 and the model skills

Compared on 19 Dec against `gh issue view 1475` (body and the comment "Correction from spec review 3"), the worker brief, and the shape of `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol` (one protocol file, a few refs, small scripts, tests only for script behaviour).

Modules in the plan: one new script (`scripts/run-test.sh`), one new scenario word in `docs/testing/release/e2e-install.sh` (the correction asks for it), one flag name in `common.sh` (`--baseline`, needed to fill `<baseline>` for rows U2 and A1 to A4), a few lines in `refs/run.md` and `SKILL.md`, one changelog entry. No new reference page, no rules file, no config file, no module outside the issue.

Tests in the plan: one for the install mode (the correction names it), three for the runner (plan and filled blocks; cross-cutting run with evidence that `record.sh result` accepts; group run with the throwaway HOME and PATH, the real home unchanged). These are the issue's acceptance criteria and its correction, nothing more.

Cut from the first draft: registering the script in the `SCRIPTS` list of `test_release_testing_protocol.py` (not asked for; only fixed if an existing test fails).

Kept on purpose, not in the issue text: the changelog entry (a user visible new script, with the `New:` label Clay's order requires) and the one `ROLES` exception sentence in `SKILL.md` (without it the file would say every script takes the three role values, which the runner does not).

Wave 4 note: `/sc:reflect --mode pre` was not run. The source snapshot is the one-line pointer to the issue, so it holds no requirement ids and reflect would force Tier 2 (several reviewer agents and a debate) for a plan of six tasks. This comparison by hand replaces it. The contract records `reflect_status: skipped` and says why.
