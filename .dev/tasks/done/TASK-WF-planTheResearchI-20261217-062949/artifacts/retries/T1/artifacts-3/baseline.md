# Baseline of the incumbent pull request template (issue 961, Task 1)

## 1 Version and counts

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.0 | The four tags used in this file, written in square brackets in the Tag column, are MEASURED, JUDGMENT, SOURCE and NOT KNOWN | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:21` |
| 1.1 | The repository commit of this worktree is `acc38359bd2cfb771bddab09a445ef3c9061fb70` | [MEASURED] | `git rev-parse HEAD` |
| 1.2 | The template file `.github/PULL_REQUEST_TEMPLATE.md` has 72 lines | [MEASURED] | `wc -l .github/PULL_REQUEST_TEMPLATE.md` |
| 1.3 | The template holds 19 checkbox lines | [MEASURED] | `grep -cE '^- \[ \]' .github/PULL_REQUEST_TEMPLATE.md` |
| 1.4 | The four checklist groups hold 4, 9, 3 and 3 checkbox lines at lines 33-36, 40-48, 52-54 and 58-60 | [MEASURED] | `grep -nE '^- \[ \]' .github/PULL_REQUEST_TEMPLATE.md` |

## 2 Section map

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 2.1 | Line 1 holds the title `# Pull Request` | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:1` |
| 2.2 | Lines 3-5 hold the section `## Summary` with a comment placeholder | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:3-5` |
| 2.3 | Lines 7-10 hold the section `## Changes` with a comment placeholder and an empty bullet | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:7-10` |
| 2.4 | Lines 12-15 hold the section `## Related Issues`, and line 15 pre-fills `Closes #` | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:12-15` |
| 2.5 | Lines 17-27 hold the section `## Skill, command or agent changes (not available yet)` | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:17-27` |
| 2.6 | Line 29 holds the heading `## Checklist` | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:29` |
| 2.7 | Lines 31-36 hold the group `### Git Workflow`, which has the workflow line at 33 and the rebase line at 35 | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:31-36` |
| 2.8 | Lines 38-48 hold the group `### Code Quality`, which has the ledger line at 44, the launch-contexts line at 45, the real-host line at 46 and the second-person-review line at 48 | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:38-48` |
| 2.9 | Lines 50-54 hold the group `### Security` | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:50-54` |
| 2.10 | Lines 56-60 hold the group `### Documentation` | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:56-60` |
| 2.11 | Lines 62-64 hold the section `## Testing Methods` with a comment placeholder | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:62-64` |
| 2.12 | Lines 66-68 hold the section `## Screenshots (if applicable)` with a comment placeholder | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:66-68` |
| 2.13 | Lines 70-72 hold the section `## Notes` with a comment placeholder | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:70-72` |

## 3 How the template is filled

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 3.1 | GitHub shows `.github/PULL_REQUEST_TEMPLATE.md` on new pull requests | [SOURCE] | `docs/developer-guide/contributing-code.md:221` |
| 3.2 | The contributing guide calls the example below its link an illustration only | [SOURCE] | `docs/developer-guide/contributing-code.md:219-221` |
| 3.3 | The PR-submit parser declares the field `body` as an optional string with the default None | [SOURCE] | `src/superclaude/pr_submit/fsm.py:82` |
| 3.4 | The PR-submit parser adds the argument `--body` | [SOURCE] | `src/superclaude/pr_submit/fsm.py:119` |
| 3.5 | The PR-submit parser passes `body=ns.body` on unchanged | [SOURCE] | `src/superclaude/pr_submit/fsm.py:173` |
| 3.6 | The PR-submit protocol opens the pull request with `gh pr create --repo "$REPO" --base <base> --head <head> --title "..." --body "..."`, a plain supplied body | [SOURCE] | `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:323` |
| 3.7 | The command contract lists `--body` as pull request context | [SOURCE] | `src/superclaude/commands/pr-submit.md:26` |
| 3.8 | No template-loading step was found in the three PR-submit files | [MEASURED] | `grep -rn PULL_REQUEST_TEMPLATE src/superclaude/commands/pr-submit.md src/superclaude/skills/sc-pr-submit-protocol/SKILL.md src/superclaude/pr_submit/fsm.py` (no match, exit status 1) |
| 3.9 | The 2026-12-16 scan on issue 956 says `Not verified: how #951 to #953 were actually created` | [SOURCE] | `gh issue view 956 --repo IronbellyOrg/IronClaude --comments` |
| 3.10 | How the three example pull requests were created is not known | [NOT KNOWN] | `gh issue view 956 --repo IronbellyOrg/IronClaude --comments` |

