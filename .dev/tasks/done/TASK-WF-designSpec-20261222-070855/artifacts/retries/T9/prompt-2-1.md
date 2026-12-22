571205c47ba30b652cf22ee4dbc8a8e59a72126f
Review one task for spec compliance.

Task brief: ## Task 9: Write the runner, bounds, byte-safety and format tests

Depends on: Task 5

Add to `tests/hooks/test_launch_level_pre_push.py` the tests that need the fake-git seam and special inputs: five fake-git cases `pathcheck_git_missing`, `pathcheck_git_timeout`, `pathcheck_git_exit_128`, `pathcheck_log_fails_after_output` (a fake that prints part of a list and exits non-zero, which must refuse and never read as "nothing ignored") and `pathcheck_output_over_cap`; `budget_resets_imported_seconds` (the push runs with `SECONDS=-100000` exported and a sleeping fake git must still hit the 30-second total) and `budget_shrinks_per_call`; `cap_is_complete` at limit minus one, limit and limit plus one bytes with grandfathered paths first and the forbidden path last; `hostile_home_config` (a `~/.gitconfig` in the temporary HOME that sets `core.fsmonitor` to a command that would write a marker file, `diff.renames=true`, a `log.*` setting and a `core.excludesFile` with negations: no marker, same verdict); `refused_replace_ref_substitute`; byte safety, each test committing a file whose name the committed ignore rules match, so that a refusal is not vacuous: `path_named_rc0` and `path_leading_colon` refuse `L2-IGNORED` naming the path, `path_with_newline` refuses `L2-IGNORED` showing "a path" and not the raw name, and `path_below_symlinked_folder` and `path_in_submodule` (the git call exits 128) refuse `L2-PATHS-UNKNOWN` with the why `git failed`; stdin chunk boundaries at 4095, 4096 and 4097 bytes for the hook's 4096-byte reader (hook lines 215-236); `no_write_no_network` (the test runs the hook directly on a recorded stdin, as `tests/hooks/test_launch_level_pre_push_records.py` lines 222-236 does, with a private empty `TMPDIR` and a temporary HOME: listings and bytes of the repository index, config and files, of HOME and of that `TMPDIR` match before and after a refused run and an allowed run; a run through `git push` is not compared, because the push writes the remote and the `Repo` fixture writes step files, `tests/hooks/test_launch_level_pre_push.py` line 291); and extend `test_t24_no_bypass_hint_in_any_refusal` (line 1117, regex `BYPASS` at lines 59-61) to the three new codes `L2-IGNORED`, `L2-IGNORE-RULES` and `L2-PATHS-UNKNOWN`.

Acceptance criteria:
- T9.AC1: Each test named above exists; each refusal test asserts the code the source's refusal table gives that case: `L2-PATHS-UNKNOWN` with its stated why for the fake-git, budget, over-cap, symlink and submodule cases, and `L2-IGNORED` for the leaked-path byte-name cases; `test_t24_no_bypass_hint_in_any_refusal` covers the three new codes.
- T9.AC2: The `pathcheck_log_fails_after_output` case proves a half-failed list is a refusal; the over-cap case proves the stage never returns a partial verdict.
- T9.AC3: The tests that need the `L2_GIT=` seam are marked to run only once the hook has that line (Task 10 completes them); the rest fail against the unchanged hook, with the summary appended to `./artifacts/t7-v4-failures.md`.
Global constraints: ## Constraints

