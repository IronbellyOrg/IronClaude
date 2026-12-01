8937e8e541ce52517ae9d56be2f5031d9eebc3b7
Review one task for spec compliance.

Task brief: ## Task 7: Write the live-check procedure for a prepared session

Depends on: Task 2

Write `./artifacts/t7-live-check-procedure.md` in this package. It is for a person or an authorized coordinator, not for the executor, and it must state that. Contents, in plain bullets:
- Purpose and expected result: the capture `D1` in `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/D1-idle-empty.raw.json` shows a fresh, unprepared session reading `❯ Try "refactor ccsession"`; a prepared session is expected to read a bare `❯` at startup, before any prompt, and after a multi-step turn is expected to show no suggestion text after `❯`.
- Setup: pick a throwaway issue number with no GitHub issue and a scratch source folder holding one file; run `uv run --no-project python src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py worktree --repo IronbellyOrg/IronClaude --number <throwaway> --base origin/integration --source <scratch folder>` from the repository root, read the printed `path`, `status` and `warning` (expect no `W-WORKER-SETTINGS-FAILED`), and print `<path>/.claude/settings.local.json` (expect the two keys). Make a second throwaway worktree the same way and delete its `.claude/settings.local.json`, so it is the unprepared control.
- First read, before any prompt: start one disposable agent in the prepared worktree with `orca agent launch --agent claude --worktree path:<path> --surface terminal --json` and no `--prompt`, and save `orca terminal read --terminal <handle> --screen --json` as raw JSON at once, before anything is typed, with the run, handle, Claude Code version, Orca version, command and a `date -u` timestamp. Whether Orca accepts a launch without `--prompt` is UNVERIFIED (the form at `orca_worktree.py` lines 1826-1829 always passes one). If Orca refuses, record its message, then start the session the way a person starts Claude Code by hand in that worktree and read the screen before typing anything; do not use a launch that sends a prompt for this first read, because a read taken after a finished turn cannot show the startup text (capture D2 shows an unprepared session also reads a bare `❯` after one turn).
- Control read: repeat the first read in the unprepared control worktree. The check is only meaningful when the control shows the startup suggestion text as in D1; when it does not, record that the startup text did not appear in this run and the result for the prepared session proves nothing.
- Second read after a multi-step turn: send the prepared session a prompt that makes it run two shell commands and then answer, wait until it is idle, and save a second read the same way.
- Pass and fail rules: pass when the first read (prepared) and the second read show a bare `❯` on the input row and no text after it, and the control read showed text; the second read counts as a pass only when the control's second read shows text after the prompt mark, where the control gets the same multi-step turn and is read at the same point, after a fixed wait until the input row is drawn and nothing is running; when the control's second read also shows none, record "next-prompt suggestion not exercised", which is not a pass; fail when text follows `❯` in a prepared read, and then record which of the two switches (the setting or the environment entry) was present and whether the startup example or the next-prompt suggestion appeared, which settles the open facts in the Constraints.
- Clean-up: remove the throwaway worktrees with `orca worktree rm --worktree name:issue-<throwaway>`; nothing from the check is committed, pushed or posted.
- A results section left empty for the person to fill in, with the saved file names to be listed there.

