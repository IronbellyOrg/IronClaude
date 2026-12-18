8791b860f6e57a53c6606f4546dd69dbb7e86fde
Review one task for spec compliance.

Task brief: ## Task 11: Update the user guide, the routing guide with its copies, the changelog and run the regression gate

Depends on: Task 10

Edit `docs/user-guide/commands.md`: the usage line at line 827 and the options table that follows (lines 827 to 835) carry the two new options, and the sentence at line 853 (which says the command will not write to the Coder repo and does not build the Coder test template) is reworded to say the skill makes one dispatch of the staging template workflow, reads that one run back and reports its version. Edit `src/superclaude/core/HOW-WE-WORK.md`: line 239 holds the bracket option list and line 308 names the options in prose; change both so they name the two new options. Then copy that file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and rerun the level-table copy into `src/superclaude/core/CLAUDE.md`, as the project `CLAUDE.md` section "Key Documentation Files" says, and run the tests that check both copies (`uv run pytest tests/ -q -k "how_we_work or HOW_WE_WORK"` finds them by name; run the files they live in). Add one `### Changed` entry under `## [Unreleased]` of `CHANGELOG.md` in the style of the entry of issue 1374 already there: `/sc:release-testing` now starts the Coder test template build for the promoted commit through `scripts/build-template.sh`, reads the run back and reports the version; the settings `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF` and the two options; a failed build is reported and the tests go on; the schedule stays as a backstop. Do not edit `docs/developer-guide/release-pipeline.md` (line 107 says "Three scripts ... All three take the three role values" and becomes stale; it is outside the allowed set): write that follow-up in `./artifacts/t11-follow-ups.md` for the pull request body. Then run `make sync-dev`; the generated copies stay unstaged.

Acceptance criteria:
- `docs/user-guide/commands.md` no longer says the command never writes to the Coder repo or does not build the Coder test template, and shows the two new options in its usage line and options table.
- `src/superclaude/core/HOW-WE-WORK.md` lines 239 and 308 name the two new options; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is byte-identical to it (`cmp` exits 0); the tests that check the two copies and the `CLAUDE.md` level table pass.
- The regression gate of section 7 passes in full: `uv run pytest tests/skills/test_release_testing_*.py tests/commands/test_release_testing_command.py -q`, `make lint` and `make verify-sync` all pass, and none of them has a base-comparison exception (MR-3); then the full suite `uv run pytest` (output in `./artifacts/t11-full-suite.log`) passes, or every failure of that full-suite run is also present on a clean checkout of `origin/integration` (made with `git worktree add` under a `mktemp -d` path, the suite run there with output in `./artifacts/t11-base-suite.log`, and the failing test names compared in `./artifacts/t11-compare.md`), so no failure is blamed on this change that the base also has.
- `CHANGELOG.md` holds the new entry under `## [Unreleased]`; `git status --short` shows no path under the ignored `.claude/` folder staged.

AC ids (in source order):
T11.AC1: `docs/user-guide/commands.md` no longer says the command never writes to the Coder repo or does not build the Coder test template, and shows the two new options in its usage line and options table.
T11.AC2: `src/superclaude/core/HOW-WE-WORK.md` lines 239 and 308 name the two new options; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is byte-identical to it (`cmp` exits 0); the tests that check the two copies and the `CLAUDE.md` level table pass.
T11.AC3: The regression gate of section 7 passes in full: `uv run pytest tests/skills/test_release_testing_*.py tests/commands/test_release_testing_command.py -q`, `make lint` and `make verify-sync` all pass, and none of them has a base-comparison exception (MR-3); then the full suite `uv run pytest` (output in `./artifacts/t11-full-suite.log`) passes, or every failure of that full-suite run is also present on a clean checkout of `origin/integration` (made with `git worktree add` under a `mktemp -d` path, the suite run there with output in `./artifacts/t11-base-suite.log`, and the failing test names compared in `./artifacts/t11-compare.md`), so no failure is blamed on this change that the base also has.
T11.AC4: `CHANGELOG.md` holds the new entry under `## [Unreleased]`; `git status --short` shows no path under the ignored `.claude/` folder staged.
Global constraints: ## Constraints
- Section numbers below ("section 3.5", "section 7") mean the headings of `./source.md`. Section 10 of the source is the list of findings of the first plan review; every item in it is carried out in the task named for it below.
- Tests come first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass. An acceptance bullet names the test file and the tests it needs; it never requires a test that a later task writes.
- Python is run with `uv run` only. No task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated development copies under the ignored `.claude/` folder are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill, `src/superclaude/cli/install_skill.py` and `docs/developer-guide/release-pipeline.md` are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder"; script paths are `scripts/...` inside it). The protocol test is `tests/skills/test_release_testing_protocol.py`; the command test is `tests/commands/test_release_testing_command.py`; the new test file is `tests/skills/test_release_testing_build_template.py`.
Start sha: 8791b860f6e57a53c6606f4546dd69dbb7e86fde
Diff against the start snapshot: diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index e2158f376..1589a5cdc 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -824,7 +824,7 @@ Full option list: `~/.claude/commands/sc/release-split.md`.
 **Syntax:**
 
 ```
-/sc:release-testing [--commit <sha>] [--team <path>]
+/sc:release-testing [--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]
 ```
 
 **Options:**
