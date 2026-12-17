# Rehearsal of /sc:release-testing on a scratch repository

This is a runbook for a person. It is not a step file of the release test and no row of the catalogue runs it.

**It creates things on GitHub.** It creates a branch and a ruleset on the real repository (`IronbellyOrg/IronClaude`), creates a whole scratch repository, opens a pull request, files about 50 issues, and posts a comment on issue 1267. Only a person runs it, in their own shell and their own Claude Code session. No agent, test or script of the skill runs any command in this file: the skill is forbidden to change GitHub settings, and creating a branch or a ruleset is exactly that.

## Why it has to run

Issue 1267 (the issue that asks for `/sc:release-testing`, its skill and its tests) has one acceptance item that never ran: one real run on a scratch repository, with real timings, that shows `gh issue create --parent` links the issue. Until this runbook has run, the unit is proven only against fakes: the tests feed the scripts fake `gh` and `git` answers, so nothing has shown that real GitHub behaves the same way.

The design (`docs/designs/sc-release-testing.md`, section 17, "Not checked (UNVERIFIED)") names three facts only a rehearsal can show:

1. That `gh issue create --type Test --parent <P>` links the issue end to end (only the help text of gh 2.103.0 was read).
2. That a claimed worker can run a row.
3. That `/sc:issue --claim` can start from staging.

The same section lists two more: that the staging ruleset lets the script create and delete a `promote-*` branch, and that `reviewDecision` reads `APPROVED` once the code-owner review is met. This runbook shows those too, and it shows whether `--worktree` reaches pr-submit (finding R-19 of the review of issue 1384).

## Prerequisites

### On the real repository (the owner does these, once)

- The `staging` branch is pushed to `IronbellyOrg/IronClaude`. Today `git ls-remote --heads origin staging` prints nothing, so the first real run stops with `no_staging`.
- The ruleset file `.github/rulesets/protect-staging.json` is applied. Today `gh api repos/IronbellyOrg/IronClaude/rulesets` lists only `protect-integration`, `protect-master` and `protect-release-tags`. The file holds the rules `deletion`, `non_fast_forward` and `pull_request` (one approving review, code-owner review required, stale reviews dismissed on push).

### For the scratch repository

- An organization that has the issue types `Task` and `Test` (the skill files the parent as `Task` and each row as `Test`). A personal account may not have issue types, so use an organization.
- The scratch repository has its own `staging` branch, its own `master` branch (the release role: `promote.sh` refuses `release_not_contained` when `origin/master` is missing or holds something the tested commit lacks), and a staging rule. The rule is what makes `promote.sh` stop at `WAITING needs_approval`: `wait_and_merge` in `promote.sh` merges only when the pull request's `reviewDecision` is `APPROVED`, and prints `WAITING needs_approval pr=<n>` and exits 1 otherwise. So the scratch repository needs a rule that requires a review: without one, an approval has no way to turn the decision into `APPROVED`.
- A second GitHub account (the approver) with write access to the scratch repository. A person cannot approve their own pull request, and the script never approves.
- The label `enhancement` in the scratch repository (GitHub creates it by default).
- The settings pass of `file-tests.sh` sets Complexity, Priority, Status and the Project Iteration on every issue, and a setting that fails prints `UNSET` and stops the run. So the organization needs the issue fields `Complexity` and `Priority`, and a Project linked to the scratch repository with a `Status` field and an `Iteration` field. If any is missing the run stops at the first `UNSET`: write that down as a finding, then add the missing piece and run again.
- Orca installed and running on the machine (`/sc:issue --claim` stops with `E-ORCA-REQUIRED` without it), `gh` signed in as the person, and `jq`.
- The Python package `superclaude` installed on that machine must be current. Update it from your checkout before you start: `pipx install --force <real-checkout>`, then read the installed version with `pipx list --short`. An old package (6.1.0 in the first rehearsal) has no `worktree_same_repo`, the check in `src/superclaude/pr_submit/fsm.py` that tells whether a worktree belongs to the same repository, and `/sc:pr-submit --worktree` then stops with nothing created, not with `pr_head_mismatch` or `worktree_invalid`.
- The skill under test installed on that machine: `~/.claude/skills/sc-release-testing-protocol/SKILL.md` exists.

