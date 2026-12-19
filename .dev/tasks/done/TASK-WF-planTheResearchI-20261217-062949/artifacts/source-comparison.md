# Source comparison: maintained pull request templates and this repository's own issue forms (issue 961, Task 3)

## 1 How the sources were found and read

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | The web search of 2026-12-17 for well-maintained GitHub pull request template examples returned 10 results | [MEASURED] | Tavily search, query `well-maintained GitHub pull request template examples reviewer checklist`, depth advanced, 10 results requested |
| 1.2 | All 10 search results are blog or checklist pages and none is the template file of a project | [MEASURED] | result hosts gitmore.io, repowise.dev, axolo.co, mikatuo.com, screensnap.pro, luminousmen.com, dev-toolbox.tech, justinjbird.com, blog.pullnotifier.com and pullchecklist.com |
| 1.3 | The five public projects were picked by name as large, active projects that keep a template file | [JUDGMENT] | row 1.2 |
| 1.4 | No ranking of projects by review practice was run, so the five projects are examples and not a sample | [NOT KNOWN] | no search or fetch was run for a ranking |
| 1.5 | Each public template was read on 2026-12-17 from its raw file URL with the Tavily extract tool | [SOURCE] | `https://raw.githubusercontent.com/kubernetes/kubernetes/master/.github/PULL_REQUEST_TEMPLATE.md`, `https://raw.githubusercontent.com/django/django/main/.github/pull_request_template.md`, `https://raw.githubusercontent.com/home-assistant/core/dev/.github/PULL_REQUEST_TEMPLATE.md`, `https://raw.githubusercontent.com/numpy/numpy/main/.github/PULL_REQUEST_TEMPLATE.md` and `https://raw.githubusercontent.com/apache/airflow/main/.github/PULL_REQUEST_TEMPLATE.md` |
| 1.6 | Maintenance evidence for each public template is the commit history of its file, read on 2026-12-17 from the project's atom feed or, for Kubernetes, from the history page | [SOURCE] | rows 2.1 to 2.5 |
| 1.7 | File length was read in bytes from the size field of the GitHub contents endpoint, one call per file | [MEASURED] | `gh api repos/<owner>/<repo>/contents/<path> --jq .size` |
| 1.8 | Line counts of the public templates were not read, because the extract tool returns the text without line breaks | [NOT KNOWN] | the Tavily extract output of the five raw URLs |
| 1.9 | Commit dates from the GitHub commits endpoint were not read, because the launch guard refused the call, so the dates come from the atom feeds and the history page | [NOT KNOWN] | the refused call `gh api repos/kubernetes/kubernetes/commits?path=.github/PULL_REQUEST_TEMPLATE.md --jq .[0].commit.committer.date` |
| 1.10 | The Kubernetes atom feed could not be fetched, so the Kubernetes date is known to the day only, from the history page | [NOT KNOWN] | `https://github.com/kubernetes/kubernetes/commits/master/.github/PULL_REQUEST_TEMPLATE.md.atom` returned `Error fetching content` |
| 1.11 | The message of Kubernetes commit 06bf5ee was not read, because its commit page returned a GitHub 404 page, so the reason for removing the section is not known | [NOT KNOWN] | `https://github.com/kubernetes/kubernetes/commit/06bf5ee` |
| 1.12 | Any HTML comment text inside the public templates was not read, because the extract output carries headings and checklist text only | [NOT KNOWN] | the Tavily extract output of the five raw URLs |
| 1.13 | All five public template files have a last commit dated in 2026 | [MEASURED] | rows 2.1 to 2.5, counted by reading the year of each date |

