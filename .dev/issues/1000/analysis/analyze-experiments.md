# Summary: #1000 experiment-folder analysis

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1000
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`)
- Effort estimate: 8 hours
- spec-route: design — The inventory and evidence checks have stated acceptance criteria; no review-engine implementation is requested.

## What the issue asks for

Standard `/sc:analyze` pass, without a depth override, following the installed command's Discover, Scan, Evaluate, Recommend and Report flow. Targets are `.dev/eval-workspaces/tasklist-review-panel/` and `.dev/research/346-review-loop-experiments/`, read through Git objects at `origin/integration` commit `57f45782db7bc38852c0313b6ed002a49fb8ec09`. This analysis prepares the RP-3 inventory task; it does not build the inventory or decide final result classes for every historical experiment.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `.dev/eval-workspaces/tasklist-review-panel/` | Fourteen immediate directories mix studies, arms, implementations and report aggregations. Markdown records, Python analyses, shell drivers and JSON score/ground-truth files are the relevant artifact types. |
| `.dev/research/346-review-loop-experiments/` | Earlier review-loop research with central, exp346, p11-p22 and p14r directories, plus top-level README and final results. Its latest path commit is `ec259f1b7`; no path commits occur after `6c0984326` on integration. |
| `20261116-holdout/RESULTS-HOLDOUT-20261116.md` | Registered Recipe Ledger outcome: not adopted, failed D1/D2/D3/D6. |
| `20261114-sweep-sheet/OPEN-ITEMS.md` | Failed pre-live freeze checks and owner stop; explicitly no live control/panel test. |
| `20261116-severity-test/analyze_s.py` and `RECALL-CORRECTION.md` | Corrected numerator intersects covered IDs with answer-key blocking IDs. Current code and archived numerical output intentionally differ. |
| `20261116-levers-report/READING.md` and `run-joint.sh` | Explain missing stronger-panel inputs and inability to reproduce full published tables. |
| `20261117-confirm/RESULTS.md` | Wonsol did not clear the registered confirmation bars on new plans. |
| `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` | Authoritative merged RP-1 search and baseline record; carries four lost evidence entries/families. |
| `tests/cli/reflect/test_panel_contract_lint.py` | RP-1's contract-version coverage test exists and is already in the G-A test selection. |

## Analysis

### Discovery and grounding

The single readiness check found CLI Codegraph 1.6.2 reporting the Coordinator index up to date. MCP lookup tools and Augment/Auggie were not exposed. CLI access does not enable graph lookups in this command; additionally this index covers the older working tree and excludes Markdown, not the requested integration objects. Discovery and inspection therefore used Git ls-tree, log, show and grep in place of searching the older local checkout. Read and Glob loaded the installed command, claim rules and templates. No index was created or changed.

Codegraph: index_state=fresh, checked_at=2026-12-02T06:11:05Z; degraded: graph:unlisted

Access: cli. Worktree root: `/home/coder/workspaces/worktrees/IronClaude/Coordinator`. The timestamp was captured in the readiness call after status/version inspection; it is not evidence that the index represents integration.

### Findings, ranked by impact

| Severity | Finding | Evidence and effect | Smallest complete response |
|---|---|---|---|
| High | Published summaries are not always reproducible evidence. | RP-1 section 5 marks the stronger-panel report, wonsol lens JSON and scoring/runs folder families lost. `READING.md` and `run-joint.sh` explain the absent score/run inputs. The archived wonsol comparison cannot be rebuilt from the repository. | Keep exact missing paths, mark them lost using RP-1 provenance, and separate a quoted historical result from reproduced proof. Do not regenerate or rewrite evidence. |
| High | Current analysis code and archived recall figures differ by design. | #1052 repairs both scripts; `RECALL-CORRECTION.md` gives S 0.058 and Z0 0.025 and records owner refusal to restate archives. The severity decision remains not adopted. | Cite the correction alongside archived results; never imply their figures are current or that the owner approved restatement. |
| Medium | A promising exploratory result or installed default is not a successful confirmation. | Recipe Ledger failed its frozen hold-out. Wonsol's confirmation has leads +0.099/+0.109 but lower bounds -0.004/-0.006, missing its frozen bars. Sweep Sheet stopped at a freeze check, before any live comparison. | Classify each experiment against its own registered criterion and ground truth. Record non-adoption separately from whether any narrower effect was measured. Final exhaustive classes are Not known yet. |
| Medium | Folder counting would duplicate experiments and mix historical scopes. | Fourteen immediate tasklist folders include separate S/Z0 arms and a joint report; the #346 tree predates the cutoff and its README/final results describe earlier studies. | Trace designs, runs and outcomes to unique experiments. Treat old #346 work as background unless a later experiment explicitly depends on it; explain any boundary inclusion instead of silently expanding scope. |
| Medium | Earlier #346 outcomes depend on the scoring method and have caveats. | `FINAL-RESULTS.md` says no design separated from the fresh baseline using audit scores, then reports significant PN1/ab3/ab4 effects under later defect-ledger rescoring. README flags provisional/replayed inputs. | Preserve method, ground truth, replay/correction status and decision rule whenever this background is cited; do not flatten it to a universal success/failure label. |
| Low | The issue carries stale coordination and gate wording. | RP-1 test now exists, integration has advanced, #550 is now under #992, and the owner has changed claim timing. #1058 merged during this check while #998 stayed open. | Use the current merged record and updated timing direction. Retain the no-post-on-550 and single-output-file boundaries. |

Severity here measures risk to the accuracy of the inventory, not a claim of a production outage or a security vulnerability.

### Quality and architecture

The needed change is a research index with links, not an engine change. Its consumers are the parent unification work and later steps deciding where and how proven designs are incorporated. No callers, exports, runtime configuration or public interfaces need changing. PR #873 and #886 supply the historical tasklist evidence; #940 concerns adjacent spec-panel variants and is not automatically a new tasklist experiment. PR #1035 and #1048 likewise affect that adjacent variant programme, not the RP-3 inventory file.

Preserve the sole allowed output path `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md`, fewer than 400 changed lines as a target. A row can carry a class, decision reason and evidence availability independently: an existing report with lost inputs is not the same as a missing report, and a never-run design is not a failed live experiment. Do not adopt a new classification vocabulary in place of the issue's three required classes.

### Security and performance

No executable change is needed. Historical scripts can write output folders and reports, so this pass did not run them. Raw transcripts were deliberately untracked at the cutoff commit; restoring or copying them is outside scope and unnecessary for an evidence-path inventory. No runtime security or performance audit was performed, and absence of vulnerabilities is not asserted. Inventory runtime performance has no material design requirement beyond bounded path checking.

### Validation and recommendation

1. Enumerate candidate experiments using post-cutoff history and the tasklist design/result records. Deduplicate arm folders and aggregate reports; use #346 only as justified background.
2. For every experiment, retain one required result class and a nonblank evidence path. Verify the counted run, relevant ground truth and decision rule before describing an improvement as proven. Keep the Recipe Ledger and Sweep Sheet non-adoption decisions explicit.
3. Check every listed evidence path in the fresh implementation checkout. Mark absent evidence lost with the merged RP-1 accounting. Reconcile unique row count against the sum of proven, not proven and untested counts.
4. Validate that only the authorized new inventory file changed. Do not edit evidence folders, panel templates, tiers, reflect contract fields or tests for this documentation task.
5. Run G-A in the specified order: `make sync-dev`, `make verify-sync`, `make lint`, then `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`, then count `def test_` matches in `tests/cli/reflect/test_verdict_mapping.py` (minimum 38). The contract-version test is already included. Compare any failure to RP-1's clean baseline, not to this older working tree. PR #953 and #951 are still open at the read.
6. Completion reporting belongs on #1000 and #992 through the authorized orchestrator/owner workflow, never #550 or #890. This worker makes no outward writes.

### Metrics and limits

- Fetched comparison: `57f45782db7bc38852c0313b6ed002a49fb8ec09`.
- Historical cutoff: verified ancestor `6c0984326cbb8fb06c4a36065de58b171d3f8175`.
- Discovered tasklist immediate directories: 14, not an experiment count.
- Lost-evidence accounting: four RP-1 entries, including two folder families, not four total physical files.
- Current verdict-mapping static test-definition matches: 38.
- RP-1 recorded baseline: 1325 passed, 1 skipped on `0a1a8f8de`; not a fresh pass at the current tip.
- Final inventory rows and class counts: Not known yet.
- No tests, report generators, broad backup searches, sync, lint or live experiments were run. The analysis inspected representative decision records and complete target-path change history, not every raw score file. Exhaustive experiment classification remains the implementation task.
