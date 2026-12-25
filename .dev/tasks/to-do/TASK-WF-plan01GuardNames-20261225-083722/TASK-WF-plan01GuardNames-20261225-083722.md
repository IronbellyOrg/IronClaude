---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan01GuardNames-20261225-083722
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Both guards recognise the program name orca-ide (sub-issue 1816 of issue 1775)

Source: ./source.md
Goal: A governed session (one started under a launch level, a limit on what it may do) gets the same verdict from the launch-level guard for a command that names `orca-ide` as for the same command with `orca`, and the worktree hook blocks `orca-ide worktree create` without `--agent` exactly as it blocks the `orca` form.

## Constraints

- Approval on record. The coordinator's words in the part 2 task text for issue 1775 (2026-12-25): "YES, sub-issue 01 may also change worker-brief.txt and the launch-prompt.md template, for the one forbidden-word sentence each. It only adds a warning word and makes no guard refuse less. Keep the source and plugin copies of each in step where a test requires it." Both templates are therefore approved extra files. Neither has a plugin copy.
- No change may make a guard refuse less. If one seems needed, stop and ask the coordinator.
- One known exception needs a yes. Today `orca-ide orchestration send --body "orca orchestration send"` is refused, and after Task 2 it is allowed, as the `orca` form is today: guard lines 600 and 628 match the word `orca` inside the quoted text, the line 645 pattern does not match the program name `orca-ide`, and line 678 marks the call for refusal. The class is a `send` or `ask` call typed with `orca-ide` whose quoted text holds the words of a `send` or `ask` call under `orca`. The coordinator is asked, with the plan approval and with those guard lines, for the owner's own yes to exactly this class. With that yes on record, build as written. If the answer is no, or none is on record, do not start Task 2; stop and ask the coordinator. (M5)
- Change only the files a task names. A further file needs the coordinator's yes first; stop and ask, naming the file.
- Never edit, disable, move or reinstall an installed hook, and never change a real settings file. Never run `superclaude install` on this machine.
- Tests start hook scripts only with a temporary home folder and made-up input, and never call the real Orca program.
- No test is deleted, loosened or skipped. An expected value may be edited only where a task names it. If a second-pass row gets a different verdict with `orca-ide` than the same row gets with `orca`, stop and ask; do not edit the expectation.
- All test changes are made in Task 1, before any script changes, and their failing run is saved there. Tasks 2 to 6 add no new test expectation.
- In `src/superclaude/hooks/scripts/launch-level-guard.sh`, the case label at line 600, the pattern at line 645 and the group read at line 650 change together in Task 2. One without the others refuses normal worker messages.
- Edits in `src/superclaude/hooks/scripts/launch-level-guard.sh` add and remove no lines. `docs/testing/release/a6-baseline.md` pins guard lines 72, 77, 84 and 696 by number.
- Only the two fixed names `orca` and `orca-ide` are known. No name is read from an environment variable.
- Saved test records under `docs/testing/` and `docs/designs/peer-coordinator-hook-feasibility-check.md` name guard version 6 as history and stay unchanged.
- The test `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` keeps its name, because `tests/ci_support/trials/S-04.txt` lists it by name and that file is not changed.
- `make sync-dev` overwrites this checkout's generated hook copies under its project settings folder. Run it only if the coordinator's approval reply for this plan allows it (Task 6 says what to do otherwise).
- While building, run only the test files a task names. After Task 6 and before the commit the worker runs the full suite once with `make test` and saves the output to `./artifacts/full-run.log`. Failures in `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py` are rerun alone with the session's own environment variables unset before they count.
- The worker never merges, because the guard refuses a merge at every launch level. Who brings the newest `origin/integration` into this branch is the coordinator's answer to the plan approval: either the coordinator updates the branch, or the worker runs `git fetch` and then `git rebase origin/integration` while the branch is not yet on the remote. The update sits after the commit (closing step 4 of the launch text) and before closing step 5, unless the coordinator made it before Task 1. If no answer is on record at that point, stop and ask the coordinator, and do not push. (M2)
- After any update, confirm each line this plan names by its text, and confirm that the guard's version line on `origin/integration` reads 6; if not, stop and ask. (M2)
- After an update made later than the full run, run `make sync-dev` and `make verify-sync` again, then `make test`, saved to `./artifacts/full-run-after-update.log`. A failed repeated run means no push. (M2)
- Handoff to the pull request: the pull request text holds the forms that become refused on a machine where the program is `orca-ide` (a message with `--to`, a line break, a dollar sign in the quoted text, verbs outside the allowed list, and any text that holds the word as a separate word); the notice that every machine needs `superclaude install --force` before its next governed launch; one outcome each for findings C-0696 and C-0702; the tests run with before and after results (from `./artifacts/t1-red.log` and `./artifacts/t6-acceptance.log`); every verdict that changed (including the class above that becomes allowed) (M5); and the two "Refs" lines for sub-issue 1816 and issue 1775. A governed worker writes this text to a file and passes the file, never the text inside a shell command.
- `.dev/tasks/` is staged with `git add .dev/tasks`. Nothing under the project settings folder is staged.

