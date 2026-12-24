---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-064603
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Fix the four faults in the allowed-files scripts and the three leftovers of issue 1616

Source: ./source.md
Goal: No saved proxy log holds a gateway password, the claim's file table can always be read back, the study script scores only real and accepted answers, and the three leftovers of issue 1616 are done.

## Constraints

- Change code, text and tests only. Run no model eval, no `eval_allowed_files.py run` without `--dry-run`, and no other paid model call.
- The study folder `.dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407/` is read only: do not edit, re-lock or re-score anything in it. Its lock check failing after this change is expected.
- The three leftovers are in scope. Coordinator direction of 2026-12-24, word for word: "The three leftovers of issue 1616 are part of this work: do them without asking again. For the time limit of the list builder use 20 minutes (it took about 9 per issue in the test); on a timeout the claim goes on without the list and says so. The finished study of 1616 stays locked and unedited."
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`. Never edit or stage `.claude/`, never run `superclaude install` and never copy files into `~/.claude`.
- Do not change `src/superclaude/agents/issue-allowed-files.md` (its body is pinned by a hash) or `src/superclaude/skills/sc-issue-protocol/refs/allowed-files.md`.

## Phase 1: No password stays in a saved proxy log

## Task 1: Mask the user name and password of every gateway address

In `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py`, change `redact_gateway` (called only by `stop_call_proxy` for the proxy log and its `.stderr` file). Today it returns early for `localhost` and loopback addresses, so `http://<user>:<password>@127.0.0.1:4000/cli` is saved as printed. Keep the behaviour for a local address without a user part (left unchanged) and for another host (full address, `host:port` and host masked). In addition, for every address that has a user part, replace `<user part>@` and `<password>@` with `<gateway>@`, so a form that keeps only the password before the `@` is masked too. Update the function's docstring. F3: also replace the user name and password of any `http://` or `https://` address with `<gateway>` in everything else the script saves from a model call (reply and output), including `--shared-log` runs. Add the tests to `tests/skills/test_allowed_files_eval.py`, using made-up credentials only. Source: "Mask the user and password part of every address".

Acceptance criteria:
- For `http://<user>:<password>@127.0.0.1:<port>/cli`, the same on `localhost`, and an address that has only a user token, the file afterwards holds neither the user part nor the password and still holds the local host and port.
- One test starts the real proxy with `start_call_proxy` on a loopback address with made-up credentials, stops it with `stop_call_proxy` and finds neither credential in the log or the `.stderr` file.
- F3: a test, also in `--shared-log` mode, gives a fake model call whose reply and output hold an address with made-up credentials, and no file the script saves holds either of them.
- `test_redaction_removes_the_gateway_address_in_every_form_and_keeps_the_rest` still passes: a local address without a user part is left unchanged and the other-host mask count stays the same.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:1501

## Phase 2: The study script scores only real and accepted answers

## Task 2: Give a refused answer no points

In `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py`, change `score_rows`. It re-reads each served reply with `_parse`, which has no checkout folder, so a reply that `check_reply` refused (for example `refused:missing-path:<path>`) can get full marks. When the row's `check` is not `ok`, score it as `score_call(gold, None)`; the pair stays among the valid (answered) cases. Say in the `score_call` docstring that `format_error` is also true for a reply the claim check refused. Add a test to `tests/skills/test_allowed_files_eval.py`. Source: "Give a refused answer no points, and keep it in the count of answered calls".

Acceptance criteria:
- A served row with `check` `refused:missing-path:x` and a reply that lists every gold file gives `found` 0 and every gold file missed, while `cases_valid` counts it and `invalid_count` does not.
- A served row with `check` `ok` scores as before; `summarize` and `cmd_score`, the callers of `score_rows`, need no change.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:1501

## Task 3: Refuse practice-run rows everywhere they are read

Depends on: Task 2

In `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py`, a row written with `--shared-log` has `isolated: false` and must never count. A row without an `isolated` value is treated the same way. Change three places: `accepted` (so `plan_pairs` does not skip a pair for such a row and numbers the new attempt after it), `score_rows` (the pair is not scored and is counted in `invalid` as `practice`) and `build_gold` (refuses `gold-practice:<case>` when the latest gold row of a case is such a row). Do not filter the rows out in `effective_rows`, because attempt numbers come from it. Update the module docstring where it describes `--shared-log` and which pairs get a new attempt. In `tests/skills/test_allowed_files_eval.py`, give the `row()` helper `isolated=True` by default, move the tests that expect a shared-log row to count or to be skipped to isolated mode (`shared_log=False`), and add the new tests. Source: "Refuse rows with `isolated: false` when gold lists are built, rows are scored or a call is skipped as done".

Acceptance criteria:
- A test for each of the three places fails without the change: the gold build refuses with `gold-practice:<case>`, the score counts `practice` and scores nothing, and the next run plans the pair again with the next attempt number. F2: each is checked with `isolated: false` and with no `isolated` field.
- `uv run pytest tests/skills/test_allowed_files_eval.py` passes.
- Running `verify --stage inputs` of the changed script, read only, on the study work directory `.dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval` prints `refused:frozen-changed:` and exits 1 (expected); the command, output and exit code are saved to `./artifacts/t3-lock-check.log`, and `git status --short` shows no change under that study folder.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:1501

