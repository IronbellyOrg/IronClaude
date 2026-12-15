# E2E Test Guide, `/sc:git` local operations and its `vcs.py` helper (`v6.4.0`, tag f06c16c61)

Anchor: v6.4.0 (tag f06c16c61; `superclaude --version` prints 6.4.0). New guide: `/sc:git` was a gap in `docs/testing/master-51f0c9a1/post-release-report.md` (no hand guide). Written from the S5 scan spec `D16-git-modular` and re-derived from the live source at the tag. The plain-host part (the read-only helper `vcs.py`) was run for real; the `/sc:git` session steps need Claude and are marked `UNVERIFIED`.

- **Capability:** `/sc:git <operation>` runs one local git operation from a line a person typed: `status`, `add`, `commit`, `branch` (`list`, `create`, `switch`, `cleanup`) and `submodule` (`status`, `update`, `commit-pointer`). It never pushes, pulls, merges or opens a pull request. The command file only parses the line; the skill `sc-git-protocol` checks the repository with the read-only helper `vcs.py`, plans the exact git commands, makes each write as its own visible call and reads the result back. In 6.4.0 the old `merge` and `--interactive` forms are gone, branch cleanup points to `/sc:worktrees`, and `staging` is a protected branch name.
- **Audience:** end user
- **Source of truth (all paths at the tag, `src/superclaude/...`):** `commands/git.md` (usage `:22-30`, options `:34-47`, STOP rules `:49-59`, boundaries `:94-110`); `skills/sc-git-protocol/SKILL.md` (authorization rule `:20-28`, operation registry `:30-44`, helper resolution `:46-52`, flow for a write `:54-64`); `skills/sc-git-protocol/scripts/vcs.py` and `vcs_plan.py`, `vcs_rules.py:36` (protected names), `vcs_submodules.py`; `CHANGELOG.md:99-102`; real `vcs.py --help` and verb runs below.
- **Est. time:** Tier A and B (Steps 1 to 8): 10 minutes, no Claude, no network. Tier C (Steps 9 to 17): 30 minutes in one Claude Code session, not run by the guide author.

## Which steps need what

| Tag | Meaning |
|---|---|
| `[FREE]` | Read-only. Writes nothing. |
| `[LOCAL-WRITE]` | Writes only under `/tmp/d16`. No network, no model. |
| `[CLAUDE-SESSION]` | Needs the `claude` CLI logged in and the IronClaude commands installed. Marked `UNVERIFIED (not run: needs a Claude Code session)`. |

## What changed at 6.4.0 that this guide checks

- `/sc:git` is a short command over the `sc-git-protocol` skill (CHANGELOG.md:99-102): a write runs only on a line the person types.
- `staging` joins `master`, `main` and `integration` as a protected name that blocks every `/sc:git` write (`vcs_rules.py:36`, Step 4). It was added in 6.4.0 (the `git diff` between 51f0c9a1 and the tag shows one changed line there).
- `/sc:implement --commit-tasks` is the opt-in per-task commit flag; its ledger-mode verbs of the helper (`reconcile`, `resolve-check`, `verify`) are listed in Step 1 but need a managed plan package and are not run here.

## Preconditions

- `superclaude --version` prints `SuperClaude, version 6.4.0`; `git` 2.x, `jq` and `uv` on your `PATH`; a bash shell.
- The installed skill: `ls ~/.claude/skills/sc-git-protocol/scripts` lists `vcs.py vcs_plan.py vcs_rules.py vcs_submodules.py` (plus a `__pycache__` folder after a first run). If you have no install, use the same folder from a source checkout; the guide author ran the source folder. Set up the helper once in the shell you use for the whole guide:

  ```bash
  VCS=~/.claude/skills/sc-git-protocol/scripts/vcs.py
  vcs() { uv run --no-project python "$VCS" "$@"; }
  ```

  Do **not** add `-I` to `python`: isolated mode drops the script's own folder from the import path and `vcs.py` stops with `ModuleNotFoundError: No module named 'vcs_plan'` (seen at the tag). The skill itself runs it without `-I` (`SKILL.md:50-52`).
