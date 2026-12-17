# /sc:analyze — spec-panel review loop (issue #1003)

Codegraph: index_state=fresh, checked_at=2026-12-02T08:07:29Z; degraded: graph:unlisted

Access: cli. Worktree root: `/home/coder/workspaces/worktrees/IronClaude/Coordinator`. The guarded CLI status reported an up-to-date index and version 1.6.2; MCP lookup tools and Augment/auggie are unavailable in this session. Per the analyze command, CLI-only access stays on the file/search inspection floor. That graph describes the older checkout, not the requested integration revision, so conclusions below use fetched git objects (`git show`, `git grep`, `git ls-tree`) rather than graph lookups. No source files, tests or configuration were changed. Standard analysis, no depth override.

## Scope and discovery

Baseline: `origin/integration` = `ef96fe409731e7b41fad154bcd8bc71e208511c8`, fetched before inspection. Reviewed the source spec-panel command, its plugin Review Loop counterpart, shared document-loop prompts, existing static loop/fold tests, ledger implementation, merge CLI, ledger tests, CLI-test patterns, Makefile sync targets and acceptance-gate inputs. Also read the original port-list rows and RP-4's branch-only decision record.

This is one review-loop subsystem: a prose contract, the briefs that carry it to reviewers/revisers, and tests of the existing review helpers. It does not require a new review engine, findings schema, stoprule port, model policy or reflect cutover.

## Severity-rated findings

### Medium — shared prompts do not explicitly carry all the folded command contracts

PR #1048 already delivers the source and plugin command fold: source Review Loop bullets 5 and 6 specify the changed surface, explicit held count including 0, per-applied-id changed-hunk reason and declined-id reason. Its static test checks both command copies.

The shared prompt file still has the older re-review brief and per-id fix-map reason. It does not explicitly require the held-count coverage line or say the applied reason must name the changed hunk. This matters because these are the prompts supplied to the agents, and the issue explicitly requires both source files to contain the fold. The command's hard gate requires reading these prompts before re-review or accepting a brief; therefore align the briefs rather than assume command-only text completes G1.

Recommendation: minimally tighten RE-REVIEW and REVISE / Fix map wording using the existing `findings-v1` and `fixmap-v1` formats. Preserve consequence grading, the prior-blocker checks, exact-input role checks and the review cap. Do not add fields or copy the archived Diffgate script. If command wording need not change, leave it and its plugin counterpart alone.

### Medium — missing caller/CLI-level full-loop acceptance test, despite substantial unit coverage

`tests/review/test_review_loop_end_to_end.py` does not exist on integration. The existing ledger test `test_verdict_and_decision_at_rounds_1_to_3` already executes merge 1, revision, merge 2, revision and merge 3, asserting REVISE / REVISE / ESCALATE. Another test checks escalation rendering. These tests are useful foundations, not evidence that a caller starts no fourth reviewer. The command tests explicitly identify themselves as STATIC.

Recommendation: add one deterministic test using the existing CLI test patterns and temporary documents/reports. Exercise the supported merge/revision flow, assert persistent round state and blocking ids, the rendered third-review escalation and absence of a third revision brief, then assert the caller stops scheduling reviews at ESCALATE. Count review invocations; asserting only the final decision does not prove “no review 4.” Keep actual model calls out of this deterministic gate.

Important boundary: `merge_cmd.command` accepts a positive round number, and `ledger.merge_round` checks sequential numbering, while `_decision` returns ESCALATE at the cap. Those inspected paths are not a hard prohibition on a caller submitting a sequential round 4. Do not invent a CLI refusal assertion or broaden RP-6 into an engine rewrite. Plan the no-fourth-review assertion at the caller/loop-driver boundary. If satisfying the approved meaning requires production code outside the allowed files, record the evidence and ask for a scope decision before editing it.

### Low — permitted file list omits the plugin command counterpart

Both existing spec-panel static tests cover source and plugin copies. Include `plugins/superclaude/commands/spec-panel.md` in the scope if further command Review Loop edits are necessary. Do not demand whole-file byte identity: #1048 records existing unattended-mode differences and pins their preservation.

