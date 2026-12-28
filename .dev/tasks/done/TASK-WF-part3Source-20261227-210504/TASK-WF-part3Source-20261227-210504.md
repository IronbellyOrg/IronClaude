---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part3Source-20261227-210504
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 3 of issue 1774: low findings in the detection-contract setup code

Source: ./source.md
Goal: the four part 3 findings (C-0762, C-0763, C-0764, C-0765) each have one recorded outcome, and each behavior change has a test that fails without it.

## Constraints

- One pull request against `integration` in `IronbellyOrg/IronClaude`, using `Refs` for issue 1774 and no closing word. The coordinator takes it in.
- File no follow-up issues and no sub-issues. Fix medium and high review findings in the same pull request; leave the rest as known notes.
- Do not weaken any guard or check that parts 1 and 2 added, including the lock destination checks in `lockgate.py` and `writer.py`.
- Do not run the whole test suite locally. Run `uv run pytest tests/pr_submit -q`, any other test file a task names, `make lint`, `make sync-dev && make verify-sync` and `scripts/ruff.sh format --check src/ tests/`.
- Edit under `src/superclaude/` and `tests/`, never under `.claude/`. Keep the diff of code and tests under 1,500 changed lines; plan records under `.dev/tasks/` are not counted.
- The pull request body lists C-0762, C-0763, C-0764 and C-0765 with outcome and commit. A code or test file outside `tests/` and `src/superclaude/` needs one body line with its reason; files in this plan's folder under `.dev/tasks/` are expected.

## Phase 1: Part 3, detection-contract setup

## Task 1: Stop reading the word issue as proof of findings (C-0762)

In `_expected_result` (`src/superclaude/pr_submit/contract_setup/candidate.py`), remove the matching of the words "finding" and "issue". Keep the `declined` branch ("abnormally large") first and the `polling` branch last. Between them return `findings` when `classify(evidence.combined_payload, contract)` from `src/superclaude/pr_submit/classifier.py` returns `findings`, where `contract` is the one `derive_candidate` builds (build it before this call). `validate_candidate` makes the same call, so finding flags count only where the classifier reads them (F7). Copy no thread or comment rule: `classify` picks the completed review and identities, runs `_thread_findings` when the payload holds threads (None gives `polling`, so not `findings`) and otherwise skips replies and resolved comments (F3). An entry with no author does not count as the reviewer, in the `declined` branch too (F2). `derive_candidate` is the only caller, and `src/superclaude/cli/reflect/commands.py` passes its `expected_classifier_result` to `validate_candidate`.

Acceptance criteria:
- New cases in `tests/pr_submit/test_contract_setup_evidence.py`: observed-reviewer bodies "No issues found" and "no findings" give `clean`, and an authorless entry whose body contains "finding" or "issue" is ignored; all three fail before the change (F2). An authorless "abnormally large" entry does not give `declined`; this case also fails before the change (N1).
- A review with `has_findings: true` and no inline comment, and one with `findings_count: 1`, give `findings`, and `validate_candidate` with the derived expectation passes for each.
- A payload whose only reviewer thread is resolved, with the matching inline comment in `comments`, does not give `findings`; one with an unresolved reviewer thread does. Without `threads`, a reviewer inline comment that is a reply, and one that is resolved, do not give `findings`. Each of these payloads also holds a completed reviewer review with no finding flag (F4).
- `tests/pr_submit/test_contract_setup_questions.py` passes.

## Task 2: Treat a validation report without identity as stale (C-0763)

In `_stale_blockers` (`src/superclaude/pr_submit/contract_setup/diagnosis.py`), add a blocker when the report has no evidence hash, and when a repository or pull request number is known but the report has none. In the same module make `_validation_result` treat only `passed` as a pass: `ok`, `pass` and `success` are returned as they are, so `diagnose` reports validation failed for them. `write_report` in `writer.py` writes `result`, `evidence_sha256`, `repo` and `pr_number`, so its reports keep working. In `tests/pr_submit/test_gate_helper_differentials.py`, change the empty-report assertion of `test_stale_blockers_empty_report_no_blockers` to expect the missing-hash blocker without renaming the test, and keep the two stale differential tests failing when the hash comparison is removed.

Acceptance criteria:
- A test in `tests/pr_submit/test_contract_setup_diagnosis.py`: a report holding only `result: ok` diagnoses as stale, and is ready before the change.
- Two reports that hold the evidence hash, one lacking the repository and one the pull request number, diagnose as stale when both are known (F5).
- A report with the three identity fields and `result: ok` diagnoses as validation failed.
- A report written by `write_report` for the same evidence still diagnoses as ready.

## Task 3: Remove the validation checks that cannot fail and anchor the report folder (C-0764, C-0765)

In `src/superclaude/pr_submit/contract_setup/validation.py`, make the `pagination_recorded` check fail when `evidence.pagination_complete` is False, and remove the `candidate_loads` and `severity_path_recorded` checks. Keep the `DetectionContract.from_yaml` call that `candidate_loads` made, so a candidate that cannot load still raises. Update `tests/pr_submit/test_contract_setup_validation.py`, whose `test_severity_path_null_is_allowed_but_recorded_not_field_backed` looks the removed check up by name.

In `src/superclaude/pr_submit/contract_setup/writer.py`, `_ensure_report_destination` must require the resolved folder to be `<root>/.dev/pr-monitor/probes` or inside it, where `<root>` is the resolved current directory and the three folder names are appended without resolving them. This replaces both the three-name test and the `.claude` path-part refusal. `_atomic_write_text` (also used by `write_lock`) must flush, then `fsync`, then rename (F5), and remove its temporary file when the write or the rename fails. The callers of `write_report` are `src/superclaude/cli/reflect/commands.py`, which already turns `ContractSetupError` into a "validation failed" line, and tests in `tests/pr_submit/test_contract_setup_writer.py`; a test that writes under a temporary folder must make that folder the current directory.

Acceptance criteria:
- A partial capture validates as `failed`; this test fails before the change.
- A report folder outside the repository that contains the three folder names is refused; this test fails before the change.
- A `.dev/pr-monitor/probes` that is a symlink into `src/` or into `.claude/` is refused, and nothing is written at the target.
- A repository whose own parent folder is named `.claude` can write its report.
- A failed write leaves no temporary file.
- A test shows `os.fsync` runs before the rename with the full text already in the file, and another that `validate_candidate` raises for a candidate that cannot load (`augment_author_association=1`) (F5).
- `write_report` callers in `src/superclaude/cli/reflect/commands.py` and the tests still write under the probes folder, and `uv run pytest tests/cli/reflect/test_contract_status_cli.py -q` passes (F1).
- `uv run pytest tests/pr_submit -q`, `tests/pr_submit/test_contract_setup_writer.py` included, and the other checks in Constraints pass.
- Start state: none, launch path unchanged: src/superclaude/pr_submit/contract_setup/writer.py:108
