---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-084418
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Coordinator C1: skill layout for sc-coordinator-protocol (issue 782)

Source: ./source.md
Goal: A new skill `sc-coordinator-protocol` and a command `/sc:coordinator` exist as a checked skeleton: `SKILL.md` with a file table and a ten-row wave table (each wave names a lazy-loaded ref, its commands, a template or "none" and an ending check), three stub-first output templates, a command-level Activation section, and tests that fail when the file table, the wave table or the template naming drifts from the folder.

## Constraints

- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`; never stage anything under `.claude/` (the project rule in CLAUDE.md). Skill and command text uses installed paths only (`~/.claude/skills/sc-coordinator-protocol/...`, with the project `.claude/skills/...` copy named second); no `src/superclaude/` path appears in them.
- This item is the skeleton. Wave bodies belong to later items: wave 0 (load Orca's orchestration guide) to issue 785, the per-step verb column to issue 787, the blocks inside `SKILL.md` to issues 783 and 784, ref text to issues 786, 788 to 795 and 799 to 801. Each ref therefore holds only its heading, a one-line purpose, its commands, its template, its ending check and a line naming the owning issue, and is declared as scaffolding in its own text. No ref may carry a rule copied from the removed design text.
- Wave rules the skeleton must not contradict (SPEC FR-01, SEC-01, FR-35, OD-7, SEC-11): an assignment is not the trigger, no standing merge or close, a hand-back needs re-approval, no interrupt, no tag or publish. Wave names are labels taken from the plan flow in SPEC lines 140 to 158 and the S04 rows; later items may rename them with the table test still passing.
- Activation lives in the command file, not in `SKILL.md` (the issue's premise was wrong: no `SKILL.md` has an Activation heading, 25 command files do). The "Activation section" requirement is met by `commands/coordinator.md`, and the glossary line of decision D08 stays with that command.
- The command takes no flags in this item. The flags of SPEC FR-24 (`--wake`, `--hourly`, `--resume`, `--take`, `--sub`) arrive with their own items.
- The runtime kill-and-restart test of stub-first files (S04-F10 done-when, SPEC S15a) needs a running coordinator and is out of scope; this item makes the templates stub-first and tests that statically.

## Phase 1: Skill files

## Task 1: Create the three stub-first output templates

Create `src/superclaude/skills/sc-coordinator-protocol/templates/entry.md`, `templates/escalation.md` and `templates/handoff.md`, modelled on `src/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md` and `result.md`. Each template starts with a first line `Status: incomplete`, then every section header the output will have, each followed by a `<!-- fill -->` placeholder, so a kill after the stub write leaves a readable partial file. The last line of each is a `Status: complete` instruction comment stating that the writer changes the first line only after every section is filled. Entry is the work report entry (SPEC FR-26 verb `report-entry`), escalation is the person-facing escalation (SPEC FR-37), handoff is the hand-back of a not-done issue (SPEC FR-35). Source rows: S04-F10.

Acceptance criteria:
- The three files exist at the paths above, each begins with `Status: incomplete` and holds at least three section headers.
- No template contains an absolute path, an em or en dash, or the word "deployed".
- Task 2 and Task 3 name each template, so the template-naming test of Task 6 can pass.

## Task 2: Create the ten wave refs as declared scaffolding

Depends on: Task 1

Create `src/superclaude/skills/sc-coordinator-protocol/refs/` with ten files, one per wave of the wave table in Task 3: `orca-guide.md` (wave 0), `wake.md` (1), `start-worker.md` (2), `plan-approval.md` (3), `chain.md` (4), `watch.md` (5), `pull-request.md` (6), `merge-gate.md` (7), `closeout.md` (8), `return-contract.md` (9). Each file holds: a heading with the wave number and name, a "Scaffolding" line saying the body is owned by the named issue (wave 0: 785; waves 1 to 8: the nearest of 786, 788 to 795, 799 to 801 that the issue 716 review assigns, else "a later child of 716"; wave 9: 716 review), the wave's commands (from SPEC lines 140 to 158 and the verbs of FR-26), its template (`templates/entry.md`, `templates/escalation.md`, `templates/handoff.md` or `none`) and its ending check in one sentence. Template use: wave 5 writes `templates/escalation.md`, wave 8 writes `templates/handoff.md`, wave 9 writes `templates/entry.md`, the other waves name `none`. Each ref stays under 25 lines (S04-F8: `SKILL.md` keeps no wave body, refs hold the detail).

Acceptance criteria:
- Ten files exist at the listed paths, each starting with a `# Wave <n>` heading and each containing the words `Scaffolding` and an issue number.
- Wave 0's ref states that it only provides the slot for issue 785 and does not itself say to load Orca's skill (accuracy check row 4).
- No ref contains a command to approve a permission prompt, `gh pr merge`, an interrupt, a tag or a publish.

