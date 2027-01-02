"""The review settings file, its reader, `--caller` on `review panel resolve` and the settings hash of `review merge`."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review import callers

ROWS = {
    "spec-panel": {"template": None, "env": None, "strict_distinct": False},
    "reflect-pre": {
        "template": "@wonsol",
        "env": "anthropic-only",
        "strict_distinct": True,
    },
}


def _file(tmp_path, rows=None, schema=callers.SCHEMA, name="callers.json"):
    path = tmp_path / name
    path.write_text(
        json.dumps({"schema": schema, "callers": ROWS if rows is None else rows})
    )
    return path


def test_the_packaged_file_has_exactly_the_two_rows():
    data = json.loads(callers.PACKAGED.read_text())
    assert data == {"schema": callers.SCHEMA, "callers": ROWS}
    for caller, row in ROWS.items():
        assert callers.load_row(caller, environ={}) == (row, {})


def test_lookup_order_is_flag_then_variable_then_packaged(tmp_path, monkeypatch):
    flag = _file(tmp_path, {"spec-panel": {**ROWS["spec-panel"], "env": "a"}}, name="f")
    var = _file(tmp_path, {"spec-panel": {**ROWS["spec-panel"], "env": "b"}}, name="v")
    environ = {callers.ENV_VAR: str(var)}
    row, named = callers.load_row("spec-panel", str(flag), environ)
    assert row["env"] == "a"
    assert named == {
        "callers_file": str(flag),
        "callers_file_sha256": hashlib.sha256(flag.read_bytes()).hexdigest(),
    }
    assert callers.load_row("spec-panel", None, environ)[0]["env"] == "b"
    # a file in the project or the home folder is never looked for
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("HOME", str(tmp_path))
    (tmp_path / ".superclaude").mkdir()
    _file(tmp_path / ".superclaude", {}, name="review-callers.json")
    assert callers.load_row("spec-panel", environ={}) == (ROWS["spec-panel"], {})


@pytest.mark.parametrize(
    "rows,schema,says",
    [
        (ROWS, "review-callers/2", "schema"),
        ({**ROWS, "auggie": ROWS["spec-panel"]}, None, "unknown caller 'auggie'"),
        ({"spec-panel": {**ROWS["spec-panel"], "cap": 4}}, None, "unknown key 'cap'"),
        ({"spec-panel": {"template": None, "env": None}}, None, "missing key"),
        ({"spec-panel": {**ROWS["spec-panel"], "template": "wonsol"}}, None, "@name"),
        ({"spec-panel": {**ROWS["spec-panel"], "env": ""}}, None, "'env'"),
        (
            {"spec-panel": {**ROWS["spec-panel"], "strict_distinct": 1}},
            None,
            "true or false",
        ),
        ({"spec-panel": []}, None, "not an object"),
        ({"reflect-pre": ROWS["reflect-pre"]}, None, "unknown caller 'spec-panel'"),
    ],
)
def test_a_bad_file_is_refused_by_name(tmp_path, rows, schema, says):
    path = _file(tmp_path, rows, schema or callers.SCHEMA)
    with pytest.raises(ValueError, match=says) as err:
        callers.load_row("spec-panel", str(path), {})
    assert str(path) in str(err.value)


@pytest.mark.parametrize(
    "data,says",
    [
        (
            {"schema": callers.SCHEMA, "callers": ROWS, "extra": 1},
            "unknown top-level key 'extra'",
        ),
        ({"schema": callers.SCHEMA}, "missing top-level key 'callers'"),
        ({"schema": callers.SCHEMA, "callers": []}, "'callers' is not an object"),
    ],
)
def test_a_bad_top_level_is_refused_by_name(tmp_path, data, says):
    path = tmp_path / "top.json"
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError, match=says) as err:
        callers.load_row("spec-panel", str(path), {})
    assert str(path) in str(err.value)


@pytest.mark.parametrize("text", ["not json", None])
def test_an_unreadable_file_is_named(tmp_path, text):
    path = tmp_path / "broken.json"
    if text:
        path.write_text(text)
    with pytest.raises(ValueError, match="broken.json"):
        callers.load_row("spec-panel", str(path), {})


def _resolve(*args):
    return CliRunner().invoke(
        main, ["review", "panel", "resolve", "--run-id", "r1", *args]
    )


@pytest.fixture
def quiet(tmp_path, monkeypatch):
    """Nothing on this machine changes what resolve returns."""
    for name in ("T3Model01", "SUPERCLAUDE_REVIEW_ENV", "SUPERCLAUDE_REVIEW_PANEL"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.delenv("SUPERCLAUDE_REVIEW_TIERS", raising=False)
    monkeypatch.delenv(callers.ENV_VAR, raising=False)
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.chdir(tmp_path)


def _json(res):
    assert res.exit_code == 0, res.output
    return json.loads(res.stdout)


def test_without_caller_nothing_is_added_and_the_variable_is_ignored(
    quiet, tmp_path, monkeypatch
):
    plain = _resolve()
    monkeypatch.setenv(callers.ENV_VAR, str(tmp_path / "absent.json"))
    assert _resolve().stdout == plain.stdout
    assert not {"caller", "settings", "settings_sha256"} & set(_json(plain))
    assert _resolve("--no-strict-distinct").stdout == plain.stdout
    res = _resolve("--callers", "x.json")
    assert res.exit_code == 2 and "--callers needs --caller" in res.output


def test_a_flag_beats_the_row(quiet):
    row = _json(_resolve("--caller", "reflect-pre"))
    assert row["settings"] == {
        "template_id": "wonsol",
        "template_sha256": row["template_sha256"],
        "env": "anthropic-only",
        "strict_distinct": True,
    }
    flags = _json(
        _resolve(
            "--caller",
            "reflect-pre",
            "--env",
            "gateway",
            "--no-strict-distinct",
            "--template",
            "@classic",
        )
    )
    assert flags["settings"]["env"] == flags["environment"] == "gateway"
    assert flags["settings"]["strict_distinct"] is False
    assert flags["settings"]["template_id"] == "classic"
    assert flags["settings_sha256"] != row["settings_sha256"]
    on = _json(_resolve("--caller", "spec-panel", "--strict-distinct"))
    assert on["settings"]["strict_distinct"] is True


def test_the_hash_is_the_same_for_a_re_review(quiet):
    first = _json(_resolve("--caller", "spec-panel"))
    again = _json(_resolve("--caller", "spec-panel", "--kind", "re-review"))
    assert first["settings_sha256"] == again["settings_sha256"]


def test_a_named_file_is_printed_with_its_hash(quiet, tmp_path):
    path = _file(tmp_path)
    out = _json(_resolve("--caller", "spec-panel", "--callers", str(path)))
    assert out["callers_file"] == str(path)
    assert out["callers_file_sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
    assert "callers_file" not in _json(_resolve("--caller", "spec-panel"))


@pytest.mark.parametrize(
    "row,says",
    [
        ({"template": "@nowhere"}, "nowhere"),
        ({"env": "nowhere"}, "nowhere"),
        ({"strict_distinct": "no"}, "strict_distinct"),
        ({"cap": 1}, "cap"),
    ],
)
def test_resolve_names_what_it_refuses(quiet, tmp_path, row, says):
    path = _file(tmp_path, {"spec-panel": {**ROWS["spec-panel"], **row}})
    res = _resolve("--caller", "spec-panel", "--callers", str(path))
    assert res.exit_code == 1 and says in res.output


def test_resolve_names_an_unknown_caller(quiet):
    res = _resolve("--caller", "auggie")
    assert res.exit_code == 1 and "unknown caller 'auggie'" in res.output


REPORT = """Review.

