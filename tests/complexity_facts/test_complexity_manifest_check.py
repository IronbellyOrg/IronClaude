"""The manifest check must fail on a changed input, a bad decision record, a wrong excluded set, a group crossing the
split, an exposed or answered held case and exposed December work. Every id, record and figure here is invented."""

from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
from collections import Counter
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts/complexity_manifest_check.py"
spec = importlib.util.spec_from_file_location("complexity_manifest_check", SCRIPT)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

CODES = ("syn-excl-x", "syn-excl-y", "syn-excl-z")
NUMBERS = (987001, 987002, 987003)
GROUND = "invented-ground-qqq"


def entry(case_id: str, group: str, side: str, **marks: object) -> dict:
    return {
        "id": case_id,
        "group": group,
        "side": side,
        "exposed": False,
        "answered": False,
        "reserved": False,
        **marks,
    }


def manifest(root: Path) -> dict:
    (root / "packet.md").write_text("evidence")
    return {
        "files": {"packet.md": hashlib.sha256(b"evidence").hexdigest()},
        "cases": [
            entry("syn-case-a", "g1", "development", exposed=True, answered=True),
            entry("syn-case-b", "g2", "sealed"),
        ],
        "excluded": [
            entry(CODES[0], "g3", "sealed"),
            entry(CODES[1], "g4", "out-of-sample"),
            entry(CODES[2], "g5", "sealed"),
        ],
    }


def record(root: Path, codes: tuple = CODES) -> list[str]:
    cases = [
        {"code": code, "number": number, "ground": GROUND}
        for code, number in zip(codes, NUMBERS)
    ]
    path = root / "record.json"
    path.write_text(json.dumps({"cases": cases}))
    return ["--decision", str(path), hashlib.sha256(path.read_bytes()).hexdigest()]


def pinned(root: Path, option: str, name: str, data: object) -> list[str]:
    path = root / name
    path.write_text(json.dumps(data))
    return [option, str(path), hashlib.sha256(path.read_bytes()).hexdigest()]


def baseline(root: Path, listed: object) -> list[str]:
    return pinned(root, "--baseline", "accepted.json", listed)


def exposure(root: Path, *codes: str) -> list[str]:
    cases = [{"code": code} for code in codes]
    return pinned(root, "--exposure", "exposure.json", {"cases": cases})


def run(
    root: Path,
    listed: object,
    options: list[str] | None = None,
    old: object = None,
    extra: tuple = (),
) -> int:
    """Run the command; without "old" the list is compared with itself."""
    path = root / "manifest.json"
    path.write_text(json.dumps(listed))
    return check.main(
        [
            str(path),
            *(record(root) if options is None else options),
            *baseline(root, listed if old is None else old),
            *extra,
        ]
    )


def found(root: Path, listed: dict) -> list[str]:
    return check.problems(listed, root, set(CODES))


def assert_fails_with(root: Path, listed: dict, expected: str) -> None:
    lines = found(root, listed)
    assert any(expected in line for line in lines), lines


def test_a_clean_manifest_passes_the_same_way_on_every_rebuild(tmp_path, capsys):
    outputs = []
    for _ in range(3):
        assert run(tmp_path, manifest(tmp_path)) == 0
        outputs.append(capsys.readouterr().out)
    assert "OK" in outputs[0]
    assert "FLAG" not in outputs[0]
    assert len(set(outputs)) == 1


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        (lambda m: m["files"].update({"packet.md": "0" * 64}), "missing or changed"),
        (lambda m: m["files"].update({"gone.md": "0" * 64}), "missing or changed"),
        (lambda m: m["cases"][1].update(group="g1"), "cross the split"),
        (lambda m: m["cases"][1].update(exposed=True), "are exposed"),
        (lambda m: m["cases"][1].update(answered=True), "already answered"),
        (lambda m: m["cases"][1].update(exposed=None), "are exposed"),
        (lambda m: m["cases"][1].pop("answered"), "already answered"),
        (lambda m: m["cases"][1].update(id="syn-case-a"), "listed twice"),
        (lambda m: m["cases"][1].update(side="final"), "unknown side"),
        (lambda m: m["cases"][1].update(side="reserve"), "unknown side"),
        (lambda m: m["cases"][1].pop("group"), "lack a text id"),
        (lambda m: m["cases"].append("syn-case-c"), "lack a text id"),
        (lambda m: m.update(excluded=None), "malformed"),
        (lambda m: m.update(cases=[]), "no cases"),
    ],
)
def test_each_broken_manifest_fails(tmp_path, change, expected):
    broken = manifest(tmp_path)
    change(broken)
    assert_fails_with(tmp_path, broken, expected)


def test_a_broken_manifest_exits_with_failure(tmp_path, capsys):
    broken = manifest(tmp_path)
    broken["cases"][1]["exposed"] = True
    assert run(tmp_path, broken) == 1
    assert "FAIL" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        (lambda c: c.update(exposed=True), "are exposed"),
        (lambda c: c.update(group="g1"), "cross the split"),
        (lambda c: None, None),
    ],
)
def test_the_out_of_sample_side_is_held_like_the_sealed_side(
    tmp_path, change, expected
):
    m = manifest(tmp_path)
    m["cases"][1]["side"] = "out-of-sample"
    change(m["cases"][1])
    if expected is None:
        assert not found(tmp_path, m)
    else:
        assert_fails_with(tmp_path, m, expected)


