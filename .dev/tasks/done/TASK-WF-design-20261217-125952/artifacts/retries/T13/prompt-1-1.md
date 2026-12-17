3f7b7cc6ea2573b2b1dff8d45b7daa5c2379efe4
Review one task for spec compliance.

Task brief: ## Task 13: Update the user guide, the other pages, the test step file and the changelog

Depends on: Task 12

Section 5.5 (other pages and changelog) and 5.4 (user guide row). Edit `docs/user-guide/commands.md` (the table rows for post-release and release-prep, the `/sc:release-prep` section, the `/sc:release` result sentence, the `/sc:post-release` section from its heading on (usage, options table, "needs an existing release tag"), the `/sc:release-testing` section), `README.md`, `docs/developer-guide/documentation-index.md`, `docs/developer-guide/README.md`, `docs/testing/release/G06-pr-git-closeout.md` (still counting the `Skill sc:post-release-protocol` string) and add one `### Changed` entry under `## [Unreleased]` of `CHANGELOG.md` naming `/sc:release-prep`, `/sc:post-release`, `--anchor`, `--protect` and the `drift` route (written once in final wording; it holds no em or en dash). Do not edit `docs/getting-started/upgrading.md`, the `docs/testing/v*` records, `docs/designs/sc-release-testing.md`, `docs/swarm/post-release-metrics.md` or any earlier release's notes. Read `tests/docs/test_post_release_docs.py`, `tests/docs/test_retired_docs_absent.py` and `tests/commands/test_help_command.py` first and update what they pin.

Acceptance criteria:
- The user guide describes the new post-release inputs and the repair role, says prep runs the docs update and makes two commits, and says a finished `/sc:release` run ends `next: none`; no page tells a person to run post-release as the normal next step after a release.
- `uv run pytest tests/docs tests/commands -v` passes; the changelog entry is under `## [Unreleased]` and no other section of `CHANGELOG.md` changes.
- G06 still expects the two `Skill sc:post-release-protocol` matches in the command file.

AC ids (in source order):
T13.AC1: The user guide describes the new post-release inputs and the repair role, says prep runs the docs update and makes two c
T13.AC2: `uv run pytest tests/docs tests/commands -v` passes; the changelog entry is under `## [Unreleased]` and no other section
T13.AC3: G06 still expects the two `Skill sc:post-release-protocol` matches in the command file.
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
Start sha: 3f7b7cc6ea2573b2b1dff8d45b7daa5c2379efe4
Diff against the start snapshot: diff --git a/CHANGELOG.md b/CHANGELOG.md
index 9af575a21..90fcbcfe5 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,13 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Changed: release prep runs the docs update before the merge, with no tag needed
+
+- `/sc:release-prep` (with the version typed) now makes the docs update itself, so the release docs and install scripts are current before the merge and no tag is needed. After the prep commit it runs `/sc:post-release` through its `DOCS_SYNC` setting, checks that the five prep files are byte for byte unchanged, and makes a second commit `docs(release): sync the docs of X.Y.Z`; the prep pull request carries both commits. It never prints a command for you to run for the docs. (This answers GitHub issue 1374 of the fork, "Release-prep should nest post-release so the release docs are updated before the merge, with no tag needed".)
+- `/sc:post-release` gains a before-tag run: `--anchor <commit>` anchors the scan on a commit instead of a tag (it runs no install and commits nothing), `--since <commit>` sets where the delta starts, and `--protect <paths>` makes the listed files and folders read-only for the run. A new read-only `drift` route, `/sc:post-release drift --manifest <path> --head <ref>`, lists the files changed since the docs update. The plain run after a tag stays as the repair and keeps the anchor an earlier run stored.
+- `/sc:release-testing` shows that drift list when it asks for go or no-go (a prompt, not a gate), and a fix pull request edits the doc it affects. A finished `/sc:release` run now ends with `next: none` and no longer names the post-release command.
+- `scripts/release_prep.py` gains `check --docs`, the state `synced`, the `protect:` line and the stop codes `E-SYNC`, `E-PROTECT` and `E-DOCS-COMMIT`.
+
 ## [6.4.1] - 2026-12-16
 
 Patch release. Read the [6.4.1 release notes](docs/releases/v6.4.1.md).
