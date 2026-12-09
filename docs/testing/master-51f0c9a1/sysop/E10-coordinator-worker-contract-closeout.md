# Sysop E2E Test Guide: coordinator session, worker contract and closeout (master anchor 51f0c9a1)

Anchor: 51f0c9a1 (untagged, version metadata 6.1.0)

- **Capability:** the coordinator is the long-running session that plans a project's work, starts one Orca worker per Task and reads each worker's report (`/sc:coordinator`). The worker contract (`WORKER-CONTRACT.md`) is the rulebook both sides follow. `/sc:closeout <PR>` settles a pull request after it merged: it checks the merge, decides whether the issue is done and closes it or leaves a note, and settles the work report entry and the worker's Orca task.
- **Audience:** system operator (the person who runs the coordinator, or who sets up the host the coordinator runs on).
- **Supersedes:** nothing. No v5.0.0 sysop guide covers these (`docs/testing/v5.0.0/sysop/` holds E01 and E02 only). `/sc:coordinator` and `/sc:closeout` did not exist at `v6.0.0` (`git show v6.0.0:src/superclaude/commands/coordinator.md` and `.../closeout.md` both fail); `WORKER-CONTRACT.md` did.
- **Gate:** these are person or coordinator commands, never worker commands, and the gate is a mix of rules and one real check:
  - Wave 0 of `/sc:coordinator` runs a loader that must print the running Orca's orchestration guide. If it cannot (no `orca` command, command failed, timed out, or empty text), the session starts no worker (`src/superclaude/skills/sc-coordinator-protocol/SKILL.md:40-51`, `scripts/load-guide.sh:2-4,17-33`).
  - Both commands are on the never-as-worker list of the contract (`src/superclaude/core/WORKER-CONTRACT.md:24`). A dispatched worker whose brief names one of them must refuse with a body starting `guard refused:` (`WORKER-CONTRACT.md:16,20`). This is a rule the worker session follows; no code stops it.
  - `/sc:closeout` acts only on a pull request that the script `branch-landed.sh` reports as `MERGED` (`src/superclaude/skills/sc-closeout-protocol/SKILL.md:62`). That check is code.
  - The coordinator "holds no standing permission to merge or to close an issue", except the owner's own pull requests under standing order O5 (`src/superclaude/commands/coordinator.md:50`; `WORKER-CONTRACT.md:322`).
- **Source of truth:** `src/superclaude/commands/coordinator.md`, `closeout.md`; `src/superclaude/skills/sc-coordinator-protocol/` (`SKILL.md`, `refs/`, `scripts/load-guide.sh`); `src/superclaude/skills/sc-closeout-protocol/` (`SKILL.md`, `scripts/branch-landed.sh`, `scripts/settle.sh`, `templates/result.md`); `src/superclaude/core/WORKER-CONTRACT.md`. All paths are at commit 51f0c9a1.
- **Est. time:** Part A 20 minutes. Part B not timed.

## What needs what

| Part | Needs | Writes |
|---|---|---|
| A, steps 1 to 6 | a checkout of this repository or an installed build, `bash`, `grep`, `sed`, `timeout` | only inside one throwaway folder under `/tmp` |
| B, steps 7 to 10 | a Claude Code session (model use); steps 8 and 9 also GitHub; step 10 also Orca | session records; step 9 writes GitHub |

Every Part B expected result is marked `UNVERIFIED (not run: needs <x>)`. The author of this guide ran Part A only.

## Preconditions

- Part A reads three trees. Pick one set and keep it for all steps:
  - installed build: `CMD=~/.claude/commands/sc`, `SK=~/.claude/skills`, `WC=~/.claude/WORKER-CONTRACT.md`;
  - or a checkout of commit 51f0c9a1: `CMD=<checkout>/src/superclaude/commands`, `SK=<checkout>/src/superclaude/skills`, `WC=<checkout>/src/superclaude/core/WORKER-CONTRACT.md`.
