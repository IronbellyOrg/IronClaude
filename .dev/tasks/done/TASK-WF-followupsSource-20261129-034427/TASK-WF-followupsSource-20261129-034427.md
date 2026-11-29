---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-followupsSource-20261129-034427
version: "1"
priority: Medium
created_date: "2026-11-29"
---

# Close the two follow-ups of pull request 934: short allowed environments in the ccsession tests and a failed profile lookup in ccsession

Source: ./source.md
Goal: The two ccsession test files no longer hand any launched script the tester's whole environment (34 sites, guarded by a test that was seen failing first), and `ccsession --profile` reports a failed profile lookup as a failed lookup (exit 1, "profile lookup failed") while an unknown profile keeps its text and exit 2.

## Constraints

- Edit under `src/` only, then `make sync-dev` and `make verify-sync`; never stage anything under the `.claude/` folder.
- Do not edit `src/superclaude/skills/ccsession-tag/models.py`, the shim port window logic (`_free_port`, `_free_port_clear_of`, `SHIM_PORT_ATTEMPTS`, `SHIM_PORT_STEP`, the `ccsession` port loop), `tests/unit/test_install_ccsession.py` or any other test file. Do not change `_real_launch` in `tests/unit/test_ccsession_tiers.py` (already fixed by pull request 934). Do not define a second function named `_launch_env` (one exists at `tests/unit/test_ccsession_tiers.py` line 398). Do not touch the other `|| exit 2` calls in `apply_tier_selection` of `ccsession`. The `user:password` echo of a crashed `urlsplit` in `models.py` and the sibling copies in `tests/unit/test_install_ccsession.py` are separate follow-ups that the owner decides on: not in this plan.
- Put every statement of new Python test code on its own line (no `a; b`): the repo's ruff selects E, F, I, N, W and TID. After editing a test file run `uvx --offline ruff@0.15.20 format <that file by name>` (ruff 0.15.20 is the version CI pins; `uv run ruff` resolves to 0.17.3 here; never `format src/ tests/`). Use `uv run` for all Python; never `python -m`, `pip install` or a bare `python` or `python3` command.
- Credential safety (a lesson of pull request 934): the environment of the person or runner holds real tokens. A saved log or any output must never contain an environment value. Run pytest with `-q --tb=line -p no:cacheprovider`, never save the full output of a failing run, and before saving or staging any log count (never print) its lines that contain a value of an environment variable whose name contains TOKEN, KEY, SECRET or PASSWORD (values of 12 characters or more) and require 0. The counting command is the block below. Every new test asserts on names or `file:line` pairs only.
- The widening rule: the new helper `_allowed_env` carries only PATH and the names the file's autouse fixture sets (K1). If a site's test goes red because it needs one more inherited variable, add only that variable, at that site, by name, and record the test name and the file and line of the code that reads the variable in `./artifacts/t-widening.md`. Never add `LANG`, `LC_*`, `TMPDIR`, `TERM`, `USER` or similar speculatively.
- The file `.dev/tasks/done/TASK-WF-remediationSourc-20261129-003342/artifacts/t6-repeat-ci-runs.md` is the 30-run record of the first pull request, left staged after that pull request merged. Leave it staged; it goes into this work's commit and the pull request body says so. The folders under `.dev/issues/`, `.dev/reflect/` and `.dev/troubleshoot/` stay unstaged. The 30 repeat CI runs of pull request 934 are not repeated here.

```bash
T=$(mktemp -d)
env | grep -E '^[A-Za-z0-9_]*(TOKEN|KEY|SECRET|PASSWORD)[A-Za-z0-9_]*=' | grep -vE '^(GIT_CONFIG_KEY_|STARSHIP_SESSION_KEY)' | sed -E 's/^[^=]*=//' | awk 'length >= 12' > "$T/values"
grep -cF -f "$T/values" <the log file>
```

## Phase 1: A guard against whole-environment copies, written first

## Task 1: Add the guard test to tests/unit/test_ccsession_tag.py and observe it fail with exactly 34 hits

Add `import ast` to the imports of `tests/unit/test_ccsession_tag.py` (alphabetically first, before `import fcntl`) and add the code below at the end of the file. The guard parses both `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py` as code, so it never matches its own text, and its failure message lists only `file:line` pairs.

