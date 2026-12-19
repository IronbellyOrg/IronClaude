41eb93ab2bbde61aeb540fa5e061e9093babe5ff
Review one task for spec compliance.

Task brief: ## Task 12: Update the release procedure page and the pipeline page

Depends on: Task 9, Task 10, Task 11

Section 5.5. Edit `docs/developer-guide/release-procedure.md` (the head and the "followed by" sentence; the Step 2 lead; item 6 and a short "The docs update" paragraph after the commit lines, with no new item number; the "Prep stops here" paragraph; Step 6 becomes the repair path, keeps its title and both pinned commands and the sentence naming "the WARN bullet of Wave 0" and `docs/testing/vX.Y.Z/`, drops "It runs only after the tag exists", says a repair run keeps the anchor an earlier run stored, and gets one example of the before-tag form labelled as what prep runs for you, unless the build records a reason in the pull request for leaving it out because such an example can read like a by-hand command; the Sources row) and `docs/developer-guide/release-pipeline.md` (the intro, the chain drawing ending `-> next: none` with a box for the docs update and the drift list, and any row of its "where a change must be made in several places" table that names the post-release scan). Update `tests/docs/test_release_procedure.py` (keep the contents, nine H2 sections and Step 6 pins; add: Step 2 says the prep pull request carries the docs update; the page no longer says a release is "followed by `/sc:post-release`") and check any pin on `release-pipeline.md` (Grep `tests/` for the page name).

Acceptance criteria:
- The page says the prep pull request carries two commits, that the docs update is the skill's step with no by-hand line, that a release prepped without it is repaired in Step 6, and that merges into development after the prep merge are covered by the next release's update from the stored anchor.
- `uv run pytest tests/docs/test_release_procedure.py -v` passes with the Step 6 commands `git switch -c post-release-vX.Y.Z origin/<development>` and `/sc:post-release vX.Y.Z` still present; the new assertions fail on the unchanged page; the pipeline page's drawing no longer ends with `next: /sc:post-release vX.Y.Z`.

AC ids (in source order):
T12.AC1: The page says the prep pull request carries two commits, that the docs update is the skill's step with no by-hand line, 
T12.AC2: `uv run pytest tests/docs/test_release_procedure.py -v` passes with the Step 6 commands `git switch -c post-release-vX.Y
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
Start sha: 41eb93ab2bbde61aeb540fa5e061e9093babe5ff
Diff against the start snapshot: diff --git a/docs/developer-guide/release-pipeline.md b/docs/developer-guide/release-pipeline.md
index 6835a64b6..85f227568 100644
--- a/docs/developer-guide/release-pipeline.md
+++ b/docs/developer-guide/release-pipeline.md
@@ -1,8 +1,8 @@
 # Branch Roles and the Release Pipeline
 
-This page is the model behind a release: the three branch roles, the four commands that carry a release from preparation to the post-release scan, which script owns each decision, and where a change must be made in several places at once. It is for an engineer who maintains these parts. The operator steps are in [Release Procedure](release-procedure.md), and the rulesets and the staging run sheet are in [Branch Protection](branch-protection.md); this page does not repeat them.
+This page is the model behind a release: the three branch roles, the three commands that carry a release from preparation to the tag (the docs update runs inside release prep), which script owns each decision, and where a change must be made in several places at once. It is for an engineer who maintains these parts. The operator steps are in [Release Procedure](release-procedure.md), and the rulesets and the staging run sheet are in [Branch Protection](branch-protection.md); this page does not repeat them.
 
-Every line reference is to tag `v6.4.0` (commit `f06c16c61`). Anything this page could not read from the tag is marked `[UNVERIFIED]`.
+Every line reference is to tag `v6.4.0` (commit `f06c16c61`). Anything this page could not read from the tag is marked `[UNVERIFIED]`. The parts that add the docs update to release prep are newer than that tag and carry no line references.
 
 ## Status at the tag: built and not built
 
@@ -67,30 +67,36 @@ The hooks never read the file (comment at `tests/identity/test_github_files_and_
 
 ```text
 /sc:release-prep X.Y.Z
-   release data on the development branch (version, changelog, notes, retire data)
-   one prep PR, merged by a person                     -> next: /sc:release-testing --commit <sha>
+   release data on the development branch (version, changelog, notes, retire data)  -> commit 1
+   docs update, run by release prep before its pull request (user docs, technical docs,
+   install and deploy scripts); the five prep files stay byte for byte unchanged      -> commit 2
+   one prep PR with both commits, merged by a person   -> next: /sc:release-testing --commit <sha>
 /sc:release-testing [--commit <sha>]
    promote one development commit to staging (pinned PR, merge commit)
    file one parent issue and one issue per catalogue row, run, record, fix loop
-   owner says go or no-go; the record is posted        -> next: /sc:release X.Y.Z
+   a fix edits the doc it affects in its own pull request
+   owner says go or no-go, with the drift list (files changed since the docs update);
+   the record is posted                                -> next: /sc:release X.Y.Z
 /sc:release X.Y.Z
    release PR staging -> release (frozen head), one go, pinned merge, annotated tag,
    GitHub release, merge-back PR release -> development, evidence on the parent issue
-                                                        -> next: /sc:post-release vX.Y.Z
-/sc:post-release vX.Y.Z   (separate protocol; scans the tag)
+   no docs step                                         -> next: none
 ```
 
