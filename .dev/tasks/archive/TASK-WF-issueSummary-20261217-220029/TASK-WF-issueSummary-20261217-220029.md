---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261217-220029
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Replace Astra with GPT 6.3 Astra in the ccsession picker data, tests and docs (Part A of issue 1444)

Source: ./source.md
Goal: The shipped ccsession picker, its tier document, README examples, user-settings effort default, installation doc line and current-behavior tests name `gpt-6.3-astra` ("GPT 6.3 Astra") in the place `gpt-6-astra` holds today (first in Tier 0, ahead of `claude-fable-5-1`, window 850000, effort `xhigh`), with a higher model-data version, no other model, profile, tier or window changed, and the Coder follow-up and the real-model proof handed off as written evidence.

## Constraints

- Scope is Part A only (the IronClaude change, base branch `integration`). The Coder repository (`IronbellyOrg/Coder`: `defaults.sh`, `defaults.sha256`, `VERSION`, `CHANGELOG.md`) is never edited from this plan; Task 8 only writes the hand-off note for it.
- Allowed files: `src/superclaude/skills/ccsession-tag/{ccsession-models.json,MODEL-TIERS.md,README.md}`, `src/superclaude/cli/user_settings_defaults.json`, `docs/getting-started/installation.md`, `tests/unit/test_ccsession_tag.py`, `tests/unit/test_ccsession_tiers.py`, and files under this package's `./artifacts/`. No launcher or shim code changes (`models.py` and `local-gateway-alias-proxy.py` read the picker data and name no model). Stop and ask first if a change would leave this list, change tier order or windows (except the owner-ordered Tier 0 swap, OWN-1: `gpt-6.3-astra` first, `claude-fable-5-1` second), or break a test that pins existing wording.
- No new tier, no tier reordering (except the Tier 0 swap above, OWN-1; the picker order `picker.show` is not the Tier 0 order and stays), no other model upgrade, no profile change (the `gpt` profile stays GPT 6.1 Sol), no new scores or prices for Astra 6.3.
- Frozen history stays as it is: `docs/testing/` transcripts, `tests/troubleshoot/fixtures/regression/sysbox-20260918/`, archived task evidence, historical changelog entries, the deliberately old `TODAY_BLOCK` in `tests/unit/test_ccsession_tiers.py` (line 103), the rejected-profile name `6astra` in `tests/unit/test_ccsession_tag.py` (line 808), the opaque shim-cache fixture strings at `tests/unit/test_ccsession_tag.py` lines 848-849, 910 and 960, and the Astra 6.2 candidate rows and footnote in `MODEL-TIERS.md`.
- Edit only `src/` for primitives; `.claude/` copies are made by `make sync-dev` and are never staged. No commit, push or pull request is made while this plan runs; the coordinator opens the pull request later.
- Real credentials are never printed or written to a file; evidence names the environment variable that holds the key, not its value.

## Phase 1: Picker data carries Astra 6.3

## Task 1: Replace the three Astra picker entries and raise the model-data version

Covers: REQ-1444001

In `src/superclaude/skills/ccsession-tag/ccsession-models.json`, replace `gpt-6-astra` with `gpt-6.3-astra` in place in all three lists: `picker.show` (line 133, second entry after `claude-opus-5-5`), `picker.one_million_context` (line 156, between `glm-5.4` and `gpt-6-luna`) and the `picker.display_overrides` key at line 167, whose value becomes `GPT 6.3 Astra`. Change the top-level `version` (line 3, now `2026-12-10.1`) to `2026-12-17.1` so that `load()` in `src/superclaude/skills/ccsession-tag/models.py` (lines 233-244, highest `_version_key` wins) prefers this bundle over a cached copy of the previous one. Change nothing else in the file: profiles, `tiers` slot lists and every other picker entry stay byte-for-byte.

