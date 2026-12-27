"""Check 4: the case list, the branch record and a creation, on made-up repositories and today's hooks."""
# ruff: noqa: F811 (the fixtures of test_hook_replay are imported by name)

import json

import common
import pytest
from test_hook_replay import GUARD, HOOK, MADE_UP, box, check, git, save, script  # noqa: F401

BRANCH_PUSH = "git push origin proof/branch"
NAMES = ["launch-level-guard.sh", "block-bare-python.sh", "require-orca-worktree-agent.sh",
         "block-detached-background.sh", "launch-job-identity.sh"]


def made_up(tmp_path):
    repo = tmp_path / "repo"
    (repo / "hooks").mkdir(parents=True)
    git(repo, "init", "-q", "-b", "main")
    (repo / "README").write_text("x")
    save(repo)
    (repo / HOOK).write_text(MADE_UP.format(extra=""))
    created = save(repo)
    (repo / HOOK).write_text(MADE_UP.format(extra="") + "# later\n")
    changed = save(repo)
    (repo / "README").write_text("y")
    save(repo)
    (repo / HOOK).chmod(0o755)
    save(repo)
    return repo, created, changed


def test_cases_list_changes_and_keep_the_creation_for_the_pilot(check, box, tmp_path, monkeypatch):
    repo, created, changed = made_up(tmp_path)
    listed = check.cases(repo, {"base_commit": "HEAD", "since": "2000-01-01", "hooks": [HOOK]})
    name = "block-bare-python.sh"
    assert listed == {"scored": [f"{name}@{changed}"], "pilot": [f"{name}@{created}"], "reserve": []}
    monkeypatch.setitem(check.RULE, "hooks", [HOOK])
    for role, ident in [("scored", listed["scored"][0]), ("pilot", listed["pilot"][0])]:
        with common.box() as other:
            assert check.screen(ident, other.resolve(), repo) is None
            row = check.run(ident, other.resolve(), repo)
        assert (row["case"], row["role"], row["state"]) == (ident, role, "ok")


ONE_LINE = """#!/bin/bash
command=$(jq -r .tool_input.command)
record="$HOME/.claude/state/launch-level/sessions/proof-session"
mapfile -t lines < "$record"
echo "$command ${#lines[@]}" >> "${0%/*}/seen.log"
[[ $command == claude* || ${#lines[@]} -gt 1 ]] && exit 2
exit 0
"""


def test_a_hook_that_takes_one_line_records_only_skips_the_branch_level(check, box):
    path = script(box, ONE_LINE, "launch-level-guard.sh")
    assert check._compare(path, path, GUARD, ["rm a"], box, "") == ([], "")
    seen = (box / "seen.log").read_text().splitlines()
    assert [line for line in seen if line.startswith("rm a")] and "rm a 2" not in seen


def test_a_hook_that_calls_the_branch_record_invalid_skips_the_branch_level(check, box):
    """The first guard does this: `ls` passes, and everything else gets the strictest level."""
    body = ONE_LINE.replace("&& exit 2", '&& { echo "Note: the launch record was invalid" >&2; exit 2; }')
    body = body.replace("command == claude* || ${#lines[@]} -gt 1", "command != ls")
    path = script(box, body, "launch-level-guard.sh")
    (box / "earlier").mkdir()
    earlier = script(box / "earlier", "exit 0\n", "launch-level-guard.sh")
    flags, left_out = check._compare(earlier, path, GUARD, ["rm a"], box, "", True)
    assert not left_out and check.BRANCH not in flags[0]["evidence"]


def test_a_refused_push_of_the_recorded_branch_is_flagged(check, box):
    today = check.install("HEAD", GUARD, box / "today", box)
    assert check.run_hook(today, BRANCH_PUSH, box, check.BRANCH)[0] == "allowed"
    wrapper = box / "refusing" / "launch-level-guard.sh"
    wrapper.parent.mkdir()
    wrapper.write_text('#!/bin/bash\ninput=$(cat)\ncase $input in *"git push"*) echo "no push" >&2; exit 2 ;; esac\n'
                       f'printf %s "$input" | bash "{today}"\n')
    flags, left_out = check._compare(today, wrapper, GUARD, [BRANCH_PUSH], box, "")
    assert not left_out and check.BRANCH in next(f for f in flags if f["kind"] == "newly_refused")["evidence"]


@pytest.mark.parametrize("name", NAMES)
def test_the_command_set_reaches_a_refusal(check, box, name):
    from hook_replay.commands import command_set

    hook = f"src/superclaude/hooks/scripts/{name}"
    found = command_set(hook, "HEAD")
    path = check.install("HEAD", hook, box / "v", box)
    level = "full" if name in check.LEVELLED else None
    assert any(check.run_hook(path, command, box, level)[0] == "refused"
               for command in found["named"] + found["variants"])


def test_prepare_writes_the_listed_cases_once(tmp_path, monkeypatch):
    import proof

    root = common.ROOT
    target = root / "hook_replay" / "cases.json"
    written = []
    monkeypatch.setattr(type(target), "write_text", lambda path, text, **_: written.append((path, text)))
    monkeypatch.setattr(type(target), "exists", lambda path: bool(written))
    proof.prepare("hook_replay", root)
    [(path, text)] = written
    listed = json.loads(text)
    assert path == target and len(listed["pilot"]) == 5 and listed["scored"] and not listed["replaced"]
    with pytest.raises(ValueError, match="already prepared"):
        proof.prepare("hook_replay", root)