-`/sc:release-prep`, `/sc:release-testing` and `/sc:release` are for a person or an orchestrator relaying the person's go, never a worker (`release-prep.md:16`, `release-testing.md:21`, `release.md:20`). Each ends by printing the command that comes next (`release_prep.py:960-965`; `sc-release-testing-protocol/SKILL.md:73`; `sc-release-protocol/SKILL.md:51`).
+`/sc:post-release vX.Y.Z` is a separate protocol and has no place in the chain above: it stays only as the repair after a tag, for a release prepped without the docs update or for docs that drifted.
+
+`/sc:release-prep`, `/sc:release-testing` and `/sc:release` are for a person or an orchestrator relaying the person's go, never a worker (`release-prep.md:16`, `release-testing.md:21`, `release.md:20`). Release prep and release testing each end by printing the command that comes next (`release_prep.py:960-965`; `sc-release-testing-protocol/SKILL.md:73`); `/sc:release` ends with `next: none`.
 
 ### Stage 1: `/sc:release-prep`
 
-`scripts/release_prep.py` is the only reader of prep state. It has two subcommands, `propose [X.Y.Z] [--pr N]` and `check X.Y.Z [--base REF | --pr N]`, and prints one last line `RELEASE_PREP <WORD> ... next: <text>` (`scripts/release_prep.py:11-19,973-995`).
+`scripts/release_prep.py` is the only reader of prep state. It has two subcommands, `propose [X.Y.Z] [--pr N]` and `check X.Y.Z [--base REF [--docs] | --pr N]`, and prints one last line `RELEASE_PREP <WORD> ... next: <text>` (`scripts/release_prep.py:11-19,973-995`).
 
 - Words: exit 0 for `PROPOSED`, `PREP_IN_PROGRESS`, `PREP_PR_OPEN`, `PREP_PR_MERGED`, `CHECKED_OK`, `PREP_MERGED`; exit 1 for `REFUSED` and `CHECK_FAILED`; exit 2 for a usage error (`release_prep.py:17-19,32-39`).
 - Read-only by construction: `_allowed` lets through only a fixed set of git verbs, `gh pr list` and `gh pr view` with `--repo`, and the retire-data generator with `--check` (`release_prep.py:40-57,113-133`). The one write is `git fetch origin`. A test scans the source for write verbs (`tests/release_prep/test_script_rules.py:160-220`).
-- Nine legs in `check`, in this order: `version_format`, `version_files`, `unreleased_empty`, `section_ok`, `entries_kept`, `tag_absent`, `source_tags`, `notes`, `scope` (`release_prep.py:824-834`). `scope` allows only the prep paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `src/superclaude/cli/install_retired_data.py` and the notes page of that version, plus task files under `.dev/tasks/` (`release_prep.py:69-74,805-821`).
+- Nine legs in `check`, in this order: `version_format`, `version_files`, `unreleased_empty`, `section_ok`, `entries_kept`, `tag_absent`, `source_tags`, `notes`, `scope` (`release_prep.py:824-834`). `scope` allows only the prep paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `src/superclaude/cli/install_retired_data.py` and the notes page of that version, plus task files under `.dev/tasks/` (`release_prep.py:69-74,805-821`). With `--docs` it reads the staged docs paths instead and fails a staged prep path or a path in a protected folder; after the merge it also accepts the paths a docs commit of the pull request changed.
 - With `--pr N` the legs read the merge commit of the merged prep PR, and a prep PR merged by squash or rebase is refused because it has one parent (`release_prep.py:837-883`).
