# Sysop E2E Test Guide: release testing, `/sc:release-testing` and its three scripts (v6.4.0)

Anchor: v6.4.0 (tag f06c16c61)

- **Capability:** `/sc:release-testing [--commit <sha>] [--team <path>]` is the owner's "promote now". It puts one development commit on the staging branch through a pull request pinned to that commit, files one parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts each result as evidence, loops fixes (at most 2 fix cycles), then builds the Release Candidate Record and its verdict, asks the owner for go or no-go in chat and posts it. Three scripts do every write: `promote.sh` (`check`, `run`, `merge`), `file-tests.sh` (`propose`, `open`, `rows`) and `record.sh` (`result`, `build`, `post`, `check`). The catalogue `templates/catalogue.md` lists the 31 tests.
- **Audience:** the release owner or the orchestrator acting for them (a person, never a worker session).
- **Supersedes:** nothing. No guide in `docs/testing/master-51f0c9a1/` covers it; the command, skill and scripts are new since that anchor.
- **Gate:** operator-only. The gate is mixed:
  - The command is on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:24`; `src/superclaude/commands/release-testing.md:21`). A worker follows that rule; no code stops it.
  - Wave 0 stops with `E-NO-ROLE` (no `.github/branch-roles.conf`, or a role key missing), `E-GH-AUTH` (`gh auth status` fails) or `E-NO-JQ` (`jq` missing) before any write (`src/superclaude/skills/sc-release-testing-protocol/SKILL.md:39,79-81`). Rules of the skill, run by a Claude session.
  - Code gates in the scripts: the three branch roles are required arguments with no default (`promote.sh:79-87,111-125`); `origin` must give a GitHub `owner/repo` (`promote.sh:172-182`); the staging branch must exist on `origin` (`promote.sh:262-274`); a result for a safety row is never waived (`record.sh:35-37` header, `check_safety_floor` at `record.sh:396`); GO is refused over a `FAIL` verdict (`record.sh:994-996`); a record comment that was edited is refused by `check` (`record.sh:157-161`).
  - GitHub itself: the scripts never approve a pull request and have no bypass, so the promotion and fix pull requests need a person to approve or merge them (`promote.sh:36-41`; `SKILL.md:31`).
- **Source of truth:** `src/superclaude/commands/release-testing.md`; `src/superclaude/skills/sc-release-testing-protocol/` (`SKILL.md`, `refs/promote.md`, `refs/run.md`, `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/catalogue.md`, `templates/result.md`). All paths and line numbers are at tag v6.4.0 (commit f06c16c61). Installed copy: `~/.claude/skills/sc-release-testing-protocol/`.
- **Est. time:** Part A 10 minutes. Part B several hours (it runs the whole test catalogue).

## What needs what

| Part | Needs | Writes |
|---|---|---|
| A, steps 1 to 6 | `bash`, `git`, `jq`, a checkout of this repository at v6.4.0; steps 4 and 6 read the public fork over the network (no login) | only inside one throwaway folder under `/tmp` |
| B, steps 7 to 14 | a Claude Code session (model use), `gh` signed in, a GitHub repository you own that has a development branch and a staging branch, and (for the full run) the issue type `Task`, the label `enhancement` and the project fields the issue helper sets | issues, pull requests, comments and merges on that repository |

Every Part B expected result is marked `UNVERIFIED (not run: needs <x>)`. The author ran Part A only (on 2026-12-15).

## Overlap with the release catalogue

Do not repeat these rows of `docs/testing/release/`:

- `skill: sc-release-testing-protocol` (G01:57-75): file presence and the `Skill sc:...` line.
- `cmd: release-testing` (G01:176-192): types `--commit not-a-hex-value` in a live session and expects the usage block, no skill load, no `gh` call and a clean `git status`. Step 7 cites it and adds the other stop forms.
- The behaviour of the command with good arguments is "covered by C1" (`tests/commands/test_release_testing_command.py`, `tests/skills/test_release_testing_*.py`): a test run, not a hand run.

This guide adds the three scripts run by hand with real output, the refusal order, the catalogue facts, and the live promotion, record and handoff.

## Preconditions

- `superclaude --version` prints `SuperClaude, version 6.4.0`.
- `git` is 2.38 or newer (`promote.sh` refuses with `git_old` otherwise: `promote.sh:156-169`).
- **Privilege/gate satisfied:** Part A needs none. Part B needs `gh auth status` to succeed for an account that can open issues, open and merge pull requests and read collaborators on your repository, and a person who can approve or merge the promotion pull request by hand.
- **Safety.**
  - Part A runs each script in a throwaway folder with an empty environment, a throwaway `HOME` and no `gh` login. Every GitHub read fails closed with a `REFUSE gh_failed` or `RECORD refuse why=unreadable` line. Steps 4 and 6 run `git fetch --quiet --no-tags origin` in the throwaway clone only (`promote.sh:260`).
  - `file-tests.sh open`, `promote.sh run` and `promote.sh merge`, and `record.sh result` and `record.sh post`, are the writers. Part A runs only their argument checks and their `no_origin` refusal.
  - Never run Part B against a repository you do not own. It opens issues and merges pull requests.

### Setup (once, keep this terminal open)

```bash
R=/absolute/path/to/your/checkout/of/v6.4.0
T=$(mktemp -d /tmp/e16.XXXXXX) && [ -n "$T" ] && echo "$T"
mkdir -p "$T/home" "$T/empty" && git init -q "$T/empty"
git clone -q --no-hardlinks "$R" "$T/clone"
S="$T/clone/src/superclaude/skills/sc-release-testing-protocol"
RO="--development integration --staging staging --release master"
run() { (cd "${CWD:-$T/empty}" && env -i HOME="$T/home" PATH="/usr/local/bin:/usr/bin:/bin" GIT_TERMINAL_PROMPT=0 bash "$@"; echo "exit=$?"); }
```

`"$T/empty"` is a repository with no remote, so a script reaches its `origin` test without any network. Set `CWD="$T/clone"` where a step says so.

## What you're verifying

- Each script checks its arguments first, exits 2 with a usage block on stderr, and names the bad or missing argument.
- With no usable `origin` or no GitHub login, each script refuses with one `REFUSE <token>: <advice>` line, exit 1, and writes nothing.
- The catalogue has the 31 rows the skill names and the three scripts are executable.
- With a login, the live run follows the waves: promote, file and run, fix loop, record, handoff to `/sc:release`.

---

## Part A: no Claude session, no GitHub login

### Step 1: The files ship and the scripts are executable

**Do:**

```bash
ls "$S"
ls -l "$S/scripts"
grep -cE '^\| *(G[0-9]{2}|C1|B1|U[0-9]|A[0-9]|P1|R1) ' "$S/templates/catalogue.md"
awk -F'|' '/^\| *(G[0-9]{2}|C1|B1|U[0-9]|A[0-9]|P1|R1) /{gsub(/ /,"",$2); gsub(/ /,"",$7); if ($7=="yes") printf "%s ", $2}' "$S/templates/catalogue.md"; echo
```

**Expected result:**

- `ls "$S"`: `SKILL.md  refs  scripts  templates`.
- `ls -l`: `file-tests.sh`, `promote.sh`, `record.sh`, each with mode `-rwxr-xr-x` (git mode 100755 at the tag).
- the count prints `31`: 18 group rows `G01` to `G18` plus `C1 B1 U1 U2 U3 A1 A2 A3 A4 A5 A6 P1 R1` (the README of the catalogue says the same: `docs/testing/release/README.md:5`).
- the last line prints the safety rows, `C1 U1 U2 U3 A1 A2 A3 A4 A5 A6`. A failure of one of these is always Blocking and is never waived (`refs/run.md:18`).

Source: `git ls-tree -r v6.4.0` on the skill folder; `templates/catalogue.md` header and rows; real run on 2026-12-15.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 2: Argument errors (exit 2, usage on stderr)

**Do:**

```bash
run "$S/scripts/promote.sh"
run "$S/scripts/promote.sh" bogus
run "$S/scripts/promote.sh" check
run "$S/scripts/promote.sh" check --commit zz --development d --staging s --release r
run "$S/scripts/promote.sh" check --commit abc1234 --development d --staging s
run "$S/scripts/promote.sh" check --commit abc1234 --development -x --staging s --release r
run "$S/scripts/promote.sh" check --commit abc1234 --pr 3 $RO
run "$S/scripts/promote.sh" run --parent x --commit abc1234 $RO
run "$S/scripts/file-tests.sh"
run "$S/scripts/file-tests.sh" propose $RO
run "$S/scripts/file-tests.sh" propose --commit abc1234 $RO --team -x
run "$S/scripts/file-tests.sh" open --commit zz $RO
run "$S/scripts/file-tests.sh" rows --commit abc1234 $RO
run "$S/scripts/record.sh"
run "$S/scripts/record.sh" check --staging staging
run "$S/scripts/record.sh" check --staging staging --repo o/r --head zz
run "$S/scripts/record.sh" post $RO
run "$S/scripts/record.sh" post --decision MAYBE $RO
run "$S/scripts/record.sh" result --row g3 --file x --commit abc1234 $RO
run "$S/scripts/record.sh" result --row G03 --commit abc1234 $RO
```

**Expected result:** every command exits 2. The first line of stderr, in order:

| Command | First line |
|---|---|
| `promote.sh` | `promote.sh: a subcommand is needed (check, run or merge)` |
| `promote.sh bogus` | `promote.sh: unknown subcommand: bogus` |
| `promote.sh check` | `promote.sh: missing --commit` |
| `... --commit zz ...` | `promote.sh: --commit needs a commit sha (7 to 40 hex digits)` |
| `... --release` left out | `promote.sh: missing --release` |
| `--development -x` | `promote.sh: the value of --development is not a branch name` |
| `check ... --pr 3` | `promote.sh: --pr is not an option of check` |
| `run --parent x` | `promote.sh: --parent needs an issue or pull request number` |
| `file-tests.sh` | `file-tests.sh: a subcommand is needed (propose, open, rows)` |
| `file-tests.sh propose` with no `--commit` | `file-tests.sh: missing --commit` |
| `--team -x` | `file-tests.sh: --team needs a file path` |
| `open --commit zz` | `file-tests.sh: --commit needs a commit sha (7 to 40 hex digits)` |
| `rows` with no `--parent` | `file-tests.sh: missing --parent` |
| `record.sh` | `record.sh: a subcommand is needed (result, build, post, check)` |
| `record.sh check --staging staging` | `record.sh: missing --repo` |
| `--head zz` | `record.sh: --head needs a 40-digit lowercase hex commit sha` |
| `post` with no `--decision` | `record.sh: missing --decision` |
| `--decision MAYBE` | `record.sh: --decision needs GO or NO-GO` |
| `--row g3` | `record.sh: --row needs a catalogue row id (for example G03 or A4)` |
| `result` with no `--file` | `record.sh: missing --file` |

After the first line, each prints that script's usage block: `promote.sh` three lines (`check`, `run`, `merge`), `file-tests.sh` three (`propose`, `open`, `rows`), `record.sh` four (`result`, `build`, `post`, `check`). The three role arguments have no default, so leaving one out is always a usage error (`promote.sh:79-87`).

Source: `promote.sh:79-153,673-685`; `file-tests.sh:193-265,1266-1278`; `record.sh:254-325,1131-1143`; real run on 2026-12-15 (the catalogue row G01:176 never reaches these scripts, so there is no overlap).

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 3: Refusals when `origin` is missing or is not GitHub

**Do:**

```bash
run "$S/scripts/promote.sh" check --commit abc1234 $RO
run "$S/scripts/promote.sh" merge --pr 3 $RO
run "$S/scripts/file-tests.sh" propose --commit abc1234 $RO
run "$S/scripts/file-tests.sh" rows --parent 5 --commit abc1234 $RO
run "$S/scripts/record.sh" check --staging staging --repo o/r --head aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
run "$S/scripts/record.sh" build $RO
CWD="$T/clone" run "$S/scripts/promote.sh" check --commit abc1234 $RO
CWD="$T/clone" run "$S/scripts/record.sh" check --staging staging --repo o/r --head aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
```

**Expected result:** all exit 1. In the empty repository (no remote):

```text
REFUSE no_origin: this checkout has no remote named origin
```

for the `promote.sh`, `file-tests.sh` and `record.sh build` lines. `record.sh check` is different: it must always print one `RECORD ...` line, so a refusal becomes

```text
RECORD refuse why=unreadable
record.sh check: no_origin: this checkout has no remote named origin
```

(the first line on stdout, the detail on stderr). In the clone, whose `origin` is a local path, the text changes to `cannot read a GitHub owner/repo from the URL of origin`. `promote.sh` runs its git-version test before this, so a git older than 2.38 gives `REFUSE git_old` first.

Source: `promote.sh:172-188`; `file-tests.sh:267-277`; `record.sh:1080-1084` (every refusal of the shared helpers is `unreadable` in `check`); real run on 2026-12-15.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 4: Refusals when `origin` is the fork and `gh` has no login

This step needs a network read of the public fork. It fetches into the throwaway clone.

**Do:**

```bash
git -C "$T/clone" remote set-url origin https://github.com/IronbellyOrg/IronClaude
CWD="$T/clone" run "$S/scripts/promote.sh" check --commit f06c16c $RO
CWD="$T/clone" run "$S/scripts/file-tests.sh" propose --commit f06c16c $RO
CWD="$T/clone" run "$S/scripts/record.sh" check --staging staging --repo IronbellyOrg/IronClaude --head f06c16c616e3ad767b18319465cbd1cb9be7d78c
```

**Expected result:** all exit 1, and none writes anything:

```text
REFUSE gh_failed: gh api repos/IronbellyOrg/IronClaude/git/ref/heads/staging failed: To get started with GitHub CLI, please run:  gh auth login
...
REFUSE gh_failed: gh api user failed
RECORD refuse why=unreadable
record.sh check: gh_failed: gh api user failed
```

The first line of `promote.sh check` carries the `gh` message text, which is gh's own and can differ between gh versions; check the start (`REFUSE gh_failed: gh api repos/IronbellyOrg/IronClaude/git/ref/heads/staging failed:`). `promote.sh check` got past the git-version test, the origin test and the fetch, then failed at its first GitHub read (`promote.sh:260-271`). `file-tests.sh propose` and `record.sh check` fail at `gh api user` (the running login is read first).

Source: `promote.sh:256-271`; `file-tests.sh:515-522`; `record.sh:1074-1086`; real run on 2026-12-15.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 5: The six refusals of `check`, in order (from code)

`promote.sh check --commit <C> ROLES` changes no remote and no ref. With a login it makes exactly these tests, in this order, and the first one that fails prints one line and exits 1; a pass prints `CHECK_OK commit=<40 hex> version=<V> tree=<40 hex>` and exits 0.

**Do:** read the table; run `promote.sh check` only in step 12 with a login.

**Expected result (FROM CODE, not run: needs a GitHub login):**

| Order | Token | Fires when | Source |
|---|---|---|---|
| 0 | `gh_failed` | the fetch fails, a GitHub read fails, or `merge-tree` fails | `promote.sh:260,270,287,297,303` |
| 1 | `no_staging` | the staging branch is not on `origin` (GitHub answers 404) | `promote.sh:263-274` |
| 2 | `not_on_development` | `C` is not a commit of `origin/<development>` | `promote.sh:249-279` |
| 3 | `already_on_staging` | `C` is already an ancestor of `origin/<staging>` | `promote.sh:282-288` |
| 4 | `version_not_ready` | `pyproject.toml` has no version; `__init__.py` or the changelog disagree with it; the tag `v<version>` already exists; or `[Unreleased]` still holds entries. The advice names the `/sc:release-prep` command to run | `promote.sh:205-246` |
| 5 | `staging_differs` | merging `C` into staging would conflict or give a tree other than the tree of `C` | `promote.sh:296-308` |
| 6 | `release_not_contained` | `origin/<release>` is not an ancestor of `C` | `promote.sh:311-312` |

These match the table in `refs/promote.md:9-16` (which counts `no_staging` to `release_not_contained` as "the six refusals").

**What the real fork would answer today (2026-12-15).** `git ls-remote --heads https://github.com/IronbellyOrg/IronClaude` lists `refs/heads/integration` and `refs/heads/master` and no `refs/heads/staging`. With a login, `promote.sh check --commit f06c16c $RO` is therefore expected to print `REFUSE no_staging: origin has no staging branch (staging): create it (the staging branch is a prerequisite of this skill), then run again.` and exit 1. This is the expected state until the owner creates the staging branch; it is not a defect. `UNVERIFIED as a run (not run: needs a GitHub login)`; the branch listing is verified.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 6: Nothing was written to your checkout

