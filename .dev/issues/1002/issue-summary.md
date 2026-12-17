# Summary: #1002 [Review Panel RP-5] One shared finding model in code

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1002
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex always goes to brainstorm and then hands off to `/sc:design`; the work crosses the finding parser, the ledger, the citation check and stoprule, and RP-4's plan (still on a branch) changes its scope.

## What the issue asks for

Make the review kernel hold one shared finding model, as the owner chose in card D1 (D1-a: `findings-v1` plus `review-ledger/1` shared, `findings-v2` as reflect's extension). In code this means: add a digest field and a status map to the ledger so a stoprule report round-trips into `review-ledger/1` (with a named refusal when it cannot); move the citation check out of `verify_cmd._check` into one shared function that core findings use (G4); and write one grading statement that places each of the 4 rule differences between v1 and v2, with one test each (G5). Reflect code and contract stay untouched. The body is out of date: RP-4's plan (PR 1067, unmerged) names the fixture, narrows the rules and adds tests and a test edit the body does not list.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/ledger.py | `SCHEMA = "review-ledger/1"`; `merge_round` parses reports through `findings.parse_block`; gets the digest field and the status map |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/findings.py | v1 parser; `_check_finding` requires `anchor` and has no `citations`; certain edit for G4 and G5 |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/findings_v2.py | v2 parser; imports v1's private helpers; holds the rules G5 places |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/verify_cmd.py | `_check` (lines 42-73) to lift into the shared citation check; output of `verify-citations` must not change |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/ledger_cmd.py | CLI path only if the mapping needs one |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py | 2,050 lines, committed by PR 1035; RP-5 reads it for the refusal cases and the status values |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/fixtures/stoprule/ctl-r1/ | fixture RP-4 names (8 claims, all `prior: null`) |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_stoprule_script.py | `scaffold_review2_report` at line 1901 wraps the fixture |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/review/ | existing tests to extend; `test_review_stoprule_roundtrip.py` is new |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/review/test_review_default_template.py | line 41 asserts `== "wonsol"`; RP-4 (D5-A) has RP-5 relax it; not in the allowed files |
| origin/ironbelly/issue-1001 `.dev/research/review-panel-unify/rp-4-unification-plan.md` | RP-4 plan (PR 1067 open): sections 3, 6.4, 6.5 and Convergence C1 to C3 |
| #992, #1041, #1043 | parent with the settled row S9; #1041 reuses the shared check; #1043 merges the parsers afterwards |

## Analysis

- /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1002/analysis/analyze-review-kernel.md
- Accuracy check: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1002/accuracy-check.md
