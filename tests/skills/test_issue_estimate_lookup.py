"""Behavior tests for the /sc:issue estimate lookup script.

Covers ``validate-breakdown`` and ``classify``.

Enforcement type: EXECUTABLE (script behavior). The script is loaded by path, the
same way test_issue_repo_resolution.py loads origin_repo.py, and the exit-code and
stdout contract is also checked through a real subprocess. The ``classify`` rules
are a copy of the package classifier, so a cross-check runs both on the stored
snapshot and requires identical results.
"""

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from superclaude.cli.estimate import classify_paths as cp

_REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPT = (
    _REPO_ROOT / "src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py"
)
_ESTIMATE_MD = _REPO_ROOT / "src/superclaude/skills/sc-issue-protocol/refs/estimate.md"
_REAL_REGISTRY = _REPO_ROOT / ".dev/estimation/subsystems.json"
_SNAPSHOT = _REPO_ROOT / ".dev/estimation/dataset/941292874988/dataset.jsonl"
_spec = importlib.util.spec_from_file_location("estimate_lookup", _SCRIPT)
el = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(el)

# The write verbs of test_worker_contract.py (WRITE_VERB_RE), pinned here as a literal.
_WRITE_VERBS = re.compile(
    r"\b(?:git(?:\s+-C\s+\S+)?\s+(?:add|commit|push|merge|stash|update-ref"
    r"|worktree\s+(?:add|remove))|gh\s+(?:pr|api))(?![\w-])"
)

PIECES = [
    "- a1 | code | 4.4 hours | src/a.py, src/b.py | change the parser",
    "- a2 | test | 5.7 hours | tests/test_a.py | cover it",
    "- a3 | docs | 5.3 hours | docs/a.md | document it",
    "- a4 | config | 0.6 hours | pyproject.toml | wire it",
]


def _breakdown(pieces=PIECES, total="- Total: 16 hours"):
    lines = ["# Effort breakdown", "", "Some prose that is ignored.", *pieces, ""]
    if total is not None:
        lines.append(total)
    return "\n".join(lines) + "\n"


def _validate(text):
    return el.parse_breakdown(text)


def _command():
    if shutil.which("uv"):
        return ["uv", "run", "--no-project", "python"]
    return [sys.executable]


def _run(tmp_path, *args):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run(
        [*_command(), str(_SCRIPT), *args],
        capture_output=True,
        text=True,
        cwd=tmp_path,
        env=env,
        check=False,
    )


# --- valid breakdowns ---------------------------------------------------------


def test_valid_breakdown():
    result = _validate(_breakdown())
    assert result["valid"] is True
    assert result["cause"] is None
    assert result["total"] == "16"
    assert [p["id"] for p in result["pieces"]] == ["a1", "a2", "a3", "a4"]
    assert result["pieces"][0] == {
        "id": "a1",
        "kind": "code",
        "hours": "4.4",
        "paths": ["src/a.py", "src/b.py"],
        "text": "change the parser",
    }
    assert set(result) == {"valid", "pieces", "total", "cause"}


def test_exact_sum_is_sixteen_not_a_float_artifact():
    # 4.4 + 5.7 + 5.3 + 0.6 is 16.000000000000004 as floats, exactly 16 as decimals.
    assert 4.4 + 5.7 + 5.3 + 0.6 != 16
    result = _validate(_breakdown())
    assert result["total"] == "16"
    assert all(isinstance(p["hours"], str) for p in result["pieces"])
    assert result["valid"] is True


def test_total_has_no_trailing_zeros_and_hours_are_strings():
    text = _breakdown(
        ["- a | code | 1.50 hours | x.py | t", "- b | code | 2.50 hours | y.py | t"],
        "- Total: 4.0 hours",
    )
    result = _validate(text)
    assert result["valid"] is True
    assert result["total"] == "4"
    assert [p["hours"] for p in result["pieces"]] == ["1.5", "2.5"]


def test_two_or_more_decimal_places_accepted():
    text = _breakdown(["- a | code | 1.25 hours | x.py | t"], "- Total: 1.25 hours")
    result = _validate(text)
    assert result["valid"] is True
    assert result["total"] == "1.25"


def test_text_may_contain_a_pipe():
    text = _breakdown(["- a | code | 2 hours | x.py | a | b"], "- Total: 2 hours")
    result = _validate(text)
    assert result["valid"] is True
    assert result["pieces"][0]["text"] == "a | b"


@pytest.mark.parametrize("marker", [el.BEGIN_MARKER, el.END_MARKER])
@pytest.mark.parametrize("where", ["text", "paths"])
def test_a_piece_may_not_contain_an_estimate_block_marker(marker, where):
    # a marker in a piece would be written into the block and break every later apply
    line = {
        "text": f"- a | code | 2 hours | x.py | fix {marker} done",
        "paths": f"- a | code | 2 hours | x.py, {marker} | fix it",
    }[where]
    result = _validate(_breakdown([line], "- Total: 2 hours"))
    assert result["valid"] is False
    assert "estimate block markers" in result["cause"] and "line" in result["cause"]


