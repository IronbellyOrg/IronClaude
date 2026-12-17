7b741b1dcf720e68eda0e691eb62f44350e606fe
Review one task for spec compliance.

Task brief: ## Task 7: Freeze the three samples and their fact sheets

Depends on: Task 6

Create `./artifacts/samples/` with one body file and one fact sheet per sample. Fetch with `gh pr view <n> --repo IronbellyOrg/IronClaude --json number,title,body,headRefOid,updatedAt,mergedAt,additions,deletions,changedFiles,closingIssuesReferences` and save the exact body, the fetch time, the head commit and the updated time. Samples: PR 951 (body `./artifacts/samples/pr-951-body.md`, fact sheet `./artifacts/samples/pr-951-facts.md`; say which body version was used, since the body can change without a commit); a small fix, PR 1175 unless it fails the stated rule below (`./artifacts/samples/small-body.md`, `./artifacts/samples/small-facts.md`); and a larger change chosen by a rule written in `./artifacts/samples/selection.md` before looking at candidates (for example a merged PR on the integration branch with at least 500 changed lines and at least five changed files, not authored for this research), with the candidates considered and why one was picked (`./artifacts/samples/large-body.md`, `./artifacts/samples/large-facts.md`). Each fact sheet lists the scope, the changed areas, the verification claims and which ones were marked not run, the linked issues and whether the work finished the issue (so a closing keyword is allowed only when it did). The fact sheet is the only source a rendering may draw from. Make no edit to any PR.
Acceptance criteria (ids):
T7.AC1: All six sample files plus `./artifacts/samples/selection.md` exist; each body file is the exact fetched text with the head commit and fetch time recorded beside it.
T7.AC2: `./artifacts/samples/selection.md` states the large-change rule and the small-fix rule, and the large sample satisfies the rule or the file says it does not and why.
T7.AC3: Each fact sheet separates facts taken from the PR from anything unknown, tagged `[SOURCE]` or `[NOT KNOWN]`, and states whether the PR finished its issue.
Global constraints: - Research only. Do not edit `.github/PULL_REQUEST_TEMPLATE.md`, any test, any file under `src/` or `docs/`, or any old PR. No rollout, no formatter implementation (issue 956 is a separate formatter report), and no workflow-enforcement work. Issue 958 stays out of the recommendation's acceptance text; it may be named only under related issues.
- Make no commit, push or pull request, and post no comment on any issue or PR: the coordinator posts the recommendation. GitHub access is read-only and always names the repository, for example `gh pr view 951 --repo IronbellyOrg/IronClaude`. Never touch the SuperClaude upstream repository.
- Every file this plan produces lives under `./artifacts/` in this package. Each claim in them carries one tag: `[MEASURED]` (counted by a stated procedure), `[JUDGMENT]` (reviewer opinion), `[SOURCE]` (quoted from a linked source or file with path and line) or `[NOT KNOWN]`. Measurements and judgments never share a table cell or sentence.
- The incumbent baseline is the template at the repository commit recorded in Task 1, and PR 951 is rendered from its current body fetched live (its body can change without a new commit); say which version was used.
- Wording that any variant keeps or changes must account for the three existing checks: the base-branch test (it reads the phrase "rebased onto" followed by the integration branch in backticks), the two launch-context and real-host checklist-line tests (each line must exist exactly once and contain its named words), and the Generator-Constraint Considered heading workflow (it reads the PR body, not the template).
- A PR-size rule is not shipped anywhere: the issue-tier factors are not a PR-size selector. Any size-aware variant states its own rule and labels it a proposal.
- Public source choices, the PR-size rule and reviewer results are not known in advance; record `[NOT KNOWN]` rather than guess. Do not print or save secrets.
Start sha: 7b741b1dcf720e68eda0e691eb62f44350e606fe
Diff against the start snapshot: the task's touched files (all new, untracked files; each is shown in full, as `git diff --no-index` would for a new file): .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/samples/selection.md. The full text of these files as written is in /tmp/reflect-961/review/T7-2-1-diff.txt (Read it). Codegraph context: index_state=fresh checked_at=2026-12-17T06:36:06Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-961 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-961; call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the touched files are new Markdown research files that no code imports, so no dependent outside the touched set was found.
Delta diff from the previous reviewed tree (empty on the first review): --- /tmp/reflect-961/review/T7-old1.md	2026-12-17 07:43:15.485444552 +0000
+++ .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/samples/selection.md	2026-12-17 07:42:49.740900356 +0000
@@ -1,10 +1,10 @@
 # Sample selection (issue 961, Task 7)
 
-## 1 Rules, written before any pull request was fetched
+## 1 Rules, written before the candidate lists were fetched
 
 | # | Claim | Tag | Evidence |
 |---|---|---|---|
-| 1.1 | These rules were written after the clock read 2026-12-17T07:35:48Z and before the first fetch of any pull request, and the fetch times are recorded in the fact sheets | [MEASURED] | `date -u` printed 2026-12-17T07:35:48Z just before this file was created, and the fetch times are in `./artifacts/samples/pr-951-facts.md`, `./artifacts/samples/small-facts.md` and `./artifacts/samples/large-facts.md` |
+| 1.1 | Rows 1.2 to 1.7 were written after the clock read 2026-12-17T07:35:48Z and before the first fetch of any pull request, and row 1.8 was written after the fetch of pull request 1175 and before the fetch of the candidate list | [MEASURED] | `date -u` printed 2026-12-17T07:35:48Z just before this file was created, the first fetch time is in `./artifacts/samples/pr-951-fetch-time.txt`, the fetch time of pull request 1175 is in `./artifacts/samples/small-first-choice-1175-fetch-time.txt` and the candidate fetch time is in `./artifacts/samples/candidates-fetch-time.txt` |
 | 1.2 | The first sample is pull request 951, and its body is fetched live because a body can change without a new commit | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:105` |
 | 1.3 | The small-fix rule is a merged pull request on the integration branch with additions plus deletions of at most 100 lines, at most 3 changed files, and a title that starts with fix | [JUDGMENT] | the author's choice before viewing pull request 1175 |
 | 1.4 | The plan names pull request 1175 as the small sample unless it fails the small-fix rule, and a failing 1175 is replaced by the highest-numbered pull request that passes the rule and is not pull request 951 and not authored for this research | [JUDGMENT] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:105` and the author's choice |
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/samples/selection.md:7 anchor=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/samples/selection.md:14 chk=n,y,n,n family=preregistration-timeline fix=Reword row 1.1 and the section 1 heading to say rows 1.1 to 1.7 were written before any fetch and row 1.8 was written after the PR 1175 fetch (07:36:09Z) and before the candidate fetch (07:36:24Z) first=A1 origin=new: Row 1.1 is tagged MEASURED and claims that all the rules in section 1 were written before any pull request was fetched. Row 1.8 in the same file says its rule "was fixed after pull request 1175 had been fetched". That makes the file's own claim that its selection rules were fixed in advance partly false.
Saved-probe re-check hit locations (may be empty): probe preregistration-timeline (probe-1-1.md): the search for the phrases before any, after pull request 1175 and before the first fetch over selection.md hits the row 1.1 and row 1.8 claims, which now agree.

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
