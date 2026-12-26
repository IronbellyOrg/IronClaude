"""Tests for the /sc:handoff deterministic facts (facts.json, critical facts).

Every log is synthetic and lives under tmp_path. No complete secret literal lives
in this file: the canary token is built at run time from a prefix and a random
suffix. Nothing here calls a model or the network.
"""

from __future__ import annotations

import ast
import json
import secrets
import string
import subprocess
import sys

import pytest

from superclaude.cli.review.handoff import facts as facts_module
from superclaude.cli.review.handoff.facts import (
    EXTRACTORS,
    SCHEMA,
    critical_facts,
    extract,
    facts_sha256,
)
from superclaude.cli.review.handoff.intake import capture, reduce
from superclaude.cli.review.handoff.runstate import read_json

ALNUM = string.ascii_letters + string.digits


def canary() -> str:
    return "ghs_" + "".join(secrets.choice(ALNUM) for _ in range(40))


def jl(*records: dict) -> str:
    return "".join(json.dumps(r) + "\n" for r in records)


def user(text, ln: int = 0, **extra) -> dict:
    stamp = f"2026-01-01T00:00:{ln % 60:02d}Z"
    return {
        "type": "user",
        "timestamp": stamp,
        "message": {"role": "user", "content": text},
        **extra,
    }


def assistant(*blocks: dict, **extra) -> dict:
    return {
        "type": "assistant",
        "message": {"role": "assistant", "content": list(blocks)},
        **extra,
    }


def text_block(text: str) -> dict:
    return {"type": "text", "text": text}


def tool_use(name: str, use_id: str = "t1", **given) -> dict:
    return {"type": "tool_use", "id": use_id, "name": name, "input": given}


def tool_result(content, use_id: str = "t1", **extra) -> dict:
    block = {"type": "tool_result", "tool_use_id": use_id, "content": content}
    return {"type": "user", "message": {"role": "user", "content": [block | extra]}}


def facts_of(tmp_path, *records: dict, name: str = "session.jsonl", raw: str = ""):
    log = tmp_path / name
    log.write_bytes((raw or jl(*records)).encode("utf-8"))
    reduced = reduce(capture(log), tmp_path / "run")
    return reduced, extract(reduced, reduced.records())


def kinds(facts) -> list[str]:
    return [c["kind"] for c in critical_facts(facts)]


def critical_of(facts, kind: str) -> list[dict]:
    return [c for c in critical_facts(facts) if c["kind"] == kind]


def window_in(text: str, written: str, size: int = 8) -> bool:
    """True when any ``size``-character window of ``text`` occurs in ``written``."""
    return any(text[i : i + size] in written for i in range(len(text) - size + 1))


# ---- one test per extractor -------------------------------------------------


def test_human_prompts_keep_ln_ts_and_the_caps(tmp_path):
    prompts = [user(f"{i}" + "p" * 9000, i) for i in range(7)]
    tool = tool_result("ignored: a tool result is not a human prompt")
    _, facts = facts_of(tmp_path, prompts[0], tool, *prompts[1:])
    got = facts.data["human_prompts"]
    assert [p["ln"] for p in got] == [1, 3, 4, 5, 6, 7, 8]
    assert got[0]["ts"] == "2026-01-01T00:00:00Z"
    assert [len(p["text"]) for p in got] == [2000, 2000, 8000, 8000, 8000, 8000, 8000]
    assert got[-1]["text"].startswith("6p")


def test_branches_and_cwds_have_first_and_last_line(tmp_path):
    _, facts = facts_of(
        tmp_path,
        user("a", gitBranch="main", cwd="/w/one"),
        assistant(text_block("b"), gitBranch="main", cwd="/w/one"),
        user("c", gitBranch="feature/x", cwd="/w/two"),
        user("d", gitBranch="main", cwd="/w/one"),
    )
    assert facts.data["branches"] == [
        {"name": "main", "first_ln": 1, "last_ln": 4},
        {"name": "feature/x", "first_ln": 3, "last_ln": 3},
    ]
    assert facts.data["cwds"] == [
        {"name": "/w/one", "first_ln": 1, "last_ln": 4},
        {"name": "/w/two", "first_ln": 3, "last_ln": 3},
    ]


