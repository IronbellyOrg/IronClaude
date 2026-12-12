# Sysop E2E Test Guide: worktree cleanup, `/sc:worktrees` (master anchor 51f0c9a1)

Anchor: 51f0c9a1 (untagged, version metadata 6.1.0)

- **Capability:** `/sc:worktrees` runs `scripts/worktree_cleanup.py`, which lists the git worktrees of our own repositories, says for each one why it is kept or removable, saves a finished worktree's `.dev/` files to the evidence repository, and removes a worktree only when its work is provably safe. A "worktree" is a second working folder of the same repository, which Orca creates for each task.
- **Audience:** system operator, that is the person who owns the checkouts, or the coordinator acting on that person's yes.
- **Supersedes:** nothing. No v5.0.0 guide covers it, and neither the script nor the command existed at `v6.0.0` (`git show v6.0.0:scripts/worktree_cleanup.py` and `git show v6.0.0:src/superclaude/commands/worktrees.md` both fail).
- **Gate:** removal is the gated act, and the gate is code in the script, backed by rules in the command file:
  - Nothing is removed unless `--apply` is typed. The script's own help says so: "Nothing is removed unless --apply is given. archive is the one verb that writes without it" (`scripts/worktree_cleanup.py:17-18,4525-4527`).
  - A worktree is removed only when all eight rules hold; the first rule that fails is the reason shown (`scripts/worktree_cleanup.py:2206-2231`, rules `:2031-2203`; listed in step 6).
  - `/sc:worktrees` is on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:24`; `src/superclaude/commands/worktrees.md:17`). The coordinator may run `list`, then `archive <worktree>` and `retire <worktree> --apply` only after the person's yes for that exact worktree, and may not pass `--as` or run `prune` (`worktrees.md:76,83-84`). Those last limits are rules the command file states; no code checks who is calling.
- **Source of truth:** `scripts/worktree_cleanup.py` (parser `:4521-4581`, verbs `:4921-5100`, rules `:2031-2231`, summary `:4873-4914`), `src/superclaude/commands/worktrees.md`. All paths are at commit 51f0c9a1.
- **Est. time:** Part A 10 minutes. Part B 15 minutes plus your reading time.

## Scope of this guide

This guide never removes a worktree and has no step that does. `retire <worktree> --apply` and `prune --apply` delete a worktree that this guide did not create, so they are outside what a test guide may ask you to do. Their behaviour is described in "What the removal verbs do" at the end for your information; it was read from the code and not run (`UNVERIFIED (not run: removal is out of scope)`).

| Part | Needs | Writes |
|---|---|---|
| A, steps 1 to 4 | `uv`, `git`, a checkout of this repository | only inside one throwaway folder under `/tmp` |
| B, steps 5 to 8 | a running Orca, `gh` signed in, a real checkout of one of our repositories with worktrees | `list` and the `--out` files; the landed check can run `git fetch` (see step 6) |

Every Part B expected result is marked `UNVERIFIED (not run: needs <x>)`. The author could run Part A only.

## Preconditions

- The script is `scripts/worktree_cleanup.py` of your checkout of commit 51f0c9a1. Set `S` to its absolute path.
- `uv` is installed (`uv --version` prints a version).
- **Privilege/gate satisfied:** Part A needs none. Part B reads GitHub and Orca as you; it needs your normal `gh` login and a running Orca.
- **Safety.**
  - Part A runs with a throwaway `HOME`, an empty environment (`env -i`) and a PATH that has no `orca` command, from a folder that is not a git checkout. With those three, the script finds no repository and no worktree, so it cannot reach GitHub or remove anything.
  - Do not run any command of Part A from inside a git checkout: the script would then use that checkout as "the current repo" and call `gh`.

### Setup (once, keep this terminal open)

```bash
S=/absolute/path/to/your/checkout/scripts/worktree_cleanup.py
T=$(mktemp -d /tmp/e11.XXXXXX) && [ -n "$T" ] && echo "$T"
mkdir "$T/cwd" && cd "$T/cwd"
git rev-parse --git-dir 2>&1 | head -1
SAFE="$(dirname "$(command -v uv)"):/usr/bin:/bin"
env PATH="$SAFE" sh -c 'command -v orca || echo "no orca on this PATH (good)"'
wcl() { env -i HOME="$T" PATH="$SAFE" uv run --offline --no-project python -I "$S" "$@"; }
```

Check before going on: the `git rev-parse` line must say `fatal: not a git repository ...`, and the next line must say `no orca on this PATH (good)`. If either is different, stop and fix it: the first means `/tmp` is inside a git checkout, the second means an `orca` command sits next to `uv`.

## What you're verifying

- The help text states the removal gate and the verbs.
- Every usage mistake stops with exit 64 before anything is read.
- With Orca missing and no repository, the script fails closed: it names the problem, removes nothing, and `prune` still writes its (empty) report files only under `--out`.
- Against a real checkout, the table says why each worktree is kept or removable, and the dry runs remove nothing.

---

## Part A: no Orca, no GitHub

### Step 1: The help text

**Do:**

```bash
wcl --help
wcl archive --help
```

**Expected result:** the first command prints `usage: worktree_cleanup [-h] {list,archive,retire,prune} ...`, the description `Remove git worktrees of our own repos once their work is finished. Nothing is removed unless --apply is given. archive is the one verb that writes without it: it saves to the evidence repo and removes nothing.`, one line for each of `list` ("print the table of every worktree; never removes anything"), `archive` ("save one worktree's .dev files to the evidence repo (writes there with or without --apply); never removes anything"), `retire` ("remove one worktree whose work is safe (needs --apply)") and `prune` ("run the same decision for every worktree (removes only with --apply)"), and ends `Flags of every verb: --apply (really remove) and --out DIR (table files and locks).` The second prints `usage: worktree_cleanup archive [-h] [--as LABEL] [--apply] [--out OUT] worktree` and the `--as` text: `why the worktree is finished without a merged pull request: oneoff, abandoned, cancelled, detached, closed-pr<N> or landed-pr<N>`. `--out` says `folder for the table files and locks (default ~/.local/state/worktree-cleanup); never inside a worktree`. Both exit 0. (`list`, `retire` and `prune --help` show `--apply` and `--out`; `--as` exists on `archive` and `retire` only.)

Source: `scripts/worktree_cleanup.py:4521-4581`; `wcl --help`, `archive --help`, `list --help`, `retire --help`, `prune --help` run at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 2: Usage mistakes exit 64

**Do:**

```bash
wcl; echo "exit=$?"
wcl bogus; echo "exit=$?"
wcl retire; echo "exit=$?"
wcl archive; echo "exit=$?"
wcl archive x --as bogus; echo "exit=$?"
wcl retire x --as closed-pr; echo "exit=$?"
wcl list --unknown; echo "exit=$?"
wcl list --out; echo "exit=$?"
```

**Expected result:** every command prints a `usage:` block and one `error:` line on standard error and exits **64** (the script replaces argparse's usual status 2 with 64):

| Command | `error:` text |
|---|---|
| no verb | `the following arguments are required: {list,archive,retire,prune}` |
| `bogus` | `argument {list,archive,retire,prune}: invalid choice: 'bogus' (choose from list, archive, retire, prune)` |
| `retire`, `archive` | `the following arguments are required: worktree` |
| `--as bogus` | `argument --as: invalid reason 'bogus': use one of oneoff, abandoned, cancelled, detached, closed-pr<N>, landed-pr<N>` |
| `--as closed-pr` | the same text (the label needs a number, `closed-pr12`) |
| `list --unknown` | `unrecognized arguments: --unknown` |
| `list --out` | `argument --out: expected one argument` |

Source: `scripts/worktree_cleanup.py:101` (`EXIT_USAGE = 64`), `:4500-4518` (labels, `UsageParser`), `:4521-4581`; real run at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 3: No Orca and no repository: the script fails closed

**Do:**

```bash
wcl list --out "$T/out"; echo "exit=$?"
wcl retire nonesuch --out "$T/out"; echo "exit=$?"
wcl prune --out "$T/out"; echo "exit=$?"
ls "$T/out"
```

**Expected result:**

- `list` prints `failed: Orca unavailable: the command exited with 127, and the current folder is not a git checkout` (standard error), then an empty table with the header `| repo | folder | branch | in orca | pull request | issues | idle days | size | saved copy | decision | reason |`, a line `summary: removed 0, kept 0, failed 0` and a line `nothing more to do`; exit **69**.
- `retire nonesuch` prints the same `failed:` line and `error: nonesuch is not a git worktree of one of our repos`; exit **69**. (With a readable Orca and no match it would exit 64: 69 means "a lookup failed", and here one did. Source `:5006`.)
- `prune` prints the same `failed:` line, the empty table and summary; exit **69**.
- `ls "$T/out"` lists two files: `prune-<UTC stamp>.json` and `prune-<UTC stamp>.md` (stamp such as `20261208T232044Z`). Only `prune` writes them. The `.md` holds the table, the `.json` holds the same rows, the summary and the list of commands that ran.
- Nothing was removed and nothing was written outside `$T`.

Source: `scripts/worktree_cleanup.py:4615-4641` (`find_worktrees`: Orca unreadable and no git checkout gives that failure), `:4921-4989` (`_run_verb`; table and summary at `:4968-4970`; `prune` files at `:4971-4985`; exit `EXIT_FAILED = 69` at `:102,4986`), `:4904-4914` (summary text), `:1087-1088` (`orca repo list`), `:5002-5006`; real run at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 4: The command file's own checks

**Do:** read, do not run, the "STOP rules" section of `src/superclaude/commands/worktrees.md` and compare with what you saw.

**Expected result:** the command stops, running nothing, for: no verb; a verb that is not one of the four; `archive` or `retire` without a `<worktree>`; an unknown flag; a flag with no value (the script gives exit 64 for each, step 2). It also stops, with the sentence "`/sc:worktrees` runs only inside an IronClaude checkout that has `scripts/worktree_cleanup.py`", when that script is not at the top of the current git checkout. Running the slash command itself needs a Claude Code session, so that last sentence is `UNVERIFIED (not run: needs a Claude Code session)`.

Source: `src/superclaude/commands/worktrees.md:44-46`.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

---

## Part B: against a real checkout (needs Orca and `gh`; not run by the author)

Run these from the top of your own checkout of one of our repositories, with a running Orca and `gh auth status` succeeding. Use your normal shell here, not `wcl`. Keep every `--out` in the throwaway folder so reports do not land in `~/.local/state/worktree-cleanup`.

### Step 5: Orca and the repositories it knows

**Do:**

```bash
uv run --no-project python scripts/worktree_cleanup.py list --out "$T/out"; echo "exit=$?"
```

**Expected result:** `UNVERIFIED (not run: needs Orca and gh)`. From the code: no `failed:` line; a table with one row per worktree of every repository Orca lists (`orca repo list --json`), or of the current repository when Orca lists none (a `note:` line says so); the header is the eleven columns of step 3; a final line `summary: removed 0, kept <N>, failed <F>` with, when worktrees are kept, one line `  kept at rule <k>: <first reason> (<n> worktrees)` per rule. `removed` is always 0 for `list`. Exit 0 when nothing failed to read, 69 when a lookup failed.

Source: `scripts/worktree_cleanup.py:4615-4641`, `:4904-4914`, `:4986`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 6: Read the reasons

**Do:** in the table from step 5, read the `decision` and `reason` columns for each row.

**Expected result:** `UNVERIFIED (not run: needs Orca and gh)` for any particular row. The decision is `removable` or `kept`; for `kept` the reason is the first rule that failed. The reasons the code can print are:

| Rule | What it checks | Reason text you may see |
|---|---|---|
| 1 | a linked worktree of one of our repos | `main checkout`; `folder missing (reported only)`; `origin lookup failed: ...`; `not our repo`; `this is where the script runs`; `locked`; `on the name guard (infrastructure folder)`; `detached HEAD` |
| 2 | its own pull request is merged | `pull request lookup failed: ...`; `no pull request`; `pull request #N is open`; `pull request #N closed, not merged`; `landed check said UNKNOWN` |
| 3 | nothing was added after that pull request | `HEAD is not the pull request's head`; `N commits after the pull request` |
| 4 | every related issue is closed | `issue #N is open` (`(and K more)`); `issue lookup failed` |
| 5 | nothing unsaved | `N changed tracked files`; `N untracked files outside .dev`; `ignored local state: ...`; `saved copy failed: ...` |
| 6 | nothing but its own Orca terminals uses it | `in use: process <pid> (<name>)`; `holds another checkout`; `git operation in progress`; `in use: the process scan failed (...), so everything is kept` |
| 7 | idle for the idle floor | `idle N days (needs 7)`; `created N days ago (needs 7)`; the floor is 7 days unless `WORKTREE_CLEANUP_IDLE_DAYS` is set (`:60,4486-4490`) |
| 8 | not pinned | `pinned in Orca`; `keep file present` (a file named `.worktree-keep` in the worktree); `Orca unavailable, so whether it is pinned is unknown` |

