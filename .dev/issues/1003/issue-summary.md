# Summary: #1003 [Review Panel RP-6] Spec-panel prose folds and end-to-end loop test

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1003
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`; one review-loop area, over 4 and up to 16 hours)
- Effort estimate: 8 hours
- spec-route: design — Medium scope with explicit prose, full-loop-test and baseline-gate acceptance criteria.

## What the issue asks for

Finish the Diffgate wording fold into the ordinary spec-panel review loop, then add one test that follows review 1, revision, review 2, a second revision and escalation at review 3 without starting a fourth review. PR #1048 already supplies the command-file fold in both source and plugin copies: changed-hunk review scope, explicit held-count disclosure including zero, and a changed-hunk fix map with declined reasons; the shared prompt file still needs alignment, and the requested end-to-end test is absent. Existing ledger unit tests already drive rounds 1–3 and assert escalation, while the command tests check text only, so preserve and reuse that coverage rather than redo the cap or port stoprule. No tasklist package exists for #1003; this claim starts at stage plan, then implement under the governing approval/launch rules. The owner lifted the previous-step-must-close rule; the open branch-only RP-4 plan (#1067), RP-5 plan (#1068) and RP-3 inventory (#1064) are context, not problems blocking this claim.

Estimate breakdown: 2 hours planning and checking the current caller boundary, 1 hour shared-prompt alignment and focused text checks, 3 hours deterministic full-loop coverage, and 2 hours gate runs and handoff. This is an estimate, not measured work. If the planned “no fourth review” proof needs production edits outside the allowed paths, obtain a scope decision rather than quietly expanding this estimate or changing the review engine.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `origin/integration` at `ef96fe409731e7b41fad154bcd8bc71e208511c8` | Fetched comparison baseline; the Coordinator checkout is older, so this check read git objects rather than its source files. PRs target integration. |
| `src/superclaude/commands/spec-panel.md` | Existing seven-bullet loop: cap at line 262, folded review-surface/held-count contract at 263 and per-hunk fix map at 264. Do not redo #1048. |
| `plugins/superclaude/commands/spec-panel.md` | Matching Review Loop counterpart already updated by #1048. Add to the allowed-files list if further command wording changes; preserve existing unrelated unattended differences. Static mirror checks cover it, but make sync targets do not regenerate it. |
| `src/superclaude/rules/prompts/document_review_loop_prompts.md` | Remaining prose work: explicitly carry the held-count line, bounded changed surface and changed-hunk reasons into the actual review/revise briefs while keeping existing formats and grading. |
| `tests/review/test_review_loop_end_to_end.py` | New requested file. Test existing helper/CLI transitions, third-review escalation and a counted absence of a fourth review at the caller boundary; no live model needed. |
| `tests/skills/test_spec_panel_review_loop.py` | Allowed existing static test, parametrized over source and plugin copies; preserves cap, vocabulary and precedence rules. |
| `tests/skills/test_spec_panel_diffgate_fold.py` | #1048's 16 static cases protect the three folded contracts and unrelated-section survival. Run as a focused regression; it does not prove model behavior or G2. Not an additional edit target without scope approval. |
| `src/superclaude/cli/review/ledger.py`, `merge_cmd.py`; `tests/review/test_review_ledger.py`, `test_review_cli.py` | Read-only implementation/test references. Existing state changes and rounds 1–3 unit coverage provide reuse points. ESCALATE is a decision the caller must obey, not an established blanket CLI refusal of sequential round 4. |
| `docs/reference/review-panel-callers.md` | Merged RP-2 caller map and ledger glossary (#1058), useful when planning the test boundary. |
| `origin/ironbelly/issue-1001:.dev/research/review-panel-unify/rp-4-unification-plan.md` | RP-4 branch-only plan, PR #1067 OPEN. Section 3 rows 9–11: prose-only fold, no shared-stack port. Section 5.1: RP-6 test asserts workflow's documented path via reflect's default, not a new direct panel route. Sections 5.2 and 7.2: deterministic gate and recorded baseline. Plan decisions are not merged implementation or new owner answers. |
| `origin/ironbelly/issue-1002` / PR #1068; `origin/ironbelly/issue-1000` / PR #1064 | RP-5 plan and RP-3 inventory remain open and only on their branches, not on integration. Recheck relevant decisions before implementing, without treating predecessor closure as a requirement. |
| `tests/cli/reflect/test_panel_contract_lint.py` | RP-1's contract-version example test exists after #1055, already included by G-A's reflect test directory. Keep contract 1.9.0 stable fields unchanged. |
| `Makefile`, `.github/workflows/test.yml`, `.gitignore` | G-A uses sync-dev before verify-sync and lint/tests. Sync is source-to-`.claude/`; never stage generated `.claude/`. Gate commands were inspected, not executed by this worker. |
| `.dev/research/spec-panel-variants-877/findings.md` | Port-list rows 9–11 remain at lines 532–534. They specify prose tightening, not copying the archived Diffgate implementation. |

Acceptance still requires the new test, a fresh issue-specific G-A run with its integration SHA, scope evidence, a PR description locating the contracts, and the issue's authorized PR/final-comment process. PR #1048 supplies only the command portion of the first Done-when item, not all of G1 or G2 or the remaining closeout boxes. PRs #953 and #951 remain open. The under-400-changed-lines limit is still an estimate to check during planning; no implementation diff exists yet.

## Analysis

- [Spec-panel codebase analysis](analysis/analyze-spec-panel.md): remaining prompt/test work, existing unit coverage, caller-boundary risk, plugin counterpart and standard analysis limits.
- [Accuracy check](accuracy-check.md): claim-by-claim evidence, merged-PR relevance and remaining Done-when items.

These local links open on GitHub only after the files have been committed and pushed by an authorized actor. This worker did neither.
