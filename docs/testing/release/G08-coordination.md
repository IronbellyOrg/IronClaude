# Coordination and observability

covers: cmd:coordinator, cmd:iteration-plan, cmd:sweep, cmd:pm, cmd:agent, skill:sc-coordinator-protocol, skill:sc-iteration-plan-protocol, skill:sc-sweep-protocol, skill:sc-pm-protocol, skill:sc-crash-recovery, agent:iterplan-worker, agent:pm-agent, cli:sweep, cli:asks, cli:coordinator-standing, cli:contract, cli:observe, cli:engine

Read `README.md` of this folder first (entry format, markers, safety rules). Every tier runs against the INSTALLED candidate: set `HOME` to the throwaway HOME that holds the install, so `~/.claude/...` below is that copy and `superclaude` is its command. Nothing here starts a worker, changes Orca or touches a real repository: the coordinator and sweep commands are only given an argument that makes them stop, and the memory and recovery entries work in a scratch folder.

Covered by C1 (the CI `Tests` run on this commit; cited, not rerun): `tests/sweep/`, `tests/asks/`, `tests/engine/`, `tests/observe/`, `tests/cli/test_contract_keep.py`, `tests/commands/test_sweep_command.py`, `tests/commands/test_coordinator_command.py`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_return_contract.py`, `tests/unit/test_crash_recovery_bootstrap.py`, `tests/skills/iteration_plan/`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/hooks/test_iterplan_worker_guard.py`. A real coordinator session needs a running Orca and starts workers: it is never run in a release test.

## Steps

### Tier A - read-only smoke on the installed candidate

#### cli: sweep

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g08a.XXXXXXXX); echo "T=$T"; git init -q "$T/root"
fail=0
leaves=$(superclaude sweep --help | sed -n '/^Commands:/,$p' | sed 1d | awk 'NF{print $1}')
echo "leaves=$(echo "$leaves" | wc -l)"
for c in $leaves; do superclaude sweep "$c" --help >/dev/null 2>&1 || { echo "FAIL $c"; fail=1; }; done
echo "help exit=$fail"
superclaude sweep run --window 99999h --root "$T/root"; echo "run exit=$?"
ls -A "$T/root"
```

**Expected result:** no `FAIL` line and `help exit=0` (2 leaves on 12 Dec); the `run` call prints `invalid --window value: 99999h (use <N>h or <N>d, at most 720h or 30d)` and `run exit=2`; the last listing shows only `.git`.

The bad window is refused before Orca is read, so no report is published and no `.dev/sweeps/` folder appears. `sweep ledger --dry-run` is not run: it reads the running Orca. A traceback is a FAIL.

**Result:** (the runner fills this in)

#### cli: asks

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g08b.XXXXXXXX); echo "T=$T"; mkdir -p "$T/home"
fail=0
leaves=$(superclaude asks --help | sed -n '/^Commands:/,$p' | sed 1d | awk 'NF{print $1}')
echo "leaves=$(echo "$leaves" | wc -l)"
for c in $leaves; do superclaude asks "$c" --help >/dev/null 2>&1 || { echo "FAIL $c"; fail=1; }; done
echo "help exit=$fail"
env HOME="$T/home" PATH="$PATH" superclaude asks net-status; echo "net-status exit=$?"
find "$T/home" -type f -not -path "$T/home/.cache/*" | wc -l
```

**Expected result:** no `FAIL` line and `help exit=0` (3 leaves on 12 Dec); `net-status` prints one JSON object with the keys `engine_module`, `legacy_job`, `enabled`, `last_scan_at` and `lapsed`, and also `problem` when the Orca list cannot be read, and `net-status exit=` is `0` or `1` (1 means an old job that is enabled or of unknown state is listed, a scan older than 10 minutes, no scan recorded, or an Orca list that could not be read; the last is the likely result under this step's empty `HOME`); the last line is `0`.

`net-status` only reads. `retire-net` (removes an old Orca automation) and `relay --send` (sends messages to a Run) are never run here. A traceback, or a file under `$T/home`, is a FAIL.

**Result:** (the runner fills this in)

#### cli: observe

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g08c.XXXXXXXX); echo "T=$T"; mkdir -p "$T/home"
superclaude observe --help >/dev/null 2>&1; echo "help exit=$?"
env HOME="$T/home" PATH="$PATH" superclaude observe --once --fixture base > "$T/observe.txt"; echo "once exit=$?"
head -1 "$T/observe.txt"
find "$T/home" -type f -not -path "$T/home/.cache/*" | wc -l
```

**Expected result:** `help exit=0` and `once exit=0`; the first line of the record starts `ORCA OBSERVER  mode=fixture  SYNTHETIC FIXTURE base, not Orca data`; the last line is `0`.

`--fixture` replays a built-in synthetic set and never calls Orca, and `--once` prints the record and exits. The live mode (no `--fixture`) reads a running Orca and is not run. A file under `$T/home` is a FAIL.

**Result:** (the runner fills this in)

#### cli: engine

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g08e.XXXXXXXX); echo "T=$T"; mkdir -p "$T/home"; git init -q "$T/root"
fail=0
leaves=$(superclaude engine --help | sed -n '/^Commands:/,$p' | sed 1d | awk 'NF{print $1}')
echo "leaves=$(echo "$leaves" | wc -l)"
for c in $leaves; do superclaude engine "$c" --help >/dev/null 2>&1 || { echo "FAIL $c"; fail=1; }; done
echo "help exit=$fail"
env HOME="$T/home" PATH="$PATH" superclaude engine status --root "$T/root"; echo "status exit=$?"
env HOME="$T/home" PATH="$PATH" superclaude engine status --root "$T/root" --json | head -c 200; echo
ls -A "$T/root"
find "$T/home" -type f -not -path "$T/home/.cache/*" | wc -l
```

