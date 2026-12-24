"""Offline tests of the request forms of issue 1731: small fixtures, no network."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / ".dev/issues/1731/research"


def _load(name: str, path: Path):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


forms = _load("jev1731_forms", RESEARCH / "jevforms.py")

DESCRIPTION = "# Description given to /sc:issue --create\n\nAdd a dark theme.\n"


def record(number: int, body: str = "Some body.", title: str = "A title") -> dict:
    return {"number": number, "state": "OPEN", "title": title, "body": body}


def lines_for(form: str, count: int) -> list:
    return forms.issue_lines(form, [record(n) for n in range(count, 0, -1)])[0]


def names_asked(questions: dict) -> set[str]:
    return {qid.split("_", 1)[1] for qid in questions}


def test_one_copy_request_shape():
    built = forms.requests("B", DESCRIPTION, lines_for("B", 33))
    assert [len(state["existing_issues"]) for state, _ in built] == [32, 1]
    state, questions = built[0]
    assert set(state) == {"new_issue", "existing_issues"}
    assert state["new_issue"] == "Add a dark theme."
    assert list(state["existing_issues"]) == [f"i{n}" for n in range(1, 33)]
    assert state["existing_issues"]["i1"].startswith("#1 [OPEN] A title :: ")
    assert len(questions) == 128
    one = questions["i7_same_code"]
    assert one["type"] == "noul"
    assert one["instructions"]["existing_issue"] == "existing_issues.i7"


def test_one_copy_questions_are_the_study_words():
    manifest = json.loads(
        (ROOT / ".dev/issues/1104/research/manifest.json").read_text(encoding="utf-8")
    )
    study = manifest["settings"]["jev_questions"]
    _, questions = forms.requests("B", DESCRIPTION, lines_for("B", 1))[0]
    assert list(questions) == [f"i1_{name}" for name in study]
    for name, texts in study.items():
        asked = questions[f"i1_{name}"]
        assert asked["instructions"]["question"] == texts["ask"]
        assert asked["criteria"] == {"true": texts["true"], "false": texts["false"]}


def test_heading_rule_is_the_study_rule():
    source = (ROOT / ".dev/issues/1104/research/run.py").read_text(encoding="utf-8")
    assert f'_HEADING = re.compile(r"{forms._HEADING.pattern}")' in source


def test_three_questions_drop_needs_existing():
    _, questions = forms.requests("C", DESCRIPTION, lines_for("C", 2))[0]
    assert names_asked(questions) == {
        "shared_work",
        "same_code",
        "needed_by_existing",
    }
    assert len(questions) == 6


def test_shared_work_first_passes_and_gate():
    lines = lines_for("D", 3)
    _, first = forms.requests("D", DESCRIPTION, lines, stage=1)[0]
    _, second = forms.requests("D", DESCRIPTION, lines, stage=2)[0]
    assert names_asked(first) == {"shared_work"}
    assert names_asked(second) == {
        "same_code",
        "needs_existing",
        "needed_by_existing",
    }
    answers = {
        1: {"shared_work": 0.05},
        2: {"shared_work": 0.04},
        3: {"shared_work": 0.9},
    }
    assert forms.passed_gate(answers) == [1, 3]


F_TEXTS = {  # question, true, false
    "shared_work": (
        "Is any part of what `new_issue` asks for also asked for by `existing_issue`?",
        "At least one thing, even a small one, is asked for by both.",
        "Nothing is asked for by both.",
    ),
    "same_code": (
        "Do `new_issue` and `existing_issue` change the same command, file or component?",
        "Both change one particular command, file or component.",
        "No. General words such as issue, agent, skill, test or docs do not count.",
    ),
    "needs_existing": (
        "Must `existing_issue` be done before `new_issue` can be?",
        "`new_issue` needs something `existing_issue` has yet to build, fix or decide.",
        "`new_issue` needs nothing from `existing_issue`.",
    ),
    "needed_by_existing": (
        "Must `new_issue` be done before `existing_issue` can be?",
        "`existing_issue` needs something `new_issue` has yet to build, fix or decide.",
        "`existing_issue` needs nothing from `new_issue`.",
    ),
}


def test_shorter_wording_uses_its_own_texts():
    _, questions = forms.requests("F", DESCRIPTION, lines_for("F", 1))[0]
    asked = {
        qid.split("_", 1)[1]: (
            one["instructions"]["question"],
            one["criteria"]["true"],
            one["criteria"]["false"],
        )
        for qid, one in questions.items()
    }
    assert asked == F_TEXTS


def test_richer_entry_uses_list_items():
    body = "Intro words.\n\n- first ask in `run.py`\n2) second ask\n"
    line = forms.rich_line(record(5, body))
    assert line.startswith("#5 [OPEN] A title :: - first ask")
    assert "second ask" in line
    assert "Intro words" not in line
    assert line.endswith(":: names: run.py")


@pytest.mark.parametrize(
    "body",
    [
        "Plain words only.",
        "```\n- inside a fence\n```\nPlain words.",
        "~~~\n- inside a tilde fence\n~~~\nPlain words.",
        "````\n```\n- inside a wrapped fence\n```\n````\nPlain words.",
        "Plain words.\n```\n- inside a fence that is never closed",
        "- ```\n  - inside a fence after a list marker\n  ```\nPlain words.",
        "```\r\n- inside, with Windows line ends\r\n```\r\nPlain words.",
        "<!--\n- inside a comment\n-->\nPlain words.",
        "-no space after the marker\n**bold** words",
    ],
)
def test_richer_entry_without_list_items_is_the_plain_line(body):
    item = record(5, body)
    assert forms.rich_line(item) == forms.fetch.index_line(item)


@pytest.mark.parametrize(
    ("body", "asks"),
    [
        ("```x``` is the flag.\n- real ask\n", "- real ask"),
        ("- ```\n  - inside\n- real ask\n", "- real ask"),
        (
            "- type ``` to open\n- real ask\n- type ``` to close",
            "- type ``` to open - real ask - type ``` to close",
        ),
    ],
)
def test_backticks_that_open_no_fence_keep_the_later_items(body, asks):
    assert forms.rich_line(record(5, body)) == f"#5 [OPEN] A title :: {asks}"


def test_richer_entry_is_cut():
    line = forms.rich_line(record(5, "- " + "word " * 400))
    assert len(line.split(" :: ")[1]) == forms.ASKS_CHARS


def test_secret_like_line_is_left_out():
    secretish = "pass" + "word: " + "abcd1234"  # built here so no file holds it
    lines, withheld = forms.issue_lines("B", [record(1), record(2, secretish)])
    assert [n for n, _ in lines] == [1]
    assert withheld == [2]


def test_flagged_richer_entry_falls_back_to_the_plain_line():
    secretish = "pass" + "word: " + "abcd1234"
    body = "A plain start. " * 40 + f"\n\n- {secretish}\n"
    lines, withheld = forms.issue_lines("E", [record(1, body)])
    assert withheld == []
    assert lines == [(1, forms.fetch.index_line(record(1, body)))]


def test_no_request_is_built_for_the_present_form():
    with pytest.raises(ValueError):
        forms.requests("A", DESCRIPTION, lines_for("B", 1))