## Commands, in order

Every `gh` command names its repository. `<scratch-owner>/<scratch-repo>` is the scratch repository you choose; `<real-checkout>` is the folder of your checkout of `IronbellyOrg/IronClaude`; `<approver-login>` is the second account; `<project-number>` is the number of the Project linked to the scratch repository. A shell variable set in one command is empty in the next, so each block below sets what it uses, and a value that has to cross from one block to the next is written as an angle-bracket placeholder: copy the printed value into it.

### 1. Real repository: the staging branch and its rule (the owner)

These are the commands of `docs/developer-guide/branch-protection.md` ("R1 and R2, exact commands"). They write to the real repository.

```bash
cd <real-checkout>
git fetch origin
dev=$(git config -f .github/branch-roles.conf --get roles.development)
stg=$(git config -f .github/branch-roles.conf --get roles.staging)
sha=$(git rev-parse "origin/$dev"); echo "cut from: $sha"
gh api --method POST repos/IronbellyOrg/IronClaude/git/refs -f ref="refs/heads/$stg" -f sha="$sha"
gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input ".github/rulesets/protect-$stg.json"
gh api "repos/IronbellyOrg/IronClaude/rules/branches/$stg" --jq '.[].type'
```

Expected: the last command prints `deletion`, `non_fast_forward` and `pull_request`. Then run the parity script as the admin account, as that how-to says (`uv run python scripts/staging_parity.py --cut-from <the sha printed above>`).

### 2. Scratch repository: check the organization, then create it

```bash
gh api orgs/<scratch-owner>/issue-types --jq '.[].name'
gh api orgs/<scratch-owner>/issue-fields --jq '.[].name'
```

Expected: the first list holds `Task` and `Test`; the second holds `Complexity` and `Priority`. If not, stop and pick another organization.

```bash
gh repo create <scratch-owner>/<scratch-repo> --private --description "rehearsal of /sc:release-testing"
gh api --method PUT repos/<scratch-owner>/<scratch-repo>/collaborators/<approver-login> -f permission=push
gh label list --repo <scratch-owner>/<scratch-repo> --search enhancement
```

If the account has to accept an invitation, accept it before going on. Link a Project to the scratch repository by hand in the GitHub page of the organization (with the fields named above). If the ruleset call of block 4 fails because the plan of the account does not offer rulesets on a private repository, make the scratch repository public or use a plan that has them.

### 3. Scratch repository: the first commit on `integration`

The seed is a small stub on purpose, enough for the promotion path and not a product (the next paragraph says what that leaves unproven). It holds the version files the promotion check reads (`pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md` with an empty `## [Unreleased]`), the roles file, the step files the rows read, a CODEOWNERS file, and a workflow named `Tests` (the script waits for a check run of that workflow on the pull request).

Because the seed is a stub, it can prove only two rows of the catalogue (`src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`): `C1` (the workflow named `Tests` runs and passes) and `R1` (the review of the promotion pull request). It cannot prove any other row: the group rows `G01` to `G18` and their Tier C rows `G01C` to `G15C` and `G17C` (`G16` and `G18` have no Tier C step), `B1` (the seed has no docs/releases/v0.0.1.md and no installable product), `U1` to `U3`, `A1` to `A6` and `P1`. The seed holds no product code, no `tests/` folder, no `plugins/` folder and no `docs/testing/v5.0.0` guides, so those rows end `FAIL`, `SKIP` or `MISSING`, the record verdict is `FAIL` and the decision is `NO-GO`. The rehearsal proves the promotion path, the filing of the rows and the record script, not the product.

