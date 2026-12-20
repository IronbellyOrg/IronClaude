start=a9afa7e6049f36c4f5986b826e64eda13173cb2f
Review one task for spec compliance.

Task brief: ## Task 3: Route maintainers to the pipeline

Depends on: Task 2

Add a row by the release rows in src/superclaude/core/HOW-WE-WORK.md and mirror it byte for byte in plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md. Add the command to docs/user-guide/commands.md and name it as the whole agent path in docs/developer-guide/release-procedure.md.

Acceptance criteria:
- Both guides and the procedure explain personal use through the merged Coder pin, not a template activation, once issue 1479 has merged (R2:F4); until then the result lists the testing stage's activation step as human work, with no check or stop added. Preserve manual and standalone paths and historical counts.
- Check tests/commands/test_routing_plugin_parity.py, tests/core/test_how_we_work_routing_table.py and tests/docs/test_release_procedure.py without changing them.
AC ids in order: T3.AC1, T3.AC2
Global constraints: ## Constraints
- Issue 1472 and its correction of 19 Dec govern. Use plain English without long dashes. Keep Tier 0 inherited. No real release, pin dispatch or merge during development. Only the requested fork pull request after implementation, with reuse and separate code and test line counts.
- Follow the size and shape of release, closeout, workflow and implement, not iteration planning or ClickUp. No new script, state file, design rules, stage edits, copied checks, new tests, template activation stop or fast path. Leave live behavior to rehearsal #1476. Keep all four standalone commands including post-release.
Start sha: a9afa7e6049f36c4f5986b826e64eda13173cb2f
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-032546/artifacts/t3-checks.log b/.dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-032546/artifacts/t3-checks.log
new file mode 100644
index 000000000..794c6673d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-032546/artifacts/t3-checks.log
@@ -0,0 +1,16 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1472
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, anyio-4.16.0
+collected 211 items
+
+tests/commands/test_routing_plugin_parity.py ......                      [  2%]
+tests/core/test_how_we_work_routing_table.py ........................... [ 15%]
+........................................................................ [ 49%]
+.......................                                                  [ 60%]
+tests/docs/test_release_procedure.py ................................... [ 77%]
+................................................                         [100%]
+
+============================= 211 passed in 0.74s ==============================
diff --git a/docs/developer-guide/release-procedure.md b/docs/developer-guide/release-procedure.md
index ea248d523..faf1e3ac7 100644
--- a/docs/developer-guide/release-procedure.md
+++ b/docs/developer-guide/release-procedure.md
@@ -1,6 +1,6 @@
 # Release Procedure
 
-This is how a maintainer cuts an IronClaude release: the version bump, the release notes, the record of a tested candidate, the checks before the merge, the tag, the GitHub release and the docs update that release prep runs before its pull request opens; `/sc:post-release` stays only as the repair after the tag. The agent path is `/sc:release-prep X.Y.Z` for Step 2, then release testing, then `/sc:release X.Y.Z` for Steps 3 to 5; every by-hand line below stays usable without the skill. The CI workflows run on pushes and pull requests to the release and development branches, never on tags (`.github/workflows/test.yml:3-7`).
+This is how a maintainer cuts an IronClaude release: the version bump, the release notes, the record of a tested candidate, the checks before the merge, the tag, the GitHub release and the docs update that release prep runs before its pull request opens; `/sc:post-release` stays only as the repair after the tag. For the whole agent path, run `/sc:release-pipeline` without arguments in your own session. It makes the prep checkout, waits for the prep merge before testing, then runs release and follows the Coder pin through merge. Repeat the same command to resume. You can still run `/sc:release-prep X.Y.Z`, `/sc:release-testing` and `/sc:release X.Y.Z` separately or follow the manual steps below. The CI workflows run on pushes and pull requests to the release and development branches, never on tags (`.github/workflows/test.yml:3-7`).
 
 The procedure generalizes the one used for v5.0.0 (`.dev/releases/current/v5.0.0/DECISIONS.md`, decisions 7.1 to 7.7 and T1). Its old numbered gate was replaced by the reads in Step 3 and by the record that release testing writes. The changelog rules it relies on are in `src/superclaude/rules/core/changelog_maintenance.md` (installed as a rule file).
 
@@ -218,7 +218,7 @@ If something goes wrong:
 | A defect is found after the merge and before the tag (untagged) | Fix forward: a fix PR into `<staging>`, a new record, and the same version number, because no tag exists. The new run starts only after the merge-back (Step 5) has carried the untagged merge into `<development>` and a promotion has put it into `<staging>`; otherwise the ancestry check of Step 3 refuses it |
 | A defect is found after the tag | A new patch version. A tag is never moved or deleted: the `v*` tag ruleset refuses it |
 | A wrong tag was pushed | The ruleset keeps it. Take it to the release owner; the fix is a new patch version |
