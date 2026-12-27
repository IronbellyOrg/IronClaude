argv: timeout 120 uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=134 of=135 truncated=no
raw: .dev/evidence/TASK-WF-part07Source-20261227-142155/t2-red-4-20261227T143758Z-201bb286.log sha256=201bb286317aec134cc975f24f959a842e5cae010cae5aedf45b39e3e4eaaa18 bytes=10457 lines=135 redactions=0
@@ raw 2-135 sha256=6fd5aaf97cb961994716119b92550105e13b3efc6d791876a07669ea12364520
=================================== FAILURES ===================================
_ test_a_new_thing_python_would_import_instead_fails[score/__init__.py-score] __
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:83: in test_a_new_thing_python_would_import_instead_fails
    assert freeze.verify(whole) == [f"not listed in the manifest, and Python would import it: {named}"]
E   AssertionError: assert [] == ['not listed ...rt it: score']
E     
E     Right contains one more item: 'not listed in the manifest, and Python would import it: score'
E     Use -v to get more diff
___ test_a_new_thing_python_would_import_instead_fails[json/decoder.py-json] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:83: in test_a_new_thing_python_would_import_instead_fails
    assert freeze.verify(whole) == [f"not listed in the manifest, and Python would import it: {named}"]
E   AssertionError: assert [] == ['not listed ...ort it: json']
E     
E     Right contains one more item: 'not listed in the manifest, and Python would import it: json'
E     Use -v to get more diff
_ test_a_new_thing_python_would_import_instead_fails[score.cpython-312.so-score.cpython-312.so] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:83: in test_a_new_thing_python_would_import_instead_fails
    assert freeze.verify(whole) == [f"not listed in the manifest, and Python would import it: {named}"]
E   AssertionError: assert [] == ['not listed ...ython-312.so']
E     
E     Right contains one more item: 'not listed in the manifest, and Python would import it: score.cpython-312.so'
E     Use -v to get more diff
___ test_a_new_thing_python_would_import_instead_fails[sides.pyc-sides.pyc] ____
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:83: in test_a_new_thing_python_would_import_instead_fails
    assert freeze.verify(whole) == [f"not listed in the manifest, and Python would import it: {named}"]
E   AssertionError: assert [] == ['not listed ...t: sides.pyc']
E     
E     Right contains one more item: 'not listed in the manifest, and Python would import it: sides.pyc'
E     Use -v to get more diff
_ test_a_linked_case_or_snapshot_file_is_refused_and_not_read[frozen/cases.json] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:92: in test_a_linked_case_or_snapshot_file_is_refused_and_not_read
    assert any("cannot be" in reason and "link" in reason for reason in wrong), wrong
E   AssertionError: ['frozen/cases.json: frozen/cases.json: the path passes through a link or leaves /tmp/pytest-of-coder/pytest-4706/test...uts cannot be read: Expecting value: line 1 column 1 (char 0)', 'missing: frozen/cases.json', 'missing: inputs:PKG/T1']
E   assert False
E    +  where False = any(<generator object test_a_linked_case_or_snapshot_file_is_refused_and_not_read.<locals>.<genexpr> at 0x7a01441d86c0>)
_ test_a_linked_case_or_snapshot_file_is_refused_and_not_read[frozen/snapshots.json] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:92: in test_a_linked_case_or_snapshot_file_is_refused_and_not_read
    assert any("cannot be" in reason and "link" in reason for reason in wrong), wrong
E   AssertionError: ['the case archives cannot be listed: Expecting value: line 1 column 1 (char 0)', 'frozen/snapshots.json: frozen/snaps...d408a2118c0eec7cf060b8f45f8fec5903447.pack', 'missing: private/archives/d591a2ec1140be8640939246e6fc89064ead3234.pack']
E   assert False
E    +  where False = any(<generator object test_a_linked_case_or_snapshot_file_is_refused_and_not_read.<locals>.<genexpr> at 0x7a0143580520>)
____________ test_a_pipe_in_a_listed_place_is_a_reason_and_not_read ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:104: in test_a_pipe_in_a_listed_place_is_a_reason_and_not_read
    assert freeze.verify(whole) == ["prompts/pipe: not a regular file"]
           ^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/freeze.py:83: in verify
    items, wrong = listed(folder)
                   ^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/freeze.py:49: in listed
    add(name, folder / name)
