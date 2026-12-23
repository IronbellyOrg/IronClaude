87287f7e89a158d94cb5398935b14f0505e65dc1
Review one task for spec compliance.

Task brief: 
## Task 8: Extend the read-only and allowlist tests for the new reads

Depends on: Task 7

Edit `tests/sweep/test_readonly.py` and `tests/sweep/test_probes_allowlist.py` so the new read paths of Task 6 and Task 7 are covered by the same guards as the existing ones: allowed reads are the plan, `source.md`, `return-contract.yaml` and `progress.md` of a bound package, the stage file, names inside one brainstorm folder, and the locator's own bounded reads of Task 7 (the first five lines of `source.md` and the status lines of `return-contract.yaml` of every to-do package, regular files only, opened without following links, at most 4096 bytes each); no write, no process and no other path is allowed. Add a producer-independence test in `tests/test_progress.py` that wraps `open` and `os.scandir` while the producer and the new probe run over a fixture and asserts every path touched is on the input allowlist, and a second fixture with no sessions, no report entries and no work report output that yields the same document facts.

Covers: REQ-1099006

Acceptance criteria:
- T8.AC1: A deliberately added write in a copy of `read_progress_inputs` makes `tests/sweep/test_readonly.py` fail, and the unmodified code passes it.
- T8.AC2: A read of a path outside the worktree root or outside the allowlist fails the wrapped-`open` test, and the locator of Task 7 run over a fixture with 105 to-do packages passes it (its first-five-lines and contract-status reads of unbound packages are on the allowlist).
- T8.AC3: The fixture with no sessions, no report entries and no work report output gives the same document facts as the fixture with them.
- T8.AC4: The diff of `src/superclaude/skills/sc-implement-protocol/` and of `plugins/superclaude/skills/sc-implement-protocol/` is empty for this change.
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: 87287f7e89a158d94cb5398935b14f0505e65dc1
Diff against the start snapshot: 
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index f42888c5c..fbd146fc4 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -5092,3 +5092,37 @@ def test_the_memoized_locator_equals_the_unmemoized_one_and_a_changed_source_inv
     os.utime(source, ns=(stamp, stamp))
     probes._locate(root, packages, memo)
     assert calls == ["TASK-WF-p001-20261223-000000"]  # a new mtime is a new key too
+
+
+# --- The new reads are bounded and never follow a link (issue 1099, Task 8) --------------
+
+
+def test_the_progress_reads_are_bounded_regular_files_that_never_follow_a_link(
+    tmp_path,
+):
+    from superclaude.contracts import progress as progress_contract
+
+    root = tmp_path / "root"
+    root.mkdir()
+    assert probes.LOCATOR_READ_BYTES == 4096
+    assert progress_contract.STAGE_FILE_BOUND_BYTES == 256
+    big = root / "big.md"
+    big.write_bytes(b"x" * 10_000)
+    assert len(probes._read_head(big, root, probes.LOCATOR_READ_BYTES)) == 4096
+    with pytest.raises(probes.ReadFailed):
+        probes._read_regular(
+            big, root, 4096
+        )  # a bounded whole read refuses a longer file
+    link = root / "link.md"
+    link.symlink_to(big)
+    fifo = root / "pipe.md"
+    os.mkfifo(fifo)
+    for refused in (link, fifo, root):
+        with pytest.raises((probes.ReadFailed, OSError)):
+            probes._read_head(refused, root, 4096)
+    outside = tmp_path / "outside.md"
+    outside.write_text("x\n", encoding="utf-8")
+    with pytest.raises(probes.ReadFailed):
+        probes._read_head(outside, root, 4096)  # not inside the worktree root
+    with pytest.raises(FileNotFoundError):
+        probes._read_head(root / "missing.md", root, 4096)
diff --git a/tests/sweep/test_readonly.py b/tests/sweep/test_readonly.py
index 02bf1c7f5..6f437930d 100644
--- a/tests/sweep/test_readonly.py
+++ b/tests/sweep/test_readonly.py
@@ -748,3 +748,153 @@ def test_the_kept_copy_fallback_leaves_the_kept_folder_untouched_and_writes_only
             sweep_env.sweeps,
         },
     )
