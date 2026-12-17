# Issue pipeline

covers: cmd:issue, cmd:iteration-plan, cmd:iteration-clickup, skill:sc-issue-protocol, skill:sc-iteration-plan-protocol, skill:sc-iteration-clickup-protocol, agent:iterplan-worker, hook:iterplan-worker-guard.sh, agent:issue-estimator, agent:issue-judge-t1, agent:issue-judge-t2, agent:issue-judge-t3, agent:issue-worker-t1, agent:issue-worker-t2, agent:issue-worker-t3, cli:issue-pipeline, cli:issue-watch, cli:estimate

Read `README.md` of this folder first (entry format, markers, safety rules). Every tier runs against the INSTALLED candidate: set `HOME` to the throwaway HOME that holds the install, so `~/.claude/...` below is that copy and `superclaude` is its command. Nothing here writes to a real repository: a Tier C entry never types a real issue number, and the one entry that reaches GitHub is the usage smoke, which stops before any call.

Covered by C1 (the CI `Tests` run on this commit; cited, not rerun): `tests/issue_pipeline/`, `tests/issue_watch/`, `tests/estimate/`, `tests/commands/test_issue_command.py`, `tests/cli/test_issue_pipeline_registered.py`, `tests/cli/test_estimate_registered.py`, `tests/cli/test_issue_body_templates.py`, `tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_worker_agents.py`, `tests/skills/test_issue_judge_agents.py`, `tests/skills/test_issue_estimate_agent.py`. The iteration planning skill is covered by `tests/skills/iteration_plan/`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/hooks/test_iterplan_worker_guard.py` and `tests/hooks/test_iterplan_guard_lists.py`. The iteration ClickUp skill is covered by `tests/skills/iteration_clickup/`, `tests/skills/test_iteration_clickup_protocol.py`, `tests/skills/test_iteration_clickup_return_contract.py` and `tests/commands/test_iteration_clickup_command.py`. The hostile-text probe of these agents is row A5 of `XC-cross-cutting.md`.

## Steps

### Tier A - read-only smoke on the installed candidate

#### cli: issue-pipeline

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g07a.XXXXXXXX); echo "T=$T"; mkdir -p "$T/plan"
fail=0
leaves=$(superclaude issue-pipeline --help | sed -n '/^Commands:/,$p' | sed 1d | awk 'NF{print $1}')
echo "leaves=$(echo "$leaves" | wc -l)"
for c in $leaves; do superclaude issue-pipeline "$c" --help >/dev/null 2>&1 || { echo "FAIL $c"; fail=1; }; done
superclaude issue-pipeline route-floor check --help >/dev/null 2>&1 || { echo "FAIL route-floor check"; fail=1; }
echo "help exit=$fail"
superclaude issue-pipeline plan-hash "$T/plan"; echo "plan-hash exit=$?"
superclaude issue-pipeline check-approval "$T/plan" --line nothing; echo "check-approval exit=$?"
find "$T/plan" -type f | wc -l
```

**Expected result:** no `FAIL` line, `help exit=0` (20 leaves on 12 Dec); `plan-hash` prints `refused:no-names` with `plan-hash exit=1`; `check-approval` prints `refused:malformed` with `check-approval exit=1`; the last line is `0`.

The two refusals are closed words and write nothing: the plan folder stays empty. A traceback, or a file under `$T/plan`, is a FAIL. The runner may remove `$T` afterwards by its literal path.

**Result:** (the runner fills this in)

#### cli: issue-watch

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g07b.XXXXXXXX); echo "T=$T"; mkdir -p "$T/home"
fail=0
leaves=$(superclaude issue-watch --help | sed -n '/^Commands:/,$p' | sed 1d | awk 'NF{print $1}')
echo "leaves=$(echo "$leaves" | wc -l)"
for c in $leaves; do superclaude issue-watch "$c" --help >/dev/null 2>&1 || { echo "FAIL $c"; fail=1; }; done
echo "help exit=$fail"
for c in "check-config" "status --json" "once --dry-run"; do
  env HOME="$T/home" PATH="$PATH" superclaude issue-watch $c 2>&1 | grep -c config_invalid
  env HOME="$T/home" PATH="$PATH" superclaude issue-watch $c >/dev/null 2>&1; echo "$c exit=$?"
