dd88ee22d7e061aae67e7c965c255e1e26b44b19
Review one task for spec compliance.

Task brief: 
Depends on: Task 1, Task 2

Create `SB/scripts/lib/gh_read.py` and `TD/test_gh_read.py` from DESIGN section 14 ("`lib/gh_read.py`" and the parity table). Public: `issue(repo, number, runner=subprocess.run, sleep=time.sleep) -> dict | None`. The argv is always exactly three words, built from separate constants (so the source text never holds the two words `gh` and `api` side by side; see Constraints), run with `shell=False`, a 30-second timeout and captured output; the path must match `^repos/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+/issues/[0-9]+$`. It reads `state`, `state_reason`, `repository_url` (returned as the repository the issue is returned under) and `assignees`, makes three tries (1 and 2 seconds apart on the injected `sleep`), never echoes stderr, and returns None after the third failure. Parity (DV-R4): read `PLANSKILL/scripts/lib/gh.py` first, then show in the test (loading it by file path under a unique module name) that the same refused argv shapes and the same three-try result on the same recorded answers come from both readers, calling whichever planning function reads one issue.

Acceptance criteria:
T5.AC1: `TD/test_gh_read.py` shows every argv is exactly three words with a `repos/<owner>/<name>/issues/<N>` path, and that a `-X`, `--method`, `--input`, `-f`, `-F`, `--field`, `--raw-field` argument, an `{owner}/{repo}` placeholder path, another host, an issue, pull-request or repo-set-default subcommand are refused before the runner is called (each its own negative beside a passing case).
T5.AC2: Three failed tries (the fake runner returns non-zero or bad JSON) return None after sleeps of 1 and 2 seconds on the fake clock; no stderr text reaches any output.
T5.AC3: The parity cases pass against the planning reader on the same recorded answers.
T5.AC4: `E0 uv run pytest tests/skills/test_worker_contract.py -q -k write_verb` still passes with `SB/scripts/lib/gh_read.py` present (no unclassified `gh api` or `gh pr` text in it).
Global constraints: 
- Scope. Only increment C-1 (design section 18, row C-1). Not built here: the C-0 write half (scratch task, `probe --cleanup`, probe journal and run folder, the `probe-delete` line, the `parse`, `record` and `current` parts of `lib/approvals.py`, `test_no_delete_no_time.py`, the write part of `test_live_smoke.py`), and C-2, C-3 and C-4 (`apply`, `ruling add`, `ruling approve`, any code that sends a ClickUp request other than a read, `recreate`, the push, rollover and hand-made writes, the nested call). The C-1 verbs are `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status`, `finish` (the C-0 verb `probe` stays and its tests must keep passing). Every C-1 verb passes no write allow-list entry to the ClickUp client; the fake transport must record no `POST`, `PUT` or `DELETE` in any test of a C-1 verb. Writing to the team's local state folder and to the run folder is not a ClickUp write and is in scope; so are the pieces of `writer.lock` and of the reconcile that S0 step 10 (import) and S2 (derive) need (the lock helper, and the reconcile's read side that adopts a task found by its recovery line); the send-side reconcile (`failed` with `not-sent` resend, `recreate`) and the push are C-2.
- Shorthand used by every task. SB is `src/superclaude/skills/sc-iteration-clickup-protocol`. TD is `tests/skills/iteration_clickup`. DESIGN is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (each task names the sections it needs). PLAN-DESIGN is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`. C0-RESULT is `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md`. PLANSKILL is `src/superclaude/skills/sc-iteration-plan-protocol` (built by I-1, merged into this branch). IRONFLOW is `/home/coder/workspaces/IronFlow` (the IronFlow checkout; the real Iteration 3 and 4 files are under `IRONFLOW/.dev/onboarding-doc-20260831/clickup/`). E0 is the command prefix `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`; every command, test run and script run of every task uses E0 and `uv run`.
- Hard limits for every task. No live ClickUp call and no live GitHub write. The variable `CLICKUP_API_TOKEN` is never printed, written to a file, put in a fixture, a log, a prompt or an argv; its name appears in no skill file but `SB/scripts/lib/clickup_api.py`. Never touch `~/.claude`, other worktrees or any real ClickUp list: a test that needs an installed agent or planning driver builds a temporary home folder and sets `HOME` to it, and lookups take an explicit `home` and `project_root` argument so tests never read the real ones. Fixtures hold made-up ids, names and urls only (the C-0 helper `TD/idrules.py` is the rule; read it before writing fixtures). The real Iteration 3 and 4 files in IRONFLOW may be read, read only, to copy a layout or a fixed wording; no real id, name, login or url is copied into the repository.
- Decisions the request already made (stated here so no task treats them as open, and so the result file can repeat them). First, the request orders C-1 built now, says the planning skill's I-1 is merged into this branch and says C-1 calls its `worker` verb. The built `worker` verb (`PLANSKILL/scripts/iterplan.py`, `_worker`, lines 834 to 896) takes `--wave` (an integer, required), works only inside a planning run and has no step name, caller run folder, end mode for a caller or cleanup form, which design section 15 (its "change request") says C-1 needs and design section 18 lists as a condition for starting C-1. The planning-side change is not C-1's to make and is not made here. C-1 builds `lib/texts.py` `worker_step` to the design's contract, with the argument names below, and tests it against a fake planning driver that records its argv; whether the real driver accepts those arguments is UNVERIFIED and the result file says so as its first open question. The arguments (constants in one place, documented as the request to the planning side): `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeatable) --root <dir> --caller-run <run dir> --caller-base <skill base> --caller-config <team file copy>`, the end mode `worker --step S3 --end-check --caller-run <run dir>` and the cleanup form `worker --cleanup --caller-run <run dir>`. Second, the live read probe (C-0 read half) was never run, so rows `get_list` and `get_task` of `SB/data/api-surface.json` stay UNVERIFIED and C-1 does not mark them verified; the request orders a fixtures-only C-1 ("C-1 runs on fixtures"), so task 24 keeps the raw guard of `test_api_facts.py` failing for any built verb and adds only an exact, shrinking table of the five pending read pairs, each printed by the preview as a finding.
- Where the design and the built code disagree, the built code and the facts here win, and the task records one line per deviation in `./artifacts/deviations.md` (package-relative file; append, never rewrite) with its reason, for the build's result file.
- Section 16 mixes cases that need a ClickUp write with cases that do not. C-1 builds the read-only cases of each test file and names the rest as not built: `test_reconcile_resume.py` (crash points of a push) and `test_inv001_fresh_state_root.py` (the refusal at S6) are C-2; the intent-before-send case of `test_mapping_journal.py`, the recording cases of `test_approvals.py` (`parse`, `record`, `current`, channels, the `probe-delete` line), the write cases of `test_drift.py` and the apply cases of `test_handmade.py` are C-2 or C-3. A C-1 `derive` that meets an unmapped match or an ambiguous recovery line reports it as a finding in part 4 of the preview and prints no push line, as design sections 7 and 12 say.
- Fixture folders. The folder `TD/fixtures/recorded/` and its `index.json` belong to the C-0 test `scan_fixtures` (`test_api_facts.py` lines 191 to 227: every file there must be listed once in `index.json` and pass the strict id rule); no C-1 task adds a file there. C-1 fixtures go in `TD/fixtures/planning/`, `TD/fixtures/receipts/`, `TD/fixtures/handoff/`, `TD/fixtures/preview/`, `TD/fixtures/golden/`, `TD/fixtures/result/` and `TD/fixtures/config/`. The strict id rule of `TD/idrules.py` refuses any token of four or more digits that is not a made-up form; keep provenance and prose text in fixtures free of such tokens (no calendar years), and where a fixture must hold a date or a millisecond value, scan that file in the non-strict mode as `scan_fixtures` does for `index.json` and say so in `./artifacts/deviations.md`.
- The read contract `iteration-plan-read/1` (design section 12.6) is not built on the planning side either: I-1 writes no `handoff/features/*.md` and no `schema` key in `plan/map.json`. `lib/inputs.py` reads the shapes the I-1 run really has (read the writers first: `PLANSKILL/scripts/lib/state.py`, `intake.py`, `workmap.py`, `data/tsv-schemas.json`), states the rest as the contract's keys, and the fixture planning runs follow the contract. Each key the real I-1 run lacks is named in `./artifacts/deviations.md` and as UNVERIFIED in the result.
- Notes carried from the review of the design (`.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, via C0-RESULT): the owner's "only the writer can open" statement is made once and not re-checked at cleanup; the approved sentence says "only you" where the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. All three concern the C-0 write half, not C-1; no C-1 task acts on them, and the result file repeats them.
- Repository rules. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (byte copy only) and `.gitignore`; run `make sync-dev` after skill edits and never stage anything under `.claude/`. Skill text holds no `src/superclaude` path, no `orca ` command, no em dash or en dash, and avoids the words `gh api` and `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py` reads them; build the argv from separate words, as C-0 did). Data files that need a dash character hold it as a JSON escape. Caps: `SKILL.md` at most 127 lines, each ref at most 60, the command at most 100. Scripts import only the standard library and their own `lib/`, and every `lib` import sits at the top of its module (task 1 explains why). Lint with the CI version: `uv run --no-project --with ruff==0.15.20 ruff check <paths>` and `ruff format --check <paths>`.
- Every task's tests run without network: the folder guard `TD/conftest.py` already clears the three variables and refuses real sockets; new test modules keep that guard. Acceptance commands never use `-x`: C0-RESULT records three environment failures that exist on the base commit (`tests/cli/eval/test_claude_process_adapter.py` two ruff-module tests and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`); a task names any failure it meets that also fails on the base commit and does not fix it.
Start sha: dd88ee22d7e061aae67e7c965c255e1e26b44b19
Diff against the start snapshot: # diff against the start snapshot dd88ee22d7e061aae67e7c965c255e1e26b44b19 (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
```
"""The read-only GitHub reader (design section 14). Standard library only; it never writes to GitHub.

One public call, ``issue(repo, number)``, reads one issue through the GitHub command line program.
The argument list is always exactly three words (the program, its REST read verb and one path
spelled ``repos/<owner>/<name>/issues/<N>``), run with ``shell=False``, a 30-second timeout and
captured output. Anything else is refused with ``GhRefused`` before the runner is called: a method
or field flag (a field flag turns the call into a write), the ``{owner}/{repo}`` placeholder, another
host, and every other subcommand of the program.

A read is tried three times, 1 and 2 seconds apart on the injected ``sleep``, and gives None after
the third failure. The error output of the program is never read, kept or echoed. The runner and
the sleep are injected, so tests use a fake and never start the real program.

This is a documented copy of the read half of the planning skill's GitHub module, pinned by the
parity cases of ``test_gh_read.py``. It has no write call and no ``set_approved`` of any kind.
"""

import json
import re
import subprocess
import time

TRIES = 3
BACKOFF_SECONDS = (1, 2)  # the wait after the first and after the second failed try
TIMEOUT_SECONDS = 30

# The two fixed words of every argument list, kept apart so no skill text holds them side by side
# (the write-verb scan of tests/skills/test_worker_contract.py reads this file).
_PROGRAM = "gh"
_VERB = "api"

PATH = re.compile(r"^repos/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+/issues/[0-9]+$")
_REPO = re.compile(r"^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$")
_REPO_URL = re.compile(
    r"^https://api\.github\.com/repos/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)$"
)


class GhRefused(ValueError):
    """A call that is not one plain read of one issue. ``reason`` is a fixed word, never the value."""

    def __init__(self, reason):
        self.reason = reason
        super().__init__(f"refused: {reason}")


def check_argv(argv):
    """Return None when ``argv`` is exactly [program, read verb, issue path]; otherwise raise GhRefused."""
    if not isinstance(argv, (list, tuple)) or len(argv) != 3:
        raise GhRefused("argv-length")
    if not all(isinstance(word, str) for word in argv):
        raise GhRefused("argv-type")
    if argv[0] != _PROGRAM or argv[1] != _VERB:
        raise GhRefused("argv-command")
    if not PATH.fullmatch(argv[2]):
        raise GhRefused("argv-path")


def _as_dict(data):
    return data if isinstance(data, dict) else None


def _try(argv, runner, parse):
    """One try: the parsed answer, or None for a non-zero exit, a timeout, bad JSON or a bad shape."""
    try:
        done = runner(
            list(argv),
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS,
            shell=False,
            check=False,
        )
        if done.returncode != 0:
            return None
        return parse(json.loads(done.stdout))
    except (OSError, subprocess.SubprocessError, ValueError, TypeError, AttributeError):
        return None


def read(argv, runner=subprocess.run, sleep=time.sleep, parse=_as_dict):
    """Run one checked read up to three tries; return ``parse(JSON)`` or None after the third failure.

    ``parse`` returns None for an answer it does not accept, which counts as a failed try.
    """
    check_argv(argv)
    for attempt in range(TRIES):
        answer = _try(argv, runner, parse)
        if answer is not None:
            return answer
        if attempt + 1 < TRIES:
            sleep(BACKOFF_SECONDS[attempt])
    return None


def _issue_fields(data):
    """The four fields the skill reads, or None when the answer is not an issue."""
    if not isinstance(data, dict) or not isinstance(data.get("state"), str):
        return None
    reason = data.get("state_reason")
    people = data.get("assignees") or []
    if (reason is not None and not isinstance(reason, str)) or not isinstance(
        people, list
    ):
        return None
    if not all(isinstance(p, dict) and isinstance(p.get("login"), str) for p in people):
        return None
    url = data.get("repository_url")
    found = _REPO_URL.fullmatch(url) if isinstance(url, str) else None
    return {
        "state": data["state"],
        "state_reason": reason,
        # the repository the issue is returned under (a transferred issue shows its new one)
        "repository": found.group(1) if found else None,
        "assignees": [p["login"] for p in people],
    }


def issue(repo, number, runner=subprocess.run, sleep=time.sleep):
    """Read one issue of ``repo`` (``owner/name``): a dict of ``state``, ``state_reason``,
    ``repository`` and ``assignees`` (logins), or None after three failed tries.

    Raises ``GhRefused`` for a ``repo`` or ``number`` that cannot form the one allowed path.
    """
    if not isinstance(repo, str) or not _REPO.fullmatch(repo):
        raise GhRefused("repo")
    if isinstance(number, bool) or not isinstance(number, int) or number < 1:
        raise GhRefused("number")
    argv = [_PROGRAM, _VERB, f"repos/{repo}/issues/{number}"]
    return read(argv, runner, sleep, _issue_fields)
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## FILE tests/skills/iteration_clickup/test_gh_read.py
```
"""The read-only GitHub reader ``lib/gh_read.py`` (design section 14).

No test starts the real program: every case passes a fake runner (and a fake sleep) that records
its calls, so nothing here can reach GitHub. The parity cases load the planning skill's reader by
file path under a unique module name and run it on the same recorded answers.
"""

import ast
import importlib.util
import inspect
import json
import re
import subprocess
import sys

import pytest

from .loader import REPO, SKILL, load_lib

gh_read = load_lib("gh_read")

PLAN_GH = REPO / "src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py"
TEXT = (SKILL / "scripts/lib/gh_read.py").read_text(encoding="utf-8")
SENTINEL = "stderr-sentinel-text"
GOOD_PATH = "repos/acme-test/app/issues/7"
GOOD_ARGV = ["gh", "api", GOOD_PATH]


def issue_json(state="open", reason=None, repo="acme-test/app", logins=("person-a",)):
    return json.dumps(
        {
            "state": state,
            "state_reason": reason,
            "repository_url": f"https://api.github.com/repos/{repo}",
            "assignees": [{"login": name, "id": 3} for name in logins],
            "title": "made-up title",
        }
    )


class FakeRunner:
    """Stands in for ``subprocess.run``: one recorded answer per call, every call recorded."""

    def __init__(self, *answers):
        self.answers = list(answers)
        self.calls = []

    def __call__(self, argv, **kwargs):
        self.calls.append((argv, kwargs))
        assert self.answers, (
            "the runner was called more often than answers were recorded"
        )
        answer = self.answers.pop(0)
        if isinstance(answer, BaseException):
            raise answer
        code, out, err = answer
        return subprocess.CompletedProcess(argv, code, stdout=out, stderr=err)


class Clock:
    def __init__(self):
        self.waits = []

    def __call__(self, seconds):
        self.waits.append(seconds)


OK = (0, issue_json(), "")
FAIL = (1, "", f"fatal: {SENTINEL}")
BAD_JSON = (0, "{not json", SENTINEL)


# ---------------------------------------------------------------- the one allowed call
def test_a_read_runs_exactly_three_words_with_the_fixed_options():
    runner, clock = FakeRunner(OK), Clock()
    result = gh_read.issue("acme-test/app", 7, runner, clock)
    assert result == {
        "state": "open",
        "state_reason": None,
        "repository": "acme-test/app",
        "assignees": ["person-a"],
    }
    [(argv, kwargs)] = runner.calls
    assert argv == GOOD_ARGV and len(argv) == 3
    assert kwargs["shell"] is False
    assert kwargs["timeout"] == 30
    assert kwargs["capture_output"] is True
    assert clock.waits == []


def test_the_default_runner_and_sleep_are_the_real_ones_but_every_test_injects_fakes():
    params = inspect.signature(gh_read.issue).parameters
    assert params["runner"].default is subprocess.run
    assert params["sleep"].default.__name__ == "sleep"


def test_the_path_pattern_is_the_one_of_the_design():
    assert gh_read.PATH.pattern == (
        "^repos/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+/issues/[0-9]+$"
    )
    assert gh_read.check_argv(GOOD_ARGV) is None


# ---------------------------------------------------------------- refusals, before the runner is called
REFUSED = {
    "-X": ["gh", "api", "-X", "POST", GOOD_PATH],
    "--method": ["gh", "api", "--method", "POST", GOOD_PATH],
    "--input": ["gh", "api", "--input", "body.json", GOOD_PATH],
    "-f": ["gh", "api", "-f", "a=b", GOOD_PATH],
    "-F": ["gh", "api", "-F", "a=1", GOOD_PATH],
    "--field": ["gh", "api", "--field", "a=b", GOOD_PATH],
    "--raw-field": ["gh", "api", "--raw-field", "a=b", GOOD_PATH],
    "-X as the third word": ["gh", "api", "-X"],
    "a flag in place of the path": ["gh", "api", "--method=POST"],
    "placeholder": ["gh", "api", "repos/{owner}/{repo}/issues/7"],
    "colon placeholder": ["gh", "api", "repos/:owner/:repo/issues/7"],
    "another host (url)": ["gh", "api", "https://example.test/" + GOOD_PATH],
    "another host (option)": ["gh", "api", "--hostname", "example.test", GOOD_PATH],
    "issue subcommand": ["gh", "issue", "view", "7"],
    "issue subcommand, three words": ["gh", "issue", "view"],
    "pull request subcommand": ["gh", "pr", "merge", "7"],
    "pull request subcommand, three words": ["gh", "pr", "list"],
    "repo set-default": ["gh", "repo", "set-default", "acme-test/app"],
    "repo set-default, three words": ["gh", "repo", "set-default"],
    "no path": ["gh", "api"],
    "extra word after the path": ["gh", "api", GOOD_PATH, "extra"],
    "a pulls path": ["gh", "api", "repos/acme-test/app/pulls/7"],
    "a path with a query": ["gh", "api", GOOD_PATH + "?per_page=1"],
    "a path with a newline": ["gh", "api", GOOD_PATH + "\n"],
    "a path with a leading slash": ["gh", "api", "/" + GOOD_PATH],
    "a non-number issue": ["gh", "api", "repos/acme-test/app/issues/x"],
    "the graph query endpoint": ["gh", "api", "graphql"],
    "another program": ["git", "api", GOOD_PATH],
    "not a list": "gh api " + GOOD_PATH,
    "a non-text word": ["gh", "api", 7],
}


@pytest.mark.parametrize("argv", list(REFUSED.values()), ids=list(REFUSED))
def test_each_refused_shape_is_refused_before_the_runner_is_called(argv):
    runner, clock = FakeRunner(OK), Clock()
    with pytest.raises(gh_read.GhRefused):
        gh_read.check_argv(argv)
    with pytest.raises(gh_read.GhRefused):
        gh_read.read(argv, runner, clock)
    assert runner.calls == [] and clock.waits == []


def test_the_passing_case_sits_beside_every_negative():
    runner = FakeRunner(OK)
    assert gh_read.read(GOOD_ARGV, runner, Clock()) is not None
    assert [c[0] for c in runner.calls] == [GOOD_ARGV]


@pytest.mark.parametrize(
    "repo, number",
    [
        ("acme-test", 7),
        ("acme-test/app/extra", 7),
        ("{owner}/{repo}", 7),
        ("acme-test/app\n", 7),
        ("acme test/app", 7),
        ("", 7),
        (None, 7),
        ("acme-test/app", 0),
        ("acme-test/app", -1),
        ("acme-test/app", "7"),
        ("acme-test/app", 7.0),
        ("acme-test/app", True),
        ("acme-test/app", None),
    ],
)
def test_a_repo_or_number_that_cannot_form_the_path_is_refused_first(repo, number):
    runner = FakeRunner(OK)
    with pytest.raises(gh_read.GhRefused):
        gh_read.issue(repo, number, runner, Clock())
    assert runner.calls == []


def test_a_refusal_names_a_fixed_reason_and_never_the_value():
    with pytest.raises(gh_read.GhRefused) as caught:
        gh_read.check_argv(["gh", "api", "repos/secret-value/{x}/issues/1"])
    assert caught.value.reason == "argv-path"
    assert "secret-value" not in str(caught.value)


# ---------------------------------------------------------------- three tries
def test_three_failed_tries_return_none_after_sleeps_of_one_and_two():
    runner, clock = FakeRunner(FAIL, FAIL, FAIL), Clock()
    assert gh_read.issue("acme-test/app", 7, runner, clock) is None
    assert len(runner.calls) == 3
    assert clock.waits == [1, 2]


def test_bad_json_and_a_non_zero_exit_both_count_as_failed_tries():
    runner, clock = FakeRunner(FAIL, BAD_JSON, FAIL), Clock()
    assert gh_read.issue("acme-test/app", 7, runner, clock) is None
    assert len(runner.calls) == 3 and clock.waits == [1, 2]


@pytest.mark.parametrize(
    "answer",
    [
        (0, "[]", ""),
        (0, "{}", ""),
        (0, json.dumps({"state": 3}), ""),
        (0, json.dumps({"state": "open", "assignees": "person-a"}), ""),
        (0, json.dumps({"state": "open", "assignees": [{"id": 3}]}), ""),
        (0, json.dumps({"state": "open", "state_reason": 5}), ""),
        (0, "", ""),
    ],
    ids=[
        "a list",
        "no state",
        "state not text",
        "assignees not a list",
        "assignee without a login",
        "state_reason not text",
        "empty output",
    ],
)
def test_an_answer_that_is_not_an_issue_is_a_failed_try(answer):
    runner, clock = FakeRunner(answer, answer, answer), Clock()
    assert gh_read.issue("acme-test/app", 7, runner, clock) is None
    assert len(runner.calls) == 3 and clock.waits == [1, 2]


@pytest.mark.parametrize(
    "answers, waits",
    [
        ([OK], []),
        ([FAIL, OK], [1]),
        ([FAIL, BAD_JSON, OK], [1, 2]),
    ],
)
def test_the_first_good_answer_ends_the_tries(answers, waits):
    runner, clock = FakeRunner(*answers), Clock()
    assert gh_read.issue("acme-test/app", 7, runner, clock)["state"] == "open"
    assert len(runner.calls) == len(answers) and clock.waits == waits


@pytest.mark.parametrize(
    "failure",
    [
        subprocess.TimeoutExpired(["gh"], 30, stderr=SENTINEL.encode()),
        FileNotFoundError(SENTINEL),
        PermissionError(SENTINEL),
        subprocess.CalledProcessError(1, ["gh"], stderr=SENTINEL),
    ],
    ids=["timeout", "program missing", "not allowed", "called process error"],
)
def test_a_runner_that_raises_is_a_failed_try(failure):
    runner, clock = FakeRunner(failure, failure, OK), Clock()
    assert gh_read.issue("acme-test/app", 7, runner, clock)["state"] == "open"
    assert len(runner.calls) == 3 and clock.waits == [1, 2]


def test_no_stderr_text_reaches_any_output(capsys):
    runner = FakeRunner(FAIL, BAD_JSON, (2, "", SENTINEL))
    result = gh_read.issue("acme-test/app", 7, runner, Clock())
    seen = capsys.readouterr()
    assert result is None
    assert SENTINEL not in seen.out + seen.err + repr(result)


def test_a_good_answer_ignores_stderr_and_returns_no_stderr_text(capsys):
    runner = FakeRunner((0, issue_json(), f"warning: {SENTINEL}"))
    result = gh_read.issue("acme-test/app", 7, runner, Clock())
    seen = capsys.readouterr()
    assert SENTINEL not in seen.out + seen.err + repr(result)


# ---------------------------------------------------------------- the four fields
def test_only_the_four_fields_come_back_and_a_closed_duplicate_is_read():
    runner = FakeRunner(
        (0, issue_json("closed", "duplicate", logins=("person-a", "person-b")), "")
    )
    result = gh_read.issue("acme-test/app", 7, runner, Clock())
    assert set(result) == {"state", "state_reason", "repository", "assignees"}
    assert result["state"] == "closed" and result["state_reason"] == "duplicate"
    assert result["assignees"] == ["person-a", "person-b"]


def test_a_transferred_issue_is_returned_under_the_repository_it_now_lives_in():
    runner = FakeRunner((0, issue_json(repo="acme-test/other-place"), ""))
    result = gh_read.issue("acme-test/app", 7, runner, Clock())
    assert result["repository"] == "acme-test/other-place"


@pytest.mark.parametrize(
    "url",
    [None, "", "http://api.github.com/repos/acme-test/app", "repos/acme-test/app"],
)
def test_a_missing_or_odd_repository_url_gives_no_repository(url):
    body = json.loads(issue_json())
    body["repository_url"] = url
    runner = FakeRunner((0, json.dumps(body), ""))
    assert gh_read.issue("acme-test/app", 7, runner, Clock())["repository"] is None


def test_no_assignees_gives_an_empty_list():
    body = json.loads(issue_json())
    body["assignees"] = None
    runner = FakeRunner((0, json.dumps(body), ""))
    assert gh_read.issue("acme-test/app", 7, runner, Clock())["assignees"] == []


# ---------------------------------------------------------------- the module text
def test_the_module_imports_only_the_standard_library_at_the_top():
    tree = ast.parse(TEXT)
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            names.add((node.module or "").split(".")[0])
    assert names == {"json", "re", "subprocess", "time"}


def test_the_text_never_holds_the_words_the_write_verb_scan_reads():
    # the pattern of WRITE_VERB_RE in tests/skills/test_worker_contract.py, for the two gh forms
    assert not re.search(r"\bgh\s+(?:pr|api)(?![\w-])", TEXT)
    assert chr(0x2014) not in TEXT and chr(0x2013) not in TEXT


# ---------------------------------------------------------------- parity with the planning reader (DV-R4)
def load_planning_gh():
    """The planning skill's module under a unique name; never ``sys.modules["lib"]``."""
    name = "iterclick_parity_planning_gh"
    spec = importlib.util.spec_from_file_location(name, PLAN_GH)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = (
        module  # its dataclass needs the module to be findable while it loads
    )
    try:
        spec.loader.exec_module(module)
    finally:
        del sys.modules[name]
    return module


PLAN = load_planning_gh()
CFG = {
    "organization": "acme-test",
    "project_number": 1,
    "repositories": [{"key": "app", "repo": "acme-test/app"}],
}


class PlanTransport:
    """The planning reader's transport: the same recorded answers, its own ``Result`` type."""

    def __init__(self, *answers):
        self.answers = list(answers)
        self.calls = []

    def run(self, args):
        self.calls.append(list(args))
        code, out, err = self.answers.pop(0)
        return PLAN.Result(code, out, err)


def plan_reader(*answers):
    transport, clock = PlanTransport(*answers), Clock()
    return PLAN.Gh(CFG, transport=transport, sleep=clock), transport, clock


def test_the_planning_module_loaded_by_path_leaves_sys_modules_alone():
    assert "iterclick_parity_planning_gh" not in sys.modules
    assert PLAN.__name__ == "iterclick_parity_planning_gh"


PARITY_REFUSED = [
    ["-X", "POST", GOOD_PATH],
    ["--method", "POST", GOOD_PATH],
    ["--input", "body.json", GOOD_PATH],
    ["-f", "a=b", GOOD_PATH],
    ["-F", "a=1", GOOD_PATH],
    ["--field", "a=b", GOOD_PATH],
    ["--raw-field", "a=b", GOOD_PATH],
    ["repos/{owner}/{repo}/issues/7"],
    ["https://example.test/" + GOOD_PATH],
    ["--hostname", "example.test", GOOD_PATH],
]
PARITY_REFUSED_OTHER = [
    ["issue", "create", "--repo", "acme-test/app"],
    ["pr", "merge", "7", "--repo", "acme-test/app"],
    ["repo", "set-default", "acme-test/app"],
]


@pytest.mark.parametrize(
    "words",
    [["api", *w] for w in PARITY_REFUSED] + PARITY_REFUSED_OTHER,
    ids=lambda w: " ".join(w)[:48],
)
def test_both_readers_refuse_the_same_shapes_before_anything_runs(words):
    gh, transport, clock = plan_reader((0, issue_json(), ""))
    with pytest.raises(PLAN.GhError):
        gh.read(list(words))
    runner = FakeRunner(OK)
    with pytest.raises(gh_read.GhRefused):
        gh_read.read(["gh", *words], runner, Clock())
    assert transport.calls == [] and runner.calls == [] and clock.waits == []


def test_both_readers_pass_the_same_plain_read_and_send_the_same_words():
    gh, transport, _ = plan_reader((0, issue_json(), ""))
    runner = FakeRunner((0, issue_json(), ""))
    assert gh.issue("app", 7)["state"] == "open"
    assert gh_read.issue("acme-test/app", 7, runner, Clock())["state"] == "open"
    assert ["gh", *transport.calls[0]] == runner.calls[0][0] == GOOD_ARGV


@pytest.mark.parametrize(
    "answers",
    [
        [(0, issue_json(), "")],
        [(0, issue_json("closed", "duplicate", logins=("person-a", "person-b")), "")],
        [(0, issue_json(repo="acme-test/other-place"), "")],
        [(1, "", SENTINEL), (0, issue_json("closed", "completed"), "")],
        [(1, "", SENTINEL), (2, "", SENTINEL), (0, issue_json(), "")],
    ],
    ids=["open", "closed duplicate", "transferred", "second try", "third try"],
)
def test_both_readers_give_the_same_answer_and_the_same_waits(answers):
    gh, transport, plan_clock = plan_reader(*answers)
    runner, clock = FakeRunner(*answers), Clock()
    theirs = gh.issue("app", 7)
    ours = gh_read.issue("acme-test/app", 7, runner, clock)
    assert ours["state"] == theirs["state"]
    assert ours["state_reason"] == theirs["state_reason"]
    assert ours["assignees"] == [p["login"] for p in theirs["assignees"]]
    assert theirs["repository_url"].endswith("/" + ours["repository"])
    assert len(runner.calls) == len(transport.calls)
    assert clock.waits == plan_clock.waits


def test_both_readers_fail_the_same_way_after_three_failed_exits():
    answers = [(1, "", SENTINEL), (4, "", SENTINEL), (1, "", SENTINEL)]
    gh, transport, plan_clock = plan_reader(*answers)
    runner, clock = FakeRunner(*answers), Clock()
    with pytest.raises(PLAN.GhError) as theirs:
        gh.issue("app", 7)
    assert (
        theirs.value.exit_code == 3
    )  # the planning reader's "read failed", where this one gives None
    assert gh_read.issue("acme-test/app", 7, runner, clock) is None
    assert len(runner.calls) == len(transport.calls) == 3
    assert clock.waits == plan_clock.waits == [1, 2]
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none found (the task adds new files or changes nothing that other files call).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
