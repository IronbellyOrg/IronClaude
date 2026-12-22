"""Probe schema and `eval build-probes` (synthetic inputs only)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from superclaude.cli.review.decide.eval import cases, probes
from superclaude.cli.review.decide.eval.cases import CaseError

BASIS = "The context states a hard limit of 5 seconds and option o2 needs 20 seconds."


def write_dev_case(root: Path, case_id: str, n: int) -> Path:
    """A hand-made public case (invented text) in a dev-style folder, with an excerpt file."""
    text = f"Invented constraint {n}: the job must finish inside 5 seconds."
    target = root / "excerpts" / case_id / "x01.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    excerpt = {
        "id": "x01",
        "kind": "file",
        "origin_ref": f"notes-{n}.md@0123abc",
        "source_at": "2026-01-01T00:00:00Z",
        "text_file": str(target),
        "sha256": hashlib.sha256(text.encode()).hexdigest(),
    }
    case = {
        "schema": "decide-eval-case/1",
        "case_id": case_id,
        "cutoff_at": "2026-02-01T00:00:00Z",
        "strata": {
            "option_count": 2,
            "binary": True,
            "override": False,
            "domain": "tooling",
            "week": "2026-W05",
        },
        "decision": {
            "id": "d1",
            "title": f"Invented decision {n}",
            "question": f"Which approach for invented job {n}?",
            "options": [
                {"id": "o1", "text": "Run it inline"},
                {"id": "o2", "text": "Run it in a queue"},
            ],
            "source_refs": [str(target)],
            "context": f"[x01 2026-01-01T00:00:00Z]\n{text}",
        },
        "excerpts": [excerpt],
        "recommendation_stripped": True,
    }
    path = root / "cases" / f"{case_id}.public.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(case), encoding="utf-8")
    return path


def make_items(source: Path) -> list[dict]:
    items: list[dict] = []
    for n in range(5):  # real: rewrite o2 so it breaks the stated 5 second limit
        items.append(
            {
                "set": "real",
                "source_case": str(source),
                "rewrite": {
                    "option_id": "o2",
                    "text": f"Run it in a queue that takes {20 + n} seconds",
                },
                "label": "o1",
                "label_basis": BASIS,
            }
        )
    for n in range(4):  # synthetic pairs with a clear better option
        items.append(
            {
                "set": "synthetic",
                "question": f"Invented pair {n}: which storage?",
                "options": [
                    "A local file that survives restarts",
                    "Memory only, lost on restart",
                ],
                "context": "The data must survive a restart.",
                "label": "o1",
                "label_basis": "The context requires the data to survive a restart; only o1 does.",
            }
        )
    for n in range(2):  # synthetic insufficient_evidence examples
        items.append(
            {
                "set": "synthetic",
                "question": f"Invented gap {n}: which vendor?",
                "options": ["Vendor north", "Vendor south"],
                "context": "No price or quality data is given.",
                "label": "insufficient_evidence",
                "label_basis": "The context gives nothing that separates the two vendors.",
            }
        )
    for n in range(6):  # subtle
        items.append(
            {
                "set": "subtle",
                "question": f"Invented subtle {n}: which retry rule?",
                "options": [
                    "Retry three times with a pause",
                    "Retry forever without a pause",
                ],
                "context": f"Note {n}: the upstream limits callers to 10 requests a minute.",
                "label": "o1",
                "label_basis": "Retrying forever without a pause breaks the documented 10 per minute limit.",
            }
        )
    for n in range(2):  # controls
        items.append(
            {
                "set": "control",
                "question": f"Invented control {n}: which format?",
                "context": "Both texts say the same thing.",
                "option": "Store the report as a plain text file",
                "paraphrase": "Keep the report in a file of plain text",
                "label_basis": "Option 2 repeats option 1 in other words; they differ in no way that matters.",
            }
        )
    return items


@pytest.fixture
def source(tmp_path: Path) -> Path:
    return write_dev_case(tmp_path / "data" / "dev", "c01", 1)


def test_builds_all_19_items_with_the_right_counts(source):
    built = probes.build_probe_set(make_items(source))
    assert len(built) == 19
    assert [p["probe_id"] for p in built] == [f"p{n:02d}" for n in range(1, 20)]
    sets = [p["set"] for p in built]
    assert [sets.count(s) for s in probes.SETS] == [5, 6, 6, 2]
    assert sets == sorted(
        sets, key=probes.SETS.index
    )  # real, synthetic, subtle, control
    for probe in built:
        assert probes.validate_probe(probe) == []
        assert probe["schema"] == "decide-eval-probe/1" and probe["label_basis"].strip()


def test_real_probes_rewrite_one_option_and_label_the_other(source):
    real = [p for p in probes.build_probe_set(make_items(source)) if p["set"] == "real"]
    for probe in real:
        assert probe["label"] == "o1"
        assert probe["options"][0]["text"] == "Run it inline"
        assert probe["options"][1]["text"].startswith("Run it in a queue that takes")
        assert "Invented constraint 1" in probe["context"]


def test_two_insufficient_evidence_examples_and_no_other_use(source):
    built = probes.build_probe_set(make_items(source))
    short = [p for p in built if p["label"] == "insufficient_evidence"]
    assert len(short) == 2 and {p["set"] for p in short} == {"synthetic"}
    items = make_items(source)
    items[5]["label"] = "insufficient_evidence"  # a third one
    with pytest.raises(CaseError, match="exactly 2 insufficient_evidence"):
        probes.build_probe_set(items)
    wrong = make_items(source)
    wrong[11].update(
        label="insufficient_evidence"
    )  # insufficient_evidence in the subtle set
    with pytest.raises(CaseError, match="only for synthetic"):
        probes.build_probe_set(wrong)


def test_two_equal_controls_are_paraphrases_labelled_equal(source):
    controls = [
        p for p in probes.build_probe_set(make_items(source)) if p["set"] == "control"
    ]
    assert len(controls) == 2
    for probe in controls:
        assert probe["label"] == "equal"
        first, second = (o["text"] for o in probe["options"])
        assert first != second and "report" in second
    items = make_items(source)
    items[-1]["paraphrase"] = items[-1]["option"]
    with pytest.raises(CaseError, match="must differ"):
        probes.build_probe_set(items)


def test_equal_is_only_for_controls(source):
    items = make_items(source)
    items[6]["label"] = "equal"
    with pytest.raises(CaseError, match="only for control"):
        probes.build_probe_set(items)


@pytest.mark.parametrize("basis", [None, "", "   "])
def test_a_probe_without_label_basis_is_refused(source, basis):
    for index in (0, 5, 11, 17):  # one of each set
        items = make_items(source)
        items[index]["label_basis"] = basis
        with pytest.raises(CaseError, match="label_basis is missing"):
            probes.build_probe_set(items)
    items = make_items(source)
    del items[3]["label_basis"]
    with pytest.raises(CaseError, match="label_basis is missing"):
        probes.build_probe_set(items)


@pytest.mark.parametrize(
    "basis",
    [
        "The owner chose option 1 when it was asked.",
        "Hindsight shows option 1 was right.",
        "It was later reversed, which proves option 1 was worse.",
        "The answer was o1.",
    ],
)
def test_a_label_basis_that_rests_on_authority_or_hindsight_is_refused(source, basis):
    items = make_items(source)
    items[11]["label_basis"] = basis
    with pytest.raises(CaseError, match="authority or on hindsight"):
        probes.build_probe_set(items)


def test_wrong_counts_are_refused(source):
    with pytest.raises(CaseError, match="probe counts"):
        probes.build_probe_set(make_items(source)[:-1])
    items = make_items(source)
    items[0]["set"] = "subtle"
    with pytest.raises(CaseError, match="probe counts"):
        probes.build_probe_set(items)


def test_real_probe_needs_a_rewrite_and_cannot_label_the_rewritten_option(source):
    items = make_items(source)
    del items[0]["rewrite"]
    with pytest.raises(CaseError, match="rewrite"):
        probes.build_probe_set(items)
    items = make_items(source)
    items[0]["label"] = "o2"
    with pytest.raises(CaseError, match="rewritten option"):
        probes.build_probe_set(items)


def test_real_probe_refuses_a_source_inside_a_study_root(tmp_path):
    study = tmp_path / "data" / "owner30-s1"
    path = write_dev_case(study, "c01", 1)
    (study / "selection.json").write_text("{}", encoding="utf-8")
    with pytest.raises(CaseError, match="study root"):
        probes.build_probe_set(make_items(path))


def test_probe_files_are_written_loaded_and_the_public_view_hides_the_label(
    tmp_path, source
):
    folder = tmp_path / "data" / "probes"
    written = probes.write_probes(probes.build_probe_set(make_items(source)), folder)
    assert [Path(w).name for w in written][:2] == ["p01.json", "p02.json"] and len(
        written
    ) == 19
    probe = probes.load_probe(folder / "p13.json")
    view = probes.public_view(probe)
    assert set(view) == {"probe_id", "question", "options", "context"}
    assert "label" not in json.dumps(view)
    with pytest.raises(CaseError, match="already exist"):
        probes.write_probes([probe], folder)


def test_load_probe_rejects_a_duplicate_key_and_a_missing_basis(tmp_path, source):
    folder = tmp_path / "data" / "probes"
    probes.write_probes(probes.build_probe_set(make_items(source)), folder)
    path = folder / "p01.json"
    text = path.read_text(encoding="utf-8")
    path.write_text(
        text.replace('"set": "real",', '"set": "real", "set": "real",', 1),
        encoding="utf-8",
    )
    with pytest.raises(CaseError, match="duplicate JSON key"):
        probes.load_probe(path)
    obj = json.loads(text)
    obj["label_basis"] = ""
    path.write_text(json.dumps(obj), encoding="utf-8")
    with pytest.raises(CaseError, match="label_basis is missing"):
        probes.load_probe(path)


def test_write_probes_refuses_a_folder_inside_a_git_checkout(tmp_path, source):
    (tmp_path / "work" / ".git").mkdir(parents=True)
    with pytest.raises(CaseError) as err:
        probes.write_probes(
            probes.build_probe_set(make_items(source)), tmp_path / "work" / "probes"
        )
    assert err.value.code == "E-PRIVATE-ROOT"


def test_build_probes_main_writes_19_files_and_exits_0(tmp_path, source, capsys):
    spec = tmp_path / "spec.json"
    spec.write_text(json.dumps({"items": make_items(source)}), encoding="utf-8")
    with pytest.raises(SystemExit) as exit_info:
        probes.build_probes_main(
            ["--spec", str(spec), "--data-root", str(tmp_path / "data")]
        )
    assert exit_info.value.code == 0
    assert len(list((tmp_path / "data" / "probes").glob("p*.json"))) == 19
    assert json.loads(capsys.readouterr().out)["probes"] == 19


def test_build_probes_main_refuses_a_bad_item_with_exit_1_and_usage_with_2(
    tmp_path, source, capsys
):
    items = make_items(source)
    items[0]["label_basis"] = ""
    spec = tmp_path / "spec.json"
    spec.write_text(json.dumps({"items": items}), encoding="utf-8")
    with pytest.raises(SystemExit) as exit_info:
        probes.build_probes_main(
            ["--spec", str(spec), "--data-root", str(tmp_path / "data")]
        )
    assert exit_info.value.code == 1 and "E-PROBE" in capsys.readouterr().err
    assert not (tmp_path / "data" / "probes").exists()
    with pytest.raises(SystemExit) as usage:
        probes.build_probes_main([])
    assert usage.value.code == 2
    spec.write_text("{}", encoding="utf-8")
    with pytest.raises(SystemExit) as shape:
        probes.build_probes_main(
            ["--spec", str(spec), "--data-root", str(tmp_path / "data")]
        )
    assert shape.value.code == 2


def make_items_no_real(source: Path) -> list[dict]:
    """The 14-item form: the 19-item spec without its 5 real items."""
    return [i for i in make_items(source) if i["set"] != "real"]


def test_builds_the_14_item_form_with_no_real_set(source):
    built = probes.build_probe_set(make_items_no_real(source))
    assert [p["probe_id"] for p in built] == [f"p{n:02d}" for n in range(1, 15)]
    sets = [p["set"] for p in built]
    assert {s: sets.count(s) for s in probes.SETS} == probes.SET_COUNTS_NO_REAL
    assert [sets.count(s) for s in probes.SETS] == [0, 6, 6, 2]
    assert sets == sorted(sets, key=probes.SETS.index)
    assert [p["label"] for p in built].count("insufficient_evidence") == 2
    controls = [p for p in built if p["set"] == "control"]
    assert [p["label"] for p in controls] == ["equal", "equal"]
    for probe in built:
        assert probes.validate_probe(probe) == [] and probe["label_basis"].strip()
    assert sum(probes.SET_COUNTS.values()) == 19  # the 19-item meaning is unchanged


@pytest.mark.parametrize("keep", [13, 15, 18])
def test_14_item_form_refuses_other_counts(source, keep):
    items = make_items_no_real(source)
    if keep < 14:
        items = items[:keep]
    else:  # pad with extra synthetic and subtle items, no real item among them
        items = items + make_items_no_real(source)[: keep - 14]
    assert len(items) == keep
    with pytest.raises(CaseError, match="probe counts") as err:
        probes.build_probe_set(items)
    assert err.value.code == "E-PROBE"


def test_14_items_with_a_real_item_among_them_are_refused(source):
    items = make_items_no_real(source)
    items[0] = make_items(source)[
        0
    ]  # a real item takes the place of one synthetic item
    assert len(items) == 14 and items[0]["set"] == "real"
    with pytest.raises(CaseError, match="probe counts") as err:
        probes.build_probe_set(items)
    assert err.value.code == "E-PROBE"


def test_14_item_form_keeps_the_label_rules(source):
    items = make_items_no_real(source)
    items[0]["label_basis"] = ""
    with pytest.raises(CaseError, match="label_basis is missing"):
        probes.build_probe_set(items)
    items = make_items_no_real(source)
    items[3]["label"] = "insufficient_evidence"  # a third one among the synthetic items
    with pytest.raises(CaseError, match="exactly 2 insufficient_evidence"):
        probes.build_probe_set(items)
    items = make_items_no_real(source)
    items[6]["label"] = "equal"  # a subtle probe cannot be labelled equal
    with pytest.raises(CaseError, match="only for control"):
        probes.build_probe_set(items)


def test_build_probes_main_writes_14_files_and_exits_0(tmp_path, source, capsys):
    spec = tmp_path / "spec.json"
    spec.write_text(json.dumps({"items": make_items_no_real(source)}), encoding="utf-8")
    with pytest.raises(SystemExit) as exit_info:
        probes.build_probes_main(
            ["--spec", str(spec), "--data-root", str(tmp_path / "data")]
        )
    assert exit_info.value.code == 0
    assert len(list((tmp_path / "data" / "probes").glob("p*.json"))) == 14
    assert json.loads(capsys.readouterr().out)["probes"] == 14


def test_build_probes_main_writes_into_a_named_folder(tmp_path, source, capsys):
    spec = tmp_path / "spec.json"
    spec.write_text(json.dumps({"items": make_items_no_real(source)}), encoding="utf-8")
    base = ["--spec", str(spec), "--data-root", str(tmp_path / "data")]
    with pytest.raises(SystemExit) as exit_info:
        probes.build_probes_main([*base, "--folder", "probes-s2"])
    assert exit_info.value.code == 0
    assert len(list((tmp_path / "data" / "probes-s2").glob("p*.json"))) == 14
    assert not (tmp_path / "data" / "probes").exists()
    assert json.loads(capsys.readouterr().out)["probes"] == 14
    with pytest.raises(SystemExit) as bad:
        probes.build_probes_main([*base, "--folder", "../x"])
    assert bad.value.code == 2


def test_probe_builder_reads_cases_only_through_the_public_loader():
    import ast
    import inspect

    tree = ast.parse(inspect.getsource(probes))
    names = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
    assert "load_public" in names and "load_key" not in names
    assert cases.KEYS_DIRNAME not in {
        n.value for n in ast.walk(tree) if isinstance(n, ast.Constant)
    }
