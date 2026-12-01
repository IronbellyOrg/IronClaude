51666374995ad0641147592cb738f807340d4f84
Review one task for spec compliance.

Task brief: ## Task 11: Sync the dev copies and run the whole affected suite

Depends on: Task 4, Task 10

Run `make sync-dev` and then `make verify-sync` so the git-ignored `.claude/skills/sc-issue-protocol/` copies match `src/`; do not stage anything under `.claude/`. Run `uv run pytest tests/cli tests/commands tests/skills -q` and `make lint`, saving the output to `./artifacts/t11-suite.log` and `./artifacts/t11-lint.log`. Check the changed-file list with `git status --short` and `git diff --name-only` against the cheatsheet of `./source.md`.

Acceptance criteria:
- T11.AC1: `make verify-sync` exits 0 and `make lint` reports no new error.
- T11.AC2: `uv run pytest tests/cli tests/commands tests/skills -q` passes; any failure that also fails on `origin/integration` is named in the ledger rather than fixed here.
- T11.AC3: `git status --short` lists only files from the cheatsheet of `./source.md`, new files `src/superclaude/core/ISSUE-STANDARD.md`, `ISSUE-FULL.md` and `ISSUE-TIERS.md`, the test files, `docs/` edits, `CHANGELOG.md` and `.dev/tasks/` and `.dev/issues/921/` (the latter is not to be committed); nothing under `.claude/` is listed.

(`./artifacts/` means `/home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/artifacts/`; repo root is `/home/coder/workspaces/worktrees/IronClaude/issue-921`.)
Global constraints: ## Constraints

- The "Decided for this work" section of `./source.md` is the agreed spec; nothing in it waits for an owner answer. Where the summary says Recommendation, follow it.
- The final texts of the four `/sc:issue` templates and the base texts of the new family live in comments of GitHub issue 921, not on disk. Read them with `gh issue view 921 --repo IronbellyOrg/IronClaude --json comments --jq '.comments[<n minus 1>].body'` (comment n of the thread is array index n minus 1): comments 1 to 4 are Full part 1, Full part 2, Standard and Lite (each inside a four-backtick markdown fence); comments 6 to 9 are bug simple, bug complex, feature simple and feature complex; comment 10 is the judge review (section 7 lists the changes to apply to the new family); comment 11 is the five bug gaps; comment 12 is the tier rule. This is a read-only GitHub call. Never post, edit or label anything on GitHub.
- Edit only under `src/superclaude/`, `tests/`, `docs/` and `CHANGELOG.md`. Never edit `~/.claude/`, never hand-edit or stage anything under `.claude/` (git-ignored; `make sync-dev` regenerates it), and add no plugin copy of any issue file (`tests/cli/test_issue_body_templates.py` forbids one).
- Leave untouched: the sentence at `src/superclaude/skills/sc-issue-protocol/refs/create.md:82` (pinned byte for byte by `tests/skills/test_issue_worker_agents.py:34-40` and `tests/skills/test_issue_protocol.py:837`), the template table rows of `src/superclaude/skills/sc-issue-protocol/SKILL.md`, the three `src/superclaude/agents/issue-worker-t{1,2,3}.md` files, the Priority rule set table in `refs/create.md`, and `scripts/estimate_filter.py`.
- Out of scope: any scoring script or code that reads the complexity framework (issue 923 and its consumers), unifying the two unknown-value phrases (`Not known yet` in the `/sc:issue` templates, `N/A: <reason>` in the new family), and editing worker agents.
- No new core file may name the upstream repo, the fork repo, `clickup`, or contain `<!-- sc:issue:` in any form. Repo names in the templates are placeholders such as `<owner/repo>`.
- Find lines by text, not by number: PRs 966, 967, 968 and 1017 moved lines in `SKILL.md`, `commands/issue.md`, `refs/create.md` and `docs/designs/sc-issue-command.md`.
- Run Python through `uv run` only.
Start sha: 51666374995ad0641147592cb738f807340d4f84
Diff against the start snapshot: 
(no change in the touched paths)

Codegraph context: index_state: fresh; checked_at: 2026-12-01T20:41:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921. Call codegraph only when index_state: fresh, never to widen scope. This task changes no delivery file; it runs checks and records evidence under ./artifacts/. Evidence: t11-sync.log (make sync-dev then make verify-sync, "All components in sync."), t11-lint.log (make lint, errors 0), t11-suite.log (tail of uv run pytest tests/cli tests/commands tests/skills: 3 failed, 6731 passed) and, new since the first review, t11-failures.log: the failure lines of the 3 failing tests run in this worktree and in a scratch copy of HEAD (the same commit as origin/integration 033a82527 with none of the changes of issue 921), where the same 3 tests fail the same way. The ledger names these 3 failures in the notes file of T11 (./artifacts/retries/T11/notes.md), as T11.AC2 asks. Fix of the second finding: the folder .dev/reflect/pre-issuesummary-20261201204005/ (the advisory reflect output that the plan generation wrote before the task started) was moved under the package as ./artifacts/reflect-pre/ and reflect_report_path in the package contract now points to ./artifacts/reflect-pre/REPORT.md; read "git status --short" yourself (read-only) to check the AC3 list.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/return-contract.yaml b/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/return-contract.yaml
index f7e047faf..18ed4b682 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/return-contract.yaml
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/return-contract.yaml
@@ -9,7 +9,7 @@ depth: standard
 handoff_action: none
 handoff_output_path: null
 reflect_status: partial
-reflect_report_path: /home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/reflect/pre-issuesummary-20261201204005/REPORT.md
+reflect_report_path: ./artifacts/reflect-pre/REPORT.md
 unresolved:
   - "reflect M1 (Medium): the last two Done-when items (staged-file list, pull request through /sc:pr-submit --monitor 3) have no task; the launch prompt carries them"
   - "reflect M2 (Medium): Tasks 2 and 3 leave tests/skills/test_issue_protocol.py red until Task 4 lands"
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T11.AC2 at=./artifacts/t11-suite.log:15 anchor="`uv run pytest tests/cli tests/commands tests/skills -q` passes; any failure that also fails on `origin/integration` is named in the ledger" chk=y,n,n,n family=suite-baseline-unproven fix=Run the three failing tests on a clean copy of origin/integration, record the result as an evidence row, and re-save the suite log with the failure lines covers="any failure that also fails on `origin/integration` is named in the ledger rather than fixed here" first=A1 origin=new: The suite does not pass, and the exemption for a failure that also fails on origin/integration has no evidence row; the suite log is a tail with no failure lines.
F1.2 sev=blocking trigger=B1 ac=T11.AC3 at=.dev/reflect/pre-issuesummary-20261201204005/REPORT.md:1 anchor="`git status --short` lists only files from the cheatsheet of `./source.md`, new files `src/superclaude/core/ISSUE-STANDARD.md`, `ISSUE-FULL.md` and `ISSUE-TIERS.md`, the test files, `docs/` edits, `CHANGELOG.md` and `.dev/tasks/` and `.dev/issues/921/`" chk=y,n,n,n family=status-extra-path fix=Name the folder in the ledger as pre-task reflect output, or move it under the package covers="lists only files from the cheatsheet" first=A1 origin=new: git status --short shows ?? .dev/reflect/pre-issuesummary-20261201204005/, which is in none of the allowed groups.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/artifacts/t11-failures.log:12:## scratch copy of HEAD (the same commit as origin/integration, without the 
.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/artifacts/retries/T11/notes.md:2:A2 r2-1 F2.1 note .dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/a
12:reflect_report_path: ./artifacts/reflect-pre/REPORT.md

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
