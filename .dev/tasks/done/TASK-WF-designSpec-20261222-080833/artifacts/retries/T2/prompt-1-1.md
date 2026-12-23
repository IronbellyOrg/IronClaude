fe8720df2c146336764e15c740bdd9974e531954
Review one task for spec compliance.

Task brief: ## Task 2: Add the complexity parse and the complexity subcommand

Covers: REQ-1454001, REQ-1454005

Source section: `./source.md` section 4.1 and 4.2 (Placement), and Revision 1 (row 11). File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; tests in `tests/skills/test_workflow_remediation.py`.

Add `_complexity(source_text) -> bool`: it takes the text, never a path. Count the lines matching `^- Complexity:\s*([A-Za-z]+)`; exactly one such line whose captured word, lower-cased, equals `simple` gives `True`; zero lines, two or more lines, or any other word gives `False` (`simple,` and `simple (rubric: ...)` both parse as `simple`). Add `_read_source_text(pkg) -> str`: it reads `<pkg>/source.md` only when it is a regular, non-symlink file, decodes it with `errors="replace"` (as `_cmd_route` reads reviews, lines 219-221) and returns `""` for a missing, non-regular or unreadable file; `main` catches only `RemediateError` and `OSError` (lines 2184-2192), so no decoding error may escape. Add `_cmd_complexity(a)` and a subcommand `complexity` in `main` beside `medium-ids` (lines 2153-2164), with the single argument `--package <dir>` (no `--root`, like `route`): validate the path with `_validate_package` (the call `route` makes at line 181), print `{"simple": true}` or `{"simple": false}` from `_complexity(_read_source_text(pkg))` and exit 0. It writes nothing. Copy `remediate.py` to its plugin twin.

`place` needs no change for the label: it never reads the private copy's `source.md` content (lines 1013-1017), reads the archived source (line 1022) and writes it plus the revision section (line 1047), so a placed package always inherits the archived label. Pin that fact with a test.