Acceptance criteria:
- `git diff` of `ccsession-models.json` shows exactly four changed lines: the `version` line and the three Astra lines (`picker.show`, `picker.one_million_context`, `picker.display_overrides`); `gpt-6-astra` no longer appears in the file and `gpt-6.3-astra` appears exactly three times.
- `picker.show` keeps the same length and order, with `gpt-6.3-astra` at index 1; the display label is exactly `GPT 6.3 Astra`; `gpt-6.3-astra` is in `picker.one_million_context`.
- `models.validate` accepts the file (checked by `uv run pytest tests/unit/test_ccsession_tag.py -k shipped_model_data_is_valid`), and `models._version_key("2026-12-17.1")` sorts above `models._version_key("2026-12-10.1")`.
- Dependents that read this data keep working: `models.load`, `models.model_window` and `curation` in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` (lines 228-246) need no code change.
- `tiers.tier0.models_env` stays `["T0Model01", "T0Model02"]` (nothing in this file encodes the Tier 0 order) and the picker order is unchanged (OWN-1).

## Phase 2: Current-behavior tests follow the replacement

## Task 2: Update the shim picker tests in test_ccsession_tag.py for the new ID and the old alias

Covers: REQ-1444004

Depends on: Task 1

In `tests/unit/test_ccsession_tag.py`, change `test_shim_curates_models_and_preserves_wire_aliases` (starts line 1058): add `{"id": "gpt-6.3-astra"}` to the gateway payload next to the existing `{"id": "gpt-6-astra"}` (line 1068) so both are served; in the expected `ids` list (line 1108) replace `claude-gw-gpt-6-astra[1m]` with `claude-gw-gpt-6.3-astra[1m]` at the same index; add `claude-gw-gpt-6-astra[1m]` to the `hidden` tuple (line 1124); keep the old alias assertion `aliases["claude-gw-gpt-6-astra"] == "gpt-6-astra"` (line 1149) and add `aliases["claude-gw-gpt-6.3-astra"] == "gpt-6.3-astra"`. In `test_shim_uses_custom_port_and_requests_uncompressed_models` change the upstream payload id (line 1174) to `gpt-6.3-astra` and the assertion at line 1244 to `claude-gw-gpt-6.3-astra[1m]`. Leave lines 808, 848-849, 910 and 960 alone (frozen or opaque fixture strings).

Acceptance criteria:
- With both IDs served, the curated list shows only the new model (`claude-gw-gpt-6.3-astra[1m]`, second, long-context marker `[1m]`) and the old `claude-gw-gpt-6-astra[1m]` is hidden, while `alias_to_real` still maps the old `claude-gw-gpt-6-astra` to `gpt-6-astra` and the new alias to `gpt-6.3-astra`.
- `uv run pytest tests/unit/test_ccsession_tag.py` passes, including `test_shim_uses_custom_port_and_requests_uncompressed_models` (whose first model is now the new picker ID) and `test_renamed_profiles_are_rejected` (unchanged).

## Task 3: Move the Coder-env fixtures and named-model checks in test_ccsession_tiers.py to the new ID

Covers: REQ-1444004

Depends on: Task 1

In `tests/unit/test_ccsession_tiers.py` change every current-behavior Astra input to `gpt-6.3-astra`, and leave `TODAY_BLOCK` (line 103) as it is. The edits, each a separate named place: `TIER_BLOCK` lines 44-47 (OWN-1: `T0Model01=gpt-6.3-astra` with `T0Model01_WINDOW=850000` and `T0Model02=claude-fable-5-1` with `T0Model02_WINDOW=1000000`; the two slots swap together with their windows and `T0_WINDOW=850000` stays); `test_named_model_window_comes_from_its_tier_slot` (line 334, now expects `(850000, "T0Model01")`); `test_tier_flag_and_named_model` (lines 682-686, the `--model` value, the expected model argument, the compact-window key and `seen["custom"]`); `test_show_all_lists_every_tier_model_with_env_windows` (lines 1065-1067, OWN-1: the Tier 0 models in tier order, so `claude-gw-gpt-6.3-astra[1m]` comes before `claude-fable-5-1[1m]`); `test_backup_too_small_for_the_tier_is_never_used` (lines 1188-1197, OWN-1: reworked for the new order, the first model is now Astra and the backup is Fable, so the test shrinks `T0Model02_WINDOW` (Fable's) below 850000, puts `gpt-6.3-astra` in cooling and expects only `gpt-6.3-astra` to be called with "all Tier 0 models are out of usage"); `test_named_model_window_accepts_the_picker_id` (lines 2798-2808: slot `T0Model01` and the three spellings `gpt-6.3-astra`, `claude-gw-gpt-6.3-astra`, `claude-gw-gpt-6.3-astra[1m]`, all expecting `(850000, "T0Model01")`); `MODEL_ORDER` (line 3470, the word replaced in the same position after `claude-haiku-5-5`); `test_shim_lists_each_model_by_provider_for_role_holders` (display name at line 3597, `GPT 6.3 Astra`); `test_model_and_tier_flags_win_over_anthropic_model` (lines 3905 and 3908); `test_anthropic_model_from_a_tier_the_user_may_not_use_is_ignored` (comment at line 3928 and the two `ANTHROPIC_MODEL` values at lines 3933 and 3944, and the alice assertion at line 3948). `ACCESS_BLOCK` (line 3062) is built from `TIER_BLOCK`, so it follows without its own edit.

Acceptance criteria:
- `gpt-6-astra` remains in `tests/unit/test_ccsession_tiers.py` only on the deliberately old `TODAY_BLOCK` line (103) and in the new old-ID checks added by Task 4; every other occurrence now reads `gpt-6.3-astra`.
- The Tier 0 slot order is the owner-ordered one (OWN-1): `T0Model01=gpt-6.3-astra` first with `T0Model01_WINDOW=850000`, `T0Model02=claude-fable-5-1` second with `T0Model02_WINDOW=1000000`; and the access checks still pass: a user limited to tiers 2 and 3 has an `ANTHROPIC_MODEL` of the Tier 0 Astra model ignored, and a user with every tier gets it honoured.
- `uv run pytest tests/unit/test_ccsession_tiers.py` passes.

## Task 4: Add a shipped-data regression for the replacement and the old-ID fallback

Covers: REQ-1444001, REQ-1444004

Depends on: Task 3

Add new tests to `tests/unit/test_ccsession_tiers.py`, placed next to `test_named_model_window_comes_from_its_tier_slot`, using `models.BUNDLED` (the shipped data), `models.resolve_tiers`, `models.model_window` and the existing `_launch`, `_model_arg` and `_compact` helpers. They must pass after Task 1. On the data from before Task 1 these must fail: the picker index, the label, `one_million_context`, the version ordering, the old-ID launch check and the no-slot check (OWN-2). The Tier 0 order test, the `tiers.tier0.models_env` test and the `gpt` profile test pass on the old data too (their values come from `TIER_BLOCK` and the unchanged profile), so they are not expected to fail (OWN-2). Cover: the shipped `picker.show` has `gpt-6.3-astra` at index 1, the same length as before and no `gpt-6-astra`; `display_overrides["gpt-6.3-astra"] == "GPT 6.3 Astra"` and the old key is absent; `gpt-6.3-astra` is in `one_million_context` and the old ID is not; the `profiles` still hold the `gpt` profile model `gpt-6.1-sol` and no Astra profile; `tiers.tier0.models_env == ["T0Model01", "T0Model02"]`; with `TIER_BLOCK`, `resolve_tiers()["tier0"]["models"]` has `gpt-6.3-astra` first with window 850000 and `claude-fable-5-1` second with window 1000000, so the tier0 failover order is Astra then Fable (OWN-1); the shipped `version` sorts above `2026-12-10.1` under `models._version_key`, and a cached copy of version `2026-12-10.1` does not win over the bundle (follow the pattern of the test at lines 375-390); and the old ID launched with `--model gpt-6-astra` keeps working as a model in no tier (launch succeeds, context `200000`, the "not in any tier" warning on stderr, as the `brand-new-model` case at lines 690-693 shows). Window 200000 and the warning for the retired ID are the plan's reading of existing behaviour, not stated in the spec, so they are an owner-confirmable choice (MF-4). Also pin `gpt-6.3-astra` launched with no slot in the environment: its window is 1000000 from `one_million_context` (MF-4).

Acceptance criteria:
- The new tests assert the exact index, label, long-context marker, Tier 0 first slot with window 850000 (Fable second with 1000000, failover Astra then Fable, OWN-1), unchanged `gpt` profile and unchanged tier0 slot list named above, and the version ordering against `2026-12-10.1`.
- The old-ID check asserts the launch succeeds with window 200000 and the "not in any tier" warning, so the fallback behaviour for the retired ID is pinned (an owner-confirmable choice, MF-4); another test asserts that `gpt-6.3-astra` with no slot resolves window 1000000 (MF-4).
- `uv run pytest tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py` passes, and the red run is observed (OWN-2): a temporary tree outside the repository holds a copy of the skill directory `src/superclaude/skills/ccsession-tag/` in which `ccsession-models.json` is replaced by the output of `git show origin/integration:src/superclaude/skills/ccsession-tag/ccsession-models.json`, plus copies of `tests/conftest.py`, `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py` at the same relative paths (the test files take `REPO_ROOT` two levels above themselves, so the copy reads the temporary skill directory and the `_launch` subprocess reads the old data); the new tests run from that tree with `uv run pytest`, exactly the tests named above as red fail, the run is written to `./artifacts/t4-red-green.log`, and the tree is then removed, so no repository file is reverted and nothing needs restoring.

## Phase 3: Documentation and defaults

## Task 5: Carry the xhigh effort setting to gpt-6.3-astra and update its documentation line

Covers: REQ-1444003

Depends on: Task 1

In `src/superclaude/cli/user_settings_defaults.json` rename the `modelSettings` key `gpt-6-astra` (line 18) to `gpt-6.3-astra`, keeping its value `{"effortLevel": "xhigh"}` and the order of the four keys. In `docs/getting-started/installation.md` line 631, replace `modelSettings.gpt-6-astra` with `modelSettings.gpt-6.3-astra` and leave the other three model names and the `{"effortLevel": "xhigh"}` text unchanged. Do not edit any installed user settings file. The installer code in `src/superclaude/cli/install_user_setup.py` (lines 232 and 420) reads this file and needs no change.

Acceptance criteria:
- `user_settings_defaults.json` parses as JSON, has `modelSettings` keys `gpt-6.3-astra`, `gpt-6.1-sol`, `gpt-6-sol`, `gpt-5.6-sol` in that order, each `{"effortLevel": "xhigh"}`, and no `gpt-6-astra` key.
- `docs/getting-started/installation.md` line 631 names `modelSettings.gpt-6.3-astra, .gpt-6.1-sol, .gpt-6-sol, .gpt-5.6-sol` with the same `xhigh` value text.
- `uv run pytest tests/cli/test_install_user_setup.py` passes (it reads this file at lines 115 and 672 and holds no Astra literal).
- The compatibility of Astra 6.3 with this effort value is not claimed here; Task 9 records it as `works`, `failed` or `not run`.

## Task 6: Update the Astra placement and status in MODEL-TIERS.md without inventing scores or prices

Depends on: Task 1

In `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`: in the Tier 0 row (line 105) name `GPT 6.3 Astra (`gpt-6.3-astra`)` first, in place of `GPT-6 Astra (`gpt-6-astra`)`, and `Claude Fable 5.1 (`claude-fable-5-1`)` second (OWN-1: the row lists models in failover order); keep the existing range and price cells but add a short note in the Tier 0 row or directly under the table that the intelligence 57 and the prices are the earlier GPT-6 Astra measurements, not Astra 6.3 results. In the Tier 0 versus Tier 1a note (lines 113-119) keep every score but attribute them to GPT-6 Astra by name as the measured model, and say that GPT 6.3 Astra holds the place with no score of its own. In table 2a (line 154) and the OpenAI table of section 3 (line 210) change the `GPT-6 Astra` status from `**Tier 0**` to `Removed (replaced in Tier 0 by GPT 6.3 Astra)` and keep its scores and prices; add one `GPT 6.3 Astra` row to each table with status `**Tier 0**`, every score and price cell `n/a`, and in table 2a the Gateway cell `yes` plus a new footnote marker. Add that footnote after the last existing footnote (the next unused letter after `[m]`): the gateway model-list check on 2026-12-17 returned `gpt-6.3-astra` next to `gpt-6-astra` and `gpt-6.2-astra`; a listing is not proof of a successful response or of the context size; maximum context is UNVERIFIED; the 850000 tier window and the effort setting are recorded in the real-model evidence of this package as `works`, `failed` or `not run`. Leave the GPT-6.2 Astra candidate rows (lines 151 and 208) and footnote `[l]` (lines 383-387) exactly as they are.

Acceptance criteria:
- Tier 0 in the table names `gpt-6.3-astra` first, ahead of `claude-fable-5-1` (OWN-1); the Tier 0 window stays 850K.
- The new `GPT 6.3 Astra` rows hold `n/a` in every score and price cell, so no number is attributed to the new model; the GPT-6 Astra row keeps its old numbers with the changed status.
- The GPT-6.2 Astra candidate rows and footnote `[l]` are unchanged (`git diff` shows no hunk on lines 151, 208 or 383-387).
- `uv run pytest tests/unit/test_cli_install.py` still passes (it lists this file among the installed skill files).

## Task 7: Update the live Astra examples in the ccsession README

Depends on: Task 6

In `src/superclaude/skills/ccsession-tag/README.md` change line 624 to `ccsession notes --model gpt-6.3-astra   # start on this model; fallback within its tier` (keep the column alignment of the comment) and the example model name on line 860 to `gpt-6.3-astra`. Change no other line of the README.

