# Summary: #890 tasklist-review-panel codebase analysis

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/890
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`)
- Effort estimate: 8 hours
- spec-route: design — The issue gives explicit metric-correction, conclusion-preservation, owner-approval and recovery-or-documentation acceptance criteria.

## What the issue asks for

Correct a blocking-recall calculation in archived review-panel evidence and establish whether the joint report can be rebuilt. Preserve the historical figures until the owner approves restating them, and distinguish recoverable missing evidence from evidence that has actually been established as lost. This is evidence maintenance within one evaluation subsystem, not a new panel selection or a fresh model experiment.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/analyze_s.py` | Reads ground-truth counts and first-judge score rows, then calculates the incorrect recall numerator in `agg`. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/results/scoring/labels.tsv` and its score folders | Complete committed inputs for independently checking the severity recall figures. |
| `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/holdout-gt/*/ground-truth.json` | Source of the blocking-ID sets; HO-2 has four blocking defects, HO-3 six, and HX-1/HX-3 none. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/results/metrics.json`, `results/report.md`, `RESULTS.md` | Archived numeric and narrative outputs affected by a permitted restatement. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/joint_report.py` | Repeats the same full-covered-ID numerator and consumes score/run metadata for the joint report. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/run-joint.sh` | Enumerates six absent stronger-panel source sets. Its current rebuild claim is not achievable using repository inputs. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/tests/test_joint_report.py` | Three synthetic tests cover the lever rule and as-run/rerun selection, including an unjudged moved-aside original. They do not exercise mixed blocking/non-blocking covered IDs. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/REPORT.md`, `metrics.json`, `READING.md` | Published joint results and interpretation; preserve as historical evidence unless restatement is approved. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-stronger-panel/EXPERIMENT-REPORT.md` | Cited narrative missing from checkout and reachable-ref history. |
| `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json` | Cited lens file missing from checkout and reachable-ref history; production panel explicitly ships only the model mix, not these evaluation lenses. |
| `.dev/eval-workspaces/tasklist-review-panel/20261117-confirm/analyze.py`, `RESULTS.md` | Previously fixed confirming-analysis portability and terminology. Not the location of the outstanding severity-recall fix. |
| `.dev/research/open-decisions-20261115/OPEN-DECISIONS.md` | D-11 is already closed, keeping wonsol; does not establish permission to revise archived figures. |
| `src/superclaude/cli/review/data/review-default.json`, `review-panel.wonsol.json` | Current production default is still provisional wonsol. No production-model change is required for this issue. |

## Analysis

### Pass and evidence limits

Followed the installed `/sc:analyze` command's Discover → Scan → Evaluate → Recommend → Report flow at standard depth, without a `--depth` argument. No dedicated analysis template exists in the installed issue-protocol templates; this tool-input file reuses that directory's `issue-summary.md` skeleton and retains its sections.

Baseline: fetched `origin/integration` at `6cc2e8291258e25d6fce531a72137ee8a7b0002e`. The entire tracked tasklist-review-panel evidence tree, decision record and two production-default files have no diff between the current checkout and that ref. No integration commit after issue creation changes the evidence tree. `git log --all` checks cover reachable local/fetched refs, not unfetched remotes or deleted unreachable objects.

Codegraph: index_state=fresh, checked_at=2026-12-01T08:23:41Z; degraded: graph:unlisted. Access was CLI status only; no codegraph MCP lookup tools were exposed, so source discovery and inspection used Glob, Grep and Read. Augment/Auggie MCP was also unavailable. No source files were changed, no archived generators were executed and no pytest run was performed. The only calculation executed was a read-only UV snippet loading committed scores and ground-truth JSON, printing its result without writing artifacts.

### Finding 1 — Medium: the blocking-recall numerator uses the wrong class of IDs

`analyze_s.py` reads only each ground-truth document's total and blocking count. It sets `blk` to the full length of the judge's `gt_covered_blocking` list. That list means defects covered by findings the panel graded blocking; it does not mean the answer key grades each covered defect blocking. `agg` then divides that count by the answer key's blocking count. `joint_report.py` uses the same incompatible numerator and denominator in `collect` and `agg`.

A concrete committed example is severity run `sev1-s-HO-2-r1`, label `j9ddb716723`: its only covered-by-blocking ID is GT9, while HO-2's blocking IDs are GT1–GT4. That run contributes 1/4 to the current blocking-recall mean instead of zero.

Read-only recomputation over all 40 first-judge severity rows confirms:

| Arm | Runs on documents with blocking defects | Current mean | Mean after intersecting with blocking IDs |
|---|---|---|---|
| S | 10 | 0.1166666667 → 0.117 | 0.0583333333 → 0.058 |
| Z0 | 10 | 0.075 → 0.075 | 0.025 → 0.025 |

There are 20 first-judge runs per arm overall. The two documents with zero blocking defects must remain outside the blocking-recall average; this is not a zero-over-zero calculation or a change to the averaging rule. The recomputation found six non-blocking covered-ID occurrences across the full first-judge score set.

Impact is incorrect descriptive recall, not a changed adoption result from this narrowly scoped fix. G1 depends on wrong blockers, G2 on matched finding rows, G3 on all-defect found fraction and G4 on timing. None reads `blocking_fraction`, so correcting only this numerator leaves the recorded G1/G2/G4 passes, G3 failure and non-adoption unchanged. The joint report also publishes severity values and needs an explicit correction policy; it cannot be faithfully regenerated in full while its stronger-panel inputs are missing.

### Finding 2 — Medium: the advertised full joint-report rebuild lacks its inputs

`run-joint.sh` supplies these stronger-panel suffixes: the unsuffixed baseline, `-sole2`, `-wonder1`, `-sonsol`, `-wonsol` and `-emsol2`. For each it references a scoring directory, run directory and corresponding invalid-run directory under `20261114-recipe-ledger/`. None of the `scoring-stronger*` or `runs-stronger*` paths exists in the checkout, HEAD, the fetched integration tree, or their reachable path history. The two cited narrative/lens files are likewise absent.

The collector opens `labels.tsv`, reads each label's `score.json`, iterates run directories and consumes `run.json`/`timing.json`. Missing scoring input prevents the full report; missing run metadata is also consequential because the collector skips run directories it cannot visit. The archived `metrics.json` is output, not an alternative source format the current script accepts. Therefore the published 0.432 versus 0.188 comparison and bootstrap result were checked as archived text, not independently reproduced.

Permanent loss is **Not known yet**. Search old session logs, backups, other disk copies and any known archive locations before writing a final lost-input declaration. Those broader recovery searches were not run in this accuracy check. A deleted original worktree cannot itself prove all other copies are gone.

### Finding 3 — Low: decision status and ancillary notes are historical

The issue's “Open decision D-11” phrase is stale: the decision record explicitly says **CLOSED, KEEP WONSOL**. The selected production template is still provisional wonsol, so this work must not re-open model selection or silently change the default. That decision is not authorization to restate archived experiment figures.

The local untracked `.dev/status-reports/20261126-wonsol-evidence.md` says PR #886 is open, but GitHub records it merged. Use it only as a historical review summary. PR #886's inline replies explicitly leave the recall and input-recovery findings open. Its confirming-analysis fixes and unjudged-original regression test are already present and should not be repeated or removed.

### Recommended smallest complete fix

1. Retain a set of ground-truth blocking IDs per document in the two affected analysis scripts. For blocking recall, count the intersection of covered IDs with that set. Preserve overall defect coverage, matched-row counts, wrong-blocker counts, bootstrap settings and the exclusion of zero-blocker documents. Do not change the judge schema or the meaning of its existing score fields.
2. Add synthetic regression coverage to the severity analysis and the existing joint-report tests. No shared library or production-panel refactor is needed for these two archived scripts.
3. Obtain the owner's explicit approval before restating archived numbers. With approval, record the old/new severity recall values and explicitly state that the gate conclusion is unchanged. Do not regenerate the full joint report from an incomplete source set or silently patch only some archived outputs.
4. Make a bounded recovery search for all six stronger-panel input sets plus the cited report/lens file. If found, preserve the labels, scores and the small run metadata needed by the collector; check recovered files before committing them. If not recoverable after the search, add the issue's requested plain note, document the required inputs in `run-joint.sh`, and visibly mark `REPORT.md` not rebuildable from the repository. Do not invent replacement scores or rerun models as a substitute for the historical experiment.

### Test plan for the implementation

- Build a tiny answer key with both blocking and non-blocking IDs; put both types in `gt_covered_blocking`, and assert that only blocking IDs contribute to recall. Include an unknown ID and duplicate covered IDs to verify set semantics.
- Include a document with no blocking defects and assert that it is excluded from this mean without changing other measures.
- Compare the severity result against the committed-data check above: S rounds to 0.058 and Z0 to 0.025. Assert that other metrics and G1–G4 outcomes are unchanged by this numerator-only correction.
- Extend `20261116-levers-report/tests/test_joint_report.py` for the same mixed-ID case and retain all three existing lever/as-run tests. Run it with `uv run pytest .dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/tests/test_joint_report.py`; run the new severity regression tests with UV as well. This is a proposed implementation check, not a claim that these tests have been run now.
- Verify the input inventory against every `--source` in `run-joint.sh`. If recovery succeeds, compare a rebuild produced in a separate output location before changing the archive. If recovery fails, check that all three requested notices agree and that none claims a successful rebuild.
- Verify that the production-default JSON files are unchanged and that no approval is inferred from the keep-wonsol decision.

### Effort and scope

Estimate: 8 hours total within one evaluation-evidence subsystem: 2 hours for the two numerator fixes and regression fixtures, 2 hours for comparison and narrative updates, 3 hours for a bounded recovery search and the recovery-or-documentation branch, and 1 hour for validation. This fits the over-4/up-to-16-hour Medium rubric. Waiting for the owner's answer is not labor time; an extensive forensic recovery or a new experiment would need separate scope and a revised estimate.

Security: no newly identified security finding in the inspected analysis paths; recovered files still need inspection before preservation. Performance: no material performance concern found; blocking-ID set intersection is small compared with existing score reads and bootstrap work. Architecture: keep changes in this evaluation workspace; production panel configuration, model routing, installer and shared review-engine design are outside this issue.