Add five tests with `complexity` in their names so that `-k complexity` selects them: `test_complexity_parse_accepts_rubric_suffix` (`- Complexity: simple (rubric: x)`, `- Complexity: Simple`, `- Complexity: simple,` give true), `test_complexity_parse_two_lines_is_not_simple` (two lines, no line, and `medium` give false), `test_complexity_reads_source_not_front_matter` (a plan front-matter key `complexity: simple` with a `source.md` labelled complex gives false), `test_complexity_cli_survives_non_utf8_source` (a `source.md` of junk bytes such as `b"\xff\xfe\x80"`: the CLI prints `{"simple": false}`, exits 0 and prints no traceback) and `test_place_keeps_complexity_label_from_archived_source` (archived source labelled complex, private copy's source labelled simple: the placed package parses as false). Call the CLI in the test process with `rm.main(["complexity", "--package", str(pkg)])` and `capsys`; add a helper `_set_label(pkg, "simple")` that rewrites `pkg/source.md`.

Acceptance criteria:
- `uv run pytest tests/skills/test_workflow_remediation.py -k complexity -v` passes with the five new tests, and each of them fails on the unchanged file (neither `_complexity` nor the subcommand exists).
- `uv run --no-project python src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py complexity --package <package dir>` prints `{"simple": ...}` and changes no file.
- The plugin twin of `remediate.py` is byte-equal to the source file.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:2045

AC ids (source order):
T2.AC1: `uv run pytest tests/skills/test_workflow_remediation.py -k complexity -v` passes with the five new tests, and each of them fails on the unchanged file (neither `_complexity` nor the subcommand exists).
T2.AC2: `uv run --no-project python src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py complexity --package <package dir>` prints `{"simple": ...}` and changes no file.
T2.AC3: The plugin twin of `remediate.py` is byte-equal to the source file.
T2.AC4: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:2045
Global constraints: ## Constraints
- Keep the owner's stop of 2026-12-14 exactly as it is: route row R0, `mark --review-fail` writing `review_verdict: FAIL`, the gate refusal and the `/sc:implement` refusal. The proposal to replace the stop with a handoff (Option 3B in `./source.md` section 5) is an open owner decision (D-1) that Task 7 records in `refs/remediation.md`; no task builds it. No task changes `route`, `_gate_package` or `gate` in `remediate.py`.
- Keep the blocking categories Decision, Missing and Safety, the cap of 3 fix cycles and `contract_version: "1.1"`. A `Blocking (Safety):` finding is never regraded or downgraded. No key is added to any `return-contract.yaml`.
- `./source.md` section "Revision 1" wins over the earlier sections of that file where they differ: it fixes the state where route row R1 decides alone (Task 6), the front-matter `slug:` line in `changed_sections` (Task 1), the final-review brief (Task 8) and the Safety lookup (Task 5).
- Edit product files only under `src/superclaude/`, `plugins/superclaude/` and `tests/`. Anything under `.claude/` is a generated mirror: never edit it by hand and never stage it. Evidence a task owns goes under `./artifacts/` of this package.
- Every task that edits a file of `src/superclaude/skills/sc-workflow-protocol/` (or `managed-workspace.md`, the shared review prompt) copies the changed file byte for byte to its twin under `plugins/superclaude/` in the same task, because byte-equality tests (`tests/skills/test_workflow_remediation.py` near lines 2974 and 3630, `tests/commands/test_workflow_command.py` near lines 84 and 93) fail on any difference. `src/superclaude/agents/reflect-reviewer.md` has no plugin twin and none is created.
- Files outside the issue's allowed paths (the workflow skill folder and the three test files `tests/skills/test_workflow_remediation.py`, `tests/skills/test_plan_gate.py`, `tests/agents/test_workflow_reviser_readonly.py`) are: the plugin twins, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, and everything in Phase 5 and Task 14. Decision D-3 of `./source.md` is given by the owner's approval of this plan: the approval request names D-3 and waits for the owner's own go. Without that go, stop before Task 1 and report: every skill-folder edit needs its plugin twin, and the twin tests fail without it.
- Word-for-word texts that tasks insert are in `./artifacts/required-texts.md`, sections T-R1 to T-R7. Insert them unchanged.
- Open owner decisions that stay open and are not decided by any task: D-1 replace the stop with a handoff; D-2 accept that a rule-2 finding takes a Medium pass and a final review, so "passes with notes" is not delivered as worded; D-4 the narrower after-merge definition; D-5 a separate sweep issue for the stale "cap of 2 fix cycles" line (the line is left alone; it is pinned verbatim in 14 files). Two consequences of D-2 are stated here for the owner: a `regraded` prior is not standing, so a blocker that already repeated is not stopped by row R0; and a regraded blocker whose route prints `none` (the Medium pass already used, or `--medium` 0) is only listed under `unresolved`, not repaired.
- Full test runs: run `make test` once, alone, in the background, wait on that process with a bounded wait, and keep only its summary line and its failure lines under `./artifacts/` (never the whole verbose log). Fix a red gate by fixing the environment first: `make sync-dev`, `uv sync --extra dev`, and `chmod 755` on scripts that git records as 755. A failure that remains is shown to fail identically on a clean checkout of `origin/integration` and is named in the evidence file.
- The recorded first-review runs named in `./source.md` section 7 call live models and are not run by this plan; Task 14 creates their suite files and the coordinator runs them.
- Run every Python command with `uv run`.
Start sha: fe8720df2c146336764e15c740bdd9974e531954
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index c0f94cb4a..15c21f3d2 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -243,6 +243,36 @@ def _cmd_route(args):
     return 0
 
 
+_COMPLEXITY_RE = re.compile(r"^- Complexity:\s*([A-Za-z]+)", re.M)
+
+
+def _complexity(source_text):
+    """True when ``source.md`` text labels the plan Simple: exactly one ``- Complexity:`` line
+    whose leading word, lower-cased, is ``simple`` (``simple,`` and ``simple (rubric: x)`` count).
+    Takes the text, never a path: zero lines, two or more lines or any other word is False."""
+    words = _COMPLEXITY_RE.findall(source_text)
+    return len(words) == 1 and words[0].lower() == "simple"
+
+
+def _read_source_text(pkg):
+    """The text of ``<pkg>/source.md``, or ``""`` when it is missing, not a regular file, a
+    symlink or unreadable. Decodes with ``errors="replace"`` (as ``_cmd_route`` reads reviews),
+    because ``main`` catches only ``RemediateError`` and ``OSError``."""
+    path = Path(pkg) / "source.md"
+    if os.path.islink(path) or not path.is_file():
+        return ""
+    try:
+        return path.read_text(encoding="utf-8", errors="replace")
+    except OSError:
+        return ""
+
+
+def _cmd_complexity(args):
+    pkg, _, _ = _validate_package(args.package)
+    print(json.dumps({"simple": _complexity(_read_source_text(pkg))}))
+    return 0
+
+
 # ------------------------------------------------------------------- helpers
 def _fail(code, msg):
     raise RemediateError(code, msg)
@@ -2220,6 +2250,13 @@ def main(argv=None):
         help="a review report (repeat for several, latest first)",
     )
 
