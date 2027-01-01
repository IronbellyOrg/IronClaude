"""Issue 1323: the halt code and the check of a relayed Ruling, on stand-in ledgers and transcripts."""

from __future__ import annotations

import json
import os
import subprocess

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import decision_store
from superclaude.cli.asks.commands import asks_group
from superclaude.cli.engine.digest import project_folder_key

HEADER = "# implement ledger — source: ./plan.md — created: 2027-01-01T00:00:00Z"
START = "T2: start sha=" + "a" * 40
BLOCKED = (
    "T2: blocked verdict=missing ac=T2.AC1 evidence=T2.AC1 "
    "extras=lint:skip,typecheck:skip,test:skip files=a.py"
)
COMPLETE = BLOCKED.replace("blocked", "complete")
HALT = "T2: halt review=2 reason=budget"
RETRY = "T2: retry n=3 step=open checkpoint=" + "b" * 40 + " tier=unknown"
RULING = "T2: Ruling: accept T2 — why — cost"


def run(*args) -> tuple[int, dict]:
    result = CliRunner().invoke(asks_group, [str(a) for a in args])
    return result.exit_code, json.loads(result.stdout)


def write_ledger(folder, *records, header=HEADER):
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "progress.md"
    path.write_text("\n".join([header, *records]) + "\n", encoding="utf-8")
    return path


def code_of(ledger, task="T2") -> str:
    status, out = run("halt-code", "--ledger", ledger, "--task", task)
    assert status == 0, out
    return out["codes"][task]


@pytest.mark.parametrize(
    "records",
    [
        (),
        (START,),
        (START, BLOCKED, RETRY),
        (START, BLOCKED, HALT, BLOCKED),
        (START, BLOCKED, RETRY, BLOCKED),
        (START, BLOCKED, START),
        (START, BLOCKED, COMPLETE),
        (START, BLOCKED, RULING),
        (START, BLOCKED, HALT, RULING),
        (START, "T2: blocked"),
        (START, BLOCKED, "T2: blocked"),
        (START, BLOCKED[: -len(" files=a.py")]),
        (START, BLOCKED, "T2: halt"),
        (START, BLOCKED, "T2: blocked\tverdict=missing"),
        (START, BLOCKED, "T2: halt\treview=2 reason=budget"),
        (START, BLOCKED, " " + BLOCKED),
        (START, BLOCKED, HALT, RULING, HALT),
        ("T2: start sha=", BLOCKED),
        (START, BLOCKED, "T2: start sha=abc", BLOCKED),
    ],
)
def test_a_task_that_is_not_halted_now_gets_no_code(tmp_path, records):
    ledger = write_ledger(tmp_path / "pkg", *records)
    before = ledger.read_bytes()
    status, out = run("halt-code", "--ledger", ledger, "--task", "T2")
    assert (status, out["reason"]) == (2, "not_halted")
    assert ledger.read_bytes() == before


def test_managed_and_legacy_ledgers_give_codes_that_name_one_stop(tmp_path):
    managed = write_ledger(tmp_path / "TASK-WF-a-20270101-000000", START, BLOCKED)
    legacy = write_ledger(
        tmp_path / ".dev" / "implement" / "notes-0a1b", START, BLOCKED
    )
    code = code_of(managed)
    assert code.startswith("h-") and len(code) == 10
    assert code_of(legacy) != code  # same task id, other run

    write_ledger(managed.parent, START, BLOCKED, "T3: start sha=" + "c" * 40)
    assert code_of(managed) == code  # another task's lines change nothing

    write_ledger(managed.parent, START, BLOCKED, HALT)
    first = code_of(managed)
    write_ledger(managed.parent, START, BLOCKED, HALT, BLOCKED, HALT)
    assert code_of(managed) != first  # a second halt is a new stop
    write_ledger(managed.parent, START, BLOCKED, HALT, START, BLOCKED)
    assert code_of(managed)  # a halt from before the latest start does not count


def test_prefix_task_ids_do_not_share_records(tmp_path):
    ledger = write_ledger(tmp_path / "pkg", START, BLOCKED.replace("T2", "T12"))
    assert (
        run("halt-code", "--ledger", ledger, "--task", "T1")[1]["reason"]
        == "not_halted"
    )


