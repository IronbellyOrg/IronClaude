"""Shared structure checks for a protocol skill folder and its command file.

A plain module: its name has no ``test_`` prefix, so pytest never collects it. A skill's
own test file imports the checks as ``from tests.skills.skill_checks import ...``.

Every check takes the paths it reads and raises ``AssertionError`` with one message per
problem found (several problems are joined by newlines). No check scans all skills of
the repository. The checks test obligations of the chosen design, not starter sizes,
example names, punctuation or heading order: additional files and behaviour need
coverage, not rejection. The repository's own predicates are imported, never copied.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Mapping
from pathlib import Path

import yaml

from superclaude.cli.install_skills import (
    _SKILL_ACTIVATION_RE,
    skill_activation_targets,
)
from tests.skills.test_primitive_dual_surface_lookup import _home_only_skill_lines
from tests.skills.test_release_testing_baselines import _GH_CMD, _repo_scoped

__all__ = [
    "check_frontmatter",
    "check_files_table",
    "check_links",
    "check_waves",
    "check_refs",
    "check_templates",
    "check_codes",
    "check_text_rules",
    "check_pair",
    "check_tests",
]

_FILES_HEADING = "## Files of this skill"
_TEXT_SUFFIXES = {".md", ".py", ".sh", ".txt", ".json", ".yaml", ".yml"}
_PATH_MENTION = re.compile(
    r"(?<![\w./-])((?:refs|templates|scripts)/[A-Za-z0-9_./-]*[A-Za-z0-9_-]"
    r"\.(?:md|py|sh|txt|json|ya?ml))"
)
_HEADING_LINK = re.compile(r"\]\(([^)#\s]*)#([^)\s]*)\)")
_FLAG = re.compile(r"--[a-z][a-z0-9-]*")
_SEPARATOR_CELL = re.compile(r"^:?-+:?$")
_CODE_BODY = r"[EW]-[A-Z0-9]+(?:-[A-Z0-9]+)*"
_FILL_MARKER = re.compile(r"<!--\s*fill\s*-->|\{\{\s*fill\b")
# The starter's own markers: `{{x}}`, `{{X}}` and `{{fill: ...}}`. Other double braces
# are literal text or intended template syntax.
_PLACEHOLDER = re.compile(r"\{\{(?:fill:[^{}\n]*|[xX])\}\}")
_SOURCE_PATH = "src/superclaude/"
# shortcut: a line that names a primitive path under the source tree and a lookup verb,
# with no installed or project `.claude/` path, is read as a lookup of another primitive;
# upgrade when a generated skill needs a finer test.
_PRIMITIVE_SOURCE_PATH = re.compile(
    r"src/superclaude/(?:skills|agents|commands|core|hooks|templates)/"
    r"(?![^\s`'\")]*[<{])[^\s`'\")]*"
)
_LOOKUP_VERB = re.compile(
    r"\b(?:read|reads|reading|load|loads|open|opens|consult|consults|see|invoke|"
    r"invokes|verify|verifies|check|checks)\b",
    re.IGNORECASE,
)
_INSTALLED_PATH = re.compile(r"(?:~/)?\.claude/")


# -- private readers -------------------------------------------------------------------


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _section(text: str, heading: str) -> str:
    """Lines after the line equal to ``heading``, up to the next line starting ``## ``.

    Returns an empty string when the heading is absent (see ``_has_heading``).
    """
    out: list[str] = []
    inside = False
    for line in text.splitlines():
        if inside:
            if line.startswith("## "):
                break
            out.append(line)
        elif line.rstrip() == heading:
            inside = True
    return "\n".join(out)


def _has_heading(text: str, heading: str) -> bool:
    return any(line.rstrip() == heading for line in text.splitlines())


def _files(skill_dir: Path) -> list[str]:
    """Every file under the folder at any depth, as skill-relative POSIX paths.

    Left out: ``SKILL.md``, anything under ``__pycache__`` and ``*.pyc``.
    """
    found = []
    for path in sorted(skill_dir.rglob("*")):
        rel = path.relative_to(skill_dir)
        if not path.is_file() or "__pycache__" in rel.parts or path.suffix == ".pyc":
            continue
        if rel.as_posix() != "SKILL.md":
            found.append(rel.as_posix())
    return found


def _split_row(line: str) -> list[str]:
    body = line.strip()
    body = body[1:] if body.startswith("|") else body
    body = body[:-1] if body.endswith("|") and not body.endswith("\\|") else body
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", body)]


def _is_separator(cells: list[str]) -> bool:
    return bool(cells) and all(_SEPARATOR_CELL.match(cell) for cell in cells)


def _tables(section: str) -> list[tuple[list[str] | None, list[list[str]]]]:
    """Each table of a section as (header cells or None, row cells)."""
    blocks: list[list[str]] = []
    current: list[str] = []
    for line in section.splitlines():
        if line.lstrip().startswith("|"):
            current.append(line)
        elif current:
            blocks.append(current)
            current = []
    if current:
        blocks.append(current)
    tables = []
    for block in blocks:
        cells = [_split_row(line) for line in block]
        if len(cells) >= 2 and _is_separator(cells[1]):
            tables.append((cells[0], cells[2:]))
        else:
            tables.append((None, [row for row in cells if not _is_separator(row)]))
    return tables


def _rows(section: str) -> list[list[str]]:
    """The cells of each table line after the header and separator rows."""
    return [row for _, rows in _tables(section) for row in rows]


def _frontmatter_block(text: str) -> str | None:
    lines = text.splitlines()
    if not lines or lines[0].rstrip() != "---":
        return None
    for index in range(1, len(lines)):
        if lines[index].rstrip() == "---":
            return "\n".join(lines[1:index])
    return None


def _frontmatter(text: str) -> object:
    """What ``yaml.safe_load`` gives for the block between the first two ``---`` lines.

    Returns None when there is no such block; a YAML error propagates.
    """
    block = _frontmatter_block(text)
    return None if block is None else yaml.safe_load(block)


def _label(path: Path, skill_dir: Path) -> str:
    try:
        return path.relative_to(skill_dir).as_posix()
    except ValueError:
        return path.name


def _backticked(cell: str) -> str | None:
    match = re.match(r"^`([^`]+)`$", cell.strip())
    return match.group(1) if match else None


def _inventory(skill_dir: Path) -> list[str] | None:
    """The paths listed in the files table, or None when the skill has no such table."""
    text = _text(skill_dir / "SKILL.md")
    if not _has_heading(text, _FILES_HEADING):
        return None
    listed = []
    for row in _rows(_section(text, _FILES_HEADING)):
        path = _backticked(row[0]) if row else None
        if path:
            listed.append(path)
    return listed


def _fail(problems: list[str]) -> None:
    if problems:
        raise AssertionError("\n".join(problems))


# -- the ten checks --------------------------------------------------------------------


def check_frontmatter(skill_dir: Path, name: str) -> None:
    text = _text(skill_dir / "SKILL.md")
    if _frontmatter_block(text) is None:
        raise AssertionError("SKILL.md: does not start with a frontmatter block")
    try:
        data = _frontmatter(text)
    except yaml.YAMLError as error:
        raise AssertionError(
            f"SKILL.md: frontmatter is not valid YAML: {error}"
        ) from error
    if not isinstance(data, dict):
        raise AssertionError(
            "SKILL.md: frontmatter is not valid YAML: it is not a mapping"
        )
    problems = []
    if data.get("name") != name:
        problems.append(f"SKILL.md: name is {data.get('name')}, expected {name}")
    if skill_dir.name != name.replace(":", "-", 1):
        problems.append(
            f"SKILL.md: folder {skill_dir.name} does not match the name {name}"
        )
    description = data.get("description")
    if not isinstance(description, str) or not description.strip():
        problems.append("SKILL.md: description is missing or empty")
    if not data.get("allowed-tools"):
        problems.append("SKILL.md: allowed-tools is missing")
    _fail(problems)


def check_files_table(skill_dir: Path) -> None:
    listed = _inventory(skill_dir)
    if listed is None:
        return
    problems = []
    for path, count in Counter(listed).items():
        if count > 1:
            problems.append(f"files table: {path} is listed {count} times")
        if not (skill_dir / path).exists():
            problems.append(f"files table: {path} is listed but missing on disk")
    for path in _files(skill_dir):
        if path not in listed:
            problems.append(f"files table: {path} is on disk but not listed")
    _fail(problems)


def _heading_slugs(text: str) -> set[str]:
    slugs = set()
    fenced = False
    for line in text.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            continue
        match = None if fenced else re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if match:
            kept = "".join(
                ch for ch in match.group(1).lower() if ch.isalnum() or ch in " _-"
            )
            slugs.add(kept.replace(" ", "-"))
    return slugs


def check_links(skill_dir: Path, command: Path) -> None:
    sources = [skill_dir / "SKILL.md"]
    refs = skill_dir / "refs"
    if refs.is_dir():
        sources += sorted(p for p in refs.rglob("*.md") if p.is_file())
    sources.append(command)
    inventory = _inventory(skill_dir)
    problems = []
    for source in sources:
        label = _label(source, skill_dir)
        text = _text(source)
        for path in dict.fromkeys(_PATH_MENTION.findall(text)):
            if not (skill_dir / path).is_file():
                problems.append(f"{label}: {path} does not exist in the skill folder")
            elif inventory is not None and path not in inventory:
                problems.append(f"{label}: {path} is not in the files table")
        for target, anchor in dict.fromkeys(_HEADING_LINK.findall(text)):
            if not target:
                linked = source
            elif target.startswith(("./", "../")):
                linked = (source.parent / target).resolve()
            elif "://" in target or target.startswith(("/", "~", "mailto:")):
                continue
            else:
                linked = skill_dir / target
            if not linked.is_file():
                problems.append(f"{label}: {target} does not exist in the skill folder")
            elif anchor not in _heading_slugs(_text(linked)):
                problems.append(
                    f"{label}: link #{anchor} names no heading of {target or label}"
                )
    _fail(problems)


def _ending_missing(cell: str) -> bool:
    return cell.strip().strip("`").strip().lower() in {"", "none", "-", "n/a"}


def check_waves(skill_dir: Path, carried: frozenset[str] = frozenset()) -> None:
    text = _text(skill_dir / "SKILL.md")
    inventory = _inventory(skill_dir)
    problems = []

    def need(path: str, who: str) -> None:
        if not (skill_dir / path).is_file():
            problems.append(f"{who}: {path} does not exist in the skill folder")
        elif inventory is not None and path not in inventory:
            problems.append(f"{who}: {path} is not in the files table")

    for path in sorted(carried):
        need(path, "carried")
    consumed = set(carried)
    if _has_heading(text, "## Waves"):
        tables = [t for t in _tables(_section(text, "## Waves")) if t[0] is not None]
        if tables:
            header, rows = next(
                (t for t in tables if any(c.lower() == "wave" for c in t[0] or [])),
                tables[0],
            )
            names = [cell.lower() for cell in header or []]

            def column(*keys: str) -> int | None:
                for index, name in enumerate(names):
                    if any(key in name for key in keys):
                        return index
                return None

            ref_at = column("ref")
            template_at = column("template")
            command_at = column("command")
            end_at = column("ends when", "completion")
            if end_at is None:
                problems.append("waves: no column states when a wave ends")
            for row in rows:
                row = row + [""] * (len(names) - len(row))
                who = f"wave {row[0]}"
                if end_at is not None and _ending_missing(row[end_at]):
                    problems.append(f"{who}: no condition says when the wave ends")
                for at in (ref_at, template_at):
                    for path in _PATH_MENTION.findall(
                        row[at] if at is not None else ""
                    ):
                        consumed.add(path)
                        need(path, who)
                if command_at is not None:
                    for path in _PATH_MENTION.findall(row[command_at]):
                        need(path, who)
    for path in _files(skill_dir):
        if path.startswith(("refs/", "templates/")) and path not in consumed:
            problems.append(f"{path}: no wave uses it")
    _fail(problems)


def check_refs(skill_dir: Path) -> None:
    refs = skill_dir / "refs"
    if not refs.is_dir():
        return
    problems = []
    for path in sorted(refs.rglob("*.md")):
        if path.is_file() and not _text(path).strip():
            problems.append(f"{_label(path, skill_dir)}: empty reference")
    _fail(problems)


def check_templates(
    skill_dir: Path, written_in_full: Mapping[str, tuple[str, ...]] | None = None
) -> None:
    templates = skill_dir / "templates"
    if not templates.is_dir():
        return
    full = written_in_full or {}
    problems = []
    for path in sorted(templates.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts:
            continue
        rel = _label(path, skill_dir)
        text = _text(path)
        first = text.splitlines()[0].strip() if text.strip() else ""
        if rel.startswith("templates/run/") and path.suffix == ".md":
            if first != "Status: incomplete":
                problems.append(f"{rel}: does not begin with Status: incomplete")
            body = text
            for heading in full.get(rel, ()):
                body = body.replace(_section(text, f"## {heading}"), "")
            if not _FILL_MARKER.search(body):
                problems.append(f"{rel}: has nothing to fill (no fill marker)")
            if not re.search(r"Status:\s*complete\b", text):
                problems.append(
                    f"{rel}: does not tell the session to mark Status: complete"
                )
        elif rel.startswith("templates/scaffold/"):
            if path.name in {"command.md", "skill-body.md"} and (
                _frontmatter_block(text) is None
            ):
                problems.append(f"{rel}: does not begin with frontmatter")
            if first == "Status: incomplete":
                problems.append(
                    f"{rel}: a scaffold file must not begin with Status: incomplete"
                )
    for rel, headings in full.items():
        if not (skill_dir / rel).is_file():
            problems.append(f"{rel}: does not exist in the skill folder")
            continue
        text = _text(skill_dir / rel)
        for heading in headings:
            if not _has_heading(text, f"## {heading}"):
                problems.append(f"{rel}: section {heading} is missing")
            elif _FILL_MARKER.search(_section(text, f"## {heading}")):
                problems.append(f"{rel}: section {heading} still needs a fill")
    _fail(problems)


def _text_files(skill_dir: Path) -> list[Path]:
    paths = [skill_dir / "SKILL.md"]
    paths += [
        skill_dir / rel
        for rel in _files(skill_dir)
        if Path(rel).suffix in _TEXT_SUFFIXES
    ]
    return paths


def check_codes(skill_dir: Path, prefix: str) -> None:
    skill = skill_dir / "SKILL.md"
    text = _text(skill)
    if not _has_heading(text, "## Error handling"):
        return
    own = re.compile(
        rf"(?<![\w-])([EW]-{re.escape(prefix)}-[A-Z0-9]+(?:-[A-Z0-9]+)*)(?![\w-])"
    )
    any_code = re.compile(_CODE_BODY)
    lines = text.splitlines()
    start = next(i for i, ln in enumerate(lines) if ln.rstrip() == "## Error handling")
    row_lines: set[int] = set()
    table: list[str] = []
    for index in range(start + 1, len(lines)):
        if lines[index].startswith("## "):
            break
        if not lines[index].startswith("| "):
            continue
        code = _backticked(_split_row(lines[index])[0])
        if code and any_code.fullmatch(code):
            row_lines.add(index)
            if own.fullmatch(code):
                table.append(code)
    if not table:
        raise AssertionError(f"error table: no code with the prefix {prefix}")
    problems = []
    for code, count in Counter(table).items():
        if count > 1:
            problems.append(f"error table: {code} has {count} rows")
    uses: Counter[str] = Counter()
    for path in _text_files(skill_dir):
        label = _label(path, skill_dir)
        found = []
        for index, line in enumerate(_text(path).splitlines()):
            if path == skill and index in row_lines:
                continue
            found += own.findall(line)
        uses.update(found)
        for code in dict.fromkeys(found):
            if code not in table:
                problems.append(f"{label}: {code} is not in the error table")
    for code in dict.fromkeys(table):
        if not uses[code]:
            problems.append(f"error table: {code} is used nowhere outside the table")
    _fail(problems)


def _under(rel: str, prefixes: tuple[str, ...]) -> bool:
    return any(
        rel == p.rstrip("/") or rel.startswith(p.rstrip("/") + "/") for p in prefixes
    )


def check_text_rules(
    skill_dir: Path,
    command: Path,
    *,
    allow_placeholders_in: tuple[str, ...] = (),
    allow_source_paths: bool = False,
) -> None:
    problems = []
    for path in [*_text_files(skill_dir), command]:
        label = _label(path, skill_dir)
        allowed = path != command and _under(label, allow_placeholders_in)
        text = _text(path)
        for number, line in enumerate(text.splitlines(), 1):
            if _PLACEHOLDER.search(line) and not allowed:
                problems.append(f"{label}:{number}: a placeholder is left in")
            if _SOURCE_PATH in line:
                # A lookup verb counts only in the `;` clause that holds the path, so a
                # "do not edit" list whose other item says "check" is not a lookup.
                lookup = not _INSTALLED_PATH.search(line) and any(
                    _PRIMITIVE_SOURCE_PATH.search(clause)
                    and _LOOKUP_VERB.search(clause)
                    for clause in line.split(";")
                )
                if lookup or not allow_source_paths:
                    problems.append(f"{label}:{number}: a source-tree path")
            if (
                path.suffix in {".md", ".sh"}
                and _GH_CMD.search(line)
                and not _repo_scoped(line)
            ):
                problems.append(
                    f"{label}:{number}: a gh command that does not name its repository"
                )
        for line in _home_only_skill_lines(text):
            problems.append(
                f"{label}: an installed skill path without its project twin: {line}"
            )
    _fail(problems)


def check_pair(command: Path, skill_dir: Path) -> None:
    command_text = _text(command)
    skill_text = _text(skill_dir / "SKILL.md")
    problems = []
    headings = [
        ln for ln in command_text.splitlines() if ln.rstrip() == "## Activation"
    ]
    if len(headings) != 1:
        problems.append(f"command: {len(headings)} ## Activation headings, expected 1")
    activations = _SKILL_ACTIVATION_RE.findall(command_text)
    if len(activations) != 1:
        problems.append(
            f"command: {len(activations)} Skill activation lines, expected 1"
        )
    try:
        skill_data = _frontmatter(skill_text)
    except yaml.YAMLError:
        skill_data = None
    skill_name = skill_data.get("name") if isinstance(skill_data, dict) else None
    for target in sorted(skill_activation_targets(command)):
        if target != skill_name:
            problems.append(
                f"command: activates {target}, but the skill is named {skill_name}"
            )
    if re.search(r"^#+\s*Activation", skill_text, re.MULTILINE):
        problems.append(
            "SKILL.md: has an Activation heading; Activation belongs in the command"
        )
    try:
        command_data = _frontmatter(command_text)
    except yaml.YAMLError as error:
        problems.append(f"command: frontmatter is not valid YAML: {error}")
        command_data = None
    hint = command_data.get("argument-hint") if isinstance(command_data, dict) else None
    in_hint = set(_FLAG.findall(str(hint or "")))
    in_options = set()
    for row in _rows(_section(command_text, "## Options")):
        in_options.update(_FLAG.findall(row[0] if row else ""))
    for flag in sorted(in_options - in_hint):
        problems.append(
            f"command: flag {flag} is in the Options table but not in argument-hint"
        )
    for flag in sorted(in_hint - in_options):
        problems.append(
            f"command: flag {flag} is in argument-hint but not in the Options table"
        )
    _fail(problems)


def check_tests(
    repo_root: Path, skill_dir: Path, *, test_paths: tuple[Path, ...] = ()
) -> None:
    # Existence only: a filename or an import proves no behaviour, so the skill's own
    # test run (and the creator's final gates) carry the results.
    if not test_paths:
        stem = skill_dir.name.removeprefix("sc-").removesuffix("-protocol")
        stem = stem.replace("-", "_")
        test_paths = (Path("tests") / "skills" / f"test_{stem}_protocol.py",)
    problems = []
    for path in test_paths:
        if not (repo_root / path).is_file():
            problems.append(f"tests: {path.as_posix()} is missing")
    _fail(problems)