@@ -833,24 +833,26 @@ Full option list: `~/.claude/commands/sc/release-split.md`.
 |----------|----------|--------------|
 | `--commit <sha>` | no | The development commit to test: 7 to 40 hex digits. Without it, the merge commit of the merged prep pull request (found by the prep check). A run in progress for another commit is not replaced |
 | `--team <path>` | no | The team file (or its pointer file) that proposes who each issue is assigned to. Without it, the default team file is used; when it is missing you name the people |
+| `--coder-repo <owner/repo>` | no | The Coder repository that holds the staging template workflow. Without it, the skill setting `CODER_REPO` is used |
+| `--coder-workflow <file>` | no | The workflow file of that repository that builds the Coder test template. Without it, the skill setting `CODER_WORKFLOW` is used. The branch the workflow runs from is the skill setting `CODER_REF` |
 
-An unknown flag, a flag with no value, a repeated flag, a `--commit` that is not 7 to 40 hex digits, a `--team` whose value starts with a dash or any argument that is not a flag prints the usage and stops with no write.
+An unknown flag, a flag with no value, a repeated flag, a `--commit` that is not 7 to 40 hex digits, a `--team` whose value starts with a dash, a `--coder-repo` that is not `owner/repo` or names the public upstream project, a `--coder-workflow` that is not a `.yml` or `.yaml` file name or any argument that is not a flag prints the usage and stops with no write.
 
 **What it does:**
 
 1. Intake: it reads the three branch roles (development, staging, release) and checks that `gh` is signed in and `jq` is installed. A missing role or tool stops the run with nothing written.
-2. Promote: `scripts/file-tests.sh propose` proposes who each issue is assigned to, and you are asked that one question before anything is filed. `file-tests.sh open` then opens the candidate parent issue, and `scripts/promote.sh run` puts the commit on the staging branch through a pull request pinned to it. A person approves or merges that pull request by hand when a rule asks for it, and the command tells you when it is waiting.
+2. Promote: `scripts/file-tests.sh propose` proposes who each issue is assigned to, and you are asked that one question before anything is filed. `file-tests.sh open` then opens the candidate parent issue, and `scripts/promote.sh run` puts the commit on the staging branch through a pull request pinned to it. A person approves or merges that pull request by hand when a rule asks for it, and the command tells you when it is waiting. Once the commit is on the staging branch, the command starts the Coder test template build for that commit (`scripts/build-template.sh run`): one dispatch of the staging template workflow, the run read back, and the new template version reported. A failed build is reported and the tests go on; the schedule of that workflow stays as a backstop.
 3. File and run: `file-tests.sh rows` opens one issue per catalogue test. The command runs every `agent` and `live` row, grades each finding by its consequence and posts each result, with its commands and exit codes, as one comment on the row's issue (`scripts/record.sh result`). Rows of kind `human` are listed in the result and never run.
 4. Fix loop: a failed row with a Blocking finding becomes a bug issue and a fix pull request into the staging branch (`/sc:pr-submit --monitor 3`), merged through `promote.sh merge` and settled with `/sc:closeout`. Rows the fix touches run again. There are at most 2 fix cycles (3 passes) per candidate.
 5. Record: `scripts/record.sh build` writes the Release Candidate Record and its verdict (PASS, FAIL or ESCALATE) from the evidence. You are asked for go or no-go in chat, once, with a read-only list of the files changed since the docs update (a prompt for you, not a gate), and `record.sh post` posts the record. GO is posted only over a PASS verdict; NO-GO is always allowed. The command then runs `record.sh check`, the one check `/sc:release` runs, and prints `next` as `/sc:release X.Y.Z` only after that check passes.
 