## Phase 1: Tests first, seen failing

## Task 1: Write every new and changed test expectation and save one failing run

Files: `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/hooks/test_require_orca_worktree_agent.py`, `tests/skills/test_issue_orca_worktree.py`. No script is changed in this task.

Shared pieces, in `tests/hooks/test_launch_level_guard.py`:

- one tuple `ORCA_NAMES = ("orca", "orca-ide")`;
- one helper that returns a command with every separate word `orca` written as the given name. A separate word is `orca` with no letter, digit, underscore, dot or hyphen directly before or after it, so `/usr/local/bin/orca` is rewritten, a row where the program is not the first word (`ls; orca agent launch`, `X=1 orca ...`, `env orca ...`) is rewritten, and `orca.md`, `orcax` and `orca-ide` are left alone. Only `tests/hooks/test_launch_level_guard_worker.py` and `tests/hooks/test_require_orca_worktree_agent.py`, which run lists a second time, import from there, and each only the names it uses (if an import would start a cycle, define them in the importing file and add a test that the tuples are equal) (M1).

Second pass of the existing lists, at one launch level only, each row built with the helper and asserting the verdict the row has today:

- in `tests/hooks/test_launch_level_guard.py`: every row of `ESCAPE_BASH` (line 3267, expected refused) and of `NONE_BASH` (line 3306, expected allowed) that the helper changes, through the same oracle the lists use at lines 3367 to 3368; also the `orca` rows at lines 3453, 3484 to 3486, 3699 to 3700 and 4609 (M6);
- in `tests/hooks/test_launch_level_guard_worker.py`: the allowed send and ask list (lines 61 to 75), the refused address list (lines 109 to 188), the refused completion-message list (lines 216 to 231) (M6), the list of every other blocked word (lines 283 to 307) and the read-only allowed list (lines 315 to 329). An inline list may be lifted to a module-level name so it can be reused; its rows and expectations stay as they are;
- in `tests/hooks/test_require_orca_worktree_agent.py`: `BLOCKED` (line 57) and `ALLOWED` (line 101); each second-pass `BLOCKED` row also compares the refusal text with `BLOCK_MESSAGE`, as the existing test at line 133 does (M7).

Further tests in `tests/hooks/test_launch_level_guard_worker.py`:

- a parity test: the same message sent with `orca` and with `orca-ide` gets the same exit code and the same refusal text, for one allowed and three refused forms (a `--to` option, a line break in the command, a dollar sign inside a double-quoted body);
- `orca-ide worktree create --agent claude --prompt x`, `orca-ide terminal send --text x` and `/usr/local/bin/orca-ide orchestration worker-start --name x` are refused for a bound worker with the same decision code as the `orca` form;
- `orca-ide status`, `orca-ide worktree list` and `orca-ide orchestration check --terminal t` are allowed, as the `orca` forms are;
- the worker's own `send`, `ask` and `worker_done` forms with `orca-ide` are allowed when the message text does not hold the word;
- `cat notes/orca-ide.md` and `orca-idex status` are allowed (not treated as Orca);
- one test of the class that the Constraints say becomes allowed: `orca-ide orchestration send --body "orca orchestration send"` and the same command typed with `orca` are both expected to be allowed. Write both as literal strings, because the helper would also rewrite the quoted text. (M5)
- a message whose quoted body holds `orca-ide` as a separate word gets the verdict that a body with the word `orca` gets today (assert the `orca` verdict first, then the same for the second name);
- the combined test that issue 1775 asks for by name: `orca-ide worktree create --agent claude --prompt x` and the `orca` form each pass `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` alone (exit code 0, empty output) and are each refused by `src/superclaude/hooks/scripts/launch-level-guard.sh` for a bound worker with the same decision code and text.

Further tests in `tests/hooks/test_require_orca_worktree_agent.py`:

- blocked: `orca-ide worktree create --name x` and `/usr/local/bin/orca-ide worktree create --name x`;
- allowed: `orca-idex worktree create --name x`, `cat notes/orca-ide.md` and `orca-ide worktree create --name x --agent claude --prompt t`;
- `BLOCK_MESSAGE` (lines 31 to 37) becomes the new exact text of Task 3: its first line ends "runs `orca worktree create` (or `orca-ide worktree create`) without `--agent`.", its second line is `Use: orca worktree create --name <name> --agent claude --prompt "<task>" (or the same with orca-ide)`, and its last line is "Supervised workers use `orca orchestration worker-start` (or `orca-ide orchestration worker-start`)." The two middle lines stay as they are.

Version expectations:

- `tests/hooks/test_launch_level_guard.py:267` and `:4927-4935`: expect version 7 and add `"6"` to the list of old versions that must be absent. The test at line 4927 keeps its name; add a one-line comment that the name is pinned by a trial list;
- `tests/skills/test_issue_orca_worktree.py:1491`, `:2312-2338` and `:2496`: the expected current line becomes version 7, and one more stale case is added for an installed guard that says version 6.

Then run `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_require_orca_worktree_agent.py tests/skills/test_issue_orca_worktree.py -q` once, before any script change, and save the output to `./artifacts/t1-red.log`.

Acceptance criteria:
- `./artifacts/t1-red.log` shows as failing: the second-pass refused rows of `ESCAPE_BASH`, of the two refused lists of the worker test file and of `BLOCKED`; the second-pass rows `backtick`, `dollar`, `line-break` and `over-8192-bytes` of the completion-message list and those of lines 3484, 3699 to 3700 and 4609 of the guard test file (M6); the three named refused `orca-ide` forms; the body-word test for the second name; the combined two-guard test; the two new blocked worktree cases; the exact refusal text test; the version 7 expectations; the new stale case for version 6; and the test of the newly allowed class (M5).
- `./artifacts/t1-red.md` lists every failing test of that run and says for each which Task 1 change makes it fail. No test fails for another reason; if one does, stop and ask.
- The second-pass allowed rows, the allowed `orca-ide` forms (all but the test of the newly allowed class) (M5) and the not-Orca cases pass in that run (they must pass before and after).
- `git diff --stat` shows changes only in the four test files; no existing row was removed and no expected verdict of an existing row was changed. The only edited expectations are the version number and `BLOCK_MESSAGE`.

## Phase 2: The two guards know both names

## Task 2: Make the launch-level guard treat orca-ide as it treats orca

Depends on: Task 1

Files: `src/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`.

Record the guard's line count first (`wc -l`). Then change the guard, editing each line in place:

- line 600: the case label `orca)` becomes `orca | orca-ide)`; the body (lines 601 to 634) is unchanged;
- line 645: in `LL_RE_CALL` the literal `orca` becomes `orca(-ide)?`;
- line 650: `BASH_REMATCH[3]` becomes `BASH_REMATCH[4]`, because the new bracket adds one group before the argument list;
- line 10: `# launch-level-guard-version: 6` becomes `# launch-level-guard-version: 7`;
- the comments at lines 601 to 604 and 639 to 642 that name the program are reworded on their existing lines to name both.

