e76dd9b83444b9ae50b5894615abcab9ee6359a2
Review one task for spec compliance.

Task brief: ## Task 3: Create the issue_criteria.py script

Create `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`: standard library only, shebang and module docstring in the style of `scripts/origin_repo.py`, `argparse` with three commands, explicit exit codes, messages to stderr that never print the issue body. It is the one implementation of the criteria grammar.

Block format written by `extract`: a marker line `<!-- sc:issue:criteria v1 issue=<N> body_sha256=<64 hex> items=<n> items_sha256=<64 hex> -->`, the heading line `## Acceptance criteria (from issue #<N>; written by script, do not edit)`, one plain bullet per item `- REQ-<N><ddd>: <item text on one line>` with a 3-digit ordinal from 001, then `<!-- /sc:issue:criteria -->`. `body_sha256` is the SHA-256 of the UTF-8 bytes of the decoded issue body with no trimming; `items_sha256` is the SHA-256 of the rendered bullet lines joined with a newline (the hash of the empty string for zero items). With zero items the block is the two marker lines only. The marker holds no letters-hyphen-digits token.

Commands:
- `extract --repo <R> --number <N> --out <path>` fetches the body once with `gh issue view <N> --repo <R> --json number,body`; `--body-file <path>` replaces the fetch in tests. It applies the extraction rules, writes the block to `--out` atomically (temporary file in the same folder, then `os.replace`), and prints one JSON line with `issue`, `items`, `body_sha256` and `dropped` (each with `text` and `reason` placeholder or duplicate). On any failure it removes an earlier `--out` file so no stale criteria survive.
- `append --criteria <file> --to <file>` verifies the criteria file first, removes every `sc:issue:criteria` block outside fenced code in the target, and writes the single block where the first one stood, or at the end of the file after one blank line; the write is atomic. It prints `{"status": "appended", "items": n, "replaced": k}`.
- `verify --document <file>` checks one block (paired markers, grammar, `items` equal to the bullet count, matching `items_sha256`) and prints `{"status": "verified", "issue": N, "items": n}`.
- Exit codes: 0 success including zero items; 2 bad arguments, unreadable input or a failed `gh` call; 3 integrity failure (count or hash mismatch, grammar error, unclosed block, more than one block in the criteria file, more than 999 items); 4 no block in the file given to `append --criteria` or `verify`. `append` refuses with exit 3 and writes nothing when the criteria file's bullets do not match its own marker.

Extraction rules, applied in order:
- Sections: a heading (`#` to `######`) or a bold line whose text, after removing `#`, `*`, a trailing colon and any parenthetical, starts with `acceptance` or equals `done when`, `definition of done`, `success criteria`, `expected behavior` or `expected behaviour` (case-insensitive). Several sections merge in document order. Only the issue body is read.
- Section end: a heading section ends at the next heading of the same or a higher level, a bold-line section at the next heading or bold line, and either ends at any sub-heading or bold line that starts with `out of scope`, `non-goals`, `follow-up` or `optional`. `<details>` blocks, fenced code (backticks or tildes; an unclosed fence runs to the end) and HTML comments are skipped. Other sub-headings are skipped: their text is neither an item nor a prefix and the items under them stay items.
- Items: each top-level list item (`-`, `*`, `+`, `N.`, `N)`) is one item with its checkbox and its bullet or number mark removed; indented continuation lines, and unindented lines that follow an item before a blank line, join it with a space; nested items fold into their parent joined with `; `; a section with no list gives one item per paragraph; whitespace collapses to one line and text is never truncated.
- Placeholders dropped when the whole text (case-insensitive, outer punctuation trimmed) is `Not known yet`, `N/A`, `TBD`, `TODO`, `_No response_` or `...`, or only an angle-bracket placeholder; a sentence that merely contains such a word is kept. Checked and unchecked boxes are treated alike.
- Duplicates (normalized: whitespace collapsed, case-folded) are dropped, first kept; ordinals stay contiguous.
- Incidental ID tokens: in each item's text, the hyphen of every token that the pattern `\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b` matches (the same pattern as reflect's `ID_REGEX`) becomes U+2011, and `items_sha256` hashes the rendered text.
- More than 999 items: no block and exit 3.