- `superclaude --version` prints `SuperClaude, version 6.1.0` (version metadata of this anchor, not the `v6.1.0` tag).
- No `orca` command is in `/usr/bin` or `/bin`: `[ ! -e /usr/bin/orca ] && [ ! -e /bin/orca ] && echo OK` prints `OK`. (Step 2 builds a PATH from those two folders plus a stand-in.)
- **Privilege/gate satisfied:** Part A needs none. Part B step 9 needs a sandbox GitHub repository you own, with `origin` pointing at it and `gh auth status` succeeding. Step 10 needs an Orca you may use.
- **Safety.**
  - Part A never calls Orca or GitHub, never runs a paid model and never writes outside `$T`. The loader is run with a stand-in `orca` that you write yourself in `$T`.
  - Never run `/sc:closeout` against a repository you do not own: it posts a note on and may close an issue.
  - A Claude Code session (Part B) writes its own session records under your HOME, as it always does.

### Setup (once, keep this terminal open)

```bash
T=$(mktemp -d /tmp/e10.XXXXXX) && [ -n "$T" ] && echo "$T"
K="$SK/sc-closeout-protocol/scripts"
L="$SK/sc-coordinator-protocol/scripts/load-guide.sh"
```

## What you're verifying

- The shipped files exist and the contract and the command files agree on which commands are never workers.
- The coordinator's loader refuses cleanly in each failure case, prints the guide only to the screen and writes no file.
- The closeout scripts refuse bad input before any GitHub call, and the check step rejects an item left without a final status.
- The parts of the coordinator that the code marks "not built" are still not built, so you do not expect them to work.

---

## Part A: no Orca, no GitHub, no model

### Step 1: The files ship

**Do:**

```bash
HOME="$T" superclaude install --list | grep -E 'WORKER|/closeout|/coordinator|/sweep|/worktrees|sc-closeout|sc-coordinator|sc-sweep|Core:|Commands:|Skills:'
```

**Expected result:** in a fresh HOME every file shows `not installed`, which is fine: you are checking the names exist. Lines include `WORKER-CONTRACT.md`, `/closeout`, `/coordinator`, `/sweep`, `/worktrees`, `sc-closeout-protocol`, `sc-coordinator-protocol`, `sc-sweep-protocol`, and the totals `Core: 15 available, 0 installed`, `Commands: 38 available, 0 installed`, `Skills: 30 available, 0 installed` (counts for the anchor, `master`; they are not counts of the `v6.1.0` tag). `/worktrees` has no skill: its command runs a script instead (`worktrees.md:48-54`).

Source: `superclaude install --list` run at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 2: The coordinator's loader in every state

The loader runs `orca skills get orchestration` under `timeout` and prints the text. You test it with stand-ins, so no real Orca runs.

**Do:**

```bash
mkdir -p "$T/fake-ok" "$T/fake-blank" "$T/fake-fail"
printf '#!/bin/sh\necho "FAKE ORCHESTRATION GUIDE line 1"\necho "line 2"\n' > "$T/fake-ok/orca"
printf '#!/bin/sh\nprintf "   \\n\\n"\n' > "$T/fake-blank/orca"
printf '#!/bin/sh\nexit 5\n' > "$T/fake-fail/orca"
chmod +x "$T"/fake-*/orca
env -i PATH=/usr/bin:/bin HOME="$T" bash "$L"; echo "exit=$?"
env -i PATH="$T/fake-ok:/usr/bin:/bin" HOME="$T" bash "$L"; echo "exit=$?"
env -i PATH="$T/fake-blank:/usr/bin:/bin" HOME="$T" bash "$L"; echo "exit=$?"
env -i PATH="$T/fake-fail:/usr/bin:/bin" HOME="$T" bash "$L"; echo "exit=$?"
env -i PATH="$T/fake-ok:/usr/bin:/bin" HOME="$T" LOAD_GUIDE_TIMEOUT=0 bash "$L"; echo "exit=$?"
env -i PATH="$T/fake-ok:/usr/bin:/bin" HOME="$T" LOAD_GUIDE_TIMEOUT=abc bash "$L"; echo "exit=$?"
env -i PATH="$T/fake-ok:/usr/bin:/bin" HOME="$T" LOAD_GUIDE_TIMEOUT=5 bash "$L"; echo "exit=$?"
find "$T" -type f -not -path "$T/fake-*"
```

**Expected result:**

