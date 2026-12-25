7a97793eab826af194649132ebbe19836eeba271
Review one task for spec compliance.

Task brief: 
## Task 1: Add the declared-check functions to the core, with tests

Covers: REQ-1247001, REQ-1247002, REQ-1247003, REQ-1247004, REQ-1247005

Add four pure functions to `src/superclaude/pr_submit/fsm.py`, directly after `run_validation_gates` (which ends at line 564). They import only the standard library (`fnmatch`). Do not edit `run_validation_gates`, `VALIDATION_GATES`, `MANDATORY_GATES` or `is_cross_cutting`.

- `validation_mode(declaration_present: bool, python_marker_present: bool) -> str` returns `"declared"` when the declaration exists (whatever the marker says), else `"python_default"` when the Python marker exists, else `"none"`.
- `parse_declared_checks(text: str) -> list[tuple[str, str]]` returns the `(glob, command)` pairs of the declaration in file order. It skips blank lines and lines whose first non-space character is `#`, splits each other line on the first ` => `, strips both sides, and raises `ValueError` naming the line number for a line without ` => ` or with an empty glob or an empty command. An empty or comment-only text returns `[]`.
- `select_declared_checks(rules: list[tuple[str, str]], changed_files: list[str]) -> list[str]` returns, in rule order and without duplicates, each command whose glob matches at least one changed path under `fnmatch.fnmatchcase`.
- `declared_validation_status(selected: list[str], results: dict[str, bool]) -> str` returns `"failed"` when any selected command is missing from `results` or its result is not `True`, and `"validated"` otherwise. An empty `selected` returns `"validated"`: that is the "no command applies" outcome, which the caller records (Task 2). Its docstring says that this string alone never means tests ran. The caller puts the VG-5 command in `selected` whenever VG-5 applies (F3).

Add tests to `tests/pr_submit/test_validation_gate.py`, importing the new names from `superclaude.pr_submit.fsm` beside the existing imports at lines 15-20. Use one made-up declaration text in the test file that mirrors the reported examples (a rule for `.github/contract-tests/*`, a rule for `*.sh`, a rule for `*.md`, and a rule naming a script called `test-85`), under a comment that says the examples are reported, not verified.

Acceptance criteria:
- [T1.AC1] A repository's checked-in list mapping changed paths to commands is parsed and the applicable commands are selected: a changed `scripts/install.sh` selects only the `*.sh` command; a changed `.github/contract-tests/test-01.sh` selects both the contract-test command and the `*.sh` command, each once, in file order.
- [T1.AC2] A changed path that no rule matches (for example `LICENSE`) selects `[]`, and `declared_validation_status([], {})` is `"validated"`; a test asserts the docstring states that this does not mean tests ran.
- [T1.AC3] An applicable command failure blocks: `declared_validation_status` is `"failed"` when a selected command's result is `False`, and also when a selected command has no result at all (missing evidence).
- [T1.AC4] A malformed line (no ` => `, empty glob, empty command) raises `ValueError` that names the line number.
- [T1.AC5] `validation_mode(True, True)` and `validation_mode(True, False)` are `"declared"`, `validation_mode(False, True)` is `"python_default"`, `validation_mode(False, False)` is `"none"`.
- [T1.AC6] The existing Python default is unchanged: every test already in `tests/pr_submit/test_validation_gate.py` (the tests named `test_t501` to `test_t522` and `test_ordered_gate_aggregation`) passes without edits, including the separate lint and format gates and the cross-cutting full-suite escalation.
- [T1.AC7] `uv run pytest tests/pr_submit/test_validation_gate.py tests/pr_submit/test_static_grep.py tests/pr_submit/test_conflicts_core.py -q` passes (the second file proves the core still has no shell tokens; the third that `conflicts.py` and its import pin are untouched).

Global constraints: 
## Constraints

