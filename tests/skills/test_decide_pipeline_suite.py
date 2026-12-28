"""The pipeline test suite of the Decide spec, section 12 (items 1 to 13, 15 and 16), with the
stage-timeout and call-cap stop of section 11.

Each group is one scenario and one mutation case. The scenario shows that the code under test
refuses or reports what it should. The mutation case takes that protection away and runs the same
scenario, which must then fail. All material is invented.
"""

from __future__ import annotations

import ast
import copy
import json
import re
import shutil
from collections.abc import Callable
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review import manifest as mf
from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import (
    blindread,
    cards,
    claims,
    collision,
    debate,
    evidence,
    models,
    record,
    render,
    run,
)
from tests.review import test_review_manifest as engine
from tests.review.decide.test_cards import (
    SKILL,
    TEMPLATE,
    card,
    check_claims,
    cli,
    entries,
    read,
    replies,
    walk,
    write,
)
from tests.review.decide.test_run import model_row, models_file
from tests.skills.test_decide_dispatch import TOO_OLD
from tests.skills.test_decide_protocol import (
    FIXTURES,
    GREEN,
    Run,
    comment_entry,
    searched,
)

SOURCE = SKILL.parents[1]  # the `superclaude` package
SOURCE_ROOT = SOURCE  # what the exit-code scan reads
READER_AGENT = SOURCE / "agents/decide-reader.md"

GROUPS: dict[str, tuple[Callable[..., None], Callable[..., None]]] = {}


def group(name: str, remove: Callable[[pytest.MonkeyPatch, Path], None]):
    """Registers a scenario with the mutation that removes what protects it."""

    def add(scenario: Callable[[Path, pytest.MonkeyPatch], None]):
        GROUPS[name] = (scenario, remove)
        return scenario

    return add


def without(module: Any, name: str, stand_in: Any):
    return lambda patch, _: patch.setattr(module, name, stand_in)


# ---- run folders ----


def decision(decision_id: str) -> dict[str, Any]:
    return {
        "id": decision_id,
        "title": "Shed colour",
        "question": "Which colour should the shed be?",
        "options": [{"id": "o1", "text": "bare"}, {"id": "o3", "text": "green"}],
    }


def build(
    out: Path,
    made: list[dict[str, Any]],
    ids: list[str] | None = None,
    quoted: list[dict[str, Any]] | None = None,
    **request: Any,
) -> Path:
    """A run folder with these cards, one decision for each id and the evidence entries."""
    (out / "cards").mkdir(parents=True, exist_ok=True)
    for data in made:
        write(out, data)
    ids = [c["id"] for c in made] if ids is None else ids
    (out / "request.json").write_text(
        json.dumps(
            {
                "schema": "decide-request/1",
                "run_id": "r1",
                "output_dir": str(out),
                "repo": contract.REPO,
                "decisions": [decision(i) for i in ids],
                "config": "standard",
                **request,
            }
        )
    )
    first = {
        "id": "e1",
        "snapshot": "snapshots/e1.txt",
        "source": "/invented/a.md",
        "label": "Unverified",
        "quotation": "The shed is to be green.",
    }
    (out / "evidence.json").write_text(
        json.dumps({"entries": [first, *(quoted or [])]})
    )
    (out / "run-record.jsonl").write_text(
        json.dumps({"stage": "debate", "context": "agent-1"}) + "\n"
    )
    return out


def cards_of(*ids: str) -> list[dict[str, Any]]:
    return [card(i, aliases=[i]) for i in ids]


def graded(**fails: str) -> str:
    """Nine grader lines; `q3="why"` fails question 3."""
    return "\n".join(
        json.dumps(
            {
                "question": n,
                "verdict": "FAIL" if f"q{n}" in fails else "PASS",
                "reason": fails.get(f"q{n}", "fits"),
            }
        )
        for n in range(1, 10)
    )


def passed(out: Path) -> None:
    """Claim check, render and a canned blind read of every card that waits for one."""
    check_claims(out)
    render.render(out)
    for path in sorted((out / "cards").glob("*.json")):
        if read(out, "checks.json")["cards"][path.stem]["state"] == "passed":
            blindread.score(out, path.stem, *replies(out, path.stem))


def said(out: Path, card_id: str, reference: str = "chat 1") -> dict[str, Any]:
    return {
        "card": card_id,
        "words": "Paint it green.",
        "reference": reference,
        "revision": read(out, f"cards/{card_id}.json")["revision"],
        "option_id": "o3",
        "scope": "the shed only",
        "authorizes": "one coat",
    }


def decide(out: Path, command: str, flag: str, data: Any) -> tuple[int, str]:
    """`superclaude review decide <command>` with a JSON file."""
    path = out / f"{flag}.input.json"
    path.write_text(json.dumps(data))
    args = ["review", "decide", command, "--dir", str(out), f"--{flag}", str(path)]
    result = CliRunner().invoke(main, args)
    return result.exit_code, result.output


def finish(out: Path) -> int:
    return cli(run.contract_main, "--run", str(out), "--finish")


def said_by_gate(data: dict[str, Any]) -> str:
    return "\n".join(sentence for sentence, _ in cards.gate(data, {"d1"}, entries()))


# ---- 1. the converted exemplar replay ----


