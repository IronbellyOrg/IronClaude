---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-ownerDecisionC-20261201-011127
version: "1"
priority: Medium
created_date: "2026-11-30"
---

# Turn off Claude Code prompt suggestions for worker sessions (issue 942, owner option C)

Source: ./source.md
Goal: A worker agent started by the claim or by a coordinator in a worktree prepared by the worktree step of `sc-issue-protocol` finds `.claude/settings.local.json` already in that worktree with prompt suggestions switched off, so its input box is intended to show no grey suggestion text, while person sessions, `~/.claude/settings.json` and the `ccsession-orca` wrapper stay untouched.

## Constraints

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

## Phase 1: Writer and wiring in the worktree step

## Task 1: Add the worker settings writer to the worktree script

Start condition: from the worktree root run `git fetch origin`, then `git log origin/integration..origin/ironbelly/issue-949 --oneline -- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`. If it prints nothing, continue. If it prints commits, read their hunks against the lines this task adds (one new function after `write_record`, plus the call, the code entry and the docstring lines of Task 2): continue only when none of those hunks touch those lines, otherwise rebase on `origin/integration` after 949 merges and say so to the coordinator. If the branch `origin/ironbelly/issue-949` does not exist, say so to the coordinator and continue only on the coordinator's word. Also run `git diff HEAD origin/integration -- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`; when issue 949's pull request has merged and that diff is not empty, rebase on `origin/integration` before editing.

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, directly after `write_record` (defined at line 518 at HEAD aa48fb18e), add two module constants and one function. Reuse `atomic_write_text` (line 183), `first_symlink` (line 435) and `run` (line 132) as they are; add no new import beyond what the file already has.

- Constants: `SETTINGS_REL = (".claude", "settings.local.json")` and `SUGGESTION_ENV = "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"`.
- Function `prepare_worker_settings(wt: str) -> tuple[str, str]` returns `("written" | "unchanged" | "refused", reason)` and never raises: the whole body, including the read, the parse, the path checks, the mkdir and the write, sits inside one handler for `OSError`, `ValueError` (which covers `UnicodeDecodeError` and `JSONDecodeError`) and `RecursionError`, which returns `"refused"` with the error text.
- Refuse, writing nothing and returning the reason, when any of these holds: a component of the path below `wt` is a symlink (use `first_symlink(Path(wt), target)`); `git -C <wt> ls-files -- .claude/settings.local.json` fails or lists the path (the file is tracked or git cannot say); `wt` is the main checkout, shown when `git -C <wt> rev-parse --absolute-git-dir` and `git -C <wt> rev-parse --git-common-dir` (the second resolved against `wt` when it is relative) name the same folder, because a hand-edited `worktree.json` could otherwise aim the writer at the owner's own checkout; `.claude` exists and is not a directory; the existing file cannot be read or decoded or is not valid JSON; the parsed value is not an object; or the `env` entry exists and is not an object.
- Merge: start from the parsed object (or an empty one when the file is absent), set `promptSuggestionEnabled` to `false`, and set `env["CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"]` to the string `"false"`, creating `env` when missing. Every other key and every other `env` entry keeps its value and its position. These two keys are overwritten even when a person had set them differently, because the file is worker-only.
- Return `"unchanged"` without writing when the parsed file already holds both values exactly: compare with `is False` for the setting and `== "false"` for the environment entry, so a stored `0` or `0.0` does not count as `false`.
- Otherwise create `.claude` when missing (`mkdir(parents=True, exist_ok=True)`), record the mode of an existing file (`stat.S_IMODE`), write `json.dumps(data, indent=2) + "\n"` with `atomic_write_text`, which gets one optional keyword argument `mode` (default 0o644, so every existing caller behaves as before) that sets the temp file's mode before `os.replace`; pass the existing file's recorded mode when the file existed, so a narrower file is never published at 0644. Return `"written"`. A failure of the mkdir or the write returns `"refused"` with the error text (the helper removes its temp file on failure).

Acceptance criteria:
- For an absent file the function writes exactly this text and returns `written`:

```json
{
  "promptSuggestionEnabled": false,
  "env": {
    "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION": "false"
  }
}
```

- For a file such as `{"permissions": {"allow": ["Bash(ls)"]}, "env": {"FOO": "1"}}` the written result still holds `permissions` and `FOO` unchanged and adds the two keys; for an invalid, non-UTF-8 or non-object file the bytes on disk are unchanged and the function returns `refused` with a reason that names the file; an existing file with mode 0600 still has mode 0600 after the write; a stored `promptSuggestionEnabled` of `0` is rewritten to `false`.
- `atomic_write_text` (callers `cmd_prompt` line 805, `record_launch` line 1662, `write_record` line 518, `write_launch_result` line 244) is unchanged except for the one optional `mode` argument, and `read_settings` (caller `enforcement_preflight` line 998) is unchanged, so those callers behave as before; a file written by the new function parses with `read_settings` and carries no `disableAllHooks`, so `enforcement_preflight` (lines 1045-1055) adds no failure for it.