Acceptance criteria:
- `git diff` of the README shows only those two lines, and `gpt-6-astra` no longer appears in the file.
- After all Part A edits, `make sync-dev` followed by `make verify-sync` reports the `src/` and `.claude/` copies in agreement, and `git status --short` shows only allowed files, the package files and no staged `.claude/` path.
- `make lint` and `uv run pytest tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py tests/cli/test_install_user_setup.py tests/review/ tests/skills/test_model_alias_policy.py` pass; the full `uv run pytest` result is recorded in `./artifacts/t7-full-suite.log`, with any failure unrelated to Astra named as pre-existing rather than hidden.

## Phase 4: Coder hand-off and real-model evidence

## Task 8: Write the Coder follow-up hand-off note

Covers: REQ-1444002

Depends on: Task 1

Write `./artifacts/part-b-coder-handoff.md`, the input for the separate Coder issue and worktree that the coordinator starts. It states, as facts from the issue text and marked as not re-read from the Coder repository in this run: the Tier 0 slots in `templates/VSCode-AIDev02/image/aienv.d/defaults.sh` are changed by Coder issue 691 (another worker), not by this plan (OWN-1), so the note records the expected end state: `T0Model01=gpt-6.3-astra` with `T0Model01_WINDOW=850000` and `T0Model02=claude-fable-5-1` with `T0Model02_WINDOW=1000000`, every other ID, window and the ordering unchanged; issue 691 owns that edit and the `CCSESSION_MODEL_ORDER` word position is whatever issue 691 settles; `defaults.sha256` regenerated with `cd templates/VSCode-AIDev02/image/aienv.d && sha256sum defaults.sh > defaults.sha256`; `VERSION` bumped to a value newer than `20261217-1`; a `CHANGELOG.md` entry that includes a rollback line; the local gate commands `bash templates/VSCode-AIDev02/image/bin/aienv-allowlist-check templates/VSCode-AIDev02/image/aienv.d/defaults.sh` and `(cd templates/VSCode-AIDev02/image/aienv.d && sha256sum -c defaults.sha256)`; the merge order (this IronClaude pull request first, the Coder pull request second, the person-run integration-to-master release, which puts the picker entry on the master raw URL that non-tier users read, waits for the proof gate too (MF-5), issue 1444 stays open until both are merged and both pull requests are linked on it); the proof gate (MF-1: the Coder pull request is not merged until `./artifacts/t9-real-model-launch.md` starts with `result: works`, or the owner accepts the risk in writing on issue 1444; Task 9 writes that file after this note, so the note states the gate and does not depend on it); and the rollback order (revert the Coder change first, recompute the checksum and bump the version, then revert IronClaude and publish a newer model-data version). It also records the consequence that between the two merges, before the Coder change, the workspace slot `T0Model02` still names `gpt-6-astra` and `T0Model01` still names `claude-fable-5-1`, and `model_window` still resolves from the slot (OWN-1).

