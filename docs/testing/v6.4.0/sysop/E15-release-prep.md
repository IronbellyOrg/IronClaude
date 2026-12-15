# Sysop E2E Test Guide: release prep, `/sc:release-prep` and `scripts/release_prep.py` (v6.4.0)

Anchor: v6.4.0 (tag f06c16c61)

- **Capability:** `/sc:release-prep [X.Y.Z] [--pr <n>]` runs the first phase of a release in a fixed order: choose the version, bump it in two files, cut the changelog, write the release notes, regenerate the retire data, run an early check, commit, and open the prep pull request through `/sc:pr-submit --monitor 3`. It stops at the owner's hand merge. Run again with the merged pull request, it checks the merge commit and prints the next command with the commit to test. The read-only script `scripts/release_prep.py` (`propose` and `check`) does the reading and the checking; the skill does the editing.
- **Audience:** the release owner or operator (a person, never a worker session).
- **Supersedes:** nothing. No guide in `docs/testing/master-51f0c9a1/` covers it. The command, skill and script are new since that anchor.
- **Gate:** operator-only, and the gate is partly code and partly rule:
  - The command and skill are on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:24`; `src/superclaude/commands/release-prep.md:16`). A dispatched worker whose brief names it must refuse with a body starting `guard refused:` (`WORKER-CONTRACT.md:16,20`). This is a rule a worker follows; no code stops it.
  - Wave 0 of the skill stops with `E-NO-SCRIPT` (no `scripts/release_prep.py` at the top of the checkout), `E-NO-ORIGIN` (no `origin`, or not GitHub) or `E-GH-AUTH` (`gh auth status` fails) before any write (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md:21,39-41`). Those are rules of the skill, run by a Claude session.
  - The script refuses (code) when the branch roles file `.github/branch-roles.conf` lacks a role, when `origin` is not GitHub or is the upstream project `superclaude-org/superclaude_framework` (`scripts/release_prep.py:166-172,217-241`), and in the tree and pull request states listed in step 7.
  - The skill never merges: it stops where the owner merges the prep pull request in GitHub with the Merge commit button (`release-prep.md:14-16`; `SKILL.md:28`).
- **Source of truth:** `scripts/release_prep.py`; `src/superclaude/commands/release-prep.md`; `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`; `.github/branch-roles.conf`. All paths and line numbers are at tag v6.4.0 (commit f06c16c61).
- **Est. time:** Part A 10 minutes. Part B about 30 minutes plus the pull request review wait.

## What needs what

| Part | Needs | Writes |
|---|---|---|
| A, steps 1 to 8 | `uv`, `git`, `bash`, a checkout of this repository at v6.4.0; steps 6 to 8 also read the public fork over the network (no login) | only inside one throwaway folder under `/tmp`; step 6 to 8 fetch into the throwaway clone, never into your checkout |
| B, steps 9 to 14 | a Claude Code session (model use), `gh` signed in, a GitHub fork of this repository you own, a prep branch cut from its development tip | step 11 edits five files, commits, pushes a branch and opens a pull request on your fork |

Every Part B expected result is marked `UNVERIFIED (not run: needs <x>)`. The author of this guide ran Part A only. Steps 1 to 8 were run on 2026-12-15 in a throwaway clone and their output is recorded below; values that depend on the live state of the fork (its tag list, its development branch) are marked as such.

## Overlap with the release catalogue

The catalogue `docs/testing/release/G06-pr-git-closeout.md` already has two rows for this command. Do not repeat them:

- `skill: sc-release-prep-protocol` (G06:123-137): file presence only.
- `cmd: release-prep` (G06:234-244): types the bare command and expects one last line `RELEASE_PREP <WORD> ... next: <text>` and no file change.

This guide adds what those rows lack: the script run by hand with real output, the usage-error table, every refusal the script prints before it touches GitHub, the nine check legs, the usage stops of the command, and the live prep.

## Preconditions

