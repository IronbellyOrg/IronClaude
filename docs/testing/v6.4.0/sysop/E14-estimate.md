# Sysop E2E Test Guide: `superclaude estimate` (`v6.4.0`)

Anchor: v6.4.0 (tag `f06c16c61`)

- **Capability:** `superclaude estimate` is the command group that builds and reads the evidence behind the claim estimate (the hours and size figures `/sc:issue` shows when a person claims an issue). It has seven subcommands: `survey` and `acquire` read the owner's GitHub repositories (read-only), `build-dataset` and `rebuild` build the dataset and its snapshots on disk, `table` and `build-table` turn a snapshot into the reference table, and `collect` copies claim shadow records into the estimation root. Every subcommand works under `.dev/estimation` of the current folder.
- **Audience:** system operator / implementer (the person who maintains the estimate data; not an end-user feature).
- **Supersedes:** nothing. This is a new guide; the capability was a gap row in the 6.1.0 report (no guide). The release catalogue row `cli: estimate` (`docs/testing/release/G07-issue-pipeline.md:62-82`) runs `--help` of every leaf and one `collect`; this guide cites that row for the help checks and adds the refusals, the observed failures and the live path.
- **Gate:** no role check. The real gates are the data and the credentials: `survey` and `acquire` call `gh api` read-only and need GitHub credentials (`src/superclaude/cli/estimate/survey.py:94-176`, `acquire.py:239-402`); `collect` calls `orca worktree list --json` and `git remote get-url origin` (`collect.py:105-120`); the other four need the evidence files under `.dev/estimation/` (`policy.json`, `dataset/pending/survey.json`, a finished snapshot). The estimation root is `visibility.ROOT = Path(".dev/estimation")` (`visibility.py:25`).
- **Source of truth:** `src/superclaude/cli/estimate/cli.py:26-172` (the seven commands); `table.py:673-697`; `build_dataset.py:42`; `rebuild.py:110`; real command output at the tag.
- **Est. time:** 15 minutes plain-host; the live path (step 9) is not estimated.

## Which steps need what

Steps 1 to 8 are plain-host: no GitHub credentials, no Orca, no Claude, no model. They run in a throwaway HOME and a throwaway working folder, with a `PATH` that holds only `git`, so `gh` and `orca` are not found (the `collect` step then prints `orca unavailable`, the expected line). Several of these steps record a defect: the command prints a Python traceback where a one-line error is expected. They are written with the result **as observed**, and marked as a recorded defect; do not "fix" the expectation. Step 9 is live and is marked `UNVERIFIED (not run: needs GitHub credentials and the evidence files)`.

## Preconditions

- `superclaude --version` prints `SuperClaude, version 6.4.0`.
- `git`. No `gh` or `orca` on the `PATH` used below.
- **Privilege/gate satisfied:** none for steps 1 to 8. Step 9 needs `gh auth login` with read access to the owner's repositories and a populated `.dev/estimation/`.
- **Safety.** Every command runs from a folder this guide makes in `/tmp`, with `HOME` set to another such folder. Never run these commands in a real checkout in steps 1 to 8: `collect` and `build-dataset` write under `.dev/estimation/` of the current folder. Never `export HOME`. The only deletion is a guarded `rm -rf` at the end.

## What you're verifying

- The group has exactly seven subcommands and every one answers `--help` with exit 0.
- Missing required arguments are refused with exit 2 and a one-line message.
- The commands that need evidence files are run with none, and each outcome is written down as observed: a traceback and exit 1 (a recorded defect, see the table in step 5).
- `collect` runs with no Orca and no GitHub, writes nothing and exits 0.

---

## Steps

### Step 1: set up and read the group help

**Do:**

```bash
T=$(mktemp -d /tmp/e14.XXXXXX) && echo "T=$T"
case "$T" in /tmp/e14.*) ;; *) echo "T not under /tmp"; false ;; esac
mkdir -p "$T/home" "$T/bin" "$T/work"
ln -s "$(command -v git)" "$T/bin/git"
git init -q "$T/work/repo"
SC=$(command -v superclaude)
es() { (cd "$T/work" && env -i HOME="$T/home" PATH="$T/bin" "$SC" estimate "$@"); }
er() { (cd "$T/work/repo" && env -i HOME="$T/home" PATH="$T/bin" "$SC" estimate "$@"); }
es --help; echo "exit=$?"
```

**Expected result:** (real run at the tag; `cli.py:26-28`)

```text
Usage: superclaude estimate [OPTIONS] COMMAND [ARGS]...

  Build and read the evidence behind the claim estimate.

Options:
  --help  Show this message and exit.

Commands:
  acquire        Acquire the raw pages of every in-scope repository...
  build-dataset  Build the dataset from the pending pages, then finalize...
  build-table    Write the shipped reference table from a finalized...
  collect        Copy the shadow records of claims into <root>/shadow/...
  rebuild        Rebuild snapshot FIRST_SNAPSHOT_ID with the subsystem...
  survey         Survey the owner's repositories for claim comments...
  table          Write table.json and table-report.md into the snapshot...
exit=0
```

