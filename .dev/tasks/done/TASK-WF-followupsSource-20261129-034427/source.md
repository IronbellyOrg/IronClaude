# Source: the two follow-ups of pull request 934 (issue 879), one more small pull request

Issue: https://github.com/IronbellyOrg/IronClaude/issues/879 (closed by pull request 934, merged as 895a1b99d). This work is `Refs #879`, never `Fixes`. Branch `clayphi/issue-879-followups`, created from `origin/integration` (895a1b99d). Pull request base: `integration`. Owner decision (Clay, 29 Nov 2026): do exactly the two follow-ups that pull request 934 listed, nothing else, as one small pull request with the usual process (plan, implement, review, then `/sc:pr-submit --monitor 3`).

## Follow-up 1: the whole-environment copies in the two ccsession test files (34 sites)

### What is wrong

`_real_launch` was fixed in pull request 934 so the script under test gets only an allowed environment. The same leak is still open at 34 other places in `tests/unit/test_ccsession_tag.py` (28) and `tests/unit/test_ccsession_tiers.py` (6): each builds the environment of a launched script, helper or installer from the tester's whole environment, so every token, `CODER_*`, `ORCA_*` and `GIT_*` variable of the person or CI runner reaches it. Live counts on `origin/integration`: `grep -cE 'os\.environ\.copy\(\)|\*\*os\.environ|os\.environ\.items\(\)'` prints 28 and 6.

The 34 sites by line number (live, before any edit) and form:

- `tests/unit/test_ccsession_tag.py`, literal `env = os.environ.copy()`: 135, 222, 381, 537, 577, 690, 746, 831, 923, 955, 981, 1131, 1192, 1319 (inside `_models`), 1396, 1430, 1466.
- `tests/unit/test_ccsession_tag.py`, comprehension over `os.environ.items()` with a drop list: 608 (inside `_key_env`, drops three token names), 1515 (inside `_run_ccsession`, drops `CC_CLAUDE_FLAGS` and `CCSESSION_PERMISSIONS`), 1726 (same two names), 1956 (inside `_orca_env`, drops the three token names and more), 3212 (drops `ORCA_PANE_KEY` and `CLAUDE_CODE_DISABLE_TERMINAL_TITLE`), 3653 (inside `_git_env`, drops every `GIT_*` name and more).
- `tests/unit/test_ccsession_tag.py`, `{**os.environ, ...}`: 1548, 1842, 5080, 5251, 5276.
- `tests/unit/test_ccsession_tiers.py`, literal `os.environ.copy()`: 438 (inside `_launch_env`, which then pops two names), 897 (inside `start`), 1618, 2279, 2636, 2768.

The same shape also occurs in `tests/unit/test_install_ccsession.py`; that file is NOT part of this work.

### What to do

Add one small helper to each of the two test files (the two files do not import from each other, and a conftest cannot offer a plain function):

```python
def _allowed_env(**extra: str) -> dict[str, str]:
    """A short allowed environment for a script under test: PATH only."""
    env = {k: os.environ[k] for k in ("PATH",) if k in os.environ}
    env.update(extra)
    return env
```

Replace every one of the 34 constructions by it, keeping each site's own `env.update(...)`, overrides and `PATH` handling exactly as they are (for example `env['PATH']` references stay valid because `PATH` is in the helper's result). A comprehension with a drop list becomes `_allowed_env()` (the dropped names can no longer be present); a test that later sets one of those names itself keeps doing so. Do not change `_real_launch` (already fixed) or anything about ports. A `pop` loop that removes names from such a copy becomes dead once the copy is PATH-only (in `_launch_env` at 438 and the `CC_SHIM_PORT` loop at 1618 of the tiers file): remove those lines together with the copy, so no code pretends the names could be present.

Widening rule (same as pull request 934): the helper stays PATH-only. If a site's test goes red because it needs one more inherited variable, add only that variable, at that site, by name (`_allowed_env(NAME=os.environ["NAME"])` or the existing site's update), and record the test name and the variable's reader (file and line) in `./artifacts/t-widening.md`. Do not add `LANG`, `LC_*`, `TMPDIR`, `TERM`, `USER` or similar speculatively.