def test_the_one_argument_call_fails(tmp_path, capsys):
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(manifest(tmp_path)))
    assert check.main([str(path)]) == 1
    assert "--decision <file> <sha256> is required" in capsys.readouterr().out


def test_a_parser_error_text_is_never_printed(tmp_path, capsys):
    path = tmp_path / "manifest.json"
    path.write_text('{"cases": ' + "9" * 5000 + "}")
    old = baseline(tmp_path, manifest(tmp_path))
    assert check.main([str(path), *record(tmp_path), *old]) == 1
    assert capsys.readouterr().out == "FAIL: the list is missing or unreadable\n"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ('{"cases": []}', "non-empty list"),
        ("{}", "non-empty list"),
        ("[]", "non-empty list"),
        ("not json", "non-empty list"),
        ('{"cases": {"code": "syn-excl-x"}}', "non-empty list"),
        ('{"cases": [{"number": 987001}]}', "non-empty list"),
        ('{"cases": [{"code": 7}]}', "non-empty list"),
        ('{"cases": [{"code": "syn-excl-x"}, {"code": "syn-excl-x"}]}', "repeats"),
    ],
)
def test_a_record_that_is_not_a_set_of_codes_fails(tmp_path, capsys, text, expected):
    path = tmp_path / "bad.json"
    path.write_text(text)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    options = ["--decision", str(path), digest]
    assert run(tmp_path, manifest(tmp_path), options) == 1
    assert expected in capsys.readouterr().out


@pytest.mark.parametrize(
    "tamper",
    [
        lambda p: p.unlink(),
        lambda p: p.write_bytes(p.read_bytes() + b" "),
        # A re-serialized copy of the right record has other bytes.
        lambda p: p.write_text(json.dumps(json.loads(p.read_text()), indent=2)),
        lambda p: (p.unlink(), p.mkdir()),
    ],
    ids=["missing", "one byte added", "re-serialized", "unreadable"],
)
def test_a_missing_or_changed_record_fails(tmp_path, capsys, tamper):
    options = record(tmp_path)
    tamper(Path(options[1]))
    assert run(tmp_path, manifest(tmp_path), options) == 1
    assert "FAIL: the decision record" in capsys.readouterr().out


def test_a_wrong_fingerprint_fails_even_when_the_record_declares_its_own(tmp_path):
    options = record(tmp_path)
    path = Path(options[1])
    data = json.loads(path.read_text())
    data["sha256"] = options[2]
    path.write_text(json.dumps(data))
    assert run(tmp_path, manifest(tmp_path), options) == 1


@pytest.mark.parametrize(
    "change",
    [
        lambda m: m["excluded"].pop(),
        lambda m: m["excluded"].append(entry("syn-excl-w", "g9", "sealed")),
        lambda m: m["excluded"].append(dict(m["excluded"][0])),
        lambda m: m["excluded"][0].update(id="syn-excl-w"),
        lambda m: m.pop("excluded"),
    ],
    ids=["missing", "extra", "duplicate", "mismatched", "no section"],
)
def test_the_excluded_ids_must_equal_the_record(tmp_path, change):
    broken = manifest(tmp_path)
    change(broken)
    assert run(tmp_path, broken) == 1


@pytest.mark.parametrize("side", check.SIDES)
def test_an_excluded_case_never_returns_to_cases(tmp_path, side):
    broken = manifest(tmp_path)
    moved = broken["excluded"].pop(0)
    moved["side"] = side
    broken["cases"].append(moved)
    assert_fails_with(tmp_path, broken, "an excluded case appears in cases")


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        (lambda e: e.update(side="development"), "excluded case is on development"),
        (lambda e: e.update(answered=True), "not marked unanswered"),
        (lambda e: e.pop("answered"), "not marked unanswered"),
    ],
)
def test_an_excluded_entry_stays_held_and_unanswered(tmp_path, change, expected):
    broken = manifest(tmp_path)
    change(broken["excluded"][0])
    assert_fails_with(tmp_path, broken, expected)


def test_an_exposed_excluded_entry_is_flagged_and_passes(tmp_path, capsys):
    listed = manifest(tmp_path)
    listed["excluded"][0]["exposed"] = True
    assert run(tmp_path, listed) == 0
    assert "FLAG: 1 excluded case(s) are exposed" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("excluded_marks", "relative", "expected"),
    [
        ({"exposed": True}, ("sealed", {}), "related to an exposed case"),
        ({"exposed": True}, ("development", {}), None),
        ({}, ("development", {}), "cross the split"),
        ({}, ("development", {"exposed": True}), None),
        ({}, ("sealed", {}), None),
    ],
)
def test_the_related_work_rule(tmp_path, excluded_marks, relative, expected):
    listed = manifest(tmp_path)
    listed["excluded"][0].update(excluded_marks)
    side, marks = relative
    listed["cases"].append(entry("syn-case-r", "g3", side, **marks))
    if expected is None:
        assert run(tmp_path, listed) == 0
    else:
        assert_fails_with(tmp_path, listed, expected)


@pytest.mark.parametrize("mark", ["exposed", "reserved"])
@pytest.mark.parametrize("where", ["cases", "excluded"])
@pytest.mark.parametrize("value", ["missing", None, "false", 0])
def test_a_mark_that_is_not_true_or_false_fails(tmp_path, mark, where, value):
    broken = manifest(tmp_path)
    target = broken[where][0]
    if value == "missing":
        del target[mark]
    else:
        target[mark] = value
    assert_fails_with(tmp_path, broken, f"no true or false {mark} mark")


