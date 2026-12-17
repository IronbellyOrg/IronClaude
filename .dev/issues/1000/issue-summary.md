# Summary: #1000 [Review Panel RP-3] Tasklist experiment inventory

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1000
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`)
- Effort estimate: 8 hours
- spec-route: design — Medium, with explicit acceptance criteria for inventory rows, evidence availability, class counts, posting boundaries and the G-A gate.

## What the issue asks for

Create one inventory of tasklist experiments after commit `6c0984326`, giving each experiment an evidence path and one result class: proven, not proven or untested. Record Recipe Ledger and Sweep Sheet as not adopted, distinguish existing results from missing evidence, and carry forward the corrected-recall and lost-input caveats from #890 and RP-1. The implementation may add only `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md`, aiming for fewer than 400 changed lines; historical evidence stays read-only. Completion includes G-A, class counts on #1000 and a summary on #992, with no RP-3 results posted on #550 and no work on its durable-destination criterion AC3.

The owner has superseded the old wait-for-closure claim rule: the next child may be claimed once the previous child's PR is open. During this check, the preceding PR #1058 for #998 actually merged into integration; #998 itself remained open at the last read. This is a timing update, not an unresolved decision or permission to expand scope.

The 8-hour estimate covers approximately 4 hours identifying and deduplicating experiments and locating their decision evidence, 2 hours classifying and writing the inventory, and 2 hours checking paths, totals, scope and the required gate. This is one research-record area, not implementation across review-engine subsystems. Exact row count and proven-design count are Not known yet; neither folder count nor adoption of a default proves a counted experiment succeeded.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `origin/integration` at `57f45782db7bc38852c0313b6ed002a49fb8ec09` | Fetched comparison base, including RP-2 #1058. The Coordinator working tree is older; it was not used as current code evidence. |
| Commit `6c0984326cbb8fb06c4a36065de58b171d3f8175` | Verified ancestor of integration and requested inventory cutoff; this commit untracks raw transcripts and is not an experimental outcome. |
| `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md` | Only allowed implementation file, currently absent from integration. |
| `.dev/eval-workspaces/tasklist-review-panel/` | Main evidence family. Immediate directories include experiment arms, implementations, reports and handoff notes, so do not assume one row per directory. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-holdout/RESULTS-HOLDOUT-20261116.md` | Recipe Ledger failed D1/D2/D3/D6 and was not adopted, despite its exploratory lead. |
| `.dev/eval-workspaces/tasklist-review-panel/20261114-sweep-sheet/OPEN-ITEMS.md` | Owner stopped Sweep Sheet after failed freeze checks; no live panel/control experiment was run for it. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/RECALL-CORRECTION.md` | Fixed numerator, S 0.058 and Z0 0.025; failed G3/non-adoption unchanged. Owner declined to restate archived reports. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/READING.md` and `run-joint.sh` | Missing stronger-panel inputs prevent full rebuilding. Published comparisons are historical text, not independently reproduced measurements. |
| `.dev/eval-workspaces/tasklist-review-panel/20261117-confirm/RESULTS.md` | Wonsol confirming test did not meet its frozen bar; do not infer proof from the selected default. |
| `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` | Merged #1055 record: passing G-A baseline at `0a1a8f8de` and four lost items/families. Use its documented search accounting instead of inventing recovered evidence. |
| Lost stronger-panel evidence | RP-1 marks `20261116-stronger-panel/EXPERIMENT-REPORT.md`, recipe-ledger `results/stronger-panel/lenses/lenses-wonsol.json`, `scoring-stronger*` and `runs-stronger*` lost. Preserve named missing paths and provenance. |
| `.dev/research/346-review-loop-experiments/README.md` and `FINAL-RESULTS.md` | Earlier related experiment summaries, including conflicting-looking audit and defect-ledger scoring outcomes with stated limits. No changes to this tree occur after the tasklist cutoff on integration; background, not automatically a new RP-3 experiment. |
| `docs/reference/review-panel-callers.md` | Newly merged RP-2 caller map; contextual reference, not an extra RP-3 edit target. |
| `Makefile`, `.gitignore`, `.github/workflows/test.yml` | Confirm generated `.claude/` mirrors and the need to sync before verification/testing. Fixed line numbers in the issue have drifted. |
| `tests/review`, `tests/cli/reflect`, `tests/skills/test_spec_panel_review_loop.py`, `tests/commands/test_workflow_command.py`, `tests/skills/test_model_alias_policy.py` | G-A pytest selection after sync-dev, verify-sync and lint. RP-1's contract-version test already exists within the selected reflect tests. |
| `tests/cli/reflect/test_verdict_mapping.py` | Current Git search finds 38 test-definition matches, meeting the static minimum; this is not a fresh test pass. |
| #1000, #992, #550 and #890 | Completion destinations are #1000/#992 only. #550 is open and already parented by #992, with older comments but no RP-3 results at this check. #890 remains open; no comments or edits there are authorized by RP-3. |

## Analysis

- [Standard experiment-folder analysis](analysis/analyze-experiments.md).
- [Accuracy check and merged-change accounting](accuracy-check.md).

The analysis used Git objects from the fetched integration branch and read-only GitHub checks. Codegraph MCP and Augment/Auggie were unavailable; the CLI graph describes the older Coordinator checkout, not the target branch. No experiment generator or G-A command was run by this claim worker. The next implementation must check every evidence path against its actual checkout, mark missing evidence explicitly, reconcile class totals, and run G-A there against the merged RP-1 baseline rather than treating the old baseline as a new pass.