-- The prep PR goes through `/sc:pr-submit --monitor 3` and never with a frozen head, because review fixes are wanted on it (`sc-release-prep-protocol/SKILL.md:16`). The skill edits five paths and stops at the person's merge (lines 15, 28).
+- The prep PR goes through `/sc:pr-submit --monitor 3` and never with a frozen head, because review fixes are wanted on it (`sc-release-prep-protocol/SKILL.md:16`). The skill edits five paths, runs the docs update and stops at the person's merge (lines 15, 28).
+- The docs update is the skill's own step, run through its `DOCS_SYNC` setting after the prep commit. The skill reads back only `status` and `report_path`, checks that the five prep files are byte for byte unchanged, stages what the update wrote, runs `check X.Y.Z --base origin/<development> --docs` and makes the second commit `docs(release): sync the docs of X.Y.Z`. A failure is a named stop (`E-SYNC`, `E-PROTECT` or `E-DOCS-COMMIT`) and nothing is pushed. The script prints the `protect:` line the update must leave alone, and says `state=committed` before the docs commit and `state=synced` after it.
 
 Defect at the tag: `release-prep.md:14` says "eight named legs"; the script has nine (`release_prep.py:4,824-834`). Recorded, not edited here.
 
@@ -113,6 +119,7 @@ Points a maintainer must know:
 - `check` prints exactly one line: `RECORD ok commit=<sha> version=X.Y.Z parent=<n>` (exit 0) or `RECORD refuse why=<none|head_moved|not_go|unreadable>` (exit 1). It reads only the newest record comment of the parent's author, refuses an edited comment, and requires the live staging head to equal the recorded commit (`record.sh:152-169`). Every new push to staging therefore voids the go.
 - The catalogue has 31 rows: G01 to G18, C1, B1, U1 to U3, A1 to A6, P1, R1 (`SKILL.md:19`). The design document is `docs/designs/sc-release-testing.md`; it has no status line, and its section 10 (line 343) still describes the post-release split as future work, although `sc-post-release-protocol` now has three workstreams (`docs/designs/sc-release-testing.md:343-350`).
 - Every pull request this stage opens goes through `/sc:pr-submit --monitor 3`; the promotion PR adds `--frozen-head` because its head must stay exactly `X` (`SKILL.md:32`).
+- Before the go question the skill runs the read-only drift list through its `DOCS_DRIFT` setting and shows the files changed since the docs update. It is a prompt for the owner, not a gate, and it never changes the verdict. A fix agent edits the doc a fix affects inside the fix pull request (`refs/fix.md`); nothing checks that it did.
 
 ### Stage 3: `/sc:release`
 
@@ -134,6 +141,7 @@ Points a maintainer must know:
 |---|---|---|
 | A role value | `.github/rulesets/protect-<value>.json`, the three workflow lists, every `identity-floor` line, both hook version stamps, the pre-push hook sha256 pin | `tests/identity/`, `tests/cli/test_install_hooks.py` (see `branch-protection.md:75`) |
 | The prep paths or the notes-token rule | `release_prep.py`, `release.sh` `before`, the prep skill's stage line | `tests/release_prep/test_parity.py:3-14` |
