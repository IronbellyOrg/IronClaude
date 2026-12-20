# PR, git, worktrees, closeout, post-release

covers: cmd:pr-submit, cmd:git, cmd:worktrees, cmd:closeout, cmd:release-prep, cmd:release-pipeline, cmd:release, cmd:post-release, skill:sc-pr-submit-protocol, skill:sc-git-protocol, skill:sc-closeout-protocol, skill:sc-release-prep-protocol, skill:sc-release-pipeline-protocol, skill:sc-release-protocol, skill:sc-post-release-protocol

This file checks the commands and skills listed above. Read `README.md` first. In every step `~` and `superclaude` are those of the throwaway HOME where the candidate was installed. Push, merge, tag and release nothing, and write to no repository but a scratch one: every call below either stops before it reaches GitHub or is a person's step.

Covered by C1 (the CI `Tests` run on this commit, not rerun here): `tests/pr_submit/`, `tests/vcs/`, `tests/merged_pr_log/`, `tests/worktree_cleanup/`, `tests/skills/test_git_protocol.py`, `tests/skills/test_closeout_protocol.py`, `tests/skills/test_post_release_base_branch.py`, `tests/release_prep/`, `tests/skills/test_release_prep_protocol.py`, `tests/commands/test_release_prep_command.py`, `tests/commands/test_git_command.py`, `tests/commands/test_worktrees_command.py`, `tests/commands/test_closeout_command.py`.

Not run here: the field scans of RB2 of the 5.0.0 runbook (every pull request of a window, for its target repository and its push size). They need weeks of real use of a candidate, so they are not candidate tests.

## Steps

### Tier A - read-only checks of the installed candidate

#### skill: sc-pr-submit-protocol

Behaviour is tested through `cmd: pr-submit` (Tier C) and by the person's steps at the end of this file. This entry checks the installed command surface, the helper scripts and the argument checks of three scripts, none of which reaches `gh` or the network.

**Do:**

```bash
test -f ~/.claude/skills/sc-pr-submit-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-pr-submit-protocol/SKILL.md | grep -c '^name: sc:pr-submit-protocol'
grep -c 'Skill sc:pr-submit-protocol' ~/.claude/commands/sc/pr-submit.md
grep -c -F -e '`--monitor {0,1,2,3}` | 3 |' -e '`--max-rounds N` | 4 |' ~/.claude/commands/sc/pr-submit.md
grep -c -e '--yes' ~/.claude/commands/sc/pr-submit.md ~/.claude/skills/sc-pr-submit-protocol/SKILL.md
ls ~/.claude/skills/sc-pr-submit-protocol/scripts/
cd /tmp
bash ~/.claude/skills/sc-pr-submit-protocol/scripts/poll-augment-review.sh; echo "exit=$?"
bash ~/.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh; echo "exit=$?"
bash ~/.claude/skills/sc-pr-submit-protocol/scripts/retrigger-review.sh --pr abc; echo "exit=$?"
```

**Expected result:** `exit=0`, `1`, `1` or more, `2` (the monitor and rounds defaults are 3 and 4), two lines ending `:0` (`--yes` is gone), the eight script names, then three usage errors each with `exit=2`.

The eight names are `collect-conflict-evidence.sh`, `finish-merge.sh`, `poll-augment-review.sh`, `poll-ci-checks.sh`, `probe-merge.sh`, `reply-resolve-thread.sh`, `retrigger-review.sh` and `set-draft-state.sh`. The errors read `poll-augment-review: missing/invalid --pr <N>`, `poll-ci-checks: missing required --pr <N>` and `retrigger-review: invalid --pr value (must be a positive integer): abc`.

**Result:** (the runner fills this in)

#### Step 2 - the parser's defaults, bounds and head check (from D07 Steps 2 to 4, refreshed)

The 5.0.0 steps expect rounds 2 and cap 5. This release has rounds 4 and cap 6, so the commands are written out here.

**Do:**

```bash
PY="$(dirname "$(readlink -f "$(command -v superclaude)")")/python"
"$PY" -I -c 'from superclaude.pr_submit.fsm import parse_args as p; a=p([]); print(a.monitor, a.max_rounds, a.poll_interval, a.timeout, a.silence_timeout)'
"$PY" -I -c 'from superclaude.pr_submit.fsm import parse_args as p; p(["--max-rounds","6"]); print("six ok")' 2>&1 | tail -n 1
"$PY" -I -c 'from superclaude.pr_submit.fsm import parse_args as p; p(["--max-rounds","7"])' 2>&1 | tail -n 1
"$PY" -I -c 'from superclaude.pr_submit.fsm import parse_args as p; p(["--yes"])' 2>&1 | tail -n 1; echo "exit=${PIPESTATUS[0]}"
"$PY" -I -c 'from superclaude.pr_submit.fsm import pr_head_ok as h; s="a"*40; print(h("test/x", s, "test/x", s, False), h("d07-other", s, "test/x", s, False), h("test/x", s, "test/x", "b"*40, False), h("test/x", s, "test/x", s, True), h("test/x", s, "test/x", s, True, allow_cross_repo=True))'
"$PY" -I -c 'import superclaude.pr_submit.ci; print("ci ok")'
```

