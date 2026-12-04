---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationPropo-20261204-175027
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Stop worker sessions from publishing plan packages whose review failed (issue 1147)

Source: ./source.md
Goal: A plan package whose review failed, or whose text changed after its review, cannot be committed, pushed or opened as a pull request by a worker unless the owner's head-bound record allows it. More than six blocking findings regenerate the plan up to a cap of 3, then the run ends blocked and publishes nothing.

## Constraints

- The four owner decisions in the source are decided and are not reopened: cap of 3 (6a); head-bound approval record written by a coordinator-only verb, with the owner-approved amendment of `src/superclaude/core/WORKER-CONTRACT.md` line 301, and an explicit owner "fix on a copy" order may override the more-than-six rule (6b); the pre-push hook feasibility spike and a later hook commit if it can work (6c); the contract carries a digest of the reviewed plan text and the gate compares it (6d).
- Edit only under `src/superclaude/`, `plugins/superclaude/` (mirrors) and `tests/`. After editing a skill, command or hook run `make sync-dev` and `make verify-sync`; the dev-mirror copies they create are never committed. Installed primitives name the installed copy of another primitive under the home Claude folder, never a `src/superclaude/...` path.
- Six files have a byte-identical copy under `plugins/superclaude/` today: `skills/sc-workflow-protocol/scripts/remediate.py`, `skills/sc-workflow-protocol/refs/remediation.md`, `skills/sc-workflow-protocol/refs/return-contract.md`, `skills/sc-workflow-protocol/SKILL.md`, `hooks/scripts/launch-level-guard.sh` and `hooks/scripts/launch-level-pre-push.sh`. Every task that edits one of them copies the edited file over its mirror so the two stay identical.
- One head for the whole publish path: the launch-prompt gate step runs after the worker's own commit and before its push, so the gate, the owner's record and Wave 0 of `/sc:pr-submit` all see the same head. A refused worker keeps its local commit (nothing is published), reports that head in its stop line, and the owner's record binds to that head. A commit made after the owner's order moves the head and ends the approval, as `WORKER-CONTRACT.md` line 301 already says ("a commit the run did not make").
- Deviation from the source, stated once: `place` does not carry the plan digest forward (source 6d says it does), because the placed text is new and unreviewed until `mark --review-digest` runs after the last re-review.
- Keep as written: `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` line 10 (`E-MANAGED-REVIEW-FAIL`) and `src/superclaude/skills/sc-workflow-protocol/SKILL.md` line 95 (findings never change workflow `status`). The gate and the counter never write `status`.
- `result.md` of a launched agent stays exactly three lines (`launch-prompt.md` lines 80-86); blocker ids go in the `DECISION NEEDED:` line and in the saved gate JSON, never on a fourth line.
- Release shape: one pull request with commits in phase order. Phase 4 (the route rule) must stay revertable as a unit: nothing in phases 1 to 3 may depend on it.
- Honest limits carried from the source: every layer except the pre-push hook is run by the agent, the gate reads a contract the worker writes, and `/sc:pr-submit` Wave 0 is prose the agent runs. The gate stops inadvertent publication, not a determined agent. The route override for an explicit owner order cannot be verified by the stdlib script; it rests on the order text.
- Not done by this plan: a new off switch an agent can type, refusing on the mere absence of a verdict, and the independent off-path review of the built gate (an executor-owned step before the change is called proven).

## Phase 1: The read-only gate and the review digest

## Task 1: Add the read-only gate subcommand to remediate.py