**Do:**

```bash
git -C "$T/clone" status --short
git -C "$T/clone" branch -a | grep -c promote- || true
git -C "$R" status --short | head -3
```

**Expected result:** the clone's `status --short` prints nothing; no `promote-*` branch exists (`0`); your own checkout shows only the changes you made yourself. The `check` and argument paths of Part A make no bookmark branch, no worktree and no comment (`promote.sh:36-41`: only `run` writes).

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

---

## Part B: needs a Claude Code session, GitHub, and a repository you own

Use a repository you own that has the development and staging branches named in `.github/branch-roles.conf` and the release prep already merged (E15). The skill takes `<R>` from the URL of `origin` only. Every expected result below comes from the command file, the skill, its refs and the script headers; none was run by the author.

### Step 7: The usage stops of the command

**Do:** type each, one per turn, in a session started in your checkout:

```text
/sc:release-testing --commit not-a-hex-value
/sc:release-testing --x
/sc:release-testing --team --x
/sc:release-testing extra
/sc:release-testing --commit
/sc:release-testing --commit abc1234 --commit def5678
```

**Expected result:** `UNVERIFIED (not run: needs a Claude session)`. Each prints the usage block (`/sc:release-testing [--commit <sha>] [--team <path>]`) and stops with no write and no skill load (`release-testing.md:40-42`). The first is exactly catalogue row G01:176-192; the others are the remaining stop forms: an unknown flag, a `--team` whose value starts with a dash, an argument that is not a flag, a flag with no value, a repeated flag.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 8: Wave 0 stops

