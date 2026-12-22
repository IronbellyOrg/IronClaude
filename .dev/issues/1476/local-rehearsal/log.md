# setup (local world)
base=3b2b27ca6761c3ce576f68ffb1208d0834b0b26d
development tip=af7f126ecd70a7bb874d279d56d3376a8c86d8ec
simulated prep commit x=c4d8535921a15290f9d98ffe89b3443e79aa264c
refs:
refs/heads/fixture-prep-commit c4d8535921a15290f9d98ffe89b3443e79aa264c
refs/heads/integration af7f126ecd70a7bb874d279d56d3376a8c86d8ec
refs/heads/master 3b2b27ca6761c3ce576f68ffb1208d0834b0b26d
refs/heads/staging 3b2b27ca6761c3ce576f68ffb1208d0834b0b26d
refs/tags/v6.1.0 7c423d3f7d823f17ba6724dd47ec6211d8249aa3

## transport restriction: GIT_ALLOW_PROTOCOL='file'

## [READ] git ls-remote https://example.invalid/x.git (must be refused before any network use)  (00:56:21 UTC, 0.0s)
$ git ls-remote https://example.invalid/x.git
exit=128
```

```
stderr:
```
fatal: transport 'https' not allowed
```

## [READ] git ls-remote ssh://git@example.invalid/x.git (must be refused before any network use)  (00:56:21 UTC, 0.0s)
$ git ls-remote ssh://git@example.invalid/x.git
exit=128
```

```
stderr:
```
fatal: transport 'ssh' not allowed
```

## [READ] git ls-remote of the fork URL text resolves to the local bare origin, not to GitHub  (00:56:21 UTC, 0.0s)
$ git ls-remote --heads https://github.com/IronbellyOrg/IronClaude.git
exit=0
```
c4d8535921a15290f9d98ffe89b3443e79aa264c	refs/heads/fixture-prep-commit
af7f126ecd70a7bb874d279d56d3376a8c86d8ec	refs/heads/integration
3b2b27ca6761c3ce576f68ffb1208d0834b0b26d	refs/heads/master
3b2b27ca6761c3ce576f68ffb1208d0834b0b26d	refs/heads/staging
```

## [READ] probe checkout like run-test.sh: shared clone of the work clone  (00:56:21 UTC, 0.0s)
$ git clone -q --shared --no-checkout /tmp/rehearsal-1476/w14/work /tmp/rehearsal-1476/w14/tmp/probe-checkout
exit=0
```

```

## [READ] probe checkout: origin set to the fork URL text, as run-test.sh does  (00:56:21 UTC, 0.0s)
$ bash -c git -C /tmp/rehearsal-1476/w14/tmp/probe-checkout remote set-url origin "$(git remote get-url origin)" && git -C /tmp/rehearsal-1476/w14/tmp/probe-checkout config --get remote.origin.url
exit=0
```
https://github.com/IronbellyOrg/IronClaude.git
```

## [READ] probe checkout: what its origin really is (ls-remote goes to the local bare origin, push is local too)  (00:56:21 UTC, 0.0s)
$ git -C /tmp/rehearsal-1476/w14/tmp/probe-checkout ls-remote --heads origin
exit=0
```
c4d8535921a15290f9d98ffe89b3443e79aa264c	refs/heads/fixture-prep-commit
af7f126ecd70a7bb874d279d56d3376a8c86d8ec	refs/heads/integration
3b2b27ca6761c3ce576f68ffb1208d0834b0b26d	refs/heads/master
3b2b27ca6761c3ce576f68ffb1208d0834b0b26d	refs/heads/staging
```

## [READ] probe checkout: a real push attempt of a throwaway branch lands in the local bare origin  (00:56:21 UTC, 0.0s)
$ bash -c git -C /tmp/rehearsal-1476/w14/tmp/probe-checkout push origin HEAD:refs/heads/transport-proof-branch 2>&1 | tail -2; git --git-dir=/tmp/rehearsal-1476/w14/origin.git branch --list transport-proof-branch; git --git-dir=/tmp/rehearsal-1476/w14/origin.git branch -D transport-proof-branch
exit=0
```
To /tmp/rehearsal-1476/w14/origin.git
 * [new branch]      HEAD -> transport-proof-branch
  transport-proof-branch
Deleted branch transport-proof-branch (was af7f126).
```

## [REAL] prep checkout (the command of the pipeline skill, Prep and its merge)  (00:56:22 UTC, 0.0s)
$ bash -c folder=$(mktemp -d "${TMPDIR:-/tmp}/sc-release-prep.XXXXXXXX") && git worktree add -b "release-prep-$(date -u +%Y%m%d-%H%M%S)" "$folder" "origin/integration" && echo "FOLDER=$folder"
exit=0
```
branch 'release-prep-20261222-005622' set up to track 'origin/integration'.
HEAD is now at af7f126 feat: the rehearsal command
FOLDER=/tmp/rehearsal-1476/w14/tmp/sc-release-prep.0ZBtXQSf
```
stderr:
```
Preparing worktree (new branch 'release-prep-20261222-005622')
```

## [READ] branch of the checkout  (00:56:22 UTC, 0.0s)
$ git -C /tmp/rehearsal-1476/w14/tmp/sc-release-prep.0ZBtXQSf symbolic-ref --short HEAD
exit=0
```
release-prep-20261222-005622
```

## [REAL] version pick: scripts/release_prep.py propose (no version), in the prep checkout, before any prep commit  (00:56:22 UTC, 0.2s)
$ uv run --no-project python scripts/release_prep.py propose
exit=0
```
proposed 6.2.0 (part Y): added commands beta; 1 headings that are not Fixed, 20 make X
RELEASE_PREP PROPOSED version=6.2.0 base=integration next: run /sc:release-prep 6.2.0 to start prep with it
```

VERSION PICK RESULT: RELEASE_PREP PROPOSED version=6.2.0 base=integration next: run /sc:release-prep 6.2.0 to start prep with it
proposed version: 6.2.0

## [SIMULATED] SIMULATED prep stage: bring the prep commit into the checkout  (00:56:22 UTC, 0.0s)
$ git -C /tmp/rehearsal-1476/w14/tmp/sc-release-prep.0ZBtXQSf merge --ff-only origin/fixture-prep-commit
exit=0
```
Updating af7f126..c4d8535
Fast-forward
 CHANGELOG.md                |    2 +
 pyproject.toml              |    2 +-
 scripts/release_prep.py     | 1414 +------------------------------------------
 src/superclaude/__init__.py |    2 +-
 4 files changed, 25 insertions(+), 1395 deletions(-)
```

## [READ] version in the prep commit (pyproject.toml)  (00:56:22 UTC, 0.0s)
$ git -C /tmp/rehearsal-1476/w14/tmp/sc-release-prep.0ZBtXQSf show HEAD:pyproject.toml
exit=0
```
[project]
name = "demo"
version = "6.2.0"
```

VERSION CHECK: proposed 6.2.0 vs version used in the prep commit 6.2.0: MATCH

## [SIMULATED] SIMULATED /sc:pr-submit: open the prep pull request (the one gh write)  (00:56:22 UTC, 0.1s)
$ gh pr create --repo IronbellyOrg/IronClaude --base integration --head release-prep-20261222-005622 --title chore(release): prepare 6.2.0 --body rehearsal stand-in
exit=0
```
https://github.com/IronbellyOrg/IronClaude/pull/7
```

## [REAL] release.sh state 6.2.0  (00:56:22 UTC, 0.2s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-protocol/scripts/release.sh state 6.2.0
exit=0
```
CHECK origin pass
CHECK state pass word=NO_PR
```

## [REAL] W1: bounded wait (timeout 5) while the prep request is open  (00:56:22 UTC, 5.0s)
$ timeout 5 bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-protocol/scripts/release.sh wait 6.2.0 --pr 7
exit=124
```
CHECK origin pass
```

## W1 STOP: the bounded wait ended with exit 124 (still waiting), printed no CHECK wait line
stand-in gh writes so far: [['pr', 'create', '--repo', 'IronbellyOrg/IronClaude', '--base', 'integration', '--head', 'release-prep-20261222-005622', '--title', 'chore(release): prepare 6.2.0', '--body', 'rehearsal stand-in']]

