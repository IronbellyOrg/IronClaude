"""Tests for the allowed-files list checker of the sc-issue-protocol skill (issue 1616).

`scripts/issue_allowed_files.py` reads the table that the `issue-allowed-files` agent
returns (`refs/allowed-files.md`) and writes it into `issue-summary.md`. The grammar is
loaded with importlib; the exit codes and printed lines are checked through a subprocess.
"""

import importlib.util
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = (
    ROOT / "src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py"
)
TURN_END_TEST = ROOT / "tests/skills/test_turn_end_marker.py"


def _load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module  # a dataclass looks its module up here
    spec.loader.exec_module(module)
    return module


iaf = _load(SCRIPT, "issue_allowed_files_under_test")

HEADER = "| Path | Category | Reason |\n|---|---|---|\n"
FIVE_ROWS = [
    ("src/a.py", "touched", "The change edits this function."),
    ("plugins/a.py", "copy", "A plugin mirror of src/a.py holds the same text."),
    ("src/b.md", "byte-copy-pin", "A test compares it byte for byte with src/a.py."),
    (
        "tests/test_a.py",
        "wording-pin-test",
        "It quotes the sentence the change rewrites.",
    ),
    ("docs/a.md", "wording-pin-doc", "It quotes the same sentence."),
]


def table(rows=FIVE_ROWS) -> str:
    return HEADER + "".join(f"| {p} | {c} | {r} |\n" for p, c, r in rows)


def run(*args):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run(
        [sys.executable, str(SCRIPT), *map(str, args)],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )


def refusal(text: str, root=None) -> str:
    with pytest.raises(iaf.ListError) as caught:
        iaf.parse_list(text, root)
    return caught.value.code


# --- the grammar ---------------------------------------------------------------------


def test_categories_are_the_five_of_the_ref():
    assert iaf.CATEGORIES == (
        "touched",
        "copy",
        "byte-copy-pin",
        "wording-pin-test",
        "wording-pin-doc",
    )
    ref = (
        ROOT / "src/superclaude/skills/sc-issue-protocol/refs/allowed-files.md"
    ).read_text(encoding="utf-8")
    assert all(f"`{category}`" in ref for category in iaf.CATEGORIES)


def test_a_valid_list_with_all_five_categories_parses():
    entries = iaf.parse_list(table())
    assert [(e.path, e.category) for e in entries] == [(p, c) for p, c, _ in FIVE_ROWS]
    assert all(e.reason for e in entries)


def test_text_around_the_table_is_ignored_and_backticked_cells_are_cleaned():
    text = (
        "Here is the list.\n\n"
        + HEADER
        + "| `./src/a.py` | `touched` | The change edits it. |\n\nDone.\n"
    )
    assert [(e.path, e.category) for e in iaf.parse_list(text)] == [
        ("src/a.py", "touched")
    ]


@pytest.mark.parametrize(
    ("text", "code"),
    [
        ("no table here\n", "no-table"),
        (HEADER, "no-table"),
        ("| Path | Reason |\n|---|---|\n| a | b |\n", "no-table"),
        (HEADER + "| src/a.py | touched |\n", "bad-row:3"),
        (HEADER + "| src/a.py | touched | why | extra |\n", "bad-row:3"),
        (HEADER + "| src/a.py | edited | why |\n", "bad-category:edited"),
        (HEADER + "| src/a.py | Touched | why |\n", "bad-category:Touched"),
        (HEADER + "| src/a.py | touched |   |\n", "empty-reason:src/a.py"),
        (
            HEADER + "| src/a.py | touched | one |\n| src/a.py | copy | two |\n",
            "duplicate-path:src/a.py",
        ),
        (HEADER + "| /etc/passwd | touched | why |\n", "bad-path:/etc/passwd"),
        (HEADER + "| src/../x.py | touched | why |\n", "bad-path:src/../x.py"),
        (HEADER + "|  | touched | why |\n", "bad-path:"),
    ],
)
def test_each_refusal_code(text, code):
    assert refusal(text) == code


def test_a_copy_path_missing_from_the_root_is_refused_and_a_new_touched_path_is_not(
    tmp_path,
):
    (tmp_path / "src").mkdir()
    (tmp_path / "src/a.py").write_text("x\n")
    missing_copy = table(
        [("src/a.py", "touched", "Edited."), ("plugins/a.py", "copy", "A mirror.")]
    )
    assert refusal(missing_copy, tmp_path) == "missing-path:plugins/a.py"
    new_file = table(
        [("src/a.py", "touched", "Edited."), ("src/new.py", "touched", "Created.")]
    )
    assert [e.path for e in iaf.parse_list(new_file, tmp_path)] == [
        "src/a.py",
        "src/new.py",
    ]
    # without a root the same missing copy parses: the existence check needs --root
    assert len(iaf.parse_list(missing_copy)) == 2


def test_every_non_touched_category_needs_its_path_to_exist(tmp_path):
    for category in iaf.CATEGORIES[1:]:
        text = table([("gone.md", category, "A reason.")])
        assert refusal(text, tmp_path) == "missing-path:gone.md"


# --- the command line ----------------------------------------------------------------


def test_check_prints_ok_and_the_entry_count(tmp_path):
    listing = tmp_path / "list.md"
    listing.write_text(table())
    result = run("check", "--list", listing)
    assert (result.returncode, result.stdout.strip()) == (0, "ok entries=5")