+| The folders the docs update must leave alone, or the title of the docs commit | `PROTECTED_DIRS` and `DOCS_TITLE_PREFIX` in `release_prep.py` (the skill reads the folders from the script's `protect:` line and types no list), the prep skill's docs commit line | `tests/release_prep/test_docs_sync.py`, `tests/skills/test_release_prep_runs_post_release.py` |
 | The release record template (`templates/record.md`) | `record.sh` `check` (it demands the exact template, keys and order) | `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_templates.py` (both name the record template; what each asserts was not read, `[UNVERIFIED]`) |
 | The number of staging parity items | the count printed in `branch-protection.md` (`PARITY_OK items=21`) | `tests/identity/test_staging_parity.py:45-46` asserts 21 items and the last line |
 | The text of `docs/developer-guide/release-procedure.md` | the commands the skills run | `tests/docs/test_release_procedure.py` (what it asserts was not read, `[UNVERIFIED]`) |
diff --git a/docs/developer-guide/release-procedure.md b/docs/developer-guide/release-procedure.md
index cf16799fd..03cfdc77e 100644
--- a/docs/developer-guide/release-procedure.md
+++ b/docs/developer-guide/release-procedure.md
@@ -1,6 +1,6 @@
 # Release Procedure
 
-This is how a maintainer cuts an IronClaude release: the version bump, the release notes, the record of a tested candidate, the checks before the merge, the tag, the GitHub release and the post-release follow-through. The agent path is `/sc:release-prep X.Y.Z` for Step 2, then release testing, then `/sc:release X.Y.Z` for Steps 3 to 5; every by-hand line below stays usable without the skill. The CI workflows run on pushes and pull requests to the release and development branches, never on tags (`.github/workflows/test.yml:3-7`).
+This is how a maintainer cuts an IronClaude release: the version bump, the release notes, the record of a tested candidate, the checks before the merge, the tag, the GitHub release and the docs update that release prep runs before its pull request opens; `/sc:post-release` stays only as the repair after the tag. The agent path is `/sc:release-prep X.Y.Z` for Step 2, then release testing, then `/sc:release X.Y.Z` for Steps 3 to 5; every by-hand line below stays usable without the skill. The CI workflows run on pushes and pull requests to the release and development branches, never on tags (`.github/workflows/test.yml:3-7`).
 
 The procedure generalizes the one used for v5.0.0 (`.dev/releases/current/v5.0.0/DECISIONS.md`, decisions 7.1 to 7.7 and T1). Its old numbered gate was replaced by the reads in Step 3 and by the record that release testing writes. The changelog rules it relies on are in `src/superclaude/rules/core/changelog_maintenance.md` (installed as a rule file).
 
@@ -20,7 +20,7 @@ In the commands below, replace `X.Y.Z` with the version you are releasing, for e
 ## What a release is here
 
 - IronClaude is not published to PyPI. Users install from git with `pipx install git+https://github.com/IronbellyOrg/IronClaude`, then `superclaude install` (`scripts/README.md:3-9`).
-- An unpinned `pipx install git+https://github.com/IronbellyOrg/IronClaude` follows the default branch; a tagged install uses `@vX.Y.Z`. A release is a version number, a changelog section, a release-notes file, an annotated tag and a GitHub release on the fork, followed by `/sc:post-release`.
+- An unpinned `pipx install git+https://github.com/IronbellyOrg/IronClaude` follows the default branch; a tagged install uses `@vX.Y.Z`. A release is a version number, a changelog section, a release-notes file, the docs update of that version, an annotated tag and a GitHub release on the fork.
 - `<release>` and `<development>` take pull requests only: the server refuses direct pushes, force pushes and deletion, and release tags (`v*`) cannot be deleted, rewritten or moved (see [Branch Protection](branch-protection.md)). Ordinary PRs target `<development>`. A person promotes a tested batch with a release PR from `<staging>` to `<release>`, merged as a merge commit, and the annotated tag goes on that merge commit. `<release>` is then merged back into `<development>` by pull request. Creating a new tag stays open: Step 4 creates it, on the merge commit of the release PR.
 - Every pull request into `<release>`, `<staging>` or `<development>` also needs one approving review before it can merge (code-owner review where it changes `.github/issue-watch-approvers/` or `.github/CODEOWNERS`), and a push to the pull request voids earlier approvals. The author cannot approve their own pull request, so each of the three pull requests of a release (release-prep, release, merge-back) needs a second reviewer, or the release owner's hand merge in GitHub with the bypass of the review rule, which is the normal path (Step 4). The command-line `--admin` merge is the release owner's alone and the procedure never types it. See [Branch Protection](branch-protection.md).
 - Every `gh` command carries `--repo IronbellyOrg/IronClaude`. This repository is a fork, and without `--repo` the GitHub CLI targets the upstream parent.
@@ -39,7 +39,7 @@ A removed command, flag, core file or MCP server is a breaking change. That is w
 
 ## Step 2: Prepare the release in development
 
-Run `/sc:release-prep X.Y.Z`, or follow the items by hand. A release takes three PRs. The release-prep PR goes into `<development>` and carries the version bump, the changelog cut and the release notes. The release PR goes from `<staging>` to `<release>` and carries nothing new: it only promotes what `<staging>` already holds, the commit that release testing recorded a go for. The merge-back PR goes from `<release>` into `<development>`. Items 2 to 5 are done on a branch cut from `origin/<development>`.
+Run `/sc:release-prep X.Y.Z`, or follow the items by hand. A release takes three PRs. The release-prep PR goes into `<development>` and carries the version bump, the changelog cut, the release notes and the docs update, as a second commit. The release PR goes from `<staging>` to `<release>` and carries nothing new: it only promotes what `<staging>` already holds, the commit that release testing recorded a go for. The merge-back PR goes from `<release>` into `<development>`. Items 2 to 5 are done on a branch cut from `origin/<development>`.
 
 1. **Precondition: the previous release is merged back.** `<release>` must already be an ancestor of `<development>`:
 
@@ -64,7 +64,7 @@ Run `/sc:release-prep X.Y.Z`, or follow the items by hand. A release takes three
    ```
 
    The script writes `src/superclaude/cli/install_retired_data.py` (`scripts/gen_retired_install_data.py:1-23`). It reads names and file hashes with `git ls-tree` and `git cat-file` against each tag and compares them with the working tree. A workspace that skips a release only keeps retiring older names if every older tag is passed too.
-6. **Check the result, then stage and commit it.** The read-only script proposes a version and checks the result with nine legs: `version_format`, `version_files`, `unreleased_empty`, `section_ok`, `entries_kept`, `tag_absent`, `source_tags`, `notes` and `scope`. The ninth, `scope`, reads the index (what is staged) before the commit and, after the merge, the paths the merge commit changed. It fails on any path that is not one of the five prep paths, and lets task files under `.dev/tasks/` through, because they are always staged in this repository.
+6. **Check the result, then stage and commit it.** The read-only script proposes a version and checks the result with nine legs: `version_format`, `version_files`, `unreleased_empty`, `section_ok`, `entries_kept`, `tag_absent`, `source_tags`, `notes` and `scope`. The ninth, `scope`, reads the index (what is staged) before the commit and, after the merge, the paths the merge commit changed. It fails on any path that is not one of the five prep paths, and lets task files under `.dev/tasks/` through, because they are always staged in this repository. Before the docs commit the check runs with `--docs`, and the scope leg then reads the staged docs paths; after the merge it also accepts the paths the docs commit changed; a path in a product-code folder never passes.
 
    ```bash
    uv run --no-project python scripts/release_prep.py propose X.Y.Z
@@ -79,6 +79,8 @@ Run `/sc:release-prep X.Y.Z`, or follow the items by hand. A release takes three
    ```
 
    The skill runs the check once more after the stage line, so that the scope leg reads what is staged. When task files are staged, the commit line above would take them into the prep commit (it commits the whole index). By hand, run `git diff --cached --name-only` first: when it lists anything besides the five prep paths, commit with the same message and the five paths named after a double dash, `git commit -m "chore(release): prepare X.Y.Z" -- pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`, which leaves the task files staged and out of the commit. The skill does the same.
+
+   **The docs update.** After the prep commit the skill runs the docs update itself, through its `DOCS_SYNC` setting. It then checks that the five prep files are byte for byte unchanged, stages what the update wrote, runs `check X.Y.Z --base origin/<development> --docs`, and makes a second commit, `docs(release): sync the docs of X.Y.Z`. The page gives no by-hand line for the docs update: it is the skill's step, and a release prepped without it is the case Step 6 repairs after the tag.
 7. **Open the release-prep PR** with `/sc:pr-submit --monitor 3 --head <branch> --base <development> --title "chore(release): prepare X.Y.Z"` in Claude Code. Fallback when that command cannot run:
 
    ```bash
@@ -94,7 +96,7 @@ Run `/sc:release-prep X.Y.Z`, or follow the items by hand. A release takes three
 
    `reviewDecision` must be `APPROVED`; `REVIEW_REQUIRED` means get the approval first (a second reviewer, or the release owner's hand merge in GitHub). The prep PR is merged by the person, not by the monitor.
 
-Prep stops here: the owner merges the prep pull request in GitHub, then runs `/sc:release-prep X.Y.Z` again, which prints the next command, `/sc:release-testing --commit <sha>`. Release testing then records a go for that exact commit. Anything that merges into `<staging>` after the go needs a new record.
+Prep stops here: the pull request carries both commits. Changes merged into `<development>` after the prep merge are not in the docs update; the next release's update, which starts from the stored anchor, covers them. The owner merges the prep pull request in GitHub, then runs `/sc:release-prep X.Y.Z` again, which prints the next command, `/sc:release-testing --commit <sha>`. Release testing then records a go for that exact commit. Anything that merges into `<staging>` after the go needs a new record.
 
 ## Step 3: Check the candidate before the merge
 
@@ -244,7 +246,7 @@ Stop at the first failure, with one exception: `gh pr checks` exits with a nonze
 
 ## Step 6: Post-release follow-through
 
-Once the tag exists and `<release>` is merged back, cut a branch from the development role:
+This step is the repair path, not part of a normal release: release prep makes the docs update in Step 2, before its pull request opens. Use this step for a release that was prepped without the docs update, or for docs that drifted after it. Once the tag exists and `<release>` is merged back, cut a branch from the development role:
 
 ```bash
 git fetch origin
@@ -257,7 +259,7 @@ A branch cut before the release-prep PR merged carries the old version metadata,
 /sc:post-release vX.Y.Z
 ```
 
-The command takes an existing release tag (for example `v5.0.0`) and brings the release's external surface up to date: user docs, technical docs, and install and deploy scripts checked by real end-to-end runs. By default it writes its report and manifest to `docs/testing/vX.Y.Z/`. It runs only after the tag exists and matches the tag by its exact name.
+The command takes an existing release tag (for example `v5.0.0`) and brings the release's external surface up to date: user docs, technical docs, and install and deploy scripts checked by real end-to-end runs. By default it writes its report and manifest to `docs/testing/vX.Y.Z/`. It matches the tag by its exact name. A repair run keeps the anchor an earlier run stored: when the manifest of this version already holds an anchor, the repair run writes it into its own manifest unchanged, so the next release's update still starts from that anchor and not from the tag.
 
 Then start the next cycle: keep adding changes under `## [Unreleased]` in `CHANGELOG.md`.
 
@@ -275,5 +277,5 @@ Then start the next cycle: keep adding changes under `## [Unreleased]` in `CHANG
 | The agent path: the checks, the merge, the tag and the stop codes | the `/sc:release` command and its skill `sc-release-protocol` (its `scripts/release.sh`) |
 | The record call and its output | the `sc-release-testing-protocol` skill, `scripts/record.sh` (usage line at the top of the script) |
 | The prep items and the early check | the `/sc:release-prep` command and `scripts/release_prep.py` |
-| `/sc:post-release` input and output | the `/sc:post-release` command text (`post-release.md`), its input, its tag match and its `--output` default |
+| `/sc:post-release` input and output | the `/sc:post-release` command text (`post-release.md`): its input, its options `--anchor`, `--since`, `--protect`, `--manifest` and `--head`, its `drift` route, its tag match and its `--output` default |
 | Branch rules, tag rules and merge method | `docs/developer-guide/branch-protection.md` and `.github/rulesets/` |
diff --git a/tests/docs/test_release_procedure.py b/tests/docs/test_release_procedure.py
index fc91a33fe..377dd8b27 100644
--- a/tests/docs/test_release_procedure.py
+++ b/tests/docs/test_release_procedure.py
@@ -381,3 +381,72 @@ def test_contents_links_resolve():
     assert len(headings) == len(expected), headings
     for heading, start in zip(headings, expected):
         assert heading.startswith(start), (heading, start)
+
+
+# --- release prep runs the docs update (issue 1374) --------------------------------------------
+
+_PIPELINE = _REPO / "docs" / "developer-guide" / "release-pipeline.md"
+
+
+def test_step2_says_the_prep_pull_request_carries_the_docs_update_as_a_second_commit():
+    step2 = " ".join(_section("Step 2").split())
+    assert (
+        "carries the version bump, the changelog cut, the release notes and the docs "
+        "update, as a second commit"
+    ) in step2
+    assert "docs(release): sync the docs of X.Y.Z" in step2
+    assert "byte for byte unchanged" in step2
+    assert "check X.Y.Z --base origin/<development> --docs" in step2
+
+
+def test_the_page_gives_no_by_hand_line_for_the_docs_update():
+    for line in _fenced_lines(_section("Step 2")):
+        assert "docs(release)" not in line, line
+        assert "post-release" not in line, line
+        assert "--anchor" not in line, line
+    assert "The page gives no by-hand line for the docs update" in " ".join(
+        _section("Step 2").split()
+    )
+
+
+def test_the_page_no_longer_says_a_release_is_followed_by_post_release():
+    assert "followed by `/sc:post-release`" not in _TEXT
+    assert "and the post-release follow-through" not in _TEXT
+    assert "It runs only after the tag exists" not in _TEXT
+
+
+def test_prep_stops_here_says_both_commits_and_the_next_release_covers_later_merges():
+    step2 = " ".join(_section("Step 2").split())
+    stop = step2[step2.index("Prep stops here") :]
+    assert "carries both commits" in stop
+    assert "stored anchor" in stop and "next release" in stop
+
+
+def test_step6_is_the_repair_path_and_a_repair_run_keeps_the_stored_anchor():
+    step6 = " ".join(_section("Step 6").split())
+    assert "repair" in step6 and "prepped without the docs update" in step6
+    assert "a repair run keeps the anchor an earlier run stored" in step6.lower()
+    # the example of the before-tag form is left out on purpose: a fenced line of it would read
+    # as a by-hand command, and the docs update is the skill's step
+    assert "--anchor" not in "\n".join(_fenced_lines(_section("Step 6")))
+
+
+def test_the_pipeline_drawing_ends_at_release_with_next_none_and_boxes_the_docs_update():
+    text = _PIPELINE.read_text(encoding="utf-8")
+    drawing = (
+        text.split("## The pipeline", 1)[1].split("```text", 1)[1].split("```", 1)[0]
+    )
+    assert "-> next: none" in drawing
+    assert "next: /sc:post-release" not in drawing
+    assert "docs update" in drawing and "drift list" in drawing
+    assert "next: /sc:post-release vX.Y.Z" not in text
+
+
+def test_step6_gives_the_carry_rule_as_the_reason_the_repair_run_keeps_the_anchor():
+    """The kept anchor serves the next release's update, not the repair run's own diff."""
+    step6 = " ".join(_section("Step 6").split())
+    assert (
+        "writes it into its own manifest unchanged, so the next release's update still "
+        "starts from that anchor and not from the tag"
+    ) in step6
+    assert "so it looks at the changes since that anchor" not in step6

Codegraph context
index_state: fresh
checked_at: 2026-12-17T15:44:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Q2b ran for the symbols this task changed; see the task note below if any.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): Review r1-1 of Task 12 (first review). Earlier blocking findings: none.
Acceptance criteria T12.AC1 and T12.AC2 met.

F1.1 ac=scope at=docs/developer-guide/release-procedure.md:262 chk=n,y,n,n family=step6-anchor-reason Blocking (Decision): Step 6 said a repair run "keeps the anchor an earlier run stored in its manifest, so it looks at the changes since that anchor and not only since the previous tag". In the live code a repair run starts its comparison from the manifest of the release before this one (additive-diff.md, Diff base); it copies this version's stored anchor into its new manifest only so that the next release starts from it (resolve.py carry rule). The kept anchor does not change what the repair run itself looks at. Fix: say it is the carry rule and the next release's update.

F1.2 note release-procedure.md:23 the line lost the repair clause of the spec table; line 3 carries it.
F1.3 note release-pipeline.md:144 text the task did not list (a table row, new Stage 1 and 2 bullets, a sentence on line 5); every claim true.
F1.4 note release-pipeline.md:98 two new statements sit under citations that point at the v6.4.0 tag.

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