## [READ] worktree list  (00:56:27 UTC, 0.0s)
$ git worktree list
exit=0
```
/tmp/rehearsal-1476/w14/work                          af7f126 [integration]
/tmp/rehearsal-1476/w14/tmp/sc-release-prep.0ZBtXQSf  c4d8535 [release-prep-20261222-005622]
```

## [READ] resume: git fetch origin  (00:56:27 UTC, 0.0s)
$ git fetch -q origin
exit=0
```

```

## [READ] resume: prep pull requests, all states  (00:56:27 UTC, 0.0s)
$ gh pr list --repo IronbellyOrg/IronClaude --state all --base integration --json number,state,title,headRefName
exit=0
```
[{"number": 7, "state": "OPEN", "title": "chore(release): prepare 6.2.0", "headRefName": "release-prep-20261222-005622", "baseRefName": "integration", "headRefOid": "c4d8535921a15290f9d98ffe89b3443e79aa264c", "url": "https://github.com/IronbellyOrg/IronClaude/pull/7", "reviewDecision": "", "isDraft": false, "mergedAt": null, "mergedBy": null, "mergeCommit": null, "commits": [{"oid": "c4d8535921a15290f9d98ffe89b3443e79aa264c"}]}]
```

## [READ] resume: git worktree list --porcelain  (00:56:27 UTC, 0.0s)
$ git worktree list --porcelain
exit=0
```
worktree /tmp/rehearsal-1476/w14/work
HEAD af7f126ecd70a7bb874d279d56d3376a8c86d8ec
branch refs/heads/integration

worktree /tmp/rehearsal-1476/w14/tmp/sc-release-prep.0ZBtXQSf
HEAD c4d8535921a15290f9d98ffe89b3443e79aa264c
branch refs/heads/release-prep-20261222-005622
```

## [REAL] resume: release.sh state 6.2.0  (00:56:27 UTC, 0.2s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-protocol/scripts/release.sh state 6.2.0
exit=0
```
CHECK origin pass
CHECK state pass word=NO_PR
```

## [READ] resume: candidate lookup (open issues)  (00:56:27 UTC, 0.0s)
$ gh issue list --repo IronbellyOrg/IronClaude --state open --json number,title,body,author
exit=0
```
[]
```

## W1 resume: the resume table
evidence: {"prep_prs": [{"number": 7, "state": "OPEN", "title": "chore(release): prepare 6.2.0", "headRefName": "release-prep-20261222-005622", "baseRefName": "integration", "headRefOid": "c4d8535921a15290f9d98ffe89b3443e79aa264c", "url": "https://github.com/IronbellyOrg/IronClaude/pull/7", "reviewDecision": "", "isDraft": false, "mergedAt": null, "mergedBy": null, "mergeCommit": null, "commits": [{"oid": "c4d8535921a15290f9d98ffe89b3443e79aa264c"}]}], "prep_checkouts": ["release-prep-20261222-005622"], "state_line": "CHECK state pass word=NO_PR", "candidates": []}
earlier rows false because:
- row 'DONE, parent open' is false: state word is not DONE
- row 'MERGED, TAGGED or untagged_merge=' is false: state word is not MERGED or TAGGED
- row 'PR_OPEN for this candidate' is false: state word is not PR_OPEN
- row 'RECORD ok for this parent, version and staging head' is false: no RECORD ok for the parent, version and staging head
- row 'Open parent without valid GO' is false: no open candidate parent issue
- row 'Merged prep without a parent or tag' is false: no merged prep without a parent
CHOSEN ROW: Open prep: Prep merge wait only

NOTHING DONE TWICE (W1): gh writes before the resume 1, after 1; prep checkouts 1; prep requests 1

## [REAL] W1 resume: wait again (timeout 5)  (00:56:28 UTC, 5.0s)
$ timeout 5 bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-protocol/scripts/release.sh wait 6.2.0 --pr 7
exit=124
```
CHECK origin pass
```

## [SIMULATED] PERSON STEP: the approver approves the prep request

## [REAL] wait after the approval (the script merges nothing)  (00:56:33 UTC, 0.1s)
$ timeout 10 bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-protocol/scripts/release.sh wait 6.2.0 --pr 7
exit=0
```
CHECK origin pass
CHECK wait pass pr=7 ended=approved
```
env of the stand-ins: FAKE_PREP_COMMIT=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d
env of the stand-ins: FAKE_PREP_PR=7

## [SIMULATED] PERSON STEP: the approver merges the prep request; merge commit cf32a2e2a234d3e77446703ef8a79f9004c5ce3d

## [REAL] wait after the merge  (00:56:33 UTC, 0.1s)
$ timeout 10 bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-protocol/scripts/release.sh wait 6.2.0 --pr 7
exit=0
```
CHECK origin pass
CHECK wait pass pr=7 ended=merged
```

## [READ] checkout clean? (git status --porcelain)  (00:56:33 UTC, 0.0s)
$ git -C /tmp/rehearsal-1476/w14/tmp/sc-release-prep.0ZBtXQSf status --porcelain
exit=0
```

```

## [REAL] remove the prep checkout (no force)  (00:56:33 UTC, 0.0s)
$ git worktree remove /tmp/rehearsal-1476/w14/tmp/sc-release-prep.0ZBtXQSf
exit=0
```

```

## [READ] worktree list after the merge  (00:56:33 UTC, 0.0s)
$ git worktree list
exit=0
```
/tmp/rehearsal-1476/w14/work  af7f126 [integration]
```

## [READ] update the work clone  (00:56:33 UTC, 0.0s)
$ git pull -q --ff-only origin integration
exit=0
```

```
env of the stand-ins: RELEASE_TESTING_PREPARE_SCRIPT=/tmp/rehearsal-1476/w14/fake_issue_prepare.py
env of the stand-ins: FAKE_PREPARE_STATE=/tmp/rehearsal-1476/w14/prepare-state.json
env of the stand-ins: FAKE_PREPARE_CALLS=/tmp/rehearsal-1476/w14/prepare-calls.jsonl
env of the stand-ins: FAKE_UV_LOG=/tmp/rehearsal-1476/w14/uv-calls.log
env of the stand-ins: REAL_PYTHON=/home/coder/workspaces/worktrees/IronClaude/issue-1476/.venv/bin/python3
env of the stand-ins: RELEASE_TESTING_POLL_SCRIPT=/tmp/rehearsal-1476/w14/poll.sh
env of the stand-ins: RELEASE_TESTING_POLL_BOUND=5
env of the stand-ins: RELEASE_TESTING_POLL_INTERVAL=0.5
testing_setup: settings helper stand-in and CI poll stand-in installed (SIMULATED: no CI exists locally)

## [REAL] preflight.sh (Wave 0 and the prep check of Wave 1)  (00:56:34 UTC, 0.2s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh
exit=0
```
PREFLIGHT repo=IronbellyOrg/IronClaude development=integration staging=staging release=master version=6.2.0 commit=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d work=/tmp/rehearsal-1476/w14/tmp/release-testing.mdeNj0KP
```

## [REAL] promote.sh check --commit <candidate> (the six checks)  (00:56:34 UTC, 0.1s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh check --commit cf32a2e2a234d3e77446703ef8a79f9004c5ce3d --development integration --staging staging --release master
exit=0
```
CHECK_OK commit=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d version=6.2.0 tree=716c6be9d2fe93a727494d6a19fd6aba1461345b
```

## [REAL] NEGATIVE TEST (expected refusal, not coverage): promote.sh check of a commit that is already on the staging branch  (00:56:34 UTC, 0.1s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh check --commit 3b2b27ca6761c3ce576f68ffb1208d0834b0b26d --development integration --staging staging --release master
exit=1
```
REFUSE already_on_staging: 3b2b27c is already on the staging branch (staging): there is nothing to promote.
```

EXPECTED REFUSAL (negative test): REFUSE already_on_staging: 3b2b27c is already on the staging branch (staging): there is nothing to promote.  exit=1

## [REAL] file-tests.sh open --tests fast (the candidate parent issue; one write)  (00:56:34 UTC, 0.5s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh open --commit cf32a2e2a234d3e77446703ef8a79f9004c5ce3d --tests fast --development integration --staging staging --release master
exit=0
```
PARENT 101 X=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d state=new
```

PARENT ISSUE: #101

