---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261224-060235
version: "1"
priority: High
created_date: "2026-12-24"
---

# Make Decide's multi-step runs work, proving which model answered

Source: ./source.md
Goal: Every helper request is tagged in the proxy log, the multi-step runs finish with a served model for each call, and `quick-t3`, `standard` and `deep` are on, each after its own real run.

## Constraints

- Files that may change: `src/superclaude/cli/review/decide/**`, `src/superclaude/cli/asks/decision_*.py`, `src/superclaude/cli/asks/decide_commands.py`, `src/superclaude/skills/sc-decide-protocol/**`, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, `src/superclaude/agents/decide-*.md`, `src/superclaude/commands/decide.md`, `docs/reference/decision-ledger.md`, `docs/reference/model-aliases.md`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `src/superclaude/skills/ccsession-tag/README.md`, and the tests of these files.
- The side-by-side trial is no longer wanted (owner, 2026-12-24, through the coordinator). `SHADOW_ENABLED_DEFAULT` stays `False`; no trial code is deleted or changed, and the trial section of `refs/watch.md` stays as it is.
- Live answering is on through issue 1685, which edits `_rule` in `src/superclaude/cli/asks/decision_decide.py`. This work does not touch `_rule`, `_pick` or live answering.
- The proxy's existing `REQUEST`, `RESPONSE`, `TIER` and `STAND-IN` log lines stay byte for byte.
- Nothing is installed on this machine before the study of issue 1402 has ended: no `superclaude install` and no copy into `~/.claude`. `make sync-dev`, which writes only inside the checkout, is allowed.
- The executor makes no paid or live model call and no GitHub write. The coordinator does the real runs, pushes and pull requests.
- No GLM model answers any test run. No large model holds two seats in a test.
- No secret is printed or written to a file.
- Merge order: the Phase 1 change merges on its own. Phase 2 merges only after the id proof: one real run by the coordinator, with a helper that reads a file and starts a second helper that reads a file, where the id the session got, the `agent-<id>.jsonl` name and every `agent=` value in the proxy log agree and every request has a line. The proof means "reported by the gateway", no more. The executor stops after Task 1 and reports, so Phase 1 can merge and the proof can run; Task 2 merges only with the proof note in `./artifacts/`. Phase 4 merges only as a whole, after the real runs, and needs issue 1717 merged, the study of issue 1402 ended and an install.
- Python runs through `uv`. After a change under `src/superclaude/{skills,agents,commands}`, `make sync-dev` and `make verify-sync` pass.

## Phase 1: Every helper request is tagged

## Task 1: Write one AGENT log line per answered helper request

