argv: uv run pytest -p no:cacheprovider -q tests/swarm/test_done_sentinel.py -k 'failed_transport_build or empty_model_list_ends' -rA
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=43 of=50 truncated=no
raw: .dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/t3-fail-20261226T050006Z-ac5d1566.log sha256=ac5d15660341a4c200d8741c6307b37f21408f752cbee9691c1e1f9fe269ad27 bytes=4420 lines=50 redactions=0
@@ raw 2-39 sha256=3283f7fbb50c13fc8a02fc2930629945b27df2a9a9913e3a7e8442559f1d05fb
=================================== FAILURES ===================================
_________ test_failed_transport_build_ends_with_a_failed_result[True] __________
tests/swarm/test_done_sentinel.py:328: in test_failed_transport_build_ends_with_a_failed_result
    _assert_failed_status_line(result, out, count)
tests/swarm/test_done_sentinel.py:336: in _assert_failed_status_line
    assert result.stderr.splitlines()[-1] == line, result.stderr
E   AssertionError: swarm run: cannot construct 'stub' transport -- T2 proxy env contract incomplete; missing: T2ProxyUrl. Set T2ProxyUrl, T2ProxyKey, and at least one T2Model01..9 slot (GLM slots are not used).
E     
E   assert 'swarm run: c...re not used).' == 'swarm run: s...contract.yaml'
E     
E     - swarm run: status=failed succeeded=0/3; see /tmp/pytest-of-coder/pytest-2396/test_failed_transport_build_en0/out/return-contract.yaml
E     + swarm run: cannot construct 'stub' transport -- T2 proxy env contract incomplete; missing: T2ProxyUrl. Set T2ProxyUrl, T2ProxyKey, and at least one T2Model01..9 slot (GLM slots are not used).
_________ test_failed_transport_build_ends_with_a_failed_result[False] _________
tests/swarm/test_done_sentinel.py:328: in test_failed_transport_build_ends_with_a_failed_result
    _assert_failed_status_line(result, out, count)
tests/swarm/test_done_sentinel.py:336: in _assert_failed_status_line
    assert result.stderr.splitlines()[-1] == line, result.stderr
E   AssertionError: swarm run: cannot construct 'stub' transport -- T2 proxy env contract incomplete; missing: T2ProxyUrl. Set T2ProxyUrl, T2ProxyKey, and at least one T2Model01..9 slot (GLM slots are not used).
E     
E   assert 'swarm run: c...re not used).' == 'swarm run: s...contract.yaml'
E     
E     - swarm run: status=failed succeeded=0/3; see /tmp/pytest-of-coder/pytest-2396/test_failed_transport_build_en1/out/return-contract.yaml
E     + swarm run: cannot construct 'stub' transport -- T2 proxy env contract incomplete; missing: T2ProxyUrl. Set T2ProxyUrl, T2ProxyKey, and at least one T2Model01..9 slot (GLM slots are not used).
_____ test_empty_model_list_ends_with_a_failed_result_and_the_status_line ______
tests/swarm/test_done_sentinel.py:356: in test_empty_model_list_ends_with_a_failed_result_and_the_status_line
    _assert_failed_status_line(result, out, count)
tests/swarm/test_done_sentinel.py:336: in _assert_failed_status_line
    assert result.stderr.splitlines()[-1] == line, result.stderr
E   AssertionError: swarm run: preflight FAILED (1 rule(s))
E       - inv007.env_missing @ workers.models: Configured model pool is empty (INV-007). Emit failed/env-missing contract when output dir is creatable; bare abort otherwise (OQ-008).
E     swarm run: env-missing return-contract: /tmp/pytest-of-coder/pytest-2396/test_empty_model_list_ends_wit0/out/return-contract.yaml
E     
E   assert 'swarm run: e...contract.yaml' == 'swarm run: s...contract.yaml'
E     
E     - swarm run: status=failed succeeded=0/3; see /tmp/pytest-of-coder/pytest-2396/test_empty_model_list_ends_wit0/out/return-contract.yaml
E     ?             ^^  ^^^ ------- ^^^^^^^^^^^^^^^
E     + swarm run: env-missing return-contract: /tmp/pytest-of-coder/pytest-2396/test_empty_model_list_ends_wit0/out/return-contract.yaml
E     ?            ++++++ ^^^^^^^  ^^^^^^^^  ^^
@@ raw 46-50 sha256=7e795525a24c743fb3995f9e39f10cc8a6b18b43b7aae7d98373c7b1e04249c0
=========================== short test summary info ============================
FAILED tests/swarm/test_done_sentinel.py::test_failed_transport_build_ends_with_a_failed_result[True]
FAILED tests/swarm/test_done_sentinel.py::test_failed_transport_build_ends_with_a_failed_result[False]
FAILED tests/swarm/test_done_sentinel.py::test_empty_model_list_ends_with_a_failed_result_and_the_status_line
3 failed, 21 deselected, 1 warning in 7.03s
