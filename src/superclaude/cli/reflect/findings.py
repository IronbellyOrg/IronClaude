"""Read each reviewer's structured answer and combine them.

Pure apart from nothing: no file, git or process access.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from textwrap import dedent
from typing import Any

import yaml

BLOCK_LABEL = "reflect-findings"
CLASSES = ("authorized", "necessary", "drift", "regression")
_BLOCKING = ("drift", "regression")

# The placeholders do not parse as an answer, so quoting this request is not one.
ANSWER_REQUEST = f"""\
End your answer with exactly one fenced block, and write nothing after it:

```{BLOCK_LABEL}
verdict: <pass or fail>
needs_human_decision: <true or false>
findings:
  - class: <regression, drift, necessary or authorized>
    file: <path as shown in the change>
    line: <line number>
    summary: "<one sentence, in double quotes>"
```

Write `findings: []` when there is nothing to report."""

# Used by ``--transport stub``, which calls no model.
STUB_ANSWER = f"""\
```{BLOCK_LABEL}
verdict: pass
needs_human_decision: false
findings: []
```
"""

_OPENING = re.compile(rf"^[ \t]*(?:```|~~~)[ \t]*{BLOCK_LABEL}\b", re.MULTILINE)
_LAST_BLOCK = re.compile(
    rf"^[ \t]*(?P<fence>```|~~~)[ \t]*{BLOCK_LABEL}[ \t]*\n(?P<body>.*?)\n"
    rf"[ \t]*(?P=fence)[ \t]*\Z",
    re.MULTILINE | re.DOTALL,
)
_LINE_SUFFIX = re.compile(r":\d+(?:-\d+)?$")


@dataclass(frozen=True)
class Finding:
    cls: str
    file: str
    line: Any
    summary: str


@dataclass(frozen=True)
class Answer:
    verdict: str
    needs_human_decision: bool
    findings: tuple[Finding, ...]


class Unreadable(ValueError):
    """The reviewer's answer holds no block that can be trusted."""


class _UniqueKeyLoader(yaml.SafeLoader):
    """A repeated key would let a later ``verdict`` silently replace an earlier one."""

    def construct_mapping(self, node, deep=False):
        keys = [self.construct_object(key, deep=deep) for key, _ in node.value]
        if len(keys) != len(set(map(repr, keys))):
            raise Unreadable("a key is repeated")
        return super().construct_mapping(node, deep=deep)


def parse_answer(text: str) -> Answer:
    """The answer in the closing block of ``text``, else :class:`Unreadable`."""
    text = text.replace("\r\n", "\n").rstrip()
    openings = len(_OPENING.findall(text))
    if openings != 1:
        raise Unreadable(f"{openings} {BLOCK_LABEL} blocks instead of one")
    match = _LAST_BLOCK.search(text)
    if match is None or re.search(
        rf"^[ \t]*{match['fence']}", match["body"], re.MULTILINE
    ):
        raise Unreadable("the block is not closed at the end of the answer")
    try:
        # An indented block holds indented YAML.
        data = yaml.load(dedent(match["body"]), Loader=_UniqueKeyLoader)  # noqa: S506
    except Unreadable:
        raise
    except Exception as exc:  # an impossible date raises a plain ValueError
        raise Unreadable(f"the block is not valid YAML: {type(exc).__name__}") from exc
    if not isinstance(data, dict):
        raise Unreadable("the block is not a mapping")

    verdict = str(data.get("verdict", "")).strip().lower()
    if verdict not in ("pass", "fail"):
        raise Unreadable("verdict is not pass or fail")
    human = data.get("needs_human_decision")
    if not isinstance(human, bool):
        raise Unreadable("needs_human_decision is not true or false")
    items = data.get("findings")
    if not isinstance(items, list):
        raise Unreadable("findings is not a list")
    findings = []
    for item in items:
        if not isinstance(item, dict):
            raise Unreadable("a finding is not a mapping")
        cls = str(item.get("class", "")).strip().lower()
        path = item.get("file")
        if cls not in CLASSES or not isinstance(path, str) or not path.strip():
            raise Unreadable("a finding has no known class or no file")
        findings.append(
            Finding(cls, path.strip(), item.get("line"), str(item.get("summary", "")))
        )
    return Answer(verdict, human, tuple(findings))


def match_path(cited: str, files: Iterable[str], task: Path, root: Path) -> str | None:
    """The changed file or task file that ``cited`` names, else ``None``."""
    name = _LINE_SUFFIX.sub("", cited.strip())
    known: dict[str, str] = {}
    for path in files:
        known[path] = path
        known[(root / path).as_posix()] = path
    task_path = task.resolve()
    known[task_path.as_posix()] = task_path.as_posix()
    if task_path.is_relative_to(root):
        known[task_path.relative_to(root).as_posix()] = task_path.as_posix()
    for candidate in (name, *(name.removeprefix(p) for p in ("./", "a/", "b/"))):
        if candidate in known:
            return known[candidate]
    return None


@dataclass
class Combined:
    counts: dict[str, int] = field(default_factory=lambda: dict.fromkeys(CLASSES, 0))
    needs_human_decision: bool = False
    records: list[dict[str, Any]] = field(default_factory=list)

    @property
    def regression_present(self) -> bool:
        return self.counts["regression"] > 0


def combine(
    answers: Iterable[tuple[str, Answer]],
    *,
    files: Iterable[str],
    task: Path,
    root: Path,
) -> Combined:
    """Combine ``(model, answer)`` pairs.

    A finding counts only when it cites a changed file or the task file. A
    reviewer whose verdict is ``fail`` with nothing that halts asks for a person.
    """
    out = Combined()
    files = list(files)
    seen: set[tuple[str, str, str]] = set()
    for model, answer in answers:
        halts = answer.needs_human_decision
        for finding in answer.findings:
            matched = match_path(finding.file, files, task, root)
            out.records.append(
                {
                    "model": model,
                    "class": finding.cls,
                    "file": finding.file,
                    "line": str(finding.line),
                    "summary": finding.summary,
                    "counted": matched is not None,
                }
            )
            if matched is None:
                continue
            halts = halts or finding.cls in _BLOCKING
            key = (finding.cls, matched, str(finding.line))
            if key not in seen:
                seen.add(key)
                out.counts[finding.cls] += 1
        if answer.needs_human_decision or (answer.verdict == "fail" and not halts):
            out.needs_human_decision = True
    return out
