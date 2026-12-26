---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-plan07SmallScrip-20261225-201527
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Three small scripts do their job in common settings (sub-issue 1822 of issue 1775)

Source: ./source.md
Goal: The reminder for the recommend skill reaches the model, the `ic` launcher (the script that starts Claude Code with chosen models) starts on old versions of bash, and the ask check (the hook that checks the format of a question for a person) starts no Python for plain Orca task commands.

## Constraints

- No change may make a guard refuse less. If one seems needed, stop and ask the coordinator.
- Why the ask check change refuses nothing less: for a Bash command the Python check can only report something when the command holds `--question` after shell parsing, or when the command cannot be parsed (`src/superclaude/cli/sweep/ask_format.py:423-445` and `:495-500`). A command with no quote and no backslash always parses and holds `--question` only if those letters are in the text. So for every command the new condition skips, today's result is already "valid, nothing found, nothing printed, nothing logged", except the `unavailable` log row written today when the `superclaude` program is missing or its run fails (review finding M5). Changed verdicts, all stricter (review finding M1): commands that hold `orchestration` and a quote, a backslash or `--question`, with no `ask` in the command, in a hook input that passes the quick test at `ask-format-check.sh:122-137` (through `ask`, `DECISION NEEDED:`, `AskUserQuestion` or `"Edit"`; review finding N1), end early today and will now be checked. One that cannot be split gets the `unparsed` note; one with `--question` gets the question check, which can refuse it in the owner's blocking mode.
- Change only these files: `src/superclaude/hooks/scripts/sc-recommend-phase0.sh`, `src/superclaude/scripts/ic`, `src/superclaude/hooks/scripts/ask-format-check.sh`, `tests/skills/test_sc_recommend_routing_contract.py`, `tests/hooks/test_ask_format_check.py` and one new file `tests/hooks/test_ic_launcher_args.py`. A further file needs the coordinator's yes first, written into the sub-issue text under "Extra files"; stop and ask, naming the file.
- None of the three scripts has a plugin copy; no file under `plugins/` changes. `src/superclaude/hooks/hooks.json` and `src/superclaude/cli/ic.py` do not change.
- In `ask-format-check.sh` the raw test at lines 130-135 (the `*ask*` test at line 132) stays byte-identical.
- In the two existing test files, tests are only added. No existing test is edited, deleted, loosened or skipped, and no existing expected verdict changes. `tests/cli/test_ic_launcher.py` is not edited.
- All new tests are written in Task 1, before any script changes, and their failing run is saved there. Tasks 2 to 4 add no new test expectation; if a Task 1 test turns out to be wrong, stop and ask.
- Tests start the scripts only with a temporary home folder and made-up input. Never edit, disable, move or reinstall an installed hook, never change a real settings file, and never run `superclaude install` on this machine.
- Every exit status of the two hooks stays 0, as today.
- Written limits, to be repeated in the pull request text: the `ic` fault shows only on bash older than 4.4, so it was not run on old bash and is checked by a text test plus runs on current bash; a command with `--question` in a hook input that holds none of `ask`, `DECISION NEEDED:`, `AskUserQuestion` or `"Edit"` (review findings M1, N1) is stopped by the unchanged raw test at line 132 today and stays so; whether Claude Code shows the reminder to the model was not seen in a live session, the output uses the same JSON form the ask check already prints at `ask-format-check.sh:393`.
- While building, run only the test files a task names. After Task 4 and before the commit the worker runs the full suite once with `make test` and saves the output to `./artifacts/full-run.log` (a log over 1000 lines is kept out of git and listed with its sha256 in `./artifacts/raw-records.md`). Failures in `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py` are rerun alone with the session's own environment variables unset before they count.
- The worker never merges and never rebases. After the commit and before the push the worker reports to the coordinator, who brings `origin/integration` in; then the worker runs `make sync-dev`, `make verify-sync` and `make test` again. A failed repeated run means no push.
- Only the coordinator writes to an issue. The source says "Tell issue 1697 first, because it also names the reminder script": the worker asks the coordinator to do that in the plan approval ask and does not write there.
- The three low findings of the second review of pull request 1899 (short warning text, memory description that starts with a blank line, temporary file after a killed trim) concern the freshness scripts. None of those files is in this plan; they do not belong to sub-issue 1822.
- Handoff to the pull request: one outcome each for findings C-0703, C-0709 and C-0748; the tests run with before and after results (from `./artifacts/t1-red.log` and `./artifacts/t4-acceptance.log`); the changed verdicts named in the second constraint (review finding M1); the written limits; the lines "Refs IronbellyOrg/IronClaude#1822" and "Refs IronbellyOrg/IronClaude#1775". A governed worker writes this text to a file and passes the file.
- `.dev/tasks/` is staged with `git add .dev/tasks`. Nothing under the project settings folder is staged.

