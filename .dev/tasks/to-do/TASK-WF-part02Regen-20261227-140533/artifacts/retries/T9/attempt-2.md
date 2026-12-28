argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1442 diff --no-renames --patch-with-stat 4beed23c48983a7277d2e299ecb0a8c8e3165a54 d8df54b50623036a66f93d1d8883a144671b83b6 -- ':(literal)CLAUDE.md' ':(literal)scripts/README.md' ':(literal)src/superclaude/core/CLAUDE.md' ':(literal)src/superclaude/core/WORKER-CONTRACT.md' ':(literal)src/superclaude/skills/sc-git-protocol/refs/commit.md' ':(literal)src/superclaude/skills/sc-implement-protocol/SKILL.md' ':(literal)src/superclaude/skills/sc-implement-protocol/refs/commit-step.md' ':(literal)src/superclaude/skills/sc-implement-protocol/refs/ledger.md' ':(literal)src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md' ':(literal)src/superclaude/skills/sc-reflect-protocol/SKILL.md' ':(literal)src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md' ':(literal)src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md' ':(literal)src/superclaude/skills/sc-workflow-protocol/SKILL.md' ':(literal)tests/core/test_project_claude_md_absolute_rules.py' ':(literal)tests/skills/test_implement_unattended.py' ':(literal)tests/skills/test_worker_contract.py' ':(literal).dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t9-rule-sites.md' ':(literal).dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/owner-answers.md' ':(literal).dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t9-test-4.md'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=446 of=446 truncated=no
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/attempt-2-20261228T120813Z-a46da89f.log sha256=a46da89fc9ff9facaebc1cb5bb7522a7a857fe3b0c6641274541f37457f7f79f bytes=61156 lines=446 redactions=0
@@ raw 1-446 sha256=a46da89fc9ff9facaebc1cb5bb7522a7a857fe3b0c6641274541f37457f7f79f
 .../artifacts/owner-answers.md                     | 14 +++++++
 .../artifacts/t9-rule-sites.md                     | 46 ++++++++++++++++++++++
 .../artifacts/t9-test-4.md                         |  8 ++++
 CLAUDE.md                                          |  2 +
 scripts/README.md                                  |  1 +
 src/superclaude/core/CLAUDE.md                     |  2 +-
 src/superclaude/core/WORKER-CONTRACT.md            |  8 ++--
 .../skills/sc-git-protocol/refs/commit.md          |  6 +--
 .../skills/sc-implement-protocol/SKILL.md          |  2 +-
 .../sc-implement-protocol/refs/commit-step.md      |  4 +-
 .../skills/sc-implement-protocol/refs/ledger.md    |  2 +-
 .../refs/managed-workspace.md                      |  2 +-
 .../skills/sc-reflect-protocol/SKILL.md            |  2 +-
 .../sc-reflect-protocol/refs/promotion-adapters.md |  2 +-
 .../sc-release-prep-protocol/refs/prep-items.md    |  2 +-
 .../skills/sc-workflow-protocol/SKILL.md           |  2 +-
 .../core/test_project_claude_md_absolute_rules.py  |  5 ++-
 tests/skills/test_implement_unattended.py          | 10 +++--
 tests/skills/test_worker_contract.py               | 20 +++++-----
 19 files changed, 108 insertions(+), 32 deletions(-)

diff --git a/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/owner-answers.md b/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/owner-answers.md
index 8577606e4a..848276047a 100644
--- a/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/owner-answers.md
+++ b/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/owner-answers.md
@@ -31,3 +31,17 @@ Question asked (by this worker, to the coordinator), with the report's path in i
 Message from the coordinator, quoted: "LAYOUT ANSWER: keep the submodule. This is my pick (decide run 20261228T084421Z-1442-layout) under the owner's words in chat on 2026-12-27: "for my approvals coming up, run /sc:decide and decide for yourself"; record it that way, not as the owner's words about the layout. Please add to the report and known notes: every worktree already carries about 1.4 GB of .dev today, so a fetching worktree costs about 0.6 GB more, not 2 GB more; and a force removal by hand loses unpushed commits inside .dev. Phase 4 may start. It does not cover the three later owner approvals. The task is still yours."
 
 This is the coordinator's pick, not the owner's words about the layout. The three later approvals are not covered.
+
+## Task 9: the staging rule, and who commits and pushes `.dev`
+
+Date: 2026-12-28
+
+Question: the two answers the plan's Task 9 asks for (the rule's wording, and the `.dev` branch workers commit to and who pushes it). This worker did not ask; the coordinator sent the picks with the task.
+
+Message from the coordinator, quoted: "Answers for task 9. These are my picks (decide run 20261228T104724Z-1442-task9, in the Coordinator checkout under .dev/decide/) under the owner's words in chat on 2026-12-27: "for my approvals coming up, run /sc:decide and decide for yourself". Record them in artifacts/owner-answers.md that way, not as the owner's words about these items:
+1. Rule wording: records stay always staged, inside the .dev repository; staging is still not committing; the wording keeps working where .dev is a plain folder. (The owner's own words on 2026-12-26 include "Yes to always staged".)
+2. Workers commit .dev to a branch named like their feature branch and push it; the coordinator pushes when the guard refuses, and the coordinator merges."
+
+These are the coordinator's picks, not the owner's words about these items. They do not cover the three later owner approvals.
+
+The wording below is this worker's text carrying out the two picks; for a `.dev` submodule. The project `CLAUDE.md` says, shortened to stay under its size limit: "Submodule `.dev`: `git -C .dev add tasks`; workers push a branch named like theirs; coordinator merges, pushes if denied." The installed `src/superclaude/core/CLAUDE.md` says: "where `.dev` is a submodule, `git -C .dev add tasks`" and "Where `.dev` is a submodule, a worker whose permission covers commit and push commits its records to a branch of the `.dev` repository named like its own feature branch and pushes it; for any other worker, or when a guard refuses, the coordinator does so, and the coordinator merges that branch."
diff --git a/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t9-rule-sites.md b/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t9-rule-sites.md
new file mode 100644
index 0000000000..d32c569b4d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t9-rule-sites.md
@@ -0,0 +1,46 @@
+# Task 9: every place that states the staging rule
+
+Chosen wording: see `owner-answers.md`, section "Task 9". A plain `.dev` folder keeps the old command unchanged; each changed site adds what to do when `.dev` is a submodule, so each reads true in both cases.
+
+## Rule files
+
+| Site | Changed | Plain folder | Submodule |
+|---|---|---|---|
+| `CLAUDE.md:35-39` | yes: one added paragraph (shortened to stay under the file's size limit) | true | true |
+| `src/superclaude/core/CLAUDE.md:37` | yes | true | true |
+
+## Installed primitives
+
+| Site | Changed | Plain folder | Submodule |
+|---|---|---|---|
+| `src/superclaude/skills/sc-workflow-protocol/SKILL.md:53` | yes | true | true |
+| `src/superclaude/skills/sc-implement-protocol/SKILL.md:148` | yes | true | true |
+| `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:3` | yes | true | true |
+| `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:36` | yes | true | true |
+| the same file, end of that line | yes: "needs the same staging again" | true | true |
+| `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1635` | yes | true | true |
+| `src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md:118` | yes | true | true |
+| `src/superclaude/core/WORKER-CONTRACT.md:43` | yes: the `full-submit` push exception now also names its own `.dev` records branch. This widens that one worker level by that one push | true | true |
+| `src/superclaude/core/WORKER-CONTRACT.md:45,46,332` | yes: the submodule form of each staging step | true | true |
+| `src/superclaude/skills/sc-git-protocol/refs/commit.md:14,46,59` | yes | true | true |
+| `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:137,141` | yes | true | true |
+| `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:55` ("Stage `.dev/tasks` and the files you changed") | unchanged: names the folder, gives no command; a test also holds the whole file fixed by an earlier owner decision | true | true: staged inside `.dev` with the command the rule files give |
+| `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md:69` | yes | true | true |
+| `commit-step.md:11` (a managed `commits.md` "is staged with `.dev/tasks`") | unchanged: names what it is staged with, not a command | true | true |
+| `launch-prompt.md:44`, `refs/unattended.md:146,159`, `commands/implement.md:111`, `commands/workflow.md:96`, `sc-workflow-protocol/SKILL.md:55`, `sc-issue-protocol/refs/claim.md:132`, `refs/chains.md:47`, `sc-issue-protocol/SKILL.md:17`, `commands/issue.md:16` | unchanged: they say not to stage, or who stages, or refer to lines listed above | true | true |
+| `sc-git-protocol/refs/safety.md:84`, `refs/commit.md:27` | unchanged: what staging never widens or never does | true | true |
+| `sc-release-prep-protocol/SKILL.md:53,59`, `core/HOW-WE-WORK.md:428` and its other `.dev/tasks` paths | unchanged: paths and scripts, no staging command | true | true |
+| `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` (reads `.dev/tasks` paths of one repository; states no rule) | unchanged | true | true: it sees no record paths in the code repository |
+
+`plugins/superclaude/` does not exist in this repository.
+
+## Test files that pin the rule
+
+| File | Pins | Changed |
+|---|---|---|
+| `tests/core/test_project_claude_md_absolute_rules.py` | a hash of the `CLAUDE.md` section, the phrase `git add .dev/tasks`, the file's size limit | yes: the hash only; the limit is not raised |
+| `tests/skills/test_implement_unattended.py:541-562` | three whole lines | yes |
+| `tests/skills/test_worker_contract.py` (lines 3867-3907, 4368, 4445, 4477, 4538-4548) | whole lines of the installed sites | yes, where the site's line changed |
+| `tests/unit/test_shadow_results_rules.py` | "always staged" and `.dev/tasks/` on one line of the core rule file | unchanged: the sentence is kept |
+| `tests/evidence/test_gitignore_evidence.py`, `tests/release_prep/test_propose.py`, `tests/vcs/test_stage_plan_bulky_evidence.py` | the phrase only in a comment or description | unchanged |
+| `tests/cli/reflect/fixtures/panel_lint_legacy/adversarial/merged-verdict.yaml` | a saved review | left alone, as the plan says |
diff --git a/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t9-test-4.md b/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t9-test-4.md
new file mode 100644
index 0000000000..c464ee79ff
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t9-test-4.md
@@ -0,0 +1,8 @@
+argv: uv run pytest tests/core/test_project_claude_md_absolute_rules.py tests/skills/test_implement_unattended.py tests/skills/test_worker_contract.py tests/unit/test_shadow_results_rules.py tests/skills/test_issue_protocol.py tests/skills/test_scripts_folder_index.py tests/skills/test_api_error_recovery_run.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=52 truncated=no
+raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/t9-test-4-20261228T120604Z-0405359a.log sha256=0405359ad28bda8019bc3d8fbfcd7a98a824700e914f2de20d62445a6c512a3e bytes=4374 lines=52 redactions=0
+@@ raw 52-52 sha256=1869b2a05995b8a70ba65382479c46715188085c6f4d2f538077085328169c8c
+2444 passed, 12 skipped, 1 warning in 39.67s
diff --git a/CLAUDE.md b/CLAUDE.md
index a129526bd3..ee952152e4 100644
--- a/CLAUDE.md
+++ b/CLAUDE.md
@@ -36,6 +36,8 @@ See also: memory `feedback_claude_dir_gitignored.md`.
 
 `.dev/tasks/` is always staged (`git add .dev/tasks`): task packages, `progress.md` ledgers and each package's `artifacts/` included. Never gitignore it, never leave it untracked, and never write "never stage" about it in a plan, prompt or memory. Staging is not committing: commit only when asked.
 
+Submodule `.dev`: `git -C .dev add tasks`; workers push a branch named like theirs; coordinator merges, pushes if denied.
+
 ## ABSOLUTE RULE: PR Target = Fork (`IronbellyOrg/IronClaude`), NEVER Upstream
 
 **SuperClaude upstream (`SuperClaude-Org/SuperClaude_Framework`) is never pushed to or interacted with.** No push, fetch or pull from it; no PR, issue, comment, review or reaction there; no remote pointing at it; and no tool call (gh, git or Orca) and no gh or Orca link flag that resolves to it. The fetch and pull ban is the literal reading of "interacted with".
diff --git a/scripts/README.md b/scripts/README.md
index 010c7d2984..01abfb0f71 100644
--- a/scripts/README.md
+++ b/scripts/README.md
@@ -8,6 +8,7 @@ This fork is not published to PyPI, so there is no publishing script or workflow
 
 | File | What it does |
 |------|--------------|
+| `dev_submodule_probe.py` | Shows how git and pre-commit behave with `.dev` as a submodule, in throwaway repositories |
 | `release_prep.py` | Read-only checks for `/sc:release-prep`: where a release prep stands and whether it is done |
 | `release_prep_write.py` | The fixed edits and the two commits of a release prep |
 | `gen_retired_install_data.py` | Generates the list of files an earlier release shipped that the installer now removes |
diff --git a/src/superclaude/core/CLAUDE.md b/src/superclaude/core/CLAUDE.md
index 8ffd4bdf96..b5b2af02a5 100644
--- a/src/superclaude/core/CLAUDE.md
+++ b/src/superclaude/core/CLAUDE.md
@@ -34,7 +34,7 @@ The Flag column is advisory: these are hints Claude may honour, not options ever
 1. **UV only** — never `python -m` or bare `pip`
 2. **Parallel by default** — batch independent tool calls; sequential only for true dependencies
 3. **Confidence check** — ≥90% proceed, 70-89% present options, <70% ask. Trigger surface is not just code edits: run it (or its lightweight form — verify the specific token via `--help`/grep/file read/`mcp__litellm__augment_code-augment_code_search` (else `mcp__auggie__codebase-retrieval`)) BEFORE any reply that suggests an action, emits a command/snippet, or names a specific flag/path/function/version. Recommendation = action.
-4. **Git** — feature branches only; never commit directly to master/main. `.dev/tasks/` is always staged (`git add .dev/tasks`): packages, ledgers and each package's `.dev/tasks/<pkg>/artifacts/` included. `.dev/decide/shadow/` (Decide's side-by-side results) has the same always-staged rule. Never gitignore it, never leave it untracked. Staging is not committing. The project-root `artifacts/` is a different folder and is never staged
+4. **Git** — feature branches only; never commit directly to master/main. `.dev/tasks/` is always staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`): packages, ledgers and each package's `.dev/tasks/<pkg>/artifacts/` included. `.dev/decide/shadow/` (Decide's side-by-side results) has the same always-staged rule. Never gitignore it, never leave it untracked. Staging is not committing. Where `.dev` is a submodule, a worker whose permission covers commit and push commits its records to a branch of the `.dev` repository named like its own feature branch and pushes it; for any other worker, or when a guard refuses, the coordinator does so, and the coordinator merges that branch. The project-root `artifacts/` is a different folder and is never staged
 5. **Output paths** — write files next to their source or to the `--output` dir the CLI command specifies; `docs/generated/` holds generated documentation, not a general output sink
 6. **Finish what you start** — no TODO stubs for core logic; if you begin a feature, complete it to working state
 7. **Scope discipline** — build exactly what's asked; no speculative additions
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index aaebe3391d..975b3b2273 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -40,10 +40,10 @@ These rules bind a command run with `--unattended`. Without the flag a command b
   - Under `--unattended` with no report directory, or with both a directory-valued output flag and `--report-dir`, the command does no work, writes nothing, and prints in chat the exact error `unattended mode needs exactly one report directory: --report-dir <dir>, or this command's own directory output flag`; WC-5 then gives `failed` because no report exists.
   - The worker passes the contract path as `worker_done --report-path`. Orca does not check the file, so the coordinator opens it.
 - **WC-8. No Orca fan-out from inside a command.** A command never calls `worker-start`, `dispatch` or `task-create`. Fan-out that needs Orca records is split into separate Tasks by the coordinator.
-- **WC-9. No outward action from a worker; local commits only by grant.** Under `--unattended` every outward default (push, merge into a shared branch, PR, GitHub post, install on a shared or real target, VM, paid external run) is off, and no brief can turn it on (decision D4); the coordinator performs those actions (section 4). The one exception is the governed work agent at level `full-submit` (line 23 of the definitions): the Full Submit go lets it commit, push its own feature branch, open its pull request and run that pull request's own review replies, thread resolutions, re-trigger comments and clean-review summary comment (the `/sc:pr-submit --monitor 3` run), and nothing else. The exception does not cover a plan package that the plan gate refuses (Git and GitHub ownership rules); the owner's publish-ok record is the only way past a refusal. A worker still performs no paid external run; the coordinator performs it, and a live model run named in the approved plan needs no separate cost go from the owner (standing order O7), because the plan's approval is the go. A coordinator's commit, push and pull request for a worker whose launch guard blocks them follow standing order O3, so "the coordinator performs those actions" stays true.
+- **WC-9. No outward action from a worker; local commits only by grant.** Under `--unattended` every outward default (push, merge into a shared branch, PR, GitHub post, install on a shared or real target, VM, paid external run) is off, and no brief can turn it on (decision D4); the coordinator performs those actions (section 4). The one exception is the governed work agent at level `full-submit` (line 23 of the definitions): the Full Submit go lets it commit, push its own feature branch (and, where `.dev` is a submodule, commit its records inside `.dev` and push them to the `.dev` branch of the same name), open its pull request and run that pull request's own review replies, thread resolutions, re-trigger comments and clean-review summary comment (the `/sc:pr-submit --monitor 3` run), and nothing else. The exception does not cover a plan package that the plan gate refuses (Git and GitHub ownership rules); the owner's publish-ok record is the only way past a refusal. A worker still performs no paid external run; the coordinator performs it, and a live model run named in the approved plan needs no separate cost go from the owner (standing order O7), because the plan's approval is the go. A coordinator's commit, push and pull request for a worker whose launch guard blocks them follow standing order O3, so "the coordinator performs those actions" stays true.
   - The only git write a brief may authorize is the worker session's end-of-Task local commit, made only when (1) the brief quotes, word for word, the user's instruction naming a local commit for that Task, (2) the worker runs alone in its own child worktree created by Orca (WC-11), and (3) the command has exited with `worker_status: succeeded`. Per-task commits inside `/sc:implement` (K3) are not part of this grant: they are delivered as `/sc:implement --commit-tasks`, typed by the person in an ordinary attended session, and they fall only at the commit positions Q8a, R0 and L0, between a task's `complete` line and the next task's start, and never while a member of a parallel batch lacks `complete`. `--commit-tasks` is refused under `--unattended` (`E-COMMIT-PRECONDITION reason=unattended`), and the pins it adds under `refs/superclaude/implement/` stay within the refs the last bullet of this rule allows.
-  - The worker then reads coordinator follow-ups, refuses on a detached HEAD, the default branch or any path outside its report directory, `report_path`, `artifacts` and `.dev/tasks`, stages with `git add -- <paths>` plus `.dev/tasks`, commits with `git commit --only -- <paths>` and never `--no-verify`, never pushes, and gives the commit ID in its `worker_done` body; a refused or failed commit is reported as WC-5 states. A command's own commit step stays off under `--unattended`.
-  - Outside that grant a worker never runs `git add` (including `git add .dev/tasks`), never commits, never moves HEAD and never touches a remote: the coordinator stages `.dev/tasks` (section 4). The skills that stage it themselves (`~/.claude/skills/sc-implement-protocol/refs/managed-workspace.md`, `~/.claude/skills/sc-implement-protocol/refs/ledger.md`, `~/.claude/skills/sc-workflow-protocol/SKILL.md`) defer that staging under `--unattended`.
+  - The worker then reads coordinator follow-ups, refuses on a detached HEAD, the default branch or any path outside its report directory, `report_path`, `artifacts` and `.dev/tasks`, stages with `git add -- <paths>` plus `.dev/tasks` (where `.dev` is a submodule, `git -C .dev add -- tasks`, committed inside `.dev`), commits with `git commit --only -- <paths>` and never `--no-verify`, never pushes, and gives the commit ID in its `worker_done` body; a refused or failed commit is reported as WC-5 states. A command's own commit step stays off under `--unattended`.
+  - Outside that grant a worker never runs `git add` (including `git add .dev/tasks`), never commits, never moves HEAD and never touches a remote: the coordinator stages `.dev/tasks` (section 4). Where `.dev` is a submodule, that staging is `git -C .dev add tasks`; apart from the `full-submit` exception above, the coordinator commits and pushes the `.dev` records, also when a guard refuses that worker, and the coordinator merges the `.dev` branch. The skills that stage it themselves (`~/.claude/skills/sc-implement-protocol/refs/managed-workspace.md`, `~/.claude/skills/sc-implement-protocol/refs/ledger.md`, `~/.claude/skills/sc-workflow-protocol/SKILL.md`) defer that staging under `--unattended`.
   - A worker that finds `index.lock` in its worktree does not report `blocked` at once. It waits 1, then 2, then 3, then 4 seconds (about 10 seconds in all), checks again after each wait and carries on as soon as the lock is gone. If the lock is still there after the fourth wait, the worker reports `blocked` with the lock's actual path (the path git itself reports for that worktree; a linked worktree keeps its index outside a literal `.git/` folder) and its age from its modification time; the age is a hint and not proof that a writer crashed. The worker never deletes, moves or edits the lock. The wait is not raised for long hooks, and no environment change is added to Orca calls.
   - `/sc:implement`'s private-index snapshots, its `refs/superclaude/implement/` refs and its revert stay allowed.
 - **WC-10. Liveness during long waits.** The worker sends heartbeats at the cadence its preamble sets. A command step that blocks a single Bash call for longer than 4 minutes (a poll wait, a long eval) must be split into waits of at most 4 minutes so the session can heartbeat between them. A command's own Agent-tool fan-out (kept unchanged by WC-7) can hold the session longer than the cadence with no way to heartbeat; that gap is accepted, not required away, because commands may not call Orca and the subagents may not send lifecycle messages (WC-7). The coordinator therefore treats a missing heartbeat as absence, never as death: it never stops, retries or releases a worker because a heartbeat is late, and it stops, retries or releases only on Orca's stall proofs or the person's recorded stop under WC-6. Absence past the deadline in "Liveness supervision" (section 4) authorizes only read-only probes, a typed nudge and a direct question to the worker, in that order. A worker that announced a long step with `expect_silence_min` gets no nudge or typed text before that window ends; read-only probes still run. A Bash call that starts a long job makes the job itself the background task (`run_in_background` true) and never hides it behind a lone `&` inside the command, because the tracked task then ends at once and nothing is left to watch; the detached-background gate hook refuses that form.
@@ -329,7 +329,7 @@ A WC-3 re-invocation keeps every token of the `Command:` line and only adds the
 - Progress posts (issue comments, project fields) are such actions, made from contracts the coordinator has read; workers report progress only through heartbeats and `worker_done` (WC-5, WC-10).
 - PRs go only through `/sc:pr-submit --monitor 3`, run in an ordinary top-level session as decision D3 states, never as a worker, or by the coordinator under standing order O3 when the launch guard blocks the worker's own run. A governed work agent at level `full-submit` is the one exception (Full Submit go). Its permission to push is the one branch recorded for its issue, which a script read from the worktree when it wrote the launch record (H7): the launch-level guard and the git pre-push hook refuse a push to any other branch.
 - Before any push that would publish worker commits the person has not seen, the coordinator shows them to the person and pushes only on the person's go; no earlier pre-authorization waives this, except the person's own typed `/sc:pr-submit --monitor 3` line or the Full Submit go in the next sentence, which belong to the launched agent's own run and never to the coordinator. At Full Submit the launched agent pushes only its own feature branch to origin and opens the pull request through /sc:pr-submit; the owner's Pipeline value plus an approval in the `Approved` field is the go for that issue only. That go is given before the commits exist. It covers only that issue's first push, its pull request and the fast-forward fix pushes of the one `/sc:pr-submit --monitor 3` run the launched agent starts in its own top-level session; it never covers a merge, a force push, a push to the default or a protected branch, a branch deletion or any other push. No worker other than the governed work agent at level `full-submit` types the run line, and never the coordinator, except under standing order O3. The owner's approval of the pull request is the person's go for the coordinator's push under standing order O3. The go does not cover a plan package whose review failed: it is conditioned on the plan gate passing at push time, on the head the launched agent reported in its stop line, or on a publish-ok record that is valid for that head (the gate reads the record). Under the owner's approval of 2026-12-04 (issue 1147) the coordinator may write that record, with `superclaude issue-pipeline publish-ok`, when the owner's own chat order names the publish and only under that issue's grant row; the record binds the order to the head and to the refused package ids and ends when the head moves. The record lifts only the plan gate and is no push go: a push still follows the rules above (the launched agent's own run, or the coordinator under standing order O3). The go ends when that run ends, when the pull request is merged or closed, or when the branch head moves to a commit the run did not make; the next push, and a new run, then need the person's own typed go. The coordinator never pushes worker commits on that basis; for every other push the rule above stands. The owner approved amendment A5 on 2026-12-03 (issue 771): the go for level `full-submit` is given to a governed work agent (section 1) as the Full Submit rules above describe, and the launched agent records its own pull request number on the `pull_request:` line of its result file. A commit grant covers one Task and ends at that Task's `worker_done`.
