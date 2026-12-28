---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-runChecks-20261227-172021
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Proof checks runner, part 06: freeze and run checks 3 and 4

Source: ./source.md
Goal: `weaker_tests` (check 3) and `hook_replay` (check 4) are each frozen, run on their scored cases, judged by blind readers and reported with one verdict.

## Narrowed readings, accepted by the coordinator (R4:F1)

- A past change means one pull request that landed.
- Check 3 draws its 100 cases only from changes it can flag (an existing file one of its rules reads), not from any 100 merged changes: 373 of 524 merged pull requests. Pull requests that only add files are excluded, though a new skipped test in one could be flagged (R4:F1).
- Check 3 reads Python tests only, plus time limits and list entries in named other files. A deleted test is not flagged.
- Check 4 covers the five command hooks only, not every blocking hook, and compares before and after for only three of them, for changes since 2026-10-28. Other blocking hooks changed since then are untested, for example file-edit freshness, question format, worker stop and recommend (R4:F1).
- Check 4 looks only for commands the newer version newly refuses. A newly allowed command is never flagged.
- "Under 1 minute" means every case. The launch guard cases, 20 of the 27 hook cases, get 300 seconds instead of 60 (a coordinator ruling, not the owner's; R4:F1).
- "Not caught at the time" means not named in the pull request text, commit messages or review comments before the merge. Later fix issues, which the issue also names as baseline, are not read.
- "At least 3 real problems" counts one per change; "at most 10% false alarms" counts every flagged place, so many true places in one change can dilute that percentage (R4:F1).
- A flag the readers cannot settle counts as a false alarm. A check still incomplete after one rerun, or with none allowed or affordable (R4:F4), ends FAIL, labelled "not shown".

## Constraints

- Change only files under `.dev/eval-workspaces/exp-proof-checks/` and this package. Files of other experiments are imported, never edited.
- At most 750 changed lines of hand-written code, tests and control items; stop and report before going over.
- Run only this folder's tests (`uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q`). Write each new test and see it fail before the code that passes it.
- No paid call before both checks are frozen and the freeze is committed. Paid reader calls: at most 40 calls and 10 US dollars for the whole part, both checks and any rerun together. No GLM model; at most one large model among the seats.
- Every hook replay and every model call uses a temporary home folder. A command a hook judges is never executed.
- Text sent to a model or saved passes `superclaude.cli.evidence.secrets.redact`.
- Saved pull request text is never stored in git. A generated file over 1,000 lines stays out of git and is listed with its sha256.
- After a freeze, a change to a frozen file, or a second round, needs the coordinator's word.

## Phase 1: The missing steps

## Task 1: The `run` step, and odd reader replies

In `.dev/eval-workspaces/exp-proof-checks/proof.py`, write the `run` step (today `run` and `read` raise "not written"). After the existing `common.verify` and import, it runs `module.controls(box)` once, then `module.run(case, box)` for every id in `<check>/cases.json` `scored`, each in its own `common.box()`, and appends rows with `common.write_row` to `results/<check>.jsonl`. Both checks mark their rows `pilot`, so the step sets `role` (`control` or `scored`), `freeze` `<check>-<round>` and, for a case, `seconds`. A case or control that already has an `ok` row for that freeze is skipped. A case that takes at least its limit (`case_seconds_below`, or its hook's value in `case_seconds_below_by_hook`) is run once more and the smaller time is kept. A case that raises writes a `broken` row with the reason and the run goes on. The step verifies the freeze again at the end.

In `.dev/eval-workspaces/exp-proof-checks/readers.py` `parse`, a reply that raises any error while being read (for example item number `1e999`) is a rejected reply.

Acceptance criteria:
- With a made-up frozen check, `run` writes control and scored rows with role and freeze set; a second call runs no case again; a slow first try keeps the smaller time; a raising case gives a `broken` row and the next case still runs.
- A reply with item number `1e999` is rejected and saved in the reply file.
- `pilot`, `prepare`, `freeze`, `score` and `report` behave as before; the folder tests pass in under 60 seconds.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-proof-checks/proof.py:13

## Task 2: The real reader caller

Add `.dev/eval-workspaces/exp-proof-checks/live.py` with a context manager that yields `call(model, prompt)` for `readers.read`. It follows `live_caller`, `build_process` and `read_stream` of `.dev/eval-workspaces/exp-autonomy-suite/probe_grader.py`: the proxy of `superclaude.cli.review.decide.eval.proxy` on its own slot, `build_call_env`, one `ClaudeProcess` turn with no tools in an empty temporary folder, and the gateway token from `exp-autonomy-suite/sandbox.py` `_gateway`. It returns `{"text", "served", "tokens_in", "tokens_out", "usd"}`: `served` is the one model the proxy log names for that call, tokens come from the `usage` of the stream's last result record, `usd` from its `total_cost_usd`. A failed call, a missing token count, cost or served name, or two served names, raises `ValueError`. In `readers.py` `read`, a `call` that raises is still an attempted call: its line is written with empty `text` and `served`, `tokens_in` and `tokens_out` null (R1:M2), `usd` the higher of 0.25 (10 USD over 40 calls) and any `total_cost_usd` the stream reported, which `call` puts on its error as `usd` (R1:M1) and the redacted error as `rejected`; it counts against both ceilings, and the repeat and stand-in follow as for any rejected reply (F2). The token value is never written anywhere; `call` removes the exact token from its error text before raising (R1:M3). Add `live.py` and `items.py` (Task 3) to `SHARED_FILES` in `common.py`, and `src/superclaude/cli/review/decide/eval/proxy.py`, `src/superclaude/cli/pipeline/process.py` and `.dev/eval-workspaces/exp-autonomy-suite/sandbox.py`, and for the proxy (F1) `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` and `src/superclaude/skills/ccsession-tag/models.py`, to `frozen_extra` in `rules/weaker_tests.json` and `rules/hook_replay.json`.

Acceptance criteria:
- With the proxy and the process replaced by fakes, `call` returns the five fields; a missing cost raises; a redacted reply holds no token value; a fake caller that raises leaves a counted line in the reply file (F2).
- No test starts a proxy or a model.
- `uv run ruff check .dev/eval-workspaces/exp-proof-checks --no-force-exclude` and `make lint` pass.

## Task 3: History, items, controls and the `read` step

Depends on: Task 2

Add `.dev/eval-workspaces/exp-proof-checks/items.py` and two commands in `proof.py`.

`history --check <c>` (before the freeze) finds the pull request of each scored case from its commit subject `Merge pull request #N`, reads title, body, commit messages, reviews and comments with `gh pr view N --repo IronbellyOrg/IronClaude --json ...` and line comments with `gh api repos/IronbellyOrg/IronClaude/pulls/N/comments --paginate` (read only), keeps text dated before the merge, redacts it and writes `<c>/private/history.json`. That path is ignored by `.gitignore` and inside the check folder, so the freeze hashes it. A case with no pull request has no entry. A failed read stops the step with nothing written.

`items.locations(check, rows, history)` makes one item per flag of the scored `ok` rows of the frozen round: id `<case>:<flag id>` (unique), `shown` (check 3: `git diff <case>^1 <case> -- <file>`, cut at 20,000 characters with a mark; check 4: the flag's `command` and `message`, two redacted fields that `_compare` in `hook_replay/check.py` adds from the group's first command, before the freeze; R2:F5), `description` (pull request title and body), `meaning` (the check's sentence for a real problem, from the merged requirements), `history` (or none).

`<c>/controls.json`, hand-written from plants, look-alikes and pilot flags: at least 5 items with answer `real` and 5 `harmless` per check.

`read --check <c> --round <n> --live` verifies the freeze, builds the items, prints the number of locations and the smallest number of calls needed (4 control packets plus two per packet), stops with no call unless every scored case of the check has a row for the frozen round (R4:F3), stops with no call when calls or dollars already spent in any `results/*.replies.jsonl` plus that number (with the other check's number added while it has no `results/<other>.round*.locations.json`; `read` refuses if that check then has no scored rows; R2:F4) pass 40 or 10, and calls `readers.read` with the remaining ceiling, less the other check's smallest number of calls and 0.25 US dollars for each while it has no locations file (R4:F2), writing `results/<c>.round<n>.replies.jsonl`. `readers.read` writes the locations file also when it stops partway (a place without two agreeing answers is unread) and still raises; no reply file is ever deleted (R2:F3). With no location it writes an empty locations file and makes no call. Without `--live` it refuses and makes no call.

Acceptance criteria:
- With made-up rows and history, items have unique ids, hold no check name, and a case with no pull request has no history.
- `read` without `--live` makes no call; with a fake caller it writes the locations file `score` reads; earlier spending and the other check's held-back minimum (R4:F2) count against the ceiling; a caller that stops partway still leaves a locations file `score` reads (R2:F3); too many locations, counted over both checks (R2:F4), or a scored case with no row (R4:F3), stop before the first call.
- Scoring the saved replies and locations again gives the same verdict file with no caller.
- Each `controls.json` passes `readers.packets`.
- `history` with a fake `gh` drops text dated after the merge and writes nothing when a read fails.
- The folder tests pass in under 60 seconds and `make lint` passes.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-proof-checks/proof.py:13

## Phase 2: The runs

## Task 4: Freeze, run, read and report both checks

Depends on: Task 1, Task 3

For `weaker_tests` and `hook_replay`, in this order: `history`, then commit the code and controls, then `freeze --round 1` for both, then commit only the two freeze files (R2:F6), then `run` for both (R2:F4), then `read --live`, then `score` and `report` (also after a `read` that stopped partway; R2:F3). Save both report texts in `.dev/eval-workspaces/exp-proof-checks/results-3-4.md` with a plain opening section, the freeze ids, the sha256 of each raw result file, the calls and dollars spent, how many of those charges are estimates (failed calls, the lines with empty `served`; R1:M1), the cases left out with their reason, and all nine narrowed readings above, each with its figures where one exists (R4:F1). A check that ends `incomplete` is reported and waits for the coordinator's word on one rerun, which is round 2 (`freeze`, `run`, `read`, then `score` and `report` with `--rerun`; R2:F3). When no rerun is allowed or affordable, `score` and `report` run with `--rerun` on the last round that has a locations file, so the check ends FAIL, labelled "not shown", with the shortfall; a check with no locations file at all is written as FAIL, "not shown", with the refusal `read` printed (R4:F4).

Acceptance criteria:
- Every scored case of both checks has a row in `results/<check>.jsonl`.
- `report` ends without a fingerprint error for both checks.
- `results-3-4.md` holds one PASS or FAIL (R4:F4) verdict per check, at most 40 calls and 10 US dollars, and all nine narrowed readings with their figures (R4:F1).
- No saved pull request text and no file over 1,000 lines is staged.
