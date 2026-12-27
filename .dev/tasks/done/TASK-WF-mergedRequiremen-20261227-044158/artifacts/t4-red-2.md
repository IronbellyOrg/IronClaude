argv: env PYTHONPATH=/tmp/t4red-1668 uv run pytest /tmp/t4red-1668/tests -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=255 of=256 truncated=no
raw: .dev/evidence/TASK-WF-mergedRequiremen-20261227-044158/t4-red-2-20261227T045929Z-2c23a80b.log sha256=2c23a80ba306d663ed5c2a532111d52cfe7aa3d10b78e080e60150f587086f3f bytes=13969 lines=256 redactions=0
@@ raw 2-256 sha256=5af0130d63d3295b7f6232f3a22974076ba92d4f8043a70cdb52ce22495e2e7b
=================================== FAILURES ===================================
_____________________ test_every_listed_field_is_requested _____________________

tmp_path = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_every_listed_field_is_req0')

    def test_every_listed_field_is_requested(tmp_path):
        github = GitHub()
        assert (
            collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], github)
            == 0
        )
        asked = "\n".join(github.queries)
>       assert [f for f in FIELDS if f not in asked] == []
E       AssertionError: assert ['createdAt',...eviews(', ...] == []
E         
E         Left contains 25 more items, first extra item: 'createdAt'
E         Use -v to get more diff

/tmp/t4red-1668/tests/test_queries.py:138: AssertionError
______________ test_fields_are_read_back_and_both_pages_are_kept _______________

tmp_path = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_fields_are_read_back_and_0')

    def test_fields_are_read_back_and_both_pages_are_kept(tmp_path):
        collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], GitHub())
>       pull = json.loads((tmp_path / "pr-1.json").read_text(encoding="utf-8"))
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/tmp/t4red-1668/tests/test_queries.py:143: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_fields_are_read_back_and_0/pr-1.json')
mode = 'r', buffering = -1, encoding = 'utf-8', errors = None, newline = None

    def open(self, mode='r', buffering=-1, encoding=None,
             errors=None, newline=None):
        """
        Open the file pointed to by this path and return a file object, as
        the built-in open() function does.
        """
        if "b" not in mode:
            encoding = io.text_encoding(encoding)
>       return io.open(self, mode, buffering, encoding, errors, newline)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-3657/test_fields_are_read_back_and_0/pr-1.json'

/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: FileNotFoundError
_____________ test_every_listed_value_survives_into_the_saved_file _____________

tmp_path = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_every_listed_value_surviv0')

    def test_every_listed_value_survives_into_the_saved_file(tmp_path):
        collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], GitHub())
>       pull = json.loads((tmp_path / "pr-1.json").read_text(encoding="utf-8"))
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/tmp/t4red-1668/tests/test_queries.py:157: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_every_listed_value_surviv0/pr-1.json')
mode = 'r', buffering = -1, encoding = 'utf-8', errors = None, newline = None

    def open(self, mode='r', buffering=-1, encoding=None,
             errors=None, newline=None):
        """
        Open the file pointed to by this path and return a file object, as
        the built-in open() function does.
        """
        if "b" not in mode:
            encoding = io.text_encoding(encoding)
>       return io.open(self, mode, buffering, encoding, errors, newline)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-3657/test_every_listed_value_surviv0/pr-1.json'

/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: FileNotFoundError
____________________ test_a_slow_request_counts_as_not_read ____________________

tmp_path = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_a_slow_request_counts_as_0')
capsys = <_pytest.capture.CaptureFixture object at 0x70467b21ddf0>

    def test_a_slow_request_counts_as_not_read(tmp_path, capsys):
        def slow(argv, **kwargs):
            raise subprocess.TimeoutExpired(argv, 120)
    
        args = ["--repo", "o/r", "--pr", "1", "--pr", "2", "--out", str(tmp_path)]
>       assert collect.main(args, slow) == 1
E       AssertionError: assert 0 == 1
E        +  where 0 = <function main at 0x70467b27c540>(['--repo', 'o/r', '--pr', '1', '--pr', '2', ...], <function test_a_slow_request_counts_as_not_read.<locals>.slow at 0x70467b05ba60>)
E        +    where <function main at 0x70467b27c540> = collect.main

/tmp/t4red-1668/tests/test_queries.py:178: AssertionError
_________________ test_a_collected_comment_is_a_valid_finding __________________

tmp_path = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_a_collected_comment_is_a_0')

    def test_a_collected_comment_is_a_valid_finding(tmp_path):
        collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], GitHub())
>       pull = json.loads((tmp_path / "pr-1.json").read_text(encoding="utf-8"))
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/tmp/t4red-1668/tests/test_queries.py:184: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_a_collected_comment_is_a_0/pr-1.json')
mode = 'r', buffering = -1, encoding = 'utf-8', errors = None, newline = None

    def open(self, mode='r', buffering=-1, encoding=None,
             errors=None, newline=None):
        """
        Open the file pointed to by this path and return a file object, as
        the built-in open() function does.
        """
        if "b" not in mode:
            encoding = io.text_encoding(encoding)
>       return io.open(self, mode, buffering, encoding, errors, newline)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-3657/test_a_collected_comment_is_a_0/pr-1.json'

/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: FileNotFoundError
_________ test_a_missing_next_page_raises_and_saves_nothing[missing0] __________

tmp_path = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_a_missing_next_page_raise0')
capsys = <_pytest.capture.CaptureFixture object at 0x70467b21eba0>
missing = ('pr', 'reviewThreads')

    @pytest.mark.parametrize("missing", [("pr", "reviewThreads"), ("t1", "comments")])
    def test_a_missing_next_page_raises_and_saves_nothing(tmp_path, capsys, missing):
        github = GitHub()
        del github.second[missing]
        code = collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], github)
