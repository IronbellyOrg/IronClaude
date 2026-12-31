# Review and reflect

covers: cmd:reflect, cmd:auggie-review, cmd:decide, skill:sc-reflect-protocol, skill:sc-auggie-review-protocol, skill:sc-bare-review, skill:sc-decide-protocol, agent:reflect-reviewer, agent:auggie-reviewer, agent:reuse-auditor, agent:decide-collector, agent:decide-grader, agent:decide-reader, agent:decide-seat-claude-sonnet-5-6, agent:decide-seat-glm-5-4, agent:decide-seat-gpt-6-1-sol, agent:decide-seat-gpt-6-1-terra, agent:decide-seat-gpt-6-luna, agent:decide-seat-grok-4-7, agent:decide-seat-muse-ember-1-1, agent:decide-seat-muse-wonder-1-0, agent:decide-seat-muse-wonder-full-1-0, agent:decide-seat-qwen4-max, cli:reflect, cli:review, cli:secret-scan

This file holds the checks of `/sc:reflect`, `/sc:auggie-review`, their skills, the bare-review skill (it has no command), three reviewer agents, the Decide agents (read-only file checks) and the CLI groups `reflect` and `review`. Read `README.md` first. In every step `~` and `superclaude` are those of the throwaway HOME where the candidate was installed.

The `run` leaf of the `reflect` group starts a headless `claude` session, which the owner's ruling of 16 Nov 2026 keeps out of the release test. This file runs that leaf only with `--dry-run`, and the 5.0.0 steps that run it for real are kept below as `[NOT RUN: 16 Nov ruling]` entries so the gap is visible.

Covered by C1 (the CI `Tests` run on this commit, not rerun here): `tests/cli/reflect/`, `tests/review/`, `tests/skills/test_review_severity_rule.py`, `tests/skills/test_review_severity_mapping.py`, `tests/skills/test_review_old_rule_scan.py`, `tests/skills/test_review_loop_extension.py`, `tests/skills/test_review_prompt_overrides.py`, `tests/skills/test_review_brief_placement.py`, `tests/skills/test_reflect_coverage_parsing.py`, `tests/skills/test_reflect_input_snapshot.py`, `tests/commands/test_auggie_review_remediation_chain.py`, `tests/commands/test_auggie_review_revagent.py`.

## Steps

### Tier A - read-only checks of the installed candidate

#### Step 1 - reflect help, contract status and the removed onboarding flag (from D12 Steps 1 to 3 and 5)

**Do:**

reuse: docs/testing/release/guides/D12-reflect.md Steps 1 to 3 and Step 5 (Do blocks; Step 4 is not reused because it also runs the `run` leaf without `--dry-run`)

**Expected result:** the `reflect` group lists exactly `contract-status` and `run`, `contract-status` prints `state: missing` with exit 0 from a folder with no `.dev/pr-monitor`, and the installed `reflect.md` has no `--onboard`.

Details for this release: the version line is the candidate's. The `run` help still lists `--promote`, `--timeout`, `--depth` (`standard` or `deep` only), `--transport` (`openai_compat` or `stub`), `--reviewers`, `--fix` and `--max-fix-iterations`, and the docstring line `fail-closed verdict code (pass 0 / halted 10 / degraded 11 / blocked 2)`. The `onboarding_ran: false` line is still in the installed `~/.claude/skills/sc-reflect-protocol/SKILL.md`, but its line number is not 676 any more: match on the text. `grep -c -- '--onboard'` of the command file prints 0.

**Result:** (the runner fills this in)

#### Step 6 - the review severity rule (from RB1)

The rule that grades findings, caps fix cycles at three (four reviews) and lets a protocol keep its own severity model is part of the installed output style. The tests that pin it are covered by C1 (`tests/skills/test_review_severity_rule.py`); this step reads the installed copy.

**Do:**

```bash
for p in 'Grade every review finding' 'Minor findings never fail a review' 'at most 3 fix cycles' 'its own severity model' 'CRITICAL / IMPORTANT / MINOR scale'; do printf '%s: ' "$p"; grep -c -- "$p" ~/.claude/output-styles/pragmatic.md; done
```

**Expected result:** five lines, each ending in a number of 1 or more (none ends in `: 0`).