+    s = add("complexity", _cmd_complexity, root=False)
+    s.add_argument(
+        "--package",
+        required=True,
+        help="the package (.dev/tasks/to-do/<id>); prints whether its source.md labels the plan Simple",
+    )
+
     s = add("gate", _cmd_gate)
     s.add_argument(
         "--base",
diff --git a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index c0f94cb4a..15c21f3d2 100644
--- a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -243,6 +243,36 @@ def _cmd_route(args):
     return 0
 
 
+_COMPLEXITY_RE = re.compile(r"^- Complexity:\s*([A-Za-z]+)", re.M)
+
+
+def _complexity(source_text):
+    """True when ``source.md`` text labels the plan Simple: exactly one ``- Complexity:`` line
+    whose leading word, lower-cased, is ``simple`` (``simple,`` and ``simple (rubric: x)`` count).
+    Takes the text, never a path: zero lines, two or more lines or any other word is False."""
+    words = _COMPLEXITY_RE.findall(source_text)
+    return len(words) == 1 and words[0].lower() == "simple"
+
+
+def _read_source_text(pkg):
+    """The text of ``<pkg>/source.md``, or ``""`` when it is missing, not a regular file, a
+    symlink or unreadable. Decodes with ``errors="replace"`` (as ``_cmd_route`` reads reviews),
+    because ``main`` catches only ``RemediateError`` and ``OSError``."""
+    path = Path(pkg) / "source.md"
+    if os.path.islink(path) or not path.is_file():
+        return ""
+    try:
+        return path.read_text(encoding="utf-8", errors="replace")
+    except OSError:
+        return ""
+
+
+def _cmd_complexity(args):
+    pkg, _, _ = _validate_package(args.package)
+    print(json.dumps({"simple": _complexity(_read_source_text(pkg))}))
+    return 0
+
+
 # ------------------------------------------------------------------- helpers
 def _fail(code, msg):
     raise RemediateError(code, msg)
@@ -2220,6 +2250,13 @@ def main(argv=None):
         help="a review report (repeat for several, latest first)",
     )
 
