f0d7d0cdab82f3a50ec64513e16dc5aeb5294be3
Review one task for spec compliance.

Task brief: ## Task 8: Write `estimate_lookup.py` with `validate-breakdown`

Depends on: Task 6

Create `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` (stdlib only, Python 3.10, header and docstring modelled on `scripts/origin_repo.py:1-30`; no network, no git) with the entry point and the `validate-breakdown --in <run output>` subcommand of design section 4: output JSON `{valid, pieces, total, cause}`; at least one piece, every piece a finite positive decimal (FR-17); `Total` computed with `decimal.Decimal` so that 4.4 + 5.7 + 5.3 + 0.6 is exactly 16 (FR-18); the piece grammar of design section 3.5 (`- <id> | <kind> | <hours> hours | <predicted paths, comma separated> | <text>` then `- Total: <hours> hours`); a non-zero exit only for a bad invocation, every data problem is a result (FR-25). Name the script in the "Files of this skill" table of `src/superclaude/skills/sc-issue-protocol/SKILL.md` (`SKILL.md:24-50`), because `test_every_named_path_exists_and_every_file_is_named` requires every file under `scripts/` to be named there. Tests in `tests/skills/test_issue_estimate_lookup.py` load the script by path as `tests/skills/test_issue_repo_resolution.py:15-21` does.

Acceptance criteria:
- T8.AC1: Tests pass for a valid breakdown, the exact sum 4.4 + 5.7 + 5.3 + 0.6 equal to 16, a `Total:` line that differs from the sum of the pieces (reported as `valid: false`, never scaled: FR-19), a missing `Total`, a negative or zero or non-numeric hours value, an empty list of pieces, a piece with no predicted paths, and a duplicated id.
- T8.AC2: No data problem raises: each gives `valid: false` with a named `cause` and exit code 0, while an unknown subcommand exits non-zero.
- T8.AC3: The script contains none of the forbidden write verbs of `tests/skills/test_worker_contract.py:1894-1897` and no `src/superclaude/` path; `tests/skills/test_issue_protocol.py` and `test_worker_contract.py` still pass; `make sync-dev`, `make verify-sync` and the `grep -rn 'src/superclaude'` check pass.
Global constraints: ## Constraints