def test_a_reserved_entry_on_development_fails(tmp_path):
    broken = manifest(tmp_path)
    broken["cases"].append(entry("syn-case-d", "g8", "development", reserved=True))
    assert_fails_with(tmp_path, broken, "reserved case(s) are on development")


def test_a_reserved_entry_with_no_exposure_passes(tmp_path):
    listed = manifest(tmp_path)
    listed["cases"][1]["reserved"] = True
    listed["excluded"][0]["reserved"] = True
    assert run(tmp_path, listed) == 0


STOP = "stop for the authority that reserved December"


def test_an_exposed_reserved_entry_left_held_fails(tmp_path):
    broken = manifest(tmp_path)
    broken["cases"][1].update(reserved=True, exposed=True)
    assert_fails_with(tmp_path, broken, STOP)


def test_a_reserved_entry_related_to_an_exposed_excluded_one_fails(tmp_path):
    broken = manifest(tmp_path)
    broken["excluded"][0]["exposed"] = True
    broken["cases"].append(entry("syn-case-r", "g3", "sealed", reserved=True))
    assert_fails_with(tmp_path, broken, STOP)


@pytest.mark.parametrize("side", ["sealed", "development"])
def test_exposed_excluded_december_work_with_counted_relatives_fails(tmp_path, side):
    broken = manifest(tmp_path)
    broken["excluded"][0].update(exposed=True, reserved=True)
    broken["cases"].append(entry("syn-case-r", "g3", side))
    assert_fails_with(tmp_path, broken, STOP)


def test_exposed_excluded_december_work_with_no_counted_relative_passes(tmp_path):
    listed = manifest(tmp_path)
    listed["excluded"][0].update(exposed=True, reserved=True)
    assert run(tmp_path, listed) == 0


@pytest.mark.parametrize(
    "change",
    [
        lambda m: None,
        lambda m: m["excluded"][0].update(exposed=True, reserved=True),
        lambda m: m["excluded"][0].update(side="development", answered=True),
        lambda m: m["excluded"].pop(),
        lambda m: m["excluded"].append(dict(m["excluded"][0])),
        lambda m: m["cases"].append(dict(m["excluded"][0])),
        lambda m: m["cases"][1].update(side=CODES[0], group=GROUND),
        lambda m: m["cases"][1].update(group="g3", exposed=None, reserved=None),
        lambda m: m["cases"][1].update(id=7),
    ],
)
def test_no_output_holds_an_id_a_number_or_a_ground(tmp_path, capsys, change):
    listed = manifest(tmp_path)
    change(listed)
    run(tmp_path, listed, old=manifest(tmp_path), extra=exposure(tmp_path, CODES[0]))
    out = capsys.readouterr().out
    secrets = [*CODES, *map(str, NUMBERS), GROUND, "syn-case"]
    assert not [s for s in secrets if s in out]


def assert_no_file_name_leaks(root: Path, capsys, name: str) -> None:
    listed = manifest(root)
    listed["files"][name] = "0" * 64
    assert run(root, listed) == 1
    captured = capsys.readouterr()
    assert "1 input file(s) missing or changed" in captured.out
    assert "syn-case" not in captured.out + captured.err


def test_an_over_long_file_name_fails_without_printing_it(tmp_path, capsys):
    assert_no_file_name_leaks(tmp_path, capsys, "syn-case-" + "x" * 300)


def test_an_unreadable_listed_file_fails_without_printing_it(
    tmp_path, capsys, monkeypatch
):
    (tmp_path / "syn-case-a.md").write_text("evidence")
    read_bytes = Path.read_bytes

    def refuse(path: Path) -> bytes:
        if path.name == "syn-case-a.md":
            raise PermissionError(13, "Permission denied", str(path))
        return read_bytes(path)

    monkeypatch.setattr(Path, "read_bytes", refuse)
    assert_no_file_name_leaks(tmp_path, capsys, "syn-case-a.md")


@pytest.mark.parametrize("text", ["not json", "[]", None])
def test_an_unreadable_list_fails_without_a_traceback(tmp_path, capsys, text):
    path = tmp_path / "manifest.json"
    if text is not None:
        path.write_text(text)
    old = baseline(tmp_path, manifest(tmp_path))
    assert check.main([str(path), *record(tmp_path), *old]) == 1
    assert "FAIL: the list is missing or unreadable" in capsys.readouterr().out


# The comparison with the last accepted list.


def two_held(root: Path) -> dict:
    """An accepted list with a two-case held work group, g2."""
    listed = manifest(root)
    listed["cases"].append(entry("syn-case-c", "g2", "sealed"))
    return listed


def after_exposure(root: Path) -> dict:
    """The rebuild after "syn-case-b" is found exposed: its whole group goes to development."""
    listed = two_held(root)
    listed["cases"][1].update(side="development", exposed=True)
    listed["cases"][2].update(side="development")
    return listed


def assert_rejected(root: Path, capsys, listed, old, expected: str, extra=()) -> None:
    assert run(root, listed, old=old, extra=extra) == 1
    out = capsys.readouterr().out
    assert expected in out, out
    assert "syn-" not in out


def test_the_one_move_a_verified_exposure_permits_passes(tmp_path):
    named = exposure(tmp_path, "syn-case-b")
    assert (
        run(tmp_path, after_exposure(tmp_path), old=two_held(tmp_path), extra=named)
        == 0
    )


