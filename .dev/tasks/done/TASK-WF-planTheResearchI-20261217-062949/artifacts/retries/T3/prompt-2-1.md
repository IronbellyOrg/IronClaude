205986ba50c7b1d60938b329369ce6df2e147225
Review one task for spec compliance.

Task brief: ## Task 3: Write the source comparison

Depends on: Task 1

Create `./artifacts/source-comparison.md`. Use web search first (Tavily, then extract the page of each likely source to read it) to find at least four maintained public pull request templates and GitHub's own documentation of template mechanics, and add this repository's own issue templates under `.github/ISSUE_TEMPLATE/` as the internal approved source. Do not take a source from memory: record for each one its link, the date it was read, evidence that it is maintained (last commit date of the template file), its length, the reviewer aids it uses (for example a scope or "what does this change" prompt, a verification or "how was this tested" prompt, a linked-issue convention, release-note or risk prompts), and which of those fit or do not fit this repository, citing the baseline in `./artifacts/baseline.md`. Close with a short list of reviewer aids worth testing in the variants and a list of conventions that do not fit (for example ones that need a process this repository does not have).
Acceptance criteria (ids):
T3.AC1: `./artifacts/source-comparison.md` has at least four public sources with link, read date and maintenance evidence, plus the internal issue-template source, each row tagged `[SOURCE]`.
T3.AC2: A separate section lists the reviewer aids carried into the variants and the conventions rejected, each with a one-line reason tagged `[JUDGMENT]`.
T3.AC3: Anything that could not be read or confirmed is recorded as `[NOT KNOWN]` with the search or fetch that failed.
Global constraints: - Research only. Do not edit `.github/PULL_REQUEST_TEMPLATE.md`, any test, any file under `src/` or `docs/`, or any old PR. No rollout, no formatter implementation (issue 956 is a separate formatter report), and no workflow-enforcement work. Issue 958 stays out of the recommendation's acceptance text; it may be named only under related issues.
- Make no commit, push or pull request, and post no comment on any issue or PR: the coordinator posts the recommendation. GitHub access is read-only and always names the repository, for example `gh pr view 951 --repo IronbellyOrg/IronClaude`. Never touch the SuperClaude upstream repository.
- Every file this plan produces lives under `./artifacts/` in this package. Each claim in them carries one tag: `[MEASURED]` (counted by a stated procedure), `[JUDGMENT]` (reviewer opinion), `[SOURCE]` (quoted from a linked source or file with path and line) or `[NOT KNOWN]`. Measurements and judgments never share a table cell or sentence.
- The incumbent baseline is the template at the repository commit recorded in Task 1, and PR 951 is rendered from its current body fetched live (its body can change without a new commit); say which version was used.
- Wording that any variant keeps or changes must account for the three existing checks: the base-branch test (it reads the phrase "rebased onto" followed by the integration branch in backticks), the two launch-context and real-host checklist-line tests (each line must exist exactly once and contain its named words), and the Generator-Constraint Considered heading workflow (it reads the PR body, not the template).
- A PR-size rule is not shipped anywhere: the issue-tier factors are not a PR-size selector. Any size-aware variant states its own rule and labels it a proposal.
- Public source choices, the PR-size rule and reviewer results are not known in advance; record `[NOT KNOWN]` rather than guess. Do not print or save secrets.
Start sha: 205986ba50c7b1d60938b329369ce6df2e147225
Diff against the start snapshot: the task's touched files (all new, untracked files; each is shown in full, as `git diff --no-index` would for a new file): .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/source-comparison.md. The full text of these files as written is in /tmp/reflect-961/review/T3-2-1-diff.txt (Read it). Codegraph context: index_state=fresh checked_at=2026-12-17T06:36:06Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-961 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-961; call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the touched files are new Markdown research files that no code imports, so no dependent outside the touched set was found.
Delta diff from the previous reviewed tree (empty on the first review): --- /tmp/reflect-961/review/T3-old1.md	2026-12-17 07:24:01.851061867 +0000
+++ .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/source-comparison.md	2026-12-17 07:23:35.855488171 +0000
@@ -6,7 +6,7 @@
 |---|---|---|---|
 | 1.1 | The web search of 2026-12-17 for well-maintained GitHub pull request template examples returned 10 results | [MEASURED] | Tavily search, query `well-maintained GitHub pull request template examples reviewer checklist`, depth advanced, 10 results requested |
 | 1.2 | All 10 search results are blog or checklist pages and none is the template file of a project | [MEASURED] | result hosts gitmore.io, repowise.dev, axolo.co, mikatuo.com, screensnap.pro, luminousmen.com, dev-toolbox.tech, justinjbird.com, blog.pullnotifier.com and pullchecklist.com |
