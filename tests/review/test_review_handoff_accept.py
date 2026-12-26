"""Tests for the /sc:handoff verb accept: chunk replies, assembler drafts, the retry
ladder, wave order, time limits, idempotency and the models.jsonl rows.

Every log is synthetic and lives under tmp_path. No complete secret literal lives in
this file: the canary token is built at run time from a prefix and a random suffix.
Nothing here calls a model or the network; the roles file reaches the verbs only
through the click context object (the test seam), never through an option.
"""

from __future__ import annotations

import ast
import hashlib
import json
import os
import secrets
import stat
import string
from datetime import datetime, timedelta, timezone
from importlib import resources
from pathlib import Path

import pytest
from click.testing import CliRunner
from test_review_handoff_prepare import make_seam, write_roles

from superclaude.cli.review import handoff as handoff_pkg
from superclaude.cli.review.decide.eval import calls
from superclaude.cli.review.handoff import accept as accept_mod
from superclaude.cli.review.handoff import contract
from superclaude.cli.review.handoff.roles import Budget, load_roles
from superclaude.cli.review.handoff.runstate import load, save, transition
from superclaude.cli.review.handoff_cmd import HandoffSeam, command

ALNUM = string.ascii_letters + string.digits
SCHEMA_PATH = Path(
    str(resources.files(handoff_pkg) / "data" / "chunk-summary.schema.json")
)
# sha256 of the raw bytes of chunk-summary.schema.json; a schema edit must change it on
# purpose (the eval freeze pins the same hash)
SCHEMA_SHA256 = "54e1f913b5d086644dd3a2aed7b05b46595f3df8ae4a10e08b71fb7cd29a6f06"
MODEL = "claude-haiku-5-5"
NEXT_AGENT = "handoff-muse-ember-1-1"
SMALL = {"chunk_chars": 1000, "page_chars": 400}  # two lines of a chunk, one per page


def canary() -> str:
    return "ghs_" + "".join(secrets.choice(ALNUM) for _ in range(40))


def jl(*records: dict) -> str:
    return "".join(json.dumps(r) + "\n" for r in records)


def human(text: str, n: int) -> dict:
    return {
        "type": "user",
        "timestamp": f"2026-12-23T00:00:{n % 60:02d}Z",
        "cwd": "/work/tree",
        "gitBranch": "feature/x",
        "message": {"role": "user", "content": text},
    }


def assistant(*blocks: dict) -> dict:
    return {
        "type": "assistant",
        "cwd": "/work/tree",
        "gitBranch": "feature/x",
        "message": {"role": "assistant", "content": list(blocks)},
    }


def tool_use(use_id: str, name: str, **given: str) -> dict:
    return {"type": "tool_use", "id": use_id, "name": name, "input": given}


def tool_result(use_id: str, content: str, is_error: bool = False) -> dict:
    block = {
        "type": "tool_result",
        "tool_use_id": use_id,
        "content": content,
        "is_error": is_error,
    }
    return {"type": "user", "message": {"role": "user", "content": [block]}}


def mode_of(path: Path) -> int:
    return stat.S_IMODE(os.stat(path).st_mode)


def ago(seconds: int) -> str:
    moment = datetime.now(timezone.utc) - timedelta(seconds=seconds)
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")


# ---- roles file and invoking -------------------------------------------------


@pytest.fixture
def seam(tmp_path: Path) -> HandoffSeam:
    return HandoffSeam(roles_file=write_roles(tmp_path / "roles.json"))


CONTEXT: dict[str, HandoffSeam] = {}  # filled per test by ``context_object``


@pytest.fixture(autouse=True)
def context_object(tmp_path_factory, monkeypatch) -> None:
    """What ``prepare`` needs: a gateway, proven models, agent files and briefs."""
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_ENV", "gateway")
    monkeypatch.setitem(CONTEXT, "seam", make_seam(tmp_path_factory.mktemp("context")))


def invoke(*args: str, obj=None):
    if obj is None and args[0] == "prepare":
        obj = CONTEXT["seam"]
    return CliRunner().invoke(command, list(args), obj=obj)


def payload(result) -> dict:
    return json.loads(result.stdout)


# ---- building a run ----------------------------------------------------------


def make_log(tmp_path: Path, *, secret: str = "") -> Path:
    records = [
        human("please finish the report " + secret, 1),
        assistant(
            {"type": "text", "text": "I will edit the file and run the tests"},
            tool_use("t1", "Edit", file_path="/work/tree/report.py"),
        ),
        tool_result("t1", "edited"),
        assistant(tool_use("t2", "Bash", command="uv run pytest")),
        tool_result("t2", "1 failed", True),
        assistant({"type": "text", "text": "the test failed, fixing it"}),
        human("good, now write the summary", 7),
    ]
    path = tmp_path / "session.jsonl"
    path.write_text(jl(*records), encoding="utf-8")
    return path


def prepared(tmp_path: Path, **kwargs) -> tuple[dict, Path]:
    out = tmp_path / "out" / "handoff.md"
    result = invoke(
        "prepare", "--log", str(make_log(tmp_path, **kwargs)), "--output", str(out)
    )
    assert result.exit_code == 0, result.stdout
    data = payload(result)
    return data, Path(data["run_dir"])