**Do:** in three sessions, remove the cause and type `/sc:release-testing`: (a) rename `.github/branch-roles.conf`; (b) log `gh` out; (c) run with `jq` off the `PATH`. Put each cause back before the next session and when you finish: for (a) rename the file back (`git status` must show `.github/branch-roles.conf` unchanged), for (b) run `gh auth login` again and check `gh auth status` succeeds, for (c) restore the `PATH`. Do (a) in a throwaway clone, not in a checkout you work in.

**Expected result:** `UNVERIFIED (not run: needs a Claude session)`. Each ends with the result block, `status: stopped`: (a) STOP `E-NO-ROLE`, saying what to add, never guessing a branch name; (b) STOP `E-GH-AUTH`; (c) STOP `E-NO-JQ`. Nothing else is done (`SKILL.md:39,79-81`).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 9: Propose, the one assignee question, and open

**Do:** type `/sc:release-testing --commit <a development commit that has release prep merged>`.

**Expected result:** `UNVERIFIED (not run: needs GitHub, a Claude session and a staging branch)`. From the skill (`SKILL.md:40-43`) and the `file-tests.sh` header:

1. `file-tests.sh propose` (read-only) prints, one per line: the `CHECK_OK` line of `promote.sh check` or its `REFUSE` line; `TEAM ok <path>`, `TEAM missing <path>` or `TEAM invalid <reason>`; `ASSIGN parent <login|none> <reason>` and one `ASSIGN <row> <login|none> <reason>` per catalogue row; and, when the team file is missing or invalid, `COLLAB <login>` for each collaborator with push permission. If an open parent already holds the confirmed assignee block it prints `ASSIGNEES confirmed P=<n>` and nothing else.
2. The skill asks the owner one question: a table of group or row, proposed person and reason, and three answers (Yes, Change, Unassigned). It asks nothing on `ASSIGNEES confirmed`.
3. `file-tests.sh open` writes the one parent issue `[RELEASE TEST] candidate <sha7>` (type `Task`, label `enhancement`, High priority, Complex), runs the issue helper for each setting and prints `PARENT <P> X=<X> state=new` (or `state=open` on a rerun) as its last line, exit 0. Any setting the helper could not make prints `UNSET parent <item>: <reason>` first and the exit is 1. On a repository without the issue type, the label or the project fields the run stops (`REFUSE gh_failed` before the write for the type and label; `UNSET` lines for project fields).
4. A second parent for another commit refuses `candidate_open P=<P> X=<X>`; two open parents refuse `candidate_open` naming both (`file-tests.sh` header).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 10: Promotion