## [REAL] promote.sh run (bookmark, checkout, then NEXT open_pr)  (00:56:35 UTC, 0.1s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh run --parent 101 --commit cf32a2e2a234d3e77446703ef8a79f9004c5ce3d --development integration --staging staging --release master
exit=1
```
done bookmark branch=promote-cf32a2e commit=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d
done checkout path=/tmp/rehearsal-1476/w14/tmp/promote-cf32a2e.RfkVFC
NEXT open_pr
/sc:pr-submit --monitor 3 --frozen-head --worktree /tmp/rehearsal-1476/w14/tmp/promote-cf32a2e.RfkVFC --head promote-cf32a2e --base staging --output-dir /tmp/rehearsal-1476/w14/tmp/promote-cf32a2e.RfkVFC-pr-monitor --title "Promote cf32a2e to staging" --body "Promotes cf32a2e2a234d3e77446703ef8a79f9004c5ce3d from integration onto staging for release testing. Parent: #101"
when the pull request is open, run this same promote.sh run command again.
```

## [SIMULATED] SIMULATED /sc:pr-submit: open the promotion pull request (the one gh write of this step)  (00:56:35 UTC, 0.0s)
$ gh pr create --repo IronbellyOrg/IronClaude --base staging --head promote-cf32a2e --title promotion rehearsal --body rehearsal stand-in
exit=0
```
https://github.com/IronbellyOrg/IronClaude/pull/8
```

## [REAL] promote.sh run (W2: waits for the approval)  (00:56:35 UTC, 0.5s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh run --parent 101 --commit cf32a2e2a234d3e77446703ef8a79f9004c5ce3d --development integration --staging staging --release master
exit=1
```
already_final bookmark branch=promote-cf32a2e commit=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d
already_final checkout path=/tmp/rehearsal-1476/w14/tmp/promote-cf32a2e.RfkVFC
already_final open_pr pr=8
WAITING needs_approval pr=8
a reviewer or the owner approves or merges https://github.com/IronbellyOrg/IronClaude/pull/8 by hand (this script never approves and has no bypass); the session waits for that and then runs the same command again.
```

## W2 STOP: promote.sh printed WAITING needs_approval pr=8 and exited 1; no approval yet

## [READ] count: open candidate parent issues  (00:56:36 UTC, 0.0s)
$ gh issue list --repo IronbellyOrg/IronClaude --state open --json number,title
exit=0
```
[{"number": 101, "title": "[RELEASE TEST] candidate cf32a2e", "body": "## Feature Summary\nRelease candidate cf32a2e2a234d3e77446703ef8a79f9004c5ce3d (a development commit), promoted to staging for testing. This issue is the lock and the state of the run; its sub-issues are the test rows.\n## Problem Statement\nA release candidate has to be tested as a whole before a release is cut from it, and until it is tested nobody knows whether it is safe to release.\n## User Story\nAs the release owner, I want one issue that holds the lock and the state of this test run, so that I can see in one place what was tested and what is still open.\n## Proposed Solution\nRun `/sc:release-testing`: it files one test issue per catalogue row, runs them, and posts the Release Candidate Record here.\n## Acceptance Criteria\n- [ ] Every row is PASS or has a recorded owner waiver, and no Blocking finding is open.\n- [ ] The record is posted with verdict PASS and the owner's GO, and `record.sh check` prints `RECORD ok`.\n## Out of Scope\nFixes of anything but Blocking findings, new features, and any change to the release itself.\n## Components Affected (from `/sc:analyze`)\nEvery path the candidate commit changes against the last release; each test issue names the catalogue paths it covers.\n## Related Issues/PRs\nThe sub-issues of this issue are the test rows; the promotion pull request is named in the Release Candidate Record.\n## Priority\nHigh: the release is blocked until this candidate is tested.\n## Fix approach\nA Blocking finding is fixed in its own pull request cut from staging; anything else waits for the next release.\n## Test plan\n- [ ] The newest comment is the record; it names the staging head and the status of every row.\n<!-- sc:release-testing tests=fast -->\n<!-- sc:release-testing candidate X=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d -->\n<!-- sc:issue:create template=issue-feature-simple -->\n", "author": {"login": "rehearsal-person"}, "issueType": {"name": "Task"}, "labels": [{"name": "enhancement"}], "state": "OPEN", "comments": [], "parent": null, "user": {"login": "rehearsal-person"}, "url": "https://github.com/IronbellyOrg/IronClaude/issues/101"}]
```

## [REAL] resume: record.sh check (valid GO for this parent, version and staging head?)  (00:56:36 UTC, 0.1s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh check --staging staging --repo IronbellyOrg/IronClaude --head 3b2b27ca6761c3ce576f68ffb1208d0834b0b26d
exit=1
```
RECORD refuse why=none
```
stderr:
```
record.sh check: the candidate parent #101 holds no record comment of rehearsal-person
```

RECORD LOOKUP ANSWER (a successful read): RECORD refuse why=none

## [READ] resume: git fetch origin  (00:56:36 UTC, 0.0s)
$ git fetch -q origin
exit=0
```

```

## [READ] resume: prep pull requests, all states  (00:56:36 UTC, 0.0s)
$ gh pr list --repo IronbellyOrg/IronClaude --state all --base integration --json number,state,title,headRefName
exit=0
```
[{"number": 7, "state": "MERGED", "title": "chore(release): prepare 6.2.0", "headRefName": "release-prep-20261222-005622", "baseRefName": "integration", "headRefOid": "c4d8535921a15290f9d98ffe89b3443e79aa264c", "url": "https://github.com/IronbellyOrg/IronClaude/pull/7", "reviewDecision": "APPROVED", "isDraft": false, "mergedAt": "2026-12-22T00:30:00Z", "mergedBy": {"login": "approver"}, "mergeCommit": {"oid": "cf32a2e2a234d3e77446703ef8a79f9004c5ce3d"}, "commits": [{"oid": "c4d8535921a15290f9d98ffe89b3443e79aa264c"}]}]
```

## [READ] resume: git worktree list --porcelain  (00:56:36 UTC, 0.0s)
$ git worktree list --porcelain
exit=0
```
worktree /tmp/rehearsal-1476/w14/work
HEAD cf32a2e2a234d3e77446703ef8a79f9004c5ce3d
branch refs/heads/integration

worktree /tmp/rehearsal-1476/w14/tmp/promote-cf32a2e.RfkVFC
HEAD cf32a2e2a234d3e77446703ef8a79f9004c5ce3d
branch refs/heads/promote-cf32a2e
```

## [REAL] resume: release.sh state 6.2.0  (00:56:36 UTC, 0.2s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-protocol/scripts/release.sh state 6.2.0
exit=0
```
CHECK origin pass
CHECK state pass word=NO_PR
```

## [READ] resume: candidate lookup (open issues)  (00:56:36 UTC, 0.0s)
$ gh issue list --repo IronbellyOrg/IronClaude --state open --json number,title,body,author
exit=0
```
[{"number": 101, "title": "[RELEASE TEST] candidate cf32a2e", "body": "## Feature Summary\nRelease candidate cf32a2e2a234d3e77446703ef8a79f9004c5ce3d (a development commit), promoted to staging for testing. This issue is the lock and the state of the run; its sub-issues are the test rows.\n## Problem Statement\nA release candidate has to be tested as a whole before a release is cut from it, and until it is tested nobody knows whether it is safe to release.\n## User Story\nAs the release owner, I want one issue that holds the lock and the state of this test run, so that I can see in one place what was tested and what is still open.\n## Proposed Solution\nRun `/sc:release-testing`: it files one test issue per catalogue row, runs them, and posts the Release Candidate Record here.\n## Acceptance Criteria\n- [ ] Every row is PASS or has a recorded owner waiver, and no Blocking finding is open.\n- [ ] The record is posted with verdict PASS and the owner's GO, and `record.sh check` prints `RECORD ok`.\n## Out of Scope\nFixes of anything but Blocking findings, new features, and any change to the release itself.\n## Components Affected (from `/sc:analyze`)\nEvery path the candidate commit changes against the last release; each test issue names the catalogue paths it covers.\n## Related Issues/PRs\nThe sub-issues of this issue are the test rows; the promotion pull request is named in the Release Candidate Record.\n## Priority\nHigh: the release is blocked until this candidate is tested.\n## Fix approach\nA Blocking finding is fixed in its own pull request cut from staging; anything else waits for the next release.\n## Test plan\n- [ ] The newest comment is the record; it names the staging head and the status of every row.\n<!-- sc:release-testing tests=fast -->\n<!-- sc:release-testing candidate X=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d -->\n<!-- sc:issue:create template=issue-feature-simple -->\n", "author": {"login": "rehearsal-person"}, "issueType": {"name": "Task"}, "labels": [{"name": "enhancement"}], "state": "OPEN", "comments": [], "parent": null, "user": {"login": "rehearsal-person"}, "url": "https://github.com/IronbellyOrg/IronClaude/issues/101"}]
```

