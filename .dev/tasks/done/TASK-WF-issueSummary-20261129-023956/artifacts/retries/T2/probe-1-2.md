df693f49e17b496e94dc21f6d644561102c6177b
# Family probe

## location-fixture-scanner-reach

Defect form: two negative path rows lie outside the original scanner roots, so they cannot raise its rejection assertion. The location helper itself correctly rejects them.

Command: `git grep -n -E 'TIER_TEXT_DIRS|agents-extra|agents.md|_gateway_text_allowed|pytest.raises' -- tests/skills/test_model_alias_policy.py`

before:
```text
tests/skills/test_model_alias_policy.py:76:TIER_TEXT_DIRS = ("agents", "commands", "skills", "cli", "hooks", "core")
tests/skills/test_model_alias_policy.py:121:def _gateway_text_allowed(rel: str) -> bool:
tests/skills/test_model_alias_policy.py:145:    for name in TIER_TEXT_DIRS:
tests/skills/test_model_alias_policy.py:153:            if _gateway_text_allowed(rel):
tests/skills/test_model_alias_policy.py:355:        ("agents-extra/example.md", False),
tests/skills/test_model_alias_policy.py:356:        ("agents.md", False),
tests/skills/test_model_alias_policy.py:377:    assert _gateway_text_allowed(_rel(target)) == allowed
tests/skills/test_model_alias_policy.py:381:        with pytest.raises(AssertionError):
```

after: The same command reports unchanged hits at76,121,145,153,355,356,377; a new scanner-root guard at378; and the assertion at383. Every location-helper case remains, and scanner assertions remain for all paths in its original roots. The only code change is the two-line guard.

Coupled sites: line76 defines scanner reach; lines145-153 consume it; lines355-356 are out-of-reach fixtures; lines377-382 combine helper and scanner assertions. Keep every helper assertion and skip only the scanner assertion for paths outside its declared roots. Do not broaden the production scan or remove boundary cases. Preserve the original failing log and write the corrected run to t2-tests-fixed.log instead of deleting negative evidence.