## Phase 3: The claim writes a readable table and keeps the summary's permissions

## Task 4: Escape the vertical bar in file names

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py`, change `render_block` (used by `merge_into_summary`, and so by every claim) to escape `|` in the path as it already does in the reason; `_cells` already turns `\|` back into `|`. Add a test to `tests/skills/test_issue_allowed_files.py`. Source: "Escape `|` when the table is written, with a test that writes and reads back such a path".

Acceptance criteria:
- A test writes an entry whose path holds `|` with `render_block` and reads the same path, category and reason back with `parse_list`; it fails without the change.
- `uv run pytest tests/skills/test_issue_allowed_files.py` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py:249

## Task 5: Keep the summary file's permissions when the list is added

Depends on: Task 4

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py`, `_atomic_write` (called only by `cmd_append`) writes through a `mkstemp` file, which is owner-only, and moves it over the summary. Copy the target's permission bits to the temporary file with `shutil.copymode` before `os.replace`. Add a test to `tests/skills/test_issue_allowed_files.py`. Source: "Adding the list to an issue summary sets that file's permissions to owner-only".

Acceptance criteria:
- After `append`, a summary that had mode `0o644` or `0o640` still has that mode; the test fails without the change.
- A refused or failed `append` still writes nothing and leaves no temporary file.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py:249

## Phase 4: The claim rules and the issue templates

## Task 6: Give the list builder a 20 minute time limit

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, in the Wave 4 paragraph "Allowed files (the claim-time finder)": start `issue-allowed-files` with `run_in_background: true` and, in the same turn, start a background Bash `sleep 1200` as its timer. Whichever finishes first decides: if the finder replies first, stop the timer with `TaskStop` and continue as today; if the timer ends first, stop the finder with `TaskStop`, print the warning line `allowed files unchecked: no list after 20 minutes`, skip the `append` and do not start the finder again. The second start after a refused list gets its own 20 minute timer. A timeout is never a STOP. F1: the claim waits for one of the two before it goes past adding the list (also on the second start); the timer's Bash call gets a `timeout` above 1200 seconds; a finder reply that has already arrived is always used; if the timer is cut off early, start a second timer for the time left, and if that is cut off too, go on without the list and print a warning line that says so. Keep the sentences that `claim_finder_problems` in `tests/skills/test_issue_protocol.py` requires word for word. Add `TaskStop` to `allowed-tools` in `src/superclaude/skills/sc-issue-protocol/SKILL.md` (and to the `ALLOWED_TOOLS` value that `tests/skills/test_issue_protocol.py` pins) and name the timeout in its paragraph that starts "The claim-time finder `issue-allowed-files`". Add the static tests to `tests/skills/test_issue_allowed_files_agent.py`. Source: "The claim sets no time limit for the agent that builds the list".

Acceptance criteria:
- Wave 4 of `refs/claim.md` states the background start, the 1200 second timer, both outcomes, the warning line, that the claim goes on without the list and never stops, and that each start has its own timer.
- A static test fails when the 20 minute limit, the `TaskStop` of the finder, the warning line or (F1) the wait is removed from the Wave 4 text.
- `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_allowed_files_agent.py` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:68

## Task 7: Remove the old allowed-files rule from the three remaining templates

The list is a guide, not a boundary, so no template may require one at filing or tell a worker to stop for leaving it. In `src/superclaude/core/ISSUE-STANDARD.md`: the "Repo:" line keeps repo, base branch and the changed-lines limit and drops "Allowed files"; the test, lint and sync check drops "Only the allowed files changed" and its command; the stop line drops "a diff would leave the allowed files". In `src/superclaude/core/ISSUE-FULL.md`: drop "a diff would leave the allowed files (guardrails G-a below)" from the stop paragraph; drop guardrail (a) and re-letter (b) and (c); the L5 hygiene line checks that the staged files are the ones this work changed on purpose and keeps its rule about `.claude/` and `~/.claude/`. In `src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md`: replace "Allowed files: none, a row edits nothing." with "A row edits nothing." Source: "The core issue templates `ISSUE-STANDARD.md` and `ISSUE-FULL.md` and one release-testing template still carry allowed-files text".

Acceptance criteria:
- A case-insensitive search for `allowed files` in the three templates finds nothing, and a test in `tests/skills/test_issue_protocol.py` beside `test_filing_text_holds_no_allowed_files_rule` holds them to that.
- `uv run pytest tests/cli/test_issue_body_templates.py tests/cli/test_ask_format.py tests/skills/test_issue_template_consistency.py tests/skills/test_issue_protocol.py` passes, as do the release-testing tests found by `grep -rl test-body tests`.
- `make sync-dev` and `make verify-sync` pass, and `make lint` passes.
