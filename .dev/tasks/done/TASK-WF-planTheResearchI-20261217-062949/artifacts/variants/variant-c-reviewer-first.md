# Variant C: reviewer-first reordered template (issue 961, Task 6)

## 1 Every difference from the incumbent and why

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | The template text below the marker line has 87 lines against 72 in the incumbent, and 5 incumbent lines are absent from it while 16 lines are new | [MEASURED] | `grep -vxFf <(awk 'f;/^<!-- TEMPLATE/{f=1}' .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md) .github/PULL_REQUEST_TEMPLATE.md` prints the 5 absent lines and the same command with the two files swapped prints the 16 new lines, both run from the repository root |
| 1.2 | The sections are reordered so that the template text opens with Scope in one line, Look at first, Changed areas and Verification, and then holds Related Issues, Changes, the not-available contribution section, the Checklist, Screenshots and Notes in that order | [MEASURED] | `grep -n '^## '` over the template text found with the awk filter of row 1.1 |
| 1.3 | The reason is that the questions a reviewer asks first come first, and the checklist and the not-available section move below them | [JUDGMENT] | `./artifacts/source-comparison.md:91` and `./artifacts/source-comparison.md:92` |
| 1.4 | Dropped, the Summary heading and its comment `<!-- Briefly explain the purpose of this PR -->`, which the new Scope in one line section replaces | [MEASURED] | the absent lines printed by the first command of row 1.1 |
| 1.5 | The reason is that a one-line scope field gives a reviewer one line to read where the open Summary gave a free paragraph | [JUDGMENT] | `./artifacts/source-comparison.md:91` |
| 1.6 | Added, a Look at first section with one comment that asks for the file or area a reviewer should open first and why | [MEASURED] | the new lines printed by the second command of row 1.1 |
| 1.7 | The reason is that the incumbent puts its notes to the reviewer last, so a reviewer learns where to start only after reading the rest | [JUDGMENT] | `./artifacts/source-comparison.md:92` and `./artifacts/baseline.md:29` |
| 1.8 | Added, a Changed areas section with one comment and a table with the columns Area, Files or directories and What changed | [MEASURED] | the new lines printed by the second command of row 1.1 |
| 1.9 | The reason is a map by area, where an area is the first folder of a path, so a reviewer sees the reach of the change before the diff | [JUDGMENT] | `src/superclaude/core/ISSUE-TIERS.md:19` and `./artifacts/source-comparison.md:97` |
| 1.10 | Added, a Verification section with one comment and a table with the columns Check, Result, Label and Evidence or reason, where the comment names the results ran, not run and not applicable, the labels VERIFIED, INFERRED and UNVERIFIED, and the phrase not known | [MEASURED] | the new lines printed by the second command of row 1.1 |
| 1.11 | The reason is that every row needs evidence or a reason, the labels apply only to verification claims as the conventions note advises, and the explicit-unknown wording is the one the internal forms already use | [JUDGMENT] | `./artifacts/issue-template-conventions.md:29`, `./artifacts/issue-template-conventions.md:37` and `./artifacts/source-comparison.md:96` |
| 1.12 | Dropped, the Testing Methods heading and its comment `<!-- How to verify this PR works -->`, which the Verification section at the top replaces | [MEASURED] | the absent lines printed by the first command of row 1.1 |
| 1.13 | The reason is that the verification claims then sit in one block instead of two | [JUDGMENT] | row 1.10 |
| 1.14 | Reworded, the Related Issues comment `<!-- Include related issue numbers, if any -->`, which now says when `Closes #N` and `Refs #N` apply, and added the line `Refs #` after `Closes #` | [MEASURED] | the absent and new lines printed by the two commands of row 1.1 |
| 1.15 | The reason is a non-closing reference next to the closing one, so unfinished work is not closed by the pre-filled word | [JUDGMENT] | `./artifacts/source-comparison.md:93` and `./artifacts/baseline.md:72` |
| 1.16 | Every other line of the incumbent is present in the template text, including the Changes section, the not-available contribution section, the Checklist with its four groups and 19 checkbox lines, Screenshots and Notes | [MEASURED] | the first command of row 1.1 prints no other absent line |

## 2 Distinct from the minimal variant

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 2.1 | Variant A rewords three prompts and adds one line and keeps the incumbent order, and this variant reorders six sections and drops two headings | [MEASURED] | `./artifacts/variants/variant-a-minimal.md:7` and rows 1.1 and 1.2 |
| 2.2 | No checklist group is dropped, and the template text holds the same four group headings and 19 checkbox lines as the incumbent | [MEASURED] | `grep -c '^### \(Git Workflow\|Code Quality\|Security\|Documentation\)$'` printed 4 and `grep -cE '^- \[ \]'` printed 19, both over the template text |

## 3 What is kept exactly once

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 3.1 | The base-branch phrase appears once in this whole file | [MEASURED] | `grep -c 'rebased on[t]o' ./artifacts/variants/variant-c-reviewer-first.md` printed 1 |
| 3.2 | The launch-contexts checklist line appears once and holds all six of its required words | [MEASURED] | `grep -c '^- \[ \] Launch context[s]:' ./artifacts/variants/variant-c-reviewer-first.md` printed 1, and each word was searched in the line that this grep prints |
| 3.3 | The real-host checklist line appears once and holds all four of its required words | [MEASURED] | `grep -c '^- \[ \] Any changed command that reads live Orca or ledger dat[a]' ./artifacts/variants/variant-c-reviewer-first.md` printed 1, and each word was searched in the line that this grep prints |
| 3.4 | The workflow line, the ledger line, the second-person-review line and the not applicable and not run cases are kept, because row 1.16 shows no checklist line absent | [MEASURED] | the first command of row 1.1 |
| 3.5 | The Generator-Constraint heading check reads the pull request body and not the template, so the template text needs no change for it | [SOURCE] | `.github/workflows/contract3-generator-constraint-lint.yml:43` |

## 4 How an automated author could fill the top fields

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 4.1 | The automated path passes a body it has written itself with `--body` and has no template-loading step | [SOURCE] | `./artifacts/baseline.md:40` and `./artifacts/baseline.md:42` |
| 4.2 | An automated author could write Scope in one line from the branch name and the subject lines of the commit list it already holds, as a description only and not a formatter | [JUDGMENT] | row 4.1 |
| 4.3 | It could fill Changed areas by grouping the changed file paths of its diff by first folder | [JUDGMENT] | row 4.1 |
| 4.4 | It could fill Verification from the test commands it ran and their output, label a row VERIFIED only for what it observed, and write not run with a reason for what it did not run | [JUDGMENT] | row 4.1 |
| 4.5 | It could write a closing word in Related Issues only when the work finished the issue and a Refs line otherwise | [JUDGMENT] | `./artifacts/source-comparison.md:93` |
| 4.6 | The Look at first field cannot be derived from facts the author already holds, so a person or the author's own judgment writes it | [JUDGMENT] | row 1.6 |
| 4.7 | Issue 956 is the separate formatter report, so any formatter change belongs to issue 956 and this variant ships none | [SOURCE] | `./artifacts/baseline.md:59` |

## 5 What is not known

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 5.1 | Whether reviewers find this order easier to read than the incumbent order is not known | [NOT KNOWN] | no reviewer has read a rendering yet, and Task 9 measures only the three samples |
<!-- TEMPLATE TEXT BEGINS BELOW THIS LINE -->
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