-**What it writes:** the candidate parent issue, one issue per test, a comment of evidence on each, bug issues and fix pull requests for Blocking failures, the promotion pull request and its merge, and the posted record. Working files live in a private temporary directory outside the checkout. It sets no trigger label, no `Approved` value and no Pipeline on a test issue, so the issue watcher never claims one.
+**What it writes:** the candidate parent issue, one issue per test, a comment of evidence on each, bug issues and fix pull requests for Blocking failures, the promotion pull request and its merge, one dispatch of the Coder staging template workflow, and the posted record. Working files live in a private temporary directory outside the checkout. It sets no trigger label, no `Approved` value and no Pipeline on a test issue, so the issue watcher never claims one.
 
 **Waiting on you (6.4.1):** each time the session waits on the owner (the assignee question, a pull request approval, an escalation, the follow-up question, go or no-go) its message ends with a last line that starts exactly `DECISION NEEDED:` and holds the question; on a wait, that line is the only text after the result block. The command never edits product source in your checkout: a fix is written by an agent in its own worktree.
 
 **The result:** one fixed block, printed last and also after a stop (a usage stop prints only the usage). It names the candidate, the parent issue, the promotion pull request, the passes, the rows, the verdict, your decision, the line of the record check, the open `human` rows, any escalation, the stop code and `next`.
 
-**What it will not do:** merge anything by hand, approve a pull request, bypass a rule or push anywhere but `origin`; type a branch name; run a `human` row, waive a `safety` row or waive any row without your own quoted words; record a PASS over an open Blocking finding; type the verdict, edit a posted record or post GO over a FAIL verdict; start a fourth pass on one candidate; write to the Coder repo; or show or post a secret. It does not build the identity file that holds the branch roles, the staging branch or the Coder test template: those are separate items.
+**What it will not do:** merge anything by hand, approve a pull request, bypass a rule or push anywhere but `origin`; type a branch name; run a `human` row, waive a `safety` row or waive any row without your own quoted words; record a PASS over an open Blocking finding; type the verdict, edit a posted record or post GO over a FAIL verdict; start a fourth pass on one candidate; write to the Coder repo except the one dispatch of the staging template workflow; or show or post a secret. It does not build the identity file that holds the branch roles or the staging branch: those are separate items.
 
 **Who may run it:** a person or the orchestrator. It is never dispatched as a worker, because it opens issues, merges pull requests and asks the owner.
 
diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index cff1d0699..72a6cdbab 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -236,7 +236,7 @@ Select the whole requested outcome, not a generic phrase such as review, error,
 | Release boundary assessment | `/sc:release-split <artifact>` needs identifiable scope. Preserve output, depth, interaction, no-split or validated-proposal resume-from input. | Neutral split/no-split decision and release artifacts/fidelity evidence. No product plan execution or Git operations. Release 2 planning stays gated on real Release 1 validation. |
 | Tag and publish a release | `/sc:release <X.Y.Z>` for a tested staging commit; `--check` is read-only. | One go from the owner covers the merge, the annotated tag, the GitHub release and the merge-back; an unapproved pull request stops at your hand merge and the same command resumes. For a person, never a worker. |
 | Docs repair after a tag | `/sc:post-release <existing-tag>` with requested output, only as the repair after a tag; `/sc:release-prep` runs the docs update itself before its pull request, so a normal release needs no post-tag run. | Owned mutating lifecycle: docs and install/deploy surface with real validation. Preserve consolidated-plan and outward-action approvals; no unsupported install success claims. |
