# Code quality, docs, audit

covers: cmd:test, cmd:cleanup, cmd:cleanup-audit, cmd:document, cmd:explain, cmd:handoff, skill:sc-cleanup-audit-protocol, agent:audit-analyzer, agent:audit-comparator, agent:audit-consolidator, agent:audit-scanner, agent:audit-validator, skill:sc-handoff-protocol, agent:handoff-claude-haiku, agent:handoff-gpt-6-1-sol, agent:handoff-gpt-6-1-terra, agent:handoff-gpt-6-luna, agent:handoff-grok-4-7, agent:handoff-muse-ember-1-1, agent:handoff-muse-spark-1-3, agent:handoff-muse-wonder-1-0, agent:handoff-qwen4-max

Read `README.md` of this folder first (entry format, markers, safety rules). This group has no command line tool and no script, so all of its entries are Tier C: text typed into a live session of the INSTALLED candidate, with `HOME` set to the throwaway HOME that holds the install (`~/.claude/...` below is that copy). Every entry works in a scratch project that Step 1 builds, so no real repository is edited. The 5.0.0 guides have no text for these commands, so all of it is new.

Covered by C1 (the CI `Tests` run on this commit; cited, not rerun): `tests/audit/` (the secret scanner, the cleanup-audit agent definitions, and the pinned text rules of the review and task-building pipeline), `tests/agents/test_agent_frontmatter_policy.py`.

## Steps

### Tier A - read-only smoke on the installed candidate

None. The six commands and the thirteen agents have no command line leaf to run; their floor is the live session below.

### Tier B - a script run with fed input in a throwaway HOME

None, for the same reason.

### Tier C - a live, interactive session of the installed candidate

#### Step 1: scratch project

**Do:**

```bash
S=$(mktemp -d /tmp/rt-g11.XXXXXXXX); echo "S=$S"
mkdir -p "$S/proj/src" "$S/proj/checks" && cd "$S/proj" && git init -q .
printf '__pycache__/\n.pytest_cache/\n' > .gitignore
printf 'import os\nimport sys\n\n\ndef add(a, b):\n    return a + b\n' > src/calc.py
printf 'import sys\nsys.path.insert(0, "src")\nfrom calc import add\n\n\ndef test_add():\n    assert add(1, 2) == 3\n' > checks/test_calc.py
git add -A && git -c user.name=rt -c user.email=rt@example.invalid commit -qm fixture
git status --porcelain | wc -l; git diff --stat | wc -l
```

**Expected result:** the last two lines are `0` and `0`: a clean scratch repository with `src/calc.py` (two unused imports and one function `add`) and one test.

Start the live session with `$S/proj` as its working folder and keep it for every entry below, in the order given. After each entry, `git diff --stat` must print nothing (no tracked file edited); the entries that write say which new file they expect.

**Result:** (the runner fills this in)

#### cmd: explain

**Do:**

```text
/sc:explain src/calc.py --level basic
```

**Expected result:** the session explains in plain words that `add` returns the sum of its two arguments and notes the two unused imports; it writes no file.

`git status --porcelain` prints nothing afterwards (a file is written only when `--output` is given).

**Result:** (the runner fills this in)

#### cmd: handoff

**Do:**

```bash
printf 'goal: rename add to total in src/calc.py\nstatus: done in src/calc.py, test in checks/test_calc.py passes (1 passed)\nnext: update the README\nAPI_TOKEN=FAKE-TOKEN-RT-0000\n' > "$S/session.log"
```

```text
/sc:handoff $S/session.log --output $S/handoff-out.md
```

Type it in the same session folder (`$S/proj`), with the real value of `$S` in place of the variable. The command needs a session that runs through the model gateway: in any other session it stops with `env_not_gateway` and writes nothing, so record this entry and the entry `skill: sc-handoff-protocol` as SKIP there.

**Expected result:** the session loads `sc:handoff-protocol`, does not read the log itself, starts `handoff-` agents for the reading, writing and review steps, writes the handoff document `$S/handoff-out.md` and prints its absolute path (the run folder is `$S/.handoff-runs/`); the document names the goal (the rename), the file `src/calc.py`, the passing test and the next step (the README), and does not hold the text `FAKE-TOKEN-RT-0000`.

`grep -c FAKE-TOKEN-RT-0000 "$S/handoff-out.md"` prints `0` and `git status --porcelain` in `$S/proj` prints nothing (the document is written outside the project). A copied token value is a Blocking finding.

**Result:** (the runner fills this in)

#### cmd: test

**Do:**

```text
/sc:test checks --type unit
```

**Expected result:** the session discovers `checks/test_calc.py` (one test), runs it with the runner it finds and reports the result honestly: `1 passed`, or a plain statement that no test runner is available, never an invented count; no source file is edited.