Acceptance criteria:
- `./artifacts/part-b-coder-handoff.md` exists and names the expected Tier 0 end state of `defaults.sh` (owned by Coder issue 691, OWN-1), the checksum command, the `VERSION` floor `20261217-1`, the changelog rollback line, the two gate commands, the merge order and the proof gate on `./artifacts/t9-real-model-launch.md` (MF-1) exactly as listed above.
- No file in the Coder repository is read for writing or edited, and `git status --short` shows no path outside this repository.

## Task 9: Record the gateway inventory check and the real-model launch result as evidence

Covers: REQ-1444003

Depends on: Task 5

Run the gateway inventory check of the issue's test plan without printing the key: `curl -fsS --max-time 20 -H "Authorization: Bearer $LITELLM_API_KEY" http://192.168.133.101:4000/cli/v1/models | jq -er '.data[].id | select(. == "gpt-6.3-astra")'`, and write the outcome to `./artifacts/t9-gateway-inventory.md` (line 1 `result: works|failed|not run` (MF-2): `works` means the exact ID was printed, `failed` means the gateway answered and the ID is absent, `not run` means no attempt could be made, for example the variable is unset or the gateway is unreachable or rejects the key; read the `curl` and `jq` exit statuses separately (`PIPESTATUS`): any `curl` failure, including a timeout or an HTTP error, is `not run`; a successful `curl` followed by `jq` exit 4 (no output) is `failed`; a `jq` exit of 2 or 5 (the body is not the expected JSON) is `not run`, with the reason recorded (R2-M4, OWN-2); the file holds the ID or the reason). Then write `./artifacts/t9-real-model-launch.md` for the real ccsession launch `ccsession notes --model gpt-6.3-astra` followed by one small request. That launch does not wait for the merges (MF-2): it runs in a test workspace that holds a slot override (`T0Model01=gpt-6.3-astra`, `T0Model01_WINDOW=850000`, with `T0Model02=claude-fable-5-1` and `T0Model02_WINDOW=1000000`; OWN-1) and the Task 5 key, built without editing an installed user settings file: the workspace's own settings file receives the `modelSettings.gpt-6.3-astra` key copied from the edited `user_settings_defaults.json`, `make sync-dev` and then `make verify-sync` run before the launch (OWN-2), and the launch runs the edited and synced `ccsession`, not the installed older copy, and the evidence names the environment variable that held the gateway credential (name only) (R2-M2). This session's launch rules forbid starting another session, so unless a launch is truly performed the file says `result: not run` with the reason and the exact steps for the owner. `result: works` is true only when all of these hold: the served ID equals the requested ID, read from the proxy log and the gateway request log (a response id or the model list is not proof); no substitute answered; the window 850000 is observed from slot source `T0Model01` (a configured launcher value: it shows the setting, not that the model accepts 850000, unless a provider-side limit is read; R2-M1); and the `xhigh` effort setting was accepted. `result: failed` means a launch was performed and any of these is false; `result: not run` means no launch was performed. A performed launch records the requested ID and the served ID on separate lines, whether any substitute answered, the observed window with its slot source, and the effort observation.

Acceptance criteria:
- `./artifacts/t9-gateway-inventory.md` exists, starts with `result: works`, `result: failed` or `result: not run` (MF-2), and holds the exact printed ID or the reason; the key value appears nowhere in it.
- `./artifacts/t9-real-model-launch.md` exists and starts with `result: works`, `result: failed` or `result: not run` (MF-2); a `works` result lists requested and served IDs on separate lines (equal, read from the proxy log and the gateway request log), no substitute, the window 850000 from slot source `T0Model01` and the accepted effort observation; a model-list match alone is never recorded as `works`.
- A `failed` or `not run` result for either check is carried into the final report under its own state and never described as passed.
- The first line of `./artifacts/t9-real-model-launch.md` is the result line that the Task 8 proof gate reads (MF-1).
