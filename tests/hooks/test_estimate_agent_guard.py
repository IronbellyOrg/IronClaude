"""Behavioral tests for estimate-agent-guard.sh (issue 721, FR-42 and FR-43).

The hook is the PreToolUse(Read|Grep|Glob|Write) guard declared in the frontmatter
of the `issue-estimator` agent. Each case runs the real script with a JSON payload
on stdin, like tests/hooks/test_block_bare_python.py, against a fixture repository
and a pointer file `.dev/estimate-active-run.json` under tmp_path. The field names
of the tool input (`file_path` for Read and Write, `path` and `pattern` for Grep
and Glob) are the ones of the Claude Code hooks reference read on 2026-12-01.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

HOOK = (
    Path(__file__).resolve().parents[2]
    / "src"
    / "superclaude"
    / "hooks"
    / "scripts"
    / "estimate-agent-guard.sh"
)
BASH = shutil.which("bash") or "/bin/bash"
RUN_ID = "20261201T010203Z-a1b2c3"


class Box:
    """A fixture repository with an active estimate run."""

    def __init__(self, base: Path):
        self.base = base
        self.repo = base / "repo"
        self.run = self.repo / ".dev" / "issues" / "721" / "estimate" / RUN_ID
        self.input = self.run / "input.md"
        self.output = self.run / "output.md"
        self.defs = base / "skill" / "refs" / "estimate.md"
        self.outside = base / "outside" / "secret.txt"
        for folder in (
            self.run,
            self.defs.parent,
            self.outside.parent,
            self.repo / "src" / "sub",
            self.repo / ".claude",
            self.repo / ".git",
        ):
            folder.mkdir(parents=True, exist_ok=True)
        self.input.write_text("# facts\n")
        self.defs.write_text("# definitions\n")
        self.outside.write_text("secret\n")
        (self.repo / "src" / "mod.py").write_text("x = 1\n")
        (self.repo / "src" / "sub" / "deep.py").write_text("y = 2\n")
        (self.repo / ".dev" / "policy.json").write_text("{}\n")
        (self.repo / ".claude" / "settings.json").write_text("{}\n")
        (self.repo / ".git" / "config").write_text("[core]\n")
        # secrets and links out of the allowlist sit in their own folder, so a Grep over
        # `src` (every output mode is scanned) stays allowed
        self.risky = self.repo / "risky"
        self.risky.mkdir()
        (self.risky / ".env").write_text("TOKEN=1\n")
        (self.risky / "cert.pem").write_text("pem\n")
        (self.risky / "id.key").write_text("key\n")
        (self.risky / "link.txt").symlink_to(self.outside)
        (self.risky / "plain-name.txt").symlink_to(self.risky / ".env")
        self.write_pointer()

    def write_pointer(self, **changes):
        record = {
            "run_id": RUN_ID,
            "input": str(self.input),
            "output": str(self.output),
            "definitions": str(self.defs),
            "root": str(self.repo),
        }
        record.update(changes)
        pointer = self.repo / ".dev" / "estimate-active-run.json"
        pointer.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")

    def run_hook(self, tool, tool_input, cwd=None, env_path=None, stdin=None):
        payload = {
            "hook_event_name": "PreToolUse",
            "tool_name": tool,
            "tool_input": tool_input,
            "cwd": str(cwd if cwd is not None else self.repo),
        }
        data = stdin if stdin is not None else json.dumps(payload).encode()
        env = os.environ.copy()
        env["HOME"] = str(self.base / "home")
        if env_path is not None:
            env["PATH"] = env_path
        return subprocess.run(
            [BASH, str(HOOK)], input=data, capture_output=True, env=env, timeout=10
        )


@pytest.fixture
def box(tmp_path):
    return Box(tmp_path)


def _allowed(result):
    assert result.returncode == 0, result.stderr.decode()
    assert result.stderr == b""


def _refused(result, rule):
    assert result.returncode == 2, (result.returncode, result.stderr.decode())
    lines = result.stderr.decode().splitlines()
    assert len(lines) == 1
    assert lines[0].startswith("ESTIMATE GUARD BLOCK (" + rule + ")"), lines[0]


# --- allowed calls --------------------------------------------------------------


def test_read_of_the_run_input_is_allowed(box):
    _allowed(box.run_hook("Read", {"file_path": str(box.input)}))


def test_read_of_the_definitions_file_is_allowed(box):
    _allowed(box.run_hook("Read", {"file_path": str(box.defs)}))


def test_read_of_a_code_file_under_the_root_is_allowed(box):
    _allowed(box.run_hook("Read", {"file_path": str(box.repo / "src" / "mod.py")}))


def test_grep_and_glob_over_a_code_folder_are_allowed(box):
    src = str(box.repo / "src")
    _allowed(box.run_hook("Grep", {"pattern": "def main", "path": src}))
    _allowed(box.run_hook("Glob", {"pattern": "**/*.py", "path": src}))


def test_grep_that_prints_lines_is_refused_over_a_folder_holding_a_secret(box):
    # risky/ holds .env, cert.pem, id.key and a link to .env; `glob: *.key` or no glob at
    # all, the matching lines of those files would reach the agent
    risky = str(box.risky)
    for tool_input in (
        {"pattern": "x", "path": risky, "output_mode": "content"},
        {"pattern": "x", "path": risky, "output_mode": "content", "glob": "*.key"},
        {"pattern": ".", "path": "risky", "output_mode": "content"},
    ):
        _refused(box.run_hook("Grep", tool_input), "secret-in-tree")


def test_grep_that_prints_lines_is_refused_over_a_folder_holding_a_secret_link(box):
    folder = box.risky / "links"
    folder.mkdir()
    (folder / "plain-name.txt").symlink_to(box.risky / ".env")
    _refused(
        box.run_hook(
            "Grep", {"pattern": "x", "path": str(folder), "output_mode": "content"}
        ),
        "secret-in-tree",
    )


def test_grep_that_prints_lines_is_allowed_where_no_secret_is_below(box):
    sub = str(box.repo / "src" / "sub")
    _allowed(
        box.run_hook("Grep", {"pattern": "y", "path": sub, "output_mode": "content"})
    )
    file = str(box.repo / "src" / "mod.py")
    _allowed(
        box.run_hook("Grep", {"pattern": "x", "path": file, "output_mode": "content"})
    )


def test_grep_in_every_output_mode_is_refused_over_a_secret_folder_and_glob_stays_allowed(
    box,
):
    # a count or a list of matching files is an oracle for the content of a secret file
    risky = str(box.risky)
    for mode in ("files_with_matches", "count", "content"):
        _refused(
            box.run_hook(
                "Grep", {"pattern": "^TOKEN=1", "path": risky, "output_mode": mode}
            ),
            "secret-in-tree",
        )
    _refused(box.run_hook("Grep", {"pattern": "x", "path": risky}), "secret-in-tree")
    _allowed(box.run_hook("Glob", {"pattern": "**/*.key", "path": risky}))
    # the same modes stay allowed over a folder with no secret below it
    src = str(box.repo / "src")
    for mode in ("files_with_matches", "count", "content"):
        _allowed(
            box.run_hook("Grep", {"pattern": "x", "path": src, "output_mode": mode})
        )


def test_a_chain_of_two_links_to_a_credential_file_is_refused_in_every_mode(box):
    # alias.json -> relay.json -> .docker/config.json; the second link is outside the
    # searched folder, so only the final target tells where alias.json leads
    target = box.repo / "deploy" / ".docker" / "config.json"
    target.parent.mkdir(parents=True)
    target.write_text("x\n")
    relay = box.repo / "relay.json"
    relay.symlink_to(target)
    folder = box.repo / "chain"
    folder.mkdir()
    (folder / "alias.json").symlink_to(relay)
    for mode in ("content", "count", "files_with_matches"):
        _refused(
            box.run_hook(
                "Grep", {"pattern": "x", "path": str(folder), "output_mode": mode}
            ),
            "secret-in-tree",
        )
    _refused(
        box.run_hook("Read", {"file_path": str(folder / "alias.json")}), "secret-dir"
    )


def test_a_chain_of_links_that_ends_outside_the_allowlist_is_refused(box):
    relay = box.repo / "relay2.txt"
    relay.symlink_to(box.outside)
    folder = box.repo / "chain2"
    folder.mkdir()
    (folder / "alias.txt").symlink_to(relay)
    for mode in ("content", "count", "files_with_matches"):
        _refused(
            box.run_hook(
                "Grep", {"pattern": "s", "path": str(folder), "output_mode": mode}
            ),
            "link-outside-allowlist",
        )
    # a link that stays inside the allowlist is fine
    inner = box.repo / "chain3"
    inner.mkdir()
    (inner / "to-mod.py").symlink_to(box.repo / "src" / "mod.py")
    _allowed(
        box.run_hook(
            "Grep", {"pattern": "x", "path": str(inner), "output_mode": "count"}
        )
    )


def test_relative_path_is_resolved_against_cwd(box):
    _allowed(box.run_hook("Grep", {"pattern": "x", "path": "src"}))
    _allowed(box.run_hook("Read", {"file_path": "mod.py"}, cwd=box.repo / "src"))


def test_pointer_is_found_in_a_parent_of_cwd(box):
    sub = box.repo / "src" / "sub"
    _allowed(box.run_hook("Read", {"file_path": str(sub / "deep.py")}, cwd=sub))


def test_write_to_the_run_output_is_allowed(box):
    _allowed(box.run_hook("Write", {"file_path": str(box.output), "content": "x"}))


def test_write_to_the_output_through_dotdot_is_allowed(box):
    spelled = str(box.run / "sub" / ".." / "output.md")
    (box.run / "sub").mkdir()
    _allowed(box.run_hook("Write", {"file_path": spelled, "content": "x"}))


def test_read_of_the_run_output_is_allowed(box):
    # issue 1796: the read-before-overwrite check refuses a second Write of output.md
    # until the agent has Read it, so the guard must let the Read tool open that file
    box.output.write_text("placeholder\n")
    _allowed(box.run_hook("Read", {"file_path": str(box.output)}))
    (box.run / "sub").mkdir()
    spelled = str(box.run / "sub" / ".." / "output.md")
    _allowed(box.run_hook("Read", {"file_path": spelled}))
    lines = (box.run / "guard.log").read_text().splitlines()
    assert lines[0].split(" ")[1:] == ["Read", "allow", str(box.output), "ok"]


def test_read_of_the_run_output_opens_nothing_else(box):
    # the exception is the Read tool on the output path only
    box.output.write_text("placeholder\n")
    other = box.run / "other.md"
    other.write_text("another file of the run\n")
    for path in (
        other,
        box.repo / ".dev" / "policy.json",
        box.repo / ".dev" / "estimate-active-run.json",
    ):
        _refused(box.run_hook("Read", {"file_path": str(path)}), "outside-allowlist")
    output = str(box.output)
    _refused(
        box.run_hook("Grep", {"pattern": "x", "path": output}), "outside-allowlist"
    )
    _refused(
        box.run_hook("Glob", {"pattern": "*", "path": output}), "outside-allowlist"
    )
    _refused(
        box.run_hook("Grep", {"pattern": "x", "path": str(box.run)}),
        "outside-allowlist",
    )


@pytest.mark.parametrize("case", ["settings", "policy", "run-folder", "pointer"])
def test_read_of_a_linked_run_output_is_refused(box, case):
    # the exception must not open what a link at the output path points to
    if case == "settings":
        box.output.symlink_to(box.repo / ".claude" / "settings.json")
    elif case == "policy":
        box.output.symlink_to(box.repo / ".dev" / "policy.json")
    elif case == "run-folder":
        box.run.rename(box.run.with_name("moved"))
        (box.repo / ".claude" / "output.md").write_text("{}\n")
        box.run.symlink_to(box.repo / ".claude")
    else:  # the pointer names the output file through a link above the repository
        box.output.write_text("placeholder\n")
        alias = box.base / "alias"
        alias.symlink_to(box.base)
        box.write_pointer(output=str(alias / box.output.relative_to(box.base)))
    _refused(box.run_hook("Read", {"file_path": str(box.output)}), "outside-allowlist")


def test_read_of_a_hard_linked_run_output_is_refused(box):
    # a second name of another file: no link to follow, so only the link count shows it
    _refused(box.run_hook("Read", {"file_path": str(box.output)}), "outside-allowlist")
    os.link(box.repo / ".claude" / "settings.json", box.output)
    _refused(box.run_hook("Read", {"file_path": str(box.output)}), "outside-allowlist")


def test_read_of_the_run_output_named_by_a_relative_pointer_path_is_allowed(box):
    box.output.write_text("placeholder\n")
    box.write_pointer(output=str(box.output.relative_to(box.repo)))
    _allowed(box.run_hook("Read", {"file_path": str(box.output)}))


READ_OUTPUT_EXCEPTION = """\
if [ "$TOOL" = "Read" ] && [ "$RESOLVED" = "$R_OUTPUT" ] && [ "$L_OUTPUT" = "$R_OUTPUT" ] &&
    [ "$(dirname -- "$RESOLVED")" = "$(dirname -- "$R_INPUT")" ] &&
    [ "$(stat -c %h -- "$RESOLVED" 2>/dev/null)" = 1 ]; then
    allow
