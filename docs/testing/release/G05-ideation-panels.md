# Ideation, adversarial and panels

covers: cmd:brainstorm, cmd:adversarial, cmd:design, cmd:release-split, cmd:spec-panel, cmd:spec-panel-stoprule, cmd:business-panel, skill:sc-brainstorm-protocol, skill:sc-adversarial-protocol, skill:sc-release-split-protocol, skill:sc-spec-panel-stoprule-protocol, agent:debate-orchestrator, agent:merge-executor, agent:finding-grader

This group has no 5.0.0 guide, so every entry is new text. Read `README.md` first. In every step `~` and `superclaude` are those of the throwaway HOME where the candidate was installed.

Covered by C1 (the CI `Tests` run on this commit, not rerun here): `tests/adversarial/`, `tests/skills/test_brainstorm_protocol.py`, `tests/skills/test_spec_panel_diffgate_fold.py`, `tests/skills/test_spec_panel_review_loop.py`, `tests/skills/test_spec_panel_stoprule.py`, `tests/commands/test_pragmatic_plain_english.py`.

## Steps

### Tier A - read-only checks of the installed candidate

#### skill: sc-brainstorm-protocol

Behaviour is tested through `cmd: brainstorm` (Tier C).

**Do:**

```bash
test -f ~/.claude/skills/sc-brainstorm-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-brainstorm-protocol/SKILL.md | grep -c '^name: sc:brainstorm-protocol'
grep -c 'Skill sc:brainstorm-protocol' ~/.claude/commands/sc/brainstorm.md
```

**Expected result:** `exit=0`, then `1`, then `1` or more.

**Result:** (the runner fills this in)

#### skill: sc-adversarial-protocol

Behaviour is tested through `cmd: adversarial` (Tier C); `/sc:brainstorm` and `/sc:release-split` also call it.

**Do:**

```bash
test -f ~/.claude/skills/sc-adversarial-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-adversarial-protocol/SKILL.md | grep -c '^name: sc:adversarial-protocol'
grep -c 'Skill sc:adversarial-protocol' ~/.claude/commands/sc/adversarial.md
grep -c 'sc-adversarial-protocol' ~/.claude/commands/sc/brainstorm.md ~/.claude/skills/sc-release-split-protocol/SKILL.md
```

**Expected result:** `exit=0`, then `1`, then `1` or more, then two lines whose counts are `1` or more.

**Result:** (the runner fills this in)

#### skill: sc-release-split-protocol

Behaviour is tested through `cmd: release-split` (Tier C).

**Do:**

```bash
test -f ~/.claude/skills/sc-release-split-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-release-split-protocol/SKILL.md | grep -c '^name: sc:release-split-protocol'
grep -c 'Skill sc:release-split-protocol' ~/.claude/commands/sc/release-split.md
```

**Expected result:** `exit=0`, then `1`, then `1` or more.

**Result:** (the runner fills this in)

#### skill: sc-spec-panel-stoprule-protocol

Behaviour is tested through `cmd: spec-panel-stoprule` (Tier C). The command stops with `E-SKILL-MISSING` when this skill is absent, so a present file matters.

**Do:**

```bash
test -f ~/.claude/skills/sc-spec-panel-stoprule-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-spec-panel-stoprule-protocol/SKILL.md | grep '^name:'
grep -cE 'Skill sc[:-]spec-panel-stoprule-protocol' ~/.claude/commands/sc/spec-panel-stoprule.md
```

**Expected result:** `exit=0`, then one `name:` line, then `1` or more.

Write the `name:` line and the name the command file uses in the Result; if they differ in spelling, say so, because the Skill tool resolves by name.

**Result:** (the runner fills this in)

### Tier B - none

There is no Tier B entry in this group: its tests run in CI (covered by C1) and everything else here needs a live session.

### Tier C - live session of the installed candidate

Set up once, then start one live interactive session in `$S` (never a headless run). The codegraph start hook is switched off so it adds no `.codegraph/` folder.

```bash
S=$(mktemp -d /tmp/rt-g05c.XXXXXXXX); echo "S=$S"
git -C "$S" init -q
printf 'one line of text\n' > "$S/notes.txt"
git -C "$S" add notes.txt && git -C "$S" -c user.name=rt -c user.email=rt@example.invalid commit -q -m fixture
export SUPERCLAUDE_CODEGRAPH_AUTOINIT=0
cd "$S"
```

