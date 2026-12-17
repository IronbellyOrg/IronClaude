0544feab3cde5d1744b8e118444d1a684eec7229
Review one task for spec compliance.

Task brief: ## Task 6: Draft the reviewer-first reordered variant

Depends on: Task 5

Create `./artifacts/variants/variant-c-reviewer-first.md`: a variant that puts what a reviewer asks first at the top (a "scope in one line" field, a table or list of changed areas with the files or directories touched, and a verification block with `ran`, `not run` and `not applicable` rows that each need evidence or a reason), moves the checklist and the not-available contribution section below that, and uses the evidence labels borrowed from the issue templates where `./artifacts/issue-template-conventions.md` recommends them. Keep the same must-survive items as the other variants (base-branch phrase once; Launch contexts and real-host lines once each with their required words; workflow and second-person-review lines; non-closing reference option; truthful unrun cases). Keep it distinct from the minimal variant: it may reorder and add fields but must not drop a checklist group. Begin the file with a change note as in Task 4, and state how an automated author would fill the top fields from facts it already has (branch, commit list, test results) without a template-loading step, as a description only, not a formatter.
Acceptance criteria (ids):
T6.AC1: `./artifacts/variants/variant-c-reviewer-first.md` leads with the scope and verification fields and keeps every checklist group of the incumbent.
T6.AC2: The base-branch phrase appears once and each of the two checklist lines once with all required words, with the grep result recorded in the change note.
T6.AC3: The change note describes the automated-author use as a description and names issue 956 as the owner of any formatter change.
Global constraints: - Research only. Do not edit `.github/PULL_REQUEST_TEMPLATE.md`, any test, any file under `src/` or `docs/`, or any old PR. No rollout, no formatter implementation (issue 956 is a separate formatter report), and no workflow-enforcement work. Issue 958 stays out of the recommendation's acceptance text; it may be named only under related issues.
- Make no commit, push or pull request, and post no comment on any issue or PR: the coordinator posts the recommendation. GitHub access is read-only and always names the repository, for example `gh pr view 951 --repo IronbellyOrg/IronClaude`. Never touch the SuperClaude upstream repository.
- Every file this plan produces lives under `./artifacts/` in this package. Each claim in them carries one tag: `[MEASURED]` (counted by a stated procedure), `[JUDGMENT]` (reviewer opinion), `[SOURCE]` (quoted from a linked source or file with path and line) or `[NOT KNOWN]`. Measurements and judgments never share a table cell or sentence.
- The incumbent baseline is the template at the repository commit recorded in Task 1, and PR 951 is rendered from its current body fetched live (its body can change without a new commit); say which version was used.
- Wording that any variant keeps or changes must account for the three existing checks: the base-branch test (it reads the phrase "rebased onto" followed by the integration branch in backticks), the two launch-context and real-host checklist-line tests (each line must exist exactly once and contain its named words), and the Generator-Constraint Considered heading workflow (it reads the PR body, not the template).
- A PR-size rule is not shipped anywhere: the issue-tier factors are not a PR-size selector. Any size-aware variant states its own rule and labels it a proposal.
- Public source choices, the PR-size rule and reviewer results are not known in advance; record `[NOT KNOWN]` rather than guess. Do not print or save secrets.
Start sha: 0544feab3cde5d1744b8e118444d1a684eec7229
Diff against the start snapshot: the task's touched files (all new, untracked files; each is shown in full, as `git diff --no-index` would for a new file): .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md. The full text of these files as written is in /tmp/reflect-961/review/T6-1-1-diff.txt (Read it). Codegraph context: index_state=fresh checked_at=2026-12-17T06:36:06Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-961 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-961; call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the touched files are new Markdown research files that no code imports, so no dependent outside the touched set was found.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