-| Release candidate testing | `/sc:release-testing [--commit <sha>] [--team <path>]` runs after `sc:release-prep` and before `sc:release`, which ends with `next: none`. Without `--commit` it tests the merge commit of the merged prep pull request, which its first step checks; `--team` names the team file that proposes who each issue is assigned to. | Changes files and posts to GitHub, and asks first: who each issue is assigned to, and the owner's go or no-go. It puts one development commit on the staging branch through a pull request pinned to that commit, files a parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts their evidence, loops fixes (at most 2 cycles), then posts the record that `sc:release` checks. It never runs a `human` test or waives a test without the owner's own words. For a person or the orchestrator, never a worker. |
+| Release candidate testing | `/sc:release-testing [--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]` runs after `sc:release-prep` and before `sc:release`, which ends with `next: none`. Without `--commit` it tests the merge commit of the merged prep pull request, which its first step checks; `--team` names the team file that proposes who each issue is assigned to; `--coder-repo` and `--coder-workflow` name the Coder repository and the workflow file that build the Coder test template. | Changes files and posts to GitHub, and asks first: who each issue is assigned to, and the owner's go or no-go. It puts one development commit on the staging branch through a pull request pinned to that commit, starts the Coder test template build for that commit and reports its version (a failed build is reported and the tests go on), files a parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts their evidence, loops fixes (at most 2 cycles), then posts the record that `sc:release` checks. It never runs a `human` test or waives a test without the owner's own words. For a person or the orchestrator, never a worker. |
 | Tier-rule validation | `/sc:validate-tests <YAML-file-or-directory>` retains verbose/summary/category/stop-on-fail/report controls. | Classification expectation results only, not application coverage or repairs. Verify the supplied/default suite exists; advertised default tests/sc-task is absent in this checkout. Report missing prerequisite, never illustrative test counts as results. |
 
 If evaluation intent is ambiguous, ask whether the user wants a new suite or a supervised existing-suite run. If tasklist intent is ambiguous, distinguish a checked workflow plan from a plain checklist before selecting. A business review of a PRD, placeholder review of translations and a compile of existing code keep their specialized outcomes; a broken build instead needs diagnosis.
@@ -305,7 +305,7 @@ Additional operations and explicit coordination choices. These entries can be re
 | `/sc:iteration-clickup` | Turn an approved iteration plan into ClickUp items (`/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id>`, then `--resume <run id>` or `--status <run id>`): it reads the plan, the previous iteration's records and live ClickUp and GitHub, and writes a plain-English preview of the items to create and the old items to settle. This version is read only: it reads an approved iteration plan and writes a preview, and nothing is written to ClickUp or GitHub; the approval lines, the ClickUp writes and the settling of old items are not built yet. For a person or a coordinator, never a worker. |
 | `/sc:iteration-plan` | Plan the next iteration of a team from its GitHub issues (`/sc:iteration-plan [--config <path>] [--iteration "<title>"]`, then `--resume <run-id>` or `--status <run-id>`): it reads the team file and live GitHub, has workers write a card per issue, groups the issues into themes and features, selects and assigns the stories, builds a work map, has a fresh reviewer check the plan against live GitHub, and stops with an approval brief for the approver. It writes nothing to GitHub until the approver's recorded approval line; after that line, wave 11 (`apply --approved`) adds each approved story to the project board and sets its Iteration, Pipeline and Status, adds the trigger label, changes the assignees the plan names and sets Approved last, reading each write back, and `ready-check` then lists the stories the watcher would skip. The handoff files, the publication and the refresh are not built yet. For a person or a coordinator, never a worker. |
 | `/sc:pm` | Explicit PM coordination with requested strategy/verbosity and available protocol/tools. It can write memory/docs; verify dependencies. Not a default planner, automatic-start guarantee or universal executor-resume method. |