In `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` write one new line in `_stream` (about line 1088, the one place both `_proxy` and `_forward_tier` send a reply through), after the `RESPONSE` line: `AGENT asked=<name|-> agent=<id> served=<model|unknown>`. Write it only when the `x-claude-code-agent-id` header is not blank, the status is below 400, and the request path without its query ends in `/v1/messages`. `asked` is the model name as the request named it, without `[1m]`; `_post` keeps it on the handler and resets it for each request. Clean `asked` and `agent` with the two expressions now in `_forward_stand_in` (lines 736-738), moved into one helper both use. `served` is what `_stream` read, without whitespace, at most 128 characters, else `unknown`. Raise the log limit (line 172) from 5 MB to 10 MB and add the line to `docs/reference/model-aliases.md` (after about line 264). Approving this plan approves the README edit (`source.md` asks for the coordinator's yes): update the 5 MB statements in `src/superclaude/skills/ccsession-tag/README.md` (about lines 756 and 846) only if that approval covers it, else skip it. In `src/superclaude/cli/review/decide/pipeline/quick.py`, `_proxy_slice` (lines 325-350) also keeps the `AGENT` lines.

Acceptance criteria:
- Tests in `tests/unit/test_ccsession_tiers.py` show one line for a tier, a named, a native and a stand-in request that carries the header; none without the header, for a token count or for a 4xx reply; three requests of one agent give three lines; an unsafe header or model name is cleaned and cannot produce `REQUEST alias=` or `RESPONSE backend served model=`; after a tier switched models the line names the model that answered.
- The rotation test in that file uses the 10 MB limit and writes enough to rotate.
- The existing log lines are unchanged, and the readers of them need no edit: `src/superclaude/cli/review/decide/eval/evidence.py:56-57`, `src/superclaude/cli/review/grader_eval/validity.py:27-29`, `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:620-622` and `pipeline/models.py:59-60`. `tests/review/decide` and `tests/skills/test_allowed_files_eval.py` pass.
- A test in `tests/review/decide/test_quick_pipeline.py` shows the saved log slice keeps an `AGENT` line.
- Start state: none, launch path unchanged: src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:1127

## Phase 2: Code reads the proof by agent id

## Task 2: Decide the served model from the agent's own lines

Depends on: Task 1

Add `served(log_text, agent_id, requested_model, picker_id)` to `src/superclaude/cli/review/decide/pipeline/models.py`. It takes every `AGENT asked=<name> agent=<id> served=<model>` line whose id equals `agent_id` exactly. The expected model is `requested_model`; when that equals `picker_id` (how `pipeline/quick.py:181` says no single model was asked for) it is the first known served model. Names compare with `_same_model`. In `pipeline/quick.py`, `_transcript` also returns the id from the file name `agent-<id>.jsonl`; a new `measure_agent(agent_id, picker_id, requested_model)` gives tokens, seconds and evidence, and `measure` (the quick path, caller `_close_call` near line 417) uses it. With no transcript, a call whose id the session passes still takes its evidence and log slice from the log, without tokens or seconds; on the quick path the id comes from the transcript file name, so that call stays `unknown`. The log slice becomes the lines holding ` agent=<id> ` from the log and its `.1` copy, with no time window. The log path follows `GW_PROXY_LOGFILE`, then `XDG_CACHE_HOME`, then `~/.cache`. An id outside `[A-Za-z0-9_-]{1,64}` is refused. `read_served` stays for the eval's test call (`eval/decide_arm.py`, `_smoke`, about line 581).

Acceptance criteria:
- With no line for the id: status `unknown`, proof `none`, no served model, and no fallback to the old rule.
- With any known model that is not the expected one: `substituted`, proof `gateway`, that model.
- Else with any `served=unknown`: `unknown`, proof `none`. Else: `served`, proof `gateway`.
- Tests in `tests/review/decide/test_models_writer.py` and `test_quick_pipeline.py` cover each row, two agents with mixed lines that are both `served`, an agent with three requests, and `haiku` as picker answered by a model with another name.
- `tests/review/decide/test_decide_arm.py` passes: a seat row still needs proof `gateway` (`eval/decide_arm.py:624-640`), so fake proxy logs used for quick cells carry `AGENT` lines.

## Task 3: Pass the agent id from the session: ledger, test calls and skill text

Depends on: Task 2

In `pipeline/models.py`, `models-ledger finish --agent-id <id>` (parser near lines 593-604) replaces `--proxy-log`, `--wall-s` and the four token flags, and fills tokens, seconds and evidence with `measure_agent`, imported inside the function because `quick.py` already imports `models.py`. In `pipeline/preflight.py` the `--smoke-results` rows become `{"picker_id","agent_id"}`, and `preflight_main` (about line 501) turns them into the rows `grade_smoke` reads today by calling `measure_agent` with the picker id as requested model (import it inside the function, because `quick.py` already imports `preflight.py`); `run_preflight` and `grade_smoke` are unchanged because `eval/decide_arm.py:516` calls them directly. Update the command's help and docstring there. In `src/superclaude/skills/sc-decide-protocol/SKILL.md` (lines 4, 39, 40 and step 8) and `refs/stages.md` (lines 35-39): the session passes the agent id the Agent tool returned, reserves a shared name with the picker id as `--requested-model`, no longer counts or reads log lines (drop `wc -l`), and step 8 prints each `invalid_calls` entry with requested and served model.

Acceptance criteria:
- `models-ledger finish` without `--agent-id` records status `unknown`, as today.
- A `standard` test-call check with a `haiku` seat and a matching `AGENT` line passes in `tests/review/decide/test_preflight.py`; a different served model for a named seat still fails it.
- The old flag names are gone from `tests/review/decide/test_models_writer.py` (about line 408) and `test_run.py` (about line 196), and `tests/skills` passes with the new skill text.
- Start state: none, launch path unchanged: src/superclaude/cli/review/decide/pipeline/models.py:593

## Phase 3: The full pipeline has its commands and written rules

## Task 4: Add the debate command

Depends on: Task 3

The debate step has functions in `src/superclaude/cli/review/decide/pipeline/debate.py` and no command. Add `debate brief|check --dir D --round advocates|rebuttal|judge` as a row of `_NEW_COMMANDS` in `cli/review/decide/commands.py` (line 119). `brief` writes one file per seat and batch under `D/debate/` and prints `{"calls": [{"slot","agent","requested_model","brief_path","reply_path"}]}`; `check` validates the replies at those paths with the existing validators. Inputs: `request.json`, `classification.json` (open items only), `evidence.json`, `panel-resolution.json`. Each round validates earlier replies again, so nothing is stored twice. Saved files use the names `pipeline/claims.py` reads (from line 55). No model call is reserved by this command. Name the command in `refs/stages.md`.

Acceptance criteria:
- Exit 0 on success, 1 when a reply is refused (with its named error), 2 on bad input or a missing file; a symbolic link among the files is refused.
- No open question gives an empty `calls` list and exit 0.
- New `tests/review/decide/test_debate_command.py` covers valid input, a refused reply, a missing file and six questions (two batches).
- `tests/review/decide/test_subcommand_registry.py` lists fifteen new names.
- Start state: none, launch path unchanged: src/superclaude/cli/review/decide/commands.py:216

## Task 5: Add the sensitivity command

Depends on: Task 4

Add `sensitivity brief|check --dir D` to the same table, around `pipeline/sensitivity.py`. Code builds the draft cards that module's opening text describes: options and pick from the judge replies, premises from the evidence entries that name the question (with the entry's label), uncertain dependencies from `edges.json` rows whose target is open. Name the command in `refs/stages.md`.