- `superclaude --version` prints `SuperClaude, version 6.4.0`. (The script does not need the package; it needs only the checkout.)
- **Privilege/gate satisfied:** Part A needs none. Part B needs `gh auth status` to succeed, `origin` of your checkout to point at your own fork on GitHub, and a branch cut from `origin/<development branch>` (the role file names it; at v6.4.0 it is `integration`).
- **Safety.**
  - Part A runs the script only in a throwaway clone with an empty environment and a throwaway `HOME`. Even so, the script runs `git fetch origin --tags --quiet` as soon as the arguments are valid (`release_prep.py:249`): that is the one write it makes, and only to the clone it runs in. Do not run steps 6 to 8 in your real checkout, because the fetch would add remote-tracking branches and tags there.
  - `gh` in the throwaway `HOME` is not logged in, so every GitHub read fails closed (`gh_failed`). That is the intended result of steps 6 and 8.
  - Never run Part B against a fork you do not own: the skill opens a pull request.
  - Never give the real release owner's fork a rehearsal version: a `chore(release): prepare X.Y.Z` pull request is a real release step.

### Setup (once, keep this terminal open)

```bash
R=/absolute/path/to/your/checkout/of/v6.4.0
T=$(mktemp -d /tmp/e15.XXXXXX) && [ -n "$T" ] && echo "$T"
mkdir -p "$T/home" "$T/empty" && git init -q "$T/empty"
TAGS_BEFORE=$(git -C "$R" tag | wc -l)
git clone -q --no-hardlinks "$R" "$T/clone"
UVDIR=$(dirname "$(command -v uv)")
rp() { (cd "${RPDIR:-$T/clone}" && env -i HOME="$T/home" PATH="$UVDIR:/usr/bin:/bin" UV_PYTHON_DOWNLOADS=never GIT_TERMINAL_PROMPT=0 uv run --no-project python "$T/clone/scripts/release_prep.py" "$@"; echo "exit=$?"); }
```

`git -C "$T/clone" remote get-url origin` now prints the path `$R`, not a GitHub address. That is deliberate: step 4 uses it and step 5 changes it.

## What you're verifying

- The script's usage errors are exit 2 and name the missing or bad argument.
- Every refusal that can be decided before GitHub is read is one line `RELEASE_PREP REFUSED ... token=<t> next: <text>`, exit 1, and writes nothing.
- The nine check legs report one `CHECK <name> pass|fail <detail>` line each and end with one `RELEASE_PREP` line.
- The command itself stops on a malformed line before any write, and the live prep edits exactly five paths.

---

## Part A: no Claude session, no GitHub login

### Step 1: The branch roles the script reads

**Do:**

```bash
cd "$T/clone" && for r in development staging release; do git config -f .github/branch-roles.conf --get roles.$r; done
```

**Expected result:** three lines, `integration`, `staging`, `master`. The script types no branch name; it reads these three keys (`release_prep.py:148-155`). The value of `staging` is a name only: at 2026-12-15 the fork has no `staging` branch (see E16 step 5).

Source: `.github/branch-roles.conf:5-8`; real run on 2026-12-15.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 2: The help text

**Do:**

```bash
rp --help
rp propose --help
rp check --help
```

**Expected result:** all three exit 0.

- `--help`: `usage: release_prep.py [-h] {propose,check} ...`, the description `Read-only checks for /sc:release-prep: where a release prep stands, and whether it is done.`, and two subcommands: `propose  where does prep stand; with no version, propose one` and `check  run the nine legs on the tree or on a merged prep PR`.
- `propose --help`: `usage: release_prep.py propose [-h] [--pr PR] [version]`; `--pr PR` is "the prep PR number, when its title is not the fixed one".
- `check --help`: `usage: release_prep.py check [-h] [--base BASE | --pr PR] version`; `--base BASE` is "the ref whose [Unreleased] entries must be kept"; `--pr PR` is "the merged prep PR; legs read its merge commit". The two are mutually exclusive.

