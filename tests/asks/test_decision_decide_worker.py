"""The read-only proof that an asking session is a worker of this coordinator (issue 1685)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from superclaude.cli.asks import decide_worker as dw
from superclaude.cli.asks import relay
from superclaude.cli.sweep import probes

RUN = "run_194a4f5c4a71"
SESSION = "ef02e7d9-4562-4bd8-821e-4b0e741b95ac"
DISPATCH = "ctx_a30f28c51a52"
HANDLE = "term_21a6c802-fac2-4e38-bb22-7de2847ca2ec"
CHECKOUT = "/home/u/worktrees/IronClaude/issue-1220"
ASKED = "2026-12-24T10:00:00Z"
ASK_ID = f"ask1:{SESSION}:rec:3bb10f7d-a74a-48d7-a113-31e27cf8cd0f#0"
PREAMBLE = (
    "You are working inside Orca.\nYour task ID is: task_1\n"
    f"orca orchestration send --task-id task_1 --dispatch-id {DISPATCH}\n"
)


def user(text, at="2026-12-24T09:00:00Z", **extra):
    return {
        "type": "user",
        "uuid": "u",
        "timestamp": at,
        "message": {"role": "user", "content": text},
        **extra,
    }


def queued(text, at="2026-12-24T09:59:00Z"):
    return {
        "type": "attachment",
        "timestamp": at,
        "attachment": {
            "type": "queued_command",
            "prompt": text,
            "origin": {"kind": "human"},
        },
    }


def tool_use(name, tool_id="t1"):
    return {
        "type": "assistant",
        "timestamp": "2026-12-24T09:58:00Z",
        "message": {"content": [{"type": "tool_use", "id": tool_id, "name": name}]},
    }


def tool_result(text, tool_id="t1", at="2026-12-24T09:59:00Z"):
    block = {"type": "tool_result", "tool_use_id": tool_id, "content": text}
    return user([block, {"type": "text", "text": text}], at)


def pasted(body):
    return f'\n\n<pasted_content id="9618">\n{body}\n</pasted_content id="9618">\n'


def worker(dispatch=DISPATCH, path=CHECKOUT, state="retained", handle=HANDLE):
    """A row in the shape of the live short ``worker-list`` reply."""
    return {
        "dispatchId": dispatch,
        "taskId": "task_1",
        "state": "succeeded",
        "terminal": handle,
        "terminalState": state,
        "workspace": f"de550e99-fa3c-42e2-abfe-1d092771c759::{path}",
    }


class Orca:
    """A fake ``worker-list`` answering in the live short shape, one page per entry."""

    def __init__(self, *pages, code=0):
        self.pages = list(pages) or [[worker()]]
        self.code = code
        self.calls: list[list[str]] = []

    def __call__(self, argv):
        self.calls.append(argv)
        index = len(self.calls) - 1
        result = {"workers": self.pages[index]}
        if index + 1 < len(self.pages):
            result["nextCursor"] = f"page{index + 2}"
        return self.code, json.dumps({"ok": True, "result": result})


class World:
    def __init__(self, root: Path):
        self.projects = root / "projects"
        self.tabs = root / "tabs"
        self.tabs.mkdir()
        self.transcript(user(PREAMBLE))
        self.tab()

    def transcript(self, *records, checkout=CHECKOUT):
        folder = self.projects / relay._project_key(checkout)
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"{SESSION}.jsonl"
        path.write_text("".join(json.dumps(r) + "\n" for r in records))
        return path

    def tab(self, session=SESSION, folder=CHECKOUT, handle=HANDLE):
        (self.tabs / "pane").write_text(f"{session}\n{folder}\n{handle}\n")

    def prove(self, orca=None, resolve=lambda: RUN, **row):
        return dw.prove(
            {
                "ask_id": ASK_ID,
                "worktree": "issue-1220",
                "asked_at": ASKED,
                **row,
            },
            resolve_run=resolve,
            runner=orca or Orca(),
            projects=self.projects,
            tab_dir=self.tabs,
        )


@pytest.fixture
def world(tmp_path):
    return World(tmp_path)


def test_a_worker_is_proven_and_only_the_worker_list_is_read(world):
    orca = Orca()
    proof = world.prove(orca)
    assert (proof.dispatch, proof.terminal) == (DISPATCH, HANDLE)
    assert not proof.released and not proof.person_typed
    assert [argv[:2] for argv in orca.calls] == [["orchestration", "worker-list"]]


def test_the_default_run_lookup_asks_only_for_the_bound_run(monkeypatch):
    seen = []
    monkeypatch.setattr(probes, "bind_run", lambda budget: seen.append(1) or RUN)
    assert dw.default_run() == RUN and seen == [1]


def test_a_worker_on_the_second_page_is_proven(world):
    orca = Orca([worker("ctx_000000000000")], [worker()])
    assert world.prove(orca).dispatch == DISPATCH
    assert orca.calls[1][-2:] == ["--cursor", "page2"]


def test_a_released_worker_is_proven_and_reported_released(world):
    proof = world.prove(Orca([worker(state="released")]))
    assert proof.dispatch == DISPATCH and proof.released


def test_a_preamble_that_arrived_while_the_session_was_busy_counts(world):
    world.transcript(queued(PREAMBLE))
    assert world.prove().dispatch == DISPATCH


@pytest.mark.parametrize(
    "records",
    [
        [user("please look at this")],
        [user("read it"), tool_result(PREAMBLE)],
        [user(PREAMBLE, isMeta=True)],
        [user(PREAMBLE, isCompactSummary=True)],
    ],
    ids=["owner", "tool-result", "meta", "summary"],
)
def test_a_session_without_its_own_preamble_is_refused(world, records):
    world.transcript(*records)
    assert world.prove().dispatch is None


@pytest.mark.parametrize(
    "tab",
    [{"handle": "term_other"}, {"session": "other"}, {"folder": "/elsewhere"}],
)
def test_a_session_with_no_tab_record_for_the_terminal_is_refused(world, tab):
    world.tab(**tab)
    assert world.prove().dispatch is None


@pytest.mark.parametrize(
    "rows",
    [
        [worker("ctx_000000000000")],
        [worker(), worker()],
        [worker(path="/home/u/worktrees/IronClaude/issue-9")],
        [worker(path="/home/u/worktrees/Other/issue-1220")],
    ],
    ids=["not-in-run", "twice", "other-checkout", "other-project"],
)
def test_a_dispatch_the_run_does_not_tie_to_the_checkout_is_refused(world, rows):
    assert world.prove(Orca(rows)).dispatch is None


def test_the_coordinator_checkout_is_never_a_worker(world):
    path = "/home/u/worktrees/IronClaude/Coordinator"
    world.projects = world.projects.parent / "projects2"
    world.transcript(user(PREAMBLE), checkout=path)
    world.tab(folder=path)
    proof = world.prove(Orca([worker(path=path)]), worktree="Coordinator")
    assert proof.dispatch is None


def test_no_run_bound_and_a_failing_worker_list_are_refused(world):
    def unbound():
        raise probes.BindingError("no Run bound: pass --run <id>")

    assert world.prove(resolve=unbound).why == "no Run bound"
    assert world.prove(Orca(code=1)).dispatch is None


def test_an_unavailable_service_is_not_reported_as_no_run_bound(world):
    def unavailable():
        raise probes.BindingError(
            "Orca unavailable (timeout); no Run binding could be established: pass --run <id>"
        )

    proof = world.prove(resolve=unavailable)
    assert proof.dispatch is None
    assert (
        proof.why == "Orca unavailable (timeout); no Run binding could be established"
    )


@pytest.mark.parametrize(
    "line",
    # nested objects, not lists: a list that parsed would be refused as not-an-object anyway
    ['{"type": "user", "mess', "[1]", '{"a":' * 100_000 + "1" + "}" * 100_000],
    ids=["cut-off", "not-an-object", "nested-too-deep"],
)
def test_a_conversation_with_a_damaged_line_is_refused(world, line):
    path = world.transcript(user(PREAMBLE))
    path.write_text(path.read_text() + line + "\n")
    assert world.prove().dispatch is None


def test_two_conversations_or_no_session_are_refused(world):
    world.transcript(user(PREAMBLE), checkout="/elsewhere")
    assert world.prove().dispatch is None
    assert world.prove(ask_id="ask1:nothing").dispatch is None


@pytest.mark.parametrize(
    "record",
    [
        user("yes do that", "2026-12-24T10:01:00Z"),
        user("yes do that", "2026-12-24T09:46:00Z"),
        user("continue", "2026-12-24T10:01:00Z"),
        user("<command-name>/clear</command-name>", "2026-12-24T10:01:00Z"),
        user("[Request interrupted by user]", "2026-12-24T10:01:00Z"),
        user(pasted("my own long text"), "2026-12-24T10:01:00Z"),
        user("half [coordinator] For your question q-ab12cd: yes", ASKED),
        {k: v for k, v in user("hello").items() if k != "timestamp"},
        queued("stop, use the other one"),
    ],
)
def test_a_person_record_from_the_window_on_counts(world, record):
    world.transcript(user(PREAMBLE), record)
    assert world.prove().person_typed


def test_a_queued_message_marked_meta_is_neither_the_persons_nor_an_assignment(world):
    peer = queued('<agent-message from="a1">done</agent-message>')
    quoted = queued(PREAMBLE.replace(DISPATCH, "ctx_000000000000"))
    for record in (peer, quoted):
        record["attachment"]["isMeta"] = True
    world.transcript(user(PREAMBLE), peer, quoted)
    proof = world.prove()
    assert proof.dispatch == DISPATCH and not proof.person_typed


def test_an_answer_picked_in_the_question_tool_counts(world):
    world.transcript(
        user(PREAMBLE), tool_use("AskUserQuestion"), tool_result("option two")
    )
    assert world.prove().person_typed


@pytest.mark.parametrize(
    "record",
    [
        user("yes do that", "2026-12-24T09:44:00Z"),
        user(PREAMBLE, "2026-12-24T09:59:00Z"),
        user("\nYou have 1 orchestration message. Run it.", ASKED),
        user("[coordinator] go on", ASKED),
        user(pasted("[coordinator] go on"), ASKED),
        user("This session is being continued", ASKED, isCompactSummary=True),
        user("Another Claude session sent a message: hi", ASKED),
        user("<task-notification>done</task-notification>", ASKED),
        tool_result("ok"),
    ],
)
def test_automated_and_older_records_do_not_count(world, record):
    world.transcript(user(PREAMBLE), tool_use("Bash"), record)
    assert not world.prove().person_typed


def test_a_question_with_no_time_counts_as_typed(world):
    assert world.prove(asked_at=None).person_typed
