start=3bdd52c763fdfb0268c9d4b337b6b1277312a976 tree=3dd54e8f53b6c206571fb86e8da035778b348a62
T5.AC1 met: local-gateway-alias-proxy.py:741-754; tests/unit/test_ccsession_tiers.py:4778-4783, 878-880
T5.AC2 met: tests/unit/test_ccsession_tiers.py:4745-4770
T5.AC3 unmet (F1.1): local-gateway-alias-proxy.py:751; models.py:814
T5.AC4 met: local-gateway-alias-proxy.py:714-715; tests/unit/test_ccsession_tiers.py:4809-4814
T5.AC5 met: artifacts/t5-test.log:2, :6; tests/unit/test_ccsession_tiers.py:860
F1.1 sev=blocking trigger=B1 ac=T5.AC3 at=src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:751 anchor="the name in it keeps only letters, digits and `._-[]` and is at most 128 characters" chk=y,n,n,n family=refusal-name-cap fix=Cut the family to 128 characters in the refusal text (`{family[:128]}` at src/superclaude/skills/ccsession-tag/models.py:814), and add a case with `"claude-gw-current-" + "a" * 500` that checks both the log line and the reply first=A1 origin=new: A very long family name is not cut in the refusal reason.