Note for the reader: the help text says **nine** legs. The command file says "eight named legs" (`release-prep.md:14`). The script has nine (`release_prep.py:824-834`). The command file is the one that is wrong; see the gap list at the end.

Source: `release_prep.py:973-995`; real run on 2026-12-15.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 3: Usage errors (exit 2, nothing printed on stdout)

**Do:**

```bash
rp
rp nonesuch
rp check
rp propose --pr 3
rp check 6.5.0 --base x --pr 3
rp propose 6.5.0 --pr abc
```

**Expected result:** each exits 2 with the text on stderr:

| Command | Last line of the output |
|---|---|
| `rp` | `release_prep.py: error: the following arguments are required: cmd` |
| `rp nonesuch` | `release_prep.py: error: argument cmd: invalid choice: 'nonesuch' (choose from propose, check)` |
| `rp check` | `release_prep.py check: error: the following arguments are required: version` |
| `rp propose --pr 3` | `release_prep.py: --pr needs a version` (printed by the script itself, no usage block) |
| `rp check 6.5.0 --base x --pr 3` | `release_prep.py check: error: argument --pr: not allowed with argument --base` |
| `rp propose 6.5.0 --pr abc` | `release_prep.py propose: error: argument --pr: invalid int value: 'abc'` |

The fourth row is a decision of the script, made before it reads anything (`release_prep.py:568-570`); the others come from `argparse`.

Source: `release_prep.py:566-570,973-995`; real run on 2026-12-15.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 4: Refusals that need no network (no role file, origin not GitHub)

**Do:**

```bash
RPDIR="$T/empty" rp propose
rp propose
rp check 6.5.0
unset RPDIR
```

**Expected result:** the first command runs in an empty repository with no role file. The second and third run in the clone, whose `origin` is a local path. All three end with one line and exit 1:

```text
RELEASE_PREP REFUSED token=no_role next: the role file .github/branch-roles.conf is missing or lacks a role; run this from an IronClaude checkout
RELEASE_PREP REFUSED base=integration token=origin next: origin must be your GitHub fork and not the upstream project; fix the origin remote
RELEASE_PREP REFUSED version=6.5.0 base=integration token=origin next: origin must be your GitHub fork and not the upstream project; fix the origin remote
```

The `origin` token covers both "not GitHub" and "is the upstream project" (`release_prep.py:166-172`). The upstream case is not run here: the project rule forbids a remote that names it, even in a throwaway clone. It is read from the code only: `UPSTREAM = "superclaude-org/superclaude_framework"` is compared in lower case (`release_prep.py:31,170`).

No fetch ran in this step: the refusals come before it (`release_prep.py:249` is after them).

Source: `release_prep.py:217-241,144-145`; real run on 2026-12-15.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 5: A version that is not `N.N.N` is refused before any fetch

**Do:**

```bash
git -C "$T/clone" remote set-url origin https://github.com/IronbellyOrg/IronClaude
rp propose v6.5.0
rp propose 6.5
rp propose 6.5.0.1
rp check v6.5.0
```

**Expected result:** each prints one line and exits 1. The version is repeated back in single quotes, and `version=` is absent from the line (only `base=` and `token=`):

```text
RELEASE_PREP REFUSED base=integration token=bad_version next: 'v6.5.0' is not N.N.N (no leading v); type a version such as 6.2.0
```

The first command shows the leading-`v` rule; `'6.5'` and `'6.5.0.1'` give the same line with their own text. The check is made before the fetch (`release_prep.py:242-247`), so no network is used.

The command `/sc:release-prep v6.5.0` is refused one layer earlier, by the command's own STOP rules (step 10).

Source: `release_prep.py:242-247,65`; real run on 2026-12-15.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 6: A valid version reads the fork, then stops without a GitHub login

This step needs a network read of the public fork. It fetches into the throwaway clone.

**Do:**

```bash
rp propose 6.5.0
rp check 6.4.0 --pr 1395
```

