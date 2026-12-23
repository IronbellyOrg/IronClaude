5c47ec7f393c57c9884381697987e410ae6d6291
Review one task for spec compliance.

Task brief: ## Task 5: Add regraded_check with the Simple, grade and pair rules

Depends on: Task 2, Task 4

Covers: REQ-1454001, REQ-1454005

Source section: `./source.md` section 4.4 and DV-3 of section 1, and Revision 1 (rows 6, 7 and 12). File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; tests in `tests/skills/test_workflow_remediation.py`.

Add `regraded_check(finds, priors, prior_text, *, simple, cycles, review_label, prior_label)` after `repeat_count`. Every refusal is `E-REMEDIATE-REPEAT` and its message starts with the text given here, so that a test asserts the message and not only the code (`V10` also names `regraded` after Task 4). For each prior line with status `regraded` and id `P`:
- `regraded prior P: the package is not Simple` when `simple` is false.
- The grade of the target, from two sources. Line source: the target's findings-v1 line in the card of the review before (`_structured`, lines 1323-1341), its `blocking` flag and its `category`. Row source: the report row that names the id (finding 1: a table line of the review before, outside its findings block, whose first cell is exactly `P`; a line that only holds `P` as a whole token, as "at cycle 3" does for id `3`, is not a row), graded by the first of `Blocking (Safety)`, `Blocking (Decision)`, `Blocking (Missing)`, `Medium:` or `Note:` found on that line. When either source says Safety (the line's category is `safety` or `data-loss`, or the grade of any qualifying row is `Blocking (Safety)`) refuse with `regraded prior P: its target is Safety or data-loss`; this holds even when the other source says otherwise, because the shared prompt lets a reviewer pick any category for a finding graded `Blocking (Safety):` (`document_review_loop_prompts.md:61`).
- `regraded prior P: the grade of its target is unreadable` when no table row names `P`, when two table rows do and neither says Safety, or when the row shows no blocking grade; a blocking line alone, whatever its category, never accepts (finding 1; "unknown is not no"). A first-review report in the legacy reflect format has no finding ids and no findings block, so the row lookup finds nothing there and the prior is refused: the rule is reachable only after a report with a table row whose first cell is the id.
- `regraded prior P: its target is not a blocker of the review before` when the line shows `blocking` false (finding 1: the line is read first).
- `regraded prior P: the sources disagree on whether its target is blocking` when one source says blocking and the other says `Medium:` or `Note:`.
- Accept the target only when exactly one table row names `P` and shows `Blocking (Decision)` or `Blocking (Missing)`, and the line, when there is one, is blocking and not `safety` or `data-loss` (finding 1). Use `_structured`, `_kind_in` and `_whole_token` (lines 1323-1350, 1192).
- Pair rule: for each `regraded` prior `P` exactly one finding line carries `"regraded_of": "<cycles>:<P>"` (the same `n` rule as `repeat_of`, lines 1287-1298) with `severity` `MAJOR`, `blocking` false and a non-empty `anchor` (so `_medium_rows` reads it, lines 1152-1170). Messages: `regraded prior P: needs exactly one finding line with regraded_of` (none, or two for one prior); `<id>: regraded_of <value> has no regraded prior line` (orphan); `<id>: regraded_of <value> names review cycle <n>; expected <cycles>` (wrong round); `<id>: the regraded_of line must be MAJOR, not blocking, with an anchor`; `<id>: a regraded_of line carries repeat_of`.

Copy `remediate.py` to its plugin twin. `_fl` of the test file already takes extra keys, so pass `regraded_of=` through `**extra`; no change to `_fl`. Add a helper `_refused_regraded(...)` that calls `rm.regraded_check` and asserts the code and that the message starts with the given text.

