f3b547a1f1833f8f520e703796f91a2c63ad8ad5
Review one task for spec compliance.

Task brief: ## Task 3: Give each of the 13 shadow-runs commits a fate

Depends on: Task 1

Run read-only git commands only (`git log --oneline origin/integration..origin/ironbelly/shadow-runs`, `git cherry`, `git show --stat`, `git ls-tree`, `git diff` between each commit's blob and `origin/integration`). The 13 commits are `9874d63fb`, `c2e3347d3`, `792cf8c52`, `50d4d2b9d`, `ad8f57560`, `f33c467b8`, `6a148a1ec`, `80f8f73fa`, `7f87ad9f7`, `9a8149af3`, `bccc449dc`, `58f8b9857`, `8994079e8` (re-derive the list; the count and the hashes are volatile, and a different count is reported, not forced to 13). Write `/home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md` with one row per commit: hash, subject, files added or modified, count identical in integration, count differing, count missing, fate (`landed under another hash`, `needs a PR`, or `proposed drop, awaiting owner's typed go`), and the evidence (the integration commit such as the PR 581 or 582 squash that carries it). For each differing file say whether integration is newer or the shadow-runs copy is older, from a per-file diff. List every missing path (about 34 across `f33c467b8`, `6a148a1ec` and `58f8b9857`, among them the `TASK-WF-blockerStage3-20261116-030158` package) under its commit.

Acceptance criteria:
- `/home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md` has exactly one row for each commit that `git log origin/integration..origin/ironbelly/shadow-runs` prints, each with a fate drawn from the three allowed values and a named evidence commit or path list.
- Every path counted as missing is listed by name under its commit, and every differing file has an integration-newer or shadow-runs-older note.
- No branch, ref or file in the repo was changed by this task: `git branch -a` and `git worktree list` match `/home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-before.txt`.
Global constraints: ## Constraints

- Allowed changed files: `tests/cli/reflect/test_panel_contract_lint.py` (extend; no new test file, because that file already covers the contract versions), `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`, and this package under `.dev/tasks/`. Total diff under 250 changed lines.
- Edit `src/superclaude/` only, never `.claude/` (not needed here: no source change is planned).
- Read-only on git history: no deletion, move, rebase, cherry-pick or merge of any worktree, branch or of the 13 commits. A "drop" fate is only proposed in the record and waits for the owner's typed go.
- No GitHub write (comment, label, edit, close), no push, no `/sc:pr-submit`: posting the record on issues 997 and 992 and opening the pull request need the owner's typed go in chat and are not part of this plan. Every `gh` read passes `--repo IronbellyOrg/IronClaude`.
- Do not change `tests/cli/reflect/test_verdict_mapping.py`, the reflect contract fields, the tier file or panel templates, and do not comment on or link issue 890 or 550.
- If the G-A gate fails on clean integration, record the failing test ids in the record and stop fixing: fixing is out of scope.
Start sha: f3b547a1f1833f8f520e703796f91a2c63ad8ad5
Diff against the start snapshot: Product diff is empty by design: Task 3 runs read-only git commands and writes one evidence file. New untracked file (read it in full): /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md. Supporting file for the third AC (written by the orchestrator, read it): /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-after.txt, next to /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-before.txt. The repo is /home/coder/workspaces/worktrees/IronClaude/issue-997; use read-only git commands (git -C <repo> log, diff-tree, ls-tree, rev-parse, cherry) to spot-check the file's counts and the missing and differing lists yourself. In this task './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/. Codegraph context: index_state: fresh, checked_at: 2026-12-02T04:18:40Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-997; call codegraph only when index_state: fresh, never to widen scope. Q2b: no source symbol changed, so no dependents list. Since the first review the orchestrator (a) rewrote the evidence cells of rows 2, 8 and 9 in shadow-runs-fates.md and (b) appended a verification block to deletion-after.txt (both shown in the delta slot). You have Bash this time only if your tool list has it; otherwise use Read and Grep.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-after.txt b/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-after.txt
index f478c04b1..27bda0c3b 100644
--- a/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-after.txt
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-after.txt
@@ -432,3 +432,10 @@ Three differences, none made by this run (this run issued only read-only git com
 2. worktree issue-755-runuse moved HEAD from b1296cfc8 to fa7449470: looks like a commit by the session working in that worktree.
 3. remote-tracking branch origin/ironbelly/issue-755-runuse appeared: looks like a push by that session picked up by a fetch in the shared repository.
 Unchanged: the branch origin/ironbelly/shadow-runs (tip 8994079e8) with its 13 commits, and every other worktree and branch.
+
+=== verification of the three differences (read-only, after the first review) ===
+1. ironbelly/issue-590: gh pr view 1036 --repo IronbellyOrg/IronClaude reports MERGED at 2026-12-02T02:01:41Z (head ironbelly/issue-590); /home/coder/workspaces/worktrees/IronClaude/issue-590 no longer exists on disk. The worktree was removed after the merge, by the owner or the coordinator closing the issue, not by this run (this run ran no `git worktree remove` or `git branch -d`).
+2. issue-755-runuse: `git -C .../issue-755-runuse reflog` shows `b1296cfc8 commit: docs(orca): add run-use switch test procedure...` (author coder, 2026-12-02T04:18:25Z) and `fa7449470 merge origin/integration` (2026-12-02T04:23:22Z): commits made inside that worktree by its own session.
+3. origin/ironbelly/issue-755-runuse: its tip is fa7449470 (the merge commit above, pushed by that session).
+Scoped comparison (the refs and worktrees this plan could touch): origin/ironbelly/shadow-runs tip 8994079e8 (before and after), origin/integration unchanged in content for the files the plan reads, the issue-997 worktree and every other worktree and branch identical to deletion-before.txt. The only differences are the three above, none of them made by this run.
+Result: a literal line-for-line match with deletion-before.txt does not hold because other sessions worked in the shared repository during the run; no deletion, move, rebase, cherry-pick or merge was made by this task.
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md b/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md
index 99dd5294b..f0233676f 100644
--- a/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md
@@ -7,14 +7,14 @@ Column meanings: files = added/modified/deleted by the commit; identical = file
 | # | Hash | Subject | Files (A/M/D) | Identical | Differing | Missing | Fate | Evidence |
 |---|---|---|---|---|---|---|---|---|
 | 1 | `9874d63fb` | fix(reflect): shadow steps pin the card model, write merged-verdict.yaml, require the schema in the reviewer brief | 0/4/0 | 1 | 3 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x1 |
-| 2 | `c2e3347d3` | fix(reflect): reviewer brief names the exact findings heading | 0/2/0 | 0 | 2 | 0 | landed under another hash | no file identical; every touched file is an older revision of a path integration holds (see per-file notes below) |
+| 2 | `c2e3347d3` | fix(reflect): reviewer brief names the exact findings heading | 0/2/0 | 0 | 2 | 0 | landed under another hash | both touched files are older revisions: their blobs equal integration's versions at fc4b22402 (#581); integration edited them later in f2904292e |
 | 3 | `792cf8c52` | docs(reflect): shadow-run evidence, troubleshoot report and the 5x3 model-combination experiment | 1289/0/0 | 1289 | 0 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x1289 |
 | 4 | `50d4d2b9d` | docs(review-panel): tech-research run 1 report, research, synthesis, debates and QA for the unified Review Panel | 186/0/0 | 186 | 0 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x186 |
 | 5 | `ad8f57560` | docs(review-panel): tech-research run 2 report, research, synthesis, debates and QA for the unified Review Panel | 534/0/0 | 534 | 0 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x534 |
 | 6 | `f33c467b8` | docs(blocker-classification): per-stage plan packages, stage 0 to 4 reflect reviews, program evidence | 408/0/0 | 375 | 11 | 22 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x375; all 22 missing paths have a counterpart under `.dev/tasks/done/` or `.dev/tasks/archive/to-do/` on integration (listed below) |
 | 7 | `6a148a1ec` | docs(blocker-classification): cuts debate, 54 tasks in 5 plans trimmed to 19 in 4, open questions rewritten | 276/20/11 | 282 | 4 | 10 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x282; all 10 missing paths have a counterpart under `.dev/tasks/done/` or `.dev/tasks/archive/to-do/` on integration (listed below) |
-| 8 | `80f8f73fa` | docs(blocker-classification): record owner approval of the plugin twin copy | 0/1/0 | 0 | 1 | 0 | landed under another hash | no file identical; every touched file is an older revision of a path integration holds (see per-file notes below) |
-| 9 | `7f87ad9f7` | docs(blocker-classification): record owner approval of the open-question recommendations | 0/1/0 | 0 | 1 | 0 | landed under another hash | no file identical; every touched file is an older revision of a path integration holds (see per-file notes below) |
+| 8 | `80f8f73fa` | docs(blocker-classification): record owner approval of the plugin twin copy | 0/1/0 | 0 | 1 | 0 | landed under another hash | its one added line (owner approval of the plugin twin copy) is present byte-for-byte in integration's OPEN-QUESTIONS.md, last changed by 64e8eacf2 (#582) |
+| 9 | `7f87ad9f7` | docs(blocker-classification): record owner approval of the open-question recommendations | 0/1/0 | 0 | 1 | 0 | landed under another hash | its blob equals integration's version at fc4b22402 (#581); integration edited the file later in 64e8eacf2 (#582) |
 | 10 | `9a8149af3` | docs(blocker-classification): stage 0 done (inventory, regrade, control test, spec errata) and stage 1 plan regenerated | 36/2/0 | 37 | 1 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x37 |
 | 11 | `bccc449dc` | feat(review): add safety-scan command and print-only follow-up paragraph (issue 552 stage 1) | 18/5/5 | 18 | 5 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x18 |
 | 12 | `58f8b9857` | docs(blocker-classification): archive superseded stage 1 package, record stage 0 and 1 results, bar citing the regrade as evidence in stage 3 | 3/4/3 | 4 | 1 | 2 | landed under another hash | 64e8eacf2 feat(review): consequence-based review rule, fixcheck command and rf-qa rewrites (issue 552 stage 3) (#582) x4; all 2 missing paths have a counterpart under `.dev/tasks/done/` or `.dev/tasks/archive/to-do/` on integration (listed below) |
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T3.AC1 at=.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md:16 anchor="a named evidence commit or path list" chk=y,n,n,n family=fate-evidence fix=name the integration commit or blob that carries the row's content first=A1 origin=new: row 8 (80f8f73fa) evidence cell names no commit or path
F3.1 sev=blocking trigger=B1 ac=T3.AC3 at=.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-after.txt:417-433 anchor="match" chk=y,n,n,n family=deletion-check fix=verify the cause of the three differences and compare the refs this task could touch first=A1 origin=new: git worktree list and git branch -a no longer equal deletion-before.txt (three differences from other sessions, cause unverified)
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-after.txt:430
.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-after.txt:431
.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-after.txt:432
.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-after.txt:433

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
