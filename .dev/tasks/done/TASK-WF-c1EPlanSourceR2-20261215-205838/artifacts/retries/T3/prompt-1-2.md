d45bf049faa667a4ff4f55deca2c1a0433b527eb
Review one task for spec compliance.

Task brief: ## Task 3: Add a test that fails when a told sentence says "run resume" for a code or cause the driver refuses to resume

Depends on: Task 2

In `tests/skills/iteration_clickup/test_data_files.py` add a check function and its test, in the style of `check_error_codes` (a check returns a list of problems; the real data gives an empty list; a paired negative breaks one thing in a copy and the same function reports it). Rules: (a) read `RESUMABLE` from the driver source `SKILL/scripts/iterclick.py` with `ast` (never a copied list) and the code written into `state.json` key `blocked` by `_block_run` (resolve the module constant `_WORKER_STALLED`); (b) every code whose told sentence contains the phrase "run resume" must be in `RESUMABLE`; a told sentence that names a take-over through resume uses other words ("resume with its take-over flag") and is not matched by the phrase; (c) the told sentence of the blocked code must also say that a new run is needed for the blocked cause (`install-changed`); (d) a code that appears in no raise site of the driver or libraries (the unbuilt S5 to S8 codes; today E-CLK-WRITE-UNKNOWN) may keep "run resume" only through a named closed exception set in the test, and the test fails when a code of that set is raised by the driver (so building the step removes the exception). Failing cases: a told sentence with "run resume" for a code outside `RESUMABLE`; the blocked code's sentence without the new-run clause (the sentence of C-1d, "Fix the cause and run resume.", must be reported); a code in the exception set that the driver raises.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_clickup/test_data_files.py -q` passes, and the new failing cases show the check reports the C-1d sentence for E-CLK-WORKER-STALLED and a "run resume" sentence of a code outside `RESUMABLE`.
- The check reads `RESUMABLE` and `_block_run` through `ast` from `scripts/iterclick.py` (no copied list) and does not import the driver's side effects; the real E-CLK-RUN-LOCKED told sentence (which names a take-over through resume) is not reported.
- `uvx ruff@0.15.20 check` and `uvx ruff@0.15.20 format --check` on `tests/skills/iteration_clickup/test_data_files.py` pass; the file holds no em dash, no en dash and no size number as a limit.

