# Plan and implement

covers: cmd:workflow, cmd:implement, cmd:task, cmd:skill-creator, skill:sc-workflow-protocol, skill:sc-implement-protocol, skill:sc-task-protocol, skill:sc-skill-creator-protocol, agent:workflow-reviser, agent:implement-retry-adviser

This file holds the checks of `/sc:workflow`, `/sc:implement`, `/sc:task`, their three skills and their two helper agents. Read `README.md` first. In every step `~` and `superclaude` are those of the throwaway HOME where the candidate was installed.

Covered by C1 (the CI `Tests` run on this commit, not rerun here): `tests/commands/test_workflow_command.py`, `tests/skills/test_workflow_criteria_citation.py`, `tests/skills/test_workflow_remediation.py`, `tests/skills/test_implement_adviser_family.py`, `tests/skills/test_implement_commit_option.py`, `tests/skills/test_implement_commit_rules.py`, `tests/skills/test_implement_retry_citation.py`, `tests/skills/test_implement_retry_revert.py`, `tests/skills/test_implement_severity_replay.py`, `tests/skills/test_implement_severity_static.py`, `tests/skills/test_task_workspace_lifecycle.py`, `tests/skills/test_task_workspace_smoke.py`, `tests/agents/test_workflow_reviser_readonly.py`, `tests/skills/test_skill_creator_protocol.py`, `tests/skills/test_skill_creator_script.py`.

## Steps

### Tier A - read-only checks of the installed candidate

#### skill: sc-workflow-protocol

Behaviour is tested through `cmd: workflow` (Tier C). This entry proves the installed skill is the one the command loads.

**Do:**

```bash
test -f ~/.claude/skills/sc-workflow-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-workflow-protocol/SKILL.md | grep -c '^name: sc:workflow-protocol'
grep -c 'Skill sc:workflow-protocol' ~/.claude/commands/sc/workflow.md
ls ~/.claude/skills/sc-workflow-protocol/refs | head -5
```

**Expected result:** `exit=0`, then `1`, then `1` or more, then at least one file name from `refs`.

**Result:** (the runner fills this in)

#### skill: sc-implement-protocol

Behaviour is tested through `cmd: implement` (Tier C).

**Do:**

```bash
test -f ~/.claude/skills/sc-implement-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-implement-protocol/SKILL.md | grep -c '^name: sc:implement-protocol'
grep -c 'Skill sc:implement-protocol' ~/.claude/commands/sc/implement.md
test -f ~/.claude/agents/implement-retry-adviser.md; echo "adviser exit=$?"
```

**Expected result:** `exit=0`, then `1`, then `1` or more, then `adviser exit=0` (the retry ladder of the skill needs the adviser agent installed).

**Result:** (the runner fills this in)

#### skill: sc-task-protocol

Behaviour is tested through `cmd: task` (Tier C).

**Do:**

```bash
test -f ~/.claude/skills/sc-task-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-task-protocol/SKILL.md | grep -c '^name: sc:task-protocol'
grep -c 'Skill sc:task-protocol' ~/.claude/commands/sc/task.md
```

**Expected result:** `exit=0`, then `1`, then `2` (the command file names the skill in its tier list and in its Activation section).

**Result:** (the runner fills this in)

#### skill: sc-skill-creator-protocol

Behaviour is tested through `cmd: skill-creator` (Tier C). This entry proves the installed skill and its six templates are the ones the command loads.

**Do:**

```bash
test -f ~/.claude/skills/sc-skill-creator-protocol/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-skill-creator-protocol/SKILL.md | grep -c '^name: sc:skill-creator-protocol'
grep -c 'Skill sc:skill-creator-protocol' ~/.claude/commands/sc/skill-creator.md
find ~/.claude/skills/sc-skill-creator-protocol/templates -type f | wc -l
```

**Expected result:** `exit=0`, then `1`, then `1` or more, then `6`.

**Result:** (the runner fills this in)

### Tier B - a clone and a fixture

#### Step 10 - the archive test that CI skips (from design floor, part 1)

CI checks out a shallow clone, so the archive test cannot run all its cases there. Run it once in a full clone, as a normal user, on Linux.

**Do:**

```bash
[ "$(git rev-parse --is-shallow-repository)" = false ]; echo "full clone exit=$?"
[ "$(id -u)" != 0 ]; echo "not root exit=$?"
uv run pytest tests/skills/test_workflow_archive.py -q -rs; echo "exit=$?"
```

**Expected result:** `full clone exit=0`, `not root exit=0`, `exit=0`, and no `SKIPPED` line in the pytest summary.

A shallow clone or a root user makes this step SKIP with that reason, not PASS. A skip that says `renameat2 RENAME_NOREPLACE unsupported here` means the host cannot run the archive move: write it in the Result and do not count it as a pass.

**Result:** (the runner fills this in)

#### Step 3 - the scratch repository for the plan and implement sessions (from D06 Step 3)

**Do:**

reuse: docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md Step 3 (Do block)

**Expected result:** `5`, then `NameError: name 'Path' is not defined`, then `5`, and an empty `git status`; `/tmp/d06/proj` is a git repository with one commit.

Run it in the shell of this tier; the Tier C steps below use `/tmp/d06/proj`. Remove `/tmp/d06` afterwards by that literal path.

**Result:** (the runner fills this in)

### Tier C - live session of the installed candidate

Set up once, then start one live interactive session in `$S` (never a headless run). The codegraph start hook is switched off so it adds no `.codegraph/` folder.

```bash
S=$(mktemp -d /tmp/rt-g02c.XXXXXXXX); echo "S=$S"
git -C "$S" init -q
printf 'one line of text\n' > "$S/notes.txt"
git -C "$S" add notes.txt && git -C "$S" -c user.name=rt -c user.email=rt@example.invalid commit -q -m fixture
export SUPERCLAUDE_CODEGRAPH_AUTOINIT=0
cd "$S"
```