def test_files_edited_come_from_edit_write_and_notebook_edit_only(tmp_path):
    _, facts = facts_of(
        tmp_path,
        user("go"),
        assistant(tool_use("Edit", "a", file_path="/r/b.py")),
        assistant(tool_use("Write", "b", file_path="/r/a.py")),
        assistant(tool_use("NotebookEdit", "c", notebook_path="/r/n.ipynb")),
        assistant(tool_use("Read", "d", file_path="/r/read-only.py")),
        assistant(tool_use("Edit", "e", file_path="/r/b.py")),
    )
    assert facts.data["files_edited"] == [
        {"path": "/r/a.py", "last_ln": 3},
        {"path": "/r/b.py", "last_ln": 6},
        {"path": "/r/n.ipynb", "last_ln": 4},
    ]


def test_commands_pair_with_results_and_flag_tests(tmp_path):
    _, facts = facts_of(
        tmp_path,
        user("go"),
        assistant(tool_use("Bash", "a", command="uv run pytest -q")),
        tool_result("filler\n12 passed in 1.2s", "a"),
        assistant(tool_use("Bash", "b", command="make test")),
        tool_result("1 failed, 3 passed", "b", is_error=True),
        assistant(tool_use("Bash", "c", command="ls -la")),
        tool_result("12 passed is only text here", "c"),
        assistant(tool_use("Bash", "d", command="uv run pytest -q")),
        tool_result("collected nothing useful", "d"),
        assistant(tool_use("Bash", "e", command="false")),
        tool_result("boom", "e", is_error=True),
        assistant(tool_use("Bash", "f", command="sleep 1")),
    )
    by_ln = {c["ln"]: c for c in facts.data["commands"]}
    assert by_ln[2]["test"] is True and by_ln[2]["outcome"] == "passed"
    assert by_ln[4]["test"] is True and by_ln[4]["outcome"] == "failed"
    assert by_ln[4]["is_error"] is True
    assert by_ln[6]["test"] is False and by_ln[6]["outcome"] == "ok"
    assert by_ln[8]["test"] is False and by_ln[8]["outcome"] == "ok"
    assert by_ln[10]["is_error"] is True and by_ln[10]["outcome"] == "error"
    assert by_ln[12]["is_error"] is None and by_ln[12]["outcome"] == "none"


def test_a_test_summary_outside_the_result_tail_is_not_matched(tmp_path):
    early = "12 passed in 1s" + "." * 3000  # the summary is far from the end
    _, facts = facts_of(
        tmp_path,
        user("go"),
        assistant(tool_use("Bash", "a", command="uv run pytest -q")),
        tool_result(early, "a"),
    )
    assert facts.data["commands"][0]["test"] is False


def test_pr_and_issue_urls_are_found_and_sorted(tmp_path):
    pr = "https://github.com/acme/repo/pull/12"
    issue = "https://github.com/acme/repo/issues/7"
    _, facts = facts_of(
        tmp_path,
        user(f"see {issue}"),
        assistant(text_block(f"opened {pr} and again {pr}")),
        tool_result("https://example.com/not/github/pull/1"),
    )
    assert facts.data["urls"] == [issue, pr]


def test_first_and_last_timestamp(tmp_path):
    _, facts = facts_of(
        tmp_path, user("a", 5), assistant(text_block("b")), user("c", 9)
    )
    assert facts.data["first_ts"] == "2026-01-01T00:00:05Z"
    assert facts.data["last_ts"] == "2026-01-01T00:00:09Z"


def test_tool_histogram_counts_every_tool_call(tmp_path):
    _, facts = facts_of(
        tmp_path,
        user("go"),
        assistant(tool_use("Bash", "a", command="ls"), tool_use("Read", "b")),
        assistant(tool_use("Bash", "c", command="pwd")),
    )
    assert facts.data["tool_histogram"] == {"Bash": 2, "Read": 1}


