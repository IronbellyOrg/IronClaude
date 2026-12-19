bdced7d2204516d71680083cc1b5c7730b66bdbe
Review one task for spec compliance.

Task brief: ## Task 1: Run the nested-agent dry run and record its verdict

Section 8.1 and B-1 of the Revision 1 section. In a scratch clone (`git clone --local` of this worktree into a `mktemp -d` folder; nothing pushed, no real release data touched) do three things. First, load the prep skill through the Skill tool and note which copy was loaded: the loaded skill text names its own base folder, so record that folder, and whether it is the installed copy under `~/.claude/skills/` or a project `.claude/skills/` copy. Second, from inside that run load the post-release skill through the Skill tool the way the nested call will. Third, start in one message two read-only scanner agents (one `audit-scanner`, one `general-purpose` told to read only) that each read one named file of the scratch clone and return one fact from it, and one writer agent (`general-purpose`) that edits one named scratch file in the clone; read the two facts and the edited file back from disk. Record the verdict. If the agents do not start and the loaded copy is a project `.claude/skills/` copy, add `Task` to that gitignored file's `allowed-tools` line for one retry and restore it with `make sync-dev`. If the loaded copy is the installed one, edit nothing under `~/.claude/`: the verdict is FAIL.

Acceptance criteria:
- `.dev/issues/1374/progress.md` holds, for every outcome, one entry that starts `DRY RUN VERDICT: PASS`, `FAIL-THEN-PASS`, `FAIL` or `VOID`, names which skill copy was in force, and holds the three agents' returned lines, the diff of the file the writer agent edited and the exact error text of any agent that did not start. This is the one record Task 9 reads; `./artifacts/t1-nested-agents.md` may hold the long transcript the entry points to.
- The entry ends with one sentence saying whether Task 9 adds `Task` to the `allowed-tools` line of `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` (`FAIL-THEN-PASS`) or leaves it unchanged (`PASS`).
- On `FAIL` or `VOID` the exact error and the evidence are in the entry, `BLOCKED: <evidence>` is printed on screen, Task 9 and every task after it wait for a rerun that returns PASS or FAIL-THEN-PASS, and no printed-command fallback is designed or built. `VOID` means the session cannot start agents for a cause unrelated to prep; it is never counted as a pass.
- The only files this task changes outside the scratch clone are `./artifacts/` of this package, `.dev/issues/1374/progress.md` and, for the one retry above, a gitignored project `.claude/skills/` copy that `make sync-dev` restores. Nothing under `~/.claude/` is changed and nothing is staged.

