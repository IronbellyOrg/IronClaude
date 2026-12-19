---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-fixIssue1446AGov-20261218-034308
version: "1"
priority: Medium
created_date: "2026-12-18"
---

# Give governed workers one documented worker_done call that the launch-level guard accepts

Source: ./source.md
Goal: A governed worker reads one complete single-line `orca orchestration send --type worker_done` call in its brief and in its launch prompt, copies it with its own ids and plain words, and the launch-level guard accepts it; the guard and the Stop hook script stay as strong as they are today.

## Constraints

- Diagnosis done while planning (probe of the shipped guard through the harness of `tests/hooks/test_launch_level_guard_worker.py`, a worker bound at level worktree): the call the Orca preamble shows (`--from`, `--type worker_done`, `--subject`, `--body`, `--task-id`, `--dispatch-id`, `--outcome`, `--report-path`) is accepted when its subject and body are plain words. It is refused when a double-quoted body holds a backtick or a dollar sign, when the body has a line break, when the whole command is over 8192 bytes, when the body names git with commit and push, and when the body names `issue-pipeline complete`. Neither the brief (`Report:` line) nor the launch prompt shows a working call, so the fix is documentation plus tests; the result-file-only alternative is not needed and the Stop hook script is left unchanged.
- Allowed files only: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `tests/issue_pipeline/test_brief.py`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/hooks/test_worker_stop_guard.py`, and the launch-prompt tests `tests/skills/test_launch_prompt_handoff.py` and `tests/skills/test_issue_protocol.py`. If a change would need any other file, or would break a test that pins existing wording, stop and ask first.
- `src/superclaude/hooks/scripts/launch-level-guard.sh` and `src/superclaude/hooks/scripts/worker-stop-guard.sh` are not edited. The guard keeps refusing every other address, another Run, another Orca server, expansion, multiline, pipeline, chaining, redirection, over-length and over-count calls.
- The documented call is one inline code span that starts with `orca orchestration send --from` and uses these placeholders: `<handle>`, `<task_id>`, `<dispatch_id>`, `"<subject>"` and `"<body>"`; the report path is `.dev/issues/{N}/result.md` in the brief template and `.dev/issues/<N>/result.md` in the launch prompt template. The brief must not contain the tokens `git commit`, `git push`, `/sc:implement`, `/task` or `/sc:pr-submit` (a test pins this).
- Edit under `src/superclaude/`, then run `make sync-dev`; the synced copies are generated output and are not edited or staged by hand.

## Phase 1: Pin what the guard must keep refusing

## Task 1: Add tests that pin the worker_done shapes the guard accepts and refuses

Covers: REQ-1446004

In `tests/hooks/test_launch_level_guard_worker.py`, next to `test_a_bound_worker_cannot_address_another_worker_or_a_group`, add a constant `WORKER_DONE` holding the full call with sample ids (`--from term_1d62`, `--task-id task_b5dfd99e2619`, `--dispatch-id ctx_edef53ea30df`, `--outcome succeeded`, `--report-path .dev/issues/9/result.md`, subject and body in plain words), and parametrized tests that use the existing helpers `_bind_worker`, `_run`, `_bash`, `_allowed` and `_assert_decision`. Cover: the plain call is allowed; the call with a backtick in the double-quoted body, with a dollar sign in it, with a line break in it, and with a body that pushes the command over 8192 bytes is refused with the reason the guard gives today (read it by running the guard, as the neighbouring tests do); the call with `--to run:run_93bf` is refused; a body that names git together with commit and push, and a body that names `issue-pipeline complete`, are refused with the reasons the guard gives today. Run the new tests against the unchanged guard; they pass.

Acceptance criteria:
- The new tests in `tests/hooks/test_launch_level_guard_worker.py` pass with `src/superclaude/hooks/scripts/launch-level-guard.sh` unchanged, and each refusal case asserts the guard's own reason code so a weakened guard fails the test.
- Existing allow and refuse cases of that file (the heartbeat, ask, `--to`, `--run`, expansion, multiline, pipe, chaining and length cases) are untouched and still pass.
- `git diff --stat -- src/superclaude/hooks/scripts/launch-level-guard.sh` prints nothing.

## Phase 2: Fail first on the missing documentation

## Task 2: Add the regression test that reads the documented call from the brief and sends it through the guard

Depends on: Task 1

Covers: REQ-1446001, REQ-1446003

In `tests/hooks/test_launch_level_guard_worker.py` add a test, parametrized over the levels worktree, full and full-submit (bind with `_bind` and `LEVEL_FILES` from `tests/hooks/test_launch_level_guard.py`), that builds a governed brief with `brief.build(9, "plan", None, NONCE, level)` (the `NONCE` constant of that file), finds exactly one inline code span that starts with `orca orchestration send --from` on the line that starts with `Report:`, replaces each placeholder (`<handle>`, `<task_id>`, `<dispatch_id>`, `<subject>`, `<body>`) with a sample id or plain words, and asserts the guard allows the result. The test also asserts the span is one line, names `--type worker_done`, `--task-id`, `--dispatch-id` and `--report-path .dev/issues/9/result.md`, and holds none of `--to`, `--run`, `--environment` or `--pairing-code`. Run it before Task 3: it must fail because the brief shows no such span yet.

Acceptance criteria:
- Run against the current `worker-brief.txt`, the new test fails with a message that says the brief holds no documented completion call (not with an unrelated error); that failing output is kept in `./artifacts/t2-fail.log`.
- The test names the task and dispatch identifiers and the result path `.dev/issues/9/result.md` as required parts of the call, so a later edit that drops one fails it.

## Phase 3: Document the call where workers read it

## Task 3: Put the complete completion call into the brief template and update the brief tests

Depends on: Task 2

Covers: REQ-1446001, REQ-1446002, REQ-1446003

In `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, replace the single `Report:` line of the `[launch]` section (it stays the last line of a governed brief, after the `Launch prompt:` line) with one line that says: when the result step is done, send one completion call as a single Bash line, shows the call as one inline code span `orca orchestration send --from <handle> --type worker_done --subject "<subject>" --body "<body>" --task-id <task_id> --dispatch-id <dispatch_id> --outcome succeeded --report-path .dev/issues/{N}/result.md`, and then states the plain rules: take the handle, task id and dispatch id from the preamble; write subject and body as plain words (the body three short sentences) with no backtick, dollar sign, backslash, double quote or line break and none of the words orca, tmux, screen, ccsession, install_hooks, git, gh or issue-pipeline spelled out as names of tools or commands, and never write the five tokens git commit, git push, /sc:implement, /task or /sc:pr-submit (B1); use `--outcome failed` when the result outcome is failed or blocked; add no `--to`, `--run`, `--environment` or `--pairing-code`, no pipe, chain, redirection or expansion; keep the line under 8000 bytes; the full report stays in `.dev/issues/{N}/result.md`. Update `tests/issue_pipeline/test_brief.py`: keep the head text pin and the line-sequence pin (`Launch prompt:` then `Report:` last), and add a test that every governed level and stage carries exactly one such span on the `Report:` line.