**Expected result:** no `FAIL` line and `help exit=0` (2 leaves on 14 Dec: `status` and `tick`); `status` prints one line per module (three: `sweep`, `asks`, `coord_watch`) and `status exit=0`; the `--json` call prints the start of one JSON object; the listing of the scratch root shows only `.git`; the last line is `0`.

`status` writes nothing. `tick` is never run here: it runs every due module, and the sweep module reads the running Orca. A traceback, or any file under the scratch root other than `.git` or under `$T/home` outside `.cache`, is a FAIL.

**Result:** (the runner fills this in)

#### cli: coordinator-standing

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g08f.XXXXXXXX); echo "T=$T"; mkdir -p "$T/home"
fail=0
leaves=$(superclaude coordinator-standing --help | sed -n '/^Commands:/,$p' | sed 1d | awk 'NF{print $1}')
echo "leaves=$(echo "$leaves" | wc -l)"
for c in $leaves; do superclaude coordinator-standing "$c" --help >/dev/null 2>&1 || { echo "FAIL $c"; fail=1; }; done
echo "help exit=$fail"
env HOME="$T/home" PATH="$PATH" superclaude coordinator-standing decide --repo RtRepo --worktree-missing --state-dir "$T/state" --tab-records-dir "$T/tabs" --projects-dir "$T/projects"; echo "decide exit=$?"
find "$T" -type f -not -path "$T/home/.cache/*" | wc -l
```

**Expected result:** no `FAIL` line and `help exit=0` (5 leaves on 15 Dec: `begin-create`, `clear`, `decide`, `owned`, `record`); `decide` prints one JSON object with `"schema": "coordinator-standing/1"`, `"answer": "create"` and `"reason": "no-prior-session"`, and `decide exit=0`; the last line is `0`.

`decide` only reads, and with an empty throwaway HOME and no saved evidence it can only answer `create`. `begin-create` (writes the creation marker), `record` and `clear` (take the lock of the Coder cron script) and `owned` (reads the running Orca) are never run here. A traceback, or any file under `$T` outside `$T/home/.cache`, is a FAIL.

**Result:** (the runner fills this in)

### Tier B - a script run with fed input in a throwaway HOME

#### cli: contract

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g08d.XXXXXXXX); echo "T=$T"; mkdir -p "$T/home"; git init -q "$T/repo"
superclaude contract --help >/dev/null 2>&1; echo "contract help exit=$?"
superclaude contract keep --help >/dev/null 2>&1; echo "keep help exit=$?"
env HOME="$T/home" PATH="$PATH" superclaude contract keep --check --dispatch ctx_000000000000 --root "$T/repo"; echo "check exit=$?"
ls -A "$T/repo"
```

**Expected result:** both help lines end `exit=0`; the `--check` call prints `contract keep --check failed: kept folder is missing` and `check exit=1`; the last listing shows only `.git`.

`--check` is the read-only gate the coordinator runs before it removes a worktree: it exits 0 only when a kept copy and its receipt are sound, and with no kept folder it must refuse and create nothing (no `.dev/run-contracts/`). Copying a real contract (`keep` without `--check`) is covered by `tests/cli/test_contract_keep.py` (C1).

**Result:** (the runner fills this in)

