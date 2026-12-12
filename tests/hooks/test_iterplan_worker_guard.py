"""Behavioral tests for iterplan-worker-guard.sh, the PreToolUse(Read|Grep|Glob|Edit) guard of the `iterplan-worker` agent.

Each case runs the real script with a JSON payload on stdin, like tests/hooks/test_estimate_agent_guard.py, against a fixture
run folder, a fixture skill folder and pointer files under a fixture HOME (the guard finds its pointers in
`$HOME/.local/state/superclaude/iteration-plan/pointers/`). Every refusal sits beside a passing case.
"""

from __future__ import annotations

import json
import os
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
    / "iterplan-worker-guard.sh"
)
BASH = shutil.which("bash") or "/bin/bash"
RUN_ID = "iteration-4-20261212-0600"
STUB = "Status: incomplete\n# a stub\n{{RF_PLACEHOLDER:body}}\n"


class Box:
    def __init__(self, base: Path):
        self.base = base
        self.home = base / "home"
        self.pointers = (
            self.home
            / ".local"
            / "state"
            / "superclaude"
            / "iteration-plan"
            / "pointers"
        )
        self.run = base / "runs" / RUN_ID
        self.skill = base / "skill"
        self.outside = base / "outside"
        for d in (
            self.pointers,
            self.run / "guard",
            self.run / "cards",
            self.run / "inputs",
            self.run / "prompts",
            self.skill / "templates",
            self.skill / "data",
            self.skill / "scripts" / "lib",
            self.outside,
        ):
            d.mkdir(parents=True, exist_ok=True)
        for rel in ("cards/batch-01.md", "cards/batch-02.md"):
            (self.run / rel).write_text(STUB)
        (self.run / "cards" / "done.md").write_text("Status: complete\n# finished\n")
        (self.run / "inputs" / "WEB-12.md").write_text("# issue\n")
        (self.run / "inputs" / "WEB-13.md").write_text("# another worker's input\n")
        (self.run / "inputs" / ".env").write_text("TOKEN=1\n")
        (self.run / "prompts" / "p1.md").write_text("prompt one\n")
        (self.run / "prompts" / "p2.md").write_text("prompt two\n")
        (self.run / "config.lock.json").write_text("{}\n")
        (self.run / "record.md").write_text("Status: incomplete\n")
        (self.skill / "templates" / "card-file.md").write_text("template\n")
        (self.skill / "data" / "vocabulary.json").write_text("{}\n")
        (self.skill / "scripts" / "lib" / "gh.py").write_text("x = 1\n")
        (self.base / "team.json").write_text("{}\n")
        (self.outside / "other.md").write_text("Status: incomplete\n")
        (self.run / "cards" / "link.md").symlink_to(self.outside / "other.md")
        (self.run / "cards" / "batch-03.md").symlink_to(self.outside / "other.md")
        self.pointer(
            "w1",
            "prompts/p1.md",
            ["inputs/WEB-12.md", "inputs/.env"],
            ["cards/batch-01.md", "cards/done.md", "cards/missing.md"],
        )
        self.pointer(
            "w2",
            "prompts/p2.md",
            ["inputs/WEB-13.md"],
            ["cards/batch-02.md", "cards/batch-03.md"],
        )

    def pointer(self, worker, prompt, inputs, stubs, **changes):
        body = {
            "run_id": RUN_ID,
            "worker_id": worker,
            "wave": 2,
            "run_dir": str(self.run),
            "prompt": prompt,
            "inputs": inputs,
            "stubs": stubs,
            "skill_base": str(self.skill),
        }
        body.update(changes)
        (self.pointers / f"{RUN_ID}-{worker}.json").write_text(json.dumps(body))

    def call(
        self,
        tool,
        tool_input,
        agent="A1",
        home=None,
        path=None,
        stdin=None,
        drop_agent=False,
    ):
        payload = {
            "hook_event_name": "PreToolUse",
            "tool_name": tool,
            "tool_input": tool_input,
            "cwd": str(self.base),
        }
        if agent is not None and not drop_agent:
            payload["agent_id"] = agent
        env = os.environ.copy()
        env["HOME"] = str(home if home is not None else self.home)
        if path is not None:
            env["PATH"] = path
        data = stdin if stdin is not None else json.dumps(payload).encode()
        return subprocess.run(
            [BASH, str(HOOK)], input=data, capture_output=True, env=env, timeout=20
        )

    def bind(self, agent="A1", prompt="prompts/p1.md"):
        res = self.call("Read", {"file_path": str(self.run / prompt)}, agent=agent)
        assert res.returncode == 0, res.stderr.decode()

    def log(self, worker="w1"):
        p = self.run / "guard" / f"{worker}.log"
        return p.read_text().splitlines() if p.exists() else []


