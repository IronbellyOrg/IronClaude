# Summary: #1118 [BUG] Follow-up to PR 1117: four open review findings and unrun live relay cases C1 to C6 (issue 980)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1118
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`; remaining work is in the paid-test harness, not the already completed detector and budget fixes)
- Effort estimate: 8 hours
- spec-route: design — The remaining acceptance criterion is explicit and PR #1205 already supplies a component design for it under #1142; reuse that design, not a new brainstorm or a duplicate implementation.

## What the issue asks for

The original request was to fix four review findings from PR #1117 and record live relay cases C1 to C6, including a coordinator-visible `[ASK-RELAY]` line. PR #1145 has already merged all four fixes and the paid rerun: C0 and C3 passed; C1, C2, C4, C5 and C6 have recorded failures because the coordinator did not print that line. The visible-line requirement remains unmet, but open issue [#1142](https://github.com/IronbellyOrg/IronClaude/issues/1142) owns the chosen harness-printing change and the successful delivery-based rerun; its design merged in PR #1205, not its implementation. Do not repeat the four fixes, the completed evidence run, or the already settled printing-choice brainstorm; reconcile #1118 with #1142 and perform the remaining work once through that follow-up. The original acceptance criteria are not fully satisfied today, so the current evidence alone is not grounds to mark everything done.

Verified base: `origin/integration` at `5441325c4754f999b53c0454abed82d14eb63328` after fetching origin on 2026-12-07. The Coordinator checkout predates the touched source files; the analysis reads the remote Git blobs, not a different worktree or an assumed current local copy.

**Estimate basis and ownership:** 8 engineering hours is an assumption for the shared remaining #1142 U1 work: 4 hours for harness/assertion changes and free regression tests, 2 for live-run evidence and interpretation, and 2 for final regression and acceptance reconciliation. Unpredictable live-session waiting time is excluded. This is not an additional 8-hour implementation to launch under #1118, and it excludes #1142's separate skill-marker and paid-session-filtering additions. The earlier 20-hour complex estimate described the now largely completed multi-area work; it must not be used as today's implementation scope. No independent product-code change remains identified for #1118.

The owner comment on #1118 lifts the original 25 USD cap for its planned paid runs. This worker performed no paid run, and the recorded FAIL outcomes must not be relabeled as passes or taken as proof that later assertions in those cases ran.

## Relevant files and systems (cheatsheet)

Paths in this table are repository-relative paths at the verified remote revision; they are not claims that those files exist in this older Coordinator working tree.

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/sweep/asks.py` | Completed fix: compares normalized first question lines for equality, retaining the same-exchange reply boundary. No repeat detector fix is needed. |
| `tests/sweep/test_asks.py` | Already includes the exact short-versus-long question regression, multiline options, normalization and independent-question coverage. |
| `tests/paid/timing.py` | Completed command-boundary matching and busy-window evidence; still reads model assistant text for relay lines. #1142 U1 designs the replacement delivery-message reader here. |
| `tests/paid/harness.py` | Completed pre-create automation budget cutoff; coordinator brief still relies on model printing. Existing #1142 design moves reliable emission/evidence into the harness. |
| `tests/paid/test_terminal_asks_real.py` | C0 to C6 and their case-specific assertions. C5 now checks a real busy window; delivery still fails without coordinator-written text. Changing the observation rule must preserve settlement, option order, duplicate and concurrency checks. |
| `tests/paid/test_harness.py` | Free regression coverage already exists for command matching, pre-create transcript adoption, timing boundaries, unknown busy evidence and mailbox-only failures. |
| `tests/paid/budget.py`, `tests/paid/test_budget.py` | Budget validation, including the non-finite override repair from PR #1145; not an outstanding original fix. |
| `src/superclaude/cli/asks/relay.py` | Produces the `[ASK-RELAY]` mailbox body, not coordinator reply text. PR #1211 only changes coverage handling; the existing #1142 U1 design excludes product relay changes. |
| `.dev/tasks/done/TASK-WF-issueSummary-20261203-083803/artifacts/paid-run/results.md` | Merged record of all seven case outcomes; adjacent case JSON/logs/transcripts hold the evidence, including final C6 in attempt-3b. |
| `.dev/tasks/done/TASK-WF-issueSummary-20261203-083803/artifacts/paid-run/attempt-3/C5.json` | Records a valid busy window and removed automation, but no printed relay line; it is not a C5 PASS. |
| `.dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md` | Existing #1142 component design from PR #1205. U1 is the shared paid-harness follow-up; U2/U3 are separate additions, not new #1118 requirements. |
| PR #1117 / PR #1145 / issue #1142 | Merged base, merged fixes and recorded rerun, and the single remaining implementation owner respectively. |

## Analysis

- [Deep current-code analysis](analysis/analyze-paid.md) — `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1118/analysis/analyze-paid.md`.
- [Accuracy check](accuracy-check.md) — `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1118/accuracy-check.md`.

The analysis supersedes the earlier pre-#1145 analysis. Codegraph lookup tools and Augment were unavailable; remote Git source inspection was used. No tests, new live sessions, source edits, staging, commits or GitHub writes were performed by this worker.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261208-160723 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261208-160723/)
- Review report: .dev/reflect/pre-issueSummary-20261208160851/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
