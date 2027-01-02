# Branch Roles and the Release Pipeline

This page is the model behind a release: the three branch roles, the three commands that carry a release from preparation to the tag (the docs update runs inside release prep), which script owns each decision, and where a change must be made in several places at once. It is for an engineer who maintains these parts. The operator steps are in [Release Procedure](release-procedure.md), and the rulesets and the staging run sheet are in [Branch Protection](branch-protection.md); this page does not repeat them.

Every line reference is to tag `v6.4.0` (commit `f06c16c61`). Anything this page could not read from the tag is marked `[UNVERIFIED]`. The parts that add the docs update to release prep are newer than that tag and carry no line references.

## Status at the tag: built and not built

| Part | State at `v6.4.0` | Evidence |
|---|---|---|
| Roles file and its reader | Built | `.github/branch-roles.conf:5-8`; `src/superclaude/cli/branch_roles.py:32-58` |
| Staging ruleset file | Built as a file only; not applied until an admin creates the branch | `.github/rulesets/protect-staging.json:1-23`; `docs/developer-guide/branch-protection.md:15` |
| Staging parity script (21 items) | Built | `scripts/staging_parity.py:658-680` |
| `/sc:release-prep`, `/sc:release-testing`, `/sc:release` | Built: command files, three skills, scripts | `src/superclaude/commands/release-prep.md`, `release-testing.md`, `release.md`; `src/superclaude/skills/sc-release-prep-protocol/`, `sc-release-testing-protocol/`, `sc-release-protocol/` |
| `--frozen-head` for pr-submit | Built | `src/superclaude/pr_submit/fsm.py:46-62,161-163,1023-1027`; see [pr-submit Merge Guard](pr-submit-merge-guard.md) |
| The `staging` branch itself | Does not exist on `origin` | `git ls-remote --heads origin staging` printed nothing when this page was written (2026-12-15) |
| `v6.4.0` cut through this pipeline | No. The tag was not made by `release.sh tag`; it sits on a merge of `integration` into `master` | The tag message has no `(parent issue #<n>)` suffix, which `release.sh` always writes (`release.sh:640`); the tagged commit `f06c16c61` is the merge of PR 1396 "from IronbellyOrg/integration" |

So the pipeline is code and documents at the tag, and its first real run is still ahead. Treat any behaviour in the sections below that needs a live staging branch as untested on this repository.

## The three roles

`.github/branch-roles.conf` is the one place the three branch names are typed:

| Role | Value | Meaning |
|---|---|---|
| `development` | `integration` | where ordinary pull requests land |
| `staging` | `staging` | the release candidate, the head of the release pull request |
| `release` | `master` | what is tagged |

(`.github/branch-roles.conf:5-8`.) The remote is not a role: `origin` is a typed word and must be the fork (`.github/branch-roles.conf:2`; `release.sh:116-135`).

### Who reads the file

| Reader | How | Evidence |
|---|---|---|
| Python scripts | `roles(root, *required)` reads the file at call time, with no cache and no environment override; a missing file, section or key raises `ValueError`; every value must be a plain branch name | `src/superclaude/cli/branch_roles.py:1-4,32-58` |
| `scripts/apply_org_rulesets.py` | `fixed_branches()` returns the development, staging and release values in write order | `scripts/apply_org_rulesets.py:41-49` |
| `scripts/staging_parity.py` | requires all three roles | `scripts/staging_parity.py:691` |
| `scripts/release_prep.py` | has its own copy of the name rules because it runs with no project environment; `tests/release_prep/test_parity.py` keeps the two copies equal | `scripts/release_prep.py:59-63,153`; `tests/release_prep/test_parity.py:10` |
| Shell scripts and skills | `git config -f .github/branch-roles.conf --get roles.<role>` | `release.sh:137-146`; `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:39` |

Skills call the roles file "the identity file" in some places (`sc-release-testing-protocol/SKILL.md:39`, `promote.sh:6-9`). It is the same file.

### Who does not read the file

Some places cannot read it, so they hold literal branch names. A test keeps each literal list in step with the roles file; none of them is generated:

| Literal list | Where | Kept in step by |
|---|---|---|
| The safety lists (lines tagged `# identity-floor`) | `src/superclaude/hooks/scripts/launch-level-guard.sh:1058`; `launch-level-pre-push.sh:19`; `src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py:36`; `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1508`; `src/superclaude/skills/sc-git-protocol/refs/safety.md:7` | `tests/identity/test_github_files_and_floors.py:22-29,74-83` (every tagged line must hold every role value) |
| `branches:` of three workflows | `.github/workflows/test.yml`, `boundary-guard.yml`, `contract3-generator-constraint-lint.yml` | `tests/identity/test_github_files_and_floors.py:30-34,58-66`; `.github/workflows/README.md:5` |
| One ruleset file per role value | `.github/rulesets/protect-<value>.json` | `tests/identity/test_github_files_and_floors.py:47-55` (the file must equal `render_branch(<value>)`) |
| The issue watcher's approvers branch | `APPROVERS_BRANCH = "integration"` at `src/superclaude/cli/issue_watch/defaults.py:28` | `tests/identity/test_github_files_and_floors.py:86-90` (must equal the development value) |

The hooks never read the file (comment at `tests/identity/test_github_files_and_floors.py:23`). A rename therefore needs a hook version bump: the launch-level guard is at version 12 (`launch-level-guard.sh:10`; version 12 adds the refusals of issue 2069, version 11 applies the subcommand tables behind a listed wrapper option that takes a value, version 10 refuses a command it cannot check in time, version 9 limits the login commands to the status check and version 8 narrows two text gaps of the guard, both issue 1775; version 7 made both guards see the program name `orca-ide`, issue 1853) and the pre-push hook at version 6 (`launch-level-pre-push.sh:2`). The rename recipe is in [Branch Protection](branch-protection.md#rename-a-branch-role).

### The staging ruleset

`protect-staging.json` has three rules on `refs/heads/staging`: `deletion`, `non_fast_forward` and `pull_request` with one approving review, code-owner review and stale-review dismissal on push (`.github/rulesets/protect-staging.json:6,10-21`). One bypass actor, repository role 5 in `pull_request` mode (line 8). The ref name inside the file is the literal `refs/heads/staging`; a renamed staging value needs a new file made from `render_branch` (`scripts/apply_org_rulesets.py:79-87`), which `apply_org_rulesets.py` never applies over an existing ruleset (`scripts/apply_org_rulesets.py:3-6`).

### The parity script

`scripts/staging_parity.py` compares the staging branch with the development and release branches, one item at a time. It is read-only: `gh_read` accepts only a plain `repos/...` or `orgs/...` path and refuses anything with a method, field or input flag (`scripts/staging_parity.py:1-15,65-76`). It has 21 items (`scripts/staging_parity.py:658-680`), and its last line is `PARITY_OK items=21` (exit 0) only when every item is `PASS`, else `PARITY_FAIL fail=<a> needs_admin=<b> needs_pr=<c>` (exit 1) (lines 709-716). An item that raises is a `FAIL`, never a pass (lines 704-705). With no staging branch the branch-exists item has nothing to find, so the script cannot print `PARITY_OK` today. The owner run sheet that uses it is [Set up the staging branch](branch-protection.md#set-up-the-staging-branch).

## The pipeline

```text
/sc:release-prep X.Y.Z
   release data on the development branch (version, changelog, notes, retire data)  -> commit 1
   docs update, run by release prep before its pull request (user docs, technical docs,
   install and deploy scripts); the five prep files stay byte for byte unchanged      -> commit 2
   one prep PR with both commits, merged by a person   -> next: /sc:release-testing --commit <sha>
/sc:release-testing [--commit <sha>]
   promote one development commit to staging (pinned PR, merge commit)
   file one parent issue and one issue per catalogue row, run, record, fix loop
   a fix edits the doc it affects in its own pull request
   owner says go or no-go, with the drift list (files changed since the docs update);
   the record is posted                                -> next: /sc:release X.Y.Z
/sc:release X.Y.Z
   release PR staging -> release (frozen head), pinned merge, annotated tag,
   GitHub release, merge-back PR release -> development, evidence on the parent issue
   no docs step                                         -> next: none
```

`/sc:post-release vX.Y.Z` is a separate protocol and has no place in the chain above: it stays only as the repair after a tag, for a release prepped without the docs update or for docs that drifted.

`/sc:release-prep`, `/sc:release-testing` and `/sc:release` are for a person (release testing also takes an orchestrator relaying the person's go), never a worker (`release-prep.md:16`, `release-testing.md:21`, `release.md:20`). Release prep ends at its open pull request and prints no command; release testing ends by printing the command that comes next (`sc-release-testing-protocol/SKILL.md`, the `RECORD ok` row); `/sc:release` ends with `next: none`.

### Stage 1: `/sc:release-prep`

`scripts/release_prep.py` is the only reader of prep state. It has two subcommands, `propose [X.Y.Z] [--pr N]` and `check X.Y.Z [--base REF [--docs] | --pr N]`, and prints one last line `RELEASE_PREP <WORD> ... next: <text>` (`scripts/release_prep.py:11-19,973-995`).

- Words: exit 0 for `PROPOSED`, `PREP_IN_PROGRESS`, `PREP_PR_OPEN`, `PREP_PR_MERGED`, `CHECKED_OK`, `PREP_MERGED`; exit 1 for `REFUSED` and `CHECK_FAILED`; exit 2 for a usage error (`release_prep.py:17-19,32-39`).
- Read-only by construction: `_allowed` lets through only a fixed set of git verbs, `gh pr list` and `gh pr view` with `--repo`, and the retire-data generator with `--check` (`release_prep.py:40-57,113-133`). The one write is `git fetch origin`. A test scans the source for write verbs (`tests/release_prep/test_script_rules.py:160-220`).
- Nine legs in `check`, in this order: `version_format`, `version_files`, `unreleased_empty`, `section_ok`, `entries_kept`, `tag_absent`, `source_tags`, `notes`, `scope` (`release_prep.py:824-834`). `scope` allows only the prep paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `src/superclaude/cli/install_retired_data.py` and the notes page of that version, plus task files under `.dev/tasks/` (`release_prep.py:69-74,805-821`). With `--docs` it reads the staged docs paths instead and fails a staged prep path or a path in a protected folder; after the merge it also accepts the paths a commit of the pull request changed (the docs commit or a review fix), except in a protected folder.
- With `--pr N` the legs read the merge commit of the merged prep PR, and a prep PR merged by squash or rebase is refused because it has one parent (`release_prep.py:837-883`). `check X.Y.Z --pr N` is run by release testing, as step 0 of its Wave 1 (after `propose X.Y.Z` printed `PREP_PR_MERGED` with `pr=N`), never by release prep: prep ends at its open pull request and is not run again after the merge. A pass prints `PREP_MERGED` with `commit=<sha>`, the commit to test, and prints no command.
- The prep PR goes through `/sc:pr-submit --monitor 3` and never with a frozen head, because review fixes are wanted on it (`sc-release-prep-protocol/SKILL.md:16`). The skill edits five paths, runs the docs update and stops at the person's merge (lines 15, 28).
- The docs update is the skill's own step, run through its `DOCS_SYNC` setting after the prep commit. The skill reads back only `status` and `report_path`, checks that the five prep files are byte for byte unchanged, stages what the update wrote, runs `check X.Y.Z --base origin/<development> --docs` and makes the second commit `docs(release): sync the docs of X.Y.Z`. A failure is a named stop (`E-SYNC`, `E-PROTECT` or `E-DOCS-COMMIT`) and nothing is pushed. The script prints the `protect:` line the update must leave alone, and says `state=committed` before the docs commit and `state=synced` after it.

Defect at the tag: `release-prep.md:14` says "eight named legs"; the script has nine (`release_prep.py:4,824-834`). Recorded, not edited here.

### Stage 2: `/sc:release-testing`

Its first step (Wave 1, step 0) is the check of the merged prep pull request: it runs the read-only `release_prep.py propose X.Y.Z` and `check X.Y.Z --pr <n>` itself, and the merge commit that `PREP_MERGED` prints is the commit to test. Release prep is not run again after the merge.

Three scripts under `src/superclaude/skills/sc-release-testing-protocol/scripts/`. All three take the three role values as arguments and read no roles file (`promote.sh:6-9`, `file-tests.sh:10-13`, `record.sh:13-17`); SKILL.md Wave 0 reads the file once and passes the values (`SKILL.md:39`).

| Script | Subcommands | What it owns |
|---|---|---|
| `promote.sh` | `check`, `run`, `merge` | Puts one development commit `X` on staging. `check` is read-only and refuses with one of six tokens in order: `no_staging`, `not_on_development`, `already_on_staging`, `version_not_ready`, `staging_differs`, `release_not_contained` (`promote.sh:29-31`). `run` makes a bookmark branch `promote-<sha7>`, a temporary checkout, and one `gh pr merge --merge --match-head-commit`; it never approves and has no bypass (`promote.sh:33-42`). `merge --pr <n>` merges a fix PR into staging the same way (lines 11-19) |
| `file-tests.sh` | `propose`, `open`, `rows` | `open` creates the one lock: a parent issue `[RELEASE TEST] candidate <sha7>` of type Task (`file-tests.sh:32-49`). `rows` files one sub-issue of type Test per catalogue row, at most 49 rows, found again by a marker comment so a rerun creates no duplicate (lines 77-103) |
| `record.sh` | `result`, `build`, `post`, `check` | `result` posts one evidence comment after form, safety-floor, secret, stale-head and pass-cap checks (`record.sh:19-56`). `build` reads all evidence and computes the verdict; it writes nothing on GitHub (lines 70-76). `post --decision GO\|NO-GO` posts the Release Candidate Record (lines 126-150). `check` is the one read `/sc:release` makes (lines 152-169) |

Points a maintainer must know:

- The open candidate parent issue is the only lock and the only state (`release-testing.md:21`; `file-tests.sh:32`). Two open parents for one login is `candidate_open` and stops the run (lines 38-45).
- A script decides the verdict, not the session. The verdict is `PASS` only when no row is `FAIL` and no row is `MISSING` (`record.sh:92-93`). Build exits 0 for PASS, 10 for FAIL, 11 for ESCALATE (line 113). `post` refuses GO over a verdict that is not PASS (lines 127-128), and the skill never types the verdict (`release-testing.md:69`).
- The fix loop is capped. `build` prints `passes=<n> of 3 fix_cycles=<n> of 2` (`record.sh:97`); a fourth head is refused with `pass_cap` (lines 48-53); the skill says at most 2 fix cycles, never a fourth pass (`sc-release-testing-protocol/SKILL.md:46`).
- A waiver needs the owner's quoted words and never covers a safety row (`record.sh:87-91`; `SKILL.md:101`).
- `check` prints exactly one line: `RECORD ok commit=<sha> version=X.Y.Z parent=<n>` (exit 0) or `RECORD refuse why=<none|head_moved|not_go|unreadable>` (exit 1). It reads only the newest record comment of the parent's author, refuses an edited comment, and requires the live staging head to equal the recorded commit (`record.sh:152-169`). Every new push to staging therefore voids the go.
- The catalogue has 31 rows: G01 to G18, C1, B1, U1 to U3, A1 to A6, P1, R1 (`SKILL.md:19`). The design document is `docs/designs/sc-release-testing.md`; it has no status line, and its section 10 (line 343) still describes the post-release split as future work, although `sc-post-release-protocol` now has three workstreams (`docs/designs/sc-release-testing.md:343-350`).
- Every pull request this stage opens goes through `/sc:pr-submit --monitor 3`; the promotion PR adds `--frozen-head` because its head must stay exactly `X` (`SKILL.md:32`).
- Before the go question the skill runs the read-only drift list through its `DOCS_DRIFT` setting and shows the files changed since the docs update. It is a prompt for the owner, not a gate, and it never changes the verdict. A fix agent edits the doc a fix affects inside the fix pull request (`refs/fix.md`); nothing checks that it did.

### Stage 3: `/sc:release`

`release.sh <state|open|before|merge|tag|wait|publish|back|close> <X.Y.Z> [--kind release|back] [--pr <n>]` (the header of `release.sh`). It writes no file in the checkout and its writer functions are `do_merge`, `do_tag`, `do_release`, `do_comment` and `do_close`. `open` also adds and removes its own temporary worktree (lines 16-18, 471-474).

- State is read from git and GitHub, never from a file. The words are `DONE`, `TAGGED`, `PR_OPEN`, `MERGED`, `NO_PR`, tried in that order (`release.sh:224-287`). A stray tag on a commit that is not a two-parent merge gives `NO_PR`, so the `before` legs can see it (lines 258-263).
- Output is one line per check, `CHECK <name> pass|fail|stop code=<CODE> key=value`. A stop exits 1; an already-done act prints `CHECK already_final pass` and exits 0 (lines 3-9). There are nine check names and eight stop codes: `ORIGIN`, `RECORD`, `NOT_ANCESTOR`, `PREP`, `REVIEW`, `CHECKS`, `PR_SELECT`, `MERGE_SHAPE` (lines 52-65).
- `before` re-reads, at the record commit, the prep facts a late change could break: the tag is absent, `[Unreleased]` is empty, `SOURCE_TAGS` holds the newest tag, and the notes page has no template token (`release.sh:414-443`). It repeats part of `release_prep.py check`; `tests/release_prep/test_parity.py` runs both copies on the same fixtures (`test_parity.py:3-14`).
- The record is read only through `record.sh check`, installed copy first and project copy second (`release.sh:152-196`). `release.sh` never reads the record comment itself.
- `merge` requires exactly one open, non-draft, same-repository PR from staging to release whose head equals the record commit, an `APPROVED` review and green checks, then runs the one pinned merge (`release.sh:588-632`; `do_merge` at 581-584). Without approval it stops with `REVIEW`; the skill then waits in the background (`release.sh wait`) for an approval or for the owner's merge by hand in GitHub with the Merge commit button, and reruns `merge` or `state` itself.
- `shape` is the merge-shape rule: the merge commit has exactly two parents, its second parent is the tested commit, its first parent is an ancestor of it, the two trees are equal, and it is reachable from the release tip (`release.sh:198-216`). A squash or rebase merge has no second parent and fails.
- `do_tag` creates an annotated tag on the merge commit, compares, pushes, then proves the peel of the remote tag; it never deletes or moves a tag and never retries a refused push (`release.sh:634-650`).
- There is no go: the skill asks nothing and waits in the background (`release.sh wait`) where a pull request needs an approval or the owner's merge. After the tag, `publish` makes the GitHub release, `back` merges the approved merge-back, and `close` posts the evidence on the parent issue and closes the issues; each is safe to rerun.
- The release PR and the merge-back PR are opened through `/sc:pr-submit --monitor 3 --frozen-head` (`release.sh:537`).

## Where a change must be made together

| If you change | You must also change | Pinned by |
|---|---|---|
| A role value | `.github/rulesets/protect-<value>.json`, the three workflow lists, every `identity-floor` line, both hook version stamps, the pre-push hook sha256 pin | `tests/identity/`, `tests/cli/test_install_hooks.py` (see `branch-protection.md:75`) |
| The prep paths or the notes-token rule | `release_prep.py`, `release.sh` `before`, the prep skill's stage line | `tests/release_prep/test_parity.py:3-14` |
| The folders the docs update must leave alone, or the title of the docs commit | `PROTECTED_DIRS` and `DOCS_TITLE_PREFIX` in `release_prep.py` (the skill reads the folders from the script's `protect:` line and types no list), the prep skill's docs commit line | `tests/release_prep/test_docs_sync.py`, `tests/skills/test_release_prep_runs_post_release.py` |
| The release record template (`templates/record.md`) | `record.sh` `check` (it demands the exact template, keys and order) | `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_templates.py` (both name the record template; what each asserts was not read, `[UNVERIFIED]`) |
| The number of staging parity items | the count printed in `branch-protection.md` (`PARITY_OK items=21`) | `tests/identity/test_staging_parity.py:45-46` asserts 21 items and the last line |
| The text of `docs/developer-guide/release-procedure.md` | the commands the skills run | `tests/docs/test_release_procedure.py` (what it asserts was not read, `[UNVERIFIED]`) |

## Known gaps at the tag

- The staging branch is not on `origin`, so stages 2 and 3 have not run against it. The run sheet that creates it is unexecuted (`branch-protection.md:84-100`).
- `release-prep.md:14` says eight legs; the script has nine.
- `CLAUDE.md` (lines 128 and 135) still describes a two-branch flow. Whether to change it before the staging branch exists is an owner decision (`docs/developer-guide/documentation-index.md` line 50 already names the three roles and says the staging branch is not on origin).
