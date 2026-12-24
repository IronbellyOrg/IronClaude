---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261224-003408
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Slot-plus-family model names for agent files (issue 1716)

Source: ./source.md
Goal: An agent file can name `claude-gw-t4model02-claude-haiku` (a tier slot plus a model family). The local proxy sends the request to the model that slot holds, refuses it when the slot holds another family, and logs which model answered.

## Constraints

- Nothing is built before issue 1402's study has made its last measured call. No file below is edited until Task 1's evidence file says `gate: met`.
- Only these five files change: `src/superclaude/skills/ccsession-tag/models.py`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `tests/unit/test_ccsession_tiers.py`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md`. A need for any other file stops the task and is reported.
- Overlap with issue 1402's study lock: `models.py` is in the lock and compared, so it may not change in the study's checkout before the closing lock. `local-gateway-alias-proxy.py` is recorded by fingerprint but not compared, and the study's calls go through it. The other three files are not in the lock, but issue 1402 also edits `tests/skills/test_model_alias_policy.py`.
- Not built here: the agent file and code of issue 1402, the launcher README, any Coder repository change, slot names in skills, commands, review panels or `ccsession --model`, and a "latest" list.
- Requests that do not use a slot name keep their routing, errors and log lines unchanged.
- Tests use the stand-in model server and made-up slot values. No test calls a real model. No test uses GLM 5.4.
- Edit under `src/`, then run `make sync-dev`. Never stage a path under `.claude/`.
- The answers marked "Agent triage" in `./source.md` section 10 are not the owner's decisions; do not describe them as such in code, docs or notes.

## Phase 1: The build gate

## Task 1: Record that the build gate is met

Read `./source.md` sections 2 and 11. Before any code change, write `./artifacts/t1-gate.md` with the evidence that issue 1402's study has made its last measured call. Find the issue 1402 checkout with `git worktree list`. Its task package is `TASK-WF-designSpec-20261223-003354`, under `.dev/tasks` in that checkout; its Task 34 is the last measured stage. If the checkout is gone, use the study's committed `freeze.json` under `.dev/handoff-eval/studies/` on that issue's branch or on `origin/integration`.

Acceptance criteria:
- `./artifacts/t1-gate.md` starts with `gate: met` or `gate: not met` and names the file and line, or commit, that shows it.
- `gate: met` is written only when the package's `progress.md` holds a `T34: complete verdict=compliant` line, or a committed study `freeze.json` holds a `post-study` record.
- With `gate: not met`, the task is reported blocked, no file outside `./artifacts/` changes and no later task starts.
- The file also lists `git fetch origin` followed by `git diff --stat ac7e461bf origin/integration` for the five files in Constraints, and `git diff --stat ac7e461bf` for the working tree. If any of the five files changed since `ac7e461bf`, the file says so and the task is reported blocked so that the plan can be updated first.

## Phase 2: Names and lookup

## Task 2: Add the slot name rules to models.py

Depends on: Task 1

In `src/superclaude/skills/ccsession-tag/models.py`, add `SLOT_NAME`, `SLOT_LIKE`, `model_family`, `SLOT_SKIPPED_FAMILIES`, `slot_of` and `slot_tier` with the contracts in `./source.md` section 3. Tiers have the shape `_all_tiers` returns: `{"label", "window", "models": [(slot, model, window)]}`. Add unit tests to `tests/unit/test_ccsession_tiers.py`, which already loads this module.

Acceptance criteria:
- `model_family` gives `claude-haiku` for `claude-haiku-5-5`, `gpt-sol` for `gpt-6.1-sol` and `qwen-max` for both `Qwen3.8-max` and `qwen4-max`; no two different families in the packaged tiers give one name.
- `slot_of` accepts `claude-gw-t4model02-claude-haiku` and returns tier `tier4`, slot `T4Model02`, family `claude-haiku`; it raises `ValueError` with the section 5 reason text for a malformed name and for a slot no tier lists.
- `slot_tier` puts the named slot first, keeps the other models in list order, lists each model once, drops models of a skipped family, sets the window to the named slot's window, leaves the tier passed in unchanged, and raises `ValueError` naming slot, model and family when the slot holds another family.
- `named_fallback`, `compact_settings` and `model_window` behave as before; `uv run pytest tests/unit/test_ccsession_tiers.py` passes and `make verify-sync` passes after `make sync-dev`.

## Phase 3: Proxy routing and log

## Task 3: Route and refuse slot names in the proxy

Depends on: Task 2

In `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, follow `./source.md` sections 4 and 5: `_post` (line 677) does not look up a `SLOT_NAME` match, a `SLOT_LIKE` name that did not become a real model goes to a new `_forward_slot` after the `try` block, `curation` (line 218) also returns the model data it loaded, and `_forward_slot` calls `slot_of`, `slot_tier` and then `_forward_tier` (line 841) with the tier it built. `asked=` log fields are Task 4. Add tests to `tests/unit/test_ccsession_tiers.py` using the `shim` fixture (line 991), `_ask` (line 1034) and the `AGENT` header (line 3669).

