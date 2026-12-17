Rendering of sample large (pull request 1427, body fetched 2026-12-17T07:36:48Z (last updated 2026-12-17T03:04:14Z), head commit 8dbbdeae4e1eb6a8c0acd741c1f0dc8b14a57e47, facts from ./artifacts/samples/large-facts.md) with variant incumbent (the incumbent template at repository commit acc38359bd2cfb771bddab09a445ef3c9061fb70).

---

# Pull Request

## Summary

Fixes issue 1423, which came from the first live rehearsal of the release-testing skill and issue 1267: record.sh build and post stopped with jq: Argument list too long because 47 row issue bodies of 156408 bytes passed as one command-line argument of 131072 bytes.
The row bodies, parsed results, carry decisions and waivers now reach jq through files; refusal tokens, messages and JSON shapes are unchanged. The rehearsal runbook gains fixes F1 to F5: update the package first, register the scratch clone in Orca, add the parent issue to the Project by hand, state the limit of the stub seed, and paginate the first probe.

## Changes

- src: scripts/common.sh, scripts/file-tests.sh and scripts/record.sh of the sc-release-testing-protocol skill, 26 additions and 9 deletions
- docs: docs/testing/release/rehearsal.md and docs/testing/release/a6-baseline.md, 29 additions and 9 deletions
- tests: test_release_testing_file_tests.py, test_release_testing_record.py and test_release_testing_step_files.py under tests/skills, 594 additions and 1 deletion
- .dev: 53 plan package files under .dev/tasks (the plan package .dev/tasks/done/TASK-WF-issueBody-20261216-215139), 3676 additions

## Related Issues

Closes #1423
Refs #1267 (the parent of the rehearsal)

## Skill, command or agent changes (not available yet)

New team members file an issue instead of opening a pull request that changes a skill, command or agent (see HOW-WE-WORK, section 4). The list shows what such a pull request will need once contribution opens; none of it can be met today.

Not known: the fact sheet does not say whether editing scripts of the sc-release-testing-protocol skill counts as a skill change. None of the listed needs (linked proposal issue, before-and-after evidence, known callers, reviewer approval, CI evaluation) is claimed.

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

- [ ] Changes are limited to a single purpose (not a large PR, guideline: ~200 lines of difference). (4344 lines of difference, above the guideline of about 200)
- [ ] Follows existing code conventions and patterns.
- [x] Add appropriate tests for new features/fixes. (594 test lines added)
- [ ] Lint/Format/Typecheck all pass.
- [ ] Ledger: .dev/tasks/<pkg>/... (every task QA passed), or not applicable. (plan package .dev/tasks/done/TASK-WF-issueBody-20261216-215139 is named; whether every task QA passed is not known)
- [ ] Launch contexts: each LC- row of the design has a result (`works`, `not run` with an issue #N, or `not applicable`) and evidence in this PR description. Not known: the fact sheet names no LC- row.
- [ ] Any changed command that reads live Orca or ledger data was run once read-only against the real host, output pasted, or not applicable. Not known: the fact sheet records no read-only run against the real host.
- [ ] CI/CD pipeline successful (green status).
- [ ] One approving review requested from a second person (the author cannot approve; the code owner reviews a change to `.github/issue-watch-approvers/` or `.github/CODEOWNERS`).

### Security

- [ ] Secrets and authentication information not committed.
- [ ] Necessary files excluded with `.gitignore`.
- [ ] No breaking changes, or if there are, commit with `!` and include in MIGRATION.md.

### Documentation

- [x] Update documentation as needed (README, CLAUDE.md, docs/, etc.). (docs/testing/release/rehearsal.md is updated)
- [ ] Add comments to complex logic.
- [ ] Properly document API changes.

## Testing Methods

Ran: failing-first tests for row bodies, parsed results and waivers above 131072 bytes (build and post), a proposal and a row filing; each fails on the old scripts with Argument list too long. jq wrapper tests keep each refusal reachable. A static test fails when a growing value is given to jq as --arg or --argjson again. The runbook check and its damage tests pin each added sentence. Full suite: 5 failures, one caused by this change and fixed, three that fail the same way on a clean origin/integration, and one wall-clock test that passes alone.

Not run: nothing is marked not run, but the body marks one item unverified: no script adds each row to the Project.

## Screenshots (if applicable)

Not applicable: the changed areas are scripts, docs, tests and a plan package.

## Notes

Not known: the state of issue 1267, the parent of the rehearsal.

Not known: how this body was created.

Not known: whether the three failures that occur on a clean origin/integration still occur.

Not known: the commit list of the pull request was not fetched.
