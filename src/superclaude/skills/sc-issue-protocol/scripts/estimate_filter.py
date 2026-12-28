#!/usr/bin/env python3
"""Build the facts file of the /sc:issue estimate job and set the active-run pointer.

Standard library only, Python 3.10, deterministic, no model, no network, no git.
Wave 4 of the claim runs this script before it spawns the estimate agent. The
agent reads the file this script writes and the definitions file, and nothing
else, so the filter is what keeps the first complexity guess, the hours and the
earlier claim comments away from the estimate (design sections 5.2 to 5.4;
requirements FR-39, FR-40, FR-43).

Usage:
    estimate_filter.py --issue <issue.json> --scout <scout.md> --run <run-id>
            --claim-folder <D> --root <repo root> [--registry <registry json>]
            [--definitions <refs/estimate.md path>]
        Write ``<D>/estimate/<run-id>/input.md``, write the active-run pointer
        ``<root>/.dev/estimate-active-run.json`` and print one JSON line:
        ``{"status": "ok", "input": "<abs path>", "output": "<abs path>",
        "kept_lines": n, "masked_lines": n, "dropped_comments": n,
        "pointer": "<abs path>", "replaced_pointer": null | "<run id>"}``
        ``output`` is the path of the run's ``output.md``, which the estimate
        agent writes; this script never creates it.

Files read, and nothing else: the file named by ``--issue``, the file named by
``--scout``, the file named by ``--registry`` (only its ``ignore`` list) and,
to report ``replaced_pointer``, the pointer file this script itself writes. The
``--definitions`` file is only named in the pointer, never read. An earlier
run's files, a label, a story file and an analysis report are never read.

Issue JSON (the object of the claim's issue lookup): only ``title``, ``body``
and the ``body`` of each entry of ``comments`` are read. Labels, assignees,
author, state, the Complexity issue field and every other key are never
looked at, so changing one of them cannot change the output.

Rules (the pattern list is ``MASK_PATTERNS``):
    * Every comment whose body contains ``<!-- sc:issue:claim -->`` or
      ``<!-- sc:issue:accuracy-check -->`` is dropped whole. The remaining
      comments are kept and numbered ``### Comment <k>``, k counting the kept
      comments only, so a dropped comment never changes another one's number.
    * The title, the body lines and the comment lines are masked line by line:
      a line that matches one pattern of ``MASK_PATTERNS`` is replaced whole by
      the constant text ``[masked line]``. The text is constant so that a
      change in the content of a masked line (a different figure, a different
      complexity word) never changes the file (FR-39). The body's
      ``Effort Estimate (hours)`` and ``Complexity`` lines are always masked.
    * The list is closed and pinned by fixtures. It masks a line that STATES a
      value: a labelled field (``Complexity:``, ``Effort estimate (hours):``,
      ``Size:``) also when the label is wrapped in backticks or quotes
      (```Complexity`: complex``, ``"estimated": "complex"``), a key-style line
      whose snake_case key names complexity, effort or estimate and has a value
      (``effort_estimate_hours: 12``), a number of hours, also with a qualifier
      (``36 man-hours``, ``36 person hours``, ``36 working hours``,
      ``12 staff hours``), a T-shirt size, a story point figure, a
      rating verb with a complexity word (``rated "complex"``), the create
      template name that carries the depth (``issue-feature-simple``). A line
      that only talks about the topic ("the hours figure is written with no
      breakdown") is kept: masking every line with the word ``effort`` would
      remove the requirement lines of an issue about estimation. ``16-hour
      line``, ``16-hour cut``, ``16-hour decision`` and the like name the
      launch rule, not an estimate, and are kept.
    * Residual risk, accepted in the requirements (O-21): free prose that no
      pattern matches, such as a value written across two lines or a duration
      in days without an estimate word, passes through.
    * Facts kept from the scout report: from the ``Merged pull requests since
      creation`` table the PR number, title, merge date and changed paths, from
      the ``Commits on the default branch since creation`` table the commit
      and its changed paths (a commit with no path left is dropped). Paths under
      ``.dev/`` or ``.claude/`` and paths that start with an entry of the
      registry's ``ignore`` list are dropped. The registry is ``--registry``, else
      the file at the ``registry_path`` of the constants block of the definitions
      file (the one the classifier reads); with no readable registry the two
      defaults still apply. A PR title that matches a mask pattern is
      replaced by ``[masked line]``. The ``### First guesses`` block, from its
      heading to the next heading, is cut before any parsing and is never read.

input.md layout (fixed):
    # <title>
    ## Issue body        the body lines, each masked or kept
    ## Comments          ``### Comment <k>`` and its lines, per kept comment
    ## Merged pull requests    ``- #<number> | <title> | <merge date> | <paths>``
    ## Commits           ``- <sha> | <paths>``
An empty section holds ``(none)``. The run identifier is not in the file, so the
same inputs give the same bytes under any run identifier.

Pointer file ``<root>/.dev/estimate-active-run.json`` (sorted keys, 2-space
indent): ``run_id``, ``input`` (absolute path of ``input.md``), ``output``
(absolute path of the run's ``output.md``), ``definitions`` (absolute path of
the definitions file: ``--definitions``, else ``refs/estimate.md`` next to this
script's folder) and ``root`` (absolute path of the repository root). The guard
hook of the estimate agent reads it. There is ONE active estimate run per
checkout in phase 1: a second run overwrites the pointer and its output reports
the run it replaced as ``replaced_pointer`` (``"unknown"`` when the old pointer
could not be read). No other run's files are touched or deleted. The filter
writes no table path anywhere (FR-19): the estimate agent's inputs are
``input.md`` and the definitions file only.

Result and exit codes:
    0  ``{"status": "ok", ...}`` or ``{"status": "failed", "cause": "..."}``;
       every data problem (a missing or unreadable file, invalid JSON, a root
       that is not a folder, a write error) is a ``failed`` result and writes
       no ``input.md``
    2  a bad invocation (argparse): a missing or unknown option, or a run
       identifier that is not a safe folder name
"""

