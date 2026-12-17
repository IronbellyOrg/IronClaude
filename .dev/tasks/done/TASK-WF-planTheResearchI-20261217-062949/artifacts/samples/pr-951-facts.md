# Fact sheet: pull request 951 (issue 961, Task 7)

## 1 Record of the fetch

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | Pull request 951 is titled fix(adversarial): validate complete thirty-criterion scoring and was merged into integration at 2026-12-10T20:06:33Z | [SOURCE] | `./artifacts/samples/pr-951-fetch.json` fields title, baseRefName, state and mergedAt |
| 1.2 | The body version used is the one fetched on 2026-12-17T07:36:07Z, and the pull request was last updated at 2026-12-10T20:06:38Z | [SOURCE] | `./artifacts/samples/pr-951-fetch-time.txt` and the field updatedAt of `./artifacts/samples/pr-951-fetch.json` |
| 1.3 | The head commit is c1f57adfac0787fef6c846daa039c43cececbf9d | [SOURCE] | the field headRefOid of `./artifacts/samples/pr-951-fetch.json` |
| 1.4 | The pull request has 1401 additions, 103 deletions and 7 changed files | [SOURCE] | the fields additions, deletions and changedFiles of `./artifacts/samples/pr-951-fetch.json` |
| 1.5 | The body is saved unchanged as 5492 characters in `./artifacts/samples/pr-951-body.md` | [SOURCE] | the field body of `./artifacts/samples/pr-951-fetch.json` |

## 2 Scope

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 2.1 | The body says the pull request continues the existing 30-criterion scoring repair on current integration | [SOURCE] | `./artifacts/samples/pr-951-body.md:4` |
| 2.2 | The body says the 2026-12-09 continuation closes the remaining original-candidate and readable-report agreement gaps | [SOURCE] | `./artifacts/samples/pr-951-body.md:6` |
| 2.3 | The body says the pull request does not claim a successful paid or live debate or an observed model-backed reflect recovery | [SOURCE] | `./artifacts/samples/pr-951-body.md:6` |

## 3 Changed areas

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 3.1 | The area src has 5 files, which are SKILL.md, refs/artifact-templates.md, refs/debate-protocol.md, refs/scoring-protocol.md and scripts/validate_scoring.py of the sc-adversarial-protocol skill, with 627 additions and 103 deletions | [SOURCE] | the field files of `./artifacts/samples/pr-951-fetch.json`, paths under `src/superclaude/skills/sc-adversarial-protocol/` |
| 3.2 | The area tests has 2 files, which are tests/adversarial/test_scoring_contract_376.py with 773 additions and tests/unit/test_cli_install.py with 1 addition | [SOURCE] | the field files of `./artifacts/samples/pr-951-fetch.json` |

## 4 Verification claims and what was marked not run

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 4.1 | The body says 332 targeted scoring, installation and reflect compatibility tests passed after review | [SOURCE] | `./artifacts/samples/pr-951-body.md:24` and `./artifacts/samples/pr-951-body.md:35` |
| 4.2 | The body gives the test command as a uv run pytest call over five test files with the flag -q | [SOURCE] | `./artifacts/samples/pr-951-body.md:33` |
| 4.3 | The body says targeted pinned Ruff checks, the formatter check, whitespace checks and development-sync checks passed | [SOURCE] | `./artifacts/samples/pr-951-body.md:25` |
| 4.4 | The body says all six current-head CI checks succeeded, including Python 3.10 and Test Summary | [SOURCE] | `./artifacts/samples/pr-951-body.md:28` |
| 4.5 | The body says the installed helper ran in a real temporary directory outside the checkout and rejected missing or corrupt installed resources, as helper-level evidence only | [SOURCE] | `./artifacts/samples/pr-951-body.md:37` |
| 4.6 | Marked not run: the full repository test suite and typecheck, left unticked in the body | [SOURCE] | `./artifacts/samples/pr-951-body.md:27` |
| 4.7 | Marked not run: the current-head automated review, which reached its bounded timeout with no attributable completion | [SOURCE] | `./artifacts/samples/pr-951-body.md:29` |
| 4.8 | Marked not run: the model-backed rejected-merge witness and the paid or live full acceptance debate | [SOURCE] | `./artifacts/samples/pr-951-body.md:30` and `./artifacts/samples/pr-951-body.md:45` |
| 4.9 | The body says the real callers were checked, which are reflect Tier 2 Mode A and brainstorm delegation, and that no unavailable ROI evaluation is claimed | [SOURCE] | `./artifacts/samples/pr-951-body.md:19` |

## 5 Linked issues and whether the work finished the issue

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 5.1 | The body references issue 376 with a non-closing line and says the pull request does not establish whole-issue acceptance or authorize closure | [SOURCE] | `./artifacts/samples/pr-951-body.md:16` |
| 5.2 | The pull request has no closing issue reference | [SOURCE] | the field closingIssuesReferences of `./artifacts/samples/pr-951-fetch.json` is empty |
| 5.3 | Issue 376 is OPEN when read at 2026-12-17T07:37:24Z, so the pull request did not finish its issue and a closing keyword is not allowed for it | [SOURCE] | `gh issue view 376 --repo IronbellyOrg/IronClaude --json number,title,state,closedAt,stateReason` |

## 6 What is not known

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 6.1 | How the body of pull request 951 was created, by hand or by the PR-submit skill, is not known | [NOT KNOWN] | `./artifacts/baseline.md:43` and `./artifacts/baseline.md:44` |
| 6.2 | The commit list of the pull request was not fetched, so a rendering has no commit subjects | [NOT KNOWN] | the fields requested in `./artifacts/samples/pr-951-fetch.json` hold no commit list |
| 6.3 | Whether the body was edited after the merge is not known beyond the update time of 5 seconds after the merge | [NOT KNOWN] | the fields mergedAt and updatedAt of `./artifacts/samples/pr-951-fetch.json` |
