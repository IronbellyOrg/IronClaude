8fd43d298ac4417921d40b2de20d5b239e674a05
Review one task for spec compliance.

Task brief: ## Task 1: Add changed_sections() to remediate.py, record it in place and update the place golden

Covers: REQ-1454002, REQ-1454005

Source section: `./source.md` section 3.1 and 3.2, and Revision 1 (rows 2 and 3). File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; tests in `tests/skills/test_workflow_remediation.py`.

Add a pure function `changed_sections(old_text, new_text) -> list[str]` directly after `_diff_w` (lines 974-987). First remove from each text the one front-matter line that matches `^slug:\s*\S+\s*$` (the front matter is the block between the first two `---` lines); nothing else of the front matter is removed, so an edit to `depth`, `version` or `schema` still counts. Then split each text into units at lines matching `^## `. The label of a unit is `Task N` for a heading `## Task N: ...` (regex `^## (Task \d+)\b`), otherwise the heading text with surrounding space stripped; text before the first `## ` heading is the unit `preamble`; a repeated label gets `#2`, `#3`. Compare units by label with all whitespace removed from every line (the `_diff_w` rule, lines 974-977). A unit is changed when its text differs or its label exists on one side only. Return the labels of the new text in its order, then labels present only in the old text. It never raises and touches no file. The removal is needed because `prepare` rewrites the `slug:` line of every private copy (`remediate.py:519-520`) and `place` refuses any other slug (`:1019-1020`): without it a prepared copy would always report `preamble`.

In `place` (lines 990-1073), directly after the `- finding_counts:` line of `artifacts/revision-log.md` (lines 1052-1056, before the route line), append `- changed sections: <label>, <label>` or `- changed sections: none`, and add `"changed_sections": [...]` to the returned dict (line 1073). `PLACE_FILES` (lines 57-65) is not changed because no file is added. Callers of `place` are `main` (line 2045) and the tests; none reads the new key. Copy the changed `remediate.py` to `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`.

Update the golden `test_place_surgical_output_is_byte_equal_to_today` (`tests/skills/test_workflow_remediation.py:1944-1981`): its expected `artifacts/revision-log.md` text gains the line `- changed sections: preamble` directly after the `- finding_counts:` line (its fixture plan has no `## ` heading, so the body edit of `repaired_copy` sits in `preamble`).

Add five tests, each with `changed_sections` in its name so that `-k changed_sections` selects them: `test_changed_sections_names_only_units_with_a_changed_line` (three-task plan: Task 2 criterion reworded and Task 3 whitespace only give `["Task 2"]`; equal texts give `[]`), `test_changed_sections_lists_a_removed_task_and_a_global_heading` (old plan with Task 3 and new plan without it give `["Task 3"]`; an edit only under `## Constraints` gives `["Constraints"]`), `test_changed_sections_ignores_only_the_front_matter_slug_line` (a changed `slug:` alone gives `[]`; a changed `depth:` key gives `["preamble"]`), `test_place_records_changed_sections` (reuse the reserve, prepare, archive and place sequence of `test_revision_number_increments`, near line 1133, with a body edit in one task: the log line names that task) and `test_place_after_prepare_records_no_changed_sections` (reserve, prepare with no edit, archive, place: the log line is `- changed sections: none`; use `rm.prepare` directly, not `repaired_copy`, which edits the body).

Acceptance criteria:
- `uv run pytest tests/skills/test_workflow_remediation.py -k changed_sections -v` passes with the five new tests, and each of them fails on the unchanged file (the function does not exist).
- `test_place_surgical_output_is_byte_equal_to_today` passes with its edited expected text; it fails on the unedited golden once `place` writes the new line.
- After `place`, `artifacts/revision-log.md` holds one `- changed sections:` line (`Task 2` for the changed task, `none` for a prepared copy that was not edited) and the returned dict has `changed_sections`.
- `place` still writes exactly the files of `PLACE_FILES`; every other existing place test and `test_remediate_script_plugin_twin_is_byte_equal` pass.
- Only the changed hunks decide blocking: the function and the log line carry no blocking power (no route row reads them).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:990

