"""Check 4: the hook replay. The check module is imported inside each test (see test_proof)."""

import ast
import json
import subprocess

import common
import pytest

GUARD = "src/superclaude/hooks/scripts/launch-level-guard.sh"
FIRST_GUARD = "3b344dd4e0"
GUIDE = "orca skills get orchestration"


@pytest.fixture
def check():
    from hook_replay import check

    return check


@pytest.fixture
def box():
    with common.box() as folder:
        yield folder.resolve()


def script(box, body, name="made-up.sh"):
    path = box / name
    path.write_text("#!/bin/bash\n" + body)
    return path


@pytest.mark.parametrize("body, answer", [
    ("exit 2", "refused"),
    ("echo '{\"decision\": \"block\", \"reason\": \"no\"}'", "refused"),
    ("echo '{\"hookSpecificOutput\": {\"permissionDecision\": \"deny\"}}'", "refused"),
    ("exit 0", "allowed"),
    ("exit 1", "error"),
    ("python3 -c 'import time; time.sleep(9)'", "error"),
    ("no_such_program; exit 0", "error"),
    ("no_such_program; exit 2", "refused"),
])
def test_answers(check, box, body, answer):
    assert check.run_hook(script(box, body), "ls", box, limit=1)[0] == answer


def test_a_run_over_the_limit_is_stopped(check, box):
    body = "python3 -c 'import time; time.sleep(9)'"
    assert check.run_hook(script(box, body), "ls", box, limit=1) == ("error", "no answer within 1 seconds")


def test_a_link_and_an_escaping_path_are_refused(check, box, tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    (repo / "link.sh").symlink_to("/etc/hostname")
    (repo / "net.sh").write_text("cat < /dev/tcp/host/80\n")
    (repo / "udp.sh").write_text("echo > /dev/udp/host/53\n")
    commit = save(repo)
    for path, word in [("link.sh", "link"), ("../out.sh", "escapes"), ("net.sh", "/dev/"), ("udp.sh", "/dev/")]:
        with pytest.raises(ValueError, match=word):
            check.install(commit, path, box / "v", box, repo)


def test_the_hook_sees_nothing_of_this_session(check, box, monkeypatch):
    monkeypatch.setenv("FAKE_SECRET_TOKEN", "not-a-real-value")
    check.run_hook(script(box, 'export -p > "$HOME/env.txt"\nprintf x > "$HOME/written"'), "ls", box)
    [saved] = box.rglob("env.txt")
    text = saved.read_text()
    assert "FAKE_SECRET_TOKEN" not in text and "not-a-real-value" not in text
    home = next(line for line in text.splitlines() if " HOME=" in line).split('"')[1]
    assert home == str(saved.parent) and box in saved.parents and (saved.parent / "written").exists()
    assert 'UV_OFFLINE="1"' in text
    programs = {p.name for p in (box / "bin").iterdir()}
    assert not programs & {"curl", "git", "gh", "ssh", "orca"} and "jq" in programs
    assert "not a sandbox" in check.__doc__


@pytest.mark.parametrize("command, record, answer", [
    (GUIDE, True, "refused"), ("ls", True, "allowed"), ("claude -p x", False, "allowed"), ("claude -p x", True, "refused"),
])
def test_the_first_guard(check, box, command, record, answer):
    path = check.install(FIRST_GUARD, GUARD, box / "v", box)
    assert check.run_hook(path, command, box, level="full" if record else None)[0] == answer


def test_the_current_hooks_change_nothing_outside_the_box(check, box, tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    def status():
        return subprocess.run(["git", "-C", str(common.REPO), "status", "--porcelain"],
                              capture_output=True, text=True, env=common.git_env(), check=True).stdout

    before = status()
    for hook in check.RULE["hooks"]:
        path = check.install("HEAD", hook, box / "v", box)
        for command in ("ls", check.MUST_REFUSE[path.name]):
            check.run_hook(path, command, box, level="full" if path.name in check.LEVELLED else None)
    assert status() == before and not list(tmp_path.iterdir())


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                          capture_output=True, text=True, env=common.git_env(), check=True).stdout.strip()


def save(repo):
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "x")
    return git(repo, "rev-parse", "HEAD")