- Scope: the only behaviour change is one new stage, `l2_paths`, in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` and its byte-equal plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`. The first-layer guard `src/superclaude/hooks/scripts/launch-level-guard.sh` (version 6) is not edited; its xargs and parallel refusal (lines 324-327) and its tests (`tests/hooks/test_launch_level_guard.py` lines 2403-2411) stay as they are. No pre-commit hook, no change to the claim's install logic in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` except the version constant, no unknown-actor policy change, no content scanning, no network call from the hook, no file written by the hook.
- Owner choices: the five open owner decisions of the source (new-ref route, unknown actors, stale-hook replacement, a `.gitignore` negation for issue logs, residual sentences) are built at their recommended defaults, which keep today's behaviour. Nothing in this plan waits on an owner answer; a non-default choice is a separate change.
- Source of truth: edit `src/superclaude/` and `plugins/superclaude/` only. `.claude/` holds gitignored copies made by `make sync-dev`; nothing under `.claude/` is ever staged.
- Python and tests: all Python runs through `uv run` (`uv run pytest <path> -v`); never `python -m`, bare `pip` or `python script.py`.
- The agent's own shell runs under the launch guard, which refuses forced adds and other git forms. Every git operation of a test (preparing leak shapes with `git add -f`, plumbing commits, probes) runs inside pytest through Python `subprocess`, the way the `Repo` fixture in `tests/hooks/test_launch_level_pre_push.py` already does; the plan never asks the agent to run a forced add in its own shell.
- Test environment and evidence: a red gate is fixed by fixing the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as mode 755). Run one full test run alone, in the background, and wait on the process itself or bound the wait. Keep only the summary and failure lines of full test runs as evidence in `./artifacts/` (never a whole verbose log). A failure that remains is shown to fail identically on a clean copy of `origin/integration` and is named.
- Git: feature branch only, never `master` or `main`; `.dev/tasks/` is staged by the executor; no commit or push happens inside these tasks.
- Every behavioural test is written before the hook change and must fail against the version 4 hook; a probe that contradicts the source's design records the fallback named in the source's probe table and the later tasks follow it.
- Version constants move with the hook: Task 10 changes `L2_VERSION_LINE` in `orca_worktree.py` and in the `tests/cli` install-hooks test file together with the hook's own version line, so the `Repo` fixture can still install the hook. From Task 10 until Task 14 re-pins the sha256, exactly two digest-pin tests are expected to fail because the hook bytes change with every edit: `test_t23_hook_sha256_pinned_with_version_line` in `tests/hooks/test_launch_level_pre_push.py` and the sha256 pin test of the `tests/cli` install-hooks test file. Every pytest acceptance of Tasks 10 to 12 that runs `tests/hooks/test_launch_level_pre_push.py` adds `-k "not test_t23_hook_sha256_pinned_with_version_line"`; the pin tests of the `tests/cli` folder are run only in Tasks 13 and 14, selected with `-k "launch_level_pre_push_script"`, and show the sha256 pin failing until Task 14.
- Shell commands and the launch guard: the agent's shell refuses any command whose text contains the name of the install-hooks test file (the guard reads it as tampering with hooks). No shell command in any task names that file: run the `tests/cli` folder (`uv run pytest tests/cli -q`) or select with `-k`, and read or edit the file only with the file tools. If a file tool is also refused for it, stop that task, report blocked with the guard's text and do not work around it.
Start sha: 571205c47ba30b652cf22ee4dbc8a8e59a72126f
Diff against the start snapshot: diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index 9f5f72e9f..c22d5d523 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -1114,7 +1114,7 @@ def test_t23_hook_sha256_pinned_with_version_line():
     assert hashlib.sha256(HOOK.read_bytes()).hexdigest() == sha
 
 
