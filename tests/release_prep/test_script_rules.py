"""Rules that hold for the whole script: last-line shape, Python 3.10, read-only, no branch names."""

import ast
import re
import sys

import pytest

from tests.release_prep.conftest import DEV, SCRIPT, SHA, rp
from tests.release_prep.test_check import prep

SOURCE = SCRIPT.read_text(encoding="utf-8")
TREE = ast.parse(SOURCE, feature_version=(3, 10))
WORDS = {
    "PROPOSED": 0,
    "PREP_IN_PROGRESS": 0,
    "PREP_PR_OPEN": 0,
    "PREP_PR_MERGED": 0,
    "CHECKED_OK": 0,
    "PREP_MERGED": 0,
    "REFUSED": 1,
    "CHECK_FAILED": 1,
}
SHAPE = re.compile(
    r"^RELEASE_PREP (?P<word>[A-Z_]+)"
    r"(?: version=[0-9]+\.[0-9]+\.[0-9]+)?(?: base=\S+)?(?: pr=[0-9]+)?(?: commit=[0-9a-f]{40})?"
    r"(?: state=(?:committed|synced))?(?: (?:token|leg)=[a-z_]+)? next: \S.*$"
)


def _proposed(w):
    return ["propose", "6.2.0"]


def _in_progress(w):
    w.working["pyproject.toml"] = 'version = "6.2.0"\n'
    return ["propose", "6.2.0"]


def _pr_open(w):
    w.pr(6, "6.2.0", "OPEN")
    return ["propose", "6.2.0"]


def _pr_merged(w):
    w.pr(5, "6.2.0", "MERGED")
    return ["propose", "6.2.0"]


def _checked_ok(w):
    prep(w)
    return ["check", "6.2.0"]


def _prep_merged(w):
    prep(w)
    return ["check", "6.2.0", "--pr", "7"]


def _refused(w):
    return ["propose", "v6.2.0"]


def _check_failed(w):
    prep(w, **{"pyproject.toml": 'version = "6.1.0"\n'})
    return ["check", "6.2.0"]


SCENARIOS = {
    "PROPOSED": _proposed,
    "PREP_IN_PROGRESS": _in_progress,
    "PREP_PR_OPEN": _pr_open,
    "PREP_PR_MERGED": _pr_merged,
    "CHECKED_OK": _checked_ok,
    "PREP_MERGED": _prep_merged,
    "REFUSED": _refused,
    "CHECK_FAILED": _check_failed,
}


def test_every_word_has_a_scenario():
    assert set(SCENARIOS) == set(WORDS)


@pytest.mark.parametrize("word", sorted(WORDS))
def test_the_last_line_has_the_fixed_shape_and_the_exit_code_of_its_word(
    word, world, call
):
    argv = SCENARIOS[word](world)
    code, last, out = call(*argv)
    found = SHAPE.match(last)
    assert found, last
    assert found.group("word") == word
    assert code == WORDS[word]
    assert (
        out.strip().splitlines()[-1] == last
    )  # nothing is printed after the result line


def test_the_shape_accepts_the_state_field_and_rejects_an_unknown_field():
    head = "RELEASE_PREP PREP_IN_PROGRESS version=6.2.0 base=dev"
    assert SHAPE.match(f"{head} state=committed next: go")
    assert SHAPE.match(f"{head} state=synced next: go")
    assert not SHAPE.match(f"{head} state=other next: go")
    assert not SHAPE.match(f"{head} extra=1 next: go")
    assert not SHAPE.match(
        f"{head} token=dirty state=committed next: go"
    )  # wrong order