`make sync-dev` and `make verify-sync` concern `src/superclaude/` versus `.claude/`, not plugin regeneration. Thus adding the plugin path is about matching the reviewed command section and mirrored-text tests, not a claim that make updates it. Never stage generated `.claude/` copies.

### Low — pickup facts and acceptance references have aged

The cap is now source command line 262 (261 is Verdict). Stoprule is committed by #1035, not installed-only. RP-1's contract-version example test exists after #1055 and is already collected by the G-A reflect directory. Both #953 and #951 remain open. The issue's base SHA is historical; use the fetched/tested SHA in new evidence.

The old stop-on-open-predecessor instruction has been lifted by the owner. No #1003 tasklist package exists, so plan then implement is the intended route, not a missing-artifact problem.

## Architecture and dependency constraints

RP-4's record was read from `origin/ironbelly/issue-1001:.dev/research/review-panel-unify/rp-4-unification-plan.md` (PR #1067, OPEN), not from integration:

- Section 3, rows 9–11: computed re-review surface folds only the Diffgate prose portion; held-count disclosure and per-hunk map are prose, not shared-stack code ports. The same section acknowledges #1048.
- Section 5.1: workflow reaches review through reflect's default engine. RP-6's end-to-end test must assert that documented route, not invent a direct workflow panel path. Reflect remains legacy by default until RP-10's separate gate/decision.
- Section 5.2: deterministic G-A plus this child's tests gate the code work. Quality evals are not RP-6's merge gate.
- Section 7.2: branch evidence records G-A on this integration SHA (1326 passed, 1 skipped; verdict definition count 38), including RP-1's test. This was not rerun by this worker.

RP-5's plan (#1068) and RP-3's inventory (#1064) also remain open and branch-only on `origin/ironbelly/issue-1002` and `origin/ironbelly/issue-1000`. Their state does not block planning under the owner's lifted ordering rule. Treat RP-4 directions as identified plan decisions, not merged behavior or new owner answers. Recheck branch plans and integration before implementation because their contents can change.

## Code quality metrics and validation limits

- Existing Review Loop: seven ordered single-line bullets in both command copies, checked by static tests.
- Cap: three reviews, two revisions; no cap change proposed.
- #1048: adds 16 static cases, not a model-obedience or full-loop proof.
- New end-to-end target: absent at baseline.
- Implementation size and measured coverage: Not known yet. Under 400 changed lines remains an estimate to validate in planning.
- Security: no new security-sensitive flow or migration is proposed. No dynamic security audit was performed.
- Performance: no runtime performance change is indicated by the remaining prose/test scope; no performance measurements were run.
- Tests, lint and sync: not executed by this read-only worker. The old checkout cannot validate fetched integration by running its working-tree tests.

## Recommendations and improvement roadmap

1. Plan the residue, explicitly crediting #1048: shared-prompt alignment, a deterministic end-to-end test and focused regressions. Record how the test's workflow-path assertion follows RP-4 section 5.1 and how its invocation counter proves no fourth review. Resolve any real need for out-of-scope production changes before implementation.
2. Preserve the existing source/plugin command fold and schema semantics. Use per-hunk reasons within `fixmap-v1`; no new format, ledger type or review runner is required by G1.
3. Validate the new file with `uv run pytest tests/review/test_review_loop_end_to_end.py -q`, and add the existing `tests/skills/test_spec_panel_diffgate_fold.py` to focused regression coverage because the issue's G-A command does not name it.
4. Run the issue's G-A sequence in an up-to-date implementation worktree: `make sync-dev`, `make verify-sync`, `make lint`, then `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`. Confirm the verdict-function count remains at least 38. RP-1's contract-version example test is included in that suite already. Compare any failure to the RP-1 baseline; record the actual tested integration SHA and no-new-failures conclusion rather than silently accepting failures.
5. Keep the scoped diff and PR description evidence required by the issue, followed by its owner-authorized PR and final-comment process. This analysis posts nothing and grants no approval.