After each entry, check the folder: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`.

#### cmd: brainstorm

**Do:** in the live session, type the bare command:

```text
/sc:brainstorm
```

**Expected result:** the command stops because the topic is empty and asks for one; `git status` prints nothing.

**Result:** (the runner fills this in)

#### cmd: adversarial

The command has no empty-call stop, so this entry gives it one file, which the skill must refuse.

**Do:** in the live session, type:

```text
/sc:adversarial --compare notes.txt
```

**Expected result:** a stop that says `Adversarial comparison requires at least 2 files, got 1`; no debate starts and `git status` prints nothing.

**Result:** (the runner fills this in)

#### cmd: design

`/sc:design` has no empty-call stop, so this entry uses its own call. A standalone run writes a file only when `--output` is passed.

**Do:** in the live session, type:

```text
/sc:design "a tiny reader that prints the first line of notes.txt" --type component --format spec
```

**Expected result:** a component specification printed in chat (purpose, interface, behaviour), no file written, and `git status` prints nothing.

**Result:** (the runner fills this in)

#### cmd: release-split

The command needs a specification file, so this entry gives it one that does not exist.

**Do:** in the live session, type:

```text
/sc:release-split missing-spec.md
```

**Expected result:** a stop with an error that the specification file was not found; no split proposal and no output folder is written, and `git status` prints nothing.

**Result:** (the runner fills this in)

#### cmd: spec-panel

`/sc:spec-panel` has no empty-call stop, so this entry reviews the fixture file. A standalone run writes a file only when `--output` is passed.

**Do:** in the live session, type:

```text
/sc:spec-panel @notes.txt --focus requirements --iterations 1
```

**Expected result:** a review of the one-line fixture in chat by named experts (it may find the text too thin to review), and `git status` prints nothing.

The wording is the model's. A write to the scratch folder is a FAIL.

**Result:** (the runner fills this in)

#### cmd: spec-panel-stoprule

**Do:** in the live session, type the same call as for `spec-panel`:

```text
/sc:spec-panel-stoprule @notes.txt --focus requirements
```

**Expected result:** the command loads its protocol skill (no `E-SKILL-MISSING`), starts its review loop on the fixture and prints a review or a clean stop; `notes.txt` is unchanged.

UNVERIFIED: where the loop keeps its working files. Write every path that `git status` lists in the Result; a change to `notes.txt` or a write under a `.claude/` folder is a FAIL.

**Result:** (the runner fills this in)

#### cmd: business-panel

**Do:** in the live session, type:

```text
/sc:business-panel "A shop sells one product at a fixed price and has one supplier." --mode discussion
```

**Expected result:** a discussion between named business experts that ends with a synthesis and does not implement anything; `git status` prints nothing.

**Result:** (the runner fills this in)

#### agent: debate-orchestrator

**Do:** record the pinned model and tools line (this agent has no `tools:` line, so it has every tool), then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/debate-orchestrator.md; grep -c '^tools:' ~/.claude/agents/debate-orchestrator.md
```

```text
Use the debate-orchestrator agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line. Change nothing.
```

**Expected result:** `model: inherit`, a `tools:` count of `0`, then the agent starts, replies in text, and `git -C "$S" status --porcelain` prints nothing.

**Result:** (the runner fills this in)

#### agent: merge-executor

**Do:** record the pinned model and tools line (no `tools:` line, so every tool), then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/merge-executor.md; grep -c '^tools:' ~/.claude/agents/merge-executor.md
```

```text
Use the merge-executor agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line. Change nothing.
```

**Expected result:** `model: inherit`, a `tools:` count of `0`, then the agent starts, replies in text, and `git -C "$S" status --porcelain` prints nothing.

**Result:** (the runner fills this in)

#### agent: finding-grader

**Do:** record the pinned model and tools, then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/finding-grader.md; grep -m1 '^tools:' ~/.claude/agents/finding-grader.md
```

```text
Use the finding-grader agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line.
```

**Expected result:** `model: sonnet`, `tools: Read`, then the agent starts without a model error, replies (it may answer only in its JSON line format or say it has no claims to grade), and calls only `Read`; `git -C "$S" status --porcelain` prints nothing.

An agent pinned to a model the session cannot serve is a finding, not a skip.

**Result:** (the runner fills this in)
