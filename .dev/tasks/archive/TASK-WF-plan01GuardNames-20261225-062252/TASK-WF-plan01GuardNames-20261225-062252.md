---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan01GuardNames-20261225-062252
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Both guards recognise the program name orca-ide (sub-issue 1816 of issue 1775)

Source: ./source.md
Goal: A governed session (one started under a launch level) gets the same verdict from the launch-level guard for a command that starts with `orca-ide` as for the same command with `orca`, and the worktree hook blocks `orca-ide worktree create` without `--agent` exactly as it blocks the `orca` form.

## Constraints

- No change may make a guard refuse less. If one seems needed, stop and ask the coordinator.
- Change only source files under `src/superclaude/`, tests, the documents named in the tasks, and the byte copy of each changed guard script over the plugin script of the same name. Never edit, disable, move or reinstall an installed hook, and never change a real settings file.
- Never run `superclaude install` on this machine.
- Tests start hook scripts only with a temporary home folder and made-up input, and never call the real Orca program.
- No test is deleted, loosened or skipped. An exact expected text may be updated only where a task says the text itself changes.
- In `src/superclaude/hooks/scripts/launch-level-guard.sh`, the case label at line 600, the pattern at line 645 and the group read at line 650 change together in one task. One without the others refuses normal worker messages.
- Only the two fixed names `orca` and `orca-ide` are known. No name is read from an environment variable.
- The source names `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:52` as holding a sentence of forbidden tool words. It does not: that line is about the words close, fix and resolve. That file is not changed by this plan. `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:53` is the only place that holds the sentence.
- Saved test records under `docs/testing/` and `docs/designs/peer-coordinator-hook-feasibility-check.md` name guard version 6 as history and stay unchanged.
- Run only the test files a task names while building. The full test run happens once, before the commit, outside this plan.
- `.dev/tasks/` is staged with `git add .dev/tasks`. Nothing under `.claude/` is staged.

## Phase 1: The launch-level guard knows both names

## Task 1: Make the launch-level guard treat orca-ide as it treats orca, with tests seen failing first

Files: `src/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/skills/test_issue_orca_worktree.py`.

Tests first. In `tests/hooks/test_launch_level_guard.py` add one shared tuple `ORCA_NAMES = ("orca", "orca-ide")`. In `tests/hooks/test_launch_level_guard_worker.py` import it and add tests that take the existing allowed list (lines 61 to 78) and the existing refused lists (from line 109) and run them a second time with the leading program word replaced by `orca-ide`, at one launch level only. Add these further tests there:

- a parity test: the same message sent with `orca` and with `orca-ide` gets the same exit code and the same refusal text, for one allowed and three refused forms (a `--to` option, a line break in the command, a dollar sign inside a double-quoted body);
- `orca-ide worktree create --agent claude --prompt x`, `orca-ide terminal send --text x` and `/usr/local/bin/orca-ide orchestration worker-start --name x` are refused for a bound worker with the same decision code as the `orca` form;
- `orca-ide status`, `orca-ide worktree list` and `orca-ide orchestration check --terminal t` are allowed, as the `orca` forms are;
- `cat notes/orca-ide.md` and `orca-idex status` are allowed (not treated as Orca);
- a message whose quoted body holds the word `orca-ide` as a separate word is refused, as a body with the word `orca` is today (first confirm today's verdict for the `orca` body with the existing test helper and assert the same verdict for both names).

Run `uv run pytest tests/hooks/test_launch_level_guard_worker.py -q` before any script change and save the output to `./artifacts/t1-red.log`.

Then change the guard:

- line 600: the case label `orca)` becomes `orca | orca-ide)`; the body (lines 601 to 634) is unchanged;
- line 645: in `LL_RE_CALL` the literal `orca` becomes `orca(-ide)?`;
- line 650: `BASH_REMATCH[3]` becomes `BASH_REMATCH[4]`, because the new bracket adds one group before the argument list;
- line 10: `# launch-level-guard-version: 6` becomes `# launch-level-guard-version: 7`;
- comments near lines 601 to 604 and 639 to 642 that say "orca" for the program are extended to name both.

Then change the version constant and the tests that pin it:

- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`: `GUARD_VERSION_LINE` becomes `"# launch-level-guard-version: 7"`;
- `tests/hooks/test_launch_level_guard.py:267` and `:4927-4935`: expect version 7, add `"6"` to the list of old versions that must be absent, and rename the test at line 4927 to say seven;
- `tests/skills/test_issue_orca_worktree.py:1491`, `:2312-2338` and `:2496`: the expected current line becomes version 7, and one more stale case is added for an installed guard that says version 6.

The plugin copy of the guard is updated in Task 4, so `test_the_guard_and_its_mirror_carry_stamp_seven_and_agree` and the equality check in `tests/hooks/test_launch_level_guard_l2_tokens.py` stay red until then; that is expected for this task.

Acceptance criteria:
- `./artifacts/t1-red.log` shows the new `orca-ide` refused-form tests failing before the script change (the guard let those commands through).
- After the change, `uv run pytest tests/hooks/test_launch_level_guard_worker.py tests/skills/test_issue_orca_worktree.py -q` passes, and `uv run pytest tests/hooks/test_launch_level_guard.py -q` passes except the one mirror-equality test named above; output saved to `./artifacts/t1-green.log`.
- No existing test case was removed or had its expected verdict changed; the only edited expectations are the version number 6 to 7.
- Two mutation checks are recorded in `./artifacts/t1-mutation.md`, each made on a temporary edit that is undone afterwards: with only the line 645 change undone, the `orca-ide` allowed-message tests fail; with only the line 650 change undone, the existing `orca` allowed-message tests fail.
- `git diff -- src/superclaude/hooks/scripts/launch-level-guard.sh` shows changes only at the version line, the case label, the pattern, the group read and comments.
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-guard.sh:600

## Phase 2: The worktree hook knows both names

## Task 2: Make the worktree hook block orca-ide worktree create without --agent

Files: `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`, `tests/hooks/test_require_orca_worktree_agent.py`.

Tests first. In `tests/hooks/test_require_orca_worktree_agent.py` import `ORCA_NAMES` from `tests/hooks/test_launch_level_guard.py` (or define the same tuple there if the import would start a cycle, with a test asserting the two tuples are equal). Add a second pass over `BLOCKED` (line 57) and `ALLOWED` (line 101) in which every separate word `orca` in command position is written `orca-ide`, built with one helper so the lists are not copied by hand. Add blocked cases `orca-ide worktree create --name x` and `/usr/local/bin/orca-ide worktree create --name x`, and allowed cases `orca-idex worktree create --name x`, `cat notes/orca-ide.md` and `orca-ide worktree create --name x --agent claude --prompt t`. Run `uv run pytest tests/hooks/test_require_orca_worktree_agent.py -q` before the script change and save the output to `./artifacts/t2-red.log`.

Then change the hook:

- line 145: `b == "orca" || b ~ /^\$/` becomes `b == "orca" || b == "orca-ide" || b ~ /^\$/`;
- header comment lines 4, 30, 35, 37 and 92: say that the command word may be `orca` or `orca-ide`;
- refusal text at lines 352 to 353: name both programs (for example "runs `orca worktree create` (or `orca-ide worktree create`) without `--agent`"); update `BLOCK_MESSAGE` in the test file to the new exact text.

Acceptance criteria:
- `./artifacts/t2-red.log` shows the new blocked `orca-ide` cases failing before the script change (exit code 0 instead of 2).
- After the change `uv run pytest tests/hooks/test_require_orca_worktree_agent.py -q` passes, except any test that compares the hook with its plugin copy, which Task 4 restores; output saved to `./artifacts/t2-green.log`.
- Every command in the original `BLOCKED` list is still blocked and every command in the original `ALLOWED` list is still allowed; the only edited expectation is the exact refusal text.
- The fail-open cases of the file (`FAIL_OPEN`) pass unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145

## Task 3: Add one test that runs both guards on the same orca-ide command

Depends on: Task 2

File: `tests/hooks/test_launch_level_guard_worker.py`.

Add one test that sends `orca-ide worktree create --agent claude --prompt x` and `orca worktree create --agent claude --prompt x` through both scripts with a temporary home folder: `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` alone allows each (exit code 0, empty output), and `src/superclaude/hooks/scripts/launch-level-guard.sh` refuses each for a bound worker with the same decision code and text. This is the check that issue 1775 asks for by name.

Acceptance criteria:
- `uv run pytest tests/hooks/test_launch_level_guard_worker.py -q -k "both_guards or two_guards"` selects and passes the new test; output saved to `./artifacts/t3-green.log`.
- The test starts each script with a temporary home folder and made-up input only.
- The test fails when Task 1's line 600 change is undone on a temporary edit (recorded in `./artifacts/t3-mutation.md`, edit undone afterwards).

## Phase 3: Copies and worker instructions

## Task 4: Copy the two changed guard scripts over their plugin copies

Depends on: Task 2

Copy `src/superclaude/hooks/scripts/launch-level-guard.sh` unchanged over `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, and `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` unchanged over `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh`. Change nothing else under `plugins/superclaude/`.

Acceptance criteria:
- `cmp` reports each plugin script equal to its source script; output saved to `./artifacts/t4-cmp.log`.
- `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_l2_tokens.py tests/hooks/test_require_orca_worktree_agent.py -q` passes with no failure left; output saved to `./artifacts/t4-green.log`.
- `git status --short plugins/` lists exactly those two files.
- The three plugin equality tests in `tests/cli/test_install_hooks.py` are not run by this task (a governed session cannot name that file in a shell command); the task records in `./artifacts/t4-cmp.log` that the byte equality they check is shown by `cmp`, and that CI runs them.
- Start state: none, launch path unchanged: plugins/superclaude/hooks/scripts/launch-level-guard.sh:600

## Task 5: Name orca-ide in the worker brief's sentence of forbidden words

Depends on: Task 1

File: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, line 53.

In the sentence "none of the words orca, tmux, screen, ccsession, install_hooks, git, gh or issue-pipeline spelled out as names of tools or commands", add `orca-ide` right after `orca`. Change nothing else on the line. This only adds a warning for workers; it changes no guard.

Acceptance criteria:
- `git diff -- src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` shows one changed line whose only difference is the added word.
- `uv run pytest tests/issue_pipeline/test_brief.py -q` passes; output saved to `./artifacts/t5-green.log`.
- A search of `tests/` for the old sentence finds no test that pins it (result recorded in `./artifacts/t5-green.log`).
- Start state: none, launch path unchanged: src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:53

## Phase 4: Documents

## Task 6: Record the second name, the new version and the limits in three documents

Depends on: Task 1

Files and changes:

- `docs/designs/sc-issue-launch-level-hook.md`, section 5.1, the Escape rule (line 178): say that the rule applies to a word whose base name is `orca` or `orca-ide`; add the written limits (a program name held in a variable or written with a wildcard is not seen, only the two fixed names are known, no name is read from the environment); add that text which only mentions the word `orca-ide` is refused in a governed session, as text with `orca` is.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`: add one version row after the row at line 230, in the same table form, for the step from `# launch-level-guard-version: 6` to `# launch-level-guard-version: 7` (adds the program name `orca-ide`), naming the same two source places.
- `docs/user-guide/freshness-hooks.md`, lines 54 to 55: say the hook blocks `orca worktree create` and `orca-ide worktree create` without `--agent`.

Acceptance criteria:
- Each of the three files names `orca-ide` at the place listed, and the technical reference holds a row with version 7.
- `uv run pytest tests/skills/test_release_testing_baselines.py tests/hooks/test_launch_level_guard.py -q` passes (the tests that read documents and the design file); output saved to `./artifacts/t6-green.log`.
- No file under `docs/testing/` is changed.
- `make lint` passes; output saved to `./artifacts/t6-lint.log`.