## Task 3: Create SKILL.md with the file table, the wave table and the boundary lists

Depends on: Task 1, Task 2

Create `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` modelled on `src/superclaude/skills/sc-closeout-protocol/SKILL.md`: frontmatter (`name: sc:coordinator-protocol`, a one-sentence description, `allowed-tools: Read, Write, Edit, Bash`), a `## Files of this skill` table (rows written as `| \`path\` | loaded or used |`, skill-relative, one row per file of Tasks 1 and 2 plus `SKILL.md` is not listed, as in closeout), a `## Waves` section holding a table with the columns Wave, Name, Ref, Commands, Template, Ends when (rows 0 to 9, the ref column naming `refs/<name>.md`, the template column a `templates/<name>.md` path or `none`, every row a non-empty ending check), one line saying each ref is read only when the session reaches that wave, a stub-first rule (write the template copy first with `Status: incomplete`, fill sections one by one, change the status last), `## Will Do` and `## Will Not Do` lists drawn from SPEC FR-24 to FR-26 and the constraints above, and a short `## Error handling` table (STOP code, when, what the session does next) holding only codes this skeleton can name, prefixed `E-COORD-`. The text names the command file `~/.claude/commands/sc/coordinator.md` and states that the Activation section is there. Under 200 lines. Source rows: S04-F5, S04-F8, S04-F12, issue done-when.

Acceptance criteria:
- `SKILL.md` lists every file under the skill folder (except itself) in the file table and every wave 0 to 9 in the wave table with an existing ref, a template or `none`, and an ending check.
- Each of the three templates is named by at least one wave row, and each wave row that names a template is one that writes a file. The writing waves are 5 (`templates/escalation.md`), 8 (`templates/handoff.md`) and 9 (`templates/entry.md`); every other row names `none` (M3).
- `SKILL.md` contains no `src/superclaude/` path and no standing-merge, standing-close or interrupt instruction.
- The `E-COORD-` codes in the error table are the only `E-` tokens in the skill folder.

## Phase 2: Command

## Task 4: Create the /sc:coordinator command with its Activation section

Depends on: Task 3

