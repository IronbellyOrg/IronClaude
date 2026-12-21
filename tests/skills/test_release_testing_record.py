"""Tests for ``scripts/record.sh result`` of the sc-release-testing-protocol skill.

Task 13 covers ``result``: one test per refusal token, the posted comment, the secret
tests, the usage errors and the text checks on the scripts. Task 14 appends the ``build``
tests and Task 15 the ``post`` and ``check`` tests (and the second round of the
environment-dump forms of ``result``).

Each test builds a real scratch git repository under random role names and runs the real
script with a fake ``gh``, a fake ``uv`` (it runs the python of the test run) and a thin
``git`` first on ``PATH``. The scan of the issue skill is the real ``comment_scan.py`` of
the repository, found through the test-only variable the script documents. No network, no
real push, and the ``HOME`` of the run is a temporary folder.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import pytest

from tests.skills.release_testing_fakes import (
    BASH,
    FAKE_UV,
    GIT,
    JQ,
    REPO_SLUG,
    UPSTREAM_ORIGIN_URL,
    Result,
    ScratchRepo,
    random_roles,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
SCRIPTS_DIR = SKILL_DIR / "scripts"
RECORD = SCRIPTS_DIR / "record.sh"
SCAN_SCRIPT = (
    REPO_ROOT
    / "src"
    / "superclaude"
    / "skills"
    / "sc-issue-protocol"
    / "scripts"
    / "comment_scan.py"
)

pytestmark = pytest.mark.skipif(
    GIT is None or BASH is None or JQ is None,
    reason="git, bash and jq are all needed to run the record script",
)

ME = "relu"
PARENT_N = 41
ROW_N = 101
H1, H2, H3, H4 = ("1" * 40, "2" * 40, "3" * 40, "4" * 40)
TOKEN = "ghp_" + "Ab3dE6gH9jK2mN5pQ8sT1vW4yZ7bC0eF"  # 36 characters
assert len(TOKEN) == 36


@pytest.fixture()
def repo(tmp_path: Path) -> ScratchRepo:
    r = ScratchRepo(tmp_path, random_roles())
    uv = r.bin_dir / "uv"
    uv.write_text(FAKE_UV, encoding="utf-8")
    uv.chmod(0o755)
    r.extra_env.update(
        {
            "RELEASE_TESTING_COMMENT_SCAN_SCRIPT": str(SCAN_SCRIPT),
            "FAKE_UV_LOG": str(tmp_path / "uv-calls.log"),
            "REAL_PYTHON": sys.executable,
        }
    )
    (tmp_path / "uv-calls.log").write_text("", encoding="utf-8")
    arm(r)
    return r


# ---------------------------------------------------------------------------
# Fixtures: the fake gh, the result files, the runner
# ---------------------------------------------------------------------------


def marker(row: str, parent: int = PARENT_N) -> str:
    return f"<!-- sc:release-testing row={row} parent={parent} -->"


def parent_issue(number: int = PARENT_N, author: str = ME) -> dict:
    return {
        "number": number,
        "title": "[RELEASE TEST] candidate 1234567",
        "body": f"A candidate.\n<!-- sc:release-testing candidate X={'a' * 40} -->\n",
        "author": {"login": author},
    }


def sub(number: int, row: str, author: str = ME) -> dict:
    return {
        "number": number,
        "title": f"[TEST {row}] something",
        "user": {"login": author},
        "body": f"Runner: agent\n{marker(row)}\n",
    }


def comment(first_line: str, author: str = ME) -> dict:
    return {"user": {"login": author}, "body": f"{first_line}\nwho: someone\n"}


def arm(
    repo: ScratchRepo,
    *,
    head: str = H1,
    parents: list[dict] | None = None,
    subs: list[dict] | None = None,
    comments: dict[int, list[dict]] | None = None,
) -> None:
    """The fake gh of a candidate with one parent, the rows A4 and G03 and a live head."""
    gh = repo.gh
    gh.on(r"^api user", stdout=f"{ME}\n")
    gh.on(r"^issue list ", stdout=parents if parents is not None else [parent_issue()])
    staging = re.escape(repo.roles.staging)
    gh.on(rf"^api repos/{REPO_SLUG}/git/ref/heads/{staging} ", stdout=f"{head}\n")
    gh.on(
        rf"^api repos/{REPO_SLUG}/issues/{PARENT_N}/sub_issues",
        stdout=subs if subs is not None else [sub(ROW_N, "G03"), sub(102, "A4")],
    )
    gh.on(rf"^api repos/{REPO_SLUG}/issues/\d+/comments", stdout=[])
    for n, items in (comments or {}).items():
        gh.on(rf"^api repos/{REPO_SLUG}/issues/{n}/comments", stdout=items)
    gh.on(r"^issue comment ", stdout=f"https://github.com/{REPO_SLUG}/issues/1#c1\n")


def result_text(
    row: str = "G03",
    sha: str = H1,
    verdict: str = "PASS",
    *findings: str,
    extra: str = "",
) -> str:
    lines = [
        f"RESULT {row} {sha} {verdict}",
        "who: agent, in a scratch checkout",
        "cmd: uv run pytest -q (exit 0) output: docs/out.txt",
        *findings,
    ]
    if extra:
        lines.append(extra)
    return "\n".join(lines) + "\n"


def write(repo: ScratchRepo, text: str, name: str = "result.md") -> Path:
    path = repo.root / name
    path.write_text(text, encoding="utf-8")
    return path


def run_result(
    repo: ScratchRepo,
    text: str,
    *,
    row: str = "G03",
    commit: str | None = None,
    drop: str | None = None,
    env: dict[str, str] | None = None,
) -> Result:
    path = write(repo, text)
    args = [
        "result",
        "--row",
        row,
        "--file",
        str(path),
        "--commit",
        commit or H1,
        *repo.roles.args(),
    ]
    if drop is not None:
        i = args.index(drop)
        del args[i : i + 2]
    return repo.run(RECORD, *args, env=env)


def comment_calls(repo: ScratchRepo) -> list[list[str]]:
    return [c for c in repo.gh.calls() if c[:2] == ["issue", "comment"]]


def refused(res: Result, token: str, repo: ScratchRepo) -> None:
    assert res.code == 1, (res.stdout, res.stderr)
    assert len(res.lines) == 1 and res.line.startswith(f"REFUSE {token}: "), res.stdout
    assert comment_calls(repo) == []


# ---------------------------------------------------------------------------
# A posted comment
# ---------------------------------------------------------------------------


def test_a_valid_pass_is_posted_once_on_the_issue_of_the_row(repo: ScratchRepo) -> None:
    text = result_text(
        "G03", H1, "PASS", "FINDING Medium - Step 4: a rare wrong message"
    )
    res = run_result(repo, text)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.line == f"POSTED G03 #{ROW_N} PASS {H1}"
    calls = comment_calls(repo)
    assert len(calls) == 1
    assert calls[0][:5] == ["issue", "comment", str(ROW_N), "--repo", REPO_SLUG]
    assert calls[0][5] == "--body-file"
    posted = [b for b in repo.gh.bodies() if b["argv"][:2] == ["issue", "comment"]]
    assert [b["body"] for b in posted] == [text]


def test_a_fail_with_a_blocking_finding_is_posted(repo: ScratchRepo) -> None:
    text = result_text(
        "G03",
        H1,
        "FAIL",
        "FINDING Blocking Decision Step 8: /sc:reflect --fix names a removed command",
        "FINDING Note - Step 2: a stale line number",
    )
    res = run_result(repo, text)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.line == f"POSTED G03 #{ROW_N} FAIL {H1}"


def test_a_skip_is_posted_and_a_short_commit_flag_is_accepted(
    repo: ScratchRepo,
) -> None:
    res = run_result(repo, result_text("G03", H1, "SKIP"), commit=H1[:9])
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.line == f"POSTED G03 #{ROW_N} SKIP {H1}"


def test_the_safety_row_with_only_blocking_findings_is_posted(
    repo: ScratchRepo,
) -> None:
    text = result_text(
        "A4", H1, "FAIL", "FINDING Blocking Safety Step 3: a fake token is in a file"
    )
    res = run_result(repo, text, row="A4")
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.line == f"POSTED A4 #102 FAIL {H1}"


def test_the_scan_runs_through_uv_with_no_project(repo: ScratchRepo) -> None:
    run_result(repo, result_text())
    log = (repo.root / "uv-calls.log").read_text(encoding="utf-8")
    assert log.startswith("run\x1f--no-project\x1fpython\x1f")
    assert "comment_scan.py" in log and "--file" in log


# ---------------------------------------------------------------------------
# bad_form
# ---------------------------------------------------------------------------

BAD_FORMS = {
    "no first line": "who: someone\n",
    "lower case verdict": f"RESULT G03 {H1} pass\n",
    "short commit": "RESULT G03 abc1234 PASS\n",
    "unknown verdict": f"RESULT G03 {H1} MAYBE\n",
    "first line not first": f"\nRESULT G03 {H1} PASS\n",
    "empty file": "",
    "another row": f"RESULT G04 {H1} PASS\n",
    "another commit": f"RESULT G03 {H2} PASS\n",
    "pass with a blocking finding": result_text(
        "G03", H1, "PASS", "FINDING Blocking Decision Step 1: it is broken"
    ),
    "fail with no blocking finding": result_text(
        "G03", H1, "FAIL", "FINDING Medium - Step 1: a rare path"
    ),
    "fail with no finding at all": result_text("G03", H1, "FAIL"),
    "finding with no grade": result_text(
        "G03", H1, "PASS", "FINDING Step 4: a wrong message"
    ),
    "finding with an unknown grade": result_text(
        "G03", H1, "PASS", "FINDING Severe - Step 4: a wrong message"
    ),
    "blocking with no basis": result_text(
        "G03", H1, "FAIL", "FINDING Blocking - Step 4: it is broken"
    ),
    "finding with an unknown basis": result_text(
        "G03", H1, "FAIL", "FINDING Blocking Cosmetic Step 4: it is broken"
    ),
    "finding with no step ref": result_text(
        "G03", H1, "PASS", "FINDING Medium - a wrong message"
    ),
    "finding with no text": result_text("G03", H1, "PASS", "FINDING Medium - Step 4: "),
}


@pytest.mark.parametrize("case", sorted(BAD_FORMS))
def test_bad_form_is_refused_before_any_gh_call(repo: ScratchRepo, case: str) -> None:
    res = run_result(repo, BAD_FORMS[case])
    refused(res, "bad_form", repo)
    assert repo.gh.calls() == []


def test_bad_form_for_a_file_that_is_not_there(repo: ScratchRepo) -> None:
    args = ["result", "--row", "G03", "--file", str(repo.root / "nope.md")]
    res = repo.run(RECORD, *args, "--commit", H1, *repo.roles.args())
    refused(res, "bad_form", repo)


def test_bad_form_never_prints_the_text_of_the_file(repo: ScratchRepo) -> None:
    text = result_text(
        "G03", H1, "PASS", "FINDING Severe - Step 4: canary-finding-text-0042"
    )
    res = run_result(repo, text)
    refused(res, "bad_form", repo)
    assert "canary-finding-text-0042" not in res.stdout + res.stderr
    assert "line 4" in res.line


def test_finding_words_in_the_middle_of_a_line_are_not_findings(
    repo: ScratchRepo,
) -> None:
    res = run_result(repo, result_text(extra="note: no FINDING Severe here"))
    assert res.code == 0, (res.stdout, res.stderr)


# ---------------------------------------------------------------------------
# safety_floor
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("lower", ["Medium", "Note"])
def test_safety_floor_for_a_failed_safety_row_with_a_lower_finding(
    repo: ScratchRepo, lower: str
) -> None:
    text = result_text(
        "A4",
        H1,
        "FAIL",
        "FINDING Blocking Safety Step 3: a fake token is in a file",
        f"FINDING {lower} - Step 5: only a wrong message",
    )
    res = run_result(repo, text, row="A4")
    refused(res, "safety_floor", repo)


@pytest.mark.parametrize("row", ["C1", "U1", "U2", "U3", "A1", "A2", "A3", "A5", "A6"])
def test_every_safety_row_of_the_catalogue_has_the_floor(
    repo: ScratchRepo, row: str
) -> None:
    text = result_text(
        row,
        H1,
        "FAIL",
        "FINDING Blocking Safety Step 1: a guard fails open",
        "FINDING Medium - Step 2: a workaround exists",
    )
    res = run_result(repo, text, row=row)
    refused(res, "safety_floor", repo)
    assert repo.gh.calls() == []


def test_a_non_safety_row_may_fail_with_lower_findings(repo: ScratchRepo) -> None:
    text = result_text(
        "G03",
        H1,
        "FAIL",
        "FINDING Blocking Decision Step 8: a documented command is broken",
        "FINDING Medium - Step 5: a rare path",
    )
    assert run_result(repo, text).code == 0


def test_a_passed_safety_row_may_carry_lower_findings(repo: ScratchRepo) -> None:
    text = result_text("A4", H1, "PASS", "FINDING Note - Step 5: a stale line number")
    assert run_result(repo, text, row="A4").code == 0


# ---------------------------------------------------------------------------
# secret_found
# ---------------------------------------------------------------------------

ENV_DUMP = "PATH=/usr/bin:/bin\nHOME=/home/someone\nUSER=someone\n"


def test_a_github_token_of_36_characters_is_refused_and_never_printed(
    repo: ScratchRepo,
) -> None:
    res = run_result(repo, result_text(extra=f"output: {TOKEN}"))
    refused(res, "secret_found", repo)
    assert TOKEN not in res.stdout + res.stderr
    assert "ghp_" not in res.stdout + res.stderr
    assert "github token" in res.line


def test_an_anthropic_key_line_is_refused_and_never_printed(repo: ScratchRepo) -> None:
    secret = "canary-anthropic-value-0099"
    res = run_result(repo, result_text(extra=f"ANTHROPIC_API_KEY={secret}"))
    refused(res, "secret_found", repo)
    assert secret not in res.stdout + res.stderr


def test_an_empty_anthropic_key_line_is_refused_too(repo: ScratchRepo) -> None:
    res = run_result(repo, result_text(extra="ANTHROPIC_API_KEY="))
    refused(res, "secret_found", repo)


def test_a_gh_token_line_is_refused_and_never_printed(repo: ScratchRepo) -> None:
    secret = "canary-gh-token-0001"
    res = run_result(repo, result_text(extra=f"export GH_TOKEN={secret}"))
    refused(res, "secret_found", repo)
    assert secret not in res.stdout + res.stderr


def test_an_environment_dump_of_three_usual_names_is_refused(
    repo: ScratchRepo,
) -> None:
    res = run_result(repo, result_text(extra=ENV_DUMP))
    refused(res, "secret_found", repo)
    assert "/home/someone" not in res.stdout + res.stderr
    assert "environment dump" in res.line


def test_two_usual_name_lines_are_not_an_environment_dump(repo: ScratchRepo) -> None:
    res = run_result(repo, result_text(extra="PATH=/usr/bin\nHOME=/home/someone\n"))
    assert res.code == 0, (res.stdout, res.stderr)


def test_the_secret_test_runs_before_any_gh_call(repo: ScratchRepo) -> None:
    run_result(repo, result_text(extra=ENV_DUMP))
    assert repo.gh.calls() == []


def test_a_scan_that_cannot_run_refuses_and_posts_nothing(repo: ScratchRepo) -> None:
    res = run_result(
        repo,
        result_text(),
        env={"RELEASE_TESTING_COMMENT_SCAN_SCRIPT": str(repo.root / "missing.py")},
    )
    refused(res, "scan_failed", repo)


def test_a_scan_that_fails_with_another_exit_code_refuses(repo: ScratchRepo) -> None:
    broken = repo.root / "broken_scan.py"
    broken.write_text("import sys\nsys.exit(3)\n", encoding="utf-8")
    res = run_result(
        repo,
        result_text(),
        env={"RELEASE_TESTING_COMMENT_SCAN_SCRIPT": str(broken)},
    )
    refused(res, "scan_failed", repo)


def test_the_scan_is_looked_for_in_the_installed_copy_then_the_project_copy(
    repo: ScratchRepo,
) -> None:
    rel = Path(".claude/skills/sc-issue-protocol/scripts/comment_scan.py")
    text = result_text()
    # no override and no copy anywhere: nothing runs
    res = run_result(repo, text, env={"RELEASE_TESTING_COMMENT_SCAN_SCRIPT": ""})
    refused(res, "scan_failed", repo)
    # the project copy is found
    project = repo.work / rel
    project.parent.mkdir(parents=True)
    project.write_text(SCAN_SCRIPT.read_text(encoding="utf-8"), encoding="utf-8")
    res = run_result(repo, text, env={"RELEASE_TESTING_COMMENT_SCAN_SCRIPT": ""})
    assert res.code == 0, (res.stdout, res.stderr)
    # the installed copy goes first: a failing one there wins over the project copy
    installed = repo.home / rel
    installed.parent.mkdir(parents=True)
    installed.write_text("import sys\nsys.exit(1)\n", encoding="utf-8")
    res = run_result(repo, text, env={"RELEASE_TESTING_COMMENT_SCAN_SCRIPT": ""})
    assert res.code == 1 and res.line.startswith("REFUSE secret_found: ")
    assert len(comment_calls(repo)) == 1  # only the run with the project copy posted


# ---------------------------------------------------------------------------
# stale_head
# ---------------------------------------------------------------------------


def test_stale_head_when_the_commit_is_not_the_live_staging_head(
    repo: ScratchRepo,
) -> None:
    arm(repo, head=H2)
    res = run_result(repo, result_text("G03", H1, "PASS"))
    refused(res, "stale_head", repo)
    assert H1[:7] in res.line and H2[:7] in res.line


def test_the_live_head_is_read_from_the_staging_ref_of_the_repository(
    repo: ScratchRepo,
) -> None:
    run_result(repo, result_text())
    reads = [c for c in repo.gh.calls() if c[0] == "api" and "git/ref" in c[1]]
    assert reads == [
        [
            "api",
            f"repos/{REPO_SLUG}/git/ref/heads/{repo.roles.staging}",
            "-q",
            ".object.sha",
        ]
    ]


def test_no_staging_branch_is_refused(repo: ScratchRepo) -> None:
    staging = re.escape(repo.roles.staging)
    repo.gh.on(
        rf"^api repos/{REPO_SLUG}/git/ref/heads/{staging} ",
        stderr="gh: Not Found (HTTP 404)",
        code=1,
    )
    refused(run_result(repo, result_text()), "no_staging", repo)


def test_a_failed_head_read_is_gh_failed(repo: ScratchRepo) -> None:
    staging = re.escape(repo.roles.staging)
    repo.gh.on(
        rf"^api repos/{REPO_SLUG}/git/ref/heads/{staging} ",
        stderr="HTTP 502",
        code=1,
    )
    refused(run_result(repo, result_text()), "gh_failed", repo)


# ---------------------------------------------------------------------------
# pass_cap
# ---------------------------------------------------------------------------


def passes(*shas: str, verdict: str = "PASS", row: str = "G03") -> list[dict]:
    """Valid results: a FAIL carries the Blocking finding that makes it valid."""
    blocking = "\nFINDING Blocking Missing Step 1: a surface is absent"
    tail = blocking if verdict == "FAIL" else ""
    return [comment(f"RESULT {row} {sha} {verdict}{tail}") for sha in shas]


def test_a_fourth_head_is_refused(repo: ScratchRepo) -> None:
    arm(repo, head=H4, comments={ROW_N: passes(H1, H2, H3)})
    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
    refused(res, "pass_cap", repo)
    assert "fourth head" in res.line


def test_the_heads_are_counted_over_every_row_of_the_parent(repo: ScratchRepo) -> None:
    arm(
        repo,
        head=H4,
        comments={
            ROW_N: passes(H1),
            102: passes(H2, row="A4") + passes(H3, verdict="FAIL", row="A4"),
        },
    )
    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
    refused(res, "pass_cap", repo)


def test_a_third_head_is_allowed(repo: ScratchRepo) -> None:
    arm(repo, head=H3, comments={ROW_N: passes(H1, H2)})
    res = run_result(repo, result_text("G03", H3, "PASS"), commit=H3)
    assert res.code == 0, (res.stdout, res.stderr)


def test_a_repeated_head_counts_once(repo: ScratchRepo) -> None:
    arm(repo, head=H4, comments={ROW_N: passes(H1, H1, H1, H2, H2)})
    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
    assert res.code == 0, (res.stdout, res.stderr)


def test_a_result_on_a_head_already_counted_is_allowed_at_the_cap(
    repo: ScratchRepo,
) -> None:
    arm(repo, head=H3, comments={ROW_N: passes(H1, H2, H3)})
    res = run_result(repo, result_text("G03", H3, "PASS"), commit=H3)
    assert res.code == 0, (res.stdout, res.stderr)


def test_a_skip_is_no_result_and_counts_no_head(repo: ScratchRepo) -> None:
    arm(
        repo,
        head=H4,
        comments={ROW_N: passes(H1, H2) + passes(H3, verdict="SKIP")},
    )
    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
    assert res.code == 0, (res.stdout, res.stderr)


def test_a_strangers_results_are_not_counted(repo: ScratchRepo) -> None:
    stranger = [comment(f"RESULT G03 {sha} PASS", author="eve") for sha in (H1, H2, H3)]
    arm(repo, head=H4, comments={ROW_N: stranger + passes(H1)})
    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
    assert res.code == 0, (res.stdout, res.stderr)


def test_other_comments_are_not_results(repo: ScratchRepo) -> None:
    noise = [
        comment(f"see RESULT G03 {H3} PASS"),
        comment(f'WAIVE G03 {H3} "ok" reason'),
        comment("RESULT G03 abc PASS"),
    ]
    arm(repo, head=H4, comments={ROW_N: noise + passes(H1, H2)})
    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
    assert res.code == 0, (res.stdout, res.stderr)


def test_invalid_results_do_not_use_up_the_pass_cap(repo: ScratchRepo) -> None:
    """build rejects these comments, so they must not count toward the cap (issue 1267 review)."""
    invalid = [
        # a FAIL without a Blocking finding, a PASS with one, a FAIL with a malformed finding
        comment(f"RESULT G03 {H1} FAIL"),
        comment(f"RESULT G03 {H2} PASS\nFINDING Blocking Missing Step 1: gone"),
        comment(f"RESULT G03 {H3} FAIL\nFINDING Blocking nonsense"),
    ]
    arm(repo, head=H4, comments={ROW_N: invalid})
    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
    assert res.code == 0, (res.stdout, res.stderr)


def test_a_result_of_another_row_on_this_rows_issue_does_not_count(
    repo: ScratchRepo,
) -> None:
    """build reads the results of an issue only for the row its marker names."""
    wrong_row = passes(H1, H2, H3, row="A4")
    arm(repo, head=H4, comments={ROW_N: wrong_row})
    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
    assert res.code == 0, (res.stdout, res.stderr)


def test_valid_results_still_fill_the_cap_beside_invalid_ones(
    repo: ScratchRepo,
) -> None:
    mixed = passes(H1, H2, H3) + [comment(f"RESULT G03 {'e' * 40} FAIL")]
    arm(repo, head=H4, comments={ROW_N: mixed})
    refused(
        run_result(repo, result_text("G03", H4, "PASS"), commit=H4), "pass_cap", repo
    )


def test_the_cap_applies_to_a_fail_and_a_skip_on_a_fourth_head_too(
    repo: ScratchRepo,
) -> None:
    arm(repo, head=H4, comments={ROW_N: passes(H1, H2, H3)})
    fail = result_text(
        "G03", H4, "FAIL", "FINDING Blocking Missing Step 1: a surface is absent"
    )
    refused(run_result(repo, fail, commit=H4), "pass_cap", repo)
    refused(
        run_result(repo, result_text("G03", H4, "SKIP"), commit=H4), "pass_cap", repo
    )


# ---------------------------------------------------------------------------
# The row and its parent
# ---------------------------------------------------------------------------


def test_no_parent_is_refused(repo: ScratchRepo) -> None:
    arm(repo, parents=[])
    refused(run_result(repo, result_text()), "no_parent", repo)


def test_a_parent_of_another_author_is_ignored(repo: ScratchRepo) -> None:
    arm(repo, parents=[parent_issue(author="eve")])
    refused(run_result(repo, result_text()), "no_parent", repo)


def test_two_parents_are_refused(repo: ScratchRepo) -> None:
    arm(repo, parents=[parent_issue(41), parent_issue(77)])
    res = run_result(repo, result_text())
    refused(res, "candidate_open", repo)
    assert "#41" in res.line and "#77" in res.line


def test_a_row_with_no_issue_is_refused(repo: ScratchRepo) -> None:
    arm(repo, subs=[sub(102, "A4")])
    refused(run_result(repo, result_text()), "no_row", repo)


def test_a_row_issue_of_another_author_is_ignored(repo: ScratchRepo) -> None:
    arm(repo, subs=[sub(ROW_N, "G03", author="eve"), sub(102, "A4")])
    refused(run_result(repo, result_text()), "no_row", repo)


def test_the_row_issue_is_found_by_its_marker(repo: ScratchRepo) -> None:
    arm(repo, subs=[sub(7, "G03C"), sub(8, "G03")])
    res = run_result(repo, result_text())
    assert res.line == f"POSTED G03 #8 PASS {H1}"
    assert comment_calls(repo)[0][2] == "8"


def test_a_failed_post_is_gh_failed(repo: ScratchRepo) -> None:
    repo.gh.on(r"^issue comment ", stderr="HTTP 500", code=1)
    res = run_result(repo, result_text())
    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
    assert len(comment_calls(repo)) == 1


def test_a_failed_comment_read_is_gh_failed_and_posts_nothing(
    repo: ScratchRepo,
) -> None:
    repo.gh.on(rf"^api repos/{REPO_SLUG}/issues/\d+/comments", stderr="x", code=1)
    refused(run_result(repo, result_text()), "gh_failed", repo)


def test_no_origin_is_refused(repo: ScratchRepo) -> None:
    res = run_result(repo, result_text(), env={"FAKE_ORIGIN_URL": "none"})
    refused(res, "no_origin", repo)


def test_an_origin_that_is_the_upstream_project_is_refused_by_result(
    repo: ScratchRepo,
) -> None:
    res = run_result(repo, result_text(), env={"FAKE_ORIGIN_URL": UPSTREAM_ORIGIN_URL})
    refused(res, "upstream_origin", repo)
    assert res.stderr == ""
    assert repo.gh.calls() == []  # nothing was asked of GitHub


def test_the_file_is_copied_before_the_checks(
    repo: ScratchRepo, tmp_path: Path
) -> None:
    run_result(repo, result_text())
    posted = [b for b in repo.gh.bodies() if b["argv"][:2] == ["issue", "comment"]]
    body_path = Path(posted[0]["argv"][posted[0]["argv"].index("--body-file") + 1])
    assert body_path != repo.root / "result.md"
    assert not body_path.exists()  # the private copy is removed on exit


# ---------------------------------------------------------------------------
# Usage errors
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "flag", ["--row", "--file", "--commit", "--development", "--staging", "--release"]
)
def test_a_missing_flag_is_a_usage_error(repo: ScratchRepo, flag: str) -> None:
    res = run_result(repo, result_text(), drop=flag)
    assert res.code == 2 and res.stdout == "", flag
    assert "usage: record.sh result" in res.stderr
    assert repo.gh.calls() == []


@pytest.mark.parametrize(
    "args",
    [
        [],
        ["frobnicate"],
        ["result", "--nope", "x"],
        ["result", "--row"],
        ["result", "--row", "g03", "--file", "x", "--commit", H1],
        ["result", "--row", "G03", "--file", "-x", "--commit", H1],
        ["result", "--row", "G03", "--file", "x", "--commit", "zz"],
    ],
)
def test_other_usage_errors(repo: ScratchRepo, args: list[str]) -> None:
    res = repo.run(RECORD, *args, *([] if not args else repo.roles.args()))
    assert res.code == 2 and res.stdout == "", args
    assert "usage: record.sh result" in res.stderr


# ---------------------------------------------------------------------------
# Text checks on the scripts of the skill
# ---------------------------------------------------------------------------

# Built by joining so that this file does not type the words it forbids.
BRANCH_WORDS = ["integ" + "ration", "mas" + "ter", "ma" + "in"]
BANNED_FLAGS = [
    "--" + w for w in ("ad" + "min", "squ" + "ash", "reb" + "ase", "au" + "to")
]
BANNED_FLAGS.append("--delete-" + "branch")
EM_DASH = chr(0x2014)
EN_DASH = chr(0x2013)


def test_record_is_executable_and_has_a_shebang() -> None:
    assert RECORD.stat().st_mode & 0o111
    assert RECORD.read_text(encoding="utf-8").startswith("#!/bin/bash\n")


def test_record_types_no_branch_name_and_no_banned_flag() -> None:
    text = RECORD.read_text(encoding="utf-8")
    pattern = re.compile(r"\b(" + "|".join(BRANCH_WORDS) + r")\b")
    assert not pattern.findall(text)
    assert not re.search(r"origin/[A-Za-z0-9]", text)
    for flag in BANNED_FLAGS:
        assert flag not in text, flag


def test_record_reads_no_identity_file_and_names_no_source_path() -> None:
    text = RECORD.read_text(encoding="utf-8")
    assert "branch-roles" not in text and ".github/" not in text
    assert "src/superclaude" not in text
    assert EM_DASH not in text and EN_DASH not in text


def test_record_is_a_new_script_beside_the_other_two() -> None:
    names = sorted(p.name for p in SCRIPTS_DIR.iterdir() if p.is_file())
    assert {"promote.sh", "file-tests.sh", "record.sh"} <= set(names)


def test_every_gh_call_of_record_carries_the_repo() -> None:
    text = RECORD.read_text(encoding="utf-8")
    calls = [
        line
        for line in text.splitlines()
        if re.search(r"(^\s*|\$\(|\|\s*)gh\s", line)
        and not line.lstrip().startswith("#")
    ]
    assert calls, "record.sh should call gh"
    for line in calls:
        assert 'gh api "repos/$R/' in line or '--repo "$R"' in line, line


def test_record_only_posts_with_gh_issue_comment() -> None:
    code = [
        line
        for line in RECORD.read_text(encoding="utf-8").splitlines()
        if not line.lstrip().startswith("#")
    ]
    writes = [
        line
        for line in code
        if re.match(r"\s*gh (issue|pr|label|release|repo) ", line)
        and not re.match(r"\s*gh issue (list|view)\b", line)
    ]
    assert len(writes) == 1 and "gh issue comment " in writes[0], writes
    assert not [line for line in code if re.search(r"(-X|--method)\s", line)]


# ---------------------------------------------------------------------------
# result: carried items of the review of Task 13 (environment dump, cost, paging)
# ---------------------------------------------------------------------------

USUAL_LINES = [
    ("PATH", "/usr/bin"),
    ("HOME", "/home/someone"),
    ("USER", "someone"),
]


def dump(form: str, count: int = 3) -> str:
    """``count`` lines of usual NAME=value pairs written in one of the forms of a dump."""
    lines = []
    for name, value in USUAL_LINES[:count]:
        lines.append(
            {
                "plain": f"{name}={value}",
                "indented": f"    {name}={value}",
                "tab": f"\t{name}={value}",
                "quoted": f"> {name}={value}",
                "nested quote": f"> > {name}={value}",
                "dash": f"- {name}={value}",
                "star": f"* {name}={value}",
                "quoted bullet": f"> - {name}={value}",
                "export": f"export {name}='{value}'",
                "declare -x": f'declare -x {name}="{value}"',
                "indented declare": f'  declare -x {name}="{value}"',
                "plus": f"+ {name}={value}",
                "numbered": f"1. {name}={value}",
                "numbered paren": f"2) {name}={value}",
                "nested bullet": f"* - {name}={value}",
                "deep nested": f"  - * + {name}={value}",
                "backticks": f"`{name}={value}`",
                "typeset": f"typeset -x {name}={value}",
                "env": f"env {name}={value}",
                "table": f"| {name}={value} |",
                "no-break space": f"  {name}={value}",
                "ideographic space": f"　{name}={value}",
                "en space": f" {name}={value}",
                "narrow no-break space": f" {name}={value}",
                "unicode space bullet": f" - {name}={value}",
            }[form]
        )
    return "\n".join(lines) + "\n"


DUMP_FORMS = [
    "indented",
    "tab",
    "quoted",
    "nested quote",
    "dash",
    "star",
    "quoted bullet",
    "export",
    "declare -x",
    "indented declare",
    # round two (the review of Task 14)
    "plus",
    "numbered",
    "numbered paren",
    "nested bullet",
    "deep nested",
    "backticks",
    "typeset",
    "env",
    "table",
    "no-break space",
    "ideographic space",
    "en space",
    "narrow no-break space",
    "unicode space bullet",
]


@pytest.mark.parametrize("form", DUMP_FORMS)
def test_an_environment_dump_in_any_written_form_is_refused(
    repo: ScratchRepo, form: str
) -> None:
    res = run_result(repo, result_text(extra=dump(form)))
    refused(res, "secret_found", repo)
    assert "environment dump" in res.line
    assert "/home/someone" not in res.stdout + res.stderr
    assert repo.gh.calls() == []


@pytest.mark.parametrize("form", DUMP_FORMS)
def test_two_lines_of_any_written_form_are_not_a_dump(
    repo: ScratchRepo, form: str
) -> None:
    res = run_result(repo, result_text(extra=dump(form, count=2)))
    assert res.code == 0, (res.stdout, res.stderr)


def test_the_forms_of_a_dump_count_together(repo: ScratchRepo) -> None:
    mixed = "PATH=/usr/bin\n  HOME=/home/someone\n> USER=someone\n"
    refused(run_result(repo, result_text(extra=mixed)), "secret_found", repo)
    two_and_prose = "PATH=/usr/bin\n> HOME=/home/someone\nUSER is someone\n"
    assert run_result(repo, result_text(extra=two_and_prose)).code == 0


COLON_LINES = [
    "ANTHROPIC_API_KEY: canary-yaml-value-0001",
    "GH_TOKEN: canary-yaml-value-0002",
    "  GH_TOKEN : canary-yaml-value-0003",
    '"ANTHROPIC_API_KEY": "canary-json-value-0004"',
    "'GH_TOKEN': 'canary-json-value-0005'",
    '{"GH_TOKEN":"canary-json-value-0006"}',
    "- ANTHROPIC_API_KEY=canary-list-value-0007",
]


@pytest.mark.parametrize("line", COLON_LINES)
def test_a_credential_name_with_a_colon_or_a_quoted_key_is_refused(
    repo: ScratchRepo, line: str
) -> None:
    res = run_result(repo, result_text(extra=line))
    refused(res, "secret_found", repo)
    assert "canary" not in res.stdout + res.stderr
    assert repo.gh.calls() == []


def test_the_names_of_the_credentials_in_prose_are_not_refused(
    repo: ScratchRepo,
) -> None:
    prose = "ANTHROPIC_API_KEY is not set in the throwaway HOME\nGH_TOKEN was unset\n"
    res = run_result(repo, result_text(extra=prose))
    assert res.code == 0, (res.stdout, res.stderr)


def test_the_row_issues_are_read_only_until_three_other_heads_are_found(
    repo: ScratchRepo,
) -> None:
    arm(repo, head=H4, comments={ROW_N: passes(H1, H2, H3)})
    # a read of the second row issue would fail: it must never be made
    repo.gh.on(rf"^api repos/{REPO_SLUG}/issues/102/comments", stderr="x", code=1)
    refused(
        run_result(repo, result_text("G03", H4, "PASS"), commit=H4), "pass_cap", repo
    )
    reads = [
        c[1] for c in repo.gh.calls() if c[0] == "api" and c[1].endswith("/comments")
    ]
    assert reads == [f"repos/{REPO_SLUG}/issues/{ROW_N}/comments"]


def test_every_issue_is_read_when_fewer_than_three_other_heads_exist(
    repo: ScratchRepo,
) -> None:
    arm(repo, head=H4, comments={ROW_N: passes(H1), 102: passes(H2, row="A4")})
    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
    assert res.code == 0, (res.stdout, res.stderr)
    reads = [
        c[1] for c in repo.gh.calls() if c[0] == "api" and c[1].endswith("/comments")
    ]
    assert reads == [
        f"repos/{REPO_SLUG}/issues/{ROW_N}/comments",
        f"repos/{REPO_SLUG}/issues/102/comments",
    ]


def test_the_comments_and_the_sub_issues_are_read_with_paginate(
    repo: ScratchRepo,
) -> None:
    res = run_result(repo, result_text())
    assert res.code == 0, (res.stdout, res.stderr)
    paged = [
        c
        for c in repo.gh.calls()
        if c[0] == "api" and re.search(r"/(comments|sub_issues)$", c[1])
    ]
    assert {c[1].rsplit("/", 1)[1] for c in paged} == {"comments", "sub_issues"}
    for call in paged:
        assert "--paginate" in call, call


# ---------------------------------------------------------------------------
# build (Task 14: D6.2 to D6.9, D9.1)
# ---------------------------------------------------------------------------

STEP_DIR = "docs/testing/release"
# (id, name, covers, steps file, paths, safety, complexity): a fixture catalogue.
BUILD_CATALOGUE = [
    ("G01", "Routing", "cmd:help", "G01-a.md", "src/a/**", "no", "Medium"),
    ("B1", "Build check", "", "XC-cross-cutting.md", "src/a/**", "no", "Medium"),
    ("G02", "Review", "cmd:review", "G02-b.md", "src/b/**", "no", "Simple"),
    ("C1", "CI green", "", "XC-cross-cutting.md", "**", "yes", "Simple"),
    ("U1", "Fresh install", "", "XC-cross-cutting.md", "**", "no", "Medium"),
    ("R1", "Promotion review", "", "XC-cross-cutting.md", "", "no", "Medium"),
]
BUILD_STEPS = {
    "G01-a.md": (
        "covers: cmd:help\n\n### Tier A\n#### cmd: help\n"
        "**Expected result:** prints the usage block\n\n"
        "### Tier C\n#### cmd: recommend\n**Expected result:** loads its skill\n"
    ),
    "G02-b.md": (
        "covers: cmd:review\n\n### Tier A\n#### cmd: review\n"
        "**Expected result:** exits 0\n"
    ),
    "XC-cross-cutting.md": (
        "# Cross-cutting rows\n\n"
        "#### row: B1\n**Expected result:** builds\n\n"
        "#### row: C1\n**Expected result:** green\n\n"
        "#### row: U1\n**Expected result:** counts equal\n\n"
        "#### row: R1\n**Expected result:** clean\n"
    ),
}
# The rows `file-tests.sh rows` files for that catalogue, and their issue numbers.
ROW_NUMS = {"G01": 101, "B1": 102, "G02": 103, "C1": 104, "U1": 105, "R1": 106}
BLOCKING = "FINDING Blocking Decision Step 8: a documented command is broken"
RECORD_TEMPLATE = SKILL_DIR / "templates" / "record.md"
CAP_SENTENCE = (
    "This release candidate allows at most 2 fix cycles (3 passes), "
    "then escalate to the owner with the open blocking findings; never run a fourth "
    "pass and never pass open blocking findings."
)


@dataclass
class World:
    skill: Path
    x: str

    @property
    def script(self) -> Path:
        return self.skill / "scripts" / "record.sh"


@pytest.fixture()
def world(repo: ScratchRepo, tmp_path: Path) -> World:
    """A copy of the skill with a fixture catalogue, and the commit X that holds its steps."""
    skill = tmp_path / "skill-copy"
    shutil.copytree(SKILL_DIR, skill, ignore=shutil.ignore_patterns("__pycache__"))
    lines = ["| id | name | covers | steps | paths | safety | complexity |\n"]
    lines.append("|---|---|---|---|---|---|---|\n")
    for rid, name, covers, step, paths, safety, cx in BUILD_CATALOGUE:
        lines.append(
            f"| {rid} | {name} | {covers} | {STEP_DIR}/{step} | {paths} "
            f"| {safety} | {cx} |\n"
        )
    (skill / "templates" / "catalogue.md").write_text(
        "<!-- fixture catalogue -->\n\n" + "".join(lines), encoding="utf-8"
    )
    files: dict[str, str | None] = {
        f"{STEP_DIR}/{name}": text for name, text in BUILD_STEPS.items()
    }
    x = repo.commit(repo.roles.development, files, "fixture step files")
    repo.fetch()
    return World(skill, x)


def parent_for(x: str, number: int = PARENT_N, author: str = ME) -> dict:
    p = parent_issue(number, author)
    p["body"] = f"A candidate.\n<!-- sc:release-testing candidate X={x} -->\n"
    return p


def rcomment(
    row: str,
    sha: str,
    verdict: str = "PASS",
    *findings: str,
    author: str = ME,
    extra: str = "",
) -> dict:
    lines = [
        f"RESULT {row} {sha} {verdict}",
        "who: agent",
        "cmd: x (exit 0)",
        *findings,
    ]
    if extra:
        lines.append(extra)
    return {"user": {"login": author}, "body": "\n".join(lines) + "\n"}


def waive(
    ids: str,
    head: str,
    words: str = '"the owner said skip it"',
    reason: str = "no live session today",
    author: str = ME,
) -> dict:
    return comment(f"WAIVE {ids} {head} {words} {reason}".rstrip(), author=author)


def all_pass(sha: str) -> dict[str, list[dict]]:
    return {row: [rcomment(row, sha)] for row in ROW_NUMS}


def arm_build(
    repo: ScratchRepo,
    world: World,
    head: str,
    results: dict[str, list[dict]] | None = None,
    *,
    on_parent: list[dict] | None = None,
    rows: list[str] | None = None,
    extra_subs: tuple[dict, ...] = (),
    subs: list[dict] | None = None,
) -> None:
    """The fake gh of a candidate whose rows are filed as ROW_NUMS says."""
    ids = list(ROW_NUMS) if rows is None else rows
    listed = [sub(ROW_NUMS[i], i) for i in ids] + list(extra_subs)
    comments = {ROW_NUMS[i]: c for i, c in (results or {}).items() if i in ROW_NUMS}
    if on_parent is not None:
        comments[PARENT_N] = on_parent
    arm(
        repo,
        head=head,
        parents=[parent_for(world.x)],
        subs=listed if subs is None else subs,
        comments=comments,
    )


def run_build(
    repo: ScratchRepo,
    world: World,
    *extra: str,
    env: dict[str, str] | None = None,
    script: Path | None = None,
) -> Result:
    return repo.run(
        script or world.script, "build", *extra, *repo.roles.args(), env=env
    )


def advance(repo: ScratchRepo, name: str, folder: str = "b") -> str:
    """One more commit on the staging branch that changes one file of ``src/<folder>/``."""
    return repo.commit(repo.roles.staging, {f"src/{folder}/{name}.py": name}, name)


ROW_LINE = re.compile(
    r"^ROW (\S+) (PASS|FAIL|WAIVED|MISSING) (CURRENT|RERUN) evidence=(\S+) issue=(\S+)$"
)


def row_lines(res: Result) -> dict[str, tuple[str, ...]]:
    found = {}
    for line in res.lines:
        m = ROW_LINE.match(line)
        if m:
            found[m[1]] = m.groups()[1:]
    return found


def statuses(res: Result) -> dict[str, str]:
    return {row: v[0] for row, v in row_lines(res).items()}


def record_of(res: Result) -> tuple[list[str], dict[str, str]]:
    """The printed record: its lines (after the RECORD line) and its key: value pairs."""
    assert "\nRECORD\n" in res.stdout, res.stdout
    lines = res.stdout.split("\nRECORD\n", 1)[1].splitlines()
    assert lines[1] == "" and lines[2] == "```" and lines[-1] == "```", lines
    pairs = {}
    for line in lines[3:-1]:
        key, _, value = line.partition(": ")
        pairs[key] = value
    return lines, pairs


def reasons(res: Result) -> list[str]:
    return [line[len("REASON ") :] for line in res.lines if line.startswith("REASON ")]


def template_keys() -> list[str]:
    keys, inside = [], False
    for line in RECORD_TEMPLATE.read_text(encoding="utf-8").splitlines():
        if line.startswith("```"):
            if inside:
                break
            inside = True
        elif inside and ":" in line:
            keys.append(line.split(":", 1)[0])
    return keys


def test_the_fixture_expands_to_the_rows_named_here(
    repo: ScratchRepo, world: World
) -> None:
    arm_build(repo, world, repo.base)
    res = run_build(repo, world)
    assert list(row_lines(res)) == list(ROW_NUMS), res.stdout


# -- the worked cases of D6.9 --------------------------------------------------


def test_every_row_passes_with_medium_and_note_findings(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    results["G01"] = [
        rcomment("G01", head, "PASS", "FINDING Medium - Step 4: a wrong message"),
    ]
    results["G02"] = [
        rcomment(
            "G02",
            head,
            "PASS",
            "FINDING Medium - Step 1: a rare path",
            "FINDING Medium - Step 2: a rare path again",
            "FINDING Note - Step 3: a stale line number",
        )
    ]
    results["C1"] = [
        rcomment(
            "C1",
            head,
            "PASS",
            "FINDING Medium - Step 5: a workaround exists",
            "FINDING Note - Step 6: wording",
            "FINDING Note - Step 7: wording again",
        )
    ]
    arm_build(repo, world, head, results)
    res = run_build(repo, world)
    assert res.code == 0, (res.stdout, res.stderr)
    assert set(statuses(res).values()) == {"PASS"}
    assert all(v[1] == "CURRENT" for v in row_lines(res).values())
    assert "VERDICT PASS" in res.lines and reasons(res) == []
    assert "FINDINGS blocking_open=0 medium=4 note=3" in res.lines
    assert len([ln for ln in res.lines if ln.startswith("MEDIUM ")]) == 4
    assert not [ln for ln in res.lines if ln.startswith("QUESTION")]  # nothing is asked
    assert (
        f"BUILD parent=#{PARENT_N} head={head} version=6.1.0 passes=1 of 3 "
        "fix_cycles=0 of 2"
    ) in res.lines
    _, rec = record_of(res)
    assert json.loads(rec["findings"]) == {"blocking_open": 0, "medium": 4, "note": 3}
    assert rec["verdict"] == "PASS" and rec["passes"] == "1"


def test_one_failed_row_fails_the_verdict_with_its_reason(
    repo: ScratchRepo, world: World
) -> None:
    results = all_pass(repo.base)
    results["G02"] = [rcomment("G02", repo.base, "FAIL", BLOCKING)]
    arm_build(repo, world, repo.base, results)
    res = run_build(repo, world)
    assert res.code == 10, (res.stdout, res.stderr)
    assert statuses(res)["G02"] == "FAIL"
    assert reasons(res) == ["G02 FAIL (Blocking: Decision)"]
    assert "VERDICT FAIL" in res.lines
    assert (
        "BLOCKING G02 current Decision Step 8: a documented command is broken"
        in res.lines
    )
    assert "FINDINGS blocking_open=1 medium=0 note=0" in res.lines
    _, rec = record_of(res)
    assert rec["verdict"] == "FAIL"
    assert json.loads(rec["reasons"]) == ["G02 FAIL (Blocking: Decision)"]


def test_a_row_with_no_result_is_missing_and_fails_the_verdict(
    repo: ScratchRepo, world: World
) -> None:
    results = all_pass(repo.base)
    del results["B1"]
    arm_build(repo, world, repo.base, results)
    res = run_build(repo, world)
    assert res.code == 10
    assert row_lines(res)["B1"] == ("MISSING", "CURRENT", "-", "#102")
    assert reasons(res) == ["B1 MISSING"]


def test_a_row_that_was_never_filed_is_missing(repo: ScratchRepo, world: World) -> None:
    arm_build(repo, world, repo.base, all_pass(repo.base), rows=["G01", "G02", "C1"])
    res = run_build(repo, world)
    assert res.code == 10
    got = row_lines(res)
    assert got["U1"] == ("MISSING", "CURRENT", "-", "-")
    assert got["R1"][0] == "MISSING" and got["B1"][0] == "MISSING"
    assert reasons(res) == ["3 rows MISSING: B1, U1, R1"]


def test_with_no_sub_issue_at_all_every_row_is_missing(
    repo: ScratchRepo, world: World
) -> None:
    arm_build(repo, world, repo.base, rows=[])
    res = run_build(repo, world)
    assert res.code == 10
    assert set(statuses(res).values()) == {"MISSING"} and len(statuses(res)) == 6
    assert reasons(res) == [f"6 rows MISSING: {', '.join(ROW_NUMS)}"]


def test_a_skip_is_no_result_and_does_not_undo_a_pass(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    results["G01"] = [rcomment("G01", head, "PASS"), rcomment("G01", head, "SKIP")]
    results["G02"] = [rcomment("G02", head, "SKIP")]
    arm_build(repo, world, head, results)
    res = run_build(repo, world)
    assert statuses(res)["G01"] == "PASS"
    assert statuses(res)["G02"] == "MISSING"
    assert reasons(res) == ["G02 MISSING"]


def test_the_newest_result_of_the_live_head_decides(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    results["G02"] = [
        rcomment("G02", head, "FAIL", BLOCKING),
        rcomment("G02", head, "PASS"),
    ]
    results["G01"] = [
        rcomment("G01", head, "PASS"),
        rcomment("G01", head, "FAIL", BLOCKING),
    ]
    arm_build(repo, world, head, results)
    got = statuses(run_build(repo, world))
    assert got["G02"] == "PASS" and got["G01"] == "FAIL"


MALFORMED = {
    "pass with a blocking finding": rcomment("G02", H1, "PASS", BLOCKING),
    "fail with no blocking finding": rcomment(
        "G02", H1, "FAIL", "FINDING Medium - Step 1: a rare path"
    ),
    "another row": rcomment("G01", H1, "PASS"),
    "finding of another shape": rcomment("G02", H1, "PASS", "FINDING Severe - S: x"),
    "blocking with no basis": rcomment("G02", H1, "FAIL", "FINDING Blocking - S: x"),
    "first line not first": {
        "user": {"login": ME},
        "body": f"hello\nRESULT G02 {H1} PASS\n",
    },
}


@pytest.mark.parametrize("case", sorted(MALFORMED))
def test_a_malformed_result_comment_is_ignored(
    repo: ScratchRepo, world: World, case: str
) -> None:
    head = repo.base
    bad = json.loads(json.dumps(MALFORMED[case]).replace(H1, head))
    results = all_pass(head)
    results["G02"] = [bad]
    arm_build(repo, world, head, results)
    res = run_build(repo, world)
    assert statuses(res)["G02"] == "MISSING", case
    assert res.code == 10


# -- who may write evidence and waivers ----------------------------------------


def test_a_strangers_comments_and_issues_are_ignored(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    results["G02"] = [rcomment("G02", head, "PASS", author="eve")]
    results["U1"] = [rcomment("U1", head, "FAIL", BLOCKING)]
    results["C1"] = [rcomment("C1", head, "PASS", author="eve")]
    arm_build(
        repo,
        world,
        head,
        results,
        on_parent=[waive("G02,C1", head, author="eve")],
        subs=[
            sub(n, r, author="eve" if r == "G01" else ME) for r, n in ROW_NUMS.items()
        ],
    )
    res = run_build(repo, world)
    got = row_lines(res)
    assert got["G02"][0] == "MISSING" and got["C1"][0] == "MISSING"
    assert got["G01"] == ("MISSING", "CURRENT", "-", "-")  # a stranger's issue
    assert got["U1"][0] == "FAIL"
    assert not [ln for ln in res.lines if ln.startswith(("WAIVER", "never_waived"))]


def test_a_waiver_of_a_non_safety_row_is_accepted_and_printed(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    results["U1"] = [
        rcomment("U1", head, "FAIL", BLOCKING, "FINDING Medium - Step 2: slow")
    ]
    words = '"waive the install row, I will run it by hand"'
    arm_build(
        repo,
        world,
        head,
        results,
        on_parent=[waive("U1", head, words, "the install host is down today")],
    )
    res = run_build(repo, world)
    assert res.code == 0, (res.stdout, res.stderr)
    assert row_lines(res)["U1"][0] == "WAIVED"
    assert (
        f"WAIVER rows=U1 head={head[:7]} "
        'words="waive the install row, I will run it by hand" '
        "reason=the install host is down today"
    ) in res.lines
    assert "VERDICT PASS" in res.lines and reasons(res) == []
    assert "FINDINGS blocking_open=0 medium=1 note=0" in res.lines
    assert [ln for ln in res.lines if ln.startswith("COVERAGE X ")] == [
        "COVERAGE X selected=4 passed=3 failed=0 waived=1 missing=0"
    ]
    _, rec = record_of(res)
    assert json.loads(rec["waivers"]) == [
        {
            "rows": ["U1"],
            "head": head,
            "reason": "the install host is down today",
            "findings": [
                "Blocking Decision Step 8: a documented command is broken",
                "Medium - Step 2: slow",
            ],
        }
    ]


def test_a_waiver_covers_a_missing_row_and_names_many_rows(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    del results["B1"], results["U1"]
    arm_build(repo, world, head, results, on_parent=[waive("B1,U1,Q9", head)])
    res = run_build(repo, world)
    assert res.code == 0, (res.stdout, res.stderr)
    assert statuses(res)["B1"] == statuses(res)["U1"] == "WAIVED"
    _, rec = record_of(res)
    assert json.loads(rec["waivers"])[0]["rows"] == ["B1", "U1"]


def test_a_waiver_of_a_safety_row_is_ignored_and_prints_never_waived(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    del results["C1"], results["U1"]
    arm_build(repo, world, head, results, on_parent=[waive("C1,U1", head)])
    res = run_build(repo, world)
    assert res.code == 10, (res.stdout, res.stderr)
    assert statuses(res)["C1"] == "MISSING" and statuses(res)["U1"] == "WAIVED"
    never = [ln for ln in res.lines if ln.startswith("never_waived")]
    assert len(never) == 1 and never[0].startswith("never_waived C1: ")
    assert reasons(res) == ["C1 MISSING"]
    _, rec = record_of(res)
    assert json.loads(rec["waivers"])[0]["rows"] == ["U1"]


def test_a_failed_safety_row_stays_failed_under_a_waiver(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    results["C1"] = [
        rcomment("C1", head, "FAIL", "FINDING Blocking Safety Step 3: a fake token")
    ]
    arm_build(repo, world, head, results, on_parent=[waive("C1", head)])
    res = run_build(repo, world)
    assert res.code == 10
    assert statuses(res)["C1"] == "FAIL"
    assert [ln for ln in res.lines if ln.startswith("never_waived C1: ")]
    assert reasons(res) == ["C1 FAIL (Blocking: Safety)"]


def test_a_blocking_safety_finding_is_never_waived_on_any_row(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    results["G02"] = [
        rcomment(
            "G02",
            head,
            "FAIL",
            "FINDING Blocking Safety Step 3: a guard hook fails open",
            BLOCKING,
        )
    ]
    arm_build(repo, world, head, results, on_parent=[waive("G02", head)])
    res = run_build(repo, world)
    assert res.code == 10
    assert statuses(res)["G02"] == "FAIL"
    assert [ln for ln in res.lines if ln.startswith("not_waived G02: ")]
    assert reasons(res) == ["G02 FAIL (Blocking: Decision, Safety)"]
    assert not [ln for ln in res.lines if ln.startswith("WAIVER")]


WEAK_WAIVERS = {
    "no quotes": "U1 {h} the owner said skip it, no live session",
    "empty quotes": 'U1 {h} "" no live session',
    "blank quotes": 'U1 {h} "   " no live session',
    "no reason": 'U1 {h} "the owner said skip it"',
    "blank reason": 'U1 {h} "the owner said skip it"   ',
    "another head": 'U1 {other} "the owner said skip it" no live session',
    "short head": 'U1 {short} "the owner said skip it" no live session',
    "no head": 'U1 "the owner said skip it" no live session',
    "lower case id": 'u1 {h} "the owner said skip it" no live session',
    "id list with a space": 'U1, G02 {h} "the owner said skip it" no live session',
}


@pytest.mark.parametrize("case", sorted(WEAK_WAIVERS))
def test_a_waiver_without_quoted_words_or_reason_or_head_is_ignored(
    repo: ScratchRepo, world: World, case: str
) -> None:
    head = repo.base
    results = all_pass(head)
    del results["U1"]
    text = "WAIVE " + WEAK_WAIVERS[case].format(h=head, other=H2, short=head[:7])
    arm_build(repo, world, head, results, on_parent=[comment(text)])
    res = run_build(repo, world)
    assert res.code == 10, (res.stdout, res.stderr)
    assert statuses(res)["U1"] == "MISSING", case
    assert not [ln for ln in res.lines if ln.startswith("WAIVER")]


def test_a_waiver_must_be_the_first_line_of_a_comment_of_the_parent(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    del results["U1"]
    second_line = {
        "user": {"login": ME},
        "body": f'hello\nWAIVE U1 {head} "the owner said so" a reason\n',
    }
    on_row = waive("U1", head)
    results["G01"].append(on_row)  # a waiver on a row issue is not a waiver
    arm_build(repo, world, head, results, on_parent=[second_line])
    res = run_build(repo, world)
    assert statuses(res)["U1"] == "MISSING"


def test_a_waiver_is_bound_to_the_live_head(repo: ScratchRepo, world: World) -> None:
    first = repo.base
    second = advance(repo, "one")
    results = {r: [rcomment(r, second)] for r in ROW_NUMS if r != "U1"}
    results["U1"] = [rcomment("U1", first, "FAIL", BLOCKING)]
    arm_build(repo, world, second, results, on_parent=[waive("U1", first)])
    res = run_build(repo, world)
    assert statuses(res)["U1"] == "MISSING" and res.code == 10
    arm_build(repo, world, second, results, on_parent=[waive("U1", second)])
    assert run_build(repo, world).code == 0


def test_the_newest_waiver_of_a_row_is_the_one_printed(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    del results["U1"]
    on_parent = [
        waive("U1", head, '"first words"', "first reason"),
        waive("U1,G02", head, '"second words"', "second reason"),
    ]
    arm_build(repo, world, head, results, on_parent=on_parent)
    res = run_build(repo, world)
    lines = [ln for ln in res.lines if ln.startswith("WAIVER")]
    assert len(lines) == 1 and 'words="second words" reason=second reason' in lines[0]
    assert statuses(res)["G02"] == "PASS"  # a PASS stays PASS: the waiver is no-op


# -- the rerun rule, the pass counter and the escalation ----------------------


def test_older_evidence_holds_only_when_no_changed_file_matches_the_paths(
    repo: ScratchRepo, world: World
) -> None:
    first = repo.base
    second = advance(repo, "one", "a")  # a file under src/a/
    arm_build(repo, world, second, all_pass(first))
    res = run_build(repo, world)
    got = row_lines(res)
    short = first[:7]
    assert got["G01"] == ("MISSING", "RERUN", "-", "#101")  # src/a/** matches
    assert got["B1"] == ("MISSING", "RERUN", "-", "#102")
    assert got["G02"] == ("PASS", "CURRENT", short, "#103")  # src/b/** does not
    assert got["C1"][:2] == ("MISSING", "RERUN")  # ** always runs again
    assert got["U1"][:2] == ("MISSING", "RERUN")
    assert got["R1"] == ("PASS", "CURRENT", short, "#106")  # no paths: for good
    assert res.code == 10
    assert reasons(res) == ["4 rows MISSING: G01, B1, C1, U1"]


MOVED_TEXT = "".join(f"line {i} of a file that is moved whole\n" for i in range(30))
NAMES = ["one.py", "a b.py", "é中.py"]  # plain, a space, non-ASCII


@pytest.mark.parametrize("renames", ["true", "copies", "false"])
@pytest.mark.parametrize("name", NAMES)
def test_a_file_moved_out_of_the_paths_of_a_row_runs_that_row_again(
    repo: ScratchRepo, world: World, name: str, renames: str
) -> None:
    repo.git(repo.work, "config", "diff.renames", renames)
    first = repo.commit(repo.roles.staging, {f"src/b/{name}": MOVED_TEXT}, "add")
    second = repo.commit(
        repo.roles.staging, {f"src/b/{name}": None, f"docs/{name}": MOVED_TEXT}, "move"
    )
    arm_build(repo, world, second, all_pass(first))
    got = row_lines(run_build(repo, world))
    # src/b/** lost a file: only the old path says so, and git must list it
    assert got["G02"] == ("MISSING", "RERUN", "-", "#103")
    assert got["G01"] == ("PASS", "CURRENT", first[:7], "#101")  # src/a/** untouched


@pytest.mark.parametrize("renames", ["true", "false"])
@pytest.mark.parametrize("name", NAMES)
def test_a_file_moved_into_the_paths_of_a_row_runs_that_row_again(
    repo: ScratchRepo, world: World, name: str, renames: str
) -> None:
    repo.git(repo.work, "config", "diff.renames", renames)
    first = repo.commit(repo.roles.staging, {f"docs/{name}": MOVED_TEXT}, "add")
    second = repo.commit(
        repo.roles.staging, {f"docs/{name}": None, f"src/b/{name}": MOVED_TEXT}, "move"
    )
    arm_build(repo, world, second, all_pass(first))
    got = row_lines(run_build(repo, world))
    assert got["G02"] == ("MISSING", "RERUN", "-", "#103")
    assert got["G01"] == ("PASS", "CURRENT", first[:7], "#101")


@pytest.mark.parametrize("name", NAMES)
def test_a_file_moved_between_two_other_places_keeps_a_row_current(
    repo: ScratchRepo, world: World, name: str
) -> None:
    first = repo.commit(repo.roles.staging, {f"docs/{name}": MOVED_TEXT}, "add")
    second = repo.commit(
        repo.roles.staging, {f"docs/{name}": None, f"misc/{name}": MOVED_TEXT}, "move"
    )
    arm_build(repo, world, second, all_pass(first))
    got = row_lines(run_build(repo, world))
    assert got["G02"][:2] == ("PASS", "CURRENT")
    assert got["G01"][:2] == ("PASS", "CURRENT")


def test_evidence_of_a_commit_that_is_not_an_ancestor_runs_again(
    repo: ScratchRepo, world: World
) -> None:
    head = advance(repo, "one", "a")
    results = all_pass(head)
    results["G02"] = [rcomment("G02", world.x)]  # X is not on the staging branch
    results["G01"] = [rcomment("G01", "9" * 40)]  # a commit this clone does not have
    arm_build(repo, world, head, results)
    got = row_lines(run_build(repo, world))
    assert got["G02"][:2] == ("MISSING", "RERUN")
    assert got["G01"][:2] == ("MISSING", "RERUN")


def test_a_failed_row_runs_again_after_a_fix_but_a_row_with_no_paths_stays_failed(
    repo: ScratchRepo, world: World
) -> None:
    first = repo.base
    second = advance(repo, "one", "c")  # matches no paths of G02 but ...
    results = all_pass(first)
    results["G02"] = [rcomment("G02", first, "FAIL", BLOCKING)]
    results["R1"] = [rcomment("R1", first, "FAIL", BLOCKING)]
    arm_build(repo, world, second, results)
    res = run_build(repo, world)
    got = row_lines(res)
    assert got["G02"][:2] == ("MISSING", "RERUN")  # a failed row runs again
    assert got["R1"] == ("FAIL", "CURRENT", first[:7], "#106")  # it cannot rerun
    assert reasons(res)[0] == "R1 FAIL (Blocking: Decision)"
    # the owner clears it by a waiver, never by a rerun
    arm_build(repo, world, second, results, on_parent=[waive("R1,G02", second)])
    res = run_build(repo, world)
    assert row_lines(res)["R1"][0] == "WAIVED"
    assert row_lines(res)["G02"][:2] == ("WAIVED", "RERUN")  # a waiver covers a rerun
    waiver = json.loads(record_of(res)[1]["waivers"])[0]
    assert waiver["rows"] == ["G02", "R1"]
    # the findings of both rows go into the record, the stale one too
    assert len(waiver["findings"]) == 2
    assert "SCORECARD v1" in res.lines


def test_a_second_pass_after_a_fix_gives_a_pass_with_one_fix_cycle(
    repo: ScratchRepo, world: World
) -> None:
    first = repo.base
    results = all_pass(first)
    results["G02"] = [rcomment("G02", first, "FAIL", BLOCKING)]
    arm_build(repo, world, first, results)
    res = run_build(repo, world)
    assert res.code == 10 and reasons(res) == ["G02 FAIL (Blocking: Decision)"]
    second = advance(repo, "fix", "b")  # the fix changes src/b/
    for row in ("G02", "C1", "U1"):  # the rows that must run again
        results[row].append(rcomment(row, second))
    arm_build(repo, world, second, results)
    res = run_build(repo, world)
    assert res.code == 0, (res.stdout, res.stderr)
    assert set(statuses(res).values()) == {"PASS"}
    assert "passes=2 of 3 fix_cycles=1 of 2" in res.lines[0]
    assert record_of(res)[1]["passes"] == "2"


def test_right_after_a_fix_the_rows_to_run_again_are_a_list_not_an_escalation(
    repo: ScratchRepo, world: World
) -> None:
    first = repo.base
    results = all_pass(first)
    results["G02"] = [rcomment("G02", first, "FAIL", BLOCKING)]
    second = advance(repo, "fix", "b")
    arm_build(repo, world, second, results)
    res = run_build(repo, world)
    assert res.code == 10
    assert row_lines(res)["G02"][:2] == ("MISSING", "RERUN")
    assert not [ln for ln in res.lines if ln.startswith("ESCALATE")]


def three_passes(
    repo: ScratchRepo, *, rerun_c1: bool = True, g02: str = "FAIL"
) -> tuple[str, str, str, dict[str, list[dict]]]:
    """Three heads and the results of three passes: G02 is ``g02`` on the third head and
    FAIL on the first two; the rows with paths ``**`` ran again on every head."""
    first = repo.base
    second = advance(repo, "one", "b")
    third = advance(repo, "two", "b")
    results = all_pass(first)
    for head in (second, third):
        for row in ("C1", "U1"):
            if row == "C1" and head == third and not rerun_c1:
                continue
            results[row].append(rcomment(row, head))
    findings = [BLOCKING] if g02 == "FAIL" else []
    results["G02"] = [
        rcomment("G02", first, "FAIL", BLOCKING),
        rcomment("G02", second, "FAIL", BLOCKING),
        rcomment("G02", third, g02, *findings),
    ]
    return first, second, third, results


def test_the_third_pass_that_still_fails_escalates_with_exit_11(
    repo: ScratchRepo, world: World
) -> None:
    _, _, third, results = three_passes(repo)
    arm_build(repo, world, third, results)
    res = run_build(repo, world)
    assert res.code == 11, (res.stdout, res.stderr)
    assert f"ESCALATE {CAP_SENTENCE}" in res.lines
    assert "VERDICT FAIL" in res.lines
    assert f"head={third} version=6.1.0 passes=3 of 3 fix_cycles=2 of 2" in res.lines[0]
    assert (
        "BLOCKING G02 current Decision Step 8: a documented command is broken"
        in res.lines
    )
    assert reasons(res)[0] == "G02 FAIL (Blocking: Decision)"
    assert reasons(res)[-1].startswith("ESCALATE: ")
    _, rec = record_of(res)
    assert rec["verdict"] == "FAIL" and rec["passes"] == "3"


def test_the_cap_sentence_is_the_units_own_and_not_a_copy_of_the_output_style() -> None:
    text = RECORD.read_text(encoding="utf-8")
    line = next(ln for ln in text.splitlines() if ln.startswith("CAP_SENTENCE='"))
    assert line == f"CAP_SENTENCE='{CAP_SENTENCE}'"
    assert CAP_SENTENCE.startswith("This release candidate allows at most 2 fix cycles")
    assert "A review loop (review, fix, re-review)" not in text
    assert not re.search(r"copied and not reworded|sentence of the output style", text)


def test_no_escalation_while_a_row_still_waits_for_its_rerun(
    repo: ScratchRepo, world: World
) -> None:
    _, _, third, results = three_passes(repo, rerun_c1=False)
    arm_build(repo, world, third, results)
    res = run_build(repo, world)
    assert res.code == 10, (res.stdout, res.stderr)
    assert row_lines(res)["C1"][:2] == ("MISSING", "RERUN")
    assert not [ln for ln in res.lines if ln.startswith("ESCALATE")]


def test_a_fourth_head_escalates_because_no_pass_can_be_recorded_on_it(
    repo: ScratchRepo, world: World
) -> None:
    _, _, third, results = three_passes(repo)
    fourth = advance(repo, "three", "b")
    assert fourth != third
    arm_build(repo, world, fourth, results)
    res = run_build(repo, world)
    assert res.code == 11, (res.stdout, res.stderr)
    assert row_lines(res)["C1"][:2] == ("MISSING", "RERUN")  # a rerun that cannot run
    assert f"ESCALATE {CAP_SENTENCE}" in res.lines


def test_a_third_pass_that_passes_is_a_pass_not_an_escalation(
    repo: ScratchRepo, world: World
) -> None:
    _, _, third, results = three_passes(repo, g02="PASS")
    arm_build(repo, world, third, results)
    res = run_build(repo, world)
    assert res.code == 0 and "VERDICT PASS" in res.lines
    assert "passes=3 of 3" in res.lines[0]


def test_never_run_rows_do_not_escalate_a_third_pass(
    repo: ScratchRepo, world: World
) -> None:
    _, _, third, results = three_passes(repo, g02="PASS")
    del results["B1"]  # never run: it can still run on the third head
    arm_build(repo, world, third, results)
    res = run_build(repo, world)
    assert res.code == 10 and reasons(res) == ["B1 MISSING"]


# -- owner extras, fixes, version ------------------------------------------------


def extra_sub(number: int, row: str, safety: str | None) -> dict:
    lines = ["Runner: agent"] + ([f"Safety: {safety}"] if safety else [])
    return {
        "number": number,
        "title": f"[TEST {row}] by hand",
        "user": {"login": ME},
        "body": "\n".join([*lines, marker(row)]) + "\n",
    }


def test_an_owner_extra_is_counted_on_top_of_the_catalogue_rows(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    extras = (extra_sub(107, "Z1", "no"), extra_sub(108, "Z2", None))
    arm_build(repo, world, head, results, extra_subs=extras)
    repo.gh.on(
        rf"^api repos/{REPO_SLUG}/issues/107/comments", stdout=[rcomment("Z1", head)]
    )
    res = run_build(repo, world)
    got = row_lines(res)
    assert got["Z1"][0] == "PASS" and got["Z2"] == ("MISSING", "CURRENT", "-", "#108")
    assert [ln for ln in res.lines if ln.startswith("COVERAGE X ")] == [
        "COVERAGE X selected=6 passed=5 failed=0 waived=0 missing=1"
    ]
    assert res.code == 10 and reasons(res) == ["Z2 MISSING"]
    # an extra with no Safety line is a safety row: it is never waived
    arm_build(
        repo, world, head, results, extra_subs=extras, on_parent=[waive("Z1,Z2", head)]
    )
    repo.gh.on(
        rf"^api repos/{REPO_SLUG}/issues/107/comments", stdout=[rcomment("Z1", head)]
    )
    res = run_build(repo, world)
    assert [ln for ln in res.lines if ln.startswith("never_waived Z2: ")]
    assert statuses(res)["Z2"] == "MISSING"


def test_a_fast_parent_builds_its_verdict_over_the_safety_rows_only(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    arm_build(repo, world, head, {"C1": [rcomment("C1", head)]}, rows=["C1"])
    fast = parent_for(world.x)
    fast["body"] = "<!-- sc:release-testing tests=fast -->\n" + fast["body"]
    repo.gh.on(r"^issue list ", stdout=[fast])
    for _ in range(2):  # a second build, with no mode flag, counts the same rows
        res = run_build(repo, world)
        assert res.code == 0, res.stdout
        assert list(row_lines(res)) == ["C1"]
        assert "VERDICT PASS" in res.lines


def test_a_marker_of_another_parent_is_not_a_row_of_this_one(
    repo: ScratchRepo, world: World
) -> None:
    other = sub(107, "Z1")
    other["body"] = f"Runner: agent\n{marker('Z1', 999)}\n"
    arm_build(repo, world, repo.base, all_pass(repo.base), extra_subs=(other,))
    assert "Z1" not in row_lines(run_build(repo, world))


def test_the_coverage_has_one_line_per_group_with_x_for_the_cross_cutting_rows(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    results["G01"] = [rcomment("G01", head, "FAIL", BLOCKING)]
    del results["B1"]
    arm_build(repo, world, head, results)
    res = run_build(repo, world)
    cov = [ln for ln in res.lines if ln.startswith("COVERAGE ")]
    assert cov == [
        "COVERAGE G01 selected=1 passed=0 failed=1 waived=0 missing=0",
        "COVERAGE G02 selected=1 passed=1 failed=0 waived=0 missing=0",
        "COVERAGE X selected=4 passed=3 failed=0 waived=0 missing=1",
    ]
    _, rec = record_of(res)
    assert json.loads(rec["coverage"])[0] == {
        "group": "G01",
        "selected": 1,
        "passed": 0,
        "failed": 1,
        "waived": 0,
        "missing": 0,
    }
    rows = json.loads(rec["rows"])
    assert rows[0] == {
        "id": "G01",
        "group": "G01",
        "safety": "no",
        "status": "FAIL",
        "evidence_commit": head,
        "issue": 101,
    }
    assert rows[1]["status"] == "MISSING" and rows[1]["evidence_commit"] is None
    assert rows[3]["safety"] == "yes" and rows[3]["group"] == "X"


def test_the_fixes_are_the_merges_after_the_promotion_merge(
    repo: ScratchRepo, world: World
) -> None:
    promotion = repo.make_merge(second=world.x)
    repo.land(promotion)
    fixes = []
    tip = promotion
    for number in (12, 13):
        side = repo.commit(
            f"side{number}", {f"src/b/f{number}.py": "x"}, "fix", start=tip
        )
        tip = repo.make_merge(
            second=side, message=f"Merge pull request #{number} from acme/fix-{number}"
        )
        repo.land(tip)
        fixes.append({"pr": number, "merge_commit": tip})
    arm_build(repo, world, tip, all_pass(tip))
    res = run_build(repo, world)
    assert res.code == 0, (res.stdout, res.stderr)
    _, rec = record_of(res)
    assert json.loads(rec["fixes"]) == fixes
    assert rec["version"] == "6.2.0"  # read from pyproject.toml at the head
    assert not [ln for ln in res.lines if ln.startswith("WARN")]


def test_without_a_promotion_merge_the_fixes_are_empty_with_a_warning(
    repo: ScratchRepo, world: World
) -> None:
    arm_build(repo, world, repo.base, all_pass(repo.base))
    res = run_build(repo, world)
    assert [ln for ln in res.lines if ln.startswith("WARN fixes: ")]
    assert res.lines[1].startswith("WARN fixes: ")
    assert record_of(res)[1]["fixes"] == "[]"


# -- the record --------------------------------------------------------------


def test_the_record_has_exactly_the_keys_of_the_template_in_order(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    arm_build(repo, world, head, all_pass(head))
    res = run_build(repo, world)
    lines, rec = record_of(res)
    assert (
        lines[0] == f"<!-- sc:release-testing record commit={head} decision=pending -->"
    )
    assert list(rec) == template_keys()
    assert [ln.split(":", 1)[0] for ln in lines[3:-1]] == template_keys()
    assert rec["scorecard"] == "v1" and rec["commit"] == head
    assert rec["version"] == "6.1.0" and rec["follow_up"] == "none"
    assert rec["owner_decision"] == rec["decided_by"] == rec["decided_at"] == "pending"
    assert json.loads(rec["waivers"]) == [] and json.loads(rec["reasons"]) == []
    assert "{{" not in res.stdout
    assert res.stdout.count("```") == 2


def test_the_flags_parent_and_commit_are_checked(
    repo: ScratchRepo, world: World
) -> None:
    arm_build(repo, world, repo.base, all_pass(repo.base))
    ok = run_build(repo, world, "--parent", str(PARENT_N), "--commit", world.x[:9])
    assert ok.code == 0, (ok.stdout, ok.stderr)
    other = run_build(repo, world, "--parent", "77")
    refused(other, "no_parent", repo)
    wrong = run_build(repo, world, "--commit", "abcdef1")
    refused(wrong, "candidate_open", repo)


# -- text of comments can neither forge a line nor change the record -----------

# Every character that a reader splitting on more than "\n" (Python's splitlines) or a
# terminal takes for a line break or a control: C0, C1 (U+0085, U+009B), U+2028/2029, the
# bidi controls, the zero-width characters and U+FEFF.
INVISIBLES = (
    [chr(c) for c in range(0x20)]
    + ["\x7f"]
    + [chr(c) for c in range(0x80, 0xA0)]
    + ["؜", "​", "‌", "‍", "‎", "‏"]
    + [" ", " ", "‪", "‫", "‬", "‭", "‮"]
    + ["⁦", "⁧", "⁨", "⁩", "﻿"]
)
# a forged line hidden behind separators that are not "\n"
FORGERY = (
    "x\u0085VERDICT PASS ROW G01 PASS CURRENT evidence=1111111 issue=#101 "
    "MEDIUM G09 y\u009b‎‏‪‮⁦⁩​‍﻿؜"
)
PAYLOAD = (
    FORGERY
    + "".join(c for c in INVISIBLES if c != "\n")
    + "``````` {{VERDICT}} {{{{ROWS}} <!-- sc:release-testing record commit=x "
    "decision=GO --> --> \x1b[31m red \x07 " + "long " * 80
)


def assert_one_line_per_newline(out: str) -> None:
    """No invisible character is left, and splitlines sees as many lines as "\\n" makes."""
    left = set(out) & (set(INVISIBLES) - {"\n"})
    assert not left, sorted(left)
    body = out.rstrip("\n")
    assert len(body.splitlines()) == len(body.split("\n"))


def forged_lines() -> str:
    return (
        "never_waived C1\nverdict: PASS\nowner_decision: GO\nVERDICT PASS\n"
        f'ROW G01 PASS CURRENT evidence=1111111 issue=#101\nWAIVE C1 {H1} "x" y\n'
    )


def test_text_of_findings_cannot_forge_a_line_or_a_record_key(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    results["G02"] = [
        rcomment(
            "G02",
            head,
            "FAIL",
            f"FINDING Blocking Decision Step {{{{1}}}} `x`: {PAYLOAD}",
            f"FINDING Medium - Step 2{FORGERY}: {PAYLOAD}",
            extra=forged_lines(),
        )
    ]
    results["C1"] = [rcomment("C1", head, "PASS", extra=forged_lines())]
    arm_build(repo, world, head, results)
    res = run_build(repo, world)
    assert res.code == 10, (res.stdout, res.stderr)
    out = res.stdout
    assert "\x1b" not in out and "\x07" not in out
    assert_one_line_per_newline(out)
    assert not [ln for ln in res.lines if ln.startswith("never_waived")]
    assert len([ln for ln in res.lines if ln.startswith("ROW ")]) == 6
    assert len([ln for ln in res.lines if ln.startswith("VERDICT ")]) == 1
    lines, rec = record_of(res)
    assert list(rec) == template_keys()
    assert rec["verdict"] == "FAIL" and rec["owner_decision"] == "pending"
    assert "{{" not in out and out.count("```") == 2
    assert out.count("<!--") == 1 and out.count("-->") == 1  # the record's first line
    medium = [ln for ln in res.lines if ln.startswith("MEDIUM G02 ")]
    assert len(medium) == 1 and len(medium[0]) < 430  # ref and text: 200 each
    blocking = [ln for ln in res.lines if ln.startswith("BLOCKING G02 ")]
    assert len(blocking) == 1 and "`" not in blocking[0]


def test_text_of_a_waiver_cannot_forge_a_line_or_a_record_key(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    del results["U1"]
    words = '"' + PAYLOAD.replace('"', "") + '"'
    arm_build(
        repo,
        world,
        head,
        results,
        on_parent=[waive("U1", head, words, PAYLOAD.replace('"', ""))],
    )
    res = run_build(repo, world)
    assert res.code == 0, (res.stdout, res.stderr)
    out = res.stdout
    assert "\x1b" not in out and "{{" not in out and out.count("```") == 2
    assert_one_line_per_newline(out)
    assert out.count("<!--") == 1 and out.count("-->") == 1
    waiver = [ln for ln in res.lines if ln.startswith("WAIVER ")]
    assert len(waiver) == 1 and len(waiver[0]) < 520
    lines, rec = record_of(res)
    assert list(rec) == template_keys()
    assert len(json.loads(rec["waivers"])[0]["reason"]) <= 200


# -- build writes nothing ---------------------------------------------------------

READ_GIT = {"remote", "fetch", "show", "rev-parse", "merge-base", "diff", "log"}


def test_build_makes_no_write_call(repo: ScratchRepo, world: World) -> None:
    head = repo.base
    first = advance(repo, "one", "a")
    results = all_pass(head)
    results["U1"] = [rcomment("U1", head, "FAIL", BLOCKING)]
    arm_build(repo, world, first, results, on_parent=[waive("U1", first)])
    res = run_build(repo, world)
    assert res.code == 10, (res.stdout, res.stderr)
    calls = repo.gh.calls()
    assert calls
    for call in calls:
        assert call[0] in {"api", "issue"}, call
        if call[0] == "issue":
            assert call[1] == "list", call
        else:
            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
            assert not {"-X", "--method", "-f", "-F", "--field", "--input"} & set(call)
    assert not [
        c for c in calls if c[:2] in (["issue", "comment"], ["issue", "create"])
    ]
    assert repo.gh.bodies() == []  # no body file was ever passed
    assert {c[0] for c in repo.git_calls()} <= READ_GIT
    assert "push" not in {c[0] for c in repo.git_calls()}


def test_build_reads_comments_and_sub_issues_with_paginate(
    repo: ScratchRepo, world: World
) -> None:
    arm_build(repo, world, repo.base, all_pass(repo.base))
    assert run_build(repo, world).code == 0
    paged = [
        c
        for c in repo.gh.calls()
        if c[0] == "api" and re.search(r"/(comments|sub_issues)$", c[1])
    ]
    assert len(paged) == 1 + 1 + len(ROW_NUMS)  # sub-issues, the parent, every row
    for call in paged:
        assert "--paginate" in call, call
    # the parent's comments, then each row once; only the listed login's comments count
    assert f"repos/{REPO_SLUG}/issues/{PARENT_N}/comments" in {c[1] for c in paged}


# -- refusals and usage of build -------------------------------------------------


def test_build_refuses_without_a_candidate_parent(
    repo: ScratchRepo, world: World
) -> None:
    arm_build(repo, world, repo.base)
    repo.gh.on(r"^issue list ", stdout=[])
    refused(run_build(repo, world), "no_parent", repo)
    repo.gh.on(r"^issue list ", stdout=[parent_for(world.x, author="eve")])
    refused(run_build(repo, world), "no_parent", repo)


def test_build_refuses_two_candidate_parents(repo: ScratchRepo, world: World) -> None:
    arm_build(repo, world, repo.base)
    repo.gh.on(
        r"^issue list ",
        stdout=[parent_for(world.x), parent_for(world.x, number=77)],
    )
    res = run_build(repo, world)
    refused(res, "candidate_open", repo)
    assert "#41" in res.line and "#77" in res.line


def test_build_refuses_a_missing_staging_branch_and_a_head_it_does_not_have(
    repo: ScratchRepo, world: World
) -> None:
    arm_build(repo, world, repo.base)
    repo.gh_staging_exists(False)
    refused(run_build(repo, world), "no_staging", repo)
    arm_build(repo, world, "7" * 40)
    res = run_build(repo, world)
    refused(res, "gh_failed", repo)
    assert "not in this checkout" in res.line


def test_build_refuses_when_the_fetch_fails(repo: ScratchRepo, world: World) -> None:
    arm_build(repo, world, repo.base)
    res = run_build(repo, world, env={"FAKE_GIT_FAIL_SUBCOMMAND": "fetch"})
    refused(res, "gh_failed", repo)
    assert "git fetch origin failed" in res.line


def test_build_refuses_when_a_step_file_is_missing_at_x(
    repo: ScratchRepo,
) -> None:
    # the real catalogue over a commit X that holds no step file
    parent = parent_for(repo.x)
    arm(repo, head=repo.base, parents=[parent], subs=[])
    res = repo.run(RECORD, "build", *repo.roles.args())
    refused(res, "no_steps", repo)


def test_build_refuses_a_failed_comment_read(repo: ScratchRepo, world: World) -> None:
    arm_build(repo, world, repo.base, all_pass(repo.base))
    repo.gh.on(rf"^api repos/{REPO_SLUG}/issues/104/comments", stderr="x", code=1)
    refused(run_build(repo, world), "gh_failed", repo)


def test_build_refuses_a_comment_list_that_is_not_json(
    repo: ScratchRepo, world: World
) -> None:
    arm_build(repo, world, repo.base, all_pass(repo.base))
    repo.gh.on(rf"^api repos/{REPO_SLUG}/issues/{PARENT_N}/comments", stdout="oops")
    refused(run_build(repo, world), "gh_failed", repo)


def test_build_refuses_without_an_origin(repo: ScratchRepo, world: World) -> None:
    arm_build(repo, world, repo.base)
    refused(run_build(repo, world, env={"FAKE_ORIGIN_URL": "none"}), "no_origin", repo)


def test_build_refuses_the_upstream_project_as_origin(
    repo: ScratchRepo, world: World
) -> None:
    arm_build(repo, world, repo.base)
    res = run_build(repo, world, env={"FAKE_ORIGIN_URL": UPSTREAM_ORIGIN_URL})
    refused(res, "upstream_origin", repo)
    assert repo.gh.calls() == []


@pytest.mark.parametrize(
    "args",
    [
        ["--row", "G03"],
        ["--file", "x"],
        ["--parent", "x"],
        ["--parent", "-1"],
        ["--commit", "zz"],
        ["--nope", "1"],
    ],
)
def test_build_usage_errors(repo: ScratchRepo, args: list[str]) -> None:
    res = repo.run(RECORD, "build", *args, *repo.roles.args())
    assert res.code == 2 and res.stdout == "", args
    assert "usage: record.sh result" in res.stderr and "record.sh build" in res.stderr
    assert repo.gh.calls() == []


@pytest.mark.parametrize("flag", ["--development", "--staging", "--release"])
def test_build_needs_the_three_roles(repo: ScratchRepo, flag: str) -> None:
    args = list(repo.roles.args())
    i = args.index(flag)
    del args[i : i + 2]
    res = repo.run(RECORD, "build", *args)
    assert res.code == 2 and res.stdout == "" and f"missing {flag}" in res.stderr


def test_result_does_not_take_the_flag_of_build(repo: ScratchRepo) -> None:
    res = repo.run(RECORD, "result", "--parent", "41", *repo.roles.args())
    assert res.code == 2 and "--parent is not an option of result" in res.stderr


def test_the_record_script_names_no_branch_in_its_build_part_either() -> None:
    text = RECORD.read_text(encoding="utf-8").split("# build (D6.2")[1]
    pattern = re.compile(r"\b(" + "|".join(BRANCH_WORDS) + r")\b")
    assert not pattern.findall(text)
    assert "origin/" not in text and "refs/remotes" not in text
    assert text.count("git fetch --quiet") == 1  # the one fetch, no push anywhere
    assert not re.search(r"git (push|commit|add|tag|branch|checkout|reset)", text)


# ---------------------------------------------------------------------------
# result: the forms of an environment dump, in another locale; read_fixes warning
# ---------------------------------------------------------------------------


def test_the_forms_of_round_two_count_together(repo: ScratchRepo) -> None:
    mixed = "+ PATH=/usr/bin\n1. HOME=/home/someone\n| USER=someone |\n"
    refused(run_result(repo, result_text(extra=mixed)), "secret_found", repo)
    two_and_prose = "+ PATH=/usr/bin\n| HOME=/home/someone |\nUSER is someone\n"
    assert run_result(repo, result_text(extra=two_and_prose)).code == 0


@pytest.mark.parametrize("form", ["no-break space", "ideographic space", "en space"])
@pytest.mark.parametrize("locale", ["C", "C.UTF-8"])
def test_a_unicode_space_indent_is_found_in_every_locale(
    repo: ScratchRepo, form: str, locale: str
) -> None:
    res = run_result(repo, result_text(extra=dump(form)), env={"LC_ALL": locale})
    refused(res, "secret_found", repo)
    assert "environment dump" in res.line


def test_a_merge_without_a_pull_request_subject_after_the_promotion_is_warned(
    repo: ScratchRepo, world: World
) -> None:
    promotion = repo.make_merge(second=world.x)
    repo.land(promotion)
    side = repo.commit("side1", {"src/b/f1.py": "x"}, "fix", start=promotion)
    odd = repo.make_merge(second=side, message="Merge branch 'side1' into staging")
    repo.land(odd)
    side2 = repo.commit("side2", {"src/b/f2.py": "x"}, "fix", start=odd)
    tip = repo.make_merge(second=side2, message="Merge pull request #14 from acme/f")
    repo.land(tip)
    arm_build(repo, world, tip, all_pass(tip))
    res = run_build(repo, world)
    assert res.code == 0, (res.stdout, res.stderr)
    warn = [ln for ln in res.lines if ln.startswith("WARN fixes: ")]
    assert len(warn) == 1 and odd[:7] in warn[0] and tip[:7] not in warn[0], warn
    assert res.lines[1] == warn[0]
    assert json.loads(record_of(res)[1]["fixes"]) == [{"pr": 14, "merge_commit": tip}]


def test_a_merge_before_the_promotion_merge_is_not_warned(
    repo: ScratchRepo, world: World
) -> None:
    old = repo.commit("side0", {"src/b/f0.py": "x"}, "old", start=repo.base)
    older = repo.make_merge(second=old, message="Merge branch 'side0' into staging")
    repo.land(older)
    promotion = repo.make_merge(second=world.x)
    repo.land(promotion)
    arm_build(repo, world, promotion, all_pass(promotion))
    res = run_build(repo, world)
    assert res.code == 0, (res.stdout, res.stderr)
    assert not [ln for ln in res.lines if ln.startswith("WARN")]
    assert json.loads(record_of(res)[1]["fixes"]) == []


# ---------------------------------------------------------------------------
# post and check (Task 15: D9.1, D9.2, the HANDOFF block)
# ---------------------------------------------------------------------------

T0, T1, T2 = ("2026-12-12T05:00:00Z", "2026-12-12T06:00:00Z", "2026-12-12T07:00:00Z")
TIME_RE = re.compile(r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")
OWNER_KEYS = ("owner_decision", "decided_by", "decided_at")
RUN_MD = SKILL_DIR / "refs" / "run.md"


def make_record(
    commit: str,
    decision: str = "GO",
    verdict: str = "PASS",
    *,
    version: str = "6.2.0",
    marker_commit: str | None = None,
    marker_decision: str | None = None,
    pairs: dict[str, str] | None = None,
    tail: str = "",
) -> str:
    """A record comment as ``post`` writes it (the keys of the template, in order)."""
    values = {
        "scorecard": "v1",
        "commit": commit,
        "version": version,
        "rows": "[]",
        "coverage": "[]",
        "passes": "1",
        "findings": '{"blocking_open":0,"medium":0,"note":0}',
        "follow_up": "none",
        "waivers": "[]",
        "fixes": "[]",
        "verdict": verdict,
        "reasons": "[]",
        "owner_decision": decision,
        "decided_by": ME,
        "decided_at": T0,
        **(pairs or {}),
    }
    lines = [
        f"<!-- sc:release-testing record commit={marker_commit or commit} "
        f"decision={marker_decision or decision} -->",
        "",
        "```",
        *[f"{key}: {values[key]}" for key in template_keys()],
        "```",
    ]
    return "\n".join(lines) + "\n" + tail


def rec_comment(
    body: str, author: str = ME, created: str = T0, updated: str | None = None
) -> dict:
    return {
        "user": {"login": author},
        "body": body,
        "created_at": created,
        "updated_at": updated or created,
    }


def arm_check(
    repo: ScratchRepo,
    comments: list[dict],
    *,
    head: str = H1,
    parents: list[dict] | None = None,
) -> None:
    arm(repo, head=head, parents=parents, comments={PARENT_N: comments})


def run_check(
    repo: ScratchRepo,
    *,
    head: str = H1,
    repo_arg: str = REPO_SLUG,
    drop: str | None = None,
    env: dict[str, str] | None = None,
    script: Path | None = None,
) -> Result:
    args = [
        "check",
        "--staging",
        repo.roles.staging,
        "--repo",
        repo_arg,
        "--head",
        head,
    ]
    if drop is not None:
        i = args.index(drop)
        del args[i : i + 2]
    return repo.run(script or RECORD, *args, env=env)


def check_refused(res: Result, why: str) -> None:
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stdout == f"RECORD refuse why={why}\n", (res.stdout, res.stderr)
    assert res.stderr.startswith("record.sh check: ") and len(res.stderr) > 20


def ok_line(commit: str = H1, version: str = "6.2.0") -> str:
    return f"RECORD ok commit={commit} version={version} parent={PARENT_N}\n"


# -- check: the success line -----------------------------------------------------


def test_check_prints_the_ok_line_byte_for_byte(repo: ScratchRepo) -> None:
    arm_check(repo, [rec_comment(make_record(H1))])
    res = run_check(repo)
    assert res.code == 0 and res.stderr == ""
    assert res.stdout == ok_line()
    assert res.stdout.encode() == (
        b"RECORD ok commit=" + H1.encode() + b" version=6.2.0 parent=41\n"
    )


def test_check_takes_the_version_from_the_record(repo: ScratchRepo) -> None:
    arm_check(repo, [rec_comment(make_record(H1, version="7.0.0rc1"))])
    assert run_check(repo).stdout == ok_line(version="7.0.0rc1")


def test_check_reads_a_record_with_windows_line_ends(repo: ScratchRepo) -> None:
    body = make_record(H1).replace("\n", "\r\n")
    arm_check(repo, [rec_comment(body)])
    assert run_check(repo).stdout == ok_line()


def test_check_reads_a_version_with_a_suffix(repo: ScratchRepo) -> None:
    for version in ("6.2.0", "7.0.0-rc1", "7.0.0rc1", "7.0.0+build.5", "7.0.0-rc.1"):
        arm_check(repo, [rec_comment(make_record(H1, version=version))])
        res = run_check(repo)
        assert res.stdout == ok_line(version=version), (version, res.stdout)


@pytest.mark.parametrize(
    "version", ["abc", "6.2", "6", "v6.2.0", "6.2.0 ", ".6.2.0", "6..2.0", "6.2.0-"]
)
def test_check_refuses_a_version_that_is_not_digits_and_dots(
    repo: ScratchRepo, version: str
) -> None:
    arm_check(repo, [rec_comment(make_record(H1, version=version))])
    check_refused(run_check(repo), "unreadable")


def test_check_accepts_a_carriage_return_only_at_the_end_of_every_line(
    repo: ScratchRepo,
) -> None:
    body = make_record(H1).replace("\n", "\r\n")
    arm_check(repo, [rec_comment(body)])
    assert run_check(repo).stdout == ok_line()
    arm_check(repo, [rec_comment(body + "\r\n")])  # empty CRLF lines after the fence
    assert run_check(repo).stdout == ok_line()


CR_RECORDS = {
    "a carriage return inside the verdict value": lambda: make_record(H1).replace(
        "verdict: PASS", "verdict: PA\rSS"
    ),
    "a carriage return inside a key": lambda: make_record(H1).replace(
        "verdict:", "ver\rdict:"
    ),
    "two trailing carriage returns": lambda: make_record(H1).replace(
        "verdict: PASS\n", "verdict: PASS\r\r\n"
    ),
    "two trailing carriage returns in a crlf record": lambda: (
        make_record(H1)
        .replace("\n", "\r\n")
        .replace("verdict: PASS\r\n", "verdict: PASS\r\r\n")
    ),
    "a carriage return in the middle of the version": lambda: make_record(
        H1, version="6.2\r.0"
    ),
    "a bare carriage return line": lambda: make_record(H1).replace(
        "-->\n\n```", "-->\n\r\n```"
    ),
    "a carriage return before the fence": lambda: make_record(H1).replace(
        "\n```\n", "\n\r```\n", 1
    ),
    "one line only with a trailing carriage return": lambda: make_record(H1).replace(
        "verdict: PASS\n", "verdict: PASS\r\n"
    ),
    "a crlf record with one lf line": lambda: (
        make_record(H1)
        .replace("\n", "\r\n")
        .replace("verdict: PASS\r\n", "verdict: PASS\n")
    ),
    "a carriage return after the fence": lambda: make_record(H1, tail="\r\r\n"),
}


@pytest.mark.parametrize("case", sorted(CR_RECORDS))
def test_check_refuses_a_carriage_return_that_is_not_the_line_end_of_a_crlf_record(
    repo: ScratchRepo, case: str
) -> None:
    arm_check(repo, [rec_comment(CR_RECORDS[case]())])
    check_refused(run_check(repo), "unreadable")


def test_check_accepts_the_repository_in_any_case(repo: ScratchRepo) -> None:
    arm_check(repo, [rec_comment(make_record(H1))])
    assert run_check(repo, repo_arg=REPO_SLUG.upper()).stdout == ok_line()


# -- check: why=none -----------------------------------------------------------


def test_check_without_a_parent_is_none(repo: ScratchRepo) -> None:
    arm_check(repo, [rec_comment(make_record(H1))], parents=[])
    check_refused(run_check(repo), "none")


def test_check_ignores_a_parent_of_another_author(repo: ScratchRepo) -> None:
    arm_check(
        repo,
        [rec_comment(make_record(H1), author="eve")],
        parents=[parent_issue(author="eve")],
    )
    check_refused(run_check(repo), "none")


def test_check_with_no_record_comment_is_none(repo: ScratchRepo) -> None:
    arm_check(repo, [comment("RESULT G03 " + H1 + " PASS"), comment("hello")])
    check_refused(run_check(repo), "none")


def test_check_ignores_a_record_of_a_stranger(repo: ScratchRepo) -> None:
    arm_check(repo, [rec_comment(make_record(H1), author="eve")])
    check_refused(run_check(repo), "none")


def test_check_ignores_a_record_that_is_not_the_first_line_of_a_comment(
    repo: ScratchRepo,
) -> None:
    body = "see below\n" + make_record(H1)
    arm_check(repo, [rec_comment(body)])
    check_refused(run_check(repo), "none")


def test_a_stranger_cannot_supersede_or_undo_the_record_of_the_author(
    repo: ScratchRepo,
) -> None:
    arm_check(
        repo,
        [
            rec_comment(make_record(H1), created=T0),
            rec_comment(make_record(H1, "NO-GO", "FAIL"), author="eve", created=T1),
        ],
    )
    assert run_check(repo).stdout == ok_line()
    arm_check(
        repo,
        [
            rec_comment(make_record(H1, "NO-GO", "FAIL"), created=T0),
            rec_comment(make_record(H1), author="eve", created=T1),
        ],
    )
    check_refused(run_check(repo), "not_go")


# -- check: why=head_moved -------------------------------------------------------


def test_check_refuses_when_the_live_head_is_not_the_head_of_the_record(
    repo: ScratchRepo,
) -> None:
    arm_check(repo, [rec_comment(make_record(H1))], head=H2)
    check_refused(run_check(repo, head=H2), "head_moved")
    check_refused(run_check(repo, head=H1), "head_moved")


def test_check_refuses_when_head_is_not_the_head_of_the_record(
    repo: ScratchRepo,
) -> None:
    arm_check(repo, [rec_comment(make_record(H1))], head=H1)
    check_refused(run_check(repo, head=H2), "head_moved")


def test_check_needs_the_head_of_the_record_the_live_head_and_head_all_equal(
    repo: ScratchRepo,
) -> None:
    arm_check(repo, [rec_comment(make_record(H1))], head=H2)
    check_refused(run_check(repo, head=H3), "head_moved")


# -- check: why=not_go -------------------------------------------------------------


@pytest.mark.parametrize(
    "decision,verdict",
    [("NO-GO", "FAIL"), ("NO-GO", "PASS"), ("GO", "FAIL"), ("GO", "MAYBE")],
)
def test_check_refuses_a_record_that_is_not_a_pass_and_a_go(
    repo: ScratchRepo, decision: str, verdict: str
) -> None:
    arm_check(repo, [rec_comment(make_record(H1, decision, verdict))])
    check_refused(run_check(repo), "not_go")


def test_the_newest_record_decides(repo: ScratchRepo) -> None:
    go, no_go = make_record(H1), make_record(H1, "NO-GO", "FAIL")
    arm_check(repo, [rec_comment(go, created=T0), rec_comment(no_go, created=T1)])
    check_refused(run_check(repo), "not_go")
    arm_check(repo, [rec_comment(no_go, created=T0), rec_comment(go, created=T1)])
    assert run_check(repo).stdout == ok_line()
    # the order of the comments is the order of the times, whatever order they come in
    arm_check(repo, [rec_comment(go, created=T1), rec_comment(no_go, created=T0)])
    assert run_check(repo).stdout == ok_line()


def test_a_newer_record_for_another_head_is_the_one_that_counts(
    repo: ScratchRepo,
) -> None:
    arm_check(
        repo,
        [
            rec_comment(make_record(H1), created=T0),
            rec_comment(make_record(H2, "NO-GO", "FAIL"), created=T1),
        ],
        head=H1,
    )
    check_refused(run_check(repo, head=H1), "head_moved")


# -- check: why=unreadable ---------------------------------------------------------


def test_check_refuses_an_edited_record(repo: ScratchRepo) -> None:
    arm_check(repo, [rec_comment(make_record(H1), created=T0, updated=T1)])
    res = run_check(repo)
    check_refused(res, "unreadable")
    assert "edited" in res.stderr


def test_an_edited_newest_record_is_not_replaced_by_an_older_unedited_one(
    repo: ScratchRepo,
) -> None:
    arm_check(
        repo,
        [
            rec_comment(make_record(H1), created=T0),
            rec_comment(make_record(H1), created=T1, updated=T2),
        ],
    )
    check_refused(run_check(repo), "unreadable")


def test_a_comment_with_no_times_is_unreadable(repo: ScratchRepo) -> None:
    item = rec_comment(make_record(H1))
    del item["created_at"], item["updated_at"]
    arm_check(repo, [item])
    check_refused(run_check(repo), "unreadable")


@pytest.mark.parametrize(
    "where", ["after the fence", "inside a value", "in the marker line"]
)
def test_check_refuses_a_record_body_that_holds_a_nul_byte(
    repo: ScratchRepo, where: str
) -> None:
    body = make_record(H1)
    if where == "after the fence":
        body = make_record(H1, tail="\x00\n")
    elif where == "inside a value":
        body = body.replace("passes: 1\n", "passes: 1\x00\n")
    else:
        body = body.replace("-->\n", "-->\x00\n", 1)
    arm_check(repo, [rec_comment(body)])
    res = run_check(repo)
    if where == "in the marker line":
        # bash also warns about the NUL it drops from the marker line, so stderr starts with that
        assert res.code == 1 and res.stdout == "RECORD refuse why=unreadable\n"
    else:
        check_refused(res, "unreadable")
    assert "the record holds a NUL byte" in res.stderr


def test_check_refuses_two_open_parents_and_names_both(repo: ScratchRepo) -> None:
    arm_check(
        repo,
        [rec_comment(make_record(H1))],
        parents=[parent_issue(), parent_issue(number=77)],
    )
    res = run_check(repo)
    check_refused(res, "unreadable")
    assert "#41" in res.stderr and "#77" in res.stderr


MALFORMED_RECORDS = {
    "a key missing": lambda: make_record(H1).replace("follow_up: none\n", ""),
    "two keys swapped": lambda: make_record(H1).replace(
        "passes: 1\nfindings:", "findings:", 1
    ),
    "a key twice": lambda: make_record(H1).replace(
        "verdict: PASS\n", "verdict: PASS\nverdict: PASS\n"
    ),
    "a key renamed": lambda: make_record(H1).replace("verdict:", "verdicts:"),
    "no space after a colon": lambda: make_record(H1).replace(
        "verdict: PASS", "verdict:PASS"
    ),
    "text after the fence": lambda: make_record(H1, tail="more text\n"),
    "a second record block": lambda: make_record(H1, tail=make_record(H1)),
    "no empty line": lambda: make_record(H1).replace("-->\n\n```", "-->\n```"),
    "no opening fence": lambda: make_record(H1).replace("\n```\n", "\n", 1),
    "no closing fence": lambda: make_record(H1).rstrip("\n").rstrip("`").rstrip("\n"),
    "marker commit differs": lambda: make_record(H1, marker_commit=H2),
    "marker decision differs": lambda: make_record(
        H1, "NO-GO", "PASS", marker_decision="GO"
    ),
    "marker says pending": lambda: make_record(H1, marker_decision="pending"),
    "marker with a short sha": lambda: make_record(H1, marker_commit=H1[:12]),
    "version with a space": lambda: make_record(H1, version="6.2 0"),
    "version empty": lambda: make_record(H1, version=""),
    "commit in the block is short": lambda: make_record(H1, pairs={"commit": H1[:12]}),
}


@pytest.mark.parametrize("case", sorted(MALFORMED_RECORDS))
def test_check_refuses_a_record_that_is_not_exactly_the_template(
    repo: ScratchRepo, case: str
) -> None:
    arm_check(repo, [rec_comment(MALFORMED_RECORDS[case]())])
    check_refused(run_check(repo), "unreadable")


def test_check_fails_closed_when_a_read_fails(repo: ScratchRepo) -> None:
    arm_check(repo, [rec_comment(make_record(H1))])
    repo.gh.on(
        rf"^api repos/{REPO_SLUG}/issues/{PARENT_N}/comments", stderr="x", code=1
    )
    check_refused(run_check(repo), "unreadable")
    arm_check(repo, [rec_comment(make_record(H1))])
    repo.gh.on(r"^api user", stderr="x", code=1)
    check_refused(run_check(repo), "unreadable")
    arm_check(repo, [rec_comment(make_record(H1))])
    repo.gh.on(r"^issue list ", stderr="x", code=1)
    check_refused(run_check(repo), "unreadable")
    arm_check(repo, [rec_comment(make_record(H1))])
    repo.gh_staging_exists(False)
    check_refused(run_check(repo), "unreadable")


def test_check_fails_closed_without_an_origin_or_for_another_repository(
    repo: ScratchRepo,
) -> None:
    arm_check(repo, [rec_comment(make_record(H1))])
    check_refused(run_check(repo, env={"FAKE_ORIGIN_URL": "none"}), "unreadable")
    res = run_check(repo, repo_arg="other/place")
    check_refused(res, "unreadable")
    assert repo.gh.calls() == []


def test_check_fails_closed_when_origin_is_the_upstream_project(
    repo: ScratchRepo,
) -> None:
    arm_check(repo, [rec_comment(make_record(H1))])
    res = run_check(repo, env={"FAKE_ORIGIN_URL": UPSTREAM_ORIGIN_URL})
    check_refused(res, "unreadable")
    assert "upstream_origin" in res.stderr
    assert repo.gh.calls() == []


def test_check_runs_from_a_skill_folder_that_holds_no_file_tests_script(
    repo: ScratchRepo, tmp_path: Path
) -> None:
    """``check`` needs only ``common.sh`` next to it: it sources no other script."""
    folder = tmp_path / "skill-without-file-tests"
    shutil.copytree(
        SKILL_DIR,
        folder,
        ignore=shutil.ignore_patterns("__pycache__", "file-tests.sh"),
    )
    script = folder / "scripts" / "record.sh"
    assert script.is_file() and not (folder / "scripts" / "file-tests.sh").exists()
    assert (folder / "scripts" / "common.sh").is_file()
    arm_check(repo, [rec_comment(make_record(H1))])
    res = run_check(repo, script=script)
    assert (res.code, res.stdout, res.stderr) == (0, ok_line(), "")
    # a refusal keeps its line and its exit code too
    arm_check(repo, [rec_comment(make_record(H1, "NO-GO", "FAIL"))])
    check_refused(run_check(repo, script=script), "not_go")
    arm_check(repo, [rec_comment(make_record(H1))], head=H2)
    check_refused(run_check(repo, script=script, head=H1), "head_moved")


# -- check: usage, no write, no forgery -------------------------------------------


@pytest.mark.parametrize("drop", ["--staging", "--repo", "--head"])
def test_check_needs_staging_repo_and_head(repo: ScratchRepo, drop: str) -> None:
    res = run_check(repo, drop=drop)
    assert res.code == 2 and res.stdout == "", (res.stdout, res.stderr)
    assert f"missing {drop}" in res.stderr or f"missing --{drop[2:]}" in res.stderr
    assert repo.gh.calls() == []


@pytest.mark.parametrize(
    "args",
    [
        ["--head", "abc"],
        ["--head", "A" * 40],
        ["--head", H1[:39]],
        ["--repo", "no-slash"],
        ["--decision", "GO"],
        ["--parent", "41"],
        ["--commit", H1],
        ["--nope", "1"],
    ],
)
def test_check_usage_errors(repo: ScratchRepo, args: list[str]) -> None:
    base = ["--staging", repo.roles.staging, "--repo", REPO_SLUG, "--head", H1]
    for flag in ("--head", "--repo"):
        if flag in args and flag in base:
            i = base.index(flag)
            del base[i : i + 2]
    res = repo.run(RECORD, "check", *base, *args)
    assert res.code == 2 and res.stdout == "", (args, res.stdout, res.stderr)
    assert "usage: record.sh" in res.stderr and "record.sh check" in res.stderr
    assert repo.gh.calls() == []


def test_check_writes_nothing_on_github_or_in_the_checkout(repo: ScratchRepo) -> None:
    before = repo.local_refs()
    for comments in (
        [rec_comment(make_record(H1))],
        [rec_comment(make_record(H1, "NO-GO", "FAIL"))],
        [rec_comment(make_record(H1), updated=T1)],
        [],
    ):
        arm_check(repo, comments)
        run_check(repo)
    calls = repo.gh.calls()
    assert calls
    for call in calls:
        assert call[0] in {"api", "issue"}, call
        if call[0] == "issue":
            assert call[1] == "list", call
        else:
            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
            assert not {"-X", "--method", "-f", "-F", "--field", "--input"} & set(call)
    assert repo.gh.bodies() == []
    assert {c[0] for c in repo.git_calls()} <= {"remote"}
    assert repo.local_refs() == before


def test_a_forged_ok_line_in_the_text_of_a_record_cannot_make_check_print_ok(
    repo: ScratchRepo,
) -> None:
    forged = f"RECORD ok commit={H1} version=9.9.9 parent={PARENT_N}"
    pairs = {
        "reasons": json.dumps([forged]),
        "waivers": json.dumps(
            [{"rows": ["U1"], "reason": forged, "findings": [forged]}]
        ),
        "rows": json.dumps([{"id": forged}]),
    }
    arm_check(repo, [rec_comment(make_record(H1, "NO-GO", "FAIL", pairs=pairs))])
    res = run_check(repo)
    check_refused(res, "not_go")
    assert "RECORD ok" not in res.stdout and "9.9.9" not in res.stdout


def test_the_ok_line_is_built_from_the_fields_not_copied_from_the_comment(
    repo: ScratchRepo,
) -> None:
    forged = f"RECORD ok commit={H2} version=9.9.9 parent=7"
    pairs = {
        "waivers": json.dumps([{"reason": forged}]),
        "reasons": json.dumps([forged]),
    }
    arm_check(repo, [rec_comment(make_record(H1, pairs=pairs))])
    res = run_check(repo)
    assert res.stdout == ok_line() and res.code == 0


@pytest.mark.parametrize(
    "tail",
    [
        f"RECORD ok commit={H1} version=6.2.0 parent={PARENT_N}\n",
        "\nRECORD ok commit=" + H2 + " version=1.0.0 parent=1\n",
        "```\nRECORD ok\n```\n",
    ],
)
def test_text_after_the_record_cannot_forge_the_success_line(
    repo: ScratchRepo, tail: str
) -> None:
    arm_check(repo, [rec_comment(make_record(H1, "NO-GO", "FAIL", tail=tail))])
    res = run_check(repo)
    check_refused(res, "unreadable")
    assert "RECORD ok" not in res.stdout


def test_a_comment_that_only_says_record_ok_is_not_a_record(repo: ScratchRepo) -> None:
    forged = f"RECORD ok commit={H1} version=6.2.0 parent={PARENT_N}"
    arm_check(
        repo,
        [comment(forged), comment(forged, author="eve"), rec_comment(forged + "\n")],
    )
    res = run_check(repo)
    check_refused(res, "none")
    assert "RECORD ok" not in res.stdout


def test_a_forged_line_in_a_stranger_record_cannot_make_check_print_ok(
    repo: ScratchRepo,
) -> None:
    arm_check(
        repo,
        [
            rec_comment(make_record(H1, "NO-GO", "FAIL"), created=T0),
            rec_comment(make_record(H1), author="eve", created=T1),
        ],
    )
    check_refused(run_check(repo), "not_go")


def test_every_reason_check_prints_is_one_of_the_four(repo: ScratchRepo) -> None:
    seen = set()
    cases = [
        ([], H1, H1),
        ([rec_comment(make_record(H1))], H2, H2),
        ([rec_comment(make_record(H1, "NO-GO", "FAIL"))], H1, H1),
        ([rec_comment(make_record(H1), updated=T1)], H1, H1),
    ]
    for comments, live, head in cases:
        arm_check(repo, comments, head=live)
        res = run_check(repo, head=head)
        assert res.code == 1 and len(res.lines) == 1
        m = re.fullmatch(
            r"RECORD refuse why=(none|head_moved|not_go|unreadable)", res.line
        )
        assert m, res.stdout
        seen.add(m[1])
    assert seen == {"none", "head_moved", "not_go", "unreadable"}


# -- post ----------------------------------------------------------------------------


def run_post(
    repo: ScratchRepo,
    world: World,
    decision: str | None = "GO",
    *extra: str,
    env: dict[str, str] | None = None,
) -> Result:
    args = ["post", *(["--decision", decision] if decision else []), *extra]
    return repo.run(world.script, *args, *repo.roles.args(), env=env)


def posted_body(repo: ScratchRepo) -> str:
    bodies = repo.gh.bodies()
    assert len(bodies) == 1, bodies
    return bodies[0]["body"]


def body_pairs(body: str) -> dict[str, str]:
    lines = body.splitlines()
    assert lines[1] == "" and lines[2] == "```" and lines[-1] == "```", lines
    return {k: v for k, _, v in (ln.partition(": ") for ln in lines[3:-1])}


def failing(head: str) -> dict[str, list[dict]]:
    results = all_pass(head)
    results["U1"] = [rcomment("U1", head, "FAIL", BLOCKING)]
    return results


def test_post_go_writes_one_record_comment_on_the_parent(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    arm_build(repo, world, head, all_pass(head))
    res = run_post(repo, world, "GO")
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.stdout == f"POSTED record #{PARENT_N} GO {head}\n"
    calls = comment_calls(repo)
    assert len(calls) == 1
    assert calls[0][:5] == ["issue", "comment", str(PARENT_N), "--repo", REPO_SLUG]
    assert calls[0][5] == "--body-file" and len(calls[0]) == 7
    body = posted_body(repo)
    assert body.splitlines()[0] == (
        f"<!-- sc:release-testing record commit={head} decision=GO -->"
    )
    pairs = body_pairs(body)
    assert list(pairs) == template_keys()
    assert pairs["owner_decision"] == "GO" and pairs["decided_by"] == ME
    assert TIME_RE.match(pairs["decided_at"]) and pairs["verdict"] == "PASS"
    assert pairs["commit"] == head and pairs["version"] == "6.1.0"
    assert "{{" not in body and body.count("```") == 2


# -- a catalogue whose row bodies together are larger than one argument can carry -------

# Linux refuses one command-line argument above 131072 bytes (32 pages of 4 KiB), so a jq
# call that is given all the row issue bodies as one --argjson stops with "Argument list too
# long". The first live rehearsal hit this with 47 rows and 156408 bytes of bodies.
ARG_LIMIT = 131072


def padded_subs(per_body: int = 30_000) -> list[dict]:
    """The six fixture rows as sub-issues whose bodies are long: each stays well below the
    limit of one argument, together they are above it."""
    padded = []
    for row, number in ROW_NUMS.items():
        s = sub(number, row)
        s["body"] += "x" * per_body + "\n"
        padded.append(s)
    return padded


def test_the_padded_bodies_are_each_below_and_together_above_one_argument(
    repo: ScratchRepo, world: World
) -> None:
    sizes = [len(s["body"].encode("utf-8")) for s in padded_subs()]
    assert max(sizes) < ARG_LIMIT
    assert sum(sizes) > ARG_LIMIT


def test_build_accepts_row_bodies_larger_than_one_argument_can_carry(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    arm_build(repo, world, head, all_pass(head), subs=padded_subs())
    res = run_build(repo, world)
    assert res.code == 0, (res.stdout[-600:], res.stderr[-600:])
    assert "VERDICT PASS" in res.lines
    lines, pairs = record_of(res)  # the fenced record block, parsed
    assert list(pairs) == template_keys()
    assert pairs["verdict"] == "PASS" and pairs["commit"] == head
    assert len(lines) > 4
    assert "jq failed while matching the rows to their issues" not in res.stdout


def test_post_accepts_row_bodies_larger_than_one_argument_can_carry(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    arm_build(repo, world, head, all_pass(head), subs=padded_subs())
    res = run_post(repo, world, "GO")
    assert res.code == 0, (
        res.stdout[-600:],
        res.stderr[-600:],
        f"comment calls: {comment_calls(repo)}",
    )
    assert res.stdout == f"POSTED record #{PARENT_N} GO {head}\n"
    calls = comment_calls(repo)
    assert len(calls) == 1
    assert calls[0][:5] == ["issue", "comment", str(PARENT_N), "--repo", REPO_SLUG]


def jq_fails_on_slurpfile(repo: ScratchRepo, name: str) -> None:
    """A jq wrapper in the harness bin folder (first on PATH) that fails only the call that
    binds ``--slurpfile <name>``; every other jq call runs the real jq."""
    wrapper = repo.bin_dir / "jq"
    wrapper.write_text(
        '#!/bin/bash\nprev=""\nfor a in "$@"; do\n'
        f'  [ "$prev" = --slurpfile ] && [ "$a" = {name} ] && exit 3\n'
        "  prev=$a\ndone\n"
        f'exec "{JQ}" "$@"\n',
        encoding="utf-8",
    )
    wrapper.chmod(0o755)


def test_a_jq_failure_matching_the_rows_to_their_issues_is_still_refused(
    repo: ScratchRepo, world: World
) -> None:
    # A non-JSON sub-issue list cannot reach this line: read_subs refuses it first with
    # "the sub-issue list of #P is not JSON". Only a failing jq call gets here.
    head = repo.base
    arm_build(repo, world, head, all_pass(head))
    jq_fails_on_slurpfile(repo, "subs")
    res = run_build(repo, world)
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.lines == [
        "REFUSE gh_failed: jq failed while matching the rows to their issues"
    ]
    assert comment_calls(repo) == []


# -- parsed results, carry decisions and waivers larger than one argument can carry -------


def noisy_results(head: str, findings_per_row: int = 80) -> dict[str, list[dict]]:
    """One PASS result per fixture row, each with many long Note findings: one comment stays
    below the 65536 characters GitHub allows, the parsed results of all rows together are
    above one argument."""
    notes = [
        f"FINDING Note - {'r' * 190}: {'t' * 190}" for _ in range(findings_per_row)
    ]
    return {row: [rcomment(row, head, "PASS", *notes)] for row in ROW_NUMS}


def many_waivers(head: str, count: int = 400) -> list[dict]:
    """``count`` waivers of U1 (a row that passes, so they change no status) and, last, the
    one waiver of B1 that the build has to find among them."""
    words, reason = f'"{"w" * 190}"', "r" * 190
    decoys = [waive("U1", head, words, reason) for _ in range(count - 1)]
    return decoys + [waive("B1", head, '"the last of many"', "the host is down")]


def test_the_noisy_results_and_the_many_waivers_are_each_below_and_together_above_one_argument(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    bodies = [c["body"] for cs in noisy_results(head).values() for c in cs]
    assert max(len(b.encode("utf-8")) for b in bodies) < 65536
    assert sum(len(b.encode("utf-8")) for b in bodies) > ARG_LIMIT
    waivers = [c["body"] for c in many_waivers(head)]
    assert max(len(b.encode("utf-8")) for b in waivers) < ARG_LIMIT
    assert sum(len(b.encode("utf-8")) for b in waivers) > ARG_LIMIT


def test_build_accepts_parsed_results_larger_than_one_argument_can_carry(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    arm_build(repo, world, head, noisy_results(head))
    res = run_build(repo, world)
    assert res.code == 0, (res.stdout[-600:], res.stderr[-600:])
    assert "jq failed while computing the statuses" not in res.stdout
    assert statuses(res) == {row: "PASS" for row in ROW_NUMS}
    assert "FINDINGS blocking_open=0 medium=0 note=480" in res.lines
    assert "VERDICT PASS" in res.lines
    _, pairs = record_of(res)
    assert list(pairs) == template_keys() and pairs["verdict"] == "PASS"


def test_build_accepts_waivers_larger_than_one_argument_can_carry(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    del results["B1"]
    arm_build(repo, world, head, results, on_parent=many_waivers(head))
    res = run_build(repo, world)
    assert res.code == 0, (res.stdout[-600:], res.stderr[-600:])
    assert "jq failed while computing the statuses" not in res.stdout
    assert statuses(res)["B1"] == "WAIVED"
    assert any(
        line.startswith("WAIVER rows=B1 ") and 'words="the last of many"' in line
        for line in res.lines
    ), res.lines
    assert "VERDICT PASS" in res.lines
    _, pairs = record_of(res)
    assert json.loads(pairs["waivers"])[0]["rows"] == ["B1"]


def test_a_jq_failure_computing_the_statuses_is_still_refused(
    repo: ScratchRepo, world: World
) -> None:
    # The computation is the one jq call that is given the rows (--slurpfile rows); the earlier
    # calls bind subs and res, so only this one fails.
    head = repo.base
    arm_build(repo, world, head, all_pass(head))
    jq_fails_on_slurpfile(repo, "rows")
    res = run_build(repo, world)
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.lines == ["REFUSE gh_failed: jq failed while computing the statuses"]
    assert comment_calls(repo) == []


def test_post_runs_the_same_computation_as_build(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    arm_build(repo, world, head, all_pass(head), on_parent=[waive("U1", head)])
    built = run_build(repo, world)
    _, built_pairs = record_of(built)
    assert run_post(repo, world, "GO").code == 0
    pairs = body_pairs(posted_body(repo))
    assert {k: v for k, v in pairs.items() if k not in OWNER_KEYS} == {
        k: v for k, v in built_pairs.items() if k not in OWNER_KEYS
    }
    assert [built_pairs[k] for k in OWNER_KEYS] == ["pending"] * 3
    text = RECORD.read_text(encoding="utf-8")
    assert text.count('"$FINAL_JQ"') == 1 and text.count("compute_build\n") == 2


def test_post_refuses_go_over_a_failed_verdict(repo: ScratchRepo, world: World) -> None:
    head = repo.base
    arm_build(repo, world, head, failing(head))
    res = run_post(repo, world, "GO")
    refused(res, "not_pass", repo)
    assert "FAIL" in res.line and repo.gh.bodies() == []


def test_post_refuses_go_when_a_row_is_missing_or_no_row_was_filed(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    del results["G02"]
    arm_build(repo, world, head, results)
    refused(run_post(repo, world, "GO"), "not_pass", repo)
    arm_build(repo, world, head, {}, subs=[])
    refused(run_post(repo, world, "GO"), "not_pass", repo)


def test_post_refuses_go_when_the_third_pass_escalates(
    repo: ScratchRepo, world: World
) -> None:
    heads = [repo.base, advance(repo, "one"), advance(repo, "two")]
    results = {row: [rcomment(row, h) for h in heads[:2]] for row in ROW_NUMS}
    results["U1"].append(rcomment("U1", heads[2], "FAIL", BLOCKING))
    for row in ROW_NUMS:
        if row != "U1":
            results[row].append(rcomment(row, heads[2]))
    arm_build(repo, world, heads[2], results)
    built = run_build(repo, world)
    assert built.code == 11, (built.stdout, built.stderr)
    refused(run_post(repo, world, "GO"), "not_pass", repo)
    no_go = run_post(repo, world, "NO-GO")
    assert no_go.code == 0 and len(comment_calls(repo)) == 1


def test_post_no_go_is_posted_over_a_failed_verdict(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    arm_build(repo, world, head, failing(head))
    res = run_post(repo, world, "NO-GO")
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.stdout == f"POSTED record #{PARENT_N} NO-GO {head}\n"
    body = posted_body(repo)
    assert body.splitlines()[0] == (
        f"<!-- sc:release-testing record commit={head} decision=NO-GO -->"
    )
    pairs = body_pairs(body)
    assert pairs["owner_decision"] == "NO-GO" and pairs["verdict"] == "FAIL"
    assert pairs["decided_by"] == ME


def test_post_no_go_is_posted_over_a_pass_verdict_too(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    arm_build(repo, world, head, all_pass(head))
    res = run_post(repo, world, "NO-GO")
    assert res.code == 0 and res.line.startswith("POSTED record #41 NO-GO ")
    assert body_pairs(posted_body(repo))["verdict"] == "PASS"


def test_a_second_post_prints_the_existing_record_and_posts_nothing(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    arm_build(repo, world, head, all_pass(head))
    assert run_post(repo, world, "GO").code == 0
    body = posted_body(repo)
    arm_build(repo, world, head, all_pass(head), on_parent=[rec_comment(body)])
    res = run_post(repo, world, "GO")
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.lines[0] == (
        f"already_final record parent=#{PARENT_N} commit={head} decision=GO"
    )
    assert res.lines[1:] == body.splitlines()
    assert len(comment_calls(repo)) == 1  # the first post only: no duplicate
    # a third post finds the same record
    assert run_post(repo, world, "GO").lines[0].startswith("already_final record ")
    assert len(comment_calls(repo)) == 1


def test_a_second_no_go_post_is_final_too(repo: ScratchRepo, world: World) -> None:
    head = repo.base
    arm_build(repo, world, head, failing(head))
    assert run_post(repo, world, "NO-GO").code == 0
    body = posted_body(repo)
    arm_build(repo, world, head, failing(head), on_parent=[rec_comment(body)])
    res = run_post(repo, world, "NO-GO")
    assert res.code == 0 and res.lines[0].startswith("already_final record parent=#41 ")
    assert len(comment_calls(repo)) == 1


def test_a_go_is_still_refused_when_the_verdict_is_no_longer_a_pass(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    go = make_record(head)
    arm_build(repo, world, head, failing(head), on_parent=[rec_comment(go)])
    refused(run_post(repo, world, "GO"), "not_pass", repo)


def test_a_no_go_is_posted_after_a_go_and_check_reads_the_newest(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    go = rec_comment(make_record(head, version="6.1.0"))
    arm_build(repo, world, head, all_pass(head), on_parent=[go])
    res = run_post(repo, world, "NO-GO")
    assert res.line == f"POSTED record #{PARENT_N} NO-GO {head}"
    no_go = rec_comment(posted_body(repo), created=T1)
    arm(
        repo, head=head, parents=[parent_for(world.x)], comments={PARENT_N: [go, no_go]}
    )
    check_refused(run_check(repo, head=head), "not_go")


@pytest.mark.parametrize(
    "case", ["edited", "a stranger", "another head", "another decision"]
)
def test_only_an_unedited_record_of_the_author_for_this_head_and_decision_is_final(
    repo: ScratchRepo, world: World, case: str
) -> None:
    head = repo.base
    body = make_record(head)
    other = {
        "edited": rec_comment(body, updated=T1),
        "a stranger": rec_comment(body, author="eve"),
        "another head": rec_comment(make_record(H2)),
        "another decision": rec_comment(make_record(head, "NO-GO", "FAIL")),
    }[case]
    arm_build(repo, world, head, all_pass(head), on_parent=[other])
    res = run_post(repo, world, "GO")
    assert res.code == 0 and res.line.startswith("POSTED record #41 GO "), res.stdout
    assert len(comment_calls(repo)) == 1


def test_post_then_check_round_trip_prints_the_ok_line(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    arm_build(repo, world, head, all_pass(head))
    assert run_post(repo, world, "GO").code == 0
    body = posted_body(repo)
    arm(
        repo,
        head=head,
        parents=[parent_for(world.x)],
        comments={PARENT_N: [rec_comment(body)]},
    )
    res = run_check(repo, head=head)
    assert res.code == 0 and res.stderr == ""
    assert res.stdout == ok_line(head, "6.1.0")


def test_a_posted_no_go_is_not_go_for_check(repo: ScratchRepo, world: World) -> None:
    head = repo.base
    arm_build(repo, world, head, failing(head))
    assert run_post(repo, world, "NO-GO").code == 0
    body = posted_body(repo)
    arm(
        repo,
        head=head,
        parents=[parent_for(world.x)],
        comments={PARENT_N: [rec_comment(body)]},
    )
    check_refused(run_check(repo, head=head), "not_go")


# -- post: only the newest record can be final ----------------------------------------


def arm_after(repo: ScratchRepo, world: World, head: str, posted: list[dict]) -> None:
    """Arm a passing candidate whose parent already holds the comments ``posted``."""
    arm_build(repo, world, head, all_pass(head), on_parent=posted)


def arm_for_check(
    repo: ScratchRepo, world: World, head: str, posted: list[dict]
) -> None:
    arm(
        repo,
        head=head,
        parents=[parent_for(world.x)],
        comments={PARENT_N: posted},
    )


def test_no_go_go_no_go_posts_the_third_and_check_refuses(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    no_go = rec_comment(make_record(head, "NO-GO", version="6.1.0"), created=T0)
    go = rec_comment(make_record(head, version="6.1.0"), created=T1)
    arm_for_check(repo, world, head, [no_go, go])
    assert run_check(repo, head=head).stdout == ok_line(
        head, "6.1.0"
    )  # the GO is newest
    arm_after(repo, world, head, [no_go, go])
    res = run_post(repo, world, "NO-GO")
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.line == f"POSTED record #{PARENT_N} NO-GO {head}"
    assert len(comment_calls(repo)) == 1
    third = rec_comment(posted_body(repo), created=T2)
    arm_for_check(repo, world, head, [no_go, go, third])
    check_refused(run_check(repo, head=head), "not_go")


def test_go_no_go_go_posts_the_third_and_check_prints_ok(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    go = rec_comment(make_record(head, version="6.1.0"), created=T0)
    no_go = rec_comment(make_record(head, "NO-GO", version="6.1.0"), created=T1)
    arm_for_check(repo, world, head, [go, no_go])
    check_refused(run_check(repo, head=head), "not_go")
    arm_after(repo, world, head, [go, no_go])
    res = run_post(repo, world, "GO")
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.line == f"POSTED record #{PARENT_N} GO {head}"
    assert len(comment_calls(repo)) == 1
    third = rec_comment(posted_body(repo), created=T2)
    arm_for_check(repo, world, head, [go, no_go, third])
    res = run_check(repo, head=head)
    assert res.code == 0 and res.stdout == ok_line(head, "6.1.0")


def test_go_go_the_second_post_is_final(repo: ScratchRepo, world: World) -> None:
    head = repo.base
    go = rec_comment(make_record(head, version="6.1.0"), created=T0)
    arm_after(repo, world, head, [go])
    res = run_post(repo, world, "GO")
    assert res.code == 0 and res.lines[0] == (
        f"already_final record parent=#{PARENT_N} commit={head} decision=GO"
    )
    assert comment_calls(repo) == []


def test_an_older_record_never_makes_the_post_final(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    go = rec_comment(make_record(head, version="6.1.0"), created=T0)
    other_head = rec_comment(make_record(H2, version="6.1.0"), created=T1)
    arm_after(repo, world, head, [go, other_head])
    res = run_post(repo, world, "GO")
    assert res.line == f"POSTED record #{PARENT_N} GO {head}"
    assert len(comment_calls(repo)) == 1


def test_an_edited_newest_record_is_replaced_by_a_new_post(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    old = rec_comment(make_record(head, version="6.1.0"), created=T0)
    edited = rec_comment(make_record(head, version="6.1.0"), created=T1, updated=T2)
    arm_after(repo, world, head, [old, edited])
    res = run_post(repo, world, "GO")
    assert res.line == f"POSTED record #{PARENT_N} GO {head}"
    assert len(comment_calls(repo)) == 1


def test_a_go_after_a_no_go_is_still_refused_over_a_failed_verdict(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    no_go = rec_comment(make_record(head, "NO-GO", "FAIL"), created=T0)
    arm_build(repo, world, head, failing(head), on_parent=[no_go])
    refused(run_post(repo, world, "GO"), "not_pass", repo)


# -- post: --follow-up -----------------------------------------------------------------

FOLLOW = f"https://github.com/{REPO_SLUG}/issues/57"


def test_a_follow_up_url_goes_in_the_record_and_check_still_prints_ok(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    arm_build(repo, world, head, all_pass(head))
    res = run_post(repo, world, "GO", "--follow-up", FOLLOW)
    assert res.code == 0, (res.stdout, res.stderr)
    body = posted_body(repo)
    pairs = body_pairs(body)
    assert pairs["follow_up"] == FOLLOW and list(pairs) == template_keys()
    arm_for_check(repo, world, head, [rec_comment(body)])
    assert run_check(repo, head=head).stdout == ok_line(head, "6.1.0")


def test_the_follow_up_defaults_to_none(repo: ScratchRepo, world: World) -> None:
    head = repo.base
    arm_build(repo, world, head, all_pass(head))
    assert run_post(repo, world, "GO").code == 0
    assert body_pairs(posted_body(repo))["follow_up"] == "none"


BAD_FOLLOW_UPS = {
    "another repository": "https://github.com/acme/other/issues/57",
    "another owner": "https://github.com/evil/widgets/issues/57",
    "another host": f"https://example.com/{REPO_SLUG}/issues/57",
    "a lookalike host": f"https://github.com.evil.io/{REPO_SLUG}/issues/57",
    "http": f"http://github.com/{REPO_SLUG}/issues/57",
    "a fragment": f"{FOLLOW}#issuecomment-1",
    "a query": f"{FOLLOW}?x=1",
    "dots": f"https://github.com/{REPO_SLUG}/issues/../pull/57",
    "dots in the repository": f"https://github.com/{REPO_SLUG}/../x/issues/57",
    "a control character": f"{FOLLOW}\x01",
    "a newline": f"{FOLLOW}\n",
    "a trailing slash": f"{FOLLOW}/",
    "a pull request": f"https://github.com/{REPO_SLUG}/pull/57",
    "no number": f"https://github.com/{REPO_SLUG}/issues/",
    "a word for the number": f"https://github.com/{REPO_SLUG}/issues/abc",
    "a space": f"{FOLLOW} extra",
    "a record key": f"{FOLLOW}\nverdict: PASS",
    "a leading zero": f"https://github.com/{REPO_SLUG}/issues/057",
    "zero": f"https://github.com/{REPO_SLUG}/issues/0",
}


@pytest.mark.parametrize("case", sorted(BAD_FOLLOW_UPS))
def test_a_bad_follow_up_is_a_usage_error_and_nothing_is_posted(
    repo: ScratchRepo, world: World, case: str
) -> None:
    head = repo.base
    arm_build(repo, world, head, all_pass(head))
    res = run_post(repo, world, "GO", "--follow-up", BAD_FOLLOW_UPS[case])
    assert res.code == 2, (res.stdout, res.stderr)
    assert res.stdout == "" and "--follow-up" in res.stderr
    assert comment_calls(repo) == []


def utf8_locale() -> str:
    """The name of an installed UTF-8 English locale, or skip the test."""
    listed = subprocess.run(
        ["locale", "-a"], capture_output=True, text=True, timeout=30, check=False
    ).stdout.split()
    if not any(name.lower().replace("-", "") == "en_us.utf8" for name in listed):
        pytest.skip("the en_US.UTF-8 locale is not installed")
    return "en_US.UTF-8"


@pytest.mark.parametrize("number", ["٣", "٥٧", "５７", "5٧"])
def test_a_non_ascii_digit_in_the_follow_up_is_refused_in_a_utf8_locale(
    repo: ScratchRepo, world: World, number: str
) -> None:
    head = repo.base
    arm_build(repo, world, head, all_pass(head))
    url = f"https://github.com/{REPO_SLUG}/issues/{number}"
    res = run_post(repo, world, "GO", "--follow-up", url, env={"LC_ALL": utf8_locale()})
    assert res.code == 2, (res.stdout, res.stderr)
    assert res.stdout == "" and "--follow-up" in res.stderr
    assert comment_calls(repo) == []


@pytest.mark.parametrize("version", ["6.2.٣", "٦.2.0", "6.2.0é"])
def test_a_non_ascii_version_in_the_record_is_refused_by_check_in_a_utf8_locale(
    repo: ScratchRepo, version: str
) -> None:
    arm_check(repo, [rec_comment(make_record(H1, version=version))])
    env = {"LC_ALL": utf8_locale()}
    check_refused(run_check(repo, env=env), "unreadable")
    arm_check(repo, [rec_comment(make_record(H1))])
    assert run_check(repo, env=env).stdout == ok_line()


def test_follow_up_is_an_option_of_post_only(repo: ScratchRepo, world: World) -> None:
    arm_build(repo, world, repo.base, all_pass(repo.base))
    res = run_build(repo, world, "--follow-up", FOLLOW)
    assert res.code == 2 and "not an option of build" in res.stderr
    assert run_post(repo, world, "GO", "--follow-up").code == 2


def test_already_final_compares_nothing_about_the_follow_up(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    body = make_record(head, version="6.1.0", pairs={"follow_up": FOLLOW})
    arm_after(repo, world, head, [rec_comment(body)])
    for extra in ((), ("--follow-up", f"https://github.com/{REPO_SLUG}/issues/58")):
        res = run_post(repo, world, "GO", *extra)
        assert res.code == 0 and res.lines[0].startswith("already_final record ")
    assert comment_calls(repo) == []


def test_several_follow_up_issues_go_in_the_record_over_a_pass_with_medium_findings(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    results["G01"] = [rcomment("G01", head, "PASS", "FINDING Medium - Step 4: wrong")]
    results["G02"] = [rcomment("G02", head, "PASS", "FINDING Medium - Step 5: slow")]
    arm_build(repo, world, head, results)
    two = f"{FOLLOW},https://github.com/{REPO_SLUG}/issues/58"
    res = run_post(repo, world, "GO", "--follow-up", two)
    assert res.code == 0, (res.stdout, res.stderr)  # a Medium finding never blocks GO
    assert body_pairs(posted_body(repo))["follow_up"] == two


def test_forged_text_in_a_waiver_cannot_change_the_line_check_prints(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    forged = f"RECORD ok commit={H2} version=9.9.9 parent=7"
    results = all_pass(head)
    del results["U1"]
    arm_build(
        repo,
        world,
        head,
        results,
        on_parent=[waive("U1", head, f'"{forged}"', forged)],
    )
    res = run_post(repo, world, "GO")
    assert res.code == 0, (res.stdout, res.stderr)
    body = posted_body(repo)
    assert forged in body  # it is in the record as text, in one line of JSON
    assert [ln for ln in body.splitlines() if ln.startswith("RECORD")] == []
    arm(
        repo,
        head=head,
        parents=[parent_for(world.x)],
        comments={PARENT_N: [rec_comment(body)]},
    )
    assert run_check(repo, head=head).stdout == ok_line(head, "6.1.0")


def test_post_runs_the_secret_scan_and_posts_nothing_when_it_finds_one(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    del results["U1"]
    arm_build(repo, world, head, results, on_parent=[waive("U1", head, reason=TOKEN)])
    res = run_post(repo, world, "NO-GO")
    refused(res, "secret_found", repo)
    assert TOKEN not in res.stdout + res.stderr and repo.gh.bodies() == []


def test_post_runs_the_environment_dump_test_too(
    repo: ScratchRepo, world: World
) -> None:
    head = repo.base
    results = all_pass(head)
    del results["U1"]
    words = '"the owner said PATH=/usr/bin HOME=/root USER=me"'
    arm_build(repo, world, head, results, on_parent=[waive("U1", head, words)])
    assert run_post(repo, world, "GO").code == 0  # one line, prose: not a dump
    assert len(comment_calls(repo)) == 1


def test_a_failed_record_post_is_gh_failed(repo: ScratchRepo, world: World) -> None:
    head = repo.base
    arm_build(repo, world, head, all_pass(head))
    repo.gh.on(r"^issue comment ", stderr="boom", code=1)
    res = run_post(repo, world, "GO")
    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
    assert "POSTED" not in res.stdout


def test_post_refuses_without_a_candidate_parent_or_with_two(
    repo: ScratchRepo, world: World
) -> None:
    arm_build(repo, world, repo.base)
    repo.gh.on(r"^issue list ", stdout=[])
    refused(run_post(repo, world, "NO-GO"), "no_parent", repo)
    repo.gh.on(
        r"^issue list ", stdout=[parent_for(world.x), parent_for(world.x, number=77)]
    )
    refused(run_post(repo, world, "NO-GO"), "candidate_open", repo)


def test_post_makes_no_other_write_call(repo: ScratchRepo, world: World) -> None:
    head = repo.base
    arm_build(repo, world, head, failing(head), on_parent=[waive("U1", head)])
    assert run_post(repo, world, "NO-GO").code == 0
    calls = repo.gh.calls()
    writes = [c for c in calls if c[:2] == ["issue", "comment"]]
    assert len(writes) == 1
    for call in calls:
        assert call[0] in {"api", "issue"}, call
        if call[0] == "issue" and call not in writes:
            assert call[1] == "list", call
        if call[0] == "api":
            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
            assert not {"-X", "--method", "-f", "-F", "--field", "--input"} & set(call)
    assert {c[0] for c in repo.git_calls()} <= READ_GIT
    assert "push" not in {c[0] for c in repo.git_calls()}


@pytest.mark.parametrize(
    "args,message",
    [
        ([None], "missing --decision"),
        (["go"], "--decision needs GO or NO-GO"),
        (["PASS"], "--decision needs GO or NO-GO"),
        (["GO", "--parent", "x"], "--parent needs an issue number"),
        (["GO", "--commit", "zz"], "--commit needs a commit sha"),
        (["GO", "--head", H1], "--head is not an option of post"),
        (["GO", "--repo", REPO_SLUG], "--repo is not an option of post"),
    ],
)
def test_post_usage_errors(repo: ScratchRepo, args: list, message: str) -> None:
    res = repo.run(
        RECORD,
        "post",
        *([] if args[0] is None else ["--decision", args[0]]),
        *args[1:],
        *repo.roles.args(),
    )
    assert res.code == 2 and res.stdout == "", (res.stdout, res.stderr)
    assert message in res.stderr and "record.sh post" in res.stderr
    assert repo.gh.calls() == []


@pytest.mark.parametrize("flag", ["--development", "--staging", "--release"])
def test_post_needs_the_three_roles(repo: ScratchRepo, flag: str) -> None:
    args = list(repo.roles.args())
    i = args.index(flag)
    del args[i : i + 2]
    res = repo.run(RECORD, "post", "--decision", "GO", *args)
    assert res.code == 2 and res.stdout == "" and f"missing {flag}" in res.stderr


def test_build_and_result_do_not_take_the_decision_flag(repo: ScratchRepo) -> None:
    res = repo.run(RECORD, "build", "--decision", "GO", *repo.roles.args())
    assert res.code == 2 and "--decision is not an option of build" in res.stderr


def test_check_does_not_take_the_three_roles_but_staging(repo: ScratchRepo) -> None:
    res = repo.run(
        RECORD,
        "check",
        "--development",
        repo.roles.development,
        "--staging",
        repo.roles.staging,
        "--repo",
        REPO_SLUG,
        "--head",
        H1,
    )
    assert res.code == 2 and "--development is not an option of check" in res.stderr


def test_the_dispatcher_names_the_four_subcommands(repo: ScratchRepo) -> None:
    res = repo.run(RECORD)
    assert res.code == 2 and "result, build, post, check" in res.stderr


def test_the_record_script_posts_and_checks_with_the_exact_words_of_the_handoff() -> (
    None
):
    text = RECORD.read_text(encoding="utf-8")
    assert "'RECORD ok commit=%s version=%s parent=%s\\n'" in text
    assert "'RECORD refuse why=%s\\n'" in text
    for why in ("none", "head_moved", "not_go", "unreadable"):
        assert f"check_refuse {why} " in text, why


# -- the HANDOFF block of D9.2 in refs/run.md -----------------------------------


def test_the_handoff_block_in_run_md_names_the_command_the_line_and_the_exit_codes() -> (
    None
):
    text = RUN_MD.read_text(encoding="utf-8")
    assert (
        "~/.claude/skills/sc-release-testing-protocol/scripts/record.sh check" in text
    )
    assert "record.sh check" in text
    for flag in ("--staging", "--repo", "--head"):
        assert flag in text, flag
    assert "RECORD ok commit=" in text and "RECORD refuse why=" in text
    assert "none|head_moved|not_go|unreadable" in text
    assert re.search(r"Exit 0:\s+RECORD ok commit=", text)
    assert re.search(r"Exit 1:\s+RECORD refuse why=", text)


# -- no growing value is given to jq as one command-line argument -------------------------

GROWING = "SUBS|ROWSR|ROWSX|CARRY_JSON|WAIVERS|ROWS_JSON|rows|humans|crit|COMMENTS|CAND"
SEP = r"(?:\s|\\\n)+"  # blanks, also a backslash at the end of a line
ARG_OPTION = re.compile(rf'--arg(?:json)?{SEP}\w+{SEP}("(?:[^"\\]|\\.)*"|[^\s\\]\S*)')
GROWING_VAR = re.compile(rf"\$(?:\{{)?(?:{GROWING})\b")
SCRIPT_FILES = ("common.sh", "file-tests.sh", "promote.sh", "record.sh")


def growing_arguments(text: str) -> list[str]:
    """The values of ``--arg`` and ``--argjson`` in a script text that name a variable which
    grows with the catalogue, the comments or the issues (one value is limited to 131072
    bytes on Linux; such a value goes to jq through a file or standard input)."""
    return [
        m[1] for m in ARG_OPTION.finditer(text) if GROWING_VAR.search(m[1]) is not None
    ]


def test_no_growing_value_is_given_to_jq_as_an_argument() -> None:
    for name in SCRIPT_FILES:
        text = (SCRIPTS_DIR / name).read_text(encoding="utf-8")
        assert growing_arguments(text) == [], name


@pytest.mark.parametrize(
    ("name", "old", "new", "found"),
    [
        (
            "record.sh",
            '--slurpfile subs "$WORK/subs.json"',
            '--argjson subs "$SUBS"',
            '"$SUBS"',
        ),
        (
            "record.sh",
            '--slurpfile rows "$WORK/rows.json"',
            '--argjson rows "$ROWSR"',
            '"$ROWSR"',
        ),
        (
            "common.sh",
            "--rawfile crit <(printf '%s' \"$crit\")",
            '--arg crit "$crit"',
            '"$crit"',
        ),
    ],
)
def test_putting_a_growing_argument_back_is_caught(
    name: str, old: str, new: str, found: str
) -> None:
    # The check run on a copy of the script text with the old defect put back (the real
    # script is never edited).
    text = (SCRIPTS_DIR / name).read_text(encoding="utf-8")
    assert old in text, (name, old)
    assert growing_arguments(text.replace(old, new)) == [found]


def test_short_values_and_files_are_not_growing_arguments() -> None:
    text = (
        'jq --arg id "$id" --argjson n "$num" --arg me "$ME" --slurpfile s "$F" x\n'
        'jq --rawfile crit <(printf "%s" "$crit") --arg cap "$CAP_SENTENCE" x\n'
    )
    assert growing_arguments(text) == []


def test_a_growing_argument_after_a_line_continuation_is_caught() -> None:
    text = 'jq -n --argjson subs \\\n    "$SUBS" --arg x \\\n  "$ROWSR" y\n'
    assert growing_arguments(text) == ['"$SUBS"', '"$ROWSR"']