def test_a_committed_prep_prints_the_state_field_in_the_fixed_shape(world, call):
    world.working["pyproject.toml"] = 'version = "6.2.0"\n'
    world.working["CHANGELOG.md"] = "## [Unreleased]\n\n## [6.2.0] - x\n- a\n"
    world.at_ref["HEAD"] = {
        "pyproject.toml": 'version = "6.2.0"\n',
        "CHANGELOG.md": "## [Unreleased]\n\n## [6.2.0] - x\n- a\n",
        "docs/releases/v6.2.0.md": "notes\n",
    }
    code, last, _ = call("propose", "6.2.0")
    found = SHAPE.match(last)
    assert code == 0 and found, last
    assert " state=committed " in last


def test_base_is_the_development_branch_read_at_run_time(world, call):
    assert f" base={DEV} " in call("propose", "6.2.0")[1]


def test_py310_the_script_parses_as_python_3_10_and_imports_no_tomllib():
    imported = {
        alias.name.split(".")[0]
        for node in ast.walk(TREE)
        if isinstance(node, (ast.Import, ast.ImportFrom))
        for alias in (
            node.names
            if isinstance(node, ast.Import)
            else [ast.alias(node.module or "")]
        )
    }
    assert "tomllib" not in imported and "tomli" not in imported
    assert imported <= {
        "argparse",
        "json",
        "re",
        "subprocess",
        "sys",
        "__future__",
        "gen_retired_install_data",  # the sibling script, standard library as well
    }


def test_no_branch_name_the_script_types_no_concrete_branch_name():
    # the role words (development, staging, release) and the function name main are allowed
    for name in ("integration", "master"):
        assert not re.search(rf"\b{name}\b", SOURCE), name


def _lists_starting_with(first):
    return [
        node
        for node in ast.walk(TREE)
        if isinstance(node, ast.List)
        and node.elts
        and isinstance(node.elts[0], ast.Constant)
        and node.elts[0].value == first
    ]


def test_readonly_the_source_holds_only_read_verbs():
    reads = {
        "fetch",
        "show",
        "ls-remote",
        "ls-tree",
        "cat-file",
        "merge-base",
        "rev-parse",
        "rev-list",
        "log",
        "status",
        "diff",
        "config",
        "remote",
    }
    git = _lists_starting_with("git")
    assert git
    for node in git:
        assert node.elts[1].value in reads, node.elts[1].value
    for node in _lists_starting_with("gh"):
        consts = [e.value for e in node.elts if isinstance(e, ast.Constant)]
        assert consts[:2] == ["gh", "pr"] and "--repo" in consts
        verb = node.elts[
            2
        ]  # a variable (checked through _gh_json below) or a literal verb
        if isinstance(verb, ast.Constant):
            assert verb.value in {"list", "view"}, verb.value
    subs = {
        call.args[0].value
        for call in ast.walk(TREE)
        if isinstance(call, ast.Call)
        and getattr(call.func, "id", "") == "_gh_json"
        and isinstance(call.args[0], ast.Constant)
    }
    assert subs == {"view", "list"}


WRITE_VERB_TEXT = re.compile(
    r"\bgit\s+(?:-C\s+\S+\s+)?(?:push|commit|add|merge|rebase|reset|checkout|clean|stash|tag|"
    r"branch|rm|mv|apply|cherry-pick|restore|switch|pull|init|clone|update-ref|worktree)\b"
    r"|\bgh\s+(?:api|issue|release|repo)\b"
    r"|\bgh\s+pr\s+(?:create|merge|close|edit|comment|review|ready|reopen)\b"
)


def test_the_source_text_names_no_write_verb_not_even_in_a_comment_or_a_string():
    assert not WRITE_VERB_TEXT.search(SOURCE), WRITE_VERB_TEXT.search(SOURCE)


@pytest.mark.parametrize(
    "line",
    [
        "# git push origin",
        'PUSH = "git push origin"',
        "# git -C x commit -m y",
        "# gh pr merge 5",
        "# gh api -X POST x",
    ],
)
def test_the_text_scan_catches_a_write_verb_written_as_text(line):
    assert WRITE_VERB_TEXT.search(SOURCE + "\n" + line)