Acceptance criteria:
- A premise carrying an owner label is never marked to be varied.
- Exit codes and file safety are the same as for `debate`; new `tests/review/decide/test_sensitivity_command.py` covers valid input, a refused reply and a missing file.
- `tests/review/decide/test_subcommand_registry.py` lists sixteen new names.
- Start state: none, launch path unchanged: src/superclaude/cli/review/decide/commands.py:216

## Task 6: Write down the file formats and make the judge text match the card check

Depends on: Task 5

In `src/superclaude/skills/sc-decide-protocol/refs/stages.md` give the shape of `evidence.json` and `legend-map.json`, one example of each and one of the sensitivity result, say that the session saves the judge reply as `cards/<id>.json`, and name `claims extract`, `claims brief` and `claims check`. In `refs/roles/judge.md` give the three option kinds, that an open card needs a "do nothing" option and an "ask the owner" option, where `none: <reason>` is allowed, and every barred word of `WORDS` in `pipeline/cards.py` (from line 44). All card-writing rules, including the `Inference` premise rule, go above `## Comparison`, the only part of that file the card writer gets. Two disagreements: `judge.md:40` lets a row name an uncertain dependency while `pipeline/cards.py` (about line 372) accepts only premise ids, so the text says to add that dependency as a premise labelled `Inference`; `judge.md:39` allows an empty `flips` list while `cards.py` (about line 305) wants a row, so the check accepts `none: <reason>` in `flips` only when every premise carries an owner label.

Acceptance criteria:
- One test compares the two texts with `evidence.REQUIRED`, `evidence.OPTIONAL`, `cards.KINDS`, `cards.NONE_FIELDS` and `cards.WORDS`, reading only the part of `judge.md` above `## Comparison`; another passes each documented example to its real checker.
- `tests/review/decide/test_cards.py` has one accepted and one refused card for each of the two disagreements; its other tests pass.

## Task 7: Let the evidence collector write its files

Depends on: Task 6

`src/superclaude/agents/decide-collector.md` has no `Write` tool, so it cannot produce `evidence.json`, `legend-map.json` or snapshots. Add `Write`, limited by the agent's text to those files and the `snapshots/` folder of the run folder. It copies a local source with `cp`, saves a GitHub source by sending the output of a `gh` read command (naming `IronbellyOrg/IronClaude`) into the snapshot file, writes a chat text held in the request word for word, and takes digests with `sha256sum`, because the check compares bytes (`pipeline/evidence.py`, about lines 155 and 185).

Acceptance criteria:
- The tool pins in `tests/review/test_decide_seat_files.py` (about line 27) and `tests/agents/test_agent_frontmatter_policy.py` (about line 259) are updated and pass. The body hash in the second needs the owner's yes: the executor asks the coordinator for it, quotes it beside the new hash, and stops if there is none.
- `tests/review/decide/test_preflight.py` passes with the changed agent file.
- The agent text forbids writing anywhere else and never tells it to retype a source it can copy.

## Task 8: Take GLM out of the direct run

`DIRECT_SEATS["direct-t3"]` in `src/superclaude/cli/review/decide/pipeline/resolve.py:38` is `decide-seat-glm-5-4`. Point it at `decide-seat-qwen4-max`. Update the direct-run test setup in `tests/review/decide/test_preflight.py` (about lines 407-466), which builds a GLM seat file. Correct the comment at `eval/decide_arm.py:179` that says the decide commands start no child program: the evidence check starts `gh`.

