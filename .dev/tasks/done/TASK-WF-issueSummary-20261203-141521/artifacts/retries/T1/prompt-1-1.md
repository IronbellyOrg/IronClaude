80466b69e18b87d9223a53c047b62b2b475019da
Review one task for spec compliance.

Task brief: ## Task 1: Limit the "never types the run line" sentence to match the full-submit exception

In `src/superclaude/core/WORKER-CONTRACT.md`, section "Git and GitHub ownership", the long push paragraph (line 301 at origin/integration `27e91dc2d`) ends one clause with "A worker or the coordinator never types the run line." and the bullet above it (line 300) already grants the governed work agent at level `full-submit` the one exception. Replace the blanket sentence with one that keeps the coordinator barred and bars every worker except that governed agent, for example "Only the governed work agent at level `full-submit` types the run line, in its own top-level session; no other worker and never the coordinator does." Keep every other sentence of the paragraph unchanged, including "It covers only that issue's first push ...", "The coordinator never pushes worker commits on that basis" and "The go ends when that run ends ...".

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` no longer contains the exact sentence "A worker or the coordinator never types the run line."; the paragraph states that the coordinator never types the run line and that the only worker who does is the governed work agent at level `full-submit`.
- The wording of line 300 ("A governed work agent at level `full-submit` is the one exception (Full Submit go).") and the pinned exception phrases in `tests/skills/test_worker_contract.py` lines 93-116 still appear unchanged in the file.
- `grep -rn "never types the run line" src tests docs` finds the old sentence nowhere except the test line that Task 2 updates.

AC ids: T1.AC1 = bullet 1; T1.AC2 = bullet 2; T1.AC3 = bullet 3
Global constraints: - Text only. `src/superclaude/cli/issue_pipeline/handoff.py` (`SUBMIT_AUTHORIZED = True`) and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` keep their behavior; no code change.
- The corrected text must not widen approval: the Full Submit go stays limited to a governed work agent at level `full-submit` running `/sc:pr-submit --monitor 3` in its own top-level session; every other worker and the coordinator stay barred, and a merge, a force push and a push to the default or a protected branch stay uncovered.
- Edit `src/superclaude/` sources only; never stage or edit anything under `.claude/` (run `make sync-dev` only if a later step needs the dev copy).
- Find each sentence by its content, because the line numbers in the issue have moved.
Start sha: 80466b69e18b87d9223a53c047b62b2b475019da
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 07b680246..f4df99be1 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -298,7 +298,7 @@ A WC-3 re-invocation keeps every token of the `Command:` line and only adds the
 - Every such action targets the repo the issue belongs to (`IronbellyOrg/IronClaude` for this repository): never the SuperClaude upstream, and never through Orca's issue or PR linking while Orca records the project as the upstream.
 - Progress posts (issue comments, project fields) are such actions, made from contracts the coordinator has read; workers report progress only through heartbeats and `worker_done` (WC-5, WC-10).
 - PRs go only through `/sc:pr-submit --monitor 3`, run in an ordinary top-level session as decision D3 states, never as a worker. A governed work agent at level `full-submit` is the one exception (Full Submit go).
-- Before any push that would publish worker commits the person has not seen, the coordinator shows them to the person and pushes only on the person's go; no earlier pre-authorization waives this, except the person's own typed `/sc:pr-submit --monitor 3` line or the Full Submit go in the next sentence, which belong to the launched agent's own run and never to the coordinator. At Full Submit the launched agent pushes only its own feature branch to origin and opens the pull request through /sc:pr-submit; the owner's Pipeline value plus an approval in the `Approved` field is the go for that issue only. That go is given before the commits exist. It covers only that issue's first push, its pull request and the fast-forward fix pushes of the one `/sc:pr-submit --monitor 3` run the launched agent starts in its own top-level session; it never covers a merge, a force push, a push to the default or a protected branch, a branch deletion or any other push. A worker or the coordinator never types the run line. The go ends when that run ends, when the pull request is merged or closed, or when the branch head moves to a commit the run did not make; the next push, and a new run, then need the person's own typed go. The coordinator never pushes worker commits on that basis; for every other push the rule above stands. The owner approved amendment A5 on 2026-12-03 (issue 771): the go for level `full-submit` is given to a governed work agent (section 1) as the Full Submit rules above describe, and the launched agent records its own pull request number on the `pull_request:` line of its result file. A commit grant covers one Task and ends at that Task's `worker_done`.
+- Before any push that would publish worker commits the person has not seen, the coordinator shows them to the person and pushes only on the person's go; no earlier pre-authorization waives this, except the person's own typed `/sc:pr-submit --monitor 3` line or the Full Submit go in the next sentence, which belong to the launched agent's own run and never to the coordinator. At Full Submit the launched agent pushes only its own feature branch to origin and opens the pull request through /sc:pr-submit; the owner's Pipeline value plus an approval in the `Approved` field is the go for that issue only. That go is given before the commits exist. It covers only that issue's first push, its pull request and the fast-forward fix pushes of the one `/sc:pr-submit --monitor 3` run the launched agent starts in its own top-level session; it never covers a merge, a force push, a push to the default or a protected branch, a branch deletion or any other push. No worker other than the governed work agent at level `full-submit` types the run line, and never the coordinator. The go ends when that run ends, when the pull request is merged or closed, or when the branch head moves to a commit the run did not make; the next push, and a new run, then need the person's own typed go. The coordinator never pushes worker commits on that basis; for every other push the rule above stands. The owner approved amendment A5 on 2026-12-03 (issue 771): the go for level `full-submit` is given to a governed work agent (section 1) as the Full Submit rules above describe, and the launched agent records its own pull request number on the `pull_request:` line of its result file. A commit grant covers one Task and ends at that Task's `worker_done`.
 - The coordinator commits or merges in a worktree only when no worker runs there and no `/sc:implement` Task there is frozen (below). It compares `git status --porcelain` with the settled contracts and reports unlisted paths, stages explicit paths plus `.dev/tasks` at every commit and again at the end of the run, which satisfies the repo's always-staged rule for worker sessions, commits with `git commit --only -- <paths>`, treats "nothing to commit" as success, and stops and reports on any hook rewrite, hook failure or conflict, never `--no-verify`.
 - The plan or brief records who owns each PR.
 


Codegraph context:
index_state: fresh
checked_at: 2026-12-03T14:18:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1144
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1144
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep, floor) not in the touched set: tests/skills/test_worker_contract.py:4443 pins the old sentence "worker or the coordinator never types the run line." (Task 2 of the plan updates it).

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