def test_git_and_gh_run_in_exactly_one_place():
    runs = [
        n
        for n in ast.walk(TREE)
        if isinstance(n, ast.Call)
        and getattr(n.func, "attr", "") in ("run", "Popen", "check_output")
    ]
    assert len(runs) == 1
    opens = [
        n
        for n in ast.walk(TREE)
        if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "open"
    ]
    for node in opens:  # the one reader opens a file for reading only
        assert len(node.args) == 1 and "mode" not in {k.arg for k in node.keywords}


def test_the_runner_refuses_a_write_verb_and_a_gh_call_without_repo():
    for argv in (
        ["git", "push", "origin"],
        ["git", "commit", "-m", "x"],
        ["git", "config", "user.name", "x"],
        ["git", "remote", "add", "x", "y"],
        ["gh", "pr", "create", "--repo", "a/b"],
        ["gh", "pr", "view", "5"],
        *GENERATOR_REFUSED,
    ):
        with pytest.raises(ValueError):
            rp._run(
                argv
            )  # the real runner, no stub: it refuses before it runs anything


GEN = "scripts/gen_retired_install_data.py"
GENERATOR_ALLOWED = [
    [sys.executable, GEN, "--check", "--tag", "v6.1.0"],
    [sys.executable, GEN, "--check", "--tag", "v5.0.0", "--tag", "v6.1.0"],
    [sys.executable, GEN, "--check", "--tag", "v6.1.0", "--ref", "a" * 40],
]
# Everything that is not exactly the generator form: no --check (it would write the file),
# another script or flag, an interpreter flag that runs a string, a name that is not a release
# tag, a ref that is not a full commit id, or a stray word.
GENERATOR_REFUSED = [
    [sys.executable, GEN, "--tag", "v6.1.0"],
    [sys.executable, GEN, "--check"],
    [sys.executable, GEN, "--check", "--tag"],
    [sys.executable, GEN, "--check", "--tag", "v6.1.0", "--extra"],
    [sys.executable, GEN, "--check", "--tag", "v6.1.0", "--ref", "HEAD"],
    [sys.executable, GEN, "--check", "--tag", "v6.1.0", "--ref", "a" * 40, "x"],
    [sys.executable, GEN, "--check", "--tag", "--check"],
    [sys.executable, GEN, "--check", "--tag", "main"],
    [sys.executable, "scripts/other.py", "--check", "--tag", "v6.1.0"],
    [sys.executable, "-c", "pass"],
    [sys.executable],
    ["python3", GEN, "--check", "--tag", "v6.1.0"],
    ["bash", "-c", "x"],
]


@pytest.mark.parametrize("argv", GENERATOR_ALLOWED)
def test_the_runner_allows_exactly_the_generator_check_form(argv):
    assert rp._allowed(argv)


@pytest.mark.parametrize("argv", GENERATOR_REFUSED)
def test_the_runner_refuses_every_other_non_git_non_gh_command(argv):
    assert not rp._allowed(argv)


def test_the_script_writes_no_file(world, call, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    prep(world)
    call("check", "6.2.0")
    call("check", "6.2.0", "--at", SHA)
    call("propose", "6.2.0")
    assert list(tmp_path.iterdir()) == []


def test_no_next_text_of_the_two_resume_lines_names_the_order_of_the_waves(world, call):
    # the skill is the one author of the order; the script names the next word only
    world.working["pyproject.toml"] = 'version = "6.2.0"\n'
    texts = [call("propose", "6.2.0")[1]]
    prep(world)
    texts.append(call("check", "6.2.0")[1])
    for last in texts:
        text = last.split(" next: ", 1)[1].lower()
        assert not re.search(r"\bstage\b|\bcommit\b|open the pr", text), last


def test_no_string_of_the_script_lists_stage_commit_and_open_the_pr_together():
    for node in ast.walk(TREE):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            text = node.value.lower()
            assert not (
                re.search(r"\bstage\b", text)
                and re.search(r"\bcommit\b", text)
                and "open the pr" in text
            ), node.value
