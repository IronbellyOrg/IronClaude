# Summary: #998 [Review Panel RP-2] Caller map, entry-point document and "ledger" glossary

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/998
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`)
- Effort estimate: 8 hours
- spec-route: design — One docs-only deliverable has stated acceptance criteria and bounded scope; the work is documenting one review system, not changing several subsystems.

## What the issue asks for

Write one reference document that shows how spec-panel, reflect shadow, workflow and cli-eval reach the shared review helpers, with checked file and line references. Explain the different review/evaluation meanings of “ledger”, identify retired cli-portify and tasklist command surfaces, and note the two optional review command modules that are named but absent. Change only the proposed `docs/reference/review-panel-callers.md`; do not change code, skills, prompts, tests, the finding model or default engines. Completion includes the existing G-A checks and a fork pull request under the issue's approval rules.

The accuracy verdict is **out_of_date**, checked against `origin/integration` at `1148b90fab69851192de71e8073d09910b3e5d26`. RP-1 #997 is closed and its PR #1055 is merged, so its baseline and new contract-version test already exist; #520 and #549 are closed too. The four caller examples need conditions: workflow defaults to legacy reflect, quick workflow stays Tier 1, and reflect shadow is UC-1 measurement that does not decide the verdict. Stoprule's sealed ledger is now committed by #1035, and spec-panel's review-loop prose changed in #1048.

The issue's historical #487 cross-compare is not available in this checkout or integration's tracked paths. Its exact intended four-ledger set is **Not known yet**. Verified distinct examples include the runtime finding ledger, experiment ground-truth catalogue, Recipe Ledger reviewer evidence and stoprule sealed claim ledger, but additional execution and reflect diagnostic ledgers also exist. Do not invent a format mapping or assert that these are exactly the historical four; document the concrete formats and qualify the glossary's scope.

Eight hours allows about three hours for final integration-based caller/glossary verification, two hours to draft the single document, and three hours for line-reference review, G-A validation and closeout evidence. This is over four and no more than sixteen hours in one documentation area, so medium rather than complex. The estimate assumes no gate repair outside the allowed document; an unrelated failing gate must be recorded and escalated, not repaired by expanding RP-2's scope.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `docs/reference/review-panel-callers.md` | Proposed new and sole allowed product file; absent on the checked integration ref. |
| `src/superclaude/cli/review/` | Shared 20-module review kernel, command registration and data formats. |
| `src/superclaude/cli/review/__init__.py` | Optional registration lists `lint_cmd` and `estimate_cmd`; their modules are absent and deliberately skipped. |
| `src/superclaude/cli/review/panel_cmd.py`, `panel.py` | CLI-to-panel resolution entry layer. |
| `src/superclaude/cli/review/merge_cmd.py`, `ledger_cmd.py`, `ledger.py` | Runtime `review-ledger/1`, review rounds and finding status/decision ownership. |
| `src/superclaude/cli/review/telemetry.py` | Separate `review-telemetry/1` record, not a substitute name for the finding ledger. |
| `src/superclaude/commands/spec-panel.md` | Actual command entry; its prompt hard gate leads to shared helpers, and #1048 changes current review-loop prose. |
| `src/superclaude/rules/prompts/document_review_loop_prompts.md` | G1 caller target; Review panel section instructs resolve, merge and ledger revise. |
| `src/superclaude/skills/sc-reflect-protocol/SKILL.md` | G1 caller target; UC-1 effective-shadow steps only after final Tier 2, legacy default and stable contract authority retained. |
| `src/superclaude/skills/sc-workflow-protocol/SKILL.md` | G1 caller target; Wave 4 calls reflect with defaults; #969 makes quick depth explicit. Read integration, not this older checkout's version. |
| `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md` | G1 caller target; CREATE W2 invokes command-only spec-panel, indirectly reaching its helpers. |
| `src/superclaude/skills/sc-implement-protocol/SKILL.md`, `refs/managed-workspace.md`, `src/superclaude/agents/rf-qa.md` | Additional review-helper references for an exhaustive caller sweep; execution ledger is a separate concept. Do not edit these files. |
| `src/superclaude/skills/sc-spec-panel-stoprule-protocol/`, `src/superclaude/commands/spec-panel-stoprule.md` | Now tracked by #1035; separate sealed claim-ledger route and script-computed verdict. |
| `.dev/research/346-review-loop-experiments/p17/ledger.json` | Experiment ground-truth defect catalogue, distinct from runtime findings. |
| `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/scaffold/ledgerv1.py` | Experimental per-item evidence format with OK/PROBLEM/UNSURE and quote checks. |
| `src/superclaude/cli/install_retired_data.py`; PRs #629, #632, #633 | Evidence of removed command/package surfaces and installed-file retirement; ordinary tasklist documents remain valid. |
| `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` | Merged RP-1 baseline: sync and lint clean, 1325 passed and 1 skipped on `0a1a8f8de`, 38 verdict functions; separate post-addition contract-test run also recorded. |
| `tests/cli/reflect/test_panel_contract_lint.py` | #1055 added `test_every_accepted_contract_version_has_a_passing_recorded_example`; already covered by the existing G-A suite selection. |
| `tests/review`, `tests/cli/reflect`, `tests/skills/test_spec_panel_review_loop.py`, `tests/commands/test_workflow_command.py`, `tests/skills/test_model_alias_policy.py` | Existing G-A pytest selection. Fresh RP-2 results are Not known yet; this check ran no tests. |
| `.gitignore`, `.github/workflows/test.yml` | Generated `.claude/` mirrors explain why sync-dev precedes verify-sync; source remains the authority. |
| #951 and #953 | Both still OPEN and target integration; refresh baseline if either merges before validation. |

## Analysis

- [Review entry-point and ledger analysis](analysis/analyze-review.md): integration-based caller chains, ledger evidence, prioritized documentation risks, minimal validation roadmap and explicit limits. Followed `/sc:analyze` without a depth override; Codegraph MCP and Augment were unavailable, so the pass used guarded CLI readiness and Grep/Glob/Read plus integration objects.
- [Accuracy-check input](accuracy-check.md): per-claim verdicts and relevance assessment of all 45 scout PR records, including capped-list limitations.