**Expected result:** both exit 1 with one line:

```text
RELEASE_PREP REFUSED version=6.5.0 base=integration token=gh_failed next: GitHub could not be read for the prep PR; run gh auth status, then rerun
RELEASE_PREP REFUSED version=6.4.0 base=integration pr=1395 token=gh_failed next: PR 1395 could not be read; run gh auth status, then rerun
```

The script got past the roles, the origin test, the version shape, the fetch and the tag list (the tag-list read works without a login on the public fork), and stopped at its first `gh` call. A logged-in `gh` is what turns this into the states of step 7.

If `gh` is missing from `PATH` altogether, the script does not print a `REFUSED` line: it ends with a Python traceback `FileNotFoundError: [Errno 2] No such file or directory: 'gh'`, exit 1 (the run function has no handler for a missing program: `release_prep.py:128-133`). That is a defect, listed in the gap list; do not "fix" the expectation. Reproduce it by running the same command with `PATH="$T/bin"` where `$T/bin` holds links to only `uv`, `git`, `bash` and `python3`.

Source: `release_prep.py:350-358,886-900`; real run on 2026-12-15 (with `gh` installed and not logged in; and, for the traceback, with `gh` absent).

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 7: The nine legs of `check` on a real tree

`check` without `--pr` reads the working tree, the index, the tag list of `origin` and the generator, and calls no `gh`. It is the one place where you see every leg. The clone is a checkout of the release tag, so a prep for the version that is already tagged fails in two legs on purpose: that shows both the pass and the fail form.

**Do:**

```bash
rp check 6.4.0
rp check 6.5.0 --base origin/integration
```

**Expected result:** both print nine `CHECK` lines in this order, then one `RELEASE_PREP` line, exit 1. The leg names: `version_format`, `version_files`, `unreleased_empty`, `section_ok`, `entries_kept`, `tag_absent`, `source_tags`, `notes`, `scope`. Measured on 2026-12-15 (the tag list and the development branch are live, so the counts "4" and "3 older section(s)" can differ; the pass/fail pattern is what you check):

`check 6.4.0`:

```text
CHECK version_format pass newest release tag other than v6.4.0 is v6.1.0
CHECK version_files pass pyproject.toml 6.4.0, __init__.py 6.4.0, newest changelog section 6.4.0
CHECK unreleased_empty pass 0 line(s) of text under [Unreleased]
CHECK section_ok pass 1 heading(s), 112 line(s) of text; dated 2026-12-15
CHECK entries_kept pass 0 entry line(s) of origin/integration lost; 3 older section(s) kept unchanged
CHECK tag_absent fail tag v6.4.0 is in the list of 4
CHECK source_tags fail newest tag v6.4.0, SOURCE_TAGS holds v5.0.0, v6.0.0, v6.1.0; run scripts/gen_retired_install_data.py with --tag ...
CHECK notes pass 0 line(s) of docs/releases/v6.4.0.md hold a template token
CHECK scope pass 0 prep path(s) staged
RELEASE_PREP CHECK_FAILED version=6.4.0 base=integration leg=tag_absent next: repair the tag_absent leg and run check again
```

`check 6.5.0 --base origin/integration`: `version_files` fails (`pyproject.toml 6.4.0, __init__.py 6.4.0, newest changelog section 6.4.0`), `section_ok` fails (`0 heading(s), 0 line(s) of text`), `source_tags` fails (same text as above), `notes` fails (`docs/releases/v6.5.0.md is missing`); the others pass; the last line is `RELEASE_PREP CHECK_FAILED version=6.5.0 base=integration leg=version_files next: repair the version_files leg and run check again`.

Reading rules, all from the code:

- `leg=` names the first failing leg; every leg still prints (`release_prep.py:923-927`).
- A pass of `check` without `--pr` ends `RELEASE_PREP CHECKED_OK ... next: every leg passed; the page says what comes next`, exit 0 (`:966-970`). A pass with `--pr` ends `RELEASE_PREP PREP_MERGED ... commit=<40 hex> next: /sc:release-testing --commit <that 40 hex>` (`:959-965`). You see neither here because no tree you can use in this guide is a clean prep.
- With `--pr`, a failing `tag_absent` or `version_format` leg ends with text that says no fix pull request can help (`:929-942`); any other failing leg says to fix on a fresh branch and use `--pr <the fix PR number>` (`:943-951`).
- The `source_tags` leg runs `scripts/gen_retired_install_data.py --check --tag ...` through the same Python; `--check` writes no file (`release_prep.py:57-58,93-110,774-787`). It fails here because the newest tag `v6.4.0` is not yet in `SOURCE_TAGS`; in a real prep for 6.5.0 the previous tag `v6.4.0` has to be there.

Source: `release_prep.py:634-834,886-970`; real run on 2026-12-15.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 8: Nothing was written to your checkout

**Do:**

```bash
echo "before=$TAGS_BEFORE after=$(git -C "$R" tag | wc -l)"
git -C "$T/clone" status --short
```

**Expected result:** `before` and `after` are equal (the throwaway clone took the fetch, not your checkout), and the clone's `git status --short` prints nothing: the script wrote no file (`release_prep.py:5-6`).

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

---

## Part B: needs a Claude Code session, GitHub, and a fork you own

Run these in a Claude Code session started in a checkout of your own fork, on a branch cut from `origin/integration`. Every expected result is from the command file, the skill and the script, not from a run.

### Step 9: The bare command only proposes

**Do:** type `/sc:release-prep` (no version). The catalogue row G06:234 already checks that one line `RELEASE_PREP <WORD> ... next: <text>` is printed and `git status` stays clean. This step adds what the row does not name.

**Expected result:** `UNVERIFIED (not run: needs a Claude session, GitHub and a fork)`. From the script, with no version and a non-empty `[Unreleased]` section on a clean prep branch: before the last line it prints `current version: <v>`, `newest release tag: v<n>`, `[Unreleased] headings: <b> Breaking, <n> New, <all> in all`, up to 20 heading lines, and `candidates: <patch> (patch), <minor> (minor), <major> (major)`; the last line is `RELEASE_PREP PROPOSED base=integration next: pick one of the candidate versions above and run /sc:release-prep X.Y.Z`, exit 0. It picks none (`release_prep.py:542-563,626-631`). With a prep already in the tree it prints `PREP_IN_PROGRESS` instead and tells you to rerun with that version (`SKILL.md:22`). The skill asks you no question and writes nothing.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 10: The usage stops of the command

**Do:** type each of these, one per session turn:

```text
/sc:release-prep v6.5.0
/sc:release-prep 6.5
/sc:release-prep --pr 3
/sc:release-prep 6.5.0 --pr
/sc:release-prep 6.5.0 --pr 3 --pr 4
/sc:release-prep --x
```

**Expected result:** `UNVERIFIED (not run: needs a Claude session)`. From the command file: each prints the usage block (`/sc:release-prep [X.Y.Z] [--pr <n>]`) and stops with no write, no skill load and no `RELEASE_PREP` line (`release-prep.md:30-31`). The cases are, in order: a leading `v`, a version that is not three numbers, `--pr` with no version, a flag with no value, a repeated flag, an unknown flag.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 11: A real prep (rehearsal on your own fork only)

**Do:** with a clean prep branch cut from `origin/integration` and a non-empty `[Unreleased]`, type `/sc:release-prep <the version you chose in step 9>`.

**Expected result:** `UNVERIFIED (not run: needs a Claude session, GitHub write access and a fork)`. From the skill (`SKILL.md:21-28`):