from __future__ import annotations

import argparse
import json
import os
import posixpath
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import atomic_file  # noqa: E402
from estimate_lookup import constants_spans  # noqa: E402

MASK_TEXT = "[masked line]"
CLAIM_MARKER = "<!-- sc:issue:claim -->"
ACCURACY_MARKER = "<!-- sc:issue:accuracy-check -->"
DEFAULT_IGNORE = (".dev/", ".claude/")
POINTER_NAME = ".dev/estimate-active-run.json"
RUN_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")

# A line starts with list, quote, table, heading, bold or numbering marks, or a
# label wrapped in backticks or quotes (`Complexity`: x, "complexity": "x").
_QUOTES = r"`'\"“”‘’"
_LEAD = r"^[\s>|*_#+\-\d.)(" + _QUOTES + r"]*"
# "36 man-hours", "36 person hours", "36 working hours", "12 staff hours"
_HOURS_QUALIFIER = r"(?:(?:man|person|working|staff)[ -])?"
_FIELD = (
    r"(?:complexity|effort|estimates?|estimated|size|sizing|story[ -]points?"
    r"|t-?shirt(?:[ -]size)?|hours?)\b"
)
_TSHIRT = r"(?:xxs|xs|s|m|l|xl|xxl|xxxl)"
_COMPLEXITY_WORD = r"(?:simple|medium|complex)"
_LAUNCH_RULE_NOUN = (
    r"(?:launch|line|cut|cutoff|cut-off|boundary|threshold|rule|clause|limit"
    r"|decision|routing)"
)