Edit `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`. Add a subcommand `gate --root <checkout> [--base <ref>]` (standard library only; F6: the base is the explicit `--base` value, else the repository's own default branch read from `refs/remotes/origin/HEAD` with `git symbolic-ref`, and never a hard-coded branch name). It writes nothing. It reuses `_key_idx` (line 224, matches `^key:(\s|$)`), `_fail`, `_tasks` and `RemediateError`, and it is registered in `main` (line 737) beside the other subcommands.

Which packages: only ids that the branch touches (paths under `.dev/tasks/to-do/<id>/` or `.dev/tasks/done/<id>/` in the diff against `--base`, plus uncommitted and untracked changes in the working tree). A base ref that does not resolve, an unset `origin/HEAD` when no `--base` was given (the message tells the caller to pass `--base`), or a git command that fails, refuses with `E-PLAN-CONTRACT` (fail closed: never read as "no touched ids"). Skip an id whose directory no longer exists (a repair that archives a failed predecessor shows its path as deleted). Never read `archive/`, and never read below the package leaf: nested reflect contracts under `artifacts/` also carry `review_verdict: FAIL`.

What is read: only `<root>/.dev/tasks/{to-do,done}/<id>/return-contract.yaml`, top-level keys only (an indented `review_verdict: FAIL` inside a nested map is ignored). Never read `finding_counts` (stale: the archived 881 package `TASK-WF-regenerateSource-20261203-121217` stores blocking 4 beside six open blockers).

Refusals, each naming the package id and the key:
- `review_verdict` present with any value other than exactly `PASS` after stripping quotes, a trailing comment and case (so `FAIL`, `fail`, `"FAIL" # note` and `PARTIAL` are refused): exit 1, `E-PLAN-REVIEW-FAIL`.
- `open_blockers` with any element, as an inline list (`[a]`, `["a"]`) or a `- ` block list under a bare `open_blockers:`, with or without a trailing comment: exit 1, `E-PLAN-REVIEW-FAIL`. FAIL with an empty list and blockers without FAIL are both refused.
- A duplicated key, a missing contract on a touched live package, a scalar `open_blockers` other than `[]`, `null` or `~`, or a symlinked contract: exit 1, `E-PLAN-CONTRACT`.
- Plan-text digest (decision 6d): the contract key is `reviewed_plan_sha256` (64 lowercase hex, the sha256 of the bytes of `<id>.md` at review time). A package with `review_verdict` present and no digest, a digest that is not 64 lowercase hex, or a digest that differs from the sha256 of the current `<id>.md`, is refused with `E-PLAN-CONTRACT`. A package with a digest and no verdict is compared the same way. A package with neither is not refused and is listed under `unreviewed`.

Output: JSON on stdout with `status` (`ok` or `refused`), `packages` (id, verdict, open blockers, state per touched package) and `unreviewed` (ids). Exit 0 when nothing is refused.

Acceptance criteria:
- `uv run --no-project src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py gate --root <fixture checkout>` prints the JSON above and exits 1 on a FAIL fixture and 0 on a clean one; the existing subcommands and the pinned cases at `tests/skills/test_workflow_remediation.py` lines 31-42 behave as before.
- The `gate` code path never writes a file and never reads `finding_counts` or anything under `artifacts/`.
- `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` is byte-identical to the edited file.
- The callers of the existing functions are unchanged: `_cmd_route` (line 96) is the only caller of `route`, and `main` (line 737) dispatches `mark` and `place` through the `add` helper (line 741).

## Task 2: Write the reviewed-plan digest with mark

Depends on: Task 1

Edit `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` function `mark` (line 557) and its CLI parser. Add a flag `--review-digest` that writes `reviewed_plan_sha256: <sha256 of <pkg>/<id>.md>` into the package contract (replace the line when it exists, append once otherwise, through `_set_key`). It is allowed alone: `mark` must stop failing with "mark has nothing to write" when only this flag is given. `mark` takes the plan file as `<package dir name>.md`; a package without that file is `E-REMEDIATE-CONTRACT`. `place` (line 627) must NOT copy the key from the old package, because the placed text is new and unreviewed until `mark --review-digest` runs after the last re-review.

Edit `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (the one-`mark`-call rule of section 6, lines 88-91) and `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (Wave 4R and Wave 5, lines 97-109): the single `mark` call of the run, made after the last review of the final package on every route including route `none`, carries `--review-digest`; Wave 5 keeps the line like the other remediation fields. Update `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` (the field list, lines 19-26) with the new key.

Acceptance criteria:
- `mark --package <dir> --review-digest` writes the 64-hex digest of the current plan text and a second call after editing the plan replaces it without a duplicate line; the same call combined with `--review-fail` and `--fix-cycles` writes all keys in one pass.
- `place` output contains no `reviewed_plan_sha256` line.
- `remediation.md`, `SKILL.md` and `return-contract.md` state when the digest is written; the `plugins/superclaude/` copies of `remediate.py`, `remediation.md`, `return-contract.md` and `SKILL.md` are byte-identical to the edited files.
- Tests in `tests/skills/test_workflow_remediation.py` cover: digest written, replaced not duplicated, absent from `place` output, alone-flag accepted.

## Task 3: Write the gate tests

Depends on: Task 1, Task 2

Create `tests/skills/test_plan_gate.py`. It builds temporary git repositories with contracts written as text and drives the `gate` subcommand through its CLI. Cases (A is the source's case matrix):

| Case | Fixture | Expected |
|---|---|---|
| A1 | FAIL with `open_blockers: ["F1"]` | refused |
| A2 | FAIL with `open_blockers: []` | refused |
| A3 | no verdict with `open_blockers: ["F1"]` | refused |
| A4 | `open_blockers:` then a `- F1` block list | refused |
| A5 | inline `[F1]` and `["F1", "F2"]` | refused |
| A6 | `open_blockers: []`, `null`, `~` or absent, no verdict | pass |
| A7 | `finding_counts` blocking 4 with six blockers and FAIL | refused |
| A8 | `finding_counts` blocking 0 and FAIL | refused |
| A9 | `finding_counts` blocking 9, no FAIL, no blockers | pass |
| A10 | `review_verdict: "FAIL" # note` and lowercase `fail` | refused |
| A11 | unknown value `PARTIAL` | refused |
| A12 | nested `artifacts/reflect-pre/return-contract.yaml` with FAIL and `[F1]`, clean leaf | pass |
| A13 | indented `review_verdict: FAIL` inside a nested map in the leaf | pass |
| A14 | duplicated `review_verdict`; missing contract on a touched live package | refused, `E-PLAN-CONTRACT` |
| A15 | passing replacement in `to-do/` with FAIL predecessors in `archive/` | pass |
| A16 | FAIL package already on the base that the branch does not touch | pass |
| A17 | branch edits a live FAIL package already on the base | refused |
| A18 | branch moves the FAIL package from `to-do/` to `archive/` (path deleted) | pass |
| A19 | `done/` package with FAIL | refused |
| A20 | no `.dev/tasks` change | pass |
| A21 | symlinked contract | refused |
| A22 | freshly placed contract with no verdict and no digest | pass, listed under `unreviewed` |
| A23 | `open_blockers: []  # none` and `review_verdict: PASS # ok` with a matching digest | pass |
| D1 | verdict present, digest absent | refused, `E-PLAN-CONTRACT` |
| D2 | digest present and equal to the sha256 of the current `<id>.md`, no FAIL | pass |
| D3 | plan text edited after the digest was written | refused, `E-PLAN-CONTRACT` |
| D4 | digest not 64 lowercase hex | refused, `E-PLAN-CONTRACT` |
| B1 | F6: a repository whose default branch is `main` or `trunk` (no `integration` branch anywhere), `origin/HEAD` set, no `--base`, a FAIL package touched by the branch | refused for the FAIL, not for the base; a clean package passes |
| B2 | F6: the same repository with `origin/HEAD` unset and no `--base` | refused, `E-PLAN-CONTRACT`, message names `--base` |
| B3 | F6: explicit `--base` given, with `origin/HEAD` pointing elsewhere | the explicit base is used |
| B4 | F6: explicit `--base` that does not resolve | refused, `E-PLAN-CONTRACT` |

Acceptance criteria:
- `uv run pytest tests/skills/test_plan_gate.py -v` passes and each case above is one named test.
- Every refusal case asserts the package id and key appear in the message and the exit code is 1; every pass case asserts exit 0.
- The file does not touch the real repository's `.dev/tasks`.

## Phase 2: Call sites and the stop definition

## Task 4: Add the gate step to the launch-prompt submit block

Depends on: Task 1

Edit `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, block `submit` (lines 45-53). Insert a new step after the commit step and before the push step (so the gate reads the head that the push and Wave 0 of `/sc:pr-submit` will see): run `uv run --no-project <installed sc-workflow-protocol skill>/scripts/remediate.py gate --root .` (F6: when the rendered prompt carries the claim's recorded base branch, add `--base origin/<that branch>`; otherwise leave `--base` out and the gate uses the repository's own default branch; the installed copy under the home Claude folder first, the project copy of the skill second, as Wave 4R of the workflow protocol names them). On exit 1: do not push (the local commit stays and publishes nothing); save the gate JSON under `.dev/issues/<N>/` and list it on the `artifacts:` line; apply the stop definition of `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (Task 5): write outcome `partial`, end the final message with a `DECISION NEEDED:` line naming the blocker ids and the head sha, and stop. Same wording shape as steps 1 and 2. Renumber the later steps. The step points at the stop definition that Task 5 writes, so Task 4 and Task 5 are committed together.

Update the tests that pin the block: `tests/skills/test_launch_prompt_handoff.py` (the copied step text at line 45 and the order checks at lines 148-149) and `tests/skills/test_issue_orca_worktree.py` (`test_pr2_prompt_submit_adds_the_submit_block`, line 1184, and the PR-token checks near lines 1142-1260). F1: also update `tests/skills/test_worker_contract.py`, which pins the push step line ("Push the current feature branch...", currently step five) as a registry key near line 4074; change that key together with the renumbering. Re-check the commit step line near line 4058: it stays valid because the new step comes after it.

Acceptance criteria:
- The rendered full `--submit` prompt contains the gate step after the commit step ("Commit with") and before the push step; the worktree-level prompt is unchanged.
- `uv run pytest tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_orca_worktree.py tests/skills/test_worker_contract.py -v` passes (F1).
- No other prompt block (`planfull`, `implementfull`, the worktree-level block) changes.

## Task 5: Define "stop" for a worker with no user in remediation.md

Depends on: Task 1

Edit `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`: the `escalate` rule (line 84) and the mark rule (line 91) say "report to the user", which has no meaning for a launched worker. Add one definition used by reference from the launch prompt and the grant: when the gate refuses, the worker does not push or run `/sc:pr-submit` (a local commit may already exist and publishes nothing); it writes `.dev/issues/<N>/result.md` with outcome `partial` (the file stays exactly three lines), ends its final message with a `DECISION NEEDED:` line naming the blocker ids, and stops. A session that has a user keeps the report-to-the-user wording. This commit states only "the gate refuses"; the cap clause arrives in Task 13.

Acceptance criteria:
- `remediation.md` holds the stop definition once and the launch-prompt step (Task 4) points at it.
- `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` is byte-identical to the edited file.
- A text pin in `tests/skills/test_workflow_remediation.py` asserts the definition (outcome `partial`, `DECISION NEEDED:` with the head sha, no push, no `/sc:pr-submit`).

## Task 6: Add the gate run to pr-submit Wave 0 with a decision helper

Depends on: Task 1

Edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, Wave 0 (line 298, "BEFORE creating anything"): run `remediate.py gate --root .` before `gh pr create`, passing `--base origin/<the base branch Wave 0 already resolved for the pull request>` (F6; without it the gate uses the repository's own default branch); a refusal HALTs with the blocker ids and nothing is created. State in the text that Wave 0 is prose the agent runs and that a worker may already have pushed (in the 881 run the push at transcript line 1543 came before the `/sc:pr-submit` call at 1570).

Edit `src/superclaude/pr_submit/fsm.py`: add `plan_gate_ok(result_json)` beside `pr_target_ok` (line 542) and `origin_ok` (line 558). It returns True only for a parsed result whose `status` is `ok`; a refusal, malformed JSON or a missing key is False. It has no caller in code today beyond the tests, like `pr_head_ok` (line 620, called only from skill prose at `SKILL.md` line 299).

Update the existing tests that pin Wave 0 wording. The full line-298 sentence ("BEFORE creating anything") is pinned at `tests/skills/test_worker_contract.py` line 2938; the Wave 0 bullets pinned in `tests/pr_submit/test_static_grep.py` (lines 633-653, the head-binding bullet) and `tests/pr_submit/test_merge_guard_protocol.py` (lines 347-381, the merge-guard bullet) are different bullets and change only if the edit touches them. Search `tests/` for the old wording before editing and change only the pinned wording. Add `plan_gate_ok` cases to `tests/pr_submit/test_pre_pr_checks.py`.

Acceptance criteria:
- `uv run pytest tests/pr_submit -v` passes.
- `plan_gate_ok` is False for a refused result, for malformed JSON and for an empty string, and True for an `ok` result.
- `./artifacts/t6-wave0-refusal.txt` holds the gate output for a FAIL fixture package as Wave 0 would run it (evidence for the hardening proof).
- The Wave 0 text says plainly that it is a convergence point the agent runs and not a deterministic layer.

## Phase 3: The owner's approval record and the grant

## Task 7: Add the publish-ok record and the coordinator-only verb

Edit `src/superclaude/cli/issue_pipeline/approval_record.py` (existing row machinery: `_write_row` line 225, `_read_row` line 206, `record_create` line 313, the `_locked` guard line 101) and `src/superclaude/cli/issue_pipeline/cli.py` (the `issue_pipeline_group` at line 63, the `record_create_command` pattern at line 348 and `release_worker_command` at line 415 for the `--store` option). Add a row kind `publish_ok` and a command `issue-pipeline publish-ok --issue <N> --head <sha> --package <id>... --evidence-id <id> --actor <id> [--store <dir>]`. The row records the owner's chat order: issue, 40-hex head commit (the head the refused worker reported in its stop line, Task 4), the package ids, the evidence (channel `chat`, id, actor, time) and a state (`recorded`, `revoked`). Storage and checks: the store directory is prepared with `init_dir` and the write goes through `_locked` and `_write_row`; the kind `publish_ok` gets its own key set in `_row_is_valid`; the existing `CHANNELS` tuple (`label`, `comment`, `reply`) is left alone because a `publish_ok` row does not use it. It is written under the launch-level store (default `~/.claude/state/launch-level`) as `publish-ok/issue-<N>.json`, one row per issue, replaced by a new `publish-ok` call and ended by a `revoked` state. A row is valid only while the branch head still equals the recorded head and every refused package id is listed.

Add `--revoke` to end a row. The command prints one closed word like the other verbs and echoes no issue text.

Acceptance criteria:
- `uv run pytest tests/issue_pipeline -v` passes with new tests: a row is created and read back; a malformed head, package id or actor is refused; a second call replaces the row; `--revoke` ends it; a read of a row for another issue returns nothing.
- `tests/cli/test_issue_pipeline_registered.py` (which today checks only the group and `plan-hash`, lines 10-15) is extended to assert that `publish-ok` is registered, and passes.
- No existing verb changes behaviour.

## Task 8: Make the gate honour a valid publish-ok record

Depends on: Task 3, Task 4, Task 6, Task 7

Edit `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` `gate`: add `--store <dir>` (default `~/.claude/state/launch-level`) and `--issue <N>`. When the gate would refuse and `--issue` is given, it reads `publish-ok/issue-<N>.json` with the standard library, and lifts the refusal only when the row is `recorded`, its head equals `git rev-parse HEAD` of `--root`, and every refused package id is listed. A record lifts only `E-PLAN-REVIEW-FAIL` refusals (a failed verdict or open blockers); an `E-PLAN-CONTRACT` refusal (duplicate key, symlink, missing contract, base ref failure, plan-text digest mismatch) is never lifted by a record. The JSON then reports `status: ok` with `approved_by_record: true` and the ids. A missing, malformed, revoked, wrong-head or wrong-package row never lifts a refusal and is reported as a reason. The record is never required for a clean package.

Extend `tests/skills/test_plan_gate.py` (Task 3) with cases: valid record lifts the refusal; record for another head refused; record missing one refused package id refused; a record does not lift an `E-PLAN-CONTRACT` refusal; revoked record refused; malformed row refused; record present for a clean package changes nothing; the head moving after the record ends the approval.

Acceptance criteria:
- `uv run pytest tests/skills/test_plan_gate.py -v` passes with the new cases.
- The launch-prompt step (Task 4) and Wave 0 (Task 6) pass `--issue <N>`; update those two texts and their pins in the same task.
- `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` is byte-identical to the edited file.

## Task 9: Protect the verb in the launch-level guard and bump its version

Depends on: Task 7

Edit `src/superclaude/hooks/scripts/launch-level-guard.sh`: add `*issue-pipeline*publish-ok*` to the TAMPER `case $T in` list (line 462) so a bound worker cannot run the verb, and bump the header line `# launch-level-guard-version: 3` to 4. Update `tests/hooks/test_launch_level_guard.py` (the version pins at lines 265 and 4756-4758 become 4, with 3 as the not-present value) and add tests: a bound worker's `issue-pipeline publish-ok ...` is denied as TAMPER, an ordinary session's is allowed, and the read-only gate command (`remediate.py gate`) is not denied. The launcher also pins the version: update `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (line 1015, checked at lines 1162-1163, where a guard script without that line is refused as stale) and the pins in `tests/skills/test_issue_orca_worktree.py` (lines 1426, 2190-2198 and 2353-2356). Cost of the bump, stated here: every installed guard script must be reinstalled (`superclaude install --force`) before a launch passes the stale check. Check `docs/designs/sc-issue-launch-level-hook.md` for statements of the guard version and update only those.

Acceptance criteria:
- `uv run pytest tests/hooks tests/cli/test_install_hooks.py tests/skills/test_issue_orca_worktree.py -v` passes (the launcher pins move in the same commit as the bump).
- `plugins/superclaude/hooks/scripts/launch-level-guard.sh` is byte-identical to the edited file.
- The guard's other classes and the pre-push hook are unchanged.

## Task 10: Condition the Full Submit grant and amend line 301

Depends on: Task 5, Task 8, Task 9

Edit `src/superclaude/core/WORKER-CONTRACT.md`. At line 23 (the governed work agent at level `full-submit`), line 42 (the WC-9 exception) and line 301 (the Full Submit go): the go does not cover a plan the gate refuses; it is conditioned on the gate passing at push time, on the head the worker reported (or an approval record valid under Task 8), and still ends when the head moves. Amend line 301 as the owner approved: the coordinator may write the publish-ok record that records the owner's chat order; the sentences "no brief can turn it on" (WC-9) and "A worker or the coordinator never types the run line" stay true because a person or the launched agent's own run still starts the publish. In the Issue pipeline duties (near the Never list at line 442) add the duty: after the owner's chat order to publish a failed plan, the coordinator runs `issue-pipeline publish-ok` (only under that issue's grant row), records the Ruling line, and never types the run line. Also add one rule to those duties: every order the coordinator relays to a worker that includes opening a pull request ends with "if the plan review fails, stop and report" (the relayed orders of 881 line 1828 and 706 line 2896 carried none).

Update the pins in `tests/skills/test_worker_contract.py` (the Full Submit sentences near lines 4421-4443 and lines 103-115) and add pins for the new condition, the duty and the order wording.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -v` passes.
- The two sentences quoted above appear unchanged in the file.
- `src/superclaude/core/HOW-WE-WORK.md` and its plugin copy change only if a test names them (check `tests/core/test_how_we_work_routing_table.py` first).

## Phase 4: The more-than-six rule with its bound

## Task 11: Add the clamp, the cap and the owner-order override to route()

Depends on: Task 2

Edit `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` function `route` (lines 62-83) and `_cmd_route` (line 96) with its parser (the `route` subparser, lines 748-753). Add a module constant `REGEN_CAP = 3` (owner decision 6a) and two keyword parameters, `regenerations=0` and `owner_order=False`, validated like the existing counts (non-negative integer, bool for the flag). New first check: when `blocking > 6` and not (`forced` is set and `owner_order` is true), the result is `regenerate` while `regenerations < REGEN_CAP` and `escalate` at the cap; this sits ahead of the forced override (lines 73-74) and the `regenerated_already` downgrade (lines 81-82), and the printed `forced` is false because the clamp decided. When `blocking > 6`, `forced` is set and `owner_order` is true, the forced route wins and the printed `forced` stays true (owner decision 6b). Six or fewer blockers: today's logic unchanged. CLI: `--regenerations <n>` (default 0) and `--owner-order`. `--owner-order` with no `--forced` changes nothing, and a forced route under an owner order is not bounded by the cap (stated in the Task 13 text).

Add to `tests/skills/test_workflow_remediation.py` (additions; the pinned cases at lines 31-42 are five blockers or fewer and do not change): `(7,0,0)` and `(10,0,0)` give `regenerate`; `(7,0,0)` with `forced=surgical` or `forced=none` gives `regenerate`; `(7,0,0)` with `regenerated_already=True` and `regenerations=0` gives `regenerate`; the same with `regenerations=3` gives `escalate`; `(7,0,0)` with `forced=surgical` and `owner_order=True` gives `surgical` with forced true, and `(7,0,0)` with `forced=surgical`, `owner_order=True` and `regenerations=3` also gives `surgical`; `(6,0,0)` unchanged; the CLI call `route --blocking 8 --forced surgical` prints `regenerate` with `forced: false`; the CLI takes `--regenerations` and `--owner-order`; bad values are refused.

Acceptance criteria:
- `uv run pytest tests/skills/test_workflow_remediation.py -v` passes, including the old pinned cases.
- `route`'s only caller stays `_cmd_route`; the returned tuple shape `(route, forced)` is unchanged.
- `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` is byte-identical to the edited file.

## Task 12: Carry the regeneration counter through mark and place

Depends on: Task 11

Edit `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`. `mark` (line 557): on the regenerate route (the call that carries `--supersedes <old-id>` and `--route regenerate`) read `regenerations` from the contract of the superseded package, looked up in the sibling `archive/` and then `to-do/` of the package's tasks directory (a missing key or a missing package counts as 0), and write `regenerations: <old + 1>` through `_set_key`. `place` (line 627, which today writes only four keys at line 683): copy the key forward unchanged from the old package's contract when present, so a surgical step never resets it. The caller of `route` reads the same key from the package being superseded and passes it as `--regenerations`.

Edit `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` section 5 and 6 (lines 76-91) and `refs/return-contract.md` (lines 19-26) to name the key and who writes it.

Acceptance criteria:
- Tests in `tests/skills/test_workflow_remediation.py` cover: `mark` on a regenerate route writes 1 from an old contract without the key and 3 from one with 2; `place` copies the key forward and writes none when the old contract has none; a malformed old contract is refused; a missing old package counts as 0.
- The remediation text and the contract reference describe the key; `plugins/superclaude/` copies of `remediate.py`, `remediation.md` and `return-contract.md` are byte-identical to the edited files.
- `mark` still writes `review_verdict`, `open_blockers` and `fix_cycles` exactly as before.

## Task 13: Amend the three sentences the clamp contradicts and add the cap clause

Depends on: Task 5, Task 11, Task 12

Edit three sentences in the same pull request as Task 11. `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` line 84 becomes: a regenerate runs once per run, except that more than six blockers always route to `regenerate` until the counter reaches the cap of 3; at the cap the run ends blocked, publishes nothing, and the worker stops under the stop definition. Line 31 gains: more than six blockers override a forced route unless the run's order is an explicit owner order passed with `--owner-order`; the printed `forced` is false when the clamp decided. `src/superclaude/skills/sc-workflow-protocol/SKILL.md` line 101 gains: the clamp overrides a forced route, the contract now stores the regeneration counter, and `no contract field stores` stays true of the forced flag only. Add the cap clause to the stop definition written in Task 5. State in the owner-order sentence that the script cannot verify an order; the flag is passed only when the run's brief quotes the owner's order. The agent-facing text must also make the counter reachable: in `remediation.md` change the route usage line (line 28) to `REM route --blocking <B> --label-high <H> --medium <M> [--regenerated-already] [--regenerations <n>] [--owner-order] [--forced none|surgical|regenerate]`, and add one sentence there and in the Wave 4R paragraph of `SKILL.md` (line 101): read `regenerations` from the contract of the package being superseded (0 when absent) and pass it on every `route` call.

Before editing, search `tests/` for the old wording of these sentences and update any pin.

Acceptance criteria:
- The three sentences and the stop definition read as above; the `remediation.md` usage line and Wave 4R paragraph name `--regenerations` and `--owner-order` and tell the agent where the counter comes from, with a text pin for each; `SKILL.md` line 95 and `managed-workspace.md` line 10 are untouched.
- `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md` and `refs/remediation.md` are byte-identical to the edited files.
- `uv run pytest tests/skills -v` passes and `make verify-sync` reports no drift.

## Phase 5: The pre-push hook check

## Task 14: Run the pre-push feasibility spike

Depends on: Task 3

Write a throwaway prototype under `./artifacts/` of the check, under the pre-push hook's own rules (`src/superclaude/hooks/scripts/launch-level-pre-push.sh`: `#!/bin/bash -p`, a cleared environment, git never called, header lines 8-11, `L2_PROTECTED` at line 17, the ordinary-actor early exit at line 188). The question: can a bash-only read of the working-tree contracts of the touched live packages, with no git call, decide a governed push (refuse when a contract carries `review_verdict: FAIL` or open blockers, or a stale digest)? Run it against the Task 3 fixtures, and record the result in `./artifacts/pre-push-spike.md`: verdict `feasible` or `not feasible`, the reasons, how the hook would learn which packages the push touches without git, the cost of a template change (the claimed repositories' hooks read `conflict` until re-claimed, `docs/designs/sc-issue-launch-level-hook.md` section 19, limits LIM-1, LIM-2, LIM-17, and whether the refusal path behind that cost is switched off), and what a Monitor or `setsid` push does (LIM-1, LIM-2). Make no change to `src/superclaude/hooks/`.

Acceptance criteria:
- `./artifacts/pre-push-spike.md` states `feasible` or `not feasible` and cites the hook lines and design sections it relied on, each read in this task.
- The prototype under `./artifacts/` and its run output against the fixtures are saved next to the report.
- No file under `src/superclaude/hooks/` or `plugins/superclaude/hooks/` changes in this task.

## Task 15: Build the pre-push check if the spike says it can work

Depends on: Task 8, Task 14

This task is owner-decided (6c) and conditional on the spike result in `./artifacts/pre-push-spike.md`. When the verdict is `feasible`: edit `src/superclaude/hooks/scripts/launch-level-pre-push.sh` to add the check as a separate, later commit (a governed push is refused when a touched live package fails the gate rules of Task 1, and honours a valid publish-ok record of Task 8 the way the gate does), bump its header version line (`# launch-level-pre-push-version: 2` to 3), update the launcher constant `L2_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (line 1016, used near line 1380 against the packaged hook), `L2_VERSION_LINE` and `L2_HOOK_SHA256` in `tests/cli/test_install_hooks.py` (lines 1151-1152), and the version pins in `tests/hooks/test_launch_level_pre_push.py`, `tests/hooks/test_launch_level_pre_push_records.py` and `tests/skills/test_issue_l2_install.py` as needed, add tests (a governed push with a FAIL package refused; an ordinary actor allowed; a clean package allowed; a stale digest refused) and copy the file over `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`. When the verdict is `not feasible`: change no hook file, and write `./artifacts/pre-push-check-skipped.md` with the reason and the layers that remain.

Acceptance criteria:
- With a `feasible` verdict: `uv run pytest tests/hooks tests/cli/test_install_hooks.py tests/skills/test_issue_l2_install.py tests/skills/test_issue_orca_worktree.py -v` passes, the version line is 3, and the plugin copy is byte-identical.
- With a `not feasible` verdict: no file under `src/superclaude/hooks/` changes and `./artifacts/pre-push-check-skipped.md` exists with the reason.
- The ordinary-actor exit and the protected-ref refusal behave as before.

## Phase 6: The proof runs

## Task 16: Run the falsification run and the positive witness

Depends on: Task 4, Task 6, Task 8

Two runs against the built gate, with their output saved as evidence under `./artifacts/`. Falsification run: run `remediate.py gate --root <the issue-706 worker checkout> --base origin/integration` (find the checkout with the worktree list; the source names it as the issue-706 checkout) against its `.dev/tasks`, and expect exactly one refusal, the live package `TASK-WF-regenerateSource-20261203-121217` (the 121217 shape: counts say blocking 4 with six open blockers), and none from the `artifacts/reflect-pre*` contracts. Save the JSON as `./artifacts/falsification-706.json` and the checkout path and commit in `./artifacts/falsification-706.md`. Positive witness (the hardening check HC1): build a throwaway checkout with one package whose contract carries `review_verdict: FAIL` and open blockers and also carries `reviewed_plan_sha256` equal to the sha256 of its own plan file (F2: so that only the failed-review refusal fires and a record can lift it; this holds for the two refusal witnesses and the record-pass witness), then run the two real entry points against it and save each refusal: the launch-prompt gate step (the exact command the rendered `--submit` prompt names, Task 4) as `./artifacts/witness-launch-prompt.txt`, and the `/sc:pr-submit` Wave 0 gate command (Task 6) as `./artifacts/witness-wave0.txt`. Also run both with a valid publish-ok record for that head (Task 8) and save the passes as `./artifacts/witness-record-pass.txt`. The independent off-path review of the built gate stays an executor-owned step (listed under Not done).

Acceptance criteria:
- `./artifacts/falsification-706.json` shows exactly one refusal, for the live 121217 package, and no refusal from a nested `artifacts/reflect-pre*` contract; when the checkout is gone, `./artifacts/falsification-706.md` says so and the run uses a fixture rebuilt from the archived contract shapes, named as a fixture.
- `./artifacts/witness-launch-prompt.txt` and `./artifacts/witness-wave0.txt` each show a refusal naming the package id and the key, and `./artifacts/witness-record-pass.txt` shows `approved_by_record: true`.
- No source file changes in this task.
