argv: uv run pytest tests/skills/test_implement_launch_alias.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=93 of=100 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-041733/t1-red-20261227T042353Z-b17c54ef.log sha256=b17c54ef035ab93656d53af7183a19a6b38a69a36663e760c7b26ca6c6404408 bytes=7654 lines=100 redactions=0
@@ raw 2-84 sha256=83552aa34408633de1d227101ddfac3b57663572ada44dea95d4e07427c9e4b6
=================================== FAILURES ===================================
__________________ test_every_pin_passes_on_the_changed_text ___________________
tests/skills/test_implement_launch_alias.py:224: in test_every_pin_passes_on_the_changed_text
    assert failed_pins(_RETRY) == []
E   AssertionError: assert ['launch-rule...tions-differ'] == []
E     
E     Left contains 6 more items, first extra item: 'launch-rule'
E     Use -v to get more diff
__________ test_mutation_fails_exactly_its_pins[rule sonnet to opus] ___________
tests/skills/test_implement_launch_alias.py:232: in test_mutation_fails_exactly_its_pins
    failed = set(failed_pins(_mutate(_RETRY, old, new)))
                             ^^^^^^^^^^^^^^^^^^^^^^^^^
tests/skills/test_implement_launch_alias.py:171: in _mutate
    assert text.count(old) == 1, f"mutation anchor not unique: {old!r}"
E   AssertionError: mutation anchor not unique: 'is `sonnet` for every adviser'
E   assert 0 == 1
E    +  where 0 = <built-in method count of str object at 0x276632f0>('is `sonnet` for every adviser')
E    +    where <built-in method count of str object at 0x276632f0> = '# Escalating QA retry ladder\n\nLoaded when A2 (the one fix pass) still fails review, or when resume finds a `retry` ...lows it unless this run carries `--commit-tasks`; then the accepted task is committed at the next boundary, FR-073).\n'.count
________ test_mutation_fails_exactly_its_pins[sentence sonnet to opus] _________
tests/skills/test_implement_launch_alias.py:232: in test_mutation_fails_exactly_its_pins
    failed = set(failed_pins(_mutate(_RETRY, old, new)))
                             ^^^^^^^^^^^^^^^^^^^^^^^^^
tests/skills/test_implement_launch_alias.py:171: in _mutate
    assert text.count(old) == 1, f"mutation anchor not unique: {old!r}"