| Case | Output | Exit |
|---|---|---|
| no `orca` on PATH | `E-COORD-NO-GUIDE: command failed (exit 127)` on standard error | 3 |
| stand-in prints two lines | `FAKE ORCHESTRATION GUIDE line 1` then `line 2` on standard output | 0 |
| stand-in prints only blanks | `E-COORD-NO-GUIDE: empty guide text` | 4 |
| stand-in exits 5 | `E-COORD-NO-GUIDE: command failed (exit 5)` | 3 |
| `LOAD_GUIDE_TIMEOUT=0` | `E-COORD-NO-GUIDE: invalid LOAD_GUIDE_TIMEOUT (0)` | 3 |
| `LOAD_GUIDE_TIMEOUT=abc` | `E-COORD-NO-GUIDE: invalid LOAD_GUIDE_TIMEOUT (abc)` | 3 |
| `LOAD_GUIDE_TIMEOUT=5` | the two guide lines | 0 |

The last `find` prints nothing: the loader wrote no file (the guide "goes to standard output only; it is never written to a file here"). A limit must be a positive whole number because GNU `timeout` reads `0` as "no limit", which would let a hung command block startup (`load-guide.sh:8-15`). The default limit is 60 seconds (`:9`).

Source: `src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh:2-4` (exit codes), `:8-15` (limit), `:17-33` (run and output); `refs/orca-guide.md` (exit table); real run at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 3: What the coordinator does not have yet

The command file says the other waves arrive "with later items" (`coordinator.md:16`). This step shows the state so you do not expect more than exists.

**Do:**

```bash
grep -l 'placeholder' "$SK"/sc-coordinator-protocol/refs/*.md
echo ---
grep -L 'placeholder' "$SK"/sc-coordinator-protocol/refs/*.md
superclaude coordinator --help; echo "exit=$?"
superclaude orchestrator --help; echo "exit=$?"
```

**Expected result:** the first list holds eight refs: `chain.md`, `closeout.md`, `merge-gate.md`, `plan-approval.md`, `pull-request.md`, `start-worker.md`, `wake.md`, `watch.md` (waves 1 to 8). The second holds two: `orca-guide.md` (wave 0) and `return-contract.md` (wave 9). Both `superclaude coordinator --help` and `superclaude orchestrator --help` print `Error: No such command '...'.` and exit 2: the `superclaude coordinator` verbs that the wave table names (`wake-check`, `merge-gate`, `report-entry` and others) and `superclaude orchestrator report-entry` do not exist at this anchor. This is a recorded gap, not a failure of your install. Closeout knows it: its entry step answers `ENTRY escalated ... why=surface_absent` when `superclaude orchestrator report-entry --help` fails (`settle.sh:1174-1175`).

Source: `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:57-68` (wave table), `refs/*.md` ("Scaffolding: this file is a placeholder", "verb not built yet"); `superclaude coordinator --help` and `orchestrator --help` run at the anchor; `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1163-1198`.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 4: The contract and the command files agree on who is never a worker

**Do:**

```bash
grep -n '^## ' "$WC"
sed -n 24p "$WC" | sed 's/ while the answer.*//' | grep -o '/sc:[a-z-]*' | tr '\n' ' '; echo
for c in agent closeout coordinator git help issue pm sweep swarm-wizard worktrees pr-submit; do
  if [ ! -f "$CMD/$c.md" ]; then echo "missing: $c"
  elif grep -q '^## Unattended mode$' "$CMD/$c.md"; then echo "HAS-SECTION: $c"
  else echo "no-section: $c"; fi
done
grep -l '^## Unattended mode$' "$CMD"/*.md | wc -l
```

**Expected result:**

