66b00ea1d4abee8e51b8c1410be40b92f30b6fcb
Review one task for spec compliance.

Task brief: ## Task 7: Carry the branch name and the origin repository in each worktree record

Depends on: Task 6

Gate: same as Task 6.

In `src/superclaude/cli/sweep/models.py`, add optional `branch` and `origin_repo` fields (default None) to `WorktreeState` (line 275). `StatusParse.branch_header` (line 256) holds the whole status header, for example `name...origin/name [ahead 1]` (`parse_status` in `src/superclaude/cli/sweep/probes.py`, lines 608 to 649, keeps it unsplit). Carry the branch name only: the text before `...` and before ` [`; `No commits yet on <name>` gives `<name>`; `HEAD (no branch)` gives None. In `src/superclaude/cli/sweep/probes.py`, add a reader over the same `git config --show-origin --list -z` bytes that `_filter_drivers` (line 1076) already parses (today `_filter_blocks_status` at line 1101 reads those bytes and returns only a bool, and `_worktree_state(path, status, packages)` at line 1026 never receives them: change both so the bytes or the parsed `origin_repo` reach `_worktree_state`; a worktree whose status was blocked by a filter driver is built with status None and keeps branch None and origin_repo None), to extract `remote.origin.url` and store a lower-cased `owner/name`, or None when the URL is not a plain GitHub https or ssh form. The git allow-list `ALLOWED_GIT` (lines 89 to 101) and `check_git_args` (line 312) stay exactly as they are: no new git command.