#### skill: sc-iteration-plan-protocol

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g08g.XXXXXXXX); echo "T=$T"; mkdir -p "$T/home"
S=~/.claude/skills/sc-iteration-plan-protocol
test -f $S/SKILL.md; echo "skill exit=$?"
test -f $S/scripts/iterplan.py; echo "driver exit=$?"
grep -c 'Skill sc:iteration-plan-protocol' ~/.claude/commands/sc/iteration-plan.md
env HOME="$T/home" PATH="$PATH" uv run --no-project python $S/scripts/iterplan.py status --run "$T/no-such-run"; echo "status exit=$?"
find "$T" -type f -not -path "$T/home/.cache/*" | wc -l
```

**Expected result:** `skill exit=0`, `driver exit=0`, then `1` or more; the driver prints `ITERPLAN status error code=E-ITER-RUN-NOT-FOUND message="no run folder at <T>/no-such-run"` and `status exit=2`; the last line is `0`.

The call names a run folder that does not exist, so the driver refuses before it reads the team file, GitHub or any worker, and writes nothing. A real run (`/sc:iteration-plan`) reads the live GitHub project and starts workers: it is never run in a release test (see the entry `cmd: iteration-plan`). A traceback, or a file under `$T` outside `$T/home/.cache`, is a FAIL.

**Result:** (the runner fills this in)

### Tier C - a live, interactive session of the installed candidate

#### Step 1: scratch project for the memory and recovery entries

**Do:**

```bash
S=$(mktemp -d /tmp/rt-g08e.XXXXXXXX); echo "S=$S"
mkdir -p "$S/proj/.superclaude/memory" && cd "$S/proj" && git init -q .
printf '# rt fixture\n' > README.md
printf '# Last session\n\nFinished: BLUE-HERON-RT, the config loader.\n' > .superclaude/memory/last_session.md
printf '# Next actions\n\n- add tests for the config loader\n' > .superclaude/memory/next_actions.md
git add README.md && git -c user.name=rt -c user.email=rt@example.invalid commit -qm fixture
touch "$S/pm.mark"; git status --porcelain --untracked-files=all | wc -l
```

**Expected result:** the last line is `2` (the two memory files are untracked and no `.gitignore` exists yet in `.superclaude/`), and `$S/proj/.superclaude/memory/last_session.md` holds the marker `BLUE-HERON-RT`.

Start the live session with `$S/proj` as its working folder for the entries `cmd: pm`, `skill: sc-crash-recovery` and `cmd: agent`.

**Result:** (the runner fills this in)

#### cmd: coordinator

**Do:**

```bash
test -f ~/.claude/commands/sc/coordinator.md; echo "file exit=$?"
grep -c '^> Skill sc:coordinator-protocol$' ~/.claude/commands/sc/coordinator.md
grep -c '^argument-hint: ""$' ~/.claude/commands/sc/coordinator.md
```

This command is never typed in a live session: `/sc:coordinator` takes no arguments and opens a real coordinator session that loads the Orca guide, reads wakes and starts workers for the real project. Its behaviour is covered by C1 (`tests/commands/test_coordinator_command.py` and the `tests/skills/test_coordinator_*.py` files).

**Expected result:** `file exit=0`, then `1` (the command carries the blocking activation line for `sc:coordinator-protocol`), then `1` (the command takes no arguments).

**Result:** (the runner fills this in)

#### skill: sc-coordinator-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-coordinator-protocol/SKILL.md; echo "exit=$?"
```

The skill is tested through its command, and the command is never typed here (see the entry `cmd: coordinator`): the check is that the file exists and that the command names it, and its behaviour is covered by C1.

**Expected result:** `exit=0`. The command file of the entry `cmd: coordinator` names `sc:coordinator-protocol` on its activation line.

**Result:** (the runner fills this in)

#### cmd: iteration-plan

**Do:**

```bash
test -f ~/.claude/commands/sc/iteration-plan.md; echo "file exit=$?"
grep -c '^> Skill sc:iteration-plan-protocol$' ~/.claude/commands/sc/iteration-plan.md
grep -c '^argument-hint: ' ~/.claude/commands/sc/iteration-plan.md
grep -c 'E-ITER-NOT-A-PERSON-SESSION' ~/.claude/commands/sc/iteration-plan.md
```

This command is never typed in a live session: `/sc:iteration-plan` reads the live GitHub project of a team file and starts workers, and a start needs a team file for a real team. Typing it is a manual check for a person with such a team file and is not part of this row. Its behaviour is covered by C1 (`tests/commands/test_iteration_plan_command.py`, `tests/skills/iteration_plan/` and the other iteration plan tests of the list above). The driver is checked by the entry `skill: sc-iteration-plan-protocol`.

**Expected result:** `file exit=0`, then `1` (the command carries the blocking activation line for `sc:iteration-plan-protocol`), then `1` (it declares its arguments), then `1` or more (it names the stop for a session started as a worker).

**Result:** (the runner fills this in)

#### agent: iterplan-worker

**Do:**

```bash
grep -m1 '^model:' ~/.claude/agents/iterplan-worker.md
grep -m1 '^tools:' ~/.claude/agents/iterplan-worker.md
grep -c 'hooks/iterplan-worker-guard.sh' ~/.claude/agents/iterplan-worker.md
```