- The five section headings of the contract, at these lines in the source file: `9:## 1. Terms`, `28:## 2. Command-side rules`, `51:## 3. Worker-session duties`, `81:## 4. Coordinator rules`, `481:## 5. Coordinator brief template`. (An installed copy is a copy of the same file, so the numbers match.)
- The second command prints: `/sc:agent /sc:closeout /sc:coordinator /sc:git /sc:help /sc:issue /sc:pm /sc:sweep /sc:swarm-wizard /sc:worktrees /sc:pr-submit`. That is the never-as-worker list; `/sc:pr-submit` is on it "while the answer to decision D3 keeps it off workers" and has one exception (a governed work agent at level `full-submit`, `WORKER-CONTRACT.md:24`).
- The loop prints `no-section: <name>` eleven times and no `missing:` or `HAS-SECTION:` line. A command with no `## Unattended mode` section cannot take `--unattended`, which is what the brief guard checks (`WORKER-CONTRACT.md:16-20`).
- The last command prints `23`: twenty-three command files have the section at this anchor (`adversarial`, `analyze`, `auggie-review`, `brainstorm`, `business-panel`, `cleanup-audit`, `cleanup`, `cli-eval`, `design`, `document`, `explain`, `graph`, `impact`, `init-lite`, `recommend`, `reflect`, `release-split`, `research`, `spec-panel`, `task`, `test`, `troubleshoot`, `workflow`). The number is for `master` at 51f0c9a1 and changes when a command gains the section. A `HAS-SECTION` line for a never-as-worker command would be a finding.

Source: `src/superclaude/core/WORKER-CONTRACT.md:9,24,28,51,81,481`; real run at the anchor over `src/superclaude/commands/`.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 5: Closeout's truth check refuses bad input before any GitHub call

`branch-landed.sh` decides whether a pull request merged. Its argument and origin checks run before any `gh` call. Do not give it a bare number inside a real checkout here: that would reach GitHub.

**Do:**

```bash
cd "$T"
bash "$K/branch-landed.sh"; echo "exit=$?"
bash "$K/branch-landed.sh" abc; echo "exit=$?"
bash "$K/branch-landed.sh" 0; echo "exit=$?"
bash "$K/branch-landed.sh" https://example.com/x; echo "exit=$?"
bash "$K/branch-landed.sh" 661; echo "exit=$?"
mkdir -p "$T/g/objects" "$T/g/refs" && printf 'ref: refs/heads/main\n' > "$T/g/HEAD"
printf '[core]\n\trepositoryformatversion = 0\n[remote "origin"]\n\turl = https://github.com/example-org/demo.git\n' > "$T/g/config"
GIT_DIR="$T/g" bash "$K/branch-landed.sh" https://github.com/other-org/other/pull/5; echo "exit=$?"
```

**Expected result:** each command prints two lines (a reason on standard error, then the verdict line on standard output) and exits 2:

| Argument | Verdict line |
|---|---|
| none | `UNKNOWN reason=usage` |
| `abc` | `UNKNOWN reason=usage` (reason text `not a pull request number: abc`) |
| `0` | `UNKNOWN reason=usage` |
| `https://example.com/x` | `UNKNOWN reason=usage` (`not a pull request URL`) |
| `661`, in a folder with no git origin | `UNKNOWN reason=no_origin` |
| a URL of another repo, with origin `example-org/demo` | `UNKNOWN reason=foreign_repo` (`the URL names other-org/other, origin is example-org/demo`) |

The other verdicts, which this guide does not produce, are `MERGED ... exit 0`, `OPEN exit 1`, `NONE exit 3`, `CLOSED exit 4`. Only `MERGED` lets closeout go on.

Source: `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:16-27` (verdicts and exit codes), `:62-85` (arguments), `:89-106` (origin, foreign repo); real run at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 6: Closeout's check step rejects an item with no final status

`settle.sh check` reads three lines (`ISSUE`, `ENTRY`, `TASK`) on standard input and fails if one is missing, has an unknown status or an unknown `why=` word. It makes no GitHub or Orca call.

**Do:**

```bash
cd "$T"
bash "$K/settle.sh"; echo "exit=$?"
bash "$K/settle.sh" bogus; echo "exit=$?"
bash "$K/settle.sh" issue abc; echo "exit=$?"
bash "$K/settle.sh" check extra; echo "exit=$?"
printf 'ISSUE settled how=closed_now\nENTRY settled how=entry_written\nTASK settled how=completed\n' | bash "$K/settle.sh" check; echo "exit=$?"
printf 'ISSUE settled how=closed_now\nENTRY escalated why=not_reached\nTASK escalated why=no_orca\n' | bash "$K/settle.sh" check; echo "exit=$?"
printf 'ISSUE settled how=closed_now\nENTRY escalated why=made_up_reason\nTASK settled how=completed\n' | bash "$K/settle.sh" check; echo "exit=$?"
printf 'ISSUE settled how=closed_now\nTASK settled how=completed\n' | bash "$K/settle.sh" check; echo "exit=$?"
printf 'ISSUE in_progress\nENTRY settled how=x\nTASK settled how=completed\n' | bash "$K/settle.sh" check; echo "exit=$?"
```