- OPEN DECISION A (proposed here, sent to the coordinator as a question before any build; the tasks below assume the proposal): the declaration is the file `.github/pr-submit-checks.conf`. Each rule is one line `<path glob> => <command>`. Blank lines and lines starting with `#` are ignored. A glob is matched against each changed repo-relative path with Python `fnmatch.fnmatchcase`, so `*` also crosses `/` and `*.sh` matches at any depth. A repository with no declaration is treated as a Python repository, and keeps today's gate list, when the base branch holds a root `pyproject.toml` or any `.py` file (F2). A repository with no declaration and neither of these has no applicable command; one with only a stray `.py` helper keeps the gate list until it declares checks (F2).
- OPEN DECISION B (proposed here, sent to the coordinator as a question before any build; the tasks below assume the proposal): the declaration and the Python marker (F2) are read from the pull request's base branch (`git show origin/<base>:<path>`, the same way `SKILL.md` already reads `.github/branch-roles.conf`), never from the checkout, after a fetch of that ref in the same cycle; a failed fetch fails validation and nothing is pushed (F1). A pull request therefore cannot change or weaken its own checks; a new or edited declaration takes effect only after it is merged into the base branch. The commands still run against the checkout's files.
- Plan decision (smaller of the two options in the analysis file, finding 4): the outcome "no command applies" (no rule matches and VG-5 does not apply, F3) keeps the status string `validated`, because both push conditions (`src/superclaude/pr_submit/fsm.py:239`, `src/superclaude/pr_submit/conflicts.py:1178`) accept only that string; the `validation_completed` run-log event and the end report carry `no_applicable_command: true` and the fixed sentence "No check command applies to the changed paths; no tests ran." No report text may say tests passed for such a cycle.
- Plan decision (F7): a declaration with no rule counts as no declaration, so the Python marker decides. A declaration with at least one rule replaces the Python gate list (VG-1 to VG-4) for every path, so a path no rule matches gets no command (VG-5 aside), also in a Python repository.
- `src/superclaude/pr_submit/conflicts.py` is not changed: `tests/pr_submit/test_conflicts_core.py:2526` allows it to import only `run_validation_gates` from `fsm`. In declared mode the conflict ref calls the new `fsm` function directly; the Python path keeps `conflict_validation_status`.
- The Python default path stays byte-for-byte in behaviour: `run_validation_gates`, `VALIDATION_GATES`, `MANDATORY_GATES`, `is_cross_cutting` and `conflict_validation_status` are not edited, and every existing test in `tests/pr_submit/` keeps passing unchanged.
- The core stays free of shell execution: new `fsm.py` functions take text, lists and results, and run nothing. No line added to `fsm.py` or to `refs/state-machine.md` may contain the standalone words `gh` or `git` (`tests/pr_submit/test_static_grep.py:136`).
- The PR-target check (VG-6), the Wave 0 plan gate, the Wave 0 evidence range check, the Wave 6 guards and the Wave 8 CI wait are not weakened or made conditional on the validation mode.
- Edit only under `src/superclaude/`, `tests/` and `docs/`; never edit or stage a `.claude/` mirror. Run `make sync-dev` after skill or command edits.
- The facts about IronbellyOrg/Coder are reported and unverified: every example taken from them is labelled "reported, not verified" and is tested only on made-up fixture paths. That repository is not read or changed.
- Not in scope: a cross-cutting escalation rule for declared mode (a repository can declare a `*` rule), per-repository overrides of VG-5 or VG-6, and any change to `--frozen-head` or monitor levels.

Start sha: 7a97793eab826af194649132ebbe19836eeba271
Diff against the start snapshot: 
diff --git a/src/superclaude/pr_submit/fsm.py b/src/superclaude/pr_submit/fsm.py
index 01ab657bb..7d4216c85 100644
--- a/src/superclaude/pr_submit/fsm.py
+++ b/src/superclaude/pr_submit/fsm.py
@@ -19,6 +19,7 @@ and Phase 7 (the L3 push triad ``S4_PUSHING`` / ``S6_REPLYING`` / ``RESOLVING``)
 from __future__ import annotations
 
 import argparse
+import fnmatch
 import json
 import posixpath
 import re
@@ -564,6 +565,71 @@ def run_validation_gates(results: dict[str, bool]) -> str:
     return "validated"
 
 
