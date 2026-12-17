Rendering of sample small with variant variant-c (version: ./artifacts/variants/variant-c-reviewer-first.md, file sha256 starting 481e59d956e7; facts from ./artifacts/samples/small-facts.md; body fetched 2026-12-17T07:36:51Z [fact 1.2], last updated 2026-12-16T04:59:32Z [fact 1.2], head commit 88b1146bf4aa73b6b6aa27215729cc4889e48bb2 [fact 1.3])

---

# Pull Request

## Scope in one line

The body says integration has been red since pull request 1407 moved the shipped Ponytail pin to v5.4.0 without updating the tests and docs that still named v5.3.3 [fact 2.1]

## Look at first

not known

## Changed areas

| Area | Files or directories | What changed |
|---|---|---|
| tests [fact 3.1] | 1 file, tests/cli/test_install_user_setup.py [fact 3.1] | 2 additions and 2 deletions [fact 3.1] |
| docs [fact 3.2] | 1 file, docs/getting-started/installation.md [fact 3.2] | 3 additions and 3 deletions [fact 3.2] |

## Verification

| Check | Result | Label | Evidence or reason |
|---|---|---|---|
| The body says the documented Ponytail behaviour was rechecked against upstream v5.4.0 and still holds [fact 4.1] | ran | INFERRED | [fact 4.1] |
| The body says both tags resolve to the commits it names [fact 4.2] | ran | INFERRED | [fact 4.2] |
| The body says tests/cli/test_install_user_setup.py gave 68 passed, ruff check and ruff format check were clean and make lint passes [fact 4.3] | ran | INFERRED | [fact 4.3] |
| The body says make verify-sync reports drift in the fresh worktree because its gitignored copy was never populated, and that this change touches no synced files [fact 4.4] | ran | INFERRED | [fact 4.4] |
| The body says the change edits one test file and one docs page and no gate or validator file [fact 4.5] | not known | not known | [fact 4.5] |
| Nothing is marked not run in the body, and the verify-sync check is reported with drift [fact 4.6] | not known | not known | [fact 4.6] |

## Related Issues

Refs #1407 [fact 5.3]
The body names pull request 1407 as the cause and links no issue [fact 5.1]
The pull request has no closing issue reference [fact 5.2]
Pull request 1407 is a merged pull request titled chore(deps): update dependency dietrichgebert/ponytail to v5.4.0, merged at 2026-12-15T23:52:28Z, and it is not an issue to finish [fact 5.3]
No issue is linked, so a closing keyword is not supported by this fact sheet and a reference to pull request 1407 is the only link allowed [fact 5.4]

## Changes

- The area tests has 1 file, tests/cli/test_install_user_setup.py, with 2 additions and 2 deletions [fact 3.1]
- The area docs has 1 file, docs/getting-started/installation.md, with 3 additions and 3 deletions [fact 3.2]

## Skill, command or agent changes (not available yet)

New team members file an issue instead of opening a pull request that changes a skill, command or agent (see HOW-WE-WORK, section 4). The list shows what such a pull request will need once contribution opens; none of it can be met today.

Not applicable: this PR does not change a skill, command or agent. [fact 3.1] [fact 3.2] [fact 4.5]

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

- [ ] Changes are limited to a single purpose (not a large PR, guideline: ~200 lines of difference).
- [ ] Follows existing code conventions and patterns.
- [ ] Add appropriate tests for new features/fixes.
- [ ] Lint/Format/Typecheck all pass.
- [ ] Ledger: .dev/tasks/<pkg>/... (every task QA passed), or not applicable.
- [ ] Launch contexts: each LC- row of the design has a result (`works`, `not run` with an issue #N, or `not applicable`) and evidence in this PR description.
- [ ] Any changed command that reads live Orca or ledger data was run once read-only against the real host, output pasted, or not applicable.
- [ ] CI/CD pipeline successful (green status).
- [ ] One approving review requested from a second person (the author cannot approve; the code owner reviews a change to `.github/issue-watch-approvers/` or `.github/CODEOWNERS`).

### Security

- [ ] Secrets and authentication information not committed.
- [ ] Necessary files excluded with `.gitignore`.
- [ ] No breaking changes, or if there are, commit with `!` and include in MIGRATION.md.

### Documentation

- [ ] Update documentation as needed (README, CLAUDE.md, docs/, etc.).
- [ ] Add comments to complex logic.
- [ ] Properly document API changes.

## Screenshots (if applicable)

not known

## Notes

The body says two tests in tests/cli/test_install_user_setup.py fail on integration itself, which are test_defaults_ship_ponytail_pinned and test_plugins_keep_ponytail_at_its_pin [fact 2.2]

The body says the change updates the expected pin constants in the test file and the version text in the installation page, and leaves the v5.3.2 constants of the two upgrade tests [fact 2.3]

Not known: Whether an issue tracked the red integration is not known from the pull request [fact 6.1]

Not known: How the body of pull request 1408 was created is not known [fact 6.2]

Not known: The commit list of the pull request was not fetched, so a rendering has no commit subjects [fact 6.3]
