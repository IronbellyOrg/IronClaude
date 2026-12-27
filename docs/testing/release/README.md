# Release test steps: how a row runs

`/sc:release-testing` files one issue per row of the catalogue for a release candidate and posts the evidence of each. The text that says what to run lives in this folder. This README is the format guide; it is not a step file.

The catalogue is `~/.claude/skills/sc-release-testing-protocol/templates/catalogue.md` (in a development checkout, the project copy `.claude/skills/sc-release-testing-protocol/templates/catalogue.md`). It has 18 surface groups (`G01` to `G18`) and 13 cross-cutting rows (`C1`, `B1`, `U1`, `U2`, `U3`, `A1` to `A6`, `P1`, `R1`). In full mode every row is run for every candidate, with no selection by path; a fast run (`/sc:release-testing --fast`) selects only the rows whose safety column is yes.

## Files in this folder

| File | Holds |
|---|---|
| `README.md` | this guide |
| `G01-...md` to `G18-...md` | one step file per surface group, named in the `steps` column of the catalogue |
| `XC-cross-cutting.md` | the 13 cross-cutting rows, one `#### row: <id>` entry each |
| `guides/` | maintained copies of older guides that steps reuse; the writing rules of this folder do not apply to them |
| `e2e-install.sh` | the one install and upgrade script that rows U1 to U3 and A1 to A4 share |
| `plugin-drift.md`, `a6-baseline.md` | the baselines of rows P1 and A6 |
| `rehearsal.md` | the runbook a person follows to rehearse the skill on a scratch repository (it creates things on GitHub; no row runs it) |

## Who runs what

| Row | Tiers | Who runs it |
|---|---|---|
| `Gnn` (a group) | Tier A and Tier B, then Tier C when its file has Tier C steps | an agent runs Tier A and B with the runner, in a throwaway HOME; Tier C runs in live, interactive Claude Code sessions of the installed candidate on the Coder test workspace. Never a headless run |
| `C1` to `R1` | one entry each | an agent |

- **Tier A**: free, read-only smoke on the installed candidate (`--help`, version, file presence).
- **Tier B**: a script or hook run with a fed input in a throwaway HOME, and its exit code and output checked.
- **Tier C**: text typed into a live session, then the file or screen checked afterwards.
- There is no headless fallback. A candidate with no test workspace on the staging head leaves its live rows without a result.
- Run the tiers of a file in order, **one shell per tier**: the helper functions a Tier B file defines in its first step are used by its later steps. Every cross-cutting entry is one shell of its own.
- Where a step says "covered by C1", the group's pytest folders already ran in the CI `Tests` workflow on this commit. Cite the path and do not rerun it.
- The build helper `scripts/build-template.sh` is tested only with fake GitHub answers, and no release test row dispatches a live build.

## Placeholders

A step never types a value that changes with the candidate. Write it in angle brackets; the runner puts the value in before running, taking it from the row issue (`Repo:` and `Base branch:` lines, and the evidence line).

| Placeholder | Meaning |
|---|---|
| `<R>` | `owner/repo`, read from the URL of `origin` |
| `<staging>` | the staging branch, as the role value the session passes to its scripts |
| `<head>` | the live staging head, 40 hex characters: the commit under test |
| `<baseline>` | the commit or tag the Coder test template is pinned to (rows U2, A1 to A4) |
| `<run_log_path>` | the `run_log_path` line of the result block of `/sc:pr-submit --monitor 3 --frozen-head` (row R1) |

No file in this folder types a branch name (the three roles are development, staging and release). A row that needs a branch uses `<staging>`.

## Format of a step file

```text
# <title of the group>

covers: cmd:<name>, skill:<name>, agent:<name>, hook:<name>, cli:<name> (copied from the catalogue)

## Steps

### Tier A - <what it is>

#### cmd: <name>

**Do:**

(fenced shell commands; end each check with echo "exit=$?")

**Expected result:** <the exact line, or one plain sentence, on this same line>

**Result:** (the runner fills this in)
```