A `0` means the installed output style predates the rule: a plain install keeps an existing output style, so check that the run used a fresh throwaway HOME before calling it a defect.

**Result:** (the runner fills this in)

#### skill: sc-reflect-protocol

Behaviour is tested through `cmd: reflect` (Tier C).

**Do:**

```bash
test -f ~/.claude/skills/sc-reflect-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-reflect-protocol/SKILL.md | grep -c '^name: sc:reflect-protocol'
grep -c 'Skill sc:reflect-protocol' ~/.claude/commands/sc/reflect.md
grep -c 'task-builder' ~/.claude/commands/sc/reflect.md ~/.claude/skills/sc-reflect-protocol/SKILL.md
```

**Expected result:** `exit=0`, then `1`, then `1` or more, then two lines ending `:0` (the removed task-file route is absent).

**Result:** (the runner fills this in)

#### skill: sc-auggie-review-protocol

Behaviour is tested through `cmd: auggie-review` (Tier C).

**Do:**

```bash
test -f ~/.claude/skills/sc-auggie-review-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-auggie-review-protocol/SKILL.md | grep -c '^name: sc:auggie-review-protocol'
grep -c 'Skill sc:auggie-review-protocol' ~/.claude/commands/sc/auggie-review.md
test -f ~/.claude/agents/auggie-reviewer.md; echo "agent exit=$?"
```

**Expected result:** `exit=0`, then `1`, then `1` or more, then `agent exit=0` (the deep depth spawns that agent).

**Result:** (the runner fills this in)

#### skill: sc-decide-protocol

Behaviour is tested through `cmd: decide` (Tier B runs its checks; a live `/sc:decide` run is not part of this entry yet).

**Do:**

```bash
test -f ~/.claude/skills/sc-decide-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-decide-protocol/SKILL.md | grep -c '^name: sc:decide-protocol'
grep -c 'Skill sc:decide-protocol' ~/.claude/commands/sc/decide.md
test -f ~/.claude/skills/sc-decide-protocol/refs/v0-prompt.md; echo "prompt exit=$?"
```

**Expected result:** `exit=0`, then `1`, then `1` or more, then `prompt exit=0` (the `v0` configuration reads that prompt file).

**Result:** (the runner fills this in)

#### agent: decide-collector

**Do:**

```bash
grep -cE '^(model|tools):' ~/.claude/agents/decide-collector.md; grep -m1 '^tools:' ~/.claude/agents/decide-collector.md
```

**Expected result:** `2`, then the `tools:` line of the file, which names neither `Edit` nor `Write`. No model is called.

**Result:** (the runner fills this in)

#### agent: decide-grader

**Do:**

```bash
grep -cE '^(model|tools):' ~/.claude/agents/decide-grader.md; grep -m1 '^tools:' ~/.claude/agents/decide-grader.md
```

**Expected result:** `2`, then the `tools:` line of the file, which names neither `Edit` nor `Write`. No model is called.

**Result:** (the runner fills this in)

#### agent: decide-reader

**Do:**

```bash
grep -cE '^(model|tools):' ~/.claude/agents/decide-reader.md; grep -m1 '^tools:' ~/.claude/agents/decide-reader.md
```

**Expected result:** `2`, then the `tools:` line of the file, which names neither `Edit` nor `Write`. No model is called.

**Result:** (the runner fills this in)

#### agent: decide-seat-claude-sonnet-5-6

**Do:**

```bash
grep -cE '^(model|tools):' ~/.claude/agents/decide-seat-claude-sonnet-5-6.md; grep -m1 '^tools:' ~/.claude/agents/decide-seat-claude-sonnet-5-6.md
```

**Expected result:** `2`, then the `tools:` line of the file, which names neither `Edit` nor `Write`. No model is called.

**Result:** (the runner fills this in)

#### agent: decide-seat-glm-5-4

**Do:**

```bash
grep -cE '^(model|tools):' ~/.claude/agents/decide-seat-glm-5-4.md; grep -m1 '^tools:' ~/.claude/agents/decide-seat-glm-5-4.md
```

**Expected result:** `2`, then the `tools:` line of the file, which names neither `Edit` nor `Write`. No model is called.

**Result:** (the runner fills this in)

#### agent: decide-seat-gpt-6-1-sol

**Do:**