AC ids, in source order:
T3.AC1: `uv run pytest tests/skills/iteration_clickup/test_data_files.py -q` passes, and the new failing cases show the check reports the C-1d sentence for E-CLK-WORKER-STALLED and a "run resume" sentence of a code outside `RESUMABLE`.
T3.AC2: The check reads `RESUMABLE` and `_block_run` through `ast` from `scripts/iterclick.py` (no copied list) and does not import the driver's side effects; the real E-CLK-RUN-LOCKED told sentence (which names a take-over through resume) is not reported.
T3.AC3: `uvx ruff@0.15.20 check` and `uvx ruff@0.15.20 format --check` on `tests/skills/iteration_clickup/test_data_files.py` pass; the file holds no em dash, no en dash and no size number as a limit.
Global constraints: - Text only. Do not change `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (driver and libraries), the planning skill or its tests, or any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Where a true sentence disagrees with the driver's `next` field, make the sentence true and record the driver defect in the result file. The skill folder is called SKILL below: `src/superclaude/skills/sc-iteration-clickup-protocol`. The design page is `docs/designs/sc-iteration-clickup.md`; its tracked copy is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (the copy's line numbers are the page's plus 2 after line 17; the two differ on purpose only in names and ids; make the same text edit in both and check with `diff`). The planning worktree's copy of the design is not touched.
- Evidence: the two lists `.dev/brainstorms/20261210-iteration-clickup-skill/c1e-list-a.md` (exit codes and steps; Part 3 entries "D-n" are called list A D-n here) and `.dev/brainstorms/20261210-iteration-clickup-skill/c1e-list-b.md` (told sentences and `next`; list B D-n), and the verification `../iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-3.md` (a read-only sibling checkout; the two lists carry the content a task needs, R2-F2) section 6 (B-1, B-2, Med-1, Med-2, Note-1 to Note-5). Each entry names the code lines it relies on. Before writing a sentence, read the entry and re-read every cited code line in `scripts/`; the lists are leads and may be wrong, the code decides. A sentence the code cannot back is not written.
- Code facts that every task relies on (all in `scripts/iterclick.py` and `scripts/lib/clickup_api.py`, re-read them): a stop's exit value is `_CODES[code]["exit"] or 2` (iterclick.py:973); an exception no rule names is exit 1 with no code (:973, :1047); usage is exit 2; `finish` ends 0 for `complete`, 5 for `awaiting-approval`, 1 for `partial` (:3658-3663). By exit value in this version: exit 1 is `partial` and the unexpected stop; exit 2 is usage, E-CLK-RUN-NOT-FOUND, E-CLK-CONFIG-MISSING, E-CLK-CONFIG-INVALID, E-CLK-NO-TOKEN, E-CLK-PLAN-SHAPE, E-CLK-NEEDS-PLAN-SKILL, E-CLK-LIST, E-CLK-NO-DUE-DATE, E-CLK-PREVIOUS-MISSING; exit 3 is E-CLK-PAGE-CAP, E-CLK-RATE-LIMITED, E-CLK-READ; exit 4 is E-CLK-RUN-LOCKED, E-CLK-PLAN-NOT-READY, E-CLK-AUTH, E-CLK-WRITER, E-CLK-STATE-INVALID, E-CLK-IMPORT-UNMATCHED, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK, E-CLK-APPROVAL-REFUSED, E-CLK-APPROVAL-STALE; exit 5 is the two waits and `awaiting-approval`. A 401 or 403 is E-CLK-AUTH, except that a 401 or 403 on a task read where `GET /user` still works is recorded as `inaccessible` and is never a stop (clickup_api.py:315-322, iterclick.py:1585-1599); a 4xx other than 401, 403, 429 (or an answer that is not a JSON object) on the S0 list read is E-CLK-LIST; a task that is not found or hidden is recorded as `missing` or `inaccessible` and never a stop; a 429 on a GET whose wait is within the maximum wait is waited for and tried once more; every other failed read (a second 429, a wait or a rate-limit pause over the maximum wait, a 5xx, another 4xx, a lost connection, an answer that is not JSON) stops at once as E-CLK-READ or E-CLK-RATE-LIMITED (clickup_api.py:164-166, :172, :186-195, :214-224, :241-256, :315-325).
- Step facts: ClickUp is read at S0 (`intake`, `import`), S1 (`read`), S2 (`derive`, only the read-back of an adopted create), S9 (`finish`, one listing) and by `--status`; `texts`, `preview` and `resume` send no request. E-CLK-PAGE-CAP stops only `read` and `--status` (a note at S9, never raised by `derive`). E-CLK-APPROVAL-STALE is raised in this version by `preview` (S4). E-CLK-IMPORT-UNMATCHED is raised only at S0. E-CLK-PREVIOUS-MISSING is raised at S0 and at S2. In a `--plan-run` start E-CLK-AMBIGUOUS and E-CLK-UNMAPPED-MATCH make the outcome `awaiting-approval` (exit 5), not `partial`. `RESUMABLE` (iterclick.py:652-660) holds exactly E-CLK-RATE-LIMITED, E-CLK-READ, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK, E-CLK-AMBIGUOUS. A run is blocked only by `texts --check` with the cause `install-changed` (`_block_run`, :2578-2584, called at :2628-2629): it then refuses every later verb including `resume` (`refuse_if_blocked` :826-834, :3006) and its `next` is the start command. `texts --prepare` raises a plain stop and `lib/texts.py` returns any cause word the planning driver prints.
- The two shared cells of the error data: `data/error-codes.json` holds `code`, `exit`, `kind`, `steps`, `meaning` and `told` for each code; `refs/errors.md` has five columns (Code, Exit, Kind, Steps, Told) and no Meaning column, and the protocol test compares exactly those five (tests/skills/test_iteration_clickup_protocol.py:336-345). So only `told` and `steps` (with `exit` and `kind`) are kept equal between the data and `refs/errors.md`; `meaning` lives in the data only and is checked by reading it against the code. Do not add a Meaning column.
- Bans for every task: no live ClickUp call and no ClickUp token printed anywhere; no GitHub write of any kind (the one allowed write, a normal push of the branch, is made by the supervising session after the executor ends); no pull request; any file that is reported is created as a header stub first and filled section by section (the result file is already such a stub).
- Not done by any task here: after the executor ends, the supervising session stages `.dev/tasks` (`git add .dev/tasks`; never anything under `.claude/`), runs the independent reads and pushes the branch normally. The independent reads: each changed file is given to a separate fresh reviewer that has not seen the edit notes; that reviewer reads every sentence against the whole function it names; edit and review repeat until a reviewer finds none that matter, within three attempts per file; then the supervising session stops and writes down what is left, and records per file what changed and how many disagreements each independent read found.
- Rules of the house for every task: no size number is a limit anywhere (no new "at most N", no count of lines or files as a rule); plain English; no em dash or en dash (in Python tests write them as escapes, as the existing files do); the told and meaning cells of `data/error-codes.json` may not contain the phrases of `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK` in `tests/skills/iteration_clickup/test_data_files.py` ("after its retries", "nothing was written", "nothing more was written", "nothing was sent"), so write "wrote nothing to ClickUp" and not "nothing was written"; `uv run` for Python; ruff pinned `0.15.20` (`uvx ruff@0.15.20 check` and `format --check` on every changed Python file); never stage anything under `.claude/`; run `make sync-dev` then `make verify-sync` after a change under `src/superclaude/`.
Start sha: d45bf049faa667a4ff4f55deca2c1a0433b527eb
Diff against the start snapshot: diff --git a/tests/skills/iteration_clickup/test_data_files.py b/tests/skills/iteration_clickup/test_data_files.py
index 3401f9e70..cc4416acc 100644
--- a/tests/skills/iteration_clickup/test_data_files.py
+++ b/tests/skills/iteration_clickup/test_data_files.py
@@ -6,6 +6,7 @@ report it. ``EXPECTED_CODES`` names every code literally with its exit and kind,
 code missing from the data file, or missing from this table, fails.
 """
 
+import ast
 import copy
 import json
 import re
@@ -13,7 +14,7 @@ import re
 import pytest
 
 from . import idrules
-from .loader import DATA
+from .loader import DATA, SCRIPTS
 
 # Characters are written as escapes so that no source file holds a literal dash.
 EM_DASH = "\u2014"
@@ -465,3 +466,181 @@ def test_jargon_check_fails_on(name):
 @pytest.mark.parametrize("dash", [EM_DASH, EN_DASH])
 def test_jargon_check_fails_on_a_literal_dash(dash):
     assert _jargon(lambda d: None, raw("jargon.json") + dash) != []
+
+
+# --- a told sentence says "run resume" only where the driver resumes the run ---
+
+DRIVER = SCRIPTS / "iterclick.py"
+RUN_RESUME = "run resume"
+# Codes whose told sentence says "run resume" although the driver raises them nowhere in this version (their
+# steps are not built). The check fails as soon as the driver raises one, so building the step ends the exception.
+UNBUILT_MAY_SAY_RUN_RESUME = frozenset({"E-CLK-WRITE-UNKNOWN"})
+
+
+def _module_constant(tree, name):
+    """The value node of a module constant, also one set by a tuple assignment (a, b = x, y)."""
+    for node in tree.body:
+        if not isinstance(node, ast.Assign):
+            continue
+        for target in node.targets:
+            if isinstance(target, ast.Name) and target.id == name:
+                return node.value
+            if isinstance(target, ast.Tuple) and isinstance(node.value, ast.Tuple):
+                for one, value in zip(target.elts, node.value.elts):
+                    if isinstance(one, ast.Name) and one.id == name:
+                        return value
+    raise AssertionError(f"{name} is not a module constant of the driver")
+
+
+def driver_resumable(tree):
+    """The codes of RESUMABLE, read from the driver source (never a copied list)."""
+    value = _module_constant(tree, "RESUMABLE")
+    assert isinstance(value, ast.Call) and isinstance(value.args[0], ast.Set)
+    return {element.value for element in value.args[0].elts}
+
+
+def driver_blocked_code(tree):
+    """The code that _block_run writes under the key blocked of a run (every later verb of that run refuses it)."""
+    function = next(
+        n
+        for n in ast.walk(tree)
+        if isinstance(n, ast.FunctionDef) and n.name == "_block_run"
+    )
+    for node in ast.walk(function):
+        if not (isinstance(node, ast.Assign) and isinstance(node.value, ast.Dict)):
+            continue
+        if not any(
+            isinstance(t, ast.Subscript)
+            and getattr(t.slice, "value", None) == "blocked"
+            for t in node.targets
+        ):
+            continue
+        for key, value in zip(node.value.keys, node.value.values):
+            if getattr(key, "value", None) == "code":
+                if isinstance(value, ast.Name):
+                    return _module_constant(tree, value.id).value
+                return value.value
+    raise AssertionError("_block_run writes no blocked code")
+
+
+def driver_blocked_cause(tree):
+    """The cause word after which the driver calls _block_run (the test `cause == <constant>` that guards the call)."""
+    for node in ast.walk(tree):
+        if not (isinstance(node, ast.If) and isinstance(node.test, ast.Compare)):
+            continue
+        calls = [
+            c
+            for part in node.body
+            for c in ast.walk(part)
+            if isinstance(c, ast.Call)
+            and isinstance(c.func, ast.Name)
+            and c.func.id == "_block_run"
+        ]
+        compared = node.test.comparators[0]
+        if calls and isinstance(compared, ast.Name):
+            return _module_constant(tree, compared.id).value
+    raise AssertionError("no test of a cause guards the call of _block_run")
+
+
+def check_run_resume(
+    data, resumable, blocked, driver_text, unbuilt=None, blocked_cause=None
+):
+    """Problems of the told sentences that tell the person to run resume."""
+    unbuilt = UNBUILT_MAY_SAY_RUN_RESUME if unbuilt is None else unbuilt
+    problems = []
+    for item in data["codes"]:
+        code, told = item["code"], item["told"].lower()
+        if RUN_RESUME not in told:
+            continue
+        if code not in resumable and code not in unbuilt:
+            problems.append(
+                f"{code}: told says {RUN_RESUME!r} but the driver does not resume this code"
+            )
+        if code == blocked and not (
+            "new run" in told and (blocked_cause or "") in told
+        ):
+            problems.append(
+                f"{code}: told says {RUN_RESUME!r} and not that the cause {blocked_cause!r} needs a new run"
+            )
+    for code in sorted(unbuilt):
+        if code in driver_text:
+            problems.append(
+                f"{code}: the driver raises it now, so it leaves the unbuilt set"
+            )
+    return problems
+
+
+def _driver_tree():
+    return ast.parse(DRIVER.read_text(encoding="utf-8"))
+
+
+def _scripts_text():
+    return "\n".join(
+        p.read_text(encoding="utf-8") for p in sorted(SCRIPTS.rglob("*.py"))
+    )
+
+
+def _run_resume_problems(mutate=lambda codes: None, unbuilt=None, more_driver_text=""):
+    data = copy.deepcopy(load("error-codes.json"))
+    mutate(data["codes"])
+    tree = _driver_tree()
+    return check_run_resume(
+        data,
+        driver_resumable(tree),
+        driver_blocked_code(tree),
+        _scripts_text() + more_driver_text,
+        unbuilt,
+        driver_blocked_cause(tree),
+    )
+
+
+def test_the_told_sentences_say_run_resume_only_where_the_driver_resumes():
+    assert _run_resume_problems() == []
+
+
+def test_the_driver_facts_are_read_from_its_source():
+    tree = _driver_tree()
+    assert {"E-CLK-RATE-LIMITED", "E-CLK-WORKER-STALLED"} <= driver_resumable(tree)
+    assert driver_blocked_code(tree) == "E-CLK-WORKER-STALLED"
+    assert driver_blocked_cause(tree) == "install-changed"
+
+
+RUN_RESUME_BREAKS = {
+    # a new run is named, but not the cause that needs it
+    "blocked code told a new run without the cause": lambda codes: _find(
+        codes, "E-CLK-WORKER-STALLED"
+    ).update(told="Fix the cause and run resume, or start a new run."),
+    # the sentence of C-1d, which told a blocked run to resume
+    "blocked code told to run resume with no new run": lambda codes: _find(
+        codes, "E-CLK-WORKER-STALLED"
+    ).update(
+        told="The text writer could not finish its job; fix the cause and run resume."
+    ),
+    "a code outside RESUMABLE told to run resume": lambda codes: _find(
+        codes, "E-CLK-PLAN-NOT-READY"
+    ).update(told="The planning run changed; run resume."),
+    "the capital letters do not hide the phrase": lambda codes: _find(
+        codes, "E-CLK-AUTH"
+    ).update(told="Run Resume when the token works."),
+}
+
+
+@pytest.mark.parametrize("name", sorted(RUN_RESUME_BREAKS))
+def test_the_run_resume_check_fails_on(name):
+    assert _run_resume_problems(RUN_RESUME_BREAKS[name]) != []
+
+
+def test_the_run_resume_check_fails_when_the_driver_raises_an_unbuilt_code():
+    problems = _run_resume_problems(
+        more_driver_text='raise _Stop("E-CLK-WRITE-UNKNOWN")'
+    )
+    assert problems == [
+        "E-CLK-WRITE-UNKNOWN: the driver raises it now, so it leaves the unbuilt set"
+    ]
+
+
+def test_an_unbuilt_code_without_the_exception_fails():
+    problems = _run_resume_problems(unbuilt=frozenset())
+    assert problems == [
+        "E-CLK-WRITE-UNKNOWN: told says 'run resume' but the driver does not resume this code"
+    ]
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/iteration_clickup/test_data_files.py b/tests/skills/iteration_clickup/test_data_files.py
index c7a6ff109..cc4416acc 100644
--- a/tests/skills/iteration_clickup/test_data_files.py
+++ b/tests/skills/iteration_clickup/test_data_files.py
@@ -478,11 +478,17 @@ UNBUILT_MAY_SAY_RUN_RESUME = frozenset({"E-CLK-WRITE-UNKNOWN"})
 
 
 def _module_constant(tree, name):
+    """The value node of a module constant, also one set by a tuple assignment (a, b = x, y)."""
     for node in tree.body:
-        if isinstance(node, ast.Assign) and any(
-            isinstance(t, ast.Name) and t.id == name for t in node.targets
-        ):
-            return node.value
+        if not isinstance(node, ast.Assign):
+            continue
+        for target in node.targets:
+            if isinstance(target, ast.Name) and target.id == name:
+                return node.value
+            if isinstance(target, ast.Tuple) and isinstance(node.value, ast.Tuple):
+                for one, value in zip(target.elts, node.value.elts):
+                    if isinstance(one, ast.Name) and one.id == name:
+                        return value
     raise AssertionError(f"{name} is not a module constant of the driver")
 
 
@@ -517,7 +523,28 @@ def driver_blocked_code(tree):
     raise AssertionError("_block_run writes no blocked code")
 
 
-def check_run_resume(data, resumable, blocked, driver_text, unbuilt=None):
+def driver_blocked_cause(tree):
+    """The cause word after which the driver calls _block_run (the test `cause == <constant>` that guards the call)."""
+    for node in ast.walk(tree):
+        if not (isinstance(node, ast.If) and isinstance(node.test, ast.Compare)):
+            continue
+        calls = [
+            c
+            for part in node.body
+            for c in ast.walk(part)
+            if isinstance(c, ast.Call)
+            and isinstance(c.func, ast.Name)
+            and c.func.id == "_block_run"
+        ]
+        compared = node.test.comparators[0]
+        if calls and isinstance(compared, ast.Name):
+            return _module_constant(tree, compared.id).value
+    raise AssertionError("no test of a cause guards the call of _block_run")
+
+
+def check_run_resume(
+    data, resumable, blocked, driver_text, unbuilt=None, blocked_cause=None
+):
     """Problems of the told sentences that tell the person to run resume."""
     unbuilt = UNBUILT_MAY_SAY_RUN_RESUME if unbuilt is None else unbuilt
     problems = []
@@ -529,9 +556,11 @@ def check_run_resume(data, resumable, blocked, driver_text, unbuilt=None):
             problems.append(
                 f"{code}: told says {RUN_RESUME!r} but the driver does not resume this code"
             )
-        if code == blocked and "new run" not in told:
+        if code == blocked and not (
+            "new run" in told and (blocked_cause or "") in told
+        ):
             problems.append(
-                f"{code}: told says {RUN_RESUME!r} and not that a blocked run needs a new run"
+                f"{code}: told says {RUN_RESUME!r} and not that the cause {blocked_cause!r} needs a new run"
             )
     for code in sorted(unbuilt):
         if code in driver_text:
@@ -561,6 +590,7 @@ def _run_resume_problems(mutate=lambda codes: None, unbuilt=None, more_driver_te
         driver_blocked_code(tree),
         _scripts_text() + more_driver_text,
         unbuilt,
+        driver_blocked_cause(tree),
     )
 
 
@@ -572,9 +602,14 @@ def test_the_driver_facts_are_read_from_its_source():
     tree = _driver_tree()
     assert {"E-CLK-RATE-LIMITED", "E-CLK-WORKER-STALLED"} <= driver_resumable(tree)
     assert driver_blocked_code(tree) == "E-CLK-WORKER-STALLED"
+    assert driver_blocked_cause(tree) == "install-changed"
 
 
 RUN_RESUME_BREAKS = {
+    # a new run is named, but not the cause that needs it
+    "blocked code told a new run without the cause": lambda codes: _find(
+        codes, "E-CLK-WORKER-STALLED"
+    ).update(told="Fix the cause and run resume, or start a new run."),
     # the sentence of C-1d, which told a blocked run to resume
     "blocked code told to run resume with no new run": lambda codes: _find(
         codes, "E-CLK-WORKER-STALLED"
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/iteration_clickup/test_data_files.py:532 anchor="(c) the told sentence of the blocked code must also say that a new run is needed for the blocked cause (`install-changed`)" chk=n,n,n,y family=run-resume-blocked-clause fix=require the blocked cause word in the told sentence, read from the driver first=start origin=new: rule (c) tests only the substring "new run", so a sentence that names no cause passes.
Saved-probe re-check hit locations (may be empty): 560:            "new run" in told and (blocked_cause or "") in told
563:                f"{code}: told says {RUN_RESUME!r} and not that the cause {blocked_cause!r} needs a new run"
609:    # a new run is named, but not the cause that needs it
610:    "blocked code told a new run without the cause": lambda codes: _find(
612:    ).update(told="Fix the cause and run resume, or start a new run."),
614:    "blocked code told to run resume with no new run": lambda codes: _find(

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
