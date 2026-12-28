# Guard and launch hooks

covers: hook:block-bare-python.sh, hook:require-orca-worktree-agent.sh, hook:reject-workspace-writes.sh, hook:sc-recommend-phase0.sh, hook:launch-job-identity.sh, hook:launch-level-guard.sh, hook:launch-level-pre-push.sh, hook:estimate-agent-guard.sh, hook:worker-stop-guard.sh, hook:run-ledger-record.sh, hook:ask-format-check.sh, hook:block-detached-background.sh, hook:coordinator-project-guard.py

Thirteen hooks that guard commands and launches. Twelve of them already have tests that run the real script with a fed event (the files are named in each entry and run in the CI `Tests` workflow: covered by C1, not repeated here). Those tests run the source copy, so each of those entries only checks the installed copy: the script is there and executable, it parses (`bash -n`, which runs nothing), and its registration in the user `settings.json` is what the entry says. `reject-workspace-writes.sh` has no behaviour test in `tests/` (checked on this tree), so it gets a Tier B run with fed events.

`H` is the hooks folder of the installed candidate (`~/.claude/hooks`) and `SETTINGS` its `settings.json`: both are only read. There is no Tier C step: none of these hooks has a live-session behaviour that the tests cannot see.

## Steps

### Tier A - free smoke on the installed candidate (read only)

Run this tier in one shell: the first entry defines the helper `hookcheck`.

#### hook: block-bare-python.sh

**Do:**

```bash
H="${H:-$HOME/.claude/hooks}"; SETTINGS="${SETTINGS:-$HOME/.claude/settings.json}"
# hookcheck <script>: installed and executable, parses, and how many hook commands in settings.json name it
hookcheck() {
  [ -x "$H/$1" ]; p=$?
  bash -n "$H/$1"; s=$?
  r=$(jq -r --arg s "$1" '[.. | objects | .command? | strings | select(contains($s))] | length' "$SETTINGS")
  echo "$1 present=$p syntax=$s registered=$r"
}
hookcheck block-bare-python.sh
```

**Expected result:** `block-bare-python.sh present=0 syntax=0 registered=1`.

It is a `PreToolUse` hook on `Bash` that blocks bare `python`, `python3`, `pip` and `pip3` with exit 2. Behaviour with a fed event: covered by C1 in `tests/hooks/test_block_bare_python.py`.

**Result:** (the runner fills this in)

#### hook: require-orca-worktree-agent.sh

**Do:**

```bash
hookcheck require-orca-worktree-agent.sh
```

**Expected result:** `require-orca-worktree-agent.sh present=0 syntax=0 registered=1`.

It is a `PreToolUse` hook on `Bash` that blocks `orca worktree create` without `--agent` with exit 2. Behaviour with a fed event: covered by C1 in `tests/hooks/test_require_orca_worktree_agent.py`, `tests/hooks/test_require_orca_worktree_agent_governed.py`.

**Result:** (the runner fills this in)

#### hook: sc-recommend-phase0.sh

**Do:**

```bash
hookcheck sc-recommend-phase0.sh
```

**Expected result:** `sc-recommend-phase0.sh present=0 syntax=0 registered=0`.

It is not registered in the user `settings.json`: a project registers it with the project-relative command `$CLAUDE_PROJECT_DIR/.claude/hooks/sc-recommend-phase0.sh`, so the script only sits installed; it is an advisory reminder that always exits 0. Behaviour with a fed event: covered by C1 in `tests/skills/test_sc_recommend_routing_contract.py`.

**Result:** (the runner fills this in)

#### hook: launch-job-identity.sh

**Do:**

```bash
hookcheck launch-job-identity.sh
```

**Expected result:** `launch-job-identity.sh present=0 syntax=0 registered=1`.

It is a `PreToolUse` hook on `Bash`; an ordinary session is left unchanged. Behaviour with a fed event: covered by C1 in `tests/hooks/test_launch_job_identity.py`.

**Result:** (the runner fills this in)

#### hook: launch-level-guard.sh

**Do:**

```bash
hookcheck launch-level-guard.sh
```

**Expected result:** `launch-level-guard.sh present=0 syntax=0 registered=2`.