def test_halt_code_input_faults(tmp_path):
    status, out = run("halt-code", "--ledger", tmp_path / "none.md", "--task", "T2")
    assert (status, out["reason"]) == (3, "ledger_unreadable")
    bad = tmp_path / "bad.md"
    bad.write_bytes(b"\xff\n")
    assert run("halt-code", "--ledger", bad, "--task", "T2")[0] == 3
    status, out = run("halt-code", "--ledger", bad, "--task", "2")
    assert (status, out["reason"]) == (2, "bad_request")
    assert list(tmp_path.iterdir()) == [bad]


def test_the_code_ignores_file_time_and_nothing_is_written(tmp_path):
    ledger = write_ledger(tmp_path / "pkg", START, BLOCKED)
    before, code = ledger.read_bytes(), code_of(ledger)
    os.utime(ledger, (0, 0))
    assert code_of(ledger) == code
    assert ledger.read_bytes() == before
    assert ledger.stat().st_mtime == 0
    assert list(ledger.parent.iterdir()) == [ledger]


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads any file")
def test_a_ledger_without_read_permission_exits_3(tmp_path):
    ledger = write_ledger(tmp_path / "pkg", START, BLOCKED)
    ledger.chmod(0)
    status, out = run("halt-code", "--ledger", ledger, "--task", "T2")
    assert (status, out["reason"]) == (3, "ledger_unreadable")


# --- verify-relay ----------------------------------------------------------------------------

SESSION = "11111111-2222-3333-4444-555555555555"
REPLY_ID = "reply-0001"
BLOCKED3 = BLOCKED.replace("T2", "T3")
START3 = START.replace("T2", "T3")
SCOPE2, SCOPE3 = "missing pagination", "missing sort order"


class Relay:
    """A stand-in Coordinator checkout, its saved conversation and one halted ledger."""

    def __init__(self, tmp_path, monkeypatch):
        self.tmp = tmp_path
        monkeypatch.setenv("HOME", str(tmp_path / "home"))
        self.checkout = tmp_path / "Coordinator"
        subprocess.run(
            ["git", "init", "-q", "-b", "Coordinator", str(self.checkout)], check=True
        )
        subprocess.run(
            [
                "git",
                "-C",
                str(self.checkout),
                "remote",
                "add",
                "origin",
                "https://github.com/example/proj.git",
            ],
            check=True,
        )
        monkeypatch.chdir(self.checkout)
        key = project_folder_key(self.checkout.resolve())
        self.folder = tmp_path / "home" / ".claude" / "projects" / key
        self.folder.mkdir(parents=True)
        self.transcript = self.folder / f"{SESSION}.jsonl"
        # the ledger sits in a nested repository, as a plan under the `.dev` submodule does
        nested = self.checkout / ".dev"
        subprocess.run(["git", "init", "-q", str(nested)], check=True)
        self.ledger = write_ledger(nested / "pkg", START, BLOCKED, START3, BLOCKED3)
        self.code2 = code_of(self.ledger)
        self.code3 = code_of(self.ledger, "T3")
        self.line2 = f"accept T2 {self.code2} {SCOPE2}"
        self.line3 = f"accept T3 {self.code3} {SCOPE3}"

    def question(self, *lines, **extra):
        lines = lines or (self.line2, self.line3)
        text = "Both stopped.\n" + "\n".join(f"reply: {line}" for line in lines)
        return {
            "type": "assistant",
            "uuid": f"q-{len(text)}",
            "message": {"content": [{"type": "text", "text": text}]},
            **extra,
        }

    def reply(self, text=None, **extra):
        record = {
            "type": "user",
            "uuid": REPLY_ID,
            "origin": {"kind": "human"},
            "promptSource": "typed",
            "timestamp": "2027-01-01T10:00:00.000Z",
            "message": {"content": self.line2 if text is None else text},
            **extra,
        }
        return {k: v for k, v in record.items() if v is not None}

    def queued(self, text):
        record = self.reply(text, type="attachment", origin=None, promptSource=None)
        record.pop("message")
        record["attachment"] = {
            "type": "queued_command",
            "prompt": text,
            "origin": {"kind": "human"},
        }
        return record

    def save(self, *records):
        rows = [{"cwd": str(self.checkout), "sessionId": SESSION, **r} for r in records]
        self.transcript.write_text(
            "".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8"
        )

    def verify(self, quote=None, tasks=("T2",), **over):
        quote_file = self.tmp / "quote.txt"
        quote_file.write_text(self.line2 if quote is None else quote, encoding="utf-8")
        args = {
            "--session": SESSION,
            "--record": REPLY_ID,
            "--ledger": self.ledger,
            "--quote-file": quote_file,
            **over,
        }
        flat = [x for pair in args.items() for x in pair]
        flat += [x for task in tasks for x in ("--task", task)]
        before = self.ledger.read_bytes()
        status, out = run("verify-relay", *flat)
        assert self.ledger.read_bytes() == before
        return status, out

    def refused(self, reason, **kwargs):
        status, out = self.verify(**kwargs)
        assert (status, out["reason"]) == (2, reason), out
        assert "what" not in out