+
+
+# --- The progress reads (issue 1099, Task 8) --------------------------------------------
+
+# What the progress probe may touch, relative to the worktree root: the package folders, the
+# four files of a bound package, the stage file, and the locator's own bounded reads (the first
+# lines of ``source.md`` and the status lines of ``return-contract.yaml`` of every to-do
+# package, regular files only, at most 4096 bytes). Nothing else, and nothing outside the root.
+_PACKAGE_FILES = r"(?:[^/]+\.md|source\.md|return-contract\.yaml|progress\.md)"
+INPUT_ALLOWLIST = (
+    re.compile(r"\.dev/tasks/(?:to-do|done)"),
+    re.compile(rf"\.dev/tasks/to-do/[^/]+/{_PACKAGE_FILES}"),
+    re.compile(r"\.dev/issues/[0-9]+/stage\.(?:md|done)"),
+)
+
+
+def _off_allowlist(root: Path, touched: list[str]) -> list[str]:
+    """The touched paths that are outside ``root`` or not on ``INPUT_ALLOWLIST``."""
+    bad = []
+    for text in touched:
+        path = Path(text)
+        try:
+            relative = path.resolve().relative_to(root.resolve()).as_posix()
+        except ValueError:
+            bad.append(text)
+            continue
+        if relative != "." and not any(p.fullmatch(relative) for p in INPUT_ALLOWLIST):
+            bad.append(text)
+    return bad
+
+
+def _managed_package_files(root: Path, package_id: str, summary: str | None) -> None:
+    folder = root / ".dev" / "tasks" / "to-do" / package_id
+    folder.mkdir(parents=True)
+    source = (summary + "\n" if summary else "") + "# Source\n"
+    plan = (
+        f"---\nschema: workflow-plan/1.2\nslug: {package_id}\n---\n\n"
+        "## Task 1: one\n\nbody\n\n## Task 2: two\n\nbody\n"
+    )
+    (folder / f"{package_id}.md").write_text(plan, encoding="utf-8")
+    (folder / "source.md").write_text(source, encoding="utf-8")
+    (folder / "return-contract.yaml").write_text(
+        f'contract_version: "1.1"\nslug: {package_id}\nstatus: success\n',
+        encoding="utf-8",
+    )
+    pin = (
+        f"PLAN: sha256={hashlib.sha256(plan.encode()).hexdigest()} "
+        f"source_sha256={hashlib.sha256(source.encode()).hexdigest()}\n"
+    )
+    header = "# implement ledger — source: ./plan.md — created: 2026-12-23T00:00:00Z\n"
+    (folder / "progress.md").write_text(header + pin, encoding="utf-8")
+
+
+def _read_with_spies(sweep_root, patch_git, monkeypatch, *, packages=105, probe=None):
+    """Run ``read_worktree`` over a worktree with ``packages`` to-do packages (one ties to
+    issue 7 through its summary line); return ``(snapshot diff, touched paths, state)``."""
+    import builtins
+
+    root = sweep_root.root
+    for i in range(packages):
+        summary = (
+            "# Summary: #7 the issue" if i == 5 else f"# Summary: #{100 + i} other"
+        )
+        _managed_package_files(root, f"TASK-WF-p{i:03d}-20261223-000000", summary)
+    (root / ".dev" / "issues" / "7").mkdir(parents=True)
+    (root / ".dev" / "issues" / "7" / "stage.md").write_text(
+        "stage: implement\n", encoding="utf-8"
+    )
+    patch_git.respond(root, "## issue-7\0")
+    if probe is not None:
+        monkeypatch.setattr(probes, "read_progress_inputs", probe)
+    touched: list[str] = []
+    real_open, real_scandir = builtins.open, os.scandir
+
+    def spy_open(file, *args, **kwargs):
+        touched.append(str(file))
+        return real_open(file, *args, **kwargs)
+
+    def spy_scandir(path="."):
+        touched.append(str(path))
+        return real_scandir(path)
+
+    before = snapshot(
+        [root]
+    )  # taken before the spies: ``snapshot`` itself walks the tree
+    monkeypatch.setattr(probes, "open", spy_open, raising=False)
+    monkeypatch.setattr(probes.os, "scandir", spy_scandir)
+    try:
+        state, _row = probes.read_worktree(root, probes.Budget())
+    finally:
+        monkeypatch.setattr(probes.os, "scandir", real_scandir)
+    return diff(before, snapshot([root])), touched, state
+
+
+def test_the_progress_probe_reads_only_allowlisted_paths_and_writes_nothing(
+    sweep_root, patch_git, monkeypatch
+):
+    changes, touched, state = _read_with_spies(sweep_root, patch_git, monkeypatch)
+
+    assert changes == (set(), set(), set())  # the unmodified probe writes nothing
+    assert _off_allowlist(sweep_root.root, touched) == []
+    assert state.progress is not None and len(state.progress.packages) == 1
+    # the locator read the head of every to-do package's source.md and contract
+    locator_reads = [t for t in touched if t.endswith("source.md")]
+    assert len(locator_reads) >= 105
+
+
+def test_a_deliberate_write_in_a_copy_of_the_probe_is_caught(
+    sweep_root, patch_git, monkeypatch
+):
+    real = probes.read_progress_inputs
+
+    def writing_copy(path, packages, changed, branch, budget):
+        (path / ".dev" / "leak.txt").write_text(
+            "written by the probe\n", encoding="utf-8"
+        )
+        return real(path, packages, changed, branch, budget)
+
+    changes, _touched, _state = _read_with_spies(
+        sweep_root, patch_git, monkeypatch, packages=3, probe=writing_copy
+    )
+
+    with pytest.raises(AssertionError):
+        assert changes == (set(), set(), set())  # the guard of the test above fails
+    assert changes[0] == {str(sweep_root.root / ".dev" / "leak.txt")}
+
+
+def test_a_read_outside_the_root_or_off_the_allowlist_fails_the_path_check(
+    sweep_root, patch_git, monkeypatch, tmp_path
+):
+    real = probes.read_progress_inputs
+    outside = tmp_path / "outside.txt"
+    outside.write_text("secret\n", encoding="utf-8")
+    inside_off_list = sweep_root.root / ".dev" / "notes.md"
+    inside_off_list.parent.mkdir(parents=True, exist_ok=True)
+    inside_off_list.write_text("not an input\n", encoding="utf-8")
+
+    def reading_copy(path, packages, changed, branch, budget):
+        probes.open(outside, "rb").close()
+        probes.open(inside_off_list, "rb").close()
+        return real(path, packages, changed, branch, budget)
+
+    _changes, touched, _state = _read_with_spies(
+        sweep_root, patch_git, monkeypatch, packages=3, probe=reading_copy
+    )
+
+    off = _off_allowlist(sweep_root.root, touched)
+    assert str(outside) in off and str(inside_off_list) in off
+    with pytest.raises(AssertionError):
+        assert off == []
diff --git a/tests/test_progress.py b/tests/test_progress.py
index 16da7009b..eeb0664d0 100644
--- a/tests/test_progress.py
+++ b/tests/test_progress.py
@@ -986,6 +986,109 @@ def test_the_four_progress_constants_are_assigned_in_the_producer_only() -> None
         )
 
 
