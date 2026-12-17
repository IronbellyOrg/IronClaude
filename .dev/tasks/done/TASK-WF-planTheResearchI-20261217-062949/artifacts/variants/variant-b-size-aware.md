# Variant B: size-aware template (issue 961, Task 5)

## 1 Every difference from the incumbent and why

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | The template text below the marker line differs from the incumbent in five hunks, which add 35 lines and reword 3 lines, and no incumbent line is removed apart from those 3 reworded lines | [MEASURED] | `diff .github/PULL_REQUEST_TEMPLATE.md <(awk 'f;/^<!-- TEMPLATE/{f=1}' .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-b-size-aware.md)` run from the repository root prints the hunks 2a3,9 and 5c12 and 14c21 and 15a23,47 and 64c96 |
| 1.2 | Added, between the title and the Summary section, a Size path section of 7 lines made of a heading, one comment that holds the size rule, and two box lines | [MEASURED] | hunk 2a3,9 of the diff in row 1.1 |
| 1.3 | The reason is that one line count lets the author pick a short or a long path, and the rule is written next to the choice | [JUDGMENT] | `./artifacts/issue-template-conventions.md:56` and `./artifacts/issue-template-conventions.md:77` |
| 1.4 | Reworded, incumbent line 5 (the Summary prompt): `<!-- Briefly explain the purpose of this PR -->` becomes `<!-- One sentence on what this PR changes and why, then what a reviewer should look at first -->` | [MEASURED] | hunk 5c12 of the diff in row 1.1 |
| 1.5 | The reason is a one-sentence scope line and a pointer to what to look at first, which serve both paths | [JUDGMENT] | `./artifacts/source-comparison.md:91` and `./artifacts/source-comparison.md:92` |
| 1.6 | Reworded, incumbent line 14 (the Related Issues prompt): `<!-- Include related issue numbers, if any -->` becomes `<!-- Include related issue numbers, if any: Closes #N only when this PR finishes the issue, Refs #N when work remains -->` | [MEASURED] | hunk 14c21 of the diff in row 1.1 |
| 1.7 | The reason is to say when each reference word applies, so unfinished work is not closed by the pre-filled word | [JUDGMENT] | `./artifacts/source-comparison.md:93` and `./artifacts/baseline.md:72` |
| 1.8 | Added, after incumbent line 15, the line `Refs #` and then a 24-line section headed Expanded path only with four subsections, which are Change map by area, Risk, Rollout or rollback and Verification matrix | [MEASURED] | hunk 15a23,47 of the diff in row 1.1 |
| 1.9 | The reason for the `Refs #` line is a non-closing reference next to the closing one, so the author keeps one and deletes the other | [JUDGMENT] | `./artifacts/source-comparison.md:93` |
| 1.10 | The reason for the four subsections is that a large change needs a map by area, a stated risk with explicit unknowns, a way back and a matrix that shows what was not run, which the small path leaves out | [JUDGMENT] | `./artifacts/source-comparison.md:94`, `./artifacts/source-comparison.md:95`, `./artifacts/source-comparison.md:96` and `./artifacts/source-comparison.md:97` |
| 1.11 | Reworded, incumbent line 64 (the Testing Methods prompt): `<!-- How to verify this PR works -->` becomes `<!-- What ran, what did not run and why: write "not run" with the reason, never leave it blank -->` | [MEASURED] | hunk 64c96 of the diff in row 1.1 |
| 1.12 | The reason is that a reviewer sees the unverified part of a change on both paths | [JUDGMENT] | `./artifacts/source-comparison.md:95` and `./artifacts/issue-template-conventions.md:29` |