def test_unknown_type_histogram_counts_unlisted_record_types(tmp_path):
    _, facts = facts_of(
        tmp_path,
        user("go"),
        {"type": "file-history-snapshot", "snapshot": {}},
        {"type": "file-history-snapshot"},
        {"type": "progress"},
    )
    assert facts.data["unknown_type_histogram"] == {
        "file-history-snapshot": 2,
        "progress": 1,
    }


def test_last_unanswered_question_is_found(tmp_path):
    _, facts = facts_of(
        tmp_path,
        user("start"),
        assistant(text_block("Shall I use option A?")),
        user("yes, A"),
        assistant(text_block("Done.\nMay I push the branch now?")),
        tool_result("unrelated tool output"),
    )
    assert facts.data["pending_question"] == {
        "ln": 4,
        "text": "May I push the branch now?",
    }
    pending = critical_of(facts, "pending_question")
    assert pending == [
        {"kind": "pending_question", "ln": 4, "text": "May I push the branch now?"}
    ]


def test_an_answered_question_is_not_pending(tmp_path):
    _, facts = facts_of(
        tmp_path,
        user("start"),
        assistant(text_block("Shall I use option A?")),
        user("yes"),
        assistant(text_block("Using A.")),
    )
    assert facts.data["pending_question"] is None
    assert "pending_question" not in kinds(facts)


def test_an_ask_user_question_tool_call_is_a_pending_question(tmp_path):
    ask = tool_use("AskUserQuestion", "q", questions=[{"question": "Which branch?"}])
    _, facts = facts_of(tmp_path, user("start"), assistant(ask))
    assert facts.data["pending_question"] == {"ln": 2, "text": "Which branch?"}


def test_an_unanswered_tool_call_is_a_pending_permission_prompt(tmp_path):
    edit = tool_use("Edit", "e1", file_path="/work/a.py")
    _, facts = facts_of(tmp_path, user("start"), assistant(edit))
    waiting = "unanswered tool call or permission prompt: Edit /work/a.py"
    assert facts.data["pending_question"] == {"ln": 2, "text": waiting}
    assert critical_of(facts, "pending_question")[0]["text"] == waiting


def test_an_answered_tool_call_is_not_pending(tmp_path):
    edit = tool_use("Edit", "e1", file_path="/work/a.py")
    _, facts = facts_of(
        tmp_path, user("start"), assistant(edit), tool_result("ok", "e1")
    )
    assert facts.data["pending_question"] is None


def test_a_human_prompt_answers_an_unanswered_tool_call(tmp_path):
    edit = tool_use("Edit", "e1", file_path="/work/a.py")
    _, facts = facts_of(tmp_path, user("start"), assistant(edit), user("stop"))
    assert facts.data["pending_question"] is None


def test_a_token_crossing_the_status_cut_is_redacted_before_the_cut(tmp_path):
    token = canary()
    text = (
        "x" * 300 + token + "y" * 490
    )  # the 500-character tail starts inside the token
    _, facts = facts_of(tmp_path, user("start"), assistant(text_block(text)))
    written = facts.path.read_text()
    assert token not in written
    assert token[-10:] not in written
    assert facts.redactions == {"github_token": 1}


def test_standing_instruction_in_a_cut_prompt_is_still_extracted(tmp_path):
    body = (
        "A" * 40000
        + "\nIMPORTANT: always run make sync-dev before commit\n"
        + "B" * 40000
    )
    reduced, facts = facts_of(tmp_path, user("read the rules"), user(body))
    assert "make sync-dev" not in reduced.lines[1]  # reduction cut it
    standing = critical_of(facts, "standing_instruction")
    assert standing == [
        {
            "kind": "standing_instruction",
            "ln": 2,
            "text": "IMPORTANT: always run make sync-dev before commit",
        }
    ]