## Task 2: Call the writer from finish() and register its warning code

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, inside `finish()` (line 538), call the writer at function level, directly above the `try: write_record(...)` block and outside the `if real(str(source)) != real(str(dest)):` block that holds the copy (that block starts at line 564 and also holds the "not copied as is" note), so a claim run inside the issue worktree itself, where source equals destination, still gets the file. The call comes after the `if errors:` return, so a failed copy never reaches it. When the writer returns `refused`, call `out.note("W-WORKER-SETTINGS-FAILED", reason)`; never call `out.fail` and never change `out.status`. Add `"W-WORKER-SETTINGS-FAILED"` to `WARNING_ORDER` (line 230) directly after `"W-WORKTREE-COPY-FAILED"` and before `"W-ORIGIN-BASE-STALE"`; `Outcome.as_dict` (line 276) uses `WARNING_ORDER.index`, so an unlisted code would raise `ValueError`. In the module docstring paragraph that describes the `worktree` step (lines 23-40 at HEAD), add `git -C <wt> ls-files -- .claude/settings.local.json` and `git -C <wt> rev-parse` to the sentence that lists the only commands the step runs (lines 28-32), and add one sentence after "a reused worktree gets no `terminal` call." saying the step also writes the worker-only settings file and that a refusal is the non-fatal warning `W-WORKER-SETTINGS-FAILED`. The docstring has no code list, so nothing else there changes.

The executor runs no checksum command and does not work around the launch-level guard: the coordinator, which is not guard-bound, takes the before reading of the two owner files before `/sc:implement` is sent and records it in `./artifacts/t2-external-checksums.md` with a `date -u` timestamp; the coordinator takes the after reading after the worker reports done and records it in the same file, outside the plan's checks (N1). Do not run `superclaude install` at any point of this plan; `make sync-dev` writes only inside the repository `.claude/` folder, not `~/.claude`.

Acceptance criteria:
- `finish()` has two callers, `cmd_worktree` (calls at lines 676 and 737) and its inner `reuse_record` (call at line 652), so the file is prepared for a created worktree, a reused worktree and a worktree reused from the record when `orca worktree list` fails.
- When the copy step fails with errors (`W-WORKTREE-COPY-FAILED`, status `failed`), no settings file is written, because `finish()` returns before the call; a failed `write_record` after a successful settings write is a different path and keeps its own behaviour.
- The JSON keys printed by the `worktree` step are unchanged (`status`, `path`, `branch`, `match_key`, `warning`, `detail`, `tracked_files`, `tracked_known`); on the happy path `warning` stays `null`, so `test_fo18_exact_commands_and_no_forbidden_flag` in `tests/skills/test_issue_orca_worktree.py` still passes unedited, and the list of Orca calls it asserts is unchanged (the writer calls only `git`, never `orca`).
- `cmd_launch` (line 1739), `enforcement_preflight` (line 998) and `read_settings` (line 957) have no diff in this task, `git diff --name-only` for the whole change lists neither `~/.claude/settings.json` nor `src/superclaude/skills/ccsession-tag/ccsession-orca`, and the before reading file `./artifacts/t2-external-checksums.md` exists; the executor checks only these two points, and the after reading and its comparison are the coordinator's, outside the plan's checks (N1).

## Phase 2: Documentation and contract

## Task 3: Document the settings write and the new warning code in the issue skill

Depends on: Task 2

Edit two skill files, both under `src/superclaude/skills/sc-issue-protocol/`:
- `SKILL.md`: in the "Wave 7, worktree" step (the numbered step beginning "Wave 7, worktree", around line 91) add one sentence saying the step also writes `.claude/settings.local.json` in the worktree with Claude Code prompt suggestions switched off, as a warning-only step; and add `W-WORKER-SETTINGS-FAILED` to the list of worktree warning codes in the "Error handling" row that begins "Worktree step fails or needs attention" (around line 161).
- `refs/claim.md`: in the Wave 7 section, add one paragraph directly after the remedy table (the line `Remedy lines of the worktree warning codes (printed in the final output below):` at line 109 ends with a colon that introduces that table, so the new paragraph must not be placed between that line and the table at line 111). The paragraph states what the file holds (the two keys), that an existing file is merged and never overwritten, that an invalid or unsafe existing file is left as it is and reported, that the file is untracked because `.claude/*` is gitignored, and that a worker already running keeps its suggestions until restarted. Also add one table row `| `W-WORKER-SETTINGS-FAILED` | fix or remove the file named in the detail by hand, then restart that worker |` to the remedy table, between the `W-WORKTREE-COPY-FAILED` row and the `W-FIRST-TAB-LEFT` row.

