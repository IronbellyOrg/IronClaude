---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-ownerDecisionC-20261130-204000
version: "1"
priority: Medium
created_date: "2026-11-30"
---

# Turn off Claude Code prompt suggestions for worker sessions (issue 942, owner option C)

Source: ./source.md
Goal: A worker agent started by the claim or by a coordinator in a worktree prepared by the worktree step of `sc-issue-protocol` finds `.claude/settings.local.json` already in that worktree with prompt suggestions switched off, so its input box no longer shows grey suggestion text, while person sessions, `~/.claude/settings.json` and the `ccsession-orca` wrapper stay untouched.

## Constraints

- Plan only until a person approves it: `/sc:implement` runs only after the coordinator relays the owner's approval of this plan's hash; nothing here is committed, pushed or posted, and no pull request is opened by the plan.
- Edit only the files a task names. Never edit `~/.claude/settings.json`, the installed `~/.claude/WORKER-CONTRACT.md` (the contract source is `src/superclaude/core/WORKER-CONTRACT.md`; `superclaude install` carries it to `~/.claude`) or `src/superclaude/skills/ccsession-tag/ccsession-orca`.
- The file written into a worktree is `.claude/settings.local.json`. `.gitignore` line 127 (`.claude/*`, with `!.claude/settings.json` on line 128) ignores it; `git check-ignore -v .claude/settings.local.json` printed that rule when this plan was written. It must never be staged. The only `.claude/` path that may ever be staged is `.claude/settings.json`; `make sync-dev` output under `.claude/` stays unstaged, and `make verify-sync` must pass before the end.
- Keep the contract rule "send nothing when unsure" for person sessions and for any worker that still shows text in its input box: no line of `src/superclaude/core/WORKER-CONTRACT.md` is removed or reworded by this plan, and the lines holding the input veto and the idle, empty prompt gates stay byte-identical.
- Overlap with issue 949 (open, plan approved; per the source it also edits `orca_worktree.py` in its Tasks 10 to 12, the `enforce` subcommand and Wave 8): the order is that this change goes after 949's pull request or lands in separate code that touches none of 949's lines. Here the new code is one new function placed next to `write_record`, one added call inside `finish()`, one new entry in `WARNING_ORDER`, and appended tests and docs; `cmd_launch`, `enforcement_preflight`, `read_settings` and `install_l2` are not touched. When this plan was written, `git log origin/integration..ironbelly/issue-949` was empty, so 949 had no commits to compare; 949's plan was not readable from this worktree, so the line ranges it will edit are UNVERIFIED. Whoever lands second rebases on `origin/integration` and re-runs both test files named in Tasks 5 and 6.
- Workers already running when this change ships (issues 468, 942, 949 and 950) keep Claude Code's prompt suggestions until they are restarted: the file is read when a session starts, and the writer does not touch a running session.
- Facts from the official documentation (read by the coordinator on 2026-11-30, quoted in `./source.md`): `promptSuggestionEnabled` is a settings key allowed in user, project, local and managed files; `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` set to `false` takes precedence over it, with off values `0`, `false`, `no`, `off` in any casing. NOT verified: whether one switch removes both the startup example and the next-prompt suggestion, the setting's default and complete allowed values, and whether a value in the settings `env` block is read before the suggestion feature starts. The plan writes the boolean `false` for the setting and the string `"false"` for the environment entry (settings `env` values are strings; this type choice is UNVERIFIED) and relies on the live check in Task 7 to settle both.
- Decisions recorded by the planner, for the approver to accept or change: a failed or refused settings write is a warning (`W-WORKER-SETTINGS-FAILED`) and never changes the worktree `status`, matching the rule that every worktree-step failure is a warning (`src/superclaude/skills/sc-issue-protocol/SKILL.md`, Wave 7); the contract gets one bullet that states the coverage limit and does not require a coordinator to prepare other worktrees, because no step exists that prepares a worktree without an issue number and claim folder; an existing invalid or unsafe settings file is never rewritten.
- Not in scope: the technical reference and design documents that restate the worktree warning codes (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 547, 1411 and 1621, and `docs/designs/sc-issue-claim-pipeline-flag.md` line 287) are not pinned by tests and are a follow-up; a new subcommand that prepares worktrees made by other paths is not built; the definition of "empty prompt" proposed by the earlier troubleshoot report for issue 942 is a separate change.
- The live check in Task 7 needs a disposable Claude Code session and `orca terminal read`, which the launch-level guard forbids an executor session from running; Task 7 therefore writes the procedure and a person or an authorized coordinator runs it.

## Phase 1: Writer and wiring in the worktree step

## Task 1: Add the worker settings writer to the worktree script