Create `src/superclaude/commands/coordinator.md` modelled on `src/superclaude/commands/closeout.md` (frontmatter with `name: coordinator`, `version`, `description`, `category: workflow`, `complexity`, `mcp-servers`, `personas`, `argument-hint: ""`; Triggers; Usage `/sc:coordinator`; Boundaries Will and Will Not whose bullets equal the skill's Will Do and Will Not Do lists word for word; `## Activation` with the MANDATORY text `> Skill sc:coordinator-protocol`, "Do NOT proceed with protocol execution using only this command file", and both `~/.claude/skills/sc-coordinator-protocol/SKILL.md` and the project `.claude/skills/sc-coordinator-protocol/SKILL.md` copy; Related Commands). Add one line saying the command is for a person or a script-started coordinator session and is never a worker, and one glossary line from decision D08 (`Coordinator` is the working branch and worktree, `coordinators` the records branch; session name `COORD-<RepoName>`). Any argument ends in the usage block with no write, placed before Activation as in closeout. At most 100 lines. Source rows: S04-F4, S02-F1.

Acceptance criteria:
- The file has a `## Activation` heading that precedes no skill work and names the skill as above, and the STOP rule for an argument sits before it.
- The Will and Will Not bullets match the skill's lists exactly.
- The file contains no `src/superclaude/` path and no `--unattended` section.

## Phase 3: Tests

## Task 5: Add the skill tests for the file table, the wave table and the templates

Depends on: Task 3

Create `tests/skills/test_coordinator_protocol.py`, modelled on `test_every_named_path_exists_and_every_file_is_named` in `tests/skills/test_closeout_protocol.py` and its `_table_paths` and `_section` helpers (copy the few lines needed; do not import closeout fixtures). Tests: the file table and the folder match in both directions (a listed file missing fails, an unlisted file fails, a path named in running text but not in the table fails); the wave table has rows 0 to 9 in order and for each row the ref exists, the template is `none` or an existing file, and the ending check is not empty; every file under `templates/` is named by a wave row or step, and every wave row that names a template names an existing one; frontmatter name and `allowed-tools`; `## Will Do`, `## Will Not Do` and `## Error handling` headings exist; `SKILL.md` has no Activation heading and under 200 lines; each ref is at most 25 lines and starts with a `# Wave <n>` heading matching its row; each template starts with `Status: incomplete` and ends with the completion instruction; every `E-` token in the skill folder is in the error table and the reverse; no `src/superclaude/` path in any skill file. Each test is written to fail when the thing it guards is removed (add one negative case that copies the skill to `tmp_path`, deletes a ref, and asserts the checker raises). Also (M3): waves 5, 8 and 9 each name `templates/escalation.md`, `templates/handoff.md` and `templates/entry.md` respectively, every other wave names `none`, and a negative case replaces one required template with `none` in the copied wave table and asserts the checker raises.

Acceptance criteria:
- `uv run pytest tests/skills/test_coordinator_protocol.py -v` passes.
- Deleting `refs/watch.md`, adding an unlisted file, or blanking one ending check each makes a named test fail (shown by the negative case in the file).

## Task 6: Add the command tests for the Activation section

Depends on: Task 4

Create `tests/commands/test_coordinator_command.py`, modelled on `tests/commands/test_closeout_command.py` (reuse its `_bullets` and frontmatter helpers by copying them): frontmatter fields; the usage stop comes before `## Activation`; Activation names `> Skill sc:coordinator-protocol`, the do-not-proceed sentence and both skill paths; the command is at most 100 lines; no `src/superclaude/` path; no `Unattended mode` heading and the text says "never a worker"; the Will and Will Not bullets equal the skill's Will Do and Will Not Do bullets; the glossary line is present.

Acceptance criteria:
- `uv run pytest tests/commands/test_coordinator_command.py -v` passes.
- Removing the Activation section or changing one boundary bullet makes a test fail.

## Phase 4: Guards and docs

## Task 7: Put /sc:coordinator on the never-as-worker list

Depends on: Task 4

Edit the never-as-worker sentence in `src/superclaude/core/WORKER-CONTRACT.md` (the line that begins `- **Never-as-worker list**`) to add `/sc:coordinator` in alphabetical position after `/sc:closeout`, and edit `tests/skills/test_worker_contract.py`: add `"/sc:coordinator"` to the `NEVER_AS_WORKER` tuple and to the quoted list in the text-check string near the `"never-as-worker"` entry, so `test_never_as_worker_list_names_every_listed_command` and `test_never_as_worker_check_fails_when_command_removed` cover it. Callers to keep working: `_check_never_as_worker` and the parametrized removal test.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -v` passes with the new command in the tuple.
- Removing `/sc:coordinator` from the real contract sentence makes `test_never_as_worker_list_names_every_listed_command` fail; the parametrized removal test passes for it by catching the rejection (M2).

## Task 8: Add the command to HOW-WE-WORK and its routing tests

Depends on: Task 4

Add a `/sc:coordinator` row to the `other-commands:v1` table of `src/superclaude/core/HOW-WE-WORK.md` (alphabetical, after `/sc:closeout`): the long-running session of one project that plans work, starts one worker per Task and reads each worker's report, opened by a person, never a worker, with the skeleton status stated plainly ("wave bodies arrive with later items"). Copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` as the repo rule says, and re-run the level-table copy into `src/superclaude/core/CLAUDE.md` only if the level table text changed (it does not here, so leave that file alone). Edit `tests/core/test_how_we_work_routing_table.py` (`_OTHER_COMMANDS` set) and `tests/recommend/test_routing_refresh.py` (`_POST_REFRESH_ADDITIONS` set) to include `sc:coordinator` (M1: that set holds `sc:`-prefixed names) and `coordinator` (M1: that set holds bare names) respectively.

Acceptance criteria:
- `uv run pytest tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py -v` passes.
- The two HOW-WE-WORK copies are byte-identical.

## Task 9: Put the new skill in the dual-surface lookup test and sync the dev copies

Depends on: Task 3

Edit `tests/skills/test_primitive_dual_surface_lookup.py`: add a test that every `~/.claude/skills/<name>/` path in `sc-coordinator-protocol/SKILL.md` and `src/superclaude/commands/coordinator.md` has its project `.claude/skills/<name>/` twin named in the same line, using the same regex style as `_ADV_PROJECT`. Then run `make sync-dev` so `.claude/` carries the new skill and command (gitignored; never stage them) and `make verify-sync` to confirm the copies match.

Acceptance criteria:
- `uv run pytest tests/skills/test_primitive_dual_surface_lookup.py -v` passes and fails if the project path is dropped from either file.
- `make verify-sync` exits 0, and `git status --short` shows no path under `.claude/` as staged.