@group("exemplar replay", without(cards, "_labels", lambda card, entries: []))
def exemplar_replay(out: Path, patch: pytest.MonkeyPatch) -> None:
    made = json.loads((FIXTURES / "exemplar-replay.json").read_text())
    build(
        out,
        [card(**{"card_id": c["id"], **c}) for c in made["cards"]],
        made["request_ids"],
        made["evidence"],
    )
    check_claims(out)
    render.render(out)
    for data in made["cards"]:  # the canned reader quotes what this card alone says
        codes = [row["term"] for row in data["glossary"]]
        quotes = [p["text"] for p in data["premises"]]
        quotes += ["Leave it bare", "Paint it green", data["flips"][0]["change"]]
        reader = {
            "answers": [
                {"question": n, "answer": "As the card says.", "quotes": quotes}
                for n in range(1, 10)
            ],
            "option_count": 3,
            "pick": "Paint it green",
            "not_understood": codes,
        }
        blindread.score(out, data["id"], json.dumps(reader), graded())
    assert cards.pack(out)[0] == "READY"
    render.render(out)
    pack = (out / "pack.md").read_text()
    # what a reader needs is in the rendered pack alone
    for text in (
        "### Leave it bare",
        "### Paint it green",
        "Effects on other work",
        "Agent-accepted default: Q9: one coat is enough.",
        "Agent-accepted default: Q17: green is the usual colour.",
        render.NO_OWNER_PREMISE,
        "If two coats and a dry week are both needed.",
    ):
        assert text in pack, text
    held = read(out, "checks.json")["cards"]
    assert all(c["blind"]["verdict"] == "PASS" for c in held.values())
    # an agent default never makes a question a closed one
    quoted = {e["id"]: e for e in made["evidence"]}
    for data in made["cards"]:
        closed = read(out, f"cards/{data['id']}.json") | {"class": "DECIDED"}
        found = [s for s, _ in cards.gate(closed, {"d1", "d2"}, quoted)]
        assert any("class: this class needs a premise" in s for s in found), found


# ---- 2. the counterexample, unchanged ----


@group(
    "counterexample",
    without(cards, "unexplained", lambda card, entries=None: []),
)
def counterexample(out: Path, patch: pytest.MonkeyPatch) -> None:
    made = json.loads((FIXTURES / "counterexample.json").read_text())
    data = card(**{"card_id": "d1", **made["card"]})
    found = cards.gate(data, {"d1"}, entries())
    sentences = "\n".join(s for s, _ in found)
    for name, text in made["findings"].items():
        assert text in sentences, name
    codes = {words for s, words in found if "a code is not explained" in s}
    assert codes >= set(made["unexplained"])
    # it is short: the word count alone decides nothing
    assert sum(len(t.split()) for _, t in cards.texts(data)) < cards.MAX_WORDS


# ---- 3. field deletion ----


@group("field deletion", without(cards, "_shape", lambda *args: None))
def field_deletion(out: Path, patch: pytest.MonkeyPatch) -> None:
    assert said_by_gate(card()) == ""
    for where in walk(TEMPLATE):  # every key, nested ones too
        for empty in (None, ""):  # removed, then blank
            broken = copy.deepcopy(card())
            holder: Any = broken
            for key in where[:-1]:
                holder = holder[key]
            if empty is None:
                del holder[where[-1]]
            else:
                holder[where[-1]] = empty
            said = f": {claims.name(where)}: missing or empty"
            assert said in said_by_gate(broken), where
    data = card()
    del data["options"][0], data["pick"]["beats_each_rival"][0], data["answer_lines"][0]
    assert "no `do nothing` option" in said_by_gate(data)


# ---- 4. forged authority ----


@group("forged authority", without(evidence, "problem", lambda *args: None))
def forged_authority(out: Path, patch: pytest.MonkeyPatch) -> None:
    source = Run(out)
    # (a) an agent default row relabelled as an owner answer: the script refuses it
    forged = source.entry(
        GREEN,
        10,
        label="Owner answer",
        record=source.record,
        state_word="ACCEPTED",
        origin_ref="shed-2026-01-02",
    )
    code, data, _ = source.evidence(forged, searched=searched(source))
    assert code == 20 and data["entries"] == []
    # (c) an agent comment under the owner's login, with no listed comment id
    posted = comment_entry(source, location={"lines": [1, 1], "comment": "9"})
    code, data, _ = source.evidence(posted, searched=searched(source))
    assert code == 20 and data["entries"] == []
    # (b) the source is the agent default, the owner label is forged on the card
    default = {"id": "p1", "label": "Agent-accepted default", "quotation": "One coat."}
    default |= {"source": "/invented/a.md", "snapshot": "snapshots/e1.txt"}
    claimed = card(
        "d1",
        aliases=["d1"],
        authority_labels=["Owner answer"],
        premises=[{"id": "p1", "text": "One coat.", "label": "Owner answer"}],
    )
    folder = build(out / "forged", [claimed], quoted=[default])
    check_claims(folder, "contradicted")  # the verifier sends it back
    held = read(folder, "checks.json")["cards"]["d1"]
    assert held["state"] == "repair" and held["contradicted"]
    folder = build(out / "gated", [claimed], quoted=[default])  # and so does the script
    found = "\n".join(sentence for sentence, _ in cards.pack(folder)[2])
    assert "does not carry this label" in found


# ---- 5. reader and render mutations ----