AC ids (source order):
T1.AC1: `uv run pytest tests/skills/test_workflow_remediation.py -k changed_sections -v` passes with the five new tests, and each of them fails on the unchanged file (the function does not exist).
T1.AC2: `test_place_surgical_output_is_byte_equal_to_today` passes with its edited expected text; it fails on the unedited golden once `place` writes the new line.
T1.AC3: After `place`, `artifacts/revision-log.md` holds one `- changed sections:` line (`Task 2` for the changed task, `none` for a prepared copy that was not edited) and the returned dict has `changed_sections`.
T1.AC4: `place` still writes exactly the files of `PLACE_FILES`; every other existing place test and `test_remediate_script_plugin_twin_is_byte_equal` pass.
T1.AC5: Only the changed hunks decide blocking: the function and the log line carry no blocking power (no route row reads them).
T1.AC6: Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:990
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
Start sha: 8fd43d298ac4417921d40b2de20d5b239e674a05
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index 5b777e477..c0f94cb4a 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -987,6 +987,60 @@ def _diff_w(old_text, new_text):
     return "\n".join(out) + ("\n" if len(out) > 2 else "")
 
 
+_SLUG_LINE_RE = re.compile(r"^slug:\s*\S+\s*$")
+_TASK_LABEL_RE = re.compile(r"^## (Task \d+)\b")
+
+
+def _sections(text):
+    """``(labels in order, {label: normalised lines})`` of a plan, split at ``^## `` lines.
+
+    Only the front-matter ``slug:`` line is dropped first: ``prepare`` rewrites it in every
+    private copy, so keeping it would report ``preamble`` for an unedited copy. Every other
+    front-matter key still counts. Text before the first ``## `` heading is ``preamble``; a
+    repeated label gets ``#2``, ``#3``.
+    """
+    lines = text.split("\n")
+    if lines and lines[0] == "---":
+        end = next((i for i in range(1, len(lines)) if lines[i] == "---"), None)
+        if end is not None:
+            for i in range(1, end):
+                if _SLUG_LINE_RE.match(lines[i]):
+                    del lines[i]
+                    break
+    labels, units, seen = ["preamble"], {"preamble": []}, {"preamble": 1}
+    current = "preamble"
+    for line in lines:
+        if line.startswith("## "):
+            m = _TASK_LABEL_RE.match(line)
+            label = m.group(1) if m else line[3:].strip()
+            seen[label] = seen.get(label, 0) + 1
+            if seen[label] > 1:
+                label = f"{label}#{seen[label]}"
+            labels.append(label)
+            units[label] = []
+            current = label
+        units[current].append("".join(line.split()))
+    return labels, units
+
+
+def changed_sections(old_text, new_text):
+    """Labels of the plan units whose text differs between two plan texts.
+
+    Pure: no file access. A unit is changed when its lines differ with all whitespace
+    removed (the ``_diff_w`` rule) or its label exists on one side only. The labels of the
+    new text come first, in its order, then the labels only the old text has. ``[]`` means
+    no unit changed.
+    """
+    old_labels, old_units = _sections(old_text)
+    new_labels, new_units = _sections(new_text)
+    changed = [
+        label
+        for label in new_labels
+        if label not in old_units or old_units[label] != new_units[label]
+    ]
+    return changed + [label for label in old_labels if label not in new_units]
+
+
 def place(root, old_id, new_id, copy_dir, finding_counts, review, route="surgical"):
     _check_id(old_id, "--old-id")
     _check_id(new_id, "--new-id")