## 2 The size rule

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 2.1 | The size rule is written once, in the comment of the Size path section, and that comment labels it a proposal and not a shipped selector | [MEASURED] | `grep -c 'Size rule (a proposal'` over the template text, found with the awk filter of row 1.1, printed 1 and `grep -c 'Size rule'` printed 1 |
| 2.2 | The rule takes the figure of about 200 lines of difference from the incumbent guideline | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:40` |
| 2.3 | The Size path section names the sections of each path, the small path with five sections and the expanded path with the same five plus four more | [MEASURED] | the two box lines of the Size path section, found by `grep -n 'Small path (\|Expanded path ('` over the template text |
| 2.4 | The comment says the author picks the path with the count in hand and sets the threshold between the paths at 180 lines | [MEASURED] | `grep -c 'The author picks the path with the count in hand'` and `grep -c 'Fewer than 180 lines: small path'` over the template text each printed 1 |
| 2.5 | The threshold of 180 puts a pull request that sits near the guideline on the longer path, because asking too little of a borderline change costs a reviewer more than asking too much | [JUDGMENT] | row 2.4 |
| 2.6 | The figures 180 and 200 are not validated against any set of pull requests | [NOT KNOWN] | no search or fetch was run to validate them; Task 9 measures only the three samples |

## 3 What is kept exactly once and what is untouched

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 3.1 | The base-branch phrase appears once in this whole file | [MEASURED] | `grep -c 'rebased on[t]o' ./artifacts/variants/variant-b-size-aware.md` printed 1 |
| 3.2 | The launch-contexts checklist line appears once and holds all six of its required words | [MEASURED] | `grep -c '^- \[ \] Launch context[s]:' ./artifacts/variants/variant-b-size-aware.md` printed 1, and each word was searched in the line that this grep prints |
| 3.3 | The real-host checklist line appears once and holds all four of its required words | [MEASURED] | `grep -c '^- \[ \] Any changed command that reads live Orca or ledger dat[a]' ./artifacts/variants/variant-b-size-aware.md` printed 1, and each word was searched in the line that this grep prints |
| 3.4 | Every line that row 1.1 does not name is byte-identical to the incumbent, which includes the workflow line, the ledger line, the second-person-review line and the not applicable and not run cases | [MEASURED] | the diff in row 1.1 prints no other hunk |
| 3.5 | The four checklist groups of the incumbent are all present | [MEASURED] | `grep -c '^### \(Git Workflow\|Code Quality\|Security\|Documentation\)$'` over the template text printed 4 |
| 3.6 | The template text holds 21 checkbox lines, which are the 19 of the incumbent and the two path boxes | [MEASURED] | `grep -cE '^- \[ \]'` over the template text printed 21 |
| 3.7 | The Generator-Constraint heading check reads the pull request body and not the template, so the template text needs no change for it | [SOURCE] | `.github/workflows/contract3-generator-constraint-lint.yml:43` |

## 4 What a reviewer loses on the small path

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 4.1 | The reviewer gets no change map by area and has to work out the areas from the diff | [JUDGMENT] | row 1.8 |
| 4.2 | The reviewer gets no stated risk or list of unknowns, and has to ask for them in the review | [JUDGMENT] | row 1.8 |
| 4.3 | The reviewer gets no rollout or rollback statement for a change that may need one | [JUDGMENT] | row 1.8 |
| 4.4 | The reviewer gets no verification matrix, so what was not run is shown only in the Testing Methods text and the two checklist lines | [JUDGMENT] | rows 1.8 and 1.11 |
| 4.5 | A change just under 180 lines gets the small path although it may be risky, because the rule counts size and not risk | [JUDGMENT] | row 2.4 |
| 4.6 | Deleting the expanded section on the small path depends on the author, so a reviewer may meet empty tables | [JUDGMENT] | row 1.2 |
<!-- TEMPLATE TEXT BEGINS BELOW THIS LINE -->
# Pull Request

## Size path

<!-- Size rule (a proposal for this template, not a shipped selector): count the lines of difference as additions plus deletions, from `git diff --shortstat origin/integration...HEAD` or the counts on the PR page. The incumbent guideline is about 200 lines. Fewer than 180 lines: small path. 180 lines or more: expanded path, which puts a PR that sits near the 200-line guideline on the longer path. The author picks the path with the count in hand and ticks one box. On the small path delete the section headed Expanded path only. -->

- [ ] Small path (fewer than 180 lines of difference): fill Summary, Changes, Related Issues, Testing Methods and the Checklist.
- [ ] Expanded path (180 lines or more): fill the same sections and also the four sections under Expanded path only.

## Summary

<!-- One sentence on what this PR changes and why, then what a reviewer should look at first -->

## Changes

<!-- List the major changes -->
-

## Related Issues

<!-- Include related issue numbers, if any: Closes #N only when this PR finishes the issue, Refs #N when work remains -->
Closes #
Refs #

## Expanded path only

### Change map by area

<!-- One row per area, meaning the first folder of a path, with the files or directories touched -->
| Area | Files or directories | What changed |
|---|---|---|
| | | |

### Risk

<!-- What could break, who is affected, and whether this is a breaking change. Write "not known: <what was checked>" for what you could not find out. -->

### Rollout or rollback

<!-- How this ships and how to undo it. Write "not applicable: <reason>" when a plain revert undoes it. -->

### Verification matrix

<!-- One row per check. Result is ran, not run or not applicable, and every row needs evidence or a reason. -->
| Check | Result | Evidence or reason |
|---|---|---|
| | | |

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