>       assert code == 1
E       assert 0 == 1

/tmp/t4red-1668/tests/test_queries.py:195: AssertionError
_________ test_a_missing_next_page_raises_and_saves_nothing[missing1] __________

tmp_path = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_a_missing_next_page_raise1')
capsys = <_pytest.capture.CaptureFixture object at 0x70467b2a42f0>
missing = ('t1', 'comments')

    @pytest.mark.parametrize("missing", [("pr", "reviewThreads"), ("t1", "comments")])
    def test_a_missing_next_page_raises_and_saves_nothing(tmp_path, capsys, missing):
        github = GitHub()
        del github.second[missing]
        code = collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], github)
>       assert code == 1
E       assert 0 == 1

/tmp/t4red-1668/tests/test_queries.py:195: AssertionError
_________________ test_a_commit_github_no_longer_has_is_listed _________________

tmp_path = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_a_commit_github_no_longer0')

    def test_a_commit_github_no_longer_has_is_listed(tmp_path):
        github = GitHub()
        github.gone.add("replaced")
        collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], github)
>       pull = json.loads((tmp_path / "pr-1.json").read_text(encoding="utf-8"))
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/tmp/t4red-1668/tests/test_queries.py:204: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_a_commit_github_no_longer0/pr-1.json')
mode = 'r', buffering = -1, encoding = 'utf-8', errors = None, newline = None

    def open(self, mode='r', buffering=-1, encoding=None,
             errors=None, newline=None):
        """
        Open the file pointed to by this path and return a file object, as
        the built-in open() function does.
        """
        if "b" not in mode:
            encoding = io.text_encoding(encoding)
>       return io.open(self, mode, buffering, encoding, errors, newline)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-3657/test_a_commit_github_no_longer0/pr-1.json'

/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: FileNotFoundError
_______________ test_window_mode_counts_what_it_found_and_saved ________________

tmp_path = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_window_mode_counts_what_i0')
capsys = <_pytest.capture.CaptureFixture object at 0x70467b21ecc0>

    def test_window_mode_counts_what_it_found_and_saved(tmp_path, capsys):
        args = ["--repo", "o/r", "--since", "2026-11-01", "--until", "2026-12-25"]
        assert collect.main([*args, "--out", str(tmp_path)], GitHub()) == 0
>       assert "found 1 pull requests, saved 1" in capsys.readouterr().out
E       AssertionError: assert 'found 1 pull requests, saved 1' in ''
E        +  where '' = CaptureResult(out='', err='').out
E        +    where CaptureResult(out='', err='') = readouterr()
E        +      where readouterr = <_pytest.capture.CaptureFixture object at 0x70467b21ecc0>.readouterr

/tmp/t4red-1668/tests/test_queries.py:211: AssertionError
____________________ test_bad_arguments_send_nothing[args0] ____________________

tmp_path = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_bad_arguments_send_nothin0')
args = ['--repo', '{owner}/{repo}', '--pr', '1']

    @pytest.mark.parametrize(
        "args",
        [["--repo", "{owner}/{repo}", "--pr", "1"], ["--repo", "o/r"]],
    )
    def test_bad_arguments_send_nothing(tmp_path, args):
        github = GitHub()
>       with pytest.raises(SystemExit):
             ^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE SystemExit

/tmp/t4red-1668/tests/test_queries.py:220: Failed
____________________ test_bad_arguments_send_nothing[args1] ____________________

tmp_path = PosixPath('/tmp/pytest-of-coder/pytest-3657/test_bad_arguments_send_nothin1')
args = ['--repo', 'o/r']

    @pytest.mark.parametrize(
        "args",
        [["--repo", "{owner}/{repo}", "--pr", "1"], ["--repo", "o/r"]],
    )
    def test_bad_arguments_send_nothing(tmp_path, args):
        github = GitHub()
>       with pytest.raises(SystemExit):
             ^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE SystemExit

/tmp/t4red-1668/tests/test_queries.py:220: Failed
=========================== short test summary info ============================
FAILED ../../../../../../tmp/t4red-1668/tests/test_queries.py::test_every_listed_field_is_requested
FAILED ../../../../../../tmp/t4red-1668/tests/test_queries.py::test_fields_are_read_back_and_both_pages_are_kept
FAILED ../../../../../../tmp/t4red-1668/tests/test_queries.py::test_every_listed_value_survives_into_the_saved_file
FAILED ../../../../../../tmp/t4red-1668/tests/test_queries.py::test_a_slow_request_counts_as_not_read
FAILED ../../../../../../tmp/t4red-1668/tests/test_queries.py::test_a_collected_comment_is_a_valid_finding
FAILED ../../../../../../tmp/t4red-1668/tests/test_queries.py::test_a_missing_next_page_raises_and_saves_nothing[missing0]
FAILED ../../../../../../tmp/t4red-1668/tests/test_queries.py::test_a_missing_next_page_raises_and_saves_nothing[missing1]
FAILED ../../../../../../tmp/t4red-1668/tests/test_queries.py::test_a_commit_github_no_longer_has_is_listed
FAILED ../../../../../../tmp/t4red-1668/tests/test_queries.py::test_window_mode_counts_what_it_found_and_saved
FAILED ../../../../../../tmp/t4red-1668/tests/test_queries.py::test_bad_arguments_send_nothing[args0]
FAILED ../../../../../../tmp/t4red-1668/tests/test_queries.py::test_bad_arguments_send_nothing[args1]
11 failed in 0.62s