-| 1.3 | The five public projects were picked by name as large, active projects that keep a template file, since the search returned no project template | [JUDGMENT] | row 1.2 |
+| 1.3 | The five public projects were picked by name as large, active projects that keep a template file | [JUDGMENT] | row 1.2 |
 | 1.4 | No ranking of projects by review practice was run, so the five projects are examples and not a sample | [NOT KNOWN] | no search or fetch was run for a ranking |
 | 1.5 | Each public template was read on 2026-12-17 from its raw file URL with the Tavily extract tool | [SOURCE] | `https://raw.githubusercontent.com/kubernetes/kubernetes/master/.github/PULL_REQUEST_TEMPLATE.md`, `https://raw.githubusercontent.com/django/django/main/.github/pull_request_template.md`, `https://raw.githubusercontent.com/home-assistant/core/dev/.github/PULL_REQUEST_TEMPLATE.md`, `https://raw.githubusercontent.com/numpy/numpy/main/.github/PULL_REQUEST_TEMPLATE.md` and `https://raw.githubusercontent.com/apache/airflow/main/.github/PULL_REQUEST_TEMPLATE.md` |
 | 1.6 | Maintenance evidence for each public template is the commit history of its file, read on 2026-12-17 from the project's atom feed or, for Kubernetes, from the history page | [SOURCE] | rows 2.1 to 2.5 |
@@ -29,7 +29,7 @@
 | 2.5 | The Airflow template at `https://github.com/apache/airflow/blob/main/.github/PULL_REQUEST_TEMPLATE.md` was read on 2026-12-17 as the raw file of row 1.5 and its last commit is dated 2026-07-19T22:13:19Z with the title Upgrade http to https in PR template | [SOURCE] | `https://github.com/apache/airflow/commits/main/.github/PULL_REQUEST_TEMPLATE.md.atom` |
 | 2.6 | GitHub's documentation of pull request template mechanics at `https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository` was read on 2026-12-17 | [SOURCE] | the Tavily extract of that page |
 | 2.7 | The date of the last update of the GitHub documentation page is not shown in the extracted text | [NOT KNOWN] | the Tavily extract of the page named in row 2.6 |
-| 2.8 | The internal source is the four issue forms under `.github/ISSUE_TEMPLATE/`, read on 2026-12-17, and their last commit is dated 2026-11-26T13:16:38Z in commit de9f6540f | [SOURCE] | `git log -1 --format='%cI %h' -- .github/ISSUE_TEMPLATE` |
+| 2.8 | The internal source is the three issue forms and the chooser config file under `.github/ISSUE_TEMPLATE/`, read on 2026-12-17, and their last commit is dated 2026-11-26T13:16:38Z in commit de9f6540f | [SOURCE] | `git log -1 --format='%cI %h' -- .github/ISSUE_TEMPLATE` |
 | 2.9 | For comparison the incumbent pull request template last changed at 2026-12-13T03:04:36Z in commit f10fd8e80 | [SOURCE] | `git log -1 --format='%cI %h' -- .github/PULL_REQUEST_TEMPLATE.md` |
 
 ## 3 Length
@@ -42,7 +42,7 @@
 | 3.4 | The NumPy template is 1649 bytes long | [MEASURED] | `gh api repos/numpy/numpy/contents/.github/PULL_REQUEST_TEMPLATE.md --jq .size` |
 | 3.5 | The Airflow template is 2243 bytes long | [MEASURED] | `gh api repos/apache/airflow/contents/.github/PULL_REQUEST_TEMPLATE.md --jq .size` |
 | 3.6 | The incumbent template is 72 lines and 2763 bytes long | [MEASURED] | `wc -l .github/PULL_REQUEST_TEMPLATE.md` and `wc -c .github/PULL_REQUEST_TEMPLATE.md` |
-| 3.7 | The four internal issue forms hold 138 lines and 4185 bytes in total | [MEASURED] | `wc -l .github/ISSUE_TEMPLATE/*` and `cat .github/ISSUE_TEMPLATE/*.yml` counted with `wc -c` |
+| 3.7 | The three internal issue forms and the chooser config file hold 138 lines and 4185 bytes in total | [MEASURED] | `wc -l .github/ISSUE_TEMPLATE/*` and `cat .github/ISSUE_TEMPLATE/*.yml` counted with `wc -c` |
 
 ## 4 Reviewer aids each source uses
 
@@ -76,23 +76,23 @@
 
 | # | Claim | Tag | Evidence |
 |---|---|---|---|