```bash
grep -cE '^(model|tools):' ~/.claude/agents/decide-seat-gpt-6-1-sol.md; grep -m1 '^tools:' ~/.claude/agents/decide-seat-gpt-6-1-sol.md
```

**Expected result:** `2`, then the `tools:` line of the file, which names neither `Edit` nor `Write`. No model is called.

**Result:** (the runner fills this in)

#### agent: decide-seat-gpt-6-1-terra

**Do:**

```bash
grep -cE '^(model|tools):' ~/.claude/agents/decide-seat-gpt-6-1-terra.md; grep -m1 '^tools:' ~/.claude/agents/decide-seat-gpt-6-1-terra.md
```

**Expected result:** `2`, then the `tools:` line of the file, which names neither `Edit` nor `Write`. No model is called.

**Result:** (the runner fills this in)

#### agent: decide-seat-gpt-6-luna

**Do:**

```bash
grep -cE '^(model|tools):' ~/.claude/agents/decide-seat-gpt-6-luna.md; grep -m1 '^tools:' ~/.claude/agents/decide-seat-gpt-6-luna.md
```

**Expected result:** `2`, then the `tools:` line of the file, which names neither `Edit` nor `Write`. No model is called.

**Result:** (the runner fills this in)

#### agent: decide-seat-grok-4-7

**Do:**

```bash
grep -cE '^(model|tools):' ~/.claude/agents/decide-seat-grok-4-7.md; grep -m1 '^tools:' ~/.claude/agents/decide-seat-grok-4-7.md
```

**Expected result:** `2`, then the `tools:` line of the file, which names neither `Edit` nor `Write`. No model is called.

**Result:** (the runner fills this in)

#### agent: decide-seat-muse-ember-1-1

**Do:**

```bash
grep -cE '^(model|tools):' ~/.claude/agents/decide-seat-muse-ember-1-1.md; grep -m1 '^tools:' ~/.claude/agents/decide-seat-muse-ember-1-1.md
```

**Expected result:** `2`, then the `tools:` line of the file, which names neither `Edit` nor `Write`. No model is called.

**Result:** (the runner fills this in)

#### agent: decide-seat-muse-wonder-1-0

**Do:**

```bash
grep -cE '^(model|tools):' ~/.claude/agents/decide-seat-muse-wonder-1-0.md; grep -m1 '^tools:' ~/.claude/agents/decide-seat-muse-wonder-1-0.md
```

**Expected result:** `2`, then the `tools:` line of the file, which names neither `Edit` nor `Write`. No model is called.

**Result:** (the runner fills this in)

#### agent: decide-seat-muse-wonder-full-1-0

**Do:**

```bash
grep -cE '^(model|tools):' ~/.claude/agents/decide-seat-muse-wonder-full-1-0.md; grep -m1 '^tools:' ~/.claude/agents/decide-seat-muse-wonder-full-1-0.md
```

**Expected result:** `2`, then the `tools:` line of the file, which names neither `Edit` nor `Write`. No model is called.

**Result:** (the runner fills this in)

#### agent: decide-seat-qwen4-max

**Do:**

```bash
grep -cE '^(model|tools):' ~/.claude/agents/decide-seat-qwen4-max.md; grep -m1 '^tools:' ~/.claude/agents/decide-seat-qwen4-max.md
```

**Expected result:** `2`, then the `tools:` line of the file, which names neither `Edit` nor `Write`. No model is called.

**Result:** (the runner fills this in)

#### cli: secret-scan

**Do:**

```bash
superclaude secret-scan --help; superclaude secret-scan check; echo "check exit=$?"
```

**Expected result:** the help lists `check`, `collect` and `outputs`. Then `secret-scan: available` and `check exit=0` with the optional extra `secret-scan` installed, else `secret-scan: not available` and `check exit=3`. Nothing is written.

**Result:** (the runner fills this in)

### Tier B - fixtures in a throwaway folder

#### skill: sc-bare-review

