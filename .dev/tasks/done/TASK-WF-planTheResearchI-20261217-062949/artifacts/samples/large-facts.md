# Fact sheet: large sample, pull request 1427 (issue 961, Task 7)

## 1 Record of the fetch

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | Pull request 1427 is titled fix(release-testing): pass large values to jq through files and fix the rehearsal runbook gaps and was merged into integration at 2026-12-17T03:04:09Z | [SOURCE] | `./artifacts/samples/large-fetch.json` fields title, baseRefName, state and mergedAt |
| 1.2 | The body version used is the one fetched on 2026-12-17T07:36:48Z, and the pull request was last updated at 2026-12-17T03:04:14Z | [SOURCE] | `./artifacts/samples/large-fetch-time.txt` and the field updatedAt of `./artifacts/samples/large-fetch.json` |
| 1.3 | The head commit is 8dbbdeae4e1eb6a8c0acd741c1f0dc8b14a57e47 | [SOURCE] | the field headRefOid of `./artifacts/samples/large-fetch.json` |
| 1.4 | The pull request has 4325 additions, 19 deletions and 61 changed files | [SOURCE] | the fields additions, deletions and changedFiles of `./artifacts/samples/large-fetch.json` |
| 1.5 | The body is saved unchanged as 2823 characters in `./artifacts/samples/large-body.md` | [SOURCE] | the field body of `./artifacts/samples/large-fetch.json` |
| 1.6 | Pull request 1427 was picked by the large-change rule and satisfies it | [SOURCE] | `./artifacts/samples/selection.md` rows 1.5, 1.6, 2.6 and 2.8 |

## 2 Scope

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 2.1 | The body says the pull request fixes issue 1423, which came from the first live rehearsal of the release-testing skill and issue 1267 | [SOURCE] | `./artifacts/samples/large-body.md:3` |
| 2.2 | The body says record.sh build and post stopped with jq: Argument list too long because 47 row issue bodies of 156408 bytes passed as one command-line argument of 131072 bytes | [SOURCE] | `./artifacts/samples/large-body.md:5` |
| 2.3 | The body says the row bodies, parsed results, carry decisions and waivers now reach jq through files, and that refusal tokens, messages and JSON shapes are unchanged | [SOURCE] | `./artifacts/samples/large-body.md:5` |
| 2.4 | The body says the rehearsal runbook gains fixes for F1 to F5, which cover updating the package first, registering the scratch clone in Orca, adding the parent issue to the Project by hand, the limit of the stub seed and a paginated first probe | [SOURCE] | `./artifacts/samples/large-body.md:6` |

## 3 Changed areas

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 3.1 | The area src has 3 files, which are scripts/common.sh, scripts/file-tests.sh and scripts/record.sh of the sc-release-testing-protocol skill, with 26 additions and 9 deletions | [SOURCE] | the field files of `./artifacts/samples/large-fetch.json` |
| 3.2 | The area docs has 2 files, which are docs/testing/release/a6-baseline.md and docs/testing/release/rehearsal.md, with 29 additions and 9 deletions | [SOURCE] | the field files of `./artifacts/samples/large-fetch.json` |
| 3.3 | The area tests has 3 files, which are test_release_testing_file_tests.py, test_release_testing_record.py and test_release_testing_step_files.py under tests/skills, with 594 additions and 1 deletion | [SOURCE] | the field files of `./artifacts/samples/large-fetch.json` |
| 3.4 | The folder .dev has 53 files, all under .dev/tasks, with 3676 additions and no deletion, and the body names the plan package as .dev/tasks/done/TASK-WF-issueBody-20261216-215139 | [SOURCE] | the field files of `./artifacts/samples/large-fetch.json` and `./artifacts/samples/large-body.md:26` |

## 4 Verification claims and what was marked not run

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 4.1 | The body says failing-first tests cover row bodies, parsed results and waivers above 131072 bytes for build and post, plus a proposal and a row filing, and that each fails on the old scripts with Argument list too long | [SOURCE] | `./artifacts/samples/large-body.md:10` |
| 4.2 | The body says jq wrapper tests keep each refusal reachable | [SOURCE] | `./artifacts/samples/large-body.md:11` |
| 4.3 | The body says a static test fails when a growing value is given to jq as --arg or --argjson again, checked with the old defects put back on a copy | [SOURCE] | `./artifacts/samples/large-body.md:12` |
| 4.4 | The body says the runbook check and its damage tests pin each added sentence and tie the catalogue ids to the seed paragraph | [SOURCE] | `./artifacts/samples/large-body.md:13` |
| 4.5 | The body says the full suite had 5 failures, of which one was caused by this change and then fixed, three fail the same way on a clean origin/integration and one wall-clock test passes alone | [SOURCE] | `./artifacts/samples/large-body.md:14` |
| 4.6 | The body marks one item unverified, namely that no script adds each row to the Project | [SOURCE] | `./artifacts/samples/large-body.md:20` |
| 4.7 | The body lists three deviations, which are the changed a6-baseline.md file that the plan did not list, the Tier C row names G01C to G15C and G17C, and the unverified Project step | [SOURCE] | `./artifacts/samples/large-body.md:18` to `./artifacts/samples/large-body.md:20` |
| 4.8 | The body says the pull request adds a static check and extends an existing runbook check and adds no gate or validator that generates or constrains agent output | [SOURCE] | `./artifacts/samples/large-body.md:22` to `./artifacts/samples/large-body.md:24` |
| 4.9 | No item is marked not run in the body, and the body reports 5 failures of the full suite with explanations | [SOURCE] | `./artifacts/samples/large-body.md:8` to `./artifacts/samples/large-body.md:14` |

## 5 Linked issues and whether the work finished the issue

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 5.1 | The body closes issue 1423 with a closing line and the pull request has the closing reference 1423 | [SOURCE] | `./artifacts/samples/large-body.md:26` and the field closingIssuesReferences of `./artifacts/samples/large-fetch.json` |
| 5.2 | Issue 1423 is CLOSED with state reason COMPLETED at 2026-12-17T03:04:10Z, one second after the merge, so the pull request finished its issue and a closing keyword is allowed | [SOURCE] | `gh issue view 1423 --repo IronbellyOrg/IronClaude --json number,title,state,closedAt,stateReason` read at 2026-12-17T07:37:24Z |
| 5.3 | The body also names issue 1267 as the parent of the rehearsal, and the fact sheet records no state for it | [NOT KNOWN] | `./artifacts/samples/large-body.md:3`, and no `gh issue view 1267` call was made |

## 6 What is not known

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 6.1 | How the body of pull request 1427 was created is not known | [NOT KNOWN] | `./artifacts/baseline.md:44` |
| 6.2 | Whether the three failures that the body says occur on a clean origin/integration still occur is not known | [NOT KNOWN] | `./artifacts/samples/large-body.md:14`, and no test was run for this sheet |
| 6.3 | The commit list of the pull request was not fetched, so a rendering has no commit subjects | [NOT KNOWN] | the fields requested in `./artifacts/samples/large-fetch.json` hold no commit list |
