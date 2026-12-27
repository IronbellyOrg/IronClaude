"""Tests for ``scripts/build-template.sh`` of the sc-release-testing-protocol skill.

The script starts the Coder test template build for a promoted commit and reads the run
back. Every test here uses the fake ``gh`` of ``tests/skills/release_testing_fakes.py`` and
reads only tracked files: no workflow is ever dispatched and nothing touches the network.

This file grows with the plan tasks: Task 1 (the three Coder flags and the repeat guard of
``parse_flags``), Task 2 (the defaults in the skill parameter table), Task 3 (the argument
rules of the script), then the look-first scan, the dispatch and the guard tests.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import time
from pathlib import Path

import pytest

from tests.hooks.git_mode import assert_git_executable
from tests.skills.release_testing_fakes import BASH, Result, ScratchRepo, random_roles

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
SCRIPTS_DIR = SKILL_DIR / "scripts"
COMMON = SCRIPTS_DIR / "common.sh"
SKILL_MD = SKILL_DIR / "SKILL.md"

pytestmark = pytest.mark.skipif(
    BASH is None, reason="bash is needed to run the scripts"
)

ALLOWED = "commit coder-repo coder-workflow coder-ref"
GOOD_COMMIT = "0123456789abcdef0123456789abcdef01234567"


def sh(body: str) -> subprocess.CompletedProcess[str]:
    """Run ``body`` in a bash that has sourced ``common.sh`` (its path is ``$1``)."""
    prelude = '. "$1"; USAGE_LINES=("usage: test-script run"); SUBCMD=run; '
    return subprocess.run(
        [str(BASH), "-c", prelude + body, "sh", str(COMMON)],
        text=True,
        capture_output=True,
        stdin=subprocess.DEVNULL,
        timeout=60,
    )


def parse(*args: str, allowed: str = ALLOWED, no_repeat: bool = False):
    """Call ``parse_flags`` and print the three Coder values and the commit."""
    setup = "NO_REPEAT=1; " if no_repeat else ""
    quoted = " ".join("'" + a.replace("'", "'\\''") + "'" for a in args)
    return sh(
        f"{setup}parse_flags '{allowed}' {quoted}; "
        'printf "%s|%s|%s|%s\\n" "$COMMIT" "$CODER_REPO_ARG" "$CODER_WORKFLOW_ARG" "$CODER_REF_ARG"'
    )


def refused(res: subprocess.CompletedProcess[str], text: str) -> None:
    assert res.returncode == 2, (res.stdout, res.stderr)
    assert res.stdout == ""
    assert text in res.stderr, res.stderr
    assert "usage: test-script run" in res.stderr


# ---------------------------------------------------------------------------
# Task 1: the three Coder flags of parse_flags
# ---------------------------------------------------------------------------


def test_each_coder_flag_accepts_a_good_value_and_stores_it() -> None:
    res = parse(
        "--commit",
        GOOD_COMMIT,
        "--coder-repo",
        "acme/tools.v2",
        "--coder-workflow",
        "build-it.yaml",
        "--coder-ref",
        "stage/ref-1",
    )
    assert res.returncode == 0, res.stderr
    assert res.stdout == f"{GOOD_COMMIT}|acme/tools.v2|build-it.yaml|stage/ref-1\n"
    yml = parse("--coder-workflow", "one.two_three-4.yml")
    assert yml.returncode == 0 and yml.stdout.split("|")[2] == "one.two_three-4.yml"


@pytest.mark.parametrize(
    "repo",
    [
        "acme",
        "acme/",
        "/tools",
        "acme/too/many",
        "ac me/tools",
        "acme/tools;x",
        "a b/c",
    ],
)
def test_a_malformed_coder_repo_is_refused(repo: str) -> None:
    refused(parse("--coder-repo", repo), "--coder-repo needs owner/repo")


@pytest.mark.parametrize(
    "workflow",
    [
        "a/b.yml",
        "build",
        "build.yml.txt",
        "build.json",
        ".yml",
        "-x.yml",
        "a b.yml",
        "x.yml;y",
    ],
)
def test_a_malformed_coder_workflow_is_refused(workflow: str) -> None:
    refused(
        parse("--coder-workflow", workflow),
        "--coder-workflow needs a workflow file name",
    )


@pytest.mark.parametrize("ref", ["a..b", "..", "-x", "a b", "a;b", "a~1"])
def test_a_malformed_coder_ref_is_refused(ref: str) -> None:
    refused(parse("--coder-ref", ref), "the value of --coder-ref is not a branch name")


@pytest.mark.parametrize(
    ("flag", "value", "message"),
    [
        # each value is valid except for its leading dash, so only the dash can refuse it
        ("--coder-repo", "-acme/tools", "--coder-repo needs owner/repo"),
        (
            "--coder-workflow",
            "-build.yml",
            "--coder-workflow needs a workflow file name",
        ),
        ("--coder-ref", "-stage", "the value of --coder-ref is not a branch name"),
        # an option-shaped value
        ("--coder-repo", "--commit", "--coder-repo needs owner/repo"),
        ("--coder-workflow", "--commit", "--coder-workflow needs a workflow file name"),
        ("--coder-ref", "--commit", "the value of --coder-ref is not a branch name"),
    ],
)
def test_a_value_that_starts_with_a_dash_is_refused_for_each_coder_flag(
    flag: str, value: str, message: str
) -> None:
    refused(parse(flag, value), message)


def test_the_upstream_project_is_refused_as_coder_repo_in_any_letter_case() -> None:
    for value in (
        "superclaude-org/superclaude_framework",
        "SuperClaude-Org/SuperClaude_Framework",
        "SUPERCLAUDE-ORG/SUPERCLAUDE_FRAMEWORK",
        "superClaude-org/superclaude_Framework",
    ):
        refused(
            parse("--coder-repo", value), "--coder-repo is the public upstream project"
        )


def test_a_repeated_flag_is_refused_only_when_no_repeat_is_on() -> None:
    twice = ("--coder-ref", "one", "--coder-ref", "two")
    refused(parse(*twice, no_repeat=True), "--coder-ref is given twice")
    kept = parse(*twice)
    assert kept.returncode == 0, kept.stderr
    assert kept.stdout.split("|")[3] == "two\n"
    # every flag of the list counts, not only the new ones
    refused(
        parse("--commit", GOOD_COMMIT, "--commit", GOOD_COMMIT, no_repeat=True),
        "--commit is given twice",
    )
    # with the guard off an old flag keeps its behaviour too: the last value wins
    old = sh(
        "parse_flags 'development coder-ref' --development a --coder-ref x --development b; "
        'printf "%s %s\\n" "$DEV" "$CODER_REF_ARG"'
    )
    assert old.returncode == 0, old.stderr
    assert old.stdout == "b x\n"


def test_the_seen_list_is_reset_at_the_start_of_every_call() -> None:
    res = sh(
        "NO_REPEAT=1; "
        "parse_flags 'coder-ref coder-repo' --coder-ref one --coder-repo acme/tools; "
        "parse_flags 'coder-ref coder-repo' --coder-ref two --coder-repo acme/other; "
        'printf "%s %s\\n" "$CODER_REF_ARG" "$CODER_REPO_ARG"'
    )
    assert res.returncode == 0, res.stderr
    assert res.stdout == "two acme/other\n"


def test_names_not_in_the_allowed_list_are_refused_as_unknown_options() -> None:
    for flag, value in (
        ("--coder-repo", "acme/tools"),
        ("--coder-workflow", "build.yml"),
        ("--coder-ref", "stage"),
    ):
        refused(
            parse(flag, value, allowed="commit parent pr"),
            f"{flag} is not an option of run",
        )


def test_need_set_knows_the_three_coder_names() -> None:
    for name, flag, value in (
        ("coder-repo", "--coder-repo", "acme/tools"),
        ("coder-workflow", "--coder-workflow", "build.yml"),
        ("coder-ref", "--coder-ref", "stage"),
    ):
        refused(sh(f"need_set {name}"), f"missing --{name}")
        ok = sh(f"parse_flags '{ALLOWED}' {flag} {value}; need_set {name}; echo fine")
        assert ok.returncode == 0 and ok.stdout == "fine\n", (name, ok.stderr)


# ---------------------------------------------------------------------------
# Task 2: the three defaults live once, in the parameter table of SKILL.md
# ---------------------------------------------------------------------------


def parameter_rows() -> dict[str, list[str]]:
    """The cells of each row of the "Shared skill parameters" table of SKILL.md, by name."""
    text = SKILL_MD.read_text(encoding="utf-8")
    start = text.index("## Shared skill parameters")
    end = text.find("\n## ", start + 1)
    lines = [ln for ln in text[start:end].splitlines() if ln.startswith("|")][2:]
    rows = {}
    for ln in lines:
        cells = [c.strip() for c in ln.strip("|").split("|")]
        rows[cells[0].strip("`")] = cells
    return rows


def test_the_three_defaults_are_read_from_the_skill_table_and_typed_nowhere_else() -> (
    None
):
    rows = parameter_rows()
    wanted = {
        "CODER_REPO": "IronbellyOrg/Coder",
        "CODER_WORKFLOW": "coder-staging-template.yml",
        "CODER_REF": "main",
    }
    assert {n: rows[n][1].strip("`") for n in wanted} == wanted
    for name, default in wanted.items():
        pattern = re.compile(rf"(?<![\w.-]){re.escape(default)}(?![\w.-])")
        hits = [
            (str(p.relative_to(SKILL_DIR)), ln)
            for p in sorted(SKILL_DIR.rglob("*"))
            if p.is_file() and p.suffix != ".pyc" and "__pycache__" not in p.parts
            for ln in p.read_text(encoding="utf-8").splitlines()
            if pattern.search(ln)
        ]
        # one hit: the default cell of its own row of the SKILL.md table, as a table cell only
        assert len(hits) == 1, (name, hits)
        path, line = hits[0]
        cells = [c.strip() for c in line.strip("|").split("|")]
        assert path == "SKILL.md" and cells[0] == f"`{name}`", (name, hits)
        assert cells[1] == f"`{default}`", (name, cells)


# ---------------------------------------------------------------------------
# Task 3: the script, its argument rules, its files-table row
# ---------------------------------------------------------------------------

# BUILD_TEMPLATE_UNDER_TEST is a test-only setting: the guard tests are run against a copy of the
# script that has a forbidden thing added, to prove that each guard fails when it should.
SCRIPT = Path(
    os.environ.get("BUILD_TEMPLATE_UNDER_TEST") or SCRIPTS_DIR / "build-template.sh"
)
UPSTREAM_MIXED = "SuperClaude-Org/SuperClaude_Framework"
GOOD = {
    "--commit": GOOD_COMMIT,
    "--coder-repo": "acme/tools",
    "--coder-workflow": "build.yml",
    "--coder-ref": "stage",
}


def good_args(**changes: str | None) -> list[str]:
    """``run`` with the four good flags; a keyword (``commit``, ``coder_repo``, ...) replaces
    its value, and ``None`` leaves the flag out."""
    values = dict(GOOD)
    for key, value in changes.items():
        flag = "--" + key.replace("_", "-")
        if value is None:
            del values[flag]
        else:
            values[flag] = value
    return ["run", *[x for pair in values.items() for x in pair]]


@pytest.fixture()
def repo(tmp_path: Path) -> ScratchRepo:
    return ScratchRepo(tmp_path, random_roles())


def usage_refused(res: Result, repo: ScratchRepo) -> None:
    assert res.code == 2, (res.stdout, res.stderr)
    assert res.stdout == ""
    assert "usage: build-template.sh" in res.stderr, res.stderr
    assert repo.gh.calls() == []


def test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n() -> None:
    # the tracked script is stored as 100755; the script under test may be a copy (see SCRIPT)
    assert_git_executable(SCRIPTS_DIR / "build-template.sh")
    assert SCRIPT.stat().st_mode & stat.S_IXUSR
    assert SCRIPT.read_text(encoding="utf-8").startswith("#!/bin/bash\n")
    syntax = subprocess.run(
        [str(BASH), "-n", str(SCRIPT)], capture_output=True, text=True
    )
    assert syntax.returncode == 0, syntax.stderr


@pytest.mark.parametrize("flag", list(GOOD))
def test_each_missing_flag_is_a_usage_error_before_any_gh_call(
    repo: ScratchRepo, flag: str
) -> None:
    args = good_args(**{flag[2:].replace("-", "_"): None})
    usage_refused(repo.run(SCRIPT, *args), repo)


@pytest.mark.parametrize(
    "commit",
    [
        GOOD_COMMIT[:39],  # short
        GOOD_COMMIT[:7],
        GOOD_COMMIT.upper(),  # uppercase
        GOOD_COMMIT[:39] + "g",  # a non-hex character
        GOOD_COMMIT + "0",  # too long
    ],
)
def test_a_commit_that_is_not_forty_lowercase_hex_is_a_usage_error(
    repo: ScratchRepo, commit: str
) -> None:
    usage_refused(repo.run(SCRIPT, *good_args(commit=commit)), repo)


@pytest.mark.parametrize("flag", list(GOOD))
def test_a_repeated_flag_is_a_usage_error(repo: ScratchRepo, flag: str) -> None:
    usage_refused(repo.run(SCRIPT, *good_args(), flag, GOOD[flag]), repo)


@pytest.mark.parametrize("flag", list(GOOD))
def test_an_option_shaped_value_is_a_usage_error_for_each_flag(
    repo: ScratchRepo, flag: str
) -> None:
    args = good_args(**{flag[2:].replace("-", "_"): "--coder-ref"})
    usage_refused(repo.run(SCRIPT, *args), repo)


@pytest.mark.parametrize(
    "changes",
    [
        {"coder_repo": "acme"},
        {"coder_repo": "acme/"},
        {"coder_repo": UPSTREAM_MIXED},
        {"coder_repo": UPSTREAM_MIXED.lower()},
        {"coder_repo": UPSTREAM_MIXED.upper()},
        {"coder_workflow": "dir/build.yml"},
        {"coder_workflow": "build"},
        {"coder_workflow": "build.json"},
        {"coder_workflow": "-build.yml"},
        {"coder_ref": "a..b"},
        {"coder_ref": "-stage"},
    ],
)
def test_a_malformed_coder_value_is_a_usage_error(
    repo: ScratchRepo, changes: dict[str, str]
) -> None:
    usage_refused(repo.run(SCRIPT, *good_args(**changes)), repo)


def test_an_unknown_flag_an_unknown_subcommand_and_no_arguments_are_usage_errors(
    repo: ScratchRepo,
) -> None:
    usage_refused(repo.run(SCRIPT, *good_args(), "--nope", "x"), repo)
    usage_refused(repo.run(SCRIPT, "build", *good_args()[1:]), repo)
    usage_refused(repo.run(SCRIPT), repo)
    # the role flags belong to the other scripts: this one takes none of them
    usage_refused(repo.run(SCRIPT, *good_args(), "--development", "stage"), repo)


@pytest.mark.parametrize(
    "setting",
    [
        "RELEASE_TESTING_BUILD_BOUND",
        "RELEASE_TESTING_BUILD_INTERVAL",
        "RELEASE_TESTING_BUILD_FIND_BOUND",
        "RELEASE_TESTING_BUILD_GH_TIMEOUT",
        "RELEASE_TESTING_BUILD_SCAN_BOUND",
    ],
)
def test_a_test_setting_that_is_not_a_number_is_a_usage_error(
    repo: ScratchRepo, setting: str
) -> None:
    res = repo.run(SCRIPT, *good_args(), env={setting: "soon"})
    usage_refused(res, repo)
    assert setting in res.stderr


def test_the_script_text_holds_none_of_the_three_defaults_as_a_whole_word() -> None:
    text = SCRIPT.read_text(encoding="utf-8")
    for default in ("IronbellyOrg/Coder", "coder-staging-template.yml", "main"):
        assert not re.search(rf"\b{re.escape(default)}\b", text), default


def code_lines(text: str) -> list[str]:
    return [
        ln for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith("#")
    ]


def test_the_script_has_no_forbidden_gh_word_and_no_git_call() -> None:
    lines = code_lines(SCRIPT.read_text(encoding="utf-8"))
    for ln in lines:
        if re.search(r"\bgh\b", ln):
            assert not re.search(
                r"\b(api|enable|disable|rerun|cancel|allow_unreleased_tree)\b", ln
            ), ln
        assert not re.search(r"(^|[\s;&|(`$])git\s", ln), ln


def test_the_files_table_lists_the_script_and_no_text_counts_the_scripts() -> None:
    skill = SKILL_MD.read_text(encoding="utf-8")
    files = skill[
        skill.index("## Files of this skill") : skill.index("## Repository and GitHub")
    ]
    assert "| `scripts/build-template.sh` |" in files
    # the shared-helpers row and the header of common.sh do not count the scripts (R1:MR-6)
    common_row = next(
        ln for ln in files.splitlines() if ln.startswith("| `scripts/common.sh` |")
    )
    stale = re.compile(r"\b(?:two|three|four|five) (?:scripts|files)\b")
    assert not stale.search(common_row), common_row
    header = "\n".join(COMMON.read_text(encoding="utf-8").splitlines()[:12])
    assert not stale.search(header), header


# ---------------------------------------------------------------------------
# Task 4: the look-first scan, the version proof and the gh-call rules
# ---------------------------------------------------------------------------

# A commit whose first 12 hex digits are the version of the finished run 49969847578 that fact F5
# of the design read: stg-35c13f457b94-49969847578-1.
COMMIT = "35c13f457b94" + "0" * 28
OTHER_COMMIT = "aaaaaaaaaaaa" + "1" * 28
REPO = "acme/tools"
WORKFLOW = "build.yml"
URL = f"https://github.com/{REPO}/actions/runs"
REFUSED = "TEMPLATE_BUILD not_started why=dispatch_refused"
LIST_ALL = r"run list"
LIST_DISPATCH = r"run list .*--event workflow_dispatch"


def run_row(
    run_id: int,
    *,
    status: str = "completed",
    conclusion: str | None = "success",
    event: str = "workflow_dispatch",
    attempt: int = 1,
) -> dict:
    return {
        "databaseId": run_id,
        "status": status,
        "conclusion": conclusion,
        "event": event,
        "url": f"{URL}/{run_id}",
        "attempt": attempt,
        "createdAt": "2026-12-18T12:00:00Z",
    }


def log_text(*names: str, decoys: bool = True) -> str:
    """A run log in the real shape of fact F5: tab-separated fields, a timestamp in front of
    the text, the two echoed decoy lines of the script, then one D-07 line per name."""
    rows = []
    if decoys:
        rows += [
            'echo "STAGING_VERSION=$VERSION_NAME"',
            "STAGING_VERSION=$VERSION_NAME",
        ]
    rows += [f"STAGING_VERSION={name}" for name in names]
    out = ["stage\tD-06 Push the version\t2026-12-18T12:00:00.0000000Z pushed"]
    for i, row in enumerate(rows):
        out.append(
            f"stage\tD-07 Check the result\t2026-12-18T12:00:0{i}.0000000Z {row}"
        )
    out.append("stage\tD-08 Done\t2026-12-18T12:00:09.0000000Z finished")
    return "\n".join(out) + "\n"


def proof_for(commit: str, run_id: int, attempt: int = 1) -> str:
    return log_text(f"stg-{commit[:12]}-{run_id}-{attempt}")


def fake_runs(
    repo: ScratchRepo, runs: list[dict], dispatch: list[dict] | None = None
) -> None:
    """The two lists the scan reads: all events, then the workflow_dispatch events."""
    repo.gh.on(LIST_ALL, stdout=runs)
    if dispatch is None:
        dispatch = [
            {"databaseId": r["databaseId"], "status": r["status"], "url": r["url"]}
            for r in runs
            if r["event"] == "workflow_dispatch"
        ]
    repo.gh.on(LIST_DISPATCH, stdout=dispatch)
    # a dispatch that no test answers is refused by GitHub itself (an HTTP 4xx answer)
    repo.gh.on(
        r"^workflow run", stderr="HTTP 403: not allowed to run workflows", code=1
    )


def fake_log(repo: ScratchRepo, run_id: int, text: str, **kw: object) -> None:
    repo.gh.on(rf"run view {run_id} .*--log", stdout=text, **kw)  # type: ignore[arg-type]


def scan(
    repo: ScratchRepo, *, env: dict[str, str] | None = None, commit: str = COMMIT
) -> Result:
    args = good_args(commit=commit, coder_repo=REPO, coder_workflow=WORKFLOW)
    return repo.run(SCRIPT, *args, env=env)


def subcommands(repo: ScratchRepo) -> list[str]:
    return [" ".join(c[:2]) for c in repo.gh.calls()]


def reached_dispatch(repo: ScratchRepo, res: Result) -> None:
    """The scan found no proof and no run in flight, so the call went on to the dispatch step. The
    fake gh has no answer for the dispatch, so it is refused: one workflow run call, then the line."""
    assert res.code == 1 and res.stdout.startswith(REFUSED + ": "), (
        res.stdout,
        res.stderr,
    )
    assert [c[:2] for c in repo.gh.calls() if c[0] == "workflow"] == [
        ["workflow", "run"]
    ]
    assert "version=" not in res.stdout


def test_a_finished_run_whose_log_proves_the_commit_is_resumed_and_nothing_is_dispatched(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [run_row(49969847578)])
    fake_log(repo, 49969847578, proof_for(COMMIT, 49969847578))
    res = scan(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.stdout == (
        f"TEMPLATE_BUILD resumed run=49969847578 version=stg-35c13f457b94-49969847578-1 "
        f"commit={COMMIT} url={URL}/49969847578\n"
    )
    calls = repo.gh.calls()
    assert subcommands(repo) == ["run list", "run list", "run view"], calls
    for call in calls:
        assert call[call.index("--repo") + 1] == REPO, call
        assert call[0] != "workflow", call


def test_the_scan_takes_the_attempt_of_that_run_into_the_version_name(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [run_row(7001, attempt=3)])
    fake_log(repo, 7001, proof_for(COMMIT, 7001, attempt=3))
    res = scan(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert f"version=stg-{COMMIT[:12]}-7001-3 " in res.stdout


@pytest.mark.parametrize(
    "bad_log",
    [
        log_text(),  # the decoy lines only, no D-07 answer
        log_text(f"stg-{OTHER_COMMIT[:12]}-8001-1"),  # a version of another commit
        log_text(f"stg-{COMMIT[:12]}-8001-1", f"stg-{COMMIT[:12]}-8001-1"),  # two lines
    ],
    ids=["no-line", "other-commit", "two-lines"],
)
def test_a_log_that_is_not_proof_is_skipped_and_the_scan_reaches_the_dispatch_step(
    repo: ScratchRepo, bad_log: str
) -> None:
    fake_runs(repo, [run_row(8001)])
    fake_log(repo, 8001, bad_log)
    res = scan(repo)
    assert ["run", "view", "8001"] in [
        c[:3] for c in repo.gh.calls()
    ]  # the log was read
    reached_dispatch(repo, res)


def test_the_scan_goes_on_to_an_older_run_that_proves_the_commit(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [run_row(9002), run_row(9001)])
    fake_log(repo, 9002, log_text())
    fake_log(repo, 9001, proof_for(COMMIT, 9001))
    res = scan(repo)
    assert (
        res.code == 0
        and f"resumed run=9001 version=stg-{COMMIT[:12]}-9001-1" in res.stdout
    )


def test_only_finished_successful_runs_are_read(repo: ScratchRepo) -> None:
    runs = [
        run_row(9101, status="completed", conclusion="failure"),
        run_row(9102, status="completed", conclusion="cancelled"),
        run_row(9103, status="completed", conclusion="success"),
    ]
    fake_runs(repo, runs)
    fake_log(repo, 9103, log_text())
    res = scan(repo)
    views = [c for c in repo.gh.calls() if c[:2] == ["run", "view"]]
    assert [c[2] for c in views] == ["9103"], views
    reached_dispatch(repo, res)


def test_a_dispatch_run_that_is_still_running_stops_the_call_with_no_dispatch(
    repo: ScratchRepo,
) -> None:
    runs = [run_row(9201, status="in_progress", conclusion=None)]
    fake_runs(repo, runs)
    res = scan(repo)
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stdout == (
        f"TEMPLATE_BUILD uncertain why=dispatch_in_flight run=9201 url={URL}/9201: "
        "an earlier dispatch run has not finished\n"
    )
    assert subcommands(repo) == ["run list", "run list"]
    for call in repo.gh.calls():
        assert call[call.index("--repo") + 1] == REPO, call


def test_a_dispatch_run_that_appears_during_the_scan_stops_the_call(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    late = [{"databaseId": 9401, "status": "in_progress", "url": f"{URL}/9401"}]
    repo.gh.on_seq(
        LIST_DISPATCH,
        [
            {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
            for x in ([], late)
        ],
    )
    res = scan(repo)
    assert res.code == 1 and "why=dispatch_in_flight run=9401" in res.stdout
    assert all(c[0] != "workflow" for c in repo.gh.calls())


def test_a_run_unfinished_at_the_first_look_stops_the_call_even_if_it_ends_later(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    busy = [{"databaseId": 9402, "status": "in_progress", "url": f"{URL}/9402"}]
    done = [{"databaseId": 9402, "status": "completed", "url": f"{URL}/9402"}]
    repo.gh.on_seq(
        LIST_DISPATCH,
        [
            {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
            for x in (busy, done)
        ],
    )
    res = scan(repo)
    assert res.code == 1 and "why=dispatch_in_flight run=9402" in res.stdout
    assert all(c[0] != "workflow" for c in repo.gh.calls())


def test_a_queued_dispatch_run_counts_as_in_flight_too(repo: ScratchRepo) -> None:
    fake_runs(repo, [run_row(9301, status="queued", conclusion=None)])
    res = scan(repo)
    assert res.code == 1 and "why=dispatch_in_flight run=9301" in res.stdout


def test_a_finished_proof_wins_over_an_in_flight_run_of_another_commit(
    repo: ScratchRepo,
) -> None:
    fake_runs(
        repo,
        [run_row(9402, status="in_progress", conclusion=None), run_row(9401)],
    )
    fake_log(repo, 9401, proof_for(COMMIT, 9401))
    res = scan(repo)
    assert res.code == 0 and "TEMPLATE_BUILD resumed run=9401" in res.stdout


def test_a_failed_or_non_json_list_read_is_run_unreadable_with_no_dispatch(
    repo: ScratchRepo,
) -> None:
    repo.gh.fail(LIST_ALL, stderr="HTTP 502 bad gateway")
    res = scan(repo)
    assert res.code == 1 and res.stdout.startswith(
        "TEMPLATE_BUILD uncertain why=run_unreadable"
    ), res.stdout
    assert subcommands(repo) == ["run list"]


def test_a_non_array_answer_of_either_list_is_run_unreadable(repo: ScratchRepo) -> None:
    repo.gh.on(LIST_ALL, stdout="this is not json")
    res = scan(repo)
    assert (
        res.code == 1
        and "why=run_unreadable" in res.stdout
        and "version=" not in res.stdout
    )
    assert subcommands(repo) == [
        "run list"
    ]  # the first list was read and was not an array
    repo.gh.on(LIST_ALL, stdout=[run_row(1)])
    repo.gh.on(LIST_DISPATCH, stdout={"not": "an array"})
    res2 = scan(repo)
    assert res2.code == 1 and "why=run_unreadable" in res2.stdout
    assert subcommands(repo)[1:] == [
        "run list",
        "run list",
    ]  # the second answer was not an array
    assert all(c[0] != "workflow" for c in repo.gh.calls())


def test_a_failed_second_list_read_is_run_unreadable(repo: ScratchRepo) -> None:
    repo.gh.on(LIST_ALL, stdout=[])
    repo.gh.fail(LIST_DISPATCH, stderr="HTTP 500")
    res = scan(repo)
    assert res.code == 1 and "why=run_unreadable" in res.stdout
    assert subcommands(repo) == ["run list", "run list"]  # both lists were read
    assert all(c[0] != "workflow" for c in repo.gh.calls())


def test_a_log_that_cannot_be_read_for_a_dispatch_run_is_run_unreadable_with_no_dispatch(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [run_row(9501)])
    repo.gh.fail(r"run view 9501 .*--log", stderr="log not found")
    res = scan(repo)
    # a dispatch run is never skipped, whatever the answer says
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stdout.startswith(
        "TEMPLATE_BUILD uncertain why=run_unreadable run=9501"
    ), res.stdout
    assert all(c[0] != "workflow" for c in repo.gh.calls())


@pytest.mark.parametrize("answer", ["log not found", "HTTP 410: Gone"])
def test_the_log_of_an_old_scheduled_run_that_is_gone_is_skipped_with_a_note(
    repo: ScratchRepo, answer: str
) -> None:
    runs = [run_row(9602, event="schedule"), run_row(9601)]
    fake_runs(repo, runs)
    repo.gh.fail(r"run view 9602 .*--log", stderr=answer)
    fake_log(repo, 9601, proof_for(COMMIT, 9601))
    res = scan(repo)
    assert res.code == 0 and "TEMPLATE_BUILD resumed run=9601" in res.stdout, (
        res.stdout,
        res.stderr,
    )
    assert res.stderr.startswith("note: ") and "9602" in res.stderr, res.stderr


@pytest.mark.parametrize("answer", ["HTTP 502 bad gateway", "connection reset"])
def test_another_failure_for_a_scheduled_run_is_not_skipped(
    repo: ScratchRepo, answer: str
) -> None:
    fake_runs(repo, [run_row(9701, event="schedule")])
    repo.gh.fail(r"run view 9701 .*--log", stderr=answer)
    res = scan(repo)
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stdout.startswith(
        "TEMPLATE_BUILD uncertain why=run_unreadable run=9701"
    ), res.stdout


def test_a_timed_out_read_of_a_scheduled_run_is_not_skipped_even_with_the_gone_text(
    repo: ScratchRepo, tmp_path: Path
) -> None:
    fake_runs(repo, [run_row(9801, event="schedule")])
    # a timeout that gives up on the log read after printing the words of a gone log (exit 124)
    folder = tmp_path / "fake-timeout"
    folder.mkdir()
    fake = folder / "timeout"
    fake.write_text(
        '#!/bin/bash\nshift\nif [ "${3:-}" = view ]; then echo "log not found"; exit 124; fi\nexec "$@"\n',
        encoding="utf-8",
    )
    fake.chmod(0o755)
    res = scan(repo, env={"PATH": f"{folder}:{repo.env()['PATH']}"})
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stdout.startswith(
        "TEMPLATE_BUILD uncertain why=run_unreadable run=9801"
    ), res.stdout
    assert "note:" not in res.stderr, res.stderr


def test_a_gh_call_that_hangs_past_its_bound_is_a_failed_read(
    repo: ScratchRepo,
) -> None:
    repo.gh.on(LIST_ALL, stdout=[], run=[["sleep", "5"]])
    started = time.monotonic()
    res = scan(repo, env={"RELEASE_TESTING_BUILD_GH_TIMEOUT": "1"})
    elapsed = time.monotonic() - started
    assert 0.9 <= elapsed < 4.5, (
        elapsed
    )  # the call was cut at its bound, not waited for
    assert res.code == 1 and "why=run_unreadable" in res.stdout, (
        res.stdout,
        res.stderr,
    )
    assert subcommands(repo) == ["run list"]
    assert all(c[0] != "workflow" for c in repo.gh.calls())


def test_the_scan_stops_at_its_bound(repo: ScratchRepo) -> None:
    runs = [run_row(9800 + i) for i in range(4)]
    fake_runs(repo, runs)
    for r in runs:
        fake_log(repo, r["databaseId"], log_text(), run=[["sleep", "2"]])
    started = time.monotonic()
    res = scan(repo, env={"RELEASE_TESTING_BUILD_SCAN_BOUND": "1"})
    assert time.monotonic() - started < 7
    assert res.code == 1 and "why=run_unreadable" in res.stdout, (
        res.stdout,
        res.stderr,
    )
    views = [c for c in repo.gh.calls() if c[:2] == ["run", "view"]]
    assert len(views) == 1, views  # the second read never started
    assert all(c[0] != "workflow" for c in repo.gh.calls())


def test_the_version_name_is_matched_through_escape_bytes_and_carriage_returns(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [run_row(9901)])
    name = f"stg-{COMMIT[:12]}-9901-1"
    noisy = log_text(name).replace(
        f"STAGING_VERSION={name}", f"\x1b[32;1mSTAGING_VERSION={name}\x1b[0m\r"
    )
    fake_log(repo, 9901, noisy)
    res = scan(repo)
    assert res.code == 0 and f"version={name} " in res.stdout, (res.stdout, res.stderr)


def test_a_decoy_that_only_looks_like_the_answer_is_never_taken_for_it(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [run_row(9951)])
    # the word D-07 in the wrong field, and the right field with the wrong shape
    text = (
        f"other\tD-07 Check the result\t2026-12-18T12:00:00Z see STAGING_VERSION=stg-{COMMIT[:12]}-9951-1\n"
        f"stage\tD-06 Push the version\t2026-12-18T12:00:00Z STAGING_VERSION=stg-{COMMIT[:12]}-9951-1\n"
        f"stage\tD-07 Check the result\t2026-12-18T12:00:00Z STAGING_VERSION=stg-{COMMIT[:12]}-9951\n"
    )
    fake_log(repo, 9951, text)
    res = scan(repo)
    assert ["run", "view", "9951"] in [
        c[:3] for c in repo.gh.calls()
    ]  # the log was read
    reached_dispatch(repo, res)


def path_without_timeout(repo: ScratchRepo, tmp_path: Path) -> dict[str, str]:
    """An environment whose PATH holds the tools the script needs, the fake gh and no timeout."""
    only = tmp_path / "only-these-tools"
    only.mkdir()
    for tool in (
        "bash",
        "jq",
        "sed",
        "awk",
        "tr",
        "cut",
        "dirname",
        "date",
        "sleep",
        "kill",
    ):
        found = shutil.which(tool)
        assert found, tool
        (only / tool).symlink_to(found)
    (only / "gh").symlink_to(repo.bin_dir / "gh")
    assert shutil.which("timeout", path=str(only)) is None
    return {"PATH": str(only)}


def test_the_script_still_gives_its_normal_lines_when_timeout_is_not_on_the_path(
    repo: ScratchRepo, tmp_path: Path
) -> None:
    fake_runs(repo, [run_row(9961)])
    fake_log(repo, 9961, proof_for(COMMIT, 9961))
    res = scan(repo, env=path_without_timeout(repo, tmp_path))
    assert res.code == 0 and "TEMPLATE_BUILD resumed run=9961" in res.stdout, (
        res.stdout,
        res.stderr,
    )


def test_every_call_of_the_scan_carries_the_repo_and_the_workflow_and_the_list_size(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [run_row(9971), run_row(9972, event="schedule")])
    fake_log(repo, 9971, log_text())
    fake_log(repo, 9972, log_text())
    res = scan(repo)
    reached_dispatch(repo, res)
    calls = repo.gh.calls()
    assert subcommands(repo) == [
        "run list",
        "run list",
        "run view",
        "run view",
        "run list",
        "workflow run",
    ], calls
    for call in calls:
        assert call[call.index("--repo") + 1] == REPO, call
    lists = [c for c in calls if c[:2] == ["run", "list"]]
    assert all(c[c.index("--workflow") + 1] == WORKFLOW for c in lists), lists
    assert all(c[c.index("--limit") + 1] == "20" for c in lists), lists
    assert any(
        "--event" in c and c[c.index("--event") + 1] == "workflow_dispatch"
        for c in lists
    )


# ---------------------------------------------------------------------------
# Task 5: the dispatch, the run identification, the wait and the judgment
# ---------------------------------------------------------------------------

FAST = {"RELEASE_TESTING_BUILD_INTERVAL": "0.05", "RELEASE_TESTING_BUILD_BOUND": "6"}
NEW_RUN = 5001


def view(
    run_id: int,
    status: str,
    conclusion: str = "",
    *,
    event: str = "workflow_dispatch",
    attempt: int = 1,
    url: str | None = None,
) -> dict:
    """One answer of ``gh run view <id> --json ...``, in the form ``FakeGh.on_seq`` takes."""
    body = {
        "databaseId": run_id,
        "status": status,
        "conclusion": conclusion,
        "attempt": attempt,
        "url": url or f"{URL}/{run_id}",
        "event": event,
    }
    return {"stdout": json.dumps(body), "stderr": "", "code": 0, "run": []}


def fake_view(repo: ScratchRepo, run_id: int, answers: list[dict]) -> None:
    repo.gh.on_seq(rf"run view {run_id} .*--json", answers)


def fake_dispatch(
    repo: ScratchRepo, run_id: int | None = NEW_RUN, url: str | None = None
) -> None:
    """The answer of ``gh workflow run``: the URL of the new run on its own line (or no URL)."""
    out = "" if run_id is None else f"{url or f'{URL}/{run_id}'}\n"
    repo.gh.on(r"^workflow run", stdout=out)


def dispatch_calls(repo: ScratchRepo) -> list[list[str]]:
    return [c for c in repo.gh.calls() if c[0] == "workflow"]


def finished_build(
    repo: ScratchRepo, conclusion: str = "success", log: str | None = None
) -> None:
    """The simplest whole build: nothing to resume, the dispatch prints the URL, the run view
    answers queued, in_progress, then completed, and the log answers ``log`` (a proof by default)."""
    fake_runs(repo, [], dispatch=[])
    fake_dispatch(repo)
    fake_view(
        repo,
        NEW_RUN,
        [
            view(NEW_RUN, "queued"),
            view(NEW_RUN, "in_progress"),
            view(NEW_RUN, "completed", conclusion),
        ],
    )
    fake_log(repo, NEW_RUN, log if log is not None else proof_for(COMMIT, NEW_RUN))


def test_the_dispatch_carries_the_promoted_commit_and_nothing_else(
    repo: ScratchRepo,
) -> None:
    m = repo.make_merge()
    assert m != repo.x and len(m) == 40
    finished_build(repo, log=proof_for(m, NEW_RUN))
    res = scan(repo, env=FAST, commit=m)
    assert res.code == 0, (res.stdout, res.stderr)
    (call,) = dispatch_calls(repo)
    assert call == [
        "workflow",
        "run",
        WORKFLOW,
        "--repo",
        REPO,
        "--ref",
        "stage",
        "-f",
        f"sha={m}",
    ]
    assert all(repo.x not in " ".join(c) for c in repo.gh.calls())
    assert " ".join(call).count("sha=") == 1
    assert "allow_unreleased_tree" not in " ".join(call)


def test_a_successful_build_prints_dispatched_then_done_with_the_proven_version(
    repo: ScratchRepo,
) -> None:
    finished_build(repo)
    res = scan(repo, env=FAST)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.stdout.splitlines() == [
        f"TEMPLATE_BUILD dispatched run={NEW_RUN} url={URL}/{NEW_RUN} commit={COMMIT}",
        f"TEMPLATE_BUILD done run={NEW_RUN} version=stg-{COMMIT[:12]}-{NEW_RUN}-1 commit={COMMIT} url={URL}/{NEW_RUN}",
    ]
    assert len(dispatch_calls(repo)) == 1
    views = [c for c in repo.gh.calls() if c[:2] == ["run", "view"]]
    json_views = [c for c in views if "--json" in c]
    assert (
        len(json_views) == 3 and len(views) == 4
    )  # queued, in_progress, completed, then the log
    assert json_views[0][-1] == "status,conclusion,attempt,url,event,databaseId"


def test_the_version_name_carries_the_attempt_of_the_finished_run(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    fake_dispatch(repo)
    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success", attempt=2)])
    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN, attempt=2))
    res = scan(repo, env=FAST)
    assert res.code == 0 and f"version=stg-{COMMIT[:12]}-{NEW_RUN}-2 " in res.stdout, (
        res.stdout
    )


def test_the_defaults_of_the_skill_table_name_every_call_and_the_dispatch_ref(
    repo: ScratchRepo,
) -> None:
    rows = parameter_rows()
    default_repo = rows["CODER_REPO"][1].strip("`")
    default_wf = rows["CODER_WORKFLOW"][1].strip("`")
    default_ref = rows["CODER_REF"][1].strip("`")
    run_url = f"https://github.com/{default_repo}/actions/runs"
    fake_runs(repo, [], dispatch=[])
    fake_dispatch(repo, url=f"{run_url}/{NEW_RUN}")
    repo.gh.on_seq(
        rf"run view {NEW_RUN} .*--json",
        [
            {
                "stdout": json.dumps(
                    {
                        "databaseId": NEW_RUN,
                        "status": "completed",
                        "conclusion": "success",
                        "attempt": 1,
                        "url": f"{run_url}/{NEW_RUN}",
                        "event": "workflow_dispatch",
                    }
                ),
                "stderr": "",
                "code": 0,
                "run": [],
            }
        ],
    )
    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
    args = good_args(
        coder_repo=default_repo,
        coder_workflow=default_wf,
        coder_ref=default_ref,
        commit=COMMIT,
    )
    res = repo.run(SCRIPT, *args, env=FAST)
    assert res.code == 0, (res.stdout, res.stderr)
    for call in repo.gh.calls():
        assert call[call.index("--repo") + 1] == default_repo, call
    (call,) = dispatch_calls(repo)
    assert (
        call[:3] == ["workflow", "run", default_wf]
        and call[call.index("--ref") + 1] == default_ref
    )
    lists = [c for c in repo.gh.calls() if c[:2] == ["run", "list"]]
    assert all(c[c.index("--workflow") + 1] == default_wf for c in lists)


def test_an_override_of_the_repo_and_the_workflow_changes_every_call(
    repo: ScratchRepo,
) -> None:
    other_repo, other_wf = "other-org/other.tools", "other-build.yaml"
    run_url = f"https://github.com/{other_repo}/actions/runs"
    fake_runs(repo, [], dispatch=[])
    fake_dispatch(repo, url=f"{run_url}/{NEW_RUN}")
    repo.gh.on_seq(
        rf"run view {NEW_RUN} .*--json",
        [view(NEW_RUN, "completed", "success", url=f"{run_url}/{NEW_RUN}")],
    )
    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
    args = good_args(coder_repo=other_repo, coder_workflow=other_wf, commit=COMMIT)
    res = repo.run(SCRIPT, *args, env=FAST)
    assert res.code == 0, (res.stdout, res.stderr)
    calls = repo.gh.calls()
    assert {" ".join(c[:2]) for c in calls} == {"run list", "workflow run", "run view"}
    for call in calls:
        assert call[call.index("--repo") + 1] == other_repo, call
        assert REPO not in call and WORKFLOW not in call, call
    assert [c for c in calls if c[:2] == ["run", "view"] and "--log" in c], (
        calls
    )  # the log read too


def test_an_older_scheduled_run_and_an_earlier_dispatch_run_are_never_taken_for_the_new_one(
    repo: ScratchRepo,
) -> None:
    older = [
        run_row(4001, event="schedule"),
        run_row(4002),
    ]
    other = log_text(f"stg-{OTHER_COMMIT[:12]}-4001-1")
    fake_runs(repo, older)
    fake_log(repo, 4001, other)
    fake_log(repo, 4002, log_text(f"stg-{OTHER_COMMIT[:12]}-4002-1"))
    fake_dispatch(repo)
    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success")])
    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
    res = scan(repo, env=FAST)
    assert res.code == 0, (res.stdout, res.stderr)
    assert f"done run={NEW_RUN} version=stg-{COMMIT[:12]}-{NEW_RUN}-1" in res.stdout
    assert "4001" not in res.stdout and "4002" not in res.stdout


def test_the_run_is_found_by_the_baseline_difference_when_no_url_is_printed(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [run_row(4002)])
    fake_log(repo, 4002, log_text())
    base = [{"databaseId": 4002, "status": "completed", "url": f"{URL}/4002"}]
    after = [
        *base,
        {"databaseId": NEW_RUN, "status": "queued", "url": f"{URL}/{NEW_RUN}"},
    ]
    repo.gh.on_seq(
        LIST_DISPATCH,
        [
            {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
            for x in (base, base, after)
        ],
    )
    fake_dispatch(repo, None)
    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success")])
    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
    res = scan(repo, env=FAST)
    assert res.code == 0, (res.stdout, res.stderr)
    assert f"dispatched run={NEW_RUN} url={URL}/{NEW_RUN}" in res.stdout
    assert f"done run={NEW_RUN}" in res.stdout


def test_two_new_dispatch_runs_are_ambiguous_and_no_new_run_is_not_found(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    two = [
        {"databaseId": 6001, "status": "queued", "url": f"{URL}/6001"},
        {"databaseId": 6002, "status": "queued", "url": f"{URL}/6002"},
    ]
    repo.gh.on_seq(
        LIST_DISPATCH,
        [
            {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
            for x in ([], [], two)
        ],
    )
    fake_dispatch(repo, None)
    res = scan(repo, env=FAST)
    assert res.code == 1 and res.stdout.startswith(
        "TEMPLATE_BUILD uncertain why=run_ambiguous"
    ), res.stdout
    assert "version=" not in res.stdout and len(dispatch_calls(repo)) == 1

    repo.gh.on(LIST_DISPATCH, stdout=[])
    res2 = scan(repo, env={**FAST, "RELEASE_TESTING_BUILD_FIND_BOUND": "1"})
    assert res2.code == 1 and res2.stdout.startswith(
        "TEMPLATE_BUILD uncertain why=run_not_found"
    ), res2.stdout
    assert "version=" not in res2.stdout


def test_a_failed_read_while_looking_for_the_new_run_is_run_unreadable(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    repo.gh.on_seq(
        LIST_DISPATCH,
        [
            {"stdout": "[]", "stderr": "", "code": 0, "run": []},
            {"stdout": "[]", "stderr": "", "code": 0, "run": []},
            {"stdout": "", "stderr": "HTTP 502", "code": 1, "run": []},
        ],
    )
    fake_dispatch(repo, None)
    res = scan(repo, env=FAST)
    assert res.code == 1 and res.stdout.startswith(
        "TEMPLATE_BUILD uncertain why=run_unreadable"
    ), res.stdout
    assert (
        len(dispatch_calls(repo)) == 1
    )  # the dispatch was made; its run could not be looked for
    assert "dispatched" not in res.stdout


def test_a_printed_url_of_another_repo_is_never_taken_as_the_run(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    fake_dispatch(repo, url="https://github.com/someone-else/tools/actions/runs/777")
    after = [{"databaseId": NEW_RUN, "status": "queued", "url": f"{URL}/{NEW_RUN}"}]
    repo.gh.on_seq(
        LIST_DISPATCH,
        [
            {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
            for x in ([], [], after)
        ],
    )
    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success")])
    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
    res = scan(repo, env=FAST)
    assert res.code == 0 and f"dispatched run={NEW_RUN} " in res.stdout, (
        res.stdout,
        res.stderr,
    )
    assert all("777" not in " ".join(c) for c in repo.gh.calls())


def test_the_repo_is_compared_without_regard_to_letter_case(repo: ScratchRepo) -> None:
    cased = f"https://github.com/Acme/Tools/actions/runs/{NEW_RUN}"
    fake_runs(repo, [], dispatch=[])
    fake_dispatch(repo, url=cased)
    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success", url=cased)])
    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
    res = scan(repo, env=FAST)
    assert res.code == 0 and f"url={cased} " in res.stdout, (res.stdout, res.stderr)


def test_the_baseline_is_the_newest_dispatch_runs_not_the_newest_of_all_events(
    repo: ScratchRepo,
) -> None:
    old_dispatch = 3000
    newest_20 = [
        run_row(3100 + i, event="schedule") for i in range(20)
    ]  # fills the list of all events
    repo.gh.on(LIST_ALL, stdout=newest_20)
    for r in newest_20:
        repo.gh.fail(rf"run view {r['databaseId']} .*--log", stderr="log not found")
    base = [
        {
            "databaseId": old_dispatch,
            "status": "completed",
            "url": f"{URL}/{old_dispatch}",
        }
    ]
    after = [
        {"databaseId": NEW_RUN, "status": "queued", "url": f"{URL}/{NEW_RUN}"},
        *base,
    ]
    repo.gh.on_seq(
        LIST_DISPATCH,
        [
            {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
            for x in (base, base, after)
        ],
    )
    fake_dispatch(repo, None)
    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success")])
    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
    res = scan(repo, env=FAST)
    assert res.code == 0 and f"dispatched run={NEW_RUN} " in res.stdout, (
        res.stdout,
        res.stderr,
    )


def test_a_dispatch_that_is_refused_is_not_started_and_prints_the_clipped_reason(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    repo.gh.on(
        r"^workflow run",
        stderr="HTTP 403: no permission\x1b[31m to run workflows\r",
        code=1,
    )
    res = scan(repo, env=FAST)
    assert res.code == 1, (res.stdout, res.stderr)
    # control characters are cut out of the reason, so it can never forge a line of ours
    assert res.stdout == f"{REFUSED}: HTTP 403: no permission[31m to run workflows\n", (
        res.stdout
    )
    assert (
        "\x1b" not in res.stdout
        and "version=" not in res.stdout
        and "done" not in res.stdout
    )
    assert len(dispatch_calls(repo)) == 1


@pytest.mark.parametrize("conclusion", ["failure", "cancelled", "timed_out"])
def test_any_conclusion_but_success_is_failed_with_that_conclusion(
    repo: ScratchRepo, conclusion: str
) -> None:
    finished_build(repo, conclusion=conclusion)
    res = scan(repo, env=FAST)
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stdout.splitlines()[-1] == (
        f"TEMPLATE_BUILD failed run={NEW_RUN} conclusion={conclusion} url={URL}/{NEW_RUN} commit={COMMIT}"
    )
    assert "version=" not in res.stdout and " done " not in res.stdout
    assert not any(
        "--log" in c for c in repo.gh.calls()
    )  # no log is read for a failed run


def test_a_run_that_does_not_finish_in_the_wait_bound_is_timeout_and_nothing_is_cancelled(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    fake_dispatch(repo)
    fake_view(repo, NEW_RUN, [view(NEW_RUN, "in_progress")])
    res = scan(
        repo,
        env={
            "RELEASE_TESTING_BUILD_INTERVAL": "0.1",
            "RELEASE_TESTING_BUILD_BOUND": "1",
        },
    )
    assert res.code == 1, (res.stdout, res.stderr)
    last = res.stdout.splitlines()[-1]
    assert re.fullmatch(
        rf"TEMPLATE_BUILD timeout run={NEW_RUN} url={re.escape(URL)}/{NEW_RUN} commit={COMMIT} waited=[0-9]+",
        last,
    ), last
    assert "version=" not in res.stdout
    assert [c[:2] for c in repo.gh.calls() if c[0] not in ("run", "workflow")] == []
    assert all(c[:2] != ["run", "cancel"] for c in repo.gh.calls())


@pytest.mark.parametrize(
    "answer",
    [
        {"stdout": "", "stderr": "HTTP 500", "code": 1, "run": []},
        {"stdout": "not json at all", "stderr": "", "code": 0, "run": []},
        view(NEW_RUN + 1, "completed", "success"),  # another run id
        view(NEW_RUN, "completed", "success", event="schedule"),  # another event
        view(
            NEW_RUN,
            "completed",
            "success",
            url=f"https://github.com/other/tools/actions/runs/{NEW_RUN}",
        ),
    ],
    ids=["read-fails", "not-json", "other-id", "other-event", "other-url"],
)
def test_a_run_view_that_fails_or_names_something_else_is_run_unreadable(
    repo: ScratchRepo, answer: dict
) -> None:
    fake_runs(repo, [], dispatch=[])
    fake_dispatch(repo)
    fake_view(repo, NEW_RUN, [answer])
    res = scan(repo, env=FAST)
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stdout.splitlines()[-1].startswith(
        "TEMPLATE_BUILD uncertain why=run_unreadable"
    ), res.stdout
    assert "version=" not in res.stdout and " done " not in res.stdout
    assert len(dispatch_calls(repo)) == 1
    assert ["run", "view", str(NEW_RUN)] in [
        c[:3] for c in repo.gh.calls()
    ]  # the run was read


def test_a_log_that_cannot_be_read_after_success_is_run_unreadable(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    fake_dispatch(repo)
    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success")])
    repo.gh.fail(rf"run view {NEW_RUN} .*--log", stderr="HTTP 500")
    res = scan(repo, env=FAST)
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stdout.splitlines()[-1].startswith(
        f"TEMPLATE_BUILD uncertain why=run_unreadable run={NEW_RUN}"
    )
    assert "version=" not in res.stdout and " done " not in res.stdout


def test_a_log_with_the_decoys_only_is_version_missing(repo: ScratchRepo) -> None:
    finished_build(repo, log=log_text())
    res = scan(repo, env=FAST)
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stdout.splitlines()[-1].startswith(
        f"TEMPLATE_BUILD uncertain why=version_missing run={NEW_RUN}"
    )
    assert "version=" not in res.stdout.splitlines()[-1] and " done " not in res.stdout


@pytest.mark.parametrize(
    "bad_log",
    [
        log_text(f"stg-{OTHER_COMMIT[:12]}-{NEW_RUN}-1"),  # another commit
        log_text(
            f"stg-{COMMIT[:12]}-{NEW_RUN}-1", f"stg-{COMMIT[:12]}-{NEW_RUN}-1"
        ),  # two lines
        log_text(
            f"stg-{COMMIT[:12]}-{NEW_RUN + 1}-1"
        ),  # the right commit, another run id
        log_text(f"stg-{COMMIT[:12]}-{NEW_RUN}-9"),  # the right commit, another attempt
    ],
    ids=["other-commit", "two-lines", "other-run-id", "other-attempt"],
)
def test_a_wrong_or_repeated_version_line_is_version_mismatch(
    repo: ScratchRepo, bad_log: str
) -> None:
    finished_build(repo, log=bad_log)
    res = scan(repo, env=FAST)
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stdout.splitlines()[-1].startswith(
        f"TEMPLATE_BUILD uncertain why=version_mismatch run={NEW_RUN}"
    )
    assert "version=" not in res.stdout.splitlines()[-1] and " done " not in res.stdout


def test_escape_bytes_around_the_version_line_do_not_break_the_match(
    repo: ScratchRepo,
) -> None:
    name = f"stg-{COMMIT[:12]}-{NEW_RUN}-1"
    noisy = proof_for(COMMIT, NEW_RUN).replace(
        f"STAGING_VERSION={name}", f"\x1b[32;1mSTAGING_VERSION={name}\x1b[0m\r"
    )
    finished_build(repo, log=noisy)
    res = scan(repo, env=FAST)
    assert res.code == 0 and f"done run={NEW_RUN} version={name} " in res.stdout, (
        res.stdout,
        res.stderr,
    )


def test_a_second_call_after_a_done_resumes_and_dispatches_nothing(
    repo: ScratchRepo,
) -> None:
    finished_build(repo)
    first = scan(repo, env=FAST)
    assert first.code == 0 and len(dispatch_calls(repo)) == 1
    # the same world, one call later: the finished run is now in the list
    fake_runs(repo, [run_row(NEW_RUN)])
    second = scan(repo, env=FAST)
    assert second.code == 0, (second.stdout, second.stderr)
    assert second.stdout.startswith(
        f"TEMPLATE_BUILD resumed run={NEW_RUN} version=stg-{COMMIT[:12]}-{NEW_RUN}-1"
    )
    assert len(dispatch_calls(repo)) == 1  # still the one dispatch of the first call


def test_a_cancelled_run_is_failed_and_a_later_call_finds_the_build_that_took_its_place(
    repo: ScratchRepo,
) -> None:
    finished_build(repo, conclusion="cancelled")
    first = scan(repo, env=FAST)
    assert first.code == 1 and "failed run=5001 conclusion=cancelled" in first.stdout
    # the newer run (a scheduled tick behind the same queue) finished and built this commit
    later = 5002
    fake_runs(
        repo,
        [run_row(later, event="schedule"), run_row(NEW_RUN, conclusion="cancelled")],
    )
    fake_log(repo, later, proof_for(COMMIT, later))
    second = scan(repo, env=FAST)
    assert second.code == 0 and f"resumed run={later} " in second.stdout, (
        second.stdout,
        second.stderr,
    )


def test_a_red_earlier_run_does_not_block_a_new_dispatch(repo: ScratchRepo) -> None:
    finished_build(repo)
    fake_runs(repo, [run_row(4500, conclusion="failure")], dispatch=[])
    fake_dispatch(
        repo
    )  # fake_runs makes an unanswered dispatch a refusal, so answer it again
    res = scan(repo, env=FAST)
    assert res.code == 0 and len(dispatch_calls(repo)) == 1, (res.stdout, res.stderr)


def test_a_second_call_while_the_first_run_still_runs_is_dispatch_in_flight(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    first_after = [
        {"databaseId": NEW_RUN, "status": "in_progress", "url": f"{URL}/{NEW_RUN}"}
    ]
    repo.gh.on_seq(
        LIST_DISPATCH,
        [
            {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
            for x in ([], [], first_after)
        ],
    )
    fake_dispatch(repo)
    fake_view(repo, NEW_RUN, [view(NEW_RUN, "in_progress")])
    first = scan(
        repo,
        env={
            "RELEASE_TESTING_BUILD_INTERVAL": "0.1",
            "RELEASE_TESTING_BUILD_BOUND": "1",
        },
    )
    assert first.stdout.splitlines()[-1].startswith("TEMPLATE_BUILD timeout"), (
        first.stdout
    )
    second = scan(repo, env=FAST)
    assert second.code == 1, (second.stdout, second.stderr)
    assert second.stdout.startswith(
        f"TEMPLATE_BUILD uncertain why=dispatch_in_flight run={NEW_RUN}"
    ), second.stdout
    assert len(dispatch_calls(repo)) == 1  # the second call dispatched nothing


def test_a_run_view_that_hangs_ends_the_script_within_its_bounds(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    fake_dispatch(repo)
    repo.gh.on(rf"run view {NEW_RUN} .*--json", stdout="{}", run=[["sleep", "5"]])
    started = time.monotonic()
    res = scan(repo, env={**FAST, "RELEASE_TESTING_BUILD_GH_TIMEOUT": "1"})
    elapsed = time.monotonic() - started
    assert 0.9 <= elapsed < 4.5, elapsed  # cut at its bound, not waited for
    assert len(dispatch_calls(repo)) == 1
    assert res.code == 1 and res.stdout.splitlines()[-1].startswith(
        "TEMPLATE_BUILD uncertain why=run_unreadable"
    )


def test_stdout_of_every_case_that_is_not_resumed_or_done_holds_no_version(
    repo: ScratchRepo,
) -> None:
    finished_build(repo, conclusion="failure")
    res = scan(repo, env=FAST)
    assert "TEMPLATE_BUILD failed" in res.stdout  # the build ran and failed
    assert "version=" not in res.stdout
    assert not re.search(r"\bdone\b", res.stdout)


def test_the_interim_line_is_gone_from_the_script() -> None:
    text = SCRIPT.read_text(encoding="utf-8")
    assert "not installed yet" not in text
    assert "Interim body" not in text


# ---------------------------------------------------------------------------
# Task 6: the guard tests of the whole script (each one is proven live by a mutated copy of the
# script that has the forbidden thing added, see artifacts/t6-mutations.log of the plan package)
# ---------------------------------------------------------------------------

CANARY = "canary-gh-token-0001"  # the GH_TOKEN value that ScratchRepo.env() puts in the environment


def file_state(*roots: Path) -> dict[str, str]:
    """Every file under the roots with a hash of its bytes, and every folder: a tree snapshot."""
    state: dict[str, str] = {}
    for root in roots:
        for path in sorted(root.rglob("*")):
            key = str(path)
            if path.is_symlink():
                state[key] = "link:" + os.readlink(path)
            elif path.is_dir():
                state[key] = "dir"
            else:
                state[key] = hashlib.sha256(path.read_bytes()).hexdigest()
    return state


def test_guard_the_gh_token_canary_is_in_no_output_and_no_recorded_call(
    repo: ScratchRepo,
) -> None:
    assert repo.env()["GH_TOKEN"] == CANARY
    finished_build(repo)
    ok = scan(repo, env=FAST)
    assert ok.code == 0, (ok.stdout, ok.stderr)
    # a refused dispatch and a failed build print other lines: the canary is in none of them
    fake_runs(repo, [], dispatch=[])
    repo.gh.on(r"^workflow run", stderr="HTTP 403: no permission", code=1)
    denied = scan(repo, env=FAST)
    assert denied.code == 1
    for res in (ok, denied):
        assert CANARY not in res.stdout and CANARY not in res.stderr
    assert all(CANARY not in " ".join(c) for c in repo.gh.calls())
    assert repo.gh.bodies() == []


def test_guard_the_script_writes_no_file_and_makes_no_folder(repo: ScratchRepo) -> None:
    finished_build(repo)
    before = file_state(repo.work, repo.tmp, repo.home)
    res = scan(repo, env=FAST)
    assert res.code == 0, (res.stdout, res.stderr)
    assert file_state(repo.work, repo.tmp, repo.home) == before


def test_guard_only_the_three_gh_subcommands_are_called_and_none_of_the_forbidden_ones(
    repo: ScratchRepo,
) -> None:
    finished_build(repo)
    res = scan(repo, env=FAST)
    assert res.code == 0, (res.stdout, res.stderr)
    used = {" ".join(c[:2]) for c in repo.gh.calls()}
    assert used <= {"workflow run", "run list", "run view"}, used
    assert used == {"workflow run", "run list", "run view"}, used
    for call in repo.gh.calls():
        assert call[0] != "api" and not {
            "enable",
            "disable",
            "rerun",
            "cancel",
            "delete",
        } & set(call[:2]), call
        assert "allow_unreleased_tree" not in " ".join(call)
    # and no gh line of the text names a forbidden word, whether it is written gh or gh_call
    for ln in code_lines(SCRIPT.read_text(encoding="utf-8")):
        if re.search(r"\bgh(_call)?\b", ln):
            assert not re.search(
                r"\b(api|enable|disable|rerun|cancel|delete|allow_unreleased_tree)\b",
                ln,
            ), ln


def test_guard_the_a6_scan_finds_no_unscoped_gh_line_in_the_script_alone(
    tmp_path: Path,
) -> None:
    from tests.skills.test_release_testing_baselines import unscoped_gh_lines

    copy = (
        tmp_path
        / "src"
        / "superclaude"
        / "skills"
        / "sc-release-testing-protocol"
        / "scripts"
    )
    copy.mkdir(parents=True)
    shutil.copyfile(SCRIPT, copy / "build-template.sh")
    # every gh run ... and gh workflow ... string of the script, also in printf or note text,
    # carries --repo or is not written as a gh command
    assert unscoped_gh_lines(tmp_path) == {}


def test_guard_a_real_promoted_line_gives_the_commit_the_dispatch_carries(
    repo: ScratchRepo,
) -> None:
    from tests.skills import test_release_testing_promote as promote_tests

    m = repo.make_merge()
    promote_tests.gh_merge_flow(repo, m)
    poll = promote_tests.Poll(
        repo,
        [promote_tests.poll_json(repo.x, "polling"), promote_tests.poll_json(repo.x)],
    )
    promoted = promote_tests.run_cmd(
        repo, poll
    )  # the existing promote.sh run, unchanged
    assert promoted.code == 0, (promoted.stdout, promoted.stderr)
    found = re.fullmatch(
        r"PROMOTED commit=([0-9a-f]{40}) source=([0-9a-f]{40}) pr=[0-9]+",
        promoted.lines[-1],
    )
    assert found, promoted.lines
    commit, source = (
        found.groups()
    )  # the value comes from the line, it is not typed here
    assert commit == m and source == repo.x and commit != source
    before = len(repo.gh.calls())
    finished_build(repo, log=proof_for(commit, NEW_RUN))
    res = scan(repo, env=FAST, commit=commit)
    assert res.code == 0, (res.stdout, res.stderr)
    (call,) = [c for c in repo.gh.calls()[before:] if c[0] == "workflow"]
    assert call[-2:] == ["-f", f"sha={commit}"]
    assert all(source not in " ".join(c) for c in repo.gh.calls()[before:])


def test_guard_the_bounds_of_the_header_are_assignments_of_the_script() -> None:
    text = SCRIPT.read_text(encoding="utf-8")
    values = {
        name: int(num)
        for name, num in re.findall(
            r"^(POLL_INTERVAL|WAIT_BOUND|FIND_BOUND|GH_TIMEOUT|SCAN_BOUND|LIST_SIZE)=([0-9]+)$",
            text,
            re.M,
        )
    }
    assert set(values) == {
        "POLL_INTERVAL",
        "WAIT_BOUND",
        "FIND_BOUND",
        "GH_TIMEOUT",
        "SCAN_BOUND",
        "LIST_SIZE",
    }
    header = " ".join(
        " ".join(text.split("\nset -u")[0].splitlines()).replace("#", " ").split()
    )
    for name, words in {
        "POLL_INTERVAL": r"poll interval ([0-9]+)",
        "WAIT_BOUND": r"wait bound ([0-9]+)",
        "FIND_BOUND": r"find bound ([0-9]+)",
        "GH_TIMEOUT": r"one gh call ([0-9]+)",
        "SCAN_BOUND": r"as a whole ([0-9]+)",
        "LIST_SIZE": r"list size of ([0-9]+)",
    }.items():
        found = re.search(words, header)
        assert found and int(found.group(1)) == values[name], (name, words)


BOUND_NAMES = (
    "POLL_INTERVAL",
    "WAIT_BOUND",
    "FIND_BOUND",
    "GH_TIMEOUT",
    "SCAN_BOUND",
    "LIST_SIZE",
)


def bound_numbers(script_text: str) -> set[int]:
    """The values of the bound constants of the script, read from its assignments."""
    found = re.findall(rf"^({'|'.join(BOUND_NAMES)})=([0-9]+)$", script_text, re.M)
    assert {name for name, _ in found} == set(BOUND_NAMES), found
    return {int(value) for _, value in found}


def states_a_bound(text: str, numbers: set[int]) -> bool:
    """True when a sentence about the template build names one of the bound numbers."""
    for sentence in re.split(r"(?<=[.!?])\s+|\n+", text):
        if not re.search(
            r"build-template|TEMPLATE_BUILD|template build", sentence, re.I
        ):
            continue
        for n in re.findall(r"(?<![\w.-])[0-9]+(?![\w.-])", sentence):
            if int(n) in numbers:
                return True
    return False


def test_guard_the_numbers_of_the_skill_text_check_are_read_from_the_script() -> None:
    text = SCRIPT.read_text(encoding="utf-8")
    assert bound_numbers(text) == {
        30,
        3600,
        120,
        600,
        20,
    }  # the six values the script holds today
    # change a constant of the script and the checked numbers follow it
    changed = text.replace("\nWAIT_BOUND=3600\n", "\nWAIT_BOUND=4242\n").replace(
        "\nLIST_SIZE=20\n", "\nLIST_SIZE=7\n"
    )
    assert changed != text
    assert bound_numbers(changed) == {30, 4242, 120, 600, 7}


def test_guard_the_skill_text_states_none_of_the_bound_numbers() -> None:
    numbers = bound_numbers(SCRIPT.read_text(encoding="utf-8"))
    # the check itself: it finds a bound in a sentence about the build and ignores other numbers
    assert states_a_bound("The TEMPLATE_BUILD wait is 3600 seconds.", numbers)
    assert states_a_bound("build-template.sh polls every 30 seconds", numbers)
    assert not states_a_bound("The TEMPLATE_BUILD line has 4 words.", numbers)
    assert not states_a_bound("Rows 120 to 130 of the catalogue.", numbers)
    for path in [SKILL_MD, *sorted((SKILL_DIR / "refs").glob("*.md"))]:
        assert not states_a_bound(path.read_text(encoding="utf-8"), numbers), path.name


# ---------------------------------------------------------------------------
# Task 10: the release-test docs name the script and say no row dispatches a live build
# ---------------------------------------------------------------------------

G01 = REPO_ROOT / "docs" / "testing" / "release" / "G01-routing-help.md"
RELEASE_README = REPO_ROOT / "docs" / "testing" / "release" / "README.md"


def test_the_g01_presence_loop_lists_the_script_after_record_sh_and_keeps_its_expected_result() -> (
    None
):
    text = G01.read_text(encoding="utf-8")
    (loop,) = [
        ln for ln in text.splitlines() if ln.startswith("for f in refs/promote.md")
    ]
    files = re.search(r"for f in (.*?); do", loop).group(1).split()
    assert files[-2:] == ["scripts/record.sh", "scripts/build-template.sh"], files
    # every script file of the skill is in the loop
    on_disk = sorted(
        f"scripts/{p.name}" for p in SCRIPTS_DIR.glob("*.sh") if p.name != "common.sh"
    )
    assert [f for f in files if f.startswith("scripts/")] and set(on_disk) <= set(
        files
    ), on_disk
    assert (
        "**Expected result:** `exit=0`, then `1`, then `1`, then `files done` with no `missing` line before it."
        in text
    )


def test_the_release_test_readme_says_the_build_helper_is_tested_with_fake_answers_only() -> (
    None
):
    text = " ".join(RELEASE_README.read_text(encoding="utf-8").split())
    assert (
        "The build helper `scripts/build-template.sh` is tested only with fake GitHub answers, "
        "and no release test row dispatches a live build."
    ) in text


# ---------------------------------------------------------------------------
# Task 11: the user guide, the routing guide and the changelog
# ---------------------------------------------------------------------------

USER_GUIDE = REPO_ROOT / "docs" / "user-guide" / "commands.md"
GUIDE = REPO_ROOT / "src" / "superclaude" / "core" / "HOW-WE-WORK.md"
CHANGELOG = REPO_ROOT / "CHANGELOG.md"
NEW_OPTIONS = ("--coder-repo <owner/repo>", "--coder-workflow <file>")


def release_testing_user_guide_section() -> str:
    text = USER_GUIDE.read_text(encoding="utf-8")
    start = text.index("### `/sc:release-testing`")
    end = text.find("\n### ", start + 1)
    return text[start : end if end != -1 else len(text)]


def test_the_user_guide_shows_the_two_options_in_the_usage_line_and_the_options_table() -> (
    None
):
    section = release_testing_user_guide_section()
    usage = [
        ln for ln in section.splitlines() if ln.startswith("/sc:release-testing [")
    ]
    assert len(usage) == 1 and all(opt in usage[0] for opt in NEW_OPTIONS), usage
    rows = [ln for ln in section.splitlines() if ln.startswith("| `--coder-")]
    assert [r.split("|")[1].strip() for r in rows] == [f"`{o}`" for o in NEW_OPTIONS]
    assert all("no" == r.split("|")[2].strip() for r in rows)


def test_the_user_guide_no_longer_says_the_command_writes_nothing_to_the_coder_repo() -> (
    None
):
    section = " ".join(release_testing_user_guide_section().split())
    assert "or the Coder test template" not in section
    assert "write to the Coder repo; or" not in section
    assert (
        "write to the Coder repo except the one dispatch of the staging template workflow"
        in section
    )
    assert (
        "scripts/build-template.sh run" in section
        and "the schedule of that workflow stays as a backstop" in section
    )


def test_the_routing_guide_names_the_two_options_in_its_row_and_its_prose() -> None:
    text = GUIDE.read_text(encoding="utf-8")
    row = next(
        ln for ln in text.splitlines() if ln.startswith("| Release candidate testing |")
    )
    prose = next(
        ln for ln in text.splitlines() if ln.startswith("| `/sc:release-testing` |")
    )
    for line in (row, prose):
        assert all(opt in line for opt in NEW_OPTIONS), line[:80]


BUILD_ENTRY_HEADING = (
    "### Changed: release testing starts the Coder test template build"
)


def changelog_build_entries(text: str) -> list[str]:
    # Found by its heading across the whole changelog: the entry sits under [Unreleased] until a
    # release cut moves it under its version heading, and the test must pass on both sides of the cut.
    entries = []
    for match in re.finditer(rf"^{re.escape(BUILD_ENTRY_HEADING)}", text, re.M):
        end = re.search(r"\n##+ ", text[match.start() :])
        entries.append(
            text[match.start() : match.start() + end.start()]
            if end
            else text[match.start() :]
        )
    return entries


def test_the_changelog_build_entry_finder_works_before_and_after_a_release_cut() -> (
    None
):
    entry = f"{BUILD_ENTRY_HEADING}\n\n- the text of the entry\n"
    before = f"## [Unreleased]\n\n{entry}\n### Next\n\n- x\n\n## [6.4.1]\n"
    after = f"## [Unreleased]\n\n## [6.5.0] - 2026-12-18\n\n{entry}\n## [6.4.1]\n"
    assert changelog_build_entries(before) == [entry]
    assert changelog_build_entries(after) == [entry]
    assert changelog_build_entries(before + entry) == [entry, entry]


def test_the_changelog_has_one_changed_entry_for_the_build_under_unreleased() -> None:
    entries = changelog_build_entries(CHANGELOG.read_text(encoding="utf-8"))
    assert len(entries) == 1
    entry = entries[0]
    for word in (
        "scripts/build-template.sh",
        "CODER_REPO",
        "CODER_WORKFLOW",
        "CODER_REF",
        "--coder-repo",
        "--coder-workflow",
        "backstop",
    ):
        assert word in entry, word
    assert "—" not in entry and "–" not in entry


# ---------------------------------------------------------------------------
# Review round 1 of the pull request: a gh call is bounded without timeout, and a dispatch
# that failed without an answer of GitHub is not claimed as "nothing started"
# ---------------------------------------------------------------------------


def test_a_gh_call_that_hangs_is_cut_at_its_bound_also_when_timeout_is_not_on_the_path(
    repo: ScratchRepo, tmp_path: Path
) -> None:
    repo.gh.on(LIST_ALL, stdout=[], run=[["sleep", "5"]])
    env = {
        **path_without_timeout(repo, tmp_path),
        "RELEASE_TESTING_BUILD_GH_TIMEOUT": "1",
    }
    started = time.monotonic()
    res = scan(repo, env=env)
    elapsed = time.monotonic() - started
    assert 0.9 <= elapsed < 4.5, elapsed  # cut at its bound, not waited for
    assert res.code == 1 and "why=run_unreadable" in res.stdout, (
        res.stdout,
        res.stderr,
    )
    assert "Terminated" not in res.stderr and "Killed" not in res.stderr, res.stderr
    assert subcommands(repo) == ["run list"]


def test_a_gh_call_that_ends_in_time_keeps_its_exit_status_and_output_without_timeout(
    repo: ScratchRepo, tmp_path: Path
) -> None:
    fake_runs(
        repo, [], dispatch=[]
    )  # the dispatch is refused with an HTTP answer: exit 1, its text
    res = scan(repo, env={**path_without_timeout(repo, tmp_path), **FAST})
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stdout == f"{REFUSED}: HTTP 403: not allowed to run workflows\n", (
        res.stdout
    )


def test_a_dispatch_call_that_times_out_is_reconciled_with_the_run_list_and_the_build_is_followed(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    after = [{"databaseId": NEW_RUN, "status": "queued", "url": f"{URL}/{NEW_RUN}"}]
    repo.gh.on_seq(
        LIST_DISPATCH,
        [
            {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
            for x in ([], [], after)
        ],
    )
    repo.gh.on(
        r"^workflow run", stdout="", run=[["sleep", "5"]]
    )  # GitHub took it, the answer never came
    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success")])
    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
    res = scan(repo, env={**FAST, "RELEASE_TESTING_BUILD_GH_TIMEOUT": "1"})
    assert res.code == 0, (res.stdout, res.stderr)
    assert (
        "not_started" not in res.stdout and f"dispatched run={NEW_RUN} " in res.stdout
    ), res.stdout
    assert res.stdout.splitlines()[-1].startswith(
        f"TEMPLATE_BUILD done run={NEW_RUN} version="
    )
    assert len(dispatch_calls(repo)) == 1  # never dispatched a second time


def test_a_dispatch_that_failed_without_an_answer_of_github_and_shows_no_run_is_uncertain_not_not_started(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    repo.gh.on(
        r"^workflow run",
        stderr="Post https://api.github.com: dial tcp: i/o timeout",
        code=1,
    )
    res = scan(repo, env={**FAST, "RELEASE_TESTING_BUILD_FIND_BOUND": "0.3"})
    assert res.code == 1, (res.stdout, res.stderr)
    assert "not_started" not in res.stdout and "version=" not in res.stdout, res.stdout
    assert res.stdout.startswith("TEMPLATE_BUILD uncertain why=dispatch_unconfirmed"), (
        res.stdout
    )
    assert len(dispatch_calls(repo)) == 1
    assert any(
        c[:2] == ["run", "list"] for c in repo.gh.calls()
    )  # the run list was read to reconcile


def test_a_dispatch_call_that_times_out_with_no_new_run_is_also_uncertain(
    repo: ScratchRepo,
) -> None:
    fake_runs(repo, [], dispatch=[])
    repo.gh.on(r"^workflow run", stdout="", run=[["sleep", "5"]])
    res = scan(
        repo,
        env={
            **FAST,
            "RELEASE_TESTING_BUILD_GH_TIMEOUT": "1",
            "RELEASE_TESTING_BUILD_FIND_BOUND": "0.3",
        },
    )
    assert res.code == 1 and res.stdout.startswith(
        "TEMPLATE_BUILD uncertain why=dispatch_unconfirmed"
    ), res.stdout
    assert "not_started" not in res.stdout