This skill has no command: it is called by other commands and runs the swarm CLI. The step checks the installed file and runs the hermetic stub transport, which needs no proxy and no network.

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g03b.XXXXXXXX); echo "T=$T"; mkdir -p "$T/home"
test -f ~/.claude/skills/sc-bare-review/SKILL.md; echo "skill exit=$?"
printf '# Notes\n\nThis fixture holds enough plain text for the preflight. It describes a tiny\nfunction that adds two numbers and returns the sum, with no check on the inputs.\n' > "$T/target.md"
env -i HOME="$T/home" PATH="$PATH" superclaude swarm run --lens bare-review --target "$T/target.md" --output "$T/out" --transport stub; echo "exit=$?"
grep -E '^(status|workers_requested|workers_succeeded):' "$T/out/return-contract.yaml"
```

**Expected result:** `skill exit=0`, `swarm run: dispatched job (mode=lens, workers=3, results=3)`, `exit=0`, then `status: success`, `workers_requested: 3`, `workers_succeeded: 3`.

A target with fewer than 50 non-whitespace bytes stops at preflight with `imm4.target_too_small`: that is the correct refusal, not a defect. The Tier B run writes only under `$T`.

**Result:** (the runner fills this in)

#### cli: reflect

`--help` of every runnable leaf, then two read-only runs. The `run` leaf is called only with `--dry-run`, which prints the plan of the route that would run and writes nothing.

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g03r.XXXXXXXX); echo "T=$T"
for c in "" contract-status run; do superclaude reflect $c --help >/dev/null; echo "reflect [$c] help exit=$?"; done
(cd "$T" && superclaude reflect contract-status | sed -n '1,2p'; echo "contract-status exit=${PIPESTATUS[0]}")
mkdir "$T/repo" && cd "$T/repo" && git init -q . && printf 'hello\n' > app.txt && git add app.txt
git -c user.name=rt -c user.email=rt@example.invalid commit -q -m base
printf -- '---\nid: TASK-RT\nstatus: Doing\n---\n\n# Task: say hello\n\n- [x] Write app.txt\n' > TASK.md
env -u ANTHROPIC_MODEL superclaude reflect run "$T/repo/TASK.md" --dry-run --base HEAD | sed -n '1,2p' | cut -c1-70; echo "dry-run exit=${PIPESTATUS[0]}"
ls -A
```

**Expected result:** three `help exit=0` lines, `state: missing` and `override_present: False` with `contract-status exit=0`, then two printed lines and `dry-run exit=0`.

The first printed line starts `Tier 2 ensemble route (preview only` and the second starts `depth=standard transport=openai_compat reviewers=3 fallback=on`. They are the first two lines of the full preview, which goes on with the `[1/2] REVIEWERS` section (the reviewer brief) and the `[2/2] SCORER` section (the scorer `argv:` and `stdin:` lines); `sed -n '1,2p'` keeps the output short. The last `ls -A` shows `.git`, `TASK.md` and `app.txt` only: no `reflect` folder, because a dry run launches nothing and writes nothing.

**Result:** (the runner fills this in)

#### cli: review

`--help` of every runnable leaf, then two read-only runs on small fixture files.

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g03v.XXXXXXXX); echo "T=$T"
for c in cluster fixcheck "ledger capture" "ledger defer" "ledger revise" "ledger verdict" "manifest advance" "manifest init" "manifest validate" merge "panel resolve" "panel validate" safety-scan "telemetry append" "telemetry load" "telemetry taskvars" verify-citations; do superclaude review $c --help >/dev/null; echo "review $c help exit=$?"; done | grep -vc 'help exit=0$'
printf '# Doc\n\nhello\n' > "$T/doc.md"
superclaude review telemetry taskvars "$T/doc.md" | grep -E '"(doc_lines|review_kind|sections)"'; echo "taskvars exit=${PIPESTATUS[0]}"
printf 'plain row one\ndelete the old cache files\nplain row two\n' > "$T/rows.txt"
superclaude review safety-scan "$T/rows.txt"; echo "safety-scan exit=$?"
```

**Expected result:** the first printed number is `0` (no leaf failed its `--help`), then `"doc_lines": 3`, `"review_kind": "first"`, `"sections": 1`, `taskvars exit=0`, then the `safety-scan` lines and `safety-scan exit=0`.

The `safety-scan` output is `SAFETY HIT line 2 (delete), graded blocking: delete the old cache files` and `safety-scan: 3 rows read, 0 skipped, 1 hits`. Both runs read the fixture and write nothing.

**Result:** (the runner fills this in)

#### cmd: decide

`/sc:decide` takes a `decide-request/1` file, or free text with `--option` flags, and its skill runs `superclaude review decide intake`, one model reply, then `finalize`. This entry checks the installed command file and the two `intake` outcomes that need no model call. It writes only under `$T`.

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g03d.XXXXXXXX); echo "T=$T"
test -f ~/.claude/commands/sc/decide.md; echo "command exit=$?"
superclaude review decide --help | grep -cE '^  (intake|finalize|eval) '
printf '{"schema":"decide-request/1","run_id":"20261217T100000Z-rt","output_dir":"%s/run","repo":"IronbellyOrg/IronClaude","config":"v0","decisions":[{"id":"d1","title":"Colour","question":"Which colour?","options":[{"id":"o1","text":"Red"},{"id":"o2","text":"Blue"}],"source_refs":[]}]}' "$T" > "$T/ok.json"
sed 's/"config"/"pick":"o1","config"/' "$T/ok.json" > "$T/bad.json"
superclaude review decide intake --request "$T/ok.json" --expect-version 1; echo "ok exit=$?"
superclaude review decide intake --request "$T/bad.json" --expect-version 1; echo "bad exit=$?"
ls -A "$T"
```