```bash
SEED=$(mktemp -d /tmp/rt-rehearsal.XXXXXX)
cd "$SEED"
git init -b integration
mkdir -p .github/workflows src/superclaude docs/testing
cp <real-checkout>/.github/branch-roles.conf .github/branch-roles.conf
cp -R <real-checkout>/docs/testing/release docs/testing/release
printf '[project]\nname = "scratch"\nversion = "0.0.1"\n' > pyproject.toml
printf '__version__ = "0.0.1"\n' > src/superclaude/__init__.py
printf '# Changelog\n\n## [Unreleased]\n\n## [0.0.1] - 2026-12-15\n\n- first version\n' > CHANGELOG.md
printf '* @<approver-login>\n' > .github/CODEOWNERS
cat > .github/workflows/tests.yml <<'EOF'
name: Tests
on:
  push:
    branches: [master, integration, staging]
  pull_request:
    branches: [master, integration, staging]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - run: echo scratch tests pass
EOF
git add -A
git commit -m "seed: first commit"
git remote add origin https://github.com/<scratch-owner>/<scratch-repo>.git
git push origin integration
echo "seed folder: $SEED"
```

### 4. Scratch repository: `staging`, `master` and the staging rule

```bash
cd <seed folder printed by block 3>
first=$(git rev-parse HEAD)
gh api --method POST repos/<scratch-owner>/<scratch-repo>/git/refs -f ref=refs/heads/staging -f sha="$first"
gh api --method POST repos/<scratch-owner>/<scratch-repo>/git/refs -f ref=refs/heads/master -f sha="$first"
gh api --method POST repos/<scratch-owner>/<scratch-repo>/rulesets --input <real-checkout>/.github/rulesets/protect-staging.json
gh api repos/<scratch-owner>/<scratch-repo>/rules/branches/staging --jq '.[].type'
```

Expected: the last command prints `deletion`, `non_fast_forward` and `pull_request`. The ruleset is the real file, so the rule is the one the real repository gets.

### 5. Scratch repository: the commit to promote

```bash
cd <seed folder printed by block 3>
printf 'rehearsal\n' > rehearsal-change.txt
git add rehearsal-change.txt
git commit -m "rehearsal: a commit that staging lacks"
git push origin integration
git rev-parse HEAD
```

The printed 40 characters are the commit `X`. Staging and `master` are still at the first commit, so `X` is a commit that staging lacks.

### 6. Clone the scratch repository and start the session

```bash
git clone https://github.com/<scratch-owner>/<scratch-repo>.git <scratch-clone>
cd <scratch-clone>
git remote get-url origin
ls ~/.claude/skills/sc-release-testing-protocol/SKILL.md
TZ=America/Chicago date '+%Y-%m-%d %H:%M:%S %Z'
```

The `origin` line must show the scratch repository. The skill reads `origin` and nothing else, so a clone whose `origin` is the real repository would run against the real repository: check that line before going on.

Register the clone in Orca before the session starts:

```bash
orca repo add --path <scratch-clone> --kind git --json
```

Without this, `/sc:issue --claim` stops at its worktree step with `W-ORCA-LIST-FAILED` (a code of `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`): no worktree is created and the handoff is written with the outcome `failed`. If that has already happened, register the clone, settle the failed handoff and run the claim again.

Open Claude Code in `<scratch-clone>` and type:

```text
/sc:release-testing --commit <X>
```

Write down the time of each wave start and stop in US Central. Get the time with `TZ=America/Chicago date '+%Y-%m-%d %H:%M:%S %Z'`.

### 7. What to do at each stop of the session

- **The assignee question (Wave 1).** Answer with the approver account for the parent and any account with write access for the rows, or `Unassigned`.
- **`file-tests.sh open` stops with `UNSET parent Status Backlog: issue is not in the Project`.** A Project made from a template has no workflow that adds new issues to it, so the parent issue is not in the Project and its Status cannot be set. Add the parent issue by hand (`<P>` is the parent number the `PARENT` line printed), then tell the session to run `open` again:

```bash
gh project item-add <project-number> --owner <scratch-owner> --url https://github.com/<scratch-owner>/<scratch-repo>/issues/<P>
```

If a later `UNSET` line gives the same reason for another issue, add that issue the same way.
- **`NEXT open_pr`.** The session runs the `/sc:pr-submit --monitor 3 --frozen-head --worktree <tmp> ...` line that `promote.sh` printed. Do not change the line. Watch whether pr-submit opens the pull request or halts with `pr_head_mismatch` (this is R-19). Then the session runs `promote.sh run` again.
- **`WAITING needs_approval pr=<n>`.** Check that the review decision is still open, then approve as the second account in a shell signed in as the approver, never in the session:

```bash
gh pr view <n> --repo <scratch-owner>/<scratch-repo> --json reviewDecision,baseRefName,headRefName
gh pr review <n> --repo <scratch-owner>/<scratch-repo> --approve
gh pr view <n> --repo <scratch-owner>/<scratch-repo> --json reviewDecision
```

Expected: the first prints `REVIEW_REQUIRED` and base `staging`; the last prints `APPROVED`. If the last stays `REVIEW_REQUIRED` with the code-owner rule on, write that down: it is the second unverified fact of section 17. Tell the session to run the same command again.

- **`PROMOTED`.** Wave 1 is done. Waves 2 to 4 run as the skill says. Nothing was measured before: the design estimates about 7 hours for the agent rows and more for the live ones. Run as much as you can, and write down where you stopped and why.

### 8. Probes that show the three facts

Run these in the scratch clone. The first needs the parent number `<P>` and a row issue number `<row>` from the session's output.

```bash
gh api --paginate repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues --jq '.[].number' | wc -l
gh api repos/<scratch-owner>/<scratch-repo>/issues/<row> --jq '.type.name'
gh api repos/<scratch-owner>/<scratch-repo>/issues/<row> --jq '.parent_issue_url'
```

The API returns 30 items per page, so the first command counts every page (`--paginate`) and prints one number per sub-issue to `wc -l`; the older form with `--jq 'length'` printed 30 for 47 filed rows. Expected: the first prints the number of rows filed (more than 0, and all of them, also above 30), the second prints `Test`, the third prints the URL of the parent `<P>`. This is fact 1: `gh issue create --parent` links the issue.

For fact 3 (can `/sc:issue --claim` start from staging), type in the session `/sc:issue --claim <row>` for one row issue, then:

```bash
gh repo view <scratch-owner>/<scratch-repo> --json defaultBranchRef --jq .defaultBranchRef.name
git -C <worktree path of the claim> merge-base --is-ancestor origin/staging HEAD; echo "staging contained: $?"
git -C <worktree path of the claim> log -1 --format=%H
```

The claim cuts its worktree from the repository's default branch. Record that branch, whether the worktree holds the staging head (`staging contained: 0` means yes), and whether the claim ran at all. For fact 2 (a claimed worker can run a row), let that worker run the row it claimed and record whether it could, and what it was missing.

## What to record

Write a file with these lines and attach it (next section). Times are US Central.

| Record | What to write |
|---|---|
| Setup | the scratch repository, the organization, `X`, and any prerequisite that was missing and what stopped (for example an `UNSET` line) |
| Timing of each wave | start and stop of Waves 0, 1, 2, 3 and 4, and the time the session waited in `NEXT open_pr` (pr-submit) and in `WAITING needs_approval` |
| `gh issue create --parent` | the three probe results of block 8: the number of sub-issues, the issue type, the parent URL, and the `FILED` and `orphan` lines of `file-tests.sh rows` |
| `--worktree` (R-19) | whether pr-submit accepted `--worktree` and opened the pull request, or halted with `pr_head_mismatch` or `worktree_invalid`; it is Blocking if it halts before the pull request opens |
| `/sc:issue --claim` from staging | the default branch the worktree was cut from, whether it holds the staging head, and whether the claim ran |
| A claimed worker runs a row | which row, whether it finished, what it lacked |
| Ruleset and approval | whether the script created and deleted its `promote-*` branch under the rule, and whether `reviewDecision` read `APPROVED` after the approval |
| Where it stopped | the last wave that ran and why the rest did not |

## Where to attach the record

Post it on issue 1267 as a comment. This writes to the real repository, so the person does it:

```bash
gh issue comment 1267 --repo IronbellyOrg/IronClaude --body-file <the record file>
```

Keep the scratch repository until issue 1267 is settled. Issue 1267 and issue 429 cannot close without this record, and `/sc:release` rests on it.