+# --------------------------------------------------------------------------- Task 8: independence
+
+
+def _independence_worktree(base: Path, noise: bool) -> Path:
+    """A worktree with one bound package and a stage file; ``noise`` adds sessions, report
+    entries and work report output that the facts must not depend on."""
+    root = base / "wt"
+    package_id = "TASK-WF-indep-20261223-000000"
+    folder = root / ".dev" / "tasks" / "to-do" / package_id
+    folder.mkdir(parents=True)
+    plan = _plan(2, slug=package_id)
+    (folder / f"{package_id}.md").write_text(plan, encoding="utf-8")
+    (folder / "source.md").write_text(SOURCE, encoding="utf-8")
+    (folder / "return-contract.yaml").write_text(
+        f'contract_version: "1.1"\nslug: {package_id}\nstatus: success\n',
+        encoding="utf-8",
+    )
+    (folder / "progress.md").write_text(
+        _ledger(_pin(plan), _start("1"), _done("1")), encoding="utf-8"
+    )
+    issue = root / ".dev" / "issues" / "7"
+    issue.mkdir(parents=True)
+    (issue / "stage.md").write_text("stage: implement\n", encoding="utf-8")
+    if noise:
+        for rel, text in {
+            ".dev/sessions/session-1.jsonl": '{"type": "user"}\n',
+            ".dev/sessions/session-2.jsonl": '{"type": "user"}\n',
+            ".dev/reports/entry-1.md": "# report entry\n",
+            ".dev/run-contracts/run_1/receipt.yaml": "kept: yes\n",
+            ".dev/work-report/output.md": "# work report\n",
+        }.items():
+            (root / rel).parent.mkdir(parents=True, exist_ok=True)
+            (root / rel).write_text(text, encoding="utf-8")
+    return root
+
+
+def _facts_and_touched(root: Path, monkeypatch) -> tuple[object, list[str]]:
+    import builtins
+    import os
+
+    from superclaude.cli.sweep import probes
+
+    touched: list[str] = []
+    real_open, real_scandir = builtins.open, os.scandir
+
+    def spy_open(file, *args, **kwargs):
+        touched.append(str(file))
+        return real_open(file, *args, **kwargs)
+
+    def spy_scandir(path="."):
+        touched.append(str(path))
+        return real_scandir(path)
+
+    monkeypatch.setattr(probes, "open", spy_open, raising=False)
+    monkeypatch.setattr(probes.os, "scandir", spy_scandir)
+    changed = (".dev/tasks/to-do/TASK-WF-indep-20261223-000000/progress.md",)
+    facts = probes.read_progress_inputs(
+        root, probes.read_packages(root), changed, "issue-7", probes.Budget()
+    )
+    monkeypatch.setattr(probes.os, "scandir", real_scandir)
+    return facts, touched
+
+
+INPUT_ALLOWLIST = (
+    re.compile(r"\.dev/tasks/(?:to-do|done)"),
+    re.compile(
+        r"\.dev/tasks/to-do/[^/]+/(?:[^/]+\.md|source\.md|return-contract\.yaml|progress\.md)"
+    ),
+    re.compile(r"\.dev/issues/[0-9]+/stage\.(?:md|done)"),
+)
+
+
+def _off_the_allowlist(root: Path, touched: list[str]) -> list[str]:
+    bad = []
+    for text in touched:
+        try:
+            relative = Path(text).resolve().relative_to(root.resolve()).as_posix()
+        except ValueError:
+            bad.append(text)
+            continue
+        if relative != "." and not any(p.fullmatch(relative) for p in INPUT_ALLOWLIST):
+            bad.append(text)
+    return bad
+
+
+def test_the_probe_touches_only_input_paths_and_noise_does_not_change_the_facts(
+    tmp_path, monkeypatch
+) -> None:
+    clean_root = _independence_worktree(tmp_path / "clean", noise=False)
+    noisy_root = _independence_worktree(tmp_path / "noisy", noise=True)
+    clean, clean_touched = _facts_and_touched(clean_root, monkeypatch)
+    noisy, noisy_touched = _facts_and_touched(noisy_root, monkeypatch)
+    assert _off_the_allowlist(clean_root, clean_touched) == []
+    assert _off_the_allowlist(noisy_root, noisy_touched) == []
+    assert clean == noisy and clean.active is True and clean.stage_word == "implement"
+    docs = [_build([facts]) for facts in (clean, noisy)]
+    assert docs[0]["worktrees"] == docs[1]["worktrees"]
+    assert docs[0]["project"] == docs[1]["project"]
+    assert docs[0]["revision"] == docs[1]["revision"]
+    stray = [str(clean_root / ".dev" / "reports" / "x.md"), str(tmp_path / "else.txt")]
+    assert _off_the_allowlist(clean_root, stray) == stray
+
+
 def test_producer_imports_nothing_from_cli_skills_or_the_observer() -> None:
     tree = ast.parse(PROGRESS_PY.read_text(encoding="utf-8"))
     imported: list[str] = []


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Task 8 changes test files only (tests/sweep/test_readonly.py, tests/sweep/test_probes_allowlist.py, tests/test_progress.py). No source symbol was renamed, deleted or re-signed, so there are no new dependents to update. The sweep fixtures `sweep_root`, `patch_git`, `snapshot` and `diff` are reused unchanged.
Evidence files for the criteria: PKG/artifacts/t8-sweep-tests.log (2612 passed, summary on line 84) and PKG/artifacts/t8-implement-protocol-diff.txt (empty status and diff for src/superclaude/skills/sc-implement-protocol/ and plugins/superclaude/skills/sc-implement-protocol/). PKG = .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-001711.
Test run in this session: tests/sweep/test_readonly.py, tests/sweep/test_probes_allowlist.py, tests/test_progress.py = 589 passed; ruff check and format clean.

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
