argv: uv run pytest tests/contracts/test_arch_lint.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=87 of=94 truncated=no
raw: .dev/evidence/T2/t2-test-before-20261227T214333Z-7af00cb9.log sha256=7af00cb93f16bc835992788f3e692875156ede75934339c496ca14cf8bd931e2 bytes=6546 lines=94 redactions=0
@@ raw 2-74 sha256=1af340411c396ca7ae356271741d435ee80bfbb9b5c93d31b3f99426390c83c1
=================================== FAILURES ===================================
__________ test_a_file_that_cannot_be_checked_is_a_violation[syntax] ___________
tests/contracts/test_arch_lint.py:304: in test_a_file_that_cannot_be_checked_is_a_violation
    assert [v.kind for v in violations] == ["unchecked"]
E   AssertionError: assert [] == ['unchecked']
E     
E     Right contains one more item: 'unchecked'
E     Use -v to get more diff
_________ test_a_file_that_cannot_be_checked_is_a_violation[not-utf8] __________
tests/contracts/test_arch_lint.py:304: in test_a_file_that_cannot_be_checked_is_a_violation
    assert [v.kind for v in violations] == ["unchecked"]
E   AssertionError: assert [] == ['unchecked']
E     
E     Right contains one more item: 'unchecked'
E     Use -v to get more diff
_________ test_a_file_that_cannot_be_checked_is_a_violation[null-byte] _________
tests/contracts/test_arch_lint.py:304: in test_a_file_that_cannot_be_checked_is_a_violation
    assert [v.kind for v in violations] == ["unchecked"]
E   AssertionError: assert [] == ['unchecked']
E     
E     Right contains one more item: 'unchecked'
E     Use -v to get more diff
__________ test_a_file_that_cannot_be_checked_is_a_violation[missing] __________
tests/contracts/test_arch_lint.py:304: in test_a_file_that_cannot_be_checked_is_a_violation
    assert [v.kind for v in violations] == ["unchecked"]
E   AssertionError: assert [] == ['unchecked']
E     
E     Right contains one more item: 'unchecked'
E     Use -v to get more diff
_______________ test_main_fails_on_a_file_that_cannot_be_checked _______________
tests/contracts/test_arch_lint.py:312: in test_main_fails_on_a_file_that_cannot_be_checked
    assert main(["--scan-paths", str(tmp_path)]) == 1
E   AssertionError: assert 0 == 1
E    +  where 0 = main(['--scan-paths', '/tmp/pytest-of-coder/pytest-5370/test_main_fails_on_a_file_that0'])
----------------------------- Captured stdout call -----------------------------
arch-lint: PASS — no contract-constant duplications detected.
_ test_functions_and_unpacked_targets_are_redefinitions[def ID_PATTERNS():{marker}\n    pass\n] _
tests/contracts/test_arch_lint.py:339: in test_functions_and_unpacked_targets_are_redefinitions
    assert len(violations) == 1 and violations[0].name in _CANONICAL_NAMES
E   assert (0 == 1)
E    +  where 0 = len([])
_ test_functions_and_unpacked_targets_are_redefinitions[async def THRESHOLDS():{marker}\n    pass\n] _
tests/contracts/test_arch_lint.py:339: in test_functions_and_unpacked_targets_are_redefinitions
    assert len(violations) == 1 and violations[0].name in _CANONICAL_NAMES
E   assert (0 == 1)
E    +  where 0 = len([])
_ test_functions_and_unpacked_targets_are_redefinitions[ID_PATTERNS, other = 1, 2{marker}\n] _
tests/contracts/test_arch_lint.py:339: in test_functions_and_unpacked_targets_are_redefinitions
    assert len(violations) == 1 and violations[0].name in _CANONICAL_NAMES
E   assert (0 == 1)
E    +  where 0 = len([])
_ test_functions_and_unpacked_targets_are_redefinitions[[other, THRESHOLDS] = 1, 2{marker}\n] _
tests/contracts/test_arch_lint.py:339: in test_functions_and_unpacked_targets_are_redefinitions
    assert len(violations) == 1 and violations[0].name in _CANONICAL_NAMES
E   assert (0 == 1)
E    +  where 0 = len([])
_ test_functions_and_unpacked_targets_are_redefinitions[first, *GATE_FIELD_NAMES = 1, 2{marker}\n] _
tests/contracts/test_arch_lint.py:339: in test_functions_and_unpacked_targets_are_redefinitions
    assert len(violations) == 1 and violations[0].name in _CANONICAL_NAMES
E   assert (0 == 1)
E    +  where 0 = len([])
_ test_functions_and_unpacked_targets_are_redefinitions[(a, (ID_PATTERNS, b)) = 1, (2, 3){marker}\n] _
tests/contracts/test_arch_lint.py:339: in test_functions_and_unpacked_targets_are_redefinitions
    assert len(violations) == 1 and violations[0].name in _CANONICAL_NAMES
E   assert (0 == 1)
E    +  where 0 = len([])
_________ test_an_entity_family_literal_is_flagged_and_names_its_owner _________
tests/contracts/test_arch_lint.py:355: in test_an_entity_family_literal_is_flagged_and_names_its_owner
    assert [v.kind for v in violations] == ["literal-duplicate"]
E   AssertionError: assert [] == ['literal-duplicate']
E     
E     Right contains one more item: 'literal-duplicate'
E     Use -v to get more diff
@@ raw 81-94 sha256=0d3a0ad38389bd8e6889ccb1568f931c84184e16dafb5a3e61d627ae413c1a1c
=========================== short test summary info ============================
FAILED tests/contracts/test_arch_lint.py::test_a_file_that_cannot_be_checked_is_a_violation[syntax]
FAILED tests/contracts/test_arch_lint.py::test_a_file_that_cannot_be_checked_is_a_violation[not-utf8]
FAILED tests/contracts/test_arch_lint.py::test_a_file_that_cannot_be_checked_is_a_violation[null-byte]
FAILED tests/contracts/test_arch_lint.py::test_a_file_that_cannot_be_checked_is_a_violation[missing]
FAILED tests/contracts/test_arch_lint.py::test_main_fails_on_a_file_that_cannot_be_checked
FAILED tests/contracts/test_arch_lint.py::test_functions_and_unpacked_targets_are_redefinitions[def ID_PATTERNS():{marker}\n    pass\n]
FAILED tests/contracts/test_arch_lint.py::test_functions_and_unpacked_targets_are_redefinitions[async def THRESHOLDS():{marker}\n    pass\n]
FAILED tests/contracts/test_arch_lint.py::test_functions_and_unpacked_targets_are_redefinitions[ID_PATTERNS, other = 1, 2{marker}\n]
FAILED tests/contracts/test_arch_lint.py::test_functions_and_unpacked_targets_are_redefinitions[[other, THRESHOLDS] = 1, 2{marker}\n]
FAILED tests/contracts/test_arch_lint.py::test_functions_and_unpacked_targets_are_redefinitions[first, *GATE_FIELD_NAMES = 1, 2{marker}\n]
FAILED tests/contracts/test_arch_lint.py::test_functions_and_unpacked_targets_are_redefinitions[(a, (ID_PATTERNS, b)) = 1, (2, 3){marker}\n]
FAILED tests/contracts/test_arch_lint.py::test_an_entity_family_literal_is_flagged_and_names_its_owner
12 failed, 20 passed, 1 warning in 1.83s