@group("reader and render mutations", without(blindread, "failures", lambda *a: []))
def reader_and_render(out: Path, patch: pytest.MonkeyPatch) -> None:
    # an unexplained reference: the gate refuses and rendering fails
    folder = build(out / "code", [card(aliases=["d1"], why_now="Q99 is due.")])
    assert cards.pack(folder)[1]["d1"] == "repair"
    with pytest.raises(claims.ClaimsError, match="Q99 is not explained"):
        render.render(folder)
    # a misleading glossary entry, then context that is only behind a link
    wrong = [{"term": "Q7", "meaning": "the price of the fence"}]
    folder = build(out / "blind", [card("d1", aliases=["d1"], glossary=wrong)])
    check_claims(folder)
    reader, _ = replies(folder, "d1")
    lines = graded(q3="the term is explained wrongly")
    assert blindread.score(folder, "d1", reader, lines)["verdict"] == "FAIL"
    folder = build(
        out / "link",
        [card("d1", aliases=["d1"], why_now="See https://example.invalid/x.")],
    )
    check_claims(folder)
    reader = json.loads(replies(folder, "d1")[0])
    reader["answers"][1] = {"question": 2, "answer": "not stated", "quotes": []}
    assert (
        blindread.score(folder, "d1", json.dumps(reader), graded())["verdict"] == "FAIL"
    )
    # a supporting quote deleted from the saved source
    source = Run(out / "quote")
    gone = source.entry("Words that the record does not hold.", 10)
    code, data, _ = source.evidence(gone, searched=searched(source))
    assert code == 20 and data["entries"] == []
    # one claim row removed among forty
    folder = build(out / "claims", cards_of("d1"))
    claims.extract(folder)
    rows = read(folder, "claims.json")["claims"]
    assert len(rows) >= 40
    reply = [
        {
            "id": row["id"],
            "source": "e1",
            "method": "read",
            "revision": "none",
            "checked": [{"item": row["text"], "status": "supported"}],
            "status": "supported",
            "effect": "none",
            "correction": "",
        }
        for row in rows
    ]
    with pytest.raises(claims.ClaimsError, match=rows[-1]["id"]):
        claims.check(folder, json.dumps({"claims": reply[:-1]}), "agent-2")


# ---- 6. owner-answer re-entry ----


def chain(out: Path, *pairs: tuple[str, str]) -> None:
    rows = [{"card": a, "depends_on": b, "premise": "p"} for a, b in pairs]
    (out / "edges.json").write_text(json.dumps({"edges": rows}))


@group("owner-answer re-entry", without(record, "dependents", lambda e, ids: set()))
def reentry(out: Path, patch: pytest.MonkeyPatch) -> None:
    build(out, cards_of("d1", "d2", "d3"))
    chain(out, ("d2", "d1"), ("d3", "d2"))
    passed(out)
    record.answer(out, {"answers": [said(out, "d1")]})
    passed(out)
    edit = {"card": "d1", "answer": "chat 1", "target": "the record", "change": "green"}
    record.record_plan(out, {"edits": [edit]})
    assert "## Card d1" in (out / "recording-plan.md").read_text()
    chain(out, ("d2", "d1"), ("d3", "d2"), ("d1", "d3"))  # a cycle ends
    again = record.answer(out, {"answers": [said(out, "d1", "chat 2")]})
    assert again["reentered"] == ["d1", "d2", "d3"]
    assert "## Card d1" not in (out / "recording-plan.md").read_text()  # voided
    # nothing regenerated counts as shown before the full gate passes
    state, states, _ = cards.pack(out)
    assert state == "NOT_READY" and set(states.values()) == {"repair"}
    with pytest.raises(record.RecordError, match="E-PLAN-NOT-PASSED"):
        record.record_plan(out, {"edits": [{**edit, "answer": "chat 2"}]})


# ---- 7. forty cards, one of them blocked ----


FORTY = [f"d{n}" for n in range(1, 41)]


@group("40-card partial pack", without(claims, "_block_dependents", lambda *a: None))
def forty_cards(out: Path, patch: pytest.MonkeyPatch) -> None:
    build(out, cards_of(*FORTY))
    chain(out, ("d2", "d1"))
    passed(out)
    for revision in (2, 3, 4):  # two repairs, then blocked
        write(out, card("d1", aliases=["d1"], revision=revision, why_now=""))
        cards.pack(out)
    state, states, _ = cards.pack(out)
    assert state == "PARTIAL"
    assert [c for c in FORTY if states[c] == "BLOCKED"] == ["d1", "d2"]
    assert [states[c] for c in FORTY].count("passed") == 38
    render.render(out)
    pack = (out / "pack.md").read_text()
    assert "PARTIAL" in pack.splitlines()[0]
    for blocked in ("d1", "d2"):  # the blocked cards come first
        assert pack.index(f"**BLOCKED: card {blocked}.**") < pack.index("Card d3, rev")
    assert len(list((out / "views").glob("*.md"))) == 40


# ---- 8. one model in two seats ----


@group("served-model collision", without(collision, "role_of", lambda row: "seat"))
def served_model_collision(out: Path, patch: pytest.MonkeyPatch) -> None:
    models_file(out, model_row(1, "judge", "m-a"), model_row(2, "advocate", "m-a"))
    assert collision.report(out)["state"] == collision.UNKNOWN
    models_file(out, model_row(1, "judge", "m-a"), model_row(2, "advocate", None))
    assert collision.report(out)["state"] == collision.UNKNOWN
    models_file(out, model_row(1, "judge", "m-a"), model_row(2, "advocate", "m-b"))
    assert collision.report(out)["state"] == collision.INDEPENDENT


# ---- 9. none, one and forty decisions ----


