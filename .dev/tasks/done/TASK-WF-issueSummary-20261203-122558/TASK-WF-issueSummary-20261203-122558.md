---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-122558
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Coordinator C11: validate a worker_done contract in the sweep

Source: ./source.md
Goal: The sweep's existing contract reader records which WC-4 keys a contract holds, the existing classification flow flags a parsed but invalid contract (missing key, unknown status word, blocked without a question, status that disagrees with the Orca outcome), and the existing report shows those rows without stopping the sweep or changing any valid row's class.

## Constraints

- Issue 792 scope only: add no module, no worker_done receiver, no duplicate-finish or identity-quarantine check, no PR, branch or regression field, and no new owner-maintained file.
- Keep the safeguards of `_contract` in `src/superclaude/cli/sweep/probes.py`: safe YAML load, path check, size limit, stable read and project scope.
- An unread contract (no ContractRecord, the group added by issue 1036) stays distinct from a parsed invalid one.
- Contract preservation after a worktree is gone belongs to issue 954 and is not taken on here.
- No live Orca run; the work is reader evidence, classification, report wiring and tests.

## Phase 1: Reader evidence

## Task 1: Record which WC-4 keys a parsed contract holds

Add `keys_present: tuple[str, ...] | None = None` to `ContractRecord` in `src/superclaude/cli/sweep/models.py`; `None` means key presence was not observed, so every existing construction (`ContractRecord(path=..., worker_status=...)` in `tests/sweep/`) keeps working and is never flagged for missing keys. In `_contract_from_text` in `src/superclaude/cli/sweep/probes.py`, set it to the sorted names of the top-level keys of the parsed YAML that are among the seven WC-4 keys: `worker_contract_version`, `worker_status`, `command`, `report_path`, `artifacts`, `blocked_question`, `reason`. A file that is not valid YAML or not a mapping still returns a ContractRecord with an empty tuple, so it counts as a parsed contract with every key missing, not as an unread one. Define the seven names once as a module constant in `models.py` and import it where used. A key counts as present even when its value is empty or null.

Acceptance criteria:
- `_contract_from_text` on a full contract yields `keys_present` holding all seven names; on a contract without `reason` it holds six and lacks `reason`; on non-YAML text it yields `()`.
- `read_contract`, `_contract` and `_read_contracts` in `src/superclaude/cli/sweep/probes.py` still return the same records as before for every other field; the existing tests in `tests/sweep/test_probes_allowlist.py` pass unchanged.
- A new case in `tests/sweep/test_probes_allowlist.py` covers the three inputs above.

## Phase 2: Validity in classification

## Task 2: Add contract validity checks and a flagged note in the classify flow

Depends on: Task 1

In `src/superclaude/cli/sweep/classify.py` add `NOTE_INVALID_CONTRACT` (prefix text `invalid contract:`) and a pure helper `contract_problems(contract: ContractRecord, orca: OrcaObservation | None) -> tuple[str, ...]` returning one short reason per failed check, in this order: missing keys (only when `keys_present` is not None; text lists the missing names), `worker_status` not one of `succeeded`, `partial`, `failed`, `blocked` (including an absent value), `worker_status` is `blocked` with an empty `blocked_question`, and outcome disagreement. The seven-key rule checks presence only; it never requires `blocked_question` or `reason` to be nonempty except the blocked rule above. Outcome agreement follows WC-5 in `src/superclaude/core/WORKER-CONTRACT.md`: expected Orca outcome is `failed` for `failed` and `blocked`, `succeeded` for `succeeded` and `partial`. Compare only when `orca` is not None and `orca.outcome` is `succeeded` or `failed`; no Orca row, no outcome or an unsettled outcome is never a disagreement. Exception (WC-5, `src/superclaude/core/WORKER-CONTRACT.md` line 62): `worker_status` `succeeded` with Orca outcome `failed` is allowed only when the first line of the Orca row's `body_text` (`OrcaObservation.body_text` in `src/superclaude/cli/sweep/models.py`) starts with `worker_status: succeeded; commit not made`. When `body_text` is None the outcome evidence is unavailable and no outcome flag is raised; when the marker is absent but `body_text` is present, `succeeded` with Orca `failed` is flagged. Call the helper from `classify` (the function at the seam where `notes=_unique(notes)` is applied) so that the joined contract's problems are added to the row's notes as `NOTE_INVALID_CONTRACT` followed by the reasons. The class, rule and evidence of the row do not change: `_blocked_contract`, `_rule_finished`, `_health` and `_result` behave exactly as before.