diff --git a/README.md b/README.md
index ecae693cb..07b73f08b 100644
--- a/README.md
+++ b/README.md
@@ -97,7 +97,7 @@ Not sure which command to use? Read [How We Work](docs/user-guide/how-we-work.md
 
 - `/sc:impact` lists the definitions of a symbol (or of the symbols a diff touches) and their production and test dependents from the code graph. See [codegraph](docs/user-guide/codegraph.md).
 - `/sc:graph` shows whether the current checkout's code-graph index is ready; `/sc:graph init` builds it. See [codegraph](docs/user-guide/codegraph.md).
-- `/sc:release-prep`, `/sc:release-testing` and `/sc:release`, followed by `/sc:post-release`, run a release in that order. They are for a person, never a worker. See the [release procedure](docs/developer-guide/release-procedure.md).
+- `/sc:release-prep`, `/sc:release-testing` and `/sc:release` run a release in that order; release prep also runs the docs update before its pull request opens, and `/sc:post-release` stays only as the repair after a tag. They are for a person, never a worker. See the [release procedure](docs/developer-guide/release-procedure.md).
 - Session memory lives in `<project>/.superclaude/memory/` as markdown files that `/sc:pm` and the PM agent read and write. See [Session management](docs/user-guide/session-management.md).
 
 ### Core CLI commands
diff --git a/docs/developer-guide/README.md b/docs/developer-guide/README.md
index 7bee013a1..b6ec69977 100644
--- a/docs/developer-guide/README.md
+++ b/docs/developer-guide/README.md
@@ -56,7 +56,7 @@ This Developer Guide provides documentation for understanding SuperClaude's cont
 - [Session Memory](session-memory.md): the file-based `.superclaude/memory/` store behind `/sc:pm` and the PM agent
 - [Review Severity Rule](review-severity-rule.md): blocking vs minor findings and the three-fix-cycle limit (four reviews)
 - [Release Procedure](release-procedure.md): the checks before the merge, release notes, tag and GitHub release
-- [Branch Roles and the Release Pipeline](release-pipeline.md): the three branch roles, the staging branch, and the chain `/sc:release-prep`, `/sc:release-testing`, `/sc:release` and `/sc:post-release` (the model behind the procedure above)
+- [Branch Roles and the Release Pipeline](release-pipeline.md): the three branch roles, the staging branch, and the chain `/sc:release-prep`, `/sc:release-testing` and `/sc:release` (the model behind the procedure above)
 - [pr-submit Merge Guard and `--frozen-head`](pr-submit-merge-guard.md): how `/sc:pr-submit` holds a pull request as a draft until one final decision, and the frozen-head form
 - [Test Suite Layout and CI](test-suite-and-ci.md): how `tests/` is laid out, which tests pin text byte for byte and what CI runs
 - [The Plugin Mirror](plugin-mirror.md): what `plugins/superclaude/` holds, which files a test ties to the source, and what to do when a source primitive changes
diff --git a/docs/developer-guide/documentation-index.md b/docs/developer-guide/documentation-index.md
index fb8052cf0..8ba0c27aa 100644
--- a/docs/developer-guide/documentation-index.md
+++ b/docs/developer-guide/documentation-index.md
@@ -31,7 +31,7 @@ This index provides comprehensive access to all SuperClaude Framework developmen
 
 ### 🚢 [Release Procedure](release-procedure.md)
 
-**Purpose**: How a maintainer cuts an IronClaude release: version bump, release notes, the record and the checks before the merge, tag, GitHub release and post-release follow-through  
+**Purpose**: How a maintainer cuts an IronClaude release: version bump, release notes, the record and the checks before the merge, tag, GitHub release and the docs update that release prep runs before its pull request\
 **Target Audience**: Maintainers cutting a release; go here for every release or tagging question
 
 ### 🔒 [Branch Protection](branch-protection.md)
@@ -117,7 +117,7 @@ For IronClaude, the branch model has three roles named in `.github/branch-roles.
 - [File-Based Session Memory](session-memory.md) - The markdown memory store under `<project>/.superclaude/memory/` and which commands and agents read and write it (6.0.0 removed the fallback to the old Serena folder)
 - [Review Severity and the 3-Fix-Cycle Cap](review-severity-rule.md) - How review findings are graded and why review loops stop after 3 fix cycles (4 reviews); the `/sc:workflow` plan review follows the same 3-cycle cap since 6.4.1 (it had its own 2-cycle blocker repair in 6.4.0)
 - [Release Procedure](release-procedure.md) - The steps and the checks before the merge for cutting a release
-- [Branch Roles and the Release Pipeline](release-pipeline.md) - The three branch roles, the staging branch, and the chain `/sc:release-prep`, `/sc:release-testing`, `/sc:release` and `/sc:post-release` (added in 6.4.0)
+- [Branch Roles and the Release Pipeline](release-pipeline.md) - The three branch roles, the staging branch, and the chain `/sc:release-prep`, `/sc:release-testing` and `/sc:release` (added in 6.4.0)
 - [pr-submit Merge Guard and `--frozen-head`](pr-submit-merge-guard.md) - How `/sc:pr-submit` holds a pull request as a draft until one final decision, and the frozen-head form (added in 6.4.0)
 - [Test Suite Layout and CI](test-suite-and-ci.md) - How `tests/` is laid out, which tests pin text byte for byte and what CI runs (added in 6.4.0)
 - [The Plugin Mirror](plugin-mirror.md) - What `plugins/superclaude/` holds, which files a test ties to the source, and what to do when a source primitive changes (added in 6.4.0)
diff --git a/docs/testing/release/G06-pr-git-closeout.md b/docs/testing/release/G06-pr-git-closeout.md
index 31dc09b48..27611a3af 100644
--- a/docs/testing/release/G06-pr-git-closeout.md
+++ b/docs/testing/release/G06-pr-git-closeout.md
@@ -263,7 +263,7 @@ The command would otherwise run the cleanup script of the current checkout, whic
 /sc:post-release
 ```
 
-**Expected result:** the command loads its protocol skill and stops because no `<version>` is given; nothing is scanned or written, and `git status` prints nothing.
+**Expected result:** the command loads its protocol skill and stops because no `<version>` is given (a `drift` call takes none); the usage block names the before-tag form (`--anchor`) and the `drift` form. Nothing is scanned or written, and `git status` prints nothing.
 
 **Result:** (the runner fills this in)
 
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index ea55917be..84e361448 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -86,7 +86,7 @@ This page is the per-command reference: exact syntax, options, and what each com
 |---------|---------|------|----------------|
 | [`/sc:explain`](#scexplain---code-explanation) | Code explanation | `explain.md` | No |
 | [`/sc:document`](#scdocument---documentation-generation) | Generate documentation | `document.md` | Yes |
-| `/sc:post-release` | Sync docs and install surface after release | `post-release.md` | Yes |
+| `/sc:post-release` | Sync docs and install surface; run by release prep, or as an after-tag repair | `post-release.md` | Yes |
 
 ### 7. EXPERT PANELS
 
@@ -462,7 +462,7 @@ There is no repository option (the repo is always `origin`), no dry-run option a
 
 ### `/sc:release-prep` - Prepare a Release
 
-**When to use:** At the start of a release, before release testing. The command runs the release page's prep items in a fixed order (choose the version, bump it, cut the changelog, write the release notes, regenerate the retire data), runs an early check of the result, opens the prep pull request through `/sc:pr-submit --monitor 3` and stops at your hand merge. Run it again after the merge with the version typed to get the commit to test (with no version it only prints the version and pull request number to check). It is for a person and is never dispatched as a worker.
+**When to use:** At the start of a release, before release testing. The command runs the release page's prep items in a fixed order (choose the version, bump it, cut the changelog, write the release notes, regenerate the retire data), runs an early check of the result and makes one commit, then runs the docs update itself (user docs, technical docs, install and deploy scripts, brought current before the merge and with no tag needed), checks that the update left the five prep files as they were, makes a second commit, opens ONE prep pull request through `/sc:pr-submit --monitor 3` and stops at your hand merge. It never prints a command for you to run for the docs. Run it again after the merge with the version typed to get the commit to test (with no version it only prints the version and pull request number to check). It is for a person and is never dispatched as a worker.
 
 **Syntax:**
 
@@ -479,9 +479,9 @@ There is no repository option (the repo is always `origin`), no dry-run option a
 
 A bad version, `--pr` without a version, an unknown flag, a flag with no value or a repeated flag prints the usage and stops with no write.
 
-**The last line:** every run ends with one line, `RELEASE_PREP <WORD> ... next: <text>`. The word says where prep stands and the text says what to do next. `PROPOSED`: no version was given or prep has not started. `PREP_IN_PROGRESS`: edits exist in the tree and prep is unfinished. `PREP_PR_OPEN`: the prep pull request is open and waits for your hand merge. `PREP_PR_MERGED`: it has merged and the merge commit is still to be read. `CHECKED_OK`: the early check passed. `PREP_MERGED`: the merge commit passed the check and the line carries the commit to test. `REFUSED`: the run was refused and nothing was written. `CHECK_FAILED`: a check leg failed. The skill prints `STOPPED` when it stops itself, as `RELEASE_PREP STOPPED code=<code> next: <text>` (from 6.4.1 each stop has a code): `E-BAD-ARGS` (bad arguments reached the skill directly), `E-NO-SCRIPT` (the checkout has no `scripts/release_prep.py`), `E-NO-ORIGIN` (`origin` is missing or not GitHub), `E-GH-AUTH` (`gh` is not signed in), `E-NO-LINE` (the script printed no `RELEASE_PREP` line), `E-CHECK` (a check leg still fails after two repairs, or no edit can repair it), `E-COMMIT` (the commit was refused, or a hook changed files) and `E-SUBMIT` (there is no head branch, or pr-submit did not start or ended with no pull request). The check has nine legs; the ninth, `scope`, reads the index before the commit and, after the merge, the paths the merge changed, and fails on any path outside the five prep paths (task files under `.dev/tasks/` pass).
+**The last line:** every run ends with one line, `RELEASE_PREP <WORD> ... next: <text>`. The word says where prep stands and the text says what to do next. `PROPOSED`: no version was given or prep has not started. `PREP_IN_PROGRESS`: edits exist in the tree and prep is unfinished; its `state` field says `committed` once the prep commit exists and `synced` once the docs commit exists too. `PREP_PR_OPEN`: the prep pull request is open and waits for your hand merge. `PREP_PR_MERGED`: it has merged and the merge commit is still to be read. `CHECKED_OK`: the early check passed. `PREP_MERGED`: the merge commit passed the check and the line carries the commit to test. `REFUSED`: the run was refused and nothing was written. `CHECK_FAILED`: a check leg failed. The skill prints `STOPPED` when it stops itself, as `RELEASE_PREP STOPPED code=<code> next: <text>` (from 6.4.1 each stop has a code): `E-BAD-ARGS` (bad arguments reached the skill directly), `E-NO-SCRIPT` (the checkout has no `scripts/release_prep.py`), `E-NO-ORIGIN` (`origin` is missing or not GitHub), `E-GH-AUTH` (`gh` is not signed in), `E-NO-LINE` (the script printed no `RELEASE_PREP` line), `E-CHECK` (a check leg still fails after two repairs, or no edit can repair it), `E-COMMIT` (the prep commit was refused, or a hook changed files), `E-SYNC` (the docs update did not finish; the stop names its report), `E-PROTECT` (the docs update changed a file prep owns, or its check failed a leg), `E-DOCS-COMMIT` (the docs commit was refused, or a hook changed files) and `E-SUBMIT` (there is no head branch, or pr-submit did not start or ended with no pull request). The check has nine legs; the ninth, `scope`, reads the index before the commit and, after the merge, the paths the merge changed, and fails on any path outside the five prep paths (task files under `.dev/tasks/` pass).
 
-**What it writes:** only the five prep paths (version files, changelog, release notes and retire data), then one commit on the current branch and the pull request that `/sc:pr-submit` opens. It never pushes by itself, never merges, never tags and never makes a worktree.
+**What it writes:** the five prep paths (version files, changelog, release notes and retire data) and one commit `chore(release): prepare X.Y.Z`; then the docs the update wrote, in a second commit `docs(release): sync the docs of X.Y.Z` that leaves the five prep paths alone, so a prep makes two commits; then the pull request that `/sc:pr-submit` opens. It never pushes by itself, never merges, never tags and never makes a worktree. A release prepped without the docs update is repaired after the tag with `/sc:post-release`.
 
 **Examples:**
 
@@ -518,7 +518,7 @@ A bad version, an unknown flag or a repeated flag prints the usage only, with no
 
 **How a run goes:** the command reads where the last run stopped (`NO_PR`, `PR_OPEN`, `MERGED`, `TAGGED` or `DONE`) from git and GitHub, then checks the record, that the release branch holds nothing the candidate lacks, the release data and the CI checks. It opens the release pull request through `/sc:pr-submit --monitor 3 --frozen-head` and **stops at your hand merge**: the pull request needs an approval or your bypass, so you merge it yourself in GitHub with the Merge commit button and run the same command again. It then asks for one go, `go release X.Y.Z at <sha8>`, and only that reply counts. After the go it tags the merge commit (the script creates, compares, pushes and proves the tag), publishes the GitHub release from the merge commit's notes, opens the merge-back pull request (again your hand merge), posts the evidence on the parent issue and closes it.
 
-**The result block:** one fixed YAML block printed after everything else the run prints, also after a stop; only the one `DECISION NEEDED:` line of an owner hand-off follows it, as the last line of the message. It holds the status (`complete`, `partial`, `stopped` or `checked`), the stop code, the record commit and parent issue, the release pull request, the merge commit and its two parents, the tag and what it points to, the GitHub release, the merge-back and one next step; a finished run ends with `next: /sc:post-release vX.Y.Z`. From 6.4.1 `next` is the post-release line only when the status is `complete`; after a stop or a failed read it holds the reason, and a declined tag leaves the status `partial`, where a separate reply `go merge-back X.Y.Z at <sha8>` alone allows the merge-back merge. When the run needs you, the last line of the message starts with `DECISION NEEDED:` (the go prompt and both `REVIEW` hand-offs, placed after the result block).
+**The result block:** one fixed YAML block printed after everything else the run prints, also after a stop; only the one `DECISION NEEDED:` line of an owner hand-off follows it, as the last line of the message. It holds the status (`complete`, `partial`, `stopped` or `checked`), the stop code, the record commit and parent issue, the release pull request, the merge commit and its two parents, the tag and what it points to, the GitHub release, the merge-back and one next step; a finished run ends with `next: none`. `next` is `none` only when the status is `complete`; after a stop or a failed read it holds the reason, and a declined tag leaves the status `partial`, where a separate reply `go merge-back X.Y.Z at <sha8>` alone allows the merge-back merge. When the run needs you, the last line of the message starts with `DECISION NEEDED:` (the go prompt and both `REVIEW` hand-offs, placed after the result block).
 
 **Stops:** eight codes, `ORIGIN`, `RECORD`, `NOT_ANCESTOR`, `PREP`, `REVIEW`, `CHECKS`, `PR_SELECT` and `MERGE_SHAPE`. `REVIEW` is the normal hand-off to you, not a fault. A `PREP` stop tells you to run `/sc:release-prep X.Y.Z`.
 
@@ -531,7 +531,7 @@ A bad version, an unknown flag or a repeated flag prints the usage only, with no
 /sc:release 6.2.0
 ```
 
-**Related:** `/sc:release-prep`, `/sc:release-testing`, `/sc:post-release`, `/sc:pr-submit`
+**Related:** `/sc:release-prep`, `/sc:release-testing`, `/sc:pr-submit`
 
 **MCP servers:** none
 
@@ -606,26 +606,34 @@ PM Agent:
 
 ### `/sc:post-release` - Post-Release Follow-Through
 
-**When to use:** After the release step tags a version, bring that release's external surface current: user docs, technical docs and install and deploy scripts (checked by real end-to-end runs). It needs an existing release tag.
+**When to use:** Bring a release's external surface current: user docs, technical docs and install and deploy scripts. Because release prep runs this command itself, before the prep pull request opens and with no tag needed, you do not run it as a step of a normal release. Run it yourself only as the repair after a tag, for a release that was prepped without the docs update or for docs that drifted since. The command needs an existing release tag unless `--anchor` is given, and a repair run keeps the anchor that an earlier run stored.
 
 **Syntax:**
 
 ```
 /sc:post-release <version> [options]
+/sc:post-release drift --manifest <path> --head <ref>
 ```
 
 **Options:**
 
 | Flag | Default | What it does |
 |------|---------|--------------|
-| `<version>` | required | An existing release tag, for example `v1.4.1` |
+| `<version>` | required | A release version, for example `v1.4.1`: an existing tag, unless `--anchor` is given |
 | `--output <dir>` | `docs/testing/<version>/` | Where the report and manifest go |
+| `--anchor <commit>` | none | Run before the tag, anchored on this commit; it runs no install and commits nothing |
+| `--since <commit>` | none | Start the delta at this commit instead of the stored anchor or the tag |
+| `--protect <paths>` | none | One comma-separated value; a path ending in `/` is a folder. The run treats the listed paths as read-only |
+| `drift` | none | First word: only print the read-only list of files changed since the docs update; it writes nothing |
+| `--manifest <path>` | with `drift` | The manifest whose docs commit is the base of the list |
+| `--head <ref>` | with `drift` | The commit to compare with |
 
 **Examples:**
 
 ```bash
 /sc:post-release v1.4.1
 /sc:post-release v1.4.1 --output docs/testing/v1.4.1/
+/sc:post-release drift --manifest docs/testing/v1.4.1/post-release-manifest.json --head <sha>
 ```
 
 **Who runs it:** a person, in their own session. It is on the never-as-worker list, so a worker agent never runs it, and it has no `--unattended` mode.
@@ -754,7 +762,7 @@ An unknown flag, a flag with no value, a repeated flag, a `--commit` that is not
 2. Promote: `scripts/file-tests.sh propose` proposes who each issue is assigned to, and you are asked that one question before anything is filed. `file-tests.sh open` then opens the candidate parent issue, and `scripts/promote.sh run` puts the commit on the staging branch through a pull request pinned to it. A person approves or merges that pull request by hand when a rule asks for it, and the command tells you when it is waiting.
 3. File and run: `file-tests.sh rows` opens one issue per catalogue test. The command runs every `agent` and `live` row, grades each finding by its consequence and posts each result, with its commands and exit codes, as one comment on the row's issue (`scripts/record.sh result`). Rows of kind `human` are listed in the result and never run.
 4. Fix loop: a failed row with a Blocking finding becomes a bug issue and a fix pull request into the staging branch (`/sc:pr-submit --monitor 3`), merged through `promote.sh merge` and settled with `/sc:closeout`. Rows the fix touches run again. There are at most 2 fix cycles (3 passes) per candidate.
-5. Record: `scripts/record.sh build` writes the Release Candidate Record and its verdict (PASS, FAIL or ESCALATE) from the evidence. You are asked for go or no-go in chat, once, and `record.sh post` posts the record. GO is posted only over a PASS verdict; NO-GO is always allowed. The command then runs `record.sh check`, the one check `/sc:release` runs, and prints `next` as `/sc:release X.Y.Z` only after that check passes.
+5. Record: `scripts/record.sh build` writes the Release Candidate Record and its verdict (PASS, FAIL or ESCALATE) from the evidence. You are asked for go or no-go in chat, once, with a read-only list of the files changed since the docs update (a prompt for you, not a gate), and `record.sh post` posts the record. GO is posted only over a PASS verdict; NO-GO is always allowed. The command then runs `record.sh check`, the one check `/sc:release` runs, and prints `next` as `/sc:release X.Y.Z` only after that check passes.
 
 **What it writes:** the candidate parent issue, one issue per test, a comment of evidence on each, bug issues and fix pull requests for Blocking failures, the promotion pull request and its merge, and the posted record. Working files live in a private temporary directory outside the checkout. It sets no trigger label, no `Approved` value and no Pipeline on a test issue, so the issue watcher never claims one.
 
@@ -774,7 +782,7 @@ An unknown flag, a flag with no value, a repeated flag, a `--commit` that is not
 /sc:release-testing --team ~/.config/superclaude/iteration-plan.json
 ```
 
-**Related:** [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) (settles the bug issue of a fix) and [`/sc:post-release`](#scpost-release---post-release-follow-through) (runs after the release). The skill is `~/.claude/skills/sc-release-testing-protocol/` and the design is `docs/designs/sc-release-testing.md`.
+**Related:** [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) (settles the bug issue of a fix) and [`/sc:post-release`](#scpost-release---post-release-follow-through) (its read-only `drift` route runs at the go decision). The skill is `~/.claude/skills/sc-release-testing-protocol/` and the design is `docs/designs/sc-release-testing.md`.
 
 **MCP servers:** none
 
diff --git a/tests/docs/test_post_release_docs.py b/tests/docs/test_post_release_docs.py
index df692be1c..a35f14b6a 100644
--- a/tests/docs/test_post_release_docs.py
+++ b/tests/docs/test_post_release_docs.py
@@ -111,3 +111,109 @@ def test_orchestrator_page_never_worker_list_names_post_release():
         "docs/user-guide/orchestrator-mode.md", "- Some commands are never workers:"
     )
     assert "`/sc:post-release`" in line
+
+
+# --- release prep runs the docs update (issue 1374) --------------------------------------------
+
+
+def _guide(heading: str) -> str:
+    text = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
+    start = text.index(heading)
+    return text[start : text.index("\n---\n", start)]
+
+
+def test_user_guide_post_release_section_names_the_new_inputs_and_the_repair_role():
+    section = _guide("### `/sc:post-release` - Post-Release Follow-Through")
+    for flag in (
+        "`--anchor",
+        "`--since",
+        "`--protect",
+        "`drift`",
+        "`--manifest",
+        "`--head",
+    ):
+        assert flag in section, flag
+    assert "release prep runs this command itself" in section
+    assert "only as the repair after a tag" in section
+    assert "It needs an existing release tag." not in section
+    assert "needs an existing release tag unless `--anchor` is given" in section
+
+
+def test_user_guide_release_prep_section_says_prep_runs_the_docs_update_in_two_commits():
+    section = " ".join(_guide("### `/sc:release-prep` - Prepare a Release").split())
+    assert "runs the docs update" in section and "two commits" in section
+    assert "`docs(release): sync the docs of X.Y.Z`" in section
+    for code in ("`E-SYNC`", "`E-PROTECT`", "`E-DOCS-COMMIT`"):
+        assert code in section, code
+    assert "`state` field" in section and "`synced`" in section
+
+
+def test_user_guide_release_section_says_a_finished_run_ends_next_none():
+    section = _guide("### `/sc:release` - Release a Tested Candidate")
+    assert "a finished run ends with `next: none`" in section
+    assert "`/sc:post-release`" not in section.split("**Related:**", 1)[1]
+    text = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
+    assert "next: /sc:post-release" not in text
+
+
+def test_no_page_sends_a_person_to_post_release_as_the_normal_next_step():
+    readme = (ROOT / "README.md").read_text(encoding="utf-8")
+    assert "followed by `/sc:post-release`" not in readme
+    index = (ROOT / "docs/developer-guide/documentation-index.md").read_text(
+        encoding="utf-8"
+    )
+    assert "and post-release follow-through" not in index
+    for path in (
+        "docs/developer-guide/documentation-index.md",
+        "docs/developer-guide/README.md",
+    ):
+        text = (ROOT / path).read_text(encoding="utf-8")
+        assert (
+            "`/sc:release-prep`, `/sc:release-testing`, `/sc:release` and `/sc:post-release`"
+            not in text
+        ), path
+    guide = _guide("### `/sc:release-testing`")
+    assert "(runs after the release)" not in guide
+
+
+def _unreleased() -> str:
+    text = _changelog()
+    start = text.index("## [Unreleased]")
+    return text[start : text.index("\n## [", start + 1)]
+
+
+def test_the_changelog_entry_for_the_docs_update_is_under_unreleased():
+    section = _unreleased()
+    start = section.index("### Changed: release prep runs the docs update")
+    nxt = section.find("\n### ", start + 1)
+    entry = section[start : nxt if nxt != -1 else len(section)]
+    for phrase in (
+        "`/sc:release-prep`",
+        "`/sc:post-release`",
+        "`--anchor ",
+        "`--protect ",
+        "`drift`",
+    ):
+        assert phrase in entry, phrase
+    assert not [d for d in DASHES if d in entry]
+
+
+def test_g06_still_expects_two_skill_matches_in_the_post_release_command_file():
+    """Regression guard: the command file keeps its two `Skill sc:post-release-protocol` matches."""
+    command = (ROOT / "src/superclaude/commands/post-release.md").read_text(
+        encoding="utf-8"
+    )
+    assert command.count("Skill sc:post-release-protocol") >= 2
+    g06 = (ROOT / "docs/testing/release/G06-pr-git-closeout.md").read_text(
+        encoding="utf-8"
+    )
+    assert "grep -c 'Skill sc:post-release-protocol'" in g06
+    assert "then `1`, then `2` or more" in g06
+
+
+def test_g06_bare_command_step_names_the_before_tag_and_drift_forms():
+    g06 = (ROOT / "docs/testing/release/G06-pr-git-closeout.md").read_text(
+        encoding="utf-8"
+    )
+    step = g06[g06.index("#### cmd: post-release") :].split("#### ", 2)[1]
+    assert "`--anchor`" in step and "`drift`" in step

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
