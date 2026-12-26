argv: env HOME=/tmp/tmp.h5GAHBGjZH UV_CACHE_DIR=/home/coder/.cache/uv uv run pytest tests/cli/eval/test_single_command.py -q -k self_cleaning
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=18 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t6-red-20261226T095232Z-9950ee92.log sha256=9950ee9272e20b59f4bbf7d1f94097418f554f7f34e56695778ef9125ee5b83b bytes=1695 lines=18 redactions=0
@@ raw 2-9 sha256=6c6ceb888a519ac07ae46fcc3a02bd8f87f2126ed2cf54c957620bc26fe85900
=================================== FAILURES ===================================
___________________ test_smoke_uses_the_self_cleaning_folder ___________________
tests/cli/eval/test_single_command.py:293: in test_smoke_uses_the_self_cleaning_folder
    assert "allowlisted_output_dir" in inspect.signature(smoke).parameters
E   assert 'allowlisted_output_dir' in mappingproxy(OrderedDict([('tmp_path', <Parameter "tmp_path: 'Path'">)]))
E    +  where mappingproxy(OrderedDict([('tmp_path', <Parameter "tmp_path: 'Path'">)])) = <Signature (tmp_path: 'Path') -> 'None'>.parameters
E    +    where <Signature (tmp_path: 'Path') -> 'None'> = <function signature at 0x7feee5ba7740>(<function test_single_command_local_runnability at 0x7feee4dd0900>)
E    +      where <function signature at 0x7feee5ba7740> = inspect.signature
@@ raw 16-18 sha256=d95d0b5812c1b62d5ad2e9ba465dd69e39bb2ae2b8edc1c0263c73dc3333ce2a
=========================== short test summary info ============================
FAILED tests/cli/eval/test_single_command.py::test_smoke_uses_the_self_cleaning_folder
1 failed, 2 deselected, 1 warning in 0.58s