@pytest.fixture
def box(tmp_path):
    return Box(tmp_path)


def allowed(res):
    assert res.returncode == 0, res.stderr.decode()
    assert res.stderr == b""


def refused(res, rule):
    assert res.returncode == 2, (res.returncode, res.stderr.decode())
    lines = res.stderr.decode().splitlines()
    assert len(lines) == 1 and lines[0].startswith(
        f"ITERPLAN WORKER GUARD BLOCK ({rule})"
    ), lines


# ---------------------------------------------------------------- Edit: only the worker's own, existing, incomplete stub
def test_edit_of_the_workers_own_stub_passes_and_every_other_edit_is_refused(box):
    box.bind()
    own = str(box.run / "cards" / "batch-01.md")
    allowed(box.call("Edit", {"file_path": own, "old_string": "a", "new_string": "b"}))
    refused(
        box.call("Edit", {"file_path": str(box.skill / "scripts" / "lib" / "gh.py")}),
        "edit-not-own-stub",
    )
    refused(
        box.call("Edit", {"file_path": str(box.base / "team.json")}),
        "edit-not-own-stub",
    )
    refused(
        box.call("Edit", {"file_path": str(box.run / "cards" / "batch-02.md")}),
        "edit-not-own-stub",
    )  # another worker's stub
    refused(
        box.call("Edit", {"file_path": str(box.run / "config.lock.json")}),
        "edit-not-own-stub",
    )
    refused(
        box.call(
            "Edit",
            {"file_path": str(box.run / "cards" / ".." / "cards" / "batch-01.md")},
        ),
        "path-dotdot",
    )
    refused(
        box.call("Edit", {"file_path": str(box.run / "cards" / "link.md")}),
        "edit-not-own-stub",
    )  # a symlink leaving the run folder


def test_a_listed_stub_that_is_itself_a_symlink_out_of_the_run_folder_is_refused(box):
    box.bind("A2", "prompts/p2.md")
    refused(
        box.call(
            "Edit", {"file_path": str(box.run / "cards" / "batch-03.md")}, agent="A2"
        ),
        "stub-outside-run",
    )
    allowed(
        box.call(
            "Edit", {"file_path": str(box.run / "cards" / "batch-02.md")}, agent="A2"
        )
    )


def test_edit_needs_an_existing_stub_whose_first_line_is_status_incomplete(box):
    box.bind()
    refused(
        box.call("Edit", {"file_path": str(box.run / "cards" / "done.md")}),
        "stub-not-incomplete",
    )
    refused(
        box.call("Edit", {"file_path": str(box.run / "cards" / "missing.md")}),
        "stub-missing",
    )
    allowed(box.call("Edit", {"file_path": str(box.run / "cards" / "batch-01.md")}))
    (box.run / "cards" / "batch-01.md").write_text("Status: complete\n")
    refused(
        box.call("Edit", {"file_path": str(box.run / "cards" / "batch-01.md")}),
        "stub-not-incomplete",
    )


# ---------------------------------------------------------------- the pointer and the binding
def test_a_missing_pointer_refuses_every_call(box, tmp_path):
    bare = tmp_path / "bare-home"
    bare.mkdir()
    for tool, tin in (
        ("Read", {"file_path": str(box.run / "prompts" / "p1.md")}),
        ("Edit", {"file_path": str(box.run / "cards" / "batch-01.md")}),
        ("Grep", {"pattern": "x", "path": str(box.skill / "data")}),
        ("Glob", {"pattern": "*", "path": str(box.skill / "data")}),
    ):
        refused(box.call(tool, tin, home=bare), "no-pointer")
    shutil.rmtree(box.pointers)
    box.pointers.mkdir()  # an empty pointer folder: no prompt names the file either
    refused(
        box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}),
        "first-call-not-prompt",
    )
    assert not list(box.pointers.glob("*.binding"))


def test_the_first_call_must_be_a_read_of_the_prompt_file(box):
    refused(
        box.call(
            "Grep", {"pattern": "x", "path": str(box.run / "inputs" / "WEB-12.md")}
        ),
        "first-call-not-prompt",
    )
    refused(
        box.call("Read", {"file_path": str(box.run / "inputs" / "WEB-12.md")}),
        "first-call-not-prompt",
    )  # listed, but not the prompt
    refused(
        box.call("Edit", {"file_path": str(box.run / "cards" / "batch-01.md")}),
        "first-call-not-prompt",
    )
    assert not list(box.pointers.glob("*.binding"))
    allowed(box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}))
    assert (box.pointers / f"{RUN_ID}-w1.binding").read_text().strip() == "A1"
    allowed(
        box.call("Read", {"file_path": str(box.run / "inputs" / "WEB-12.md")})
    )  # now bound: its inputs read