**Expected result:**

| Command | Output | Exit |
|---|---|---|
| no step | `SETTLE_FAIL usage` (reason on standard error: `usage: settle.sh issue\|audit\|evidence\|entry\|task\|check ...`) | 2 |
| `bogus` | `SETTLE_FAIL usage` (`unknown step bogus`) | 2 |
| `issue abc` | `SETTLE_FAIL usage` (`the pull request must be a number`) | 2 |
| `check extra` | `SETTLE_FAIL usage` (`check takes no arguments`) | 2 |
| three settled lines | `CHECK ok` | 0 |
| two escalated lines with known words (`not_reached`, `no_orca`) | `CHECK ok` | 0 |
| `why=made_up_reason` | `CHECK_FAIL ENTRY` | 2 |
| `ENTRY` line missing | `CHECK_FAIL ENTRY` | 2 |
| `ISSUE in_progress` | `CHECK_FAIL ISSUE` | 2 |

The known `why=` words are read from `refs/settle.md` of the skill (`issue`: `no_issue_named`, `several_issues`, `not_an_issue`, `issue_lookup_failed`, `no_verdict`, `unclear`, `reopened`, `note_failed`, `close_failed`; `entry`: `surface_absent`, `entry_command_failed`; `task`: `no_orca`, `no_orca_run`, `task_lookup_failed`, `write_failed`; any item: `merge_differs`, `not_merged`, `not_reached`). An item must be `settled`, `already_final`, `none_found` or `escalated` with a known word; "never leave an item silently in progress".

Source: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:129-160` (`cmd_check`), `:1327-1338` (steps), `:62-67` (`SETTLE_FAIL`), `:89-96` (PR number); `refs/settle.md` token table; real run at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

---

## Part B: needs a Claude Code session (and more)

### Step 7: `/sc:coordinator` refuses to start without an Orca guide

**Do:** start Claude Code from a shell in which `command -v orca` prints nothing (for example `env PATH=<your PATH without the folder that holds orca> claude`). In the session type `/sc:coordinator`.

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. From the skill text: the session loads the skill, runs the loader (`bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh`), gets exit 3, starts no worker, reports `E-COORD-NO-GUIDE` and its reason (`command failed (exit 127)`), and prints last the result block:

```yaml
coordinator_return:
  issue: null
  pr: null
  outcome: stopped
  escalations: ["<item>: <one sentence: why it waits on a person, and the one next step>"]
  stop: E-COORD-NO-GUIDE