.dev/eval-workspaces/exp-subtract-first/freeze.py:32: in add
    items[name] = runner_env.sha256_file(score.unlinked(folder, name) if inside else path)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:101: in read
    assert path.is_file(), path
E   AssertionError: PosixPath('/tmp/pytest-of-coder/pytest-4706/test_a_pipe_in_a_listed_place_0/folder/prompts/pipe')
E   assert False
E    +  where False = is_file()
E    +    where is_file = PosixPath('/tmp/pytest-of-coder/pytest-4706/test_a_pipe_in_a_listed_place_0/folder/prompts/pipe').is_file
_ test_very_deeply_nested_json_is_a_reason_and_no_crash[frozen/manifest.json] __
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:111: in test_very_deeply_nested_json_is_a_reason_and_no_crash
    assert freeze.verify(whole)
           ^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/freeze.py:80: in verify
    held = manifest(folder)
           ^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/freeze.py:69: in manifest
    held = json.loads(score.unlinked(folder, MANIFEST).read_text())
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/__init__.py:346: in loads
    return _default_decoder.decode(s)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/decoder.py:337: in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/decoder.py:353: in raw_decode
    obj, end = self.scan_once(s, idx)
               ^^^^^^^^^^^^^^^^^^^^^^
E   RecursionError: maximum recursion depth exceeded while decoding a JSON array from a unicode string
_ test_very_deeply_nested_json_is_a_reason_and_no_crash[frozen/snapshots.json] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:111: in test_very_deeply_nested_json_is_a_reason_and_no_crash
    assert freeze.verify(whole)
           ^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/freeze.py:83: in verify
    items, wrong = listed(folder)
                   ^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/freeze.py:44: in listed
    snapshots = json.loads((folder / "frozen/snapshots.json").read_text())
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/__init__.py:346: in loads
    return _default_decoder.decode(s)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/decoder.py:337: in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/decoder.py:353: in raw_decode
    obj, end = self.scan_once(s, idx)
               ^^^^^^^^^^^^^^^^^^^^^^
E   RecursionError: maximum recursion depth exceeded while decoding a JSON array from a unicode string
___ test_very_deeply_nested_json_is_a_reason_and_no_crash[frozen/cases.json] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:111: in test_very_deeply_nested_json_is_a_reason_and_no_crash
    assert freeze.verify(whole)
           ^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/freeze.py:83: in verify
    items, wrong = listed(folder)
                   ^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/freeze.py:53: in listed
    drawn, ids = planned(folder)
                 ^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/freeze.py:21: in planned
    drawn = json.loads((folder / "frozen/cases.json").read_text())
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/__init__.py:346: in loads
    return _default_decoder.decode(s)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/decoder.py:337: in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/decoder.py:353: in raw_decode
    obj, end = self.scan_once(s, idx)
               ^^^^^^^^^^^^^^^^^^^^^^
E   RecursionError: maximum recursion depth exceeded while decoding a JSON array from a unicode string
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_new_thing_python_would_import_instead_fails[score/__init__.py-score]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_new_thing_python_would_import_instead_fails[json/decoder.py-json]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_new_thing_python_would_import_instead_fails[score.cpython-312.so-score.cpython-312.so]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_new_thing_python_would_import_instead_fails[sides.pyc-sides.pyc]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_linked_case_or_snapshot_file_is_refused_and_not_read[frozen/cases.json]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_linked_case_or_snapshot_file_is_refused_and_not_read[frozen/snapshots.json]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_pipe_in_a_listed_place_is_a_reason_and_not_read
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_very_deeply_nested_json_is_a_reason_and_no_crash[frozen/manifest.json]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_very_deeply_nested_json_is_a_reason_and_no_crash[frozen/snapshots.json]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_very_deeply_nested_json_is_a_reason_and_no_crash[frozen/cases.json]
10 failed, 16 passed in 4.10s