def test_a_second_agent_cannot_bind_to_a_bound_pointer_but_binds_to_its_own(box):
    box.bind("A1")
    refused(
        box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}, agent="A2"),
        "bound-to-other",
    )
    allowed(
        box.call("Read", {"file_path": str(box.run / "prompts" / "p2.md")}, agent="A2")
    )
    assert (box.pointers / f"{RUN_ID}-w2.binding").read_text().strip() == "A2"
    # each reads only its own files
    refused(
        box.call(
            "Read", {"file_path": str(box.run / "inputs" / "WEB-13.md")}, agent="A1"
        ),
        "outside-allowlist",
    )
    allowed(
        box.call(
            "Read", {"file_path": str(box.run / "inputs" / "WEB-13.md")}, agent="A2"
        )
    )


def test_two_pointers_naming_one_prompt_file_are_refused(box):
    box.pointer("w3", "prompts/p1.md", [], ["cards/batch-02.md"])
    refused(
        box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}),
        "prompt-ambiguous",
    )
    assert not list(box.pointers.glob("*.binding"))
    allowed(
        box.call("Read", {"file_path": str(box.run / "prompts" / "p2.md")}, agent="A2")
    )  # the unshared prompt binds


def test_a_call_without_an_agent_id_is_refused(box):
    refused(
        box.call(
            "Read", {"file_path": str(box.run / "prompts" / "p1.md")}, drop_agent=True
        ),
        "no-agent-id",
    )


def test_a_malformed_pointer_is_refused(box):
    box.pointer("w1", "prompts/p1.md", [], ["cards/batch-01.md"], skill_base="")
    refused(
        box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}),
        "bad-pointer",
    )
    (
        box.pointers / f"{RUN_ID}-w1.binding"
    ).unlink()  # the first call bound before the pointer was judged
    box.pointer("w1", "prompts/p1.md", [], ["cards/batch-01.md"], worker_id="../evil")
    refused(
        box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}),
        "bad-pointer",
    )


# ---------------------------------------------------------------- Read, Grep, Glob
def test_read_is_limited_to_the_listed_files_and_the_skills_templates_and_data(box):
    box.bind()
    for ok in (
        box.run / "prompts" / "p1.md",
        box.run / "inputs" / "WEB-12.md",
        box.run / "cards" / "batch-01.md",
        box.skill / "templates" / "card-file.md",
        box.skill / "data" / "vocabulary.json",
    ):
        allowed(box.call("Read", {"file_path": str(ok)}))
    for no in (
        box.run / "config.lock.json",
        box.run / "record.md",
        box.run / "inputs" / "WEB-13.md",
        box.run / "cards" / "batch-02.md",
        box.skill / "scripts" / "lib" / "gh.py",
        box.base / "team.json",
    ):
        refused(box.call("Read", {"file_path": str(no)}), "outside-allowlist")


def test_the_pointer_folder_is_never_readable(box):
    box.bind()
    refused(
        box.call("Read", {"file_path": str(box.pointers / f"{RUN_ID}-w1.json")}),
        "pointer-folder",
    )
    refused(
        box.call("Read", {"file_path": str(box.pointers / f"{RUN_ID}-w1.binding")}),
        "pointer-folder",
    )
    refused(
        box.call("Grep", {"pattern": "x", "path": str(box.pointers)}), "pointer-folder"
    )


def test_a_secret_named_file_is_refused_even_when_listed(box):
    box.bind()
    refused(
        box.call("Read", {"file_path": str(box.run / "inputs" / ".env")}), "secret-name"
    )
    (box.skill / "data" / "id_rsa").write_text("key\n")
    refused(
        box.call("Read", {"file_path": str(box.skill / "data" / "id_rsa")}),
        "secret-name",
    )
    (box.skill / "data" / ".aws").mkdir()
    (box.skill / "data" / ".aws" / "config").write_text("x\n")
    refused(
        box.call("Read", {"file_path": str(box.skill / "data" / ".aws" / "config")}),
        "secret-dir",
    )
    allowed(
        box.call("Read", {"file_path": str(box.skill / "data" / "vocabulary.json")})
    )


