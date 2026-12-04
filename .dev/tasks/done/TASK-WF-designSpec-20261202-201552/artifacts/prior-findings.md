# Merged findings card: re-review of the second plan (UC-1 pre-execution)

Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261202-195237/TASK-WF-designSpec-20261202-195237.md` (cited as plan:N)
Requirements: `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (cited as req:N)
Merged from: reviewer cards 1, 2 and 3. Base: card 1. Debate depth: quick (Round 1 only).

## Prior blockers

F-01 to F-04 are resolved, and all three cards and all three advocates agree.

## Findings

### B-01. Blocking (Decision). Task 7 turns the existing handoff tests red, and the repair waits for Task 8
- raised_by: reviewer 1 (N1), reviewer 2 (QA-01). All three advocates confirmed it, including reviewer 3's, which withdrew "no blocking defect".
- verified:
  - plan:25 sets the rule.
  - plan:154-156 adds the hook.
  - plan:168 and plan:170-171 schedule the fixture repair in Task 8.
  - `tests/issue_pipeline/test_handoff_cli.py:26-33`: the fixture writes `text of <name>` to all three inputs.
  - `tests/issue_pipeline/test_handoff_cli.py:73-76` expects exit 0 and `written`.
  - `tests/issue_pipeline/test_handoff_concurrency.py:125-129` writes the bare file name.
- claim:
  - After Task 7, the placeholder summary has no `- Type:` line. The Type is unreadable, so the floor applies (plan:77-78).
  - The placeholder `next-steps.md` has no step line, so the parse gives `no-steps` (plan:59, 80).
  - Every ready `handoff-create` call in these tests is therefore refused with `refused:route-floor`.
  - The fixture repair is scheduled in Task 8, against the plan's own rule at plan:25.
- consequence:
  - Task 7 cannot meet plan:25 in the declared order.
  - Per-task QA either fails Task 7 or the executor silently pulls Task 8 work forward.
  - The handoff suite stays red between the two tasks.
- fix:
  - Move the two fixture bullets of plan:170-171 into Task 7, after plan:156.
  - Add to Task 7's acceptance, after plan:162: "`uv run pytest tests/issue_pipeline/test_handoff_cli.py tests/issue_pipeline/test_handoff_concurrency.py` passes."
  - Change the first sentence of plan:168 to "Task 7 already updated the placeholder inputs; add tests".

### B-02. Blocking (Decision). Task 17 turns the closeout mirror test red, and the repair waits for Task 18
- raised_by: reviewer 1 (N1, second half). Advocates 2 and 3 confirmed it. Advocate 1 called it the weaker half but kept the grade.
- verified:
  - plan:25 sets the rule.
  - plan:320 reads "The mirror test ... fails until Task 18 copies the three files."
  - plan:326 holds the copy step.
  - `tests/commands/test_closeout_command.py:135-149` compares the src and plugin closeout skill trees byte for byte.
- claim: Task 17 edits three files under `src/superclaude/skills/sc-closeout-protocol/`. It declares that an existing test stays red until a later task, which is the red window plan:25 forbids.
- consequence: Task 17 breaches the plan's named constraint by its own text, the same defect class as B-01.
- fix:
  - Move the copy step of plan:326, with its executable-bit sentence, into Task 17.
  - Replace the second sentence of plan:320 with "`uv run pytest tests/commands/test_closeout_command.py::test_closeout_plugin_mirror_is_a_byte_copy_of_src` passes."
  - Reduce Task 18 to its checks at plan:329-331.

### M-01. Medium. Requirement acceptance criterion 2 is never run as one command
- raised_by: reviewer 2 (QA-03, labelled Blocking Missing). Advocates 1 and 3 graded it Medium; advocate 2 kept Blocking (Missing).
- verified:
  - req:280 is the single pytest run of eight files.
  - The plan names `test_launch_prompt_handoff.py` only once, at plan:202, as a deviation note.
  - `tests/skills/test_launch_prompt_handoff.py:106-126` and `:283` call only `render_prompt`.
  - plan:22 forbids editing `render_prompt`.
  - `artifacts/requirements-coverage.md` maps criterion 9 (:59) but not criterion 2.