Acceptance criteria:
- The artifact exists at `./artifacts/t7-live-check-procedure.md`, names only commands that appear in this plan, in `orca_worktree.py` lines 1826-1829, in `src/superclaude/core/WORKER-CONTRACT.md` or in the project `CLAUDE.md`, and says in its first lines that the launch-level guard forbids an executor session from running it.
- It requires the first screen read of the prepared session before any prompt is sent, a control read of an unprepared session, and a second read after the multi-step turn (the control gets the same turn and is read at the same point; a control second read with no text is recorded as "next-prompt suggestion not exercised" and is not a pass), with a pass and fail rule for each, and it says the launch-without-prompt form is UNVERIFIED and names the fallback.
- It states that workers 468, 942, 949 and 950 keep suggestions until they are restarted, and that an unprepared worktree is not covered.
- `./artifacts/t2-external-checksums.md` exists (Task 2); the executor checks only that, and runs no checksum command. The after reading and the comparison are the coordinator's, taken after the worker reports done, outside the plan's checks (N1).
- It contains no numbered line and no checkbox, so the plan gate and `/sc:implement` do not read it as tasks.
Global constraints: 
- Plan only until a person approves it: `/sc:implement` runs only after the coordinator relays the owner's approval of this plan's hash; nothing here is committed, pushed or posted, and no pull request is opened by the plan.
- Edit only the files a task names. Never edit `~/.claude/settings.json`, the installed `~/.claude/WORKER-CONTRACT.md` (the contract source is `src/superclaude/core/WORKER-CONTRACT.md`; `superclaude install` carries it to `~/.claude`) or `src/superclaude/skills/ccsession-tag/ccsession-orca`. Task 2 proves this with a checksum taken before and after the change.
- The file written into a worktree is `.claude/settings.local.json`. `.gitignore` line 127 (`.claude/*`, with `!.claude/settings.json` on line 128) ignores it; the planner confirmed that rule with `git check-ignore` when the plan was written, and the executor does not re-run it (Task 6 pins it inside pytest). It must never be staged. The only `.claude/` path that may ever be staged is `.claude/settings.json`; `make sync-dev` output under `.claude/` stays unstaged, and `make verify-sync` must pass before the end.
- Decision for the approver (consumer unknown): the "stays untracked" guarantee rests on this repository's `.gitignore` rule above, and the worktree step is written for the origin repository of a claim, which is this repository. In another repository without that rule the file would be untracked but not ignored; this plan does not add an ignore check to the writer, because every existing happy-path test builds a fixture repository without that rule and would then print a warning. Task 6 pins the rule in this repository instead.
- Keep the contract rule "send nothing when unsure" for person sessions and for any worker that still shows text in its input box: no line of `src/superclaude/core/WORKER-CONTRACT.md` is removed or reworded by this plan, and the lines holding the input veto and the idle, empty prompt gates stay byte-identical.
- Overlap with issue 949 (open, plan approved; per the source it also edits `orca_worktree.py` in its Tasks 10 to 12, the `enforce` subcommand and Wave 8): the order is that this change goes after 949's pull request or lands in separate code that touches none of 949's lines. Here the new code is one new function placed next to `write_record`, one added call inside `finish()`, one new entry in `WARNING_ORDER`, and appended tests and docs; `cmd_launch`, `enforcement_preflight`, `read_settings` and `install_l2` are not touched. When the first version of this plan was written, `git log origin/integration..ironbelly/issue-949` was empty and 949's plan was not readable from this worktree, so the line ranges 949 will edit are UNVERIFIED; Task 1's start condition therefore asks for evidence from 949's branch before any edit. Whoever lands second rebases on `origin/integration` and re-runs the test files named in Tasks 5 and 6.
- Workers already running when this change ships (issues 468, 942, 949 and 950) keep Claude Code's prompt suggestions until they are restarted: the file is read when a session starts, and the writer does not touch a running session. A worker started in a worktree that the worktree step did not prepare is not covered either.
- Facts from the official documentation (read by the coordinator on 2026-11-30, quoted in `./source.md`): `promptSuggestionEnabled` is a settings key allowed in user, project, local and managed files; `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` set to `false` takes precedence over it, with off values `0`, `false`, `no`, `off` in any casing. NOT verified: whether one switch removes both the startup example and the next-prompt suggestion, the setting's default and complete allowed values, and whether a value in the settings `env` block is read before the suggestion feature starts. The plan writes the boolean `false` for the setting and the string `"false"` for the environment entry (settings `env` values are strings; this type choice is UNVERIFIED), and no document written by this plan states the result as established: the contract bullet says the file is intended to switch suggestions off, until the live check in Task 7 has been run.
- Decisions recorded by the planner, for the approver to accept or change: a failed or refused settings write is a warning (`W-WORKER-SETTINGS-FAILED`) and never changes the worktree `status`, matching the rule that every worktree-step failure is a warning (`src/superclaude/skills/sc-issue-protocol/SKILL.md`, Wave 7); the contract gets one bullet that states the coverage limit and does not require a coordinator to prepare other worktrees, because no step exists that prepares a worktree without an issue number and claim folder; an existing invalid or unsafe settings file is never rewritten.
- Not in scope: the technical reference and design documents that restate the worktree warning codes (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 547, 1411 and 1621, and `docs/designs/sc-issue-claim-pipeline-flag.md` line 287) are not pinned by tests and are a follow-up; a new subcommand that prepares worktrees made by other paths is not built; the definition of "empty prompt" proposed by the earlier troubleshoot report for issue 942 is a separate change.
- The live check in Task 7 needs a disposable Claude Code session and `orca terminal read`, which the launch-level guard forbids an executor session from running; Task 7 therefore writes the procedure and a person or an authorized coordinator runs it. Whether `orca agent launch` accepts a launch without `--prompt` is UNVERIFIED; Task 7 names the fallback.
Start sha: 8937e8e541ce52517ae9d56be2f5031d9eebc3b7
Diff against the start snapshot: 

--- new file .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261201-011127/artifacts/t7-live-check-procedure.md ---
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

Codegraph context
index_state: fresh
checked_at: 2026-12-01T01:28:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-942
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-942
call codegraph only when index_state: fresh, never to widen scope
Orchestrator evidence (not part of the diff, which is empty for tracked files): the delivery file is the new untracked file .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261201-011127/artifacts/t7-live-check-procedure.md, whose full contents appear above; a grep for numbered or checkbox lines in it found none; ./artifacts/t2-external-checksums.md exists on disk (supplied by the coordinator, the executor created and ran no checksum). Read the artifact at /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261201-011127/artifacts/t7-live-check-procedure.md if needed.
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review):
Saved-probe re-check hit locations (may be empty):

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