-| The Coder bump PR | The Coder repository's bump PR pins the merge commit of the tag. This procedure reports it and does not touch or judge the bump PR |
+| The Coder bump PR | The standalone release stage reports the tagged merge commit. After merge-back and parent closure, the pipeline starts the Coder pin workflow if needed and waits for a person to approve held checks and merge the bump PR. It lists any workspace steps left to a person by testing without adding a stop. |
 
 ## Step 5: Merge the release branch back into the development branch
 
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 6db4b4752..5970711f6 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -108,6 +108,7 @@ This page is the per-command reference: exact syntax, options, and what each com
 | [`/sc:graph`](#scgraph---code-graph-index-status) | Code-graph index status; builds the index only on `init` | `graph.md` | Only with `init` |
 | [`/sc:issue`](#scissue---github-issue-claim-and-create) | Claim a GitHub issue (assign, accuracy check, summary, next-step prompt, then an Orca worktree and a coordinator-started agent) or create a templated issue | `issue.md` | Yes (posts to GitHub; writes `.dev/issues/`) |
 | [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) | Settle a merged pull request: decide whether its issue is done, settle the worker's Orca task, then release the finished worker's terminal after a done closeout | `closeout.md` | Yes (posts to GitHub: one note, then one close or one not-done note; updates the task; releases the terminal) |
+| [`/sc:release-pipeline`](#screlease-pipeline---run-a-whole-release) | Start or resume prep, testing, release and the Coder pin update | `release-pipeline.md` | Yes (runs the release stages and starts the Coder workflow if needed) |
 | [`/sc:release-testing`](#screlease-testing---test-a-release-candidate) | Put a chosen development commit on the staging branch through a pinned pull request, file and run the release regression tests, loop fixes, then record the owner's go or no-go for `/sc:release` (new in 6.4.0) | `release-testing.md` | Yes (opens and merges pull requests, files issues and posts comments on GitHub; writes a private temporary folder) |
 | [`/sc:release-prep`](#screlease-prep---prepare-a-release) | Prepare a release before testing: run the release page's prep items in a fixed order, run an early check, run the docs update, open the prep pull request and stop at your hand merge | `release-prep.md` | Yes (edits five files and commits them on the current branch, runs the docs update and commits it as a second commit, and opens a pull request through /sc:pr-submit) |
 | [`/sc:release`](#screlease---release-a-tested-candidate) | Release a tested candidate: open the release pull request, wait in the background for its approval or merge, then tag, publish the GitHub release, settle the merge-back and close the issues; it asks nothing | `release.md` | Yes (merges and tags; posts to GitHub; opens pull requests through /sc:pr-submit) |
@@ -462,6 +463,14 @@ There is no repository option (the repo is always `origin`), no dry-run option a
 
 ---
 
+### `/sc:release-pipeline` - Run a Whole Release
+
+Run `/sc:release-pipeline` with no arguments in your own IronClaude session, never as a worker. It chooses the version, prepares a temporary checkout and waits for you to merge the prep pull request. Approval alone does not start testing.
+
+Testing reports any workspace work left to you and asks for a decision after two failed fix rounds. A verified GO starts release immediately. After the merge-back and issue closure, the pipeline starts the Coder pin update if needed. Approve its held checks and merge the Coder pull request to finish. If interrupted, repeat the same command to resume, including during the pin wait.
+
+---
+
 ### `/sc:release-prep` - Prepare a Release
 
 **When to use:** At the start of a release, before release testing. The command runs the release page's prep items in a fixed order (choose the version, bump it, cut the changelog, write the release notes, regenerate the retire data), runs an early check of the result and makes one commit, then runs the docs update itself (user docs, technical docs, install and deploy scripts, brought current before the merge and with no tag needed), checks that the update left the five prep files as they were, makes a second commit, opens ONE prep pull request through `/sc:pr-submit --monitor 3` and stops at your hand merge. It never prints a command for you to run for the docs. Run it again after the merge with the version typed to get the commit to test (with no version it only prints the version and pull request number to check). It is for a person and is never dispatched as a worker.
diff --git a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
index 4a72eb51a..aed8569d7 100644
--- a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+++ b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
@@ -234,6 +234,7 @@ Select the whole requested outcome, not a generic phrase such as review, error,
 | Create an evaluation suite | `/sc:cli-eval create --name <stem> --from @<design>` preserves supplied name/design and optional agents. | Owned fresh-contract load, design/critique/debate/author/schema-validation/docs lifecycle. Stop at authored suite; no automatic suite run. |
 | Run an existing evaluation suite | `/sc:cli-eval run --suite <name> --eval <id>` retains supplied selectors; absent suite is an interactive selection. | Confirm invocation and safety controls, supervise real execution and report actual results/artifacts. No invented resume mode or claim of read-only execution. |
 | Release boundary assessment | `/sc:release-split <artifact>` needs identifiable scope. Preserve output, depth, interaction, no-split or validated-proposal resume-from input. | Neutral split/no-split decision and release artifacts/fidelity evidence. No product plan execution or Git operations. Release 2 planning stays gated on real Release 1 validation. |
+| Start or resume a whole release | `/sc:release-pipeline` takes no arguments. Run it in your own session, never as a worker. | Runs prep, testing and release, then follows the Coder pin update through merge. A person merges prep, approves held Coder checks and merges the pin request. The result lists any workspace work that testing leaves to a person. |
 | Tag and publish a release | `/sc:release <X.Y.Z>` for a tested staging commit; `--check` is read-only. | It asks nothing: it waits in the background for the approval or the owner's merge, then makes the merge, the annotated tag, the GitHub release and the merge-back and closes the issues. For a person, never a worker. |
 | Docs repair after a tag | `/sc:post-release <existing-tag>` with requested output, only as the repair after a tag; `/sc:release-prep` runs the docs update itself before its pull request, so a normal release needs no post-tag run. | Owned mutating lifecycle: docs and install/deploy surface with real validation. Preserve consolidated-plan and outward-action approvals; no unsupported install success claims. |
 | Release candidate testing | `/sc:release-testing [--commit <sha>] [--coder-repo <owner/repo>] [--coder-workflow <file>]` runs after `sc:release-prep` and before `sc:release`, which ends with `next: none`. Without `--commit` it tests the merge commit of the merged prep pull request, which its first step checks; `--coder-repo` and `--coder-workflow` name the Coder repository and the workflow file that build the Coder test template. | Changes files and posts to GitHub, and asks nothing before it files (every issue is filed unassigned). It puts one development commit on the staging branch through a pull request pinned to that commit, starts the Coder test template build for that commit and reports its version (a failed build is reported and the tests go on), files a parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts their evidence, waits for pull requests instead of stopping, loops fixes (at most 2 cycles), files an issue for each Medium finding, then posts the record that `sc:release` checks, with GO when the verdict is PASS; the one stop for the owner is the escalation after two failed fix rounds. It never runs a `human` test or waives a test without the owner's own words. For a person or the orchestrator, never a worker. |
diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index 4a72eb51a..aed8569d7 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -234,6 +234,7 @@ Select the whole requested outcome, not a generic phrase such as review, error,
 | Create an evaluation suite | `/sc:cli-eval create --name <stem> --from @<design>` preserves supplied name/design and optional agents. | Owned fresh-contract load, design/critique/debate/author/schema-validation/docs lifecycle. Stop at authored suite; no automatic suite run. |
 | Run an existing evaluation suite | `/sc:cli-eval run --suite <name> --eval <id>` retains supplied selectors; absent suite is an interactive selection. | Confirm invocation and safety controls, supervise real execution and report actual results/artifacts. No invented resume mode or claim of read-only execution. |
 | Release boundary assessment | `/sc:release-split <artifact>` needs identifiable scope. Preserve output, depth, interaction, no-split or validated-proposal resume-from input. | Neutral split/no-split decision and release artifacts/fidelity evidence. No product plan execution or Git operations. Release 2 planning stays gated on real Release 1 validation. |
+| Start or resume a whole release | `/sc:release-pipeline` takes no arguments. Run it in your own session, never as a worker. | Runs prep, testing and release, then follows the Coder pin update through merge. A person merges prep, approves held Coder checks and merges the pin request. The result lists any workspace work that testing leaves to a person. |
 | Tag and publish a release | `/sc:release <X.Y.Z>` for a tested staging commit; `--check` is read-only. | It asks nothing: it waits in the background for the approval or the owner's merge, then makes the merge, the annotated tag, the GitHub release and the merge-back and closes the issues. For a person, never a worker. |
 | Docs repair after a tag | `/sc:post-release <existing-tag>` with requested output, only as the repair after a tag; `/sc:release-prep` runs the docs update itself before its pull request, so a normal release needs no post-tag run. | Owned mutating lifecycle: docs and install/deploy surface with real validation. Preserve consolidated-plan and outward-action approvals; no unsupported install success claims. |
 | Release candidate testing | `/sc:release-testing [--commit <sha>] [--coder-repo <owner/repo>] [--coder-workflow <file>]` runs after `sc:release-prep` and before `sc:release`, which ends with `next: none`. Without `--commit` it tests the merge commit of the merged prep pull request, which its first step checks; `--coder-repo` and `--coder-workflow` name the Coder repository and the workflow file that build the Coder test template. | Changes files and posts to GitHub, and asks nothing before it files (every issue is filed unassigned). It puts one development commit on the staging branch through a pull request pinned to that commit, starts the Coder test template build for that commit and reports its version (a failed build is reported and the tests go on), files a parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts their evidence, waits for pull requests instead of stopping, loops fixes (at most 2 cycles), files an issue for each Medium finding, then posts the record that `sc:release` checks, with GO when the verdict is PASS; the one stop for the owner is the escalation after two failed fix rounds. It never runs a `human` test or waives a test without the owner's own words. For a person or the orchestrator, never a worker. |
Codegraph context
codegraph: index_state=fresh access=mcp checked_at=2026-12-20T03:29:14Z
worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1472 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1472
call codegraph only when index_state: fresh, never to widen scope
Grep/Read floor for Markdown. Dependents: release catalogue, command and guide parity checks.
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
