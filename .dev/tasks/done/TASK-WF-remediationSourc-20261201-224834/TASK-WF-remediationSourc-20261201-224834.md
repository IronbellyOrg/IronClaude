---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261201-224834
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Make every closeout step refuse a pull request that has not merged (issue 1030)

Source: ./source.md
Goal: A hand-run of `settle.sh` issue, audit, evidence, entry or task on an open or closed-without-merge pull request prints `escalated why=not_merged`, exits 1 and writes nothing; merged-pull-request behavior, `--match differs` precedence and `branch-landed.sh` are unchanged; the skill, its references, the design doc, the tests and the plugin copy all agree.

## Constraints

- Edit only these paths: `src/superclaude/skills/sc-closeout-protocol/`, `docs/designs/sc-closeout.md`, `tests/skills/test_closeout_protocol.py`, `tests/skills/test_worker_contract.py` (B2) and `plugins/superclaude/skills/sc-closeout-protocol/`. Never stage anything under `.claude/` (B3). `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` stays byte-identical.
- The single merge predicate is `(.mergedAt // "") != ""` in jq. Do not gate on the pull request `state` field. A failed or unreadable pull request read keeps the step's own lookup token and is never reported as `not_merged`.
- Every placement below keeps an existing pinned test; do not move a gate. The pinned tests are the evidence call order (`calls[:5] == EXPECTED_EVIDENCE_CALLS`), the task `not_reached` test, the entry `--match differs` tests, and the audit source scan (the audit body names no `gh `, `orca` or `git `, there is exactly one `PRJ=$(gh pr view "$PR" --repo "$GH_REPO" --json ` line, and `issue_out` tokens are read only from the bodies of `cmd_audit`, `load_pr`, `find_issue` and `read_issue`).
- No em dash or en dash in any text written into the skill, references, templates, design doc or tests. The script source scan forbids `/home/`, `src/superclaude`, `gh pr merge` and `--method`. Run Python tools with UV (`uv run pytest ...`). Line numbers in this plan are anchors from the source snapshot; match by content when lines have moved.
- No commit and no push by this plan. After the plan is implemented, an off-path review is required before any commit: a reviewer other than the implementer runs `/sc:reflect --mode post` with the diff against the baseline. Pipeline hardening is applicable and its closure verdict stays `blocked` (NOT PROVEN) until the negative and positive replay evidence in Task 1 and Task 7 and that off-path review exist.

## Phase 1: Failing-first regression matrix

## Task 1: Add the open-pull-request regression matrix and record the negative witness

Append new tests to `tests/skills/test_closeout_protocol.py` (end of the file, after `test_the_audit_adds_no_pull_request_read_line_to_the_script`). Use the existing helpers: `make_world(scratch, ...)` to build the world, then replace the target pull request with `scratch.add_pr(PR_N, state="OPEN" or "CLOSED", files=["a.py", "b.py"], closing=[(REPO_SLUG, ISSUE_N)])` (the fake `gh` returns `mergedAt` null for any state other than MERGED), `scratch.install_orca(tasks=[dict(TASK_ROW)], workers=[dict(WORKER_ROW)])`, `scratch.install_superclaude()`, `scratch.clear_calls()`, `scratch.run(SETTLE, ...)`, and the no-write checks `writes(scratch)`, `update_calls(scratch)`, `scratch.orca_calls_list()`, `scratch.sc_log` and `scratch.gh_calls()`. `PR_N` is 34 and `ISSUE_N` is 12.

Write these cases, each named with `not_merged` in its test name so `-k not_merged` selects them:

- A refusal test parametrized over seven step argument lists and two target pull request states, OPEN and CLOSED (fourteen cases): issue is `issue 34 --issue 12`, audit is `audit 34 --issue 12`, evidence is `evidence 34 --issue 12`, entry is `entry --key k1 --pr 34`, task is `task 34 --issue 12 --issue-done`, task with dispatch is `task 34 --dispatch ctx_1`, and entry with the issue-open flag is `entry --key k1 --issue-open --pr 34`. Each asserts exit code 1 and the exact line: `ISSUE escalated n=12 why=not_merged note=none`, `AUDIT escalated n=12 why=not_merged note=none`, `EVIDENCE escalated why=not_merged`, `ENTRY escalated key=k1 why=not_merged`, `TASK escalated why=not_merged`.
- In the same test assert nothing was written: `writes(scratch) == []`, `update_calls(scratch) == []`, `scratch.orca_calls_list() == []`, the fake superclaude log is empty, no comment was posted, the issue is still open, no evidence directory remains under the scratch temporary directory (read how the existing evidence test at `test_evidence_step_is_bounded_and_read_only` finds its `dir=` path), and the set of first two words of each gh call is a subset of `{("pr", "view")}` (for evidence the subset is `{("issue", "view"), ("pr", "view")}` because evidence reads the issue first).
- One extra row for a draft pull request: a target pull request with `state="OPEN"` and a draft-style title, same assertions as the OPEN row for the audit step.
- An unreadable pull request test over the five steps, using the fake `gh` rule hook (see the existing rule use near `test_evidence_step_is_bounded_and_read_only` and the audit tests): rule `{"match": "pr view 34", "exit": 1}`, and a second rule with exit 0 and stdout `this is not json`. Each step keeps its own lookup token: `issue_lookup_failed` for issue and audit, `EVIDENCE fail why=gh_failed` for evidence, `entry_command_failed` for entry, `task_lookup_failed` for task; none prints `not_merged`; nothing is written.
- A precedence test: with the target pull request OPEN, each of the five steps with `--match differs` prints its `merge_differs` line and `scratch.gh_calls() == []` and `scratch.orca_calls_list() == []` (entry is called as `entry --key k1 --match differs` with no `--pr`).
- An entry usage test: `entry --key k1` with no `--pr` and no `--match` exits 2 and the line starts with `SETTLE_FAIL usage`.
- A check test: the existing helper the `check` tests use accepts the three-line input where the issue line is `ISSUE escalated n=12 why=not_merged note=none` (find the helper by searching the file for the tests that pipe three lines to `settle.sh check`).

Then run `uv run pytest tests/skills/test_closeout_protocol.py -k not_merged -q` against the unmodified `settle.sh` and save the full output to `./artifacts/t1-negative-witness.log`.

Acceptance criteria:
- `uv run pytest tests/skills/test_closeout_protocol.py -k not_merged --collect-only -q` lists cases for all five steps (issue, audit, evidence, entry, task) with both OPEN and CLOSED target states, plus the dispatch, issue-open, draft, unreadable, precedence, usage and check cases.
- Against the unmodified script every refusal case fails (each step prints a success-like line, writes, or exits with a usage error), and `./artifacts/t1-negative-witness.log` holds that output; the existing tests of the file that were green before this task are still green.
- No existing test line was edited in this task.

## Phase 2: Gates and the closed token

## Task 2: Add the not_merged token to the closed sets and gate issue and audit in load_pr

Depends on: Task 1

Closed token first. In `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` add `not_merged` to the closed `why` set paragraph (the line that begins `Closed sets of ` and `why` tokens, near line 32) as a token for all three items, to the audit paragraph's list of `why` tokens (near line 28), to the sentence about the evidence line shape (near line 25: `EVIDENCE escalated why=<merge_differs or not_merged>` beside the existing `EVIDENCE fail why=gh_failed`), and to the paragraph that says `--match differs` is checked first (near line 36: the new refusal comes after it and before any read or write of the step). Add a new row after the `| all three | merge_differs |` row of the escalation sentence table: `| any | not_merged | The pull request has not merged, so nothing was checked and nothing was changed. Run closeout again after it merges. |` (keep the table format exact: `settle.sh check` reads rows with the pattern of an item word, a backticked token and a pipe). Add `not_merged` to the audit `why` list in `src/superclaude/skills/sc-closeout-protocol/refs/result.md` (near line 27), to the `audit:` field line of `src/superclaude/skills/sc-closeout-protocol/templates/result.md` (line 12), and to the audit reasons list in `src/superclaude/skills/sc-closeout-protocol/SKILL.md` (near line 67). In `tests/skills/test_closeout_protocol.py` add `"not_merged"` to the `AUDIT_WHY_TOKENS` tuple. Also change both reason-table row counts from 17 to 18 in the same file (B1): the `== 17` assertion near line 2857 and the `len(why_tokens) == 17 and len(set(why_tokens)) == 17` assertion near line 3432.