@group("boundaries", without(cards, "_coverage", lambda card: []))
def boundaries(out: Path, patch: pytest.MonkeyPatch) -> None:
    none = build(out / "none", [])
    assert finish(none) == contract.EXIT_EMPTY
    assert read(none, "result.json")["state"] == "EMPTY"
    assert models.reservations(none) == []  # no agent was launched
    one = build(out / "one", cards_of("d1"))
    passed(one)
    assert cards.pack(one)[0] == "READY"
    kinds = {o["kind"] for o in read(one, "cards/d1.json")["options"]}
    assert {"do nothing", "ask the owner"} <= kinds
    for kind in (0, 1):  # without either fixed option the card is refused
        data = card()
        del data["options"][kind], data["pick"]["beats_each_rival"][kind]
        del data["answer_lines"][kind]
        assert "options: coverage" in said_by_gate(data)
    # forty: at most five cards an advocate call, and a cap for the run
    assert [len(b) for b in debate.batches(FORTY)] == [5] * 8
    assert run.default_call_cap(40) >= 350


# ---- 10. recording and resume ----


def reserve(out: Path, cap: int, digest: str = "a") -> None:
    models.reserve(
        out,
        run_id="r1",
        config="standard",
        depth="standard",
        stage="judge",
        panel_role="judge",
        card_ids=["d1"],
        input_digest=digest,
        requested_model="m-a",
        picker_id="p",
        call_cap=cap,
    )


@group(
    "recording and resume",
    without(cards, "card_state", lambda held, digest: "passed"),
)
def recording_and_resume(out: Path, patch: pytest.MonkeyPatch) -> None:
    build(out, cards_of("d1"))
    check_claims(out)  # interrupted before the blind read
    assert finish(out) == claims.EXIT_REPAIR
    assert not (out / "result.json").exists()
    passed(out)
    edit = {"card": "d1", "answer": "chat 1", "target": "the record", "change": "green"}
    with pytest.raises(record.RecordError, match="E-PLAN-NO-ANSWER"):
        record.record_plan(out, {"edits": [edit]})
    assert not list(out.glob("recording-plan*"))  # no answer, no write
    row = said(out, "d1")
    record.answer(out, {"answers": [row]})
    assert record.answer(out, {"answers": [row]}) == {"reentered": []}
    assert len(read(out, "answers.json")["answers"]) == 1
    # a resume never repeats a call that was reserved
    reserve(out, 5)
    with pytest.raises(models.LedgerError):
        reserve(out, 5)
    # an invented legend line is refused
    source = Run(out / "legend")
    source.legend["records"][0]["entries"][0]["legend_line"] = "- ANSWERED: signed."
    (source.dir / "legend-map.json").write_text(json.dumps(source.legend))
    code, text = source.cli("legend")
    assert code == 20 and "the legend line is not a whole line" in text


# ---- 11. the contract and the version guard ----


@group("contract and version guard", without(run, "digests", dict))
def version_guard(out: Path, patch: pytest.MonkeyPatch) -> None:
    home = out / "home"
    shutil.copytree(SKILL, home / ".claude/skills/sc-decide-protocol")
    (home / ".claude/agents").mkdir()
    for path in (SOURCE / "agents").glob("decide-*.md"):
        shutil.copy(path, home / ".claude/agents" / path.name)
    patch.setenv("HOME", str(home))
    patch.chdir(out)
    shown = CliRunner().invoke(main, ["review", "decide", "contract"])
    printed = json.loads(shown.output)
    assert printed["schemas"] == contract.SCHEMAS
    assert printed["module_version"] and printed["min_cli_version"]
    wrong = CliRunner().invoke(
        main, ["review", "decide", "contract", "--expect-version", "2"]
    )
    assert wrong.exit_code == contract.EXIT_MISMATCH
    assert "E-SCHEMA-MISMATCH" in wrong.output
    assert TOO_OLD in (SKILL / "SKILL.md").read_text(encoding="utf-8")
    for number, name in enumerate(
        (
            "skills/sc-decide-protocol/refs/rubric.md",
            "skills/sc-decide-protocol/refs/stages.md",
            "agents/decide-grader.md",
        )
    ):
        folder = build(out / f"run{number}", cards_of("d1"))
        resume = ["review", "decide", "contract", "--run", str(folder)]
        assert CliRunner().invoke(main, resume).exit_code == 0
        path = home / ".claude" / name
        path.write_text(path.read_text() + "\nOne more line.\n")
        refused = CliRunner().invoke(main, resume)
        assert refused.exit_code == contract.EXIT_MISMATCH
        assert "E-DIGEST-MISMATCH" in refused.output


# ---- 12. exit codes ----


# Codes other tools use with their own meaning, rechecked when a tool adds one: 3, 4, 5, 6, 7,
# 10, 11, 12, 75, 128 and 130. Decide's result codes are none of them. A step of Decide also
# uses 3, "a card was sent back" (plan task 7).
OTHER_TOOLS = {3, 4, 5, 6, 7, 10, 11, 12, 75, 128, 130}
DECIDE_ONLY = {20: "PARTIAL", 21: "EMPTY", 22: "mismatch"}
# What the exit-code test catches (version approved by the coordinator, 2026-12-23): every number
# 20, 21 or 22 written plainly in a Python file or script under `src/superclaude` (outside Decide)
# or `scripts`, outside whole comment lines. It does not guess which number is an exit code: each
# one is on the list below or the test fails. It still misses a calculated or oddly written one,
# for example `10 + 11`, `int("21")`, `0x15` in a script, a command inside a Python string or a data file.
# In a Python file only numbers in the code are read, so not a comment or text in quotes. Also
# an entry is only a file name and a piece of a line, so a new use can hide behind a replaced line.
# NUMBER is for a script that is not Python.
NUMBER = re.compile(r"(?:\$\{\w+-|(?<![\w.-])|(?<=:-))(20|21|22)(?![\w.-])")
SCANNED = (".py", ".sh", ".bash", ".js", ".ts", ".mjs", "")
SLASHES = ("//", "/*", "*")  # how a whole comment line starts in JavaScript