def test_check_prints_refused_and_the_code_for_a_missing_copy(tmp_path):
    listing = tmp_path / "list.md"
    listing.write_text(table([("plugins/a.py", "copy", "A mirror.")]))
    result = run("check", "--list", listing, "--root", tmp_path)
    assert result.returncode == 1
    assert result.stdout.strip() == "refused:missing-path:plugins/a.py"


def test_check_refuses_an_unreadable_list(tmp_path):
    result = run("check", "--list", tmp_path / "absent.md")
    assert (result.returncode, result.stdout.strip()) == (
        1,
        "refused:unreadable:absent.md",
    )


SUMMARY = "# Issue summary\n\nComplexity: simple\n\nSome text.\n"


def _append(tmp_path, summary=SUMMARY, listing=None):
    target = tmp_path / "issue-summary.md"
    target.write_text(summary)
    source = tmp_path / "list.md"
    source.write_text(table() if listing is None else listing)
    return target, source, run("append", "--list", source, "--to", target)


def test_append_twice_leaves_one_block_and_the_rest_byte_identical(tmp_path):
    target, source, first = _append(tmp_path)
    assert first.returncode == 0
    once = target.read_text()
    second = run("append", "--list", source, "--to", target)
    assert second.returncode == 0
    twice = target.read_text()
    assert twice == once
    assert twice.count(iaf.BEGIN) == 1 and twice.count(iaf.END) == 1
    assert twice.startswith(SUMMARY)


def test_the_summary_after_append_holds_every_path_category_and_reason(tmp_path):
    target, _, result = _append(tmp_path)
    assert result.returncode == 0
    text = target.read_text()
    assert iaf.SCOPE_NOTE in text
    for path, category, reason in FIVE_ROWS:
        assert f"| {path} | {category} | {reason} |" in text
    # the block parses back to the same list (the planning handoff reads this table)
    assert [(e.path, e.category, e.reason) for e in iaf.parse_list(text)] == FIVE_ROWS


def test_a_path_with_a_vertical_bar_is_read_back_from_the_written_block():
    entry = iaf.Entry("src/a|b.py", "touched", "Holds a | bar.")
    assert iaf.parse_list(iaf.render_block([entry])) == [entry]


def test_append_replaces_an_existing_block_in_place(tmp_path):
    old = iaf.render_block([iaf.Entry("old.py", "touched", "Old.")])
    summary = f"# Head\n\n{old}\n## Tail\nkept text\n"
    new_rows = [("new.py", "touched", "New.")]
    target, _, result = _append(tmp_path, summary, table(new_rows))
    assert result.returncode == 0
    text = target.read_text()
    assert "old.py" not in text and "| new.py | touched | New. |" in text
    assert text.startswith("# Head\n\n" + iaf.BEGIN)
    assert text.endswith(iaf.END + "\n\n## Tail\nkept text\n")


@pytest.mark.parametrize("mode", [0o644, 0o640])
def test_append_keeps_the_permissions_of_the_summary(tmp_path, mode):
    target = tmp_path / "issue-summary.md"
    target.write_text(SUMMARY)
    target.chmod(mode)
    source = tmp_path / "list.md"
    source.write_text(table())
    result = run("append", "--list", source, "--to", target)
    assert result.returncode == 0
    assert target.stat().st_mode & 0o777 == mode
    assert sorted(p.name for p in tmp_path.iterdir()) == ["issue-summary.md", "list.md"]


def test_a_failed_write_leaves_the_summary_and_no_temporary_file(tmp_path, monkeypatch):
    target = tmp_path / "issue-summary.md"
    target.write_text(SUMMARY)

    def fail(source, destination):
        raise OSError("no permission bits")

    monkeypatch.setattr(iaf.shutil, "copymode", fail)
    with pytest.raises(OSError, match="no permission bits"):
        iaf._atomic_write(target, "new text")
    assert target.read_text() == SUMMARY
    assert [p.name for p in tmp_path.iterdir()] == ["issue-summary.md"]


def test_append_adds_the_newline_a_summary_without_one_lacks(tmp_path):
    target, _, result = _append(tmp_path, "no trailing newline")
    assert result.returncode == 0
    assert target.read_text().startswith("no trailing newline\n\n" + iaf.BEGIN)


def test_a_refused_append_writes_nothing(tmp_path):
    target, _, result = _append(tmp_path, listing=HEADER + "| a.py | edited | why |\n")
    assert result.returncode == 1
    assert result.stdout.strip() == "refused:bad-category:edited"
    assert target.read_text() == SUMMARY


def test_an_unpaired_marker_in_the_summary_is_refused_and_left_alone(tmp_path):
    broken = SUMMARY + iaf.BEGIN + "\n"
    target, _, result = _append(tmp_path, broken)
    assert result.returncode == 1
    assert result.stdout.strip() == "refused:summary-block"
    assert target.read_text() == broken


# --- the fixed sentence --------------------------------------------------------------


def test_scope_note_names_the_exception_and_holds_no_pause_phrase():
    assert "exception" in iaf.SCOPE_NOTE
    assert "guide" in iaf.SCOPE_NOTE and "not a boundary" in iaf.SCOPE_NOTE
    pauses = _load(TURN_END_TEST, "turn_end_marker_for_note").PAUSE_PATTERNS
    assert [p.pattern for p in pauses if p.search(iaf.SCOPE_NOTE)] == []
    # the guard itself still works: a pause phrase is caught
    assert any(p.search("stop and ask first") for p in pauses)
