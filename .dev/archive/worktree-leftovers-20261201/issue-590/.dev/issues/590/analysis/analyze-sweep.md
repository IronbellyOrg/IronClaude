# /sc:analyze — sweep, issue #590

## Scope and method

Standard-depth, read-only pass following the installed `/sc:analyze` command, with no `--depth` argument. Targets: `src/superclaude/cli/sweep/` and its collection, classification and report tests under `tests/sweep/`.

Baseline: `origin/integration` at `2eba2d81fabbfcc8e437470500e4b21cbb446237`. The Coordinator checkout is older, at `e20e8cce6d4ed41657556467783f4ffee71f3171`. Its sweep source/tests have no local uncommitted edits, but seven source/test files differ from the default branch. Consequently, default-branch files were inspected with `git show` and their captured output with Read; source line references below refer to that default-branch tree, not the older working copy. No checkout, source edit, tests or live sweep ran.

Codegraph: index_state=fresh, checked_at=2026-12-01T05:14:08Z; degraded: none (access=cli; worktree_root=/home/coder/workspaces/worktrees/IronClaude/Coordinator; MCP lookup tools unavailable).

The guarded CLI readiness check reported the checkout index up to date. That index describes the older checkout, not `origin/integration`; analysis therefore used Glob/Grep/Read plus read-only git-object inspection. Augment/auggie tools were unavailable. No indexing or configuration changes were made.

## Discovery and architecture

The sweep directory contains seven Python modules, including its package initializer. The relevant path is:

1. `commands.run` validates CLI input, creates `Budget()`, selects explicit/bound/ledger Runs, calls collection and classification, and publishes a report.
2. `probes._orca_reads` follows worker-list pages, calculates required worker-show reads, reads those details through five threads, and records missing sources.
3. `probes._contract_candidates` finds brief-named contracts; `_read_contracts` reads only permitted roots. `models.relative_contract_paths` provides the shared relative-path interpretation.
4. `classify._contract_for` attaches contracts using that same interpretation; `classify_all` joins observations and applies classification and uncertainty rules.
5. `report` renders Markdown and JSON, including source gaps and lower-bound warnings. `ledger` selects Runs but does not solve missing worker contracts.

Affected consumers are the sweep CLI, `/sc:sweep`, and the coordinator's WC-16 read-before-action pass. A finished label is not admission, safe closure or permission to remove a worktree.

## Historical baseline measurement

Source: `/home/coder/workspaces/IronClaude/.dev/sweeps/20261117-065633-sweep.md`. The header records Run `run_93bfa00cae2b`, 18 worktrees, 264 rows, a six-hour window and incomplete source coverage. The uncertainty table is at lines 179–449. A read-only parser counted distinct IDs in that section, not repeated IDs in the Sessions table, source list or footer.

| Disjoint group within the 263 unknown rows | Distinct rows | Evidence in the saved report |
|---|---:|---|
| Orca workers whose detail read was skipped by the 50-show cap | 50 | All 50 IDs also occur in Source coverage with `show cap reached (50)`; the issue's two sample IDs match. |
| Read Orca workers with the missing-contract note | 45 | 36 also have a transcript-tail-only note; 9 do not. |
| Other read Orca workers with working-rule evidence, overridden by tail-only uncertainty | 5 | `liveness_verdict live, outcome in_progress, agentWait present and null`; all five are unknown with a tail-only note. |
| Transcript rows with no observable start because only a tail was read | 41 | 38 ordinary tail-only notes and 3 also marked with a future timestamp. |
| Other transcript rows without an observable join | 122 | 65 pane-not-in-scoped-Runs notes and 57 earlier-pane notes; some displayed notes are truncated. |
| **Total** | **263** | **100 Orca rows + 163 transcript rows**. |

The remaining classified row is a ready Task needing ownership review, not evidence of a captured human prompt. The report itself says 263 unknown and one waiting/ownership-review row. Missing-contract and tail-only causes overlap; adding their note counts would double-count 36 workers. These counts classify the report's evidence, not the true runtime state or a claim that removing each cause would independently make those rows finished.

The issue's suggestion that no worker looked live is contradicted by five rows in its own saved report: `ctx_40e5def7f6ee`, `ctx_5232d71bebe6`, `ctx_7390b86843e8`, `ctx_e1945bffb9b2`, `ctx_f9757f4fa894` (lines 200, 211, 224, 275 and 280). Zero final working labels did not mean zero working-rule matches.

## Findings and severity

### Medium — the no-contract presentation acceptance criterion remains unmet

`classify.py:273-292` still requires a parsed settled contract for the ordinary finished branch; a guard-refused first-line branch is an explicit exception. `classify.py:331-343` leaves an ordinary settled worker without a contract in `could not determine`, with the existing explanatory note. There is no separate completed-but-unread class in `models.CLASSES`.

Contract discovery is substantially better after PRs #945 and #948, but it cannot recover a contract deleted with a worktree. `probes.py:1634-1691` now explains that case as `worktree removed: contract gone` in Source coverage; classification remains unknown. That is useful evidence, not satisfaction of #590's requirement that an unread finished result not be lumped into the unknown class.