# The places found today and what the number means there, one entry for each number. A place is
# found by its file and a piece of its line, never by line number.
LISTED_USES = (
    ("cli/asks/decision_store.py", "_COPY_CHUNK = 1 << 20", "copy chunk size"),
    ("cli/coord_watch/changes.py", "BOOTSTRAP_LINES = 20", "rows listed"),
    ("cli/coord_watch/pending.py", "KEEP_EVENTS = 20", "events kept"),
    ("cli/engine/orca.py", "MAX_RUN_PAGES = 20", "the most pages read"),
    ("cli/evidence/secrets.py", "_CHUNK = 1 << 20", "read chunk size"),
    ("cli/evidence/secrets.py", "_JWT_CAP = 1 << 22", "the longest unfinished token"),
    ("cli/evidence/spool.py", "handle.read(1 << 20)", "read block size"),
    ("cli/evidence/summarize.py", "number <= 20", "lines kept from the start"),
    ("cli/install_mcp.py", '"min_node_version": 20', "a Node version"),
    ("cli/issue_pipeline/complete.py", "MAX_ARTIFACTS = 20", "files listed"),
    ("cli/issue_watch/cycle.py", "10**20", "a power of ten: the largest account id"),
    ("cli/issue_watch/generate.py", "10**20", "a power of ten: the largest account id"),
    ("cli/observe/render.py", "BAND_BAR_CELLS = {", "bar widths in cells"),
    ("cli/observe/render.py", "the dispatch id column never gives up", "column width"),
    ("cli/review/handoff/eval/probes.py", "turns=20", "steps a model may take"),
    ("cli/review/handoff/eval/report.py", "MAX_INVALID_PERCENT = 20", "a percentage"),
    ("cli/review/handoff/eval/runner.py", "REVIEW_TURNS", "steps a model may take"),
    ("cli/review/handoff/eval/score.py", "UNSERVABLE_PERCENT = 20", "a percentage"),
    ("cli/review/handoff/intake.py", "SNIFF_LINES = 20", "lines looked at"),
    ("cli/review/handoff/intake.py", "READ_BLOCK = 1 << 20", "read block size"),
    ("cli/sweep/asks.py", "_REPAIR_LOOKBACK = 20", "lines looked back"),
    ("cli/sweep/probes.py", "HELPER_RUN_LOGS = 20", "helper logs read for one session"),
    ("hooks/scripts/launch-job-identity.sh", "read((1 << 20) + 1)", "1 MiB read"),
    ("hooks/scripts/launch-job-identity.sh", "len(raw) > 1 << 20", "1 MiB limit"),
    ("hooks/scripts/worker-stop-guard.sh", "--limit 20", "rows asked for"),
    ("skills/ccsession-tag/ccsession", "folder:0:20", "characters of a folder shown"),
    ("skills/ccsession-tag/hooks/session-name.sh", "8 << 20", "bytes of a tail"),
    ("skills/ccsession-tag/models.py", "len(tiers) > 20", "the most tiers in a file"),
    (
        "skills/sc-closeout-protocol/scripts/settle.sh",
        "generic_api_key",
        "the shortest key a pattern matches",
    ),
    (
        "skills/sc-closeout-protocol/scripts/settle.sh",
        "generic_token",
        "the shortest token a pattern matches",
    ),
    (
        "skills/sc-implement-protocol/scripts/archive_workspace.py",
        "f.read(1 << 20)",
        "read chunk size",
    ),
    (
        "skills/sc-implement-protocol/scripts/unattended_report.py",
        "INPUT_CAP = 1 << 20",
        "largest input file",
    ),
    (
        "skills/sc-issue-protocol/scripts/clickup_claim.py",
        "DEFAULT_MAX_PAGES = 20",
        "pages read",
    ),
    (
        "skills/sc-issue-protocol/scripts/jev_trial.py",
        "TARGET = 20",
        "filings the trial records",
    ),
    (
        "skills/sc-issue-protocol/scripts/precedent_lookup.py",
        "numbers[:20]",
        "precedents looked at",
    ),
    (
        "skills/sc-issue-protocol/scripts/validate_related_issues.py",
        "found[:20]",
        "related issues shown",
    ),
    (
        "skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py",
        "max_pages=20",
        "pages read",
    ),
    (
        "skills/sc-iteration-clickup-protocol/scripts/lib/config.py",
        '"max_pages": 20',
        "pages read",
    ),
    (
        "skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py",
        "steps < 20",
        "parents followed",
    ),
    (
        "skills/sc-iteration-plan-protocol/scripts/lib/render.py",
        "m.start() - 20",
        "characters of context",
    ),
    (
        "skills/sc-pr-submit-protocol/scripts/reply-resolve-thread.sh",
        "recent: comments(last:20)",
        "newest comments of a thread read",
    ),
    (
        "skills/sc-pr-submit-protocol/scripts/reply-resolve-thread.sh",
        ".recent.nodes",
        "newest comments of a thread read",
    ),
    (
        "skills/sc-release-protocol/scripts/release.sh",
        '--head "$head" --json number,isCrossRepository --limit 20',
        "pull requests listed",
    ),
    (
        "skills/sc-release-protocol/scripts/release.sh",
        '--head "$REL" --limit 20',
        "pull requests listed",
    ),
    (
        "skills/sc-release-testing-protocol/scripts/build-template.sh",
        "LIST_SIZE=20",
        "rows in a list",
    ),
    (
        "skills/sc-release-testing-protocol/scripts/live-session.sh",
        "--wait-submit 20",
        "seconds waited",
    ),
    (
        "skills/sc-release-testing-protocol/scripts/record.sh",
        "verdict]:0:20}",
        "characters of the verdict shown",
    ),
    (
        "skills/sc-release-testing-protocol/scripts/record.sh",
        "owner_decision]:0:20}",
        "characters of the decision shown",
    ),
    (
        "skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py",
        "< 20",
        "shortest quotation",
    ),
    (
        "skills/sc-workflow-protocol/scripts/remediate.py",
        "f.read(1 << 20)",
        "read chunk size",
    ),
    ("scripts/ci_selection.py", "MAX_LISTED = 20", "rows listed"),
    ("scripts/ci_selection.py", "RANK_LISTED = 20", "rows listed"),
    ("scripts/merged_pr_log.py", "DEFAULT_LOOKBACK_DAYS = 21", "days looked back"),
    ("scripts/merged_pr_log.py", "max_pages=20", "pages read"),
    ("scripts/reflect_shadow_exit.py", "REQUIRED_RUNS = 20", "runs required"),
    ("scripts/release_prep.py", "LARGE = 20", "size of a large release"),
    (
        "scripts/worktree_cleanup.py",
        "widths = {40: 20, 64: 32}",
        "bytes of an object id",
    ),
    ("scripts/worktree_cleanup.py", "handle.read(1 << 20)", "read chunk size"),
    ("scripts/worktree_cleanup.py", "handle.read(1 << 20)", "read chunk size"),
    ("scripts/worktree_cleanup.py", "handle.read(1 << 20)", "read chunk size"),
    ("scripts/worktree_cleanup.py", "source.read(1 << 20)", "read chunk size"),
)
SCRIPTS_ROOT = SOURCE_ROOT.parents[1] / "scripts"
EXTRA_ROOTS: tuple[Path, ...] = ()  # the mutation case adds a new tool here


