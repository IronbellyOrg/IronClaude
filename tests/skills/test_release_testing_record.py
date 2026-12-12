"""Tests for ``scripts/record.sh result`` of the sc-release-testing-protocol skill.

Task 13 covers ``result``: one test per refusal token, the posted comment, the secret
tests, the usage errors and the text checks on the scripts. Later tasks append the
``build`` tests to this file.

Each test builds a real scratch git repository under random role names and runs the real
script with a fake ``gh``, a fake ``uv`` (it runs the python of the test run) and a thin
``git`` first on ``PATH``. The scan of the issue skill is the real ``comment_scan.py`` of
the repository, found through the test-only variable the script documents. No network, no
real push, and the ``HOME`` of the run is a temporary folder.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

from tests.skills.release_testing_fakes import (
    BASH,
    FAKE_UV,
    GIT,
    JQ,
    REPO_SLUG,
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
    return [comment(f"RESULT {row} {sha} {verdict}") for sha in shas]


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