**Expected result:** `3 4 30 600 300`, `six ok`, `ValueError: --max-rounds hard cap is 6`, `sc:pr-submit: error: unrecognized arguments: --yes` with `exit=2`, `True False False False True`, `ci ok`.

**Result:** (the runner fills this in)

#### Step 4 - the CI-wait preflight (from D07 Step 4)

**Do:**

reuse: docs/testing/v5.0.0/user/D07-pr-submit.md Step 4 (Do block; the three script checks of that block are also in `skill: sc-pr-submit-protocol`, running them twice is harmless)

**Expected result:** a count of `1` or more for `--json`, then `ci ok`, then the three usage errors of `skill: sc-pr-submit-protocol`, each with `exit=2`.

If the `gh` help lacks `--json`, every `--monitor 1` to `3` run stops before it opens a pull request: that is a FAIL of the installed `gh`, not of the candidate; write which.

**Result:** (the runner fills this in)

#### skill: sc-git-protocol

Behaviour is tested through `cmd: git` (Tier C).

**Do:**

```bash
test -f ~/.claude/skills/sc-git-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-git-protocol/SKILL.md | grep -c '^name: sc:git-protocol'
grep -c 'Skill sc:git-protocol' ~/.claude/commands/sc/git.md
```

**Expected result:** `exit=0`, then `1`, then `1` or more.

**Result:** (the runner fills this in)

#### skill: sc-closeout-protocol

Behaviour is tested through `cmd: closeout` (Tier C). The skill ships helper scripts and templates.

**Do:**

```bash
test -f ~/.claude/skills/sc-closeout-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-closeout-protocol/SKILL.md | grep -c '^name: sc:closeout-protocol'
grep -c 'Skill sc:closeout-protocol' ~/.claude/commands/sc/closeout.md
test -d ~/.claude/skills/sc-closeout-protocol/scripts; echo "scripts exit=$?"
test -d ~/.claude/skills/sc-closeout-protocol/templates; echo "templates exit=$?"
```

**Expected result:** `exit=0`, then `1`, then `1` or more, then `scripts exit=0` and `templates exit=0`.

**Result:** (the runner fills this in)

#### skill: sc-post-release-protocol

Behaviour is tested through `cmd: post-release` (Tier C).

**Do:**

```bash
test -f ~/.claude/skills/sc-post-release-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-post-release-protocol/SKILL.md | grep -c '^name: sc:post-release-protocol'
grep -c 'Skill sc:post-release-protocol' ~/.claude/commands/sc/post-release.md
ls ~/.claude/skills/sc-post-release-protocol/templates
```

**Expected result:** `exit=0`, then `1`, then `2` or more, then the two templates `post-release-manifest.json` and `post-release-report.md` (the two hand-test guide templates were removed: release-testing owns the pre-tag test set).

**Result:** (the runner fills this in)

#### skill: sc-release-prep-protocol

Behaviour is tested through `cmd: release-prep` (Tier C). This entry only reads files.

**Do:**

```bash
test -f ~/.claude/skills/sc-release-prep-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-release-prep-protocol/SKILL.md | grep -c '^name: sc:release-prep-protocol'
grep -c 'Skill sc:release-prep-protocol' ~/.claude/commands/sc/release-prep.md
```

**Expected result:** `exit=0`, then `1`, then `1`.

**Result:** (the runner fills this in)

#### skill: sc-release-protocol

Behaviour is tested through `cmd: release` (Tier C). This entry only reads files.

**Do:**

```bash
test -f ~/.claude/skills/sc-release-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-release-protocol/SKILL.md | grep -c '^name: sc:release-protocol'
grep -c 'Skill sc:release-protocol' ~/.claude/commands/sc/release.md
test -x ~/.claude/skills/sc-release-protocol/scripts/release.sh; echo "exit=$?"
```

**Expected result:** `exit=0`, then `1`, then `1`, then `exit=0`.

**Result:** (the runner fills this in)

#### skill: sc-release-pipeline-protocol

**Do:**

```bash
test -s ~/.claude/skills/sc-release-pipeline-protocol/SKILL.md; echo "exit=$?"
test -s ~/.claude/skills/sc-release-pipeline-protocol/templates/result.md; echo "exit=$?"
```

**Expected result:** `exit=0` twice.

**Result:** (the runner fills this in)

### Tier B - none

There is no Tier B entry in this group: its tests run in CI (covered by C1), and the one run that needs a real pull request is a person's step in Tier C.

### Tier C - live session of the installed candidate

Set up once, then start one live interactive session in `$S` (never a headless run). The codegraph start hook is switched off so it adds no `.codegraph/` folder. The scratch folder has no `origin` remote, so nothing here can reach a pull request.