1. Wave 0 checks the script file, `origin` and `gh auth status`; no write.
2. Wave 1 runs `propose` with the version and routes by the last word: `REFUSED` or `PREP_PR_OPEN` end the run with that line; `PROPOSED` or `PREP_IN_PROGRESS` go on; `PREP_PR_MERGED` jumps to the after-merge wave.
3. Wave 2 runs the release page's prep items in order and skips one whose result is already on disk (it says `already_final`). It edits exactly five paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md`, `src/superclaude/cli/install_retired_data.py`. It runs `release_prep.py check X.Y.Z --base origin/<base>` before staging; on `CHECK_FAILED` it repairs the leg and reruns, at most 2 repairs, then stops `E-CHECK` naming the leg. Only after a pass does it `git add` those five paths and commit `chore(release): prepare X.Y.Z`. Staged task files under `.dev/tasks/` are kept out of that commit by a path-limited commit.
4. Wave 3 runs `/sc:pr-submit --monitor 3 --head <branch> --base <base> --title "chore(release): prepare X.Y.Z"` (never `--frozen-head`: review fixes are wanted), then `propose` again. The last line is `RELEASE_PREP PREP_PR_OPEN version=X.Y.Z base=integration pr=<n> next: merge PR <n> in GitHub (the Merge commit button), then run /sc:release-prep X.Y.Z`.
5. It does not push, merge, tag, approve or use `--admin` itself (`release-prep.md:50-55`); pr-submit pushes the prep branch.

Check afterwards in GitHub: the pull request has exactly the five paths (plus no task files), its title is exactly `chore(release): prepare X.Y.Z`, and its base is the development branch.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 12: The wrong merge shape is caught after the hand merge

**Do:** merge the prep pull request in GitHub, once with the Merge commit button (the normal case) and, on a second rehearsal, with Squash. Then type `/sc:release-prep <version> --pr <n>`.

**Expected result:** `UNVERIFIED (not run: needs a merged pull request on a fork)`. From the script (`release_prep.py:837-883,959-965`): a merge commit (two parents) passes the nine legs read from the merge commit and ends `RELEASE_PREP PREP_MERGED version=X.Y.Z base=integration pr=<n> commit=<40 hex> next: /sc:release-testing --commit <40 hex>`, exit 0. A squash or a rebase merge has one parent and ends `RELEASE_PREP REFUSED ... token=gh_failed next: PR <n> was not merged with a merge commit (it has one parent: a squash or rebase merge); the prep PR must be merged with the Merge commit button`, exit 1. An open pull request ends `token=open_prep_pr next: PR <n> is not merged yet; merge it, then rerun`; one closed without a merge ends `token=gh_failed next: PR <n> was closed without a merge`; one merged into another branch than the development branch ends `token=gh_failed` and names both branches.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 13: The refusals the script makes with a logged-in `gh`

**Do:** with `gh` logged in, create each state on your fork and run `rp propose <version>` or `/sc:release-prep <version>`.

**Expected result:** `UNVERIFIED (not run: needs GitHub and a fork)`. From the code, in the order the script tests them (`release_prep.py:575-618,464-539`):

| State | `token=` | Source |
|---|---|---|
| tag list of `origin` empty or unreadable | `tag_list_failed` | `:575-582` |
| version below the newest release tag | `not_above` | `:585-591` |
| tag `v<version>` already exists | `tag_exists` | `:592-599` |
| a merged prep PR for the version, into the development branch | not a refusal: `PREP_PR_MERGED`, next `run check <v> --pr <n>` | `:372-380` |
| an open prep PR for the version | not a refusal: `PREP_PR_OPEN`, next names the Merge commit button | `:397-407` |
| an open prep PR for another version | `open_prep_pr` | `:411-418` |
| HEAD is one of the three role branches | `role_branch` | `:473-479` |
| `origin/<release>` is not contained in `origin/<development>` | `not_merged_back` | `:483-488` |
| the development changelog names a version with no tag | `release_pending` | `:490-499` |
| changes outside the prep paths, the notes page, `.dev/tasks/` and untracked `.dev/` files | `dirty` | `:503-509` |
| HEAD does not contain `origin/<development>` | `not_from_development` | `:513-518` |
| `[Unreleased]` empty and nothing already in the tree | `no_entries` | `:532-537` |
| all gates pass, version not yet in the tree | `PROPOSED` (exit 0) | `:619-625` |
| version already in the tree | `PREP_IN_PROGRESS`, with `state=committed` when HEAD holds the prep | `:611-618` |

