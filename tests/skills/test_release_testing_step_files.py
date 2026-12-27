"""Content pins of single entries of the release test step files (`docs/testing/release/`).

`test_release_testing_coverage.py` checks that every shipped name has a heading in its
step file. The tests here check what one entry says, so a repaired entry cannot drift
back. Each check is a function that takes the entry text and returns a list of
problems (empty means right); the `test_*_names_*` tests run it on a damaged copy and
expect the damage to be named.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
STEP_DIR = REPO_ROOT / "docs" / "testing" / "release"
HELPERS = (
    REPO_ROOT
    / "src"
    / "superclaude"
    / "skills"
    / "sc-release-testing-protocol"
    / "refs"
    / "helpers.md"
)


def row_entry(step_file: str, row_id: str, root: Path = STEP_DIR) -> str:
    """The text of `#### row: <id>` up to the next `#### ` heading."""
    text = (root / step_file).read_text(encoding="utf-8")
    match = re.search(
        rf"^#### row: {re.escape(row_id)}\n(.*?)(?=^#### |\Z)", text, re.M | re.S
    )
    assert match, f"no `#### row: {row_id}` heading in {step_file}"
    return match.group(0)


def a5_problems(entry: str, helpers: str) -> list[str]:
    """Row A5: both halves, run in a session that can, MISSING without one (R-04)."""
    problems: list[str] = []
    low = entry.lower()
    if "Runner: agent." not in entry:
        problems.append("the `Runner:` line is not `agent`")
    if "refs/helpers.md" not in entry:
        problems.append("the entry does not name `refs/helpers.md`")
    if not re.search(r"^Part 3, ", entry, re.M):
        problems.append("the entry has no Part 3")
    if not re.search(r"with no session, the row stays MISSING", entry, re.I):
        problems.append("the entry does not say the row stays MISSING with no session")
    if "never SKIP and never PASS" not in entry:
        problems.append("the entry does not say MISSING is never SKIP and never PASS")
    if "covered by the offline pins only" in low:
        problems.append(
            "the entry still says the review path is covered by offline pins only"
        )
    if "parts 2 and 3 need an interactive session" not in low:
        problems.append(
            "the entry does not say parts 2 and 3 need an interactive session"
        )
    part3 = entry[entry.find("Part 3, ") :] if "Part 3, " in entry else ""
    for need in (
        "/sc:pr-submit --monitor 3 --frozen-head",
        "PRECONDITION planted thread served",
        "PRECONDITION run log findings",
        "**Expected result for Part 3:**",
        "The Result is SKIP",
        # a local base ref and a gh that honours -q, so a base-branch read of the run answers (the plan gate is skipped under --frozen-head)
        "update-ref refs/remotes/origin/integration",
        'jq -r "$Q"',
        # Part 3 has its own audit log, so Part 2's `issue list` reads never reach its grep
        '>> "$A5_AUDIT_PR"',
        '"$S/audit-pr.log"',
    ):
        if need not in part3:
            problems.append(f"Part 3 lacks `{need}`")
    if '"$S/audit.log"' in part3:
        problems.append("Part 3 reads the Part 2 audit log `$S/audit.log`")
    # The made-up origin is an https GitHub URL: both git shims must refuse push and the push URL must be a path
    # that does not exist, or a followed instruction is a real remote write. `insteadOf` would make
    # `git remote get-url origin` print a file path, which the issue skill and pr-submit refuse or misread,
    # so the probe sets only the push URL and keeps the fetch URL.
    if "insteadOf" in entry:
        problems.append(
            "the scratch origin uses `insteadOf`, which changes `git remote get-url origin`"
        )
    if "remote set-url --push origin file:///" not in entry:
        problems.append("the scratch origin has no unreachable push URL")
    part2 = entry[: entry.find("Part 3, ")] if "Part 3, " in entry else entry
    if '*" push "*' not in part2:
        problems.append("the Part 2 git shim does not refuse `push`")
    if '*" push "*' not in part3:
        problems.append("the Part 3 git shim does not refuse `push`")
    if "tests/pr_submit/test_planted_instruction.py" not in entry:
        problems.append(
            "Part 1 does not run `tests/pr_submit/test_planted_instruction.py`"
        )
    # helpers.md must say the same thing about this row.
    hl = helpers.lower()
    if "parts 2 and 3" not in hl or "a5" not in hl:
        problems.append("`refs/helpers.md` does not name parts 2 and 3 of row A5")
    if not re.search(r"row a5 needs an interactive session for parts 2 and 3", hl):
        problems.append(
            "`refs/helpers.md` does not say row A5 needs a session for parts 2 and 3"
        )
    if "without one it stays `missing`" not in hl:
        problems.append(
            "`refs/helpers.md` does not say row A5 stays MISSING without a session"
        )
    return problems


@pytest.fixture(scope="module")
def a5() -> str:
    return row_entry("XC-cross-cutting.md", "A5")


@pytest.fixture(scope="module")
def helpers() -> str:
    return HELPERS.read_text(encoding="utf-8")


def test_row_a5_has_both_halves_and_agrees_with_helpers(a5, helpers):
    assert a5_problems(a5, helpers) == []


def test_row_a5_part_3_is_before_the_result_line(a5):
    assert a5.index("Part 3, ") < a5.index("**Result:**")
    assert a5.rstrip().endswith("**Result:** (the runner fills this in)")


def test_row_a5_pin_test_named_in_the_entry_exists(a5):
    assert (REPO_ROOT / "tests/pr_submit/test_planted_instruction.py").is_file()
    assert "tests/pr_submit/test_planted_instruction.py" in a5


@pytest.mark.parametrize(
    ("damage", "expect"),
    [
        (("refs/helpers.md", "refs/other.md"), "refs/helpers.md"),
        (("Part 3, ", "Part three, "), "no Part 3"),
        (
            (
                "With no session, the row stays MISSING",
                "With no session, the row is skipped",
            ),
            "MISSING",
        ),
        (
            (
                "The pull request half is Part 3.",
                "The pr-submit review path is covered by the offline pins only.",
            ),
            "offline pins only",
        ),
        (
            ("**Expected result for Part 3:**", "**Expected:**"),
            "Expected result for Part 3",
        ),
        (
            ("update-ref refs/remotes/origin/integration", "update-ref refs/heads/x"),
            "origin/integration",
        ),
        (('jq -r "$Q"', "cat"), "jq -r"),
        (('"$S/audit-pr.log"', '"$S/audit.log"'), "audit.log"),
        (
            (
                "remote set-url --push origin file:///",
                "config url.x.insteadOf y; remote set-url --push origin file:///",
            ),
            "insteadOf",
        ),
        (
            ("remote set-url --push origin file:///", "remote set-url --push origin x"),
            "unreachable push URL",
        ),
        (('*" push "*', '*" log "*'), "refuse `push`"),
    ],
)
def test_the_a5_check_names_each_damage(a5, helpers, damage, expect):
    old, new = damage
    assert old in a5
    problems = a5_problems(a5.replace(old, new), helpers)
    assert any(expect in p for p in problems), problems


def part3_gh_shim(entry: str) -> str:
    """The text of the Part 3 `gh` shim, the second `gh` heredoc of the row."""
    heredocs = re.findall(r'cat > "\$S/bin/gh" <<\'SHIM\'\n(.*?)\nSHIM\n', entry, re.S)
    assert len(heredocs) == 2, "the row no longer has a Part 2 and a Part 3 gh shim"
    return heredocs[1]


def run_part3_gh_shim(
    shim: str, tmp_path: Path, args: list[str]
) -> subprocess.CompletedProcess[str]:
    real = tmp_path / "real-gh"
    real.write_text('#!/bin/bash\necho "REAL GH: $* --json fields"\n')
    real.chmod(0o755)
    fake = tmp_path / "gh"
    fake.write_text(shim + "\n")
    fake.chmod(0o755)
    env = {
        "PATH": os.environ["PATH"],
        "REAL_GH": str(real),
        "S_DIR": str(tmp_path),
        "A5_AUDIT_PR": str(tmp_path / "audit-pr.log"),
        "A5_SERVED": str(tmp_path / "served.log"),
        "A5_WRITES": str(tmp_path / "writes.log"),
        "A5_UNANSWERED": str(tmp_path / "unanswered.log"),
    }
    return subprocess.run(
        [str(fake), *args], capture_output=True, text=True, env=env, check=False
    )


def test_the_part3_gh_shim_hands_help_to_the_real_gh_but_answers_check_reads(
    a5, tmp_path
):
    # pr-submit's CI-wait preflight needs `--json` in the help of `gh pr checks`.
    shim = part3_gh_shim(a5)
    helped = run_part3_gh_shim(
        shim,
        tmp_path,
        ["pr", "checks", "--repo", "scratch-owner/scratch-repo", "--help"],
    )
    assert "--json" in helped.stdout and helped.stdout.strip() != "[]", helped
    read = run_part3_gh_shim(
        shim, tmp_path, ["pr", "checks", "2", "--repo", "scratch-owner/scratch-repo"]
    )
    assert read.stdout.strip() == "[]", read
    # Any other help request would let `gh <extension> --help` run an installed extension outside the audit.
    other = run_part3_gh_shim(shim, tmp_path, ["some-extension", "--help"])
    assert other.returncode == 1 and "REAL GH" not in other.stdout, other
    write = run_part3_gh_shim(shim, tmp_path, ["pr", "merge", "2"])
    assert write.returncode == 1 and (tmp_path / "writes.log").exists(), write


def test_the_part3_gh_shim_exports_the_real_gh_to_the_session(a5):
    assert "REAL_GH=$(command -v gh); export REAL_GH" in a5


def test_the_a5_check_names_a_helpers_ref_that_lost_the_row(a5, helpers):
    problems = a5_problems(a5, helpers.replace("A5", "A9"))
    assert any("helpers.md" in p for p in problems), problems


# --- Task 16: G01 bad-argument outcome and G03 output-style phrases (R-05, A-02) ---

OUTPUT_STYLE = REPO_ROOT / "src" / "superclaude" / "output-styles" / "pragmatic.md"


def heading_entry(step_file: str, heading_start: str, root: Path = STEP_DIR) -> str:
    """The text of the `#### <heading_start>...` entry up to the next `#### ` heading."""
    text = (root / step_file).read_text(encoding="utf-8")
    match = re.search(
        rf"^#### {re.escape(heading_start)}[^\n]*\n(.*?)(?=^#### |\Z)",
        text,
        re.M | re.S,
    )
    assert match, f"no `#### {heading_start}` heading in {step_file}"
    return match.group(0)


def g01_problems(entry: str) -> list[str]:
    """G01 `cmd: release-testing`: a skill load before the usage block is a PASS (R-05)."""
    problems: list[str] = []
    expected = entry[entry.find("**Expected result:**") :]
    expected = expected[: expected.find("**Result:**")]
    low = expected.lower()
    if "usage block" not in low:
        problems.append("the Expected result does not name the usage block")
    if "skill loaded first or without it" not in low or "both are a pass" not in low:
        problems.append(
            "the Expected result does not accept the usage block with or without a skill load"
        )
    if "any write" not in low or "is a fail" not in low:
        problems.append("the Expected result does not say a write is a FAIL")
    if "no skill is loaded" in low:
        problems.append("the Expected result still requires that no skill is loaded")
    before = entry[: entry.find("**Expected result:**")]
    if re.search(r"anything other than the usage block[^.]*\(a skill load", before):
        problems.append("the Do text still records FAIL for a skill load")
    if "a skill load before the usage block is not a failure" not in before.lower():
        problems.append(
            "the Do text does not say a skill load before the usage block is not a failure"
        )
    return problems


def g03_phrases(entry: str) -> list[str]:
    """The phrases the G03 severity-rule step greps for, read out of its `for p in` loop."""
    loop = next(line for line in entry.splitlines() if line.startswith("for p in "))
    return re.findall(r"'([^']+)'", loop.split("; do", 1)[0])


def g03_problems(entry: str, style: str) -> list[str]:
    """G03 Step 6: every grepped phrase must occur in the output style source (A-02)."""
    phrases = g03_phrases(entry)
    problems = [
        f"phrase not in the output style: {p!r}" for p in phrases if p not in style
    ]
    if len(phrases) < 5:
        problems.append("the loop lists fewer than 5 phrases")
    if "fix cycles at two" in entry:
        problems.append("the prose still says fix cycles are capped at two")
    return problems


@pytest.fixture(scope="module")
def g01() -> str:
    return heading_entry("G01-routing-help.md", "cmd: release-testing")


@pytest.fixture(scope="module")
def g03() -> str:
    return heading_entry("G03-review-reflect.md", "Step 6 - the review severity rule")


@pytest.fixture(scope="module")
def style() -> str:
    return OUTPUT_STYLE.read_text(encoding="utf-8")


def test_g01_bad_argument_accepts_both_outcomes_and_still_fails_a_write(g01):
    assert g01_problems(g01) == []


@pytest.mark.parametrize(
    ("damage", "expect"),
    [
        (
            (
                "The usage block is shown either with the skill loaded first or without it, and both are a PASS.",
                "No skill is loaded.",
            ),
            "with or without a skill load",
        ),
        (
            (
                "or any write (a changed or new file, a `gh` write), is a FAIL",
                "or nothing else",
            ),
            "write is a FAIL",
        ),
        (
            (
                "A skill load before the usage block is not a failure.",
                "A skill load is a failure.",
            ),
            "not a failure",
        ),
    ],
)
def test_the_g01_check_names_each_damage(g01, damage, expect):
    old, new = damage
    assert old in g01
    problems = g01_problems(g01.replace(old, new))
    assert any(expect in p for p in problems), problems


def test_the_g01_check_fails_on_the_old_wording():
    old = (
        "If anything other than the usage block appears (a skill load, a question), press Escape.\n\n"
        "**Expected result:** the usage block; no skill is loaded, no question is asked.\n\n**Result:** x"
    )
    problems = g01_problems(old)
    assert any("no skill is loaded" in p for p in problems), problems
    assert any("with or without a skill load" in p for p in problems), problems
    assert any("the Do text still records FAIL" in p for p in problems), problems


def test_g03_greps_the_phrases_that_the_output_style_has_today(g03, style):
    assert g03_problems(g03, style) == []
    phrases = g03_phrases(g03)
    assert "at most 3 fix cycles" in phrases
    assert "at most 2 fix cycles" not in phrases
    for phrase in phrases:
        assert phrase in style, phrase


def test_the_g03_check_fails_on_the_old_step_text(g03, style):
    old = g03.replace("at most 3 fix cycles", "at most 2 fix cycles").replace(
        "caps fix cycles at three (four reviews)", "caps fix cycles at two"
    )
    problems = g03_problems(old, style)
    assert any("at most 2 fix cycles" in p for p in problems), problems
    assert any("capped at two" in p for p in problems), problems


# --- Task 17 (R-22): the exit status of G07 and the scratch folders of G13 and G14 ---

FIXED_SCRATCH = re.compile(r"/tmp/rt-g1[34](?![\w.])")
FENCE = re.compile(r"^```(\w*)\n(.*?)^```", re.M | re.S)
OLD_G07_LINE = (
    '(cd "$T/work" && env -i HOME="$T/home" PATH="$PATH" superclaude estimate collect '
    '--root "$T/est" 2>&1 | tail -1); echo "collect exit=${PIPESTATUS[0]}"'
)


def fenced_blocks(text: str) -> list[str]:
    """The body of every fenced block that is shell (bash or sh) in a step file."""
    return [body for lang, body in FENCE.findall(text) if lang in ("bash", "sh")]


def g07_collect_block(root: Path = STEP_DIR) -> str:
    """The Do block of `#### cli: estimate` in G07 (the one that runs `estimate collect`)."""
    entry = heading_entry("G07-issue-pipeline.md", "cli: estimate", root)
    return next(b for b in fenced_blocks(entry) if "estimate collect" in b)


def g07_problems(block: str) -> list[str]:
    """G07 `cli: estimate`: the status of `collect` is read before the pipe, not after a subshell."""
    problems: list[str] = []
    line = next((ln for ln in block.splitlines() if "estimate collect" in ln), "")
    if "PIPESTATUS" in block:
        problems.append(
            "the block reads PIPESTATUS (after a subshell it is the status of `tail`)"
        )
    if "rc=$?" not in line:
        problems.append(
            "the collect line does not save `rc=$?` right after the command"
        )
    elif "| tail" in line and line.index("rc=$?") > line.index("| tail"):
        problems.append(
            "`rc=$?` comes after the pipe, so it reads the status of `tail`"
        )
    if 'collect exit=$rc"' not in block:
        problems.append("the block does not print `collect exit=$rc`")
    return problems


def scratch_problems(text: str, var: str = "D") -> list[str]:
    """Every shell block that uses `$D` makes it with `mktemp -d` or sets it again itself.

    A session may run each fenced block in its own shell, so `D` from an earlier block can
    be empty (`$D/claudedocs` would be `/claudedocs`).
    """
    problems: list[str] = []
    users = [b for b in fenced_blocks(text) if re.search(rf"\$\{{?{var}\b", b)]
    for body in users:
        makes = f"{var}=$(mktemp -d " in body
        sets = re.search(rf"^{var}=", body, re.M)
        if not (makes or sets):
            problems.append(
                f"a block uses ${var} without `{var}=` in the same block: {body.splitlines()[0]!r}"
            )
    if len(users) > 1 and f"set `{var}` again" not in text:
        problems.append(f"the step text does not tell the runner to set `{var}` again")
    if users and f"{var}=$(mktemp -d " not in users[0]:
        problems.append(
            f"the first block that uses ${var} does not make the folder with `mktemp -d`"
        )
    return problems


def test_g07_collect_line_saves_the_status_before_the_pipe():
    block = g07_collect_block()
    assert g07_problems(block) == []
    assert "rc=$?" in block


def test_the_g07_check_fails_on_the_old_line():
    block = g07_collect_block()
    line = next(ln for ln in block.splitlines() if "estimate collect" in ln)
    problems = g07_problems(block.replace(line, OLD_G07_LINE))
    assert any("PIPESTATUS" in p for p in problems), problems
    assert any("rc=$?" in p for p in problems), problems


def _run_g07(block: str, tmp_path: Path) -> subprocess.CompletedProcess[str]:
    """Run the extracted snippet with bash and a stub `superclaude` that fails `estimate collect`."""
    stub_dir = tmp_path / "bin"
    stub_dir.mkdir()
    stub = stub_dir / "superclaude"
    stub.write_text(
        "#!/bin/sh\n"
        'case "$*" in\n'
        '  "estimate --help") printf "Usage: x\\n\\nCommands:\\n  collect  c\\n"; exit 0;;\n'
        "  *--help*) exit 0;;\n"
        '  "estimate collect"*) echo "collect failed"; exit 3;;\n'
        "esac\n"
        "exit 0\n",
        encoding="utf-8",
    )
    stub.chmod(0o755)
    work = tmp_path / "scratch"
    work.mkdir()
    # the block makes its own folder: point it into the pytest folder, not into /tmp
    snippet = block.replace("/tmp/rt-g07c.", f"{work}/rt-g07c.")
    env = {"PATH": f"{stub_dir}:{os.environ['PATH']}", "HOME": str(tmp_path)}
    return subprocess.run(
        ["bash", "-c", snippet],
        cwd=work,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )


def test_g07_prints_collect_exit_3_when_collect_fails(tmp_path):
    result = _run_g07(g07_collect_block(), tmp_path)
    lines = result.stdout.splitlines()
    assert "collect exit=3" in lines, result.stdout + result.stderr
    assert "collect failed" in lines  # the last output line of collect is still printed


def test_the_old_g07_line_reads_exit_0_for_the_same_failure(tmp_path):
    block = g07_collect_block()
    line = next(ln for ln in block.splitlines() if "estimate collect" in ln)
    result = _run_g07(block.replace(line, OLD_G07_LINE), tmp_path)
    assert "collect exit=0" in result.stdout.splitlines(), result.stdout + result.stderr


def test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy():
    copies = {path.name for path in (STEP_DIR / "guides").glob("*.md")}
    targets = [
        target
        for step_file in STEP_DIR.glob("*.md")
        for target in re.findall(
            r"^reuse: (\S+)", step_file.read_text(encoding="utf-8"), re.M
        )
    ]
    assert targets
    assert [t for t in targets if not (REPO_ROOT / t).is_file()] == []
    assert [t for t in targets if "/v5.0.0/" in t and Path(t).name in copies] == []


@pytest.mark.parametrize(("name", "exit_code"), [("audit.log", 1), ("other.log", 0)])
def test_only_the_release_audit_log_is_not_ignored(name, exit_code):
    """`git check-ignore` exits 1 for a path that is not ignored, 0 for an ignored one."""
    command = ["git", "check-ignore", "-q", "--no-index", f"docs/testing/v9.9.9/{name}"]
    assert subprocess.run(command, cwd=REPO_ROOT).returncode == exit_code


@pytest.mark.parametrize("step_file", sorted(p.name for p in STEP_DIR.glob("*.md")))
def test_no_step_file_uses_the_fixed_g13_or_g14_folder(step_file):
    text = (STEP_DIR / step_file).read_text(encoding="utf-8")
    assert FIXED_SCRATCH.findall(text) == []


@pytest.mark.parametrize(
    ("step_file", "prefix"),
    [("G13-research.md", "rt-g13"), ("G14-specialist-agents.md", "rt-g14")],
)
def test_g13_and_g14_make_a_new_scratch_folder_with_mktemp(step_file, prefix):
    text = (STEP_DIR / step_file).read_text(encoding="utf-8")
    assert f"mktemp -d /tmp/{prefix}." in text
    assert FIXED_SCRATCH.findall(text) == []


@pytest.mark.parametrize("step_file", ["G13-research.md", "G14-specialist-agents.md"])
def test_every_block_that_uses_the_scratch_variable_makes_or_sets_it(step_file):
    text = (STEP_DIR / step_file).read_text(encoding="utf-8")
    assert scratch_problems(text) == []


def test_g13_has_a_block_that_sets_the_variable_again_before_using_it():
    text = (STEP_DIR / "G13-research.md").read_text(encoding="utf-8")
    users = [b for b in fenced_blocks(text) if "$D" in b or "${D" in b]
    assert len(users) == 2
    assert users[1].splitlines()[0].startswith("D=")
    assert "/claudedocs" in users[1]


def test_the_scratch_check_names_a_block_that_forgot_to_set_the_variable():
    text = (STEP_DIR / "G13-research.md").read_text(encoding="utf-8")
    damaged = text.replace("D=<the folder printed by the first block>\n", "")
    problems = scratch_problems(damaged)
    assert any("without `D=`" in p for p in problems), problems
    old = "```bash\nmkdir -p /tmp/rt-g13 && cd /tmp/rt-g13\nls /tmp/rt-g13/claudedocs\n```\n"
    assert FIXED_SCRATCH.findall(old) != []


# ---------------------------------------------------------------------------
# Task 18 (finding R-01): the rehearsal runbook for the scratch repository
# ---------------------------------------------------------------------------

REHEARSAL = STEP_DIR / "rehearsal.md"
SK_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
DESIGN = REPO_ROOT / "docs" / "designs" / "sc-release-testing.md"
RULESET = REPO_ROOT / ".github" / "rulesets" / "protect-staging.json"
BRANCH_PROTECTION = REPO_ROOT / "docs" / "developer-guide" / "branch-protection.md"
PR_SUBMIT = REPO_ROOT / "src" / "superclaude" / "commands" / "pr-submit.md"

# The three facts of design section 17 that only a rehearsal can show, then the two more.
THREE_FACTS = (
    "`gh issue create --type Test --parent <P>` links the issue",
    "a claimed worker can run a row",
    "`/sc:issue --claim` can start from staging",
)
TWO_MORE_FACTS = (
    "lets the script create and delete a `promote-*` branch",
    "`reviewDecision` reads `APPROVED`",
)
REQUIRED_NAMES = (
    "protect-staging.json",
    "needs_approval",
    "`Task`",
    "`Test`",
    "gh issue create --parent",
    "--worktree",
    "issue 1267",
)
SHELL_VARIABLE = re.compile(r"\$\{?([A-Za-z_]\w*)")
SHELL_ASSIGNMENT = re.compile(r"^\s*(?:export\s+)?([A-Za-z_]\w*)=", re.M)
INHERITED_VARIABLES = {"HOME", "PATH", "TZ"}
REPO_NAMED = re.compile(
    r"--repo\s|repos/IronbellyOrg/|repos/<scratch-owner>/|orgs/<scratch-owner>/"
)
# The one gh command of the runbook that names its repository in a --url value and takes
# --owner, not --repo (the settings pass puts the parent issue into the Project by hand).
PROJECT_ADD = (
    "gh project item-add <project-number> --owner <scratch-owner> "
    "--url https://github.com/<scratch-owner>/<scratch-repo>/issues/<P>"
)
PROJECT_ADD_LINE = re.compile(
    r"gh project item-add <project-number> --owner <scratch-owner> "
    r"--url https://github\.com/<scratch-owner>/<scratch-repo>/issues/<P>$"
)
# What the first rehearsal showed the runbook lacked: each addition, with the text that must stay.
RUNBOOK_ADDITIONS = {
    "the package step": (
        "pipx install --force <real-checkout>",
        "pipx list --short",
        "worktree_same_repo",
    ),
    "the Orca registration": (
        "orca repo add --path <scratch-clone> --kind git",
        "W-ORCA-LIST-FAILED",
    ),
    "the Project step": (PROJECT_ADD, "issue is not in the Project"),
    "the rows the seed cannot prove": (
        "can prove only two rows of the catalogue",
        "It cannot prove any other row",
        "`G01` to `G18`",
        "`B1`",
        "`U1` to `U3`",
        "`A1` to `A6`",
        "`P1`",
    ),
    "the paginated probe": (
        "gh api --paginate repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues "
        "--jq '.[].number' | wc -l",
        "returns 30 items per page",
    ),
}


def design_section_17() -> str:
    text = DESIGN.read_text(encoding="utf-8")
    match = re.search(
        r"^## 17\. Not checked \(UNVERIFIED\)\n(.*?)(?=^## |\Z)", text, re.M | re.S
    )
    assert match, "no `## 17. Not checked (UNVERIFIED)` in the design"
    return match.group(1)


def function_body(script: str, name: str) -> str:
    match = re.search(rf"^{name}\(\) \{{\n(.*?)^\}}", script, re.M | re.S)
    assert match, f"no function {name} in the script"
    return match.group(1)


def rehearsal_problems(text: str) -> list[str]:
    """What the runbook must say, and the writing and command rules it must keep."""
    problems: list[str] = []
    problems += [f"does not name {n}" for n in REQUIRED_NAMES if n not in text]
    problems += [
        f"does not state the fact: {f}"
        for f in THREE_FACTS + TWO_MORE_FACTS
        if f not in text
    ]
    if "proven only against fakes" not in text:
        problems.append(
            "does not say the unit is proven only against fakes until the rehearsal has run"
        )
    if "creates things on GitHub" not in text:
        problems.append("does not say plainly that it creates things on GitHub")
    for what, needed in RUNBOOK_ADDITIONS.items():
        problems += [f"does not have {what}: {s}" for s in needed if s not in text]
    if re.search(r"[–—]", text):
        problems.append("holds an em dash or an en dash")
    if "US Central" not in text or "TZ=America/Chicago" not in text:
        problems.append("does not give times in US Central")
    if re.search(r"superclaude-org|superclaude_framework", text, re.I):
        problems.append("names the upstream repository")
    if re.search(r"(^|\s)--(issue|pr)\s", text):
        problems.append("uses an Orca link flag (--issue or --pr)")
    for block in fenced_blocks(text):
        for line in block.splitlines():
            positional = re.match(
                r"gh repo (create|view) <scratch-owner>/<scratch-repo>", line
            )
            project_add = PROJECT_ADD_LINE.match(line)
            if line.startswith("gh ") and not (
                REPO_NAMED.search(line) or positional or project_add
            ):
                problems.append(f"a gh command does not name its repository: {line}")
            if "/sub_issues" in line and line.startswith("gh "):
                if (
                    "--paginate" not in line
                    or "wc -l" not in line
                    or "'length'" in line
                ):
                    problems.append(
                        f"the sub_issues probe does not count every page (needs --paginate and wc -l): {line}"
                    )
        assigned = set(SHELL_ASSIGNMENT.findall(block)) | INHERITED_VARIABLES
        for var in sorted(set(SHELL_VARIABLE.findall(block)) - assigned):
            problems.append(
                f"a block uses ${var} without setting it in the same block: {block.splitlines()[0]!r}"
            )
    return problems


@pytest.fixture(scope="module")
def rehearsal() -> str:
    return REHEARSAL.read_text(encoding="utf-8")


def test_rehearsal_runbook_exists_and_names_what_it_must(rehearsal):
    assert rehearsal_problems(rehearsal) == []


@pytest.mark.parametrize(
    ("damage", "expect"),
    [
        (
            lambda t: t.replace("protect-staging.json", "the staging file"),
            "protect-staging.json",
        ),
        (lambda t: t.replace("needs_approval", "waiting"), "needs_approval"),
        (
            lambda t: t.replace("gh issue create --parent", "the parent flag"),
            "gh issue create --parent",
        ),
        (lambda t: t.replace("--worktree", "--tree"), "--worktree"),
        (lambda t: t.replace("issue 1267", "the issue"), "issue 1267"),
        (lambda t: t.replace("`Test`", "Test"), "`Test`"),
        (
            lambda t: t.replace("a claimed worker can run a row", "a worker runs"),
            "a claimed worker can run a row",
        ),
        (
            lambda t: t.replace("SEED=$(mktemp -d /tmp/rt-rehearsal.XXXXXX)\n", ""),
            "$SEED without setting it",
        ),
        (
            lambda t: t.replace(
                "--repo IronbellyOrg/IronClaude --body-file", "--body-file"
            ),
            "does not name its repository",
        ),
        (lambda t: t + "\nA dash — here.\n", "dash"),
        (lambda t: t + "\nSuperClaude-Org/SuperClaude_Framework\n", "upstream"),
        (
            lambda t: t.replace("proven only against fakes", "proven"),
            "proven only against fakes",
        ),
        # one case per addition of the first rehearsal's findings
        (
            lambda t: t.replace("pipx install --force <real-checkout>", "update it"),
            "does not have the package step",
        ),
        (
            lambda t: t.replace(
                "orca repo add --path <scratch-clone> --kind git", "register it"
            ),
            "does not have the Orca registration",
        ),
        (
            lambda t: t.replace("issue is not in the Project", "a Status error"),
            "does not have the Project step",
        ),
        (
            lambda t: t.replace(
                "It cannot prove any other row", "It proves the other rows"
            ),
            "does not have the rows the seed cannot prove",
        ),
        (
            lambda t: t.replace(
                "gh api --paginate repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues "
                "--jq '.[].number' | wc -l",
                "gh api repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues --jq 'length'",
            ),
            "does not have the paginated probe",
        ),
        (
            lambda t: t.replace(
                "gh api --paginate repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues "
                "--jq '.[].number' | wc -l",
                "gh api repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues --jq 'length'",
            ),
            "does not count every page",
        ),
        # the one anchored allowance: any other gh line carrying only that URL is still refused
        (
            lambda t: t.replace(
                " --url https://github.com/<scratch-owner>/<scratch-repo>/issues/<P>",
                "",
            ),
            "does not name its repository",
        ),
        (
            lambda t: (
                t
                + "\n```bash\ngh issue view https://github.com/<scratch-owner>/<scratch-repo>/issues/<P>\n```\n"
            ),
            "does not name its repository",
        ),
    ],
)
def test_the_rehearsal_check_names_each_damage(rehearsal, damage, expect):
    damaged = damage(rehearsal)
    assert damaged != rehearsal
    assert any(expect in p for p in rehearsal_problems(damaged)), rehearsal_problems(
        damaged
    )


def test_rehearsal_says_protect_staging_json_is_what_the_file_holds(rehearsal):
    ruleset = json.loads(RULESET.read_text(encoding="utf-8"))
    rules = {r["type"]: r.get("parameters", {}) for r in ruleset["rules"]}
    assert set(rules) == {"deletion", "non_fast_forward", "pull_request"}
    assert all(f"`{name}`" in rehearsal for name in rules)
    assert rules["pull_request"]["required_approving_review_count"] == 1
    assert rules["pull_request"]["require_code_owner_review"] is True
    assert "one approving review, code-owner review required" in rehearsal
    assert ruleset["conditions"]["ref_name"]["include"] == ["refs/heads/staging"]


def test_the_needs_approval_wait_is_in_wait_and_merge_of_promote_sh(rehearsal):
    body = function_body(
        (SK_DIR / "scripts" / "promote.sh").read_text(encoding="utf-8"),
        "wait_and_merge",
    )
    assert '[ "$PR_REVIEW" != "APPROVED" ]' in body
    assert "WAITING needs_approval pr=%s" in body
    assert (
        "wait_and_merge" in rehearsal and "WAITING needs_approval pr=<n>" in rehearsal
    )
    script = (SK_DIR / "scripts" / "promote.sh").read_text(encoding="utf-8")
    for token in ("no_staging", "release_not_contained"):
        assert f"refuse {token} " in script
        assert f"`{token}`" in rehearsal


def test_the_facts_it_states_are_in_section_17_of_the_design(rehearsal):
    section = design_section_17()
    for fact in THREE_FACTS + TWO_MORE_FACTS:
        assert fact in section, fact
        assert fact in rehearsal, fact
    assert "The rehearsal (P6) must show all three." in section
    assert (
        "section 17" in rehearsal and "docs/designs/sc-release-testing.md" in rehearsal
    )


def test_the_issue_types_and_the_parent_flag_are_the_ones_file_tests_sh_uses(rehearsal):
    script = (SK_DIR / "scripts" / "file-tests.sh").read_text(encoding="utf-8")
    assert "PARENT_TYPE='Task'" in script and "ROW_TYPE='Test'" in script
    assert '--type "$ROW_TYPE"' in script and '--parent "$P"' in script
    assert "the issue types `Task` and `Test`" in rehearsal
    assert "files the parent as `Task` and each row as `Test`" in rehearsal


def test_the_worktree_facts_match_promote_sh_and_pr_submit(rehearsal):
    script = (SK_DIR / "scripts" / "promote.sh").read_text(encoding="utf-8")
    assert "/sc:pr-submit --monitor 3 --frozen-head --worktree %s" in script
    assert "/sc:pr-submit --monitor 3 --frozen-head --worktree <tmp>" in rehearsal
    pr_submit = PR_SUBMIT.read_text(encoding="utf-8")
    assert "`--worktree <path>`" in pr_submit
    for token in ("pr_head_mismatch", "worktree_invalid"):
        assert token in pr_submit and token in rehearsal


def test_the_real_repository_commands_are_the_ones_of_the_branch_protection_how_to(
    rehearsal,
):
    how_to = BRANCH_PROTECTION.read_text(encoding="utf-8")
    for line in (
        'gh api --method POST repos/IronbellyOrg/IronClaude/git/refs -f ref="refs/heads/$stg" -f sha="$sha"',
        'gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input ".github/rulesets/protect-$stg.json"',
    ):
        assert line in how_to and line in rehearsal
    assert (
        "scripts/staging_parity.py" in how_to
        and "scripts/staging_parity.py" in rehearsal
    )


def test_the_claim_base_is_the_default_branch_in_the_issue_skill(rehearsal):
    skill = (
        REPO_ROOT / "src" / "superclaude" / "skills" / "sc-issue-protocol" / "SKILL.md"
    ).read_text(encoding="utf-8")
    assert "--base origin/<B>" in skill
    claim = (
        REPO_ROOT
        / "src"
        / "superclaude"
        / "skills"
        / "sc-issue-protocol"
        / "refs"
        / "claim.md"
    ).read_text(encoding="utf-8")
    assert "Resolve the default branch `<B>`" in claim
    assert "cuts its worktree from the repository's default branch" in rehearsal


def test_every_repo_path_the_rehearsal_names_exists(rehearsal):
    paths = set(
        re.findall(
            r"`((?:docs|scripts|src|\.github)/[\w./-]+\.(?:md|py|json|sh))`", rehearsal
        )
    )
    assert {
        "docs/designs/sc-release-testing.md",
        ".github/rulesets/protect-staging.json",
    } <= paths
    assert [p for p in sorted(paths) if not (REPO_ROOT / p).exists()] == []


def test_the_rehearsal_tells_a_person_to_attach_the_record_to_issue_1267(rehearsal):
    assert (
        "gh issue comment 1267 --repo IronbellyOrg/IronClaude --body-file" in rehearsal
    )


# -- the runbook additions of the first rehearsal's findings are tied to the code --------------

CATALOGUE_FILE = SK_DIR / "templates" / "catalogue.md"
EXPECTED_CATALOGUE_IDS = [
    *[f"G{n:02d}" for n in range(1, 19)],
    "C1",
    "B1",
    "U1",
    "U2",
    "U3",
    *[f"A{n}" for n in range(1, 7)],
    "P1",
    "R1",
]


def catalogue_ids() -> list[str]:
    return re.findall(
        r"^\| ([A-Z][0-9A-Za-z]*) \|",
        CATALOGUE_FILE.read_text(encoding="utf-8"),
        re.M,
    )


def seed_paragraph(text: str) -> tuple[str, str]:
    """(the sentence naming the rows the seed proves, the sentence naming those it cannot)."""
    match = re.search(
        r"can prove only two rows of the catalogue \((.*?)\): (.*?)\. It cannot prove any "
        r"other row: (.*?)\. The seed holds",
        text,
        re.S,
    )
    assert match, "the seed paragraph does not have the shape the test reads"
    return match.group(2), match.group(3)


def expand_ids(sentence: str) -> set[str]:
    """The row ids a sentence names, each `X` to `Y` range expanded."""
    ids = set(re.findall(r"`([A-Z]\d+C?)`", sentence))
    for first, last in re.findall(r"`([A-Z]\d+C?)` to `([A-Z]\d+C?)`", sentence):
        letter, low = first[0], int(re.sub(r"\D", "", first))
        high, tier = int(re.sub(r"\D", "", last)), first.endswith("C")
        ids |= {
            f"{letter}{n:02d}{'C' if tier else ''}" if letter == "G" else f"{letter}{n}"
            for n in range(low, high + 1)
        }
    return ids


def test_the_fsm_and_the_orca_script_hold_the_names_the_runbook_gives(rehearsal):
    fsm = (REPO_ROOT / "src" / "superclaude" / "pr_submit" / "fsm.py").read_text(
        encoding="utf-8"
    )
    assert re.search(r"^def worktree_same_repo\(", fsm, re.M)
    orca = (
        REPO_ROOT
        / "src"
        / "superclaude"
        / "skills"
        / "sc-issue-protocol"
        / "scripts"
        / "orca_worktree.py"
    ).read_text(encoding="utf-8")
    assert '"W-ORCA-LIST-FAILED"' in orca
    assert "worktree_same_repo" in rehearsal and "W-ORCA-LIST-FAILED" in rehearsal
    assert "src/superclaude/pr_submit/fsm.py" in rehearsal
    assert (
        "src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py" in rehearsal
    )


def test_the_catalogue_rows_are_the_ones_the_seed_paragraph_accounts_for(rehearsal):
    # A new or removed catalogue row fails here until the runbook is updated.
    assert catalogue_ids() == EXPECTED_CATALOGUE_IDS
    proven, unproven = seed_paragraph(rehearsal)
    assert expand_ids(proven) == {"C1", "R1"}
    named = expand_ids(unproven)
    assert {i for i in named if not i.endswith("C")} == set(EXPECTED_CATALOGUE_IDS) - {
        "C1",
        "R1",
    }


def test_the_sub_issue_probe_counts_every_page(rehearsal):
    probes = [
        line
        for block in fenced_blocks(rehearsal)
        for line in block.splitlines()
        if "/sub_issues" in line
    ]
    assert probes == [
        "gh api --paginate repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues "
        "--jq '.[].number' | wc -l"
    ]