fi
"""


def test_a_placeholder_written_first_can_be_replaced_by_the_finished_pieces(
    box, tmp_path
):
    # issue 1796, replayed against the three source scripts with one fake HOME and one
    # session: the guard, the read-before-overwrite check and the read recorder. Without
    # the guard's Read exception for output.md the sequence stops at the Read step with
    # `outside-allowlist` (shown at the end with a scratch copy of the guard, never
    # committed), and the placeholder can never be replaced.
    scripts = HOOK.parent
    home = box.base / "home"
    env = {**os.environ, "HOME": str(home)}

    def hook(script, tool):
        payload = {
            "session_id": "estimate-1796",
            "tool_name": tool,
            "tool_input": {"file_path": str(box.output)},
            "cwd": str(box.repo),
        }
        return subprocess.run(
            [BASH, str(script)],
            input=json.dumps(payload).encode(),
            capture_output=True,
            env=env,
            timeout=10,
        )

    check = scripts / "freshness-pre-edit.sh"
    # 1. first Write: the file does not exist, so both hooks allow it
    _allowed(hook(HOOK, "Write"))
    assert hook(check, "Write").returncode == 0
    box.output.write_text("placeholder\n")
    # 2. second Write: the guard allows it, the check refuses an unread existing file
    _allowed(hook(HOOK, "Write"))
    blocked = hook(check, "Write")
    assert blocked.returncode == 2
    assert b"You have not Read" in blocked.stderr
    # 3. the Read of output.md is allowed by the guard and recorded
    _allowed(hook(HOOK, "Read"))
    assert hook(scripts / "freshness-post-read.sh", "Read").returncode == 0
    # 4. the second Write now passes both, and the finished pieces replace the stub
    _allowed(hook(HOOK, "Write"))
    assert hook(check, "Write").returncode == 0
    pieces = (
        "- p1 | code | 1.5 hours | src/mod.py | Change the module\n- Total: 1.5 hours\n"
    )
    box.output.write_text(pieces)
    assert box.output.read_text() == pieces

    # the same Read against the guard without the exception is refused
    source = HOOK.read_text()
    assert source.count(READ_OUTPUT_EXCEPTION) == 1
    scratch = tmp_path / "guard-without-the-exception.sh"
    scratch.write_text(source.replace(READ_OUTPUT_EXCEPTION, ""))
    _refused(hook(scratch, "Read"), "outside-allowlist")


@pytest.mark.parametrize("tool", ["Bash", "Edit", "WebFetch", "mcp__x__y"])
def test_other_tools_are_allowed(box, tool):
    _allowed(box.run_hook(tool, {"file_path": "/etc/passwd", "command": "ls"}))


# --- refused reads --------------------------------------------------------------


def test_read_outside_the_allowlist_is_refused(box):
    _refused(box.run_hook("Read", {"file_path": str(box.outside)}), "outside-allowlist")
    _refused(box.run_hook("Read", {"file_path": "/etc/passwd"}), "outside-allowlist")


def test_read_under_dev_other_than_the_input_is_refused(box):
    policy = box.repo / ".dev" / "policy.json"
    _refused(box.run_hook("Read", {"file_path": str(policy)}), "outside-allowlist")
    other = box.run / "other.md"
    other.write_text("another file of the run\n")
    _refused(box.run_hook("Read", {"file_path": str(other)}), "outside-allowlist")
    pointer = box.repo / ".dev" / "estimate-active-run.json"
    _refused(box.run_hook("Read", {"file_path": str(pointer)}), "outside-allowlist")
    _refused(
        box.run_hook("Grep", {"pattern": "x", "path": str(box.run)}),
        "outside-allowlist",
    )


def test_read_under_claude_and_git_is_refused(box):
    for rel in (".claude/settings.json", ".git/config"):
        result = box.run_hook("Read", {"file_path": str(box.repo / rel)})
        _refused(result, "outside-allowlist")


def test_read_of_the_root_folder_itself_is_refused(box):
    _refused(
        box.run_hook("Grep", {"pattern": "x", "path": str(box.repo)}), "root-folder"
    )
    _refused(
        box.run_hook("Glob", {"pattern": "*.py", "path": str(box.repo)}), "root-folder"
    )


@pytest.mark.parametrize("tool_input", [{}, {"file_path": ""}, {"offset": 3}])
def test_read_with_no_path_is_refused(box, tool_input):
    _refused(box.run_hook("Read", tool_input), "no-path")


@pytest.mark.parametrize("tool", ["Grep", "Glob"])
@pytest.mark.parametrize("path", [None, ""])
def test_grep_and_glob_with_no_path_are_refused(box, tool, path):
    tool_input = {"pattern": "main"} if path is None else {"pattern": "m", "path": path}
    _refused(box.run_hook(tool, tool_input), "no-path")


@pytest.mark.parametrize("tool", ["Grep", "Glob"])
@pytest.mark.parametrize("pattern", ["../x", "src/../../x", "a/..", "**/../*.py"])
def test_pattern_with_dotdot_is_refused(box, tool, pattern):
    src = str(box.repo / "src")
    _refused(box.run_hook(tool, {"pattern": pattern, "path": src}), "pattern-dotdot")


@pytest.mark.parametrize("pattern", ["/etc/*", "/", "~/.ssh/*", "~"])
def test_glob_pattern_absolute_or_tilde_is_refused(box, pattern):
    src = str(box.repo / "src")
    result = box.run_hook("Glob", {"pattern": pattern, "path": src})
    _refused(result, "glob-pattern-absolute")


def test_absolute_grep_pattern_is_not_a_path(box):
    # A Grep pattern is a regular expression, so only a Glob pattern is a path.
    src = str(box.repo / "src")
    _allowed(box.run_hook("Grep", {"pattern": "/etc/passwd", "path": src}))


def test_symlink_out_of_the_allowlist_is_refused(box):
    link = box.risky / "link.txt"
    assert link.is_symlink()
    _refused(box.run_hook("Read", {"file_path": str(link)}), "outside-allowlist")


def test_symlink_folder_out_of_the_allowlist_is_refused(box):
    folder = box.repo / "src" / "outfolder"
    folder.symlink_to(box.outside.parent)
    _refused(
        box.run_hook("Read", {"file_path": str(folder / "secret.txt")}),
        "outside-allowlist",
    )
    _refused(
        box.run_hook("Grep", {"pattern": "s", "path": str(folder)}), "outside-allowlist"
    )


def test_symlink_into_dev_is_refused(box):
    link = box.repo / "src" / "to-policy.json"
    link.symlink_to(box.repo / ".dev" / "policy.json")
    _refused(box.run_hook("Read", {"file_path": str(link)}), "outside-allowlist")


@pytest.mark.parametrize("name", [".env", "cert.pem", "id.key"])
def test_secret_looking_names_are_refused(box, name):
    path = box.repo / "src" / name
    _refused(box.run_hook("Read", {"file_path": str(path)}), "secret-name")
    _refused(box.run_hook("Grep", {"pattern": "x", "path": str(path)}), "secret-name")


MORE_SECRET_NAMES = [
    ".npmrc",
    ".netrc",
    "_netrc",
    ".pypirc",
    ".git-credentials",
    ".htpasswd",
    "id_rsa",
    "id_rsa.pub",
    "id_dsa",
    "id_ecdsa",
    "id_ed25519",
    "a.p12",
    "a.pfx",
    "a.keystore",
    "a.jks",
    "x.secret",
    "x.secrets",
    "credentials",
    "credentials.json",
    "secrets.yml",
    # case variants
    "Credentials.JSON",
    ".NPMRC",
    "ID_RSA",
    "CERT.PEM",
    "A.Key",
    ".Env.Local",
    ".dockercfg",
    "kubeconfig",
    "kubeconfig-prod.yaml",
    "vault.kdbx",
    "terraform.tfstate",
    "prod.tfvars",
    ".vault-token",
]

CREDENTIAL_FILES = [
    ".docker/config.json",
    ".kube/config",
    ".aws/config",
    ".ssh/config",
    ".ssh/known_hosts",
    ".gnupg/pubring.kbx",
    ".config/gh/hosts.yml",
    ".config/gcloud/application_default.json",
    ".azure/accessTokens.json",
    ".Docker/Config.JSON",  # case variant
]


@pytest.mark.parametrize("rel", CREDENTIAL_FILES)
def test_a_file_inside_a_credential_folder_is_refused_whatever_its_name(box, rel):
    path = box.repo / "src" / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("x\n")
    _refused(box.run_hook("Read", {"file_path": str(path)}), "secret-dir")
    _refused(box.run_hook("Grep", {"pattern": "x", "path": str(path)}), "secret-dir")
    _refused(
        box.run_hook("Glob", {"pattern": "*", "path": str(path.parent)}), "secret-dir"
    )
    # a content-mode search over the folder above would print its lines
    top = box.repo / "src" / rel.split("/")[0]
    nested = "/" in rel.removeprefix(".config/") and rel.startswith(".config/")
    _refused(
        box.run_hook(
            "Grep", {"pattern": "x", "path": str(top), "output_mode": "content"}
        ),
        "secret-in-tree" if nested else "secret-dir",
    )


def test_a_content_search_over_a_folder_that_holds_a_credential_folder_is_refused(box):
    folder = box.repo / "deploy"
    (folder / ".kube").mkdir(parents=True)
    (folder / ".kube" / "config").write_text("x\n")
    (folder / "main.py").write_text("x = 1\n")
    _refused(
        box.run_hook(
            "Grep", {"pattern": "x", "path": str(folder), "output_mode": "content"}
        ),
        "secret-in-tree",
    )
    # a link to a credential folder counts too
    links = box.repo / "linked"
    links.mkdir()
    (links / "k").symlink_to(folder / ".kube")
    _refused(
        box.run_hook(
            "Grep", {"pattern": "x", "path": str(links), "output_mode": "content"}
        ),
        "secret-in-tree",
    )
    # every Grep mode is refused, Glob (names only) is not
    _refused(
        box.run_hook("Grep", {"pattern": "x", "path": str(folder)}), "secret-in-tree"
    )
    _allowed(box.run_hook("Glob", {"pattern": "*", "path": str(folder)}))


@pytest.mark.parametrize(
    "rel", [".docker/config.json", ".config/gh/hosts.yml", ".kube/config"]
)
@pytest.mark.parametrize("relative", [False, True])
def test_a_plain_named_link_to_a_file_under_a_credential_folder_is_found(
    box, rel, relative
):
    target = box.repo / "deploy" / rel
    target.parent.mkdir(parents=True)
    target.write_text("x\n")
    folder = box.repo / "linked-file"
    folder.mkdir()
    link = folder / "alias.json"
    link.symlink_to(os.path.relpath(target, folder) if relative else target)
    _refused(
        box.run_hook(
            "Grep", {"pattern": "x", "path": str(folder), "output_mode": "content"}
        ),
        "secret-in-tree",
    )
    _refused(
        box.run_hook("Grep", {"pattern": "x", "path": str(folder)}), "secret-in-tree"
    )


def test_a_folder_named_like_a_credential_folder_but_not_equal_stays_readable(box):
    path = box.repo / "src" / "docker-notes" / "config.json"
    path.parent.mkdir()
    path.write_text("x\n")
    _allowed(box.run_hook("Read", {"file_path": str(path)}))


@pytest.mark.parametrize("name", MORE_SECRET_NAMES)
def test_other_credential_names_and_case_variants_are_refused(box, name):
    folder = box.repo / "cred"
    folder.mkdir(exist_ok=True)
    path = folder / name
    path.write_text("x\n")
    _refused(box.run_hook("Read", {"file_path": str(path)}), "secret-name")
    _refused(box.run_hook("Grep", {"pattern": "x", "path": str(path)}), "secret-name")
    # a content-mode search over the folder would print its lines
    _refused(
        box.run_hook(
            "Grep", {"pattern": "x", "path": str(folder), "output_mode": "content"}
        ),
        "secret-in-tree",
    )
    # a name-only or count search is an oracle for the content, so it is refused too;
    # Glob returns names only and stays allowed
    for mode in ("files_with_matches", "count"):
        _refused(
            box.run_hook(
                "Grep", {"pattern": "x", "path": str(folder), "output_mode": mode}
            ),
            "secret-in-tree",
        )
    _allowed(box.run_hook("Glob", {"pattern": "*", "path": str(folder)}))


def test_a_plain_name_link_to_another_credential_file_is_found_in_the_tree(box):
    folder = box.repo / "links2"
    folder.mkdir()
    target = box.repo / "cred2" / ".npmrc"
    target.parent.mkdir()
    target.write_text("x\n")
    (folder / "plain.txt").symlink_to(target)
    _refused(
        box.run_hook(
            "Grep", {"pattern": "x", "path": str(folder), "output_mode": "content"}
        ),
        "secret-in-tree",
    )


def test_ordinary_code_files_with_credential_like_words_stay_readable(box):
    folder = box.repo / "plain"
    folder.mkdir()
    names = [
        "credentials.py",
        "secrets.py",
        "credentials_helper.py",
        "notes.txt",
        ".secrets.baseline",
    ]
    for name in names:
        (folder / name).write_text("x = 1\n")
        _allowed(box.run_hook("Read", {"file_path": str(folder / name)}))
    _allowed(
        box.run_hook(
            "Grep", {"pattern": "x", "path": str(folder), "output_mode": "content"}
        )
    )
    # a folder named like a secret is not refused for its name
    named = box.repo / "secrets"
    named.mkdir()
    (named / "a.py").write_text("x = 1\n")
    _allowed(box.run_hook("Grep", {"pattern": "x", "path": str(named)}))


def test_the_secret_names_are_listed_once_for_the_name_check_and_the_folder_scan():
    text = HOOK.read_text()
    assert text.count("SECRET_GLOBS=(") == 1
    assert "-name '*.pem'" not in text and "-lname '*.pem'" not in text
    assert text.count('"${SECRET_GLOBS[@]}"') == 2  # secret_name and the scan


def test_plain_name_symlink_to_a_secret_is_refused(box):
    link = box.risky / "plain-name.txt"
    _refused(box.run_hook("Read", {"file_path": str(link)}), "secret-name")


def test_env_variant_name_is_refused(box):
    variant = box.repo / "src" / ".env.local"
    variant.write_text("x\n")
    _refused(box.run_hook("Read", {"file_path": str(variant)}), "secret-name")


# --- writes ---------------------------------------------------------------------


def test_write_to_any_other_path_is_refused(box):
    for path in (
        box.repo / "src" / "mod.py",
        box.repo / "src" / "new.py",
        box.run / "other.md",
        box.input,
        box.defs,
        box.outside,
        Path("/tmp/anything.md"),
    ):
        result = box.run_hook("Write", {"file_path": str(path), "content": "x"})
        _refused(result, "write-not-output")


def test_write_through_a_symlink_out_is_refused(box):
    link = box.run / "output-link.md"
    link.symlink_to(box.outside)
    _refused(
        box.run_hook("Write", {"file_path": str(link), "content": "x"}),
        "write-not-output",
    )


def test_write_with_dotdot_that_lands_elsewhere_is_refused(box):
    spelled = str(box.run / ".." / "output.md")
    result = box.run_hook("Write", {"file_path": spelled, "content": "x"})
    _refused(result, "write-not-output")


@pytest.mark.parametrize("tool_input", [{}, {"file_path": ""}, {"content": "x"}])
def test_write_with_no_path_is_refused(box, tool_input):
    _refused(box.run_hook("Write", tool_input), "write-no-path")


def test_write_of_a_secret_name_is_refused(box):
    result = box.run_hook(
        "Write", {"file_path": str(box.repo / ".env"), "content": "x"}
    )
    _refused(result, "secret-name")


# --- the pointer file -----------------------------------------------------------


def test_absent_pointer_refuses_every_call_of_the_four_tools(box, tmp_path):
    (box.repo / ".dev" / "estimate-active-run.json").unlink()
    code = str(box.repo / "src" / "mod.py")
    calls = [
        ("Read", {"file_path": code}),
        ("Grep", {"pattern": "x", "path": str(box.repo / "src")}),
        ("Glob", {"pattern": "*.py", "path": str(box.repo / "src")}),
        ("Write", {"file_path": str(box.output), "content": "x"}),
    ]
    for tool, tool_input in calls:
        result = box.run_hook(tool, tool_input)
        _refused(result, "no-active-run")
        assert "estimate-active-run.json" in result.stderr.decode()


def test_pointer_in_an_unrelated_folder_is_not_used(box, tmp_path):
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    result = box.run_hook("Read", {"file_path": str(box.input)}, cwd=elsewhere)
    _refused(result, "no-active-run")


@pytest.mark.parametrize("missing", ["input", "output", "definitions", "root"])
def test_pointer_without_a_field_refuses(box, missing):
    pointer = box.repo / ".dev" / "estimate-active-run.json"
    record = json.loads(pointer.read_text())
    del record[missing]
    pointer.write_text(json.dumps(record))
    _refused(box.run_hook("Read", {"file_path": str(box.input)}), "bad-pointer")


def test_pointer_that_is_not_json_refuses(box):
    (box.repo / ".dev" / "estimate-active-run.json").write_text("not json")
    _refused(box.run_hook("Read", {"file_path": str(box.input)}), "bad-pointer")


def test_a_new_pointer_changes_the_allowlist(box):
    other = box.run.parent / "RUN2"
    other.mkdir()
    (other / "input.md").write_text("x")
    box.write_pointer(
        run_id="RUN2",
        input=str(other / "input.md"),
        output=str(other / "output.md"),
    )
    _refused(box.run_hook("Read", {"file_path": str(box.input)}), "outside-allowlist")
    _allowed(box.run_hook("Read", {"file_path": str(other / "input.md")}))
    _allowed(box.run_hook("Write", {"file_path": str(other / "output.md")}))
    _refused(box.run_hook("Write", {"file_path": str(box.output)}), "write-not-output")


# --- fail open for input that is not a tool call; fail closed without jq ----------


def test_empty_input_has_no_call_to_judge_and_is_allowed(box):
    result = box.run_hook("Read", {}, stdin=b"")
    assert result.returncode == 0, result.stderr.decode()


@pytest.mark.parametrize(
    "stdin",
    [
        b"not json",
        b"{",
        b"null",
        b"5",
        b"[]",
        b'{"tool_name": 3}',
        b'{"tool_name": null}',
        b'{"tool_input": {"file_path": "/etc/passwd"}}',
        # nesting too deep for jq: the call is judged on nothing, so it is refused
        b'{"tool_name":"Read","tool_input":{"file_path":"/etc/passwd","x":'
        + b"[" * 10050
        + b"]" * 10050
        + b"}}",
    ],
)
def test_input_that_cannot_be_judged_is_refused(box, stdin):
    _refused(box.run_hook("Read", {}, stdin=stdin), "bad-input")


@pytest.mark.parametrize(
    "tool_input",
    [
        {"pattern": "x", "path": ["/etc"]},
        {"pattern": "x", "path": 5},
        {"pattern": "x", "path": {"a": "/etc"}},
    ],
)
def test_a_path_that_is_not_a_string_is_no_path(box, tool_input):
    _refused(box.run_hook("Grep", tool_input), "no-path")
    _refused(box.run_hook("Read", {"file_path": ["/etc/passwd"]}), "no-path")


def test_a_pointer_in_a_folder_below_the_root_cannot_move_the_allowlist(box):
    sub = box.repo / "pkg"
    (sub / ".dev").mkdir(parents=True)
    pointer = {
        "run_id": RUN_ID,
        "input": str(box.input),
        "output": str(box.output),
        "definitions": str(box.defs),
        "root": str(box.outside.parent),  # a root that is not the folder holding it
    }
    (sub / ".dev" / "estimate-active-run.json").write_text(json.dumps(pointer))
    result = box.run_hook("Read", {"file_path": str(box.outside)}, cwd=sub)
    _refused(result, "bad-pointer")


def test_a_path_that_ends_in_a_newline_is_not_judged_as_another_file(box):
    for tool, tool_input in (
        ("Read", {"file_path": str(box.input) + "\n"}),
        ("Write", {"file_path": str(box.output) + "\n", "content": "x"}),
    ):
        result = box.run_hook(tool, tool_input)
        assert result.returncode == 2, result.stderr.decode()


@pytest.mark.parametrize("name", [".GIT", ".Git", ".CLAUDE", ".Dev"])
def test_the_excluded_folders_are_refused_whatever_the_letter_case(box, name):
    path = box.repo / name / "config"
    _refused(box.run_hook("Read", {"file_path": str(path)}), "outside-allowlist")


@pytest.mark.parametrize(
    "rel", ["pkg/.git/config", "pkg/.claude/settings.local.json", "a/b/.GIT/HEAD"]
)
def test_a_nested_git_or_claude_folder_is_refused_and_found_by_the_scan(box, rel):
    path = box.repo / "src" / rel
    path.parent.mkdir(parents=True)
    path.write_text("x\n")
    _refused(box.run_hook("Read", {"file_path": str(path)}), "outside-allowlist")
    _refused(
        box.run_hook("Grep", {"pattern": "x", "path": str(box.repo / "src")}),
        "secret-in-tree",
    )


@pytest.mark.parametrize(
    "name",
    [
        "prod.env",
        ".pgpass",
        ".my.cnf",
        ".boto",
        ".s3cfg",
        "client.ovpn",
        "a.gpg",
        "state.tfstate.backup",
        "service-account-prod.json",
        "client_secret_123.json",
        ".bash_history",
        "auth.json",
        "Auth.JSON",
        "prod.tfvars.json",
        "prod.auto.tfvars.json",
        "prod.auto.tfvars",
    ],
)
def test_more_credential_names_are_refused(box, name):
    path = box.repo / "src" / name
    _refused(box.run_hook("Read", {"file_path": str(path)}), "secret-name")


@pytest.mark.parametrize("tool", ["Grep", "Glob"])
@pytest.mark.parametrize("path", ["~", "~/.ssh", "~root"])
def test_a_tilde_path_is_refused(box, tool, path):
    _refused(box.run_hook(tool, {"pattern": "x", "path": path}), "tilde-path")


@pytest.mark.parametrize("link_name", [".aws", ".SSH", ".docker", ".env", "id_rsa"])
def test_a_link_with_a_credential_name_is_refused_even_when_it_leads_to_an_ordinary_target(
    box, link_name
):
    ordinary = box.repo / "ordinary"
    ordinary.mkdir()
    (ordinary / "a.py").write_text("x = 1\n")
    folder = box.repo / "aliases"
    folder.mkdir()
    target = ordinary if link_name.startswith((".aws", ".ssh", ".docker")) else None
    (folder / link_name).symlink_to(target or ordinary / "a.py")
    for mode in ("content", "count", "files_with_matches"):
        _refused(
            box.run_hook(
                "Grep", {"pattern": "x", "path": str(folder), "output_mode": mode}
            ),
            "secret-in-tree",
        )
    # a link with an ordinary name to the same target is fine
    ok = box.repo / "aliases2"
    ok.mkdir()
    (ok / "ordinary-link").symlink_to(ordinary)
    _allowed(box.run_hook("Grep", {"pattern": "x", "path": str(ok)}))


def test_a_link_to_a_folder_is_scanned_below_its_target_and_the_depth_is_bounded(box):
    data = box.repo / "data2"
    data.mkdir()
    (data / ".env").write_text("TOKEN=1\n")
    plain = box.repo / "plain2"
    plain.mkdir()
    (plain / "l").symlink_to(box.repo / "data2")
    for mode in ("content", "count", "files_with_matches"):
        _refused(
            box.run_hook(
                "Grep", {"pattern": "x", "path": str(plain), "output_mode": mode}
            ),
            "secret-in-tree",
        )
    # a chain of folder links nested more than 3 deep is refused, not skipped
    previous = box.repo / "src"
    for i in range(5):
        folder = box.repo / f"hop{i}"
        folder.mkdir()
        (folder / "next").symlink_to(previous)
        previous = folder
    _refused(
        box.run_hook("Grep", {"pattern": "x", "path": str(previous)}),
        "secret-scan-failed",
    )


def test_missing_jq_fails_closed(box, tmp_path):
    # without jq nothing can be checked, so every call is refused (it used to be allowed)
    empty_bin = tmp_path / "empty-bin"
    empty_bin.mkdir()
    for tool, tool_input in (
        ("Read", {"file_path": "/etc/passwd"}),
        ("Read", {"file_path": str(box.repo / "src" / ".env")}),
        ("Grep", {"pattern": "x", "path": str(box.repo / "src")}),
        ("Glob", {"pattern": "*", "path": str(box.repo / "src")}),
        ("Write", {"file_path": str(box.output), "content": "x"}),
    ):
        result = box.run_hook(tool, tool_input, env_path=str(empty_bin))
        _refused(result, "jq-missing")
        assert b"jq is not installed" in result.stderr
    assert not (box.run / "guard.log").exists()  # nothing could be read, nothing logged


@pytest.mark.parametrize("missing", ["realpath", "find", "timeout"])
def test_a_missing_tool_of_the_allowlist_check_fails_closed(box, tmp_path, missing):
    # the allowlist is decided on real paths and the folder scan needs find and timeout
    bin_dir = tmp_path / f"bin-without-{missing}"
    bin_dir.mkdir()
    for name in ("jq", "realpath", "find", "timeout"):
        found = shutil.which(name)
        if name != missing and found:
            (bin_dir / name).symlink_to(found)
    result = box.run_hook(
        "Read", {"file_path": str(box.repo / "src" / "mod.py")}, env_path=str(bin_dir)
    )
    _refused(result, f"{missing}-missing")


def test_the_hook_never_exits_one(box):
    cases = [
        ("Read", {"file_path": str(box.outside)}),
        ("Read", {}),
        ("Grep", {"pattern": "x"}),
        ("Write", {"file_path": "/tmp/x"}),
        ("Bash", {"command": "ls"}),
    ]
    for tool, tool_input in cases:
        assert box.run_hook(tool, tool_input).returncode in (0, 2)


def test_script_is_executable_and_strict():
    assert os.access(HOOK, os.X_OK)
    text = HOOK.read_text()
    assert text.startswith("#!/usr/bin/env bash\n")
    assert "\nset -u\n" in text


# --- the decision log guard.log -------------------------------------------------

LOG_LINE = (
    r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z (Read|Grep|Glob|Write) (allow|deny) \S.* \S+"
)


def _log_lines(box):
    log = box.run / "guard.log"
    return log.read_text().splitlines() if log.exists() else []


def test_an_allowed_call_appends_one_allow_line(box):
    _allowed(box.run_hook("Read", {"file_path": str(box.input)}))
    lines = _log_lines(box)
    assert len(lines) == 1
    assert re.fullmatch(LOG_LINE, lines[0]), lines[0]
    assert lines[0].split(" ")[1:] == ["Read", "allow", str(box.input), "ok"]


def test_a_denied_call_appends_one_deny_line_with_the_rule(box):
    result = box.run_hook("Read", {"file_path": str(box.outside)})
    _refused(result, "outside-allowlist")
    lines = _log_lines(box)
    assert len(lines) == 1
    assert lines[0].split(" ")[1:] == [
        "Read",
        "deny",
        str(box.outside),
        "outside-allowlist",
    ]


def test_two_calls_append_two_lines_in_order(box):
    _allowed(box.run_hook("Write", {"file_path": str(box.output), "content": "x"}))
    _refused(box.run_hook("Glob", {"pattern": "../x", "path": "src"}), "pattern-dotdot")
    lines = _log_lines(box)
    assert [line.split(" ")[1:3] for line in lines] == [
        ["Write", "allow"],
        ["Glob", "deny"],
    ]
    assert lines[1].split(" ")[3:] == ["src", "pattern-dotdot"]


def test_grep_subject_is_the_path_else_the_pattern_else_a_dash(box):
    _refused(box.run_hook("Grep", {"pattern": "main"}), "no-path")
    _refused(box.run_hook("Read", {}), "no-path")
    _allowed(box.run_hook("Grep", {"pattern": "x", "path": str(box.repo / "src")}))
    subjects = [line.split(" ")[3] for line in _log_lines(box)]
    assert subjects == ["main", "-", str(box.repo / "src")]


def test_control_characters_in_the_subject_are_replaced(box):
    name = str(box.repo / "src" / "a\nb\tc.py")
    _allowed(box.run_hook("Read", {"file_path": name}))
    lines = _log_lines(box)
    assert len(lines) == 1
    assert lines[0].split(" ")[3] == str(box.repo / "src" / "a?b?c.py")


def test_a_bad_pointer_with_an_output_field_is_still_logged(box):
    box.write_pointer(definitions="")
    _refused(box.run_hook("Read", {"file_path": str(box.input)}), "bad-pointer")
    assert _log_lines(box)[0].split(" ")[2:] == ["deny", str(box.input), "bad-pointer"]


def test_a_log_that_cannot_be_written_changes_no_decision(box):
    (box.run / "guard.log").mkdir()  # appending to a folder fails
    allowed = box.run_hook("Read", {"file_path": str(box.input)})
    assert (allowed.returncode, allowed.stderr) == (0, b"")
    _refused(box.run_hook("Read", {"file_path": str(box.outside)}), "outside-allowlist")


def test_a_missing_run_folder_changes_no_decision(box):
    gone = box.repo / "src" / "no-such-folder" / "output.md"
    box.write_pointer(output=str(gone))
    allowed = box.run_hook("Write", {"file_path": str(gone), "content": "x"})
    assert (allowed.returncode, allowed.stderr) == (0, b"")
    _refused(box.run_hook("Write", {"file_path": str(box.input)}), "write-not-output")
    assert not gone.parent.exists()


@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores folder permissions")
def test_a_read_only_run_folder_changes_no_decision(box):
    box.run.chmod(0o500)
    try:
        allowed = box.run_hook("Read", {"file_path": str(box.input)})
        assert (allowed.returncode, allowed.stderr) == (0, b"")
        _refused(
            box.run_hook("Read", {"file_path": str(box.outside)}), "outside-allowlist"
        )
        assert not (box.run / "guard.log").exists()
    finally:
        box.run.chmod(0o700)


def test_no_pointer_file_means_no_guard_log_anywhere(box, tmp_path):
    (box.repo / ".dev" / "estimate-active-run.json").unlink()
    _refused(box.run_hook("Read", {"file_path": str(box.input)}), "no-active-run")
    _refused(box.run_hook("Write", {"file_path": str(box.output)}), "no-active-run")
    assert list(tmp_path.rglob("guard.log")) == []


def test_nothing_is_logged_when_the_hook_fails_open(box, tmp_path):
    box.run_hook("Read", {}, stdin=b"not json")
    box.run_hook("Bash", {"command": "ls"})
    empty_bin = tmp_path / "empty-bin"
    empty_bin.mkdir()
    box.run_hook("Read", {"file_path": str(box.input)}, env_path=str(empty_bin))
    assert list(tmp_path.rglob("guard.log")) == []