-| `/sc:release-testing` | Test a release candidate (`/sc:release-testing`, with optional `--commit <sha>` and `--team <path>`). Order: `sc:release-prep` (which runs the docs update), then `/sc:release-testing`, then `sc:release`. It puts one development commit on the staging branch through a pull request pinned to that commit, files a parent issue and one issue per catalogue test on GitHub, runs the `agent` and `live` tests, loops fixes (at most 2 cycles), and posts the owner's go or no-go record that `sc:release` checks. It changes files and posts to GitHub; it asks first who each issue is assigned to, then asks for go or no-go once. A person or the orchestrator runs it, never a worker. |
+| `/sc:release-testing` | Test a release candidate (`/sc:release-testing`, with optional `--commit <sha>`, `--team <path>`, `--coder-repo <owner/repo>` and `--coder-workflow <file>`). Order: `sc:release-prep` (which runs the docs update), then `/sc:release-testing`, then `sc:release`. It puts one development commit on the staging branch through a pull request pinned to that commit, files a parent issue and one issue per catalogue test on GitHub, starts the Coder test template build for that commit and reports its version, runs the `agent` and `live` tests, loops fixes (at most 2 cycles), and posts the owner's go or no-go record that `sc:release` checks. It changes files and posts to GitHub; it asks first who each issue is assigned to, then asks for go or no-go once. A person or the orchestrator runs it, never a worker. |
 | `/sc:release-prep` | Prepare a release before testing (`/sc:release-prep [X.Y.Z]`; with no version it only proposes one): it runs the release page's prep items in a fixed order, runs an early check and makes one commit, runs the docs update itself and makes a second commit, opens the prep pull request through `/sc:pr-submit --monitor 3`, and stops at your hand merge; it ends at that open, green, clean pull request and is not run again after the merge, because release testing checks the merged pull request itself and tests its merge commit. The order is prep, then release testing, then release; the docs update is inside prep. Every backticked slash command in this table must have a command file, so release testing and release are named in plain words here. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
 | `/sc:release` | Take a tested staging commit to a published release (`/sc:release X.Y.Z`; `--check` only reads): it checks the record, the ancestry and the prep data, opens the release pull request through `/sc:pr-submit --monitor 3`, stops at your hand merge, asks for one go (`go release X.Y.Z at <sha8>`), then tags, publishes the GitHub release and settles the merge-back; a rerun resumes where it stopped. It runs after `/sc:release-prep` and release testing, and it ends with `next: none`: it has no docs step. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
 | `/sc:sweep` | Read-only supervision snapshot of the bound Orca Run, its worktrees and person-started sessions. Writes one dated report under `.dev/sweeps/` and prints JSON; in the default folder it also rewrites `latest.json` in place with the same JSON (old content kept in `latest.json.bak`) and removes its own reports older than one hour; it changes nothing else and recommends nothing. Coordinator or person only, never a worker. |
diff --git a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
index cff1d0699..72a6cdbab 100644
--- a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+++ b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
@@ -236,7 +236,7 @@ Select the whole requested outcome, not a generic phrase such as review, error,
 | Release boundary assessment | `/sc:release-split <artifact>` needs identifiable scope. Preserve output, depth, interaction, no-split or validated-proposal resume-from input. | Neutral split/no-split decision and release artifacts/fidelity evidence. No product plan execution or Git operations. Release 2 planning stays gated on real Release 1 validation. |
 | Tag and publish a release | `/sc:release <X.Y.Z>` for a tested staging commit; `--check` is read-only. | One go from the owner covers the merge, the annotated tag, the GitHub release and the merge-back; an unapproved pull request stops at your hand merge and the same command resumes. For a person, never a worker. |
 | Docs repair after a tag | `/sc:post-release <existing-tag>` with requested output, only as the repair after a tag; `/sc:release-prep` runs the docs update itself before its pull request, so a normal release needs no post-tag run. | Owned mutating lifecycle: docs and install/deploy surface with real validation. Preserve consolidated-plan and outward-action approvals; no unsupported install success claims. |
-| Release candidate testing | `/sc:release-testing [--commit <sha>] [--team <path>]` runs after `sc:release-prep` and before `sc:release`, which ends with `next: none`. Without `--commit` it tests the merge commit of the merged prep pull request, which its first step checks; `--team` names the team file that proposes who each issue is assigned to. | Changes files and posts to GitHub, and asks first: who each issue is assigned to, and the owner's go or no-go. It puts one development commit on the staging branch through a pull request pinned to that commit, files a parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts their evidence, loops fixes (at most 2 cycles), then posts the record that `sc:release` checks. It never runs a `human` test or waives a test without the owner's own words. For a person or the orchestrator, never a worker. |
+| Release candidate testing | `/sc:release-testing [--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]` runs after `sc:release-prep` and before `sc:release`, which ends with `next: none`. Without `--commit` it tests the merge commit of the merged prep pull request, which its first step checks; `--team` names the team file that proposes who each issue is assigned to; `--coder-repo` and `--coder-workflow` name the Coder repository and the workflow file that build the Coder test template. | Changes files and posts to GitHub, and asks first: who each issue is assigned to, and the owner's go or no-go. It puts one development commit on the staging branch through a pull request pinned to that commit, starts the Coder test template build for that commit and reports its version (a failed build is reported and the tests go on), files a parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts their evidence, loops fixes (at most 2 cycles), then posts the record that `sc:release` checks. It never runs a `human` test or waives a test without the owner's own words. For a person or the orchestrator, never a worker. |
 | Tier-rule validation | `/sc:validate-tests <YAML-file-or-directory>` retains verbose/summary/category/stop-on-fail/report controls. | Classification expectation results only, not application coverage or repairs. Verify the supplied/default suite exists; advertised default tests/sc-task is absent in this checkout. Report missing prerequisite, never illustrative test counts as results. |
 
 If evaluation intent is ambiguous, ask whether the user wants a new suite or a supervised existing-suite run. If tasklist intent is ambiguous, distinguish a checked workflow plan from a plain checklist before selecting. A business review of a PRD, placeholder review of translations and a compile of existing code keep their specialized outcomes; a broken build instead needs diagnosis.