Tests, each building cards with the existing helpers `_card`, `_fl` and `_pl`: `test_regraded_check_refuses_non_simple`, `test_regraded_check_refuses_safety_and_data_loss_target` (card categories `safety` and `data-loss`), `test_regraded_check_refuses_safety_row_with_other_category_line` (a card line with `category: other` whose report row, a table row whose first cell is the id, holds `Blocking (Safety):`), `test_regraded_check_refuses_unreadable_grade` (also, finding 1: a blocking `category: other` line that no table row names, and two table rows for one id), `test_regraded_check_reads_row_prefix_when_no_block` (a `Blocking (Decision)` row is accepted, a `Blocking (Safety)` row refused), `test_regraded_check_refuses_pair_errors` (missing, orphan, duplicate, wrong-round, wrong-grade pairs, one assertion per message above) and `test_regraded_check_accepts_a_paired_simple_regrade`. The review before of every accept fixture needs a table row outside the findings block, whose first cell is the id and whose text holds `Blocking (Decision):`, for example `| F1 | Blocking (Decision): claim of F1 |`. `_card` writes no table row, so append that line to its text; without it the accept rule finds no row and refuses the grade as unreadable.

Acceptance criteria:
- All seven tests pass and fail on the unchanged file (the function does not exist).
- A `regraded` prior on a Safety, data-loss or unreadable target (a blocking line that no table row names is unreadable; finding 1), on a target where either source says Safety, on a non-Simple package, or without exactly one valid Medium pair is refused with `E-REMEDIATE-REPEAT` and the message text above; a valid pair on a Simple package is accepted.
- `_medium_rows` still counts the pair line (a MAJOR line with `blocking` false and an anchor), so a regraded blocker reaches the one Medium pass when the route prints `medium`; when the route prints `none` (the Medium pass already used, or `--medium` 0) the regraded blocker is listed under `unresolved` and is not repaired, as the Constraints say for D-2.
- The plugin twin of `remediate.py` is byte-equal to the source file.

AC ids (source order):
T5.AC1: All seven tests pass and fail on the unchanged file (the function does not exist).
T5.AC2: A `regraded` prior on a Safety, data-loss or unreadable target (a blocking line that no table row names is unreadable; finding 1), on a target where either source says Safety, on a non-Simple package, or without exactly one valid Medium pair is refused with `E-REMEDIATE-REPEAT` and the message text above; a valid pair on a Simple package is accepted.
T5.AC3: `_medium_rows` still counts the pair line (a MAJOR line with `blocking` false and an anchor), so a regraded blocker reaches the one Medium pass when the route prints `medium`; when the route prints `none` (the Medium pass already used, or `--medium` 0) the regraded blocker is listed under `unresolved` and is not repaired, as the Constraints say for D-2.
T5.AC4: The plugin twin of `remediate.py` is byte-equal to the source file.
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
Start sha: 5c47ec7f393c57c9884381697987e410ae6d6291
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index c52e5f434..3be0cdef8 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -978,7 +978,9 @@ def mark(
         old_simple = False
         for state in ("archive", "to-do"):
             if (tasks_dir / state / supersedes).is_dir():
-                old_simple = _complexity(_read_source_text(tasks_dir / state / supersedes))
+                old_simple = _complexity(
+                    _read_source_text(tasks_dir / state / supersedes)
+                )
                 break
         if _complexity(_read_source_text(pkg)) and not old_simple:
             _fail(
@@ -1509,7 +1511,10 @@ def repeat_count(
     linked = {x for _, x in links}
     standing = {}
     for _, obj in priors:
-        if obj["status"] in ("open", "regressed"):  # resolved and regraded stand for nothing
+        if obj["status"] in (
+            "open",
+            "regressed",
+        ):  # resolved and regraded stand for nothing
             standing[obj["prior"]] = obj["status"]
             if obj["prior"] not in linked:
                 refuse(
@@ -1574,6 +1579,104 @@ def repeat_count(
     return len(ids), ids
 
 
+# ------------------------------------------------------------ regraded priors (Simple plans)
+# the grade a report row shows, found by its first word on the line
+_ROW_GRADE_RE = re.compile(r"Blocking \((Safety|Decision|Missing)\)|Medium:|Note:")
+
+
+def _row_grades(text, ident):
+    """The grades of the table rows of a report that name ``ident``, one entry per row.
+
+    A row is a line outside the findings blocks that starts with ``|`` and whose first cell is
+    exactly ``ident`` (a line that only holds the id as a token is not a row). Its grade is the
+    first of ``Blocking (Safety|Decision|Missing)``, ``Medium:`` or ``Note:`` on the line, else
+    ``None``.
+    """
+    grades = []
+    for line in _FENCE_RE.sub("", text).split("\n"):
+        line = line.strip()
+        if not line.startswith("|"):
+            continue
+        if line.strip("|").split("|", 1)[0].strip() != ident:
+            continue
+        m = _ROW_GRADE_RE.search(line)
+        grades.append(m.group(0) if m else None)
+    return grades
+
+
+def regraded_check(
+    finds, priors, prior_text, *, simple, cycles, review_label, prior_label
+):
+    """Refuse a ``regraded`` prior line that is not a safe, paired demotion; returns its ids.
+
+    ``finds`` and ``priors`` are the ``(line, object)`` pairs of the review under routing
+    (``_check_current_card``) and ``prior_text`` is the review before. A prior may be regraded
+    only on a Simple package, only when its target is a blocker graded Decision or Missing (the
+    findings line and exactly one report row agree; Safety in either source refuses; a source
+    that cannot be read refuses), and only with exactly one finding line
+    ``regraded_of: "<cycles>:<id>"`` that is MAJOR, not blocking and has an anchor, so the
+    one Medium pass can read it. Every refusal is ``E-REMEDIATE-REPEAT``.
+    """
+
+    def refuse(msg):
+        _fail("E-REMEDIATE-REPEAT", msg)
+
+    regraded = [obj["prior"] for _, obj in priors if obj.get("status") == "regraded"]
+    before = _structured(prior_text)
+    for p in regraded:
+        pre = f"regraded prior {p}: "
+        if not simple:
+            refuse(pre + "the package is not Simple")
+        line = before[0].get(p) if before is not None else None
+        rows = _row_grades(prior_text, p)
+        if (line is not None and line.get("category") in ("safety", "data-loss")) or (
+            "Blocking (Safety)" in rows
+        ):
+            refuse(pre + "its target is Safety or data-loss")
+        if line is not None and line.get("blocking") is not True:
+            refuse(pre + "its target is not a blocker of the review before")
+        if len(rows) != 1 or rows[0] is None:
+            refuse(pre + "the grade of its target is unreadable")
+        if rows[0] in ("Medium:", "Note:"):
+            if line is None:
+                refuse(pre + "the grade of its target is unreadable")
+            refuse(pre + "the sources disagree on whether its target is blocking")
+    pairs = {}
+    for _, obj in finds:
+        if "regraded_of" not in obj:
+            continue
+        fid, value = obj.get("id"), obj["regraded_of"]
+        m = _LINK_RE.match(value) if isinstance(value, str) else None
+        if m is None:
+            refuse(f'{fid}: regraded_of must be "<n>:<id>", got {value!r}')
+        if int(m.group(1)) != cycles:
+            refuse(
+                f"{fid}: regraded_of {value} names review cycle {m.group(1)}; "
+                f"expected {cycles}"
+            )
+        if m.group(2) not in regraded:
+            refuse(f"{fid}: regraded_of {value} has no regraded prior line")
+        if "repeat_of" in obj:
+            refuse(f"{fid}: a regraded_of line carries repeat_of")
+        anchor = obj.get("anchor")
+        if (
+            obj.get("severity") != "MAJOR"
+            or obj.get("blocking") is not False
+            or not isinstance(anchor, str)
+            or not anchor
+        ):
+            refuse(
+                f"{fid}: the regraded_of line must be MAJOR, not blocking, with an anchor"
+            )
+        pairs.setdefault(m.group(2), []).append(fid)
+    for p in regraded:
+        if len(pairs.get(p, [])) != 1:
+            refuse(
+                f"regraded prior {p}: needs exactly one finding line with regraded_of"
+            )
+    return regraded
+
+
 def medium_ids(package, reviews):
     """The Medium findings still open in a loop, as ``R<k>:<id>`` (read-only).
 
diff --git a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index c52e5f434..3be0cdef8 100644
--- a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -978,7 +978,9 @@ def mark(
         old_simple = False
         for state in ("archive", "to-do"):
             if (tasks_dir / state / supersedes).is_dir():
-                old_simple = _complexity(_read_source_text(tasks_dir / state / supersedes))
+                old_simple = _complexity(
+                    _read_source_text(tasks_dir / state / supersedes)
+                )
                 break
         if _complexity(_read_source_text(pkg)) and not old_simple:
             _fail(
@@ -1509,7 +1511,10 @@ def repeat_count(
     linked = {x for _, x in links}
     standing = {}
     for _, obj in priors:
-        if obj["status"] in ("open", "regressed"):  # resolved and regraded stand for nothing
+        if obj["status"] in (
+            "open",
+            "regressed",
+        ):  # resolved and regraded stand for nothing
             standing[obj["prior"]] = obj["status"]
             if obj["prior"] not in linked:
                 refuse(
@@ -1574,6 +1579,104 @@ def repeat_count(
     return len(ids), ids
 
 
+# ------------------------------------------------------------ regraded priors (Simple plans)
+# the grade a report row shows, found by its first word on the line
+_ROW_GRADE_RE = re.compile(r"Blocking \((Safety|Decision|Missing)\)|Medium:|Note:")
+
+
+def _row_grades(text, ident):
+    """The grades of the table rows of a report that name ``ident``, one entry per row.
+
+    A row is a line outside the findings blocks that starts with ``|`` and whose first cell is
+    exactly ``ident`` (a line that only holds the id as a token is not a row). Its grade is the
+    first of ``Blocking (Safety|Decision|Missing)``, ``Medium:`` or ``Note:`` on the line, else
+    ``None``.
+    """
+    grades = []
+    for line in _FENCE_RE.sub("", text).split("\n"):
+        line = line.strip()
+        if not line.startswith("|"):
+            continue
+        if line.strip("|").split("|", 1)[0].strip() != ident:
+            continue
+        m = _ROW_GRADE_RE.search(line)
+        grades.append(m.group(0) if m else None)
+    return grades
+
+
+def regraded_check(
+    finds, priors, prior_text, *, simple, cycles, review_label, prior_label
+):
+    """Refuse a ``regraded`` prior line that is not a safe, paired demotion; returns its ids.
+
+    ``finds`` and ``priors`` are the ``(line, object)`` pairs of the review under routing
+    (``_check_current_card``) and ``prior_text`` is the review before. A prior may be regraded
+    only on a Simple package, only when its target is a blocker graded Decision or Missing (the
+    findings line and exactly one report row agree; Safety in either source refuses; a source
+    that cannot be read refuses), and only with exactly one finding line
+    ``regraded_of: "<cycles>:<id>"`` that is MAJOR, not blocking and has an anchor, so the
+    one Medium pass can read it. Every refusal is ``E-REMEDIATE-REPEAT``.
+    """
+
+    def refuse(msg):
+        _fail("E-REMEDIATE-REPEAT", msg)
+
+    regraded = [obj["prior"] for _, obj in priors if obj.get("status") == "regraded"]
+    before = _structured(prior_text)
+    for p in regraded:
+        pre = f"regraded prior {p}: "
+        if not simple:
+            refuse(pre + "the package is not Simple")
+        line = before[0].get(p) if before is not None else None
+        rows = _row_grades(prior_text, p)
+        if (line is not None and line.get("category") in ("safety", "data-loss")) or (
+            "Blocking (Safety)" in rows
+        ):
+            refuse(pre + "its target is Safety or data-loss")
+        if line is not None and line.get("blocking") is not True:
+            refuse(pre + "its target is not a blocker of the review before")
+        if len(rows) != 1 or rows[0] is None:
+            refuse(pre + "the grade of its target is unreadable")
+        if rows[0] in ("Medium:", "Note:"):
+            if line is None:
+                refuse(pre + "the grade of its target is unreadable")
+            refuse(pre + "the sources disagree on whether its target is blocking")
+    pairs = {}
+    for _, obj in finds:
+        if "regraded_of" not in obj:
+            continue
+        fid, value = obj.get("id"), obj["regraded_of"]
+        m = _LINK_RE.match(value) if isinstance(value, str) else None
+        if m is None:
+            refuse(f'{fid}: regraded_of must be "<n>:<id>", got {value!r}')
+        if int(m.group(1)) != cycles:
+            refuse(
+                f"{fid}: regraded_of {value} names review cycle {m.group(1)}; "
+                f"expected {cycles}"
+            )
+        if m.group(2) not in regraded:
+            refuse(f"{fid}: regraded_of {value} has no regraded prior line")
+        if "repeat_of" in obj:
+            refuse(f"{fid}: a regraded_of line carries repeat_of")
+        anchor = obj.get("anchor")
+        if (
+            obj.get("severity") != "MAJOR"
+            or obj.get("blocking") is not False
+            or not isinstance(anchor, str)
+            or not anchor
+        ):
+            refuse(
+                f"{fid}: the regraded_of line must be MAJOR, not blocking, with an anchor"
+            )
+        pairs.setdefault(m.group(2), []).append(fid)
+    for p in regraded:
+        if len(pairs.get(p, [])) != 1:
+            refuse(
+                f"regraded prior {p}: needs exactly one finding line with regraded_of"
+            )
+    return regraded
+
+
 def medium_ids(package, reviews):
     """The Medium findings still open in a loop, as ``R<k>:<id>`` (read-only).
 
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index 6d945b4d3..503c9c3cc 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -1155,7 +1155,9 @@ def test_changed_sections_names_only_units_with_a_changed_line():
     new = _THREE_TASKS.replace("criterion before", "criterion after").replace(
         "- c d", "-   c    d"
     )
-    assert rm.changed_sections(_THREE_TASKS, new) == ["Task 2"]  # Task 3: whitespace only
+    assert rm.changed_sections(_THREE_TASKS, new) == [
+        "Task 2"
+    ]  # Task 3: whitespace only
     assert rm.changed_sections(_THREE_TASKS, _THREE_TASKS) == []
 
 
@@ -1167,7 +1169,9 @@ def test_changed_sections_lists_a_removed_task_and_a_global_heading():
 
 
 def test_changed_sections_ignores_only_the_front_matter_slug_line():
-    other_slug = _THREE_TASKS.replace("authLogin-20261001-063000", "authLogin-20261002-000000")
+    other_slug = _THREE_TASKS.replace(
+        "authLogin-20261001-063000", "authLogin-20261002-000000"
+    )
     assert rm.changed_sections(_THREE_TASKS, other_slug) == []
     other_depth = _THREE_TASKS.replace("depth: deep", "depth: quick")
     assert rm.changed_sections(_THREE_TASKS, other_depth) == ["preamble"]
@@ -1610,7 +1614,11 @@ def test_mark_regenerate_refuses_label_raised_to_simple(repo):
         rm.mark(pkg, supersedes=OLDER, route_name="regenerate", finding_counts=COUNTS)
     assert (pkg / "return-contract.yaml").read_bytes() == before
     # the reverse and equal labels are accepted
-    for old_label, new_label in (("simple", "complex"), ("simple", "simple"), ("complex", "complex")):
+    for old_label, new_label in (
+        ("simple", "complex"),
+        ("simple", "simple"),
+        ("complex", "complex"),
+    ):
         _set_label(old, old_label)
         _set_label(pkg, new_label)
         (pkg / "return-contract.yaml").write_bytes(before)
@@ -3558,6 +3566,146 @@ def test_repeat_older_card_block_and_grades_disagree_counts_zero():
     assert _count(_R3, before) == (0, [])
 
 
+# ------------------------------------------------ issue 1454: regraded priors (regraded_check)
+# The review before holds F1 as a blocker and, outside its block, one table row whose first
+# cell is the id; the review under routing regrades it with one MAJOR, non-blocking pair line.
+_ROW_F1 = "| F1 | Blocking (Decision): claim of F1 |\n"
+_RG_BEFORE = _card([_fl("F1")]) + "\n" + _ROW_F1
+_RG_REVIEW = _card([_fl("M1", False, regraded_of="2:F1"), _pl("F1", "regraded")])
+
+
+def _regraded(review, before=_RG_BEFORE, **kw):
+    card = rm._card(review)
+    return rm.regraded_check(
+        card[1],
+        card[2],
+        before,
+        review_label="REVIEW.md",
+        prior_label="PRIOR.md",
+        **{"simple": True, "cycles": 2, **kw},
+    )
+
+
+def _refused_regraded(review, prefix, before=_RG_BEFORE, **kw):
+    with pytest.raises(rm.RemediateError) as exc:
+        _regraded(review, before, **kw)
+    assert exc.value.code == "E-REMEDIATE-REPEAT"
+    assert exc.value.msg.startswith(prefix), exc.value.msg
+
+
+def test_regraded_check_accepts_a_paired_simple_regrade():
+    assert _regraded(_RG_REVIEW) == ["F1"]
+    # no regraded prior: nothing to check, whatever the package is
+    assert _regraded(_card([_fl("F2"), _pl("F1", "resolved")]), simple=False) == []
+
+
+def test_regraded_check_refuses_non_simple():
+    _refused_regraded(
+        _RG_REVIEW, "regraded prior F1: the package is not Simple", simple=False
+    )
+
+
+def test_regraded_check_refuses_safety_and_data_loss_target():
+    for category in ("safety", "data-loss"):
+        before = _card([_fl("F1", category=category)]) + "\n" + _ROW_F1
+        _refused_regraded(
+            _RG_REVIEW, "regraded prior F1: its target is Safety or data-loss", before
+        )
+
+
+def test_regraded_check_refuses_safety_row_with_other_category_line():
+    # the line says category other, the report row says Blocking (Safety): the row still refuses
+    before = _card([_fl("F1", category="other")]) + "\n| F1 | Blocking (Safety): x |\n"
+    _refused_regraded(
+        _RG_REVIEW, "regraded prior F1: its target is Safety or data-loss", before
+    )
+
+
+def test_regraded_check_refuses_unreadable_grade():
+    unreadable = "regraded prior F1: the grade of its target is unreadable"
+    # a blocking line that no table row names
+    _refused_regraded(_RG_REVIEW, unreadable, _card([_fl("F1", category="other")]))
+    # a line that holds the id only as a token is not a row
+    _refused_regraded(
+        _RG_REVIEW,
+        unreadable,
+        _card([_fl("F1")]) + "\n| 1 | at F1 | Blocking (Decision) |\n",
+    )
+    # two rows for one id, neither Safety
+    two = _RG_BEFORE + "| F1 | Blocking (Missing): again |\n"
+    _refused_regraded(_RG_REVIEW, unreadable, two)
+    # one row that shows no grade
+    _refused_regraded(_RG_REVIEW, unreadable, _card([_fl("F1")]) + "\n| F1 | claim |\n")
+    # a Medium row and no line to compare it with
+    _refused_regraded(_RG_REVIEW, unreadable, "# R\n\n| F1 | Medium: claim |\n")
+
+
+def test_regraded_check_refuses_a_target_that_is_not_a_blocker_or_disagrees():
+    _refused_regraded(
+        _RG_REVIEW,
+        "regraded prior F1: its target is not a blocker of the review before",
+        _card([_fl("F1", False)]) + "\n" + _ROW_F1,
+    )
+    _refused_regraded(
+        _RG_REVIEW,
+        "regraded prior F1: the sources disagree on whether its target is blocking",
+        _card([_fl("F1")]) + "\n| F1 | Note: claim |\n",
+    )
+
+
+def test_regraded_check_reads_row_prefix_when_no_block():
+    before = "# Review 1\n\n| F1 | Blocking (Decision): claim |\n"
+    assert _regraded(_RG_REVIEW, before) == ["F1"]
+    _refused_regraded(
+        _RG_REVIEW,
+        "regraded prior F1: its target is Safety or data-loss",
+        "# Review 1\n\n| F1 | Blocking (Safety): claim |\n",
+    )
+    # the first cell is the id, as an exact match: a row for F10 is not a row for F1
+    _refused_regraded(
+        _RG_REVIEW,
+        "regraded prior F1: the grade of its target is unreadable",
+        "# Review 1\n\n| F10 | Blocking (Decision): claim |\n",
+    )
+
+
+def test_regraded_check_refuses_pair_errors():
+    pair = _fl("M1", False, regraded_of="2:F1")
+    prior = _pl("F1", "regraded")
+    # missing, and two lines for one prior
+    _refused_regraded(
+        _card([prior]),
+        "regraded prior F1: needs exactly one finding line with regraded_of",
+    )
+    _refused_regraded(
+        _card([pair, _fl("M2", False, regraded_of="2:F1"), prior]),
+        "regraded prior F1: needs exactly one finding line with regraded_of",
+    )
+    # orphan: no regraded prior line carries that id
+    _refused_regraded(
+        _card([pair, _fl("M2", False, regraded_of="2:F9"), prior]),
+        "M2: regraded_of 2:F9 has no regraded prior line",
+    )
+    # wrong round
+    _refused_regraded(
+        _card([_fl("M1", False, regraded_of="3:F1"), prior]),
+        "M1: regraded_of 3:F1 names review cycle 3; expected 2",
+    )
+    # wrong grade: blocking, or not MAJOR, or no anchor
+    grade = "M1: the regraded_of line must be MAJOR, not blocking, with an anchor"
+    for bad in (
+        _fl("M1", True, regraded_of="2:F1"),
+        _fl("M1", False, regraded_of="2:F1", severity="MINOR"),
+        _fl("M1", False, regraded_of="2:F1", anchor=""),
+    ):
+        _refused_regraded(_card([bad, prior]), grade)
+    # a regraded_of line that also carries repeat_of
+    _refused_regraded(
+        _card([_fl("M1", False, regraded_of="2:F1", repeat_of="1:F1"), prior]),
+        "M1: a regraded_of line carries repeat_of",
+    )
+
+
 # ------------------------------------------------- issue 1414: the narrow state (cases a to i)

Codegraph context
index_state: fresh
checked_at: 2026-12-22T14:58:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1454
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1454
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep and Read floor plus codegraph; context only):
- regraded_check is a new function with no caller yet; Task 6 (_cmd_route) will call it. It reads only the helpers _structured, _FENCE_RE and _LINK_RE and the new _row_grades; none of them changed.
- No existing symbol changed behaviour in this task. The diff also shows ruff format reflowing a few lines of Tasks 1 to 4 (line wrapping only, no value changed); the originals at HEAD were already ruff-formatted.
- Plugin twin plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py is byte-equal.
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
