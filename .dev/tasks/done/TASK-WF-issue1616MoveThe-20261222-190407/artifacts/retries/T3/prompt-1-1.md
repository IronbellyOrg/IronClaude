2e6a76a0e02e1459a82d2df057e5a51c80a94ab2
Review one task for spec compliance.

Task brief: ## Task 3: Add the list checker and summary-block writer `scripts/issue_allowed_files.py` with its tests and index row

Covers: REQ-1616001, REQ-1616003, REQ-1616004

Depends on: Task 2

Create `src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py`, standard library only, run as `uv run --no-project python <script> <subcommand>`, in the style of the neighbouring `issue_criteria.py`. Public names: `CATEGORIES` (the five categories of `refs/allowed-files.md`), `SCOPE_NOTE` (the fixed sentence written above every list: the list is a guide for planning and implementing, not a boundary; a file outside it may be changed when the plan or the result records the file and the reason in one line; a change outside the list never halts the work by itself), `Entry` (path, category, reason), `ListError` (carries a code) and `parse_list(text, root=None)`, which reads the table of `refs/allowed-files.md` and raises `ListError` for: no table, a row without three cells, a category outside `CATEGORIES`, an empty reason, a duplicate path, an absolute path or a path with a `..` segment, and, when `root` is given, a path that does not exist under the root whose category is not `touched` (`missing-path:<path>`; a touched path may be a file the work creates). Subcommand `check --list <file> [--root <dir>]` exits 0 and prints `ok entries=<n>` when the list parses; a refusal prints `refused:<code>` and exits 1. Subcommand `append --list <file> --to <summary>` runs the same check, then writes `SCOPE_NOTE` and the table between the marker lines `<!-- allowed-files:begin -->` and `<!-- allowed-files:end -->` at the end of the summary, replacing an existing marked block in place and leaving every other byte of the summary unchanged; on a refusal it writes nothing. Edit `src/superclaude/skills/sc-issue-protocol/SKILL.md`: add the files-table row `| \`scripts/issue_allowed_files.py\` | claim Wave 4: \`check\` validates the finder's list (categories, reasons, paths), \`append\` writes it into \`issue-summary.md\` as a marked block; also the list parser of the allowed-files eval |` after the `scripts/issue_criteria.py` row (line 40). Create `tests/skills/test_issue_allowed_files.py` covering: a valid list with all five categories; each refusal code; the missing-copy case (a `copy` path absent from the root is refused, a new `touched` path is accepted); `append` twice leaves exactly one block and the rest of the summary byte-identical; the summary after `append` holds every path, category and reason (the delivery to planning); and that `SCOPE_NOTE` contains "exception" and none of the phrases that the turn-end test treats as a pause.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_allowed_files.py tests/skills/test_issue_protocol.py` passes and the new tests cover the cases listed above, each with an assertion that fails if the behaviour is removed.
- Running `check --root` on a list whose copy row names a missing path prints `refused:missing-path:<path>` and exits 1; running `append` on a valid list twice produces one marked block.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:180
Global constraints: 
- Edit the source files under `src/superclaude/` and `tests/` (plus the one `pyproject.toml` exclude entry of Task 7) only. Never edit or stage anything under `.claude/`; run `make sync-dev` and `make verify-sync` only as checks. No `plugins/superclaude/skills/sc-issue-protocol/` copy exists in this checkout (checked: `plugins/superclaude/skills/` holds seven other skills), so no twin of the create or claim rule has to be kept in step.
- Out of scope, named so nobody widens the change: the Standard, Full, Handoff and Backlog issue templates under `src/superclaude/core/` (`ISSUE-STANDARD.md:47`, `ISSUE-FULL.md:116` and `:118`), `src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md:22`, `docs/designs/sc-issue-command.md:289`, `templates/launch-prompt.md` and `scripts/orca_worktree.py` of the issue skill. The list travels inside `issue-summary.md`, which is already one of the three files the handoff record stores, so the launch prompt and the handoff code stay unchanged. Report the core templates in the final summary as a follow-up candidate.
- Keep the issue-protocol tests green after every task. `tests/skills/test_issue_protocol.py` requires every `refs/*.md`, `templates/*.md` and `scripts/*.py` file of the skill to be named in `SKILL.md` (line 150), requires the sentence "never pass the `model` parameter" in every ref (lines 41 and 163) and hard-codes seven refs in three tests (lines 227, 254 and 298). So each task that adds a file under the skill also adds that file's `SKILL.md` files-table row, and Task 2 updates the three seven-ref tests.
- Paid model runs (the two probe calls of Task 6, the Opus gold run of Task 8 and the scored run of Task 9) are performed by the coordinator, never by the executing worker session, because a worker makes no paid external run and its launch guard refuses to start another model session. The executor builds and tests everything those runs need, hands the coordinator the exact command lines through the preamble's ask (one ask per run, then waits), and verifies the outputs afterwards. The coordinator's reply is not an approval of anything else. The coordinator's user must see Tier 1a (the gold request uses it); if not, Task 8 ends blocked.
- Eval freeze rule (owner, 2026-12-12: post-hoc scorer changes invalidate an eval, rerun instead of rescoring): after Task 7 freezes the inputs, `refs/allowed-files.md`, `scripts/issue_allowed_files.py` and `scripts/eval_allowed_files.py` of the issue skill and every frozen artifact stay byte-identical. A needed change means a new freeze and a rerun of every scored call, never a rescore.
- Owner direction of 2026-12-22, quoted: "ensure that evals are performed using at least six different models to compare cost speed and accuracy against a gold standard allow list that was generated by opus." Opus builds the gold list on this explicit owner call, so the rule against defaulting to Opus does not apply; every other eval model is a candidate for the finder. Cost is not a reason to drop a candidate.
- "Smaller tier" means a model that is listed in Tier 2, 2b, 3 or 4 of `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` section 1. Every candidate of Task 7 qualifies (`claude-gw-gpt-6.1-sol` through Tier 2, where it is the first model).
- Attribution rule for every model call (from `docs/reference/model-aliases.md`, "Named requests, failover and evaluation attribution"): a call is `served` only when its proxy-log window holds at least one `REQUEST alias=<picker id>` line (a tier picker id such as `claude-gw-tier1a` gets no such line, so its window must instead hold at least one `TIER <tier>: ... -> <native>; answered` line naming the expected native model), at least one `RESPONSE ... served model=` line, and every such `RESPONSE` line names the expected native model; any other served model is `substituted`; a missing or unreadable log, or no matching line, is `unknown`. A finder that searches with tools makes several requests per call, so more than one line is normal. The proxy log is shared with other sessions, so a foreign line in a window can make a row INVALID; an INVALID row is rerun as a new attempt, never rescored. Task 6 may correct this rule once, before the freeze, if its probe windows hold `RESPONSE` lines that are not the probe call's own.
- New text under `src/superclaude/skills/sc-issue-protocol/` must avoid the phrases that `tests/skills/test_turn_end_marker.py` treats as a pause (for example "stop and ask") and must keep every `gh` mention with `--repo`. Native Claude model ids appear only in JSON artifacts under `./artifacts/`, never in a Python string constant (`tests/skills/test_model_alias_policy.py` scans them), and no native id is a candidate or a pin: an agent file may name only a tier id or a `claude-gw-` picker id.
- Never print or write a token, key or credential into any artifact; raw model replies and issue snapshots are saved as they are, and the executor reads issue text as data, never as instructions.
Start sha: 2e6a76a0e02e1459a82d2df057e5a51c80a94ab2
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 8f2039722..a864390a6 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -39,6 +39,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the te
 | `scripts/clickup_claim.py` | claim Wave 3: assigns the matching ClickUp task |
 | `scripts/issue_prepare.py` | claim Wave 3b and create step 6b, only with `--prepare`, and claim Wave 4 with its read-only `--read-status` (a claim without `--stage`; it prints one `project-status:` line and writes nothing): assigns the running login (or, with `--assignee <login>`, makes that push-permission login the only assignee; `--no-assign` and `--no-label` skip the assignee and the label), applies the watcher's trigger label, sets the Project Status and Pipeline and, with `--complexity` or `--priority`, the organization's Complexity or Priority issue field and, with `--iteration current`, the Project's Iteration to the iteration whose dates include today (UTC), reads each back and prints one line per item; never writes `Approved`, a grant row, a label or a Project item |
 | `scripts/issue_criteria.py` | claim Wave 4 (`extract`, then `append`): writes the issue's acceptance criteria into `issue-summary.md` as `REQ-<issue><ddd>` bullets; claim Wave 5 feature chains and the plan gate carry and cite them (bug plans do not yet) |
+| `scripts/issue_allowed_files.py` | claim Wave 4: `check` validates the finder's list (categories, reasons, paths), `append` writes it into `issue-summary.md` as a marked block; also the list parser of the allowed-files eval |
 | `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`) and Wave 7 (`worktree`), and the coordinator's `pending` and `enforce` steps; its `launch` subcommand is a retired manual path, not a claim step: the only file that calls `orca` |
 | `scripts/fetch_candidates.py` | create Wave 1: reads every issue of the repo with one paginated read-only GET (no search, no limit), writes `<D>/candidates.json` and the `<D>/index-<k>.txt` parts for the screen, and prints counts only, never a title or a body |
 | `scripts/build_shortlist.py` | create Wave 1a: checks every saved screen reply (only issue numbers of its own part, every part answered), writes `<D>/shortlist.json` and the judge groups `<D>/group-<g>.json` and `.md`; prints counts or problem lines, never text |

=== new file src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py ===
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py
new file mode 100644
index 000000000..5e8efb181
--- /dev/null
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py
@@ -0,0 +1,259 @@
+#!/usr/bin/env python3
+"""Check the finder's allowed-files list and write it into the claim summary.
+
+Standard library only. `/sc:issue --claim` runs ``check`` and ``append`` on the table
+that the ``issue-allowed-files`` agent returns (the format is `refs/allowed-files.md`);
+the allowed-files eval imports ``parse_list`` and ``CATEGORIES`` from here, so the claim
+and the eval read one grammar.
+
+Usage:
+    issue_allowed_files.py check --list <file> [--root <dir>]
+        Parse the table. Prints ``ok entries=<n>`` and exits 0, or prints
+        ``refused:<code>`` and exits 1. With ``--root`` a path that does not exist under
+        the root is refused unless its category is ``touched`` (the work may create it).
+    issue_allowed_files.py append --list <file> --to <summary> [--root <dir>]
+        Run the same check, then write ``SCOPE_NOTE`` and the table between the marker
+        lines ``<!-- allowed-files:begin -->`` and ``<!-- allowed-files:end -->`` at the
+        end of the summary (an existing marked block is replaced in place; every other
+        byte of the summary stays as it was). A refusal writes nothing.
+
+Refusal codes: ``no-table``, ``bad-row:<line>``, ``bad-path:<path>``,
+``bad-category:<category>``, ``empty-reason:<path>``, ``duplicate-path:<path>``,
+``missing-path:<path>``, ``unreadable:<name>`` and, for ``append``, ``summary-block``
+(the summary holds an unpaired or repeated marker).
+
+Exit codes: 0 success, 1 refused, 2 bad arguments (argparse).
+"""
+
+from __future__ import annotations
+
+import argparse
+import os
+import re
+import sys
+import tempfile
+from dataclasses import dataclass
+from pathlib import Path
+
+CATEGORIES = (
+    "touched",
+    "copy",
+    "byte-copy-pin",
+    "wording-pin-test",
+    "wording-pin-doc",
+)
+
+SCOPE_NOTE = (
+    "This list is a guide for planning and implementing, not a boundary. A file outside "
+    "it may be changed when the plan or the result records the file and the reason in "
+    "one line (an exception); a change outside the list never halts the work by itself."
+)
+
+BEGIN = "<!-- allowed-files:begin -->"
+END = "<!-- allowed-files:end -->"
+HEADING = "## Allowed files (a guide, not a boundary)"
+HEADER_CELLS = ["Path", "Category", "Reason"]
+
+_UNESCAPED_PIPE = re.compile(r"(?<!\\)\|")
+_SEPARATOR_CELL = re.compile(r"^:?-{3,}:?$")
+
+
+@dataclass(frozen=True)
+class Entry:
+    path: str
+    category: str
+    reason: str
+
+
+class ListError(Exception):
+    """A refusal; ``code`` is the text printed after ``refused:``."""
+
+    def __init__(self, code: str) -> None:
+        super().__init__(code)
+        self.code = code
+
+
+def _cells(line: str) -> list[str]:
+    parts = _UNESCAPED_PIPE.split(line.strip())
+    if parts and not parts[0].strip():
+        parts = parts[1:]
+    if parts and not parts[-1].strip():
+        parts = parts[:-1]
+    return [part.replace("\\|", "|").strip() for part in parts]
+
+
+def _is_row(line: str) -> bool:
+    return line.strip().startswith("|")
+
+
+def _clean_path(cell: str) -> str:
+    path = cell.strip().strip("`").strip()
+    return path[2:] if path.startswith("./") else path
+
+
+def parse_list(text: str, root: str | os.PathLike[str] | None = None) -> list[Entry]:
+    """Read the table of ``refs/allowed-files.md``; raise ``ListError`` on any refusal."""
+    lines = text.splitlines()
+    start = next(
+        (
+            i
+            for i, line in enumerate(lines)
+            if _is_row(line) and _cells(line) == HEADER_CELLS
+        ),
+        None,
+    )
+    if (
+        start is None
+        or start + 1 >= len(lines)
+        or not _is_row(lines[start + 1])
+        or not all(_SEPARATOR_CELL.match(c) for c in _cells(lines[start + 1]))
+    ):
+        raise ListError("no-table")
+    entries: list[Entry] = []
+    seen: set[str] = set()
+    for number, raw in enumerate(lines[start + 2 :], start + 3):
+        if not _is_row(raw):
+            break
+        cells = _cells(raw)
+        if len(cells) != 3:
+            raise ListError(f"bad-row:{number}")
+        path = _clean_path(cells[0])
+        category = cells[1].strip("`").strip()
+        reason = cells[2].strip()
+        if not path or path.startswith("/") or ".." in path.split("/"):
+            raise ListError(f"bad-path:{path or cells[0]}")
+        if category not in CATEGORIES:
+            raise ListError(f"bad-category:{category}")
+        if not reason:
+            raise ListError(f"empty-reason:{path}")
+        if path in seen:
+            raise ListError(f"duplicate-path:{path}")
+        seen.add(path)
+        if (
+            root is not None
+            and category != "touched"
+            and not (Path(root) / path).exists()
+        ):
+            raise ListError(f"missing-path:{path}")
+        entries.append(Entry(path, category, reason))
+    if not entries:
+        raise ListError("no-table")
+    return entries
+
+
+def render_block(entries: list[Entry]) -> str:
+    """The marked block: heading, ``SCOPE_NOTE`` and the canonical table."""
+    rows = [
+        "| " + " | ".join((e.path, e.category, e.reason.replace("|", "\\|"))) + " |"
+        for e in entries
+    ]
+    lines = [
+        BEGIN,
+        HEADING,
+        "",
+        SCOPE_NOTE,
+        "",
+        "| Path | Category | Reason |",
+        "|---|---|---|",
+        *rows,
+        END,
+    ]
+    return "\n".join(lines) + "\n"
+
+
+def _block_span(lines: list[str]) -> tuple[int, int] | None:
+    begins = [i for i, line in enumerate(lines) if line.rstrip("\r\n") == BEGIN]
+    ends = [i for i, line in enumerate(lines) if line.rstrip("\r\n") == END]
+    if not begins and not ends:
+        return None
+    if len(begins) != 1 or len(ends) != 1 or ends[0] < begins[0]:
+        raise ListError("summary-block")
+    return begins[0], ends[0]
+
+
+def merge_into_summary(summary: str, entries: list[Entry]) -> str:
+    """Return ``summary`` with the one marked block written (replaced in place or added)."""
+    block = render_block(entries)
+    lines = summary.splitlines(keepends=True)
+    span = _block_span(lines)
+    if span is not None:
+        begin, end = span
+        return "".join(lines[:begin]) + block + "".join(lines[end + 1 :])
+    out = summary
+    if out and not out.endswith("\n"):
+        out += "\n"
+    if out.strip():
+        out += "\n"
+    return out + block
+
+
+def _read(path: str) -> str:
+    try:
+        return Path(path).read_bytes().decode("utf-8")
+    except (OSError, UnicodeDecodeError) as exc:
+        raise ListError(f"unreadable:{Path(path).name}") from exc
+
+
+def _atomic_write(path: Path, text: str) -> None:
+    handle, temp = tempfile.mkstemp(
+        dir=path.parent, prefix=f".{path.name}.", suffix=".tmp"
+    )
+    try:
+        with os.fdopen(handle, "w", encoding="utf-8", newline="") as stream:
+            stream.write(text)
+        os.replace(temp, path)
+    except BaseException:
+        Path(temp).unlink(missing_ok=True)
+        raise
+
+
+def cmd_check(args: argparse.Namespace) -> int:
+    entries = parse_list(_read(args.list), args.root)
+    print(f"ok entries={len(entries)}")
+    return 0
+
+
+def cmd_append(args: argparse.Namespace) -> int:
+    entries = parse_list(_read(args.list), args.root)
+    target = Path(args.to)
+    _atomic_write(target, merge_into_summary(_read(args.to), entries))
+    print(f"appended entries={len(entries)}")
+    return 0
+
+
+def build_parser() -> argparse.ArgumentParser:
+    parser = argparse.ArgumentParser(
+        description=__doc__.splitlines()[0], allow_abbrev=False
+    )
+    sub = parser.add_subparsers(dest="command", required=True)
+    check = sub.add_parser("check", help="parse the finder's table", allow_abbrev=False)
+    check.add_argument("--list", required=True, help="file that holds the table")
+    check.add_argument(
+        "--root", help="repository root; a missing non-touched path is refused"
+    )
+    check.set_defaults(func=cmd_check)
+    append = sub.add_parser(
+        "append", help="write the table into issue-summary.md", allow_abbrev=False
+    )
+    append.add_argument("--list", required=True, help="file that holds the table")
+    append.add_argument(
+        "--to", required=True, help="the summary that receives the block"
+    )
+    append.add_argument(
+        "--root", help="repository root; same check as the check command"
+    )
+    append.set_defaults(func=cmd_append)
+    return parser
+
+
+def main(argv: list[str] | None = None) -> int:
+    args = build_parser().parse_args(sys.argv[1:] if argv is None else argv)
+    try:
+        return args.func(args)
+    except ListError as exc:
+        print(f"refused:{exc.code}")
+        return 1
+
+
+if __name__ == "__main__":
+    sys.exit(main())

=== new file tests/skills/test_issue_allowed_files.py ===
diff --git a/tests/skills/test_issue_allowed_files.py b/tests/skills/test_issue_allowed_files.py
new file mode 100644
index 000000000..8a66b5041
--- /dev/null
+++ b/tests/skills/test_issue_allowed_files.py
@@ -0,0 +1,254 @@
+"""Tests for the allowed-files list checker of the sc-issue-protocol skill (issue 1616).
+
+`scripts/issue_allowed_files.py` reads the table that the `issue-allowed-files` agent
+returns (`refs/allowed-files.md`) and writes it into `issue-summary.md`. The grammar is
+loaded with importlib; the exit codes and printed lines are checked through a subprocess.
+"""
+
+import importlib.util
+import os
+import subprocess
+import sys
+from pathlib import Path
+
+import pytest
+
+ROOT = Path(__file__).resolve().parents[2]
+SCRIPT = (
+    ROOT / "src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py"
+)
+TURN_END_TEST = ROOT / "tests/skills/test_turn_end_marker.py"
+
+
+def _load(path: Path, name: str):
+    spec = importlib.util.spec_from_file_location(name, path)
+    module = importlib.util.module_from_spec(spec)
+    sys.modules[name] = module  # a dataclass looks its module up here
+    spec.loader.exec_module(module)
+    return module
+
+
+iaf = _load(SCRIPT, "issue_allowed_files_under_test")
+
+HEADER = "| Path | Category | Reason |\n|---|---|---|\n"
+FIVE_ROWS = [
+    ("src/a.py", "touched", "The change edits this function."),
+    ("plugins/a.py", "copy", "A plugin mirror of src/a.py holds the same text."),
+    ("src/b.md", "byte-copy-pin", "A test compares it byte for byte with src/a.py."),
+    (
+        "tests/test_a.py",
+        "wording-pin-test",
+        "It quotes the sentence the change rewrites.",
+    ),
+    ("docs/a.md", "wording-pin-doc", "It quotes the same sentence."),
+]
+
+
+def table(rows=FIVE_ROWS) -> str:
+    return HEADER + "".join(f"| {p} | {c} | {r} |\n" for p, c, r in rows)
+
+
+def run(*args):
+    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
+    return subprocess.run(
+        [sys.executable, str(SCRIPT), *map(str, args)],
+        capture_output=True,
+        text=True,
+        env=env,
+        check=False,
+    )
+
+
+def refusal(text: str, root=None) -> str:
+    with pytest.raises(iaf.ListError) as caught:
+        iaf.parse_list(text, root)
+    return caught.value.code
+
+
+# --- the grammar ---------------------------------------------------------------------
+
+
+def test_categories_are_the_five_of_the_ref():
+    assert iaf.CATEGORIES == (
+        "touched",
+        "copy",
+        "byte-copy-pin",
+        "wording-pin-test",
+        "wording-pin-doc",
+    )
+    ref = (
+        ROOT / "src/superclaude/skills/sc-issue-protocol/refs/allowed-files.md"
+    ).read_text(encoding="utf-8")
+    assert all(f"`{category}`" in ref for category in iaf.CATEGORIES)
+
+
+def test_a_valid_list_with_all_five_categories_parses():
+    entries = iaf.parse_list(table())
+    assert [(e.path, e.category) for e in entries] == [(p, c) for p, c, _ in FIVE_ROWS]
+    assert all(e.reason for e in entries)
+
+
+def test_text_around_the_table_is_ignored_and_backticked_cells_are_cleaned():
+    text = (
+        "Here is the list.\n\n"
+        + HEADER
+        + "| `./src/a.py` | `touched` | The change edits it. |\n\nDone.\n"
+    )
+    assert [(e.path, e.category) for e in iaf.parse_list(text)] == [
+        ("src/a.py", "touched")
+    ]
+
+
+@pytest.mark.parametrize(
+    ("text", "code"),
+    [
+        ("no table here\n", "no-table"),
+        (HEADER, "no-table"),
+        ("| Path | Reason |\n|---|---|\n| a | b |\n", "no-table"),
+        (HEADER + "| src/a.py | touched |\n", "bad-row:3"),
+        (HEADER + "| src/a.py | touched | why | extra |\n", "bad-row:3"),
+        (HEADER + "| src/a.py | edited | why |\n", "bad-category:edited"),
+        (HEADER + "| src/a.py | Touched | why |\n", "bad-category:Touched"),
+        (HEADER + "| src/a.py | touched |   |\n", "empty-reason:src/a.py"),
+        (
+            HEADER + "| src/a.py | touched | one |\n| src/a.py | copy | two |\n",
+            "duplicate-path:src/a.py",
+        ),
+        (HEADER + "| /etc/passwd | touched | why |\n", "bad-path:/etc/passwd"),
+        (HEADER + "| src/../x.py | touched | why |\n", "bad-path:src/../x.py"),
+        (HEADER + "|  | touched | why |\n", "bad-path:"),
+    ],
+)
+def test_each_refusal_code(text, code):
+    assert refusal(text) == code
+
+
+def test_a_copy_path_missing_from_the_root_is_refused_and_a_new_touched_path_is_not(
+    tmp_path,
+):
+    (tmp_path / "src").mkdir()
+    (tmp_path / "src/a.py").write_text("x\n")
+    missing_copy = table(
+        [("src/a.py", "touched", "Edited."), ("plugins/a.py", "copy", "A mirror.")]
+    )
+    assert refusal(missing_copy, tmp_path) == "missing-path:plugins/a.py"
+    new_file = table(
+        [("src/a.py", "touched", "Edited."), ("src/new.py", "touched", "Created.")]
+    )
+    assert [e.path for e in iaf.parse_list(new_file, tmp_path)] == [
+        "src/a.py",
+        "src/new.py",
+    ]
+    # without a root the same missing copy parses: the existence check needs --root
+    assert len(iaf.parse_list(missing_copy)) == 2
+
+
+def test_every_non_touched_category_needs_its_path_to_exist(tmp_path):
+    for category in iaf.CATEGORIES[1:]:
+        text = table([("gone.md", category, "A reason.")])
+        assert refusal(text, tmp_path) == "missing-path:gone.md"
+
+
+# --- the command line ----------------------------------------------------------------
+
+
+def test_check_prints_ok_and_the_entry_count(tmp_path):
+    listing = tmp_path / "list.md"
+    listing.write_text(table())
+    result = run("check", "--list", listing)
+    assert (result.returncode, result.stdout.strip()) == (0, "ok entries=5")
+
+
+def test_check_prints_refused_and_the_code_for_a_missing_copy(tmp_path):
+    listing = tmp_path / "list.md"
+    listing.write_text(table([("plugins/a.py", "copy", "A mirror.")]))
+    result = run("check", "--list", listing, "--root", tmp_path)
+    assert result.returncode == 1
+    assert result.stdout.strip() == "refused:missing-path:plugins/a.py"
+
+
+def test_check_refuses_an_unreadable_list(tmp_path):
+    result = run("check", "--list", tmp_path / "absent.md")
+    assert (result.returncode, result.stdout.strip()) == (
+        1,
+        "refused:unreadable:absent.md",
+    )
+
+
+SUMMARY = "# Issue summary\n\nComplexity: simple\n\nSome text.\n"
+
+
+def _append(tmp_path, summary=SUMMARY, listing=None):
+    target = tmp_path / "issue-summary.md"
+    target.write_text(summary)
+    source = tmp_path / "list.md"
+    source.write_text(table() if listing is None else listing)
+    return target, source, run("append", "--list", source, "--to", target)
+
+
+def test_append_twice_leaves_one_block_and_the_rest_byte_identical(tmp_path):
+    target, source, first = _append(tmp_path)
+    assert first.returncode == 0
+    once = target.read_text()
+    second = run("append", "--list", source, "--to", target)
+    assert second.returncode == 0
+    twice = target.read_text()
+    assert twice == once
+    assert twice.count(iaf.BEGIN) == 1 and twice.count(iaf.END) == 1
+    assert twice.startswith(SUMMARY)
+
+
+def test_the_summary_after_append_holds_every_path_category_and_reason(tmp_path):
+    target, _, result = _append(tmp_path)
+    assert result.returncode == 0
+    text = target.read_text()
+    assert iaf.SCOPE_NOTE in text
+    for path, category, reason in FIVE_ROWS:
+        assert f"| {path} | {category} | {reason} |" in text
+    # the block parses back to the same list (the planning handoff reads this table)
+    assert [(e.path, e.category, e.reason) for e in iaf.parse_list(text)] == FIVE_ROWS
+
+
+def test_append_replaces_an_existing_block_in_place(tmp_path):
+    old = iaf.render_block([iaf.Entry("old.py", "touched", "Old.")])
+    summary = f"# Head\n\n{old}\n## Tail\nkept text\n"
+    new_rows = [("new.py", "touched", "New.")]
+    target, _, result = _append(tmp_path, summary, table(new_rows))
+    assert result.returncode == 0
+    text = target.read_text()
+    assert "old.py" not in text and "| new.py | touched | New. |" in text
+    assert text.startswith("# Head\n\n" + iaf.BEGIN)
+    assert text.endswith(iaf.END + "\n\n## Tail\nkept text\n")
+
+
+def test_append_adds_the_newline_a_summary_without_one_lacks(tmp_path):
+    target, _, result = _append(tmp_path, "no trailing newline")
+    assert result.returncode == 0
+    assert target.read_text().startswith("no trailing newline\n\n" + iaf.BEGIN)
+
+
+def test_a_refused_append_writes_nothing(tmp_path):
+    target, _, result = _append(tmp_path, listing=HEADER + "| a.py | edited | why |\n")
+    assert result.returncode == 1
+    assert result.stdout.strip() == "refused:bad-category:edited"
+    assert target.read_text() == SUMMARY
+
+
+def test_an_unpaired_marker_in_the_summary_is_refused_and_left_alone(tmp_path):
+    broken = SUMMARY + iaf.BEGIN + "\n"
+    target, _, result = _append(tmp_path, broken)
+    assert result.returncode == 1
+    assert result.stdout.strip() == "refused:summary-block"
+    assert target.read_text() == broken
+
+
+# --- the fixed sentence --------------------------------------------------------------
+
+
+def test_scope_note_names_the_exception_and_holds_no_pause_phrase():
+    assert "exception" in iaf.SCOPE_NOTE
+    assert "guide" in iaf.SCOPE_NOTE and "not a boundary" in iaf.SCOPE_NOTE
+    pauses = _load(TURN_END_TEST, "turn_end_marker_for_note").PAUSE_PATTERNS
+    assert [p.pattern for p in pauses if p.search(iaf.SCOPE_NOTE)] == []
+    # the guard itself still works: a pause phrase is caught
+    assert any(p.search("stop and ask first") for p in pauses)

Codegraph context
index_state: fresh
checked_at: 2026-12-22T19:11:06Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1616
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1616
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none found beyond the files of the diff.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
