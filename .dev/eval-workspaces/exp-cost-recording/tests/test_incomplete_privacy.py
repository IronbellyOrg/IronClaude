"""Packages with outside model clients are marked incomplete; privacy and import rules (Task 9)."""

import ast
import sys
from pathlib import Path

import builders as b
import packages as p
import pytest
from expcost import record, sessions, survey

ROOT = Path(__file__).resolve().parents[1]
# Files that may import only the standard library and the package itself (N2).
STDLIB_ONLY = ("sessions.py", "record.py", "survey.py", "realcheck.py")


def shell(call_id, command):
    return b.call(call_id, "Bash", {"command": command})


def package(tmp_path, *middle, helpers=None, after=()):
    main = [
        *p.turn("m1", 0, 1, p.bash("c1", p.start(1))),
        *middle,
        *p.turn("m3", 20, 1, p.bash("c2", p.done(1))),
        *after,
    ]
    return p.build(tmp_path, main, helpers or {}, [p.start(1), p.done(1)])


@pytest.mark.parametrize("command", ["claude -p hello", "superclaude reflect run"])
def test_shell_call_that_starts_a_model_client_marks_every_row_incomplete(tmp_path, command):
    rows = record.rows(*package(tmp_path, *p.turn("m2", 10, 1, shell("c9", command))))
    assert all(row["incomplete"] is True for row in rows)
    starts = [row for row in rows if row["kind"] == "client_starts"]
    assert starts == [{"kind": "client_starts", "calls": [{"ts": b.ts(10), "task_id": "1"}], "incomplete": True}]


def test_package_without_a_client_start_is_complete(tmp_path):
    rows = record.rows(*package(tmp_path, *p.turn("m2", 10, 1, shell("c9", "ls -la"))))
    assert rows and all(row["incomplete"] is False for row in rows)
    assert not [row for row in rows if row["kind"] == "client_starts"]


def test_client_start_outside_the_window_by_the_main_session_does_not_count(tmp_path):
    rows = record.rows(*package(tmp_path, after=p.turn("m4", 30, 1, shell("c9", "claude -p hello"))))
    assert all(row["incomplete"] is False for row in rows)


def test_helper_of_a_task_that_starts_a_client_after_the_last_record_line_counts(tmp_path):
    rows = record.rows(*package(
        tmp_path, *p.turn("m2", 10, 1, b.agent("a1"), helpers={"a1": "h"}),
        helpers={"h": p.turn("x", 500, 1, shell("c9", "claude -p hello"))},
    ))
    assert all(row["incomplete"] is True for row in rows)
    assert [row["calls"] for row in rows if row["kind"] == "client_starts"] == [[{"ts": b.ts(500), "task_id": ""}]]


def test_marker_string_is_in_no_return_value_no_error_and_no_written_file(tmp_path):
    noisy = shell("c8", "echo " + b.MARKER + "; claude -p '" + b.MARKER + "'")
    package_dir, session_paths = package(
        tmp_path,
        *p.turn("m2", 10, 1, noisy, b.agent("a1", subagent_type="reflect-reviewer"), helpers={"a1": "h"}),
        b.request_copy([noisy]), b.other("attachment"), b.total({"model-a": (3, 0, 0, 3)}),
        helpers={"h": [*p.turn("x", 12, 1, shell("c7", "echo " + b.MARKER)), b.request_copy([])]},
    )
    paths = [session_paths[0], *sessions.helper_files(session_paths[0]).values()]
    rows = record.rows(package_dir, session_paths)
    out = tmp_path / "rows.jsonl"
    record.write_rows(rows, out)
    seen = [survey.survey(paths), sessions.helper_calls(session_paths[0]), rows, out.read_text()]
    for path in paths:
        seen += [sessions.replies(path), sessions.running_totals(path), sessions.tool_calls(path), sessions.helper_links(path)]

    bad = b.write_session(tmp_path, "bad", [{"type": "strange", "text": b.MARKER}])
    with pytest.raises(sessions.UsageError) as usage_error:
        sessions.replies(bad)
    b.write_record(package_dir, [p.start(1), p.done(1), p.start(2) + " " + b.MARKER])
    with pytest.raises(record.UnmatchedRecord) as unmatched:
        record.rows(package_dir, session_paths)
    seen += [str(usage_error.value), str(unmatched.value)]

    assert any(row["kind"] == "review" for row in rows) and rows[0]["incomplete"] is True
    assert b.MARKER in session_paths[0].read_text()
    assert b.MARKER not in repr(seen)


def _imports(path):
    """The top-level module names a Python file imports."""
    names = set()
    for node in ast.walk(ast.parse(path.read_text())):
        if isinstance(node, ast.Import):
            names.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            names.add(node.module.split(".")[0])
    return names


@pytest.mark.parametrize("name", STDLIB_ONLY)
def test_reader_files_import_only_the_standard_library_and_expcost(name):
    foreign = {module for module in _imports(ROOT / "expcost" / name) if module not in sys.stdlib_module_names and module != "expcost"}
    assert not foreign


def test_no_file_imports_a_network_or_process_module():
    files = [*(ROOT / "expcost").glob("*.py"), *(ROOT / "tests").glob("*.py")]
    assert len(files) > 10
    banned = {"subprocess", "socket", "urllib", "http", "requests"}
    assert not {path.name: sorted(_imports(path) & banned) for path in files if _imports(path) & banned}