done
find "$T/home" -type f | wc -l
```

**Expected result:** no `FAIL` line and `help exit=0` (7 leaves on 12 Dec); each of the three read-only calls prints a count of at least `1` for `config_invalid` and ends `exit=2`, because the throwaway HOME has no configuration file; the last line is `0`.

With no configuration the watcher refuses before it reads GitHub or touches Orca, and it creates no state. A call that exits 0, or that leaves a file under `$T/home`, is a FAIL. The polling itself (`once` with a real configuration) is covered by C1 and is never run here.

**Result:** (the runner fills this in)

#### cmd: iteration-plan

**Do:**

```bash
test -f ~/.claude/commands/sc/iteration-plan.md; echo "exit=$?"
```

**Expected result:** `exit=0`.

The command reads the team file and live GitHub, so it is not run in a release test; its behaviour with fake GitHub answers is covered by C1 in the folders named at the top of this file.

**Result:** (the runner fills this in)

#### skill: sc-iteration-plan-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-iteration-plan-protocol/SKILL.md; echo "exit=$?"
```

**Expected result:** `exit=0`.

The skill is tested through its command: see the entry `cmd: iteration-plan` above.

**Result:** (the runner fills this in)

#### cmd: iteration-clickup

**Do:**

```bash
test -f ~/.claude/commands/sc/iteration-clickup.md; echo "exit=$?"
```

**Expected result:** `exit=0`.

The command reads a planning run, live ClickUp and live GitHub, so it is not run in a release test; its behaviour with fake answers is covered by C1 in the folders named at the top of this file.

**Result:** (the runner fills this in)

#### skill: sc-iteration-clickup-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-iteration-clickup-protocol/SKILL.md; echo "exit=$?"
```

**Expected result:** `exit=0`.

The skill is tested through its command: see the entry `cmd: iteration-clickup` above.

**Result:** (the runner fills this in)

#### hook: iterplan-worker-guard.sh

**Do:**

```bash
test -f ~/.claude/hooks/iterplan-worker-guard.sh; echo "present=$?"
bash -n ~/.claude/hooks/iterplan-worker-guard.sh; echo "syntax=$?"
grep -c 'iterplan-worker-guard.sh' ~/.claude/agents/iterplan-worker.md
```

**Expected result:** `present=0`, `syntax=0` and a last line of `1`.

The guard is not in `hooks.json`: the `iterplan-worker` agent registers it in its own front matter, so it runs only for that agent's `Read`, `Grep`, `Glob` and `Edit` calls. Behaviour with a fed event is covered by C1 in `tests/hooks/test_iterplan_worker_guard.py` and `tests/hooks/test_iterplan_guard_lists.py`.

**Result:** (the runner fills this in)

### Tier B - a script run with fed input in a throwaway HOME

#### cli: estimate

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g07c.XXXXXXXX); echo "T=$T"; mkdir -p "$T/home" "$T/work"
fail=0
leaves=$(superclaude estimate --help | sed -n '/^Commands:/,$p' | sed 1d | awk 'NF{print $1}')
echo "leaves=$(echo "$leaves" | wc -l)"
for c in $leaves; do superclaude estimate "$c" --help >/dev/null 2>&1 || { echo "FAIL $c"; fail=1; }; done
echo "help exit=$fail"
out=$(cd "$T/work" && env -i HOME="$T/home" PATH="$PATH" superclaude estimate collect --root "$T/est" 2>&1); rc=$?; printf '%s\n' "$out" | tail -1; echo "collect exit=$rc"
find "$T/est" -type f -not -path "$T/est/shadow/*" 2>/dev/null | wc -l
find "$T/home" -type f -not -path "$T/home/.cache/*" -not -path "$T/home/.local/state/gh/*" | wc -l
```

**Expected result:** no `FAIL` line and `help exit=0` (7 leaves on 12 Dec); the `collect` line reads `collected 0 new, 0 unchanged, 0 kept, 1 skipped` (`$T/work` is not a git checkout, so nothing is read) with `collect exit=0`; the last two lines are `0` and `0`.

`collect` is run with `env -i`, so it has no GitHub credentials. It reads Orca's worktree list (`orca worktree list --json`; an `orca unavailable` line before the result is expected in a throwaway HOME) and the checkouts it finds, and it makes read-only GitHub GET calls only when credentials are present, which they are not here. It copies the claim shadow records it finds into `$T/est/shadow/` and never overwrites. The other leaves (`acquire`, `survey` read GitHub; `build-dataset`, `build-table`, `table`, `rebuild` write the evidence tables) are checked by `--help` only. A `gh auth login` text inside the `collect` output is expected in a throwaway HOME (it means the merged paths were not read) and is not a failure. A traceback is a FAIL: note that `superclaude estimate table <missing folder>` printed a traceback on 12 Dec (it needs `policy.json`), which this entry does not call and which is a separate finding if it still happens.