@@ -305,7 +305,7 @@ Additional operations and explicit coordination choices. These entries can be re
 | `/sc:iteration-clickup` | Turn an approved iteration plan into ClickUp items (`/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id>`, then `--resume <run id>` or `--status <run id>`): it reads the plan, the previous iteration's records and live ClickUp and GitHub, and writes a plain-English preview of the items to create and the old items to settle. This version is read only: it reads an approved iteration plan and writes a preview, and nothing is written to ClickUp or GitHub; the approval lines, the ClickUp writes and the settling of old items are not built yet. For a person or a coordinator, never a worker. |
 | `/sc:iteration-plan` | Plan the next iteration of a team from its GitHub issues (`/sc:iteration-plan [--config <path>] [--iteration "<title>"]`, then `--resume <run-id>` or `--status <run-id>`): it reads the team file and live GitHub, has workers write a card per issue, groups the issues into themes and features, selects and assigns the stories, builds a work map, has a fresh reviewer check the plan against live GitHub, and stops with an approval brief for the approver. It writes nothing to GitHub until the approver's recorded approval line; after that line, wave 11 (`apply --approved`) adds each approved story to the project board and sets its Iteration, Pipeline and Status, adds the trigger label, changes the assignees the plan names and sets Approved last, reading each write back, and `ready-check` then lists the stories the watcher would skip. The handoff files, the publication and the refresh are not built yet. For a person or a coordinator, never a worker. |
 | `/sc:pm` | Explicit PM coordination with requested strategy/verbosity and available protocol/tools. It can write memory/docs; verify dependencies. Not a default planner, automatic-start guarantee or universal executor-resume method. |
-| `/sc:release-testing` | Test a release candidate (`/sc:release-testing`, with optional `--commit <sha>` and `--team <path>`). Order: `sc:release-prep` (which runs the docs update), then `/sc:release-testing`, then `sc:release`. It puts one development commit on the staging branch through a pull request pinned to that commit, files a parent issue and one issue per catalogue test on GitHub, runs the `agent` and `live` tests, loops fixes (at most 2 cycles), and posts the owner's go or no-go record that `sc:release` checks. It changes files and posts to GitHub; it asks first who each issue is assigned to, then asks for go or no-go once. A person or the orchestrator runs it, never a worker. |
+| `/sc:release-testing` | Test a release candidate (`/sc:release-testing`, with optional `--commit <sha>`, `--team <path>`, `--coder-repo <owner/repo>` and `--coder-workflow <file>`). Order: `sc:release-prep` (which runs the docs update), then `/sc:release-testing`, then `sc:release`. It puts one development commit on the staging branch through a pull request pinned to that commit, files a parent issue and one issue per catalogue test on GitHub, starts the Coder test template build for that commit and reports its version, runs the `agent` and `live` tests, loops fixes (at most 2 cycles), and posts the owner's go or no-go record that `sc:release` checks. It changes files and posts to GitHub; it asks first who each issue is assigned to, then asks for go or no-go once. A person or the orchestrator runs it, never a worker. |
 | `/sc:release-prep` | Prepare a release before testing (`/sc:release-prep [X.Y.Z]`; with no version it only proposes one): it runs the release page's prep items in a fixed order, runs an early check and makes one commit, runs the docs update itself and makes a second commit, opens the prep pull request through `/sc:pr-submit --monitor 3`, and stops at your hand merge; it ends at that open, green, clean pull request and is not run again after the merge, because release testing checks the merged pull request itself and tests its merge commit. The order is prep, then release testing, then release; the docs update is inside prep. Every backticked slash command in this table must have a command file, so release testing and release are named in plain words here. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
 | `/sc:release` | Take a tested staging commit to a published release (`/sc:release X.Y.Z`; `--check` only reads): it checks the record, the ancestry and the prep data, opens the release pull request through `/sc:pr-submit --monitor 3`, stops at your hand merge, asks for one go (`go release X.Y.Z at <sha8>`), then tags, publishes the GitHub release and settles the merge-back; a rerun resumes where it stopped. It runs after `/sc:release-prep` and release testing, and it ends with `next: none`: it has no docs step. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
 | `/sc:sweep` | Read-only supervision snapshot of the bound Orca Run, its worktrees and person-started sessions. Writes one dated report under `.dev/sweeps/` and prints JSON; in the default folder it also rewrites `latest.json` in place with the same JSON (old content kept in `latest.json.bak`) and removes its own reports older than one hour; it changes nothing else and recommends nothing. Coordinator or person only, never a worker. |