# The closed list of mask patterns, matched case-insensitively unless a pattern
# says otherwise. Each entry is pinned by a fixture in
# tests/skills/test_issue_estimate_filter.py; add a fixture with every change.
MASK_PATTERNS = (
    # 0. the body's "Effort Estimate (hours)" line, always
    re.compile(_LEAD + r"effort\s+estimate\s*\(hours\)", re.IGNORECASE),
    # 1. a line that starts with the word Complexity, always
    re.compile(_LEAD + r"complexity\b", re.IGNORECASE),
    # 2. a labelled field: "Complexity / size:", "Effort estimate:", "Size |"
    re.compile(
        _LEAD
        + _FIELD
        + r"(?:\s*(?:(?:/|&|,|and|or)\s*)?"
        + _FIELD
        + r"|\s*\([^)\n]{0,24}\))*[*_\s"
        + _QUOTES
        + r"]*[:|=]",
        re.IGNORECASE,
    ),
    # 2b. a key-style line whose snake_case key names complexity, effort or
    # estimate and has a value: "effort_estimate_hours: 12"
    re.compile(
        _LEAD
        + r"(?:[a-z0-9]+_)*(?:complexity|effort|estimates?|estimated)"
        + r"(?:_[a-z0-9]+)*["
        + _QUOTES
        + r"]*\s*[:=]\s*\S",
        re.IGNORECASE,
    ),
    # 3. a heading that names effort, estimate, complexity, size or hours
    re.compile(
        r"^\s*#{1,6}\s+[^\n]*\b(?:effort|estimates?|estimated|complexity|size"
        r"|hours?|story points?|t-?shirt)\b",
        re.IGNORECASE,
    ),
    # 4. a number of hours: "8 hours", "2.5h", "4-8 hrs", "a 12-hour task",
    # "36 man-hours", "36 person hours"
    re.compile(
        r"\b\d+(?:[.,]\d+)?\s*" + _HOURS_QUALIFIER + r"(?:hours?|hrs?|h)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b\d+(?:[.,]\d+)?-hours?\b(?!\s*/|\s+" + _LAUNCH_RULE_NOUN + r"\b)",
        re.IGNORECASE,
    ),
    # 5. a duration next to an effort or estimate word: "estimated 3 days"
    re.compile(
        r"\b(?:effort|estimates?|estimated|takes?|took|will take)\b[^\n]{0,25}?"
        r"\b\d+(?:[.,]\d+)?\s*[- ]?(?:days?|weeks?|minutes?|mins?|months?"
        r"|sprints?)\b",
        re.IGNORECASE,
    ),
    # 6. a T-shirt size: the word, "Complex / L", "size M", a bare XL
    re.compile(r"\bt-?shirt\b", re.IGNORECASE),
    re.compile(r"\b" + _COMPLEXITY_WORD + r"\s*/\s*" + _TSHIRT + r"\b", re.IGNORECASE),
    re.compile(
        r"\bsize[ds]?\s*(?:[:=/-]|is|of|as)?\s*" + _TSHIRT + r"\b", re.IGNORECASE
    ),
    re.compile(r"\b(?:XXS|XS|XL|XXL|XXXL)\b"),
    # 7. story points
    re.compile(r"\bstory[ -]points?\b", re.IGNORECASE),
    re.compile(r"\b\d+(?:[.,]\d+)?\s*(?:pts?|points?)\b", re.IGNORECASE),
    # 8. a rating verb with a complexity word: rated "complex"
    re.compile(
        r"\b(?:rated|rating|rates|sized|classified\s+as|labell?ed|judged)\b"
        r"[^\n]{0,40}?\b" + _COMPLEXITY_WORD + r"\b",
        re.IGNORECASE,
    ),
    # 9. "complexity is medium", "complexity: low"
    re.compile(
        r"\bcomplexity\b\s*(?:level|rating|class|word)?\s*(?:is|was|=|:|of|->|→)"
        r"\s*[\"'`*“]*(?:simple|medium|complex|low|moderate|high|trivial"
        r"|small|large)\b",
        re.IGNORECASE,
    ),
    # 10. "this is a complex feature"
    re.compile(
        r"\b(?:is|as|be|was)\s+(?:an?\s+)?"
        + _COMPLEXITY_WORD
        + r"\s+(?:issue|feature|bug|task|change|claim)\b",
        re.IGNORECASE,
    ),
    # 11. the create template name carries the depth: issue-feature-simple
    re.compile(r"\bissue-(?:feature|bug)-(?:simple|complex)\b", re.IGNORECASE),
)