-| 6.1 | Kubernetes fits for its scope, issue and reviewer-notes prompts, which the incumbent holds only as a bare Summary, a pre-filled Closes # and a last Notes section, and does not fit for its release-note block and type list | [JUDGMENT] | `./artifacts/baseline.md:18`, `./artifacts/baseline.md:20`, `./artifacts/baseline.md:29` and row 4.1 |
-| 6.2 | Django fits for its explicit tests and docs boxes and its N/A clarification, and does not fit for its Trac ticket, Trac flag and AI review rules, which depend on a tracker the incumbent does not name | [JUDGMENT] | `./artifacts/baseline.md:24`, rows 4.2, 5.1 and 5.7 |
+| 6.1 | Kubernetes fits for its scope, issue and reviewer-notes prompts, which the incumbent holds as a bare Summary, a pre-filled Closes # and a last Notes section, and does not fit for its release-note block and type list | [JUDGMENT] | `./artifacts/baseline.md:18`, `./artifacts/baseline.md:20`, `./artifacts/baseline.md:29` and row 4.1 |
+| 6.2 | Django fits for its explicit tests and docs boxes and its N/A clarification, and does not fit for its Trac ticket, Trac flag and AI review rules, which depend on a tracker of its own project | [JUDGMENT] | `./artifacts/baseline.md:24`, rows 4.2, 5.1 and 5.7 |
 | 6.3 | Home Assistant fits for its fixes and related-issue pair, its breaking change prompt and its conditional checklists, and does not fit for the two-open-pull-requests box, which needs a large queue of outside contributors | [JUDGMENT] | `./artifacts/baseline.md:72`, `./artifacts/baseline.md:24` and row 4.3 |
 | 6.4 | NumPy fits for its short PR summary and does not fit for its first-time contributor introduction, because the incumbent tells new team members to file an issue and not to open a pull request that changes a skill, command or agent | [JUDGMENT] | `./artifacts/baseline.md:21` and row 4.4 |
-| 6.5 | Airflow fits for its screenshots-for-UI prompt, which the incumbent already holds as a Screenshots section, and does not fit for its proposal, license and newsfragment lines, which depend on processes the incumbent does not name | [JUDGMENT] | `./artifacts/baseline.md:28`, rows 4.5, 5.5 and 5.7 |
+| 6.5 | Airflow fits for its screenshots-for-UI prompt, which the incumbent already holds as a Screenshots section, and does not fit for its proposal, license and newsfragment lines, which depend on processes of its own project | [JUDGMENT] | `./artifacts/baseline.md:28`, rows 4.5, 5.5 and 5.7 |
 | 6.6 | GitHub's mechanics fit for a single template file in `.github/`, and several template files do not fit because the `template` query parameter must be typed into the pull request address while the automated path passes a body | [JUDGMENT] | `./artifacts/baseline.md:35`, `./artifacts/baseline.md:40` and row 4.6 |
-| 6.7 | The internal issue forms fit best, because their wording of explicit unknowns such as `solution unknown`, `not known` and `search not available because ...` can be reused and the repository already approved it | [JUDGMENT] | row 4.8 and `./artifacts/issue-template-conventions.md:27` |
+| 6.7 | The internal issue forms fit best, because their wording of explicit unknowns such as `solution unknown`, `not known` and `search not available because ...` can be reused and the repository already approved it | [JUDGMENT] | row 4.8, `./artifacts/baseline.md:71` and `./artifacts/issue-template-conventions.md:27` |
 
 ## 7 Reviewer aids carried into the variants
 
 | # | Claim | Tag | Evidence |
 |---|---|---|---|
-| 7.1 | Carry a one-sentence scope line at the top of the body, because Kubernetes, Home Assistant and NumPy all open with the summary of what the change does and why | [JUDGMENT] | rows 4.1, 4.3, 4.4 and `./artifacts/baseline.md:18` |
+| 7.1 | Carry a one-sentence scope line at the top of the body, because Kubernetes, Home Assistant and NumPy each open with a summary of what the change does and why | [JUDGMENT] | rows 4.1, 4.3, 4.4 and `./artifacts/baseline.md:18` |
 | 7.2 | Carry a note to the reviewer about what to look at first and place it before the checklist, because the incumbent Notes section comes last | [JUDGMENT] | row 4.1 and `./artifacts/baseline.md:29` |
 | 7.3 | Carry a related-issue slot that offers a closing reference and a non-closing reference side by side, because the incumbent pre-fills only Closes # and so can close unfinished work | [JUDGMENT] | row 4.3, `./artifacts/baseline.md:20` and `./artifacts/baseline.md:72` |