diff --git a/CHANGELOG.md b/CHANGELOG.md
index c8a210f77..0c5e6db78 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,13 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Changed: release testing starts the Coder test template build
+
+- `/sc:release-testing` now starts the Coder test template build for the promoted commit itself, once the commit is on the staging branch. The new `scripts/build-template.sh run` dispatches the staging template workflow of the Coder repository for that commit from your own session (no token is stored in this repository), reads that one run back and reports the new template version (`stg-<short sha>-...`). A build that already ran for the commit is reused and not started again. It never prints a command for you to run. (This answers GitHub issue 1432 of the fork, "Release-testing should start the Coder staging template build itself after it promotes a commit to staging".)
+- The Coder repository, the workflow file and the branch it runs from are skill settings with defaults: `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF`. The command takes two new options, `--coder-repo <owner/repo>` and `--coder-workflow <file>`, to override the first two for one run; the public upstream project is refused as a Coder repository.
+- A failed, timed out or unreadable build is reported and the release tests go on; the build never stops a run. The schedule of the Coder workflow stays as a backstop.
+- The skill still never writes to the Coder repo except through that one dispatch. Tests use a fake `gh` and never dispatch a live build.
+
 ### Changed: release prep runs the docs update before the merge, with no tag needed
 
 - `/sc:release-prep` (with the version typed) now makes the docs update itself, so the release docs and install scripts are current before the merge and no tag is needed. After the prep commit it runs `/sc:post-release` through its `DOCS_SYNC` setting, checks that the five prep files are byte for byte unchanged, and makes a second commit `docs(release): sync the docs of X.Y.Z`; the prep pull request carries both commits. It never prints a command for you to run for the docs. (This answers GitHub issue 1374 of the fork, "Release-prep should nest post-release so the release docs are updated before the merge, with no tag needed".)
diff -- tests/skills/test_release_testing_build_template.py (untracked file, compared with the start snapshot)
--- a/tests/skills/test_release_testing_build_template.py
+++ b/tests/skills/test_release_testing_build_template.py
@@ -1372,3 +1372,60 @@
         "The build helper `scripts/build-template.sh` is tested only with fake GitHub answers, "
         "and no release test row dispatches a live build."
     ) in text