Acceptance criteria:
- No entry of `DIRECT_SEATS` names GLM.
- The users of the table pass with it: `tests/review/decide/test_decide_arm.py`, `test_quick_pipeline.py`, `test_preflight.py`, `test_switched_off.py`, `test_decide_permissions.py`, `eval/test_runner.py` and `tests/skills/test_decide_dispatch.py`.
- The eval still refuses an arm that seats GLM (`eval/runner.py:94-95`).

## Phase 4: Switch on only what a real run has proven

## Task 9: Allow quick-t3, standard and deep by hand, for their real runs

Depends on: Task 3, Task 7, Task 8

In `src/superclaude/cli/review/decide/contract.py:65` set `NOT_READY = ("quick-t4", "direct-t3", "direct-t4", "quick-worker-tier2", "quick-duo", "quick-trio", "deep-opus")`; make the default for a request with neither config nor depth (about line 192) test `"standard" in NOT_READY`; update the refusal text (about line 209). Keep the override at `eval/decide_arm.py:182-183`, so the eval still refuses the full pipeline. Update the matching sentences about hand-made runs in `SKILL.md` and `commands/decide.md`. This task's change is not merged without Task 10. In `tests/asks/test_decision_decide_commands.py`, only the refused list at line 1212 changes here; the depth choice and `refs/watch.md` wait for Task 10.

Covers: REQ-1720001, REQ-1720003

Acceptance criteria:
- `uv run pytest tests/review/decide tests/asks tests/skills`, `make lint` and `make verify-sync` pass, with `test_switched_off.py` expecting exactly those seven names to be refused and a request with neither config nor depth to run `standard`.
- `DEPTHS_READY` and `SHADOW_ENABLED_DEFAULT` are still `False`.
- The issue's first criterion (the hash in a trial results line and telling the worker about the file) serves only the trial and was dropped by the coordinator on 2026-12-24: nothing is built for it and the trial code is unchanged.
- Start state: none, launch path unchanged: src/superclaude/cli/review/decide/contract.py:65

## Task 10: Record the real runs, set the switches by their results and prepare the pull request

Depends on: Task 9

The coordinator, not the executor, runs from this branch after issue 1717 is merged, the study of issue 1402 has ended and the branch is installed: one real hand-made `quick-t3`, `standard` and `deep` request, smallest first, stopping at the first failure. About 2 calls for `quick-t3` and about 22 each for `standard` and `deep`, at about 30k to 40k input tokens a call (estimates). Before each run the coordinator checks by hand that the resolved panel has no GLM seat, no empty seat, no large model in two seats and no GLM model to fall back to; the shared name `haiku` counts too. The executor asks the coordinator for the run folders, copies each `result.json`, `models.jsonl` and `proxy-slices/` folder into `./artifacts/`, and sets the switches to match: a name without a READY result, failed or never run, goes back into `NOT_READY`. After a failed or stopped run the coordinator also reinstalls, from `integration` or from this branch with those names put back, so the installed copy does not keep them on. Only when all three are READY does it first rebase on `origin/integration` (issue 1685 edits `decision_decide.py`), then set `DEPTHS_READY = True` (`cli/asks/decision_decide.py:42`), restore the depth table, the one `deep` rerun on a low-confidence result and the "unverified" rule for `quick` in the routing part of `refs/watch.md` in place of its switched-off sentences, update the matching sentences in `docs/reference/decision-ledger.md` and in the help and description of `asks decide build` (`cli/asks/decide_commands.py`, about lines 269 and 277-278), and update the tests of these, including the other shipped-default assertions at lines 1163-1212 of `tests/asks/test_decision_decide_commands.py`. It writes `./artifacts/pr.md`, the pull request text. The coordinator opens the pull request with `/sc:pr-submit --monitor 3` only after the owner's typed go.

Covers: REQ-1720002, REQ-1720003, REQ-1720004

Acceptance criteria:
- `./artifacts/` holds, for each of `quick-t3`, `standard` and `deep`, a `result.json` with `state` READY and a `models.jsonl` whose every row is `served`, with no GLM model, an empty `invalid_calls` and `AGENT` lines in the saved log slices; also a note of the id proof and of the seats and fall-back models checked before each run. Without these files the task is blocked, not done.
- The switches in the code match those results, with `DEPTHS_READY` `True` only when all three runs are READY and `SHADOW_ENABLED_DEFAULT` still `False`; then `uv run pytest tests/review/decide tests/asks tests/skills`, `make lint` and `make verify-sync` pass.
- `./artifacts/pr.md` names the repository `IronbellyOrg/IronClaude` and the base `integration`, says the pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and that its address must start with `https://github.com/IronbellyOrg/IronClaude/pull/`.
- Start state: none, launch path unchanged: src/superclaude/cli/asks/decide_commands.py:257