def test_grep_and_glob_need_a_path_and_a_safe_pattern(box):
    box.bind()
    refused(box.call("Grep", {"pattern": "x"}), "no-path")
    refused(box.call("Grep", {"pattern": "x", "path": ""}), "no-path")
    refused(box.call("Glob", {"pattern": "*"}), "no-path")
    allowed(
        box.call(
            "Grep", {"pattern": "x", "path": str(box.run / "inputs" / "WEB-12.md")}
        )
    )
    allowed(box.call("Grep", {"pattern": "x", "path": str(box.skill / "data")}))
    allowed(box.call("Glob", {"pattern": "*.json", "path": str(box.skill / "data")}))
    refused(
        box.call("Grep", {"pattern": "a..b", "path": str(box.skill / "data")}),
        "pattern-dotdot",
    )
    refused(
        box.call("Glob", {"pattern": "../*", "path": str(box.skill / "data")}),
        "pattern-dotdot",
    )
    refused(
        box.call("Glob", {"pattern": "/etc/*", "path": str(box.skill / "data")}),
        "glob-pattern-absolute",
    )
    refused(box.call("Grep", {"pattern": "x", "path": "~/.ssh"}), "tilde-path")
    refused(
        box.call("Grep", {"pattern": "x", "path": str(box.run)}), "outside-allowlist"
    )  # the run folder is not a folder to search
    refused(
        box.call("Glob", {"pattern": "*", "path": str(box.run / "inputs")}),
        "outside-allowlist",
    )


def test_a_grep_over_a_skill_folder_is_scanned_for_secrets_and_outside_links(box):
    box.bind()
    allowed(box.call("Grep", {"pattern": "x", "path": str(box.skill / "templates")}))
    (box.skill / "templates" / ".env").write_text("TOKEN=1\n")
    refused(
        box.call(
            "Grep",
            {
                "pattern": "x",
                "path": str(box.skill / "templates"),
                "output_mode": "count",
            },
        ),
        "secret-in-tree",
    )
    (box.skill / "templates" / ".env").unlink()
    (box.skill / "templates" / "leak.md").symlink_to(box.outside / "other.md")
    refused(
        box.call("Grep", {"pattern": "x", "path": str(box.skill / "templates")}),
        "link-outside-allowlist",
    )


# ---------------------------------------------------------------- the decision log
def test_every_decision_after_the_pointer_is_known_is_logged_with_the_agent(box):
    box.bind()
    box.call("Read", {"file_path": str(box.run / "inputs" / "WEB-12.md")})
    box.call("Edit", {"file_path": str(box.run / "config.lock.json")})
    log = box.log("w1")
    assert len(log) == 3
    assert " Read allow " in log[0] and log[0].endswith("ok agent=A1")
    assert " Edit deny " in log[2] and "edit-not-own-stub agent=A1" in log[2]
    assert box.log("w2") == []
    # refusals before any pointer is known write no log
    fresh = Box(box.base / "fresh")
    fresh.call("Read", {"file_path": str(fresh.run / "inputs" / "WEB-12.md")})
    assert fresh.log("w1") == [] and fresh.log("w2") == []


def test_a_log_that_cannot_be_written_never_changes_the_decision(box):
    box.bind()
    shutil.rmtree(box.run / "guard")
    allowed(box.call("Read", {"file_path": str(box.run / "inputs" / "WEB-12.md")}))
    refused(
        box.call("Read", {"file_path": str(box.run / "record.md")}), "outside-allowlist"
    )


# ---------------------------------------------------------------- fail closed, fail open
def test_a_missing_tool_fails_closed(box, tmp_path):
    empty = tmp_path / "empty-bin"
    empty.mkdir()
    refused(
        box.call(
            "Read", {"file_path": str(box.run / "prompts" / "p1.md")}, path=str(empty)
        ),
        "jq-missing",
    )
    only_jq = tmp_path / "jq-bin"
    only_jq.mkdir()
    (only_jq / "jq").symlink_to(shutil.which("jq"))
    refused(
        box.call(
            "Read", {"file_path": str(box.run / "prompts" / "p1.md")}, path=str(only_jq)
        ),
        "realpath-missing",
    )
    for name in ("realpath",):
        (only_jq / name).symlink_to(shutil.which(name))
    refused(
        box.call(
            "Read", {"file_path": str(box.run / "prompts" / "p1.md")}, path=str(only_jq)
        ),
        "find-missing",
    )


def test_bad_input_and_unwatched_tools(box):
    allowed(box.call("Read", {}, stdin=b""))  # no input: no call to judge
    refused(box.call("Read", {}, stdin=b"not json"), "bad-input")
    refused(
        box.call("Read", {}, stdin=json.dumps({"tool_input": {}}).encode()), "bad-input"
    )
    allowed(
        box.call("Write", {"file_path": str(box.run / "x.md")})
    )  # not a tool of this guard
    allowed(box.call("Bash", {"command": "ls"}))
    refused(
        box.call(
            "Read",
            {"file_path": str(box.run / "prompts" / "p1.md")},
            home=box.base / "a-home-without-pointers",
        ),
        "no-pointer",
    )


def test_hook_file_is_executable_and_the_lists_block_is_present():
    assert os.access(HOOK, os.X_OK)
    text = HOOK.read_text()
    assert (
        text.count("SECRET_GLOBS=(") == 1
        and "EXCLUDED_DIRS=(" in text
        and "SECRET_DIRS=(" in text
    )