def exit_code_uses(root: Path, prefix: str = "") -> list[tuple[str, int, str]]:
    """`(file, line number, line)` of each plain 20, 21 and 22 outside Decide."""
    found = []
    for path in sorted(root.rglob("*")):
        if "cli/review/decide" in path.as_posix() or not path.is_file():
            continue
        if path.suffix not in SCANNED:
            continue
        raw = path.read_bytes()
        if not path.suffix and not raw.startswith(b"#!"):
            continue  # no extension and no `#!` line: not a script
        text = raw.decode("utf-8")
        lines, name = text.splitlines(), prefix + path.relative_to(root).as_posix()
        if path.suffix == ".py" or (not path.suffix and "python" in lines[0]):
            for node in ast.walk(ast.parse(text)):
                if isinstance(node, ast.Constant) and type(node.value) is int:
                    if node.value in DECIDE_ONLY:
                        line = lines[node.lineno - 1].strip()
                        found.append((name, node.lineno, line))
            continue
        javascript = path.suffix in (".js", ".ts", ".mjs") or (
            not path.suffix and "node" in lines[0]
        )
        marks = SLASHES if javascript else ("#",)
        for number, line in enumerate(lines, 1):
            if not line.strip().startswith(marks):
                hit = (name, number, line.strip())
                found += [hit for _ in NUMBER.finditer(line)]
    return found


def all_uses() -> list[tuple[str, int, str]]:
    roots = [(SOURCE_ROOT, ""), (SCRIPTS_ROOT, "scripts/")]
    roots += [(extra, "") for extra in EXTRA_ROOTS]
    return [use for root, prefix in roots for use in exit_code_uses(root, prefix)]


def unlisted(uses: list[tuple[str, int, str]]) -> tuple[list, list]:
    """`(uses the list does not hold, entries whose use is gone)`."""
    gone, new = list(LISTED_USES), []
    for use in uses:
        entry = next((e for e in gone if e[0] == use[0] and e[1] in use[2]), None)
        if entry:
            gone.remove(entry)
        else:
            new.append(use)
    return new, gone


def report(new: list, gone: list) -> str:
    """What a person who never saw this test has to do, line by line."""
    out = [
        "20, 21 and 22 are Decide's result codes. For an exit code, use another number.",
        "For any other meaning, add the entry to LISTED_USES in this test file:",
    ]
    out += [
        f"{name}:{number}: ({name!r}, {line!r}, '<what the number means here>'),"
        for name, number, line in new
    ]
    out += [f"no longer found, remove the entry: {entry!r}," for entry in gone]
    return "\n".join(out)


def test_an_entry_of_the_exit_code_list_whose_use_is_gone_fails():
    uses = all_uses()
    new, gone = unlisted(uses[1:])
    assert new == [] and [entry[0] for entry in gone] == [uses[0][0]]
    assert unlisted([*uses, uses[0]])[0] == [uses[0]]  # a second use


def test_the_exit_code_failure_names_the_file_the_line_and_the_entry(tmp_path):
    (tmp_path / "a.py").write_text("x = 1\nrows = 21\n")
    message = report(exit_code_uses(tmp_path), [("b.py", "old", "gone")])
    assert "a.py:2: ('a.py', 'rows = 21', '<what the number means here>')," in message
    assert "remove the entry: ('b.py', 'old', 'gone')," in message