## Phase 1: Tests first, seen failing

## Task 1: Write the new tests for the three scripts and save one failing run

Files: `tests/skills/test_sc_recommend_routing_contract.py` (tests added), `tests/hooks/test_ask_format_check.py` (tests added), a new `tests/hooks/test_ic_launcher_args.py`. No script is changed in this task.

Tests of new behaviour (each must fail today):

- Reminder as JSON, added to `tests/skills/test_sc_recommend_routing_contract.py` with the skip rule and command of the test at lines 394-425, but with an environment that holds only a temporary `HOME` and the program search path (review finding M2). For the payload `{"tool_name": "Skill", "tool_input": {"skill": "sc-recommend"}}`: the whole standard output parses as one JSON object; `hookSpecificOutput.hookEventName` is `PreToolUse`; `hookSpecificOutput.additionalContext` holds `<sc-recommend-phase0-reminder` and `</sc-recommend-phase0-reminder>`; the standard output is shorter than 10,000 characters; the exit status is 0.
- No Python for plain task commands, added to `tests/hooks/test_ask_format_check.py` with its `run` and `tool_payload` helpers. For each of the Bash commands `orca orchestration task-list --json` and `orca orchestration task-create --title x`, with the stand-in `superclaude` on the path and the reply `BAD`: the stand-in is not called, nothing is printed and the log is empty.
- Changed verdict (review finding M1), same file and helpers: for the Bash command `orca orchestration check --question x` with the `description` `list tasks` in the tool input, the stand-in `superclaude` is called.
- Safe form in `ic`, in the new `tests/hooks/test_ic_launcher_args.py`. A text test reads `src/superclaude/scripts/ic`: there are exactly two lines that hold `exec claude`, each of them holds `${claude_args[@]+"${claude_args[@]}"}`, and no line of the file expands the array as a bare `"${claude_args[@]}"` outside that form.

Tests that must pass before and after (each must pass today):

- Ask check, added to `tests/hooks/test_ask_format_check.py`. The stand-in `superclaude` is called for a Bash command in which `ask` follows a space (`orca orchestration ask`), a tab and a line break; these three commands hold no quote, no backslash and no `--question`, so only the `ask` rule can start the checker for them. It is called when `ask` follows a quote (`orca orchestration 'ask' --question x`). It is called for a command that holds `--question` and no `orchestration ask` (`orca orchestration task-show --question x`). It is called for `orca orchestration task-show --ques"tion" 'x'`. It is called for `orca orchestration task-show --ques\tion x` (the backslash is a real character, not a tab); it holds no quote, so only the backslash rule can start the checker for it (review finding M3). For a command that holds `orchestration ask`, with the reply `GOOD` nothing is printed and with the reply `BAD` the printed context holds `ask-format:`, the same as the existing test at lines 446-450 expects; add the same pair for one more spelling, with the ask after another command on a second line.
- `ic` with a stand-in `claude`, in `tests/hooks/test_ic_launcher_args.py`, built like `run_ic` in `tests/cli/test_ic_launcher.py:34-68` (a stand-in `claude` first on a test-only program search path, a temporary `HOME`, `AIENV` pointing at an empty temporary file). The stand-in prints one line per argument it received. With no arguments the stand-in receives exactly `--dangerously-skip-permissions`; with `--no-yolo` it receives no argument; with `-- one "two words"` it receives exactly `--dangerously-skip-permissions`, `one`, `two words`; with `--no-yolo -- one "two words"` it receives exactly `one`, `two words`.

Then run `uv run pytest tests/skills/test_sc_recommend_routing_contract.py tests/hooks/test_ask_format_check.py tests/hooks/test_ic_launcher_args.py -v` once, before any script change, and save the complete output as `./artifacts/t1-red.log`. Write `./artifacts/t1-red.md`: one line per failing test with its cause in today's script (file and line), and the list of new tests that pass today.

Acceptance criteria:
- The three test files hold a test for every bullet above; `uv run ruff check` on the three files passes.
- `./artifacts/t1-red.log` shows failing tests for exactly: the reminder as JSON, the two plain task commands, the changed-verdict test (review finding M1), and the text test of `ic`. A test of new behaviour that passes today is a reason to stop and ask.
- Every test of the "must pass before and after" group and every test that existed before this task passes in `./artifacts/t1-red.log`. One of them failing today is a reason to stop and ask.
- The diff of this task holds only added lines in the two existing test files and the new test file; no file under `src/` or `plugins/` is changed.
- Each new test that runs a script (review finding M2) uses a temporary `HOME`; none reads or writes the real home folder.

## Phase 2: The three scripts

## Task 2: Print the reminder as JSON the model receives

Depends on: Task 1

File: `src/superclaude/hooks/scripts/sc-recommend-phase0.sh`. Finding C-0703 (FR-13).

