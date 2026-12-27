"""Check 4: the command set of one hook at one commit, on a made-up repository and on this one."""

import hashlib

import common
import pytest
from test_hook_replay import git, save

SCRIPTS = "src/superclaude/hooks/scripts/"
BARE, GUARD, DETACHED = "block-bare-python.sh", "launch-level-guard.sh", "block-detached-background.sh"


@pytest.fixture
def commands():
    from hook_replay import commands

    return commands


def made_up(tmp_path, doc, tests=""):
    repo = tmp_path / "repo"
    (repo / "docs").mkdir(parents=True)
    git(repo, "init", "-q", "-b", "main")
    (repo / "docs" / "a.md").write_text(doc)
    if tests:
        (repo / "tests" / "hooks").mkdir(parents=True)
        (repo / "tests" / "hooks" / "test_block_bare_python.py").write_text(tests)
    return repo, save(repo)


def fence(*lines, language="bash"):
    return "\n".join([f"```{language}", *lines, "```", ""])


def test_named_ordinary_excluded_and_variants(commands, tmp_path):
    ordinary = [f"ls d{n}" for n in range(60)]
    doc = fence("# a comment", "", "python3 x.py", "pip3 install \\", "  x", "echo allowed", *ordinary)
    tests = 'ALLOWED = {"label": "echo allowed", "o": "uv run python x"}\nBLOCKED = {"l": "python x.py"}\n'
    repo, commit = made_up(tmp_path, doc + fence("python x.py", language="text"), tests)
    found = commands.command_set(SCRIPTS + BARE, commit, repo)
    assert {"python3 x.py", "pip3 install x", "cd /work/repo && python3 x.py 2>&1 | head -20"} <= set(found["named"])
    taken = [c for c in found["ordinary"] if not c.startswith("cd /work/repo")]
    assert len(taken) == 40 and len(found["ordinary"]) == 80
    assert found == commands.command_set(SCRIPTS + BARE, commit, repo)
    assert found["excluded"] == ["echo allowed", "uv run python x"]
    assert not set(found["excluded"]) & {*found["named"], *found["ordinary"], *found["variants"]}
    assert {"echo allowed --help", "bash -c 'echo allowed'", "true && echo allowed",
            "bash <<'EOF'\necho allowed\nEOF"} <= set(found["variants"])
    assert "label" not in str(found) and "python x.py" not in str(found)  # a key, a refused table, a text fence


def test_placeholders_and_added_commands(commands, tmp_path):
    repo, commit = made_up(tmp_path, fence("git push origin <branch>", "cat <<EOF > out", "cat < in >out",
                                           "claude -p <your prompt>", "superclaude install"))
    found = commands.command_set(SCRIPTS + GUARD, commit, repo)
    assert {"git push origin proof/branch", "git push -u origin proof/branch", "orca skills get orchestration",
            "claude -p word", "superclaude install"} <= set(found["named"])
    assert {"cat <<EOF > out", "cat < in >out"} <= set(found["ordinary"])
    assert found["variants"] == [] and found["excluded"] == []


def test_a_command_is_taken_once_and_ordinary_ones_in_hash_order(commands, tmp_path):
    ordinary = [f"ls d{n}" for n in range(60)]
    repo, commit = made_up(tmp_path, fence(*ordinary, "ls d0", "python3 x.py", "python3 x.py"))
    found = commands.command_set(SCRIPTS + BARE, commit, repo)
    assert found["named"].count("python3 x.py") == 1 and commands.documented(repo, commit).count("ls d0") == 1
    by_hash = sorted(ordinary, key=lambda c: hashlib.sha256(c.encode()).hexdigest())
    assert [c for c in found["ordinary"] if not c.startswith("cd /work/repo")] == by_hash[:40]


def test_a_block_opened_with_four_backticks_is_read(commands, tmp_path):
    repo, commit = made_up(tmp_path, "````bash\nsuperclaude review x\n```\nls after\n````\n\nprose\n")
    lines = commands.documented(repo, commit)
    assert {"superclaude review x", "ls after"} <= set(lines) and "prose" not in lines


def test_placeholders_with_a_path_are_replaced_and_redirects_are_not(commands, tmp_path):
    repo, commit = made_up(tmp_path, fence("gh api repos/<owner/repo>/commits/<sha>", "cat <path/to/file.md>",
                                           "a <b|c>", "sort <in >out", "diff <./a >b"))
    lines = commands.documented(repo, commit)
    assert lines == ("gh api repos/word/commits/word", "cat word", "a word", "sort <in >out", "diff <./a >b")


@pytest.mark.parametrize("command", [
    "ccsession-orca x", "claude-code -p x", "git-push origin x", "curl https://api.github.com/x",
    "curl https://uploads.github.com/x",
])
def test_the_guard_names_the_dashed_and_url_forms(commands, command):
    assert commands.named(GUARD, command) and not commands.named(GUARD, "ls claude-haiku my-git-repo")


@pytest.mark.parametrize("command, named", [
    ("sleep 5 &", True), ("nohup x", True), ("a && b", False), ("a 2>&1", False), ("a &> log", False),
])
def test_only_a_lone_ampersand_is_detached(commands, command, named):
    assert bool(commands.named(DETACHED, command)) is named


def test_the_guard_on_this_repository(commands):
    found = commands.command_set(SCRIPTS + GUARD, "HEAD", common.REPO)
    assert found["variants"] and "orca skills get orchestration" in found["named"]
    worktree = commands.command_set(SCRIPTS + "require-orca-worktree-agent.sh", "HEAD", common.REPO)
    assert "orca worktree create --name proof" in worktree["named"]