## 2 Sources with link, read date and maintenance evidence

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 2.1 | The Kubernetes template at `https://github.com/kubernetes/kubernetes/blob/master/.github/PULL_REQUEST_TEMPLATE.md` was read on 2026-12-17 as the raw file of row 1.5 and its last commit is dated Sep 17, 2026 with the title GitHub: remove "Additional documentation" section from PR template | [SOURCE] | `https://github.com/kubernetes/kubernetes/commits/master/.github/PULL_REQUEST_TEMPLATE.md` |
| 2.2 | The Django template at `https://github.com/django/django/blob/main/.github/pull_request_template.md` was read on 2026-12-17 as the raw file of row 1.5 and its last commit is dated 2026-07-24T13:36:57Z with the title Improved wording in PR quality check messages | [SOURCE] | `https://github.com/django/django/commits/main/.github/pull_request_template.md.atom` |
| 2.3 | The Home Assistant template at `https://github.com/home-assistant/core/blob/dev/.github/PULL_REQUEST_TEMPLATE.md` was read on 2026-12-17 as the raw file of row 1.5 and its last commit is dated 2026-11-19T15:57:53Z with the title Add a developer tooling type of change to the PR template | [SOURCE] | `https://github.com/home-assistant/core/commits/dev/.github/PULL_REQUEST_TEMPLATE.md.atom` |
| 2.4 | The NumPy template at `https://github.com/numpy/numpy/blob/main/.github/PULL_REQUEST_TEMPLATE.md` was read on 2026-12-17 as the raw file of row 1.5 and its last commit is dated 2026-09-20T01:48:04Z with the title DOC: Remove Markdown link syntax from PR template | [SOURCE] | `https://github.com/numpy/numpy/commits/main/.github/PULL_REQUEST_TEMPLATE.md.atom` |
| 2.5 | The Airflow template at `https://github.com/apache/airflow/blob/main/.github/PULL_REQUEST_TEMPLATE.md` was read on 2026-12-17 as the raw file of row 1.5 and its last commit is dated 2026-07-19T22:13:19Z with the title Upgrade http to https in PR template | [SOURCE] | `https://github.com/apache/airflow/commits/main/.github/PULL_REQUEST_TEMPLATE.md.atom` |
| 2.6 | GitHub's documentation of pull request template mechanics at `https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository` was read on 2026-12-17 | [SOURCE] | the Tavily extract of that page |
| 2.7 | The date of the last update of the GitHub documentation page is not shown in the extracted text | [NOT KNOWN] | the Tavily extract of the page named in row 2.6 |
| 2.8 | The internal source is the three issue forms and the chooser config file under `.github/ISSUE_TEMPLATE/`, read on 2026-12-17, and their last commit is dated 2026-11-26T13:16:38Z in commit de9f6540f | [SOURCE] | `git log -1 --format='%cI %h' -- .github/ISSUE_TEMPLATE` |
| 2.9 | For comparison the incumbent pull request template last changed at 2026-12-13T03:04:36Z in commit f10fd8e80 | [SOURCE] | `git log -1 --format='%cI %h' -- .github/PULL_REQUEST_TEMPLATE.md` |

## 3 Length

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 3.1 | The Kubernetes template is 2696 bytes long | [MEASURED] | `gh api repos/kubernetes/kubernetes/contents/.github/PULL_REQUEST_TEMPLATE.md --jq .size` |
| 3.2 | The Django template is 1787 bytes long | [MEASURED] | `gh api repos/django/django/contents/.github/pull_request_template.md --jq .size` |
| 3.3 | The Home Assistant template is 5234 bytes long | [MEASURED] | `gh api repos/home-assistant/core/contents/.github/PULL_REQUEST_TEMPLATE.md --jq .size` |
| 3.4 | The NumPy template is 1649 bytes long | [MEASURED] | `gh api repos/numpy/numpy/contents/.github/PULL_REQUEST_TEMPLATE.md --jq .size` |
| 3.5 | The Airflow template is 2243 bytes long | [MEASURED] | `gh api repos/apache/airflow/contents/.github/PULL_REQUEST_TEMPLATE.md --jq .size` |
| 3.6 | The incumbent template is 72 lines and 2763 bytes long | [MEASURED] | `wc -l .github/PULL_REQUEST_TEMPLATE.md` and `wc -c .github/PULL_REQUEST_TEMPLATE.md` |
| 3.7 | The three internal issue forms and the chooser config file hold 138 lines and 4185 bytes in total | [MEASURED] | `wc -l .github/ISSUE_TEMPLATE/*` and `cat .github/ISSUE_TEMPLATE/*.yml` counted with `wc -c` |

