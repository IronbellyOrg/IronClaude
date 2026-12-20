issue 1550: Release testing: a fast path that runs only the safety tests; read gh issue 1550 on IronbellyOrg/IronClaude with --comments (the coordinator note sets the route and corrects the stale release_prep sentence: release_prep.py propose now picks the version by rule since PR 1541). Build small: read the catalogue's safety column via common.sh, no list of row ids in a script, no new test file, one small test per behaviour in the existing test files. The pipeline skill sc-release-pipeline-protocol merged in PR 1556.

## Findings to fix (review of TASK-WF-issue1550Release-20261220-153511)

The first plan was reviewed by `/sc:reflect --mode pre` (report `.dev/reflect/pre-issue1550Release-20261220154415/REPORT.md`, merged card `.dev/reflect/pre-issue1550Release-20261220154415/adversarial/merged-card.md`). The new plan must fix these blocking findings. The issue text each one rests on is quoted from `gh issue view 1550 --repo IronbellyOrg/IronClaude` (checked 2026-12-20).

- F1 (owner extras). `record.sh build_rows` adds every row-marked sub-issue outside the expansion back as an owner extra (record.sh:668-674), so a filter in the expansion alone does not give a verdict over the safety rows only. Issue, Components Affected: "the fast verdict must use the same saved selection without adding the excluded rows back through this extra-row path". Issue, Fix approach step 2: "Keep the same selection in record build and post, including their extra-row handling." The 16 live-session ids (GnnC) exist only inside `expand_rows` (common.sh:435-441), and non-catalogue extras must keep counting (tests/skills/test_release_testing_record.py:1852-1868).
- F2 (size report). Issue, Build small item 7: "Report the size. The pull request states the lines it added and removed, code and tests apart." Issue, Fix approach step 4: "report added and removed lines for product code and tests separately". The plan must produce these counts and say where they come from.
- F3 (pipeline test). Issue, Test plan: "after sub-issue 10 merges, add one small mode-selection test to its existing script test file ... The workflow must name the real test file and its exact `uv run pytest` command before approval. Do not invent a path or add wording tests to fill this gap." Issue, Fix approach: "Assumption: sub-issue 10 supplies an existing pipeline script-behaviour test file". Sub-issue 10 merged (PR 1556) with no pipeline script and no pipeline test file: `src/superclaude/skills/sc-release-pipeline-protocol/` holds only `SKILL.md` and `templates/result.md`. The plan must record this gap and the owner's options before approval.
- F4 (allowed files). Issue, Fix approach: "Stop and ask first if the work leaves these allowed files". The allowed files are the release-testing `SKILL.md`, `scripts/file-tests.sh`, `scripts/record.sh`, `scripts/common.sh`, `src/superclaude/commands/release-testing.md`, the pipeline `SKILL.md`, `src/superclaude/commands/release-pipeline.md`, `tests/skills/test_release_testing_file_tests.py`, `tests/skills/test_release_testing_record.py`, and the affected existing checks in `tests/commands/test_release_testing_command.py` and `tests/skills/test_release_testing_protocol.py`. Every other file the plan touches must be named for the owner's approval.
- F5 (`--tests` override). Issue, What to do item 3: "`/sc:release-pipeline --tests fast|full` overrides it." A plan that silently keeps a resumed parent's mode ignores `--tests`; `cmd_open` already refuses a `--commit` that disagrees with the open parent (file-tests.sh:332-341).
- F6 (mode line guard). The mode is read from the live parent body on every run; with a fix for F1 that drops excluded rows, a hand edit of the mode line from full to fast would remove filed, failing rows from the verdict. `check` already refuses an edited record comment (record.sh:993).

## Findings the new plan must not repeat

- F7: the user guide states the old usage (docs/user-guide/commands.md:468, 828-837, 845; docs/user-guide/flags.md:283-287).
- F8: the G01 release-test step expects the old usage line (docs/testing/release/G01-routing-help.md:188).
- Also raised: `docs/testing/release/README.md:5` says there is no light set; an explicit `--fast` on an open full parent was silently ignored; the pipeline rule left the tag `v` prefix, the no-tag case and an unknown mode open; a fast selection with zero safety rows would let `record.sh build` print PASS over no rows (record.sh:528-530); the pipeline learned a resumed parent's mode only from a build report that resume paths can skip (pipeline SKILL.md:29 already reads the parent body).

## Revision 1

- Replaces package: TASK-WF-issue1550Release-20261220-163412 (archived under .dev/tasks/archive/TASK-WF-issue1550Release-20261220-163412/)
- Review report: .dev/reflect/pre-issue1550Release-20261220163853/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issue1550Release-20261220-175338 (archived under .dev/tasks/archive/TASK-WF-issue1550Release-20261220-175338/)
- Review report: .dev/reflect/rereview-issue1550Release-20261220175706/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-issue1550Release-20261220-180002 (archived under .dev/tasks/archive/TASK-WF-issue1550Release-20261220-180002/)
- Review report: .dev/reflect/finalreview-issue1550Release-20261220180221/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