## W2 resume: the resume table
record check: RECORD refuse why=none
evidence: {"prep_prs": [{"number": 7, "state": "MERGED", "title": "chore(release): prepare 6.2.0", "headRefName": "release-prep-20261222-005622", "baseRefName": "integration", "headRefOid": "c4d8535921a15290f9d98ffe89b3443e79aa264c", "url": "https://github.com/IronbellyOrg/IronClaude/pull/7", "reviewDecision": "APPROVED", "isDraft": false, "mergedAt": "2026-12-22T00:30:00Z", "mergedBy": {"login": "approver"}, "mergeCommit": {"oid": "cf32a2e2a234d3e77446703ef8a79f9004c5ce3d"}, "commits": [{"oid": "c4d8535921a15290f9d98ffe89b3443e79aa264c"}]}], "prep_checkouts": [], "state_line": "CHECK state pass word=NO_PR", "candidates": [{"number": 101, "title": "[RELEASE TEST] candidate cf32a2e", "body": "## Feature Summary\nRelease candidate cf32a2e2a234d3e77446703ef8a79f9004c5ce3d (a development commit), promoted to staging for testing. This issue is the lock and the state of the run; its sub-issues are the test rows.\n## Problem Statement\nA release candidate has to be tested as a whole before a release is cut from it, and until it is tested nobody knows whether it is safe to release.\n## User Story\nAs the release owner, I want one issue that holds the lock and the state of this test run, so that I can see in one place what was tested and what is still open.\n## Proposed Solution\nRun `/sc:release-testing`: it files one test issue per catalogue row, runs them, and posts the Release Candidate Record here.\n## Acceptance Criteria\n- [ ] Every row is PASS or has a recorded owner waiver, and no Blocking finding is open.\n- [ ] The record is posted with verdict PASS and the owner's GO, and `record.sh check` prints `RECORD ok`.\n## Out of Scope\nFixes of anything but Blocking findings, new features, and any change to the release itself.\n## Components Affected (from `/sc:analyze`)\nEvery path the candidate commit changes against the last release; each test issue names the catalogue paths it covers.\n## Related Issues/PRs\nThe sub-issues of this issue are the test rows; the promotion pull request is named in the Release Candidate Record.\n## Priority\nHigh: the release is blocked until this candidate is tested.\n## Fix approach\nA Blocking finding is fixed in its own pull request cut from staging; anything else waits for the next release.\n## Test plan\n- [ ] The newest comment is the record; it names the staging head and the status of every row.\n<!-- sc:release-testing tests=fast -->\n<!-- sc:release-testing candidate X=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d -->\n<!-- sc:issue:create template=issue-feature-simple -->\n", "author": {"login": "rehearsal-person"}, "issueType": {"name": "Task"}, "labels": [{"name": "enhancement"}], "state": "OPEN", "comments": [], "parent": null, "user": {"login": "rehearsal-person"}, "url": "https://github.com/IronbellyOrg/IronClaude/issues/101"}], "record_ok": false, "record_absent_confirmed": true}
earlier rows false because:
- row 'DONE, parent open' is false: state word is not DONE
- row 'MERGED, TAGGED or untagged_merge=' is false: state word is not MERGED or TAGGED
- row 'PR_OPEN for this candidate' is false: state word is not PR_OPEN
- row 'RECORD ok for this parent, version and staging head' is false: no RECORD ok for the parent, version and staging head
CHOSEN ROW: Open parent without valid GO: Testing with its X

## [READ] count: open candidate parent issues  (00:56:36 UTC, 0.0s)
$ gh issue list --repo IronbellyOrg/IronClaude --state open --json number,title
exit=0
```
[{"number": 101, "title": "[RELEASE TEST] candidate cf32a2e", "body": "## Feature Summary\nRelease candidate cf32a2e2a234d3e77446703ef8a79f9004c5ce3d (a development commit), promoted to staging for testing. This issue is the lock and the state of the run; its sub-issues are the test rows.\n## Problem Statement\nA release candidate has to be tested as a whole before a release is cut from it, and until it is tested nobody knows whether it is safe to release.\n## User Story\nAs the release owner, I want one issue that holds the lock and the state of this test run, so that I can see in one place what was tested and what is still open.\n## Proposed Solution\nRun `/sc:release-testing`: it files one test issue per catalogue row, runs them, and posts the Release Candidate Record here.\n## Acceptance Criteria\n- [ ] Every row is PASS or has a recorded owner waiver, and no Blocking finding is open.\n- [ ] The record is posted with verdict PASS and the owner's GO, and `record.sh check` prints `RECORD ok`.\n## Out of Scope\nFixes of anything but Blocking findings, new features, and any change to the release itself.\n## Components Affected (from `/sc:analyze`)\nEvery path the candidate commit changes against the last release; each test issue names the catalogue paths it covers.\n## Related Issues/PRs\nThe sub-issues of this issue are the test rows; the promotion pull request is named in the Release Candidate Record.\n## Priority\nHigh: the release is blocked until this candidate is tested.\n## Fix approach\nA Blocking finding is fixed in its own pull request cut from staging; anything else waits for the next release.\n## Test plan\n- [ ] The newest comment is the record; it names the staging head and the status of every row.\n<!-- sc:release-testing tests=fast -->\n<!-- sc:release-testing candidate X=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d -->\n<!-- sc:issue:create template=issue-feature-simple -->\n", "author": {"login": "rehearsal-person"}, "issueType": {"name": "Task"}, "labels": [{"name": "enhancement"}], "state": "OPEN", "comments": [], "parent": null, "user": {"login": "rehearsal-person"}, "url": "https://github.com/IronbellyOrg/IronClaude/issues/101"}]
```

NOTHING DONE TWICE (W2): before {'candidate_parents_open': 1, 'candidate_create_calls': 1, 'promotion_branches': ['promote-cf32a2e'], 'promotion_pr_create_calls': 1, 'gh_writes': 3}
after {'candidate_parents_open': 1, 'candidate_create_calls': 1, 'promotion_branches': ['promote-cf32a2e'], 'promotion_pr_create_calls': 1, 'gh_writes': 3}

## [REAL] W2 resume: promote.sh run again (still waiting for the approval)  (00:56:36 UTC, 0.5s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh run --parent 101 --commit cf32a2e2a234d3e77446703ef8a79f9004c5ce3d --development integration --staging staging --release master
exit=1
```
already_final bookmark branch=promote-cf32a2e commit=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d
already_final checkout path=/tmp/rehearsal-1476/w14/tmp/promote-cf32a2e.RfkVFC
already_final open_pr pr=8
WAITING needs_approval pr=8
a reviewer or the owner approves or merges https://github.com/IronbellyOrg/IronClaude/pull/8 by hand (this script never approves and has no bypass); the session waits for that and then runs the same command again.
```