-def test_t24_no_bypass_hint_in_any_refusal(repo):
+def test_t24_no_bypass_hint_in_any_refusal(repo, make):
     stub_lines = [
         '{"status": "governed", "session_id": "old"}\n',
         '{"status": "unknown"}\n',
@@ -1143,6 +1143,16 @@ def test_t24_no_bypass_hint_in_any_refusal(repo):
     for err in errors:
         for line in err.splitlines():
             assert not BYPASS.search(line), line
+    # One refusal of each code of issue 1169 (L2-IGNORED, L2-IGNORE-RULES and
+    # L2-PATHS-UNKNOWN): exactly one coded line, every hook line starts with the prefix P,
+    # and no line of the push output (git's own lines included) matches the bypass words.
+    for code, err in new_refusal_errors(make).items():
+        coded = [line for line in err.splitlines() if code in line]
+        assert len(coded) == 1, (code, err)
+        for line in err.splitlines():
+            assert not BYPASS.search(line), line
+            if "L2-" in line:
+                assert line.startswith(P), line
     spec = importlib.util.spec_from_file_location("orca_worktree_t24", ORCA)
     module = importlib.util.module_from_spec(spec)
     sys.modules[spec.name] = module  # dataclasses need it
@@ -2136,3 +2146,582 @@ def test_allowed_tool_folder_rules(repo):
     (r,) = governed_full_submit(repo, [push("feature")])
     allowed(r)
     assert repo.remote_ref("feature") == new
+
+
+# --- issue 1169: runner, bounds, byte-safety and format tests (written before version 5) --
+# Task 9. Probe decisions followed: F11 (an info/grafts file refuses), F12 (the runner
+# carries no --literal-pathspecs) and F15 (check-ignore gets "./<path>"; a submodule path is
+# no exit-128 case) of .dev/tasks/<plan>/artifacts/t4-probe-decisions.md.
+needs_seam = pytest.mark.skipif(
+    not HOOK_HAS_SEAM,
+    reason="the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it",
+)
+CAP = 1024 * 1024  # the candidate-list cap of the design: 1 MiB with separators
+GOVERNED_JSON = '{"status": "governed", "session_id": "old"}\n'
+# The first words of the fake git below: skip the runner's global options (-c <v>, -C <v>,
+# --no-pager, --literal-pathspecs, ...) to find the subcommand.
+STUB_HEAD = r"""#!/bin/bash
+args=("$@")
+i=0
+while (( i < $# )); do
+  case ${args[i]} in -c|-C) i=$((i + 2)) ;; -*) i=$((i + 1)) ;; *) break ;; esac
+done
+sub=${args[i]:-}
+"""
+
+
+def update_leak(repo):
+    """Publish ``feature``, then commit .env on it: a governed update push that adds it."""
+    old = publish_feature(repo)
+    leak = prepare_leak(repo, "plumbing")
+    assert_in_commit(repo, leak, ".env")
+    return old, leak
+
+
+def git_stub(repo, body=""):
+    """Install a fake git that logs each call, runs ``body``, else the real git.
+
+    Returns the file that lists the subcommands called, in order (see ``calls_made``); a
+    sibling file ``<name>.args`` holds each call's full argument line (see ``full_calls``).
+    """
+    calls = repo.tmp / "fake-git.calls"
+    script = repo.tmp / "fake-git"
+    args = calls.with_name(calls.name + ".args")
+    record = f"printf '%s\\037' \"$@\" >> {q(args)}; echo >> {q(args)}\n"
+    text = (
+        STUB_HEAD
+        + f'echo "$sub" >> {q(calls)}\n'
+        + record
+        + body
+        + 'exec /usr/bin/git "$@"\n'
+    )
+    script.write_text(text)
+    script.chmod(0o755)
+    install_fake_git(repo, script)
+    return calls
+
+
+def calls_made(calls):
+    return calls.read_text().split() if calls.exists() else []
+
+
+def full_calls(calls):
+    """Every recorded call as its list of arguments (the runner's options included)."""
+    args = calls.with_name(calls.name + ".args")
+    rows = args.read_text().split("\n") if args.exists() else []
+    return [row.split("\x1f")[:-1] for row in rows if row]
+
+
+def split_call(args):
+    """Split one call into (options before the subcommand, subcommand)."""
+    i = 0
+    while i < len(args) and args[i].startswith("-"):
+        i += 2 if args[i] in ("-c", "-C") else 1
+    return args[:i], args[i] if i < len(args) else ""
+
+
+def timed_stub(repo, sleeps):
+    """A fake git whose n-th call sleeps ``sleeps[n-1]`` seconds, then runs the real git.
+
+    Returns the file that counts the calls made.
+    """
+    count = repo.tmp / "fake-git.count"
+    body = (
+        f"n=$(( $(cat {q(count)} 2>/dev/null || echo 0) + 1 ))\n"
+        f"echo $n > {q(count)}\n"
+        f"d=(0 {' '.join(map(str, sleeps))})\n"
+    ) + 'sleep "${d[$n]:-0}"\n'
+    git_stub(repo, body)
+    return count
+
+
+def candidate_list(total, last=b".env"):
+    """NUL-terminated unique clean paths, exactly ``total`` bytes, ``last`` as the final one."""
+    rest = total - len(last) - 1
+    full, odd = divmod(rest, 64)
+    assert odd == 0 or odd >= 7, (total, odd)  # a tiny record could not stay unique
+    sizes = [64] * full + ([odd] if odd else [])
+    records = [f"{i:05d}".ljust(size - 1, "x").encode() for i, size in enumerate(sizes)]
+    data = b"".join(record + b"\0" for record in records) + last + b"\0"
+    assert len(data) == total and len(set(records)) == len(records)
+    return data
+
+
+def list_stub(repo, total):
+    """A fake git whose ``log`` prints a candidate list of ``total`` bytes, .env last."""
+    listing = repo.tmp / "candidates.bin"
+    listing.write_bytes(candidate_list(total))
+    return git_stub(
+        repo, f"if [[ $sub == log ]]; then /usr/bin/cat {q(listing)}; exit 0; fi\n"
+    )
+
+
+# --- runner: git missing, hung, failing, failing after output, output over the cap -----
+@needs_seam
+def test_pathcheck_git_missing(repo):
+    # The hook's git is not there: the timeout wrapper exits 127, which is a refusal.
+    update_leak(repo)
+    install_fake_git(repo, repo.tmp / "no-such-git")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "git missing")
+
+
+@needs_seam
+def test_pathcheck_git_timeout(repo):
+    # A git that hangs is cut off at the 10-second per-call cap (the test takes ~10 s).
+    update_leak(repo)
+    git_stub(repo, "exec /usr/bin/sleep 60\n")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "git timed out")
+
+
+@needs_seam
+def test_pathcheck_git_exit_128(repo):
+    # A git that dies with status 128 (fatal) is a refusal, not an empty answer.
+    update_leak(repo)
+    git_stub(repo, "exit 128\n")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "git failed")
+
+
+@needs_seam
+def test_pathcheck_log_fails_after_output(repo):
+    # `log` prints part of a list (a harmless path, not the leak) and then fails: the
+    # half-written list must refuse. Read as "nothing ignored" the push would publish .env.
+    update_leak(repo)
+    calls = git_stub(
+        repo, "if [[ $sub == log ]]; then printf 'plain.txt\\0'; exit 3; fi\n"
+    )
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "git failed")
+    assert "log" in calls_made(calls)  # the stages before it passed on the real git
+    assert "check-ignore" not in calls_made(
+        calls
+    )  # no verdict was drawn from the half list
+    assert repo.remote_ref("feature") != repo.git("rev-parse", "feature")
+
+
+@needs_seam
+def test_pathcheck_output_over_cap(repo):
+    # A list far over the cap refuses with no partial verdict: the leak is the last path,
+    # past any cut-off, so a stage that judged the first part would let the push through.
+    update_leak(repo)
+    calls = list_stub(repo, 2 * CAP)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "output too large")
+    assert "log" in calls_made(calls) and "check-ignore" not in calls_made(calls)
+
+
+@needs_seam
+@pytest.mark.parametrize("delta", [-1, 0, 1], ids=["limit-1", "limit", "limit+1"])
+def test_cap_is_complete(repo, delta):
+    # Grandfathered-size filler first and the forbidden path last: at or under the cap the
+    # whole list is judged and .env is found; one byte over the cap refuses outright.
+    update_leak(repo)
+    list_stub(repo, CAP + delta)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    if delta > 0:
+        paths_unknown(r, "output too large")
+    else:
+        ignored(r, ".env")
+
+
+# --- budget: 30 s in total, never more than the time that is left ---------------------
+SECONDS_STEP = "env SECONDS=-100000 " + push("feature")
+
+
+@needs_seam
+def test_budget_resets_imported_seconds(repo):
+    # The push runs with SECONDS=-100000 exported (bash imports it, probe 14). The stage
+    # resets the counter, so four slow calls (29.2 s in all) leave under 2 s of the 30 and
+    # the fifth call is refused. With the imported value the budget would never end and
+    # the push would end in L2-IGNORED instead. Takes ~30 s.
+    update_leak(repo)
+    count = timed_stub(repo, [9.5, 9.5, 7.5, 2.7])
+    (r,) = governed_full_submit(repo, [SECONDS_STEP])
+    paths_unknown(r, "budget exhausted")
+    assert count.read_text().strip() == "4"  # the fifth call was never made
+
+
+@needs_seam
+def test_budget_shrinks_per_call(repo):
+    # After 26 s the next call may take only the 4 s that are left, not the 10 s cap: a
+    # call that needs 6 s is cut off ("git timed out"). With a fixed 10 s per call it would
+    # finish and the push would end in "budget exhausted" at the fifth call. Takes ~30 s.
+    update_leak(repo)
+    count = timed_stub(repo, [9.5, 9.5, 7.0, 6.0])
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "git timed out")
+    assert count.read_text().strip() == "4"
+
+
+# --- the user's own git configuration cannot change the verdict or run a program --------
+def test_hostile_home_config(repo):
+    marker = repo.tmp / "fsmonitor.ran"
+    program = repo.tmp / "fsmonitor-hook"
+    program.write_text(f"#!/bin/bash\n: > {q(marker)}\nexit 0\n")
+    program.chmod(0o755)
+    excludes = repo.tmp / "global-excludes"
+    excludes.write_text("!.env\n!*.log\n!secrets/\n!logs/\n")
+    (repo.home / ".gitconfig").write_text(
+        f"[core]\n\tfsmonitor = {program}\n\texcludesFile = {excludes}\n"
+        "[diff]\n\trenames = true\n"
+        "[log]\n\tshowRoot = false\n\tshowSignature = true\n\tdecorate = full\n"
+    )
+    update_leak(repo)
+    # Control: the planted command really runs for a git that reads this config, so the
+    # absence of the marker after the push proves the hook's runner switched it off.
+    live = {k: v for k, v in repo.env.items() if k != "GIT_CONFIG_GLOBAL"}
+    subprocess.run(
+        ["git", "-C", str(repo.work), "status", "--porcelain"],
+        env=live,
+        capture_output=True,
+        timeout=20,
+    )
+    assert marker.exists(), "control: the planted core.fsmonitor command never ran"
+    marker.unlink()
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, ".env")  # same verdict as with an empty global configuration
+    assert not marker.exists()
+
+
+def test_refused_replace_ref_substitute(repo):
+    # `git replace` shows an innocent commit in place of the leak commit; the push still sends
+    # the real object, so the hook must read history without replacements.
+    old, leak = update_leak(repo)
+    innocent = repo.git("commit-tree", old + "^{tree}", "-p", old, "-m", "innocent")
+    repo.git("replace", leak, innocent)
+    assert (
+        repo.git("ls-tree", leak, "--", ".env") == ""
+    )  # a replacing reader sees no leak
+    assert_in_commit_real(repo, leak, ".env")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, ".env")
+    assert repo.remote_ref("feature") == old
+
+
+def assert_in_commit_real(repo, commit, path):
+    """assert_in_commit with replace refs switched off (what the push sends)."""
+    listed = repo.git("--no-replace-objects", "ls-tree", commit, "--", path)
+    assert listed.endswith("\t" + path), (commit, path, listed)
+
+
+# --- history grafts are not disabled by the runner: refuse when the file exists --------
+def test_refused_grafts_present(repo):
+    # F11: GIT_NO_REPLACE_OBJECTS does not switch info/grafts off, so the stage refuses at
+    # once when the common git directory holds one (here a harmless, no-op graft line).
+    old, leak = update_leak(repo)
+    (repo.work / ".git/info/grafts").write_text(f"{leak} {old}\n")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "history grafts present")
+    assert repo.remote_ref("feature") == old
+
+
+@needs_seam
+def test_refused_grafts_present_before_the_object_stage(repo):
+    # The grafts refusal comes before any git call that reads objects.
+    old, leak = update_leak(repo)
+    (repo.work / ".git/info/grafts").write_text(f"{leak} {old}\n")
+    calls = git_stub(repo)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "history grafts present")
+    assert not {"cat-file", "log", "diff", "check-ignore"} & set(calls_made(calls))
+
+
+@needs_seam
+def test_runner_flags_literal_pathspecs_only_on_the_allowance(repo):
+    # F12: the constant-glob calls (diff, log, ls-files) and check-ignore must run without
+    # --literal-pathspecs (with it the glob matches nothing, a silent fail-open, and
+    # check-ignore exits 128). Only the P6 allowance `ls-tree` carries it, as the first
+    # option after the runner's `-C <worktree>`. The push re-adds a published ignored file,
+    # so the allowance is reached. Every call carries the fixed runner options.
+    published_ignored(repo)
+    repo.git("rm", "-q", "keep.env")
+    repo.git("commit", "-q", "-m", "delete keep.env")
+    new = commit_file(repo, "keep.env", SECRET + "again\n", force=True)
+    calls = git_stub(repo)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+    rows = [(*split_call(args), args) for args in full_calls(calls)]
+    assert rows, "the stage made no git call"
+    subs = {sub for _, sub, _ in rows}
+    assert {"diff", "log", "ls-files", "ls-tree"} <= subs, subs
+    work = os.path.realpath(repo.work)
+    for opts, sub, args in rows:
+        assert any(
+            opts[i : i + 2] == ["-c", "core.fsmonitor=false"] for i in range(len(opts))
+        ), args
+        assert "--no-pager" in opts, args
+        roots = [opts[i + 1] for i, o in enumerate(opts) if o == "-C"]
+        assert [os.path.realpath(x) for x in roots] == [work], args
+        if sub in ("diff", "log", "ls-files", "check-ignore"):
+            assert "--literal-pathspecs" not in args, args
+        if "--literal-pathspecs" in opts:
+            assert sub == "ls-tree", args
+            at = opts.index("-C")
+            assert opts[at + 2 :] == ["--literal-pathspecs"], (
+                args
+            )  # right after -C <wt>
+    assert any("--literal-pathspecs" in opts for opts, _, _ in rows)
+
+
+# --- byte safety: odd path names that the ignore rules match -----------------------------
+def commit_exact(repo, name, text=SECRET):
+    """Force-add ``name`` as a literal path (any bytes but NUL) and commit it."""
+    path = repo.work / name
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(text)
+    repo.git("--literal-pathspecs", "add", "-f", "--", name)
+    repo.git("commit", "-q", "-m", "add " + repr(name))
+    return repo.git("rev-parse", "HEAD")
+
+
+def tree_names(repo, commit):
+    return repo.git("ls-tree", "-r", "--name-only", "-z", commit).split("\0")
+
+
+def ignores(repo, name):
+    """True when the repository's rules match ``name`` (read as a literal path)."""
+    done = subprocess.run(
+        [
+            "git",
+            "-C",
+            str(repo.work),
+            "check-ignore",
+            "-q",
+            "--no-index",
+            "--",
+            "./" + name,
+        ],
+        env=repo.env,
+        capture_output=True,
+        timeout=20,
+    )
+    return done.returncode == 0
+
+
+def byte_leak(repo, name, rule=None):
+    """Publish ``feature`` (with an extra rule line if given), then commit ``name`` on it."""
+    if rule:
+        publish_with(repo, ".gitignore", RULES + rule + "\n")
+    else:
+        publish_feature(repo)
+    commit = commit_exact(repo, name)
+    assert name in tree_names(repo, commit), (name, commit)
+    assert ignores(repo, name), (
+        name
+    )  # the committed rules match it: a refusal is not vacuous
+    return commit
+
+
+def test_path_named_rc0(repo):
+    # A file named like a status line ("rc=0"): status travels out of band, never in the data.
+    byte_leak(repo, "rc=0", rule="rc=0")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, "rc=0")
+    assert repo.remote_ref("feature") != repo.git("rev-parse", "feature")
+
+
+def test_path_leading_colon(repo):
+    # F15: the rule ":*.key" matches ":x.key" but not the stripped name "x.key". A
+    # check-ignore fed the bare name reads ":x.key" as pathspec magic, so it asks about
+    # "x.key", says "not ignored" and the push would go through. Only the "./" prefix
+    # (":x.key" fed as "./:x.key") finds the rule. The name shown has the prefix stripped.
+    byte_leak(repo, ":x.key", rule=":*.key")
+    bare = subprocess.run(
+        [
+            "git",
+            "-C",
+            str(repo.work),
+            "check-ignore",
+            "-q",
+            "--no-index",
+            "--",
+            ":x.key",
+        ],
+        env=repo.env,
+        capture_output=True,
+        timeout=20,
+    )
+    assert bare.returncode == 1, bare  # the bare name is NOT reported ignored
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, ":x.key")
+
+
+def test_path_with_newline(repo):
+    # A newline in a name cannot be shown in one line: the message says "a path".
+    byte_leak(repo, "a\nb.log")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, "a path")
+    assert "b.log" not in r.err
+
+
+def test_path_below_symlinked_folder(repo):
+    # The tip holds link/f.log, but on disk "link" is a symlink: check-ignore exits 128
+    # ("beyond a symbolic link"), which is a refusal and never "nothing ignored".
+    publish_feature(repo)
+    commit = commit_exact(repo, "link/f.log")
+    assert "link/f.log" in tree_names(repo, commit)
+    shutil.rmtree(repo.work / "link")
+    (repo.work / "link").symlink_to(repo.tmp)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "git failed")
+    assert repo.remote_ref("feature") == repo.rules_oid
+
+
+def test_path_in_submodule(repo):
+    # Probe 15 (F15): a path inside a submodule is no exit-128 case ("log" never lists one;
+    # it lists the gitlink and .gitmodules), so the design's L2-PATHS-UNKNOWN does not
+    # exist. What can be pushed is a gitlink whose NAME the rules match: that is refused.
+    publish_feature(repo)
+    repo.git("update-index", "--add", "--cacheinfo", f"160000,{'1' * 40},vendor.log")
+    repo.git("commit", "-q", "-m", "add a submodule named like an ignored file")
+    commit = repo.git("rev-parse", "HEAD")
+    assert repo.git("ls-tree", commit, "--", "vendor.log").startswith("160000 commit ")
+    assert ignores(repo, "vendor.log")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, "vendor.log")
+    assert repo.remote_ref("feature") == repo.rules_oid
+
+
+# --- stdin chunk boundaries of the 4096-byte reader (a guard: v4 reads the same way) ---
+A40, Z40 = "a" * 40, "0" * 40
+PROT_REC = f"refs/heads/feature {A40} refs/heads/main {Z40}"
+PAD_BASE = f"refs/heads/ {A40} refs/heads/feature {Z40}"
+
+
+def pad_record(length):
+    """A valid record of ``length`` bytes (no newline) for the unprotected refs/heads/feature."""
+    assert length > len(PAD_BASE)
+    return f"refs/heads/{'p' * (length - len(PAD_BASE))} {A40} refs/heads/feature {Z40}"
+
+
+def chunk_stream(layout, total):
+    """Records of ``total`` bytes: one protected record and one padding record."""
+    if layout == "pad_then_protected":
+        text = pad_record(total - len(PROT_REC) - 2) + "\n" + PROT_REC + "\n"
+    elif layout == "protected_then_pad":
+        text = PROT_REC + "\n" + pad_record(total - len(PROT_REC) - 2) + "\n"
+    else:  # the last record has no newline
+        text = pad_record(total - len(PROT_REC) - 1) + "\n" + PROT_REC
+    assert len(text) == total, (layout, total, len(text))
+    return text
+
+
+def governed_stub(repo):
+    """The selector prints a governed actor whose level record is `worktree` (set at init)."""
+    repo.stub(GOVERNED_JSON)
+
+
+def run_hook(repo, stream, env=None):
+    """Run the installed hook as git does: records on stdin, cwd the work tree top."""
+    return subprocess.run(
+        [str(repo.hook), "origin", "x"],
+        input=stream.encode(),
+        env=env or repo.env,
+        cwd=repo.work,
+        capture_output=True,
+        timeout=60,
+    )
+
+
+@pytest.mark.parametrize(
+    "layout", ["pad_then_protected", "protected_then_pad", "no_final_newline"]
+)
+def test_stdin_chunk_boundaries(repo, layout):
+    # The reader takes 4096 bytes at a time. A stream of 4095, 4096 or 4097 bytes puts the
+    # chunk edge before, at and inside the last record; the outcome must not change: the
+    # protected record is found and no record is cut or split (that would be exit 2 or 0).
+    governed_stub(repo)
+    want = (
+        1,
+        b"",
+        (
+            f"{P} L2-PROTECTED: a governed launch session may not push to refs/heads/main; "
+            "the whole push was refused. A person releases the session as the claim's "
+            "launch result describes.\n"
+        ).encode(),
+    )
+    seen = {}
+    for size in (4095, 4096, 4097):
+        done = run_hook(repo, chunk_stream(layout, size))
+        seen[size] = (done.returncode, done.stdout, done.stderr)
+    assert seen == {4095: want, 4096: want, 4097: want}, seen
+
+
+# --- no file written, no network used ------------------------------------------------------
+def tree_state(root):
+    """Listing and bytes of everything under ``root``: names, modes, sizes, times, hashes."""
+    rows = []
+    for path in [root, *sorted(root.rglob("*"))]:
+        st = path.lstat()
+        if path.is_symlink():
+            digest = os.readlink(path)
+        elif path.is_file():
+            digest = hashlib.sha256(path.read_bytes()).hexdigest()
+        else:
+            digest = ""
+        rows.append(
+            (
+                str(path.relative_to(root)),
+                st.st_mode,
+                st.st_size,
+                st.st_mtime_ns,
+                digest,
+            )
+        )
+    return rows
+
+
+def test_no_write_no_network(repo):
+    # Run the hook directly on recorded stdin (a push through `git push` writes the remote
+    # and the fixture writes step files). Everything under the fixture's directory (the
+    # clone with its index and config, HOME, the remote, a private empty TMPDIR) must be
+    # the same, byte for byte and time for time, after a refused run and after an allowed
+    # run. A fetch (lazy or not) would change the clone, FETCH_HEAD or the remote refs.
+    old = publish_feature(repo)
+    clean = commit_file(repo, "plain.txt")
+    leak = commit_file(repo, ".env", SECRET, force=True)
+    governed_stub(repo)
+    private = repo.tmp / "private-tmp"
+    private.mkdir()
+    env = dict(repo.env, TMPDIR=str(private))
+    refused = f"refs/heads/feature {leak} refs/heads/feature {old}\n"
+    clear = f"refs/heads/feature {clean} refs/heads/feature {old}\n"
+    line = (
+        f"{P} L2-IGNORED: a governed launch session may not push .env, which the ignore "
+        "rules match and which a pushed commit adds; the whole push was refused. A person "
+        "reviews and pushes.\n"
+    ).encode()
+    for stream, want in ((refused, (1, b"", line)), (clear, (0, b"", b""))):
+        before = tree_state(repo.tmp)
+        done = run_hook(repo, stream, env)
+        assert (done.returncode, done.stdout, done.stderr) == want
+        assert tree_state(repo.tmp) == before
+        assert list(private.iterdir()) == []
+
+
+# --- one refusal of each new code, for test_t24_no_bypass_hint_in_any_refusal ----------------
+def new_refusal_errors(make):
+    """The push output of one refusal per new code, from the e2e and rule-trust builders."""
+    errors = {}
+    repo = make("ignored")
+    prepare_leak(repo, "plumbing")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    errors["L2-IGNORED"] = r.err
+    repo = make("rules")
+    publish_feature(repo)
+    (repo.work / ".gitignore").write_text(RULES + "!.env\n")
+    repo.git("commit", "-q", "-a", "-m", "negate the .env rule")
+    commit_file(repo, ".env", SECRET)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    errors["L2-IGNORE-RULES"] = r.err
+    repo = make("unknown")
+    seed_rules(repo)
+    (repo.work / ".env").write_text(SECRET)
+    blob = repo.git("hash-object", "-w", ".env")
+    repo.git("tag", "-a", "-m", "blob tag", "leaktag", blob)
+    (r,) = governed_worktree(repo, [push("refs/tags/leaktag")])
+    errors["L2-PATHS-UNKNOWN"] = r.err
+    return errors
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t7-v4-failures.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t7-v4-failures.md
index b4a635649..e7876e5bd 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t7-v4-failures.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t7-v4-failures.md
@@ -30,3 +30,21 @@ FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_rules_new_branch_
 ```
 
 Every FAILED test fails at the `ignore_rules` exit-code assertion because the v4 hook let the push through (exit 0, remote ref moved), not in its setup. Passed on v4 by design: `test_rule_truth[touched_unchanged]`, `test_rule_truth[tool_folder_codegraph]`, `test_allowed_rules_line_added`, `test_allowed_tool_folder_rules`, and the older `test_seed_rules_leaves_the_rules_on_the_remote` (its name matches `rules_`).
+
+## Task 9 runner, bounds, byte-safety and format tests
+
+```
+FAILED tests/hooks/test_launch_level_pre_push.py::test_t24_no_bypass_hint_in_any_refusal
+FAILED tests/hooks/test_launch_level_pre_push.py::test_hostile_home_config
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_replace_ref_substitute
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_grafts_present
+FAILED tests/hooks/test_launch_level_pre_push.py::test_path_named_rc0
+FAILED tests/hooks/test_launch_level_pre_push.py::test_path_leading_colon
+FAILED tests/hooks/test_launch_level_pre_push.py::test_path_with_newline
+FAILED tests/hooks/test_launch_level_pre_push.py::test_path_below_symlinked_folder
+FAILED tests/hooks/test_launch_level_pre_push.py::test_path_in_submodule
+FAILED tests/hooks/test_launch_level_pre_push.py::test_no_write_no_network
+========== 10 failed, 8 passed, 12 skipped, 317 deselected in 20.10s ===========
+```
+
+`test_t24_no_bypass_hint_in_any_refusal` now also covers one refusal each of L2-IGNORED, L2-IGNORE-RULES and L2-PATHS-UNKNOWN (the separate `test_no_bypass_hint_in_new_refusals` was folded into it), and fails on v4 only because the push is let through and no `L2-IGNORED` line exists; `test_path_leading_colon` now uses `:x.key` under the rule `:*.key` (a bare-name check says "not ignored", `./:x.key` says ignored) and fails on v4 only because the push exits 0. Skipped (12, the hook has no `L2_GIT=` line until Task 10): the five `test_pathcheck_*` cases, `test_budget_resets_imported_seconds`, `test_budget_shrinks_per_call`, the three `test_cap_is_complete` cases, `test_refused_grafts_present_before_the_object_stage` and the new `test_runner_flags_literal_pathspecs_only_on_the_allowance`; passing by design: the three `test_stdin_chunk_boundaries` cases (a guard on the unchanged 4096-byte reader, which v5 must keep), `test_t24_fr045_remedy_text` and the four old `test_t17_human_without_uv_on_path_and_no_store` cases that the filter also selects.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T9.AC1 at=tests/hooks/test_launch_level_pre_push.py:1117 anchor=`test_t24_no_bypass_hint_in_any_refusal` covers the three new codes chk=y,n,n,y family=t24-not-extended fix=add the three new-code refusals to t24 itself: test_t24_no_bypass_hint_in_any_refusal was left unchanged and a separate test was added
F1.2 ac=scope at=tests/hooks/test_launch_level_pre_push.py:2145 anchor=Tests must prove the constant-glob calls run without the flag (F12) chk=n,n,n,y family=f12-test-missing fix=record full argument lines and add a runner-flags test: no test checks the runner flags
F1.3 ac=T9.AC1 at=tests/hooks/test_launch_level_pre_push.py:2456 anchor=t4-probe-decisions.md:54 chk=n,y,n,y family=colon-nondiscriminating fix=use a colon name the stripped form does not match: test_path_leading_colon passes even without the ./ prefix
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