def test_a_run_without_an_accepted_list_fails(tmp_path, capsys):
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(manifest(tmp_path)))
    assert check.main([str(path), *record(tmp_path)]) == 1
    assert "--baseline <file> <sha256> is required" in capsys.readouterr().out


def test_a_wrong_or_missing_accepted_fingerprint_fails(tmp_path, capsys):
    listed = manifest(tmp_path)
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(listed))
    option, old, digest = baseline(tmp_path, listed)
    for wrong in ("0" * 64, ""):
        assert check.main([str(path), *record(tmp_path), option, old, wrong]) == 1
        assert "last accepted list does not match" in capsys.readouterr().out
    with pytest.raises(SystemExit) as stop:
        check.main([str(path), *record(tmp_path), option, old])
    assert stop.value.code == 2
    Path(old).unlink()
    assert check.main([str(path), *record(tmp_path), option, old, digest]) == 1
    assert "last accepted list is missing" in capsys.readouterr().out


@pytest.mark.parametrize(
    "change",
    [
        lambda m: m.pop("cases"),
        lambda m: m.pop("files"),
        lambda m: m.update(excluded={}),
        lambda m: m.update(eligibility_frozen="true"),
        lambda m: m["cases"].append(dict(m["cases"][0])),
        lambda m: m["cases"][1].update(reserved="false"),
        lambda m: m["cases"][1].update(exposed=None),
        lambda m: m["cases"][1].pop("group"),
    ],
)
def test_a_malformed_accepted_list_fails(tmp_path, capsys, change):
    old = manifest(tmp_path)
    change(old)
    assert_rejected(
        tmp_path, capsys, manifest(tmp_path), old, "last accepted list is malformed"
    )


def test_a_list_must_match_its_published_fingerprint(tmp_path, capsys):
    listed = manifest(tmp_path)
    digest = hashlib.sha256(json.dumps(listed).encode()).hexdigest()
    assert run(tmp_path, listed, extra=("--manifest-sha256", digest)) == 0
    for wrong in ("0" * 64, ""):
        assert run(tmp_path, listed, extra=("--manifest-sha256", wrong)) == 1
        assert "the list does not match" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        (lambda m: m["cases"][1].update(group="g7"), "are regrouped"),
        (lambda m: m["cases"].pop(2), "are missing"),
        (
            lambda m: m["cases"].append(entry("syn-case-n", "g7", "sealed")),
            "not in the last accepted list",
        ),
        (
            lambda m: m["cases"].append(
                entry("syn-case-n", "g7", "sealed", reserved=True)
            ),
            "not in the last accepted list",
        ),
        (
            lambda m: m["cases"].extend(
                entry(f"syn-case-n{i}", "g7", "sealed", reserved=True) for i in range(3)
            ),
            "3 entry(ies) are not in the last accepted list",
        ),
        (lambda m: m["cases"][2].update(id="syn-case-n"), "are missing"),
        (lambda m: m["cases"][0].update(side="sealed"), "changed side"),
        (lambda m: m["cases"][1].update(side="out-of-sample"), "changed side"),
        (lambda m: m["cases"][1].update(side="development"), "changed side"),
    ],
)
@pytest.mark.parametrize("frozen", [False, True])
def test_no_other_change_passes_before_or_after_the_freeze(
    tmp_path, capsys, change, expected, frozen
):
    old, listed = with_history(two_held(tmp_path)), with_history(two_held(tmp_path))
    old["eligibility_frozen"] = listed["eligibility_frozen"] = frozen
    change(listed)
    assert_rejected(tmp_path, capsys, listed, old, expected)


def test_a_move_without_an_exposure_record_fails(tmp_path, capsys):
    assert_rejected(
        tmp_path,
        capsys,
        after_exposure(tmp_path),
        two_held(tmp_path),
        "changed side",
    )


def test_a_move_with_a_wrong_record_fingerprint_fails(tmp_path, capsys):
    named = exposure(tmp_path, "syn-case-b")
    assert_rejected(
        tmp_path,
        capsys,
        after_exposure(tmp_path),
        two_held(tmp_path),
        "exposure record does not match",
        extra=(named[0], named[1], "0" * 64),
    )


@pytest.mark.parametrize(
    ("codes", "expected"),
    [
        (("syn-case-a",), "changed side"),
        (("syn-case-b", "syn-unlisted"), "are not in the list"),
        (("syn-case-b", "syn-case-c"), "are not marked exposed"),
    ],
)
def test_an_exposure_record_must_name_listed_exposed_cases_of_the_group(
    tmp_path, capsys, codes, expected
):
    assert_rejected(
        tmp_path,
        capsys,
        after_exposure(tmp_path),
        two_held(tmp_path),
        expected,
        extra=exposure(tmp_path, *codes),
    )


@pytest.mark.parametrize("value", ["missing", None, "true"])
def test_a_move_needs_a_true_or_false_mark(tmp_path, capsys, value):
    listed = after_exposure(tmp_path)
    if value == "missing":
        del listed["cases"][2]["exposed"]
    else:
        listed["cases"][2]["exposed"] = value
    named = exposure(tmp_path, "syn-case-b")
    assert_rejected(
        tmp_path,
        capsys,
        listed,
        two_held(tmp_path),
        "no true or false exposed mark",
        extra=named,
    )


def test_no_move_passes_after_the_freeze(tmp_path, capsys):
    old = with_history(two_held(tmp_path))
    listed = with_history(after_exposure(tmp_path))
    old["eligibility_frozen"] = listed["eligibility_frozen"] = True
    named = exposure(tmp_path, "syn-case-b")
    assert_rejected(tmp_path, capsys, listed, old, "changed side", extra=named)