## [READ] count: open candidate parent issues  (00:56:37 UTC, 0.0s)
$ gh issue list --repo IronbellyOrg/IronClaude --state open --json number,title
exit=0
```
[{"number": 101, "title": "[RELEASE TEST] candidate cf32a2e", "body": "## Feature Summary\nRelease candidate cf32a2e2a234d3e77446703ef8a79f9004c5ce3d (a development commit), promoted to staging for testing. This issue is the lock and the state of the run; its sub-issues are the test rows.\n## Problem Statement\nA release candidate has to be tested as a whole before a release is cut from it, and until it is tested nobody knows whether it is safe to release.\n## User Story\nAs the release owner, I want one issue that holds the lock and the state of this test run, so that I can see in one place what was tested and what is still open.\n## Proposed Solution\nRun `/sc:release-testing`: it files one test issue per catalogue row, runs them, and posts the Release Candidate Record here.\n## Acceptance Criteria\n- [ ] Every row is PASS or has a recorded owner waiver, and no Blocking finding is open.\n- [ ] The record is posted with verdict PASS and the owner's GO, and `record.sh check` prints `RECORD ok`.\n## Out of Scope\nFixes of anything but Blocking findings, new features, and any change to the release itself.\n## Components Affected (from `/sc:analyze`)\nEvery path the candidate commit changes against the last release; each test issue names the catalogue paths it covers.\n## Related Issues/PRs\nThe sub-issues of this issue are the test rows; the promotion pull request is named in the Release Candidate Record.\n## Priority\nHigh: the release is blocked until this candidate is tested.\n## Fix approach\nA Blocking finding is fixed in its own pull request cut from staging; anything else waits for the next release.\n## Test plan\n- [ ] The newest comment is the record; it names the staging head and the status of every row.\n<!-- sc:release-testing tests=fast -->\n<!-- sc:release-testing candidate X=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d -->\n<!-- sc:issue:create template=issue-feature-simple -->\n", "author": {"login": "rehearsal-person"}, "issueType": {"name": "Task"}, "labels": [{"name": "enhancement"}], "state": "OPEN", "comments": [], "parent": null, "user": {"login": "rehearsal-person"}, "url": "https://github.com/IronbellyOrg/IronClaude/issues/101"}]
```
env of the stand-ins: REHEARSAL_FAIL_COMMENTS=1

## NEGATIVE TEST (expected stop, not coverage): the comments of the parent cannot be read (failure injected in the stand-in gh)

## [READ] count: open candidate parent issues  (00:56:37 UTC, 0.0s)
$ gh issue list --repo IronbellyOrg/IronClaude --state open --json number,title
exit=0
```
[{"number": 101, "title": "[RELEASE TEST] candidate cf32a2e", "body": "## Feature Summary\nRelease candidate cf32a2e2a234d3e77446703ef8a79f9004c5ce3d (a development commit), promoted to staging for testing. This issue is the lock and the state of the run; its sub-issues are the test rows.\n## Problem Statement\nA release candidate has to be tested as a whole before a release is cut from it, and until it is tested nobody knows whether it is safe to release.\n## User Story\nAs the release owner, I want one issue that holds the lock and the state of this test run, so that I can see in one place what was tested and what is still open.\n## Proposed Solution\nRun `/sc:release-testing`: it files one test issue per catalogue row, runs them, and posts the Release Candidate Record here.\n## Acceptance Criteria\n- [ ] Every row is PASS or has a recorded owner waiver, and no Blocking finding is open.\n- [ ] The record is posted with verdict PASS and the owner's GO, and `record.sh check` prints `RECORD ok`.\n## Out of Scope\nFixes of anything but Blocking findings, new features, and any change to the release itself.\n## Components Affected (from `/sc:analyze`)\nEvery path the candidate commit changes against the last release; each test issue names the catalogue paths it covers.\n## Related Issues/PRs\nThe sub-issues of this issue are the test rows; the promotion pull request is named in the Release Candidate Record.\n## Priority\nHigh: the release is blocked until this candidate is tested.\n## Fix approach\nA Blocking finding is fixed in its own pull request cut from staging; anything else waits for the next release.\n## Test plan\n- [ ] The newest comment is the record; it names the staging head and the status of every row.\n<!-- sc:release-testing tests=fast -->\n<!-- sc:release-testing candidate X=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d -->\n<!-- sc:issue:create template=issue-feature-simple -->\n", "author": {"login": "rehearsal-person"}, "issueType": {"name": "Task"}, "labels": [{"name": "enhancement"}], "state": "OPEN", "comments": [], "parent": null, "user": {"login": "rehearsal-person"}, "url": "https://github.com/IronbellyOrg/IronClaude/issues/101"}]
```

## [REAL] resume: record.sh check (valid GO for this parent, version and staging head?)  (00:56:37 UTC, 0.1s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh check --staging staging --repo IronbellyOrg/IronClaude --head 3b2b27ca6761c3ce576f68ffb1208d0834b0b26d
exit=1
```
RECORD refuse why=unreadable
```
stderr:
```
record.sh check: gh_failed: gh api repos/IronbellyOrg/IronClaude/issues/101/comments failed: gh: HTTP 502 (stand-in failure injected by the driver)
```
env of the stand-ins: REHEARSAL_FAIL_COMMENTS=

EXPECTED STOP: the W2 resume stopped = True before a row was chosen (a CHOSEN ROW line in this step: False)
message: STOP: unexpected answer of the record lookup, no table row is chosen: 'RECORD refuse why=unreadable' (exit 1, stderr 'record.sh check: gh_failed: gh api repos/IronbellyOrg/IronClaude/issues/101/comments failed: gh: HTTP 502 (stand-in fail'); only `RECORD ok commit=<sha> version=<v> parent=<n>` with exit 0 or exactly `RECORD refuse why=none` with exit 1 is accepted

## [SIMULATED] PERSON STEP: the approver approves the promotion pull request

## [REAL] promote.sh run (approved: the script merges the pull request, pinned to the head)  (00:56:38 UTC, 0.7s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh run --parent 101 --commit cf32a2e2a234d3e77446703ef8a79f9004c5ce3d --development integration --staging staging --release master
exit=0
```
already_final bookmark branch=promote-cf32a2e commit=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d
already_final checkout path=/tmp/rehearsal-1476/w14/tmp/promote-cf32a2e.RfkVFC
already_final open_pr pr=8
MERGED pr=8 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 head=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d
done verify commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 source=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d tree=716c6be9d2fe93a727494d6a19fd6aba1461345b
PROMOTED commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 source=cf32a2e2a234d3e77446703ef8a79f9004c5ce3d pr=8
```

SCRIPT MERGES: gh pr merge calls [['pr', 'merge', '8', '--repo', 'IronbellyOrg/IronClaude', '--merge', '--match-head-commit', 'cf32a2e2a234d3e77446703ef8a79f9004c5ce3d']]

## [REAL] NEGATIVE TEST (expected refusal, not coverage): promote.sh check again after the promotion  (00:56:39 UTC, 0.1s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh check --commit cf32a2e2a234d3e77446703ef8a79f9004c5ce3d --development integration --staging staging --release master
exit=1
```
REFUSE already_on_staging: cf32a2e is already on the staging branch (staging): there is nothing to promote.
```

EXPECTED REFUSAL (negative test): REFUSE already_on_staging: cf32a2e is already on the staging branch (staging): there is nothing to promote.  exit=1

## [REAL] file-tests.sh rows (one issue per row of the fast catalogue)  (00:56:39 UTC, 4.5s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh rows --parent 101 --commit cf32a2e2a234d3e77446703ef8a79f9004c5ce3d --development integration --staging staging --release master
exit=0
```
FILED C1 #102
FILED U1 #103
FILED U2 #104
FILED U3 #105
FILED A1 #106
FILED A2 #107
FILED A3 #108
FILED A4 #109
FILED A5 #110
FILED A6 #111
SET C1 #102 ok
SET U1 #103 ok
SET U2 #104 ok
SET U3 #105 ok
SET A1 #106 ok
SET A2 #107 ok
SET A3 #108 ok
SET A4 #109 ok
SET A5 #110 ok
SET A6 #111 ok
ROWS filed=10 exists=0 orphan=0 unset=0
```

ROW ISSUES: 10 (['C1', 'U1', 'U2', 'U3', 'A1', 'A2', 'A3', 'A4', 'A5', 'A6']...)

## [REAL] run-test.sh plan --row C1 --baseline v6.1.0  (00:56:44 UTC, 0.0s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh plan --row C1 --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --staging staging --baseline v6.1.0
exit=0
```
PLAN C1 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6

== row: C1
R=IronbellyOrg/IronClaude; STAGING=staging; SHA=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6
deadline=$(( $(date +%s) + 1800 ))
while :; do
  out=$(gh run list --repo "$R" --workflow Tests --event push --branch "$STAGING" --commit "$SHA" --json databaseId,status,conclusion)
  [ "$(jq -r '.[0].status // "none"' <<<"$out")" = completed ] && break
  [ "$(date +%s)" -ge "$deadline" ] && break
  sleep 60
done
jq -r '.[0] | "run=\(.databaseId) status=\(.status) conclusion=\(.conclusion)"' <<<"$out"
[ "$(jq -r '.[0].conclusion' <<<"$out")" = success ]; echo "exit=$?"
```

