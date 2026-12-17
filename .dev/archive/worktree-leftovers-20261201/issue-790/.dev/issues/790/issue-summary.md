# Summary: #790 [FEATURE] Coordinator C9: Handoff prompt template: fixed nine-section order, Fixes or Refs rule, no secrets, hand-back round block, regression gate

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/790
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex issue; it spans the brief template, the worker contract, closeout and a post-merge audit, so it goes to `/sc:brainstorm` and then `/sc:design`.

## What the issue asks for

Item C9 of coordinator issue #716. The coordinator's worker handoff prompt must come from one template with a fixed, test-pinned order of nine sections. The template must tell the worker to write `Fixes <repo>#<N>` in its PR only when the PR fully delivers the issue and `Refs <repo>#<N>` otherwise, never to print or commit secrets, and to run the repo's regression gate and report the result in `worker_done`. A hand-back round prompt must state the round number, the earlier PR numbers and the remaining items. Closeout must report `already_closed` when GitHub closed the issue at merge, and the post-merge audit must flag a `Fixes` line on a PR whose issue still has items left. Done when golden tests cover part-done (`Refs`), full-scope (`Fixes`), section order, and round 1 versus round 2 prompts.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` | The existing worker brief template; none of the requested lines exist in it yet. |
| `src/superclaude/cli/issue_pipeline/brief.py` | Builds the brief from the template and a validated issue number. |
| `tests/issue_pipeline/test_brief.py` | Existing brief tests; the new golden tests belong next to it. |
| `src/superclaude/core/WORKER-CONTRACT.md` | The worker rules (WC-5 outcomes, brief guard); a test keeps its five fixed lines equal to the template, so edits must stay in step. |
| `src/superclaude/cli/issue_pipeline/complete.py` | Closeout code; where `already_closed` would be reported. |
| Post-merge audit (location not known yet) | The `Fixes` versus remaining-items check has no home in code found so far. |
| Issue #716 and sibling C11 | Parent and related item; build order and owner decisions live there. |
| `.dev/brainstorms/20261120-pr686-unify/` plan files | Local only; the source rows (S03-F20 and others) cannot be read from a pushed checkout. |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