def test_a_validated_result_with_a_marker_in_a_piece_is_not_usable():
    piece = {"id": "a", "kind": "code", "hours": "2", "paths": ["x.py"], "text": "t"}
    data = {"valid": True, "pieces": [piece], "total": "2", "cause": None}
    assert el._usable_breakdown(data)[2] == ""
    for field, value in (
        ("text", f"x {el.END_MARKER}"),
        ("paths", [el.BEGIN_MARKER]),
        ("id", el.END_MARKER),
    ):
        bad = {**piece, field: value}
        got = el._usable_breakdown({**data, "pieces": [bad]})
        assert got[0] is None and "malformed piece" in got[2], field


# --- total ---------------------------------------------------------------------


def test_total_that_differs_from_the_sum_is_invalid_and_not_scaled():
    result = _validate(_breakdown(total="- Total: 20 hours"))
    assert result["valid"] is False
    assert result["cause"].startswith("total does not equal the sum of the pieces")
    assert "20" in result["cause"] and "16" in result["cause"]
    assert result["total"] == "16"
    assert [p["hours"] for p in result["pieces"]] == ["4.4", "5.7", "5.3", "0.6"]


def test_missing_total_line():
    result = _validate(_breakdown(total=None))
    assert result["valid"] is False
    assert result["cause"] == "missing Total line"
    assert result["total"] == "16"


def test_two_total_lines_are_invalid():
    result = _validate(_breakdown(total="- Total: 16 hours\n- Total: 16 hours"))
    assert result["valid"] is False
    assert result["cause"] == "more than one Total line"


@pytest.mark.parametrize("field", ["0 hours", "-16 hours", "x hours", "16"])
def test_bad_total_value(field):
    result = _validate(_breakdown(total=f"- Total: {field}"))
    assert result["valid"] is False
    assert "Total line" in result["cause"]
    assert f"'{field}'" in result["cause"]


# --- hours values ---------------------------------------------------------------


@pytest.mark.parametrize(
    "field",
    [
        "-2 hours",  # negative
        "0 hours",  # zero
        "0.0 hours",  # zero with a decimal point
        "abc hours",  # non-numeric
        "NaN hours",
        "Infinity hours",
        "-Infinity hours",
        "1e3 hours",  # exponent form is not a plain decimal
        "2",  # the word hours is missing
        "",  # empty
        "1,5 hours",  # comma is not a decimal point
    ],
)
def test_bad_piece_hours_value(field):
    pieces = ["- a | code | 1 hours | x.py | t", f"- b | code | {field} | y.py | t"]
    result = _validate(_breakdown(pieces, "- Total: 1 hours"))
    assert result["valid"] is False
    assert result["pieces"] == [] and result["total"] is None
    assert f"'{field}'" in result["cause"]
    assert "piece b" in result["cause"]


# --- pieces ----------------------------------------------------------------------


def test_empty_list_of_pieces():
    result = _validate("# Effort breakdown\n\n- Total: 3 hours\n")
    assert result["valid"] is False
    assert result["cause"] == "no pieces"
    assert result["pieces"] == []


def test_piece_with_no_predicted_paths_is_valid():
    text = _breakdown(
        ["- a | code | 3 hours |  | no paths here", "- b | test | 1 hours | , ,| t"],
        "- Total: 4 hours",
    )
    result = _validate(text)
    assert result["valid"] is True
    assert result["pieces"][0]["paths"] == []
    assert result["pieces"][0]["text"] == "no paths here"
    assert result["pieces"][1]["paths"] == []


def test_paths_are_stripped_and_stray_commas_dropped():
    text = _breakdown(
        ["- a | code | 2 hours |  src/a.py ,, src/b.py , | t"], "- Total: 2 hours"
    )
    assert _validate(text)["pieces"][0]["paths"] == ["src/a.py", "src/b.py"]


def test_duplicated_id():
    pieces = [PIECES[0], PIECES[0].replace("code", "test")]
    result = _validate(_breakdown(pieces, "- Total: 8.8 hours"))
    assert result["valid"] is False
    assert result["cause"] == "duplicate piece id a1"


@pytest.mark.parametrize("piece_id", ["Complexity:", "spec-route:brainstorm", "Type:"])
def test_a_piece_id_that_forges_a_headline_line_is_refused(piece_id):
    line = f"- {piece_id} | code | 1 hours | a.py | x"
    result = _validate(_breakdown([line], "- Total: 1 hours"))
    assert result["valid"] is False
    assert result["cause"] == "line 4: a piece id must not contain ':'"