- This plan builds design phase P1 only. The design is the file `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (sections 2 to 9, build steps 4 to 7 of its section 8), written on the requirements in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (FR-1 to FR-71, O-1 to O-21). The evidence it rests on is in `.dev/estimation/evidence/` and in the snapshot `.dev/estimation/dataset/4ee616f7a807/`. Clay's approval to build (his message of 30 Nov 2026, relayed by the supervising session) satisfies requirement FR-66 for the work named here.
- Phase 2 (the switch commit: flip `phase` to 2, move the new definitions into the launch inputs, remove the guess from the accuracy worker, change the 16-hour cutoff text and every restated copy of it, edit `tests/skills/test_issue_protocol.py:878-927`) is deferred on purpose, not dropped. Its design precondition is that issue 772 has merged, and issue 772 is open (read-only read of `IronbellyOrg/IronClaude` on 1 Dec 2026); it also needs Clay's approval of a before-and-after route table (FR-48). Phase 3 (adoption) needs prospective shadow records that do not exist yet. Task 18 records both as blocked, with what unblocks each.
- Clay's two requirements hold in every task that touches a figure or a line of output. Projected time varies with complexity: the lookup is per class (issue type plus the structural complexity word) and carries the class step ratios. The projection allows for human reply wait, interruptions and downtime, measured separately: the three components stay apart everywhere, and the standard allowance and its form are owner values stored as `null` in the constants block of `refs/estimate.md` (never chosen by the build, changeable by Clay without a code change). These two requirements are met in the structure and shown working on fixtures that set the owner values. Under the shipped constants every class is thin (FR-23), so no figure is produced; the evidence does not show projected time growing with complexity for every issue type (the Bug class `complex` has a lower median than the class `medium`, ratio 0.669, thin, in `.dev/estimation/dataset/4ee616f7a807/table-report.md`). No task may say otherwise.
- No value that Clay owns is chosen: idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound, standard allowance and its form. Each is stored as `null` or as a labelled illustration.
- Everything a claim runs is a stdlib-only script in the skill folder, called as `uv run --no-project python "<skill base>/scripts/<name>.py"`. Installed primitives (files under `src/superclaude/skills`, `agents`, `commands`, `core`, `hooks`) never name a `src/superclaude/...` path; the new files must pass the existing checks `tests/skills/test_issue_protocol.py:972-983` and `tests/skills/test_worker_contract.py:1886-1948` (no write verbs such as `git add`, `git commit`, `git push`, `gh pr` or `gh api` in new text files of the skill or agent folders). Every task that changes a file under `src/superclaude/` ends with `make sync-dev`, `make verify-sync` and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, whose hits are checked against the allowed list of the repository `CLAUDE.md`.
- Python only through `uv run`. Edit under `src/superclaude/` and `tests/`; never stage `.claude/` contents (only `.claude/settings.json` is tracked). New package code under `src/superclaude/cli/estimate/` and new tests must pass `make lint` (ruff rules E, F, I, N, W, TID, line length 88, Python 3.10 target).
- The table and every new document hold public-repository data only; non-public repositories contribute counts only; `.dev/estimation/local/` is never committed. The folder `.dev/estimation/` is untracked today and its tests and documents are committed with the pull request (everything except `local/`, `shadow/` and `dataset/*/raw/`, which Task 1 sets in `.dev/estimation/.gitignore`; the manifest of the raw pages, `dataset/4af79006e845/raw-manifest.json`, is committed too, and the committed derived records, the snapshot `dataset/4ee616f7a807/` and the non-raw files of `dataset/4af79006e845/`, are not ignored); every test that reads data kept only on this host (`local/`, `raw/`) skips when that data is absent; every check that "nothing changed" compares file hashes or `git status --porcelain`, never `git diff --stat`, which cannot see untracked files.
- A test that pins unchanged text pins literals written in the test, never the text of an earlier commit (`git show HEAD:` is green only until the commit).
- Work stays on the feature branch `clayphi/issue-721`. Nothing merges and nothing goes to `master` or `integration`; `SuperClaude-Org/SuperClaude_Framework` is never touched; the Orca link flags `--issue` and `--pr` are never passed for this repository. The pull request is opened later by `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`. `.dev/tasks/` is always staged (`git add .dev/tasks`); no task commits.
Start sha: f0d7d0cdab82f3a50ec64513e16dc5aeb5294be3
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 27d033f78..9b6f16876 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -32,6 +32,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the `I
 | `refs/tiers.md` | before the first worker spawn of either mode: tier map, pinning rule, `E-TIER-UNAVAILABLE` |
 | `refs/estimate.md` | claim Wave 4, the estimate job (phase 1, shadow): the definitions of subsystem, complexity and time basis, the summary-line channel rules, the Phases and Shadow records sections and the machine-read constants block |
 | `scripts/origin_repo.py` | Wave 0 of both modes: prints `owner/repo` from `origin`; with `--claim` also checks the claim argument against it |
+| `scripts/estimate_lookup.py` | claim Wave 4, the estimate job: `validate-breakdown --in <run output>` checks the estimate agent's pieces and totals them exactly (JSON `{valid, pieces, total, cause}`); later subcommands are added here |
 | `scripts/clickup_claim.py` | claim Wave 3: assigns the matching ClickUp task |
 | `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`), Wave 7 (`worktree`) and Wave 8 (`launch`): the only file that calls `orca` |
 | `templates/scout-report.md` | `scout.md` (both modes) |
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
new file mode 100644
index 000000000..fa69b166f
--- /dev/null
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
@@ -0,0 +1,228 @@
+#!/usr/bin/env python3
+"""Check and total the estimate agent's breakdown for a /sc:issue claim.
+
+Standard library only, Python 3.10, no network, no git. Wave 4 of the claim
+runs this script on the estimate agent's ``output.md``, so the piece grammar and
+the exact total of the design (sections 3.5 and 4) are tested code, not prose.
+Later subcommands (``classify``, ``apply``) are added to the same ``main()``.
+
+Usage:
+    estimate_lookup.py validate-breakdown --in <run output>
+        Read the estimate agent's file and print one JSON line:
+        ``{"valid": bool, "pieces": [...], "total": "<decimal>", "cause": ...}``
+
+Input grammar (every other line, such as a heading or prose, is ignored):
+    - <id> | <kind> | <hours> hours | <predicted paths, comma separated> | <text>
+    - Total: <hours> hours
+Fields are separated by ``|`` with optional spaces around it. ``<id>`` and
+``<kind>`` are non-empty tokens without ``|`` or spaces. ``<hours>`` is a
+decimal number (digits, optionally one ``.`` and more digits) followed by the
+word ``hours``. The text is the rest of the line. A file holds exactly one
+``Total`` line.
+
+Output (stdout, one JSON line):
+    valid    true when every rule below holds, else false
+    pieces   list of ``{"id", "kind", "hours", "paths": [...], "text"}``;
+             hours are decimal STRINGS, never floats, written without trailing
+             zeros (``4.40`` becomes ``4.4``); empty when the file did not parse
+    total    the exact sum of the pieces as a decimal string without trailing
+             zeros (``16``, not ``16.0``); null when the pieces did not parse
+    cause    null when valid, else a named string
+
+Rules:
+    * at least one piece (cause ``no pieces``)
+    * a piece id is unique (cause ``duplicate piece id <id>``)
+    * every hours value, in a piece and in Total, is a finite positive decimal;
+      zero, negative, NaN, Infinity, non-numeric and a missing ``hours`` word
+      are rejected and the cause names the bad value
+    * ``total`` is the exact sum computed with ``decimal.Decimal``, so
+      4.4 + 5.7 + 5.3 + 0.6 is exactly 16; the ``Total:`` line must equal it,
+      else ``valid`` is false with cause ``total does not equal the sum of the
+      pieces`` and both numbers. The Total is never scaled
+    * exactly one Total line (cause ``missing Total line``, or
+      ``more than one Total line``)
+    * an empty predicted-paths field is allowed: ``paths`` is an empty list and
+      the piece stays valid (a later subcommand turns zero predicted paths into
+      ``not-complex`` with the basis ``no predicted paths``); whitespace around
+      each path is stripped and empty entries from stray commas are dropped
+
+Exit codes:
+    0  every result, valid or not: an unreadable file, an empty file or a bad
+       line is a data problem, so it is a result with ``valid: false``
+    2  bad command-line arguments (argparse): an unknown subcommand or a
+       missing ``--in``
+"""
+
+from __future__ import annotations
+
+import argparse
+import decimal
+import json
+import re
+import sys
+from pathlib import Path
+
+# Hours: ASCII digits only, bounded length so the exact sum stays exact.
+_HOURS_NUMBER = re.compile(r"^[0-9]{1,30}(?:\.[0-9]{1,30})?$")
+_HOURS_FIELD = re.compile(r"^(?P<value>\S+) hours$")
+_TOKEN = re.compile(r"^[^\s|]+$")
+_FIELD_SEPARATOR = re.compile(r"\s*\|\s*")
+_TOTAL_LINE = re.compile(r"^- Total:\s*(?P<field>.*)$")
+_HOURS_RULE = "a finite positive decimal followed by the word hours"
+
+# A context wide enough that adding a few hundred bounded values never rounds.
+_EXACT = decimal.Context(prec=2000)
+
+
+def format_decimal(value: decimal.Decimal) -> str:
+    """Return ``value`` as plain digits without trailing zeros (16, 4.4)."""
+    return format(value.normalize(_EXACT), "f")
+
+
+def parse_hours(field: str) -> tuple[decimal.Decimal | None, str | None]:
+    """Parse ``<number> hours`` into a positive ``Decimal``.
+
+    Returns ``(value, None)`` or ``(None, reason)``; never raises.
+    """
+    field = field.strip()
+    match = _HOURS_FIELD.match(field)
+    if not match or not _HOURS_NUMBER.match(match.group("value")):
+        return None, f"not {_HOURS_RULE}"
+    value = decimal.Decimal(match.group("value"))
+    if value <= 0:
+        return None, "must be greater than zero"
+    return value, None
+
+
+def _result(
+    pieces: list[dict],
+    total: decimal.Decimal | None,
+    cause: str | None,
+) -> dict:
+    return {
+        "valid": cause is None,
+        "pieces": pieces,
+        "total": None if total is None else format_decimal(total),
+        "cause": cause,
+    }
+
+
+def _invalid(cause: str) -> dict:
+    return _result([], None, cause)
+
+
+def parse_piece(line: str, number: int) -> tuple[dict | None, str | None]:
+    """Parse one ``- id | kind | N hours | paths | text`` line.
+
+    Returns ``(piece, None)`` or ``(None, cause)``; the piece's hours are a
+    ``Decimal`` until ``parse_breakdown`` formats them.
+    """
+    fields = _FIELD_SEPARATOR.split(line[len("- ") :].strip(), maxsplit=4)
+    if len(fields) != 5:
+        return None, (
+            f"line {number}: malformed piece line, expected five fields "
+            "(id | kind | hours | paths | text)"
+        )
+    piece_id, kind, hours_field, paths_field, text = fields
+    if not _TOKEN.match(piece_id) or not _TOKEN.match(kind):
+        return None, f"line {number}: piece id and kind must be non-empty tokens"
+    hours, reason = parse_hours(hours_field)
+    if hours is None:
+        return None, (
+            f"line {number}: bad hours value '{hours_field}' in piece "
+            f"{piece_id}: {reason}"
+        )
+    paths = [p.strip() for p in paths_field.split(",") if p.strip()]
+    return (
+        {"id": piece_id, "kind": kind, "hours": hours, "paths": paths, "text": text},
+        None,
+    )
+
+
+def parse_breakdown(text: str) -> dict:
+    """Validate the text of an estimate agent's output; never raises."""
+    if not text.strip():
+        return _invalid("empty file")
+
+    pieces: list[dict] = []
+    totals: list[tuple[int, str]] = []
+    for number, raw in enumerate(text.splitlines(), 1):
+        line = raw.rstrip()
+        total_match = _TOTAL_LINE.match(line)
+        if total_match:
+            totals.append((number, total_match.group("field")))
+        elif line.startswith("- ") and "|" in line:
+            piece, cause = parse_piece(line, number)
+            if piece is None:
+                return _invalid(cause or "bad piece line")
+            pieces.append(piece)
+    if not pieces:
+        return _invalid("no pieces")
+
+    stated: decimal.Decimal | None = None
+    for number, field in totals:
+        value, reason = parse_hours(field)
+        if value is None:
+            return _invalid(
+                f"line {number}: bad hours value '{field}' in the Total line: {reason}"
+            )
+        stated = value
+
+    total = decimal.Decimal(0)
+    for piece in pieces:
+        total = _EXACT.add(total, piece["hours"])
+    shown = [dict(piece, hours=format_decimal(piece["hours"])) for piece in pieces]
+
+    seen: set[str] = set()
+    for piece in pieces:
+        if piece["id"] in seen:
+            return _result(shown, total, f"duplicate piece id {piece['id']}")
+        seen.add(piece["id"])
+    if not totals:
+        return _result(shown, total, "missing Total line")
+    if len(totals) > 1:
+        return _result(shown, total, "more than one Total line")
+    if stated != total:
+        return _result(
+            shown,
+            total,
+            "total does not equal the sum of the pieces: "
+            f"Total line {format_decimal(stated)}, sum {format_decimal(total)}",
+        )
+    return _result(shown, total, None)
+
+
+def validate_breakdown_file(path: str) -> dict:
+    """Read ``path`` and validate it; an unreadable file is a result."""
+    try:
+        text = Path(path).read_text(encoding="utf-8")
+    except (OSError, UnicodeDecodeError) as exc:
+        reason = exc.strerror if isinstance(exc, OSError) and exc.strerror else exc
+        return _invalid(f"unreadable file {path}: {reason}")
+    return parse_breakdown(text)
+
+
+def cmd_validate_breakdown(args: argparse.Namespace) -> int:
+    print(json.dumps(validate_breakdown_file(args.input)))
+    return 0
+
+
+def build_parser() -> argparse.ArgumentParser:
+    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
+    commands = parser.add_subparsers(dest="command", required=True)
+    validate = commands.add_parser(
+        "validate-breakdown",
+        help="check the estimate agent's breakdown and total it exactly",
+    )
+    validate.add_argument("--in", dest="input", required=True, metavar="RUN_OUTPUT")
+    validate.set_defaults(func=cmd_validate_breakdown)
+    return parser
+
+
+def main(argv: list[str] | None = None) -> int:
+    args = build_parser().parse_args(argv)
+    return args.func(args)
+
+
+if __name__ == "__main__":
+    sys.exit(main())
diff --git a/tests/skills/test_issue_estimate_lookup.py b/tests/skills/test_issue_estimate_lookup.py
new file mode 100644
index 000000000..0ab8bcf58
--- /dev/null
+++ b/tests/skills/test_issue_estimate_lookup.py
@@ -0,0 +1,338 @@
+"""Behavior tests for the /sc:issue estimate lookup script, ``validate-breakdown``.
+
+Enforcement type: EXECUTABLE (script behavior). The script is loaded by path, the
+same way test_issue_repo_resolution.py loads origin_repo.py, and the exit-code and
+stdout contract is also checked through a real subprocess.
+"""
+
+import importlib.util
+import json
+import os
+import re
+import shutil
+import subprocess
+import sys
+from pathlib import Path
+
+import pytest
+
+_SCRIPT = (
+    Path(__file__).resolve().parents[2]
+    / "src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py"
+)
+_spec = importlib.util.spec_from_file_location("estimate_lookup", _SCRIPT)
+el = importlib.util.module_from_spec(_spec)
+_spec.loader.exec_module(el)
+
+# The write verbs of test_worker_contract.py (WRITE_VERB_RE), pinned here as a literal.
+_WRITE_VERBS = re.compile(
+    r"\b(?:git(?:\s+-C\s+\S+)?\s+(?:add|commit|push|merge|stash|update-ref"
+    r"|worktree\s+(?:add|remove))|gh\s+(?:pr|api))(?![\w-])"
+)
+
+PIECES = [
+    "- a1 | code | 4.4 hours | src/a.py, src/b.py | change the parser",
+    "- a2 | test | 5.7 hours | tests/test_a.py | cover it",
+    "- a3 | docs | 5.3 hours | docs/a.md | document it",
+    "- a4 | config | 0.6 hours | pyproject.toml | wire it",
+]
+
+
+def _breakdown(pieces=PIECES, total="- Total: 16 hours"):
+    lines = ["# Effort breakdown", "", "Some prose that is ignored.", *pieces, ""]
+    if total is not None:
+        lines.append(total)
+    return "\n".join(lines) + "\n"
+
+
+def _validate(text):
+    return el.parse_breakdown(text)
+
+
+def _command():
+    if shutil.which("uv"):
+        return ["uv", "run", "--no-project", "python"]
+    return [sys.executable]
+
+
+def _run(tmp_path, *args):
+    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
+    return subprocess.run(
+        [*_command(), str(_SCRIPT), *args],
+        capture_output=True,
+        text=True,
+        cwd=tmp_path,
+        env=env,
+        check=False,
+    )
+
+
+# --- valid breakdowns ---------------------------------------------------------
+
+
+def test_valid_breakdown():
+    result = _validate(_breakdown())
+    assert result["valid"] is True
+    assert result["cause"] is None
+    assert result["total"] == "16"
+    assert [p["id"] for p in result["pieces"]] == ["a1", "a2", "a3", "a4"]
+    assert result["pieces"][0] == {
+        "id": "a1",
+        "kind": "code",
+        "hours": "4.4",
+        "paths": ["src/a.py", "src/b.py"],
+        "text": "change the parser",
+    }
+    assert set(result) == {"valid", "pieces", "total", "cause"}
+
+
+def test_exact_sum_is_sixteen_not_a_float_artifact():
+    # 4.4 + 5.7 + 5.3 + 0.6 is 16.000000000000004 as floats, exactly 16 as decimals.
+    assert 4.4 + 5.7 + 5.3 + 0.6 != 16
+    result = _validate(_breakdown())
+    assert result["total"] == "16"
+    assert all(isinstance(p["hours"], str) for p in result["pieces"])
+    assert result["valid"] is True
+
+
+def test_total_has_no_trailing_zeros_and_hours_are_strings():
+    text = _breakdown(
+        ["- a | code | 1.50 hours | x.py | t", "- b | code | 2.50 hours | y.py | t"],
+        "- Total: 4.0 hours",
+    )
+    result = _validate(text)
+    assert result["valid"] is True
+    assert result["total"] == "4"
+    assert [p["hours"] for p in result["pieces"]] == ["1.5", "2.5"]
+
+
+def test_two_or_more_decimal_places_accepted():
+    text = _breakdown(["- a | code | 1.25 hours | x.py | t"], "- Total: 1.25 hours")
+    result = _validate(text)
+    assert result["valid"] is True
+    assert result["total"] == "1.25"
+
+
+def test_text_may_contain_a_pipe():
+    text = _breakdown(["- a | code | 2 hours | x.py | a | b"], "- Total: 2 hours")
+    result = _validate(text)
+    assert result["valid"] is True
+    assert result["pieces"][0]["text"] == "a | b"
+
+
+# --- total ---------------------------------------------------------------------
+
+
+def test_total_that_differs_from_the_sum_is_invalid_and_not_scaled():
+    result = _validate(_breakdown(total="- Total: 20 hours"))
+    assert result["valid"] is False
+    assert result["cause"].startswith("total does not equal the sum of the pieces")
+    assert "20" in result["cause"] and "16" in result["cause"]
+    assert result["total"] == "16"
+    assert [p["hours"] for p in result["pieces"]] == ["4.4", "5.7", "5.3", "0.6"]
+
+
+def test_missing_total_line():
+    result = _validate(_breakdown(total=None))
+    assert result["valid"] is False
+    assert result["cause"] == "missing Total line"
+    assert result["total"] == "16"
+
+
+def test_two_total_lines_are_invalid():
+    result = _validate(_breakdown(total="- Total: 16 hours\n- Total: 16 hours"))
+    assert result["valid"] is False
+    assert result["cause"] == "more than one Total line"
+
+
+@pytest.mark.parametrize("field", ["0 hours", "-16 hours", "x hours", "16"])
+def test_bad_total_value(field):
+    result = _validate(_breakdown(total=f"- Total: {field}"))
+    assert result["valid"] is False
+    assert "Total line" in result["cause"]
+    assert f"'{field}'" in result["cause"]
+
+
+# --- hours values ---------------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    "field",
+    [
+        "-2 hours",  # negative
+        "0 hours",  # zero
+        "0.0 hours",  # zero with a decimal point
+        "abc hours",  # non-numeric
+        "NaN hours",
+        "Infinity hours",
+        "-Infinity hours",
+        "1e3 hours",  # exponent form is not a plain decimal
+        "2",  # the word hours is missing
+        "",  # empty
+        "1,5 hours",  # comma is not a decimal point
+    ],
+)
+def test_bad_piece_hours_value(field):
+    pieces = ["- a | code | 1 hours | x.py | t", f"- b | code | {field} | y.py | t"]
+    result = _validate(_breakdown(pieces, "- Total: 1 hours"))
+    assert result["valid"] is False
+    assert result["pieces"] == [] and result["total"] is None
+    assert f"'{field}'" in result["cause"]
+    assert "piece b" in result["cause"]
+
+
+# --- pieces ----------------------------------------------------------------------
+
+
+def test_empty_list_of_pieces():
+    result = _validate("# Effort breakdown\n\n- Total: 3 hours\n")
+    assert result["valid"] is False
+    assert result["cause"] == "no pieces"
+    assert result["pieces"] == []
+
+
+def test_piece_with_no_predicted_paths_is_valid():
+    text = _breakdown(
+        ["- a | code | 3 hours |  | no paths here", "- b | test | 1 hours | , ,| t"],
+        "- Total: 4 hours",
+    )
+    result = _validate(text)
+    assert result["valid"] is True
+    assert result["pieces"][0]["paths"] == []
+    assert result["pieces"][0]["text"] == "no paths here"
+    assert result["pieces"][1]["paths"] == []
+
+
+def test_paths_are_stripped_and_stray_commas_dropped():
+    text = _breakdown(
+        ["- a | code | 2 hours |  src/a.py ,, src/b.py , | t"], "- Total: 2 hours"
+    )
+    assert _validate(text)["pieces"][0]["paths"] == ["src/a.py", "src/b.py"]
+
+
+def test_duplicated_id():
+    pieces = [PIECES[0], PIECES[0].replace("code", "test")]
+    result = _validate(_breakdown(pieces, "- Total: 8.8 hours"))
+    assert result["valid"] is False
+    assert result["cause"] == "duplicate piece id a1"
+
+
+def test_malformed_piece_line_is_a_result():
+    result = _validate(_breakdown(["- a | code | 2 hours"], "- Total: 2 hours"))
+    assert result["valid"] is False
+    assert "malformed piece line" in result["cause"]
+
+
+def test_empty_id_is_invalid():
+    result = _validate(_breakdown(["- | code | 2 hours | x | t"], "- Total: 2 hours"))
+    assert result["valid"] is False
+    assert "non-empty tokens" in result["cause"]
+
+
+def test_empty_and_blank_files():
+    assert _validate("")["cause"] == "empty file"
+    assert _validate("  \n\n")["cause"] == "empty file"
+
+
+# --- the file reader and the command line ----------------------------------------
+
+
+def test_unreadable_file_is_a_result(tmp_path):
+    result = el.validate_breakdown_file(str(tmp_path / "missing.md"))
+    assert result["valid"] is False
+    assert result["cause"].startswith("unreadable file")
+
+
+def test_binary_file_is_a_result(tmp_path):
+    path = tmp_path / "bad.md"
+    path.write_bytes(b"\xff\xfe\x00\x80")
+    result = el.validate_breakdown_file(str(path))
+    assert result["valid"] is False
+    assert result["cause"].startswith("unreadable file")
+
+
+def test_main_prints_one_json_line_and_returns_zero(tmp_path, capsys):
+    path = tmp_path / "output.md"
+    path.write_text(_breakdown(), encoding="utf-8")
+    assert el.main(["validate-breakdown", "--in", str(path)]) == 0
+    out = capsys.readouterr().out
+    assert out.count("\n") == 1
+    assert json.loads(out)["total"] == "16"
+
+
+def test_cli_valid_breakdown(tmp_path):
+    path = tmp_path / "output.md"
+    path.write_text(_breakdown(), encoding="utf-8")
+    proc = _run(tmp_path, "validate-breakdown", "--in", str(path))
+    assert proc.returncode == 0, proc.stderr
+    result = json.loads(proc.stdout)
+    assert result["valid"] is True and result["total"] == "16"
+    assert result["cause"] is None
+
+
+def test_cli_invalid_breakdown_still_exits_zero(tmp_path):
+    path = tmp_path / "output.md"
+    path.write_text(_breakdown(total="- Total: 99 hours"), encoding="utf-8")
+    proc = _run(tmp_path, "validate-breakdown", "--in", str(path))
+    assert proc.returncode == 0, proc.stderr
+    result = json.loads(proc.stdout)
+    assert result["valid"] is False
+    assert result["cause"].startswith("total does not equal the sum")
+
+
+def test_cli_unreadable_file_exits_zero(tmp_path):
+    proc = _run(tmp_path, "validate-breakdown", "--in", str(tmp_path / "nope.md"))
+    assert proc.returncode == 0, proc.stderr
+    result = json.loads(proc.stdout)
+    assert result["valid"] is False
+    assert result["cause"].startswith("unreadable file")
+
+
+def test_cli_empty_file_exits_zero(tmp_path):
+    path = tmp_path / "output.md"
+    path.write_text("", encoding="utf-8")
+    proc = _run(tmp_path, "validate-breakdown", "--in", str(path))
+    assert proc.returncode == 0
+    assert json.loads(proc.stdout)["cause"] == "empty file"
+
+
+def test_cli_unknown_subcommand_exits_nonzero(tmp_path):
+    proc = _run(tmp_path, "no-such-command")
+    assert proc.returncode == 2
+    assert proc.stdout == ""
+
+
+def test_cli_missing_in_exits_nonzero(tmp_path):
+    proc = _run(tmp_path, "validate-breakdown")
+    assert proc.returncode == 2
+
+
+def test_cli_no_subcommand_exits_nonzero(tmp_path):
+    assert _run(tmp_path).returncode == 2
+
+
+# --- static checks on the script text ---------------------------------------------
+
+
+def test_script_has_no_write_verbs():
+    text = _SCRIPT.read_text(encoding="utf-8")
+    hits = [m.group(0) for m in _WRITE_VERBS.finditer(text)]
+    assert hits == []
+
+
+def test_script_names_no_source_tree_path():
+    assert "src/superclaude/" not in _SCRIPT.read_text(encoding="utf-8")
+
+
+def test_script_is_stdlib_only():
+    text = _SCRIPT.read_text(encoding="utf-8")
+    imported = set(re.findall(r"^(?:import|from)\s+(\w+)", text, re.MULTILINE))
+    assert imported <= {
+        "__future__",
+        "argparse",
+        "decimal",
+        "json",
+        "re",
+        "sys",
+        "pathlib",
+    }

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t8-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.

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