-- The coordinator commits or merges in a worktree only when no worker runs there and no `/sc:implement` Task there is frozen (below). It compares `git status --porcelain` with the settled contracts and reports unlisted paths, stages explicit paths plus `.dev/tasks` at every commit and again at the end of the run, which satisfies the repo's always-staged rule for worker sessions, commits with `git commit --only -- <paths>`, treats "nothing to commit" as success, and stops and reports on any hook rewrite, hook failure or conflict, never `--no-verify`. The commit of standing order O3 uses this rule, so O3 adds no new git form.
+- The coordinator commits or merges in a worktree only when no worker runs there and no `/sc:implement` Task there is frozen (below). It compares `git status --porcelain` with the settled contracts and reports unlisted paths, stages explicit paths plus `.dev/tasks` at every commit and again at the end of the run (inside `.dev` where it is a submodule), which satisfies the repo's always-staged rule for worker sessions, commits with `git commit --only -- <paths>`, treats "nothing to commit" as success, and stops and reports on any hook rewrite, hook failure or conflict, never `--no-verify`. The commit of standing order O3 uses this rule, so O3 adds no new git form.
 - The plan or brief records who owns each PR.
 
 ### Owner standing orders
diff --git a/src/superclaude/skills/sc-git-protocol/refs/commit.md b/src/superclaude/skills/sc-git-protocol/refs/commit.md
index eafc0a86c4..f1b14fabd8 100644
--- a/src/superclaude/skills/sc-git-protocol/refs/commit.md
+++ b/src/superclaude/skills/sc-git-protocol/refs/commit.md
@@ -11,7 +11,7 @@ Loaded for `add` and `commit`, together with `safety.md`. The checks, the lists
 | `add <path>...` | `git --literal-pathspecs add --pathspec-from-file=<pathspec file> --pathspec-file-nul` |
 | `commit <path>...` | `git --literal-pathspecs commit --only -F <message file> --pathspec-from-file=<pathspec file> --pathspec-file-nul` |
 | `commit` with no path | `git commit -F <message file>` |