@pytest.mark.parametrize("still_marked", [True, False])
def test_a_reserved_entry_never_moves(tmp_path, capsys, still_marked):
    old, listed = two_held(tmp_path), after_exposure(tmp_path)
    old["cases"][2]["reserved"] = True
    listed["cases"][2]["reserved"] = still_marked
    named = exposure(tmp_path, "syn-case-b")
    expected = "are on development" if still_marked else "lost a true reserved mark"
    assert_rejected(tmp_path, capsys, listed, old, expected, extra=named)
    assert_rejected(tmp_path, capsys, listed, old, "changed side", extra=named)


def test_an_excluded_entry_never_moves(tmp_path, capsys):
    listed = manifest(tmp_path)
    listed["excluded"][0].update(side="development", exposed=True)
    named = exposure(tmp_path, CODES[0])
    assert_rejected(
        tmp_path,
        capsys,
        listed,
        manifest(tmp_path),
        "changed side",
        extra=named,
    )


@pytest.mark.parametrize("mark", ["exposed", "reserved"])
@pytest.mark.parametrize("value", [False, None, "false", "missing"])
def test_a_true_mark_never_turns_false(tmp_path, capsys, mark, value):
    old, listed = manifest(tmp_path), manifest(tmp_path)
    old["excluded"][0][mark] = True
    if value == "missing":
        del listed["excluded"][0][mark]
    else:
        listed["excluded"][0][mark] = value
    assert_rejected(tmp_path, capsys, listed, old, f"lost a true {mark} mark")


@pytest.mark.parametrize("value", ["true", "false", None, 1])
def test_the_freeze_field_must_be_true_or_false(tmp_path, capsys, value):
    listed = manifest(tmp_path)
    listed["eligibility_frozen"] = value
    assert_rejected(
        tmp_path,
        capsys,
        listed,
        manifest(tmp_path),
        "eligibility_frozen is not true or false",
    )


def old_format(root: Path) -> dict:
    """A list from before the exclusions: no "excluded" section and no "reserved" marks."""
    listed = manifest(root)
    listed["cases"] += listed.pop("excluded")
    for e in listed["cases"]:
        del e["reserved"]
    return listed


def test_the_first_exclusion_build_is_not_a_move(tmp_path):
    assert run(tmp_path, manifest(tmp_path), old=old_format(tmp_path)) == 0


def test_a_recorded_case_on_development_in_the_accepted_list_fails(tmp_path, capsys):
    old = old_format(tmp_path)
    old["cases"][2]["side"] = "development"
    assert_rejected(tmp_path, capsys, manifest(tmp_path), old, "changed side")


def test_a_recorded_case_absent_from_the_accepted_list_fails(tmp_path, capsys):
    old = old_format(tmp_path)
    del old["cases"][2]
    assert_rejected(
        tmp_path,
        capsys,
        manifest(tmp_path),
        old,
        "not in the last accepted list",
    )


def test_an_exposed_reserved_entry_that_is_dropped_fails(tmp_path, capsys):
    old = old_format(tmp_path)
    old["cases"].append(
        entry("syn-case-r", "g7", "sealed", exposed=True, reserved=True)
    )
    assert_rejected(tmp_path, capsys, manifest(tmp_path), old, "are missing")


@pytest.mark.parametrize("section", ["cases", "excluded"])
def test_no_sibling_of_reserved_exposed_work_moves_to_development(
    tmp_path, capsys, section
):
    old = two_held(tmp_path)
    for e in old["cases"]:
        del e["reserved"]
    listed = after_exposure(tmp_path)
    holder = entry(CODES[0], "g2", "sealed", reserved=True)
    if section == "cases":
        holder["id"] = "syn-case-r"
        old["cases"].append(dict(holder))
        listed["cases"].append(holder)
    else:
        old["excluded"][0] = dict(holder)
        listed["excluded"][0] = holder
    assert_rejected(
        tmp_path,
        capsys,
        listed,
        old,
        "stop for the authority that reserved December",
        extra=exposure(tmp_path, "syn-case-b"),
    )


def history() -> dict:
    """Complete, invented filing and claim records."""
    shared = {
        "evidence": "syn-evidence-note",
        "scope_class": "same",
        "eligible": True,
        "reason": None,
        "checker": "syn-checker",
    }
    return {
        "filing": {
            **shared,
            "instant": "2000-01-01T00:00:00Z",
            "source_class": "never edited",
        },
        "claim": {**shared, "instant": "2000-01-02T00:00:00Z", "time_proven": True},
    }


def with_history(listed: dict) -> dict:
    for e in [*listed["cases"], *listed["excluded"]]:
        e.update(history(), files=["packet.md"])
    return listed


def test_a_frozen_list_with_a_counted_reserved_entry_fails(tmp_path, capsys):
    listed = with_history(manifest(tmp_path))
    listed["cases"][1]["reserved"] = True
    old = json.loads(json.dumps(listed))
    listed["eligibility_frozen"] = True
    assert_rejected(
        tmp_path, capsys, listed, old, "the December route is not yet defined"
    )


def frozen(root: Path) -> dict:
    """A frozen list; the excluded case CODES[0] has one development relative."""
    listed = two_held(root)
    listed["cases"].append(entry("syn-case-d", "g3", "development"))
    listed["excluded"][0]["exposed"] = True
    listed["eligibility_frozen"] = True
    return with_history(listed)