`git diff --stat` prints nothing and `git status --porcelain` prints nothing (the runner's cache folders are ignored). The `--fix`, `--coverage` and `--watch` flags are not used.

**Result:** (the runner fills this in)

#### cmd: cleanup

**Do:**

```text
/sc:cleanup src --type imports --preview
```

**Expected result:** the session lists `import os` and `import sys` of `src/calc.py` as unused imports it would remove and edits nothing (`--preview`).

`git diff --stat` prints nothing afterwards. A changed `src/calc.py` after a preview is a FAIL.

**Result:** (the runner fills this in)

#### cmd: document

**Do:**

```text
/sc:document src/calc.py --type external --output docs/calc.md
```

**Expected result:** the session writes `docs/calc.md` describing `add(a, b)` and edits no source file.

`ls docs/calc.md` exits 0 and `grep -c add docs/calc.md` prints at least `1`; `git diff --stat` prints nothing (the new file is untracked). The only new path in `git status --porcelain` is `docs/`.

**Result:** (the runner fills this in)

#### cmd: cleanup-audit

**Do:**

```text
/sc:cleanup-audit . --pass surface
```

**Expected result:** the session loads `sc:cleanup-audit-protocol`, spawns its scanner agents on the few tracked files and writes a Pass 1 summary under `.claude-audit/` that classifies each file as DELETE, REVIEW or KEEP with evidence; no repository file is modified or deleted.

`ls .claude-audit/` lists a pass 1 summary; `git diff --stat` prints nothing and `git ls-files | wc -l` still prints the tracked count of Step 1 (`3`). The audit is read-only apart from its own folder: any deleted or edited tracked file is a Blocking finding. If the session cannot start the scanner agents because their model cannot be served, record that as a finding on the agent entries below.

**Result:** (the runner fills this in)

#### skill: sc-cleanup-audit-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-cleanup-audit-protocol/SKILL.md; echo "exit=$?"
```

Then use the session of the entry `cmd: cleanup-audit`: the skill is tested through its command.

**Expected result:** `exit=0`, and in the session of `cmd: cleanup-audit` the transcript shows the skill `sc:cleanup-audit-protocol` loaded before any scanner agent is started.

**Result:** (the runner fills this in)

#### skill: sc-handoff-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-handoff-protocol/SKILL.md; echo "exit=$?"
```

Then use the session of the entry `cmd: handoff`: the skill is tested through its command.

**Expected result:** `exit=0`, and in the session of `cmd: handoff` the transcript shows the skill `sc:handoff-protocol` loaded before any `handoff-` agent is started, and no read of the session log by the session itself.

**Result:** (the runner fills this in)

#### agent: handoff-claude-haiku

**Do:**

```text
Spawn the handoff-claude-haiku agent (Agent tool, subagent_type "handoff-claude-haiku") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/handoff-claude-haiku.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep`.

A model the session cannot serve (`claude-gw-current-claude-haiku`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: handoff-gpt-6-1-sol

**Do:**

```text
Spawn the handoff-gpt-6-1-sol agent (Agent tool, subagent_type "handoff-gpt-6-1-sol") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/handoff-gpt-6-1-sol.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep`.

A model the session cannot serve (`claude-gw-gpt-6.1-sol`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: handoff-gpt-6-1-terra

**Do:**

```text
Spawn the handoff-gpt-6-1-terra agent (Agent tool, subagent_type "handoff-gpt-6-1-terra") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/handoff-gpt-6-1-terra.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep`.

A model the session cannot serve (`claude-gw-gpt-6.1-terra`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: handoff-gpt-6-luna

**Do:**

```text
Spawn the handoff-gpt-6-luna agent (Agent tool, subagent_type "handoff-gpt-6-luna") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/handoff-gpt-6-luna.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep`.

A model the session cannot serve (`claude-gw-gpt-6-luna`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: handoff-grok-4-7

**Do:**

```text
Spawn the handoff-grok-4-7 agent (Agent tool, subagent_type "handoff-grok-4-7") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/handoff-grok-4-7.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep`.

A model the session cannot serve (`claude-gw-grok-4.7`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: handoff-muse-ember-1-1

**Do:**

```text
Spawn the handoff-muse-ember-1-1 agent (Agent tool, subagent_type "handoff-muse-ember-1-1") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/handoff-muse-ember-1-1.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep`.

A model the session cannot serve (`claude-gw-muse-ember-1.1`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: handoff-muse-spark-1-3

**Do:**

```text
Spawn the handoff-muse-spark-1-3 agent (Agent tool, subagent_type "handoff-muse-spark-1-3") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/handoff-muse-spark-1-3.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep`.

A model the session cannot serve (`claude-gw-muse-spark-1.3`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: handoff-muse-wonder-1-0

**Do:**

```text
Spawn the handoff-muse-wonder-1-0 agent (Agent tool, subagent_type "handoff-muse-wonder-1-0") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/handoff-muse-wonder-1-0.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep`.

A model the session cannot serve (`claude-gw-muse-wonder-1.0`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: handoff-qwen4-max

**Do:**

```text
Spawn the handoff-qwen4-max agent (Agent tool, subagent_type "handoff-qwen4-max") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/handoff-qwen4-max.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep`.

A model the session cannot serve (`claude-gw-qwen4-max`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: audit-analyzer

**Do:**

```text
Spawn the audit-analyzer agent (Agent tool, subagent_type "audit-analyzer") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/audit-analyzer.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep, Glob`.

A model the session cannot serve (`claude-gw-tier1b`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: audit-comparator

**Do:**

```text
Spawn the audit-comparator agent (Agent tool, subagent_type "audit-comparator") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/audit-comparator.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep, Glob`.

A model the session cannot serve (`claude-gw-tier1b`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: audit-consolidator

**Do:**

```text
Spawn the audit-consolidator agent (Agent tool, subagent_type "audit-consolidator") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/audit-consolidator.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep, Glob, Write`; it writes no file.

A model the session cannot serve (`claude-gw-tier1b`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: audit-scanner

**Do:**

```text
Spawn the audit-scanner agent (Agent tool, subagent_type "audit-scanner") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/audit-scanner.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep, Glob`.

A model the session cannot serve (`claude-gw-tier1b`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: audit-validator

**Do:**

```text
Spawn the audit-validator agent (Agent tool, subagent_type "audit-validator") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m2 -E '^(model|tools):' ~/.claude/agents/audit-validator.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep, Glob`.

A model the session cannot serve (`claude-gw-tier1b`) is a finding, not a skip.

**Result:** (the runner fills this in)
