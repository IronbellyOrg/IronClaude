---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261129-003342
version: "1"
priority: Medium
created_date: "2026-11-28"
---

# Fix the ccsession shim upstream check handling and the _real_launch environment (issue 879)

Source: ./source.md
Goal: A crashed or failing `shim-upstream-check` is reported as a failed check (distinct message, exit 1, no shim started) while a genuine refusal keeps its text and exit 1, and `_real_launch` hands the script under test only an allowed environment, each with regression tests that were seen to fail first.

## Constraints

- Edit under `src/` only, then `make sync-dev` and `make verify-sync`; never stage anything under `.claude/`.
- Do not edit `src/superclaude/skills/ccsession-tag/models.py` and do not touch the shim port window logic (`_free_port`, `_free_port_clear_of`, `SHIM_PORT_ATTEMPTS`, `SHIM_PORT_STEP`, `ccsession` port loop).
- Do not define a second function named `_launch_env`: one already exists at `tests/unit/test_ccsession_tiers.py` line 391 with five callers. The sibling `os.environ.copy()` uses elsewhere in the test files are out of scope (a follow-up issue is filed by the owner).
- Put every statement of new Python test code on its own line (no `a; b`), because the repo's ruff selects E, F, I, N, W and TID and rejects semicolon-joined statements.
- The allowed list for `_real_launch` starts with PATH only (plus the explicit settings the helper already sets and `CCSESSION_MODELS_REFRESH`); widen it only by a named variable when a named test goes red, citing the test and the variable's reader.
- Keep the refusal text, its two stderr lines and its `exit 1` unchanged; keep the helper's stderr visible (no redirect at the `shim-upstream-check` call). A reason counts as non-empty by the plain `-n` test on the helper's output, so a whitespace-only reason is a reason (M-6); record that decision in the pull request body.
- The 30 repeat runs of the tier test file named in the issue are the owner step at the end of this plan (M-1), run in CI once a pull request is open. It is not a task, because `/sc:implement` cannot finish a task that needs a pull request while none exists; the owner records its result in the issue. If the fix for issue 352 (pull request 908) already explains the earlier failures, the owner says so in the pull request and keeps the run count at one batch.
- The pipeline-hardening closure stays recorded as blocked: the positive witness in Task 2 and an off-path review (`/sc:reflect --mode post`, which must include dirty and staged work) are the proofs still owed.

## Phase 1: Launcher failure tests, written first

## Task 1: Add the launcher failure tests to tests/unit/test_ccsession_tag.py and observe them fail on the old launcher

Insert the code below in `tests/unit/test_ccsession_tag.py`, directly after the function `test_launch_refuses_a_shim_address_as_upstream` (which ends before `test_nested_launch_forwards_to_the_gateway_not_the_parent_shim`). The module already imports `os`, `sys`, `subprocess`, `pytest` and `Path`, defines `SKILL_DIR` and defines `_free_local_port()` (returns an int) above the refusal test. The helper runs the real `ccsession --shim` with a minimal explicit environment and, when a stub is given, puts a PATH `python3` wrapper first that answers only the `shim-upstream-check` subcommand and runs the real interpreter for every other call (every `python3` call in the launcher is a bare name resolved through PATH).