A reason that comes from a fact the script could not read (for example `pull request lookup failed`, `issue lookup failed`, `Orca unavailable`) is counted under `failed` in the summary, not just `kept` (`:1985-1997`, `:4877-4881`). The rules fail closed: a worktree is removable only when every rule passed.

One side effect to know about: for a worktree whose pull request is merged, the script runs the landed check (`skills/sc-closeout-protocol/scripts/branch-landed.sh`), and that script runs `git fetch` of the base branch and of `refs/pull/<N>/head`, which "touches objects and FETCH_HEAD only" (`branch-landed.sh:40-43`; `worktree_cleanup.py:4727-4728`). `list` therefore does not write to the working files of any worktree, but it can write to the object store of a repository.

Source: `scripts/worktree_cleanup.py:2031-2203` (the eight rules).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 7: `retire` without `--apply` removes nothing

**Do:** pick one worktree from the table (a kept one first), then run from a folder outside it:

```bash
uv run --no-project python scripts/worktree_cleanup.py retire <folder name or path> --out "$T/out"; echo "exit=$?"
```

**Expected result:** `UNVERIFIED (not run: needs Orca and gh)`. From the code: it prints that worktree's one-row table. For a kept worktree, then `error: not removable: <reason>` on standard error and exit 64 (69 when the reason is an unread fact). For a removable one, then `dry run: nothing was removed; add --apply to remove it` and exit 0. Run from inside the worktree it prints `error: run retire from outside the worktree` and exits 64. A name that matches several worktrees prints `<name> matches <n> worktrees; give the full path`. Do not add `--apply` in this guide.