Then run `make sync-dev` and `make verify-sync` from the worktree root so the development copies match; do not stage anything under `.claude/`.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -v` passes, including `test_every_worktree_warning_code_is_listed_with_a_remedy_line` (line 449), which requires every code in `WARNING_ORDER` to appear in backticks in the "Error handling" part of `SKILL.md` and as a `| `CODE` |` row in the Wave 7 table of `refs/claim.md`, and the Wave 7 assertions at lines 262-276; no existing assertion in that file is edited.
- `make verify-sync` exits 0, and `git status --short` lists no staged or tracked-change path under `.claude/` (the sync output there is gitignored and stays unstaged).
- No other text in either file changes: `git diff -U0` for the two files shows only the added sentence, the added paragraph, the added row and the added code in the list, and the line ending in a colon at `claim.md` line 109 is still followed directly by the table.

## Task 4: Add one coverage-limit bullet to the worker contract and pin it

Depends on: Task 2

Edit `src/superclaude/core/WORKER-CONTRACT.md`: add one bullet directly after the bullet that begins "Worktree, then worker." (line 316 at HEAD aa48fb18e), reading in substance: "Worker settings. For a claimed issue, the worktree step also writes a worker-only `.claude/settings.local.json` that is intended to switch Claude Code's prompt suggestions off in the worker started there; a live check has not yet confirmed the effect. It covers only worktrees that step prepared: a worker started in any other worktree, a worker already running and a person's own session are not covered. The input veto and the idle, empty prompt gates above apply unchanged: text after the prompt mark is never an empty prompt." Use the installed-skill wording of the neighbouring bullet; name no `src/superclaude/...` path in this text, do not put the script file name in backticks (a backticked script name makes the contract test ask for the child-setup phrases on that line), and do not write the substring `--worktree new-child` on the line.

Edit `tests/skills/test_worker_contract.py`: add one `RULE_PHRASES` entry (key without the `api-error-` prefix, for example `"worker-settings-coverage"`, value `(None, [fragments of the bullet])`) so the presence and removal tests that are parametrized over `RULE_PHRASES` cover it, and one test, in the style of the existing tests that call `_bullet(start)` (defined at line 3787; for example the test at line 4001), that the new bullet appears once, after the "Worktree, then worker" bullet, contains "empty prompt" and does not contain the word "normally".

Acceptance criteria:
- `git diff -U0 -- src/superclaude/core/WORKER-CONTRACT.md` shows exactly one added line and no removed line, so the input veto (line 141), the S3 and S11 gates (lines 124 and 132), the idle-prompt continuation lines (lines 321-324) and every line pinned by the tests at lines 241, 370, 531 and 3916 and 4007 keep their text.
- `uv run pytest tests/skills/test_worker_contract.py -v` passes in full, including the test that every line holding `--worktree new-child` also holds `--setup skip` (lines 920-932).
- `make sync-dev` and `make verify-sync` still exit 0 if the first needs a re-run after this edit.

## Phase 3: Tests for the writer and the worktree step

## Task 5: Test the writer through the worktree step

Depends on: Task 2

In `tests/skills/test_issue_orca_worktree.py`, append a section headed "worker settings (issue 942)" at the end of the file. Drive the script the way the existing tests do (subprocess `run_wt(...)` with `fake_orca`, `git_repo`, `issue_dir`, the `created_scene`, `add_worktree`, `listing`, `row` and `main_row` helpers); do not import the script. Each test below is one function whose name starts with `test_ws`.

- New file: a created worktree has `.claude/settings.local.json` with exactly the text shown in Task 1, even when the worktree has no `.claude` directory (the fixture repository tracks only `README.md`).
- Merge: an existing file with other keys, nested `env` entries and a particular key order keeps all of them and gets the two keys; the other keys keep their relative order.
- Overwrite of the owned keys: an existing `promptSuggestionEnabled: true` and `env` value `"true"` become `false` and `"false"`; an existing `promptSuggestionEnabled: 0` also becomes `false`.
- Idempotent: a second run leaves the bytes, the inode and the modification time unchanged and reports no warning.
- Mode kept: an existing file at mode 0600 is still 0600 after the write, and is never published at 0644: in one test that may import the script's helper, `os.replace` is patched to record the temp file's mode and raise, which shows 0600 and leaves the old file intact.
- Refusals: invalid JSON, a non-UTF-8 file (for example the bytes `\xff\xfe`), a JSON array, an `env` that is not an object, and a `.claude` that is a regular file: bytes unchanged, status stays `created` or `reused`, `warning` is `W-WORKER-SETTINGS-FAILED`, and `detail` names the file.
- A symlinked `.claude` directory and a symlinked `settings.local.json`: nothing is written through the link and the warning is reported.
- A tracked `.claude/settings.local.json` (add and commit it in the worktree first): not modified, warning reported.
- Main checkout: a `worktree.json` record that points at the main checkout, with `orca worktree list` failing so the record is reused, leaves no settings file in the main checkout and reports the warning.
- Atomic write: after a successful write no `settings.local.json.*.tmp` file remains in `.claude`; a rewrite that changes the content gives the file a new inode (a copy over the old file would keep the inode, so this tells a rename from a copy); with `.claude` made read-only (skip the test when `os.geteuid() == 0`, and restore the directory mode in a `finally` so the pytest temporary folder can be cleaned) the write is refused, the original bytes are intact and no temp file remains.
- Reuse paths: the file is also written for a reused worktree, for a worktree reused from `worktree.json` when `orca worktree list` fails, and when the issue-folder source equals the destination (a claim run inside the issue worktree).

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py -v` passes in full: the 118 existing tests are unedited and green, and the new tests fail when the call added in Task 2 is removed from `finish()`.
- The existing happy-path assertions that `warning is None` (for example `test_fo18_exact_commands_and_no_forbidden_flag`) still hold, because the fixture repository does not track the file and the writer adds no warning when it succeeds.