**Do:** let the skill run `promote.sh run --parent <P> --commit <X> ROLES` (with the values from the `PARENT` line of step 9).

**Expected result:** `UNVERIFIED (not run: needs GitHub and a person to approve a pull request)`. From the script header and `refs/promote.md`:

- One line per step (`done <step> ...`, `already_final <step> ...`), then one of `NEXT open_pr` (the skill then runs the `cd` line and the `/sc:pr-submit --monitor 3 --frozen-head ...` line that follow it), `WAITING needs_approval pr=<n>` (exit 1; the skill names the pull request to the owner: a person approves or merges it by hand) or `PROMOTED commit=<M> source=<X> pr=<n>` (exit 0).
- A refusal ends the run with one line: `checks_not_green`, `pr_head_moved` or `tree_differs` (`refs/promote.md:22-26`). After `tree_differs` the promotion pull request is already merged and nothing here undoes it; the owner decides (a revert pull request into staging).
- A rerun is safe: it reads first and writes once (`promote.sh:36-41`; `refs/promote.md:20`). The bookmark branch `promote-<sha7>` and its temporary checkout stay on `NEXT open_pr`, `WAITING needs_approval`, `checks_not_green` and `pr_head_moved`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 11: Rows, evidence and the fix loop

**Do:** let the skill run `file-tests.sh rows` and the rows, then post results with `record.sh result`.