Recommendation: reconcile this remaining presentation criterion with the owner and the existing #954 retention feature before implementing anything. If separate wording is still required, design it without claiming completion, process death, admission or safe closure from an unread contract. Do not build a second reader or move the retention feature into this bounded issue by implication.

### Low — acceptance evidence must be reconciled, not copied between different Runs

PR #937 already follows pages and sizes shows by demand: `probes.py:157-271,1225-1377,1487-1525`. It retains a 90-second overall budget, ten-second per-call timeout, five threads, a 100-row maximum requested page size and 50-page bound. Gaps have explicit source reasons, and distinct workers are compared against the reported total.

Published evidence on #766 reports both pages and all 195 detail reads completed on `run_3c5063203944` in 15 seconds after #937. Later evidence reports 1 finished and 343 unknown rows after #945/#948, compared with 0 and 344 before the relative-path follow-up. That is a different Run from #590's 264-row baseline. It verifies useful scale behavior but is not a matched before/after run for #590. #766 was closed by an owner decision accepting 194 lost contracts; future retention is filed as #954. None of that silently closes #590 or decides its separate label requirement.

Recommendation: record which acceptance criteria those existing records cover, document the chosen bounds, and obtain an authorized current acceptance capture if still needed. Preserve the five-minute minimum; do not run a live sweep solely to finish this static check.

### Informational — the old working-zero explanation was incomplete

The five historical working-rule matches were forced unknown by transcript-tail uncertainty. The #937 exception in `classify.py:967-974` applies only to a finished match whose sole forced cause is tail completeness. It deliberately does not relax working or conflicting/unobservable joins. Extending it is a separate policy decision, not a missing line in the completed paging fix.

### Low — a collector docstring still quotes the old fixed cap

`probes.py:1314-1317` still describes `min(D, 50)` although `Budget` defaults to demand sizing and `_orca_reads` passes computed demand at line 1373. The implementation and new tests, rather than this stale explanatory text, establish behavior. Correct that rationale when documenting #590's bounds; do not restore the obsolete limit to match the docstring.

## Existing regression coverage

Read on the default branch; not executed by this worker:

- `tests/sweep/test_probes_allowlist.py:1224-1257`: default 60-of-60 detail reads and an explicit internal cap retaining ten skipped identities/reasons.
- `tests/sweep/test_probes_allowlist.py:1311-1388,1614-1634`: 101/250 workers, sequential/parallel equality, exact threaded call counts and complete continuation.
- The same file also covers refused/repeated/missing cursors, page/time bounds, overlapping pages and total-count gaps.
- `tests/sweep/test_probes_allowlist.py:2433-2452,2516-2535,2660-2694`: relative paths, removed-worktree reason and collection through a finished classification.
- `tests/sweep/test_classify.py:1445-1503`: proved finished results survive tail-only uncertainty; unproved or conflicting cases do not.
- `tests/sweep/test_classify.py:645-672`: the current settled-without-contract fallback remains explicitly tested.
- PR #937 also changes `tests/sweep/test_report.py` for finished/tail consistency and incomplete-list reporting; PR #579 supplies captured working-worker fixtures and CLI coverage.

## Security, performance and limits

No new security vulnerability was established by this targeted static pass. The added page form is narrowly validated and uses argument arrays rather than a shell; relative contract candidates still pass the existing allowed-root checks. Five-thread reads remain subject to the shared budget, and unread workers retain source reasons. Static inspection does not establish current throughput on real workloads.

FIN-F7 (chat outage-summary behavior), D-01 (after-the-fact output buffering) and the parent's other file-size limits remain outside this issue's fix scope. This pass does not reopen or certify them. WC-16 still specifies at most one sweep every five minutes; cadence is a coordinator duty, not a new CLI scheduler or limiter.

## Recommended completion and test plan

1. Use the measured 50/45/5/163 split above to replace the old two-cause assumption. Reconcile #590 with delivered PRs #937/#945/#948, closed #766 and open #954; make no new cap choice on the assumption that 50 is still the default.
2. Resolve the remaining settled/unread wording decision. Keep historic losses accepted under #766 separate from any new label or retention requirement.
3. Reuse the current page/parallel/path tests. If wording changes, update the existing missing-contract test and add text/JSON checks distinguishing unread results from proved finished/admitted/safe-to-close results.
4. Run focused sweep regression checks in an implementation checkout containing the default-branch fixes; do not claim results from this older working copy as validation of those fixes. The next authorized live capture should record Run ID, revision, worker/page/show counts, every skipped-source reason, class counts, elapsed time and contract availability. Compare like-for-like counts or explicitly label changes of Run/population.

Estimate for this remaining sweep-only reconciliation, wording/tests if retained, bounds documentation and acceptance record: 8 hours, Medium. Assumption: no new contract-storage subsystem is built under #590; that work belongs to #954. If retention is added to this scope, re-estimate rather than stretching the Medium label.

## Limits

No tests, live Orca capture, benchmark, contract recovery, source edits or GitHub writes were performed. Historical counts were recalculated from the saved report only. The current historical Run's availability, the original launch's exit code/coordinator identity, and a matched new run for #590 are Not known yet. Related-issue evidence is attributed to published comments/PRs, not represented as a fresh runtime observation.