```python
def _is_os_environ(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Attribute)
        and node.attr == "environ"
        and isinstance(node.value, ast.Name)
        and node.value.id == "os"
    )


def _whole_environment_copies(path: Path) -> list[str]:
    """file:line of each place that hands a script the tester's whole environment."""
    hits = []
    for node in ast.walk(ast.parse(path.read_text(), filename=str(path))):
        if isinstance(node, ast.Call):
            func = node.func
            is_copy = isinstance(func, ast.Attribute) and func.attr == "copy"
            if is_copy and _is_os_environ(func.value):
                hits.append(f"{path.name}:{node.lineno}")
            is_dict = isinstance(func, ast.Name) and func.id == "dict"
            if is_dict and node.args and _is_os_environ(node.args[0]):
                hits.append(f"{path.name}:{node.lineno}")
        if isinstance(node, ast.Dict):
            for key, value in zip(node.keys, node.values):
                if key is None and _is_os_environ(value):
                    hits.append(f"{path.name}:{value.lineno}")
        if isinstance(node, ast.comprehension):
            source = node.iter
            is_items = isinstance(source, ast.Call) and isinstance(
                source.func, ast.Attribute
            )
            if is_items and source.func.attr == "items":
                if _is_os_environ(source.func.value):
                    hits.append(f"{path.name}:{source.lineno}")
    return sorted(hits)


def test_ccsession_tests_never_copy_the_whole_environment():
    here = Path(__file__).resolve().parent
    files = [here / "test_ccsession_tag.py", here / "test_ccsession_tiers.py"]
    hits = [hit for path in files for hit in _whole_environment_copies(path)]
    assert not hits, f"{len(hits)} whole-environment copies: {hits}"
```

Acceptance criteria:
- `_is_os_environ`, `_whole_environment_copies` and `test_ccsession_tests_never_copy_the_whole_environment` exist in `tests/unit/test_ccsession_tag.py`, `uv run ruff check tests/unit/test_ccsession_tag.py` reports no new finding (no E702), and `uvx --offline ruff@0.15.20 format tests/unit/test_ccsession_tag.py` was run before the red run.
- Before any other task edits a site, `uv run pytest tests/unit/test_ccsession_tag.py -k never_copy_the_whole_environment -q --tb=line -p no:cacheprovider` FAILS, and the saved output `./artifacts/t1-red.log` shows the message "34 whole-environment copies" with 28 pairs from `test_ccsession_tag.py` and 6 from `test_ccsession_tiers.py`; those pairs are exactly the 34 sites of the source (the 28 tag-file lines are the pre-edit numbers plus 1 because of the added `import ast` line, and the 6 tiers lines are 438, 897, 1618, 2279, 2636 and 2768).
- The credential count of `./artifacts/t1-red.log` is 0.

## Phase 2: Replace the 34 whole-environment constructions

## Task 2: Add the short allowed-environment helper to tests/unit/test_ccsession_tag.py and replace its 17 literal environment copies

Depends on: Task 1

Add this helper to `tests/unit/test_ccsession_tag.py` directly after the autouse fixture `_offline_model_data` and before `_profile_result` (that is, before the first of the sites):

```python
def _allowed_env(**extra: str) -> dict[str, str]:
    """A short allowed environment for a script under test: PATH and the names `_offline_model_data` sets."""
    env = {k: os.environ[k] for k in ("PATH", "CCSESSION_MODELS_REFRESH", "XDG_CACHE_HOME", "CCSESSION_MANAGED_SETTINGS_DIR", "AIDEV_AI_DEFAULTS_PATH") if k in os.environ}
    env.update(extra)
    return env
```

Reason for the four extra names (K1): the autouse fixture sets them on `os.environ` to test-owned values, they are the only way a launching site stays offline and out of the tester's real cache, and an unset name is skipped, so no credential or tester value is ever copied.

Then replace each of the 17 statements `env = os.environ.copy()` by `env = _allowed_env()`, leaving the rest of every site (its `env.update(...)`, `env["HOME"] = ...`, `env['PATH']` references and overrides) exactly as it is. The 17 sites, by their line numbers before this task's edits, are 135 (`_profile_result`), 222, 381, 537, 577, 690, 746 (`test_renamed_profiles_are_rejected`), 831, 923, 955, 981, 1131, 1192, 1319 (inside `_models`), 1396, 1430 and 1466. Find each by the text `os.environ.copy()`, since the inserted helper moves every line down.