@pytest.fixture
def relay(tmp_path, monkeypatch):
    return Relay(tmp_path, monkeypatch)


@pytest.mark.parametrize("kind", ["typed", "queued", "attachment", "pasted"])
def test_the_owners_reply_is_proven(relay, kind):
    record = {
        "typed": lambda: relay.reply(),
        "queued": lambda: relay.reply(promptSource="queued"),
        "attachment": lambda: relay.queued(relay.line2),
        "pasted": lambda: relay.reply(
            f'<pasted_content id="ab">\n{relay.line2}\n</pasted_content id="ab">'
        ),
    }[kind]()
    relay.save(relay.question(), record)
    status, out = relay.verify()
    assert status == 0, out
    assert out["what"] == (
        f'relay-proof={SESSION}/{REPLY_ID} date=2027-01-01 quote="{relay.line2}"'
    )
    assert "Both stopped" not in json.dumps(out)


def test_two_tasks_one_reply_in_any_case_and_spacing(relay):
    text = f"ACCEPT  t2 {relay.code2} Missing   pagination.\n\n{relay.line3}"
    relay.save(relay.question(), relay.reply(text))
    status, out = relay.verify(quote=text.replace("\n\n", " "), tasks=("T2", "T3"))
    assert status == 0, out
    assert relay.line3 in out["what"]
    # a partly recorded relay: only one task is still checked
    assert relay.verify(quote=text, tasks=("T3",))[0] == 0


def test_a_shown_older_code_beside_the_current_one_passes(relay):
    old = f"accept T2 h-00000000 {SCOPE2}"
    text = f"{relay.line2}\n{old}"
    relay.save(relay.question(old), relay.question(), relay.reply(text))
    assert relay.verify(quote=text)[0] == 0
    relay.save(relay.question(old), relay.question(), relay.reply(old))
    relay.refused("not_an_acceptance", quote=old)


def test_one_plans_line_does_not_pass_for_another(relay):
    other = write_ledger(relay.tmp / "other", START, BLOCKED)
    line = f"accept T2 {code_of(other)} {SCOPE2}"
    relay.save(relay.question(relay.line2, line), relay.reply(line))
    relay.refused("not_an_acceptance", quote=line)


@pytest.mark.parametrize(
    "text",
    [
        "do not {line}",
        "only after CI is green\n{line}",
        "{line}\nbut not today",
        "{line} please",
        "{line}?",
        "accept T2 {code} missing",
        "accept T2 {code} missing pagination and sorting",
        "accept T12 {code} missing pagination",
        "yes",
        "{line}\naccept T3 {code3} something else",
    ],
)
def test_anything_but_the_shown_lines_refuses(relay, text):
    text = text.format(line=relay.line2, code=relay.code2, code3=relay.code3)
    relay.save(relay.question(), relay.reply(text))
    relay.refused("not_an_acceptance", quote=text)


@pytest.mark.parametrize("scope", ["pagination", "missing pagination — later"])
def test_a_shown_one_word_or_separator_scope_refuses(relay, scope):
    line = f"accept T2 {relay.code2} {scope}"
    relay.save(relay.question(line), relay.reply(line))
    relay.refused("not_an_acceptance", quote=line)


@pytest.mark.parametrize("second", ["{line}", "ACCEPT  T2 {code} missing pagination."])
def test_a_repeated_reply_line_refuses(relay, second):
    text = f"{relay.line2}\n{second.format(line=relay.line2, code=relay.code2)}"
    relay.save(relay.question(), relay.reply(text))
    relay.refused("not_an_acceptance", quote=text)


def test_every_named_task_needs_its_line(relay):
    relay.save(relay.question(), relay.reply())
    relay.refused("not_an_acceptance", tasks=("T2", "T3"))