-| staging `.dev/tasks` | `git add -- .dev/tasks` |
+| staging `.dev/tasks` | `git add -- .dev/tasks` (with `.dev` a submodule, `git -C .dev add -- tasks`) |
 
 A commit with no path has no `--only` and no pathspec file, so that exactly the index the person staged is committed and no unstaged edit of a partly staged file is pulled in. No argv carries a token of the forbidden list in `safety.md`.
 
@@ -43,7 +43,7 @@ The pathspec file holds the paths of `pathspec_file.content`, each ended by a NU
 
 ### Stage
 
-8. Commit of paths: write the pathspec file, print the path list, run the `add` shape, then run `git add -- .dev/tasks` when that folder exists. The order is fixed: the named paths and `.dev/tasks` are staged first, and then only the named paths are committed. The person's other staged changes stay staged, because `--only` leaves them out.
+8. Commit of paths: write the pathspec file, print the path list, run the `add` shape, then run `git add -- .dev/tasks` (with `.dev` a submodule, `git -C .dev add -- tasks`) when that folder exists. The order is fixed: the named paths and `.dev/tasks` are staged first, and then only the named paths are committed. The person's other staged changes stay staged, because `--only` leaves them out.
 9. Commit with no path: nothing is staged before the commit.
 
 ### Protect, then write
