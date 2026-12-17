dd91ef4d48a6caa4f74ef851a9a25e8d677ea6fe
Review one task for spec compliance.

Task brief: ## Task 1: Write the incumbent baseline

Create `./artifacts/baseline.md`. Record the repository commit (`git rev-parse HEAD`) and the line count of `.github/PULL_REQUEST_TEMPLATE.md` (72 expected; report the real count). Add a line-numbered map of its sections (Summary, Changes, Related Issues with the pre-filled `Closes #` at line 15, the "Skill, command or agent changes (not available yet)" section at lines 17-27, the four Checklist groups with the workflow, ledger, launch-context, real-host and second-person-review lines, Testing Methods, Screenshots, Notes) and count its checklist lines.

Describe how people and automation fill it, from the files, without a live PR creation: GitHub shows the template on new PRs and `docs/developer-guide/contributing-code.md` (section Pull Request Template, lines 219-221) calls its own example an illustration only; the PR-submit parser in `src/superclaude/pr_submit/fsm.py` (lines 82, 119, 173) stores and forwards a supplied `--body`, and `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (line 323) creates the PR with a plain `--body "..."` and has no template-loading step; `src/superclaude/commands/pr-submit.md` is the public contract. Read the closed issues 956 and 958 with `gh issue view <n> --repo IronbellyOrg/IronClaude --comments` and record what each closing says about a shipped fix, without treating closure as proof that code changed; state the boundary this research keeps with 956.

Add a table of what must survive any variant, each row with its source line: the base-branch phrase checked at `tests/core/test_default_branch_agreement.py:17-29`; the two checklist lines and their required words at `tests/core/test_pr_template_launch_contexts.py:13-31`; the heading regex at `.github/workflows/contract3-generator-constraint-lint.yml:38-47`; the unavailable contribution section; truthful `not run` and `not applicable` cases; and non-closing references. Run `uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -v` once on the unmodified repository and record the result.
Acceptance criteria (ids):
T1.AC1: `./artifacts/baseline.md` states the commit, the real line count of the template, the section map with line numbers and the checklist line count, each tagged `[SOURCE]` or `[MEASURED]`.
T1.AC2: The automated-authoring part cites `fsm.py` lines 82, 119 and 173 and `SKILL.md` line 323 after re-reading them, says plainly that no template-loading step was found, and names no live-creation experiment.
T1.AC3: The file records the closed state of issues 956 and 958 and what their closing says, and says that closure alone does not show an implemented formatter.
T1.AC4: The must-survive table has one row per requirement above, and the pytest result for the two test files on the incumbent is recorded as `[MEASURED]`, or the reason it could not run.
Global constraints: - Research only. Do not edit `.github/PULL_REQUEST_TEMPLATE.md`, any test, any file under `src/` or `docs/`, or any old PR. No rollout, no formatter implementation (issue 956 is a separate formatter report), and no workflow-enforcement work. Issue 958 stays out of the recommendation's acceptance text; it may be named only under related issues.
- Make no commit, push or pull request, and post no comment on any issue or PR: the coordinator posts the recommendation. GitHub access is read-only and always names the repository, for example `gh pr view 951 --repo IronbellyOrg/IronClaude`. Never touch the SuperClaude upstream repository.
- Every file this plan produces lives under `./artifacts/` in this package. Each claim in them carries one tag: `[MEASURED]` (counted by a stated procedure), `[JUDGMENT]` (reviewer opinion), `[SOURCE]` (quoted from a linked source or file with path and line) or `[NOT KNOWN]`. Measurements and judgments never share a table cell or sentence.
- The incumbent baseline is the template at the repository commit recorded in Task 1, and PR 951 is rendered from its current body fetched live (its body can change without a new commit); say which version was used.
- Wording that any variant keeps or changes must account for the three existing checks: the base-branch test (it reads the phrase "rebased onto" followed by the integration branch in backticks), the two launch-context and real-host checklist-line tests (each line must exist exactly once and contain its named words), and the Generator-Constraint Considered heading workflow (it reads the PR body, not the template).
- A PR-size rule is not shipped anywhere: the issue-tier factors are not a PR-size selector. Any size-aware variant states its own rule and labels it a proposal.
- Public source choices, the PR-size rule and reviewer results are not known in advance; record `[NOT KNOWN]` rather than guess. Do not print or save secrets.
Start sha: dd91ef4d48a6caa4f74ef851a9a25e8d677ea6fe
Diff against the start snapshot: the task's touched files (all new, untracked files; each is shown in full, as `git diff --no-index` would for a new file): .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/baseline.md. The full text of these files as written is in /tmp/reflect-961/review/T1-2-2-diff.txt (Read it). Codegraph context: index_state=fresh checked_at=2026-12-17T06:36:06Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-961 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-961; call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the touched files are new Markdown research files that no code imports, so no dependent outside the touched set was found.
Delta diff from the previous reviewed tree (empty on the first review): --- /tmp/reflect-961/review/T1-old2.md	2026-12-17 06:44:42.989973802 +0000
+++ .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/baseline.md	2026-12-17 06:44:33.207776099 +0000
@@ -32,24 +32,31 @@
 
 ## 3. How people and automation fill the template (no live PR was created)
 
-- Humans: GitHub shows the template on a new pull request. `docs/developer-guide/contributing-code.md:219-221` (section "Pull Request Template") says the template GitHub shows is `.github/PULL_REQUEST_TEMPLATE.md` and that the example below it is "an illustration only" `[SOURCE]`. That example (a different, shorter template with a "Type of Change" list) is not the active template `[SOURCE]` (`docs/developer-guide/contributing-code.md:221` and the list that follows it).
+- Humans: GitHub shows the template on a new pull request `[SOURCE]` (`docs/developer-guide/contributing-code.md:221`). `docs/developer-guide/contributing-code.md:219-221` (section "Pull Request Template") says the template GitHub shows is `.github/PULL_REQUEST_TEMPLATE.md` and that the example below it is "an illustration only" `[SOURCE]`. That example (a different, shorter template with a "Type of Change" list) is not the active template `[SOURCE]` (`docs/developer-guide/contributing-code.md:221` and the list that follows it).
 - Automation: the PR-submit parser in `src/superclaude/pr_submit/fsm.py` declares `body: str | None = None` (line 82), adds the argument `--body` (line 119) and passes `body=ns.body` (line 173) unchanged `[SOURCE]` (re-read this run).
 - Creation step: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:323` (Wave 0) opens the pull request with `gh pr create --repo "$REPO" --base <base> --head <head> --title "..." --body "..."`, i.e. a plain supplied body `[SOURCE]` (re-read this run). The command contract `src/superclaude/commands/pr-submit.md:26`, `:60` and `:116` lists `--body` as PR context and `--body ...` in the usage hint (line 8) `[SOURCE]`.
 - **No template-loading step was found** in `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` or `src/superclaude/pr_submit/fsm.py`: a search for `PULL_REQUEST_TEMPLATE` outside `.dev/` and generated docs finds only two tests, `docs/developer-guide/contributing-code.md`, a post-release report and one fixture `[MEASURED]` (Grep, 5 files). Whether the three issue-956 example PRs were created through this path is `[NOT KNOWN]` (the 2026-12-16 relevancy scan on issue 956 says the same: "Not verified: how #951 to #953 were actually created").