Acceptance criteria:
- `grep -c 'os\.environ\.copy()' tests/unit/test_ccsession_tag.py` prints 0, and `_allowed_env` is used at exactly those 17 places and defined once.
- `uv run pytest tests/unit/test_ccsession_tag.py -q --tb=line -p no:cacheprovider --deselect tests/unit/test_ccsession_tag.py::test_ccsession_tests_never_copy_the_whole_environment` passes in full (the deselected guard still fails until Task 4, because the other sites remain); the one-line summary is saved to `./artifacts/t2-tag.log`, with a credential count of 0.
- Any site that needed a named variable is recorded in `./artifacts/t-widening.md` with the test name and the reader of the variable; if none did, the file is not created.
- `uv run ruff check tests/unit/test_ccsession_tag.py` reports no new finding and `uvx --offline ruff@0.15.20 format tests/unit/test_ccsession_tag.py` has been run.
- (K1) In this file `_allowed_env` lists exactly `PATH`, `CCSESSION_MODELS_REFRESH`, `XDG_CACHE_HOME`, `CCSESSION_MANAGED_SETTINGS_DIR` and `AIDEV_AI_DEFAULTS_PATH`, read from the helper's tuple, and each name is one that the autouse fixture `_offline_model_data` (top of the file) sets; no name containing TOKEN, KEY, SECRET or PASSWORD is in the tuple.

## Task 3: Replace the 11 other whole-environment constructions in tests/unit/test_ccsession_tag.py

Depends on: Task 2

In `tests/unit/test_ccsession_tag.py` replace these 11 constructions (line numbers before this task's edits, which are the numbers of Task 2's result; find each by its text):

