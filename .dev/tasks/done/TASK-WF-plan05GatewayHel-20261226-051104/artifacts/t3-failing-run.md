argv: uv run pytest tests/unit/test_ccsession_tiers.py -p no:cacheprovider -q -k test_bad_content_length_gets_400
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=30 of=63 truncated=no
raw: .dev/evidence/TASK-WF-plan05GatewayHel-20261226-051104/t3-failing-run-20261226T053444Z-3660468e.log sha256=3660468eb0353e14daf3d1a47889b84b50c439d5917c37bf1d75cc7033cb38e6 bytes=4236 lines=63 redactions=0
@@ raw 28-52 sha256=047dc8d7b4f6768b75cd90942a0090185d9915122054469f5f18b783ae936a62
=================================== FAILURES ===================================
____________________ test_bad_content_length_gets_400[abc-] ____________________
tests/unit/test_ccsession_tiers.py:5273: in test_bad_content_length_gets_400
    assert head.split(b"\r\n")[0].split()[1:2] == [b"400"], reply[:200]
E   AssertionError: b''
E   assert [] == [b'400']
E     
E     Right contains one more item: b'400'
E     Use -v to get more diff
____________________ test_bad_content_length_gets_400[-1-] _____________________
tests/unit/test_ccsession_tiers.py:5273: in test_bad_content_length_gets_400
    assert head.split(b"\r\n")[0].split()[1:2] == [b"400"], reply[:200]
E   AssertionError: b''
E   assert [] == [b'400']
E     
E     Right contains one more item: b'400'
E     Use -v to get more diff
_____________ test_bad_content_length_gets_400[abc-{"model":"x"}] ______________
tests/unit/test_ccsession_tiers.py:5273: in test_bad_content_length_gets_400
    assert head.split(b"\r\n")[0].split()[1:2] == [b"400"], reply[:200]
E   AssertionError: b''
E   assert [] == [b'400']
E     
E     Right contains one more item: b'400'
E     Use -v to get more diff
@@ raw 59-63 sha256=a96b38ff544dc24e9aabd8cf319426b41ee91ed14146663b0fd4209657161a15
=========================== short test summary info ============================
FAILED tests/unit/test_ccsession_tiers.py::test_bad_content_length_gets_400[abc-]
FAILED tests/unit/test_ccsession_tiers.py::test_bad_content_length_gets_400[-1-]
FAILED tests/unit/test_ccsession_tiers.py::test_bad_content_length_gets_400[abc-{"model":"x"}]
3 failed, 345 deselected, 1 warning in 7.47s
