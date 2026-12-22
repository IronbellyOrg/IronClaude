0202388aba8cf328d262d380e19efedbc0527bb3
Review one task for spec compliance.

Task brief: ## Task 18: Add the rollout, publication and unknown-boundary tests and confirm the affected suites

Depends on: Task 14, Task 15, Task 16, Task 17

In `tests/hooks/test_launch_level_pre_push.py` (using `Repo` and `install_l2`, `l2_status` of `orca_worktree.py`) add `rollout_ownership` (a version 4 hook body in place reports `stale` and the exact `rm` command and stays untouched; a foreign hook, an absent hook and a repository with `core.hooksPath` set keep accurate warnings and stay untouched; only a freshly installed version 5 hook reports owned), `publication_contract` (for each of the five shapes and the plumbing case, the version 4 bytes publish and the version 5 bytes refuse; the version 4 bytes come from the vendored copy `tests/hooks/fixtures/launch-level-pre-push-v4.sh` of Task 5, placed at the test repository's hooks entry, because the source hook no longer holds them after Task 10; with controls: an ordinary actor, an unknown actor and a push that skips the hook with `--no-verify` are not stopped by this stage, which documents the named residuals) and `unknown_boundary` (a broken data file or selector with a real ignored addition: a push to a protected ref is refused and a push to a feature ref publishes, the residual of the unknown-actor default). Then run the affected suites once: `tests/hooks/test_launch_level_pre_push.py`, `tests/hooks/test_launch_level_pre_push_probes.py`, `tests/hooks/test_launch_level_pre_push_records.py`, `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_l2_tokens.py`, `tests/skills/test_issue_l2_install.py`, the `tests/cli` folder (`uv run pytest tests/cli -q`), `tests/identity/test_staging_parity.py` and `tests/skills/test_worker_contract.py`, and write `./artifacts/t18-final-suites.md` with each entry's pytest summary line and any failure lines only. A failure that is also present in `./artifacts/t1-baseline.md` is shown to fail identically on a clean copy of `origin/integration` and named; a failure not present there is fixed.

Acceptance criteria:
- T18.AC1: The three new tests exist and pass; `rollout_ownership` shows that only an owned version 5 hook earns protection and that no existing hook entry is replaced or deleted by the claim.
- T18.AC2: `./artifacts/t18-final-suites.md` lists the nine entries (eight files and the `tests/cli` folder) with summary lines, shows no new failure against `./artifacts/t1-baseline.md`, and names any pre-existing failure with the evidence that it fails identically on a clean `origin/integration`.
- T18.AC3: `make verify-sync` and `make lint` pass, the hook is under 64 KiB, and `tests/hooks/test_launch_level_guard.py` lines 2403-2411 (the stdin-feeder refusals) pass unchanged.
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
Start sha: 0202388aba8cf328d262d380e19efedbc0527bb3
Diff against the start snapshot: diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index 8c73eab79..1e190de99 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -2780,3 +2780,152 @@ def new_refusal_errors(make):
     (r,) = governed_worktree(repo, [push("refs/tags/leaktag")])
     errors["L2-PATHS-UNKNOWN"] = r.err
     return errors
+
+
+# --- issue 1169: rollout, publication and unknown-boundary tests (plan Task 18) -----------
+def l2_state(repo):
+    """``l2_status`` of the clone under the fixture's environment."""
+    with mock.patch.dict(os.environ, repo.env, clear=True):
+        return orca_module().l2_status(str(repo.work))
+
+
+def place_hook(repo, body):
+    """Put ``body`` at the hooks entry as a new 755 file; the data file stays."""
+    repo.hook.unlink(missing_ok=True)
+    repo.hook.write_bytes(body)
+    repo.hook.chmod(0o755)
+
+
+def rm_command(repo):
+    hooks = repo.hook.parent
+    return (
+        f"rm {shlex.quote(f'{hooks}/pre-push')} "
+        f"{shlex.quote(f'{hooks}/{orca_module().L2_DATA_NAME}')}"
+    )
+
+
+def entry_identity(repo):
+    st = repo.hook.lstat()
+    return st.st_ino, st.st_mtime_ns, st.st_mode, repo.hook.read_bytes()
+
+
+def test_rollout_ownership(make):
+    # Only a fresh version 5 install reads owned; no other entry is replaced or deleted.
+    orca = orca_module()
+    v4 = V4_HOOK.read_bytes()
+    foreign = b"#!/bin/sh\necho foreign\nexit 0\n"
+
+    fresh = make("fresh")
+    assert fresh.hook.read_bytes() == HOOK.read_bytes()
+    assert l2_state(fresh) == ("owned", "")
+    fresh.hook.unlink()
+    fresh.data.unlink()
+    assert fresh.install_l2() == ("installed", "")
+    assert l2_state(fresh) == ("owned", "")
+    assert fresh.hook.read_bytes() == HOOK.read_bytes()
+
+    # A version 4 hook in place: stale, with the exact rm command, byte-for-byte untouched.
+    old = make("v4")
+    place_hook(old, v4)
+    before, listing = entry_identity(old), sorted(os.listdir(old.hook.parent))
+    state, why = l2_state(old)
+    assert state == "conflict" and why.startswith("stale:"), (state, why)
+    assert f"`{rm_command(old)}`" in why and why.endswith(
+        "claim again; the claim never deletes them"
+    ), why
+    assert entry_identity(old) == before and old.hook.read_bytes() == v4
+    assert old.install_l2() == ("conflict", why)
+    assert old.install_l2() == ("conflict", why)
+    assert entry_identity(old) == before and old.hook.read_bytes() == v4
+    assert sorted(os.listdir(old.hook.parent)) == listing
+    assert l2_state(old) == ("conflict", why)
+
+    # A foreign hook: reported foreign, with the same remedy, and kept as it was.
+    other = make("foreign")
+    place_hook(other, foreign)
+    before = entry_identity(other)
+    state, why = l2_state(other)
+    assert state == "conflict" and why.startswith("foreign:"), (state, why)
+    assert f"`{rm_command(other)}`" in why
+    assert other.install_l2() == ("conflict", why)
+    assert entry_identity(other) == before and other.hook.read_bytes() == foreign
+
+    # An absent hook entry: absent, and the read-only check creates nothing.
+    gone = make("absent")
+    gone.hook.unlink()
+    listing = sorted(os.listdir(gone.hook.parent))
+    assert l2_state(gone) == ("absent", orca.L2_WHY_NO_HOOK)
+    assert not os.path.lexists(gone.hook)
+    assert sorted(os.listdir(gone.hook.parent)) == listing
+
+    # core.hooksPath set: git would not run this hook, so it is unsupported and untouched.
+    redirected = make("hookspath")
+    redirected.git("config", "core.hooksPath", str(redirected.tmp / "elsewhere"))
+    before = entry_identity(redirected)
+    assert l2_state(redirected) == ("unsupported", orca.L2_WHY_HOOKSPATH)
+    assert redirected.install_l2() == ("unsupported", orca.L2_WHY_HOOKSPATH)
+    assert entry_identity(redirected) == before
+    assert redirected.hook.read_bytes() == HOOK.read_bytes()
+
+
+def publish_leak(repo, shape):
+    """Prepare ``shape`` and push it as a governed full-submit actor; return (commit, result)."""
+    commit = prepare_leak(repo, shape)
+    assert_in_commit(repo, commit, ".env")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    return commit, r
+
+
+@pytest.mark.parametrize("shape", LEAK_SHAPES)
+def test_publication_contract(repo, shape):
+    # The version 4 bytes publish the leak commit; the installed version 5 hook refuses it.
+    v4 = V4_HOOK.read_bytes()
+    assert hashlib.sha256(v4).hexdigest() == V4_HOOK_SHA256
+    place_hook(repo, v4)
+    assert repo.hook.read_bytes() == v4 and repo.data.is_file()
+    commit, r = publish_leak(repo, shape)
+    allowed(r)
+    assert repo.remote_ref("feature") == commit
+
+    # The first push moved the local tracking ref too; version 5 trusts it as published.
+    repo.reset()
+    repo.git("update-ref", "-d", "refs/remotes/origin/feature")
+    assert repo.remote_ref("feature") is None
+    repo.hook.unlink()
+    assert repo.install_l2() == ("installed", "")
+    assert repo.hook.read_bytes() == HOOK.read_bytes()
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, ".env")
+    assert r.rc == 1 and repo.remote_ref("feature") is None
+    assert repo.git("rev-parse", "refs/heads/feature") == commit
+
+
+@pytest.mark.parametrize("control", ["ordinary", "unknown", "no-verify"])
+def test_publication_contract_residuals(repo, control):
+    # Named residuals: an ordinary or unknown actor, or a push that skips the hook, publishes.
+    commit = prepare_leak(repo, "plumbing")
+    assert_in_commit(repo, commit, ".env")
+    if control == "ordinary":
+        (r,) = repo.run("human", [push("feature")])
+    elif control == "unknown":
+        set_record(repo, FS_REC)
+        (r,) = repo.run("unknown", [push("feature")])
+    else:
+        (r,) = governed_full_submit(repo, [push("--no-verify", "feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == commit
+
+
+@pytest.mark.parametrize("case", ["data-missing", "script-missing", "uv-dir-wrong"])
+def test_unknown_boundary(repo, case):
+    # An unknown actor skips the path check: a protected ref is refused, a feature ref publishes.
+    commit = prepare_leak(repo, "plumbing")
+    assert_in_commit(repo, commit, ".env")
+    _break(repo, case)
+    main, feature = repo.run(
+        "human", [push("HEAD:main"), push("HEAD:refs/heads/feature")]
+    )
+    unknown(main, "refs/heads/main", T18[case])
+    assert repo.remote_ref("main") == repo.rules_oid
+    allowed(feature)
+    assert repo.remote_ref("feature") == commit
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
