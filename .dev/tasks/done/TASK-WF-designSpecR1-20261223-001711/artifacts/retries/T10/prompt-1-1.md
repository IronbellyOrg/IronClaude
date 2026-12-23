ef9c96424d6c6d9818c0b7fcd35eb4fdaf9f9430
Review one task for spec compliance.

Task brief: 
## Task 10: Add the brainstorm milestone measure for the spec stage

Depends on: Task 7

In `src/superclaude/contracts/progress.py` add `spec_milestones(present)` and in `src/superclaude/cli/sweep/probes.py` bind one brainstorm folder per worktree and read only names, as in sections 3.3 and 4.1 of `./source.md`. The four milestones are the artifacts the brainstorm protocol writes: `seed-brief.md`, at least one regular file inside `enrichment/`, `merged-requirements.md`, and `return-contract.yaml` (see the output artifacts of `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`). The folder binds to a worktree through that worktree's changed paths, then through an explicit `issue-<N>-` part of the folder name, never through the lexically greatest name; several matches or none give unknown. Stated default: an earlier milestone that is missing while a later one is present shows `missing` and is not counted; the count carries `basis: artifact-presence`; other specification routes show unknown sub-progress. The row for such a worktree reads `stage 1 of 3` with the milestone count, never a percent of effort.

Covers: REQ-1099002