**Expected result:** `UNVERIFIED (not run: needs GitHub, a Claude session and, for the `live` rows, an interactive session)`.

- `file-tests.sh rows` prints `ROWS filed=<n> exists=<n> orphan=<n> unset=<n>`; exit 1 when `orphan` or `unset` is not 0 (`file-tests.sh:1257-1258`).
- `record.sh result --row <id> --file <f> --commit <40 hex> ROLES` accepts a file whose first line is `RESULT <id> <40 hex> PASS|FAIL|SKIP` and posts one comment `POSTED <id> #<n> <PASS|FAIL|SKIP> <40 hex>`. Its refusals, in order: `bad_form`, `safety_floor`, `secret_found`, `stale_head`, `pass_cap`, then `no_parent`, `candidate_open`, `no_row`, `scan_failed` (`record.sh:21-65`). `stale_head` means the commit is not the live head of the staging branch; `pass_cap` means a fourth head.
- A `FAIL` row is a Blocking finding: it becomes a bug issue and a fix pull request into staging, merged by `promote.sh merge --pr <n> ROLES`, which prints `WAITING needs_approval pr=<n>` (exit 1) or `MERGED pr=<n> commit=<M> head=<sha>`, or `already_final merge pr=<n> commit=<M>` for one a person merged; it refuses `gh_failed` when the pull request does not go into the staging branch (`promote.sh:660-666`).
- At most 2 fix cycles (3 passes); never a fourth pass (`refs/run.md:42`; `SKILL.md:46`). The cap sentence printed by `record.sh build` on `ESCALATE` reads "A review loop (review, fix, re-review) runs at most 2 fix cycles (3 reviews), then escalate to the user with the open blocking findings; never run a fourth review and never pass open blocking findings." (`record.sh:248`; see gap 1).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 12: The record, the owner's go or no-go, and the handoff