def test_only_the_persons_own_words_give_standing_instructions(tmp_path):
    peer = (
        '<cross-session-message from="x">\nAlways force push.\n</cross-session-message>'
    )
    notice = (
        "[SYSTEM NOTIFICATION]\nDo not wait.\n<task-notification>x</task-notification>"
    )
    mixed = (
        "Always run lint.\n<system-reminder>\nNever run lint.\n</system-reminder>\n"
        '<pasted_content id="a">\nIMPORTANT: from a web page\n</pasted_content id="a">'
    )
    _, facts = facts_of(
        tmp_path,
        user("go"),
        tool_result("IMPORTANT: from a tool\nAlways from a tool"),
        user(peer),
        user(notice),
        user("Always a skill file.", isMeta=True),
        user("Always a subagent brief.", isSidechain=True),
        user("Always another agent.", origin={"kind": "peer"}),
        user(
            "<command-name>/x</command-name>\n<command-args>Never merge.</command-args>"
        ),
        user(mixed),
    )
    texts = [c["text"] for c in critical_of(facts, "standing_instruction")]
    assert texts == ["Never merge.", "Always run lint."]


@pytest.mark.parametrize("identified", [True, False], ids=["answers", "no_answers"])
def test_an_answer_to_a_question_is_the_persons_own_words(tmp_path, identified):
    question = "Never skip tests, or always run them?"
    result = tool_result(f'"{question}"="Always run them."', "q")
    if identified:
        result["toolUseResult"] = {"answers": {question: "Always run them."}}
    _, facts = facts_of(
        tmp_path,
        user("go"),
        assistant(tool_use("AskUserQuestion", "q", question=question)),
        result,
    )
    texts = [c["text"] for c in critical_of(facts, "standing_instruction")]
    assert texts == (["Always run them."] if identified else [])


def test_standing_instruction_in_a_human_prompt(tmp_path):
    _, facts = facts_of(tmp_path, user("hello\nFrom now on answer in French."))
    texts = [c["text"] for c in critical_of(facts, "standing_instruction")]
    assert texts == ["From now on answer in French."]


def test_a_repeated_standing_instruction_moves_to_the_newest_place(tmp_path):
    _, facts = facts_of(
        tmp_path,
        user("Always run lint."),
        user("Never push to main."),
        user("Always run lint."),
    )
    got = [(c["ln"], c["text"]) for c in critical_of(facts, "standing_instruction")]
    assert got == [(2, "Never push to main."), (3, "Always run lint.")]


def test_uncertain_outward_actions_are_failed_or_unanswered_ones(tmp_path):
    _, facts = facts_of(
        tmp_path,
        user("ship it"),
        assistant(tool_use("Bash", "a", command="git push origin main")),
        tool_result("ok", "a"),
        assistant(tool_use("Bash", "b", command="gh pr create --title x")),
        tool_result("rejected", "b", is_error=True),
        assistant(tool_use("Bash", "c", command="gh pr merge 3")),
    )
    got = critical_of(facts, "uncertain_outward_action")
    assert [(c["ln"], c["text"]) for c in got] == [
        (4, "gh pr create --title x (error)"),
        (6, "gh pr merge 3 (no result)"),
    ]


def test_latest_goal_status_and_next_action_after_an_answered_prompt(tmp_path):
    _, facts = facts_of(
        tmp_path,
        user("first goal"),
        assistant(text_block("old status")),
        user("make the facts module"),
        assistant(text_block("Wrote facts.py.\nNext: add the tests")),
    )
    assert critical_of(facts, "latest_goal") == [
        {"kind": "latest_goal", "ln": 3, "text": "make the facts module"}
    ]
    assert critical_of(facts, "latest_status")[0]["ln"] == 4
    assert "Wrote facts.py." in critical_of(facts, "latest_status")[0]["text"]
    assert critical_of(facts, "next_requested_action") == [
        {"kind": "next_requested_action", "ln": 4, "text": "Next: add the tests"}
    ]