def test_malformed_piece_line_is_a_result():
    result = _validate(_breakdown(["- a | code | 2 hours"], "- Total: 2 hours"))
    assert result["valid"] is False
    assert "malformed piece line" in result["cause"]


def test_empty_id_is_invalid():
    result = _validate(_breakdown(["- | code | 2 hours | x | t"], "- Total: 2 hours"))
    assert result["valid"] is False
    assert "non-empty tokens" in result["cause"]


def test_empty_and_blank_files():
    assert _validate("")["cause"] == "empty file"
    assert _validate("  \n\n")["cause"] == "empty file"


# --- the file reader and the command line ----------------------------------------


def test_unreadable_file_is_a_result(tmp_path):
    result = el.validate_breakdown_file(str(tmp_path / "missing.md"))
    assert result["valid"] is False
    assert result["cause"].startswith("unreadable file")


def test_binary_file_is_a_result(tmp_path):
    path = tmp_path / "bad.md"
    path.write_bytes(b"\xff\xfe\x00\x80")
    result = el.validate_breakdown_file(str(path))
    assert result["valid"] is False
    assert result["cause"].startswith("unreadable file")


def test_main_prints_one_json_line_and_returns_zero(tmp_path, capsys):
    path = tmp_path / "output.md"
    path.write_text(_breakdown(), encoding="utf-8")
    assert el.main(["validate-breakdown", "--in", str(path)]) == 0
    out = capsys.readouterr().out
    assert out.count("\n") == 1
    assert json.loads(out)["total"] == "16"


def test_cli_valid_breakdown(tmp_path):
    path = tmp_path / "output.md"
    path.write_text(_breakdown(), encoding="utf-8")
    proc = _run(tmp_path, "validate-breakdown", "--in", str(path))
    assert proc.returncode == 0, proc.stderr
    result = json.loads(proc.stdout)
    assert result["valid"] is True and result["total"] == "16"
    assert result["cause"] is None


def test_cli_invalid_breakdown_still_exits_zero(tmp_path):
    path = tmp_path / "output.md"
    path.write_text(_breakdown(total="- Total: 99 hours"), encoding="utf-8")
    proc = _run(tmp_path, "validate-breakdown", "--in", str(path))
    assert proc.returncode == 0, proc.stderr
    result = json.loads(proc.stdout)
    assert result["valid"] is False
    assert result["cause"].startswith("total does not equal the sum")


def test_cli_unreadable_file_exits_zero(tmp_path):
    proc = _run(tmp_path, "validate-breakdown", "--in", str(tmp_path / "nope.md"))
    assert proc.returncode == 0, proc.stderr
    result = json.loads(proc.stdout)
    assert result["valid"] is False
    assert result["cause"].startswith("unreadable file")


def test_cli_empty_file_exits_zero(tmp_path):
    path = tmp_path / "output.md"
    path.write_text("", encoding="utf-8")
    proc = _run(tmp_path, "validate-breakdown", "--in", str(path))
    assert proc.returncode == 0
    assert json.loads(proc.stdout)["cause"] == "empty file"


def test_cli_unknown_subcommand_exits_nonzero(tmp_path):
    proc = _run(tmp_path, "no-such-command")
    assert proc.returncode == 2
    assert proc.stdout == ""


def test_cli_missing_in_exits_nonzero(tmp_path):
    proc = _run(tmp_path, "validate-breakdown")
    assert proc.returncode == 2


def test_cli_no_subcommand_exits_nonzero(tmp_path):
    assert _run(tmp_path).returncode == 2


# --- classify: fixtures ----------------------------------------------------------

REPO = "Owner/Repo"
NO_REGISTRY = f"no subsystem registry for {REPO}"
RESULT_KEYS = {"entries", "count", "complex", "word", "basis_hint"}


def _entry(name, *prefixes):
    return {
        "name": name,
        "capability": f"{name} capability",
        "boundary": f"{name} boundary",
        "prefixes": list(prefixes),
    }


def _registry_data():
    """A registry with the layout of the real one: source, test, mirror, docs."""
    return {
        "repository": REPO,
        "ignore": [".dev/", ".claude/"],
        "entries": [
            _entry("alpha", "src/pkg/alpha/", "plugins/pkg/alpha/", "tests/test_alpha"),
            _entry("core", "src/pkg/"),
            _entry("special", "src/pkg/special/"),
            _entry("documentation", "docs/"),
        ],
        "restates": [
            {
                "prefix": "docs/guide.md",
                "sources": ["src/pkg/alpha/", "plugins/pkg/alpha/"],
                "entry": "documentation",
            }
        ],
    }