_HEADING = re.compile(r"^#{1,6}\s")
_FIRST_GUESSES = re.compile(r"^#{1,6}\s*First guesses\b", re.IGNORECASE)
_PR_SECTION = re.compile(r"^#{2,3}\s+Merged pull requests\b", re.IGNORECASE)
_COMMIT_SECTION = re.compile(r"^#{2,3}\s+Commits\b", re.IGNORECASE)
_SEPARATOR_CELL = re.compile(r"^:?-{3,}:?$")
_CELL_SPLIT = re.compile(r"(?<!\\)\|")
_SHA = re.compile(r"\b[0-9a-f]{7,40}\b", re.IGNORECASE)
_LINES = re.compile(r"\r\n|\r|\n")


def is_masked(line: str) -> bool:
    """True when one pattern of ``MASK_PATTERNS`` matches the line."""
    return any(pattern.search(line) for pattern in MASK_PATTERNS)


def filter_text(text: str) -> tuple[list[str], int, int]:
    """Mask a text line by line; return the lines, the kept and masked counts.

    Blank lines stay (runs collapse to one, edges are trimmed) and are not
    counted. A kept line has its trailing white space removed.
    """
    lines: list[str] = []
    kept = masked = 0
    for raw in _LINES.split(text):
        line = raw.rstrip()
        if not line.strip():
            if lines and lines[-1] != "":
                lines.append("")
            continue
        if is_masked(line):
            lines.append(MASK_TEXT)
            masked += 1
        else:
            lines.append(line)
            kept += 1
    while lines and lines[-1] == "":
        lines.pop()
    return lines, kept, masked


def defuse(lines: list[str]) -> list[str]:
    """A backslash before issue text that would read as a section built from the scout."""
    return [
        "\\" + line
        if _PR_SECTION.match(line.lstrip()) or _COMMIT_SECTION.match(line.lstrip())
        else line
        for line in lines
    ]


def is_marked(body: str) -> bool:
    return CLAIM_MARKER in body or ACCURACY_MARKER in body


def cut_first_guesses(text: str) -> list[str]:
    """The scout lines without the First guesses block (heading to next heading)."""
    kept: list[str] = []
    skipping = False
    for line in _LINES.split(text):
        if _FIRST_GUESSES.match(line):
            skipping = True
            continue
        if skipping and _HEADING.match(line):
            skipping = False
        if not skipping:
            kept.append(line)
    return kept


def _cells(line: str) -> list[str] | None:
    """The cells of a table data row, or None for other lines and the header."""
    stripped = line.strip()
    if not stripped.startswith("|"):
        return None
    cells = [c.strip() for c in _CELL_SPLIT.split(stripped.strip("|"))]
    if all(_SEPARATOR_CELL.match(c) for c in cells if c):
        return None
    return cells


def clean_paths(cell: str, ignore: tuple[str, ...]) -> list[str]:
    """The changed paths of a table cell with the ignored ones dropped."""
    spans = re.findall(r"`([^`]+)`", cell)
    if spans:
        found = [s.strip() for s in spans]
    else:
        found = [p.strip() for p in cell.split(",") if p.strip()]
        found = [p for p in found if not re.search(r"\s", p)]
    paths: list[str] = []
    for path in found:
        # Test the normalized path, so `src/x/../../.dev/y` is the ignored `.dev/y`.
        shown = posixpath.normpath(path) + ("/" if path.endswith("/") else "")
        if shown in (".", "./") or any(shown.startswith(prefix) for prefix in ignore):
            continue
        if path not in paths:
            paths.append(path)
    return paths


def parse_scout(
    text: str, ignore: tuple[str, ...]
) -> tuple[list[tuple[str, str, str, list[str]]], list[tuple[str, list[str]]]]:
    """Return the PR facts and the commit facts of a scout report."""
    prs: list[tuple[str, str, str, list[str]]] = []
    commits: list[tuple[str, list[str]]] = []
    section = None
    for line in cut_first_guesses(text):
        if _HEADING.match(line):
            if _PR_SECTION.match(line):
                section = "pr"
            elif _COMMIT_SECTION.match(line):
                section = "commit"
            else:
                section = None
            continue
        cells = _cells(line)
        if cells is None or section is None:
            continue
        if section == "pr":
            number = re.search(r"#(\d+)", cells[0])
            if number is None or len(cells) < 2:
                continue
            title = " ".join(cells[1].split())
            merged = cells[2] if len(cells) > 2 else ""
            files = ", ".join(cells[3:])
            prs.append((number.group(1), title, merged, clean_paths(files, ignore)))
        else:
            shas = _SHA.findall(cells[0])
            paths = clean_paths(", ".join(cells[1:]), ignore)
            if paths:
                commits.extend((sha, paths) for sha in shas)
    return prs, commits


