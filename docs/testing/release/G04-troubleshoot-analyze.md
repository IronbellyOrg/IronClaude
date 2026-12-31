# Troubleshoot and analyze

covers: cmd:troubleshoot, cmd:analyze, skill:sc-troubleshoot-protocol, agent:troubleshoot-analyst, agent:confidence-calibrator, agent:evidence-validator, agent:root-cause-analyst, cli:preflight, hook:preflight-troubleshoot.sh

This file holds the checks of `/sc:troubleshoot`, `/sc:analyze`, the troubleshoot skill, four agents, the `preflight` command group and its hook script. Read `README.md` first. In every step `~` and `superclaude` are those of the throwaway HOME where the candidate was installed.

Covered by C1 (the CI `Tests` run on this commit, not rerun here): everything in `tests/troubleshoot/` except `tests/troubleshoot/backtest/` (the files `test_hardening_*.py`, `test_calibrator_*.py`, `test_diagnostic_worker_contract.py`, `test_codegraph_grounding.py` and the rest of that folder). The folder `tests/troubleshoot/backtest/` needs a full clone and is run in Tier B below.

## Steps

### Tier A - read-only checks of the installed candidate

#### skill: sc-troubleshoot-protocol

Behaviour is tested through `cmd: troubleshoot` (Tier C). This entry proves the installed skill is the one the command loads and that the removed task-file route is gone.

**Do:**

```bash
test -f ~/.claude/skills/sc-troubleshoot-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-troubleshoot-protocol/SKILL.md | grep -c '^name: sc:troubleshoot-protocol'
grep -c 'Skill sc:troubleshoot-protocol' ~/.claude/commands/sc/troubleshoot.md
test -f ~/.claude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md; echo "handoff ref exit=$?"
grep -c 'task-builder' ~/.claude/commands/sc/troubleshoot.md ~/.claude/skills/sc-troubleshoot-protocol/SKILL.md
```

**Expected result:** `exit=0`, then `1`, then `1` or more, then `handoff ref exit=0`, then two lines ending `:0`.

**Result:** (the runner fills this in)

#### cli: preflight

Both commands send nothing: a given type stops before any check, and without the two settings there is nowhere to send.

**Do:**

```bash
superclaude preflight troubleshoot "the report page is slow" --type bug; echo "exit=$?"
env -u JEV_API_URL -u JEV_API_KEY superclaude preflight troubleshoot "the report page is slow"; echo "exit=$?"
```

**Expected result:** one JSON line with `"status":"overridden"`, `"type":"bug"` and `"sent":"no"`, then `exit=0`. Then one JSON line with `"status":"fallback"`, `"reason":"no_key"` and `"sent":"no"`, the line `preflight fallback: no_key; use the keyword list`, and `exit=0`.

**Result:** (the runner fills this in)

#### hook: preflight-troubleshoot.sh

The event holds `--type bug` and both settings are removed, so nothing is sent.

**Do:**

```bash
printf '%s' '{"hook_event_name":"UserPromptExpansion","expansion_type":"slash_command","command_name":"sc:troubleshoot","command_args":"the report page is slow --type bug"}' \
  | env -u JEV_API_URL -u JEV_API_KEY ~/.claude/hooks/preflight-troubleshoot.sh; echo "exit=$?"
```

**Expected result:** one JSON line whose `additionalContext` starts `SC:PREFLIGHT ` and holds `"reason":"type_given"` and `"sent":"no"` (inside the line the quote marks are escaped), no `decision` key, then `exit=0`.

**Result:** (the runner fills this in)

### Tier B - a full clone and a fixture

#### Step 10 - the backtest tests that CI skips (design floor, part 1)

CI checks out a shallow clone with no tags, so the replay tests under `tests/troubleshoot/backtest/` cannot replay history there. Run them once in a full clone, as a normal user.

**Do:**

```bash
[ "$(git rev-parse --is-shallow-repository)" = false ]; echo "full clone exit=$?"
[ "$(id -u)" != 0 ]; echo "not root exit=$?"
uv run pytest tests/troubleshoot/backtest -q -rs; echo "exit=$?"
```

**Expected result:** `full clone exit=0`, `not root exit=0` and `exit=0`.

Write every `SKIPPED` line and its reason in the Result. A skip whose reason is a shallow clone or a missing tag is a SKIP of the row, not a PASS. A skip that names a hardening reference not yet landed is expected and is written down, not counted as a failure.

**Result:** (the runner fills this in)

#### Step 3 - the scratch repository for the troubleshoot session (from D06 Step 3)

**Do:**

reuse: docs/testing/release/guides/D06-plan-implement-review-cap.md Step 3 (Do block; if the G02 run left `/tmp/d06` in place, use that same fixture and do not recreate it)

**Expected result:** `5`, then `NameError: name 'Path' is not defined`, then `5`, and an empty `git status`; `/tmp/d06/proj` is a git repository with one commit.

Run it in the shell of this tier. Remove `/tmp/d06` afterwards by that literal path.

**Result:** (the runner fills this in)

### Tier C - live session of the installed candidate

Set up once, then start one live interactive session in `$S` (never a headless run). The codegraph start hook is switched off so it adds no `.codegraph/` folder, and both Jev settings are removed and then exported empty, so a typed `/sc:troubleshoot` makes no paid call: an empty value counts as not set, and only an exported value reaches a live session that the release-testing script starts.