```python
def _check_launch(tmp_path, *, helper=None, base_url="http://gateway.example:4000/cli", port=None):
    if port is None:
        port = str(_free_local_port())
    home = tmp_path / "home"
    home.mkdir()
    (tmp_path / "ccsession.env").write_text("")
    claude = tmp_path / "claude"
    claude.write_text("#!/bin/sh\necho launched\n")
    claude.chmod(0o700)
    marker = tmp_path / "shim-started"
    shim = tmp_path / "shim.py"
    shim.write_text(f"open({str(marker)!r}, 'w').close()\n")
    path = os.environ["PATH"]
    if helper is not None:
        rc, out = helper
        (tmp_path / "helper-out").write_text(out)
        py = tmp_path / "bin" / "python3"
        py.parent.mkdir()
        py.write_text('#!/bin/sh\n'
            f'if [ "$2" = shim-upstream-check ]; then cat "{tmp_path / "helper-out"}"; exit {rc}; fi\n'
            f'exec "{sys.executable}" "$@"\n')
        py.chmod(0o755)
        path = f"{py.parent}:{path}"
    env = {"PATH": path, "HOME": str(home), "CLAUDE_BIN": str(claude),
        "ANTHROPIC_BASE_URL": base_url, "CC_SHIM_PORT": port, "CC_SHIM_SCRIPT": str(shim),
        "CCSESSION_ENV_FILE": str(tmp_path / "ccsession.env"), "CCSESSION_MODELS_REFRESH": "0",
        "AIDEV_AI_DEFAULTS_PATH": "/nonexistent/ccsession-test/defaults.sh"}
    done = subprocess.run([str(SKILL_DIR / "ccsession"), "--shim"], env=env, cwd=tmp_path,
        text=True, capture_output=True, timeout=60, stdin=subprocess.DEVNULL)
    return done, marker


def _assert_check_failed(done, marker, rc):
    assert done.returncode == 1, done.stderr
    assert "shim upstream check failed" in done.stderr and f"helper exit {rc}" in done.stderr
    assert "refusing to start a shim that forwards" not in done.stderr
    assert "Starting model-alias shim" not in done.stderr
    assert "launched" not in done.stdout and not marker.exists()


@pytest.mark.parametrize(("rc", "out"), [(1, ""), (2, ""), (2, "boom\n"), (127, "")])
def test_a_failed_upstream_check_is_not_a_refusal(tmp_path, rc, out):
    url = "http://gateway.example:4000/cli"
    done, marker = _check_launch(tmp_path, helper=(rc, out), base_url=url)
    _assert_check_failed(done, marker, rc)
    if out.strip():
        assert out.strip() in done.stderr
    for line in done.stderr.splitlines():
        if "check failed" in line or "Check ANTHROPIC_BASE_URL" in line:
            assert url not in line


@pytest.mark.parametrize("overrides", [{"port": "abc"}, {"base_url": "http://[::1/cli"}],
                         ids=["port-abc", "unbalanced-ipv6-url"])
def test_a_crashing_upstream_check_is_not_a_refusal(tmp_path, overrides):
    done, marker = _check_launch(tmp_path, **overrides)
    _assert_check_failed(done, marker, 1)
    assert "ValueError" in done.stderr


@pytest.mark.parametrize("reason", [
    "http://x:4013 is a ccsession shim address ...",
    "http://x:4013 $(touch REFUSAL_PWNED) `touch REFUSAL_PWNED` \"dq\" 'sq' %s * \\n is a ccsession shim address ...",
])
def test_a_genuine_refusal_is_still_a_refusal(tmp_path, reason):
    done, marker = _check_launch(tmp_path, helper=(1, reason + "\n"))
    assert done.returncode == 1, done.stderr
    assert f"ERROR: {reason}; refusing to start a shim that forwards to another shim" in done.stderr
    assert "shim upstream check failed" not in done.stderr
    assert not marker.exists()
    assert list(tmp_path.glob("REFUSAL_PWNED*")) == []
```

Why each row: exit 1 with empty output is the crash case, exit 2 and 127 are the other-nonzero cases, exit 2 with output `boom` proves the helper output is shown, the real rows `CC_SHIM_PORT=abc` (`int("abc")` at `models.py` line 1056) and `ANTHROPIC_BASE_URL=http://[::1/cli` (`urlsplit` at `models.py` line 835, outside its `try`) are the two observed real crash triggers, and the control proves a refusal with a reason stays a refusal (it passes on both the old and the new launcher).

Acceptance criteria:
- The helpers `_check_launch` and `_assert_check_failed` and the tests `test_a_failed_upstream_check_is_not_a_refusal`, `test_a_crashing_upstream_check_is_not_a_refusal` and `test_a_genuine_refusal_is_still_a_refusal` exist in `tests/unit/test_ccsession_tag.py`, and `uv run ruff check tests/unit/test_ccsession_tag.py` reports no E702 or other new finding. Before the red run below, run `uvx ruff@0.15.20 format tests/unit/test_ccsession_tag.py` (M-3: the ruff version that CI pins in `pyproject.toml`, ruff==0.15.20; `uv run ruff` resolves to 0.17.3 in this worktree; never as `format src/ tests/`).
- Before the production edit of Task 2, `uv run pytest tests/unit/test_ccsession_tag.py -k "upstream_check_is_not_a_refusal or genuine_refusal or refuses_a_shim_address" -v` shows the six failure rows (exit 1 empty, exit 2 empty, exit 2 with output, exit 127, `port-abc`, `unbalanced-ipv6-url`) FAILING because the text `shim upstream check failed` is missing from stderr, while both `test_a_genuine_refusal_is_still_a_refusal` rows and both `test_launch_refuses_a_shim_address_as_upstream` rows PASS; the output is saved to `./artifacts/t1-red.log`.
- If a failure row fails for another reason (for example the launcher stops before `setup_shim` under the minimal environment), fix the test environment in `_check_launch` (not the launcher), and record in `./artifacts/t1-red.log` what stopped it and what was changed.