```bash
S=$(mktemp -d /tmp/rt-g06c.XXXXXXXX); echo "S=$S"
git -C "$S" init -q
printf 'one line of text\n' > "$S/notes.txt"
git -C "$S" add notes.txt && git -C "$S" -c user.name=rt -c user.email=rt@example.invalid commit -q -m fixture
export SUPERCLAUDE_CODEGRAPH_AUTOINIT=0
cd "$S"
```

After each entry, check the folder: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`.

#### cmd: pr-submit

`/sc:pr-submit` has no empty-call stop, so this entry gives it a value the parser refuses, at monitor level 0 (open nothing).

**Do:** in the live session, type:

```text
/sc:pr-submit --monitor 0 --max-rounds 7
```

**Expected result:** the run stops before it opens or attaches to any pull request, and `git status` prints nothing.

The stop names the rounds cap (`--max-rounds hard cap is 6`) or, if the command resolves the `origin` remote first, says the scratch folder has no `origin`. UNVERIFIED: which of the two comes first. Either is a pass; a pull request, a push or a `gh` write is a FAIL.

**Result:** (the runner fills this in)

#### cmd: git

**Do:** in the live session, type the bare command, then a refused operation:

```text
/sc:git
/sc:git push
```

**Expected result:** the bare call prints the status (the branch, no staged, unstaged or untracked paths); `push` prints the usage block and a message that names `/sc:pr-submit` for pushes and pull requests, and runs nothing.

`git status` of the scratch folder still prints nothing.

**Result:** (the runner fills this in)

#### cmd: worktrees

**Do:** in the live session, type the bare command:

```text
/sc:worktrees
```

**Expected result:** the usage block of the four verbs (`list`, `archive`, `retire`, `prune`) and a stop with nothing run; no worktree is listed, removed or written.

The command would otherwise run the cleanup script of the current checkout, which the scratch folder does not have: a stop for that reason is also a pass. `git status` prints nothing.

**Result:** (the runner fills this in)

#### cmd: closeout

**Do:** in the live session, type the bare command:

```text
/sc:closeout
```

**Expected result:** the usage block (`/sc:closeout <PR> [--issue <N>] [--dispatch <id>] [--handback-clear]`) and a stop with no write; no issue or task is touched.

`git status` prints nothing.

**Result:** (the runner fills this in)

#### cmd: release-prep

**Do:** in the live session, type the bare command (no version):

```text
/sc:release-prep
```

**Expected result:** the command loads its protocol skill and, with no version, only proposes one: it prints one last line of the form `RELEASE_PREP <WORD> ... next: <text>` and changes no file, so `git status` prints nothing. Do not give it a version: that would edit the five prep paths and open a pull request.

**Result:** (the runner fills this in)

#### cmd: release-pipeline

**Do:** in the scratch session, include the invalid argument. Never run the bare command here: it starts a release.

```text
/sc:release-pipeline invalid
```

**Expected result:** The command rejects the argument before activation. No checkout, GitHub write or workflow starts. `git status` stays clean.

**Result:** (the runner fills this in)

#### cmd: release

**Do:** in the live session, type the bare command (no version):

```text
/sc:release
```

**Expected result:** the usage block (`/sc:release <X.Y.Z> [--check]`) and a stop with no result block and no write. Do not give it a version: a real run reads the remote and, past the checks, merges and tags. `git status` prints nothing.

**Result:** (the runner fills this in)

#### cmd: post-release

**Do:** in the live session, type the bare command:

```text
/sc:post-release
```

**Expected result:** the command loads its protocol skill and stops because no `<version>` is given (a `drift` call takes none); the Required Input section of the command names the before-tag form (`--anchor <commit>`) and the `drift` form. Nothing is scanned or written, and `git status` prints nothing.

**Result:** (the runner fills this in)

#### Step 5 - real pull requests on a sandbox branch (from D07 Steps 5 to 13) [PERSON]

Only a person can do this: it opens real pull requests on a sandbox branch and needs the person's GitHub login, the Augment and Codex reviews and up to about 3 hours. The person replaces every branch name the 5.0.0 text types with the development branch of the repository, and runs `/sc:pr-submit --monitor 3` the way the project rule requires. Write nothing to the public upstream repository.

**Do:**

reuse: docs/testing/v5.0.0/user/D07-pr-submit.md Steps 5 to 13 (Do blocks)

**Expected result:** `--monitor 0` opens the pull request and does nothing else, a checkout that is not the pull request head stops with `pr_head_mismatch`, `--max-rounds 7` is refused, and the pull request is a draft until the final decision.

Differences from the 5.0.0 text: rounds default to 4 and the cap is 6 (Step 9 uses `--max-rounds 7`, not 6), the merge guard holds the pull request as a draft until the verified final decision (`--merge-guard draft` is the default at monitor 3), and `--frozen-head` reviews a pull request whose head must not change. The row stays `MISSING` until the person pastes the evidence.

**Result:** (the runner fills this in)