def _write_registry(tmp_path, data=None, name="registry.json"):
    path = tmp_path / name
    path.write_text(json.dumps(_registry_data() if data is None else data))
    return str(path)


def _output(tmp_path, *piece_paths):
    pieces = [
        f"- p{i} | code | 1 hours | {', '.join(paths)} | text"
        for i, paths in enumerate(piece_paths, 1)
    ]
    path = tmp_path / "output.md"
    path.write_text(_breakdown(pieces, f"- Total: {len(pieces)} hours"))
    return str(path)


def _classify(tmp_path, *piece_paths, labels=(), registry=None, repo=REPO):
    registry = _write_registry(tmp_path) if registry is None else registry
    out = _output(tmp_path, *piece_paths)
    return el.classify_file(out, repo, str(tmp_path), list(labels), None, registry)


# --- classify: counting ------------------------------------------------------------


def test_one_folder_under_one_entry_counts_one(tmp_path):
    result = _classify(tmp_path, ["src/pkg/special/a.py", "src/pkg/special/b.py"])
    assert result == {
        "entries": ["special"],
        "count": 1,
        "complex": False,
        "word": "not-complex",
        "basis_hint": None,
    }


def test_source_test_sync_copy_and_mirror_count_one(tmp_path):
    paths = [
        "src/pkg/alpha/x.py",  # the source
        "tests/test_alpha_x.py",  # its test
        ".claude/pkg/alpha/x.py",  # its sync copy (ignored)
        "plugins/pkg/alpha/x.py",  # its plugin mirror
    ]
    result = _classify(tmp_path, paths)
    assert result["entries"] == ["alpha"] and result["count"] == 1
    assert result["word"] == "not-complex" and result["complex"] is False


def test_two_entries_in_one_folder_count_two_and_longest_prefix_wins(tmp_path):
    result = _classify(tmp_path, ["src/pkg/b.py", "src/pkg/special/c.py"])
    assert result["entries"] == ["core", "special"]
    assert result["count"] == 2
    assert result["word"] == "complex" and result["complex"] is True


def test_ignore_list_is_applied_first_and_adds_nothing(tmp_path):
    result = _classify(tmp_path, [".dev/tasks/x.md", ".claude/skills/y.md"])
    assert result["entries"] == [] and result["count"] == 0
    assert result["word"] == "not-complex" and result["basis_hint"] is None


def test_a_path_is_normalized_before_the_ignore_list_and_the_prefixes(tmp_path):
    registry = el.build_registry(_registry_data())
    # three `..` climb out of src/pkg/alpha/: the real path is the ignored `.dev/x`
    assert el.bucket("src/pkg/alpha/../../../.dev/x", registry) == (
        "ignored",
        None,
        None,
    )
    assert el.bucket("./src/pkg/alpha/a.py", registry)[:2] == ("mapped", "alpha")
    assert el.bucket("src/pkg//alpha/a.py", registry)[:2] == ("mapped", "alpha")
    assert el.bucket("src/pkg/alpha/", registry)[:2] == ("mapped", "alpha")  # a folder
    assert el.bucket("src/../../x.py", registry) == ("unmapped", "unmapped:..", None)
    escaped = _classify(tmp_path, ["src/pkg/alpha/../../../.dev/x", "src/pkg/b.py"])
    assert escaped["entries"] == ["core"] and escaped["count"] == 1


def test_the_no_type_class_row_is_never_read_for_any_issue_type():
    # the table marks the records with no type by JSON false; it matches no type name
    for issue_type in ("(no type)", "no type", "false", "Feature", "", None):
        assert not el._same_type(False, issue_type)
        assert not el._same_type(None, issue_type)


def test_pieces_are_one_change(tmp_path):
    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], ["docs/other.md"])
    assert result["entries"] == ["alpha", "documentation"] and result["count"] == 2
    assert result["word"] == "complex"


def test_unmapped_path_adds_no_entry_and_is_labelled_by_top_folder():
    registry = el.build_registry(_registry_data())
    got = el.classify_paths(["zz/q.py", "setup.cfg", "src/pkg/alpha/a.py"], registry)
    assert got == {"entries": ["alpha"], "unmapped": ["unmapped:.", "unmapped:zz"]}
    assert el.bucket("zz/q.py", registry) == ("unmapped", "unmapped:zz", None)


def test_unmapped_path_alone_is_not_complex_with_no_entry(tmp_path):
    result = _classify(tmp_path, ["zz/q.py"])
    assert result["entries"] == [] and result["count"] == 0
    assert result["word"] == "not-complex" and result["basis_hint"] is None