def build_run(tmp_path: Path, monkeypatch, lines: int = 26) -> tuple[dict, Path]:
    """A run of several two-page chunks: a small budget is patched in for prepare only."""
    records = [human(f"step {i} " + "x" * 250, i) for i in range(lines)]
    log = tmp_path / "many.jsonl"
    log.write_text(jl(*records), encoding="utf-8")
    with monkeypatch.context() as patch:
        patch.setitem(CONTEXT, "seam", make_seam(tmp_path, budget=SMALL))
        result = invoke(
            "prepare", "--log", str(log), "--output", str(tmp_path / "o" / "h.md")
        )
    assert result.exit_code == 0, result.stdout
    data = payload(result)
    return data, Path(data["run_dir"])


def to_state(run_dir: Path, *names: str) -> None:
    state = load(run_dir)
    for name in names:
        transition(state, name)
    save(run_dir, state)


def edit_state(run_dir: Path, change) -> None:
    state = load(run_dir)
    change(state)
    save(run_dir, state)


def chunk_meta(run_dir: Path) -> dict[str, dict]:
    body = json.loads((run_dir / "chunks.json").read_text(encoding="utf-8"))
    return {c["id"]: c for c in body["chunks"]}


def stage(run_dir: Path, name: str, text: str, mode: int = 0o644) -> Path:
    folder = run_dir / "staging"
    folder.mkdir(mode=0o700, exist_ok=True)
    path = folder / name
    path.write_text(text, encoding="utf-8")
    path.chmod(mode)
    return path


def reply(run_dir: Path, chunk_id: str, **over) -> str:
    """A valid chunk summary: one citation on the first line of every page."""
    meta = chunk_meta(run_dir)[chunk_id]
    body = {
        "range": [meta["ln_start"], meta["ln_end"]],
        "goal_signals": ["finish the report"],
        "decisions": [],
        "ruled_out": [],
        "state_changes": [
            {"kind": "file", "text": f"edited f{p['ln_start']}", "ln": p["ln_start"]}
            for p in meta["pages"]
        ],
        "open_items": [],
        "standing_instructions": [],
        "errors": [],
        "uncovered": [],
    }
    body.update(over)
    return json.dumps(body)


def accept(
    run_dir: Path,
    chunk_id: str,
    attempt: int,
    text: str | None = None,
    *,
    model: str = MODEL,
    completion: str | None = None,
    seam=None,
    role: str = "chunk",
):
    args = [
        "accept", "--run", str(run_dir), "--role", role, "--subject", chunk_id,
        "--attempt", str(attempt), "--model", model,
    ]  # fmt: skip
    if completion:
        args += ["--completion", completion]
    else:
        path = stage(run_dir, f"{role}-{chunk_id}-{attempt}.txt", text or "")
        args += ["--reply-file", str(path)]
    return invoke(*args, obj=seam)


def first_chunk(run_dir: Path) -> str:
    """A chunk of wave 1: the newest one."""
    meta = chunk_meta(run_dir)
    return max(meta, key=lambda c: meta[c]["ln_start"])


def rows(run_dir: Path) -> list[dict]:
    return accept_mod.read_rows(run_dir)


# ---- the schema ---------------------------------------------------------------


def test_schema_file_hash_is_pinned():
    assert hashlib.sha256(SCHEMA_PATH.read_bytes()).hexdigest() == SCHEMA_SHA256


