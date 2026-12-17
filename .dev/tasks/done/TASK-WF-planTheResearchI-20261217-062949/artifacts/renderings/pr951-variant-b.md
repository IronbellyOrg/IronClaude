Rendering of sample pr951 with variant variant-b (version: ./artifacts/variants/variant-b-size-aware.md, file sha256 starting c71d67527f7f; facts from ./artifacts/samples/pr-951-facts.md; body fetched 2026-12-17T07:36:07Z [fact 1.2], last updated 2026-12-10T20:06:38Z [fact 1.2], head commit c1f57adfac0787fef6c846daa039c43cececbf9d [fact 1.3])

---

# Pull Request

## Size path

- [ ] Small path (fewer than 180 lines of difference): fill Summary, Changes, Related Issues, Testing Methods and the Checklist.
- [x] Expanded path (180 lines or more): fill the same sections and also the four sections under Expanded path only. 1401 + 103 = 1504 lines of difference [fact 1.4]

## Summary

The body says the pull request continues the existing 30-criterion scoring repair on current integration [fact 2.1]

Look at first: not known

The body says the 2026-12-09 continuation closes the remaining original-candidate and readable-report agreement gaps [fact 2.2]

The body says the pull request does not claim a successful paid or live debate or an observed model-backed reflect recovery [fact 2.3]

## Changes

- The area src has 5 files, which are SKILL.md, refs/artifact-templates.md, refs/debate-protocol.md, refs/scoring-protocol.md and scripts/validate_scoring.py of the sc-adversarial-protocol skill, with 627 additions and 103 deletions [fact 3.1]
- The area tests has 2 files, which are tests/adversarial/test_scoring_contract_376.py with 773 additions and tests/unit/test_cli_install.py with 1 addition [fact 3.2]

## Related Issues

Refs #376 [fact 5.1]
The body references issue 376 with a non-closing line and says the pull request does not establish whole-issue acceptance or authorize closure [fact 5.1]
The pull request has no closing issue reference [fact 5.2]
Issue 376 is OPEN when read at 2026-12-17T07:37:24Z, so the pull request did not finish its issue and a closing keyword is not allowed for it [fact 5.3]

## Expanded path only

### Change map by area

| Area | Files or directories | What changed |
|---|---|---|
| src [fact 3.1] | 5 files, which are SKILL.md, refs/artifact-templates.md, refs/debate-protocol.md, refs/scoring-protocol.md and scripts/validate_scoring.py of the sc-adversarial-protocol skill [fact 3.1] | 627 additions and 103 deletions [fact 3.1] |
| tests [fact 3.2] | 2 files, which are tests/adversarial/test_scoring_contract_376.py with 773 additions and tests/unit/test_cli_install.py with 1 addition [fact 3.2] | not known |

### Risk

not known

### Rollout or rollback

not known

### Verification matrix

| Check | Result | Evidence or reason |
|---|---|---|
| The body says 332 targeted scoring, installation and reflect compatibility tests passed after review [fact 4.1] | ran | [fact 4.1] |
| The body gives the test command as a uv run pytest call over five test files with the flag -q [fact 4.2] | not known | [fact 4.2] |
| The body says targeted pinned Ruff checks, the formatter check, whitespace checks and development-sync checks passed [fact 4.3] | ran | [fact 4.3] |
| The body says all six current-head CI checks succeeded, including Python 3.10 and Test Summary [fact 4.4] | ran | [fact 4.4] |
| The body says the installed helper ran in a real temporary directory outside the checkout and rejected missing or corrupt installed resources, as helper-level evidence only [fact 4.5] | ran | [fact 4.5] |
| the full repository test suite and typecheck, left unticked in the body [fact 4.6] | not run | [fact 4.6] |
| the current-head automated review, which reached its bounded timeout with no attributable completion [fact 4.7] | not run | [fact 4.7] |
| the model-backed rejected-merge witness and the paid or live full acceptance debate [fact 4.8] | not run | [fact 4.8] |
| The body says the real callers were checked, which are reflect Tier 2 Mode A and brainstorm delegation, and that no unavailable ROI evaluation is claimed [fact 4.9] | ran | [fact 4.9] |

## Skill, command or agent changes (not available yet)

New team members file an issue instead of opening a pull request that changes a skill, command or agent (see HOW-WE-WORK, section 4). The list shows what such a pull request will need once contribution opens; none of it can be met today.

The area src has 5 files, which are SKILL.md, refs/artifact-templates.md, refs/debate-protocol.md, refs/scoring-protocol.md and scripts/validate_scoring.py of the sc-adversarial-protocol skill, with 627 additions and 103 deletions [fact 3.1]

The body says the real callers were checked, which are reflect Tier 2 Mode A and brainstorm delegation, and that no unavailable ROI evaluation is claimed [fact 4.9]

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
- [x] CI/CD pipeline successful (green status). [fact 4.4]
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

The body says 332 targeted scoring, installation and reflect compatibility tests passed after review [fact 4.1]

The body gives the test command as a uv run pytest call over five test files with the flag -q [fact 4.2]

The body says targeted pinned Ruff checks, the formatter check, whitespace checks and development-sync checks passed [fact 4.3]

The body says all six current-head CI checks succeeded, including Python 3.10 and Test Summary [fact 4.4]

The body says the installed helper ran in a real temporary directory outside the checkout and rejected missing or corrupt installed resources, as helper-level evidence only [fact 4.5]

Not run: the full repository test suite and typecheck, left unticked in the body [fact 4.6]

Not run: the current-head automated review, which reached its bounded timeout with no attributable completion [fact 4.7]

Not run: the model-backed rejected-merge witness and the paid or live full acceptance debate [fact 4.8]

The body says the real callers were checked, which are reflect Tier 2 Mode A and brainstorm delegation, and that no unavailable ROI evaluation is claimed [fact 4.9]

## Screenshots (if applicable)

not known

## Notes

Not known: How the body of pull request 951 was created, by hand or by the PR-submit skill, is not known [fact 6.1]

Not known: The commit list of the pull request was not fetched, so a rendering has no commit subjects [fact 6.2]

Not known: Whether the body was edited after the merge is not known beyond the update time of 5 seconds after the merge [fact 6.3]
