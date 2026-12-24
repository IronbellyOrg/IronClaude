---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261224-012752
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Family and bare-slot model names for agent files (issue 1716)

Source: ./source.md
Goal: An agent file can name `claude-gw-current-claude-haiku` (newest version of a model family) or `claude-gw-t3model02` (whatever the slot holds). The local proxy sends the request to that model, refuses a name it cannot resolve, and logs the name asked for, the slot and the model that answered.

## Constraints

- The build runs in this checkout at once. No file below is edited until Task 2's evidence file says `gate: met`. Issue 1402 takes integration before its new lock and not again until its study has ended. The change may merge, but it is not installed on this machine (`superclaude install`) before the last stage of that study, because the study runs the real command through the installed proxy.
- Only these five files change: `src/superclaude/skills/ccsession-tag/models.py`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `tests/unit/test_ccsession_tiers.py`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md`. A need for any other file stops the task and is reported.
- Issue 1717 edits two of the same files (`tests/unit/test_ccsession_tiers.py`, `docs/reference/model-aliases.md`), so whichever merges second is checked again. Issue 1402 also edits `tests/skills/test_model_alias_policy.py`.
- Not built here: the agent file and code of issue 1402, the launcher README, any Coder repository change, renumbering Tier 4, stand-in names in skills, commands, review panels or `ccsession --model`, and a "latest" list.
- Requests that use an exact model name or a tier name keep their routing, errors and log lines unchanged.
- Tests use the stand-in model server and made-up slot values. No test calls a real model. No test uses GLM 5.4.
- Edit under `src/`, then run `make sync-dev`. Never stage a path under `.claude/`.
- The choices in `./source.md` section 10 are not the owner's decisions; do not describe them as such in code, docs or notes.

## Phase 1: Handover

## Task 1: Write the handover notes

Write `./artifacts/handoff-notes.md` for the coordinator, from `./source.md` sections 1, 10 and 11 and from `merged-requirements.md` in `.dev/brainstorms/20261223-185220-tier-slot-aliases/` (sections 1, 3, 7 and 8). The notes post nothing and change nothing outside `./artifacts/`. This task does not wait for the build gate.

Covers: REQ-1716001, REQ-1716004, REQ-1716006, REQ-1716007

Acceptance criteria:
- The notes name the file where the brainstorm compares at least ways (a), (b) and (c), and give the two forms the owner picked, in the owner's recorded words; they say the family form is another form than a slot name and that the owner decided it.
- They say whether issue 1282 should be merged into this issue (yes), that it is closed only on the owner's word, and that its leftover profile work goes to issue 1455.
- For issue 1402 they say: the study keeps the exact model name while it measures; its shipped Haiku agent changes to `claude-gw-current-claude-haiku` before its pull request merges; it takes integration before its new lock and not again until its study has ended; it still owes the roles-file names, a fresh route proof and three live calls.
- They say this issue is not closed until the implementation issue is filed and the block on issue 1402 has moved to it, and that the release note must say to install with `--force` and to reopen sessions.
- They give the rollback order of section 11: first put the exact model name back in issue 1402's agent file and roles file, then revert this change.

## Phase 2: The base check

## Task 2: Record that the five files are unchanged since the plan's base

Read `./source.md` sections 2 and 11. Before any code change, write `./artifacts/t2-gate.md` with the result of comparing the five files in Constraints against the plan's base commit `ac7e461bf`.

Acceptance criteria:
- `./artifacts/t2-gate.md` starts with `gate: met` or `gate: not met`.
- The file lists `git fetch origin` followed by `git diff --stat ac7e461bf origin/integration` for the five files, and `git diff --stat ac7e461bf` for the five files in the working tree, with their output.
- `gate: met` is written only when neither comparison shows a change in any of the five files. Otherwise the file says which changed, the task is reported blocked so that the plan can be updated first, and no task that changes a file outside `./artifacts/` starts.

## Phase 3: Names and lookup

## Task 3: Add the stand-in name rules to models.py

Depends on: Task 2

In `src/superclaude/skills/ccsession-tag/models.py`, add the two exact name patterns, a prefix pattern for names that start like one, `model_family`, `model_version`, `best_slot` and the pure function `stand_in_tier` with the contracts in `./source.md` section 3. `best_slot` is the ranking `named_fallback` uses today (`local-gateway-alias-proxy.py` line 443). Reuse `gateway_alias` (line 336), `canonical_claude_name` (line 346) and `unavailable` (line 635). Tiers have the shape `_all_tiers` returns: `{"label", "window", "models": [(slot, model, window)]}`. Add unit tests to `tests/unit/test_ccsession_tiers.py`, which already loads this module.

Acceptance criteria:
- `model_family` gives `claude-haiku` for `claude-haiku-5-5`, `claude-sonnet` for `claude-sonnet-4-5-20250929`, `gpt-sol` for `gpt-6.1-sol`, `gpt-luna` for `gpt-6-luna`, `qwen-max` for both `Qwen3.8-max` and `qwen4-max`, and different names for `muse-wonder-1.0` and `muse-wonder-full-1.0`; it also gives `claude-haiku` for `anthropic/claude-haiku-5-5` and `us.anthropic.claude-haiku-5-5-v1:0` (R1:M1).
- `model_version` orders `qwen4-max` above `Qwen3.8-max` and `claude-haiku-6` above `claude-haiku-5-5`; a date only breaks a tie, and a provider prefix or `-v1:0` ending on a Claude name adds no version number; `kimi-k2.7` ranks above `kimi-k2-0905`, and `qwen4-max` above `qwen-max-2025-01-25` (R1:M3).
- For a family name, `stand_in_tier` returns the newest version first, at the slot `best_slot` picks over the owner's tiers and then over all given tiers; then every other model of that family, newest first, each once; no model of another family; each other model once at its best slot; the window of the first entry; and the label `<family> family`.
- When two names of one family tie on version and date, a name held in the owner's tiers comes before one that is not, then the one whose slot `best_slot` ranks higher comes first and sets the window, and the other follows it; shown with `claude-haiku-5-5` and `anthropic/claude-haiku-5-5` in two slots (R1:M2).
- A family name of family `glm` returns the made-up GLM models that slots hold, newest first: naming the family asks for GLM, so nothing is moved or passed over.
- For a bare slot, it returns that slot's tier with the named slot first and the rest in list order, each model once, every model whose family holds `glm` moved to the end (shown also with a made-up `glm-9.9-flash`), the window of the new first entry, and the named slot and model when they were moved.
- It raises `ValueError` with the section 5 reason text for a slot no tier lists, a slot whose tier is not among the given tiers, and a family no given slot holds. It reads no file, changes nothing it was given and makes no network call.
- `compact_settings`, `model_window` and `resolve_tiers` behave as before; `uv run pytest tests/unit/test_ccsession_tiers.py` passes and `make verify-sync` passes after `make sync-dev`.

## Phase 4: Proxy routing, refusals and log

## Task 4: Route stand-in names in the proxy

Depends on: Task 3

In `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, follow `./source.md` section 4: `_post` (line 677) reads the agent header first and does not look up an exact stand-in form; a new `_forward_stand_in`, called outside the parse guard, calls `curation` (line 218, which now also returns the model data it loaded) once, refuses with `tier routing is off` when tier mode is off, else with the recorded settings problem when there is one, then calls `stand_in_tier`, then `_forward_tier` (line 841) with the tier it built. `named_fallback` (line 443) calls `best_slot`. A `ValueError` from the resolver is answered with HTTP 400 `ccsession <name>: <reason>`. Log a passed-over GLM slot as in section 6. Add tests to `tests/unit/test_ccsession_tiers.py` using the `shim` fixture (line 992), `_ask` (line 1034), the `AGENT` header (line 3669) and `TIER_BLOCK` (line 40).

Acceptance criteria:
- `claude-gw-current-claude-haiku`, with and without `[1m]`, reaches the stand-in server as `claude-haiku-5-5`; with a made-up `claude-haiku-6` in another slot it reaches it as that; the slot logged is the one the exact name would use, for an agent and for a role-limited person.
- A made-up `claude-haiku-4-0` answers when the newer model is out of use; with no older version, after a 429 usage limit the reply is 429 saying all claude-haiku family models are out of usage, and no other family is tried.
- With `TIER_BLOCK`, `claude-gw-current-qwen-max` is logged as `T3Model02`, and `claude-gw-current-gpt-sol` from an agent of a member-role person (`RULES_BLOCK`) as `T2Model06`; an older version held in two slots is used at the slot its exact name would use.
- A bare slot reaches the server as the model the slot holds; changing the slot, also to another family, changes the next request without a restart.
- With `TIER_BLOCK`, `claude-gw-t4model02` with Haiku out of use goes to `muse-ember-1.1` (Luna's window is smaller) and never to Grok; with Luna's window raised to 900000 it goes to Luna.
- With a made-up `glm-9.9` in `T4Model02`, `claude-gw-t4model02` is answered by Luna and the log says the slot was passed over; the made-up GLM model answers once Luna and Ember are out of use; a made-up `glm-9.9-flash` elsewhere in the tier is tried last.
- An in-process test whose settings reader returns changed slots after its first reading shows that the model and its backup both follow the first reading.
- An agent request sees every tier for both forms; a person's own request sees only the owner's tiers.
- A stand-in request writes no `REQUEST alias=` line and fetches no model list.
- The other users of `curation` (`transform_models`, `pretty`, `named_fallback`, `_forward_tier`, `_handle_health`) and exact-name routing work as before: existing tests pass unedited, and `make verify-sync` passes after `make sync-dev`.

## Task 5: Refuse what cannot be resolved

Depends on: Task 4

In `local-gateway-alias-proxy.py`, follow `./source.md` section 5: a name that only starts like a stand-in is looked up as today and, when the server has no such model, goes to `_forward_stand_in` and is refused; every refusal writes one `STAND-IN refused` line. Add tests to `tests/unit/test_ccsession_tiers.py`.

Acceptance criteria:
- Each row of the section 5 table returns HTTP 400, type `invalid_request_error`, with `ccsession <name>: <reason>` and sends no model request (no POST reaches the stand-in server); a mistyped name may fetch the model list.
- The cases include `claude-gw-t4model2`, `claude-gw-t4-model02`, `claude-gw-t4model02-claude-haiku`, `claude-gw-current-claude-haiku-5`, `claude-gw-current-Claude`, `claude-gw-t9model77`, `claude-gw-current-nosuch`, a slot outside a role-limited person's tiers, tiers off, a broken role rule, and an unset slot in another tier.
- Each refusal writes exactly one `STAND-IN refused asked=<name> agent=<id>: <reason>` line; the name in it keeps only letters, digits and `._-[]` and is at most 128 characters, shown with a name holding spaces or control characters and with an over-long name.
- A server model whose name only starts like a stand-in, such as `t1-mini` in the model list, is still forwarded as today.
- Existing tests pass unedited, and `make verify-sync` passes after `make sync-dev`.

## Task 6: Log what was asked and which model answered

Depends on: Task 5

In `local-gateway-alias-proxy.py`, add the fields of `./source.md` section 6: `_forward_tier` takes a tag for stand-in requests, and `_stream` (line 1041) returns the model named in the reply. `_stream` is also called by `_proxy` (line 764). Add tests to `tests/unit/test_ccsession_tiers.py`.

Covers: REQ-1716003

Acceptance criteria:
- For an empty slot, a failing model and a normal answer, the log shows how each is handled and which model really answered.
- On a stand-in request every `TIER` line carries `asked=<name> agent=<id>` right after `TIER <tier>: `, except the answered line, which carries them after `; answered` together with `served=`. A long error text from the server does not remove them.
- `served=` is the model named in the reply, without spaces and at most 128 characters, or `unknown` when the reply names none or `_stream` raises; a reply naming another model than the one sent shows the reply's name.
- `agent=` holds only letters, digits, `_` and `-`, at most 64 characters, and `-` when the header is absent.
- Lines for all other requests are unchanged, `_proxy` still works although `_stream` now returns a value, and a test in `tests/unit/test_ccsession_tiers.py` applies the `TIER ...; answered` pattern of `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:621` to an answered line the proxy wrote.
- A stand-in request still writes its one `RESPONSE backend served model=` line.
- `make verify-sync` passes after `make sync-dev`.

## Phase 5: Launcher settings

## Task 7: Give stand-in names their window and refuse them for --model

Depends on: Task 3

In `src/superclaude/skills/ccsession-tag/models.py`, follow `./source.md` section 7: `compact_settings` (line 681) adds entries for stand-in names over every defined tier, and `model_window` (line 720) refuses them. Both are called by `main` (line 907); the launcher uses them through `compact-settings` and `model-resolve` (`src/superclaude/skills/ccsession-tag/ccsession` lines 1547 and 1592, read only). Add tests to `tests/unit/test_ccsession_tiers.py`.

Acceptance criteria:
- `compact-settings` output holds `claude-gw-<slot>` for every slot of every tier and `claude-gw-current-<family>` for every family a slot holds, also for an owner limited to Tier 2; each window is that of the first model the name would try for an agent, shown for a slot holding a made-up GLM model too.
- The existing entries keep their keys and values; the existing window tests pass unedited, including the limited-owner case that asserts a tier absent from the settings.
- `model-resolve` exits non-zero with `is a stand-in name, for agent files only` for both forms, with and without `[1m]`; for an owner with no tier limit, `claude-gw-t1-mini` (which only starts like one) resolves as before with the not-in-any-tier warning; tier names, real model names and picker ids resolve as before.
- `uv run pytest tests/unit/test_ccsession_tiers.py` passes and `make verify-sync` passes after `make sync-dev`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/ccsession:1547

## Phase 6: The model-name test

## Task 8: Allow stand-in names in agent files by general rules

Depends on: Task 3

In `tests/skills/test_model_alias_policy.py`, extend `_gateway_id_allowed` (line 99) and `_effort_allowed` (line 145) as in `./source.md` section 8, using the new helpers through `_MODEL_HELPERS` (line 64), the packaged tiers in `_REVIEW_TIERS` (line 65), the data file's tiers and picker list, and `REFUSED_EFFORTS` (line 96). Add the digit-free name rule for agents whose `model:` is a stand-in, run over every file in `src/superclaude/agents/`. Do not add or remove any exception line for a particular agent.

Covers: REQ-1716005

Acceptance criteria:
- The model-name test allows the chosen names by general rules built from the data files, with no list of literal model names.
- `claude-gw-current-claude-haiku`, `claude-gw-current-gpt-astra` (a family only the picker lists) and `claude-gw-t3model02` pass, with and without `[1m]`; these fail: `claude-gw-current-gpt-image`, `claude-gw-current-nosuch`, `claude-gw-t9model77`, `claude-gw-t4model2`, `claude-gw-t4model02-claude-haiku`, `claude-gw-claude-haiku-5-5` and `claude-gw-anthropic-claude-haiku`.
- A made-up `REFUSED_EFFORTS` entry keyed `claude-gw-grok-4.7` refusing `medium` makes `claude-gw-current-grok` with `medium`, or with no effort, fail where it passed before the entry.
- An agent file that names a stand-in has no digit in its file name or `name:`; the rule is also shown by cases, since no such agent exists yet.
- Skills, commands and pinned agents refuse both forms; `tests/skills/test_decide_v0_primitive.py`, which imports `_model_allowed`, still passes (`uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_decide_v0_primitive.py`).

## Phase 7: Documentation

## Task 9: Document the two names

Depends on: Task 6
Depends on: Task 7
Depends on: Task 8

In `docs/reference/model-aliases.md`, add a section for the two stand-in forms from `./source.md` sections 3 to 8, and correct the sentence that says log lines have no guaranteed pairing, for stand-in requests only.

Covers: REQ-1716002, REQ-1716003

Acceptance criteria:
- The page says how an agent's name, its log lines and the tests cope when the model behind a name changes, including a new version of the same family, another family in a slot and a model that moves to another slot.
- It says when to use a tier name, a family name, a bare slot or an exact name; that the number in a bare slot is the slot number, that Tier 4 lists 01, 04, 02, 03, and what "second best" therefore needs; and that `--model`, skills and commands do not take stand-ins.
- It states every refusal, what happens for an empty slot and for a failing model, the GLM rule for bare slots, the `asked=`, `agent=` and `served=` fields, and the limits: `served=` is what the server reports, status 200 does not prove a complete reply, the window set at launch can be wrong after a slot changes during a session, a real model whose name starts like a stand-in is refused while the server's model list cannot be fetched, and the names work only through the local proxy.
- The page shows both forms with an example each, and its sentence on log lines without guaranteed pairing now says that the answered line of a stand-in request holds the name asked for and the model that answered; it stays as before for other requests.
- The three export lines that `test_mapping_document_states_the_exports_and_tiers_exist` reads are unchanged, and `uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_implement_launch_alias.py` passes.
- With all tasks in place, `uv run pytest`, `make lint` and `make verify-sync` pass, or each failure is shown to happen without this change too.