Source: `scripts/worktree_cleanup.py:4778-4795` (`resolve_selector`), `:5002-5010`, `:5086-5093`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 8: `prune` without `--apply`, and `--out` inside a worktree

**Do:**

```bash
uv run --no-project python scripts/worktree_cleanup.py prune --out "$T/out"; echo "exit=$?"
ls "$T/out"
uv run --no-project python scripts/worktree_cleanup.py prune --out "<path of one of your worktrees>/x"; echo "exit=$?"
```

**Expected result:** `UNVERIFIED (not run: needs Orca and gh)`. From the code: the first prints the full table and `summary: removed 0, kept <N>, failed <F>`, with ` (<R> removable; dry run, nothing was removed)` appended to the summary when some worktree is removable; exit 0 (69 if a lookup failed). `ls` shows a new `prune-<UTC stamp>.md` and `.json`. The third command prints `error: --out must not be inside a worktree` and exits 64: the script writes nothing inside any worktree, and checks this for every verb.

Source: `scripts/worktree_cleanup.py:4938-4941` (out inside a worktree), `:4968-4985`, `:4904-4909`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

---

## What the removal verbs do (read from the code, not a step)

- `archive <worktree>` saves the untracked and ignored `.dev/` files of one worktree whose pull request merged into the evidence repository (default `IronbellyOrg/run-evidence`, local clone `~/workspaces/run-evidence`, set by `RUN_EVIDENCE_REPO` and `RUN_EVIDENCE_DIR`), checks the copy against GitHub, and prints `VERIFIED` when it matches. It writes there with or without `--apply`, and uses `GH_TOKEN` for the push (`worktree_cleanup.py:17-29,5032-5085`). It removes nothing. Treat it as a write to a shared repository.
- `archive <worktree> --as <label>` is a dry run until `--apply`: it prints the table row and `dry run: nothing was saved; add --apply to save into <folder>`; with `--apply` it also saves tracked edits as patches and local-only commits as a bundle, and refuses when a possible secret is found (`:5037-5067`; `worktrees.md:41`).
- `retire <worktree> --apply` and `prune --apply` remove worktrees that pass all eight rules, closing their Orca terminals and running `orca worktree rm` (`:4176,4373`). They are not run by this guide.

