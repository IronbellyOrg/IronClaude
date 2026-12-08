---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-implementIssue99-20261202-051444
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# Write the review-panel caller map, entry-point document and ledger glossary (issue 998, RP-2)

Source: ./source.md
Goal: One new reference document, `docs/reference/review-panel-callers.md`, shows how spec-panel, reflect shadow, workflow and cli-eval reach the shared review helpers (with checked file and line references), explains the different meanings of "ledger", names the retired cli-portify and tasklist command surfaces and the two absent optional review command modules, and passes the existing G-A checks.

## Constraints

- Scope: `docs/reference/review-panel-callers.md` is the only product file created or changed. Do not edit code, skills, prompts, commands, tests, the finding model or default engines, and do not create a second file under `docs/`.
- Facts come from the issue summary at `.dev/issues/998/issue-summary.md` and its analysis at `.dev/issues/998/analysis/analyze-review.md`, but every cited path, symbol and line is re-read from the checkout before it is written. The checkout equals `origin/integration` at `1148b90fab69851192de71e8073d09910b3e5d26`; the document names that commit and a date.
- The historical issue 487 cross-compare is not in the repository, so the exact four ledger meanings it meant are Not known yet. Document concrete formats only and never claim they are the historical four, and never invent a mapping between formats.
- The target length is about 300 lines. Keep section and symbol names beside every line range because line numbers drift.
- Outward actions are not part of this plan: no commit, no push, no pull request. The fork pull request follows the issue's approval rules and `/sc:pr-submit --monitor 3` after the owner approves.
- An unrelated failing G-A gate is recorded and escalated; it is never repaired by editing another file.

## Phase 1: Caller map

## Task 1: Create the document with the entry layer and the four caller routes

Create `docs/reference/review-panel-callers.md`. Open with the checked commit (`1148b90fab69851192de71e8073d09910b3e5d26`), the check date and a one-paragraph purpose. Add a section on the shared CLI layer: `src/superclaude/cli/review/__init__.py` (creates the review Click group and loads optional command modules), `panel_cmd.py` and `panel.py` (panel resolution), `merge_cmd.py` and `ledger_cmd.py` with `ledger.py` (rounds, finding status and the PASS, REVISE or ESCALATE decision), and `telemetry.py` (the separate `review-telemetry/1` record). Add a caller table with these four routes, each with its checked chain, its activation condition and who decides the verdict:

- spec-panel: `src/superclaude/commands/spec-panel.md` has a hard gate on `src/superclaude/rules/prompts/document_review_loop_prompts.md`, whose Review panel section tells the agent to run `review panel resolve`, `review merge` and `review ledger revise`. This is agent-run CLI orchestration, not a Python import.
- reflect shadow: `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 4.3a, only for UC-1, only on a final Tier 2 and only with `--t2-engine shadow`; the default `legacy` never calls the panel, UC-2 accepts and ignores the flag, and legacy debate with the stable contract remains the verdict authority.
- workflow: `src/superclaude/skills/sc-workflow-protocol/SKILL.md` Wave 4 calls `/sc:reflect --mode pre` with default flags, so it reaches the legacy engine; quick-depth workflow stays Tier 1 and never calls the panel. State that workflow has no direct arrow to the kernel.
- cli-eval: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md` CREATE W2 runs the `/sc:spec-panel` command (command-only, no skill), so it reaches the helpers through spec-panel. The call sits at lines 83-86; line 85 alone is explanatory text.

Acceptance criteria:
- `docs/reference/review-panel-callers.md` exists with the commit, the date, the entry-layer section and a four-row caller table that has columns for chain, condition and verdict authority.
- Each of the four rows states its condition exactly as above (shadow only on UC-1 final Tier 2, workflow default is legacy reflect, quick stays Tier 1, cli-eval is indirect through the command).
- Every `file:line` or section reference in the new text was read from the file on disk while writing it.

## Task 2: Add the other helper routes and the stoprule sibling

Depends on: Task 1

Extend `docs/reference/review-panel-callers.md` with a short section titled so a reader sees the four-row table covers the panel-resolution routes, not every helper reference. List the other review-helper references found in `src/superclaude/skills/sc-implement-protocol/SKILL.md`, `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` and `src/superclaude/agents/rf-qa.md` (re-grep each file for the exact review-helper wording and line before listing it; state in one line that execution `progress.md` is a different thing from the review ledger). Add the stoprule sibling route: `src/superclaude/commands/spec-panel-stoprule.md` and `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` (committed by issue 1035) keep a sealed claim ledger and a script-computed verdict, and are not an adapter to the shared `review-ledger/1` format. Mention in one line that the review-loop wording of spec-panel changed in issue 1048, so readers use integration and not an older copy.

Acceptance criteria:
- The new section names the three implement-related files and the two stoprule files with a verified location in each, and says which routes are not panel-resolution routes.
- The text says the stoprule ledger is separate from `review-ledger/1` and is already tracked in the repository.