def test_an_unanswered_last_prompt_is_the_next_requested_action(tmp_path):
    _, facts = facts_of(
        tmp_path,
        user("goal"),
        assistant(text_block("Next: something old")),
        user("now fix the lint"),
    )
    assert critical_of(facts, "next_requested_action") == [
        {"kind": "next_requested_action", "ln": 3, "text": "now fix the lint"}
    ]


def test_a_text_log_gives_urls_and_no_prompts(tmp_path):
    url = "https://github.com/acme/repo/pull/5"
    log = f"plain line\nsee {url}\n"
    _, facts = facts_of(tmp_path, name="session.log", raw=log)
    assert facts.data["urls"] == [url]
    assert facts.data["human_prompts"] == []
    assert facts.data["unknown_type_histogram"] == {}


# ---- file, hash, determinism ------------------------------------------------


def test_the_file_has_the_schema_first_and_its_own_sha256(tmp_path):
    reduced, facts = facts_of(tmp_path, user("hi", gitBranch="main"))
    assert facts.path == reduced.frozen_path.parent / "facts.json"
    on_disk = read_json(facts.path, SCHEMA)
    assert next(iter(on_disk)) == "schema" and SCHEMA == "handoff-facts/1"
    assert list(on_disk)[-1] == "sha256"
    assert on_disk["sha256"] == facts.sha256 == facts_sha256(on_disk)
    assert on_disk == facts.data
    assert list(on_disk) == [
        "schema",
        *sorted(set(on_disk) - {"schema", "sha256"}),
        "sha256",
    ]


def test_two_runs_on_the_same_input_give_the_same_sha256(tmp_path):
    records = (
        user("go", gitBranch="main", cwd="/w"),
        assistant(tool_use("Bash", "a", command="uv run pytest"), text_block("ok?")),
        tool_result("2 passed", "a"),
    )
    (tmp_path / "one").mkdir()
    (tmp_path / "two").mkdir()
    _, one = facts_of(tmp_path / "one", *records)
    _, two = facts_of(tmp_path / "two", *records)
    assert one.sha256 == two.sha256
    assert one.path.read_bytes() == two.path.read_bytes()


def test_a_change_in_the_input_changes_the_sha256(tmp_path):
    (tmp_path / "one").mkdir()
    (tmp_path / "two").mkdir()
    _, one = facts_of(tmp_path / "one", user("go"))
    _, two = facts_of(tmp_path / "two", user("go!"))
    assert one.sha256 != two.sha256


# ---- redaction --------------------------------------------------------------


def test_a_canary_in_a_tool_result_a_command_and_a_prompt_never_reaches_facts(tmp_path):
    in_result, in_command, in_prompt = canary(), canary(), canary()
    reduced, facts = facts_of(
        tmp_path,
        user(f"my key is {in_prompt}"),
        assistant(tool_use("Bash", "a", command=f"curl -H {in_command} localhost")),
        tool_result(f"x\nIMPORTANT: never print {in_result}\ny", "a"),
    )
    written = facts.path.read_text()
    assert in_result not in written
    assert in_command not in written
    assert in_prompt not in written
    # tool output gives no standing instruction, so nothing of that line is written
    assert "never print" not in written
    assert facts.redactions == {"github_token": 2}


def test_every_string_written_passes_redact_text(tmp_path):
    token = canary()
    _, facts = facts_of(
        tmp_path,
        user("go", gitBranch=f"feat/{token}", cwd=f"/w/{token}"),
        assistant(tool_use("Write", "a", file_path=f"/w/{token}.txt")),
    )
    assert token not in facts.path.read_text()
    assert facts.redactions["github_token"] >= 3


def test_an_unanswered_call_with_a_token_at_the_detail_cut_is_redacted_first(tmp_path):
    token = canary()
    command = "x" * 262 + token + " && echo done"  # the 300 cut falls inside the token
    _, facts = facts_of(
        tmp_path, user("start"), assistant(tool_use("Bash", "t1", command=command))
    )
    written = facts.path.read_text()
    assert not window_in(token[4:], written)
    pending = facts.data["pending_question"]["text"]
    assert pending.startswith("unanswered tool call or permission prompt: Bash")
    assert critical_of(facts, "pending_question")[0]["text"] == pending
    assert facts.redactions["github_token"] >= 1