Acceptance criteria:
- `claude-gw-t4model02-claude-haiku`, with and without `[1m]`, reaches the stand-in server as the model in `T4Model02`; changing the slot changes the next request without a restart.
- Each refusal in the section 5 table returns HTTP 400 with `ccsession <name>: <reason>`, sends nothing to the server and writes exactly one `SLOT refused asked=<name> agent=<id>: <reason>` line. This includes `claude-gw-t4model02`, `claude-gw-t4model2-claude-haiku`, `claude-gw-t4-model02-claude-haiku`, `claude-gw-t9model77-claude-haiku`, `claude-gw-t3model03-grok` with that slot set but in no tier, and an unset slot in another tier.
- With the slot's model out of use the next model of that slot's own tier answers; a model with a smaller window than the slot and a made-up `glm-9.9` in the tier are never tried.
- A stand-in server that rewrites the settings file during the first call and then answers 429 does not change which backup that request uses.
- An agent request may use a slot of a tier the owner's role lacks; a person's own request gets the existing "not available" refusal.
- A slot request writes no `REQUEST alias=` line and fetches no model list.
- The other users of `curation` (`transform_models`, `pretty`, `named_fallback`, `_forward_tier`, `_handle_health`) work as before: existing tests pass unedited, and `make verify-sync` passes after `make sync-dev`.

## Task 4: Log what was asked and which model answered

Depends on: Task 3

In `local-gateway-alias-proxy.py`, add the fields of `./source.md` section 6: `_forward_tier` takes the asked name, and `_stream` (line 1041) returns the model named in the reply. Add tests to `tests/unit/test_ccsession_tiers.py`.

Covers: REQ-1716003

Acceptance criteria:
- For an empty slot, a failing model and a normal answer, the log shows how each is handled and which model really answered.
- On a slot request every `TIER` line carries `asked=<name> agent=<id>` right after `TIER <tier>: `, except the answered line, which carries them after `; answered` together with `served=`. A long error text from the server does not remove them.
- `served=` is the model named in the reply, without spaces and at most 128 characters, or `unknown` when the reply names none; a reply naming another model than the one sent shows the reply's name.
- `agent=` holds only letters, digits, `_` and `-`, at most 64 characters, and `-` when the header is absent.
- Lines for all other requests are unchanged, `_proxy` still works although `_stream` now returns a value, and the `TIER ...; answered` pattern at `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:621` still matches (`uv run pytest tests/unit/test_ccsession_tiers.py tests/skills/test_allowed_files_eval.py`).
- `make verify-sync` passes after `make sync-dev`.

## Phase 4: Launcher settings

## Task 5: Give slot names their window and refuse them for --model

Depends on: Task 2

In `src/superclaude/skills/ccsession-tag/models.py`, follow `./source.md` section 7: `compact_settings` (line 681) adds one window entry per slot of every defined tier, and `model_window` (line 720) refuses a `SLOT_LIKE` name. Both are called by `main` (line 907); the launcher uses them through `compact-settings` and `model-resolve` (`src/superclaude/skills/ccsession-tag/ccsession` lines 1547 and 1592, read only). Add tests to `tests/unit/test_ccsession_tiers.py`.