def test_restates_path_counts_zero_only_with_a_listed_source(tmp_path):
    with_source = _classify(tmp_path, ["docs/guide.md", "src/pkg/alpha/a.py"])
    assert with_source["entries"] == ["alpha"]  # the document adds nothing
    without = _classify(tmp_path, ["docs/guide.md"])
    assert without["entries"] == ["documentation"] and without["count"] == 1
    other_source = _classify(tmp_path, ["docs/guide.md", "src/pkg/b.py"])
    assert other_source["entries"] == ["core", "documentation"]
    # the source may sit in another piece of the same change
    split = _classify(tmp_path, ["docs/guide.md"], ["plugins/pkg/alpha/a.py"])
    assert split["entries"] == ["alpha"]


def test_a_plain_entry_path_beside_a_restates_path_still_counts(tmp_path):
    result = _classify(tmp_path, ["docs/guide.md", "docs/other.md"])
    assert result["entries"] == ["documentation"] and result["count"] == 1


# --- classify: flags and the empty change -----------------------------------------


def test_security_flag_with_one_entry_is_complex(tmp_path):
    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], labels=["security"])
    assert result["entries"] == ["alpha"] and result["count"] == 1
    assert result["word"] == "complex" and result["complex"] is True


@pytest.mark.parametrize("label", ["data-migration", "Security", " DATA-MIGRATION "])
def test_flag_labels_are_case_insensitive(tmp_path, label):
    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], labels=["bug", label])
    assert result["word"] == "complex"


def test_other_labels_are_no_flag(tmp_path):
    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], labels=["bug", "docs"])
    assert result["word"] == "not-complex"
    assert el.flag_labels(["Security", "x", "data-migration", "security"]) == [
        "data-migration",
        "security",
    ]


def test_zero_predicted_paths_is_not_complex_with_its_basis(tmp_path):
    out = tmp_path / "output.md"
    out.write_text(
        _breakdown(["- a | docs | 2 hours |  | none"], "- Total: 2 hours"),
        encoding="utf-8",
    )
    result = el.classify_file(
        str(out), REPO, str(tmp_path), [], None, _write_registry(tmp_path)
    )
    assert result == {
        "entries": [],
        "count": 0,
        "complex": False,
        "word": "not-complex",
        "basis_hint": "no predicted paths",
    }


def test_zero_predicted_paths_with_a_flag_keeps_the_flag_rule():
    registry = el.build_registry(_registry_data())
    result = el.structural_result([], registry, ["security"])
    assert result["word"] == "complex"
    assert result["basis_hint"] == "no predicted paths"


# --- classify: failed discovery and missing or bad registry -----------------------


@pytest.mark.parametrize(
    "text, cause",
    [
        ("", "empty file"),
        (_breakdown(total="- Total: 99 hours"), "total does not equal the sum"),
        (_breakdown(["- a | code | 0 hours | x.py | t"], "- Total: 1 hours"), "line"),
        ("# nothing\n- Total: 1 hours\n", "no pieces"),
    ],
)
def test_invalid_breakdown_never_gives_not_complex(tmp_path, text, cause):
    out = tmp_path / "output.md"
    out.write_text(text, encoding="utf-8")
    result = el.classify_file(
        str(out), REPO, str(tmp_path), [], None, _write_registry(tmp_path)
    )
    assert set(result) == RESULT_KEYS
    assert result["word"] is None and result["complex"] is False
    assert result["entries"] == [] and result["count"] == 0
    assert result["basis_hint"].startswith("invalid breakdown: ")
    assert cause in result["basis_hint"]


def test_missing_input_file_is_a_failed_discovery(tmp_path):
    result = el.classify_file(
        str(tmp_path / "none.md"),
        REPO,
        str(tmp_path),
        [],
        None,
        _write_registry(tmp_path),
    )
    assert result["word"] is None
    assert result["basis_hint"].startswith("invalid breakdown: unreadable file")


def test_missing_registry_gives_no_structural_result(tmp_path):
    missing = str(tmp_path / "nope.json")
    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], registry=missing)
    assert result == {
        "entries": [],
        "count": 0,
        "complex": False,
        "word": None,
        "basis_hint": NO_REGISTRY,
    }


@pytest.mark.parametrize(
    "change",
    [
        lambda d: d["entries"][0].update(name=""),  # the empty name of the task
        lambda d: d["entries"][0].update(name="   "),
        lambda d: d["entries"][0].update(capability=""),
        lambda d: d["entries"][0].update(boundary=" "),
        lambda d: d["entries"][0].update(prefixes=[]),
        lambda d: d["entries"][0].pop("prefixes"),
        lambda d: d["entries"][1].update(name="alpha"),  # names not unique
        lambda d: d["entries"][1].update(prefixes=["src/pkg/alpha/"]),  # shared prefix
        lambda d: d["entries"][1].update(prefixes=[".dev/x/"]),  # under ignore
        lambda d: d.update(ignore=[".dev/"]),  # .claude/ missing
        lambda d: d.pop("ignore"),
        lambda d: d.update(entries=[]),
        lambda d: d.update(entries=["alpha"]),
        lambda d: d["restates"][0].update(entry="nobody"),
        lambda d: d["restates"][0].update(sources=[]),
        lambda d: d["restates"][0].update(sources=[".dev/x"]),
        lambda d: d.update(restates={"prefix": "x"}),
    ],
)
def test_invalid_registry_gives_no_structural_result(tmp_path, change):
    data = _registry_data()
    change(data)
    registry = _write_registry(tmp_path, data)
    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], registry=registry)
    assert result["word"] is None and result["complex"] is False
    assert result["basis_hint"] == NO_REGISTRY
    with pytest.raises(el.RegistryError):
        el.build_registry(data)


def test_registry_that_is_not_json_or_not_an_object(tmp_path):
    for text in ("{not json", "[]", "", "\xff"):
        path = tmp_path / "bad.json"
        path.write_text(text, encoding="utf-8")
        result = _classify(tmp_path, ["src/pkg/a.py"], registry=str(path))
        assert result["basis_hint"] == NO_REGISTRY and result["word"] is None
    binary = tmp_path / "bin.json"
    binary.write_bytes(b"\xff\xfe\x00\x80")
    result = _classify(tmp_path, ["src/pkg/a.py"], registry=str(binary))
    assert result["basis_hint"] == NO_REGISTRY


def test_registry_of_another_repository_counts_as_no_registry(tmp_path):
    data = _registry_data()
    data["repository"] = "Someone/Else"
    registry = _write_registry(tmp_path, data)
    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], registry=registry)
    assert result["basis_hint"] == NO_REGISTRY and result["word"] is None
    del data["repository"]
    registry = _write_registry(tmp_path, data)
    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], registry=registry)
    assert result["basis_hint"] == NO_REGISTRY


def test_repository_match_ignores_case(tmp_path):
    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], repo="OWNER/repo")
    assert result["entries"] == ["alpha"] and result["basis_hint"] is None


def test_registry_draft_notice_is_not_required(tmp_path):
    data = _registry_data()
    assert "draft_notice" not in data
    assert el.build_registry(data)["repository"] == REPO


# --- classify: the constants block and the registry path --------------------------


def _write_constants(tmp_path, registry_path, name="estimate.md", extra=""):
    block = json.dumps(
        {"estimate_constants": {"phase": 1, "registry_path": registry_path}}
    )
    path = tmp_path / name
    path.write_text(f"# Constants\n\n```json\n{block}\n```\n{extra}")
    return str(path)


def test_registry_path_is_read_from_the_shipped_constants_block(tmp_path):
    data = json.loads(
        re.search(r"```json\n(.*?)```", _ESTIMATE_MD.read_text(), re.DOTALL).group(1)
    )
    relative = data["estimate_constants"]["registry_path"]
    assert el.read_registry_path(str(_ESTIMATE_MD)) == (relative, None)
    # no --constants and no --registry: the default is refs/estimate.md of the skill
    target = tmp_path / relative
    target.parent.mkdir(parents=True)
    target.write_text(json.dumps(_registry_data()))
    out = _output(tmp_path, ["src/pkg/alpha/a.py"])
    result = el.classify_file(out, REPO, str(tmp_path), [], None, None)
    assert result["entries"] == ["alpha"] and result["basis_hint"] is None


def test_registry_path_of_a_given_constants_file_is_joined_to_root(tmp_path):
    (tmp_path / "conf").mkdir()
    (tmp_path / "conf" / "r.json").write_text(json.dumps(_registry_data()))
    constants = _write_constants(tmp_path, "conf/r.json")
    out = _output(tmp_path, ["src/pkg/special/a.py"])
    result = el.classify_file(out, REPO, str(tmp_path), [], constants, None)
    assert result["entries"] == ["special"]


def test_registry_option_replaces_the_constants_lookup(tmp_path):
    constants = _write_constants(tmp_path, "does/not/exist.json")
    out = _output(tmp_path, ["src/pkg/special/a.py"])
    registry = _write_registry(tmp_path)
    result = el.classify_file(out, REPO, str(tmp_path), [], constants, registry)
    assert result["entries"] == ["special"]


def test_constants_file_without_a_usable_block_is_no_registry(tmp_path):
    out = _output(tmp_path, ["src/pkg/special/a.py"])
    block = json.dumps({"estimate_constants": {"registry_path": "r.json"}})
    (tmp_path / "r.json").write_text(json.dumps(_registry_data()))
    cases = {
        "none.md": "no block at all\n",
        "twice.md": f"```json\n{block}\n```\n\n```json\n{block}\n```\n",
        "broken.md": '```json\n{"estimate_constants": \n```\n',
        "nopath.md": '```json\n{"estimate_constants": {"phase": 1}}\n```\n',
        "badpath.md": '```json\n{"estimate_constants": {"registry_path": 5}}\n```\n',
        "notdict.md": '```json\n{"estimate_constants": []}\n```\n',
    }
    for name, text in cases.items():
        (tmp_path / name).write_text(text)
        result = el.classify_file(
            out, REPO, str(tmp_path), [], str(tmp_path / name), None
        )
        assert result["basis_hint"] == NO_REGISTRY, name
    missing = el.classify_file(
        out, REPO, str(tmp_path), [], str(tmp_path / "gone.md"), None
    )
    assert missing["basis_hint"] == NO_REGISTRY


def test_a_missing_registry_file_named_by_the_constants_is_no_registry(tmp_path):
    constants = _write_constants(tmp_path, ".dev/estimation/subsystems.json")
    out = _output(tmp_path, ["src/pkg/special/a.py"])
    result = el.classify_file(out, REPO, str(tmp_path), [], constants, None)
    assert result["basis_hint"] == NO_REGISTRY and result["word"] is None


# --- classify: the command line ---------------------------------------------------


def test_main_prints_one_five_key_json_line_and_returns_zero(tmp_path, capsys):
    out = _output(tmp_path, ["src/pkg/alpha/a.py", "docs/x.md"])
    registry = _write_registry(tmp_path)
    argv = ["classify", "--in", out, "--repo", REPO, "--root", str(tmp_path)]
    issue = tmp_path / "issue.json"
    issue.write_text(json.dumps({"labels": [{"name": "bug"}, {"name": "security"}]}))
    assert el.main([*argv, "--registry", registry, "--issue", str(issue)]) == 0
    text = capsys.readouterr().out
    assert text.count("\n") == 1
    result = json.loads(text)
    assert set(result) == RESULT_KEYS
    assert result["entries"] == ["alpha", "documentation"] and result["count"] == 2
    assert result["complex"] is True and result["word"] == "complex"


def test_labels_are_read_from_the_issue_file_and_hostile_names_are_inert(tmp_path):
    hostile = [
        {"name": "$(touch PWNED)"},
        {"name": "`touch PWNED`"},
        {"name": "a'b\"c; touch PWNED"},
        {"name": "Security"},  # the one real flag, in another letter case
        "not a dict",
        {"name": 5},
        {},
    ]
    issue = tmp_path / "issue.json"
    issue.write_text(json.dumps({"labels": hostile}))
    assert el.labels_from_issue(str(issue)) == [
        "$(touch PWNED)",
        "`touch PWNED`",
        "a'b\"c; touch PWNED",
        "Security",
    ]
    labels = el.labels_from_issue(str(issue))
    result = _classify(tmp_path, ["src/pkg/alpha/a.py"], labels=labels)
    assert result["word"] == "complex"  # only the real flag counts
    assert not (tmp_path / "PWNED").exists()


def test_a_missing_or_malformed_issue_file_gives_no_label(tmp_path):
    assert el.labels_from_issue(None) == [] and el.labels_from_issue("") == []
    assert el.labels_from_issue(str(tmp_path / "gone.json")) == []
    for text in (
        "not json",
        "[]",
        "null",
        '{"labels": "security"}',
        '{"labels": null}',
    ):
        bad = tmp_path / "bad.json"
        bad.write_text(text)
        assert el.labels_from_issue(str(bad)) == [], text


def test_the_classify_command_has_no_labels_option():
    parser = el.build_parser()
    with pytest.raises(SystemExit):
        parser.parse_args(
            ["classify", "--in", "x", "--repo", "a/b", "--root", "r", "--labels", "bug"]
        )


def test_cli_classify_subprocess(tmp_path):
    out = _output(tmp_path, ["src/pkg/alpha/a.py"])
    registry = _write_registry(tmp_path)
    proc = _run(
        tmp_path,
        *["classify", "--in", out, "--repo", REPO, "--root", str(tmp_path)],
        "--registry",
        registry,
    )
    assert proc.returncode == 0, proc.stderr
    assert json.loads(proc.stdout) == {
        "entries": ["alpha"],
        "count": 1,
        "complex": False,
        "word": "not-complex",
        "basis_hint": None,
    }


def test_cli_classify_data_problems_exit_zero(tmp_path):
    out = tmp_path / "output.md"
    out.write_text("", encoding="utf-8")
    base = ["classify", "--repo", REPO, "--root", str(tmp_path)]
    proc = _run(tmp_path, *base, "--in", str(out))
    assert proc.returncode == 0, proc.stderr
    assert json.loads(proc.stdout)["basis_hint"] == "invalid breakdown: empty file"
    good = _output(tmp_path, ["src/pkg/a.py"])
    proc = _run(tmp_path, *base, "--in", good)  # no registry at the root
    assert proc.returncode == 0, proc.stderr
    assert json.loads(proc.stdout)["basis_hint"] == NO_REGISTRY


@pytest.mark.parametrize("drop", ["--in", "--repo", "--root"])
def test_cli_classify_missing_argument_exits_nonzero(tmp_path, drop):
    args = {"--in": "x.md", "--repo": REPO, "--root": str(tmp_path)}
    del args[drop]
    proc = _run(tmp_path, "classify", *[v for kv in args.items() for v in kv])
    assert proc.returncode == 2
    assert proc.stdout == ""


# --- classify: the real registry --------------------------------------------------


@pytest.mark.skipif(not _REAL_REGISTRY.is_file(), reason="registry file is absent")
def test_real_registry_layout_source_test_sync_copy_and_mirror_count_one(tmp_path):
    out = _output(
        tmp_path,
        [
            "src/superclaude/skills/sc-workflow-protocol/SKILL.md",
            "tests/skills/test_workflow_plan.py",
            ".claude/skills/sc-workflow-protocol/SKILL.md",
            "plugins/superclaude/skills/sc-workflow-protocol/SKILL.md",
        ],
    )
    result = el.classify_file(
        out, "ironbellyorg/ironclaude", str(_REPO_ROOT), [], None, str(_REAL_REGISTRY)
    )
    assert result["entries"] == ["workflow-and-implementation"]
    assert result["count"] == 1 and result["word"] == "not-complex"


# --- classify: cross-check against the package classifier --------------------------


def _snapshot_rows():
    if not _SNAPSHOT.is_file() or not _REAL_REGISTRY.is_file():
        pytest.skip("the snapshot or the registry file is absent")
    with _SNAPSHOT.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def _real_registries():
    package = cp.load_registry(_REAL_REGISTRY)
    script, cause = el.load_registry(_REAL_REGISTRY, "IronbellyOrg/IronClaude")
    assert script is not None, cause
    return package, script


def test_cross_check_against_the_package_classifier_on_the_snapshot():
    rows = [r for r in _snapshot_rows() if r["subsystems"]["basis"] == "paths"]
    package_registry, script_registry = _real_registries()
    differences = []
    for row in rows:
        sub = row["subsystems"]
        truncated = {p["number"]: p["files_truncated"] for p in sub["prs"]}
        prs = [
            {
                "number": pr["number"],
                "paths": pr["changed_paths"],
                "files_truncated": truncated[pr["number"]],
            }
            for pr in row["merged_prs"]
        ]
        expected = cp.classify_change(prs, package_registry, sub["flag_labels"])
        every = [p for pr in prs for p in pr["paths"]]
        got = el.structural_result(every, script_registry, sub["flag_labels"])
        if (got["entries"], got["word"], got["count"]) != (
            expected["entries"],
            expected["structural"],
            expected["entry_count"],
        ):
            differences.append(row["record_key"])
    print(f"CROSS-CHECK compared={len(rows)} differences={len(differences)}")
    assert len(rows) == 50
    assert differences == []


def test_cross_check_records_without_a_linked_pull_request():
    rows = [r for r in _snapshot_rows() if r["subsystems"]["basis"] == "no-linked-pr"]
    package_registry, script_registry = _real_registries()
    for row in rows:
        flags = row["subsystems"]["flag_labels"]
        expected = cp.classify_change([], package_registry, flags)
        got = el.structural_result([], script_registry, flags)
        assert row["merged_prs"] == [] and got["entries"] == expected["entries"] == []
        assert got["basis_hint"] == "no predicted paths"
        if flags:  # a flag makes both complex
            assert got["word"] == expected["structural"] == "complex"
        else:  # the script says not-complex where the package gives no word
            assert got["word"] == "not-complex"
            assert expected["structural"] is None
            assert row["subsystems"]["structural"] is None
    print(f"CROSS-CHECK no-linked-pr records={len(rows)}")
    assert len(rows) == 5


# --- static checks on the script text ---------------------------------------------


def test_script_has_no_write_verbs():
    text = _SCRIPT.read_text(encoding="utf-8")
    hits = [m.group(0) for m in _WRITE_VERBS.finditer(text)]
    assert hits == []


def test_script_names_no_source_tree_path():
    assert "src/superclaude/" not in _SCRIPT.read_text(encoding="utf-8")


def test_script_is_stdlib_only():
    text = _SCRIPT.read_text(encoding="utf-8")
    imported = set(re.findall(r"^(?:import|from)\s+(\w+)", text, re.MULTILINE))
    assert imported <= {
        "__future__",
        "argparse",
        "decimal",
        "hashlib",
        "json",
        "posixpath",
        "re",
        "sys",
        "tempfile",
        "pathlib",
    }
