# Summary: #753 issue-watch: always accept maintainers and admins as approvers

Handled by issue-worker-t1 (tier 1).

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/753
- Type: bug
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 20 hours
- spec-route: brainstorm — Complex issue, a security-sensitive authorization change across the watcher and issue-pipeline readers, with three open owner decisions (launch account, order against issue 900, live read or scheduled refresh).

## What the issue asks for

The owner's rule is that every maintainer and admin of the repository can always approve issues for the issue watcher. Today the approvers list is a local file written once from fixed logins and `permission=maintain` collaborators (first 100 ids), the launch account is removed from it, and the approval check never looks at the actor's current repository permission. The fix must accept maintain or admin holders with no hand edit, drop demoted people within one watcher cycle, treat a failed or incomplete GitHub read as no approval, keep `approval_excluded_ids` as an overriding denial, and keep the watcher check, the Implement re-arm mover check and the plan-approval route in `issue_pipeline` on one membership rule. The accuracy check found the text current; nothing has been built.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_watch/generate.py` | Writes the approvers file once (line 123 maintain-only, ids only, first 100; line 214 never refreshed; lines 243-245 drop the launch account) |
| `src/superclaude/cli/issue_watch/predicates.py` | `approval_of` (pure, id-in-list check) and `implement_mover_check` (line 382, takes approvers only) |
| `src/superclaude/cli/issue_watch/cycle.py` | `load_config`, `validate_approvers` (line 323), `approval_excluded_ids`; revalidation at about line 1086 uses `self.approvers` |
| `src/superclaude/cli/issue_watch/cli.py`, `first_run.py` | `approver_is_launch_account` warnings (cli.py 238-247, first_run.py 243-245) that may change meaning |
| `src/superclaude/cli/issue_pipeline/cli.py`, `stage_predicates.py`, `claim_status.py` | Second reader of the list (cli.py 523 and 750); plan-approval authority must not widen silently |
| `tests/issue_watch/` | Existing generator and predicate tests; no promotion or demotion tests exist |
| Issue 900 (open) | Moves the list to a protected file; whichever lands first, the other follows the new store |
| Issue 722, R19 and R33, `docs/designs/issue-watcher-setup.md:772` | Shared owner and AI login; rulings on the launch account |
| Note | The Coordinator checkout is 466 commits behind `origin/integration`; read or branch from `origin/integration` |

## Analysis

None: the accuracy check found the issue current, so no analysis ran. Accuracy check: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/753/accuracy-check.md`.

Effort basis: about 4 hours for role evidence (admin and maintain, paginated, bounded, failure counts as no approval), 4 for wiring it into the watcher check, the re-arm mover check and the `issue_pipeline` route, 2 for generator and warning changes, 6 for tests, 4 for design and owner decisions.
