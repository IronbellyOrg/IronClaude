7757629ccbce02f24c2c4e613551591bb5d5cde0
Review one task for spec compliance.

Task brief: 
## Task 7: Bind packages to worktrees and decide activity

Depends on: Task 6

In `src/superclaude/cli/sweep/probes.py` implement the binding and activity rules of section 4.1 of `./source.md` inside `read_progress_inputs`. A package is bound when `_package_active(pkg, changed)` (line 1315) is true, or when the issue number parsed from the branch (`issue-<N>`) is known and the tasklist locator names the package. The locator is the rule written in `src/superclaude/skills/sc-issue-protocol/refs/claim.md` under "Tasklist locator": a to-do package whose `source.md` has a line starting `# Summary: #<N> ` within its first five lines, ignoring a package whose `return-contract.yaml` says `status: failed` or `review_verdict: FAIL`. Folder presence never binds and `PackageRecord.active` is not the activity rule. Keep a per-collect memo, keyed by package id, size and `mtime_ns` of `source.md`, shared across worktrees inside one `collect` call, held in one new field of the `Budget` object that `collect` creates and passes to every `_read_worktree(path, budget)` call (so no signature changes and there is no module-level mutable state), because `.dev/tasks` is tracked and every worktree lists the same to-do folders. A worktree is active when it has a bound package that is not finished, or a bound spec run whose four milestones are not all present (section 4.1 step 5 of `./source.md`; Task 10 binds and measures the spec run and feeds this rule, so the rule is stated here once); finished-or-idle when its evidence is only finished, archived or a stage file, or only a finished spec run (four milestones, no package); and unknown when the evidence is ambiguous or absent (reason `no-evidence` for a worktree with no evidence at all, reason null for an ambiguous one; only the Task 1 `reason` words are used, D-007). The main checkout is read like any worktree and labelled `main checkout`.

Covers: REQ-1099001, REQ-1099004

Acceptance criteria:
- T7.AC1: Three worktrees each with a bound unfinished package and five sessions give three worktree rows; a fixture with the shape of a finished worktree (stage `implement`, no `.dev/tasks` change, branch already merged) is not active.
- T7.AC2: A package stopped between tasks under a commit-after-each-task run, whose last ledger record is a start or a complete with tasks still open and which the locator ties to the worktree's issue number, stays bound and active; the same package without a locator line drops out, and a test records that as the stated version-one limit.
- T7.AC3: Two bound packages in one worktree produce two package facts that `build_document` sums.
- T7.AC4: A worktree with no package, no stage file and no brainstorm folder is unknown with reason `no-evidence` (the spec-run cases of this rule are checked in Task 10, which adds the brainstorm binding).
- T7.AC5: The memoized bindings equal the bindings computed without the memo on a fixture with 105 to-do packages, and changing a package's `source.md` size or modification time invalidates its memo entry.
- T7.AC6: `uv run pytest tests/sweep -q` still passes unchanged for the existing tests.
- T7.AC7: Start state: none, launch path unchanged: src/superclaude/cli/sweep/module.py:406
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: 7757629ccbce02f24c2c4e613551591bb5d5cde0
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index d4596a07c..0de5d8e7b 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -211,6 +211,9 @@ class Budget:
         self._shares: dict[str, int] = {}
         self._taken: dict[str, int] = {}
         self._cut = False
+        # The tasklist-locator memo (issue 1099): (package id, size, mtime_ns of source.md) ->
+        # (issue number, excluded), shared by every worktree read of this one sweep.
+        self.locator_memo: dict[tuple[str, int, int], tuple[int | None, bool]] = {}
         # Orca calls started so far; the first call's failure means unavailable.
         self.orca_calls = 0
         # Parallel shows start their calls from several threads (``begin_call``).
@@ -1563,6 +1566,89 @@ def _read_stage(root: Path, issue: int | None) -> tuple[str | None, str | None]:
     return None, None
 
 
