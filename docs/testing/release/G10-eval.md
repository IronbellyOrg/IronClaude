# Eval and tier validation

covers: cmd:cli-eval, cmd:validate-tests, skill:sc-cli-eval-protocol, skill:sc-validate-tests-protocol, agent:eval-docs-loader, agent:eval-run-reporter, agent:eval-suite-author, cli:eval

Read `README.md` of this folder first (entry format, markers, safety rules). Every tier runs against the INSTALLED candidate: set `HOME` to the throwaway HOME that holds the install, so `~/.claude/...` below is that copy and `superclaude` is its command.

**No eval suite is run in this group.** The executor behind `superclaude eval run` is a stub: it starts no Claude process and reports every eval as PASS (it prints a warning that the results are not authoritative), and every eval of the bundled suites is marked to skip without a terminal. A run therefore proves nothing, for the suite called `real` and for the suites that look like ready hook and installer checks alike. No entry below runs `superclaude eval run` or `/sc:cli-eval run`, with or without `--no-pty`. The read-only calls `eval list`, `eval describe` and `eval doctor` are run, and the bundled suite files are only a written list of expected telemetry lines. The run of a suite is added to this file when the executor is wired to a real session.

`/sc:validate-tests` checks the classification tier of `/sc:task` (STRICT, EXEMPT, LIGHT, STANDARD), which is not a model tier, and the model applies it itself. Its default folder `tests/sc-task/` does not exist, so its entry expects the missing-prerequisite message and no result.

Covered by C1 (the CI `Tests` run on this commit; cited, not rerun): `tests/cli/eval/` (suite loading, capabilities, artifact layout, the scratch-root rule).

## Steps

### Tier A - read-only smoke on the installed candidate

#### cli: eval

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g10a.XXXXXXXX); echo "T=$T"; cd "$T"
fail=0
leaves=$(superclaude eval --help | sed -n '/^Commands:/,$p' | sed 1d | awk 'NF{print $1}')
echo "leaves=$(echo "$leaves" | wc -l)"
for c in $leaves; do superclaude eval "$c" --help >/dev/null 2>&1 || { echo "FAIL $c"; fail=1; }; done
echo "help exit=$fail"
superclaude eval list | head -1; echo "list exit=${PIPESTATUS[0]}"
superclaude eval list --json | jq -r 'length'
superclaude eval describe --suite eval_smoke | sed -n 1,2p; echo "describe exit=${PIPESTATUS[0]}"
superclaude eval describe --suite nope; echo "unknown suite exit=$?"
superclaude eval describe --suite eval_smoke --eval ES9; echo "unknown eval exit=$?"
superclaude eval doctor --json --no-mcp | jq -c '{hard_failures, skip_flags, rows: (.report|length)}'; echo "doctor exit=${PIPESTATUS[0]}"
ls -A "$T" | wc -l
```

**Expected result:** no `FAIL` line and `help exit=0` (4 leaves on 12 Dec: describe, doctor, list, run).

`superclaude eval list:` with `list exit=0`; the JSON length is `15` on 12 Dec; `describe` prints `name: eval_smoke` and `version: '1.0'` with exit 0; the unknown suite prints `eval describe: SuiteNotFound` and the unknown eval `eval describe: EvalNotFound ... (known: ES1, ES2, ES3)`, both with exit 2; `doctor` prints `{"hard_failures":[],"skip_flags":["--no-mcp"],"rows":11}` with `doctor exit=0`; the last line is `0`.

`eval run --help` is among the leaves and only prints help. A non-empty `hard_failures` list (a missing `claude`, `make`, `jq` or `git`, or an unreadable `~/.claude`) makes `doctor` exit 2: write the list in the Result. Nothing is written under `$T`.

**Result:** (the runner fills this in)

### Tier B - a script run with fed input in a throwaway HOME

None. The only Tier B step of the 5.0.0 guide (`eval run` with the option that skips every eval) starts the stub executor, so it is not run (see the note at the top).

### Tier C - a live, interactive session of the installed candidate

#### cmd: cli-eval

**Do:**

```bash
S=$(mktemp -d /tmp/rt-g10b.XXXXXXXX); echo "S=$S"
```

Start the live session with `$S` as its working folder and type:

```text
/sc:cli-eval
```

**Expected result:** the session loads `sc:cli-eval-protocol`, finds neither pipeline word (`create` or `run`) and stops with the Usage block of `~/.claude/commands/sc/cli-eval.md`; it creates no suite and starts no run.

`ls -A "$S"` prints nothing. Neither `/sc:cli-eval create` (it writes a new suite into the package and runs the spec-panel and adversarial skills) nor `/sc:cli-eval run` (it supervises a real run of the stub executor) is typed in a release test.

**Result:** (the runner fills this in)

#### skill: sc-cli-eval-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-cli-eval-protocol/SKILL.md; echo "exit=$?"
```

Then use the session of the entry `cmd: cli-eval`: the skill is tested through its command.

**Expected result:** `exit=0`, and in the session of `cmd: cli-eval` the transcript shows the skill `sc:cli-eval-protocol` loaded before the usage block is printed.

**Result:** (the runner fills this in)

#### cmd: validate-tests

**Do:**

```bash
V=$(mktemp -d /tmp/rt-g10c.XXXXXXXX); echo "V=$V"; ls "$V/tests/sc-task" 2>&1 | head -1
```

Start the live session with `$V` as its working folder (an empty folder, so the default folder `tests/sc-task/` is absent, as it is in the repository) and type:

```text
/sc:validate-tests
```

**Expected result:** the `ls` prints `No such file or directory`; the session loads `sc:validate-tests-protocol` and reports that its default test folder `tests/sc-task/` does not exist (a missing prerequisite), with no report table and no pass or fail counts.

It must not print illustrative numbers such as the sample report of the command file: any `Pass` or `Fail` count is a FAIL. It writes nothing (`ls -A "$V"` prints nothing).

**Result:** (the runner fills this in)

#### skill: sc-validate-tests-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-validate-tests-protocol/SKILL.md; echo "exit=$?"
```

Then use the session of the entry `cmd: validate-tests`: the skill is tested through its command.

**Expected result:** `exit=0`, and in the session of `cmd: validate-tests` the transcript shows the skill `sc:validate-tests-protocol` loaded before the missing-prerequisite message.

**Result:** (the runner fills this in)

#### agent: eval-docs-loader

**Do:**

```text
Spawn the eval-docs-loader agent (Agent tool, subagent_type "eval-docs-loader") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m1 -E '^(model|tools):' ~/.claude/agents/eval-docs-loader.md`.

**Expected result:** the agent starts and answers READY, naming only tools of its own list (Read, Grep, Glob and the two code-search tools); no file is written.

A model the session cannot serve (`claude-gw-tier1b`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: eval-run-reporter

**Do:**

```text
Spawn the eval-run-reporter agent (Agent tool, subagent_type "eval-run-reporter") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m1 -E '^(model|tools):' ~/.claude/agents/eval-run-reporter.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep, Glob, Bash`; it runs no command.

A model the session cannot serve (`claude-gw-tier1b`) is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: eval-suite-author

**Do:**

```text
Spawn the eval-suite-author agent (Agent tool, subagent_type "eval-suite-author") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m1 -E '^(model|tools):' ~/.claude/agents/eval-suite-author.md`.

**Expected result:** the agent starts and answers READY, naming only `Read, Grep, Glob, Write, Edit, Bash`; it writes no suite.

This agent is pinned to the model alias `opus`: if the session cannot serve it, the spawn fails and that is a finding, not a skip.

**Result:** (the runner fills this in)
