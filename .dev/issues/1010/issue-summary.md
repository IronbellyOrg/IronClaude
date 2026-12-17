# Summary: #1010 [Review Panel RP-13] Fold in and re-test proven designs

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1010
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`; remaining work is one research/closeout area, up to 4 hours)
- Effort estimate: 2 hours
- spec-route: design — the remaining none-proven route has explicit acceptance criteria: inventory link and class counts in the close comment, with results on #1010 and #992.

## What the issue asks for

RP-13 conditionally records, folds into the shared Review Panel and blind-retests each tasklist design RP-3 classifies as proven. Its alternative is to close “none proven” with the inventory link and class counts. RP-3's current open-branch inventory counts **0 proven, 9 not proven, 1 untested**, so the remaining work is to verify that finding and prepare the authorized none-proven closeout, not implement or run live evaluations. The inventory is in open PR #1064, not integration; RP-4's plan is also branch-only in open PR #1067.

The owner/assignee is `ironbelly`. With the owner's typed go for the exact GitHub actions, the owning agent/coordinator posts the finding on #1010 and #992, including the inventory link, the 0/9/1 counts (10 counted rows, three background rows excluded), and that no fold-in or G-Q2 re-test ran, then closes #1010 as “none proven.” Until merged, identify the inventory as branch-only and link PR #1064; recheck its state and counts at posting time. Never post results on #550. This worker has made no GitHub write or closure.

This is a **research-stage claim**, with Project Status **Research**. **No tasklist exists for #1010.** The owner has lifted the rule that a step waits for its predecessor to close; stale #1009-closed/#1074-merged instructions are not a current prerequisite. These are stage and sequencing facts, not problems to solve. The 2-hour estimate covers remaining evidence checking and closeout preparation, not elapsed waiting for permission or merges. If the inventory later gains a proven member, reassess scope and effort: shared-core changes and paid blind evaluation would be a separate, potentially complex route, not part of this estimate.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `origin/integration` at `ef96fe409731e7b41fad154bcd8bc71e208511c8` | Refreshed comparison base; this checkout's source is older, so current files were read with `git show`. |
| `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md` | Durable inventory named by RP-4. Currently only on `origin/ironbelly/issue-1000`, open [PR #1064](https://github.com/IronbellyOrg/IronClaude/pull/1064). [Branch inventory](https://github.com/IronbellyOrg/IronClaude/blob/ironbelly/issue-1000/.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md). Ten counted rows: 0 proven, 9 not proven, 1 untested. |
| `.dev/research/review-panel-unify/rp-4-unification-plan.md` | Open [PR #1067](https://github.com/IronbellyOrg/IronClaude/pull/1067), branch `origin/ironbelly/issue-1001`. Section 6.3 names the durable location and shared-core fold-in route; existing evidence stays read-only. No qualifying design means no design-specific patch list. |
| `.dev/research/review-panel-unify/rp-13-proven-designs-retest.md` | Allowed new RP-13 record, absent from integration; issue makes file changes N/A for the none-proven alternative. Do not manufacture this record or an implementation PR merely to close an empty proven set. |
| `src/superclaude/cli/review/findings.py`, `findings_v2.py`, `ledger.py` | Shared-core files named by RP-4. Conditional destinations only: list actual intended fold-in files before any edit if a proven design emerges. No edits justified now. |
| [Parent #992](https://github.com/IronbellyOrg/IronClaude/issues/992), D4-a/S11 | Owner “D4-A Drop it” (2026-12-02): tasklist is not a caller; designs enter through RP-3/RP-13, not discarded. Reopen D4 if a future proven design requires a tasklist host. |
| Parent #992, D7-a and D8-a/S13 | Owner “D7-A” and “D8-A” (2026-12-02): hand-run rig now, #487 later; headless backlog rule covers #487 only. Settled answers, not authorization to start runs; neither blocks none proven. |
| `.dev/eval-workspaces/tasklist-review-panel/`, `.dev/research/346-review-loop-experiments/` | Historical evidence remains read-only. Inventory distinguishes missing inputs, exploratory leads and failed confirming tests. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/RECALL-CORRECTION.md` | Merged PR #1052 corrects blocking recall without changing gate failure/non-adoption; do not rely on archived old recall values. |
| `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` | Merged RP-1 baseline and lost-evidence record. Its G-A results are not a new #1010 run. |
| `src/superclaude/cli/review/panel.py` | Reflect's three-reviewer cap remains; no reason to change it on the none-proven route. |
| G-Q2, only if a design becomes proven | Same 16-defect ground truth, blind scoring; first regrade the 44-defect ledger, freeze rule/bar/minimum detectable effect; exclude unserved, substituted or unknown served models. No live run was made here. |

## Analysis

- [Accuracy check](accuracy-check.md): out_of_date; current none-proven conclusion and stale sequencing/decision text.
- [Focused analysis](analysis/analyze-proven-designs.md): follows the installed analyze command at standard depth, without a depth flag; separates open proposals from integration, covers evidence quality and the minimum remaining route.
- Local links open on GitHub only after these input files have been committed and pushed by an authorized workflow. This worker did not stage or commit them.
