# Summary: #1774 part 3 of 5: low findings in the detection-contract setup code

Plan ONLY part 3 of the approved five-part split of issue 1774 (pull request submit audit clean-up). Parts 1 and 2 are delivered as pull requests 2039 and 2047, and this branch starts from the integration branch that holds both.

## Rules

- One pull request for this part, against `integration`, in repository `IronbellyOrg/IronClaude`, with `Refs` for issue 1774 and no closing word.
- File no follow-up issues and no sub-issues. Fix medium and high review findings in the same pull request; leave the rest as known notes.
- Do not weaken any guard or check that parts 1 and 2 added. The pull request is left for the coordinator to take in.
- Do not run the whole test suite locally. Run `uv run pytest tests/pr_submit -q` plus any other test file a task names, `make lint`, `make sync-dev` and `make verify-sync`; check format with `scripts/ruff.sh format --check src/ tests/`.
- Edit under `src/superclaude/` and `tests/`, never `.claude/`. Keep the diff of code and tests under 1,500 changed lines; plan records under `.dev/tasks/` are not counted.
- The pull request body lists each of C-0762, C-0763, C-0764 and C-0765 with its outcome and commit; a file outside `tests/` and `src/superclaude/` needs one body line with its reason, and files in this plan's folder under `.dev/tasks/` are expected.
- Line numbers may have moved; find each place by its text.

The three tasks below come from Phase 3 of the approved plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-172334/TASK-WF-issueSummary-20261227-172334.md`, with the earlier review's note A4 added to the first one.

## Task 1: Stop reading the word issue as proof of findings (C-0762)

In `_expected_result` (`src/superclaude/pr_submit/contract_setup/candidate.py`), stop matching the words "finding" and "issue". Decide `findings` by the signals `src/superclaude/pr_submit/classifier.py` uses (a `has_findings` flag, a `findings_count` above zero, or an open inline comment with a path, line and body), reusing the classifier's helpers for entries by an observed reviewer. When the payload holds review threads, count the reviewer's unresolved threads through the classifier's helper; otherwise skip replies and resolved comments (A4). Keep the `declined` and `polling` branches. An entry with no author no longer counts as the reviewer. `src/superclaude/cli/reflect/commands.py` passes `expected_classifier_result` to validation and must keep working.

Acceptance criteria:
- New cases in `tests/pr_submit/test_contract_setup_evidence.py`: reviewer bodies "No issues found" and "no findings" give `clean`, and an authorless entry is ignored; they fail before the change.
- A review with `has_findings: true` and no inline comment, or with `findings_count: 1`, gives `findings`; validating it with the derived expectation passes.
- A payload whose only reviewer thread is resolved does not give `findings` from that thread (A4).
- `tests/pr_submit/test_contract_setup_questions.py` passes.

## Task 2: Treat a validation report without identity as stale (C-0763)

In `_stale_blockers` (`src/superclaude/pr_submit/contract_setup/diagnosis.py`), add a blocker when the report has no evidence hash, and when a repository or pull request number is known but the report has none. `write_report` in `writer.py` already writes all three fields. In the same module, `_validation_result` accepts only `passed` as a pass (today `ok`, `pass` and `success` also count). Update the empty-report case in `tests/pr_submit/test_gate_helper_differentials.py`, keeping the test names its registry lists and the part 2 stale-report test meaningful.

Acceptance criteria:
- A test in `tests/pr_submit/test_contract_setup_diagnosis.py`: a report holding only `result: ok` diagnoses as stale, and is ready before the change.
- A report written by `write_report` for the same evidence still diagnoses as ready.

## Task 3: Remove the validation checks that cannot fail and anchor the report folder (C-0764, C-0765)

In `src/superclaude/pr_submit/contract_setup/validation.py`, make `pagination_recorded` fail when `pagination_complete` is False and remove `candidate_loads` and `severity_path_recorded`; update the test in `tests/pr_submit/test_contract_setup_validation.py` that names the latter. A candidate that cannot load must still surface as an error. In `writer.py`, `_ensure_report_destination` must require the resolved folder to be inside `<current repository root>/.dev/pr-monitor/probes`: resolve the root, but do not resolve `.dev/pr-monitor/probes` through symlinks. This replaces its `.claude` path-part refusal (the anchor refuses `.claude` inside the repository, and a checkout under a `.claude` parent folder must work). `_atomic_write_text` must remove its temporary file when the write fails and `fsync` before the rename. Tests that call `write_report` with a temporary folder must make that folder the current repository root.

Acceptance criteria:
- A partial capture validates as `failed`; this test fails before the change.
- A report folder outside the repository that contains the three folder names is refused; this test fails before the change.
- A `.dev/pr-monitor/probes` that is a symlink into `src/` or `.claude/` is refused.
- `write_report` callers in `src/superclaude/cli/reflect/commands.py` and the tests still write under the probes folder.
- A failed write leaves no temporary file.
- Start state: none, launch path unchanged: src/superclaude/pr_submit/contract_setup/writer.py:108

## Revision 1

- Replaces package: TASK-WF-part3Source-20261227-204825 (archived under .dev/tasks/archive/TASK-WF-part3Source-20261227-204825/)
- Review report: .dev/reflect/pre-part3Source-20261227204859/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part3Source-20261227-210154 (archived under .dev/tasks/archive/TASK-WF-part3Source-20261227-210154/)
- Review report: .dev/reflect/pre-part3Source-20261227204859/review-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
