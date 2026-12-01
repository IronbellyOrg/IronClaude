"""Replay of the PR 964 closeout verdict through the old and the fixed settle.sh.

Task-owned evidence of issue 970, not part of the repository suite. Run from the
repository root:

    PYTHONPATH=. uv run pytest <this file> -s -v -p no:cacheprovider

The evidence file and the verdict are the RECOVERED artifacts of the live closeout
of PR 964 (copied to t7-recovered/). Only the repository name on their header
lines is mapped to the fake repository of the test harness. Every gh call goes to
the fake gh of tests/skills/test_closeout_protocol.py: no live GitHub, issue or
Orca write happens.
"""

import re
import shutil
import subprocess
from pathlib import Path

import pytest

from tests.skills.test_closeout_protocol import (  # noqa: F401
    REPO_ROOT,
    REPO_SLUG,
    SETTLE,
    SKILL_DIR,
    Scratch,
    fields,
    scratch,
)

RECOVERED = Path(__file__).resolve().parent / "t7-recovered"
OLD_COMMIT = "2eba2d81fabbfcc8e437470500e4b21cbb446237"  # the commit before the fix
OLD_PATH = "src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh"
PR, ISSUE = 964, 915
TESTS_FILE = "tests/skills/test_model_alias_policy.py"
DOCS_FILE = "docs/reference/model-aliases.md"
CASES = {
    "tests_file": TESTS_FILE,
    "docs_file": DOCS_FILE,
    "both_files": f"{TESTS_FILE}, {DOCS_FILE}",
}


def old_settle(tmp_path: Path) -> Path:
    """A copy of the skill folder whose settle.sh is the one before the fix."""
    skill = tmp_path / "old-skill"
    shutil.copytree(SKILL_DIR, skill)
    text = subprocess.run(
        ["git", "show", f"{OLD_COMMIT}:{OLD_PATH}"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    target = skill / "scripts" / "settle.sh"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o755)
    return target


def table_bytes() -> int:
    """Size of the parsed evidence table, built by the awk program of settle.sh."""
    text = SETTLE.read_text(encoding="utf-8")
    prog = re.search(r"EVIDENCE_TABLE_AWK='(.*?)'\n", text, re.S).group(1)
    out = subprocess.run(
        ["awk", prog, str(RECOVERED / "evidence.md")],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    return len(out.encode("utf-8"))


def build_world(s: Scratch, work: Path) -> Path:
    evidence = (RECOVERED / "evidence.md").read_text(encoding="utf-8")
    assert evidence.startswith("issue: IronbellyOrg/IronClaude#915\npr: 964\n")
    mapped = evidence.replace(
        "issue: IronbellyOrg/IronClaude#915", f"issue: {REPO_SLUG}#{ISSUE}", 1
    )
    work.mkdir()
    (work / "evidence.md").write_text(mapped, encoding="utf-8")
    listed = re.findall(
        r"^file: (.*)$",
        mapped.split(f"PR #{PR} state=", 1)[1].split("\n## ", 1)[0],
        re.M,
    )
    s.add_pr(
        PR,
        merge="abcdef0123456789abcdef0123456789abcdef01",  # pragma: allowlist secret
        head="f" * 40,
        files=listed,
        title="Effort limits for the first models",
        body=f"Fixes #{ISSUE}",
        closing=[(REPO_SLUG, ISSUE)],
    )
    s.state["issues"][str(ISSUE)] = {
        "state": "OPEN",
        "stateReason": "",
        "title": "Allow agent calls to accept model IDs",
        "body": "## Done when\n- The route works",
        "comments": [],
        "timeline": [],
    }
    s.state["users"]["octo"] = "Octo Cat"
    s.save_state()
    return work


def verdict_for(work: Path, files: str) -> Path:
    text = (RECOVERED / "done-verdict.md").read_text(encoding="utf-8")
    text = text.replace(
        "issue: IronbellyOrg/IronClaude#915", f"issue: {REPO_SLUG}#{ISSUE}", 1
    )
    old = f"PR #964: {TESTS_FILE}, {DOCS_FILE}"
    assert old in text
    path = work / "done-verdict.md"
    path.write_text(text.replace(old, f"PR #964: {files}"), encoding="utf-8")
    return path


@pytest.mark.parametrize("case", list(CASES))
@pytest.mark.parametrize("which", ["old", "fixed"])
def test_replay_of_the_pr_964_verdict(
    scratch: Scratch, tmp_path: Path, which: str, case: str
) -> None:
    work = build_world(scratch, tmp_path / "dir")
    verdict = verdict_for(work, CASES[case])
    script = old_settle(tmp_path) if which == "old" else SETTLE
    res = scratch.run(
        script,
        "issue",
        str(PR),
        "--issue",
        str(ISSUE),
        "--verdict",
        str(verdict),
        "--dir",
        str(work),
    )
    live_writes = [
        c for c in scratch.gh_calls() if tuple(c[:2]) in {("issue", "comment"), ("issue", "close")}
    ]
    print(
        f"\nRESULT script={which} case={case} table_bytes={table_bytes()} "
        f"code={res.code} line={res.line!r} stderr={res.stderr.strip()[:140]!r} "
        f"fake_writes={[tuple(c[:2]) for c in live_writes]}"
    )
    if which == "old":
        assert res.code == 1, (res.stdout, res.stderr)
        assert fields(res.line)["why"] == "no_verdict", res.line
        assert "cited with a file the evidence does not list" in res.stderr
        assert live_writes == []
    else:
        assert res.code == 0, (res.stdout, res.stderr)
        assert res.line.startswith("ISSUE settled"), res.line
        assert fields(res.line)["how"] == "left_open", res.line
        assert [tuple(c[:2]) for c in live_writes] == [("issue", "comment")]
