Rendering of sample large with variant variant-b (version: ./artifacts/variants/variant-b-size-aware.md, file sha256 starting c71d67527f7f; facts from ./artifacts/samples/large-facts.md; body fetched 2026-12-17T07:36:48Z [fact 1.2], last updated 2026-12-17T03:04:14Z [fact 1.2], head commit 8dbbdeae4e1eb6a8c0acd741c1f0dc8b14a57e47 [fact 1.3])

---

# Pull Request

## Size path

- [ ] Small path (fewer than 180 lines of difference): fill Summary, Changes, Related Issues, Testing Methods and the Checklist.
- [x] Expanded path (180 lines or more): fill the same sections and also the four sections under Expanded path only. 4325 + 19 = 4344 lines of difference [fact 1.4]

## Summary

The body says the pull request fixes issue 1423, which came from the first live rehearsal of the release-testing skill and issue 1267 [fact 2.1]

Look at first: not known

The body says record.sh build and post stopped with jq: Argument list too long because 47 row issue bodies of 156408 bytes passed as one command-line argument of 131072 bytes [fact 2.2]

The body says the row bodies, parsed results, carry decisions and waivers now reach jq through files, and that refusal tokens, messages and JSON shapes are unchanged [fact 2.3]

The body says the rehearsal runbook gains fixes for F1 to F5, which cover updating the package first, registering the scratch clone in Orca, adding the parent issue to the Project by hand, the limit of the stub seed and a paginated first probe [fact 2.4]

## Changes

- The area src has 3 files, which are scripts/common.sh, scripts/file-tests.sh and scripts/record.sh of the sc-release-testing-protocol skill, with 26 additions and 9 deletions [fact 3.1]
- The area docs has 2 files, which are docs/testing/release/a6-baseline.md and docs/testing/release/rehearsal.md, with 29 additions and 9 deletions [fact 3.2]
- The area tests has 3 files, which are test_release_testing_file_tests.py, test_release_testing_record.py and test_release_testing_step_files.py under tests/skills, with 594 additions and 1 deletion [fact 3.3]
- The folder .dev has 53 files, all under .dev/tasks, with 3676 additions and no deletion, and the body names the plan package as .dev/tasks/done/TASK-WF-issueBody-20261216-215139 [fact 3.4]

## Related Issues

Closes #1423 [fact 5.1] [fact 5.2]
The body closes issue 1423 with a closing line and the pull request has the closing reference 1423 [fact 5.1]
Issue 1423 is CLOSED with state reason COMPLETED at 2026-12-17T03:04:10Z, one second after the merge, so the pull request finished its issue and a closing keyword is allowed [fact 5.2]

## Expanded path only

### Change map by area

| Area | Files or directories | What changed |
|---|---|---|
| src [fact 3.1] | 3 files, which are scripts/common.sh, scripts/file-tests.sh and scripts/record.sh of the sc-release-testing-protocol skill [fact 3.1] | 26 additions and 9 deletions [fact 3.1] |
| docs [fact 3.2] | 2 files, which are docs/testing/release/a6-baseline.md and docs/testing/release/rehearsal.md [fact 3.2] | 29 additions and 9 deletions [fact 3.2] |
| tests [fact 3.3] | 3 files, which are test_release_testing_file_tests.py, test_release_testing_record.py and test_release_testing_step_files.py under tests/skills [fact 3.3] | 594 additions and 1 deletion [fact 3.3] |
| .dev [fact 3.4] | 53 files, all under .dev/tasks [fact 3.4] | 3676 additions and no deletion, and the body names the plan package as .dev/tasks/done/TASK-WF-issueBody-20261216-215139 [fact 3.4] |

### Risk

not known

### Rollout or rollback

not known

### Verification matrix

| Check | Result | Evidence or reason |
|---|---|---|
| The body says failing-first tests cover row bodies, parsed results and waivers above 131072 bytes for build and post, plus a proposal and a row filing, and that each fails on the old scripts with Argument list too long [fact 4.1] | not known | [fact 4.1] |
| The body says jq wrapper tests keep each refusal reachable [fact 4.2] | not known | [fact 4.2] |
| The body says a static test fails when a growing value is given to jq as --arg or --argjson again, checked with the old defects put back on a copy [fact 4.3] | ran | [fact 4.3] |
| The body says the runbook check and its damage tests pin each added sentence and tie the catalogue ids to the seed paragraph [fact 4.4] | not known | [fact 4.4] |
| The body says the full suite had 5 failures, of which one was caused by this change and then fixed, three fail the same way on a clean origin/integration and one wall-clock test passes alone [fact 4.5] | ran | [fact 4.5] |
| The body marks one item unverified, namely that no script adds each row to the Project [fact 4.6] | not known | [fact 4.6] |
| The body lists three deviations, which are the changed a6-baseline.md file that the plan did not list, the Tier C row names G01C to G15C and G17C, and the unverified Project step [fact 4.7] | not known | [fact 4.7] |
| The body says the pull request adds a static check and extends an existing runbook check and adds no gate or validator that generates or constrains agent output [fact 4.8] | not known | [fact 4.8] |
| No item is marked not run in the body, and the body reports 5 failures of the full suite with explanations [fact 4.9] | ran | [fact 4.9] |

## Skill, command or agent changes (not available yet)

New team members file an issue instead of opening a pull request that changes a skill, command or agent (see HOW-WE-WORK, section 4). The list shows what such a pull request will need once contribution opens; none of it can be met today.

The area src has 3 files, which are scripts/common.sh, scripts/file-tests.sh and scripts/record.sh of the sc-release-testing-protocol skill, with 26 additions and 9 deletions [fact 3.1]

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

The body says failing-first tests cover row bodies, parsed results and waivers above 131072 bytes for build and post, plus a proposal and a row filing, and that each fails on the old scripts with Argument list too long [fact 4.1]

The body says jq wrapper tests keep each refusal reachable [fact 4.2]

The body says a static test fails when a growing value is given to jq as --arg or --argjson again, checked with the old defects put back on a copy [fact 4.3]

The body says the runbook check and its damage tests pin each added sentence and tie the catalogue ids to the seed paragraph [fact 4.4]

The body says the full suite had 5 failures, of which one was caused by this change and then fixed, three fail the same way on a clean origin/integration and one wall-clock test passes alone [fact 4.5]

The body marks one item unverified, namely that no script adds each row to the Project [fact 4.6]

The body lists three deviations, which are the changed a6-baseline.md file that the plan did not list, the Tier C row names G01C to G15C and G17C, and the unverified Project step [fact 4.7]

The body says the pull request adds a static check and extends an existing runbook check and adds no gate or validator that generates or constrains agent output [fact 4.8]

No item is marked not run in the body, and the body reports 5 failures of the full suite with explanations [fact 4.9]

## Screenshots (if applicable)

not known

## Notes

Not known: The body also names issue 1267 as the parent of the rehearsal, and the fact sheet records no state for it [fact 5.3]

Not known: How the body of pull request 1427 was created is not known [fact 6.1]

Not known: Whether the three failures that the body says occur on a clean origin/integration still occur is not known [fact 6.2]

Not known: The commit list of the pull request was not fetched, so a rendering has no commit subjects [fact 6.3]
