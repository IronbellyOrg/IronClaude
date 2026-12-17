## Accuracy check for #784

**Verdict:** current

Checked against `origin/integration` at `37d470350c999b97a150c8b50de76ebb981bbfe0`, and the pull requests merged since the issue was opened (171, list truncated: no). The updated 2026-12-03 block and kept scope govern this verdict. The per-issue final YAML block remains missing; startup merged today is not that block or the full #782 layout.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | “prints one YAML block shaped like the `/sc:closeout` result” | still true as missing work | `src/superclaude/skills/sc-closeout-protocol/templates/result.md` has the last-printed YAML pattern: status `complete`, `partial`, `stopped`, issue, PR, escalations and stop. Current `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` has startup only, not a per-issue result. |
| 2 | “issue, pr, outcome ... escalations and stop code” | still true as acceptance requirement | Closeout supplies a pattern, not an identical schema: it uses `closeout.status` and nested `issue`. #784 needs its minimal coordinator block mapping outcome to those existing status words. |
| 3 | “When one issue's workflow ends, or the session stops early” | still true as missing work | The startup skill has guide-load refusal exits but no final result block/normal-and-early-stop parse fixtures. `tests/skills/test_coordinator_startup_contract.py` and `test_coordinator_guide_load.py` are startup checks. |
| 4 | “Depends on #782 ... build this item after #782” | still true | PR #1124 for #782 is OPEN. Its changed files include `refs/return-contract.md` as scaffolding, not an implemented return-body. PR #1123 ships startup loading only. |
| 5 | “#783 (stop code): the block reports the stop code that item defines” | still true as dependency | The merged startup skill explicitly calls its refusal code provisional until the STOP-code issue lands; use #783's settled codes, not a new code family. |
| 6 | “Plan (pushed, on the integration branch)” | still true | Spec, decisions, debate verdicts and all fourteen section files are tracked. `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:228` is historical FR-26 JSON-verb scope; the latest owner ruling settles #784 as separate closeout-style YAML. |
| 7 | “round” and “Run id” ... only when #799 and #786 land | still true as scope boundary | Neither field belongs in this build. Existing Run rules or brief round context do not authorize adding them now. |
| 8 | Comment links round-2 findings in PR #860 | still true for artifact | `.dev/issuecleanup/b/1/784/findings.md` is tracked on origin/integration; historical evidence only. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1123 | Load Orca's orchestration guide at startup | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, `refs/wave-0-load-guide.md` and `scripts/load-guide.sh` under that skill, startup tests | Startup exists now, but not #782's full layout or #784's block. The review's “no coordinator skill” observation is stale. |
| #1012 | Post-merge finish rule and worktrees route | `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` | Partial/stopped closeout reporting and hand-back input, not the coordinator final YAML. |
| #1029 | Worker brief and closeout audit | `src/superclaude/skills/sc-closeout-protocol/templates/result.md`, `src/superclaude/skills/sc-closeout-protocol/refs/result.md` | Remaining-work output extends the reference pattern; do not duplicate its full schema. |
| #1046 | Refuse an unmerged PR in each settle step | `src/superclaude/skills/sc-closeout-protocol/templates/result.md`, `src/superclaude/skills/sc-closeout-protocol/refs/result.md` | Current closeout shape remains the reporting reference. |
| #1125 | Approve amendment A5, open full-submit | `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` | Activates the existing post-merge route, not a final coordinator block. |
| #1127 | Fix closeout retry and same-second reopen | `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh`, `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `tests/skills/test_closeout_protocol.py` | Runtime fixes; no coordinator return schema. |

PR #1124 was checked separately as OPEN, not counted as merged. No dedicated #784 implementation plan was found by the scout. Used integration-ref file reads, tree/search inspection and GitHub queries; Augment/codegraph MCP tools were unavailable. No tests, fixtures or live coordinator run were executed.

<!-- sc:issue:accuracy-check -->
