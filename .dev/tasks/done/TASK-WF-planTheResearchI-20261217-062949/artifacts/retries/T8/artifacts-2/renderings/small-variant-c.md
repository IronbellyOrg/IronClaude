Rendering of sample small (pull request 1408, body fetched 2026-12-17T07:36:51Z (last updated 2026-12-16T04:59:32Z), head commit 88b1146bf4aa73b6b6aa27215729cc4889e48bb2, facts from ./artifacts/samples/small-facts.md) with variant variant-c (./artifacts/variants/variant-c-reviewer-first.md, file sha256 starting 481e59d956e7).

---

# Pull Request

## Scope in one line

Move the Ponytail pin expectations in the tests and the installation page to v5.4.0.

## Look at first

Start with tests/cli/test_install_user_setup.py (2 additions, 2 deletions), then docs/getting-started/installation.md (3 additions, 3 deletions).

## Changed areas

| Area | Files or directories | What changed |
|---|---|---|
| tests | tests/cli/test_install_user_setup.py | the expected pin constants now name v5.4.0 |
| docs | docs/getting-started/installation.md | the version text now states v5.4.0 |

## Verification

| Check | Result | Label | Evidence or reason |
|---|---|---|---|
| tests/cli/test_install_user_setup.py | ran | VERIFIED | 68 passed |
| ruff check, ruff format --check and make lint | ran | VERIFIED | clean, and make lint passes |
| documented Ponytail behaviour rechecked against upstream v5.4.0 | ran | INFERRED | the body says it still holds; no output in the fact sheet |
| both tags resolve to the commits named | ran | INFERRED | stated in the body |
| make verify-sync | ran | VERIFIED | reports drift in the fresh worktree because its gitignored copy was never populated; the change touches no synced files |

## Related Issues

Refs #1407 (the merged pull request that moved the pin)

## Changes

- tests/cli/test_install_user_setup.py: the expected pin constants now name v5.4.0
- docs/getting-started/installation.md: the version text now states v5.4.0
- The v5.3.2 constants of the two upgrade tests stay

## Skill, command or agent changes (not available yet)

New team members file an issue instead of opening a pull request that changes a skill, command or agent (see HOW-WE-WORK, section 4). The list shows what such a pull request will need once contribution opens; none of it can be met today.

Not applicable: this PR does not change a skill, command or agent.

- Linked proposal issue.
- Before-and-after evidence that the change adds value, not bloat.
- Known callers listed and rechecked, or "not known".
- Reviewer approval, given before the evaluation.
- CI evaluation passed at the ROI threshold: not available yet (metric, threshold and approving role not set).

## Checklist

### Git Workflow

- [ ] Opened with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude` (fallback: `gh pr create --repo IronbellyOrg/IronClaude`).
- [ ] For collaborators: Used a topic branch (not directly committed to main).
- [ ] Branch rebased onto `origin/integration` (no conflicts).
- [ ] Commit messages conform to Conventional Commits (`feat:`, `fix:`, `docs:`, etc.).

### Code Quality

- [x] Changes are limited to a single purpose (not a large PR, guideline: ~200 lines of difference). (10 lines of difference in 2 files, all moving the pin expectations to v5.4.0)
- [ ] Follows existing code conventions and patterns.
- [ ] Add appropriate tests for new features/fixes. (existing test expectations are updated)
- [ ] Lint/Format/Typecheck all pass. (ruff check and format check clean and make lint passes; typecheck not known)
- [ ] Ledger: .dev/tasks/<pkg>/... (every task QA passed), or not applicable.
- [ ] Launch contexts: each LC- row of the design has a result (`works`, `not run` with an issue #N, or `not applicable`) and evidence in this PR description. Not known: the fact sheet names no LC- row.
- [ ] Any changed command that reads live Orca or ledger data was run once read-only against the real host, output pasted, or not applicable. Not known: the fact sheet records no read-only run against the real host.
- [ ] CI/CD pipeline successful (green status).
- [ ] One approving review requested from a second person (the author cannot approve; the code owner reviews a change to `.github/issue-watch-approvers/` or `.github/CODEOWNERS`).

### Security

- [ ] Secrets and authentication information not committed.
- [ ] Necessary files excluded with `.gitignore`.
- [ ] No breaking changes, or if there are, commit with `!` and include in MIGRATION.md.

### Documentation

- [x] Update documentation as needed (README, CLAUDE.md, docs/, etc.). (docs/getting-started/installation.md is updated)
- [ ] Add comments to complex logic.
- [ ] Properly document API changes.

## Screenshots (if applicable)

Not applicable: the changed areas are one test file and one docs page.

## Notes

Not known: whether an issue tracked the red integration.

Not known: how this body was created.

Not known: the commit list of the pull request was not fetched.
