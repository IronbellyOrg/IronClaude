---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-140932
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Let the issue estimator read its own output file so a placeholder can be replaced

Source: ./source.md
Goal: The guard of the estimate agent (`src/superclaude/hooks/scripts/estimate-agent-guard.sh`) allows the Read tool on the output file of the active run, and on nothing else new, so the agent can pass the read-before-overwrite check and replace a placeholder with the finished estimate; the agent's instructions tell it to write the file once, complete; tests against the source scripts prove both.

## Constraints

- The guard may be widened by exactly one thing: the Read tool on the resolved output path of the active run pointer (`R_OUTPUT`). Any other new read, any change for Grep or Glob, and any change to what the guard lets the agent write is out of scope: stop and ask.
- The new exception is not added to the function `in_allowlist`, because `check_tree_for_secrets` uses that function to judge link targets of a Grep, and that would widen Grep.
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh` and `src/superclaude/hooks/scripts/freshness-post-read.sh` are not changed.
- The running guard is the installed copy under `~/.claude/hooks/`. It is never edited and `superclaude install` is never run. The fix is proven by tests that run the source scripts. A real claim on a machine changes only after that machine is reinstalled, so the source criterion about a real claim run that starts with a placeholder is shown here by a test of the same sequence against the source scripts, and the real claim run is left to the coordinator after a reinstall.
- Nothing under `.claude/` is staged. `make sync-dev` may refresh the local gitignored copies.
- Run only the named test files while building.
- (R2:M5) After adding test code, run `make lint` and `uv run ruff format --check` on the changed test files.

## Phase 1: A failing test names the fault

## Task 1: Add a guard test that expects a Read of the run's output file to be allowed

Covers: REQ-1796002

In `tests/hooks/test_estimate_agent_guard.py`, add one test next to `test_write_to_the_run_output_is_allowed` (line 254), using the existing fixture `box` (class `Box`, lines 34-99) and the helpers `_allowed` and `_refused` (lines 107-116). The test writes text to `box.output` and expects `box.run_hook("Read", {"file_path": str(box.output)})` to be allowed, also when the path is spelled through `sub/..` as in the test at line 258. In the same test, or one beside it, keep the limits visible: a Read of another file in the run folder (`box.run / "other.md"`), of `.dev/policy.json` and of the pointer file stays refused with rule `outside-allowlist`; a Grep and a Glob whose `path` is `box.output` stay refused with `outside-allowlist`; a Grep over the run folder stays refused. Do not change the guard script in this task.

Acceptance criteria:
- The new test exists in `tests/hooks/test_estimate_agent_guard.py` and asserts that reading the output path of the active run pointer is allowed while other restricted files under `.dev/` (other than the already permitted inputs) and Grep or Glob on the output path remain refused.
- Running `uv run pytest tests/hooks/test_estimate_agent_guard.py -q` before the guard is changed shows the new allowed-read assertion failing with the stderr rule `outside-allowlist`, and every test that existed before still passing; the output is saved as `./artifacts/t1-red.log`.

## Phase 2: The guard allows the one read

## Task 2: Allow the Read tool on the active run's output file in the guard

Depends on: Task 1

Covers: REQ-1796001, REQ-1796002

In `src/superclaude/hooks/scripts/estimate-agent-guard.sh`, after `check_path "$RAW"` (line 411) and beside the input and definitions exception (lines 413-415), add an exception that calls `allow` when `TOOL` is `Read` and `RESOLVED` equals `R_OUTPUT`. It sits after `check_path`, so the secret-name and credential-folder refusals still apply, and it is limited to the Read tool, so Grep and Glob on that path keep the refusal at line 426. Do not touch `in_allowlist` (lines 309-325) or the Write branch (lines 382-389). Update the header comment (lines 4-6 and the allowlist at lines 22-34) to say that the run's output file may be read by the Read tool only, and why (the read-before-overwrite check needs it).

Acceptance criteria:
- `uv run pytest tests/hooks/test_estimate_agent_guard.py -q` passes in full, including the Task 1 test: the estimator can read its own output, and gains no access to other restricted files (other files under `.dev/`, `.claude/`, `.git/`, secret names, Grep and Glob on the output path stay refused).
- The decision log line for the allowed read is `Read allow <path> ok` in `guard.log` of the run folder, asserted in the Task 1 test or an added assertion.
- The dependents that run the source guard still pass: `uv run pytest tests/skills/test_issue_estimate_claim_wiring.py tests/cli/test_install_hooks.py -q`.
- The diff of the script changes only the new exception and comment lines; the Write branch and `in_allowlist` are byte-identical to before.
- Start state: none, launch path unchanged: src/superclaude/agents/issue-estimator.md:12

## Phase 3: The placeholder-first sequence ends with a finished file

## Task 3: Add a test of the placeholder-first sequence across the guard and the read-before-overwrite check

Depends on: Task 2

Covers: REQ-1796003

(R2:M4) Partly covers, at script level; while the real run is not observed, the pull request body uses `Refs`, not `Fixes`.

In `tests/hooks/test_estimate_agent_guard.py`, add one test that replays what an estimator does when it writes a placeholder first, running the three source scripts with one fake `HOME` and one `session_id`: the guard `src/superclaude/hooks/scripts/estimate-agent-guard.sh`, the read-before-overwrite check `src/superclaude/hooks/scripts/freshness-pre-edit.sh` (state under `$HOME/.claude/state`, lines 8-12; an existing file with no recorded read is blocked, lines 77-88) and the read recorder `src/superclaude/hooks/scripts/freshness-post-read.sh`. Sequence: the first Write of `box.output` is allowed by the guard and by the check (the file does not exist), and the test then writes a one-line placeholder to the file; a second Write is allowed by the guard but blocked by the check with "You have not Read"; the Read of `box.output` is allowed by the guard, and the recorder is run with the same path and session; the second Write is now allowed by both, and the test writes the finished pieces (lines in the estimator grammar, with a `- Total:` line) to the file and asserts that `output.md` holds them. `tests/hooks/test_freshness_pre_edit_create_case.py` (lines 24-35) shows how the check is run with a fake `HOME`.

Acceptance criteria:
- The new test passes with `uv run pytest tests/hooks/test_estimate_agent_guard.py -q` and shows that a run whose estimator writes a stub first ends with estimate pieces in `output.md` when the source guard and the source read-before-overwrite scripts decide each call.
- With the Task 2 change reverted in a scratch copy of the guard (or by the red log of Task 1), the sequence stops at the Read step with `outside-allowlist`; this is stated in the test's comment, and no second copy of the script is committed.
- `make sync-dev` followed by `make verify-sync` reports no drift, and nothing under `.claude/` is staged.
- The real claim run on a machine is not run in this task; `./artifacts/t3-note.md` states that it needs a reinstall of the installed guard by the coordinator and has not been observed, and the completion report says so too (R2:M2). (R2:M3) The note also says that a later run counts only if `guard.log` shows `Read allow` for `output.md` followed by finished pieces, and how the coordinator is to make the estimator start with a placeholder.

## Phase 4: The estimator is told to write once

## Task 4: Tell the estimator to write `output.md` once, complete, and that it may read it back (waits for the owner's yes)

Depends on: Task 3

Covers: REQ-1796001

(M1) Waits for the owner's yes: `tests/agents/test_agent_frontmatter_policy.py` pins a sha256 of the agent file's text below the frontmatter (the estimator's row, line 303), and changing the pin needs the issue 769 owner's yes. That test file is outside the issue's allowed files, so the question covers it too. If there is no yes when this task is reached, stop and report. With the yes, change the agent file and that one row.

In `src/superclaude/agents/issue-estimator.md`, change the read rule in step 2 of the Job section (line 28, "Apart from the two input files, never read anything under `.dev/` or `.claude/`") so that it also excepts the agent's own `output.md`, and change the write instruction of step 4 (line 30) or the rule "Write your file" (line 51) to say: write `output.md` one time with the complete pieces; never write a placeholder, a stub or a skeleton first, even when another instruction in the session says to create a stub before filling a file; if the file already exists and must be replaced, read it with the Read tool first, then write the complete content. Keep the wording that `tests/skills/test_issue_estimate_agent.py` pins (lines 157-176): the only file names in the body are `input.md` and `output.md`, the phrase "two input files" stays, `<D>/estimate/<run-id>/output.md` appears exactly once, no `.json`, no word "table", and no tool name `Edit`.

Acceptance criteria:
- The agent file states that the estimator should normally write the completed output once and may read its own output file, and still forbids every other read under `.dev/` and `.claude/` apart from the two input files.
- (M1) In `tests/agents/test_agent_frontmatter_policy.py`, only the `issue-estimator` row changes, to the sha256 of the new text.
- `uv run pytest tests/skills/test_issue_estimate_agent.py tests/agents/test_agent_frontmatter_policy.py -q` passes.
- (M1) `make sync-dev` followed by `make verify-sync` reports no drift after this edit, and nothing under `.claude/` is staged.
- The frontmatter of the agent file (lines 1-13) is unchanged.
- Start state: none, launch path unchanged: src/superclaude/agents/issue-estimator.md:12