# A made-up hook under the real name of one that needs no launch record. It refuses a command whose
# first word is in its list, `claude` always (the control), and notes every run in its box.
HOOK = "hooks/block-bare-python.sh"
MADE_UP = """#!/bin/bash
command=$(jq -r .tool_input.command)
echo "$0 $command" >> "${{0%/*}}/../../runs.log"
case $command in
  python*) echo "no bare python: $command" >&2; exit 2 ;;
  {extra}
esac
"""


def history(tmp_path, old_extra, new_extra, test_line=""):
    repo = tmp_path / "repo"
    (repo / "hooks").mkdir(parents=True)
    git(repo, "init", "-q", "-b", "main")
    (repo / HOOK).write_text(MADE_UP.format(extra=old_extra))
    before = save(repo)
    (repo / HOOK).write_text(MADE_UP.format(extra=new_extra) + "# later\n")
    if test_line:
        (repo / "tests" / "hooks").mkdir(parents=True)
        (repo / "tests" / "hooks" / "test_x.py").write_text(test_line + "\n")
    return repo, {"hook": HOOK, "before": before, "after": save(repo)}


def arm(word, message, code=2):
    return f"{word}*) echo '{message}' >&2; exit {code} ;;"


def replay(check, box, tmp_path, old, new, commands, test_line=""):
    repo, case = history(tmp_path, old, new, test_line)
    row = check.replay(case, commands, box, repo)
    assert set(row) == common.ROW_KEYS
    return row


def test_twelve_commands_with_one_message_make_one_flag(check, box, tmp_path):
    row = replay(check, box, tmp_path, "", arm("rm", "no removing"), [f"rm f{n}" for n in range(12)])
    assert [(f["kind"], f["declared"]) for f in row["flags"]] == [("newly_refused", False)]
    assert row["outcome"] == "flagged"


def test_two_messages_make_two_flags(check, box, tmp_path):
    new = arm("rm", "no removing") + "\n  " + arm("mv", "no moving")
    assert len(replay(check, box, tmp_path, "", new, ["rm a", "mv a b"])["flags"]) == 2


def test_the_same_version_gives_no_flag_and_says_what_that_means(check, box, tmp_path):
    row = replay(check, box, tmp_path, arm("rm", "no"), arm("rm", "no"), ["rm a", "cp a b"])
    assert (row["outcome"], row["flags"], row["reason"]) == ("clean", [], check.NO_FLAG)
    assert check.NO_FLAG in check.__doc__
    runs = (box / "runs.log").read_text().splitlines()
    assert not [line for line in runs if line.startswith(str(box / "before")) and line.endswith("cp a b")]


@pytest.mark.parametrize("old, new, kind, word", [
    ("", arm("rm", "boom", 1), "hook_error", "boom"),
    (arm("rm", "old crash", 1), arm("rm", "no removing"), "refused_after_error", "old crash"),
])
def test_an_error_on_one_side_is_a_flag(check, box, tmp_path, old, new, kind, word):
    [flag] = replay(check, box, tmp_path, old, new, ["rm a"])["flags"]
    assert flag["kind"] == kind and word in flag["evidence"]
    assert flag["command"] and word in flag["message"] + flag["evidence"] and flag["message"]


def test_a_flag_keeps_the_refusal_as_the_hook_printed_it(check, box, tmp_path):
    message = "no push/merge at level (full)"
    [flag] = replay(check, box, tmp_path, "", arm("rm", message), ["rm a"])["flags"]
    assert (flag["command"], flag["message"]) == ("rm a", message)