A regression guard: one new test in `tests/unit/test_ccsession_tag.py`, `test_ccsession_tests_never_copy_the_whole_environment`, that parses BOTH files with `ast` and fails on any of: a call `os.environ.copy()`, a call `dict(os.environ)`, a dict display with a `**os.environ` unpacking, a comprehension that iterates `os.environ.items()`. The failure message lists only `file:line` pairs (never an environment value). It is written first and must be seen failing on the unmodified files with exactly 34 hits (before any site is edited) and then pass. Because it parses code it contains none of those forms in its own source.

### Acceptance (follow-up 1)

- The grep above prints 0 and 0 on both files; the new guard test passes and was seen failing with 34 hits first.
- Both whole files pass in a clean shell and again with the five shim tuning variables exported (`CCSESSION_COOLDOWN_SECONDS=60 CCSESSION_FIRST_BYTE_TIMEOUT=30 CCSESSION_FAILS_BEFORE_SWITCH=5 CCSESSION_PARK_SECONDS=7 CCSESSION_PARK_MAX_SECONDS=90`). Compare the pass counts with the baseline in `.dev/issues/879/followups-baseline.txt` (taken on this branch before any edit): the tier file must show the baseline count (no test added there), the tag file the baseline plus the new tests of both follow-ups.
- No site loses coverage: a site's assertions are unchanged; only how its environment is built changes.

## Follow-up 2: `ccsession` reports every `resolve` failure as an unknown profile

### What is wrong

`src/superclaude/skills/ccsession-tag/ccsession`, function `apply_profile`, lines 1393-1397 (live):

```bash
    if ! _resolved=$(python3 "$CCSESSION_MODELS" resolve "$PROFILE"); then
      echo "ccsession: unknown profile '$PROFILE'" >&2
      echo "Valid profiles: $(python3 "$CCSESSION_MODELS" profiles | cut -d$'\x1f' -f1 | paste -sd, - | sed 's/,/, /g'), plus any in $CCSESSION_PROFILES_DIR" >&2
      exit 2
    fi
```

The helper `resolve` (`src/superclaude/skills/ccsession-tag/models.py` lines 850-859 and 915-916) returns 0 when the profile exists and exactly 3 when it does not. Any other non-zero exit is a failed lookup, not an unknown profile: a Python crash exits 1 with a traceback on stderr, a missing helper file or missing `python3` exits 2 or 127. The launcher cannot tell them apart, so a crash prints "unknown profile" plus a valid-profile list built by calling the same helper again. This is the same kind of conflation pull request 934 fixed for `shim-upstream-check`.

### What to do

Capture the exit code and branch on it, keeping the refusal text and exit code 2 for the genuine case exactly as they are:

```bash
    _resolve_rc=0
    _resolved=$(python3 "$CCSESSION_MODELS" resolve "$PROFILE") || _resolve_rc=$?
    if [ "$_resolve_rc" = 3 ]; then
      (the existing two echo lines, unchanged)
      exit 2
    elif [ "$_resolve_rc" != 0 ]; then
      echo "ccsession: the profile lookup failed (helper exit $_resolve_rc${_resolved:+, output: $_resolved}); not starting" >&2
      echo "ccsession: any error above comes from the lookup itself" >&2
      exit 1
    fi
```

Decisions already made (record them in the pull request body): a failed lookup exits 1, not 2 (2 stays the exit code for an unknown profile and for usage errors, the same split as the shim check); the message names no profile list and no URL; the helper's stderr stays visible (no redirect). Do not touch the other `|| exit 2` calls in `apply_tier_selection` (lines 1435, 1441, 1443): the helper prints its own message there, and they are out of scope. Do not edit `models.py`.

### Tests (follow-up 2)

Reuse the PATH-prefixed `python3` wrapper of `_check_launch` in `tests/unit/test_ccsession_tag.py` (line 413): give `_check_launch` two keyword parameters, `subcommand="shim-upstream-check"` (the argument the wrapper intercepts, currently hard-coded) and `args=("--shim",)` (the launcher arguments), with unchanged defaults so the existing callers keep working, and build no second wrapper. Add, written first and seen failing on the unmodified launcher for the stated reason:

- failure rows, launched as `ccsession --profile gpt` (any built-in profile name; confirm the name in `tests/unit/test_ccsession_tag.py` and in the model data): helper exit 1 with empty output, 2 with empty output, 2 with output `boom`, 127 with empty output. Each asserts exit 1, "profile lookup failed" and `helper exit N` in stderr, "unknown profile" and "Valid profiles" absent, `output: boom` present for the `boom` row, no Claude launched (the fake `claude` prints `launched`), and no shim started (the marker file is absent).
- a control row with helper exit 3 and empty output: exit 2, "unknown profile" present, "profile lookup failed" absent. The existing real-helper tests (`tests/unit/test_ccsession_tag.py` around lines 265, 745-766 and 1419-1440) already pin the real unknown-profile text; do not duplicate them.

`CHANGELOG.md`: one entry at the top of `## [Unreleased]` in the neighbours' form: "ccsession: a failed profile lookup is no longer reported as an unknown profile (#879)", one bullet saying `ccsession --profile` now stops with exit 1 and a "profile lookup failed" message when the lookup fails with any code other than 0 or 3, and that an unknown profile and its text and exit 2 are unchanged. No README change (it documents only the unknown-profile text).

### Acceptance (follow-up 2)

- `bash -n src/superclaude/skills/ccsession-tag/ccsession` prints nothing; `git diff --stat` shows `src/superclaude/skills/ccsession-tag/ccsession` as the only changed file under `src/` (about 7 added lines and 1 changed line).
- The new rows fail before and pass after for the stated reason; the control row passes in both; the existing unknown-profile tests still pass.
- A real-launcher replay on the fixed launcher, saved to `./artifacts/t-replays.txt`: with a temp HOME and `env -i PATH="$PATH"` plus `HOME` and `CCSESSION_MODELS_REFRESH=0`, `ccsession --profile nope` still prints `ccsession: unknown profile 'nope'` and exits 2. (A real crash of `resolve` cannot be provoked from outside because `load()` falls back to a built-in minimum; the stub rows carry that case.)

## Constraints for the whole work

- Edit under `src/` only, then `make sync-dev` and `make verify-sync`; never stage anything under `.claude/`.
- Do not edit `src/superclaude/skills/ccsession-tag/models.py`, the shim port window logic, `tests/unit/test_install_ccsession.py` or any other test file; no `_real_launch` change; no second function named `_launch_env`.
- Put every statement of new Python test code on its own line (no `a; b`); the repo's ruff selects E, F, I, N, W and TID. Run `uvx --offline ruff@0.15.20 format <the two changed test files by name>` (the version CI pins; `uv run ruff` resolves to 0.17.3 here), never `format src/ tests/`, and finish with `uvx --offline ruff@0.15.20 format --check src/ tests/` and `make lint`.
- Credential safety (a lesson of pull request 934): the person's environment holds real tokens. A saved log or any output must never contain an environment value. Run pytest with `-q --tb=line`; never save a failing run's full output; before staging or saving any log, count (do not print) the lines that contain any value of an environment variable whose name contains TOKEN, KEY, SECRET or PASSWORD (values of 12 characters or more) and require 0. The new guard test and every new test assert on names or `file:line` only.
- The staged file `.dev/tasks/done/TASK-WF-remediationSourc-20261129-003342/artifacts/t6-repeat-ci-runs.md` is the 30-run record of the first pull request, left staged after it merged. Leave it staged; it goes into this pull request's commit and the pull request body says so. `.dev/tasks/` is always staged (`git add .dev/tasks`). The untracked folders under `.dev/issues/`, `.dev/reflect/` and `.dev/troubleshoot/` stay unstaged.
- Use `uv run ...` for all Python; never `python -m`, `pip install` or a bare `python`/`python3` command.
- The 30 repeat CI runs of pull request 934 are not repeated here. This work needs only the normal CI of its own pull request.

## Out of scope (do not do)

The other `|| exit 2` calls in `apply_tier_selection`; the `user:password` echo of a crashed `urlsplit` in `models.py` (a separate follow-up that Clay decides on); `tests/unit/test_install_ccsession.py`; the helper's own message wording; the shim port window; the pipeline-hardening closure.

## Revision 1

- Replaces package: TASK-WF-followupsSource-20261129-030824 (archived under .dev/tasks/archive/TASK-WF-followupsSource-20261129-030824/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-879/.dev/reflect/pre-TASK-WF-followupsSource-20261129-030824-20261129031342/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
