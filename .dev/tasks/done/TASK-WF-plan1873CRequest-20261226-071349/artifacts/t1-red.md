argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=167 of=172 truncated=no
raw: .dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/t1-red-20261226T073120Z-de778e98.log sha256=de778e982e76a33e823b2a16a7d9b8b3ea23d3e8ea6df3add04258657f6dae40 bytes=14482 lines=172 redactions=0
@@ raw 6-172 sha256=376b459d7e4173846ad75ef08d638b3168c54e08f15534d27bd8c0a8f7f3a4c1
=================================== FAILURES ===================================
_ test_bad_working_record_is_refused_by_writer_and_reader[candidate: a number in files] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-candidate/1'"
_ test_bad_working_record_is_refused_by_writer_and_reader[candidate: empty files list] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-candidate/1'"
_ test_bad_working_record_is_refused_by_writer_and_reader[candidate: empty package] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-candidate/1'"
_ test_bad_working_record_is_refused_by_writer_and_reader[candidate: text in changed_lines] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-candidate/1'"
_ test_bad_working_record_is_refused_by_writer_and_reader[candidate: unknown version string] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-candidate/1'"
_ test_bad_working_record_is_refused_by_writer_and_reader[draw: pilot with a batch] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-draw/1'"
_ test_bad_working_record_is_refused_by_writer_and_reader[draw: read as a candidate version 2] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-draw/1'"
_ test_bad_working_record_is_refused_by_writer_and_reader[draw: scored with a null batch] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-draw/1'"
_ test_bad_working_record_is_refused_by_writer_and_reader[draw: scored with a null id] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-draw/1'"
_ test_bad_working_record_is_refused_by_writer_and_reader[draw: spare with an id] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-draw/1'"
_ test_bad_working_record_is_refused_by_writer_and_reader[draw: text in safety] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-draw/1'"
_ test_bad_working_record_is_refused_by_writer_and_reader[draw: use outside its values] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-draw/1'"
_ test_bad_working_record_is_refused_by_writer_and_reader[rejection: read as a candidate version 2] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-rejection/1'"
_ test_bad_working_record_is_refused_by_writer_and_reader[rejection: reason of spaces only] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:57: in test_bad_working_record_is_refused_by_writer_and_reader
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:66: in refused_by_writer_and_reader
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
E   AssertionError: Regex pattern did not match.
E     Expected regex: 'line 1:'
E     Actual message: "unknown format 'ftd-rejection/1'"
______________ test_write_read_write_is_byte_identical[candidate] ______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:71: in test_write_read_write_is_byte_identical
    formats.write_records(first, fmt, records)
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:368: in write_records
    _known(format)
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:317: in _known
    raise FormatError(f"unknown format {format!r}")
E   ftd.formats.FormatError: unknown format 'ftd-candidate/1'
________________ test_write_read_write_is_byte_identical[draw] _________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:71: in test_write_read_write_is_byte_identical
    formats.write_records(first, fmt, records)
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:368: in write_records
    _known(format)
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:317: in _known
    raise FormatError(f"unknown format {format!r}")
E   ftd.formats.FormatError: unknown format 'ftd-draw/1'
______________ test_write_read_write_is_byte_identical[rejection] ______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:71: in test_write_read_write_is_byte_identical
    formats.write_records(first, fmt, records)
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:368: in write_records
    _known(format)
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:317: in _known
    raise FormatError(f"unknown format {format!r}")
E   ftd.formats.FormatError: unknown format 'ftd-rejection/1'
_ test_the_table_holds_exactly_the_five_formats_and_the_three_working_file_formats _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_labels_checks.py:70: in test_the_table_holds_exactly_the_five_formats_and_the_three_working_file_formats
    assert set(formats.FORMATS) == five | three
E   AssertionError: assert {'ftd-case-li...repeat-row/1'} == {'ftd-candida...label/1', ...}
E     
E     Extra items in the right set:
E     'ftd-draw/1'
E     'ftd-rejection/1'
E     'ftd-candidate/1'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[candidate: a number in files]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[candidate: empty files list]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[candidate: empty package]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[candidate: text in changed_lines]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[candidate: unknown version string]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[draw: pilot with a batch]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[draw: read as a candidate version 2]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[draw: scored with a null batch]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[draw: scored with a null id]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[draw: spare with an id]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[draw: text in safety]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[draw: use outside its values]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[rejection: read as a candidate version 2]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_bad_working_record_is_refused_by_writer_and_reader[rejection: reason of spaces only]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_write_read_write_is_byte_identical[candidate]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_write_read_write_is_byte_identical[draw]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_write_read_write_is_byte_identical[rejection]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_labels_checks.py::test_the_table_holds_exactly_the_five_formats_and_the_three_working_file_formats
18 failed, 291 passed in 285.33s (0:04:45)