Then `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`: `GUARD_VERSION_LINE` becomes `"# launch-level-guard-version: 7"`.

The plugin copy of the guard is updated in Task 6, so the mirror test `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` and the equality check in `tests/hooks/test_launch_level_guard_l2_tokens.py` stay failing until then. So do the plugin tests of `tests/skills/test_release_testing_baselines.py`; do not change the saved baseline to accommodate temporary differences. (M3)

Acceptance criteria:
- `uv run pytest tests/hooks/test_launch_level_guard_worker.py tests/skills/test_issue_orca_worktree.py -q` and `uv run pytest tests/skills/test_release_testing_baselines.py -k "not plugin" -q` pass (M3), and `uv run pytest tests/hooks/test_launch_level_guard.py -q` passes except the one mirror test named above; output saved to `./artifacts/t2-green.log`.
- The guard has the same number of lines before and after; both counts are in `./artifacts/t2-green.log`.
- `git diff -- src/superclaude/hooks/scripts/launch-level-guard.sh` shows changes only at the version line, the case label, the pattern, the group read and the two comment blocks.
- Two mutation checks are recorded in `./artifacts/t2-mutation.md`, each on a temporary edit that is undone afterwards: with only the line 645 change undone, the `orca-ide` allowed-message tests fail; with only the line 650 change undone, the existing `orca` allowed-message tests fail. A third: with only the line 600 change undone, the combined two-guard test fails.
- No test file is changed by this task.
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-guard.sh:600

## Task 3: Make the worktree hook block orca-ide worktree create without --agent

Depends on: Task 1

File: `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`.

- line 145: `b == "orca" || b ~ /^\$/` becomes `b == "orca" || b == "orca-ide" || b ~ /^\$/`;
- header comment lines 4, 30, 35, 37 and 92: say that the command word may be `orca` or `orca-ide`;
- refusal text: line 352 ends "runs `orca worktree create` (or `orca-ide worktree create`) without `--agent`."; line 353 becomes `Use: orca worktree create --name <name> --agent claude --prompt "<task>" (or the same with orca-ide)`; line 356 becomes "Supervised workers use `orca orchestration worker-start` (or `orca-ide orchestration worker-start`)." Lines 354 and 355 stay as they are. The text must equal `BLOCK_MESSAGE` as written in Task 1.

Acceptance criteria:
- `uv run pytest tests/hooks/test_require_orca_worktree_agent.py -q` passes, except any test that compares the hook with its plugin copy, which Task 6 restores; output saved to `./artifacts/t3-green.log`.
- Every command in the original `BLOCKED` list is still blocked, every command in the original `ALLOWED` list is still allowed, and the fail-open cases (`FAIL_OPEN`) pass unchanged.
- No test file is changed by this task.
- Start state: none, reads no runtime id at start: src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145

## Phase 3: Worker instructions and documents

## Task 4: Name orca-ide in the one forbidden-word sentence of each worker template

Depends on: Task 2