def _section(lines: list[str]) -> str:
    return "\n".join(lines) if lines else "(none)"


def build_input(
    issue: dict, scout_text: str, ignore: tuple[str, ...]
) -> tuple[str, dict]:
    """Return the text of input.md and its counts."""
    kept = masked = dropped = 0
    title = " ".join(str(issue.get("title") or "").split())
    if not title:
        title = "(no title)"
    elif is_masked(title):
        title = MASK_TEXT
        masked += 1
    body_lines, k, m = filter_text(str(issue.get("body") or ""))
    kept += k
    masked += m
    comment_blocks: list[str] = []
    for comment in issue.get("comments") or []:
        body = comment.get("body") if isinstance(comment, dict) else None
        if not isinstance(body, str):
            continue
        if is_marked(body):
            dropped += 1
            continue
        lines, k, m = filter_text(body)
        if not lines:
            continue
        kept += k
        masked += m
        number = len(comment_blocks) + 1
        comment_blocks.append(f"### Comment {number}\n\n" + "\n".join(defuse(lines)))
    prs, commits = parse_scout(scout_text, ignore)
    pr_lines = []
    for number, pr_title, merged, paths in prs:
        if is_masked(pr_title):
            pr_title = MASK_TEXT
            masked += 1
        shown = ", ".join(paths) if paths else "none"
        pr_lines.append(f"- #{number} | {pr_title} | {merged} | {shown}")
    commit_lines = [f"- {sha} | {', '.join(paths)}" for sha, paths in commits]
    blocks = [
        f"# {title}",
        "## Issue body\n\n" + _section(defuse(body_lines)),
        "## Comments\n\n" + ("\n\n".join(comment_blocks) or "(none)"),
        "## Merged pull requests\n\n" + _section(pr_lines),
        "## Commits\n\n" + _section(commit_lines),
    ]
    stats = {"kept_lines": kept, "masked_lines": masked, "dropped_comments": dropped}
    return "\n\n".join(blocks) + "\n", stats


def _dev_unfetched(path) -> bool:
    """True when ``path``, as given or with links followed, lies in a ``.dev``
    submodule that is not fetched (issue 1442)."""
    for here in (Path(os.path.abspath(path)), Path(os.path.realpath(path))):
        for folder in (here, *here.parents):
            modules = folder.parent / ".gitmodules"
            if (
                folder.name == ".dev"
                and not (folder / ".git").exists()
                and modules.is_file()
            ):
                try:
                    if ".dev" in modules.read_text("utf-8").split():
                        return True
                except (OSError, UnicodeDecodeError):
                    pass
    return False


def _failed(cause: str) -> dict:
    return {"status": "failed", "cause": cause}


def _read_json(path: str, what: str) -> tuple[object, str | None]:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8")), None
    except OSError as error:
        return None, f"cannot read {what} {path}: {error.strerror or error}"
    except ValueError as error:
        return None, f"{what} {path} is not valid JSON: {error}"


def read_ignore(path: str | None) -> tuple[str, ...]:
    """The defaults plus the ``ignore`` list of a readable registry."""
    ignore = list(DEFAULT_IGNORE)
    if not path:
        return tuple(ignore)
    data, problem = _read_json(path, "registry")
    listed = data.get("ignore") if isinstance(data, dict) and not problem else None
    if isinstance(listed, list):
        for item in listed:
            if isinstance(item, str) and item.strip() and item not in ignore:
                ignore.append(item)
    return tuple(ignore)


def read_previous_run(pointer: Path) -> str | None:
    """The run id of an existing pointer, ``unknown`` when it is unreadable."""
    if not pointer.is_file():
        return None
    try:
        run_id = json.loads(pointer.read_text(encoding="utf-8")).get("run_id")
    except (OSError, ValueError, AttributeError):
        return "unknown"
    return run_id if isinstance(run_id, str) and run_id else "unknown"