Acceptance criteria:
- `contract_problems` returns `()` for a complete contract whose status agrees with the Orca outcome, and for a contract with `keys_present=None`.
- It returns a reason for each of: one missing key, an unknown status word, blocked with an empty question, `failed` with Orca `succeeded`, `blocked` with Orca `succeeded`, and `partial` with Orca `failed`.
- `succeeded` with Orca `failed` returns `()` when the `body_text` first line starts with `worker_status: succeeded; commit not made` (WC-5) or when `body_text` is None; with `body_text` present but lacking the marker it returns an outcome reason.
- A row whose contract is valid classifies identically to before; an invalid contract keeps its class and gains the note. The existing tests in `tests/sweep/test_classify.py` pass unchanged.
- A contract with no Orca row, or with outcome `in_progress`, produces no outcome reason.

## Phase 3: Report and acceptance test

## Task 3: Show invalid contracts in the existing report

Depends on: Task 2

In `src/superclaude/cli/sweep/report.py` add a bullet per invalid row in `_retained_problems`, under the existing "## Retained problems" heading (it has no early return), so `SECTIONS` stays at 13 entries and the 13-section test in `tests/sweep/test_report.py` stays unchanged. A row is invalid when any note of the row's classification starts with `NOTE_INVALID_CONTRACT` (not only the first note); each bullet shows ID, Class and the reasons. An unread contract (no contract read) never appears in this list, and an invalid one never appears in the no-contract-read group. Keep the report's `_distinct` row counting and the wording of existing sections unchanged. Mirror the note prefix in `report.py` the way `NO_CONTRACT` mirrors `classify.NOTE_NO_CONTRACT`, and add the same kind of equality check the existing tests use for that pair.

Acceptance criteria:
- A sweep result with one invalid contract prints a bullet for that row and its reasons under "## Retained problems"; with none it prints no such bullet. A row whose invalid-contract note is not its first note is still listed.
- The row of an unread contract still prints only under the existing no-contract-read group, and a row with an invalid contract prints in its own class section as before plus the retained-problems bullet, never in the no-contract-read group.
- `SECTIONS` still has 13 entries; the new case in `tests/sweep/test_report.py` covers the invalid, valid-only and unread-versus-invalid cases, and the existing cases, including the 13-section test, pass unchanged.

## Task 4: Add the table test for the validity matrix

Depends on: Task 2

In `tests/sweep/test_classify.py` add one parametrized table test `test_contract_problems_table` over `contract_problems`, using small `ContractRecord` and `OrcaObservation` builders already present in that file or `tests/sweep/conftest.py`. Rows: one good contract per status word that agrees with its Orca outcome (`succeeded` with `succeeded`, `partial` with `succeeded`, `failed` with `failed`, `blocked` with `failed`); the authorized-commit exception (`succeeded` with Orca `failed` and a `body_text` first line starting `worker_status: succeeded; commit not made`) accepted; `succeeded` with Orca `failed` and `body_text` present without the marker flagged; and one flagged row for each failure: every one of the seven keys missing in turn, an unknown status word, an absent status, blocked with an empty and with a missing question, `failed` with Orca `succeeded`, `blocked` with Orca `succeeded`, `partial` with Orca `failed`. Also include rows that must not be flagged: no Orca row, Orca outcome `in_progress`, `succeeded` with Orca `failed` and `body_text` None (outcome evidence unavailable), `keys_present=None`, and a `succeeded` contract with empty `reason` and `blocked_question` values but all seven keys present.

Acceptance criteria:
- Good and exception rows return `()`; every failure row returns at least one reason naming the failed check.
- The test fails if any of the four checks is removed from `contract_problems`, which the failure rows each exercise.
- `uv run pytest tests/sweep -q` passes in full, including the unchanged valid-classification tests.