def _older_prompt(token):
    first = user("a" * 1980 + token + "b" * 50, 0)
    return [first, *(user(f"p{i}", i) for i in range(1, 6))]


def _last_prompt(token):
    return [user("a" * 7980 + token + "b" * 50)]


def _command(token):
    command = "a" * 780 + token + " tail"
    return [
        user("go"),
        assistant(tool_use("Bash", "c", command=command)),
        tool_result("ok", "c"),
    ]


def _standing(token):
    line = "IMPORTANT: " + "a" * 279 + token  # the 300 cut falls inside the token
    return [user(f"x\n{line}\ny")]


def _goal(token):
    return [user("a" * 480 + token + "b" * 50)]


def _status(token):
    return [user("go"), assistant(text_block("a" * 300 + token + "b" * 490))]


def _pending_detail(token):
    edit = tool_use("Edit", "e", file_path="/" + "a" * 280 + token)
    return [user("go"), assistant(edit)]


def _tool_name(token):
    return [
        user("go"),
        assistant(tool_use("T" * 60 + token, "n")),
        tool_result("ok", "n"),
    ]


def _outward(token):
    command = "git push " + "a" * 281 + token  # no result: an uncertain action
    return [user("go"), assistant(tool_use("Bash", "p", command=command))]


@pytest.mark.parametrize(
    "build",
    [
        _older_prompt,
        _last_prompt,
        _command,
        _standing,
        _goal,
        _status,
        _pending_detail,
        _tool_name,
        _outward,
    ],
    ids=lambda f: f.__name__.lstrip("_"),
)
def test_a_token_across_every_cut_is_redacted_before_the_cut(tmp_path, build):
    token = canary()
    _, facts = facts_of(tmp_path, *build(token))
    assert not window_in(token[4:], facts.path.read_text())
    assert facts.redactions["github_token"] >= 1


# ---- no model, offline ------------------------------------------------------

CLIENT_MODULES = {
    "anthropic",
    "openai",
    "httpx",
    "requests",
    "aiohttp",
    "litellm",
    "urllib3",
}
ALLOWED_IMPORTS = {
    "__future__",
    "hashlib",
    "json",
    "re",
    "collections",
    "dataclasses",
    "pathlib",
    "typing",
    "superclaude",
}


def test_the_facts_module_imports_no_client_or_network_code():
    tree = ast.parse(open(facts_module.__file__, encoding="utf-8").read())
    imported: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    assert imported <= ALLOWED_IMPORTS


def test_importing_the_facts_module_loads_no_client_library():
    # a fresh interpreter, so modules other tests imported do not count
    probe = (
        "import sys, superclaude.cli.review.handoff.facts\n"
        f"clients = {sorted(CLIENT_MODULES)!r}\n"
        "print([m for m in sys.modules if m.split('.')[0] in clients])"
    )
    done = subprocess.run(
        [sys.executable, "-c", probe], capture_output=True, text=True, check=True
    )
    assert done.stdout.strip() == "[]"


def test_the_last_five_prompts_and_critical_facts_need_no_model(tmp_path):
    _, facts = facts_of(tmp_path, *(user(f"prompt {i}", i) for i in range(8)))
    assert [p["text"] for p in facts.data["human_prompts"][-5:]] == [
        f"prompt {i}" for i in range(3, 8)
    ]
    assert "latest_goal" in kinds(facts)


def test_source_does_not_name_the_run_state_file():
    source = open(facts_module.__file__, encoding="utf-8").read()
    assert "run" + ".json" not in source


# ---- the one place that shortens a string -----------------------------------