Acceptance criteria:
- The script runs as `uv run --no-project python src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py extract --body-file <file> --number 899 --out <path>` and prints the JSON line described above.
- The same body always gives the same bytes; every exit code listed is reachable; a zero-item body gives the two-line block; no output line contains the issue body.
- The script contains no `src/superclaude/` path and imports only the standard library.
Global constraints: ## Constraints

- Source of truth is `src/superclaude/`. Edit only files there (the template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` included), in `tests/`, in `plugins/superclaude/skills/sc-workflow-protocol/refs/`, in `.dev/eval-workspaces/sc-reflect/` and in `CHANGELOG.md`. The `.claude/` dev copies are made by `make sync-dev` and are never staged.
- Do not edit workflow's reflect call or Waves 0 and 2 in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (issue 898 owns them). Do not edit reflect's `SKILL.md`, `refs/report-template.md`, `src/superclaude/cli/reflect/panel_lint.py`, its contract (stays 1.9.0), rubric or parser.
- Do not build the three follow-up issues #973, #974 and #975.
- Installed primitives never name `src/superclaude/` paths: a chain step that runs the script names `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first and the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` second, and fails open with a warning.
- Python runs through `uv run`; the new script uses the standard library only.
Start sha: e76dd9b83444b9ae50b5894615abcab9ee6359a2
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
new file mode 100755
index 000000000..7fa538ec0
--- /dev/null
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
@@ -0,0 +1,593 @@
+#!/usr/bin/env python3
+"""Write a GitHub issue's acceptance criteria as one verifiable block.
+
+Standard library only. `/sc:issue --claim` runs ``extract`` and ``append`` so a
+plan made from the claim summary (or from a design document written after it)
+can cite each criterion by a stable ``REQ-<issue><ddd>`` ID. This script is the
+one implementation of the criteria grammar.
+
+Usage:
+    issue_criteria.py extract --repo <owner/repo> --number <N> --out <path>
+    issue_criteria.py extract --body-file <path> --number <N> --out <path>
+        Read the issue body once (``gh issue view`` or ``--body-file``), apply the
+        extraction rules, write the block to ``--out`` and print one JSON line:
+        ``{"issue": N, "items": n, "body_sha256": "...", "dropped": [...]}``.
+        On any failure an earlier ``--out`` file is removed, so no stale
+        criteria survive.
+    issue_criteria.py append --criteria <file> --to <file>
+        Verify the criteria file, remove every block from the target (outside
+        fenced code) and write the one block where the first stood, else at the
+        end. Prints ``{"status": "appended", "items": n, "replaced": k}``.
+    issue_criteria.py verify --document <file>
+        Check one block and print ``{"status": "verified", "issue": N, "items": n}``.
+
+Block format (plain bullets, one line each; the marker holds no ID-shaped token):
+    <!-- sc:issue:criteria v1 issue=<N> body_sha256=<hex> items=<n> items_sha256=<hex> -->
+    ## Acceptance criteria (from issue #<N>; written by script, do not edit)
+    - REQ-<N><ddd>: <item text>
+    <!-- /sc:issue:criteria -->
+With zero items the block is the two marker lines only.
+
+Exit codes (messages go to stderr and never print the issue body):
+    0  success, including zero items
+    2  bad arguments, unreadable input or a failed ``gh`` call
+    3  integrity failure: count or hash mismatch, grammar error, unclosed or
+       unpaired block, more than one block in the criteria file, more than 999 items
+    4  no block in the file given to ``append --criteria`` or ``verify``
+"""
+
+from __future__ import annotations
+
+import argparse
+import hashlib
+import json
+import os
+import re
+import subprocess
+import sys
+import tempfile
+from pathlib import Path
+
+EXIT_BAD_INPUT = 2
+EXIT_INTEGRITY = 3
+EXIT_NO_BLOCK = 4
+MAX_ITEMS = 999
+
+# Same pattern as reflect's ID_REGEX (sc-reflect-protocol refs/coverage-mapping.md).
+ID_REGEX = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")
+NB_HYPHEN = "‑"
+
+_MARKER = re.compile(
+    r"^<!-- sc:issue:criteria v1 issue=(?P<issue>[0-9]+) "
+    r"body_sha256=(?P<body>[0-9a-f]{64}) items=(?P<items>[0-9]+) "
+    r"items_sha256=(?P<hash>[0-9a-f]{64}) -->$"
+)
+_OPEN_PREFIX = "<!-- sc:issue:criteria"
+_CLOSE = "<!-- /sc:issue:criteria -->"
+_HEADING_LINE = (
+    "## Acceptance criteria (from issue #{n}; written by script, do not edit)"
+)
+
+_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
+_ATX = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.*?)[ \t]*#*[ \t]*$")
+_BOLD_LINE = re.compile(r"^ {0,3}(?:\*\*|__)(?P<t>.+?)(?:\*\*|__)[ \t]*:?[ \t]*$")
+_LIST_ITEM = re.compile(r"^(?P<indent>[ \t]*)(?:[-*+]|[0-9]+[.)])[ \t]+(?P<text>.*)$")
+_CHECKBOX = re.compile(r"^\[[ xX]\][ \t]+")
+_INLINE_COMMENT = re.compile(r"<!--.*?-->")
+
+_SECTION_EQUALS = (
+    "done when",
+    "definition of done",
+    "success criteria",
+    "expected behavior",
+    "expected behaviour",
+)
+_SECTION_END_PREFIXES = ("out of scope", "non-goals", "follow-up", "optional")
+_PLACEHOLDERS = {"not known yet", "n/a", "tbd", "todo", "no response", ""}
+
+
+class CriteriaError(Exception):
+    """A failure with the exit code the caller must return."""
+
+    def __init__(self, exit_code: int, message: str) -> None:
+        super().__init__(message)
+        self.exit_code = exit_code
+
+
+def sha256_text(text: str) -> str:
+    return hashlib.sha256(text.encode("utf-8")).hexdigest()
+
+
+# --------------------------------------------------------------------------
+# Extraction
+# --------------------------------------------------------------------------
+
+
+def _visible_lines(body: str) -> list[str]:
+    """Return the body lines with fenced code, HTML comments and <details> blanked."""
+    out: list[str] = []
+    fence: str | None = None
+    in_comment = False
+    details = 0
+    for raw in body.splitlines():
+        line = raw
+        if fence is not None:
+            match = _FENCE.match(line)
+            if (
+                match
+                and match.group(1)[0] == fence[0]
+                and len(match.group(1)) >= len(fence)
+            ):
+                fence = None
+            out.append("")
+            continue
+        if in_comment:
+            if "-->" in line:
+                in_comment = False
+                line = line.split("-->", 1)[1]
+            else:
+                out.append("")
+                continue
+        match = _FENCE.match(line)
+        if match:
+            fence = match.group(1)
+            out.append("")
+            continue
+        # A comment that opens and never closes on this line runs to a later "-->".
+        while "<!--" in line:
+            if "-->" in line.split("<!--", 1)[1]:
+                line = _INLINE_COMMENT.sub("", line, count=1)
+            else:
+                line = line.split("<!--", 1)[0]
+                in_comment = True
+                break
+        low = line.lower()
+        opens = len(re.findall(r"<details[\s>]", low))
+        closes = low.count("</details>")
+        if details or opens:
+            details = max(details + opens - closes, 0)
+            out.append("")
+            continue
+        out.append(line)
+    return out
+
+
+def _normalise_heading(text: str) -> str:
+    text = text.replace("#", "").replace("*", "").strip()
+    text = re.sub(r"\([^)]*\)", "", text)
+    text = text.strip().rstrip(":").strip()
+    return " ".join(text.split()).casefold()
+
+
+def _starts_section(norm: str) -> bool:
+    return norm.startswith("acceptance") or norm in _SECTION_EQUALS
+
+
+def _ends_section(norm: str) -> bool:
+    return norm.startswith(_SECTION_END_PREFIXES)
+
+
+def _classify(line: str) -> tuple[str, int, str] | None:
+    """Return ("heading", level, norm) or ("bold", 0, norm) or None."""
+    atx = _ATX.match(line)
+    if atx:
+        return ("heading", len(atx.group(1)), _normalise_heading(atx.group(2)))
+    bold = _BOLD_LINE.match(line)
+    if bold:
+        return ("bold", 0, _normalise_heading(bold.group("t")))
+    return None
+
+
+def _sections(lines: list[str]) -> list[list[str]]:
+    """Collect the lines of every criteria section in document order."""
+    sections: list[list[str]] = []
+    current: list[str] | None = None
+    kind = ""
+    level = 0
+    for line in lines:
+        info = _classify(line)
+        if info is None:
+            if current is not None:
+                current.append(line)
+            continue
+        what, lvl, norm = info
+        if current is not None:
+            if _ends_section(norm):
+                current = None
+            elif kind == "heading" and what == "heading" and lvl <= level:
+                current = None
+            elif kind == "bold":
+                current = None
+            else:
+                # A deeper heading or a bold line inside a heading section is a
+                # sub-heading: skipped, its items stay items of the section.
+                current.append("")
+                continue
+        if current is None and _starts_section(norm):
+            current = []
+            sections.append(current)
+            kind, level = what, lvl
+    return sections
+
+
+def _section_items(section: list[str]) -> list[str]:
+    """Turn one section into item texts (one line each, not yet normalised)."""
+    entries: list[tuple[int, str]] = []
+    for line in section:
+        match = _LIST_ITEM.match(line)
+        if match:
+            entries.append(
+                (len(match.group("indent").expandtabs(4)), match.group("text"))
+            )
+    if not entries:
+        paragraphs: list[str] = []
+        buf: list[str] = []
+        for line in section:
+            if line.strip():
+                buf.append(line.strip())
+            elif buf:
+                paragraphs.append(" ".join(buf))
+                buf = []
+        if buf:
+            paragraphs.append(" ".join(buf))
+        return paragraphs
+
+    base = min(indent for indent, _ in entries)
+    items: list[list[str]] = []
+    current: list[str] | None = None
+    blank_seen = False
+    for line in section:
+        if not line.strip():
+            blank_seen = True
+            continue
+        match = _LIST_ITEM.match(line)
+        if match:
+            indent = len(match.group("indent").expandtabs(4))
+            text = match.group("text")
+            if indent <= base:
+                current = [text]
+                items.append(current)
+            elif current is not None:
+                current.append(text)
+            blank_seen = False
+            continue
+        if current is None:
+            continue
+        indented = len(line) - len(line.lstrip()) > base
+        if blank_seen and not indented:
+            current = None
+        else:
+            current[-1] = current[-1] + " " + line.strip()
+        blank_seen = False
+    return ["; ".join(parts) for parts in items]
+
+
+def _clean(text: str) -> str:
+    text = _INLINE_COMMENT.sub("", text)
+    text = text.replace("<!--", "").replace("-->", "")
+    text = _CHECKBOX.sub("", text.strip())
+    return " ".join(text.split())
+
+
+def _is_placeholder(text: str) -> bool:
+    core = text.strip(" \t.,:;!?*_`'\"()[]").casefold()
+    if core in _PLACEHOLDERS:
+        return True
+    return re.fullmatch(r"<[^<>]*>", text.strip()) is not None
+
+
+def _neutralise(text: str) -> str:
+    return ID_REGEX.sub(lambda m: m.group(0).replace("-", NB_HYPHEN), text)
+
+
+def extract_items(body: str) -> tuple[list[str], list[dict[str, str]]]:
+    """Apply the extraction rules; return (items, dropped)."""
+    lines = _visible_lines(body)
+    items: list[str] = []
+    dropped: list[dict[str, str]] = []
+    seen: set[str] = set()
+    for section in _sections(lines):
+        for raw in _section_items(section):
+            text = _clean(raw)
+            if _is_placeholder(text):
+                dropped.append({"text": text, "reason": "placeholder"})
+                continue
+            key = " ".join(text.split()).casefold()
+            if key in seen:
+                dropped.append({"text": text, "reason": "duplicate"})
+                continue
+            seen.add(key)
+            items.append(_neutralise(text))
+    return items, dropped
+
+
+# --------------------------------------------------------------------------
+# Block rendering and checking
+# --------------------------------------------------------------------------
+
+
+def render_block(number: int, body_hash: str, items: list[str]) -> str:
+    if len(items) > MAX_ITEMS:
+        raise CriteriaError(
+            EXIT_INTEGRITY, f"{len(items)} criteria found; the limit is {MAX_ITEMS}"
+        )
+    bullets = [f"- REQ-{number}{i:03d}: {text}" for i, text in enumerate(items, 1)]
+    marker = (
+        f"<!-- sc:issue:criteria v1 issue={number} body_sha256={body_hash} "
+        f"items={len(items)} items_sha256={sha256_text(chr(10).join(bullets))} -->"
+    )
+    lines = [marker]
+    if bullets:
+        lines.append(_HEADING_LINE.format(n=number))
+        lines.extend(bullets)
+    lines.append(_CLOSE)
+    return "\n".join(lines) + "\n"
+
+
+def find_blocks(lines: list[str]) -> list[tuple[int, int]]:
+    """Return (start, end) line indexes of every block outside fenced code."""
+    blocks: list[tuple[int, int]] = []
+    fence: str | None = None
+    start: int | None = None
+    for index, line in enumerate(lines):
+        if start is None:
+            match = _FENCE.match(line)
+            if fence is not None:
+                if (
+                    match
+                    and match.group(1)[0] == fence[0]
+                    and len(match.group(1)) >= len(fence)
+                ):
+                    fence = None
+                continue
+            if match:
+                fence = match.group(1)
+                continue
+        if fence is not None:
+            continue
+        stripped = line.rstrip("\r\n")
+        if stripped.startswith(_OPEN_PREFIX):
+            if start is not None:
+                raise CriteriaError(
+                    EXIT_INTEGRITY, "a criteria block opens inside another block"
+                )
+            start = index
+        elif stripped == _CLOSE:
+            if start is None:
+                raise CriteriaError(
+                    EXIT_INTEGRITY, "a criteria block closes without opening"
+                )
+            blocks.append((start, index))
+            start = None
+    if start is not None:
+        raise CriteriaError(EXIT_INTEGRITY, "a criteria block is not closed")
+    return blocks
+
+
+def check_block(block_lines: list[str]) -> dict[str, int | str]:
+    """Verify one block (marker .. closing marker); return its fields."""
+    lines = [line.rstrip("\r\n") for line in block_lines]
+    marker = _MARKER.match(lines[0])
+    if not marker:
+        raise CriteriaError(EXIT_INTEGRITY, "the block marker line is malformed")
+    number = int(marker.group("issue"))
+    count = int(marker.group("items"))
+    inner = lines[1:-1]
+    bullets: list[str] = []
+    saw_heading = False
+    for line in inner:
+        if not line.strip():
+            continue
+        if line == _HEADING_LINE.format(n=number) and not saw_heading and not bullets:
+            saw_heading = True
+            continue
+        expected = f"- REQ-{number}{len(bullets) + 1:03d}: "
+        if line.startswith(expected) and line[len(expected) :].strip():
+            bullets.append(line)
+            continue
+        raise CriteriaError(
+            EXIT_INTEGRITY, "the block holds a line outside the grammar"
+        )
+    if len(bullets) != count:
+        raise CriteriaError(
+            EXIT_INTEGRITY,
+            f"the marker says {count} items, the block has {len(bullets)}",
+        )
+    if count > MAX_ITEMS:
+        raise CriteriaError(EXIT_INTEGRITY, "more than 999 items")
+    if count == 0 and saw_heading:
+        raise CriteriaError(EXIT_INTEGRITY, "a block with zero items holds a heading")
+    if count and not saw_heading:
+        raise CriteriaError(EXIT_INTEGRITY, "the block heading line is missing")
+    if sha256_text("\n".join(bullets)) != marker.group("hash"):
+        raise CriteriaError(EXIT_INTEGRITY, "items_sha256 does not match the bullets")
+    return {"issue": number, "items": count}
+
+
+def _read_text(path: Path) -> str:
+    try:
+        return path.read_bytes().decode("utf-8")
+    except (OSError, UnicodeDecodeError) as exc:
+        raise CriteriaError(EXIT_BAD_INPUT, f"cannot read {path}: {exc}") from exc
+
+
+def _single_block(path: Path) -> tuple[list[str], dict[str, int | str]]:
+    lines = _read_text(path).splitlines(keepends=True)
+    blocks = find_blocks(lines)
+    if not blocks:
+        raise CriteriaError(EXIT_NO_BLOCK, f"no criteria block in {path}")
+    if len(blocks) > 1:
+        raise CriteriaError(
+            EXIT_INTEGRITY, f"{len(blocks)} criteria blocks in {path}; one expected"
+        )
+    start, end = blocks[0]
+    block = lines[start : end + 1]
+    return block, check_block(block)
+
+
+def _atomic_write(path: Path, text: str) -> None:
+    directory = path.parent if str(path.parent) else Path(".")
+    try:
+        directory.mkdir(parents=True, exist_ok=True)
+        handle, temp = tempfile.mkstemp(
+            dir=directory, prefix=f".{path.name}.", suffix=".tmp"
+        )
+        try:
+            with os.fdopen(handle, "w", encoding="utf-8", newline="") as stream:
+                stream.write(text)
+            os.replace(temp, path)
+        except BaseException:
+            Path(temp).unlink(missing_ok=True)
+            raise
+    except OSError as exc:
+        raise CriteriaError(EXIT_BAD_INPUT, f"cannot write {path}: {exc}") from exc
+
+
+# --------------------------------------------------------------------------
+# Commands
+# --------------------------------------------------------------------------
+
+
+def _fetch_body(repo: str, number: int) -> str:
+    try:
+        result = subprocess.run(
+            [
+                "gh",
+                "issue",
+                "view",
+                str(number),
+                "--repo",
+                repo,
+                "--json",
+                "number,body",
+            ],
+            capture_output=True,
+            text=True,
+            check=False,
+        )
+    except OSError as exc:
+        raise CriteriaError(EXIT_BAD_INPUT, f"gh could not run: {exc}") from exc
+    if result.returncode != 0:
+        raise CriteriaError(
+            EXIT_BAD_INPUT, f"gh issue view failed (exit {result.returncode})"
+        )
+    try:
+        data = json.loads(result.stdout)
+        body = data.get("body") or ""
+        if data.get("number") != number or not isinstance(body, str):
+            raise ValueError("unexpected gh answer")
+    except (ValueError, AttributeError) as exc:
+        raise CriteriaError(EXIT_BAD_INPUT, "gh returned an unreadable answer") from exc
+    return body
+
+
+def cmd_extract(args: argparse.Namespace) -> int:
+    out = Path(args.out)
+    try:
+        if args.number < 1:
+            raise CriteriaError(EXIT_BAD_INPUT, "--number must be a positive integer")
+        if args.body_file:
+            body = _read_text(Path(args.body_file))
+        elif args.repo:
+            body = _fetch_body(args.repo, args.number)
+        else:
+            raise CriteriaError(EXIT_BAD_INPUT, "extract needs --repo or --body-file")
+        items, dropped = extract_items(body)
+        block = render_block(args.number, sha256_text(body), items)
+        _atomic_write(out, block)
+    except CriteriaError:
+        try:
+            out.unlink(missing_ok=True)
+        except OSError:
+            pass  # shortcut: an --out that cannot be removed (a directory) keeps its error exit
+        raise
+    print(
+        json.dumps(
+            {
+                "issue": args.number,
+                "items": len(items),
+                "body_sha256": sha256_text(body),
+                "dropped": dropped,
+            },
+            ensure_ascii=False,
+        )
+    )
+    return 0
+
+
+def cmd_append(args: argparse.Namespace) -> int:
+    block, fields = _single_block(Path(args.criteria))
+    target = Path(args.to)
+    lines = _read_text(target).splitlines(keepends=True)
+    blocks = find_blocks(lines)
+    new_block = [line.rstrip("\r\n") + "\n" for line in block]
+    if blocks:
+        first = blocks[0][0]
+        kept: list[str] = []
+        for index, line in enumerate(lines):
+            if any(start <= index <= end for start, end in blocks):
+                if index == first:
+                    kept.extend(new_block)
+                continue
+            kept.append(line)
+        result = kept
+    else:
+        result = list(lines)
+        if result and not result[-1].endswith("\n"):
+            result[-1] += "\n"
+        if result and result[-1].strip():
+            result.append("\n")
+        result.extend(new_block)
+    _atomic_write(target, "".join(result))
+    print(
+        json.dumps(
+            {"status": "appended", "items": fields["items"], "replaced": len(blocks)}
+        )
+    )
+    return 0
+
+
+def cmd_verify(args: argparse.Namespace) -> int:
+    _, fields = _single_block(Path(args.document))
+    print(
+        json.dumps(
+            {"status": "verified", "issue": fields["issue"], "items": fields["items"]}
+        )
+    )
+    return 0
+
+
+def build_parser() -> argparse.ArgumentParser:
+    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
+    sub = parser.add_subparsers(dest="command", required=True)
+    extract = sub.add_parser("extract", help="write the criteria block of an issue")
+    extract.add_argument(
+        "--repo", help="owner/repo of the issue (not with --body-file)"
+    )
+    extract.add_argument(
+        "--body-file", help="read the issue body from this file instead of gh"
+    )
+    extract.add_argument("--number", type=int, required=True, help="issue number")
+    extract.add_argument("--out", required=True, help="file to write the block to")
+    extract.set_defaults(func=cmd_extract)
+    append = sub.add_parser("append", help="place a criteria block into a document")
+    append.add_argument("--criteria", required=True, help="file written by extract")
+    append.add_argument("--to", required=True, help="document that receives the block")
+    append.set_defaults(func=cmd_append)
+    verify = sub.add_parser("verify", help="check the criteria block of a document")
+    verify.add_argument("--document", required=True)
+    verify.set_defaults(func=cmd_verify)
+    return parser
+
+
+def main(argv: list[str] | None = None) -> int:
+    args = build_parser().parse_args(argv)
+    try:
+        return args.func(args)
+    except CriteriaError as exc:
+        print(f"E-CRITERIA-{exc.exit_code}: {exc}", file=sys.stderr)
+        return exc.exit_code
+
+
+if __name__ == "__main__":
+    sys.exit(main())

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:34:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-899
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-899
call codegraph only when index_state: fresh, never to widen scope
Q2b: new standalone script; no existing symbol changed (planned dependents: the inventory test of test_issue_protocol.py, Task 5).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
index 5eb58c427..7fa538ec0 100755
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
@@ -484,6 +484,8 @@ def _fetch_body(repo: str, number: int) -> str:
 def cmd_extract(args: argparse.Namespace) -> int:
     out = Path(args.out)
     try:
+        if args.number < 1:
+            raise CriteriaError(EXIT_BAD_INPUT, "--number must be a positive integer")
         if args.body_file:
             body = _read_text(Path(args.body_file))
         elif args.repo:
@@ -494,7 +496,10 @@ def cmd_extract(args: argparse.Namespace) -> int:
         block = render_block(args.number, sha256_text(body), items)
         _atomic_write(out, block)
     except CriteriaError:
-        out.unlink(missing_ok=True)
+        try:
+            out.unlink(missing_ok=True)
+        except OSError:
+            pass  # shortcut: an --out that cannot be removed (a directory) keeps its error exit
         raise
     print(
         json.dumps(
@@ -577,12 +582,6 @@ def build_parser() -> argparse.ArgumentParser:
 
 def main(argv: list[str] | None = None) -> int:
     args = build_parser().parse_args(argv)
-    if args.command == "extract" and args.number < 1:
-        print("E-CRITERIA-ARGS: --number must be a positive integer", file=sys.stderr)
-        return EXIT_BAD_INPUT
-    if args.command == "extract" and args.repo and args.body_file:
-        print("E-CRITERIA-ARGS: --body-file replaces --repo; pass one", file=sys.stderr)
-        return EXIT_BAD_INPUT
     try:
         return args.func(args)
     except CriteriaError as exc:
Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:580-585 anchor="On any failure it removes an earlier `--out` file so no stale criteria survive" chk=y,n,n,n family=stale-out fix=Move the --number and --repo/--body-file checks into cmd_extract so they run inside the try that unlinks --out; catch OSError on the unlink: argument checks in main() return before the unlink, so an old --out file survives --number 0; an --out that is a directory gives a traceback and exit 1.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:51:EXIT_BAD_INPUT = 2
src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:411:        raise CriteriaError(EXIT_BAD_INPUT, f"cannot read {path}: {exc}") from exc
src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:440:            Path(temp).unlink(missing_ok=True)
src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:443:        raise CriteriaError(EXIT_BAD_INPUT, f"cannot write {path}: {exc}") from exc
src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:469:        raise CriteriaError(EXIT_BAD_INPUT, f"gh could not run: {exc}") from exc
src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:472:            EXIT_BAD_INPUT, f"gh issue view failed (exit {result.returncode})"
src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:480:        raise CriteriaError(EXIT_BAD_INPUT, "gh returned an unreadable answer") from exc
src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:487:        if args.number < 1:
src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:488:            raise CriteriaError(EXIT_BAD_INPUT, "--number must be a positive integer")
src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:492:            body = _fetch_body(args.repo, args.number)
src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:494:            raise CriteriaError(EXIT_BAD_INPUT, "extract needs --repo or --body-file")
src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:496:        block = render_block(args.number, sha256_text(body), items)
src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:500:            out.unlink(missing_ok=True)
src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:507:                "issue": args.number,

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