## 4 Reviewer aids each source uses

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 4.1 | The Kubernetes template asks for the type of PR, what the PR does and why it is needed, the related issues, special notes for the reviewer, whether it introduces a user-facing change with a release-note block, and an AI usage disclosure | [SOURCE] | the raw file named in row 1.5 |
| 4.2 | The Django template asks for a Trac ticket number, a branch description, a required AI assistance disclosure with two boxes, and a nine-box checklist on guidelines, no security disclosure, target branch, commit message form, no automated AI review, the Trac flag, tests, docs with release notes, and screenshots in light and dark modes | [SOURCE] | the raw file named in row 1.5 |
| 4.3 | The Home Assistant template asks for a breaking change note, the proposed change, one of eight change types, additional information with a fixes line, a related-issue line and links to documentation and frontend pull requests, a nine-box checklist, conditional checklists for exposed configuration, device communication and dependencies, and a box for having reviewed two other open pull requests | [SOURCE] | the raw file named in row 1.5 |
| 4.4 | The NumPy template asks for a PR summary, a first-time contributor introduction and an AI disclosure | [SOURCE] | the raw file named in row 1.5 |
| 4.5 | The Airflow template asks whether generative AI tooling was used and lists four guideline lines on the pull request guidelines, a proposal for fundamental changes, dependency license compliance and a newsfragment for significant user-facing changes | [SOURCE] | the raw file named in row 1.5 |
| 4.6 | GitHub's documentation says a template may sit in the repository root, in `docs/` or in `.github/`, that several templates can sit in a `PULL_REQUEST_TEMPLATE/` subdirectory and are chosen with the `template` query parameter, and that templates are available once merged into the default branch | [SOURCE] | the page named in row 2.6 |
| 4.7 | The internal bug form asks for a required operating system, an optional version and a required Details field with a short summary and reproduction steps | [SOURCE] | `.github/ISSUE_TEMPLATE/bug_report.yml:17-56` |
| 4.8 | The internal feature form asks for a required problem, a required proposed solution where `solution unknown` is a valid answer, alternatives, the skill command or agent concerned, what the reuse search returned with `search not available because ...` as a valid answer, and the known callers with `not known` as a valid answer | [SOURCE] | `.github/ISSUE_TEMPLATE/feature_request.yml:17-65` |
| 4.9 | The internal Other form asks for one required Details field with a short summary, and the config file turns blank issues off | [SOURCE] | `.github/ISSUE_TEMPLATE/other.yml:10-16` and `.github/ISSUE_TEMPLATE/config.yml:1` |
| 4.10 | Four of the five public templates carry an AI disclosure prompt, namely Kubernetes, Django, NumPy and Airflow | [MEASURED] | counted from rows 4.1, 4.2, 4.4 and 4.5 |
| 4.11 | Three of the five public templates carry a linked-issue slot, namely Kubernetes, Django and Home Assistant | [MEASURED] | counted from rows 4.1, 4.2 and 4.3 |

## 5 What the commit histories show

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 5.1 | Django changed its template on 2026-03-25 to clarify the N/A usage for typo fixes | [SOURCE] | commit f6167b8 in `https://github.com/django/django/commits/main/.github/pull_request_template.md.atom` |
| 5.2 | Django added the AI assistance disclosure on 2026-01-08 and discouraged automated AI reviews on 2026-03-12 | [SOURCE] | commits 4f580c4 and 3180ddb in `https://github.com/django/django/commits/main/.github/pull_request_template.md.atom` |
| 5.3 | Home Assistant began requiring a diff for dependency bumps on 2026-01-26 and added the developer tooling change type on 2026-11-19 | [SOURCE] | commits f4f25b3 and 9f5f975 in `https://github.com/home-assistant/core/commits/dev/.github/PULL_REQUEST_TEMPLATE.md.atom` |
| 5.4 | NumPy added the first-time contributor introduction on 2026-03-11 so that new contributors build a circle of trust | [SOURCE] | commit d7f2450 in `https://github.com/numpy/numpy/commits/main/.github/PULL_REQUEST_TEMPLATE.md.atom` |
| 5.5 | Airflow asked for before and after screenshots for UI changes on 2026-06-10 | [SOURCE] | commit 44f03af in `https://github.com/apache/airflow/commits/main/.github/PULL_REQUEST_TEMPLATE.md.atom` |
| 5.6 | Kubernetes added the AI usage disclosure on Aug 12, 2026 and removed the Additional documentation section on Sep 17, 2026 | [SOURCE] | `https://github.com/kubernetes/kubernetes/commits/master/.github/PULL_REQUEST_TEMPLATE.md` |
| 5.7 | The incumbent template names none of Trac, newsfragment, AIP or license | [MEASURED] | `grep -ciE 'trac\|newsfragment\|AIP\|licen[cs]e' .github/PULL_REQUEST_TEMPLATE.md` printed 0, with each pipe escaped here only for the table cell |