- The reminder text printed at lines 38-102 is passed through `jq` and printed as one JSON object: `hookSpecificOutput` with `hookEventName` set to `PreToolUse` and `additionalContext` set to the reminder text. The text between `<sc-recommend-phase0-reminder` and `</sc-recommend-phase0-reminder>` stays in the script, in a quoted here-document, with not one word changed.
- When `jq` fails at that step the script prints nothing and still exits 0.
- The header comment at lines 10-13 is corrected: on exit 0, plain text on standard output is not shown to the model; the script prints JSON with `hookSpecificOutput.additionalContext`, which is. The corrected comment does not hold the text `<sc-recommend-phase0-reminder`, because the existing test at lines 365-391 reads the reminder from the first place that text appears.
- The match conditions (lines 26-36) and every `exit 0` stay as they are; no other exit status is added.

Acceptance criteria:
- `uv run pytest tests/skills/test_sc_recommend_routing_contract.py -v` passes in full, the new JSON test included, with no edit to a test that existed before Task 1; output saved as `./artifacts/t2-tests.log`.
- For the three payloads that do not match and for input that is not JSON, the standard output is still empty (the existing test at lines 394-425 passes).
- The reminder text between its two tags is byte-identical to today's (shown by the diff).
- `tests/cli/test_install_hooks.py` passes with no edit.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:140

## Task 3: Make the ic launcher start on old bash with no forwarded arguments

Depends on: Task 2

File: `src/superclaude/scripts/ic`. Finding C-0709 (FR-14).

- In both start lines (128 and 130) `"${claude_args[@]}"` becomes `${claude_args[@]+"${claude_args[@]}"}`. Under `set -u` (line 23), bash older than 4.4 stops with "unbound variable" when an empty array is expanded the old way; the new form expands to nothing for an empty array and to the same arguments otherwise.
- Nothing else in the file changes.

Acceptance criteria:
- `uv run pytest tests/hooks/test_ic_launcher_args.py tests/cli/test_ic_launcher.py -v` passes in full with no edit to `tests/cli/test_ic_launcher.py`; output saved as `./artifacts/t3-tests.log`.
- The stand-in `claude` receives exactly the arguments named in Task 1 in all four cases.
- The diff of the file holds exactly the two changed lines.
- Start state: none, launch path unchanged: src/superclaude/cli/ic.py:13

## Task 4: Skip the Python check for commands that cannot hold a question, then run the closing checks

Depends on: Task 3

File: `src/superclaude/hooks/scripts/ask-format-check.sh`. Finding C-0748 (FR-15).

- The condition at lines 269-277 changes. Today a Bash command goes on to the Python check when its parsed text holds `orchestration` and `ask`. After the change, a command that holds `orchestration` ends there (exit 0, no Python) only when all of these are true of the parsed text: it holds no single quote, no double quote and no backslash; it holds no `ask` except directly after the letter `t`; it holds no `--question`. In every other case it goes on to the Python check, also when it holds no `ask` (review finding M1). A command without `orchestration` ends there as today.
- An `ask` at the very start of the text, or after any character other than a lower-case `t`, counts as an `ask` and goes on to the check. A way of testing this that also sends a few harmless commands on to the check is acceptable; one that skips a command the rule above does not allow to skip is not.
- The raw test at lines 130-135 stays byte-identical. The comment at line 268 is brought in line with the new condition. Nothing else in the file changes.
- Then run `make sync-dev`, `make verify-sync` and `make lint`, saved as `./artifacts/t4-sync.log`.
- Then run the acceptance set and save the output as `./artifacts/t4-acceptance.log`: `uv run pytest tests/skills/test_sc_recommend_routing_contract.py tests/hooks/test_ask_format_check.py tests/hooks/test_ic_launcher_args.py tests/cli/test_ic_launcher.py tests/hooks/test_ask_format_check_registration.py tests/cli/test_install_hooks.py tests/unit/test_cli_install.py -v`.

Acceptance criteria:
- `uv run pytest tests/hooks/test_ask_format_check.py -v` passes in full: for `orca orchestration task-list --json` and `orca orchestration task-create --title x` the stand-in `superclaude` is not called; every test of the "must pass before and after" group and every test that existed before Task 1 passes with no edit.
- Every command that holds `orchestration ask` gets the same printed result as before the change: the `GOOD` and `BAD` tests for it pass in both `./artifacts/t1-red.log` and `./artifacts/t4-acceptance.log` (review finding M4).
- `git diff` of the file shows no changed line in the range 116-150.
- `./artifacts/t4-sync.log` shows `make sync-dev`, `make verify-sync` and `make lint` ending without an error; `./artifacts/t4-acceptance.log` shows every named test file passing with no failure and no error.
- `git status` shows no changed file under `plugins/`, and the changed files of the whole plan are exactly the six files named in the Constraints (plus this package).
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:130
