"""The six request forms of the issue 1731 study: pure functions, no network, no model.

``A`` is the present four-copy form of issue 1104; only its saved results are used, so
nothing is built for it. ``B`` to ``F`` carry each issue line once, in the state.
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
STUDY = ROOT / ".dev/issues/1104/research"
SCRIPTS = ROOT / "src/superclaude/skills/sc-issue-protocol/scripts"


def load(name: str, path: Path):
    """Import a script by path under a name that no other module uses."""
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module  # dataclasses look their module up by name
    spec.loader.exec_module(module)
    return module


fetch = load("jev1731_fetch", SCRIPTS / "fetch_candidates.py")
scan = load("jev1731_scan", SCRIPTS / "comment_scan.py")

_SETTINGS = json.loads((STUDY / "manifest.json").read_text(encoding="utf-8"))[
    "settings"
]
MODEL = _SETTINGS["jev_model"]
QUESTIONS = _SETTINGS["jev_questions"]
ALL = tuple(QUESTIONS)


def _texts(ask: str, true: str, false: str) -> dict:
    return {"ask": ask, "true": true, "false": false}


SHORTER = {
    "shared_work": _texts(
        "Is any part of what `new_issue` asks for also asked for by `existing_issue`?",
        "At least one thing, even a small one, is asked for by both.",
        "Nothing is asked for by both.",
    ),
    "same_code": _texts(
        "Do `new_issue` and `existing_issue` change the same command, file or component?",
        "Both change one particular command, file or component.",
        "No. General words such as issue, agent, skill, test or docs do not count.",
    ),
    "needs_existing": _texts(
        "Must `existing_issue` be done before `new_issue` can be?",
        "`new_issue` needs something `existing_issue` has yet to build, fix or decide.",
        "`new_issue` needs nothing from `existing_issue`.",
    ),
    "needed_by_existing": _texts(
        "Must `new_issue` be done before `existing_issue` can be?",
        "`existing_issue` needs something `new_issue` has yet to build, fix or decide.",
        "`existing_issue` needs nothing from `new_issue`.",
    ),
}

FORMS = "BCDEF"  # the candidates; A is the reference
BATCH = 32
GATE = 0.05  # form D: pass two asks only about issues whose first answer reaches this
ASKS_CHARS = 600

# Copied from the study's runner (`_HEADING`), so the new issue reads as it did there.
_HEADING = re.compile(r"\A\s*#[ \t]+Description given to /sc:issue --create[ \t]*\n")
_COMMENT = re.compile(r"<!--.*?-->", re.S)
_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])[ \t]+")
# Block structure only. "code" and "html_block" are off so that a deeply indented fence,
# or one right under an HTML tag, still counts as a fence.
_BLOCKS = MarkdownIt("commonmark").disable(["code", "html_block", "inline"])


def new_issue(description: str) -> str:
    return _HEADING.sub("", description).strip()


def outside_fences(text: str) -> list[str]:
    """The lines outside code fences, as a Markdown parser finds them."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")  # the parser's line ends
    fenced: set[int] = set()
    for token in _BLOCKS.parse(text):
        if token.type == "fence":
            fenced.update(range(*token.map))
    return [line for n, line in enumerate(text.split("\n")) if n not in fenced]


def rich_line(record: dict) -> str:
    """Form E: the body's list items stand where the start of the body stood."""
    body = _COMMENT.sub(" ", record["body"] or "")
    # Each item is cleaned on its own: cleaned together, two stray runs of backticks
    # would take the items between them away.
    cleaned = (
        fetch.clean(line)[0] for line in outside_fences(body) if _ITEM.match(line)
    )
    asks = " ".join(filter(None, cleaned))[:ASKS_CHARS]
    if not asks:
        return fetch.index_line(record)
    names = fetch.clean(record["body"])[1]
    title = " ".join(record["title"].split())
    line = f"#{record['number']} [{record['state']}] {title} :: {asks}"
    named = " ".join(", ".join(names[: fetch.MAX_NAMES]).split())
    return line + (f" :: names: {named}" if named else "")


def issue_lines(form: str, records: list[dict]) -> tuple[list, list[int]]:
    """``(number, line)`` pairs in number order, and the numbers held back as secret-like."""
    lines, withheld = [], []
    for record in sorted(records, key=lambda r: r["number"]):
        line = rich_line(record) if form == "E" else fetch.index_line(record)
        if form == "E" and scan.kinds_found(line):
            line = fetch.index_line(record)
        if scan.kinds_found(line):
            withheld.append(record["number"])
        else:
            lines.append((record["number"], line))
    return lines, withheld


def question_names(form: str, stage: int = 1) -> tuple[str, ...]:
    if form == "C":
        return tuple(name for name in ALL if name != "needs_existing")
    if form == "D":
        return tuple(name for name in ALL if (name == "shared_work") == (stage == 1))
    return ALL


def requests(form: str, description: str, lines: list, stage: int = 1) -> list:
    """``(state, questions)`` pairs of at most ``BATCH`` issues each."""
    if form not in FORMS:
        raise ValueError(f"no request is built for form {form!r}")
    texts = SHORTER if form == "F" else QUESTIONS
    names = question_names(form, stage)
    lines = sorted(lines)
    built = []
    for start in range(0, len(lines), BATCH):
        batch = lines[start : start + BATCH]
        state = {
            "new_issue": new_issue(description),
            "existing_issues": {f"i{n}": line for n, line in batch},
        }
        questions = {
            f"i{n}_{name}": {
                "type": "noul",
                "instructions": {
                    "existing_issue": f"existing_issues.i{n}",
                    "question": texts[name]["ask"],
                },
                "criteria": {
                    "true": texts[name]["true"],
                    "false": texts[name]["false"],
                },
            }
            for n, _ in batch
            for name in names
        }
        built.append((state, questions))
    return built


def passed_gate(answers: dict[int, dict]) -> list[int]:
    """The issues form D asks about again, from the answers of pass one."""
    return sorted(n for n, by_name in answers.items() if by_name["shared_work"] >= GATE)


def body_bytes(state: dict, questions: dict) -> int:
    """The size of the request body the study's sender posts."""
    return len(
        json.dumps({"model": MODEL, "state": state, "questions": questions}).encode()
    )
