2536a878faa60f27a014b4f3778dd8b4a3f6df02
Review one task for spec compliance.

Task brief: ## Task 10: Add the `apply` subcommand with the table lookup, thin handling and the allowance

Depends on: Task 7, Task 9

Add `apply --summary <path> --run <id> --validated <file> --classified <file> --table <path> --constants <refs/estimate.md path> [--phase-override <n>]` (the override only for tests) to `scripts/estimate_lookup.py`, following design section 4 and the line-ownership table of section 3.5. It reads the table once and pins its bytes (FR-68), validates the schema and exactly the header fields of Task 7, the repository, `registry_sha256` against the registry, and `definitions_sha256` computed over `refs/estimate.md` with its constants block removed by the same rule as Task 7 (FR-65, FR-67); computes the class key (issue type plus the structural word, FR-33) and looks it up at each coarser level until n reaches the floor. The floor, the primary idle threshold and the clock end are owner values: while any of the three is `null` in the constants block every class is thin (FR-23), no median or quantile is shown, `working_time` and `projected_hours` are `null`, and the `Estimate basis:` line names each missing owner value. When all three are set and a class reaches the floor: `working_time` holds the class p50 of active hours at the primary idle threshold with n, and the p50 of elapsed hours at the chosen clock end beside it with n (no other figure is chosen); `overhead` holds human wait, interruption and downtime separately, each with n and none merged; `step_ratio` is the ratio to the next-lower complexity class with both n, and is `null` when either class is thin (R2-1); `projected_hours` is the active p50 plus the allowance when `allowance_form` and `allowance` are both non-null, else equal to the active p50 with `allowance not set` stated (R2-2). `Total:` is the sum of the pieces and is never scaled, and changing only the table leaves every piece unchanged (FR-19). When the class has a range (the `range_quantiles` owner value is set and the class is not thin) and the `Total` is outside it, exactly one `Estimate check:` line is added and the headline is the same with or without it (FR-22); with the quantiles `null` there is no range and no check line. The script writes between `<!-- estimate:begin -->` and `<!-- estimate:end -->` the `## Effort breakdown (worker estimate, not measured, not used for routing)` section and the `Estimate basis:` line (the forms of design section 3.5, extended with the class, its n and the allowance state: `allowance not set`, or the form and value); it is idempotent and refuses a summary that already holds two `Effort estimate:` lines (FR-16). Phase handling: with `phase` 1 it writes only the marker block and the basis line and never touches the `Complexity:` or `Effort estimate:` lines; the phase 2 and phase 3 headline logic of design section 3.5 is built and tested but unused while the constants block says phase 1; any failure gives `no table: <cause>` with the phase's fallback headline and exit code 0.

Acceptance criteria:
- T10.AC1: Tests in `tests/skills/test_issue_estimate_apply.py` cover: phase 1 leaves the two headline lines byte-identical; running `apply` twice is idempotent; two `Effort estimate:` lines are refused; each `no table:` cause (missing, invalid, unsupported schema, registry changed since the table, definitions changed since the table, repository not covered); an edit of only an owner value in the constants block does not give `definitions changed since the table`; the thin and no-records forms of the basis; and the phase 2 and 3 headline rules with `--phase-override`.
- T10.AC2: Under the shipped constants (all owner values `null`) a test shows every class is thin, `working_time` and `projected_hours` are `null`, and the basis names the missing owner values.
- T10.AC3: A fixture test with a copy of the constants block that sets the floor, `primary_idle_s` and `clock_end` and a test table shows R2-1: two classes of the same issue type with different complexity give different `working_time` and a stated `step_ratio` with both n, and a class with n of 2 or less reports `n only` and never a quantile.
- T10.AC4: A fixture test shows R2-2: with `allowance_form` and `allowance` null the projection equals the active p50 and the basis says `allowance not set`; with a constants block holding a share per component the projection equals that p50 plus each component's share, with the three components listed separately.
- T10.AC5: Fixture tests show FR-19 (Total equals the sum of the pieces and a table-only change leaves every piece byte-identical) and FR-22 (a Total outside the range adds exactly one `Estimate check:` line and leaves the headline unchanged), and that the table bytes are read once (a table file changed during the run does not change the result).
- T10.AC6: The script still passes the write-verb and source-path checks of Task 8, and `make sync-dev`, `make verify-sync` and the `grep -rn 'src/superclaude'` check pass.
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
Start sha: 2536a878faa60f27a014b4f3778dd8b4a3f6df02
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
index 8116e8802..39c607a08 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
@@ -4,7 +4,7 @@
 Standard library only, Python 3.10, no network, no git. Wave 4 of the claim
 runs this script on the estimate agent's ``output.md``, so the piece grammar and
 the exact total of the design (sections 3.5 and 4) are tested code, not prose.
-The later subcommand ``apply`` is added to the same ``main()``.
+The subcommand ``apply`` (last section of this text) writes the summary lines.
 
 Usage:
     estimate_lookup.py validate-breakdown --in <run output>
@@ -17,6 +17,11 @@ Usage:
         and print one JSON line:
         ``{"entries": [...], "count": n, "complex": bool, "word": ...,
         "basis_hint": ...}``
+    estimate_lookup.py apply --summary <path> --run <id> --validated <file>
+            --classified <file> --table <path> --constants <path>
+            --repo <owner/repo> --root <repo root> [--phase-override <n>]
+        Look the class up in the reference table and write the estimate block of
+        the summary file; print one JSON line (see ``apply`` below).
 
 Input grammar (every other line, such as a heading or prose, is ignored):
     - <id> | <kind> | <hours> hours | <predicted paths, comma separated> | <text>
@@ -88,10 +93,154 @@ Rules:
       also gives ``complex`` for a flag with no pull request). Otherwise
       ``basis_hint`` is null.
 
+``apply`` (design sections 3.5 and 4; requirements FR-15, FR-16, FR-19 to FR-26,
+FR-33, FR-65 to FR-68). ``--validated`` and ``--classified`` are files that hold
+the JSON the two earlier subcommands printed. ``--run`` is the run id; it is
+accepted for the shadow record of a later task and ``apply`` does not use it.
+``--phase-override`` (1, 2 or 3) replaces the ``phase`` of the constants block
+and exists for tests. The summary file is the only file written.
+
+    Table. The bytes of ``--table`` are read once, through the module-level
+    ``read_table_bytes``, and every check and figure comes from those bytes
+    (FR-68). The table is unusable, and the basis is ``no table: <cause>``, when
+    it is ``missing`` (unreadable), ``invalid`` (not JSON, not an object, a
+    header that lacks a field or holds another field than the nine of the design,
+    or no family keyed ``issue_type`` + ``complex_or_not_complex``),
+    ``unsupported schema`` (``schema_version`` is not ``"1"``), ``repository not
+    covered`` (``--repo`` is not in ``repositories_covered``, case-insensitive),
+    ``registry changed since table <date>`` (the SHA-256 of the registry file at
+    the ``registry_path`` of the constants block joined to ``--root`` differs
+    from ``registry_sha256``, or the file cannot be read) or ``definitions
+    changed since table <date>`` (the hash of ``--constants`` with its constants
+    block removed differs from ``definitions_sha256``, or cannot be computed).
+    The definitions rule is the one of ``definitions_hash`` in the package table
+    builder, copied exactly: remove the fenced block that holds
+    ``estimate_constants`` from its opening fence line to its closing fence line,
+    both included, and hash the rest as UTF-8. Editing an owner value inside the
+    block therefore never changes the hash. Nothing in the table is trusted
+    beyond these checks: a figure that is not well formed is ``invalid`` too.
+
+    Class key and lookup (coordinator decision 1). The class key is the issue
+    type of the ``- Type:`` line of the summary (matched case-insensitively
+    against the table) plus the structural word of ``--classified`` (FR-33); it
+    never reads a recorded complexity label. The lookup tries the levels in
+    order: the exact class (issue type and word), then the pooled class of the
+    same word (the row of the structural family whose ``issue_type`` is null).
+    The first level whose n (the n of the ``active_hours`` figure at the primary
+    idle threshold, as for the exact class) reaches the floor is the reference
+    class used; ``level`` names it (``exact`` or ``pooled``) and the basis names
+    its key (``<Type>, <word>`` for the exact class, ``all types, <word>`` for
+    the pooled class) with the ``n``, p50 and range of that level. When no level
+    reaches the floor (this includes floor, primary_idle_s or clock_end not set)
+    the result is thin, ``level`` is null and the thin basis is the one of the
+    EXACT class. ``working_time``, ``overhead`` and ``step_ratio`` come from the
+    level used (``step_ratio`` from the ratio entry of that level's issue type,
+    null when absent or when either side is thin). A missing or unusable Type
+    line is an exact class that has no records, and only the pooled level can
+    then serve. The word comes from ``classify`` only.
+
+    Owner values (coordinator decision 2), read from the constants block:
+    ``floor`` (whole number of 1 or more), ``primary_idle_s`` (one of the
+    table's ``idle_thresholds_s``, else it counts as not set and the basis
+    names the cause), ``clock_end`` (``merge`` or ``close``), ``range_quantiles``
+    (two of min, p25, p50, p75, max, else no range), ``band_simple_medium_h``,
+    ``allowance_form`` and ``allowance``. While any of floor, primary_idle_s and
+    clock_end is not set, every class is thin (FR-23): no median or quantile is
+    shown, ``working_time`` and ``projected_hours`` are null and the basis ends
+    with ``owner values not set: <each missing name>``. No value is ever chosen
+    here. An unusable ``phase`` value counts as phase 1.
+
+    Thin evidence (decision 3). n is the n of the ``active_hours`` figure of the
+    exact class (or of the level used) at the primary idle threshold (the
+    class's ``n_records`` while no primary threshold is usable, with no observed
+    range). The basis is
+    ``no records for class <key>`` at n of 0, ``thin evidence (class <key>,
+    n=<n>, snapshot <date> <short sha>)`` at n below the floor of 1 or 2,
+    ``thin evidence (class <key>, n=<n>, observed <min>-<max> h, snapshot ...)``
+    at 3 or more, and ``reference class <key> (n=<n>, p50 <h>, range <lo>-<hi> h,
+    snapshot ...)`` otherwise (no ``range`` part while ``range_quantiles`` is
+    null). ``<key>`` is ``<Type>, <word>`` (``all types, <word>`` for the
+    pooled level) and ``<short sha>`` is the first 7 characters of
+    ``source_commit``. Hours in the basis are rounded to two
+    decimals. The class forms end with ``; allowance not set`` or ``; allowance
+    <form> <value>``. The forms ``no predicted paths`` and ``no subsystem
+    registry for <repo>`` come from the ``basis_hint`` of ``classify`` (no
+    class is looked up for them), and an unusable ``--validated`` or
+    ``--classified`` file gives ``estimate job: <cause>`` with no breakdown
+    section and no change to the headline lines.
+
+    Figures (decision 4), only when the three owner values are set and the class
+    is not thin: ``working_time`` is ``{"active_hours": {"p50", "n", "idle_s"},
+    "elapsed_hours": {"p50", "n", "clock_end"}}`` (the p50 of active hours at the
+    primary idle threshold and, beside it, the p50 of elapsed hours at the
+    chosen clock end; no other figure is chosen); ``overhead`` is
+    ``{"human_wait", "interruption", "downtime"}``, each ``{"hours": {"p50",
+    "n"}, "share": {"p50", "n"}}`` at the primary idle threshold and never
+    merged; ``step_ratio`` is the ratio entry of the class to the next-lower
+    complexity class for ``active_hours`` at the primary threshold, with ``n``
+    and ``n_lower``, null when either n is below the floor or no entry exists.
+    ``projected_hours`` is the active p50 plus the standard allowance when
+    ``allowance_form`` and ``allowance`` are both set, else the active p50 with
+    ``allowance not set`` (the three components stay apart in
+    ``allowance_state["added_hours"]``). The coordinator's rule for applying
+    the allowance, because the definitions do not give formulas: with
+    ``share_per_component`` each component adds ``active p50 * share``; with
+    ``fixed_hours_per_day_per_component`` each adds ``hours per day * (elapsed
+    p50 / 24)``, the elapsed p50 at the chosen clock end; with ``total_share``
+    one amount ``active p50 * share`` is added, listed under the key ``total``.
+    Each added amount is rounded to 6 decimals (the precision of the table) and
+    the projection is the exact sum of the p50 and the listed amounts.
+
+    Total and check (decision 5). ``Total:`` is the exact sum of the pieces and
+    is recomputed from them, never scaled; the pieces are copied from
+    ``--validated`` and no table figure touches them (FR-19). When
+    ``range_quantiles`` is set and the class is not thin, the range is the two
+    named quantiles of the active-hours figure; a Total outside it adds exactly
+    one ``- Estimate check:`` line to the block, and the headline is the same
+    with or without it (FR-22).
+
+    Output into the summary (decision 6). Between ``<!-- estimate:begin -->``
+    and ``<!-- estimate:end -->`` the script writes the ``## Effort breakdown
+    (worker estimate, not measured, not used for routing)`` section (in phases 2
+    and 3 without the last three words), the piece lines, the Total line, the
+    ``- Estimate basis:`` line and the optional ``- Estimate check:`` line. A
+    second run gives the same bytes. Without markers the block is added at the
+    end of the file; one marker alone, or markers out of order, is refused. A
+    summary that already holds two ``- Effort estimate:`` lines (FR-16), or two
+    ``- Complexity:`` lines, is refused with ``{"status": "refused", "cause":
+    ...}`` and left untouched.
+
+    Phases (decision 7). Phase 1 writes only the block and never touches the
+    ``Complexity:`` or ``Effort estimate:`` lines. Phase 2 (built and tested,
+    unused while the constants block says 1) sets ``- Effort estimate: <Total>
+    hours`` and ``- Complexity:`` to ``complex`` when the word is ``complex``,
+    else ``simple`` when the Total is at most ``band_simple_medium_h``, else
+    ``medium``; with the band null and a not-complex word the Complexity line
+    stays and the basis names ``band_simple_medium_h`` among the missing owner
+    values; with no word it stays too. Phase 3 sets ``Effort estimate`` to the
+    class p50 of the level used (active hours at the primary idle threshold)
+    when the table header's ``adopted_arm`` is not null and a level reaches the
+    floor, else (no level reaches it) to the Total, and then the basis starts
+    with ``no adopted reference class: worker breakdown total``. This is the
+    design's "class p50, else coarser key, else Total". A line the summary
+    does not have is not added.
+
+    Failures (decision 8). A missing or bad table, a failed check, a summary
+    that cannot be read (basis ``no table: summary unreadable``, nothing
+    written) or a write that fails is a result with exit code 0. Output (stdout,
+    one JSON line): ``status`` (``ok``, ``refused`` or ``failed``), ``phase``,
+    ``class_key`` (``{"issue_type", "complexity"}``), ``thin``, ``level``
+    (``exact``, ``pooled``, or null when no level reaches the floor),
+    ``working_time``, ``overhead``, ``step_ratio``, ``projected_hours``,
+    ``allowance_state`` (``{"state", "form", "value", "added_hours",
+    "cause"}``), ``basis``, ``check``, ``headline`` (``{"source", "hours",
+    "complexity"}`` of what was written), each null where not applicable. A
+    refusal prints only ``status`` and ``cause``.
+
 Exit codes:
     0  every result, valid or not: an unreadable file, an empty file or a bad
        line is a data problem, so it is a result with ``valid: false``; the