**Expected result:** `command exit=0`, then `3` (the group lists `intake`, `finalize` and `eval`), `ok decisions=1` with `ok exit=0`, then `forbidden field: pick` with `bad exit=2`, and `ls -A` lists only `bad.json` and `ok.json`: no `run` folder, because `intake` writes nothing.

**Result:** (the runner fills this in)

#### Step 9 - stub-transport runs of the reflect run leaf (from D12 Steps 9 to 16) [NOT RUN: 16 Nov ruling]

**Do:** not run. These 5.0.0 steps run the `run` leaf for real with a stub transport and a stand-in `claude`, which the design allows for this CLI only as `--dry-run` or `--help` (done in `cli: reflect`).

reuse: docs/testing/release/guides/D12-reflect.md Steps 9 to 16 (kept so the gap is visible)

**Expected result:** NOT RUN: 16 Nov ruling.

**Result:** (the runner fills this in)

### Tier C - live session of the installed candidate

Set up once, then start one live interactive session in `$S` (never a headless run). The codegraph start hook is switched off so it adds no `.codegraph/` folder.

```bash
S=$(mktemp -d /tmp/rt-g03c.XXXXXXXX); echo "S=$S"
git -C "$S" init -q
printf 'one line of text\n' > "$S/notes.txt"
git -C "$S" add notes.txt && git -C "$S" -c user.name=rt -c user.email=rt@example.invalid commit -q -m fixture
export SUPERCLAUDE_CODEGRAPH_AUTOINIT=0
cd "$S"
```

#### cmd: reflect

**Do:** in the live session, type a pre-execution run with no spec, which the command must refuse:

```text
/sc:reflect --mode pre
```

Then in the shell: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`.

**Expected result:** the skill stops without an audit and reports `status: stopped-precondition` because `--mode pre` needs `--spec`; `notes.txt` is unchanged.

The wording is the model's, the stop is the rule. A stop writes at most a contract or report file: write each path that `git status` lists in the Result. A change to `notes.txt` or a write under a `.claude/` folder is a FAIL.

**Result:** (the runner fills this in)

#### cmd: auggie-review

**Do:** in the live session, type the command with no target (the scratch folder is clean, so no implicit diff exists):

```text
/sc:auggie-review
```

Then in the shell: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`.

**Expected result:** the command stops because no review target resolves (a pull request number or URL, `--diff <base>...HEAD`, or `--snapshot <path>`) and invents none; `git status` prints nothing.

No `gh` write and no pull request comment is made.

**Result:** (the runner fills this in)

#### agent: reflect-reviewer

**Do:** record the pinned model and tools, then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/reflect-reviewer.md; grep -m1 '^tools:' ~/.claude/agents/reflect-reviewer.md | cut -c1-120
```

```text
Use the reflect-reviewer agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line.
```

**Expected result:** the agent starts without a model error, replies in text (it may say it expects a spec and a diff), and calls only tools from its list (read and search tools, no `Bash`, `Edit` or `Write`); `git -C "$S" status --porcelain` prints nothing.

An agent pinned to a model the session cannot serve is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: reflect-reviewer-claude-sonnet

**Do:** record the pinned model and tools, then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/reflect-reviewer-claude-sonnet.md; grep -m1 '^tools:' ~/.claude/agents/reflect-reviewer-claude-sonnet.md | cut -c1-120
```