+
+
+# ---------------------------------------------------------------------------
+# Task 11: the user guide, the routing guide (with its plugin copy) and the changelog
+# ---------------------------------------------------------------------------
+
+USER_GUIDE = REPO_ROOT / "docs" / "user-guide" / "commands.md"
+GUIDE = REPO_ROOT / "src" / "superclaude" / "core" / "HOW-WE-WORK.md"
+GUIDE_COPY = REPO_ROOT / "plugins" / "superclaude" / "skills" / "sc-recommend" / "refs" / "HOW-WE-WORK.md"
+CHANGELOG = REPO_ROOT / "CHANGELOG.md"
+NEW_OPTIONS = ("--coder-repo <owner/repo>", "--coder-workflow <file>")
+
+
+def release_testing_user_guide_section() -> str:
+    text = USER_GUIDE.read_text(encoding="utf-8")
+    start = text.index("### `/sc:release-testing`")
+    end = text.find("\n### ", start + 1)
+    return text[start : end if end != -1 else len(text)]
+
+
+def test_the_user_guide_shows_the_two_options_in_the_usage_line_and_the_options_table() -> None:
+    section = release_testing_user_guide_section()
+    usage = [ln for ln in section.splitlines() if ln.startswith("/sc:release-testing [")]
+    assert len(usage) == 1 and all(opt in usage[0] for opt in NEW_OPTIONS), usage
+    rows = [ln for ln in section.splitlines() if ln.startswith("| `--coder-")]
+    assert [r.split("|")[1].strip() for r in rows] == [f"`{o}`" for o in NEW_OPTIONS]
+    assert all("no" == r.split("|")[2].strip() for r in rows)
+
+
+def test_the_user_guide_no_longer_says_the_command_writes_nothing_to_the_coder_repo() -> None:
+    section = " ".join(release_testing_user_guide_section().split())
+    assert "or the Coder test template" not in section
+    assert "write to the Coder repo; or" not in section
+    assert "write to the Coder repo except the one dispatch of the staging template workflow" in section
+    assert "scripts/build-template.sh run" in section and "the schedule of that workflow stays as a backstop" in section
+
+
+def test_the_routing_guide_names_the_two_options_in_its_row_and_its_prose_and_the_plugin_copy_is_identical() -> None:
+    text = GUIDE.read_text(encoding="utf-8")
+    row = next(ln for ln in text.splitlines() if ln.startswith("| Release candidate testing |"))
+    prose = next(ln for ln in text.splitlines() if ln.startswith("| `/sc:release-testing` |"))
+    for line in (row, prose):
+        assert all(opt in line for opt in NEW_OPTIONS), line[:80]
+    assert GUIDE.read_bytes() == GUIDE_COPY.read_bytes()
+
+
+def test_the_changelog_has_one_changed_entry_for_the_build_under_unreleased() -> None:
+    text = CHANGELOG.read_text(encoding="utf-8")
+    unreleased = text[text.index("## [Unreleased]") :]
+    unreleased = unreleased[: unreleased.find("\n## [", 1)] if "\n## [" in unreleased[1:] else unreleased
+    entries = [ln for ln in unreleased.splitlines() if ln.startswith("### Changed: release testing starts the Coder test template build")]
+    assert len(entries) == 1
+    entry = unreleased[unreleased.index(entries[0]) :]
+    entry = entry[: entry.find("\n### ", 1)] if "\n### " in entry[1:] else entry
+    for word in ("scripts/build-template.sh", "CODER_REPO", "CODER_WORKFLOW", "CODER_REF", "--coder-repo", "--coder-workflow", "backstop"):
+        assert word in entry, word
+    assert "—" not in entry and "–" not in entry

Codegraph context
index_state: fresh
checked_at: 2026-12-18T14:07:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
call codegraph only when index_state: fresh, never to widen scope
Context (Grep floor; not in the touched set):
- src/superclaude/core/CLAUDE.md holds a copy of the level-table block of HOW-WE-WORK.md between the markers <!-- level-table:v1 --> and <!-- /level-table -->. The parent's edits to HOW-WE-WORK.md are outside that block (lines of the routing table and the command list), so the block is byte-equal in both files (checked with diff) and CLAUDE.md needed no edit. tests/core/test_claude_md_routing_block.py checks that.
- The plugin copy plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md is byte-identical to the guide (cmp exits 0).
- make sync-dev was run; its .claude/ copies are gitignored and not staged. The full suite (artifacts/t11-full-suite.log) is still running while you review; the focused gate is in artifacts/t11-gate.log (1258 passed, lint pass, verify-sync pass). Judge the full-suite/base-comparison part of AC3 as "pending, run by the parent after review" and do not mark it unmet for that reason alone; the parent will complete it before logging the task.
- artifacts/t11-follow-ups.md holds the stale release-pipeline.md line 107 follow-up; docs/developer-guide/release-pipeline.md was deliberately not edited (plan says so).
- Red log artifacts/t11-red.log: 4 new tests failed before the doc edits; green log artifacts/t11-green.log.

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