## Findings block

```findings-v1
```
"""


def _merge(tmp_path, n, **resolution):
    """Merge round n of one loop with a resolution that holds the given extra keys."""
    (tmp_path / "doc.md").write_text("# doc\n\nThe limit is five requests.\n")
    (tmp_path / "report.md").write_text(REPORT)
    reviewers = [{"reviewer_id": "a", "model": "m"}]
    (tmp_path / "res.json").write_text(
        json.dumps({"reviewers": reviewers, **resolution})
    )
    args = ["review", "merge", "--ledger", str(tmp_path / "ledger.json")]
    args += ["--doc", str(tmp_path / "doc.md"), "--round", str(n)]
    args += ["--report", f"a={tmp_path / 'report.md'}"]
    args += ["--out", str(tmp_path / f"merged{n}.md")]
    if resolution.get("none") is None:
        args += ["--resolution", str(tmp_path / "res.json")]
    return CliRunner().invoke(main, args)


def _ledger(tmp_path):
    return json.loads((tmp_path / "ledger.json").read_text())


def test_a_later_round_keeps_the_first_rounds_settings(tmp_path):
    assert _merge(tmp_path, 1, settings_sha256="h1").exit_code == 0
    assert _ledger(tmp_path)["settings_sha256"] == "h1"
    assert _merge(tmp_path, 2, settings_sha256="h1").exit_code == 0
    assert _ledger(tmp_path)["settings_sha256"] == "h1"


@pytest.mark.parametrize(
    "later,says",
    [({"settings_sha256": "h2"}, "h2"), ({}, "none"), ({"none": 1}, "none")],
)
def test_another_or_no_settings_hash_is_refused(tmp_path, later, says):
    assert _merge(tmp_path, 1, settings_sha256="h1").exit_code == 0
    before = (tmp_path / "ledger.json").read_bytes()
    res = _merge(tmp_path, 2, **later)
    assert res.exit_code == 1 and "h1" in res.output and says in res.output
    assert (tmp_path / "ledger.json").read_bytes() == before
    assert not (tmp_path / "merged2.md").exists()


def test_a_ledger_without_the_hash_takes_a_resolution_with_one(tmp_path):
    assert _merge(tmp_path, 1).exit_code == 0
    assert _merge(tmp_path, 2, settings_sha256="h1").exit_code == 0
    assert "settings_sha256" not in _ledger(tmp_path)


def test_the_report_names_only_a_file_that_is_not_the_packaged_one(tmp_path):
    assert _merge(tmp_path, 1, settings_sha256="h1").exit_code == 0
    assert "settings file:" not in (tmp_path / "merged1.md").read_text()
    named = {"callers_file": "/x/c.json", "callers_file_sha256": "abc"}
    assert _merge(tmp_path, 2, settings_sha256="h1", **named).exit_code == 0
    lines = (tmp_path / "merged2.md").read_text().strip().split("\n")
    assert lines[lines.index("reviewers:") - 1] == "settings file: /x/c.json sha256 abc"
    assert lines[-1].startswith("verdict: ")


def test_the_published_switch_table_matches_the_packaged_file():
    page = Path(__file__).parents[2] / "docs/reference/review-panel-callers.md"
    section = page.read_text().split("## Settings per caller\n")[1].split("\n## ")[0]
    assert "No command reads it yet" in section
    table = [
        re.findall(r"`([^`]*)`", line)
        for line in section.splitlines()
        if line.startswith("| ")
    ]
    names, rows = table[0], table[1:]
    published = {
        name: {row[0]: json.loads(row[i]) for row in rows}
        for i, name in enumerate(names, start=1)
    }
    assert published == json.loads(callers.PACKAGED.read_text())["callers"]