Files: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` (line 53) and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (line 93).

Before each edit, search `tests/`, `src/`, `plugins/`, `docs/` and `scripts/` for the words being touched ("ccsession, install_hooks" for the brief; "no tool or command names" for the launch prompt) and record the result in `./artifacts/t4-search.log`. If a test pins either wording, stop and ask the coordinator, naming the test, before changing anything.

- `worker-brief.txt:53`: in "none of the words orca, tmux, screen, ccsession, install_hooks, git, gh or issue-pipeline spelled out as names of tools or commands", add `orca-ide` right after `orca`. Nothing else on the line changes.
- `launch-prompt.md:93`: "no tool or command names and no word that ends in" becomes "no tool or command names (the program name orca-ide is one, as orca is) and no word that ends in". Nothing else on the line changes.

Both edits only add a warning for workers; they change no guard.

Acceptance criteria:
- `git diff` of the two files shows one changed line each, whose only difference is the added words.
- `uv run pytest tests/issue_pipeline/test_brief.py tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py tests/skills/test_confirmation_channels.py tests/hooks/test_launch_level_guard_worker.py -q` passes; output saved to `./artifacts/t4-green.log`. A failure caused by a size limit or a stored hash of a template is a stop and ask, not a reason to edit a test.
- `./artifacts/t4-search.log` holds both searches and their results.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:53

## Task 5: Record the second name, the new version and the limits in three documents

Depends on: Task 2

Files and changes:

- `docs/designs/sc-issue-launch-level-hook.md`, section 5.1, the Escape rule (line 178): say that the rule applies to a word whose base name is `orca` or `orca-ide`; add the written limits (a program name held in a variable or written with a wildcard is not seen, only the two fixed names are known, no name is read from the environment); add that text which only mentions the word `orca-ide` is refused in a governed session, as text with `orca` is.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`: add one version row after the row at line 230, in the same table form, for the step from `# launch-level-guard-version: 6` to `# launch-level-guard-version: 7` (adds the program name `orca-ide`), naming the same two source places. The sentences at lines 1696 to 1698 of that file are not changed by this plan.
- `docs/user-guide/freshness-hooks.md`, lines 54 to 55: say the hook blocks `orca worktree create` and `orca-ide worktree create` without `--agent`.

Acceptance criteria:
- Each of the three files names `orca-ide` at the place listed, and the technical reference holds a row with version 7.
- `uv run pytest tests/skills/test_release_testing_baselines.py -k "not plugin" -q` passes (M3); output saved to `./artifacts/t5-green.log`.
- No file under `docs/testing/` is changed.

## Phase 4: Copies and closing checks

## Task 6: Copy the two changed guard scripts over their plugin copies and run the closing checks

Depends on: Task 5

Copy `src/superclaude/hooks/scripts/launch-level-guard.sh` unchanged over `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, and `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` unchanged over `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh`. Change nothing else under `plugins/superclaude/`. This task runs after Tasks 2, 3, 4 and 5, so it follows the last change to a file under `src/superclaude/`.

Then the closing checks, in this order:

- if the coordinator's approval reply for this plan allows it, run `make sync-dev` and then `make verify-sync`, saving both outputs to `./artifacts/t6-sync.log`. If the reply does not allow it, or says nothing about it, run neither, leave Task 6 open, and stop and ask the coordinator (M4). If either command fails for a reason outside the files this plan changes, stop and ask;
- `make lint`, output saved to `./artifacts/t6-lint.log`;
- the source's acceptance command `uv run pytest tests/hooks tests/skills/test_issue_orca_worktree.py -q`, output saved to `./artifacts/t6-acceptance.log`.
- the whole baseline file, now that the copies are made: `uv run pytest tests/skills/test_release_testing_baselines.py -q`, output saved to `./artifacts/t6-baselines.log`. (M3)

Acceptance criteria:
- `./artifacts/t6-baselines.log` shows no failure. (M3)
- `cmp` reports each plugin script equal to its source script; output saved to `./artifacts/t6-cmp.log`.
- `git status --short plugins/` lists exactly those two files.
- `./artifacts/t6-acceptance.log` shows no failure, including the mirror test and the equality check that Task 2 left failing.
- `./artifacts/t6-lint.log` shows `make lint` passing, and `./artifacts/t6-sync.log` shows both sync commands passing; without that, Task 6 is not done (M4).
- The three plugin equality tests in `tests/cli/test_install_hooks.py` are not run by this task (a governed session cannot name that file in a shell command); `./artifacts/t6-cmp.log` records that the byte equality they check is shown by `cmp`, and that CI runs them.
- Every test that failed in `./artifacts/t1-red.log` passes in `./artifacts/t6-acceptance.log`.
- Start state: none, launch path unchanged: plugins/superclaude/hooks/scripts/launch-level-guard.sh:600