def test_a_valid_summary_and_a_stand_in_pass_the_schema(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    assert accept_mod.schema_errors(json.loads(reply(run_dir, "c01"))) == []
    out = payload(invoke("fallback", "--run", str(run_dir), "--for", "chunk", "c01"))
    assert accept_mod.schema_errors(out["summary"]) == []


# ---- a good chunk reply -------------------------------------------------------


def test_a_good_reply_is_written_and_recorded(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    staged = stage(run_dir, "chunk-c01-1.txt", reply(run_dir, "c01"))
    result = invoke(
        "accept", "--run", str(run_dir), "--role", "chunk", "--subject", "c01",
        "--attempt", "1", "--model", MODEL, "--reply-file", str(staged), obj=seam,
    )  # fmt: skip
    assert result.exit_code == 0, result.stdout
    data = payload(result)
    assert list(data)[0] == "schema" and data["schema"] == "handoff-accept/1"
    assert (data["accepted"], data["code"], data["next"]) == (True, "ok", "wave_closed")
    assert data["chunk_state"] == "accepted" and data["bad_ln"] == 0
    assert not staged.exists()

    stored = run_dir / "summaries" / "c01.json"
    summary = json.loads(stored.read_text(encoding="utf-8"))
    assert list(summary)[:2] == ["schema", "source"]
    assert (summary["schema"], summary["source"]) == ("chunk-summary/1", "model")
    assert mode_of(stored) == 0o600 and mode_of(run_dir / "models.jsonl") == 0o600

    state = load(run_dir)
    assert state.state == "mapping"
    chunk = state.chunks[0]
    assert chunk["state"] == "accepted" and chunk["attempts"][0]["n"] == 1
    attempt = state.attempts[0]
    assert (attempt["role"], attempt["subject"], attempt["completion"]) == (
        "chunk", "c01", "complete",
    )  # fmt: skip
    assert attempt["requested_model"] == MODEL and attempt["code"] is None


def test_the_staged_file_is_set_to_mode_0600_before_it_is_read(
    tmp_path, seam, monkeypatch
):
    _, run_dir = prepared(tmp_path)
    seen: list[int] = []

    def spy(path, zero):
        seen.append(mode_of(path))
        path.unlink()

    monkeypatch.setattr(accept_mod, "discard", spy)
    assert accept(run_dir, "c01", 1, reply(run_dir, "c01"), seam=seam).exit_code == 0
    assert seen == [0o600]


def test_bad_ln_items_are_dropped_and_counted(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    meta = chunk_meta(run_dir)["c01"]
    over = {
        "decisions": [
            {"text": "use the cache", "why": "faster", "ln": meta["ln_end"]},
            {"text": "outside", "why": "none", "ln": meta["ln_end"] + 40},
        ],
        "errors": [{"text": "outside too", "ln": 99999}],
    }
    data = payload(accept(run_dir, "c01", 1, reply(run_dir, "c01", **over), seam=seam))
    assert (
        data["accepted"] is True and data["bad_ln"] == 2 and data["dropped_items"] == 2
    )
    summary = json.loads(
        (run_dir / "summaries" / "c01.json").read_text(encoding="utf-8")
    )
    assert [d["text"] for d in summary["decisions"]] == ["use the cache"]
    assert summary["errors"] == []


def test_a_quote_that_is_in_the_chunk_is_kept_and_one_that_is_not_is_dropped(
    tmp_path, seam
):
    _, run_dir = prepared(tmp_path)
    found = payload(
        accept(
            run_dir,
            "c01",
            1,
            reply(run_dir, "c01", quote="please finish the report"),
            seam=seam,
        )
    )
    assert found["warnings"] == []
    summary = json.loads(
        (run_dir / "summaries" / "c01.json").read_text(encoding="utf-8")
    )
    assert summary["quote"] == "please finish the report"

    again = tmp_path / "again"
    again.mkdir()
    _, other = prepared(again)
    missing = payload(
        accept(
            other,
            "c01",
            1,
            reply(other, "c01", quote="this text is nowhere"),
            seam=seam,
        )
    )
    assert missing["accepted"] is True and missing["warnings"] == ["quote_not_found"]
    stored = json.loads((other / "summaries" / "c01.json").read_text(encoding="utf-8"))
    assert "quote" not in stored


def test_a_summary_over_the_cap_is_cut_by_priority_in_code(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    first = chunk_meta(run_dir)["c01"]["ln_start"]
    long = "y" * 300
    over = {
        "goal_signals": [long] * 6,
        "ruled_out": [{"text": long, "why": long, "ln": first}] * 6,
        "standing_instructions": [{"text": "always run the tests", "ln": first}],
    }
    data = payload(accept(run_dir, "c01", 1, reply(run_dir, "c01", **over), seam=seam))
    assert data["accepted"] is True and data["dropped_items"] > 0
    summary = json.loads(
        (run_dir / "summaries" / "c01.json").read_text(encoding="utf-8")
    )
    assert len(json.dumps(summary, ensure_ascii=False)) <= Budget().summary_chars
    assert summary["standing_instructions"]  # the least cuttable array survives
    assert not summary["goal_signals"]  # the first one cut


# ---- failed replies -------------------------------------------------------------


def test_a_reply_with_a_secret_fails_the_attempt_and_leaves_no_trace(
    tmp_path, seam, monkeypatch
):
    secret = canary()
    _, run_dir = prepared(tmp_path)
    staged = stage(
        run_dir, "chunk-c01-1.txt", reply(run_dir, "c01", goal_signals=[secret])
    )
    seen: list[bytes] = []
    real = Path.unlink

    def spy(self, *args, **kwargs):
        if self == staged:
            seen.append(self.read_bytes())
        return real(self, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", spy)
    result = invoke(
        "accept", "--run", str(run_dir), "--role", "chunk", "--subject", "c01",
        "--attempt", "1", "--model", MODEL, "--reply-file", str(staged), obj=seam,
    )  # fmt: skip
    data = payload(result)
    assert (data["accepted"], data["code"], data["next"]) == (
        False,
        "scan_hit",
        "retry_same",
    )
    assert not staged.exists() and not list((run_dir / "staging").iterdir())
    assert seen and set(seen[0]) == {0}  # zero bytes, then unlinked
    assert secret not in result.stdout
    for path in run_dir.rglob("*"):
        if path.is_file():
            assert secret.encode() not in path.read_bytes(), path
    assert not (run_dir / "summaries" / "c01.json").exists()
    attempt = load(run_dir).attempts[0]
    assert (attempt["completion"], attempt["code"]) == ("invalid", "scan_hit")
    assert len(rows(run_dir)) == 1


# issue 1930: a secret name with a generated value fails the reply; a marker does not
@pytest.mark.parametrize(
    ("value", "accepted", "code"),
    [
        (None, False, "scan_hit"),
        ("[REDACTED]", True, "ok"),
        ("Bearer " + "[REDACTED]", True, "ok"),
    ],
)
def test_a_marker_after_a_secret_name_is_accepted_and_a_value_is_not(
    tmp_path, seam, value, accepted, code
):
    filled = 'token: "{v}"'.format(
        v=value or "".join(secrets.choice(ALNUM) for _ in range(20))
    )
    _, run_dir = prepared(tmp_path)
    text = reply(run_dir, "c01", goal_signals=[filled])
    data = payload(accept(run_dir, "c01", 1, text, seam=seam))
    assert (data["accepted"], data["code"]) == (accepted, code)


@pytest.mark.parametrize("template", ['token: "{v}"', "secret={v}"])
def test_has_secret_on_a_plain_text_reply_with_a_marker_and_with_a_value(template):
    value = "".join(secrets.choice(ALNUM) for _ in range(20))
    assert not accept_mod.has_secret(template.format(v="[REDACTED]"))
    assert accept_mod.has_secret(template.format(v=value))


def test_invalid_json_gives_bad_json(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    data = payload(accept(run_dir, "c01", 1, "this is { not json", seam=seam))
    assert (data["accepted"], data["code"], data["next"]) == (
        False,
        "bad_json",
        "retry_same",
    )
    assert not (run_dir / "summaries" / "c01.json").exists()


def test_a_wrong_schema_gives_schema_invalid_with_paths_and_no_values(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    marker = "marker-value-" + "".join(
        secrets.choice(string.ascii_lowercase) for _ in range(12)
    )
    bad = json.loads(reply(run_dir, "c01"))
    bad["decisions"] = [{"text": marker, "ln": "not a number"}]
    del bad["errors"]
    bad["extra"] = marker
    result = accept(run_dir, "c01", 1, json.dumps(bad), seam=seam)
    data = payload(result)
    assert data["code"] == "schema_invalid" and data["accepted"] is False
    details = " ".join(f["detail"] for f in data["failures"])
    assert "$.decisions[0]" in details and marker not in result.stdout
    assert len(data["failures"]) <= accept_mod.ERROR_LIMIT


def test_a_range_that_is_not_the_chunk_range_is_schema_invalid(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    data = payload(
        accept(run_dir, "c01", 1, reply(run_dir, "c01", range=[1, 2]), seam=seam)
    )
    assert (
        data["code"] == "schema_invalid"
        and data["failures"][0]["detail"] == "$.range:range"
    )


def test_a_page_without_a_citation_gives_coverage_missing(tmp_path, seam, monkeypatch):
    _, run_dir = build_run(tmp_path, monkeypatch)
    cid = first_chunk(run_dir)
    pages = chunk_meta(run_dir)[cid]["pages"]
    assert len(pages) >= 2
    one = [
        {"kind": "file", "text": "edited", "ln": pages[0]["ln_start"]},
    ]
    data = payload(
        accept(run_dir, cid, 1, reply(run_dir, cid, state_changes=one), seam=seam)
    )
    assert (data["accepted"], data["code"]) == (False, "coverage_missing")
    last = pages[-1]
    assert [f["detail"] for f in data["failures"]] == [
        f"L{last['ln_start']}-{last['ln_end']}"
    ]


def test_a_dropped_item_can_leave_a_page_uncovered(tmp_path, seam, monkeypatch):
    _, run_dir = build_run(tmp_path, monkeypatch)
    cid = first_chunk(run_dir)
    meta = chunk_meta(run_dir)[cid]
    pages = meta["pages"]
    mixed = [
        {"kind": "file", "text": "a", "ln": pages[0]["ln_start"]},
        {"kind": "file", "text": "b", "ln": meta["ln_end"] + 5},  # dropped: bad_ln
    ]
    data = payload(
        accept(run_dir, cid, 1, reply(run_dir, cid, state_changes=mixed), seam=seam)
    )
    assert data["code"] == "coverage_missing" and data["bad_ln"] == 1


def test_completion_words_are_recorded_without_a_reply(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    for n, (word, recorded) in enumerate(
        [("timed_out", "timed_out"), ("incomplete", "truncated")], 1
    ):
        data = payload(accept(run_dir, "c01", n, completion=word, seam=seam))
        assert data["accepted"] is False and data["code"] == word
        assert load(run_dir).attempts[-1]["completion"] == recorded
    assert len(rows(run_dir)) == 2


# ---- the ladder -------------------------------------------------------------------


def test_three_failed_attempts_end_in_a_facts_only_stand_in(
    tmp_path, seam, monkeypatch
):
    _, run_dir = build_run(tmp_path, monkeypatch)
    cid = first_chunk(run_dir)
    first = payload(accept(run_dir, cid, 1, "not json", seam=seam))
    assert first["next"] == "retry_same" and first["chunk_state"] == "running"
    second = payload(accept(run_dir, cid, 2, "not json", seam=seam))
    assert second["next"] == f"retry_next_model {NEXT_AGENT}"
    third = payload(
        accept(run_dir, cid, 3, completion="failed", model="muse-ember-1.1", seam=seam)
    )
    assert (third["next"], third["chunk_state"]) == ("stand_in", "stand_in")
    summary = json.loads(
        (run_dir / "summaries" / f"{cid}.json").read_text(encoding="utf-8")
    )
    assert summary["source"] == "facts" and accept_mod.schema_errors(summary) == []
    state = load(run_dir)
    assert [a["requested_model"] for a in state.attempts] == [
        MODEL,
        MODEL,
        "muse-ember-1.1",
    ]
    assert any(e["kind"] == "stand_in" for e in state.budget_events)
    assert len(rows(run_dir)) == 3
    # a further reply for a settled chunk is refused and records nothing
    later = payload(accept(run_dir, cid, 4, reply(run_dir, cid), seam=seam))
    assert (later["accepted"], later["code"]) == (False, "chunk_settled")
    assert len(load(run_dir).attempts) == 3


def test_with_no_proven_next_model_the_second_failure_is_a_stand_in(tmp_path):
    _, run_dir = prepared(tmp_path)
    unproven = HandoffSeam(roles_file=write_roles(tmp_path / "unproven.json", ()))
    assert (
        payload(accept(run_dir, "c01", 1, "x", seam=unproven))["next"] == "retry_same"
    )
    assert (
        payload(accept(run_dir, "c01", 2, "x", seam=unproven))["next"] == "wave_closed"
    )
    assert load(run_dir).chunks[0]["state"] == "stand_in"


def test_a_late_reply_is_recorded_timed_out_and_discarded(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    edit_state(run_dir, lambda s: setattr(s, "started_at", ago(3600)))
    staged = stage(run_dir, "chunk-c01-1.txt", reply(run_dir, "c01"))
    result = accept(run_dir, "c01", 1, reply(run_dir, "c01"), seam=seam)
    data = payload(result)
    assert (data["accepted"], data["code"], data["next"]) == (
        False,
        "timed_out",
        "retry_same",
    )
    assert not (run_dir / "summaries" / "c01.json").exists() and not staged.exists()
    assert load(run_dir).attempts[0]["completion"] == "timed_out"


def test_a_retry_is_late_only_after_its_own_allowance(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    assert payload(accept(run_dir, "c01", 1, "x", seam=seam))["next"] == "retry_same"
    edit_state(run_dir, lambda s: s.attempts[0].update(closed_at=ago(3600)))
    data = payload(accept(run_dir, "c01", 2, reply(run_dir, "c01"), seam=seam))
    assert data["code"] == "timed_out"


# ---- waves ---------------------------------------------------------------------------


def test_a_reply_for_wave_two_while_wave_one_is_open_is_wave_order(
    tmp_path, seam, monkeypatch
):
    data, run_dir = build_run(tmp_path, monkeypatch)
    later = data["waves"][1][0]
    result = payload(accept(run_dir, later, 1, reply(run_dir, later), seam=seam))
    assert (result["accepted"], result["code"]) == (False, "wave_order")
    assert not (run_dir / "summaries" / f"{later}.json").exists()
    state = load(run_dir)
    assert (
        state.attempts[0]["completion"] == "failed"
        and state.attempts[0]["code"] == "wave_order"
    )
    assert next(c for c in state.chunks if c["id"] == later)["state"] == "running"


def test_a_fake_dispatcher_runs_at_most_three_chunks_and_starts_with_the_newest(
    tmp_path, seam, monkeypatch
):
    data, run_dir = build_run(tmp_path, monkeypatch)
    meta = chunk_meta(run_dir)
    assert len(meta) >= 10
    newest = sorted(meta, key=lambda c: meta[c]["ln_start"], reverse=True)[:3]
    assert data["waves"][0] == newest

    running = list(data["waves"][0])
    peak, seen = len(running), []
    while running:
        cid = running.pop(0)
        out = payload(accept(run_dir, cid, 1, reply(run_dir, cid), seam=seam))
        assert out["accepted"] is True, out
        step = out["next"].split()
        if step[0] == "wave_closed":
            assert running == []  # a wave closes only when its last chunk is accepted
            running.extend(step[1:])
            seen.append(list(step[1:]))
        peak = max(peak, len(running))
    assert peak <= 3
    assert seen[:-1] == data["waves"][1:] and seen[-1] == []
    state = load(run_dir)
    assert (
        all(c["state"] == "accepted" for c in state.chunks) and state.state == "mapping"
    )


# ---- deadline and token ceiling --------------------------------------------------------


def test_after_the_deadline_no_wave_opens_and_open_chunks_get_stand_ins(
    tmp_path, seam, monkeypatch
):
    data, run_dir = build_run(tmp_path, monkeypatch)
    edit_state(run_dir, lambda s: setattr(s, "deadline_at", ago(5)))
    cid = data["waves"][0][0]
    out = payload(accept(run_dir, cid, 1, reply(run_dir, cid), seam=seam))
    assert out["accepted"] is True and out["next"] == "wave_closed"
    state = load(run_dir)
    assert [c["state"] for c in state.chunks if c["id"] == cid] == ["accepted"]
    others = [c for c in state.chunks if c["id"] != cid]
    assert all(c["state"] == "stand_in" for c in others)
    assert all((run_dir / "summaries" / f"{c['id']}.json").exists() for c in others)
    assert [e["kind"] for e in state.budget_events].count("deadline") == 1


def test_after_the_token_ceiling_no_wave_opens(tmp_path, seam, monkeypatch):
    data, run_dir = build_run(tmp_path, monkeypatch)
    edit_state(run_dir, lambda s: s.budget.update(token_ceiling=10))
    cid = data["waves"][0][0]
    out = payload(accept(run_dir, cid, 1, "not json", seam=seam))
    assert out["next"] == "wave_closed"  # the retry is not opened either
    state = load(run_dir)
    assert all(c["state"] == "stand_in" for c in state.chunks)
    assert any(e["kind"] == "token_ceiling" for e in state.budget_events)


# ---- idempotency ------------------------------------------------------------------------


def test_identical_bytes_for_the_same_attempt_are_a_no_op(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    text = reply(run_dir, "c01")
    first = payload(accept(run_dir, "c01", 1, text, seam=seam))
    before = load(run_dir)
    again = accept(run_dir, "c01", 1, text, seam=seam)
    data = payload(again)
    assert again.exit_code == 0 and data["replayed"] is True
    assert (data["accepted"], data["code"], data["next"]) == (True, "ok", first["next"])
    after = load(run_dir)
    assert after.rev == before.rev and len(after.attempts) == 1
    assert len(rows(run_dir)) == 1
    assert not list((run_dir / "staging").iterdir())


def test_different_bytes_for_the_same_attempt_are_an_identity_conflict(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    accept(run_dir, "c01", 1, reply(run_dir, "c01"), seam=seam)
    other = reply(run_dir, "c01", goal_signals=["something else"])
    result = accept(run_dir, "c01", 1, other, seam=seam)
    data = payload(result)
    assert result.exit_code == 0
    assert (data["accepted"], data["code"]) == (False, "identity_conflict")
    summary = json.loads(
        (run_dir / "summaries" / "c01.json").read_text(encoding="utf-8")
    )
    assert summary["goal_signals"] == ["finish the report"]
    assert len(load(run_dir).attempts) == 1 and len(rows(run_dir)) == 1


def test_a_replayed_completion_is_a_no_op_too(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    accept(run_dir, "c01", 1, completion="failed", seam=seam)
    assert (
        payload(accept(run_dir, "c01", 1, completion="failed", seam=seam))["replayed"]
        is True
    )
    other = payload(accept(run_dir, "c01", 1, completion="timed_out", seam=seam))
    assert other["code"] == "identity_conflict"
    assert len(load(run_dir).attempts) == 1


# ---- stand-in through accept ---------------------------------------------------------------


def test_the_fallback_summary_is_accepted_and_the_chunk_becomes_a_stand_in(
    tmp_path, seam
):
    _, run_dir = prepared(tmp_path)
    out = payload(invoke("fallback", "--run", str(run_dir), "--for", "chunk", "c01"))
    stand_in = out["summary"]
    assert stand_in["uncovered"] is not None
    data = payload(accept(run_dir, "c01", 1, json.dumps(stand_in), seam=seam))
    assert (data["accepted"], data["code"], data["chunk_state"]) == (
        True,
        "ok",
        "stand_in",
    )
    stored = json.loads(
        (run_dir / "summaries" / "c01.json").read_text(encoding="utf-8")
    )
    assert stored["source"] == "facts" and stored["uncovered"] == stand_in["uncovered"]
    assert load(run_dir).chunks[0]["state"] == "stand_in"


# ---- misuse ----------------------------------------------------------------------------------


def test_misuse_exits_2_and_changes_nothing(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    text = reply(run_dir, "c01")
    both = invoke(
        "accept", "--run", str(run_dir), "--role", "chunk", "--subject", "c01",
        "--attempt", "1", "--model", MODEL, "--reply-file", "x", "--completion", "failed",
        obj=seam,
    )  # fmt: skip
    neither = invoke(
        "accept", "--run", str(run_dir), "--role", "chunk", "--subject", "c01",
        "--attempt", "1", "--model", MODEL, obj=seam,
    )  # fmt: skip
    assert both.exit_code == 2 and neither.exit_code == 2
    assert accept(run_dir, "c99", 1, text, seam=seam).exit_code == 2  # no such chunk
    assert (
        accept(run_dir, "c01", 2, text, seam=seam).exit_code == 2
    )  # attempt out of order
    assert accept(run_dir, "c01", 1, text, role="reviewer", seam=seam).exit_code == 2
    assert load(run_dir).attempts == [] and not (run_dir / "models.jsonl").exists()


def test_a_reply_file_outside_the_staging_folder_is_refused_and_kept(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    elsewhere = tmp_path / "keep-me.txt"
    elsewhere.write_text(reply(run_dir, "c01"), encoding="utf-8")
    result = invoke(
        "accept", "--run", str(run_dir), "--role", "chunk", "--subject", "c01",
        "--attempt", "1", "--model", MODEL, "--reply-file", str(elsewhere), obj=seam,
    )  # fmt: skip
    assert result.exit_code == 2 and elsewhere.exists()
    link = run_dir / "staging"
    link.mkdir(exist_ok=True)
    (link / "chunk-c01-1.txt").symlink_to(elsewhere)
    linked = invoke(
        "accept", "--run", str(run_dir), "--role", "chunk", "--subject", "c01",
        "--attempt", "1", "--model", MODEL,
        "--reply-file", str(link / "chunk-c01-1.txt"), obj=seam,
    )  # fmt: skip
    assert linked.exit_code == 2 and elsewhere.exists()


def test_a_chunk_reply_is_refused_when_the_run_has_moved_on(tmp_path, seam):
    _, run_dir = prepared(tmp_path)
    to_state(run_dir, "mapping", "assembling")
    assert accept(run_dir, "c01", 1, reply(run_dir, "c01"), seam=seam).exit_code == 2


# ---- models.jsonl --------------------------------------------------------------------------------


def test_the_rows_hold_the_16_keys_of_the_eval_reader_plus_identity_source(
    tmp_path, seam
):
    _, run_dir = prepared(tmp_path)
    accept(run_dir, "c01", 1, "not json", seam=seam)
    accept(run_dir, "c01", 2, reply(run_dir, "c01"), seam=seam)
    assert accept_mod.ROW_KEYS == calls.ROW_FIELDS

    read = calls.read_calls(run_dir / "models.jsonl")
    assert len(read) == 2
    for row in read:
        assert set(row) == set(calls.ROW_FIELDS) | {"form"}
        assert "identity_source" not in row and row["form"] == "models.jsonl"
    local = rows(run_dir)
    assert [list(r) for r in local] == [[*calls.ROW_FIELDS, "identity_source"]] * 2
    row = local[1]
    # a Claude model is launched by its family name (issue 1716)
    assert row["requested_model"] == MODEL
    assert row["launched_model"] == "claude-gw-current-claude-haiku"
    assert (row["served_model"], row["proof"], row["status"]) == (
        None,
        "none",
        "unknown",
    )
    assert (row["role"], row["config"]) == ("reader", f"handoff:reader:{MODEL}")
    assert (row["identity_source"], row["outcome"], row["run_id"]) == (
        "unknown", "complete", load(run_dir).run_id,
    )  # fmt: skip
    assert local[0]["outcome"] == "invalid" and local[0]["call_id"] != row["call_id"]


def test_no_handoff_module_outside_eval_imports_the_eval_harness_or_holds_the_prefix():
    folder = Path(handoff_pkg.__file__).parent
    prefix = load_roles().gateway_prefix
    for path in sorted(folder.rglob("*.py")):
        if "eval" in path.relative_to(folder).parts:
            continue
        source = path.read_text(encoding="utf-8")
        assert prefix not in source, path
        for node in ast.walk(ast.parse(source)):
            names = []
            if isinstance(node, ast.ImportFrom):
                names = [node.module or "", *(a.name for a in node.names)]
            elif isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            assert not any(n.split(".")[-1] == "calls" for n in names), path


# ---- the assembler -----------------------------------------------------------------------------------


def good_draft(run_dir: Path, extra: list[str] | None = None) -> str:
    """The nine model sections, every critical fact in the first one."""
    facts = json.loads((run_dir / "facts.json").read_text(encoding="utf-8"))
    lines: list[str] = []
    for section in contract.MODEL_SECTIONS:
        lines.append(section.heading)
        if section.heading == "## Goal and current status":
            for fact in facts["critical"]:
                text = " ".join(fact["text"].split())
                lines.append(f"- {text} (observed) [L{fact['ln']}]")
        if section.heading == "## Commands and tests":
            lines.extend(extra or [])
    return "\n".join(lines) + "\n"


FIXMAP = (
    "\n## Fix map\n\n```fixmap-v1\n"
    '{"id": "L1", "action": "applied", "reason": "added the missing source"}\n'
    '{"id": "L2", "action": "rejected", "reason": "the claim is right"}\n```\n'
)


def assemble_run(tmp_path: Path, *states: str) -> Path:
    _, run_dir = prepared(tmp_path)
    to_state(run_dir, "mapping", *states)
    return run_dir


def accept_draft(
    run_dir, subject, attempt, text, seam, model="gpt-6.1-sol", completion=None
):
    return accept(
        run_dir,
        subject,
        attempt,
        text,
        role="assembler",
        model=model,
        completion=completion,
        seam=seam,
    )


def test_a_good_draft_is_written_to_draft_1(tmp_path, seam):
    run_dir = assemble_run(tmp_path, "assembling")
    result = accept_draft(run_dir, "draft-1", 1, good_draft(run_dir), seam)
    data = payload(result)
    assert (data["accepted"], data["code"], data["next"]) == (True, "ok", "done")
    draft = run_dir / "draft-1.md"
    assert (
        draft.read_text(encoding="utf-8") == good_draft(run_dir)
        and mode_of(draft) == 0o600
    )
    state = load(run_dir)
    assert state.state == "assembling"
    attempt = state.attempts[0]
    assert (attempt["role"], attempt["subject"], attempt["requested_model"]) == (
        "assembler", "draft-1", "gpt-6.1-sol",
    )  # fmt: skip
    assert (
        attempt["completion"] == "complete"
        and not (run_dir / "degraded-handoff.md").exists()
    )
    row = rows(run_dir)[0]
    assert (row["role"], row["config"]) == ("chair", "handoff:chair:gpt-6.1-sol")


def test_a_bad_draft_gets_one_repair_turn_and_a_good_repair_is_done(tmp_path, seam):
    run_dir = assemble_run(tmp_path, "assembling")
    bad = accept_draft(run_dir, "draft-1", 1, "just prose, no headings\n", seam)
    data = payload(bad)
    assert (data["accepted"], data["code"], data["next"]) == (
        False,
        "draft_invalid",
        "retry_same",
    )
    assert {f["code"] for f in data["failures"]} >= {"missing_heading"}
    assert not (run_dir / "draft-1.md").exists()
    good = payload(accept_draft(run_dir, "draft-1", 2, good_draft(run_dir), seam))
    assert (good["accepted"], good["next"]) == (True, "done")
    assert (run_dir / "draft-1.md").exists()
    assert load(run_dir).assembler["repair_used"] is True


def test_a_failed_repair_writes_the_fallback_document_and_marks_the_run_degraded(
    tmp_path, seam
):
    run_dir = assemble_run(tmp_path, "assembling")
    accept_draft(run_dir, "draft-1", 1, "no headings\n", seam)
    out = payload(accept_draft(run_dir, "draft-1", 2, "still no headings\n", seam))
    assert (out["accepted"], out["next"], out["degraded"]) == (False, "done", True)
    state = load(run_dir)
    assert (state.state, state.status) == ("degraded", "DEGRADED")
    assert state.assembler["fallback_used"] is True
    doc = run_dir / "degraded-handoff.md"
    assert doc.exists() and doc.read_text(encoding="utf-8").splitlines()[0].startswith(
        "status: DEGRADED"
    )
    assert not (run_dir / "draft-1.md").exists()
    assert (
        len(rows(run_dir)) == 2
        and [a["code"] for a in state.attempts] == ["draft_invalid"] * 2
    )


def test_a_repair_that_fails_only_on_the_caps_is_trimmed_once(tmp_path, seam):
    run_dir = assemble_run(tmp_path, "assembling")
    filler = "z" * 300
    extra = [f"- {filler} {i} (observed) [L1]" for i in range(11)]
    big = good_draft(run_dir, extra)
    bigger = big.replace(
        "## Files and branches\n",
        "## Files and branches\n"
        + "\n".join(f"- {filler} f{i} (observed) [L1]" for i in range(11))
        + "\n",
    )
    bigger = bigger.replace(
        "## Decisions made and why\n",
        "## Decisions made and why\n"
        + "\n".join(f"- {filler} d{i} (observed) [L1]" for i in range(11))
        + "\n",
    )
    check = payload(
        invoke(
            "check",
            "--run",
            str(run_dir),
            "--draft",
            str(stage(run_dir, "d.md", bigger)),
        )
    )
    assert {f["code"] for f in check["failures"]} == {"over_chars"}
    first = payload(accept_draft(run_dir, "draft-1", 1, bigger, seam))
    assert first["next"] == "retry_same" and not (run_dir / "draft-1.md").exists()
    second = payload(accept_draft(run_dir, "draft-1", 2, bigger, seam))
    assert (second["accepted"], second["code"], second["next"]) == (
        True,
        "trimmed",
        "done",
    )
    text = (run_dir / "draft-1.md").read_text(encoding="utf-8")
    assert len(text) < len(bigger)
    again = payload(
        invoke("check", "--run", str(run_dir), "--draft", str(run_dir / "draft-1.md"))
    )
    assert again["ok"] is True
    assert load(run_dir).state == "assembling"  # not degraded


def test_a_secret_in_a_draft_fails_the_attempt(tmp_path, seam):
    secret = canary()
    run_dir = assemble_run(tmp_path, "assembling")
    result = accept_draft(
        run_dir, "draft-1", 1, good_draft(run_dir) + f"- {secret}\n", seam
    )
    data = payload(result)
    assert (data["code"], data["next"]) == ("scan_hit", "retry_same")
    assert secret not in result.stdout and not (run_dir / "draft-1.md").exists()
    for path in run_dir.rglob("*"):
        if path.is_file():
            assert secret.encode() not in path.read_bytes(), path


def test_assembler_transport_failures_climb_the_ladder_then_fall_back(tmp_path, seam):
    run_dir = assemble_run(tmp_path, "assembling")
    one = payload(
        accept_draft(run_dir, "draft-1", 1, None, seam, completion="timed_out")
    )
    assert one["next"] == "retry_same"
    two = payload(accept_draft(run_dir, "draft-1", 2, None, seam, completion="failed"))
    assert two["next"] == "retry_next_model handoff-muse-wonder-1-0"
    three = payload(
        accept_draft(
            run_dir,
            "draft-1",
            3,
            None,
            seam,
            model="muse-wonder-1.0",
            completion="failed",
        )
    )
    assert (three["next"], three["degraded"]) == ("done", True)
    assert (
        load(run_dir).status == "DEGRADED"
        and (run_dir / "degraded-handoff.md").exists()
    )


def test_a_draft_two_without_a_fix_map_is_an_invalid_reply(tmp_path, seam):
    run_dir = assemble_run(tmp_path, "assembling", "reviewing", "revising")
    data = payload(accept_draft(run_dir, "draft-2", 1, good_draft(run_dir), seam))
    assert (data["accepted"], data["code"], data["next"]) == (
        False,
        "fixmap_invalid",
        "retry_same",
    )
    assert (
        not (run_dir / "draft-2.md").exists() and not (run_dir / "fixmap-2.md").exists()
    )
    broken = good_draft(run_dir) + "\n## Fix map\n\n```fixmap-v1\n{not json}\n```\n"
    again = payload(accept_draft(run_dir, "draft-2", 2, broken, seam))
    assert again["code"] == "fixmap_invalid" and again["degraded"] is True


def test_a_good_draft_two_is_written_without_its_fix_map(tmp_path, seam):
    run_dir = assemble_run(tmp_path, "assembling", "reviewing", "revising")
    reply_text = good_draft(run_dir) + FIXMAP
    data = payload(accept_draft(run_dir, "draft-2", 1, reply_text, seam))
    assert (data["accepted"], data["next"]) == (True, "done")
    draft = (run_dir / "draft-2.md").read_text(encoding="utf-8")
    assert "## Fix map" not in draft and "fixmap-v1" not in draft
    assert draft == good_draft(run_dir)
    fixmap = run_dir / "fixmap-2.md"
    assert (
        fixmap.read_text(encoding="utf-8").startswith("## Fix map")
        and mode_of(fixmap) == 0o600
    )
    assert "fixmap-v1" in fixmap.read_text(encoding="utf-8")
    checked = payload(
        invoke("check", "--run", str(run_dir), "--draft", str(run_dir / "draft-2.md"))
    )
    assert checked["ok"] is True
    from superclaude.cli.review.findings import parse_fixmap

    assert parse_fixmap(fixmap.read_text(encoding="utf-8"))["ok"] is True
    assert load(run_dir).state == "revising"


def test_a_fix_map_placed_first_is_cut_out_cleanly():
    text = '## Fix map\n\n```fixmap-v1\n{"id": "L1", "action": "applied", "reason": "x"}\n```\n\n## Goal and current status\n- a\n'
    draft, section = accept_mod.split_fixmap(text)
    assert draft == "## Goal and current status\n- a\n"
    assert section.startswith("## Fix map") and section.rstrip().endswith("```")


def test_assembler_subjects_and_states_must_match(tmp_path, seam):
    run_dir = assemble_run(tmp_path)  # mapping: no draft is expected yet
    assert accept_draft(run_dir, "draft-1", 1, good_draft(run_dir), seam).exit_code == 2
    to_state(run_dir, "assembling")
    assert (
        accept_draft(
            run_dir, "draft-2", 1, good_draft(run_dir) + FIXMAP, seam
        ).exit_code
        == 2
    )
    assert accept_draft(run_dir, "c01", 1, good_draft(run_dir), seam).exit_code == 2
    ok = payload(accept_draft(run_dir, "draft-1", 1, good_draft(run_dir), seam))
    replay = payload(accept_draft(run_dir, "draft-1", 1, good_draft(run_dir), seam))
    assert ok["accepted"] is True and replay["replayed"] is True
