diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index 22cd2831e..ac5a22a48 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -90,7 +90,8 @@ class ConfigError(Exception):
     """A configuration, platform, worktree or approvers failure.
 
     ``reason`` is a key of ``audit.REASON_TABLE`` (``config_invalid``,
-    ``approvers_invalid``, ``platform_unsupported`` or ``worktree_invalid``).
+    ``approvers_invalid``, ``approvers_unreadable``, ``platform_unsupported`` or
+    ``worktree_invalid``).
     ``detail`` is a short fixed text for the operator; it never holds a value
     read from the file.
     """
@@ -489,14 +490,152 @@ def approvers_summary(
 
 
 def validate_setup(config: Config) -> frozenset[int]:
-    """Check the worktree, then the approvers file; return the approver ids."""
+    """Check the worktree, then the approvers file; return the approver ids.
+
+    In source mode only the worktree is checked here (no call is made): the list is
+    read from GitHub by ``load_approvers`` inside the cycle, so the ids are empty.
+    """
     if not os.path.isdir(config.worktree):
         raise ConfigError(
             "worktree_invalid", "the worktree is not an existing directory"
         )
+    if config.approvers_source is not None:
+        return frozenset()
     return validate_approvers(config.approvers_file, allow_empty=config.approver_roles)
 
 
+APPROVERS_STALE_S = 3600
+"""Longest age, in seconds, of the saved copy of the approvers list that may stand in
+for a failed read (issue 900, owner decision). The age is taken from the fetch time
+stored in the copy, never from the file's mtime."""
+
+APPROVERS_CACHE_FILE = "approvers-cache.json"
+_CACHE_SCHEMA = 1
+_COMMIT_SHAPE = re.compile(r"[0-9a-f]{40}")
+
+
+@dataclass(frozen=True)
+class ApproversResult:
+    """The static approver ids of one load and where they came from (issue 900)."""
+
+    ids: frozenset[int]
+    commit: str | None
+    """The branch tip commit the list was read at; None for a local file."""
+    origin: str
+    """``file`` (a local file), ``fresh`` (read now) or ``stale`` (the saved copy)."""
+    age_s: int
+    """Seconds since the saved copy was fetched; 0 for ``file`` and ``fresh``."""
+
+
+def _save_approvers_cache(
+    state_dir: Path, blob: github.ApproversBlob, now: datetime
+) -> None:
+    """Save the list as the copy a later failed read may use; a failed write is ignored.
+
+    One JSON object (schema, commit, fetch time, text), written at 0600 to a new file
+    and renamed over the old copy. No copy only means no stale fallback.
+    """
+    raw = {
+        "schema": _CACHE_SCHEMA,
+        "commit": blob.commit,
+        "fetched_at": format_utc(now),
+        "text": blob.data.decode("utf-8"),
+    }
+    tmp = state_dir / f"{APPROVERS_CACHE_FILE}.{uuid4().hex}.tmp"
+    try:
+        fd = os.open(
+            tmp,
+            os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC,
+            0o600,
+        )
+        with os.fdopen(fd, "wb") as handle:
+            handle.write(json.dumps(raw, sort_keys=True).encode("ascii") + b"\n")
+            handle.flush()
+            os.fsync(handle.fileno())
+        os.replace(tmp, state_dir / APPROVERS_CACHE_FILE)
+    except OSError:
+        try:
+            os.unlink(tmp)
+        except OSError:
+            pass
+
+
+def _stale_approvers(config: Config, now: datetime) -> ApproversResult | None:
+    """The saved copy when it is checked, parsed again and not older than the limit.
+
+    The file must pass the owner, mode and no-symlink checks of ``_read_checked_file``;
+    the cached text is parsed like fresh text (cached ids are never trusted
+    unparsed); the age comes from the stored fetch time and must be 0 to
+    ``APPROVERS_STALE_S`` (a time in the future is refused). Anything else is None.
+    """
+    try:
+        raw = json.loads(_read_checked_file(config.state_dir / APPROVERS_CACHE_FILE))
+        commit, text = raw["commit"], raw["text"]
+        if (
+            raw["schema"] != _CACHE_SCHEMA
+            or not isinstance(commit, str)
+            or _COMMIT_SHAPE.fullmatch(commit) is None
+            or not isinstance(text, str)
+        ):
+            return None
+        age = (now - parse_utc(raw["fetched_at"])).total_seconds()
+        if not 0 <= age <= APPROVERS_STALE_S:
+            return None
+        ids = parse_approvers(text.encode("utf-8"), allow_empty=config.approver_roles)
+    except (ConfigError, ValueError, TypeError, KeyError, RecursionError):
+        return None
+    return ApproversResult(ids, commit, "stale", int(age))
+
+
+def load_approvers(
+    config: Config,
+    runner: Runner,
+    timeout_for: Callable[[], float | None],
+    now: datetime,
+    *,
+    write_cache: bool,
+) -> ApproversResult:
+    """Resolve the static approver ids of ``config`` (issue 900); fail closed.
+
+    File mode reads and checks the local file (origin ``file``). Source mode reads
+    the list file from the trusted branch with one shared ``gh`` call (the caller
+    counts it through ``timeout_for``) and parses it (origin ``fresh``); with
+    ``write_cache`` it also saves the copy of ``_save_approvers_cache``. When the
+    read or the text is unusable, a saved copy no older than ``APPROVERS_STALE_S``
+    is used (origin ``stale``); otherwise ``ConfigError("approvers_unreadable")``
+    for a failed read, or ``ConfigError("approvers_invalid")`` for bad text.
+    """
+    source = config.approvers_source
+    if source is None:
+        assert config.approvers_file is not None  # load_config sets exactly one
+        ids = validate_approvers(
+            config.approvers_file, allow_empty=config.approver_roles
+        )
+        return ApproversResult(ids, None, "file", 0)
+    read = github.read_approvers_source(
+        runner, timeout_for, repo=source.repo, branch=source.branch, path=source.path
+    )
+    blob = read.value
+    if isinstance(blob, github.ApproversBlob):
+        try:
+            ids = parse_approvers(blob.data, allow_empty=config.approver_roles)
+        except ConfigError as exc:
+            failure = exc
+        else:
+            if write_cache:
+                _save_approvers_cache(config.state_dir, blob, now)
+            return ApproversResult(ids, blob.commit, "fresh", 0)
+    else:
+        failure = ConfigError(
+            "approvers_unreadable",
+            f"the approvers list could not be read from GitHub ({read.kind})",
+        )
+    stale = _stale_approvers(config, now)
+    if stale is None:
+        raise failure
+    return stale
+
+
 def approver_policy(
     config: Config,
     static_ids: frozenset[int],

diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 6e7d559d8..18ac034d1 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -1213,6 +1213,250 @@ def test_approvers_reasons_exit_codes__issue900():
     assert cycle.resolve_exit(frozenset({3, 2})) == 2
 
 
+# ==============================================================================
+# load_approvers (issue 900, Task 6)
+# ==============================================================================
+
+SRC_COMMIT = "c" * 40
+SRC = cycle.ApproversSource(
+    "IronbellyOrg/IronClaude",
+    "integration",
+    ".github/issue-watch-approvers/IronClaude.txt",
+)
+SRC_ARGV = tuple(github.argv_approvers_source(SRC.repo, SRC.branch, SRC.path))
+LIST_TEXT = "# list\n1001\n2002\n"
+CACHE_NAME = cycle.APPROVERS_CACHE_FILE
+
+
+def _src_config(tmp_path: Path, roles: bool = False) -> cycle.Config:
+    (tmp_path / "state").mkdir(exist_ok=True)
+    return make_config(
+        tmp_path, approvers_file=None, approvers_source=SRC, approver_roles=roles
+    )
+
+
+def _src_reply(text: str = LIST_TEXT, commit: str = SRC_COMMIT):
+    body = {
+        "data": {
+            "repository": {
+                "object": {
+                    "text": text,
+                    "oid": "d" * 40,
+                    "byteSize": len(text.encode()),
+                    "isBinary": False,
+                    "isTruncated": False,
+                },
+                "ref": {"target": {"oid": commit}},
+            }
+        }
+    }
+    return command_result(stdout=json.dumps(body))
+
+
+FAILED_READ = command_result(stderr="boom", returncode=1)
+
+
+def _load(config, reply, now=NOW, write_cache=True):
+    runner = FakeRunner({SRC_ARGV: reply})
+    got = cycle.load_approvers(
+        config, runner, lambda: 30.0, now, write_cache=write_cache
+    )
+    return got, runner
+
+
+def _expect_load(reason, fragment, config, reply, now=NOW):
+    return _expect(
+        reason, fragment, lambda: _load(config, reply, now, write_cache=False)
+    )
+
+
+def test_load_approvers_fresh_read_returns_the_sha_and_writes_the_cache__issue900(
+    tmp_path,
+):
+    config = _src_config(tmp_path)
+    got, runner = _load(config, _src_reply())
+    assert got == cycle.ApproversResult(frozenset({1001, 2002}), SRC_COMMIT, "fresh", 0)
+    assert len(runner.calls) == 1
+    cache = tmp_path / "state" / CACHE_NAME
+    raw = json.loads(cache.read_text())
+    assert raw == {
+        "schema": 1,
+        "commit": SRC_COMMIT,
+        "fetched_at": format_utc(NOW),
+        "text": LIST_TEXT,
+    }
+    assert cache.stat().st_mode & 0o777 == 0o600
+    assert os.listdir(tmp_path / "state") == [CACHE_NAME]
+
+
+def test_load_approvers_failed_fetch_without_a_cache_is_unreadable__issue900(tmp_path):
+    error = _expect_load(
+        "approvers_unreadable", "failed", _src_config(tmp_path), FAILED_READ
+    )
+    assert error.reason == "approvers_unreadable"
+
+
+def test_load_approvers_empty_list_depends_on_the_roles_rule__issue900(tmp_path):
+    reply = _src_reply("# nobody yet\n")
+    _expect_load("approvers_invalid", "no account id", _src_config(tmp_path), reply)
+    got, _ = _load(_src_config(tmp_path, roles=True), reply)
+    assert (got.ids, got.origin, got.commit) == (frozenset(), "fresh", SRC_COMMIT)
+
+
+@pytest.mark.parametrize("text", ["1001\nnot-a-number\n", "octocat\n", "12abc\n"])
+def test_load_approvers_a_bad_line_or_a_name_is_invalid__issue900(tmp_path, text):
+    _expect_load(
+        "approvers_invalid",
+        "not an account id",
+        _src_config(tmp_path),
+        _src_reply(text),
+    )
+
+
+def test_load_approvers_failed_fetch_inside_the_window_uses_the_saved_copy__issue900(
+    tmp_path,
+):
+    config = _src_config(tmp_path)
+    _load(config, _src_reply())
+    got, _ = _load(config, FAILED_READ, NOW + timedelta(seconds=100))
+    assert got == cycle.ApproversResult(
+        frozenset({1001, 2002}), SRC_COMMIT, "stale", 100
+    )
+
+
+def test_load_approvers_the_window_ends_at_the_limit__issue900(tmp_path):
+    config = _src_config(tmp_path)
+    _load(config, _src_reply())
+    edge = NOW + timedelta(seconds=cycle.APPROVERS_STALE_S)
+    got, _ = _load(config, FAILED_READ, edge)
+    assert (got.origin, got.age_s) == ("stale", cycle.APPROVERS_STALE_S)
+    late = edge + timedelta(seconds=1)
+    _expect_load("approvers_unreadable", "failed", config, FAILED_READ, late)
+
+
+def test_load_approvers_a_saved_copy_from_the_future_is_refused__issue900(tmp_path):
+    config = _src_config(tmp_path)
+    _load(config, _src_reply(), NOW + timedelta(seconds=1000))
+    _expect_load("approvers_unreadable", "failed", config, FAILED_READ, NOW)
+
+
+def test_load_approvers_age_comes_from_the_stored_time_not_the_mtime__issue900(
+    tmp_path,
+):
+    config = _src_config(tmp_path)
+    _load(config, _src_reply())
+    cache = tmp_path / "state" / CACHE_NAME
+    os.utime(cache, (1, 1))
+    got, _ = _load(config, FAILED_READ, NOW + timedelta(seconds=5))
+    assert (got.origin, got.age_s) == ("stale", 5)
+
+
+def test_load_approvers_a_symlinked_saved_copy_is_ignored__issue900(tmp_path):
+    config = _src_config(tmp_path)
+    _load(config, _src_reply())
+    cache = tmp_path / "state" / CACHE_NAME
+    real = tmp_path / "real-cache"
+    cache.rename(real)
+    cache.symlink_to(real)
+    _expect_load("approvers_unreadable", "failed", config, FAILED_READ)
+
+
+def test_load_approvers_a_group_writable_saved_copy_is_ignored__issue900(tmp_path):
+    config = _src_config(tmp_path)
+    _load(config, _src_reply())
+    (tmp_path / "state" / CACHE_NAME).chmod(0o660)
+    _expect_load("approvers_unreadable", "failed", config, FAILED_READ)
+
+
+@pytest.mark.parametrize(
+    "tamper",
+    [
+        {"text": "octocat\n"},
+        {"text": "# nobody\n"},
+        {"commit": "not-a-sha"},
+        {"schema": 2},
+        {"fetched_at": "yesterday"},
+    ],
+)
+def test_load_approvers_a_tampered_saved_copy_is_never_trusted__issue900(
+    tmp_path, tamper
+):
+    config = _src_config(tmp_path)
+    _load(config, _src_reply())
+    cache = tmp_path / "state" / CACHE_NAME
+    raw = json.loads(cache.read_text())
+    cache.write_text(json.dumps({**raw, **tamper}))
+    cache.chmod(0o600)
+    _expect_load("approvers_unreadable", "failed", config, FAILED_READ)
+
+
+def test_load_approvers_invalid_fresh_text_falls_back_to_the_saved_copy__issue900(
+    tmp_path,
+):
+    config = _src_config(tmp_path)
+    _load(config, _src_reply())
+    got, _ = _load(config, _src_reply("octocat\n"), NOW + timedelta(seconds=60))
+    assert (got.origin, got.ids, got.age_s) == ("stale", frozenset({1001, 2002}), 60)
+
+
+def test_load_approvers_invalid_fresh_text_without_a_copy_is_invalid__issue900(
+    tmp_path,
+):
+    _expect_load(
+        "approvers_invalid",
+        "not an account id",
+        _src_config(tmp_path),
+        _src_reply("x\n"),
+    )
+
+
+def test_load_approvers_without_write_cache_leaves_the_state_dir_alone__issue900(
+    tmp_path,
+):
+    config = _src_config(tmp_path)
+    before = sorted(os.listdir(tmp_path / "state"))
+    got, _ = _load(config, _src_reply(), write_cache=False)
+    assert got.origin == "fresh"
+    assert sorted(os.listdir(tmp_path / "state")) == before == []
+
+
+def test_load_approvers_failed_cache_write_only_loses_the_fallback__issue900(tmp_path):
+    config = _src_config(tmp_path)
+    (tmp_path / "state").rmdir()  # the copy cannot be written
+    got, _ = _load(config, _src_reply())
+    assert (got.origin, got.ids) == ("fresh", frozenset({1001, 2002}))
+
+
+def test_load_approvers_file_mode_is_the_old_behaviour__issue900(tmp_path):
+    config = make_config(tmp_path)
+    runner = FakeRunner({})
+    got = cycle.load_approvers(config, runner, lambda: 30.0, NOW, write_cache=True)
+    assert got == cycle.ApproversResult(frozenset({APPROVER_ID}), None, "file", 0)
+    assert runner.calls == []
+    assert not (tmp_path / "state").exists()
+    bad = tmp_path / "bad"
+    bad.write_text("octocat\n")
+    bad.chmod(0o600)
+    _expect(
+        "approvers_invalid",
+        "not an account id",
+        lambda: cycle.load_approvers(
+            replace(config, approvers_file=bad),
+            runner,
+            lambda: 30.0,
+            NOW,
+            write_cache=False,
+        ),
+    )
+
+
+def test_validate_setup_in_source_mode_checks_only_the_worktree__issue900(tmp_path):
+    config = _src_config(tmp_path)
+    assert cycle.validate_setup(config) == frozenset()
+    gone = replace(config, worktree=tmp_path / "no-such-worktree")
+    _expect("worktree_invalid", "worktree", cycle.validate_setup, gone)
+
+
 # ==============================================================================
 # resolve_exit and exit_for (design 4.3, OD-10, DF-41)
 # ==============================================================================


Codegraph context
index_state: error
checked_at: 2026-12-04T03:58:13Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-900
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff:
Dependents of cycle.validate_setup that are not in this task's touched files (the plan hands each to a later task; in file mode their behaviour is unchanged and the existing tests pass):
- src/superclaude/cli/issue_watch/cycle.py _Cycle.run (about line 1124) calls validate_setup and builds the static snapshot from its ids: Task 7 changes it so source mode reads the list in _steps. Until Task 7, a source-mode cycle gets an empty id set from validate_setup.
- src/superclaude/cli/issue_watch/first_run.py:234 and src/superclaude/cli/issue_watch/cli.py:295-296 (validate_setup, then approvers_summary on config.approvers_file): Task 8 moves both to load_approvers.
- src/superclaude/cli/issue_pipeline/cli.py (_load_stage_inputs, _load_claim_inputs) call cycle.validate_approvers directly: Task 8.
New names with no dependents yet: load_approvers, ApproversResult, APPROVERS_STALE_S, APPROVERS_CACHE_FILE.