It is registered twice: for `UserPromptSubmit` and for the long `PreToolUse` matcher; an ordinary session is allowed and only a bound governed session is restricted. Behaviour with a fed event: covered by C1 in `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_l2_tokens.py`, `tests/hooks/test_launch_level_guard_with_identity.py`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/hooks/test_launch_level_guard_registration.py`.

**Result:** (the runner fills this in)

#### hook: launch-level-pre-push.sh

**Do:**

```bash
hookcheck launch-level-pre-push.sh
```

**Expected result:** `launch-level-pre-push.sh present=0 syntax=0 registered=0`.

It is never registered in `settings.json`: the Orca launcher installs it as the `pre-push` git hook of a worktree. Behaviour with a fed event: covered by C1 in `tests/hooks/test_launch_level_pre_push.py`, `tests/hooks/test_launch_level_pre_push_records.py`.

**Result:** (the runner fills this in)

#### hook: estimate-agent-guard.sh

**Do:**

```bash
hookcheck estimate-agent-guard.sh
echo "agent frontmatter=$(grep -c 'hooks/estimate-agent-guard.sh' ~/.claude/agents/issue-estimator.md)"
```

**Expected result:** `estimate-agent-guard.sh present=0 syntax=0 registered=0` and `agent frontmatter=1`.

It is not registered in `settings.json`: the `issue-estimator` agent declares it in its own frontmatter, so it runs only while that agent runs. Behaviour with a fed event: covered by C1 in `tests/hooks/test_estimate_agent_guard.py`.

**Result:** (the runner fills this in)

#### hook: worker-stop-guard.sh

**Do:**

```bash
hookcheck worker-stop-guard.sh
```

**Expected result:** `worker-stop-guard.sh present=0 syntax=0 registered=1`.

It is a `Stop` hook that logs by default and blocks only in enforce mode, and exits 0 either way. Behaviour with a fed event: covered by C1 in `tests/hooks/test_worker_stop_guard.py`, `tests/hooks/test_worker_stop_guard_block.py`, `tests/hooks/test_worker_stop_guard_cap.py`, `tests/hooks/test_worker_stop_guard_identity.py`, `tests/hooks/test_worker_stop_guard_registration.py`.

**Result:** (the runner fills this in)

#### hook: run-ledger-record.sh

**Do:**

```bash
hookcheck run-ledger-record.sh
```

**Expected result:** `run-ledger-record.sh present=0 syntax=0 registered=0`.

It is not registered in `settings.json` (a separate change registers it): the script is installed and runs only when something calls it. Behaviour with a fed event: covered by C1 in `tests/run_ledger/test_hook.py`.

**Result:** (the runner fills this in)

#### hook: ask-format-check.sh

**Do:**

```bash
hookcheck ask-format-check.sh
```

**Expected result:** `ask-format-check.sh present=0 syntax=0 registered=3`.

It is registered three times (`PreToolUse`, `SubagentStop` and `Stop`, each with an event argument), warns by default, logs, blocks only in enforce mode, and exits 0 either way. Its hook routes are unproven against a live session (the probe has not run), so this entry checks only the installed copy and its registration. Behaviour with a fed event: covered by C1 in `tests/hooks/test_ask_format_check.py`, `tests/hooks/test_ask_format_check_registration.py`.

**Result:** (the runner fills this in)

#### hook: block-detached-background.sh

**Do:**

```bash
hookcheck block-detached-background.sh
```

**Expected result:** `block-detached-background.sh present=0 syntax=0 registered=1`.

It is a `PreToolUse` hook on `Bash` that blocks a call with `run_in_background` true whose command puts a job behind a lone `&`, with exit 2. Behaviour with a fed event: covered by C1 in `tests/hooks/test_block_detached_background.py`.

**Result:** (the runner fills this in)

#### hook: coordinator-project-guard.py

**Do:**

```bash
H="${H:-$HOME/.claude/hooks}"; SETTINGS="${SETTINGS:-$HOME/.claude/settings.json}"
[ -x "$H/coordinator-project-guard.py" ]; p=$?
python3 -c 'import ast,sys; ast.parse(open(sys.argv[1]).read())' "$H/coordinator-project-guard.py"; s=$?
r=$(jq -r '[.. | objects | .command? | strings | select(contains("coordinator-project-guard.py"))] | length' "$SETTINGS")
echo "coordinator-project-guard.py present=$p syntax=$s registered=$r"
```

**Expected result:** `coordinator-project-guard.py present=0 syntax=0 registered=1`.

It is a `PreToolUse` hook on `Bash`, `Read`, `Grep` and `Glob`; a session that is not a coordinator is never refused. Behaviour with a fed event: covered by C1 in `tests/hooks/test_coordinator_project_guard.py`.

**Result:** (the runner fills this in)

### Tier B - hooks run with a fed event in a throwaway HOME

#### hook: reject-workspace-writes.sh

**Do:**

```bash
H="${H:-$HOME/.claude/hooks}"; SETTINGS="${SETTINGS:-$HOME/.claude/settings.json}"
# rw <tool> <path>: the PreToolUse event of a Write or Edit, with no real file behind the path
rw() {
  printf '{"tool_name":"%s","tool_input":{"file_path":"%s"}}' "$1" "$2" | env -i HOME=/tmp/rt-g16-home PATH=/usr/local/bin:/usr/bin:/bin bash "$H/reject-workspace-writes.sh" 2>&1; echo "exit=$?"
}
echo "registered=$(jq -r --arg s reject-workspace-writes.sh '[.. | objects | .command? | strings | select(contains($s))] | length' "$SETTINGS")"
rw Write /tmp/rt-g16/.claude/skills/demo-workspace/out.md
rw Edit /tmp/rt-g16/.claude/skills/demo/SKILL.md
rw Write /tmp/rt-g16/.claude/skills/demo/workspace.md
rw Write /tmp/rt-g16/.dev/eval-workspaces/demo/out.md
printf '{"tool_name":"Write","tool_input":{}}' | env -i HOME=/tmp/rt-g16-home PATH=/usr/local/bin:/usr/bin:/bin bash "$H/reject-workspace-writes.sh"; echo "no path exit=$?"
```

**Expected result:** `registered=0`, then `` Workspace path rejected: write to `.claude/skills/demo-workspace/out.md` blocked. Use `.dev/eval-workspaces/demo/out.md` instead. `` and `exit=2`.

The first call also prints a `Reason:` paragraph that names `.dev/README.md` and `make eval-skill SKILL=demo`. The next three calls print nothing and `exit=0`: a skill folder without the `-workspace` suffix, a file called `workspace.md`, and the correct `.dev/eval-workspaces/` destination are all allowed. The last line is `no path exit=0` (no path, so the hook fails open).

The script is installed in the user's hooks folder but a project registers it with the project-relative command `$CLAUDE_PROJECT_DIR/.claude/hooks/reject-workspace-writes.sh`, which is why `registered=0` here. The hook writes nothing and the paths are never created.

**Result:** (the runner fills this in)

### Tier C - live interactive session

There is no Tier C entry for this group.