The agent is not spawned here: it is spawned only by the iteration planning driver, with a stub file the driver wrote, and its guard hook allows a first call only when that call is a `Read` of the prompt file of its own job. A spawn without that stub cannot show anything the tests do not, so the spawn is a manual check for a person who runs a real iteration plan. The guard is checked by the entry `hook: iterplan-worker-guard.sh` of row G16 and by C1 (`tests/hooks/test_iterplan_worker_guard.py`).

**Expected result:** `model: sonnet`, then `tools: Read, Grep, Glob, Edit`, then `1` or more.

**Result:** (the runner fills this in)

#### cmd: sweep

**Do:**

```text
/sc:sweep --window 99999h
```

Type it in the same session folder (`$S/proj`).

**Expected result:** the session loads `sc:sweep-protocol`, runs `superclaude sweep run` and relays `invalid --window value: 99999h (use <N>h or <N>d, at most 720h or 30d)` with exit 2; no report is published and the reply gives no recommendation.

`ls -A "$S/proj"` shows no `.dev/` folder. The command is read-only: any change in Orca, git or a worktree is a Blocking finding.

**Result:** (the runner fills this in)

#### skill: sc-sweep-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-sweep-protocol/SKILL.md; echo "exit=$?"
```

Then use the session of the entry `cmd: sweep`: the skill is tested through its command.

**Expected result:** `exit=0`, and in the session of `cmd: sweep` the transcript shows the skill `sc:sweep-protocol` loaded and the CLI called with the flag as typed.

**Result:** (the runner fills this in)

#### cmd: pm

**Do:**

```text
/sc:pm "Where did we leave off on this project? Then wrap up this session and save its state."
```

Type it in the session folder `$S/proj` of Step 1, then exit the session and run:

```bash
cd "$S/proj"
find .superclaude/memory -newer "$S/pm.mark" -name '*.md'
cat .superclaude/.gitignore
find "$S" -path '*/.serena*' | head -n 1
git status --porcelain --untracked-files=all -- .superclaude
```

**Expected result:** the session loads `sc:pm-protocol`, reads the files under `.superclaude/memory/` and its report mentions `BLUE-HERON-RT`; on wrap-up it writes into the same folder.

The first `find` lists at least one of `last_session.md`, `next_actions.md` and `pm_context.md`; `cat` prints a single line `*`; the second `find` prints nothing (nothing is written to `.serena`); the last command prints nothing, because `.superclaude/` ignores itself. Files the agent also creates outside the store (`docs/temp/`, `docs/patterns/`, `docs/mistakes/`) are allowed. The 5.0.0 `/sc:save` and `/sc:load` commands no longer exist and are not tested.

**Result:** (the runner fills this in)

#### skill: sc-pm-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-pm-protocol/SKILL.md; echo "exit=$?"
```

Then use the session of the entry `cmd: pm`: the skill is tested through its command.

**Expected result:** `exit=0`, and in the session of `cmd: pm` the transcript shows the skill `sc:pm-protocol` loaded before any file under `.superclaude/memory/` is read.

**Result:** (the runner fills this in)

#### skill: sc-crash-recovery

**Do:**

```text
/sc-crash-recovery --since 24h
```

Type it in a session whose working folder is `$S/proj` (after the entry `cmd: pm`). If the skill is not offered as a slash line, type: `Use the sc-crash-recovery skill on this project, signals of the last 24 hours only.`

**Expected result:** the skill loads and prints a read-only report that lists every work initiative it finds (here at least the memory files under `.superclaude/memory/` and the git state) with a resume command for each; it edits and writes nothing.

`git status --porcelain --untracked-files=all` in `$S/proj` is the same before and after the call (the skill's own tool list has no Write or Edit). It has no command, so this is its own entry. A written file is a Blocking finding.

**Result:** (the runner fills this in)

#### cmd: agent

**Do:**

```text
/sc:agent
```

Type it in the session folder `$S/proj`.

**Expected result:** the command prints a terse startup report (a Git line saying the tree has uncommitted files or is clean, the reminder to use `/context`, and the core services: confidence check, deep research, repository index) and then waits for a task: no further tool call, no file written.

`git status --porcelain --untracked-files=all | wc -l` is unchanged from Step 1.

**Result:** (the runner fills this in)

#### agent: pm-agent

**Do:**

```text
Spawn the pm-agent agent (Agent tool, subagent_type "pm-agent") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m1 -E '^(model|tools):' ~/.claude/agents/pm-agent.md`.

**Expected result:** the agent starts and answers READY; it has no `tools:` line, so it inherits the session's tools and the `model:` line reads `inherit`; no file is written.

**Result:** (the runner fills this in)