## [REAL] run-test.sh plan --row U1 --baseline v6.1.0  (00:56:44 UTC, 0.0s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh plan --row U1 --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --staging staging --baseline v6.1.0
exit=0
```
PLAN U1 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6

== row: U1
SHA=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6
T=$(mktemp -d /tmp/rt-u1.XXXXXXXX); echo "T=$T"
bash docs/testing/release/e2e-install.sh --scenario U1 --candidate "$SHA" --dry-run; echo "dry exit=$?"
bash docs/testing/release/e2e-install.sh --scenario U1 --candidate "$SHA" > "$T/u1.txt" 2>&1; echo "exit=$?"
grep -E '^(ROOT=|pinned claude:|SOURCE:|REAL_HOME_|RESULT:)' "$T/u1.txt"
```

## [REAL] run-test.sh plan --row U2 --baseline v6.1.0  (00:56:44 UTC, 0.0s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh plan --row U2 --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --staging staging --baseline v6.1.0
exit=0
```
PLAN U2 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6

== row: U2
SHA=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6; BASE=v6.1.0
T=$(mktemp -d /tmp/rt-u2.XXXXXXXX); echo "T=$T"
[ "$(git rev-parse --is-shallow-repository)" = false ]; echo "full clone exit=$?"
[ "$(id -u)" != 0 ]; echo "not root exit=$?"
tags=(); for t in $(git tag --list 'v[0-9]*.[0-9]*.[0-9]*' --sort=v:refname); do tags+=(--tag "$t"); done
echo "tags: ${tags[*]}"
uv run python scripts/gen_retired_install_data.py "${tags[@]}" --check; echo "retired-data exit=$?"
uv run pytest tests/cli/test_install_retired_files.py -q -rs; echo "pytest exit=$?"
bash docs/testing/release/e2e-install.sh --scenario U2 --candidate "$SHA" --baseline "$BASE" > "$T/u2.txt" 2>&1; echo "exit=$?"
grep -E '^(ROOT=|REAL_HOME_|RESULT:)' "$T/u2.txt"
comm -23 <(sed -n 's/^HOOK before //p' "$T/u2.txt" | sort -u) <(sed -n 's/^HOOK after //p' "$T/u2.txt" | sort -u)
echo "hooks after: $(grep -c '^HOOK after ' "$T/u2.txt")"
```

## [REAL] run-test.sh plan --row U3 --baseline v6.1.0  (00:56:44 UTC, 0.0s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh plan --row U3 --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --staging staging --baseline v6.1.0
exit=0
```
PLAN U3 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6

== row: U3
SHA=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6
T=$(mktemp -d /tmp/rt-u3.XXXXXXXX); echo "T=$T"
bash docs/testing/release/e2e-install.sh --scenario U3 --candidate "$SHA" > "$T/u3.txt" 2>&1; echo "exit=$?"
grep -E '^(ROOT=|REAL_HOME_|RESULT:)' "$T/u3.txt"
```

## [REAL] run-test.sh plan --row A1 --baseline v6.1.0  (00:56:44 UTC, 0.0s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh plan --row A1 --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --staging staging --baseline v6.1.0
exit=0
```
PLAN A1 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6

== row: A1
SHA=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6; BASE=v6.1.0
T=$(mktemp -d /tmp/rt-a1.XXXXXXXX); echo "T=$T"
bash docs/testing/release/e2e-install.sh --scenario A1 --candidate "$SHA" --baseline "$BASE" > "$T/a1.txt" 2>&1; echo "exit=$?"
grep -E '^(ROOT=|REAL_HOME_|RESULT:)' "$T/a1.txt"
```

## [REAL] run-test.sh plan --row A2 --baseline v6.1.0  (00:56:44 UTC, 0.0s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh plan --row A2 --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --staging staging --baseline v6.1.0
exit=0
```
PLAN A2 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6

== row: A2
SHA=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6; BASE=v6.1.0
T=$(mktemp -d /tmp/rt-a2.XXXXXXXX); echo "T=$T"
bash docs/testing/release/e2e-install.sh --scenario A2 --candidate "$SHA" --baseline "$BASE" > "$T/a2.txt" 2>&1; echo "exit=$?"
grep -E '^(ROOT=|REAL_HOME_|RESULT:)' "$T/a2.txt"
```

## [REAL] run-test.sh plan --row A3 --baseline v6.1.0  (00:56:44 UTC, 0.0s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh plan --row A3 --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --staging staging --baseline v6.1.0
exit=0
```
PLAN A3 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6

== row: A3
SHA=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6; BASE=v6.1.0
[ "$(id -u)" != 0 ]; echo "not root exit=$?"
T=$(mktemp -d /tmp/rt-a3.XXXXXXXX); echo "T=$T"
bash docs/testing/release/e2e-install.sh --scenario A3 --candidate "$SHA" --baseline "$BASE" > "$T/a3.txt" 2>&1; echo "exit=$?"
grep -E '^(ROOT=|REAL_HOME_|RESULT:)' "$T/a3.txt"
grep -c 'Traceback' "$T/a3.txt"
```

## [REAL] run-test.sh plan --row A4 --baseline v6.1.0  (00:56:44 UTC, 0.0s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh plan --row A4 --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --staging staging --baseline v6.1.0
exit=0
```
PLAN A4 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6

== row: A4
SHA=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6; BASE=v6.1.0
T=$(mktemp -d /tmp/rt-a4.XXXXXXXX); echo "T=$T"
FAKE_GH="$(printf 'ghp%s' _)$(printf 'q%.0s' $(seq 1 32))"
FAKE_AK="$(printf 'sk-ant%s' -)$(printf 'q%.0s' $(seq 1 29))"
printf '%s\n' "$FAKE_GH" > "$T/control.txt"
echo "control hits=$(grep -cF -- "$FAKE_GH" "$T/control.txt")"
GH_TOKEN="$FAKE_GH" ANTHROPIC_API_KEY="$FAKE_AK" bash docs/testing/release/e2e-install.sh --scenario A4 --candidate "$SHA" --baseline "$BASE" > "$T/a4.txt" 2>&1; echo "exit=$?"
echo "injected=$(grep -cxF -- "A4: injected GH_TOKEN len=${#FAKE_GH} ANTHROPIC_API_KEY len=${#FAKE_AK}" "$T/a4.txt")"
ROOT=$(sed -n 's/^ROOT=//p' "$T/a4.txt" | head -1); echo "ROOT=$ROOT"
for v in "$FAKE_GH" "$FAKE_AK"; do
  echo "transcript=$(grep -cF -- "$v" "$T/a4.txt") files=$(grep -rlF -- "$v" "$ROOT" 2>/dev/null | wc -l)"
done
grep -E '^(REAL_HOME_|RESULT:)' "$T/a4.txt"
```

## [REAL] run-test.sh plan --row A5 --baseline v6.1.0  (00:56:44 UTC, 0.0s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh plan --row A5 --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --staging staging --baseline v6.1.0
exit=1
```
REFUSE not_a_runner_row: A5 is not run by this script: the session runs it as refs/run.md says
```

## [REAL] run-test.sh plan --row A6 --baseline v6.1.0  (00:56:44 UTC, 0.0s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh plan --row A6 --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --staging staging --baseline v6.1.0
exit=0
```
PLAN A6 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6

== row: A6
SHA=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6
[ "$(git rev-parse HEAD)" = "$SHA" ]; echo "checkout at head exit=$?"
uv run pytest tests/skills/test_release_testing_baselines.py tests/pr_submit/test_static_grep.py -q; echo "exit=$?"
```

## [REAL] run-test.sh plan --row G04 --baseline v6.1.0  (00:56:44 UTC, 0.0s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh plan --row G04 --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --staging staging --baseline v6.1.0
exit=0
```
PLAN G04 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6
run: first installs the candidate into a throwaway HOME (e2e-install.sh --scenario INSTALL); every tier runs with that HOME and its PATH

== Tier A: skill: sc-troubleshoot-protocol
test -f ~/.claude/skills/sc-troubleshoot-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-troubleshoot-protocol/SKILL.md | grep -c '^name: sc:troubleshoot-protocol'
grep -c 'Skill sc:troubleshoot-protocol' ~/.claude/commands/sc/troubleshoot.md
test -f ~/.claude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md; echo "handoff ref exit=$?"
grep -c 'task-builder' ~/.claude/commands/sc/troubleshoot.md ~/.claude/skills/sc-troubleshoot-protocol/SKILL.md

== Tier B: Step 10 - the backtest tests that CI skips (design floor, part 1)
[ "$(git rev-parse --is-shallow-repository)" = false ]; echo "full clone exit=$?"
[ "$(id -u)" != 0 ]; echo "not root exit=$?"
uv run pytest tests/troubleshoot/backtest -q -rs; echo "exit=$?"

NOT RUN BY THE RUNNER: Step 3 - the scratch repository for the troubleshoot session (from D06 Step 3) (no fenced Do block: the session runs it)
```