def default_definitions() -> Path:
    return Path(__file__).resolve().parent.parent / "refs" / "estimate.md"


def registry_from_constants(definitions: Path, root: Path) -> str | None:
    """The registry file named by the ``registry_path`` of the constants block, in ``root``.

    The classifier resolves its registry the same way, so the filter and the classifier
    drop the same paths. None when the block, the path or the file is missing.
    """
    try:
        text = Path(definitions).read_text(encoding="utf-8")
    except (OSError, ValueError):
        return None
    blocks = [value for _, value in constants_spans(text.splitlines(keepends=True))]
    one = len(blocks) == 1 and isinstance(blocks[0], dict)
    path = blocks[0].get("registry_path") if one else None
    if not isinstance(path, str) or not path.strip():
        return None
    registry = root / path
    return str(registry) if registry.is_file() else None


def execute(args: argparse.Namespace) -> dict:
    issue, problem = _read_json(args.issue, "issue JSON")
    if problem:
        return _failed(problem)
    if not isinstance(issue, dict):
        return _failed(f"issue JSON {args.issue} is not an object")
    for field in ("title", "body"):
        if issue.get(field) is not None and not isinstance(issue[field], str):
            return _failed(f"issue JSON field {field} is not text")
    if issue.get("comments") is not None and not isinstance(issue["comments"], list):
        return _failed("issue JSON field comments is not a list")
    try:
        scout_text = Path(args.scout).read_text(encoding="utf-8")
    except (OSError, ValueError) as error:
        detail = getattr(error, "strerror", None) or error
        return _failed(f"cannot read scout file {args.scout}: {detail}")
    root = Path(args.root).resolve()
    if not root.is_dir():
        return _failed(f"root {args.root} is not a folder")
    definitions = (
        Path(args.definitions).resolve() if args.definitions else default_definitions()
    )
    # no --registry: the registry the classifier uses, from the constants block
    registry = args.registry or registry_from_constants(definitions, root)
    text, stats = build_input(issue, scout_text, read_ignore(registry))
    run_folder = Path(args.claim_folder).resolve() / "estimate" / args.run
    input_path = run_folder / "input.md"
    output_path = run_folder / "output.md"
    pointer = root / POINTER_NAME
    replaced = read_previous_run(pointer)
    record = {
        "run_id": args.run,
        "input": str(input_path),
        "output": str(output_path),
        "definitions": str(definitions),
        "root": str(root),
    }
    for target in (run_folder, pointer):
        if _dev_unfetched(target):
            return _failed(
                f"cannot write {target}: .dev is a submodule that is not fetched"
            )
    wrote_input = False
    try:
        run_folder.mkdir(parents=True, exist_ok=True)
        atomic_file.write_text(input_path, text)
        wrote_input = True
        pointer.parent.mkdir(parents=True, exist_ok=True)
        atomic_file.write_text(
            pointer, json.dumps(record, indent=2, sort_keys=True) + "\n"
        )
    except OSError as error:
        if wrote_input:  # an earlier run's input stays when this one wrote nothing
            input_path.unlink(missing_ok=True)
        return _failed(f"cannot write {error.filename}: {error.strerror or error}")
    return {
        "status": "ok",
        "input": str(input_path),
        "output": str(output_path),
        **stats,
        "pointer": str(pointer),
        "replaced_pointer": replaced,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--issue", required=True, metavar="ISSUE_JSON")
    parser.add_argument("--scout", required=True, metavar="SCOUT_MD")
    parser.add_argument("--run", required=True, metavar="RUN_ID")
    parser.add_argument("--claim-folder", required=True, metavar="D")
    parser.add_argument("--root", required=True, metavar="REPO_ROOT")
    parser.add_argument("--registry", default=None, metavar="REGISTRY_JSON")
    parser.add_argument("--definitions", default=None, metavar="ESTIMATE_MD")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not RUN_ID.match(args.run):
        parser.error(f"--run {args.run!r} is not a safe folder name")
    print(json.dumps(execute(args), sort_keys=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