def test_an_untouched_frozen_list_passes(tmp_path):
    assert run(tmp_path, frozen(tmp_path)) == 0


def add_evidence(listed: dict, root: Path) -> None:
    (root / "more.md").write_text("later")
    listed["files"]["more.md"] = hashlib.sha256(b"later").hexdigest()


def change_evidence(listed: dict, root: Path) -> None:
    (root / "packet.md").write_text("changed")
    listed["files"]["packet.md"] = hashlib.sha256(b"changed").hexdigest()


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        (lambda m, r: m["cases"][0].update(answered=False), "changed after"),
        (lambda m, r: m["cases"][0].update(note="added"), "changed after"),
        (lambda m, r: m["cases"][1].update(answered=0), "changed after"),
        (lambda m, r: m["excluded"][1].update(exposed=True), "changed after"),
        (add_evidence, "evidence files differ"),
        (change_evidence, "evidence files differ"),
        (lambda m, r: m.update(eligibility_frozen=False), "is unset"),
        (lambda m, r: m.pop("eligibility_frozen"), "is unset"),
    ],
)
def test_nothing_changes_after_the_freeze(tmp_path, capsys, change, expected):
    old, listed = frozen(tmp_path), frozen(tmp_path)
    change(listed, tmp_path)
    assert_rejected(tmp_path, capsys, listed, old, expected)


STOPPED = "no lock, freeze, packet release or read may use the last accepted list"


@pytest.mark.parametrize(
    ("reserved", "held_relative", "named", "passes"),
    [
        # A counted held case, or a relative of one.
        (None, False, "syn-case-b", False),
        (None, True, CODES[0], False),
        # An excluded reserved case with a counted relative.
        (0, False, CODES[0], False),
        (0, False, "syn-case-d", False),
        # Development relatives only and nothing reserved.
        (None, False, CODES[0], True),
        (None, False, "syn-case-d", True),
        # Excluded cases with no counted relative.
        (None, False, CODES[1], True),
        (1, False, CODES[1], True),
    ],
)
def test_an_exposure_after_the_freeze(
    tmp_path, capsys, reserved, held_relative, named, passes
):
    listed = frozen(tmp_path)
    if reserved is not None:
        listed["excluded"][reserved]["reserved"] = True
    if held_relative:
        # CODES[0] is unmarked, with a held counted relative instead of the development one.
        listed["excluded"][0]["exposed"] = False
        listed["cases"][-1] = entry(
            "syn-case-h", "g3", "sealed", files=["packet.md"], **history()
        )
    code = run(tmp_path, listed, extra=exposure(tmp_path, named))
    out = capsys.readouterr().out
    assert (code == 0) is passes, out
    assert (STOPPED in out) is not passes
    if passes:
        flagged = 2 if named == CODES[1] else 1
        assert f"FLAG: {flagged} excluded case(s) are exposed" in out


def test_counts_before_and_after_differ_by_exactly_the_record(tmp_path, capsys):
    listed = manifest(tmp_path)
    listed["cases"][1]["filing"] = {"eligible": True}
    listed["excluded"][0]["filing"] = {"eligible": False}
    listed["excluded"][0]["claim"] = {"eligible": True}
    listed["excluded"][1]["claim"] = {"eligible": "yes"}
    assert run(tmp_path, listed) == 0
    out = capsys.readouterr().out
    assert "INTERNAL ONLY, never publish. List entries, not final-set sizes." in out
    assert "syn-" not in out
    counts = {}
    for line in out.splitlines():
        label, _, value = line.partition(": ")
        if value.startswith("{"):
            counts[label] = Counter(ast.literal_eval(value))
    before = "before (cases and excluded) by "
    after = "after (cases) by "
    assert counts[before + "side"] - counts[after + "side"] == Counter(
        {"sealed": 2, "out-of-sample": 1}
    )
    assert counts[before + "filing"] - counts[after + "filing"] == Counter(
        {"sealed ineligible": 1, "sealed unstated": 1, "out-of-sample unstated": 1}
    )
    assert counts[before + "claim"] - counts[after + "claim"] == Counter(
        {"sealed eligible": 1, "sealed unstated": 1, "out-of-sample unstated": 1}
    )


# The lock mode and the history records.

LOCK = ("--lock",)


def locked(root: Path) -> dict:
    return with_history(manifest(root))


def printed_counts(out: str) -> dict[str, dict]:
    counts = {}
    for line in out.splitlines():
        label, _, value = line.partition(": ")
        if value.startswith("{"):
            counts[label] = ast.literal_eval(value)
    return counts


def test_a_complete_list_passes_the_lock_and_prints_each_stage(tmp_path, capsys):
    assert run(tmp_path, locked(tmp_path), extra=LOCK) == 0
    counts = printed_counts(capsys.readouterr().out)
    for stage in check.STAGES:
        assert counts[f"after (cases) {stage} by scope class"] == {"same": 2}
        assert counts[f"before (cases and excluded) {stage} by scope class"] == {
            "same": 5
        }
        assert counts[f"after (cases) {stage} by ineligibility reason"] == {}