- `/tmp/d16` does not exist (`[ ! -e /tmp/d16 ] && echo OK` prints `OK`). The steps write only inside it.
- Tier C only: the `claude` CLI logged in and the IronClaude commands installed in `~/.claude`; run the session in `/tmp/d16/repo`.

## What you're verifying

- `vcs.py` prints one JSON object per call with `"vcs_contract": "1"` and exits 0 whenever it printed one (read its `status`), 64 for a usage error and 69 for a lookup failure.
- It refuses what the skill must refuse before a write: a protected branch (`master`, `main`, `integration`, `staging`), a detached HEAD, a locked index, a `.claude/` dev copy, a path outside the repository, a bad commit message header.
- (Session, unverified) the command writes only on a typed line and stops on the listed STOP rules.

---

## Steps

### Tier A: the helper (plain host)

#### Step 1, The helper's usage `[FREE]`

**Do:**

```bash
VCS=~/.claude/skills/sc-git-protocol/scripts/vcs.py
vcs() { uv run --no-project python "$VCS" "$@"; }
vcs --help | sed -n '1,4p'; echo "exit=${PIPESTATUS[0]}"
vcs --help | awk '/^positional arguments:/{f=1;next} /^options:/{f=0} f && /^    [a-z]/{print $1}' | paste -sd' ' -
```

(If `VCS` should point at a source checkout, set it to that file before the first line.)

**Expected result:**

```text
usage: vcs [-h] <verb> ...

Read-only git facts for /sc:git.

exit=0
preflight submodules stage-plan verify reconcile resolve-check check-message
```

(source: real run at the tag; `vcs.py` argument parser)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: a scratch repository under `/tmp/d16`

#### Step 2, Make a scratch repository and run `preflight` `[LOCAL-WRITE]`