Acceptance criteria:
- `compact-settings` output holds `claude-gw-t4model02-claude-haiku` with the window of `T4Model02`, also for an owner limited to Tier 2, and an entry for every slot of every tier.
- The existing entries keep their keys and values; the existing window tests pass unedited, including the limited-owner case that asserts a tier absent from the settings.
- `model-resolve claude-gw-t4model02-claude-haiku` exits non-zero with `is a slot name, for agent files only`; tier names and real model names resolve as before.
- `uv run pytest tests/unit/test_ccsession_tiers.py` passes and `make verify-sync` passes after `make sync-dev`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/ccsession:1547

## Phase 5: The model-name test

## Task 6: Allow slot names in agent files by one general rule

Depends on: Task 2

In `tests/skills/test_model_alias_policy.py`, extend `_gateway_id_allowed` (line 99) with the two checks of `./source.md` section 8, using `slot_of`, `model_family` and `SLOT_SKIPPED_FAMILIES` through `_MODEL_HELPERS` (line 64), the packaged tiers in `_REVIEW_TIERS` (line 65) and `REFUSED_EFFORTS` (line 96). Add the digit-free name rule for agents whose `model:` is a slot name. Do not add or remove any exception line for a particular agent.

Covers: REQ-1716005

Acceptance criteria:
- The model-name test allows the chosen names by one general rule built from the data files, with no list of literal model names.
- `claude-gw-t4model02-claude-haiku` passes, with and without `[1m]`; these fail: `claude-gw-t4model03-claude-haiku` (another family's place), `claude-gw-t4model2-claude-haiku`, `claude-gw-t4model02`, an unlisted slot, a misspelled family, a Tier 0 slot and `claude-gw-claude-haiku-5-5`.
- The place in the tier's list is compared, not the slot number: Tier 4 lists its slots as 01, 04, 02, 03. A tier whose packaged model count differs from its slot count refuses every slot name of that tier.
- A made-up family in `REFUSED_EFFORTS` or in `SLOT_SKIPPED_FAMILIES` is refused.
- An agent file that names a slot has no digit in its file name or `name:`; the rule is shown by cases, since no such agent exists yet.
- Skills, commands and pinned agents refuse slot names; `tests/skills/test_decide_v0_primitive.py`, which imports `_model_allowed`, still passes (`uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_decide_v0_primitive.py`).

## Phase 6: Documentation and handover

## Task 7: Document slot names

Depends on: Task 4
Depends on: Task 5
Depends on: Task 6

In `docs/reference/model-aliases.md`, add a section for slot-plus-family names from `./source.md` sections 3 to 8, and correct the sentence that says log lines have no guaranteed pairing, for slot requests only.

Covers: REQ-1716002, REQ-1716003

Acceptance criteria:
- The page says how an agent's name, its log lines and the tests cope when the model behind a slot changes, including a new version of the same family, another family in the slot and a model that moves to another slot.
- It states what happens for an empty slot and for a failing model, how the log shows which model really answered, and the limits: `served=` is what the server reports, status 200 does not prove a complete reply, and the name works only through the local proxy.
- It says when to use a tier name, a slot name or an exact name, and that `--model`, skills and commands do not take slot names.
- The three export lines that `test_mapping_document_states_the_exports_and_tiers_exist` reads are unchanged, and `uv run pytest tests/skills/test_model_alias_policy.py` passes.

## Task 8: Write the handover notes

Depends on: Task 7

Write `./artifacts/handoff-notes.md` for the coordinator, from `./source.md` sections 1, 10 and 11 and from `merged-requirements.md` in `.dev/brainstorms/20261223-185220-tier-slot-aliases/` (sections 3, 8 and 9). The notes post nothing and change nothing outside `./artifacts/`.

Covers: REQ-1716001, REQ-1716004, REQ-1716006, REQ-1716007

Acceptance criteria:
- The notes name the file where the brainstorm compares at least ways (a), (b) and (c), and the way it recommends and the owner picked, in the owner's recorded words.
- They say whether issue 1282 should be merged into this issue (yes), that it is closed only on the owner's word, and that its leftover profile work goes to issue 1455.
- For issue 1402 they say: the study keeps the exact model name while it measures; its shipped Haiku agent changes to the slot name before its pull request merges; it brings this change in only once no further lock check runs in its checkout; it still owes the roles-file names, a fresh route proof and three live calls.
- They say this issue is not closed until the implementation issue is filed and the block on issue 1402 has moved to it, and that the release note must say to install with `--force` and to reopen sessions.