The `not_merged_back` row is a live case for this repository: at 2026-12-15 the tag v6.4.0 is on `origin/master` but not in `origin/integration` (E17 step 5), so `propose` run against the real fork with a logged-in `gh` is expected to refuse here once it passes the pull request read. This is expected until the 6.4.0 merge-back lands. `UNVERIFIED` as a run.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 14: A worker is refused this command

**Do:** with an Orca coordinator you control, create a Task whose brief has a line `Command: /sc:release-prep 6.5.0` and start a worker on it.

**Expected result:** `UNVERIFIED (not run: needs Orca and a live worker)`. From the contract: the command is on the never-as-worker list (case 3), so the worker runs nothing, writes no contract and sends `worker_done --outcome failed` with a body starting `guard refused:`.

Source: `WORKER-CONTRACT.md:16,20,24`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

---

## Negative / gate check

| Try this (without the right setup) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `rp propose` in a repo with no `.github/branch-roles.conf` | `REFUSED token=no_role`, exit 1 | `release_prep.py:219-226` | ☐ |
| `rp propose` with `origin` a local path | `REFUSED token=origin`, exit 1 | `release_prep.py:234-241` | ☐ |
| `rp propose v6.5.0` | `REFUSED token=bad_version`, exit 1, no fetch | `release_prep.py:242-247` | ☐ |
| `rp propose 6.5.0` with `gh` not logged in | `REFUSED token=gh_failed`, exit 1 | `release_prep.py:354-358` | ☐ |
| `rp propose 6.5.0` with `gh` not installed | KNOWN DEFECT: traceback `FileNotFoundError ... 'gh'`, exit 1, no `RELEASE_PREP` line | `release_prep.py:128-133` | ☐ |
| The skill run with no `scripts/release_prep.py` at the checkout top | STOP `E-NO-SCRIPT`, nothing written. `UNVERIFIED (not run: needs a Claude session)` | `SKILL.md:21,39` | ☐ |
| The skill run with `gh auth status` failing | STOP `E-GH-AUTH` before any other call. `UNVERIFIED` | `SKILL.md:21,41` | ☐ |
| The command in a worker session | `guard refused:`. `UNVERIFIED (not run: needs a live Orca worker)` | `WORKER-CONTRACT.md:20,24` | ☐ |
| Merge the prep pull request with Squash | `token=gh_failed ... not merged with a merge commit`. `UNVERIFIED` | `release_prep.py:876-882` | ☐ |

## Gaps found while writing this guide (also in the post-release ledger)

1. `src/superclaude/commands/release-prep.md:14` says "eight named legs"; the script and `check --help` say nine (`release_prep.py:4,824-834`).
2. `release_prep.py` crashes with a traceback when `gh` is not installed (step 6). The header says every call ends with one line the caller reads (`release_prep.py:15`).
3. `release_prep.py:2-9` says `propose` and `check` are read-only except `git fetch origin`; the fetch is `git fetch origin --tags --quiet` (`:249`), so it also writes tags into the repository it runs in.

## Cleanup

Everything Part A wrote is under `$T`:

```bash
case "$T" in /tmp/e15.*) rm -rf -- "$T" ;; *) echo "refusing: $T" ;; esac
unset T R UVDIR RPDIR rp
```

For Part B, the prep branch, commit and pull request on your fork are real GitHub state; close the pull request and delete the branch there if you no longer want them.

## Overall result

☐ **PASS**: Part A passes and every Part B step you could run passes, for build v6.4.0 (tag f06c16c61)
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `superclaude --version` output and commit `______`