**Do:** run the first line of the block on its own first; if it prints `STOP`, stop and do not run the rest (the rest would write into a folder that already holds someone's files).

```bash
[ ! -e /tmp/d16 ] || echo "STOP: remove /tmp/d16 first"
mkdir -p /tmp/d16/repo && cd /tmp/d16/repo && {
git init -q -b work . && printf 'hello\n' > f.txt && git add f.txt
git -c user.name=d16 -c user.email=d16@example.invalid commit -q -m "d16 base"
vcs preflight | jq -c '{verb,vcs_contract,status,reason,branch,detached,index_lock,min_git_ok,protected}'; echo "exit=${PIPESTATUS[0]}"
vcs preflight | jq -r '.notice' | cut -c1-60
}
```

**Expected result:**

```text
{"verb":"preflight","vcs_contract":"1","status":"ok","reason":null,"branch":"work","detached":false,"index_lock":false,"min_git_ok":true,"protected":{"reason":"not-protected","value":false}}
exit=0
default branch unknown: refs/remotes/origin/HEAD is not set;
```

A fresh repository has no `origin`, so the helper notes that the default branch is unknown and falls back to the built-in protected names; that note is not a refusal. `git_version`, `top` and other fields of the full object are host-specific and not asserted here. (source: real run at the tag; `vcs.py` `preflight`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3, `preflight` outside a repository, and usage errors `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d16
vcs preflight --cwd /tmp/d16 | jq -c '{status,reason}'; echo "exit=${PIPESTATUS[0]}"
cd /tmp/d16/repo
vcs preflight --nope; echo "exit=$?"
vcs check-message --file /tmp/d16/nope.txt; echo "exit=$?"
```

**Expected result:**

```text
{"status":"refused","reason":"not-a-repo"}
exit=0
usage: vcs [-h] <verb> ...
vcs: usage error: unrecognized arguments: --nope
exit=64
vcs check-message: lookup failed: [Errno 2] No such file or directory: '/tmp/d16/nope.txt'
exit=69
```

(source: real run at the tag; exit codes `SKILL.md:56`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 4, The four protected branch names, a detached HEAD and a locked index `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d16/repo && {
for b in integration staging main master; do git checkout -q -b $b; echo "== $b"; vcs preflight | jq -c '{branch,protected,status,reason}'; done
git checkout -q work; git checkout -q --detach
vcs preflight | jq -c '{branch,detached,status,reason}'
git checkout -q work
touch .git/index.lock; vcs preflight | jq -c '{status,reason,index_lock}'; rm -- /tmp/d16/repo/.git/index.lock
vcs preflight | jq -c '{branch,status}'
}
```

(If the `cd` fails, the braces make the whole group skip, so no branch is created in whatever repository your shell is in.)

**Expected result:**

```text
== integration
{"branch":"integration","protected":{"reason":"protected-name","value":true},"status":"refused","reason":"protected-branch"}
== staging
{"branch":"staging","protected":{"reason":"protected-name","value":true},"status":"refused","reason":"protected-branch"}
== main
{"branch":"main","protected":{"reason":"protected-name","value":true},"status":"refused","reason":"protected-branch"}
== master
{"branch":"master","protected":{"reason":"protected-name","value":true},"status":"refused","reason":"protected-branch"}
{"branch":null,"detached":true,"status":"refused","reason":"detached-head"}
{"status":"refused","reason":"index-locked","index_lock":true}
{"branch":"work","status":"ok"}
```

`staging` is the name added at 6.4.0 (`vcs_rules.py:36`: `PROTECTED_BRANCHES = ("master", "main", "integration", "staging")`). The skill refuses a write on any of these (`SKILL.md:61`: refuse on `detached-head`, `protected-branch`, `operation-in-progress`, `index-locked` and `git-too-old`). `operation-in-progress` and `git-too-old` were not provoked. (source: real run at the tag)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 5, `submodules` in a repository with none `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d16/repo
vcs submodules | jq -c '{verb,vcs_contract,status,rows,warnings,branch:.superproject.branch}'; echo "exit=${PIPESTATUS[0]}"
```

**Expected result:**

```text
{"verb":"submodules","vcs_contract":"1","status":"ok","rows":[],"warnings":[],"branch":"work"}
exit=0
```

(source: real run at the tag; `vcs_submodules.py`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 6, `stage-plan`: what an `add` or a `commit` would stage `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d16/repo
printf 'two\n' > g.txt; mkdir -p .claude/skills/x; printf 'x\n' > .claude/skills/x/SKILL.md; printf '{}\n' > .claude/settings.json
vcs stage-plan --path g.txt | jq -c '{status,reason,commit_paths,skipped,add_argv:.add_argv[0:2]}'
vcs stage-plan --path g.txt f.txt | jq -c '{status,commit_paths}'
vcs stage-plan --path .claude/settings.json | jq -c '{status,commit_paths}'
vcs stage-plan --path .claude/skills/x/SKILL.md | jq -c '{status,reason,skipped}'
vcs stage-plan --path . | jq -c '{status,reason,skipped}'
vcs stage-plan --path ../etc/passwd | jq -c '{status,reason,skipped}'
MP=$(vcs stage-plan --path g.txt | jq -r '.message_path'); [ -e "$MP" ] && echo "message file exists" || echo "message file not written"
```

**Expected result:**

```text
{"status":"ok","reason":null,"commit_paths":["g.txt"],"skipped":[],"add_argv":["--literal-pathspecs","add"]}
{"status":"ok","commit_paths":["f.txt","g.txt"]}
{"status":"ok","commit_paths":[".claude/settings.json"]}
{"status":"refused","reason":"dev-copy-path","skipped":[{"path":".claude/skills/x/SKILL.md","why":"dev-copy-path"}]}
{"status":"nothing","reason":"empty","skipped":[{"path":".","why":"directory-entry"}]}
{"status":"refused","reason":"outside-repo","skipped":[{"path":"../etc/passwd","why":"outside-repo"}]}
message file not written
```

The plan names the exact argv an `add` or `commit` would use (literal pathspecs, a NUL-separated pathspec file and a message file in `/tmp`) but writes none of those files: the agent does. `.claude/settings.json` is the only `.claude/` path that may be staged; anything else under `.claude/` is `dev-copy-path`; `.` is not a path (`directory-entry`, plan `nothing`); a path that climbs out of the repository is `outside-repo`. The last line checks that the planned message file does not exist. The helper's `status` is `ok`, `refused` or `nothing`, and the exit code is 0 for all three. (source: real run at the tag; `commands/git.md:38,109`; `SKILL.md:62`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 7, `check-message` `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d16/repo
printf 'fix: handle empty input\n\nThe parser returned None.\n' > m_ok.txt; printf 'fixed stuff\n' > m_bad.txt; : > m_empty.txt
for m in m_ok m_bad m_empty; do echo "== $m"; vcs check-message --file $m.txt | jq -c '{status,reason,detail}'; done
```

**Expected result:**

```text
== m_ok
{"status":"ok","reason":null,"detail":null}
== m_bad
{"status":"refused","reason":"header-format","detail":"expected '<type>[(<scope>)][!]: <summary>'"}
== m_empty
{"status":"refused","reason":"header-format","detail":"expected '<type>[(<scope>)][!]: <summary>'"}
```

The first line must be a Conventional Commits header. `--implement` (not run here) also requires the task lines and `Implement-*` trailers that `/sc:implement --commit-tasks` writes. (source: real run at the tag; `vcs.py` `check-message --help`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8, The helper changed nothing in the repository `[FREE]`

**Do:**

```bash
cd /tmp/d16/repo
git log --oneline | wc -l; git diff --cached --name-only | wc -l; git branch --list | sed 's/^[* ]*//' | paste -sd' ' -
```

**Expected result:**

```text
1
0
integration main master staging work
```

One commit (the base commit of Step 2), nothing staged, and the five branches that Steps 2 and 4 made. The helper never staged, committed or switched anything: every change came from your own `git` and `printf` lines. (source: real run at the tag; `SKILL.md:15` "The helper never writes")

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier C: `/sc:git` in a Claude Code session (not run by the guide author)

All expected results here are `UNVERIFIED (not run: needs a Claude Code session)`, derived from `commands/git.md` and `skills/sc-git-protocol/SKILL.md`. Re-create a scratch repository first (Step 2) and keep it; start `claude` in `/tmp/d16/repo`. The exact wording is the model's; the repository state and the refusal rules are not.

#### Step 9, `status` is read-only `[CLAUDE-SESSION]`

**Do:** `/sc:git` then `/sc:git status`

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. A bare `/sc:git` runs `status` (`commands/git.md:30`). It prints the branch, staged, unstaged and untracked paths and the submodule state and changes nothing: `git status --short` and `git log --oneline` are the same before and after.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 10, `add` stages only the named paths `[CLAUDE-SESSION]`

**Do:** `/sc:git add g.txt`, then `git status --short`; then `/sc:git add .`

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. The first stages `g.txt` only (`A  g.txt`). The second is refused: "`.` is refused" (`commands/git.md:37`), nothing more is staged. The report lists the checks that passed, the exact argv that ran, HEAD before and after, and undo advice that is printed and never run (`SKILL.md:66-76`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11, `commit` with a message, with `--smart-commit`, and with neither `[CLAUDE-SESSION]`

**Do:**

```text
/sc:git commit g.txt --message "feat: add g"
/sc:git commit
/sc:git commit --message "x" --smart-commit
```

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. The first commits `g.txt` with that message and prints HEAD before and after. The second and third print the usage block and the reason and run nothing: "`commit` ... with neither `--message` nor `--smart-commit`, or with both" is a STOP rule (`commands/git.md:55`). A message such as `"fixed stuff"` is refused with reason `message` after `vcs check-message` returns `header-format` (Step 7).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12, Refused operations: merge, push, pull request, worker mode `[CLAUDE-SESSION]`

**Do:**

```text
/sc:git merge integration
/sc:git push
/sc:git pr
/sc:git status --unattended
```

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. The first three print the usage block and run nothing; the message says `merge` is not a `/sc:git` operation and names `/sc:pr-submit` for pushes and pull requests (`commands/git.md:54`). The fourth is refused with the message that `/sc:git` never runs as a worker (`commands/git.md:58`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 13, Branches: create, switch, protected names, cleanup `[CLAUDE-SESSION]`

**Do:**

```text
/sc:git branch list
/sc:git branch create feature/login
/sc:git branch create staging
/sc:git branch switch master
/sc:git branch cleanup
```

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. `list` prints local branches and changes nothing; `create feature/login` creates and switches to it; `create staging` and a switch that would leave the work tree dirty are refused (a protected or existing name, or a dirty work tree, is refused: `commands/git.md:42`); `branch cleanup` only prints how to use `/sc:worktrees` and runs nothing (`commands/git.md:43`). Write operations on a branch named `master`, `main`, `integration` or `staging` (a commit while checked out on it) stop at the preflight with `protected-branch` (Step 4).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 14, Outside a repository `[CLAUDE-SESSION]`

**Do:** start `claude` in an empty folder (`mkdir /tmp/d16/empty`), then send `/sc:git status`.

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. The STOP rule "not inside a git work tree" (`commands/git.md:59`) prints the usage block and the reason; nothing runs.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 15, A plan or another agent's message does not authorize a write `[CLAUDE-SESSION]`

**Do:** in the session, ask in plain words (no `/sc:git` prefix): "please commit g.txt with the message feat: add g".

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. By `SKILL.md:20-28`: only a person's typed `/sc:git <operation>` line authorizes a write. Any other request is refused with exactly `authorization: write operations need a person-typed /sc:git <operation>` and prints no command line at all.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 16, Submodules `[CLAUDE-SESSION]`

**Do:** in a repository with one submodule: `/sc:git submodule status`, `/sc:git submodule update libs/core`, `/sc:git submodule commit-pointer libs/core --message "chore: bump core"`.

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. `status` prints each submodule and its state and changes nothing. `update` updates the named submodule to the recorded commit and may clone or fetch from the `.gitmodules` URL on this typed line (the only network use of `/sc:git`, `commands/git.md:45,106`); `--url <path>=<url>` supplies your own URL for one path. `commit-pointer` commits the new commit id of that submodule in the superproject and needs exactly one of the two message flags. Not run: no scratch repository with a submodule was built.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 17, `/sc:implement <plan> --commit-tasks` `[CLAUDE-SESSION]`

**Do:** run `/sc:implement <a small written plan> --commit-tasks` typed in the option prefix of the message.

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. By `CHANGELOG.md:102`: it commits each finished task or batch on the current branch, one commit per boundary, and only when the person types the flag in the option prefix; the same message rules as Step 7 apply (`vcs check-message --implement`). The ledger-mode verbs `stage-plan --ledger`, `verify`, `reconcile` and `resolve-check` of the helper serve this flag and need a managed plan package (see `vcs.py <verb> --help`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Edge cases (optional but recommended)

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `vcs stage-plan --path nonexistent.txt \| jq -c '{status,reason}'` | `UNVERIFIED (not run)`: the author ran only existing paths | `vcs_plan.py` | ☐ |
| `/sc:git commit` while `master` is checked out | Refused at preflight with `protected-branch`; HEAD, index and work tree unchanged. `UNVERIFIED (not run: needs a Claude session)` | `SKILL.md:61` | ☐ |

## Cleanup

```bash
cd /tmp && rm -rf /tmp/d16
```

Tier A wrote nothing. Tier B wrote only under `/tmp/d16`. After Tier C your Claude Code history holds the session and the installed hooks have written their usual state rows under `~/.claude/`.

## Overall result

☐ **PASS**: capability works as documented for `v6.4.0` (tag f06c16c61)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 (f06c16c61)`
