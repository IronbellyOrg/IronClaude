# Pull Request

## Scope in one line

<!-- What this PR changes and why, in one line -->

## Look at first

<!-- The file or area a reviewer should open first, and why -->

## Changed areas

<!-- One row per area, meaning the first folder of a path, with the files or directories touched -->
| Area | Files or directories | What changed |
|---|---|---|
| | | |

## Verification

<!-- One row per check. Result is `ran`, `not run` or `not applicable`. A ran row needs evidence, and a not run or not applicable row needs a reason. Label each claim VERIFIED, INFERRED or UNVERIFIED, and write "not known: <what was checked>" for what you could not find out. -->
| Check | Result | Label | Evidence or reason |
|---|---|---|---|
| | | | |

## How this meets the acceptance criteria

<!-- One row per item of the issue's acceptance criteria or done-when list, quoted as the issue writes it (keep its ID, such as REQ-1436001, if it has one). Met is `yes`, `partly` or `no`. Where shown names the Verification row, file or commit that shows it, or gives the reason when Met is not `yes`; a `partly` or `no` row means the Related Issues section below uses Refs #N, not Closes #N. When the issue has no such list, write one line: not applicable: <why>. Do not paste review results or CI check status here; reviewers read those live on GitHub. -->
| Criterion | Met | Where shown, or why not |
|---|---|---|
| | | |

## Related Issues

<!-- Include related issue numbers, if any: Closes #N only when this PR finishes the issue, Refs #N when work remains -->
Closes #
Refs #

## Changes

<!-- List the major changes -->
-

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

<!-- Attach screenshots if there are UI changes -->

## Notes

<!-- What you want to communicate to reviewers, background to technical decisions, etc. -->