Start condition: from the worktree root run `git fetch origin` and `git diff HEAD origin/integration -- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`. If issue 949's pull request has merged and the diff is not empty, rebase on `origin/integration` before editing; if it has not merged, continue, because the code below is a separate function that edits none of the lines 949 is described as changing.

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, directly after `write_record` (defined at line 518 at HEAD aa48fb18e), add two module constants and one function. Reuse `atomic_write_text` (line 183), `first_symlink` (line 435) and `run` (line 132) as they are; add no new import beyond what the file already has.

- Constants: `SETTINGS_REL = (".claude", "settings.local.json")` and `SUGGESTION_ENV = "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"`.
- Function `prepare_worker_settings(wt: str) -> tuple[str, str]` returns `("written" | "unchanged" | "refused", reason)` and never raises.
- Refuse, writing nothing and returning the reason, when any of these holds: a component of the path below `wt` is a symlink (use `first_symlink(Path(wt), target)`); `git -C <wt> ls-files -- .claude/settings.local.json` fails or lists the path (the file is tracked or git cannot say); `.claude` exists and is not a directory; the existing file cannot be read or is not valid JSON; the parsed value is not an object; or the `env` entry exists and is not an object.
- Merge: start from the parsed object (or an empty one when the file is absent), set `promptSuggestionEnabled` to `false`, and set `env["CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"]` to the string `"false"`, creating `env` when missing. Every other key and every other `env` entry keeps its value and its position. These two keys are overwritten even when a person had set them differently, because the file is worker-only.
- Return `"unchanged"` without writing when the parsed file already holds both values exactly (`false` and `"false"`).
- Otherwise create `.claude` when missing (`mkdir(parents=True, exist_ok=True)`), then write `json.dumps(data, indent=2) + "\n"` with `atomic_write_text`, and return `"written"`. Any `OSError` from the mkdir or the write returns `"refused"` with the error text and leaves the old file as it was (the helper removes its temp file on failure).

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

- For a file such as `{"permissions": {"allow": ["Bash(ls)"]}, "env": {"FOO": "1"}}` the written result still holds `permissions` and `FOO` unchanged and adds the two keys; for an invalid or non-object file the bytes on disk are unchanged and the function returns `refused` with a reason that names the file.
- `atomic_write_text` (callers `cmd_prompt` line 805, `record_launch` line 1662, `write_record` line 518, `write_launch_result` line 244) and `read_settings` (caller `enforcement_preflight` line 998) are unchanged, so those callers behave as before; a file written by the new function parses with `read_settings` and carries no `disableAllHooks`, so `enforcement_preflight` (lines 1045-1055) adds no failure for it.

## Task 2: Call the writer from finish() and register its warning code

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, inside `finish()` (line 538), call the writer after the issue-folder copy block succeeds (after the `if errors:` return and the optional `out.note` for copied files, before the `try: write_record(...)` block). When it returns `refused`, call `out.note("W-WORKER-SETTINGS-FAILED", reason)`; never call `out.fail` and never change `out.status`. Add `"W-WORKER-SETTINGS-FAILED"` to `WARNING_ORDER` (line 230) directly after `"W-WORKTREE-COPY-FAILED"` and before `"W-ORIGIN-BASE-STALE"`; `Outcome.as_dict` (line 276) uses `WARNING_ORDER.index`, so an unlisted code would raise `ValueError`. In the module docstring paragraph that describes the `worktree` step (lines 23-40 at HEAD), add `git -C <wt> ls-files -- .claude/settings.local.json` to the sentence that lists the only commands the step runs (lines 28-32), and add one sentence after "a reused worktree gets no `terminal` call." saying the step also writes the worker-only settings file and that a refusal is the non-fatal warning `W-WORKER-SETTINGS-FAILED`. The docstring has no code list, so nothing else there changes.

