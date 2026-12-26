argv: uv run pytest tests/unit/test_ccsession_tiers.py -p no:cacheprovider -q -k 'test_validate_rejects_wrong_alias_types or test_validate_alias_checks_are_unchanged'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=30 of=37 truncated=no
raw: .dev/evidence/TASK-WF-plan05GatewayHel-20261226-051104/t1-failing-run-20261226T052734Z-d8755f56.log sha256=d8755f56a7b68b565855cbd815a2f8a43e05ebdedb90b6eda4ab61a27b60f6e2 bytes=2603 lines=37 redactions=0
@@ raw 2-26 sha256=d5a3e875f106608f36a824c99be9c8fe46e546154b217203f344bbd5ecd5a7f5
=================================== FAILURES ===================================
________________ test_validate_rejects_wrong_alias_types[None] _________________
tests/unit/test_ccsession_tiers.py:5171: in test_validate_rejects_wrong_alias_types
    assert models.validate(_data_with_aliases(aliases))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/superclaude/skills/ccsession-tag/models.py:162: in validate
    names = [name] + list(p.get("aliases", []))
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: 'NoneType' object is not iterable
__________________ test_validate_rejects_wrong_alias_types[5] __________________
tests/unit/test_ccsession_tiers.py:5171: in test_validate_rejects_wrong_alias_types
    assert models.validate(_data_with_aliases(aliases))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/superclaude/skills/ccsession-tag/models.py:162: in validate
    names = [name] + list(p.get("aliases", []))
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: 'int' object is not iterable
________________ test_validate_rejects_wrong_alias_types[True] _________________
tests/unit/test_ccsession_tiers.py:5171: in test_validate_rejects_wrong_alias_types
    assert models.validate(_data_with_aliases(aliases))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/superclaude/skills/ccsession-tag/models.py:162: in validate
    names = [name] + list(p.get("aliases", []))
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: 'bool' object is not iterable
@@ raw 33-37 sha256=2af7901eddf3cc1d268ce5b0546aee418985e3615935b144fb66c28cda60df15
=========================== short test summary info ============================
FAILED tests/unit/test_ccsession_tiers.py::test_validate_rejects_wrong_alias_types[None]
FAILED tests/unit/test_ccsession_tiers.py::test_validate_rejects_wrong_alias_types[5]
FAILED tests/unit/test_ccsession_tiers.py::test_validate_rejects_wrong_alias_types[True]
3 failed, 1 passed, 332 deselected, 1 warning in 96.30s (0:01:36)