## Phase 2: Ledger glossary and retired surfaces

## Task 3: Write the "ledger" glossary

Depends on: Task 2

Add a glossary section to `docs/reference/review-panel-callers.md` with one row per concrete format: the runtime finding ledger (JSON schema `review-ledger/1`, in `src/superclaude/cli/review/ledger.py`, `ledger_cmd.py` and `merge_cmd.py`, states open, resolved_check, resolved, regressed and deferred, plus reviser state and the loop decision), the experiment ground-truth defect catalogue (`.dev/research/346-review-loop-experiments/p17/ledger.json`, known defects scored against final specs), the Recipe Ledger evidence format (`.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/scaffold/ledgerv1.py`, per-item OK, PROBLEM or UNSURE with quote checks, experimental code), and the stoprule sealed claim ledger (`src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, fenced `stoprule-ledger` JSON lines with seals). Each row has a "not interchangeable with" cell. Add a scope note: these are four verified examples, not the historical issue 487 four (Not known yet, the cross-compare is absent from the repository), and other ledgers exist (managed-execution `progress.md`, reflect's deviation ledger, the runtime-surface edge ledger and the reachability ledger), so "four meanings" is not a repository-wide count. Re-read each source file before writing its row; open each reflect diagnostic ledger's source first and cite its path, or leave it out of the note.

Acceptance criteria:
- The glossary has four concrete rows with source paths that exist, plus the scope note naming the unknown historical set and the other ledger kinds.
- The glossary asserts no format mapping, no migration and no claim about the finding-model unification planned later.

## Task 4: Add the retired surfaces and the absent optional modules

Depends on: Task 3

Add two short sections to `docs/reference/review-panel-callers.md`. First, retired surfaces: the cli-portify package, command, skill and main registration removed by PR 629, the roadmap, tasklist and sprint family removed by PR 632, and installed-file retirement introduced by PR 633, with `src/superclaude/cli/install_retired_data.py` as the on-disk evidence (re-read it and list the tasklist and cli-portify command and skill entries it names). State that ordinary tasklist documents produced by workflow remain valid. Second, optional review commands: `lint_cmd` and `estimate_cmd` are named at `src/superclaude/cli/review/__init__.py` lines 24-25, no matching module files exist in `src/superclaude/cli/review/`, and the loader at line 33 skips an absent optional module while re-raising a missing dependency inside an existing one. Say who owns the placeholders is Not known yet, and that RP-2 neither implements nor removes them.

Acceptance criteria:
- The retired-surfaces section names the cli-portify and tasklist surfaces and cites `src/superclaude/cli/install_retired_data.py` after reading it.
- The optional-modules section names `lint_cmd` and `estimate_cmd`, confirms by listing `src/superclaude/cli/review/` that both module files are absent, and explains the skip rule.

## Phase 3: Reference check, G-A checks and scope proof

## Task 5: Re-check every reference in the document against the checkout

Depends on: Task 4

Open `docs/reference/review-panel-callers.md` and, for every cited path, section name and line range, read the target and fix the document text where the target differs. Confirm that each claimed call is a real instruction or registration, not a mention in a test, comment or working note. Confirm that the checkout is still at the commit named in the document with `git rev-parse HEAD origin/integration` and, if `origin/integration` moved, either reread the changed targets or update the commit and date. Check the status of pull requests 951 and 953 (both open when the issue was checked; use `gh pr view <n> --repo IronbellyOrg/IronClaude --json state`) and note a merge in the document only if one happened. Record the checked references and outcomes in `./artifacts/t5-reference-check.md`.

Acceptance criteria:
- `./artifacts/t5-reference-check.md` lists every cited reference with its checked result, and the document has no reference the check marks wrong.
- The commit and date in the document match the commit actually checked.

## Task 6: Run the G-A checks and prove the diff holds only the allowed file

Depends on: Task 5

Run the G-A sequence from the repository root, in this order, writing the combined output to `./artifacts/t6-ga-run.log`: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`, and `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` (must print at least 38). The pytest selection already collects the contract-version test from issue 997. Compare any failure with the merged baseline in `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` (no failures); a failure that is demonstrably unrelated is recorded and escalated, not repaired. Then run `git status --porcelain` and `git diff --stat origin/integration` and save them in `./artifacts/t6-scope.md`, together with a short pull-request evidence paragraph (commit, check results, scope) the owner can paste into the pull request body.

Acceptance criteria:
- `./artifacts/t6-ga-run.log` shows exit 0 for sync-dev, verify-sync and lint, a pytest run with zero failures and zero errors (or each failure listed as unrelated with evidence), and a verdict-function count of at least 38.
- `./artifacts/t6-scope.md` shows `docs/reference/review-panel-callers.md` as the only changed product file; changes under `.dev/` (the task package and issue folder) are the only other paths, and `.claude/` has nothing staged.