- claim: No task acceptance runs `tests/skills/test_launch_prompt_handoff.py`, and the criterion-2 command is never executed.
- consequence:
  - Low. The plan cannot turn that file red, and the other seven files are run by task acceptances.
  - Still, the plan never checks requirement criterion 2 as written.
- fix: Append to Task 19's acceptance, after plan:347: "The command of acceptance criterion 2 of merged-requirements.md (req:280) passes."

### M-02. Medium. The TR-04 repair clause is not pinned by any test
- raised_by: reviewer 2 (QA-02; its severity column said Medium, its label Blocking). All advocates graded it Medium.
- verified:
  - req:141: TR-04 says "repaired to a passing Feature complex row".
  - plan:120 covers only the library pair.
  - plan:224 says "the Feature complex row when either cannot be read".
  - plan:257-259: Task 13's wiring tests omit that clause.
- claim: The repair half of TR-04 is written into step 2a, but no test pins it.
- consequence: An edit that drops the Feature-complex fallback from `refs/claim.md` passes every test.
- fix: In plan:257, after "says one rewrite then STOP before Wave 6", add "and names the Feature complex row as the rewrite when type or complexity cannot be read".

### M-03. Medium. The order sentence of Task 7 contradicts where the refusals live
- raised_by: reviewer 1 (N3), reviewer 3 (N-1). All advocates graded it Medium.
- verified:
  - plan:154.
  - `src/superclaude/cli/issue_pipeline/handoff.py:154-206`: `_validate_setup` holds bad-schema, bad-repo, bad-issue, bad-stage, bad-level, bad-outcome, bad-reason, bad-worktree-path, bad-branch, bad-worktree-key, bad-claim, bad-inputs, bad-worktree, bad-time and bad-handoff-id.
  - `:389` and `:250`: `_new_record` calls `validate_record`, which calls `_validate_setup`.
  - `:413-428`: `create` calls `_new_record`, then refuses on `symlink-parent`, then gives `already` or `blocked`.
- claim: plan:154 says the check runs "after every refusal that exists today" and also "before `handoff.create`". Those two cannot both hold, and only bad-level is moved ahead of the check.
- consequence:
  - Inputs that both violate the floor and carry another fault now report `route-floor` instead of, for example, `bad-repo`.
  - No existing test asserts those words through `handoff-create`.
- fix: In plan:154, replace "Place it after every refusal that exists today, so those refusals keep their reasons:" with "Place it after the refusals `cli.py` makes today and after a `--level` check; the setup refusals inside `handoff.create` (bad-repo, bad-stage and the rest) come after it:".

### M-04. Medium. Step 4a keeps a "result line" that `--json` does not print
- raised_by: reviewer 1 (N2). Advocates 1 and 3 graded it Medium.
- verified:
  - plan:140: `--json` prints only one JSON object.
  - plan:225: "keep its `next_steps_sha256` and result line for Wave 6".
  - plan:227: Wave 6 carries "the route floor result".
- claim: Step 4a runs with `--json`, so there is no result line to keep.
- consequence: The source of the route floor result in the Wave 6 claim comment is undefined.
- fix: In plan:225, replace "and result line" with "and its `floor` and `reason` values read from the JSON".

### M-05. Medium. The default `superclaude` stub may need commands that the stripped PATHs remove
- raised_by: reviewer 3 (N-2). The advocates split: 1 said Medium, 2 refuted it, 3 said Note. The orchestrator graded it Medium on file evidence.
- verified:
  - plan:189 does not say how the stub is written.
  - plan:185 runs the check before `check_enforcement`.
  - `tests/skills/test_issue_orca_worktree.py:2264-2280`: the IR-4 PATH holds only git, the coreutils minus one, and the tool stubs.
  - `:91-99`: `path_without` holds git and the stubs, with no coreutils.
  - `:40-42` and `:81`: `FAKE_ORCA` uses a `sys.executable` shebang.
- claim: The stub does travel into the stripped PATHs. But a `#!/bin/sh` stub that calls an external command (`mkdir`, `cat`) to write its log fails there.
- consequence:
  - The IR-4 and `path_without` launch tests would report `route floor: not checked` instead of their expected detail.
  - Task 9's acceptance at plan:194 catches this, so nothing is lost silently.