E   AssertionError: mutation anchor not unique: 'is launched on `sonnet`, and a pick whose id'
E   assert 0 == 1
E    +  where 0 = <built-in method count of str object at 0x276632f0>('is launched on `sonnet`, and a pick whose id')
E    +    where <built-in method count of str object at 0x276632f0> = '# Escalating QA retry ladder\n\nLoaded when A2 (the one fix pass) still fails review, or when resume finds a `retry` ...lows it unless this run carries `--commit-tasks`; then the accepted task is committed at the next boundary, FR-073).\n'.count
____________ test_mutation_fails_exactly_its_pins[except adviser B] ____________
tests/skills/test_implement_launch_alias.py:233: in test_mutation_fails_exactly_its_pins
    assert failed == expected, (
E   AssertionError: except adviser B: expected pins ['region-sentence'], got ['alias-count', 'escalations-differ', 'launch-rule', 'line-181', 'region-sentence', 'table']
E   assert {'alias-count...nce', 'table'} == frozenset({'region-sentence'})
E     
E     Extra items in the left set:
E     'line-181'
E     'escalations-differ'
E     'launch-rule'
E     'alias-count'
E     'table'
E     Use -v to get more diff
___________ test_mutation_fails_exactly_its_pins[gpt spawn sentence] ___________
tests/skills/test_implement_launch_alias.py:233: in test_mutation_fails_exactly_its_pins
    assert failed == expected, (
E   AssertionError: gpt spawn sentence: expected pins ['no-model-ids'], got ['alias-count', 'escalations-differ', 'launch-rule', 'line-181', 'no-model-ids', 'region-sentence', 'table']
E   assert {'alias-count...entence', ...} == frozenset({'no-model-ids'})
E     
E     Extra items in the left set:
E     'region-sentence'
E     'line-181'
E     'escalations-differ'
E     'launch-rule'
E     'alias-count'
E     'table'
E     Use -v to get more diff
_______ test_mutation_fails_exactly_its_pins[strongest reachable model] ________
tests/skills/test_implement_launch_alias.py:233: in test_mutation_fails_exactly_its_pins
    assert failed == expected, (
E   AssertionError: strongest reachable model: expected pins ['line-181'], got ['alias-count', 'escalations-differ', 'launch-rule', 'line-181', 'region-sentence', 'table']
E   assert {'alias-count...nce', 'table'} == frozenset({'line-181'})
E     
E     Extra items in the left set:
E     'region-sentence'
E     'escalations-differ'
E     'launch-rule'
E     'alias-count'
E     'table'
E     Use -v to get more diff
_____ test_mutation_fails_exactly_its_pins[sonnet executor clause removed] _____
tests/skills/test_implement_launch_alias.py:232: in test_mutation_fails_exactly_its_pins
    failed = set(failed_pins(_mutate(_RETRY, old, new)))
                             ^^^^^^^^^^^^^^^^^^^^^^^^^
tests/skills/test_implement_launch_alias.py:171: in _mutate
    assert text.count(old) == 1, f"mutation anchor not unique: {old!r}"
E   AssertionError: mutation anchor not unique: 'also when the executor itself is on `sonnet`, '
E   assert 0 == 1
E    +  where 0 = <built-in method count of str object at 0x276632f0>('also when the executor itself is on `sonnet`, ')
E    +    where <built-in method count of str object at 0x276632f0> = '# Escalating QA retry ladder\n\nLoaded when A2 (the one fix pass) still fails review, or when resume finds a `retry` ...lows it unless this run carries `--commit-tasks`; then the accepted task is committed at the next boundary, FR-073).\n'.count
_______ test_every_adviser_launches_on_sonnet_also_for_a_sonnet_executor _______
tests/skills/test_implement_launch_alias.py:437: in test_every_adviser_launches_on_sonnet_also_for_a_sonnet_executor
    assert "escalations-differ" not in failed_pins(_RETRY)
E   AssertionError: assert 'escalations-differ' not in ['launch-rule', 'alias-count', 'region-sentence', 'line-181', 'table', 'escalations-differ']
E    +  where ['launch-rule', 'alias-count', 'region-sentence', 'line-181', 'table', 'escalations-differ'] = failed_pins('# Escalating QA retry ladder\n\nLoaded when A2 (the one fix pass) still fails review, or when resume finds a `retry` ...lows it unless this run carries `--commit-tasks`; then the accepted task is committed at the next boundary, FR-073).\n')
@@ raw 91-100 sha256=2b35e04182ab4f74743e00b35dea31bcb4a94756b525a164234193dd6733dc02
=========================== short test summary info ============================
FAILED tests/skills/test_implement_launch_alias.py::test_every_pin_passes_on_the_changed_text
FAILED tests/skills/test_implement_launch_alias.py::test_mutation_fails_exactly_its_pins[rule sonnet to opus]
FAILED tests/skills/test_implement_launch_alias.py::test_mutation_fails_exactly_its_pins[sentence sonnet to opus]
FAILED tests/skills/test_implement_launch_alias.py::test_mutation_fails_exactly_its_pins[except adviser B]
FAILED tests/skills/test_implement_launch_alias.py::test_mutation_fails_exactly_its_pins[gpt spawn sentence]
FAILED tests/skills/test_implement_launch_alias.py::test_mutation_fails_exactly_its_pins[strongest reachable model]
FAILED tests/skills/test_implement_launch_alias.py::test_mutation_fails_exactly_its_pins[sonnet executor clause removed]
FAILED tests/skills/test_implement_launch_alias.py::test_every_adviser_launches_on_sonnet_also_for_a_sonnet_executor
8 failed, 7 passed, 1 warning in 44.87s