-| 7.4 | Carry a short breaking-change prompt near the top of the expanded path, because the incumbent asks about breaking changes only at line 54 inside the Security group | [JUDGMENT] | row 4.3 and `.github/PULL_REQUEST_TEMPLATE.md:54` |
-| 7.5 | Carry a verification prompt that separates what ran, what did not run and why, because the incumbent Testing Methods section holds one comment line | [JUDGMENT] | row 4.8 and `./artifacts/baseline.md:27` |
+| 7.4 | Carry a short breaking-change prompt near the top of the expanded path, because the incumbent asks about breaking changes at line 54 inside the Security group | [JUDGMENT] | row 4.3 and `.github/PULL_REQUEST_TEMPLATE.md:54` |
+| 7.5 | Carry a verification prompt that separates what ran, what did not run and why, because the incumbent Testing Methods prompt asks how to verify the pull request works and not what did not run | [JUDGMENT] | row 4.8 and `./artifacts/baseline.md:27` |
 | 7.6 | Carry the explicit-unknown wording of the internal forms into the verification and risk prompts, because it is already approved in this repository | [JUDGMENT] | row 4.8 |
 | 7.7 | Carry the shape of Home Assistant's conditional checklists, a prompt that appears only for a kind of change, as the expanded path of the size-aware variant, and leave its items behind | [JUDGMENT] | row 4.3 |
 
@@ -104,6 +104,6 @@
 | 8.2 | Reject a release-note block, because no reader of such a block was found in the files read for this task | [JUDGMENT] | row 4.1 |
 | 8.3 | Reject an AI usage disclosure in the variants, because it serves each project's own policy and no policy of this repository was read in this task | [JUDGMENT] | row 4.10 |
 | 8.4 | Reject a first-time contributor introduction, because the incumbent tells new team members to file an issue and not to open a pull request that changes a skill, command or agent | [JUDGMENT] | row 4.4 and `./artifacts/baseline.md:21` |
-| 8.5 | Reject a box for having reviewed two other open pull requests, because the incumbent asks for one approving review from a second person at line 48 | [JUDGMENT] | row 4.3 and `./artifacts/baseline.md:24` |
-| 8.6 | Reject tracker and process boxes such as a Trac ticket, a proposal reference, license compliance and a newsfragment, because the incumbent names none of those systems | [JUDGMENT] | rows 4.2, 4.5 and 5.7 |
+| 8.5 | Reject a box for having reviewed two other open pull requests, because the incumbent asks for an approving review from a second person at line 48 | [JUDGMENT] | row 4.3 and `./artifacts/baseline.md:24` |
+| 8.6 | Reject tracker and process boxes such as a Trac ticket, a proposal reference, license compliance and a newsfragment, because each depends on a system of its own project | [JUDGMENT] | rows 4.2, 4.5 and 5.7 |
 | 8.7 | Reject several template files chosen by the `template` query parameter, so keep one file that holds a short path and an expanded path | [JUDGMENT] | rows 4.6 and 6.6 |
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/source-comparison.md:9 anchor="Measurements and judgments never share a table cell or sentence." chk=n,n,n,y family=tag-separation fix=In row 1.3, drop the clause "since the search returned no project template" and leave row 1.2 as the evidence; in row 7.5 (line 95), remove the count "holds one comment line" from the judgment sentence or move it to a separately tagged row first=A1 origin=new: Row 1.3 is tagged JUDGMENT but repeats in the same sentence the counted result of row 1.2, which is tagged MEASURED. Row 7.5 at line 95 also puts a count of the Testing Methods section (.github/PULL_REQUEST_TEMPLATE.md:62-64) inside a JUDGMENT reason.
F1.3 sev=blocking trigger=B2 ac=scope at=.github/ISSUE_TEMPLATE/config.yml:1 anchor=.github/ISSUE_TEMPLATE/config.yml:1 chk=n,y,n,n family=label-accuracy fix=Say "three issue forms and the template-chooser config file" in rows 2.8 and 3.7 (line 45) first=A1 origin=new: Rows 2.8 and 3.7 call .github/ISSUE_TEMPLATE/config.yml one of "four issue forms". That file holds only blank_issues_enabled: false and is a settings file, not a form; the forms are bug_report.yml, feature_request.yml and other.yml. The totals of 138 lines (56 + 65 + 16 + 1) and four files are right, so only the label is wrong.
F1.4 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/source-comparison.md:85 anchor="which of those fit or do not fit this repository, citing the baseline in `./artifacts/baseline.md`" chk=n,n,n,y family=baseline-citation fix=Add a ./artifacts/baseline.md citation to row 6.7, for example ./artifacts/baseline.md:71 (the not-applicable and not-run cases) next to row 4.8 first=A1 origin=new: Every fit row from 6.1 to 6.6 cites the baseline. Row 6.7, the fit judgment for the internal issue-template source, cites only row 4.8 and ./artifacts/issue-template-conventions.md:27, so it does not follow the task's instruction to cite the baseline.
Saved-probe re-check hit locations (may be empty): probe tag-separation (probe-1-1.md): the five-phrase search over source-comparison.md prints no JUDGMENT row (its only match is the MEASURED row 5.7).
probe label-accuracy (probe-1-1.md): the search for four issue forms prints no JUDGMENT row (its only match is the MEASURED row 5.7).
probe baseline-citation (probe-1-1.md): rows 6.1 to 6.7 all contain a baseline.md citation.

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
