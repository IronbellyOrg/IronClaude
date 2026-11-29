# Widening record (tests where the short allowed environment needed one more name)

| Test | Site | Name passed | Reader of the name | Why |
|---|---|---|---|---|
| `test_private_addon_profiles_never_download_model_data` | `_addon_launch` in `tests/unit/test_ccsession_tag.py` | `CCSESSION_MODELS_URL`, passed by the test as `models_url=server.url` on both launches | `src/superclaude/skills/ccsession-tag/models.py:303` | The test points the model-data download at a local `_DataServer`; without it the launcher downloads from the default address and the test sees no request. |
| `test_model_list_update_note_goes_to_stderr_at_launch` | `_addon_launch` in `tests/unit/test_ccsession_tag.py` | `CCSESSION_MODELS_URL`, passed by the test as `models_url=server.url` | `src/superclaude/skills/ccsession-tag/models.py:303` | Same: the update note appears only when the local server answers. |

Revision after the pull request 936 review (Augment, medium): `_addon_launch` first copied `CCSESSION_MODELS_URL` from `os.environ` whenever it was set, so a value exported by the test runner could reach the launched script. It no longer reads `os.environ` for that name: it takes a keyword-only `models_url` argument and sets the name only when a test passes one. The helper `_allowed_env` is therefore not widened by this name, and no tester value is added to any launch. The name is not a TOKEN, KEY, SECRET or PASSWORD name.

## Tier file (Task 4)

Three tests of `tests/unit/test_ccsession_tiers.py` set a variable with `monkeypatch.setenv` and relied on the whole-environment copy to hand it to the launched script. None of them needed the helper widened: each now passes its own value to the launch by name, so no value of the tester's reaches the script.

| Test | What changed | Name passed | Reader of the name |
|---|---|---|---|
| `test_limited_owner_keeps_inherited_alias_values` | the three `monkeypatch.setenv` lines became keyword values of `_launch(...)` (extra of `_launch_env`) | `ANTHROPIC_DEFAULT_OPUS_MODEL`, `ANTHROPIC_DEFAULT_SONNET_MODEL`, `ANTHROPIC_DEFAULT_HAIKU_MODEL` | `src/superclaude/skills/ccsession-tag/ccsession:1115-1117` (tier export of the alias variables; a tier the owner may not use keeps the inherited value) and `tests/unit/test_ccsession_tiers.py` `_launch_env` fake claude (`seen.json`) |
| `test_workspace_without_tier1a_and_tier1b_exports_only_its_tiers` | the two `monkeypatch.setenv` lines for the second launch became keyword values of `_launch(...)` | `ANTHROPIC_DEFAULT_OPUS_MODEL`, `ANTHROPIC_DEFAULT_SONNET_MODEL` | same |
| `test_logs_redact_credentials_echoed_in_gateway_errors` | the `monkeypatch.setenv("ANTHROPIC_AUTH_TOKEN", credential)` line was removed and the test's own random `credential` is passed to `start(...)` | `ANTHROPIC_AUTH_TOKEN` (the test's own value, never `os.environ`) | `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:154` (the shim redacts values it finds in its own environment) |

Rule applied (review finding K2): a name containing TOKEN, KEY, SECRET or PASSWORD is never copied from `os.environ`; the test passes its own value.
