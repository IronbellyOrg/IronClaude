# Live check: worker sessions started in a prepared worktree show no grey suggestion

For a person or an authorized coordinator only. The launch-level guard forbids an executor session from running any step of this procedure, and the executor of the plan did not run it. Nothing below has been run: the results section is empty.

## Purpose and expected result

- The capture `D1` at `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/D1-idle-empty.raw.json` shows a fresh, unprepared session reading `❯ Try "refactor ccsession"`.
- A prepared session (one whose worktree holds the worker settings file) is expected to read a bare `❯` at startup, before any prompt, and, after a multi-step turn, to show no suggestion text after `❯`.
- The capture `D2` shows that an unprepared session also reads a bare `❯` after one finished turn. A read taken after a turn therefore cannot show that the startup text is gone, and a bare read after a turn proves nothing unless an unprepared control session, given the same turn, shows text.
- Not covered: workers 468, 942, 949 and 950 keep their suggestions until they are restarted, and a worker started in a worktree that the worktree step did not prepare is not covered either.

## Setup

- Pick a throwaway issue number with no GitHub issue, and a scratch source folder holding one file.
- From the repository root run `uv run --no-project python src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py worktree --repo IronbellyOrg/IronClaude --number <throwaway> --base origin/integration --source <scratch folder>`.
- Read the printed `path`, `status` and `warning`. Expect no `W-WORKER-SETTINGS-FAILED`.
- Print `<path>/.claude/settings.local.json`. Expect the two keys: `promptSuggestionEnabled` set to `false` and `env.CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` set to `"false"`.
- Make a second throwaway worktree the same way (another throwaway number) and delete its `.claude/settings.local.json`. That worktree is the unprepared control.

## First read, before any prompt

- Start one disposable agent in the prepared worktree with `orca agent launch --agent claude --worktree path:<path> --surface terminal --json` and no `--prompt`.
- Save `orca terminal read --terminal <handle> --screen --json` as raw JSON at once, before anything is typed. Record with it the run, the handle, the Claude Code version, the Orca version, the command and a `date -u` timestamp.
- Whether Orca accepts a launch without `--prompt` is UNVERIFIED: the launch form used by the script at `orca_worktree.py` lines 1826-1829 always passes one.
- Fallback when Orca refuses: record its message, then start the session the way a person starts Claude Code by hand in that worktree and read the screen before typing anything.
- Never use a launch that sends a prompt for this first read. A read taken after a finished turn cannot show the startup text.
- If the screen shows the ccsession name question instead of the input row, answer it as a person would (Enter keeps the session untagged), wait until the `❯` input row is drawn and nothing is running, and then take the read.

## Control read

- Repeat the first read in the unprepared control worktree, with the same wait rule.
- The check is only meaningful when the control shows the startup suggestion text, as in D1. When it does not, record that the startup text did not appear in this run, and the result for the prepared session proves nothing.

## Second read after a multi-step turn

- Send the prepared session a prompt that makes it run two shell commands and then answer. Wait a fixed time, until the input row is drawn and nothing is running, and save a second read the same way.
- Give the control session the same prompt and read it at the same point, with the same wait.

## Pass and fail rules

- Pass only when all of these hold: the first read of the prepared session shows a bare `❯` on the input row and no text after it; the control's first read showed text; the second read of the prepared session shows a bare `❯` and no text after it; and the control's second read shows text after the prompt mark.
- When the control's second read also shows no text, record "next-prompt suggestion not exercised". That is not a pass for the second read.
- Fail when text follows `❯` in a read of the prepared session. Then record which of the two switches (the setting or the environment entry) was present, and whether the startup example or the next-prompt suggestion appeared. That settles the open facts in the plan Constraints.

## Clean-up

- Remove the throwaway worktrees with `orca worktree rm --worktree name:issue-<throwaway>`.
- Nothing from this check is committed, pushed or posted.

## Results (to be filled in by the person who runs the check)

- Date, run and versions:
- Saved file names (prepared first read, control first read, prepared second read, control second read):
- Outcome of each read:
- Pass, fail or "next-prompt suggestion not exercised":
- Which switch mattered, and which kind of grey text appeared:
