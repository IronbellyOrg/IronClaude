"""`superclaude review verify-citations`: advisory flags, the re-read set, and nothing dropped."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main


def _line(fid, path, start, end, quote=None):
    cit = {"role": "source", "path": path, "line_start": start, "line_end": end}
    if quote:
        cit["quote"] = quote
    return json.dumps(
        {
            "id": fid,
            "severity": "MAJOR",
            "blocking": True,
            "category": "other",
            "claim": f"claim {fid}",
            "refs": ["R-1"],
            "citations": [cit],
        }
    )


def _card(*lines):
    return (
        "card\n\n## Findings block\n\n```findings-v2\n" + "\n".join(lines) + "\n```\n"
    )


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "repo"
    (root / "src").mkdir(parents=True)
    (root / "src/a.py").write_text(
        "alpha beta gamma delta\nsecond line here\nthird line\n"
    )
    outside = tmp_path / "secret.txt"
    outside.write_text("x\n")
    (root / "src/link.txt").symlink_to(outside)
    cards = tmp_path / "cards"
    cards.mkdir()
    (cards / "r1.md").write_text(
        _card(
            _line("OK", "src/a.py", 1, 2, "alpha beta gamma delta"),
            _line("NOFILE", "src/nope.py", 1, 1),
            _line("RANGE", "src/a.py", 2, 9),
            _line("QUOTE", "src/a.py", 1, 1, "words that are not in the file"),
            _line("OUTSIDE", "src/link.txt", 1, 1),
        )
    )
    (cards / "r2.md").write_text(_card(_line("UNLISTED", "src/other.py", 1, 1)))
    snap = tmp_path / "input-snapshot.yaml"
    snap.write_text(
        "file_list:\n  - path: src/a.py\n  - path: src/nope.py\n  - path: src/link.txt\n"
    )
    return tmp_path, root


def _run(tmp, root, *extra, out="out"):
    return CliRunner().invoke(
        main,
        [
            "review", "verify-citations", "--cards", str(tmp / "cards"),
            "--snapshot", str(tmp / "input-snapshot.yaml"), "--root", str(root),
            "--out", str(tmp / out), *extra,
        ],
    )  # fmt: skip


def _result(tmp, out="out"):
    return json.loads((tmp / out / "panel/precheck.json").read_text())


def _by_id(result):
    return {(r["reviewer_id"], r["finding_id"]): r for r in result["citations"]}


def test_each_flag_and_a_clean_citation(repo):
    tmp, root = repo
    res = _run(tmp, root)
    assert res.exit_code == 0, res.output
    rows = _by_id(_result(tmp))
    assert rows[("r1", "OK")]["flag"] is None
    assert rows[("r1", "NOFILE")]["flag"] == "missing-file"
    assert rows[("r1", "RANGE")]["flag"] == "out-of-range"
    quote = rows[("r1", "QUOTE")]
    assert quote["flag"] == "quote-not-found" and quote["advisory"] is True
    assert rows[("r1", "NOFILE")]["advisory"] is False
    assert rows[("r1", "RANGE")]["advisory"] is False


def test_the_shared_check_flags_a_findings_v1_core_finding_with_a_bad_citation(repo):
    """G4 paired test: one shared function, used by a core (findings-v1) finding and by verify-citations."""
    from superclaude.cli.review import findings as fnd

    _tmp, root = repo
    snap = {"src/a.py", "src/nope.py"}

    def core(fid, *cits):
        obj = json.loads(_line(fid, "x", 1, 1))
        obj["citations"] = [
            {"role": "source", "path": p, "line_start": s, "line_end": e, **q}
            for p, s, e, q in cits
        ]
        return json.dumps(obj)

    text = (
        "r\n\n## Findings block\n\n```findings-v1\n"
        + "\n".join(
            [
                core("MISS", ("src/nope.py", 1, 1, {})),
                core("RANGE", ("src/a.py", 2, 9, {})),
                core(
                    "QUOTE",
                    ("src/a.py", 1, 1, {"quote": "words that are not in the file"}),
                ),
                core("GOOD", ("src/a.py", 1, 2, {"quote": "alpha beta gamma delta"})),
            ]
        )
        + "\n```\n"
    )
    block = fnd.parse_block(text)
    assert block["ok"] is True, block["errors"]
    cache: dict = {}
    got = {
        f["id"]: fnd.check_finding_citations(f, snap, root.resolve(), cache)[0]
        for f in block["findings"]
    }
    assert [got[k][2] for k in ("MISS", "RANGE", "QUOTE", "GOOD")] == [
        "missing-file",
        "out-of-range",
        "quote-not-found",
        None,
    ]
    assert got["MISS"][3] == "not-readable"
    # a malformed citation is skipped and still counted
    bad = {"citations": [{"role": "x"}, got["GOOD"][1]]}
    rows = fnd.check_finding_citations(bad, snap, root.resolve(), cache)
    assert [r[0] for r in rows] == [2]
    # verify_cmd keeps no copy of the check
    from superclaude.cli.review import verify_cmd

    assert not hasattr(verify_cmd, "_check") and not hasattr(verify_cmd, "_norm")


def test_a_coverage_linked_finding_is_checked_when_the_context_is_given(repo):
    tmp, root = repo
    row = json.loads(_line("COV", "src/nope.py", 1, 1))
    row["coverage_rows"] = ["R-1"]
    (tmp / "cards/r3.md").write_text(_card(json.dumps(row)))
    assert ("r3", "COV") not in _by_id(_run_ok(tmp, root))
    cover = tmp / "coverage.json"
    entry = {"assigned": ["R-1"], "observed": ["R-1"]}
    cover.write_text(json.dumps({"r1": {}, "r2": {}, "r3": entry}))
    rows = _by_id(_run_ok(tmp, root, "--coverage", str(cover), out="out2"))
    assert rows[("r3", "COV")]["flag"] == "missing-file"
    cover.write_text(json.dumps({"r1": {}, "r2": {}, "r3": {"assigned": "R-1"}}))
    res = _run(tmp, root, "--coverage", str(cover), out="out3")
    assert res.exit_code != 0 and "must be a list of strings" in res.output
    # a file that omits a card is an error, not a silent skip of that card's coverage-linked findings
    cover.write_text(json.dumps({"r1": {}, "r3": entry}))
    res = _run(tmp, root, "--coverage", str(cover), out="out4")
    assert res.exit_code != 0 and "has no entry for r2" in res.output


def _run_ok(tmp, root, *extra, out="out"):
    res = _run(tmp, root, *extra, out=out)
    assert res.exit_code == 0, res.output
    return _result(tmp, out)


def test_path_outside_the_snapshot_or_the_root_is_missing_file(repo):
    tmp, root = repo
    _run(tmp, root)
    rows = _by_id(_result(tmp))
    assert rows[("r2", "UNLISTED")]["flag"] == "missing-file"
    assert rows[("r2", "UNLISTED")]["reason"] == "not-in-snapshot"
    assert rows[("r1", "OUTSIDE")]["flag"] == "missing-file"
    assert rows[("r1", "OUTSIDE")]["reason"] == "outside-root"


def test_reread_set_lists_every_flagged_citation(repo):
    tmp, root = repo
    _run(tmp, root)
    result = _result(tmp)
    flagged = {
        (r["reviewer_id"], r["finding_id"]) for r in result["citations"] if r["flag"]
    }
    assert flagged == {("r1", f) for f in ("NOFILE", "RANGE", "QUOTE", "OUTSIDE")} | {
        ("r2", "UNLISTED")
    }
    assert {
        (r["reviewer_id"], r["finding_id"]) for r in result["reread_set"]
    } == flagged
    assert result["flagged"] == 5 and result["checked"] == 6
    assert result["by_flag"] == {
        "missing-file": 3,
        "out-of-range": 1,
        "quote-not-found": 1,
    }


def _keys(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            yield from _keys(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _keys(v)


def test_nothing_is_dropped_and_no_card_changes(repo):
    tmp, root = repo
    before = {p.name: p.read_bytes() for p in (tmp / "cards").iterdir()}
    _run(tmp, root)
    assert not [k for k in _keys(_result(tmp)) if "drop" in k]
    assert {p.name: p.read_bytes() for p in (tmp / "cards").iterdir()} == before
    assert sorted(p.name for p in (tmp / "out").rglob("*") if p.is_file()) == [
        "precheck.json"
    ]


def test_running_twice_is_byte_identical(repo):
    tmp, root = repo
    _run(tmp, root)
    first = (tmp / "out/panel/precheck.json").read_bytes()
    _run(tmp, root)
    assert (tmp / "out/panel/precheck.json").read_bytes() == first


def test_empty_cards_dir_is_an_error(repo):
    tmp, root = repo
    (tmp / "empty").mkdir()
    res = CliRunner().invoke(
        main,
        ["review", "verify-citations", "--cards", str(tmp / "empty"), "--snapshot", str(tmp / "input-snapshot.yaml"), "--out", str(tmp / "o")],
    )  # fmt: skip
    assert res.exit_code != 0 and "no *.md cards" in res.output


def test_review_help_lists_verify_citations():
    res = CliRunner().invoke(main, ["review", "--help"])
    assert res.exit_code == 0 and "verify-citations" in res.output


# ------------------------------------------------------------ opt-in strict mode of the shared check (issue 1041)
# The class is reached as fnd.CitationCheckError inside each test body, never by a module-level import, so a
# run on source without the change fails inside each test and the other tests of this file still run.

LIST_MESSAGE = "citations must be a list of 1 to 8 citations"
SHAPE_MESSAGE = "citation role must be plan, spec, source, test, diff or artifact"


def _cit(path, start=1, end=1, quote=None):
    c = {"role": "source", "path": path, "line_start": start, "line_end": end}
    if quote:
        c["quote"] = quote
    return c


STRICT_CASES = [
    pytest.param(
        _cit("src/other.py"), "missing-file", "not-in-snapshot", id="not-in-snapshot"
    ),
    pytest.param(
        _cit("src/link.txt"), "missing-file", "outside-root", id="outside-root"
    ),
    pytest.param(
        _cit("src/absent.py"), "missing-file", "not-readable", id="not-readable"
    ),
    pytest.param(
        _cit("src/a.py", 2, 9), "out-of-range", "file has 3 lines", id="out-of-range"
    ),
    pytest.param(
        _cit("src/empty.py"), "out-of-range", "file has 0 lines", id="empty-file"
    ),
    pytest.param(
        _cit("src/a.py", 4, 4), "out-of-range", "file has 3 lines", id="last-plus-one"
    ),
    pytest.param(
        _cit("src/a.py", 1, 1, "words that are not in the file"),
        "quote-not-found",
        "quote is not in the cited lines",
        id="quote-not-found",
    ),
    pytest.param(
        {"role": "x"}, "malformed-citation", SHAPE_MESSAGE, id="malformed-member"
    ),
]
STRICT_SNAPSHOT = {"src/a.py", "src/link.txt", "src/absent.py", "src/empty.py"}


@pytest.mark.parametrize(("citation", "flag", "reason"), STRICT_CASES)
def test_hard_fail_raises_for_each_defined_problem(repo, citation, flag, reason):
    from superclaude.cli.review import findings as fnd

    _tmp, root = repo
    (root / "src/empty.py").write_text("")
    with pytest.raises(fnd.CitationCheckError) as info:
        fnd.check_finding_citations(
            {"citations": [citation]},
            STRICT_SNAPSHOT,
            root.resolve(),
            {},
            hard_fail=True,
        )
    assert info.value.failures == [(1, citation, flag, reason)]
    assert str(info.value).splitlines() == [
        "1 citation(s) failed the strict check",
        f"citation 1: {flag} ({reason})",
    ]


def test_hard_fail_rejects_an_invalid_citation_list(repo):
    from superclaude.cli.review import findings as fnd

    _tmp, root = repo
    root = root.resolve()
    snap = {"src/a.py"}
    good = _cit("src/a.py")

    def strict(finding):
        return fnd.check_finding_citations(finding, snap, root, {}, hard_fail=True)

    def default(finding):
        return fnd.check_finding_citations(finding, snap, root, {})

    for bad in ([], 0, "", False, {}, "abc", 5, [good] * 9):
        with pytest.raises(fnd.CitationCheckError) as info:
            strict({"citations": bad})
        assert info.value.failures == [(0, None, "malformed-citation", LIST_MESSAGE)]
        assert str(info.value).splitlines()[1] == (
            f"citation list: malformed-citation ({LIST_MESSAGE})"
        )
    assert len(strict({"citations": [good] * 8})) == 8
    assert strict({}) == [] and strict({"citations": None}) == []
    # a default call stays as it is today
    for value in ([], 0, "", False, {}, "abc"):
        assert default({"citations": value}) == []
    with pytest.raises(
        TypeError
    ):  # today's behaviour for an int, pinned and not fixed here
        default({"citations": 5})
    assert (
        len(default({"citations": [good] * 9})) == 9
    )  # one row per citation, never []


def test_hard_fail_reports_all_failures_and_fills_the_cache(repo):
    from superclaude.cli.review import findings as fnd

    _tmp, root = repo
    root = root.resolve()
    snap = {"src/a.py", "src/nope.py"}
    finding = {
        "citations": [
            _cit("src/nope.py"),
            _cit("src/a.py", 2, 9),
            _cit("src/a.py", 1, 1, "words that are not in the file"),
            _cit("src/a.py", 1, 2, "alpha beta gamma delta"),
        ]
    }
    default_cache: dict = {}
    fnd.check_finding_citations(finding, snap, root, default_cache)
    strict_cache: dict = {}
    with pytest.raises(fnd.CitationCheckError) as info:
        fnd.check_finding_citations(finding, snap, root, strict_cache, hard_fail=True)
    assert [f[0] for f in info.value.failures] == [1, 2, 3]
    assert strict_cache == default_cache
    assert str(info.value).splitlines()[0] == "3 citation(s) failed the strict check"
    # two malformed members and one missing file give three rows; the malformed ones are never read
    mixed = {"citations": [{"role": "x"}, _cit("src/nope.py"), "not a dict"]}
    cache: dict = {}
    with pytest.raises(fnd.CitationCheckError) as info:
        fnd.check_finding_citations(mixed, snap, root, cache, hard_fail=True)
    assert [(f[0], f[2]) for f in info.value.failures] == [
        (1, "malformed-citation"),
        (2, "missing-file"),
        (3, "malformed-citation"),
    ]
    assert set(cache) == {"src/nope.py"}


def test_hard_fail_passes_a_clean_finding_unchanged(repo):
    from superclaude.cli.review import findings as fnd

    _tmp, root = repo
    root = root.resolve()
    snap = {"src/a.py"}
    finding = {
        "citations": [
            _cit("src/a.py", 1, 2, "alpha beta gamma delta"),
            _cit("src/a.py", 3, 3),  # the last line of the file
            _cit(
                "src/a.py", 2, 3, "second   line here\nthird line"
            ),  # two lines, other spacing
        ]
    }
    rows = fnd.check_finding_citations(finding, snap, root, {})
    assert [r[2] for r in rows] == [None, None, None]
    strict = fnd.check_finding_citations(finding, snap, root, {}, hard_fail=True)
    assert strict == rows


def test_default_and_explicit_false_only_flag(repo):
    from superclaude.cli.review import findings as fnd

    _tmp, root = repo
    root = root.resolve()
    snap = {"src/a.py"}
    finding = {"citations": [_cit("src/nope.py"), _cit("src/a.py", 2, 9)]}
    default = fnd.check_finding_citations(finding, snap, root, {})
    explicit = fnd.check_finding_citations(finding, snap, root, {}, hard_fail=False)
    assert default == explicit
    assert [r[2] for r in default] == ["missing-file", "out-of-range"]


def test_hard_fail_retry_needs_a_fresh_cache(repo):
    from superclaude.cli.review import findings as fnd

    _tmp, root = repo
    root = root.resolve()
    snap = {"src/late.py"}
    finding = {"citations": [_cit("src/late.py")]}
    old: dict = {}
    with pytest.raises(fnd.CitationCheckError):
        fnd.check_finding_citations(finding, snap, root, old, hard_fail=True)
    (root / "src/late.py").write_text("now there\n")
    rows = fnd.check_finding_citations(finding, snap, root, {}, hard_fail=True)
    assert [r[2] for r in rows] == [None]
    with pytest.raises(fnd.CitationCheckError):  # the old cache keeps the stale flag
        fnd.check_finding_citations(finding, snap, root, old, hard_fail=True)


# Captured once on the untouched base (branch head 7efa22639, base gate green) by capture_base_constants.py of
# the plan package TASK-WF-designSpecRegen1-20261222-053854, before any edit; never regenerated from edited code.
DEFAULT_RUN_PRECHECK_SHA256 = (
    "cbab71368aed3b9757496fcef9be4391a5d52cb3adf3ad6ff8973a886614a2a3"
)
DEFAULT_RUN_CONSOLE = (
    '{"checked": 6, "flagged": 5, "written": "<OUT>/panel/precheck.json"}\n'
)
COVERAGE_RUN_PRECHECK_SHA256 = (
    "8f9a0c512e0371a516ad77ee0d14bb712cfc6375a7cb1d7043cde774045b4871"
)
COVERAGE_RUN_CONSOLE = (
    '{"checked": 7, "flagged": 6, "written": "<OUT>/panel/precheck.json"}\n'
)


def test_default_output_is_byte_identical(repo):
    """Characterization: `review verify-citations` output on its existing fixtures is pinned by base literals."""
    tmp, root = repo
    cards = {p.name: p.read_bytes() for p in (tmp / "cards").iterdir()}
    res = _run(tmp, root)
    assert res.exit_code == 0, res.output
    out = tmp / "out"
    precheck = (out / "panel/precheck.json").read_bytes()
    assert hashlib.sha256(precheck).hexdigest() == DEFAULT_RUN_PRECHECK_SHA256
    assert res.output == DEFAULT_RUN_CONSOLE.replace("<OUT>", str(out))
    assert {p.name: p.read_bytes() for p in (tmp / "cards").iterdir()} == cards
    assert [p.name for p in out.rglob("*") if p.is_file()] == ["precheck.json"]
    # the --coverage run of test_a_coverage_linked_finding_is_checked_when_the_context_is_given
    row = json.loads(_line("COV", "src/nope.py", 1, 1))
    row["coverage_rows"] = ["R-1"]
    (tmp / "cards/r3.md").write_text(_card(json.dumps(row)))
    cover = tmp / "coverage.json"
    entry = {"assigned": ["R-1"], "observed": ["R-1"]}
    cover.write_text(json.dumps({"r1": {}, "r2": {}, "r3": entry}))
    res = _run(tmp, root, "--coverage", str(cover), out="out2")
    assert res.exit_code == 0, res.output
    out2 = tmp / "out2"
    precheck = (out2 / "panel/precheck.json").read_bytes()
    assert hashlib.sha256(precheck).hexdigest() == COVERAGE_RUN_PRECHECK_SHA256
    assert res.output == COVERAGE_RUN_CONSOLE.replace("<OUT>", str(out2))
    assert [p.name for p in out2.rglob("*") if p.is_file()] == ["precheck.json"]


def test_unresolved_root_reports_outside_root(repo):
    """Characterization: a relative root flags every citation, which is why strict callers pass root.resolve()."""
    from superclaude.cli.review import findings as fnd

    rows = fnd.check_finding_citations(
        {"citations": [_cit("src/a.py")]}, {"src/a.py"}, Path("."), {}
    )
    assert [(r[2], r[3]) for r in rows] == [("missing-file", "outside-root")]