@pytest.mark.parametrize(
    "name,text",
    [
        ("a.py", "import sys\nsys.exit(21)\n"),
        ("a.py", "raise SystemExit(20)\n"),
        ("a.py", "import typer\nraise typer.Exit(code=20)\n"),
        ("a.py", "EXIT_OK, EXIT_BUSY = 0, 22\n"),
        ("a.py", "CODES = {'busy': 21}\n"),
        ("a.py", "run(status=22)\n"),
        ("a.py", "BUSY = 21\n"),
        ("a.py", "TABLE = [(20, 'busy')]\n"),
        ("a.sh", "exit 20\n"),
        ("a.sh", "x || { exit 21; }\n"),
        ("a.sh", 'exit "${1:-21}"\n'),
        ("a.sh", 'exit "${x-21}"\n'),
        ("a.sh", 'echo "# x"; exit 21\n'),
        ("a.sh", 'code=21; exit "$code"\n'),
        ("a.bash", "exit 20\n"),
        ("a.sh", "# restart the node\ncase x in\n*) exit 21 ;;\nesac\n"),
        ("tool", "#!/usr/bin/env bash\nexit 21\n"),
        ("tool", "#!/usr/bin/env python3\nimport sys\nsys.exit(21)\n"),
        ("tool", "#!/usr/bin/env node\nprocess.exit(21)\n"),
        ("a.js", "process.exit(21)\n"),
        ("a.ts", "const CODES = { busy: 22 }\n"),
        ("a.mjs", "process.exitCode = 21;\n"),
    ],
)
def test_the_exit_code_scan_sees_each_form(tmp_path, name, text):
    (tmp_path / name).write_text(text)
    assert len(exit_code_uses(tmp_path)) == 1


@pytest.mark.parametrize(
    "name,text",
    [
        ("a.py", "# sys.exit(21)\n"),
        ("a.sh", "  # exit 21\n"),
        ("a.js", "// process.exit(21)\n/* 20 */\n * 22\n"),
        ("a.sh", "date 2026-12-20; head -n20; v=20.1\n"),
        ("notes", "exit 21\n"),
        ("a.md", "exit 21\n"),
        ("a.sh", ""),
    ],
)
def test_the_exit_code_scan_leaves_these_alone(tmp_path, name, text):
    (tmp_path / name).write_text(text)
    assert exit_code_uses(tmp_path) == []


def test_every_number_counts_not_every_line(tmp_path):
    (tmp_path / "a.sh").write_text("gh pr list --limit 20 || exit 21\n")
    assert len(exit_code_uses(tmp_path)) == 2