- fix: In plan:189, after "appends its argv to a log under the fake state directory", add "(write it with the `sys.executable` shebang like `FAKE_ORCA`, so it needs no command from PATH)".

### M-06. Medium. The Task 19 accept test edits `scratch.state` without saving it
- raised_by: reviewer 3 (N-3). Advocates 1 and 3 graded it Medium; advocate 2 said Note.
- verified:
  - plan:339: "through `scratch.state` directly".
  - `tests/skills/test_closeout_protocol.py:1125-1142`: `make_world` writes the default body, then calls `s.save_state()` at :1142.
  - `:539-540`: `save_state` writes `state_path`.
  - `:526`: the fake gh reads `FAKE_STATE`.
- claim: An edit made after `make_world` without `save_state()` is never seen by the fake gh.
- consequence: The test passes vacuously against the default body, and TR-22's "differs from the Fix approach" case is never exercised.
- fix: In plan:339, replace "through `scratch.state` directly" with "through `scratch.state` directly and then call `scratch.save_state()`".

### N-01. Note. Step 2a after the rewrite
- raised_by: reviewer 3 (N-4).
- verified: plan:224.
- claim: The text does not say whether a passing second check also adds `Route floor: held`, which could leave two `Route floor:` lines.
- consequence: Form only.
- fix: In plan:224, after "run the check again", add "(on exit 0 keep only the `applied` line)".

### N-02. Note. The sync wording in Task 19 omits Task 11
- raised_by: reviewer 1 (N4).
- verified: plan:347, plan:222.
- claim: "Tasks 12 to 18" leaves out Task 11, which edits `refs/claim.md`.
- consequence: Form only.
- fix: In plan:347, change "Tasks 12 to 18" to "Tasks 11 to 18".

### N-03. Note. The `<br>` row split
- raised_by: reviewer 1 (N5).
- verified: plan:65, plan:113, `src/superclaude/skills/sc-issue-protocol/refs/chains.md:12`.
- claim: A split on `<br>` keeps the table-cell prefix on the first step. Row 12 also holds `\|` inside a code span.
- consequence: Form only.
- fix: In plan:65 and plan:113, replace "split each row on `<br>`" with "take the third cell of each row (split on `|` not preceded by `\`) and split it on `<br>`".

### N-04. Note. The "reason word" is unnamed
- raised_by: reviewer 1 (N6).
- verified: plan:172, plan:156.
- claim: Task 8 does not say which reason word the refusal output holds.
- consequence: Form only.
- fix: In plan:172, replace "holds the reason word" with "holds `refused:route-floor`".

### N-05. Note. The `problems` field is not defined
- raised_by: reviewer 1 (N7).
- verified: plan:101 against plan:53 (`FloorResult`) and plan:140 (the JSON keys).
- claim: plan:101 names a `problems` field that neither `FloorResult` nor the JSON output has.
- consequence: Form only.
- fix: In plan:101, delete "and lists all in a `problems` field if present".

### N-06. Note. The `cmd_launch` line span
- raised_by: reviewer 3 (N-5).
- verified: plan:185 against `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1952-2031`. The anchors at 1984-1986 and 1990 are correct.
- claim: "lines 1952-2016" understates the function, which runs past line 2016.
- consequence: Form only.
- fix: In plan:185, replace "(lines 1952-2016)" with "(starting at line 1952)".

finding_counts: blocking=2 label_high=0 medium=6 note=6

## Follow-up candidates

- M-01: acceptance criterion 2 (req:280) is never run as one command; add it to Task 19's acceptance.
- M-02: the TR-04 repair clause (plan:224) is not pinned; add it to Task 13 at plan:257.
- M-03: the order sentence at plan:154 is false for the setup refusals inside `handoff.create`.
- M-04: step 4a at plan:225 keeps a "result line" that `--json` does not print.
- M-05: the default `superclaude` stub at plan:189 should use the `sys.executable` shebang so it works under the stripped PATHs.
- M-06: the Task 19 accept test at plan:339 must call `scratch.save_state()`, or it passes vacuously.