**Do:** let the skill run `record.sh build ROLES`, answer go or no-go in chat, then `record.sh post --decision GO|NO-GO ROLES`, then the check the skill prints.

**Expected result:** `UNVERIFIED (not run: needs GitHub and a Claude session)`.

- `build` writes nothing on GitHub. It prints `BUILD parent=#<P> head=<sha> version=<v> passes=<n> of 3 fix_cycles=<n> of 2`, one `ROW <id> <PASS|FAIL|WAIVED|MISSING> <CURRENT|RERUN> evidence=<sha7|-> issue=<#n|->` per row, `SCORECARD v1`, `COVERAGE` lines, `FINDINGS blocking_open=<n> medium=<n> note=<n>`, `VERDICT <PASS|FAIL>` and the record. Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE (`record.sh:96-113`).
- `post --decision GO` over a verdict that is not PASS prints `REFUSE not_pass` and posts nothing; `NO-GO` is always allowed (`record.sh:994-996`). A repeated post for the same head and decision prints `already_final record ...`.
- After `POSTED record`, the skill runs `record.sh check --staging <staging> --repo <R> --head <40 hex>`. It prints one line: `RECORD ok commit=<sha> version=X.Y.Z parent=<n>` (exit 0) or `RECORD refuse why=<none|head_moved|not_go|unreadable>` (exit 1). `none` means no open parent or no record comment; `head_moved` means the staging head differs from the record; `not_go` means the verdict is not PASS or the owner did not say GO; `unreadable` means two parents, an edited record comment, a record that is not exactly the template, or a failed read (`record.sh:152-169`).
- The result block ends with `next: /sc:release X.Y.Z` only after `RECORD ok`; otherwise `next: none` (`release-testing.md:54`; `SKILL.md:73`). That one line is what `/sc:release` runs before it merges (E17 steps 7 and 11; `refs/run.md:59-80`).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 13: Resume, and the cases the skill stops on

