Rendering of sample pr951 (pull request 951, body fetched 2026-12-17T07:36:07Z (last updated 2026-12-10T20:06:38Z), head commit c1f57adfac0787fef6c846daa039c43cececbf9d, facts from ./artifacts/samples/pr-951-facts.md) with variant variant-c (./artifacts/variants/variant-c-reviewer-first.md, file sha256 starting 481e59d956e7).

---

# Pull Request

## Scope in one line

Continue the 30-criterion scoring repair on integration by closing the original-candidate and readable-report agreement gaps.

## Look at first

Start with the five source files of the sc-adversarial-protocol skill (627 additions and 103 deletions), then tests/adversarial/test_scoring_contract_376.py (773 additions).

## Changed areas

| Area | Files or directories | What changed |
|---|---|---|
| src | src/superclaude/skills/sc-adversarial-protocol/ (SKILL.md, refs/artifact-templates.md, refs/debate-protocol.md, refs/scoring-protocol.md, scripts/validate_scoring.py) | 627 additions and 103 deletions |
| tests | tests/adversarial/test_scoring_contract_376.py, tests/unit/test_cli_install.py | 774 additions |

## Verification

| Check | Result | Label | Evidence or reason |
|---|---|---|---|
| 332 targeted scoring, installation and reflect compatibility tests (uv run pytest over five test files, -q) | ran | VERIFIED | 332 passed |
| targeted Ruff, formatter, whitespace and development-sync checks | ran | INFERRED | reported as passed, no output in the fact sheet |
| six current-head CI checks | ran | VERIFIED | all six succeeded, including Python 3.10 and Test Summary |
| installed helper in a temporary directory outside the checkout | ran | INFERRED | helper-level evidence only |
| full repository test suite and typecheck | not run | UNVERIFIED | not run in this continuation |
| current-head automated review | not run | UNVERIFIED | reached its bounded timeout with no attributable completion |
| model-backed rejected-merge witness and paid or live full acceptance debate | not run | UNVERIFIED | needs separate paid or live authorization |

## Related Issues

Refs #376 (issue 376 is open; this PR does not establish whole-issue acceptance)

## Changes

- src: five files of the sc-adversarial-protocol skill (SKILL.md, refs/artifact-templates.md, refs/debate-protocol.md, refs/scoring-protocol.md and scripts/validate_scoring.py), 627 additions and 103 deletions
- tests: tests/adversarial/test_scoring_contract_376.py (773 additions) and tests/unit/test_cli_install.py (1 addition)

## Skill, command or agent changes (not available yet)

New team members file an issue instead of opening a pull request that changes a skill, command or agent (see HOW-WE-WORK, section 4). The list shows what such a pull request will need once contribution opens; none of it can be met today.

This is an explicitly authorized existing bug-fix PR. Real callers checked: reflect Tier 2 Mode A and brainstorm delegation. No unavailable ROI evaluation is claimed.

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

- [ ] Changes are limited to a single purpose (not a large PR, guideline: ~200 lines of difference). (1504 lines of difference, above the guideline of about 200)
- [ ] Follows existing code conventions and patterns.
- [x] Add appropriate tests for new features/fixes. (tests/adversarial/test_scoring_contract_376.py adds 773 lines)
- [ ] Lint/Format/Typecheck all pass. (lint and format checks passed in targeted form; typecheck not run)
- [ ] Ledger: .dev/tasks/<pkg>/... (every task QA passed), or not applicable.
- [ ] Launch contexts: each LC- row of the design has a result (`works`, `not run` with an issue #N, or `not applicable`) and evidence in this PR description. Not known: the fact sheet names no LC- row.
- [ ] Any changed command that reads live Orca or ledger data was run once read-only against the real host, output pasted, or not applicable. Not known: the fact sheet records no read-only run against the real host.
- [x] CI/CD pipeline successful (green status). (all six current-head CI checks succeeded)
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

Not applicable: protocol and CLI changes only.

## Notes

Not known: how this body was created, by hand or by the PR-submit skill.

Not known: the commit list of the pull request was not fetched.

Not known: whether the body was edited after the merge beyond the update time of 5 seconds after it.