## Phase 2: Launcher fix

## Task 2: Replace the refusal branch in src/superclaude/skills/ccsession-tag/ccsession so only exit 1 with a reason is a refusal

Depends on: Task 1

In `src/superclaude/skills/ccsession-tag/ccsession`, function `setup_shim`, the lines 1201-1208 currently read `_upstream_rc=0`, then `_upstream_problem=$(python3 "$CCSESSION_MODELS" shim-upstream-check "$ANTHROPIC_BASE_URL" "${CC_SHIM_BASE_PORT:-4010}") || _upstream_rc=$?`, then `if [ "$_upstream_rc" = 1 ]; then` followed by two `echo ... >&2` lines and `exit 1`, then `fi`. Change only the `if` line and add an `elif` branch, exactly as in this diff (the lines `_upstream_rc=0` and the `$(...) ||` assignment stay as they are):

```diff
-  if [ "$_upstream_rc" = 1 ]; then
+  # A refusal is exit 1 with the reason on stdout. Any other failure, or exit 1
+  # with no reason (a crash: a traceback also exits 1), is not a refusal.
+  if [ "$_upstream_rc" = 1 ] && [ -n "$_upstream_problem" ]; then
     echo "[ccsession] ERROR: $_upstream_problem; refusing to start a shim that forwards to another shim" >&2
     echo "[ccsession] Set ANTHROPIC_BASE_URL to the gateway: check $CCSESSION_ENV_FILE and ~/.env" >&2
     exit 1
+  elif [ "$_upstream_rc" != 0 ]; then
+    echo "[ccsession] ERROR: the shim upstream check failed (helper exit $_upstream_rc${_upstream_problem:+, output: $_upstream_problem}); not starting a shim" >&2
+    echo "[ccsession] Check ANTHROPIC_BASE_URL and CC_SHIM_PORT (env file: $CCSESSION_ENV_FILE); any error above comes from the check itself" >&2
+    exit 1
   fi
```

The failure message must not print the gateway URL (a URL can carry credentials). Both new branches are safe under `set -e` (`if` and `elif` conditions are exempt). Do not redirect the helper's stderr. Do not change `models.py`.

Acceptance criteria:
- `bash -n src/superclaude/skills/ccsession-tag/ccsession` prints nothing, and `git diff --stat` shows `src/superclaude/skills/ccsession-tag/ccsession` as the only changed file under `src/` (about 7 added lines and 1 changed line).
- `uv run pytest tests/unit/test_ccsession_tag.py -k "upstream_check_is_not_a_refusal or genuine_refusal or refuses_a_shim_address" -v` now passes for every row, including the six rows that failed in Task 1; the output is saved to `./artifacts/t2-green.log`.
- Positive witness against the real launcher, saved to `./artifacts/t2-replays.txt`: with a temp HOME, a fake `claude` and `env -i PATH="$PATH"` plus `HOME`, `CLAUDE_BIN`, `ANTHROPIC_BASE_URL=http://gateway.example:4000/cli`, `ANTHROPIC_AUTH_TOKEN=probe-sentinel`, `CC_SHIM_SCRIPT=src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `CCSESSION_MODELS_REFRESH=0`, `AIDEV_AI_DEFAULTS_PATH=/nonexistent/ccsession-test/defaults.sh` (so the host defaults file cannot switch tier mode on, M-5) and `CC_SHIM_PORT=abc`, running `src/superclaude/skills/ccsession-tag/ccsession --shim work` exits 1, prints `[ccsession] ERROR: the shim upstream check failed (helper exit 1)` and does not print `refusing to start a shim` or `Starting model-alias shim`; the same run with `ANTHROPIC_BASE_URL='http://[::1/cli'` and `CC_SHIM_PORT=4010` behaves the same; and the same run with `ANTHROPIC_BASE_URL=http://127.0.0.1:4013` and `CC_SHIM_PORT=4010` still prints `[ccsession] ERROR: http://127.0.0.1:4013 is a ccsession shim address (port 4013), not the gateway; refusing to start a shim that forwards to another shim` and exits 1. Use a temporary directory for HOME and remove it afterwards.

