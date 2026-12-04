# Summary: #792 Coordinator C11: Define and validate a valid worker_done message

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/792
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`; one sweep area, over 4 and up to 16 hours)
- Effort estimate: 5 hours
- spec-route: design — The Medium kept scope names the reader, validity rules and table-test acceptance criteria.
- Plan sources: No dedicated implementation plan found on origin/integration. `.dev/tasks/done/TASK-WF-design-20261201-072839/source.md` and its tasklist defer #792 as a #790 seam, not an implementation plan. Current sources are the updated issue, `.dev/issuecleanup/c-items-review-20261203/792.md`, and `src/superclaude/core/WORKER-CONTRACT.md` WC-4/WC-5.

## What the issue asks for

Add validity checks to the sweep's existing contract reader and show invalid contracts in its existing report without stopping the sweep. Check presence of the seven owner-listed WC-4 keys, the four worker_status words, a nonempty blocked_question when blocked, and agreement with the WC-5 Orca outcome mapping. One table test must accept a good contract and flag every specified failure. Do not add a module, worker_done receiver, duplicate-finish/identity-quarantine checks, or PR/branch/regression fields.

The 5-hour estimate covers reader/model evidence, outcome-aware classification/report wiring and tests, not a live Orca run. Preserve the difference between an unread contract and a parsed invalid one. The seven-key presence rule does not require every conditional value to be nonempty. WC-5 permits an Orca failed outcome with worker_status succeeded after an authorized commit fails or is refused; account for that exception and unavailable outcome evidence rather than comparing the two words for equality.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/sweep/probes.py` | `_contract_from_text` currently loses missing-key evidence; parse_worker_show already reads projection.outcome. Keep YAML, path, size, stable-read and project-scope safeguards. |
| `src/superclaude/cli/sweep/models.py` | ContractRecord has no validity/key-presence evidence; OrcaObservation carries outcome. Any small evidence addition must retain compatibility with existing record construction. |
| `src/superclaude/cli/sweep/classify.py` | Joins contracts to workers and classifies blocked, failed and settled rows; evaluate outcome agreement in this existing flow. |
| `src/superclaude/cli/sweep/report.py` | Make invalidity visible in existing output, distinct from the no-contract-read group added by #1036; no new owner-maintained file. |
| `src/superclaude/core/WORKER-CONTRACT.md` | WC-4 defines keys/statuses; WC-5 defines outcome mapping and the authorized-commit exception. |
| `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_classify.py`, `tests/sweep/test_report.py` | Existing seams for the validity matrix, visible evidence and unchanged valid classifications. |
| Issue #954 | Contract preservation is separate; coordinate the read location when a worktree has gone without taking on preservation here. |

## Analysis

None: the accuracy check found the issue current, so no analysis ran. Verified against origin/integration at `37d470350c999b97a150c8b50de76ebb981bbfe0`, not the older Coordinator checkout. Codegraph and Augment tools were unavailable; used git show/git grep and file reads. No tests or live Orca actions ran.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261203-121235 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261203-121235/)
- Review report: .dev/reflect/pre-issueSummary-20261203121449/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