+    s = add("complexity", _cmd_complexity, root=False)
+    s.add_argument(
+        "--package",
+        required=True,
+        help="the package (.dev/tasks/to-do/<id>); prints whether its source.md labels the plan Simple",
+    )
+
     s = add("gate", _cmd_gate)
     s.add_argument(
         "--base",
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index b538df25d..0dfc129d6 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -1202,6 +1202,72 @@ def test_place_after_prepare_records_no_changed_sections(repo, tmp_path):
     assert "- changed sections: none\n" in log
 
 
+def _set_label(pkg, label):
+    """Give a package a ``source.md`` that carries one ``- Complexity:`` line."""
+    (Path(pkg) / "source.md").write_text(f"the source\n\n- Complexity: {label}\n")
+
+
+def _complexity_cli(pkg, capsys):
+    rc = rm.main(["complexity", "--package", str(pkg)])
+    return rc, capsys.readouterr()
+
+
+def test_complexity_parse_accepts_rubric_suffix():
+    for text in (
+        "- Complexity: simple (rubric: x)\n",
+        "- Complexity: Simple\n",
+        "intro\n- Complexity: simple,\nmore\n",
+    ):
+        assert rm._complexity(text) is True, text
+
+
+def test_complexity_parse_two_lines_is_not_simple():
+    assert rm._complexity("- Complexity: simple\n- Complexity: simple\n") is False
+    assert rm._complexity("no label here\n") is False
+    assert rm._complexity("- Complexity: medium\n") is False
+    assert rm._complexity("  - Complexity: simple\n") is False  # not at line start
+
+
+def test_complexity_reads_source_not_front_matter(croot, capsys):
+    pkg = _mkpkg(croot, _rid(1))
+    plan = pkg / f"{_rid(1)}.md"
+    plan.write_text(plan.read_text().replace("slug:", "complexity: simple\nslug:", 1))
+    _set_label(pkg, "complex")
+    rc, out = _complexity_cli(pkg, capsys)
+    assert rc == 0 and json.loads(out.out) == {"simple": False}
+    _set_label(pkg, "simple (rubric: x)")
+    rc, out = _complexity_cli(pkg, capsys)
+    assert rc == 0 and json.loads(out.out) == {"simple": True}
+
+
+def test_complexity_cli_survives_non_utf8_source(croot, capsys):
+    pkg = _mkpkg(croot, _rid(1))
+    (pkg / "source.md").write_bytes(b"\xff\xfe\x80\n- Complexity: simple\n\xc3\x28\n")
+    rc, out = _complexity_cli(pkg, capsys)
+    assert rc == 0 and json.loads(out.out) == {"simple": True}
+    assert "Traceback" not in out.err
+    (pkg / "source.md").write_bytes(b"\xff\xfe\x80")
+    rc, out = _complexity_cli(pkg, capsys)
+    assert rc == 0 and json.loads(out.out) == {"simple": False}
+    (pkg / "source.md").unlink()
+    rc, out = _complexity_cli(pkg, capsys)  # a missing source.md is not Simple
+    assert rc == 0 and json.loads(out.out) == {"simple": False}
+
+
+def test_place_keeps_complexity_label_from_archived_source(repo, tmp_path):
+    pkg = make_pkg(repo)
+    _set_label(pkg, "complex")
+    new = rm.reserve(repo, OLD, now=STAMP)
+    _, copy = repaired_copy(repo, new=new)
+    _set_label(copy, "simple")  # place never reads the copy's source.md
+    rm.archive(repo, pkg, new)
+    rm.place(repo, OLD, new, str(copy), COUNTS, str(review_file(tmp_path)))
+    leaf = repo / ".dev/tasks/to-do" / new
+    placed = (leaf / "source.md").read_text()
+    assert "- Complexity: complex" in placed and "- Complexity: simple" not in placed
+    assert rm._complexity(placed) is False
+
+
 def test_archive_none_appends_one_unrecorded_line(repo):
     pkg = make_pkg(repo)
     rm.archive(repo, pkg, "none")

Codegraph context
index_state: fresh
checked_at: 2026-12-22T14:58:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1454
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1454
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep and Read floor plus codegraph; context only):
- main (remediate.py): gains one subcommand `complexity` beside `medium-ids`; the other subcommands and their argument lists are unchanged. Callers of main: the script's `__main__` guard and tests that call rm.main.
- _validate_package: called by the new _cmd_complexity exactly as _cmd_route and medium_ids call it; unchanged.
- _complexity, _read_source_text, _cmd_complexity: new; the only callers are _cmd_complexity and the new tests. Task 3 and Task 6 (later tasks) will call _complexity and _read_source_text.
- The plugin twin plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py is in the touched set and byte-equal.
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