## Phase 3: Environment of _real_launch

## Task 3: Add the environment test to tests/unit/test_ccsession_tiers.py and observe it fail on the current _real_launch

Depends on: Task 2

Insert the test below in `tests/unit/test_ccsession_tiers.py` directly after the function `_real_launch` (before `test_free_port_clear_of_skips_a_port_in_the_shim_window`). The module already imports `os`, `subprocess` and `pytest`. The test captures the `env=` that `_real_launch` hands to `subprocess.run` (the one call at line 1977-1984), so it fails if `os.environ.copy()` comes back anywhere inside `_real_launch`. The allowed set is a literal in the test on purpose (it is not imported from production code).

```python
def test_real_launch_gives_the_script_only_an_allowed_environment(tmp_path, monkeypatch):
    leaks = {n: f"sentinel-{n.lower()}" for n in (
        "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_API_KEY", "LITELLM_API_KEY", "GITHUB_TOKEN",
        "CODER_WORKSPACE_OWNER_NAME", "ORCA_TERMINAL_HANDLE", "CCSESSION_COOLDOWN_SECONDS",
        "CC_SHIM_PORT", "SENTINEL_UNRELATED")}
    for name, value in leaks.items():
        monkeypatch.setenv(name, value)
    seen = {}

    def fake_run(cmd, **kwargs):
        seen["env"] = kwargs["env"]
        (tmp_path / "seen").write_text("http://127.0.0.1:1\n")
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

    monkeypatch.setattr(subprocess, "run", fake_run)
    _real_launch(tmp_path, None, "--shim", upstream="http://127.0.0.1:1", CCSESSION_TIERS="0")
    env = seen["env"]
    assert not set(leaks) & set(env)
    assert not [v for v in leaks.values() if any(v in x for x in env.values())]
    assert env["PATH"] == os.environ["PATH"] and env["CCSESSION_TIERS"] == "0"
    assert env["CCSESSION_MODELS_REFRESH"] == "0"
    assert set(env) <= {"PATH", "HOME", "CLAUDE_BIN", "ANTHROPIC_BASE_URL", "CC_SHIM_SCRIPT",
                        "SEEN_FILE", "AIDEV_AI_DEFAULTS_PATH", "CCSESSION_MODELS_REFRESH",
                        "CCSESSION_TIERS"}
```

Before writing it, confirm in `tests/unit/test_ccsession_tiers.py` that `_real_launch` calls `subprocess.run` exactly once, that `upstream` is popped from `extra` (every caller passes it as a keyword), and that `subprocess` is imported at module level; the test depends on all three.

Acceptance criteria:
- `test_real_launch_gives_the_script_only_an_allowed_environment` exists in `tests/unit/test_ccsession_tiers.py`, `uv run ruff check tests/unit/test_ccsession_tiers.py` reports no new finding, `uvx ruff@0.15.20 format tests/unit/test_ccsession_tiers.py` was run before the red run (M-3), and no second function named `_launch_env` is added (`grep -c "^def _launch_env" tests/unit/test_ccsession_tiers.py` prints 1).
- Before Task 4, `uv run pytest tests/unit/test_ccsession_tiers.py -k allowed_environment -v` FAILS on the unmodified `_real_launch` because the sentinel names are present in the captured environment; the output is saved to `./artifacts/t3-red.log`.

## Task 4: Build the _real_launch environment from an allowed list and clear the five tuning variables in the fixtures of tests/unit/test_ccsession_tiers.py and tests/unit/test_ccsession_tag.py (M-2)

Depends on: Task 3

In `tests/unit/test_ccsession_tiers.py`, function `_real_launch` (around lines 1951-1995), replace `env = os.environ.copy()` and the following `env.update(...)` and `env.pop("CC_SHIM_PORT", None)` with the inline construction below. Keep the existing `HOME`, `CLAUDE_BIN`, `ANTHROPIC_BASE_URL=upstream`, `CC_SHIM_SCRIPT`, `SEEN_FILE` and `AIDEV_AI_DEFAULTS_PATH` assignments exactly as they are today (they are written out in full below, and the block below replaces lines 1963 to 1975, up to and including `env.update(extra)`, as one piece), add `CCSESSION_MODELS_REFRESH="0"`, delete the `env.pop("CC_SHIM_PORT", None)` line, and keep `env.update(extra)` last so every caller keeps its overrides (`CCSESSION_SHOW_ALL_MODELS`, `CCSESSION_COOLDOWN_SECONDS`, `CCSESSION_TIERS`):

