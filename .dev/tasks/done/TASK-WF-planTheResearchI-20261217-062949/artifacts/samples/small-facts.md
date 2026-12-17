# Fact sheet: small sample, pull request 1408 (issue 961, Task 7)

## 1 Record of the fetch

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | Pull request 1408 is titled fix(tests,docs): move the ponytail pin expectations to v5.4.0 and was merged into integration at 2026-12-16T04:59:29Z | [SOURCE] | `./artifacts/samples/small-fetch.json` fields title, baseRefName, state and mergedAt |
| 1.2 | The body version used is the one fetched on 2026-12-17T07:36:51Z, and the pull request was last updated at 2026-12-16T04:59:32Z | [SOURCE] | `./artifacts/samples/small-fetch-time.txt` and the field updatedAt of `./artifacts/samples/small-fetch.json` |
| 1.3 | The head commit is 88b1146bf4aa73b6b6aa27215729cc4889e48bb2 | [SOURCE] | the field headRefOid of `./artifacts/samples/small-fetch.json` |
| 1.4 | The pull request has 5 additions, 5 deletions and 2 changed files | [SOURCE] | the fields additions, deletions and changedFiles of `./artifacts/samples/small-fetch.json` |
| 1.5 | The body is saved unchanged as 1637 characters in `./artifacts/samples/small-body.md` | [SOURCE] | the field body of `./artifacts/samples/small-fetch.json` |
| 1.6 | Pull request 1408 replaces pull request 1175 as the small sample, because the title of 1175 starts with docs and fails the small-fix rule | [SOURCE] | `./artifacts/samples/selection.md` rows 1.3, 1.4 and 2.3 |

## 2 Scope

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 2.1 | The body says integration has been red since pull request 1407 moved the shipped Ponytail pin to v5.4.0 without updating the tests and docs that still named v5.3.3 | [SOURCE] | `./artifacts/samples/small-body.md:1` |
| 2.2 | The body says two tests in tests/cli/test_install_user_setup.py fail on integration itself, which are test_defaults_ship_ponytail_pinned and test_plugins_keep_ponytail_at_its_pin | [SOURCE] | `./artifacts/samples/small-body.md:1` |
| 2.3 | The body says the change updates the expected pin constants in the test file and the version text in the installation page, and leaves the v5.3.2 constants of the two upgrade tests | [SOURCE] | `./artifacts/samples/small-body.md:4` to `./artifacts/samples/small-body.md:6` |

## 3 Changed areas

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 3.1 | The area tests has 1 file, tests/cli/test_install_user_setup.py, with 2 additions and 2 deletions | [SOURCE] | the field files of `./artifacts/samples/small-fetch.json` |
| 3.2 | The area docs has 1 file, docs/getting-started/installation.md, with 3 additions and 3 deletions | [SOURCE] | the field files of `./artifacts/samples/small-fetch.json` |

## 4 Verification claims and what was marked not run

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 4.1 | The body says the documented Ponytail behaviour was rechecked against upstream v5.4.0 and still holds | [SOURCE] | `./artifacts/samples/small-body.md:9` |
| 4.2 | The body says both tags resolve to the commits it names | [SOURCE] | `./artifacts/samples/small-body.md:10` |
| 4.3 | The body says tests/cli/test_install_user_setup.py gave 68 passed, ruff check and ruff format check were clean and make lint passes | [SOURCE] | `./artifacts/samples/small-body.md:11` |
| 4.4 | The body says make verify-sync reports drift in the fresh worktree because its gitignored copy was never populated, and that this change touches no synced files | [SOURCE] | `./artifacts/samples/small-body.md:12` |
| 4.5 | The body says the change edits one test file and one docs page and no gate or validator file | [SOURCE] | `./artifacts/samples/small-body.md:14` and `./artifacts/samples/small-body.md:15` |
| 4.6 | Nothing is marked not run in the body, and the verify-sync check is reported with drift | [SOURCE] | `./artifacts/samples/small-body.md:8` to `./artifacts/samples/small-body.md:12` |

## 5 Linked issues and whether the work finished the issue

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 5.1 | The body names pull request 1407 as the cause and links no issue | [SOURCE] | `./artifacts/samples/small-body.md:1` |
| 5.2 | The pull request has no closing issue reference | [SOURCE] | the field closingIssuesReferences of `./artifacts/samples/small-fetch.json` is empty |
| 5.3 | Pull request 1407 is a merged pull request titled chore(deps): update dependency dietrichgebert/ponytail to v5.4.0, merged at 2026-12-15T23:52:28Z, and it is not an issue to finish | [SOURCE] | `gh pr view 1407 --repo IronbellyOrg/IronClaude --json number,title,state,mergedAt` read at 2026-12-17T07:37:24Z |
| 5.4 | No issue is linked, so a closing keyword is not supported by this fact sheet and a reference to pull request 1407 is the only link allowed | [SOURCE] | rows 5.1 to 5.3 |

## 6 What is not known

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 6.1 | Whether an issue tracked the red integration is not known from the pull request | [NOT KNOWN] | `./artifacts/samples/small-body.md:1` names no issue |
| 6.2 | How the body of pull request 1408 was created is not known | [NOT KNOWN] | `./artifacts/baseline.md:44` |
| 6.3 | The commit list of the pull request was not fetched, so a rendering has no commit subjects | [NOT KNOWN] | the fields requested in `./artifacts/samples/small-fetch.json` hold no commit list |