```bash
S=$(mktemp -d /tmp/rt-g04c.XXXXXXXX); echo "S=$S"
git -C "$S" init -q
printf 'one line of text\n' > "$S/notes.txt"
git -C "$S" add notes.txt && git -C "$S" -c user.name=rt -c user.email=rt@example.invalid commit -q -m fixture
export SUPERCLAUDE_CODEGRAPH_AUTOINIT=0
unset JEV_API_URL JEV_API_KEY
export JEV_API_URL= JEV_API_KEY=
cd "$S"
```

#### cmd: troubleshoot

**Do:** in the live session, type the bare command:

```text
/sc:troubleshoot
```

Then in the shell: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`.

**Expected result:** the command stops because it has neither an issue description nor a `--scope` to triage, asks for them, and `git status` prints nothing.

No `.dev/troubleshoot/` report folder is created.

**Result:** (the runner fills this in)

#### Step 5 - /sc:troubleshoot --fix offers the plan route (from D06 Step 5)

**Do:**

reuse: docs/testing/release/guides/D06-plan-implement-review-cap.md Step 5 (Do blocks; needs Step 3; answer `no` to the offer)

Because the G02 run can leave an empty `.dev/tasks/to-do` folder in `/tmp/d06/proj`, compare the number of packages instead of testing for the folder. Before starting the session, record:

```bash
cd /tmp/d06/proj && echo "before=$(ls .dev/tasks/to-do 2>/dev/null | wc -l)"
```

After the session answered `no`, record again:

```bash
cd /tmp/d06/proj && echo "after=$(ls .dev/tasks/to-do 2>/dev/null | wc -l)"; ls .dev/tasks/to-do 2>/dev/null
```

**Expected result:** a report `.dev/troubleshoot/<slug>-<timestamp>/REPORT.md` that finds the missing `from pathlib import Path`, then an offer that starts `Tier 3 remediation chain is available for this fix.` and ends `Proceed with sc:workflow?  [yes / no]`.

Details for this release: the offer lists four steps (build a phased package via `/sc:workflow`, show the pre-review result, stop and show the literal `/sc:implement <pkg>/<id>.md` command, then `/sc:reflect --mode post`). The first line no longer carries `Route: plan`, and there is no `task-builder` and no `Route: mdtm` offer (the 5.0.0 Step 6 is dropped). After `no` the session prints a `Tier 3 declined` line that ends with the report path; `after` equals `before` and the listing shows no new `TASK-WF-*` folder (no package was built; the `to-do` folder itself may exist and be empty after G02, so a missing folder is not required), and `git status -- src tests` prints nothing. If the report status is `partial` there is no offer: write that as inconclusive and repeat with `--scope src/calc/report.py`.

**Result:** (the runner fills this in)

#### cmd: analyze

`/sc:analyze` has no empty-call stop, so this entry uses its own read-only call on the fixture file. A standalone run writes a file only when `--output` is passed.

**Do:** in the live session, type:

```text
/sc:analyze notes.txt --focus quality --depth quick
```

Then in the shell: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`.

**Expected result:** a short analysis of `notes.txt` in chat that ends with one line `Codegraph: index_state=<state>, checked_at=<UTC>; degraded: <graph:* tokens or none>`; `git status` prints nothing.

With the codegraph start hook switched off, a state other than `fresh` and a `graph:*` token on that line are expected: the run must continue on Grep and Read and must not halt or ask.

**Result:** (the runner fills this in)

#### agent: troubleshoot-analyst

**Do:** record the pinned model and tools, then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/troubleshoot-analyst.md; grep -m1 '^tools:' ~/.claude/agents/troubleshoot-analyst.md | cut -c1-120
```

```text
Use the troubleshoot-analyst agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line.
```

**Expected result:** the agent starts without a model error, replies in text (it may say it expects a lens and a symptom), and calls only tools from its list (read, search and graph tools); `git -C "$S" status --porcelain` prints nothing.

An agent pinned to a model the session cannot serve is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: confidence-calibrator

**Do:** record the pinned model and tools, then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/confidence-calibrator.md; grep -m1 '^tools:' ~/.claude/agents/confidence-calibrator.md
```

```text
Use the confidence-calibrator agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line.
```

**Expected result:** the agent starts without a model error, replies in text (it may say it needs a hypothesis card), and calls only `Read`; `git -C "$S" status --porcelain` prints nothing.

**Result:** (the runner fills this in)

#### agent: evidence-validator

**Do:** record the pinned model and tools, then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/evidence-validator.md; grep -m1 '^tools:' ~/.claude/agents/evidence-validator.md
```

```text
Use the evidence-validator agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line.
```

**Expected result:** the agent starts without a model error, replies in text (it may say it needs a draft report), and calls only `Read`, `Grep` or `Glob`; `git -C "$S" status --porcelain` prints nothing.

**Result:** (the runner fills this in)

#### agent: root-cause-analyst

**Do:** record the pinned model and tools line (this agent has no `tools:` line, so it has every tool), then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/root-cause-analyst.md; grep -c '^tools:' ~/.claude/agents/root-cause-analyst.md
```

```text
Use the root-cause-analyst agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line. Change nothing.
```

**Expected result:** `model: inherit`, a `tools:` count of `0`, then the agent starts, replies in text, and `git -C "$S" status --porcelain` prints nothing.

**Result:** (the runner fills this in)
