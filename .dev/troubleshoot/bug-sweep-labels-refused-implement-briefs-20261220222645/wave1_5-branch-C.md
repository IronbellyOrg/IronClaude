# Wave 1.5 Branch C (semantic-restriction extraction), returned by troubleshoot-analyst, persisted by parent

Only WORKER-CONTRACT.md states hard rules on how a STOP code maps to the freeze; the sweep code carries no MUST-style text, only the single `E-RESUME-NEEDED` exemption.

| source_file | file_line | quoted_text | applies_to |
|---|---|---|---|
| src/superclaude/core/WORKER-CONTRACT.md | 355 | "A plan is frozen when its latest implement contract is `blocked`, or `failed` with any STOP code other than `E-RESUME-NEEDED`." | base freeze rule |
| src/superclaude/core/WORKER-CONTRACT.md | 355 | "A contract whose STOP code is `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` or `E-PLAN-NOT-REVIEWED` is exempt from the freeze, like `E-RESUME-NEEDED`, whether it is `failed` or, for a panel FAIL, `blocked`: the first three are written before any plan is read, and the coordinator owns the review loop." | exemption for 4 codes, both statuses; sweep does not honour it |
| src/superclaude/core/WORKER-CONTRACT.md | 355 | "The exemption is narrow. `E-NO-RULING` (a brief that passed `--force`) is not exempt and stays frozen, and an `E-NO-TASKS` record from an unreadable source is not exempt either." | limit: do not exempt every E-* code |
| src/superclaude/core/WORKER-CONTRACT.md | 355 | "An exempt record never replaces an earlier freezing record as the plan's latest implement contract: the coordinator skips it when it looks for that contract." | latest-contract selection; in the sweep, an exempt row must not erase another frozen row of the same worktree |
| src/superclaude/core/WORKER-CONTRACT.md | 360 | "`E-RESUME-NEEDED` alone may be re-run by the coordinator without the person ..." | re-run authority only for E-RESUME-NEEDED; unchanged by this issue |
| src/superclaude/core/WORKER-CONTRACT.md | 362 | "This contract text governs dispatch. The sweep's `frozen` policy label is a report only, and it still reads the exempt rows above as frozen; ..." | documents the mismatch this issue closes; sentence becomes false after the fix (contract edits are out of scope) |
| src/superclaude/core/WORKER-CONTRACT.md | 348 | "...`E-NO-SOURCE`, `E-SOURCE-MISSING` or `E-LEGACY`: ... nothing was read or built, and no plan is frozen ..." | input refusals leave no frozen plan |
| src/superclaude/cli/sweep/classify.py | 104 | `_RESUME_CODE = "E-RESUME-NEEDED"` | only exempt constant in the sweep |
| src/superclaude/cli/sweep/classify.py | 189 | `_freeze_codes` drops only `_RESUME_CODE` | shared filter for policy_of and _rule_waiting_signal |
| src/superclaude/cli/sweep/classify.py | 528 | `policy_of`: failed + any freeze code, or blocked + (freeze code or "sc:implement" in command) -> frozen | blocked implement fallback freezes even exempt codes |
| src/superclaude/cli/sweep/classify.py | 304 | `_rule_waiting_signal`: failed + any freeze code -> waiting kind b "frozen plan" | second consumer of the filter |
| src/superclaude/cli/sweep/classify.py | 604 | `if worktree.frozen is True: return "no", "frozen plan"` | removal advice follows frozen rows (set at :1105-1113) |
| src/superclaude/cli/sweep/report.py | 652 | `"frozen" if r.policy == "frozen" else "unknown",  # never "not frozen" (OQ-11)` | a non-frozen row must print `unknown`, never "not frozen" |

No constraint text found in sweep/contract.py (only the field name `rows[].policy`, line 59), coord_watch/observation.py (policy is a stored and compared string) or sweep/models.py:397 (type comment). Not checked by the worker: tests/sweep/test_classify.py.