def test_without_the_lock_an_unfrozen_list_needs_no_history(tmp_path, capsys):
    assert run(tmp_path, manifest(tmp_path)) == 0
    assert "by scope class" not in capsys.readouterr().out
    assert run(tmp_path, manifest(tmp_path), extra=LOCK) == 1


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        (lambda c: c.pop("files"), "lack an evidence file"),
        (lambda c: c.update(files=[]), "lack an evidence file"),
        (lambda c: c.update(files="packet.md"), "lack an evidence file"),
        (lambda c: c.update(files=["syn-unlisted.md"]), "lack an evidence file"),
        (lambda c: c.update(files=["packet.md", 7]), "lack an evidence file"),
        (lambda c: c.pop("filing"), "have no filing record"),
        (lambda c: c.pop("claim"), "have no claim record"),
        (lambda c: c.update(claim=[]), "have no claim record"),
    ],
)
def test_the_lock_needs_evidence_and_both_records(tmp_path, capsys, change, expected):
    listed = locked(tmp_path)
    change(listed["cases"][1])
    assert_rejected(tmp_path, capsys, listed, listed, expected, extra=LOCK)


def test_a_listed_evidence_file_that_is_missing_fails_the_lock(tmp_path, capsys):
    listed = locked(tmp_path)
    listed["files"]["scope.md"] = "0" * 64
    listed["cases"][1]["files"] = ["scope.md"]
    assert_rejected(tmp_path, capsys, listed, listed, "missing or changed", extra=LOCK)


@pytest.mark.parametrize("stage", ["filing", "claim"])
def test_an_excluded_entry_needs_both_records(tmp_path, capsys, stage):
    listed = locked(tmp_path)
    del listed["excluded"][0][stage]
    assert_rejected(
        tmp_path, capsys, listed, listed, f"have no {stage} record", extra=LOCK
    )


FIELDS = {
    "filing": (
        "instant",
        "evidence",
        "scope_class",
        "source_class",
        "eligible",
        "reason",
        "checker",
    ),
    "claim": (
        "instant",
        "evidence",
        "scope_class",
        "time_proven",
        "eligible",
        "reason",
        "checker",
    ),
}


@pytest.mark.parametrize("how", ["deleted", "mistyped"])
@pytest.mark.parametrize(
    ("stage", "field"), [(s, f) for s, fields in FIELDS.items() for f in fields]
)
def test_every_field_of_a_record_is_needed(tmp_path, capsys, stage, field, how):
    listed = locked(tmp_path)
    block = listed["cases"][1][stage]
    if how == "deleted":
        del block[field]
    else:
        block[field] = 7
    expected = f"{stage} record(s) have a missing or wrong {field}"
    assert_rejected(tmp_path, capsys, listed, listed, expected, extra=LOCK)


@pytest.mark.parametrize(
    ("stage", "marks", "field"),
    [
        ("filing", {"evidence": " "}, "evidence"),
        ("claim", {"checker": ""}, "checker"),
        ("filing", {"instant": None}, "instant"),
        ("claim", {"instant": None}, "instant"),
        ("claim", {"instant": ""}, "instant"),
        ("filing", {"reason": "no-work"}, "reason"),
        ("filing", {"eligible": False}, "reason"),
        ("filing", {"eligible": False, "reason": "never-claimed"}, "reason"),
        ("claim", {"eligible": False, "reason": "syn-other"}, "reason"),
        ("filing", {"scope_class": "syn-other"}, "scope_class"),
        ("filing", {"source_class": "syn-other"}, "source_class"),
        ("claim", {"time_proven": "false"}, "time_proven"),
        ("filing", {"scope_class": "reduced"}, "gap_reason"),
        ("claim", {"scope_class": "unfinished", "gap_reason": ""}, "gap_reason"),
        ("filing", {"source_class": "unproven"}, "gap_reason"),
        ("claim", {"time_proven": False}, "gap_reason"),
        ("claim", {"gap_reason": 7}, "gap_reason"),
    ],
)
def test_a_wrong_record_fails_without_echoing_it(tmp_path, capsys, stage, marks, field):
    listed = locked(tmp_path)
    listed["cases"][1][stage].update(marks)
    expected = f"{stage} record(s) have a missing or wrong {field}"
    assert_rejected(tmp_path, capsys, listed, listed, expected, extra=LOCK)


@pytest.mark.parametrize(
    ("stage", "reason"),
    [(s, r) for s, reasons in check.REASONS.items() for r in reasons],
)
def test_each_allowed_reason_passes_and_is_counted(tmp_path, capsys, stage, reason):
    listed = locked(tmp_path)
    listed["cases"][1][stage].update(eligible=False, reason=reason)
    if reason == "never-claimed":
        listed["cases"][1][stage].update(
            instant=None, time_proven=False, gap_reason="syn-private-gap"
        )
    assert run(tmp_path, listed, extra=LOCK) == 0
    counts = printed_counts(capsys.readouterr().out)
    assert counts[f"after (cases) {stage} by ineligibility reason"] == {reason: 1}


@pytest.mark.parametrize("scope", check.SCOPE_CLASSES[1:])
def test_a_scope_gap_with_its_reason_passes_and_no_reason_text_is_printed(
    tmp_path, capsys, scope
):
    listed = locked(tmp_path)
    listed["cases"][1]["filing"].update(scope_class=scope, gap_reason="syn-private-gap")
    assert run(tmp_path, listed, extra=LOCK) == 0
    out = capsys.readouterr().out
    assert "syn-" not in out
    assert printed_counts(out)["after (cases) filing by scope class"] == {
        "same": 1,
        scope: 1,
    }


