argv: uv run pytest tests/unit/test_ccsession_tiers.py -p no:cacheprovider -q -k 'test_model_list_says_the_gateway_is_unreachable or test_model_list_passes_on_a_complete_gateway_error'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=86 of=93 truncated=no
raw: .dev/evidence/TASK-WF-plan05GatewayHel-20261226-051104/t5-failing-run-20261226T054355Z-cce0470b.log sha256=cce0470bdd93c6ab240d4ab8a216cd712ba15031256a41167f9e9dd617d60d30 bytes=6571 lines=93 redactions=0
@@ raw 2-81 sha256=fbef24f9c07c1d7d78378cf7aaeefdea1519e232adfa705f43346ea779e4ee4b
=================================== FAILURES ===================================
_________ test_model_list_says_the_gateway_is_unreachable[closed-port] _________
tests/unit/test_ccsession_tiers.py:5363: in test_model_list_says_the_gateway_is_unreachable
    status, body = _get(
tests/unit/test_ccsession_tiers.py:5328: in _get
    with urllib.request.urlopen(url, timeout=20) as resp:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/urllib/request.py:216: in urlopen
    return opener.open(url, data, timeout)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/urllib/request.py:519: in open
    response = self._open(req, data)
               ^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/urllib/request.py:536: in _open
    result = self._call_chain(self.handle_open, protocol, protocol +
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/urllib/request.py:496: in _call_chain
    result = func(*args)
             ^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/urllib/request.py:1377: in http_open
    return self.do_open(http.client.HTTPConnection, req)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/urllib/request.py:1352: in do_open
    r = h.getresponse()
        ^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/http/client.py:1415: in getresponse
    response.begin()
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/http/client.py:330: in begin
    version, status, reason = self._read_status()
                              ^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/http/client.py:299: in _read_status
    raise RemoteDisconnected("Remote end closed connection without"
E   http.client.RemoteDisconnected: Remote end closed connection without response
_________ test_model_list_says_the_gateway_is_unreachable[cut-off-200] _________
tests/unit/test_ccsession_tiers.py:5374: in test_model_list_says_the_gateway_is_unreachable
    status, body = _get(start(GW_PROXY_UPSTREAM=gateway.url) + "/v1/models")
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/unit/test_ccsession_tiers.py:5328: in _get
    with urllib.request.urlopen(url, timeout=20) as resp:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/urllib/request.py:216: in urlopen
    return opener.open(url, data, timeout)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/urllib/request.py:519: in open
    response = self._open(req, data)
               ^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/urllib/request.py:536: in _open
    result = self._call_chain(self.handle_open, protocol, protocol +
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/urllib/request.py:496: in _call_chain
    result = func(*args)
             ^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/urllib/request.py:1377: in http_open
    return self.do_open(http.client.HTTPConnection, req)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/urllib/request.py:1352: in do_open
    r = h.getresponse()
        ^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/http/client.py:1415: in getresponse
    response.begin()
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/http/client.py:330: in begin
    version, status, reason = self._read_status()
                              ^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/http/client.py:299: in _read_status
    raise RemoteDisconnected("Remote end closed connection without"
E   http.client.RemoteDisconnected: Remote end closed connection without response
_________ test_model_list_says_the_gateway_is_unreachable[cut-off-500] _________
tests/unit/test_ccsession_tiers.py:5377: in test_model_list_says_the_gateway_is_unreachable
    assert status == 502
E   assert 500 == 502
___________ test_model_list_says_the_gateway_is_unreachable[timeout] ___________
tests/unit/test_ccsession_tiers.py:5360: in test_model_list_says_the_gateway_is_unreachable
    status, body = _model_list_in_process(monkeypatch)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/unit/test_ccsession_tiers.py:5349: in _model_list_in_process
    handler._handle_models()
src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:803: in _handle_models
    resp = urllib.request.urlopen(req, timeout=10)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/unit/test_ccsession_tiers.py:5342: in timing_out
    raise TimeoutError("timed out")
E   TimeoutError: timed out
@@ raw 88-93 sha256=81b269ecb06324e34906d2347fa3a9175a39d5643b2528fa4b641479a75691d3
=========================== short test summary info ============================
FAILED tests/unit/test_ccsession_tiers.py::test_model_list_says_the_gateway_is_unreachable[closed-port]
FAILED tests/unit/test_ccsession_tiers.py::test_model_list_says_the_gateway_is_unreachable[cut-off-200]
FAILED tests/unit/test_ccsession_tiers.py::test_model_list_says_the_gateway_is_unreachable[cut-off-500]
FAILED tests/unit/test_ccsession_tiers.py::test_model_list_says_the_gateway_is_unreachable[timeout]
4 failed, 1 passed, 351 deselected, 1 warning in 3.28s
