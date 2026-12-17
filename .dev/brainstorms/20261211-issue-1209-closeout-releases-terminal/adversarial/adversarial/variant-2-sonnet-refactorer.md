# Spec: closeout releases the finished worker's terminal

Line numbers below are from the current checkout (base b0de334c1, after #1088 and #1053) and must be re-checked when the change is built.

## Decisions taken as given (owner decided; do not reopen)

- D1. Closeout owns the release on the `done` path. The coordinator releases only a terminal that closeout kept, before a hand-back round (owner standing order of 2026-12-04; issue-summary "Decided for this work (iteration 4)").
- D2. The Orca verb is `worker-release`. Never `terminal close`, `worker-stop` or `worker-abandon`, and never the plan verb `release-worker` (`src/superclaude/cli/issue_pipeline/cli.py:201`).
- D3. Conditions: done verdict, merged pull request, no hand-back pending. `not_done`, `unclear_escalate`, an escalated item and an unmerged pull request keep the terminal, and the result block says why.
- D4. The step is safe when the terminal is already gone.
- D5. It goes before the task settling only if one throwaway release on a test Run shows that release flips the Task. That check is UNVERIFIED until run.
- D6. Built on the two-item base of #1088 (`ISSUE`, `TASK`); O9 and "Terminal settlement" change in the same pull request; the tests that pin the old wording change with them.
- D7. `.claude/scheduled_tasks.lock` is never whitelisted (#881); REQ-1209005 is a live check, not a code change to `scripts/worktree_cleanup.py`.

Design stance for this spec: the smallest transformation that moves the duty without disturbing what already passes. `cmd_task` and `cmd_check` stay behaviourally unchanged, so the large existing test surface for them stays green untouched. The new duty is one new subcommand plus one new result field.

## Functional requirements

**FR-1 (pure extraction, no behaviour change).** Move the two shared gates of `cmd_task` into helpers in `settle.sh`: the merged check (`gh pr view "$PR" --repo "$GH_REPO" --json mergedAt`, current lines 1190-1194) and the Orca run check (`command -v orca`, `run-current --json`, current lines 1197-1201). `cmd_task` calls the helpers and prints exactly the same tokens (`task_lookup_failed`, `not_merged`, `no_orca`, `no_orca_run`). The existing task tests pass with no edit. This is the only edit to `cmd_task`. Reason: avoids a second copy of two gates that must stay identical.

**FR-2 (new subcommand).** Add `cmd_terminal` and the dispatcher line `terminal) cmd_terminal "$@" ;;` beside `task)` (current main, lines 1259-1265), and add it to the usage text at line 1256 and the header (Usage lines 14-18, Writes lines 40-41, Output lines 30-36). Usage:

`settle.sh terminal <PR> [--dispatch ID] [--issue-done] [--handback-open] [--match M]`

Flags use the existing `once`, `need_value` and `setfail usage` helpers. `ID` must match `^[A-Za-z0-9_.-]+$`, else `SETTLE_FAIL usage`.

**FR-3 (gate order, no Orca call before the last gate).** `cmd_terminal` decides in this fixed order and stops at the first that applies, printing one `TERMINAL kept` line:
1. `--match differs` gives `why=merge_differs`.
2. no `--issue-done` gives `why=not_done`.
3. `--handback-open` gives `why=handback_open`.
4. no `--dispatch` gives `why=no_dispatch`.
5. the pull request has an empty `mergedAt` gives `why=not_merged`; an unreadable pull request gives `why=lookup_failed` (FR-1 helper, mapped).
6. no `orca` on the path gives `why=no_orca`; no bound Run gives `why=no_orca_run`.

Steps 1-4 make no `gh` and no `orca` call. Missing `--issue-done` always keeps (fail closed).

**FR-4 (lookup).** One `orca orchestration worker-list --json`, no `--run` (same call shape as `cmd_task` line 1206). Select the rows with `.dispatchId == <ID>`. Exactly one row is required: zero or several give `kept why=identity_uncertain` (the contract's own word; never "first row" as `cmd_task` does). A failed or non-JSON read gives `kept why=lookup_failed`.

**FR-5 (decide on the row, then release).** From the one row read `terminalState` and `projection.nextAction.kind` (the fields the Terminal settlement paragraph already names, `WORKER-CONTRACT.md:461`):
- `terminalState` is `released`: print `TERMINAL already_gone dispatch=<ID>`; no release call.
- `terminalState` is `reclaimable` and `nextAction.kind` is `release`: run `orca orchestration worker-release --dispatch <ID> --json` once. No other flag.
- any other row (`active`, `retained`, `release_pending`, `release_unknown`, or `reclaimable` without a `release` action) gives `kept why=not_releasable`, except `release_pending`, which gives `kept why=release_pending`.

The script never parses the release answer. It uses only the exit code and a read-back:
- exit 1 (Orca's only failing code, `release_unknown`): `TERMINAL failed dispatch=<ID> why=release_unknown`.
- any other non-zero exit: `failed ... why=release_failed`.
- exit 0: one more `worker-list --json`, same row. `released` gives `TERMINAL released dispatch=<ID>`; `release_pending` gives `kept why=release_pending`; `retained` gives `kept why=not_releasable`; anything else, or a row that cannot be read, gives `failed why=release_failed`.

**FR-6 (line shape and exit).** One stdout line, details to stderr:
`TERMINAL <state> [dispatch=<ID>] [why=<token>]`
- `<state>` is one of `released`, `already_gone`, `kept`, `failed`.
- `why=` appears on `kept` and `failed` only. `dispatch=` is omitted only when `--dispatch` was not given.
- Closed `why` sets: `kept`: `not_done`, `handback_open`, `no_dispatch`, `merge_differs`, `not_merged`, `no_orca`, `no_orca_run`, `identity_uncertain`, `lookup_failed`, `not_releasable`, `release_pending`; `failed`: `release_unknown`, `release_failed`.
- Exit 0 for `released`, `already_gone`, `kept`; exit 1 for `failed`; exit 2 with `SETTLE_FAIL usage` for bad arguments.

**FR-7 (allowed Orca verbs).** `settle.sh` may call exactly: `run-current`, `worker-list`, `task-list`, `task-update`, `worker-release`. `worker-release` appears once in the file and only inside `cmd_terminal`. `worker-stop`, `worker-abandon`, `orchestration send`, `terminal close`, `--issue`, `--pr` and `--agent` never appear.

**FR-8 (skill call order).** In `SKILL.md` wave 2 add step **(e) Terminal**, after the audit (d) and before wave 3: `settle.sh terminal <PR> [--dispatch <id>] [--issue-done] [--handback-open] --match <M>`.
- Pass `--issue-done` exactly as step (c) defines it.
- Pass `--handback-open` exactly when the `ISSUE` line is `settled how=left_open` or the `audit` is `flagged`.
- Always run (e), also for not-done outcomes, so the block always says why a terminal was kept. It is skipped, and the field set to `null`, only on a stop.
- Why after (d): the audit decides "no hand-back pending", and only the audit's result is known after (d).
- If the throwaway release (D5) shows that release flips the Task, the only change is to move (d) and (e) ahead of (c). No script and no token changes.

**FR-9 (live check, REQ-1209005, once).** On a test Run: run the throwaway `worker-release` on a settled Dispatch, then record in the pull request (a) whether the Task status changed, (b) whether `.claude/scheduled_tasks.lock` is gone from the worktree, and (c) that `worktree_cleanup.py` archive and retire then pass. No automation; the result decides D5.

## Answers to the seed brief's open questions

1. **Handle for "the finished worker's terminal".** The caller passes `--dispatch <id>` (closeout already takes it); the script matches exactly one `worker-list` row by `dispatchId`. Several or no rows keep the terminal, because a wrong release is worse than a kept one.
2. **How closeout learns "no hand-back pending" and "merged".** Merged is read by the script (`mergedAt`, FR-3). No hand-back is the skill's two existing facts, passed as flags: `--issue-done` and the absence of `--handback-open` (left_open or a flagged audit). Reason: these are the same values the `ISSUE` and `audit` lines already print, so nothing new is judged.
   The terminal line does not count as an item line. `check` still reads only `ISSUE` and `TASK` and does not receive the terminal line.
3. **Does release send the Task back to ready?** Unknown (UNVERIFIED). Default order is after the task settling; one throwaway release (FR-9) decides, and the flip is a text-order change only (FR-8).
4. **Where the step lives.** A new `terminal` subcommand called by the skill, not inside `task`. Reason: `task` keeps its one-line contract and its tests, and the order against task settling becomes a one-line text edit.
5. **Terminal line and allowed values.** `closeout.terminal` with `status` (`released`, `already_gone`, `kept`, `failed`, `null`), `detail` (the token), `dispatch`, `sentence` (below). Reason: mirrors `closeout.task`, so readers learn nothing new.
6. **Coordinator-run versus worker-run closeout.** The command already says it is for a person or the orchestrator, never a worker (`closeout.md:19`), and the contract keeps it on the never-as-worker list (`WORKER-CONTRACT.md:456`). So closeout never runs inside the terminal it releases; no self-release guard is added. Reason: the guard would need an unverified own-handle value.

## Result block and check contract

**`refs/result.md`.** Add one row to the fields table (after `closeout.task`, line 20): `closeout.terminal` | `status`, `detail`, `dispatch`, `sentence`.
- `status` is `released`, `already_gone`, `kept`, `failed` or `null`.
- `detail` is the `why` token (`null` for `released` and `already_gone`).
- `dispatch` is the `dispatch=` value, else `null`.
- `sentence` is the fixed sentence of the token (below) for `kept` and `failed`, else `null`.
- The terminal is not an item. It adds no `escalations` entry, never turns `complete` into `partial`, and `stopped` prints all four fields as `null`. Say this in the paragraph that already says it for `audit` (line 26). A `failed` line is shown in the block and handed to the coordinator, but still does not change `status`.

**`templates/result.md`.** Add after the `task:` group (line 26) a `terminal:` group with the four keys. `test_result_template_holds_every_field_and_parses` (line 3919) gets the new key in its `nested` and `wanted` sets.

**`refs/settle.md`.** Add the `TERMINAL` row to the line-shape table (line 24) and a new section "The terminal step" with the closed state and token sets and one sentence per token. The sentence table rows use the first cell `terminal`, not `issue|task|both|any`. Reason: `cmd_check` (lines 136-137) builds its known-`why` set from those four first cells, and `test_check_knows_every_why_token_of_the_reference` pins exactly 16 tokens. Using `terminal` leaves both untouched.

**`cmd_check`.** No change. It still loops over `ISSUE` and `TASK` only (line 138) and ignores other lines, so a `TERMINAL` line on stdin is harmless. `SKILL.md` wave 3 still says the two item lines go to `check`.

## Contract and rule wording

The same sentence goes into `SKILL.md` (replacing line 118) and `closeout.md` (replacing line 75). The test at `tests/commands/test_closeout_command.py:131-140` requires the two Will Not lists to be equal.

> Release, stop, abandon or message a worker or its Dispatch, except the one release in `settle.sh terminal`: after a closeout that settled the issue as done, with a merged pull request and no hand-back pending, it calls Orca's `worker-release` once for the Dispatch it was given, under the owner's standing order of 2026-12-04 (O9 of `WORKER-CONTRACT.md`). Never `worker-stop`, `worker-abandon`, the terminal close command or a message.

The orca-scope rule (`SKILL.md:124`, `closeout.md:81`) becomes: "Pass an Orca link flag, or call `orca` anywhere but in `settle.sh task` and `settle.sh terminal`." Add one Will Do bullet in both files, in the same words: "Release the finished worker's terminal once, only on a done closeout, and report it." Edit the command's opening paragraph and `SKILL.md`'s numbered list of items only to say the terminal is a reported step, not a third item. Update the `Files of this skill` row for `settle.sh`.

**`WORKER-CONTRACT.md` O9 (line 326), new text.** Keep every phrase the O9 test pins (`test_worker_contract.py:4585-4595`), so the test edit stays small:

> 2026-12-04 (O9): the owner asked that ending the finished worker's terminal be part of `/sc:closeout`, not a coordinator habit. After a closeout that settled the issue as done, with a merged pull request and no hand-back pending, `/sc:closeout` itself ends the finished worker's terminal by Orca's release operation (`settle.sh terminal`), and the coordinator tells the owner in one line per pull request, with no separate yes for each terminal. The coordinator releases only a terminal that closeout kept, before a hand-back round, or on the person's own order. It never uses the terminal close command, any other closeout result leaves the terminal as it is, and the order is the exception named in the opening sentence of the Post-merge finish duty.

**Terminal settlement (line 461), exact edits** (it is one very long paragraph; change the minimum):
- Insert at the start: "Closeout owns the release on the done path: `/sc:closeout` runs `settle.sh terminal` for the Dispatch it was given and reports `closeout.terminal`. The coordinator reads that field instead of releasing the same Dispatch again."
- Keep `without asking, and tells the owner afterwards in one line per pull request` (pinned at line 5479). The coordinator's own release applies to the other recorded Dispatches of the issue (a retry that Orca starts as a new Task), to a terminal closeout kept with `release_pending` or `not_releasable` once a later read makes it releasable, and to the person's own release order.
- Map the closeout token to the existing mark. `released` or `already_gone` give `terminal-released` after the coordinator's own read-back. `failed` gives `terminal-retained` with `release-failed`. `kept why=handback_open` gives `handback-open`. The remaining `kept` tokens give `not-releasable`, except `identity_uncertain`, which gives `identity-uncertain`. The six retained codes do not change.
- Replace "`/sc:closeout` stays on the never-as-worker list for this duty" with "`/sc:closeout` stays on the never-as-worker list: a worker never runs it, so it never releases its own terminal."
- Post-merge finish (line 456) opening sentence adds "and the terminal release that `/sc:closeout` makes under the same standing order".
- The Never entry (line 471) ends: "release a worker terminal except under the standing order of the Terminal settlement sub-bullet, through `/sc:closeout`, or on the person's own order".

## Test plan

Fake Orca extension (`tests/skills/test_closeout_protocol.py`, the script at lines 340-381): add a `worker-release` verb that sets the row's `terminalState` to `released` unless `state["release_noop"]`, exits with `state["release_exit"]`, and a `worker-list` row that carries `terminalState` and `projection.nextAction.kind`.

`tests/skills/test_closeout_protocol.py`
- `test_terminal_closes_on_done`: `--issue-done --dispatch ctx_1`, row `reclaimable` and `release`: one line `TERMINAL released dispatch=ctx_1`, exit 0, the recorded Orca calls are `run-current`, `worker-list`, `worker-release --dispatch ctx_1 --json`, `worker-list`, in that order.
- `test_terminal_keeps_on_not_done`: no `--issue-done`: `TERMINAL kept dispatch=ctx_1 why=not_done`, no `gh` call, no Orca call.
- `test_terminal_keeps_on_hand_back_pending`: `--issue-done --handback-open` gives `why=handback_open`, no Orca call.
- `test_terminal_keeps_when_pull_request_not_merged`: empty `mergedAt` gives `why=not_merged`, no Orca call.
- `test_terminal_already_gone`: row `released` gives `TERMINAL already_gone`, exit 0, no `worker-release` call.
- `test_terminal_without_orca` and `test_terminal_with_no_run`: `kept why=no_orca` and `kept why=no_orca_run`, exit 0.
- `test_terminal_release_unknown`: `release_exit` 1 gives `failed why=release_unknown`, exit 1.
- `test_terminal_release_failed_when_readback_not_released`: exit 0 with `release_noop` gives `failed why=release_failed`.
- `test_terminal_identity_uncertain_on_zero_or_several_rows` (parametrized) and `test_terminal_not_releasable_rows` (parametrized `active`, `retained`, `reclaimable` without `release`).
- `test_terminal_match_differs_first`: `--match differs` gives `kept why=merge_differs` before any other check.
- `test_check_ignores_a_terminal_line`: the good lines plus a `TERMINAL` line (and one malformed `TERMINAL` line) still give `CHECK ok`.
- `test_task_step_still_calls_only_four_verbs`: the existing assertion at line 3346 stays and now guards FR-1.
- Edit `test_settle_script_source_scan` (line 1433) and `NEVER_IN_A_SCRIPT` (line 4137): remove `worker-release` from both; keep `worker-stop`, `worker-abandon`, `orchestration send`. Add `test_worker_release_appears_once_and_only_in_cmd_terminal`, which slices `cmd_task` and asserts its text holds no `worker-release`.
- Keep line 4195 as it is: that full run calls `task` only, so it stays valid. Add `test_a_full_run_with_the_terminal_step_writes_one_note_one_close_one_task_update_and_one_release`.
- Edit `test_result_template_holds_every_field_and_parses` (line 3919) and add `test_terminal_tokens_are_in_the_reference_with_one_sentence_each`.
- Add `test_skill_wave_2_step_e_passes_the_two_flags` and `test_will_not_do_names_the_one_release_exception` (SKILL.md text, including the line-124 wording).
- Add `test_cleanup_script_does_not_whitelist_the_lock_file`: `scheduled_tasks.lock` is not in `scripts/worktree_cleanup.py`.

`tests/commands/test_closeout_command.py`: the existing equality test (lines 131-140) now guards the identical wording; add `test_command_will_not_has_the_narrowed_release_rule`. Run `make build-plugin` if the plugin mirror test (line 151) fails, then `make sync-dev` and `make verify-sync`.

`tests/skills/test_worker_contract.py`: update the O9 tuple (lines 4585-4595) by adding the two new phrases ("`/sc:closeout` itself ends", "only a terminal that closeout kept") and keep the rest; add one pin each for the new first sentence of Terminal settlement, the token mapping sentence and the replaced never-as-worker clause. Pins quoting removed text, if any, are changed with their sentence.

## Risks and edge cases

- **The release order is UNVERIFIED.** If release flips the Task and the order moves, step (c) after (e) must still find the row; the released row stays in `worker-list` (help: the archive is preserved), but the live check must confirm it.
- **`worker-release` needs a settled Dispatch.** If Orca treats a Dispatch as settled only after the Task is completed, the default order (after (c)) is right; if the reverse, FR-8's flip applies. The live check records which.
- **Field names.** `terminalState` and `projection.nextAction.kind` come from the contract text, not from a real call by this spec. If a live row lacks them, the step keeps (`not_releasable`) and never releases: the safe direction. The live check confirms them.
- **Coordinator and closeout disagree.** Both may try one Dispatch. The coordinator reads `closeout.terminal` first and reads before it releases (existing "reads first and never releases a row twice"); release is idempotent anyway.
- **Hand-back round uses the same agent.** The not-done path instruction goes to the idle agent in that terminal (`WORKER-CONTRACT.md:459`), which is why `not_done` and `handback_open` must keep it.
- **Several Dispatches for one issue.** Closeout releases only the one it was given. The coordinator keeps the rest.
- **`failed` leaves `status: complete`.** Deliberate: the terminal is not an item. The coordinator turns `failed` into `release-failed` and tells the owner once.
- **Zero rows.** A worktree whose Dispatch row is gone is `kept why=identity_uncertain`, not `already_gone`; only a row that says `released` is "gone".
- **Documentation drift.** `docs/designs/sc-closeout.md` and `PROVENANCE.md` may state the old rule; grep them and change only a sentence that contradicts the new rule. #1053 and #869 edit neighbouring text; rebase onto the base before the final push.
- **Installed primitives** must not name `src/superclaude/` paths; use `~/.claude/...` paths.

## Out of scope

- Any change to `scripts/worktree_cleanup.py`, including a whitelist for the lock file (#881).
- Starting, stopping, abandoning or messaging a worker; `terminal close`; the plan verb `release-worker`.
- A title-based worker lookup, a self-release guard, retry loops for a failed release, or any new Orca flag.
- Releasing more than the one Dispatch given; coordinator cleanup (`/sc:worktrees`) steps.
- Changing `settle.sh check`, the item set, or `closeout.status` meaning.
- Automating the live check (FR-9).