```python
# A short allowed list, not the tester's whole environment (no token, CODER_*, ORCA_*).
env = {k: os.environ[k] for k in ("PATH",) if k in os.environ}
env.update(
    HOME=str(tmp_path / "home"),
    CLAUDE_BIN=str(fake),
    ANTHROPIC_BASE_URL=upstream,
    CC_SHIM_SCRIPT=str(tmp_path / "shim-under-test.py"),
    SEEN_FILE=str(tmp_path / "seen"),
    AIDEV_AI_DEFAULTS_PATH=str(_defaults(tmp_path)),
    CCSESSION_MODELS_REFRESH="0",
)
if port is not None:
    env["CC_SHIM_PORT"] = str(port)
env.update(extra)
```

Do not add `LANG`, `LC_*`, `TMPDIR` or `XDG_CACHE_HOME` (`XDG_CACHE_HOME` is read at `models.py` line 135, `local-gateway-alias-proxy.py` line 91 and `ccsession` line 694, but every reader falls back to `$HOME/.cache` and `HOME` is a temporary directory; `mktemp` templates carry a directory, `models.py` line 290 passes `dir=`, and the launcher sets its own locale). In the same file, append these five names to the delete tuple of the autouse fixture `_isolated` (lines 121-137), in the tuple's existing style, because `_settings_key` in `models.py` (lines 761-770) reads them and `test_every_shim_launch_gets_the_port_for_its_settings` computes `expected = models.shim_port(4010)` in the parent process (line 2514):

```python
"CCSESSION_COOLDOWN_SECONDS",
"CCSESSION_FIRST_BYTE_TIMEOUT",
"CCSESSION_FAILS_BEFORE_SWITCH",
"CCSESSION_PARK_SECONDS",
"CCSESSION_PARK_MAX_SECONDS",
```

In `tests/unit/test_ccsession_tag.py`, append the same five names to the delete tuple at lines 86-97 (the second `for name in (...)` tuple of its autouse fixture) (M-2), because it does not clear them and four tests there fail when they are exported.

Acceptance criteria:
- `uv run pytest tests/unit/test_ccsession_tiers.py -k allowed_environment -v` passes; as a temporary experiment, restoring `env = os.environ.copy()` inside `_real_launch` makes it fail again (output in `./artifacts/t4-revert-check.log`), and the file is returned to the allowed-list version afterwards.
- The five names appear in the `_isolated` delete tuple, and `CCSESSION_COOLDOWN_SECONDS=60 CCSESSION_FIRST_BYTE_TIMEOUT=30 CCSESSION_FAILS_BEFORE_SWITCH=5 CCSESSION_PARK_SECONDS=7 CCSESSION_PARK_MAX_SECONDS=90 uv run pytest tests/unit/test_ccsession_tiers.py -k every_shim_launch_gets_the_port` passes.
- With the five tuning variables exported, `test_profiles_launch_expected_models_and_windows`, `test_profile_warms_complete_gateway_cache_before_claude_starts`, `test_profile_keeps_same_shim_cache_when_warmup_fails` and `test_shim_uses_custom_port_and_requests_uncompressed_models` pass in `tests/unit/test_ccsession_tag.py` (M-2); the list of tests that failed before the tuple edit (taken by running those four tests with the five exported, before the edit) is saved in `./artifacts/t4-tag-before.log`.
- The callers `test_a_busy_shim_is_never_stopped_by_a_new_launch`, `test_forced_in_window_shim_port_is_skipped`, `test_tiers_off_launch_never_takes_over_a_tier_shim`, `test_every_shim_launch_gets_the_port_for_its_settings` and `test_upgraded_code_starts_a_new_shim_and_keeps_the_old` pass with the PATH-only list; if one goes red, add only the one variable it needs to the tuple and record the test name and the variable's reader in `./artifacts/t4-widening.md`.
- `uv run ruff check tests/unit/test_ccsession_tiers.py` reports no new finding, `uvx ruff@0.15.20 format` has been run once more, by file name, on both test files after the edits of this task, the tag-fixture edit included (M-3), and the shim port window code (`_free_port`, `_free_port_clear_of`) is unchanged (`git diff` shows no edit in lines 825-880 of the file).