@@ -56,7 +56,7 @@ The pathspec file holds the paths of `pathspec_file.content`, each ended by a NU
 12. Run `git rev-parse HEAD`. When it differs from the parent, run `git rev-list --parents -n 1 HEAD` (exactly one parent, and it is the remembered parent) and `git diff-tree --no-commit-id --name-only -r -z HEAD` (the changed paths).
 13. Classify with the table in `safety.md`. The commit is `committed` when the exit status is 0, HEAD has the remembered parent as its only parent, and every changed path is in S. HEAD changed but a changed path is outside S: `hook-rewrite-committed`. Exit 0 with HEAD unchanged is not a success: report it as unexplained and stop.
 14. Take the second snapshot and make the comparison of steps 5 to 7 of "Protecting work outside the commit set" in `safety.md`. A damage report or an unverified comparison stops the run even when the commit succeeded, and the pin is then kept.
-15. Commit with no path: run `git add -- .dev/tasks` now, also after a refusal, so that package files are not left unstaged. It never widens the commit that was just made.
+15. Commit with no path: run `git add -- .dev/tasks` (with `.dev` a submodule, `git -C .dev add -- tasks`) now, also after a refusal, so that package files are not left unstaged. It never widens the commit that was just made.
 
 `vcs verify` is built for the boundaries of `/sc:implement`: it needs a boundary key and the `Implement-Boundary` trailer, which a `/sc:git` commit does not carry. For a `/sc:git` commit it answers `uncertain` with `trailer-missing`; do not read that as a failed commit, and take the class from steps 12 and 13.
 
diff --git a/src/superclaude/skills/sc-implement-protocol/SKILL.md b/src/superclaude/skills/sc-implement-protocol/SKILL.md
index 4a71e96e0b..77dfcfd8c4 100644
--- a/src/superclaude/skills/sc-implement-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-implement-protocol/SKILL.md
@@ -145,7 +145,7 @@ Q1 EXEC    Implement only that task. Touched files = paths this task created or
 Q1b CHECK  After Q1 and each later fix, repair or retry write, before its Q2: `superclaude evidence check --files <every file the task wrote>`; repair a refusal at once with `superclaude evidence capture --from` when the Repair rule in `refs/evidence.md` proves the file is new, else with the copy command there, which leaves the file in place. An `EVIDENCE-H1` refusal is the exception there: never repaired, only reported.
 Q2 DIFF    `git diff "$start"` (tree-ish vs worktree — not `..WORKTREE`, which is not a Git revision).
            Scope to Ti touched files when possible. This is the increment since Q0, including uncommitted prior-task files only if they were edited again.
-           Untracked files in the touched set are part of the review package: if the path exists in `$start`, diff vs `git show "$start:<path>"`; else include full new-file contents (`git diff --no-index -- /dev/null <file>` or Read). Do not `git add` to the user index for this snapshot (that is not the `.dev/tasks/` rule: `.dev/tasks/` is always staged, `git add .dev/tasks`). An empty `git diff` with new untracked writes is not `cannot-verify`.
+           Untracked files in the touched set are part of the review package: if the path exists in `$start`, diff vs `git show "$start:<path>"`; else include full new-file contents (`git diff --no-index -- /dev/null <file>` or Read). Do not `git add` to the user index for this snapshot (that is not the `.dev/tasks/` rule: `.dev/tasks/` is always staged, `git add .dev/tasks`, or `git -C .dev add tasks` where `.dev` is a submodule). An empty `git diff` with new untracked writes is not `cannot-verify`.
 Q2b DEPENDENTS For up to 5 symbols whose definition, signature or behaviour the diff changed, list the dependents whose file is not in the task's touched set. Run state fresh: `codegraph_callers`, `codegraph_impact` at depth 1 and, when the change moved a call, `codegraph_callees` (rows about files this run changed are leads). Floor: Grep `\b<symbol>\b` over the repo and Read the hits. Not fresh → floor only, and append the `graph:*` line to `codegraph.md`; Q2b never interrupts the run and never changes a verdict. The list goes into the `{diff}` slot content with the run state (`refs/qa.md`); it is context for the reviewer, never an edit, never a wider touched set, and a finding only through the existing four-question checklist.
 Q3 REVIEW  Load refs/qa.md. Reviewer (not the implementer voice) fills:
              - For each Ti.ACk: met | unmet + citation
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md b/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
index 63527311d1..60cda0d648 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
@@ -134,11 +134,11 @@ S, the commit set, is the `commit_paths` list of the step 1 `stage-plan` result;
 | 2 | Write the message to `message_path` (outside the work tree), then `vcs check-message --file <message_path> --implement`. One rewrite is allowed; a second refusal is `reason=message` | agent, helper | temp file |
 | 3 | Write `pathspec_file.content` to `pathspec_file.path` (`commit-paths-<key>-a<n>.txt` beside `commits.md`, NUL-delimited S), then append and flush the `prepared` line: `paths=` is `pathspec_file.sha256`, `plan=` and `source=` are the sha256 of the managed plan file and `source.md` (`-` in a legacy run) | agent | `commits.md`, path file |
 | 4 | `vcs stage-plan ... --candidate` prints `candidate_tree`; pin it create-only with `git update-ref <boundary_ref> <candidate_tree> ""` (`boundary/<key>-a<n>`); another target is `pin-conflict` | helper, agent | ref |
-| 5 | Print the full list of S, then `git` + `add_argv` (a `--literal-pathspecs` add with `--pathspec-from-file` and `--pathspec-file-nul`), then `git add -- .dev/tasks` when it exists and is not ignored | agent | index |
+| 5 | Print the full list of S, then `git` + `add_argv` (a `--literal-pathspecs` add with `--pathspec-from-file` and `--pathspec-file-nul`), then `git add -- .dev/tasks` (with `.dev` a submodule, `git -C .dev add -- tasks`) when it exists and is not ignored | agent | index |
 | 6 | Snapshot the work tree (outside-S rules below) and pin it create-only as `boundary-wt/<key>-a<n>` | agent | ref |
 | 7 | `git` + `commit_argv` (a `--literal-pathspecs` commit with `--only`, `-F <message_path>` and the same path file), Bash timeout 600000 ms, `GIT_TERMINAL_PROMPT=0` | agent | commit |
 | 8 | `vcs verify --key <64 hex> --attempt <n> --parent <40 hex> --candidate-ref <boundary ref> --worktree-ref <boundary-wt ref> --exit <status of step 7> --ledger <progress.md> --sidecar <commits.md>`; `--exit=-1` when a host hook refused the call before git ran | helper | nothing |