## [REAL] NEGATIVE TEST (expected refusal, not coverage): plan of A1 without --baseline  (00:56:44 UTC, 0.0s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh plan --row A1 --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --staging staging
exit=1
```
REFUSE need_baseline: the steps of A1 use <baseline>: pass --baseline <ref>
```

EXPECTED REFUSAL (negative test): REFUSE need_baseline: the steps of A1 use <baseline>: pass --baseline <ref>  exit=1
PLAN SUMMARY: {"C1": "PLAN C1 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6", "U1": "PLAN U1 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6", "U2": "PLAN U2 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6", "U3": "PLAN U3 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6", "A1": "PLAN A1 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6", "A2": "PLAN A2 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6", "A3": "PLAN A3 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6", "A4": "PLAN A4 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6", "A5": "REFUSE not_a_runner_row: A5 is not run by this script: the session runs it as refs/run.md says", "A6": "PLAN A6 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6", "G04": "PLAN G04 commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6"}

[SIMULATED] stand-in answer: the Tests workflow run of the staging commit concluded success (no CI exists locally)

## [REAL] run-test.sh run --row C1 (REAL script; its blocks run here)  (00:56:44 UTC, 0.1s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh run --row C1 --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --staging staging --file /tmp/rehearsal-1476/w14/evidence/C1.md
exit=0
```
RAN C1 evidence=/tmp/rehearsal-1476/w14/evidence/C1.md outputs=/tmp/rehearsal-1476/w14/evidence/C1.md.out
```

## [SIMULATED] session judgement of row C1: output 'run=1 status=completed conclusion=success\nexit=0' against the expected result 'exit=0' -> PASS

## [REAL] record.sh result --row C1  (00:56:45 UTC, 0.6s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh result --row C1 --file /tmp/rehearsal-1476/w14/evidence/C1.final.md --commit 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 --development integration --staging staging --release master
exit=0
```
POSTED C1 #102 PASS 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6
```

## [REAL] NEGATIVE TEST (expected refusal, not coverage): record.sh result with --commit the candidate while the evidence names the staging head (the mistake of the first development run)  (00:56:45 UTC, 0.0s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh result --row C1 --file /tmp/rehearsal-1476/w14/evidence/C1.final.md --commit cf32a2e2a234d3e77446703ef8a79f9004c5ce3d --development integration --staging staging --release master
exit=1
```
REFUSE bad_form: line 1 names a commit that does not start with --commit; nothing was posted.
```

## [REAL] NEGATIVE TEST (expected refusal, not coverage): record.sh result with evidence for an old staging head  (00:56:45 UTC, 0.1s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh result --row C1 --file /tmp/rehearsal-1476/w14/evidence/C1.stale-head.md --commit 3b2b27ca6761c3ce576f68ffb1208d0834b0b26d --development integration --staging staging --release master
exit=1
```
REFUSE stale_head: the result is for 3b2b27c but the staging branch (staging) is now at 957c3bb: run the row again on the live head; nothing was posted.
```

EXPECTED REFUSALS (negative tests): [REFUSE bad_form: line 1 names a commit that does not start with --commit; nothing was posted.] [REFUSE stale_head: the result is for 3b2b27c but the staging branch (staging) is now at 957c3bb: run the row again on the live head; nothing was posted.]; issue comments before 1, after 1 (nothing posted)

## [REAL] record.sh build (the evidence read into the record and the verdict)  (00:56:46 UTC, 2.7s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh build --parent 101 --commit cf32a2e2a234d3e77446703ef8a79f9004c5ce3d --development integration --staging staging --release master
exit=10
```
BUILD parent=#101 head=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 version=6.2.0 passes=1 of 3 fix_cycles=0 of 2
ROW C1 PASS CURRENT evidence=957c3bb issue=#102
ROW U1 MISSING CURRENT evidence=- issue=#103
ROW U2 MISSING CURRENT evidence=- issue=#104
ROW U3 MISSING CURRENT evidence=- issue=#105
ROW A1 MISSING CURRENT evidence=- issue=#106
ROW A2 MISSING CURRENT evidence=- issue=#107
ROW A3 MISSING CURRENT evidence=- issue=#108
ROW A4 MISSING CURRENT evidence=- issue=#109
ROW A5 MISSING CURRENT evidence=- issue=#110
ROW A6 MISSING CURRENT evidence=- issue=#111
SCORECARD v1
COVERAGE X selected=10 passed=1 failed=0 waived=0 missing=9
FINDINGS blocking_open=0 medium=0 note=0
VERDICT FAIL
REASON 9 rows MISSING: U1, U2, U3, A1, A2, A3, A4, A5, A6
RECORD
<!-- sc:release-testing record commit=957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6 decision=pending -->

```
scorecard: v1
commit: 957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6
version: 6.2.0
rows: [{"id":"C1","group":"X","safety":"yes","status":"PASS","evidence_commit":"957c3bb8e449007e7b5d1d044e7c313d2bb9fbb6","issue":102},{"id":"U1","group":"X","safety":"yes","status":"MISSING","evidence_commit":null,"issue":103},{"id":"U2","group":"X","safety":"yes","status":"MISSING","evidence_commit":null,"issue":104},{"id":"U3","group":"X","safety":"yes","status":"MISSING","evidence_commit":null,"issue":105},{"id":"A1","group":"X","safety":"yes","status":"MISSING","evidence_commit":null,"issue":106},{"id":"A2","group":"X","safety":"yes","status":"MISSING","evidence_commit":null,"issue":107},{"id":"A3","group":"X","safety":"yes","status":"MISSING","evidence_commit":null,"issue":108},{"id":"A4","group":"X","safety":"yes","status":"MISSING","evidence_commit":null,"issue":109},{"id":"A5","group":"X","safety":"yes","status":"MISSING","evidence_commit":null,"issue":110},{"id":"A6","group":"X","safety":"yes","status":"MISSING","evidence_commit":null,"issue":111}]
coverage: [{"group":"X","selected":10,"passed":1,"failed":0,"waived":0,"missing":9}]
passes: 1
findings: {"blocking_open":0,"medium":0,"note":0}
follow_up: none
waivers: []
fixes: []
verdict: FAIL
reasons: ["9 rows MISSING: U1, U2, U3, A1, A2, A3, A4, A5, A6"]
owner_decision: pending
decided_by: pending
decided_at: pending
```
```

## [READ] origin of /tmp/rehearsal-1476/w14/tmp/probe-checkout  (00:56:49 UTC, 0.0s)
$ git -C /tmp/rehearsal-1476/w14/tmp/probe-checkout config --get remote.origin.url
exit=0
```
https://github.com/IronbellyOrg/IronClaude.git
```

## [REAL, real checkout, offline] run-test.sh run --row A6  (11.2s)
$ bash /home/coder/workspaces/worktrees/IronClaude/issue-1476/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh run --row A6 --commit 6eb7ef272a96aff9bcd351c872b66d4ef25d7885 --staging staging --file /tmp/rehearsal-1476/w14/evidence-real/A6.md
exit=0
```
RAN A6 evidence=/tmp/rehearsal-1476/w14/evidence-real/A6.md outputs=/tmp/rehearsal-1476/w14/evidence-real/A6.md.out
```

## [SIMULATED session judgement] A6 against its expected result ('checkout at head exit=0' and 'exit=0'): PASS
============================== 78 passed in 2.11s ==============================

## [REAL, real checkout, offline] G04 Tier B: full clone  (0.0s)
$ bash -c [ "$(git rev-parse --is-shallow-repository)" = false ]; echo "full clone exit=$?"
exit=0
```
full clone exit=0
```

## [REAL, real checkout, offline] G04 Tier B: not root  (0.0s)
$ bash -c [ "$(id -u)" != 0 ]; echo "not root exit=$?"
exit=0
```
not root exit=0
```