## Phase 4: Docs, sync and whole-file verification

## Task 5: Add the CHANGELOG bullet, sync the dev copies and run both whole test files

Depends on: Task 4

In `CHANGELOG.md`, add this entry at the top of the `## [Unreleased]` section (line 5), following the neighbouring entries' form (a `###` heading with bullets) and length:

```markdown
### ccsession: a crashed shim upstream check is no longer reported as a refusal (#879)

- `ccsession --shim` now stops with exit 1 and a "shim upstream check failed" message when the upstream check crashes or exits with any code other than 0 or 1, instead of printing an empty-reason refusal or going on to start a shim. A refusal (exit 1 with a reason) and its text are unchanged.
```

No README change is needed (it documents only the refusal, which is unchanged). Then run `make sync-dev` and `make verify-sync` (the edit stays under `src/`; the synced `.claude/` copies are never staged).

Acceptance criteria:
- The entry is the first item under `## [Unreleased]` in `CHANGELOG.md`, and no other line of `CHANGELOG.md` changed.
- `make verify-sync` exits 0, and `git status --short` lists no path under `.claude/` as staged.
- `uv run pytest tests/unit/test_ccsession_tiers.py tests/unit/test_ccsession_tag.py` passes in a clean shell, and passes again with the five tuning variables exported (`CCSESSION_COOLDOWN_SECONDS=60 CCSESSION_FIRST_BYTE_TIMEOUT=30 CCSESSION_FAILS_BEFORE_SWITCH=5 CCSESSION_PARK_SECONDS=7 CCSESSION_PARK_MAX_SECONDS=90`); both outputs are saved to `./artifacts/t5-whole-files.log`. The clean run of the tiers file is compared with the before-change baseline `.dev/issues/879/baseline-before-tiers.txt` (226 passed in 192.11 s, taken before any edit) and must show 227 passed, the 226 plus the new test (M-4).
- `uv run ruff check` on the two changed test files and `make lint` report no new finding, `uvx ruff@0.15.20 format --check src/ tests/` exits 0 with the ruff version recorded in `./artifacts/t5-whole-files.log` (M-3), and `git diff --stat` lists only `src/superclaude/skills/ccsession-tag/ccsession`, `tests/unit/test_ccsession_tiers.py`, `tests/unit/test_ccsession_tag.py` and `CHANGELOG.md`.

## After the pull request opens: record one batch of 30 repeat CI runs of the tier test file (M-1; owner step, not a task of this plan)

This step needs an open pull request on IronbellyOrg/IronClaude and is done by the owner after `/sc:pr-submit` has opened it, not by `/sc:implement`. If `./artifacts/t6-repeat-ci-runs.md` already exists, do not dispatch or post again (F3). Record a start time T0, taken as the UTC time five minutes before the first dispatch (F9). Dispatch `gh workflow run test.yml --repo IronbellyOrg/IronClaude --ref <branch>` 30 times (`test.yml` has `workflow_dispatch`). Select the runs with `gh run list --repo IronbellyOrg/IronClaude --workflow test.yml --event workflow_dispatch --branch <branch> --limit 100 --json databaseId,headSha,status,conclusion,createdAt`, keep those with `createdAt >= T0`, and require exactly 30 runs and one identical `headSha`. A replacement for a cancelled or startup_failure run is a rerun of the same run id (`gh run rerun <id> --repo IronbellyOrg/IronClaude`), never a new dispatch, so exactly 30 runs stay after T0 (G1); a push during the batch changes `headSha`, so start the batch again from a new T0 (F9). The cost is 6 job instances per run (test, swarm-marker-matrix x2, lint, doctor-check, test-summary), 180 in all.

Done when:
- For each run, read the `test` job log and record how many `test_ccsession_tiers.py` tests passed or were skipped (expect 227: the 226 in the baseline plus the new test); mark a run "not exercised" if the file did not run (the job uses `--maxfail=3`).
- The record is saved to `./artifacts/t6-repeat-ci-runs.md` in the package folder (never the project-root `artifacts/`), then posted, run from the package folder so that `./artifacts` is the package's own folder (F7), with `gh issue comment 879 --repo IronbellyOrg/IronClaude --body-file ./artifacts/t6-repeat-ci-runs.md`, and the comment URL is recorded in that file.
- If fewer than 30 runs complete, write "N of 30", list the cancelled and startup_failure runs and the rerun attempts, and leave the task open.

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)