Acceptance criteria:
- T7.AC1: A table-driven test covers these headers and shows the stored branch: `main`, `ironbelly/issue-706...origin/ironbelly/issue-706 [ahead 1]`, `ironbelly/issue-706...origin/ironbelly/issue-706 [gone]`, `main...origin/main`, `No commits yet on main`, `HEAD (no branch)`.
- T7.AC2: A test with canned config output covers an https URL, an ssh URL and an unrecognised URL and shows `origin_repo` as `owner/name` lower-cased or None.
- T7.AC3: A test shows a worktree whose status was blocked by a filter driver has branch None and origin_repo None.
- T7.AC4: A test shows `ALLOWED_GIT` equals a stored copy of today's four entries.
- T7.AC5: Every existing construction of `WorktreeState` in `src/superclaude/cli/sweep/` and `tests/sweep/` still works because the new fields default to None; `uv run pytest tests/sweep -q` passes.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep fixture field is never presented as an Orca field; every fact names its source.
- The two owner points below (Q4; Q5 to Q7) are open. Do not decide them. A task that is marked as gated must stop and report when its decision has no recorded answer.
- An owner answer counts as recorded only when the executor can read it in the run's brief or in a file the brief names. An answer that this plan quotes but the executor cannot find is unrecorded. When two recorded answers conflict, stop and report; never pick one.
- The quoted owner answers about items 5 and 7 ("2) B", "3) B and c" in the owner's comment of 2026-12-03 09:08Z on issue 706) were relayed to the planner by the coordinator. The planner could not find them in a file in the repository, so they are unverified here.
- OWNER RULING RECORDED (2026-12-03, final, relayed by the coordinator and written to `./artifacts/owner-answers.md` in this package): the dashboard does not read Orca directly; it reads the sweep report. Q1 is answered with option (a): the sweep's version 1 JSON plus additive keys, saved as a file beside the report that the observer reads. Q2 is answered yes: the observer may read that one local file besides Orca. Q3 is answered yes: the four dimensions become JSON keys (`detail.dimensions`). This reverses the ruling D1 on issue 409. The gates of Tasks 6, 8 and 10 are met by this record; a task still stops and reports if the record names anything other than (a), yes and yes.

DECISION NEEDED: Who runs the sweep, and how often (question Q4 of the design). The observer never runs the sweep, so the age limit that decides when a sweep fact is called stale cannot be given a number until the owner names the runner and the interval (a scheduled job, the coordinator in its loop, or by hand only). The limit option and the stale label are built anyway (Tasks 11 and 12) and are only active when `--sweep-max-age` is passed; until a number exists the view shows each fact's age and the note "no age limit set", never labels a fact stale, and shows "unknown" after a failed read.

DECISION NEEDED: Items 5 and 7 and the read-only boundary (questions Q5, Q6 and Q7). Item 7 (recommendation text and watcher state): the merged design recommends facts only with watcher state listed as unavailable, but the owner's comment of 2026-12-03 09:08Z on issue 706 answered "3) B and c", which is read-only recommendation text and showing watcher state. Item 5 (opening a session) follows the owner's relayed answer "2) B": disclose that the view cannot open sessions. The read-only boundary (Q7, "read-only here; stable ids only") has no recorded answer. Task 15 needs Q5 and Q7 recorded for the open-session line, and builds the ask-relay line only when Q6 is also recorded as facts only; Task 13 needs Q7 recorded as "read-only here; stable ids only" and stops and reports on any other answer, and Task 16 needs Q6 recorded.

- Release gate that needs a person with Orca access, outside this plan: the design's check V-8 (the observer's runtime dispatch id has the same text form as the sweep's `<dispatch>` in `orca:<dispatch>`) must be recorded as VERIFIED before the join of Task 13 reaches users. No task here can verify it without running an Orca command. The join is built behind one constant `JOIN_ENABLED` in `src/superclaude/cli/observe/view.py`, set to True only when V-8 is recorded as verified; until then, or when V-8 is recorded as failed, every row reads "unknown (no sweep row)" and everything else in Tasks 13 to 18 ships normally. The merge hold covers only the change that sets `JOIN_ENABLED` to True.
Start sha: 66b00ea1d4abee8e51b8c1410be40b92f30b6fcb
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index a8bbe49a3..50e097184 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -272,6 +272,7 @@ class StatusParse:
     ahead: int | None
     has_upstream: bool | None
     header_note: str | None
+    branch: str | None = None  # the branch name only; None when detached or unreadable
 
 
 @dataclass(frozen=True)
@@ -299,6 +300,10 @@ class WorktreeState:
     # Set after mark_shared_packages / classify.removable (DESIGN 7.2 SweepResult, 7.4 JSON).
     removable: str = "could not determine"
     removable_reason: str | None = None
+    # Issue 706: the branch name and the lower-cased owner/name of remote.origin.url; None when
+    # the status was not read or the value is not available.
+    branch: str | None = None
+    origin_repo: str | None = None
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index ebf4c7d9d..55b909b7a 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -627,7 +627,18 @@ def parse_status(raw: str) -> StatusParse:
             entries.append((code, fields[i]))  # rename or copy: the old path as well
             i += 1
     ahead, has_upstream, note = _parse_header(header)
-    return StatusParse(tuple(entries), header, ahead, has_upstream, note)
+    return StatusParse(
+        tuple(entries), header, ahead, has_upstream, note, _header_branch(header)
+    )
+
+
+def _header_branch(header: str) -> str | None:
+    """The branch name only: before ``...`` and ``" ["``; None for a detached HEAD."""
+    if header.startswith("HEAD (no branch)"):
+        return None
+    name = header.removeprefix("No commits yet on ")
+    name = name.partition("...")[0].partition(" [")[0]
+    return name or None
 
 
 def _parse_header(header: str) -> tuple[int | None, bool | None, str | None]:
@@ -1028,7 +1039,10 @@ def read_orca_version(path: Path = ORCA_VERSION_FILE) -> str | None:
 
 
 def _worktree_state(
-    path: Path, status: StatusParse | None, packages: tuple[PackageRecord, ...]
+    path: Path,
+    status: StatusParse | None,
+    packages: tuple[PackageRecord, ...],
+    origin_repo: str | None = None,
 ) -> WorktreeState:
     if status is None:
         return WorktreeState(
@@ -1064,6 +1078,8 @@ def _worktree_state(
         shared_package_ids=(),
         frozen=None,  # set to True by classify_all from the rows' policy, never here
         upstream_note=status.header_note,
+        branch=status.branch,
+        origin_repo=origin_repo,
     )
 
 
@@ -1102,8 +1118,32 @@ def _filter_drivers(config: bytes) -> set[bytes]:
     }
 
 
-def _filter_blocks_status(path: Path, timeout: float) -> bool:
-    """True when a git filter with a command is selected by a tracked path of ``path``.
+_GITHUB_URL = re.compile(
+    r"(?:https://(?:[^/@]+@)?github\.com/|git@github\.com:|ssh://git@github\.com/)"
+    r"([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?"
+)
+
+
+def _origin_repo(config: bytes) -> str | None:
+    """Lower-cased ``owner/name`` of ``remote.origin.url``; None for any other URL form.
+
+    ``config`` is the ``git config --show-origin --list -z`` output ``_filter_drivers`` reads.
+    """
+    parts = config.split(b"\0")
+    if parts and parts[-1] == b"":
+        parts.pop()
+    url = b""
+    for entry in parts[1::2]:
+        key, _, value = entry.partition(b"\n")
+        if key == b"remote.origin.url":
+            url = value  # a later entry overrides an earlier one
+    match = _GITHUB_URL.fullmatch(url.decode("utf-8", "replace"))
+    return f"{match[1]}/{match[2]}".lower() if match else None
+
+
+def _filter_blocks_status(path: Path, timeout: float) -> tuple[bool, str | None]:
+    """(blocked, origin_repo): blocked is True when a git filter with a command is selected
+    by a tracked path of ``path``; origin_repo comes from the same config bytes.
 
     ``git status`` runs that command for a file it has to re-read. The three calls only
     read; each runs with fsmonitor off (``_git``). A driver defined only in a submodule's
@@ -1112,12 +1152,14 @@ def _filter_blocks_status(path: Path, timeout: float) -> bool:
     """
     # shortcut: a filter named only in a submodule's own config is not seen here; the status
     # call's --ignore-submodules=all closes it. Upgrade if submodule state is ever reported.
-    drivers = _filter_drivers(_git(path, *CONFIG_LIST, timeout=timeout, binary=True))
+    config = _git(path, *CONFIG_LIST, timeout=timeout, binary=True)
+    drivers = _filter_drivers(config)
+    origin = _origin_repo(config)
     if not drivers:
-        return False
+        return False, origin
     tracked = _git(path, *LS_FILES, timeout=timeout, binary=True)
     if not tracked:
-        return False
+        return False, origin
     attrs = _git(path, *CHECK_ATTR, timeout=timeout, stdin=tracked, binary=True).split(
         b"\0"
     )
@@ -1125,7 +1167,7 @@ def _filter_blocks_status(path: Path, timeout: float) -> bool:
         attrs.pop()
     if len(attrs) % 3:  # path, attribute, value per tracked path
         raise GitCallFailed("unreadable git attributes")
-    return any(value in drivers for value in attrs[2::3])
+    return any(value in drivers for value in attrs[2::3]), origin
 
 
 def _read_worktree(
@@ -1145,7 +1187,8 @@ def _read_worktree(
         state, row = _failed_worktree(path, packages, name, reason)
         return state, (row, *package_rows)
     try:
-        if _filter_blocks_status(path, timeout):
+        blocked, origin_repo = _filter_blocks_status(path, timeout)
+        if blocked:
             state, row = _failed_worktree(path, packages, name, FILTER_REASON)
             return state, (row, *package_rows)
         raw = _git(path, *ALLOWED_GIT[0], timeout=timeout)
@@ -1154,7 +1197,7 @@ def _read_worktree(
         reason = _unscanned(budget.budget_reason()) if cut else "worktree not readable"
         state, row = _failed_worktree(path, packages, name, reason)
         return state, (row, *package_rows)
-    state = _worktree_state(path, parse_status(raw), packages)
+    state = _worktree_state(path, parse_status(raw), packages, origin_repo)
     return state, (SourceCoverage(name, "read", None, None), *package_rows)
 
 
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 60c611c3b..2ad47e182 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -3252,6 +3252,103 @@ def test_tracked_paths_reach_check_attr_byte_for_byte(sweep_root, patch_git):
     assert check_attr["stdin"] == paths
 
 
+# ===========================================================================================
+# Issue 706 (T7): the branch name and the origin repository in each worktree record
+# ===========================================================================================
+
+BRANCH_CASES = [
+    pytest.param("## main", "main", id="plain"),
+    pytest.param(
+        "## ironbelly/issue-706...origin/ironbelly/issue-706 [ahead 1]",
+        "ironbelly/issue-706",
+        id="ahead",
+    ),
+    pytest.param(
+        "## ironbelly/issue-706...origin/ironbelly/issue-706 [gone]",
+        "ironbelly/issue-706",
+        id="gone",
+    ),
+    pytest.param("## main...origin/main", "main", id="upstream"),
+    pytest.param("## No commits yet on main", "main", id="no-commits"),
+    pytest.param("## HEAD (no branch)", None, id="detached"),
+]
+
+
+@pytest.mark.parametrize(("header", "branch"), BRANCH_CASES)
+def test_status_branch_is_the_name_only(header, branch):
+    assert probes.parse_status(header + "\0").branch == branch
+    state = probes._worktree_state(Path("/w"), probes.parse_status(header + "\0"), ())
+    assert state.branch == branch
+
+
+def _config(url: bytes | None) -> bytes:
+    out = b"file:/x\0core.bare\nfalse\0"
+    if url is not None:
+        out += b"file:.git/config\0remote.origin.url\n" + url + b"\0"
+    return out
+
+
+@pytest.mark.parametrize(
+    ("url", "expected"),
+    [
+        pytest.param(
+            b"https://github.com/IronbellyOrg/IronClaude.git",
+            "ironbellyorg/ironclaude",
+            id="https",
+        ),
+        pytest.param(
+            b"git@github.com:IronbellyOrg/IronClaude.git",
+            "ironbellyorg/ironclaude",
+            id="ssh",
+        ),
+        pytest.param(b"https://example.com/a/b.git", None, id="unrecognised"),
+        pytest.param(b"/srv/git/repo", None, id="local-path"),
+        pytest.param(None, None, id="no-origin"),
+    ],
+)
+def test_origin_repo_from_config_bytes(sweep_root, patch_git, url, expected):
+    patch_git.respond_inspect(sweep_root.root, "config", _config(url))
+    patch_git.respond(sweep_root.root, "## main\0")
+
+    state, row = probes.read_worktree(sweep_root.root, probes.Budget())
+
+    assert row.coverage == "read"
+    assert state.origin_repo == expected
+    assert state.branch == "main"
+
+
+def test_filter_blocked_worktree_has_no_branch_or_origin_repo(sweep_root, patch_git):
+    root = sweep_root.root
+    config = (
+        LFS_CONFIG + b"file:.git/config\0remote.origin.url\nhttps://github.com/A/B\0"
+    )
+    patch_git.respond_inspect(root, "config", config)
+    patch_git.respond_inspect(root, "ls-files", b"a.txt\0")
+    patch_git.respond_inspect(root, "check-attr", SELECTED)
+
+    state, _row = probes.read_worktree(root, probes.Budget())
+
+    assert state.status_read is False
+    assert state.branch is None
+    assert state.origin_repo is None
+
+
+def test_allowed_git_is_unchanged_by_issue_706():
+    assert probes.ALLOWED_GIT == (
+        (
+            "status",
+            "--porcelain=v1",
+            "-z",
+            "--branch",
+            "--untracked-files=all",
+            "--ignore-submodules=all",
+        ),
+        ("config", "--show-origin", "--list", "-z"),
+        ("ls-files", "-z"),
+        ("check-attr", "--stdin", "-z", "filter"),
+    )
+
+
 # ===========================================================================================
 # R3-B1 (FR-010): the path-B time fields
 # ===========================================================================================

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