## Task 6: Test that the file exists before the agent starts, that it stays untracked, and that nothing else broke

Depends on: Task 2

In `tests/skills/test_issue_orca_worktree.py`, after the tests of Task 5, add:
- A launch-order test: build the scene with `launch_scene` (line 1345; it makes a real worktree, its `worktree.json` record, the executable guard and the user `settings.json`), let `fake_orca.respond("worktree-list", ...)` list that worktree and run the `worktree` step with `run_wt` (the step then reuses it and writes the settings file), then call `run_launch` (line 1383) after giving the fake `agent-launch` response the extra `"effect"` of running `test -f <worktree>/.claude/settings.local.json` (the same `"effect"` mechanism `tab_scene` uses with its `copied` effect, documented at line 36 of the file), so the launch only succeeds when the file was already there; assert that the launch result is a success and, with `launch_calls` (line 1401) and `orca_calls`, that the `worktree` step itself made no `agent launch` call.
- A warning-order test: in the script text, `W-WORKER-SETTINGS-FAILED` sits after `W-WORKTREE-COPY-FAILED` and before `W-ORIGIN-BASE-STALE` in `WARNING_ORDER`.
- A both-warnings test: a copy that ends with the "not copied as is" note (a tracked file under the issue folder in the worktree whose content differs from the source copy; that note path does not return before the writer) together with a refused settings file (invalid JSON) prints `warning` as `W-WORKTREE-COPY-FAILED` (the earlier code in `WARNING_ORDER`, with status unchanged because that note does not fail the step) and has `also W-WORKER-SETTINGS-FAILED:` followed by the reason in `detail`, the format `Outcome.as_dict` (line 276) uses for a second code.
- A copy-failure test: when the copy fails with errors, no `.claude/settings.local.json` exists in the worktree.
- An untracked-file test: run `git check-ignore -q -- .claude/settings.local.json` with the repository root as the working directory and assert exit status 0; skip the test when the directory is not a git checkout. This guards the rule at `.gitignore` line 127 against a later edit.
- A preflight-compatibility test: after the `worktree` step wrote the file, `enforcement_preflight` reports no problem naming `settings.local.json`, shown through the healthy launch of the first test above.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py -v` passes in full.
- The consumer tests that load the changed script or the changed documents are run once and their results recorded in `./artifacts/t6-consumer-test-results.md`: `uv run pytest tests/skills/test_issue_l2_install.py tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_guard_worker.py tests/commands/test_issue_command.py tests/issue_pipeline/test_brief.py tests/skills/test_issue_worker_agents.py tests/skills/test_issue_t1_fallback.py tests/issue_watch/test_marker_contract.py -v`. A failure that also occurs on `origin/integration` without this change is noted there and not fixed by this plan; a failure that appears only with this change is fixed before the end.
- The launch-order test fails when the call added in Task 2 is moved after the launch or removed.
- No test in the two files of Tasks 5 and 6 is edited except by appending, so the diff of those files shows added lines only.

## Phase 4: Live check procedure

## Task 7: Write the live-check procedure for a prepared session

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