Acceptance criteria:
- T10.AC1: A fixture brainstorm folder with all four artifacts gives 4 of 4 milestones; with `seed-brief.md` and `merged-requirements.md` but no `enrichment/` file it gives 2 of 4 and the enrichment step reads `missing`; with two folders matching the same issue number the result is unknown.
- T10.AC2: A worktree bound to a brainstorm folder with 2 of 4 milestones and no package gets stage index 1 of 3 and basis `artifact-presence`, and it is active under the rule of Task 7 (a bound spec run whose four milestones are not all present); a worktree whose brainstorm folder holds all four milestones and no package is finished-or-idle; the first is counted in `activeWorktrees` and the project sums, the second in `finishedOrIdleWorktrees`.
- T10.AC3: No brainstorm file content is read: the wrapped-`open` test of Task 8 sees only directory listings and regular-file checks for this folder.
- T10.AC4: Start state: none, launch path unchanged: src/superclaude/cli/sweep/module.py:406
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: ef9c96424d6c6d9818c0b7fcd35eb4fdaf9f9430
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 0de5d8e7b..018e83e88 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -12,6 +12,7 @@ the one allowlisted ``gh pr list`` read of the open pull request source (``pr_so
 from __future__ import annotations
 
 import hashlib
+import itertools
 import json
 import os
 import re
@@ -1540,6 +1541,85 @@ def _measure_bound(
     return facts, retries, changed_at
 
 
+BRAINSTORM_LIST_LIMIT = (
+    1000  # entries of one folder looked at, so a huge folder stays cheap
+)
+_BRAINSTORM_FILES = {
+    "seed-brief": "seed-brief.md",
+    "merged-requirements": "merged-requirements.md",
+    "return-contract": CONTRACT_FILE,
+}
+
+
+def _brainstorm_changed(changed: tuple[str, ...]) -> set[str]:
+    """Names of the brainstorm folders that a changed path lies inside."""
+    names = set()
+    for text in changed:
+        parts = text.split("/")
+        if (
+            len(parts) >= 3
+            and parts[0] == ".dev"
+            and parts[1] == "brainstorms"
+            and parts[2] not in ("", ".", "..")
+        ):
+            names.add(parts[2])
+    return names
+
+
+def _brainstorm_by_issue(root: Path, issue: int | None) -> set[str]:
+    """Names of the brainstorm folders whose name holds ``issue-<N>-`` (``(^|-)issue-<N>-``)."""
+    if issue is None:
+        return set()
+    pattern = re.compile(rf"(?:^|-)issue-{issue}-")
+    try:
+        with os.scandir(root / ".dev" / "brainstorms") as scan:
+            return {
+                e.name
+                for e in scan
+                if pattern.search(e.name) and e.is_dir(follow_symlinks=False)
+            }
+    except OSError:
+        return set()  # no folder, or one that cannot be listed: no evidence from it
+
+
+def _read_brainstorm(
+    root: Path, issue: int | None, changed: tuple[str, ...]
+) -> tuple[dict[str, bool] | None, bool]:
+    """``(milestones present, ambiguous)`` of the one brainstorm folder bound to a worktree.
+
+    The folder binds through the worktree's changed paths first, then through an explicit
+    ``issue-<N>-`` part of a folder name; never through the greatest name. Several matches give
+    ``ambiguous``; none give ``(None, False)``. Only names are read: a directory listing, plus
+    a regular-file check on each artifact and on one file inside ``enrichment/``. No file is
+    opened, so no content is read.
+    """
+    names = _brainstorm_changed(changed) or _brainstorm_by_issue(root, issue)
+    if not names:
+        return None, False
+    if len(names) > 1:
+        return None, True
+    folder = root / ".dev" / "brainstorms" / next(iter(names))
+    present = {name: False for name in progress_contract.SPEC_MILESTONES}
+    try:
+        _check_inside(folder, root)
+        with os.scandir(folder) as scan:
+            for count, entry in enumerate(scan):
+                if count >= BRAINSTORM_LIST_LIMIT:
+                    break
+                for milestone, file_name in _BRAINSTORM_FILES.items():
+                    if entry.name == file_name and entry.is_file(follow_symlinks=False):
+                        present[milestone] = True
+                if entry.name == "enrichment" and entry.is_dir(follow_symlinks=False):
+                    with os.scandir(entry.path) as inner:
+                        present["enrichment"] = any(
+                            e.is_file(follow_symlinks=False)
+                            for e in itertools.islice(inner, BRAINSTORM_LIST_LIMIT)
+                        )
+    except (ReadFailed, OSError):
+        return None, True  # a folder that cannot be listed is unknown, not empty
+    return present, False
+
+
 def _read_stage(root: Path, issue: int | None) -> tuple[str | None, str | None]:
     """``(word, reason)`` of ``.dev/issues/<N>/stage.md``, else ``stage.done``.
 
@@ -1696,23 +1776,32 @@ def read_progress_inputs(
             ):
                 changed_at = package_changed
         word, stage_reason = _read_stage(path, issue)
-        index, reason = progress_contract.stage_for(word, facts, None)
+        spec_present, spec_ambiguous = _read_brainstorm(path, issue, changed)
+        spec = progress_contract.spec_milestones(spec_present)
+        index, reason = progress_contract.stage_for(word, facts, spec)
         reason = stage_reason or reason
         unfinished = [
             f
             for f in facts
             if f.state == "ok" and f.phase not in ("complete", "archived")
         ]
-        ambiguous = locator_ambiguous or any(f.state != "ok" for f in facts)
-        if unfinished:
+        ambiguous = (
+            locator_ambiguous or spec_ambiguous or any(f.state != "ok" for f in facts)
+        )
+        if unfinished or (spec is not None and spec[0] < spec[1]):
             active: bool | None = True
         elif ambiguous or stage_reason:
             active = None
-        elif facts or finished_evidence or word is not None:
+        elif facts or finished_evidence or word is not None or spec is not None:
             active = False
         else:
             active, reason = None, "no-evidence"
-        basis = "ledger+plan" if facts else ("stage-file" if word else "none")
+        if facts:
+            basis = "ledger+plan"
+        elif spec is not None:
+            basis = "artifact-presence"
+        else:
+            basis = "stage-file" if word else "none"
         return progress_contract.WorktreeFacts(
             worktree_key=key,
             label=label,
@@ -1722,7 +1811,7 @@ def read_progress_inputs(
             basis=basis,
             retries=retries,
             last_change_at=changed_at,
-            steps=(),
+            steps=progress_contract.spec_steps(spec_present),
             packages=tuple(facts),
             main_checkout=main,
             reason=reason,
diff --git a/src/superclaude/contracts/progress.py b/src/superclaude/contracts/progress.py
index b97f2cebe..fea3c6faa 100644
--- a/src/superclaude/contracts/progress.py
+++ b/src/superclaude/contracts/progress.py
@@ -16,6 +16,7 @@ from __future__ import annotations
 import hashlib
 import json
 import re
+from collections.abc import Mapping
 from dataclasses import dataclass
 from pathlib import Path
 
@@ -461,6 +462,49 @@ UNKNOWN_REASONS = (
     "git-filter-blocked",
 )
 STAGE_OF = 3
+
+# The four artifacts a brainstorm run writes, in the order the protocol writes them (the
+# brainstorm skill's output list). ``enrichment`` stands for "one regular file in enrichment/".
+SPEC_MILESTONES = (
+    "seed-brief",
+    "enrichment",
+    "merged-requirements",
+    "return-contract",
+)
+
+
+def spec_milestones(present: Mapping[str, bool] | None) -> tuple[int, int] | None:
+    """``(milestones present, 4)`` for a bound brainstorm run; None when there is no run.
+
+    ``present`` maps each name of ``SPEC_MILESTONES`` to whether its artifact exists (a name
+    left out counts as absent). The count is artifact presence, never a percent of effort: a
+    milestone that is missing is not counted even when a later one exists. Only the brainstorm
+    route has this measure; any other specification route passes None (unknown sub-progress).
+    """
+    if present is None:
+        return None
+    return sum(1 for name in SPEC_MILESTONES if present.get(name)), len(SPEC_MILESTONES)
+
+
+def spec_steps(present: Mapping[str, bool] | None) -> tuple[tuple[str, str], ...]:
+    """The four ``(name, state)`` steps of a brainstorm run, or none for an unknown run.
+
+    ``present`` when the artifact exists; ``missing`` when it does not but a later milestone
+    does (an earlier step was skipped); ``absent`` when it is not there yet.
+    """
+    if present is None:
+        return ()
+    later = False
+    states: list[tuple[str, str]] = []
+    for name in reversed(SPEC_MILESTONES):
+        if present.get(name):
+            later = True
+            states.append((name, "present"))
+        else:
+            states.append((name, "missing" if later else "absent"))
+    return tuple(reversed(states))
+
+
 _SPEC_WORDS = ("research", "spec")
 _PLAN_WORDS = ("plan", "implement", "debug")
 
diff --git a/src/superclaude/contracts/progress.schema.json b/src/superclaude/contracts/progress.schema.json
index bc4a2936b..22f853f7e 100644
--- a/src/superclaude/contracts/progress.schema.json
+++ b/src/superclaude/contracts/progress.schema.json
@@ -86,7 +86,7 @@
               "required": ["name", "state"],
               "properties": {
                 "name": {"type": "string"},
-                "state": {"enum": ["present", "absent"]}
+                "state": {"enum": ["present", "absent", "missing"]}
               }
             }
           },
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index fbd146fc4..4f9ea8215 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -36,6 +36,7 @@ import pytest
 from superclaude.cli.sweep import probes, report
 from superclaude.cli.sweep.classify import classify_all
 from superclaude.cli.sweep.models import WC4_KEYS, SourceCoverage, SweepContext
+from superclaude.contracts import progress as progress_contract
 
 REPO = Path(__file__).resolve().parents[2]
 SWEEP_DIR = REPO / "src" / "superclaude" / "cli" / "sweep"
@@ -5126,3 +5127,221 @@ def test_the_progress_reads_are_bounded_regular_files_that_never_follow_a_link(
         probes._read_head(outside, root, 4096)  # not inside the worktree root
     with pytest.raises(FileNotFoundError):
         probes._read_head(root / "missing.md", root, 4096)
+
+
+# --- The brainstorm milestones of the spec stage (issue 1099, Task 10) ---------------------
+
+
+def _brainstorm(
+    root: Path,
+    name: str,
+    *,
+    seed: bool = False,
+    merged: bool = False,
+    contract: bool = False,
+    enrichment: str | None = None,
+) -> Path:
+    """A brainstorm folder; ``enrichment`` is ``"file"``, ``"link"``, ``"empty"`` or None."""
+    folder = root / ".dev" / "brainstorms" / name
+    folder.mkdir(parents=True)
+    for flag, file_name in (
+        (seed, "seed-brief.md"),
+        (merged, "merged-requirements.md"),
+        (contract, "return-contract.yaml"),
+    ):
+        if flag:
+            (folder / file_name).write_text("x\n", encoding="utf-8")
+    if enrichment is not None:
+        inner = folder / "enrichment"
+        inner.mkdir()
+        if enrichment == "file":
+            (inner / "codebase-context.md").write_text("x\n", encoding="utf-8")
+        elif enrichment == "link":
+            (inner / "link.md").symlink_to(folder)
+    return folder
+
+
+FOUR = {"seed": True, "merged": True, "contract": True, "enrichment": "file"}
+TWO = {"seed": True, "merged": True}  # no enrichment file
+BRAIN = "20261223-issue-9-demo"
+
+
+def _states(facts) -> dict[str, str]:
+    return dict(facts.steps)
+
+
+def test_a_folder_with_all_four_artifacts_gives_four_of_four(
+    tmp_path, patch_git, clock
+):
+    root = _linked_worktree(tmp_path, "wt")
+    _brainstorm(root, BRAIN, **FOUR)
+
+    facts = _read_state(
+        patch_git, root, "issue-9", (f".dev/brainstorms/{BRAIN}/seed-brief.md",), clock
+    ).progress
+
+    assert progress_contract.spec_milestones(dict(_present(facts))) == (4, 4)
+    assert set(_states(facts).values()) == {"present"}
+
+
+def _present(facts):
+    return [(name, state == "present") for name, state in facts.steps]
+
+
+def test_two_of_four_without_an_enrichment_file_reads_missing_and_is_active_stage_one(
+    tmp_path, patch_git, clock
+):
+    root = _linked_worktree(tmp_path, "wt")
+    _brainstorm(root, BRAIN, **TWO)
+
+    facts = _read_state(
+        patch_git, root, "issue-9", (f".dev/brainstorms/{BRAIN}/seed-brief.md",), clock
+    ).progress
+
+    assert progress_contract.spec_milestones(dict(_present(facts))) == (2, 4)
+    assert _states(facts) == {
+        "seed-brief": "present",
+        "enrichment": "missing",
+        "merged-requirements": "present",
+        "return-contract": "absent",
+    }
+    assert (facts.stage_index, facts.basis, facts.active) == (
+        1,
+        "artifact-presence",
+        True,
+    )
+    assert facts.packages == ()
+    doc = progress_contract.build_document(
+        [facts],
+        producer={"name": "t", "version": "t"},
+        project_key="p",
+        observed_at="2026-12-23T00:00:00Z",
+        generated_at="2026-12-23T00:00:01Z",
+        discovered=1,
+        unreadable=0,
+    )
+    assert doc["project"]["activeWorktrees"] == 1  # counted as active
+    assert doc["project"]["finishedOrIdleWorktrees"] == 0
+    assert (
+        doc["project"]["tasks"]["total"] == 0
+    )  # no package: the sums stay as they were
+    assert progress_contract.validate_document(doc) == []
+
+
+def test_a_finished_spec_run_without_a_package_is_finished_or_idle(
+    tmp_path, patch_git, clock
+):
+    root = _linked_worktree(tmp_path, "wt")
+    _brainstorm(root, BRAIN, **FOUR)
+
+    facts = _read_state(
+        patch_git,
+        root,
+        "issue-9",
+        (f".dev/brainstorms/{BRAIN}/merged-requirements.md",),
+        clock,
+    ).progress
+
+    assert (facts.active, facts.stage_index, facts.basis) == (
+        False,
+        1,
+        "artifact-presence",
+    )
+    doc = progress_contract.build_document(
+        [facts],
+        producer={"name": "t", "version": "t"},
+        project_key="p",
+        observed_at="2026-12-23T00:00:00Z",
+        generated_at="2026-12-23T00:00:01Z",
+        discovered=1,
+        unreadable=0,
+    )
+    assert doc["project"]["activeWorktrees"] == 0
+    assert doc["project"]["finishedOrIdleWorktrees"] == 1
+
+
+@pytest.mark.parametrize("kind", ["empty", "link"])
+def test_an_enrichment_folder_without_a_regular_file_does_not_count(
+    tmp_path, patch_git, clock, kind
+):
+    root = _linked_worktree(tmp_path, "wt")
+    _brainstorm(root, BRAIN, seed=True, merged=True, enrichment=kind)
+
+    facts = _read_state(
+        patch_git, root, "issue-9", (f".dev/brainstorms/{BRAIN}/seed-brief.md",), clock
+    ).progress
+
+    assert _states(facts)["enrichment"] == "missing"
+
+
+def test_two_folders_for_the_same_issue_number_are_unknown(tmp_path, patch_git, clock):
+    root = _linked_worktree(tmp_path, "wt")
+    _brainstorm(root, "20261201-issue-9-first", **FOUR)
+    _brainstorm(root, "20261223-issue-9-second", **TWO)
+
+    facts = _read_state(patch_git, root, "issue-9", (), clock).progress
+
+    assert facts.steps == () and facts.stage_index is None
+    assert facts.active is None  # ambiguous evidence: unknown, never the greatest name
+
+
+def test_two_changed_folders_are_unknown_too(tmp_path, patch_git, clock):
+    root = _linked_worktree(tmp_path, "wt")
+    _brainstorm(root, "a-one", **TWO)
+    _brainstorm(root, "b-two", **FOUR)
+
+    facts = _read_state(
+        patch_git,
+        root,
+        "main",
+        (
+            ".dev/brainstorms/a-one/seed-brief.md",
+            ".dev/brainstorms/b-two/seed-brief.md",
+        ),
+        clock,
+    ).progress
+
+    assert facts.steps == () and facts.active is None
+
+
+def test_one_name_match_binds_and_a_greater_name_for_another_issue_is_ignored(
+    tmp_path, patch_git, clock
+):
+    root = _linked_worktree(tmp_path, "wt")
+    _brainstorm(root, "20261201-issue-9-mine", **TWO)
+    _brainstorm(root, "20269999-issue-19-greater", **FOUR)  # not issue 9: "issue-19-"
+
+    facts = _read_state(patch_git, root, "issue-9", (), clock).progress
+
+    assert progress_contract.spec_milestones(dict(_present(facts))) == (2, 4)
+    assert facts.active is True
+
+
+def test_no_matching_folder_and_no_other_evidence_is_no_evidence(
+    tmp_path, patch_git, clock
+):
+    root = _linked_worktree(tmp_path, "wt")
+    _brainstorm(root, "20261201-issue-5-other", **FOUR)
+
+    facts = _read_state(patch_git, root, "issue-9", (), clock).progress
+
+    assert (facts.active, facts.reason, facts.steps) == (None, "no-evidence", ())
+
+
+def test_a_bound_package_decides_the_stage_before_a_spec_run(
+    tmp_path, patch_git, clock
+):
+    root = _linked_worktree(tmp_path, "wt")
+    _brainstorm(root, BRAIN, **TWO)
+    _package_in(root, "TASK-WF-pkg-20261223-000001", ledger_body=_start("1"))
+
+    facts = _read_state(
+        patch_git,
+        root,
+        "issue-9",
+        (".dev/tasks/to-do/TASK-WF-pkg-20261223-000001/progress.md",),
+        clock,
+    ).progress
+
+    assert (facts.stage_index, facts.basis, facts.active) == (2, "ledger+plan", True)
+    assert _states(facts)["enrichment"] == "missing"  # the milestones are still shown
diff --git a/tests/sweep/test_readonly.py b/tests/sweep/test_readonly.py
index 6f437930d..3c980f5ce 100644
--- a/tests/sweep/test_readonly.py
+++ b/tests/sweep/test_readonly.py
@@ -761,6 +761,9 @@ INPUT_ALLOWLIST = (
     re.compile(r"\.dev/tasks/(?:to-do|done)"),
     re.compile(rf"\.dev/tasks/to-do/[^/]+/{_PACKAGE_FILES}"),
     re.compile(r"\.dev/issues/[0-9]+/stage\.(?:md|done)"),
+    # directory listings only: the names in one brainstorm folder and in its enrichment/
+    # (``test_the_brainstorm_folder_is_listed_never_opened`` shows no file there is opened)
+    re.compile(r"\.dev/brainstorms(?:/[^/]+(?:/enrichment)?)?"),
 )
 
 
@@ -801,7 +804,9 @@ def _managed_package_files(root: Path, package_id: str, summary: str | None) ->
     (folder / "progress.md").write_text(header + pin, encoding="utf-8")
 
 
-def _read_with_spies(sweep_root, patch_git, monkeypatch, *, packages=105, probe=None):
+def _read_with_spies(
+    sweep_root, patch_git, monkeypatch, *, packages=105, probe=None, opened=None
+):
     """Run ``read_worktree`` over a worktree with ``packages`` to-do packages (one ties to
     issue 7 through its summary line); return ``(snapshot diff, touched paths, state)``."""
     import builtins
@@ -824,6 +829,8 @@ def _read_with_spies(sweep_root, patch_git, monkeypatch, *, packages=105, probe=
 
     def spy_open(file, *args, **kwargs):
         touched.append(str(file))
+        if opened is not None:
+            opened.append(str(file))
         return real_open(file, *args, **kwargs)
 
     def spy_scandir(path="."):
@@ -898,3 +905,28 @@ def test_a_read_outside_the_root_or_off_the_allowlist_fails_the_path_check(
     assert str(outside) in off and str(inside_off_list) in off
     with pytest.raises(AssertionError):
         assert off == []
+
+
+def test_the_brainstorm_folder_is_listed_never_opened(
+    sweep_root, patch_git, monkeypatch
+):
+    folder = sweep_root.root / ".dev" / "brainstorms" / "20261223-issue-7-demo"
+    (folder / "enrichment").mkdir(parents=True)
+    for name in ("seed-brief.md", "merged-requirements.md", "return-contract.yaml"):
+        (folder / name).write_text("never read\n", encoding="utf-8")
+    (folder / "enrichment" / "codebase-context.md").write_text(
+        "never read\n", encoding="utf-8"
+    )
+    opened: list[str] = []
+
+    changes, touched, state = _read_with_spies(
+        sweep_root, patch_git, monkeypatch, packages=3, opened=opened
+    )
+
+    assert changes == (set(), set(), set())
+    assert _off_allowlist(sweep_root.root, touched) == []
+    assert [t for t in opened if "brainstorms" in t] == []  # names and file checks only
+    # the folder was listed (the by-issue binding, then its enrichment/) and counted
+    listed = {Path(t).name for t in touched if "brainstorms" in t}
+    assert {"brainstorms", "20261223-issue-7-demo", "enrichment"} <= listed
+    assert {s for _, s in state.progress.steps} == {"present"}
diff --git a/tests/test_progress.py b/tests/test_progress.py
index eeb0664d0..5bbac956e 100644
--- a/tests/test_progress.py
+++ b/tests/test_progress.py
@@ -1055,6 +1055,8 @@ INPUT_ALLOWLIST = (
         r"\.dev/tasks/to-do/[^/]+/(?:[^/]+\.md|source\.md|return-contract\.yaml|progress\.md)"
     ),
     re.compile(r"\.dev/issues/[0-9]+/stage\.(?:md|done)"),
+    # directory listings only: the names in one brainstorm folder and in its enrichment/
+    re.compile(r"\.dev/brainstorms(?:/[^/]+(?:/enrichment)?)?"),
 )
 
 
@@ -1101,3 +1103,63 @@ def test_producer_imports_nothing_from_cli_skills_or_the_observer() -> None:
         assert not re.match(r"superclaude\.(cli|skills)", name), name
         assert "archive_workspace" not in name and "unattended_report" not in name, name
         assert "observe" not in name and "sweep" not in name, name
+
+
+def test_spec_milestones_count_artifact_presence_and_mark_a_skipped_step_missing() -> (
+    None
+):
+    names = progress.SPEC_MILESTONES
+    assert names == (
+        "seed-brief",
+        "enrichment",
+        "merged-requirements",
+        "return-contract",
+    )
+    full = dict.fromkeys(names, True)
+    assert progress.spec_milestones(full) == (4, 4)
+    assert {s for _, s in progress.spec_steps(full)} == {"present"}
+
+    two = {"seed-brief": True, "merged-requirements": True}  # no enrichment file
+    assert progress.spec_milestones(two) == (2, 4)
+    assert progress.spec_steps(two) == (
+        ("seed-brief", "present"),
+        ("enrichment", "missing"),  # earlier than a present one: skipped, not counted
+        ("merged-requirements", "present"),
+        ("return-contract", "absent"),  # not written yet
+    )
+
+    assert progress.spec_milestones({}) == (0, 4)
+    assert {s for _, s in progress.spec_steps({})} == {"absent"}
+    assert progress.spec_milestones(None) is None  # another route: unknown sub-progress
+    assert progress.spec_steps(None) == ()
+
+
+def test_a_spec_row_reads_stage_one_of_three_and_validates_against_the_schema() -> None:
+    present = {"seed-brief": True, "merged-requirements": True}
+    spec = progress.spec_milestones(present)
+    index, reason = progress.stage_for(None, [], spec)
+    facts = progress.WorktreeFacts(
+        worktree_key="wt",
+        label="wt",
+        active=True,
+        stage_word=None,
+        stage_index=index,
+        basis="artifact-presence",
+        retries=0,
+        last_change_at=None,
+        steps=progress.spec_steps(present),
+        packages=(),
+        reason=reason,
+    )
+    doc = _build([facts])
+    row = doc["worktrees"][0]
+    assert (row["stage"]["index"], row["stage"]["of"]) == (1, 3)
+    assert row["basis"] == "artifact-presence"
+    assert [s["state"] for s in row["steps"]] == [
+        "present",
+        "missing",
+        "present",
+        "absent",
+    ]
+    assert "%" not in json.dumps(doc)
+    assert progress.validate_document(doc) == []


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Task 10 edits src/superclaude/contracts/progress.py (adds SPEC_MILESTONES, spec_milestones, spec_steps; one stdlib import `collections.abc.Mapping`), src/superclaude/contracts/progress.schema.json (the step `state` enum gains "missing" beside "present" and "absent": the task text requires the enrichment step to read `missing`, and the enum from Task 1 had only the other two; the consumer parse_consumer copies any string state, so no reader changes), src/superclaude/cli/sweep/probes.py (new _brainstorm_changed, _brainstorm_by_issue, _read_brainstorm; read_progress_inputs now passes `spec` to stage_for, adds the spec clause to the activity rule, basis `artifact-presence`, and fills `steps`), plus tests. stage_for (progress.py) already accepted a `spec` argument from Task 5; its other callers pass None or a package list and are unchanged. module.py is not edited (git diff empty). PKG = .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-001711. Full run of `tests/sweep tests/asks`: 2632 passed (PKG/artifacts/t10-sweep-tests.log line 84); make lint-architecture passed (PKG/artifacts/t10-lint-architecture.log); ruff check and format clean.
Where each AC clause is shown:
- AC1 four of four: tests/sweep/test_probes_allowlist.py test_a_folder_with_all_four_artifacts_gives_four_of_four (line 5173) and tests/test_progress.py test_spec_milestones_count_artifact_presence_and_mark_a_skipped_step_missing (line 1108). Two of four with enrichment `missing`: test_two_of_four_without_an_enrichment_file_reads_missing_and_is_active_stage_one (line 5191); an empty or link-only enrichment/ folder does not count: test_an_enrichment_folder_without_a_regular_file_does_not_count. Two folders for one issue number give unknown: test_two_folders_for_the_same_issue_number_are_unknown (line 5277); also two changed folders, and a greater name for another issue is not chosen.
- AC2 two of four, no package: stage index 1, basis artifact-presence, active, counted in activeWorktrees (line 5191 test, builds the document); four of four, no package: finished-or-idle, counted in finishedOrIdleWorktrees: test_a_finished_spec_run_without_a_package_is_finished_or_idle (line 5231); tests/test_progress.py test_a_spec_row_reads_stage_one_of_three_and_validates_against_the_schema (line 1137).
- AC3 no content read: tests/sweep/test_readonly.py test_the_brainstorm_folder_is_listed_never_opened (line 910) wraps `open` and `os.scandir`, asserts no brainstorm path is opened and that the folder, its enrichment/ and the parent were listed; the allowlists in test_readonly.py and tests/test_progress.py gained the brainstorm directory listing pattern.
- AC4 start state: src/superclaude/cli/sweep/module.py is not edited.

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