def test_an_unproven_claim_time_stays_eligible_and_counted(tmp_path, capsys):
    listed = locked(tmp_path)
    listed["cases"][1]["claim"].update(
        instant=None, time_proven=False, gap_reason="syn-private-gap"
    )
    listed["cases"][1]["filing"].update(
        instant=None, source_class="unproven", gap_reason="syn-private-gap"
    )
    assert run(tmp_path, listed, extra=LOCK) == 0
    out = capsys.readouterr().out
    assert "syn-" not in out
    assert printed_counts(out)["after (cases) by claim"] == {
        "development eligible": 1,
        "sealed eligible": 1,
    }


def test_filing_eligibility_does_not_change_claim_counts(tmp_path, capsys):
    claims = []
    for eligible, reason in ((True, None), (False, "no-work")):
        listed = locked(tmp_path)
        listed["cases"][1]["filing"].update(eligible=eligible, reason=reason)
        assert run(tmp_path, listed, extra=LOCK) == 0
        counts = printed_counts(capsys.readouterr().out)
        claims.append({k: v for k, v in counts.items() if "claim" in k})
    assert claims[0] == claims[1]
    assert len(claims[0]) == 6


@pytest.mark.parametrize("extra", [(), LOCK])
def test_a_frozen_list_needs_complete_records(tmp_path, capsys, extra):
    listed = frozen(tmp_path)
    assert run(tmp_path, listed, extra=extra) == 0
    capsys.readouterr()
    del listed["cases"][1]["claim"]
    assert_rejected(
        tmp_path, capsys, listed, listed, "have no claim record", extra=extra
    )


@pytest.mark.parametrize(
    "change",
    [
        lambda c: c["filing"].update(eligible=False, reason="no-work"),
        lambda c: c["claim"].update(eligible=False, reason="never-claimed"),
        lambda c: c["filing"].update(instant="1999-01-01T00:00:00Z"),
        lambda c: c["claim"].update(evidence="syn-other-evidence"),
        lambda c: c["claim"].update(checker="syn-other-checker"),
        lambda c: c["filing"].update(gap_reason="syn-private-gap"),
    ],
)
def test_history_does_not_change_after_the_freeze(tmp_path, capsys, change):
    old, listed = frozen(tmp_path), frozen(tmp_path)
    change(listed["cases"][1])
    assert_rejected(tmp_path, capsys, listed, old, "changed after the eligibility")


CHANGED = "the build that sets the eligibility freeze changes something else"


def freezing(root: Path) -> tuple[dict, dict]:
    old = locked(root)
    listed = json.loads(json.dumps(old))
    listed["eligibility_frozen"] = True
    return old, listed


@pytest.mark.parametrize("extra", [(), LOCK])
def test_the_build_that_only_sets_the_freeze_passes(tmp_path, extra):
    old, listed = freezing(tmp_path)
    listed["cases"].reverse()
    assert run(tmp_path, listed, old=old, extra=extra) == 0


def test_a_freeze_on_incomplete_history_fails(tmp_path, capsys):
    old, listed = freezing(tmp_path)
    del old["excluded"][0]["filing"]
    del listed["excluded"][0]["filing"]
    assert_rejected(tmp_path, capsys, listed, old, "have no filing record")


@pytest.mark.parametrize(
    "change",
    [
        lambda m: m["cases"][0].update(answered=False),
        lambda m: m["cases"][1]["filing"].update(checker="syn-other-checker"),
        lambda m: m["cases"][1].update(note="added"),
        lambda m: m.update(note="added"),
        lambda m: m["files"].update({"more.md": "0" * 64}),
    ],
)
def test_the_freeze_setting_build_changes_nothing_else(tmp_path, capsys, change):
    old, listed = freezing(tmp_path)
    change(listed)
    assert_rejected(tmp_path, capsys, listed, old, CHANGED)


UNPROVEN_CLAIM = {
    "instant": None,
    "time_proven": False,
    "scope_class": "unproven",
    "gap_reason": "syn-private-gap",
}


@pytest.mark.parametrize(
    "marks",
    [
        {"time_proven": True, "instant": "2000-01-02T00:00:00Z"},
        {"time_proven": False, "instant": "2000-01-02T00:00:00Z"},
        {"time_proven": True, "instant": None},
    ],
    ids=["proven time", "recorded time", "proven without a time"],
)
def test_never_claimed_cannot_hold_a_claim_time(tmp_path, capsys, marks):
    old = locked(tmp_path)
    listed = locked(tmp_path)
    listed["cases"][1]["claim"].update(
        {**UNPROVEN_CLAIM, **marks}, eligible=False, reason="never-claimed"
    )
    expected = "claim record(s) have a missing or wrong reason"
    assert_rejected(tmp_path, capsys, listed, old, expected, extra=LOCK)


@pytest.mark.parametrize("reason", ["failed-condition", "no-work"])
def test_ineligibility_that_does_not_rest_on_the_claim_time_passes(
    tmp_path, capsys, reason
):
    listed = locked(tmp_path)
    listed["cases"][1]["claim"].update(UNPROVEN_CLAIM, eligible=False, reason=reason)
    assert run(tmp_path, listed, extra=LOCK) == 0
    counts = printed_counts(capsys.readouterr().out)
    assert counts["after (cases) claim by ineligibility reason"] == {reason: 1}


def test_an_unknown_claim_time_alone_cannot_make_a_case_ineligible(tmp_path, capsys):
    listed = locked(tmp_path)
    listed["cases"][1]["claim"].update(UNPROVEN_CLAIM, eligible=False)
    expected = "claim record(s) have a missing or wrong reason"
    assert_rejected(tmp_path, capsys, listed, listed, expected, extra=LOCK)
