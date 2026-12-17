# Draft notes

## New material

- VERIFIED: both the config dataclass and loader default to false, feed the policy, and control the warning (`src/superclaude/cli/issue_watch/cycle.py:133`, `:326`, `:675`, `:711`; `git grep origin/integration`).
- VERIFIED: the exclusion check precedes launch-role evaluation and trigger ordering is checked (`src/superclaude/cli/issue_watch/predicates.py:284`, `:291`, `:396`; `git show origin/integration`). The same verdict also authorizes Implement re-arming (`predicates.py`, `implement_mover`; `git show origin/integration`).
- VERIFIED: launch-account status is printed by `src/superclaude/cli/issue_pipeline/claim_status.py:111` and `src/superclaude/cli/issue_pipeline/cli.py:800` (`git grep origin/integration`).
- VERIFIED: additional documentation of the opt-in appears at `docs/designs/issue-watcher-setup.md:201`, `:255`, and `:1021`; relevant tests appear in `tests/issue_watch/test_cycle.py:1128`, `:1202`, `:1483`, `tests/issue_watch/test_cli.py:597`, and `tests/issue_pipeline/test_membership_parity.py:95` (`git grep origin/integration`).
- Related-issue states and reasons and #753 overlap come from the supplied `related-issues.md` and `scout.md`.
- Assumption: integration is the intended feature PR base (project CLAUDE.md workflow).
- Assumption: the proposed change fits within 250 changed lines; listed allowed files and stop conditions bound the proposed plan (codebase pass).
- Assumption: explicit false remains an opt-out, preserving the existing configurable override (`cycle.py:326`; `git grep origin/integration`).
- Assumption: regression cases should include non-role holders, explicit false, shared Implement re-arm behavior and focused and full regression gates (codebase pass and `predicates.py`, `implement_mover`).
- Assumption: Medium priority applies because this is a planned feature with a documented workaround (`refs/create.md` priority rules; description).
- Assumption: reverting the change or explicitly setting the key false is the rollback (`cycle.py:326`; `git grep origin/integration`).
- Codegraph CLI reported a fresh index at 2026-12-13T01:02:28Z; lookup MCP tools and Auggie were unavailable, so the pass used `git grep` and `git show` against origin/integration.

## Contradictions

- None