```

Exactly these five keys are allowed. With an Orca that answers, the loader exits 0 and the guide stays in context only; what the session does after that is `UNVERIFIED (not run: needs Orca)`, because waves 1 to 8 are placeholders (step 3).

Source: `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:40-51,87-91`; `refs/return-contract.md` (the block and its five keys).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 8: `/sc:coordinator` and `/sc:closeout` argument rules

**Do:** in a Claude Code session type, one at a time: `/sc:coordinator now`, `/sc:closeout`, `/sc:closeout abc`, `/sc:closeout 5 --bogus`, `/sc:closeout 5 --issue`, `/sc:closeout 5 --issue 1 --issue 2`, `/sc:closeout 5 --entry-key "bad key!"`.

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. From the command files: `/sc:coordinator` prints its usage block and stops with no write for any argument ("this version takes no flags"), after the skill has loaded. `/sc:closeout` prints its usage block and stops, with no write, for each of the other six lines: no `<PR>`; a `<PR>` that is neither a number nor a URL; an unknown flag; a flag with no value; a repeated flag; an `--entry-key` holding anything but letters, digits, `_`, `.` and `-`. A usage stop prints only the usage and no result block.

Source: `src/superclaude/commands/coordinator.md:65-67`; `src/superclaude/commands/closeout.md:40-42`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 9: `/sc:closeout` on a pull request that has not merged, then on one that has

Use a sandbox repository you own, with `origin` pointing at it and a pull request that is still open.

**Do:** in a Claude Code session started inside that checkout, type `/sc:closeout <the open PR number>`.

**Expected result:** `UNVERIFIED (not run: needs GitHub and a Claude Code session)`. From the skill: the truth check prints `OPEN pr=<N> url=<url>`; the skill stops with `E-NOT-MERGED` and the verdict in the message; nothing is written to GitHub, Orca or disk; and one result block is printed last, with `status: stopped`, `verdict: OPEN`, `stop: E-NOT-MERGED` and `null` in the three item fields (`issue`, `entry`, `task` status).

Then merge that pull request yourself, in the sandbox, and type `/sc:closeout <PR> --issue <N>`.

**Expected result:** `UNVERIFIED (not run: needs GitHub)`. From the skill: verdict `MERGED` with `match=` `same`, `differs` or `unchecked`; the session reads the issue's own criteria against what the pull request delivered; a `done` verdict closes the issue once with a note naming who merged; a `not_done` verdict leaves it open with one marked note and hands the unmet criteria back in the result; the words `Fixes`, `Closes` and `Refs` decide nothing. The entry item is expected to read `escalated ... why=surface_absent` because `superclaude orchestrator report-entry` does not exist (step 3). The task item reads `why=no_orca`, `no_orca_run` or `not_reached` unless Orca and a Run are present and `--dispatch` or an exact `<owner>/<repo>#<N>` task title is available. The last printed thing is one `closeout:` block with the keys `pr`, `status`, `verdict`, `merged_by`, `merge_commit`, `match`, `pr_links_issue`, `audit`, `issue`, `entry`, `task`, `escalations`, `stop`. It never says "deployed".

Source: `src/superclaude/skills/sc-closeout-protocol/SKILL.md:60-72,83-97`; `templates/result.md`; `src/superclaude/commands/closeout.md:14-19,52-54`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 10: A worker is refused these commands

**Do:** with an Orca coordinator you control, create a Task whose brief has a line `Command: /sc:closeout 12` and start a worker on it.

**Expected result:** `UNVERIFIED (not run: needs Orca and a live worker)`. From the contract: the worker checks the `Command:` line before running anything; the command is on the never-as-worker list (case 3), so it runs nothing, writes no contract and sends `worker_done --outcome failed` with a body starting `guard refused:`. Doing this with `/sc:coordinator` or `/sc:sweep` is expected to give the same result.

Source: `src/superclaude/core/WORKER-CONTRACT.md:16,20,24`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

---

## Negative / gate check

| Try this (without the right setup) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| Loader with no `orca` on PATH | exit 3, `E-COORD-NO-GUIDE: command failed (exit 127)` | `load-guide.sh:20-23` | ☐ |
| Loader with `LOAD_GUIDE_TIMEOUT=0` | exit 3, refuses "no limit" | `load-guide.sh:8-15` | ☐ |
| `branch-landed.sh` with a URL of another repository | `UNKNOWN reason=foreign_repo`, exit 2 | `branch-landed.sh:102-106` | ☐ |
| `settle.sh check` with an item missing | `CHECK_FAIL <item>`, exit 2 | `settle.sh:136-141` | ☐ |
| A worker brief naming `/sc:closeout` or `/sc:coordinator` | `guard refused:`. `UNVERIFIED (not run: needs a live Orca worker)` | `WORKER-CONTRACT.md:20,24` | ☐ |
| The coordinator merges or closes an issue on its own | not allowed outside standing order O5. A rule, not code: nothing in `/sc:closeout` checks that a go was given. `UNVERIFIED` that any hook blocks it | `coordinator.md:50`; `WORKER-CONTRACT.md:322` | ☐ |

## Cleanup

Everything Part A wrote is under `$T`:

```bash
case "$T" in /tmp/e10.*) rm -rf -- "$T" ;; *) echo "refusing: $T" ;; esac
unset T K L
```

For Part B step 9, the sandbox pull request, issue and note are real GitHub state in a repository you own; close or delete them there if you no longer want them.

## Overall result

☐ **PASS**: Part A passes and every Part B step you could run passes, for build `51f0c9a1`
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `superclaude --version` output and commit `______`