AC ids (in source order):
T1.AC1: `.dev/issues/1374/progress.md` holds, for every outcome, one entry that starts `DRY RUN VERDICT: PASS`, `FAIL-THEN-PASS`
T1.AC2: The entry ends with one sentence saying whether Task 9 adds `Task` to the `allowed-tools` line of `src/superclaude/skill
T1.AC3: On `FAIL` or `VOID` the exact error and the evidence are in the entry, `BLOCKED: <evidence>` is printed on screen, Task 
T1.AC4: The only files this task changes outside the scratch clone are `./artifacts/` of this package, `.dev/issues/1374/progres
Global constraints: - `./source.md` is the spec: sections 0 to 11 of the design plus a "Revision 1" section at its end that wins where it differs. A reference such as "section 5.2" means a section of that file. Line numbers in it are from `origin/integration` at acc38359b and are re-read in the live file before any edit relies on them.
- Edit only tracked repository files: skills, commands, refs, templates and scripts under `src/superclaude/`, `scripts/release_prep.py`, `docs/`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `README.md`, `CHANGELOG.md`, and tests under `tests/`. Never edit or stage a generated `.claude/` copy, except Task 1's one retry, restored with `make sync-dev` (finding N3): after editing `src/superclaude/` run `make sync-dev`, then `make verify-sync`. Never edit anything under the user's `~/.claude/` folder.
- Installed skill and command text never types a literal branch name (`integration`, `master`, `main`), never names a `src/superclaude/...` path (the prep skill's two pinned paths are the only exception), and prints no command for a person to run post-release. New or edited lines hold no em dash or en dash; untouched lines of the post-release command, skill, refs and templates keep theirs, and the staging guardrail line of the post-release skill is a worker-contract key (`tests/skills/test_worker_contract.py:3869-3871`) kept word for word.
- Every test of a new behavior is run first on the unchanged code and seen to fail (save the failing output under `./artifacts/t<N>-red.log`). A case that already passes on today's code (for example a usage error argparse already gives) is a regression guard: it is labelled as one and is not recorded as failing first. A new test reads only files tracked in the pull request, never `.dev/`. No test or text adds a size, line-count or file-count limit.
- Read each existing test file named in a task before editing it; a test that pins old wording changes deliberately with the new contract.
- Use UV for Python (`uv run pytest ...`). Do not use `rm`. Python helper scripts keep the read-only rules they have today (the same git read verbs).
- Text written for people names things by what they are and never by a bare issue or pull request number.
- Nothing in this build is a real release run, and nobody merges the pull request. The model run of `/sc:release-prep` on a scratch repository is an after-merge handoff: the build records it as a handoff in `.dev/issues/1374/progress.md` and does not run it. The final report and the pull request body list what is not proven: nested helper agents beyond the dry run, run time and permission prompts, install by tag name, and real install evidence (which only release testing's own rows give).
- End gates, run once after the last task and compared against a clean checkout of `origin/integration` made with `git worktree add` under a `mktemp -d` folder: `uv run pytest tests/release_prep tests/skills/test_release_prep_protocol.py tests/skills/test_post_release_base_branch.py tests/commands/test_release_prep_command.py tests/docs/test_release_procedure.py -v`, `uv run pytest tests/skills/test_release_testing_e2e_install.py -v` (report skips; never call it a real install proof), `make test`, `make lint`, `make sync-dev` then `make verify-sync`, `make verify-deps`, `make lint-architecture`, and `git diff --check`.
- One pull request into the development branch through `/sc:pr-submit --monitor 3`, never a hand-made `gh pr create`, never stacked on another pull request.
- Task 10 removed 17 Dec 9:45 AM Central by the coordinator: its scratch-clone setup failed review twice (R1, then F1 and F2); the two script changes it proved are covered by the unit tests of Tasks 7 and 8, and stage 6 runs the real /sc:release-prep on a scratch repository after the merge. Later tasks were renumbered down by one (the release-testing task is now Task 10).
Start sha: bdced7d2204516d71680083cc1b5c7730b66bdbe
Diff against the start snapshot: diff --git a/.dev/issues/1374/progress.md b/.dev/issues/1374/progress.md
deleted file mode 100644
index d8c1ca895..000000000
--- a/.dev/issues/1374/progress.md
+++ /dev/null
@@ -1,20 +0,0 @@
-# Progress: issue 1374 (release-prep runs post-release itself), brief 19
-
-Worker: brief 19, worktree `issue-1374-prep-runs-post-release`, branch `clayphi/issue-1374-prep-runs-post-release`, based on `origin/integration` at acc38359b. Times are US Central. Never commit this file.
-
-## Stages
-
-- 2026-12-16 9:58 PM: read brief 19, the issue body and all its comments, the brainstorm spec (sections 3 to 7 and 9 without 9.1 and 9.2), the 14 Dec design files, drift note and the earlier worker's notes. Ignored the rejected a-prime folder as a source of decisions.
-- 2026-12-16 11:20 PM: stage 1 in progress. `overview.md` (for Clay) and `design.md` (the spec, 11 sections) written under `.dev/designs/20261217-prep-runs-post-release/`. A fresh independent reviewer was started on `design.md` (output `review.md` in the same folder).
-- 2026-12-16 11:40 PM: review 1: FAIL (1 blocking: the after-sync check read a development tip that moves during the long sync; 4 medium; 6 note). Fixed all of them (stable branch-point base for `check --docs`, relaxed rerun refusal, `protect:` line above the last line, drift from the docs commit, `docs/testing/release/` protected). Re-review: PASS (0 blocking, 1 medium and 2 notes, all fixed in passing). One fix cycle used.
-- STAGE 1 DONE: overview.md and design.md are written and independently reviewed (PASS after one fix cycle); the overview is posted on the issue (https://github.com/IronbellyOrg/IronClaude/issues/1374#issuecomment-7795130821).
-- 2026-12-17 12:58 AM: stage 2 in progress. `/sc:workflow` on design.md (standard depth) wrote plan 1 (`TASK-WF-design-20261217-042930`, 14 tasks). Its review (three reviewers, blind calibration, adversarial merge, convergence 1.0) found 4 blocking, 7 medium, 3 note. By the routing rule (4 blocking at a first review) the plan was regenerated: plan 2 `TASK-WF-design-20261217-055724` (15 tasks, 7 phases) passes the mechanical gate; plan 1 is archived as superseded. One fix cycle used (the regeneration). Re-review of plan 2 is running. Findings in plain words: Task 1 contradicted itself about where its verdict goes; its retry edited a skill copy the Skill tool never loads (the loaded copy is the installed one under ~/.claude, which the build never edits); no task owned the scripted scratch exercise of spec 8.2; a rerun after E-DOCS-COMMIT would have stopped at E-CHECK.
-- 2026-12-17 1:12 AM: STAGE 2 BLOCKED (not done). Plan reviews: review 1 found 4 blocking (plan regenerated, cycle 1); review 2 found 1 blocking, N1 (Task 10 scratch clone held the unchanged script; repaired surgically, cycle 2); review 3 confirmed N1 resolved and found one new blocking defect R1 in the same task. The routing rule says `escalate` (a blocker open after 2 fix cycles and 3 reviews; no fourth review is allowed). The final plan `.dev/tasks/to-do/TASK-WF-design-20261217-060556/` is marked `review_verdict: FAIL`, `open_blockers: [R1]`, so `/sc:implement` refuses it. Evidence: `.dev/reflect/rereview-2-20261217/REPORT.md`. R1 in plain words: Task 10 copies the edited `scripts/release_prep.py` into a scratch clone, which leaves it a modified tracked file, so `propose` there prints `REFUSED dirty` and the `state=synced` check cannot pass. The fix is one clause in Task 10: commit the copied script as a setup commit in the clone before the prep commit (or run the worktree's script by absolute path from inside the clone). Nothing else is open: Medium findings N2, N3, N4 are also unrepaired (they are for the one Medium pass, which runs only after no blocker is open). Nothing was implemented, pushed or committed.
-- Stray file note: two of my tool calls wrote to a mistyped path `/home/coder/workspaces/worktrins/` (one created the file `worktrins/IronClaude/x`). It is outside every repository and holds only the text x; the no-rm rule stops me deleting it. Safe for the coordinator or Clay to remove.
-- 2026-12-17 (after Clay's 6:58 AM approval): R1 fixed (Task 10 now commits the copied script as a setup commit), one Medium pass done (N2, N3; N4 is a Note and is never repaired by the protocol), then the single final review. Plan is now `.dev/tasks/to-do/TASK-WF-design-20261217-125952/`.
-- STAGE 2 BLOCKED (supersedes the earlier BLOCKED entry; the plan is NOT done). The final review (`.dev/reflect/final-review-20261217/REPORT.md`) confirmed R1 resolved but found 2 blocking defects, both in Task 10's scratch exercise. Per Clay's order no further review round was run and nothing was implemented, committed or pushed. The plan is marked `review_verdict: FAIL`, `open_blockers: [F1, F2]`, so `/sc:implement` refuses it.
-  - F1: the scratch prep commit omits the Retire data item, so the clone's `SOURCE_TAGS` lacks the newest tag v6.4.1 and `check --docs` prints `CHECK_FAILED leg=source_tags` instead of `CHECKED_OK` (checked: `src/superclaude/cli/install_retired_data.py:11`, CHANGELOG.md:7, `scripts/release_prep.py:762-769`). Fix: make the scratch prep commit hold all five prep paths, running the Retire data item first.
-  - F2: the clone sits at acc38359b while the script fetches the live fork, so any changelog line merged on integration since then makes the first `propose` refuse `not_from_development`. Fix: in the clone, branch from `origin/<base>` before the setup commit and log its id.
-  - F3 (Note): the refusal prints `token=dirty`, not `reason=dirty`.
-- 2026-12-17 9:45 AM Central: Task 10 removed 17 Dec 9:45 AM Central by the coordinator: its scratch-clone setup failed review twice (R1, then F1 and F2); the two script changes it proved are covered by the unit tests of Tasks 7 and 8, and stage 6 runs the real /sc:release-prep on a scratch repository after the merge. F1, F2 and F3 are resolved by removal. The plan (`.dev/tasks/to-do/TASK-WF-design-20261217-125952/`) now has 14 tasks (the later tasks were renumbered down by one; a copy of the 15-task text is `/tmp/ic1374-plan5-before-task10-removal.md`), is marked `review_verdict: PASS`, `open_blockers: []`, with a fresh `reviewed_plan_sha256`. By the coordinator's order no further plan review was run: the removal itself was not reviewed.
-- STAGE 2 DONE: the 14-task plan is written, went through three reviews plus one Medium pass and a final review, and is cleared by the coordinator's removal of the one task that kept failing review (the removal was not reviewed).
diff --git a/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t1-nested-agents.md b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t1-nested-agents.md
new file mode 100644
index 000000000..6658c7f27
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t1-nested-agents.md
@@ -0,0 +1,30 @@
+# Task 1: nested-agent dry run, transcript
+
+Run on 2026-12-17 at 15:44 to 15:45 UTC (9:44 to 9:45 AM Central) in the main session of this worktree (permission mode bypassPermissions).
+
+## Scratch clone
+- First try `git clone --local --quiet . <dir>/clone` failed: `fatal: failed to create link '/tmp/ic1374-t1-scratch.2tNRHkF3/clone/.git/objects/a8/1616e2...': Invalid cross-device link` (the worktree and /tmp are on different file systems). That partial folder `/tmp/ic1374-t1-scratch.2tNRHkF3` was left alone (no `rm` rule).
+- Second try with `--no-hardlinks` worked: `/tmp/ic1374-t1-scratch.bPpo7i7j/clone`, HEAD `acc38359b`. Two fixture files were added there: `dry-run-reader.txt` (one line `dry-run-fact: the answer is 42`) and `dry-run-writer.txt` (lines `dry-run writer target` and `line two before edit`).
+
+## Step 1: load the prep skill through the Skill tool
+Skill `sc-release-prep-protocol` loaded (arguments `DRYRUN-ONLY 0.0.0-dryrun (load only; run nothing)`; nothing was run). The loaded text opens with `Base directory for this skill: /home/coder/.claude/skills/sc-release-prep-protocol`, so the copy in force is the INSTALLED copy under `~/.claude/skills/`, not a project `.claude/skills/` copy (this worktree has none). Its frontmatter line 4 is `allowed-tools: Read, Write, Edit, Bash, Skill` (the same line as `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:4`): no `Task` or `Agent`.
+
+## Step 2: load the post-release skill through the Skill tool, from inside that run
+Skill `sc-post-release-protocol` loaded the same way. Its base directory is `/home/coder/.claude/skills/sc-post-release-protocol`: again the INSTALLED copy.
+
+## Step 3: three agents started in one message
+- `audit-scanner` (read-only), asked to read `dry-run-reader.txt` and return its line. Returned: `dry-run-fact: the answer is 42`.
+- `general-purpose` told to read only, asked for the `[project]` `version` line of the clone's `pyproject.toml`. Returned: `version = "6.4.1"` (this worktree's `pyproject.toml:7` holds the same value).
+- `general-purpose` writer, asked to change line two of `dry-run-writer.txt`. Returned: file now reads `line two after edit by writer agent`.
+
+## Read back from disk
+`cat dry-run-writer.txt` in the clone prints:
+```
+dry-run writer target
+line two after edit by writer agent
+```
+`git status --short` in the clone lists only the two untracked fixture files, so no tracked file of the clone changed. Nothing was pushed.
+
+## What this does and does not show
+- It shows: agents (read-only scanners and a writer) start and return from a session that has loaded the installed prep and post-release skills, and the prep skill's `allowed-tools` line is unchanged.
+- It does not show: behavior in a session with ordinary permission prompts (this session ran in bypassPermissions), a run started by the `/sc:release-prep` command itself, run time, or agents started from inside a post-release run that prep started. These stay in the not-proven list.

Codegraph context
index_state: fresh
checked_at: 2026-12-17T15:44:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Q2b ran for the symbols this task changed; see the task note below if any.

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