## Negative / gate check

| Try this (without the right setup) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `wcl retire x` with no `--apply` | never removes; with no repository it fails with exit 69 as in step 3 | `:5091-5093` | ☐ |
| `wcl archive x --as bogus` | exit 64, label refused | `:4504-4510` | ☐ |
| `wcl list --out <inside a worktree>` | exit 64, `--out must not be inside a worktree`. `UNVERIFIED (not run: needs a real worktree)` | `:4938-4941` | ☐ |
| A dispatched worker types `/sc:worktrees` | refused by the brief guard. `UNVERIFIED (not run: needs a live Orca worker)` | `WORKER-CONTRACT.md:24`; `worktrees.md:85` | ☐ |
| The coordinator passes `--as` or runs `prune` | not allowed by the command file; no code checks the caller. A gate that is only a rule is a finding worth noting | `worktrees.md:83-84` | ☐ |

## Cleanup

Everything Part A wrote is under `$T`:

```bash
case "$T" in /tmp/e11.*) rm -rf -- "$T" ;; *) echo "refusing: $T" ;; esac
unset -f wcl; unset T S SAFE
```

Part B changed no worktree. If `list` fetched, the only effect is updated objects and `FETCH_HEAD` in a repository.

## Overall result

☐ **PASS**: Part A passes and every Part B step you could run passes, for build `51f0c9a1`
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `commit ______`