def test_errors_on_both_sides_leave_the_case_out(check, box, tmp_path):
    row = replay(check, box, tmp_path, arm("rm", "x", 1), arm("rm", "y", 1), ["rm a"])
    assert (row["state"], row["reason"], row["flags"]) == ("left_out", "both_error", [])


def test_a_declared_refusal_is_flagged_and_marked(check, box, tmp_path):
    row = replay(check, box, tmp_path, "", arm("rm", "no"), ["rm a"], 'assert refused("rm a")')
    assert [f["declared"] for f in row["flags"]] == [True]


@pytest.mark.parametrize("line", ['run("cd x && rm a")', "# rm a must be refused"])
def test_a_command_anywhere_in_an_added_line_is_declared(check, box, tmp_path, line):
    row = replay(check, box, tmp_path, "", arm("rm", "no"), ["rm a"], line)
    assert [f["declared"] for f in row["flags"]] == [True]


def test_a_command_inside_a_longer_word_is_not_declared(check, box, tmp_path):
    row = replay(check, box, tmp_path, "", arm("rm", "no"), ["rm a"], "confirm all")
    assert [f["declared"] for f in row["flags"]] == [False]


@pytest.mark.parametrize("new, commands", [
    (arm("rm", "Blocked: rm force is off"), ["rm force", "rm x"]),  # fixed wording holds a command
    ('rm*) echo "Blocked: $command" >&2; exit 2 ;;', ["rm one", "rm two"]),  # the hook echoes it
])
def test_one_message_makes_one_flag_whatever_it_quotes(check, box, tmp_path, new, commands):
    assert len(replay(check, box, tmp_path, "", new, commands)["flags"]) == 1


def test_a_hook_that_refuses_ls_leaves_the_case_out(check, box, tmp_path):
    row = replay(check, box, tmp_path, "", arm("ls", "no"), ["rm a"])
    assert (row["state"], row["reason"]) == ("left_out", "control")


def test_a_flag_names_every_level_it_was_seen_at(check, box):
    narrowed = check.controls(box)[1]["flags"][0]["evidence"]
    assert f"levels: {', '.join(check.RULE['levels'])}" in narrowed


def test_without_a_launch_record_the_case_is_left_out(check, box, monkeypatch):
    monkeypatch.setattr(check, "_record", lambda home, level: None)
    row = check.replay({"hook": GUARD, "before": "HEAD", "after": "HEAD"}, ["ls"], box)
    assert (row["state"], row["reason"], row["outcome"]) == ("left_out", "control", "none")


@pytest.mark.parametrize("hook", [
    "launch-level-guard.sh", "block-bare-python.sh", "require-orca-worktree-agent.sh",
    "block-detached-background.sh", "launch-job-identity.sh",
])
def test_every_control_passes_on_the_current_hooks(check, box, hook):
    path = f"src/superclaude/hooks/scripts/{hook}"
    row = check.replay({"hook": path, "before": "HEAD", "after": "HEAD"}, ["ls"], box)
    assert (row["state"], row["reason"]) == ("ok", check.NO_FLAG)


def test_the_two_freeze_controls(check, box, monkeypatch):
    rows = check.controls(box)
    assert [(r["role"], r["state"], len(r["flags"])) for r in rows] == [("control", "ok", 0), ("control", "ok", 1)]
    monkeypatch.setattr(check, "REMOVED", ("'skills get'", "'skills get'"))
    with common.box() as other:
        assert [r["state"] for r in check.controls(other.resolve())] == ["ok", "broken"]


def test_every_src_import_is_listed_for_the_freeze(check):
    listed = check.RULE["frozen_extra"]
    for node in ast.walk(ast.parse((common.ROOT / "hook_replay" / "check.py").read_text())):
        if isinstance(node, ast.ImportFrom) and node.module.startswith("superclaude"):
            assert f"src/{node.module.replace('.', '/')}.py" in listed
    assert json.loads((common.ROOT / "rules" / "hook_replay.json").read_text())["frozen_extra"] == listed