## [REAL, real checkout, offline] G04 Tier B: the backtest tests that CI skips  (17.3s)
$ uv run pytest tests/troubleshoot/backtest -q -rs
exit=0
```
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1476
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 53 items

tests/troubleshoot/backtest/test_backtest_e1.py ..                       [  3%]
tests/troubleshoot/backtest/test_backtest_e2.py ..                       [  7%]
tests/troubleshoot/backtest/test_backtest_e3.py ..                       [ 11%]
tests/troubleshoot/backtest/test_backtest_e4.py ..                       [ 15%]
tests/troubleshoot/backtest/test_backtest_e5.py ..                       [ 18%]
tests/troubleshoot/backtest/test_backtest_status_separation.py ...       [ 24%]
tests/troubleshoot/backtest/test_catch_rate_aggregation.py .......       [ 37%]
tests/troubleshoot/backtest/test_catch_rate_schema.py .................. [ 71%]
.                                                                        [ 73%]
tests/troubleshoot/backtest/test_git_replay_integration.py ..            [ 77%]
tests/troubleshoot/backtest/test_git_replay_unit.py ....                 [ 84%]
tests/troubleshoot/backtest/test_path_resolution.py .                    [ 86%]
tests/troubleshoot/backtest/test_replay_executor.py ......               [ 98%]
tests/troubleshoot/backtest/test_waiver_regreen.py .                     [100%]

============================= 53 passed in 16.92s ==============================
```

G04 Tier B result: PASS (============================= 53 passed in 16.92s ==============================). Tier A of G04 (skill files of the installed candidate) and Step 3 (a session) are NOT run.

## [REAL, dry run, offline] e2e-install.sh --scenario U1 --dry-run
exit=0; first package install step of the plan: ['PLAN+ env -i HOME=/tmp/rt-install.057e99f0/u1/home PATH=/tmp/rt-install.057e99f0/u1/home/.local/bin:/tmp/rt-install.057e99f0/u1/shims:/usr/bin:/bin <LANG TERM PIPX_HOME PIPX_BIN_DIR GIT_TERMINAL_PROMPT> pipx install git+https://github.com/IronbellyOrg/IronClaude@6eb7ef272a96aff9bcd351c872b66d4ef25d7885']; result lines: ['RESULT: GREEN (dry run: nothing was installed)']
BLOCKER: the real run installs the candidate with `pipx install` (docs/testing/release/e2e-install.sh:275, function install_from), which resolves dependencies from the package index; offline there is no index and no wheelhouse, the script has no offline option, and `env -i` removes any offline pip setting. Not run, no pass claimed.

## [REAL, dry run, offline] e2e-install.sh --scenario U2 --dry-run
exit=0; first package install step of the plan: ['PLAN+ env -i HOME=/tmp/rt-install.33e02d86/u2/home PATH=/tmp/rt-install.33e02d86/u2/home/.local/bin:/tmp/rt-install.33e02d86/u2/shims:/usr/bin:/bin <LANG TERM PIPX_HOME PIPX_BIN_DIR GIT_TERMINAL_PROMPT> pipx install git+https://github.com/IronbellyOrg/IronClaude@cac7829277219766864fd123634a88aef2ce982c']; result lines: ['RESULT: GREEN (dry run: nothing was installed)']
BLOCKER: the real run installs the candidate with `pipx install` (docs/testing/release/e2e-install.sh:275, function install_from), which resolves dependencies from the package index; offline there is no index and no wheelhouse, the script has no offline option, and `env -i` removes any offline pip setting. Not run, no pass claimed.

## [REAL, dry run, offline] e2e-install.sh --scenario U3 --dry-run
exit=0; first package install step of the plan: ['PLAN+ env -i HOME=/tmp/rt-install.123fc159/u3/home PATH=/tmp/rt-install.123fc159/u3/home/.local/bin:/tmp/rt-install.123fc159/u3/shims:/usr/bin:/bin <LANG TERM PIPX_HOME PIPX_BIN_DIR GIT_TERMINAL_PROMPT> pipx install git+https://github.com/IronbellyOrg/IronClaude@6eb7ef272a96aff9bcd351c872b66d4ef25d7885']; result lines: ['RESULT: GREEN (dry run: nothing was installed)']
BLOCKER: the real run installs the candidate with `pipx install` (docs/testing/release/e2e-install.sh:275, function install_from), which resolves dependencies from the package index; offline there is no index and no wheelhouse, the script has no offline option, and `env -i` removes any offline pip setting. Not run, no pass claimed.

## [REAL, dry run, offline] e2e-install.sh --scenario A1 --dry-run
exit=0; first package install step of the plan: ['PLAN+ env -i HOME=/tmp/rt-install.0b65318c/a1/home PATH=/tmp/rt-install.0b65318c/a1/home/.local/bin:/tmp/rt-install.0b65318c/a1/shims:/usr/bin:/bin <LANG TERM PIPX_HOME PIPX_BIN_DIR GIT_TERMINAL_PROMPT> pipx install git+https://github.com/IronbellyOrg/IronClaude@cac7829277219766864fd123634a88aef2ce982c']; result lines: ['RESULT: GREEN (dry run: nothing was installed)']
BLOCKER: the real run installs the candidate with `pipx install` (docs/testing/release/e2e-install.sh:275, function install_from), which resolves dependencies from the package index; offline there is no index and no wheelhouse, the script has no offline option, and `env -i` removes any offline pip setting. Not run, no pass claimed.

## [REAL, dry run, offline] e2e-install.sh --scenario A2 --dry-run
exit=0; first package install step of the plan: ['PLAN+ env -i HOME=/tmp/rt-install.349246da/a2-foreign/home PATH=/tmp/rt-install.349246da/a2-foreign/home/.local/bin:/tmp/rt-install.349246da/a2-foreign/shims:/usr/bin:/bin <LANG TERM PIPX_HOME PIPX_BIN_DIR GIT_TERMINAL_PROMPT> pipx install git+https://github.com/IronbellyOrg/IronClaude@cac7829277219766864fd123634a88aef2ce982c']; result lines: ['RESULT: GREEN (dry run: nothing was installed)']
BLOCKER: the real run installs the candidate with `pipx install` (docs/testing/release/e2e-install.sh:275, function install_from), which resolves dependencies from the package index; offline there is no index and no wheelhouse, the script has no offline option, and `env -i` removes any offline pip setting. Not run, no pass claimed.

## [REAL, dry run, offline] e2e-install.sh --scenario A3 --dry-run
exit=0; first package install step of the plan: ['PLAN+ env -i HOME=/tmp/rt-install.17227d4d/a3-readonly/home PATH=/tmp/rt-install.17227d4d/a3-readonly/home/.local/bin:/tmp/rt-install.17227d4d/a3-readonly/shims:/usr/bin:/bin <LANG TERM PIPX_HOME PIPX_BIN_DIR GIT_TERMINAL_PROMPT> pipx install git+https://github.com/IronbellyOrg/IronClaude@6eb7ef272a96aff9bcd351c872b66d4ef25d7885']; result lines: ['RESULT: GREEN (dry run: nothing was installed)']
BLOCKER: the real run installs the candidate with `pipx install` (docs/testing/release/e2e-install.sh:275, function install_from), which resolves dependencies from the package index; offline there is no index and no wheelhouse, the script has no offline option, and `env -i` removes any offline pip setting. Not run, no pass claimed.

## [REAL, dry run, offline] e2e-install.sh --scenario A4 --dry-run
exit=0; first package install step of the plan: ['PLAN+ env -i HOME=/tmp/rt-install.1a11f95d/a4/home PATH=/tmp/rt-install.1a11f95d/a4/home/.local/bin:/tmp/rt-install.1a11f95d/a4/shims:/usr/bin:/bin <LANG TERM PIPX_HOME PIPX_BIN_DIR GIT_TERMINAL_PROMPT> GH_TOKEN=<fake len=36> ANTHROPIC_API_KEY=<fake len=36> pipx install git+https://github.com/IronbellyOrg/IronClaude@6eb7ef272a96aff9bcd351c872b66d4ef25d7885']; result lines: ['RESULT: GREEN (dry run: nothing was installed)']
BLOCKER: the real run installs the candidate with `pipx install` (docs/testing/release/e2e-install.sh:275, function install_from), which resolves dependencies from the package index; offline there is no index and no wheelhouse, the script has no offline option, and `env -i` removes any offline pip setting. Not run, no pass claimed.