- The tier headings are `### Tier A`, `### Tier B` and `### Tier C`, in that order, each with an optional dash and a few words after it.
- A step is a `####` heading that is `#### <kind>: <name>` (kind is `cmd`, `skill`, `agent`, `hook` or `cli`; one entry for every name in the row's `covers` cell), or `#### Step N` for a step carried forward from an older guide. Cross-cutting entries are `#### row: <id>`.
- **`**Do:**`** holds fenced commands. Make the exit code visible with `echo "exit=$?"`.
- **`**Expected result:**`** gives exact lines where a script can match them. Put the first line on the same line as the label, in at most 300 characters: that line becomes the check box of the row issue. A fenced block of further lines may follow.
- **`**Result:**`** is filled by the runner, never a check box: who ran it, where, each command with its exit code, and a path or link to the output. The session turns it into the `RESULT` comment.
- The text of a heading and of the first expected line goes into a GitHub issue body. It must not contain a double opening brace, an HTML comment opener or an HTML comment closer. Keep a heading under 200 characters.
- Plain ASCII punctuation only (no em or en dashes).

## Markers

- **`[PERSON]`** goes at the end of the `####` heading of a step that only a person can do (for example a real pull request on a sandbox branch). The step stays in its row; the session reports it as not run and lists it in `human_open` of the result block, which is never a failure, and the rest of the row is posted. A row whose `####` headings all carry `[PERSON]` is a `human` row (its runner is `human`); one ordinary step in the file stops that.
- **`[NOT RUN: 16 Nov ruling]`** goes at the end of the heading of a step that exists only as a headless or proxy run, which the owner's ruling of 16 Nov 2026 puts in the backlog. The runner does not run it, writes `NOT RUN: 16 Nov ruling` as its Result, and it is not a failure. A headless command may be written in a step file only inside such a step. The interactive steps of the same guide stay and run.

## Reusing the 5.0.0 guides

A step may point at an older guide instead of copying commands that are still right:

```text
reuse: docs/testing/release/guides/D09-hooks-freshness-pragmatic.md Steps 4 to 15 (Do blocks)
```

The entry then holds only that line and a new `**Expected result:**` for this release, because every `5.0.0` string, `file:line` citation and `transcript N-M` reference in the old guides is stale. The old guides are history and are not edited to make them current (see `docs/testing/README.md`). Maintained copies of guides live in `release/guides/`; a step names the copy when one exists.

## Safety rules (every row)

- **Never the real HOME.** Anything that installs or runs a hook is started with `env -i HOME=<a new folder under /tmp>` and an explicit `PATH`. The real `~/.claude`, `~/.local`, `~/.codegraph` and pipx are only read, before and after.
- **Check `REAL_HOME_CHANGED`** before believing a run. If a listing differs, read the diff: the live session's own tools can change the listing in the middle of a run.
- **Pin a private copy of `claude`** before an installer calls it: its auto-updater can swap the shared binary mid-run. The script does this and prints `pinned claude: <version>`.
- Run as a normal user, not root: root ignores file modes, so the permission cases (A3) cannot fail. Tests that need a full clone with tags (`tests/cli/test_install_retired_files.py`) skip in CI and must run here.
- Push, merge, tag and release nothing. Write nothing to the upstream repository or to any repository but a scratch one. Every `gh` call carries `--repo <R>`.
- A fake secret is built at run time from pieces (the recipe is in row A4) and is never typed whole, printed, or put into a Result. A real secret never goes into a Result. The fake values reach `e2e-install.sh` only on its command line for scenario A4 (see "The shared install script"); a `GH_TOKEN` or `ANTHROPIC_API_KEY` of the runner's own shell never does. If the scan of `record.sh result` refuses a Result, remove the text; do not argue with it.
- A failed download (for example the codegraph one) is written in the Result as it happened, not retried silently.
- Scripts delete nothing outside the throwaway folder. `e2e-install.sh` prints the throwaway root as `ROOT=<dir>` first. After a GREEN run it removes that root itself (printing `cleanup: removed <dir>`), except for scenario A4, whose row greps the root afterwards, and scenario INSTALL, whose caller uses the install. After a RED run it leaves the root in place for inspection (`kept for inspection: <dir>`); remove it afterwards with its literal path.

## The shared install script

Rows U1 to U3 and A1 to A4 call one script, run from the root of a clone that holds `<head>` (and `<baseline>` where it is named):

```bash
bash docs/testing/release/e2e-install.sh --scenario <U1|U2|U3|A1|A2|A3|A4|INSTALL> --candidate <head> [--baseline <baseline>] [--dry-run]
```

`--scenario INSTALL` is no test row: it installs the candidate into a throwaway HOME and prints `ROOT=<dir>` (the install is in `<dir>/inst`), and it keeps that root. The test runner (`scripts/run-test.sh` of the skill) uses it for the group rows.

`--dry-run` prints the plan (one `PLAN` line per step, each command shown under `env -i`) and installs, downloads and creates nothing; it ends with the same line forms, marked `(dry run ...)` so a dry transcript is never mistaken for a run, and exits 0. A baseline is required for U2, A1 and A2 (the other scenarios do not read it). The script reads the URL of `origin` itself (as an `https` URL, with any user name or password removed) and types no version tag. It prints these lines, which the rows read:

| Line | Meaning |
|---|---|
| `ROOT=<dir>` | the throwaway root; all homes are under it |
| `pinned claude: <version>` | the private copy of `claude` it pinned |
| `SOURCE: git-url` or `SOURCE: local-archive (<reason>)` | where the package came from, decided once per run before the first install (see below); a dry run prints a `PLAN? source:` line instead |
| `REAL_HOME_UNCHANGED` or `REAL_HOME_CHANGED` | the real-HOME proof |
| `HOOK before <command>` and `HOOK after <command>` | one line per hook command of the throwaway `settings.json` before and after an upgrade (U2) |
| `A4: injected GH_TOKEN len=<n> ANTHROPIC_API_KEY len=<n>` | scenario A4 only: proof that the script received the two fake values, as lengths only (never the values) |
| `RESULT: GREEN` or `RESULT: RED:<failed checks>` | the verdict; exit 0 only for GREEN |

The package comes from the git URL of `origin` when `git ls-remote` of that URL (run under the same `env -i`, with an empty HOME and no credential) shows a ref at each commit the scenario installs. Otherwise (a private origin, an unreachable one, or a commit no ref points at, such as one never pushed) the script exports the commit with `git archive` into the throwaway root and installs that folder; the `SOURCE:` line says which happened and why. It never forwards a credential to either path. A commit that is only an ancestor of a branch head, not a head or tag itself, takes the archive path too, which installs the same code.

It keeps `env -i` for every command except the deliberate fake-token injection of A4. The rule for the two values, which `e2e-install.sh` (Task 19) must follow:

- Only scenario A4 reads `GH_TOKEN` and `ANTHROPIC_API_KEY` from its caller's environment, where row A4 puts them for that one call. Every other scenario runs with `env -i` and never forwards them, so a real token in the runner's shell cannot reach an install.
- For A4 the script must stop with `RESULT: RED:` and no install if either value is missing or is not a fake of the shape row A4 builds (36 characters, ending in a run of `q`).
- The script never prints either value. For A4 it prints exactly one line, `A4: injected GH_TOKEN len=<n> ANTHROPIC_API_KEY len=<n>`, with the two lengths and nothing else. Row A4 greps for that line: a missing line means the script never saw the values and the row is `RED`.
