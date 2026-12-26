"""Tests for the /sc:handoff core verbs prepare, scan, check and fallback.

Every log is synthetic and lives under tmp_path. No complete secret literal lives in
this file: the canary token is built at run time from a prefix and a random suffix.
Nothing here calls a model or the network.
"""

from __future__ import annotations

import ast
import builtins
import hashlib
import io
import json
import os
import re
import secrets
import stat
import string
import traceback
from datetime import datetime, timezone
from pathlib import Path

import click
import pytest
from click.testing import CliRunner
from test_review_handoff_prepare import make_seam

from superclaude.cli.review import handoff_cmd
from superclaude.cli.review.handoff import contract
from superclaude.cli.review.handoff.runstate import load, save, transition
from superclaude.cli.review.handoff_cmd import HandoffSeam, command

ALNUM = string.ascii_letters + string.digits
RUN_ID = re.compile(r"^hf-\d{8}T\d{6}Z-[0-9a-f]{8}-\d+$")
VERBS = {"prepare", "scan", "check", "fallback"}


def canary() -> str:
    return "ghs_" + "".join(secrets.choice(ALNUM) for _ in range(40))


def jl(*records: dict) -> str:
    return "".join(json.dumps(r) + "\n" for r in records)


def human(text: str, n: int) -> dict:
    return {
        "type": "user",
        "timestamp": f"2026-12-23T00:00:{n:02d}Z",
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


def make_log(tmp_path: Path, *, secret: str = "", name: str = "session.jsonl") -> Path:
    records = [
        human("please finish the report " + secret, 1),
        assistant(
            {"type": "text", "text": "I will edit the file and run the tests"},
            tool_use("t1", "Edit", file_path="/work/tree/report.py"),
        ),
        tool_result("t1", "edited"),
        assistant(tool_use("t2", "Bash", command="uv run pytest " + secret)),
        tool_result("t2", "1 failed", True),
        assistant({"type": "text", "text": "the test failed, fixing it"}),
        human("good, now write the summary", 7),
    ]
    path = tmp_path / name
    path.write_text(jl(*records), encoding="utf-8")
    return path


CONTEXT: dict[str, HandoffSeam] = {}  # filled per test by ``context_object``


@pytest.fixture(autouse=True)
def context_object(tmp_path_factory, monkeypatch) -> HandoffSeam:
    """What ``prepare`` needs: a gateway, proven models, agent files and briefs."""
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_ENV", "gateway")
    seam = make_seam(tmp_path_factory.mktemp("context"))
    monkeypatch.setitem(CONTEXT, "seam", seam)
    return seam


def invoke(*args: str, obj=None, input: str | None = None):
    if obj is None and args[0] == "prepare":
        obj = CONTEXT["seam"]
    return CliRunner().invoke(command, list(args), obj=obj, input=input)


def payload(result) -> dict:
    return json.loads(result.stdout)


def prepared(tmp_path: Path, **kwargs) -> tuple[dict, Path]:
    log = make_log(tmp_path, **kwargs)
    out = tmp_path / "out" / "handoff.md"
    result = invoke("prepare", "--log", str(log), "--output", str(out))
    assert result.exit_code == 0, result.stdout
    data = payload(result)
    return data, Path(data["run_dir"])


def mode_of(path: Path) -> int:
    return stat.S_IMODE(os.stat(path).st_mode)


def good_draft(run_dir: Path) -> str:
    """The nine model sections, every critical fact in the first one."""
    facts = json.loads((run_dir / "facts.json").read_text(encoding="utf-8"))
    lines: list[str] = []
    for section in contract.MODEL_SECTIONS:
        lines.append(section.heading)
        if section.heading == "## Goal and current status":
            for fact in facts["critical"]:
                text = " ".join(fact["text"].split())
                lines.append(f"- {text} (observed) [L{fact['ln']}]")
    return "\n".join(lines) + "\n"


# ---- the group ---------------------------------------------------------------


def test_the_group_is_named_handoff_and_holds_the_four_verbs():
    assert command.name == "handoff"
    assert VERBS <= set(command.commands)


# ---- prepare: success --------------------------------------------------------


def test_prepare_writes_the_run_folder_and_prints_one_json_object(tmp_path):
    data, run_dir = prepared(tmp_path)
    assert list(data)[0] == "schema"
    assert data["schema"] == "handoff-prepare/1"
    for name in (
        "frozen.jsonl",
        "facts.json",
        "chunks.json",
        "waves.json",
        "run.json",
        ".gitignore",
    ):
        assert (run_dir / name).is_file(), name
    assert (run_dir / ".gitignore").read_text(encoding="utf-8") == "*\n"
    out = tmp_path / "out" / "handoff.md"
    assert run_dir.parent == out.parent / ".handoff-runs"
    assert run_dir.name == f"handoff-{data['run_id']}"

    state = load(run_dir)
    assert (state.state, state.rev, state.run_id) == ("prepared", 1, data["run_id"])
    assert RUN_ID.match(state.run_id)
    assert state.run_id.endswith(f"-{os.getpid()}")
    assert state.run_id.split("-")[2] == state.source["covered_sha256"][:8]
    assert state.out == str(out)
    assert state.out_at_prepare == {"exists": False, "sha256": None}
    assert state.source["frozen_lines"] == data["frozen_lines"] == 7
    assert state.source["format"] == "jsonl"
    first = state.chunks[0]
    assert (first["id"], first["state"], first["wave"]) == ("c01", "pending", 1)
    assert (first["ln_start"], first["ln_end"]) == (1, 7)
    assert state.n_max == data["n_max"] == 18
    assert state.skeleton is None and not out.exists()
    started = datetime.strptime(state.started_at, "%Y-%m-%dT%H:%M:%SZ")
    deadline = datetime.strptime(state.deadline_at, "%Y-%m-%dT%H:%M:%SZ")
    assert (deadline - started).total_seconds() == state.budget["wall_s"]


def test_prepare_default_output_is_under_dev_handoffs(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    make_log(tmp_path, name="session.v2.jsonl")
    result = invoke("prepare", "--log", "session.v2.jsonl")
    assert result.exit_code == 0, result.stdout
    out = Path(payload(result)["out"])
    assert out == Path.cwd() / ".dev" / "handoffs" / "session.v2.md"
    assert (out.parent / ".handoff-runs").is_dir()


def test_prepare_run_root_option_moves_the_run_folder(tmp_path):
    log = make_log(tmp_path)
    root = tmp_path / "runs"
    out = tmp_path / "out" / "h.md"
    result = invoke(
        "prepare", "--log", str(log), "--output", str(out), "--run-root", str(root)
    )
    assert result.exit_code == 0, result.stdout
    assert Path(payload(result)["run_dir"]).parent == root
    assert not (out.parent / ".handoff-runs").exists()


def test_prepare_records_the_output_file_it_found(tmp_path):
    log = make_log(tmp_path)
    out = tmp_path / "out" / "h.md"
    out.parent.mkdir()
    out.write_bytes(b"older handoff\n")
    result = invoke("prepare", "--log", str(log), "--output", str(out))
    state = load(Path(payload(result)["run_dir"]))
    sha = hashlib.sha256(b"older handoff\n").hexdigest()
    assert state.out_at_prepare == {"exists": True, "sha256": sha}
    assert out.read_bytes() == b"older handoff\n"


def test_run_folder_and_files_have_the_modes_of_the_run_state(tmp_path):
    _, run_dir = prepared(tmp_path)
    assert mode_of(run_dir.parent) == 0o700
    assert mode_of(run_dir) == 0o700
    for path in run_dir.rglob("*"):
        assert mode_of(path) == (0o700 if path.is_dir() else 0o600), path


def test_prepare_counts_redactions_from_facts_and_keeps_the_secret_out(tmp_path):
    secret = canary()
    data, run_dir = prepared(tmp_path, secret=secret)
    assert sum(data["redactions"].values()) > 0
    assert data["redactions"] == load(run_dir).redactions
    for path in run_dir.rglob("*"):
        if path.is_file():
            assert secret.encode() not in path.read_bytes(), path


def test_every_printed_string_is_redacted(tmp_path):
    secret = canary()
    log = make_log(tmp_path)
    out = tmp_path / "out" / f"{secret}.md"
    result = invoke("prepare", "--log", str(log), "--output", str(out))
    assert result.exit_code == 0, result.stdout
    assert secret not in result.stdout


def test_a_second_prepare_in_the_same_second_cannot_reuse_the_run_folder(
    tmp_path, monkeypatch
):
    class Frozen(datetime):
        @classmethod
        def now(cls, tz=None):
            return datetime(2026, 12, 23, tzinfo=tz or timezone.utc)

    monkeypatch.setattr(handoff_cmd, "datetime", Frozen)
    log = make_log(tmp_path)
    out = tmp_path / "out" / "h.md"
    args = ("prepare", "--log", str(log), "--output", str(out))
    first = invoke(*args)
    assert first.exit_code == 0, first.stdout
    run_dir = Path(payload(first)["run_dir"])
    assert "-hf-20261223T000000Z-" in run_dir.name
    second = invoke(*args)
    assert second.exit_code == 2
    assert "reason=internal_usage" in second.stdout
    assert load(run_dir).state == "prepared"  # the first run is untouched


# ---- prepare: failures -------------------------------------------------------


def failure_line(reason: str, code: int = 2) -> str:
    return (
        f"handoff: failed code={code} reason={reason} "
        "output_unchanged=true run=none diagnostic=none"
    )


@pytest.mark.parametrize(
    ("reason", "content"),
    [
        ("unreadable_log", None),
        ("empty_log", b""),
        ("empty_log", b'{"type":"user"}'),  # no complete line
        (
            "no_conversation",
            jl({"type": "system", "content": "hello"}, {"type": "system"}).encode(),
        ),
    ],
)
def test_prepare_refuses_a_bad_log_and_writes_no_run_folder(tmp_path, reason, content):
    log = tmp_path / "bad.jsonl"
    if content is not None:
        log.write_bytes(content)
    out = tmp_path / "out" / "h.md"
    result = invoke("prepare", "--log", str(log), "--output", str(out))
    assert result.exit_code == 2
    assert result.stdout.strip() == failure_line(reason)
    assert not (tmp_path / "out").exists()  # no run folder, no root, no output folder


def test_prepare_exits_2_when_the_output_folder_cannot_be_made(tmp_path):
    log = make_log(tmp_path)
    blocker = tmp_path / "afile"
    blocker.write_text("x", encoding="utf-8")
    out = blocker / "sub" / "h.md"
    result = invoke("prepare", "--log", str(log), "--output", str(out))
    assert result.exit_code == 2
    assert result.stdout.strip() == failure_line("output_dir_not_writable")


@pytest.mark.skipif(os.geteuid() == 0, reason="root can write anywhere")
def test_prepare_exits_2_when_the_output_folder_is_read_only(tmp_path):
    log = make_log(tmp_path)
    folder = tmp_path / "ro"
    folder.mkdir(mode=0o500)
    result = invoke("prepare", "--log", str(log), "--output", str(folder / "h.md"))
    assert result.exit_code == 2
    assert result.stdout.strip() == failure_line("output_dir_not_writable")
    assert not (folder / ".handoff-runs").exists()


# ---- scan --------------------------------------------------------------------


def test_scan_counts_by_pattern_name_and_exits_4_on_a_hit(tmp_path):
    secret = canary()
    target = tmp_path / "reply.txt"
    target.write_text(f"here is a token {secret} for you\n", encoding="utf-8")
    result = invoke("scan", "--path", str(target))
    assert result.exit_code == 4
    data = payload(result)
    assert list(data)[0] == "schema" and data["schema"] == "handoff-scan/1"
    assert data["total"] >= 1 and sum(data["hits"].values()) == data["total"]
    assert secret not in result.stdout and "text" not in data


def _filled_api_key() -> tuple[str, str]:
    value = "".join(secrets.choice(ALNUM) for _ in range(40))
    return 'api_key = "{v}"'.format(v=value), value


def test_scan_reports_the_assignment_pattern_of_issue_1930(tmp_path):
    text, value = _filled_api_key()
    target = tmp_path / "reply.txt"
    target.write_text(text + "\n", encoding="utf-8")
    result = invoke("scan", "--path", str(target))
    assert result.exit_code == 4
    assert payload(result)["hits"] == {"secret_assignment": 1}
    assert value not in result.stdout

    shown = invoke("scan", "--path", str(target), "--redact")
    assert shown.exit_code == 0 and value not in shown.stdout

    target.write_text(json.dumps({"note": text}), encoding="utf-8")
    raw = invoke("scan", "--path", str(target))
    assert raw.exit_code == 4 and value not in raw.stdout


@pytest.mark.parametrize("template", ["secret=\n{v}", "passphrase: \n{v}"])
def test_safe_cleans_again_after_it_joins_the_lines(template):
    value = "".join(secrets.choice(string.ascii_letters) for _ in range(30))
    assert value not in handoff_cmd._safe(template.format(v=value), 400)


def test_scan_redact_exits_0_and_reports_only_redacted_text(tmp_path):
    secret = canary()
    target = tmp_path / "reply.txt"
    target.write_text(f"here is a token {secret} for you\n", encoding="utf-8")
    result = invoke("scan", "--path", str(target), "--redact")
    assert result.exit_code == 0
    data = payload(result)
    assert data["total"] >= 1 and data["redacted"] is True
    assert secret not in result.stdout and "for you" in data["text"]


def test_scan_reads_standard_input(tmp_path):
    secret = canary()
    result = invoke("scan", "--stdin", input=f"x {secret} y\n")
    assert result.exit_code == 4 and secret not in result.stdout
    clean = invoke("scan", "--stdin", input="nothing to see\n")
    assert clean.exit_code == 0 and payload(clean)["total"] == 0


def test_scan_wants_exactly_one_source(tmp_path):
    target = tmp_path / "f.txt"
    target.write_text("x", encoding="utf-8")
    assert invoke("scan").exit_code == 2
    assert invoke("scan", "--path", str(target), "--stdin").exit_code == 2
    assert invoke("scan", "--path", str(tmp_path / "missing.txt")).exit_code == 2


# ---- check -------------------------------------------------------------------


def test_check_prints_ok_for_a_good_draft_in_mode_draft(tmp_path):
    _, run_dir = prepared(tmp_path)
    draft = tmp_path / "draft.md"
    draft.write_text(good_draft(run_dir), encoding="utf-8")
    result = invoke("check", "--run", str(run_dir), "--draft", str(draft))
    assert result.exit_code == 0
    data = payload(result)
    assert list(data)[0] == "schema" and data["schema"] == "handoff-check/1"
    assert data["ok"] is True and data["failures"] == []
    final = invoke("check", "--run", str(run_dir), "--draft", str(draft), "--final")
    assert final.exit_code == 0
    assert payload(final)["ok"] is False  # no header block, no code-built sections


def test_check_prints_failures_without_the_matched_text(tmp_path):
    _, run_dir = prepared(tmp_path)
    secret = canary()
    draft = tmp_path / "draft.md"
    draft.write_text(good_draft(run_dir) + f"- {secret} no mark\n", encoding="utf-8")
    result = invoke("check", "--run", str(run_dir), "--draft", str(draft))
    assert result.exit_code == 0
    data = payload(result)
    assert data["ok"] is False and data["failures"]
    assert all(set(f) == {"code", "detail"} for f in data["failures"])
    assert secret not in result.stdout


def test_check_exits_0_even_when_the_run_or_the_draft_is_missing(tmp_path):
    _, run_dir = prepared(tmp_path)
    draft = tmp_path / "draft.md"
    draft.write_text("x\n", encoding="utf-8")
    no_run = invoke("check", "--run", str(tmp_path / "none"), "--draft", str(draft))
    assert no_run.exit_code == 0
    assert payload(no_run)["failures"][0]["code"] == "run_unreadable"
    no_draft = invoke(
        "check", "--run", str(run_dir), "--draft", str(tmp_path / "no.md")
    )
    assert no_draft.exit_code == 0
    assert payload(no_draft)["failures"][0]["code"] == "draft_unreadable"


# ---- fallback ----------------------------------------------------------------


def test_fallback_chunk_prints_a_facts_only_summary_of_the_range(tmp_path):
    secret = canary()
    _, run_dir = prepared(tmp_path, secret=secret)
    result = invoke("fallback", "--run", str(run_dir), "--for", "chunk", "c01")
    assert result.exit_code == 0, result.stdout
    data = payload(result)
    assert list(data)[0] == "schema" and data["schema"] == "handoff-fallback/1"
    assert (data["for"], data["chunk"]) == ("chunk", "c01")
    summary = data["summary"]
    assert summary["source"] == "facts" and summary["range"] == [1, 7]
    for key in (
        "goal_signals",
        "decisions",
        "ruled_out",
        "state_changes",
        "open_items",
        "standing_instructions",
        "errors",
        "uncovered",
    ):
        assert isinstance(summary[key], list), key
    assert any(c["kind"] == "file" for c in summary["state_changes"])
    assert summary["errors"] and summary["goal_signals"]
    cited = [
        i["ln"]
        for key in ("state_changes", "open_items", "standing_instructions", "errors")
        for i in summary[key]
    ]
    assert cited and all(1 <= ln <= 7 for ln in cited)
    assert len(json.dumps(summary)) <= 4000
    assert secret not in result.stdout


def test_fallback_chunk_refuses_a_missing_or_unknown_chunk(tmp_path):
    _, run_dir = prepared(tmp_path)
    assert invoke("fallback", "--run", str(run_dir), "--for", "chunk").exit_code == 2
    unknown = invoke("fallback", "--run", str(run_dir), "--for", "chunk", "c99")
    assert unknown.exit_code == 2
    extra = invoke("fallback", "--run", str(run_dir), "--for", "document", "c01")
    assert extra.exit_code == 2


def test_fallback_document_writes_the_degraded_document_and_marks_the_run(tmp_path):
    secret = canary()
    _, run_dir = prepared(tmp_path, secret=secret)
    state = load(run_dir)
    transition(state, "mapping")
    transition(state, "assembling")
    save(run_dir, state)
    result = invoke("fallback", "--run", str(run_dir), "--for", "document")
    assert result.exit_code == 0, result.stdout
    data = payload(result)
    assert data["schema"] == "handoff-fallback/1" and data["status"] == "DEGRADED"
    path = Path(data["path"])
    assert path == run_dir / "degraded-handoff.md" and mode_of(path) == 0o600
    text = path.read_text(encoding="utf-8")
    assert text.splitlines()[0].startswith("status:") and secret not in text
    facts = json.loads((run_dir / "facts.json").read_text(encoding="utf-8"))
    assert contract.check(text, facts, 7, facts["critical"], "final") == []
    stored = load(run_dir)
    assert (stored.state, stored.status) == ("degraded", "DEGRADED")


def test_fallback_document_is_refused_when_the_state_forbids_it(tmp_path):
    _, run_dir = prepared(tmp_path)
    result = invoke("fallback", "--run", str(run_dir), "--for", "document")
    assert result.exit_code == 2
    assert not (run_dir / "degraded-handoff.md").exists()
    assert load(run_dir).state == "prepared"


# ---- prepare is the only verb that reads log content -------------------------


def test_only_prepare_reads_the_log_and_only_intake_opens_it(tmp_path, monkeypatch):
    log = make_log(tmp_path)
    opened: list[list[str]] = []

    def spy(real):
        def opener(file, *args, **kwargs):
            if isinstance(file, str | os.PathLike) and os.path.abspath(file) == str(
                log
            ):
                opened.append([f.filename for f in traceback.extract_stack()])
            return real(file, *args, **kwargs)

        return opener

    monkeypatch.setattr(builtins, "open", spy(builtins.open))
    monkeypatch.setattr(io, "open", spy(io.open))

    out = tmp_path / "out" / "h.md"
    result = invoke("prepare", "--log", str(log), "--output", str(out))
    assert result.exit_code == 0, result.stdout
    assert opened
    for stack in opened:
        package = [f for f in stack if "/cli/review/handoff" in f]
        assert package[-1].endswith("/handoff/intake.py"), package

    opened.clear()
    run_dir = Path(payload(result)["run_dir"])
    other = tmp_path / "other.txt"
    other.write_text("nothing", encoding="utf-8")
    draft = tmp_path / "draft.md"
    draft.write_text(good_draft(run_dir), encoding="utf-8")
    invoke("scan", "--path", str(other))
    invoke("check", "--run", str(run_dir), "--draft", str(draft))
    invoke("check", "--run", str(run_dir), "--draft", str(draft), "--final")
    invoke("fallback", "--run", str(run_dir), "--for", "chunk", "c01")
    state = load(run_dir)
    transition(state, "mapping")
    transition(state, "assembling")
    save(run_dir, state)
    invoke("fallback", "--run", str(run_dir), "--for", "document")
    assert opened == []


# ---- the test seam -----------------------------------------------------------


def test_seam_of_accepts_only_a_handoff_seam():
    seam = HandoffSeam(roles_file=Path("roles.json"))
    with click.Context(command, obj=seam) as ctx:
        assert handoff_cmd.seam_of(ctx) is seam
    for other in (None, {"roles_file": "x"}, object()):
        with click.Context(command, obj=other) as ctx:
            assert handoff_cmd.seam_of(ctx) == HandoffSeam()


def test_every_verb_reads_the_seam_through_the_one_helper(
    tmp_path, monkeypatch, context_object
):
    seen: list[HandoffSeam] = []
    real = handoff_cmd.seam_of

    def spy(ctx):
        seen.append(real(ctx))
        return seen[-1]

    monkeypatch.setattr(handoff_cmd, "seam_of", spy)
    seam = context_object
    log = make_log(tmp_path)
    out = tmp_path / "out" / "h.md"
    result = invoke("prepare", "--log", str(log), "--output", str(out), obj=seam)
    assert result.exit_code == 0, result.stdout
    run_dir = payload(result)["run_dir"]
    draft = tmp_path / "d.md"
    draft.write_text("x\n", encoding="utf-8")
    invoke("scan", "--stdin", input="x", obj=seam)
    invoke("check", "--run", run_dir, "--draft", str(draft), obj=seam)
    invoke("fallback", "--run", run_dir, "--for", "chunk", "c01", obj=seam)
    assert len(seen) == 4 and all(s is seam for s in seen)


def test_no_option_flag_or_variable_names_the_seam():
    # "roles" (the test roles file), not "role": Task 13 fixes the `--role` option
    banned = ("roles", "agent", "brief", "eval", "seam")
    for verb in command.commands.values():
        for param in verb.params:
            names = [*param.opts, *param.secondary_opts, str(param.name)]
            assert not any(word in n for n in names for word in banned), names
            assert param.envvar is None, names


def test_the_module_reads_no_runtime_id_at_start():
    tree = ast.parse(Path(handoff_cmd.__file__).read_text(encoding="utf-8"))
    used = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
    used |= {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    assert not used & {"environ", "getenv"}
    # ``prepare`` asks for the environment when it runs, never at import
    top = [n for n in tree.body if not isinstance(n, ast.FunctionDef | ast.ClassDef)]
    assert not any("select_env" in ast.dump(n) for n in top)