Gate in the script. In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, function `load_pr`: directly after the line that tests the answer is a JSON object (`jq -e 'type == "object"' ... <<<"$PRJ" || issue_out escalated why=issue_lookup_failed none`) and before `PR_TITLE` is set, add a test that the answer's `mergedAt` is non-empty, using `jq -e '(.mergedAt // "") != ""' >/dev/null 2>&1 <<<"$PRJ"`; when it fails, set `ISSUE_N=$OPT_ISSUE` first (so the line carries `n=` when `--issue` was given) and then run `issue_out escalated why=not_merged none`. Keep the literal `issue_out escalated why=not_merged none` text inside the body of `load_pr` (the source scan reads that function body), add no second `PRJ=$(gh pr view` line, and add no text containing `gh `, `orca` or `git ` to the body of `cmd_audit`. Both `cmd_issue` and `cmd_audit` call `load_pr` after their `--match differs` check, so precedence is unchanged.

Acceptance criteria:
- The new refusal cases of Task 1 for issue and audit (OPEN, CLOSED, draft) pass, with only one `pr view` among the gh calls.
- `test_the_audit_tokens_and_field_are_written_in_the_skill_files`, `test_the_documented_audit_tokens_are_the_ones_settle_sh_can_print` and `test_the_audit_adds_no_pull_request_read_line_to_the_script` pass, and every existing issue and audit test with a merged target pull request passes unchanged.
- `settle.sh check` accepts a line with `why=not_merged` (the Task 1 check case passes).
- Both reason-table row-count assertions read 18 and pass (B1).

## Task 3: Gate evidence on the pull request read it already makes

Depends on: Task 2

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, function `cmd_evidence`: after the existing check that the answer in `tpr` is a JSON object (the line ending `ev_fail "the pull request answer is not JSON"`) and before the timeline read, add a test that `tpr` has a non-empty `mergedAt` with `jq -e '(.mergedAt // "") != ""' >/dev/null 2>&1 <<<"$tpr"`; when it fails, remove the evidence directory the way `ev_fail` does (`rm -rf -- "$EV_DIR"`), print `EVIDENCE escalated why=not_merged` and exit 1, matching the shape of the existing `EVIDENCE escalated why=merge_differs` line. Add no new gh read and do not move the existing reads: the issue read stays first and the pull request read second, because `calls[:5] == EXPECTED_EVIDENCE_CALLS` pins that order.

Acceptance criteria:
- The Task 1 refusal cases for evidence (OPEN, CLOSED) pass: exit 1, line `EVIDENCE escalated why=not_merged`, no evidence directory left, only the issue read and the pull request read among the gh calls.
- `test_evidence_step_is_bounded_and_read_only` and every other existing evidence test pass unchanged.

## Task 4: Gate task after the not_reached branch

Depends on: Task 2

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, function `cmd_task`: after the `not_reached` block (the `if [ -z "$dispatch" ] && [ "$issue_done" -ne 1 ]` branch that prints `task_out escalated why=not_reached`) and before `make_work` and the orca checks, read the pull request with `gh pr view "$PR" --repo "$GH_REPO" --json mergedAt </dev/null 2>/dev/null`; a failed read or an answer that is not a JSON object runs `task_out escalated why=task_lookup_failed`; an empty `mergedAt` (same jq predicate) runs `task_out escalated why=not_merged`. A task call with `--dispatch` skips the `not_reached` branch and so reaches the gate; a call with neither `--dispatch` nor `--issue-done` still prints `not_reached` without any gh read. Add one exact-text row `(_CLOSEOUT_SETTLE, "gh pr", <exact line text>)` mapping to `("never-worker", _CLOSEOUT_REASON)` in `tests/skills/test_worker_contract.py` (`WRITE_VERB_CLASSIFICATION`, near lines 3727-3751) for the new `gh pr view ... --json mergedAt` line (B2).

Update the existing tests in `tests/skills/test_closeout_protocol.py` that reach the gate: find every `scratch.run(SETTLE, "task", ...)` call (search for `SETTLE, "task"`) that passes `--dispatch` or `--issue-done`, and make sure its fixture world has a merged target pull request (add `scratch.add_pr(PR_N)` before the call, or build the world with `make_world`). Leave the calls with neither flag unchanged, including the not_reached test that has no pull request in its world and expects zero orca calls, and leave the `--match differs` task tests unchanged.

Acceptance criteria:
- The Task 1 refusal cases for task and for task with dispatch (OPEN, CLOSED) pass: exit 1, line `TASK escalated why=not_merged`, no orca call, no `task-update`.
- The not_reached test (task with no pull request in the world) still prints `TASK escalated why=not_reached` with `scratch.orca_calls_list() == []`.
- Every other existing task test passes after its fixture world gained a merged pull request.

## Task 5: Add entry --pr and gate entry before the issue-open return

Depends on: Task 2

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, function `cmd_entry`: add a `--pr` option to the argument loop (`need_value`, then `parse_pr "$2"`, which sets `PR`; the repeated-flag guard `once` already applies). After the existing `--match differs` block and before the `--issue-open` early return, require the option with `setfail usage "entry needs --pr"` (exit 2), call `resolve_repo`, read the pull request with `gh pr view "$PR" --repo "$GH_REPO" --json mergedAt </dev/null 2>/dev/null`, and refuse: a failed read or a non-object answer prints `ENTRY escalated key=<key> why=entry_command_failed` and exits 1; an empty `mergedAt` prints `ENTRY escalated key=<key> why=not_merged` and exits 1. The gate therefore runs before `ENTRY already_final key=<key> how=issue_open` and before the `superclaude orchestrator report-entry` call. Add one exact-text `(_CLOSEOUT_SETTLE, "gh pr", <exact line text>)` row mapping to `("never-worker", _CLOSEOUT_REASON)` in `tests/skills/test_worker_contract.py` for the new `gh pr view ... --json mergedAt` line (B2).

Update the existing entry tests in `tests/skills/test_closeout_protocol.py` that omit `--pr` and do not use `--match differs`: add `"--pr", "34"` to the calls at the tests named `test_entry_with_a_fake_report_command`, `test_entry_without_the_report_command_is_surface_absent` (it expects `surface_absent` and still must, so give it a merged pull request 34) and `test_entry_with_the_issue_open_runs_no_command` (first call only), and to the remaining `entry` calls that omit `--pr` (search for `SETTLE, "entry"`; the calls near lines 3099, 3118, 3173, 3628 and 3784 at the time of the diagnosis), adding a merged pull request 34 to each world with `scratch.add_pr(PR_N)`. Do not change the two `entry ... --match differs` calls with no `--pr` (the `--issue-open --match differs` call in the issue-open test and the `--match differs` call in the precedence loop); they must keep printing `merge_differs` with exit 1.

Acceptance criteria:
- The Task 1 refusal cases for entry and for entry with the issue-open flag (OPEN, CLOSED) pass, `entry --key k1` with no `--pr` exits 2 with `SETTLE_FAIL usage`, and the entry unreadable-pull-request case keeps `entry_command_failed`.
- The two `--match differs` entry calls without `--pr` still print `merge_differs`, exit 1, with zero gh calls.
- Every existing entry test passes after the `--pr` and fixture-world updates.

## Phase 3: Callers, narrative and design document

## Task 6: Update call shapes, the skill narrative, the script header and the design document

Depends on: Task 5

Make the documentation say what the script now does, with no em dash or en dash. In `src/superclaude/skills/sc-closeout-protocol/SKILL.md`: change every `settle.sh entry` call shape (near line 66) to pass `--pr <PR>`; in the Wave 2 paragraph near line 63 add that every PR step also refuses a pull request that has not merged, printing `escalated why=not_merged` and writing nothing (the rule lives in the script, after the `--match differs` check); add a row to the error-handling table near line 89 for `why=not_merged` (not a stop: the item is `escalated`, nothing is written). In `src/superclaude/skills/sc-closeout-protocol/refs/result.md` change the direct-call entry usage near line 66 to `settle.sh entry --key <key> [--issue-open] --pr <PR> [--match M]`. In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` update only comments: the header usage line `settle.sh entry --key <key> [--issue-open] [--match M]` (near line 17) gains `--pr <PR>`, the `--match differs` sentence (near lines 21 and 22) says the new refusal comes next, and the `Writes` line (near line 36) is unchanged in meaning. In `docs/designs/sc-closeout.md` update each place that lists the closed tokens, the gate order or the entry call shape: lines near 180, 187, 232, 235, 285, 359 and 412, and any of the lines near 497, 629 and 690 that show a `settle.sh entry` call shape. Keep every string that the existing skill-file tests search for (for example `(d) The audit`, `never changes the `ISSUE` line` and the audit sentence), and keep `branch-landed.sh` untouched.

Acceptance criteria:
- A search for `settle.sh entry` in `src/superclaude/skills/sc-closeout-protocol/` and `docs/designs/sc-closeout.md` shows `--pr` in every call shape that is meant to be run.
- `uv run pytest tests/skills/test_closeout_protocol.py -q` passes in full, including the matrix of Task 1.
- No em dash or en dash appears in any line this task added (search the diff for them).

## Phase 4: Plugin copy and closure evidence

## Task 7: Copy the skill to the plugin tree and record the positive witness

Depends on: Task 6

Nothing in the Makefile writes `plugins/`, and the plugin copy of the skill differs from the source in five files today, so copy the whole directory, keeping exec bits: `rsync -a src/superclaude/skills/sc-closeout-protocol/ plugins/superclaude/skills/sc-closeout-protocol/`. Run `make sync-dev` first (B3: it writes only gitignored `.claude/` copies), then `make verify-sync`; stage nothing under `.claude/`. Then run `make lint`, `make verify-sync` and `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py -q`, and save the combined output to `./artifacts/t7-positive-witness.log`. Re-check the contract ledger of the diagnosis (`.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/contract-ledger.md`): every row names a component this plan changed or left unchanged on purpose (`branch-landed.sh`, the `--match differs` checks, `check`). If permission is given, run one live read-only `gh pr view <number of a merged pull request> --repo IronbellyOrg/IronClaude --json mergedAt` and note whether `mergedAt` is non-empty at the end of the log; if permission is not given, note `live check pending` instead.

Acceptance criteria:
- `tests/commands/test_closeout_command.py::test_closeout_plugin_mirror_is_a_byte_copy_of_src` passes, and `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` and its plugin copy are byte-identical to the version at the baseline commit.
- `make lint`, `make verify-sync` and the three test files (including `test_every_write_verb_hit_is_classified`) all pass, and `./artifacts/t7-positive-witness.log` holds that output, with the `-k not_merged` cases listed as passed for all five steps.
- No path under `.claude/` appears in the working-tree changes, and the log ends with the live check result or `live check pending`.