-- No live creation experiment, browser default check or form experiment was run (research-only constraint).
+- No live creation experiment, browser default check or form experiment was run `[SOURCE]` (the plan's Constraints: research only, no pull request created).
 
 ## 4. Issues 956 and 958 (read with `gh issue view <n> --repo IronbellyOrg/IronClaude --comments`)
 
 | Issue | State on 2026-12-17 | What its record says | Source |
 |---|---|---|---|
-| 956 (PR bodies made by automation omit the template checklist) | CLOSED 2026-12-17T03:24:25Z, state reason `NOT_PLANNED` | No closing comment exists: the last comments are the 2026-12-03 claim and the 2026-12-16 relevancy scan. That scan says "No fix has landed": `pr-submit.md`, `sc-pr-submit-protocol/SKILL.md` and `pr_submit/fsm.py` "contain no template handling; `--body` is still passed through as given", and "It still pre-fills `Closes #`" `[SOURCE]` | `gh issue view 956 --json state,closedAt,stateReason`, comments |
-| 958 (mandatory PR workflow versus the documented `gh pr create` fallback) | CLOSED 2026-12-17T03:24:52Z, state reason `NOT_PLANNED` | No closing comment. The 2026-12-16 scan lists related items (the draft merge guard 1047 is closed as completed) and says "no investigation result has been posted yet" `[SOURCE]` | same |
+| 956 (PR bodies made by automation omit the template checklist `[SOURCE]`) | CLOSED 2026-12-17T03:24:25Z, state reason `NOT_PLANNED` `[SOURCE]` | No closing comment exists: the last comments are the 2026-12-03 claim and the 2026-12-16 relevancy scan. That scan says "No fix has landed": `pr-submit.md`, `sc-pr-submit-protocol/SKILL.md` and `pr_submit/fsm.py` "contain no template handling; `--body` is still passed through as given", and "It still pre-fills `Closes #`" `[SOURCE]` | `gh issue view 956 --json state,closedAt,stateReason`, comments |
+| 958 (mandatory PR workflow versus the documented `gh pr create` fallback `[SOURCE]`) | CLOSED 2026-12-17T03:24:52Z, state reason `NOT_PLANNED` `[SOURCE]` | No closing comment. The 2026-12-16 scan lists related items (the draft merge guard 1047 is closed as completed) and says "no investigation result has been posted yet" `[SOURCE]` | same |
 
-- Closure is not proof of an implemented formatter. Both issues were closed as not planned, and the code paths in section 3 are unchanged, so **no formatter or template-loading change exists** `[MEASURED]` (section 3 reads).
-- Boundary kept by this research: it writes template wording and describes how an automated author would fill it. Any formatter, template-loading step or workflow enforcement is out of scope here and is not implemented. Issue 958 is related context only and is not part of this issue's acceptance.
+- Closure is not proof of an implemented formatter `[JUDGMENT]`.
+- Both issues were closed with state reason `NOT_PLANNED` `[SOURCE]` (`gh issue view <n> --json state,closedAt,stateReason`).
+- The three files read in section 3 contain no formatter or template-loading step `[SOURCE]` (the lines cited in section 3).
+- A formatter or template-loading change is therefore not part of the code this run read `[JUDGMENT]`.
+- Boundary kept by this research: it writes template wording and describes how an automated author would fill it `[SOURCE]` (the plan's Constraints).
+- Any formatter, template-loading step or workflow enforcement is out of scope here and is not implemented `[SOURCE]` (the plan's Constraints).
+- Issue 958 is related context only and is not part of this issue's acceptance `[SOURCE]` (`.dev/issues/961/issue-summary.md:26`).
 
 ## 5. What must survive any variant (must-survive table)
 
+The tag in the "Where it is checked or stated" cell of a row applies to the whole row `[SOURCE]` (the cited test, workflow and template lines).
+
 | # | Requirement | Where it is checked or stated | Incumbent text it points at |
 |---|---|---|---|
 | M1 | The phrase "rebased onto" followed by the integration branch in backticks (`rebased onto \`origin/<branch>\``), one match | `tests/core/test_default_branch_agreement.py:17-29`; the regex is on line 20 and the test compares it with `CLAUDE.md` and the reflect default `[SOURCE]` | template line 35 |
@@ -63,7 +70,7 @@
 
 ## 6. Run of the two template tests on the unmodified repository
 
-`PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -v -p no:cacheprovider` printed `3 passed in 1.15s` `[MEASURED]`:
+`PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -v -p no:cacheprovider` printed `3 passed in 1.15s` `[MEASURED]`. The three results `[MEASURED]`:
 
 - `tests/core/test_default_branch_agreement.py::test_base_branch_is_the_same_everywhere` PASSED
 - `tests/core/test_pr_template_launch_contexts.py::test_launch_contexts_line_names_results_and_evidence` PASSED
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC1 at=baseline.md:15 anchor="the section map with line numbers and the checklist line count, each tagged `[SOURCE]` or `[MEASURED]`" chk=y,n,n,n family=evidence-tagging fix=add `[SOURCE]` to the Notes cell of section-map rows at baseline.md:15 and :20-27, and tag the untagged sentences at baseline.md:8 (second sentence), :9 (second sentence) and :35 (last sentence) covers="Each claim in them carries one tag" first=A1 origin=new: Nine section-map rows have no tag: line 1 title, Checklist, Git Workflow, Code Quality, Security, Documentation, Testing Methods, Screenshots, Notes. The criterion requires every map entry to be tagged. The plan-wide rule that every claim carries a tag is also missed by three prose sentences.
F2.1 sev=blocking trigger=B4 ac=scope at=baseline.md:48 anchor="Each claim in them carries one tag" chk=n,n,n,y family=evidence-tagging fix=tag the untagged sentences: baseline.md:35 first sentence, :39, the "State on 2026-12-17" cells at :45-46, :48 first sentence (as [JUDGMENT]) and :49. Split :48's closing clause into a sentence tagged [SOURCE] (section 3 reads) and a separate [JUDGMENT] sentence for "so no formatter or template-loading change exists". covers="Measurements and judgments never share a table cell or sentence" first=A2 origin=late: Some claims outside the section map still carry no tag. Baseline.md:48 also tags as [MEASURED] an inference that mixes a judgment with a read of three files, and says the code paths are "unchanged" although section 3 only reads the current code.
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