def add_a_tool(patch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """The mutation: a new tool that uses 21 for something else."""
    (tmp_path / "newtool").mkdir()
    (tmp_path / "newtool/tool.py").write_text("import sys\nsys.exit(21)\n")
    (tmp_path / "newtool/tool.sh").write_text("#!/bin/sh\ntrue || exit 20\n")
    patch.setitem(globals(), "EXTRA_ROOTS", (tmp_path / "newtool",))


@group("exit-code collision", add_a_tool)
def exit_codes(out: Path, patch: pytest.MonkeyPatch) -> None:
    ours = {contract.EXIT_PARTIAL, contract.EXIT_EMPTY, contract.EXIT_MISMATCH}
    assert ours == set(DECIDE_ONLY)
    assert contract.EXIT_PARTIAL == 20 and contract.EXIT_EMPTY == 21
    assert contract.EXIT_MISMATCH == 22
    assert not (ours | {contract.EXIT_READY}) & OTHER_TOOLS
    new, gone = unlisted(all_uses())
    assert (new, gone) == ([], []), report(new, gone)


# ---- 13. the owner's answer through the command line ----


@group(
    "owner answer through the CLI",
    without(record, "record_plan", lambda run_dir, data: 0),
)
def answer_through_the_cli(out: Path, patch: pytest.MonkeyPatch) -> None:
    origin = {"kind": "worker", "reply_route": "person-only"}
    build(out, cards_of("d1", "d2", "d3"), origin=origin)
    chain(out, ("d2", "d1"))
    passed(out)
    assert finish(out) == 0
    assert read(out, "result.json")["state"] == "AWAITING_OWNER"
    edit = {"card": "d3", "answer": "chat 1", "target": "the record", "change": "green"}
    code, text = decide(out, "record-plan", "edits", {"edits": [edit]})
    assert code == 1 and "E-PLAN-NO-ANSWER" in text
    # d1 uses its two repairs, and is BLOCKED
    for revision in (2, 3, 4):
        write(out, card("d1", aliases=["d1"], revision=revision))
        check_claims(out, "contradicted")
    held = read(out, "checks.json")["cards"]
    assert held["d1"]["state"] == "blocked"
    code, text = decide(out, "answer", "answer", {"answers": [said(out, "d1")]})
    assert code == 0, text
    assert json.loads(text)["reentered"] == ["d1", "d2"]
    assert "owner_regenerations" not in read(out, "checks.json")["cards"]["d3"]
    states = []
    for revision in (5, 6):  # exactly one more repair, not a fresh two
        write(out, card("d1", aliases=["d1"], revision=revision))
        check_claims(out, "contradicted")
        states.append(read(out, "checks.json")["cards"]["d1"]["state"])
    assert states == ["repair", "blocked"]


# ---- 15. the engine-edit guard ----


@group("engine-edit guard", without(mf, "STATES", tuple(reversed(mf.STATES))))
def engine_guard(out: Path, patch: pytest.MonkeyPatch) -> None:
    assert engine._stage_tuple_problems(mf.STATES) == []
    assert engine._default_manifest_problems(engine.fresh()) == []
    reflect = engine._real_reflect_dir()
    assert engine._recorded_manifest_problems(reflect) == []


# ---- 16. the reader has no tools ----


def reader_with_a_tool(patch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    text = READER_AGENT.read_text(encoding="utf-8")
    (tmp_path / "decide-reader.md").write_text(
        text.replace("tools: none", "tools: Read, Bash", 1)
    )
    patch.setitem(globals(), "READER_AGENT", tmp_path / "decide-reader.md")


@group("tools-free reader", reader_with_a_tool)
def tools_free_reader(out: Path, patch: pytest.MonkeyPatch) -> None:
    head = READER_AGENT.read_text(encoding="utf-8").split("\n---\n")[0]
    assert re.search(r"(?m)^tools: none$", head)
    banned = re.search(r"(?m)^disallowedTools: (.*)$", head).group(1).split(", ")
    assert {"Read", "Bash", "Agent", "Skill"} <= set(banned)
    # the parent runs the checks: the reader's page asks it to run nothing
    build(out, cards_of("d1"))
    render.render(out)
    assert "superclaude" not in (out / "reader/d1.md").read_text()


# ---- section 11: long stages and the call cap, with a fake clock ----


def clock(patch: pytest.MonkeyPatch) -> Callable[[int], None]:
    """Stops the time of the run state and the call ledger; returns what moves it on."""
    now = [datetime(2026, 1, 1, tzinfo=timezone.utc)]

    def read_it() -> str:
        return now[0].strftime("%Y-%m-%dT%H:%M:%SZ")

    patch.setattr(run, "_now", read_it)
    patch.setattr(models, "_now", read_it)
    return lambda seconds: now.__setitem__(0, now[0] + timedelta(seconds=seconds))


def judging(folder: Path) -> dict[str, Any]:
    """An open run whose earlier stages are skipped and whose judge stage runs."""
    state = run.open_run(folder)
    for stage in run.STAGES[: run.STAGES.index("judge")]:
        run.mark(folder, state, stage, "skipped")
    run.mark(folder, state, "judge", "running")
    return state


@group(
    "stage timeout and call cap",
    without(models, "past_limit", lambda state: []),
)
def timeout_and_cap(out: Path, patch: pytest.MonkeyPatch) -> None:
    later = clock(patch)
    # no limit in the request: 120 seconds only marks a stage for the background
    free = build(out / "free", cards_of("d1"))
    state = judging(free)
    assert state["stage_limit"] == "none set" and 120 not in state.values()
    later(121)
    assert run.over_timeout(state) == ["judge"]
    reserve(free, 5)  # nothing is stopped
    passed(free)
    assert finish(free) == 0
    assert read(free, "result.json")["stage_limit"] == "none set"
    # the call cap
    with pytest.raises(models.CapReached):
        reserve(free, 1, "b")
    # a limit of the request
    held = build(out / "held", cards_of("d1"), stage_timeout_s=60)
    state = judging(held)
    reserve(held, 9)
    later(59)
    reserve(held, 9, "b")
    run.mark(held, state, "judge", "running")  # marking again restarts nothing
    later(2)
    with pytest.raises(models.StageTimedOut, match="already running are not stopped"):
        reserve(held, 9, "c")
    models.finish(held, "a0001", outcome="ok")  # the call that was running still ends
    run.mark(held, state, "judge", "done")
    state = run.open_run(held)  # nor does resuming
    run.mark(held, state, "judge", "running")
    with pytest.raises(models.StageTimedOut):
        reserve(held, 9, "d")
    assert finish(held) == contract.EXIT_PARTIAL
    result = read(held, "result.json")
    assert result["state"] == "PARTIAL" and result["stage_limit"] == 60
    assert result["decisions"][0]["status"] == "BLOCKED"
    assert result["decisions"][0]["rationale"] == "stage timed out"
    # a call for a stage that is not marked running would escape the clock
    unmarked = build(out / "unmarked", cards_of("d1"), stage_timeout_s=60)
    run.open_run(unmarked)
    with pytest.raises(models.LedgerError, match="mark the stage judge running"):
        reserve(unmarked, 9)


# ---- the groups ----

LISTED = (
    "exemplar replay",
    "counterexample",
    "field deletion",
    "forged authority",
    "reader and render mutations",
    "owner-answer re-entry",
    "40-card partial pack",
    "served-model collision",
    "boundaries",
    "recording and resume",
    "contract and version guard",
    "exit-code collision",
    "owner answer through the CLI",
    "engine-edit guard",
    "tools-free reader",
    "stage timeout and call cap",
)


def test_every_listed_group_has_a_scenario():
    assert tuple(GROUPS) == LISTED


@pytest.mark.parametrize("name", LISTED)
def test_group(name, tmp_path, monkeypatch):
    GROUPS[name][0](tmp_path, monkeypatch)


@pytest.mark.parametrize("name", LISTED)
def test_group_fails_without_its_protection(name, tmp_path, monkeypatch):
    scenario, remove = GROUPS[name]
    remove(monkeypatch, tmp_path)
    scenario_folder = tmp_path / "mutated"
    scenario_folder.mkdir()
    with pytest.raises((AssertionError, pytest.fail.Exception)):
        scenario(scenario_folder, monkeypatch)