+def validation_mode(declaration_present: bool, python_marker_present: bool) -> str:
+    """Choose how a cycle is validated: ``"declared"``, ``"python_default"`` or ``"none"``.
+
+    A repository's own check list wins whatever the Python marker says; without one,
+    a Python repository keeps the §10 gate list; with neither, no gate list applies.
+    The SKILL's VAL validator decides both inputs (it reads the base branch).
+    """
+    if declaration_present:
+        return "declared"
+    if python_marker_present:
+        return "python_default"
+    return "none"
+
+
+def parse_declared_checks(text: str) -> list[tuple[str, str]]:
+    """Parse a check list into ``(glob, command)`` pairs, in file order.
+
+    One rule per line, ``<path glob> => <command>``. Blank lines and lines whose first
+    non-space character is ``#`` are skipped. A line without `` => ``, or with an empty
+    glob or command, raises ``ValueError`` naming its line number.
+    """
+    rules: list[tuple[str, str]] = []
+    for lineno, raw in enumerate(text.splitlines(), 1):
+        line = raw.strip()
+        if not line or line.startswith("#"):
+            continue
+        glob, sep, command = raw.partition(" => ")
+        glob, command = glob.strip(), command.strip()
+        if not sep or not glob or not command:
+            raise ValueError(
+                f"line {lineno}: expected '<path glob> => <command>', got {raw!r}"
+            )
+        rules.append((glob, command))
+    return rules
+
+
+def select_declared_checks(
+    rules: list[tuple[str, str]], changed_files: list[str]
+) -> list[str]:
+    """Return, in rule order and without duplicates, each command whose glob matches
+    at least one changed path (``fnmatch.fnmatchcase``, so ``*`` also crosses ``/``)."""
+    selected: list[str] = []
+    for glob, command in rules:
+        if command not in selected and any(
+            fnmatch.fnmatchcase(path, glob) for path in changed_files
+        ):
+            selected.append(command)
+    return selected
+
+
+def declared_validation_status(selected: list[str], results: dict[str, bool]) -> str:
+    """Compute ``validation_status`` for the commands a cycle selected.
+
+    ``"failed"`` when any selected command has no result or a result that is not
+    ``True``; ``"validated"`` otherwise. An empty ``selected`` returns ``"validated"``:
+    that is the "no command applies" outcome, which the caller records. This string
+    alone never means tests ran. The caller puts the VG-5 command in ``selected``
+    whenever VG-5 applies, so the component-sync check is judged in every mode.
+    """
+    for command in selected:
+        if results.get(command) is not True:
+            return "failed"
+    return "validated"
+
+
 def pr_target_ok(pr_url: str, target_repo: str) -> bool:
     """Whether ``pr_url`` targets ``target_repo`` — the VG-6 / FM-11 misroute check.
 
diff --git a/tests/pr_submit/test_validation_gate.py b/tests/pr_submit/test_validation_gate.py
index e5ce36933..85a2bbe00 100644
--- a/tests/pr_submit/test_validation_gate.py
+++ b/tests/pr_submit/test_validation_gate.py
@@ -14,9 +14,13 @@ import pytest
 
 from superclaude.pr_submit.fsm import (
     RunConfig,
+    declared_validation_status,
     is_cross_cutting,
+    parse_declared_checks,
     run_skill,
     run_validation_gates,
+    select_declared_checks,
+    validation_mode,
 )
 from superclaude.pr_submit.models import Finding, MonitorState
 
@@ -111,3 +115,86 @@ def test_t522_partial_green_never_validated():
 def test_ordered_gate_aggregation(results, expected):
     """The ordered §10 aggregation: every gate that ran must be green; mandatory trio required."""
     assert run_validation_gates(results) == expected
+
+
+# --------------------------------------------------------------------------- #
+# Repository-declared checks (issue 1247)
+# --------------------------------------------------------------------------- #
+
+# Made-up check list. The four rules mirror examples reported for another
+# repository; they are reported, not verified, and are tested only on made-up paths.
+CONTRACT = "bash .github/contract-tests/run-all.sh"
+SHELLCHECK = "shellcheck scripts/*.sh"
+MARKDOWNLINT = "markdownlint ."
+GUARD = "bash scripts/test-85"
+DECLARED = f"""\
+# checks for review fixes
+
+.github/contract-tests/* => {CONTRACT}
+*.sh => {SHELLCHECK}
+*.md => {MARKDOWNLINT}
+  scripts/guard/* =>   {GUARD}
+"""
+
+
+def test_declared_checks_parse_in_file_order():
+    assert parse_declared_checks(DECLARED) == [
+        (".github/contract-tests/*", CONTRACT),
+        ("*.sh", SHELLCHECK),
+        ("*.md", MARKDOWNLINT),
+        ("scripts/guard/*", GUARD),
+    ]
+    assert parse_declared_checks("") == []
+    assert parse_declared_checks("# only a comment\n\n") == []
+
+
+def test_declared_checks_select_applicable_commands():
+    rules = parse_declared_checks(DECLARED)
+    # `*` also crosses `/`, so `*.sh` matches at any depth.
+    assert select_declared_checks(rules, ["scripts/install.sh"]) == [SHELLCHECK]
+    # Two rules match one path: each command once, in file order.
+    assert select_declared_checks(rules, [".github/contract-tests/test-01.sh"]) == [
+        CONTRACT,
+        SHELLCHECK,
+    ]
+    assert select_declared_checks(rules, ["a.sh", "b/c.sh"]) == [SHELLCHECK]
+
+
+def test_declared_checks_no_command_applies_is_validated_not_tests_passed():
+    rules = parse_declared_checks(DECLARED)
+    assert select_declared_checks(rules, ["LICENSE"]) == []
+    assert declared_validation_status([], {}) == "validated"
+    # The status string alone must never be read as "tests ran".
+    assert "never means tests ran" in declared_validation_status.__doc__
+
+
+def test_declared_checks_failure_or_missing_result_blocks():
+    selected = [CONTRACT, SHELLCHECK]
+    assert declared_validation_status(selected, {CONTRACT: True, SHELLCHECK: True}) == (
+        "validated"
+    )
+    assert declared_validation_status(selected, {CONTRACT: True, SHELLCHECK: False}) == (
+        "failed"
+    )
+    # Missing evidence: a selected command with no result at all.
+    assert declared_validation_status(selected, {CONTRACT: True}) == "failed"
+
+
+@pytest.mark.parametrize(
+    "text,lineno",
+    [
+        ("*.sh shellcheck", 1),  # no ` => `
+        ("# ok\n => shellcheck", 2),  # empty glob
+        ("*.md => markdownlint .\n\n*.sh => ", 3),  # empty command
+    ],
+)
+def test_declared_checks_malformed_line_names_its_number(text, lineno):
+    with pytest.raises(ValueError, match=f"line {lineno}"):
+        parse_declared_checks(text)
+
+
+def test_validation_mode_choice():
+    assert validation_mode(True, True) == "declared"
+    assert validation_mode(True, False) == "declared"
+    assert validation_mode(False, True) == "python_default"
+    assert validation_mode(False, False) == "none"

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