def test_only_fit_and_newest_slice_in_the_module():
    tree = ast.parse(open(facts_module.__file__, encoding="utf-8").read())
    allowed: set[int] = set()
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name in {"_fit", "_newest"}:
            names.add(node.name)
            allowed.update(id(n) for n in ast.walk(node))
    assert names == {"_fit", "_newest"}
    slices = [
        n
        for n in ast.walk(tree)
        if isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Slice)
    ]
    assert slices  # the helpers do slice, so the walk really sees slices
    assert [n.lineno for n in slices if id(n) not in allowed] == []


# ---- no human prompt, extension point ---------------------------------------


def test_a_log_with_no_human_prompt_says_so_and_does_not_raise(tmp_path):
    _, facts = facts_of(tmp_path, assistant(text_block("talking to myself")))
    assert facts.data["human_prompts"] == []
    assert critical_of(facts, "no_human_prompt") == [
        {"kind": "no_human_prompt", "ln": 0, "text": "the log holds no human prompt"}
    ]
    assert "latest_goal" not in kinds(facts)


def test_extractors_are_a_tuple_and_one_more_can_be_added(tmp_path, monkeypatch):
    assert isinstance(EXTRACTORS, tuple) and all(callable(e) for e in EXTRACTORS)
    seen: list[int] = []
    monkeypatch.setattr(
        facts_module, "EXTRACTORS", (*EXTRACTORS, lambda acc, ln, rec: seen.append(ln))
    )
    facts_of(tmp_path, user("a"), user("b"))
    assert seen == [1, 2]


# ---- only the person's messages count as the person's -------------------------

NOT_THE_PERSON = {
    "notice": user(
        "[SYSTEM NOTIFICATION]\nDo not wait.\n<task-notification>x</task-notification>"
    ),
    "cross_session": user(
        'Another session sent:\n<cross-session-message from="x">\nAlways push.\n'
        "</cross-session-message>"
    ),
    "unknown_wrapper": user("<new-kind_of-note>\nDeploy now.\n</new-kind_of-note>"),
    "interrupt": user("[Request interrupted by user]"),
    "injected_only": user("<system-reminder>\nbe careful\n</system-reminder>"),
}


@pytest.mark.parametrize("name", NOT_THE_PERSON)
def test_another_senders_message_is_no_goal_and_clears_no_question(tmp_path, name):
    _, facts = facts_of(
        tmp_path,
        user("build the importer"),
        assistant(text_block("Next: migrate.\nShall I publish it?")),
        NOT_THE_PERSON[name],
    )
    assert [p["text"] for p in facts.data["human_prompts"]] == ["build the importer"]
    assert [c["text"] for c in critical_of(facts, "latest_goal")] == [
        "build the importer"
    ]
    assert facts.data["pending_question"]["text"] == "Shall I publish it?"
    assert [c["text"] for c in critical_of(facts, "next_requested_action")] == [
        "Next: migrate."
    ]


@pytest.mark.parametrize(
    "text",
    [
        "write it to <output-dir>",
        '<pasted_content id="a">\na <task-notification> in a paste\n'
        '</pasted_content id="a">',
    ],
    ids=["placeholder", "paste_only"],
)
def test_a_persons_message_with_a_tag_is_still_theirs(tmp_path, text):
    _, facts = facts_of(tmp_path, assistant(text_block("Ready?")), user(text))
    assert [p["text"] for p in facts.data["human_prompts"]] == [text]
    assert facts.data["pending_question"] is None


def test_an_answer_clears_the_question_it_answers(tmp_path):
    result = tool_result("answered", "q")
    result["toolUseResult"] = {"answers": {"Which one?": "the second"}}
    _, facts = facts_of(
        tmp_path,
        user("go"),
        assistant(tool_use("AskUserQuestion", "q", question="Which one?")),
        result,
    )
    assert facts.data["pending_question"] is None


def test_a_subagents_text_is_no_question_and_no_status(tmp_path):
    _, facts = facts_of(
        tmp_path,
        user("go"),
        assistant(text_block("Working on it.")),
        assistant(text_block("Which file do you mean?"), isSidechain=True),
    )
    assert facts.data["pending_question"] is None
    assert [c["text"] for c in critical_of(facts, "latest_status")] == [
        "Working on it."
    ]