-       same holds for every ``classify`` data problem
+       same holds for every ``classify`` and ``apply`` data problem
     2  bad command-line arguments (argparse): an unknown subcommand or a
        missing ``--in``, ``--repo`` or ``--root``
 """
@@ -100,6 +249,7 @@ from __future__ import annotations
 
 import argparse
 import decimal
+import hashlib
 import json
 import re
 import sys
@@ -467,6 +617,887 @@ def classify_file(
     return structural_result(paths, registry, labels)
 
 
+# --- apply: the table lookup and the summary lines -----------------------------
+
+TABLE_SCHEMA = "1"
+HEADER_FIELDS = (
+    "schema_version",
+    "snapshot_date",
+    "source_commit",
+    "dataset_sha256",
+    "registry_sha256",
+    "definitions_sha256",
+    "repositories_covered",
+    "policies",
+    "adopted_arm",
+)
+HEADER_TEXT_FIELDS = HEADER_FIELDS[:6]
+STRUCTURAL_FAMILY = ["issue_type", "complex_or_not_complex"]
+FIGURE_STATS = ("min", "p25", "p50", "p75", "max")
+COMPONENTS = ("human_wait", "interruption", "downtime")
+ALLOWANCE_FORMS = (
+    "share_per_component",
+    "fixed_hours_per_day_per_component",
+    "total_share",
+)
+CLOCK_ENDS = ("merge", "close")
+BEGIN_MARKER = "<!-- estimate:begin -->"
+END_MARKER = "<!-- estimate:end -->"
+CONSTANTS_KEY = "estimate_constants"
+FENCE = "```"
+HEADING = "## Effort breakdown (worker estimate, not measured"
+NO_ADOPTED = "no adopted reference class: worker breakdown total"
+_NO_PATHS = "no predicted paths"
+_EFFORT_LINE = re.compile(r"^- Effort estimate:.*$", re.MULTILINE)
+_COMPLEXITY_LINE = re.compile(r"^- Complexity:.*$", re.MULTILINE)
+_TYPE_LINE = re.compile(r"^- Type:[ \t]*(?P<value>.*?)[ \t]*$", re.MULTILINE)
+_TYPE_VALUE = re.compile(r"^[A-Za-z][A-Za-z -]*$")
+_SIX_PLACES = decimal.Decimal("0.000001")
+_TWO_PLACES = decimal.Decimal("0.01")
+
+
+class TableError(Exception):
+    """The table cannot be used; the message is the ``no table:`` cause."""
+
+
+def read_table_bytes(path: str) -> bytes:
+    """Read the table file. ``apply`` calls this once per run (FR-68)."""
+    return Path(path).read_bytes()
+
+
+def _is_num(value: object) -> bool:
+    return (
+        isinstance(value, (int, float, decimal.Decimal))
+        and not isinstance(value, bool)
+        and value - value == 0  # false for NaN and the infinities
+    )
+
+
+def _dec(value: object) -> decimal.Decimal:
+    if isinstance(value, decimal.Decimal):
+        return value
+    return decimal.Decimal(str(value))
+
+
+def _num(value: decimal.Decimal) -> int | float:
+    """A JSON number for a decimal: an int when whole, else a float."""
+    return int(value) if value == value.to_integral_value() else float(value)
+
+
+def _show(value: decimal.Decimal) -> str:
+    """Hours in a basis line: two decimals at most, no trailing zeros."""
+    return format_decimal(
+        value.quantize(_TWO_PLACES, rounding=decimal.ROUND_HALF_UP, context=_EXACT)
+    )
+
+
+def _round6(value: decimal.Decimal) -> decimal.Decimal:
+    return value.quantize(_SIX_PLACES, rounding=decimal.ROUND_HALF_UP, context=_EXACT)
+
+
+def _reject_constant(name: str) -> None:
+    raise ValueError(f"{name} is not valid JSON")
+
+
+def _fenced_blocks(lines: list[str]) -> list[tuple[int, int]]:
+    """``(opening fence line, closing fence line)`` indexes, paired in order."""
+    blocks: list[tuple[int, int]] = []
+    opened = None
+    for i, line in enumerate(lines):
+        if not line.lstrip().startswith(FENCE):
+            continue
+        if opened is None:
+            opened = i
+        else:
+            blocks.append((opened, i))
+            opened = None
+    return blocks
+
+
+def _constants_span(lines: list[str]) -> tuple[int, int] | None:
+    hits = [
+        b
+        for b in _fenced_blocks(lines)
+        if any(CONSTANTS_KEY in line for line in lines[b[0] : b[1]])
+    ]
+    return hits[0] if len(hits) == 1 else None
+
+
+def definitions_hash(text: str) -> str | None:
+    """SHA-256 (hex) of ``text`` without its ``estimate_constants`` block.
+
+    The rule of the package table builder, copied exactly: the lines from the
+    opening fence line to the closing fence line of the one block that holds
+    ``estimate_constants`` are removed, the rest is hashed as UTF-8. ``None``
+    when the text has no such block or more than one.
+    """
+    lines = text.splitlines(keepends=True)
+    span = _constants_span(lines)
+    if span is None:
+        return None
+    kept = "".join(lines[: span[0]] + lines[span[1] + 1 :])
+    return hashlib.sha256(kept.encode("utf-8")).hexdigest()
+
+
+def load_constants(path: str) -> tuple[str | None, dict]:
+    """``(file text, estimate_constants dict)``; the dict is empty when unusable."""
+    try:
+        text = Path(path).read_text(encoding="utf-8")
+    except (OSError, UnicodeDecodeError):
+        return None, {}
+    lines = text.splitlines(keepends=True)
+    span = _constants_span(lines)
+    if span is None:
+        return text, {}
+    try:
+        data = json.loads("".join(lines[span[0] + 1 : span[1]]))
+    except ValueError:
+        return text, {}
+    block = data.get(CONSTANTS_KEY) if isinstance(data, dict) else None
+    return text, block if isinstance(block, dict) else {}
+
+
+def _int_at_least(value: object, low: int) -> bool:
+    return isinstance(value, int) and not isinstance(value, bool) and value >= low
+
+
+def check_allowance(form: object, value: object) -> tuple[str, str | None]:
+    """``("not set" | "set" | "invalid", cause)`` for the two allowance values."""
+    if form is None or value is None:
+        return "not set", None
+    if form not in ALLOWANCE_FORMS:
+        return "invalid", f"allowance_form {form!r} is not one of {ALLOWANCE_FORMS}"
+    if form == "total_share":
+        fits = _is_num(value) and value >= 0
+    else:
+        fits = (
+            isinstance(value, dict)
+            and set(value) == set(COMPONENTS)
+            and all(_is_num(v) and v >= 0 for v in value.values())
+        )
+    return ("set", None) if fits else ("invalid", f"allowance does not fit {form}")
+
+
+def owner_values(constants: dict, thresholds: list | None) -> dict:
+    """The owner values of the constants block, each checked, none ever chosen.
+
+    ``missing`` lists the names of floor, primary_idle_s and clock_end that are
+    null or unusable (with the cause for an unusable one), in that order.
+    """
+    missing: list[str] = []
+    floor = constants.get("floor")
+    if floor is None:
+        missing.append("floor")
+    elif not _int_at_least(floor, 1):
+        missing.append("floor (must be a whole number of 1 or more)")
+        floor = None
+    idle = constants.get("primary_idle_s")
+    if idle is None:
+        missing.append("primary_idle_s")
+    elif not _int_at_least(idle, 1) or (
+        thresholds is not None and idle not in thresholds
+    ):
+        shown = ", ".join(str(t) for t in thresholds or [])
+        missing.append(f"primary_idle_s ({idle!r} is not one of the table's {shown})")
+        idle = None
+    clock = constants.get("clock_end")
+    if clock is None:
+        missing.append("clock_end")
+    elif clock not in CLOCK_ENDS:
+        missing.append("clock_end (must be merge or close)")
+        clock = None
+    quantiles = constants.get("range_quantiles")
+    if not (
+        isinstance(quantiles, list)
+        and len(quantiles) == 2
+        and all(q in FIGURE_STATS for q in quantiles)
+    ):
+        quantiles = None
+    band = constants.get("band_simple_medium_h")
+    form, value = constants.get("allowance_form"), constants.get("allowance")
+    state, cause = check_allowance(form, value)
+    return {
+        "floor": floor,
+        "primary_idle_s": idle,
+        "clock_end": clock,
+        "range_quantiles": quantiles,
+        "band": _dec(band) if _is_num(band) and band > 0 else None,
+        "allowance_form": form,
+        "allowance": value,
+        "allowance_status": state,
+        "allowance_cause": cause,
+        "missing": missing,
+        "ready": floor is not None and idle is not None and clock is not None,
+    }
+
+
+def parse_table(raw: bytes) -> dict:
+    """Validate the table bytes; return ``{"header", "family"}`` or raise.
+
+    Raises ``TableError`` with ``invalid`` or ``unsupported schema``.
+    """
+    try:
+        data = json.loads(
+            raw.decode("utf-8"),
+            parse_float=decimal.Decimal,
+            parse_constant=_reject_constant,
+        )
+    except ValueError as exc:  # bad JSON and bad UTF-8
+        raise TableError("invalid") from exc
+    header = data.get("header") if isinstance(data, dict) else None
+    if not isinstance(header, dict):
+        raise TableError("invalid")
+    if "schema_version" in header and header["schema_version"] != TABLE_SCHEMA:
+        raise TableError("unsupported schema")
+    policies = header.get("policies")
+    thresholds = (
+        policies.get("idle_thresholds_s") if isinstance(policies, dict) else None
+    )
+    covered = header.get("repositories_covered")
+    if (
+        set(header) != set(HEADER_FIELDS)
+        or not all(_text(header[f]) for f in HEADER_TEXT_FIELDS)
+        or not isinstance(covered, list)
+        or not all(isinstance(r, str) for r in covered)
+        or not isinstance(thresholds, list)
+        or not all(_int_at_least(t, 1) for t in thresholds)
+    ):
+        raise TableError("invalid")
+    families = data.get("families")
+    family = None
+    for item in families if isinstance(families, list) else []:
+        if isinstance(item, dict) and item.get("class_key") == STRUCTURAL_FAMILY:
+            family = item
+            break
+    if (
+        family is None
+        or not isinstance(family.get("classes"), list)
+        or not isinstance(family.get("ratios"), list)
+        or not all(isinstance(c, dict) for c in family["classes"] + family["ratios"])
+    ):
+        raise TableError("invalid")
+    return {"header": header, "family": family}
+
+
+def check_table(
+    raw: bytes,
+    repo: str,
+    root: str,
+    constants_text: str | None,
+    registry_path: object,
+) -> dict:
+    """Parse the table and check repository, registry and definitions hashes."""
+    table = parse_table(raw)
+    header = table["header"]
+    date = header["snapshot_date"]
+    if repo.lower() not in {r.lower() for r in header["repositories_covered"]}:
+        raise TableError("repository not covered")
+    if constants_text is None or (
+        definitions_hash(constants_text) != header["definitions_sha256"]
+    ):
+        raise TableError(f"definitions changed since table {date}")
+    registry_sha = None
+    if _text(registry_path):
+        try:
+            registry_sha = hashlib.sha256(
+                (Path(root) / registry_path).read_bytes()
+            ).hexdigest()
+        except OSError:
+            pass
+    if registry_sha != header["registry_sha256"]:
+        raise TableError(f"registry changed since table {date}")
+    return table
+
+
+def _figure(container: object, name: str) -> dict | None:
+    """The figure ``name`` of a class or threshold entry; None when absent."""
+    if not isinstance(container, dict) or name not in container:
+        return None
+    figure = container[name]
+    if not isinstance(figure, dict) or not _int_at_least(figure.get("n"), 0):
+        raise TableError("invalid")
+    if figure["n"] and not all(_is_num(figure.get(k)) for k in FIGURE_STATS):
+        raise TableError("invalid")
+    return figure
+
+
+def _n(figure: dict | None) -> int:
+    return 0 if figure is None else figure["n"]
+
+
+def _same_type(value: object, issue_type: str | None) -> bool:
+    return (
+        isinstance(value, str)
+        and bool(issue_type)
+        and value.lower() == issue_type.lower()
+    )
+
+
+def _evaluate_row(found: dict | None, owner: dict) -> dict:
+    """Say whether one class row is thin; raises ``TableError``."""
+    idle = owner["primary_idle_s"]
+    entry = active = None
+    n = 0
+    if found is not None and idle is not None:
+        entry = next(
+            (
+                e
+                for e in found.get("by_threshold") or []
+                if isinstance(e, dict) and e.get("idle_seconds") == idle
+            ),
+            None,
+        )
+        active = _figure(entry, "active_hours")
+        n = _n(active)
+    elif found is not None:
+        n = found.get("n_records")
+        if not _int_at_least(n, 0):
+            raise TableError("invalid")
+    thin = n == 0 or not owner["ready"] or n < owner["floor"]
+    return {
+        "class": found,
+        "entry": entry,
+        "active": active,
+        "n": n,
+        "thin": thin,
+        "level": None,
+    }
+
+
+def evaluate_class(table: dict, issue_type: str | None, word: str, owner: dict) -> dict:
+    """Look the class up level by level; raises ``TableError``.
+
+    The levels are the exact class, then the pooled class of the same word
+    (``issue_type`` null). The first level that is not thin is the one used and
+    ``level`` names it (``exact`` or ``pooled``). When no level reaches the floor
+    the exact class is returned, thin, with ``level`` None; the pooled row is not
+    read at all while an owner value is not set (every level is thin then).
+    """
+    classes = table["family"]["classes"]
+    exact = next(
+        (
+            c
+            for c in classes
+            if c.get("complexity") == word
+            and _same_type(c.get("issue_type"), issue_type)
+        ),
+        None,
+    )
+    evaluated = _evaluate_row(exact, owner)
+    if not evaluated["thin"]:
+        return dict(evaluated, level="exact")
+    if owner["ready"]:
+        pooled = next(
+            (
+                c
+                for c in classes
+                if c.get("complexity") == word and c.get("issue_type") is None
+            ),
+            None,
+        )
+        fallback = _evaluate_row(pooled, owner)
+        if not fallback["thin"]:
+            return dict(fallback, level="pooled")
+    return evaluated
+
+
+def _spread(figure: dict | None) -> dict:
+    n = _n(figure)
+    return {"p50": _num(_dec(figure["p50"])) if n else None, "n": n}
+
+
+def class_figures(evaluated: dict, owner: dict) -> dict:
+    """``working_time`` and ``overhead`` of a class that is not thin."""
+    cls, entry, active = evaluated["class"], evaluated["entry"], evaluated["active"]
+    elapsed = _figure(cls, f"elapsed_{owner['clock_end']}_hours")
+    overhead = {
+        name: {
+            "hours": _spread(_figure(entry, f"{name}_hours")),
+            "share": _spread(_figure(entry, f"{name}_share")),
+        }
+        for name in COMPONENTS
+    }
+    working = {
+        "active_hours": {
+            **_spread(active),
+            "idle_s": owner["primary_idle_s"],
+        },
+        "elapsed_hours": {**_spread(elapsed), "clock_end": owner["clock_end"]},
+    }
+    return {"working_time": working, "overhead": overhead}
+
+
+def step_ratio(
+    table: dict,
+    issue_type: str | None,
+    word: str,
+    owner: dict,
+    pooled: bool = False,
+) -> dict | None:
+    """The ratio of the class to the next-lower class, or None (R2-1).
+
+    ``pooled`` reads the entry of the pooled level (``issue_type`` null).
+    """
+    for entry in table["family"]["ratios"]:
+        same = (
+            entry.get("issue_type") is None
+            if pooled
+            else _same_type(entry.get("issue_type"), issue_type)
+        )
+        if (
+            entry.get("figure") == "active_hours"
+            and entry.get("idle_seconds") == owner["primary_idle_s"]
+            and entry.get("complexity") == word
+            and same
+        ):
+            n, lower = entry.get("n"), entry.get("n_lower")
+            floor = owner["floor"]
+            if (
+                _int_at_least(n, floor)
+                and _int_at_least(lower, floor)
+                and _is_num(entry.get("ratio"))
+            ):
+                return {
+                    "ratio": _num(_dec(entry["ratio"])),
+                    "n": n,
+                    "n_lower": lower,
+                    "lower_complexity": entry.get("lower_complexity"),
+                    "figure": "active_hours",
+                    "idle_s": owner["primary_idle_s"],
+                }
+            return None
+    return None
+
+
+def allowance_amounts(
+    owner: dict, active_p50: decimal.Decimal, elapsed_p50: decimal.Decimal | None
+) -> dict | None:
+    """Hours the allowance adds for each component, or None when not computable."""
+    form, value = owner["allowance_form"], owner["allowance"]
+    if form == "total_share":
+        return {"total": _round6(_EXACT.multiply(active_p50, _dec(value)))}
+    if form == "share_per_component":
+        return {
+            name: _round6(_EXACT.multiply(active_p50, _dec(value[name])))
+            for name in COMPONENTS
+        }
+    if elapsed_p50 is None:
+        return None
+    days = _EXACT.divide(elapsed_p50, decimal.Decimal(24))
+    return {
+        name: _round6(_EXACT.multiply(_dec(value[name]), days)) for name in COMPONENTS
+    }
+
+
+def _allowance_state(owner: dict, added: dict | None, cause: str | None) -> dict:
+    state = owner["allowance_status"]
+    return {
+        "state": state,
+        "form": owner["allowance_form"] if state != "not set" else None,
+        "value": owner["allowance"] if state != "not set" else None,
+        "added_hours": (
+            None if added is None else {k: _num(v) for k, v in added.items()}
+        ),
+        "cause": cause or owner["allowance_cause"],
+    }
+
+
+def _allowance_clause(owner: dict) -> str:
+    state = owner["allowance_status"]
+    if state == "set":
+        value = json.dumps(owner["allowance"], sort_keys=True, separators=(",", ":"))
+        return f"allowance {owner['allowance_form']} {value}"
+    if state == "invalid":
+        return f"allowance invalid ({owner['allowance_cause']})"
+    return "allowance not set"
+
+
+def _type_of(summary_text: str) -> str | None:
+    """The issue type of the ``- Type:`` line, or None when it is not a word."""
+    match = _TYPE_LINE.search(summary_text)
+    if not match or not _TYPE_VALUE.match(match.group("value")):
+        return None
+    value = match.group("value")
+    return value[:1].upper() + value[1:]
+
+
+def _read_json(path: str) -> tuple[object, str | None]:
+    try:
+        return json.loads(Path(path).read_text(encoding="utf-8")), None
+    except (OSError, ValueError) as exc:
+        reason = exc.strerror if isinstance(exc, OSError) and exc.strerror else exc
+        return None, f"cannot read {path}: {reason}"
+
+
+def _usable_breakdown(data: object) -> tuple[list | None, decimal.Decimal | None, str]:
+    """``(pieces, exact total, cause)`` of a ``validate-breakdown`` result."""
+    if not isinstance(data, dict) or data.get("valid") is not True:
+        cause = data.get("cause") if isinstance(data, dict) else None
+        return None, None, f"validated result is not valid: {cause}"
+    pieces = data.get("pieces")
+    total = decimal.Decimal(0)
+    if not isinstance(pieces, list) or not pieces:
+        return None, None, "validated result has no pieces"
+    for piece in pieces:
+        hours = piece.get("hours") if isinstance(piece, dict) else None
+        if (
+            not _text(piece.get("id") if isinstance(piece, dict) else None)
+            or not _text(piece.get("kind"))
+            or not isinstance(hours, str)
+            or not _HOURS_NUMBER.match(hours)
+            or decimal.Decimal(hours) <= 0
+            or not isinstance(piece.get("paths"), list)
+            or not all(isinstance(p, str) for p in piece["paths"])
+            or not isinstance(piece.get("text"), str)
+        ):
+            return None, None, "validated result holds a malformed piece"
+        total = _EXACT.add(total, decimal.Decimal(hours))
+    if data.get("total") != format_decimal(total):
+        return None, None, "validated total does not equal the sum of its pieces"
+    return pieces, total, ""
+
+
+def _usable_word(data: object) -> tuple[bool, str | None, str | None]:
+    """``(usable, word, basis_hint)`` of a ``classify`` result."""
+    if not isinstance(data, dict):
+        return False, None, None
+    word, hint = data.get("word"), data.get("basis_hint")
+    ok = (word is None or word in (COMPLEX, NOT_COMPLEX)) and (
+        hint is None or isinstance(hint, str)
+    )
+    return ok, word, hint
+
+
+def _piece_line(piece: dict) -> str:
+    paths = ", ".join(piece["paths"])
+    return f"- {piece['id']} | {piece['kind']} | {piece['hours']} hours | {paths} | {piece['text']}"
+
+
+def _class_basis(key: str, evaluated: dict, owner: dict, header: dict) -> str:
+    """The class form of ``Estimate basis:`` (before the owner and allowance parts)."""
+    n, active = evaluated["n"], evaluated["active"]
+    snapshot = f"snapshot {header['snapshot_date']} {header['source_commit'][:7]}"
+    if n == 0:
+        return f"no records for class {key}"
+    if evaluated["thin"]:
+        observed = ""
+        if n >= 3 and active is not None:
+            low, high = _show(_dec(active["min"])), _show(_dec(active["max"]))
+            observed = f", observed {low}-{high} h"
+        return f"thin evidence (class {key}, n={n}{observed}, {snapshot})"
+    rng = ""
+    if owner["range_quantiles"] is not None:
+        lo, hi = _range(active, owner)
+        rng = f", range {_show(lo)}-{_show(hi)} h"
+    return f"reference class {key} (n={n}, p50 {_show(_dec(active['p50']))}{rng}, {snapshot})"
+
+
+def _range(active: dict, owner: dict) -> tuple[decimal.Decimal, decimal.Decimal]:
+    a, b = (_dec(active[q]) for q in owner["range_quantiles"])
+    return min(a, b), max(a, b)
+
+
+def _block(
+    phase: int, pieces: list | None, total: str | None, basis: str, check: str | None
+) -> str:
+    if pieces is None:
+        body = [f"- Estimate basis: {basis}"]
+    else:
+        tail = ", not used for routing" if phase == 1 else ""
+        body = [f"{HEADING}{tail})", ""]
+        body += [_piece_line(p) for p in pieces]
+        body += [f"- Total: {total} hours", "", f"- Estimate basis: {basis}"]
+        if check is not None:
+            body.append(f"- Estimate check: {check}")
+    return "\n".join([BEGIN_MARKER, *body, END_MARKER])
+
+
+def _place_block(text: str, block: str) -> str | None:
+    """Replace the marked block or add it at the end; None when markers are bad."""
+    begins, ends = text.count(BEGIN_MARKER), text.count(END_MARKER)
+    if begins == 0 and ends == 0:
+        base = text.rstrip("\n")
+        return f"{base}\n\n{block}\n" if base else f"{block}\n"
+    start, end = text.find(BEGIN_MARKER), text.find(END_MARKER)
+    if begins != 1 or ends != 1 or start > end:
+        return None
+    return text[:start] + block + text[end + len(END_MARKER) :]
+
+
+def _set_line(text: str, pattern: re.Pattern, line: str) -> tuple[str, bool]:
+    """Replace the one line the pattern finds; leave the text alone otherwise."""
+    if len(pattern.findall(text)) != 1:
+        return text, False
+    return pattern.sub(lambda _m: line, text, count=1), True
+
+
+def _outcome(**fields: object) -> dict:
+    keys = (
+        "status",
+        "phase",
+        "class_key",
+        "thin",
+        "working_time",
+        "overhead",
+        "step_ratio",
+        "projected_hours",
+        "allowance_state",
+        "basis",
+        "check",
+        "headline",
+        "level",
+    )
+    return {key: fields.get(key) for key in keys}
+
+
+def _phase(block: dict, override: int | None) -> int:
+    phase = override if override is not None else block.get("phase")
+    ok = phase in (1, 2, 3) and not isinstance(phase, bool)
+    return phase if ok else 1
+
+
+def _refusal(text: str) -> dict | None:
+    """FR-16: a summary with two of a line is refused and left untouched."""
+    for pattern, label in (
+        (_EFFORT_LINE, "Effort estimate"),
+        (_COMPLEXITY_LINE, "Complexity"),
+    ):
+        if len(pattern.findall(text)) > 1:
+            return {"status": "refused", "cause": f"two {label} lines"}
+    return None
+
+
+def _read_table(
+    table_path: str, repo: str, root: str, constants_text: str | None, block: dict
+) -> tuple[dict | None, str | None]:
+    """Read the table bytes once and check them: ``(table, None)`` or ``(None, cause)``."""
+    try:
+        raw = read_table_bytes(table_path)
+    except OSError:
+        return None, "missing"
+    path = block.get("registry_path")
+    try:
+        return check_table(raw, repo, root, constants_text, path), None
+    except TableError as exc:
+        return None, str(exc)
+
+
+def _range_check(evaluated: dict, owner: dict, total: decimal.Decimal) -> str | None:
+    """The ``Estimate check:`` text (FR-22), or None when the Total is in range."""
+    if owner["range_quantiles"] is None:
+        return None
+    lo, hi = _range(evaluated["active"], owner)
+    if lo <= total <= hi:
+        return None
+    first, second = owner["range_quantiles"]
+    return (
+        f"Total {format_decimal(total)} hours is outside the class range "
+        f"{_show(lo)}-{_show(hi)} h ({first} to {second} of active hours "
+        f"at {owner['primary_idle_s']} s)"
+    )
+
+
+def _look_up(
+    outcome: dict,
+    table: dict | None,
+    failure: str | None,
+    block: dict,
+    summary_text: str,
+    classified: tuple[str | None, str | None],
+    total: decimal.Decimal,
+) -> dict:
+    """Look the class up in the checked table and fill ``outcome``.
+
+    Returns ``{"basis", "table", "owner", "evaluated", "projected", "check"}``.
+    """
+    word, hint = classified
+    state = {
+        "basis": None,
+        "table": table,
+        "owner": owner_values(block, None),
+        "evaluated": None,
+        "projected": None,
+        "check": None,
+    }
+    if table is None:
+        state["basis"] = f"no table: {failure}"
+        return state
+    header = table["header"]
+    owner = owner_values(block, header["policies"]["idle_thresholds_s"])
+    state["owner"] = owner
+    if word is None:
+        state["basis"] = hint or "estimate job: the classified result has no word"
+        return state
+    if hint == _NO_PATHS:
+        state["basis"] = _NO_PATHS
+        return state
+    issue_type = _type_of(summary_text)
+    try:
+        evaluated = evaluate_class(table, issue_type, word, owner)
+        figures = None if evaluated["thin"] else class_figures(evaluated, owner)
+        pooled = evaluated["level"] == "pooled"
+        ratio = (
+            None
+            if figures is None
+            else step_ratio(table, issue_type, word, owner, pooled)
+        )
+    except TableError as exc:
+        state["basis"] = f"no table: {exc}"
+        return state
+    state["evaluated"] = evaluated
+    outcome["class_key"] = {"issue_type": issue_type, "complexity": word}
+    outcome["thin"] = evaluated["thin"]
+    outcome["level"] = evaluated["level"]
+    key = f"all types, {word}" if pooled else f"{issue_type or 'unknown'}, {word}"
+    parts = [_class_basis(key, evaluated, owner, header)]
+    missing = list(owner["missing"])
+    if outcome["phase"] >= 2 and word == NOT_COMPLEX and owner["band"] is None:
+        missing.append("band_simple_medium_h")
+    if missing:
+        parts.append("owner values not set: " + ", ".join(missing))
+    added = cause = None
+    if figures is not None:
+        outcome["working_time"] = figures["working_time"]
+        outcome["overhead"] = figures["overhead"]
+        outcome["step_ratio"] = ratio
+        active_p50 = _dec(evaluated["active"]["p50"])
+        elapsed = figures["working_time"]["elapsed_hours"]["p50"]
+        if owner["allowance_status"] != "set":
+            state["projected"] = active_p50
+        else:
+            elapsed_p50 = None if elapsed is None else _dec(elapsed)
+            added = allowance_amounts(owner, active_p50, elapsed_p50)
+            if added is None:
+                cause = "no elapsed figure for the class"
+            else:
+                none = decimal.Decimal(0)
+                state["projected"] = active_p50 + sum(added.values(), none)
+        state["check"] = _range_check(evaluated, owner, total)
+    outcome["allowance_state"] = _allowance_state(owner, added, cause)
+    parts.append(_allowance_clause(owner))
+    state["basis"] = "; ".join(parts)
+    return state
+
+
+def _headline(
+    phase: int, text: str, total: decimal.Decimal, word: str | None, state: dict
+) -> tuple[str, dict]:
+    """Apply the headline rules of the phase; return ``(text, headline)``."""
+    if phase == 1:
+        return text, {"source": "unchanged", "hours": None, "complexity": None}
+    owner, evaluated, table = state["owner"], state["evaluated"], state["table"]
+    hours, source = format_decimal(total), "total"
+    if (
+        phase == 3
+        and evaluated is not None
+        and not evaluated["thin"]
+        and table["header"]["adopted_arm"] is not None
+    ):
+        hours, source = format_decimal(_dec(evaluated["active"]["p50"])), "class_p50"
+    line = f"- Effort estimate: {hours} hours"
+    text, hours_done = _set_line(text, _EFFORT_LINE, line)
+    new_word = None
+    if word == COMPLEX:
+        new_word = "complex"
+    elif word == NOT_COMPLEX and owner["band"] is not None:
+        new_word = "simple" if total <= owner["band"] else "medium"
+    word_done = False
+    if new_word is not None:
+        line = f"- Complexity: {new_word}"
+        text, word_done = _set_line(text, _COMPLEXITY_LINE, line)
+    headline = {
+        "source": source,
+        "hours": hours if hours_done else None,
+        "complexity": new_word if word_done else None,
+    }
+    return text, headline
+
+
+def apply_estimate(
+    summary: str,
+    validated: str,
+    classified: str,
+    table_path: str,
+    constants: str,
+    repo: str,
+    root: str,
+    phase_override: int | None = None,
+) -> dict:
+    """Write the estimate block of ``summary`` and return the result."""
+    constants_text, block = load_constants(constants)
+    phase = _phase(block, phase_override)
+    try:
+        text = Path(summary).read_bytes().decode("utf-8")
+    except (OSError, UnicodeDecodeError) as exc:
+        reason = exc.strerror if isinstance(exc, OSError) and exc.strerror else exc
+        failed = _outcome(
+            status="failed", phase=phase, basis="no table: summary unreadable"
+        )
+        return dict(failed, cause=f"cannot read the summary {summary}: {reason}")
+    refusal = _refusal(text)
+    if refusal is not None:
+        return refusal
+
+    outcome = _outcome(status="ok", phase=phase)
+    outcome["headline"] = {"source": "unchanged", "hours": None, "complexity": None}
+    pieces, total, cause = _usable_breakdown(_read_json(validated)[0])
+    usable, word, hint = _usable_word(_read_json(classified)[0])
+    if pieces is None or total is None or not usable:
+        cause = cause or "the classified result is unusable"
+        outcome["basis"] = f"estimate job: {cause}"
+        block_text = _block(phase, None, None, outcome["basis"], None)
+        return _finish(summary, text, block_text, outcome)
+
+    table, failure = _read_table(table_path, repo, root, constants_text, block)
+    state = _look_up(outcome, table, failure, block, text, (word, hint), total)
+    text, headline = _headline(phase, text, total, word, state)
+    basis = state["basis"]
+    if phase == 3 and headline["source"] == "total" and state["evaluated"]:
+        basis = f"{NO_ADOPTED}; {basis}"
+    projected = state["projected"]
+    outcome.update(
+        headline=headline,
+        basis=basis,
+        check=state["check"],
+        projected_hours=None if projected is None else _num(projected),
+    )
+    block_text = _block(phase, pieces, format_decimal(total), basis, state["check"])
+    return _finish(summary, text, block_text, outcome)
+
+
+def _finish(path: str, text: str, block: str, outcome: dict) -> dict:
+    """Place the block into the text and write the file; a failure is a result."""
+    placed = _place_block(text, block)
+    if placed is None:
+        return {
+            "status": "refused",
+            "cause": "the estimate markers are not one begin marker then one end marker",
+        }
+    target = Path(path)
+    scratch = target.with_name(target.name + ".estimate-tmp")
+    try:
+        scratch.write_bytes(placed.encode("utf-8"))
+        scratch.replace(target)
+    except OSError as exc:
+        return dict(outcome, status="failed", cause=f"cannot write the summary: {exc}")
+    return outcome
+
+
+def cmd_apply(args: argparse.Namespace) -> int:
+    result = apply_estimate(
+        args.summary,
+        args.validated,
+        args.classified,
+        args.table,
+        args.constants,
+        args.repo,
+        args.root,
+        args.phase_override,
+    )
+    print(json.dumps(result))
+    return 0
+
+
 def cmd_validate_breakdown(args: argparse.Namespace) -> int:
     print(json.dumps(validate_breakdown_file(args.input)))
     return 0
@@ -501,6 +1532,20 @@ def build_parser() -> argparse.ArgumentParser:
     classify.add_argument("--constants", default=None, metavar="ESTIMATE_MD")
     classify.add_argument("--registry", default=None, metavar="REGISTRY_JSON")
     classify.set_defaults(func=cmd_classify)
+    apply = commands.add_parser(
+        "apply",
+        help="look the class up in the table and write the estimate block",
+    )
+    apply.add_argument("--summary", required=True, metavar="SUMMARY_MD")
+    apply.add_argument("--run", required=True, metavar="RUN_ID")
+    apply.add_argument("--validated", required=True, metavar="VALIDATED_JSON")
+    apply.add_argument("--classified", required=True, metavar="CLASSIFIED_JSON")
+    apply.add_argument("--table", required=True, metavar="TABLE_JSON")
+    apply.add_argument("--constants", required=True, metavar="ESTIMATE_MD")
+    apply.add_argument("--repo", required=True, metavar="OWNER/REPO")
+    apply.add_argument("--root", required=True, metavar="REPO_ROOT")
+    apply.add_argument("--phase-override", type=int, choices=(1, 2, 3), default=None)
+    apply.set_defaults(func=cmd_apply)
     return parser
 
 
diff --git a/tests/skills/test_issue_estimate_apply.py b/tests/skills/test_issue_estimate_apply.py
new file mode 100644
index 000000000..b41fdea2a
--- /dev/null
+++ b/tests/skills/test_issue_estimate_apply.py
@@ -0,0 +1,1689 @@
+"""Behavior tests for ``apply`` of the /sc:issue estimate lookup script.
+
+Enforcement type: EXECUTABLE (script behavior). The script is loaded by path, as
+test_issue_estimate_lookup.py does, and the exit-code and stdout contract is also
+checked through a real subprocess. Every fixture (table, registry, constants file,
+summary) is built in ``tmp_path`` with correct hashes, so the tests do not depend
+on the untracked ``.dev/estimation/`` folder; one test runs ``apply`` against the
+shipped table and skips when the real registry is absent.
+"""
+
+import hashlib
+import importlib.util
+import json
+import os
+import re
+import shutil
+import subprocess
+import sys
+from decimal import Decimal
+from pathlib import Path
+from types import SimpleNamespace
+
+import pytest
+
+from superclaude.cli.estimate import estimate_table
+
+_REPO_ROOT = Path(__file__).resolve().parents[2]
+_SKILL = _REPO_ROOT / "src/superclaude/skills/sc-issue-protocol"
+_SCRIPT = _SKILL / "scripts/estimate_lookup.py"
+_SHIPPED_TABLE = _SKILL / "data/estimate-table.json"
+_SHIPPED_CONSTANTS = _SKILL / "refs/estimate.md"
+_REAL_REGISTRY = _REPO_ROOT / ".dev/estimation/subsystems.json"
+_spec = importlib.util.spec_from_file_location("estimate_lookup_apply", _SCRIPT)
+el = importlib.util.module_from_spec(_spec)
+_spec.loader.exec_module(el)
+
+# The write verbs of test_worker_contract.py (WRITE_VERB_RE), pinned here as a literal.
+_WRITE_VERBS = re.compile(
+    r"\b(?:git(?:\s+-C\s+\S+)?\s+(?:add|commit|push|merge|stash|update-ref"
+    r"|worktree\s+(?:add|remove))|gh\s+(?:pr|api))(?![\w-])"
+)
+
+REPO = "Owner/Repo"
+DATE = "2026-11-30"
+SHORT = "44e8773"
+SOURCE_COMMIT = "44e87731900b9f092110659e434603a23dafc869"
+SNAPSHOT = f"snapshot {DATE} {SHORT}"
+RESULT_KEYS = {
+    "status",
+    "phase",
+    "class_key",
+    "thin",
+    "working_time",
+    "overhead",
+    "step_ratio",
+    "projected_hours",
+    "allowance_state",
+    "basis",
+    "check",
+    "headline",
+    "level",
+}
+BEGIN, END = el.BEGIN_MARKER, el.END_MARKER
+
+# Owner values with the floor, the idle threshold and the clock end set (illustration).
+OWNERS = {
+    "phase": 1,
+    "floor": 3,
+    "registry_path": "registry.json",
+    "table_path": "data/estimate-table.json",
+    "primary_idle_s": 900,
+    "clock_end": "merge",
+    "band_simple_medium_h": None,
+    "range_quantiles": None,
+    "allowance_form": None,
+    "allowance": None,
+}
+NULL_OWNERS = dict(
+    OWNERS,
+    floor=None,
+    primary_idle_s=None,
+    clock_end=None,  # as shipped
+)
+SHARES = {"human_wait": 0.5, "interruption": 0.25, "downtime": 0.125}
+
+SUMMARY = """# Summary: #1 a test issue
+
+- Issue: https://example.test/1
+- Type: bug
+- Complexity: medium (rubric: `refs/claim.md`)
+- Effort estimate: 6 hours
+- spec-route: design - a reason
+
+## What the issue asks for
+
+Some words.
+"""
+PROSE = (
+    "# Estimate definitions\n\nDefinition: subsystem. Some words.\n\n## Constants\n\n"
+)
+TAIL = "\n| Key | Meaning |\n|---|---|\n| `phase` | the phase |\n"
+
+
+# --- fixture builders -------------------------------------------------------------
+
+
+def _fig(n, p50=None, **stats):
+    if not n:
+        return {"n": 0, "min": None, "p25": None, "p50": None, "p75": None, "max": None}
+    figure = {"n": n, "min": p50, "p25": p50, "p50": p50, "p75": p50, "max": p50}
+    figure.update(stats)
+    return figure
+
+
+def _entry(idle, n, active):
+    return {
+        "idle_seconds": idle,
+        "active_hours": active,
+        "human_wait_hours": _fig(n, 1.0),
+        "human_wait_share": _fig(n, 0.1),
+        "interruption_hours": _fig(n, 2.0),
+        "interruption_share": _fig(n, 0.2),
+        "downtime_hours": _fig(n, 3.0),
+        "downtime_share": _fig(n, 0.3),
+        "overhead_hours": _fig(n, 6.0),
+        "overhead_share": _fig(n, 0.6),
+    }
+
+
+def _class(issue_type, word, n, active, merge=48.0, close=72.0):
+    decoy = _entry(300, n, _fig(n, 99.0))  # a wrong threshold must never be used
+    return {
+        "issue_type": issue_type,
+        "complexity": word,
+        "n_records": n,
+        "by_threshold": [decoy, _entry(900, n, active)],
+        "elapsed_merge_hours": _fig(n, merge),
+        "elapsed_close_hours": _fig(n, close),
+    }
+
+
+def _ratio(issue_type, word, lower, n, n_lower, ratio, idle=900):
+    return {
+        "issue_type": issue_type,
+        "complexity": word,
+        "lower_complexity": lower,
+        "figure": "active_hours",
+        "idle_seconds": idle,
+        "n": n,
+        "n_lower": n_lower,
+        "ratio": ratio,
+    }
+
+
+def _family():
+    classes = [
+        _class("Bug", "not-complex", 6, _fig(6, 2.0, min=1.0, max=3.0)),
+        _class("Bug", "complex", 5, _fig(5, 6.0, min=3.0, p25=4.0, p75=9.0, max=10.0)),
+        _class("Feature", "not-complex", 4, _fig(4, 3.0, min=1.0, max=5.0)),
+        _class("Feature", "complex", 2, _fig(2, 9.0, min=8.0, max=10.0)),
+        _class("Task", "complex", 1, _fig(1, 5.0)),
+        _class("Docs", "not-complex", 2, _fig(2, 1.0)),
+        _class("Docs", "complex", 5, _fig(5, 4.0)),
+        # Pooled row (issue_type null): below the floor of 3, so it never serves; the
+        # tests of the coarser level raise it with ``_pooled``.
+        _class(None, "complex", 2, _fig(2, 4.5)),
+    ]
+    ratios = [
+        _ratio("Bug", "complex", "not-complex", 5, 6, 3.0),
+        _ratio("Bug", "complex", "not-complex", 5, 6, 9.0, idle=300),
+        _ratio("Docs", "complex", "not-complex", 5, 2, 4.0),
+    ]
+    return {
+        "name": "fixture",
+        "class_key": ["issue_type", "complex_or_not_complex"],
+        "words": ["not-complex", "complex"],
+        "classes": classes,
+        "ratios": ratios,
+    }
+
+
+def _breakdown(*hours):
+    lines = [
+        f"- p{i} | code | {h} hours | src/a.py | text" for i, h in enumerate(hours)
+    ]
+    total = sum(Decimal(str(h)) for h in hours)
+    return "\n".join(["# Effort breakdown", *lines, f"- Total: {total} hours"]) + "\n"
+
+
+def _write_env(tmp_path, owners=None, hours=(4, 3), word="complex", hint=None, **kw):
+    """Write constants, registry, table, validated and classified files."""
+    root = tmp_path
+    root.mkdir(parents=True, exist_ok=True)
+    owners = dict(OWNERS if owners is None else owners)
+    registry = root / "registry.json"
+    registry.write_text('{"repository": "Owner/Repo"}\n')
+    constants = root / "estimate.md"
+    constants.write_text(_with_block(owners))
+    header = {
+        "schema_version": "1",
+        "snapshot_date": DATE,
+        "source_commit": SOURCE_COMMIT,
+        "dataset_sha256": "d" * 64,
+        "registry_sha256": hashlib.sha256(registry.read_bytes()).hexdigest(),
+        "definitions_sha256": estimate_table.definitions_hash(constants.read_text()),
+        "repositories_covered": [REPO],
+        "policies": {
+            "gap_rule": "min(gap, T)",
+            "idle_thresholds_s": [300, 900, 1800],
+            "primary_idle_s": None,
+            "clock_end": None,
+            "range_quantiles": ["p25", "p50", "p75"],
+        },
+        "adopted_arm": kw.get("adopted_arm"),
+    }
+    table = root / "table.json"
+    table.write_text(json.dumps({"header": header, "families": [_family()]}))
+    out = root / "output.md"
+    out.write_text(_breakdown(*hours))
+    validated = root / "validated.json"
+    validated.write_text(json.dumps(el.parse_breakdown(out.read_text())))
+    classified = root / "classified.json"
+    classified.write_text(json.dumps(_classified(word, hint)))
+    summary = root / "summary.md"
+    summary.write_text(kw.get("summary", SUMMARY))
+    return SimpleNamespace(
+        root=root,
+        registry=registry,
+        constants=constants,
+        table=table,
+        validated=validated,
+        classified=classified,
+        summary=summary,
+    )
+
+
+def _with_block(owners):
+    block = json.dumps({"estimate_constants": owners}, indent=2)
+    return f"{PROSE}```json\n{block}\n```\n{TAIL}"
+
+
+def _classified(word, hint=None):
+    entries = ["a", "b"] if word == "complex" else ["a"]
+    return {
+        "entries": entries if word else [],
+        "count": len(entries) if word else 0,
+        "complex": word == "complex",
+        "word": word,
+        "basis_hint": hint,
+    }
+
+
+def _apply(env, phase=None, repo=REPO):
+    return el.apply_estimate(
+        str(env.summary),
+        str(env.validated),
+        str(env.classified),
+        str(env.table),
+        str(env.constants),
+        repo,
+        str(env.root),
+        phase,
+    )
+
+
+def _block_of(text):
+    return text[text.index(BEGIN) : text.index(END) + len(END)]
+
+
+def _line(text, label):
+    found = [x for x in text.splitlines() if x.startswith(f"- {label}:")]
+    assert len(found) == 1, found
+    return found[0]
+
+
+def _basis(env):
+    return _line(env.summary.read_text(), "Estimate basis")[len("- Estimate basis: ") :]
+
+
+def _edit_table(env, change):
+    data = json.loads(env.table.read_text())
+    change(data)
+    env.table.write_text(json.dumps(data))
+
+
+def _summary_with_type(type_text):
+    return SUMMARY.replace("- Type: bug", f"- Type: {type_text}")
+
+
+# --- the result and the block -----------------------------------------------------
+
+
+def test_result_has_exactly_the_result_keys_and_prints_as_json(tmp_path):
+    env = _write_env(tmp_path)
+    result = _apply(env)
+    assert set(result) == RESULT_KEYS
+    assert json.loads(json.dumps(result)) == result
+
+
+def test_phase_1_writes_the_block_and_leaves_both_headline_lines_byte_identical(
+    tmp_path,
+):
+    env = _write_env(tmp_path)
+    before = env.summary.read_text()
+    result = _apply(env)
+    after = env.summary.read_text()
+    assert result["status"] == "ok" and result["phase"] == 1
+    assert _line(after, "Effort estimate") == _line(before, "Effort estimate")
+    assert _line(after, "Complexity") == _line(before, "Complexity")
+    assert result["headline"] == {
+        "source": "unchanged",
+        "hours": None,
+        "complexity": None,
+    }
+    # everything outside the block is the original text
+    assert after.replace(_block_of(after), "").strip() == before.strip()
+    block = _block_of(after)
+    assert block.startswith(
+        f"{BEGIN}\n## Effort breakdown (worker estimate, not measured"
+    )
+    assert "not used for routing)" in block
+    assert block.endswith(END)
+    assert "- p0 | code | 4 hours | src/a.py | text" in block
+    assert "- Total: 7 hours" in block
+
+
+def test_running_apply_twice_is_idempotent_in_every_phase(tmp_path):
+    for phase in (1, 2, 3):
+        owners = OWNERS | {"band_simple_medium_h": 5}
+        env = _write_env(tmp_path / f"p{phase}", owners=owners, word="not-complex")
+        first = _apply(env, phase)
+        once = env.summary.read_bytes()
+        second = _apply(env, phase)
+        assert env.summary.read_bytes() == once
+        assert first == second
+
+
+def test_markers_present_are_replaced_in_place_and_text_around_is_kept(tmp_path):
+    env = _write_env(tmp_path)
+    env.summary.write_text(
+        SUMMARY + f"\n{BEGIN}\nstale block\n{END}\n\n## After\n\nkept words\n"
+    )
+    _apply(env)
+    text = env.summary.read_text()
+    assert "stale block" not in text and text.count(BEGIN) == 1
+    assert text.endswith(f"{END}\n\n## After\n\nkept words\n")
+    assert text.startswith(SUMMARY)
+
+
+@pytest.mark.parametrize(
+    "marks", [BEGIN, END, f"{END}\n{BEGIN}", f"{BEGIN}\n{BEGIN}\n{END}"]
+)
+def test_broken_markers_are_refused_and_the_summary_is_untouched(tmp_path, marks):
+    env = _write_env(tmp_path)
+    env.summary.write_text(SUMMARY + f"\n{marks}\n")
+    before = env.summary.read_bytes()
+    result = _apply(env)
+    assert result["status"] == "refused" and "marker" in result["cause"]
+    assert env.summary.read_bytes() == before
+
+
+@pytest.mark.parametrize(
+    "label,line",
+    [
+        ("Effort estimate", "- Effort estimate: 9 hours"),
+        ("Complexity", "- Complexity: simple"),
+    ],
+)
+def test_two_headline_lines_are_refused_and_the_summary_is_untouched(
+    tmp_path, label, line
+):
+    env = _write_env(tmp_path)
+    env.summary.write_text(SUMMARY + f"\n{line}\n")
+    before = env.summary.read_bytes()
+    for phase in (1, 2, 3):
+        assert _apply(env, phase) == {
+            "status": "refused",
+            "cause": f"two {label} lines",
+        }
+    assert env.summary.read_bytes() == before
+
+
+def test_the_refusal_text_for_two_effort_estimate_lines(tmp_path):
+    env = _write_env(tmp_path)
+    env.summary.write_text(SUMMARY + "\n- Effort estimate: 9 hours\n")
+    assert _apply(env) == {"status": "refused", "cause": "two Effort estimate lines"}
+
+
+def test_unreadable_summary_is_a_result_and_nothing_is_written(tmp_path):
+    env = _write_env(tmp_path)
+    env.summary.unlink()
+    result = _apply(env)
+    assert (
+        result["status"] == "failed"
+        and result["basis"] == "no table: summary unreadable"
+    )
+    assert "cannot read the summary" in result["cause"]
+    assert not env.summary.exists()
+    env.summary.write_bytes(b"\xff\xfe not utf-8")
+    assert _apply(env)["status"] == "failed"
+
+
+def test_summary_without_the_headline_lines_gets_them_added_nowhere(tmp_path):
+    env = _write_env(tmp_path, summary="# Summary\n\n- Type: bug\n")
+    result = _apply(env, 2)
+    text = env.summary.read_text()
+    assert "- Effort estimate:" not in text and "- Complexity:" not in text
+    assert (
+        result["headline"]["hours"] is None and result["headline"]["complexity"] is None
+    )
+
+
+# --- no table: every cause --------------------------------------------------------
+
+
+def _expect_no_table(env, cause, phase=None):
+    before = env.summary.read_text()
+    result = _apply(env, phase)
+    text = env.summary.read_text()
+    assert result["status"] == "ok"
+    assert result["basis"] == f"no table: {cause}"
+    assert _basis(env) == f"no table: {cause}"
+    assert result["working_time"] is None and result["projected_hours"] is None
+    assert result["thin"] is None and result["class_key"] is None
+    assert "- Total: 7 hours" in text  # the breakdown is still written
+    return before, text
+
+
+def test_no_table_missing(tmp_path):
+    env = _write_env(tmp_path)
+    env.table.unlink()
+    before, after = _expect_no_table(env, "missing")
+    assert _line(after, "Effort estimate") == _line(before, "Effort estimate")
+
+
+@pytest.mark.parametrize(
+    "raw",
+    [
+        b"not json",
+        b"\xff\xfe",
+        b"[]",
+        b'{"header": 1}',
+        b'{"header": {"schema_version": "1"}, "families": []}',
+        b'{"header": {"schema_version": "1"}, "families": [], "x": NaN}',
+    ],
+)
+def test_no_table_invalid(tmp_path, raw):
+    env = _write_env(tmp_path)
+    env.table.write_bytes(raw)
+    _expect_no_table(env, "invalid")
+
+
+def test_no_table_invalid_when_the_header_misses_a_field(tmp_path):
+    for field in el.HEADER_FIELDS:
+        env = _write_env(tmp_path / field)
+        _edit_table(env, lambda d, f=field: d["header"].pop(f))
+        _expect_no_table(env, "invalid")
+
+
+def test_no_table_invalid_when_the_header_has_an_extra_field(tmp_path):
+    env = _write_env(tmp_path)
+    _edit_table(env, lambda d: d["header"].update(extra="x"))
+    _expect_no_table(env, "invalid")
+
+
+def test_no_table_invalid_when_the_header_holds_a_wrong_type(tmp_path):
+    for change in (
+        lambda h: h.update(repositories_covered="Owner/Repo"),
+        lambda h: h.update(snapshot_date=""),
+        lambda h: h.update(policies={}),
+        lambda h: h["policies"].update(idle_thresholds_s=["900"]),
+    ):
+        env = _write_env(tmp_path / str(id(change)))
+        _edit_table(env, lambda d, c=change: c(d["header"]))
+        _expect_no_table(env, "invalid")
+
+
+def test_no_table_invalid_without_the_structural_family(tmp_path):
+    env = _write_env(tmp_path)
+    _edit_table(env, lambda d: d.update(families=[{"class_key": ["other"]}]))
+    _expect_no_table(env, "invalid")
+
+
+def test_no_table_invalid_when_a_used_figure_is_malformed(tmp_path):
+    env = _write_env(tmp_path)
+
+    def spoil(data):
+        entry = data["families"][0]["classes"][1]["by_threshold"][1]
+        entry["active_hours"] = {"n": 5, "p50": "six"}
+
+    _edit_table(env, spoil)
+    _expect_no_table(env, "invalid")
+
+
+@pytest.mark.parametrize("version", ["2", "", 1])
+def test_no_table_unsupported_schema(tmp_path, version):
+    env = _write_env(tmp_path)
+    _edit_table(env, lambda d: d["header"].update(schema_version=version))
+    _expect_no_table(env, "unsupported schema")
+
+
+def test_no_table_registry_changed_since_table(tmp_path):
+    env = _write_env(tmp_path)
+    env.registry.write_text('{"repository": "Owner/Repo", "changed": true}\n')
+    _expect_no_table(env, f"registry changed since table {DATE}")
+
+
+def test_no_table_registry_unreadable_counts_as_changed(tmp_path):
+    env = _write_env(tmp_path)
+    env.registry.unlink()
+    _expect_no_table(env, f"registry changed since table {DATE}")
+
+
+def test_no_table_definitions_changed_since_table(tmp_path):
+    env = _write_env(tmp_path)
+    env.constants.write_text(env.constants.read_text() + "\nA new sentence.\n")
+    _expect_no_table(env, f"definitions changed since table {DATE}")
+
+
+def test_no_table_definitions_unreadable_counts_as_changed(tmp_path):
+    env = _write_env(tmp_path)
+    env.constants.unlink()
+    _expect_no_table(env, f"definitions changed since table {DATE}")
+
+
+def test_no_table_repository_not_covered(tmp_path):
+    env = _write_env(tmp_path)
+    result = _apply(env, repo="Other/Repo")
+    assert result["basis"] == "no table: repository not covered"
+    assert result["class_key"] is None and result["working_time"] is None
+    assert _basis(env) == "no table: repository not covered"
+
+
+def test_repository_match_ignores_case(tmp_path):
+    env = _write_env(tmp_path)
+    assert not _apply(env, repo=REPO.upper())["basis"].startswith("no table")
+
+
+def test_phase_1_no_table_leaves_the_headline_lines_alone(tmp_path):
+    env = _write_env(tmp_path)
+    env.table.unlink()
+    before = env.summary.read_text()
+    _apply(env, 1)
+    after = env.summary.read_text()
+    assert _line(after, "Effort estimate") == _line(before, "Effort estimate")
+    assert _line(after, "Complexity") == _line(before, "Complexity")
+
+
+def test_phase_2_and_3_no_table_use_the_total_as_the_fallback_headline(tmp_path):
+    for phase in (2, 3):
+        env = _write_env(
+            tmp_path / f"p{phase}", owners=OWNERS | {"band_simple_medium_h": 5}
+        )
+        env.table.unlink()
+        result = _apply(env, phase)
+        text = env.summary.read_text()
+        assert result["basis"] == "no table: missing"  # not replaced in phase 3
+        assert _line(text, "Effort estimate") == "- Effort estimate: 7 hours"
+        assert _line(text, "Complexity") == "- Complexity: complex"
+        assert result["headline"]["source"] == "total"
+
+
+def test_an_owner_value_edit_alone_does_not_change_the_definitions_hash(tmp_path):
+    env = _write_env(tmp_path)
+    shipped = el.definitions_hash(env.constants.read_text())
+    env.constants.write_text(
+        _with_block(
+            OWNERS | {"floor": 9, "allowance_form": "total_share", "allowance": 1}
+        )
+    )
+    assert el.definitions_hash(env.constants.read_text()) == shipped
+    result = _apply(env)
+    assert not result["basis"].startswith("no table")
+    assert "definitions changed" not in result["basis"]
+
+
+def test_definitions_hash_is_the_rule_of_the_package_table_builder(tmp_path):
+    texts = [
+        _with_block(OWNERS),
+        '```json\n{"estimate_constants": {}}\n```\nafter\n',
+        'before\n  ```json\n{"estimate_constants": 1}\n  ```\nafter',
+        '```text\nnote\n```\n```json\n{"estimate_constants": 1}\n```\n',
+        _SHIPPED_CONSTANTS.read_text(encoding="utf-8"),
+    ]
+    for text in texts:
+        assert el.definitions_hash(text) == estimate_table.definitions_hash(text)
+    for bad in ("no block", "```\n{}\n```\n", texts[1] + texts[1]):
+        assert el.definitions_hash(bad) is None
+        with pytest.raises(estimate_table.EstimateTableError):
+            estimate_table.definitions_hash(bad)
+
+
+def test_shipped_table_hashes_match_the_shipped_definitions():
+    header = json.loads(_SHIPPED_TABLE.read_text(encoding="utf-8"))["header"]
+    text = _SHIPPED_CONSTANTS.read_text(encoding="utf-8")
+    assert el.definitions_hash(text) == header["definitions_sha256"]
+
+
+# --- thin evidence and no records -------------------------------------------------
+
+
+def _class_basis(tmp_path, issue_type, word, owners=None):
+    env = _write_env(
+        tmp_path, owners=owners, word=word, summary=_summary_with_type(issue_type)
+    )
+    return _apply(env), env
+
+
+def test_no_records_for_a_class_the_table_does_not_hold(tmp_path):
+    result, env = _class_basis(tmp_path, "Epic", "complex")
+    assert result["thin"] is True and result["working_time"] is None
+    assert result["basis"].startswith("no records for class Epic, complex; ")
+    assert _basis(env) == result["basis"]
+
+
+def test_a_pooled_row_below_the_floor_does_not_serve_an_unknown_class(tmp_path):
+    result, _env = _class_basis(tmp_path, "Epic", "complex")
+    assert result["thin"] is True and "n=40" not in result["basis"]
+    env = _write_env(tmp_path / "x", summary="# Summary\n\n- Type: <feature | bug>\n")
+    result = _apply(env)
+    assert result["basis"].startswith("no records for class unknown, complex")
+    assert result["class_key"] == {"issue_type": None, "complexity": "complex"}
+
+
+@pytest.mark.parametrize(
+    "issue_type,word,n",
+    [("Task", "complex", 1), ("Feature", "complex", 2), ("Docs", "not-complex", 2)],
+)
+def test_thin_with_n_of_one_or_two_shows_n_only(tmp_path, issue_type, word, n):
+    result, env = _class_basis(tmp_path, issue_type, word)
+    expected = f"thin evidence (class {issue_type}, {word}, n={n}, {SNAPSHOT})"
+    assert result["thin"] is True
+    assert result["basis"] == f"{expected}; allowance not set"
+    for banned in ("p50", "range", "observed", "p25", "p75"):
+        assert banned not in result["basis"]
+    assert result["working_time"] is None and result["projected_hours"] is None
+    assert result["overhead"] is None and result["step_ratio"] is None
+
+
+def test_thin_with_n_of_three_or_more_shows_the_observed_minimum_and_maximum(tmp_path):
+    result, _env = _class_basis(
+        tmp_path, "Feature", "not-complex", OWNERS | {"floor": 5}
+    )
+    expected = (
+        f"thin evidence (class Feature, not-complex, n=4, observed 1-5 h, {SNAPSHOT})"
+    )
+    assert result["thin"] is True
+    assert result["basis"] == f"{expected}; allowance not set"
+    assert "p50" not in result["basis"] and result["working_time"] is None
+
+
+def test_a_class_with_n_equal_to_the_floor_is_not_thin(tmp_path):
+    result, _env = _class_basis(
+        tmp_path, "Feature", "not-complex", OWNERS | {"floor": 4}
+    )
+    assert result["thin"] is False
+    assert result["basis"].startswith(
+        f"reference class Feature, not-complex (n=4, p50 3, {SNAPSHOT})"
+    )
+    result, _env = _class_basis(
+        tmp_path / "y", "Feature", "not-complex", OWNERS | {"floor": 5}
+    )
+    assert result["thin"] is True
+
+
+def test_the_issue_type_is_matched_case_insensitively_and_shown_as_the_table_has_it(
+    tmp_path,
+):
+    for text in ("bug", "Bug", "BUG"):
+        env = _write_env(tmp_path / text, summary=_summary_with_type(text))
+        result = _apply(env)
+        assert result["thin"] is False
+        assert result["class_key"]["complexity"] == "complex"
+        assert result["basis"].startswith("reference class ")
+
+
+def test_a_primary_idle_threshold_that_is_not_in_the_table_counts_as_not_set(tmp_path):
+    result, _env = _class_basis(
+        tmp_path, "Bug", "complex", OWNERS | {"primary_idle_s": 600}
+    )
+    assert result["thin"] is True and result["working_time"] is None
+    assert (
+        "owner values not set: primary_idle_s (600 is not one of the table's "
+        "300, 900, 1800)"
+    ) in result["basis"]
+
+
+@pytest.mark.parametrize(
+    "owners,named",
+    [
+        ({"floor": 0}, "floor (must be a whole number of 1 or more)"),
+        ({"floor": 2.5}, "floor (must be a whole number of 1 or more)"),
+        ({"clock_end": "never"}, "clock_end (must be merge or close)"),
+        ({"floor": True}, "floor (must be a whole number of 1 or more)"),
+    ],
+)
+def test_an_unusable_owner_value_is_named_with_its_cause(tmp_path, owners, named):
+    result, _env = _class_basis(tmp_path, "Bug", "complex", OWNERS | owners)
+    assert result["thin"] is True
+    assert f"owner values not set: {named}" in result["basis"]
+
+
+# --- shipped constants: every class is thin --------------------------------------
+
+
+def test_with_every_owner_value_null_every_class_is_thin_and_nothing_is_shown(tmp_path):
+    result, env = _class_basis(tmp_path, "Bug", "complex", NULL_OWNERS)
+    assert result["thin"] is True
+    assert result["working_time"] is None and result["projected_hours"] is None
+    assert result["overhead"] is None and result["step_ratio"] is None
+    assert result["check"] is None
+    assert result["basis"] == (
+        "thin evidence (class Bug, complex, n=5, "
+        f"{SNAPSHOT}); owner values not set: floor, primary_idle_s, clock_end; "
+        "allowance not set"
+    )
+    assert _basis(env) == result["basis"]
+    text = env.summary.read_text()
+    for banned in ("p50", "range ", "observed"):
+        assert banned not in text
+
+
+@pytest.mark.parametrize(
+    "missing",
+    [("floor",), ("primary_idle_s",), ("clock_end",), ("floor", "clock_end")],
+)
+def test_each_missing_owner_value_is_named_and_makes_every_class_thin(
+    tmp_path, missing
+):
+    owners = OWNERS | {name: None for name in missing}
+    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
+    assert result["thin"] is True and result["working_time"] is None
+    assert f"owner values not set: {', '.join(missing)};" in result["basis"]
+
+
+@pytest.mark.skipif(
+    not _REAL_REGISTRY.is_file(), reason="the real registry .dev/estimation is absent"
+)
+def test_every_class_of_the_shipped_table_is_thin_under_the_shipped_constants(tmp_path):
+    table = json.loads(_SHIPPED_TABLE.read_text(encoding="utf-8"))
+    family = next(
+        f for f in table["families"] if f["class_key"] == el.STRUCTURAL_FAMILY
+    )
+    cases = [
+        (c["issue_type"], c["complexity"])
+        for c in family["classes"]
+        if isinstance(c["issue_type"], str)
+        and c["complexity"] in ("complex", "not-complex")
+    ]
+    assert cases
+    out = tmp_path / "output.md"
+    out.write_text(_breakdown(4, 3))
+    validated = tmp_path / "validated.json"
+    validated.write_text(json.dumps(el.parse_breakdown(out.read_text())))
+    for issue_type, word in cases:
+        summary = tmp_path / "summary.md"
+        summary.write_text(_summary_with_type(issue_type))
+        classified = tmp_path / "classified.json"
+        classified.write_text(json.dumps(_classified(word)))
+        result = el.apply_estimate(
+            str(summary),
+            str(validated),
+            str(classified),
+            str(_SHIPPED_TABLE),
+            str(_SHIPPED_CONSTANTS),
+            "IronbellyOrg/IronClaude",
+            str(_REPO_ROOT),
+        )
+        assert result["status"] == "ok" and result["phase"] == 1
+        assert result["thin"] is True, (issue_type, word)
+        assert result["working_time"] is None and result["projected_hours"] is None
+        assert (
+            "owner values not set: floor, primary_idle_s, clock_end" in result["basis"]
+        )
+        assert not result["basis"].startswith("no table")
+        assert "p50" not in summary.read_text()
+
+
+# --- R2-1: complexity changes the projected time ----------------------------------
+
+
+def test_two_classes_of_one_issue_type_give_different_working_time_and_a_step_ratio(
+    tmp_path,
+):
+    complex_result, _env = _class_basis(tmp_path / "c", "Bug", "complex")
+    simple_result, _env = _class_basis(tmp_path / "s", "Bug", "not-complex")
+    complex_work, simple_work = (
+        complex_result["working_time"],
+        simple_result["working_time"],
+    )
+    assert complex_work["active_hours"] == {"p50": 6, "n": 5, "idle_s": 900}
+    assert simple_work["active_hours"] == {"p50": 2, "n": 6, "idle_s": 900}
+    assert complex_work != simple_work
+    assert complex_work["elapsed_hours"] == {"p50": 48, "n": 5, "clock_end": "merge"}
+    assert complex_result["step_ratio"] == {
+        "ratio": 3,
+        "n": 5,
+        "n_lower": 6,
+        "lower_complexity": "not-complex",
+        "figure": "active_hours",
+        "idle_s": 900,
+    }
+    assert simple_result["step_ratio"] is None  # no lower class exists
+    assert (
+        complex_result["projected_hours"] == 6 and simple_result["projected_hours"] == 2
+    )
+    assert complex_result["basis"].startswith(
+        f"reference class Bug, complex (n=5, p50 6, {SNAPSHOT})"
+    )
+
+
+def test_the_chosen_clock_end_picks_the_elapsed_figure(tmp_path):
+    result, _env = _class_basis(
+        tmp_path, "Bug", "complex", OWNERS | {"clock_end": "close"}
+    )
+    assert result["working_time"]["elapsed_hours"] == {
+        "p50": 72,
+        "n": 5,
+        "clock_end": "close",
+    }
+    assert result["working_time"]["active_hours"]["p50"] == 6  # active is unchanged
+
+
+def test_the_primary_idle_threshold_picks_the_figures(tmp_path):
+    result, _env = _class_basis(
+        tmp_path, "Bug", "complex", OWNERS | {"primary_idle_s": 300}
+    )
+    assert result["working_time"]["active_hours"] == {"p50": 99, "n": 5, "idle_s": 300}
+    assert result["step_ratio"]["ratio"] == 9  # the ratio entry of the same threshold
+
+
+def test_overhead_keeps_the_three_components_apart_with_their_own_n(tmp_path):
+    result, _env = _class_basis(tmp_path, "Bug", "complex")
+    assert result["overhead"] == {
+        "human_wait": {"hours": {"p50": 1, "n": 5}, "share": {"p50": 0.1, "n": 5}},
+        "interruption": {"hours": {"p50": 2, "n": 5}, "share": {"p50": 0.2, "n": 5}},
+        "downtime": {"hours": {"p50": 3, "n": 5}, "share": {"p50": 0.3, "n": 5}},
+    }
+
+
+def test_step_ratio_is_null_when_the_lower_class_is_thin_or_no_entry_exists(tmp_path):
+    result, _env = _class_basis(tmp_path, "Docs", "complex")
+    assert result["thin"] is False and result["step_ratio"] is None  # n_lower is 2
+    result, _env = _class_basis(tmp_path / "f", "Feature", "not-complex")
+    assert result["thin"] is False and result["step_ratio"] is None
+    result, _env = _class_basis(tmp_path / "b", "Bug", "complex", OWNERS | {"floor": 6})
+    assert result["thin"] is True and result["step_ratio"] is None  # the class is thin
+
+
+# --- R2-2: the allowance ---------------------------------------------------------
+
+
+def test_allowance_not_set_projects_the_active_p50_and_says_so(tmp_path):
+    result, env = _class_basis(tmp_path, "Bug", "complex")
+    assert (
+        result["projected_hours"] == result["working_time"]["active_hours"]["p50"] == 6
+    )
+    assert result["allowance_state"] == {
+        "state": "not set",
+        "form": None,
+        "value": None,
+        "added_hours": None,
+        "cause": None,
+    }
+    assert result["basis"].endswith("; allowance not set")
+    assert _basis(env).endswith("; allowance not set")
+
+
+@pytest.mark.parametrize(
+    "form,value", [("share_per_component", None), (None, SHARES), (None, None)]
+)
+def test_one_allowance_value_alone_is_not_set(tmp_path, form, value):
+    owners = OWNERS | {"allowance_form": form, "allowance": value}
+    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
+    assert result["allowance_state"]["state"] == "not set"
+    assert result["projected_hours"] == 6 and "allowance not set" in result["basis"]
+
+
+def test_share_per_component_adds_each_share_of_the_active_p50_apart(tmp_path):
+    owners = OWNERS | {"allowance_form": "share_per_component", "allowance": SHARES}
+    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
+    state = result["allowance_state"]
+    assert state["state"] == "set" and state["form"] == "share_per_component"
+    assert state["added_hours"] == {
+        "human_wait": 3,
+        "interruption": 1.5,
+        "downtime": 0.75,
+    }
+    assert result["projected_hours"] == 6 + 3 + 1.5 + 0.75 == 11.25
+    assert result["working_time"]["active_hours"]["p50"] == 6  # not folded in
+    assert result["basis"].endswith(
+        '; allowance share_per_component {"downtime":0.125,"human_wait":0.5,'
+        '"interruption":0.25}'
+    )
+
+
+def test_fixed_hours_per_day_uses_the_elapsed_p50_in_days(tmp_path):
+    hours = {"human_wait": 1, "interruption": 0.5, "downtime": 0.25}
+    owners = OWNERS | {
+        "allowance_form": "fixed_hours_per_day_per_component",
+        "allowance": hours,
+    }
+    result, _env = _class_basis(
+        tmp_path, "Bug", "complex", owners
+    )  # elapsed 48 h = 2 d
+    assert result["allowance_state"]["added_hours"] == {
+        "human_wait": 2,
+        "interruption": 1,
+        "downtime": 0.5,
+    }
+    assert result["projected_hours"] == 9.5
+
+
+def test_total_share_adds_one_amount(tmp_path):
+    owners = OWNERS | {"allowance_form": "total_share", "allowance": 0.5}
+    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
+    assert result["allowance_state"]["added_hours"] == {"total": 3}
+    assert result["projected_hours"] == 9
+    assert result["basis"].endswith("; allowance total_share 0.5")
+
+
+def test_an_allowance_is_rounded_to_six_decimals_and_the_projection_is_their_sum(
+    tmp_path,
+):
+    owners = OWNERS | {"allowance_form": "total_share", "allowance": 0.3333335}
+    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
+    assert result["allowance_state"]["added_hours"] == {"total": 2.000001}
+    assert result["projected_hours"] == 8.000001
+
+
+@pytest.mark.parametrize(
+    "form,value",
+    [
+        ("per_week", 1),
+        ("total_share", -1),
+        ("total_share", {"human_wait": 1}),
+        ("share_per_component", 0.5),
+        ("share_per_component", {"human_wait": 1, "interruption": 1}),
+        ("share_per_component", {**SHARES, "downtime": "x"}),
+    ],
+)
+def test_an_allowance_that_does_not_fit_its_form_is_named_and_not_added(
+    tmp_path, form, value
+):
+    owners = OWNERS | {"allowance_form": form, "allowance": value}
+    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
+    assert result["allowance_state"]["state"] == "invalid"
+    assert result["allowance_state"]["added_hours"] is None
+    assert result["projected_hours"] == 6
+    assert "; allowance invalid (" in result["basis"]
+
+
+def test_no_class_gets_an_allowance_figure_while_it_is_thin(tmp_path):
+    owners = NULL_OWNERS | {"allowance_form": "total_share", "allowance": 0.5}
+    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
+    assert result["projected_hours"] is None
+    assert result["allowance_state"]["added_hours"] is None
+
+
+# --- FR-19: the Total and the pieces -----------------------------------------------
+
+
+def _pieces_and_total(text):
+    block = _block_of(text)
+    pieces = [x for x in block.splitlines() if re.match(r"^- p\d+ \| ", x)]
+    total = re.search(r"^- Total: (\S+) hours$", block, re.MULTILINE).group(1)
+    return pieces, total
+
+
+def test_total_is_the_exact_sum_of_the_pieces_and_never_scaled(tmp_path):
+    env = _write_env(tmp_path, hours=("4.4", "5.7", "5.3", "0.6"))
+    _apply(env)
+    pieces, total = _pieces_and_total(env.summary.read_text())
+    assert len(pieces) == 4 and total == "16"
+    hours = [Decimal(re.search(r"\| (\S+) hours \|", p).group(1)) for p in pieces]
+    assert sum(hours) == Decimal(total)
+
+
+def test_a_table_only_change_leaves_every_piece_byte_identical(tmp_path):
+    first = _write_env(tmp_path / "a", hours=("4.4", "5.7"))
+    second = _write_env(tmp_path / "b", hours=("4.4", "5.7"))
+
+    def other_numbers(data):
+        for cls in data["families"][0]["classes"]:
+            for entry in cls["by_threshold"]:
+                entry["active_hours"] = _fig(cls["n_records"], 42.0)
+
+    _edit_table(second, other_numbers)
+    first_result, second_result = _apply(first), _apply(second)
+    assert first_result["working_time"] != second_result["working_time"]
+    one, two = first.summary.read_text(), second.summary.read_text()
+    assert _pieces_and_total(one) == _pieces_and_total(two)
+    until_basis = [_block_of(t).splitlines()[:-2] for t in (one, two)]
+    assert until_basis[0] == until_basis[1]  # every line before the basis line
+
+
+def test_a_validated_total_that_is_not_the_sum_is_never_written(tmp_path):
+    env = _write_env(tmp_path)
+    data = json.loads(env.validated.read_text())
+    data["total"] = "9"
+    env.validated.write_text(json.dumps(data))
+    result = _apply(env)
+    assert result["basis"].startswith("estimate job: validated total does not equal")
+    block = _block_of(env.summary.read_text())
+    assert "- Total:" not in block and "## Effort breakdown" not in block
+    assert result["headline"]["source"] == "unchanged"
+
+
+@pytest.mark.parametrize(
+    "spoil",
+    [
+        lambda d: d.update(valid=False, cause="no pieces"),
+        lambda d: d.update(pieces=[]),
+        lambda d: d.update(pieces=[dict(d["pieces"][0], hours="0")]),
+        lambda d: d.update(pieces=[dict(d["pieces"][0], hours=4)]),
+        lambda d: d["pieces"][0].pop("text"),
+        lambda d: d["pieces"][0].update(paths="src/a.py"),
+    ],
+)
+def test_an_unusable_validated_result_gives_an_estimate_job_basis(tmp_path, spoil):
+    env = _write_env(tmp_path)
+    data = json.loads(env.validated.read_text())
+    spoil(data)
+    env.validated.write_text(json.dumps(data))
+    before = env.summary.read_text()
+    result = _apply(env, 2)
+    after = env.summary.read_text()
+    assert result["status"] == "ok" and result["basis"].startswith("estimate job: ")
+    assert _basis(env) == result["basis"]
+    assert _line(after, "Effort estimate") == _line(before, "Effort estimate")
+    assert _line(after, "Complexity") == _line(before, "Complexity")
+
+
+def test_a_missing_validated_or_classified_file_is_a_result(tmp_path):
+    env = _write_env(tmp_path)
+    env.validated.unlink()
+    assert _apply(env)["basis"].startswith("estimate job: ")
+    env = _write_env(tmp_path / "b")
+    env.classified.write_text("[]")
+    assert _apply(env)["basis"].startswith("estimate job: ")
+
+
+def test_a_failed_scope_discovery_gives_its_hint_and_no_class(tmp_path):
+    hint = f"no subsystem registry for {REPO}"
+    env = _write_env(tmp_path, word=None, hint=hint)
+    result = _apply(env)
+    assert result["basis"] == hint and result["class_key"] is None
+    assert result["thin"] is None and result["working_time"] is None
+    assert _basis(env) == hint
+
+
+def test_zero_predicted_paths_gives_its_basis_and_no_class(tmp_path):
+    env = _write_env(tmp_path, word="not-complex", hint="no predicted paths")
+    result = _apply(env)
+    assert result["basis"] == "no predicted paths" and result["class_key"] is None
+    assert result["working_time"] is None and result["projected_hours"] is None
+
+
+# --- FR-22: the range check -------------------------------------------------------
+
+RANGE = OWNERS | {"range_quantiles": ["p25", "p75"]}
+
+
+def test_a_total_inside_the_range_adds_no_check_line(tmp_path):
+    env = _write_env(tmp_path, owners=RANGE, hours=(4, 3))  # Total 7 in 4-9
+    result = _apply(env)
+    assert result["check"] is None
+    assert "Estimate check" not in env.summary.read_text()
+    assert result["basis"].startswith(
+        f"reference class Bug, complex (n=5, p50 6, range 4-9 h, {SNAPSHOT})"
+    )
+
+
+@pytest.mark.parametrize("hours", [(1, 2), (8, 4)])
+def test_a_total_outside_the_range_adds_exactly_one_check_line(tmp_path, hours):
+    env = _write_env(tmp_path, owners=RANGE, hours=hours)
+    result = _apply(env)
+    text = env.summary.read_text()
+    assert text.count("Estimate check:") == 1
+    block = _block_of(text)
+    assert block.splitlines()[-2] == f"- Estimate check: {result['check']}"
+    total = sum(hours)
+    assert result["check"] == (
+        f"Total {total} hours is outside the class range 4-9 h "
+        "(p25 to p75 of active hours at 900 s)"
+    )
+    _apply(env)  # a second run adds no second line
+    assert env.summary.read_text().count("Estimate check:") == 1
+
+
+def test_the_headline_is_the_same_with_or_without_the_check_line(tmp_path):
+    for phase in (1, 2):
+        with_check = _write_env(tmp_path / f"w{phase}", owners=RANGE, hours=(8, 4))
+        without = _write_env(tmp_path / f"n{phase}", owners=OWNERS, hours=(8, 4))
+        checked, plain = _apply(with_check, phase), _apply(without, phase)
+        assert checked["check"] is not None and plain["check"] is None
+        assert checked["headline"] == plain["headline"]
+        for label in ("Effort estimate", "Complexity"):
+            one = _line(with_check.summary.read_text(), label)
+            two = _line(without.summary.read_text(), label)
+            assert one == two
+
+
+def test_with_the_quantiles_null_there_is_no_range_and_no_check_line(tmp_path):
+    env = _write_env(tmp_path, owners=OWNERS, hours=(8, 4))
+    result = _apply(env)
+    assert result["check"] is None and "Estimate check" not in env.summary.read_text()
+    assert "range" not in result["basis"]
+
+
+def test_a_thin_class_has_no_range_and_no_check_line(tmp_path):
+    env = _write_env(
+        tmp_path, owners=RANGE, hours=(8, 4), summary=_summary_with_type("Feature")
+    )
+    result = _apply(env)
+    assert result["thin"] is True and result["check"] is None
+    assert "Estimate check" not in env.summary.read_text()
+
+
+def test_range_quantiles_that_are_not_two_known_names_mean_no_range(tmp_path):
+    for bad in (["p25"], ["p25", "p99"], "p25-p75", ["p25", "p50", "p75"]):
+        env = _write_env(
+            tmp_path / str(id(bad)),
+            owners=OWNERS | {"range_quantiles": bad},
+            hours=(8, 4),
+        )
+        result = _apply(env)
+        assert result["check"] is None and "range" not in result["basis"]
+
+
+# --- the table is read once -------------------------------------------------------
+
+
+def test_the_table_bytes_are_read_once_and_a_change_during_the_run_is_ignored(
+    tmp_path, monkeypatch
+):
+    env = _write_env(tmp_path / "plain")
+    plain = _apply(env)
+    env = _write_env(tmp_path / "moving")
+    original = el.read_table_bytes
+    calls = []
+
+    def read_then_rewrite(path):
+        raw = original(path)
+        calls.append(path)
+        Path(path).write_bytes(b"garbage after the read")
+        return raw
+
+    monkeypatch.setattr(el, "read_table_bytes", read_then_rewrite)
+    moving = _apply(env)
+    assert len(calls) == 1
+    assert moving == plain
+    assert env.table.read_bytes() == b"garbage after the read"
+    # the next run reads the changed file, which is now an invalid table
+    assert _apply(env)["basis"] == "no table: invalid"
+
+
+def test_a_failed_check_still_read_the_table_only_once(tmp_path, monkeypatch):
+    env = _write_env(tmp_path)
+    env.registry.write_text("changed")
+    original, calls = el.read_table_bytes, []
+    monkeypatch.setattr(
+        el, "read_table_bytes", lambda p: calls.append(p) or original(p)
+    )
+    _apply(env)
+    assert len(calls) == 1
+
+
+def test_an_unusable_breakdown_never_reads_the_table(tmp_path, monkeypatch):
+    env = _write_env(tmp_path)
+    env.validated.write_text("{}")
+    monkeypatch.setattr(el, "read_table_bytes", lambda p: pytest.fail("read the table"))
+    assert _apply(env)["basis"].startswith("estimate job: ")
+
+
+# --- phases 2 and 3 ---------------------------------------------------------------
+
+
+def test_the_phase_comes_from_the_constants_block_and_the_override_wins(tmp_path):
+    env = _write_env(tmp_path / "a", owners=OWNERS | {"phase": 2})
+    assert _apply(env)["phase"] == 2
+    assert _apply(env, 1)["phase"] == 1
+    for bad in (7, "2", None, True, 0):
+        env = _write_env(tmp_path / str(bad), owners=OWNERS | {"phase": bad})
+        assert _apply(env)["phase"] == 1
+
+
+def test_phase_2_sets_the_total_and_a_complex_word(tmp_path):
+    env = _write_env(tmp_path, summary=SUMMARY.replace("medium", "simple"))
+    result = _apply(env, 2)
+    text = env.summary.read_text()
+    assert _line(text, "Effort estimate") == "- Effort estimate: 7 hours"
+    assert _line(text, "Complexity") == "- Complexity: complex"
+    assert result["headline"] == {
+        "source": "total",
+        "hours": "7",
+        "complexity": "complex",
+    }
+    assert re.fullmatch(
+        r"- Effort estimate: [0-9]+(\.[0-9]+)? hours", _line(text, "Effort estimate")
+    )
+    assert "## Effort breakdown (worker estimate, not measured)" in text
+    assert "not used for routing" not in text
+    assert text.count("- spec-route:") == 1  # never the lookup script's line
+
+
+@pytest.mark.parametrize(
+    "band,expected", [(7, "simple"), (7.5, "simple"), (6.9, "medium"), (1, "medium")]
+)
+def test_phase_2_splits_a_not_complex_word_by_the_band_on_the_total(
+    tmp_path, band, expected
+):
+    owners = OWNERS | {"band_simple_medium_h": band}
+    env = _write_env(tmp_path, owners=owners, word="not-complex")  # Total 7
+    result = _apply(env, 2)
+    assert _line(env.summary.read_text(), "Complexity") == f"- Complexity: {expected}"
+    assert result["headline"]["complexity"] == expected
+    assert "band_simple_medium_h" not in result["basis"]
+
+
+def test_phase_2_with_the_band_null_keeps_the_complexity_line_and_names_the_band(
+    tmp_path,
+):
+    env = _write_env(tmp_path, word="not-complex")
+    result = _apply(env, 2)
+    text = env.summary.read_text()
+    assert _line(text, "Complexity") == "- Complexity: medium (rubric: `refs/claim.md`)"
+    assert _line(text, "Effort estimate") == "- Effort estimate: 7 hours"
+    assert "owner values not set: band_simple_medium_h" in result["basis"]
+    assert result["headline"]["complexity"] is None
+    # a complex word needs no band
+    env = _write_env(tmp_path / "c", word="complex")
+    assert "band_simple_medium_h" not in _apply(env, 2)["basis"]
+    # and phase 1 never asks for it
+    env = _write_env(tmp_path / "p1", word="not-complex")
+    assert "band_simple_medium_h" not in _apply(env, 1)["basis"]
+
+
+def test_phase_2_without_a_structural_word_keeps_the_complexity_line(tmp_path):
+    env = _write_env(tmp_path, word=None, hint=f"no subsystem registry for {REPO}")
+    result = _apply(env, 2)
+    text = env.summary.read_text()
+    assert _line(text, "Complexity") == "- Complexity: medium (rubric: `refs/claim.md`)"
+    assert _line(text, "Effort estimate") == "- Effort estimate: 7 hours"
+    assert result["headline"] == {"source": "total", "hours": "7", "complexity": None}
+
+
+def test_phase_3_without_an_adopted_arm_falls_back_to_the_total(tmp_path):
+    env = _write_env(tmp_path)  # adopted_arm null, class Bug complex not thin
+    result = _apply(env, 3)
+    text = env.summary.read_text()
+    assert _line(text, "Effort estimate") == "- Effort estimate: 7 hours"
+    assert result["headline"]["source"] == "total"
+    assert result["basis"].startswith(
+        "no adopted reference class: worker breakdown total; reference class Bug, complex"
+    )
+    assert "## Effort breakdown (worker estimate, not measured)" in text
+
+
+def test_phase_3_with_an_adopted_arm_uses_the_class_p50_of_the_headline_figure(
+    tmp_path,
+):
+    env = _write_env(tmp_path, adopted_arm="arm-a")
+    result = _apply(env, 3)
+    text = env.summary.read_text()
+    assert _line(text, "Effort estimate") == "- Effort estimate: 6 hours"  # p50, not 7
+    assert _line(text, "Complexity") == "- Complexity: complex"
+    assert result["headline"] == {
+        "source": "class_p50",
+        "hours": "6",
+        "complexity": "complex",
+    }
+    assert "no adopted reference class" not in result["basis"]
+    assert result["basis"].startswith("reference class Bug, complex")
+    assert "- Total: 7 hours" in text  # the Total of the pieces is untouched
+
+
+def test_phase_3_headline_is_the_p50_at_the_primary_threshold_not_a_decoy(tmp_path):
+    env = _write_env(
+        tmp_path, owners=OWNERS | {"primary_idle_s": 300}, adopted_arm="arm-a"
+    )
+    _apply(env, 3)
+    assert (
+        _line(env.summary.read_text(), "Effort estimate")
+        == "- Effort estimate: 99 hours"
+    )
+
+
+def test_phase_3_with_a_thin_class_falls_back_to_the_total(tmp_path):
+    env = _write_env(
+        tmp_path, adopted_arm="arm-a", summary=_summary_with_type("Feature")
+    )
+    result = _apply(env, 3)
+    assert (
+        _line(env.summary.read_text(), "Effort estimate")
+        == "- Effort estimate: 7 hours"
+    )
+    assert result["headline"]["source"] == "total"
+    assert result["basis"].startswith(
+        "no adopted reference class: worker breakdown total; thin evidence ("
+    )
+
+
+def test_phase_3_with_a_non_integer_p50_prints_a_plain_decimal(tmp_path):
+    env = _write_env(tmp_path, adopted_arm="arm-a")
+
+    def odd(data):
+        entry = data["families"][0]["classes"][1]["by_threshold"][1]
+        entry["active_hours"]["p50"] = 4.283611
+
+    _edit_table(env, odd)
+    _apply(env, 3)
+    assert (
+        _line(env.summary.read_text(), "Effort estimate")
+        == "- Effort estimate: 4.283611 hours"
+    )
+
+
+def test_phase_3_with_the_owner_values_null_falls_back_to_the_total(tmp_path):
+    env = _write_env(tmp_path, owners=NULL_OWNERS, adopted_arm="arm-a")
+    result = _apply(env, 3)
+    assert (
+        _line(env.summary.read_text(), "Effort estimate")
+        == "- Effort estimate: 7 hours"
+    )
+    assert result["thin"] is True and result["headline"]["source"] == "total"
+
+
+# --- the coarser level: the pooled class of the same word ---------------------------
+
+POOLED_STATS = {"min": 2.0, "p25": 3.0, "p75": 6.0, "max": 9.0}
+POOLED_BASIS = f"reference class all types, complex (n=7, p50 4.5, {SNAPSHOT})"
+
+
+def _pooled(env, n=7, p50=4.5, ratio=None, **stats):
+    """Replace the pooled ``complex`` row (issue_type null) of the fixture table."""
+
+    def change(data):
+        family = data["families"][0]
+        kept = [c for c in family["classes"] if c["issue_type"] is not None]
+        row = _class(None, "complex", n, _fig(n, p50, **stats), merge=30.0, close=40.0)
+        family["classes"] = [*kept, row]
+        if ratio is not None:
+            family["ratios"].append(ratio)
+
+    _edit_table(env, change)
+
+
+def test_a_class_below_the_floor_is_looked_up_at_the_pooled_level_of_its_word(
+    tmp_path,
+):
+    # Feature, complex has n=2 (below the floor of 3); the pooled complex row has n=7.
+    owners = OWNERS | {"range_quantiles": ["p25", "p75"]}
+    env = _write_env(tmp_path, owners=owners, summary=_summary_with_type("Feature"))
+    _pooled(
+        env,
+        ratio=_ratio(None, "complex", "not-complex", 7, 5, 2.5),
+        **POOLED_STATS,
+    )
+    result = _apply(env)
+    assert result["level"] == "pooled" and result["thin"] is False
+    assert result["class_key"] == {"issue_type": "Feature", "complexity": "complex"}
+    assert result["basis"].startswith(
+        f"reference class all types, complex (n=7, p50 4.5, range 3-6 h, {SNAPSHOT})"
+    )
+    assert "Feature" not in result["basis"]
+    assert result["working_time"] == {
+        "active_hours": {"p50": 4.5, "n": 7, "idle_s": 900},  # not the decoy at 300
+        "elapsed_hours": {"p50": 30, "n": 7, "clock_end": "merge"},
+    }
+    assert result["overhead"]["human_wait"]["hours"] == {"p50": 1, "n": 7}
+    assert result["step_ratio"] == {
+        "ratio": 2.5,
+        "n": 7,
+        "n_lower": 5,
+        "lower_complexity": "not-complex",
+        "figure": "active_hours",
+        "idle_s": 900,
+    }
+    assert result["projected_hours"] == 4.5
+    assert "outside the class range 3-6 h" in result["check"]  # the pooled range
+    assert _basis(env) == result["basis"]
+
+
+def test_the_pooled_step_ratio_is_the_pooled_entry_and_null_when_absent_or_thin(
+    tmp_path,
+):
+    feature = _summary_with_type("Feature")
+    # An entry of the exact type is never read for the pooled level.
+    env = _write_env(tmp_path / "a", summary=feature)
+    _pooled(
+        env,
+        ratio=_ratio("Feature", "complex", "not-complex", 9, 9, 99.0),
+        **POOLED_STATS,
+    )
+    assert _apply(env)["level"] == "pooled"
+    assert _apply(env)["step_ratio"] is None  # no pooled entry
+    # A pooled entry whose lower side is below the floor of 3 gives null.
+    env = _write_env(tmp_path / "b", summary=feature)
+    _pooled(env, ratio=_ratio(None, "complex", "not-complex", 7, 2, 2.5))
+    assert _apply(env)["step_ratio"] is None
+
+
+def test_an_unknown_issue_type_is_served_by_the_pooled_level(tmp_path):
+    env = _write_env(tmp_path, summary="# Summary\n\n- Type: <feature | bug>\n")
+    _pooled(env)
+    result = _apply(env)
+    assert result["level"] == "pooled" and result["thin"] is False
+    assert result["class_key"] == {"issue_type": None, "complexity": "complex"}
+    assert result["basis"].startswith(POOLED_BASIS)
+
+
+def test_a_class_that_reaches_the_floor_is_the_level_used_and_the_pooled_row_is_unused(
+    tmp_path,
+):
+    env = _write_env(tmp_path, summary=_summary_with_type("Bug"))
+    _pooled(env, p50=88.0)  # a pooled row that could be read, with another p50
+    result = _apply(env)
+    assert result["level"] == "exact" and result["thin"] is False
+    assert result["basis"].startswith(
+        f"reference class Bug, complex (n=5, p50 6, {SNAPSHOT})"
+    )
+    assert "all types" not in result["basis"] and "88" not in result["basis"]
+    assert result["working_time"]["active_hours"] == {"p50": 6, "n": 5, "idle_s": 900}
+    assert result["step_ratio"]["ratio"] == 3  # the Bug entry
+    assert result["projected_hours"] == 6
+
+
+@pytest.mark.parametrize(
+    "issue_type,word,expected",
+    [
+        (
+            "Feature",
+            "complex",
+            f"thin evidence (class Feature, complex, n=2, {SNAPSHOT})",
+        ),
+        ("Epic", "complex", "no records for class Epic, complex"),
+        # a pooled complex row with n=7 is never borrowed by another word
+        (
+            "Docs",
+            "not-complex",
+            f"thin evidence (class Docs, not-complex, n=2, {SNAPSHOT})",
+        ),
+    ],
+)
+def test_when_no_level_reaches_the_floor_the_exact_class_is_reported_thin(
+    tmp_path, issue_type, word, expected
+):
+    env = _write_env(tmp_path, word=word, summary=_summary_with_type(issue_type))
+    _pooled(env, n=2 if word == "complex" else 7)  # n=7 is of the wrong word
+    result = _apply(env)
+    assert result["level"] is None and result["thin"] is True
+    assert result["class_key"] == {"issue_type": issue_type, "complexity": word}
+    assert result["working_time"] is None and result["projected_hours"] is None
+    assert result["overhead"] is None and result["step_ratio"] is None
+    assert result["basis"].startswith(expected)
+    assert "all types" not in result["basis"]
+
+
+def test_a_pooled_level_with_no_active_figure_at_the_threshold_does_not_serve(tmp_path):
+    env = _write_env(tmp_path, summary=_summary_with_type("Feature"))
+    _pooled(env)
+
+    def drop_threshold(data):
+        pooled = data["families"][0]["classes"][-1]
+        pooled["by_threshold"] = [
+            e for e in pooled["by_threshold"] if e["idle_seconds"] != 900
+        ]
+
+    _edit_table(env, drop_threshold)
+    result = _apply(env)
+    assert result["level"] is None and result["thin"] is True
+    assert result["basis"].startswith("thin evidence (class Feature, complex, n=2,")
+
+
+def test_with_an_owner_value_null_the_pooled_level_is_not_read_and_the_basis_is_exact(
+    tmp_path,
+):
+    for missing in (("floor",), ("primary_idle_s",), ("clock_end",)):
+        owners = OWNERS | {name: None for name in missing}
+        env = _write_env(
+            tmp_path / missing[0], owners=owners, summary=_summary_with_type("Feature")
+        )
+        _pooled(env, n=40)
+        result = _apply(env)
+        assert result["level"] is None and result["thin"] is True
+        assert result["working_time"] is None and result["projected_hours"] is None
+        assert result["basis"].startswith("thin evidence (class Feature, complex, ")
+        assert "all types" not in result["basis"]
+
+
+def test_the_shipped_constants_leave_every_level_unreached_with_the_same_basis(
+    tmp_path,
+):
+    # Every owner value null, as shipped, and a pooled row that would reach any floor.
+    env = _write_env(tmp_path, owners=NULL_OWNERS, summary=_summary_with_type("Bug"))
+    _pooled(env, n=40)
+    result = _apply(env)
+    assert set(result) == RESULT_KEYS
+    assert result["level"] is None and result["thin"] is True
+    assert result["working_time"] is None and result["projected_hours"] is None
+    assert result["overhead"] is None and result["step_ratio"] is None
+    assert result["basis"] == (
+        "thin evidence (class Bug, complex, n=5, "
+        f"{SNAPSHOT}); owner values not set: floor, primary_idle_s, clock_end; "
+        "allowance not set"
+    )
+
+
+def test_phase_3_with_a_pooled_level_uses_the_pooled_p50_when_an_arm_is_adopted(
+    tmp_path,
+):
+    env = _write_env(
+        tmp_path / "arm", adopted_arm="arm-a", summary=_summary_with_type("Feature")
+    )
+    _pooled(env)
+    result = _apply(env, 3)
+    text = env.summary.read_text()
+    assert result["level"] == "pooled"
+    assert _line(text, "Effort estimate") == "- Effort estimate: 4.5 hours"  # not 7
+    assert result["headline"] == {
+        "source": "class_p50",
+        "hours": "4.5",
+        "complexity": "complex",
+    }
+    assert "no adopted reference class" not in result["basis"]
+    assert result["basis"].startswith(POOLED_BASIS)
+    assert "- Total: 7 hours" in text  # the Total of the pieces is untouched
+    # Without an adopted arm the headline is the Total, whatever the level.
+    env = _write_env(tmp_path / "noarm", summary=_summary_with_type("Feature"))
+    _pooled(env)
+    result = _apply(env, 3)
+    assert (
+        _line(env.summary.read_text(), "Effort estimate")
+        == "- Effort estimate: 7 hours"
+    )
+    assert result["headline"]["source"] == "total"
+    assert result["basis"].startswith(
+        f"no adopted reference class: worker breakdown total; {POOLED_BASIS}"
+    )
+
+
+def test_phase_3_with_no_level_reaching_the_floor_falls_back_to_the_total(tmp_path):
+    env = _write_env(
+        tmp_path, adopted_arm="arm-a", summary=_summary_with_type("Feature")
+    )
+    result = _apply(env, 3)  # the pooled row has n=2, below the floor
+    assert result["level"] is None and result["thin"] is True
+    assert (
+        _line(env.summary.read_text(), "Effort estimate")
+        == "- Effort estimate: 7 hours"
+    )
+    assert result["headline"]["source"] == "total"
+    assert result["basis"].startswith(
+        "no adopted reference class: worker breakdown total; thin evidence (class Feature"
+    )
+
+
+# --- the command line -------------------------------------------------------------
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
+def _cli_args(env, *extra):
+    return [
+        "apply",
+        "--summary", str(env.summary),
+        "--run", "run-1",
+        "--validated", str(env.validated),
+        "--classified", str(env.classified),
+        "--table", str(env.table),
+        "--constants", str(env.constants),
+        "--repo", REPO,
+        "--root", str(env.root),
+        *extra,
+    ]  # fmt: skip
+
+
+def test_cli_apply_prints_one_json_line_and_exits_zero(tmp_path):
+    env = _write_env(tmp_path)
+    done = _run(tmp_path, *_cli_args(env))
+    assert done.returncode == 0, done.stderr
+    lines = done.stdout.strip().splitlines()
+    assert len(lines) == 1
+    assert set(json.loads(lines[0])) == RESULT_KEYS
+    assert BEGIN in env.summary.read_text()
+
+
+def test_cli_apply_data_problems_exit_zero(tmp_path):
+    env = _write_env(tmp_path)
+    env.table.unlink()
+    done = _run(tmp_path, *_cli_args(env))
+    assert done.returncode == 0
+    assert json.loads(done.stdout)["basis"] == "no table: missing"
+    env.summary.write_text(SUMMARY + "\n- Effort estimate: 1 hours\n")
+    done = _run(tmp_path, *_cli_args(env))
+    assert done.returncode == 0 and json.loads(done.stdout)["status"] == "refused"
+
+
+def test_cli_phase_override_is_applied(tmp_path):
+    env = _write_env(tmp_path)
+    done = _run(tmp_path, *_cli_args(env, "--phase-override", "2"))
+    assert json.loads(done.stdout)["phase"] == 2
+    assert (
+        _line(env.summary.read_text(), "Effort estimate")
+        == "- Effort estimate: 7 hours"
+    )
+
+
+@pytest.mark.parametrize(
+    "drop",
+    ["--summary", "--run", "--validated", "--classified", "--table", "--constants",
+     "--repo", "--root"],
+)  # fmt: skip
+def test_cli_apply_missing_argument_exits_nonzero(tmp_path, drop):
+    env = _write_env(tmp_path)
+    args = _cli_args(env)
+    at = args.index(drop)
+    del args[at : at + 2]
+    assert _run(tmp_path, *args).returncode == 2
+
+
+def test_cli_apply_bad_phase_override_exits_nonzero(tmp_path):
+    env = _write_env(tmp_path)
+    for bad in ("4", "x"):
+        assert _run(tmp_path, *_cli_args(env, "--phase-override", bad)).returncode == 2
+
+
+def test_cli_apply_against_the_shipped_files_when_the_real_registry_exists(tmp_path):
+    if not _REAL_REGISTRY.is_file():
+        pytest.skip("the real registry .dev/estimation is absent")
+    env = _write_env(tmp_path)
+    args = _cli_args(env)
+    for flag, value in (
+        ("--table", str(_SHIPPED_TABLE)),
+        ("--constants", str(_SHIPPED_CONSTANTS)),
+        ("--repo", "IronbellyOrg/IronClaude"),
+        ("--root", str(_REPO_ROOT)),
+    ):
+        args[args.index(flag) + 1] = value
+    result = json.loads(_run(tmp_path, *args).stdout)
+    assert result["thin"] is True and result["projected_hours"] is None
+    assert result["working_time"] is None
+    assert "owner values not set: floor, primary_idle_s, clock_end" in result["basis"]
+
+
+# --- static checks on the script text ---------------------------------------------
+
+
+def test_script_has_no_write_verbs():
+    text = _SCRIPT.read_text(encoding="utf-8")
+    assert [m.group(0) for m in _WRITE_VERBS.finditer(text)] == []
+
+
+def test_script_names_no_source_tree_path():
+    assert "src/superclaude/" not in _SCRIPT.read_text(encoding="utf-8")
+
+
+def test_script_imports_only_the_standard_library_and_no_network_module():
+    text = _SCRIPT.read_text(encoding="utf-8")
+    imported = set(re.findall(r"^(?:import|from)\s+(\w+)", text, re.MULTILINE))
+    assert imported <= {
+        "__future__",
+        "argparse",
+        "decimal",
+        "hashlib",
+        "json",
+        "re",
+        "sys",
+        "pathlib",
+    }
+    for module in ("subprocess", "socket", "urllib", "http", "os"):
+        assert module not in imported
diff --git a/tests/skills/test_issue_estimate_lookup.py b/tests/skills/test_issue_estimate_lookup.py
index c53dde873..0078cd245 100644
--- a/tests/skills/test_issue_estimate_lookup.py
+++ b/tests/skills/test_issue_estimate_lookup.py
@@ -859,6 +859,7 @@ def test_script_is_stdlib_only():
         "__future__",
         "argparse",
         "decimal",
+        "hashlib",
         "json",
         "re",
         "sys",

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t10-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
index c95579f82..39c607a08 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
@@ -123,11 +123,21 @@ and exists for tests. The summary file is the only file written.
     Class key and lookup (coordinator decision 1). The class key is the issue
     type of the ``- Type:`` line of the summary (matched case-insensitively
     against the table) plus the structural word of ``--classified`` (FR-33); it
-    never reads a recorded complexity label. Only the exact class of the
-    structural family exists in phase 1: there is NO coarser fallback. The
-    table holds pooled rows with a null issue type, and ``apply`` does not use
-    them to rescue a thin class; a missing or unusable Type line is a class
-    that has no records. The word comes from ``classify`` only.
+    never reads a recorded complexity label. The lookup tries the levels in
+    order: the exact class (issue type and word), then the pooled class of the
+    same word (the row of the structural family whose ``issue_type`` is null).
+    The first level whose n (the n of the ``active_hours`` figure at the primary
+    idle threshold, as for the exact class) reaches the floor is the reference
+    class used; ``level`` names it (``exact`` or ``pooled``) and the basis names
+    its key (``<Type>, <word>`` for the exact class, ``all types, <word>`` for
+    the pooled class) with the ``n``, p50 and range of that level. When no level
+    reaches the floor (this includes floor, primary_idle_s or clock_end not set)
+    the result is thin, ``level`` is null and the thin basis is the one of the
+    EXACT class. ``working_time``, ``overhead`` and ``step_ratio`` come from the
+    level used (``step_ratio`` from the ratio entry of that level's issue type,
+    null when absent or when either side is thin). A missing or unusable Type
+    line is an exact class that has no records, and only the pooled level can
+    then serve. The word comes from ``classify`` only.
 
     Owner values (coordinator decision 2), read from the constants block:
     ``floor`` (whole number of 1 or more), ``primary_idle_s`` (one of the
@@ -141,15 +151,17 @@ and exists for tests. The summary file is the only file written.
     here. An unusable ``phase`` value counts as phase 1.
 
     Thin evidence (decision 3). n is the n of the ``active_hours`` figure of the
-    class at the primary idle threshold (the class's ``n_records`` while no
-    primary threshold is usable, with no observed range). The basis is
+    exact class (or of the level used) at the primary idle threshold (the
+    class's ``n_records`` while no primary threshold is usable, with no observed
+    range). The basis is
     ``no records for class <key>`` at n of 0, ``thin evidence (class <key>,
     n=<n>, snapshot <date> <short sha>)`` at n below the floor of 1 or 2,
     ``thin evidence (class <key>, n=<n>, observed <min>-<max> h, snapshot ...)``
     at 3 or more, and ``reference class <key> (n=<n>, p50 <h>, range <lo>-<hi> h,
     snapshot ...)`` otherwise (no ``range`` part while ``range_quantiles`` is
-    null). ``<key>`` is ``<Type>, <word>`` and ``<short sha>`` is the first 7
-    characters of ``source_commit``. Hours in the basis are rounded to two
+    null). ``<key>`` is ``<Type>, <word>`` (``all types, <word>`` for the
+    pooled level) and ``<short sha>`` is the first 7 characters of
+    ``source_commit``. Hours in the basis are rounded to two
     decimals. The class forms end with ``; allowance not set`` or ``; allowance
     <form> <value>``. The forms ``no predicted paths`` and ``no subsystem
     registry for <repo>`` come from the ``basis_hint`` of ``classify`` (no
@@ -206,17 +218,19 @@ and exists for tests. The summary file is the only file written.
     ``medium``; with the band null and a not-complex word the Complexity line
     stays and the basis names ``band_simple_medium_h`` among the missing owner
     values; with no word it stays too. Phase 3 sets ``Effort estimate`` to the
-    class p50 of the headline figure (active hours at the primary idle
-    threshold) when the table header's ``adopted_arm`` is not null and the
-    class is not thin, else to the Total, and then the basis starts with
-    ``no adopted reference class: worker breakdown total``. A line the summary
+    class p50 of the level used (active hours at the primary idle threshold)
+    when the table header's ``adopted_arm`` is not null and a level reaches the
+    floor, else (no level reaches it) to the Total, and then the basis starts
+    with ``no adopted reference class: worker breakdown total``. This is the
+    design's "class p50, else coarser key, else Total". A line the summary
     does not have is not added.
 
     Failures (decision 8). A missing or bad table, a failed check, a summary
     that cannot be read (basis ``no table: summary unreadable``, nothing
     written) or a write that fails is a result with exit code 0. Output (stdout,
     one JSON line): ``status`` (``ok``, ``refused`` or ``failed``), ``phase``,
-    ``class_key`` (``{"issue_type", "complexity"}``), ``thin``,
+    ``class_key`` (``{"issue_type", "complexity"}``), ``thin``, ``level``
+    (``exact``, ``pooled``, or null when no level reaches the floor),
     ``working_time``, ``overhead``, ``step_ratio``, ``projected_hours``,
     ``allowance_state`` (``{"state", "form", "value", "added_hours",
     "cause"}``), ``basis``, ``check``, ``headline`` (``{"source", "hours",
@@ -919,17 +933,8 @@ def _same_type(value: object, issue_type: str | None) -> bool:
     )
 
 
-def evaluate_class(table: dict, issue_type: str | None, word: str, owner: dict) -> dict:
-    """Look the exact class up and say whether it is thin; raises ``TableError``."""
-    found = next(
-        (
-            c
-            for c in table["family"]["classes"]
-            if c.get("complexity") == word
-            and _same_type(c.get("issue_type"), issue_type)
-        ),
-        None,
-    )
+def _evaluate_row(found: dict | None, owner: dict) -> dict:
+    """Say whether one class row is thin; raises ``TableError``."""
     idle = owner["primary_idle_s"]
     entry = active = None
     n = 0
@@ -949,7 +954,51 @@ def evaluate_class(table: dict, issue_type: str | None, word: str, owner: dict)
         if not _int_at_least(n, 0):
             raise TableError("invalid")
     thin = n == 0 or not owner["ready"] or n < owner["floor"]
-    return {"class": found, "entry": entry, "active": active, "n": n, "thin": thin}
+    return {
+        "class": found,
+        "entry": entry,
+        "active": active,
+        "n": n,
+        "thin": thin,
+        "level": None,
+    }
+
+
+def evaluate_class(table: dict, issue_type: str | None, word: str, owner: dict) -> dict:
+    """Look the class up level by level; raises ``TableError``.
+
+    The levels are the exact class, then the pooled class of the same word
+    (``issue_type`` null). The first level that is not thin is the one used and
+    ``level`` names it (``exact`` or ``pooled``). When no level reaches the floor
+    the exact class is returned, thin, with ``level`` None; the pooled row is not
+    read at all while an owner value is not set (every level is thin then).
+    """
+    classes = table["family"]["classes"]
+    exact = next(
+        (
+            c
+            for c in classes
+            if c.get("complexity") == word
+            and _same_type(c.get("issue_type"), issue_type)
+        ),
+        None,
+    )
+    evaluated = _evaluate_row(exact, owner)
+    if not evaluated["thin"]:
+        return dict(evaluated, level="exact")
+    if owner["ready"]:
+        pooled = next(
+            (
+                c
+                for c in classes
+                if c.get("complexity") == word and c.get("issue_type") is None
+            ),
+            None,
+        )
+        fallback = _evaluate_row(pooled, owner)
+        if not fallback["thin"]:
+            return dict(fallback, level="pooled")
+    return evaluated
 
 
 def _spread(figure: dict | None) -> dict:
@@ -979,15 +1028,27 @@ def class_figures(evaluated: dict, owner: dict) -> dict:
 
 
 def step_ratio(
-    table: dict, issue_type: str | None, word: str, owner: dict
+    table: dict,
+    issue_type: str | None,
+    word: str,
+    owner: dict,
+    pooled: bool = False,
 ) -> dict | None:
-    """The ratio of the class to the next-lower class, or None (R2-1)."""
+    """The ratio of the class to the next-lower class, or None (R2-1).
+
+    ``pooled`` reads the entry of the pooled level (``issue_type`` null).
+    """
     for entry in table["family"]["ratios"]:
+        same = (
+            entry.get("issue_type") is None
+            if pooled
+            else _same_type(entry.get("issue_type"), issue_type)
+        )
         if (
             entry.get("figure") == "active_hours"
             and entry.get("idle_seconds") == owner["primary_idle_s"]
             and entry.get("complexity") == word
-            and _same_type(entry.get("issue_type"), issue_type)
+            and same
         ):
             n, lower = entry.get("n"), entry.get("n_lower")
             floor = owner["floor"]
@@ -1184,6 +1245,7 @@ def _outcome(**fields: object) -> dict:
         "basis",
         "check",
         "headline",
+        "level",
     )
     return {key: fields.get(key) for key in keys}
 
@@ -1273,14 +1335,20 @@ def _look_up(
     try:
         evaluated = evaluate_class(table, issue_type, word, owner)
         figures = None if evaluated["thin"] else class_figures(evaluated, owner)
-        ratio = None if figures is None else step_ratio(table, issue_type, word, owner)
+        pooled = evaluated["level"] == "pooled"
+        ratio = (
+            None
+            if figures is None
+            else step_ratio(table, issue_type, word, owner, pooled)
+        )
     except TableError as exc:
         state["basis"] = f"no table: {exc}"
         return state
     state["evaluated"] = evaluated
     outcome["class_key"] = {"issue_type": issue_type, "complexity": word}
     outcome["thin"] = evaluated["thin"]
-    key = f"{issue_type or 'unknown'}, {word}"
+    outcome["level"] = evaluated["level"]
+    key = f"all types, {word}" if pooled else f"{issue_type or 'unknown'}, {word}"
     parts = [_class_basis(key, evaluated, owner, header)]
     missing = list(owner["missing"])
     if outcome["phase"] >= 2 and word == NOT_COMPLEX and owner["band"] is None:
diff --git a/tests/skills/test_issue_estimate_apply.py b/tests/skills/test_issue_estimate_apply.py
index 4cd3f2f11..b41fdea2a 100644
--- a/tests/skills/test_issue_estimate_apply.py
+++ b/tests/skills/test_issue_estimate_apply.py
@@ -58,6 +58,7 @@ RESULT_KEYS = {
     "basis",
     "check",
     "headline",
+    "level",
 }
 BEGIN, END = el.BEGIN_MARKER, el.END_MARKER
 
@@ -160,7 +161,9 @@ def _family():
         _class("Task", "complex", 1, _fig(1, 5.0)),
         _class("Docs", "not-complex", 2, _fig(2, 1.0)),
         _class("Docs", "complex", 5, _fig(5, 4.0)),
-        _class(None, "complex", 40, _fig(40, 4.5)),  # pooled row: never a fallback
+        # Pooled row (issue_type null): below the floor of 3, so it never serves; the
+        # tests of the coarser level raise it with ``_pooled``.
+        _class(None, "complex", 2, _fig(2, 4.5)),
     ]
     ratios = [
         _ratio("Bug", "complex", "not-complex", 5, 6, 3.0),
@@ -287,7 +290,7 @@ def _summary_with_type(type_text):
 # --- the result and the block -----------------------------------------------------
 
 
-def test_result_has_exactly_the_twelve_keys_and_prints_as_json(tmp_path):
+def test_result_has_exactly_the_result_keys_and_prints_as_json(tmp_path):
     env = _write_env(tmp_path)
     result = _apply(env)
     assert set(result) == RESULT_KEYS
@@ -610,7 +613,7 @@ def test_no_records_for_a_class_the_table_does_not_hold(tmp_path):
     assert _basis(env) == result["basis"]
 
 
-def test_the_pooled_row_with_no_issue_type_is_not_a_fallback(tmp_path):
+def test_a_pooled_row_below_the_floor_does_not_serve_an_unknown_class(tmp_path):
     result, _env = _class_basis(tmp_path, "Epic", "complex")
     assert result["thin"] is True and "n=40" not in result["basis"]
     env = _write_env(tmp_path / "x", summary="# Summary\n\n- Type: <feature | bug>\n")
@@ -1323,6 +1326,236 @@ def test_phase_3_with_the_owner_values_null_falls_back_to_the_total(tmp_path):
     assert result["thin"] is True and result["headline"]["source"] == "total"
 
 
+# --- the coarser level: the pooled class of the same word ---------------------------
+
+POOLED_STATS = {"min": 2.0, "p25": 3.0, "p75": 6.0, "max": 9.0}
+POOLED_BASIS = f"reference class all types, complex (n=7, p50 4.5, {SNAPSHOT})"
+
+
+def _pooled(env, n=7, p50=4.5, ratio=None, **stats):
+    """Replace the pooled ``complex`` row (issue_type null) of the fixture table."""
+
+    def change(data):
+        family = data["families"][0]
+        kept = [c for c in family["classes"] if c["issue_type"] is not None]
+        row = _class(None, "complex", n, _fig(n, p50, **stats), merge=30.0, close=40.0)
+        family["classes"] = [*kept, row]
+        if ratio is not None:
+            family["ratios"].append(ratio)
+
+    _edit_table(env, change)
+
+
+def test_a_class_below_the_floor_is_looked_up_at_the_pooled_level_of_its_word(
+    tmp_path,
+):
+    # Feature, complex has n=2 (below the floor of 3); the pooled complex row has n=7.
+    owners = OWNERS | {"range_quantiles": ["p25", "p75"]}
+    env = _write_env(tmp_path, owners=owners, summary=_summary_with_type("Feature"))
+    _pooled(
+        env,
+        ratio=_ratio(None, "complex", "not-complex", 7, 5, 2.5),
+        **POOLED_STATS,
+    )
+    result = _apply(env)
+    assert result["level"] == "pooled" and result["thin"] is False
+    assert result["class_key"] == {"issue_type": "Feature", "complexity": "complex"}
+    assert result["basis"].startswith(
+        f"reference class all types, complex (n=7, p50 4.5, range 3-6 h, {SNAPSHOT})"
+    )
+    assert "Feature" not in result["basis"]
+    assert result["working_time"] == {
+        "active_hours": {"p50": 4.5, "n": 7, "idle_s": 900},  # not the decoy at 300
+        "elapsed_hours": {"p50": 30, "n": 7, "clock_end": "merge"},
+    }
+    assert result["overhead"]["human_wait"]["hours"] == {"p50": 1, "n": 7}
+    assert result["step_ratio"] == {
+        "ratio": 2.5,
+        "n": 7,
+        "n_lower": 5,
+        "lower_complexity": "not-complex",
+        "figure": "active_hours",
+        "idle_s": 900,
+    }
+    assert result["projected_hours"] == 4.5
+    assert "outside the class range 3-6 h" in result["check"]  # the pooled range
+    assert _basis(env) == result["basis"]
+
+
+def test_the_pooled_step_ratio_is_the_pooled_entry_and_null_when_absent_or_thin(
+    tmp_path,
+):
+    feature = _summary_with_type("Feature")
+    # An entry of the exact type is never read for the pooled level.
+    env = _write_env(tmp_path / "a", summary=feature)
+    _pooled(
+        env,
+        ratio=_ratio("Feature", "complex", "not-complex", 9, 9, 99.0),
+        **POOLED_STATS,
+    )
+    assert _apply(env)["level"] == "pooled"
+    assert _apply(env)["step_ratio"] is None  # no pooled entry
+    # A pooled entry whose lower side is below the floor of 3 gives null.
+    env = _write_env(tmp_path / "b", summary=feature)
+    _pooled(env, ratio=_ratio(None, "complex", "not-complex", 7, 2, 2.5))
+    assert _apply(env)["step_ratio"] is None
+
+
+def test_an_unknown_issue_type_is_served_by_the_pooled_level(tmp_path):
+    env = _write_env(tmp_path, summary="# Summary\n\n- Type: <feature | bug>\n")
+    _pooled(env)
+    result = _apply(env)
+    assert result["level"] == "pooled" and result["thin"] is False
+    assert result["class_key"] == {"issue_type": None, "complexity": "complex"}
+    assert result["basis"].startswith(POOLED_BASIS)
+
+
+def test_a_class_that_reaches_the_floor_is_the_level_used_and_the_pooled_row_is_unused(
+    tmp_path,
+):
+    env = _write_env(tmp_path, summary=_summary_with_type("Bug"))
+    _pooled(env, p50=88.0)  # a pooled row that could be read, with another p50
+    result = _apply(env)
+    assert result["level"] == "exact" and result["thin"] is False
+    assert result["basis"].startswith(
+        f"reference class Bug, complex (n=5, p50 6, {SNAPSHOT})"
+    )
+    assert "all types" not in result["basis"] and "88" not in result["basis"]
+    assert result["working_time"]["active_hours"] == {"p50": 6, "n": 5, "idle_s": 900}
+    assert result["step_ratio"]["ratio"] == 3  # the Bug entry
+    assert result["projected_hours"] == 6
+
+
+@pytest.mark.parametrize(
+    "issue_type,word,expected",
+    [
+        (
+            "Feature",
+            "complex",
+            f"thin evidence (class Feature, complex, n=2, {SNAPSHOT})",
+        ),
+        ("Epic", "complex", "no records for class Epic, complex"),
+        # a pooled complex row with n=7 is never borrowed by another word
+        (
+            "Docs",
+            "not-complex",
+            f"thin evidence (class Docs, not-complex, n=2, {SNAPSHOT})",
+        ),
+    ],
+)
+def test_when_no_level_reaches_the_floor_the_exact_class_is_reported_thin(
+    tmp_path, issue_type, word, expected
+):
+    env = _write_env(tmp_path, word=word, summary=_summary_with_type(issue_type))
+    _pooled(env, n=2 if word == "complex" else 7)  # n=7 is of the wrong word
+    result = _apply(env)
+    assert result["level"] is None and result["thin"] is True
+    assert result["class_key"] == {"issue_type": issue_type, "complexity": word}
+    assert result["working_time"] is None and result["projected_hours"] is None
+    assert result["overhead"] is None and result["step_ratio"] is None
+    assert result["basis"].startswith(expected)
+    assert "all types" not in result["basis"]
+
+
+def test_a_pooled_level_with_no_active_figure_at_the_threshold_does_not_serve(tmp_path):
+    env = _write_env(tmp_path, summary=_summary_with_type("Feature"))
+    _pooled(env)
+
+    def drop_threshold(data):
+        pooled = data["families"][0]["classes"][-1]
+        pooled["by_threshold"] = [
+            e for e in pooled["by_threshold"] if e["idle_seconds"] != 900
+        ]
+
+    _edit_table(env, drop_threshold)
+    result = _apply(env)
+    assert result["level"] is None and result["thin"] is True
+    assert result["basis"].startswith("thin evidence (class Feature, complex, n=2,")
+
+
+def test_with_an_owner_value_null_the_pooled_level_is_not_read_and_the_basis_is_exact(
+    tmp_path,
+):
+    for missing in (("floor",), ("primary_idle_s",), ("clock_end",)):
+        owners = OWNERS | {name: None for name in missing}
+        env = _write_env(
+            tmp_path / missing[0], owners=owners, summary=_summary_with_type("Feature")
+        )
+        _pooled(env, n=40)
+        result = _apply(env)
+        assert result["level"] is None and result["thin"] is True
+        assert result["working_time"] is None and result["projected_hours"] is None
+        assert result["basis"].startswith("thin evidence (class Feature, complex, ")
+        assert "all types" not in result["basis"]
+
+
+def test_the_shipped_constants_leave_every_level_unreached_with_the_same_basis(
+    tmp_path,
+):
+    # Every owner value null, as shipped, and a pooled row that would reach any floor.
+    env = _write_env(tmp_path, owners=NULL_OWNERS, summary=_summary_with_type("Bug"))
+    _pooled(env, n=40)
+    result = _apply(env)
+    assert set(result) == RESULT_KEYS
+    assert result["level"] is None and result["thin"] is True
+    assert result["working_time"] is None and result["projected_hours"] is None
+    assert result["overhead"] is None and result["step_ratio"] is None
+    assert result["basis"] == (
+        "thin evidence (class Bug, complex, n=5, "
+        f"{SNAPSHOT}); owner values not set: floor, primary_idle_s, clock_end; "
+        "allowance not set"
+    )
+
+
+def test_phase_3_with_a_pooled_level_uses_the_pooled_p50_when_an_arm_is_adopted(
+    tmp_path,
+):
+    env = _write_env(
+        tmp_path / "arm", adopted_arm="arm-a", summary=_summary_with_type("Feature")
+    )
+    _pooled(env)
+    result = _apply(env, 3)
+    text = env.summary.read_text()
+    assert result["level"] == "pooled"
+    assert _line(text, "Effort estimate") == "- Effort estimate: 4.5 hours"  # not 7
+    assert result["headline"] == {
+        "source": "class_p50",
+        "hours": "4.5",
+        "complexity": "complex",
+    }
+    assert "no adopted reference class" not in result["basis"]
+    assert result["basis"].startswith(POOLED_BASIS)
+    assert "- Total: 7 hours" in text  # the Total of the pieces is untouched
+    # Without an adopted arm the headline is the Total, whatever the level.
+    env = _write_env(tmp_path / "noarm", summary=_summary_with_type("Feature"))
+    _pooled(env)
+    result = _apply(env, 3)
+    assert (
+        _line(env.summary.read_text(), "Effort estimate")
+        == "- Effort estimate: 7 hours"
+    )
+    assert result["headline"]["source"] == "total"
+    assert result["basis"].startswith(
+        f"no adopted reference class: worker breakdown total; {POOLED_BASIS}"
+    )
+
+
+def test_phase_3_with_no_level_reaching_the_floor_falls_back_to_the_total(tmp_path):
+    env = _write_env(
+        tmp_path, adopted_arm="arm-a", summary=_summary_with_type("Feature")
+    )
+    result = _apply(env, 3)  # the pooled row has n=2, below the floor
+    assert result["level"] is None and result["thin"] is True
+    assert (
+        _line(env.summary.read_text(), "Effort estimate")
+        == "- Effort estimate: 7 hours"
+    )
+    assert result["headline"]["source"] == "total"
+    assert result["basis"].startswith(
+        "no adopted reference class: worker breakdown total; thin evidence (class Feature"
+    )
+
+
 # --- the command line -------------------------------------------------------------
 
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:922 anchor="computes the class key (issue type plus the structural word, FR-33) and looks it up at each coarser level until n reaches the floor" chk=amiss:n,false:n,harm:n,constraint:y family=class-lookup-coarser-fallback fix=add the coarser level (same word, issue type null, pooled rows of the shipped table) to the class lookup and to the phase 3 else-coarser-key step first=start origin=new: evaluate_class matches only the exact class; the task text requires a lookup at each coarser level until n reaches the floor.

Saved-probe re-check hit locations (may be empty): 108:    or no family keyed ``issue_type`` + ``complex_or_not_complex``),
128:    same word (the row of the structural family whose ``issue_type`` is null).
225:    design's "class p50, else coarser key, else Total". A line the summary
232:    ``class_key`` (``{"issue_type", "complexity"}``), ``thin``, ``level``
635:STRUCTURAL_FAMILY = ["issue_type", "complex_or_not_complex"]
928:def _same_type(value: object, issue_type: str | None) -> bool:
931:        and bool(issue_type)
932:        and value.lower() == issue_type.lower()
967:def evaluate_class(table: dict, issue_type: str | None, word: str, owner: dict) -> dict:
971:    (``issue_type`` null). The first level that is not thin is the one used and
982:            and _same_type(c.get("issue_type"), issue_type)
994:                if c.get("complexity") == word and c.get("issue_type") is None
1032:    issue_type: str | None,
1039:    ``pooled`` reads the entry of the pooled level (``issue_type`` null).
1043:            entry.get("issue_type") is None
1045:            else _same_type(entry.get("issue_type"), issue_type)
1334:    issue_type = _type_of(summary_text)
1336:        evaluated = evaluate_class(table, issue_type, word, owner)
1342:            else step_ratio(table, issue_type, word, owner, pooled)
1348:    outcome["class_key"] = {"issue_type": issue_type, "complexity": word}
1351:    key = f"all types, {word}" if pooled else f"{issue_type or 'unknown'}, {word}"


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