-| 9 | Append the terminal line. It is not part of the commit it records: a managed run stages it with `.dev/tasks` and it enters the next boundary commit; a legacy sidecar is never staged | agent | `commits.md` |
+| 9 | Append the terminal line. It is not part of the commit it records: a managed run stages it with `.dev/tasks` and it enters the next boundary commit (where `.dev` is a submodule it is committed in the `.dev` repository instead); a legacy sidecar is never staged | agent | `commits.md` |
 
 **Skipped settlement.** `stage-plan` says `nothing` with `reason=empty` (no path remains in S), or `mixed-authorization` (a batch with a member outside an `on` segment; reconcile names `record-skipped`): append `T<ids>: commit skipped key=<key> reason=empty` or `reason=mixed-authorization` through the `record-skipped` action. No commit, no other write. The final summary lists a mixed batch's files.
 
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/ledger.md b/src/superclaude/skills/sc-implement-protocol/refs/ledger.md
index 5556fff8a7..bc68885c13 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/ledger.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/ledger.md
@@ -1,6 +1,6 @@
 # Ledger grammar
 
-One markdown file per run. Append-only. UTF-8, `\n` endings, no wrapping of record lines. Do not `git add` a legacy ledger under `.dev/implement/`. A managed package's ledger (`<pkg>/progress.md`) sits under `.dev/tasks/`, which is always staged (`git add .dev/tasks`).
+One markdown file per run. Append-only. UTF-8, `\n` endings, no wrapping of record lines. Do not `git add` a legacy ledger under `.dev/implement/`. A managed package's ledger (`<pkg>/progress.md`) sits under `.dev/tasks/`, which is always staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`).
 
 ## Location
 
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md b/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md
index 043af3133f..b7b56d6d4c 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md
@@ -33,7 +33,7 @@ This runs **before** the missing-file check on the invoked path (SKILL.md "Manag
 - Task-owned evidence and delegate reports live under `<pkg>/artifacts/` and are cited as `./artifacts/<file>:<line>` in `evidence=`. Evidence files there are Markdown summaries (`superclaude evidence capture`, `refs/evidence.md`), never raw output; the retry ladder's own files follow `refs/retry.md`. Delivery paths in `files=` and `evidence=` are repo-relative and canonical. The retry ladder (`refs/retry.md`) keeps its files under `<pkg>/artifacts/retries/`: briefs flat as `T<id>_brief-<n>.md` and every other retry file in a per-task `T<id>/` folder. A failed attempt's cited artifacts are moved, never deleted, to `<pkg>/artifacts/retries/T<id>/artifacts-<k>/`.
 - Optional delegates (e.g. `sc:adversarial`, `sc:reflect`) get an explicit root below `<pkg>/artifacts/<name>/`; consume only returned paths whose realpath is inside `<pkg>/artifacts/`, else treat them as missing. `sc:adversarial` writes its own `<root>/adversarial/` child (use its returned `artifacts_dir`). Invoke `sc:reflect` only with `--no-promote`: `/sc:implement` is the sole mover. Give `sc:reflect` a fresh dedicated per-run `--output` directory, e.g. `<pkg>/artifacts/reflect/<mode>-<runid>/`: never `<pkg>`, `<pkg>/artifacts`, or a directory holding a report you pass as input (a prior run's folder). Reflect's own input-snapshot exclusion and overlap guard (sc-reflect-protocol `SKILL.md` §4.0 Step 0.4 `REFLECT_OUTPUT_ROOT`) govern; do not restate or reimplement them here. No mandatory heavy review. A delegate's raw output (logs, transcripts, saved prompts, raw captures) goes to `.dev/evidence/<slug>/`: after the delegate returns, handle each raw file it left under `artifacts/` by the Repair rule in `refs/evidence.md`: moved when that rule proves it is new, otherwise copied as that rule says and left in place. Only the delegate's report or contract, and the summaries, are kept as the delegate's output in `<pkg>/artifacts/<name>/`.
 - Run task checks so they leave no stray byproducts (e.g. `PYTHONDONTWRITEBYTECODE=1`); remove caches/temp files a check created before Q2, because Q0 snapshots sweep all non-ignored untracked files.
-- `.dev/tasks/` is always staged (`git add .dev/tasks`): the package, its `progress.md` ledger and `artifacts/` included. Never gitignore it, never leave it untracked, and never write "do not stage" about it in a ledger note or report. Staging is not committing. After the helper moves a package to `done/`, the new path needs `git add .dev/tasks` again.
+- `.dev/tasks/` is always staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`): the package, its `progress.md` ledger and `artifacts/` included. Never gitignore it, never leave it untracked, and never write "do not stage" about it in a ledger note or report. Staging is not committing. After the helper moves a package to `done/`, the new path needs the same staging again.
 - A defective saved prompt moved by the saved-prompt recovery (`refs/qa.md`, "Defective saved prompt (recovery)") lives at `<pkg>/artifacts/superseded-prompts/` with its `README.md`. It is moved with a file move that never replaces an existing file (the helper rule below covers packages only) and is never deleted. Like `artifacts/retries/`, the folder must be a real directory: the helper refuses a symlink there (`E-ARCHIVE-PACKAGE`).
 - At ledger creation append, right after the header:
 
diff --git a/src/superclaude/skills/sc-reflect-protocol/SKILL.md b/src/superclaude/skills/sc-reflect-protocol/SKILL.md
index feff054044..3248ee06e8 100644
--- a/src/superclaude/skills/sc-reflect-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-reflect-protocol/SKILL.md
@@ -1632,7 +1632,7 @@ On normal completion, the checkpoint's `state` field transitions `pending` → `
 
 **Rollback.** Every promotion-log entry includes the inverse `mv` command. Reflect itself never auto-rolls-back (deferred to v1.1 — see §19).
 
-**Git status.** Reflect does NOT `git add` moved files. Operator stages and commits. The `task` adapter moves folders under `.dev/tasks/`, which is always staged (`git add .dev/tasks`): re-stage it after the move.
+**Git status.** Reflect does NOT `git add` moved files. Operator stages and commits. The `task` adapter moves folders under `.dev/tasks/`, which is always staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`): re-stage it after the move.
 
 ### 14.5.6 Output: `promotion-log.yaml`
 
diff --git a/src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md b/src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md
index 5510c95b83..f4f96c3372 100644
--- a/src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md
+++ b/src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md
@@ -115,7 +115,7 @@ Where `<destination>` and `<source>` are the absolute paths recorded in the same
 2. The source path is currently empty (or did not get re-created by a subsequent reflect run).
 3. No downstream tooling has consumed the promoted artifact in a way that would be broken by the rollback (e.g., git commits, release tags).
 
-Reflect does NOT `git add` moved files. Operator stages and commits both the original promotion and any subsequent rollback. A `task` adapter move or rollback changes paths under `.dev/tasks/`, which is always staged (`git add .dev/tasks`).
+Reflect does NOT `git add` moved files. Operator stages and commits both the original promotion and any subsequent rollback. A `task` adapter move or rollback changes paths under `.dev/tasks/`, which is always staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`).
 
 **Rollback log discoverability.** The `rollback_command` field is emitted on EVERY promotion-log entry, including:
 
diff --git a/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md b/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
index b299f8d39a..4b1935e72d 100644
--- a/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
+++ b/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
@@ -66,4 +66,4 @@ Proves: `docs/releases/vX.Y.Z.md` exists and holds no template token. Above the
 
 ### `scope`
 
-Proves: every path in the index (every path the merge changed, in the pull request form) is one of the four fixed prep paths, `docs/releases/vX.Y.Z.md`, or a file under `.dev/tasks/`. The first other path fails it, named in the detail. Two more readings are added to that rule: the staged paths of the `--docs` check (a task file or a path outside the protected folders passes; a staged prep path or a path inside a protected folder fails), and, in the pull request form, the paths a commit of the pull request changed (the docs commit or a review fix, unless they are inside a protected folder). Not repairable by an edit: that path is not one of the five and is not this skill's, so the skill does not unstage or delete it. STOP `E-CHECK` naming the path; the owner decides what to do with it. Staged task files pass the leg and are not a failure: the detail says how many there are and that they must stay out of the prep commit, which the writer's `commit` call does.
+Proves: every path in the index (every path the merge changed, in the pull request form) is one of the four fixed prep paths, `docs/releases/vX.Y.Z.md`, a file under `.dev/tasks/`, or the `.dev` submodule entry. The first other path fails it, named in the detail. Two more readings are added to that rule: the staged paths of the `--docs` check (a task file or a path outside the protected folders passes; a staged prep path or a path inside a protected folder fails), and, in the pull request form, the paths a commit of the pull request changed (the docs commit or a review fix, unless they are inside a protected folder). Not repairable by an edit: that path is not one of the five and is not this skill's, so the skill does not unstage or delete it. STOP `E-CHECK` naming the path; the owner decides what to do with it. Staged task files pass the leg and are not a failure: the detail says how many there are and that they must stay out of the prep commit, which the writer's `commit` call does.
diff --git a/src/superclaude/skills/sc-workflow-protocol/SKILL.md b/src/superclaude/skills/sc-workflow-protocol/SKILL.md
index b05a7d21b6..9c0bf636d8 100644
--- a/src/superclaude/skills/sc-workflow-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-workflow-protocol/SKILL.md
@@ -50,7 +50,7 @@ STOP codes in the ref. No package, no plan file, no yaml on a pre-creation STOP.
 
 **`--revise <package-dir> --review <REPORT.md>`:** the source requirement is waived. After the checks of `refs/input-parse.md` (existing package under `.dev/tasks/to-do/` with plan, `source.md` and contract, and an existing report; else STOP `E-BAD-FLAG`), Waves 0 to 4 are skipped: no new package and no `source.md` is created at Wave 0. The counts come from the `finding_counts` of the given REPORT.md, or its graded rows, as `refs/remediation.md` says, and the run enters Wave 4R directly with `<old-id>` = the given package; then Wave 5 as usual.
 
-`.dev/tasks/` is always staged (`git add .dev/tasks`): the package and its `artifacts/` included. Never gitignore it, never leave it untracked, and never write "never stage" about it in a generated plan (Constraints included). Staging is not committing.
+`.dev/tasks/` is always staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`): the package and its `artifacts/` included. Never gitignore it, never leave it untracked, and never write "never stage" about it in a generated plan (Constraints included). Staging is not committing.
 
 Under `--unattended` that staging is deferred to the coordinator (`~/.claude/WORKER-CONTRACT.md`): this run does not stage `.dev/tasks`. Also apply the `## Unattended mode` section of the `workflow` command file: the installed copy `~/.claude/commands/sc/workflow.md`, or the project copy `.claude/commands/sc/workflow.md`.
 
diff --git a/tests/core/test_project_claude_md_absolute_rules.py b/tests/core/test_project_claude_md_absolute_rules.py
index fec8ff66aa..e0508c45ff 100644
--- a/tests/core/test_project_claude_md_absolute_rules.py
+++ b/tests/core/test_project_claude_md_absolute_rules.py
@@ -37,7 +37,10 @@ _SECTION_SHA256 = {
     # Owner's yes to rewording them and refreshing this pin: "1689 - yes", chat, 2026-12-24,
     # relayed by the coordinator.
     _CLAUDE_DIR_RULE: "67a2a2ea35222243b953e567858abec800b231f29501d134f93959c7473750a4",
-    _DEV_TASKS_RULE: "bc9ce6b9c6a46c16827c158245a37eb5728b597c42c47fdcfa10a33b1fa0ba60",
+    # Issue 1442: one paragraph for a `.dev` submodule. The coordinator picked the rule
+    # (decide run 20261228T104724Z-1442-task9) under the owner's words "for my approvals
+    # coming up, run /sc:decide and decide for yourself", chat, 2026-12-27.
+    _DEV_TASKS_RULE: "b80cd4c0afc38a37d044964ff8ddaa70ecbbd7ffa7a6ad7d865b217bba498cc7",
     _PR_RULE: "981aa71fde78a6a0a364672719bdf060f617a93af1f763b3a9d54e36d472b3a7",
     # Issue 1228: one sentence added to the dual-surface paragraph (name a core doc by its
     # home path, with no `.claude/` copy). Owner's words: "1228 - run sc:decide and decide
diff --git a/tests/skills/test_implement_unattended.py b/tests/skills/test_implement_unattended.py
index 6451dd9dc6..73ad942774 100644
--- a/tests/skills/test_implement_unattended.py
+++ b/tests/skills/test_implement_unattended.py
@@ -544,21 +544,23 @@ Q2_LINE = (
     'exists in `$start`, diff vs `git show "$start:<path>"`; else include full '
     "new-file contents (`git diff --no-index -- /dev/null <file>` or Read). Do not "
     "`git add` to the user index for this snapshot (that is not the `.dev/tasks/` "
-    "rule: `.dev/tasks/` is always staged, `git add .dev/tasks`). An empty `git diff` "
+    "rule: `.dev/tasks/` is always staged, `git add .dev/tasks`, or `git -C .dev add tasks` "
+    "where `.dev` is a submodule). An empty `git diff` "
     "with new untracked writes is not `cannot-verify`."
 )
 LEDGER_LINE_3 = (
     "One markdown file per run. Append-only. UTF-8, `\\n` endings, no wrapping of "
     "record lines. Do not `git add` a legacy ledger under `.dev/implement/`. A managed "
     "package's ledger (`<pkg>/progress.md`) sits under `.dev/tasks/`, which is always "
-    "staged (`git add .dev/tasks`)."
+    "staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`)."
 )
 MANAGED_LINE_36 = (
-    "- `.dev/tasks/` is always staged (`git add .dev/tasks`): the package, its "
+    "- `.dev/tasks/` is always staged (`git add .dev/tasks`; where `.dev` is a "
+    "submodule, `git -C .dev add tasks`): the package, its "
     "`progress.md` ledger and `artifacts/` included. Never gitignore it, never leave "
     'it untracked, and never write "do not stage" about it in a ledger note or '
     "report. Staging is not committing. After the helper moves a package to `done/`, "
-    "the new path needs `git add .dev/tasks` again."
+    "the new path needs the same staging again."
 )
 
 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 88eacbbefe..5d0a7570e0 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -3864,7 +3864,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-implement-protocol/SKILL.md",
         "git add",
-        'Untracked files in the touched set are part of the review package: if the path exists in `$start`, diff vs `git show "$start:<path>"`; else include full new-file contents (`git diff --no-index -- /dev/null <file>` or Read). Do not `git add` to the user index for this snapshot (that is not the `.dev/tasks/` rule: `.dev/tasks/` is always staged, `git add .dev/tasks`). An empty `git diff` with new untracked writes is not `cannot-verify`.',
+        'Untracked files in the touched set are part of the review package: if the path exists in `$start`, diff vs `git show "$start:<path>"`; else include full new-file contents (`git diff --no-index -- /dev/null <file>` or Read). Do not `git add` to the user index for this snapshot (that is not the `.dev/tasks/` rule: `.dev/tasks/` is always staged, `git add .dev/tasks`, or `git -C .dev add tasks` where `.dev` is a submodule). An empty `git diff` with new untracked writes is not `cannot-verify`.',
     ): (
         "deferred:P4",
         "/sc:implement is converted in P4; under --unattended its .dev/tasks staging defers to the coordinator (WC-9)",
@@ -3872,7 +3872,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-implement-protocol/refs/ledger.md",
         "git add",
-        "One markdown file per run. Append-only. UTF-8, `\\n` endings, no wrapping of record lines. Do not `git add` a legacy ledger under `.dev/implement/`. A managed package's ledger (`<pkg>/progress.md`) sits under `.dev/tasks/`, which is always staged (`git add .dev/tasks`).",
+        "One markdown file per run. Append-only. UTF-8, `\\n` endings, no wrapping of record lines. Do not `git add` a legacy ledger under `.dev/implement/`. A managed package's ledger (`<pkg>/progress.md`) sits under `.dev/tasks/`, which is always staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`).",
     ): (
         "deferred:P4",
         "/sc:implement is converted in P4; under --unattended its .dev/tasks staging defers to the coordinator (WC-9)",
@@ -3880,7 +3880,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md",
         "git add",
-        '- `.dev/tasks/` is always staged (`git add .dev/tasks`): the package, its `progress.md` ledger and `artifacts/` included. Never gitignore it, never leave it untracked, and never write "do not stage" about it in a ledger note or report. Staging is not committing. After the helper moves a package to `done/`, the new path needs `git add .dev/tasks` again.',
+        '- `.dev/tasks/` is always staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`): the package, its `progress.md` ledger and `artifacts/` included. Never gitignore it, never leave it untracked, and never write "do not stage" about it in a ledger note or report. Staging is not committing. After the helper moves a package to `done/`, the new path needs the same staging again.',
     ): (
         "deferred:P4",
         "/sc:implement is converted in P4; under --unattended its .dev/tasks staging defers to the coordinator (WC-9)",
@@ -3904,7 +3904,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-implement-protocol/refs/commit-step.md",
         "git add",
-        "| 5 | Print the full list of S, then `git` + `add_argv` (a `--literal-pathspecs` add with `--pathspec-from-file` and `--pathspec-file-nul`), then `git add -- .dev/tasks` when it exists and is not ignored | agent | index |",
+        "| 5 | Print the full list of S, then `git` + `add_argv` (a `--literal-pathspecs` add with `--pathspec-from-file` and `--pathspec-file-nul`), then `git add -- .dev/tasks` (with `.dev` a submodule, `git -C .dev add -- tasks`) when it exists and is not ignored | agent | index |",
     ): (
         "deferred:P4",
         _IMPLEMENT_COMMIT_STEP_REASON,
@@ -4365,7 +4365,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-reflect-protocol/SKILL.md",
         "git add",
-        "**Git status.** Reflect does NOT `git add` moved files. Operator stages and commits. The `task` adapter moves folders under `.dev/tasks/`, which is always staged (`git add .dev/tasks`): re-stage it after the move.",
+        "**Git status.** Reflect does NOT `git add` moved files. Operator stages and commits. The `task` adapter moves folders under `.dev/tasks/`, which is always staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`): re-stage it after the move.",
     ): (
         "read-only",
         "false match: states reflect does not run git add or must stop on git add -f; staging is the operator's",
@@ -4442,7 +4442,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md",
         "git add",
-        "Reflect does NOT `git add` moved files. Operator stages and commits both the original promotion and any subsequent rollback. A `task` adapter move or rollback changes paths under `.dev/tasks/`, which is always staged (`git add .dev/tasks`).",
+        "Reflect does NOT `git add` moved files. Operator stages and commits both the original promotion and any subsequent rollback. A `task` adapter move or rollback changes paths under `.dev/tasks/`, which is always staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`).",
     ): (
         "read-only",
         "false match: states reflect does not git add moved files; the operator stages",
@@ -4474,7 +4474,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-workflow-protocol/SKILL.md",
         "git add",
-        '`.dev/tasks/` is always staged (`git add .dev/tasks`): the package and its `artifacts/` included. Never gitignore it, never leave it untracked, and never write "never stage" about it in a generated plan (Constraints included). Staging is not committing.',
+        '`.dev/tasks/` is always staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`): the package and its `artifacts/` included. Never gitignore it, never leave it untracked, and never write "never stage" about it in a generated plan (Constraints included). Staging is not committing.',
     ): (
         "deferred:P1",
         "/sc:workflow is converted in P1; under --unattended the deferral of its .dev/tasks staging to the coordinator is in force (WC-9)",
@@ -4535,17 +4535,17 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-git-protocol/refs/commit.md",
         "git add",
-        "| staging `.dev/tasks` | `git add -- .dev/tasks` |",
+        "| staging `.dev/tasks` | `git add -- .dev/tasks` (with `.dev` a submodule, `git -C .dev add -- tasks`) |",
     ): ("never-worker", _GIT_REFS_REASON),
     (
         "src/superclaude/skills/sc-git-protocol/refs/commit.md",
         "git add",
-        "8. Commit of paths: write the pathspec file, print the path list, run the `add` shape, then run `git add -- .dev/tasks` when that folder exists. The order is fixed: the named paths and `.dev/tasks` are staged first, and then only the named paths are committed. The person's other staged changes stay staged, because `--only` leaves them out.",
+        "8. Commit of paths: write the pathspec file, print the path list, run the `add` shape, then run `git add -- .dev/tasks` (with `.dev` a submodule, `git -C .dev add -- tasks`) when that folder exists. The order is fixed: the named paths and `.dev/tasks` are staged first, and then only the named paths are committed. The person's other staged changes stay staged, because `--only` leaves them out.",
     ): ("never-worker", _GIT_REFS_REASON),
     (
         "src/superclaude/skills/sc-git-protocol/refs/commit.md",
         "git add",
-        "15. Commit with no path: run `git add -- .dev/tasks` now, also after a refusal, so that package files are not left unstaged. It never widens the commit that was just made.",
+        "15. Commit with no path: run `git add -- .dev/tasks` (with `.dev` a submodule, `git -C .dev add -- tasks`) now, also after a refusal, so that package files are not left unstaged. It never widens the commit that was just made.",
     ): ("never-worker", _GIT_REFS_REASON),
     (
         "src/superclaude/skills/sc-git-protocol/refs/safety.md",