@@ -1019,6 +1073,7 @@ def place(root, old_id, new_id, copy_dir, finding_counts, review, route="surgica
     if not re.search(rf"^slug: {re.escape(new_id)}\s*$", new_text, re.M):
         _fail("E-REMEDIATE-SOURCE", f"{new_plan} slug is not {new_id}")
     old_text = old_plan.read_text(encoding="utf-8")
+    changed = changed_sections(old_text, new_text)
     src_text = old_source.read_text(encoding="utf-8")
     n = len(re.findall(r"^## Revision \d+", src_text, re.M)) + 1
     fixmap = copy / "fixmap.md"
@@ -1052,7 +1107,9 @@ def place(root, old_id, new_id, copy_dir, finding_counts, review, route="surgica
     log = (
         f"# Revision {n} log\n\n- old package: {old_id}\n- new package: {new_id}\n"
         f"- old plan sha256: {_sha(old_plan)}\n- review report: {rev}\n"
-        f"- finding_counts: {counts}\n" + route_lines
+        f"- finding_counts: {counts}\n"
+        f"- changed sections: {', '.join(changed) if changed else 'none'}\n"
+        + route_lines
     )
     if fix_text:
         log += "\n## Fix map\n\n" + fix_text + ("" if fix_text.endswith("\n") else "\n")
@@ -1070,7 +1127,7 @@ def place(root, old_id, new_id, copy_dir, finding_counts, review, route="surgica
             "medium_pass: used\n" if route == "medium" or carried["medium_pass"] else ""
         ),
     )
-    return {"status": "placed", "path": str(leaf)}
+    return {"status": "placed", "path": str(leaf), "changed_sections": changed}
 
 
 def release(root, new_id):
diff --git a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index 5b777e477..c0f94cb4a 100644
--- a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -987,6 +987,60 @@ def _diff_w(old_text, new_text):
     return "\n".join(out) + ("\n" if len(out) > 2 else "")
 
 
+_SLUG_LINE_RE = re.compile(r"^slug:\s*\S+\s*$")
+_TASK_LABEL_RE = re.compile(r"^## (Task \d+)\b")
+
+
+def _sections(text):
+    """``(labels in order, {label: normalised lines})`` of a plan, split at ``^## `` lines.
+
+    Only the front-matter ``slug:`` line is dropped first: ``prepare`` rewrites it in every
+    private copy, so keeping it would report ``preamble`` for an unedited copy. Every other
+    front-matter key still counts. Text before the first ``## `` heading is ``preamble``; a
+    repeated label gets ``#2``, ``#3``.
+    """
+    lines = text.split("\n")
+    if lines and lines[0] == "---":
+        end = next((i for i in range(1, len(lines)) if lines[i] == "---"), None)
+        if end is not None:
+            for i in range(1, end):
+                if _SLUG_LINE_RE.match(lines[i]):
+                    del lines[i]
+                    break
+    labels, units, seen = ["preamble"], {"preamble": []}, {"preamble": 1}
+    current = "preamble"
+    for line in lines:
+        if line.startswith("## "):
+            m = _TASK_LABEL_RE.match(line)
+            label = m.group(1) if m else line[3:].strip()
+            seen[label] = seen.get(label, 0) + 1
+            if seen[label] > 1:
+                label = f"{label}#{seen[label]}"
+            labels.append(label)
+            units[label] = []
+            current = label
+        units[current].append("".join(line.split()))
+    return labels, units
+
+
+def changed_sections(old_text, new_text):
+    """Labels of the plan units whose text differs between two plan texts.
+
+    Pure: no file access. A unit is changed when its lines differ with all whitespace
+    removed (the ``_diff_w`` rule) or its label exists on one side only. The labels of the
+    new text come first, in its order, then the labels only the old text has. ``[]`` means
+    no unit changed.
+    """
+    old_labels, old_units = _sections(old_text)
+    new_labels, new_units = _sections(new_text)
+    changed = [
+        label
+        for label in new_labels
+        if label not in old_units or old_units[label] != new_units[label]
+    ]
+    return changed + [label for label in old_labels if label not in new_units]
+
+
 def place(root, old_id, new_id, copy_dir, finding_counts, review, route="surgical"):
     _check_id(old_id, "--old-id")
     _check_id(new_id, "--new-id")
@@ -1019,6 +1073,7 @@ def place(root, old_id, new_id, copy_dir, finding_counts, review, route="surgica
     if not re.search(rf"^slug: {re.escape(new_id)}\s*$", new_text, re.M):
         _fail("E-REMEDIATE-SOURCE", f"{new_plan} slug is not {new_id}")
     old_text = old_plan.read_text(encoding="utf-8")
+    changed = changed_sections(old_text, new_text)
     src_text = old_source.read_text(encoding="utf-8")
     n = len(re.findall(r"^## Revision \d+", src_text, re.M)) + 1
     fixmap = copy / "fixmap.md"
@@ -1052,7 +1107,9 @@ def place(root, old_id, new_id, copy_dir, finding_counts, review, route="surgica
     log = (
         f"# Revision {n} log\n\n- old package: {old_id}\n- new package: {new_id}\n"
         f"- old plan sha256: {_sha(old_plan)}\n- review report: {rev}\n"
-        f"- finding_counts: {counts}\n" + route_lines
+        f"- finding_counts: {counts}\n"
+        f"- changed sections: {', '.join(changed) if changed else 'none'}\n"
+        + route_lines
     )
     if fix_text:
         log += "\n## Fix map\n\n" + fix_text + ("" if fix_text.endswith("\n") else "\n")
@@ -1070,7 +1127,7 @@ def place(root, old_id, new_id, copy_dir, finding_counts, review, route="surgica
             "medium_pass: used\n" if route == "medium" or carried["medium_pass"] else ""
         ),
     )
-    return {"status": "placed", "path": str(leaf)}
+    return {"status": "placed", "path": str(leaf), "changed_sections": changed}
 
 
 def release(root, new_id):
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index d1111bc0b..b538df25d 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -1142,6 +1142,66 @@ def test_revision_number_increments(repo, tmp_path):
     )
 
 
+_THREE_TASKS = (
+    "---\nschema: workflow-plan/1.2\nslug: TASK-WF-authLogin-20261001-063000\n"
+    "depth: deep\n---\n# Demo\n\nGoal: x\n\n## Constraints\n\n- keep it small\n\n"
+    "## Task 1: First\n\nAcceptance criteria:\n- a\n\n"
+    "## Task 2: Second\n\nAcceptance criteria:\n- criterion before\n\n"
+    "## Task 3: Third\n\nAcceptance criteria:\n- c d\n"
+)
+
+
+def test_changed_sections_names_only_units_with_a_changed_line():
+    new = _THREE_TASKS.replace("criterion before", "criterion after").replace(
+        "- c d", "-   c    d"
+    )
+    assert rm.changed_sections(_THREE_TASKS, new) == ["Task 2"]  # Task 3: whitespace only
+    assert rm.changed_sections(_THREE_TASKS, _THREE_TASKS) == []
+
+
+def test_changed_sections_lists_a_removed_task_and_a_global_heading():
+    without_task_3 = _THREE_TASKS.split("## Task 3:")[0].rstrip("\n") + "\n"
+    assert rm.changed_sections(_THREE_TASKS, without_task_3) == ["Task 3"]
+    edited = _THREE_TASKS.replace("keep it small", "keep it tiny")
+    assert rm.changed_sections(_THREE_TASKS, edited) == ["Constraints"]
+
+
+def test_changed_sections_ignores_only_the_front_matter_slug_line():
+    other_slug = _THREE_TASKS.replace("authLogin-20261001-063000", "authLogin-20261002-000000")
+    assert rm.changed_sections(_THREE_TASKS, other_slug) == []
+    other_depth = _THREE_TASKS.replace("depth: deep", "depth: quick")
+    assert rm.changed_sections(_THREE_TASKS, other_depth) == ["preamble"]
+
+
+def test_place_records_changed_sections(repo, tmp_path):
+    pkg = make_pkg(repo)
+    (pkg / f"{OLD}.md").write_text(_THREE_TASKS)
+    new = rm.reserve(repo, OLD, now=STAMP)
+    info = rm.prepare(repo, OLD, new)
+    copy = Path(info["copy_dir"])
+    f = copy / f"{new}.md"
+    f.write_text(f.read_text().replace("criterion before", "criterion after"))
+    rm.archive(repo, pkg, new)
+    out = rm.place(repo, OLD, new, str(copy), COUNTS, str(review_file(tmp_path)))
+    assert out["changed_sections"] == ["Task 2"]
+    log = (repo / ".dev/tasks/to-do" / new / "artifacts/revision-log.md").read_text()
+    assert log.count("- changed sections:") == 1
+    assert "- changed sections: Task 2\n" in log
+
+
+def test_place_after_prepare_records_no_changed_sections(repo, tmp_path):
+    # prepare rewrites the front-matter slug line of every copy; an unedited copy is still "none"
+    pkg = make_pkg(repo)
+    (pkg / f"{OLD}.md").write_text(_THREE_TASKS)
+    new = rm.reserve(repo, OLD, now=STAMP)
+    copy = Path(rm.prepare(repo, OLD, new)["copy_dir"])
+    rm.archive(repo, pkg, new)
+    out = rm.place(repo, OLD, new, str(copy), COUNTS, str(review_file(tmp_path)))
+    assert out["changed_sections"] == []
+    log = (repo / ".dev/tasks/to-do" / new / "artifacts/revision-log.md").read_text()
+    assert "- changed sections: none\n" in log
+
+
 def test_archive_none_appends_one_unrecorded_line(repo):
     pkg = make_pkg(repo)
     rm.archive(repo, pkg, "none")
@@ -1975,7 +2035,7 @@ def test_place_surgical_output_is_byte_equal_to_today(repo, tmp_path):
         "artifacts/revision-log.md": (
             f"# Revision 1 log\n\n- old package: {OLD}\n- new package: {new}\n"
             f"- old plan sha256: {_GOLDEN_OLD_SHA}\n- review report: {review}\n"
-            f"- finding_counts: {COUNTS}\n\n## Fix map\n\n{_FIXMAP}"
+            f"- finding_counts: {COUNTS}\n- changed sections: preamble\n\n## Fix map\n\n{_FIXMAP}"
         ),
     }
     assert got == expected

Codegraph context
index_state: fresh
checked_at: 2026-12-22T14:58:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1454
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1454
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of changed symbols (codegraph fresh; call sites confirmed by Grep and Read, context only):
- place (src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py): one caller, main (the `place` subcommand lambda, remediate.py:2102); it prints the returned dict through the JSON helper and reads no key. Tests that call place: tests/skills/test_workflow_remediation.py. Not in the touched set: none needing an edit.
- changed_sections: new function; its only caller is place.
- Plugin twin plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py is in the touched set.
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