Acceptance criteria:
- `finish()` has two callers, `cmd_worktree` (calls at lines 676 and 737) and its inner `reuse_record` (call at line 652), so the file is prepared for a created worktree, a reused worktree and a worktree reused from the record when `orca worktree list` fails.
- When the copy fails (`W-WORKTREE-COPY-FAILED`, status `failed`), no settings file is written, because `finish()` returns before the call.
- The JSON keys printed by the `worktree` step are unchanged (`status`, `path`, `branch`, `match_key`, `warning`, `detail`, `tracked_files`, `tracked_known`); on the happy path `warning` stays `null`, so `test_fo18_exact_commands_and_no_forbidden_flag` in `tests/skills/test_issue_orca_worktree.py` still passes unedited, and the list of Orca calls it asserts is unchanged (the writer calls only `git`, never `orca`).
- `cmd_launch` (line 1739), `enforcement_preflight` (line 998) and `read_settings` (line 957) have no diff in this task, and `git diff --name-only` for the whole change lists neither `src/superclaude/skills/ccsession-tag/ccsession-orca` nor any file outside the repository (the owner's `~/.claude/settings.json` is not edited).

## Phase 2: Documentation and contract

## Task 3: Document the settings write and the new warning code in the issue skill

Depends on: Task 2

Edit two skill files, both under `src/superclaude/skills/sc-issue-protocol/`:
- `SKILL.md`: in the "Wave 7, worktree" step (the numbered step beginning "Wave 7, worktree", around line 91) add one sentence saying the step also writes `.claude/settings.local.json` in the worktree with Claude Code prompt suggestions switched off, as a warning-only step; and add `W-WORKER-SETTINGS-FAILED` to the list of worktree warning codes in the "Error handling" row that begins "Worktree step fails or needs attention" (around line 161).
- `refs/claim.md`: in the Wave 7 section, after the paragraph that describes the copy and the first-tab close, add one paragraph that states what the file holds (the two keys), that an existing file is merged and never overwritten, that an invalid or unsafe existing file is left as it is and reported, that the file is untracked because `.claude/*` is gitignored, and that a worker already running keeps its suggestions until restarted; and add one table row `| `W-WORKER-SETTINGS-FAILED` | fix or remove the file named in the detail by hand, then restart that worker |` to the remedy table, between the `W-WORKTREE-COPY-FAILED` row and the `W-FIRST-TAB-LEFT` row.

Then run `make sync-dev` and `make verify-sync` from the worktree root so the development copies match; do not stage anything under `.claude/`.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -v` passes, including `test_every_worktree_warning_code_is_listed_with_a_remedy_line` (line 449), which requires every code in `WARNING_ORDER` to appear in backticks in the "Error handling" part of `SKILL.md` and as a `| `CODE` |` row in the Wave 7 table of `refs/claim.md`, and the Wave 7 assertions at lines 262-276; no existing assertion in that file is edited.
- `make verify-sync` exits 0, and `git status --short` lists no staged or tracked-change path under `.claude/` (the sync output there is gitignored and stays unstaged).
- No other text in either file changes: `git diff -U0` for the two files shows only the added sentence, the added paragraph, the added row and the added code in the list.

## Task 4: Add one coverage-limit bullet to the worker contract and pin it

Edit `src/superclaude/core/WORKER-CONTRACT.md`: add one bullet directly after the bullet that begins "Worktree, then worker." (line 316 at HEAD aa48fb18e), reading in substance: "Worker settings. The worktree step also writes a worker-only `.claude/settings.local.json` that sets Claude Code's prompt suggestions off, so the input box of the worker started there normally shows no grey suggestion. It covers only worktrees that step prepared; a worker started in any other worktree, a worker already running and a person's own session keep suggestions, and for them the rule is unchanged: when the input box holds text that the read cannot tell from a person's unsent draft, the coordinator types nothing." Use the installed-skill wording of the neighbouring bullet; name no `src/superclaude/...` path in this text, and do not write the substring `--worktree new-child` on the line.

Edit `tests/skills/test_worker_contract.py`: add one `RULE_PHRASES` entry (key without the `api-error-` prefix, for example `"worker-settings-coverage"`, value `(None, [fragments of the bullet])`) so the presence and removal tests that are parametrized over `RULE_PHRASES` cover it, and one test, in the style of the existing tests that call `_bullet(start)` (defined at line 3787; for example the test at line 4001), that the new bullet appears once and after the "Worktree, then worker" bullet.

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
- Overwrite of the owned keys: an existing `promptSuggestionEnabled: true` and `env` value `"true"` become `false` and `"false"`.
- Idempotent: a second run leaves the bytes, the inode and the modification time unchanged and reports no warning.
- Invalid JSON, a JSON array, and an `env` that is not an object: bytes unchanged, status stays `created` or `reused`, `warning` is `W-WORKER-SETTINGS-FAILED`, and `detail` names the file.
- A symlinked `.claude` directory and a symlinked `settings.local.json`: nothing is written through the link and the warning is reported.
- A tracked `.claude/settings.local.json` (add and commit it in the worktree first): not modified, warning reported.
- Atomic write: after a successful write no `settings.local.json.*.tmp` file remains in `.claude`; with `.claude` made read-only (skip the test when `os.geteuid() == 0`) the write is refused, the original bytes are intact and no temp file remains.
- Reuse paths: the file is also written for a reused worktree and for a worktree reused from `worktree.json` when `orca worktree list` fails.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py -v` passes in full: the 118 existing tests are unedited and green, and the new tests fail when the call added in Task 2 is removed from `finish()`.
- The existing happy-path assertions that `warning is None` (for example `test_fo18_exact_commands_and_no_forbidden_flag`) still hold, because the fixture repository does not track the file and the writer adds no warning when it succeeds.

## Task 6: Test that the file exists before the agent starts, and that it stays untracked

Depends on: Task 2

In `tests/skills/test_issue_orca_worktree.py`, after the tests of Task 5, add:
- A launch-order test: build the scene with `launch_scene` (line 1345; it makes a real worktree, its `worktree.json` record, the executable guard and the user `settings.json`), let `fake_orca.respond("worktree-list", ...)` list that worktree and run the `worktree` step with `run_wt` (the step then reuses it and writes the settings file), then call `run_launch` (line 1383) after giving the fake `agent-launch` response the extra `"effect"` of running `test -f <worktree>/.claude/settings.local.json` (the same `"effect"` mechanism `tab_scene` uses with its `copied` effect, documented at line 36 of the file), so the launch only succeeds when the file was already there; assert with `launch_calls` (line 1401) and `orca_calls` that the `worktree` step itself made no `agent launch` call.
- A warning-order test: in the script text, `W-WORKER-SETTINGS-FAILED` sits after `W-WORKTREE-COPY-FAILED` and before `W-ORIGIN-BASE-STALE` in `WARNING_ORDER`, and when a copy failure and a settings refusal happen together the printed `warning` is `W-WORKTREE-COPY-FAILED` with `also W-WORKER-SETTINGS-FAILED` in `detail`.
- A copy-failure test: when the copy fails, no `.claude/settings.local.json` exists in the worktree.
- An untracked-file test: run `git check-ignore -q -- .claude/settings.local.json` with the repository root as the working directory and assert exit status 0; skip the test when the directory is not a git checkout. This guards the rule at `.gitignore` line 127 against a later edit.
- A preflight-compatibility test: after the `worktree` step wrote the file, `enforcement_preflight` reports no problem naming `settings.local.json`, shown through the healthy launch of the first test above.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_protocol.py -v` passes in full.
- The launch-order test fails when the call added in Task 2 is moved after the launch or removed.
- No test in either file is edited except by appending, so the diff of the two test files shows added lines only.

## Phase 4: Live check procedure

## Task 7: Write the live-check procedure for a prepared session

Depends on: Task 2

Write `./artifacts/t7-live-check-procedure.md` in this package. It is for a person or an authorized coordinator, not for the executor, and it must state that. Contents, in plain bullets:
- Purpose and expected result: the capture `D1` in `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/D1-idle-empty.raw.json` shows a fresh, unprepared session reading `❯ Try "refactor ccsession"`; a prepared session is expected to read a bare `❯`, and a prepared session after a multi-step turn is expected to show no suggestion text after `❯`.
- Setup: pick a throwaway issue number with no GitHub issue and a scratch source folder holding one file; run `uv run --no-project python src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py worktree --repo IronbellyOrg/IronClaude --number <throwaway> --base origin/integration --source <scratch folder>` from the repository root, read the printed `path`, `status` and `warning` (expect no `W-WORKER-SETTINGS-FAILED`), and print `<path>/.claude/settings.local.json` (expect the two keys).
- Session: start one disposable agent in that worktree with `orca agent launch --agent claude --worktree path:<path> --surface terminal --prompt "Reply with the single word: ready" --json` (the form used at `orca_worktree.py` lines 1826-1829), wait until it is idle, and save `orca terminal read --terminal <handle> --screen --json` as raw JSON with the run, handle, Claude Code version, Orca version, command and a `date -u` timestamp.
- Second read after a multi-step turn: send the session a prompt that makes it run two shell commands and then answer, wait until it is idle, and save a second read the same way.
- Pass and fail rules: pass when both reads show a bare `❯` on the input row and no text after it; fail when text follows `❯`, and then record which of the two switches (the setting or the environment entry) was present and whether the startup example or the next-prompt suggestion appeared, which settles the open facts in the Constraints.
- Clean-up: remove the throwaway worktree with `orca worktree rm --worktree name:issue-<throwaway>`; nothing from the check is committed.
- A results section left empty for the person to fill in, with the three saved file names to be listed there.

Acceptance criteria:
- The artifact exists at `./artifacts/t7-live-check-procedure.md`, names only commands that appear in this plan, in `orca_worktree.py` lines 1826-1829, in `src/superclaude/core/WORKER-CONTRACT.md` or in the project `CLAUDE.md`, and says in its first lines that the launch-level guard forbids an executor session from running it.
- It states that workers 468, 942, 949 and 950 keep suggestions until they are restarted, and that an unprepared worktree is not covered.
- It contains no numbered line and no checkbox, so the plan gate and `/sc:implement` do not read it as tasks.