@pytest.mark.parametrize(
    "change",
    [
        {"promptSource": "suggestion_accepted"},
        {"promptSource": "sdk"},
        {"promptSource": None},
        {"origin": None},
        {"origin": {"kind": "peer"}},
        {"origin": {"kind": "task-notification"}},
        {"type": "assistant"},
        {"isSidechain": True},
        {"isMeta": True},
        {"isCompactSummary": True},
        {"timestamp": None},
        {"message": {"content": [{"type": "tool_result", "content": "x"}]}},
    ],
    ids=str,
)
def test_a_record_that_is_not_the_persons_refuses(relay, change):
    record = {**relay.reply(), **change}
    relay.save(relay.question(), {k: v for k, v in record.items() if v is not None})
    relay.refused("not_owner_message")


@pytest.mark.parametrize(
    "prefix", ["[coordinator] ", "[ASK-RELAY] x\n", "<task-notification>\n"]
)
def test_machine_text_refuses_even_with_human_fields(relay, prefix):
    relay.save(relay.question(), relay.reply(prefix + relay.line2))
    relay.refused("not_owner_message", quote=prefix + relay.line2)


def test_a_program_typed_line_with_human_fields_passes_the_known_gap(relay):
    """Known gap: a program typing into the coordinator's terminal leaves a human record."""
    relay.save(relay.question(), relay.reply())
    assert relay.verify()[0] == 0


def test_the_question_must_be_the_coordinators_and_come_first(relay):
    relay.save(relay.reply())
    relay.refused("question_not_shown")
    relay.save(relay.reply(), relay.question())
    relay.refused("question_not_shown")
    relay.save(relay.question(isSidechain=True), relay.reply())
    relay.refused("question_not_shown")
    relay.save(relay.question(type="user"), relay.reply())
    relay.refused("question_not_shown")


@pytest.mark.parametrize("word", ["pagination", "missing"])
def test_a_changed_or_partial_quote_refuses(relay, word):
    relay.save(relay.question(), relay.reply())
    relay.refused("quote_mismatch", quote=relay.line2.replace(word, "x"))
    text = f"{relay.line2}\n{relay.line3}"
    relay.save(relay.question(), relay.reply(text))
    relay.refused("quote_mismatch", quote=relay.line2, tasks=("T2", "T3"))


def test_file_faults(relay):
    relay.refused("no_transcript")  # no file yet
    relay.save(relay.question(), relay.reply())
    relay.refused("bad_request", **{"--session": "../x"})
    relay.refused("record_not_found", **{"--record": "nope"})
    relay.refused("record_repeated", **{"--record": _twice(relay)})
    relay.save(relay.question(), relay.reply(cwd=str(relay.tmp)))
    relay.refused("no_transcript")
    relay.save(relay.question(), relay.reply(sessionId="other"))
    relay.refused("no_transcript")

    relay.save(relay.question(), relay.reply())
    real = relay.tmp / "real.jsonl"
    relay.transcript.rename(real)
    relay.transcript.symlink_to(real)
    relay.refused("no_transcript")
    relay.transcript.unlink()
    real.rename(relay.transcript)
    moved = relay.tmp / "moved"
    relay.folder.rename(moved)
    relay.folder.symlink_to(moved)
    relay.refused("no_transcript")


def _twice(relay) -> str:
    relay.save(relay.question(), relay.reply(), relay.reply())
    return REPLY_ID


def test_what_cannot_be_read_exits_3(relay, monkeypatch):
    relay.save(relay.question(), relay.reply())
    status, out = relay.verify(**{"--quote-file": relay.tmp / "none"})
    assert (status, out["reason"]) == (3, "quote_unreadable")
    monkeypatch.chdir(
        relay.ledger.parent
    )  # the nested repository: no Coordinator there
    status, out = relay.verify()
    assert (status, out["reason"]) == (3, "coordinator_checkout_missing")
    monkeypatch.chdir(relay.checkout)
    monkeypatch.setattr(
        decision_store,
        "coordinator_checkout",
        lambda *a: decision_store.Failure("coordinator_checkout_ambiguous"),
    )
    status, out = relay.verify()
    assert (status, out["reason"]) == (3, "coordinator_checkout_ambiguous")


def test_a_ruling_written_before_the_halt_does_not_count(tmp_path):
    ledger = write_ledger(tmp_path / "pkg", START, BLOCKED, RULING, HALT)
    assert code_of(ledger).startswith("h-")