## 4 Issues 956 and 958

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 4.1 | Issue 956 is CLOSED at 2026-12-17T03:24:25Z with state reason NOT_PLANNED | [SOURCE] | `gh issue view 956 --repo IronbellyOrg/IronClaude --json state,closedAt,stateReason` |
| 4.2 | Issue 956 has 4 comments and the last one is the relevancy scan of 2026-12-16T22:49:28Z, so no closing comment exists | [SOURCE] | `gh issue view 956 --repo IronbellyOrg/IronClaude --json comments --jq '.comments[-1].createdAt'` |
| 4.3 | The 2026-12-16 scan on issue 956 says `No fix has landed` and that `--body` is still passed through as given | [SOURCE] | `gh issue view 956 --repo IronbellyOrg/IronClaude --comments` |
| 4.4 | Issue 958 is CLOSED at 2026-12-17T03:24:52Z with state reason NOT_PLANNED | [SOURCE] | `gh issue view 958 --repo IronbellyOrg/IronClaude --json state,closedAt,stateReason` |
| 4.5 | Issue 958 has 3 comments and the last one is the relevancy scan of 2026-12-16T22:49:29Z, so no closing comment exists | [SOURCE] | `gh issue view 958 --repo IronbellyOrg/IronClaude --json comments --jq '.comments[-1].createdAt'` |
| 4.6 | The 2026-12-16 scan on issue 958 says that no investigation result has been posted yet | [SOURCE] | `gh issue view 958 --repo IronbellyOrg/IronClaude --comments` |
| 4.7 | Closure alone does not show an implemented formatter | [JUDGMENT] | rows 4.1 and 4.4 |
| 4.8 | Issue 956 is a separate formatter report and this research implements no formatter | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:19` |
| 4.9 | Issue 958 is related context only and is not part of the acceptance text | [SOURCE] | `.dev/issues/961/issue-summary.md:26` |

## 5 Must-survive requirements

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 5.1 | The base-branch test reads the phrase `rebased onto` followed by `origin/<branch>` in backticks from the template, and the template has it at line 35 | [SOURCE] | `tests/core/test_default_branch_agreement.py:17-29` and `.github/PULL_REQUEST_TEMPLATE.md:35` |
| 5.2 | The launch-contexts test needs exactly one line that starts `- [ ] Launch contexts:` and holds `LC- row`, `works`, `not run`, `issue #N`, `not applicable` and `evidence`, and the template has it at line 45 | [SOURCE] | `tests/core/test_pr_template_launch_contexts.py:13-23` and `.github/PULL_REQUEST_TEMPLATE.md:45` |
| 5.3 | The real-host test needs exactly one line that starts `- [ ] Any changed command that reads live Orca or ledger data` and holds `read-only`, `real host`, `output pasted` and `not applicable`, and the template has it at line 46 | [SOURCE] | `tests/core/test_pr_template_launch_contexts.py:26-31` and `.github/PULL_REQUEST_TEMPLATE.md:46` |
| 5.4 | The workflow requires the heading `## Generator-Constraint Considered` in the pull request body when a pull request touches `**/gates.py`, `**/structural_checkers.py` or `**/*_validator.py` | [SOURCE] | `.github/workflows/contract3-generator-constraint-lint.yml:22-29` and `.github/workflows/contract3-generator-constraint-lint.yml:38-47` |
| 5.5 | The unavailable-contribution section sits at lines 17-27 of the template | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:17-27` |
| 5.6 | The template offers `not applicable` at line 21 and `not run` and `not applicable` at lines 45 and 46 | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:21`, `.github/PULL_REQUEST_TEMPLATE.md:45`, `.github/PULL_REQUEST_TEMPLATE.md:46` |
| 5.7 | The template pre-fills `Closes #` at line 15 and offers no non-closing alternative | [SOURCE] | `.github/PULL_REQUEST_TEMPLATE.md:15` |

## 6 Test run on the incumbent

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 6.1 | The two template test files report `3 passed in 2.82s` | [MEASURED] | `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -v` |
| 6.2 | The test `test_base_branch_is_the_same_everywhere` PASSED | [MEASURED] | `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -v` |
| 6.3 | The test `test_launch_contexts_line_names_results_and_evidence` PASSED | [MEASURED] | `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -v` |
| 6.4 | The test `test_real_host_line_asks_for_a_read_only_run_with_output` PASSED | [MEASURED] | `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -v` |