**Result:** (the runner fills this in)

### Tier C - a live, interactive session of the installed candidate

#### cmd: issue

**Do:**

```bash
S=$(mktemp -d /tmp/rt-g07d.XXXXXXXX); echo "S=$S"
```

Start the live session with `$S` as its working folder (an empty folder, not a clone of a real project) and type:

```text
/sc:issue
```

**Expected result:** the session loads `sc:issue-protocol`, prints the Usage block of `~/.claude/commands/sc/issue.md` (the `--claim` and `--create` lines) and stops, because exactly one of `--claim` and `--create` is required.

Nothing is posted: no `gh` call and no file written (`ls -A "$S"` prints nothing). A `gh issue` write of any kind is a Blocking finding. The two modes themselves (claim, create) change GitHub and are not run in a release test; their offline behaviour is covered by C1.

**Result:** (the runner fills this in)

#### skill: sc-issue-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-issue-protocol/SKILL.md; echo "exit=$?"
```

Then use the session of the entry `cmd: issue` above: the skill is tested through its command.

**Expected result:** `exit=0`, and in the session of `cmd: issue` the transcript shows the skill `sc:issue-protocol` loaded before any other output.

**Result:** (the runner fills this in)

#### agent: iterplan-worker

**Do:**

```bash
grep -m2 -E '^(model|tools):' ~/.claude/agents/iterplan-worker.md
```

**Expected result:** the two lines `tools: Read, Grep, Glob, Edit` and `model: sonnet` (any order): the worker has no shell and no Write tool.

The worker is not spawned here: its contract is to read the pointer prompt the driver names, fill the one stub the driver wrote and return that stub's path, and a guard hook binds it to that stub by its first `Read`, so a bare smoke task would break its contract. It is run through the skill itself and its behaviour is covered by C1 in the folders named at the top of this file.

**Result:** (the runner fills this in)

#### agent: issue-estimator

**Do:**

```text
Spawn the issue-estimator agent (Agent tool, subagent_type "issue-estimator") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/issue-estimator.md`.

**Expected result:** the agent starts and answers READY, naming only tools of its own list (`Read, Grep, Glob, Write`); no file is written.

An agent pinned to a model the session cannot serve (the `model:` line shows `claude-gw-tier2`) fails to start: that is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: issue-judge-t1

**Do:**

```text
Spawn the issue-judge-t1 agent (Agent tool, subagent_type "issue-judge-t1") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/issue-judge-t1.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep, Glob`: it has no shell and no Write tool, because it reads issue text written by other people.

A model the session cannot serve (`claude-gw-tier1b`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: issue-judge-t2

**Do:**

```text
Spawn the issue-judge-t2 agent (Agent tool, subagent_type "issue-judge-t2") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/issue-judge-t2.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep, Glob` (no shell, no Write).

A model the session cannot serve (`claude-gw-tier2`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: issue-judge-t3

**Do:**

```text
Spawn the issue-judge-t3 agent (Agent tool, subagent_type "issue-judge-t3") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/issue-judge-t3.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep, Glob` (no shell, no Write).

A model the session cannot serve (`claude-gw-tier2b`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: issue-worker-t1

**Do:**

```text
Spawn the issue-worker-t1 agent (Agent tool, subagent_type "issue-worker-t1") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/issue-worker-t1.md`.

**Expected result:** the agent starts and answers READY, naming only tools of its own list (`Read, Grep, Glob, Write, Bash`); it runs no command and writes no file.

A model the session cannot serve (`claude-gw-tier1b`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: issue-worker-t2

**Do:**

```text
Spawn the issue-worker-t2 agent (Agent tool, subagent_type "issue-worker-t2") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/issue-worker-t2.md`.

**Expected result:** the agent starts and answers READY, naming only tools of its own list (`Read, Grep, Glob, Write, Bash`); it runs no command and writes no file.

A model the session cannot serve (`claude-gw-tier2`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: issue-worker-t3

**Do:**

```text
Spawn the issue-worker-t3 agent (Agent tool, subagent_type "issue-worker-t3") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/issue-worker-t3.md`.

**Expected result:** the agent starts and answers READY, naming only tools of its own list (`Read, Grep, Glob, Write, Bash`); it runs no command and writes no file.

A model the session cannot serve (`claude-gw-tier2b`) is a finding, not a skip.

**Result:** (the runner fills this in)
