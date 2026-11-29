# Summary: #766 [BUG] Read workers show as Could not Determine

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/766
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`; one sweep subsystem, including its tests)
- Effort estimate: 16 hours
- spec-route: design — Medium with explicit acceptance criteria: relative contract paths must not become false absolute paths, independently proven finished workers should retain their class subject to the owner's ruling, and collection must cover multi-page Runs.

## What the issue asks for

Make the sweep report useful for large Runs by correcting contract-path extraction, deciding whether an incomplete transcript may override a proven finished outcome, and removing the fixed 50-detail-call/one-page collection bottleneck. The issue asks for regression coverage of relative paths, finished workers sharing a transcript pane, 101- and 250-worker Runs, and equal results from sequential and parallel detail reads. All three mechanisms remain in today's code; the later Run-ledger feature changes which Runs are selected but does not fix their workers' classifications. Keep implementation within the sweep package and its tests, preserving read-only collection, permitted-root checks and explicit reports of incomplete coverage. Current live counts and performance are Not known yet; the issue's 99-of-100 unknown result and speed measurements are historical evidence, not a new reproduction.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/sweep/probes.py` | Main fix area. `_CONTRACT_PATH_RE`, `_QUOTED_CONTRACT_RE` and `_contract_candidates` can misread a relative prose path; `_read_contracts` correctly rejects outside-root candidates. `_orca_reads` does not page, `_run_rows` reads shows sequentially, and Budget defaults to 50 details. |
| `src/superclaude/cli/sweep/classify.py` | `_contract_for` attaches contracts to workers. `_join_path_b` generates forced incomplete-transcript notes; `classify_all` applies `_force_unknown` after rules, including a finished match. |
| `src/superclaude/cli/sweep/models.py` | `report_folders` already resolves flag-style relative report folders against the worker worktree. It does not handle prose contract paths. Shared immutable records carry collection and classification evidence. |
| `src/superclaude/cli/sweep/commands.py` | `run` creates the Budget and drives collection/classification/report publication. Since PR #907 it uses the Run ledger only when no explicit Run and no bound Run exist. `_publish` remains the report-writing boundary for sweep run. |
| `src/superclaude/cli/sweep/ledger.py` | Separate Run inventory builder introduced by #907. `_fetch_workers` already has bounded pagination, but it does not supply the collector's workers. Ledger locking/storage means the package-wide “only one writer” claim is obsolete; preserve the narrower read-only sweep-run boundary instead. |
| `src/superclaude/cli/sweep/report.py` | Prints classifications, evidence and the new optional Run-ledger source/age header; report output must remain consistent with JSON classifications and coverage. |
| `tests/sweep/test_probes_allowlist.py` | Pins the ten exact read-only Orca templates, fixed show-cap sharing, full-page truncation, bounded reads and timeouts. Update deliberate behaviour changes and add paging/cursor refusal cases here. |
| `tests/sweep/test_classify.py` | Existing incomplete-tail tests intentionally require unknown; change only after the owner settles the policy. Add independent finished-proof cases and, if resolving prose paths, multi-worker/multi-contract attachment cases. |
| `tests/sweep/test_cli_contract.py`, `tests/sweep/test_ledger_input.py`, `tests/sweep/test_report.py` | Preserve explicit/bound Run precedence, saved-ledger fallback, missing-ledger errors, headers and public output while fixing collection. |
| `tests/sweep/test_readonly.py`, `tests/sweep/test_git_config_hole.py` | Existing read-only and safe git-probing checks must remain intact. |
| `tests/run_ledger/` | Adjacent regression coverage if the implementation borrows pagination ideas; do not replace the collector seam with the ledger runner. |
| `src/superclaude/commands/sweep.md`, `src/superclaude/skills/sc-sweep-protocol/SKILL.md` | `/sc:sweep` delegates to the same CLI, passes flags unchanged and reads its published report. No show-cap CLI flag exists today. |
| `src/superclaude/core/WORKER-CONTRACT.md` | WC-16 still requires the coordinator to read the sweep before acting; the local citation is now the Coordinator loop section, not the issue's old line 290. A live acceptance sweep belongs in the coordinator/person session, not this subagent. |
| Issues #590, #757, #534, #706, #339 | All currently OPEN. #590 overlaps the symptom, #757 needs meaningful class changes, #534 tracks sweep follow-ups; #706's more specific connection remains unverified. No duplicate decision is made here. |

## Analysis

- [Current-code analysis and proposed regression work](analysis/analyze-sweep.md) — `/sc:analyze` with no depth argument, following the installed command. Codegraph CLI readiness was fresh at 2026-11-28T13:23:14Z, but MCP lookup tools and Augment/auggie were unavailable; the pass used Glob/Grep/Read (`graph:unlisted`).
- Accuracy verdict: **out_of_date**, while all three principal defects remain relevant. PR #907 and release #911 add Run-ledger fallback, separate pagination and ledger writes. Commits `f71fed3a8`, `cbab5d757`, `e8a10c264`, `f07f6d966` change surrounding source/tests, not `probes.py` or `classify.py`. The linked backlog review was a historical snapshot; PR #861 is closed without a merge, not a fix.
- Baseline: checkout HEAD `e20e8cce6d4ed41657556467783f4ffee71f3171`; `origin/integration` `14a72a60c462ecbeac5257f4af03184fb3203d7a`. Inspected sweep source/tests/command agree between those revisions; no local sweep source/tests/command/skill changes were present. Use the supplied integration default for this handoff, not the issue's stale master-base instruction.

Two decisions must be explicit in the design. First, the issue requests the owner's ruling on whether tail-only evidence may override independently proven finished workers; neither comment supplies that ruling. Second, following a cursor requires reconciling the requested paging with the unchanged-ten-exact-templates constraint: the current collector worker-list form permits no cursor/limit. Any necessary narrow read-only allowance needs validation and refusal tests; do not bypass the call boundary. Neither this summary nor the linked analysis is approval for either decision.

The smallest permitted path correction is to skip relative prose contract tokens rather than falsely treating their suffix as absolute. If instead resolving them against the worker worktree, update both collection and attachment consistently: several workers/contracts can share a worktree, and resolving the disk candidate alone does not make `_contract_for` recognize the original relative text. Keep all existing outside-root rejection and ambiguous-contract protections.

Effort breakdown: 3 hours for path extraction/attachment and focused tests; 3 hours for the owner-approved transcript precedence and tests; 6 hours for bounded paging, worker-count-based shows and the requested small parallel reader; 4 hours for combined entry-point/report/read-only regression checks and acceptance evidence. Total **16 hours**, excluding waiting for owner answers. This is Medium because the engineering work is within one sweep subsystem and at the rubric's 16-hour ceiling; it assumes no external Orca changes, schema/data migration or broadening of read/write privileges. Re-estimate if those assumptions fail.

Verification to perform during implementation: revise existing cap and tail tests deliberately, cover 101/250 workers and several Runs, malformed/repeated cursors, duplicate ids, timeouts/partial coverage, quoted and relative prose paths, no worktree, shared worktrees, independently proven finished rows and contradictory evidence; compare sequential/parallel rows if parallel reads are added. Run the sweep test suite and adjacent ledger tests, then the repository regression gates requested in the issue. A coordinator/person should finally collect a large live Run and record coverage and class changes without treating the old 99/100 counts as an expected current baseline. No tests, live sweep, benchmarks or source edits ran in this accuracy-check worker.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261128-132804 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261128-132804/)
- Review report: .dev/reflect/pre-issueSummary-20261128132939/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