Acceptance criteria:
- `uv run pytest tests/issue_pipeline/test_brief.py tests/hooks/test_launch_level_guard_worker.py -q` passes, including the Task 2 test that failed before and the existing test that refuses the tokens `git commit`, `git push`, `/sc:implement`, `/task` and `/sc:pr-submit` in a governed brief.
- The rendered brief for issue 452 shows the result path `.dev/issues/452/result.md` inside the span, with `{N}` replaced and no `{` or `}` left.
- The six fixed head lines and the `Launch marker:` line of the brief are byte-identical to before, so the test that compares them with the section-five copy of the worker contract still passes.

## Task 4: Put the same call into the result block of the launch prompt and test that it matches the brief

Depends on: Task 3

Covers: REQ-1446001, REQ-1446002, REQ-1446003

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, edit the last paragraph of the `result` block (the one that starts `Use ` and `failed`): after the sentence about using `failed`, `blocked` or `partial`, and before its closing sentence `The coordinator reads this file and does everything on GitHub itself.`, add sentences that say: when you have a Dispatch, after the result file is written send one completion call, give the same inline code span as Task 3 with `.dev/issues/<N>/result.md`, and repeat the same rule in the short form 'plain words only; no tool or command names in the subject or body' (B1), adding that a session without a Dispatch sends nothing and ends with the result file. Keep the three-line result fence, the `Last step` sentence and the closing sentence unchanged, and add no triple backticks. In `tests/skills/test_launch_prompt_handoff.py` add a test that renders the prompt (with its `_render` helper) and the brief for the same issue number, extracts the call span from each, and asserts they are equal after the issue number is substituted; extend nothing in `tests/skills/test_issue_protocol.py` unless its pin that the prompt ends with `does everything on GitHub itself.` fails. Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- `uv run pytest tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py tests/skills/test_issue_orca_worktree.py tests/skills/test_confirmation_channels.py tests/commands/test_issue_command.py tests/hooks/test_launch_level_observations.py -q` passes, including the existing test that the result block is still three lines and the existing test that the rendered prompt ends with `does everything on GitHub itself.`.
- The call span in the rendered launch prompt for issue 302 and the call span in the brief for issue 302 are equal, and the span passes the guard test of Task 2 once placeholders are filled.
- The launch prompt text added by this task contains none of the strings issue-pipeline, gh issue, gh label, gh project, gh api, gh pr, block:, wait for approval, stop and ask, git add, git commit, git push, git merge, git stash, tmux, screen, ccsession and install_hooks (the call span itself is the only place the word orca appears), and a test asserts the brief span and the prompt span carry the same placeholders (B1).
- `make verify-sync` prints no drift, and no synced copy is edited by hand.

## Phase 4: Check the Stop hook path

## Task 5: Tie the Stop hook text to the documented completion call and bound its repeats

Depends on: Task 3

Covers: REQ-1446004, REQ-1446005

In `tests/hooks/test_worker_stop_guard.py` add a test that reads `WSG_BLOCK_TEXT` from `src/superclaude/hooks/scripts/worker-stop-guard.sh` and the documented call span from `brief.build(9, "plan", None, NONCE, "full-submit")`, and asserts both name `worker_done` (the Stop text asks for `worker_done`, the brief shows the call that sends it) and that the Stop text still tells a worker that already sent `worker_done` to answer with one line and stop. Do not edit `worker-stop-guard.sh`: with the documented call the report form is no longer refused, the hook only blocks in enforce mode and at most twice per dispatch, and the existing tests in `tests/hooks/test_worker_stop_guard_cap.py` and `tests/hooks/test_worker_stop_guard_identity.py` already pin that bound and the block text. If this test finds a real gap that only a text change in the script can close, stop and ask first, because `tests/hooks/test_worker_stop_guard_identity.py` pins the text and is not an allowed file.

Acceptance criteria:
- `uv run pytest tests/hooks/test_worker_stop_guard.py tests/hooks/test_worker_stop_guard_cap.py tests/hooks/test_worker_stop_guard_identity.py tests/hooks/test_worker_stop_guard_block.py tests/hooks/test_worker_stop_guard_registration.py -q` passes, and `git diff --stat -- src/superclaude/hooks/scripts/worker-stop-guard.sh src/superclaude/hooks/scripts/launch-level-guard.sh` prints nothing.
- `make lint` passes on the changed files, and `git status --short` lists only the allowed files plus the plan package.