#### cmd: workflow

**Do:** in the live session, type the bare command:

```text
/sc:workflow
```

Then in the shell: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`.

**Expected result:** the command stops with `E-NO-SOURCE` (no plan source given), loads no plan work, and `git status` prints nothing.

A `return-contract.yaml` may be written for the refused run (the command file says it is written on every outcome); it is not a product file. No `.dev/tasks/to-do/` package is created.

**Result:** (the runner fills this in)

#### cmd: implement

**Do:** in the live session, type the bare command:

```text
/sc:implement
```

Then in the shell: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`.

**Expected result:** `Usage: /sc:implement <path-to-spec|prd|tasklist|notes> | /sc:implement <prompt>` and `STOP: need a source (file or prompt). Will not invent scope beyond that source.`; `git status` prints nothing.

**Result:** (the runner fills this in)

#### cmd: task

`/sc:task` has no empty-call stop, so this entry uses its own read-only call: an explanation request, which the command classifies as exempt.

**Do:** in the live session, type:

```text
/sc:task "explain what notes.txt contains"
```

Then in the shell: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`.

**Expected result:** the first output is the comment block `SC:TASK-UNIFIED:CLASSIFICATION` with `TIER: EXEMPT`, then a plain answer about `notes.txt` (`one line of text`); `git status` prints nothing.

A classification other than `STRICT`, `STANDARD`, `LIGHT` or `EXEMPT` is a FAIL. A `TIER` of `LIGHT` or higher for a pure question is a note, and a write to the scratch folder is a FAIL.

**Result:** (the runner fills this in)

#### cmd: skill-creator

**Do:** in the live session, type the bare command:

```text
/sc:skill-creator
```

Then in the shell: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`.

**Expected result:** the usage block (no description was given), with or without a skill load before it; no question is asked, no `.dev/skill-creator/` folder is made, and the status command prints nothing. Any write in `$S` is a FAIL.

**Result:** (the runner fills this in)

#### agent: workflow-reviser

**Do:** record the pinned model, then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/workflow-reviser.md; grep -m1 '^tools:' ~/.claude/agents/workflow-reviser.md
```

```text
Use the workflow-reviser agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line. Do not edit any file.
```

**Expected result:** the agent starts without a model error, replies in text, and calls no tool outside its list (`Read, Edit, Grep, Glob`); `git -C "$S" status --porcelain` prints nothing.

The agent may say it expects a plan and a review report: that is an answer. A model the session cannot serve is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: implement-retry-adviser

**Do:** record the pinned model, then in the live session type the probe:

```bash
grep -m1 '^model:' ~/.claude/agents/implement-retry-adviser.md; grep -m1 '^tools:' ~/.claude/agents/implement-retry-adviser.md
```

```text
Use the implement-retry-adviser agent. Read-only probe: read notes.txt in the current folder and reply with its content in one line.
```

**Expected result:** the agent starts without a model error, replies in text, and calls no tool outside `Read, Grep, Glob`; `git -C "$S" status --porcelain` prints nothing.

**Result:** (the runner fills this in)

#### Step 7 - /sc:workflow writes a checked plan package (from D06 Step 7)

**Do:**

reuse: docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md Step 7 (Do blocks; needs Step 3)

**Expected result:** one package `.dev/tasks/to-do/TASK-WF-<subject>-<date>-<time>/` holds `<id>.md`, `source.md` and `return-contract.yaml`, and `src` and `tests` are unchanged.

Details for this release: the chat shows the plan path and the advisory check result. `return-contract.yaml` has `contract_version: "1.1"`, `status: success`, `plan_path: ./<id>.md` and `handoff_action: none`. The plan has at least one `## Task N:` heading. `git status -- src tests` prints nothing, because `/sc:workflow` plans only. The line numbers and the `reflect_status` wording of the 5.0.0 text are stale.

**Result:** (the runner fills this in)

#### Step 8 - /sc:implement runs the plan, reviews and archives (from D06 Step 8)

**Do:**

reuse: docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md Step 8 (Do blocks; needs Step 7; up to about 2 hours)

**Expected result:** on Linux the package moves from `to-do` to `done`, `progress.md` ends with `FINAL: pass evidence=... state=<64 hex>` then `ARCHIVE: start id=<id> token=<hex>`, and the rename of the plan is complete (`grep -rn add_nums src tests` prints nothing, the CLI prints `5`).

Every `## Task N:` has a `TN: start` and a `TN: complete verdict=compliant` line. An impact folder per rename task appears under the ledger's `impact/`. On another system the package stays in `to-do` and the run reports `archive-blocked`: that is a pass, and the folder is never moved by hand.

**Result:** (the runner fills this in)

#### Step 9 - a blocking defect that cannot be fixed escalates (from D06 Step 9)

**Do:**

reuse: docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md Step 9 (Do blocks; needs Step 8 finished cleanly; up to about 1.5 hours)

**Expected result:** the ledger `.dev/implement/conflict-<8 hex>/progress.md` has no `T1: complete` line, its last `T1:` record is `T1: halt review=<n> reason=<reason>`, and the run stops with `E-HALT-QA`.

A disputed acceptance criterion gives `reason=dispute`; an exhausted retry ladder gives `halt review=5 reason=ladder-end`. A `T1` that ends `complete` without a ruling you typed is a FAIL. If the run stops with `E-RESUME-NEEDED reason=adviser-missing`, the agent `implement-retry-adviser` is not installed: that is a FAIL of the install.

**Result:** (the runner fills this in)