**Do:** interrupt a run after step 9, type `/sc:release-testing` again, then try a different `--commit` while the parent is open.

**Expected result:** `UNVERIFIED (not run: needs GitHub and a Claude session)`. The open parent is the only lock and state (`release-testing.md:21`): the same command resumes. A different `--commit` refuses `candidate_open P=<P> X=<X>`; to resume run the same script again with `--commit <X>`, or drop the candidate on the owner's word with the four commands of `refs/promote.md:30-37` (there is no flag). `UNSET` or `orphan` lines stop the skill until a person fixes them; `ESCALATE` stops the loop with the open Blocking findings; waivers rest on the owner's own quoted words and a safety row is never waived (`refs/run.md:44-49`).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 14: A worker is refused this command

**Do:** with an Orca coordinator you control, create a Task whose brief has a line `Command: /sc:release-testing` and start a worker on it.

**Expected result:** `UNVERIFIED (not run: needs Orca and a live worker)`. The command is on the never-as-worker list (case 3): the worker runs nothing, writes no contract and sends `worker_done --outcome failed` with a body starting `guard refused:` (`WORKER-CONTRACT.md:16,20,24`).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

---

## Negative / gate check

| Try this (without the right setup) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| Any script with a role argument left out | usage error, exit 2 (no default branch name) | `promote.sh:151` | ☐ |
| `promote.sh check` in a repo with no remote | `REFUSE no_origin`, exit 1 | `promote.sh:174` | ☐ |
| `record.sh check` with no usable `origin` | `RECORD refuse why=unreadable`, exit 1, detail on stderr | `record.sh:1080-1084` | ☐ |
| `promote.sh check` with `gh` not logged in | `REFUSE gh_failed: gh api ... failed: ...`, exit 1 | `promote.sh:263-271` | ☐ |
| `promote.sh merge --pr <n>` for a pull request that does not go into staging | `REFUSE gh_failed ... not into the staging branch`. `UNVERIFIED (not run: needs GitHub)` | `promote.sh:664-665` | ☐ |
| `record.sh post --decision GO` over a `FAIL` verdict | `REFUSE not_pass`, nothing posted. `UNVERIFIED` | `record.sh:994-996` | ☐ |
| `record.sh check` after the record comment was edited | `RECORD refuse why=unreadable`. `UNVERIFIED` | `record.sh:157-161` | ☐ |
| The command in a worker session | `guard refused:`. `UNVERIFIED (not run: needs a live Orca worker)` | `WORKER-CONTRACT.md:20,24` | ☐ |

## Gaps found while writing this guide (also in the post-release ledger)

1. `record.sh:247-248` says its cap sentence is "copied and not reworded" from the output-style rule, but the shipped rule now reads "at most 3 fix cycles (4 reviews) ... never run a fifth review" (`src/superclaude/output-styles/pragmatic.md:320`), while `record.sh` prints "2 fix cycles (3 reviews) ... never run a fourth review". This skill's own cap is 2 fix cycles (3 passes) (`refs/run.md:42`; `SKILL.md:46`), so the printed sentence matches the skill but no longer matches the rule it claims to copy. Expect the `ESCALATE` text of step 11 to say "2 fix cycles (3 reviews)". Product text, not edited.
2. The real fork has no `staging` branch (2026-12-15). Until the owner creates it, `/sc:release-testing` cannot get past `promote.sh check` on the fork (step 5). The prerequisite is named by the skill (`refs/promote.md:11`).
3. A full run needs repository settings a plain fork may lack: the `Task` issue type, the `enhancement` label and the project fields set by `issue_prepare.py` (`file-tests.sh` header, "Settings"). Not run, so it is not known what a fork without them prints beyond the `UNSET` and `gh_failed` rules above.

## Cleanup

Everything Part A wrote is under `$T`:

```bash
case "$T" in /tmp/e16.*) rm -rf -- "$T" ;; *) echo "refusing: $T" ;; esac
unset T R S RO CWD run
```

For Part B, the issues, pull requests, comments and the `promote-<sha7>` bookmark branch are real GitHub state in a repository you own. Drop a candidate only with the four commands of `refs/promote.md:30-37`, on the owner's word.

## Overall result

☐ **PASS**: Part A passes and every Part B step you could run passes, for build v6.4.0 (tag f06c16c61)
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `superclaude --version` output and commit `______`
