ab47cd6fcbb2bfaf3d603508ecc0f2b409daf2df
Review one task for spec compliance.

Task brief: ## Task 12: Write `estimate_filter.py` with the active-run pointer

Depends on: Task 6

Create `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py` (stdlib only, deterministic, no model) as in design section 5.2 (FR-39, FR-40): inputs are the issue JSON the orchestrator already fetches (`refs/claim.md:27`), the `Merged pull requests` and `Commits` tables of the scout report (`templates/scout-report.md:21-33`; the `First guesses` block at `:35-38` is cut by heading and never read), the registry's `ignore` list and a run identifier; output is `<D>/estimate/<run-id>/input.md` where `<D>` is the claim folder. Rules: keep title, body requirement lines and non-marked comments; drop whole every comment that carries `<!-- sc:issue:claim -->` or `<!-- sc:issue:accuracy-check -->`; mask, line by line, any line that names complexity, effort, size, hours or a T-shirt size (a closed pattern list kept in the script and pinned by fixtures) and always mask the body's `Effort Estimate (hours)` and `Complexity` lines; never read an issue field, a label, a story file, an analysis report or an earlier run's files; the facts kept from the scout report are PR numbers, titles, merge dates and changed paths with `.dev/` and `.claude/` paths dropped. The script also writes the pointer file `.dev/estimate-active-run.json` at the repository root given by `--root` (run identifier, absolute paths of the run's `input.md` and `output.md`, the definitions file `refs/estimate.md`, the repository root) because the guard hook of Task 14 reads it; a second filter run overwrites the pointer and says so in its output (one active estimate run per checkout in phase 1), and add `.dev/estimate-active-run.json` to the repository `.gitignore`. Fixtures include the body of issue 721 (requirement lines survive) and its own review comment containing `Complexity / size: Complex / L` (masked); the test run prints the precision on the fixture set. Name the script in the "Files of this skill" table of `src/superclaude/skills/sc-issue-protocol/SKILL.md` (`SKILL.md:24-50`).

Acceptance criteria:
- T12.AC1: Tests in `tests/skills/test_issue_estimate_filter.py` pass for: a claim marker comment dropped whole, an accuracy-check comment dropped whole, a line naming hours masked, a `Complexity / size: Complex / L` line masked, the `First guesses` block never present in the output, `.dev/` and `.claude/` paths dropped, the same input giving byte-identical output, and the pointer file holding the fields above.
- T12.AC2: The invariance fixture of FR-39 passes: changing only the scout guess, the `Complexity` field, the body's effort lines, earlier marked comments or the original hours leaves `input.md` byte-identical.
- T12.AC3: The fixture run prints a precision figure and fails if any masked-pattern fixture line survives.
- T12.AC4: `tests/skills/test_issue_protocol.py:147-157` passes with both script files present and named in `SKILL.md`, `test_worker_contract.py` and `test_model_alias_policy.py` still pass, and `make sync-dev`, `make verify-sync` and the `grep -rn 'src/superclaude'` check pass.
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
Start sha: ab47cd6fcbb2bfaf3d603508ecc0f2b409daf2df
Diff against the start snapshot: diff --git a/.gitignore b/.gitignore
index 783f90d74..2200fc9f9 100644
--- a/.gitignore
+++ b/.gitignore
@@ -262,6 +262,9 @@ uv.lock
 # and verification artifacts in the same release directory remain tracked.
 .dev/releases/**/results/phase-*-task-*-output.txt
 
+# Active estimate-run pointer written by sc-issue-protocol's estimate_filter.py; read by the estimate guard hook, per checkout, never tracked.
+.dev/estimate-active-run.json
+
 # codegraph's per-checkout index (created by the codegraph SessionStart hook and
 # `codegraph init`). Its own .codegraph/.gitignore is `*` plus `!.gitignore`, so the
 # folder would still show as untracked and `git add -A` would commit that file.
diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 9b6f16876..b9586219f 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -33,6 +33,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the `I
 | `refs/estimate.md` | claim Wave 4, the estimate job (phase 1, shadow): the definitions of subsystem, complexity and time basis, the summary-line channel rules, the Phases and Shadow records sections and the machine-read constants block |
 | `scripts/origin_repo.py` | Wave 0 of both modes: prints `owner/repo` from `origin`; with `--claim` also checks the claim argument against it |
 | `scripts/estimate_lookup.py` | claim Wave 4, the estimate job: `validate-breakdown --in <run output>` checks the estimate agent's pieces and totals them exactly (JSON `{valid, pieces, total, cause}`); later subcommands are added here |
+| `scripts/estimate_filter.py` | claim Wave 4, the estimate job, before the estimate agent is spawned: writes `<D>/estimate/<run-id>/input.md` (title, body and non-marked comments with the complexity, effort, size and hours lines masked, plus the merged pull requests and commits of `scout.md` without the first guesses) and the active-run pointer `.dev/estimate-active-run.json`; JSON `{status, input, output, kept_lines, masked_lines, dropped_comments, pointer, replaced_pointer}` |
 | `scripts/clickup_claim.py` | claim Wave 3: assigns the matching ClickUp task |
 | `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`), Wave 7 (`worktree`) and Wave 8 (`launch`): the only file that calls `orca` |
 | `templates/scout-report.md` | `scout.md` (both modes) |
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py
new file mode 100644
index 000000000..6004be8a9
--- /dev/null
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py
@@ -0,0 +1,518 @@
+#!/usr/bin/env python3
+"""Build the facts file of the /sc:issue estimate job and set the active-run pointer.
+
+Standard library only, Python 3.10, deterministic, no model, no network, no git.
+Wave 4 of the claim runs this script before it spawns the estimate agent. The
+agent reads the file this script writes and the definitions file, and nothing
+else, so the filter is what keeps the first complexity guess, the hours and the
+earlier claim comments away from the estimate (design sections 5.2 to 5.4;
+requirements FR-39, FR-40, FR-43).
+
+Usage:
+    estimate_filter.py --issue <issue.json> --scout <scout.md> --run <run-id>
+            --claim-folder <D> --root <repo root> [--registry <registry json>]
+            [--definitions <refs/estimate.md path>]
+        Write ``<D>/estimate/<run-id>/input.md``, write the active-run pointer
+        ``<root>/.dev/estimate-active-run.json`` and print one JSON line:
+        ``{"status": "ok", "input": "<abs path>", "output": "<abs path>",
+        "kept_lines": n, "masked_lines": n, "dropped_comments": n,
+        "pointer": "<abs path>", "replaced_pointer": null | "<run id>"}``
+        ``output`` is the path of the run's ``output.md``, which the estimate
+        agent writes; this script never creates it.
+
+Files read, and nothing else: the file named by ``--issue``, the file named by
+``--scout``, the file named by ``--registry`` (only its ``ignore`` list) and,
+to report ``replaced_pointer``, the pointer file this script itself writes. The
+``--definitions`` file is only named in the pointer, never read. An earlier
+run's files, a label, a story file and an analysis report are never read.
+
+Issue JSON (the object of the claim's issue lookup): only ``title``, ``body``
+and the ``body`` of each entry of ``comments`` are read. Labels, assignees,
+author, state, the Complexity issue field and every other key are never
+looked at, so changing one of them cannot change the output.
+
+Rules (the pattern list is ``MASK_PATTERNS``):
+    * Every comment whose body contains ``<!-- sc:issue:claim -->`` or
+      ``<!-- sc:issue:accuracy-check -->`` is dropped whole. The remaining
+      comments are kept and numbered ``### Comment <k>``, k counting the kept
+      comments only, so a dropped comment never changes another one's number.
+    * The title, the body lines and the comment lines are masked line by line:
+      a line that matches one pattern of ``MASK_PATTERNS`` is replaced whole by
+      the constant text ``[masked line]``. The text is constant so that a
+      change in the content of a masked line (a different figure, a different
+      complexity word) never changes the file (FR-39). The body's
+      ``Effort Estimate (hours)`` and ``Complexity`` lines are always masked.
+    * The list is closed and pinned by fixtures. It masks a line that STATES a
+      value: a labelled field (``Complexity:``, ``Effort estimate (hours):``,
+      ``Size:``) also when the label is wrapped in backticks or quotes
+      (```Complexity`: complex``, ``"estimated": "complex"``), a key-style line
+      whose snake_case key names complexity, effort or estimate and has a value
+      (``effort_estimate_hours: 12``), a number of hours, also with a qualifier
+      (``36 man-hours``, ``36 person hours``, ``36 working hours``,
+      ``12 staff hours``), a T-shirt size, a story point figure, a
+      rating verb with a complexity word (``rated "complex"``), the create
+      template name that carries the depth (``issue-feature-simple``). A line
+      that only talks about the topic ("the hours figure is written with no
+      breakdown") is kept: masking every line with the word ``effort`` would
+      remove the requirement lines of an issue about estimation. ``16-hour
+      line``, ``16-hour cut``, ``16-hour decision`` and the like name the
+      launch rule, not an estimate, and are kept.
+    * Residual risk, accepted in the requirements (O-21): free prose that no
+      pattern matches, such as a value written across two lines or a duration
+      in days without an estimate word, passes through.
+    * Facts kept from the scout report: from the ``Merged pull requests since
+      creation`` table the PR number, title, merge date and changed paths, from
+      the ``Commits on the default branch since creation`` table the commit
+      and its changed paths (a commit with no path left is dropped). Paths under
+      ``.dev/`` or ``.claude/`` and paths that start with an entry of the
+      registry's ``ignore`` list are dropped; with no readable ``--registry``
+      the two defaults still apply. A PR title that matches a mask pattern is
+      replaced by ``[masked line]``. The ``### First guesses`` block, from its
+      heading to the next heading, is cut before any parsing and is never read.
+
+input.md layout (fixed):
+    # <title>
+    ## Issue body        the body lines, each masked or kept
+    ## Comments          ``### Comment <k>`` and its lines, per kept comment
+    ## Merged pull requests    ``- #<number> | <title> | <merge date> | <paths>``
+    ## Commits           ``- <sha> | <paths>``
+An empty section holds ``(none)``. The run identifier is not in the file, so the
+same inputs give the same bytes under any run identifier.
+
+Pointer file ``<root>/.dev/estimate-active-run.json`` (sorted keys, 2-space
+indent): ``run_id``, ``input`` (absolute path of ``input.md``), ``output``
+(absolute path of the run's ``output.md``), ``definitions`` (absolute path of
+the definitions file: ``--definitions``, else ``refs/estimate.md`` next to this
+script's folder) and ``root`` (absolute path of the repository root). The guard
+hook of the estimate agent reads it. There is ONE active estimate run per
+checkout in phase 1: a second run overwrites the pointer and its output reports
+the run it replaced as ``replaced_pointer`` (``"unknown"`` when the old pointer
+could not be read). No other run's files are touched or deleted. The filter
+writes no table path anywhere (FR-19): the estimate agent's inputs are
+``input.md`` and the definitions file only.
+
+Result and exit codes:
+    0  ``{"status": "ok", ...}`` or ``{"status": "failed", "cause": "..."}``;
+       every data problem (a missing or unreadable file, invalid JSON, a root
+       that is not a folder, a write error) is a ``failed`` result and writes
+       no ``input.md``
+    2  a bad invocation (argparse): a missing or unknown option, or a run
+       identifier that is not a safe folder name
+"""
+
+from __future__ import annotations
+
+import argparse
+import json
+import re
+import sys
+from pathlib import Path
+
+MASK_TEXT = "[masked line]"
+CLAIM_MARKER = "<!-- sc:issue:claim -->"
+ACCURACY_MARKER = "<!-- sc:issue:accuracy-check -->"
+DEFAULT_IGNORE = (".dev/", ".claude/")
+POINTER_NAME = ".dev/estimate-active-run.json"
+RUN_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
+
+# A line starts with list, quote, table, heading, bold or numbering marks, or a
+# label wrapped in backticks or quotes (`Complexity`: x, "complexity": "x").
+_QUOTES = r"`'\"“”‘’"
+_LEAD = r"^[\s>|*_#+\-\d.)(" + _QUOTES + r"]*"
+# "36 man-hours", "36 person hours", "36 working hours", "12 staff hours"
+_HOURS_QUALIFIER = r"(?:(?:man|person|working|staff)[ -])?"
+_FIELD = (
+    r"(?:complexity|effort|estimates?|estimated|size|sizing|story[ -]points?"
+    r"|t-?shirt(?:[ -]size)?|hours?)\b"
+)
+_TSHIRT = r"(?:xxs|xs|s|m|l|xl|xxl|xxxl)"
+_COMPLEXITY_WORD = r"(?:simple|medium|complex)"
+_LAUNCH_RULE_NOUN = (
+    r"(?:launch|line|cut|cutoff|cut-off|boundary|threshold|rule|clause|limit"
+    r"|decision|routing)"
+)
+
+# The closed list of mask patterns, matched case-insensitively unless a pattern
+# says otherwise. Each entry is pinned by a fixture in
+# tests/skills/test_issue_estimate_filter.py; add a fixture with every change.
+MASK_PATTERNS = (
+    # 0. the body's "Effort Estimate (hours)" line, always
+    re.compile(_LEAD + r"effort\s+estimate\s*\(hours\)", re.IGNORECASE),
+    # 1. a line that starts with the word Complexity, always
+    re.compile(_LEAD + r"complexity\b", re.IGNORECASE),
+    # 2. a labelled field: "Complexity / size:", "Effort estimate:", "Size |"
+    re.compile(
+        _LEAD
+        + _FIELD
+        + r"(?:\s*(?:(?:/|&|,|and|or)\s*)?"
+        + _FIELD
+        + r"|\s*\([^)\n]{0,24}\))*[*_\s"
+        + _QUOTES
+        + r"]*[:|=]",
+        re.IGNORECASE,
+    ),
+    # 2b. a key-style line whose snake_case key names complexity, effort or
+    # estimate and has a value: "effort_estimate_hours: 12"
+    re.compile(
+        _LEAD
+        + r"(?:[a-z0-9]+_)*(?:complexity|effort|estimates?|estimated)"
+        + r"(?:_[a-z0-9]+)*["
+        + _QUOTES
+        + r"]*\s*[:=]\s*\S",
+        re.IGNORECASE,
+    ),
+    # 3. a heading that names effort, estimate, complexity, size or hours
+    re.compile(
+        r"^\s*#{1,6}\s+[^\n]*\b(?:effort|estimates?|estimated|complexity|size"
+        r"|hours?|story points?|t-?shirt)\b",
+        re.IGNORECASE,
+    ),
+    # 4. a number of hours: "8 hours", "2.5h", "4-8 hrs", "a 12-hour task",
+    # "36 man-hours", "36 person hours"
+    re.compile(
+        r"\b\d+(?:[.,]\d+)?\s*" + _HOURS_QUALIFIER + r"(?:hours?|hrs?|h)\b",
+        re.IGNORECASE,
+    ),
+    re.compile(
+        r"\b\d+(?:[.,]\d+)?-hours?\b(?!\s*/|\s+" + _LAUNCH_RULE_NOUN + r"\b)",
+        re.IGNORECASE,
+    ),
+    # 5. a duration next to an effort or estimate word: "estimated 3 days"
+    re.compile(
+        r"\b(?:effort|estimates?|estimated|takes?|took|will take)\b[^\n]{0,25}?"
+        r"\b\d+(?:[.,]\d+)?\s*[- ]?(?:days?|weeks?|minutes?|mins?|months?"
+        r"|sprints?)\b",
+        re.IGNORECASE,
+    ),
+    # 6. a T-shirt size: the word, "Complex / L", "size M", a bare XL
+    re.compile(r"\bt-?shirt\b", re.IGNORECASE),
+    re.compile(r"\b" + _COMPLEXITY_WORD + r"\s*/\s*" + _TSHIRT + r"\b", re.IGNORECASE),
+    re.compile(
+        r"\bsize[ds]?\s*(?:[:=/-]|is|of|as)?\s*" + _TSHIRT + r"\b", re.IGNORECASE
+    ),
+    re.compile(r"\b(?:XXS|XS|XL|XXL|XXXL)\b"),
+    # 7. story points
+    re.compile(r"\bstory[ -]points?\b", re.IGNORECASE),
+    re.compile(r"\b\d+(?:[.,]\d+)?\s*(?:pts?|points?)\b", re.IGNORECASE),
+    # 8. a rating verb with a complexity word: rated "complex"
+    re.compile(
+        r"\b(?:rated|rating|rates|sized|classified\s+as|labell?ed|judged)\b"
+        r"[^\n]{0,40}?\b" + _COMPLEXITY_WORD + r"\b",
+        re.IGNORECASE,
+    ),
+    # 9. "complexity is medium", "complexity: low"
+    re.compile(
+        r"\bcomplexity\b\s*(?:level|rating|class|word)?\s*(?:is|was|=|:|of|->|→)"
+        r"\s*[\"'`*“]*(?:simple|medium|complex|low|moderate|high|trivial"
+        r"|small|large)\b",
+        re.IGNORECASE,
+    ),
+    # 10. "this is a complex feature"
+    re.compile(
+        r"\b(?:is|as|be|was)\s+(?:an?\s+)?"
+        + _COMPLEXITY_WORD
+        + r"\s+(?:issue|feature|bug|task|change|claim)\b",
+        re.IGNORECASE,
+    ),
+    # 11. the create template name carries the depth: issue-feature-simple
+    re.compile(r"\bissue-(?:feature|bug)-(?:simple|complex)\b", re.IGNORECASE),
+)
+
+_HEADING = re.compile(r"^#{1,6}\s")
+_FIRST_GUESSES = re.compile(r"^#{1,6}\s*First guesses\b", re.IGNORECASE)
+_PR_SECTION = re.compile(r"^#{2,3}\s+Merged pull requests\b", re.IGNORECASE)
+_COMMIT_SECTION = re.compile(r"^#{2,3}\s+Commits\b", re.IGNORECASE)
+_SEPARATOR_CELL = re.compile(r"^:?-{3,}:?$")
+_CELL_SPLIT = re.compile(r"(?<!\\)\|")
+_SHA = re.compile(r"\b[0-9a-f]{7,40}\b", re.IGNORECASE)
+_LINES = re.compile(r"\r\n|\r|\n")
+
+
+def is_masked(line: str) -> bool:
+    """True when one pattern of ``MASK_PATTERNS`` matches the line."""
+    return any(pattern.search(line) for pattern in MASK_PATTERNS)
+
+
+def filter_text(text: str) -> tuple[list[str], int, int]:
+    """Mask a text line by line; return the lines, the kept and masked counts.
+
+    Blank lines stay (runs collapse to one, edges are trimmed) and are not
+    counted. A kept line has its trailing white space removed.
+    """
+    lines: list[str] = []
+    kept = masked = 0
+    for raw in _LINES.split(text):
+        line = raw.rstrip()
+        if not line.strip():
+            if lines and lines[-1] != "":
+                lines.append("")
+            continue
+        if is_masked(line):
+            lines.append(MASK_TEXT)
+            masked += 1
+        else:
+            lines.append(line)
+            kept += 1
+    while lines and lines[-1] == "":
+        lines.pop()
+    return lines, kept, masked
+
+
+def is_marked(body: str) -> bool:
+    return CLAIM_MARKER in body or ACCURACY_MARKER in body
+
+
+def cut_first_guesses(text: str) -> list[str]:
+    """The scout lines without the First guesses block (heading to next heading)."""
+    kept: list[str] = []
+    skipping = False
+    for line in _LINES.split(text):
+        if _FIRST_GUESSES.match(line):
+            skipping = True
+            continue
+        if skipping and _HEADING.match(line):
+            skipping = False
+        if not skipping:
+            kept.append(line)
+    return kept
+
+
+def _cells(line: str) -> list[str] | None:
+    """The cells of a table data row, or None for other lines and the header."""
+    stripped = line.strip()
+    if not stripped.startswith("|"):
+        return None
+    cells = [c.strip() for c in _CELL_SPLIT.split(stripped.strip("|"))]
+    if all(_SEPARATOR_CELL.match(c) for c in cells if c):
+        return None
+    return cells
+
+
+def clean_paths(cell: str, ignore: tuple[str, ...]) -> list[str]:
+    """The changed paths of a table cell with the ignored ones dropped."""
+    spans = re.findall(r"`([^`]+)`", cell)
+    if spans:
+        found = [s.strip() for s in spans]
+    else:
+        found = [p.strip() for p in cell.split(",") if p.strip()]
+        found = [p for p in found if not re.search(r"\s", p)]
+    paths: list[str] = []
+    for path in found:
+        shown = path
+        while shown.startswith("./"):
+            shown = shown[2:]
+        if not shown or any(shown.startswith(prefix) for prefix in ignore):
+            continue
+        if path not in paths:
+            paths.append(path)
+    return paths
+
+
+def parse_scout(
+    text: str, ignore: tuple[str, ...]
+) -> tuple[list[tuple[str, str, str, list[str]]], list[tuple[str, list[str]]]]:
+    """Return the PR facts and the commit facts of a scout report."""
+    prs: list[tuple[str, str, str, list[str]]] = []
+    commits: list[tuple[str, list[str]]] = []
+    section = None
+    for line in cut_first_guesses(text):
+        if _HEADING.match(line):
+            if _PR_SECTION.match(line):
+                section = "pr"
+            elif _COMMIT_SECTION.match(line):
+                section = "commit"
+            else:
+                section = None
+            continue
+        cells = _cells(line)
+        if cells is None or section is None:
+            continue
+        if section == "pr":
+            number = re.search(r"#(\d+)", cells[0])
+            if number is None or len(cells) < 2:
+                continue
+            title = " ".join(cells[1].split())
+            merged = cells[2] if len(cells) > 2 else ""
+            files = ", ".join(cells[3:])
+            prs.append((number.group(1), title, merged, clean_paths(files, ignore)))
+        else:
+            shas = _SHA.findall(cells[0])
+            paths = clean_paths(", ".join(cells[1:]), ignore)
+            if paths:
+                commits.extend((sha, paths) for sha in shas)
+    return prs, commits
+
+
+def _section(lines: list[str]) -> str:
+    return "\n".join(lines) if lines else "(none)"
+
+
+def build_input(
+    issue: dict, scout_text: str, ignore: tuple[str, ...]
+) -> tuple[str, dict]:
+    """Return the text of input.md and its counts."""
+    kept = masked = dropped = 0
+    title = " ".join(str(issue.get("title") or "").split())
+    if not title:
+        title = "(no title)"
+    elif is_masked(title):
+        title = MASK_TEXT
+        masked += 1
+    body_lines, k, m = filter_text(str(issue.get("body") or ""))
+    kept += k
+    masked += m
+    comment_blocks: list[str] = []
+    for comment in issue.get("comments") or []:
+        body = comment.get("body") if isinstance(comment, dict) else None
+        if not isinstance(body, str):
+            continue
+        if is_marked(body):
+            dropped += 1
+            continue
+        lines, k, m = filter_text(body)
+        if not lines:
+            continue
+        kept += k
+        masked += m
+        number = len(comment_blocks) + 1
+        comment_blocks.append(f"### Comment {number}\n\n" + "\n".join(lines))
+    prs, commits = parse_scout(scout_text, ignore)
+    pr_lines = []
+    for number, pr_title, merged, paths in prs:
+        if is_masked(pr_title):
+            pr_title = MASK_TEXT
+            masked += 1
+        shown = ", ".join(paths) if paths else "none"
+        pr_lines.append(f"- #{number} | {pr_title} | {merged} | {shown}")
+    commit_lines = [f"- {sha} | {', '.join(paths)}" for sha, paths in commits]
+    blocks = [
+        f"# {title}",
+        "## Issue body\n\n" + _section(body_lines),
+        "## Comments\n\n" + ("\n\n".join(comment_blocks) or "(none)"),
+        "## Merged pull requests\n\n" + _section(pr_lines),
+        "## Commits\n\n" + _section(commit_lines),
+    ]
+    stats = {"kept_lines": kept, "masked_lines": masked, "dropped_comments": dropped}
+    return "\n\n".join(blocks) + "\n", stats
+
+
+def _failed(cause: str) -> dict:
+    return {"status": "failed", "cause": cause}
+
+
+def _read_json(path: str, what: str) -> tuple[object, str | None]:
+    try:
+        return json.loads(Path(path).read_text(encoding="utf-8")), None
+    except OSError as error:
+        return None, f"cannot read {what} {path}: {error.strerror or error}"
+    except ValueError as error:
+        return None, f"{what} {path} is not valid JSON: {error}"
+
+
+def read_ignore(path: str | None) -> tuple[str, ...]:
+    """The defaults plus the ``ignore`` list of a readable registry."""
+    ignore = list(DEFAULT_IGNORE)
+    if not path:
+        return tuple(ignore)
+    data, problem = _read_json(path, "registry")
+    listed = data.get("ignore") if isinstance(data, dict) and not problem else None
+    if isinstance(listed, list):
+        for item in listed:
+            if isinstance(item, str) and item.strip() and item not in ignore:
+                ignore.append(item)
+    return tuple(ignore)
+
+
+def read_previous_run(pointer: Path) -> str | None:
+    """The run id of an existing pointer, ``unknown`` when it is unreadable."""
+    if not pointer.is_file():
+        return None
+    try:
+        run_id = json.loads(pointer.read_text(encoding="utf-8")).get("run_id")
+    except (OSError, ValueError, AttributeError):
+        return "unknown"
+    return run_id if isinstance(run_id, str) and run_id else "unknown"
+
+
+def default_definitions() -> Path:
+    return Path(__file__).resolve().parent.parent / "refs" / "estimate.md"
+
+
+def execute(args: argparse.Namespace) -> dict:
+    issue, problem = _read_json(args.issue, "issue JSON")
+    if problem:
+        return _failed(problem)
+    if not isinstance(issue, dict):
+        return _failed(f"issue JSON {args.issue} is not an object")
+    for field in ("title", "body"):
+        if issue.get(field) is not None and not isinstance(issue[field], str):
+            return _failed(f"issue JSON field {field} is not text")
+    if issue.get("comments") is not None and not isinstance(issue["comments"], list):
+        return _failed("issue JSON field comments is not a list")
+    try:
+        scout_text = Path(args.scout).read_text(encoding="utf-8")
+    except (OSError, ValueError) as error:
+        detail = getattr(error, "strerror", None) or error
+        return _failed(f"cannot read scout file {args.scout}: {detail}")
+    root = Path(args.root).resolve()
+    if not root.is_dir():
+        return _failed(f"root {args.root} is not a folder")
+    text, stats = build_input(issue, scout_text, read_ignore(args.registry))
+    run_folder = Path(args.claim_folder).resolve() / "estimate" / args.run
+    input_path = run_folder / "input.md"
+    output_path = run_folder / "output.md"
+    definitions = (
+        Path(args.definitions).resolve() if args.definitions else default_definitions()
+    )
+    pointer = root / POINTER_NAME
+    replaced = read_previous_run(pointer)
+    record = {
+        "run_id": args.run,
+        "input": str(input_path),
+        "output": str(output_path),
+        "definitions": str(definitions),
+        "root": str(root),
+    }
+    try:
+        run_folder.mkdir(parents=True, exist_ok=True)
+        input_path.write_bytes(text.encode("utf-8"))
+        pointer.parent.mkdir(parents=True, exist_ok=True)
+        pointer.write_bytes(
+            (json.dumps(record, indent=2, sort_keys=True) + "\n").encode("utf-8")
+        )
+    except OSError as error:
+        input_path.unlink(missing_ok=True)
+        return _failed(f"cannot write {error.filename}: {error.strerror or error}")
+    return {
+        "status": "ok",
+        "input": str(input_path),
+        "output": str(output_path),
+        **stats,
+        "pointer": str(pointer),
+        "replaced_pointer": replaced,
+    }
+
+
+def build_parser() -> argparse.ArgumentParser:
+    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
+    parser.add_argument("--issue", required=True, metavar="ISSUE_JSON")
+    parser.add_argument("--scout", required=True, metavar="SCOUT_MD")
+    parser.add_argument("--run", required=True, metavar="RUN_ID")
+    parser.add_argument("--claim-folder", required=True, metavar="D")
+    parser.add_argument("--root", required=True, metavar="REPO_ROOT")
+    parser.add_argument("--registry", default=None, metavar="REGISTRY_JSON")
+    parser.add_argument("--definitions", default=None, metavar="ESTIMATE_MD")
+    return parser
+
+
+def main(argv: list[str] | None = None) -> int:
+    parser = build_parser()
+    args = parser.parse_args(argv)
+    if not RUN_ID.match(args.run):
+        parser.error(f"--run {args.run!r} is not a safe folder name")
+    print(json.dumps(execute(args), sort_keys=False))
+    return 0
+
+
+if __name__ == "__main__":
+    sys.exit(main())
diff --git a/tests/skills/test_issue_estimate_filter.py b/tests/skills/test_issue_estimate_filter.py
new file mode 100644
index 000000000..2d84cbabf
--- /dev/null
+++ b/tests/skills/test_issue_estimate_filter.py
@@ -0,0 +1,1017 @@
+"""Behavior tests for the /sc:issue estimate filter script (FR-39, FR-40, FR-43).
+
+Enforcement type: EXECUTABLE (script behavior). The script is loaded by path, the
+same way test_issue_repo_resolution.py loads origin_repo.py; the exit-code and
+stdout contract is also checked through a real subprocess.
+
+The fixtures are built inline. The body of issue 721 and its backlog review
+comment are the real text of the fork's issue (read-only fetch of title, body and
+comments of IronbellyOrg/IronClaude issue 721 on 2026-12-01, trimmed to the lines
+used here), plus the "Effort Estimate (hours) and Complexity" section that the
+create template for a complex feature writes, which issue 721 itself lacks. The
+scout report fixture is the real scout of issue 721 trimmed, plus invented rows
+that carry an ignored path and a hours figure in a title. Every fixture line is
+tagged by hand: ``K`` the line must survive, ``M`` it states a complexity, effort,
+size or hours value and must be masked, ``B`` a blank line.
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
+_REPO_ROOT = Path(__file__).resolve().parents[2]
+_SKILL = _REPO_ROOT / "src/superclaude/skills/sc-issue-protocol"
+_SCRIPT = _SKILL / "scripts/estimate_filter.py"
+_spec = importlib.util.spec_from_file_location("estimate_filter", _SCRIPT)
+ef = importlib.util.module_from_spec(_spec)
+_spec.loader.exec_module(ef)
+
+# The write verbs of test_worker_contract.py (WRITE_VERB_RE), pinned here as a literal.
+_WRITE_VERBS = re.compile(
+    r"\b(?:git(?:\s+-C\s+\S+)?\s+(?:add|commit|push|merge|stash|update-ref"
+    r"|worktree\s+(?:add|remove))|gh\s+(?:pr|api))(?![\w-])"
+)
+
+RUN = "20261201T013246Z-a1b2c3"
+MASK = "[masked line]"
+
+# --- fixtures -----------------------------------------------------------------------
+
+BODY_TAGGED = """\
+K|## Feature Summary
+B|
+K|Refactor the `/sc:issue --claim` pipeline so its effort and complexity estimates are grounded, informed by research and by parallel tests against actual agent working time.
+B|
+K|## Problem Statement
+B|
+M|A small change confined to one template folder was rated "complex" at a figure over the 16-hour line, although the work was a few hours. Four causes were found in the pipeline:
+B|
+K|- The hours figure is written with no per-piece breakdown, so nothing can be checked.
+K|- The detail worker is told the first lookup's complexity guess, so its estimate is anchored on it.
+K|- The rule "more than one subsystem" in `refs/claim.md` is undefined, and it fired on a single folder.
+M|- The 16-hour cut decides the default launch level: a feature over 16 hours only plans, a feature at or under 16 hours also builds. A borderline number therefore decides how far the launched agent goes.
+B|
+K|## User Story
+B|
+K|As someone claiming an issue, I want a grounded effort and complexity estimate so that the launch level reflects the work involved.
+B|
+K|## Proposed Solution
+B|
+K|First, research how similar effort and complexity estimation problems have been handled with Jev, the TypeSafe System One decision model (typed questions answered with calibrated probabilities). Then brainstorm a series of parallel back-tests that compare past issue completions and implementations with the active working time they actually took. Use the findings to refactor the claim estimate and complexity process, including the rubric and the launch-level rule that depends on it.
+B|
+K|## Acceptance Criteria
+B|
+K|- [ ] Research documents relevant Jev use cases and informs a series of parallel back-test designs against past issue implementations.
+K|- [ ] Back-tests compare estimates with **active working time**, the time from the start to the finish of the agent's work, excluding idle periods such as waiting for a person, holds and sleep. Wall-clock elapsed time is not used, because it contains a lot of idle time.
+K|- [ ] The research records where active time can be recorded or reconstructed. Session or transcript timestamps and Orca worker dispatch and `worker_done` times are possible leads, not established data sources.
+K|- [ ] The refactored pipeline requires a per-piece hours breakdown, removes the anchoring on the first guess, defines "subsystem", and evaluates its effect on the launch-level decision on both sides of the 16-hour line.
+B|
+K|## Out of Scope
+B|
+K|Not known yet.
+B|
+K|## Components Affected
+B|
+K|Paths in `IronbellyOrg/IronClaude` on `master` (verified to exist through the GitHub contents API; the skill's folder holds `SKILL.md`, `refs/`, `scripts/` and `templates/`):
+B|
+K|- `src/superclaude/skills/sc-issue-protocol/refs/claim.md`: the Wave 4 effort and complexity rubric and the Wave 5 launch-level rule.
+K|- `src/superclaude/skills/sc-issue-protocol/refs/create.md`: Wave 2 maps create depth to the Complexity field.
+K|- `src/superclaude/skills/sc-issue-protocol/SKILL.md`: overview of both modes.
+K|- The claim detail workers `issue-worker-t1` and `issue-worker-t2` under `src/superclaude/agents/` (path not verified).
+B|
+K|## Related Issues/PRs
+B|
+K|None.
+B|
+K|## Priority
+B|
+K|Medium: planned feature that improves claim estimates and the launch decision (Priority rule set: a planned feature).
+B|
+K|## Fix approach
+B|
+K|Repo: IronbellyOrg/IronClaude. Base branch: `master` (the repository's default branch).
+B|
+K|Commands, in order: `/sc:research` (Jev use cases), `/sc:brainstorm` (parallel back-test designs), `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.
+B|
+K|Steps, in order:
+B|
+K|- Step 1: Research Jev and active-time evidence for the estimation problem in `refs/claim.md`; then brainstorm parallel historical back-tests and a measurement method that excludes idle time.
+K|- Step 2: Plan and implement the evidence-backed changes to `refs/claim.md`, the claim detail workers and, if the findings warrant it, the create-depth rule in `refs/create.md`; align the `SKILL.md` overview. Submit the change for review.
+B|
+K|## Test plan
+B|
+K|- Tests to add or change: **Assumption:** extend the existing issue-protocol tests, if there are any (not verified), to cover independent sizing, per-piece effort, subsystem classification and the 16-hour launch boundary; use the agreed historical back-tests to compare estimates with measured active work.
+K|- Regression gate: **Assumption:** the repository's full test suite, lint and sync checks, using the commands documented in that checkout.
+K|- How a reviewer verifies: review the Jev research, the parallel back-test designs and the active-time evidence; run the documented test, lint and sync commands and confirm they pass, including both sides of the 16-hour boundary.
+B|
+M|<!-- sc:issue:create template=issue-feature-simple -->
+B|
+M|## Effort Estimate (hours) and Complexity
+B|
+M|- Effort Estimate (hours): 12
+M|- Complexity: complex, because two subsystems change
+"""
+
+REVIEW_COMMENT_TAGGED = """\
+K|## Backlog review, 2026-11-24
+B|
+K|Read-only review of this issue against the current source and its history (automated analysis, then an independent evidence review that passed).
+B|
+K|- **State:** still-relevant
+M|- **Complexity / size:** Complex / L
+K|- **Priority:** P2
+B|
+K|#### Concrete next steps
+K|These are remaining backlog recommendations, not changes performed or authorization to launch experiments.
+B|
+K|1. Research Jev use cases for grounded estimation, then identify which historical session, transcript or Orca records can support active working time. Treat dispatch-to-completion duration as wall-clock evidence only until idle, owner waits, holds and sleep can be excluded; document missing data rather than inventing active hours. No source of reliable active-time data was established by this review.
+K|2. Brainstorm parallel historical back-test designs from that evidence. Freeze the task sample, independent estimate inputs, per-piece work categories, idle-exclusion method and comparison measures before measuring results; include examples on both sides of the 16-hour boundary and single-folder changes. Distinguish designs from observed runs.
+K|3. Plan and implement the supported estimate changes together: require a per-piece hours breakdown in the summary, prevent the detail estimator from receiving the first complexity guess while preserving factual scout evidence, define subsystem, and evaluate whether the current launch rule should change. Do not choose a replacement cutoff or install Jev solely on this static review.
+K|5. Extend the existing issue-protocol tests for independent inputs, per-piece totals, subsystem examples, and 16-hour/either-side routing cases. Preserve explicit pipeline overrides and invalid-input fallback unless the approved design changes them.
+B|
+K|- [#636, choose the default claim pipeline from issue type/complexity/hours](https://github.com/IronbellyOrg/IronClaude/pull/636), MERGED: it is background for the 16-hour decision, not completion of #721.
+"""
+
+FINDINGS_COMMENT = (
+    "The full findings file for this issue is at "
+    "https://github.com/IronbellyOrg/IronClaude/blob/05ef7aac089e545ac78c7bf098df05bef6f5c8ed"
+    "/.dev/issuecleanup/g5/721/findings.md. It is part of PR 861."
+)
+
+ACCURACY_COMMENT = """\
+## Accuracy check for #721
+
+**Verdict:** out_of_date ACCURACY-ONLY-7f3a
+
+| 1 | "The hours figure is written with no per-piece breakdown" | still true | `refs/claim.md:61` |
+
+<!-- sc:issue:accuracy-check -->
+"""
+
+CLAIM_COMMENT = """\
+## Claimed by @clayphi CLAIM-ONLY-91c2
+
+- **Accuracy check:** out_of_date
+
+- **Effort estimate:** 36 hours
+- **Complexity:** complex
+- **Type:** feature
+
+<!-- sc:issue:claim -->
+"""
+
+SCOUT_TEMPLATE = """\
+# Scout report
+
+- Mode: claim
+- Repo: IronbellyOrg/IronClaude
+- Written by: issue-worker-t3
+
+## Claim
+
+- Issue: #721
+- Created at: 2026-11-22T00:23:14Z
+
+### Merged pull requests since creation
+
+- Result truncated at the 200 limit: no (88 results).
+
+| PR | Title | Merged at | Changed files |
+|---|---|---|---|
+| [#931](https://github.com/IronbellyOrg/IronClaude/pull/931) | Add addendum epic and stories | 2026-11-28T21:10:33Z | `.dev/iterations/iteration-3/stories/721.md`, `.dev/iterations/iteration-3/epics/E2B-clay.md`, other stories and README |
+| [#856](https://github.com/IronbellyOrg/IronClaude/pull/856) | Release integration into master | 2026-11-26T04:28:32Z | `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `refs/claim.md`, launch-level observations and tests |
+| [#852](https://github.com/IronbellyOrg/IronClaude/pull/852) | Ask only on supported create contradiction | 2026-11-26T11:28:07Z | `src/superclaude/agents/issue-worker-t1.md`, `.claude/agents/issue-worker-t1.md`, `docs/generated/report.md`, `tests/skills/test_issue_protocol.py` |
+| #777 | Cap claim runs at 8 hours | 2026-11-27T10:00:00Z | `src/superclaude/cli/main.py` |
+
+### Commits on the default branch since creation
+
+| Commit | Changed files |
+|---|---|
+| ee57a8701, 6db752424 | `.dev/iterations/iteration-3/stories/721.md` |
+| 5e9195405, 9421d87dd | `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `refs/claim.md`, `.claude/skills/x/SKILL.md` |
+| 4e35750e7 | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` |
+
+### First guesses
+
+{GUESSES}
+
+## Create
+
+### Repo labels
+
+bug
+"""
+
+GUESSES = """\
+- Complexity: complex: GUESS-MARKER-3b9d research and coordinated changes.
+- Type: feature: the issue requests a new estimation process."""
+
+REGISTRY = {
+    "repository": "IronbellyOrg/IronClaude",
+    "ignore": [".dev/", ".claude/", "docs/generated/"],
+    "entries": [],
+}
+
+
+def _untag(block):
+    """Return (text, expectations): expectations is a list of (tag, line) pairs."""
+    lines, pairs = [], []
+    for raw in block.splitlines():
+        tag, _, line = raw.partition("|")
+        assert tag in ("K", "M", "B"), raw
+        lines.append(line)
+        if tag != "B":
+            pairs.append((tag, line))
+    return "\n".join(lines) + "\n", pairs
+
+
+BODY_TEXT, BODY_PAIRS = _untag(BODY_TAGGED)
+REVIEW_TEXT, REVIEW_PAIRS = _untag(REVIEW_COMMENT_TAGGED)
+
+
+def _scout(guesses=GUESSES):
+    return SCOUT_TEMPLATE.replace("{GUESSES}", guesses)
+
+
+def _issue(body=BODY_TEXT, extra_comments=(), review=REVIEW_TEXT, title=None, **fields):
+    issue = {
+        "title": title
+        or "[FEATURE] Refactor the claim pipeline to accurately estimate time"
+        " and complexity",
+        "body": body,
+        "comments": [
+            *({"body": c} for c in extra_comments),
+            {"body": review},
+            {"body": FINDINGS_COMMENT},
+            {"body": ACCURACY_COMMENT},
+            {"body": CLAIM_COMMENT},
+        ],
+    }
+    issue.update(fields)
+    return issue
+
+
+class Setup:
+    """One scratch checkout: an issue file, a scout file, a registry, a root."""
+
+    def __init__(self, tmp_path, capsys):
+        self.tmp = tmp_path
+        self.capsys = capsys
+        self.root = tmp_path / "repo"
+        self.root.mkdir()
+        self.claim = tmp_path / "claim"
+        self.registry = tmp_path / "registry.json"
+        self.registry.write_text(json.dumps(REGISTRY))
+        self.issue_file = tmp_path / "issue.json"
+        self.scout_file = tmp_path / "scout.md"
+
+    def run(self, issue=None, scout=None, run=RUN, registry=True, extra=()):
+        self.issue_file.write_text(json.dumps(issue or _issue()))
+        self.scout_file.write_text(scout if scout is not None else _scout())
+        argv = [
+            "--issue", str(self.issue_file),
+            "--scout", str(self.scout_file),
+            "--run", run,
+            "--claim-folder", str(self.claim),
+            "--root", str(self.root),
+            *(["--registry", str(self.registry)] if registry else []),
+            *extra,
+        ]  # fmt: skip
+        self.capsys.readouterr()
+        assert ef.main(argv) == 0
+        out = self.capsys.readouterr().out
+        assert out.count("\n") == 1, "exactly one JSON line on stdout"
+        return json.loads(out)
+
+    def input_text(self, run=RUN):
+        return (self.claim / "estimate" / run / "input.md").read_text()
+
+
+@pytest.fixture
+def box(tmp_path, capsys):
+    return Setup(tmp_path, capsys)
+
+
+def _between(text, start, end):
+    head = text.index(start) + len(start)
+    return text[head : text.index(end, head)]
+
+
+def _body_lines(text):
+    section = _between(text, "\n## Issue body\n\n", "\n\n## Comments\n\n")
+    return [line for line in section.split("\n") if line.strip()]
+
+
+def _comment_lines(text):
+    section = _between(text, "\n## Comments\n\n", "\n\n## Merged pull requests\n\n")
+    return [
+        line
+        for line in section.split("\n")
+        if line.strip() and not re.fullmatch(r"### Comment \d+", line)
+    ]
+
+
+def _pr_lines(text):
+    section = text.split("\n## Merged pull requests\n\n", 1)[1]
+    return section.split("\n\n## Commits\n\n")[0].split("\n")
+
+
+def _commit_lines(text):
+    return text.split("\n## Commits\n\n", 1)[1].rstrip("\n").split("\n")
+
+
+# --- comments ----------------------------------------------------------------------
+
+
+def test_claim_marker_comment_dropped_whole(box):
+    result = box.run()
+    text = box.input_text()
+    assert result["dropped_comments"] == 2
+    for gone in ("CLAIM-ONLY-91c2", "Claimed by", "36 hours", "- **Type:** feature"):
+        assert gone not in text
+    assert "sc:issue:claim" not in text
+
+
+def test_accuracy_check_comment_dropped_whole(box):
+    box.run()
+    text = box.input_text()
+    for gone in ("ACCURACY-ONLY-7f3a", "Accuracy check for", "out_of_date"):
+        assert gone not in text
+    assert "sc:issue:accuracy-check" not in text
+
+
+def test_kept_comments_are_numbered_by_kept_comments_only(box):
+    box.run()
+    text = box.input_text()
+    assert re.findall(r"^### Comment \d+$", text, re.M) == [
+        "### Comment 1",
+        "### Comment 2",
+    ]
+    assert "### Comment 1\n\n## Backlog review, 2026-11-24" in text
+    assert "full findings file for this issue" in text
+
+
+# --- masking -----------------------------------------------------------------------
+
+
+def test_line_naming_hours_masked(box):
+    comment = "Plan.\nIt should take about 8 hours of work.\nSecond line stays."
+    box.run(_issue(extra_comments=[comment]))
+    lines = _comment_lines(box.input_text())
+    assert "Plan." in lines and "Second line stays." in lines
+    assert "It should take about 8 hours of work." not in lines
+    assert "8 hours" not in box.input_text().split("## Merged pull requests")[0]
+
+
+def test_complexity_size_line_from_the_721_review_comment_masked(box):
+    box.run()
+    text = box.input_text()
+    assert "Complex / L" not in text
+    assert "Complexity / size" not in text
+    lines = _comment_lines(text)
+    at = lines.index("- **State:** still-relevant")
+    assert lines[at : at + 3] == [
+        "- **State:** still-relevant",
+        MASK,
+        "- **Priority:** P2",
+    ]
+
+
+def test_body_effort_estimate_and_complexity_lines_always_masked(box):
+    box.run()
+    text = box.input_text()
+    for gone in ("Effort Estimate (hours)", "Complexity: complex", "two subsystems"):
+        assert gone not in text
+    assert _body_lines(text)[-3:] == [MASK, MASK, MASK]
+
+
+def test_requirement_lines_of_the_721_body_survive(box):
+    box.run()
+    lines = _body_lines(box.input_text())
+    for needle in (
+        "- [ ] Back-tests compare estimates with **active working time**",
+        "- [ ] The refactored pipeline requires a per-piece hours breakdown",
+        "- The hours figure is written with no per-piece breakdown",
+        "- Step 2: Plan and implement the evidence-backed changes",
+    ):
+        assert any(line.startswith(needle) for line in lines), needle
+
+
+def test_the_title_is_kept_or_masked_like_a_line(box):
+    box.run(_issue(title="Cap claim runs at 8 hours"))
+    assert box.input_text().startswith(f"# {MASK}\n\n## Issue body\n")
+    box.run(_issue(title="Estimate claims from evidence"), run="r2")
+    assert box.input_text("r2").startswith("# Estimate claims from evidence\n")
+
+
+# One entry per way a line is masked or kept: the pinned behavior of MASK_PATTERNS.
+MASKED_LINES = [
+    "Effort Estimate (hours): 12",
+    "- Effort Estimate (hours): Not known yet",
+    "## Effort Estimate (hours) and Complexity",
+    "Complexity: complex",
+    "- Complexity: simple, a one-folder change",
+    "Complexity",
+    "Complexity of the pipeline is a concern.",
+    "**Complexity / size:** Complex / L",
+    "| Complexity | medium |",
+    "- **Effort estimate:** 36 hours",
+    "Estimated effort: 3 days",
+    "Size: M",
+    "T-shirt size: XL",
+    "It should take about 8 hours.",
+    "Roughly 2.5h of work",
+    "4-8 hrs",
+    "This is a 12-hour task.",
+    "It will take 3 days to finish.",
+    "Story points: 5",
+    "That is 3 story points.",
+    "Worth 5 pts.",
+    "The change was rated complex by the first lookup.",
+    "I think this is a complex feature.",
+    "Sized XL by the team",
+    "size: l",
+    "<!-- sc:issue:create template=issue-feature-complex -->",
+    "<!-- sc:issue:create template=issue-bug-simple -->",
+    "Over the 16 hours limit",
+    "`Complexity`: complex",
+    "`Effort Estimate (hours)`: 5",
+    '"complexity": "complex",',
+    '"estimated": "complex"',
+    "effort_estimate_hours: 12",
+    "36 man-hours",
+    "36 person hours",
+    "36 working hours",
+    "36 person-hours",
+    "12 staff hours",
+]
+KEPT_LINES = [
+    "The hours figure is written with no per-piece breakdown.",
+    "Refactor the pipeline so its effort and complexity estimates are grounded.",
+    "## Feature Summary",
+    "Evaluate the 16-hour line on both sides.",
+    "Both sides of the 16-hour boundary and single-folder changes.",
+    "16-hour/either-side routing cases",
+    "It is background for the 16-hour decision.",
+    "A 16-hour cut decides the launch level.",
+    "- Back-tests compare estimates with **active working time**.",
+    "Use the size of the folder as one input.",
+    "Size matters: it is one input.",
+    "Complex-claim routing is described below.",
+    "Wave 4 takes the estimate from the worker.",
+    "Priority: Medium: planned feature that improves claim estimates",
+    "Tests: 5 passed in 3 minutes",
+    "Keep retries under 30 days of retention.",
+    "The L2 cache holds hours of data.",
+    "Run the tests 3 times.",
+    "<!-- sc:issue:create template=issue-feature -->",
+    "the hours figure is written with no per-piece breakdown",
+    "Explain what the `complexity` field means in the rubric.",
+    "The `effort_estimate` key is read by the launch rule only.",
+    "Working hours of the reviewer are not recorded.",
+]
+
+
+@pytest.mark.parametrize("line", MASKED_LINES)
+def test_pinned_masked_line(line):
+    assert ef.is_masked(line)
+    assert ef.filter_text(line) == ([MASK], 0, 1)
+
+
+@pytest.mark.parametrize("line", KEPT_LINES)
+def test_pinned_kept_line(line):
+    assert not ef.is_masked(line)
+    assert ef.filter_text(line) == ([line], 1, 0)
+
+
+def test_mask_patterns_are_a_closed_tuple_of_compiled_regexes():
+    assert isinstance(ef.MASK_PATTERNS, tuple)
+    assert ef.MASK_PATTERNS
+    assert all(isinstance(p, re.Pattern) for p in ef.MASK_PATTERNS)
+    assert ef.MASK_TEXT == MASK
+
+
+def test_masked_text_is_constant_whatever_the_masked_content():
+    one = ef.filter_text("- Effort Estimate (hours): 4\n- Complexity: simple")
+    two = ef.filter_text("- Effort Estimate (hours): 400\n- Complexity: complex")
+    assert one == two == ([MASK, MASK], 0, 2)
+
+
+# --- the scout report --------------------------------------------------------------
+
+
+def test_first_guesses_block_never_present_in_the_output(box):
+    box.run()
+    text = box.input_text()
+    assert "GUESS-MARKER-3b9d" not in text
+    assert "First guesses" not in text
+    assert "the issue requests a new estimation process" not in text
+
+
+def test_first_guesses_cut_runs_to_the_next_heading_only():
+    prs, commits = ef.parse_scout(
+        "### Merged pull requests since creation\n\n"
+        "| PR | Title | Merged at | Changed files |\n|---|---|---|---|\n"
+        "| #1 | Before | 2026-01-01 | `a.py` |\n\n"
+        "### First guesses\n\n"
+        "| #2 | Inside the block | 2026-01-02 | `b.py` |\n\n"
+        "### Merged pull requests since creation\n\n"
+        "| #3 | After the block | 2026-01-03 | `c.py` |\n",
+        ef.DEFAULT_IGNORE,
+    )
+    assert [number for number, *_ in prs] == ["1", "3"]
+    assert commits == []
+
+
+def test_dev_and_claude_paths_dropped_and_registry_ignore_path_dropped(box):
+    box.run()
+    text = box.input_text()
+    facts = "\n".join(_pr_lines(text) + _commit_lines(text))
+    for gone in (".dev/", ".claude/", "docs/generated/", "721.md", "E2B-clay"):
+        assert gone not in facts
+    assert _pr_lines(text) == [
+        "- #931 | Add addendum epic and stories | 2026-11-28T21:10:33Z | none",
+        "- #856 | Release integration into master | 2026-11-26T04:28:32Z | "
+        "src/superclaude/skills/sc-issue-protocol/SKILL.md, refs/claim.md",
+        "- #852 | Ask only on supported create contradiction | "
+        "2026-11-26T11:28:07Z | src/superclaude/agents/issue-worker-t1.md, "
+        "tests/skills/test_issue_protocol.py",
+        f"- #777 | {MASK} | 2026-11-27T10:00:00Z | src/superclaude/cli/main.py",
+    ]
+    assert _commit_lines(text) == [
+        "- 5e9195405 | src/superclaude/skills/sc-issue-protocol/SKILL.md, refs/claim.md",
+        "- 9421d87dd | src/superclaude/skills/sc-issue-protocol/SKILL.md, refs/claim.md",
+        "- 4e35750e7 | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py",
+    ]
+
+
+def test_without_a_registry_dev_and_claude_are_still_dropped(box):
+    box.run(registry=False, run="r-none")
+    text = box.input_text("r-none")
+    facts = "\n".join(_pr_lines(text) + _commit_lines(text))
+    assert ".dev/" not in facts and ".claude/" not in facts
+    assert "docs/generated/report.md" in facts  # only the registry drops it
+    box.registry.write_text("{ not json")
+    box.run(run="r-bad")
+    text = box.input_text("r-bad")
+    facts = "\n".join(_pr_lines(text) + _commit_lines(text))
+    assert ".dev/" not in facts and ".claude/" not in facts
+    assert "docs/generated/report.md" in facts
+
+
+def test_registry_ignore_is_a_plain_prefix(box):
+    registry = dict(REGISTRY, ignore=[".dev/", ".claude/", "tests/"])
+    box.registry.write_text(json.dumps(registry))
+    box.run()
+    text = box.input_text()
+    assert "tests/skills/test_issue_protocol.py" not in text
+    assert "docs/generated/report.md" in text
+
+
+def test_scout_with_no_tables_gives_empty_fact_sections(box):
+    box.run(scout="# Scout report\n\nNothing known yet.\n")
+    text = box.input_text()
+    assert text.endswith("## Merged pull requests\n\n(none)\n\n## Commits\n\n(none)\n")
+
+
+# --- determinism, runs and the pointer ---------------------------------------------
+
+
+def test_same_input_gives_byte_identical_output(box):
+    box.run(run="first")
+    first = box.input_text("first")
+    box.run(run="second")
+    assert box.input_text("second").encode() == first.encode()
+    box.run(run="first")
+    assert box.input_text("first").encode() == first.encode()
+
+
+def test_result_line_and_counts(box):
+    result = box.run()
+    root = box.root.resolve()
+    run_dir = box.claim.resolve() / "estimate" / RUN
+    assert result["status"] == "ok"
+    assert result["input"] == str(run_dir / "input.md")
+    assert result["output"] == str(run_dir / "output.md")
+    assert result["pointer"] == str(root / ".dev/estimate-active-run.json")
+    assert result["replaced_pointer"] is None
+    assert result["dropped_comments"] == 2
+    expected_keep = sum(1 for t, _ in BODY_PAIRS + REVIEW_PAIRS if t == "K") + 1
+    expected_mask = sum(1 for t, _ in BODY_PAIRS + REVIEW_PAIRS if t == "M")
+    assert result["kept_lines"] == expected_keep  # +1: the findings comment
+    assert result["masked_lines"] == expected_mask + 1  # +1: the PR #777 title
+    assert not (run_dir / "output.md").exists(), "the agent writes output.md"
+
+
+def test_pointer_file_holds_the_fields(box):
+    result = box.run()
+    pointer = Path(result["pointer"])
+    root = box.root.resolve()
+    run_dir = box.claim.resolve() / "estimate" / RUN
+    data = json.loads(pointer.read_text())
+    assert sorted(data) == ["definitions", "input", "output", "root", "run_id"]
+    assert data == {
+        "run_id": RUN,
+        "input": str(run_dir / "input.md"),
+        "output": str(run_dir / "output.md"),
+        "definitions": str((_SKILL / "refs/estimate.md").resolve()),
+        "root": str(root),
+    }
+    assert pointer.read_text() == json.dumps(data, indent=2, sort_keys=True) + "\n"
+    custom = box.tmp / "defs" / "estimate.md"
+    box.run(run="r2", extra=["--definitions", str(custom)])
+    assert json.loads(pointer.read_text())["definitions"] == str(custom.resolve())
+
+
+def test_second_run_replaces_the_pointer_and_says_so(box):
+    first = box.run(run="run-one")
+    second = box.run(run="run-two")
+    assert first["replaced_pointer"] is None
+    assert second["replaced_pointer"] == "run-one"
+    pointer = json.loads(Path(second["pointer"]).read_text())
+    assert pointer["run_id"] == "run-two"
+    assert pointer["input"].endswith("estimate/run-two/input.md")
+    assert box.run(run="run-two")["replaced_pointer"] == "run-two"
+
+
+def test_unreadable_pointer_is_replaced_and_reported_unknown(box):
+    pointer = box.root / ".dev" / "estimate-active-run.json"
+    pointer.parent.mkdir()
+    pointer.write_text("{ broken")
+    assert box.run()["replaced_pointer"] == "unknown"
+    assert json.loads(pointer.read_text())["run_id"] == RUN
+
+
+def test_another_runs_files_are_never_touched(box):
+    other = box.claim / "estimate" / "other-run"
+    other.mkdir(parents=True)
+    kept = {
+        "input.md": b"old input\n",
+        "output.md": b"old output\n",
+        "result.json": b"{}\n",
+    }
+    for name, data in kept.items():
+        (other / name).write_bytes(data)
+    box.run()
+    assert {p.name for p in (box.claim / "estimate").iterdir()} == {"other-run", RUN}
+    for name, data in kept.items():
+        assert (other / name).read_bytes() == data
+    assert sorted(p.name for p in (box.claim / "estimate" / RUN).iterdir()) == [
+        "input.md"
+    ]
+
+
+def test_the_filter_writes_no_table_path_and_no_other_file(box):
+    box.run()
+    written = sorted(
+        p.relative_to(box.tmp).as_posix()
+        for p in box.tmp.rglob("*")
+        if p.is_file() and p.name not in ("issue.json", "scout.md", "registry.json")
+    )
+    assert written == [
+        f"claim/estimate/{RUN}/input.md",
+        "repo/.dev/estimate-active-run.json",
+    ]
+    for name in written:
+        assert "estimate-table" not in (box.tmp / name).read_text()
+
+
+def test_only_the_named_files_are_read(box, monkeypatch):
+    reads = []
+    real = Path.read_text
+
+    def spy(self, *args, **kwargs):
+        reads.append(self.resolve())
+        return real(self, *args, **kwargs)
+
+    box.run(run="before")  # leaves a pointer behind
+    monkeypatch.setattr(Path, "read_text", spy)
+    box.run(run="after")
+    assert sorted(set(reads)) == sorted(
+        {
+            box.issue_file.resolve(),
+            box.scout_file.resolve(),
+            box.registry.resolve(),
+            (box.root / ".dev/estimate-active-run.json").resolve(),
+        }
+    )
+
+
+def test_gitignore_lists_the_pointer_file():
+    lines = (_REPO_ROOT / ".gitignore").read_text().splitlines()
+    assert ".dev/estimate-active-run.json" in lines
+
+
+# --- the invariance fixture of FR-39 -----------------------------------------------
+
+
+def _same_bytes(box, base, changed, scout_base=None, scout_changed=None):
+    box.run(base, scout_base, run="base")
+    box.run(changed, scout_changed, run="changed")
+    assert box.input_text("changed").encode() == box.input_text("base").encode()
+
+
+def test_invariance_scout_guess(box):
+    other = (
+        "- Complexity: simple: nothing is needed.\n"
+        "- Type: bug: a different guess GUESS-MARKER-0000."
+    )
+    _same_bytes(box, None, None, _scout(), _scout(other))
+    assert "GUESS-MARKER" not in box.input_text("changed")
+
+
+def test_invariance_complexity_field(box):
+    body = BODY_TEXT.replace(
+        "- Complexity: complex, because two subsystems change",
+        "- Complexity: simple, one folder and one test file",
+    )
+    changed = _issue(body, complexity="simple", labels=[{"name": "size:XL"}])
+    base = _issue(complexity="complex", labels=[{"name": "size:S"}])
+    _same_bytes(box, base, changed)
+
+
+def test_invariance_body_effort_lines(box):
+    body = BODY_TEXT.replace(
+        "- Effort Estimate (hours): 12", "- Effort Estimate (hours): 40.5"
+    )
+    assert body != BODY_TEXT
+    _same_bytes(box, None, _issue(body))
+
+
+def test_invariance_earlier_marked_comments(box):
+    earlier = "## Claimed by @someone\n\n- **Effort estimate:** 9 hours\n" + (
+        "<!-- sc:issue:claim -->"
+    )
+    old_accuracy = "Old check, Complexity: simple\n<!-- sc:issue:accuracy-check -->"
+    changed = _issue(extra_comments=[earlier, old_accuracy])
+    changed["comments"][-1]["body"] = CLAIM_COMMENT.replace("36 hours", "2 hours")
+    result_base = box.run(None, run="base")
+    _same_bytes(box, None, changed)
+    assert result_base["dropped_comments"] == 2
+
+
+def test_invariance_original_hours(box):
+    review = REVIEW_TEXT.replace("Complex / L", "Simple / XS") + (
+        "\n- **Effort estimate:** 36 hours\n"
+    )
+    other = REVIEW_TEXT.replace("Complex / L", "Simple / XS") + (
+        "\n- **Effort estimate:** 2 hours\n"
+    )
+    _same_bytes(box, _issue(review=review), _issue(review=other))
+
+
+def test_invariance_issue_fields_other_than_text_are_not_read(box):
+    noisy = _issue(
+        state="CLOSED",
+        labels=[{"name": "complexity:high"}, {"name": "size:XL"}],
+        assignees=[{"login": "Effort-8-hours"}],
+        author={"login": "complex-L"},
+        createdAt="2026-01-01T00:00:00Z",
+        url="https://github.com/IronbellyOrg/IronClaude/issues/721",
+        number=721,
+    )
+    _same_bytes(box, None, noisy)
+
+
+# --- precision ---------------------------------------------------------------------
+
+
+def test_precision_report_on_the_fixture_set(box, capsys):
+    box.run()
+    text = box.input_text()
+    actual = _body_lines(text) + _comment_lines(text)
+    expected = list(BODY_PAIRS)
+    expected += [p for p in REVIEW_PAIRS]
+    expected += [("K", FINDINGS_COMMENT)]
+    assert len(actual) == len(expected), "every fixture line keeps its position"
+    keep_total = keep_survived = mask_total = mask_masked = 0
+    lost, leaked = [], []
+    for (tag, line), shown in zip(expected, actual):
+        if tag == "K":
+            keep_total += 1
+            if shown == line.rstrip():
+                keep_survived += 1
+            else:
+                lost.append(line)
+        else:
+            mask_total += 1
+            if shown == MASK:
+                mask_masked += 1
+            else:
+                leaked.append(line)
+    # the pinned lines count too: every MASKED_LINES line must be masked and
+    # every KEPT_LINES line must survive
+    for line in MASKED_LINES:
+        mask_total += 1
+        if ef.filter_text(line)[0] == [MASK]:
+            mask_masked += 1
+        else:
+            leaked.append(line)
+    for line in KEPT_LINES:
+        keep_total += 1
+        if ef.filter_text(line)[0] == [line]:
+            keep_survived += 1
+        else:
+            lost.append(line)
+    with capsys.disabled():
+        print(
+            "\nESTIMATE FILTER PRECISION (fixture set: issue 721 body, its review "
+            "comment, findings comment, MASKED_LINES and KEPT_LINES)\n"
+            f"  lines that should survive: {keep_total}; survived: {keep_survived}"
+            f" (precision {100 * keep_survived / keep_total:.1f}%)\n"
+            f"  lines that should be masked: {mask_total}; masked: {mask_masked}"
+            f" (recall {100 * mask_masked / mask_total:.1f}%)\n"
+            f"  masked-pattern fixture lines that survived: {len(leaked)}\n"
+            f"  requirement lines lost: {len(lost)}"
+        )
+    assert leaked == [], "a masked-pattern fixture line survived"
+    assert lost == [], "a requirement line was lost"
+    assert keep_total > 40 and mask_total >= 6
+
+
+# --- failures and bad invocations --------------------------------------------------
+
+
+def test_missing_scout_file_is_a_failed_result_without_input(box):
+    box.issue_file.write_text(json.dumps(_issue()))
+    box.capsys.readouterr()
+    code = ef.main(
+        [
+            "--issue",
+            str(box.issue_file),
+            "--scout",
+            str(box.tmp / "absent.md"),
+            "--run",
+            RUN,
+            "--claim-folder",
+            str(box.claim),
+            "--root",
+            str(box.root),
+        ]  # fmt: skip
+    )
+    result = json.loads(box.capsys.readouterr().out)
+    assert code == 0
+    assert result["status"] == "failed"
+    assert "scout" in result["cause"]
+    assert not (box.claim / "estimate").exists()
+    assert not (box.root / ".dev").exists()
+
+
+@pytest.mark.parametrize(
+    ("content", "word"),
+    [("{ not json", "not valid JSON"), ("[1, 2]", "not an object"), ("", "JSON")],
+)
+def test_bad_issue_json_is_a_failed_result(box, content, word):
+    box.issue_file.write_text(content)
+    box.scout_file.write_text(_scout())
+    box.capsys.readouterr()
+    code = ef.main(
+        [
+            "--issue",
+            str(box.issue_file),
+            "--scout",
+            str(box.scout_file),
+            "--run",
+            RUN,
+            "--claim-folder",
+            str(box.claim),
+            "--root",
+            str(box.root),
+        ]  # fmt: skip
+    )
+    result = json.loads(box.capsys.readouterr().out)
+    assert code == 0 and result["status"] == "failed" and word in result["cause"]
+    assert not (box.claim / "estimate").exists()
+
+
+def test_wrongly_typed_issue_fields_and_missing_root_are_failed_results(box):
+    assert box.run({"title": 5, "body": "x"})["status"] == "failed"
+    assert box.run({"title": "t", "body": "x", "comments": "no"})["status"] == "failed"
+    gone = box.tmp / "no-such-root"
+    result = box.run(extra=["--root", str(gone)])
+    assert result["status"] == "failed" and "root" in result["cause"]
+    assert not (box.claim / "estimate").exists()
+
+
+def test_empty_body_null_comments_and_a_missing_title_are_data_not_errors(box):
+    result = box.run({"body": None, "comments": None}, scout="# Scout report\n")
+    assert result["status"] == "ok"
+    text = box.input_text()
+    assert text.startswith("# (no title)\n\n## Issue body\n\n(none)\n\n## Comments")
+    assert result["kept_lines"] == 0 and result["masked_lines"] == 0
+
+
+def _cli(*args):
+    command = [sys.executable]
+    if shutil.which("uv"):
+        command = ["uv", "run", "--no-project", "python"]
+    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
+    return subprocess.run(
+        [*command, str(_SCRIPT), *args],
+        capture_output=True,
+        text=True,
+        env=env,
+        cwd=str(_REPO_ROOT),
+    )
+
+
+def test_bad_invocation_exits_two(tmp_path):
+    for args in (
+        [],
+        ["--issue", "a.json"],
+        ["--bogus"],
+        [
+            "--issue",
+            "a",
+            "--scout",
+            "b",
+            "--run",
+            "../escape",
+            "--claim-folder",
+            str(tmp_path),
+            "--root",
+            str(tmp_path),
+        ],  # fmt: skip
+        [
+            "--issue",
+            "a",
+            "--scout",
+            "b",
+            "--run",
+            "has space",
+            "--claim-folder",
+            str(tmp_path),
+            "--root",
+            str(tmp_path),
+        ],  # fmt: skip
+    ):
+        done = _cli(*args)
+        assert done.returncode == 2, (args, done.stderr)
+        assert done.stdout == ""
+        assert done.stderr.strip()
+    assert not (tmp_path / "estimate").exists()
+
+
+def test_subprocess_run_writes_input_and_prints_one_json_line(tmp_path):
+    root = tmp_path / "repo"
+    root.mkdir()
+    (tmp_path / "issue.json").write_text(json.dumps(_issue()))
+    (tmp_path / "scout.md").write_text(_scout())
+    done = _cli(
+        "--issue", str(tmp_path / "issue.json"),
+        "--scout", str(tmp_path / "scout.md"),
+        "--run", RUN,
+        "--claim-folder", str(tmp_path / "claim"),
+        "--root", str(root),
+    )  # fmt: skip
+    assert done.returncode == 0, done.stderr
+    result = json.loads(done.stdout)
+    assert result["status"] == "ok"
+    assert Path(result["input"]).is_file()
+    assert Path(result["pointer"]).is_file()
+    missing = _cli(
+        "--issue", str(tmp_path / "none.json"),
+        "--scout", str(tmp_path / "scout.md"),
+        "--run", RUN,
+        "--claim-folder", str(tmp_path / "claim2"),
+        "--root", str(root),
+    )  # fmt: skip
+    assert missing.returncode == 0
+    assert json.loads(missing.stdout)["status"] == "failed"
+
+
+# --- static checks -----------------------------------------------------------------
+
+
+def test_script_has_no_write_verbs_and_no_source_tree_path():
+    text = _SCRIPT.read_text(encoding="utf-8")
+    assert _WRITE_VERBS.findall(text) == []
+    assert "src/superclaude" not in text
+    assert "estimate-table" not in text
+    for forbidden in ("import subprocess", "import socket", "import urllib"):
+        assert forbidden not in text
+    assert text.startswith("#!/usr/bin/env python3\n")
+    assert "from __future__ import annotations" in text
+
+
+def test_script_is_named_in_the_skill_files_table():
+    skill = (_SKILL / "SKILL.md").read_text(encoding="utf-8")
+    assert "| `scripts/estimate_filter.py` |" in skill
+
+
+def test_docstring_names_the_interface_and_the_one_active_run_rule():
+    doc = ef.__doc__
+    assert (
+        "estimate_filter.py --issue <issue.json> --scout <scout.md> --run <run-id>"
+        in doc
+    )
+    assert "--claim-folder <D> --root <repo root> [--registry <registry json>]" in doc
+    assert "[--definitions <refs/estimate.md path>]" in doc
+    assert "ONE active estimate run per" in doc

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t12-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.
Judgement points given to the reviewer by the coordinator: the task text says the filter masks "any line that names complexity, effort, size, hours or a T-shirt size" and also says the body of issue 721 must keep its requirement lines; the implementer resolved the tension by masking lines that STATE a value (a labelled field, a number of hours, a T-shirt size, a rating) and keeping lines that only mention the words (the closed pattern list MASK_PATTERNS, pinned by fixtures). Decide whether that satisfies the task text and its acceptance criteria. The test file embeds real text of issue 721 of the fork (trimmed) as a fixture.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py
index b67c0f6a7..6004be8a9 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py
@@ -44,7 +44,12 @@ Rules (the pattern list is ``MASK_PATTERNS``):
       ``Effort Estimate (hours)`` and ``Complexity`` lines are always masked.
     * The list is closed and pinned by fixtures. It masks a line that STATES a
       value: a labelled field (``Complexity:``, ``Effort estimate (hours):``,
-      ``Size:``), a number of hours, a T-shirt size, a story point figure, a
+      ``Size:``) also when the label is wrapped in backticks or quotes
+      (```Complexity`: complex``, ``"estimated": "complex"``), a key-style line
+      whose snake_case key names complexity, effort or estimate and has a value
+      (``effort_estimate_hours: 12``), a number of hours, also with a qualifier
+      (``36 man-hours``, ``36 person hours``, ``36 working hours``,
+      ``12 staff hours``), a T-shirt size, a story point figure, a
       rating verb with a complexity word (``rated "complex"``), the create
       template name that carries the depth (``issue-feature-simple``). A line
       that only talks about the topic ("the hours figure is written with no
@@ -110,8 +115,12 @@ DEFAULT_IGNORE = (".dev/", ".claude/")
 POINTER_NAME = ".dev/estimate-active-run.json"
 RUN_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
 
-# A line starts with list, quote, table, heading, bold or numbering marks.
-_LEAD = r"^[\s>|*_#+\-\d.)(]*"
+# A line starts with list, quote, table, heading, bold or numbering marks, or a
+# label wrapped in backticks or quotes (`Complexity`: x, "complexity": "x").
+_QUOTES = r"`'\"“”‘’"
+_LEAD = r"^[\s>|*_#+\-\d.)(" + _QUOTES + r"]*"
+# "36 man-hours", "36 person hours", "36 working hours", "12 staff hours"
+_HOURS_QUALIFIER = r"(?:(?:man|person|working|staff)[ -])?"
 _FIELD = (
     r"(?:complexity|effort|estimates?|estimated|size|sizing|story[ -]points?"
     r"|t-?shirt(?:[ -]size)?|hours?)\b"
@@ -137,7 +146,19 @@ MASK_PATTERNS = (
         + _FIELD
         + r"(?:\s*(?:(?:/|&|,|and|or)\s*)?"
         + _FIELD
-        + r"|\s*\([^)\n]{0,24}\))*[*_\s]*[:|=]",
+        + r"|\s*\([^)\n]{0,24}\))*[*_\s"
+        + _QUOTES
+        + r"]*[:|=]",
+        re.IGNORECASE,
+    ),
+    # 2b. a key-style line whose snake_case key names complexity, effort or
+    # estimate and has a value: "effort_estimate_hours: 12"
+    re.compile(
+        _LEAD
+        + r"(?:[a-z0-9]+_)*(?:complexity|effort|estimates?|estimated)"
+        + r"(?:_[a-z0-9]+)*["
+        + _QUOTES
+        + r"]*\s*[:=]\s*\S",
         re.IGNORECASE,
     ),
     # 3. a heading that names effort, estimate, complexity, size or hours
@@ -146,8 +167,12 @@ MASK_PATTERNS = (
         r"|hours?|story points?|t-?shirt)\b",
         re.IGNORECASE,
     ),
-    # 4. a number of hours: "8 hours", "2.5h", "4-8 hrs", "a 12-hour task"
-    re.compile(r"\b\d+(?:[.,]\d+)?\s*(?:hours?|hrs?|h)\b", re.IGNORECASE),
+    # 4. a number of hours: "8 hours", "2.5h", "4-8 hrs", "a 12-hour task",
+    # "36 man-hours", "36 person hours"
+    re.compile(
+        r"\b\d+(?:[.,]\d+)?\s*" + _HOURS_QUALIFIER + r"(?:hours?|hrs?|h)\b",
+        re.IGNORECASE,
+    ),
     re.compile(
         r"\b\d+(?:[.,]\d+)?-hours?\b(?!\s*/|\s+" + _LAUNCH_RULE_NOUN + r"\b)",
         re.IGNORECASE,
@@ -161,9 +186,7 @@ MASK_PATTERNS = (
     ),
     # 6. a T-shirt size: the word, "Complex / L", "size M", a bare XL
     re.compile(r"\bt-?shirt\b", re.IGNORECASE),
-    re.compile(
-        r"\b" + _COMPLEXITY_WORD + r"\s*/\s*" + _TSHIRT + r"\b", re.IGNORECASE
-    ),
+    re.compile(r"\b" + _COMPLEXITY_WORD + r"\s*/\s*" + _TSHIRT + r"\b", re.IGNORECASE),
     re.compile(
         r"\bsize[ds]?\s*(?:[:=/-]|is|of|as)?\s*" + _TSHIRT + r"\b", re.IGNORECASE
     ),
@@ -186,7 +209,8 @@ MASK_PATTERNS = (
     ),
     # 10. "this is a complex feature"
     re.compile(
-        r"\b(?:is|as|be|was)\s+(?:an?\s+)?" + _COMPLEXITY_WORD
+        r"\b(?:is|as|be|was)\s+(?:an?\s+)?"
+        + _COMPLEXITY_WORD
         + r"\s+(?:issue|feature|bug|task|change|claim)\b",
         re.IGNORECASE,
     ),
diff --git a/tests/skills/test_issue_estimate_filter.py b/tests/skills/test_issue_estimate_filter.py
index 1104347d2..2d84cbabf 100644
--- a/tests/skills/test_issue_estimate_filter.py
+++ b/tests/skills/test_issue_estimate_filter.py
@@ -240,9 +240,7 @@ def _scout(guesses=GUESSES):
     return SCOUT_TEMPLATE.replace("{GUESSES}", guesses)
 
 
-def _issue(
-    body=BODY_TEXT, extra_comments=(), review=REVIEW_TEXT, title=None, **fields
-):
+def _issue(body=BODY_TEXT, extra_comments=(), review=REVIEW_TEXT, title=None, **fields):
     issue = {
         "title": title
         or "[FEATURE] Refactor the claim pipeline to accurately estimate time"
@@ -379,7 +377,11 @@ def test_complexity_size_line_from_the_721_review_comment_masked(box):
     assert "Complexity / size" not in text
     lines = _comment_lines(text)
     at = lines.index("- **State:** still-relevant")
-    assert lines[at : at + 3] == ["- **State:** still-relevant", MASK, "- **Priority:** P2"]
+    assert lines[at : at + 3] == [
+        "- **State:** still-relevant",
+        MASK,
+        "- **Priority:** P2",
+    ]
 
 
 def test_body_effort_estimate_and_complexity_lines_always_masked(box):
@@ -439,6 +441,16 @@ MASKED_LINES = [
     "<!-- sc:issue:create template=issue-feature-complex -->",
     "<!-- sc:issue:create template=issue-bug-simple -->",
     "Over the 16 hours limit",
+    "`Complexity`: complex",
+    "`Effort Estimate (hours)`: 5",
+    '"complexity": "complex",',
+    '"estimated": "complex"',
+    "effort_estimate_hours: 12",
+    "36 man-hours",
+    "36 person hours",
+    "36 working hours",
+    "36 person-hours",
+    "12 staff hours",
 ]
 KEPT_LINES = [
     "The hours figure is written with no per-piece breakdown.",
@@ -460,6 +472,10 @@ KEPT_LINES = [
     "The L2 cache holds hours of data.",
     "Run the tests 3 times.",
     "<!-- sc:issue:create template=issue-feature -->",
+    "the hours figure is written with no per-piece breakdown",
+    "Explain what the `complexity` field means in the rubric.",
+    "The `effort_estimate` key is read by the launch rule only.",
+    "Working hours of the reviewer are not recorded.",
 ]
 
 
@@ -790,10 +806,24 @@ def test_precision_report_on_the_fixture_set(box, capsys):
                 mask_masked += 1
             else:
                 leaked.append(line)
+    # the pinned lines count too: every MASKED_LINES line must be masked and
+    # every KEPT_LINES line must survive
+    for line in MASKED_LINES:
+        mask_total += 1
+        if ef.filter_text(line)[0] == [MASK]:
+            mask_masked += 1
+        else:
+            leaked.append(line)
+    for line in KEPT_LINES:
+        keep_total += 1
+        if ef.filter_text(line)[0] == [line]:
+            keep_survived += 1
+        else:
+            lost.append(line)
     with capsys.disabled():
         print(
             "\nESTIMATE FILTER PRECISION (fixture set: issue 721 body, its review "
-            "comment and findings comment)\n"
+            "comment, findings comment, MASKED_LINES and KEPT_LINES)\n"
             f"  lines that should survive: {keep_total}; survived: {keep_survived}"
             f" (precision {100 * keep_survived / keep_total:.1f}%)\n"
             f"  lines that should be masked: {mask_total}; masked: {mask_masked}"
@@ -814,11 +844,16 @@ def test_missing_scout_file_is_a_failed_result_without_input(box):
     box.capsys.readouterr()
     code = ef.main(
         [
-            "--issue", str(box.issue_file),
-            "--scout", str(box.tmp / "absent.md"),
-            "--run", RUN,
-            "--claim-folder", str(box.claim),
-            "--root", str(box.root),
+            "--issue",
+            str(box.issue_file),
+            "--scout",
+            str(box.tmp / "absent.md"),
+            "--run",
+            RUN,
+            "--claim-folder",
+            str(box.claim),
+            "--root",
+            str(box.root),
         ]  # fmt: skip
     )
     result = json.loads(box.capsys.readouterr().out)
@@ -839,11 +874,16 @@ def test_bad_issue_json_is_a_failed_result(box, content, word):
     box.capsys.readouterr()
     code = ef.main(
         [
-            "--issue", str(box.issue_file),
-            "--scout", str(box.scout_file),
-            "--run", RUN,
-            "--claim-folder", str(box.claim),
-            "--root", str(box.root),
+            "--issue",
+            str(box.issue_file),
+            "--scout",
+            str(box.scout_file),
+            "--run",
+            RUN,
+            "--claim-folder",
+            str(box.claim),
+            "--root",
+            str(box.root),
         ]  # fmt: skip
     )
     result = json.loads(box.capsys.readouterr().out)
@@ -888,12 +928,28 @@ def test_bad_invocation_exits_two(tmp_path):
         ["--issue", "a.json"],
         ["--bogus"],
         [
-            "--issue", "a", "--scout", "b", "--run", "../escape",
-            "--claim-folder", str(tmp_path), "--root", str(tmp_path),
+            "--issue",
+            "a",
+            "--scout",
+            "b",
+            "--run",
+            "../escape",
+            "--claim-folder",
+            str(tmp_path),
+            "--root",
+            str(tmp_path),
         ],  # fmt: skip
         [
-            "--issue", "a", "--scout", "b", "--run", "has space",
-            "--claim-folder", str(tmp_path), "--root", str(tmp_path),
+            "--issue",
+            "a",
+            "--scout",
+            "b",
+            "--run",
+            "has space",
+            "--claim-folder",
+            str(tmp_path),
+            "--root",
+            str(tmp_path),
         ],  # fmt: skip
     ):
         done = _cli(*args)

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py:114 anchor="always mask the body's `Effort Estimate (hours)` and `Complexity` lines; mask, line by line, any line that names ... hours" chk=amiss:n,false:n,harm:n,constraint:y family=mask-gaps fix=let _LEAD skip backticks and quotes and let the hours pattern take a qualifier word (man-, person-, working-) first=start origin=new: the label wrapped in backticks, quoted keys and qualified hours forms were not masked in the reviewer's probes.

Saved-probe re-check hit locations (may be empty): 34:Rules (the pattern list is ``MASK_PATTERNS``):
40:      a line that matches one pattern of ``MASK_PATTERNS`` is replaced whole by
121:_LEAD = r"^[\s>|*_#+\-\d.)(" + _QUOTES + r"]*"
123:_HOURS_QUALIFIER = r"(?:(?:man|person|working|staff)[ -])?"
129:_COMPLEXITY_WORD = r"(?:simple|medium|complex)"
138:MASK_PATTERNS = (
140:    re.compile(_LEAD + r"effort\s+estimate\s*\(hours\)", re.IGNORECASE),
142:    re.compile(_LEAD + r"complexity\b", re.IGNORECASE),
145:        _LEAD
157:        _LEAD
173:        r"\b\d+(?:[.,]\d+)?\s*" + _HOURS_QUALIFIER + r"(?:hours?|hrs?|h)\b",
189:    re.compile(r"\b" + _COMPLEXITY_WORD + r"\s*/\s*" + _TSHIRT + r"\b", re.IGNORECASE),
200:        r"[^\n]{0,40}?\b" + _COMPLEXITY_WORD + r"\b",
213:        + _COMPLEXITY_WORD
232:    """True when one pattern of ``MASK_PATTERNS`` matches the line."""
233:    return any(pattern.search(line) for pattern in MASK_PATTERNS)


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