+LOCATOR_READ_BYTES = (
+    4096  # the locator's own reads: the head of source.md and of the contract
+)
+_SUMMARY_LINE = re.compile(r"# Summary: #([0-9]+) ")
+_CONTRACT_EXCLUDED = re.compile(r"(?:status: failed|review_verdict: FAIL)\s*$")
+
+
+def _read_head(path: Path, root: Path, limit: int) -> bytes:
+    """The first ``limit`` bytes of a regular file inside ``root`` (a longer file is not an error)."""
+    _check_inside(path, root)
+    with open(path, "rb", opener=_nofollow_opener) as handle:
+        if not stat_codes.S_ISREG(os.fstat(handle.fileno()).st_mode):
+            raise ReadFailed("not a regular file")
+        return handle.read(limit)
+
+
+def _locator_entry(root: Path, package_id: str) -> tuple[int | None, bool]:
+    """``(issue number, excluded)`` of one to-do package for the tasklist locator.
+
+    The issue number is the one on a line starting ``# Summary: #<N> `` within the first five
+    lines of ``source.md``; ``excluded`` is true when the contract says ``status: failed`` or
+    ``review_verdict: FAIL``. Both reads are regular files only, at most 4096 bytes.
+    """
+    folder = root / ".dev" / "tasks" / "to-do" / package_id
+    issue: int | None = None
+    try:
+        head = _read_head(folder / "source.md", root, LOCATOR_READ_BYTES)
+        for line in head.decode("utf-8", "replace").splitlines()[:5]:
+            found = _SUMMARY_LINE.match(line)
+            if found:
+                issue = int(found.group(1))
+                break
+    except (ReadFailed, OSError):
+        return None, False
+    excluded = False
+    try:
+        text = _read_head(folder / CONTRACT_FILE, root, LOCATOR_READ_BYTES)
+        excluded = any(
+            _CONTRACT_EXCLUDED.match(line)
+            for line in text.decode("utf-8", "replace").splitlines()
+        )
+    except (ReadFailed, OSError):
+        pass
+    return issue, excluded
+
+
+def _locate(
+    root: Path,
+    packages: tuple[PackageRecord, ...],
+    memo: dict | None,
+) -> dict[int, list[str]]:
+    """Issue number -> the to-do packages whose ``source.md`` names it (the tasklist locator).
+
+    ``memo`` is keyed by (package id, size, ``mtime_ns`` of ``source.md``) and shared by every
+    worktree of one sweep, because ``.dev/tasks`` is tracked and each worktree lists the same
+    folders; a changed size or modification time makes a new key. ``None`` reads every package.
+    """
+    found: dict[int, list[str]] = {}
+    for record in packages:
+        if record.location not in ("to-do", "both"):
+            continue
+        source = root / ".dev" / "tasks" / "to-do" / record.id / "source.md"
+        stat_key = _stat_key_or_none(source)
+        entry = None
+        if memo is not None and stat_key is not None:
+            entry = memo.get((record.id, *stat_key))
+        if entry is None:
+            entry = _locator_entry(root, record.id)
+            if memo is not None and stat_key is not None:
+                memo[(record.id, *stat_key)] = entry
+        issue, excluded = entry
+        if issue is not None and not excluded:
+            found.setdefault(issue, []).append(record.id)
+    return found
+
+
+def _names(path: Path) -> tuple[str, str, bool]:
+    """``(worktree key, label, main checkout)``: a checkout whose ``.git`` is a folder is the main one."""
+    key = path.name or str(path)
+    main = (path / ".git").is_dir()
+    return key, "main checkout" if main else key, main
+
+
 def read_progress_inputs(
     path: Path,
     packages: tuple[PackageRecord, ...],
@@ -1572,21 +1658,30 @@ def read_progress_inputs(
 ) -> "progress_contract.WorktreeFacts":
     """The progress facts of one worktree whose ``git status`` was read (section 3.3).
 
-    Every read is bounded, inside the worktree root and read-only; no process and no git call
-    is added. A worktree read after the budget is spent is unknown. Never raises.
+    A package is bound when a changed path lies inside its folder or when the tasklist locator
+    ties it to the issue number of the branch. Every read is bounded, inside the worktree root
+    and read-only; no process and no git call is added. A worktree read after the budget is
+    spent is unknown. Never raises.
     """
-    key = path.name or str(path)
+    key, label, main = _names(path)
     try:
         if budget.spent():
-            return progress_contract.unknown_worktree(key, key, "unscanned-budget")
+            return progress_contract.unknown_worktree(key, label, "unscanned-budget")
         match = _ISSUE_IN_BRANCH.search(branch or "")
         issue = int(match.group(1)) if match else None
+        located: list[str] = []
+        locator_ambiguous = False
+        if issue is not None:
+            memo = getattr(budget, "locator_memo", None)
+            located = _locate(path, packages, memo).get(issue, [])
+            locator_ambiguous = len(located) > 1
         facts: list[progress_contract.PackageFacts] = []
         retries = 0
         changed_at: str | None = None
         finished_evidence = False
         for record in packages:
-            if not _package_active(record, changed):
+            tied = len(located) == 1 and record.id in located
+            if not (_package_active(record, changed) or tied):
                 continue
             if record.location == "done":
                 finished_evidence = True
@@ -1608,7 +1703,7 @@ def read_progress_inputs(
             for f in facts
             if f.state == "ok" and f.phase not in ("complete", "archived")
         ]
-        ambiguous = any(f.state != "ok" for f in facts)
+        ambiguous = locator_ambiguous or any(f.state != "ok" for f in facts)
         if unfinished:
             active: bool | None = True
         elif ambiguous or stage_reason:
@@ -1620,7 +1715,7 @@ def read_progress_inputs(
         basis = "ledger+plan" if facts else ("stage-file" if word else "none")
         return progress_contract.WorktreeFacts(
             worktree_key=key,
-            label=key,
+            label=label,
             active=active,
             stage_word=word,
             stage_index=index,
@@ -1629,10 +1724,11 @@ def read_progress_inputs(
             last_change_at=changed_at,
             steps=(),
             packages=tuple(facts),
+            main_checkout=main,
             reason=reason,
         )
     except Exception:  # noqa: BLE001 - one worktree must never stop the sweep
-        return progress_contract.unknown_worktree(key, key, "unread")
+        return progress_contract.unknown_worktree(key, label, "unread")
 
 
 def _progress_reason(reason: str | None) -> str:
@@ -1689,8 +1785,8 @@ def _failed_worktree(
     path: Path, packages: tuple[PackageRecord, ...], name: str, reason: str | None
 ) -> tuple[WorktreeState, SourceCoverage]:
     state = _worktree_state(path, None, packages)
-    key = path.name or str(path)
-    unknown = progress_contract.unknown_worktree(key, key, _progress_reason(reason))
+    key, label, _main = _names(path)
+    unknown = progress_contract.unknown_worktree(key, label, _progress_reason(reason))
     state = replace(state, progress=unknown)
     return state, SourceCoverage(name, "unscanned", None, reason)
 
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index ee9d5148a..f42888c5c 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -4822,3 +4822,273 @@ def test_each_failed_worktree_exit_gives_unknown_facts_and_starts_no_progress_re
         for p in opened
         if p.endswith(("source.md", "stage.md", "return-contract.yaml"))
     ]
+
+
+# --- Binding and activity (issue 1099, Task 7) ------------------------------------------
+
+
+def _linked_worktree(base: Path, name: str) -> Path:
+    """A linked-worktree stand-in: ``.git`` is a file, not a folder."""
+    root = base / name
+    root.mkdir(parents=True)
+    (root / ".git").write_text("gitdir: elsewhere\n", encoding="utf-8")
+    return root
+
+
+def _package_in(
+    root: Path, package_id: str, *, summary: str | None = None, ledger_body: str = ""
+) -> Path:
+    """A managed package under ``root``; ``summary`` is the first line of ``source.md``."""
+    import hashlib
+
+    plan = (
+        f"---\nschema: workflow-plan/1.2\nslug: {package_id}\n---\n\n"
+        "## Task 1: one\n\nbody\n\n## Task 2: two\n\nbody\n"
+    )
+    source = (summary + "\n" if summary else "") + "# Source\n"
+    folder = root / ".dev" / "tasks" / "to-do" / package_id
+    folder.mkdir(parents=True)
+    (folder / f"{package_id}.md").write_text(plan, encoding="utf-8")
+    (folder / "source.md").write_text(source, encoding="utf-8")
+    (folder / "return-contract.yaml").write_text(
+        f'contract_version: "1.1"\nslug: {package_id}\nstatus: success\n',
+        encoding="utf-8",
+    )
+    header = "# implement ledger — source: ./plan.md — created: 2026-12-23T00:00:00Z\n"
+    pin = (
+        f"PLAN: sha256={hashlib.sha256(plan.encode()).hexdigest()} "
+        f"source_sha256={hashlib.sha256(source.encode()).hexdigest()}\n"
+    )
+    (folder / "progress.md").write_text(header + pin + ledger_body, encoding="utf-8")
+    return folder
+
+
+def _start(n: str) -> str:
+    return f"T{n}: start sha={'0' * 40}\n"
+
+
+def _done(n: str) -> str:
+    return (
+        f"T{n}: complete verdict=compliant ac=T{n}.AC1 evidence=a.py:1,T{n}.AC1@a.py:1 "
+        "extras=lint:skip,typecheck:skip,test:skip files=a.py\n"
+    )
+
+
+def _read_state(patch_git, root: Path, branch: str, changed: tuple[str, ...], clock):
+    body = f"## {branch}\0" + "".join(f"?? {p}\0" for p in changed)
+    patch_git.respond(root, body)
+    state, _row = probes.read_worktree(root, probes.Budget(clock=clock))
+    return state
+
+
+def test_three_worktrees_with_bound_packages_give_three_active_rows_and_a_finished_one_is_idle(
+    tmp_path, patch_git, clock
+):
+    from superclaude.contracts import progress as progress_contract
+
+    facts = []
+    for i in range(3):
+        root = _linked_worktree(tmp_path, f"wt{i}")
+        _package_in(root, f"TASK-WF-pkg{i}-20261223-00000{i}")
+        changed = (f".dev/tasks/to-do/TASK-WF-pkg{i}-20261223-00000{i}/progress.md",)
+        facts.append(
+            _read_state(patch_git, root, f"feature-{i}", changed, clock).progress
+        )
+    finished = _linked_worktree(tmp_path, "wt-done")
+    stage = finished / ".dev" / "issues" / "9"
+    stage.mkdir(parents=True)
+    (stage / "stage.md").write_text("stage: implement\n", encoding="utf-8")
+    idle = _read_state(patch_git, finished, "issue-9", (), clock).progress
+    assert all(f.active is True and len(f.packages) == 1 for f in facts)
+    assert (idle.active, idle.stage_word, idle.packages) == (False, "implement", ())
+    doc = progress_contract.build_document(
+        [*facts, idle],
+        producer={"name": "t", "version": "t"},
+        project_key="p",
+        observed_at="2026-12-23T00:00:00Z",
+        generated_at="2026-12-23T00:00:01Z",
+        discovered=4,
+        unreadable=0,
+    )
+    assert doc["project"]["activeWorktrees"] == 3
+    assert doc["project"]["finishedOrIdleWorktrees"] == 1
+    assert len(doc["worktrees"]) == 4
+
+
+def test_three_worktrees_with_five_sessions_give_three_progress_rows(
+    sweep_root, fake_run, clock
+):
+    from superclaude.contracts import progress as progress_contract
+
+    others = [sweep_root.worktree("wt-a"), sweep_root.worktree("wt-b")]
+    roots = [sweep_root.root, *others]
+    changed_by_cwd = {}
+    for i, root in enumerate(roots):
+        package_id = f"TASK-WF-pkg{i}-20261223-00000{i}"
+        _package_in(root, package_id)
+        changed_by_cwd[str(root.resolve())] = (
+            f".dev/tasks/to-do/{package_id}/progress.md"
+        )
+    fake_run.git = lambda argv, kwargs: (
+        0,
+        f"## feature\0?? {changed_by_cwd[argv[3]]}\0".encode(),
+        b"",
+    )
+    _stock_captured(fake_run, roots)
+
+    inp = _collect(sweep_root, clock, (RUN,))
+
+    assert len(inp.orca_rows) == 5  # the five sessions of the captured Run
+    facts = [w.progress for w in inp.worktrees]
+    assert len(facts) == 3 and all(f.active is True for f in facts)
+    doc = progress_contract.build_document(
+        facts,
+        producer={"name": "t", "version": "t"},
+        project_key="p",
+        observed_at="2026-12-23T00:00:00Z",
+        generated_at="2026-12-23T00:00:01Z",
+        discovered=3,
+        unreadable=0,
+    )
+    assert len(doc["worktrees"]) == 3  # the sessions do not multiply the worktree rows
+    assert doc["project"]["activeWorktrees"] == 3
+
+
+def test_a_package_stopped_between_tasks_stays_bound_only_through_the_locator(
+    tmp_path, patch_git, clock
+):
+    # Version-one limit (stated): a package that a commit-after-each-task run left clean (no
+    # changed path in its folder) is bound only when the locator ties it to the branch's issue.
+    tied_root = _linked_worktree(tmp_path, "tied")
+    _package_in(
+        tied_root,
+        PKG_ID,
+        summary="# Summary: #7 the issue",
+        ledger_body=_start("1") + _done("1") + _start("2"),
+    )
+    tied = _read_state(patch_git, tied_root, "issue-7", (), clock).progress
+    assert tied.active is True and len(tied.packages) == 1
+    assert tied.packages[0].tasks is not None and tied.packages[0].tasks.open == 1
+
+    bare_root = _linked_worktree(tmp_path, "bare")
+    _package_in(bare_root, PKG_ID, ledger_body=_start("1") + _done("1") + _start("2"))
+    bare = _read_state(patch_git, bare_root, "issue-7", (), clock).progress
+    assert bare.packages == () and bare.active is None and bare.reason == "no-evidence"
+
+    failed_root = _linked_worktree(tmp_path, "failed")
+    folder = _package_in(failed_root, PKG_ID, summary="# Summary: #7 the issue")
+    (folder / "return-contract.yaml").write_text("status: failed\n", encoding="utf-8")
+    assert (
+        _read_state(patch_git, failed_root, "issue-7", (), clock).progress.packages
+        == ()
+    )
+
+
+def test_a_package_whose_ledger_ends_on_a_complete_with_a_task_open_stays_bound_only_through_the_locator(
+    tmp_path, patch_git, clock
+):
+    # The complete-ended shape of the same version-one limit: the last ledger record is a
+    # complete with task 2 still open; the locator keeps the package, no locator line drops it.
+    tied_root = _linked_worktree(tmp_path, "tied-complete")
+    _package_in(
+        tied_root,
+        PKG_ID,
+        summary="# Summary: #7 the issue",
+        ledger_body=_start("1") + _done("1"),
+    )
+    tied = _read_state(patch_git, tied_root, "issue-7", (), clock).progress
+    assert tied.active is True and len(tied.packages) == 1
+    assert tied.packages[0].tasks is not None and tied.packages[0].tasks.open == 1
+    assert tied.packages[0].phase == "running"
+
+    bare_root = _linked_worktree(tmp_path, "bare-complete")
+    _package_in(bare_root, PKG_ID, ledger_body=_start("1") + _done("1"))
+    bare = _read_state(patch_git, bare_root, "issue-7", (), clock).progress
+    assert bare.packages == () and bare.active is None
+    assert bare.reason == "no-evidence"
+
+
+def test_two_packages_changed_in_one_worktree_give_two_package_facts_that_add(
+    tmp_path, patch_git, clock
+):
+    from superclaude.contracts import progress as progress_contract
+
+    root = _linked_worktree(tmp_path, "two")
+    ids = ["TASK-WF-aaa-20261223-000001", "TASK-WF-bbb-20261223-000002"]
+    for package_id in ids:
+        _package_in(root, package_id)
+    changed = tuple(f".dev/tasks/to-do/{i}/progress.md" for i in ids)
+    facts = _read_state(patch_git, root, "feature", changed, clock).progress
+    assert [p.package_key for p in facts.packages] == ids
+    doc = progress_contract.build_document(
+        [facts],
+        producer={"name": "t", "version": "t"},
+        project_key="p",
+        observed_at="2026-12-23T00:00:00Z",
+        generated_at="2026-12-23T00:00:01Z",
+        discovered=1,
+        unreadable=0,
+    )
+    assert doc["project"]["tasks"]["total"] == 4
+    assert doc["worktrees"][0]["label"] == "two +2 pkgs"
+
+
+def test_two_packages_naming_the_same_issue_leave_the_worktree_ambiguous(
+    tmp_path, patch_git, clock
+):
+    root = _linked_worktree(tmp_path, "twice")
+    _package_in(root, "TASK-WF-aaa-20261223-000001", summary="# Summary: #7 first")
+    _package_in(root, "TASK-WF-bbb-20261223-000002", summary="# Summary: #7 second")
+    facts = _read_state(patch_git, root, "issue-7", (), clock).progress
+    assert facts.packages == () and facts.active is None
+
+
+def test_the_main_checkout_is_labelled_and_a_linked_worktree_keeps_its_name(
+    sweep_root, tmp_path, patch_git, clock
+):
+    main = _read_state(patch_git, sweep_root.root, "main", (), clock).progress
+    assert main.label == "main checkout" and main.main_checkout is True
+    linked = _linked_worktree(tmp_path, "linked-one")
+    other = _read_state(patch_git, linked, "main", (), clock).progress
+    assert (other.label, other.main_checkout) == ("linked-one", False)
+
+
+def _many_packages(root: Path, count: int = 105):
+    for i in range(count):
+        summary = f"# Summary: #{1000 + i} issue {i}" if i % 3 == 0 else None
+        _package_in(root, f"TASK-WF-p{i:03d}-20261223-000000", summary=summary)
+    return probes.read_packages(root)
+
+
+def test_the_memoized_locator_equals_the_unmemoized_one_and_a_changed_source_invalidates_it(
+    tmp_path, monkeypatch
+):
+    root = _linked_worktree(tmp_path, "many")
+    packages = _many_packages(root)
+    plain = probes._locate(root, packages, None)
+    memo: dict = {}
+    calls: list[str] = []
+    real = probes._locator_entry
+    monkeypatch.setattr(
+        probes,
+        "_locator_entry",
+        lambda r, package_id: (calls.append(package_id), real(r, package_id))[1],
+    )
+    assert probes._locate(root, packages, memo) == plain
+    assert len(calls) == 105 and len(memo) == 105
+    calls.clear()
+    assert probes._locate(root, packages, memo) == plain
+    assert calls == []  # every entry came from the memo
+    source = (
+        root / ".dev" / "tasks" / "to-do" / "TASK-WF-p001-20261223-000000" / "source.md"
+    )
+    source.write_text("# Summary: #5000 changed\n# Source\n", encoding="utf-8")
+    assert probes._locate(root, packages, memo).get(5000) == [
+        "TASK-WF-p001-20261223-000000"
+    ]
+    assert calls == ["TASK-WF-p001-20261223-000000"]  # a new size is a new key
+    calls.clear()
+    stamp = source.stat().st_mtime_ns + 7_000_000_000
+    os.utime(source, ns=(stamp, stamp))
+    probes._locate(root, packages, memo)
+    assert calls == ["TASK-WF-p001-20261223-000000"]  # a new mtime is a new key too


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed symbols are probes.read_progress_inputs (the binding and activity rule, now also the locator), the new helpers _read_head, _locator_entry, _locate and _names, Budget.__init__ (one new attribute, locator_memo) and _failed_worktree (label from _names). Grep over src: read_progress_inputs is called only from probes._read_worktree; _failed_worktree only from the four exits of _read_worktree; Budget is constructed in cli/sweep/commands.py and tests with its existing arguments, which are unchanged. The whole of tests/sweep and tests/asks runs 2606 passed with no existing test edited (log: ./artifacts/t7-sweep-tests.log, package .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-001711/artifacts/t7-sweep-tests.log).

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 6d4af3cf1..f42888c5c 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -4984,6 +4984,30 @@ def test_a_package_stopped_between_tasks_stays_bound_only_through_the_locator(
     )
 
 
+def test_a_package_whose_ledger_ends_on_a_complete_with_a_task_open_stays_bound_only_through_the_locator(
+    tmp_path, patch_git, clock
+):
+    # The complete-ended shape of the same version-one limit: the last ledger record is a
+    # complete with task 2 still open; the locator keeps the package, no locator line drops it.
+    tied_root = _linked_worktree(tmp_path, "tied-complete")
+    _package_in(
+        tied_root,
+        PKG_ID,
+        summary="# Summary: #7 the issue",
+        ledger_body=_start("1") + _done("1"),
+    )
+    tied = _read_state(patch_git, tied_root, "issue-7", (), clock).progress
+    assert tied.active is True and len(tied.packages) == 1
+    assert tied.packages[0].tasks is not None and tied.packages[0].tasks.open == 1
+    assert tied.packages[0].phase == "running"
+
+    bare_root = _linked_worktree(tmp_path, "bare-complete")
+    _package_in(bare_root, PKG_ID, ledger_body=_start("1") + _done("1"))
+    bare = _read_state(patch_git, bare_root, "issue-7", (), clock).progress
+    assert bare.packages == () and bare.active is None
+    assert bare.reason == "no-evidence"
+
+
 def test_two_packages_changed_in_one_worktree_give_two_package_facts_that_add(
     tmp_path, patch_git, clock
 ):

Earlier blocking findings of this start (empty on the first review): 
F2.1 sev=blocking trigger=B1 ac=T7.AC2 at=tests/sweep/test_probes_allowlist.py:4957 anchor="whose last ledger record is a start or a complete with tasks still open" chk=y,n,n,n family=ac2-complete-variant fix=add a locator-tied fixture whose ledger ends on a complete with a task still open and assert active is True and tasks.open is 1 covers="a complete with tasks still open" first=A1 origin=late: Only the start-ended ledger is tested; the code path is the same for both, because the binding at probes.py:1683 does not read the last record kind, but the complete-with-open-tasks clause of the AC still has no evidence row.

Saved-probe re-check hit locations (may be empty): 
1096:    by_dispatch = {o.dispatch
1271:    assert len(inp.orca_rows) == 60
1288:    assert len(inp.orca_rows) == 60  # a row the cap cut keeps its identity
1361:    assert len(inp.orca_rows) == count
1392:    assert one.orca_rows == many.orca_rows
1394:    assert len(one.orca_rows) == 101
1425:    assert len(inp.orca_rows) == 20
1460:    assert len(inp.orca_rows) == 30  # a row the time budget cut keeps its identity
1510:    assert len(inp.orca_rows) == 6  # every row keeps its identity
1660:    assert len(inp.orca_rows) == count
1661:    assert {o.dispatch for o in inp.orca_rows} == {did(i) for i in range(count)}
1683:    assert {o.dispatch for o in inp.orca_rows if o.run == RUN1} == set(first)
1684:    assert {o.dispatch for o in inp.orca_rows if o.run == RUN2} == set(second)
1709:    assert len(inp.orca_rows) == 6 and inp.truncated is False
1732:    assert len(inp.orca_rows) == 2 and inp.truncated is False
1773:    assert len(inp.orca_rows) == (3 if second == "c1" else 2)  # the pages read stay
1789:    assert len(inp.orca_rows) == 100  # page one stays; page two was not read
1819:    assert len(inp.orca_rows) == probes.WORKER_LIST_MAX_PAGES == 50
1907:    assert len(inp.orca_rows) == 100
4941:    assert len(inp.orca_rows) == 5  # the five sessions of the captured Run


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
