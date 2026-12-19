# Variant A: minimal revision of the incumbent template (issue 961, Task 4)

## 1 Changed lines and why

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | The template text below the marker line differs from the incumbent in four hunks, which are three reworded lines and one added line, and no line is removed | [MEASURED] | `diff .github/PULL_REQUEST_TEMPLATE.md <(awk 'f;/^<!-- TEMPLATE/{f=1}' ./artifacts/variants/variant-a-minimal.md)` prints the hunks 5c5, 14c14, 15a16 and 64c65 |
| 1.2 | Reworded, incumbent line 5 (the Summary prompt): `<!-- Briefly explain the purpose of this PR -->` becomes `<!-- One sentence on what this PR changes and why, then what a reviewer should look at first -->` | [MEASURED] | hunk 5c5 of the diff in row 1.1 |
| 1.3 | The reason is a one-sentence scope line and a pointer to what to look at first, so a reviewer is oriented before the diff | [JUDGMENT] | `./artifacts/source-comparison.md:91` and `./artifacts/source-comparison.md:92` |
| 1.4 | Reworded, incumbent line 14 (the Related Issues prompt): `<!-- Include related issue numbers, if any -->` becomes `<!-- Include related issue numbers, if any: Closes #N only when this PR finishes the issue, Refs #N when work remains -->` | [MEASURED] | hunk 14c14 of the diff in row 1.1 |
| 1.5 | The reason is to say when each reference word applies, so unfinished work is not closed by the pre-filled word | [JUDGMENT] | `./artifacts/source-comparison.md:93` and `./artifacts/baseline.md:72` |
| 1.6 | Added, after incumbent line 15, the line `Refs #`, so the new line sits at line 16 of the template text | [MEASURED] | hunk 15a16 of the diff in row 1.1 |
| 1.7 | The reason is a non-closing reference that sits next to the closing one, so the author keeps one and deletes the other without writing new text | [JUDGMENT] | `./artifacts/source-comparison.md:93` |
| 1.8 | Reworded, incumbent line 64 (the Testing Methods prompt): `<!-- How to verify this PR works -->` becomes `<!-- What ran, what did not run and why: write "not run" with the reason, never leave it blank -->` | [MEASURED] | hunk 64c65 of the diff in row 1.1 |
| 1.9 | The reason is that a reviewer sees the unverified part of a change, and the stated reason stops a blank section from passing as verification | [JUDGMENT] | `./artifacts/source-comparison.md:95` and `./artifacts/issue-template-conventions.md:29` |

## 2 What is kept exactly once and what is untouched

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 2.1 | The base-branch phrase appears once in this whole file | [MEASURED] | `grep -c 'rebased on[t]o' ./artifacts/variants/variant-a-minimal.md` printed 1 |
| 2.2 | The launch-contexts checklist line appears once and holds all six of its required words | [MEASURED] | `grep -c '^- \[ \] Launch contexts:' ./artifacts/variants/variant-a-minimal.md` printed 1, and each word was searched in the line that this grep prints |
| 2.3 | The real-host checklist line appears once and holds all four of its required words | [MEASURED] | `grep -c '^- \[ \] Any changed command that reads live Orca or ledger data' ./artifacts/variants/variant-a-minimal.md` printed 1, and each word was searched in the line that this grep prints |
| 2.4 | Every line of the template text that row 1.1 does not name is byte-identical to the incumbent, which includes the workflow line, the ledger line, the second-person-review line and the not applicable and not run cases | [MEASURED] | the diff in row 1.1 prints no other hunk |
| 2.5 | The Generator-Constraint heading check reads the pull request body and not the template, so the template text needs no change for it | [SOURCE] | `.github/workflows/contract3-generator-constraint-lint.yml:43` |
<!-- TEMPLATE TEXT BEGINS BELOW THIS LINE -->
# Pull Request

## Summary

<!-- One sentence on what this PR changes and why, then what a reviewer should look at first -->

## Changes

<!-- List the major changes -->
-

## Related Issues

<!-- Include related issue numbers, if any: Closes #N only when this PR finishes the issue, Refs #N when work remains -->
Closes #
Refs #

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

## Testing Methods

<!-- What ran, what did not run and why: write "not run" with the reason, never leave it blank -->

## Screenshots (if applicable)

<!-- Attach screenshots if there are UI changes -->

## Notes

<!-- What you want to communicate to reviewers, background to technical decisions, etc. -->