## 6 Which aids fit this repository and which do not

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 6.1 | Kubernetes fits for its scope, issue and reviewer-notes prompts, which the incumbent holds as a bare Summary, a pre-filled Closes # and a last Notes section, and does not fit for its release-note block and type list | [JUDGMENT] | `./artifacts/baseline.md:18`, `./artifacts/baseline.md:20`, `./artifacts/baseline.md:29` and row 4.1 |
| 6.2 | Django fits for its explicit tests and docs boxes and its N/A clarification, and does not fit for its Trac ticket, Trac flag and AI review rules, which depend on a tracker of its own project | [JUDGMENT] | `./artifacts/baseline.md:24`, rows 4.2, 5.1 and 5.7 |
| 6.3 | Home Assistant fits for its fixes and related-issue pair, its breaking change prompt and its conditional checklists, and does not fit for the two-open-pull-requests box, which needs a large queue of outside contributors | [JUDGMENT] | `./artifacts/baseline.md:72`, `./artifacts/baseline.md:24` and row 4.3 |
| 6.4 | NumPy fits for its short PR summary and does not fit for its first-time contributor introduction, because the incumbent tells new team members to file an issue and not to open a pull request that changes a skill, command or agent | [JUDGMENT] | `./artifacts/baseline.md:21` and row 4.4 |
| 6.5 | Airflow fits for its screenshots-for-UI prompt, which the incumbent already holds as a Screenshots section, and does not fit for its proposal, license and newsfragment lines, which depend on processes of its own project | [JUDGMENT] | `./artifacts/baseline.md:28`, rows 4.5, 5.5 and 5.7 |
| 6.6 | GitHub's mechanics fit for a single template file in `.github/`, and several template files do not fit because the `template` query parameter must be typed into the pull request address while the automated path passes a body | [JUDGMENT] | `./artifacts/baseline.md:35`, `./artifacts/baseline.md:40` and row 4.6 |
| 6.7 | The internal issue forms fit best, because their wording of explicit unknowns such as `solution unknown`, `not known` and `search not available because ...` can be reused and the repository already approved it | [JUDGMENT] | row 4.8, `./artifacts/baseline.md:71` and `./artifacts/issue-template-conventions.md:27` |

## 7 Reviewer aids carried into the variants

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 7.1 | Carry a one-sentence scope line at the top of the body, because Kubernetes, Home Assistant and NumPy each open with a summary of what the change does and why | [JUDGMENT] | rows 4.1, 4.3, 4.4 and `./artifacts/baseline.md:18` |
| 7.2 | Carry a note to the reviewer about what to look at first and place it before the checklist, because the incumbent Notes section comes last | [JUDGMENT] | row 4.1 and `./artifacts/baseline.md:29` |
| 7.3 | Carry a related-issue slot that offers a closing reference and a non-closing reference side by side, because the incumbent pre-fills only Closes # and so can close unfinished work | [JUDGMENT] | row 4.3, `./artifacts/baseline.md:20` and `./artifacts/baseline.md:72` |
| 7.4 | Carry a short breaking-change prompt near the top of the expanded path, because the incumbent asks about breaking changes at line 54 inside the Security group | [JUDGMENT] | row 4.3 and `.github/PULL_REQUEST_TEMPLATE.md:54` |
| 7.5 | Carry a verification prompt that separates what ran, what did not run and why, because the incumbent Testing Methods prompt asks how to verify the pull request works and not what did not run | [JUDGMENT] | row 4.8 and `./artifacts/baseline.md:27` |
| 7.6 | Carry the explicit-unknown wording of the internal forms into the verification and risk prompts, because it is already approved in this repository | [JUDGMENT] | row 4.8 |
| 7.7 | Carry the shape of Home Assistant's conditional checklists, a prompt that appears only for a kind of change, as the expanded path of the size-aware variant, and leave its items behind | [JUDGMENT] | row 4.3 |

## 8 Conventions rejected

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 8.1 | Reject type-of-change checkbox lists, because the incumbent already asks for Conventional Commits types at line 36 | [JUDGMENT] | rows 4.1, 4.3 and `.github/PULL_REQUEST_TEMPLATE.md:36` |
| 8.2 | Reject a release-note block, because no reader of such a block was found in the files read for this task | [JUDGMENT] | row 4.1 |
| 8.3 | Reject an AI usage disclosure in the variants, because it serves each project's own policy and no policy of this repository was read in this task | [JUDGMENT] | row 4.10 |
| 8.4 | Reject a first-time contributor introduction, because the incumbent tells new team members to file an issue and not to open a pull request that changes a skill, command or agent | [JUDGMENT] | row 4.4 and `./artifacts/baseline.md:21` |
| 8.5 | Reject a box for having reviewed two other open pull requests, because the incumbent asks for an approving review from a second person at line 48 | [JUDGMENT] | row 4.3 and `./artifacts/baseline.md:24` |
| 8.6 | Reject tracker and process boxes such as a Trac ticket, a proposal reference, license compliance and a newsfragment, because each depends on a system of its own project | [JUDGMENT] | rows 4.2, 4.5 and 5.7 |
| 8.7 | Reject several template files chosen by the `template` query parameter, so keep one file that holds a short path and an expanded path | [JUDGMENT] | rows 4.6 and 6.6 |