Seven leaves, in alphabetical order.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 2: every leaf answers `--help`

**Do:**

```bash
for c in acquire build-dataset build-table collect rebuild survey table; do es $c --help >/dev/null 2>&1; echo "$c help exit=$?"; done
es build-table --help | sed -n 1,12p
es rebuild --help | grep -E '^  --'
es collect --help | grep -E '^  --'
```

**Expected result:** (real run; the catalogue row `G07-issue-pipeline.md:62-82` runs the same loop) seven lines `<leaf> help exit=0`. `build-table` lists `--snapshot DIRECTORY` and `--source-commit TEXT` (both `[required]`), `--out FILE` (default `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json`), `--definitions FILE` (default `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`) and `--adopted-arm TEXT` (`cli.py:125-153`). `rebuild` lists `--rescan-transcripts` and `--projects DIRECTORY` (default `<HOME>/.claude/projects`; under this throwaway HOME the path printed is inside `$T/home`). `collect` lists `--root DIRECTORY` (default `.dev/estimation`) and `--checkout DIRECTORY` (repeatable).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 3: missing arguments are refused

**Do:**

```bash
es build-table; echo "exit=$?"
es rebuild; echo "exit=$?"
es table; echo "exit=$?"
es build-table --snapshot /nonexistent --source-commit abc; echo "exit=$?"
```

**Expected result:** (real run; `cli.py:67-132`) each command prints its usage line and `Try '... --help' for help.`, then:

| command | error line | exit |
|---|---|---|
| `build-table` | `Error: Missing option '--snapshot'.` | 2 |
| `rebuild` | `Error: Missing argument 'FIRST_SNAPSHOT_ID'.` | 2 |
| `table` | `Error: Missing argument 'FOLDER'.` | 2 |
| `build-table --snapshot /nonexistent --source-commit abc` | `Error: Invalid value for '--snapshot': Directory '/nonexistent' does not exist.` | 2 |

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 4: `table` on a missing folder (the known defect)

**Do:**

```bash
es table /nonexistent-folder 2>&1 | tail -1; echo "exit=${PIPESTATUS[0]}"
es table "$T/missing/a/b" 2>&1 | tail -1; echo "exit=${PIPESTATUS[0]}"
```

**Expected result:** **RECORDED DEFECT, expected result as observed.** A one-line error is the sensible behaviour; the command prints a Python traceback instead, and exits 1. Real run at the tag:

- `/nonexistent-folder`: the last line is `IndexError: 1`, `exit=1`. The cause: `table.run` takes `folder.resolve().parents[1]` (`src/superclaude/cli/estimate/table.py:676`) and a folder directly under `/` has only one parent. The call comes from `cli.py:95`.
- `$T/missing/a/b`: the last line is `superclaude.cli.estimate.build_dataset.PolicyMismatch: <T>/missing/policy.json is missing; the build refuses to run`, `exit=1`. The error is a real message, but it is raised as a traceback because `table_command` does not catch it, while `build-table` does (`cli.py:166-167` turns `PolicyMismatch` into a one-line `ClickException`). The release catalogue note (`G07-issue-pipeline.md:80`) warned of the same traceback on 12 December.

Mark the step PASS only if you see exactly these results (the defect is still present); mark FAIL-known and file an issue if the command now prints a one-line error (the defect is fixed, and this guide needs updating). Nothing is written in either case.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 5: the other evidence commands with no evidence files

**Do:**

```bash
er survey 2>&1 | tail -1; echo "exit=${PIPESTATUS[0]}"
er acquire 2>&1 | tail -1; echo "exit=${PIPESTATUS[0]}"
er build-dataset 2>&1 | tail -1; echo "exit=${PIPESTATUS[0]}"
er rebuild nosuch 2>&1 | tail -1; echo "exit=${PIPESTATUS[0]}"
find "$T/work/repo" -not -path '*/.git/*' -not -name .git | sort
find "$T/home" -type f | wc -l
```

**Expected result:** **RECORDED DEFECTS, expected results as observed** (real run at the tag). Each command has nothing to read and ends in a traceback with exit 1 instead of a one-line message:

| command | last line of the traceback | exit | where |
|---|---|---|---|
| `survey` | `FileNotFoundError: [Errno 2] No such file or directory: '.dev/estimation/policy.json'` | 1 | `survey.py:63` reads the policy file before any GitHub call |
| `acquire` | `FileNotFoundError: [Errno 2] No such file or directory: '.dev/estimation/dataset/pending/survey.json'` | 1 | `acquire.py:511` |
| `build-dataset` | `superclaude.cli.estimate.build_dataset.PolicyMismatch: .dev/estimation/policy.json is missing; the build refuses to run` | 1 | `build_dataset.py:42` |
| `rebuild nosuch` | `superclaude.cli.estimate.rebuild.RebuildError: .dev/estimation/dataset/nosuch is not a finished snapshot (manifest.json or survey.json missing)` | 1 | `rebuild.py:110` |

The two `find` commands print `<T>/work/repo` (the folder itself) and `0`: nothing was written. `survey` and `acquire` never reached GitHub (no `gh` on the `PATH`, and the policy file is read first); if you run this step on a host where the real estimation root exists in the current folder you would be in step 9, not here. The same defect class as step 4: the messages are right, the traceback is the defect.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 6: `collect` with no Orca and no GitHub

**Do:**

```bash
es collect --root "$T/est"; echo "exit=$?"
er collect --root "$T/est"; echo "exit=$?"
ls -A "$T/est" 2>&1 | head -3
```

**Expected result:** (real run; `collect.py:105-120,247`)

- In `$T/work` (a folder that is not a git checkout): `skipped .: not inside a git checkout`, `orca unavailable: orca is not installed`, `collected 0 new, 0 unchanged, 0 kept, 1 skipped`, `exit=0`.
- In `$T/work/repo` (a checkout with no `origin`): `orca unavailable: orca is not installed`, `collected 0 new, 0 unchanged, 0 kept, 0 skipped`, `exit=0`.
- `ls` prints `ls: cannot access '<T>/est': No such file or directory`: with nothing to copy, the root is not created. (The catalogue reports `collected 0 new, 0 unchanged, 0 kept, 1 skipped` for its own setup; the same line appears in the first case.)

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 7: the group does not write under HOME

**Do:**

```bash
find "$T/home" -type f | wc -l
```

**Expected result:** `0` after steps 1 to 6 (real run).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 8: `collect` with a shadow record (not run)

**Do:** put a claim shadow record where `collect` looks for one (a checkout that holds `.dev/estimation/shadow/` files), then run `superclaude estimate collect --root <estimation root>` from that checkout.

**Expected result:** UNVERIFIED (not run: the record format is not described in `--help`, and no hand-derived sample exists; the writer did not invent one). Per code (`cli.py:119-122`, the help text): the records are copied into `<root>/shadow/` and never overwritten, and the last line reads `collected <n> new, <n> unchanged, <n> kept, <n> skipped`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 9: the live path

**Do:** on the owner's machine, in the checkout that holds `.dev/estimation/` and with `gh auth login` done: `superclaude estimate survey`, `acquire`, `build-dataset`, then `table .dev/estimation/dataset/<id>`, `rebuild <first snapshot id>`, `build-table --snapshot .dev/estimation/dataset/<id> --source-commit <sha>`.

**Expected result:** UNVERIFIED (not run: needs GitHub credentials and the evidence files; `survey` and `acquire` read the owner's repositories). Per code: `survey` prints a summary line (`survey.summary_line`, `cli.py:34-38`) and, when the cap is hit, a warning on standard error; `acquire` prints one line per repository `<repo> <visibility> files per kind: <n> items: <n>` (`cli.py:44-49`); `build-dataset` prints `included <n>, excluded <n>; manifest policy <12 hex>` then `snapshot <id>` (`cli.py:59-64`); `table` prints `table of snapshot <id>: <n> records, <n> with authoritative active hours` and writes `table.json` and `table-report.md` in the folder (`cli.py:95-101`, `table.py:693-696`); `rebuild` prints `new snapshot <id>`; `build-table` prints `wrote <out>: snapshot <date>, <n> classes` and turns a policy or header error into a one-line `Error:` (`cli.py:162-172`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

---

## Negative / gate check

| Try this (without the privilege) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| any evidence command with no `.dev/estimation/` (steps 4 and 5) | refused only by a traceback, exit 1 (recorded defect); nothing is written | `table.py:676`, `build_dataset.py:42`, `rebuild.py:110` | ☐ |
| `survey` or `acquire` with no `gh` on the `PATH` | cannot reach GitHub; stops on the missing evidence file first (step 5) | `survey.py:63`, `acquire.py:511` | ☐ |
| `collect` with no `orca` on the `PATH` | `orca unavailable: orca is not installed`, exit 0 (step 6) | `collect.py:105-120` | ☐ |

## Cleanup

```bash
case "$T" in /tmp/e14.*) rm -rf -- "$T" ;; *) echo "skip $T" ;; esac
```

## Overall result

☐ **PASS**: `estimate` refuses and reports as observed above for `v6.4.0` (the recorded defects are still present)
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `v6.4.0 (f06c16c61)`