- Comprehensions over `os.environ.items()` with a drop list: line 608 inside `_key_env` (drops `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `LITELLM_API_KEY`), line 1515 inside `_run_ccsession` and line 1726 (both drop `CC_CLAUDE_FLAGS` and `CCSESSION_PERMISSIONS`), line 1956 inside `_orca_env` (drops the three token names and more), line 3212 (drops `ORCA_PANE_KEY` and `CLAUDE_CODE_DISABLE_TERMINAL_TITLE`) and line 3653 inside `_git_env` (drops every `GIT_*` name and more). Each whole `env = { k: v for ... }` statement becomes `env = _allowed_env()`, and the drop list disappears with it (those names can no longer be present); a test that later sets one of those names itself, for example `env["CCSESSION_PERMISSIONS"] = shell_value`, keeps doing so.
- `{**os.environ, ...}` dictionaries: line 1548 (`env = {**os.environ, "HOME": str(home)}`), line 1842, line 5080 (inside the `env=` argument of a `subprocess.run` call), line 5251 and line 5276. Each `**os.environ` becomes `**_allowed_env()`; the other keys stay as they are.

Acceptance criteria:
- `grep -cE 'os\.environ\.copy\(\)|\*\*os\.environ|os\.environ\.items\(\)' tests/unit/test_ccsession_tag.py` prints 0.
- `uv run pytest tests/unit/test_ccsession_tag.py -q --tb=line -p no:cacheprovider --deselect tests/unit/test_ccsession_tag.py::test_ccsession_tests_never_copy_the_whole_environment` passes in full (the guard still fails only because 6 sites remain in the tier file); the one-line summary is saved to `./artifacts/t3-tag.log`, with a credential count of 0.
- The install and retention sites (lines 5080, 5251 and 5276 run `install.sh` or the retention script) pass with the short allowed environment, or each needed variable is added by name at its site and recorded in `./artifacts/t-widening.md`.
- `uv run ruff check tests/unit/test_ccsession_tag.py` reports no new finding and `uvx --offline ruff@0.15.20 format tests/unit/test_ccsession_tag.py` has been run.

## Task 4: Add the short allowed-environment helper to tests/unit/test_ccsession_tiers.py and replace its 6 environment copies

Depends on: Task 3

Add the same helper (the text of Task 2 with the tuple `("PATH", "CCSESSION_MODELS_REFRESH", "XDG_CACHE_HOME", "AIDEV_AI_DEFAULTS_PATH")`, the names the autouse fixture `_isolated` of this file sets (K1), and that fixture named in the docstring; a second copy: the two test files do not import from each other) to `tests/unit/test_ccsession_tiers.py` directly after the function `_defaults` (line 150) and before the `# --- tier settings` comment. Replace each of the 6 statements `env = os.environ.copy()` by `env = _allowed_env()`. The sites, by their line numbers before this task's edits, are 438 (inside `_launch_env`), 897 (inside the nested function `start` of the stand-in gateway test), 1618, 2279, 2636 and 2768. Two loops remove names from such a copy and become dead once the copy holds only the allowed names; remove them together with the copy: the `for inherited in ("CLAUDE_CODE_MAX_CONTEXT_TOKENS", "CLAUDE_CODE_AUTO_COMPACT_WINDOW"): env.pop(...)` loop in `_launch_env` (line 439 onward, with its comment) and the `for k in ("CC_SHIM_PORT",): env.pop(k, None)` loop at line 1619. Keep every `env.update(...)` and every other line of these sites.

Acceptance criteria:
- `grep -cE 'os\.environ\.copy\(\)|\*\*os\.environ|os\.environ\.items\(\)' tests/unit/test_ccsession_tiers.py` prints 0, `_allowed_env` is defined once and used at exactly 6 places, and the two dead `pop` loops are gone.
- `uv run pytest tests/unit/test_ccsession_tag.py -k never_copy_the_whole_environment -q --tb=line -p no:cacheprovider` now PASSES (saved to `./artifacts/t4-guard.log`, credential count 0).
- The callers of `_launch_env`, the stand-in gateway tests that use `start`, `test_a_busy_shim_is_never_stopped_by_a_new_launch`, `test_forced_in_window_shim_port_is_skipped`, `test_tiers_off_launch_never_takes_over_a_tier_shim`, `test_every_shim_launch_gets_the_port_for_its_settings` and `test_upgraded_code_starts_a_new_shim_and_keeps_the_old` still pass: `uv run pytest tests/unit/test_ccsession_tiers.py -q --tb=line -p no:cacheprovider` passes in full and the one-line summary is saved to `./artifacts/t4-tiers.log` (credential count 0); any variable a site needed is added by name and recorded in `./artifacts/t-widening.md`.
- The shim port window code is unchanged: `git diff` shows no hunk inside the definitions of `_ephemeral_low`, `_window_binds`, `_free_port` and `_free_port_clear_of` (lines 825 to 886 before this work's edits). `uv run ruff check tests/unit/test_ccsession_tiers.py` reports no new finding and `uvx --offline ruff@0.15.20 format tests/unit/test_ccsession_tiers.py` has been run.
- (K1) In this file `_allowed_env` lists exactly `PATH`, `CCSESSION_MODELS_REFRESH`, `XDG_CACHE_HOME` and `AIDEV_AI_DEFAULTS_PATH`, read from the helper's tuple, and each name is one that the autouse fixture `_isolated` sets; no name containing TOKEN, KEY, SECRET or PASSWORD is in the tuple.

## Phase 3: A failed profile lookup is not an unknown profile

## Task 5: Generalise _check_launch and add the profile-lookup tests to tests/unit/test_ccsession_tag.py, and observe the failure rows fail on the old launcher

Depends on: Task 4

In `tests/unit/test_ccsession_tag.py` change `_check_launch` (line numbers shift after Tasks 1 to 4; find it by name) in three places, keeping the defaults so its three existing callers (`test_a_failed_upstream_check_is_not_a_refusal`, `test_a_crashing_upstream_check_is_not_a_refusal`, `test_a_genuine_refusal_is_still_a_refusal`) work unchanged: add the keyword parameters `subcommand="shim-upstream-check"` and `args=("--shim",)` after `port=None`; in the written `python3` wrapper replace the literal word `shim-upstream-check` in the line `if [ "$2" = shim-upstream-check ]; then ...` by `{subcommand}` (the line is an f-string already); and run the launcher as `[str(SKILL_DIR / "ccsession"), *args]` instead of `[str(SKILL_DIR / "ccsession"), "--shim"]`. Do not build a second wrapper. Then add, directly after `test_a_genuine_refusal_is_still_a_refusal`:

```python
@pytest.mark.parametrize(
    ("rc", "out"), [(1, ""), (2, ""), (2, "boom\n"), (127, "")]
)
def test_a_failed_profile_lookup_is_not_an_unknown_profile(tmp_path, rc, out):
    done, marker = _check_launch(
        tmp_path,
        helper=(rc, out),
        subcommand="resolve",
        args=("--profile", "gpt"),
    )
    assert "profile lookup failed" in done.stderr, done.stderr
    assert f"helper exit {rc}" in done.stderr
    assert done.returncode == 1, done.stderr
    assert "unknown profile" not in done.stderr
    assert "Valid profiles" not in done.stderr
    assert "launched" not in done.stdout
    assert not marker.exists()
    if out.strip():
        assert f"output: {out.strip()}" in done.stderr


def test_an_unknown_profile_exit_three_is_still_an_unknown_profile(tmp_path):
    done, marker = _check_launch(
        tmp_path, helper=(3, ""), subcommand="resolve", args=("--profile", "gpt")
    )
    assert done.returncode == 2, done.stderr
    assert "unknown profile 'gpt'" in done.stderr
    assert "profile lookup failed" not in done.stderr
    assert "launched" not in done.stdout
    assert not marker.exists()
```

`gpt` is a built-in profile (it has an entry in the expected-profile table at about line 158 and is launched with `--profile gpt` by the tests at about lines 958 and 992, line numbers before this work's edits); the launcher reaches `apply_profile`, and so the helper call `resolve`, before any shim or Claude start.

Acceptance criteria:
- `_check_launch` takes `subcommand` and `args`, `uv run pytest tests/unit/test_ccsession_tag.py -k "upstream_check_is_not_a_refusal or genuine_refusal or refuses_a_shim_address" -q --tb=line -p no:cacheprovider` still passes for every existing row, and no second wrapper exists.
- Before Task 6, `uv run pytest tests/unit/test_ccsession_tag.py -k "failed_profile_lookup or exit_three" -q --tb=line -p no:cacheprovider` shows the 4 failure rows FAILING because the text `profile lookup failed` is missing from stderr (the old launcher prints `unknown profile` and exits 2), while the control row `test_an_unknown_profile_exit_three_is_still_an_unknown_profile` PASSES; the output is saved to `./artifacts/t5-red.log` (credential count 0).
- If a failure row fails for another reason (for example the launcher stops before `apply_profile` under the minimal environment), fix the test environment in `_check_launch` (not the launcher) and record in `./artifacts/t5-red.log` what stopped it and what was changed.
- `uv run ruff check tests/unit/test_ccsession_tag.py` reports no new finding and `uvx --offline ruff@0.15.20 format tests/unit/test_ccsession_tag.py` has been run; the guard test of Task 1 still passes (the new code holds no whole-environment copy).

## Task 6: Replace the profile-lookup branch in src/superclaude/skills/ccsession-tag/ccsession so only exit 3 is an unknown profile

Depends on: Task 5

In `src/superclaude/skills/ccsession-tag/ccsession`, function `apply_profile`, lines 1393 to 1397 currently read `if ! _resolved=$(python3 "$CCSESSION_MODELS" resolve "$PROFILE"); then`, then `echo "ccsession: unknown profile '$PROFILE'" >&2`, then the `echo "Valid profiles: $(python3 "$CCSESSION_MODELS" profiles | cut -d$'\x1f' -f1 | paste -sd, - | sed 's/,/, /g'), plus any in $CCSESSION_PROFILES_DIR" >&2` line, then `exit 2`, then `fi`. Replace those five lines by the block below; the two `echo` lines of the unknown-profile case and its `exit 2` stay byte for byte as they are, and the `while IFS='=' read ... done <<< "$_resolved"` loop that follows is untouched. The helper `resolve` (`models.py` lines 850 to 859 and 915 to 916) returns 0 for a known profile and exactly 3 for an unknown one, so any other non-zero exit is a failed lookup.

```bash
    _resolve_rc=0
    _resolved=$(python3 "$CCSESSION_MODELS" resolve "$PROFILE") || _resolve_rc=$?
    if [ "$_resolve_rc" = 3 ]; then
      echo "ccsession: unknown profile '$PROFILE'" >&2
      echo "Valid profiles: $(python3 "$CCSESSION_MODELS" profiles | cut -d$'\x1f' -f1 | paste -sd, - | sed 's/,/, /g'), plus any in $CCSESSION_PROFILES_DIR" >&2
      exit 2
    elif [ "$_resolve_rc" != 0 ]; then
      echo "ccsession: the profile lookup failed (helper exit $_resolve_rc${_resolved:+, output: $_resolved}); not starting" >&2
      echo "ccsession: any error above comes from the lookup itself" >&2
      exit 1
    fi
```

A failed lookup exits 1 and an unknown profile keeps exit 2 (the same split as the shim check of pull request 934); the failure message names no profile list and no URL; the helper's stderr stays visible (no redirect); both new conditions are safe under `set -e` (the capture sits in an `||` list and `if` and `elif` conditions are exempt). Do not edit `models.py` and do not touch `apply_tier_selection`.

Acceptance criteria:
- `bash -n src/superclaude/skills/ccsession-tag/ccsession` prints nothing, and `git diff --stat` shows `src/superclaude/skills/ccsession-tag/ccsession` as the only changed file under `src/` (about 7 added lines and 1 changed line).
- `uv run pytest tests/unit/test_ccsession_tag.py -k "failed_profile_lookup or exit_three or renamed_profiles or unknown_profile or local_addon_that_others_can_write" -q --tb=line -p no:cacheprovider` passes for every row, including the 4 rows that failed in Task 5; the existing real-helper unknown-profile tests (`test_renamed_profiles_are_rejected` and `test_help_and_unknown_profile_list_data_profiles`, plus the test that asserts `unknown profile 'loose'`) still pass; the output is saved to `./artifacts/t6-green.log` (credential count 0).
- A real-launcher replay saved to `./artifacts/t6-replays.txt` (use a temporary directory for HOME, remove it afterwards): `env -i PATH="$PATH" HOME=<temp> CCSESSION_MODELS_REFRESH=0 AIDEV_AI_DEFAULTS_PATH=/nonexistent/ccsession-test/defaults.sh src/superclaude/skills/ccsession-tag/ccsession --profile nope` (K7: a workspace that has the tier defaults file would otherwise print `--profile is not used in this workspace` and exit 2 before the unknown-profile text) still prints `ccsession: unknown profile 'nope'` followed by the `Valid profiles:` line and exits 2. A real crash of `resolve` cannot be provoked from outside (`load()` falls back to a built-in minimum), so the stub rows of Task 5 carry that case; say so in the file.

## Phase 4: Changelog, sync and whole-file verification

## Task 7: Add the CHANGELOG entry, sync the dev copies and run both whole test files

Depends on: Task 6

In `CHANGELOG.md`, add this entry at the top of the `## [Unreleased]` section (before the existing first `###` entry), in the form of its neighbours:

```markdown
### ccsession: a failed profile lookup is no longer reported as an unknown profile (#879)

- `ccsession --profile` now stops with exit 1 and a "profile lookup failed" message when the lookup helper fails with any exit code other than 0 or 3, instead of printing an unknown-profile error and a profile list. An unknown profile, its text and its exit 2 are unchanged.
```

No README change is needed (it documents only the unknown-profile text). Then run `make sync-dev` and `make verify-sync` (the edit stays under `src/`; the synced `.claude/` copies are never staged).

Acceptance criteria:
- The entry is the first item under `## [Unreleased]` in `CHANGELOG.md` and no other line of `CHANGELOG.md` changed; `make verify-sync` exits 0 and `git status --short` lists no path under `.claude/` as staged.
- `uv run pytest tests/unit/test_ccsession_tiers.py tests/unit/test_ccsession_tag.py -q --tb=line -p no:cacheprovider` passes in a clean shell and passes again with the five tuning variables exported (`CCSESSION_COOLDOWN_SECONDS=60 CCSESSION_FIRST_BYTE_TIMEOUT=30 CCSESSION_FAILS_BEFORE_SWITCH=5 CCSESSION_PARK_SECONDS=7 CCSESSION_PARK_MAX_SECONDS=90`); the one-line summaries are saved to `./artifacts/t7-whole-files.log`. Compared with the before-change baseline `.dev/issues/879/followups-baseline.txt`, the tier file shows the same number of passed tests (no test was added there) and the tag file shows the baseline plus exactly 6 more (the guard test, four failure rows and one control row); the credential count of `./artifacts/t7-whole-files.log` is 0.
- `grep -cE 'os\.environ\.copy\(\)|\*\*os\.environ|os\.environ\.items\(\)'` prints 0 for both test files, `make lint` reports no new finding, `uvx --offline ruff@0.15.20 format --check src/ tests/` exits 0 with the ruff version recorded in `./artifacts/t7-whole-files.log`, and `git diff --stat` lists only `src/superclaude/skills/ccsession-tag/ccsession`, `tests/unit/test_ccsession_tag.py`, `tests/unit/test_ccsession_tiers.py` and `CHANGELOG.md` outside `.dev/`.