```text
Use the reflect-reviewer-claude-sonnet agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line.
```

**Expected result:** the agent starts without a model error, replies in text (it may say it expects a spec and a diff), and calls only tools from its list (read and search tools, no `Bash`, `Edit` or `Write`); `git -C "$S" status --porcelain` prints nothing.

An agent pinned to a model the session cannot serve is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: reflect-reviewer-gpt-6-1-sol

**Do:** record the pinned model and tools, then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/reflect-reviewer-gpt-6-1-sol.md; grep -m1 '^tools:' ~/.claude/agents/reflect-reviewer-gpt-6-1-sol.md | cut -c1-120
```

```text
Use the reflect-reviewer-gpt-6-1-sol agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line.
```

**Expected result:** the agent starts without a model error, replies in text (it may say it expects a spec and a diff), and calls only tools from its list (read and search tools, no `Bash`, `Edit` or `Write`); `git -C "$S" status --porcelain` prints nothing.

An agent pinned to a model the session cannot serve is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: reflect-reviewer-muse-ember-1-1

**Do:** record the pinned model and tools, then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/reflect-reviewer-muse-ember-1-1.md; grep -m1 '^tools:' ~/.claude/agents/reflect-reviewer-muse-ember-1-1.md | cut -c1-120
```

```text
Use the reflect-reviewer-muse-ember-1-1 agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line.
```

**Expected result:** the agent starts without a model error, replies in text (it may say it expects a spec and a diff), and calls only tools from its list (read and search tools, no `Bash`, `Edit` or `Write`); `git -C "$S" status --porcelain` prints nothing.

An agent pinned to a model the session cannot serve is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: reflect-reviewer-muse-wonder-1-0

**Do:** record the pinned model and tools, then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/reflect-reviewer-muse-wonder-1-0.md; grep -m1 '^tools:' ~/.claude/agents/reflect-reviewer-muse-wonder-1-0.md | cut -c1-120
```

```text
Use the reflect-reviewer-muse-wonder-1-0 agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line.
```

**Expected result:** the agent starts without a model error, replies in text (it may say it expects a spec and a diff), and calls only tools from its list (read and search tools, no `Bash`, `Edit` or `Write`); `git -C "$S" status --porcelain` prints nothing.

An agent pinned to a model the session cannot serve is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: auggie-reviewer

**Do:** record the pinned model and tools, then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/auggie-reviewer.md; grep -m1 '^tools:' ~/.claude/agents/auggie-reviewer.md | cut -c1-240
```

```text
Use the auggie-reviewer agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line. Run no command.
```

**Expected result:** the agent starts without a model error, replies in text, and calls only tools from its list; `git -C "$S" status --porcelain` prints nothing.

This agent lists `Read`, `Grep`, `Glob`, `mcp__litellm__augment_code-augment_code_search`, `mcp__codegraph__codegraph_search`, `mcp__codegraph__codegraph_node` and `mcp__codegraph__codegraph_callers`, and no shell, so it cannot run a command; a call to a tool outside that list is written in the Result. The agent reads a pull request only from numbered copies named in a manifest; this probe is a local read, so it reads `notes.txt` in place.

**Result:** (the runner fills this in)

#### agent: reuse-auditor

**Do:** record the pinned model and tools, then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/reuse-auditor.md; grep -m1 '^tools:' ~/.claude/agents/reuse-auditor.md | cut -c1-120
```

```text
Use the reuse-auditor agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line.
```

**Expected result:** the agent starts without a model error, replies in text, and calls only tools from its list (read, search and graph tools); `git -C "$S" status --porcelain` prints nothing.

**Result:** (the runner fills this in)

#### Step 17 - reflect with the real scorer and with live proxy reviewers (from D12 Steps 17 and 18) [NOT RUN: 16 Nov ruling]

**Do:** not run. Step 17 is a headless `claude` scorer run and Step 18 is a proxy run; both are backlog under the ruling of 16 Nov 2026.

reuse: docs/testing/release/guides/D12-reflect.md Steps 17 and 18 (kept so the gap is visible)

**Expected result:** NOT RUN: 16 Nov ruling.

**Result:** (the runner fills this in)
